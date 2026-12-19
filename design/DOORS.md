# Every door, stair and map exit, checked (Claude, 2026-12-19)

Reuben: "go thru each and every map and make sure that all the doors / stairs and map elements that should result in
a map transition are working as intended. if they arent then fix them."

All 501 built maps and all 3,369 transfers on them were looked at twice: by a new static audit that treats each door
as a pair, and by opening every door in the real engine.

## How it was checked

**`tools/audit/doors.py`** (static, on the built maps, with the engine's own passability rules from `mapgen/reach.py`):

| Kind | What it means |
|---|---|
| stuck | a way in whose landing has no way out at all |
| noback | a walk-through door from A to B where nothing reachable from the landing leads back to A |
| mismatch | the way back exists but sets the player down far from the door they used |
| openedge | a walkable map edge beside an exit strip that the strip does not cover (the player walks to the edge and nothing happens) |
| artdoor | door art (a tile that is under a transfer almost everywhere else it is drawn) with nothing on it |
| bounce | a landing on a touch door (low: Essentials does not fire it) |

`--strict` fails on any stuck / noback / mismatch that is not low-confidence and not in `design/doors_known.json`; it
is in `tools/run_checks.sh` as the `doors` check, so a new broken door fails the checks.

**`tools/harness/visual/doors/011_DoorWalk.rb`** (the real engine): sets up every map, then for every door the player
walks through or talks to (1,350 after strips are counted once) puts the player beside it, runs the door's own
commands through the map interpreter, and compares where the player ends up with the audit. Each door is tried in
four story states (new game old story, new game reboot, late game old story, late game reboot).

## What the engine walk found

| | |
|---|---|
| Maps that set up | 501 of 501 |
| Doors that open and land where they should, on a tile the player can step off | 1,304 |
| Doors with two destinations (the walk takes the first; the other is listed as "elsewhere") | 23 |
| Doors the story or a puzzle keeps shut in all four states (braziers, quest flags, standing, the tide) | 18 |
| Scenes behind a talk (a boss fight starts) | 2 |
| Landing boxed in | 1: Thistledown Manor's attic stair, between the hatch and the two armchairs that are its puzzle (they move when looked at) |
| Events not present in any state | 2 (164 "Cellar door", 344 "Provost Ilsa Marr": not looked into) |
| Errors raised | 0 |

No door sent the player to the wrong map or into a wall.

## What was broken, and is fixed

All fixes are in one layer, `mapgen/layouts/story_zzz_door_fixes.py` (44 maps rebuilt); no layout of Gemini's was
edited.

**The way back set you down somewhere else (6).** Fixed to land by the door you used.

| Leaving | Going back used to land | Now |
|---|---|---|
| Wormwood Lea, east to the Ironway | 17 tiles inside Wormwood Lea | at the east exit |
| The Weeping Fen, north-east to Leechman's Walk | 32 tiles away | at the north-east exit |
| The Mast Glacier, east to Skaldfast | 35 tiles away | at the east exit |
| The Dry Tide, east gate to Duneholt | 55 tiles away | at the east gate |
| The Dreaming Quarter, rim trail to Cragholm | by the lift building, 33 tiles away | on the rim trail |
| The Blindwater, east dock to Mothwell | 7 tiles short | at the dock gate |

**No door back at all (5).**

- The Siege Camp: Glasswake's west road arrived on the camp's track; the track ran to the east edge with nothing on it.
- The Rimed Sands: the same, for Skaldfast's east road.
- The Pilgrim Pass: Wormwood Lea's road arrived three tiles from an east edge with nothing on it.
- Grudgestone Quarry B1F: the root curtain under the Hollow Sanctuary only said what was behind it. With the
  Sanctuary found it lets you through.
- Crownhaven's south gate went to the Ascent's summit, skipping the Coronation Road that leads into it.

**Two roads share one gate (4).** The gate's way back knew only one of them, so walking back put you on a different
map from the one you left. The gate now sends you back the way you came: the Looking-Glass Wood's west trail
(Antumbra Threshold / Mirror Mere), Underveil's north-east gate (the Drownings' pier / the Hanging Stair), Wallshadow
Row's west gate (Lanternroot / Coppice Ride), the Ashmarch's east gate (the Forge Terraces / the Caldera Gate).

