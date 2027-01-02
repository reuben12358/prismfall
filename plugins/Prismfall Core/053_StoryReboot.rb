#===============================================================================
# Prismfall Core - 053 The story reboot's Act I, side by side with the old one (Claude, 2026-12-16)
#-------------------------------------------------------------------------------
# Rev 2.1's Act I (story/50-53_REBOOT_SCRIPT_CH1-4.md, design/REBOOT_ACT1_BUILD.md) is built on the same maps as the
# old Act I. Old Act II still expects the old Act I's state, so the two live side by side until the cut-over:
#   * S195 REBOOT_ACT1 off (only saves begun before 2026-12-22): the old Act I plays. Events whose name starts "RB " (the reboot's,
#     mapgen/layouts/story_reboot_ch*.py) are taken off each map as it is set up.
#   * S195 on: the reboot's Act I plays. The old events in RETIRED are taken off instead.
# Nothing is deleted from a map file: an event is left out of the Game_Map when the map is set up
# (:on_game_map_setup, before its events exist), so switching S195 and walking onto the map changes which story runs.
# New Game turns S195 on (NEW_GAME below, the cut-over of 2026-12-22). Debug > Prismfall > "Story reboot" switches it by
# hand. RETIRED's events are still in the map files, for the saves that need them.
#===============================================================================
module Prismfall
  module Reboot
    SWITCH = 195          # S195 REBOOT_ACT1 (design/FLAGS.md)
    # The cut-over: every new game plays the new story (Reuben, 2026-12-22: "new game needs to be on new story!").
    # Saves already begun keep theirs.
    NEW_GAME = true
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
      541 => ["Wreckers' cache", "The Saltings",
              "Salt Raker"],                     # "You're the ones from the Pageant?" / the Mourner (2026-12-18)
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
      952 => ["Larch (3 a.m.)", "Cradle", "Mourner", "The Shatter"],
      488 => ["Gallery Curator"],       # the old Festival's eighteen Plates (story_zzz_who_you_become.py stands a new one there)
      # Act II — Chapter 5 (story/54_REBOOT_SCRIPT_CH5.md, mapgen/layouts/story_reboot_ch5.py)
      624 => ["Into the Ossuary", "Sahar (companion)", "Unown in the wall 1", "Unown in the wall 2",
              "Unown in the wall 3", "Unown in the wall 4"],
      # Act II — Chapter 6 (story/55_REBOOT_SCRIPT_CH6.md, mapgen/layouts/story_reboot_ch6.py)
      220 => ["Arrival (Mirefen)", "Offer 2 (walkway)", "Sweet Vendor (walkway)", "Wenlow (walkway)",
              "Muk (barge)", "Gym door slate", "Ward Night (roof)", "Ward Night (after)", "Corvin (roof)",
              "Wenlow (roof)", "Juno (roof)", "Chapter 7 close", "Mirefen Woman (morning)", "Ferryman (morning)",
              "Wenlow (lift)", "The Fen (dusk)", "Corvin (steps)", "Medicine-runner (dusk)",
              "Four-Friend Noodle Supper", "Chansey (noodle supper)", "Juno (noodle supper)",
              "Rook (noodle supper)", "Rotom (noodle supper)"],
      # Act II — Chapter 7 (story/56_REBOOT_SCRIPT_CH7.md, mapgen/layouts/story_reboot_ch7.py)
      240 => ["Five Bells (square)", "The Herald", "Brann (square)", "Larch (square)", "Sigrun (square)",
              "Sigrun (balcony)", "Herald", "Standard-bearer", "Column guard 1", "Column guard 2",
              "Oath-Guard (escort)",
              "To The Foundry (Gym 7)"],
      660 => ["Eight Years Late", "Larch (mile-fort)", "Legion Recruiter", "Forge Apprentice",
              "Recruit (queue) 1", "Recruit (queue) 2"],
      # Act II — Chapter 8 (story/57_REBOOT_SCRIPT_CH8.md, mapgen/layouts/story_reboot_ch8.py)
      260 => ["Ironreach Arrival", "Pit arch guard 32", "Pit arch guard 33", "Pit arch guard 34", "Pit arch guard 35",
              "Ironreach Gym Door",
              # 2026-12-18, the blind read: a second Kaito (the old one, with his Conclave lines) stood in town while the
              # reboot's faced Hollis at the Pit Arch, and three townsfolk and a notice announced a Conclave and an
              # Ironreach Open that the reboot's Chapter 8 does not have
              "Warden Kaito (Conclave)", "Conclave Envoy", "Nadir Boy", "Pit Announcer", "Conclave Mandate Notice"],
      270 => ["Odessa (HM02 Fly)"],
      635 => ["Mid-Bridge Climax Spot (Reid's Bridge)", "Tessa's Treeline Perch", "Ironway Quarry Signal Box"],
      # Act III — Chapter 9 (story/58_REBOOT_SCRIPT_CH9.md, mapgen/layouts/story_reboot_ch9.py)
      680 => ["Calla (lift)", "Hollow Runner (lift)", "Refugee Woman", "Refugee family", "Calla at the lift"],
      280 => ["Royal Herald (scene)", "Royal Herald"],
      # Act III — Chapter 10 (story/59_REBOOT_SCRIPT_CH10.md, mapgen/layouts/story_reboot_ch10.py)
      300 => ["Warden Anja Sorrel", "Juno Hale", "When the Lake Breathes", "Drill child 1", "Drill child 2",
              "Drill child 3", "Drill child 4", "Drill child 5", "Drill child 6", "Tower Two Console",
              "Companion (night)", "Tage (console)", "Securing the Lattice", "Directorate Officer (stair)",
              "Directorate Officer (cart)", "Lattice handcart", "Tower Four Platform", "Anja (ladder)",
              "Platform child 1", "Platform child 2", "Juno (column)", "Screen crowd 1", "Screen crowd 2",
              "Screen crowd 3", "Host 1", "Host 2", "Host 3", "Host 4", "Column family 1", "Column family 2",
              "Column family 3",
              "Rimeholt Lake Hall Door (310)"],
      # Act III — Chapter 11 (story/60_REBOOT_SCRIPT_CH11.md, mapgen/layouts/story_reboot_ch11.py)
      730 => ["Larch Speaks Tonight"],
      733 => ["Dr. Solis Boarding Spot"],
      320 => ["Arrival (Skyreach)", "Officer (bridge) 1", "Officer (bridge) 2", "Curfew night", "Gym door slate"],
      324 => ["Curfew night"],
      745 => ["The Descent", "Larch (stair)", "Odessa (stair)"],
      746 => ["The Broadcast"],
      # Act III — Chapter 12 (story/61_REBOOT_SCRIPT_CH12.md, mapgen/layouts/story_reboot_ch12.py)
      340 => ["Ilsa (steps)", "Lucent Gym Door (350)", "Warden Kaito (Marrowgate Reveal)",
              # the road south to Act IV: the old strips bump you back without a word until STORY_CHAPTER 14
              "South Coachway to the Grave Road (Ch14) 1", "South Coachway to the Grave Road (Ch14) 2",
              "South Coachway to the Grave Road (Ch14) 3"],
      # the Great Reading Hall still held the old Chapter 13's whole tableau (a second Ilsa who starts that chapter's
      # scene when spoken to, Juno, Kaito, Vesper, Sigrun)
      344 => ["Provost Ilsa Marr", "Warden Juno", "Juno Ralts Veil", "Warden Kaito", "Vesper (Ch13)", "Vesper Espeon",
              "Veil (cloister)", "Mindscape (after)", "Sigrun (Hallway Clash)", "Flygon (hallway)", "Ilsa (hallway)"],
      # Gyms 5-12 (Claude, 2026-12-17; mapgen/layouts/story_reboot_gyms.py). The old Wardens are tied to the old story:
      # Sahar, Kaito and Ilsa fight only once an old step variable has moved, and the others end by setting one, which
      # wakes their town's old chapter. Each has an "RB ..." Warden on the same tile. Gym 9's old doors never open.
      213 => ["Warden Sahar"],
      233 => ["Warden Corvin Mott"],
      253 => ["Warden Brann"],
      274 => ["Warden Kaito Ren"],
      293 => ["Warden Juno Hale"],
      313 => ["Warden Anja Sorrel"],
      333 => ["Warden Odessa Gale"],
      354 => ["Warden Ilsa Marr"],
      283 => ["Gym 9 doors (shut)"],
      # Doors on the reboot's road that open on an old step variable (mapgen/layouts/story_reboot_roads.py has the
      # "RB ..." door for each): the Mural Gallery, the Ossuary, the Gutterfall lift, Rimeholt's Lake Hall.
      206 => ["West to Mural Gallery", "West to Mural Gallery "],
      200 => ["The Dig (Duneholt Gym)"],
      620 => ["Lecture, Archaeological", "Juno's Letter", "Kestrel (brow)", "Gale Post courier",
              "To Ossuary of Dunes (624)"],
      633 => (1..10).map { |i| "Gutterfall Lift Down to Mirefen #{i}" },
      # Old scenes that start by themselves from V102 STORY_CHAPTER alone, so they would play in the reboot's chapter
      # of the same number (tools/audit/reboot_leftovers.py lists them): the old Act II opener, Larch on Leechman's
      # Walk, the Cage, Juno's road to Rimeholt, the mail-ship, the Kingsgate send-off.
      608 => ["Act II Opener"],
      640 => ["Larch waits (640)"],
      672 => ["The Cage"],
      # the old Chapter 11 has Juno walk north with you: she stood on every map of that road, the reboot's standoff
      # at the Whalebone Arch included, after staying behind in Verdance as its Warden
      700 => ["Juno's first speech", "Juno (Thane Speech Rehearsal 1)"],
      701 => ["The first snow", "Juno (First Snow)"],
      703 => ["Juno (Heartwood)"],
      710 => ["Juno (Thane Speech Rehearsal 2)"],
      712 => ["Juno (Whalebone Arch)"],
      223 => ["Juno Hale"],                      # the old Chapter 7's Juno, sorting Corvin's files for good
      325 => ["Professor Larch"],                # the old Chapter 12's Larch, in hiding at the Gale Post
      705 => ["Those Aren't Caravans"],
      732 => ["The mail-ship"],
      281 => ["Walking Papers"],
      284 => ["Kingsgate (leaving) 18", "Kingsgate (leaving) 19", "Kingsgate (leaving) 20", "Kingsgate (leaving) 21"],
      # Gyms 13-18 (Gemini, 2026-12-17; mapgen/layouts/story_reboot_gyms45.py): the old Wardens fight on or set old
      # steps, and two gym doors test old values (design/REBOOT_ACTS45_PREFLIGHT.md). An "RB ..." one stands on each tile.
      360 => ["Cragholm Gym Door"],
      373 => ["Warden Bastian Ore"],
      394 => ["Warden Ysolde Ashgrave"],
      413 => ["Warden Magnus"],
      454 => ["Warden Celestine Aubade"],
      474 => ["Warden Sigrun Ashfall"],
      805 => ["Barrow-Door Into the Sky 18", "Barrow-Door Into the Sky 19", "Barrow-Door Into the Sky 20"],  # old CH15_STEP 9
      # old scenes on the reboot's road: Lower Crownhaven's arrival (no condition) sets STORY_CHAPTER 20 mid-Festival,
      # which would start the Ch20 finale; Rook's Midstair goodbye fires at STORY_CHAPTER 17 on any save
      480 => ["Crownhaven Gate Arrival"],
      830 => ["Rook Calder (Midstair Goodbye)"],
      # the old Chapter 15 convoy war-front on STORY_CHAPTER 15 alone (it fires at 15 and every chapter after): the
      # reboot's war front is Chapter 18 (story_reboot_ch18.py, 920)
      925 => ["The Convoy marker (Ch15)", "The Steamline patrol"],
      926 => ["The line across the dunes (Ch15)"],
      # Act IV — Chapter 13 (story/62_REBOOT_SCRIPT_CH13.md, mapgen/layouts/story_reboot_ch13.py)
      363 => ["Ch14 Raid Aftermath Controller", "Thistle (Lift-Shaft Raid)", "Raid Directorate Officer 1",
              "Raid Directorate Officer 2", "Pip (Deep Seams)", "The Long Table", "Day-Two Refuge Cot",
              "Thistle (Hollow Alcove)", "Bastian Ore (Lamp-Room)", "The long way (Ch14)", "The Raid (Ch14)",
              "Refuge looks (Ch14)", "Pip (raid)", "Zainab (refuge)", "Rimeholt refugee 1", "Rimeholt refugee 2",
              "Anja (refuge)", "Bastian (long table)", "Pip (long table)", "Larch (long table)", "Miner (long table)",
              "Refugee (long table)", "Juno (long table)", "Rowan (long table)", "Thistle (long table)",
              "Pip (lamp-room)", "Pip (aftermath)", "Thistle (aftermath)", "Bastian (aftermath)",
              "Bastian (stew pot)", "Pip (doorway)", "Bastian (doorway)"],
      785 => ["The Darkglass Gallery (Ch14) 1", "The Darkglass Gallery (Ch14) 2", "The Darkglass Gallery (Ch14) 3",
              "The Darkglass Gallery (Ch14) 4", "The Darkglass Gallery (Ch14) 5",
              "Directorate Trooper (Darkglass)", "Director Helene Marchetti (Ch14 Raid)"],
      930 => ["Zainab (carters' fire)", "The convoy passes (Ch15)", "Ch19: Dry Tide War Council"],
      # Act IV — Chapter 14 (story/63_REBOOT_SCRIPT_CH14.md, mapgen/layouts/story_reboot_ch14.py)
      380 => ["Dask (gate)", "Ysolde (lantern)", "Kestrel (moor)", "Ysolde (moor)", "Mismagius (ball)",
              "Hollow Cathedral Gym 14 Door (390)"],
      384 => ["Ysolde at Lantern Hospice"],
      806 => ["Juno (the pane)", "Giratina Reverse Depths Boss"],
      # Act IV — Chapter 15 (story/64_REBOOT_SCRIPT_CH15.md, mapgen/layouts/story_reboot_ch15.py)
      400 => ["Unity Rally Giant Screen", "Unity Rally Trigger 43", "Unity Rally Trigger 44", "Unity Rally Trigger 45",
              "Councillor Sallow", "Rally crowd 1", "Rally crowd 2", "Rally crowd 3", "Rally crowd 4",
              "Rally crowd 5", "Rally crowd 6", "Rally crowd 7", "Unity Rally", "Citadel gateman",
              "Citadel gate (shut)", "Rally worker", "Sallow's dock",
              "Ruin Act IV: Zenith-Nadir Crossfire (Gauntlet 3)"],
      403 => ["Two rules"],
      405 => ["The blueprint", "The ruined vault", "Magnus (vault)", "Engine Core door", "Rook (vault)"],
      # Act IV — Chapter 16 (story/65_REBOOT_SCRIPT_CH16.md, mapgen/layouts/story_reboot_ch16.py)
      420 => ["The first barricade", "Gatehouse (first barricade)", "Citadel door (the Warden is out)",
              "Directorate pair 1", "Directorate pair 2"],
      433 => ["Nyx (the Ledger door)", "Warden Nyx"],
      # Act V — Chapter 17 (story/66_REBOOT_SCRIPT_CH17.md, mapgen/layouts/story_reboot_ch17.py)
      440 => ["Gloaming Arrival Autorun", "Envoy Chapel Step Trigger 43", "Envoy Chapel Step Trigger 44",
              "Envoy Chapel Step Trigger 45", "Shiv", "Juno at Bakery Booth", "Kestrel at Bakery Booth",
              "Queen Maelis", "Thornguard Escort W", "Thornguard Escort E", "Celestine at South Gate",
              "Ch18 Close Trigger 39", "Ch18 Close Trigger 40", "Ch18 Close Trigger 41", "Ch18 Close Trigger 42"],
      # 841, the old Chapter 18 checkpoint on the only road into Gloaming (Claude, 2026-12-19, from the Acts IV-V
      # walk): Captain Rowe's fight ends by setting STORY_CHAPTER to 18 and the old CH18_STEP, which on a reboot save
      # skips Chapter 17's number (the objective and Chapter 18's pages go live before Gym 17), and Celestine greets
      # the player as an old friend one map before the reboot introduces her. The road is open on a reboot save.
      841 => ["Thornguard Captain Rowe (Ch18 Checkpoint)", "Celestine at the Verge", "Thornguard Sentry W1",
              "Thornguard Sentry E1", "Thornguard Woven-Thorn Barrier 32", "Thornguard Woven-Thorn Barrier 33",
              "Thornguard Woven-Thorn Barrier 34", "Thornguard Woven-Thorn Barrier 35",
              "Thornguard Woven-Thorn Barrier 36", "Thornguard Woven-Thorn Barrier 37"],
      # Act V — Chapter 18 (story/67_REBOOT_SCRIPT_CH18.md, mapgen/layouts/story_reboot_ch18.py)
      460 => ["Last Gate Trigger 39", "Last Gate Trigger 40", "Last Gate Trigger 41", "Last Gate Trigger 42",
              "Last Gate Trigger 43", "Last Gate Trigger 44", "Ch19: Front Courier (Night Flight to Dry Tide)",
              # the old Last Gate scene and the old Sigrun on the parapet: either one set STORY_CHAPTER to 19 on a
              # talk, in the middle of the reboot's Chapter 18 (Claude, 2026-12-19)
              "Gate-Guard Captain W", "Sigrun on the Wall (Weighed & Hangout)", "Sigrun Salamence (Dreamwing)"],
      865 => ["Reshiram of the White Flame", "Warden Sigrun (White-Flame Altar)", "White-Flame Draco Brazier"],
      920 => ["The trench-head (Ch15)", "The Isenmar lines (Anja)", "Odessa (Rimed Sands)", "Teo (trench-head)",
              "Sled-runner (trench) 1", "Sled-runner (trench) 2", "Frigibax (Sledge)", "Anja (Isenmar lines)",
              "Trench sledge 1", "Trench sledge 2", "Trench sledge 3"],
      # Act V — Chapters 19-20 & Ruin Finale (story/68-70)
      893 => ["Ch19: Crownhaven Approach Herald"],
      491 => ["Valen", "Voss", "Quent", "Aurelius", "Queen Maelis", "Thane Eirik", "Elector Kassan", "Envoy Okoro",
              "Pip", "Ruin Ch21: Throne of Zero Light (Gauntlet 7 & Endings)",
              # the old Festival's altar, on the reboot's own Festival floor: pressed on a reboot save it offered the
              # OLD Opening Ceremony and ran the old bracket (Claude, 2026-12-19)
              "Altar of the Blessing"],
      # the old colours ceremony in the Basilica Close: it started the old Festival and set STORY_CHAPTER to 20, which
      # opens the reboot's finale before its Festival is fought (Claude, 2026-12-19)
      483 => ["Hierophant Ellery"],
      # the old Chapter 14 scene at Vigil's north portal, on the reboot's Chapter 13 road to Cragholm: it stopped the
      # player for the embalmer's lines about the old story (Claude, 2026-12-19). The embalmer still stands there.
      770 => ["The Grave Glass (Ch14) 1", "The Grave Glass (Ch14) 2", "The Grave Glass (Ch14) 3",
              "The Grave Glass (Ch14) 4"]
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
      :ch14_gate_order    => { :values => [:warn_gravenmoor, :broadcast_mila, :seal_quiet], :once => true, :description => "Ch14: Crownhaven's standing order to blast the Gates - warn the square, wire it to Mila, or seal it" },
      :ch15_roman_deal    => { :values => [:clean, :backs_orin], :once => true, :description => "Ch15: Roman's clean deal (computed)" },
      :ch18_front         => { :values => [:hold_line, :push_through], :once => true, :description => "Ch18: the Bone-Carters' front" },
      :ch20_seat          => { :values => [:refuse, :accept], :once => true, :description => "Ch20: Orin's seat" },
      # asked again after a loss, so not :once (story_reboot_ch20.py; Core 099's door_open?)
      :ch20_door          => { :values => [:together, :alone], :description => "Ch20: the Eighteenth Door - your partner at your side, or up in the stands getting everybody out" }
    }

    # Reboot Earned Game Overs (PROPOSAL Rev 2.1 s12.2, s12.4, s12.5 + Acts I-III choice game overs)
    GAME_OVERS = {
      # Act I choice game overs
      :GO_RB_SHRINE_SURRENDER => {
        :title   => "The Quiet Ledger",
        :epitaph => "Tessa handed over her badge clip in the dark. The Directorate's cages sang until sunrise, and by the time the Lumen Exhibition opened, nobody remembered who had gone into Gossamer Wood."
      },
      :GO_RB_VAULT_ALONE => {
        :title   => "Unshielded Voltage",
        :epitaph => "You dove down the service shaft alone before Rook could ground the breakers. The Zap Plate's arc sealed the steel door behind you, and Lumen woke to a blackout nobody survived to explain."
      },
      # Act II choice game overs
      :GO_RB_ASHMARCH_SIGN => {
        :title   => "The Fixer's Offer",
        :epitaph => "Reid took Ilana's coat on the Ashmarch before the ash had even cooled. By the time you reached Ironreach, the Directorate already had a smiling young fixer reading your playbook line by line."
      },
      :GO_RB_BRIDGE_LEAP => {
        :title   => "Broken Span",
        :epitaph => "You vaulted the rain-slick iron truss to snatch the cipher out of Ilana's hand. The rusted cable parted mid-stride, and the gorge took the only witness who knew what passed on Reid's Bridge."
      },
      # Act III choice game overs
      :GO_RB_ICE_FALL => {
        :title   => "Under the Shelf",
        :epitaph => "You cut Dr. Solis's drill cables from the lip of the ice shelf. The glacier calved in a single thunderclap, and Lake Rime closed over the last challenger who tried to outrun a sea god."
      },
      :GO_RB_ORIN_COMPACT => {
        :title   => "The Early Compact",
        :epitaph => "You lowered your Poké Balls on the mirrored floor of the Palace of Glass. Orin thanked you politely, locked Zygarde's cells in brass, and sealed the Mandate before Act IV ever dawned."
      },
      # Acts IV-V choice game overs
      :GO_RB_CRUCIBLE_EARLY => {
        :title   => "Premature Crucible Ignition",
        :epitaph => "Too many Type Plates reached Crownhaven before you crossed into Gloaming. The Bound Jewel fired early, sealing Velmora under motionless light."
      },
      :GO_RB_WARFRONT => {
        :title   => "Warfront Collapse",
        :epitaph => "Without Astrid's White Banner ceasefire, pushing blindly through both armies broke the evacuation line on the Glass Dunes."
      },
      :GO_RB_GILDED_SEAT => {
        :title   => "The Gilded Seat",
        :epitaph => "You accepted Director Orin's hand. The winters stopped, the tides froze smooth, and no child ever stepped off a ferry to find their own road again."
      }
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

    # Octave #6 (Gravenmoor Plaza): awards Gift Eevee (Lv 75, 5x31 IVs) and pays out every banked stone at once!
    def self.octave_payoff!
      flags = PrismfallMaps.flags
      return false if flags[:octave_eevee_awarded]
      flags[:octave_eevee_awarded] = true
      eevee = Pokemon.new(:EEVEE, 75)
      [:HP, :ATTACK, :DEFENSE, :SPECIAL_ATTACK, :SPEED].each { |s| eevee.iv[s] = 31 }
      eevee.calc_stats
      pbAddPokemon(eevee) if defined?(pbAddPokemon)
      bank = octave_banked
      bank.values.uniq.each do |it|
        next if !it.is_a?(Symbol) || !GameData::Item.exists?(it)
        pbReceiveItem(it) if defined?(pbReceiveItem)
      end
      return true
    rescue StandardError
      return false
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
      Prismfall::RivalMemory.remember_beside(partner) if defined?(Prismfall::RivalMemory)   # Mila's past (Bosses 123)
      pbRegisterPartner(*partner)
      return wild_pair(pair, field)
    ensure
      pbDeregisterPartner rescue nil
    end

    # A tag battle with a rival beside you (Ch17 Ilana's ambush, Ch20 Solis + Ilana). partner: [type, name, version];
    # foes: TrainerBattle.start's own arguments (one or two trainers). True on a win.
    def self.partner_battle(partner, *foes)
      Prismfall::RivalMemory.remember_beside(partner) if defined?(Prismfall::RivalMemory)
      pbRegisterPartner(*partner)
      return TrainerBattle.start(*foes)
    ensure
      pbDeregisterPartner rescue nil
    end

    # Ch20 20.1: the highest-bond loyal rival who vaults onto the dais (story/69). Reid when you covered for him or let
    # him cross in Ch8; else Roman when his Ch15 deal was clean; else Tessa when she stayed loyal; else Mila. Lv 98 rosters.
    def self.finale_partner
      t = Prismfall::Tallies
      return [:RIVAL_REID, "Reid", 98] if t.chose?(:ch8_reids_bridge, :cover) || t.chose?(:ch8_reids_bridge, :let_cross)
      return [:RIVAL_ROMAN, "Roman", 98] if t.chose?(:ch15_roman_deal, :clean)
      return [:RIVAL_TESSA, "Tessa", 98] if !t.tessa_splits?
      return [:RIVAL_MILA, "Mila", 98]
    end

    # Ch2/Ch7/Ch11/Ch15/Ch18 POV cards and Act I-V / Ending cards. Defined late: the Cutscenes plugin may load after Core.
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
      Prismfall::Cutscene.define(:PF_RB_REID_CARD) do       # Ch7 7.2: Reid's Ashmarch POV
        background :color, color: [0, 0, 0]
        text "SIDE STORY \u2014 THE ASHMARCH"
        title "REID"
      end
      Prismfall::Cutscene.define(:PF_RB_ACT2_END) do        # Ch8 8.3: the end of the reboot's Act II
        background :color, color: [0, 0, 0]
        title "END OF ACT II"
        text "Fault Lines"
      end
      Prismfall::Cutscene.define(:PF_RB_MILA_CARD) do       # Ch11 11.3: Mila's Stormwatch Spire POV
        background :color, color: [0, 0, 0]
        text "SIDE STORY \u2014 STORMWATCH SPIRE"
        title "MILA"
      end
      Prismfall::Cutscene.define(:PF_RB_ACT3_END) do        # Ch12 12.2: the end of Act III (Canon)
        background :color, color: [0, 0, 0]
        title "END OF ACT III"
        text "The Mandate & The Thaw"
      end
      Prismfall::Cutscene.define(:PF_RB_ACT3_RUIN) do       # Ch12 12.2: the end of Act III (Ruin Route PONR)
        background :color, color: [0, 0, 0]
        title "END OF ACT III \u2014 RUIN"
        text "The Hollow Jewel"
      end
      Prismfall::Cutscene.define(:PF_RB_ROMAN_CARD) do      # Ch15 15.2: Roman's Strade Works Foundry POV
        background :color, color: [0, 0, 0]
        text "SIDE STORY \u2014 STRADE WORKS FOUNDRY"
        title "ROMAN"
      end
      Prismfall::Cutscene.define(:PF_RB_ACT4_END) do        # Ch16 16.3: the end of Act IV
        background :color, color: [0, 0, 0]
        title "END OF ACT IV"
        text "The Mirror Underground & The Crucible"
      end
      Prismfall::Cutscene.define(:PF_RB_TESSA_FRONT_CARD) do # Ch18 18.2: Tessa's Glass Dunes Evacuation POV
        background :color, color: [0, 0, 0]
        text "SIDE STORY \u2014 THE GLASS DUNES FRONT"
        title "TESSA"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_OPEN_SKY) do
        background :color, color: [0, 0, 0]
        title "THE OPEN SKY"
        text "Unbound Plates \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_QUIET_VIGIL) do
        background :color, color: [0, 0, 0]
        title "THE QUIET VIGIL"
        text "Standing Watch \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_SEVEN_HEARTHS) do
        background :color, color: [0, 0, 0]
        title "THE SEVEN HEARTHS"
        text "Shared Winter \u2014 Postgame Cap 100 Unlocked"
      end
      Prismfall::Cutscene.define(:PF_RB_ENDING_RUIN) do
        background :color, color: [0, 0, 0]
        title "RUIN ENDING \u2014 THE HOLLOW JEWEL"
        text "Empty Plinth \u2014 No Road Back"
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

    # The old story's chapter steps, CH4_STEP to CH21_STEP (V128 isn't one: it counts Sweetrot). On a new save they stay
    # at 0. A few events both stories use still set them (Marisol, when her badge is won), and that was enough to put
    # half of Ebbmouth back into the old Chapter 4 (Claude, 2026-12-24).
    OLD_STEPS = ((124..142).to_a - [128]).freeze

    def self.old_step?(id); return act1? && OLD_STEPS.include?(id); end

    # A save made before that has them set already.
    def self.clear_old_steps
      return if !act1? || !$game_variables
      OLD_STEPS.each { |v| $game_variables.pf_set_step(v, 0) if $game_variables[v] != 0 }
    end

    # What the world looks like, where both stories do the same thing to it: Kyogre breaks Lake Rime's shelf (Chapter 10)
    # and Rimeholt's lower town goes under; Groudon wakes (Chapter 13) and Duneholt's well runs dry; Ashkaar and Isenmar
    # march (after Chapter 10) and stop on the Glass Dunes (Chapter 18). The maps have been built for all of it since the
    # old story, and on a new save nobody ever told them (Claude, 2026-12-24).
    def self.sync_world
      return if !act1? || !$game_variables
      v = $game_variables
      ch = v[102].to_i
      up = lambda { |id, n| v[id] = n if v[id].to_i < n }
      up.call(107, 1) if v[159].to_i >= 3 || ch >= 11                       # RIMEHOLT_STATE: the Thaw
      up.call(109, 1) if v[162].to_i >= 3 || ch >= 14                       # DUNEHOLT_WELL: dry
      up.call(122, 2) if ch >= 11                                           # WAR_STATE: declared,
      up.call(122, 3) if ch >= 16                                           # Skaldfast besieged,
      up.call(122, 4) if v[167].to_i >= 3 || ch >= 19                       # the Glass Dunes fought,
      return if !$game_switches || !$game_switches[160]
      up.call(122, 6)                                                       # and settled
      up.call(109, 2)                                                       # and the well filling again
      # The Spire, and the way down to the Distortion Core. The old endings opened these; the new ones never did, and the
      # Registry's second and third tiers (Trials 013: eleven quests, Arceus last) wait for the Core.
      [266, 268].each { |s| $game_switches[s] = true }
    end

    # The Mandate is repealed when the credits have rolled (487's Chamberlain says so): its scanners come down.
    MANDATE_OVER = /\AMandate scanner arch/

    # Which events of map `map_id` stay out of the Game_Map, by name.
    def self.left_out?(map_id, name)
      name = name.to_s
      return true if act1? && $game_switches[160] && name =~ MANDATE_OVER
      return (RETIRED[map_id] || []).include?(name) if act1?
      return name.start_with?(PREFIX)
    end

    # Gyms 5-18: [the chapter's step variable, the step the gym waits at, the step after, the chapter after, a flag].
    GYM_STEPS = {
      5  => [154, 2, 3],                           # Sahar: the Ossuary opens
      6  => [155, 3, 4, 7],                        # Corvin: Chapter 7
      7  => [156, 1, nil, nil, :rb_ch7_gym_won],   # Brann: Reid's side story starts outside the gym
      8  => [157, 1, 2],                           # Kaito: the Ore-Bridge
      9  => [158, 2, 3, 10],                       # Juno: Chapter 10
      10 => [159, 1, 2],                           # Anja: the Ice Vault
      11 => [160, 2, 3, 12],                       # Odessa: Chapter 12
      12 => [161, 0, 1],                           # Ilsa: the Palace of Glass
      # Acts IV-V (Gemini, Rev 2.1; layers story_reboot_ch13..ch18)
      13 => [162, 1, 2],                           # Bastian: Darkglass Groudon
      14 => [163, 1, 2],                           # Ysolde: the Reverse Depths
      15 => [164, 3, 4, 16],                       # Magnus: Chapter 16
      16 => [165, 2, 3],                           # Nyx: Brann's Mega Ring & the Act IV ledger (433)
      17 => [166, 1, 2, 18],                       # Celestine: Chapter 18
      18 => [167, 0, 1]                            # Sigrun: Wyrmscar Reshiram
    }

    # A badge moves its chapter on when the chapter stands at the gym's step. Run when a badge is won and again each
    # time a map is set up, so a badge won before its scene (a gym reached early) still counts once the scene is done.
    def self.sync_badges
      return if !act1? || !$game_variables || !$player || !$player.badges
      GYM_STEPS.each do |n, (var, at, to, chapter, flag)|
        next if !$player.badges[n - 1] || $game_variables[102] < n || $game_variables[var] != at
        pfm_set(flag) if flag && defined?(pfm_set) && !pfm?(flag)
        $game_variables[var] = to if to
        $game_variables[102] = chapter if chapter && $game_variables[102] < chapter
      end
    end

    # Is the player still pushing that way (2 down, 4 left, 6 right, 8 up) after a moment? For an edge that is left
    # by walking into it (the Mainline plaza's south side, story_reboot_roads.py): a step onto the edge row is not enough.
    def self.pushing?(dir = 2, secs = 0.3)
      key = { 2 => Input::DOWN, 4 => Input::LEFT, 6 => Input::RIGHT, 8 => Input::UP }[dir]
      return false if !key
      t0 = System.uptime
      while System.uptime - t0 < secs
        return false if !Input.press?(key)
        Graphics.update
        Input.update
        pbUpdateSceneMap
      end
      return true
    end

    # A named character who is only a side-quest's giver (one command: pf_trial_talk) is built standing on the mark
    # from the first frame, whatever the story is doing with them: Juno on Saltmere's breakwater before you have met
    # her, Rook and Tamsin on the Concourse while Rook is "up the Spire" and his gym is shut, Rook again on the Spire
    # roof all through Mila's fight with Vex, Sahar in the bazaar and in her arena at once, Dorian in the square with a
    # post-game quest. On a reboot save such a giver waits for the quest: it is there once one of its quests is on
    # offer (unlocked, and STORY_CHAPTER has reached the quest's own :chapter), under way or done. Townsfolk givers
    # ("NPC 12", trainer sheets) are not touched. Pruning is at map setup, so they turn up the next time you come by.
    def self.giver_waiting?(ev)
      return false if !act1? || !ev || !ev.pages || !ev.pages[0]
      page = ev.pages[0]
      sheet = page.graphic.character_name.to_s
      return false if sheet !~ /\A[A-Z][A-Z_]+\z/ || sheet.start_with?("NPC")
      list = page.list
      return false if !list || list.length != 2 || list[0].code != 355
      return false if list[0].parameters[0].to_s !~ /\Apf_trial_talk\(:(\w+)\)\s*\z/
      key = $1.to_sym
      return false if !defined?(Prismfall::Trials) || !Prismfall::Trials.const_defined?(:TALK)
      talk = Prismfall::Trials::TALK[key]
      return false if !talk || !talk[:rows]
      ch = $game_variables ? $game_variables[102].to_i : 0
      live = talk[:rows].any? do |qid, _c, _scene|
        q = Prismfall::Trials.get(qid)
        next false if !q || q[:stub]
        next true if Prismfall::Trials.active?(qid) || Prismfall::Trials.done?(qid)
        Prismfall::Trials.state(qid) == :available && (q[:chapter].nil? || ch >= q[:chapter].to_i)
      end
      return !live
    rescue StandardError
      return false
    end

    def self.prune(map_id, map)
      return 0 if !map || !map.events
      before = map.events.size
      map.events = map.events.reject { |_id, ev| left_out?(map_id, ev.name) || giver_waiting?(ev) }
      return before - map.events.size
    end
  end

  # Lightweight overlay player for @haopanyo-style 512x384 stage tableau plates (Graphics/Pictures/pf_stage_*.png).
  module StageTableau
    PIC_ID = 47

    # Shows the plate over the map and holds it for hold_sec seconds. (pbShowPicture is an Interpreter method and
    # pbWait counts seconds: the first version found neither, so no plate was ever shown.)
    def self.show(name, hold_sec = 0.0)
      return false if !$game_screen || !pbResolveBitmap("Graphics/Pictures/#{name}")
      $game_screen.pictures[PIC_ID].show(name.to_s, 0, 0, 0, 100, 100, 255, 0)
      pbWait(hold_sec.to_f) if hold_sec && hold_sec.to_f > 0
      return true
    end

    def self.hide
      $game_screen.pictures[PIC_ID].erase if $game_screen
      return true
    end
  end
