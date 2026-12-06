#===============================================================================
# Prismfall Base Fixes - 006: an interpreter is never updated from inside itself
#-------------------------------------------------------------------------------
# A PARALLEL event whose Script command waits (pbWait, pbMessage, pbFadeOutIn) keeps the map alive while it waits
# (pbUpdateSceneMap -> Scene_Map#miniupdate -> every event's update), and Game_Event#update then runs this same
# interpreter again. It is still on the same command, so it runs the same script again, which waits again... until
# "stack level too deep" and the game closes. Found by the Ch15 walk on entering Gym 14's Living Nave (391 "Living
# Nave Pew Sync"); the same shape was on 392, 452, 471 and 473 (mapgen/layouts/story_fixes.py takes the waits out of
# those five; this guard is for the next one).
# The busy mark is kept outside the object: interpreters are written into the save file (a checkpoint saves from
# inside a command), and a saved "busy" would never clear.
#===============================================================================
class Interpreter
  PRISMFALL_BUSY = {}.compare_by_identity

  alias prismfall_reentry_update update unless method_defined?(:prismfall_reentry_update)
  def update
    return if PRISMFALL_BUSY[self]
    PRISMFALL_BUSY[self] = true
    begin
      prismfall_reentry_update
    ensure
      PRISMFALL_BUSY.delete(self)
    end
  end
end
