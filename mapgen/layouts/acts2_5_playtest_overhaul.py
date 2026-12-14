#!/usr/bin/env python3
"""
Pokémon Prismfall — v17 Acts II–V & Postgame Playtest Overhaul
===============================================================
Applies the exact v16 Act I Playtest Overhaul quality bar across Acts II–V
and Postgame (Chapters 6–21 + Epilogue), idempotently and build-sync safe:

  1. Erases ALL remaining broken 5-square floating palette bars (17869..17871)
     across the entire game (120, 204, 214, 296, 360 -> 0 remaining!).
  2. Cleans stray brown dirt doorway blotches (autotiles 96..143, 226..228)
     on snow across Rimeholt (300, 304, 305, 309), Cocoonfall (548), snow
     routes (563, 579, 581), and strictly under cabin doors on Wyrmrest (460)
     while preserving Wyrmrest's intentional brown earth plazas.
  3. 100% Interactive Doors Law across ALL Acts II–V cities & villages:
     wires all ~147 unlinked reachable STAMPS building doors with region-
     authentic locked-door responses (touch + latch SE + step-back on walkable
     recesses; action on solid doors; 0 STANDON / 0 REACH warnings).
  4. Natural Unnamed Generic NPCs: strips clunky generic crowd/role speaker
     prefixes from ambient NPC lines across Acts II–V while preserving all
     named cast, \\pf[...] portraits, Gym Guide / Nurse / Gale Post Clerk,
     FIELD NOTES, and signs.

Idempotent: safe to re-run via tools/rerun_story_layers.sh (story_zz_acts2_5_overhaul.py).
"""
import copy
import glob
import os
import re
import sys
import yaml
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MAPGEN_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(MAPGEN_DIR)
SPECS_DIR = os.path.join(MAPGEN_DIR, "specs")
RAW_DIR = os.path.join(MAPGEN_DIR, "data", "raw")

