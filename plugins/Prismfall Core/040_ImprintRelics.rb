#===============================================================================
# Prismfall Core - Imprint Relics (design/IMPRINT_RELICS.md)
#
# Eighteen held items, one per species: an old keepsake a line of Pokémon has nested in, carried or fought over for
# generations, until the Imprint around it learned that one Pokémon's shape. Held by that species it remembers what
# the line could be; held by anything else it does nothing. Found where the line lives.
#
# Gemini's density proposal (2026-11-22, "15-20 'Imprint Relics' (Crest-style held items) buffing underused Velmora
# staples"), deferred in DENSITY_STANDARD.md; Reuben, 2026-12-11: "u can start work on it right now".
# The idea is Rejuvenation's crests; every effect here is our own, and several read the field, the weather or the
# clock (FieldEffects is optional: without it only the clock and the weather count).
#
# Rules shared by all of them:
#   * only the species named works it (any form); Transform does not copy it
#   * a relic cannot be knocked off, stolen, tricked away or swapped (unlosableItem?)
#   * the first time a relic wakes in a battle, the battle says so once per Pokémon
#
# Hooks: Battle::ItemEffects handlers (SpeedCalc, AccuracyCalcFromUser, DamageCalcFromUser/Target,
# CriticalCalcFromUser, OnSwitchIn, EndOfRoundHealing, OnBeingHit), plus small aliases for the effects no handler
# covers: Sawsbuck's type and move type (Battler#pbTypes, Move#pbBaseType), extra hits (Move#pbNumHits, Arm Thrust),
# added-effect chances (Move#pbAdditionalEffectChance), drain amounts (the two drain classes), Shell Smash.
#===============================================================================
module Prismfall
  module Relics
    # item => species it belongs to
    SPECIES = {
      :NIGHTWATCHFEATHER => :NOCTOWL,
      :IMPRINTANTLER     => :SAWSBUCK,
      :SPINNERSSPOOL     => :ARIADOS,
      :FIDDLEBOW         => :KRICKETUNE,
      :STARGLOVE         => :LEDIAN,
      :NEONFIN           => :LUMINEON,
      :QUAKEWHISKER      => :WHISCASH,
      :OLDWORLDSCALE     => :RELICANTH,
      :FALLSHORN         => :SEAKING,
      :GLOWCAP           => :SHIINOTIC,
      :SANDCASTLESHELL   => :PALOSSAND,
      :SUNSCALE          => :DRUDDIGON,
      :EMBERSHELL        => :MAGCARGO,
      :OLDPENDULUM       => :HYPNO,
      :CRYSTALSILK       => :GALVANTULA,
      :FLOEPEARL         => :DEWGONG,
      :STENCHGLAND       => :SKUNTANK,
      :SUMOBELT          => :HARIYAMA
    }.freeze

    # Where it is dark enough for an owl's eyes or a lanternfish's fins (or night by the clock).
    DARK_FIELDS  = [:NEW_MOON, :STARLIGHT, :ECLIPSE_FINALIS, :CAVE, :DEEP_EARTH, :DARK_CRYSTAL].freeze
    STAR_FIELDS  = [:STARLIGHT, :NEW_MOON].freeze
    HOT_FIELDS   = [:VOLCANIC, :DESERT, :WILDFIRE, :ECLIPSE_FINALIS, :ASHEN_WASTE].freeze
    SANDY_FIELDS = [:DESERT, :BEACH].freeze
    ICY_FIELDS   = [:FROZEN_LAKE, :SNOWY_MOUNTAIN].freeze
    # Sawsbuck away from any field: the season's type (spring, summer, autumn, winter forms)
    SEASON_TYPES = [:FAIRY, :FIRE, :GROUND, :ICE].freeze
    HORN_MOVES   = [:MEGAHORN, :HORNATTACK, :HORNDRILL, :SMARTSTRIKE, :DRILLRUN, :HORNLEECH, :FURYATTACK,
                    :WATERFALL].freeze
    QUAKE_MOVES  = [:EARTHQUAKE, :MAGNITUDE, :BULLDOZE, :FISSURE, :STOMPINGTANTRUM, :HIGHHORSEPOWER].freeze

    def self.relic?(item)
      return false if !item
      id = item.is_a?(Symbol) ? item : (GameData::Item.try_get(item)&.id rescue nil)
      return SPECIES.key?(id)
    end

    # The battler holds its own relic, and the item is working (Klutz, Embargo, Magic Room stop it).
    def self.holds?(battler, item)
      return false if !battler || battler.fainted? || battler.item_id != item
      return false if !battler.itemActive?
      return false if battler.effects[PBEffects::Transform]
      return battler.isSpecies?(SPECIES[item])
    end

    def self.field(battle)
      return nil if !defined?(FieldEffects)
      return FieldEffects.current(battle)
    rescue StandardError
      return nil
    end

    def self.night?
      return defined?(FieldEffects) ? FieldEffects.night? : (defined?(PBDayNight) && PBDayNight.isNight?)
    rescue StandardError
      return false
    end

    def self.dark?(battle);  return night? || DARK_FIELDS.include?(field(battle));  end
    def self.stars?(battle); return night? || STAR_FIELDS.include?(field(battle));  end
    def self.hot?(battle);   return [:Sun, :HarshSun].include?(battle.pbWeather) || HOT_FIELDS.include?(field(battle)); end
    def self.sandy?(battle); return battle.pbWeather == :Sandstorm || SANDY_FIELDS.include?(field(battle)); end
    def self.icy?(battle);   return [:Hail, :Snow].include?(battle.pbWeather) || ICY_FIELDS.include?(field(battle)); end

    # The land's Imprint for Sawsbuck: the field's own type (its Camouflage type), else the season's.
    def self.land_type(battle, battler)
      if defined?(FieldEffects) && FieldEffects.respond_to?(:natural_type)
        camo = (FieldEffects.natural_type(battle) rescue nil)
        return camo if camo && camo != :NORMAL
      end
      t = SEASON_TYPES[battler.form % 4]
      return GameData::Type.exists?(t) ? t : nil
    end

    # Per-battle memory (relic woken, Ariados's web spun), keyed by the Pokémon object so it survives switching.
    def self.memo(battle)
      m = battle.instance_variable_get(:@prism_relics)
      m = battle.instance_variable_set(:@prism_relics, {}) if !m
      return m
    end

    def self.wake(battler)
      return if !battler
      m = memo(battler.battle)
      key = [:woke, battler.pokemon.object_id]
      return if m[key]
      m[key] = true
      battler.battle.pbDisplay(_INTL("{1}'s {2} stirred. It remembers what {1} can be!", battler.pbThis, battler.itemName))
    end

    def self.heal(battler, battle, fraction, msg)
      return if !battler.canHeal?
      battle.pbCommonAnimation("UseItem", battler)
      battler.pbRecoverHP((battler.totalhp * fraction).floor)
      battle.pbDisplay(_INTL(msg, battler.pbThis, battler.itemName))
    end

    # Would Sticky Web fail on this field? (Eclipse Finalis: the spiders take their webs down.)
    def self.web_blocked?(battle, battler)
      return false if !defined?(FieldEffects)
      mv = Battle::Move.from_pokemon_move(battle, Pokemon::Move.new(:STICKYWEB))
      return !FieldEffects.move_failure_message(battle, battler, mv).nil?
    rescue StandardError
      return false
    end
  end
