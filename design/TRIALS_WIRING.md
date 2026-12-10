# TRIALS_WIRING - which Trial quests and event Pokemon are really on the maps

> **Generated** by `python3 -I tools/trials_wiring.py` from the plugin data (`ruby tools/trials_docs.rb --json`), `design/TRIAL_EVENTS.yaml`, the built maps (`maps_out/Data`), the map specs (`mapgen/specs`) and `mapgen/trial_overlay.py`. Re-run it after a map build.
> **Status:** *in maps* = every map event the quest needs is in a built map; *next build* = the events are in the specs or `trial_overlay.py` and the next `build.py` run lays them; *needs maps* = a map it needs is not built yet (its events are in `mapgen/REQUESTS.md`); *designed* = a `:stub`, no scenes yet. *not placed* = its map is built or specced but no event calls it. **Tier** = the badges its unlock needs. Maps: *built* / *spec* (spec, not built) / *planned* (maps.json only).

## Chapters 0-5 at a glance

| Ch | Quests | Designed only | In maps now | Next build | Needs maps |
|---|---|---|---|---|---|
| 0 | 3 | 0 | 3 | 0 | 0 |
| 1 | 7 | 0 | 7 | 0 | 0 |
| 2 | 11 | 0 | 11 | 0 | 0 |
| 3 | 8 | 0 | 8 | 0 | 0 |
| 4 | 11 | 0 | 11 | 0 | 0 |
| 5 | 8 | 0 | 8 | 0 | 0 |

## Every quest

