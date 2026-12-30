# How the games draw their maps, and how ours are drawn now

Reuben, 2026-12-27: "study how pokemon games (and fangames) do their maps (like towns, caves, etc) and start fixing ours".

Studied from the map files themselves: the towns, routes and caves of Emerald and FireRed (the pret decompilations) and of Pokémon
Tectonic (an Essentials fangame with an open repo). Tiles may come from other games.
**Layouts never do**: nothing here is traced, only measured.

## Ours next to theirs, measured (2026-12-28, evening). The standard from here on

Reuben: "its not perfect. we should strive for perfection". So the 80 maps drawn by hand were put next to Emerald's 17 biggest routes at the same scale, and counted (`tools/audit/map_habits.py`):

| | ground you can walk on | long grass, of that | tiles in a stand of it | how much of its box it fills | ground 3+ tiles from anything |
|---|---|---|---|---|---|
| Emerald's routes | 39% | 16% | 23 | 59% | **6%** |
| Ours, first drawing | 44% | 6% | 17 | **90%** | **22%** |

What that looks like, and what to do instead:

1. **A row of letters is a box by nature.** Our grass was mats, our ponds were pools, our roads turned at right angles. Theirs are big shapes with a slant, turning one or two tiles at a time. Draw with `Canvas` in `sketch.py`: `area(letter, corners...)` for a wood, a lake or
   a stand of grass, `run(letter, width, points...)` for a river or a road. You give every corner; it only keeps them on whole tiles.
2. **One big thing goes through the whole map**, usually water or a cliff, and corner to corner, not side to side. The road bends with it. (Route 119's river, 120's wall.)
3. **Grass fills corners.** It lies against the wood, the bank or the rock, in stands of 30 to 100, never in the middle of a lawn.
4. **No lawns.** If a square is more than two steps from everything, the wood comes in, or the grass does. Leave a clearing only round something.
5. **A cliff's lines part.** Give each line its own `edge()`. They come together at a fall or a stair and drift apart either side, and the shelf that makes has trees on it. A cliff that runs level from one side of the map to the other is a shelf in a shop.
6. **Lamps, stones and stumps don't fill space.** A lamp stands at a bend. Stones lie in water, at the foot of a face or on a bank.

The first map done to this is the Gloamwood Verge 841. Every other one gets the same, in story order.

## How the ground is built (2026-12-28). Read this before the rest

Reuben, on the maps below: "I am questioning the damn architecture". He was right, and the fault was one thing under all the others: **our cliffs were the wrong kind.** We drew one wall three tiles tall with a flat lawn on top, and it began and
ended in the middle of a field. No game does that. This is read tile by tile out of Emerald (Routes 111, 112, 113, 114, 115, Fallarbor, Meteor Falls, Victory Road), Rejuvenation's Goldenleaf and Tectonic. To be sure of it I rebuilt the hill of Route 114 with our
tiles, as practice only; it isn't in the game.

**1. One step up is one tile of rock.** It lies on the high side of the line and goes all the way round: a lit wall on the west, a dark one on the east, a face to the south, a thin rim to the north, with a corner piece at every turn.

**2. Height is how many lines there are.** A tall cliff is two, three, five lines side by side. Where they part there's a shelf. Two squares that touch are never more than one step apart, corners included. A mountain has rock on top, not grass, and runs off the map.

**3. A line never just stops.** It closes on itself, runs off the map, or goes into more rock. It runs straight for four to eight tiles and then jogs by one or two; the lines beside it jog with it, but not always at the same place.

**4. Whatever crosses a line obeys it.**

| What | How |
|---|---|
| Steps | As many rows as there are lines, set into the face, one or two wide |
| A stream | Falls exactly on those rows, with foam at the foot. Between two lines it runs along the shelf and may turn |
| A bridge | From bank to bank at the same height, legs in the water |
| A house | Backed against the line, or a whole shelf away from it. Never across it |
| A wall or a fence | One tile back from the edge, along the edge, with corners. It has two ends that end in something |
| A ledge | The thin piece with sides and corners. It ends in rock or a tree, never in the open |

**5. Nothing you can't walk on is blank.** If it's shut, it's wood, water or rock, right up to the line. Deep wood is a tight grid, every other row half a tree over. Trunks never stand on a face, and trees don't grow out of bare rock.

