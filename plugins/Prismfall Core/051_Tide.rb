#===============================================================================
# Prismfall Core - 051 Tide: low tide for Saltmere's sea cave (story reboot Rev 2.1, Chapter 1; Claude 2026-12-15)
#-------------------------------------------------------------------------------
# The game's other low-tide places (Lacecliff's Lost Thread, the Grey Saltings' Drowned Lane) open at night on the
# real clock. The sea cave (maps 149/155) is on the main road, so it can't make the player wait for night:
#   pf_tide_open!   the dock scene opens it, and the tide goes out as the scene ends.
#   pf_tide_low?    true once opened, while the tide is out, and always at night (as the other coves are).
#   pf_tide_wait    the breakwater bench: "Wait for the tide to turn?" flips it, any time after the dock scene.
# Before the dock scene the tide stays in, night or day, so the cave can't be entered ahead of its story.
# The cave's entrance events (water at high tide, sand at low) page on the script condition `pf_tide_low?`. Every change
# refreshes the map. The state is two map flags, so it is saved with the game.
#===============================================================================
module Prismfall
  module Tide
    OPEN = :tide_open
    LOW  = :tide_low

    def self.flags
      return PrismfallMaps.flags if defined?(PrismfallMaps) && $PokemonGlobal && PrismfallMaps.flags
      return {}
    end

    def self.open?
      return !!flags[OPEN]
    end

    def self.night?
      return defined?(PBDayNight) && PBDayNight.isNight?
    end

    def self.low?
      return false if !open?
      return night? || !!flags[LOW]
    end

    def self.open!
      flags[OPEN] = true
      flags[LOW] = true
      refresh
      return true
    end

    # The bench: low <-> high. Returns the new state, or nil before the dock scene.
    def self.turn!
      return nil if !open?
      flags[LOW] = !flags[LOW]
      refresh
      return low?
    end

    def self.refresh
      $game_map.need_refresh = true if $game_map
    end
  end
end

def pf_tide_open!; return Prismfall::Tide.open!; end
def pf_tide_low?;  return Prismfall::Tide.low?;  end

def pf_tide_wait
  if !Prismfall::Tide.open?
    pbMessage(_INTL("The sea slaps at the breakwater. The tide is in."))
    return false
  end
  if Prismfall::Tide.night?
    pbMessage(_INTL("It's night. The tide is out, and it stays out until morning."))
    return false
  end
  question = Prismfall::Tide.low? ? _INTL("The tide is out. Wait for it to come back in?") :
                                    _INTL("The tide is in. Wait for it to go out?")
  return false if !pbConfirmMessage(question)
  low = nil
  pbFadeOutIn { low = Prismfall::Tide.turn! }
  pbMessage(low ? _INTL("You wait on the bench. The water drains back off the sand.") :
                  _INTL("You wait on the bench. The sea comes back in over the sand."))
  return true
end
