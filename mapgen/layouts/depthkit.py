#!/usr/bin/env python3
"""mapgen/layouts/depthkit.py — Prismfall v2 Universal Cast Shadow, Wall-Base AO & Tall Cliff Kit.

Uses ALREADY-OWNED translucent shadow overlay tiles in `PF Rejuv.png` (Tilesets 50..61),
verified directly against the tileset PNG alpha channel and `Tilesets` passage/priority
tables before placement:

  * Ground Cast Shadows (pas=0x00, pri=0, tag=0, alpha=118 — render cleanly UNDER sprites!):
      - 3x3 Rounded Shadow 9-Slice: 17093..17095 (NW/N/NE), 17101..17103 (W/C/E), 17109..17111 (SW/S/SE)
      - East Building Drop Shadow Strip (flush-left, crisp rounded right caps):
          17095 (top NE cap) -> 17103 (vertical mid) -> 17111 (bottom SE cap)
      - Smooth Wall-Base & Cliff-Base AO Gradient (10px soft top-to-bottom fade, pas=0x00, pri=0):
          24033 (soft AO, max_a=110) and 25851 (deeper urban/cliff AO, max_a=120)
      - Full-Width Ground Under-Bridge Shadow: 17109 / 17110 / 17111 (pri=0) and 17397 (a=106)
      - West-Edge Trim Shadow: 17207 (right-aligned 8px shadow strip, pas=0x00, pri=0, a=148)

  * Water-Safe Under-Bridge Shadows (pas=0x00, pri=1, tag=0, alpha=127):
      - 14429..14447 (3x3 rounded shadow 9-slice, 14438 full fill, 14445..14447 bottom caps)
      - Because pri=1 > 0 and pas=0x00, Essentials' `playerPassable?` skips right through to
        Layer 0 water (keeping water 100% surfable & impassable on foot, 0 passguard hits!).

  * Mathematical Zero-Regression Passability Guarantee:
      - `apply_cast_shadows(...)` computes `passability_map(Lr_before, tid)` on every cell
        (full 4-bit directional passage + 0x80 counter bit + terrain tag) and ASSERTS
        `passability_map(Lr_after, tid) == passability_map(Lr_before, tid)` on 100% of cells!

  * Tall Multi-Tier Cliff Extrusion (`4..6` rows) for `rkit.py`:
      - `extend_cliff_rows(kit_name, total_rows=5)` builds clean 4-6 row cliff/retaining wall
        kits by repeating the mid-face row tuple between the lit lip and shaded foot.
"""
import os
import re
import sys

import numpy as np
from PIL import Image

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import render as R
import passguard as PG
import rcompose as RC
import rkit as K

# =============================================================================
# 1. Verified PF Rejuv (TS 50..61) Shadow Tile Constants
# =============================================================================
# Pri=0 ground shadow 9-slice (alpha=118, renders cleanly UNDER player/NPC feet!)
SHAD_9_GROUND = (
    (17093, 17094, 17095),
    (17101, 17102, 17103),
    (17109, 17110, 17111),
)
# Pri=1 overlay shadow 9-slice (alpha=127, passability-transparent over water!)
SHAD_9_OVER = (
    (14429, 14430, 14431),
    (14437, 14438, 14439),
    (14445, 14446, 14447),
)

SHAD_EAST_TOP = 17095       # Flush-left against building east wall, rounded NE corner (pri=0)
SHAD_EAST_MID = 17103       # Flush-left against building east wall, straight E edge (pri=0)
SHAD_EAST_BOT = 17111       # Flush-left against building east wall, rounded SE corner (pri=0)
SHAD_WEST_EDGE = 17207      # Right-aligned 8px shadow strip (pri=0, a=148)
SHAD_FULL_GROUND = 17102    # Full-tile ground shadow (pri=0, a=118)
SHAD_BRIDGE_GROUND = 17397  # Crisp bottom-edged ground shadow (pri=0, a=106)
SHAD_FULL_OVER = 14438      # Full-tile water-safe shadow (pri=1, a=127)
SHAD_AO_SOFT = 24033        # Smooth 10px top-down gradient AO (pri=0, max_a=110)
SHAD_AO_DEEP = 25851        # Deeper 10px top-down gradient AO (pri=0, max_a=120)

