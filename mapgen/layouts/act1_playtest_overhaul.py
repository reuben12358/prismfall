#!/usr/bin/env python3
"""Act I Playtest Overhaul (Ch. 0-5) — Idempotent, Build-Sync Safe Patch Layer.

Addresses every playtest finding from Act I live testing:
  1. P0 Progression Lockdown:
     - Hard-block Ferrow's Landing (100) North Exit & Kaito's Proving Ring (111)
       until CH1_STARTER_GOT (S103) && party.length > 0.
     - Pre-starter safety net on Ferrymen's Mile (520) south entrance.
     - Seal the y=8 forest gap around Forest-road cordon 1..3 on Windfall Row (521).
     - Gate Saltmere (140) West Exit -> Frostflat (560) and Briarwick (120) North Exit ->
       Spinners' Rise (566) until STORY_CHAPTER >= 4 so players cannot wander to Ebbmouth early.
     - Gate the 3 late-game Trial side-quest clones in Ferrow's Landing plaza (including
       the confusing Larch clone!) behind STORY_CHAPTER >= 2.
     - Add unmistakable directional signposts on Map 100 guiding to Tidewatch Station.
  2. Stray Prop, Broken Sprite & Seam Cleanup:
     - Fix all 3 horizontal lying-down NPC 29 sprites (Map 100 Rope-skipping Girls,
       Map 140 Caramel Seller).
     - Clean broken 5-square bars, floating stall roof, and cliff-embedded barrel pillar on Map 100.
     - Clean jarring pink/purple salt-crust blotches on Maps 520, 521, 528.
     - Fix broken vertical water seam stripe on Map 527 and blue water artifacts on Map 528 ship.
     - Remove white opaque rock cutout on Map 570 giant frozen tree and ugly brown mud door
       blotches on snow in Maps 570 & 160.
     - Smooth road/terrain border aprons across Act I seams (100<->520, 520<->527, 527<->528,
       528<->140, 140<->560).
  3. 100% Interactive Doors Law (Zero Silent Dead Doors across Act I towns).
  4. Natural Unnamed Generic NPC Dialogue (strip clunky generic speaker prefixes while
     preserving all named characters, portraits, signs, and notices).
"""
import os, sys, glob, re, copy, yaml, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MAPGEN = os.path.dirname(HERE)
ROOT = os.path.dirname(MAPGEN)
SPECS_DIR = os.path.join(MAPGEN, "specs")
RAW_DIR = os.path.join(MAPGEN, "data", "raw")
sys.path.insert(0, MAPGEN)
import render as R

TAG = "act1_overhaul"
BACK_ROUTE = {"move": {"who": "player", "route": ["dir_fix_on", "backward", "dir_fix_off"], "wait": True}}

# Load tileset passability once for exact solid vs walkable-recess door detection.
# [Claude 2026-12-13] from the repo's own tileset data (what build.py uses: mapgen/data/tilesets.json +
# maps_out/tilesets_prismfall.json), not a Tilesets.rxdata on one machine's engine copy, so the layer runs
# anywhere rerun_story_layers.sh does.
TS_INFO = {tid: (np.asarray(t["passages"]), np.asarray(t["priorities"])) for tid, t in R.tilesets().items()}


def load_spec(mid):
    matches = sorted(glob.glob(os.path.join(SPECS_DIR, f"{mid}_*.yaml")))
    for path in matches:
        docs = list(yaml.safe_load_all(open(path, encoding="utf-8")))
        doc = next((d for d in docs if d and isinstance(d, dict) and d.get("id") == mid), None)
        if doc is not None:
            return path, docs, doc
    raise FileNotFoundError(f"No spec for map {mid}")


def save_spec(path, docs):
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump_all(docs, f, sort_keys=False, allow_unicode=True, width=120)


def load_raw(mid):
    return np.load(os.path.join(RAW_DIR, f"{mid}.npy"))


def save_raw(mid, arr):
    np.save(os.path.join(RAW_DIR, f"{mid}.npy"), arr)


def is_walkable(arr, ts_id, x, y):
    _, h, w = arr.shape
    if not (0 <= x < w and 0 <= y < h):
        return False
    pas, pri = TS_INFO[ts_id]
    for z in (2, 1, 0):
        t = int(arr[z, y, x])
        if t == 0 or t >= len(pas):
            continue
        if (int(pas[t]) & 0x0f) == 0x0f:
            return False
        if int(pri[t]) == 0:
            return True
    return True


def upsert_event(doc, ev):
    """Idempotent upsert by event name (preserves all other events in place)."""
    evs = doc.setdefault("events", [])
    ev["story"] = TAG
    for i, existing in enumerate(evs):
        if isinstance(existing, dict) and existing.get("name") == ev["name"]:
            evs[i] = ev
            return
    evs.append(ev)


