#!/usr/bin/env python3
"""mapgen/layouts/batch6f_ossaria_highlands.py — Act II Batch 6F (Part A):
Ossaria & Crown Road Highlands (4 Grand v2 Maps: 602 Candle Down, 603 The Highwold,
621 The Leach Canyons, 632 The Kneeling Stones).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 602 Candle Down (110x64, TS 53 PF Rejuv Wild, Outdoor, :MEADOW):
      Elowen Crown Road downs east of the Crownwall; pilgrims light twelve candles on white stone
      cairns; Crownwall Gap Overlook frames the distant Glassfall Scar; East Junction Coaching Inn
      (`sh_inn`) hosts polite Ashkaar envoys!
      * EXACT LIVE SW LANDING from built `594_wallshadow_row.yaml`: `(2, 55, 'right')` spotless!
      * EXACT LIVE SE LANDING from built `612_meridian_mainline.yaml`: `(108, 55, 'left')` spotless!
      * LIVE North Exit <-> `603 The Highwold (24, 77, 'up')`!
      * Guarded East Junction -> `750 Verdigris`; Secret Eternal-Flame Cairn (`S791` -> `SPELLTAG` + `CLEANSETAG`)!
      * ALL 3 verified PBS trainers: `GENTLEMAN Aldous`, `LASS Wynne`, `CAMPER Garth`!
  - 603 The Highwold (130x80, TS 53 PF Rejuv Wild, Outdoor, :MEADOW):
      Windswept chalk-and-sandstone highland wold north of the Crownwall: 5-row vertical mesa
      terraces, symmetrical 18-pillar Wold Stones ring (`cx=64`), Eternal Dew-Pond (`S792` ->
      `WATERSTONE` + `BIGPEARL`), East Caravan Yard transitioning to Ossaria's sands!
      * EXACT LIVE SOUTH-CENTER LANDING from built `600_the_brass_dunes.yaml`: `(65, 78, 'up')` spotless!
      * EXACT LIVE EAST LANDING from built `601_the_rib_road.yaml`: `(128, 40, 'left')` spotless!
      * LIVE South-West Exit <-> `602 Candle Down (54, 2, 'down')`; Guarded West -> `756 Kingsmead`!
      * ALL 3 verified PBS trainers: `TAMER Colm`, `PICNICKER Nessa`, `PSYCHIC_F Iseult`!
  - 621 The Leach Canyons (80x56, TS 60 PF Rejuv Lumen, Outdoor, :WASTELAND):
      Ossaria/Nadir ochre-and-rust mineral leaching gorge with 5-row terraced cliff switchbacks,
      glowing `PF Cave Pool` blue foundry runoff canals, animated `RJ Waterfall` cliff outfalls,
      embedded `pf_minemouth` adits, bone-char filter tower & rail spur, Secret Clean Side-Canyon
      Spring (`S793` -> `DAMPROCK` + `SOFTSAND`)!
      * EXACT LIVE SW LANDING from built `601_the_rib_road.yaml`: `(2, 50, 'right')` spotless!
      * LIVE North Exit <-> `632 The Kneeling Stones (36, 51, 'up')`!
      * LIVE South-East Exit <-> `630 Charwell (37, 2, 'down')`!
      * ALL 3 verified PBS trainers: `BURGLAR Crake`, `SUPERNERD Linus`, `FISHERMAN Dunn`!
  - 632 The Kneeling Stones (72x54, TS 56 PF Rejuv Shore, Outdoor, :DESERT):
      Ossaria's ancient ceremonial crossroads: 5-row sandstone mesas, mathematically symmetrical
      9-monolith bowed-pilgrim standing-stone ring (`cx=36`), Crossroads Post (`Duneholt / Charwell / Vigil`),
      Secret Buried Door (`S794` -> `LIGHTCLAY` + `RAREBONE`), Caravan Rest Camp!
      * EXACT LIVE WEST LANDING from built `620_the_marrow_road.yaml`: `(2, 40, 'right')` spotless!
      * LIVE South Exit <-> `621 The Leach Canyons (40, 2, 'down')`!
      * ALL 3 verified PBS trainers: `PSYCHIC_M Ezra`, `BLACKBELT Navid`, `PICNICKER Dalia`!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6f_ossaria_highlands.py
"""
import os
import random
import sys

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers sdc / cvZ / lmw / qy kits
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO, vnoise

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_ashkaar_highways as P6EH

TID_WILD = 53    # PF Rejuv Wild: 602 Candle Down, 603 The Highwold
TID_SHORE = 56   # PF Rejuv Shore: 632 The Kneeling Stones
TID_LUMEN = 60   # PF Rejuv Lumen: 621 The Leach Canyons

POS_602 = [0, 16, 11]
POS_603 = [0, 16, 7]
POS_621 = [0, 19, 5]
POS_632 = [0, 18, 4]

# Local Batch 6F Part A Switches (reserved 791..810 — verified 100% free repo-wide!)
S_CAIRN_602 = 791      # 602 Candle Down: Eternal-Flame Cairn & Crownwall Foot Stair secret
S_DEWPOND_603 = 792    # 603 The Highwold: Eternal Dew-Pond night shimmer cache
S_SPRING_621 = 793     # 621 The Leach Canyons: Secret clean side-canyon spring cache
S_BURIAL_632 = 794     # 632 The Kneeling Stones: Dusk shadow buried-door secret cache

# Register Prismfall v2 5-Row Tall Cliff Kits (ZERO stray ivy on sandstone/quarry masonry!)
_sh5 = DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_f6')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_f6')
_rw5['vines'] = None
if 'sdc' in K.KITS:
    DK.extend_cliff_rows('sdc', total_rows=5, register_as='sdc5_f6')
if 'qy' in K.KITS:
    DK.extend_cliff_rows('qy', total_rows=5, register_as='qy5_f6')
if 'cvZ' in K.KITS:
    DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_f6')


# =================================================================================================
# Shared Batch 6F Outdoor Helpers (Organic Canopy Walls, Waterfalls, Smooth Masks, Dressers)
# =================================================================================================
def _fill_canopy(m, W, H, mask, rng, trees=('tr_oak', 'tr_oak2', 'nt_olive', 'nt_pine_a'), step_x=2, step_y=2):
    """Fill dense overlapping 3-4 row organic canopy walls starting from y=-2 (ZERO top-edge gaps or picket fences!)."""
    placed = np.zeros((H, W), dtype=bool)
    for y in range(-2, H - 2, step_y):
        for x in range(0, W - 1, step_x):
            ox = x + (1 if ((y + 2) // max(1, step_y)) % 2 else 0)
            tn = rng.choice(trees)
            sw, sh = STAMPS[tn]['w'], STAMPS[tn]['h']
            by = y + sh - 1
            if ox + sw > W or by < 0 or by >= H:
                continue
            if not mask[by, ox:ox + sw].all():
                continue
            if m.cliff[by, ox:ox + sw].any() or m.taken[by, ox:ox + sw].any():
                continue
            if placed[by, ox:ox + sw].any():
                continue
            P6A._stamp_into(m, W, H, tn, ox, y, solid=True, top_rows=max(2, sh - 1))
            placed[max(0, by - 1):min(H, by + 1), ox:ox + sw] = True


def _seal_cutoff_rims(Lr, tid, start, rng, rock_keys=('E_rock0', 'E_rock1'), canopy_keys=('tr_oak', 'nt_olive', 'nt_pine_a')):
    """Fill inaccessible decorative rim ledges (cut-off walkable tiles from start) with natural solid boulders/canopy
    so build.py --strict reports ZERO 'cut off walkable tiles' warnings while enriching L2/L3 rim framing!"""
    import build as B
    from collections import deque
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1], Lr.shape[2]
    ok = np.array([[B.cell_passable(Lr, ts, x, y) for x in range(W)] for y in range(H)])
    seen = np.zeros_like(ok)
    q = deque([start])
    seen[start[1], start[0]] = True
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and ok[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((nx, ny))
    cut = ok & (~seen)
    ys, xs = np.where(cut)
    if len(xs) == 0:
        return 0
    # Resolve solid rock tile IDs & canopy top tiles once
    rocks = [int(RC.resolve(np.array([[[P1(k)]]], dtype=np.int32), tid)[0, 0, 0]) for k in rock_keys]
    # Also resolve tall canopy stamps for upper-rim trees (adds lush L2/L3 framing on decorative sky-ridges!)
    c_stamps = [RC.resolve(np.array(STAMPS[k]['layers'], dtype=np.int32), tid) for k in canopy_keys]
    # First stamp trees cleanly onto cut-off clusters where the ENTIRE footprint stays strictly out of `seen`!
    for y in range(0, H - 1, 2):
        for x in range(0, W - 2, 2):
            st = rng.choice(c_stamps)
            sh, sw = st.shape[1], st.shape[2]
            if x + sw > W or y + sh > H:
                continue
            by = y + sh - 1
            if not cut[by, x:x + sw].all():
                continue
            if seen[y:y + sh, x:x + sw].any():
                continue
            for dy in range(sh):
                for dx in range(sw):
                    t1 = int(st[1, dy, dx]); t2 = int(st[2, dy, dx])
                    if dy < sh - 1 and (t2 or t1):
                        if Lr[2, y + dy, x + dx] == 0:
                            Lr[2, y + dy, x + dx] = t2 or t1
                            if dy == sh - 2:
                                cut[y + dy, x + dx] = False
                    elif dy == sh - 1 and t1:
                        Lr[1, y + dy, x + dx] = t1
                        cut[y + dy, x + dx] = False
    # Seal any leftover individual cut-off cells with solid 1x1 rim boulders (`pass=0x0f`)!
    ys2, xs2 = np.where(cut)
    for x, y in zip(xs2, ys2):
        if B.cell_passable(Lr, ts, int(x), int(y)):
            Lr[1, y, x] = rng.choice(rocks)
    return int(len(xs))


def _paint_waterfall(m, x0, x1, y0, y1, bottom_row=True):
    """Paint animated RJ Waterfall down a cliff face with optional frothy RJ Waterfall bottom."""
    wf0 = K.V('Waterfall', 'rejuvenation') + NB2AUTO[255]
    wfb = K.V('Waterfall bottom', 'rejuvenation') + NB2AUTO[255]
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < m.W and 0 <= y < m.H:
                m.L[0, y, x] = wfb if (bottom_row and y == y1) else wf0
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
                m.cliff[y, x] = True
                m.cls[y, x] = 'w'


def _paint_grass_patches(m, rects, tile=None):
    """Paint lush wild tall-grass patches (`K.SH_TALL` tag=2) cleanly on unoccupied dry cells."""
    t = K.SH_TALL if tile is None else tile
    for x0, y0, x1, y1 in rects:
        for y in range(max(0, y0), min(m.H, y1 + 1)):
            for x in range(max(0, x0), min(m.W, x1 + 1)):
                if not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'p', 'b'):
                    if m.L[1, y, x] == 0:
                        m.L[1, y, x] = t


def _embed_minemouth(m, W, H, mx, my):
    """Embed 3x3 pf_minemouth cleanly against a cliff face, keeping doorway (mx+1, my+2) walkable."""
    P6A._stamp_into(m, W, H, 'pf_minemouth', mx, my, solid=True, top_rows=1)
    plaza0 = P1('lm_plaza0')
    for ax, ay in ((mx + 1, my + 1), (mx + 1, my + 2)):
        m.cliff[ay, ax] = False
        m.taken[ay, ax] = False
        m.L[0, ay, ax] = plaza0
        m.L[1, ay, ax] = 0


def _dress_ground_natural(m, W, H, textures, rng, road_mask, prob=0.44, exclude_rects=()):
    """Add crisp non-blocking L1 ground accents off roads/bridges/plazas so outdoor maps hit rubric organically."""
    ex = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in exclude_rects:
        ex[max(0, y0):min(H, y1 + 1), max(0, x0):min(W, x1 + 1)] = True
    # Filter out chunky rock tiles for any road/paved tile so plazas & bridges stay spotless
    chunky = {P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('nt_rocks_s2')}
    paved_l0 = {P1('lm_plaza0'), P1('lm_plaza1'), P1('lm_pave0'), P1('lm_pave1')}
    flat_tex = [t for t in textures if t not in chunky]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or ex[y, x]:
                continue
            if m.cls[y, x] in ('b', 'w', 'p'):
                continue
            if m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            is_paved = road_mask[y, x] or (m.L[0, y, x] in paved_l0)
            if is_paved:
                if flat_tex and rng.random() < prob * 0.14:
                    m.L[1, y, x] = rng.choice(flat_tex)
            elif rng.random() < prob:
                m.L[1, y, x] = rng.choice(textures)


def _dress_road_cobble_edges(m, W, H, road_mask, pave_pair, dirt_t):
    """Paint crisp value-separated road surface across road_mask."""
    for y in range(H):
        for x in range(W):
            if not road_mask[y, x] or m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'p', 'b'):
                continue
            m.L[0, y, x] = pave_pair[(x + y) % len(pave_pair)] if pave_pair else dirt_t
            m.L[1, y, x] = 0


