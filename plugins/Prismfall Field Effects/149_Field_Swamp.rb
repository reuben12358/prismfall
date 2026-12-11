#===============================================================================
# SWAMP - the marshes nobody poisoned. Reuben, 2026-12-11: "not having a swamp
# field doesnt make sense coz we have a deep forest". After Reborn's Swamp Field
# (the field that drains Speed every turn), reshaped for Prismfall: Mirefen's
# toxic marsh stays the Corrosive Mire; this is the plain mud, reed and salt
# marsh. The Grey Saltings (541), the Reedholms (580), Leechman's Walk (640).
# Family: Telluric.
#
#   the mud        at the end of every turn every grounded Pokemon loses a stage
#                  of Speed (Reborn: "Pokemon's Speed lowered by one stage each
#                  turn"). Spared: anything airborne, Swift Swim, Quick Feet,
#                  Heavy-Duty Boots (wading boots), and anything rooted (Ingrain,
#                  the Telluric Seed: Prismfall's own twist, the roots hold it
#                  up). Clear Body & co., Mist and a Substitute stop it, Contrary
#                  turns it round. Nobody lowered it, so Defiant and Competitive
#                  stay quiet (Reborn's own drain has no attacker either).
#   the murk       Mud Bomb, Mud Shot, Mud-Slap, Muddy Water, Surf, Sludge Wave,
#                  Gunk Shot, Brine, Smack Down, Thousand Arrows x1.5 (Smack Down
#                  and Thousand Arrows also hit as Water); Poison x1.5 against
#                  grounded targets; Earthquake, Magnitude, Bulldoze x0.25 (the
#                  ground is soup); Self-Destruct, Explosion, Misty Explosion,
#                  Mind Blown fail (the damp).
#   sleep          Sleep Powder never misses; a sleeping Pokemon loses 1/16 HP a
#                  turn (the swamp saps it).
#   water          Aqua Ring heals twice as much; Dry Skin drinks the murk (1/16);
#                  Water Compaction +2 Def every turn on the ground; Gooey and
#                  Tangling Hair lower Speed by two; Strength Sap heals 30% more.
#   in and out     Water Pledge + Grass Pledge turn a Meadow, a Beach, a Wasteland
#                  or no field into a Swamp (Reborn); two Sludge Waves or Acid
#                  Sprays poison it into the Corrosive Mire (as on Water Surface).
#                  Battles in a puddle environment with no map field are swamp.
#   Roar           Reborn's line.
#===============================================================================
module FieldEffects
  module Swamp
    ID = :SWAMP
    MURK_MOVES  = [:MUDBOMB, :MUDSHOT, :MUDSLAP, :MUDDYWATER, :SURF, :SLUDGEWAVE, :GUNKSHOT, :BRINE,
                   :SMACKDOWN, :THOUSANDARROWS].freeze
    SOGGY_MOVES = [:EARTHQUAKE, :MAGNITUDE, :BULLDOZE].freeze
    BLASTS      = [:SELFDESTRUCT, :EXPLOSION, :MISTYEXPLOSION, :MINDBLOWN].freeze
    WADERS      = [:SWIFTSWIM, :QUICKFEET].freeze
    BOOTS       = [:HEAVYDUTYBOOTS].freeze
    # Fields a Water + Grass Pledge combination floods into a swamp.
    FLOODABLE   = [:NONE, :MEADOW, :BEACH, :WASTELAND].freeze
    # Status moves that raise the user's Speed (Agility, Rock Polish, Autotomize, Dragon Dance, Shift Gear, Quiver Dance).
    SPEED_UP_FCS = /\ARaiseUser(Speed\d|AtkSpd1|Atk1Spd2|SpAtkSpDefSpd1)/

    def self.on?(battle)
      return FieldEffects.respond_to?(:current) && FieldEffects.current(battle) == ID
    end

    def self.say(battle, key, text, *args)
      said = (FieldEffects.state(battle)[:swamp_said] ||= Hash.new(0))
      return if said[key] >= 2
      said[key] += 1
      battle.pbDisplay(FieldEffects.format(text, *args))
    end

    def self.rooted?(battler)
      return battler.effects[PBEffects::Ingrain] ? true : false
    end

    # Does the mud take this battler's Speed this turn?
    def self.sinks?(battler)
      return false if !battler || battler.fainted?
      return false if battler.airborne?
      return false if battler.hasActiveAbility?(WADERS)
      return false if battler.hasActiveItem?(BOOTS)
      return false if rooted?(battler)
      return true
    end

    def self.sink!(battle, battler)
      return false if !on?(battle) || !sinks?(battler)
      return false if !battler.pbCanLowerStatStage?(:SPEED, nil, nil, false)
      say(battle, :sink, "The swamp is sucking {1} down!", battler.pbThis(true))
      # The battler itself as the cause: nobody lowered it, so Defiant / Competitive
      # do not answer (Clear Body & co. were checked above with no cause).
      battler.pbLowerStatStage(:SPEED, 1, battler)
      return true
    end
  end
