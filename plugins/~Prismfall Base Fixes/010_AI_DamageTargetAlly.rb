#===============================================================================
# Prismfall Base Fixes - 010 AI scoring for Flame Burst (base Essentials v21.1 bug)
#-------------------------------------------------------------------------------
# Data/Scripts "215_AI_MoveEffects_MoveAttributes.rb", the "DamageTargetAlly" score (Flame Burst: the target's allies
# take 1/16 of their HP), loops over target.battler.allAllies, which are Battle::Battler objects, and then asks each
# one for b.battler.takesIndirectDamage?. Battle::Battler has no #battler, so the AI raises NoMethodError whenever a
# Pokemon that knows Flame Burst weighs it against a target with an ally next to it (a double battle). Found by
# tools/harness/run_gym_sims.rb (Gym 16, 2026-12-14). The same score, re-registered under the same name, asking the
# battler itself; nothing else changes.
#===============================================================================
Battle::AI::Handlers::MoveEffectAgainstTargetScore.add("DamageTargetAlly",
  proc { |score, move, user, target, ai, battle|
    target.battler.allAllies.each do |b|
      next if !b.near?(target.battler) || !b.takesIndirectDamage?
      score += 10
      if ai.trainer.has_skill_flag?("HPAware")
        score += 10 if b.hp <= b.totalhp / 16
      end
    end
    next score
  }
)