**6. Caves are the same thing indoors.** The floor is the lowest level. Two or three lines go up to the rock, which has the same top as the ledges inside and runs off every side of the map. It isn't black. Inside: raised platforms with steps as tall as their lines, planks from one to the next.

**The brush is `mapgen/natural/land.py`.** You give it heights by hand (`level`, `raise_`, or `low` in a cave), it inks the pieces and falls, and `h.bad` lists every square that breaks rule 1, 2 or 4. **It decides nothing.** Four rocks: `PALE`, `DARK` (violet), `RED` (copper), `EARTH` (grass on top only).

**7. Start full, then carve (2026-12-28).** Next to the real maps the first three still looked wrong, and this is why: in the games the woods, the rock and the water are big solid masses and you walk through what is left. Ours were lawns with thin things standing about.
So a map starts as all wood (or all rock, or all sea) and I cut the ground out of it. Then: trees touch, and the floor under them is dark (`wf_` tiles). Shelves between two lines are planted. Long grass comes in stands of twenty tiles and up. A hedge or a flower bed is a run or a block, never one here and one there.

**The drawing is a picture made of letters: `mapgen/natural/sketch.py`.** One letter a tile, heights in one drawing and what stands on them in the other. Nothing is placed that isn't in the drawing. The maps are in `natural/drawn/`, each with its one idea at the top.

- `natural/survey.py ID -l` prints what has to stay where it is: doors, people, signs, the squares scenes walk on.
- `natural/prove.py NAME ID out.png` says what the drawing would break: a scene's square shut, an arrival cut off, a sign with nothing drawn for it, a line that isn't a line.
- `natural/put.py ID` proves it once more and puts it in. Then `build.py ID`.
- A puzzle's room stays tile for tile (`h.keep`). What a gate shuts off has to stay shut off: test it by walking with the gate closed.

**Rock for every country:** `rock('ice')`, `basalt sand rust slate moss bone night brown grey chalk`, with steps to match. The tops are see-through, so they lie on any ground.

**What this replaces.** Kit `sh3` (the three-tile band), the `cvS`/`cvR` cave walls and everything further down that calls a cliff "a lip, a face and a foot" are the old way. Most maps in the game still have it. They get this one as they are redrawn, one at a time.

## What each thing is for (2026-12-27)

Reuben: "look into why something is used when it is". Everything further down says *what* the games put *where*. That is how you end up with trees at good spacings and no reason for any of them.
This is the other question. Read out of the map files of Emerald and FireRed with everything on them that acts on a player: trainers and how far they see, hidden items, ledges, doors, what people say.

**Before you put a thing down, say which of these jobs it does. If you can't, leave it out.**

| Job | How the games do it |
|---|---|
| **Say where to go** | A path is only drawn where you need telling, and every end of it is a door or an exit (Petalburg). The big building is at the end of the street you come in by. |
| **Stop you, and promise** | Cerulean is a lock: ledges and one small tree shut the south, so you have to go north over the bridge first. The Slowbro, the cut tree, the lake with a shore opposite: "not yet". |
| **Slow you, steer you** | Woods, rocks and ponds are walls. They bend a route into an S and a trainer stands at each gap, looking across it (102, 117, Route 3). |
| **Give you a choice** | Grass lies beside the road. 13 of the 23 routes measured can be crossed without a step of it. Only 12% of trainers near the straight way can't be dodged. |
| **Show before it gives** | An item behind a ledge, a garden behind a fence with one door into it (Cerulean's back yards, Lavaridge's spring through the Center). You see it, then you work out the way. |
| **Save time going back** | Ledges. 392 runs of them: walking back up takes 10 steps in the middle of the range, and at 40% of them you can't go back at all. |
| **Pay for looking** | Every dead end has something in it (Mt. Moon has an item in each corner). Only 21% of route items are on screen from the straight way. |
| **Say who lives here** | Flowers are at the door of someone who cares for them. Route 117's road is a ring because two joggers run round it. Fortree has no streets because it's in the trees. |
| **Let you rest** | A calm route after a hard one. The Center is about 22 steps from the way in, and the Gym is usually further. |

**One idea a place.** Lavaridge is the hot spring, Fallarbor the ash, Vermilion the pier. Everyone in town talks about it and the ground is shaped by it. If you can't say the idea in a sentence there's nothing to draw yet.