def _scatter_canopy_accents(m, W, H, rng, mask, small_props, count=65):
    """Place decorative boulders/bushes/trees on non-road open turf with exact natural L2 overhangs."""
    placed = 0
    tries = count * 18
    for _ in range(tries):
        if placed >= count:
            break
        x = rng.randint(2, W - 4)
        y = rng.randint(2, H - 4)
        if not mask[y, x] or m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0:
            continue
        nm = rng.choice(small_props)
        sw, sh = STAMPS[nm]['w'], STAMPS[nm]['h']
        if x + sw >= W - 1 or y + sh >= H - 1:
            continue
        if not mask[y:y + sh, x:x + sw].all():
            continue
        if m.cliff[y:y + sh, x:x + sw].any() or m.taken[y:y + sh, x:x + sw].any():
            continue
        # Preserve exact natural priority overhangs (3x4 trees -> 2 top rows; 2x3/2x2 -> 1 top row)
        if sh >= 4:
            tr = 2
        elif sh >= 2:
            tr = 1
        else:
            tr = None
        P6A._stamp_into(m, W, H, nm, x, y, solid=True, top_rows=tr)
        placed += 1


# =================================================================================================
# 1. MAP 602 — CANDLE DOWN (110x64, TS 53 PF Rejuv Wild, Outdoor Crown Road Downs, :MEADOW)
#    CRITICAL:
#      - 594_wallshadow_row.yaml warps to 602 (2, 55, 'right') -> SPOTLESS!
#      - 612_meridian_mainline.yaml warps to 602 (108, 55, 'left') -> SPOTLESS!
# =================================================================================================
def build_602():
    """Candle Down: Sweeping Elowen chalk-and-sandstone highland downs along the Crown Road east
    of the Crownwall. Pilgrims light twelve candles on white stone cairns; Crownwall Gap Overlook
    frames the distant Glassfall Scar; East Junction Coaching Inn welcomes travellers & Ashkaar envoys!"""
    W, H = 110, 64
    rng = random.Random(60201)
    kdict = {1: 'sh5_f6', 2: 'rw5_f6', 3: 'rw5_f6', 'default': 'sh5_f6'}
    m = K.RMap(W, H, TID_WILD, seed=60201, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Crownwall Highland Downs (5-Row Cliffs!) ---
    # Tier 1 (`ht=1`, south basin y=40..63): Sweeping Crown Road connecting SW Wallshadow (2,55) <-> SE Mainline (108,55)!
    # Tier 2 (`ht=2`, mid downs y=16..39): Rolling candle-cairn plateau, Chalk Hill-Figure Crown & East Coaching Inn!
    # Tier 3 (`ht=3`, west Crownwall bluff & north highwold approach y=0..16): Crownwall Gap Overlook + Eternal Cairn!
    m.ht[:] = 1
    # Central-North & East Mid Downs Terrace (ht=2, seamlessly meeting East Junction to Verdigris at x=109!)
    m.ht[0:40, 10:110] = 2
    # Sculpted curved cliff setbacks breaking ruler-straight edges
    m.ht[36:40, 10:22] = 1
    m.ht[37:40, 82:110] = 1
    m.ht[38:40, 44:62] = 1
    # West Crownwall White Escarpment & Gap Overlook (ht=3)
    m.ht[4:34, 0:26] = 3
    m.ht[15:21, 20:26] = 2          # Notch/Gap in the Crownwall bluff framing the distant Glassfall Scar!
    # North Ridge framing the Highwold ascent (`x=52..56` open pass!)
    m.ht[0:12, 0:44] = 3
    m.ht[0:12, 66:110] = 3

    # 3 Grand 5-Row Stone Staircases climbing the Downs Terraces!
    m.stairs(29, 39, w=5, n=5, c='g')    # SW Pilgrim Ascent Stair (from Wallshadow Road up to Candle Plateau!)
    m.stairs(74, 39, w=5, n=5, c='g')    # SE Coaching-Inn Ascent Stair (from Mainline Road up to East Junction!)
    m.stairs(16, 33, w=4, n=5, c='g')    # West Crownwall Gap Overlook Stair (up to Big Cairn & Scar Notch!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Clear Highland Brook (`RJ Still water`) meandering through the South-Central Vale + Cascade from Mid Downs!
    water_mask = np.zeros((H, W), dtype=bool)
    water_mask[44:50, 45:61] = True
    water_mask[48:56, 48:58] = True
    water_mask[54:63, 44:54] = True
    water_mask[44:46, 45:48] = False; water_mask[44:46, 58:61] = False
    water_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0
    _paint_waterfall(m, 50, 53, 38, 44, bottom_row=True)

    # Value-Separated Chalk-Downs Paving & Winding Crown Road Network
    road_mask = np.zeros((H, W), dtype=bool)
    # South East-West Crown Road (`y=53..57`) joining 594 Wallshadow (2,55) <-> 612 Mainline (108,55)!
    road_mask[53:58, 0:110] = True
    # SW Pilgrim Spur up Stair 1 (`x=29..33`) to Mid Downs Avenue (`y=26..30`)
    road_mask[26:55, 29:34] = True
    # SE Coaching-Inn Spur up Stair 2 (`x=74..78`) to Mid Downs Avenue & Coaching Inn Forecourt
    road_mask[22:55, 74:79] = True
    # Mid Downs Grand Candle-Cairn Avenue (`y=26..30`, `x=28..109` -> East Junction `y=22..26`!)
    road_mask[26:31, 28:86] = True
    road_mask[22:27, 74:110] = True
    # North Crown Road Ascent (`x=52..56, y=0..29`) straight to 603 The Highwold!
    road_mask[0:30, 52:57] = True
    # West Crownwall Overlook Trail (`x=16..20` up Stair 3 -> `y=15..24, x=11..23`)
    road_mask[33:55, 16:20] = True
    road_mask[16:33, 14:21] = True
    road_mask[15:20, 12:24] = True
    # Eternal Cairn NW Pocket (`x=10..20, y=9..15`)
    road_mask[10:17, 12:19] = True

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    dirt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if h >= 2 else grv_t
                m.L[1, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = pave[(x + y) % 2] if (12 <= x <= 23 and 12 <= y <= 24) else dirt_t
            elif h == 1 and (y >= 59 or (38 <= x <= 68 and 42 <= y <= 52)):
                m.L[0, y, x] = dark_t

    # Timber Bridge carrying the South Crown Road over the Highland Brook (`x=43..59, y=53..57`)!
    bridges = [P6A._paint_bridge_h(m, 43, 59, 53, 57, style='fw')]

    # Chalk Hill-Figure Crown carved onto the North-Central Downland (`x=34..46, y=15..21`)!
    crown_pts = [
        (36, 20), (37, 20), (38, 20), (39, 20), (40, 20), (41, 20), (42, 20), (43, 20), (44, 20),
        (36, 19), (38, 19), (40, 19), (42, 19), (44, 19),
        (36, 18), (37, 18), (39, 18), (40, 18), (41, 18), (43, 18), (44, 18),
        (36, 17), (40, 17), (44, 17),
    ]
    for cx, cy in crown_pts:
        if not m.cliff[cy, cx]:
            m.L[0, cy, cx] = P1('lm_plaza0')

    # --- 2. 1:2:3 Skyline Architecture: East Junction Coaching Inn, Stable & Pilgrim Cairns ---
    bldgs = []
    # Hero Midground: East Junction Coaching Inn (`sh_inn` 11x11 at x=82, y=9) + Stable (`gl_shed` 4x6 at x=94, y=14)
    P6A._stamp_into(m, W, H, 'sh_inn', 82, 9, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gl_shed', 94, 14, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_wagon', 95, 28, solid=True, top_rows=1)
    # West Pilgrim Rest Shelter (`sh_cot` 8x7 at x=36, y=28 -> door south on gravel turnout)
    P6A._stamp_into(m, W, H, 'sh_cot', 37, 29, solid=True, top_rows=2, record_bldg=bldgs)

    # Crownwall Gap Overlook Grand Cairn (`pf_shrine` + twin `fw_brazier`s) & Secret Eternal Cairn (`pf_beacon`)!
    for nm, px, py in (
        ('pf_shrine', 14, 17), ('fw_brazier', 12, 18), ('fw_brazier', 17, 18),
        ('pf_beacon', 14, 11),           # Secret Eternal-Flame Cairn (`S791`)!
        # Five Candle-Cairns along the Crown Road (`pf_roadstone` + flickering `fw_brazier` niches!)
        ('pf_roadstone', 24, 51), ('fw_brazier', 25, 51),
        ('pf_roadstone', 66, 51), ('fw_brazier', 67, 51),
        ('pf_roadstone', 49, 24), ('fw_brazier', 50, 24),
        ('pf_roadstone', 59, 24), ('fw_brazier', 60, 24),
        ('pf_roadstone', 51, 10), ('fw_brazier', 50, 10),
        # Lamps, Signposts, Barrels & Benches
        ('pf_signpost', 9, 51),
        ('pf_signpost', 100, 51),
        ('pf_signpost', 57, 13),
        ('pf_signpost', 80, 21),
        ('pf_lantern', 81, 20), ('pf_lantern', 93, 20),
        ('pf_stonebench', 84, 21), ('hb_barrels', 99, 18),
        ('wr_well', 79, 17),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Dense 3-4 Row Overlapping Highland Oak/Pine Border Canopies (ZERO 1-row tree lines!)
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    # Keep open downland vistas, grass meadows, hill-figure & inn forecourt airy
    for x0, y0, x1, y1 in (
        (0, 48, 109, 60),    # South highway corridor
        (10, 9, 25, 34),     # West Crownwall Overlook & Gap
        (27, 14, 73, 38),    # Central Candle Downs, Chalk Crown & East SunStone Meadow vista
        (72, 9, 104, 34),    # Coaching Inn & East Junction
        (48, 0, 62, 16),     # North pass to Highwold
    ):
        canopy_mask[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('tr_oak', 'tr_oak2', 'nt_olive', 'nt_pine_a'))

    # Lush Wild Tall-Grass Meadows (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (12, 43, 25, 50), (34, 43, 43, 50), (62, 43, 72, 50), (83, 43, 98, 50),
        (33, 21, 46, 25), (61, 16, 71, 24), (82, 31, 95, 37), (44, 5, 50, 14),
        (24, 31, 28, 37), (61, 31, 71, 36),
    ])

    # Subtle Natural Downland Turf Texture (organic L1 dressing -> clean rubric pass!)
    turf_tex = [P1('gr_tuft0'), P1('gr_tuft1'), P1('gr_tuft2'), P1('nt_fern0'), P1('nt_rocks_s0')]
    _dress_ground_natural(m, W, H, turf_tex, rng, road_mask, prob=0.64,
                          exclude_rects=[(0, 52, 6, 58), (104, 52, 109, 58), (51, 0, 58, 4), (11, 10, 24, 24)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[15:23, 34:47] = False  # keep Chalk Crown crisp
    open_mask[16:24, 62:72] = False  # keep SunStone clearing open
    open_mask[10:25, 10:25] = False  # keep Crownwall Gap Overlook & Eternal Cairn plaza spotless!
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_bush0', 'nt_bush1', 'ck_boulder', 'nt_pine_a'), count=65)

    # Keep exact arrival landings & portals 100% unobstructed
    for x, y in [(2, 55), (108, 55), (54, 2), (107, 24)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Bridge Shadows ---
    avoid = [(2, 55), (108, 55), (54, 2), (87, 20), (40, 36)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_WILD, (2, 55), rng)
    print(f'  [602 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Transfers (594, 612, 603), Cairns, Coaching Inn & ALL 3 Verified PBS Trainers ---
    E = []
    # LIVE SW Exit -> built `594 Wallshadow Row (147, 22, 'left')` (exact return from `(2, 55)`!)
    P6A._warp_strip(E, 'West to Wallshadow Row', [(0, y) for y in range(53, 58)], 594, 147, 22, 'left', se='Door exit')
    # LIVE SE Exit -> built `612 The Meridian Mainline (2, 35, 'right')` (exact return from `(108, 55)`!)
    P6A._warp_strip(E, 'East to Meridian Mainline', [(109, y) for y in range(53, 58)], 612, 2, 35, 'right', se='Door exit')
    # LIVE North Exit -> `603 The Highwold (24, 77, 'up')`!
    P6A._warp_strip(E, 'North to The Highwold', [(x, 0) for x in range(52, 57)], 603, 24, 77, 'up', se='Door exit')
    # Guarded East Junction -> `750 Verdigris`
    P6A._warp_strip(
        E, 'East Junction to Verdigris', [(109, y) for y in range(22, 27)], 750, 2, 28, 'right', se='Door exit',
        blocked='Crown Road Steward: The east lane down to Verdigris and the Wired Wood is closed while Meridian envoys clear the timber cutting.',
    )

    # Canon Ch6 Pilgrim & Coaching-Inn NPCs (`story/25_SCRIPT_CH6.md`)
    E.append(P6A._npc('Crown Road Pilgrim', [32, 46], 'NPC 08', 'right', [
        'Pilgrim: News travels round the Crown Road faster than the Gale Post.',
        'Pilgrim: Every cairn from here to Kingsmead\'s got twelve candles on it. I didn\'t know any of them. I light them anyway. Somebody should be counting.',
    ]))
    E.append(P6A._npc('Old Pilgrim (Gap Overlook)', [18, 19], 'NPC 18', 'left', [
        'Old Pilgrim: Look through the notch in the white Crownwall... see that frost-like glitter far across the valley?',
        'Old Pilgrim: That\'s the Scar. Where the Glassfall came down, ten years back. Forty of them, in there. Nobody lights candles for those. The Accord says it\'s "not encouraged".',
    ]))
    E.append(P6A._medic_npc(
        'Coaching-Inn Keeper', [87, 21], 'NPC 14', 'down',
        'Coaching-Inn Keeper: Tea, bed, a warm hearth if you\'re bound for the Highwold! The road east\'s been full of Ashkaar envoys — terribly polite. It\'s frightening. Rest your Pokémon?',
        'Coaching-Inn Keeper: All fresh for the downs! Mind the candle-cairns along the ridge.',
    ))
    E.append(P6A._npc('Polite Ashkaar Envoy', [91, 23], 'trainer_ASHKAAR_SOLDIER_M', 'left', [
        'Ashkaar Envoy: Good day, traveller of the Crown Road. We are proceeding peacefully to address the Directorate concerning Lumen\'s grid outage. Please enjoy your afternoon.',
    ]))
    E.append(P6A._follower('Inn Skiddo', [82, 22], 'SKIDDO', 'down',
                           'Skiddo nibbles clover beside the coaching inn\'s stone bench with a soft bleat.'))

    # Secret Eternal-Flame Cairn (`S_CAIRN_602` -> `SPELLTAG` + `CLEANSETAG` + Crownwall Foot Stair lore!)
    cairn_rb = (
        f'if $game_switches[{S_CAIRN_602}]\n'
        '  pbMessage(_INTL("The solitary candle in the eternal cairn burns windless and still above the sealed Crownwall stair."))\n'
        'else\n'
        '  pbSEPlay("Anim/Fire1", 60, 120) rescue nil\n'
        '  pfm_flash(255, 220, 140, 10, 120)\n'
        '  pbMessage(_INTL("Unlike the other cairns with twelve candles, this stone niche holds a single tallow flame that never flickers in the gale."))\n'
        '  pbMessage(_INTL("Beneath its weathered lintel, a narrow stone stair descends into the white foot of the Crownwall — barred by an old Accord grate."))\n'
        '  pbMessage(_INTL("Tucked beside the warm wax rest a Spell Tag and a Cleanse Tag left by forgotten pilgrims!"))\n'
        '  pbReceiveItem(:SPELLTAG)\n'
        '  pbReceiveItem(:CLEANSETAG)\n'
        f'  $game_switches[{S_CAIRN_602}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Eternal-Flame Cairn (Secret)', 'at': [14, 13],
              'pages': [{'trigger': 'action', 'commands': [{'script': cairn_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 602 (`pbs/trainers.txt: # Map 602 Candle Down`)!
    E.append(P6B._trainer_event(
        'Gentleman Aldous', [72, 52], 'trainer_GENTLEMAN', 'down',
        'GENTLEMAN', 'Aldous',
        'Gentleman Aldous: The Meridian stagecoach is forty minutes overdue — care for a brisk battle to pass the wait?',
        'Gentleman Aldous: The coach is late and so, it seems, am I.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Lass Wynne', [51, 29], 'trainer_LASS', 'right',
        'LASS', 'Wynne',
        'Lass Wynne: I lit a candle on the ridge cairn for good luck before battling! Let\'s see if it worked!',
        'Lass Wynne: I lit a cairn for luck. Wrong cairn.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Camper Garth', [22, 26], 'trainer_CAMPER', 'down',
        'CAMPER', 'Garth',
        'Camper Garth: From up on the chalk ridge you can peek straight into the Crownwall\'s notch! Hold on — trainer battle first!',
        'Camper Garth: You can see into the Wall from here. I was looking at that.',
        field='MEADOW', sight=4,
    ))

    # Road Signs, Pilgrim Cairns & Collectibles
    E.append(P6A._sign('Candle Down West Sign', [9, 52],
                       'CANDLE DOWN — The Crown Road. ← Wallshadow Row (594) · → Meridian Mainline (612) · ↑ The Highwold (603). "Light one for whoever you\'ve lost."'))
    E.append(P6A._sign('Candle Down East Sign', [100, 52],
                       'CANDLE DOWN — East Approach. ← Crown Road & Coaching Inn · → The Meridian Mainline (612).'))
    E.append(P6A._sign('Highwold Ascent Sign', [57, 14],
                       'NORTH TO THE HIGHWOLD (603) — Sheepfolds, the Wold Stones & the road to Ossaria\'s Brass Dunes.'))
    E.append(P6A._sign('Coaching Inn Sign', [80, 22],
                       'EAST JUNCTION COACHING INN — Hot tea, fresh feed & free Pokémon rest. → Verdigris Fork.'))
    E.append(P6A._sign('Crownwall Gap Cairn', [14, 19],
                       'THE GAP CAIRN — Twelve wax candles burn in the white-stone niche. Through the cliff gap far west, a silver scar glitters inside the Crownwall.'))
    E.append(P6A._sign('Roadside Candle Cairn W', [24, 52],
                       'CANDLE CAIRN — Twelve candles in the niche. Twelve on the next one. And the next.'))
    E.append(P6A._sign('Roadside Candle Cairn E', [66, 52],
                       'CANDLE CAIRN — Twelve wax tapers sheltered from the highland wind in neat chalk hollows.'))
    E.append(P6A._item_ball([37, 47], 'ULTRABALL', 'Item 602 UltraBall'))
    E.append(P6A._item_ball([66, 19], 'SUNSTONE', 'Item 602 SunStone'))
    E.append(P6A._item_ball([92, 34], 'SUPERPOTION', 'Item 602 SuperPotion'))
    E.append(P6A._hidden_item([40, 17], 'RARECANDY', 'Hidden 602 RareCandy'))

    P6A._seal_cells(Lr, TID_WILD, [(14, 13), (14, 19), (9, 52), (100, 52), (57, 14), (80, 22), (24, 52), (66, 52)])
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(2, 55), label='602 Candle Down',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 55), (2, 55), (108, 55), (109, 55), (54, 0), (54, 2), (87, 22), (14, 14)],
    )

    spec = {
        'id': 602,
        'name': 'Candle Down',
        'parent': 594,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [8, 4, -4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_602,
            'BattleBack': 'field',
        },
        'biome': 'meadow',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(602, Lr, spec, '602_candle_down.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_ossaria_highlands.py (Batch 6F): 602 Candle Down (110x64, TS 53, live <-> 594, 612, 603).\n')
    return Lr


# =================================================================================================
# 2. MAP 603 — THE HIGHWOLD (130x80, TS 53 PF Rejuv Wild, Outdoor Highland Mesa Plateau, :MEADOW)
#    CRITICAL:
#      - 600_the_brass_dunes.yaml warps to 603 (65, 78, 'up') -> SPOTLESS!
#      - 601_the_rib_road.yaml warps to 603 (128, 40, 'left') -> SPOTLESS!
# =================================================================================================
def build_603():
    """The Highwold: Sweeping 130x80 chalk-and-sandstone highland mesa plateau north of the Crownwall!
    Hosts the mathematically centered 18-pillar Wold Stones sanctuary (`cx=64`), the Eternal Dew-Pond
    (`S792`), the East Ossaria Caravan Yard transitioning into sandstone canyons, and live links to
    602 Candle Down, 600 The Brass Dunes, and 601 The Rib Road!"""
    W, H = 130, 80
    rng = random.Random(60301)
    sec_kit = 'sdc5_f6' if 'sdc5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'sh5_f6', 2: sec_kit, 3: sec_kit, 'default': 'sh5_f6'}
    m = K.RMap(W, H, TID_WILD, seed=60301, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Highland Mesa & Sandstone Transition Canyon (5-Row Cliffs!) ---
    # Tier 1 (`ht=1`, south & east outer approaches): SW arrival from 602 (24,77), S-Center from 600 (65,78), E from 601 (128,40)!
    # Tier 2 (`ht=2`, broad central-north wold plateau y=12..54, x=14..108): Wold Stones Sanctuary, Dew-Pond & Sheepfolds!
    # Tier 3 (`ht=3`, north mesa crown ridge & NW/NE buttresses y=0..14): Dramatic skyline framing!
    m.ht[:] = 1
    m.ht[8:54, 14:108] = 2
    # Organic curved cliff promontories breaking straight horizontals
    m.ht[49:54, 14:26] = 1
    m.ht[49:54, 96:108] = 1
    m.ht[51:54, 52:76] = 1
    # East Sandstone Mesa Finger (`ht=2`) curving above the Caravan Yard (`x=104..126, y=10..28`)
    m.ht[10:28, 104:126] = 2
    # High North Mesa Crown Buttresses (`ht=3`)
    m.ht[0:12, 0:46] = 3
    m.ht[0:10, 82:130] = 3

    # 3 Grand 5-Row Stone Staircases climbing onto the Highwold Plateau!
    m.stairs(31, 53, w=5, n=5, c='g')    # SW Stair from 602 Candle Down road!
    m.stairs(81, 53, w=5, n=5, c='g')    # SE Stair from 600 Brass Dunes / East Caravan Yard!
    m.stairs(106, 27, w=4, n=5, c='g')   # East Sandstone Overlook Stair above 601 Rib Road approach!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Eternal Dew-Pond (NW Highwold Plateau `x=24..37, y=22..31` — never dries even in drought!)
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[22:31, 24:37] = True
    pond_mask[22:24, 24:27] = False; pond_mask[22:24, 34:37] = False
    pond_mask[29:31, 24:27] = False; pond_mask[29:31, 34:37] = False
    # South-East Dry-Stream Oasis Pool bordering the Brass Dunes approach
    pond_mask[63:70, 88:98] = True
    pond_mask[63:65, 88:91] = False; pond_mask[68:70, 95:98] = False
    pond_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # Sweeping Crown Road & Caravan Trail Network
    road_mask = np.zeros((H, W), dtype=bool)
    # South-West Crown Road from `602` `(22..26, 79)` north-east to SW Stair `(31..35, 53)` & S-Center link!
    road_mask[60:80, 22:27] = True
    road_mask[60:65, 22:86] = True
    # South-Center Brass Dunes Highway from `600` `(63..67, 79)` -> `(65, 78)` spotless!
    road_mask[60:80, 63:68] = True
    # West Kingsmead Spur (`y=38..42, x=0..18`) curving south to join SW Crown Road (`x=14..18, y=38..64`)
    road_mask[38:43, 0:18] = True
    road_mask[42:65, 14:19] = True
    # SW Stair (`x=31..35`) & SE Stair (`x=81..85`) approaches up to Central Wold Plateau (`y=42..46`)
    road_mask[42:65, 31:36] = True
    road_mask[42:65, 81:86] = True
    road_mask[42:47, 31:86] = True
    # Central Ceremonial Processional North to the Wold Stones Sanctuary (`cx=64`, `x=62..66, y=20..46`)
    road_mask[20:46, 62:67] = True
    # Dew-Pond Rim Path (`x=34..64, y=32..35`)
    road_mask[32:36, 34:64] = True
    # East Caravan Yard & Rib Road Highway (`x=81..129, y=38..43` + ramp south to SE Road `x=108..113, y=38..64`)!
    road_mask[38:43, 108:130] = True
    road_mask[38:65, 108:113] = True
    road_mask[60:65, 81:113] = True
    road_mask[27:42, 105:111] = True   # East Overlook Stair spur

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    dirt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]

    # Value-separated chalk-to-sandstone transition (west lush green -> east Ossaria gravel/dirt!)
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if (52 <= x <= 76 and 18 <= y <= 38) else grv_t
                m.L[1, y, x] = 0
            elif x >= 100 and m.ht[y, x] >= 1:
                # Ossaria border sandstone/ochre gravel transition!
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else dirt_t
            elif 54 <= x <= 74 and 18 <= y <= 36 and m.ht[y, x] == 2:
                m.L[0, y, x] = pave[(x + y) % 2]
            elif m.ht[y, x] == 1 and y >= 71 and (x < 20 or x > 72):
                m.L[0, y, x] = dark_t

    # --- 2. Symmetrical 18-Pillar Wold Stones Sanctuary (`cx=64, cy=27`) & East Caravan Yard ---
    bldgs = []
    # East Caravan Yard (ox-carts & Ossaria bone-tents side by side!)
    P6A._stamp_into(m, W, H, 'sh_cot', 94, 65, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 115, 45, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_tent_w', 120, 45, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_bonecart', 117, 50, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_wagon', 102, 51, solid=True, top_rows=1)
    # West Shepherd's Fold Cottage
    P6A._stamp_into(m, W, H, 'gl_shed', 42, 16, solid=True, top_rows=2, record_bldg=bldgs)

    # EXACT SYMMETRICAL 18-PILLAR WOLD STONES RING (`cx=64, cy=27` — 9 pairs mirrored left/right!)
    ring_pairs = [
        (56, 26), (56, 29),   # Far West pair (mirrors 72, 26 & 72, 29)
        (57, 23), (57, 32),   # NW/SW outer pair
        (59, 20), (59, 34),   # Inner shoulder pair
        (61, 18), (61, 35),   # Top/Bottom flank pair (leaving cx=64 south entry wide open!)
        (63, 17),             # North crown pair (mirrors 65, 17)
    ]
    for rx, ry in ring_pairs:
        mx = 128 - rx  # exact mirror across cx = 64!
        P6A._stamp_into(m, W, H, 'fw_stone', rx, ry, solid=True, top_rows=1)
        P6A._stamp_into(m, W, H, 'fw_stone', mx, ry, solid=True, top_rows=1)
    # Central Untouched Monolith Altar Stone (`cx=64, cy=26..27`) — crisp carved stone monolith!
    P6A._stamp_into(m, W, H, 'pf_roadstone', 64, 26, solid=True, top_rows=1)

    # Landmarks, Braziers, Signposts & Dew-Pond Shrine
    for nm, px, py in (
        ('pf_shrine', 29, 18),           # Dew-Pond Secret Shimmer Stone (`S792`)!
        ('fw_brazier', 61, 39), ('fw_brazier', 67, 39),
        ('pf_signpost', 28, 72),         # SW Candle Down Sign
        ('pf_signpost', 61, 73),         # South Brass Dunes Sign
        ('pf_signpost', 122, 36),        # East Rib Road Sign
        ('pf_signpost', 6, 36),          # West Kingsmead Closed Sign
        ('pf_roadstone', 69, 44),
        ('fw_brazier', 114, 48), ('fw_brazier', 123, 48),
        ('wr_ban_bone', 116, 36), ('wr_ban_bone', 120, 36),
        ('wr_well', 99, 70),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Dense 3-4 Row Overlapping Highland Canopy Borders (transitioning to dry desert pines on east!)
    canopy_west = np.ones((H, W), dtype=bool)
    canopy_west[:, 98:] = False
    canopy_west &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    for x0, y0, x1, y1 in (
        (19, 17, 94, 51),    # Highwold open sheep-downs, Dew-Pond & Wold Stones vista!
        (19, 57, 96, 75),    # South approach meadows (leaving far-south & outer edges richly framed!)
        (0, 35, 22, 47),     # West Kingsmead road
    ):
        canopy_west[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_west, rng, trees=('tr_oak', 'tr_oak2', 'nt_olive', 'nt_pine_a'))

    canopy_east = np.ones((H, W), dtype=bool)
    canopy_east[:, :100] = False
    canopy_east &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_east[35:65, 103:129] = False  # Caravan Yard & Rib Road
    canopy_east[15:26, 106:123] = False  # East Overlook
    _fill_canopy(m, W, H, canopy_east, rng, trees=('nt_pine_red', 'nt_olive', 'nt_pine_a', 'nt_pine_b'))

    # Lush Wild Tall-Grass Downs (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (37, 67, 57, 74), (71, 67, 85, 74), (17, 46, 29, 52),
        (40, 25, 52, 35), (76, 25, 91, 35), (84, 15, 97, 23),
        (110, 16, 121, 22), (71, 47, 79, 52), (38, 47, 54, 52),
        (88, 52, 103, 58), (22, 16, 36, 20), (114, 54, 125, 62),
    ])

    turf_tex = [P1('gr_tuft0'), P1('gr_tuft1'), P1('gr_tuft2'), P1('nt_fern0'), P1('nt_rocks_s0')]
    _dress_ground_natural(m, W, H, turf_tex, rng, road_mask, prob=0.62,
                          exclude_rects=[(54, 17, 74, 38), (62, 75, 68, 79), (125, 37, 129, 43), (21, 75, 28, 79)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[16:39, 53:75] = False  # keep Wold Stones sanctuary immaculate!
    open_mask[18:32, 23:39] = False  # keep Dew-Pond & rim shrine clear!
    open_mask[63:77, 87:104] = False # keep SE cottage & oasis clear!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('tr_oak', 'nt_olive', 'nt_pine_a', 'nt_pine_b', 'ck_boulder', 'nt_bush0', 'nt_bush1'),
                            count=170)

    # Guarantee exact arrival landings 100% spotless
    for x, y in [(65, 78), (128, 40), (24, 77), (2, 40)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows & Cliff-Foot AO ---
    avoid = [(65, 78), (128, 40), (24, 77), (64, 27), (64, 28)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_WILD, (65, 78), rng)
    print(f'  [603 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Transfers (602, 600, 601), Wold Stones, Dew-Pond & ALL 3 PBS Trainers ---
    E = []
    # LIVE South-West Exit -> `602 Candle Down (54, 2, 'down')`!
    P6A._warp_strip(E, 'South-West to Candle Down', [(x, 79) for x in range(22, 27)], 602, 54, 2, 'down', se='Door exit')
    # LIVE South-Center Exit -> built `600 The Brass Dunes (53, 2, 'down')` (exact return from `(65, 78)`!)
    P6A._warp_strip(E, 'South to The Brass Dunes', [(x, 79) for x in range(63, 68)], 600, 53, 2, 'down', se='Door exit')
    # LIVE East Exit -> built `601 The Rib Road (2, 49, 'right')` (exact return from `(128, 40)`!)
    P6A._warp_strip(E, 'East to The Rib Road', [(129, y) for y in range(38, 43)], 601, 2, 49, 'right', se='Door exit')
    # Guarded West Exit -> `756 Kingsmead`
    P6A._warp_strip(
        E, 'West to Kingsmead', [(0, y) for y in range(38, 43)], 756, 70, 28, 'left', se='Door exit',
        blocked='Crownwall Watchman: West along the Crown Road toward Kingsmead is closed until the Accord lifts the northern cordon.',
    )

    # Canon Ch6 Highwold NPCs & Grazing Flock (`story/25_SCRIPT_CH6.md`)
    E.append(P6A._npc('Highwold Shepherd', [52, 37], 'NPC 18', 'right', [
        'Shepherd: Sheep won\'t graze inside the Wold Stones ring. Never have.',
        'Shepherd: Not even the stupid ones, and I\'ve some very stupid ones.',
    ]))
    E.append(P6A._follower('Grazing Mareep I', [49, 36], 'MAREEP', 'down',
                           'Mareep stamps firmly outside the ring of eighteen stones, refusing to cross a single pace inward.'))
    E.append(P6A._follower('Grazing Mareep II', [46, 38], 'MAREEP', 'right',
                           'Mareep\'s wool crackles gently in the bright high-wold wind.'))
    E.append(P6A._follower('Wold Skiddo', [51, 39], 'SKIDDO', 'left',
                           'Skiddo watches the skylarks wheel above the white Crownwall face to the south.'))
    E.append(P6A._npc('Dew-Pond Girl', [38, 28], 'NPC 03', 'left', [
        'Dew-Pond Girl: The dew-pond fills itself every morning and nobody knows how.',
        'Dew-Pond Girl: Grandad says the wold sweats. I say that\'s disgusting.',
    ]))
    E.append(P6A._medic_npc(
        'Caravan Drover Medic', [112, 48], 'NPC 14', 'down',
        'Caravan Drover: Ox-carts from Elowen on one side, Ossarian bone-sleds on the other! Let me top up your water-skins and heal your Pokémon before you hit the desert.',
        'Caravan Drover: All patched up! East leads onto the Rib Road, and south-center drops straight into the Brass Dunes.',
    ))
    E.append(P6A._npc('Ossarian Bone-Trader', [119, 49], 'NPC 25', 'left', [
        'Bone-Trader: Notice how the chalk turf turns to red gravel right at this yard? One step east and you\'re breathing Ossaria.',
    ]))

    # Secret Eternal Dew-Pond Shimmer Cache (`S_DEWPOND_603` -> `WATERSTONE` + `BIGPEARL`!)
    dew_rb = (
        f'if $game_switches[{S_DEWPOND_603}]\n'
        '  pbMessage(_INTL("The dew-pond\'s surface shimmers cool and clear, untouched even by the desert wind blowing off Ossaria."))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 65, 140) rescue nil\n'
        '  pfm_flash(170, 230, 255, 10, 120)\n'
        '  pbMessage(_INTL("At the northern rim of the dew-pond, delicate hoofprints circle a hollow stone brimming with impossibly clear highland dew."))\n'
        '  pbMessage(_INTL("Something drinks here at night — and left a gleaming Water Stone and Big Pearl at the stone\'s lip!"))\n'
        '  pbReceiveItem(:WATERSTONE)\n'
        '  pbReceiveItem(:BIGPEARL)\n'
        f'  $game_switches[{S_DEWPOND_603}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Dew-Pond Shimmer Stone (Secret)', 'at': [29, 20],
              'pages': [{'trigger': 'action', 'commands': [{'script': dew_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 603 (`pbs/trainers.txt: # Map 603 The Highwold`)!
    E.append(P6B._trainer_event(
        'Tamer Colm', [43, 44], 'trainer_TAMER', 'down',
        'TAMER', 'Colm',
        'Tamer Colm: Half my flock bolted down to the dew-pond again! Help me burn off some frustration in a battle!',
        'Tamer Colm: The flock\'s scattered to the dew-pond. Again.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Picnicker Nessa', [74, 44], 'trainer_PICNICKER', 'down',
        'PICNICKER', 'Nessa',
        'Picnicker Nessa: This ridge wind nearly stole my picnic basket — let\'s see if your team can weather a gale!',
        'Picnicker Nessa: Windy up here. Blew my whole plan away.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Psychic Iseult', [64, 38], 'trainer_PSYCHIC_F', 'down',
        'PSYCHIC_F', 'Iseult',
        'Psychic Iseult: The eighteen Wold Stones hummed as you climbed the stair. Let me read what they foresaw!',
        'Psychic Iseult: The Wold Stones said you\'d come. They didn\'t say this.',
        field='MEADOW', sight=4,
    ))

    # Signs, Wold Stones Inspection & Collectibles
    E.append(P6A._sign('The Wold Stones (Center Altar)', [64, 27],
                       'THE WOLD STONES — Eighteen standing stones in an unbroken ring, worn smooth by three hundred years of hands. In the middle stands a smooth stone with nothing carved on it. Nobody touches the middle one.'))
    E.append(P6A._sign('Highwold SW Sign', [28, 73],
                       'THE HIGHWOLD — The Crown Road, north. ↓ Candle Down (602) · → Brass Dunes (600) & Rib Road (601) · ← Kingsmead (closed).'))
    E.append(P6A._sign('Highwold Brass Dunes Sign', [61, 74],
                       'SOUTH TO THE BRASS DUNES (600) — Where Elowen\'s chalk gives out and Ossaria\'s sand begins.'))
    E.append(P6A._sign('Highwold Rib Road Sign', [122, 37],
                       'EAST TO THE RIB ROAD (601) — Ossaria Caravan Yard. Check water-skins before entering the bone sands!'))
    E.append(P6A._sign('Kingsmead Closure Sign', [6, 37],
                       'WEST TO KINGSMEAD (756) — CLOSED BY ACCORD DECREE. Travellers redirect north-east toward Ossaria.'))
    E.append(P6A._item_ball([92, 19], 'LEAFSTONE', 'Item 603 LeafStone'))
    E.append(P6A._item_ball([115, 19], 'HYPERPOTION', 'Item 603 HyperPotion'))
    E.append(P6A._item_ball([45, 70], 'TIMERBALL', 'Item 603 TimerBall'))
    E.append(P6A._hidden_item([64, 21], 'STARPIECE', 'Hidden 603 StarPiece'))

    P6A._seal_cells(Lr, TID_WILD, [(64, 27), (29, 20), (28, 73), (61, 74), (122, 37), (6, 37)])
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(65, 78), label='603 The Highwold',
        check_rubric=True, outdoor=True,
        must_be_clear=[(65, 78), (65, 79), (128, 40), (129, 40), (24, 77), (24, 79), (64, 29), (29, 21)],
    )

    spec = {
        'id': 603,
        'name': 'The Highwold',
        'parent': 602,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [10, 4, -6, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_603,
            'BattleBack': 'field',
        },
        'biome': 'meadow',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(603, Lr, spec, '603_the_highwold.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_ossaria_highlands.py (Batch 6F): 603 The Highwold (130x80, TS 53, live <-> 602, 600, 601).\n')
    return Lr


# =================================================================================================
# 3. MAP 621 — THE LEACH CANYONS (80x56, TS 60 PF Rejuv Lumen, Outdoor Mineral Gorge, :WASTELAND)
#    CRITICAL:
#      - 601_the_rib_road.yaml warps to 621 (2, 50, 'right') -> SPOTLESS!
# =================================================================================================
def build_621():
    """The Leach Canyons: Ossaria/Nadir ochre-and-rust mineral leaching gorge cut by the River Leach!
    Features 5-row sandstone & quarry cliff switchbacks, glowing PF Cave Pool blue foundry runoff
    canals, animated RJ Waterfall cliff outfalls, riveted iron-grate bridges, embedded mine culverts,
    a Bone-Char Filter Tower & rail spur, and a Secret Clean Side-Canyon Spring (`S793`)!"""
    W, H = 80, 56
    rng = random.Random(62101)
    s_kit = 'sdc5_f6' if 'sdc5_f6' in K.KITS else 'rw5_f6'
    q_kit = 'qy5_f6' if 'qy5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: s_kit, 2: q_kit, 3: s_kit, 'default': s_kit}
    m = K.RMap(W, H, TID_LUMEN, seed=62101, water='Cave Pool', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'p': ('Cave Pool', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Ochre Leaching Gorge Switchbacks (5-Row Cliffs!) ---
    # Tier 1 (`ht=1`, lower river gorge & SW arrival from 601 (2,50) + SE exit to 630 Charwell (58,55))
    # Tier 2 (`ht=2`, mid canyon switchback ledges & west/east filter terraces)
    # Tier 3 (`ht=3`, north canyon rim entrance from 632 Kneeling Stones (40,0) + NE secret clean spring!)
    m.ht[:] = 1
    m.ht[0:36, 3:74] = 2
    m.ht[0:15, 5:77] = 3
    # Carve central river canyon trough down through Tiers 2 & 3 so the River Leach winds cleanly!
    m.ht[15:40, 26:44] = 1
    m.ht[31:36, 3:15] = 1        # SW curved cliff setback above 601 Rib Road arrival
    m.ht[30:36, 61:75] = 1       # SE curved cliff setback above 630 Charwell exit
    m.ht[11:15, 34:46] = 2       # Upper gorge mouth terrace

    # 4 Grand 5-Row Switchback Staircases connecting Gorge Floor <-> Mid Terraces <-> Upper Rim!
    m.stairs(16, 35, w=4, n=5, c='d')    # West Lower Switchback Stair (Tier 1 -> Tier 2 West Terrace!)
    m.stairs(52, 35, w=4, n=5, c='d')    # East Lower Switchback Stair (Tier 1 -> Tier 2 Filter Tower Terrace!)
    m.stairs(19, 14, w=4, n=5, c='d')    # NW Upper Canyon Stair (Tier 2 -> Tier 3 North Rim!)
    m.stairs(58, 14, w=4, n=5, c='d')    # NE Secret Side-Canyon Stair (Tier 2 -> NE Clean Spring!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Winding Blue-Glowing River Leach (`PF Cave Pool`) pouring through the Gorge Bottom!
    leach_mask = np.zeros((H, W), dtype=bool)
    leach_mask[20:42, 30:39] = True
    leach_mask[38:48, 32:44] = True
    leach_mask[44:56, 36:46] = True
    # Smooth corner bevels
    leach_mask[20:22, 30:32] = False; leach_mask[20:22, 37:39] = False
    leach_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, leach_mask, 'Cave Pool', 'pf', cls_char='p')
    m.ht[leach_mask] = 0

    # Animated Blue Foundry Runoff Cascades pouring from cliff outfalls into the Leach!
    _paint_waterfall(m, 33, 35, 14, 20, bottom_row=True)

    # Secret Clean Side-Canyon Spring (`RJ Still water`) tucked in the NE Tier-3 Alcove (`x=65..72, y=4..9`)!
    spring_mask = np.zeros((H, W), dtype=bool)
    spring_mask[4:10, 65:72] = True
    spring_mask[4:5, 65:67] = False; spring_mask[8:10, 70:72] = False
    spring_mask &= (m.ht == 3) & (~m.cliff)
    P6A._paint_auto_mask(m, spring_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[spring_mask] = 0

    # Switchback Trail & Filter-Cart Service Road Network
    road_mask = np.zeros((H, W), dtype=bool)
    # SW Arrival from `601` `(0..24, 48..52)` -> `(2, 50)` spotless!
    road_mask[48:53, 0:62] = True
    # SE Exit to `630 Charwell` `(56..60, 48..55)`
    road_mask[48:56, 56:61] = True
    # West Stair 1 -> Mid West Terrace -> Upper NW Stair 3 -> North Exit `632` `(38..42, 0)`!
    road_mask[35:51, 16:20] = True
    road_mask[18:35, 12:22] = True
    road_mask[14:22, 19:23] = True
    road_mask[5:10, 18:45] = True
    road_mask[0:10, 38:43] = True
    # Mid Canyon Iron-Grate Bridge Crossing (`y=27..30, x=21..56`) connecting West <-> East Filter Terrace!
    road_mask[27:31, 20:57] = True
    # East Filter Tower Terrace & Stair 2 down to SE Charwell Road + Stair 4 up to NE Clean Spring!
    road_mask[35:51, 52:56] = True
    road_mask[18:35, 48:62] = True
    road_mask[14:22, 58:62] = True
    road_mask[6:12, 56:65] = True

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if (h == 2 or x >= 48) else grv_t
                m.L[1, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = grv_t if x < 42 else drk_t
            elif h == 2:
                m.L[0, y, x] = pave[(x + y) % 2] if (47 <= x <= 68 and 20 <= y <= 33) else (grv_t if x < 34 else drk_t)
            else:
                m.L[0, y, x] = drk_t if x >= 32 else grv_t

    # Two Iron-Grate & Timber Filter-Weir Bridges crossing the glowing blue River Leach!
    bridges = [
        P6A._paint_bridge_h(m, 29, 40, 27, 30, style='grate'),   # Mid Canyon Filter-Cart Viaduct!
        P6A._paint_bridge_h(m, 34, 47, 48, 52, style='fw'),      # South Canyon Highway Bridge!
    ]

    # --- 2. Bone-Char Filter Tower, Mine Culverts & Filter-Cart Rails ---
    bldgs = []
    # Midground Bone-Char Filter Tower (`gt_tower` 3x6 + `cv_little` 6x7 Filter House)
    P6A._stamp_into(m, W, H, 'gt_tower', 64, 20, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'cv_little', 68, 22, solid=True, top_rows=2, record_bldg=bldgs)
    # Embedded Nadir Mine Culvert Adits flush in solid 5-row cliff face (`y=14..18` -> doorway opens cleanly onto y=19!)
    _embed_minemouth(m, W, H, 9, 16)
    _embed_minemouth(m, W, H, 47, 16)

    # Filter-Cart Ore Rails running across the East Filter Terrace (`y=26`, `x=48..63`)
    P6EH._paint_rail_line(m, [(48, 26), (63, 26)])

    for nm, px, py in (
        ('cv_pump', 47, 23), ('cv_cart', 56, 26), ('cv_cart', 61, 26),
        ('pf_shrine', 62, 5),            # Secret Clean Spring Marker (`S793`)!
        ('pf_signpost', 7, 47),          # SW Rib Road Sign
        ('pf_signpost', 44, 6),          # North Kneeling Stones Sign
        ('pf_signpost', 54, 51),         # SE Charwell Sign
        ('pf_roadstone', 24, 24),
        ('fw_brazier', 46, 28), ('fw_brazier', 63, 28),
        ('hb_barrels', 63, 29), ('hb_crates4', 10, 25),
        ('wr_bones0', 8, 44), ('wr_bones1', 25, 44),
        ('cr_teal_t', 28, 33), ('cr_teal_t', 41, 35),  # Leached mineral crystal spires by water!
        # REFINE_QUEUE L582: Bone-char filter cart & barrels at the last narrows (row 54, x 54-60) for Escort officers!
        ('wr_bonecart', 61, 50),         # East shoulder bone-char filter cart (2x2: 61..62, 50..51) behind Officer 2 (62,53)!
        ('hb_barrels', 63, 50),          # Filter brine barrels beside cart (63, 50..51)
        ('wr_sacks', 61, 52),            # Packed bone-char sacks
        ('cv_cart_salt', 51, 50),        # West shoulder bone-char hopper cart behind Officer 1 (52,52)!
        ('wr_sacks', 52, 50),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Gallery-Forest Strips climbing into the Gorge Bottom + Dry Canyon Rim Shrubs
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    for x0, y0, x1, y1 in (
        (4, 42, 68, 53),     # South highway & SE gallery-forest clearing (outer edges richly wooded!)
        (8, 19, 25, 35),     # West terrace & Mine Adit forecourt
        (46, 19, 73, 33),    # East filter terrace
        (18, 4, 72, 12),     # North rim & secret spring (north crown y=0..3 richly framed!)
        (27, 20, 45, 48),    # River canyon banks (keep river visible!)
    ):
        canopy_mask[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('nt_olive', 'nt_pine_red', 'nt_teal_a', 'nt_pine_a'))

    # Real `[621]` Wild Tall-Grass Gallery-Forest Patches (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (21, 41, 29, 46), (48, 41, 55, 46), (62, 41, 69, 48),
        (7, 26, 14, 33), (22, 19, 27, 26), (46, 4, 56, 10), (24, 4, 35, 8),
        (6, 41, 14, 46), (63, 30, 72, 35), (47, 30, 52, 34),
    ])

    gorge_tex = [P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('lm_wear0'), P1('lm_wear2'), P1('wr_rut0')]
    _dress_ground_natural(m, W, H, gorge_tex, rng, road_mask, prob=0.72,
                          exclude_rects=[(0, 47, 5, 53), (37, 0, 43, 4), (55, 51, 61, 55)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[18:31, 46:72] = False  # keep filter terrace & rail yard crisp!
    open_mask[4:12, 60:73] = False   # keep clean spring alcove clear!
    open_mask[49:54, 49:65] = False  # keep last narrows Escort filter-cart vignette clean!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('nt_olive', 'nt_pine_red', 'nt_pine_a', 'nt_teal_a', 'ck_boulder', 'nt_bush0', 'nt_bush1'),
                            count=140)

    for x, y in [(2, 50), (40, 2), (58, 53)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Viaduct Under-Shadows ---
    avoid = [(2, 50), (40, 2), (58, 53), (71, 29)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_LUMEN, (2, 50), rng, canopy_keys=('nt_olive', 'nt_pine_red', 'nt_pine_a'))
    print(f'  [621 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Transfers (601, 632, 630), Char-Burner, Clean Spring & ALL 3 PBS Trainers ---
    E = []
    # LIVE SW Exit -> built `601 The Rib Road (69, 77, 'left')` (exact return from `(2, 50)`!)
    P6A._warp_strip(E, 'West to The Rib Road', [(0, y) for y in range(48, 53)], 601, 69, 77, 'left', se='Door exit')
    # LIVE North Exit -> `632 The Kneeling Stones (36, 51, 'up')`!
    P6A._warp_strip(E, 'North to The Kneeling Stones', [(x, 0) for x in range(38, 43)], 632, 36, 51, 'up', se='Door exit')
    # LIVE South-East Exit -> `630 Charwell (37, 2, 'down')`!
    P6A._warp_strip(E, 'South-East to Charwell', [(x, 55) for x in range(56, 61)], 630, 37, 2, 'down', se='Door exit')

    # Canon Ch7 NPCs (`story/26_SCRIPT_CH7.md`)
    E.append(P6A._npc('Ossarian Char-Burner', [59, 28], 'NPC 25', 'left', [
        'Char-Burner: Ossarian bone-char filters Nadir\'s poison. Burn the bones, pack the char, run the water through.',
        'Char-Burner: Clean water. For now. Lumen\'s foundry runoff\'s thicker every month — wait till you see Charwell\'s cisterns down south.',
    ]))
    E.append(P6A._medic_npc(
        'Filter-Weir Medic', [66, 29], 'NPC 06', 'down',
        'Filter-Weir Medic: Don\'t let your Pokémon sip from the blue streaks in the Leach! Come here — I\'ve got filtered well-water and Antidotes ready.',
        'Filter-Weir Medic: Good as new! Follow the south-east canyon straight into Charwell.',
    ))
    E.append(P6A._npc('Mine Adit Watchman', [11, 20], 'trainer_FOREMAN', 'down', [
        'Mine Watchman: Nadir crews cut these drainage adits into Ossaria\'s red rock fifty years back. Nowadays they mostly weep blue foundry brine.',
    ]))
    E.append(P6A._follower('Canyon Sandile', [23, 30], 'SANDILE', 'right',
                           'Sandile basks on a warm ochre shelf far above the glowing runoff channel.'))

    # Secret Dry Side-Canyon Clean Spring (`S_SPRING_621` -> `DAMPROCK` + `SOFTSAND`!)
    spring_rb = (
        f'if $game_switches[{S_SPRING_621}]\n'
        '  pbMessage(_INTL("The hidden side-canyon spring bubbles cold and completely clear — untouched by Lumen\'s foundry pipes."))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 65, 135) rescue nil\n'
        '  pfm_flash(160, 225, 255, 10, 120)\n'
        '  pbMessage(_INTL("Tucked behind the dry red-sandstone spur lies a crystal-clear desert spring that neither Ossaria nor Nadir has charted!"))\n'
        '  pbMessage(_INTL("Glinting among the washed ochre pebbles rest a Damp Rock and a pouch of Soft Sand!"))\n'
        '  pbReceiveItem(:DAMPROCK)\n'
        '  pbReceiveItem(:SOFTSAND)\n'
        f'  $game_switches[{S_SPRING_621}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Hidden Clean Spring (Secret)', 'at': [62, 7],
              'pages': [{'trigger': 'action', 'commands': [{'script': spring_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 621 (`pbs/trainers.txt: # Map 621 The Leach Canyons`)!
    E.append(P6B._trainer_event(
        'Burglar Crake', [23, 50], 'trainer_BURGLAR', 'up',
        'BURGLAR', 'Crake',
        'Burglar Crake: Foundry scrap washes down the canyon every week — let\'s see what treasures you\'re carrying!',
        'Burglar Crake: Foundry throws away better than Mirefen buys.',
        field='WASTELAND', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Super Nerd Linus', [51, 29], 'trainer_SUPERNERD', 'left',
        'SUPERNERD', 'Linus',
        'Super Nerd Linus: I\'m logging the chemical spectrum of the Leach runoff! Hold still for an empirical battle test!',
        'Super Nerd Linus: The runoff\'s four colours today. I\'m the fifth: green.',
        field='WASTELAND', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Fisherman Dunn', [27, 8], 'trainer_FISHERMAN', 'down',
        'FISHERMAN', 'Dunn',
        'Fisherman Dunn: Dropped my line off the upper gorge ledge and hooked something glowing! Want to meet my catch?',
        'Fisherman Dunn: Don\'t eat what I catch here. I don\'t.',
        field='WASTELAND', sight=4,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Leach Canyons North Sign', [44, 7],
                       'THE LEACH CANYONS — ↑ The Kneeling Stones (632) · ↓ Charwell (630) & Wormwood Lea. "Don\'t drink the river. The river\'s had a drink already."'))
    E.append(P6A._sign('Leach Canyons SW Sign', [7, 48],
                       'THE LEACH CANYONS — ← The Rib Road (601) · → Bridge & Charwell (630).'))
    E.append(P6A._sign('Charwell Approach Sign', [54, 52],
                       'SOUTH TO CHARWELL (630) — Bone-Char Filter Town & Regional Pokémon Center.'))
    E.append(P6A._item_ball([10, 31], 'GROUNDGEM', 'Item 621 GroundGem'))
    E.append(P6A._item_ball([52, 43], 'DUSKBALL', 'Item 621 DuskBall'))
    E.append(P6A._item_ball([32, 4], 'FULLHEAL', 'Item 621 FullHeal'))
    E.append(P6A._hidden_item([64, 44], 'RAREBONE', 'Hidden 621 RareBone'))

    P6A._seal_cells(Lr, TID_LUMEN, [(62, 7), (44, 7), (7, 48), (54, 52), (24, 25)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(2, 50), label='621 The Leach Canyons',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 50), (2, 50), (40, 0), (40, 2), (58, 53), (58, 55), (62, 8),
                       (52, 52), (62, 53), (56, 54), (57, 54), (58, 54), (59, 54), (60, 54)],
    )

    spec = {
        'id': 621,
        'name': 'The Leach Canyons',
        'parent': 630,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'WASTELAND',
        'tone': [16, 4, -12, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_621,
            'BattleBack': 'rocky',
        },
        'biome': 'desert',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(621, Lr, spec, '621_the_leach_canyons.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_ossaria_highlands.py (Batch 6F): 621 The Leach Canyons (80x56, TS 60, live <-> 601, 632, 630).\n')
    return Lr


# =================================================================================================
# 4. MAP 632 — THE KNEELING STONES (72x54, TS 56 PF Rejuv Shore, Ceremonial Desert Crossroads, :DESERT)
#    CRITICAL:
#      - 620_the_marrow_road.yaml warps to 632 (2, 40, 'right') -> SPOTLESS!
#      - EXACT SYMMETRY around `cx=36` on the Ceremonial Standing-Stone Ring Sanctuary!
# =================================================================================================
def build_632():
    """The Kneeling Stones: Ossaria's ceremonial desert crossroads! Features 5-row sandstone mesas,
    an EXACT symmetrical 9-monolith bowed standing-stone sanctuary (`cx=36`), the Crossroads Post
    (Duneholt / Charwell / Vigil), Secret Dusk-Shadow Buried Door (`S794`), and ALL 3 PBS trainers!"""
    W, H = 72, 54
    rng = random.Random(63201)
    s_kit = 'sdc5_f6' if 'sdc5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: s_kit, 2: s_kit, 3: s_kit, 'default': s_kit}
    m = K.RMap(W, H, TID_SHORE, seed=63201, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        's': ('Sand shore', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted Symmetrical Sandstone Sanctuary Mesa (`cx=36`, 5-Row Cliffs!) ---
    # Tier 1 (`ht=1`, south & west desert crossroads floor): West arrival from 620 `(2, 40)`, South exit to 621 `(36, 53)`!
    # Tier 2 (`ht=2`, elevated centered ceremonial plateau `x=12..60, y=6..34`, `cx=36`!): Symmetrical 9-Stone Ring!
    # Tier 3 (`ht=3`, north mesa rim & twin flanking buttresses `y=0..7`)!
    m.ht[:] = 1
    m.ht[6:35, 9:72] = 2
    # Sculpted cliff setbacks flanking the central grand stair (`cx=36`!)
    m.ht[31:35, 9:20] = 1
    m.ht[32:35, 53:72] = 1
    # High North Mesa Crown Buttresses (organic desert rim outside the symmetrical `cx=36` sanctuary!)
    m.ht[0:7, 0:25] = 3
    m.ht[0:8, 47:72] = 3
    m.ht[0:4, 25:47] = 3

    # Symmetrical Grand Ceremonial Staircase (`cx=36`, `x=34..38, ylip=34`) + Side Pilgrim Steps!
    m.stairs(34, 34, w=5, n=5, c='g')    # Center Processional Stair directly facing the Kneeling Stones (`cx=36`)!
    m.stairs(16, 30, w=3, n=5, c='g')    # West Caravan Step
    m.stairs(53, 30, w=3, n=5, c='g')    # East Vigil Step

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Desert Crossroads & Processional Paving (warm Ossaria sand + sandstone slabs!)
    road_mask = np.zeros((H, W), dtype=bool)
    # West Marrow Road Arrival `(0..38, 38..42)` -> `(2, 40)` spotless!
    road_mask[38:43, 0:66] = True
    # South Leach Canyons Highway `(34..38, 34..53)` (`cx=36`!)
    road_mask[34:54, 34:39] = True
    # East Vigil Crossroads Approach `(53..68, 24..42)`
    road_mask[24:42, 53:57] = True
    road_mask[24:29, 53:70] = True
    # West Step Approach `(16..19, 25..42)`
    road_mask[25:42, 16:19] = True
    # Centered Ceremonial Processional & Ring Dais (`x=24..48, y=11..34`, `cx=36`!)
    road_mask[11:34, 25:48] = True

    sand_t = K.V('Sand shore', 'rejuvenation') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dirt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if 26 <= x <= 46 and 12 <= y <= 29 and h == 2:
                # Crisp sun-bleached ceremonial stone ring plaza
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0
            elif road_mask[y, x]:
                m.L[0, y, x] = pave[(x + y) % 2] if h == 2 else grv_t
                m.L[1, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = sand_t if (x + y) % 5 != 0 else dirt_t
            elif h == 2:
                m.L[0, y, x] = sand_t
            else:
                m.L[0, y, x] = dark_t

    # --- 2. EXACT SYMMETRICAL 9-MONOLITH KNEELING STONES SANCTUARY (`cx=36, cy=20`) ---
    bldgs = []
    # Caravan Rest Camp (SW corner off the crossroads)
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 8, 44, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_tent_w', 13, 44, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_bonecart', 18, 46, solid=True, top_rows=1)

    # EXACT MIRRORED 9 BOWED STANDING MONOLITHS around `cx=36`!
    # 4 left-right mirrored pairs + 1 centered apex keystone at `(36, 13)` = EXACTLY 9 KNEELING STONES!
    P6A._stamp_into(m, W, H, 'pf_roadstone', 36, 12, solid=True, top_rows=1)   # #1 Apex Kneeling Stone (`cx=36`!)
    for rx, ry in (
        (31, 14),    # #2 & #3 NW / NE pair (mirrors 41, 14)
        (28, 18),    # #4 & #5 WNW / ENE pair (mirrors 44, 18)
        (29, 23),    # #6 & #7 WSW / ESE pair (mirrors 43, 23)
        (32, 26),    # #8 & #9 SSW / SSE pair (mirrors 40, 26 — framing south entry `x=34..38`!)
    ):
        mx = 72 - rx  # exact mirror around `cx = 36`!
        P6A._stamp_into(m, W, H, 'fw_stone', rx, ry, solid=True, top_rows=1)
        P6A._stamp_into(m, W, H, 'fw_stone', mx, ry, solid=True, top_rows=1)

    # Centered Sanctuary Plaque & Dusk-Shadow Buried Door (`cx=36`!)
    P6A._stamp_into(m, W, H, 'pf_shrine', 35, 19, solid=True, top_rows=1)      # Centered Shrine Altar (`x=35..36`)
    P6A._stamp_into(m, W, H, 'fw_brazier', 33, 20, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'fw_brazier', 39, 20, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_roadstone', 36, 9, solid=True, top_rows=1)    # Secret Buried Door below North Rim (`S794`, cx=36!)

    # East Embalmer Barricade (Vigil Road Closed in Ch7!) + Crossroads Post & Desert Oasis Palms
    for by in (25, 26, 27, 28):
        P6A._stamp_into(m, W, H, 'wr_sandbags', 67, by, solid=True)
    for nm, px, py in (
        ('pf_signpost', 32, 42),         # Iconic Crossroads Post: Duneholt / Charwell / Vigil!
        ('pf_signpost', 65, 23),         # Embalmers' Closure Notice!
        ('pf_signpost', 8, 36),          # West Marrow Road Sign
        ('wr_ban_bone', 33, 39), ('wr_ban_bone', 39, 39),
        ('fw_brazier', 11, 47),
        ('wr_bones0', 22, 46), ('wr_bones1', 48, 45),
        ('mn_palm_big', 22, 13), ('mn_palm_big', 49, 13),
        ('mn_palm', 20, 26), ('mn_palm', 51, 26),
        ('mn_palm_big', 56, 44), ('mn_palm', 61, 45),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Desert Scrub & Dry Palm Rim Clusters
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[9:35, 16:56] = False    # keep Ceremonial Sanctuary airy & clear!
    canopy_mask[37:51, 3:64] = False    # keep Crossroads & Caravan Camp open!
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('mn_palm_big', 'nt_olive', 'nt_pine_red', 'nt_pine_a'))

    # Real TS 56 Wild Desert Scrub Patches (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (4, 28, 14, 36), (57, 30, 67, 37), (21, 44, 32, 50), (40, 44, 53, 50),
        (13, 13, 20, 23), (52, 13, 60, 23), (5, 11, 12, 22), (61, 10, 68, 20),
    ])

    desert_tex = [P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('wr_rut0'), P1('wr_rut1'), P1('lm_wear0'), P1('gr_tuft0')]
    _dress_ground_natural(m, W, H, desert_tex, rng, road_mask, prob=0.72,
                          exclude_rects=[(26, 12, 46, 29), (0, 37, 5, 43), (33, 50, 39, 53)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[9:32, 24:49] = False      # keep cx=36 Kneeling Stones sanctuary 100% symmetrical & unobstructed!
    open_mask[43:51, 7:22] = False      # keep SW Caravan Camp clear!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('mn_palm_big', 'nt_olive', 'nt_pine_red', 'ck_boulder', 'nt_bush0', 'wr_bones0'),
                            count=115)

    for x, y in [(2, 40), (36, 51)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_SHORE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows & Cliff-Foot AO ---
    avoid = [(2, 40), (36, 51), (36, 22), (36, 21), (35, 21), (35, 11)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SHORE,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_SHORE, (2, 40), rng, canopy_keys=('mn_palm_big', 'nt_olive', 'nt_pine_a'))
    print(f'  [632 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Transfers (620, 621), Kneeling Stones Lore, Buried Door & ALL 3 PBS Trainers ---
    E = []
    # LIVE West Exit -> built `620 The Marrow Road (127, 35, 'left')` (exact return from `(2, 40)`!)
    P6A._warp_strip(E, 'West to The Marrow Road', [(0, y) for y in range(38, 43)], 620, 127, 35, 'left', se='Door exit')
    # LIVE South Exit -> `621 The Leach Canyons (40, 2, 'down')`!
    P6A._warp_strip(E, 'South to The Leach Canyons', [(x, 53) for x in range(34, 39)], 621, 40, 2, 'down', se='Door exit')

    # Canon Ch7 Caravan Guide & Desert Medic (`story/26_SCRIPT_CH7.md`)
    E.append(P6A._npc('Ossarian Caravan Guide', [36, 29], 'NPC 25', 'up', [
        'Caravan Guide: They say the nine stones knelt when the Prismfall came over.',
        'Caravan Guide: Looked up, saw the sky breaking, and knelt. Stones aren\'t stupid.',
    ]))
    E.append(P6A._medic_npc(
        'Crossroads Water-Bearer', [14, 48], 'NPC 14', 'right',
        'Water-Bearer: Long march east from Duneholt\'s Marrow Road! Share our shaded tent and let me cool down your Pokémon.',
        'Water-Bearer: Rested and ready! South drops down into the Leach Canyons toward Charwell.',
    ))
    E.append(P6A._npc('Embalmer Roadblock Warden', [65, 26], 'NPC 15', 'left', [
        'Embalmer Warden: Road east to Vigil is sealed by order of the Embalmers. Come back when Antumbra\'s bells toll.',
    ]))
    E.append(P6A._follower('Sanctuary Sigilyph', [32, 18], 'SIGILYPH', 'down',
                           'Sigilyph hovers silently between the bowed sandstone monoliths, keeping ancient watch.'))

    # Secret Dusk-Shadow Buried Door (`S_BURIAL_632` -> `LIGHTCLAY` + `RAREBONE`!)
    door_rb = (
        f'if $game_switches[{S_BURIAL_632}]\n'
        '  pbMessage(_INTL("The ancient carved threshold beneath the north mesa stays sealed tight, its dusk-shadow cache already claimed."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 75, 110) rescue nil\n'
        '  pfm_flash(235, 190, 140, 10, 130)\n'
        '  pbMessage(_INTL("All nine bowed stones cast their long shadows directly onto this buried sandstone lintel beneath the north rim!"))\n'
        '  pbMessage(_INTL("Brushing away the red drift uncovers a carved offering niche holding Light Clay and a Rare Bone!"))\n'
        '  pbReceiveItem(:LIGHTCLAY)\n'
        '  pbReceiveItem(:RAREBONE)\n'
        f'  $game_switches[{S_BURIAL_632}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Dusk-Shadow Buried Door (Secret)', 'at': [36, 10],
              'pages': [{'trigger': 'action', 'commands': [{'script': door_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 632 (`pbs/trainers.txt: # Map 632 The Kneeling Stones`)!
    E.append(P6B._trainer_event(
        'Psychic Ezra', [36, 24], 'trainer_PSYCHIC_M', 'down',
        'PSYCHIC_M', 'Ezra',
        'Psychic Ezra: Nine stones bowed toward one vanished light... Can you feel the resonance pulsing underfoot? Battle me!',
        'Psychic Ezra: The stones kneel to something. Not to me, clearly.',
        field='DESERT', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Black Belt Navid', [48, 40], 'trainer_BLACKBELT', 'left',
        'BLACKBELT', 'Navid',
        'Black Belt Navid: Duneholt west, Charwell south, Vigil east — I train at the crossroads of Ossaria! Show me your form!',
        'Black Belt Navid: Duneholt, Charwell, Vigil. I\'ll take the long way to all three.',
        field='DESERT', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Picnicker Dalia', [22, 39], 'trainer_PICNICKER', 'down',
        'PICNICKER', 'Dalia',
        'Picnicker Dalia: Everyone hurries past the Kneeling Stones without stopping for lunch! Since you paused, battle me!',
        'Picnicker Dalia: A crossroads picnic. Everyone passes, nobody stops. You stopped.',
        field='DESERT', sight=4,
    ))

    # Crossroads Signpost, Lore Plaque & Collectibles
    E.append(P6A._sign('Ossaria Crossroads Post', [32, 43],
                       'THE KNEELING STONES — Crossroads of Ossaria. ← DUNEHOLT (620 Marrow Road) · ↓ CHARWELL & THE LEACH (621) · → VIGIL (closed: "BY ORDER OF THE EMBALMERS. WE\'RE BUSY.").'))
    E.append(P6A._sign('Kneeling Stones Lore Plaque', [35, 21],
                       'THE NINE KNEELING STONES — "Wind-carved pilgrims bowed before the sky\'s breaking. At dusk, their nine shadows point north to a single buried door."'))
    E.append(P6A._sign('Embalmers Closure Sign', [65, 24],
                       'EAST TO VIGIL — CLOSED BY ORDER OF THE EMBALMERS. "We\'re busy."'))
    E.append(P6A._sign('West Marrow Road Sign', [8, 37],
                       'WEST TO THE MARROW ROAD (620) — Fossil terraces & Duneholt.'))
    E.append(P6A._item_ball([15, 17], 'SMOOTHROCK', 'Item 632 SmoothRock'))
    E.append(P6A._item_ball([56, 17], 'TWISTEDSPOON', 'Item 632 TwistedSpoon'))
    E.append(P6A._item_ball([47, 48], 'ULTRABALL', 'Item 632 UltraBall'))
    E.append(P6A._hidden_item([36, 15], 'NUGGET', 'Hidden 632 Nugget'))

    P6A._seal_cells(Lr, TID_SHORE, [(36, 10), (35, 21), (36, 21), (32, 43), (65, 24), (8, 37)])
    PG.guard(Lr, TID_SHORE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SHORE, E, start=(2, 40), label='632 The Kneeling Stones',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 40), (2, 40), (36, 51), (36, 53), (36, 22), (36, 11)],
    )

    spec = {
        'id': 632,
        'name': 'The Kneeling Stones',
        'parent': 620,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Wind - Isenmar', 'bgs_volume': 50},
        'field': 'DESERT',
        'tone': [20, 6, -14, 4],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_632,
            'BattleBack': 'sand',
        },
        'biome': 'desert',
        'rubric': True,
        'tileset': TID_SHORE,
        'events': E,
    }
    P6A._write_spec(632, Lr, spec, '632_the_kneeling_stones.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_ossaria_highlands.py (Batch 6F): 632 The Kneeling Stones (72x54, TS 56, cx=36 exact symmetry, live <-> 620 & 621).\n')
    return Lr


def build_all():
    print('=== Building Batch 6F Part A: Ossaria & Crown Road Highlands (602, 603, 621, 632) ===')
    out = {}
    out[602] = build_602()
    out[603] = build_603()
    out[621] = build_621()
    out[632] = build_632()
    print('=== Part A COMPLETE (4/4 Highlands maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
