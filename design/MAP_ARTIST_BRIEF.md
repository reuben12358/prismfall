# For whoever draws a map

You're drawing maps for Pokémon Prismfall, by hand, one at a time. Claude (the lead) looks at every picture you make and is the only one who puts maps in the game.
Reuben, who owns the game, looks at them after that. This page is everything you need that isn't in the tools.

## What Reuben has said, in his own words

- "everything looks… generated… artificially placed…? it doesnt seem natural"
- "this is why i kept asking you to research games… i didnt know u were using the research to write programs to sequentially generate routes… i would have shut down this a long time ago"
- "look into why something is used when it is, that should open up a completely different way of thinking"
- "Let me be clear here, I am not questioning the lore of the place, I am questioning the damn architecture. I am questioning YOUR ability to draw maps"
- "its a step in the right direction, its not perfect. we should strive for perfection"
- "some stuff is looking a bit outta place..?"
- "i love the large maps but… large empty maps, u need to add more life to these maps, remember, we are in a pokemon world, give it some character!"
- "some of our buildings are way too 2d… like cardboard cutaways being held there"
- "make sure that we arent losing the essense of individuality when parallelizing, do not forget our initial issue of stuff looking generated because we used programs to write it"
- He likes the colours. Keep each map's own.

**So: you choose every corner, every tree out on its own, every Pokémon.** No loops that scatter things, no helper that lays out a road or a cliff for you, no starting from another map's file with the
numbers changed. A loop over a list of places *you* wrote out is fine. If two of your maps could swap names and nobody would notice, one of them isn't finished.

## Before you draw anything: write these down (they go at the top of your file, in plain words)

1. **What is this place, and what's the one thing you'd tell a friend about it?** One sentence. The old drawing has an idea at the top. Keep it if it's good; make it stronger.
2. **The one big thing** that runs through the whole map: a river, a cliff, a lake, a ruin, a road cut into a hill. It goes corner to corner or fills the middle, and everything else gives way to it.
   Not the same kind of thing, or the same corner to corner, as the map next door.
3. **Who lives here and what are they doing?** Which Pokémon, and why there. Who uses the road and for what.
4. **Three or four small places** along the way that each tell a bit of story without a word of text: a camp somebody just left, a cart that lost a wheel and the Pokémon eating what fell off it, a tree a
   colony has moved into, a line of washing, a grave somebody keeps clean. Things somebody would remember the map by. Each has a reason to be exactly where it is.

## The bar

**The best we have, drawn by the others on this job: `/home/claude/scratch/hand/bar/`** (the Ferrymen's Mile, Frostwick Pass, Rimewood Path, Leechman's Walk, Lake Sallow, the Blindwater, Kingsmead). Look at every one, properly. Notice that no two have the same bones, that every one has something you'd tell a friend about, and that you can say what each Pokémon is up to. Yours has to hang next to them **and not look like any of them**. `houses.png` in there is what the town houses look like now.

Then the lead's own, for the land: `/home/claude/scratch/hand/show/hanging_stair.png`, `slag_mesa.png`, `brink.png`, `smokestack_parade.png`, `dry_tide.png`, `drownings_new.png`, `gloamwood_verge.png`, `downflame_road.png`.
Then `/home/claude/scratch/hand/ref/three.png`: Emerald's Routes 119, 120 and 114. Then your map's old picture (same folder) and its old file in `mapgen/natural/drawn/`. The old drawing is a first draft with square ponds, square grass, straight cliffs, right-angle roads and bare floor. You are replacing it, not touching it up.

Read `design/MAP_STUDY.md` down to "What each thing is for" and its table of jobs. The short of it:

- **Start full, then carve.** Canvas starts as all wood (or rock, or sea). Cut the ground out.
- **Slants, not steps.** Shapes turn one or two tiles at a time. Nothing is a rectangle unless a person built it, and then it looks built.
- **Grass fills corners** in stands of 30 to 100, against the wood, the bank or the rock. No lawns: nothing walkable is more than two steps from something, unless it's a road or a square with a reason.
- **One step up is one line of rock.** A cliff is 3 or 4 lines. Give each its own `edge()`. Let them part into a shelf somewhere and close up at the stairs and the falls. Steps are exactly as tall as the lines they cross.
- **Roads come square to their steps and bend with the land.** `python3 mapgen/natural/joins.py NAME` lists any that miss.
- **A pool tapers. A river has bends.** Water starts somewhere and goes somewhere.
- **Everything you can't walk on is wood, water or rock.** Never blank.
- **Heights and falls:** waterfalls only draw straight down, over rows where the water's column doesn't shift; keep the river's x steady for a few rows above and below a cliff.

