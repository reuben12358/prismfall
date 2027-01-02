#===============================================================================
# Prismfall Core - 082 The web: who you face at the Festival (Claude, 2026-12-23; design/FESTIVAL_WEB.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-23: "i want all choices to play a part in the decision of which people we fight for our rounds" / "I need
# an entire complicated web system for this selection, the more complicated the better, i want it to be so that your choices
# are the reason for the outcome, not a 1 choice changes 1 fight type situation" / "'ideal ending fights' where based on what
# story path u are, u SHOULD fight this person, but circumstances can lead to differences" / "u could be on quiet vigil and
# not fight harlan as the final boss, that should be supported as well".
#
#   1. DEEDS     what you did (choices, Vex's offers, side quests, early fights, who you met). Each leaves some people with
#                a feeling about you: bond, grudge, respect, or need (they lost something, and there's a purse).
#   2. PATTERNS  some deeds mean more together than apart.
#   3. TIES      they know each other. A friend's feeling becomes theirs, fainter, and goes one person further, fainter
#                still. An enemy's comes out the other way round. What Vex paid you for isn't passed on: nobody knows it was you.
#   4. THE FIELD Tessa hears about everything, so one more thing hardly moves her: what counts is how much more somebody feels
#                than they usually would (USUAL). The fifteen it moves most enter with you: sixteen, a real bracket, the ones
#                with the most reason furthest away. Who you've become (Beliefs.lead, 085) gives one a head start (SHOULD).
#   5. THE CARD  they fight each other too: how good they are, how much they want you, whose type beats whose, whose Plate is
#                gone, old scores, and what the last match took out of them. You face whoever comes through.
#
# No luck in it: the same story always draws the same bracket. Harlan only enters when you're the one who does the sums, and
# then he can still go out. Nothing here reads the player's Pokemon. People, ties and deeds: 083. What they say: 084. The
# floor (map 491, 495): mapgen/layouts/story_zzz_festival_web.py. See any bracket: tools/audit/festival_web.rb.
# Test and measurement: tools/harness/run_festival_web.rb.
#===============================================================================
module Prismfall
  module FestivalWeb
    FEELINGS   = [:bond, :grudge, :respect, :need].freeze
    PASS       = [0.5, 0.25].freeze     # a feeling handed on once, and twice
    HEAD_START = { :REID => 3.6, :HARLAN => 1.2, :ASTRID => 4.3 }.freeze
    MOVED      = 2.0                    # what one step above their usual is worth
    WANT       = 0.75                   # how much wanting you is worth in a match between two of them
    TYPE_EDGE  = 2.0
    PLATE_GONE = 1.0
    OLD_SCORE  = 1.5
    CLOSE      = 1.5                    # won by less than this: they come to the next one tired
    TIRED      = 1.0
    NEARLY     = 0.35                   # how near to their biggest reason another has to be, to be the one they mention
    TOGETHER   = 1.4                    # what a pattern gains on a single deed, there
    SHOULD     = { :people => :REID, :sums => :HARLAN, :land => :ASTRID }.freeze     # who your road points to
    # Sixteen places, you at 0: seeds by how much reason they have (1 is the most, at the far end)
    PLACES = [nil, 15, 7, 8, 4, 11, 3, 12, 1, 14, 6, 9, 2, 13, 5, 10].freeze

    module_function

    #--- what you did ------------------------------------------------------------------------------------------------------
    def did?(cond)
      case cond
      when Proc  then return cond.call ? true : false
      when Array then return Prismfall::Choices.get(cond[0]) == cond[1]
      else            return defined?(pfm?) && pfm?(cond) ? true : false
      end
    end

    # Every deed and pattern this story holds, in the order it happened.
    def deeds
      done = DEEDS.select { |_id, d| did?(d[:if]) }.keys
      return done + PATTERNS.select { |_id, p| p[:all].all? { |x| Array(x).any? { |y| done.include?(y) } } }.keys
    end

    #--- how they feel about it ----------------------------------------------------------------------------------------------
    def heat(f); return FEELINGS.sum { |k| f[k] || 0 }; end      # love brings people as surely as anger does

    # deed => person => { :bond, :grudge, :respect, :need, :heat, :via => who told them (nil: it was done to them) }
    def pulls; return @pulls ||= DEEDS.merge(PATTERNS).to_h { |id, d| [id, spread(d)] }.freeze; end

    def spread(deed)
      own = deed[:to].to_h { |who, how| [who, FEELINGS.to_h { |f| [f, (how[f] || 0).to_f] }] }
      ret = own.to_h { |who, f| [who, f.merge(:via => nil)] }
      if !deed[:secret]
        wave = own
        PASS.each do |keep|
          nxt = {}
          TIES.each do |who, others|
            others.each do |other, t|
              f = wave[other]
              next if !f || own[who]                      # somebody it was done to doesn't hear it as gossip
              got = (t > 0) ? { :bond => f[:bond] * t, :grudge => f[:grudge] * t, :respect => f[:respect] * t, :need => 0.0 } :
                              { :bond => f[:grudge] * -t, :grudge => f[:bond] * -t, :respect => 0.0, :need => 0.0 }
              next if heat(got) <= 0
              n = (nxt[who] ||= FEELINGS.to_h { |x| [x, 0.0] }.merge(:told => {}))
              got.each { |k, v| n[k] += v }
              n[:told][other] = heat(got) * keep
            end
          end
          nxt.each do |who, f|
            r = (ret[who] ||= FEELINGS.to_h { |x| [x, 0.0] }.merge(:told => {}))
            FEELINGS.each { |k| r[k] += f[k] * keep }
            f[:told].each { |w, n| r[:told][w] = r[:told][w].to_f + n } if r[:told]
          end
          wave = nxt
        end
      end
      ret.each_value do |f|
        f[:via] = f[:told].max_by { |w, n| [n, -PEOPLE.keys.index(w)] }[0] if f[:told]
        f.delete(:told)
        f[:heat] = heat(f)
      end
      return ret
    end

    # person => { :bond, :grudge, :respect, :need, :heat, :why => { deed => heat } }
    def feelings(done = deeds)
      ret = PEOPLE.keys.to_h { |w| [w, FEELINGS.to_h { |f| [f, 0.0] }.merge(:heat => 0.0, :why => {})] }
      done.each do |id|
        pulls[id].each do |who, f|
          r = ret[who]
          FEELINGS.each { |k| r[k] += f[k] }
          r[:heat] += f[:heat]
          r[:why][id] = f[:heat]
        end
      end
      return ret
    end

    # How much they want to face you: how far what you did has pushed them above what they'd usually feel about anybody.
    def wants(who, heat)
      mean, spread = USUAL[who]
      return MOVED * (heat - mean) / spread
    end

    #--- the field ---------------------------------------------------------------------------------------------------------------
    def should; return SHOULD[Prismfall::Beliefs.lead]; end

    def can_enter?(who)
      return should == :HARLAN if who == :HARLAN
      return Prismfall::Choices.get(:ch15_roman_deal) == :clean if who == :ROMAN     # else he took Orin's deal, and he isn't here
      return true
    end

    def plate_gone?(who)
      pl = PEOPLE[who][:plate]
      return pl && Prismfall::Tallies.plate_lost?(pl) ? true : false
    end

    def edge(a, b)
      ta, tb = PEOPLE[a][:type], PEOPLE[b][:type]
      return 0.0 if !ta || !tb
      return (@edges ||= {})[[a, b]] ||= begin
        hit = lambda { |x, y| Effectiveness.calculate(x, y).to_f / Effectiveness::NORMAL_EFFECTIVE <=> 1.0 }
        (hit.call(ta, tb) - hit.call(tb, ta)) * TYPE_EDGE / 2
      end
    end

    # One match between two of them: [winner, loser, by how much]
    def match(a, b, want, tired)
      form = lambda { |x, y|
        n = PEOPLE[x][:strength] + want[x] * WANT + edge(x, y) - tired[x]
        n -= PLATE_GONE if plate_gone?(x)
        n += OLD_SCORE if ((TIES[x] || {})[y] || 0) < 0 && want[x] > want[y]
        n
      }
      fa, fb = form.call(a, b), form.call(b, a)
      win, lose = (fa == fb) ? ([a, b].sort_by { |w| [-want[w], PEOPLE.keys.index(w)] }) : (fa > fb ? [a, b] : [b, a])
      return [win, lose, (fa - fb).abs]
    end

    # The whole thing: { :foes => [four people], :beat => { round => [[winner, loser], ...] }, :why => { person => reason },
    #                    :seeds => [fifteen people], :lead, :want => { person => how much } }
    def make
      done = deeds
      f = feelings(done)
      want = f.to_h { |w, v| [w, wants(w, v[:heat])] }
      want[should] += HEAD_START[should] if should
      seeds = PEOPLE.keys.select { |w| can_enter?(w) }.sort_by { |w| [-want[w], PEOPLE.keys.index(w)] }.first(15)
      card = PLACES.map { |s| s.nil? ? :YOU : seeds[s - 1] }
      # The Champion isn't drawn into the challenger's quarter: he can't come before the semi-final. (He stood in round one in 3%
      # of a sums-keeper's stories and round two in 11%, and a prepared team beats him 3% of the time there: PF-51.) He trades
      # places with the least keen of the next quarter, and still has to win his way to you.
      if (at = card.index(:HARLAN)) && at.between?(1, 3) && card[7]
        card[at], card[7] = card[7], card[at]
      end
      tired = Hash.new(0.0)
      foes = []
      beat = {}
      (1..4).each do |r|
        beat[r] = []
        card = card.each_slice(2).map do |a, b|
          if a == :YOU
            foes << b
            next a
          end
          win, lose, by = match(a, b, want, tired)
          tired[win] += TIRED if by < CLOSE
          beat[r] << [win, lose]
          win
        end
      end
      return { :foes => foes, :beat => beat, :why => reasons(foes, f, done), :seeds => seeds, :lead => Prismfall::Beliefs.lead,
               :want => want.transform_values { |v| v.round(1) } }
    end

    # What each of the four says brought them: { :deed, :via (who told them, or nil), :tone => :bond / :grudge / :respect / :need }.
    # One of the things that really did (at least NEARLY as much as the biggest), in the mood those things leave them in. Two things you
    # did count for more together, and the four name four different things: somebody who's been beaten to it says the next thing,
    # and changes mood for it if they have to. nil only when nothing you did reaches them.
    def reasons(foes, f, done)
      said = []
      return foes.to_h do |who|
        can = f[who][:why].select { |id, n| n > 0 && (pulls[id][who][:via] ? HEARD[id] : (WORDS[who] || {})[id]) }
        next [who, nil] if can.empty?
        near = can.select { |_id, n| n >= can.values.max * NEARLY }
        angry = near.sum { |id, n| tone(id, who) == :grudge ? n : -n } > 0      # a dozen small kindnesses don't make up for the bridge
        mood, other = near.partition { |id, _n| (tone(id, who) == :grudge) == angry }
        can = [mood, other].map { |x| x.reject { |id, _n| said.include?(id) } }.find { |x| !x.empty? } || near.to_a
        id = can.max_by { |x, n| [Math.sqrt(n) * (PATTERNS[x] ? TOGETHER : 1.0) * (0.7 + "#{who}#{x}#{done.join}".sum % 61 / 100.0), pulls.keys.index(x)] }[0]
        said << id
        [who, { :deed => id, :via => pulls[id][who][:via], :tone => tone(id, who) }]
      end
    end

    def tone(id, who); return FEELINGS.max_by { |k| pulls[id][who][k] }; end

    # Made once, the first time anybody asks (Harlan on his bench the night before, or the first round), and kept.
    def draw
      n = Prismfall.state.narrative
      d = n[:festival_web]
      n[:festival_web] = d = make if !d.is_a?(Hash) || !d[:foes] || d[:foes].any? { |w| !PEOPLE[w] }
      return d
    end

    def playing?(who = :HARLAN); return draw[:seeds].include?(who); end

    #--- on the floor ------------------------------------------------------------------------------------------------------------
    def name(who); return PEOPLE[who][:name]; end

    # Who they put out to get here (from round two on)
    def beaten_by(who, round)
      return nil if round < 2
      hit = draw[:beat][round - 1].find { |w, _l| w == who }
      return hit ? hit[1] : nil
    end

    def card(who)
      c = PEOPLE[who][:card]
      return c.is_a?(Proc) ? c.call : c
    end

    # What they open with: the thing you did, or the thing they heard you did and who from.
    def opening(who)
      w = draw[:why][who]
      return WORDS[who][:hello] if !w
      return WORDS[who][w[:deed]] || WORDS[who][:hello] if !w[:via]
      foe = (TIES[who][w[:via]] || 0) < 0
      lines = HEARSAY[who][foe ? "foe_#{w[:tone]}".to_sym : w[:tone]] || HEARSAY[who][:respect]
      return lines.map { |t| t.gsub("{1}", short(w[:via])).gsub("{2}", told_by(w[:via], HEARD[w[:deed]])) }
    end

    # Somebody passing on what you did to them doesn't say their own name ("Reid told me you covered for him").
    HE  = %i[REID VEX HOLLIS KAITO HARLAN ROMAN ORIN MAGNUS BASTIAN].freeze
    SHE = %i[ILANA JUNO ASTRID ANJA MILA TAMSIN MAREN SIGRUN].freeze
    def told_by(via, text)
      sub, obj, own = HE.include?(via) ? %w[he him his] : SHE.include?(via) ? %w[she her her] : nil
      return text if !sub
      me = Regexp.escape(short(via))
      return text.sub(/\A#{me}\b(?!')/, sub).gsub(/\b#{me}'s\b/, own).sub(/\byou and #{me}\b/, "you and #{sub}").gsub(/\b#{me}\b/, obj)
    end

    def short(who); return PEOPLE[who][:says].sub(/\A(Captain|Prof\.|Champion|Ember-Marshal|Flood-Marshal) /, ""); end

    def angry?(who); return (draw[:why][who] || {})[:tone] == :grudge; end

    # When they've lost. The last line of the final is Harlan's, whoever it was: he crowns you (the event has it).
    def closing(who, n)
      w = WORDS[who]
      return [] if n == 4 && who == :HARLAN
      return (angry?(who) ? w[:crowned_cold] : nil) || w[:crowned] if n == 4
      return (angry?(who) ? w[:beaten_cold] : nil) || w[:beaten]
    end

    def lines(ary); (ary || []).each { |t| pbMessage(t) }; end

    # Somebody in the tunnel, the stands or the commentary box, while they walk on (084): the first that fits
    def chatter(who, n)
      hit = CHATTER.find { |c| c[:if].call(who, n) }
      return hit ? hit[:say] : []
    end

    # One round, start to finish, true on a win. 1 the last sixteen, 2 the quarters, 3 the semis, 4 the final.
    def round(n)
      who = draw[:foes][n - 1]
      if n == 1 && !draw[:greeted]                     # Harlan, from the dais: the ring's in the way, so nobody can walk up and ask him
        draw[:greeted] = true
        lines(harlan_says(:dais))
      end
      lines([ROUND[n]])
      lines([news(n)]) if news(n)
      out = beaten_by(who, n)
      lines([card(who)])
      Floor.enter(who)
      lines([_INTL("Stadium Announcer: {1} put out {2} to be here.", name(who), name(out))]) if out
      lines(chatter(who, n))
      lines((who == :HARLAN) ? HARLAN_FINAL : harlan_waits) if n == 4
      lines(opening(who))
      harlan_ready if who == :HARLAN
      won = fight(who, n)
      return false if !won
      lines(closing(who, n))
      Floor.leave(who) if who != :HARLAN || n < 4
      return true
    end

    def fight(who, n)
      setBattleRule("field", :PRISM_ARENA)
      self.fighting = n
      type, tname, version = PEOPLE[who][:trainer]
      version += 100 if n == 4 && who != :HARLAN && Prismfall::Difficulty.standard?     # the final: their Hard team, on Standard too
      return Prismfall::RivalMemory.duel(type, tname, version) if PEOPLE[who][:companion] && defined?(Prismfall::RivalMemory)
      return TrainerBattle.start(type, tname, version)
    ensure
      self.fighting = nil
    end

    #--- Harlan: what the throne left him with (Ch12), whoever's match it is ----------------------------------------------------
    def throne; return Prismfall::Choices.get(:ch12_throne); end

    # On his bench the night before, and from the dais as you walk in: is he playing, and how is he?
    def harlan_says(where)
      say = HARLAN_AT[where]
      return (playing? ? say[:plays] : say[:sits])[throne] || (playing? ? say[:plays] : say[:sits])[nil]
    end

    def harlan_waits
      return HARLAN_WAITS_BEATEN if draw[:foes].first(3).include?(:HARLAN)
      return HARLAN_WAITS[throne] || HARLAN_WAITS[nil]
    end

    # His match: how he is today, and Zygarde. After you went to him or the Plate it came apart, and the last of it
    # turns up now, over the seats. After you went to Zygarde it was never in pieces.
    def harlan_ready
      lines(HARLAN_BODY[throne]) if HARLAN_BODY[throne]
      if [:harlan, :plate].include?(throne)
        Floor.pieces
        lines(HARLAN_PIECES)
      end
      Floor.complete
      lines(HARLAN_COMPLETE)
    end

    # The biggest thing that happened on the rest of the card since your last match: the best-seeded to go out
    def news(n)
      return nil if n < 2
      d = draw
      win, lose = d[:beat][n - 1].reject { |w, _l| w == d[:foes][n - 1] }.min_by { |_w, l| d[:seeds].index(l) }
      return win ? _INTL("Stadium Announcer: And if you've just joined us, {1} is out! {2} won it.", name(lose), name(win)) : nil
    end

    def fighting; return @fighting; end
    def fighting=(n); @fighting = n; end

    #--- the people on the map (story_zzz_festival_web.py puts the empty events there). No events, no staging. -------------------
    module Floor
      FOE    = "RB Festival opponent"
      DAIS   = "RB Harlan (Festival dais)"
      ZYG    = "RB Zygarde (Festival dais)"
      PIECES = { "RB Zygarde piece W" => PBMoveRoute::RIGHT, "RB Zygarde piece E" => PBMoveRoute::LEFT }.freeze
      R      = PBMoveRoute

      module_function

      def find(name)
        evs = ($game_map && $game_map.respond_to?(:events)) ? $game_map.events : nil
        return evs ? evs.values.find { |e| e.name == name } : nil
      end

      # { event => move route }: everybody sets off together, and we wait until they're there (never more than a few seconds).
      def go(routes)
        routes = routes.select { |e, _r| e }
        return if routes.empty?
        routes.each { |e, r| pbMoveRoute(e, r) }
        240.times do
          break if routes.keys.none?(&:move_route_forcing)
          Graphics.update; Input.update; pbUpdateSceneMap
        end
      end

      # They come out onto the ring from the side, and Harlan steps back to give them the floor. If it's him, he steps down.
      def enter(who)
        return go({ find(DAIS) => [R::DOWN] }) if who == :HARLAN
        sprite = FestivalWeb::PEOPLE[who][:sprite] || who.to_s
        go({ find(FOE)  => [R::OPACITY, 0, R::GRAPHIC, sprite, 0, 6, 0, R::OPACITY, 90, R::RIGHT, R::OPACITY, 180, R::RIGHT, R::OPACITY, 255, R::RIGHT, R::RIGHT, R::TURN_DOWN],
             find(DAIS) => [R::UP, R::TURN_DOWN] })
      end

      # ... and go again once they've lost, back to where they started, so the next one can come out.
      def leave(who)
        return go({ find(DAIS) => [R::UP, R::TURN_DOWN] }) if who == :HARLAN
        go({ find(FOE)  => [R::LEFT, R::LEFT, R::OPACITY, 180, R::LEFT, R::OPACITY, 90, R::LEFT, R::OPACITY, 0],
             find(DAIS) => [R::DOWN] })
      end

      # The last of Zygarde, in over the seats from both sides.
      def pieces
        pbSEPlay("Cries/ZYGARDE")
        go(PIECES.to_h { |name, way| [find(name), [R::OPACITY, 255, R::CHANGE_SPEED, 5] + [way] * 8] })
      end

      def complete
        $game_screen.start_flash(Color.new(120, 255, 160, 200), 12) if $game_screen
        pbSEPlay("Cries/ZYGARDE")
        go(PIECES.keys.to_h { |name| [find(name), [R::OPACITY, 0]] }.merge(find(ZYG) => [R::GRAPHIC, "Followers/ZYGARDE", 0, 2, 0]))
      end
    end
  end
end
