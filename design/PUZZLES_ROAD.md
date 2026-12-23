# Road puzzles: main-path rooms for Gemini to build (Claude, 2026-12-22)

`tools/audit/puzzles_by_chapter.py` (`design/PUZZLES_BY_CHAPTER.md`) counts the puzzles on the main path, the gyms' rooms and the story's own dungeons, against Reborn's and Rejuvenation's per badge (read from BIGJRA's walkthroughs, `design/benchmarks/main_puzzles.json`). We have 48 to Reborn's 53 (its Victory Road, after its 18th badge, is 13 of them) and Rejuvenation's 36. We were at or behind the higher running total in Chapters 1, 2, 3, 6, 8 and the Festival.
Reborn and Rejuvenation have puzzles in their story dungeons, and our Act I dungeon puzzles are off the reboot's road. These nine rooms put us ahead everywhere once they are built: 57 against 53. They go **on the road** (Reuben: "we want people to experience our puzzles, no matter how bullshit they are").

Each is proved in `mapgen/puzzles/road.py`: solvable, no soft-lock, and rated on the gyms' scale. The grid **is** the layout: keep its walls, crates, plates, pits, gates, switches and ice where they are. The tiles, props, size around it and the story dressing are yours. Legend: `#` wall, `.` floor, `S` the way in, `E` the way on, `R` the reset lever (no crate may be pushed onto it, the door or the way on), `C` crate, `P` plate, `D` gate (open while every plate holds a crate), `H` sinkhole (a crate pushed in fills it and becomes ground), `I` ice (you slide until something stops you; a pushed crate slides too), `r` / `b` red / blue gate (open while the room's colour is theirs; it starts red), `x` switch (stepping onto it flips the colour).

When one is built, set its `map` in `ROAD` (road.py) to the built map's id, and register it for Reset Puzzle as the X rooms are (`ROOMS`). The audit then counts it in that map's chapter. The map has to be on that chapter's road (a suggested map below, or another one the story takes you through).

## R1 The Four Lanterns · Chapter 1 · 2/10

Suggested maps: 527, 528, 520. Four lanterns in a row; lighting one flips it and its neighbours; two start lit (1st and 3rd); all four lit open the way on. Three lightings (the 1st, 2nd, 3rd).

Lanterns (`*` lit at the start, `o` dark):

```
* o * o
```

Its door is a gate that opens when all are lit. It needs no reset: lighting a lantern again undoes it, and the proof shows that every arrangement can still reach all lit.

## R2 The Salt Crate · Chapter 1 · 2/10

Suggested maps: 527, 528, 520. One crate onto one plate opens the gate; two pushes.

```
#######
###E###
###D###
#.....#
#.C.P.#
#.RS..#
#######
```

## R3 The Frost Pond · Chapter 2 · 4/10

Suggested maps: 540, 541, 552. An ice pond with three rocks; seven slides to the far bank.

```
#########
##..E####
#IIIIIII#
#III#III#
#IIIIII##
##IIIIII#
#IIIIIII#
####S####
```

## R4 The Two Plates · Chapter 3 · 3/10

Suggested maps: 561, 566, 577. Two crates onto two plates, one each side of a pillar; four pushes.

```
#########
####E####
####D####
#.......#
#.C.#.C.#
#P.....P#
#...SR..#
#########
```

## R5 The Bog Steps · Chapter 6 · 5/10

Suggested maps: 632, 633, 634, 620. Sinkholes take a crate and become ground; the first crate crosses the near row, the second has to be brought over it to fill the single hole beyond. Ten pushes. The road comes down from the north (634 to 633 to Mirefen), so the start is at the top.

```
#########
#..RS...#
#.C...C.#
#.......#
##HH#HH##
#.......#
#####H###
#...E...#
#########
```

## R6 The Signal Gates · Chapter 8 · 5/10

Suggested maps: 661, 635, 660, 672. Red and blue gates; stepping onto a switch flips which colour stands open (it starts red). Four switch steps, in the right order of approach. The road comes west from Cinderhorn (660), so the start's door opens east and the exit's west.

```
#############
#E.r...x...r#
###b#####r#.#
#.r.....b.#.#
#.#####.#x#.#
#.....R.x...#
######S######
```

## R7 The Crown of Lanterns · Chapter 19 · 7/10

Suggested maps: 893, 880. Nine lanterns, three by three; lighting one flips it and the lanterns beside it; only the centre burns at first; all nine lit open the way on. Eight lightings: every lantern but the centre, once.

Lanterns (`*` lit at the start, `o` dark):

```
o o o
o * o
o o o
```

Its door is a gate that opens when all are lit. It needs no reset: lighting a lantern again undoes it, and the proof shows that every arrangement can still reach all lit.

## R8 The Pilgrim Sinkholes · Chapter 19 · 8/10

Suggested maps: 880, 893. Three rows of sinkholes and three crates: each crate must be walked over the holes the ones before it filled. Seventeen pushes.

```
#########
#...E...#
#####H###
#.......#
###H#H###
#.......#
##HH#HH##
#.......#
#.C.C.C.#
#...SR..#
#########
```

## R9 The Glass Pond · Chapter 19 · 6/10

Suggested maps: 893, 880. One way onto the ice (from the lever's landing) and one tile to stop on at the top right; eleven slides.

```
###########
#########E#
#III#III#I#
#IIIII#III#
#II#IIIII##
#IIIIIIIII#
#I#II#IIII#
##III#IIII#
####RS#####
###########
```

