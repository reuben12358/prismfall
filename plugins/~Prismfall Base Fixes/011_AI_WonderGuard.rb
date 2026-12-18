#===============================================================================
# The AI thinks nothing can hurt Wonder Guard (Claude, 2026-12-18)
#-------------------------------------------------------------------------------
# Battle::AI#pbPredictMoveFailureAgainstTarget asks the move whether the target's ability makes it immune
# (pbImmunityByAbility). Wonder Guard's handler answers from target.damageState.typeMod, the effectiveness of the move
# in progress - and while the AI is only thinking, no move is in progress, so the number is whatever the last hit left
# there (nothing, on the first turn). Every damaging move, super effective or not, scored as "will fail" (20).
#
# What that did: a trainer's Pokemon would never attack a Shedinja. With the AI on the player's side (the fought-battle
# walk of Acts II-III) Ruin Maniac Lucan's Lv 40 Shedinja beat six Lv 44 Pokemon in 47 turns, four times running, with
# Night Slash and Bite on the field: the AI switched for ever between two Pokemon whose moves it thought useless. In the
# game itself it is the same hole from the other side: one Shedinja in the player's party walls any trainer.
#
# Fix: fill in the effectiveness of the move being considered for the length of the check, and put the old value back.
#===============================================================================
class Battle::AI
  alias pf_wonderguard_pbPredictMoveFailureAgainstTarget pbPredictMoveFailureAgainstTarget unless method_defined?(:pf_wonderguard_pbPredictMoveFailureAgainstTarget)
  def pbPredictMoveFailureAgainstTarget
    b = (@target.battler rescue nil)
    return pf_wonderguard_pbPredictMoveFailureAgainstTarget if !b || !b.damageState
    saved = b.damageState.typeMod
    begin
      if @move.move.pbDamagingMove?
        b.damageState.typeMod = @move.move.pbCalcTypeMod(@move.rough_type, @user.battler, b)
      end
      return pf_wonderguard_pbPredictMoveFailureAgainstTarget
    ensure
      b.damageState.typeMod = saved
    end
  end
end