| Quest | Trial | Ch | Tier | Maps | Keys | Now | Notes |
|---|---|---|---|---|---|---|---|
| **Two Unlisted** `EL_STOWAWAYS` | Elowen | 0 | 0 | 100 built, 108 built, 109 built | `CRATE_WOMAN` `STOWAWAY_MICE` | in maps |  |
| **Ines's Travel Trunk** `SQ_INES_TRUNK` | Elowen | 0 | 0 | 100 built, 103 built | `TRIAL_SQ_INES_TRUNK` | in maps |  |
| **Song of the Hallow Strait** `SQ_LAPRAS_SONG` | Elowen | 0 | 0 | 100 built | `TRIAL_SQ_LAPRAS_SONG` | in maps |  |
| **Stance of the Belt** `CB_KAITO_1` | Elowen | 1 | 0 | 111 built | `TRIAL_CB_KAITO_1` | in maps |  |
| **The First Lesson** `EL_FIRST_LESSON` | Elowen | 1 | 0 | 100 built | `DEED_KELP` `DEED_ROPE` `DEED_SAILOR` `DEED_WASHING` `TEASEL` | in maps |  |
| **Master of Nothing** `EL_MASTER_OF_NOTHING` | Elowen | 1 | 0 | 107 built, 109 built, 160 built | `DOCKMASTER` `DOVETAIL_NEST` `EBB_MAST` | in maps |  |
| **The Scarecrow Walks** `EL_SCARECROW` | Elowen | 1 | 0 | 100 built, 521 built, 523 built | `COLL` `SCARECROW` `WENNA` | in maps |  |
| **The Tart Thief** `EL_TART_THIEF` | Elowen | 1 | 0 | 100 built, 103 built | `LOFT_NICKIT` `NICKIT_SIGHTING` `TART_STALL` `WENNA` | in maps |  |
| **Orchard Troop** `PD_MANKEY_ORCHARD` | Elowen | 1 | 2 | 521 built | `TRIAL_PD_MANKEY_ORCHARD` | in maps |  |
| **Form 7-B** `ZE_FORM_7B` | Zenith | 1 | 0 | 103 built, 106 built, 107 built, 108 built | `CUSTOMS_OFFICER` `DOCKMASTER` `HESPER` `KIOSK_PENNY` `LARCH` | in maps |  |
| **The Eevee Octave** `CR_OCTAVE` | Crownhaven | 2 | 0 | 145 built, 340 built, 489 built | `VESPER_GARDEN` `VESPER_LUCENT` `VESPER_SALTMERE` | in maps |  |
| **Two Seats on the Breakwater** `CB_JUNO_KESTREL_1` | Elowen | 2 | 1 | 140 built | `TRIAL_CB_JUNO_KESTREL_1` | in maps |  |
| **The Orchard Sings** `EL_GLASS_FOAL` | Elowen | 2 | 1 | 100 built, 522 built | `GLASS_FOAL` `ORCHARD_HOOFPRINT` `TEASEL` | in maps |  |
| **The Borrowed Lanterns** `EL_LANTERNS` | Elowen | 2 | 0 | 140 built, 145 built, 146 built, 147 built, 148 built | `BOAT_LANTERN` `CARAMEL_SELLER` `HOLLIN` `PROP_LANTERN` `ROPEWALK_LANTERN` `STAGEHAND` | in maps |  |
| **The Last Plank** `EL_LAST_PLANK` | Elowen | 2 | 2 | 100 built | `BERTH_TIMBURR` `BOATYARD_PLANK` | in maps |  |
| **A Hole in the Sky** `EL_PAINT_LOFT` | Elowen | 2 | 1 | 145 built | `FANE` | in maps |  |
| **The Crown in the Sand** `EL_SAND_CROWN` | Elowen | 2 | 1 | 528 built | `SAND_CROWN` `SCULPTOR` | in maps |  |
| **The Sound of Saltmere** `EL_SOUND_OF_SALTMERE` | Elowen | 2 | 1 | 140 built, 145 built, 146 built, 147 built, 148 built | `BREAKWATER_END` `CARAMEL_SELLER` `HOLLIN` `SILENCE_ROPEWALK` `SILENCE_STAGE` | in maps |  |
| **The Tide-Pool Feud** `EL_TIDE_POOL_FEUD` | Elowen | 2 | 2 | 527 built | `DOBBS` `TIDE_POOL` | in maps |  |
| **The Velvet Rag** `PD_MIMIKYU_CURTAIN` | Elowen | 2 | 1 | 140 built | `TRIAL_PD_MIMIKYU_CURTAIN` | in maps |  |
| **Field Survey: Coastal** `ZE_FIELD_SURVEY` | Zenith | 2 | 0 | 108 built, 143 built, 160 built | `KIOSK_PENNY` `KIOSK_PENNY_EBB` `KIOSK_PENNY_SALTMERE` | in maps |  |
| **The Moth's Weight** `CB_TAMSIN_1` | Elowen | 3 | 2 | 120 built | `TRIAL_CB_TAMSIN_1` | in maps |  |
| **The Horn and the Pincer** `EL_HORN_AND_PINCER` | Elowen | 3 | 2 | 524 built | `SAP_TREE` | in maps |  |
| **The Note Under the Glass** `EL_MATRIARCH_HUM` | Elowen | 3 | 0 | 126 built, 548 built | `ALDRETH` `GLASS_COCOON` | in maps |  |
| **The Moss Hymn** `EL_OCTAVE_MOSS` | Elowen | 3 | 1 | 120 built, 524 built | `MOSS_STONE` `OCTAVE_LYRA` | in maps |  |
| **Someone Apologising to Bugs** `EL_SHELLY` | Elowen | 3 | 2 | 120 built, 126 built | `ALDRETH` | in maps |  |
| **The Silkthief** `EL_SILKTHIEF` | Elowen | 3 | 2 | 123 built, 525 built | `HETT` `MOTH_NESTS` | in maps |  |
| **Three Loyal, Three Knots** `EL_THREE_KNOTS` | Elowen | 3 | 1 | 120 built, 126 built, 524 built, 552 built | `ALDRETH` `SHRINE_FORD` `SHRINE_SQUARE` `SHRINE_WOOD` | in maps |  |
| **Frost-Dew Cluster** `PD_SNOM_FROSTLOOM` | Elowen | 3 | 2 | 524 built | `TRIAL_PD_SNOM_FROSTLOOM` | in maps |  |
| **The Little Crucible** `AS_LITTLE_CRUCIBLE` | Ashkaar | 4 | 2 | 146 built | `BRAKKA` | in maps |  |
| **Bracken Comes In** `EL_DROVERS_BELL` | Elowen | 4 | 2 | 579 built | `DROVER` `WOLF_DEN` | in maps |  |
| **The Rehearsal** `EL_REHEARSAL` | Elowen | 4 | 2 | 568 built, 573 built | `MAELON` `REHEARSAL_GIRL` `REHEARSAL_LOOP` | in maps |  |
| **The Bandage Tin** `CB_WENLOW_DOCKS` | Isenmar | 4 | 3 | 160 built | `TRIAL_CB_WENLOW_DOCKS` | in maps |  |
| **The Egg Thief of Gullcry** `IS_EGG_THIEF` | Isenmar | 4 | 3 | 561 built | `ASTA` `EGG_LEDGE` | in maps |  |
| **The Oathbound Parcel** `IS_OATH_PARCEL` | Isenmar | 4 | 2 | 168 built, 561 built, 573 built | `BERSI` `INGRITH` `PARCEL_RATTLE` | in maps |  |
| **The Drowned Note** `IS_OCTAVE_DROWNED_NOTE` | Isenmar | 4 | 2 | 160 built, 167 built | `EBB_NOTE` `MILL_WHEEL` `OCTAVE_ARIA` | in maps |  |
| **A Deed for the Skald** `IS_SKALDS_SAGA` | Isenmar | 4 | 2 | 160 built, 168 built | `BERSI` `GORM` | in maps |  |
| **Two Hearths, One Pot** `IS_TWO_HEARTHS` | Isenmar | 4 | 2 | 562 built, 573 built, 576 built | `BRENNA_SIGVALD` `HALVARD` `RIMEWOOD_HIVE` | in maps |  |
| **The Stalled Pod** `PD_WAILMER_TIDE` | Isenmar | 4 | 3 | 160 built | `TRIAL_PD_WAILMER_TIDE` | in maps |  |
| **The Lattice Hums Wrong** `ZE_LATTICE_HUM` | Zenith | 4 | 2 | 160 built, 167 built | `KIOSK_PENNY_EBB` `WHEEL_GUILD` `WHEEL_QUAY` `WHEEL_UPPER` | in maps |  |
| **The Humming Lamp** `EL_LAMP_LENS` | Elowen | 5 | 3 | 106 built | `HESPER` | in maps |  |
| **The Names in Holmsby** `IS_EBB_HOLLOW` | Isenmar | 5 | 3 | 580 built, 588 built | `HOLLOW_CORAL` `HOLLOW_STONE` `VEIL_FISHER` | in maps |  |
| **Tape & Lens** `CB_ROOK_TAMSIN_1` | Zenith | 5 | 4 | 180 built | `TRIAL_CB_ROOK_TAMSIN_1` | in maps |  |
| **Static Fetch** `PD_DEX_YAMPER_SPARK` | Zenith | 5 | 4 | 180 built | `TRIAL_PD_DEX_YAMPER_SPARK` | in maps |  |
| **Customer Support** `ZE_CUSTOMER_SUPPORT` | Zenith | 5 | 3 | 185 built | `DESK_APPROVALS` `DESK_COMPLIANCE` `DESK_RECORDS` `HELPDESK_ROTOM` | in maps |  |
| **The Machine Wants Compliments** `ZE_FIZZBOLT` | Zenith | 5 | 3 | 180 built | `FIZZBOLT_MACHINE` | in maps |  |
| **Off the Beat** `ZE_OCTAVE_OFF_BEAT` | Zenith | 5 | 3 | 180 built, 181 built | `LATTICE_JUNCTION` `OCTAVE_CADENCE` | in maps |  |
| **Product Recall** `ZE_ROTOM_RECALL` | Zenith | 5 | 3 | 180 built, 183 built | `TRIAL_ZE_ROTOM_RECALL` | in maps |  |
| **Kevin** `OS_KEVIN` | Ossaria | 6 | 4 | 209 built | `TRIAL_OS_KEVIN` | in maps |  |
| **The Noon Bell** `OS_OCTAVE_NOON_BELL` | Ossaria | 6 | 4 | 606 built | `OCTAVE_SONA` `SUN_DRIFT` | in maps |  |
| **The Riddle Trader** `OS_RIDDLE_CARAVAN` | Ossaria | 6 | 4 | 610 built | `TRIAL_OS_RIDDLE_CARAVAN` | in maps |  |
| **Tomb Freight** `OS_TOMB_FREIGHT` | Ossaria | 6 | 4 | 610 built | `TRIAL_OS_TOMB_FREIGHT` | in maps |  |
| **The Mural Gallery's Missing Letter** `OS_UNOWN_MURALS` | Ossaria | 6 | 0 | 207 built | `TRIAL_OS_UNOWN_MURALS` | in maps |  |
| **Off the Air** `CB_ROOK_TAMSIN_2` | Zenith | 6 | 4 | 180 built | `TRIAL_CB_ROOK_TAMSIN_2` | in maps |  |
| **Tangled Polarity** `PD_MAGNEMITE_OUTAGE` | Zenith | 6 | 4 | 180 built | `TRIAL_PD_MAGNEMITE_OUTAGE` | in maps |  |
| **The Rainproof Awning** `SQ_DEX_AWNING` | Zenith | 6 | 5 | 608 built | `TRIAL_SQ_DEX_AWNING` | in maps |  |
| **Living Lighthouses** `SQ_GRID_AMPHAROS` | Zenith | 6 | 4 | 180 built | `TRIAL_SQ_GRID_AMPHAROS` | in maps |  |
| **Ten Years of Light** `ZE_LOWLIGHT_LAMPS` | Zenith | 6 | 0 | 608 built | `TRIAL_ZE_LOWLIGHT_LAMPS` | in maps |  |
| **Clean Water** `NA_CLEAN_WATER` | Nadir | 7 | 5 | 630 built | `TRIAL_NA_CLEAN_WATER` | in maps |  |
| **A Five Out of Ten** `NA_NOODLE_SCORE` | Nadir | 7 | 5 | 220 built | `TRIAL_NA_NOODLE_SCORE` | in maps |  |
| **Lamps Out** `NA_OCTAVE_LAMPS_OUT` | Nadir | 7 | 5 | 220 built | `FERRYMAN_MIREFEN` `FERRY_LAMP` `OCTAVE_NOCT` | in maps |  |
| **Two Ghosts in the Sand** `CB_JUNO_KESTREL_2` | Ossaria | 7 | 5 | 200 built | `TRIAL_CB_JUNO_KESTREL_2` | in maps |  |
| **Something in the Sinkholes** `OS_SINKFIELD` | Ossaria | 7 | 5 | 628 built | `TRIAL_OS_SINKFIELD` | in maps |  |
| **The Painted Slab** `PD_RUNERIGUS_SLAB` | Ossaria | 7 | 5 | 200 built | `TRIAL_PD_RUNERIGUS_SLAB` | in maps |  |
| **Adequate Swords** `AS_ADEQUATE_SWORDS` | Ashkaar | 8 | 6 | 240 built, 247 built | `ADEQUATE_OWNER` `ADEQUATE_SIGN` `EXCELLENT_SMITH` `HONEST_COURT` | in maps |  |
| **Afraid of Heights** `AS_AFRAID_OF_HEIGHTS` | Ashkaar | 8 | 6 | 248 built | `TAMM` | in maps |  |
| **Ashes Home** `AS_ASHES` | Ashkaar | 8 | 6 | 650 built | `TRIAL_AS_ASHES` | in maps |  |
| **The Lava-Tube Terror** `AS_DRUDDIGON` | Ashkaar | 8 | 6 | 664 built | `TRIAL_AS_DRUDDIGON` | in maps |  |
| **Too Loud for the Choir** `AS_OCTAVE_TOO_LOUD` | Ashkaar | 8 | 6 | 240 built | `CRUCIBLE_LEGATE` `OCTAVE_FORTE` | in maps |  |
| **Seven Bouts** `AS_SEVEN_BOUTS` | Ashkaar | 8 | 6 | 240 built | `CRUCIBLE_LEGATE` | in maps |  |
| **The Trial of Truth** `AS_TRIAL_OF_TRUTH` | Ashkaar | 8 | 6 | 247 built | `HALDEN` `HERALD_PYKE` | in maps |  |
| **Hot Soup on the Desk** `CB_CORVIN_WENLOW_1` | Nadir | 8 | 6 | 223 built | `TRIAL_CB_CORVIN_WENLOW_1` | in maps |  |
| **The Gem It Won't Eat** `PD_SABLEYE_WARD` | Nadir | 8 | 6 | 223 built | `TRIAL_PD_SABLEYE_WARD` | in maps |  |
| **The Egg Run** `AS_EGG_RUN` | Ashkaar | 9 | 7 | 248 built | `TRIAL_AS_EGG_RUN` | in maps |  |
| **The Heavy Latch** `CB_KAITO_2` | Ashkaar | 9 | 7 | 260 built | `TRIAL_CB_KAITO_2` | in maps |  |
| **Two Lucarios** `NA_GARRET` | Nadir | 9 | 0 | 263 built | `TRIAL_NA_GARRET` | in maps |  |
| **Lamplighter Kids** `NA_LAMPLIGHTER_KIDS` | Nadir | 9 | 7 | 260 built | `TRIAL_NA_LAMPLIGHTER_KIDS` | in maps |  |
| **Pit Ringer** `NA_PIT_RINGER` | Nadir | 9 | 7 | 263 built | `TRIAL_NA_PIT_RINGER` | in maps |  |
| **What the Bride Tree Hears** `EL_EVER_BLOOM` | Elowen | 10 | 8 | 294 built | `TRIAL_EL_EVER_BLOOM` | in maps |  |
| **Gerald** `EL_GERALD` | Elowen | 10 | 8 | 682 built | `TRIAL_EL_GERALD` | in maps |  |
| **The Rootward Wake** `EL_ROOTWARD_WAKE` | Elowen | 10 | 8 | 296 built | `TRIAL_EL_ROOTWARD_WAKE` | in maps |  |
| **The Bride Tree's Heart** `EL_BRIDE_TREE_HEART` | Elowen | 11 | 9 | 294 built | `JUNO_BRIDE_TREE` | in maps |  |
| **Eleven Years at One Hole** `IS_ELEVEN_YEARS` | Isenmar | 11 | 9 | 300 built | `TORSTEIN` | in maps |  |
| **The Harpoon Rite** `IS_HARPOON_RITE` | Isenmar | 11 | 9 | 300 built, 306 built | `HALLA` `OLD_BULL` | in maps |  |
| **The Sinking Quarter** `IS_SINKING_QUARTER` | Isenmar | 11 | 0 | 309 built | `TRIAL_IS_SINKING_QUARTER` | in maps |  |
| **The White Stag** `IS_WHITE_STAG` | Isenmar | 11 | 9 | 710 built | `TRIAL_IS_WHITE_STAG` | in maps |  |
| **The Hearth in the Whiteout** `IS_YUKI_HEARTH` | Isenmar | 11 | 9 | 300 built | `TRIAL_IS_YUKI_HEARTH` | in maps |  |
| **Cut Loose** `ZE_COURIER` | Zenith | 12 | 10 | 730 built | `TRIAL_ZE_COURIER` | in maps |  |
| **The Echo That Answers First** `AN_ECHO_HALL` | Antumbra | 13 | 12 | 346 built | `TRIAL_AN_ECHO_HALL` | in maps |  |
| **The Still Water** `AN_OCTAVE_STILL_WATER` | Antumbra | 13 | 11 | 742 built | `MERE_CRACK` `OCTAVE_LENTO` | in maps |  |
| **Your Other Half** `AN_OTHER_HALF` | Antumbra | 13 | 11 | 753 built | `TRIAL_AN_OTHER_HALF` | in maps |  |
| **Shadows Fall Upward** `AN_SHADOWS_UP` | Antumbra | 13 | 12 | 760 built | `TRIAL_AN_SHADOWS_UP` | in maps |  |
| **Better Marks** `AN_STUDENT` | Antumbra | 13 | 11 | 344 built | `TRIAL_AN_STUDENT` | in maps |  |
| **It Keeps the Rain In** `AN_UMBRELLA` | Antumbra | 13 | 11 | 743 built | `AN_UMBRELLA` | in maps |  |
| **The Old Pincer** `EL_OLD_PINCER` | Elowen | 14 | 12 | 526 built, 703 built | `OLD_PINCER` `WOODWARD_PINCER` | in maps |  |
| **Amber, Again** `OS_AMBER_AGAIN` | Ossaria | 14 | 12 | 209 built | `SAHAR_DIGLAB` | in maps |  |
| **The Bonewright's Rite** `OS_BONEWRIGHT` | Ossaria | 14 | 13 | 360 built | `TRIAL_OS_BONEWRIGHT` | in maps |  |
| **The Ring-Day** `OS_RING_DAY` | Ossaria | 14 | 13 | 363 built | `BASTIAN_LAMPROOM` | in maps |  |
| **Where the Well Went** `OS_UNDERSANDS` | Ossaria | 14 | 12 | 783 built | `TRIAL_OS_UNDERSANDS` | in maps |  |
| **The Unquiet Elector** `OS_UNQUIET_ELECTOR` | Ossaria | 14 | 12 | 770 built | `TRIAL_OS_UNQUIET_ELECTOR` | in maps |  |
| **Ruin Contract: Resonant Wedges** `RUIN_CT_SEAM_CHARGES` | Ossaria | 14 | 0 | 360 built | `TRIAL_RUIN_CT_SEAM_CHARGES` | in maps |  |
| **Behind the Glass** `AN_BEHIND_THE_GLASS` | Antumbra | 15 | 14 | 347 built | `TRIAL_AN_BEHIND_THE_GLASS` | in maps |  |
| **Nine Hundred and Ninety-Nine** `AN_GIMMIGHOUL_COINS` | Antumbra | 15 | 13 | 380 built | `AN_GIMMIGHOUL_COINS` | in maps |  |
| **The Smile Behind the Glass** `AN_SMILE_BEHIND_GLASS` | Antumbra | 15 | 13 | 346 built | `SAFFI_SPECULUM` `THIRD_PANE` | in maps |  |
| **Ruin Contract: Silence the Outer Chapels** `RUIN_CT_DEAD_BELLS` | Antumbra | 15 | 0 | 380 built | `TRIAL_RUIN_CT_DEAD_BELLS` | in maps |  |
| **The Saga of the Glass Dunes** `IS_SAGA_OF_THE_ICE` | Isenmar | 15 | 13 | 921 built | `TRIAL_IS_SAGA_OF_THE_ICE` | in maps |  |
| **The Doll Who Waited** `EL_DOLL_WHO_WAITED` | Elowen | 16 | 14 | 546 built, 547 built | `ATTIC_DOLL` `DOLL_BUTTON` | in maps |  |
| **The Lift Strike** `NA_LIFT_STRIKE` | Nadir | 16 | 14 | 830 built | `TRIAL_NA_LIFT_STRIKE` | in maps |  |
| **Ruin Contract: Cross-Wire the Lattice** `RUIN_CT_GRID_LEAK` | Zenith | 16 | 0 | 400 built | `TRIAL_RUIN_CT_GRID_LEAK` | in maps |  |
| **The Laureate's Prize** `ZE_LAUREATE` | Zenith | 16 | 14 | 194 built | `TRIAL_ZE_LAUREATE` | in maps |  |
| **Return to Sender** `ZE_RETURN_TO_SENDER` | Zenith | 16 | 14 | 320 built, 323 built, 324 built, 325 built | `DEAD_LETTER_DOOR` `GALE_POSTMASTER` | in maps |  |
| **The Brazier Writ** `AS_BRAZIER_WRIT` | Ashkaar | 17 | 15 | 240 built | `CRUCIBLE_LEGATE` | in maps |  |
| **The Forge Remembers** `AS_FORGE_REMEMBERS` | Ashkaar | 17 | 15 | 244 built | `BRANN_HEARTHGUILD` | in maps |  |
| **Old Cinder** `AS_OLD_CINDER` | Ashkaar | 17 | 15 | 248 built | `OLD_CINDER` `ROOST_KEEPER` | in maps |  |
| **Mother Gutter's Ledger** `NA_GUTTER_DEBTS` | Nadir | 17 | 15 | 423 built |  | in maps (map script) |  |
| **Dogs of the Moon Market** `NA_MOON_MARKET_DOGS` | Nadir | 17 | 15 | 423 built | `KENNEL_CAGE` `OTTOLINE_MOON_MARKET` | in maps |  |
| **The Tyrant's Heart** `OS_TYRANT_HEART` | Ossaria | 17 | 15 | 360 built, 773 built | `NASRIN_CRAGHOLM` `THIRD_VERTEBRA` | in maps |  |
| **Dreamwalker** `AN_SHIV` | Antumbra | 18 | 17 | 440 built | `TRIAL_AN_SHIV` | in maps |  |
| **Encore** `EL_ENCORE` | Elowen | 18 | 16 | 154 built | `DORIAN_ENCORE` | in maps |  |
| **The Twilight Cloister** `EL_TWILIGHT_CLOISTER` | Elowen | 18 | 16 | 440 built | `ABBESS` | in maps |  |
| **Ruin Contract: Snuff the Dusk Lanterns** `RUIN_CT_MOTH_ASH` | Elowen | 18 | 0 | 440 built | `TRIAL_RUIN_CT_MOTH_ASH` | in maps |  |
| **The Causeway Matriarch** `IS_CAUSEWAY_MATRIARCH` | Isenmar | 18 | 16 | 560 built | `CAUSEWAY_MATRIARCH` | in maps |  |
| **Sweetrot** `NA_SWEETROT` | Nadir | 18 | 0 | 423 built | `TRIAL_NA_SWEETROT` | in maps |  |
| **Dragonsworn** `AS_DRAGONSWORN` | Ashkaar | 19 | 17 | 460 built | `TRIAL_AS_DRAGONSWORN` | in maps |  |
| **Ruin Contract: The Forged Sea-Chart** `RUIN_CT_FORGED_DISPATCH` | Ashkaar | 19 | 0 | 460 built | `TRIAL_RUIN_CT_FORGED_DISPATCH` | in maps |  |
| **The Memory Kata** `NA_MEMORY_KATA` | Nadir | 19 | 17 | 260 built | `OTTOLINE_LAST_RUNG` | in maps |  |
| **The Pavilion Line** `CR_DELEGATION_DISPUTE` | Crownhaven | 20 | 0 | 499 built | `TRIAL_CR_DELEGATION_DISPUTE` | in maps |  |
| **Eighteen Shrines** `CR_EIGHTEEN_SHRINES` | Crownhaven | 20 | 18 | 890 built | `TRIAL_CR_EIGHTEEN_SHRINES` | in maps |  |
| **The Chancellor's Other Ledger** `CR_HOLLIS_LEDGER` | Crownhaven | 20 | 0 | 486 built | `TRIAL_CR_HOLLIS_LEDGER` | in maps |  |
| **Lost Property** `CR_LOST_PROPERTY` | Crownhaven | 20 | 0 | 499 built | `TRIAL_CR_LOST_PROPERTY` | in maps |  |
| **Invitations to the Masque** `CR_MASQUE_INVITES` | Crownhaven | 20 | 0 | 483 built | `TRIAL_CR_MASQUE_INVITES` | in maps |  |
| **The Ninth Verse** `CR_OCTAVE_NINTH_VERSE` | Crownhaven | 20 | 0 | 489 built | `OCTAVE_CAROL` | in maps |  |
| **An Old Man's Errand** `CR_VALENS_ERRAND` | Crownhaven | 20 | 0 | 489 built | `TRIAL_CR_VALENS_ERRAND` | in maps |  |
| **Hand of the Accord** `CR_ACCORD_CHAMPIONS` | Crownhaven | 21 | 0 | 496 built | `TRIAL_CR_ACCORD_CHAMPIONS` | in maps |  |
| **Bedside Manner** `NA_BEDSIDE_MANNER` | Nadir | 21 | 18 | 223 built | `CORVIN_INFIRMARY` `WARD_BED` `WENLOW_INFIRMARY` | in maps |  |
| **The Meteor Champion** `CR_LIN` | Crownhaven | 22 | 0 | 100 built, 105 built | `TRIAL_CR_LIN` | in maps |  |
| **Ruin Post-Game: The Unimprinted Remnant** `RUIN_CT_VEIL_REMNANT` | Crownhaven | 22 | 0 | 483 built | `TRIAL_RUIN_CT_VEIL_REMNANT` | in maps |  |
| **The 18-Plate Convergence** `PG_ARCEUS` | Postgame | 22 | 0 | 491 built | `TRIAL_PG_ARCEUS` | in maps |  |
| **Echoes of Distant Worlds** `PG_BOX_LEGENDS` | Postgame | 22 | 0 | 493 built | `TRIAL_PG_BOX_LEGENDS` | in maps |  |
| **Crown of the Hoarwood** `PG_CALYREX` | Postgame | 22 | 0 | 306 built, 701 built, 760 built | `ANJA_TALLY` `PG_GLASTRIER_GROUND` `PG_HARVEST_KING` `PG_SPECTRIER_GROUND` | in maps |  |
| **The Distortion Core** `PG_GIRATINA` | Postgame | 22 | 0 | 910 built | `TRIAL_PG_GIRATINA` | in maps |  |
| **The Pit-Dojo Scrolls** `PG_KUBFU` | Postgame | 22 | 0 | 263 built | `PG_KAITO_PIT` | in maps |  |
| **The Three Mirror Lakes** `PG_LAKES` | Postgame | 22 | 0 | 346 built | `PG_DASK_ILSA` `PG_LAKE_AZELF` `PG_LAKE_MESPRIT` `PG_LAKE_UXIE` | in maps |  |
| **Crownhaven Encore** `PG_MELOETTA` | Postgame | 22 | 0 | 154 built | `PG_DORIAN` `PG_OPERA_STAGE` | in maps |  |
| **The Masks of Gloamwood** `PG_OGERPON` | Postgame | 22 | 0 | 708 built | `PG_BRIDE_TREE_OGRE` `PG_JUNO_BRIDE_TREE` `PG_STONE_EAST` `PG_STONE_NORTH` `PG_STONE_SOUTH` | in maps |  |
| **Prism Echoes** `PG_PARADOX` | Postgame | 22 | 0 | 905 built | `TRIAL_PG_PARADOX` | in maps |  |
| **The Bitter Mochi Seal** `PG_PECHARUNT` | Postgame | 22 | 0 | 423 built, 493 built | `PG_LARCH_TEA` `PG_MOCHI_SHELL` `PG_MOON_MARKET_ECHO` | in maps |  |
| **The Stonesleep Braille** `PG_REGIS` | Postgame | 22 | 0 | 788 built | `PG_REGI_DRAGO` `PG_REGI_ELEKI` `PG_REGI_GIGAS` `PG_REGI_ICE` `PG_REGI_ROCK` `PG_REGI_STEEL` `PG_SAHAR_MONOLITH` | in maps |  |
| **Roamers, Guardians and Encores** `PG_ROAMERS` | Postgame | 22 | 0 | 493 built | `TRIAL_PG_ROAMERS` | in maps |  |
| **The Four Cursed Stakes of Aurelius** `PG_RUIN_QUARTET` | Postgame | 22 | 0 | 200 built | `TRIAL_PG_RUIN_QUARTET` | in maps |  |
| **Ideals, Truth and the Husk** `PG_TAO_TRIO` | Postgame | 22 | 0 | 746 built | `TRIAL_PG_TAO_TRIO` | in maps |  |
| **Guardians of the Shardfall** `PG_TAPUS` | Postgame | 22 | 0 | 905 built | `TRIAL_PG_TAPUS` | in maps |  |
| **Project NULL, Unmasked** `PG_TYPENULL` | Postgame | 22 | 0 | 699 built | `PG_BLACK_SITE_DOOR` `PG_NULL_ARCHIVE` `PG_NULL_CRADLE` | in maps |  |
| **The Eleven Bleed Rifts** `PG_UBS` | Postgame | 22 | 0 | 380 built | `TRIAL_PG_UBS` | in maps |  |
| **The Thawed Sea and the Deep Seams** `PG_WEATHER_TRIO` | Postgame | 22 | 0 | 308 built, 318 built, 726 built, 783 built | `ANJA_VAULT` `PG_SKYREACH_SUMMIT` `PG_UNDERSANDS` `PG_VAULT_KYOGRE` | in maps |  |
| **Valen's Order** `PG_ZYGARDE` | Postgame | 22 | 0 | 483 built | `TRIAL_PG_ZYGARDE` | in maps |  |