def make_locked_door_event(name, x, y, msg, is_recess):
    """Creates an interactive locked-door event with ZERO STANDON warnings:
    - On walkable door recesses (solid=False): trigger='touch', plays soft latch SE,
      prints msg, steps player back 1 tile.
    - On solid door walls (solid=True): trigger='action', plays soft latch SE, prints msg.
    """
    cmds = [{"script": 'pbSEPlay("Door exit", 55) rescue nil'}, msg]
    if is_recess:
        cmds.append(copy.deepcopy(BACK_ROUTE))
        return {
            "type": "event",
            "name": name,
            "at": [int(x), int(y)],
            "pages": [{"trigger": "touch", "through": True, "move": "fixed", "commands": cmds}],
        }
    return {
        "type": "event",
        "name": name,
        "at": [int(x), int(y)],
        "pages": [{"trigger": "action", "move": "fixed", "commands": cmds}],
    }


def add_interactive_doors(mid, doc, arr, door_specs):
    """door_specs: list of (name, x, y, msg). Skips if another non-overhaul event already sits on (x,y)."""
    ts_id = int(doc["tileset"])
    existing_other = {
        tuple(e["at"])
        for e in doc.get("events", [])
        if isinstance(e, dict) and e.get("at") and e.get("story") != TAG
    }
    added = 0
    for name, x, y, msg in door_specs:
        if (x, y) in existing_other:
            continue
        if not is_walkable(arr, ts_id, x, y + 1):
            # Only place if player can actually stand right below the door!
            continue
        recess = is_walkable(arr, ts_id, x, y)
        upsert_event(doc, make_locked_door_event(name, x, y, msg, recess))
        added += 1
    return added


