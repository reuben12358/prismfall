# How the games draw their maps, and how ours are drawn now

Reuben, 2026-12-27: "study how pokemon games (and fangames) do their maps (like towns, caves, etc) and start fixing ours".

Studied from the map files themselves: the towns, routes and caves of Emerald and FireRed (the pret decompilations) and of Pokémon
Tectonic (an Essentials fangame with an open repo). Tiles may come from other games.
**Layouts never do**: nothing here is traced, only measured.

## What they all do

1. **One wood to a map.** One kind of tree (two at most, a round one and a tall one), planted on a grid, trunk under trunk. Solid at the edges, two trees thick
   or more. Variety is between maps, never inside one. Ours mixed six kinds, scattered.
2. **A ground and a road.** One ground tile that covers everything, one road that shows you the way through. A third thing (sand, a second turf) comes in
   patches with a soft edge. Ours laid three to five city floors side by side in rectangles.
3. **Edges step.** The line between where you can walk and where you can't turns every three to five tiles. A straight run of ten means a building or a quay.
4. **You walk a corridor.** Five to twelve tiles wide on a route, widening where there's grass, a trainer or a view. Nothing walkable is further
   than three or four tiles from something.
5. **Water has a bank.** Ponds and rivers are never boxes, and never touch a different ground without a shore.
6. **High ground reads.** A cliff has a lip, a face and a foot, corners that turn, and steps where the road goes up. Trees grow on top of it.
7. **Tall grass is a shape**, not a rectangle, and it lies beside the road, not on it.
8. **No confetti.** Flowers come in beds of two by two or three by two. Stones lie at the foot of a cliff or on a bank. If a thing doesn't mark a place, it isn't there.
9. **Towns are streets.** Straight, two or three tiles wide, from every way in to every door. Houses stand along them with room in front; a square round the
   one thing the town is known for; green between; the wood or the cliff closing it in.
10. **Caves are cut out of rock.** The rock is solid and dark past the wall. The wall steps; a second floor colour comes in worn patches; stones
    gather at the foot of the walls; pools are eggs with a wobble.

## The five numbers

`tools/audit/map_shape.py` (what each one means is at the top of the file). Averages:

| | straight run | bare floor % | boxes % | confetti | score (0 is good) |
|---|---|---|---|---|---|
| Emerald towns / routes / caves | 4.2 / 3.8 / 5.4 | 0 / 3 / 0 | 5 / 5 / 19 | | 6 / 9 / 16 |
| FireRed towns / routes / caves | 7.2 / 14 / 6.2 | 1 / 5 / 1 | 35 / 55 / 22 | | 30 / 84 / 17 |
| Tectonic outdoors / caves | 4.2 / 5.1 | 14 / 34 | 4 / 6 | | 22 / 48 |
| Ours before: towns / late routes / caves | 6.0 / 7.0 / 3.9 | 3 / 11 / 2 | 35 / 44 / 18 | 1.0 / 1.2 / 0 | 31 / 43 / 24 |
| **Ours now: towns / late routes / caves** | **4.3 / 4.8 / 3.0** | **1 / 7 / 2** | **9 / 4 / 8** | **0.1 / 0.1 / 0** | **13 / 10 / 19** |

FireRed is the odd one out: its routes are ruled straight. Emerald is the one to stand beside.

The full run fails if one of the redrawn maps slips more than six past the score it had (`mapgen/natural/done.txt`).

## How ours are drawn (`mapgen/natural/`)

375 maps: 81 routes from Chapter 7 on, 24 early ones (tidied, their layouts were good), 67 towns and city wards, 203 caves.

- `plan.py`: the table. One line a map: its country (`themes.py`) and what's special about it. `python3 natural/plan.py 480` draws a picture in `/tmp/nat`;
  `--write` puts the ground in `mapgen/data/raw/480.npy` and the tileset in the spec. Then `build.py 480` as always.
- A map is redrawn from the ground it had before (out of git), so running it again gives the same map. **Once it's written, the raw file is the
  truth**: paint on it by hand as much as you like. Running `plan.py --write` for that map again throws the painting away.
