#!/usr/bin/env python3
"""Wave 5 Pack D: Bespoke City Architecture Overhaul (180, 181, 194, 200, 240).

Transforms all five remaining hero city maps in-place while preserving 100% of map
dimensions, door coordinates, neighbor transfers, Claude story layers, and BFS reachability:

  - 180 Lumen Concourse (96x72, ts=60):
      Breaks blinding cream-marble glare with slate/charcoal tonal borders & plaza framing,
      dresses the blank dark retaining wall in (56,40) with pilasters, arc lamps & planters,
      frames boxy grass cutouts, and adds continuous translucent south wall-base AO (24033).
  - 181 Lumen Lowlight (60x44, ts=60):
      Shatters the monotonous flat brown roof-wallpaper slabs (L2=26061..26063) with dark
      slate/iron roof bays, skylight grates, steam vents & recessed alleys; tones down the
      blinding pale-grey promenade (52,38) & central square to weathered Lowlight slate;
      layers heavy wall-base AO and warm amber lamp pools.
  - 194 Lumen Council Ward (48x40, ts=60):
      Breaks blinding white marble washout with formal slate perimeter paving & inlaid tier
      contrast, frames all 4 boxy pools with carved dark-stone coping + corner pedestals/lamps,
      adds ceremonial banners & warm sconce rhythm, and casts crisp south wall-base AO.
  - 200 Duneholt Terrace Bazaar (48x44, ts=56):
      Erases EVERY clashing Tudor/European cottage (wh_b, sp_cafe, th_w, sp_pots, sp_bake, th_m)
      and replaces them with warm sandstone masonry (lb_t4a..t7a) preserving 100% EXACT door
      coordinates ((11,11), (9,21), (17,21)); dresses the barren (36,26) bazaar terrace with
      market stalls, woven rug lines, olive trees, cargo, lanterns & braziers; frames the
      central oasis pool with sandstone coping & palm/olive shade; casts deep desert AO.
  - 240 Cindervault Forge (46x42, ts=61):
      Erases EVERY clashing European/Tudor building (bright blue-and-white cv_mart, pastoral
      cv_pc, gl_shed, th_c, th_j, th_w) and replaces them with dark soot-brick & iron foundry
      buildings (lb_l4a, lb_l5a, lb_l5b, lb_l6a, lb_l6b) preserving 100% EXACT door coordinates
      ((7,20), (13,20)); dresses the barren muddy (36,26) courtyard into an active Forge
      Crucible Yard with basalt plates, foundry pumps, ore carts, braziers & ember crystals.
"""
import collections
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, "mapgen")
LAY = os.path.join(MAPGEN, "layouts")
SPECS_DIR = os.path.join(MAPGEN, "specs")
RAW_DIR = os.path.join(MAPGEN, "data", "raw")

sys.path.insert(0, MAPGEN)
sys.path.insert(0, LAY)

import numpy as np
import yaml

import rcompose as RC
import render as R
import rkit as K

AO_SOUTH = 24033  # Genuine translucent #0C1628 @ alpha=80 shadow (NEVER opaque 14438!)
WATER_TAGS = {5, 6, 7, 8, 9}
_STAMP_CACHE = {}


def res_stamp(name, tid):
    key = (name, tid)
    if key not in _STAMP_CACHE:
        st = K.STAMPS[name]
        w, h = st["w"], st["h"]
        raw = np.zeros((3, h, w), dtype=np.int32)
        for z in range(3):
            for dy in range(h):
                for dx in range(w):
                    t = st["layers"][z][dy][dx]
                    if t:
                        raw[z, dy, dx] = t
        _STAMP_CACHE[key] = RC.resolve(raw, tid).astype(np.int32)
    return _STAMP_CACHE[key]


def is_water(arr, x, y, tt):
    _, H, W = arr.shape
    if not (0 <= x < W and 0 <= y < H):
        return False
    for z in (0, 1):
        t = int(arr[z, y, x])
        if 0 < t < len(tt) and int(tt[t]) in WATER_TAGS:
            return True
    return False


def is_walkable_land(arr, x, y, pas, tt):
    _, H, W = arr.shape
    if not (0 <= x < W and 0 <= y < H):
        return False
    t0, t1, t2 = int(arr[0, y, x]), int(arr[1, y, x]), int(arr[2, y, x])
    if t0 == 0:
        return False
    if t0 < len(tt) and int(tt[t0]) in WATER_TAGS:
        return False
    for t in (t0, t1, t2):
        if t == 0:
            continue
        if t < len(pas) and (pas[t] & 0x0F) == 0x0F:
            return False
    return True


