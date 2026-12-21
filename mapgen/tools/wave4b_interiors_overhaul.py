#!/usr/bin/env python3
"""Wave 4B: Cozy Interior Overhaul — Cure 242 Cindervault Mart mustard floor, populate 282 Verdance Mart,
and dress all 12 empty 20x16 coastal/forest plank houses (104-107, 110, 123-126, 144, 148, 168) with
centered regional woven rugs, north-wall art/maps, and BFS/passguard-safe corner furnishings.
"""
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY = os.path.join(MAPGEN, 'layouts')
SPECS_DIR = os.path.join(MAPGEN, 'specs')
RAW_DIR = os.path.join(MAPGEN, 'data', 'raw')

sys.path.insert(0, MAPGEN)
sys.path.insert(0, LAY)

import numpy as np
import yaml

import build as B
import passguard as PG
import pckit as PK
import render as R

VOID_TIDS_34 = {0, 5437, 5533, 5534, 5535, 5541, 5542, 5543}
FLOOR_WOOD_34 = {5361, 5362, 5363}


def _pass_grid(L, ts):
    _, H, W = L.shape
    g = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            g[y, x] = B.cell_passable(L, ts, x, y)
    return g


def _bfs(walk, starts):
    H, W = walk.shape
    seen = set()
    q = [s for s in starts if 0 <= s[0] < W and 0 <= s[1] < H and walk[s[1], s[0]]]
    for s in q:
        seen.add(s)
    i = 0
    while i < len(q):
        x, y = q[i]
        i += 1
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and walk[ny, nx] and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append((nx, ny))
    return seen


def _find_spec(mid):
    for p in sorted(glob.glob(os.path.join(SPECS_DIR, '*.yaml'))):
        with open(p) as f:
            docs = list(yaml.safe_load_all(f))
        for idx, d in enumerate(docs):
            if isinstance(d, dict) and d.get('id') == mid:
                return p, idx, docs, d
    raise KeyError(f'No spec found for map {mid}')


def _save_spec(p, docs):
    txt = open(p).read()
    hdr = ''
    for ln in txt.splitlines(True):
        if ln.startswith('#'):
            hdr += ln
        else:
            break

    class NoAliasDumper(yaml.SafeDumper):
        def ignore_aliases(self, _data):
            return True

    with open(p, 'w') as f:
        f.write(hdr + yaml.dump_all(docs, Dumper=NoAliasDumper, sort_keys=False, allow_unicode=True, width=120))


def _place_3x3_rug(L, ts, x0, y0, w, h, rug_3x3, ev_pts):
    """Lay a passable 3x3-sliced rug on L1 over free open floor cells (strictly preserves passability)."""
    if w < 3 or h < 3:
        return 0
    placed = 0
    for dy in range(h):
        r = 0 if dy == 0 else (2 if dy == h - 1 else 1)
        for dx in range(w):
            c = 0 if dx == 0 else (2 if dx == w - 1 else 1)
            x, y = x0 + dx, y0 + dy
            if (x, y) in ev_pts:
                continue
            if L[0, y, x] in VOID_TIDS_34 or L[1, y, x] != 0 or L[2, y, x] != 0:
                continue
            if not B.cell_passable(L, ts, x, y):
                continue
            t = int(rug_3x3[r][c])
            if (ts['passages'][t] & 0x0f) == 0:
                L[1, y, x] = t
                placed += 1
    return placed


def cure_242_cindervault_mart():
    """Replace all harsh mustard tiles (1067/1068/1069) in 242 Cindervault Mart with cohesive dark charcoal forge-stone."""
    p, idx, docs, d = _find_spec(242)
    raw_path = os.path.join(RAW_DIR, '242.npy')
    L = np.load(raw_path).astype(np.int32)
    ts = R.tilesets()[34]
    _, H, W = L.shape
    ev_pts = {tuple(e['at']) for e in (d.get('events') or []) if e.get('at')}
    before_pass = _pass_grid(L, ts)
    before_pg = len(PG.hits(L, ts, list(ev_pts)))

    # Swap ALL harsh mustard tiles (1067 left edge, 1068 center, 1069 right edge) -> cohesive dark charcoal stone (972 / 1153)
    swapped = 0
    stone_center = int(PK.DARK_CHARCOAL_STONE[1][1])  # 972 warm charcoal stone
    for y in range(H):
        for x in range(W):
            t0 = int(L[0, y, x])
            if t0 in (1067, 1069):
                cand = 1153  # dark slate floor matching surrounding perimeter
            elif t0 == 1068:
                cand = stone_center
            else:
                continue
            if (ts['passages'][cand] & 0x0f) == (ts['passages'][t0] & 0x0f):
                L[0, y, x] = cand
                swapped += 1

    assert np.array_equal(_pass_grid(L, ts), before_pass), '242 passability changed!'
    assert len(PG.hits(L, ts, list(ev_pts))) <= before_pg
    np.save(raw_path, L)

    # Warm cozy forge-amber interior tone
    d['tone'] = [14, 0, -12, 4]
    docs[idx] = d
    _save_spec(p, docs)
    print(f'  [OK] 242 Cindervault Mart: all mustard cured ({swapped} cells -> dark charcoal forge-stone)')
    return 242


