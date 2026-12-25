#===============================================================================
# GLITCH - the Meridian Black Site: laboratories where the Lattice is left
# running on the room itself, and reads every battle in it wrong. After Reborn's
# Glitch Field (also in Desolation and Rejuvenation).
#
# The Lattice's model of a battle is the oldest one there is, so that is the
# battle you get:
#   * a move is physical or special by its TYPE, not by the move
#   * there is one Special stat: a special attack uses the higher of Sp. Atk and
#     Sp. Def, for the attacker and for the defender alike
#   * the type chart has its old errors in it
#   * the faster Pokemon lands critical hits more easily; a recharge move needs
#     no recharge after a knockout; Blizzard is 90% accurate
# No transitions: the Lattice does not stop reading because of anything a
# Pokemon does.
# Family: Synthetic.
#===============================================================================
module FieldEffects
  module Glitch
    PHYSICAL = [:NORMAL, :FIGHTING, :POISON, :GROUND, :FLYING, :BUG, :ROCK, :GHOST, :STEEL].freeze
    SPECIAL  = [:FIRE, :WATER, :GRASS, :ELECTRIC, :ICE, :PSYCHIC, :DRAGON, :DARK].freeze
    module_function

    def on?(battle)
      return false if !battle || !FieldEffects.active?(battle)
      return FieldEffects.current(battle) == :GLITCH ||
             Array(FieldEffects.borrowed_fields(battle)).include?(:GLITCH)
    end

    # :physical / :special for a type the old model knows, nil for one it does not (???: the move keeps its own).
    def category_of(type)
      return :physical if PHYSICAL.include?(type)
      return :special  if SPECIAL.include?(type)
      return nil
    end

    def base_speed(battler)
      return 0 if !battler || !battler.pokemon
      return battler.pokemon.species_data.base_stats[:SPEED] || 0
    end
  end
end

FieldEffects.register(:GLITCH, (lambda do
  gl = FieldEffects::Glitch
  {
    :name          => "Glitch",
    :backdrop      => "field_glitch",
    :family        => :synthetic,
    :intro_message => "LATTICE//: reading the room... r3ading... re4d1ng.",
    :description   => "A Directorate laboratory where the Lattice is left running on the room itself. It models every battle by the oldest rules there are, so those are the rules: category by type, one Special stat, and a type chart with its old errors in it.",
    :notes         => ["A damaging move's category follows its type. Physical: Normal, Fighting, Poison, Ground, Flying, Bug, Rock, Ghost, Steel. Special: Fire, Water, Grass, Electric, Ice, Psychic, Dragon, Dark.",
                       "One Special stat: a special attack uses the higher of the attacker's Sp. Atk and Sp. Def, against the higher of the target's Sp. Def and Sp. Atk.",
                       "Fairy moves become ??? type: always neutral, never boosted by the user's own type, and they keep their own category.",
                       "The old chart: Dragon moves are always neutral. Bug is super effective on Poison and Poison on Bug. Ice is neutral on Fire. Ghost moves do nothing to Psychic types.",
                       "Critical hits land one stage more easily when the attacker's base Speed is higher than the target's.",
                       "A recharge move (Hyper Beam, Giga Impact...) needs no recharge when it knocks its target out.",
                       "Psychic x1.2. Blizzard is 90% accurate.",
                       "Explosion, Self-Destruct and Misty Explosion halve the target's Defense.",
                       "Roar and Whirlwind are not found.",
                       "Synthetic Seed: +1 Defense, +1 Sp. Def, and the holder becomes ??? type."],
    :nature_power  => :METRONOME,
    :camouflage    => :NORMAL,
    :secret_power  => 4,
    :type_mods     => { :PSYCHIC => 1.2 },
    :type_messages => { :PSYCHIC => "LATTICE//: PSYCHIC out of range. Proceeding." },
    :type_changes  => [{ :types => [:FAIRY], :to => :QMARKS, :message => "LATTICE//: type not found. Reading as ???." }],
    :effectiveness_mods => [
      { :attack => [:DRAGON], :set => 1.0 },
      { :attack => [:BUG], :defend => [:POISON], :set => 2.0 },
      { :attack => [:POISON], :defend => [:BUG], :set => 2.0 },
      { :attack => [:ICE], :defend => [:FIRE], :set => 1.0 },
      { :attack => [:GHOST], :defend => [:PSYCHIC], :set => 0.0 }
    ],
    :damage_mods   => [
      { :moves => [:EXPLOSION, :SELFDESTRUCT, :MISTYEXPLOSION], :defense_mult => 0.5,
        :message => "LATTICE//: defense halved. As specified." }
    ],
    :accuracy_mods => [{ :moves => [:BLIZZARD], :set => 90 }],
    :crit_mods     => [
      { :category => :damaging, :add => 1,
        :condition => proc { |battle, user, target, move, type| target && gl.base_speed(user) > gl.base_speed(target) } }
    ],
    :move_fails    => [{ :moves => [:ROAR, :WHIRLWIND], :message => "LATTICE//: ERR. Move not found." }],
    :hooks         => {
      # No recharge after a knockout.
      :after_move => proc { |battle, user, targets, move, _num_hits|
        next if !user || user.fainted? || user.effects[PBEffects::HyperBeam] <= 0
        next if !Array(targets).any? { |t| t && t.fainted? }
        user.effects[PBEffects::HyperBeam] = 0
        battle.pbDisplay(FieldEffects.format("LATTICE//: target removed. {1} skips its recharge.", user.pbThis))
      }
    },
    :seed => { :item => :SYNTHETICSEED, :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 },
               :proc => proc { |_battle, battler|
                 next false if !battler.canChangeType?
                 battler.pbChangeTypes(:QMARKS)
                 true
               },
               :message => "LATTICE//: {1}.type = ???" }
  }
end).call)