## Event and quest-reward Pokemon

| Pokemon | Kind | Ch | Badges | Map | Quest | Quest now |
|---|---|---|---|---|---|---|
| `EL_NICKIT` Nickit | battle | 1 | 0 | 103 built | `EL_TART_THIEF` | in maps |
| `EL_SCARECROW_SPAR` Sudowoodo | battle | 1 | 0 | 521 built | `EL_SCARECROW` | in maps |
| `EL_TANDEMAUS` Tandemaus | gift | 1 | 0 | 100 built | `EL_STOWAWAYS` | in maps |
| `PD_MANKEY` Mankey | gift | 1 | 2 | 521 built |  | rank reward |
| `EL_GLASS_PONYTA` Ponyta (form 1) | battle | 2 | 1 | 522 built | `EL_GLASS_FOAL` | in maps |
| `EL_KECLEON` Kecleon | battle | 2 | 0 | 145 built | `EL_LANTERNS` | in maps |
| `EL_RALTS` Ralts | gift | 2 | 1 | 146 built | `EL_SOUND_OF_SALTMERE` | in maps |
| `EL_SANDYGAST` Sandygast | boss | 2 | 1 | 528 built | `EL_SAND_CROWN` | in maps |
| `EL_SMEARGLE` Smeargle | gift | 2 | 1 | 145 built | `EL_PAINT_LOFT` | in maps |
| `EL_TIDE_CLOBBOPUS` Clobbopus | battle | 2 | 2 | 527 built | `EL_TIDE_POOL_FEUD` | in maps |
| `EL_TIDE_CRABRAWLER` Crabrawler | battle | 2 | 2 | 527 built | `EL_TIDE_POOL_FEUD` | in maps |
| `EL_TIMBURR` Timburr | gift | 2 | 2 | 100 built | `EL_LAST_PLANK` | in maps |
| `EL_HERACROSS` Heracross | battle | 3 | 2 | 524 built | `EL_HORN_AND_PINCER` | in maps |
| `EL_JOLTIK` Joltik | gift | 3 | 3 | 548 built | `EL_MATRIARCH_HUM` | in maps |
| `EL_PINSIR` Pinsir | battle | 3 | 2 | 524 built | `EL_HORN_AND_PINCER` | in maps |
| `EL_SPIDOPS` Spidops | boss | 3 | 2 | 525 built | `EL_SILKTHIEF` | in maps |
| `PD_SNOM` Snom | gift | 3 | 2 | 524 built |  | rank reward |
| `AS_LITLEO` Litleo | boss | 4 | 2 | 146 built | `AS_LITTLE_CRUCIBLE` | in maps |
| `EL_DITTO` Ditto | battle | 4 | 2 | 568 built | `EL_REHEARSAL` | in maps |
| `EL_GREAVARD` Greavard | battle | 4 | 2 | 579 built | `EL_DROVERS_BELL` | in maps |
| `EL_SUDOWOODO` Sudowoodo | battle | 4 | 2 | 521 built | `EL_SCARECROW` | in maps |
| `EL_WATTREL` Wattrel | gift | 4 | 3 | 160 built | `EL_MASTER_OF_NOTHING` | in maps |
| `IS_BOMBIRDIER` Bombirdier | boss | 4 | 3 | 561 built | `IS_EGG_THIEF` | in maps |
| `IS_SNOM` Snom | gift | 4 | 2 | 160 built | `IS_OATH_PARCEL` | in maps |
| `PD_WAILMER` Wailmer | gift | 4 | 3 | 160 built |  | rank reward |
| `ZE_CHARCADET` Charcadet | gift | 4 | 2 | 106 built | `ZE_FORM_7B` | in maps |
| `IS_CORSOLA` Corsola (form 1) | battle | 5 | 3 | 588 built | `IS_EBB_HOLLOW` | in maps |
| `ZE_PORYGON` Porygon | gift | 5 | 3 | 185 built | `ZE_CUSTOMER_SUPPORT` | in maps |
| `OS_CARBINK` Carbink | gift | 6 |  | 209 built | `OS_KEVIN` | in maps |
| `OS_TRAPINCH` Trapinch | gift | 6 |  | 610 built | `OS_RIDDLE_CARAVAN` | in maps |
| `ZE_DEX_PICHU` Pichu | gift | 6 |  | 608 built | `ZE_LOWLIGHT_LAMPS` | in maps |
| `NA_GRIMER` Grimer (form 1) | gift | 7 |  | 220 built | `NA_NOODLE_SCORE` | in maps |
| `OS_STUNFISK` Stunfisk (form 1) | boss | 7 |  | 628 built | `OS_SINKFIELD` | in maps |
| `PD_GALAR_YAMASK` Yamask (form 1) | gift | 7 | 5 | 200 built |  | rank reward |
| `AS_DRUDDIGON` Druddigon | boss | 8 |  | 664 built | `AS_DRUDDIGON` | in maps |
| `AS_HOUNDOUR` Houndour | gift | 8 |  | 650 built | `AS_ASHES` | in maps |
| `AS_NOIBAT` Noibat | gift | 8 |  | 248 built | `AS_AFRAID_OF_HEIGHTS` | in maps |
| `AS_RANK_DEINO` Deino | egg | 8 |  | (rank reward) |  | rank reward |
| `AS_AXEW_EGG` Axew | egg | 9 |  | 248 built | `AS_EGG_RUN` | in maps |
| `NA_FALINKS` Falinks | boss | 9 |  | 263 built | `NA_PIT_RINGER` | in maps |
| `NA_SUMP_SABLEYE` Sableye | battle | 9 |  | 260 built | `NA_LAMPLIGHTER_KIDS` | in maps |
| `EL_EVER_BLOOM` Floette (form 4) | gift | 10 |  | 294 built | `EL_EVER_BLOOM` | in maps |
| `EL_GERALD` Scatterbug | gift | 10 |  | 682 built | `EL_GERALD` | in maps |
| `EL_RANK_COMFEY` Comfey | gift | 10 |  | (rank reward) |  | rank reward |
| `IS_CETODDLE` Cetoddle | gift | 11 |  | 300 built | `IS_HARPOON_RITE` | in maps |
| `IS_OLD_BULL` Cetitan | boss | 11 |  | 300 built | `IS_HARPOON_RITE` | in maps |
| `IS_RANK_LAPRAS` Lapras | gift | 11 |  | (rank reward) |  | rank reward |
| `IS_TATSUGIRI` Tatsugiri (form 1) | gift | 11 |  | 300 built | `IS_ELEVEN_YEARS` | in maps |
| `IS_WHITE_STAG` Sawsbuck (form 3) | battle | 11 |  | 701 built | `IS_WHITE_STAG` | in maps |
| `ZE_KLEFKI` Klefki | gift | 12 |  | 730 built | `ZE_COURIER` | in maps |
| `AN_HATENNA` Hatenna | gift | 13 |  | 743 built | `AN_UMBRELLA` | in maps |
| `AN_INDEEDEE` Indeedee (form 1) | gift | 13 |  | 753 built | `AN_OTHER_HALF` | in maps |
| `EL_OLD_PINCER` Pinsir | boss | 14 | 12 | 703 built | `EL_OLD_PINCER` | in maps |
| `OS_YAMASK` Yamask (form 1) | gift | 14 |  | 770 built | `OS_UNQUIET_ELECTOR` | in maps |
| `AN_TITHING_GIMMIGHOUL` Gimmighoul | battle | 15 |  | 380 built |  | rank reward |
| `CH15_SINISTEA` Sinistea (form 1) | battle | 15 |  | 383 built |  | rank reward |
| `CH15_SIX_OCLOCK` Bronzong | battle | 15 |  | 805 built |  | rank reward |
| `CH15_SLEDGE` Frigibax | gift | 15 |  | 920 built |  | rank reward |
| `CH16_CLEAR_AIR` Weezing (form 1) | battle | 16 |  | 811 built |  | rank reward |
| `CH16_LUGNUT` Varoom | gift | 16 |  | 407 built |  | rank reward |
| `CH16_TORCH` Heatmor | battle | 16 |  | 801 built |  | rank reward |
| `AS_OLD_CINDER` Charizard | boss | 17 | 15 | 248 built | `AS_OLD_CINDER` | in maps |
| `IS_CAUSEWAY_MATRIARCH` Kangaskhan | boss | 18 | 16 | 560 built | `IS_CAUSEWAY_MATRIARCH` | in maps |
| `NA_POLTCHAGEIST` Poltchageist | gift | 18 |  | 423 built | `NA_SWEETROT` | in maps |
| `AS_BOSS_HAXORUS` Haxorus | boss | 19 |  | 460 built | `AS_DRAGONSWORN` | in maps |
| `CR_OCTAVE_EEVEE` Eevee | gift | 20 |  | 489 built | `CR_OCTAVE` | in maps |
| `PG_ARCEUS` Arceus | boss | 22 |  | (rank reward) | `PG_ARCEUS` | in maps |
| `PG_AZELF` Azelf | boss | 22 |  | (rank reward) | `PG_LAKES` | in maps |
| `PG_CALYREX` Calyrex | boss | 22 |  | (rank reward) | `PG_CALYREX` | in maps |
| `PG_CHIENPAO` Chienpao | boss | 22 |  | (rank reward) | `PG_RUIN_QUARTET` | in maps |
| `PG_CHIYU` Chiyu | boss | 22 |  | (rank reward) | `PG_RUIN_QUARTET` | in maps |
| `PG_DIALGA` Dialga | boss | 22 |  | (rank reward) | `PG_BOX_LEGENDS` | in maps |
| `PG_FEZANDIPITI` Fezandipiti | boss | 22 |  | (rank reward) | `PG_OGERPON` | in maps |
| `PG_GENESECT` Genesect | boss | 22 |  | (rank reward) | `PG_TYPENULL` | in maps |
| `PG_GIRATINA` Giratina | boss | 22 |  | (rank reward) | `PG_GIRATINA` | in maps |
| `PG_GLASTRIER` Glastrier | boss | 22 |  | (rank reward) | `PG_CALYREX` | in maps |
| `PG_GROUDON` Groudon | boss | 22 |  | (rank reward) | `PG_WEATHER_TRIO` | in maps |
| `PG_IRONLEAVES` Ironleaves | boss | 22 |  | (rank reward) | `PG_PARADOX` | in maps |
| `PG_KUBFU` Kubfu | gift | 22 |  | (rank reward) | `PG_KUBFU` | in maps |
| `PG_KYOGRE` Kyogre | boss | 22 |  | (rank reward) | `PG_WEATHER_TRIO` | in maps |
| `PG_KYUREM` Kyurem | boss | 22 |  | (rank reward) | `PG_TAO_TRIO` | in maps |
| `PG_MELOETTA` Meloetta | boss | 22 |  | (rank reward) | `PG_MELOETTA` | in maps |
| `PG_MESPRIT` Mesprit | boss | 22 |  | (rank reward) | `PG_LAKES` | in maps |
| `PG_MUNKIDORI` Munkidori | boss | 22 |  | (rank reward) | `PG_OGERPON` | in maps |
| `PG_NECROZMA` Necrozma | boss | 22 |  | (rank reward) | `PG_BOX_LEGENDS` | in maps |
| `PG_NIHILEGO` Nihilego | boss | 22 |  | (rank reward) | `PG_UBS` | in maps |
| `PG_OGERPON` Ogerpon | boss | 22 |  | (rank reward) | `PG_OGERPON` | in maps |
| `PG_OKIDOGI` Okidogi | boss | 22 |  | (rank reward) | `PG_OGERPON` | in maps |
| `PG_PALKIA` Palkia | boss | 22 |  | (rank reward) | `PG_BOX_LEGENDS` | in maps |
| `PG_PECHARUNT` Pecharunt | boss | 22 |  | (rank reward) | `PG_PECHARUNT` | in maps |
| `PG_POIPOLE` Poipole | boss | 22 |  | (rank reward) | `PG_UBS` | in maps |
| `PG_RAYQUAZA` Rayquaza | boss | 22 |  | (rank reward) | `PG_WEATHER_TRIO` | in maps |
| `PG_REGICE` Regice | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_REGIDRAGO` Regidrago | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_REGIELEKI` Regieleki | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_REGIGIGAS` Regigigas | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_REGIROCK` Regirock | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_REGISTEEL` Registeel | boss | 22 |  | (rank reward) | `PG_REGIS` | in maps |
| `PG_RESHIRAM` Reshiram | boss | 22 |  | (rank reward) | `PG_TAO_TRIO` | in maps |
| `PG_ROAM_ARTICUNO` Articuno | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_CELEBI` Celebi | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_COBALION` Cobalion | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_CRESSELIA` Cresselia | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_DARKRAI` Darkrai | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_DEOXYS` Deoxys | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_DIANCIE` Diancie | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_ENTEI` Entei | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_HEATRAN` Heatran | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_HOOPA` Hoopa | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_JIRACHI` Jirachi | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_LATIAS` Latias | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_LATIOS` Latios | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_MANAPHY` Manaphy | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_MARSHADOW` Marshadow | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_MEW` Mew | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_MOLTRES` Moltres | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_RAIKOU` Raikou | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_SHAYMIN` Shaymin | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_SUICUNE` Suicune | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_TERRAKION` Terrakion | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_VICTINI` Victini | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_VIRIZION` Virizion | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_VOLCANION` Volcanion | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_ZAPDOS` Zapdos | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_ROAM_ZERAORA` Zeraora | boss | 22 |  | (rank reward) | `PG_ROAMERS` | in maps |
| `PG_SPECTRIER` Spectrier | boss | 22 |  | (rank reward) | `PG_CALYREX` | in maps |
| `PG_TAPUBULU` Tapubulu | boss | 22 |  | (rank reward) | `PG_TAPUS` | in maps |
| `PG_TAPUFINI` Tapufini | boss | 22 |  | (rank reward) | `PG_TAPUS` | in maps |
| `PG_TAPUKOKO` Tapukoko | boss | 22 |  | (rank reward) | `PG_TAPUS` | in maps |
| `PG_TAPULELE` Tapulele | boss | 22 |  | (rank reward) | `PG_TAPUS` | in maps |
| `PG_TINGLU` Tinglu | boss | 22 |  | (rank reward) | `PG_RUIN_QUARTET` | in maps |
| `PG_TYPENULL` Typenull | gift | 22 |  | (rank reward) | `PG_TYPENULL` | in maps |
| `PG_UXIE` Uxie | boss | 22 |  | (rank reward) | `PG_LAKES` | in maps |
| `PG_WALKINGWAKE` Walkingwake | boss | 22 |  | (rank reward) | `PG_PARADOX` | in maps |
| `PG_WOCHIEN` Wochien | boss | 22 |  | (rank reward) | `PG_RUIN_QUARTET` | in maps |
| `PG_ZEKROM` Zekrom | boss | 22 |  | (rank reward) | `PG_TAO_TRIO` | in maps |
| `PG_ZYGARDE` Zygarde | boss | 22 |  | (rank reward) | `PG_ZYGARDE` | in maps |