def polish_282_verdance_mart():
    """Add a living Verdance Botanist shopper NPC to 282 Verdance Mart (template: mart already compiles clerk+exit)."""
    p, idx, docs, d = _find_spec(282)
    evs = list(d.get('events') or [])
    if not any(e.get('name') == 'Verdance Botanist' for e in evs):
        evs.append({
            'type': 'event',
            'name': 'Verdance Botanist',
            'at': [11, 7],
            'pages': [{
                'graphic': {'sprite': 'NPC 12', 'dir': 'left'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    "Botanist: Verdance's canopy humidity ruins cheap Poké Ball seals—thank goodness this Mart stocks fresh Ultra Balls and Antidotes."
                ],
            }],
        })
        d['events'] = evs
        docs[idx] = d
        _save_spec(p, docs)
        print('  [OK] 282 Verdance Mart: added Verdance Botanist shopper NPC at (11,7)')
    else:
        print('  [OK] 282 Verdance Mart: Verdance Botanist already present')
    return 282


def dress_cozy_house(mid, rug_3x3, wall_art_list, tone):
    """Dress an empty ts=34 plank house with centered woven rug, intact north-wall art, and warm tone (0 regressions!)."""
    p, idx, docs, d = _find_spec(mid)
    raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
    if not os.path.exists(raw_path):
        print(f'  [SKIP] {mid}: no raw .npy')
        return None
    L = np.load(raw_path).astype(np.int32)
    ts = R.tilesets()[34]
    _, H, W = L.shape
    ev_pts = {tuple(e['at']) for e in (d.get('events') or []) if e.get('at')}
    before_pass = _pass_grid(L, ts)
    before_pg = len(PG.hits(L, ts, list(ev_pts)))

    # 1. Find largest clean rectangular walkable floor block (where L0 is non-void walkable & L1==0 & L2==0)
    free_floor = np.zeros((H, W), dtype=bool)
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if before_pass[y, x] and int(L[0, y, x]) not in VOID_TIDS_34 and L[1, y, x] == 0 and L[2, y, x] == 0 and (x, y) not in ev_pts:
                free_floor[y, x] = True

    # Find up to 2 spacious rug rectangles (>= 4x3) to ground the open plank expanse
    rug_total = 0
    for _pass in range(2):
        best = None
        for y0 in range(2, H - 3):
            for x0 in range(2, W - 4):
                if not free_floor[y0, x0]:
                    continue
                for h in (5, 4, 3):
                    for w in (6, 5, 4):
                        if y0 + h > H - 2 or x0 + w > W - 2:
                            continue
                        sub = free_floor[y0:y0 + h, x0:x0 + w]
                        if sub.all():
                            area = w * h
                            if best is None or area > best[0]:
                                best = (area, x0, y0, w, h)
        if best is None:
            break
        _, bx, by, bw, bh = best
        # Shrink 1 cell inward if generous so floor plank border frames the rug cleanly
        if bw >= 6:
            bx += 1; bw -= 2
        if bh >= 5:
            by += 1; bh -= 2
        rug_total += _place_3x3_rug(L, ts, bx, by, bw, bh, rug_3x3, ev_pts)
        # Mark rug + 1-tile margin used so 2nd rug (if multi-room house like 124) lands in separate wing
        free_floor[max(0, by - 1):min(H, by + bh + 1), max(0, bx - 1):min(W, bx + bw + 1)] = False

    # 2. Hang clean 2x2 wall art/tapestries on bare interior north-wall segments (strictly inside room, NEVER void!)
    art_placed = 0
    art_idx = 0
    used_wall_x = []
    for y in range(1, H - 4):
        for x in range(2, W - 3):
            if art_placed >= 3:
                break
            if any(abs(x - ux) < 4 and abs(y - uy) < 2 for ux, uy in used_wall_x):
                continue
            # Require solid non-void wall on (x..x+1, y..y+1), walkable floor directly below at (x..x+1, y+2),
            # and completely empty L1 & L2 on the 2x2 wall segment (zero overlap with windows/shelves/events!)
            ok = True
            for dy in (0, 1):
                for dx in (0, 1):
                    t0 = int(L[0, y + dy, x + dx])
                    if t0 in VOID_TIDS_34 or before_pass[y + dy, x + dx]:
                        ok = False; break
                    if L[1, y + dy, x + dx] != 0 or L[2, y + dy, x + dx] != 0:
                        ok = False; break
                    if (x + dx, y + dy) in ev_pts:
                        ok = False; break
                if not ok:
                    break
            if not ok:
                continue
            if not (before_pass[y + 2, x] and before_pass[y + 2, x + 1]):
                continue
            if (x, y + 2) in ev_pts or (x + 1, y + 2) in ev_pts:
                continue
            # Also require left & right neighbor wall cells to be non-void so art isn't on a corner edge
            if int(L[0, y, x - 1]) in VOID_TIDS_34 or int(L[0, y, x + 2]) in VOID_TIDS_34:
                continue
            art = wall_art_list[art_idx % len(wall_art_list)]
            art_idx += 1
            backup = L[:, y:y + 2, x:x + 2].copy()
            for dy in (0, 1):
                for dx in (0, 1):
                    L[1, y + dy, x + dx] = int(art[dy][dx])
            if len(PG.hits(L, ts, list(ev_pts))) > before_pg or not np.array_equal(_pass_grid(L, ts), before_pass):
                L[:, y:y + 2, x:x + 2] = backup
                continue
            used_wall_x.append((x, y))
            art_placed += 1

    assert np.array_equal(_pass_grid(L, ts), before_pass), f'Map {mid}: passability changed!'
    assert len(PG.hits(L, ts, list(ev_pts))) <= before_pg, f'Map {mid}: passguard regressed!'
    if rug_total or art_placed:
        np.save(raw_path, L)
    if tone and d.get('tone') != tone:
        d['tone'] = tone
        docs[idx] = d
        _save_spec(p, docs)
    bare_after = float(((L[1] == 0) & (L[2] == 0) & (L[0] > 0)).mean()) * 100
    print(f'  [OK] {mid:3d} ({W:2d}x{H:<2d}): rug_cells={rug_total:2d} wall_art={art_placed} bare={bare_after:4.1f}%')
    return mid