## Things (props): one reason each, or leave it out

This is what "out of place" was. Before you put a thing down, finish the sentence "it's here because…". Not "to fill the gap".

- A boat is in the water, or pulled up on a bank next to it. Not on a road, not in a field.
- A lamp or a brazier marks a bend, a stair, a bridge or a door. Not one every eight tiles unless the place is about its lamps.
- A boulder lies at the foot of a face, in a stream or on a bank. Not alone in the grass.
- A statue has a square, or a ruin, or a grave round it. A bench faces something. A market stall has a street or a crowd.
- Crates and barrels stand by a door, a quay or a cart. A sign stands where the road forks or a place begins.
- Things from one country stay in it: no glowing pylons in a wood, no noodle stalls on a moor.
- Trees of one odd colour stand together, or one stands alone because that's the point of it.
- Group things. Three things that belong together beat nine spread out.

## Houses

A house never stands bare on open ground like a cutout. It has its back to something (a bank, trees, another house), a path to its door, and a yard: a fence, a garden bed, a woodpile, washing, a well. Two or three sit
together at different depths, never in a level row unless it's a planned street.

**Every building is a real drawing now** (`mapgen/data/real_kit.json`, put on the sheet by `tools/art/real_kit.py`, 2027-01-02). The ones code painted (`th_ sp_ wh_ lb_ gt_ cv_` and the `wb_ ch_ cu_ red_ blue_` roofs) come off every map.

- **Look first:** `docs/real_kit/COUNTRY.png`, one picture per country, with every name, its size in squares and its door in red: `saltmere free ossaria ashkaar verdance isenmar skyreach lucent cragholm gravenmoor cogsworth lowlight wyrmrest crownhaven lumen`.
  Stay in your country's picture; a few pieces are in two. That's how each country gets its own architecture, so don't borrow from a neighbour because it's handy.
- **`h.house('hg98', x, y)`** sets a building down with its door on (x, y). `h.put('opera', x, y)` sets its top left corner. They are bigger than what was there (five or six squares across, six high, and a column of shadow on the right), so a street takes fewer of them. Plan the row; don't squeeze.
- **Shadows come with them.** They're the artists' own, see-through, and lie under whatever you put on top.
- **Doors.** A real door (a `warp` in `python3 /home/claude/scripts/squares.py ID`) stays on its square, always. A door that only has a line behind it (`python3 /home/claude/scripts/doors.py ID`, "Saltmere Door (4,6)") may move with its house: write
  `DOORS = {(4, 6): (5, 6), ...}` in your file, from the numbers in its name to its new square; one you leave out goes, with its line. Give each line to a house it fits. `SIGNS = {'Bell tower': (41, 54)}` moves a sign. Doorways with nothing behind them are drawn shut by themselves.
- **Walls, gates, towers, stairs, arches, bridges, water channels** in real stone, white (`stw_`) and tan (`stt_`): `h.wall(x0, x1, y, 'w')` runs one across (three rows), `h.wall_away(x, y0, y1, 'w', side='w')` runs one away from you, `h.bit('stw_arch_flat', column, row, (x, y))` sets down one square of any piece, so an
  arch can be as wide as your road. Read the gate in `mapgen/natural/drawn/saltmere_140.py`, the pattern for all of this.
- **No two big buildings alike in one view.** The narrow ones may stand in pairs, like a terrace.
- A town gets **one building nobody else has**, big enough to see from the gate. Ask the lead which are taken: `opera light_small` Saltmere, `cathedral museum grand bank ap_rosehall clocktower` Crownhaven, `ap_castle gl_tower hg71` Gravenmoor, `cooling factory hg96` Cogsworth, `hg73 hg75` Wyrmrest, `glass_tower ap_gold neo_*` Lumen,
  `dp66 ap_lab` Lucent, `tl3 mm17` Verdance, `ca0 ca3 kf_long` Isenmar, `td10 ga28` Ossaria, `dp91` Ashkaar.
- The nineteen great buildings are on the sheet now (`grand museum neo_tower hq glass neo_hospital bc_gym mm221 dp58 dp36 dp51 …`, all in the country pictures). Rooms have real walls and floors by themselves (`mapgen/natural/rooms.py` reads `mapgen/data/rooms.yaml`), and real furniture takes the old pieces' places by their names.

## Towns and cities

A town is a map like any other: one sentence, one big thing (a harbour, a gorge, a wall, a market, the way the ground climbs), then houses that grew round it. What's in the game now was laid out by scripts: level rows of fronts, square plazas, three-tile
bank walls. Look at what the others made of theirs: `ferrows_landing_100.png` (in `scratch/art/bryony/`), `frostwick_570.png` (`scratch/art/dill/`).