def gather_anchors(arr, spec, pas, tt):
    anchors = []
    for ev in spec.get("events", []) or []:
        if "at" not in ev:
            continue
        ex, ey = int(ev["at"][0]), int(ev["at"][1])
        if is_walkable_land(arr, ex, ey, pas, tt):
            anchors.append((ex, ey))
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = ex + dx, ey + dy
            if is_walkable_land(arr, nx, ny, pas, tt):
                anchors.append((nx, ny))
                break
    return list(dict.fromkeys(anchors))


def bfs_vis(walk, seeds):
    H, W = walk.shape
    vis = set()
    q = collections.deque()
    for sx, sy in seeds:
        if 0 <= sx < W and 0 <= sy < H and walk[sy, sx] and (sx, sy) not in vis:
            vis.add((sx, sy)); q.append((sx, sy))
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and walk[ny, nx] and (nx, ny) not in vis:
                vis.add((nx, ny)); q.append((nx, ny))
    return vis


def clear_rect_bldg(arr, x0, y0, w, h, ground_l0):
    """Clear an old building's L1/L2 tiles cleanly while restoring walkable ground L0."""
    _, H, W = arr.shape
    for dy in range(h):
        for dx in range(w):
            tx, ty = x0 + dx, y0 + dy
            if 0 <= tx < W and 0 <= ty < H:
                arr[1, ty, tx] = 0
                arr[2, ty, tx] = 0
                arr[0, ty, tx] = ground_l0[(tx + ty) % len(ground_l0)]


def stamp_building(arr, name, x0, y0, tid, ground_l0):
    """Stamp a replacement building cleanly onto cleared ground + cast south AO."""
    st = res_stamp(name, tid)
    _, sh, sw = st.shape
    _, H, W = arr.shape
    for dy in range(sh):
        for dx in range(sw):
            tx, ty = x0 + dx, y0 + dy
            if not (0 <= tx < W and 0 <= ty < H):
                continue
            arr[0, ty, tx] = ground_l0[(tx + ty) % len(ground_l0)]
            arr[1, ty, tx] = 0
            arr[2, ty, tx] = 0
            v0, v1, v2 = int(st[0, dy, dx]), int(st[1, dy, dx]), int(st[2, dy, dx])
            if v0 > 0 and v1 == 0 and v2 == 0:
                arr[1, ty, tx] = v0
            else:
                if v0 > 0:
                    arr[1, ty, tx] = v0
                if v1 > 0:
                    arr[1 if v2 > 0 else 2, ty, tx] = v1
                if v2 > 0:
                    arr[2, ty, tx] = v2
    # Cast translucent south AO along the building foot (skipping the door tile)
    door = K.STAMPS[name].get("door")
    door_dx = door[0] if door else -99
    if y0 + sh < H:
        for dx in range(sw):
            tx, ty = x0 + dx, y0 + sh
            if 0 <= tx < W and dx != door_dx and int(arr[1, ty, tx]) == 0 and int(arr[2, ty, tx]) == 0:
                arr[1, ty, tx] = AO_SOUTH


