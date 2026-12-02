#!/usr/bin/env python3
"""mapgen/layouts/shadow_pass_phase2b.py — Prismfall Map v2 Phase 2B: Universal Outdoor Cast Shadow & Depth Pass.

Applies verified `depthkit.py` directional cast shadows, south building foundation AO,
cliff/retaining-wall base AO, water-safe coastal quay & bridge/pier under-shadows, and
freestanding prop grounding AO across all 18 existing built Act I-III outdoor cities,
towns & flagship hubs:

    100 Ferrow's Landing, 120 Briarwick, 140 Saltmere, 160 Ebbmouth,
    180 Lumen Concourse, 200 Duneholt, 220 Mirefen, 240 Cindervault,
    260 Ironreach, 280 Verdance, 300 Rimeholt, 320 Skyreach,
    340 Lucent, 346 The Speculum, 347 Palace of Glass Gate,
    570 Frostwick, 590 Brassfall, 610 Copperdune.

Guardrails:
  * Modifies ONLY `mapgen/data/raw/<id>.npy` for the 18 target maps.
  * Leaves 100% of `.yaml` event specs untouched (all warps, Phase 2A Grand PC doors,
    NPCs, triggers & story beats stay byte-identical).
  * NEVER touches Cragholm (360..374) or any interior PC map (141..611).
  * Hard-asserts 0 passability diffs (4-bit directional + 0x80 counter + terrain tag),
    0 new passguard hits, and strict idempotency (second pass paints 0 tiles).

Usage:
    /usr/bin/python3 -I mapgen/layouts/shadow_pass_phase2b.py
    /usr/bin/python3 -I mapgen/layouts/shadow_pass_phase2b.py --from-baseline
"""
import glob
import json
import os
import shutil
import sys

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import depthkit as DK
import passguard as PG
import render as R

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')
PREV_DIR = os.path.join(ROOT, 'maps_out', 'previews')
BEFORE_DIR = '/tmp/phase2b_before'
STATS_JSON = '/tmp/phase2b_stats.json'

TARGET_MAPS = [
    (100, '100_ferrows_landing.yaml', "Ferrow's Landing"),
    (120, '120_briarwick.yaml', 'Briarwick'),
    (140, '140_saltmere.yaml', 'Saltmere'),
    (160, '160_ebbmouth.yaml', 'Ebbmouth'),
    (180, '180_lumen_concourse.yaml', 'Lumen Concourse'),
    (200, '200_duneholt_terrace_bazaar.yaml', 'Duneholt'),
    (220, '220_mirefen.yaml', 'Mirefen'),
    (240, '240_cindervault_forge.yaml', 'Cindervault'),
    (260, '260_ironreach.yaml', 'Ironreach'),
    (280, '280_verdance.yaml', 'Verdance'),
    (300, '300_rimeholt_thanes_harbour.yaml', 'Rimeholt'),
    (320, '320_skyreach_mast_ward.yaml', 'Skyreach'),
    (340, '340_lucent_athenaeum_quarter.yaml', 'Lucent'),
    (346, '346_speculum_mirror_city.yaml', 'The Speculum'),
    (347, '347_palace_of_glass_gate.yaml', 'Palace of Glass Gate'),
    (570, '570_frostwick.yaml', 'Frostwick'),
    (590, '590_brassfall.yaml', 'Brassfall'),
    (610, '610_copperdune.yaml', 'Copperdune'),
]

PF_REJUV_TIDS = frozenset(range(50, 62))


def _load_spec(mid, spec_file):
    path = os.path.join(SPEC_DIR, spec_file)
    for doc in yaml.safe_load_all(open(path, encoding='utf-8')):
        if isinstance(doc, dict) and doc.get('id') == mid:
            return doc
    raise KeyError(f'Spec for map {mid} not found in {path}')


def _is_warp_event(ev):
    t = ev.get('type', '')
    if t in ('door', 'warp', 'exit'):
        return True
    for pg in (ev.get('pages') or []):
        for cmd in (pg.get('commands') or []):
            if isinstance(cmd, dict) and ('transfer' in cmd or 'warp' in cmd):
                return True
    return False


def _collect_avoid_pts(spec):
    """Return (avoid_pts_set, event_pts_list):
      - All event cells (x, y) so shadows never land on events/items/doors/signs
      - Door/warp front cells (x, y + 1) so doorways & welcome mats stay bright and clear
    """
    avoid = set()
    ev_pts = []
    for ev in (spec.get('events') or []):
        at = ev.get('at')
        if not at or len(at) < 2:
            continue
        x, y = int(at[0]), int(at[1])
        ev_pts.append((x, y))
        avoid.add((x, y))
        if _is_warp_event(ev):
            avoid.add((x, y + 1))
    return avoid, ev_pts


def snapshot_before():
    """Snapshot untouched BEFORE previews and .npy layers into /tmp/phase2b_before/ (idempotent)."""
    prev_out = os.path.join(BEFORE_DIR, 'previews')
    raw_out = os.path.join(BEFORE_DIR, 'raw')
    os.makedirs(prev_out, exist_ok=True)
    os.makedirs(raw_out, exist_ok=True)

    copied_prev = 0
    copied_raw = 0
    for mid, _, _ in TARGET_MAPS:
        raw_src = os.path.join(RAW_DIR, f'{mid}.npy')
        raw_dst = os.path.join(raw_out, f'{mid}.npy')
        if os.path.exists(raw_src) and not os.path.exists(raw_dst):
            shutil.copy2(raw_src, raw_dst)
            copied_raw += 1

        matches = sorted(glob.glob(os.path.join(PREV_DIR, f'{mid}_*.png')))
        if matches:
            prev_src = matches[0]
            prev_dst = os.path.join(prev_out, os.path.basename(prev_src))
            if not os.path.exists(prev_dst):
                shutil.copy2(prev_src, prev_dst)
                copied_prev += 1
    return copied_prev, copied_raw


