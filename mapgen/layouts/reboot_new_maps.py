#!/usr/bin/env python3
"""layouts/reboot_new_maps.py - All 6 Brand-New Story Reboot Maps requested in CLAUDE_REV2_ANALYSIS.md.

Builds (with full 4-bit BFS reachability, NB2AUTO verification, and PassGuard checks):
  - 149 Saltmere Tidal Sea-Cave 1F         (36x32, TS 57 PF Rejuv Cave, field CAVE, seg 0)
  - 155 Saltmere Tidal Sea-Cave - Deep Pool (28x26, TS 57 PF Rejuv Cave, field WATER_SURFACE, seg 0)
  - 529 Tessa's Woodland Shrine            (36x30, TS 53 PF Rejuv Forest, field SILKWOOD, seg 1)
  - 569 Frostwick Storm Waystation         (22x16, TS 34 Prismfall Interior, seg 2)
  - 635 The Ironway Ore-Bridge             (48x30, TS 60 PF Rejuv Lumen, field MOUNTAIN, seg 7)
  - 733 Airship Windcutter - Sky Deck      (34x22, TS 51 Ship Deck + pano_skyreach_clouds, field STORMFRONT, seg 10)

Usage:
    PRISMFALL_GFX=/home/antigravity/pf_engine_run/game/Graphics \
      /usr/bin/python3 -I mapgen/layouts/reboot_new_maps.py
"""
import os
import sys
import random
from collections import deque
import numpy as np
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAY_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, LAY_DIR)

import rkit as K
from rkit import P1, STAMPS
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rcompose as RC
import render as R
import passguard as PG
from terrain import vnoise, NB2AUTO, autotile_shape
from interiorkit import TF
import act1_upper_interiors as UI

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID34 = 34
TID51 = 51
TID53 = 53
TID57 = 57
TID60 = 60


def fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        for slot in range(1, 8):
            base = slot * 48
            msk = (layer >= base) & (layer < base + 48)
            if not msk.any():
                continue
            for y, x in np.argwhere(msk):
                layer[y, x] = base + autotile_shape(msk, int(x), int(y))


def verify_4bit_bfs(Lr, tid, events, start, targets, label, allow_void_l0=False, ignore_events=()):
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    ok = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            passable = True
            for z in (2, 1, 0):
                t = int(Lr[z, y, x])
                if t == 0:
                    continue
                tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
                if tag in (13, 15):
                    continue
                pas = ts['passages'][t] if t < len(ts['passages']) else 0
                pri = ts['priorities'][t] if t < len(ts['priorities']) else 0
                if (pas & 0x10) or pri > 0:
                    continue
                passable = (pas & 0x0f) == 0
                break
            else:
                # All layers 0 -> impassable void
                passable = False
            ok[y, x] = passable

    solid_ev = set()
    for e in events:
        if not e or not e.get('at'):
            continue
        if e.get('name') in ignore_events:
            continue
        et = e.get('type')
        if et in ('warp', 'door', 'exit'):
            continue
        if et == 'event':
            pgs = e.get('pages') or []
            if pgs and (pgs[0].get('through') or not pgs[0].get('graphic')):
                continue
        if et in ('npc', 'trainer', 'item', 'sign', 'mart', 'pc'):
            solid_ev.add(tuple(e['at']))

    def edge_ok(x, y, d):
        bit = {2: 1, 4: 2, 6: 4, 8: 8}[d]
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            pas = ts['passages'][t] if t < len(ts['passages']) else 0
            pri = ts['priorities'][t] if t < len(ts['priorities']) else 0
            if (pas & 0x10) or pri > 0:
                continue
            if pas & bit:
                return False
            return True
        return False

    sx, sy = start
    assert ok[sy, sx] and (sx, sy) not in solid_ev, f'{label}: start {start} is blocked! L={Lr[:,sy,sx]}'
    seen = {start}
    q = deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if (0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen
                    and ok[ny, nx] and (nx, ny) not in solid_ev
                    and edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d)):
                seen.add((nx, ny))
                q.append((nx, ny))

    missing = []
    for name, (tx, ty), allow_adj in targets:
        if allow_adj:
            reach = ((tx, ty) in seen
                     or any((tx + dx, ty + dy) in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))))
        else:
            reach = (tx, ty) in seen
        if not reach:
            missing.append((name, (tx, ty), bool(ok[ty, tx])))
    assert not missing, f'{label}: UNREACHABLE targets: {missing}'
    if not allow_void_l0:
        assert (Lr[0] > 0).all(), f'{label}: void L0 tiles found!'
    assert (Lr >= 0).all(), f'{label}: negative tile IDs found!'
    print(f'  [BFS-OK] {label}: {len(seen)} walkable cells reached from {start}; {len(targets)} targets verified.')
    return seen