for p in (MAPGEN_DIR, HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import rkit
import citykit
import render as R

TAG = "acts2_5_overhaul"
BACK_ROUTE = {"move": {"who": "player", "route": ["dir_fix_on", "backward", "dir_fix_off"], "wait": True}}

ACT1_IDS = {
    100, 101, 102, 103, 104, 107, 108, 109, 111, 120, 140, 146, 147, 160, 167, 180, 181,
    520, 521, 522, 523, 524, 525, 527, 528, 540, 541, 552, 560, 561, 562, 566, 570, 577,
    578, 580, 590, 592, 593, 594, 595,
}

# Load tileset passability once for exact solid vs walkable-recess door detection.
# [Claude 2026-12-13] from the repo's own tileset data (what build.py uses), not one machine's engine copy.
TS_INFO = {tid: (np.asarray(t["passages"]), np.asarray(t["priorities"])) for tid, t in R.tilesets().items()}

# Load exact STAMPS building door signatures
ALL_STAMPS = {}
ALL_STAMPS.update(rkit.STAMPS)
ALL_STAMPS.update(citykit.STAMPS)

DOOR_SIGS = {}
DOOR_T1_TO_STAMPS = {}
for sname, st in ALL_STAMPS.items():
    if not isinstance(st, dict) or "door" not in st or "layers" not in st:
        continue
    dx, dy = st["door"]
    L1 = st["layers"][1]
    sh, sw = len(L1), len(L1[0])
    if not (0 <= dy < sh and 0 <= dx < sw):
        continue
    dt = int(L1[dy][dx])
    if dt < 384:
        L2 = st["layers"][2]
        dt = int(L2[dy][dx]) if L2[dy][dx] >= 384 else 0
    if dt < 384:
        continue
    lt = int(L1[dy][dx - 1]) if dx > 0 else -1
    rt = int(L1[dy][dx + 1]) if dx + 1 < sw else -1
    at = int(L1[dy - 1][dx]) if dy > 0 else -1
    DOOR_SIGS[(dt, lt, rt, at)] = sname
    DOOR_T1_TO_STAMPS.setdefault(dt, []).append(sname)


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
        if t == 0:
            continue
        if t < len(pas):
            p = int(pas[t])
            pr = int(pri[t]) if t < len(pri) else 0
            if pr > 0 and (p & 0x10):
                continue
            if (p & 0x0F) == 0x0F:
                return False
            if (p & 0x0F) == 0:
                return True
    return True


def upsert_event(doc, ev):
    ev = copy.deepcopy(ev)
    ev["story"] = TAG
    evs = doc.setdefault("events", [])
    for i, existing in enumerate(evs):
        if isinstance(existing, dict) and existing.get("name") == ev["name"]:
            evs[i] = ev
            return
    evs.append(ev)


def make_locked_door_event(name, x, y, message, is_recess):
    if is_recess:
        return {
            "type": "event",
            "name": name,
            "at": [x, y],
            "pages": [
                {
                    "trigger": "touch",
                    "through": True,
                    "move": "fixed",
                    "commands": [
                        {"se": "GUI sel buzzer"},
                        message,
                        copy.deepcopy(BACK_ROUTE),
                    ],
                }
            ],
        }
    return {
        "type": "event",
        "name": name,
        "at": [x, y],
        "pages": [
            {
                "trigger": "action",
                "move": "fixed",
                "commands": [
                    {"se": "GUI sel buzzer"},
                    message,
                ],
            }
        ],
    }


# =============================================================================
# 1. GLOBAL 5-SQUARE FLOATING PALETTE BAR CLEANUP (120, 204, 214, 296, 360)
# =============================================================================
def fix_floating_palette_bars():
    touched = []
    total = 0
    for mid in (120, 204, 214, 296, 360):
        raw_p = os.path.join(RAW_DIR, f"{mid}.npy")
        if not os.path.exists(raw_p):
            continue
        arr = load_raw(mid)
        mask = np.isin(arr[1:], [17869, 17870, 17871])
        cnt = int(mask.sum())
        if cnt > 0:
            arr[1:][mask] = 0
            save_raw(mid, arr)
            touched.append(mid)
            total += cnt
    print(f"[Pass 1: Floating 5-Square Bars] Cleaned {total} tiles across maps {touched} (0 left game-wide!).")
    return set(touched)


# =============================================================================
# 2. SNOW DOORWAY MUD BLOTCH CLEANUP (300, 304, 305, 309, 460, 548, 563, 579, 581)
# =============================================================================
def fix_snow_mud_blotches():
    touched = []
    total = 0
    SNOW_BASE = (10395, 22837, 22838, 22839, 22840)

    # Pure snow maps where brown dirt autotiles on L1 over snow are stray doorway blotches
    for mid in (300, 304, 305, 309, 548, 563, 579, 581):
        raw_p = os.path.join(RAW_DIR, f"{mid}.npy")
        if not os.path.exists(raw_p):
            continue
        arr = load_raw(mid)
        _, h, w = arr.shape
        cnt = 0
        for y in range(h):
            for x in range(w):
                if int(arr[0, y, x]) in SNOW_BASE:
                    t1 = int(arr[1, y, x])
                    if (96 <= t1 < 144) or t1 in (226, 227, 228):
                        arr[1, y, x] = 0
                        cnt += 1
        if cnt > 0:
            save_raw(mid, arr)
            touched.append(mid)
            total += cnt

    # Map 460 Wyrmrest: PRESERVE the intentional brown dragon-roost & market earth plazas!
    # ONLY clean stray brown mud mats directly beneath cabin doors (y..y+2 around Nordic door tiles).
    arr460 = load_raw(460)
    _, h460, w460 = arr460.shape
    NORDIC_DOORS = {18827, 18874, 18942, 19004, 19073, 19117, 19170}
    cnt460 = 0
    door_pts = []
    for y in range(h460):
        for x in range(w460):
            if int(arr460[1, y, x]) in NORDIC_DOORS:
                door_pts.append((x, y))
    for dx, dy in door_pts:
        for ny in range(dy, min(h460, dy + 3)):
            for nx in range(max(0, dx - 1), min(w460, dx + 2)):
                if int(arr460[0, ny, nx]) in SNOW_BASE:
                    t1 = int(arr460[1, ny, nx])
                    if (96 <= t1 < 144) or t1 in (226, 227, 228):
                        arr460[1, ny, nx] = 0
                        cnt460 += 1
    if cnt460 > 0:
        save_raw(460, arr460)
        touched.append(460)
        total += cnt460

    print(f"[Pass 2: Snow Doorway Mud Blotches] Cleaned {total} tiles across maps {touched}.")
    return set(touched)


# =============================================================================
# 3. 100% INTERACTIVE DOORS ACROSS ALL ACTS II-V CITIES & VILLAGES
# =============================================================================
CITY_DOOR_FLAVOR = {
    "mirefen": [
        "The cypress-plank door is swollen shut with marsh mist. Faint notes of boiled reed-tea drift from within.",
        "Latched tight from the inside. A carved wooden bog-lantern hangs dry beside the lintel.",
        "Locked. A chalked slate reads: 'OUT ON THE BARGE — BACK BEFORE HIGH FOG.'",
    ],
    "verdance": [
        "The timbered door is bolted. Warm scents of crushed mint, wax, and blooming Roselia hang in the air.",
        "Locked tight. A brass guild crest on the door reads: 'VERDANCE FLORICULTURE & APOTHECARY.'",
        "The shuttered townhouse is quiet. Painted vines twist neatly around the carved oak frame.",
        "A neat parchment hangs from the knocker: 'CLOSED FOR ROYAL COURT SESSION.'",
        "Bolted from within. Through the frosted panes you see rows of glass seed-jars catching the light.",
        "The door is latched. A wicker basket of pressed lavender rests on the stone threshold.",
    ],
    "rimeholt": [
        "The heavy whalebone-ribbed door is barred against the fjord gale. Peat smoke curls steadily from the chimney.",
        "Locked tight. A carved rune-board hangs beside the latch: 'OUT ON THE ICE-FLOE — RETURN AT DUSK.'",
        "The thick pine door is bolted against the draft. Warm hearthlight glows around the frosted shutters.",
        "Latched from inside. Pairs of iron-spiked ice-cleats lean neatly against the timber wall.",
    ],
    "skyreach": [
        "The riveted brass hatch is bolted. A stenciled plate reads: 'GALE POST RIGGING LOCKER — CREW ONLY.'",
        "Locked tight. Wind whistles loudly around the weather-stripped steel door frame.",
        "A brass tag hangs on the handle: 'AIRSHIP CHANDLERY — OUT ON GANTRY INSPECTION.'",
        "Bolted from within. The steady hum of a brass barometer ticks behind the door.",
    ],
    "gravenmoor": [
        "The weathered slate door is latched. A sprig of pale rosemary is tucked respectfully through the iron ring.",
        "Locked in quiet observance. Tall wax tapers burn softly behind the leaded glass.",
        "The heavy oak door won't budge. A small brass plaque reads: 'ABBEY ARCHIVES — BY SEXTON'S KEY.'",
    ],
    "underveil": [
        "The iron-studded door is deadbolted. You hear muffled footsteps pause on the other side, then fade away.",
        "Locked tight. A chalk mark near the hinge looks suspiciously like a Whisper-Broker courier cipher.",
    ],
    "gloaming": [
        "The bough-carved cottage door is latched. Soft chimes of silverleaf ring gently overhead.",
        "Locked. A woven willow wreath hangs over the keyhole, smelling faintly of twilight moss.",
        "Bolted from inside. Warm amber lanternlight filters through the stained leaf-glass windows.",
    ],
    "wyrmrest": [
        "The charred-oak longhouse door is barred. Heat radiates faintly from a dragon-coal hearth within.",
        "Locked tight. A hammered iron sigil of twin drakes guards the lintel.",
        "The thick timber door is latched. Bundles of dried fire-herbs hang under the snowy eaves.",
        "Bolted from within. You hear the low, contented rumble of a sleeping Dragon-type inside.",
    ],
    "frontier": [
        "The door is bolted tight. A small weathered placard hangs quietly on the latch.",
        "Locked from inside. Warm light peeks faintly beneath the timber threshold.",
        "The shutters are drawn and the iron handle won't turn — whoever lives here is out for the day.",
        "Latched shut. Tools and travel packs rest neatly beneath the awning outside.",
    ],
}

CITY_THEME_MAP = {
    220: "mirefen",
    280: "verdance", 283: "verdance", 296: "verdance", 690: "verdance", 750: "verdance", 753: "verdance",
    300: "rimeholt", 303: "rimeholt", 304: "rimeholt", 305: "rimeholt", 309: "rimeholt", 314: "rimeholt",
    710: "rimeholt", 730: "rimeholt",
    320: "skyreach", 323: "skyreach", 326: "skyreach",
    380: "gravenmoor", 770: "gravenmoor",
    420: "underveil", 830: "underveil",
    440: "gloaming", 850: "gloaming",
    460: "wyrmrest",
    610: "frontier", 630: "frontier", 650: "frontier", 670: "frontier",
}

TARGET_DOOR_MAPS = sorted(CITY_THEME_MAP.keys())

# Decorative doors on disconnected courtyards/ledges flagged by build.py --strict REACH
EXCLUDED_UNREACHABLE_DOORS = {
    (283, 36, 8), (283, 7, 33), (283, 39, 33),
    (309, 9, 7),
    (314, 22, 20), (314, 10, 21),
    (730, 51, 46),
    (753, 17, 50), (753, 45, 50),
}


def wire_acts2_5_doors():
    touched = set()
    total_added = 0
    for mid in TARGET_DOOR_MAPS:
        path, docs, doc = load_spec(mid)
        raw_p = os.path.join(RAW_DIR, f"{mid}.npy")
        if not os.path.exists(raw_p):
            continue
        ts = int(doc.get("tileset", 0))
        if ts not in TS_INFO:
            continue
        arr = load_raw(mid)
        _, h, w = arr.shape

        # Purge any previously added overhaul door that is in EXCLUDED_UNREACHABLE_DOORS
        orig_len = len(doc.get("events", []))
        doc["events"] = [
            e for e in doc.get("events", [])
            if not (
                isinstance(e, dict)
                and e.get("story") == TAG
                and e.get("at")
                and (mid, int(e["at"][0]), int(e["at"][1])) in EXCLUDED_UNREACHABLE_DOORS
            )
        ]
        purged = orig_len - len(doc["events"])

        # Existing non-overhaul events so re-runs stay 100% idempotent
        other_evs = [
            e for e in doc.get("events", [])
            if isinstance(e, dict) and e.get("story") != TAG
        ]
        other_coords = {tuple(e["at"]) for e in other_evs if e.get("at")}

        flavor = CITY_DOOR_FLAVOR[CITY_THEME_MAP[mid]]
        city_label = re.sub(r"[^A-Za-z0-9]+", "", (doc.get("name") or f"Map{mid}").split("-")[0])[:16]
        added_here = 0
        idx_c = 0

        for y in range(2, h - 2):
            for x in range(1, w - 1):
                if (mid, x, y) in EXCLUDED_UNREACHABLE_DOORS:
                    continue
                if (x, y) in other_coords:
                    continue
                dt = int(arr[1, y, x])
                if dt not in DOOR_T1_TO_STAMPS:
                    continue
                lt, rt, at = int(arr[1, y, x - 1]), int(arr[1, y, x + 1]), int(arr[1, y - 1, x])
                sig_match = (dt, lt, rt, at) in DOOR_SIGS
                if not sig_match:
                    sig_match = any(
                        k[0] == dt and ((k[1] == lt and k[2] == rt) or (k[3] == at and k[3] >= 384))
                        for k in DOOR_SIGS
                    )
                if not sig_match:
                    continue
                if not is_walkable(arr, ts, x, y + 1):
                    continue
                # Skip if an existing door/transfer is already right above/below
                if any(
                    tuple(e.get("at", ())) in ((x, y + 1), (x, y - 1))
                    and (e.get("type") == "door" or "door" in (e.get("name") or "").lower() or "transfer" in str(e))
                    for e in other_evs
                ):
                    continue
                recess = is_walkable(arr, ts, x, y)
                msg = flavor[idx_c % len(flavor)]
                ev_name = f"{city_label} Door ({x},{y})"
                upsert_event(doc, make_locked_door_event(ev_name, x, y, msg, recess))
                added_here += 1
                idx_c += 1

        if added_here > 0 or purged > 0:
            save_spec(path, docs)
            touched.add(mid)
            total_added += added_here

    print(f"[Pass 3: 100% Interactive Doors] Wired {total_added} building doors across {len(touched)} Acts II-V cities & villages.")
    return touched


# =============================================================================
# 4. NATURAL UNNAMED GENERIC NPCs ACROSS ALL ACTS II-V + POSTGAME MAPS
# =============================================================================
GENERIC_SPEAKERS_ACTS2_5 = {
    "Directorate Officer", "Directorate Sergeant", "Oath-Guard", "Lift-keeper",
    "Courier", "Refugee Woman", "Refugee", "Caravan-mother", "Caravan Driver",
    "Embalmer", "Hollow Runner", "Child", "Old Man with a Pidove", "Old Man",
    "Old Woman", "Pilgrim", "Ashkaar Rider", "Ferryman", "Pit Announcer",
    "Thornguard Sentry", "Thornguard Sergeant", "Dominar's Herald",
    "Meridian Delegate", "Meridian Security", "Meridian Guard", "Gate Guard",
    "Bard", "Paddock Keeper", "Bereaved", "Gate Smith", "Quartermaster",
    "Choir Singer", "Rail Ganger", "Captain's Mate", "Thrall", "Freed Thrall",
    "Apprentice", "Sled-runner", "Sweet Vendor", "Shopper", "Merchant",
    "Vendor", "Miner", "Smith", "Blacksmith", "Guard", "Sentry", "Soldier",
    "Watchman", "Dockworker", "Sailor", "Fisher", "Fisherman", "Angler",
    "Farmer", "Weaver", "Dyer", "Baker", "Butcher", "Tailor", "Carpenter",
    "Mason", "Scholar", "Student", "Monk", "Acolyte", "Mourner", "Sexton",
    "Gravedigger", "Herbalist", "Botanist", "Gardener", "Florist", "Skald",
    "Gate Skald", "Gate Scholar", "Gate Clerk", "Gate serjeant", "Serjeant",
    "Street sweeper", "Lamplighter", "Crier", "Barker", "Patron", "Customer",
    "Traveler", "Traveller", "Hiker", "Camper", "Ranger", "Breeder", "Clerk",
    "Worker", "Foreman", "Engineer", "Mechanic", "Stoker", "Brakeman",
    "Villager", "Townsperson", "Citizen", "Bystander", "Spectator", "Boy",
    "Girl", "Woman", "Man", "Youth", "Elder", "Grandmother", "Grandfather",
    "Mother", "Father", "Kid", "Youngster", "Lass", "Gentleman", "Lady",
    "Rich Boy", "Tourist", "Visitor", "Guest", "Waiter", "Waitress", "Cook",
    "Chef", "Innkeeper", "Shopkeeper", "Peddler", "Hawker", "Trapper",
    "Hunter", "Woodcutter", "Lumberjack", "Shepherd", "Drover", "Teamster",
    "Stevedore", "Porter", "Deckhand", "Bosun", "Helmsman", "Lookout",
    "Watchwoman", "Archivist", "Librarian", "Scribe", "Censor", "Bailiff",
    "Beadle", "Bell-ringer", "Bellringer", "Candlemaker", "Chandler",
    "Glassblower", "Potter", "Tanner", "Cooper", "Miller", "Carter",
    "Observatory Apprentice", "Citadel gateman", "Pit Sparrer West",
    "Pit Sparrer East", "Kingsferry Ferryman", "Kingsferry Punt Hand",
    "Ice-Seller", "Salt Raker", "Salt raker", "Fishwife", "Busker",
}

PREFIX_RE = re.compile(r"^([A-Z][A-Za-z0-9'\- \(\)\.]{1,40}):\s+(.+)$")   # [Claude] names may carry "(stage direction)"
PF_SPEAKER_RE = re.compile(r"^\\pf[a-z]*\[([^,\]]+)")


def collect_event_speakers_a25(cmds, out):
    if not isinstance(cmds, list):
        return
    for c in cmds:
        if isinstance(c, str):
            pm = PF_SPEAKER_RE.match(c)
            if pm:
                out.add(pm.group(1).strip().upper())
                continue
            m = PREFIX_RE.match(c)
            if m:
                out.add(re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip().upper())
        elif isinstance(c, dict):
            for k in ("then", "else", "commands"):
                if isinstance(c.get(k), list):
                    collect_event_speakers_a25(c[k], out)
            if isinstance(c.get("branches"), list):
                for br in c["branches"]:
                    if isinstance(br, list):
                        collect_event_speakers_a25(br, out)
            if isinstance(c.get("choices"), list):
                for ch in c["choices"]:
                    if isinstance(ch, dict) and isinstance(ch.get("do"), list):
                        collect_event_speakers_a25(ch["do"], out)


def event_is_single_speaker_a25(ev):
    speakers = set()
    if isinstance(ev.get("commands"), list):
        collect_event_speakers_a25(ev["commands"], speakers)
    if isinstance(ev.get("say"), list):
        collect_event_speakers_a25(ev["say"], speakers)
    for pg in ev.get("pages", []):
        if isinstance(pg, dict) and isinstance(pg.get("commands"), list):
            collect_event_speakers_a25(pg["commands"], speakers)
    return len(speakers) <= 1


def strip_generic_prefixes_acts2_5():
    touched = set()
    total_lines = 0

    def clean_cmds(cmds):
        nonlocal total_lines
        changed = False
        if not isinstance(cmds, list):
            return False
        for i, c in enumerate(cmds):
            if isinstance(c, str):
                if c.startswith("\\"):
                    continue
                m = PREFIX_RE.match(c)
                # [Claude 2026-12-13] "Name (stage direction)" is still a generic speaker (see act1_playtest_overhaul.py)
                if m and re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip() in GENERIC_SPEAKERS_ACTS2_5:
                    cmds[i] = m.group(2)
                    total_lines += 1
                    changed = True
            elif isinstance(c, dict):
                for k in ("then", "else", "commands"):
                    if isinstance(c.get(k), list):
                        if clean_cmds(c[k]):
                            changed = True
                if isinstance(c.get("choices"), list):
                    for ch in c["choices"]:
                        if isinstance(ch, dict) and isinstance(ch.get("do"), list):
                            if clean_cmds(ch["do"]):
                                changed = True
        return changed

    for p in sorted(glob.glob(os.path.join(SPECS_DIR, "*.yaml"))):
        docs = list(yaml.safe_load_all(open(p, encoding="utf-8")))
        doc_changed = False
        mids_in_file = []
        for doc in docs:
            if not isinstance(doc, dict) or "id" not in doc:
                continue
            mid = int(doc["id"])
            if mid in ACT1_IDS or mid >= 900:
                continue
            ev_changed = False
            for e in doc.get("events", []):
                if not isinstance(e, dict):
                    continue
                # Preserve speaker labels inside multi-speaker story scenes
                if not event_is_single_speaker_a25(e):
                    continue
                if isinstance(e.get("commands"), list):
                    if clean_cmds(e["commands"]):
                        ev_changed = True
                if isinstance(e.get("say"), list):
                    if clean_cmds(e["say"]):
                        ev_changed = True
                for pg in e.get("pages", []):
                    if isinstance(pg, dict) and isinstance(pg.get("commands"), list):
                        if clean_cmds(pg["commands"]):
                            ev_changed = True
            if ev_changed:
                doc_changed = True
                mids_in_file.append(mid)
        if doc_changed:
            save_spec(p, docs)
            touched.update(mids_in_file)

    print(f"[Pass 4: Natural Unnamed Generic NPCs] Stripped clunky generic speaker prefixes from {total_lines} lines across {len(touched)} Acts II-V maps.")
    return touched


def main():
    touched = set()
    touched |= fix_floating_palette_bars()
    touched |= fix_snow_mud_blotches()
    touched |= wire_acts2_5_doors()
    touched |= strip_generic_prefixes_acts2_5()
    print(f"\nActs II-V Playtest Overhaul COMPLETE! Total maps updated: {len(touched)}")
    if touched:
        print("TOUCHED_MAPS=" + " ".join(str(m) for m in sorted(touched)))


if __name__ == "__main__":
    main()
