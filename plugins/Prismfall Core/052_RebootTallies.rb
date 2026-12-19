#===============================================================================
# Prismfall Core - 052 Reboot tallies (story reboot Rev 2.1, PROPOSAL.md section 12; Claude 2026-12-15)
#-------------------------------------------------------------------------------
# Four story outcomes in the reboot hang on a tally. Each tally reads only choice keys (Prismfall::Choices), never how a
# battle went, so any branch can be replayed from a chapter save and walked by tools/harness/visual/run_chain.sh:
#   plates_lost      the Plates Orin holds by the end of Act IV; 8 or more is the Premature Crucible Ignition Game Over
#   roman_clean?     you never lied on Reid's Bridge and never let a Plate go (the Ch15 Clean Deal also needs the win)
#   astrid_respect?  you didn't back Hollis at the Ch10 standoff, and the White Banner quest is done (the Ch18 ceasefire)
#   outer_autonomy   choices for the outer towns; 3 or more opens The Seven Hearths ending
#   tessa_splits?    she leaves for the outer resistance at the Ch10 standoff
# Each choice whose Plate would be the eighth shows a WARNING box first (plate_risk?(key); wired 2026-12-19: until
# then nothing called warn_plate? and the Game Over arrived unannounced).
# On the Ruin Route (:ch12_ruin_ponr = :ruin) you hold the Plates yourself, so the ledger doesn't apply.
# The keys aren't registered in 012_Narrative_Data.rb until the reboot's chapters are built; until then every tally reads
# "no choice made".
#===============================================================================
module Prismfall
  module Tallies
    IGNITION_AT = 8
    # Lost by the end of Act IV whatever you do.
    PLATES_ALWAYS = [:ZAP, :INSECT, :EARTH, :MIND, :IRON]
    # Lost on a choice: plate => [key, value it is lost on] (Toxic: lost unless the third road was taken).
    PLATES_ON = {
      :SPLASH => [:ch1_tide_stone, :turned_in],
      :FIST   => [:ch8_reids_bridge, :let_cross],
      :MEADOW => [:ch9_siege, :gates],
      :ICICLE => [:ch10_mila_split, :save_frostwick]
    }
    TOXIC_SAFE = [:ch6_mirefen_strike, :third_road]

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
      return !chose?(*TOXIC_SAFE) if plate == :TOXIC
      rule = PLATES_ON[plate]
      return rule ? chose?(*rule) : false
    end

    def self.plates_lost
      return (PLATES_ALWAYS + [:TOXIC] + PLATES_ON.keys).select { |p| plate_lost?(p) }
    end

    # The end-of-Act-IV check.
    def self.ignition?
      return false if ruin?
      return plates_lost.length >= IGNITION_AT
    end

    # Before a choice that can lose a Plate: warn when this one would reach the Game Over.
    def self.warn_plate?
      return !ruin? && plates_lost.length >= IGNITION_AT - 1
    end

    # Before one choice (by its key): would its Plate-losing pick be the eighth? The WARNING box at Reid's Bridge, the
    # siege of Verdance and the Ice Vault reads this (story_zzz_plate_warnings.py), so the Game Over at the end of
    # Act IV is never a surprise six chapters after the pick that caused it. A choice not yet made loses nothing here.
    def self.plate_risk?(key)
      return false if ruin?
      plate = (key == TOXIC_SAFE[0]) ? :TOXIC : PLATES_ON.keys.find { |p| PLATES_ON[p][0] == key }
      return false if !plate
      others = plates_lost - [plate]
      others -= [:TOXIC] if choice(TOXIC_SAFE[0]).nil?
      return others.length + 1 >= IGNITION_AT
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

    def self.seven_hearths?
      return outer_autonomy >= 3
    end

    def self.tessa_splits?
      return true if chose?(:ch8_reids_bridge, :cover)
      return chose?(:ch1_tide_stone, :turned_in) && chose?(:ch6_mirefen_strike, :convoy)
    end
  end
end
