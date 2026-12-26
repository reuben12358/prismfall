#===============================================================================
# Prismfall Core - 052 Reboot tallies (story reboot Rev 2.1, PROPOSAL.md section 12; Claude 2026-12-15)
#-------------------------------------------------------------------------------
# Four story outcomes in the reboot hang on a tally. Each tally reads only choice keys (Prismfall::Choices), never how a
# battle went, so any branch can be replayed from a chapter save and walked by tools/harness/visual/run_chain.sh:
#   plates_lost      the Plates Orin holds by the end of Act IV
#   turned_out       who comes when he tries to light the Crucible early: the people you stood with
#   ignition?        he holds 7 or more and nobody comes: the Premature Crucible Ignition Game Over
#   roman_clean?     you never lied on Reid's Bridge and never let a Plate go (the Ch15 Clean Deal also needs the win)
#   astrid_respect?  you didn't back Hollis at the Ch10 standoff, and the White Banner quest is done (the Ch18 ceasefire)
#   outer_autonomy   choices for the outer towns; at 3 or more the Plates part seven ways in the ending (Core 099). It was the gate
#                    of The Seven Hearths until 2026-12-27; who you became picks the ending now
#   tessa_splits?    she leaves for the outer resistance at the Ch10 standoff
# Until 2026-12-23 ignition? was plates_lost >= 8, and that was a trap for kind players: standing with the dockers, holding
# Verdance's gates and riding for Frostwick lost three Plates, so helping everybody ended the game and handing Orin all
# he asked for didn't. Now the people you stood with turn out in Ch16 and hold it down, and the Game Over belongs to the
# player nobody comes for (tools/audit/plate_ledger.py).
# No choice warns before it (Reuben, 2026-12-19: no warning before a game over). The Game Over this earns fires
# chapters later, so the game keeps a save per chapter to go back to (Core 056).
# On the Ruin Route (:ch12_ruin_ponr = :ruin) you hold the Plates yourself, so the ledger doesn't apply.
# The keys aren't registered in 012_Narrative_Data.rb until the reboot's chapters are built; until then every tally reads
# "no choice made".
#===============================================================================
module Prismfall
  module Tallies
    IGNITION_AT = 7
    # Lost by the end of Act IV whatever you do.
    PLATES_ALWAYS = [:ZAP, :INSECT, :EARTH, :IRON]
    # Lost on a choice: plate => [key, value (or values) it is lost on].
    PLATES_ON = {
      :SPLASH => [:ch1_tide_stone, :turned_in],
      :FIST   => [:ch8_reids_bridge, :let_cross],
      :MEADOW => [:ch9_siege, :gates],
      :ICICLE => [:ch10_mila_split, [:save_frostwick, :reid_returns]]     # Reid has one sled-pack: the town or the crate
    }
    # Lost unless: plate => [key, the one value that keeps it].
    PLATES_UNLESS = {
      :TOXIC => [:ch6_mirefen_strike, :third_road],
      :MIND  => [:ch12_throne, :plate]
    }
    # Who turns out in Ch16 => [key, the values they'd turn out for].
    TURN_OUT = {
      :nadir     => [:ch6_mirefen_strike, [:strike, :third_road]],
      :verdance  => [:ch9_siege, [:gates, :juno]],
      :frostwick => [:ch10_mila_split, [:save_frostwick, :reid_returns]]
    }

    def self.choice(key)
      return nil if !defined?(Prismfall::Choices)
      return Prismfall::Choices.get(key)
    end

    def self.chose?(key, value)
      return choice(key) == value
    end

    def self.ruin?
      return chose?(:ch12_ruin_ponr, :ruin)
    end

    def self.plate_lost?(plate)
      return true if PLATES_ALWAYS.include?(plate)
      return !chose?(*PLATES_UNLESS[plate]) if PLATES_UNLESS[plate]
      rule = PLATES_ON[plate]
      return rule ? Array(rule[1]).include?(choice(rule[0])) : false
    end

    def self.plates_lost
      return (PLATES_ALWAYS + PLATES_UNLESS.keys + PLATES_ON.keys).select { |p| plate_lost?(p) }
    end

    # Who comes when he tries to light it early: :nadir, :verdance, :frostwick.
    def self.turned_out
      return TURN_OUT.select { |_who, (key, values)| values.include?(choice(key)) }.keys
    end

    def self.turned_out?(who)
      return turned_out.include?(who)
    end

    # The end-of-Act-IV check: he has enough, and there's nobody to stop him.
    def self.ignition?
      return false if ruin?
      return turned_out.empty? && plates_lost.length >= IGNITION_AT
    end

    # He tries it anyway, and they won't let him.
    def self.held_down?
      return !ruin? && !turned_out.empty?
    end

    # Before a choice that can lose a Plate: this one would reach the Game Over.
    def self.warn_plate?
      return !ruin? && turned_out.empty? && plates_lost.length >= IGNITION_AT - 1
    end

    def self.roman_clean?
      return !chose?(:ch8_reids_bridge, :cover) && !chose?(:ch8_reids_bridge, :let_cross)
    end

    def self.astrid_respect?(white_banner_done)
      return !chose?(:ch10_standoff, :hollis) && !!white_banner_done
    end

    def self.outer_autonomy
      n = 0
      n += 1 if chose?(:ch1_tide_stone, :deal)
      n += 1 if chose?(:ch6_mirefen_strike, :strike)
      n += 1 if chose?(:ch10_standoff, :astrid)
      n += 1 if chose?(:ch10_mila_split, :save_frostwick) || chose?(:ch10_mila_split, :reid_returns)
      return n
    end

    def self.tessa_splits?
      return true if chose?(:ch8_reids_bridge, :cover)
      return chose?(:ch1_tide_stone, :turned_in) && chose?(:ch6_mirefen_strike, :convoy)
    end
  end
end