ALL_SHADOW_TILES = (
    14429, 14430, 14431, 14437, 14438, 14439, 14445, 14446, 14447,
    17093, 17094, 17095, 17101, 17102, 17103, 17109, 17110, 17111,
    17207, 17397, 24033, 25851,
)
ALL_SHADOW_SET = frozenset(ALL_SHADOW_TILES)
# Built-in PF Rejuv 16px cliff-foot AO tiles (e.g., Cindervault's 23764); skip double-painting AO over these.
EXISTING_AO_TILES = frozenset((23665, 23764, 23863, 23984))
# Verified PF Rejuv wooden river-bridge & harbour-pier deck tiles (identical across TS 50..61).
_EXTRA_BRIDGE_DECK_TILES = frozenset((4937, 4953, 7965, 7972, 7973, 7974, 7981))
SURF_TAGS = frozenset((5, 6, 7))  # DeepWater, StillWater, Water

_VERIFY_CACHE = {}
_STAMP_CACHE = {}
_KIT_BASE_CACHE = {}
_BRIDGE_TILE_CACHE = {}
_STAIR_TILE_CACHE = {}


# =============================================================================
# 2. Direct Tileset PNG + Metadata Verification
# =============================================================================
def verify_shadow_tiles(tid=55):
    """Verify exact passage (0x00), priority (0 for ground shadows, 1 for water-safe
    14429..14447), terrain_tag (0), dark RGB, and translucent alpha directly from
    `PF Rejuv.png` and `Tilesets` metadata.

    Returns dict[tile_id -> dict(pas, pri, tag, cov, mean_alpha, max_alpha, mean_rgb)].
    Raises AssertionError if any shadow tile fails verification.
    """
    if tid in _VERIFY_CACHE:
        return _VERIFY_CACHE[tid]

    ts = R.tilesets()[tid]
    sheet_path = R.gfx('Tilesets', ts['tileset_name'])
    assert sheet_path and os.path.exists(sheet_path), f'depthkit: tileset PNG missing for TS {tid}!'
    arr = np.array(Image.open(sheet_path).convert('RGBA'))
    pas, pri, tag = ts['passages'], ts['priorities'], ts['terrain_tags']

    ground_pri0 = {17093, 17094, 17095, 17101, 17102, 17103, 17109, 17110, 17111, 17207, 17397, 24033, 25851}
    over_pri1 = {14429, 14430, 14431, 14437, 14438, 14439, 14445, 14446, 14447}

    report = {}
    for t in ALL_SHADOW_TILES:
        assert t < len(pas), f'depthkit: tile {t} out of range for TS {tid} (len={len(pas)})'
        p = int(pas[t])
        pr = int(pri[t])
        tg = int(tag[t]) if t < len(tag) else 0
        assert p == 0x00, f'depthkit: shadow tile {t} on TS {tid} has pas=0x{p:02x} != 0x00!'
        assert tg == 0, f'depthkit: shadow tile {t} on TS {tid} has tag={tg} != 0!'
        if t in ground_pri0:
            assert pr == 0, f'depthkit: ground shadow tile {t} on TS {tid} has pri={pr} != 0!'
        elif t in over_pri1:
            assert pr == 1, f'depthkit: overlay shadow tile {t} on TS {tid} has pri={pr} != 1!'

        idx = t - 384
        sx, sy = (idx % 8) * 32, (idx // 8) * 32
        cell = arr[sy:sy + 32, sx:sx + 32]
        assert cell.shape == (32, 32, 4), f'depthkit: tile {t} out of PNG bounds!'
        a = cell[:, :, 3]
        nz = a > 0
        assert nz.any(), f'depthkit: shadow tile {t} is completely empty!'
        max_a = int(a.max())
        mean_a = float(a[nz].mean())
        mean_rgb = [int(round(v)) for v in cell[nz, :3].mean(axis=0)]
        assert 20 <= max_a <= 200, f'depthkit: shadow tile {t} is not translucent (max_a={max_a})!'
        assert max(mean_rgb) <= 40, f'depthkit: shadow tile {t} is not dark shadow RGB ({mean_rgb})!'
        report[t] = {
            'pas': p, 'pri': pr, 'tag': tg,
            'cov': round(float(nz.mean()), 3),
            'mean_alpha': round(mean_a, 1),
            'max_alpha': max_a,
            'mean_rgb': mean_rgb,
        }

    _VERIFY_CACHE[tid] = report
    return report


# =============================================================================
# 3. Exact Essentials Passability Map (Full 4-Bit Directional + Counter + Tag)
# =============================================================================
def passability_map(Lr, tid):
    """Compute exact (H, W, 3) Essentials passability signature for every cell:
      channel 0: effective 4-bit directional passage bits (0x00..0x0f)
      channel 1: counter bit (0x00 or 0x80)
      channel 2: effective top non-zero terrain tag
    Matches Pokémon Essentials v21.1 Game_Map#passable? & terrain_tag lookup.
    """
    ts = R.tilesets()[tid]
    pas = np.asarray(ts['passages'], dtype=np.int32)
    pri = np.asarray(ts['priorities'], dtype=np.int32)
    tag = np.asarray(ts['terrain_tags'], dtype=np.int32)
    L = np.asarray(Lr, dtype=np.int32)
    _, H, W = L.shape

    eff_pass = np.zeros((H, W), dtype=np.int32)
    eff_cnt = np.zeros((H, W), dtype=np.int32)
    eff_tag = np.zeros((H, W), dtype=np.int32)
    done_pass = np.zeros((H, W), dtype=bool)

    max_p = len(pas)
    max_t = len(tag)
    for z in (2, 1, 0):
        t = L[z]
        valid = (t > 0) & (t < max_p)
        tv = np.where(valid, t, 0)
        tg = np.where(valid & (tv < max_t), tag[np.minimum(tv, max_t - 1)], 0)

        # First non-zero terrain_tag top-down
        need_tag = valid & (eff_tag == 0) & (tg != 0)
        eff_tag[need_tag] = tg[need_tag]

        # Neutral (13) and Bridge (15) are ignored by off-bridge passability
        neutral = (tg == 13) | (tg == 15)
        active = valid & ~neutral

        p_val = np.where(active, pas[tv], 0)
        pr_val = np.where(active, pri[tv], 0)
        eff_cnt |= (p_val & 0x80)

        live = active & ~done_pass
        p4 = p_val & 0x0f
        solid = live & (p4 == 0x0f)
        eff_pass[solid] = 0x0f
        done_pass |= solid

        ground_stop = live & ~solid & (pr_val == 0)
        eff_pass[ground_stop] = p4[ground_stop]
        done_pass |= ground_stop

    return np.stack([eff_pass, eff_cnt, eff_tag], axis=-1)


# =============================================================================
# 4. Smart Auto-Detectors (Buildings, Cliff/Retaining Walls, Bridges, Props)
# =============================================================================
_NON_BUILDING_RE = re.compile(
    r'^(nt_|tr_|pf_g_|kf_tree|ice_|wb_elder|cs_|lm_sun|lm_pool|'
    r'lm_rug|mn_rug|gp\d|gr_|brine|brp|brg|brx|bw_|sb_|fw_log|fw_fall|'
    r'gl_field|gl_graves|gd_wave|ak_boulder|ak_rock)|'
    r'(fountain|hounds|statue|monument|stall|well|gazebo|cart|wagon|ship|boat|pool|basin)',
    re.I,
)
_BRIDGE_RE = re.compile(r'bridge|pier|boardwalk|jetty|deck|^bw_|^sb_|walkway|overpass|quay_d', re.I)
_PROP_RE = re.compile(
    r'statue|hounds|fountain|pillar|col$|_col_|obelisk|lamp|lantern|brazier|ring$|viewer$|signpost|news$|monument|totem|shrine',
    re.I,
)


def _ensure_all_kits():
    """Import lumenkit so lmw/cvZ/cvY/cvQ are registered in rkit.KITS."""
    try:
        import lumenkit  # noqa: F401
    except Exception:
        pass


def _resolve_stamp_catalog(tid):
    if tid in _STAMP_CACHE:
        return _STAMP_CACHE[tid]
    ts = R.tilesets()[tid]
    pas = ts['passages']
    b_stamps = []
    p_stamps = []
    for name, st in K.STAMPS.items():
        w, h = int(st['w']), int(st['h'])
        raw = np.array(st['layers'], dtype=np.int32)
        res = RC.resolve(raw, tid)
        if w >= 4 and h >= 4 and not _NON_BUILDING_RE.search(name):
            # Must contain solid structural body tiles (not flat rugs/water)
            nz = res[1:]
            solid_cnt = sum(1 for t in nz.flatten() if 0 < t < len(pas) and (pas[t] & 0x0f) == 0x0f)
            if solid_cnt >= 4:
                anchors = []
                for dy in range(h):
                    for dx in range(w):
                        for z in (1, 2):
                            t = int(res[z, dy, dx])
                            if t >= 384:
                                anchors.append((z, dy, dx, t))
                if anchors:
                    pick = [anchors[0], anchors[len(anchors) // 2], anchors[-1]]
                    b_stamps.append({
                        'name': name, 'w': w, 'h': h, 'res': res,
                        'anchors': pick, 'door': st.get('door'),
                    })
        elif 1 <= w <= 5 and 2 <= h <= 5 and _PROP_RE.search(name):
            anchors = []
            for dy in range(h):
                for dx in range(w):
                    for z in (1, 2):
                        t = int(res[z, dy, dx])
                        if t >= 384:
                            anchors.append((z, dy, dx, t))
            if anchors:
                p_stamps.append({'name': name, 'w': w, 'h': h, 'res': res, 'anchors': anchors})

    b_stamps.sort(key=lambda s: -(s['w'] * s['h']))
    _STAMP_CACHE[tid] = (b_stamps, p_stamps)
    return b_stamps, p_stamps


def _kit_base_tiles(tid):
    """Return set of resolved tile IDs for the bottom (foot) row of EVERY rkit/lumenkit cliff & retaining wall kit."""
    if tid in _KIT_BASE_CACHE:
        return _KIT_BASE_CACHE[tid]
    _ensure_all_kits()
    tiles = set()
    for kname, kd in K.KITS.items():
        if not kd or not kd.get('rows'):
            continue
        bot_row = list(kd['rows'][-1])
        alt = kd.get('alt') or {}
        for t in list(bot_row):
            if t in alt:
                bot_row.append(alt[t][0])
        arr = np.array(bot_row, dtype=np.int32).reshape(1, 1, -1)
        res = RC.resolve(arr, tid)
        for t in res.flatten():
            if int(t) >= 384:
                tiles.add(int(t))
    _KIT_BASE_CACHE[tid] = tiles
    return tiles


def _stair_tiles(tid):
    """Return set of resolved stair tile IDs so wall-base AO never paints across staircase landings."""
    if tid in _STAIR_TILE_CACHE:
        return _STAIR_TILE_CACHE[tid]
    _ensure_all_kits()
    tiles = set()
    for name, st in K.STAMPS.items():
        if 'stair' in name.lower():
            res = RC.resolve(np.array(st['layers'], dtype=np.int32), tid)
            for t in res.flatten():
                if int(t) >= 384:
                    tiles.add(int(t))
    _STAIR_TILE_CACHE[tid] = tiles
    return tiles


def _bridge_tiles(tid):
    """Return set of resolved bridge / pier / deck tile IDs."""
    if tid in _BRIDGE_TILE_CACHE:
        return _BRIDGE_TILE_CACHE[tid]
    tiles = set(_EXTRA_BRIDGE_DECK_TILES)
    for name, st in K.STAMPS.items():
        if _BRIDGE_RE.search(name):
            res = RC.resolve(np.array(st['layers'], dtype=np.int32), tid)
            for t in res.flatten():
                if int(t) >= 384:
                    tiles.add(int(t))
    _BRIDGE_TILE_CACHE[tid] = tiles
    return tiles


def _bridge_mask(L, tid, pmap=None):
    """Return (H, W) bool mask of bridge / pier / boardwalk deck cells."""
    _, H, W = L.shape
    ts = R.tilesets()[tid]
    tag = ts['terrain_tags']
    bset = _bridge_tiles(tid)
    if pmap is None:
        pmap = passability_map(L, tid)

    is_br = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            # Pier/bridge planks on L0 (even when a corner mooring post sits on L1)
            if int(L[0, y, x]) in _EXTRA_BRIDGE_DECK_TILES:
                is_br[y, x] = True
                continue
            if (int(pmap[y, x, 0]) & 0x0f) == 0x0f:
                continue
            for z in (0, 1, 2):
                t = int(L[z, y, x])
                if t <= 0:
                    continue
                if t in bset or (t < len(tag) and tag[t] == 15):
                    is_br[y, x] = True
                    break
    return is_br


def detect_buildings(Lr, tid):
    """Auto-detect placed buildings from `rkit.STAMPS` resolved to `tid`.
    Returns (building_rects, door_front_pts) where:
      building_rects = [(bx, by, bw, bh), ...]
      door_front_pts = set of (door_x, door_y + 1) cells directly south of doors.
    """
    L = np.asarray(Lr, dtype=np.int32)
    _, H, W = L.shape
    b_stamps, _ = _resolve_stamp_catalog(tid)
    present = set(int(x) for x in np.unique(L[1:]) if x >= 384)

    claimed = np.zeros((H, W), dtype=bool)
    rects = []
    door_fronts = set()

    for st in b_stamps:
        z0, dy0, dx0, t0 = st['anchors'][0]
        if t0 not in present:
            continue
        if any(a[3] not in present for a in st['anchors']):
            continue
        bw, bh = st['w'], st['h']
        res = st['res']
        ys, xs = np.where(L[z0] == t0)
        for ay, ax in zip(ys.tolist(), xs.tolist()):
            bx, by = ax - dx0, ay - dy0
            if bx < 0 or by < 0 or bx + bw > W or by + bh > H:
                continue
            ok_a = True
            for az, ady, adx, at in st['anchors'][1:]:
                if int(L[az, by + ady, bx + adx]) != at:
                    ok_a = False
                    break
            if not ok_a:
                continue
            sub = L[1:3, by:by + bh, bx:bx + bw]
            sref = res[1:3]
            nz = sref > 0
            tot = int(nz.sum())
            if tot == 0:
                continue
            matches = int((sub[nz] == sref[nz]).sum())
            if matches / tot < 0.72:
                continue
            if claimed[by:by + bh, bx:bx + bw].mean() > 0.5:
                continue
            claimed[by:by + bh, bx:bx + bw] = True
            rects.append((bx, by, bw, bh))
            if st['door'] is not None:
                ddx, ddy = st['door']
                door_fronts.add((bx + ddx, by + ddy + 1))
                door_fronts.add((bx + ddx, by + ddy))

    return rects, door_fronts


def detect_cliff_bases(Lr, tid):
    """Auto-detect cliff & retaining-wall base cells (x, y) whose south cell (x, y+1) is open floor or water."""
    L = np.asarray(Lr, dtype=np.int32)
    _, H, W = L.shape
    base_set = _kit_base_tiles(tid)
    stair_set = _stair_tiles(tid)
    if not base_set:
        return []
    pmap = passability_map(L, tid)
    out = []
    for y in range(H - 1):
        for x in range(W):
            if any(int(L[z, y, x]) in base_set for z in (0, 1, 2)):
                is_floor = (pmap[y + 1, x, 0] == 0 and pmap[y + 1, x, 2] == 0)
                is_water = (int(pmap[y + 1, x, 2]) in SURF_TAGS)
                if not (is_floor or is_water):
                    continue
                if any(int(L[z, y + 1, x]) in stair_set for z in (0, 1, 2)):
                    continue
                out.append((x, y))
    return out


def detect_bridges(Lr, tid):
    """Auto-detect bridge / pier spans whose south edge drops into water (tag 5/6/7)."""
    L = np.asarray(Lr, dtype=np.int32)
    _, H, W = L.shape
    pmap = passability_map(L, tid)
    is_br = _bridge_mask(L, tid, pmap)

    rects = []
    for y in range(H - 1):
        x = 0
        while x < W:
            south_water = int(pmap[y + 1, x, 2]) in SURF_TAGS
            if is_br[y, x] and not is_br[y + 1, x] and south_water:
                x0 = x
                while x < W and is_br[y, x] and not is_br[y + 1, x] and int(pmap[y + 1, x, 2]) in SURF_TAGS:
                    x += 1
                if x - x0 >= 2:
                    rects.append((x0, y, x - x0, 1))
            else:
                x += 1
    return rects


def detect_props(Lr, tid):
    """Auto-detect freestanding statues, fountains, columns, obelisks, and signposts for subtle ground anchoring."""
    L = np.asarray(Lr, dtype=np.int32)
    _, H, W = L.shape
    _, p_stamps = _resolve_stamp_catalog(tid)
    present = set(int(x) for x in np.unique(L[1:]) if x >= 384)
    pts = []
    seen = set()
    for st in p_stamps:
        z0, dy0, dx0, t0 = st['anchors'][-1]
        if t0 not in present:
            continue
        bw, bh = st['w'], st['h']
        res = st['res']
        ys, xs = np.where(L[z0] == t0)
        for ay, ax in zip(ys.tolist(), xs.tolist()):
            bx, by = ax - dx0, ay - dy0
            if bx < 0 or by < 0 or bx + bw > W or by + bh > H:
                continue
            sub = L[1:3, by:by + bh, bx:bx + bw]
            sref = res[1:3]
            nz = sref > 0
            if nz.any() and (sub[nz] == sref[nz]).mean() >= 0.80:
                for dx in range(bw):
                    pt = (bx + dx, by + bh - 1)
                    if pt not in seen:
                        seen.add(pt)
                        pts.append(pt)
    return pts


# =============================================================================
# 5. Core Universal Shadow Pass: apply_cast_shadows(...)
# =============================================================================
def apply_cast_shadows(
    Lr,
    tid,
    building_rects=(),
    cliff_base_rows=(),
    bridge_rects=(),
    prop_pts=(),
    avoid_pts=(),
    auto_detect=False,
    ao_tile=SHAD_AO_SOFT,
    wall_ao_tile=SHAD_AO_DEEP,
    east_shadows=True,
    building_south_ao=True,
    cliff_ao=True,
    bridge_shadows=True,
    prop_shadows=True,
    water_cliff_shadows=True,
    in_place=False,
):
    """Apply translucent cast ground shadows & wall-base AO to a PF Rejuv map (TS 50..61).

    Features:
      * East-side drop shadows (`17095 / 17103 / 17111`, pri=0) beside every building
      * Smooth foundation AO (`24033`) south of buildings (automatically skipping doorways!)
      * Smooth wall-base AO (`25851` / `24033`) on the 1 walkable tile south of every cliff/retaining wall
        (and water-safe `14446` pri=1 water shadow below coastal quays/sea-cliffs!)
      * Bridge under-shadows (`14438 / 14445..14447` pri=1 over open water; `17109..17111` pri=0 over ground)
      * Subtle prop contact AO (`24033`) south of freestanding statues/fountains/pillars/signposts
      * `auto_detect=True` automatically finds buildings, cliffs/retaining walls, bridges, and props
        on existing compiled maps (e.g. 140, 180, 280, 340)!
      * GUARANTEES ZERO passability regressions (hard asserts `passability_map` equality!).

    Returns (Lr_out, stats_dict).
    """
    verify_shadow_tiles(tid)
    ts = R.tilesets()[tid]
    pri = ts['priorities']
    tag = ts['terrain_tags']
    L = Lr if in_place else np.array(Lr, dtype=np.int32, copy=True)
    _, H, W = L.shape

    p_before = passability_map(L, tid)
    pg_before = len(PG.hits(L, ts, list(avoid_pts)))
    stair_set = _stair_tiles(tid)

    b_rects = list(building_rects)
    avoid = set(avoid_pts)
    cliff_cells = []
    for item in cliff_base_rows:
        if len(item) == 3:
            x0, x1, yb = item
            for x in range(x0, x1 + 1):
                cliff_cells.append((x, yb))
        elif len(item) == 2:
            cliff_cells.append((int(item[0]), int(item[1])))
    br_rects = list(bridge_rects)
    p_pts = list(prop_pts)

    if auto_detect:
        det_b, det_doors = detect_buildings(L, tid)
        b_rects.extend(det_b)
        avoid.update(det_doors)
        cliff_cells.extend(detect_cliff_bases(L, tid))
        br_rects.extend(detect_bridges(L, tid))
        p_pts.extend(detect_props(L, tid))

    skip_tiles = ALL_SHADOW_SET | EXISTING_AO_TILES | stair_set

    def _free_ground_layer(x, y):
        if not (0 <= x < W and 0 <= y < H):
            return None
        if (x, y) in avoid:
            return None
        if int(L[0, y, x]) == 0:
            return None
        if p_before[y, x, 0] != 0 or p_before[y, x, 1] != 0 or p_before[y, x, 2] != 0:
            return None
        if any(int(L[z, y, x]) in skip_tiles for z in (0, 1, 2)):
            return None
        l1 = int(L[1, y, x])
        l2 = int(L[2, y, x])
        if l1 == 0 and l2 == 0:
            return 1
        if l2 == 0:
            # Never place a pri=0 ground shadow on L2 above an overhead pri>0 canopy/arch tile on L1
            if l1 > 0 and l1 < len(pri) and int(pri[l1]) > 0:
                return None
            return 2
        return None

    def _free_water_layer(x, y):
        if not (0 <= x < W and 0 <= y < H):
            return None
        if (x, y) in avoid:
            return None
        if int(p_before[y, x, 2]) not in SURF_TAGS:
            return None
        l1 = int(L[1, y, x])
        l2 = int(L[2, y, x])
        if l2 != 0:
            return None
        # Only paint over open unobstructed water (allow water autotiles < 384 on L1, never boats/ships/rocks >= 384!)
        if l1 != 0 and not (l1 < 384 and l1 < len(tag) and int(tag[l1]) in SURF_TAGS):
            return None
        return 2

    stats = {'east_building': 0, 'building_ao': 0, 'cliff_ao': 0, 'bridge': 0, 'prop_ao': 0}
    cliff_water_ao = 0

    # --- Pass A: East-Side Building Cast Shadows + South Foundation AO ---
    if east_shadows or building_south_ao:
        for bx, by, bw, bh in b_rects:
            if east_shadows:
                sx = bx + bw
                if 1 <= sx < W:
                    run = []
                    y_start = max(0, by + 1)
                    y_end = min(H - 1, by + bh - 1)
                    for y in range(y_start, y_end + 1):
                        # Only cast an east drop shadow when the adjacent west cell actually has a building wall/roof tile!
                        has_wall = (int(L[1, y, sx - 1]) >= 384 or int(L[2, y, sx - 1]) >= 384)
                        z = _free_ground_layer(sx, y) if has_wall else None
                        if z is not None:
                            run.append((y, z))
                        else:
                            if len(run) >= 2 or (len(run) == 1 and run[0][0] == y_end):
                                _paint_east_run(L, sx, run)
                                stats['east_building'] += len(run)
                            run = []
                    if len(run) >= 2 or (len(run) == 1 and run[0][0] == y_end):
                        _paint_east_run(L, sx, run)
                        stats['east_building'] += len(run)

            if building_south_ao:
                sy = by + bh
                if 1 <= sy < H:
                    for x in range(max(0, bx), min(W, bx + bw)):
                        has_base = (int(L[1, sy - 1, x]) >= 384 or int(L[2, sy - 1, x]) >= 384)
                        z = _free_ground_layer(x, sy) if has_base else None
                        if z is not None:
                            L[z, sy, x] = ao_tile
                            stats['building_ao'] += 1

    # --- Pass B: Cliff & Retaining Wall Base AO Gradient (+ Quay Water Shadows) ---
    if cliff_ao:
        for cx, cy in cliff_cells:
            sy = cy + 1
            if not (0 <= cx < W and 0 <= cy < H and 0 <= sy < H):
                continue
            # Only cast cliff-base AO when (cx, cy) actually holds a solid cliff/wall tile (>= 384),
            # never below waterfall cascades (autotiles < 384 on L1) or empty water!
            c_l1, c_l2 = int(L[1, cy, cx]), int(L[2, cy, cx])
            if c_l1 < 384 and c_l2 < 384:
                continue
            z = _free_ground_layer(cx, sy)
            if z is not None:
                L[z, sy, cx] = wall_ao_tile
                stats['cliff_ao'] += 1
            elif water_cliff_shadows:
                zw = _free_water_layer(cx, sy)
                if zw is not None:
                    L[zw, sy, cx] = 14446
                    stats['cliff_ao'] += 1
                    cliff_water_ao += 1

    # --- Pass C: Bridge & Pier Under-Shadows (South Edge Strictly Over Open Water) ---
    if bridge_shadows:
        for bx, by, bw, bh in br_rects:
            sy = by + bh
            if not (0 <= sy < H):
                continue
            for idx, x in enumerate(range(max(0, bx), min(W, bx + bw))):
                is_l = (idx == 0)
                is_r = (idx == bw - 1)
                zw = _free_water_layer(x, sy)
                if zw is not None:
                    L[zw, sy, x] = 14445 if (is_l and not is_r) else (14447 if (is_r and not is_l) else 14446)
                    stats['bridge'] += 1

    # --- Pass D: Standalone Prop Grounding AO ---
    if prop_shadows:
        for px, py in p_pts:
            sy = py + 1
            z = _free_ground_layer(px, sy)
            if z is not None:
                L[z, sy, px] = ao_tile
                stats['prop_ao'] += 1

    # --- HARD VERIFICATION: 0 Passability Regressions & 0 New Passguard Hits! ---
    p_after = passability_map(L, tid)
    assert np.array_equal(p_before, p_after), (
        f'depthkit: passability regression detected on TS {tid}! '
        f'diff_cells={int((p_before != p_after).any(axis=-1).sum())}'
    )
    pg_after = len(PG.hits(L, ts, list(avoid_pts)))
    assert pg_after <= pg_before, f'depthkit: introduced {pg_after - pg_before} new passguard hit(s) on TS {tid}!'

    stats['total'] = stats['east_building'] + stats['building_ao'] + stats['cliff_ao'] + stats['bridge'] + stats['prop_ao']
    stats['cliff_water_ao'] = cliff_water_ao
    stats['buildings_detected'] = len(b_rects)
    stats['cliff_bases_detected'] = len(cliff_cells)
    stats['bridges_detected'] = len(br_rects)
    stats['passability_diffs'] = 0
    stats['new_passguard_hits'] = max(0, pg_after - pg_before)
    return L, stats


def _paint_east_run(L, sx, run):
    """Paint a contiguous vertical east-side building drop shadow with rounded NE/SE caps."""
    n = len(run)
    for idx, (y, z) in enumerate(run):
        if n == 1:
            t = SHAD_EAST_BOT
        elif idx == 0:
            t = SHAD_EAST_TOP
        elif idx == n - 1:
            t = SHAD_EAST_BOT
        else:
            t = SHAD_EAST_MID
        L[z, y, sx] = t


# =============================================================================
# 6. Tall Cliff Extrusion Helpers (`4..6` Row Cliffs for `rkit.py` Maps!)
# =============================================================================
def extend_cliff_rows(kit_name, total_rows=5, register_as=None):
    """Build a tall 4..7-row cliff / retaining-wall kit from any `rkit.KITS` entry
    by keeping `rows[0]` (lit upper lip), repeating the mid-face row(s) cleanly,
    and keeping `rows[-1]` (shaded foot base).

    Example:
        # Upgrade Lucent's 3-row `lmw` or Sheridan's `sh` into a dramatic 5-row drop!
        kit5 = depthkit.extend_cliff_rows('sh', total_rows=5, register_as='sh5')
        m.kit = 'sh5'
        m.cliffs()
    """
    _ensure_all_kits()
    if kit_name not in K.KITS or not K.KITS[kit_name]:
        raise KeyError(f'depthkit.extend_cliff_rows: unknown cliff kit {kit_name!r} (available: {sorted(K.KITS)})')
    if total_rows < 3 or total_rows > 8:
        raise ValueError(f'total_rows must be in 3..8, got {total_rows}')

    base = K.KITS[kit_name]
    src_rows = list(base['rows'])
    lip = src_rows[0]
    foot = src_rows[-1]
    mids = src_rows[1:-1] if len(src_rows) >= 3 else [src_rows[0]]

    n_mid = total_rows - 2
    new_rows = [lip] + [mids[i % len(mids)] for i in range(n_mid)] + [foot]

    out = dict(base)
    out['rows'] = new_rows
    if register_as:
        K.KITS[register_as] = out
    return out


def extract_cliff_base_cells(rmap):
    """Given an `rkit.RMap` after `m.cliffs()` has run, return exact `[(x, y_base), ...]`
    coordinates of every south-facing cliff foot cell to pass directly into
    `apply_cast_shadows(..., cliff_base_rows=...)`.
    """
    pieces = getattr(rmap, 'pieces', None) or {}
    kitof = (
        (lambda h: K.KITS[rmap.kit.get(h, rmap.kit.get('default', 'sh'))])
        if isinstance(rmap.kit, dict)
        else (lambda h: K.KITS[rmap.kit])
    )
    out = []
    for (x, y), (kind, k, h) in pieces.items():
        if kind == 'row' and k == len(kitof(h)['rows']) - 1:
            out.append((x, y))
    return out


if __name__ == '__main__':
    # Self-test: verify shadow tiles across PF Rejuv tilesets + test tall cliff extension
    for tid in (50, 55, 56, 58, 59, 60):
        rep = verify_shadow_tiles(tid)
        print(f'TS {tid}: verified {len(rep)} shadow tiles '
              f'(17095 a={rep[17095]["mean_alpha"]} pri={rep[17095]["pri"]}, '
              f'24033 a={rep[24033]["mean_alpha"]} pri={rep[24033]["pri"]}, '
              f'14438 a={rep[14438]["mean_alpha"]} pri={rep[14438]["pri"]})')

    k5 = extend_cliff_rows('sh', total_rows=5, register_as='sh5_test')
    assert len(k5['rows']) == 5
    k6 = extend_cliff_rows('rw', total_rows=6, register_as='rw6_test')
    assert len(k6['rows']) == 6
    print('Tall cliff kits verified: sh->5 rows, rw->6 rows!')