end

Prismfall::Narrative::CHOICES.merge!(Prismfall::Reboot::CHOICES) if defined?(Prismfall::Narrative::CHOICES)
Prismfall::Narrative::GAME_OVERS.merge!(Prismfall::Reboot::GAME_OVERS) if defined?(Prismfall::Narrative::GAME_OVERS)

# Page conditions on the map-story flags (pfm_set / pfm_add), for events that appear once a side quest starts:
#   Condition: map_flag(:sq03_storm_logs_started)      Condition: map_count(:sq05_wooloo_count) >= 3
if defined?(Prismfall::Conditions::FUNCTIONS) && !Prismfall::Conditions::FUNCTIONS.frozen?
  Prismfall::Conditions::FUNCTIONS["map_flag"]  = [1, proc { |k| ($PokemonGlobal && PrismfallMaps.flags[k.to_sym]) ? true : false }]
  Prismfall::Conditions::FUNCTIONS["map_count"] = [1, proc { |k| ($PokemonGlobal && PrismfallMaps.flags[k.to_sym]).to_i }]
end

# Badge hooks for Story Reboot Rev 2.1 (Full Acts I-V & Ruin, Badges 1-18):
EventHandlers.add(:prismfall_badge_awarded, :prismfall_story_reboot,
  proc { |n|
    next if !Prismfall::Reboot.act1? || !$game_variables
    # Act I (Ch 1-4: V150-V153)
    $game_variables[150] = 9 if n == 1 && $game_variables[150] >= 8
    $game_variables[151] = 5 if n == 2 && $game_variables[151] >= 4      # Gym 2 (Tamsin): Ch2 step 4 -> 5
    if n == 3 && $game_variables[152] >= 3                               # Gym 3 (Marisol): Ch3 step 3 -> 4, Chapter 4
      $game_variables[152] = 4
      $game_variables[102] = 4 if $game_variables[102] < 4
    end
    $game_variables[153] = 2 if n == 4 && $game_variables[153] >= 1      # Gym 4 (Rook): Ch4 step 1 -> 2, the blackout
    Prismfall::Reboot.sync_badges                                         # Acts II-V (Gyms 5-18): GYM_STEPS
  }
)