end

#-------------------------------------------------------------------------------
# On entry: every relic wakes (once a battle); Ariados spins its web (once a battle); Lumineon lights the dark.
#-------------------------------------------------------------------------------
Prismfall::Relics::SPECIES.each_key do |relic|
  Battle::ItemEffects::OnSwitchIn.add(relic,
    proc { |item, battler, battle|
      next if !Prismfall::Relics.holds?(battler, item)
      Prismfall::Relics.wake(battler)
      case item
      when :SPINNERSSPOOL
        m = Prismfall::Relics.memo(battle)
        key = [:web, battler.pokemon.object_id]
        side = battler.pbOpposingSide
        if !m[key] && !side.effects[PBEffects::StickyWeb] && !Prismfall::Relics.web_blocked?(battle, battler)
          m[key] = true
          side.effects[PBEffects::StickyWeb] = true
          battle.pbDisplay(_INTL("{1} spun a sticky web beneath {2}'s feet!", battler.pbThis, battler.pbOpposingTeam(true)))
        end
      when :NEONFIN
        if Prismfall::Relics.dark?(battle) || Prismfall::Relics.field(battle) == :UNDERWATER
          battle.pbDisplay(_INTL("{1}'s fins lit up the dark!", battler.pbThis))
          battler.allOpposing.each do |b|
            next if !b.pbCanLowerStatStage?(:ACCURACY, battler)
            b.pbLowerStatStage(:ACCURACY, 1, battler)
          end
        end
      end
    }
  )
