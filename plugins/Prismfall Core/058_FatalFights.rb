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
      :RESHIRAM_WYRMREST  => :GO_RB_WYRMREST_BURNS,
      :ZOROARK_CATHEDRAL  => :GO_RB_WATER_CLOSES      # the Ruin Route, Chapter 16 (Bosses 137)
    }
    EIGHTEEN = :GO_RB_FOUND_WANTING        # Bosses 122 calls stand_again? itself, between its three teams

    GAME_OVERS = {
      :GO_RB_CRUCIBLE_HOLDS => { :title => "The Crucible Holds",
        :epitaph => "Orin's line held where yours broke. The clamps closed over the last Plate, and Velmora's tides have kept office hours ever since." },
      :GO_RB_GATES_SHUT => { :title => "The Gates Stay Shut",
        :epitaph => "Hollis kept the Eighteen Gates. Behind the iron, the Festival went on to polite applause—and so did everything beneath the floor." },
      :GO_RB_SANDS_RISE => { :title => "The Sands Rise",
        :epitaph => "Groudon was not answered under Darkglass. By morning the dunes had swallowed every mile-post, and by week's end every well." },
      :GO_RB_TIDE_TAKES => { :title => "The Tide Takes Its Due",
        :epitaph => "Kyogre was not answered off Isenmar. The harbour bells of Rimeholt rang once, thirty fathoms down." },
      :GO_RB_ENGINE_RUNS => { :title => "The Lamps Stay Lit",
        :epitaph => "Zekrom was not answered at Strade Works. Every lamp in Zenith still burns white at midnight, and nobody has slept since." },
      :GO_RB_DEPTHS_OPEN => { :title => "The Depths Open",
        :epitaph => "Giratina was not answered beneath the Barrow. The lanterns of Gravenmoor burn upside down now, and no shadow keeps its owner." },
      :GO_RB_WYRMREST_BURNS => { :title => "Wyrmrest Burns",
        :epitaph => "Reshiram was not answered over the Caldera. The snow on the Wyrmspine vanished in a single breath, and the river below it ran as steam." },
      :GO_RB_WATER_CLOSES => { :title => "The Water Closes",
        :epitaph => "Something came up out of the Drowned Cathedral with your face on. It was weeks before anybody in Underveil said they liked you better now." },
      :GO_RB_FOUND_WANTING => { :title => "Found Wanting",
        :epitaph => "Eighteen facets looked down and found no answer. Arceus drew the Plates back into the vault of heaven, and left Velmora a very quiet sky." }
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
  # The trainers in a start's arguments: [type, name, version], the version 0 where none is given. A double names two
  # (TrainerBattle.start(:SAILOR, "Corran", :BIKER, "Dace")): reading the second's type as a version raised
  # NoMethodError and the battle never started (Claude, 2026-12-21: found by the boss win-rate run, Ch3's poachers).
  def pf_fatal_trainers(args)
    ret = []
    i = 0
    while i < args.length
      if args[i].is_a?(Symbol) && args[i + 1].is_a?(String)
        ver = args[i + 2].is_a?(Integer) ? args[i + 2] : 0
        ret.push([args[i], args[i + 1], ver])
        i += args[i + 2].is_a?(Integer) ? 3 : 2
      else
        i += 1
      end
    end
    return ret
  end

  def start(*args)
    id = nil
    pf_fatal_trainers(args).each { |t| id ||= Prismfall::FatalFights::TRAINERS[t] }
    return __pf_fatal_start(*args) if !id
    return Prismfall::FatalFights.fight(id) { __pf_fatal_start(*args) }
  end
end
