#===============================================================================
# Prismfall Core - 053 The story reboot's Act I, side by side with the old one (Claude, 2026-12-16)
#-------------------------------------------------------------------------------
# Rev 2.1's Act I (story/50-53_REBOOT_SCRIPT_CH1-4.md, design/REBOOT_ACT1_BUILD.md) is built on the same maps as the
# old Act I. Old Act II still expects the old Act I's state, so the two live side by side until the cut-over:
#   * S195 REBOOT_ACT1 off (every save today): the old Act I plays. Events whose name starts "RB " (the reboot's,
#     mapgen/layouts/story_reboot_ch*.py) are taken off each map as it is set up.
#   * S195 on: the reboot's Act I plays. The old events in RETIRED are taken off instead.
# Nothing is deleted from a map file: an event is left out of the Game_Map when the map is set up
# (:on_game_map_setup, before its events exist), so switching S195 and walking onto the map changes which story runs.
# Debug > Prismfall > "Story reboot: Act I" switches it. The cut-over sets it at New Game and then deletes RETIRED's
# events for real.
#===============================================================================
module Prismfall
  module Reboot
    SWITCH = 195          # S195 REBOOT_ACT1 (design/FLAGS.md)
    PREFIX = "RB "

    # map id => names of the old Act I story events the reboot replaces there (filled in chapter by chapter, from the
    # "Replaces" column of design/REBOOT_ACT1_BUILD.md and each script's "Replaces" notes).
    RETIRED = {}

    def self.act1?
      return false if !$game_switches
      return $game_switches[SWITCH] ? true : false
    end

    def self.act1=(on)
      $game_switches[SWITCH] = on ? true : false if $game_switches
      $game_map.need_refresh = true if $game_map
    end

    # Which events of map `map_id` stay out of the Game_Map, by name.
    def self.left_out?(map_id, name)
      name = name.to_s
      return (RETIRED[map_id] || []).include?(name) if act1?
      return name.start_with?(PREFIX)
    end

    def self.prune(map_id, map)
      return 0 if !map || !map.events
      before = map.events.size
      map.events = map.events.reject { |_id, ev| left_out?(map_id, ev.name) }
      return before - map.events.size
    end
  end
end

EventHandlers.add(:on_game_map_setup, :prismfall_story_reboot,
  proc { |map_id, map, _tileset| Prismfall::Reboot.prune(map_id, map) }
)

MenuHandlers.add(:debug_menu, :prismfall_story_reboot, {
  "name"        => _INTL("Story reboot: Act I"),
  "parent"      => :prismfall_core_menu,
  "description" => _INTL("Play the story reboot's Act I (S195) or the old one. Takes effect on the next map."),
  "effect"      => proc {
    on = !Prismfall::Reboot.act1?
    Prismfall::Reboot.act1 = on
    pbMessage(_INTL("Story reboot Act I: {1}. Walk onto another map for it to take effect.", on ? "ON" : "OFF"))
  }
})
