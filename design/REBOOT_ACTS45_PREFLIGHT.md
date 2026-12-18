# Acts IV–V of the reboot: what a reboot save will hit (pre-flight, 2026-12-18)

Acts II–III went out with every static check green and could not be played: gym doors, Wardens, road doors and a
field move all waited on the old story's step variables and switches, which a reboot save never moves. This page is
the same list for the maps the reboot has **not** been built on yet (ids 360–499 and 760 up), made before the
layers are written. It comes from `python3 -I tools/audit/reboot_preflight.py`; run it again after each chapter.

Nothing here is a bug today. A reboot save cannot get south of Lucent (the South Coachway is shut, with a line, until
Act IV's first layer opens it). Each row is something a chapter's layer has to key to its own step, or retire.

## The six gyms (6)

Every Warden fights on an old step. Each needs a reboot Warden as Gyms 5–12 got (`story_reboot_gyms.py`: add a row
to `GYMS` with the script's heading, and a row to `GYM_STEPS` in Core 053).

    373 Cragholm Gym - Warden Arena    Warden Bastian Ore                 fights on: CH14_STEP, 6, CH14_STEP, 7, pfm?(:ch14_g13_tried)
    394 Gravenmoor Gym - Warden Arena  Warden Ysolde Ashgrave             fights on: $game_variables[@@CH15_STEP]
    413 Cogsworth Gym - Warden Arena   Warden Magnus                      fights on: $game_variables[@@CH16_STEP]
    433 Underveil Gym - Warden Arena   Warden Nyx                         fights on: $game_variables[@@CH17_STEP], CH17_STEP, 4
    454 Gloaming Gym - Warden Arena    Warden Celestine Aubade            fights on: $game_variables[139], CH18_STEP, 7
    474 Wyrmrest Gym - Warden Arena    Warden Sigrun Ashfall              fights on: $game_switches[153], $game_variables[140], CH19_STEP, 12

Their doors: two test an old step in the door itself (below). Gloaming's is a plain warp. Cogsworth's, Underveil's
and Wyrmrest's are linked `door` events with no test this sweep can read, which is how Gym 8's lock was missed on
12-17: play each gym from the street in the engine before calling it open (extend `040_GymPuzzles.rb`; its
routes come from `mapgen/puzzle_check.py`).

    360 Cragholm                       Cragholm Gym Door                  p0 -> 370  tests $game_variables[135]
    380 Gravenmoor                     Hollow Cathedral Gym 14 Door (390) p0 -> 390  tests $game_variables[@@CH15_STEP]

## Ways in from the acts already built (20)

Six are open to any save, in any chapter. A reboot save in Chapter 6 can walk from Wormwood Lea onto the Pilgrim Pass
(wild Lv 85) and from Glasswake into the Ashkaar Siege Camp, before the story has a war. Decide for each whether the
reboot keeps it open.

    180 Lumen City - The Concourse     RB Spire lift                      -> [952]  tests RB_CH4_STEP", 3, pfm?(:rb_ch4_vault)
    200 Duneholt - Terrace Bazaar      West to Dry Tide                   -> [810]  OPEN (no test)
    200 Duneholt - Terrace Bazaar      Green awnings                      -> [925, 930]  tests CH15_STEP", 1, STORY_CHAPTER", 15
    200 Duneholt - Terrace Bazaar      Caravan-mother (convoy)            -> [925, 930]  tests CH15_STEP", 1, STORY_CHAPTER", 15
    200 Duneholt - Terrace Bazaar      Sled-runner (convoy)               -> [925, 930]  tests CH15_STEP", 1, STORY_CHAPTER", 15
    200 Duneholt - Terrace Bazaar      Odessa's skiff (Duneholt)          -> [780]  tests CH15_STEP", 1, CH15_STEP", 2, game_variables[@@CH15_STEP] == 1)
    204 Duneholt - Aquifer Quarter     Down the Dry Well (Ch14)           -> [783]  tests CH14_STEP", 11
    223 Corvin Mott's Infirmary        The Ward doorway                   -> [363, 409]  tests "switch": "CH16_PURGE_BEGUN", CH16_STEP", 9
    223 Corvin Mott's Infirmary        Corvin Dawn (Polaroid)             -> [400]  tests CH16_STEP", 8, CH16_STEP", 9, game_variables[@@CH16_STEP] == 8) && $g
    321 Skyreach Pokémon Center        Guest Rest Bench                   -> [983]  tests CH12_STEP", 5, CH12_STEP", 6, CH12_STEP", 8, CH12_STEP", 9
    321 Skyreach Pokémon Center        Guest Rest Bench East              -> [983]  tests CH12_STEP", 5, CH12_STEP", 6, CH12_STEP", 8, CH12_STEP", 9
    341 Lucent Pokémon Center          Scholar Rest Bench                 -> [953]  tests game_variables[@@CH13_STEP] == 7 && pfm
    341 Lucent Pokémon Center          Scholar Rest Bench East            -> [953]  tests game_variables[@@CH13_STEP] == 7 && pfm
    343 Lucent - Tribunal Ward         Glass Court Rotunda Doors          -> [953]  tests game_switches[137], game_variables[134].to_i == 7, game_variables[@@CH13_STEP] == 7 
    608 The Lowlight (Shattered)       Service door                       -> [952]  tests CH5_STEP", 11, CH5_STEP", 12
    634 Wormwood Lea                   South-West to Pilgrim Pass         -> [880]  OPEN (no test)
    670 Glasswake                      West to Ashkaar Siege Camp         -> [924]  OPEN (no test)
    673 The Wyrmtongue                 North to Cinder Cape Warfort       -> [927]  OPEN (no test)
    680 The Rootdeep                   North Trail to Mothwell            -> [850]  OPEN (no test)
    721 The Mast Glacier               East War-Road to Skaldfast Outer W -> [921]  OPEN (no test)

## Old scenes that start by themselves (25)

Autorun and parallel pages with no condition, or with `STORY_CHAPTER` alone. The second kind fires in the reboot's
chapter of the same number (the reboot reaches 13 today; these wait at 15, 16 and 17). Lower Crownhaven's arrival
has no condition at all. The gym clocks and beam runtimes are puzzle machinery and are fine.

    363 Cragholm - Lift Galleries      Refuge looks (Ch14)                p0 parallel, cond none
    370 Cragholm Gym - Lamp Room       Gym13BeamRuntime                   p0 parallel, cond none
    371 Cragholm Gym - Prism Gallery   Gym13BeamRuntime                   p0 parallel, cond none
    372 Cragholm Gym - Quarry          Gym13BeamRuntime                   p0 parallel, cond none
    374 Cragholm Gym - Bastian's Seam  Gym13BeamRuntime                   p0 parallel, cond none
    391 Gravenmoor Gym - Puzzle Room 1 Living Nave Pew Sync               p0 parallel, cond none
    392 Gravenmoor Gym - Puzzle Room 2 Dead Nave Twin Sync                p0 parallel, cond none
    400 Cogsworth                      Unity Rally                        p1 parallel, cond {"var": ["STORY_CHAPTER", 16]}
    420 Underveil - Lantern Tiers      The first barricade                p1 parallel, cond {"var": ["STORY_CHAPTER", 17]}
    432 Underveil Gym - Puzzle Room 2  VaultDoorInit                      p0 autorun, cond none
    452 Gloaming Gym - Puzzle Room 2   Midnight Ballroom Clock            p0 parallel, cond none
    471 Wyrmrest Gym - Puzzle Room 1   Magma Tide Clock (471)             p0 parallel, cond none
    473 Wyrmrest Gym - Puzzle Room 3   Magma Tide Clock (473)             p0 parallel, cond none
    480 Lower Crownhaven               Crownhaven Gate Arrival            p0 autorun, cond none
    830 Midstair                       Rook Calder (Midstair Goodbye)     p1 autorun, cond {"var": ["STORY_CHAPTER", 17]}
    920 The Rimed Sands                War front                          p0 parallel, cond none
    920 The Rimed Sands                The trench-head (Ch15)             p1 parallel, cond {"var": ["STORY_CHAPTER", 15]}
    924 Ashkaar Siege Camp             War front                          p0 parallel, cond none
    925 The Steamline                  War front                          p0 parallel, cond none
    925 The Steamline                  The Convoy marker (Ch15)           p1 parallel, cond {"var": ["STORY_CHAPTER", 15]}
    925 The Steamline                  The Steamline patrol               p1 parallel, cond {"var": ["STORY_CHAPTER", 15]}
    926 The Glass Dunes                War front                          p0 parallel, cond none
    926 The Glass Dunes                The line across the dunes (Ch15)   p1 parallel, cond {"var": ["STORY_CHAPTER", 15]}
    930 The Bone-Carters' Camp         War front                          p0 parallel, cond none
    930 The Bone-Carters' Camp         The convoy passes (Ch15)           p1 parallel, cond {"var": ["STORY_CHAPTER", 15]}

## Doors and scenes on old steps (52)

Touch and action pages that move the player (a transfer or a step back) and test an old value. The full list is in
the tool's output; the ones on a road or a door:



## Cast who stand there whatever the story says (123)

Named charsets on an unconditional first page: 5 are quest givers (on a
reboot save these wait for their quest, Core 053), the rest are the old story's blocking. `--only CAST` lists them.
The same thing on Acts I–III maps put two Kaitos in Ironreach and Juno on every map of the road north.

## Not found

No `locked: until` doors and no HM or key-item gift behind an old condition on these maps (HM05 and HM06 are handed
over without a story test).