end

#-------------------------------------------------------------------------------
# Speed
#-------------------------------------------------------------------------------
Battle::ItemEffects::SpeedCalc.add(:SPINNERSSPOOL,
  proc { |item, battler, mult| next Prismfall::Relics.holds?(battler, item) ? mult * 1.5 : mult })
Battle::ItemEffects::SpeedCalc.add(:FIDDLEBOW,
  proc { |item, battler, mult| next Prismfall::Relics.holds?(battler, item) ? mult * 1.2 : mult })
Battle::ItemEffects::SpeedCalc.add(:CRYSTALSILK,
  proc { |item, battler, mult| next Prismfall::Relics.holds?(battler, item) ? mult * 1.2 : mult })
Battle::ItemEffects::SpeedCalc.add(:STARGLOVE,
  proc { |item, battler, mult|
    next mult if !Prismfall::Relics.holds?(battler, item) || !Prismfall::Relics.stars?(battler.battle)
    next mult * 2
  })

#-------------------------------------------------------------------------------
# Accuracy
#-------------------------------------------------------------------------------
Battle::ItemEffects::AccuracyCalcFromUser.add(:NIGHTWATCHFEATHER,
  proc { |item, mods, user, target, move, type|
    mods[:base_accuracy] = 0 if Prismfall::Relics.holds?(user, item) && Prismfall::Relics.dark?(user.battle)
  })
Battle::ItemEffects::AccuracyCalcFromUser.add(:OLDPENDULUM,
  proc { |item, mods, user, target, move, type|
    mods[:base_accuracy] = 90 if Prismfall::Relics.holds?(user, item) && move.id == :HYPNOSIS
  })
Battle::ItemEffects::AccuracyCalcFromUser.add(:CRYSTALSILK,
  proc { |item, mods, user, target, move, type|
    mods[:base_accuracy] = 0 if Prismfall::Relics.holds?(user, item) && [:ELECTROWEB, :STRUGGLEBUG].include?(move.id)
  })

#-------------------------------------------------------------------------------
# Critical hits
#-------------------------------------------------------------------------------
Battle::ItemEffects::CriticalCalcFromUser.add(:NIGHTWATCHFEATHER,
  proc { |item, user, target, c|
    next c if !Prismfall::Relics.holds?(user, item) || !Prismfall::Relics.dark?(user.battle)
    next c + 1
  })
Battle::ItemEffects::CriticalCalcFromUser.add(:SPINNERSSPOOL,
  proc { |item, user, target, c|
    next c if !Prismfall::Relics.holds?(user, item)
    next 99 if target.poisoned? || target.stages[:SPEED] < 0   # > 50: a sure critical hit (as Merciless)
    next c
  })

#-------------------------------------------------------------------------------
# Damage dealt
#-------------------------------------------------------------------------------
Battle::ItemEffects::DamageCalcFromUser.add(:NIGHTWATCHFEATHER,
  proc { |item, user, target, move, mults, power, type|
    mults[:attack_multiplier] *= 1.5 if Prismfall::Relics.holds?(user, item) && move.specialMove?
  })
Battle::ItemEffects::DamageCalcFromUser.add(:IMPRINTANTLER,
  proc { |item, user, target, move, mults, power, type|
    next if !Prismfall::Relics.holds?(user, item)
    mults[:attack_multiplier] *= 1.2 if move.physicalMove?
    mults[:power_multiplier] *= 1.2 if move.type == :NORMAL && type != :NORMAL
  })
Battle::ItemEffects::DamageCalcFromUser.add(:FIDDLEBOW,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.5 if Prismfall::Relics.holds?(user, item) && move.soundMove?
  })