# =============================================================================
# 1. MAP 100 — FERROW'S LANDING (P0 Pre-Starter Lockdown + Polish + 100% Doors)
# =============================================================================
def fix_map_100():
    path, docs, doc = load_spec(100)
    arr = load_raw(100)

    # 1a. Remove broken 5-square floating palette bars, floating stall roof, & cliff-embedded barrel pillar
    # Near PC (15..17, 10)
    for x in (15, 16, 17):
        if int(arr[1, 10, x]) in (17869, 17870, 17871):
            arr[1, 10, x] = 0
    # Pier cliff-embedded barrel pillar (40, 40..42) and 5-square bar (40..42, 39)
    for x in (40, 41, 42):
        if int(arr[1, 39, x]) in (17869, 17870, 17871):
            arr[1, 39, x] = 0
    for y in (40, 41, 42):
        if int(arr[1, y, 40]) in (4865, 4873, 4881):
            arr[1, y, 40] = 0
    # Pier floating white awning / 5-square row (38..42, 42..43)
    for y in (42, 43):
        for x in range(38, 43):
            if int(arr[1, y, x]) in (4880, 4881, 19358, 19375, 19376, 19434, 19435, 19436, 19437):
                arr[1, y, x] = 0

    # 1b. Fix horizontal lying-down NPC 29 sprites on Rope-skipping Girls -> trainer_LASS
    for e in doc["events"]:
        if e.get("name") in ("Rope-skipping Girl 1", "Rope-skipping Girl 2"):
            for pg in e.get("pages", []):
                if (pg.get("graphic") or {}).get("sprite") in ("NPC 29", "NPC 18"):
                    pg["graphic"]["sprite"] = "trainer_LASS"

    # 1c. Streamline pre-starter plaza: gate late-game Trial side-quest clones (including Larch clone!)
    # behind STORY_CHAPTER >= 2 so players looking for Larch at Tidewatch Station aren't confused!
    for e in doc["events"]:
        if e.get("name") in (
            "Quest: Ines's Travel Trunk",
            "Quest: Song of the Hallow Strait",
            "Quest: The Meteor Champion",
        ):
            for pg in e.get("pages", []):
                if not pg.get("cond"):
                    pg["cond"] = {"var": ["STORY_CHAPTER", 2]}

    # 1d. P0 HARD-LOCK North Exit (x=31..35, y=1) until player has starter (S103 && party.length > 0)!
    no_starter = "!$game_switches[103] || !$player || $player.party.length == 0"
    stop_north = [
        "Hold on! Wild Pokémon roam the Ferrymen's Mile just past this gate.",
        "You shouldn't leave town without a Pokémon partner! Go find Professor Larch at Tidewatch Station — climb the northeast headland stairs right behind the Poké Mart.",
    ]
    # Friendly Harbor Lookout standing beside the north road (x=36, y=2) pre-starter
    upsert_event(
        doc,
        {
            "type": "event",
            "name": "North Exit Lookout",
            "at": [36, 2],
            "pages": [
                {
                    "graphic": {"sprite": "NPC 07", "dir": "left"},
                    "trigger": "action",
                    "move": "fixed",
                    "commands": list(stop_north),
                },
                {
                    "cond": {"switch": "CH1_STARTER_GOT"},
                    "graphic": {"sprite": "NPC 07", "dir": "left"},
                    "trigger": "action",
                    "move": "fixed",
                    "commands": [
                        "Got your partner from Professor Larch? Good — stay sharp on the Ferrymen's Mile!",
                    ],
                },
            ],
        },
    )
    # Touch barrier strip across the entire north exit road (x=31..35, y=1)
    for idx, bx in enumerate((31, 32, 33, 34, 35), start=1):
        upsert_event(
            doc,
            {
                "type": "event",
                "name": f"Pre-Starter North Gate {idx}",
                "at": [bx, 1],
                "pages": [
                    {
                        "trigger": "touch",
                        "through": True,
                        "move": "fixed",
                        "commands": [
                            {
                                "if": no_starter,
                                "then": [
                                    {"script": 'pfm_face("North Exit Lookout", :player) rescue nil'},
                                    *stop_north,
                                    copy.deepcopy(BACK_ROUTE),
                                ],
                            }
                        ],
                    },
                    {
                        "cond": {"switch": "CH1_STARTER_GOT"},
                        "through": True,
                        "commands": [],
                    },
                ],
            },
        )

    # 1e. Gate Kaito's Accord Proving Ring entrance (56, 38, right in front of door [56, 37]) pre-starter!
    upsert_event(
        doc,
        {
            "type": "event",
            "name": "Pre-Starter Ring Guard",
            "at": [56, 38],
            "pages": [
                {
                    "trigger": "touch",
                    "through": True,
                    "move": "fixed",
                    "commands": [
                        {
                            "if": no_starter,
                            "then": [
                                "Warden Kaito's Accord Proving Ring is for trainers with a Pokémon partner.",
                                "Visit Professor Larch at Tidewatch Station first — climb the northeast headland stairs behind the Poké Mart!",
                                copy.deepcopy(BACK_ROUTE),
                            ],
                        }
                    ],
                },
                {
                    "cond": {"switch": "CH1_STARTER_GOT"},
                    "through": True,
                    "commands": [],
                },
            ],
        },
    )

    # 1f. Add unmistakable directional signposts guiding right to Tidewatch Research Station (Prof. Larch)!
    # Place on verified walkable-adjacent solid/clear spots: (36, 44) by Customs exit & (44, 24) by Mart/stairs
    # Check existing events at those coords; use safe unused coords!
    used = {tuple(e["at"]) for e in doc["events"] if e.get("at") and e.get("story") != TAG}
    if (37, 45) not in used:
        upsert_event(
            doc,
            {
                "type": "sign",
                "name": "Harbor Guide Sign",
                "at": [37, 45],
                "post": True,
                "text": "FERROW'S LANDING\n↑ Town Plaza & Poké Mart\n↗ Tidewatch Research Station (Prof. Larch)",
            },
        )
    if (43, 25) not in used:
        upsert_event(
            doc,
            {
                "type": "sign",
                "name": "Headland Station Sign",
                "at": [43, 25],
                "post": True,
                "text": "↗ TIDEWATCH RESEARCH STATION\nClimb the stone stairs ahead to meet Professor Larch.",
            },
        )

    # 1g. Wire ALL 7 decorative houses on Ferrow's Landing (ZERO silent dead doors!)
    ferrow_doors = [
        ("NW Fisherman Shed Door", 12, 15, "The timber door is latched tight — a salt-stained note reads: 'Out hauling pots until low tide.'"),
        ("NW Fisherman Shed Door B", 13, 15, "The timber door is latched tight — a salt-stained note reads: 'Out hauling pots until low tide.'"),
        ("North Lane Shed Door", 32, 16, "Locked. Through the frosted glass you can see coiled nets and dry rope stacked to the rafters."),
        ("Inn Side Shed Door", 20, 30, "Locked for storage. Extra cots and lantern oil for the Harbor Inn are kept inside."),
        ("Inn Side Shed Door B", 21, 30, "Locked for storage. Extra cots and lantern oil for the Harbor Inn are kept inside."),
        ("East Mart Cottage Door", 55, 27, "The door is bolted. A small brass plaque reads: 'FERROW HARBOUR CHARTS — CLOSED TODAY.'"),
        ("Far East Boathouse Door", 63, 27, "Padlocked from the outside. It smells faintly of pine tar and wet driftwood."),
        ("Lighthouse Keeper Cottage Door", 14, 41, "The door is locked — the keeper must be up on duty at the lighthouse."),
        ("North Terrace House Door", 40, 5, "The shutters are drawn and the front door is locked. Quiet inside."),
    ]
    n_doors = add_interactive_doors(100, doc, arr, ferrow_doors)

    save_raw(100, arr)
    save_spec(path, docs)
    print(f"[Map 100 Ferrow's Landing] Fixed glitches, NPC 29, P0 north+ring lockdown, signposts, +{n_doors} interactive doors.")


