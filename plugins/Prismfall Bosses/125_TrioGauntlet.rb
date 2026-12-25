#===============================================================================
# Prismfall Bosses - 125 The Trio Keepers: three trainers, one of each legendary trio each (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "pokemon loves the number 3, theres a lot of trios in the game ... it would be cool to have a
# gauntlet of 3 trainers who come at you with a combination of one of each of these pokemon..? (like one has an
# entei, the other has a raikou, the 3rd has a suicune...) / definitely an act 4/5 or even ruin route quest".
#
# Three Keepers, named for the Lake trio each leads with: Knowledge (Uxie), Emotion (Mesprit), Willpower (Azelf).
# Each also has one of the Kanto birds, the Johto beasts, the Swords of Justice, the Loyal Three (the trio Ogerpon is
# known for) and the Regis: six trios, eighteen legendaries, every one fought once. The split is the fairest of all
# 7,776 (each team's weaknesses are resisted by another member wherever the trios allow it; the Lake trio's Ghost
# weakness is the one nothing in these trios can cover).
#
#   Knowledge   Uxie, Articuno, Raikou, Terrakion, Okidogi, Registeel
#   Emotion     Mesprit, Zapdos, Entei, Cobalion, Munkidori, Regice
#   Willpower   Azelf, Moltres, Suicune, Virizion, Fezandipiti, Regirock
#
# On the Ruin Route (Tallies.ruin?) the gauntlet is twisted: the Galarian birds, and the paradox beasts and swords in
# their counterparts' places (Raging Bolt, Gouging Fire, Walking Wake; Iron Boulder, Iron Crown, Iron Leaves), two
# levels higher. pbs/trainers.txt [TRIO_KEEPER,...] v0 canon, v1 Ruin; Standard 95, Hard 98, Casual 85 to 88; Ruin 97, 100, 85 to 86 (they stand at
# Pilgrim's Rest, Chapter 19, cap 95: the first numbers were 85 and 88, 2026-12-26).
#
# Back to back, no healing between (Casual heals), the Bag allowed as the difficulty allows. Lose and the gauntlet
# starts again from the first Keeper next time. Every team has at least two answers to a Shedinja
# (tools/harness/run_shedinja.rb).
#
#   Prismfall::TrioGauntlet.run   -> true when all three fall in one go (then done? is true)
#
# Where it stands, who the Keepers are, their lines, sprites (graphics/Trainers/TRIO_KEEPER.png is a placeholder)
# and the prize's scene are Gemini's (gemini_recommends/REVIEW.md, 2026-12-19). Act IV or V, or the Ruin Route.
#===============================================================================
module Prismfall
  module TrioGauntlet
    TRAINER = :TRIO_KEEPER
    KEEPERS = ["Knowledge", "Emotion", "Willpower"].freeze
    FLAG    = :rb_trio_gauntlet_done
    PRIZE   = :ABILITYPATCH          # a placeholder: what the Keepers give is the scene's (Gemini)

    def self.ruin?
      return defined?(Prismfall::Tallies) && Prismfall::Tallies.respond_to?(:ruin?) && Prismfall::Tallies.ruin? ? true : false
    end

    def self.version
      return ruin? ? 1 : 0
    end

    def self.done?
      return (pfm?(FLAG) rescue false) ? true : false
    end

    def self.run
      casual = defined?(Prismfall::Difficulty) && Prismfall::Difficulty.respond_to?(:casual?) && Prismfall::Difficulty.casual?
      KEEPERS.each_with_index do |name, i|
        $player.heal_party if i == 0 || casual
        EventHandlers.trigger(:prismfall_trio_keeper, i, name)       # staging before each Keeper
        return false if !TrainerBattle.start(TRAINER, name, version)
      end
      first = !done?
      pfm_set(FLAG) rescue nil
      pbReceiveItem(PRIZE) if first && GameData::Item.exists?(PRIZE)
      return true
    end
  end
end
