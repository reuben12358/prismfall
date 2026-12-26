#===============================================================================
# Every history that reaches the Festival, for run_festival_web.rb and tools/audit/festival_web.rb (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# A history is what a player answered in Chapters 1 to 18. The story's eleven decisions are taken in every combination a save
# can really hold; what's around them (Vex's five offers, the side quests, the early fights, the faces met on the road, whether
# Roman was beaten) is drawn with a fixed seed, from a player who does nearly nothing to one who does everything. Writing a
# save for each would take hours, so the real readers (Choices.get, pfm?, EarlyFaces.result, FamiliarFaces.met?) look at this
# stand-in ledger while `standing_in` runs. Everything above them is the game's own code.
#===============================================================================
module Histories
  W    = Prismfall::FestivalWeb
  T    = Prismfall::Tallies
  KEYS = Prismfall::Narrative::CHOICES
  MAIN = %i[ch1_tide_stone ch2_moths ch4_lumen_split ch6_mirefen_strike ch8_reids_bridge ch9_siege ch10_standoff ch10_mila_split ch10_kyogre ch11_broadcast ch12_throne].freeze
  VEX  = Prismfall::Tipping::OFFERS.keys.freeze
  FLAGS = (W::DEEDS.values.map { |d| d[:if] }.grep(Symbol) + [:octave_1_done] + (2..8).map { |i| :"rb_octave#{i}_done" }).freeze
  FACES = Prismfall::FamiliarFaces::CAMEOS.keys.freeze
  EARLY = Prismfall::EarlyFaces::FIGHTS.keys.freeze

  class << self
    attr_accessor :held, :flags, :early, :met

    def standing_in
      swap = [[Prismfall::Choices, :get, proc { |k| Histories.held[k] }], [Prismfall::EarlyFaces, :result, proc { |id| Histories.early[id] }],
              [Prismfall::FamiliarFaces, :met?, proc { |id| Histories.met[id] ? true : false }]]
      swap.each { |m, name, body| m.singleton_class.send(:alias_method, :"__hist_#{name}", name); m.singleton_class.send(:define_method, name, &body) }
      Object.send(:alias_method, :__hist_pfm?, :pfm?) if Object.private_method_defined?(:pfm?) || Object.method_defined?(:pfm?)
      Object.send(:define_method, :pfm?) { |k| Histories.flags[k] ? true : false }
      yield
    ensure
      swap.each { |m, name, _b| m.singleton_class.send(:alias_method, name, :"__hist_#{name}") }
      Object.send(:alias_method, :pfm?, :__hist_pfm?) if Object.method_defined?(:__hist_pfm?) || Object.private_method_defined?(:__hist_pfm?)
    end

    # Ch10's split road: Reid only rides in if you covered for him, and then he takes the town or the crate for you (2026-12-27)
    def split_ok?(h); return h[:ch10_mila_split] == :stop_solis || (h[:ch10_mila_split] == :reid_returns) == (h[:ch8_reids_bridge] == :cover); end

    # The answers a save can hold together: Reid only comes back if you covered for him, and nobody gets past Chapter 16
    # when Orin lights it and nobody comes.
    def all
      keep = held
      ret = MAIN.map { |k| KEYS[k][:values] }.then { |v| v[0].product(*v[1..]) }.map { |vs| MAIN.zip(vs).to_h }.select do |h|
        self.held = h
        split_ok?(h) && !T.ignition?
      end
      self.held = keep
      return ret
    end

    # The rest of a player around a history: { :vex, :flags, :early, :met, :beat_roman }
    def around(rng, much = rng.rand)
      return { :vex => VEX.to_h { |k| [k, rng.rand < 0.5 ? :took : :left] }, :flags => FLAGS.to_h { |f| [f, rng.rand < much] },
               :met => FACES.to_h { |f| [f, rng.rand < much] }, :early => EARLY.to_h { |f| [f, rng.rand < much ? (rng.rand < 0.5 ? :won : :lost) : nil] },
               :beat_roman => rng.rand < 0.5 }
    end

    # Hold it: the ledger as the story would have left it by Chapter 19
    def hold(h, a)
      self.held = h.merge(a[:vex] || {}).merge(:ch12_ruin_ponr => :canon)
      self.flags = (a[:flags] || {}).dup
      flags[:sq_mirefen_filters_done] = true if h[:ch6_mirefen_strike] == :third_road        # the answer needs all three towers
      flags[:sq_wreckers_cache_opened] = false if h[:ch1_tide_stone] != :turned_in           # ... and the box needs the Harbour Office's key
      self.early = a[:early] || {}
      self.met = a[:met] || {}
      held[:ch15_roman_deal] = (T.roman_clean? && a[:beat_roman]) ? :clean : :backs_orin
      held[:ch18_front] = :hold_line if !T.astrid_respect?(flags[:sq_bone_carters_banner_done])
      return held
    end

    # The same player with one answer changed
    def changes(h, a)
      ret = []
      MAIN.each do |k|
        (KEYS[k][:values] - [h[k]]).each do |v|
          g = h.merge(k => v)
          next if k == :ch10_mila_split && !split_ok?(g)                          # who's there to ask is the bridge's
          if k == :ch8_reids_bridge && h[:ch10_mila_split] != :stop_solis         # the town, whoever got there
            g[:ch10_mila_split] = (v == :cover) ? :reid_returns : :save_frostwick
          end
          ret << [k, g, a]
        end
      end
      VEX.each { |k| ret << [k, h, a.merge(:vex => a[:vex].merge(k => a[:vex][k] == :took ? :left : :took))] }
      ret << [:beating_roman, h, a.merge(:beat_roman => !a[:beat_roman])] if h[:ch8_reids_bridge] == :turn_in
      return ret
    end

    # The numbers of design/FESTIVAL_WEB.md. `every`: how often the one-answer-changed question is asked.
    def measure(seed: 23, every: 15)
      m = { :n => 0, :last => Hash.new(0), :met => Hash.new { |x, k| x[k] = [0] * 4 }, :lead => Hash.new { |x, k| x[k] = Hash.new(0) }, :flip => Hash.new { |x, k| x[k] = [0, 0, 0] },
            :mood => Hash.new { |x, k| x[k] = Hash.new(0) }, :said => Hash.new(0), :twice => 0, :silent => 0, :same => 0, :heat => Hash.new { |x, k| x[k] = [] },
            :by => Hash.new { |x, k| x[k] = Hash.new(0) }, :brackets => Hash.new(0), :odd => [] }
      rng = Random.new(seed)
      standing_in do
        all.each_with_index do |h, i|
          a = around(rng)
          hold(h, a)
          d = W.make
          m[:n] += 1
          f = d[:foes]
          m[:last][f[3]] += 1
          m[:lead][d[:lead]][f[3]] += 1
          m[:brackets][f] += 1
          f.each_with_index { |w, r| m[:met][w][r] += 1 }
          m[:odd] << h if f.uniq.length != 4 || f.any?(&:nil?)
          m[:odd] << h if d[:seeds].include?(:HARLAN) && d[:lead] != :sums || d[:seeds].include?(:ROMAN) && held[:ch15_roman_deal] != :clean
          m[:twice] += 1 if d[:why].values.compact.map { |y| y[:deed] }.uniq.length < 4
          f.each do |w|
            y = d[:why][w]
            next m[:silent] += 1 if !y
            m[:mood][w][y[:tone]] += 1
            m[:said][[w, y[:deed], y[:via] ? :heard : :did]] += 1
          end
          h.each { |k, v| m[:by][[k, v]][f[3]] += 1 }
          W.feelings.each { |w, v| m[:heat][w] << v[:heat] }
          next if i % every != 0
          changes(h, a).each do |k, g, b|
            hold(g, b)
            e = W.make[:foes]
            m[:flip][k][0] += 1
            m[:flip][k][1] += 1 if e != f
            m[:flip][k][2] += 1 if e[3] != f[3]
          end
        end
      end
      return m
    end

    def usual(m); return m[:heat].transform_values { |a| x = a.sum / a.length; [x, Math.sqrt(a.sum { |v| (v - x)**2 } / a.length)] }; end
    def pc(n, of); return 100.0 * n / of; end

    def report(m)
      n = m[:n]
      out = ["#{n} histories, #{m[:brackets].length} different sets of four in order"]
      out << "last overall: " + m[:last].sort_by { |_k, v| -v }.map { |k, v| "%s %.1f%%" % [k.capitalize, pc(v, n)] }.join(", ")
      ok = m[:lead].sum { |l, c| c[W::SHOULD[l]] }
      out << "the one who should be last is last: %.1f%%" % pc(ok, n)
      m[:lead].sort_by { |l, _c| W::SHOULD.keys.index(l) }.each do |l, c|
        t = c.values.sum
        out << "  %-7s (%.0f%% of histories, should be %s): %s" % [l, pc(t, n), W::SHOULD[l].capitalize, c.sort_by { |_k, v| -v }.first(8).map { |k, v| "%s %.0f%%" % [k.capitalize, pc(v, t)] }.join(", ")]
      end
      out << "who you meet (last sixteen, quarter, semi, final | at all | in anger):"
      W::PEOPLE.keys.sort_by { |w| -m[:met][w].sum }.each do |w|
        t = m[:met][w].sum
        out << "  %-10s %s | %5.1f%% | %3.0f%%" % [w.capitalize, m[:met][w].map { |v| "%5.1f%%" % pc(v, n) }.join(" "), pc(t, n), pc(m[:mood][w][:grudge], [t, 1].max)]
      end
      out << "one answer changed, everything else the same (the bracket changes, the final changes):"
      m[:flip].each { |k, (t, a, b)| out << "  %-20s %5.1f%%  %5.1f%%" % [k, pc(a, t), pc(b, t)] }
      top = m[:by].map { |k, c| w, v = c.max_by { |_x, y| y }; [k, w, pc(v, c.values.sum)] }.max_by { |x| x[2] }
      out << "the most any single answer settles the final: %s=%s, %s in %.0f%%" % [*top[0], top[1].capitalize, top[2]]
      out << "four different things named: %.1f%%; somebody with nothing to say: %d; heard from somebody else: %.1f%%" %
             [pc(n - m[:twice], n), m[:silent], pc(m[:said].sum { |(_w, _d, k), v| k == :heard ? v : 0 }, 4.0 * n)]
      return out
    end
  end
end