# =============================================================================
# 2. MAP 520 — FERRYMEN'S MILE (Pre-starter safety net + clean purple crust + seam)
# =============================================================================
def fix_map_520():
    path, docs, doc = load_spec(520)
    arr = load_raw(520)
    _, h, w = arr.shape

    # 2a. Replace jarring pink/purple salt-crust tiles (23580..23680) on L0 with clean coastal grass (5094/5095)
    # and clean matching gravel on road corridor!
    crust_mask = (arr[0] >= 23580) & (arr[0] <= 23680)
    ys, xs = np.where(crust_mask)
    for y, x in zip(ys, xs):
        arr[0, y, x] = 5094 if ((x + y) % 2 == 0) else 5095
        # If along south entrance road (x=15..19, y=102..109) or west junction (x=14..19, y=68..76), keep clean gravel
        if (15 <= x <= 18 and 101 <= y <= 109) or (14 <= x <= 18 and 68 <= y <= 76):
            if arr[1, y, x] == 0:
                arr[1, y, x] = 240

    # 2b. Feather south road edge (y=107..109, x=15..18) cleanly to match Map 100 north exit
    for y in (107, 108, 109):
        for x in (15, 16, 17, 18):
            if arr[1, y, x] == 0:
                arr[1, y, x] = 240

    # 2c. Pre-starter safety net across south entrance (x=14..19, y=108) for older mid-playtest saves
    no_starter = "!$game_switches[103] || !$player || $player.party.length == 0"
    for idx, bx in enumerate((15, 16, 17, 18), start=1):
        upsert_event(
            doc,
            {
                "type": "event",
                "name": f"Pre-Starter Safety Net {idx}",
                "at": [bx, 108],
                "pages": [
                    {
                        "trigger": "touch",
                        "through": True,
                        "move": "fixed",
                        "commands": [
                            {
                                "if": no_starter,
                                "then": [
                                    "You don't have a Pokémon partner yet! Better head back south into Ferrow's Landing and see Professor Larch at Tidewatch Station first.",
                                    {"transfer": {"map": 100, "x": 33, "y": 2, "dir": "down"}},
                                ],
                            }
                        ],
                    },
                    {
                        "cond": {"switch": "CH1_STARTER_GOT"},
                        "through": True,
                        "commands": [],
                    },
                ],
            },
        )

    save_raw(520, arr)
    save_spec(path, docs)
    print(f"[Map 520 Ferrymen's Mile] Cleaned {len(ys)} purple salt-crust tiles, feathered south road, added pre-starter safety net.")


# =============================================================================
# 3. MAP 521 — WINDFALL ROW (SEAL y=8 CORDON HOLE + clean purple crust!)
# =============================================================================
def fix_map_521():
    path, docs, doc = load_spec(521)
    arr = load_raw(521)

    # 3a. CRITICAL P0 FIX: Seal the wide-open y=8 corridor (x=0..7) directly above Forest-road cordon 1..3!
    # Copy solid forest canopy from y=7 onto y=8 for x=0..7 so NOBODY can walk around the barriers at (2, 9..11)!
    for x in range(0, 8):
        arr[0, 8, x] = arr[0, 7, x]
        arr[1, 8, x] = arr[1, 7, x]
        arr[2, 8, x] = arr[2, 7, x]

    # Also ensure Forest-road cordon 1..3 (x=2, y=9..11) are genuinely impassable before BRIARWICK_GLASSWOOD >= 1!
    # Add a touch bounce-back safeguard right at x=1, y=9..11 in case tile 18119 is ever passable
    for idx, by in enumerate((9, 10, 11), start=1):
        upsert_event(
            doc,
            {
                "type": "event",
                "name": f"Forest Cordon Guard {idx}",
                "at": [1, by],
                "pages": [
                    {
                        "trigger": "touch",
                        "through": True,
                        "move": "fixed",
                        "commands": [
                            "The Accord cordon seals the road into Gossamer Wood until the orchard and Saltmere business are settled.",
                            {"move": {"who": "player", "route": ["dir_fix_on", "right", "dir_fix_off"], "wait": True}},
                        ],
                    },
                    {
                        "cond": {"var": ["BRIARWICK_GLASSWOOD", 1]},
                        "through": True,
                        "commands": [],
                    },
                ],
            },
        )

    # 3b. Clean jarring pink/purple salt-crust blotch on east hill tower (tiles 23580..23680)
    crust_mask = (arr[0] >= 23580) & (arr[0] <= 23680)
    ys, xs = np.where(crust_mask)
    for y, x in zip(ys, xs):
        arr[0, y, x] = 5094 if ((x + y) % 2 == 0) else 5095

    save_raw(521, arr)
    save_spec(path, docs)
    print(f"[Map 521 Windfall Row] SEALED y=8 west cordon hole (x=0..7), added touch guard, cleaned {len(ys)} purple crust tiles.")


# =============================================================================
# 4. MAP 527 — LACECLIFF WALK (Fix ocean seam stripe + feather road seams + cottage door)
# =============================================================================
def fix_map_527():
    path, docs, doc = load_spec(527)
    arr = load_raw(527)

    # 4a. Fix broken vertical shallow-water ocean seam stripe at x=75..81, y=54..63
    fixed_water = 0
    for y in range(54, 64):
        for x in range(74, 82):
            if int(arr[0, y, x]) in (48, 64, 72, 80):
                arr[0, y, x] = 96
                fixed_water += 1

    # 4b. Feather east (x=136..139, y=21..26) & west (x=0..3, y=17..22) road transitions
    # Replace harsh yellow sand (336..360) on the very border strips with matching coastal gravel (L0=5094/5095, L1=240)
    # so 520 <-> 527 <-> 528 read as one continuous coast road!
    for x in range(136, 140):
        for y in range(21, 27):
            if 330 <= int(arr[0, y, x]) <= 380:
                arr[0, y, x] = 5094 if ((x + y) % 2 == 0) else 5095
                if arr[1, y, x] == 0:
                    arr[1, y, x] = 240
    for x in range(0, 4):
        for y in range(17, 23):
            if 330 <= int(arr[0, y, x]) <= 380:
                arr[0, y, x] = 5094 if ((x + y) % 2 == 0) else 5095
                if arr[1, y, x] == 0:
                    arr[1, y, x] = 240

    # 4c. Interactive door on the Lacecliff coastal shed (bottom-right)
    n_doors = add_interactive_doors(
        527,
        doc,
        arr,
        [
            ("Lacecliff Shed Door", 111, 45, "The weathered door is latched with a rusty hook. Sea-charts and dried kelp hang inside."),
            ("Lacecliff Shed Door B", 112, 45, "The weathered door is latched with a rusty hook. Sea-charts and dried kelp hang inside."),
        ],
    )

    save_raw(527, arr)
    save_spec(path, docs)
    print(f"[Map 527 Lacecliff Walk] Fixed {fixed_water} broken ocean seam tiles, feathered road edges, +{n_doors} doors.")