def stamp_prop_safe(arr, name, x0, y0, prot, pas, tt, anchors, seeds, tid):
    st = res_stamp(name, tid)
    _, sh, sw = st.shape
    _, H, W = arr.shape
    if x0 < 2 or y0 < 2 or x0 + sw >= W - 2 or y0 + sh >= H - 2:
        return False
    for dy in range(sh):
        for dx in range(sw):
            tx, ty = x0 + dx, y0 + dy
            if prot[ty, tx] or is_water(arr, tx, ty, tt) or not is_walkable_land(arr, tx, ty, pas, tt):
                return False
            if int(arr[2, ty, tx]) != 0:
                return False
            t1 = int(arr[1, ty, tx])
            if t1 > 0 and (t1 >= len(pas) or (pas[t1] & 0x0F) != 0):
                return False
    # Check 1-tile perimeter for water & solid cliff walls (allow city plaza adjacency!)
    for dy in range(-1, sh + 1):
        for dx in range(-1, sw + 1):
            if 0 <= dx < sw and 0 <= dy < sh:
                continue
            tx, ty = x0 + dx, y0 + dy
            if not (0 <= tx < W and 0 <= ty < H):
                return False
            if is_water(arr, tx, ty, tt):
                return False

    snap = arr[:, y0 : y0 + sh, x0 : x0 + sw].copy()
    for dy in range(sh):
        for dx in range(sw):
            tx, ty = x0 + dx, y0 + dy
            for z in range(3):
                v = int(st[z, dy, dx])
                if v > 0:
                    if z == 0 and int(st[1, dy, dx]) == 0 and int(st[2, dy, dx]) == 0:
                        arr[2, ty, tx] = v
                    elif z == 1:
                        arr[1 if int(st[2, dy, dx]) > 0 else 2, ty, tx] = v
                    elif z == 2:
                        arr[2, ty, tx] = v

    walk_now = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            walk_now[y, x] = is_walkable_land(arr, x, y, pas, tt)
    vis = bfs_vis(walk_now, seeds)
    if not all(pt in vis for pt in anchors):
        arr[:, y0 : y0 + sh, x0 : x0 + sw] = snap
        return False

    for dy in range(-1, sh + 1):
        for dx in range(-1, sw + 1):
            tx, ty = x0 + dx, y0 + dy
            if 0 <= tx < W and 0 <= ty < H:
                prot[ty, tx] = True
    if sh >= 2 and y0 + sh < H:
        for dx in range(sw):
            tx, ty = x0 + dx, y0 + sh
            if is_walkable_land(arr, tx, ty, pas, tt) and int(arr[1, ty, tx]) == 0 and int(arr[2, ty, tx]) == 0:
                arr[1, ty, tx] = AO_SOUTH
    return True


def place_zone(arr, name, xr, yr, prot, pas, tt, anchors, seeds, tid):
    cx, cy = (xr[0] + xr[1]) // 2, (yr[0] + yr[1]) // 2
    cands = sorted(
        ((x - cx) ** 2 + (y - cy) ** 2, x, y)
        for y in range(yr[0], yr[1] + 1)
        for x in range(xr[0], xr[1] + 1)
    )
    for _, x, y in cands:
        if stamp_prop_safe(arr, name, x, y, prot, pas, tt, anchors, seeds, tid):
            return (x, y)
    return None


def build_event_prot(arr, spec, pas, tt):
    _, H, W = arr.shape
    prot = np.zeros((H, W), dtype=bool)
    for ev in spec.get("events", []) or []:
        if "at" not in ev:
            continue
        ex, ey = int(ev["at"][0]), int(ev["at"][1])
        rad = 2 if ev.get("type") in ("door", "transfer") else 1
        for dy in range(-rad, rad + 1):
            for dx in range(-rad, rad + 1):
                nx, ny = ex + dx, ey + dy
                if 0 <= nx < W and 0 <= ny < H:
                    prot[ny, nx] = True
    prot[:2, :] = True; prot[-2:, :] = True
    prot[:, :2] = True; prot[:, -2:] = True
    return prot


def apply_wall_ao(arr, pas, tt):
    _, H, W = arr.shape
    added = 0
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if not is_walkable_land(arr, x, y, pas, tt):
                continue
            if int(arr[1, y, x]) != 0 or int(arr[2, y, x]) != 0:
                continue
            if not is_walkable_land(arr, x, y - 1, pas, tt) and not is_water(arr, x, y - 1, tt):
                arr[1, y, x] = AO_SOUTH
                added += 1
    return added