**What the screen shows.** The player sees 16 by 12 tiles, five and a half rows up. A house taller than seven rows never shows its roof to anyone at its door. Something you want seen from the road has to be within five rows of it.

**Other games say the same thing:**
- *Hollow Knight:* the places are laid out by what the world is. A lake sits where it does because rain has to fall on the city below it (PC Gamer's talk with Team Cherry).
- *Dark Souls:* an area starts as a rough plan with a purpose. How it looks comes after (Design Works interview).
- *Breath of the Wild:* evenly spread towers made people feel led about. Things of different pull, half hidden by hills, drew them off by themselves (CEDEC 2017).
- *A Link to the Past:* cracks were put on the walls you can break, because searching every wall takes too long (Miyamoto). Things nobody noticed were said in three places, not louder in one.
- *Hoenn:* Masuda wanted it wide and easy to get lost in, like a parent letting go of a hand.

### The three maps done this way, and the reason for each thing

`natural/drawn/`. Each file opens with its idea. Tested: every door has a way to it, and what is meant to be shut is shut.

- **Verdigris 750: a border you can see.** You arrive from the *east*, tired, and the Center is the first thing you meet. Copper turns one stream green, the other is clean; both come down the mountain and mix below the last fall. Stone, straight
  lines and copper on Zenith's bank; earth, bends and timber on Elowen's. Plants only on the clean water, nothing on the copper. Roof colour is age: bright, brown, green. The bells hang on a shelf of the mountain beside the fall that greens them.
- **The Thornwar Marches 861: nobody told the fort.** The river leaves one way north and the fort stands over it. The zigzag is three barricades, built to hold an army under the wall. Two ways up, a fight on each, and no way round both. Burning
  trees only where the front was. The sergeant has a well, beans, washing, a tally of days and two graves.
- **Geode Hollow 764: a lock is the colour of its key.** You see both locks from the shore before you've done anything. Crystals get bigger toward the prism that made them. The lamps stop where the surveyor had to.

## What they all do

1. **One wood to a map.** One kind of tree (two at most, a round one and a tall one), planted on a grid, trunk under trunk. Solid at the edges, two trees thick
   or more. Variety is between maps, never inside one. Ours mixed six kinds, scattered.
2. **A ground and a road.** One ground tile that covers everything, one road that shows you the way through. A third thing (sand, a second turf) comes in
   patches with a soft edge. Ours laid three to five city floors side by side in rectangles.
3. **Edges step.** The line between where you can walk and where you can't turns every three to five tiles. A straight run of ten means a building or a quay.
4. **You walk a corridor.** Five to twelve tiles wide on a route, widening where there's grass, a trainer or a view. Nothing walkable is further
   than three or four tiles from something.
5. **Water has a bank.** Ponds and rivers are never boxes, and never touch a different ground without a shore.
6. **High ground reads.** (The cliff itself: see "How the ground is built" at the top. What stood here was wrong.)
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
- **There are few lawns** (but Emerald has plenty, and calm is a job too). What isn't street, house or water is a small planted block: trees at the back, tufts and flowers in front, a lamp or a barrel at the corner. Three clear cells side by side is about the most.
- **Streams are three wide** and run straight, with a few turns. Six wide is a slab of blue.
- **Houses touch, or nearly**, with a tree standing behind the roof and something at every door.
- **Four colours of tree in one wood**: one main, one deeper, two greens.
- **The test is the player's screen, not the map:** stand anywhere, and the 16 by 12 tiles round you should be a picture on their own.

### What was still wrong underneath (2026-12-27, third Verdigris)

Planting it properly wasn't enough. Reuben: "theres still plenty more things fundamentally wrong with it". What they were:

- **Houses.** Our `th_*`, `sp_*` and `wh_*` fronts were pieced together by a script: flat, no roof shape. They're painted by hand now, under the same names (see "A building, in numbers").
- **One family of buildings to a town**, and one thing they share. Here it's the copper roofs. The Center is red, the shop is blue, so you find them at once.
- **Every door has a way to it**, and the way you walk passes the fronts. No street runs behind a row.
- **High ground has to look high and be for something.** A line in the grass isn't a hill.
- **A stream isn't the sea.** `PF Stream` (tileset 62) is the calm water.
- **Bunch things, then leave some calm.** A bed under a window, tools by the workshop door, nothing on the lawn between.

## A building, in numbers (2026-12-28)

Nine houses of Tectonic's, measured at one dot to two pixels, with the towns of Emerald and FireRed beside them. Reuben said ours looked "like cardboard cutaways being held there". The difference is this:

| | What they do | What our old fronts did |
|---|---|---|
| Width of the roof against the walls | 3 or 4 dots wider on each side, on a house 64 to 80 dots wide; 1 when it has corner posts instead | the same, to the dot |
| Share of the height that is roof | 65 to 85% to the lowest point of the eave | 40%, and it was a wall lying down |
| Shape against the ground | never a rectangle: the ends of the roof come in towards the top, or the end faces you and the same angle is at the top and the bottom of it | a rectangle on a rectangle |
| Light | left slope lightest, front middle, right darkest, back slope or flat top lightest of all; a roof has 4 to 6 tones, in bands, each a step apart | one tone with a pattern on it |
| Under the eave | a dark board, then 3 or 4 dots of wall two tones down | a line |
| Chimney | 10 to 16 dots wide, you see down into it, right side dark, a shadow down the slope | 3 dots, or none |
| Colours | 20 to 57 in a whole house | 69 to 158 |
| Shadow on the ground | Emerald: a whole tile to the right and nearly one down, 10% darker, cut at the corner. Tectonic: 3 or 4 dots, 47% black | none |

**How to draw one.** You look down on it from the front. A front slope is as tall on the screen as it is deep and high together, so the back corners of the eaves are *up the screen* and the ridge is higher still:
that is where the slanted outline comes from. A ridge that runs away from you runs straight up the screen. Whatever stands forward stands lower. Then the second question, which matters more: who lives there, and
what have they added to it? `tools/art/houses/` has the brushes and every house, each with a line about its people; none of them is a pattern with the numbers changed.

**Which house goes where.** There are 64 now: `th_a` to `th_ap`, `wh_a` to `wh_i`, and the `sp_` shops. They have people in them, so read the line about each in `tools/art/houses/` before you use it: a
house with an upturned boat for a porch wants water near it. Don't use one twice on a screen. These share a size and a door, so
swapping one for another is only changing its name:

- 3 wide: `th_h` `th_s` `th_t` `th_ak`; `th_o` `th_aj`; `th_b` `th_l` `th_af`; `sp_books` `th_ag` `th_ah`
- 4 wide: `th_d` `th_q` `th_u`; `sp_pots` `sp_salt`; `th_a` `th_f` `th_k` `th_ai`; `th_aa` `th_am`
- 5 wide: `th_m` `th_v` `th_ap`; `th_r` `sp_tav`; `th_ae` `th_ao`; `th_ab` `wh_f`
- 6 wide: `sp_chand` `sp_berry`; `wh_c` `wh_i`; `wh_a` `wh_h`; `th_p` `th_ac` `th_al`
- 7 wide: `th_y` `th_an`; `wh_b` `th_x`; `wh_d` `wh_g`
- Lumen: `lb_t5a` `lb_apt`; `lb_t8b` `lb_t8a`; `lb_t6a` `lb_t6b` `lb_t6c`
- the Lowlight: `lb_l3a` `lb_l3b`; `lb_l4a` `lb_l4b`; `lb_l5a` `lb_l5c` `lb_l5d`; `lb_l6b` `lb_l6c`

**What sorts itself out.** Write `gt_tower`, `gt_gate4` or `gt_gate6` and you get the one of the kingdom your map is in: `LANDS` in `mapgen/house_swap.py` says which map is whose (`_n` Isenmar, `_e` Ashkaar, `_l`
Elowen, `_c` Crownhaven, `_r` a ruin; the rest are Saltmere's and the Free Coast's). A map in `DARK` gets the Lowlight's houses with the lights out (`lb_l3a_d` and so on). `INSTEAD` changes single houses by where they
stand. `natural/put.py` does all three on the way into the game, so a picture straight from a drawing still shows the plain ones. Walls: `gt_wall_l` (and `gt_wall_l2`, with ivy) and `gt_wall_e` are four wide and go on
for ever: take column `x % 4`, and leave out a middle row for a lower one. Don't cut a wall out of a gate.

Lay plain ground under a house: its outline isn't square any more, and what's behind the roof shows.

**The shadow** isn't part of the drawing. `mapgen/shade.py` lays the same one at the right and along the foot of every building when a map is built. Don't draw one, and don't put one in a map.
