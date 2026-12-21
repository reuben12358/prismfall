#!/usr/bin/env python3
"""Wave 0C — Global depthkit.py Cast Shadow, Wall-Base AO & Layer-1 Cleanliness Pass.

1. Cleans redundant opaque ground tiles stacked on Layer 1 (`lm_pave*`, `lm_plaza*`, `lm_road*`, `lm_low*`)
   across Lumen maps (e.g. Map 180's 3,159 duplicated L1 ground cells!) by folding L1 -> L0 so Layer 1
   opens cleanly for directional cast shadows and wall-base AO without changing a single visible ground pixel.
2. Applies `depthkit.apply_cast_shadows(..., auto_detect=True)` across every zero-AO outdoor map on
   tilesets `50, 51, 52, 53, 55, 56, 60` (skipping indoor/subterranean/gym rooms if detected by name),
   preserving 100% of event/warp/door coordinates (`avoid_pts`) and hard-asserting `passability_after == passability_before`
   and `new_passguard_hits == 0` on EVERY SINGLE MAP!
"""
import glob
import json
import os
import sys

import numpy as np
import yaml

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(REPO, "mapgen")
sys.path.insert(0, MAPGEN)
sys.path.insert(0, os.path.join(MAPGEN, "layouts"))

import depthkit as DK

OUTDOOR_TIDS = {50, 51, 52, 53, 55, 56, 60}
# Skip indoor/interiors that happen to sit on ts=60/55/52 (gyms, studios, halls, interiors)
INDOOR_KEYWORDS = (
    "_pc", "_mart", "_gym", "_house", "_inn", "_lab", "_shop", "_guild",
    "_hall", "_studio", "_office", "_clinic", "_bar", "_museum", "_vault",
    "_interior", "_lobby", "_floor", "_b1f", "_2f", "_3f", "_room", "_chamber",
    "_playhouse", "_loomhouse", "_theatre", "_circuit", "_arcade", "_council",
    "_apartment", "_tenement", "_station_int", "_cabin", "_crypt", "_tomb",
)


def load_lm_ground_ids():
    st = json.load(open(os.path.join(MAPGEN, "data", "stamps_rjc.json")))
    ids = set()
    for k, v in st.items():
        if k.startswith(("lm_pave", "lm_plaza", "lm_road", "lm_low")):
            for t in np.array(v["layers"]).reshape(-1):
                if int(t) >= 384:
                    ids.add(int(t))
    return ids


def iter_spec_docs():
    seen = set()
    for sp in sorted(glob.glob(os.path.join(MAPGEN, "specs", "*.yaml"))):
        base = os.path.basename(sp)
        with open(sp, "r", encoding="utf-8") as f:
            for d in yaml.load_all(f, Loader=yaml.CSafeLoader):
                if not isinstance(d, dict) or "id" not in d:
                    continue
                mid = int(d["id"])
                if mid in seen:
                    continue
                seen.add(mid)
                tid = int(d.get("tileset", 0) or 0)
                name = str(d.get("name", base[:-5]))
                avoid = []
                for e in d.get("events", []) or []:
                    at = e.get("at")
                    if isinstance(at, (list, tuple)) and len(at) == 2:
                        avoid.append((int(at[0]), int(at[1])))
                        if e.get("type") in ("door", "warp"):
                            avoid.append((int(at[0]), int(at[1]) + 1))
                yield mid, tid, name, base, avoid


def main():
    lm_ground = load_lm_ground_ids()
    lm_ground_arr = list(lm_ground)
    updated_ids = []
    total_shadows = 0
    total_l1_cleaned = 0

    for mid, tid, name, base, avoid_pts in iter_spec_docs():
        if tid not in OUTDOOR_TIDS:
            continue
        low_tag = (base + " " + name).lower().replace(" ", "_")
        if any(kw in low_tag for kw in INDOOR_KEYWORDS):
            continue
        npy = os.path.join(MAPGEN, "data", "raw", f"{mid:03d}.npy")
        if not os.path.exists(npy):
            continue

        L = np.load(npy).astype(np.int32)
        existing_sh = int(np.isin(L, list(DK.ALL_SHADOW_SET | DK.EXISTING_AO_TILES)).sum())
        if existing_sh > 0:
            continue

        # Step 1: Fold opaque Lumen ground tiles from L1 -> L0 (frees L1 for cast shadows without changing visible ground!)
        l1_cleaned = 0
        if tid == 60:
            dup = np.isin(L[1], lm_ground_arr)
            if dup.any():
                # Only move to L0 where L0 is non-zero or empty, keeping passability identical
                L_test = L.copy()
                L_test[0, dup] = L_test[1, dup]
                L_test[1, dup] = 0
                if np.array_equal(DK.passability_map(L, tid), DK.passability_map(L_test, tid)):
                    L = L_test
                    l1_cleaned = int(dup.sum())
                    total_l1_cleaned += l1_cleaned

        # Step 2: Apply auto-detected directional cast shadows, cliff-base AO & bridge shadows!
        # Snow maps (ts=52) use softer AO and skip heavy full-tile wall AO on bright snow where appropriate
        is_snow = (tid == 52)
        try:
            Lr, stats = DK.apply_cast_shadows(
                L,
                tid,
                avoid_pts=avoid_pts,
                auto_detect=True,
                ao_tile=DK.SHAD_AO_SOFT,
                wall_ao_tile=DK.SHAD_AO_SOFT if is_snow else DK.SHAD_AO_DEEP,
                east_shadows=True,
                building_south_ao=True,
                cliff_ao=True,
                water_cliff_shadows=True,
                bridge_shadows=True,
                prop_shadows=False,
            )
        except AssertionError as e:
            print(f"  [SKIP] {mid:03d} ({base}): assertion guard tripped -> {e}")
            continue

        if stats["total"] > 0 or l1_cleaned > 0:
            np.save(npy, Lr.astype(np.int32))
            updated_ids.append(mid)
            total_shadows += stats["total"]
            print(
                f"  [OK] {mid:03d} ts={tid} ({base[:-5]}): shadows={stats['total']} "
                f"(east={stats['east_building']}, bldg_ao={stats['building_ao']}, "
                f"cliff_ao={stats['cliff_ao']}, bridge={stats['bridge']}, l1_clean={l1_cleaned})"
            )

    print(
        f"\n=== WAVE 0C SUMMARY: Updated {len(updated_ids)} outdoor maps | "
        f"total_shadows={total_shadows} | total_L1_cleaned={total_l1_cleaned} ==="
    )
    print("MAP_IDS:", " ".join(str(x) for x in updated_ids))


if __name__ == "__main__":
    main()