- `route.py` (country), `town.py` (streets, squares, gardens, lamps), `tidy.py` (keeps the layout, cleans the dressing).
- **What it never moves:** events, doors, exits, buildings, stalls, statues, bridges, steps, puzzle rooms (left wall to wall as they were), the ways between them.
- **What it checks before it writes**, with the game's own movement rules: nothing that was shut is open; nothing you could reach is
  out of reach; nothing you could walk to now needs Surf or a climb. A map that fails isn't written.
- New tiles: `tools/art/tint_natural.py` recolours our own rounded cliff, trees, hedges and stones for the deserts, ash, bone, ice and night,
  and draws five kerbed street sets out of the Lumen paving. Tiles 28000 to 28648 of the PF Rejuv sheet; 26077 to 27999 are still free.

## Left as they were, on purpose

Saltmere, Lumen, Mirefen, Ironreach, Skyreach and Lucent (built as cities, and they read as cities). The glass and war deserts 920 to 931 (they lose what they are when
they're made natural). Gyms, interiors and puzzle rooms.

## Why rules look like rules (2026-12-27, after Reuben: "it still seems generated")

What maps made by a person do, and ours didn't:

- **One big shape organises the place** (a bay, a quarry, a spur with a fort on it, a lake), and everything else bends round it. Ours had a stack of shelves.
- **Cliffs have long calm runs and a few decisive turns**, and they run up the map as well as across it. Wobble at an even rate is the loudest tell of all.
- **Houses are fitted into the land**: backed against a cliff, side by side on a street, one alone by a stream. Not one to a lawn at even gaps.
- **Deep wood may be a grid; its edge may not.** The last trees are put down one at a time, in twos and threes, tucked against a cliff or a house.
- **Things stand together for a reason**: barrels at the rain-gatherer's door, a cart on the rails from the mine to the foundry, benches where there's something to look at.
- **Open ground is left open.** A path has somewhere to go, and then it stops.

`natural/hand.py` is a drawing board for this: it decides nothing. `natural/drawn/` has the first three, not in the game yet.

**Reuben's ruling (2026-12-27): the research is for designing maps, not for writing programs that generate them.** Every map from here on is designed one at a time.

### What Goldenleaf Town does, up close (Rejuvenation 82, the look he asked for, and it uses our own tiles)

- **The hill is five or six low steps, one tile each, stacked and weaving**, not one tall band. Where two steps drift apart there's a ledge with a tree on it. Our set: 6108 to 6150 on the PF Rejuv sheet (`kit='step'`).
- **There are no lawns.** What isn't street, house or water is a small planted block: trees at the back, tufts and flowers in front, a lamp or a barrel at the corner. Three clear cells side by side is about the most.
- **Streams are three wide** and run straight, with a few turns. Six wide is a slab of blue.
- **Houses touch, or nearly**, with a tree standing behind the roof and something at every door.
- **Four colours of tree in one wood**: one main, one deeper, two greens.
- **The test is the player's screen, not the map:** stand anywhere, and the 16 by 12 tiles round you should be a picture on their own.

### What was still wrong underneath (2026-12-27, third Verdigris)

Planting it properly wasn't enough. Reuben: "theres still plenty more things fundamentally wrong with it". What they were:

- **Houses.** Our `th_*`, `sp_*` and `wh_*` fronts are pieced together by a script: flat, no roof shape, 4 wide and up to 9 tall. A house in these games is about as wide as it is tall, or wider, and you can see its roof. Use the real ones (`gl_*`, `sh_*`) or their new roofs (`tools/art/house_roofs.py`: `cu_`, `red_`, `blue_`).
- **One family of buildings to a town**, and one thing they share. Here it's the copper roofs. The Center is red, the shop is blue, so you find them at once.
- **Every door has a way to it**, and the way you walk passes the fronts. No street runs behind a row.
- **High ground has to look high and be for something.** Three levels, real cliffs between them, steps where you need them, and the way on is at the top. A line in the grass isn't a hill.
- **A stream isn't the sea.** `PF Stream` (tileset 62) is the calm water.
- **Bunch things, then leave some calm.** A bed under a window, tools by the workshop door, nothing on the lawn between.
- **The land changes as you climb:** pink wood at the bottom, orchards half way, firs at the top. You always know how high you are.
