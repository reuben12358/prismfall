#===============================================================================
# Prismfall Core - 051 Evolution floors (Reuben, 2026-12-14: "S band only appears in act 5, a in act 4, b in act 3, c in
# act 2 and d in act 1", then "move them later")
#-------------------------------------------------------------------------------
# A Pokemon can't evolve into a species whose strength band opens in a later act until the player holds that act's
# Warden Seals (S 16, A 12, B 9, C 5: the act's first stretch; B waits for the ninth because Ironreach, the end of
# Act II, is walked holding eight). The pre-evolution stays where it is and keeps its moves and levels; the
# evolution simply waits, like the level cap: the first chance after the seals arrive (a level-up, a battle, a stone
# used again) it goes ahead as usual. The table is GENERATED (052_EvolutionFloors_Data.rb, from
# tools/availability/by_badge.py and design/POKEMON_STRENGTH.md); the 27 starters' lines and the Velmoran forms aren't
# in it. Every evolution path goes through Pokemon#check_evolution_internal (level-up, items, trades, after-battle and
# event evolutions), so that is the one hook. What the player sees: one line per Pokemon and target per badge count,
# after the level-up, the battle or the stone, in the level cap's voice.
#   Prismfall::EvolutionFloors.badges_for(species, form)   the seals an evolution into it needs (0 = none)
#   Prismfall::EvolutionFloors.blocked?(species, form)      true while the player holds fewer
#===============================================================================
module Prismfall
  module EvolutionFloors
    GATES = {} if !const_defined?(:GATES)
    @pending = []
    @announce = 0

    # Blocked evolutions are only told where the player just tried one (a level-up, a battle's end, an item); the
    # quiet checks (the party screen marking who an item works on) say nothing.
    def self.announcing(scene = nil)
      @announce += 1
      return yield
    ensure
      @announce -= 1
      flush(scene) if @announce == 0
    end

    def self.key_for(species, form = 0)
      sp = GameData::Species.try_get(species)
      sp = sp.species if sp
      return species.to_sym if !sp
      # A form of its own (a regional or Velmoran form) is rated on its own: an exempt Velmoran form has no entry and
      # mustn't fall back to the base species' floor.
      if form.to_i > 0
        k = "#{sp}_#{form}".to_sym
        return k if GATES.key?(k) || GameData::Species.exists?(k)
      end
      return sp
    end

    def self.badges_for(species, form = 0)
      return GATES[key_for(species, form)].to_i
    end

    def self.seals
      return ($player) ? $player.badge_count : 0
    end

    def self.blocked?(species, form = 0)
      need = badges_for(species, form)
      return need > 0 && seals < need
    end

    # a blocked evolution, said once per Pokemon, target and badge count (a save keeps what was said)
    def self.note(pkmn, species)
      return if @announce <= 0
      said = ($PokemonGlobal.respond_to?(:pf_evo_floor_said) && $PokemonGlobal.pf_evo_floor_said) || {}
      key = [pkmn.personalID, species, seals]
      return if said[key] || @pending.any? { |p| p[0].equal?(pkmn) && p[1] == species }
      @pending << [pkmn, species, badges_for(species, pkmn.form)]
    end

    def self.flush(scene = nil)
      return if @pending.empty?
      said = ($PokemonGlobal.respond_to?(:pf_evo_floor_said) && $PokemonGlobal.pf_evo_floor_said) || {}
      list = @pending
      @pending = []
      list.each do |pkmn, species, need|
        msg = _INTL("{1} can't evolve into {2} until you hold {3} Warden Seals.", pkmn.name,
                    GameData::Species.get(species).name, need)
        (scene && scene.respond_to?(:pbDisplay)) ? scene.pbDisplay(msg) : pbMessage(msg)
        said[[pkmn.personalID, species, seals]] = true
      end
      $PokemonGlobal.pf_evo_floor_said = said if $PokemonGlobal.respond_to?(:pf_evo_floor_said=)
    end

    def self.pending; @pending; end
  end
end

class PokemonGlobalMetadata
  attr_accessor :pf_evo_floor_said
end

class Pokemon
  alias __pf_floors__check_evolution_internal check_evolution_internal unless method_defined?(:__pf_floors__check_evolution_internal)
  # The original returns the first evolution the block accepts; an accepted one that is still behind its floor is
  # turned down here (so a branching species can still take another branch), and noted for the player.
  def check_evolution_internal(&block)
    return __pf_floors__check_evolution_internal(&block) if !block
    floors = Prismfall::EvolutionFloors
    __pf_floors__check_evolution_internal do |pkmn, new_species, method, parameter|
      ret = block.call(pkmn, new_species, method, parameter)
      if ret && floors.blocked?(ret, pkmn.form)
        floors.note(pkmn, ret)
        next nil
      end
      next ret
    end
  end
end

# Where the player can see it: after a battle's evolution check, after a level or Exp. change (Rare Candy, Exp.
# Candy), after an item is used on a Pokemon.
alias __pf_floors__pbEvolutionCheck pbEvolutionCheck unless defined?(__pf_floors__pbEvolutionCheck)
def pbEvolutionCheck(*args)
  return Prismfall::EvolutionFloors.announcing { __pf_floors__pbEvolutionCheck(*args) }
end

alias __pf_floors__pbChangeLevel pbChangeLevel unless defined?(__pf_floors__pbChangeLevel)
def pbChangeLevel(pkmn, new_level, scene)
  return Prismfall::EvolutionFloors.announcing(scene) { __pf_floors__pbChangeLevel(pkmn, new_level, scene) }
end

alias __pf_floors__pbChangeExp pbChangeExp unless defined?(__pf_floors__pbChangeExp)
def pbChangeExp(pkmn, new_exp, scene)
  return Prismfall::EvolutionFloors.announcing(scene) { __pf_floors__pbChangeExp(pkmn, new_exp, scene) }
end

alias __pf_floors__pbGainExpFromExpCandy pbGainExpFromExpCandy unless defined?(__pf_floors__pbGainExpFromExpCandy)
def pbGainExpFromExpCandy(pkmn, base_amt, qty, scene)
  return Prismfall::EvolutionFloors.announcing(scene) { __pf_floors__pbGainExpFromExpCandy(pkmn, base_amt, qty, scene) }
end

module ItemHandlers
  class << self
    alias __pf_floors__triggerUseOnPokemon triggerUseOnPokemon unless method_defined?(:__pf_floors__triggerUseOnPokemon)
    def triggerUseOnPokemon(item, qty, pkmn, scene)
      return Prismfall::EvolutionFloors.announcing(scene) { __pf_floors__triggerUseOnPokemon(item, qty, pkmn, scene) }
    end
  end
end
