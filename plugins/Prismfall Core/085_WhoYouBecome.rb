#===============================================================================
# Prismfall Core - 085 Who you become (Claude, 2026-12-23; design/WHO_YOU_BECOME.md)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-23: "you tell me what are the possible routes the player character is supposed to psychologically go
# down based on the decisions made by them in acts 1-2-3 until the 'point of no return'".
#
# Once nobody's in charge that you can trust, what do you trust instead? Every decision of Acts I to III leans on one of
# three answers:
#   :people  "I'll look after them."          Reid's, taken too far.
#   :sums    "Somebody has to do the sums."    Orin's.
#   :land    "It isn't up to us."              Astrid's.
# (Ruin, "what's one more?", isn't a fourth: it can happen to any of the three. It's Core 079's weight.)
#
# The three decisions about Pokemon (Ch2's moths, Ch10's Kyogre, Ch12's throne) are registered here, with the siege's third
# answer and Ch11's broadcast. Nothing in Acts I to III shows this score or changes because of it: people answer what you DID, one choice at a
# time. It is here for the endings to read. Ties go to what you did at the throne, then to the latest thing you did.
#
# Scenes: mapgen/layouts/story_zzz_who_you_become.py. Test: tools/harness/run_who_you_become.rb.
#===============================================================================
module Prismfall
  module Beliefs
    # In the order they're asked. [choice key, value] => { belief => weight }
    WEIGHTS = {
      :ch1_tide_stone     => { :turned_in => { :sums => 1 }, :deal => { :land => 1 } },
      :ch2_moths          => { :them => { :people => 2 }, :proof => { :sums => 2 }, :tamsin => { :land => 2 } },
      :ch4_lumen_split    => { :hold_square => { :people => 2 }, :rush_vault => { :sums => 1 } },
      :ch6_mirefen_strike => { :strike => { :land => 2 }, :convoy => { :sums => 2 }, :third_road => { :people => 2 } },
      :ch8_reids_bridge   => { :turn_in => { :sums => 1 }, :cover => { :people => 2 }, :let_cross => { :land => 2 } },
      :ch9_siege          => { :gates => { :people => 2 }, :vault => { :sums => 2 }, :juno => { :land => 2 } },
      :ch10_standoff      => { :astrid => { :people => 1, :land => 1 }, :mediate => { :land => 2 }, :hollis => { :sums => 2 } },
      :ch10_mila_split    => { :save_frostwick => { :people => 2 }, :stop_solis => { :sums => 2 }, :reid_returns => { :people => 1 } },
      :ch10_kyogre        => { :sea => { :people => 2 }, :sleep => { :sums => 2 }, :stay => { :land => 2 } },
      :ch11_broadcast     => { :all => { :sums => 2 }, :spare => { :people => 2 }, :mila => { :land => 2 } },
      :ch12_throne        => { :harlan => { :people => 3 }, :plate => { :sums => 3 }, :zygarde => { :land => 3 } }
    }.freeze
    ALL = [:people, :sums, :land].freeze

    module_function

    def score
      s = { :people => 0, :sums => 0, :land => 0 }
      WEIGHTS.each { |key, by| (by[Prismfall::Choices.get(key)] || {}).each { |b, n| s[b] += n } }
      return s
    end

    # Which of the three you are. nil only if nothing has been asked yet.
    def lead
      s = score
      top = s.values.max
      return nil if top == 0
      level = ALL.select { |b| s[b] == top }
      return level[0] if level.length == 1
      WEIGHTS.keys.reverse_each do |key|           # the throne is the last one asked
        said = (WEIGHTS[key][Prismfall::Choices.get(key)] || {}).select { |b, _n| level.include?(b) }
        return said.max_by { |_b, n| n }[0] if said.length == 1
      end
      return level[0]
    end
  end
end

Prismfall::Narrative::CHOICES.merge!({
  :ch2_moths   => { :values => [:them, :proof, :tamsin], :once => true, :description => "Ch2: the moths in the shrine's cages - let them out, wait for the cart, or tell Tamsin" },
  :ch9_siege   => { :values => [:vault, :gates, :juno], :once => true, :description => "Ch9: the siege of Verdance - the vault, the gates, or let Juno call it" },
  :ch10_kyogre => { :values => [:sea, :sleep, :stay], :once => true, :description => "Ch10: Kyogre, after - open the sea wall, put it back to sleep, or leave it be" },
  :ch11_broadcast => { :values => [:all, :spare, :mila], :once => true, :description => "Ch11: does Mila say Reid's name on the air - all of it, leave him out, or it's her broadcast" },
  :ch12_throne => { :values => [:harlan, :plate, :zygarde], :once => true, :description => "Ch12: you can only reach one - Harlan, the Mind Plate, or Zygarde" }
}) if defined?(Prismfall::Narrative::CHOICES)
