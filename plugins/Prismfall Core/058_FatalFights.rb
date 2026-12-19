#===============================================================================
# Prismfall Core - 058 Fights you may not lose (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "i feel like we dont have enough game overs in the game, we should look towards it /
# additionally, we should remove away warnings for game over, its more fun that way".
#
# The reboot had three game overs, all from choices. These are earned in battle: on a reboot save, losing one of the
# fights below is not a blackout. The story it was holding back happens, the Game Over screen says so, and the Ledger
# keeps it. Nothing warns of it.
#
# The screen offers "Stand again" first (not on Hard, not under 'nomercy'): the party is healed and the fight starts
# over, with nothing reloaded and no money lost. On Hard the way back is a save: the last one, or the start of a
# chapter (Core 056).
#
# A fight whose event already lets the story go on after a loss (canLose) is left alone.
#
# The titles and epitaphs here are plain placeholders: the words are Gemini's (gemini_recommends/REVIEW.md,
# 2026-12-19). To add a fight, add a line to TRAINERS or BOSSES and an entry to GAME_OVERS.
#===============================================================================
module Prismfall
  module FatalFights
    # [trainer type, name, version] => game over
    TRAINERS = {
      [:DIRECTOR_ORIN, "Orin", 1]      => :GO_RB_CRUCIBLE_HOLDS,     # Chapter 20
      [:DIRECTOR_ORIN, "Orin", 2]      => :GO_RB_CRUCIBLE_HOLDS,     # Chapter 20, the Ruin Route
      [:COMMANDER_HOLLIS, "Hollis", 3] => :GO_RB_GATES_SHUT          # Chapter 19, the Eighteen Gates
    }
    # boss id => game over (the bound legends; Bosses 124 wraps Prismfall::Bosses.wild_battle with these)
    BOSSES = {
      :GROUDON_UNDERSANDS => :GO_RB_SANDS_RISE,
      :KYOGRE_ISENMAR     => :GO_RB_TIDE_TAKES,
      :ZEKROM_ENGINE      => :GO_RB_ENGINE_RUNS,
      :GIRATINA_DEPTHS    => :GO_RB_DEPTHS_OPEN,
      :RESHIRAM_WYRMREST  => :GO_RB_WYRMREST_BURNS
    }
    EIGHTEEN = :GO_RB_FOUND_WANTING        # Bosses 122 calls stand_again? itself, between its three teams

    GAME_OVERS = {
      :GO_RB_CRUCIBLE_HOLDS => { :title => "The Crucible Holds",
        :epitaph => "Orin's team stood and yours did not. The Crucible closed over the last Plate, and Velmora's weather has kept office hours ever since." },
      :GO_RB_GATES_SHUT => { :title => "The Gates Stay Shut",
        :epitaph => "Hollis held the Eighteen Gates. The Festival went on behind them without you, and so did everything it was hiding." },
      :GO_RB_SANDS_RISE => { :title => "The Sands Rise",
        :epitaph => "Groudon was not stopped under the sands. By morning the dunes had no roads on them, and by the week's end no wells." },
      :GO_RB_TIDE_TAKES => { :title => "The Tide Takes Its Due",
        :epitaph => "Kyogre was not stopped off Isenmar. The harbour bells rang once, under water." },
      :GO_RB_ENGINE_RUNS => { :title => "The Engine Runs",
        :epitaph => "Zekrom was not stopped in the Engine. The city's lights have not gone out since, and nobody has slept." },
      :GO_RB_DEPTHS_OPEN => { :title => "The Depths Open",
        :epitaph => "Giratina was not stopped in the depths. The lanterns of the undercity burn the wrong way up now." },
      :GO_RB_WYRMREST_BURNS => { :title => "Wyrmrest Burns",
        :epitaph => "Reshiram was not stopped over Wyrmrest. The snow on the Wyrmspine melted in a night, and the river below it boiled." },
      :GO_RB_FOUND_WANTING => { :title => "Found Wanting",
        :epitaph => "Eighteen judges, and not one of them spoke for you. Arceus took the Plates back, and the sky it left was very quiet." }
    }

    class << self
      attr_accessor :standing      # true while a fatal fight is being fought (it is never nested)
    end

    def self.on?
      return ($game_switches && $game_switches[195]) ? true : false
    end

    # Shows the game over for a lost fight. true = the player stands again (healed); false = they are on their way to
    # a save or the title, and the caller should just return.
    def self.stand_again?(id)
      r = Prismfall.game_over(id, true, true)
      return false if r != :retry
      $player.heal_party
      return true
    end

    # Runs the block (which fights and returns true on a win) until it is won or the player leaves.
    def self.fight(id)
      return yield if !id || !on? || standing || $game_temp.battle_rules["canLose"]
      rules = $game_temp.battle_rules.dup
      self.standing = true
      begin
        loop do
          $game_temp.battle_rules.clear
          rules.each { |k, v| $game_temp.battle_rules[k] = v }
          setBattleRule("canLose")                 # no blackout: the loss is this fight's own
          return true if yield
          return false if !stand_again?(id)
        end
      ensure
        self.standing = false
      end
    end
  end
end

Prismfall::Narrative::GAME_OVERS.merge!(Prismfall::FatalFights::GAME_OVERS) if defined?(Prismfall::Narrative::GAME_OVERS)

class << TrainerBattle
  alias __pf_fatal_start start unless method_defined?(:__pf_fatal_start)
  def start(*args)
    id = (args[0].is_a?(Symbol) && args[1].is_a?(String)) ? Prismfall::FatalFights::TRAINERS[[args[0], args[1], args[2].to_i]] : nil
    return __pf_fatal_start(*args) if !id
    return Prismfall::FatalFights.fight(id) { __pf_fatal_start(*args) }
  end
end
