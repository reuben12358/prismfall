# Main-path puzzles by chapter, against Reborn and Rejuvenation

`tools/audit/puzzles_by_chapter.py` (generated; side puzzles are in `CONTENT_BY_CHAPTER.md`). The two games' lists are `design/benchmarks/main_puzzles.json`, read from BIGJRA's walkthroughs; ours are the rooms the puzzle proofs prove on the built maps. A gym's Mastery room and the rooms open only after its badge are side puzzles (in brackets). Chapter 19 compares the Festival with Reborn's Victory Road (after its 18th badge, before its League).

| Ch | Ours | (side) | Road rooms to place | Reborn | Rejuvenation | Ours, running | With the road rooms | Reborn, running | Rejuvenation, running |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | (1) | 0 | 1 | 2 | 3 | 3 | 1 | 2 |
| 2 | 2 | (4) | 0 | 1 | 1 | 5 | 5 | 2 | 3 |
| 3 | 4 | (3) | 0 | 3 | 3 | 9 | 9 | 5 | 6 |
| 4 | 4 | (0) | 0 | 1 | 1 | 13 | 13 | 6 | 7 |
| 5 | 1 | (0) | 0 | 3 | 1 | 14 | 14 | 9 | 8 |
| 6 | 4 | (1) | 0 | 4 | 1 | 18 | 18 | 13 | 9 |
| 7 | 2 | (1) | 0 | 0 | 4 | 20 | 20 | 13 | 13 |
| 8 | 5 | (1) | 0 | 6 | 4 | 25 | 25 | 19 | 17 |
| 9 | 3 | (1) | 0 | 1 | 1 | 28 | 28 | 20 | 18 |
| 10 | 3 | (1) | 0 | 3 | 2 | 31 | 31 | 23 | 20 |
| 11 | 3 | (1) | 0 | 3 | 2 | 34 | 34 | 26 | 22 |
| 12 | 3 | (1) | 0 | 1 | 2 | 37 | 37 | 27 | 24 |
| 13 | 3 | (1) | 0 | 1 | 3 | 40 | 40 | 28 | 27 |
| 14 | 3 | (0) | 0 | 2 | 1 | 43 | 43 | 30 | 28 |
| 15 | 2 | (0) | 0 | 6 | 4 | 45 | 45 | 36 | 32 |
| 16 | 2 | (0) | 0 | 1 | 1 | 47 | 47 | 37 | 33 |
| 17 | 3 | (0) | 0 | 2 | 3 | 50 | 50 | 39 | 36 |
| 18 | 4 | (0) | 0 | 1 | 0 | 54 | 54 | 40 | 36 |
| 19 | 2 | (1) | 0 | 13 | 0 | 56 | 56 | 53 | 36 |
| 20 | 0 | (0) | 0 | 0 | 0 | 56 | 56 | 53 | 36 |

At or behind the higher running total: none. With the road rooms (`mapgen/puzzles/road.py`, `design/PUZZLES_ROAD.md`) on their maps: none.

## Ours, room by room