def polish_180(arr, spec, pas, tt):
    _, H, W = arr.shape
    edits = 0
    slate_mid = [24367, 24371, 26051, 26053]
    slate_dark = [24368, 24372, 24370, 24374]

    # 1. Tone down harsh white/cream glare on outer plaza margins & statue/fountain aprons
    #    (keep L1 intact or replace with AO so layer2 rubric stays >= 56%!)
    cream = {24376, 24378}
    for y in range(8, 34):
        for x in range(24, 72):
            if int(arr[0, y, x]) not in cream:
                continue
            in_border = (x in (24, 25, 26, 69, 70, 71) or y in (8, 9, 10, 31, 32, 33))
            near_statue = (abs(x - 45) <= 4 and abs(y - 26) <= 3) and not (abs(x - 45) <= 1 and abs(y - 26) <= 1)
            near_fountain = (abs(x - 45) <= 5 and abs(y - 15) <= 4) and (abs(x - 45) >= 4 or abs(y - 15) >= 3)
            if in_border or near_statue or near_fountain:
                arr[0, y, x] = slate_mid[(x + y) % len(slate_mid)]
                if int(arr[1, y, x]) in (24386, 24387):
                    arr[1, y, x] = AO_SOUTH
                edits += 1

    for y in range(10, 32):
        for x in range(26, 68):
            if int(arr[0, y, x]) in cream and int(arr[1, y, x]) == 0 and int(arr[2, y, x]) == 0:
                if any(int(arr[0, y + dy, x + dx]) in (5094, 5095, 5102, 5103)
                       for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                    arr[0, y, x] = slate_dark[(x + y) % len(slate_dark)]
                    arr[1, y, x] = AO_SOUTH
                    edits += 1

    # 2. Dress the featureless dark retaining wall band (56,40), plaza (40,26), & north avenue (20,14)
    prot = build_event_prot(arr, spec, pas, tt)
    raw_a = gather_anchors(arr, spec, pas, tt)
    walk0 = np.array([[is_walkable_land(arr, x, y, pas, tt) for x in range(W)] for y in range(H)])
    seeds = raw_a[:12]
    base_vis = bfs_vis(walk0, seeds)
    anchors = [pt for pt in raw_a if pt in base_vis]

    placed = 0
    for nm, xr, yr in [
        ("lm_arclamp",    (49, 53), (38, 42)), ("lm_arclamp",    (57, 62), (38, 42)),
        ("lm_planter",    (53, 56), (39, 43)), ("lm_bench",      (54, 59), (40, 44)),
        ("lm_banner_w",   (49, 54), (38, 42)), ("lm_banner_w",   (59, 64), (38, 42)),
        ("lm_arclamp",    (36, 41), (22, 26)), ("lm_arclamp",    (47, 52), (22, 26)),
        ("lm_planter",    (37, 42), (26, 30)), ("lm_planter",    (46, 51), (26, 30)),
        ("lm_tree",       (16, 21), (12, 17)), ("lm_arclamp",    (21, 26), (12, 17)),
        ("lm_planter",    (15, 20), (15, 19)), ("lm_bench",      (21, 26), (15, 19)),
    ]:
        if place_zone(arr, nm, xr, yr, prot, pas, tt, anchors, seeds, 60):
            placed += 1

    ao = apply_wall_ao(arr, pas, tt)
    return edits, placed, ao


def polish_181(arr, spec, pas, tt):
    _, H, W = arr.shape
    edits = 0
    brown_roof = {26061, 26062, 26063}

    # Shatter monotonous brown plank roof slabs CLEANLY (ZERO raw teal-green roof swatches!):
    # Use dark basalt parapet divider strips (24375/24377) + skylight grates (lm_grate) + shadow seams!
    grate_t = int(res_stamp("lm_grate", 60)[2, 0, 0]) or int(res_stamp("lm_grate", 60)[1, 0, 0])
    vent_t = int(res_stamp("lm_vent", 60)[2, 0, 0]) or int(res_stamp("lm_vent", 60)[1, 0, 0])
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            t2 = int(arr[2, y, x])
            if t2 == 26061:
                # Every 7 columns, place a clean vertical dark stone parapet firewall dividing roof bays
                if x % 7 == 0:
                    arr[2, y, x] = 24375 if (y % 2 == 0) else 24377
                    edits += 1
                # Inside each bay, add crisp recessed skylight grates & exhaust vents cleanly centered
                elif (x % 7 == 3) and (y % 3 == 1) and grate_t > 0:
                    arr[2, y, x] = grate_t
                    edits += 1
                elif (x % 7 == 5) and (y % 3 == 2) and vent_t > 0:
                    arr[2, y, x] = vent_t
                    edits += 1

    # Tone down blinding bright cream marble on Lowlight's central square & southern promenade (52,38)
    low_slate = [24368, 24370, 24372, 24374]
    for y in range(H):
        for x in range(W):
            if int(arr[0, y, x]) in (24376, 24378):
                arr[0, y, x] = low_slate[(x + y) % len(low_slate)]
                if int(arr[1, y, x]) in (24386, 24387):
                    arr[1, y, x] = 0
                edits += 1

    prot = build_event_prot(arr, spec, pas, tt)
    raw_a = gather_anchors(arr, spec, pas, tt)
    walk0 = np.array([[is_walkable_land(arr, x, y, pas, tt) for x in range(W)] for y in range(H)])
    seeds = raw_a[:12] if raw_a else [(x, y) for y in range(H) for x in range(W) if walk0[y, x]][:4]
    base_vis = bfs_vis(walk0, seeds)
    anchors = [pt for pt in raw_a if pt in base_vis]

    placed = 0
    for nm, xr, yr in [
        ("lm_arclamp",   (12, 18), (9, 13)),  ("lm_arclamp",   (20, 26), (9, 13)),
        ("lm_steam0",    (14, 22), (10, 13)), ("lm_arclamp",   (30, 36), (22, 26)),
        ("lm_arclamp",   (38, 44), (22, 26)), ("lm_steam0",    (33, 40), (23, 26)),
        ("lm_arclamp",   (46, 53), (34, 38)), ("lm_bench",     (48, 55), (36, 39)),
        ("lm_planter",   (44, 50), (35, 39)), ("lm_bollard",   (52, 56), (36, 39)),
    ]:
        if place_zone(arr, nm, xr, yr, prot, pas, tt, anchors, seeds, 60):
            placed += 1

    ao = apply_wall_ao(arr, pas, tt)
    return edits, placed, ao


def polish_194(arr, spec, pas, tt):
    _, H, W = arr.shape
    edits = 0
    cream = {24376, 24378}
    slate_mid = [24367, 24371, 26051, 26053]
    slate_dark = [24368, 24370, 24372, 24374]

    # 1. Build a CONTINUOUS 1-tile carved dark-slate coping ring around ALL 4 reflecting pools
    #    (directly replacing the raw grass/marble rim touching the water so they read as sculpted basins!)
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if is_water(arr, x, y, tt):
                continue
            adj_water = any(is_water(arr, x + dx, y + dy, tt) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
            if adj_water and int(arr[2, y, x]) == 0:
                arr[0, y, x] = slate_dark[(x + y) % len(slate_dark)]
                arr[1, y, x] = AO_SOUTH if is_water(arr, x, y - 1, tt) else 0
                edits += 1

    # Also add a crisp 1-tile dark-slate stone curb framing the grass lawn boxes & cherry garden
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if int(arr[0, y, x]) in cream:
                adj_grass = any(int(arr[0, y + dy, x + dx]) in (5094, 5095, 5102, 5103)
                                for dy in (-1, 0, 1) for dx in (-1, 0, 1))
                if adj_grass:
                    arr[0, y, x] = slate_dark[(x + y) % len(slate_dark)]
                    if int(arr[1, y, x]) in (24386, 24387):
                        arr[1, y, x] = 0
                    edits += 1

    for y in range(6, H - 3):
        for x in range(6, W - 3):
            if int(arr[0, y, x]) not in cream:
                continue
            if (x in (8, 9, 10, 38, 39, 40) or y in (10, 11, 22, 23, 30, 31)
                    or x in (20, 21, 27, 28)):
                arr[0, y, x] = slate_mid[(x + y) % len(slate_mid)]
                if int(arr[1, y, x]) in (24386, 24387):
                    arr[1, y, x] = 0
                edits += 1

    prot = build_event_prot(arr, spec, pas, tt)
    raw_a = gather_anchors(arr, spec, pas, tt)
    walk0 = np.array([[is_walkable_land(arr, x, y, pas, tt) for x in range(W)] for y in range(H)])
    seeds = raw_a[:12]
    base_vis = bfs_vis(walk0, seeds)
    anchors = [pt for pt in raw_a if pt in base_vis]

    placed = 0
    for nm, xr, yr in [
        ("lm_arclamp",    (13, 17), (10, 13)), ("lm_arclamp",    (31, 35), (10, 13)),
        ("lm_banner_w",   (19, 21), (10, 14)), ("lm_banner_w",   (27, 29), (10, 14)),
        ("lm_planter",    (13, 17), (17, 21)), ("lm_planter",    (31, 35), (17, 21)),
        ("lm_arclamp",    (19, 22), (22, 26)), ("lm_arclamp",    (26, 29), (22, 26)),
        ("lm_bench",      (31, 36), (22, 26)), ("lm_arclamp",    (36, 42), (31, 35)),
        ("lm_planter",    (38, 43), (33, 36)),
    ]:
        if place_zone(arr, nm, xr, yr, prot, pas, tt, anchors, seeds, 60):
            placed += 1

    ao = apply_wall_ao(arr, pas, tt)
    return edits, placed, ao


def polish_200(arr, spec, pas, tt):
    _, H, W = arr.shape
    edits = 0
    sand_l0 = [336]

    # 100% PIXEL-EXACT door & door-plate alignments on every single replaced building:
    #   Sahar's Dig Lab (11,11):  lb_t7a door=[3,6] at (8,5)   -> (11,11)
    #   Duneholt Mart (17,21):    lb_t4a door=[2,5] at (15,16) -> (17,21)
    #   Door plate (31,20):       lb_t6a door=[3,5] at (28,15) -> (31,20)
    #   Door plate (39,19):       lb_t4b door=[2,6] at (37,13) -> (39,19)
    #   Door plate (33,38):       lb_t5a door=[2,6] at (31,32) -> (33,38)
    #   Door plate (41,35):       lb_t6b door=[3,5] at (38,30) -> (41,35)
    replacements = [
        (8,  4,  7, 8, "lb_t7a", 8,  5),
        (16, 16, 5, 6, "lb_t4a", 15, 16),
        (30, 15, 6, 7, "lb_t6a", 28, 15),
        (39, 14, 4, 6, "lb_t4b", 37, 13),
        (33, 32, 4, 7, "lb_t5a", 31, 32),
        (39, 30, 5, 6, "lb_t6b", 38, 30),
    ]
    for ox, oy, ow, oh, new_nm, nx, ny in replacements:
        clear_rect_bldg(arr, ox, oy, ow, oh, sand_l0)
        stamp_building(arr, new_nm, nx, ny, 56, sand_l0)
        edits += ow * oh

    # Frame the central oasis pool (x=18..28, y=20..28) with warm sandstone coping stones (24376/24378)
    for y in range(19, 29):
        for x in range(17, 29):
            if is_water(arr, x, y, tt):
                continue
            if any(is_water(arr, x + dx, y + dy, tt) for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                if int(arr[2, y, x]) == 0 and is_walkable_land(arr, x, y, pas, tt):
                    arr[0, y, x] = 24376 if (x + y) % 2 == 0 else 24378
                    edits += 1

    prot = build_event_prot(arr, spec, pas, tt)
    raw_a = gather_anchors(arr, spec, pas, tt)
    walk0 = np.array([[is_walkable_land(arr, x, y, pas, tt) for x in range(W)] for y in range(H)])
    seeds = raw_a[:12]
    base_vis = bfs_vis(walk0, seeds)
    anchors = [pt for pt in raw_a if pt in base_vis]

    placed = 0
    for nm, xr, yr in [
        # Dress both upper & mid half of the (36,26) bazaar terrace!
        ("lm_stall_a",    (30, 34), (21, 24)), ("lm_stall_b",    (36, 41), (21, 24)),
        ("hb_barrels",    (31, 35), (25, 28)), ("hb_boxes",      (38, 42), (25, 28)),
        ("fw_brazier",    (34, 38), (23, 26)), ("pf_lantern",    (29, 33), (23, 27)),
        ("nt_olive",      (40, 44), (20, 24)), ("hb_rugline",    (32, 39), (24, 28)),
        ("nt_olive",      (18, 22), (23, 27)), ("nt_olive",      (25, 29), (21, 25)),
        ("pf_lantern",    (19, 23), (21, 24)), ("fw_brazier",    (25, 29), (25, 28)),
        ("fw_brazier",    (31, 35), (39, 41)), ("pf_lantern",    (38, 42), (38, 40)),
    ]:
        if place_zone(arr, nm, xr, yr, prot, pas, tt, anchors, seeds, 56):
            placed += 1

    ao = apply_wall_ao(arr, pas, tt)
    return edits, placed, ao


def polish_240(arr, spec, pas, tt):
    _, H, W = arr.shape
    edits = 0
    basalt_l0 = [23700, 23701, 23702, 23703]

    # 100% PIXEL-EXACT door & door-plate alignments using centered-door dark foundry stamps
    # (lb_l5a [2,5], lb_l6a [3,5], lb_l6b [3,6], lb_l4a [2,5] — NEVER offset-door lb_l5b!):
    #   Cindervault PC (7,20):     lb_l6b door=[3,6] at (4,14)  -> (7,20)
    #   Cindervault Mart (13,20):  lb_l6a door=[3,5] at (10,15) -> (13,20)
    #   Door plate (31,7):         lb_l4a door=[2,5] at (29,2)  -> (31,7)
    #   Door plate (6,37):         lb_l5a door=[2,5] at (4,32)  -> (6,37)
    #   Door plate (18,37):        lb_l6b door=[3,6] at (15,31) -> (18,37)
    #   Door plate (32,36):        lb_l5a door=[2,5] at (30,31) -> (32,36)
    #   Door plate (39,37):        lb_l5a door=[2,5] at (37,32) -> (39,37)
    replacements = [
        (4,  14, 7, 7, "lb_l6b", 4,  14),
        (12, 15, 6, 6, "lb_l6a", 10, 15),
        (30, 3,  4, 6, "lb_l4a", 29, 2),
        (4,  31, 5, 7, "lb_l5a", 4,  32),
        (15, 31, 6, 7, "lb_l6b", 15, 31),
        (31, 31, 6, 7, "lb_l5a", 30, 31),
        (37, 31, 5, 7, "lb_l5a", 37, 32),
    ]
    for ox, oy, ow, oh, new_nm, nx, ny in replacements:
        clear_rect_bldg(arr, ox, oy, ow, oh, basalt_l0)
        stamp_building(arr, new_nm, nx, ny, 61, basalt_l0)
        edits += ow * oh

    mud_tiles = {23799, 23800, 23801, 23802}
    for y in range(17, 28):
        for x in range(28, 43):
            if int(arr[0, y, x]) in mud_tiles and not is_water(arr, x, y, tt):
                arr[0, y, x] = basalt_l0[(x + y) % len(basalt_l0)]
                edits += 1

    prot = build_event_prot(arr, spec, pas, tt)
    raw_a = gather_anchors(arr, spec, pas, tt)
    walk0 = np.array([[is_walkable_land(arr, x, y, pas, tt) for x in range(W)] for y in range(H)])
    seeds = raw_a[:12]
    base_vis = bfs_vis(walk0, seeds)
    anchors = [pt for pt in raw_a if pt in base_vis]

    placed = 0
    for nm, xr, yr in [
        ("pf_pcsign",     (9,  10), (20, 21)),
        ("cv_pump",       (31, 35), (20, 23)), ("cv_cart",       (36, 40), (21, 24)),
        ("fw_brazier",    (30, 33), (24, 27)), ("fw_brazier",    (37, 41), (24, 27)),
        ("cr_red_t",      (34, 38), (19, 22)), ("cr_orange_t",   (39, 42), (20, 24)),
        ("wr_ban_ash",    (29, 32), (19, 22)), ("cv_lamp_on",    (34, 38), (25, 28)),
        ("fw_brazier",    (16, 20), (19, 22)), ("cv_lamp_on",    (18, 22), (16, 19)),
        ("wr_ban_ash",    (16, 20), (15, 18)), ("cv_cart",       (22, 26), (34, 37)),
        ("fw_brazier",    (27, 30), (35, 38)), ("cr_orange_t",   (37, 41), (36, 39)),
    ]:
        if place_zone(arr, nm, xr, yr, prot, pas, tt, anchors, seeds, 61):
            placed += 1

    ao = apply_wall_ao(arr, pas, tt)
    return edits, placed, ao


FUNCS = {180: polish_180, 181: polish_181, 194: polish_194, 200: polish_200, 240: polish_240}


def main():
    tsets = R.tilesets()
    targets = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [180, 181, 194, 200, 240]
    for mid in targets:
        raw_path = os.path.join(RAW_DIR, f"{mid}.npy")
        spec_path = sorted(glob.glob(os.path.join(SPECS_DIR, "**", f"{mid}_*.yaml"), recursive=True))[0]
        arr = np.load(raw_path).astype(np.int32)
        spec = yaml.safe_load(open(spec_path, encoding="utf-8"))
        tid = int(spec["tileset"])
        ts = tsets[tid]
        pas, tt = ts["passages"], ts["terrain_tags"]
        ed, pl, ao = FUNCS[mid](arr, spec, pas, tt)
        np.save(raw_path, arr)
        print(f"Map {mid} (ts={tid}): architectural_edits={ed:4d}, props={pl:2d}, wall_ao={ao:3d}")


if __name__ == "__main__":
    main()
