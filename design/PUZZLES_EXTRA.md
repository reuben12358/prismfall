# More complex optional puzzles (Reborn, Rejuvenation, Unbound)

Reuben, 2026-12-19: "we need more complex puzzles similar to those from reborn/rejuv/unbound / study them and design our
additional puzzles". `design/PUZZLE_STUDY.md` already decodes twelve Reborn and Rejuvenation puzzles from their maps.
This adds Unbound and the Reborn/Rejuvenation mechanics we had not used yet, and designs six optional reward rooms,
one or two an act. Each is **proved** in `mapgen/puzzles/extra.py` (run with every other proof by
`python3 -I mapgen/puzzle_check.py` and the build): solvable, the shortest solution as designed, no soft-lock, within
its difficulty rating, and each mechanic shown to matter.

**Who does what.** Gemini: each room's map (the grid below is the proof, so its walls, pieces, plates and doors stay where
they are; floor art, props, size around it and the room's look are hers), its names, its signs and the people who hint
at it. Claude: the rules, the proofs, the events' logic once the map exists, the rewards.

## What we took from where

| Source | Puzzle | What makes it good | Ours |
|---|---|---|---|
| Unbound, Distortion World (Challenging) | linked boulders: pushing one shifts its linked twin | two pieces you cannot move apart on purpose; walls are what separate them | **X1 The Twin Stones** |
| Unbound, Registeel's tomb; Reborn, Iolia Valley | seven crystals; activating one changes the colours of nearby ones; all one colour opens it | Lights Out with three colours on a graph, not a grid | **X2 The Seven Crystals**, with colour gates |
| Reborn, Lapis Gym (Shelly) | computers that raise two bookcases when on and lower them when off | reversible levers; the order matters because a lever must be reachable | **X3 The Shelf Ledger** |
| Unbound, Regice's tomb; Reborn, Calcenon Gym (Charlotte) | walk a shape on cracked ice; step on every tile once | a Hamiltonian walk with one answer, read off a glyph | **X4 The Cracked Glyph** |
| Unbound, the Hoopa tiles (Challenging) | panels slide into the gap to finish a picture | the eight-puzzle: long, but always solvable and fair | **X5 The Sliding Mural** |
| Unbound, Dehara Gym (Galavan) | lifts between floors; switches and bulbs enable or disable paths | the state of the building, not the map, is the puzzle | **X6 The Lift Shafts** |
| Unbound, Cube Space | warp tiles, decoys among them | (kept for a later room) | — |
| Unbound, Antisis Gym | three trainers in a row with the same one Pokémon | (a battle puzzle; kept for the hub town's dojo) | — |

**No soft-locks anywhere.** Pushing a stone into a corner, or throwing a lever with the player walled in, could trap a
player (Reborn's rooms reset when you leave; a trapped player cannot leave). Every registered room can now be put back
from the pause menu: **Reset Puzzle** (`plugins/Prismfall Puzzles/002_Puzzles_Rooms.rb`), shown on any map with a room.
A reset starts the room again; it solves nothing.

## The six rooms

Ratings use the curve in `design/GYM_PUZZLES.md` §0b (moves and reachable states). `E` is where you come in.

### X1 The Twin Stones · Act III · 7/10 · reward: Leftovers

Two stones (A, B) share one chain: push either and the other slides the same way **if it can**; when its way is blocked
it stays, and that is the only way to move them apart. The loose stone (L) moves alone. Both chained stones on the two
plates (P) lower the gate (D) to the reward (G).

```
#####G###
#####D###
###.B.#.#
#.P.#...#
#..#....#
##.P....#
#...#.L.#
#....A..#
###E#####
```

Proof: 8,830 states, shortest 19 pushes; unsolvable without the loose stone; and unsolvable with the chain cut, so the
chain is part of the answer. **Teach:** the chain is visible between the stones; a carved line by the door, "What is
bound moves as one, until the world holds one back." Suggested home: a side chamber of the Rootdeep (680, Chapter 9).

### X2 The Seven Crystals · Act II · 5/10 · reward: four Mints (Adamant, Modest, Jolly, Timid)

Seven crystals, each red, green or blue. Touching one turns it **and the crystals chained to it** one colour on (red →
green → blue → red). All seven one colour opens the seal. Two colour gates: g1 is open while crystal 4 is blue (crystals
6 and 7 stand behind it), g2 while crystal 2 is green (crystal 5 behind it).

| Crystal | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| chained to | 2, 4 | 1, 3 | 2, 6 | 1, 5, 7 | 4 | 3, 7 | 4, 6 |
| starts | green | red | red | red | blue | green | blue |
| behind gate | — | — | — | — | g2 | g1 | g1 |

Proof: 729 states, shortest 8 touches, no soft-lock; with every crystal in reach it would take 5, so the gates are the
difficulty. **Teach:** chains are drawn as veins in the floor between crystals; the gates glow the colour they want.
Suggested home: a crystal cave off Wormwood Lea (634, Chapter 6).

### X3 The Shelf Ledger · Act II · 4/10 · reward: Ability Capsule

Five shelves (heights 0–3) and five levers. A lever pulled down lifts its shelves one notch; pushed back up, it lowers
them. A shelf at 3 is out of its aisle, which opens; levers c, d and e stand inside aisles, so you can only reach them
once their shelf is up. All five aisles open = the ledger room. The librarian in the hall resets every lever.

| Lever | a | b | c | d | e |
|---|---|---|---|---|---|
| lifts shelves | 1, 2, 4 | 2, 4 | 3, 5 | 2 | 4, 5 |
| stands in | the hall | the hall | aisle 2 | aisle 3 | aisle 2 |

Shelves start at 2, 1, 2, 1, 1. Proof: shortest 6 (a, b, c down; b back up; d, e down): lever b has to go down to open
aisle 2 and back up again so shelf 4 does not overshoot. **Teach:** each lever's plate lists its shelves (Shelly's
screens). Suggested home: the archive behind the Elector's Palace Mural Gallery (207, Chapter 5).

### X4 The Cracked Glyph · Act IV · 8/10 · reward: Ability Patch

Cracked tiles (c) give way after one step: cross every one exactly once. Stone tiles (o) bear any number of steps. Come
in at E; the seal (S) opens once every cracked tile has been crossed, and ends the walk. Stepping back onto a crossed
tile drops you to the floor below, which puts the room back.

```
#########
#occcccc#
##c#cccc#
##ccc#co#
#ccccccc#
#ccccccc#
#S#####E#
```

Proof: 29 cracked tiles, 2 stone; **exactly one** complete walk (32 steps), found by exhaustive search. **Teach:** a
glyph carved on the wall outside is that walk drawn as one unbroken line. Suggested home:
a lower gallery of the Darkglass Mine (785, Chapter 13).

### X5 The Sliding Mural · Act V · 9/10 · reward: Life Orb

Eight painted panels in a 3×3 frame and one gap; a panel next to the gap slides into it. The finished mural opens the
alcove. Start (left to right, top to bottom; 0 is the gap): 4 1 5 / 3 6 7 / 2 8 0. Proof: shortest 22 slides (the frame
has 181,440 reachable layouts, all solvable from this one). **Teach:** the finished mural is painted small on the
alcove's lintel. Suggested home: the shrine at the Gloamwood Verge (841, Chapter 17).

### X6 The Lift Shafts · Act I · 4/10 · reward: Eviolite

Four floors (0 ground .. 3) and four lifts, each between two stops: a 0–1, b 1–2, c 2–3, d 0–3. You ride a lift only from
the stop where it waits, and it takes you to its other stop. The bulb on each floor sends two lifts to their other stop
(floor 0: c and d; 1: b and c; 2: a and d; 3: a and b). The way out is on floor 3, through lift c's top door, which
opens only while c waits there. Lifts a, c and d start at their upper stops, b at its lower.

Proof: 28 states, shortest 8 (bulb on 0, ride d up, bulb on 3, ride d down, ride a up, bulb on 1, ride a down, ride d
up), no soft-lock. **Teach:** each floor's bulb has a panel showing which two shafts it sends. Suggested home: the
service lifts of the Lumen Spire (185 / 186 / 952, Chapter 4).

## Placement and rewards at a glance

| Room | Act | Rating | Shortest | Suggested home | Reward |
|---|---|---|---|---|---|
| X6 The Lift Shafts | I | 4 | 8 | Lumen Spire (185/186/952) | Eviolite |
| X3 The Shelf Ledger | II | 4 | 6 | Elector's Palace archive (207) | Ability Capsule |
| X2 The Seven Crystals | II | 5 | 8 | a cave off Wormwood Lea (634) | four Mints |
| X1 The Twin Stones | III | 7 | 19 | the Rootdeep (680) | Leftovers |
| X4 The Cracked Glyph | IV | 8 | 32 steps, one answer | Darkglass Mine (785) | Ability Patch |
| X5 The Sliding Mural | V | 9 | 22 | Gloamwood Verge shrine (841) | Life Orb |

Each room sits behind a sign or a rumour, off the story's path, where Gemini noted the side maps already hold the
Exp. Once a room is built, Claude registers it (Reset Puzzle, hints) and adds it to the built-map proofs.