- **Doors stay where they are**, so each house stays roughly where it is; its shape, its neighbours, its yard, what's behind it and how the street reaches it are yours. A different house on the same door is fine if the door lands on the same square and the sign or the text still fits it. The Pokémon Center, the
  Mart and the Gym must be recognisable at a glance.
- **Streets are streets**: they bend, widen into a square where something happens, and go behind things. Streets climb by steps. Use the rock lines and steps of the brush, not the old wall kits, and let the ground do some of the work: a town on one level is a car park.
- **Districts of one city are one place.** Same stone, same roofs, and the streets meet at the edges.
- **Who's here:** a town's Pokémon belong to somebody or live off everybody. A cat on a warm step, a queue, a delivery, a fight over a fish head, a statue with a bird on it.
- `mapgen/raw` of the old town can have pieces worth keeping (a landmark built specially for it): `h.lay(ID, x0, y0, x1, y1, only=[...])` lifts one off the old map. The landmark buildings of the story keep their look.
- City maps carry a lot of scenes: read the spec's events and the story layers that name your map (`grep -ln "'ID'\|ID:" mapgen/layouts/story_*.py`) before you draw, so the squares where things happen have room round them and look like somewhere it would happen.

## Pokémon: the map is somebody's home

`h.life(who, x, y, does, path=[...], face='left', why='...')`. `who` is the internal name (`MACHOKE`). `python3 /home/claude/scripts/who.py ID` lists the wild ones on the map; start there, and add ones that would work, nest or
beg here. Between **6 and 14** on a road, more on a big one, **each doing one particular thing in one particular place**, usually in twos and threes: a mother and two young, a pair arguing over fish, a line of Ducklett crossing.

| does | what it does in the game |
|---|---|
| `stands` | on the spot, looking the way you say |
| `walks` | goes along `path` (squares you list, one after another) and back again. For work: hauling, patrolling, herding |
| `grazes` | drifts a step or two round where it is |
| `sleeps` | asleep. Wakes and looks at you if you speak to it |
| `bolts` | runs off when you come near, and it's gone until you come back |
| `swims` | along `path`, in water |
| `flies` | along `path`, over everything |

`why` is one plain sentence for the next person to read; players never see it. Don't put one in a doorway, on another thing, in front of a trainer, or where the way is one or two tiles wide. No legendaries or mythicals, no fossils out of
place, nothing with a story role (Zygarde, Giratina, Kyogre, Shuppet, Absol by itself).

## What has to stay

- **Every event stays exactly where it is**: people, trainers, signs, items, exits, puzzle boxes. `python3 /home/claude/scripts/sv.py ID | cut -c1-2500` prints the ground and lists them all. Draw the land round them so each one makes sense: a sign beside a road, a trainer on or beside it, an item in a pocket off the way.
- **Same size, same exits.** The same tileset unless you have to change it.
- **Whatever was shut has to stay shut.** If there's a gate, a thorn wall, a puzzle or a Surf-only place, you mustn't be able to walk (or swim) round it on your map. If the old file has `h.keep(ID, (x0,y0,x1,y1))`, that's a puzzle room: keep the line as it is and draw up to it.
- No new items, people or text. You're drawing land, things and Pokémon.
- **Never copy the layout of a map from another game.** Learn how they do it; draw ours.

## How to work

Your own folder: `/home/claude/scratch/art/<your name>/`. Make a file there called `NAME_ID.py` (the same name as the old one in `mapgen/natural/drawn/`). **Don't write anywhere else.** Don't build, don't commit, don't edit the tools, don't run the test suites. Read-only for everything in `/home/claude/prismfall`.

```
cd /home/claude/scratch/art/<your name>
MAP_DRAFTS=$PWD python3 /home/claude/prismfall/mapgen/natural/prove.py NAME_ID ID /home/claude/scratch/art/<your name>/NAME_ID.png 0.6 | tail -12
```

It must end `SHUT 0` and `CUT OFF 0`, with no `LIFE`, `LINES`, `TOO DEEP`, `NOBODY CAN TALK TO` or `COMES OPEN`. (`water on a …` under LINES means a river runs diagonally over a cliff: straighten it.) `NOTHING TO SEE` means a sign or hidden thing needs its object drawn: `pf_signpost` goes at (x, y-1) for a sign at (x, y).

