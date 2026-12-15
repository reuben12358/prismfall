#===============================================================================
# Prismfall Core - 048 Velmoran forms (Velmora's own regional variants; design/VELMORA_FORMS.md)
#-------------------------------------------------------------------------------
# Data: PBS/pokemon_forms_velmora.txt (form 1 of each species below), moves_velmora.txt, abilities_velmora.txt.
#   * A Pokémon of these species that the player meets in Velmora is Velmoran: wild ones, gifts and eggs.
#     Trainers keep the form their trainers.txt entry gives (no Form line = form 0), so existing teams and their
#     movesets are unchanged; a trainer opts in with "Form = 1".
#   * Already-caught Pokémon keep their form (form is only chosen at creation).
#   * Gloam Harvest (Velmoran Tropius): Harvest without the coin flip; restores the used Berry every turn.
# Sprites: Graphics/Pokemon/<Front|Back|...>/<SPECIES>_1.png when Gemini draws them; until then Essentials falls
# back to the species' own sprites.
#===============================================================================
module Prismfall
  module VelmoraForms
    FORM = 1
    SPECIES = [:TROPIUS, :GOLDEEN, :SEAKING, :DRIFLOON, :DRIFBLIM, :TRAPINCH, :VIBRAVA, :FLYGON,
               :LEDYBA, :LEDIAN, :BRONZOR, :BRONZONG,
               # wave 2 (2026-12-14): Ossaria, Crownhaven, and Kricketune
               :BALTOY, :CLAYDOL, :MURKROW, :HONCHKROW, :KRICKETOT, :KRICKETUNE,
               # wave 3 (2026-12-14, "focus on the pokemon upto band B"): Zenith, Antumbra, Ashkaar, Isenmar, Nadir
               :BARBOACH, :WHISCASH, :HOOTHOOT, :NOCTOWL, :SUNKERN, :SUNFLORA, :DUCKLETT, :SWANNA,
               :WOOBAT, :SWOOBAT].freeze

    # true when the species' Velmoran form is in the compiled data (a missing PBS file must not break creation)
    def self.available?(species)
      GameData::Species.get_species_form(species, FORM).form == FORM
    rescue StandardError
      false
    end

    # Wild, gift and egg Pokémon are made with the player as owner; trainers' are made with the trainer as owner.
    def self.players?(pkmn)
      return false if !$player || !pkmn.owner
      return pkmn.owner.id == $player.id
    end

    def self.form_on_creation(pkmn)
      return nil if !available?(pkmn.species) || !players?(pkmn)
      return FORM
    end
  end
end

Prismfall::VelmoraForms::SPECIES.each do |sp|
  MultipleForms.register(sp, {
    "getFormOnCreation"    => proc { |pkmn| Prismfall::VelmoraForms.form_on_creation(pkmn) },
    "getFormOnEggCreation" => proc { |pkmn| (Prismfall::VelmoraForms.available?(pkmn.species)) ? 1 : nil }
  })
end

# Gloam Harvest: as Harvest (230_Battle_AbilityEffects), but every turn, sun or no sun.
Battle::AbilityEffects::EndOfRoundGainItem.add(:GLOAMHARVEST,
  proc { |ability, battler, battle|
    next if battler.item
    next if !battler.recycleItem || !GameData::Item.get(battler.recycleItem).is_berry?
    battle.pbShowAbilitySplash(battler)
    battler.item = battler.recycleItem
    battler.setRecycleItem(nil)
    battler.setInitialItem(battler.item) if !battler.initialItem
    battle.pbDisplay(_INTL("{1} harvested one {2}!", battler.pbThis, battler.itemName))
    battle.pbHideAbilitySplash(battler)
    battler.pbHeldItemTriggerCheck
  }
)

#-------------------------------------------------------------------------------
# Tombstone (Velmoran Claydol): a Rock move that also counts as Ghost type for
# effectiveness, the way Flying Press counts as Flying (so Normal types are
# unaffected by it).
#-------------------------------------------------------------------------------
class Battle::Move::EffectivenessIncludesGhostType < Battle::Move
  def pbCalcTypeModSingle(moveType, defType, user, target)
    ret = super
    ret *= Effectiveness.calculate(:GHOST, defType) if GameData::Type.exists?(:GHOST)
    return ret
  end
end
