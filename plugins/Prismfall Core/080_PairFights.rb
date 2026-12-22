#===============================================================================
# Prismfall Core - 080 Two trainers, and one Pokemon left (Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# Essentials makes a fight against two trainers a 2v2, and when the player has one Pokemon standing it tries 1v1, finds
# the second trainer has nowhere to send theirs, and raises: the event stopped with a script error and the fight was
# skipped. Found on the Ruin road (Hollis and Roman, Cogsworth); any pair on any road did it. Now the one Pokemon stands
# against both of them (1v2), and two against three trainers are 2v3. Test: run_break_guards.rb.
#===============================================================================
module Prismfall
  module PairFights
    def pbEnsureParticipants
      if trainerBattle? && @opponent.length > 1
        mine = pbAbleTeamCounts(0)
        if mine.length == 1 && mine[0] > 0 && mine[0] < @sideSizes[0] && @sideSizes[1] >= @opponent.length
          @sideSizes = [mine[0], @sideSizes[1]]
        end
      end
      super
    end
  end
end
Battle.prepend(Prismfall::PairFights)