**A good file to read for how it's written:** `mapgen/natural/drawn/hanging_stair_820.py`, then the last 100 lines of `mapgen/natural/sketch.py`. Read it for the *tools* and then write yours from nothing.
Letters: `#` deep wood, `.` open ground, `~` water, `%` second water, `_ = +` first, second and third road, `"` tall grass on green maps, `s` sand, `,` a tuft, `h` bush; anything else is in your `KEY` (`dict(b='tg_ash')`).
`Canvas.area(letter, corners...)`, `Canvas.run(letter, width, points...)` (a width-4 run centred on x covers x-2 to x+1). `edge(h, top, (x, y)…)`: from column x on, the last row of high ground is y. A flight of steps goes at that y. `mass(h, base, n, corners...)` for a body of rock. `h.planks(x0,y0,x1,y1,'pier')` for a bridge.
Stamps: `python3 -c "import sys; sys.path[:0]=['/home/claude/prismfall/mapgen','/home/claude/prismfall/mapgen/layouts']; from natural.sketch import *; print([(n,K.STAMPS[n]['w'],K.STAMPS[n]['h']) for n in K.STAMPS if 'WORD' in n])"`.

To read places off a picture: `MAP_DRAFTS=$PWD python3 /home/claude/scripts/grid.py NAME_ID ID x0 y0 x1 y1 out.png 24` crops a piece with its square numbers along the edges.

**Draw it in passes, and look at the picture (Read the PNG) after every one:**

1. The ground only: the big thing, the cliffs, the water, the road. No things yet. Is it a place? Would you know it from the others at a glance? If not, start again now, it's cheap.
2. Steps, bridges, grass, single trees.
3. The small places, the houses, the things that have reasons.
4. The Pokémon.
5. Look at it again as somebody who doesn't like it. Crop into it at full size (scale 1) in four or five places: where a road meets a stair, where water meets rock, where things stand together. Fix what you'd be embarrassed by. Expect two or three rounds of this.

The machine has two cores shared by everybody, so run one proof at a time and don't loop it.

**Walk it with the gates shut.** The proof doesn't do this. For every gate on your map (a thorn wall, a silk curtain, a cut tree, a rock to smash, a boulder puzzle, water you need Surf for), compare the old map with yours: from every exit, on foot and
swimming, with the gate shut, you must reach exactly the same people, items and doors as before. `/home/claude/scratch/art/dill/ref/ways.py NAME_ID` walks a draft from every
door and every edge, with people counted as walls too; copy it and set the folder to yours. Compare with the game as it was (08be95f2), never with somebody's first drawing: that's how a jetty to a Surf secret got through. If the original let you swim
round a puzzle, shut it: people are meant to meet our puzzles.

## No art made by code (Reuben, 2027-01-01: final)

> "no pixel art to be made by code, thats absolutely correct. if u need any artwork, tell gemini to generate it with image generation tools like nanobanana and whatnot.
> im tired of shit pixel art generated using code, i need real art which is either created with existing assets or with new assets, no using code to do pixel art, that shit sucks, period"

