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
      149 => ["The Quieted Tide Stone", "Dockworkers Standoff Marker"],
      145 => ["Pageant"],                  # the old Pageant night (Hollow, the Mourner; it set STORY_CHAPTER 3)
      154 => ["Juno reveal", "Juno"],      # the old companion Juno in the stalls during Gym 1
      # Chapter 2 (story/51_REBOOT_SCRIPT_CH2.md, mapgen/layouts/story_reboot_ch2.py). The old Briarwick arc (the
      # Meridian pylon, Thistle's night watch, the funeral, Tamsin in the square), the Glasswood (V105: the Veil, the
      # Accord cordons it lifted) and the old companion Juno's scenes on the Weavers' Road. The cordons, the cache,
      # the north gate and the shrine's placeholders come back as RB events.
      541 => ["Wreckers' cache", "The Saltings"],
      552 => ["The Dyers' Ford", "Meridian Surveyor", "Survey flag 1", "Survey flag 2", "Survey flag 3"],
      540 => ["The Lea"],
      521 => ["Forest Cordon Guard 1", "Forest Cordon Guard 2", "Forest Cordon Guard 3", "Forest-road cordon 1",
              "Forest-road cordon 2", "Forest-road cordon 3", "Cordon Warden"],
      524 => ["Kestrel", "Wood entry 1", "Wood entry 2", "Wood entry 3", "Wood entry 4", "Juno at the Veil 1",
              "Juno at the Veil 2", "Juno at the Veil 3", "Accord cordon 1", "Accord cordon 2", "Accord cordon 3",
              "Cordon notice"],
      120 => ["Arrival", "Juno (arrival)", "Stage manager", "Tamsin (square)", "Pylon watch 1", "Pylon watch 2",
              "Pylon watch 3", "Bereaved 1", "Bereaved 2", "Pallbearer Thistle", "Lattice pylon", "Meridian Linesman",
              "Finch", "Hoar Road North Gate 1", "Hoar Road North Gate 2", "Hoar Road North Gate 3",
              "Hoar Road North Gate 4", "Hoar Road North Gate 5", "Hoar Road North Gate 6"],
      123 => ["Loft manager", "Tamsin (loft)", "Juno (loft)"],     # the Guildhall loft's copy of the old confession
      130 => ["Tamsin (lobby)"],
      131 => ["Juno"],
      529 => ["Moss-Stone Woodland Shrine", "Resonance Cage West", "Resonance Cage East",
              "Dropped Foundation Ledger Crate", "Patrol Route 1 Marker (West)", "Patrol Route 2 Marker (East)",
              "Back to Gossamer Wood W", "Back to Gossamer Wood E"],
      # Chapter 3 (story/52_REBOOT_SCRIPT_CH3.md, mapgen/layouts/story_reboot_ch3.py). The old Chapter 4 (CH4_STEP,
      # V124): Kestrel's K2 on the Gullcry gap, Frostwick's old welcome at the east gate, Ebbmouth's eel stall, the
      # strike vote, the Night the Ebb Stopped and its morning, Larch in the Ebbmouth Center, the Reyes kitchen, the
      # tide-flat calf. The Tidelock door and the towpath gates come back as RB events that open with the reboot's steps.
      570 => ["Frostwick East Gate 1", "Frostwick East Gate 2", "Frostwick East Gate 3", "Frostwick East Gate 4",
              "Frostwick East Gate 5"],
      571 => ["Gale Post desk"],
      569 => ["Sled-Pack Bench (#14)"],
      561 => ["Kestrel K2", "Kestrel (built K2, retired)", "Gullcry gap 1", "Gullcry gap 2", "Gullcry gap 3",
              "Gullcry gap 4"],
      160 => ["Ebbmouth arrival", "The Night the Ebb Stopped", "The morning after", "Pick One", "Kestrel (eel stall)",
              "Marisol (eel stall)", "Eel stall 1", "Eel stall 2", "Eel stall 3", "Tidelock (shut)", "Towpath gate 1",
              "Towpath gate 2", "Towpath Gatekeeper", "Marisol (quay)", "Cowl with shears", "Pella (held)",
              "Bereaved (night) 1", "Bereaved (night) 2", "Meridian Guard (night)", "Kestrel (night)",
              "Pella's Father (night)", "Pella (punt)", "Townsfolk (night) 1", "Townsfolk (night) 2",
              "Guild Striker (morning)", "Pella's Father (morning)", "Pella (morning)", "Mrs Reyes (step)",
              "Lock-keeper (morning)"],
      161 => ["Professor Larch", "Larch's Tide Tables", "Center (the night)", "Gale Post desk"],
      164 => ["Reyes kitchen (night)", "Marisol (kitchen)", "Cellar door"],
      167 => ["The Strike Vote", "Wenlow (tide-flat)", "Happiny (tide-flat)", "Stranded Wailmer Calf"],
      # Chapter 4 (story/53_REBOOT_SCRIPT_CH4.md, mapgen/layouts/story_reboot_ch4.py). The old Chapters 5-6 (CH5_STEP,
      # V125) on the Lock Road and in Lumen: Teo on the channel, the arrival narrations, Juno's letter and the Four
      # Ways, the NULL scanner at the West Gate, Rook's stream in the Lowlight, the Tenth Year Gala, the Shatter and
      # Larch at 3 a.m. The Circuit Gym's door, the Gala lift, Rook's gym event and the Brass Road exits come back as RB
      # events on the reboot's steps.
      580 => ["Teo on the Channel 1", "Teo on the Channel 2", "Teo on the Channel 3"],
      590 => (1..10).map { |i| "Brassfall Arrival #{i}" },
      591 => ["Gale Post Clerk"],
      594 => ["Juno (Four Ways)"],
      595 => ["First View of the Crownwall 1", "First View of the Crownwall 2", "First View of the Crownwall 3"],
      582 => ["Scanner", "Meridian Security"],
      180 => ["Arrival", "Gym sign", "Gym attendant"] + (32..37).map { |y| "To the Meridian Mainline #{y}" },
      181 => ["Rook", "Director", "Boom operator"],
      182 => ["Gale Post desk"],
      185 => ["Gala door"],
      186 => ["Replica", "Larch (gala)", "Voss", "Valen", "Lucent Scholar", "Calla", "Rook (gala)", "Juno (gala)", "Hollis",
              "Quent", "Thistle (raid)", "Cowl 1", "Councillor Sallow", "Cowl 2", "Service lift", "The Tenth Year Gala"],
      193 => ["Rook"],
      952 => ["Larch (3 a.m.)", "Cradle", "Mourner", "The Shatter"]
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

    # A wild pair that can't be caught (Ch2 #9, the salt-pans: Velmoran Drifloon + Grimer). Two Pokemon, so no bars
    # before Act I ends; a double when the party can field two. pair: [[species, level, form], ...]. True on a win.
    def self.wild_pair(pair, field = nil)
      mons = pair.map do |sp, lv, form|
        pk = Pokemon.new(sp, lv)
        if form && form != 0
          pk.form = form
          pk.reset_moves
        end
        pk.calc_stats
        pk
      end
      setBattleRule("double") if $player && $player.able_pokemon_count >= 2
      setBattleRule("canLose")
      setBattleRule("disablePokeBalls")
      setBattleRule("field", field) if field
      WildBattle.start(*mons, can_override: false)
      return [1, 4].include?($game_variables[1])
    end

    # The same with a partner beside you (Ch3, the dawn ridge: Mila). partner: [trainer type, name, version].
    def self.partner_wild_pair(partner, pair, field = nil)
      pbRegisterPartner(*partner)
      return wild_pair(pair, field)
    ensure
      pbDeregisterPartner rescue nil
    end

    # Ch2's black-screen card for Tessa's section (the script: "MEANWHILE - GOSSAMER WOOD" / "TESSA"). Defined late:
    # the Cutscenes plugin may load after Core. Without it the lines show as messages (pfm_card).
    def self.define_cards
      return if @cards || !defined?(Prismfall::Cutscene) || !Prismfall::Cutscene.respond_to?(:define)
      @cards = true
      Prismfall::Cutscene.define(:PF_RB_TESSA_CARD) do
        background :color, color: [0, 0, 0]
        text "MEANWHILE \u2014 GOSSAMER WOOD"
        title "TESSA"
      end
      Prismfall::Cutscene.define(:PF_RB_ACT1_END) do        # Ch4 4.8: the end of the reboot's Act I
        background :color, color: [0, 0, 0]
        title "END OF ACT I"
        text "Before the Ice Breaks"
      end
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
# Gym 2 (Tamsin) moves Chapter 2 on: RB_CH2_STEP 4 -> 5 (Tessa's section played, the badge won).
# Gym 3 (Marisol) ends Chapter 3: RB_CH3_STEP 3 -> 4 and V102 STORY_CHAPTER 4 (the script's 3.7).
# Gym 4 (Rook): RB_CH4_STEP 1 -> 2; the Concourse goes dark for the blackout (story_reboot_ch4.py).
EventHandlers.add(:prismfall_badge_awarded, :prismfall_story_reboot,
  proc { |n|
    next if !Prismfall::Reboot.act1? || !$game_variables
    $game_variables[150] = 9 if n == 1 && $game_variables[150] >= 8
    $game_variables[151] = 5 if n == 2 && $game_variables[151] >= 4      # Gym 2 (Tamsin): Ch2 step 4 -> 5
    $game_variables[153] = 2 if n == 4 && $game_variables[153] >= 1      # Gym 4 (Rook): Ch4 step 1 -> 2, the blackout
    if n == 3 && $game_variables[152] >= 3                               # Gym 3 (Marisol): Ch3 step 3 -> 4, Chapter 4
      $game_variables[152] = 4
      $game_variables[102] = 4 if $game_variables[102] < 4                # (its card waits until the player is free)
    end
  }
)

EventHandlers.add(:on_game_map_setup, :prismfall_story_reboot,
  proc { |map_id, map, _tileset|
    Prismfall::Reboot.prune(map_id, map)
    Prismfall::Reboot.define_cards
  }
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