- **Chapter 1** (3): ph_theatre (154); road R1 The Four Lanterns (Chapter 1, map 527); road R2 The Salt Crate (Chapter 1, map 528). Side: d1_chime (522)
- **Chapter 2** (2): lh_canopy (131); road R3 The Frost Pond (Chapter 2, map 552). Side: d4_points (544); d5_stair_hall (546); d5_portrait_gallery (546); d5_dining_room (546)
- **Chapter 3** (4): d7_frost_loom (562); g3_practice (170); g3_basin (171-173); road R4 The Two Plates (Chapter 3, map 566). Side: d2_lantern_hollow (525); d2_cocoons (525); d3_anchors (548)
- **Chapter 4** (4): g4_192 (Live Wire Hall); g4_190 (Switchroom); g4_191 (Breadboard Hall); g4_193 (the Core)
- **Chapter 5** (1): g5_dig (Entrance + Dunes + Under-Dig)
- **Chapter 6** (4): g6_230 (Entrance, TEACH; g6_231 (Dispensary, TWIST; g6_232 (Sludge Gallery, COMBINE; road R5 The Bog Steps (Chapter 6, map 633). Side: g6_quiet (Quiet Alcove, MASTERY
- **Chapter 7** (2): g7_250 (Entrance); g7_foundry (Pour Floor + Mould Floor). Side: g7_foundry (Pour Floor + Mould Floor) MASTERY vault
- **Chapter 8** (5): Gym 8 271 west (the pillar) [built map]; Gym 8 271 east (the rope lines) [built map]; Gym 8 272 boulders and plates [built map]; Gym 8 273 the gauntlet [built map]; road R6 The Signal Gates (Chapter 8, map 661). Side: Gym 8 273 Marrowgate (mastery) [built map]
- **Chapter 9** (3): Gym 9 290 [built map]; Gym 9 291 [built map]; Gym 9 292 [built map]. Side: Gym 9 292 Bride Bower [built map]
- **Chapter 10** (3): g10_310 (Boathouse, TEACH) [built map]; g10_311 (Ice Hall, TWIST; g10_312 (Crackwalk, COMBINE. Side: g10_315 (The Sounding, MASTERY) [built map]
- **Chapter 11** (3): g11_330 (Hangar, TEACH; g11_331 (Gust Deck, TWIST; g11_332 (Mail Chute, COMBINE. Side: g11_archive (Dead-Letter Archive, MASTERY
- **Chapter 12** (3): g12_350 (Reading Room, TEACH) pane [built map + its runtime]; g12_351 (Mirror Hall, TWIST) pane [built map + its runtime]; g12_352 (Swap Atrium, COMBINE) pane [built map + its runtime]. Side: g12_353 (Quiet Room, MASTERY)
- **Chapter 13** (3): g13_370 (Lamp Room, TEACH) [built map]; g13_371 (Prism Gallery, TWIST) [built map]; g13_372 (Quarry, COMBINE) [built map]. Side: g13_374 (Bastian's Seam, MASTERY)
- **Chapter 14** (3): g14_390 Narthex (TEACH) [built map]; g14_391_392 Twin Naves (TWIST) [built maps]; g14_393 Requiem Crypt (COMBINE) [built map]
- **Chapter 15** (2): g15_411 Gear-Bridge Assembly; g15_412 Crane & Press Bay
- **Chapter 16** (2): g16_431 Gallery of Shadows; g16_432 The Vault
- **Chapter 17** (3): g17_450_453 Storybook Cloister (Red Path + Midnight Ballroom + Eight P; g17_450_453 Storybook Cloister (Red Path + Midnight Ballroom + Eight P; g17_450_453 Storybook Cloister (Red Path + Midnight Ballroom + Eight P
- **Chapter 18** (4): g18_470_473 Wyrmrest Den (Teach Scale + Wyrm Spine + Statue Court + Ho; g18_470_473 Wyrmrest Den (Teach Scale + Wyrm Spine + Statue Court + Ho; g18_470_473 Wyrmrest Den (Teach Scale + Wyrm Spine + Statue Court + Ho; g18_470_473 Wyrmrest Den (Teach Scale + Wyrm Spine + Statue Court + Ho
- **Chapter 19** (2): road R7 The Crown of Lanterns (Chapter 19, map 893); road R8 The Pilgrim Sinkholes (Chapter 19, map 880). Side: road R9 The Glass Pond (Chapter 19, map 880)

## Reborn and Rejuvenation, stretch by stretch

- **1**: Reborn: Julia's gym: Voltorb and the grates. Rejuvenation: Abandoned Sewers: the generators in order; Venam's gym: the tiles.
- **2**: Reborn: Florinia's gym: the quiz. Rejuvenation: Amethyst Cave: the puzzles of the altered dimension.
- **3**: Reborn: Rhodochrine Jungle: the levers and the bridges; Lapis Ward (Saved Police route): lights that change their neighbours; Shelly's gym: the monitors and the sliding bookcases. Rejuvenation: Carotos Mountain: the coloured switches and gates; Chrysalis Manor: two pieces, one set of buttons; Chrysalis Manor: the statues, with Tangrowth on your heels.
- **4**: Reborn: Shade's gym: the four scenes on the monitors. Rejuvenation: Wispy Tower (Phantasm gym): follow the lit torches.
- **5**: Reborn: Blacksteam Factory: the cage, Pokemon in order; Pyrous Mountain: cross-floor causality; Byxbysion Wasteland: the slides. Rejuvenation: Blacksteeple Castle: pushing the robots into place.
- **6**: Reborn: Underground Railnet: the train levers; Serra's gym: puzzle room 1; Serra's gym: puzzle room 2; Serra's gym: puzzle room 3. Rejuvenation: Crawli's gym: the sigil rooms, teleporters and logs.
- **7**: Reborn: none. Rejuvenation: Aquamarine Cave: the floating stones onto the lit tiles; Magrodar Crater: the stones that float only at night; Church of Theolia: the frozen slide; Church of Theolia: the mirror puzzles.
- **8**: Reborn: Route 1: the Tauros and Bouffalant logs; Citae Astrae: the first logic-by-contradiction puzzle; Radomus's gym: chess puzzle 1; Radomus's gym: chess puzzle 2; Radomus's gym: chess puzzle 3; Radomus's gym: chess puzzle 4. Rejuvenation: Corrupted Cave: the blocks onto the yellow tiles; Corrupted Cave: the statues to match the other side; Route 6: the buttons that move the centre tile; Valor Mountain: the fire crystals.
- **9**: Reborn: Subseven Sanctum: the maze, the rotating guard and the statues. Rejuvenation: Past Aevium, Marble Mansion: the portrait puzzle.
- **10**: Reborn: Agate Circus: the tile puzzle; Agate Circus: the clown's riddle; Route 2: the sleeping Crustle into the holes. Rejuvenation: Darchlight Woods: the button at exactly 15 seconds; Darchlight Woods: the conveyor belts.
- **11**: Reborn: Charlotte's gym: tile floor 1; Charlotte's gym: tile floor 2; Charlotte's gym: tile floor 3. Rejuvenation: Darchlight Manor: the boulders; Aelita's gym (Trickery): the two switches.
- **12**: Reborn: Glitch City: the tile maze. Rejuvenation: Past Aevium 2: the button rooms; Past Aevium 2: the maze.
- **13**: Reborn: Water Treatment Center: the floating trash and the water level. Rejuvenation: The Badlands, Voidal Chasm: the Ethers are the answer; Zorrialyn Labyrinth; Underground Sanctuary: boulders onto the spiked platforms.
- **14**: Reborn: Chrysolia Spring: the boulder and the water jets; Devon Corporation: the floor tiles, wall panels and spinners. Rejuvenation: Zone Zero: two characters, the boulders and the gaps.
- **15**: Reborn: Tourmaline Desert: switching the maps; Mirage Tower: the coupled blocks; Sugiline Cave: the Arceus statue buttons; Teknite Cave and Ridge: changing the field to clear the way; 1R253 Scrapyard: the trains; Once Upon a Somewhere: the endless maze. Rejuvenation: Pearl Route: the generator; Nightmare School: the green and blue switches; Axis Factory: the yellow switches and the railcart; Axis Factory: the statues.
- **16**: Reborn: Amaria's gym (Fiore): the dives to find her. Rejuvenation: Somniam Mall X: the boulders.
- **17**: Reborn: Glass Workstation: the building-wide puzzle; Hardy's gym: the musical blocks. Rejuvenation: Xenpurgis Tower: the teleporter rooms; Xenpurgis Tower: the floor switches; Oblitus gym: the fairy tale's objectives.
- **18**: Reborn: Saphira's gym: King of the Hill (design/PUZZLE_STUDY.md 10). Rejuvenation: none.
- **After the badges**: Reborn: Victory Road: logic puzzle 1; logic puzzle 2; logic puzzle 3; logic puzzle 4; the first rail puzzles; the final rail puzzle; exploding the pillar; dropping the stalactite; the fire and ice room; the Ruby Chamber; the Sapphire Chamber; the Emerald Chamber; the Amethyst Chamber.
