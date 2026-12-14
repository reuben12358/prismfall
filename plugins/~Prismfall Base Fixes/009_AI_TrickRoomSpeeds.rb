#===============================================================================
# Prismfall Base Fixes - 009 AI scoring for Trick Room under Tailwind or Swamp (base Essentials v21.1 bug)
#-------------------------------------------------------------------------------
# Data/Scripts "220_AI_MoveEffects_SwitchingActing.rb", the "StartSlowerBattlersActFirst" (Trick Room) score, does
#     foe_speeds.last *= 2 if user.pbOpposingSide.effects[PBEffects::Tailwind] > 1
# which Ruby reads as foe_speeds.last = foe_speeds.last * 2: Array has no #last=, so the AI raises NoMethodError
# whenever a Pokemon that knows Trick Room weighs it while either side has Tailwind (or Swamp) up, and the battle
# stops. Found by tools/harness/run_gym_sims.rb (Gym 17, Celestine's double, 2026-12-14). The same score, re-registered
# under the same name with the last element doubled or halved by index; nothing else changes.
#===============================================================================
Battle::AI::Handlers::MoveEffectScore.add("StartSlowerBattlersActFirst",
  proc { |score, move, user, ai, battle|
    # Get the speeds of all battlers
    ally_speeds = []
    foe_speeds = []
    ai.each_battler do |b, i|
      if b.opposes?(user)
        foe_speeds.push(b.rough_stat(:SPEED))
        foe_speeds[-1] *= 2 if user.pbOpposingSide.effects[PBEffects::Tailwind] > 1
        foe_speeds[-1] /= 2 if user.pbOpposingSide.effects[PBEffects::Swamp] > 1
      else
        ally_speeds.push(b.rough_stat(:SPEED))
        ally_speeds[-1] *= 2 if user.pbOwnSide.effects[PBEffects::Tailwind] > 1
        ally_speeds[-1] /= 2 if user.pbOwnSide.effects[PBEffects::Swamp] > 1
      end
    end
    # Just in case a side has no battlers
    next Battle::AI::MOVE_USELESS_SCORE if ally_speeds.length == 0 || foe_speeds.length == 0
    # Invert the speeds if Trick Room applies (and will last longer than this round)
    if battle.field.effects[PBEffects::TrickRoom] > 1
      foe_speeds.map! { |val| 100_000 - val }    # 100_000 is higher than speed can
      ally_speeds.map! { |val| 100_000 - val }   # possibly be; only order matters
    end
    # Score based on the relative speeds
    next Battle::AI::MOVE_USELESS_SCORE if ally_speeds.min > foe_speeds.max
    if foe_speeds.min > ally_speeds.max
      score += 20
    elsif ally_speeds.sum / ally_speeds.length < foe_speeds.sum / foe_speeds.length
      score += 10
    else
      score -= 10
    end
    next score
  }
)