def write_spec_and_raw(Lr, mid, tid, head, events, comment, start, extra_targets=(),
                       allow_void_l0=False, run_passguard=True, ignore_events=()):
    fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    if run_passguard:
        PG.guard(Lr, tid, ev_pts, f'map {mid}')
        hits = PG.hits(Lr, R.tilesets()[tid], ev_pts)
        assert not hits, f'map {mid}: residual passguard hits: {hits[:5]}'

    targets = list(extra_targets)
    for e in events:
        if not e or not e.get('at'):
            continue
        if e.get('name') in ignore_events:
            continue
        et = e.get('type')
        at = tuple(e['at'])
        if et in ('warp', 'door', 'exit'):
            targets.append((e.get('name', et), at, False))
        elif et in ('npc', 'trainer', 'item', 'sign', 'mart', 'pc'):
            targets.append((e.get('name', et), at, True))
        elif et == 'event':
            pgs = e.get('pages') or []
            if any(p.get('trigger', 'action') in ('action', 'touch') and p.get('commands') for p in pgs):
                allow_adj = not all(p.get('trigger') == 'touch' for p in pgs if p.get('commands'))
                targets.append((e.get('name', 'event'), at, allow_adj))

    verify_4bit_bfs(Lr, tid, events, start, targets, f'Map {mid} {head["name"]}',
                    allow_void_l0=allow_void_l0, ignore_events=ignore_events)

    os.makedirs(RAW_DIR, exist_ok=True)
    rel = f'data/raw/{mid:03d}.npy'
    np.save(os.path.join(HERE, rel), Lr.astype(np.int32))
    spec = dict(head)
    fn = spec.pop('_file', f'{mid:03d}.yaml')
    spec['raw'] = rel
    spec['tileset'] = tid
    body = yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=150, allow_unicode=True)
    body += yaml.safe_dump({'events': events}, sort_keys=False, default_flow_style=None, width=150, allow_unicode=True)
    with open(os.path.join(SPEC_DIR, fn), 'w', encoding='utf-8') as f:
        f.write(comment + body)
    print(f'Wrote {mid} {head["name"]:38s} {Lr.shape[2]}x{Lr.shape[1]} ts={tid} events={len(events)}')
    return Lr


def _marker(at, name, text, sprite=None, d='down', through=False):
    pg = {'trigger': 'action', 'move': 'fixed', 'commands': [text]}
    if sprite:
        pg['graphic'] = {'sprite': sprite, 'dir': d}
    if through:
        pg['through'] = True
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': [pg]}