end

FieldEffects.register(:SWAMP, {
  :name          => "Swamp",
  :backdrop      => "field_swamp",
  :family        => :telluric,
  :intro_message => "The field is swamped!",
  :description   => "Mud, reeds and black water. Everything that stands in it sinks a little more every turn; whatever swims, flies or puts down roots does not. The murk feeds mud and water attacks, poison spreads through it, quakes drown in it, and nothing dry enough to explode will.",
  :notes         => [
    "The mud: at the end of every turn every grounded Pokémon loses one stage of Speed. Spared: Flying types and anything else airborne, Swift Swim, Quick Feet, Heavy-Duty Boots, and rooted Pokémon (Ingrain, the Telluric Seed). Clear Body, White Smoke, Full Metal Body, Mist and a Substitute stop it; Contrary turns it into a raise.",
    "The murk: Mud Bomb, Mud Shot, Mud-Slap, Muddy Water, Surf, Sludge Wave, Gunk Shot, Brine, Smack Down, Thousand Arrows x1.5; Smack Down and Thousand Arrows also hit as Water. Poison-type moves x1.5 against grounded targets.",
    "The ground is soup: Earthquake, Magnitude, Bulldoze x0.25. The damp: Self-Destruct, Explosion, Misty Explosion and Mind Blown fail.",
    "Sleep Powder never misses. A sleeping Pokémon loses 1/16 of its HP every turn.",
    "Aqua Ring heals twice as much. Dry Skin heals 1/16 a turn. Water Compaction raises Defense by two every turn on the ground. Gooey and Tangling Hair lower Speed by two. Strength Sap heals 30% more.",
    "Water Pledge and Grass Pledge together flood a Meadow, a Beach or a Wasteland into a Swamp. 2 Sludge Waves or Acid Sprays poison it -> Corrosive Mire.",
    "Telluric Seed: +1 Defense, +1 Sp. Def, and Ingrain: the roots hold it up out of the mud."
  ],
  :nature_power  => :MUDDYWATER,
  :camouflage    => :WATER,
  :secret_power  => 6,   # Mud Shot: Speed -1
  :move_mods     => FieldEffects::Swamp::MURK_MOVES.map { |m| [m, 1.5] }.to_h.merge(
                      FieldEffects::Swamp::SOGGY_MOVES.map { |m| [m, 0.25] }.to_h),
  :move_messages => FieldEffects::Swamp::MURK_MOVES.map { |m| [m, "The murk strengthened the attack!"] }.to_h.merge(
                      FieldEffects::Swamp::SOGGY_MOVES.map { |m| [m, "The attack dissipated in the soggy ground..."] }.to_h),
  :damage_mods   => [
    { :types => [:POISON], :category => :damaging, :target => { :grounded => true }, :mult => 1.5,
      :message => "The poison spread through the murk!" }
  ],
  :extra_types   => [{ :moves => [:SMACKDOWN, :THOUSANDARROWS], :add => :WATER }],
  :accuracy_mods => [{ :moves => [:SLEEPPOWDER], :always_hit => true }],
  :move_fails    => [{ :moves => FieldEffects::Swamp::BLASTS, :message => "The dampness prevents the explosion!" }],
  :end_of_round  => [
    { :battlers => { :status => [:SLEEP] }, :damage => 1/16r, :message => "{1}'s strength is sapped by the swamp!" },
    { :battlers => { :abilities => [:DRYSKIN] }, :heal => 1/16r, :message => "{1}'s Dry Skin soaked up the murk!" },
    { :battlers => { :condition => proc { |_battle, b| b.effects[PBEffects::AquaRing] } }, :heal => 1/16r,
      :message => "The murky water fed {1}'s Aqua Ring!" },
    { :battlers => { :abilities => [:WATERCOMPACTION], :grounded => true }, :stats => { :DEFENSE => 2 },
      :message => "{1}'s Water Compaction packed it hard in the mud!" }
  ],
  :transitions   => [
    { :moves => [:SLUDGEWAVE, :ACIDSPRAY], :to => :CORROSIVE_MIRE, :uses => 2, :even_if_failed => true,
      :progress_message => "Sludge is seeping into the swamp... ({1} more)",
      :message => "The swamp turned to bubbling toxic murk!" }
  ],
  :hooks         => {
    :end_of_round => proc { |battle|
      battle.pbPriority(true).each { |b| FieldEffects::Swamp.sink!(battle, b) }
    },
    :after_move => proc { |battle, user, _targets, move, _num_hits|
      next if !move || move.id != :ROAR || !user   # said whether or not anything is blown away
      battle.pbDisplay(_INTL("What are ya doin' in my swamp?!"))
    },
    :ai_score => proc { |score, move, user, ai, battle; sw, fc, b|
      next score if !ai.trainer.medium_skill?
      sw = FieldEffects::Swamp
      b  = user.battler
      fc = move.move.function_code.to_s
      # Speed boosts sink back into the mud; roots stop the sinking.
      score -= 15 if move.move.statusMove? && fc =~ sw::SPEED_UP_FCS && sw.sinks?(b)
      score += 20 if move.id == :INGRAIN && sw.sinks?(b) && !sw.rooted?(b)
      score += 10 if move.id == :AQUARING && !b.effects[PBEffects::AquaRing]
      score += 10 if move.id == :SLEEPPOWDER
      next score
    }
  },
  :seed => { :item => :TELLURICSEED, :stats => { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 }, :effects => [:ingrain],
             :message => "{1}'s {2} sank its roots into the mud!" }
})