**Exit strips narrower than their opening (25 strips on 17 maps, 186 tiles).** The player could walk to the map's edge
beside the exit and stop there. Each strip now covers its opening. The Glasswake, Verdigris, Dry Tide and Drownings
ones were 12 to 24 tiles short.

**Places that could not be reached (6 maps).**

- Gullcry Caves B1F: the ladder shaft on the floor above was a sign that said the rungs had rusted away. It is a
  ladder. (TM55, the Shell Bell and the Floe Pearl relic are down there.)
- Lumen's Skyport Terrace and Customs hall: the Skyport steps could be walked onto and led nowhere. Open after Act I;
  before that the guard's own line.
- Lumen's Council Ward and Council Chamber: the stair is railed off in the art, so the guard lets you up after Act I.
- Ebbmouth Sea Grotto: a skiff under the quay, from ten badges (its wild Pokémon are Lv 60).

**Six side roads into Act IV–V ground were open to a reboot save in any chapter** (a Chapter 6 player could walk onto
the Pilgrim Pass, Lv 85 wilds). They are shut on a reboot save until the chapter that goes there: the Dry Tide (14),
Mothwell from the Rootdeep (17), the Siege Camp, the Cinder Cape Warfort and Skaldfast (18), the Pilgrim Pass from
Wormwood Lea (19). Old-story saves are untouched.

**Ten doors only answered when stood on** (added 2026-12-19, found by the Acts IV–V walk). An action-button door
with no sprite, on a tile the player can walk onto, is one the engine only starts when the player stands on its tile
and presses the button. Facing it and pressing does nothing, and the first walk above passed them because it stood
on them. The walk of Chapter 16 pressed the button in front of the Midstair lift cage five times: that cage is the
main road down to Underveil. The ten: the Dovetail gangplank (100), the Brassfall Union Hall door (590), the
Hanging Stair's between-floors cage (820), the Coastwatch Archive door (821), the Surface Light Shaft (822), the two
Floodgate hatches (824, 825), the Midstair cage (830), the Goat-path and the Caravan well (926). Fixed in the engine,
not on the maps: `plugins/Prismfall Core/055_FacedDoors.rb` lets a door in front of the player answer the button
when nothing else did. Hidden items, plaques and floor marks (618 other stand-on spots) are unchanged.

## Lines I had to write (for Gemini to replace)

The Council guard's "open again" line, the Sea Grotto skiff's two lines, and the six "road is shut" lines. All are
marked `PLACEHOLDER` in the layer.

## Not fixed: these need a design decision, not a door

- **Hallow Strait, its Seabed and the Shardfall Isles (900, 901, 905)**: the post-game sea. Captain Edda's ferry runs
  from the Strait back to Ferrow's Landing and Crownhaven, but nothing at either port takes you out. The four Tapu
  monoliths, the Latias and Latios stones and the Prism Scale are there.
- **The Ruin Route's four maps (960–963)**: exits out, no way in.
- **Lumen's Spire District, Executive Gallery and Dark Stone Core (195, 198, 199)**: an older Lumen. The Spire's lobby
  opens onto the Concourse now and nothing leads to these.
- **Yesterday's Road's bleed arch into the Dreaming Quarter** is one-way: it sets you down on a plaza with no arch
  drawn. The way on is the rim trail to Cragholm.
- **Shop fronts with a sign and no inside**: Crownhaven's Imperial Emporium and Gilded Loom Outfitters, the Hall of
  Petitions. (441 house doors that only say they are locked are flavour; these three advertise goods.)
- **1,150 walkable edge runs with no exit near them** on 157 maps: the player can walk to the edge of the world
  across grass or paving. That is map art (trees or a fence along the edge), so it is listed, not changed.

`design/doors_known.json` holds the nine door pairs that are meant to be as they are, each with its reason.