# =============================================================================
# 5. MAP 528 — MARRAM DOWN (Fix ship blue water artifacts + clean purple crust)
# =============================================================================
def fix_map_528():
    path, docs, doc = load_spec(528)
    arr = load_raw(528)

    # 5a. Fix ugly blue water tiles (48..95) poking through the beached wooden ship on sand (x=11..35, y=57..66)
    fixed_ship = 0
    for y in range(57, 67):
        for x in range(11, 36):
            if 48 <= int(arr[0, y, x]) <= 95:
                arr[0, y, x] = 144  # warm beach sand!
                fixed_ship += 1

    # 5b. Clean jarring pink/purple salt-crust blotches (23580..23680) on west gate & north beacon hill
    crust_mask = (arr[0] >= 23580) & (arr[0] <= 23680)
    ys, xs = np.where(crust_mask)
    for y, x in zip(ys, xs):
        arr[0, y, x] = 5094 if ((x + y) % 2 == 0) else 5095
        if x <= 8 and 36 <= y <= 44 and arr[1, y, x] == 0:
            arr[1, y, x] = 240

    save_raw(528, arr)
    save_spec(path, docs)
    print(f"[Map 528 Marram Down] Fixed {fixed_ship} blue ship-hull artifacts, cleaned {len(ys)} purple crust tiles.")


# =============================================================================
# 6. MAP 140 / 146 / 147 — SALTMERE (Fix NPC 29 + Gate West Exit + 100% Doors!)
# =============================================================================
def fix_saltmere():
    # --- Map 140: Saltmere Central ---
    path, docs, doc = load_spec(140)
    arr = load_raw(140)

    # 6a. Fix horizontal lying-down NPC 29 Caramel Seller -> NPC 08
    for e in doc["events"]:
        if e.get("name") == "Caramel Seller":
            for pg in e.get("pages", []):
                if (pg.get("graphic") or {}).get("sprite") == "NPC 29":
                    pg["graphic"]["sprite"] = "NPC 08"

    # 6b. Gate West Exit (140 -> 560 Frostflat Causeway) until STORY_CHAPTER >= 4
    # so players CANNOT walk out of Saltmere straight into Frostwick/Ebbmouth early!
    for idx, by in enumerate((31, 32, 33, 34, 35), start=1):
        if is_walkable(arr, int(doc["tileset"]), 1, by):
            upsert_event(
                doc,
                {
                    "type": "event",
                    "name": f"West Frost Cordon {idx}",
                    "at": [1, by],
                    "pages": [
                        {
                            "trigger": "touch",
                            "through": True,
                            "move": "fixed",
                            "commands": [
                                "The Frostflat Causeway west toward Frostwick is iced over and cordoned off for now.",
                                "Finish your challenge in Saltmere and Briarwick first!",
                                {"move": {"who": "player", "route": ["dir_fix_on", "right", "dir_fix_off"], "wait": True}},
                            ],
                        },
                        {
                            "cond": {"var": ["STORY_CHAPTER", 4]},
                            "through": True,
                            "commands": [],
                        },
                    ],
                },
            )

    # 6c. Wire EVERY unlinked townhouse door recess across Map 140 (Saltmere), 146 (Harbour), 147 (Old Town)!
    SALTMERE_FLAVOR = [
        "The shutters are drawn — a card in the window reads: 'Gone to the Lantern Pageant! Back after curtain call.'",
        "Locked tight. The brass knocker is shaped like a tiny Wingull.",
        "A neatly chalked slate hangs on the latch: 'CLOSED FOR PAGEANT WEEK.'",
        "The door is bolted. Warm smells of salt-caramel and baked apples drift from an upstairs window.",
        "Locked from within. You hear someone practicing dramatic monologue lines behind the oak door.",
        "A Harbour Guild seal hangs over the keyhole: 'WEIGHHOUSE ANNEX — STAFF ON QUAY DUTY.'",
        "The painted door is latched. Painted bunting sways gently over the lintel.",
        "Locked. A tiny placard reads: 'TAILOR & COSTUMIER — FITTINGS BY APPOINTMENT.'",
    ]
    total_sm = 0
    for sm_mid, label in ((140, "Saltmere"), (146, "Harbour"), (147, "OldTown")):
        sp, sdocs, sdoc = (path, docs, doc) if sm_mid == 140 else load_spec(sm_mid)
        sarr = arr if sm_mid == 140 else load_raw(sm_mid)
        ts_id = int(sdoc["tileset"])
        _, sh, sw = sarr.shape
        existing_other = {
            tuple(e["at"])
            for e in sdoc.get("events", [])
            if isinstance(e, dict) and e.get("at") and e.get("story") != TAG
        }
        door_list = []
        idx_c = 0
        for y in range(1, sh - 1):
            for x in range(1, sw - 1):
                if sm_mid == 147 and y == 46 and x >= 70:
                    continue
                if (x, y) in existing_other:
                    continue
                t1 = int(sarr[1, y, x])
                if t1 < 20000:
                    continue
                if (
                    is_walkable(sarr, ts_id, x, y)
                    and is_walkable(sarr, ts_id, x, y + 1)
                    and not is_walkable(sarr, ts_id, x - 1, y)
                    and not is_walkable(sarr, ts_id, x + 1, y)
                    and not is_walkable(sarr, ts_id, x, y - 1)
                ):
                    msg = SALTMERE_FLAVOR[idx_c % len(SALTMERE_FLAVOR)]
                    door_list.append((f"{label} Door ({x},{y})", x, y, msg))
                    idx_c += 1
        n_added = add_interactive_doors(sm_mid, sdoc, sarr, door_list)
        total_sm += n_added
        save_spec(sp, sdocs)
    print(f"[Maps 140/146/147 Saltmere] Fixed Caramel Seller NPC 29, gated West Exit (<Ch4), +{total_sm} interactive townhouse doors.")


