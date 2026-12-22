#===============================================================================
# Prismfall Trials - 016 The Beauty Contest (a number game for sidequests)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-11: "i really want us to use the 'beauty pagent' game from
# alice in borderland in our game somehow". The King of Diamonds' game (manga
# "Beauty Contest", Netflix "Balance Scale"), itself Keynes's beauty contest
# (Nagel's "guess 0.8 of the average"):
#   - every player secretly chooses a whole number from 0 to 100;
#   - the average of the numbers, times 0.8, is the target;
#   - whoever is closest wins the round (a tie for closest: all of them win);
#     everyone else loses a point; at -10 a player is out;
#   - one new rule for each player knocked out (the show's order):
#       1st out  DUPLICATES    two or more players on the same number: the
#                              number is invalid, and they all lose a point,
#                              even if it was the closest;
#       2nd out  EXACT_DOUBLE  if the winner hits the target exactly, the
#                              losers lose two points;
#       two left ZERO_HUNDRED  if one chooses 0, the one who chooses 100 wins.
#     With two left it is rock-paper-scissors: 0 beats 1 (0.4), 1 beats 100
#     (40.4), 100 beats 0 (the rule). The last one standing wins.
# Losing here is losing a game, not a game over: no WARNING, no stakes beyond
# what a quest puts on it (Reuben's rules for WARNINGs are about traps).
#
# Use:
#   Prismfall::BeautyContest.register(:ID, { :name, :host, :rivals => [...] })
#   a quest scene:  { :beauty_contest => :ID, :won => [...], :lost => [...] }
#   a map event:    pbBeautyContest(:ID)   -> true when the player wins
# The rules engine (resolve, Match) is plain Ruby: tools/harness/run_beauty_contest.rb
# checks it rule by rule, plays thousands of games between the rivals, and plays
# the quest through the real scene script.
# Presentation: the host says everything (no narration boxes). A scoreboard,
# the screen, the sounds are Gemini's to design (gemini_recommends brief).
#===============================================================================
module Prismfall
  module BeautyContest
    MULT         = Rational(4, 5)
    LOW          = 0
    HIGH         = 100
    ELIMINATE_AT = -10
    CASUAL_CUSHION = 3          # Casual: the player is out at -13, the rivals at -10
    MAX_ROUNDS   = 120          # never reached in play; a safety net
    # New rules by the number of players knocked out so far.
    RULES_AT_OUTS = { 1 => [:DUPLICATES], 2 => [:EXACT_DOUBLE] }.freeze
    RULE_TEXT = {
      :DUPLICATES   => "If two or more players choose the same number, that number is invalid. They all lose a point, even if it was the closest.",
      :EXACT_DOUBLE => "If the winner hits the target exactly, every loser loses two points instead of one.",
      :ZERO_HUNDRED => "With two of you left: if one of you chooses 0, whoever chooses 100 wins the round."
    }.freeze

    # How the rivals think (level-k reasoning: k = how many times they take 0.8
    # of what they expect the room to do).
    #   :naive     a "nice" number around the middle, every round
    #   :reasoner  k levels down from 50 the first round, then from last round's target
    #   :deep      the same, deeper, steps around numbers others will pick once
    #              duplicates are out, and in the final two reads your habits
    #   :gambler   anything at all; loves 100 in the final two
    #   :mimic     0.8 of whatever you chose last round
    STYLES = [:naive, :reasoner, :deep, :gambler, :mimic].freeze
    RIVAL_KEYS = [:id, :name, :style, :k, :noise].freeze
    GAME_KEYS  = [:name, :host, :rivals, :intro].freeze

    @games = {}
    @scripted_picks = []
    @auto_pick = nil
    @last_result = nil
    @rng = nil
    class << self
      # Tests: scripted_picks (numbers used first), auto_pick (proc |match|),
      # rng (a seeded Random for the rivals).
      attr_accessor :scripted_picks, :auto_pick, :last_result, :rng
    end

    def self.register(id, data)
      raise ArgumentError, "Beauty Contest id must be a Symbol (got #{id.inspect})" if !id.is_a?(Symbol)
      unknown = data.keys - GAME_KEYS
      raise ArgumentError, "BeautyContest.register(:#{id}): unknown keys #{unknown.inspect}" if !unknown.empty?
      rivals = data[:rivals] || []
      raise ArgumentError, "BeautyContest :#{id} needs 1-4 rivals" if rivals.empty? || rivals.length > 4
      rivals.each do |r|
        bad = r.keys - RIVAL_KEYS
        raise ArgumentError, "BeautyContest :#{id}: rival keys #{bad.inspect}" if !bad.empty?
        raise ArgumentError, "BeautyContest :#{id}: style #{r[:style].inspect}" if !STYLES.include?(r[:style])
      end
      @games[id] = data.merge(:id => id).freeze
      return id
    end

    def self.get(id);     return @games[id.to_sym];         end
    def self.exists?(id); return @games.has_key?(id.to_sym); end
    def self.ids;         return @games.keys;               end

    #---------------------------------------------------------------------------
    # One round. picks: { player_id => Integer }, rules: Array of rule Symbols.
    #---------------------------------------------------------------------------
    def self.resolve(picks, rules)
      raise ArgumentError, "No picks" if picks.empty?
      picks.each_value { |v| raise ArgumentError, "Pick #{v.inspect} out of range" if !v.is_a?(Integer) || v < LOW || v > HIGH }
      average = Rational(picks.values.sum, picks.size)
      target  = average * MULT
      invalid = []
      if rules.include?(:DUPLICATES)
        counts  = Hash.new(0)
        picks.each_value { |v| counts[v] += 1 }
        invalid = picks.keys.select { |k| counts[picks[k]] > 1 }
      end
      valid = picks.keys - invalid
      winners = []
      zero_hundred = false
      if rules.include?(:ZERO_HUNDRED) && picks.size == 2 && picks.values.sort == [0, 100]
        winners = picks.keys.select { |k| picks[k] == 100 }
        zero_hundred = true
      elsif !valid.empty?
        best = valid.map { |k| (picks[k] - target).abs }.min
        winners = valid.select { |k| (picks[k] - target).abs == best }
      end
      exact = !zero_hundred && rules.include?(:EXACT_DOUBLE) && winners.any? { |k| picks[k] == target }
      return { :picks => picks.dup, :average => average, :target => target, :invalid => invalid,
               :winners => winners, :losers => picks.keys - winners, :exact => exact,
               :zero_hundred => zero_hundred, :penalty => (exact ? 2 : 1) }
    end

    # 22.2, 40, 27.75: a Rational as people write it.
    def self.fmt(r)
      return r.to_i.to_s if r.respond_to?(:denominator) && r.denominator == 1
      s = format("%.2f", r.to_f)
      s = s.sub(/0+\z/, "").sub(/\.\z/, "")
      return s
    end

    #---------------------------------------------------------------------------
    # A game in progress.
    #---------------------------------------------------------------------------
    class Seat
      attr_reader :id, :name, :style, :k, :noise, :human
      attr_accessor :score, :out, :picks
      def initialize(id, name, style = nil, k = 0, noise = 0, human = false)
        @id = id; @name = name; @style = style; @k = k; @noise = noise; @human = human
        @score = 0; @out = false; @picks = []
      end
      def last_pick; return @picks.last; end
    end

    class Match
      attr_reader :seats, :rules, :history, :round, :game, :new_rules, :knocked_out

      # game: a registered id or a definition Hash; rng: a Random (tests seed it).
      # casual: the player has three points more to lose (Casual difficulty).
      def initialize(game, rng: Random.new, player_name: nil, casual: false)
        @game  = game.is_a?(Hash) ? game : BeautyContest.get(game)
        raise ArgumentError, "Unknown Beauty Contest #{game.inspect}" if !@game
        @rng   = rng
        @seats = [Seat.new(:player, player_name || BeautyContest.player_name, nil, 0, 0, true)]
        @game[:rivals].each_with_index do |r, i|
          @seats << Seat.new(r[:id] || :"rival#{i}", r[:name], r[:style], r[:k] || 0, r[:noise] || 0)
        end
        @casual = casual
        @rules = []
        @history = []
        @round = 0
        @new_rules = []
        @knocked_out = []
      end

      def human;  return @seats[0]; end
      def casual?; return @casual; end
      def limit(seat); return (seat.human && @casual) ? ELIMINATE_AT - CASUAL_CUSHION : ELIMINATE_AT; end
      def alive;  return @seats.reject(&:out); end
      def rivals_alive; return alive.reject(&:human); end
      def seat(id); return @seats.find { |s| s.id == id }; end

      # Rules in force for the next round.
      def active_rules
        ret = @rules.dup
        ret << :ZERO_HUNDRED if alive.size == 2
        return ret
      end

      def over?
        return true if human.out || alive.size <= 1
        return @round >= MAX_ROUNDS
      end

      def won?
        return false if human.out
        return alive == [human] if alive.size <= 1
        best = alive.map(&:score).max   # only after MAX_ROUNDS: the leader wins
        return human.score == best && alive.count { |s| s.score == best } == 1
      end

      # Plays one round with the player's number. Returns the round's result
      # Hash (plus :scores, :out, :new_rules).
      def play_round(human_pick)
        raise "The game is over" if over?
        rules = active_rules
        picks = {}
        alive.each do |s|
          picks[s.id] = s.human ? human_pick.to_i.clamp(LOW, HIGH) : BeautyContest.rival_pick(s, self, @rng)
        end
        res = BeautyContest.resolve(picks, rules)
        picks.each { |id, v| seat(id).picks << v }
        res[:losers].each { |id| seat(id).score -= res[:penalty] }
        outs = alive.select { |s| s.score <= limit(s) }
        outs.each { |s| s.out = true }
        @knocked_out.concat(outs.map(&:id))
        @round += 1
        # New rules for each player knocked out.
        @new_rules = []
        before = @knocked_out.size - outs.size
        ((before + 1)..@knocked_out.size).each do |n|
          (RULES_AT_OUTS[n] || []).each { |r| (@rules << r; @new_rules << r) if !@rules.include?(r) }
        end
        @new_rules << :ZERO_HUNDRED if alive.size == 2 && !rules.include?(:ZERO_HUNDRED)
        res[:rules]     = rules
        res[:round]     = @round
        res[:scores]    = @seats.map { |s| [s.id, s.score] }.to_h
        res[:out]       = outs.map(&:id)
        res[:new_rules] = @new_rules.dup
        @history << res
        return res
      end
    end

    #---------------------------------------------------------------------------
    # The rivals.
    #---------------------------------------------------------------------------
    # 0 beats 1, 1 beats 100, 100 beats 0; 1 also beats any middle number.
    BEATS = { 0 => 100, 1 => 0, 100 => 1, :mid => 1 }.freeze   # habit => what beats it

    def self.rival_pick(seat, match, rng)
      if match.alive.size == 2 && match.active_rules.include?(:ZERO_HUNDRED)
        return final_pick(seat, match, rng)
      end
      last_target = match.history.empty? ? nil : match.history.last[:target].to_f
      v = case seat.style
          when :naive
            50 * (0.8 ** seat.k) + (rng.rand * 2 - 1) * [seat.noise, 1].max
          when :reasoner, :deep
            anchor = last_target || 50.0
            anchor * (0.8 ** seat.k) + (rng.rand * 2 - 1) * seat.noise
          when :mimic
            base = match.human.last_pick || 50
            base * 0.8 + (rng.rand * 2 - 1) * seat.noise
          when :gambler
            rng.rand < 0.15 ? 100 : rng.rand(0..60)
          end
      v = v.round.clamp(LOW, HIGH)
      # Once duplicates are out, the careful ones step around the numbers
      # everyone else reaches for (0, 1, last round's picks).
      if seat.style == :deep && match.rules.include?(:DUPLICATES)
        crowded = [0, 1] + (match.history.empty? ? [] : match.history.last[:picks].values)
        tries = 0
        while crowded.include?(v) && tries < 6
          v = (v + 1 + rng.rand(3)).clamp(LOW, HIGH)
          tries += 1
        end
      end
      return v
    end

    # The last two: rock-paper-scissors between 0, 1 and 100. The one behind
    # needs a win more than the one ahead fears a loss, so it leans on 100;
    # the one ahead leans on 0 and 1 (the show's own read of the endgame).
    # :deep rivals also read your habits: what you chose most in this endgame.
    def self.final_pick(seat, match, rng)
      opp = match.alive.find { |s| s != seat }
      return [0, 1, 100][rng.rand(3)] if seat.style == :naive && rng.rand < 0.5
      return (rng.rand < 0.6 ? 100 : rng.rand(0..2)) if seat.style == :gambler
      if seat.style == :deep && opp && opp.human
        finals = match.history.select { |h| h[:rules].include?(:ZERO_HUNDRED) }.map { |h| h[:picks][opp.id] }
        if finals.size >= 2 && rng.rand < 0.6
          habit = finals.group_by { |x| [0, 1, 100].include?(x) ? x : :mid }.max_by { |_, l| l.size }[0]
          return BEATS[habit]
        end
      end
      roll = rng.rand
      if opp && seat.score < opp.score
        return 100 if roll < 0.55
        return roll < 0.8 ? 1 : 0
      elsif opp && seat.score > opp.score
        return 0 if roll < 0.5
        return roll < 0.85 ? 1 : 100
      end
      return 0 if roll < 0.4
      return roll < 0.7 ? 1 : 100
    end

    #---------------------------------------------------------------------------
    # In the game.
    #---------------------------------------------------------------------------
    def self.player_name
      return ($player && $player.respond_to?(:name) && $player.name) ? $player.name : "You"
    end

    def self.host_say(game, text, *args)
      text = _INTL(text, *args)
      sp = game[:host]
      if sp && defined?(Prismfall::Trials) && Prismfall::Trials.respond_to?(:say)
        Prismfall::Trials.say(sp, :neutral, text)
      else
        pbMessage(text)
      end
    end

    def self.ask_number(match, game)
      return @scripted_picks.shift.to_i if @scripted_picks && !@scripted_picks.empty?
      return @auto_pick.call(match).to_i if @auto_pick
      params = ChooseNumberParams.new
      params.setRange(LOW, HIGH)
      start = match.human.last_pick || 50
      params.setInitialValue(start)
      params.setCancelValue(start)
      who = (game[:host] && defined?(Prismfall::Trials)) ? Prismfall::Trials.speaker_name(game[:host]) + ": " : ""
      return pbMessageChooseNumber(who + _INTL("Round {1}. Your number?", match.round + 1), params)
    end

    def self.names(match, ids)
      list = ids.map { |id| match.seat(id).name }
      return list[0] if list.size == 1
      return list[0..-2].join(", ") + _INTL(" and ") + list[-1]
    end

    #---------------------------------------------------------------------------
    # Zenith Balance Scale Scoreboard Overlay (rendered in-engine; safe no-op in headless tests)
    #---------------------------------------------------------------------------
    class BoardUI
      def self.available?
        return defined?(Viewport) && defined?(Sprite) && defined?(Bitmap) &&
               Graphics.respond_to?(:width) && Graphics.width.to_i >= 320
      rescue StandardError
        false
      end

      def initialize(match, game)
        @active = self.class.available?
        return unless @active
        @match = match
        @game  = game
        @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
        @vp.z = 99_950
        @spr = Sprite.new(@vp)
        @spr.bitmap = Bitmap.new(Graphics.width, 152)
        pbSetSystemFont(@spr.bitmap) if defined?(pbSetSystemFont)
        draw(nil)
      rescue StandardError
        dispose
      end

      def draw(res)
        return unless @active && @spr && @spr.bitmap && !@spr.bitmap.disposed?
        bmp = @spr.bitmap
        bmp.clear
        w = bmp.width
        # Zenith slate-navy backdrop with brushed brass border
        bmp.fill_rect(8, 6, w - 16, 140, Color.new(12, 18, 34, 232))
        bmp.fill_rect(8, 6, w - 16, 2, Color.new(236, 192, 82, 255))
        bmp.fill_rect(8, 144, w - 16, 2, Color.new(236, 192, 82, 255))
        bmp.fill_rect(8, 6, 2, 140, Color.new(236, 192, 82, 255))
        bmp.fill_rect(w - 10, 6, 2, 140, Color.new(236, 192, 82, 255))

        # Header + Active Rules strip
        bmp.font.size = 18
        bmp.font.color = Color.new(246, 212, 108)
        title = "#{@game[:name]}  ·  Round #{@match.round + (res ? 0 : 1)}"
        bmp.draw_text(18, 10, w - 36, 22, title, 0)
        rules_txt = @match.rules.empty? ? "Base Rules (0.8× Avg · Out at -10)" :
                    "Active: " + @match.rules.map { |r| { :DUPLICATES => "No Dupes", :EXACT_DOUBLE => "Exact ×2", :ZERO_HUNDRED => "100 > 0" }[r] || r.to_s }.join(" · ")
        bmp.font.size = 14
        bmp.font.color = Color.new(158, 182, 218)
        bmp.draw_text(18, 12, w - 36, 20, rules_txt, 2)

        # 4 Seat Cards with lamp indicator (warm amber = alive, dark = eliminated)
        seats = @match.seats
        cw = ((w - 40) / [seats.length, 1].max) - 6
        seats.each_with_index do |s, i|
          sx = 18 + i * (cw + 6)
          sy = 38
          alive = !s.out
          bg = alive ? Color.new(24, 34, 62, 240) : Color.new(20, 22, 28, 220)
          bd = (res && res[:winners].include?(s.id)) ? Color.new(108, 242, 168) :
               (alive ? Color.new(96, 122, 176) : Color.new(64, 68, 80))
          bmp.fill_rect(sx, sy, cw, 56, bg)
          bmp.fill_rect(sx, sy, cw, 2, bd)
          bmp.fill_rect(sx, sy + 54, cw, 2, bd)
          # Overhead seat lamp
          lamp = alive ? Color.new(255, 212, 88) : Color.new(54, 58, 68)
          bmp.fill_rect(sx + cw - 14, sy + 6, 8, 8, lamp)
          bmp.font.size = 15
          bmp.font.color = alive ? Color.new(240, 244, 252) : Color.new(124, 130, 146)
          bmp.draw_text(sx + 6, sy + 4, cw - 24, 20, s.name, 0)
          bmp.font.size = 16
          bmp.font.color = alive ? Color.new(255, 220, 112) : Color.new(186, 88, 96)
          bmp.draw_text(sx + 6, sy + 24, cw - 12, 20, alive ? "Score: #{s.score} / #{@match.limit(s)}" : "OUT", 0)
          if res && res[:picks].key?(s.id)
            bmp.font.size = 14
            bmp.font.color = res[:invalid].include?(s.id) ? Color.new(244, 108, 108) : Color.new(132, 220, 255)
            bmp.draw_text(sx + 6, sy + 38, cw - 12, 18, "Pick: #{res[:picks][s.id]}", 0)
          end
        end

        # 0..100 Balance Scale Number Line
        lx = 26; lw = w - 52; ly = 120
        bmp.fill_rect(lx, ly, lw, 3, Color.new(112, 134, 178))
        bmp.font.size = 13
        bmp.font.color = Color.new(152, 168, 198)
        bmp.draw_text(lx - 4, ly + 4, 30, 16, "0", 0)
        bmp.draw_text(lx + lw / 2 - 14, ly + 4, 28, 16, "50", 1)
        bmp.draw_text(lx + lw - 28, ly + 4, 32, 16, "100", 2)
        if res
          res[:picks].each do |sid, val|
            px = lx + (val * lw / 100.0).round
            col = res[:winners].include?(sid) ? Color.new(108, 242, 168) : Color.new(132, 212, 255)
            bmp.fill_rect(px - 1, ly - 9, 3, 12, col)
          end
          tx = lx + (res[:target].to_f * lw / 100.0).round
          bmp.fill_rect(tx - 2, ly - 14, 5, 19, Color.new(255, 216, 86))
          bmp.font.color = Color.new(255, 224, 118)
          bmp.draw_text(lx, ly - 22, lw, 16, "Avg #{Prismfall::BeautyContest.fmt(res[:average])}  →  Target #{Prismfall::BeautyContest.fmt(res[:target])}", 1)
        end
      rescue StandardError
        nil
      end

      def dispose
        @spr.bitmap.dispose if @spr && @spr.bitmap && !@spr.bitmap.disposed?
        @spr.dispose if @spr && !@spr.disposed?
        @vp.dispose if @vp && !@vp.disposed?
        @active = false
      rescue StandardError
        @active = false
      end
    end

    def self.play_cue(se, vol = 75, pitch = 100)
      return unless BoardUI.available? && defined?(pbSEPlay)
      pbSEPlay(se, vol, pitch) rescue nil
    end

    # Plays a whole game. Returns true when the player wins.
    def self.play(id, rng: nil)
      rng ||= @rng || Random.new
      game = get(id)
      raise ArgumentError, "Unknown Beauty Contest #{id.inspect}" if !game
      casual = Prismfall.respond_to?(:difficulty) && (Prismfall.difficulty rescue nil) == :CASUAL
      match = Match.new(id, rng: rng, casual: casual)
      ui = BoardUI.new(match, game)
      begin
        host_say(game, game[:intro]) if game[:intro]
        host_say(game, "Everyone chooses a number from 0 to 100. The average, times 0.8, is the target. Closest wins the round; everyone else loses a point. At -10, you're out.")
        host_say(game, "You're new here, so you may lose three points more than the regulars: you're out at {1}.", match.limit(match.human)) if casual
        host_say(game, "Each time someone is knocked out, a new rule joins the game. Last one standing wins.")
        until match.over?
          ui.draw(nil)
          pick = ask_number(match, game)
          play_cue("GUI sel decision", 70, 108)
          res  = match.play_round(pick)
          ui.draw(res)
          play_cue("Anim/HealBell", 60, 125)
          line = match.seats.select { |s| res[:picks].key?(s.id) }.map { |s| "#{s.name} #{res[:picks][s.id]}" }.join(", ")
          host_say(game, "{1}. The average is {2}; times 0.8, the target is {3}.", line, fmt(res[:average]), fmt(res[:target]))
          verdict = []
          verdict << _INTL("{1} chose the same number: invalid.", names(match, res[:invalid])) if !res[:invalid].empty?
          if res[:zero_hundred]
            verdict << _INTL("Zero, and a hundred: {1} wins.", names(match, res[:winners]))
          elsif res[:winners].empty?
            verdict << _INTL("Nobody wins this round.")
          else
            verdict << _INTL("Closest: {1}.", names(match, res[:winners]))
          end
          verdict << _INTL("An exact hit! The losers lose two points.") if res[:exact]
          scores = match.seats.reject { |s| s.out && !res[:out].include?(s.id) }.map { |s| "#{s.name} #{s.score}" }.join(", ")
          host_say(game, verdict.join(" ") + " " + _INTL("Scores: {1}.", scores))
          res[:out].each do |oid|
            s = match.seat(oid)
            play_cue("PF_Bell_Break", 75, 92)
            ui.draw(res)
            host_say(game, "{1}'s lamp goes dark at {2}. {1} is out.", s.name, match.limit(s))
          end
          res[:new_rules].each { |r| host_say(game, "A new rule enters the floor. " + RULE_TEXT[r]) }
        end
        won = match.won?
        play_cue(won ? "Anim/HealBell" : "Anim/Darkness4", 80, won ? 110 : 80)
        @last_result = { :id => id, :won => won, :rounds => match.round, :score => match.human.score,
                         :knocked_out => match.knocked_out.dup }
        return won
      ensure
        ui.dispose
      end
    end
  end