#===============================================================================
# Engine side
#===============================================================================
# Gooey and Tangling Hair: the mud takes two stages, not one (Reborn).
if defined?(Battle::AbilityEffects::OnBeingHit)
  [:GOOEY, :TANGLINGHAIR].each do |abil|
    Battle::AbilityEffects::OnBeingHit.add(abil,
      proc { |_ability, user, target, move, battle|
        next if !move.pbContactMove?(user)
        n = FieldEffects::Swamp.on?(battle) ? 2 : 1
        user.pbLowerStatStageByAbility(:SPEED, n, target, true, true)
      }
    )
  end
end

# Strength Sap: the swamp's sap heals 30% more (Reborn).
if defined?(Battle::Move::HealUserByTargetAttackLowerTargetAttack1)
  class Battle::Move::HealUserByTargetAttackLowerTargetAttack1
    alias prismfall_swamp_pbEffectAgainstTarget pbEffectAgainstTarget unless method_defined?(:prismfall_swamp_pbEffectAgainstTarget)
    def pbEffectAgainstTarget(user, target)
      if !FieldEffects::Swamp.on?(@battle) || target.hasActiveAbility?(:LIQUIDOOZE, true)
        return prismfall_swamp_pbEffectAgainstTarget(user, target)
      end
      max_stage = Battle::Battler::STAT_STAGE_MAXIMUM
      stage     = target.stages[@statDown[0]] + max_stage
      base      = (target.attack.to_f * Battle::Battler::STAT_STAGE_MULTIPLIERS[stage] /
                   Battle::Battler::STAT_STAGE_DIVISORS[stage]).floor
      prismfall_swamp_pbEffectAgainstTarget(user, target)
      return if !user.canHeal? || user.fainted?
      base  = (base * 1.3).floor if user.hasActiveItem?(:BIGROOT)
      extra = (base * 0.3).floor
      return if extra <= 0
      user.pbRecoverHP(extra)
      @battle.pbDisplay(_INTL("The swamp's murk thickened the sap for {1}!", user.pbThis(true)))
    end
  end
end

# Water Pledge + Grass Pledge: the swamp they raise floods the whole field
# (Reborn: "The pledges combined and formed a swamp!"). Only open ground floods:
# gyms and arenas keep their own fields.
if defined?(Battle::Move::PledgeMove)
  class Battle::Move::PledgeMove
    alias prismfall_swamp_pbEffectAfterAllHits pbEffectAfterAllHits unless method_defined?(:prismfall_swamp_pbEffectAfterAllHits)
    def pbEffectAfterAllHits(user, target)
      combo = @pledgeCombo && @comboEffect == :Swamp
      prismfall_swamp_pbEffectAfterAllHits(user, target)
      return if !combo || !@battle.respond_to?(:change_field)
      cur = FieldEffects.current(@battle)
      if cur == FieldEffects::Swamp::ID
        @battle.pbDisplay(_INTL("The pledges combined and reinforced the swamp!"))
      elsif FieldEffects::Swamp::FLOODABLE.include?(cur)
        @battle.change_field(FieldEffects::Swamp::ID, "The pledges combined and flooded the field into a swamp!")
      end
    end
  end
end