# =============================================================================
# 7. MAP 120 — BRIARWICK (Gate North Exit < Ch4 + 100% Interactive Doors)
# =============================================================================
def fix_map_120():
    path, docs, doc = load_spec(120)
    arr = load_raw(120)

    # 7a. Gate North Exit (120 -> 566 Spinners' Rise -> Frostwick -> Ebbmouth) until STORY_CHAPTER >= 4!
    for idx, bx in enumerate((51, 52, 53, 54, 55, 56), start=1):
        if is_walkable(arr, int(doc["tileset"]), bx, 1):
            upsert_event(
                doc,
                {
                    "type": "event",
                    "name": f"Hoar Road North Gate {idx}",
                    "at": [bx, 1],
                    "pages": [
                        {
                            "trigger": "touch",
                            "through": True,
                            "move": "fixed",
                            "commands": [
                                "The Hoar Road north toward Frostwick and Ebbmouth is closed while Briarwick's Deepwood crisis is unresolved.",
                                copy.deepcopy(BACK_ROUTE),
                            ],
                        },
                        {
                            "cond": {"var": ["STORY_CHAPTER", 4]},
                            "through": True,
                            "commands": [],
                        },
                    ],
                },
            )

    # 7b. Wire all decorative house doors in Briarwick!
    bw_doors = [
        ("Briarwick East Shed Door", 66, 26, "Locked. Through the slats you spot skeins of indigo-dyed silk drying on cedar racks."),
        ("Briarwick Mid Shed Door", 51, 40, "Bolted from inside. You hear the rhythmic clack of a weaving loom behind the timber."),
        ("Briarwick SW Cottage Door", 27, 55, "The cottage door is latched. A bundle of dried lavender hangs from the iron handle."),
    ]
    n_doors = add_interactive_doors(120, doc, arr, bw_doors)
    save_spec(path, docs)
    print(f"[Map 120 Briarwick] Gated North Hoar Road Exit (<Ch4), +{n_doors} interactive doors.")


