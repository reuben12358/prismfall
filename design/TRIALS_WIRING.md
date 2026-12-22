# TRIALS_WIRING - which Trial quests and event Pokemon are really on the maps

> **Generated** by `python3 -I tools/trials_wiring.py` from the plugin data (`ruby tools/trials_docs.rb --json`), `design/TRIAL_EVENTS.yaml`, the built maps (`maps_out/Data`), the map specs (`mapgen/specs`) and `mapgen/trial_overlay.py`. Re-run it after a map build.
> **Status:** *in maps* = every map event the quest needs is in a built map; *next build* = the events are in the specs or `trial_overlay.py` and the next `build.py` run lays them; *needs maps* = a map it needs is not built yet (its events are in `mapgen/REQUESTS.md`); *designed* = a `:stub`, no scenes yet. *not placed* = its map is built or specced but no event calls it. **Tier** = the badges its unlock needs. Maps: *built* / *spec* (spec, not built) / *planned* (maps.json only).

## Chapters 0-5 at a glance

| Ch | Quests | Designed only | In maps now | Next build | Needs maps |
|---|---|---|---|---|---|
| 0 | 3 | 0 | 3 | 0 | 0 |
| 1 | 19 | 0 | 19 | 0 | 0 |
| 2 | 21 | 0 | 21 | 0 | 0 |
| 3 | 19 | 0 | 18 | 0 | 0 |
| 4 | 11 | 0 | 11 | 0 | 0 |
| 5 | 17 | 1 | 16 | 0 | 0 |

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
| **Sparks on the Breakwater** `ER_C01_1` | Elowen | 1 | 0 | 146 built | `ER_C01_1` | in maps |  |
| **Ranger Supplies** `ER_C01_10` | Elowen | 1 | 0 | 527 built | `ER_C01_10` | in maps |  |
| **Who Haunts Old Town?** `ER_C01_11` | Elowen | 1 | 0 | 147 built | `ER_C01_11` | in maps |  |
| **Fresh from the Market** `ER_C01_12` | Elowen | 1 | 0 | 140 built | `ER_C01_12` `ER_C01_12_TO` | in maps |  |
| **A Letter for Old Town** `ER_C01_2` | Elowen | 1 | 0 | 100 built | `ER_C01_2` `ER_C01_2_TO` | in maps |  |
| **The Lost Lantern** `ER_C01_3` | Elowen | 1 | 0 | 520 built | `ER_C01_3` `ER_C01_3_LOST` | in maps |  |
| **Clay Underfoot** `ER_C01_4` | Elowen | 1 | 0 | 521 built | `ER_C01_4` | in maps |  |
| **Stocking the Ferry** `ER_C01_5` | Elowen | 1 | 0 | 520 built | `ER_C01_5` | in maps |  |
| **Cliffside Chorus** `ER_C01_6` | Elowen | 1 | 0 | 527 built | `ER_C01_6` | in maps |  |
| **The Shepherd's Lunch** `ER_C01_7` | Elowen | 1 | 0 | 528 built | `ER_C01_7` `ER_C01_7_TO` | in maps |  |
| **A Hook in the Cave** `ER_C01_8` | Elowen | 1 | 0 | 520 built | `ER_C01_8` `ER_C01_8_LOST` | in maps |  |
| **Poison in the Patch** `ER_C01_9` | Elowen | 1 | 0 | 528 built | `ER_C01_9` | in maps |  |
| **Orchard Troop** `PD_MANKEY_ORCHARD` | Elowen | 1 | 8 | 521 built | `TRIAL_PD_MANKEY_ORCHARD` | in maps |  |
| **Form 7-B** `ZE_FORM_7B` | Zenith | 1 | 0 | 103 built, 106 built, 107 built, 108 built | `CUSTOMS_OFFICER` `DOCKMASTER` `HESPER` `KIOSK_PENNY` `LARCH` | in maps |  |
| **The Eevee Octave** `CR_OCTAVE` | Crownhaven | 2 | 0 | 145 built, 340 built, 489 built | `VESPER_GARDEN` `VESPER_LUCENT` `VESPER_SALTMERE` | in maps |  |
| **Two Seats on the Breakwater** `CB_JUNO_KESTREL_1` | Elowen | 2 | 0 | 140 built | `TRIAL_CB_JUNO_KESTREL_1` | in maps |  |
| **The Orchard Sings** `EL_GLASS_FOAL` | Elowen | 2 | 1 | 100 built, 522 built | `GLASS_FOAL` `ORCHARD_HOOFPRINT` `TEASEL` | in maps |  |
| **The Borrowed Lanterns** `EL_LANTERNS` | Elowen | 2 | 0 | 140 built, 145 built, 146 built, 147 built, 148 built | `BOAT_LANTERN` `CARAMEL_SELLER` `HOLLIN` `PROP_LANTERN` `ROPEWALK_LANTERN` `STAGEHAND` | in maps |  |
| **The Last Plank** `EL_LAST_PLANK` | Elowen | 2 | 12 | 100 built | `BERTH_TIMBURR` `BOATYARD_PLANK` | in maps |  |
| **A Hole in the Sky** `EL_PAINT_LOFT` | Elowen | 2 | 1 | 145 built | `FANE` | in maps |  |
| **The Crown in the Sand** `EL_SAND_CROWN` | Elowen | 2 | 1 | 528 built | `SAND_CROWN` `SCULPTOR` | in maps |  |
| **The Sound of Saltmere** `EL_SOUND_OF_SALTMERE` | Elowen | 2 | 12 | 140 built, 145 built, 146 built, 147 built, 148 built | `BREAKWATER_END` `CARAMEL_SELLER` `HOLLIN` `SILENCE_ROPEWALK` `SILENCE_STAGE` | in maps |  |
| **The Tide-Pool Feud** `EL_TIDE_POOL_FEUD` | Elowen | 2 | 1 | 527 built | `DOBBS` `TIDE_POOL` | in maps |  |
| **Salt for the Ford** `ER_C02_1` | Elowen | 2 | 1 | 541 built | `ER_C02_1` `ER_C02_1_TO` | in maps |  |
| **A Pidove for the Loft** `ER_C02_10` | Elowen | 2 | 1 | 120 built | `ER_C02_10` | in maps |  |
| **The Lost Pickaxe** `ER_C02_2` | Elowen | 2 | 1 | 540 built | `ER_C02_2` `ER_C02_2_LOST` | in maps |  |
| **Moles in the Garden** `ER_C02_3` | Elowen | 2 | 1 | 120 built | `ER_C02_3` | in maps |  |
| **Bandages and Potions** `ER_C02_4` | Elowen | 2 | 1 | 552 built | `ER_C02_4` | in maps |  |
| **A Floating Flower** `ER_C02_5` | Elowen | 2 | 1 | 540 built | `ER_C02_5` | in maps |  |
| **Salt for Briarwick** `ER_C02_6` | Elowen | 2 | 1 | 541 built | `ER_C02_6` `ER_C02_6_TO` | in maps |  |
| **The Lost Doll** `ER_C02_7` | Elowen | 2 | 1 | 540 built | `ER_C02_7` `ER_C02_7_LOST` | in maps |  |
| **Bug Dye** `ER_C02_8` | Elowen | 2 | 1 | 552 built | `ER_C02_8` | in maps |  |
| **Burns at the Salt Pans** `ER_C02_9` | Elowen | 2 | 1 | 541 built | `ER_C02_9` | in maps |  |
| **The Velvet Rag** `PD_MIMIKYU_CURTAIN` | Elowen | 2 | 0 | 140 built | `TRIAL_PD_MIMIKYU_CURTAIN` | in maps |  |
| **Field Survey: Coastal** `ZE_FIELD_SURVEY` | Zenith | 2 | 0 | 108 built, 143 built, 160 built | `KIOSK_PENNY` `KIOSK_PENNY_EBB` `KIOSK_PENNY_SALTMERE` | in maps |  |
| **The Moth's Weight** `CB_TAMSIN_1` | Elowen | 3 | 1 | 120 built | `TRIAL_CB_TAMSIN_1` | in maps |  |
| **The Horn and the Pincer** `EL_HORN_AND_PINCER` | Elowen | 3 | 2 | 524 built | `SAP_TREE` | in maps |  |
| **The Note Under the Glass** `EL_MATRIARCH_HUM` | Elowen | 3 | 8 | 126 built, 548 built | `ALDRETH` `GLASS_COCOON` | in maps |  |
| **The Moss Hymn** `EL_OCTAVE_MOSS` | Elowen | 3 | 1 | 120 built, 524 built | `MOSS_STONE` `OCTAVE_LYRA` | in maps |  |
| **Someone Apologising to Bugs** `EL_SHELLY` | Elowen | 3 | 2 | 120 built, 126 built | `ALDRETH` | in maps |  |
| **The Silkthief** `EL_SILKTHIEF` | Elowen | 3 | 2 | 123 built, 525 built | `HETT` `MOTH_NESTS` | in maps |  |
| **Three Loyal, Three Knots** `EL_THREE_KNOTS` | Elowen | 3 | 1 | 120 built, 126 built, 524 built, 552 built | `ALDRETH` `SHRINE_FORD` `SHRINE_SQUARE` `SHRINE_WOOD` | in maps |  |
| **The Lost Spindle** `ER_C03_1` | Elowen | 3 | 2 | 566 built | `ER_C03_1` `ER_C03_1_LOST` | in maps |  |
| **Herbs for the Pass** `ER_C03_10` | Elowen | 3 | 2 | 563 built | `ER_C03_10` `ER_C03_10_TO` | in maps |  |
| **Greening the Glade** `ER_C03_2` | Elowen | 3 | 2 | 563 built | `ER_C03_2` | in maps |  |
| **Frostbite** `ER_C03_3` | Elowen | 3 | 2 | 579 built | `ER_C03_3` | in maps |  |
| **Pointing North** `ER_C03_4` | Elowen | 3 | 2 | 560 built | `ER_C03_4` | in maps |  |
| **Wool for the Spinners** `ER_C03_5` | Elowen | 3 | 2 | 577 built | `ER_C03_5` `ER_C03_5_TO` | in maps |  |
| **The Lost Horn** `ER_C03_6` | Elowen | 3 | 2 | 579 built | `ER_C03_6` `ER_C03_6_LOST` | in maps |  |
| **Reading the Future** `ER_C03_7` | Elowen | 3 | 2 | 562 built | `ER_C03_7` | in maps |  |
| **A Round Pokémon** `ER_C03_9` | Elowen | 3 | 2 | 578 built | `ER_C03_9` | in maps |  |
| **The Academy Test** `FV_ACADEMY` | Elowen | 3 | 2 | 530 built | `FV_RENZO` | not placed |  |
| **Frost-Dew Cluster** `PD_SNOM_FROSTLOOM` | Elowen | 3 | 1 | 524 built | `TRIAL_PD_SNOM_FROSTLOOM` | in maps |  |
| **Cliff Rescue** `ER_C03_8` | Isenmar | 3 | 2 | 561 built | `ER_C03_8` | in maps |  |
| **The Little Crucible** `AS_LITTLE_CRUCIBLE` | Ashkaar | 4 | 2 | 146 built | `BRAKKA` | in maps |  |
| **Bracken Comes In** `EL_DROVERS_BELL` | Elowen | 4 | 8 | 579 built | `DROVER` `WOLF_DEN` | in maps |  |
| **The Rehearsal** `EL_REHEARSAL` | Elowen | 4 | 2 | 568 built, 573 built | `MAELON` `REHEARSAL_GIRL` `REHEARSAL_LOOP` | in maps |  |
| **The Bandage Tin** `CB_WENLOW_DOCKS` | Isenmar | 4 | 2 | 160 built | `TRIAL_CB_WENLOW_DOCKS` | in maps |  |
| **The Egg Thief of Gullcry** `IS_EGG_THIEF` | Isenmar | 4 | 3 | 561 built | `ASTA` `EGG_LEDGE` | in maps |  |
| **The Oathbound Parcel** `IS_OATH_PARCEL` | Isenmar | 4 | 2 | 168 built, 561 built, 573 built | `BERSI` `INGRITH` `PARCEL_RATTLE` | in maps |  |
| **The Drowned Note** `IS_OCTAVE_DROWNED_NOTE` | Isenmar | 4 | 2 | 160 built, 167 built | `EBB_NOTE` `MILL_WHEEL` `OCTAVE_ARIA` | in maps |  |
| **A Deed for the Skald** `IS_SKALDS_SAGA` | Isenmar | 4 | 2 | 160 built, 168 built | `BERSI` `GORM` | in maps |  |
| **Two Hearths, One Pot** `IS_TWO_HEARTHS` | Isenmar | 4 | 2 | 562 built, 573 built, 576 built | `BRENNA_SIGVALD` `HALVARD` `RIMEWOOD_HIVE` | in maps |  |
| **The Stalled Pod** `PD_WAILMER_TIDE` | Isenmar | 4 | 2 | 160 built | `TRIAL_PD_WAILMER_TIDE` | in maps |  |
| **The Lattice Hums Wrong** `ZE_LATTICE_HUM` | Zenith | 4 | 2 | 160 built, 167 built | `KIOSK_PENNY_EBB` `WHEEL_GUILD` `WHEEL_QUAY` `WHEEL_UPPER` | in maps |  |
| **The Humming Lamp** `EL_LAMP_LENS` | Elowen | 5 | 3 | 106 built | `HESPER` | in maps |  |
| **A Shell to Study** `ER_C05_2` | Elowen | 5 | 4 | 610 built | `ER_C05_2` | in maps |  |
| **Mine Medicine** `ER_C05_6` | Elowen | 5 | 4 | 610 built | `ER_C05_6` | in maps |  |
| **The Names in Holmsby** `IS_EBB_HOLLOW` | Isenmar | 5 | 3 | 580 built, 588 built | `HOLLOW_CORAL` `HOLLOW_STONE` `VEIL_FISHER` | in maps |  |
| **Sunstroke** `ER_C05_1` | Ossaria | 5 | 4 | 214 built | `ER_C05_1` | in maps |  |
| **The Elector's Order** `ER_C05_3` | Ossaria | 5 | 4 | 205 built | `ER_C05_3` `ER_C05_3_TO` | in maps |  |
| **The Lost Keys** `ER_C05_4` | Ossaria | 5 | 4 | 203 built | `ER_C05_4` `ER_C05_4_LOST` | in maps |  |
| **Who Turns Out the Lamps?** `ER_C05_5` | Ossaria | 5 | 4 | 204 built | `ER_C05_5` | in maps |  |
| **The Dragon of the Palace** `ER_C05_7` | Ossaria | 5 | 4 | 205 built | `ER_C05_7` | in maps |  |
| **Water for the Bazaar** `ER_C05_8` | Ossaria | 5 | 4 | 204 built | `ER_C05_8` `ER_C05_8_TO` | in maps |  |
| **Tape & Lens** `CB_ROOK_TAMSIN_1` | Zenith | 5 | 3 | 180 built | `TRIAL_CB_ROOK_TAMSIN_1` | in maps |  |
| **Static Fetch** `PD_DEX_YAMPER_SPARK` | Zenith | 5 | 3 | 180 built | `TRIAL_PD_DEX_YAMPER_SPARK` | in maps |  |
| **The Beauty Contest** `ZE_BEAUTY_CONTEST` | Zenith | 5 | 12 | 194 built |  | designed |  |
| **Customer Support** `ZE_CUSTOMER_SUPPORT` | Zenith | 5 | 12 | 185 built | `DESK_APPROVALS` `DESK_COMPLIANCE` `DESK_RECORDS` `HELPDESK_ROTOM` | in maps |  |
| **The Machine Wants Compliments** `ZE_FIZZBOLT` | Zenith | 5 | 3 | 180 built | `FIZZBOLT_MACHINE` | in maps |  |
| **Off the Beat** `ZE_OCTAVE_OFF_BEAT` | Zenith | 5 | 3 | 180 built, 181 built | `LATTICE_JUNCTION` `OCTAVE_CADENCE` | in maps |  |
| **Product Recall** `ZE_ROTOM_RECALL` | Zenith | 5 | 3 | 180 built, 183 built | `TRIAL_ZE_ROTOM_RECALL` | in maps |  |
| **Shadow of the Canopy** `FV_CANOPY` | Elowen | 6 | 5 | 530 built | `FV_MEI` | not placed |  |
| **Open Mats** `SQ_OPEN_MATS` | Nadir | 6 | 4 | 111 built |  | no events |  |
| **Kevin** `OS_KEVIN` | Ossaria | 6 | 4 | 209 built | `TRIAL_OS_KEVIN` | in maps |  |
| **The Noon Bell** `OS_OCTAVE_NOON_BELL` | Ossaria | 6 | 4 | 606 built | `OCTAVE_SONA` `SUN_DRIFT` | in maps |  |
| **The Riddle Trader** `OS_RIDDLE_CARAVAN` | Ossaria | 6 | 4 | 610 built | `TRIAL_OS_RIDDLE_CARAVAN` | in maps |  |
| **Tomb Freight** `OS_TOMB_FREIGHT` | Ossaria | 6 | 4 | 610 built | `TRIAL_OS_TOMB_FREIGHT` | in maps |  |
| **The Mural Gallery's Missing Letter** `OS_UNOWN_MURALS` | Ossaria | 6 | 5 | 207 built | `TRIAL_OS_UNOWN_MURALS` | in maps |  |
| **Off the Air** `CB_ROOK_TAMSIN_2` | Zenith | 6 | 3 | 180 built | `TRIAL_CB_ROOK_TAMSIN_2` | in maps |  |
| **Tangled Polarity** `PD_MAGNEMITE_OUTAGE` | Zenith | 6 | 3 | 180 built | `TRIAL_PD_MAGNEMITE_OUTAGE` | in maps |  |
| **The Rainproof Awning** `SQ_DEX_AWNING` | Zenith | 6 | 4 | 608 built | `TRIAL_SQ_DEX_AWNING` | in maps |  |
| **Living Lighthouses** `SQ_GRID_AMPHAROS` | Zenith | 6 | 3 | 180 built | `TRIAL_SQ_GRID_AMPHAROS` | in maps |  |
| **Ten Years of Light** `ZE_LOWLIGHT_LAMPS` | Zenith | 6 | 12 | 608 built | `TRIAL_ZE_LOWLIGHT_LAMPS` | in maps |  |
| **The Lost Whistle** `ER_C07_2` | Ashkaar | 7 | 6 | 248 built | `ER_C07_2` `ER_C07_2_LOST` | in maps |  |
| **A Steel Test** `ER_C07_3` | Ashkaar | 7 | 6 | 240 built | `ER_C07_3` | in maps |  |
| **Keep the Wild Ones Out** `ER_C07_4` | Ashkaar | 7 | 6 | 245 built | `ER_C07_4` | in maps |  |
| **A Strong Back** `ER_C07_5` | Ashkaar | 7 | 6 | 248 built | `ER_C07_5` | in maps |  |
| **Papers for Scaldwater** `ER_C07_6` | Ashkaar | 7 | 6 | 243 built | `ER_C07_6` `ER_C07_6_TO` | in maps |  |
| **The Lost Hammer** `ER_C07_7` | Ashkaar | 7 | 6 | 240 built | `ER_C07_7` `ER_C07_7_LOST` | in maps |  |
| **The Ghost on the Wall** `ER_C07_8` | Ashkaar | 7 | 6 | 245 built | `ER_C07_8` | in maps |  |
| **Snakebite** `ER_C07_9` | Ashkaar | 7 | 6 | 652 built | `ER_C07_9` | in maps |  |
| **Salts for the Gate** `ER_C07_1` | Elowen | 7 | 6 | 650 built | `ER_C07_1` `ER_C07_1_TO` | in maps |  |
| **Clean Water** `NA_CLEAN_WATER` | Nadir | 7 | 5 | 630 built | `TRIAL_NA_CLEAN_WATER` | in maps |  |
| **A Five Out of Ten** `NA_NOODLE_SCORE` | Nadir | 7 | 8 | 220 built | `TRIAL_NA_NOODLE_SCORE` | in maps |  |
| **Lamps Out** `NA_OCTAVE_LAMPS_OUT` | Nadir | 7 | 5 | 220 built | `FERRYMAN_MIREFEN` `FERRY_LAMP` `OCTAVE_NOCT` | in maps |  |
| **Two Ghosts in the Sand** `CB_JUNO_KESTREL_2` | Ossaria | 7 | 4 | 200 built | `TRIAL_CB_JUNO_KESTREL_2` | in maps |  |
| **Something in the Sinkholes** `OS_SINKFIELD` | Ossaria | 7 | 5 | 628 built | `TRIAL_OS_SINKFIELD` | in maps |  |
| **The Painted Slab** `PD_RUNERIGUS_SLAB` | Ossaria | 7 | 4 | 200 built | `TRIAL_PD_RUNERIGUS_SLAB` | in maps |  |
| **Adequate Swords** `AS_ADEQUATE_SWORDS` | Ashkaar | 8 | 6 | 240 built, 247 built | `ADEQUATE_OWNER` `ADEQUATE_SIGN` `EXCELLENT_SMITH` `HONEST_COURT` | in maps |  |
| **Afraid of Heights** `AS_AFRAID_OF_HEIGHTS` | Ashkaar | 8 | 8 | 248 built | `TAMM` | in maps |  |
| **Ashes Home** `AS_ASHES` | Ashkaar | 8 | 8 | 650 built | `TRIAL_AS_ASHES` | in maps |  |
| **The Lava-Tube Terror** `AS_DRUDDIGON` | Ashkaar | 8 | 6 | 664 built | `TRIAL_AS_DRUDDIGON` | in maps |  |
| **Too Loud for the Choir** `AS_OCTAVE_TOO_LOUD` | Ashkaar | 8 | 6 | 240 built | `CRUCIBLE_LEGATE` `OCTAVE_FORTE` | in maps |  |
| **Seven Bouts** `AS_SEVEN_BOUTS` | Ashkaar | 8 | 6 | 240 built | `CRUCIBLE_LEGATE` | in maps |  |
| **The Trial of Truth** `AS_TRIAL_OF_TRUTH` | Ashkaar | 8 | 6 | 247 built | `HALDEN` `HERALD_PYKE` | in maps |  |
| **Dragon Burns** `ER_C08_3` | Ashkaar | 8 | 7 | 673 built | `ER_C08_3` | in maps |  |
| **A Living Furnace** `ER_C08_4` | Elowen | 8 | 7 | 635 built | `ER_C08_4` | in maps |  |
| **Hot Soup on the Desk** `CB_CORVIN_WENLOW_1` | Nadir | 8 | 5 | 223 built | `TRIAL_CB_CORVIN_WENLOW_1` | in maps |  |
| **The Gem It Won't Eat** `PD_SABLEYE_WARD` | Nadir | 8 | 5 | 223 built | `TRIAL_PD_SABLEYE_WARD` | in maps |  |
| **The Lost Locket** `ER_C08_1` | Ossaria | 8 | 7 | 663 built | `ER_C08_1` `ER_C08_1_LOST` | in maps |  |
| **Testing the Ore** `ER_C08_2` | Ossaria | 8 | 7 | 662 built | `ER_C08_2` | in maps |  |
| **The Egg Run** `AS_EGG_RUN` | Ashkaar | 9 | 12 | 248 built | `TRIAL_AS_EGG_RUN` | in maps |  |
| **The Heavy Latch** `CB_KAITO_2` | Ashkaar | 9 | 6 | 260 built | `TRIAL_CB_KAITO_2` | in maps |  |
| **Sparring Partner** `ER_C09_1` | Elowen | 9 | 8 | 294 built | `ER_C09_1` | in maps |  |
| **The Sleeping Court** `ER_C09_2` | Elowen | 9 | 8 | 285 built | `ER_C09_2` | in maps |  |
| **Two Lucarios** `NA_GARRET` | Nadir | 9 | 0 | 263 built | `TRIAL_NA_GARRET` | in maps |  |
| **Lamplighter Kids** `NA_LAMPLIGHTER_KIDS` | Nadir | 9 | 7 | 260 built | `TRIAL_NA_LAMPLIGHTER_KIDS` | in maps |  |
| **Pit Ringer** `NA_PIT_RINGER` | Nadir | 9 | 7 | 263 built | `TRIAL_NA_PIT_RINGER` | in maps |  |
| **What the Bride Tree Hears** `EL_EVER_BLOOM` | Elowen | 10 | 8 | 294 built | `TRIAL_EL_EVER_BLOOM` | in maps |  |
| **Gerald** `EL_GERALD` | Elowen | 10 | 8 | 682 built | `TRIAL_EL_GERALD` | in maps |  |
| **The Rootward Wake** `EL_ROOTWARD_WAKE` | Elowen | 10 | 8 | 296 built | `TRIAL_EL_ROOTWARD_WAKE` | in maps |  |
| **The Stolen Scroll** `FV_SCROLL` | Elowen | 10 | 9 | 160 built, 300 built, 530 built, 712 built | `FV_DOCKHAND` `FV_HARU` `FV_KAGE_QUAY` `FV_KAGE_ROAD` `FV_RENZO` | not placed |  |
| **Shocked Sentries** `ER_C10_1` | Isenmar | 10 | 9 | 303 built | `ER_C10_1` | in maps |  |
| **A Leaping Bug** `ER_C10_2` | Isenmar | 10 | 9 | 309 built | `ER_C10_2` | in maps |  |
| **Rations for the Market** `ER_C10_3` | Isenmar | 10 | 9 | 305 built | `ER_C10_3` `ER_C10_3_TO` | in maps |  |
| **The Lost Seal** `ER_C10_4` | Isenmar | 10 | 9 | 300 built | `ER_C10_4` `ER_C10_4_LOST` | in maps |  |
| **Reading the Ice** `ER_C10_5` | Isenmar | 10 | 9 | 300 built | `ER_C10_5` | in maps |  |
| **Lost in the Ice Caves** `ER_C10_6` | Isenmar | 10 | 9 | 314 built | `ER_C10_6` | in maps |  |
| **The Bone-Keeper** `ER_C10_7` | Isenmar | 10 | 9 | 303 built | `ER_C10_7` | in maps |  |
| **Tools for the Market** `ER_C10_8` | Isenmar | 10 | 9 | 305 built | `ER_C10_8` `ER_C10_8_TO` | in maps |  |
| **The Lost Compass** `ER_C10_9` | Isenmar | 10 | 9 | 309 built | `ER_C10_9` `ER_C10_9_LOST` | in maps |  |
| **The Bride Tree's Heart** `EL_BRIDE_TREE_HEART` | Elowen | 11 | 9 | 294 built | `JUNO_BRIDE_TREE` | in maps |  |
| **A Sand-Digger** `ER_C11_1` | Isenmar | 11 | 10 | 730 built | `ER_C11_1` | in maps |  |
| **The Lost Ledger** `ER_C11_3` | Isenmar | 11 | 10 | 922 built | `ER_C11_3` `ER_C11_3_LOST` | in maps |  |
| **Eleven Years at One Hole** `IS_ELEVEN_YEARS` | Isenmar | 11 | 9 | 300 built | `TORSTEIN` | in maps |  |
| **The Harpoon Rite** `IS_HARPOON_RITE` | Isenmar | 11 | 9 | 300 built, 306 built | `HALLA` `OLD_BULL` | in maps |  |
| **The Sinking Quarter** `IS_SINKING_QUARTER` | Isenmar | 11 | 0 | 309 built | `TRIAL_IS_SINKING_QUARTER` | in maps |  |
| **The White Stag** `IS_WHITE_STAG` | Isenmar | 11 | 9 | 710 built | `TRIAL_IS_WHITE_STAG` | in maps |  |
| **The Hearth in the Whiteout** `IS_YUKI_HEARTH` | Isenmar | 11 | 9 | 300 built | `TRIAL_IS_YUKI_HEARTH` | in maps |  |
| **Orders for Skaldfast** `ER_C11_2` | Zenith | 11 | 10 | 324 built | `ER_C11_2` `ER_C11_2_TO` | in maps |  |
| **A Book for the Tribunal** `ER_C12_1` | Antumbra | 12 | 11 | 340 built | `ER_C12_1` `ER_C12_1_TO` | in maps |  |
| **The Lost Gavel** `ER_C12_12` | Antumbra | 12 | 11 | 343 built | `ER_C12_12` `ER_C12_12_LOST` | in maps |  |
| **A Dragon to Sculpt** `ER_C12_13` | Antumbra | 12 | 11 | 346 built | `ER_C12_13` | in maps |  |
| **A Scroll for the Gate** `ER_C12_16` | Antumbra | 12 | 11 | 340 built | `ER_C12_16` `ER_C12_16_TO` | in maps |  |
| **The Lost Lens** `ER_C12_2` | Antumbra | 12 | 11 | 346 built | `ER_C12_2` `ER_C12_2_LOST` | in maps |  |
| **Dark Courtroom** `ER_C12_3` | Antumbra | 12 | 11 | 343 built | `ER_C12_3` | in maps |  |
| **A Dancing Partner** `ER_C12_5` | Antumbra | 12 | 11 | 347 built | `ER_C12_5` | in maps |  |
| **The Dung-Roller** `ER_C12_10` | Elowen | 12 | 11 | 741 built | `ER_C12_10` | in maps |  |
| **Glass Cuts** `ER_C12_14` | Elowen | 12 | 11 | 753 built | `ER_C12_14` | in maps |  |
| **A Punchy Pokémon** `ER_C12_15` | Elowen | 12 | 11 | 750 built | `ER_C12_15` | in maps |  |
| **Shadows in the Wood** `ER_C12_18` | Elowen | 12 | 11 | 752 built | `ER_C12_18` | in maps |  |
| **Hot Work** `ER_C12_4` | Elowen | 12 | 11 | 750 built | `ER_C12_4` | in maps |  |
| **Bait for the Wood** `ER_C12_6` | Elowen | 12 | 11 | 753 built | `ER_C12_6` `ER_C12_6_TO` | in maps |  |
| **The Lost Map** `ER_C12_7` | Elowen | 12 | 11 | 752 built | `ER_C12_7` `ER_C12_7_LOST` | in maps |  |
| **Frozen Lines** `ER_C12_9` | Elowen | 12 | 11 | 741 built | `ER_C12_9` | in maps |  |
| **A Ticket for the Wood** `ER_C12_11` | Zenith | 12 | 11 | 740 built | `ER_C12_11` `ER_C12_11_TO` | in maps |  |
| **The Lost Wrench** `ER_C12_17` | Zenith | 12 | 11 | 740 built | `ER_C12_17` `ER_C12_17_LOST` | in maps |  |
| **A Fighting Chance** `ER_C12_8` | Zenith | 12 | 11 | 740 built | `ER_C12_8` | in maps |  |
| **Cut Loose** `ZE_COURIER` | Zenith | 12 | 10 | 730 built | `TRIAL_ZE_COURIER` | in maps |  |
| **The Echo That Answers First** `AN_ECHO_HALL` | Antumbra | 13 | 12 | 346 built | `TRIAL_AN_ECHO_HALL` | in maps |  |
| **The Still Water** `AN_OCTAVE_STILL_WATER` | Antumbra | 13 | 11 | 742 built | `MERE_CRACK` `OCTAVE_LENTO` | in maps |  |
| **Shadows Fall Upward** `AN_SHADOWS_UP` | Antumbra | 13 | 12 | 760 built | `TRIAL_AN_SHADOWS_UP` | in maps |  |
| **Better Marks** `AN_STUDENT` | Antumbra | 13 | 11 | 344 built | `TRIAL_AN_STUDENT` | in maps |  |
| **It Keeps the Rain In** `AN_UMBRELLA` | Antumbra | 13 | 12 | 743 built | `AN_UMBRELLA` | in maps |  |
| **Five Shadows, One Truth** `FV_SHADOWS` | Elowen | 13 | 12 | 530 built | `FV_HARU` `FV_REN` | not placed |  |
| **Your Other Half** `AN_OTHER_HALF` | Antumbra | 14 | 12 | 753 built | `TRIAL_AN_OTHER_HALF` | in maps |  |
| **Bread for Hindmoor** `ER_C14_14` | Antumbra | 14 | 13 | 790 built | `ER_C14_14` `ER_C14_14_TO` | in maps |  |
| **Voices from the Grave** `ER_C14_16` | Antumbra | 14 | 13 | 380 built | `ER_C14_16` | in maps |  |
| **Stung Diggers** `ER_C14_2` | Antumbra | 14 | 13 | 380 built | `ER_C14_2` | in maps |  |
| **Lilies for the Camp** `ER_C14_4` | Antumbra | 14 | 13 | 380 built | `ER_C14_4` `ER_C14_4_TO` | in maps |  |
| **The Lost Ring** `ER_C14_5` | Antumbra | 14 | 13 | 380 built | `ER_C14_5` `ER_C14_5_LOST` | in maps |  |
| **A Fairy Blessing** `ER_C14_6` | Antumbra | 14 | 13 | 790 built | `ER_C14_6` | in maps |  |
| **Poisoned Moor** `ER_C14_7` | Antumbra | 14 | 13 | 781 built | `ER_C14_7` | in maps |  |
| **Wool for the Road** `ER_C14_9` | Antumbra | 14 | 13 | 781 built | `ER_C14_9` `ER_C14_9_TO` | in maps |  |
| **Something Bigger to Paint** `EL_BRUSH_COMES_HOME` | Elowen | 14 | 12 | 145 built | `FANE` | in maps |  |
| **Bugs in the Bones** `ER_C14_1` | Ossaria | 14 | 13 | 930 built | `ER_C14_1` | in maps |  |
| **The Lost Rope** `ER_C14_10` | Ossaria | 14 | 13 | 780 built | `ER_C14_10` `ER_C14_10_LOST` | in maps |  |
| **Eyes in the Dark** `ER_C14_11` | Ossaria | 14 | 13 | 810 built | `ER_C14_11` | in maps |  |
| **Short on Poké Balls** `ER_C14_12` | Ossaria | 14 | 13 | 810 built | `ER_C14_12` | in maps |  |
| **A Strong Trunk** `ER_C14_13` | Ossaria | 14 | 13 | 780 built | `ER_C14_13` | in maps |  |
| **The Lost Spyglass** `ER_C14_15` | Ossaria | 14 | 13 | 930 built | `ER_C14_15` `ER_C14_15_LOST` | in maps |  |
| **A Healing Fish** `ER_C14_3` | Ossaria | 14 | 13 | 930 built | `ER_C14_3` | in maps |  |
| **A Salty Pokémon** `ER_C14_8` | Ossaria | 14 | 13 | 780 built | `ER_C14_8` | in maps |  |
| **Amber, Again** `OS_AMBER_AGAIN` | Ossaria | 14 | 12 | 209 built | `SAHAR_DIGLAB` | in maps |  |
| **The Bonewright's Rite** `OS_BONEWRIGHT` | Ossaria | 14 | 13 | 360 built | `TRIAL_OS_BONEWRIGHT` | in maps |  |
| **The Ring-Day** `OS_RING_DAY` | Ossaria | 14 | 13 | 363 built | `BASTIAN_LAMPROOM` | in maps |  |
| **Where the Well Went** `OS_UNDERSANDS` | Ossaria | 14 | 12 | 783 built | `TRIAL_OS_UNDERSANDS` | in maps |  |
| **The Unquiet Elector** `OS_UNQUIET_ELECTOR` | Ossaria | 14 | 12 | 770 built | `TRIAL_OS_UNQUIET_ELECTOR` | in maps |  |
| **Ruin Contract: Resonant Wedges** `RUIN_CT_SEAM_CHARGES` | Ossaria | 14 | 0 | 360 built | `TRIAL_RUIN_CT_SEAM_CHARGES` | in maps |  |
| **Behind the Glass** `AN_BEHIND_THE_GLASS` | Antumbra | 15 | 14 | 347 built | `TRIAL_AN_BEHIND_THE_GLASS` | in maps |  |
| **Nine Hundred and Ninety-Nine** `AN_GIMMIGHOUL_COINS` | Antumbra | 15 | 13 | 380 built | `AN_GIMMIGHOUL_COINS` | in maps |  |
| **Patching Up** `ER_C15_1` | Antumbra | 15 | 14 | 800 built | `ER_C15_1` | in maps |  |
| **Road Wounds** `ER_C15_6` | Antumbra | 15 | 14 | 800 built | `ER_C15_6` | in maps |  |
| **The Lost Beads** `ER_C15_9` | Antumbra | 15 | 14 | 800 built | `ER_C15_9` `ER_C15_9_LOST` | in maps |  |
| **Ruin Contract: Silence the Outer Chapels** `RUIN_CT_DEAD_BELLS` | Antumbra | 15 | 0 | 380 built | `TRIAL_RUIN_CT_DEAD_BELLS` | in maps |  |
| **Blacksmith's Pride** `AS_BLACKSMITHS_PRIDE` | Ashkaar | 15 | 13 | 223 built, 244 built | `BRANN_HEARTHGUILD` `WENLOW_INFIRMARY` | in maps |  |
| **A Straight Runner** `ER_C15_2` | Elowen | 15 | 14 | 801 built | `ER_C15_2` | in maps |  |
| **The Lost Bell** `ER_C15_4` | Elowen | 15 | 14 | 801 built | `ER_C15_4` `ER_C15_4_LOST` | in maps |  |
| **A Young Dragon** `ER_C15_7` | Elowen | 15 | 14 | 801 built | `ER_C15_7` | in maps |  |
| **The Saga of the Glass Dunes** `IS_SAGA_OF_THE_ICE` | Isenmar | 15 | 13 | 921 built | `TRIAL_IS_SAGA_OF_THE_ICE` | in maps |  |
| **A Fiery Test** `ER_C15_10` | Zenith | 15 | 14 | 400 built | `ER_C15_10` | in maps |  |
| **A Clock for the Road** `ER_C15_3` | Zenith | 15 | 14 | 400 built | `ER_C15_3` `ER_C15_3_TO` | in maps |  |
| **Messages by Air** `ER_C15_5` | Zenith | 15 | 14 | 400 built | `ER_C15_5` | in maps |  |
| **Gears for the Mesa** `ER_C15_8` | Zenith | 15 | 14 | 400 built | `ER_C15_8` `ER_C15_8_TO` | in maps |  |
| **The Doll Who Waited** `EL_DOLL_WHO_WAITED` | Elowen | 16 | 14 | 546 built, 547 built | `ATTIC_DOLL` `DOLL_BUTTON` | in maps |  |
| **Red Steel** `ER_C16_1` | Nadir | 16 | 15 | 423 built | `ER_C16_1` | in maps |  |
| **The Lift Strike** `NA_LIFT_STRIKE` | Nadir | 16 | 14 | 830 built | `TRIAL_NA_LIFT_STRIKE` | in maps |  |
| **Ruin Contract: Cross-Wire the Lattice** `RUIN_CT_GRID_LEAK` | Zenith | 16 | 0 | 400 built | `TRIAL_RUIN_CT_GRID_LEAK` | in maps |  |
| **The Laureate's Prize** `ZE_LAUREATE` | Zenith | 16 | 14 | 194 built | `TRIAL_ZE_LAUREATE` | in maps |  |
| **Return to Sender** `ZE_RETURN_TO_SENDER` | Zenith | 16 | 14 | 320 built, 323 built, 324 built, 325 built | `DEAD_LETTER_DOOR` `GALE_POSTMASTER` | in maps |  |
| **The Forge Remembers** `AS_FORGE_REMEMBERS` | Ashkaar | 17 | 15 | 244 built | `BRANN_HEARTHGUILD` | in maps |  |
| **Old Cinder** `AS_OLD_CINDER` | Ashkaar | 17 | 15 | 248 built | `OLD_CINDER` `ROOST_KEEPER` | in maps |  |
| **Pink as Gorebyss** `ER_C17_10` | Elowen | 17 | 16 | 440 built | `ER_C17_10` | in maps |  |
| **Moth-Silk Thread** `ER_C17_11` | Elowen | 17 | 16 | 850 built | `ER_C17_11` `ER_C17_11_TO` | in maps |  |
| **The Lost Axe** `ER_C17_2` | Elowen | 17 | 16 | 841 built | `ER_C17_2` `ER_C17_2_LOST` | in maps |  |
| **One Last Word** `ER_C17_3` | Elowen | 17 | 16 | 841 built | `ER_C17_3` | in maps |  |
| **A Strong Arm** `ER_C17_5` | Elowen | 17 | 16 | 840 built | `ER_C17_5` | in maps |  |
| **Bread for Gloaming** `ER_C17_6` | Elowen | 17 | 16 | 850 built | `ER_C17_6` `ER_C17_6_TO` | in maps |  |
| **Green in the Dark** `ER_C17_8` | Elowen | 17 | 16 | 840 built | `ER_C17_8` | in maps |  |
| **Lost in the Roots** `ER_C17_9` | Elowen | 17 | 16 | 841 built | `ER_C17_9` | in maps |  |
| **The Humming Heartstone** `FV_STONE` | Elowen | 17 | 16 | 530 built | `FV_HARU` | not placed |  |
| **Lamp Oil** `ER_C17_1` | Nadir | 17 | 16 | 852 built | `ER_C17_1` `ER_C17_1_TO` | in maps |  |
| **Out of Great Balls** `ER_C17_4` | Nadir | 17 | 16 | 852 built | `ER_C17_4` | in maps |  |
| **The Lost Journal** `ER_C17_7` | Nadir | 17 | 16 | 852 built | `ER_C17_7` `ER_C17_7_LOST` | in maps |  |
| **Mother Gutter's Ledger** `NA_GUTTER_DEBTS` | Nadir | 17 | 15 | 423 built |  | in maps (map script) |  |
| **Dogs of the Moon Market** `NA_MOON_MARKET_DOGS` | Nadir | 17 | 15 | 423 built | `KENNEL_CAGE` `OTTOLINE_MOON_MARKET` | in maps |  |
| **The Tyrant's Heart** `OS_TYRANT_HEART` | Ossaria | 17 | 15 | 360 built, 773 built | `NASRIN_CRAGHOLM` `THIRD_VERTEBRA` | in maps |  |
| **Dreamwalker** `AN_SHIV` | Antumbra | 18 | 17 | 440 built | `TRIAL_AN_SHIV` | in maps |  |
| **The Brazier Writ** `AS_BRAZIER_WRIT` | Ashkaar | 18 | 16 | 240 built | `CRUCIBLE_LEGATE` | in maps |  |
| **Seeds for Wyrmrest** `ER_C18_2` | Ashkaar | 18 | 17 | 460 built | `ER_C18_2` | in maps |  |
| **Encore** `EL_ENCORE` | Elowen | 18 | 16 | 154 built | `DORIAN_ENCORE` | in maps |  |
| **The Old Pincer** `EL_OLD_PINCER` | Elowen | 18 | 16 | 526 built, 703 built | `OLD_PINCER` `WOODWARD_PINCER` | in maps |  |
| **The Twilight Cloister** `EL_TWILIGHT_CLOISTER` | Elowen | 18 | 16 | 440 built | `ABBESS` | in maps |  |
| **The Lost Banner** `ER_C18_1` | Elowen | 18 | 17 | 870 built | `ER_C18_1` `ER_C18_1_LOST` | in maps |  |
| **The Leaf Crown** `FV_CROWN` | Elowen | 18 | 17 | 530 built | `FV_HARU` | not placed |  |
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
| **The Smile Behind the Glass** `AN_SMILE_BEHIND_GLASS` | Antumbra | 21 | 18 | 346 built | `SAFFI_SPECULUM` `THIRD_PANE` | in maps |  |
| **Hand of the Accord** `CR_ACCORD_CHAMPIONS` | Crownhaven | 21 | 0 | 496 built | `TRIAL_CR_ACCORD_CHAMPIONS` | in maps |  |
| **Bedside Manner** `NA_BEDSIDE_MANNER` | Nadir | 21 | 18 | 223 built | `CORVIN_INFIRMARY` `WARD_BED` `WENLOW_INFIRMARY` | in maps |  |
| **The Meteor Champion** `CR_LIN` | Crownhaven | 22 | 0 | 100 built, 105 built | `TRIAL_CR_LIN` | in maps |  |
| **Ruin Post-Game: The Unimprinted Remnant** `RUIN_CT_VEIL_REMNANT` | Crownhaven | 22 | 0 | 483 built | `TRIAL_RUIN_CT_VEIL_REMNANT` | in maps |  |
| **The 18-Plate Convergence** `PG_ARCEUS` | Postgame | 22 | 0 | 491 built | `TRIAL_PG_ARCEUS` | in maps |  |
| **Echoes of Distant Worlds** `PG_BOX_LEGENDS` | Postgame | 22 | 0 | 493 built | `TRIAL_PG_BOX_LEGENDS` | in maps |  |
| **Crown of the Hoarwood** `PG_CALYREX` | Postgame | 22 | 0 | 306 built, 701 built, 760 built | `ANJA_TALLY` `PG_GLASTRIER_GROUND` `PG_HARVEST_KING` `PG_SPECTRIER_GROUND` | in maps |  |
| **The Living Atlas** `PG_CHAIN_ATLAS` | Postgame | 22 | 0 | 970 built |  | no events |  |
| **The Seven Hearths** `PG_CHAIN_HEARTHS` | Postgame | 22 | 0 | 140 built |  | no events |  |
| **The Unfiled Ledger** `PG_CHAIN_LEDGER` | Postgame | 22 | 0 | 973 built |  | no events |  |
| **The Quiet Vigil** `PG_CHAIN_VIGIL` | Postgame | 22 | 0 | 970 built |  | no events |  |
| **Episode 1: The Open Harbor** `PG_EP1` | Postgame | 22 | 0 | 491 built |  | no events |  |
| **Episode 2: Braille & Mirrors** `PG_EP2` | Postgame | 22 | 0 | 788 built |  | no events |  |
| **Episode 3: Null & Iron Scrolls** `PG_EP3` | Postgame | 22 | 0 | 699 built |  | no events |  |
| **Episode 4: Wings Over Hallow Strait** `PG_EP4` | Postgame | 22 | 0 | 900 built |  | no events |  |
| **Episode 5: Canopy & Moon** `PG_EP5` | Postgame | 22 | 0 | 768 built |  | no events |  |
| **Episode 6: Tempest & Ember** `PG_EP6` | Postgame | 22 | 0 | 742 built |  | no events |  |
| **Episode 7: Truth, Ideals & Starfall** `PG_EP7` | Postgame | 22 | 0 | 973 built |  | no events |  |
| **Episode 8: The Unfiled Vault** `PG_EP8` | Postgame | 22 | 0 | 491 built |  | no events |  |
| **Episode 9: The Nineteenth Dais** `PG_EP9` | Postgame | 22 | 0 | 491 built |  | no events |  |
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
| `BOX_C01_DIA_2` Kricketot | gift | 1 | 0 | 521 built |  | rank reward |
| `BOX_C01_TOG_1` Dudunsparce | gift | 1 | 0 | 155 built |  | rank reward |
| `EL_NICKIT` Nickit | battle | 1 | 0 | 103 built | `EL_TART_THIEF` | in maps |
| `EL_SCARECROW_SPAR` Sudowoodo | battle | 1 | 0 | 521 built | `EL_SCARECROW` | in maps |
| `EL_TANDEMAUS` Tandemaus | gift | 1 | 8 | 100 built | `EL_STOWAWAYS` | in maps |
| `EL_UNDERSTUDY` Eevee | gift | 1 | 12 | 150 built |  | rank reward |
| `EW_C01_EGG_1` Lillipup | egg | 1 | 0 | 146 built |  | rank reward |
| `EW_C01_EGG_2` Meowth | egg | 1 | 0 | 140 built |  | rank reward |
| `EW_C01_GIFT_1` Bidoof | gift | 1 | 0 | 140 built |  | rank reward |
| `EW_C01_GIFT_2` Buneary | gift | 1 | 0 | 147 built |  | rank reward |
| `EW_C01_GIFT_3` Castform | gift | 1 | 0 | 146 built |  | rank reward |
| `EW_C01_GIFT_4` Dunsparce | gift | 1 | 0 | 100 built |  | rank reward |
| `EW_C01_GIFT_5` Fidough | gift | 1 | 0 | 147 built |  | rank reward |
| `EW_C01_STATIC_1` Kricketune | battle | 1 | 0 | 521 built |  | rank reward |
| `EW_C01_STATIC_2` Ariados | battle | 1 | 0 | 528 built |  | rank reward |
| `EW_C01_STATIC_3` Beedrill | battle | 1 | 0 | 527 built |  | rank reward |
| `EW_C01_TRADE_1` Glameow | trade | 1 | 0 | 100 built |  | rank reward |
| `EW_C01_TRADE_2` Lechonk | trade | 1 | 0 | 140 built |  | rank reward |
| `PD_MANKEY` Mankey | gift | 1 | 8 | 521 built |  | rank reward |
| `RB_FERRY_PANPOUR` Panpour | gift | 1 | 0 | 520 built |  | rank reward |
| `RB_SALTINGS_ZANGOOSE` Zangoose | battle | 1 | 0 | 541 built |  | rank reward |
| `BOX_C02_DIA_2` Chingling | gift | 2 | 1 | 524 built |  | rank reward |
| `BOX_C02_SEQ_3` Audino | gift | 2 | 1 | 544 built |  | rank reward |
| `BOX_C02_TOG_1` Wyrdeer | gift | 2 | 1 | 541 built |  | rank reward |
| `EL_GLASS_PONYTA` Ponyta (form 1) | battle | 2 | 1 | 522 built | `EL_GLASS_FOAL` | in maps |
| `EL_KECLEON` Kecleon | battle | 2 | 0 | 145 built | `EL_LANTERNS` | in maps |
| `EL_RALTS` Ralts | gift | 2 | 12 | 146 built | `EL_SOUND_OF_SALTMERE` | in maps |
| `EL_SANDYGAST` Sandygast | boss | 2 | 1 | 528 built | `EL_SAND_CROWN` | in maps |
| `EL_SINISTEA` Sinistea | gift | 2 | 12 | 547 built |  | rank reward |
| `EL_TIDE_CLOBBOPUS` Clobbopus | battle | 2 | 1 | 527 built | `EL_TIDE_POOL_FEUD` | in maps |
| `EL_TIDE_CRABRAWLER` Crabrawler | battle | 2 | 1 | 527 built | `EL_TIDE_POOL_FEUD` | in maps |
| `EL_TIMBURR` Timburr | gift | 2 | 12 | 100 built | `EL_LAST_PLANK` | in maps |
| `EW_C02_EGG_1` Yungoos | egg | 2 | 1 | 540 built |  | rank reward |
| `EW_C02_EGG_2` Buizel | egg | 2 | 1 | 552 built |  | rank reward |
| `EW_C02_EGG_3` Cufant | egg | 2 | 1 | 120 built |  | rank reward |
| `EW_C02_GIFT_1` Mawile | gift | 2 | 1 | 120 built |  | rank reward |
| `EW_C02_GIFT_2` Milcery | gift | 2 | 1 | 120 built |  | rank reward |
| `EW_C02_GIFT_3` Patrat | gift | 2 | 1 | 120 built |  | rank reward |
| `EW_C02_GIFT_4` Rattata | gift | 2 | 1 | 541 built |  | rank reward |
| `EW_C02_GIFT_5` Rellor | gift | 2 | 1 | 552 built |  | rank reward |
| `EW_C02_GIFT_6` Sentret | gift | 2 | 1 | 540 built |  | rank reward |
| `EW_C02_GIFT_7` Shroodle | gift | 2 | 1 | 540 built |  | rank reward |
| `EW_C02_STATIC_1` Bibarel | battle | 2 | 1 | 529 built |  | rank reward |
| `EW_C02_STATIC_2` Delcatty | battle | 2 | 1 | 546 built |  | rank reward |
| `EW_C02_STATIC_3` Furret | battle | 2 | 1 | 544 built |  | rank reward |
| `EW_C02_STATIC_4` Girafarig | battle | 2 | 1 | 524 built |  | rank reward |
| `EW_C02_TRADE_1` Skwovet | trade | 2 | 1 | 541 built |  | rank reward |
| `EW_C02_TRADE_2` Spinda | trade | 2 | 1 | 552 built |  | rank reward |
| `EW_C02_TRADE_3` Wooloo | trade | 2 | 1 | 541 built |  | rank reward |
| `RB_BRIARWICK_IGGLYBUFF` Igglybuff | gift | 2 | 1 | 120 built |  | rank reward |
| `RB_FORD_LICKITUNG` Lickitung | battle | 2 | 1 | 552 built |  | rank reward |
| `BOX_C03_DIA_2` Hoothoot | gift | 3 | 2 | 560 built |  | rank reward |
| `BOX_C03_TOG_1` Anorith | gift | 3 | 2 | 562 built |  | rank reward |
| `EL_HERACROSS` Heracross | battle | 3 | 2 | 524 built | `EL_HORN_AND_PINCER` | in maps |
| `EL_JOLTIK` Joltik | gift | 3 | 8 | 548 built | `EL_MATRIARCH_HUM` | in maps |
| `EL_PINSIR` Pinsir | battle | 3 | 2 | 524 built | `EL_HORN_AND_PINCER` | in maps |
| `EL_SPIDOPS` Spidops | boss | 3 | 2 | 525 built | `EL_SILKTHIEF` | in maps |
| `EW_C03_EGG_1` Psyduck | egg | 3 | 2 | 160 built |  | rank reward |
| `EW_C03_EGG_2` Surskit | egg | 3 | 2 | 562 built |  | rank reward |
| `EW_C03_GIFT_1` Clamperl | gift | 3 | 2 | 160 built |  | rank reward |
| `EW_C03_GIFT_2` Chatot | gift | 3 | 2 | 560 built |  | rank reward |
| `EW_C03_GIFT_3` Combee | gift | 3 | 2 | 570 built |  | rank reward |
| `EW_C03_GIFT_4` Delibird | gift | 3 | 2 | 167 built |  | rank reward |
| `EW_C03_GIFT_5` Pidgey | gift | 3 | 2 | 566 built |  | rank reward |
| `EW_C03_GIFT_6` Finneon | gift | 3 | 2 | 160 built |  | rank reward |
| `EW_C03_GIFT_7` Pidove | gift | 3 | 2 | 570 built |  | rank reward |
| `EW_C03_GIFT_8` Wurmple | gift | 3 | 2 | 563 built |  | rank reward |
| `EW_C03_STATIC_1` Ledian | battle | 3 | 2 | 525 built |  | rank reward |
| `EW_C03_STATIC_2` Noctowl | battle | 3 | 2 | 561 built |  | rank reward |
| `EW_C03_STATIC_3` Swoobat | battle | 3 | 2 | 578 built |  | rank reward |
| `EW_C03_STATIC_4` Pyukumuku | battle | 3 | 2 | 564 built |  | rank reward |
| `EW_C03_STATIC_5` Wugtrio | battle | 3 | 2 | 565 built |  | rank reward |
| `EW_C03_TRADE_1` Krabby | trade | 3 | 2 | 167 built |  | rank reward |
| `EW_C03_TRADE_2` Pikipek | trade | 3 | 2 | 579 built |  | rank reward |
| `EW_C03_TRADE_3` Luvdisc | trade | 3 | 2 | 167 built |  | rank reward |
| `EW_C03_TRADE_4` Squawkabilly | trade | 3 | 2 | 570 built |  | rank reward |
| `PD_SNOM` Snom | gift | 3 | 1 | 524 built |  | rank reward |
| `RB_GULLCRY_WATTREL` Wattrel | gift | 3 | 3 | 561 built |  | rank reward |
| `RB_POACHED_GOLDEEN` Goldeen (form 1) | gift | 3 | 2 | 167 built |  | rank reward |
| `AS_LITLEO` Litleo | boss | 4 | 2 | 146 built | `AS_LITTLE_CRUCIBLE` | in maps |
| `BOX_C04_DIA_2` Shieldon | gift | 4 | 3 | 181 built |  | rank reward |
| `BOX_C04_TOG_1` Ledyba | gift | 4 | 3 | 585 built |  | rank reward |
| `EL_DITTO` Ditto | battle | 4 | 2 | 568 built | `EL_REHEARSAL` | in maps |
| `EL_GREAVARD` Greavard | battle | 4 | 8 | 579 built | `EL_DROVERS_BELL` | in maps |
| `EL_SUDOWOODO` Sudowoodo | battle | 4 | 2 | 521 built | `EL_SCARECROW` | in maps |
| `EL_WATTREL` Wattrel | gift | 4 | 3 | 160 built | `EL_MASTER_OF_NOTHING` | in maps |
| `EW_C04_GIFT_1` Blitzle | gift | 4 | 3 | 194 built |  | rank reward |
| `IS_BOMBIRDIER` Bombirdier | boss | 4 | 3 | 561 built | `IS_EGG_THIEF` | in maps |
| `IS_SNOM` Snom | gift | 4 | 2 | 160 built | `IS_OATH_PARCEL` | in maps |
| `PD_WAILMER` Wailmer | gift | 4 | 2 | 160 built |  | rank reward |
| `RB_CHEER_MINUN` Minun | gift | 4 | 3 | 180 built |  | rank reward |
| `RB_CHEER_PLUSLE` Plusle | gift | 4 | 3 | 180 built |  | rank reward |
| `RB_CONCOURSE_ESPURR` Espurr | battle | 4 | 3 | 180 built |  | rank reward |
| `ZE_CHARCADET` Charcadet | gift | 4 | 12 | 106 built | `ZE_FORM_7B` | in maps |
| `BOX_C05_DIA_2` Baltoy | gift | 5 | 4 | 204 built |  | rank reward |
| `BOX_C05_SEQ_3` Barboach | gift | 5 | 4 | 205 built |  | rank reward |
| `BOX_C05_TOG_1` Archen | gift | 5 | 4 | 601 built |  | rank reward |
| `EW_C05_GIFT_1` Sandshrew | gift | 5 | 4 | 204 built |  | rank reward |
| `EW_C05_GIFT_2` Smoochum | gift | 5 | 4 | 203 built |  | rank reward |
| `EW_C05_GIFT_3` Chewtle | gift | 5 | 4 | 205 built |  | rank reward |
| `EW_C05_STATIC_1` Accelgor | battle | 5 | 4 | 603 built |  | rank reward |
| `EW_C05_STATIC_2` Sunflora | battle | 5 | 4 | 604 built |  | rank reward |
| `EW_C05_STATIC_3` Claydol | battle | 5 | 4 | 612 built |  | rank reward |
| `EW_C05_TRADE_1` Clauncher | trade | 5 | 4 | 200 built |  | rank reward |
| `EW_C05_TRADE_2` Cutiefly | trade | 5 | 4 | 610 built |  | rank reward |
| `IS_CORSOLA` Corsola (form 1) | battle | 5 | 3 | 588 built | `IS_EBB_HOLLOW` | in maps |
| `RB_BAZAAR_PANSAGE` Pansage | gift | 5 | 4 | 200 built |  | rank reward |
| `RB_FLATS_DROWZEE` Drowzee | battle | 5 | 4 | 613 built |  | rank reward |
| `ZE_BEAUTY_FEEBAS` Feebas | gift | 5 | 12 | (rank reward) | `ZE_BEAUTY_CONTEST` | designed |
| `ZE_PORYGON` Porygon | gift | 5 | 12 | 185 built | `ZE_CUSTOMER_SUPPORT` | in maps |
| `BOX_C06_DIA_2` Drifloon | gift | 6 | 5 | 620 built |  | rank reward |
| `BOX_C06_RID_4` Sunkern | gift | 6 | 5 | 634 built |  | rank reward |
| `BOX_C06_SEQ_3` Murkrow | gift | 6 | 5 | 630 built |  | rank reward |
| `BOX_C06_TOG_1` Kleavor | gift | 6 | 5 | 632 built |  | rank reward |
| `EW_C06_GIFT_1` Farfetchd | gift | 6 | 5 | 630 built |  | rank reward |
| `EW_C06_GIFT_2` Oddish | gift | 6 | 5 | 220 built |  | rank reward |
| `EW_C06_STATIC_1` Drifblim | battle | 6 | 5 | 633 built |  | rank reward |
| `EW_C06_STATIC_2` Flygon | battle | 6 | 5 | 632 built |  | rank reward |
| `EW_C06_TRADE_1` Electrike | trade | 6 | 5 | 220 built |  | rank reward |
| `EW_C06_TRADE_2` Minccino | trade | 6 | 5 | 630 built |  | rank reward |
| `OS_CARBINK` Carbink | gift | 6 |  | 209 built | `OS_KEVIN` | in maps |
| `OS_TRAPINCH` Trapinch | gift | 6 |  | 610 built | `OS_RIDDLE_CARAVAN` | in maps |
| `RB_GUTTERFALL_PINCURCHIN` Pincurchin | battle | 6 | 5 | 633 built |  | rank reward |
| `RB_MIREFEN_PACHIRISU` Pachirisu | gift | 6 | 5 | 220 built |  | rank reward |
| `ZE_DEX_PICHU` Pichu | gift | 6 |  | 608 built | `ZE_LOWLIGHT_LAMPS` | in maps |
| `BOX_C07_DIA_2` Cranidos | gift | 7 | 6 | 640 built |  | rank reward |
| `BOX_C07_RID_4` Tirtouga | gift | 7 | 6 | 245 built |  | rank reward |
| `BOX_C07_SEQ_3` Ducklett | gift | 7 | 6 | 652 built |  | rank reward |
| `BOX_C07_TOG_1` Amaura | gift | 7 | 6 | 645 built |  | rank reward |
| `EW_C07_GIFT_1` Klink | gift | 7 | 6 | 249 built |  | rank reward |
| `EW_C07_GIFT_2` Rufflet | gift | 7 | 6 | 650 built |  | rank reward |
| `EW_C07_GIFT_3` Mantyke | gift | 7 | 6 | 243 built |  | rank reward |
| `EW_C07_STATIC_1` Honchkrow | battle | 7 | 6 | 644 built |  | rank reward |
| `EW_C07_STATIC_2` Swanna | battle | 7 | 6 | 645 built |  | rank reward |
| `EW_C07_STATIC_3` Salazzle | battle | 7 | 6 | 640 built |  | rank reward |
| `EW_C07_TRADE_1` Tympole | trade | 7 | 6 | 248 built |  | rank reward |
| `EW_C07_TRADE_2` Tynamo | trade | 7 | 6 | 245 built |  | rank reward |
| `EW_C07_TRADE_3` Vanillite | trade | 7 | 6 | 240 built |  | rank reward |
| `NA_GRIMER` Grimer (form 1) | gift | 7 |  | 220 built | `NA_NOODLE_SCORE` | in maps |
| `OS_STUNFISK` Stunfisk (form 1) | boss | 7 |  | 628 built | `OS_SINKFIELD` | in maps |
| `PD_GALAR_YAMASK` Yamask (form 1) | gift | 7 | 4 | 200 built |  | rank reward |
| `RB_FORGE_ELGYEM` Elgyem | gift | 7 | 6 | 240 built |  | rank reward |
| `RB_SALLOW_SLAKOTH` Slakoth | battle | 7 | 6 | 641 built |  | rank reward |
| `AS_DRUDDIGON` Druddigon | boss | 8 |  | 664 built | `AS_DRUDDIGON` | in maps |
| `AS_HOUNDOUR` Houndour | gift | 8 |  | 650 built | `AS_ASHES` | in maps |
| `AS_NOIBAT` Noibat | gift | 8 |  | 248 built | `AS_AFRAID_OF_HEIGHTS` | in maps |
| `AS_RANK_DEINO` Deino | egg | 8 | 12 | (rank reward) |  | rank reward |
| `BOX_C08_DIA_2` Woobat | gift | 8 | 7 | 661 built |  | rank reward |
| `BOX_C08_DIA_9` Dwebble | gift | 8 | 7 | 670 built |  | rank reward |
| `BOX_C08_LEV_7` Binacle | gift | 8 | 7 | 663 built |  | rank reward |
| `BOX_C08_LOG_5` Salandit | gift | 8 | 7 | 660 built |  | rank reward |
| `BOX_C08_RID_4` Meditite | gift | 8 | 7 | 668 built |  | rank reward |
| `BOX_C08_SEQ_3` Magby | gift | 8 | 7 | 673 built |  | rank reward |
| `BOX_C08_SWA_6` Sawk | gift | 8 | 7 | 664 built |  | rank reward |
| `BOX_C08_TOG_1` Tropius | gift | 8 | 7 | 260 built |  | rank reward |
| `BOX_C08_TOG_8` Stufful | gift | 8 | 7 | 666 built |  | rank reward |
| `EW_C08_GIFT_1` Whismur | gift | 8 | 7 | 670 built |  | rank reward |
| `EW_C08_GIFT_2` Wimpod | gift | 8 | 7 | 260 built |  | rank reward |
| `EW_C08_GIFT_3` Bellsprout | gift | 8 | 7 | 260 built |  | rank reward |
| `EW_C08_GIFT_4` Cubone | gift | 8 | 7 | 670 built |  | rank reward |
| `EW_C08_GIFT_5` Geodude | gift | 8 | 7 | 670 built |  | rank reward |
| `EW_C08_STATIC_1` Bewear | battle | 8 | 7 | 665 built |  | rank reward |
| `EW_C08_STATIC_2` Medicham | battle | 8 | 7 | 673 built |  | rank reward |
| `EW_C08_STATIC_3` Bellossom | battle | 8 | 7 | 635 built |  | rank reward |
| `EW_C08_STATIC_4` Sirfetchd | battle | 8 | 7 | 660 built |  | rank reward |
| `EW_C08_STATIC_5` Camerupt | battle | 8 | 7 | 668 built |  | rank reward |
| `EW_C08_TRADE_1` Ekans | trade | 8 | 7 | 260 built |  | rank reward |
| `EW_C08_TRADE_2` Golett | trade | 8 | 7 | 663 built |  | rank reward |
| `EW_C08_TRADE_3` Klawf | trade | 8 | 7 | 662 built |  | rank reward |
| `EW_C08_TRADE_4` Applin | trade | 8 | 7 | 661 built |  | rank reward |
| `RB_IRONREACH_DEDENNE` Dedenne | gift | 8 | 7 | 260 built |  | rank reward |
| `RB_OREBRIDGE_INKAY` Inkay | battle | 8 | 7 | 635 built |  | rank reward |
| `AS_AXEW_EGG` Axew | egg | 9 |  | 248 built | `AS_EGG_RUN` | in maps |
| `BOX_C09_DIA_2` Lileep | gift | 9 | 8 | 285 built |  | rank reward |
| `BOX_C09_TOG_1` Dipplin | gift | 9 | 8 | 280 built |  | rank reward |
| `EW_C09_GIFT_1` Karrablast | gift | 9 | 8 | 283 built |  | rank reward |
| `EW_C09_STATIC_1` Escavalier | battle | 9 | 8 | 680 built |  | rank reward |
| `NA_FALINKS` Falinks | boss | 9 |  | 263 built | `NA_PIT_RINGER` | in maps |
| `NA_SUMP_SABLEYE` Sableye | battle | 9 |  | 260 built | `NA_LAMPLIGHTER_KIDS` | in maps |
| `RB_ROOTDEEP_MUNNA` Munna | battle | 9 | 8 | 680 built |  | rank reward |
| `RB_VERDANCE_DARUMAKA` Darumaka | gift | 9 | 8 | 280 built |  | rank reward |
| `BOX_C10_DIA_2` Tyrunt | gift | 10 | 9 | 710 built |  | rank reward |
| `BOX_C10_SEQ_3` Bruxish | gift | 10 | 9 | 305 built |  | rank reward |
| `BOX_C10_TOG_1` Natu | gift | 10 | 9 | 703 built |  | rank reward |
| `EL_EVER_BLOOM` Floette (form 4) | gift | 10 |  | 294 built | `EL_EVER_BLOOM` | in maps |
| `EL_GERALD` Scatterbug | gift | 10 |  | 682 built | `EL_GERALD` | in maps |
| `EL_RANK_COMFEY` Comfey | gift | 10 |  | (rank reward) |  | rank reward |
| `EW_C10_GIFT_1` Miltank | gift | 10 | 9 | 710 built |  | rank reward |
| `EW_C10_GIFT_2` Corphish | gift | 10 | 9 | 300 built |  | rank reward |
| `EW_C10_GIFT_3` Kabuto | gift | 10 | 9 | 304 built |  | rank reward |
| `EW_C10_GIFT_4` Omanyte | gift | 10 | 9 | 303 built |  | rank reward |
| `EW_C10_GIFT_5` Qwilfish | gift | 10 | 9 | 309 built |  | rank reward |
| `EW_C10_STATIC_1` Ambipom | battle | 10 | 9 | 703 built |  | rank reward |
| `EW_C10_STATIC_2` Araquanid | battle | 10 | 9 | 700 built |  | rank reward |
| `EW_C10_STATIC_3` Crawdaunt | battle | 10 | 9 | 705 built |  | rank reward |
| `EW_C10_STATIC_4` Kabutops | battle | 10 | 9 | 704 built |  | rank reward |
| `EW_C10_TRADE_1` Skrelp | trade | 10 | 9 | 305 built |  | rank reward |
| `EW_C10_TRADE_2` Makuhita | trade | 10 | 9 | 314 built |  | rank reward |
| `EW_C10_TRADE_3` Nidoranfe | trade | 10 | 9 | 314 built |  | rank reward |
| `EW_C10_TRADE_4` Nymble | trade | 10 | 9 | 710 built |  | rank reward |
| `RB_WHALEBONE_ARCTOVISH` Arctovish | battle | 10 | 9 | 712 built |  | rank reward |
| `BOX_C11_DIA_2` Aron | gift | 11 | 10 | 926 built |  | rank reward |
| `BOX_C11_TOG_1` Roggenrola | gift | 11 | 10 | 921 built |  | rank reward |
| `EW_C11_GIFT_1` Onix | gift | 11 | 10 | 924 built |  | rank reward |
| `EW_C11_GIFT_2` Rotom | gift | 11 | 10 | 320 built |  | rank reward |
| `EW_C11_STATIC_1` Omastar | battle | 11 | 10 | 721 built |  | rank reward |
| `EW_C11_STATIC_2` Barbaracle | battle | 11 | 10 | 728 built |  | rank reward |
| `EW_C11_TRADE_1` Tinkatink | trade | 11 | 10 | 326 built |  | rank reward |
| `FV_SHEDINJA` Shedinja | gift | 11 | 10 | 530 built |  | rank reward |
| `IS_CETODDLE` Cetoddle | gift | 11 |  | 300 built | `IS_HARPOON_RITE` | in maps |
| `IS_OLD_BULL` Cetitan | boss | 11 |  | 300 built | `IS_HARPOON_RITE` | in maps |
| `IS_RANK_LAPRAS` Lapras | gift | 11 |  | (rank reward) |  | rank reward |
| `IS_TATSUGIRI` Tatsugiri (form 1) | gift | 11 |  | 300 built | `IS_ELEVEN_YEARS` | in maps |
| `IS_WHITE_STAG` Sawsbuck (form 3) | battle | 11 |  | 701 built | `IS_WHITE_STAG` | in maps |
| `BOX_C12_DIA_2` Dewpider | gift | 12 | 11 | 752 built |  | rank reward |
| `BOX_C12_DIA_9` Helioptile | gift | 12 | 11 | 746 built |  | rank reward |
| `BOX_C12_LEV_7` Durant | gift | 12 | 11 | 741 built |  | rank reward |
| `BOX_C12_LOG_5` Exeggcute | gift | 12 | 11 | 343 built |  | rank reward |
| `BOX_C12_RID_4` Taillow | gift | 12 | 11 | 347 built |  | rank reward |
| `BOX_C12_SEQ_10` Misdreavus | gift | 12 | 11 | 345 built |  | rank reward |
| `BOX_C12_SEQ_3` Chinchou | gift | 12 | 11 | 740 built |  | rank reward |
| `BOX_C12_SWA_6` Mimikyu | gift | 12 | 11 | 340 built |  | rank reward |
| `BOX_C12_TOG_1` Aipom | gift | 12 | 11 | 743 built |  | rank reward |
| `BOX_C12_TOG_8` Grubbin | gift | 12 | 11 | 753 built |  | rank reward |
| `EW_C12_GIFT_1` Oranguru | gift | 12 | 11 | 753 built |  | rank reward |
| `EW_C12_GIFT_2` Silicobra | gift | 12 | 11 | 346 built |  | rank reward |
| `EW_C12_GIFT_3` Shuppet | gift | 12 | 11 | 340 built |  | rank reward |
| `EW_C12_GIFT_4` Spearow | gift | 12 | 11 | 343 built |  | rank reward |
| `EW_C12_GIFT_5` Shuckle | gift | 12 | 11 | 750 built |  | rank reward |
| `EW_C12_GIFT_6` Nidoranma | gift | 12 | 11 | 347 built |  | rank reward |
| `EW_C12_STATIC_1` Aggron | battle | 12 | 11 | 746 built |  | rank reward |
| `EW_C12_STATIC_2` Cofagrigus | battle | 12 | 11 | 345 built |  | rank reward |
| `EW_C12_STATIC_3` Galvantula | battle | 12 | 11 | 740 built |  | rank reward |
| `EW_C12_STATIC_4` Aromatisse | battle | 12 | 11 | 741 built |  | rank reward |
| `EW_C12_STATIC_5` Heliolisk | battle | 12 | 11 | 744 built |  | rank reward |
| `EW_C12_TRADE_1` Sizzlipede | trade | 12 | 11 | 750 built |  | rank reward |
| `EW_C12_TRADE_2` Swablu | trade | 12 | 11 | 753 built |  | rank reward |
| `EW_C12_TRADE_3` Passimian | trade | 12 | 11 | 347 built |  | rank reward |
| `EW_C12_TRADE_4` Rhyhorn | trade | 12 | 11 | 346 built |  | rank reward |
| `ZE_KLEFKI` Klefki | gift | 12 |  | 730 built | `ZE_COURIER` | in maps |
| `AN_HATENNA` Hatenna | gift | 13 |  | 743 built | `AN_UMBRELLA` | in maps |
| `BOX_C13_DIA_2` Gothita | gift | 13 | 12 | 772 built |  | rank reward |
| `BOX_C13_LEV_7` Tyrogue | gift | 13 | 12 | 760 built |  | rank reward |
| `BOX_C13_LOG_5` Happiny | gift | 13 | 12 | 765 built |  | rank reward |
| `BOX_C13_RID_4` Cleffa | gift | 13 | 12 | 764 built |  | rank reward |
| `BOX_C13_SEQ_3` Solosis | gift | 13 | 12 | 761 built |  | rank reward |
| `BOX_C13_SWA_6` Starly | gift | 13 | 12 | 773 built |  | rank reward |
| `BOX_C13_TOG_1` Farigiraf | gift | 13 | 12 | 768 built |  | rank reward |
| `EW_C13_GIFT_1` Glimmet | gift | 13 | 12 | 360 built |  | rank reward |
| `EW_C13_STATIC_1` Alakazam | battle | 13 | 12 | 772 built |  | rank reward |
| `EW_C13_TRADE_1` Hippopotas | trade | 13 | 12 | 770 built |  | rank reward |
| `FV_FROAKIE` Froakie | gift | 13 | 12 | 530 built |  | rank reward |
| `RB_CRAGHOLM_KADABRA` Kadabra | gift | 13 | 12 | 363 built |  | rank reward |
| `RB_DARKGLASS_DONDOZO` Dondozo | battle | 13 | 12 | 785 built |  | rank reward |
| `AN_INDEEDEE` Indeedee (form 1) | gift | 14 | 12 | 753 built | `AN_OTHER_HALF` | in maps |
| `BOX_C14_DIA_2` Aerodactyl | gift | 14 | 13 | 784 built |  | rank reward |
| `BOX_C14_LOG_5` Drilbur | gift | 14 | 13 | 788 built |  | rank reward |
| `BOX_C14_RID_4` Diglett | gift | 14 | 13 | 783 built |  | rank reward |
| `BOX_C14_SEQ_3` Frillish | gift | 14 | 13 | 790 built |  | rank reward |
| `BOX_C14_SWA_6` Gligar | gift | 14 | 13 | 785 built |  | rank reward |
| `BOX_C14_TOG_1` Duskull | gift | 14 | 13 | 781 built |  | rank reward |
| `EL_OLD_PINCER` Pinsir | boss | 14 | 16 | 703 built | `EL_OLD_PINCER` | in maps |
| `EL_SMEARGLE` Smeargle | gift | 14 | 12 | 145 built | `EL_BRUSH_COMES_HOME` | in maps |
| `OS_YAMASK` Yamask (form 1) | gift | 14 |  | 770 built | `OS_UNQUIET_ELECTOR` | in maps |
| `RB_GRAVENMOOR_VULPIX` Vulpix | gift | 14 | 13 | 380 built |  | rank reward |
| `AN_TITHING_GIMMIGHOUL` Gimmighoul | battle | 15 |  | 380 built |  | rank reward |
| `BOX_C15_DIA_2` Impidimp | gift | 15 | 14 | 800 built |  | rank reward |
| `BOX_C15_LOG_5` Arctozolt | gift | 15 | 14 | 403 built |  | rank reward |
| `BOX_C15_RID_4` Pawniard | gift | 15 | 14 | 806 built |  | rank reward |
| `BOX_C15_SEQ_3` Litwick | gift | 15 | 14 | 808 built |  | rank reward |
| `BOX_C15_TOG_1` Gastly | gift | 15 | 14 | 804 built |  | rank reward |
| `CH15_SINISTEA` Sinistea (form 1) | battle | 15 |  | 383 built |  | rank reward |
| `CH15_SIX_OCLOCK` Bronzong | battle | 15 |  | 805 built |  | rank reward |
| `CH15_SLEDGE` Frigibax | gift | 15 | 16 | 920 built |  | rank reward |
| `EW_C15_GIFT_1` Dracozolt | gift | 15 | 14 | 400 built |  | rank reward |
| `EW_C15_GIFT_2` Elekid | gift | 15 | 14 | 400 built |  | rank reward |
| `EW_C15_GIFT_3` Ferroseed | gift | 15 | 14 | 400 built |  | rank reward |
| `EW_C15_STATIC_1` Armarouge | battle | 15 | 14 | 800 built |  | rank reward |
| `EW_C15_STATIC_2` Sinistcha | battle | 15 | 14 | 801 built |  | rank reward |
| `EW_C15_TRADE_1` Azurill | trade | 15 | 14 | 801 built |  | rank reward |
| `EW_C15_TRADE_2` Scraggy | trade | 15 | 14 | 800 built |  | rank reward |
| `BOX_C16_TOG_1` Budew | gift | 16 | 15 | 420 built |  | rank reward |
| `CH16_CLEAR_AIR` Weezing (form 1) | battle | 16 |  | 811 built |  | rank reward |
| `CH16_LUGNUT` Varoom | gift | 16 |  | 407 built |  | rank reward |
| `CH16_TORCH` Heatmor | battle | 16 |  | 801 built |  | rank reward |
| `AS_OLD_CINDER` Charizard | boss | 17 | 15 | 248 built | `AS_OLD_CINDER` | in maps |
| `BOX_C17_DIA_2` Munchlax | gift | 17 | 16 | 443 built |  | rank reward |
| `BOX_C17_LOG_5` Basculin | gift | 17 | 16 | 850 built |  | rank reward |
| `BOX_C17_RID_4` Sneasel | gift | 17 | 16 | 845 built |  | rank reward |
| `BOX_C17_SEQ_3` Annihilape | gift | 17 | 16 | 841 built |  | rank reward |
| `BOX_C17_SWA_6` Dracovish | gift | 17 | 16 | 852 built |  | rank reward |
| `BOX_C17_TOG_1` Larvesta | gift | 17 | 16 | 840 built |  | rank reward |
| `EW_C17_GIFT_1` Finizen | gift | 17 | 16 | 850 built |  | rank reward |
| `EW_C17_GIFT_2` Honedge | gift | 17 | 16 | 440 built |  | rank reward |
| `EW_C17_GIFT_3` Shellder | gift | 17 | 16 | 850 built |  | rank reward |
| `EW_C17_GIFT_4` Wynaut | gift | 17 | 16 | 440 built |  | rank reward |
| `EW_C17_STATIC_1` Sneasler | battle | 17 | 16 | 848 built |  | rank reward |
| `EW_C17_STATIC_2` Clodsire | battle | 17 | 16 | 852 built |  | rank reward |
| `EW_C17_STATIC_3` Ceruledge | battle | 17 | 16 | 844 built |  | rank reward |
| `EW_C17_STATIC_4` Politoed | battle | 17 | 16 | 840 built |  | rank reward |
| `EW_C17_TRADE_1` Bounsweet | trade | 17 | 16 | 440 built |  | rank reward |
| `EW_C17_TRADE_2` Bunnelby | trade | 17 | 16 | 850 built |  | rank reward |
| `EW_C17_TRADE_3` Cottonee | trade | 17 | 16 | 841 built |  | rank reward |
| `RB_GLOAMWOOD_URSALUNA` Ursaluna | battle | 17 | 16 | 841 built |  | rank reward |
| `BOX_C18_DIA_2` Flittle | gift | 18 | 17 | 929 built |  | rank reward |
| `BOX_C18_TOG_1` Machop | gift | 18 | 17 | 460 built |  | rank reward |
| `IS_CAUSEWAY_MATRIARCH` Kangaskhan | boss | 18 | 16 | 560 built | `IS_CAUSEWAY_MATRIARCH` | in maps |
| `NA_POLTCHAGEIST` Poltchageist | gift | 18 |  | 423 built | `NA_SWEETROT` | in maps |
| `RB_RIMED_KINGAMBIT` Kingambit | battle | 18 | 17 | 920 built |  | rank reward |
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
| `PG_GIRATINA` Giratina (form 1) | boss | 22 |  | (rank reward) | `PG_GIRATINA` | in maps |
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
| `PG_ZYGARDE` Zygarde (form 2) | boss | 22 |  | (rank reward) | `PG_ZYGARDE` | in maps |