EventHandlers.add(:on_game_map_setup, :prismfall_story_reboot,
  proc { |map_id, map, _tileset|
    Prismfall::Reboot.clear_old_steps
    Prismfall::Reboot.sync_world
    Prismfall::Reboot.prune(map_id, map)
    Prismfall::Reboot.define_cards
    Prismfall::Reboot.sync_badges
  }
)

class Game_Variables
  alias pf_set_step []= unless method_defined?(:pf_set_step)
  def []=(id, value)
    return if Prismfall::Reboot.old_step?(id)
    pf_set_step(id, value)
  end
end

# A new game's switches are fresh at this point and its first map isn't set up yet.
module SaveData
  class << self
    alias pf_reboot_new_game_values load_new_game_values unless method_defined?(:pf_reboot_new_game_values)
    def load_new_game_values
      ret = pf_reboot_new_game_values
      Prismfall::Reboot.act1 = true if Prismfall::Reboot::NEW_GAME
      return ret
    end
  end
end

MenuHandlers.add(:debug_menu, :prismfall_story_reboot, {
  "name"        => _INTL("Story reboot: Full (Acts I-V & Ruin)"),
  "parent"      => :prismfall_core_menu,
  "description" => _INTL("Play the complete Story Reboot Rev 2.1 (S195, Acts I-V & Ruin) or the old story. Takes effect on the next map."),
  "effect"      => proc {
    on = !Prismfall::Reboot.act1?
    Prismfall::Reboot.act1 = on
    pbMessage(_INTL("Story reboot Full (Acts I-V & Ruin): {1}. Walk onto another map for it to take effect.", on ? "ON" : "OFF"))
  }
})