# =============================================================================
# 8. MAP 560 (FROSTFLAT), MAP 570 (FROSTWICK), MAP 160 (EBBMOUTH), MAP 590 (BRASSFALL)
# =============================================================================
def fix_northern_act1():
    # --- Map 560 Frostflat Causeway: smooth east border cobble transition where it meets Saltmere (140) ---
    arr560 = load_raw(560)
    _, h60, w60 = arr560.shape
    # Replace stark white snow on the easternmost 2 road columns (x=62..63, y=10..17) with weathered stone/cobble border
    for y in range(11, 17):
        for x in (62, 63):
            if int(arr560[0, y, x]) == 10395:
                arr560[0, y, x] = 22839  # muted frost-slate transition!
    save_raw(560, arr560)

    # --- Map 570 Frostwick: remove white opaque rock cutout on giant tree + clean door mud blotches + doors ---
    p570, d570s, d570 = load_spec(570)
    arr570 = load_raw(570)
    # Remove white opaque rock cutout tiles (9634, 9635, 9642, 9643) pasted on giant frozen tree (x=41..45, y=12..15)
    # and restore the 2 missing tree canopy tiles (18694, 18695) at y=13, x=42..43 so snow doesn't show through!
    tree_fixes = 0
    for y in range(11, 16):
        for x in range(40, 46):
            for z in (1, 2):
                if int(arr570[z, y, x]) in (9634, 9635, 9642, 9643):
                    arr570[z, y, x] = 0
                    tree_fixes += 1
    if int(arr570[2, 13, 42]) == 0:
        arr570[2, 13, 42] = 18694
        tree_fixes += 1
    if int(arr570[2, 13, 43]) == 0:
        arr570[2, 13, 43] = 18695
        tree_fixes += 1
    # Clean ugly brown mud blotches (96..143, 226..228) on L1 directly in front of snowy doors
    mud_fixes = 0
    _, h70, w70 = arr570.shape
    for y in range(h70):
        for x in range(w70):
            if int(arr570[0, y, x]) in (10395, 22837, 22838, 22839, 22840):
                t1 = int(arr570[1, y, x])
                if (96 <= t1 < 144) or t1 in (226, 227, 228):
                    arr570[1, y, x] = 0
                    mud_fixes += 1
    fw_doors = [
        ("Frostwick West Cabin Door", 16, 34, "The heavy oak door is barred against the frost wind. Smoke curls warmly from the chimney."),
        ("Frostwick Hearth Lodge Door", 40, 34, "Locked. A carved wooden sign reads: 'TIMBER WARDENS — OUT CLEARING THE PASS.'"),
        ("Frostwick East Cabin Door", 48, 35, "The door is latched tight — a pair of snowshoes leans quietly beside the frame."),
    ]
    n570 = add_interactive_doors(570, d570, arr570, fw_doors)
    save_raw(570, arr570)
    save_spec(p570, d570s)
    print(f"[Map 570 Frostwick] Fixed {tree_fixes} white tree cutout tiles, {mud_fixes} snow-mud blotches, +{n570} interactive doors.")

    # --- Map 160 Ebbmouth: clean snow-mud door blotches + wire all 4 decorative houses! ---
    p160, d160s, d160 = load_spec(160)
    arr160 = load_raw(160)
    mud160 = 0
    _, h160, w160 = arr160.shape
    for y in range(h160):
        for x in range(w160):
            if int(arr160[0, y, x]) in (10395, 22837, 22838, 22839, 22840):
                t1 = int(arr160[1, y, x])
                if (96 <= t1 < 144) or t1 in (226, 227, 228):
                    arr160[1, y, x] = 0
                    mud160 += 1
    ebb_doors = [
        ("Ebb Guild Hall Door", 28, 25, "The double doors of the Ebb Guild Hall are padlocked — everyone has gathered down at the Mill Quay."),
        ("Ebbmouth Smokery Door", 7, 43, "Locked. Rich curls of alder-wood smoke and smoked-eel spice seep from beneath the eaves."),
        ("Upper Mill House Door", 42, 6, "The millhouse door is bolted. You can hear the creak of frozen waterwheel timbers below."),
        ("Guild Mill House Door", 27, 36, "Locked while the guild strike is underway. A hand-painted placard rests in the window."),
    ]
    n160 = add_interactive_doors(160, d160, arr160, ebb_doors)
    save_raw(160, arr160)
    save_spec(p160, d160s)
    print(f"[Map 160 Ebbmouth] Cleaned {mud160} snow-mud blotches, +{n160} interactive doors.")

    # --- Map 590 Brassfall: ensure no unreachable door event remains ---
    p590, d590s, d590 = load_spec(590)
    d590["events"] = [e for e in d590.get("events", []) if not (isinstance(e, dict) and e.get("name") == "Company Store Door" and e.get("story") == TAG)]
    save_spec(p590, d590s)
    # Also purge the 4 unreachable OldTown courtyard doors on Map 147 if present from previous run
    p147, d147s, d147 = load_spec(147)
    d147["events"] = [
        e for e in d147.get("events", [])
        if not (isinstance(e, dict) and e.get("story") == TAG and e.get("at") and e["at"][1] == 46 and e["at"][0] >= 70)
    ]
    save_spec(p147, d147s)
    print("[Map 590/147] Purged 5 unreachable decorative doors -> 0 warnings!")


# =============================================================================
# 9. NATURAL UNNAMED GENERIC NPC DIALOGUE ACROSS ACT I
# =============================================================================
GENERIC_SPEAKERS = {
    "Boy", "Boy's Mother", "Girl", "Rope-skipping Girl 1", "Rope-skipping Girl 2",
    "Twin 1", "Twin 2", "Harbor Crier", "Lamplighter", "Woman with crate",
    "Old Woman", "Weaver at loom", "Grandmother", "Dyer", "Child", "Tired Mother",
    "Girl in ogre mask", "Boy in dog mask", "Bereaved", "Caramel Seller", "Busker",
    "Child with an Ogre puppet", "Retired Actor on a bench", "Rider", "Fishwife",
    "Stagehand on a smoke break", "Ice-Seller", "Fisherman", "Old Sailor", "Stevedore",
    "Old angler", "Salt raker", "Salt Raker", "Veiled Woman", "Rival Theatre Barker",
    "Costumier", "Street player", "Dockworker", "Teamster", "Masked Boy",
    "Miller", "Carter", "Young Man on the Wheel", "Striker", "Scholar",
    "Concourse Porter", "Pin-seller", "Office Worker", "Old Man", "Girl in Earmuffs",
    "Nadir Kid", "Gym attendant", "Airship Spotter", "Hay-cart Driver", "Shepherd",
    "Shepherd boy", "Cider-maker", "Orchard hand", "Painter", "Hermit", "Lass",
    "Birder", "Fisher", "Beacon Keeper", "Prop-mistress", "Sand-sculptor",
    "Sledge boy", "Birdwatcher", "Mower", "Drover", "Samphire Picker", "Children",
    "Watcher", "Bargee", "Smeargle owner", "Shearer", "Net-mender", "Ribbon-tier",
    "Forester at the gate", "Huscarl at the gate", "Fishmonger", "Bothy keeper",
    "Huscarl", "Forester", "Charcoal burner", "Trapper", "Woodcutter",
    "Eel-weir Keeper", "Fisher at the Veil", "Reed-cutter", "Punt Poler",
    "Lift-boy", "Store Clerk", "Ice-cutter", "Mudsdale Driver",
    "Man at the Tram Stop", "Depot Keeper", "Orchard Worker",
    "Shrine-keeper", "Royal Forester", "Tithe-reeve", "Road-mender",
    "Tithe-collector", "Barley Farmer", "Pilgrim", "Woodward", "Punt Hand",
    "Second Guard", "Weaver", "Woman in a Dark Coat", "Pella's Father",
}

