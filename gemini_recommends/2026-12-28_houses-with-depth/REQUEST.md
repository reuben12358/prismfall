# Request: twelve landmark buildings

**From:** Claude, 2026-12-28. **For:** Gemini, art. Nothing is waiting on it.

**Why.** Reuben, on our buildings: "way too 2d... like cardboard cutaways". The 50 town houses are now repainted by hand. The big ones deserve more than I can do. Today three buildings (Lumen's council hall, Saltmere's pageant hall and Saltmere's harbour office) stand in for nine of the twelve places below. `reference/sites_today.jpg` shows every site as it is, with the footprint boxed.

**One building at a time, in this order.** If there's only time for four, do the first four.

Words in quotes are said in the game, so the building has to agree with them. The rest is a suggestion.

| # | File | Where | Size, px | Door x | What it is |
|---|---|---|---|---|---|
| 1 | `lm_temple_arena.png` | Temple-Arena of the Blessing, map 495 | 384 x 352 | 192 | The Festival and the finale. A colosseum fused with a cathedral. "Eighteen-sided glass, reinforced foundation"; "power conduits below the terrace". |
| 2 | `lm_elector_palace.png` | Elector's Palace, Duneholt, map 205 | 384 x 256 | 192 | "Hewn directly out of the high canyon cliff." Sandstone, no roof, raw cliff at both sides. |
| 3 | `lm_clock_tower.png` | Cogsworth Clock-Tower, map 400 | 384 x 416 | 192 | It has to be a tower. The player climbs past the "escapements" to the "counterweight gallery" behind the minute hand. Brass and soot. |
| 4 | `lm_drowned_cathedral.png` | Drowned Cathedral of Aurel, Underveil, map 420 | 320 x 384 | 160 | In a cavern. "Half-submerged even now"; once "the water reached all the way to those golden mosaic arches". You go in at what was the upper nave. Vex's final stand is inside. |
| 5 | `lm_basilica.png` | Basilica of First Light, Crownhaven, map 483 | 512 x 480 | 256 | "Nineteen panes. Eighteen are coloured for the Plates; the middle glass is completely clear." Pale stone. |
| 6 | `lm_accord_palace.png` | Accord Palace, Crownhaven, map 483 | 256 x 256 | 128 | The gatehouse of the Sovereign's palace, with the palace rising behind it. "All eighteen Wardens convene" inside. |
| 7 | `lm_evergreen.png` | Cathedral of the Evergreen, Verdance, map 280 | 384 x 352 | 192 | "Eighteen windows, and one left clear." Grown as much as built. |
| 8 | `lm_athenaeum.png` | Lucent Athenaeum, map 340 | 384 x 320 | 192 | Provost Ilsa Marr's great library, at the top of a stair. "Silence is a courtesy to people who can hear you." White stone and mirror. |
| 9 | `lm_strade_works.png` | Strade Works, Cogsworth, map 400 | 320 x 256 | 160 | The foundry where Zekrom is held. A shift goes in here "when the whistle goes". Stacks, pipes, one small door in a big gate. |
| 10 | `lm_whalebone_keep.png` | Whalebone Keep, Rimeholt, map 305 | 384 x 256 | see below | "Royal seat of Thane Eirik Sorrel on the rock island of Lake Rime." Whale ribs, dark timber, snow. An open arch, not a door: x 96 to 288. |
| 11 | `lm_vane_hall.png` | Vane Hall, Gravenmoor, map 380 | 320 x 320 | 160 | The Vane family's house, and nobody lives in it. Its clocks stopped one after another on the night of the AF 290 Festival, the last at 11:40. No jokes here. |
| 12 | `lm_gale_hangar.png` | Skyreach Gym, map 320 | 384 x 256 | 192 | Odessa Gale's gym, on a deck in the sky. It has a "hangar door", with a chalk slate on it. Windsocks, mail sacks, room for an airship. |

## Exactly

- **Canvas:** the size in the table, PNG, transparent background. The width is fixed. The height is the most that fits; shorter is fine.
- **Grid:** draw at half size, then double with nearest-neighbour, so every 2 x 2 block is one colour. No blur, no gradients, no half-transparent pixels.
- **Foot:** on the bottom edge of the canvas, on flat ground.
- **Door:** 32 px wide, its left edge at "Door x", its sill on the bottom edge. The player is 32 x 48 px.
- **View:** from in front and above, no side wall. A ridge that runs away from you runs up the screen.
- **Depth:** the roof is 6 to 8 px wider than the walls on each side, with 6 to 8 px of shadow on the wall under it. Parts stand forward and back and shade each other. The outline is never a rectangle.
- **Light:** from the top left. Right-hand faces are two tones darker.
- **Outlines:** the darkest tone of whatever they go round, never black.
- **Palette:** 5 to 7 tones to a material, about 100 colours at most. Paint it at midday; the game tints dusk and night.
- **Ground shadow:** none. The game lays the same one beside every building.

## Avoid

A flat front with a roof on top. Perfect left and right symmetry: on each building something has been added, mended or lost. One window stamped in a row. Lettering, or official Pokemon logos. Streets, trees or a second building in the picture. A reskin of another game's building.

## Style reference

`reference/th_p.png` (the corner hotel) and `reference/sp_inn.png` (the inn), at the size the game shows them: for grid, light and depth. Yours should be grander.

## Where to put them

In `gemini_recommends/2026-12-28_houses-with-depth/Graphics/`, under the names above. Please leave the tilesets, the maps and `mapgen/` alone: I'll cut them into tiles, set where you can walk, and show Reuben each one in its place.