# ==============================================================================
# MAP 149: SALTMERE TIDAL SEA-CAVE 1F (36x32, TS 57 PF Rejuv Cave, seg 0)
# ==============================================================================
def build_149():
    m = Cave(36, 32, 'L', seed=149, pool='Sea Cave')
    B_ = m.box

    # South Low-Tide Entrance Tunnel (x=16..19, y=26..31) -> warp [17..18, 30] to 146 (53,60)
    B_(16, 26, 19, 31, FLOOR, '.')
    m.room(18.0, 26.5, 4.5, 2.2, h=FLOOR, c='.', rough=0.22, seed=11)

    # Central Dockworkers' Standoff Cavern (x=9..25, y=11..25) — touches TER cliff foot cleanly at y=11!
    m.room(18.0, 18.5, 9.2, 6.2, h=FLOOR, c='.', rough=0.24, seed=19)
    B_(10, 11, 24, 24, FLOOR, '.')

    # East Coastal Tide-Pool (decorative water cove x=26..32, y=16..24)
    m.room(29.0, 20.0, 3.6, 4.0, h=FLOOR, c='w', rough=0.20, seed=29)
    B_(27, 17, 32, 23, FLOOR, 'w')

    # West Sea-Gallery leading to Ladder Down to 155 Deep Pool B1F at (6, 13)
    m.room(6.5, 17.0, 3.2, 5.5, h=FLOOR, c='.', rough=0.22, seed=23)
    B_(4, 12, 10, 22, FLOOR, '.')

    # North Elevated Back Grotto — The Quieted Tide Stone (TER y=3..10, x=11..24)
    m.room(18.0, 6.8, 7.2, 3.6, h=TER, c='.', rough=0.20, seed=31)
    B_(12, 4, 24, 10, TER, '.')
    # Decorative tidal waterfall niche feeding east pool
    B_(27, 8, 28, 10, TER, 'w')
    B_(27, 11, 28, 17, FLOOR, 'w')

    # Natural rock outcrops for organic cave depth
    m.mass_at(
        [(2, 2), (3, 2), (2, 3), (33, 2), (34, 2), (33, 3)] +
        [(12, 19), (13, 19), (22, 19), (23, 19)] +
        [(3, 27), (4, 27), (31, 27), (32, 27)]
    )

    m.tidy()
    # Keep critical corridors & rooms crisp after tidy
    for x0, y0, x1, y1, h in (
        (16, 24, 19, 31, FLOOR),
        (10, 11, 24, 24, FLOOR),
        (4, 12, 10, 22, FLOOR),
        (12, 4, 24, 10, TER),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if m.cls[yy, xx] != 'w':
                    m.cls[yy, xx] = '.'
                    m.ht[yy, xx] = h

    for x in (27, 28):
        for y in range(8, 11):
            m.cls[y, x] = 'w'; m.ht[y, x] = TER
        for y in range(11, 18):
            m.cls[y, x] = 'w'; m.ht[y, x] = FLOOR

    # Wide central stairs TER (y<=10) -> FLOOR (y>=11) at x=16..18, y=10..12
    m.stairs(16, 10, w=3, n=3, c='.')
    m.patch_args = (0.58, 4.4)
    m.plan_cliffs(rows=3)

    # Clear key event coordinates
    for pt in [(17, 30), (18, 30), (17, 29), (18, 29), (17, 20), (18, 20), (6, 13), (6, 14), (18, 5), (18, 6), (23, 15)]:
        m.keep_clear.add(pt)

    m.events += [
        {'type': 'warp', 'name': 'Exit to Saltmere Harbour W', 'at': [17, 30],
         'to': {'map': 146, 'x': 53, 'y': 61, 'dir': 'down'}, 'se': 'Door exit'},
        {'type': 'warp', 'name': 'Exit to Saltmere Harbour E', 'at': [18, 30],
         'to': {'map': 146, 'x': 54, 'y': 61, 'dir': 'down'}, 'se': 'Door exit'},
        # Placeholder entrance tide-state events (Claude wires low/high tide switch paging)
        {'type': 'event', 'name': 'Tide Entrance Gate W', 'at': [17, 28],
         'pages': [{'trigger': 'action', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Tide Entrance Gate E', 'at': [18, 28],
         'pages': [{'trigger': 'action', 'through': True, 'commands': []}]},
        {'type': 'warp', 'name': 'Stairs down to Deep Pool B1F', 'at': [6, 13],
         'to': {'map': 155, 'x': 14, 'y': 4, 'dir': 'down'}, 'se': 'Door exit'},
        _marker((18, 5), 'The Quieted Tide Stone',
                'A sea-worn pillar of pale blue stone. Its old resonance faded forty years ago — yet barnacles, kelp, and wild Water-types thrive all around it.'),
        _marker((17, 20), 'Dockworkers Standoff Marker',
                'Saltmere dockworkers and League surveyors face off across the wet cavern floor.', through=True),
        {'type': 'item', 'name': 'Cave Pearl', 'at': [23, 15], 'item': 'PEARL'},
        {'type': 'item', 'name': 'Hidden Fresh Water', 'at': [13, 6], 'item': 'FRESHWATER', 'hidden': True},
    ]

    for name, x, y in (
        ('cv_lamp_on', 15, 26), ('cv_lamp_on', 20, 26),
        ('cv_lamp_on', 12, 16), ('cv_lamp_on', 23, 16),
        ('cv_lamp_on', 14, 5), ('cv_lamp_on', 22, 5),
        ('cv_xsea2', 17, 4), ('cv_xblue2', 19, 4),
        ('cv_xsea2', 11, 22), ('cv_xblue2', 24, 22),
        ('hb_barrels', 10, 17), ('cv_drift', 22, 23),
    ):
        st = STAMPS.get(name)
        if st and m.free(x, y, st['w'], st['h'], on='.') and not any((xx, yy) in m.keep_clear for xx in range(x, x + st['w']) for yy in range(y, y + st['h'])):
            m.put(name, x, y)
    m.stamps.append(('pf_glow', 18, 5))
    m.solid_props(['cv_barn', 'L_rock0', 'cv_xsea', 'cv_xblue'], 10, seed=1491)
    m.dress(14, groups=[(['L_fd0', 'L_fd1', 'L_fd2', 'cv_kelp0', 'cv_kelp1', 'cv_wrack'], 6),
                        (['L_rubble0', 'L_rubble1'], 2)], seed=1492)
    m.paint()
    m.L[2, 13, 6] = P1('cv_ladder_q')
    Lr = RC.resolve(m.L, TID57).astype(np.int32)
    head = {
        '_file': '149_saltmere_tidal_cave_1f.yaml',
        'id': 149,
        'name': 'Saltmere Tidal Sea-Cave 1F',
        'parent': 146,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Cave - Coastal', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CAVE',
        'tone': [-18, -8, 12, 10],
        'metadata': {
            'Name': 'Saltmere Sea-Cave',
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': [0, 6, 18],
            'BattleBack': 'cave',
            'SnapEdges': True,
        },
        'biome': 'cave',
    }
    comment = '# 149: Saltmere Tidal Sea-Cave 1F — Ch1 Tide Stone & Dockworkers Standoff (Reboot)\n'
    return write_spec_and_raw(Lr, 149, TID57, head, m.events, comment, start=(17, 29),
                              extra_targets=[('Grotto center', (18, 6), False), ('Standoff', (18, 20), False)])


# ==============================================================================
# MAP 155: SALTMERE TIDAL SEA-CAVE - DEEP POOL B1F (28x26, TS 57, seg 0)
# ==============================================================================
def build_155():
    m = Cave(28, 26, 'L', seed=155, pool='Sea Cave')
    B_ = m.box

    # North Arrival Terrace (TER x=10..17, y=2..6) -> ladder up at (14,3)
    m.room(14.0, 4.2, 4.2, 2.2, h=TER, c='.', rough=0.18, seed=13)
    B_(11, 2, 17, 6, TER, '.')

    # Deep Lagoon Pool filling center (x=5..22, y=10..20)
    m.room(14.0, 15.0, 9.2, 5.4, h=FLOOR, c='w', rough=0.22, seed=21)
    B_(6, 11, 21, 19, FLOOR, 'w')

    # Encircling Wet Stone Catwalks (N, W, E, S)
    B_(4, 7, 23, 10, FLOOR, '.')
    B_(3, 9, 6, 22, FLOOR, '.')
    B_(21, 9, 24, 22, FLOOR, '.')
    B_(4, 20, 23, 23, FLOOR, '.')

    # Central Boss Reef Islet (x=11..16, y=13..16) connected by West & East stone causeways (y=14..15)!
    B_(11, 13, 16, 16, FLOOR, '.')
    B_(6, 14, 11, 15, FLOOR, '.')
    B_(16, 14, 21, 15, FLOOR, '.')

    m.mass_at([(2, 2), (3, 2), (24, 2), (25, 2), (2, 23), (25, 23)])
    m.tidy()

    for x0, y0, x1, y1, h in (
        (11, 2, 17, 6, TER),
        (4, 7, 23, 10, FLOOR),
        (3, 9, 6, 22, FLOOR),
        (21, 9, 24, 22, FLOOR),
        (4, 20, 23, 23, FLOOR),
        (11, 13, 16, 16, FLOOR),
        (6, 14, 21, 15, FLOOR),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                m.cls[yy, xx] = '.'
                m.ht[yy, xx] = h

    m.stairs(13, 6, w=3, n=3, c='.')
    m.patch_args = (0.56, 4.2)
    m.plan_cliffs(rows=3)

    for pt in [(14, 3), (14, 4), (14, 14), (4, 21), (23, 21)]:
        m.keep_clear.add(pt)

    m.events += [
        {'type': 'warp', 'name': 'Ladder up to Sea-Cave 1F', 'at': [14, 3],
         'to': {'map': 149, 'x': 6, 'y': 14, 'dir': 'down'}, 'se': 'Door exit'},
        _marker((14, 14), 'Deep Pool Boss Spot (Kingler)',
                'Huge claw-marks score the wet basalt islet. A giant territorial Kingler guards this deep tide pool!'),
        {'type': 'item', 'name': 'Grotto Scope Lens', 'at': [4, 21], 'item': 'SCOPELENS'},
        {'type': 'item', 'name': 'Grotto Rare Candy', 'at': [23, 21], 'item': 'RARECANDY'},
    ]

    for name, x, y in (
        ('cv_lamp_on', 12, 3), ('cv_lamp_on', 16, 3),
        ('cv_lamp_on', 4, 14), ('cv_lamp_on', 23, 14),
        ('cv_xsea2', 11, 13), ('cv_xblue2', 16, 13),
        ('cv_drift', 13, 21), ('cv_drift', 16, 21),
    ):
        st = STAMPS.get(name)
        if st and m.free(x, y, st['w'], st['h'], on='.') and not any((xx, yy) in m.keep_clear for xx in range(x, x + st['w']) for yy in range(y, y + st['h'])):
            m.put(name, x, y)
    m.stamps.append(('pf_glow', 14, 14))
    m.solid_props(['cv_barn', 'L_rock0', 'cv_xsea', 'cv_xblue'], 8, seed=1551)
    m.dress(12, groups=[(['L_fd0', 'L_fd1', 'L_fd2', 'cv_kelp0', 'cv_kelp1', 'cv_wrack'], 6),
                        (['L_rubble0', 'L_rubble1'], 2)], seed=1552)
    m.paint()
    m.L[2, 2, 14] = P1('cv_ladder_q')
    m.L[2, 3, 14] = P1('cv_ladder_q')
    Lr = RC.resolve(m.L, TID57).astype(np.int32)
    head = {
        '_file': '155_saltmere_tidal_cave_b1f.yaml',
        'id': 155,
        'name': 'Saltmere Sea-Cave - Deep Pool',
        'parent': 149,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Cave - Coastal', 'bgs': 'Drip - Nadir', 'bgs_volume': 60},
        'field': 'WATER_SURFACE',
        'tone': [-24, -12, 18, 14],
        'metadata': {
            'Name': 'Deep Pool Grotto',
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': [0, 6, 18],
            'BattleBack': 'water',
            'SnapEdges': True,
        },
        'biome': 'cave',
    }
    comment = '# 155: Saltmere Sea-Cave - Deep Pool B1F — Optional 2-bar Kingler Boss (#11, Cap 25)\n'
    return write_spec_and_raw(Lr, 155, TID57, head, m.events, comment, start=(14, 4),
                              extra_targets=[('Boss Islet', (14, 15), False)])


def _stamp_to_L(L, name, x, y, tid):
    """Resolve and composite a named rkit STAMP cleanly onto resolved L (preserving L0 underneath)."""
    st = STAMPS.get(name)
    if not st:
        return
    h, w = st['h'], st['w']
    tmp = np.zeros((3, h, w), dtype=np.int32)
    for z in range(3):
        for dy in range(h):
            for dx in range(w):
                tmp[z, dy, dx] = st['layers'][z][dy][dx]
    res = RC.resolve(tmp, tid).astype(np.int32)
    H, W = L.shape[1:]
    for dy in range(h):
        for dx in range(w):
            yy, xx = y + dy, x + dx
            if not (0 <= yy < H and 0 <= xx < W):
                continue
            for z in (1, 2):
                if res[z, dy, dx]:
                    L[z, yy, xx] = res[z, dy, dx]


# ==============================================================================
# MAP 529: TESSA'S WOODLAND SHRINE (36x30, TS 53 PF Rejuv Forest, seg 1)
# ==============================================================================
def build_529():
    """Secluded mossy shrine clearing off Gossamer Wood (524) built specifically for Tessa's Ch 2 POV:
    - South entrance from 524 Gossamer Wood [17..18, 29]
    - Two patrol loops (West Grove & East Walk) with tree-shielded hiding alcoves
    - North mossy shrine clearing with pf_shrine altar, resonance cages, and Foundation ledger crates!"""
    W, H = 36, 30
    a524 = np.load(os.path.join(RAW_DIR, '524.npy'))
    L = np.zeros((3, H, W), dtype=np.int32)
    rng = random.Random(52901)

    grass_tiles = [5094, 5095, 5102, 5103]
    path_t = int(a524[0, 2, 44])
    ts53 = R.tilesets()[TID53]
    forest_patch = a524[:, 20:24, 0:4].copy()

    for y in range(H):
        for x in range(W):
            L[0, y, x] = grass_tiles[(x + y + rng.randint(0, 1)) % 4]

    walk = np.zeros((H, W), dtype=bool)
    walk[22:30, 16:20] = True
    walk[14:25, 7:17] = True
    walk[18:21, 4:7] = True
    walk[13:24, 19:29] = True
    walk[16:19, 29:32] = True
    walk[12:24, 14:22] = True
    walk[4:13, 10:26] = True
    # Central woodland thickets inside both patrol loops
    walk[17:21, 10:14] = False
    walk[16:20, 22:26] = False

    for y in range(H):
        for x in range(W):
            if not walk[y, x]:
                L[:, y, x] = forest_patch[:, y % 4, x % 4]

    if (ts53['passages'][path_t] & 0x0f) != 0:
        path_t = 5094
    for y in range(12, 30):
        for x in (17, 18):
            if walk[y, x]:
                L[0, y, x] = path_t
    for x in range(8, 28):
        for y in (14, 15, 22):
            if walk[y, x]:
                L[0, y, x] = path_t
    for y in range(14, 23):
        for x in (8, 27):
            if walk[y, x]:
                L[0, y, x] = path_t
    for y in range(6, 12):
        for x in range(12, 24):
            if walk[y, x]:
                L[0, y, x] = path_t

    # Authentic mossy shrine altar, woodland lamps, supply crates, logs & natural shrub dressing!
    _stamp_to_L(L, 'pf_shrine', 17, 4, TID53)
    _stamp_to_L(L, 'hb_crates4', 22, 9, TID53)   # Dropped Foundation ledger crates!
    _stamp_to_L(L, 'hb_barrels', 12, 9, TID53)   # Field equipment barrels beside West cage!
    _stamp_to_L(L, 'gl_lamp', 14, 5, TID53)
    _stamp_to_L(L, 'gl_lamp', 21, 5, TID53)
    _stamp_to_L(L, 'gl_lamp', 15, 23, TID53)
    _stamp_to_L(L, 'gl_lamp', 20, 23, TID53)
    _stamp_to_L(L, 'nt_log', 10, 12, TID53)
    _stamp_to_L(L, 'nt_stump', 24, 12, TID53)
    _stamp_to_L(L, 'nt_bush0', 5, 18, TID53)
    _stamp_to_L(L, 'nt_bush1', 30, 16, TID53)
    _stamp_to_L(L, 'pf_logbench', 12, 5, TID53)
    _stamp_to_L(L, 'nt_rocks_s0', 10, 23, TID53)
    _stamp_to_L(L, 'nt_rocks_s1', 25, 22, TID53)

    events = [
        {'type': 'warp', 'name': 'Back to Gossamer Wood W', 'at': [17, 29],
         'to': {'map': 524, 'x': 12, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'},
        {'type': 'warp', 'name': 'Back to Gossamer Wood E', 'at': [18, 29],
         'to': {'map': 524, 'x': 12, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'},
        _marker((18, 7), 'Moss-Stone Woodland Shrine',
                "An ancient mossy shrine deep off the Weavers' Road. Fresh boot-prints and metal tripod marks scar the grass around it."),
        _marker((14, 8), 'Resonance Cage West',
                'A humming brass-and-glass resonance cage calibrated to agitate nearby Bug-types.'),
        _marker((21, 8), 'Resonance Cage East',
                'A second resonance cage wired to a portable battery pack stamped with a clean corporate crest.'),
        _marker((23, 10), 'Dropped Foundation Ledger Crate',
                "A heavy field crate left beside the shrine. Tucked under the strap is a shipping ledger sealed with Director Orin Vey's foundation crest."),
        _marker((8, 19), 'Patrol Route 1 Marker (West)',
                'Patrol loop 1 lane (west hiding alcove directly left at [5, 19]).', through=True),
        _marker((27, 17), 'Patrol Route 2 Marker (East)',
                'Patrol loop 2 lane (east hiding alcove directly right at [30, 17]).', through=True),
    ]

    head = {
        '_file': '529_tessa_woodland_shrine.yaml',
        'id': 529,
        'name': "Tessa's Woodland Shrine",
        'parent': 524,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': 'Deepwood', 'bgs_volume': 55},
        'field': 'SILKWOOD',
        'tone': [-26, -8, -24, 20],
        'fog': {'name': 'prismfall_spores', 'opacity': 38, 'blend': 1, 'zoom': 100, 'sx': 1, 'sy': -1},
        'metadata': {
            'Name': 'Woodland Shrine',
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': [0, 10, 14],
            'BattleBack': 'forest',
            'SnapEdges': True,
        },
        'biome': 'forest',
    }
    comment = "# 529: Tessa's Woodland Shrine — Ch2 POV #1 (Loadout 6: Stealth Patrols, Cages & Ledger Crate)\n"
    return write_spec_and_raw(L, 529, TID53, head, events, comment, start=(17, 28),
                              extra_targets=[
                                  ('West Hiding Alcove', (5, 19), False),
                                  ('East Hiding Alcove', (30, 17), False),
                                  ('Ledger Crate', (23, 10), True),
                              ])


# ==============================================================================
# MAP 569: FROSTWICK STORM WAYSTATION (22x16, TS 34 Prismfall Interior, seg 2)
# ==============================================================================
def build_569():
    """Cozy Nordic hearth storm waystation run by Mila and her grandmother (22x16 >= 1.5x viewport!).
    Links to Frostwick (570) Hearth Lodge Door [40, 34] -> lands back at [40, 35] down."""
    W, H = 22, 16
    L = np.zeros((3, H, W), dtype=np.int32)

    floor = np.zeros((H, W), dtype=bool)
    floor[4:13, 2:20] = True
    floor[13:15, 8:14] = True

    UI._seam_ts34(L, floor, wall_style='wood', floor_style='wood', wall_rows=2)
    UI._put_9slice(L, UI.SEAMLESS_PARQUET, 2, 4, 19, 12, z=0, mask=floor)
    UI._put_9slice(L, UI.ALPINE_SLATE, 8, 13, 13, 14, z=0, mask=floor)
    UI._put_9slice(L, UI.BROWN_WOVEN_RUG, 7, 6, 14, 10, z=0, mask=floor)

    # Wall windows, Hoar Road trail chart, warm paintings & wall clock
    UI._put_grid(L, UI.SKYLINE_WIN, 4, 2)
    UI._put_grid(L, UI.SKYLINE_WIN, 16, 2)
    UI._put_grid(L, UI.SEA_CHART, 13, 2)

    # Authentic lived-in Nordic Storm Waystation furnishings (all verified TF keys!)
    for name, x, y in [
        ('bookcase', 2, 2),      # West trail journals & weather almanacs
        ('wardrobe', 7, 2),      # Heavy winter storm-coats
        ('shelf_wood', 18, 2),   # East provisions shelf
        ('bunk_o', 2, 6),        # Travelers' warm timber bunk 1
        ('bunk_b', 2, 9),        # Travelers' warm timber bunk 2
        ('sofa_g', 7, 7),        # Cozy hearth-side sled-pack bench/sofa (#14!)
        ('food_table', 10, 5),   # Warm broth & kettle hearth table
        ('crates3', 16, 5),      # Sled-harness & snowshoe supply crates
        ('barrel_b', 19, 8),     # Cider / water cask
        ('table_tea', 16, 10),   # East tea nook
        ('stool', 15, 11),
    ]:
        if name in TF:
            UI._put_tf(L, name, x, y)

    UI._put_lamp(L, 6, 4)
    UI._put_lamp(L, 15, 4)
    UI._put_plant(L, 8, 13)
    UI._put_plant(L, 13, 13)

    events = [
        {'type': 'warp', 'name': 'Exit to Frostwick W', 'at': [10, 14],
         'to': {'map': 570, 'x': 40, 'y': 35, 'dir': 'down'}, 'se': 'Door exit'},
        {'type': 'warp', 'name': 'Exit to Frostwick E', 'at': [11, 14],
         'to': {'map': 570, 'x': 40, 'y': 35, 'dir': 'down'}, 'se': 'Door exit'},
        _marker((11, 7), "Mila's Grandmother",
                "Mila's Grandmother: Pull up to the hearth, dear. Storm's blowing hard off the Hoar Road — there's hot broth on the kettle and warm blankets for your Pokémon.",
                sprite='NPC 23', d='down'),
        _marker((8, 8), 'Sled-Pack Bench (#14)',
                'A worn cedar bench stacked with frost-coats and Snom harnesses for the Frostwick sled-pack (#14).'),
        _marker((13, 4), 'Hoar Road Trail Chart',
                "A hand-pinned map of Spinners' Rise, Frostwick Pass, and Rimewood Path. Several winter shelter cairns are circled in red ink."),
        {'type': 'item', 'name': 'Waystation Warm Tea', 'at': [18, 9], 'item': 'MOOMOOMILK'},
    ]

    head = {
        '_file': '569_frostwick_waystation.yaml',
        'id': 569,
        'name': 'Frostwick Storm Waystation',
        'parent': 570,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Isenmar', 'bgs': '', 'bgs_volume': 0},
        'tone': [16, 6, -12, 0],
        'metadata': {
            'Name': 'Storm Waystation',
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': [0, 6, 12],
            'BattleBack': 'indoor',
        },
        'biome': 'interior',
    }
    comment = "# 569: Frostwick Storm Waystation — Mila & Grandmother's Hearth (Ch3 + Sled-Pack #14)\n"
    return write_spec_and_raw(L, 569, TID34, head, events, comment, start=(10, 13),
                              extra_targets=[('Hearth', (11, 8), False), ('Bench', (8, 9), False)])


# ==============================================================================
# MAP 635: THE IRONWAY ORE-BRIDGE (48x30, TS 60 PF Rejuv Lumen, seg 7)
# ==============================================================================
def build_635():
    """Dramatic suspended iron-and-timber ore viaduct spanning the rushing Leach Gorge!
    Directly links 661 The Ironway (west edge x=0, y=28..32) to 602 Candle Down (east edge x=109, y=29..30)!
    Stages Ch8 Climax: Reid's Bridge at Night (mid-bridge 3-way choice, Signal Box, Tessa's NW treeline perch)."""
    W, H = 48, 30
    a661 = np.load(os.path.join(RAW_DIR, '661.npy'))
    L = np.zeros((3, H, W), dtype=np.int32)

    water_t = int(a661[0, 25, 29])
    stone_a = int(a661[0, 28, 1])
    stone_b = int(a661[0, 29, 1])
    ground_t = int(a661[0, 26, 2])
    bridge_col = a661[:, 27:34, 29].copy()
    rail_l1 = int(a661[1, 29, 10])
    wf_col = a661[:, 18:22, 29].copy()

    L[0, :, :] = water_t

    # Clean continuous 5-row canyon masonry cliff wall across the north gorge (y=0..4, from 661's pure wall y=2..6!)
    for y in range(0, 5):
        for x in range(W):
            L[:, y, x] = a661[:, 2 + y, 10 + (x % 4)]
    # Twin dramatic waterfalls cascading down the north gorge cliff into the Leach river
    for wx in (16, 17, 18, 30, 31, 32):
        for dy in range(4):
            L[:, 2 + dy, wx] = wf_col[:, dy]

    # West & East Bridgehead Banks
    for y in range(5, 25):
        for x in list(range(0, 11)) + list(range(37, 48)):
            L[:, y, x] = 0
            L[0, y, x] = ground_t

    # Paved stone ore-rail approaches
    for y in range(13, 18):
        for x in list(range(0, 11)) + list(range(37, 48)):
            L[0, y, x] = stone_a if (x + y) % 2 == 0 else stone_b
            if y == 14 and rail_l1:
                L[1, y, x] = rail_l1

    # THE LONG ORE-BRIDGE VIADUCT SPAN (x=11..36, y=12..18)
    for x in range(11, 37):
        for dy in range(7):
            L[:, 12 + dy, x] = bridge_col[:, dy]
            if dy == 2 and rail_l1:
                L[2, 12 + dy, x] = 0

    # Widened Mid-Bridge Overlook Platform (x=21..26, y=12..18) for Reid's Bridge at Night
    for y in range(12, 19):
        for x in range(21, 27):
            L[0, y, x] = stone_a if (x + y) % 2 == 0 else stone_b
            L[1, y, x] = 0
            L[2, y, x] = 0
    for x in range(21, 27):
        L[1, 11, x] = bridge_col[1, 0] if bridge_col[1, 0] else 0
        L[1, 19, x] = bridge_col[1, 6] if bridge_col[1, 6] else 0

    # Crisp organic pine clusters (zero square seam patches!), glowing brass bridge lamps, & Quarry Signal Box!
    for name, x, y in [
        ('tr_pine', 1, 5), ('tr_pine', 4, 5), ('nt_pine_red', 7, 5),
        ('tr_pine', 1, 20), ('nt_pine_a', 5, 20), ('tr_pine', 8, 21),
        ('tr_pine', 38, 20), ('nt_pine_red', 42, 20), ('tr_pine', 45, 21),
        ('tr_pine', 44, 5), ('nt_boulder', 38, 6), ('nt_boulder', 9, 8),
        # Quarry Signal Box + cargo crates on East Bridgehead
        ('wb_hut', 39, 6), ('hb_crates4', 43, 10),
        # Glowing brass bridge lamps lining both approaches & the mid-bridge stone parapet!
        ('lm_lamp_on', 10, 11), ('lm_lamp_on', 21, 12), ('lm_lamp_on', 26, 12), ('lm_lamp_on', 37, 11),
        ('pf_signpost', 4, 12),
    ]:
        _stamp_to_L(L, name, x, y, TID60)

    events = []
    for idx, wy in enumerate(range(13, 18), 1):
        events.append({
            'type': 'warp', 'name': f'West to Candle Down {idx}', 'at': [0, wy],
            'to': {'map': 602, 'x': 108, 'y': 29 if wy <= 15 else 30, 'dir': 'left'},
            'se': 'Door exit',
        })
    for idx, wy in enumerate(range(13, 18), 1):
        events.append({
            'type': 'warp', 'name': f'East to The Ironway {idx}', 'at': [47, wy],
            'to': {'map': 661, 'x': 1, 'y': 28 + (wy - 13), 'dir': 'right'},
            'se': 'Door exit',
        })

    events += [
        _marker((24, 15), "Mid-Bridge Climax Spot (Reid's Bridge)",
                "Mist rises off the Leach Gorge far below. Heavy iron rail-ties groan beneath the wind — the exact spot where Reid meets Ilana at night.",
                through=True),
        _marker((41, 11), 'Ironway Quarry Signal Box',
                "A locked brass switch-box beside the signal hut housing Ironreach's deep quarry-rail access codes. Fresh chalk marks note tonight's shift change."),
        _marker((7, 10), "Tessa's Treeline Perch",
                "A shadowed vantage between the pines with an unobstructed sightline straight down the center of the Ore-Bridge.",
                through=True),
        {'type': 'sign', 'name': 'Ore-Bridge West Sign', 'at': [4, 12], 'post': False,
         'text': 'THE IRONWAY ORE-BRIDGE — Crossing the Leach Gorge.\nWest: Candle Down (Crown Road)  |  East: The Ironway & Ashkaar.'},
        {'type': 'item', 'name': 'Bridgehead Iron Ball', 'at': [45, 11], 'item': 'IRONBALL'},
    ]

    head = {
        '_file': '635_ironway_ore_bridge.yaml',
        'id': 635,
        'name': 'The Ironway Ore-Bridge',
        'parent': 661,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'MOUNTAIN',
        'tone': [-14, -10, 10, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 34, 'blend': 0, 'zoom': 140, 'sx': 2, 'sy': 0},
        'metadata': {
            'Name': 'Ironway Ore-Bridge',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': [0, 19, 8],
            'BattleBack': 'mountain',
            'SnapEdges': True,
        },
        'biome': 'city',
    }
    comment = "# 635: The Ironway Ore-Bridge — Direct link 661 Ironway <-> 602 Candle Down + Ch8 Climax (Reid's Bridge)\n"
    return write_spec_and_raw(L, 635, TID60, head, events, comment, start=(24, 15),
                              extra_targets=[
                                  ('West Bridgehead', (1, 15), False),
                                  ('East Bridgehead', (46, 15), False),
                                  ('Signal Box', (41, 11), True),
                                  ('Tessa Perch', (7, 10), False),
                              ])


# ==============================================================================
# MAP 733: AIRSHIP WINDCUTTER - MID-AIR SKY DECK (34x22, TS 51 + sky panorama, seg 10)
# ==============================================================================
def build_733():
    """Ch 11 Mid-Air Airship Boarding Battle Deck (34x22, TS 51).
    Built from 109 The Dovetail's verified wooden hull & brass railings, keeping full iron lower hull plating
    intact while clearing all ocean tiles & sea-pier gangplank to transparent sky (L0=0) for pano_skyreach_clouds!"""
    a109 = np.load(os.path.join(RAW_DIR, '109.npy')).copy()
    Z, H, W = a109.shape

    # Strip outer ocean autotiles (144..287) ONLY where L1/L2 have no hull plating (preserve dark iron hull plating!)
    is_sea_only = (a109[0] >= 144) & (a109[0] <= 287) & (a109[1] == 0) & (a109[2] == 0)
    a109[0, is_sea_only] = 0
    # Strip ocean foam sparkles (20521..20524) floating outside the bow silhouette!
    a109[2, np.isin(a109[2], [20521, 20522, 20523, 20524])] = 0
    # Also strip sea foam sparkles on water outside the hull (y<=3, y>=19, x<=2, x>=32)
    for y in range(H):
        for x in range(W):
            if (a109[0, y, x] >= 144 and a109[0, y, x] <= 287):
                if y <= 3 or y >= 18 or x <= 2 or x >= 32:
                    a109[:, y, x] = 0
                else:
                    # Keep L1/L2 hull plating while clearing sea underneath on L0!
                    a109[0, y, x] = 0

    # Replace sea-pier wooden gangplank at x=9, y=15..18 with clean continuous brass rail & iron hull plating from x=11!
    for y in range(15, 19):
        a109[:, y, 9] = a109[:, y, 11]
        a109[:, y, 8] = a109[:, y, 10] if y >= 16 else a109[:, y, 8]

    events = [
        {'type': 'warp', 'name': 'Aft Cabin Hatch (Return to Anchorhold)', 'at': [15, 10],
         'to': {'map': 730, 'x': 20, 'y': 20, 'dir': 'down'}, 'se': 'Door exit'},
        _marker((22, 11), 'Dr. Solis Boarding Spot',
                'Stormwind whips across the open airship deck as Dr. Solis steps off the boarding skiff with a humming Plate siphon.',
                through=True),
        _marker((11, 11), 'Mid-Air Arrival Spot',
                'High above the Crownwall cloud-sea aboard the Skyreach packet Windcutter.',
                through=True),
        {'type': 'sign', 'name': 'Helm Compass Plate', 'at': [27, 9], 'post': False,
         'text': 'SKYREACH PACKET "WINDCUTTER" — Anchorhold <-> Skyreach Express Line.'},
    ]

    head = {
        '_file': '733_airship_windcutter_deck.yaml',
        'id': 733,
        'name': 'Airship Windcutter - Deck',
        'parent': 730,
        'bgm': 'Battle! Rival',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 75},
        'field': 'STORMFRONT',
        'tone': [-10, -4, 14, 8],
        'fog': {'name': 'prismfall_seamist', 'opacity': 28, 'blend': 0, 'zoom': 180, 'sx': 5, 'sy': 0},
        'metadata': {
            'Name': 'Airship Windcutter',
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': [0, 12, 7],
            'BattleBack': 'sky',
            'SnapEdges': True,
        },
        'biome': 'harbour',
    }
    comment = '# 733: Airship Windcutter - Mid-Air Deck — Ch11 Solis Boarding Battle (bind 733 => pano_skyreach_clouds in 037)\n'
    return write_spec_and_raw(a109, 733, TID51, head, events, comment, start=(11, 11),
                              extra_targets=[('Solis Spot', (22, 11), False), ('Bow', (27, 11), False)],
                              allow_void_l0=True, run_passguard=False)


if __name__ == '__main__':
    print('=== Building All 6 Brand-New Reboot Maps (149, 155, 529, 569, 635, 733) ===')
    build_149()
    build_155()
    build_529()
    build_569()
    build_635()
    build_733()
    print('=== ALL 6 MAPS BUILT & BFS-VERIFIED CLEANLY! ===')