end

#===============================================================================
# Hooks: quest scenes and map events
#===============================================================================
if defined?(Prismfall::Trials::Script::COMMANDS)
  Prismfall::Trials::Script::COMMANDS[:beauty_contest] = proc { |e, ctx|
    won = Prismfall::BeautyContest.play(e[:beauty_contest])
    ctx[:beauty_contest] = Prismfall::BeautyContest.last_result
    Prismfall::Trials::Script.exec(won ? (e[:won] || []) : (e[:lost] || []), ctx)
  }
end

def pbBeautyContest(id)
  return Prismfall::BeautyContest.play(id)
end

#===============================================================================
# The games
#===============================================================================
# The Prize Exchange's back room (Zenith, Lumen City, Chapter 5). Keynes made
# this game to describe a market: you win by guessing what everyone else will
# guess. The Exchange plays it for real. Names and voices are placeholders for
# Gemini (gemini_recommends brief); the rivals' minds are the design.
Prismfall::BeautyContest.register(:ZE_EXCHANGE, {
  :name      => "The Exchange's Beauty Contest",
  :host      => :BC_ASSESSOR,
  :rivals    => [
    { :id => :DALIA, :name => "Dalia", :style => :deep,     :k => 2, :noise => 3 },
    { :id => :KERR,  :name => "Kerr",  :style => :reasoner, :k => 1, :noise => 6 },
    { :id => :MOLL,  :name => "Moll",  :style => :naive,    :k => 0, :noise => 18 }
  ]
})
if defined?(Prismfall::Trials::SPEAKERS)
  Prismfall::Trials::SPEAKERS[:BC_ASSESSOR] ||= "The Assessor"
end