- **Nobody here makes or changes a picture with code. Ever.** No drawing, no recolouring, no stretching, no cutting a piece up, no putting a new stamp together before it's placed.
- **Real art comes from two places only:** assets that already exist (the other games' sheets we hold, asset packs), used as they are; and new assets, which Gemini makes with image generation.
- **If the piece you need doesn't exist, name it.** Put the nearest real piece there, and list what you wanted under "Art to ask for" in your report: what it is, how big in squares, where it goes. That list goes to Gemini.
- **What is drawing a map and stays yours:** laying kit tiles on the map's own three layers, in any combination. One tile of a bigger piece, a table top over a wall base, a dye tile over paving are all fine.
- **The kit itself is being replaced.** Most of our own pieces were made by code before this ruling. Buildings, town walls, gates and towers are replaced now (see Houses). Cave rock, manor rooms and small things follow. Where a real piece and one of ours would both do, take the real one
  (everything in `docs/real_kit/`, and `gl_ sh_ kf_ ak_ nt_ tr_` and the trees, cliffs, water and ground of the other games' sheets). `python3 /home/claude/scripts/made.py ID` lists what on a map was made by code.

## Edges of the map

- **Stepping over a map edge, the game only asks whether the square is completely solid** (Nettle read it in the engine: `isPassableFromEdge?`). A cliff rim or a one-way tile on an edge row can be crossed from the neighbour. Put tile 505 over any rim on an edge row.
- Hand in both sides of a join together when you change one.

## The side caves

There are 165 small caves off the roads (`design/SIDE_CAVES.md`: who draws which, and what's in each). A program carved every one of them on 20 December, three to five round rooms and three item balls,
with names like "Rat Run" and "Glyph Hollow 3". They're the very thing Reuben said he'd have stopped. So each one becomes a place somebody could describe:

- **One idea a cave, and it has to be yours for that cave only.** What made this hole, or who did, and what's happened in it since? A burrow is round because something turned round in it. A cellar has a house that used to be above it.
  Write down all your caves' ideas together before you draw the first, side by side, and throw out any two that are the same idea. Nothing from another cave's file with the numbers changed.
- **Small is good.** The picture is about 30 by 30; the cave needn't be. Two minutes, one good moment, and the way out. One or two rooms can be plenty. Leave the rest as rock.
- **It belongs to the land above it.** Same rock, same weather, same trouble. If the map above is yours, you know what's under it.
- **Give it a real name.** `NAME = "The Counting House"` at the top of your file, a name people nearby would use, no "Hollow 2". It's what the game shows when you walk in. No name of a person or place that isn't in `story/CANON.md`.
  Gemini has the last word on names. Search the project for the old name first (`grep -rn`): if a sign or a quest says it, keep the old name or tell me the line.
- **Two to six Pokémon, each doing something.** One of them is why you'd remember the place. Take them from who's wild there, or from who'd have moved in.
- **The items go where they'd really be**, one of them where you have to look for it: `MOVED = {(10, 7): (14, 9)}`, old square to new square. No new items and none taken away. The way out and the square you arrive on stay.
  A big Pokémon that's an event ("RB ...") can move the same way: give it the room it deserves.
- **No puzzles unless there was one.** A ledge, a bit of ice or a squeeze is fine if nobody can get stuck.
- Hand them in three or four at a time, a line or two on each. A cave takes a tenth of the time a road does, not a tenth of the care.

**What went wrong in the last thirty, so yours don't.**

- **One rock a cave.** A wall that changes colour along a straight line half way up reads as a mistake, however good the reason (ice creeping in, a stone hall in an earth bank). Let the floor, the water and the things in it say so. `h.dyed` is for a shape with an edge of its own: a vein, a root, a slab that fell.
- **An arena needs an audience.** A big bare floor where a fight happens is still a room somebody uses. In the Wyrmscar (`wyrmscar_depths_865.py`) the old dragons sit round the glass.
- **Gates stay gates.** Before you hand a map in, walk it with every gate shut: nobody may get round one, and a row of trigger squares has to reach from wall to wall. Saltmere's wall ran across its own north road for two days and no single-square check saw it.
- **Three soils, all real:** `E_floorpatch_` pinkish-tan earth, `L_floorpatch_` grey grit, `S_floorpatch_` dark trodden brown. Ores and crystals: `cr_COLOUR_t`, `_e`, `_c` (tall, egg, cluster) in eleven colours.

**Traps other people fell into.**

- A decal you can see through, laid over water or a wall with nothing above it, disappears when the map goes in (`passguard` takes it out so nobody walks through). These are safe: `pf_glow`, `lm_steam*`, `fw_smoke_*`.
- The grassy edges of `DARK` rock carry terrain tag 13, and the game lets you walk over them even though they look solid. Use slate.
- `Lock Water` isn't water to the game: nothing can swim in it. Use `Sea Cave`.
- `python3 -I mapgen/natural/joins.py path/to/your_map_123.py` checks your draft; with only a name it checks the one that's in the game.
- Rings. Heaps, shafts and hills drawn as one line inside the other at even steps look like a contour map. Let one line run out, slump one side, merge two.
- Rock against open sky, and decks hung off the side of it: copy the `Hung` class out of `/home/claude/scratch/art/heath/mast_ward_320.py` (it has everybody's fixes in it). A row of scene triggers is a gate too: `/home/claude/scratch/art/aster/_gates.py` counts them.
- Pieces people say we don't have, and we do: `mn_palm`, `mn_palm_big`, `mn_trunk`, `mn_trunk_open`, `nr_ruin`, `nr_colfall`, `pf_whalebone`, `lm_airship`, `wr_wartent`, `wr_bonecart`, `fw_skull`, `hb_crane`, `hb_boat1` to `4`, `cv_nest`, `mn_webhang`.
  Look through `K.STAMPS` by name before you do without. What we really don't have is in `gemini_recommends/2026-12-28_things-for-the-maps/REQUEST.md`; if your thing isn't in there, say so in your report.

## When a map is done

Say so in your report, per map: the one sentence, the big thing, the small places, who lives there, what you're least happy with, and anything that didn't fit (an event in a daft spot, a missing piece of art). Be honest about the weak parts; the lead will see them anyway.
