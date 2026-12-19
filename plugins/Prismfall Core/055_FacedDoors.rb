#===============================================================================
# Prismfall Core - 055 Faced doors (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# An action-button event with no sprite, on a tile the player can walk onto, is "over_trigger" to the engine: it only
# answers when the player stands ON it and presses the button. Facing it and pressing does nothing
# (Game_Player#check_event_trigger_there skips it). For a hidden item that is the point. For a door it reads as a
# dead door: ten of the game's doors were like this, among them the Midstair lift cage down to Underveil, the main
# road into Chapter 16 (found by the Acts IV-V walk, which pressed the button in front of it five times).
#
# So: when nothing else answered the button, a DOOR in front of the player does. A door is an action page with a
# transfer in it (Transfer Player, or a script that sets $game_temp.player_new_map_id). Nothing else changes: hidden
# items, plaques and floor marks still need to be stood on, and a door that already answered is not started twice.
#
# Prepended, so it holds whichever plugin defines check_event_trigger_there last (the v21.1 hotfixes redefine it).
#===============================================================================
module Prismfall
  module FacedDoors
    def self.door?(event)
      list = event.list
      return false if !list
      return list.any? do |c|
        (c.code == 201) ||
          ([355, 655].include?(c.code) && c.parameters[0].to_s.include?("player_new_map_id"))
      end
    end

    def check_event_trigger_there(triggers)
      result = super
      return result if result || !triggers.include?(0)
      return result if $game_system.map_interpreter.running?
      nx = @x + (@direction == 6 ? 1 : @direction == 4 ? -1 : 0)
      ny = @y + (@direction == 2 ? 1 : @direction == 8 ? -1 : 0)
      return result if !$game_map.valid?(nx, ny)
      $game_map.events.each_value do |event|
        next if event.trigger != 0 || !event.at_coordinate?(nx, ny) || event.jumping?
        next if !event.over_trigger? || !Prismfall::FacedDoors.door?(event)
        event.start
        if event.starting
          result = true
          break
        end
      end
      return result
    end
  end
end

class Game_Player
  prepend Prismfall::FacedDoors
end