Battle::ItemEffects::DamageCalcFromUser.add(:NEONFIN,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.3 if Prismfall::Relics.holds?(user, item) && type == :WATER
  })
Battle::ItemEffects::DamageCalcFromUser.add(:QUAKEWHISKER,
  proc { |item, user, target, move, mults, power, type|
    next if !Prismfall::Relics.holds?(user, item)
    mults[:attack_multiplier] *= 1.2
    mults[:power_multiplier] *= 1.5 if Prismfall::Relics::QUAKE_MOVES.include?(move.id)
  })
Battle::ItemEffects::DamageCalcFromUser.add(:OLDWORLDSCALE,
  proc { |item, user, target, move, mults, power, type|
    mults[:attack_multiplier] *= 1.3 if Prismfall::Relics.holds?(user, item) && move.physicalMove?
  })
Battle::ItemEffects::DamageCalcFromUser.add(:FALLSHORN,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.5 if Prismfall::Relics.holds?(user, item) && Prismfall::Relics::HORN_MOVES.include?(move.id)
  })
Battle::ItemEffects::DamageCalcFromUser.add(:GLOWCAP,
  proc { |item, user, target, move, mults, power, type|
    mults[:attack_multiplier] *= 1.3 if Prismfall::Relics.holds?(user, item) && move.specialMove?
  })
Battle::ItemEffects::DamageCalcFromUser.add(:SUNSCALE,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.3 if Prismfall::Relics.holds?(user, item) && [:FIRE, :DRAGON].include?(type)
  })
Battle::ItemEffects::DamageCalcFromUser.add(:EMBERSHELL,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.2 if Prismfall::Relics.holds?(user, item) && type == :FIRE
  })
Battle::ItemEffects::DamageCalcFromUser.add(:OLDPENDULUM,
  proc { |item, user, target, move, mults, power, type|
    mults[:final_damage_multiplier] *= 1.5 if Prismfall::Relics.holds?(user, item) && target.asleep?
  })
Battle::ItemEffects::DamageCalcFromUser.add(:CRYSTALSILK,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 2 if Prismfall::Relics.holds?(user, item) && [:ELECTROWEB, :STRUGGLEBUG].include?(move.id)
  })
Battle::ItemEffects::DamageCalcFromUser.add(:STENCHGLAND,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 1.3 if Prismfall::Relics.holds?(user, item) && [:POISON, :DARK].include?(type)
  })
Battle::ItemEffects::DamageCalcFromUser.add(:SUMOBELT,
  proc { |item, user, target, move, mults, power, type|
    mults[:power_multiplier] *= 2 if Prismfall::Relics.holds?(user, item) && move.id == :ARMTHRUST
  })

