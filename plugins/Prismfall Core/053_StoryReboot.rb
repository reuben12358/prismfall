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
    # "Replaces" column of design/REBOOT_ACT1_BUILD.md and each script's "Replaces" notes). Flavour NPCs whose lines
    # are old-story stay: Gemini rewrites them (gemini_recommends/2026-12-15_story-reboot-act1-to-3/CH1_OLD_LINES.md).
    RETIRED = {
      # Chapter 1 (story/50_REBOOT_SCRIPT_CH1.md, mapgen/layouts/story_reboot_ch1.py)
      110 => ["Mum's letter"],
      109 => ["Prologue intro", "Rail watch 1", "Rail watch 2", "Rail watch 3", "Rail watch 4", "Rail watch 5",
              "Captain Edda", "Aurelian Voss", "Mug ring", "Gangway"],
      100 => ["Docking", "Customs gate 1", "Customs gate 2", "Customs gate 3", "Edda's last call 1", "Edda's last call 2",
              "Edda's last call 3", "Calla", "Captain Edda", "Aurelian Voss (dock)", "Boy (pier)", "Boy's Mother (pier)",
              "Woman with crate (pier)", "Kestrel K1", "Juno (lab yard)", "Sendoff 1", "Sendoff 2", "Sendoff 3",
              "Sendoff 4", "Larch (sendoff)", "Juno (sendoff)", "North Exit Lookout", "Pre-Starter North Gate 1",
              "Pre-Starter North Gate 2", "Pre-Starter North Gate 3", "Pre-Starter North Gate 4",
              "Pre-Starter North Gate 5"],
      103 => ["Professor Larch", "Juno", "Kestrel (loft)", "Starter table", "Rowan Ashby", "Juno (station)",
              "Imprint scanner"],
      520 => ["Juno tutorial 1", "Juno tutorial 2", "Juno tutorial 3", "Juno tutorial 4", "Stile send-off 1",
              "Stile send-off 2", "Stile send-off 3", "Hale Bell send-off N 1", "Hale Bell send-off N 2",
              "Hale Bell send-off N 3", "Hale Bell send-off S 1", "Hale Bell send-off S 2", "Hale Bell send-off S 3",
              "Hale Bell send-off S 4", "Accord barrier 1", "Accord barrier 2", "Accord barrier 3", "Accord barrier 4",
              "Accord guard", "Accord guard (aside)", "Professor Larch", "Shepherd", "Wooloo"],
      140 => ["Juno J1", "Kestrel", "Gate Warden", "North Gate bar 1", "North Gate bar 2", "North Gate bar 3",
              "North Gate bar 4", "North Gate bar 5", "North Gate bar 6", "Arrival (East Gate)", "Royal notice"],
      146 => ["Dorian at the breakwater", "Salt-caramel (Juno)"],
      149 => ["The Quieted Tide Stone", "Dockworkers Standoff Marker"]
    }

    # The reboot's choice keys (PROPOSAL Rev 2.1 s12.1); the tallies (052) read them.
    CHOICES = {
      :ch1_tide_stone     => { :values => [:turned_in, :deal], :once => true, :description => "Ch1: the Tide Stone survey - the Harbour Office or the dockworkers" },
      :tessa_ch2          => { :values => [:ambush, :ledger], :once => true, :description => "Ch2 (Tessa): the shrine ambush" },
      :ch4_lumen_split    => { :values => [:hold_square, :rush_vault], :once => true, :description => "Ch4: Lumen's blackout - hold the square or rush the vault" },
      :ch6_mirefen_strike => { :values => [:strike, :convoy, :third_road], :once => true, :description => "Ch6: Mirefen - Maren's strike, Zenith's convoy, or the filter towers" },
      :ch8_reids_bridge   => { :values => [:turn_in, :cover, :let_cross], :once => true, :description => "Ch8: Reid's bridge at night" },
      :ch9_siege          => { :values => [:vault, :gates], :once => true, :description => "Ch9: the siege of Verdance" },
      :ch10_standoff      => { :values => [:astrid, :hollis, :mediate], :once => true, :description => "Ch10: the Rimeholt border standoff" },
      :ch10_mila_split    => { :values => [:reid_returns, :save_frostwick, :stop_solis], :once => true, :description => "Ch10: Mila's split road" },
      :ch12_ruin_ponr     => { :values => [:canon, :ruin], :once => true, :description => "Ch12: the Ruin Route's point of no return" },
      :ch15_roman_deal    => { :values => [:clean, :backs_orin], :once => true, :description => "Ch15: Roman's clean deal (computed)" },
      :ch18_front         => { :values => [:hold_line, :push_through], :once => true, :description => "Ch18: the Bone-Carters' front" },
      :ch20_seat          => { :values => [:refuse, :accept], :once => true, :description => "Ch20: Orin's seat" }
    }

    # The Travelling Octave (PROPOSAL s12.7): each specialist banks a stone or tutor; the sixth gives the Eevee and
    # pays every banked stone out at once.
    def self.octave_bank(n, item)
      flags = PrismfallMaps.flags
      bank = (flags[:octave_bank] ||= {})
      return false if bank.key?(n)
      bank[n] = item
      return true
    end

    def self.octave_banked
      return ((PrismfallMaps.flags[:octave_bank] rescue nil) || {}).dup
    end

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

Prismfall::Narrative::CHOICES.merge!(Prismfall::Reboot::CHOICES) if defined?(Prismfall::Narrative::CHOICES)

# Page conditions on the map-story flags (pfm_set / pfm_add), for events that appear once a side quest starts:
#   Condition: map_flag(:sq03_storm_logs_started)      Condition: map_count(:sq05_wooloo_count) >= 3
if defined?(Prismfall::Conditions::FUNCTIONS) && !Prismfall::Conditions::FUNCTIONS.frozen?
  Prismfall::Conditions::FUNCTIONS["map_flag"]  = [1, proc { |k| ($PokemonGlobal && PrismfallMaps.flags[k.to_sym]) ? true : false }]
  Prismfall::Conditions::FUNCTIONS["map_count"] = [1, proc { |k| ($PokemonGlobal && PrismfallMaps.flags[k.to_sym]).to_i }]
end

# Gym 1 (Dorian) ends Chapter 1's main line: RB_CH1_STEP 8 -> 9 (the Tide Stone choice made, the badge won).
EventHandlers.add(:prismfall_badge_awarded, :prismfall_story_reboot,
  proc { |n|
    next if !Prismfall::Reboot.act1? || !$game_variables
    $game_variables[150] = 9 if n == 1 && $game_variables[150] >= 8
  }
)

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
