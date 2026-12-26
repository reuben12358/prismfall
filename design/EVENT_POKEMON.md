# EVENT_POKEMON — quest-reward and event Pokémon

> **Generated** by `ruby tools/trials_docs.rb` from `plugins/Prismfall Trials/13x_EventMons_*.rb` (edit those). Engine: `Prismfall::EventMons` (`006_Trials_EventMons.rb`): `pf_event_battle(:ID)`, `pf_event_gift(:ID)`, bosses through Prismfall Bosses.
> The spirit of the user's examples (SPINE Rev 13): **chases** that end in a battle and a catch (Rejuvenation's Nidoran), **boss Pokémon that join or pay out** (Rejuvenation's Spidops/Litleo), **rival-bug duels** where you pick a side (Reborn's Pinsir/Heracross), **gifts for a kindness** (Reborn's Torchic).
> Rules: every event Pokémon carries something its area lacks (a type, ability or move); levels sit just under the cap of its chapter; a knocked-out battle event can be retried (`:on_ko => :retry`) unless stated; boss rewards join at a lower level than the boss; moves are legal (level-up, TM/tutor or egg) except a listed `:special_moves` event move. The headless test checks all of this.
> **SPINE Revision 16** (`design/DISTRIBUTION_STUDY.md`, `design/warden_gates.json`): the **Badges** column is the fewest badges with which the Pokémon can be obtained (the test recomputes it from the quest unlock, the TALK rows and the scene's own gates). Nothing obtainable with *b* badges is a type answer to Warden *b*+1 or *b*+2 (Dorian: Fighting/Ghost; Tamsin: Fire/Flying/Rock; Marisol: Electric/Grass; Rook: Ground). A spar you can't catch (`:catchable => false`) hands nothing over.

**383 event Pokémon** (383 implemented, the rest designed with data); **51 in Chapters 0–2.**

| # | Pokémon | Kind | Ch | Badges | Where (map) | How it plays | Why it's worth having | Quest | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Nickit Lv 7 (STAKEOUT)** — QUICKATTACK, BEATUP, THIEF, TAILWHIP `EL_NICKIT` | wild battle, catch it | 1 | 0 | Tidewatch Station loft, after a chase round Ferrow's Landing (103) | Corner it in the loft after four sightings | Rejuvenation's Nidoran chase: four sightings, then a fair fight. Stakeout and Thief, but Dark is no answer to Dorian | The Tart Thief `EL_TART_THIEF` | implemented |
| 2 | **Sudowoodo Lv 10 (ROCKHEAD)** — ROCKTHROW, FLAIL, FAKETEARS, COPYCAT `EL_SCARECROW_SPAR` | spar (can't be caught) | 1 | 0 | Hale orchard, Windfall Row (the 'scarecrow') (521) | Water the scarecrow with Wenna's Squirt Bottle | A spar, not a catch: far too frightened to stay in a ball. Rock answers Tamsin, so it can be caught only after her badge (EL_SUDOWOODO) | The Scarecrow Walks `EL_SCARECROW` | implemented |
| 3 | **Tandemaus "Plus-One" Lv 6 (PICKUP)** — POUND, BABYDOLLEYES, ECHOEDVOICE, TICKLE `EL_TANDEMAUS` | gift | 1 | 8 | Ferrow's Landing quay (the crate came across on the last ferry; the mice hid by Crate 7-B) (100) | Keep the squeaking crate quiet on the Dovetail (Ch0), find the mice in the customs hall after your starter; they arrive by post with the eighth seal | A foreign stowaway: no Tandemaus lives in Velmora. Maushold is B (Act III), so the woman keeps them till the eighth seal (line floor) | Two Unlisted `EL_STOWAWAYS` | implemented |
| 4 | **Eevee "Understudy" Lv 10** `EL_UNDERSTUDY` | gift | 1 | 12 | the Pell Playhouse stage, after Dorian's badge (arrives with the 12th seal) (150) |  | Umbreon, Espeon and Sylveon are A (Act IV): promised at Dorian's badge, sent with the 12th seal (line floor) |  | implemented |
| 5 | **Mankey Lv 14 (DEFIANT)** `PD_MANKEY` | gift | 1 | 8 | Hale's Bramble (521) | Complete Orchard Troop | Calmed down after a fresh Pecha Berry and Kaito's breathing stance. |  | implemented |
| 6 | **Panpour Lv 10** `RB_FERRY_PANPOUR` | gift | 1 | 0 | The Ferrymen's Mile, the ferryman's daughter (520) |  | Water, no answer to Dorian or Tamsin; Panpour could not be had before |  | implemented |
| 7 | **Zangoose Lv 18** `RB_SALTINGS_ZANGOOSE` | wild battle, catch it | 1 | 0 | The Grey Saltings, on the salt-flat (541) |  | Normal: answers no early Warden; came at Badge 6 before |  | implemented |
| 8 | **Dudunsparce Lv 8** `BOX_C01_TOG_1` | gift | 1 | 0 | The Saltmere Sea-Cave Lamps, Saltmere Sea-Cave - Deep Pool (155) |  | the reward of a puzzle box; the line's floor is at or under 0 badges |  | implemented |
| 9 | **Kricketot Lv 8** `BOX_C01_DIA_2` | gift | 1 | 0 | The Windfall Row Dials, Windfall Row (521) |  | the reward of a puzzle box; the line's floor is at or under 0 badges |  | implemented |
| 10 | **Bidoof Lv 7** `EW_C01_GIFT_1` | gift | 1 | 0 | Net-Mender, Saltmere (140) |  |  |  | implemented |
| 11 | **Buneary Lv 7** `EW_C01_GIFT_2` | gift | 1 | 0 | Lamplighter, Saltmere - Old Town (147) |  |  |  | implemented |
| 12 | **Castform Lv 7** `EW_C01_GIFT_3` | gift | 1 | 0 | Harbour Forecaster, Saltmere - Harbour & Breakwater (146) |  |  |  | implemented |
| 13 | **Dunsparce Lv 7** `EW_C01_GIFT_4` | gift | 1 | 0 | Ferry Porter, Ferrow's Landing (100) |  |  |  | implemented |
| 14 | **Fidough Lv 7** `EW_C01_GIFT_5` | gift | 1 | 0 | Baker, Saltmere - Old Town (147) |  |  |  | implemented |
| 15 | **Kricketune Lv 7** `EW_C01_STATIC_1` | wild battle, catch it | 1 | 0 | Windfall Row (521) |  |  |  | implemented |
| 16 | **Ariados Lv 7** `EW_C01_STATIC_2` | wild battle, catch it | 1 | 0 | Marram Down (528) |  |  |  | implemented |
| 17 | **Beedrill Lv 7** `EW_C01_STATIC_3` | wild battle, catch it | 1 | 0 | Lacecliff Walk (527) |  |  |  | implemented |
| 18 | **Glameow Lv 7** `EW_C01_TRADE_1` | trade | 1 | 0 | Dockside Busker, Ferrow's Landing (100) |  |  |  | implemented |
| 19 | **Lechonk Lv 7** `EW_C01_TRADE_2` | trade | 1 | 0 | Market Grocer, Saltmere (140) |  |  |  | implemented |
| 20 | **Lillipup Lv 1** `EW_C01_EGG_1` | egg | 1 | 0 | Harbour Kennel Hand, Saltmere - Harbour & Breakwater (146) |  |  |  | implemented |
| 21 | **Meowth Lv 1** `EW_C01_EGG_2` | egg | 1 | 0 | Coin-Counter, Saltmere (140) |  |  |  | implemented |
| 22 | **Kecleon Lv 13 (PROTEAN)** — FURYSWIPES, FEINT, BIND, THIEF `EL_KECLEON` | spar (can't be caught) | 2 | 0 | Lantern Theatre prop room, Saltmere (145) | Spot the prop lantern that blinks | A spar since 2026-12-14, not a catch: Kecleon is B-band (Smogon peak), so it waits for Act III (9 seals), where the Rehearsal's tall grass has it. Protean (every move gets STAB), the Lantern Theatre's quick-change co-star | The Borrowed Lanterns `EL_LANTERNS` | implemented |
| 23 | **Timburr "Plank" Lv 24 (GUTS)** — LOWKICK, ROCKTHROW, LEER, MACHPUNCH `EL_TIMBURR` | gift | 2 | 12 | The empty ferry berth, Ferrow's Landing (after Badge 12) (100) | Help the ferry carpenters' Timburr finish the berth it keeps mending | Conkeldurr's line is A band (its Smogon peak), so the gift waits for Act IV's twelfth seal (2026-12-14). Mach Punch (egg move) and Guts | The Last Plank `EL_LAST_PLANK` | implemented |
| 24 | **Crabrawler Lv 25 (IRONFIST)** — ROCKSMASH, BUBBLEBEAM, LEER, POWERUPPUNCH `EL_TIDE_CRABRAWLER` | wild battle, catch it | 2 | 1 | The big tide-pool below Lacecliff Walk (after Dorian's badge) (527) | Side with Clobbopus in the tide-pool feud | A rival duel after Gym 1 Dorian's badge: Iron Fist Power-Up Punch, no use against Tamsin's Bugs | The Tide-Pool Feud `EL_TIDE_POOL_FEUD` | implemented |
| 25 | **Clobbopus Lv 25 (TECHNICIAN)** — ROCKSMASH, FEINT, BIND, POWERUPPUNCH `EL_TIDE_CLOBBOPUS` | wild battle, catch it | 2 | 1 | The big tide-pool below Lacecliff Walk (after Dorian's badge) (527) | Side with Crabrawler in the tide-pool feud | Technician (Rock Smash and Power-Up Punch at 60 power); no wild Clobbopus until the Gullcry Caves | The Tide-Pool Feud `EL_TIDE_POOL_FEUD` | implemented |
| 26 | **Ralts Lv 13 (TRACE)** — CONFUSION, DISARMINGVOICE, DOUBLETEAM, HYPNOSIS `EL_RALTS` | gift | 2 | 12 | End of the Saltmere breakwater, at night (146) | Bring three true silences to the breakwater's end | A strong evolver earned by a puzzle (Gardevoir or Gallade); Psychic/Fairy is no answer to Bug or Water | The Sound of Saltmere `EL_SOUND_OF_SALTMERE` | implemented |
| 27 | **Galarian Ponyta Lv 15 (PASTELVEIL)** — CONFUSION, FAIRYWIND, TAILWHIP, HYPNOSIS `EL_GLASS_PONYTA` | wild battle, catch it | 2 | 1 | The Glassed Orchard, after Badge 1 (522) | Follow the chiming hoofprints through the glass trees | Galarian Ponyta (Psychic, Fairy at Rapidash): an Imprinted variant found only in the Orchard | The Orchard Sings `EL_GLASS_FOAL` | implemented |
| 28 | **Sinistea Lv 14** `EL_SINISTEA` | gift | 2 | 12 | Thistledown Manor, Dame Rosamund's trunk (arrives with the 12th seal) (547) |  | Polteageist is A (Act IV): the teacup waits for its second act, the 12th seal (line floor) |  | implemented |
| 29 | **Sandygast "Crown" Lv 20 (WATERCOMPACTION)** — SANDTOMB, ASTONISH, SANDATTACK, HARDEN `EL_SANDYGAST` | boss battle, then it joins | 2 | 1 | the sand Crown on Marram Down (after dark) (528) | Watch the sculptor's Crown after dark, beat the boss, then take it or leave it to be the Crown | Rejuvenation-style boss reward after Dorian: Water Compaction and Ghost/Ground (it was already a 2-3% wild find on Marram Down); no Mega Drain, so no Grass answer for Marisol | The Crown in the Sand `EL_SAND_CROWN` | implemented |
| 30 | **Igglybuff Lv 22** `RB_BRIARWICK_IGGLYBUFF` | gift | 2 | 1 | Briarwick square, the lullaby singer (120) |  | Fairy / Normal: no answer to Tamsin or Marisol; came at Badge 8 before |  | implemented |
| 31 | **Lickitung Lv 24** `RB_FORD_LICKITUNG` | wild battle, catch it | 2 | 1 | The Dyers' Ford, licking the dye vats (552) |  | Normal; came at Badge 8 before |  | implemented |
| 32 | **Wyrdeer Lv 22** `BOX_C02_TOG_1` | gift | 2 | 1 | The Grey Saltings Lamps, The Grey Saltings (541) |  | the reward of a puzzle box; the line's floor is at or under 1 badges |  | implemented |
| 33 | **Chingling Lv 22** `BOX_C02_DIA_2` | gift | 2 | 1 | The Gossamer Wood Dials, Gossamer Wood (524) |  | the reward of a puzzle box; the line's floor is at or under 1 badges |  | implemented |
| 34 | **Audino Lv 22** `BOX_C02_SEQ_3` | gift | 2 | 1 | The Brinecut Mine 1F Bells, Brinecut Mine 1F (544) |  | the reward of a puzzle box; the line's floor is at or under 1 badges |  | implemented |
| 35 | **Mawile Lv 22** `EW_C02_GIFT_1` | gift | 2 | 1 | Weaver, Briarwick (120) |  |  |  | implemented |
| 36 | **Milcery Lv 22** `EW_C02_GIFT_2` | gift | 2 | 1 | Confectioner, Briarwick (120) |  |  |  | implemented |
| 37 | **Patrat Lv 22** `EW_C02_GIFT_3` | gift | 2 | 1 | Night Watchman, Briarwick (120) |  |  |  | implemented |
| 38 | **Rattata Lv 22** `EW_C02_GIFT_4` | gift | 2 | 1 | Salt-Rake, The Grey Saltings (541) |  |  |  | implemented |
| 39 | **Rellor Lv 22** `EW_C02_GIFT_5` | gift | 2 | 1 | Dye-Ford Washer, The Dyers' Ford (552) |  |  |  | implemented |
| 40 | **Sentret Lv 22** `EW_C02_GIFT_6` | gift | 2 | 1 | Shepherd, Thistledown Lea (540) |  |  |  | implemented |
| 41 | **Shroodle Lv 22** `EW_C02_GIFT_7` | gift | 2 | 1 | Herbalist, Thistledown Lea (540) |  |  |  | implemented |
| 42 | **Bibarel Lv 22** `EW_C02_STATIC_1` | wild battle, catch it | 2 | 1 | Tessa's Woodland Shrine (529) |  |  |  | implemented |
| 43 | **Delcatty Lv 22** `EW_C02_STATIC_2` | wild battle, catch it | 2 | 1 | Thistledown Manor (546) |  |  |  | implemented |
| 44 | **Furret Lv 22** `EW_C02_STATIC_3` | wild battle, catch it | 2 | 1 | Brinecut Mine 1F (544) |  |  |  | implemented |
| 45 | **Girafarig Lv 22** `EW_C02_STATIC_4` | wild battle, catch it | 2 | 1 | Gossamer Wood (524) |  |  |  | implemented |
| 46 | **Skwovet Lv 22** `EW_C02_TRADE_1` | trade | 2 | 1 | Saltings Forager, The Grey Saltings (541) |  |  |  | implemented |
| 47 | **Spinda Lv 22** `EW_C02_TRADE_2` | trade | 2 | 1 | Ford Painter, The Dyers' Ford (552) |  |  |  | implemented |
| 48 | **Wooloo Lv 22** `EW_C02_TRADE_3` | trade | 2 | 1 | Wool-Carder, The Grey Saltings (541) |  |  |  | implemented |
| 49 | **Yungoos Lv 1** `EW_C02_EGG_1` | egg | 2 | 1 | Ranger, Thistledown Lea (540) |  |  |  | implemented |
| 50 | **Buizel Lv 1** `EW_C02_EGG_2` | egg | 2 | 1 | Ferryhand, The Dyers' Ford (552) |  |  |  | implemented |
| 51 | **Cufant Lv 1** `EW_C02_EGG_3` | egg | 2 | 1 | Circus Hand, Briarwick (120) |  |  |  | implemented |
| 52 | **Heracross Lv 19 (MOXIE)** — FURYATTACK, HORNATTACK, REVENGE, ENDURE `EL_HERACROSS` | spar (can't be caught) | 3 | 2 | The sap tree on the old trail, Gossamer Wood (after Badge 2) (524) | Side with Pinsir; Heracross fights you | Reborn's Pinsir/Heracross duel, after Tamsin (Revision 16). A spar since 2026-12-14: Heracross is A-band, so it waits for Act IV (12 seals), when the Gossamer's trees and the Royal Chase have it wild | The Horn and the Pincer `EL_HORN_AND_PINCER` | implemented |
| 53 | **Pinsir Lv 19 (MOXIE)** — VISEGRIP, BIND, SEISMICTOSS, BUGBITE `EL_PINSIR` | wild battle, catch it | 3 | 2 | The sap tree on the old trail, Gossamer Wood (after Badge 2) (524) | Side with Heracross; Pinsir fights you | Moxie Pinsir with Seismic Toss (fixed damage through any field) | The Horn and the Pincer `EL_HORN_AND_PINCER` | implemented |
| 54 | **Spidops "Silkthief" Lv 20 (STAKEOUT)** — SILKTRAP, BUGBITE, FEINT, ASSURANCE `EL_SPIDOPS` | boss battle, then it joins | 3 | 2 | Gossamer Deepwood, the moth nests (Cut, after Tamsin's badge) (525) | Beat the boss, then choose to take it or leave it guarding the nests | Rejuvenation-style boss reward: Spidops with Stakeout and its signature Silk Trap | The Silkthief `EL_SILKTHIEF` | implemented |
| 55 | **Joltik Lv 22 (COMPOUNDEYES)** — ELECTROWEB, BUGBITE, THUNDERWAVE, ELECTROBALL `EL_JOLTIK` | gift | 3 | 8 | Cocoonfall Hollow, the Matriarch's glass cocoons (after Badge 8) (548) | Hear the cocoon in Ch3; it hatches to your badge case's third note. Soothed Matriarch: it comes to you. Silenced: it fights (catch it) | The Glass Matriarch's heir: Compound Eyes Electroweb Joltik (Galvantula at 36). Electric answers Marisol, so it waits for her badge (Revision 16) | The Note Under the Glass `EL_MATRIARCH_HUM` | implemented |
| 56 | **Snom Lv 26 (ICESCALES)** `PD_SNOM` | gift | 3 | 1 | Gossamer Wood (524) | Complete Frost-Dew Cluster | Grew shimmering crystalline spikes from Glasswood frost. |  | implemented |
| 57 | **Wattrel Lv 26** `RB_GULLCRY_WATTREL` | gift | 3 | 3 | Gullcry Cliffs, the cliffside nest (#15; arrives with the 3rd seal) (561) |  | Electric: an answer to Marisol inside the gift horizon, so it waits for her badge |  | implemented |
| 58 | **Goldeen Lv 25** `RB_POACHED_GOLDEEN` | gift | 3 | 2 | Ebbmouth's Mill Quay, the poachers' tank (#4) (167) |  | Velmoran Goldeen (Water / Ice): no answer to Marisol or Rook; a rescue the player keeps |  | implemented |
| 59 | **Anorith Lv 27** `BOX_C03_TOG_1` | gift | 3 | 2 | The Rimewood Lamps, The Rimewood (562) |  | the reward of a puzzle box; the line's floor is at or under 2 badges |  | implemented |
| 60 | **Hoothoot Lv 27** `BOX_C03_DIA_2` | gift | 3 | 2 | The Frostflat Causeway Dials, Frostflat Causeway (560) |  | the reward of a puzzle box; the line's floor is at or under 2 badges |  | implemented |
| 61 | **Clamperl Lv 27** `EW_C03_GIFT_1` | gift | 3 | 2 | Pearl Diver, Ebbmouth (160) |  |  |  | implemented |
| 62 | **Chatot Lv 27** `EW_C03_GIFT_2` | gift | 3 | 2 | Fernveil Messenger, Frostflat Causeway (560) |  |  |  | implemented |
| 63 | **Combee Lv 27** `EW_C03_GIFT_3` | gift | 3 | 2 | Frostwick Beekeeper, Frostwick (570) |  |  |  | implemented |
| 64 | **Delibird Lv 27** `EW_C03_GIFT_4` | gift | 3 | 2 | Mill Quay Porter, Ebbmouth - Mill Quay (167) |  |  |  | implemented |
| 65 | **Pidgey Lv 27** `EW_C03_GIFT_5` | gift | 3 | 2 | Fernveil Genin, Spinners' Rise (566) |  |  |  | implemented |
| 66 | **Finneon Lv 27** `EW_C03_GIFT_6` | gift | 3 | 2 | Ebbmouth Fisher, Ebbmouth (160) |  |  |  | implemented |
| 67 | **Pidove Lv 27** `EW_C03_GIFT_7` | gift | 3 | 2 | Frostwick Courier, Frostwick (570) |  |  |  | implemented |
| 68 | **Ledian Lv 27** `EW_C03_STATIC_1` | wild battle, catch it | 3 | 2 | Gossamer Deepwood (525) |  |  |  | implemented |
| 69 | **Noctowl Lv 27** `EW_C03_STATIC_2` | wild battle, catch it | 3 | 2 | Gullcry Cliffs (561) |  |  |  | implemented |
| 70 | **Swoobat Lv 27** `EW_C03_STATIC_3` | wild battle, catch it | 3 | 2 | Rimewood Path (578) |  |  |  | implemented |
| 71 | **Pyukumuku Lv 27** `EW_C03_STATIC_4` | wild battle, catch it | 3 | 2 | Gullcry Caves (564) |  |  |  | implemented |
| 72 | **Wugtrio Lv 27** `EW_C03_STATIC_5` | wild battle, catch it | 3 | 2 | Gullcry Caves B1F (565) |  |  |  | implemented |
| 73 | **Krabby Lv 27** `EW_C03_TRADE_1` | trade | 3 | 2 | Quay Crabber, Ebbmouth - Mill Quay (167) |  |  |  | implemented |
| 74 | **Pikipek Lv 27** `EW_C03_TRADE_2` | trade | 3 | 2 | Fernveil Academy Student, The Wolfsrime (579) |  |  |  | implemented |
| 75 | **Luvdisc Lv 27** `EW_C03_TRADE_3` | trade | 3 | 2 | Quay Romantic, Ebbmouth - Mill Quay (167) |  |  |  | implemented |
| 76 | **Squawkabilly Lv 27** `EW_C03_TRADE_4` | trade | 3 | 2 | Frostwick Trader, Frostwick (570) |  |  |  | implemented |
| 77 | **Psyduck Lv 1** `EW_C03_EGG_1` | egg | 3 | 2 | Ebbmouth Child, Ebbmouth (160) |  |  |  | implemented |
| 78 | **Surskit Lv 1** `EW_C03_EGG_2` | egg | 3 | 2 | Rimewood Trapper, The Rimewood (562) |  |  |  | implemented |
| 79 | **Wurmple Lv 27** `EW_C03_GIFT_8` | gift | 3 | 2 | Glade Forager, Rimewood Glade (563) |  |  |  | implemented |
| 80 | **Litleo "Cinderpaw" Lv 21 (MOXIE)** — EMBER, HEADBUTT, WORKUP, NOBLEROAR `AS_LITLEO` | boss battle, then it joins | 4 | 2 | Legion recruiting barge, Saltmere harbour (after Badge 2, by the Frostflat Causeway) (146) | Win three bouts in a row, then beat the barge's mascot | Reborn's Litleo is a hard fight after Julia; ours waits until after Tamsin, because Fire burns her Silkwood (Revision 16) | The Little Crucible `AS_LITTLE_CRUCIBLE` | implemented |
| 81 | **Charcadet Lv 18 (FLAMEBODY)** — EMBER, CLEARSMOG, FIRESPIN, WILLOWISP `ZE_CHARCADET` | gift | 4 | 12 | Ferrow Lighthouse lamp room (Hesper keeps it by the lamp until you hold twelve badges) (106) | File adoption Form 7-C in Chapter 1; collect it from Hesper after Badge 2 | Fire before Gym 2 would hand over Tamsin's answer, so the crate stays by the lamp until her badge; an Armarouge/Ceruledge future | Form 7-B `ZE_FORM_7B` | implemented |
| 82 | **Sudowoodo Lv 20 (ROCKHEAD)** — ROCKTHROW, FLAIL, FAKETEARS, COPYCAT `EL_SUDOWOODO` | wild battle, catch it | 4 | 2 | Hale orchard, Windfall Row (the scarecrow's rematch, after Badge 2) (521) | Come back to the plum rows with two badges | A Rock type that resists Normal and burns no bridges after Tamsin; no wild Bonsly line until Badge 7 | The Scarecrow Walks `EL_SCARECROW` | implemented |
| 83 | **Snom Lv 15 (ICESCALES)** — POWDERSNOW, STRUGGLEBUG, MIRRORCOAT, FAIRYWIND `IS_SNOM` | gift | 4 | 2 | The Ebbmouth Net Loft (the parcel was a Snom all along) (160) | Carry the oath-parcel; open it or don't | Ice Scales Snom that already loves you: Frosmoth (friendship at night) by Lumen | The Oathbound Parcel `IS_OATH_PARCEL` | implemented |
| 84 | **Ditto Lv 20 (IMPOSTER)** — TRANSFORM `EL_DITTO` | wild battle, catch it | 4 | 2 | The Rehearsal (Bleed zone off the Frostflat Causeway) (568) | Break the five-second loop; the 'other you' stays behind | Imposter Ditto with perfect IVs: copies the foe's lead (and breeds anything) | The Rehearsal `EL_REHEARSAL` | implemented |
| 85 | **Bombirdier "Postmaster" Lv 24 (ROCKYPAYLOAD)** — ROCKTHROW, PLUCK, THIEF, TORMENT `IS_BOMBIRDIER` | boss battle, then it joins | 4 | 3 | The egg ledges of the Gullcry Cliffs (561) | After Gym 3, beat the 'egg thief' and decide where it belongs | Flying/Dark with Rocky Payload; weak to Rook's Electric, so it is no Gym 4 answer | The Egg Thief of Gullcry `IS_EGG_THIEF` | implemented |
| 86 | **Wattrel "Mast" Lv 20 (VOLTABSORB)** — SPARK, PLUCK, QUICKATTACK, FEATHERDANCE `EL_WATTREL` | gift | 4 | 3 | Ebbmouth harbour mast (the Dovetail's bird followed the first boat north) (160) | Close the Dovetail's ledger in Chapter 1; find its Wattrel in Ebbmouth after Badge 3 | Electric answers Marisol and Flying answers Tamsin, so the bird waits until both are behind you (Revision 16) | Master of Nothing `EL_MASTER_OF_NOTHING` | implemented |
| 87 | **Greavard "Bracken" Lv 20 (FLUFFY)** — LICK, BITE, HEADBUTT, HOWL `EL_GREAVARD` | wild battle, catch it | 4 | 8 | the old den on the Wolfsrime (579) | Ring the drover's bell, follow what answers to the den, and play (battle, then catch) | The drovers' dog, fifty years late: Fluffy Greavard with Howl (egg move); no Dig before Rook. Ghost answers neither Marisol nor Rook. Houndstone at 30, at night | Bracken Comes In `EL_DROVERS_BELL` | implemented |
| 88 | **Wailmer Lv 32 (WATERVEIL)** `PD_WAILMER` | gift | 4 | 2 | Ebbmouth Harbour (160) | Complete The Stalled Pod | Bounced three feet into the air once the Ebb sluice opened. |  | implemented |
| 89 | **Plusle Lv 32** `RB_CHEER_PLUSLE` | gift | 4 | 3 | Lumen Concourse, the cheer duo (Plusle or Minun) (180) |  | Electric after Marisol; no answer to Rook. Could not be had before |  | implemented |
| 90 | **Minun Lv 32** `RB_CHEER_MINUN` | gift | 4 | 3 | Lumen Concourse, the cheer duo (Plusle or Minun) (180) |  | Electric after Marisol; no answer to Rook. Could not be had before |  | implemented |
| 91 | **Espurr Lv 34** `RB_CONCOURSE_ESPURR` | wild battle, catch it | 4 | 3 | Lumen Concourse, the north planters (180) |  | Psychic; came at Badge 11 before |  | implemented |
| 92 | **Ledyba Lv 32** `BOX_C04_TOG_1` | gift | 4 | 3 | The Sluiceworks Turbine Hall Lamps, Sluiceworks Turbine Hall (585) |  | the reward of a puzzle box; the line's floor is at or under 3 badges |  | implemented |
| 93 | **Shieldon Lv 32** `BOX_C04_DIA_2` | gift | 4 | 3 | The Lumen City Dials, Lumen City - Lowlight (181) |  | the reward of a puzzle box; the line's floor is at or under 3 badges |  | implemented |
| 94 | **Blitzle Lv 32** `EW_C04_GIFT_1` | gift | 4 | 3 | Council Messenger, Lumen City - Council Ward (194) |  |  |  | implemented |
| 95 | **Feebas Lv 24 (ADAPTABILITY)** — TACKLE, MIRRORCOAT, DRAGONBREATH, CONFUSERAY `ZE_BEAUTY_FEEBAS` | gift | 5 | 12 |  () |  | A beauty contest's prize: the Pokemon nobody rates until beauty turns it into Milotic, holding the Prism Scale that does it in a trade. The joke is Keynes's: a beauty contest you win by guessing what everyone else will find beautiful. | The Beauty Contest `ZE_BEAUTY_CONTEST` | implemented |
| 96 | **Corsola Lv 24 (CURSEDBODY)** — ASTONISH, DISABLE, SPITE, ANCIENTPOWER `IS_CORSOLA` | wild battle, catch it | 5 | 3 | Ebb Hollow, over the last boundary stone by the eel-weir (Bleed) (588) | Read two boundary stones in the drowned village, then free the third from the white coral | An Imprinted variant found only under the Bleed (as the Orchard's Galarian Ponyta): Cursed Body Galarian Corsola, Cursola at 38. Ghost is no answer to Rook | The Names in Holmsby `IS_EBB_HOLLOW` | implemented |
| 97 | **Porygon Lv 24 (DOWNLOAD)** — TACKLE, CONVERSION, THUNDERSHOCK, PSYBEAM `ZE_PORYGON` | gift | 5 | 12 | the helpdesk in the Lumen Spire lobby (185) | Cancel the form that cancels the form | Download Porygon (the Upgrade and Dubious Disc lines) in Zenith, Act I. Normal answers neither Rook nor Sahar | Customer Support `ZE_CUSTOMER_SUPPORT` | implemented |
| 98 | **Pansage Lv 37** `RB_BAZAAR_PANSAGE` | gift | 5 | 4 | Duneholt Terrace Bazaar, the spice-seller (200) |  | Grass; could not be had before (Panpour comes in Act I, Pansear wild at Badge 6) |  | implemented |
| 99 | **Drowzee Lv 38** `RB_FLATS_DROWZEE` | wild battle, catch it | 5 | 4 | Sunbleach Flats, dozing in the temple court (613) |  | Psychic; came at Badge 12 before |  | implemented |
| 100 | **Archen Lv 37** `BOX_C05_TOG_1` | gift | 5 | 4 | The Rib Road Lamps, The Rib Road (601) |  | the reward of a puzzle box; the line's floor is at or under 4 badges |  | implemented |
| 101 | **Baltoy Lv 37** `BOX_C05_DIA_2` | gift | 5 | 4 | The Duneholt Dials, Duneholt - Aquifer Quarter (204) |  | the reward of a puzzle box; the line's floor is at or under 4 badges |  | implemented |
| 102 | **Barboach Lv 37** `BOX_C05_SEQ_3` | gift | 5 | 4 | The Elector's Palace Bells, Elector's Palace - Courtyard (205) |  | the reward of a puzzle box; the line's floor is at or under 4 badges |  | implemented |
| 103 | **Sandshrew Lv 37** `EW_C05_GIFT_1` | gift | 5 | 4 | Aquifer Digger, Duneholt - Aquifer Quarter (204) |  |  |  | implemented |
| 104 | **Smoochum Lv 37** `EW_C05_GIFT_2` | gift | 5 | 4 | Sandgate Guard, Duneholt - Sandgate (203) |  |  |  | implemented |
| 105 | **Chewtle Lv 37** `EW_C05_GIFT_3` | gift | 5 | 4 | Palace Gardener, Elector's Palace - Courtyard (205) |  |  |  | implemented |
| 106 | **Accelgor Lv 37** `EW_C05_STATIC_1` | wild battle, catch it | 5 | 4 | The Highwold (603) |  |  |  | implemented |
| 107 | **Sunflora Lv 37** `EW_C05_STATIC_2` | wild battle, catch it | 5 | 4 | Static Tunnels (604) |  |  |  | implemented |
| 108 | **Claydol Lv 37** `EW_C05_STATIC_3` | wild battle, catch it | 5 | 4 | The Crownland Mainline (612) |  |  |  | implemented |
| 109 | **Clauncher Lv 37** `EW_C05_TRADE_1` | trade | 5 | 4 | Bazaar Trader, Duneholt - Terrace Bazaar (200) |  |  |  | implemented |
| 110 | **Cutiefly Lv 37** `EW_C05_TRADE_2` | trade | 5 | 4 | Copperdune Florist, Copperdune (610) |  |  |  | implemented |
| 111 | **Pichu "Spark" Lv 25 (LIGHTNINGROD)** — VOLTTACKLE, NASTYPLOT, CHARM, SWEETKISS `ZE_DEX_PICHU` | gift | 6 |  | Dex's shrine in the Shattered Lowlight (608) | Sit with the shrine at dusk | Volt Tackle Pichu (no other source) and the emotional heart of the Lowlight | Ten Years of Light `ZE_LOWLIGHT_LAMPS` | implemented |
| 112 | **Carbink "Kevin" Lv 28 (STURDY)** `OS_CARBINK` | gift | 6 |  | the Dig Lab, Duneholt (209) | Wake Kevin | Rock/Fairy wall with Reflect/Light Screen; Kevin | Kevin `OS_KEVIN` | implemented |
| 113 | **Trapinch Lv 27 (SHEERFORCE)** `OS_TRAPINCH` | gift | 6 |  | Copperdune (610) | Answer the riddle trader's riddles | Sheer Force Trapinch (hidden ability) on the way to Flygon | The Riddle Trader `OS_RIDDLE_CARAVAN` | implemented |
| 114 | **Pachirisu Lv 41** `RB_MIREFEN_PACHIRISU` | gift | 6 | 5 | Mirefen boardwalk, the boatwright (220) |  | Electric; could not be had before |  | implemented |
| 115 | **Pincurchin Lv 42** `RB_GUTTERFALL_PINCURCHIN` | wild battle, catch it | 6 | 5 | The Gutterfall, on the rocks by the plunge pool (633) |  | Electric; came at Badge 15 before |  | implemented |
| 116 | **Kleavor Lv 41** `BOX_C06_TOG_1` | gift | 6 | 5 | The Kneeling Stones Lamps, The Kneeling Stones (632) |  | the reward of a puzzle box; the line's floor is at or under 5 badges |  | implemented |
| 117 | **Drifloon Lv 41** `BOX_C06_DIA_2` | gift | 6 | 5 | The Marrow Road Dials, The Marrow Road (620) |  | the reward of a puzzle box; the line's floor is at or under 5 badges |  | implemented |
| 118 | **Murkrow Lv 41** `BOX_C06_SEQ_3` | gift | 6 | 5 | The Charwell Bells, Charwell (630) |  | the reward of a puzzle box; the line's floor is at or under 5 badges |  | implemented |
| 119 | **Sunkern Lv 41** `BOX_C06_RID_4` | gift | 6 | 5 | The Wormwood Lea Riddle Stone, Wormwood Lea (634) |  | the reward of a puzzle box; the line's floor is at or under 5 badges |  | implemented |
| 120 | **Farfetchd Lv 41** `EW_C06_GIFT_1` | gift | 6 | 5 | Charwell Cook, Charwell (630) |  |  |  | implemented |
| 121 | **Oddish Lv 41** `EW_C06_GIFT_2` | gift | 6 | 5 | Mirefen Bog-Warden, Mirefen (220) |  |  |  | implemented |
| 122 | **Drifblim Lv 41** `EW_C06_STATIC_1` | wild battle, catch it | 6 | 5 | The Gutterfall (633) |  |  |  | implemented |
| 123 | **Flygon Lv 41** `EW_C06_STATIC_2` | wild battle, catch it | 6 | 5 | The Kneeling Stones (632) |  |  |  | implemented |
| 124 | **Electrike Lv 41** `EW_C06_TRADE_1` | trade | 6 | 5 | Mirefen Tinker, Mirefen (220) |  |  |  | implemented |
| 125 | **Minccino Lv 41** `EW_C06_TRADE_2` | trade | 6 | 5 | Charwell Herbwife, Charwell (630) |  |  |  | implemented |
| 126 | **Alolan Grimer Lv 30 (POISONTOUCH)** `NA_GRIMER` | gift | 7 |  | the Mirefen noodle cart (220) | Score a five out of ten | Alolan Grimer (Poison/Dark): an Imprinted variant found only near Mirefen | A Five Out of Ten `NA_NOODLE_SCORE` | implemented |
| 127 | **Galarian Stunfisk Lv 31 (MIMICRY)** `OS_STUNFISK` | boss battle, then it joins | 7 |  | Sinkfield (628) | Beat the sinkhole boss | Galarian Stunfisk (Ground/Steel, Mimicry changes type with the field): made for a field game | Something in the Sinkholes `OS_SINKFIELD` | implemented |
| 128 | **Galarian Yamask Lv 44 (WANDERINGSPIRIT)** `PD_GALAR_YAMASK` | gift | 7 | 4 | Duneholt Ruins (200) | Complete The Painted Slab | Bound to a mended Duneholt fresco. |  | implemented |
| 129 | **Elgyem Lv 45** `RB_FORGE_ELGYEM` | gift | 7 | 6 | Cindervault Forge Terraces, the slag-sifter (240) |  | Psychic; came at Badge 11 before |  | implemented |
| 130 | **Slakoth Lv 46** `RB_SALLOW_SLAKOTH` | wild battle, catch it | 7 | 6 | Lake Sallow, asleep on the jetty (641) |  | Normal (Truant holds Slaking back); came at Badge 16 before |  | implemented |
| 131 | **Amaura Lv 45** `BOX_C07_TOG_1` | gift | 7 | 6 | The Miasma Caverns B1F Lamps, Miasma Caverns B1F (645) |  | the reward of a puzzle box; the line's floor is at or under 6 badges |  | implemented |
| 132 | **Cranidos Lv 45** `BOX_C07_DIA_2` | gift | 7 | 6 | The Leechman's Walk Dials, Leechman's Walk (640) |  | the reward of a puzzle box; the line's floor is at or under 6 badges |  | implemented |
| 133 | **Ducklett Lv 45** `BOX_C07_SEQ_3` | gift | 7 | 6 | The Pyre Road Bells, The Pyre Road (652) |  | the reward of a puzzle box; the line's floor is at or under 6 badges |  | implemented |
| 134 | **Tirtouga Lv 45** `BOX_C07_RID_4` | gift | 7 | 6 | The Pyre Keep Riddle Stone, Pyre Keep - Rampart (245) |  | the reward of a puzzle box; the line's floor is at or under 6 badges |  | implemented |
| 135 | **Klink Lv 45** `EW_C07_GIFT_1` | gift | 7 | 6 | Slag Ward Smith, Cindervault - Slag Ward (249) |  |  |  | implemented |
| 136 | **Rufflet Lv 45** `EW_C07_GIFT_2` | gift | 7 | 6 | Scaldwater Bather, Scaldwater (650) |  |  |  | implemented |
| 137 | **Mantyke Lv 45** `EW_C07_GIFT_3` | gift | 7 | 6 | Caldera Gate Sentry, Cindervault - Caldera Gate (243) |  |  |  | implemented |
| 138 | **Honchkrow Lv 45** `EW_C07_STATIC_1` | wild battle, catch it | 7 | 6 | Miasma Caverns (644) |  |  |  | implemented |
| 139 | **Swanna Lv 45** `EW_C07_STATIC_2` | wild battle, catch it | 7 | 6 | Miasma Caverns B1F (645) |  |  |  | implemented |
| 140 | **Salazzle Lv 45** `EW_C07_STATIC_3` | wild battle, catch it | 7 | 6 | Leechman's Walk (640) |  |  |  | implemented |
| 141 | **Tympole Lv 45** `EW_C07_TRADE_1` | trade | 7 | 6 | Dragon Roost Keeper, Pyre Keep - Dragon Roosts (248) |  |  |  | implemented |
| 142 | **Tynamo Lv 45** `EW_C07_TRADE_2` | trade | 7 | 6 | Rampart Watch, Pyre Keep - Rampart (245) |  |  |  | implemented |
| 143 | **Vanillite Lv 45** `EW_C07_TRADE_3` | trade | 7 | 6 | Forge Apprentice, Cindervault - Forge Terraces (240) |  |  |  | implemented |
| 144 | **Deino Lv 1** `AS_RANK_DEINO` | egg | 8 | 12 | The Crucible, Cindervault () | Reach Pyre in the Trial by Flames | Hydreigon's line is A band: the egg waits at the keeper for the twelfth seal (the rank reward's :badges, 2026-12-14) |  | implemented |
| 145 | **Druddigon Lv 37 (ROUGHSKIN)** `AS_DRUDDIGON` | boss battle, then it joins | 8 |  | The Cinderhorn lava tubes (664) | Beat the lava-tube boss | Rough Skin Dragon with Dragon Tail; Dragon has 13 families by Badge 8 and this is the bulkiest | The Lava-Tube Terror `AS_DRUDDIGON` | implemented |
| 146 | **Noibat Lv 36 (INFILTRATOR)** `AS_NOIBAT` | gift | 8 |  | the Dragon Roosts, Cindervault (248) | Train Tamm's Trapinch until it flies | Flying/Dragon speedster (Noivern) in the Dragon kingdom | Afraid of Heights `AS_AFRAID_OF_HEIGHTS` | implemented |
| 147 | **Houndour Lv 34 (FLASHFIRE)** — FIREFANG, SUCKERPUNCH, BITE, HOWL `AS_HOUNDOUR` | gift | 8 |  | Scaldwater (650) | Carry a legionnaire's urn home | Sucker Punch Houndour (egg move) and a story about who the war is spending | Ashes Home `AS_ASHES` | implemented |
| 148 | **Dedenne Lv 49** `RB_IRONREACH_DEDENNE` | gift | 8 | 7 | Ironreach boardwalk, the lamp lineman (260) |  | Electric / Fairy; came at Badge 16 before |  | implemented |
| 149 | **Inkay Lv 50** `RB_OREBRIDGE_INKAY` | wild battle, catch it | 8 | 7 | The Ironway Ore-Bridge, clinging to the planks (635) |  | Dark / Psychic; came at Badge 11 before |  | implemented |
| 150 | **Tropius Lv 49** `BOX_C08_TOG_1` | gift | 8 | 7 | The Ironreach Lamps, Ironreach (260) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 151 | **Woobat Lv 49** `BOX_C08_DIA_2` | gift | 8 | 7 | The Ironway Dials, The Ironway (661) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 152 | **Magby Lv 49** `BOX_C08_SEQ_3` | gift | 8 | 7 | The Wyrmtongue Bells, The Wyrmtongue (673) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 153 | **Meditite Lv 49** `BOX_C08_RID_4` | gift | 8 | 7 | The Emberfall Riddle Stone, Emberfall (668) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 154 | **Salandit Lv 49** `BOX_C08_LOG_5` | gift | 8 | 7 | The Ashmarch Statues, The Ashmarch (660) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 155 | **Sawk Lv 49** `BOX_C08_SWA_6` | gift | 8 | 7 | The Cinderhorn 1F Pedestals, The Cinderhorn 1F (664) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 156 | **Binacle Lv 49** `BOX_C08_LEV_7` | gift | 8 | 7 | The Petrified Ashwood Levers, The Petrified Ashwood (663) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 157 | **Stufful Lv 49** `BOX_C08_TOG_8` | gift | 8 | 7 | The Cinderhorn Caldera Lamps, The Cinderhorn Caldera (666) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 158 | **Dwebble Lv 49** `BOX_C08_DIA_9` | gift | 8 | 7 | The Glasswake Dials, Glasswake (670) |  | the reward of a puzzle box; the line's floor is at or under 7 badges |  | implemented |
| 159 | **Whismur Lv 49** `EW_C08_GIFT_1` | gift | 8 | 7 | Glasswake Glassblower, Glasswake (670) |  |  |  | implemented |
| 160 | **Wimpod Lv 49** `EW_C08_GIFT_2` | gift | 8 | 7 | Ironreach Miner, Ironreach (260) |  |  |  | implemented |
| 161 | **Bellsprout Lv 49** `EW_C08_GIFT_3` | gift | 8 | 7 | Ironreach Gardener, Ironreach (260) |  |  |  | implemented |
| 162 | **Cubone Lv 49** `EW_C08_GIFT_4` | gift | 8 | 7 | Glasswake Orphan-Keeper, Glasswake (670) |  |  |  | implemented |
| 163 | **Geodude Lv 49** `EW_C08_GIFT_5` | gift | 8 | 7 | Glasswake Quarryman, Glasswake (670) |  |  |  | implemented |
| 164 | **Bewear Lv 49** `EW_C08_STATIC_1` | wild battle, catch it | 8 | 7 | The Cinderhorn 2F (665) |  |  |  | implemented |
| 165 | **Medicham Lv 49** `EW_C08_STATIC_2` | wild battle, catch it | 8 | 7 | The Wyrmtongue (673) |  |  |  | implemented |
| 166 | **Bellossom Lv 49** `EW_C08_STATIC_3` | wild battle, catch it | 8 | 7 | The Ironway Ore-Bridge (635) |  |  |  | implemented |
| 167 | **Sirfetchd Lv 49** `EW_C08_STATIC_4` | wild battle, catch it | 8 | 7 | The Ashmarch (660) |  |  |  | implemented |
| 168 | **Camerupt Lv 49** `EW_C08_STATIC_5` | wild battle, catch it | 8 | 7 | Emberfall (668) |  |  |  | implemented |
| 169 | **Ekans Lv 49** `EW_C08_TRADE_1` | trade | 8 | 7 | Ironreach Peddler, Ironreach (260) |  |  |  | implemented |
| 170 | **Golett Lv 49** `EW_C08_TRADE_2` | trade | 8 | 7 | Ashwood Hermit, The Petrified Ashwood (663) |  |  |  | implemented |
| 171 | **Klawf Lv 49** `EW_C08_TRADE_3` | trade | 8 | 7 | Barrens Prospector, The Cinderglass Barrens (662) |  |  |  | implemented |
| 172 | **Applin Lv 49** `EW_C08_TRADE_4` | trade | 8 | 7 | Ironway Signalman, The Ironway (661) |  |  |  | implemented |
| 173 | **Falinks Lv 38 (DEFIANT)** `NA_FALINKS` | boss battle, then it joins | 9 |  | the Iron Pit, Ironreach (263) | Win five bouts back to back, then beat the Brass Formation | No Guard / Defiant Fighting type with No Retreat before Kaito's Colosseum | Pit Ringer `NA_PIT_RINGER` | implemented |
| 174 | **Axew Lv 1** `AS_AXEW_EGG` | egg | 9 |  | the far roost, the Cinderhorn (248) | Keep the egg warm across the Cinderhorn | The earliest Axew (wild only from Badge 17): Haxorus | The Egg Run `AS_EGG_RUN` | implemented |
| 175 | **Sableye Lv 40 (PRANKSTER)** — SHADOWCLAW, KNOCKOFF, POWERGEM, CONFUSERAY `NA_SUMP_SABLEYE` | spar (can't be caught) | 9 |  | Ironreach Flooded Sumps (260) |  | Guards its gem hoard in the flooded shafts | Lamplighter Kids `NA_LAMPLIGHTER_KIDS` | implemented |
| 176 | **Darumaka Lv 52** `RB_VERDANCE_DARUMAKA` | gift | 9 | 8 | Verdance Market Terraces, the brazier keeper (280) |  | Fire, at its line's floor (8); could not be had before |  | implemented |
| 177 | **Munna Lv 54** `RB_ROOTDEEP_MUNNA` | wild battle, catch it | 9 | 8 | The Rootdeep, floating over the old flagstones (680) |  | Psychic; came at Badge 12 before |  | implemented |
| 178 | **Dipplin Lv 52** `BOX_C09_TOG_1` | gift | 9 | 8 | The Verdance Lamps, Verdance - Market Terraces (280) |  | the reward of a puzzle box; the line's floor is at or under 8 badges |  | implemented |
| 179 | **Lileep Lv 52** `BOX_C09_DIA_2` | gift | 9 | 8 | The Briar Hall Dials, Briar Hall - Upper Court (285) |  | the reward of a puzzle box; the line's floor is at or under 8 badges |  | implemented |
| 180 | **Karrablast Lv 52** `EW_C09_GIFT_1` | gift | 9 | 8 | Glasshouse Keeper, Verdance - Glasshouse Ward (283) |  |  |  | implemented |
| 181 | **Escavalier Lv 52** `EW_C09_STATIC_1` | wild battle, catch it | 9 | 8 | The Rootdeep (680) |  |  |  | implemented |
| 182 | **Comfey Lv 35 (TRIAGE)** — DRAININGKISS, FLORALHEALING, GIGADRAIN, CALMMIND `EL_RANK_COMFEY` | gift | 10 |  | Hall of the Listening Root, Verdance () | Reach Heartwood in the Quiet Way | Triage healer for doubles; Fairy with priority Draining Kiss |  | implemented |
| 183 | **Scatterbug "Gerald" Lv 40 (COMPOUNDEYES)** `EL_GERALD` | gift | 10 |  | the Royal Chase (682) | Find all six royal Scatterbugs; Gerald last | Compound Eyes Vivillon line with Quiver Dance (and Gerald's four-page personality file) | Gerald `EL_GERALD` | implemented |
| 184 | **Floette "Ever-Bloom" Lv 44 (FLOWERVEIL)** `EL_EVER_BLOOM` | gift | 10 |  | the Heartgarden, Verdance (294) | Carry Juno's message to the Bride Tree | White Floette from the Bride Tree's blossoms (Florges with a Shiny Stone); a Juno keepsake | What the Bride Tree Hears `EL_EVER_BLOOM` | implemented |
| 185 | **Arctovish Lv 58** `RB_WHALEBONE_ARCTOVISH` | wild battle, catch it | 10 | 9 | The Whalebone Road, thawing out of the road-ice (712) |  | Water / Ice; came at Badge 10 as a fossil; here it walks out of the ice |  | implemented |
| 186 | **Natu Lv 56** `BOX_C10_TOG_1` | gift | 10 | 9 | The Gossamer Heartwood Lamps, Gossamer Heartwood (703) |  | the reward of a puzzle box; the line's floor is at or under 9 badges |  | implemented |
| 187 | **Tyrunt Lv 56** `BOX_C10_DIA_2` | gift | 10 | 9 | The Snowbriar Dials, Snowbriar (710) |  | the reward of a puzzle box; the line's floor is at or under 9 badges |  | implemented |
| 188 | **Bruxish Lv 56** `BOX_C10_SEQ_3` | gift | 10 | 9 | The Whalebone Keep Bells, Whalebone Keep - Bailey (305) |  | the reward of a puzzle box; the line's floor is at or under 9 badges |  | implemented |
| 189 | **Miltank Lv 56** `EW_C10_GIFT_1` | gift | 10 | 9 | Snowbriar Dairy Farmer, Snowbriar (710) |  |  |  | implemented |
| 190 | **Corphish Lv 56** `EW_C10_GIFT_2` | gift | 10 | 9 | Thane's Harbour Netter, Rimeholt - Thane's Harbour (300) |  |  |  | implemented |
| 191 | **Kabuto Lv 56** `EW_C10_GIFT_3` | gift | 10 | 9 | Sled Market Fossil Seller, Rimeholt - Sled Market (304) |  |  |  | implemented |
| 192 | **Omanyte Lv 56** `EW_C10_GIFT_4` | gift | 10 | 9 | Icewall Gate Scholar, Rimeholt - Icewall Gate (303) |  |  |  | implemented |
| 193 | **Qwilfish Lv 56** `EW_C10_GIFT_5` | gift | 10 | 9 | Sinking Quarter Diver, Rimeholt - Sinking Quarter (309) |  |  |  | implemented |
| 194 | **Ambipom Lv 56** `EW_C10_STATIC_1` | wild battle, catch it | 10 | 9 | Gossamer Heartwood (703) |  |  |  | implemented |
| 195 | **Araquanid Lv 56** `EW_C10_STATIC_2` | wild battle, catch it | 10 | 9 | The Hart's Run (700) |  |  |  | implemented |
| 196 | **Crawdaunt Lv 56** `EW_C10_STATIC_3` | wild battle, catch it | 10 | 9 | Frostfang Pass 2F (705) |  |  |  | implemented |
| 197 | **Kabutops Lv 56** `EW_C10_STATIC_4` | wild battle, catch it | 10 | 9 | Frostfang Pass (704) |  |  |  | implemented |
| 198 | **Skrelp Lv 56** `EW_C10_TRADE_1` | trade | 10 | 9 | Bailey Quartermaster, Whalebone Keep - Bailey (305) |  |  |  | implemented |
| 199 | **Makuhita Lv 56** `EW_C10_TRADE_2` | trade | 10 | 9 | Net Row Brawler, Rimeholt - Net Row (314) |  |  |  | implemented |
| 200 | **Nidoranfe Lv 56** `EW_C10_TRADE_3` | trade | 10 | 9 | Net Row Breeder, Rimeholt - Net Row (314) |  |  |  | implemented |
| 201 | **Nymble Lv 56** `EW_C10_TRADE_4` | trade | 10 | 9 | Snowbriar Locksmith, Snowbriar (710) |  |  |  | implemented |
| 202 | **Shedinja Lv 63** `FV_SHEDINJA` | gift | 11 | 10 | Fernveil, the Veil-Gate Shrine (after the B-Rank) (530) |  | the user's call (2026-12-21): Shedinja is the one complete counter allowed, as a Fernveil reward in Act III |  | implemented |
| 203 | **Lapras "Saga" Lv 45 (WATERABSORB)** — FREEZEDRY, SPARKLINGARIA, THUNDERBOLT, ICESHARD `IS_RANK_LAPRAS` | gift | 11 |  | Mead Hall of Rimeholt () | Reach Sagaborn in the Tally | Freeze-Dry Lapras: hits Water types super-effectively in an Isenmar full of them |  | implemented |
| 204 | **Sawsbuck Lv 48 (SAPSIPPER)** `IS_WHITE_STAG` | wild battle, catch it | 11 |  | the Northern Rimewood (701) | Corner the white stag at dawn | Sap Sipper Sawsbuck; the winter coat is cosmetic (Essentials sets the season form) but the stag is the point | The White Stag `IS_WHITE_STAG` | implemented |
| 205 | **Cetoddle Lv 46 (THICKFAT)** — ICESHARD, ICICLECRASH, BODYSLAM, YAWN `IS_CETODDLE` | gift | 11 |  | Lake Rime (300) | Stand your ground against the Old Bull | Thick Fat Ice type with Ice Shard; a calf of the Old Bull | The Harpoon Rite `IS_HARPOON_RITE` | implemented |
| 206 | **Tatsugiri Lv 48 (COMMANDER)** — MUDDYWATER, DRAGONPULSE, ICYWIND, NASTYPLOT `IS_TATSUGIRI` | gift | 11 |  | the ice-fishing flats, Rimeholt (300) | Land the bite Torstein waited eleven years for | Dragon/Water with Commander for doubles | Eleven Years at One Hole `IS_ELEVEN_YEARS` | implemented |
| 207 | **Cetitan "the Old Bull" Lv 52 (THICKFAT)** — ICICLECRASH, LIQUIDATION, BODYSLAM, YAWN `IS_OLD_BULL` | boss battle (guards a reward; doesn't join) | 11 |  | the ice-hole by Tower Two, Rimeholt (at dusk) (300) | Stand your ground: beat the Old Bull; it is never caught | The rite's boss: nobody harpoons it. Its calf (IS_CETODDLE) joins you after. | The Harpoon Rite `IS_HARPOON_RITE` | implemented |
| 208 | **Roggenrola Lv 60** `BOX_C11_TOG_1` | gift | 11 | 10 | The Skaldfast Lamps, Skaldfast - Outer Walls (921) |  | the reward of a puzzle box; the line's floor is at or under 10 badges |  | implemented |
| 209 | **Aron Lv 60** `BOX_C11_DIA_2` | gift | 11 | 10 | The Glass Dunes Dials, The Glass Dunes (926) |  | the reward of a puzzle box; the line's floor is at or under 10 badges |  | implemented |
| 210 | **Onix Lv 60** `EW_C11_GIFT_1` | gift | 11 | 10 | Siege Camp Engineer, Ashkaar Siege Camp (924) |  |  |  | implemented |
| 211 | **Rotom Lv 60** `EW_C11_GIFT_2` | gift | 11 | 10 | Mast Ward Mechanic, Skyreach - Mast Ward (320) |  |  |  | implemented |
| 212 | **Omastar Lv 60** `EW_C11_STATIC_1` | wild battle, catch it | 11 | 10 | The Mast Glacier (721) |  |  |  | implemented |
| 213 | **Barbaracle Lv 60** `EW_C11_STATIC_2` | wild battle, catch it | 11 | 10 | Stillwater (728) |  |  |  | implemented |
| 214 | **Tinkatink Lv 60** `EW_C11_TRADE_1` | trade | 11 | 10 | Gantry Smuggler, Skyreach - Smugglers' Gantry (326) |  |  |  | implemented |
| 215 | **Klefki Lv 50 (PRANKSTER)** `ZE_KLEFKI` | gift | 12 |  | Anchorhold (730) | Hide the key-ring from the embargo inspectors | Prankster Steel/Fairy screen-setter | Cut Loose `ZE_COURIER` | implemented |
| 216 | **Aipom Lv 64** `BOX_C12_TOG_1` | gift | 12 | 11 | The Antumbra Threshold Lamps, Antumbra Threshold (743) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 217 | **Dewpider Lv 64** `BOX_C12_DIA_2` | gift | 12 | 11 | The Looking-Glass Wood Dials, The Looking-Glass Wood (752) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 218 | **Chinchou Lv 64** `BOX_C12_SEQ_3` | gift | 12 | 11 | The Conductors' Causeway Bells, Conductors' Causeway (740) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 219 | **Taillow Lv 64** `BOX_C12_RID_4` | gift | 12 | 11 | The Palace of Glass Riddle Stone, Palace of Glass - Gate of Veils (347) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 220 | **Exeggcute Lv 64** `BOX_C12_LOG_5` | gift | 12 | 11 | The Lucent Statues, Lucent - Tribunal Ward (343) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 221 | **Mimikyu Lv 64** `BOX_C12_SWA_6` | gift | 12 | 11 | The Lucent Pedestals, Lucent - Athenaeum Quarter (340) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 222 | **Durant Lv 64** `BOX_C12_LEV_7` | gift | 12 | 11 | The Wired Wood Levers, The Wired Wood (741) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 223 | **Grubbin Lv 64** `BOX_C12_TOG_8` | gift | 12 | 11 | The Glassmere Lamps, Glassmere (753) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 224 | **Helioptile Lv 64** `BOX_C12_DIA_9` | gift | 12 | 11 | The Stormwatch Spire Roof Dials, Stormwatch Spire Roof (746) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 225 | **Misdreavus Lv 64** `BOX_C12_SEQ_10` | gift | 12 | 11 | The Lucent Athenaeum Bells, Lucent Athenaeum - Sealed Stacks (345) |  | the reward of a puzzle box; the line's floor is at or under 11 badges |  | implemented |
| 226 | **Oranguru Lv 64** `EW_C12_GIFT_1` | gift | 12 | 11 | Glassmere Sage, Glassmere (753) |  |  |  | implemented |
| 227 | **Silicobra Lv 64** `EW_C12_GIFT_2` | gift | 12 | 11 | Mirror City Busker, The Speculum - Mirror City (346) |  |  |  | implemented |
| 228 | **Shuppet Lv 64** `EW_C12_GIFT_3` | gift | 12 | 11 | Athenaeum Archivist, Lucent - Athenaeum Quarter (340) |  |  |  | implemented |
| 229 | **Spearow Lv 64** `EW_C12_GIFT_4` | gift | 12 | 11 | Tribunal Clerk, Lucent - Tribunal Ward (343) |  |  |  | implemented |
| 230 | **Shuckle Lv 64** `EW_C12_GIFT_5` | gift | 12 | 11 | Verdigris Brewer, Verdigris (750) |  |  |  | implemented |
| 231 | **Nidoranma Lv 64** `EW_C12_GIFT_6` | gift | 12 | 11 | Gate of Veils Warden, Palace of Glass - Gate of Veils (347) |  |  |  | implemented |
| 232 | **Aggron Lv 64** `EW_C12_STATIC_1` | wild battle, catch it | 12 | 11 | Stormwatch Spire Roof (746) |  |  |  | implemented |
| 233 | **Cofagrigus Lv 64** `EW_C12_STATIC_2` | wild battle, catch it | 12 | 11 | Lucent Athenaeum - Sealed Stacks (345) |  |  |  | implemented |
| 234 | **Galvantula Lv 64** `EW_C12_STATIC_3` | wild battle, catch it | 12 | 11 | Conductors' Causeway (740) |  |  |  | implemented |
| 235 | **Aromatisse Lv 64** `EW_C12_STATIC_4` | wild battle, catch it | 12 | 11 | The Wired Wood (741) |  |  |  | implemented |
| 236 | **Heliolisk Lv 64** `EW_C12_STATIC_5` | wild battle, catch it | 12 | 11 | Stormwatch Spire 1F (744) |  |  |  | implemented |
| 237 | **Sizzlipede Lv 64** `EW_C12_TRADE_1` | trade | 12 | 11 | Verdigris Inventor, Verdigris (750) |  |  |  | implemented |
| 238 | **Swablu Lv 64** `EW_C12_TRADE_2` | trade | 12 | 11 | Glassmere Fisher, Glassmere (753) |  |  |  | implemented |
| 239 | **Passimian Lv 64** `EW_C12_TRADE_3` | trade | 12 | 11 | Veil Gate Herdsman, Palace of Glass - Gate of Veils (347) |  |  |  | implemented |
| 240 | **Rhyhorn Lv 64** `EW_C12_TRADE_4` | trade | 12 | 11 | Mirror City Sculptor, The Speculum - Mirror City (346) |  |  |  | implemented |
| 241 | **Froakie Lv 67 (TORRENT)** `FV_FROAKIE` | gift | 13 | 12 | Fernveil, the Veil-Gate Shrine (12 badges) (530) |  | a starter line, the user's call for the start of Act IV (2026-12-19); Torrent, and the Mega stone waits for 16 |  | implemented |
| 242 | **Hatenna Lv 54 (MAGICBOUNCE)** `AN_HATENNA` | gift | 13 |  | the Antumbra Threshold (743) | Open the umbrella indoors (which is outdoors) | Magic Bounce Hatterene line | It Keeps the Rain In `AN_UMBRELLA` | implemented |
| 243 | **Kadabra Lv 67** `RB_CRAGHOLM_KADABRA` | gift | 13 | 12 | Cragholm Lift Galleries, the gallery scholar (363) |  | Psychic, at its line's floor (12); the Abra line could not be had before |  | implemented |
| 244 | **Dondozo Lv 69** `RB_DARKGLASS_DONDOZO` | wild battle, catch it | 13 | 12 | Darkglass Mine B1F, the flooded chamber (785) |  | Water, at its line's floor (12); could not be had before (it pairs with the Act III Tatsugiri) |  | implemented |
| 245 | **Farigiraf Lv 67** `BOX_C13_TOG_1` | gift | 13 | 12 | The Dreaming Quarter Lamps, The Dreaming Quarter (768) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 246 | **Gothita Lv 67** `BOX_C13_DIA_2` | gift | 13 | 12 | The Yesterday's Road Dials, Yesterday's Road (772) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 247 | **Solosis Lv 67** `BOX_C13_SEQ_3` | gift | 13 | 12 | The Spinefall Gorge Bells, Spinefall Gorge (761) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 248 | **Cleffa Lv 67** `BOX_C13_RID_4` | gift | 13 | 12 | The Geode Hollow Riddle Stone, Geode Hollow (764) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 249 | **Happiny Lv 67** `BOX_C13_LOG_5` | gift | 13 | 12 | The Geode Hollow B1F Statues, Geode Hollow B1F (765) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 250 | **Starly Lv 67** `BOX_C13_SWA_6` | gift | 13 | 12 | The Vertebrae Pedestals, The Vertebrae (773) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 251 | **Tyrogue Lv 67** `BOX_C13_LEV_7` | gift | 13 | 12 | The Obsidian Barrows Levers, The Obsidian Barrows (760) |  | the reward of a puzzle box; the line's floor is at or under 12 badges |  | implemented |
| 252 | **Glimmet Lv 67** `EW_C13_GIFT_1` | gift | 13 | 12 | Cragholm Gem-Cutter, Cragholm (360) |  |  |  | implemented |
| 253 | **Alakazam Lv 67** `EW_C13_STATIC_1` | wild battle, catch it | 13 | 12 | Yesterday's Road (772) |  |  |  | implemented |
| 254 | **Hippopotas Lv 67** `EW_C13_TRADE_1` | trade | 13 | 12 | Vigil Lamplighter, Vigil (770) |  |  |  | implemented |
| 255 | **Smeargle "Brush" Lv 70 (TECHNICIAN)** — palettes: sea / night / dawn / earth `EL_SMEARGLE` | gift | 14 | 12 | Lantern Theatre paint loft, Saltmere (145) | Choose the colours of the backdrop (Ch2); Brush joins at 12 seals | Coverage of your choice plus Sketch and Technician; no Fire or Grass palette before Tamsin and Marisol (Revision 16) | Something Bigger to Paint `EL_BRUSH_COMES_HOME` | implemented |
| 256 | **Galarian Yamask Lv 60 (WANDERINGSPIRIT)** `OS_YAMASK` | gift | 14 |  | Vigil (770) | Hold the dead Elector's last election | Galarian Yamask (Ground/Ghost) for Runerigus | The Unquiet Elector `OS_UNQUIET_ELECTOR` | implemented |
| 257 | **Indeedee Lv 70 (PSYCHICSURGE)** `AN_INDEEDEE` | gift | 14 | 12 | Glassmere (753) | Choose between two husbands | Psychic Surge setter that came back 'reversed' (the female form, male household); A-band in doubles, so Act IV (12 seals) | Your Other Half `AN_OTHER_HALF` | implemented |
| 258 | **Pinsir "Old Pincer" Lv 78 (MOXIE)** — XSCISSOR, CLOSECOMBAT, STONEEDGE, SWORDSDANCE `EL_OLD_PINCER` | boss battle (guards a reward; doesn't join) | 14 | 16 | Gossamer Heartwood, the great sap tree (703) | Free the Heartwood's sap tree (the Woodward's request) | Reborn's Pinsir fight, grown old; it drops the Pinsirite it has been clutching | The Old Pincer `EL_OLD_PINCER` | implemented |
| 259 | **Vulpix Lv 71** `RB_GRAVENMOOR_VULPIX` | gift | 14 | 13 | Gravenmoor, the foxfire lamplighter (380) |  | Fire, at its line's floor (12); only Velmora's Ice Vulpix could be had before |  | implemented |
| 260 | **Duskull Lv 71** `BOX_C14_TOG_1` | gift | 14 | 13 | The Hindmoor Lamps, Hindmoor (781) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 261 | **Aerodactyl Lv 71** `BOX_C14_DIA_2` | gift | 14 | 13 | The Darkglass Mine Dials, Darkglass Mine (784) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 262 | **Frillish Lv 71** `BOX_C14_SEQ_3` | gift | 14 | 13 | The Downflame Road Bells, Downflame Road (790) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 263 | **Diglett Lv 71** `BOX_C14_RID_4` | gift | 14 | 13 | The Duneholt Undersands Riddle Stone, Duneholt Undersands (783) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 264 | **Drilbur Lv 71** `BOX_C14_LOG_5` | gift | 14 | 13 | The Stonesleep Statues, Stonesleep (788) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 265 | **Gligar Lv 71** `BOX_C14_SWA_6` | gift | 14 | 13 | The Darkglass Mine B1F Pedestals, Darkglass Mine B1F (785) |  | the reward of a puzzle box; the line's floor is at or under 13 badges |  | implemented |
| 266 | **Frigibax "Sledge" Lv 35 (THERMALEXCHANGE)** — ICICLESPEAR, DRAGONCLAW, BITE, FOCUSENERGY `CH15_SLEDGE` | gift | 15 | 16 | the Rimed Sands trench-head (920) | Walk Marisol's sledges through the Steamline (:war_convoy relief or arms) | Isenmar's one dragon: it hates the cold, it hates dragons, and it pulled a sledge here out of spite |  | implemented |
| 267 | **Sinistea Lv 64 (CURSEDBODY)** `CH15_SINISTEA` | wild battle, catch it | 15 |  | Vane Hall's music room (383) | Lift the one warm cup of the tea service (V.H. AF 211) | The Antique form: the authenticity mark is the house's own |  | implemented |
| 268 | **Bronzong "Six O'Clock" Lv 66 (HEAVYMETAL)** `CH15_SIX_OCLOCK` | wild battle, catch it | 15 |  | the Barrow Sanctum (805) | Ring the Bell of AF 211 at six o'clock | Aldous, AF 211: "every evening at six" |  | implemented |
| 269 | **Gimmighoul Lv 64 (RATTLED)** — SHADOWBALL, POWERGEM, NASTYPLOT, CONFUSERAY `AN_TITHING_GIMMIGHOUL` | wild battle, catch it | 15 |  | the Gravenmoor Synod reliquary (380) | Follow the nine-coin tithe trail behind the lantern-shrine (AN_GIMMIGHOUL_COINS) | The Chest Form Gimmighoul that has been leaving tidy stacks of nine coins in the Gravenmoor collection plates |  | implemented |
| 270 | **Gastly Lv 75** `BOX_C15_TOG_1` | gift | 15 | 14 | The Barrow of the Wardens Lamps, Barrow of the Wardens (804) |  | the reward of a puzzle box; the line's floor is at or under 14 badges |  | implemented |
| 271 | **Impidimp Lv 75** `BOX_C15_DIA_2` | gift | 15 | 14 | The Noonless Road Dials, The Noonless Road (800) |  | the reward of a puzzle box; the line's floor is at or under 14 badges |  | implemented |
| 272 | **Litwick Lv 75** `BOX_C15_SEQ_3` | gift | 15 | 14 | The Hush Bells, The Hush (808) |  | the reward of a puzzle box; the line's floor is at or under 14 badges |  | implemented |
| 273 | **Pawniard Lv 75** `BOX_C15_RID_4` | gift | 15 | 14 | The Giratina's Reverse Depths Riddle Stone, Giratina's Reverse Depths (806) |  | the reward of a puzzle box; the line's floor is at or under 14 badges |  | implemented |
| 274 | **Arctozolt Lv 75** `BOX_C15_LOG_5` | gift | 15 | 14 | The Strade Works Statues, Strade Works - Foundry Floor (403) |  | the reward of a puzzle box; the line's floor is at or under 14 badges |  | implemented |
| 275 | **Dracozolt Lv 75** `EW_C15_GIFT_1` | gift | 15 | 14 | Cogsworth Restorer, Cogsworth (400) |  |  |  | implemented |
| 276 | **Elekid Lv 75** `EW_C15_GIFT_2` | gift | 15 | 14 | Cogsworth Electrician, Cogsworth (400) |  |  |  | implemented |
| 277 | **Ferroseed Lv 75** `EW_C15_GIFT_3` | gift | 15 | 14 | Cogsworth Clockmaker, Cogsworth (400) |  |  |  | implemented |
| 278 | **Armarouge Lv 75** `EW_C15_STATIC_1` | wild battle, catch it | 15 | 14 | The Noonless Road (800) |  |  |  | implemented |
| 279 | **Sinistcha Lv 75** `EW_C15_STATIC_2` | wild battle, catch it | 15 | 14 | The Slag Mesa (801) |  |  |  | implemented |
| 280 | **Azurill Lv 75** `EW_C15_TRADE_1` | trade | 15 | 14 | Slag Mesa Prospector, The Slag Mesa (801) |  |  |  | implemented |
| 281 | **Scraggy Lv 75** `EW_C15_TRADE_2` | trade | 15 | 14 | Noonless Road Wanderer, The Noonless Road (800) |  |  |  | implemented |
| 282 | **Bisharp Lv 75** `EW_C15_STATIC_3` | wild battle, catch it | 15 | 14 | The Hush (808) |  |  |  | implemented |
| 283 | **Varoom "Lugnut" Lv 40 (OVERCOAT)** `CH16_LUGNUT` | gift | 16 |  | the Workers' Canteen, Cogsworth (407) | Hear Rook out at the back table, then talk to the mechanic at the next one | "It's outgrown the lunch-tin. You look like someone with a bigger lunch-tin." |  | implemented |
| 284 | **Heatmor "Torch" Lv 67 (FLASHFIRE)** `CH16_TORCH` | wild battle, catch it | 16 |  | the Slagglass, on the Slag Mesa (801) | Interrupt it at the Durant mound | It is eating the colony one at a time, very politely |  | implemented |
| 285 | **Weezing "Clear Air" Lv 67 (NEUTRALIZINGGAS)** `CH16_CLEAR_AIR` | wild battle, catch it | 16 |  | the tallest chimney of the Smokestack Parade (811) | Climb the service ladder to the chimney's mouth | It breathes the smoke in and breathes clean air out. Nobody in Cogsworth has noticed |  | implemented |
| 286 | **Budew Lv 79** `BOX_C16_TOG_1` | gift | 16 | 15 | The Underveil Lamps, Underveil - Lantern Tiers (420) |  | the reward of a puzzle box; the line's floor is at or under 15 badges |  | implemented |
| 287 | **Charizard "Old Cinder" Lv 72 (SOLARPOWER)** — FLAMETHROWER, AIRSLASH, DRAGONPULSE, ROOST `AS_OLD_CINDER` | boss battle (guards a reward; doesn't join) | 17 | 15 | Pyre Keep, the Dragon Roosts (high roost) (248) | Climb to the high roost and fight the grieving war-Charizard | Rejuvenation's boss-guarded stones; the reward is its old war-stone (Charizardite X), not the Charizard | Old Cinder `AS_OLD_CINDER` | implemented |
| 288 | **Ursaluna Lv 83** `RB_GLOAMWOOD_URSALUNA` | wild battle, catch it | 17 | 16 | The Gloamwood Verge, at the foot of the great stair (841) |  | Ground / Normal (floor 12); its Peat Block evolution is not in the game, so it could not be had before |  | implemented |
| 289 | **Larvesta Lv 82** `BOX_C17_TOG_1` | gift | 17 | 16 | The Blindwater Lamps, The Blindwater (840) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 290 | **Munchlax Lv 82** `BOX_C17_DIA_2` | gift | 17 | 16 | The Great Tree Roots Dials, Great Tree Roots (443) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 291 | **Annihilape Lv 82** `BOX_C17_SEQ_3` | gift | 17 | 16 | The Gloamwood Verge Bells, The Gloamwood Verge (841) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 292 | **Sneasel Lv 82** `BOX_C17_RID_4` | gift | 17 | 16 | The Lightless Deep B1F Riddle Stone, Lightless Deep B1F (845) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 293 | **Basculin Lv 82** `BOX_C17_LOG_5` | gift | 17 | 16 | The Mothwell Statues, Mothwell (850) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 294 | **Dracovish Lv 82** `BOX_C17_SWA_6` | gift | 17 | 16 | The Throat Pedestals, The Throat (852) |  | the reward of a puzzle box; the line's floor is at or under 16 badges |  | implemented |
| 295 | **Finizen Lv 82** `EW_C17_GIFT_1` | gift | 17 | 16 | Mothwell Boatman, Mothwell (850) |  |  |  | implemented |
| 296 | **Honedge Lv 82** `EW_C17_GIFT_2` | gift | 17 | 16 | Gloaming Swordsmith, Gloaming (440) |  |  |  | implemented |
| 297 | **Shellder Lv 82** `EW_C17_GIFT_3` | gift | 17 | 16 | Mothwell Shellfish Seller, Mothwell (850) |  |  |  | implemented |
| 298 | **Wynaut Lv 82** `EW_C17_GIFT_4` | gift | 17 | 16 | Gloaming Child, Gloaming (440) |  |  |  | implemented |
| 299 | **Sneasler Lv 82** `EW_C17_STATIC_1` | wild battle, catch it | 17 | 16 | The Inverted Ward (848) |  |  |  | implemented |
| 300 | **Clodsire Lv 82** `EW_C17_STATIC_2` | wild battle, catch it | 17 | 16 | The Throat (852) |  |  |  | implemented |
| 301 | **Ceruledge Lv 82** `EW_C17_STATIC_3` | wild battle, catch it | 17 | 16 | Lightless Deep (844) |  |  |  | implemented |
| 302 | **Politoed Lv 82** `EW_C17_STATIC_4` | wild battle, catch it | 17 | 16 | The Blindwater (840) |  |  |  | implemented |
| 303 | **Bounsweet Lv 82** `EW_C17_TRADE_1` | trade | 17 | 16 | Gloaming Fruit-Seller, Gloaming (440) |  |  |  | implemented |
| 304 | **Bunnelby Lv 82** `EW_C17_TRADE_2` | trade | 17 | 16 | Mothwell Gardener, Mothwell (850) |  |  |  | implemented |
| 305 | **Cottonee Lv 82** `EW_C17_TRADE_3` | trade | 17 | 16 | Gloamwood Weaver, The Gloamwood Verge (841) |  |  |  | implemented |
| 306 | **Poltchageist Lv 72 (HOSPITALITY)** `NA_POLTCHAGEIST` | gift | 18 |  | the Moon Market, Underveil (423) | Brew Larch's kelp tea for the Sweetrot vendors | Grass/Ghost with Hospitality; pays off running gag 1 | Sweetrot `NA_SWEETROT` | implemented |
| 307 | **Kangaskhan "The Matriarch" Lv 78 (SCRAPPY)** — DOUBLEEDGE, DRAINPUNCH, SUCKERPUNCH, FAKEOUT `IS_CAUSEWAY_MATRIARCH` | boss battle (guards a reward; doesn't join) | 18 | 16 | the Frostflat Causeway, the old cairn (low tide) (560) | Talk to her on the causeway's crown and prove you're worth the road | the strongest Mega Stone in the game (Parental Bond) behind the toughest wild boss, at 16 badges | The Causeway Matriarch `IS_CAUSEWAY_MATRIARCH` | implemented |
| 308 | **Kingambit Lv 86** `RB_RIMED_KINGAMBIT` | wild battle, catch it | 18 | 17 | The Rimed Sands, holding the mine road (920) |  | Dark / Steel (floor 12); Bisharp's evolution is not in the game, so it could not be had before |  | implemented |
| 309 | **Machop Lv 85** `BOX_C18_TOG_1` | gift | 18 | 17 | The Wyrmrest Lamps, Wyrmrest (460) |  | the reward of a puzzle box; the line's floor is at or under 17 badges |  | implemented |
| 310 | **Flittle Lv 85** `BOX_C18_DIA_2` | gift | 18 | 17 | The Observers' Mesa Dials, The Observers' Mesa (929) |  | the reward of a puzzle box; the line's floor is at or under 17 badges |  | implemented |
| 311 | **Haxorus Lv 89 (MOLDBREAKER)** — OUTRAGE, EARTHQUAKE, IRONTAIL, DRAGONDANCE `AS_BOSS_HAXORUS` | boss battle (guards a reward; doesn't join) | 19 |  | Wyrmrest Proving Ground (460) |  | The Legate's veteran proving-ground dragon for Ashkaar's final trial | Dragonsworn `AS_DRAGONSWORN` | implemented |
| 312 | **Eevee Lv 70 (ADAPTABILITY)** — LASTRESORT, STOREDPOWER, SHADOWBALL, QUICKATTACK `CR_OCTAVE_EEVEE` | gift | 20 |  | the Glassfall Memorial Garden, Crownhaven (489) | Win the Octave's gauntlet: all eight singers in the order you helped them, then Vesper's Eevee | Knows Last Resort for the Eevium Z (Extreme Evoboost) and can still become any Eeveelution | The Eevee Octave `CR_OCTAVE` | implemented |
| 313 | **Meloetta "Prima Donna" Lv 85** `PG_MELOETTA` | boss battle (guards a reward; doesn't join) | 22 |  | the Crownhaven Opera Hall (Opening Night) () |  | Gym 1 callback: Dorian's muse, at full power, on a Standing Ovation stage | Crownhaven Encore `PG_MELOETTA` | implemented |
| 314 | **Okidogi Lv 84** `PG_OKIDOGI` | boss battle (guards a reward; doesn't join) | 22 |  | Elowen's the north border stone () |  |  | The Masks of Gloamwood `PG_OGERPON` | implemented |
| 315 | **Munkidori Lv 84** `PG_MUNKIDORI` | boss battle (guards a reward; doesn't join) | 22 |  | Elowen's the east border stone () |  |  | The Masks of Gloamwood `PG_OGERPON` | implemented |
| 316 | **Fezandipiti Lv 84** `PG_FEZANDIPITI` | boss battle (guards a reward; doesn't join) | 22 |  | Elowen's the south border stone () |  |  | The Masks of Gloamwood `PG_OGERPON` | implemented |
| 317 | **Ogerpon Lv 88** `PG_OGERPON` | boss battle, then it joins | 22 |  | the Bride Grove (708), under the Bride Tree () |  | It joins the party only here (continuity fix 3): caught on the last bar, or it follows you home after a win | The Masks of Gloamwood `PG_OGERPON` | implemented |
| 318 | **Pecharunt Lv 86** `PG_PECHARUNT` | boss battle (guards a reward; doesn't join) | 22 |  | the Lightless Deep, under the Moon Market () |  |  | The Bitter Mochi Seal `PG_PECHARUNT` | implemented |
| 319 | **Regirock Lv 84** `PG_REGIROCK` | boss battle (guards a reward; doesn't join) | 22 |  | Stonesleep (788), the west chamber () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 320 | **Regice Lv 84** `PG_REGICE` | boss battle (guards a reward; doesn't join) | 22 |  | the Whalebone Vault (308) () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 321 | **Registeel Lv 84** `PG_REGISTEEL` | boss battle (guards a reward; doesn't join) | 22 |  | the Cogsworth core () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 322 | **Regieleki Lv 86** `PG_REGIELEKI` | boss battle (guards a reward; doesn't join) | 22 |  | the Static Tunnels, the electromagnet chamber () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 323 | **Regidrago Lv 86** `PG_REGIDRAGO` | boss battle (guards a reward; doesn't join) | 22 |  | the Wyrmscar, the dragon-fang chamber () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 324 | **Regigigas Lv 90** `PG_REGIGIGAS` | boss battle (guards a reward; doesn't join) | 22 |  | the Aurelia Ruin Vault () |  |  | The Stonesleep Braille `PG_REGIS` | implemented |
| 325 | **Uxie Lv 84** `PG_UXIE` | boss battle (guards a reward; doesn't join) | 22 |  | Mirror Mere (Lucent): Knowledge () |  |  | The Three Mirror Lakes `PG_LAKES` | implemented |
| 326 | **Mesprit Lv 84** `PG_MESPRIT` | boss battle (guards a reward; doesn't join) | 22 |  | Lake Rime (300): Emotion () |  |  | The Three Mirror Lakes `PG_LAKES` | implemented |
| 327 | **Azelf Lv 84** `PG_AZELF` | boss battle (guards a reward; doesn't join) | 22 |  | Lake Sallow (650): Will () |  |  | The Three Mirror Lakes `PG_LAKES` | implemented |
| 328 | **Typenull "Null" Lv 82** `PG_TYPENULL` | gift | 22 |  | the Directorate Black Site, the cradle () |  | The Ch10 promise (S180 TYPE_NULL_GIFT), kept at last: it remembers the PC's badge case | Project NULL, Unmasked `PG_TYPENULL` | implemented |
| 329 | **Genesect Lv 88** `PG_GENESECT` | boss battle (guards a reward; doesn't join) | 22 |  | the Black Site archive, the prototype bay () |  |  | Project NULL, Unmasked `PG_TYPENULL` | implemented |
| 330 | **Kubfu Lv 80** `PG_KUBFU` | gift | 22 |  | the Iron Pit, after five rounds () |  | Replaces the banned Act IV gift; both scroll towers open with it | The Pit-Dojo Scrolls `PG_KUBFU` | implemented |
| 331 | **Heatran Lv 86** `PG_ROAM_HEATRAN` | boss battle (guards a reward; doesn't join) | 22 |  | Brann: the Cinderhorn caldera (664) () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 332 | **Darkrai Lv 86** `PG_ROAM_DARKRAI` | boss battle (guards a reward; doesn't join) | 22 |  | Ysolde: Vane Hall, the music room () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 333 | **Cresselia Lv 86** `PG_ROAM_CRESSELIA` | boss battle (guards a reward; doesn't join) | 22 |  | Ysolde: the Dreaming Quarter (768) () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 334 | **Articuno Lv 85** `PG_ROAM_ARTICUNO` | boss battle (guards a reward; doesn't join) | 22 |  | Odessa: the Hoarwood () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 335 | **Zapdos Lv 85** `PG_ROAM_ZAPDOS` | boss battle (guards a reward; doesn't join) | 22 |  | Odessa: the Stormfront () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 336 | **Moltres Lv 85** `PG_ROAM_MOLTRES` | boss battle (guards a reward; doesn't join) | 22 |  | Odessa: the Cinderhorn () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 337 | **Latias Lv 86** `PG_ROAM_LATIAS` | boss battle (guards a reward; doesn't join) | 22 |  | Marisol: the Hallow Strait (900) () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 338 | **Latios Lv 86** `PG_ROAM_LATIOS` | boss battle (guards a reward; doesn't join) | 22 |  | Marisol: the Hallow Strait (901) () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 339 | **Manaphy Lv 84** `PG_ROAM_MANAPHY` | boss battle (guards a reward; doesn't join) | 22 |  | Marisol: the Hallow Strait seabed () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 340 | **Diancie Lv 85** `PG_ROAM_DIANCIE` | boss battle (guards a reward; doesn't join) | 22 |  | Celestine: the Gloamwood () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 341 | **Shaymin Lv 84** `PG_ROAM_SHAYMIN` | boss battle (guards a reward; doesn't join) | 22 |  | Celestine: the Gloamwood clearing () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 342 | **Celebi Lv 84** `PG_ROAM_CELEBI` | boss battle (guards a reward; doesn't join) | 22 |  | Celestine: the oldest tree in the Gloamwood () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 343 | **Deoxys Lv 88** `PG_ROAM_DEOXYS` | boss battle (guards a reward; doesn't join) | 22 |  | Bastian: the meteor in the Crystal Cavern () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 344 | **Raikou Lv 85** `PG_ROAM_RAIKOU` | boss battle (guards a reward; doesn't join) | 22 |  | Rook: the Static Tunnels () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 345 | **Entei Lv 85** `PG_ROAM_ENTEI` | boss battle (guards a reward; doesn't join) | 22 |  | Sahar: the Undersands road () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 346 | **Suicune Lv 85** `PG_ROAM_SUICUNE` | boss battle (guards a reward; doesn't join) | 22 |  | Anja: Lake Rime at dawn () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 347 | **Cobalion Lv 86** `PG_ROAM_COBALION` | boss battle (guards a reward; doesn't join) | 22 |  | Kaito: the shafts above the Iron Pit () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 348 | **Terrakion Lv 86** `PG_ROAM_TERRAKION` | boss battle (guards a reward; doesn't join) | 22 |  | Kaito: the Long Drop () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 349 | **Virizion Lv 86** `PG_ROAM_VIRIZION` | boss battle (guards a reward; doesn't join) | 22 |  | Juno: the Royal Chase () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 350 | **Victini Lv 84** `PG_ROAM_VICTINI` | boss battle (guards a reward; doesn't join) | 22 |  | Dorian: the Lantern Theatre's lucky seat () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 351 | **Jirachi Lv 84** `PG_ROAM_JIRACHI` | boss battle (guards a reward; doesn't join) | 22 |  | Tamsin: a wish-tag on the Lantern Rope () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 352 | **Zeraora Lv 86** `PG_ROAM_ZERAORA` | boss battle (guards a reward; doesn't join) | 22 |  | Magnus: the Cogsworth grid at night () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 353 | **Hoopa Lv 86** `PG_ROAM_HOOPA` | boss battle (guards a reward; doesn't join) | 22 |  | Nyx: a ring for sale in the Moon Market () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 354 | **Volcanion Lv 86** `PG_ROAM_VOLCANION` | boss battle (guards a reward; doesn't join) | 22 |  | Sigrun: the Scaldwater vents () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 355 | **Marshadow Lv 86** `PG_ROAM_MARSHADOW` | boss battle (guards a reward; doesn't join) | 22 |  | Corvin: the Quiet Ward's shadows () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 356 | **Mew Lv 84** `PG_ROAM_MEW` | boss battle (guards a reward; doesn't join) | 22 |  | Ilsa: a thought nobody in Lucent is thinking () |  |  | Roamers, Guardians and Encores `PG_ROAMERS` | implemented |
| 357 | **Kyogre Lv 95** `PG_KYOGRE` | boss battle (guards a reward; doesn't join) | 22 |  | the Vault Depths under Whalebone Keep (318): Anja () |  |  | The Thawed Sea and the Deep Seams `PG_WEATHER_TRIO` | implemented |
| 358 | **Groudon Lv 95** `PG_GROUDON` | boss battle (guards a reward; doesn't join) | 22 |  | the Duneholt Undersands (783): Sahar () |  |  | The Thawed Sea and the Deep Seams `PG_WEATHER_TRIO` | implemented |
| 359 | **Rayquaza Lv 98** `PG_RAYQUAZA` | boss battle (guards a reward; doesn't join) | 22 |  | the Skyreach summit () |  |  | The Thawed Sea and the Deep Seams `PG_WEATHER_TRIO` | implemented |
| 360 | **Zekrom Lv 95** `PG_ZEKROM` | boss battle (guards a reward; doesn't join) | 22 |  | the Stormwatch Spire roof (746): Rook () |  |  | Ideals, Truth and the Husk `PG_TAO_TRIO` | implemented |
| 361 | **Reshiram Lv 95** `PG_RESHIRAM` | boss battle (guards a reward; doesn't join) | 22 |  | the Wyrmscar depths: Sigrun tests you first () |  |  | Ideals, Truth and the Husk `PG_TAO_TRIO` | implemented |
| 362 | **Kyurem Lv 98** `PG_KYUREM` | boss battle (guards a reward; doesn't join) | 22 |  | the Frostfang core () |  |  | Ideals, Truth and the Husk `PG_TAO_TRIO` | implemented |
| 363 | **Giratina Lv 98** `PG_GIRATINA` | boss battle (guards a reward; doesn't join) | 22 |  | the Distortion Core (910) () |  |  | The Distortion Core `PG_GIRATINA` | implemented |
| 364 | **Zygarde Lv 98 (POWERCONSTRUCT)** `PG_ZYGARDE` | boss battle (guards a reward; doesn't join) | 22 |  | Harlan's plinth (Crownhaven) () |  |  | The Order `PG_ZYGARDE` | implemented |
| 365 | **Arceus Lv 100** `PG_ARCEUS` | boss battle (guards a reward; doesn't join) | 22 |  | the Prism Arena, on the Ring () |  |  | What Was Lent `PG_ARCEUS` | implemented |
| 366 | **Glastrier Lv 93** `PG_GLASTRIER` | boss battle (guards a reward; doesn't join) | 22 |  | the Hoarwood (701): Anja's half of the song () |  |  | Crown of the Hoarwood `PG_CALYREX` | implemented |
| 367 | **Spectrier Lv 93** `PG_SPECTRIER` | boss battle (guards a reward; doesn't join) | 22 |  | the Obsidian Barrows (760): Ysolde's half () |  |  | Crown of the Hoarwood `PG_CALYREX` | implemented |
| 368 | **Calyrex Lv 93** `PG_CALYREX` | boss battle (guards a reward; doesn't join) | 22 |  | the Hoarwood's old harvest field (701) () |  |  | Crown of the Hoarwood `PG_CALYREX` | implemented |
| 369 | **Nihilego Lv 92** `PG_NIHILEGO` | boss battle (guards a reward; doesn't join) | 22 |  | Gravenmoor Rift Core () |  |  | The Eleven Bleed Rifts `PG_UBS` | implemented |
| 370 | **Poipole Lv 92** `PG_POIPOLE` | boss battle (guards a reward; doesn't join) | 22 |  | The Eleventh Bleed Rift () |  |  | The Eleven Bleed Rifts `PG_UBS` | implemented |
| 371 | **Tapukoko Lv 92** `PG_TAPUKOKO` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall East Monolith () |  |  | Guardians of the Shardfall `PG_TAPUS` | implemented |
| 372 | **Tapulele Lv 92** `PG_TAPULELE` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall North Monolith () |  |  | Guardians of the Shardfall `PG_TAPUS` | implemented |
| 373 | **Tapubulu Lv 92** `PG_TAPUBULU` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall South Monolith () |  |  | Guardians of the Shardfall `PG_TAPUS` | implemented |
| 374 | **Tapufini Lv 92** `PG_TAPUFINI` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall West Monolith () |  |  | Guardians of the Shardfall `PG_TAPUS` | implemented |
| 375 | **Wochien Lv 93** `PG_WOCHIEN` | boss battle (guards a reward; doesn't join) | 22 |  | Elowen Ruin Shrine () |  |  | The Four Cursed Stakes of Aurelius `PG_RUIN_QUARTET` | implemented |
| 376 | **Chienpao Lv 93** `PG_CHIENPAO` | boss battle (guards a reward; doesn't join) | 22 |  | Isenmar Ruin Shrine () |  |  | The Four Cursed Stakes of Aurelius `PG_RUIN_QUARTET` | implemented |
| 377 | **Tinglu Lv 93** `PG_TINGLU` | boss battle (guards a reward; doesn't join) | 22 |  | Ossaria Ruin Shrine () |  |  | The Four Cursed Stakes of Aurelius `PG_RUIN_QUARTET` | implemented |
| 378 | **Chiyu Lv 93** `PG_CHIYU` | boss battle (guards a reward; doesn't join) | 22 |  | Ashkaar Ruin Shrine () |  |  | The Four Cursed Stakes of Aurelius `PG_RUIN_QUARTET` | implemented |
| 379 | **Walkingwake Lv 94** `PG_WALKINGWAKE` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall Deep Crater (Past Echo) () |  |  | Prism Echoes `PG_PARADOX` | implemented |
| 380 | **Ironleaves Lv 94** `PG_IRONLEAVES` | boss battle (guards a reward; doesn't join) | 22 |  | Shardfall Deep Crater (Future Echo) () |  |  | Prism Echoes `PG_PARADOX` | implemented |
| 381 | **Dialga Lv 98** `PG_DIALGA` | boss battle (guards a reward; doesn't join) | 22 |  | Creation Anomaly (Temporal Rift) () |  |  | Echoes of Distant Worlds `PG_BOX_LEGENDS` | implemented |
| 382 | **Palkia Lv 98** `PG_PALKIA` | boss battle (guards a reward; doesn't join) | 22 |  | Creation Anomaly (Spatial Rift) () |  |  | Echoes of Distant Worlds `PG_BOX_LEGENDS` | implemented |
| 383 | **Necrozma Lv 98** `PG_NECROZMA` | boss battle (guards a reward; doesn't join) | 22 |  | Light Anomaly (Prism Rift) () |  |  | Echoes of Distant Worlds `PG_BOX_LEGENDS` | implemented |