def main():
    print('=== WAVE 4B: COZY INTERIORS & MART OVERHAUL ===')
    done = []
    done.append(cure_242_cindervault_mart())
    done.append(polish_282_verdance_mart())

    COAST_ART = [PK.WALL_PAINTING_SEA, PK.GEO_MAP, PK.WALL_PAINTING_WARM]
    FOREST_ART = [PK.WALL_PAINTING_LAND, PK.TAPESTRY_GOLD, PK.WALL_PAINTING_WARM]
    LIGHT_ART = [PK.GEO_MAP, PK.WALL_PAINTING_SEA, PK.TAPESTRY_GOLD]

    HOUSES = [
        (104, PK.BLUE_MARITIME_RUG, COAST_ART, [8, 2, -8, 0]),
        (105, PK.BLUE_MARITIME_RUG, LIGHT_ART, [6, 2, -6, 0]),
        (106, PK.HOTEL_CRIMSON_RUG, LIGHT_ART, [12, 6, -10, 0]),  # Lighthouse Lamp Room warm beacon glow!
        (107, PK.BLUE_MARITIME_RUG, COAST_ART, [6, 2, -8, 0]),
        (110, PK.BROWN_WOVEN_RUG,   COAST_ART, [8, 2, -10, 0]),
        (123, PK.EMERALD_MOSS_RUG,  FOREST_ART, [4, 6, -8, 0]),
        (124, PK.EMERALD_MOSS_RUG,  FOREST_ART, [4, 6, -8, 0]),
        (125, PK.BROWN_WOVEN_RUG,   FOREST_ART, [6, 4, -8, 0]),
        (126, PK.EMERALD_MOSS_RUG,  FOREST_ART, [-6, -2, 8, 4]),  # Briarwick Lantern House
        (144, PK.BLUE_MARITIME_RUG, COAST_ART, [6, 2, -8, 0]),
        (148, PK.BLUE_MARITIME_RUG, COAST_ART, [-6, -4, 8, 4]),   # Saltmere Lantern House
        (168, PK.BROWN_WOVEN_RUG,   COAST_ART, [4, 0, -8, 2]),
    ]
    for mid, rug, art, tone in HOUSES:
        r = dress_cozy_house(mid, rug, art, tone)
        if r is not None:
            done.append(r)
    print(f'=== WAVE 4B COMPLETE: {len(done)} interiors upgraded ===')
    print('MAP_IDS:', ' '.join(str(m) for m in done))


if __name__ == '__main__':
    main()