#-------------------------------------------------------------------------------
# Damage taken
#-------------------------------------------------------------------------------
Battle::ItemEffects::DamageCalcFromTarget.add(:NEONFIN,
  proc { |item, user, target, move, mults, power, type|
    mults[:defense_multiplier] *= 1.3 if Prismfall::Relics.holds?(target, item) && move.specialMove?
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:QUAKEWHISKER,
  proc { |item, user, target, move, mults, power, type|
    # its mud coat: Grass hits it for neutral damage, whatever the weakness was (4x on the Water/Ground Whiscash,
    # 2x on the Velmoran Water/Electric one); a fixed x0.25 would make the Velmoran form resist Grass
    next if !Prismfall::Relics.holds?(target, item) || type != :GRASS
    eff = (move.pbCalcTypeMod(type, user, target) rescue Effectiveness.calculate(type, *target.pbTypes(true)))
    mults[:final_damage_multiplier] /= eff if eff > Effectiveness::NORMAL_EFFECTIVE_MULTIPLIER
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:OLDWORLDSCALE,
  proc { |item, user, target, move, mults, power, type|
    mults[:defense_multiplier] *= 1.5 if Prismfall::Relics.holds?(target, item) && move.specialMove?
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:GLOWCAP,
  proc { |item, user, target, move, mults, power, type|
    mults[:defense_multiplier] *= 1.2 if Prismfall::Relics.holds?(target, item) && move.specialMove?
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:SANDCASTLESHELL,
  proc { |item, user, target, move, mults, power, type|
    next if !Prismfall::Relics.holds?(target, item)
    mults[:defense_multiplier] *= 1.3 if move.physicalMove?
    mults[:final_damage_multiplier] *= 0.5 if type == :WATER
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:FLOEPEARL,
  proc { |item, user, target, move, mults, power, type|
    mults[:defense_multiplier] *= 1.3 if Prismfall::Relics.holds?(target, item)
  })
Battle::ItemEffects::DamageCalcFromTarget.add(:SUMOBELT,
  proc { |item, user, target, move, mults, power, type|
    next if !Prismfall::Relics.holds?(target, item) || target.instance_variable_get(:@prism_relic_braced)
    mults[:final_damage_multiplier] *= 0.5
  })

#-------------------------------------------------------------------------------
# Being hit
#-------------------------------------------------------------------------------
Battle::ItemEffects::OnBeingHit.add(:SANDCASTLESHELL,
  proc { |item, user, target, move, battle|
    next if !Prismfall::Relics.holds?(target, item) || move.calcType != :WATER
    target.pbRaiseStatStageByCause(:DEFENSE, 2, target, target.itemName) if target.pbCanRaiseStatStage?(:DEFENSE, target)
  })
Battle::ItemEffects::OnBeingHit.add(:STENCHGLAND,
  proc { |item, user, target, move, battle|
    next if !Prismfall::Relics.holds?(target, item) || !move.pbContactMove?(user) || user.fainted?
    next if !user.pbCanLowerStatStage?(:ATTACK, target)
    battle.pbDisplay(_INTL("{1} reeled from {2}'s stench!", user.pbThis, target.pbThis(true)))
    user.pbLowerStatStage(:ATTACK, 1, target)
  })
Battle::ItemEffects::OnBeingHit.add(:SUMOBELT,
  proc { |item, user, target, move, battle|
    next if !Prismfall::Relics.holds?(target, item) || target.instance_variable_get(:@prism_relic_braced)
    target.instance_variable_set(:@prism_relic_braced, true)
    battle.pbDisplay(_INTL("{1} braced and took the blow in its stance!", target.pbThis))
  })

#-------------------------------------------------------------------------------
# End of round
#-------------------------------------------------------------------------------
Battle::ItemEffects::EndOfRoundHealing.add(:SANDCASTLESHELL,
  proc { |item, battler, battle|
    next if !Prismfall::Relics.holds?(battler, item) || !Prismfall::Relics.sandy?(battle)
    Prismfall::Relics.heal(battler, battle, 1 / 8r, "{1} rebuilt itself from the sand!")
  })
Battle::ItemEffects::EndOfRoundHealing.add(:SUNSCALE,
  proc { |item, battler, battle|
    next if !Prismfall::Relics.holds?(battler, item) || !Prismfall::Relics.hot?(battle)
    Prismfall::Relics.heal(battler, battle, 1 / 8r, "{1} basked in the heat!")
  })
Battle::ItemEffects::EndOfRoundHealing.add(:FLOEPEARL,
  proc { |item, battler, battle|
    next if !Prismfall::Relics.holds?(battler, item) || !Prismfall::Relics.icy?(battle)
    Prismfall::Relics.heal(battler, battle, 1 / 8r, "{1} rested on the ice!")
  })

#-------------------------------------------------------------------------------
# Everything the item handlers don't reach
#-------------------------------------------------------------------------------
class Battle::Battler
  alias __relics_unlosableItem? unlosableItem?
  def unlosableItem?(check_item)
    return true if Prismfall::Relics.relic?(check_item)
    return __relics_unlosableItem?(check_item)
  end

  alias __relics_pbInitEffects pbInitEffects
  def pbInitEffects(batonPass)
    __relics_pbInitEffects(batonPass)
    @prism_relic_braced = false
    @prism_relic_hit = 0
  end

  # Sawsbuck: the Imprint of the land takes the place of its Normal type, and follows the field as it changes.
  alias __relics_pbTypes pbTypes
  def pbTypes(withExtraType = false)
    ret = __relics_pbTypes(withExtraType)
    return ret if !ret.include?(:NORMAL) || @item_id != :IMPRINTANTLER || !Prismfall::Relics.holds?(self, :IMPRINTANTLER)
    land = Prismfall::Relics.land_type(@battle, self)
    return ret if !land
    return ret.map { |t| (t == :NORMAL) ? land : t }.uniq
  end

  alias __relics_pbProcessMoveHit pbProcessMoveHit
  def pbProcessMoveHit(move, user, targets, hitNum, skipAccuracyCheck)
    user.instance_variable_set(:@prism_relic_hit, hitNum) if user
    return __relics_pbProcessMoveHit(move, user, targets, hitNum, skipAccuracyCheck)
  end
end

class Battle::Move
  alias __relics_pbBaseType pbBaseType
  def pbBaseType(user)
    ret = __relics_pbBaseType(user)
    return ret if ret != :NORMAL || !user || user.item_id != :IMPRINTANTLER || !Prismfall::Relics.holds?(user, :IMPRINTANTLER)
    return Prismfall::Relics.land_type(@battle, user) || ret
  end

  # Ledian: punching moves strike three times.
  alias __relics_pbNumHits pbNumHits
  def pbNumHits(user, targets)
    if punchingMove? && pbDamagingMove? && user && Prismfall::Relics.holds?(user, :STARGLOVE)
      return 3
    end
    return __relics_pbNumHits(user, targets)
  end

  alias __relics_pbAdditionalEffectChance pbAdditionalEffectChance
  def pbAdditionalEffectChance(user, target, effectChance = 0)
    ret = __relics_pbAdditionalEffectChance(user, target, effectChance)
    return ret if ret <= 0 || !user
    if Prismfall::Relics.holds?(user, :STARGLOVE) && punchingMove? &&
       user.instance_variable_get(:@prism_relic_hit).to_i > 0
      return 0   # only the first of Ledian's three punches carries the added effect
    end
    return 100 if @id == :ANCIENTPOWER && Prismfall::Relics.holds?(user, :OLDWORLDSCALE)
    return [ret, 50].max if @id == :WATERFALL && Prismfall::Relics.holds?(user, :FALLSHORN)
    return ret
  end
end

# Hariyama: Arm Thrust always strikes five times.
class Battle::Move::HitTwoToFiveTimes
  alias __relics_pbNumHits pbNumHits
  def pbNumHits(user, targets)
    return 5 if @id == :ARMTHRUST && Prismfall::Relics.holds?(user, :SUMOBELT)
    return __relics_pbNumHits(user, targets)
  end
end

# Shiinotic's drains restore three quarters.
class Battle::Move::HealUserByHalfOfDamageDone
  alias __relics_pbEffectAgainstTarget pbEffectAgainstTarget
  def pbEffectAgainstTarget(user, target)
    if Prismfall::Relics.holds?(user, :GLOWCAP) && target.damageState.hpLost > 0
      user.pbRecoverHPFromDrain((target.damageState.hpLost * 0.75).round, target)
      return
    end
    __relics_pbEffectAgainstTarget(user, target)
  end
end

# Hypno's Dream Eater restores three quarters.
class Battle::Move::HealUserByHalfOfDamageDoneIfTargetAsleep
  alias __relics_pbEffectAgainstTarget pbEffectAgainstTarget
  def pbEffectAgainstTarget(user, target)
    if Prismfall::Relics.holds?(user, :OLDPENDULUM) && target.damageState.hpLost > 0
      user.pbRecoverHPFromDrain((target.damageState.hpLost * 0.75).round, target)
      return
    end
    __relics_pbEffectAgainstTarget(user, target)
  end
end

# Magcargo: Shell Smash costs it no Defense or Sp. Def.
class Battle::Move::LowerUserDefSpDef1RaiseUserAtkSpAtkSpd2
  alias __relics_pbEffectGeneral pbEffectGeneral
  def pbEffectGeneral(user)
    return __relics_pbEffectGeneral(user) if !Prismfall::Relics.holds?(user, :EMBERSHELL)
    saved = @statDown
    @statDown = []
    begin
      __relics_pbEffectGeneral(user)
    ensure
      @statDown = saved
    end
  end
end
