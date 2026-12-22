#===============================================================================
# Prismfall Core - 082 The web: who you face at the Festival (Claude, 2026-12-23; design/FESTIVAL_WEB.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-23: "i want all choices to play a part in the decision of which people we fight for our rounds" / "we have so
# many characters in our story, gym leaders, companions, side characters, so many of them can easily be competitors" / "I need
# an entire complicated web system for this selection, the more complicated the better, i want it to be so that your choices are
# the reason for the outcome, not a 1 choice changes 1 fight type situation" / "'ideal ending fights' where based on what story
# path u are, u SHOULD fight this person, but circumstances can lead to differences".
#
#   1. DEEDS     what you did (choices, Vex's offers, side quests, early fights, who you met). Each leaves some people with a
#                feeling about you: bond, grudge or respect.
#   2. TIES      they know each other. A friend's bond or grudge becomes theirs, fainter, and goes one person further, fainter
#                still. An enemy's comes out the other way round.
#   3. PATTERNS  some deeds mean more together than apart.
#   4. THE FIELD the fifteen with the most reason to face you enter with you: sixteen, a real bracket, seeded by reason, the
#                ones with the most of it at the far end. Your path's own rival (FAVOURITE) starts well ahead.
#   5. THE CARD  they fight each other too: how good they are, how much they want you, whose type beats whose, whose Plate is
#                gone, old scores, and what the last match took out of them. You face whoever comes through.
#
# No luck in it: the same story always draws the same bracket. Harlan only enters on the Quiet Vigil. Nothing here reads the
# player's Pokemon. People, ties and deeds: 083_FestivalWeb_People.rb. The event (491): story_zzz_festival_web.py.
# See any bracket: tools/audit/festival_web.rb. Test: tools/harness/run_festival_web.rb.
#===============================================================================
module Prismfall
  module FestivalWeb
    FEELINGS = [:bond, :grudge, :respect].freeze
    HEAT     = { :bond => 0.7, :grudge => 1.1, :respect => 1.0 }.freeze
    PASS     = [0.5, 0.25].freeze     # a feeling handed on once, and twice
    HEAD_START = 6.0                  # the path's own rival
    WANT     = 0.75                   # how much wanting you is worth in a match between two of them
    TYPE_EDGE = 2.0
    PLATE_GONE = 2.0
    OLD_SCORE  = 1.5
    CLOSE = 1.5                       # won by less than this: they come to the next one tired
    TIRED = 1.0
    FAVOURITE = { :open_sky => :REID, :quiet_vigil => :HARLAN, :seven_hearths => :ASTRID }.freeze
    # Sixteen places, you at 0: seeds by how much reason they have (1 is the most, at the far end)
    PLACES = [nil, 15, 7, 8, 4, 11, 3, 12, 1, 14, 6, 9, 2, 13, 5, 10].freeze

    module_function

    #--- what you did ------------------------------------------------------------------------------------------------------
    def did?(cond)
      case cond
      when Proc  then return instance_exec(&cond) ? true : false
      when Array then return Prismfall::Choices.get(cond[0]) == cond[1]
      else            return defined?(pfm?) && pfm?(cond) ? true : false
      end
    end

    def deeds; return DEEDS.select { |_id, d| did?(d[:if]) }.keys; end

    #--- how they feel about it ----------------------------------------------------------------------------------------------
    # person => { :bond, :grudge, :respect, :why => { deed => size }, :from => { person => size } }
    def feelings
      own = PEOPLE.keys.to_h { |w| [w, { :bond => 0.0, :grudge => 0.0, :respect => 0.0, :why => {}, :from => Hash.new(0.0) }] }
      give = lambda { |id, who, how|
        next if !own[who]
        how.each { |f, n| own[who][f] += n }
        own[who][:why][id] = how.sum { |f, n| HEAT[f] * n }
      }
      done = deeds
      done.each { |id| DEEDS[id][:to].each { |who, how| give.call(id, who, how) } }
      PATTERNS.each { |id, p| p[:to].each { |who, how| give.call(id, who, how) } if p[:all].all? { |x| done.include?(x) } && (p[:none] || []).none? { |x| done.include?(x) } }
      ret = own.transform_values { |v| v.dup }
      wave = own.transform_values { |v| FEELINGS.to_h { |f| [f, v[f]] } }
      came = own.keys.to_h { |w| [w, w] }
      PASS.each do |keep|
        nxt = own.keys.to_h { |w| [w, { :bond => 0.0, :grudge => 0.0, :respect => 0.0 }] }
        TIES.each do |who, others|
          others.each do |other, t|
            next if !wave[other] || !nxt[who]
            f = wave[other]
            got = (t > 0) ? { :bond => f[:bond] * t, :grudge => f[:grudge] * t, :respect => f[:respect] * t } :
                            { :bond => f[:grudge] * -t, :grudge => f[:bond] * -t, :respect => 0.0 }
            got.each { |k, n| nxt[who][k] += n }
            ret[who][:from][other] += got.sum { |k, n| HEAT[k] * n } * keep
          end
        end
        nxt.each { |who, f| f.each { |k, n| ret[who][k] += n * keep } }
        wave = nxt
      end
      return ret
    end

    def heat(f); return HEAT.sum { |k, w| f[k] * w }; end

    #--- the field ---------------------------------------------------------------------------------------------------------------
    def favourite; return FAVOURITE[Prismfall::Paths.now]; end

    def can_enter?(who)
      return favourite == :HARLAN if who == :HARLAN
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
      hit = lambda { |x, y| Effectiveness.calculate(x, y).to_f / Effectiveness::NORMAL_EFFECTIVE <=> 1.0 }
      return (hit.call(ta, tb) - hit.call(tb, ta)) * TYPE_EDGE / 2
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

    # The whole thing: { :foes => [four people], :beat => { round => [[winner, loser], ...] }, :want, :why, :path }
    def make
      f = feelings
      want = f.transform_values { |v| heat(v) }
      want[favourite] += HEAD_START
      seeds = PEOPLE.keys.select { |w| can_enter?(w) }.sort_by { |w| [-want[w], PEOPLE.keys.index(w)] }.first(15)
      card = PLACES.map { |s| s.nil? ? :YOU : seeds[s - 1] }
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
      why = foes.to_h { |w| [w, reason(w, f[w])] }
      return { :foes => foes, :beat => beat, :why => why, :path => Prismfall::Paths.now, :seeds => seeds }
    end

    # What brought them: [:deed, id], or [:friend, person] / [:enemy, person] when it's mostly somebody else's story, or nil
    def reason(who, f)
      worded = f[:why].select { |id, n| n > 0 && (WORDS[who] || {})[id] }
      own = worded.max_by { |id, n| [n, DEEDS.keys.index(id) || 99] }
      far = f[:from].max_by { |_w, n| n }
      return [:deed, own[0]] if own && (!far || own[1] >= far[1] * 0.75)
      return [((TIES[who] || {})[far[0]].to_f < 0) ? :enemy : :friend, far[0]] if far && far[1] >= 0.6
      return own ? [:deed, own[0]] : nil
    end

    def draw
      n = Prismfall.state.narrative
      n[:festival_web] = make if !n[:festival_web].is_a?(Hash) || !n[:festival_web][:foes]
      return n[:festival_web]
    end

    #--- on the floor ------------------------------------------------------------------------------------------------------------
    def name(who); return PEOPLE[who][:name]; end

    # Who they put out to get here (from round two on)
    def beaten_by(who, round)
      return nil if round < 2
      hit = draw[:beat][round - 1].find { |w, _l| w == who }
      return hit ? hit[1] : nil
    end

    def opening(who, round)
      kind, x = draw[:why][who]
      return WORDS[who][x] if kind == :deed
      return [say(who, *hearsay(who, kind, x))] + WORDS[who][:hello].last(1) if kind
      return WORDS[who][:hello]
    end

    def lines(ary); ary.each { |t| pbMessage(t) }; end

    # One round, start to finish, true on a win. 1 the last sixteen, 2 the quarters, 3 the semis, 4 the final.
    def round(n)
      who = draw[:foes][n - 1]
      lines((n == 4) ? (who == :HARLAN ? FINAL_HARLAN : FINAL_OTHER) : [ROUND[n]])
      lines([news(n)]) if n > 1 && news(n)
      out = beaten_by(who, n)
      lines([PEOPLE[who][:card]]) if who != :HARLAN || n < 4
      lines([_INTL("Stadium Announcer: {1} put out {2} to be here.", name(who), name(out))]) if out
      lines(CHARM) if who == :REID && did?(:sq_mina_lucky_charm)
      lines(opening(who, n)) if who != :HARLAN || n < 4
      setBattleRule("field", :PRISM_ARENA)
      self.fighting = n
      type, tname, version = PEOPLE[who][:trainer]
      version += 100 if n == 4 && who != :HARLAN && Prismfall::Difficulty.standard?     # the final: their Hard team, on Standard too
      won = (PEOPLE[who][:companion] && defined?(Prismfall::RivalMemory)) ? Prismfall::RivalMemory.duel(type, tname, version) : TrainerBattle.start(type, tname, version)
      return false if !won
      lines(WORDS[who][(n == 4) ? :crowned : :beaten])
      return true
    ensure
      self.fighting = nil
    end

    # The biggest thing that happened on the rest of the card since your last match: the best-seeded to go out
    def news(n)
      d = draw
      win, lose = d[:beat][n - 1].reject { |w, _l| w == d[:foes][n - 1] }.min_by { |_w, l| d[:seeds].index(l) }
      return win ? _INTL("Stadium Announcer: And if you've just joined us, {1} is out! {2} won it.", name(lose), name(win)) : nil
    end

    def fighting; return @fighting; end
    def fighting=(n); @fighting = n; end
  end
end