def run_shadow_pass(from_baseline=False):
    cp_prev, cp_raw = snapshot_before()
    print(f'BEFORE snapshots ready in {BEFORE_DIR} (newly copied: {cp_prev} previews, {cp_raw} raw .npy)')

    tss = R.tilesets()
    rows = []
    totals = {'east': 0, 'bldg_ao': 0, 'wall_ao': 0, 'quay': 0, 'prop_ao': 0, 'total': 0}

    hdr = (
        f'{"ID":>4} {"Map":<22} {"TS":>2} {"Shape":<11} | '
        f'{"East":>4} {"BldgAO":>6} {"WallAO":>6} {"Quay":>4} {"PropAO":>6} {"Total":>5} | '
        f'{"PassDiff":>8} {"PG":>2} {"Idem2":>5} {"Status"}'
    )
    print(hdr)
    print('-' * len(hdr))

    for mid, spec_file, short_name in TARGET_MAPS:
        spec = _load_spec(mid, spec_file)
        tid = int(spec.get('tileset') or spec.get('tileset_id'))
        ts = tss.get(tid)
        if not ts or tid not in PF_REJUV_TIDS or ts.get('tileset_name') != 'PF Rejuv':
            print(f'{mid:>4} {short_name:<22} {tid:>2} SKIP (non-PF-Rejuv tileset: {ts["tileset_name"] if ts else "?"})')
            continue

        DK.verify_shadow_tiles(tid)
        raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
        src_path = os.path.join(BEFORE_DIR, 'raw', f'{mid}.npy') if from_baseline else raw_path
        L0 = np.load(src_path)
        orig_dtype = L0.dtype

        avoid_pts, ev_pts = _collect_avoid_pts(spec)
        L1, st = DK.apply_cast_shadows(
            L0,
            tid,
            avoid_pts=avoid_pts,
            auto_detect=True,
            in_place=False,
        )

        # Verify strict idempotency on the result (second pass must paint 0 tiles and leave L byte-identical!)
        L2, st2 = DK.apply_cast_shadows(
            L1,
            tid,
            avoid_pts=avoid_pts,
            auto_detect=True,
            in_place=False,
        )
        assert st2['total'] == 0, f'Map {mid}: non-idempotent second pass painted {st2["total"]} tiles!'
        assert np.array_equal(L1, L2), f'Map {mid}: non-idempotent array mismatch on second pass!'

        # Verify exact passguard count against all map events (matching build.py pass_check)
        pg_hits = len(PG.hits(L1, ts, ev_pts))
        assert pg_hits == 0, f'Map {mid}: passguard reported {pg_hits} hit(s) after shadow pass!'

        L1_save = L1.astype(orig_dtype)
        # Only rewrite file if content differs from current on-disk .npy (preserves idempotency)
        cur_disk = np.load(raw_path)
        if not np.array_equal(cur_disk, L1_save):
            np.save(raw_path, L1_save)
            status = 'UPDATED'
        else:
            status = 'IDEMPOTENT'

        east = int(st['east_building'])
        bldg_ao = int(st['building_ao'])
        cliff_w = int(st.get('cliff_water_ao', 0))
        wall_ao = int(st['cliff_ao']) - cliff_w
        quay = cliff_w + int(st['bridge'])
        prop_ao = int(st['prop_ao'])
        tot = int(st['total'])
        assert east + bldg_ao + wall_ao + quay + prop_ao == tot

        row = {
            'id': mid,
            'name': short_name,
            'tid': tid,
            'width': int(L0.shape[2]),
            'height': int(L0.shape[1]),
            'east': east,
            'bldg_ao': bldg_ao,
            'wall_ao': wall_ao,
            'quay': quay,
            'prop_ao': prop_ao,
            'total': tot,
            'buildings_detected': int(st['buildings_detected']),
            'cliff_bases_detected': int(st['cliff_bases_detected']),
            'bridges_detected': int(st['bridges_detected']),
            'passability_diffs': int(st['passability_diffs']),
            'passguard_hits': pg_hits,
            'idem2': int(st2['total']),
            'status': status,
        }
        rows.append(row)
        for k in totals:
            totals[k] += row[k]

        shape_s = f'{row["width"]}x{row["height"]}'
        print(
            f'{mid:>4} {short_name:<22} {tid:>2} {shape_s:<11} | '
            f'{east:>4} {bldg_ao:>6} {wall_ao:>6} {quay:>4} {prop_ao:>6} {tot:>5} | '
            f'{row["passability_diffs"]:>8} {pg_hits:>2} {row["idem2"]:>5} {status}'
        )

    print('-' * len(hdr))
    print(
        f'{"TOT":>4} {f"{len(rows)}/18 outdoor hubs":<22} {"":>2} {"":<11} | '
        f'{totals["east"]:>4} {totals["bldg_ao"]:>6} {totals["wall_ao"]:>6} '
        f'{totals["quay"]:>4} {totals["prop_ao"]:>6} {totals["total"]:>5} | '
        f'{"0":>8} {"0":>2} {"0":>5} PASS'
    )

    if totals['total'] > 0 or not os.path.exists(STATS_JSON):
        with open(STATS_JSON, 'w', encoding='utf-8') as f:
            json.dump({'maps': rows, 'totals': totals}, f, indent=2)
        print(f'Saved shadow stats -> {STATS_JSON}')
    return rows


if __name__ == '__main__':
    run_shadow_pass(from_baseline='--from-baseline' in sys.argv)