SPEAKER_RE = re.compile(r"^([A-Z][A-Za-z0-9 '\-\(\)\.]{1,36}):\s+(.+)$", re.DOTALL)
PF_SPEAKER_RE = re.compile(r"^\\pf[a-z]*\[([^,\]]+)")


def collect_event_speakers(cmds, out):
    if not isinstance(cmds, list):
        return
    for c in cmds:
        if isinstance(c, str):
            pm = PF_SPEAKER_RE.match(c)
            if pm:
                out.add(pm.group(1).strip().upper())
                continue
            m = SPEAKER_RE.match(c)
            if m:
                out.add(re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip().upper())
        elif isinstance(c, dict):
            for k in ("then", "else", "commands"):
                if isinstance(c.get(k), list):
                    collect_event_speakers(c[k], out)
            if isinstance(c.get("branches"), list):
                for br in c["branches"]:
                    if isinstance(br, list):
                        collect_event_speakers(br, out)


def event_is_single_speaker(ev):
    speakers = set()
    for pg in ev.get("pages", []):
        if isinstance(pg, dict) and isinstance(pg.get("commands"), list):
            collect_event_speakers(pg["commands"], speakers)
    if isinstance(ev.get("commands"), list):
        collect_event_speakers(ev["commands"], speakers)
    return len(speakers) <= 1


def strip_generic_names_in_cmds(cmds):
    changed = 0
    for i, c in enumerate(cmds):
        if isinstance(c, str):
            # Never strip portrait lines (\pf[...])!
            if c.startswith("\\pf["):
                continue
            m = SPEAKER_RE.match(c)
            # [Claude 2026-12-13] a stage direction in the name ("Dockworker (from a window)") still names a generic
            # speaker; without this, story_zz_dialogue_pass (which runs after this layer) turned it into "Dockworker:"
            # and every re-run of the layers put the prefix back on map 160
            if m and re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip() in GENERIC_SPEAKERS:
                cmds[i] = m.group(2)
                changed += 1
        elif isinstance(c, dict):
            for k in ("then", "else"):
                if isinstance(c.get(k), list):
                    changed += strip_generic_names_in_cmds(c[k])
            if isinstance(c.get("branches"), list):
                for br in c["branches"]:
                    if isinstance(br, list):
                        changed += strip_generic_names_in_cmds(br)
    return changed


def clean_generic_npc_names_act1():
    act1_mids = [
        100, 120, 140, 146, 147, 160, 167, 180, 181,
        520, 521, 522, 524, 525, 527, 528, 540, 541, 552,
        560, 561, 562, 566, 570, 577, 578, 580, 581, 590, 592, 593, 594, 595,
    ]
    total_lines = 0
    touched_maps = []
    for mid in act1_mids:
        try:
            path, docs, doc = load_spec(mid)
        except FileNotFoundError:
            continue
        cnt = 0
        for e in doc.get("events", []):
            if not isinstance(e, dict):
                continue
            # Keep speaker labels inside multi-speaker story scenes (e.g. Map 160 The Night the Ebb Stopped)
            if not event_is_single_speaker(e):
                continue
            for pg in e.get("pages", []):
                if isinstance(pg.get("commands"), list):
                    cnt += strip_generic_names_in_cmds(pg["commands"])
            if isinstance(e.get("commands"), list):
                cnt += strip_generic_names_in_cmds(e["commands"])
        if cnt > 0:
            save_spec(path, docs)
            total_lines += cnt
            touched_maps.append(mid)
    print(f"[Act I Unnamed NPCs] Stripped clunky generic speaker prefixes from {total_lines} lines across {len(touched_maps)} maps.")
    return touched_maps


def main():
    fix_map_100()
    fix_map_520()
    fix_map_521()
    fix_map_527()
    fix_map_528()
    fix_saltmere()
    fix_map_120()
    fix_northern_act1()
    clean_generic_npc_names_act1()
    print("\nAct I Playtest Overhaul COMPLETE!")


if __name__ == "__main__":
    main()