#===============================================================================
# Engine side of the misreading (skipped by the pure-data loaders,
# tools/gen_fields_md.rb)
#===============================================================================
if defined?(Battle::Move)
  class Battle::Move
    # Category by type. Status moves, and moves of a type the old model has no entry for, keep their own.
    alias prismfall_glitch_physicalMove? physicalMove?
    def physicalMove?(thisType = nil)
      if !statusMove? && FieldEffects::Glitch.on?(@battle)
        cat = FieldEffects::Glitch.category_of(thisType || @calcType || @type)
        return cat == :physical if cat
      end
      return prismfall_glitch_physicalMove?(thisType)
    end

    alias prismfall_glitch_specialMove? specialMove?
    def specialMove?(thisType = nil)
      if !statusMove? && FieldEffects::Glitch.on?(@battle)
        cat = FieldEffects::Glitch.category_of(thisType || @calcType || @type)
        return cat == :special if cat
      end
      return prismfall_glitch_specialMove?(thisType)
    end

    # One Special stat. Moves with their own stat rules (Psyshock, Body Press, Foul Play...) define these
    # themselves and are left as they are.
    alias prismfall_glitch_pbGetAttackStats pbGetAttackStats
    def pbGetAttackStats(user, target)
      if specialMove? && FieldEffects::Glitch.on?(@battle) && user.spdef > user.spatk
        return user.spdef, user.stages[:SPECIAL_DEFENSE] + Battle::Battler::STAT_STAGE_MAXIMUM
      end
      return prismfall_glitch_pbGetAttackStats(user, target)
    end

    alias prismfall_glitch_pbGetDefenseStats pbGetDefenseStats
    def pbGetDefenseStats(user, target)
      if specialMove? && FieldEffects::Glitch.on?(@battle) && target.spatk > target.spdef
        return target.spatk, target.stages[:SPECIAL_ATTACK] + Battle::Battler::STAT_STAGE_MAXIMUM
      end
      return prismfall_glitch_pbGetDefenseStats(user, target)
    end
  end
end
