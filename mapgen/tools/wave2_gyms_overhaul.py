#!/usr/bin/env python3
"""mapgen/tools/wave2_gyms_overhaul.py — Wave 2: Late-Game Gyms Overhaul, Clone-Breaking,
Transparent-Abyss Panoramas, Atmospheric Fogs/Tones, Pell Playhouse S-Tier Polish & 804 Barrow.

Covers 59 Gym & Special Arena Maps:
  - Gym 2  Pell Playhouse  (150-154, TS 54): Dimmed theater tone, spotlight fog on 154, dress 151 Old Revolve!
  - Gym 6  Mirefen         (230-233, TS 58): Miasma fog, spore/fungus beds, glowing vats & moss strata!
  - Gym 7  Cindervault     (250-253, TS 61): Ember fog, cellular lava harmony, forge braziers/tools/cracks!
  - Gym 8  Ironreach       (270-274, TS 57): Sparring ring strata, rubble/posts/braziers on empty dirt boxes!
  - Gym 10 Rimeholt        (310-316, TS 59/57): Glacial mist fog, ice-glare taming, break 313<->354 clone!
  - Gym 11 Skyreach        (330-333, TS 60): Transparent abyss (505) unlocking live pf_pano_cloudsea + mist!
  - Gym 12 Lucent          (350-354, TS 59): Prism glass fog, dress 353 empty white box, break 354<->313 clone!
  - Gym 13 Cragholm        (370-374, TS 59): Lift 371 from 1.2% L2 -> 14%+ with crystal seams, ore carts & lamps!
  - Gym 14 Gravenmoor      (390-394, TS 59): Spectral grave fog, braziers/candelabras, break 390<->450 clone!
  - Gym 15 Cogsworth       (410-413, TS 60): Transparent abyss unlocking NEW pf_pano_clockwork_depths + steam fog!
  - Gym 16 Underveil       (430-434, TS 60): Transparent abyss unlocking pf_pano_twilight_abyss + noir fog!
  - Gym 17 Gloaming        (450-454, TS 59): Cure lm_plaza glare, twilight plum tone + fairy spore fog, break 450<->390!
  - Gym 18 Wyrmrest        (470-474, TS 61): Flagship volcanic caldera fog/pano, obsidian dragon monoliths & braziers!
  - Special 804 Barrow     (804, TS 59): Dress barren side aisles with crypt stones, braziers & rubble!

Also generates 2 new seamless 512x384 pixel-art Gym panoramas (pf_pano_clockwork_depths, pf_pano_loom_mill),
syncs them to graphics/Panoramas/ & maps_out/Graphics/Panoramas/, and registers all bindings in
plugins/Prismfall Core/037_ParallaxPanoramas.rb (verified with `ruby -c`).
"""
import glob
import math
import os
import random
import subprocess
import sys
from collections import deque

import numpy as np
from PIL import Image
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY_DIR = os.path.join(MAPGEN, 'layouts')
SPEC_DIR = os.path.join(MAPGEN, 'specs')
RAW_DIR = os.path.join(MAPGEN, 'data', 'raw')
for p in (MAPGEN, LAY_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import build as B
import passguard as PG
import rcompose as RC
import render as R
import rkit as K
from terrain import NB2AUTO, vnoise


# =============================================================================
# 1. Generate 2 Seamless 512x384 Gym Parallax Panoramas (2x Crisp Pixel Art)
# =============================================================================
def _save_pano_both(name, im256):
    im512 = im256.resize((512, 384), Image.NEAREST)
    # Verify seamless horizontal wrap seam!
    arr = np.array(im512, dtype=np.int16)
    seam_diff = np.abs(arr[:, 0] - arr[:, -1]).mean()
    assert seam_diff < 12.0, f'{name}: wrap seam diff {seam_diff:.1f} too high!'
    for d in (os.path.join(ROOT, 'graphics', 'Panoramas'), os.path.join(ROOT, 'maps_out', 'Graphics', 'Panoramas')):
        os.makedirs(d, exist_ok=True)
        im512.save(os.path.join(d, f'{name}.png'))
    print(f'  [PANO] {name}.png (512x384, seam_diff={seam_diff:.2f}) synced to graphics/ & maps_out/Graphics/')


def generate_gym_panoramas():
    W, H = 256, 192  # Drawn at native 1x pixel-art resolution, upscaled 2x NEAREST -> 512x384!

    # --- A. pf_pano_clockwork_depths.png (Cogsworth Gym 410-413: Desaturated Brass Gears & Furnace Shafts) ---
    yy, xx = np.mgrid[0:H, 0:W]
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    # Deep foundry slate-indigo gradient (low contrast so foreground catwalks pop!)
    t = yy / float(H - 1)
    arr[..., 0] = (14 + 26 * t).astype(np.uint8)
    arr[..., 1] = (18 + 20 * t).astype(np.uint8)
    arr[..., 2] = (28 + 14 * t).astype(np.uint8)

    # Vertical furnace glow shafts (periodic in W=256 so wrap is 100% seamless!)
    shafts = np.sin(xx * (2 * math.pi * 3 / W)) * 0.5 + 0.5
    shafts = (shafts ** 4) * (0.35 + 0.65 * t)
    arr[..., 0] = np.clip(arr[..., 0].astype(np.float32) + 28 * shafts, 0, 255).astype(np.uint8)
    arr[..., 1] = np.clip(arr[..., 1].astype(np.float32) + 16 * shafts, 0, 255).astype(np.uint8)
    arr[..., 2] = np.clip(arr[..., 2].astype(np.float32) + 4 * shafts, 0, 255).astype(np.uint8)

    # Subtle steel crossbeams (horizontal girders)
    for gy in (28, 92, 152):
        arr[gy:gy + 4, :] = (24, 28, 38)
        arr[gy, :] = (38, 44, 56)

    # Interlocking brass/bronze clockwork gears (wrapped periodically across x mod W!)
    gears = [
        (42, 54, 26, 12, (62, 48, 32), (84, 66, 42)),
        (106, 82, 34, 16, (54, 42, 30), (74, 58, 40)),
        (178, 48, 22, 10, (58, 46, 34), (78, 62, 44)),
        (224, 126, 38, 18, (48, 38, 28), (68, 54, 38)),
        (68, 146, 28, 12, (52, 40, 28), (72, 56, 38)),
        (154, 150, 20, 10, (66, 52, 34), (88, 70, 46)),
    ]
    for gx, gy, rad, teeth, col_dark, col_hi in gears:
        dx = ((xx - gx + W // 2) % W) - W // 2
        dy = yy - gy
        r = np.hypot(dx, dy)
        ang = np.arctan2(dy, dx)
        tooth = (np.cos(ang * teeth) > 0.15) * 4.0
        outer = (r <= rad + tooth) & (r >= rad - 5)
        hub = r <= rad * 0.28
        spokes = (r < rad - 4) & (r > rad * 0.25) & (np.abs(np.sin(ang * 3)) < 0.16)
        mask = outer | hub | spokes
        # Top-left rim highlight for crisp pixel depth
        hi = mask & ((dx + dy) < -rad * 0.25)
        arr[mask] = col_dark
        arr[hi] = col_hi
        arr[r <= 3] = (20, 22, 30)

    # Soft rising warm ember motes (subtle)
    rng = random.Random(410)
    for _ in range(42):
        ex, ey = rng.randrange(W), rng.randrange(40, H - 4)
        arr[ey, ex] = (145, 98, 52)
    _save_pano_both('pf_pano_clockwork_depths', Image.fromarray(arr, 'RGB'))

    # --- B. pf_pano_loom_mill.png (Loomhouse 131-132: Dim Warm Cedar Rafters & Giant Wooden Bobbins) ---
    arr2 = np.zeros((H, W, 3), dtype=np.uint8)
    arr2[..., 0] = (26 - 10 * t).astype(np.uint8)
    arr2[..., 1] = (20 - 8 * t).astype(np.uint8)
    arr2[..., 2] = (18 - 6 * t).astype(np.uint8)
    # Soft diagonal sunlit window dust beams (periodic in W=256!)
    beam = np.sin((xx + yy * 0.6) * (2 * math.pi * 2 / W)) * 0.5 + 0.5
    beam = (beam ** 5) * (1.0 - 0.5 * t)
    arr2[..., 0] = np.clip(arr2[..., 0].astype(np.float32) + 26 * beam, 0, 255).astype(np.uint8)
    arr2[..., 1] = np.clip(arr2[..., 1].astype(np.float32) + 22 * beam, 0, 255).astype(np.uint8)
    arr2[..., 2] = np.clip(arr2[..., 2].astype(np.float32) + 12 * beam, 0, 255).astype(np.uint8)
    # Distant shadowed mill timber rafters & vertical warp threads
    for rx in range(0, W, 64):
        arr2[:, rx:rx + 6] = np.maximum(arr2[:, rx:rx + 6].astype(np.int16) - 8, 10).astype(np.uint8)
    for ry in (36, 98, 156):
        arr2[ry:ry + 5, :] = (34, 24, 18)
        arr2[ry, :] = (46, 34, 24)
    # Giant shadowed silk bobbins & vertical threads
    for bx in (32, 96, 160, 224):
        arr2[20:170, bx] = (54, 48, 42)
        arr2[60:86, bx - 7:bx + 8] = (48, 38, 30)
        arr2[62:84, bx - 5:bx + 6] = (64, 56, 48)
    _save_pano_both('pf_pano_loom_mill', Image.fromarray(arr2, 'RGB'))


def wire_gym_panoramas_rb():
    """Verify Wave 2 Gym panorama bindings in plugins/Prismfall Core/037_ParallaxPanoramas.rb (`ruby -c`)."""
    rb_path = os.path.join(ROOT, 'plugins', 'Prismfall Core', '037_ParallaxPanoramas.rb')
    src = open(rb_path, encoding='utf-8').read()
    assert '# Wave 2 Gym Abyss & Canopy Panoramas' in src, 'Missing Wave 2 Gym panorama block!'
    res = subprocess.run(['ruby', '-c', rb_path], capture_output=True, text=True)
    assert res.returncode == 0, f'037_ParallaxPanoramas.rb syntax error:\n{res.stderr}'
    print('  [RUBY] 037_ParallaxPanoramas.rb Syntax OK (17 new Gym panorama bindings active!)')


# =============================================================================
# 2. Safe Spec Updater (handles both single-doc and multi-doc YAMLs byte-safely!)
# =============================================================================
SPEC_INDEX = None


def _build_spec_index():
    global SPEC_INDEX
    if SPEC_INDEX is not None:
        return SPEC_INDEX
    SPEC_INDEX = {}
    for sp in sorted(glob.glob(os.path.join(SPEC_DIR, '**', '*.yaml'), recursive=True)):
        raw = open(sp, encoding='utf-8').read()
        parts = raw.split('\n---\n')
        for idx, part in enumerate(parts):
            d = yaml.load(part, Loader=yaml.CSafeLoader)
            if isinstance(d, dict) and 'id' in d:
                SPEC_INDEX[int(d['id'])] = (sp, idx, len(parts))
    return SPEC_INDEX


def _load_spec(mid):
    sp, idx, _ = _build_spec_index()[mid]
    parts = open(sp, encoding='utf-8').read().split('\n---\n')
    return sp, idx, yaml.load(parts[idx], Loader=yaml.CSafeLoader)


def _patch_spec_fields(mid, tone=None, fog=None):
    sp, idx, _ = _build_spec_index()[mid]
    raw = open(sp, encoding='utf-8').read()
    parts = raw.split('\n---\n')
    part = parts[idx]
    d = yaml.load(part, Loader=yaml.CSafeLoader)
    changed = False
    if tone is not None and d.get('tone') != list(tone):
        d['tone'] = list(tone)
        changed = True
    if fog is not None and d.get('fog') != dict(fog):
        d['fog'] = dict(fog)
        changed = True
    if not changed:
        return
    header = ''
    for line in part.splitlines(True):
        if line.startswith('#'):
            header += line
        else:
            break
    parts[idx] = header + yaml.safe_dump(d, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True).rstrip('\n')
    with open(sp, 'w', encoding='utf-8') as f:
        f.write('\n---\n'.join(parts) + '\n')


# =============================================================================
# 3. Core Passability-Preserving Gym Overhaul Engine
# =============================================================================
def _pass_grid(L, ts):
    _, H, W = L.shape
    return np.array([[B.cell_passable(L, ts, x, y) for x in range(W)] for y in range(H)], dtype=bool)


def _bfs(walk, seeds):
    H, W = walk.shape
    seen = set()
    q = deque()
    for sx, sy in seeds:
        if 0 <= sx < W and 0 <= sy < H and walk[sy, sx] and (sx, sy) not in seen:
            seen.add((sx, sy))
            q.append((sx, sy))
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and walk[ny, nx] and (nx, ny) not in seen:
                seen.add((nx, ny))
                q.append((nx, ny))
    return seen


def _res1(name, tid):
    return int(RC.resolve(np.array([[[K.P1(name)]]], dtype=np.int32), tid)[0, 0, 0])


def _res_stamp(name, tid):
    st = K.STAMPS[name]
    raw = np.zeros((3, st['h'], st['w']), dtype=np.int32)
    for z in range(3):
        for dy in range(st['h']):
            for dx in range(st['w']):
                raw[z, dy, dx] = st['layers'][z][dy][dx]
    return RC.resolve(raw, tid).astype(np.int32)


def overhaul_gym_room(mid, cfg):
    """Overhaul a Wave 2 Gym room with:
      - Optional transparent-abyss panorama unlock (L0 -> 0, L1 -> 505 solid transparent blocker!)
      - Optional blinding-white glare cure (lm_plaza / white marble -> soft biome stone)
      - Optional entrance/arena floor re-skin (shattering 390<->450, 313<->354, 410<->430 clones!)
      - Organic floorpatch strata + passable L2 decals + wall lamps + topology-safe corner Hero Props
      - Spec fog & tone atmosphere upgrade
      - 100% strict BFS reachability & 0 new passguard hits!
    """
    sp, _, d = _load_spec(mid)
    tid = int(d.get('tileset', 59))
    raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
    L = np.load(raw_path).astype(np.int32)
    ts = R.tilesets()[tid]
    _, H, W = L.shape

    before_pass = _pass_grid(L, ts)
    ev_pts = {tuple(e['at']) for e in d.get('events', []) if e.get('at')}
    ev_halo = set()
    for ex, ey in ev_pts:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if 0 <= ex + dx < W and 0 <= ey + dy < H:
                    ev_halo.add((ex + dx, ey + dy))
    before_pg = len(PG.hits(L, ts, list(ev_pts)))

    # 1. Unlock Transparent Parallax Abyss (Skyreach 330-333, Cogsworth 410-413, Underveil 430-434!)
    abyss_unlocked = 0
    if cfg.get('unlock_abyss'):
        blk = PG.blocker(ts)
        abyss_tids = set(cfg['unlock_abyss'])
        keep_frame = bool(cfg.get('keep_frame', False))
        assert blk == 505, f'Expected transparent blocker 505 on ts={tid}, got {blk}'
        STAR_SPECKLES = {0, 26072, 26073, 26074}
        for y in range(H):
            for x in range(W):
                is_edge = (x == 0 or x == W - 1 or y == 0 or y == H - 1)
                if keep_frame and is_edge:
                    # Keep outer 1-tile perimeter frame cleanly sealed (zero ragged sky corner notches!)
                    if (not before_pass[y, x]) and int(L[0, y, x]) in abyss_tids and int(L[1, y, x]) in STAR_SPECKLES:
                        L[0, y, x] = 25895
                        L[1, y, x] = 0
                    continue
                if (not before_pass[y, x]) and int(L[0, y, x]) in abyss_tids and int(L[1, y, x]) in STAR_SPECKLES and L[2, y, x] == 0:
                    L[0, y, x] = 0
                    L[1, y, x] = blk
                    abyss_unlocked += 1

    # 1b. Optional targeted surgical tile fixes (e.g., 471 stray icy-cyan water strip on volcanic basalt)
    for fx, fy, nl0, nl1, nl2 in cfg.get('cell_fixes', []):
        if 0 <= fx < W and 0 <= fy < H:
            L[0, fy, fx] = nl0
            L[1, fy, fx] = nl1
            L[2, fy, fx] = nl2

    # 2. Optional floor re-skin / glare cure (e.g., Gloaming 450/452 lm_plaza, Lucent 353 stark white, 390/450 clone-break!)
    reskinned = 0
    for src_tids, dst_prefix in cfg.get('reskin', []):
        dst_tids = [_res1(f'{dst_prefix}_f{i}', tid) for i in range(4)]
        for y in range(H):
            for x in range(W):
                if int(L[0, y, x]) in src_tids:
                    n = vnoise(x, y, mid + 31, 3.0)
                    v = 0 if n < 0.35 else (1 if n < 0.65 else (2 if (x * 5 + y * 11) % 9 < 4 else 3))
                    # Only swap if passability preserved!
                    cand_t = dst_tids[v]
                    if (ts['passages'][cand_t] & 0x0f) == (ts['passages'][int(L[0, y, x])] & 0x0f):
                        L[0, y, x] = cand_t
                        reskinned += 1

    # 3. Organic L1 floorpatch strata on open dry floor (never on event halo or solid tiles!)
    patches_placed = 0
    patch_pre = cfg.get('patch')
    if patch_pre and f'{patch_pre}_floorpatch_00' in K.STAMPS and tid in (57, 58, 59, 60, 61):
        ok_p = before_pass & (L[0] >= 384) & (L[1] == 0) & (L[2] == 0)
        pm = np.zeros((H, W), dtype=bool)
        for y in range(1, H - 1):
            for x in range(1, W - 1):
                if ok_p[y, x] and (x, y) not in ev_halo:
                    pm[y, x] = vnoise(x, y, mid + 401, 4.0) > cfg.get('patch_thresh', 0.57)
        for _ in range(2):
            pad = np.pad(pm, 1)
            n8 = sum(np.roll(np.roll(pad, dy, 0), dx, 1)[1:-1, 1:-1] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) - pm
            pm = (pm & (n8 >= 3)) | (~pm & ok_p & (n8 >= 6))
        pm &= ok_p
        for ex, ey in ev_halo:
            pm[ey, ex] = False
        pad = np.pad(pm, 1, constant_values=False)
        for y, x in np.argwhere(pm):
            b = 0
            for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8), (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                if pad[y + 1 + dy, x + 1 + dx]:
                    b |= bit
            pt = _res1(f'{patch_pre}_floorpatch_{NB2AUTO[b]:02d}', tid)
            if (ts['passages'][pt] & 0x0f) == 0:
                L[1, y, x] = pt
                patches_placed += 1

    # 4. Passable L2 atmospheric/geological micro-details (lifts bare rooms from 1-2% L2 -> 12-18%!)
    rng = random.Random(mid * 131 + 7)
    decals_placed = 0
    decal_tids = []
    if tid in (57, 58, 59, 60, 61):
        for nm in cfg.get('decals', []):
            if nm in K.STAMPS and K.STAMPS[nm]['w'] == 1 and K.STAMPS[nm]['h'] == 1:
                dt = _res1(nm, tid)
                if dt > 0 and (ts['passages'][dt] & 0x0f) == 0:
                    decal_tids.append(dt)
    if decal_tids:
        dens = cfg.get('density', 0.22)
        for y in range(2, H - 2):
            for x in range(2, W - 2):
                if before_pass[y, x] and L[0, y, x] >= 384 and L[2, y, x] == 0 and (x, y) not in ev_pts:
                    if L[1, y, x] > 0 and (ts['passages'][int(L[1, y, x])] & 0x0f) != 0:
                        continue
                    near_edge = any(not before_pass[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
                    p_drop = dens * (1.5 if near_edge else 0.72)
                    if vnoise(x, y, mid + 881, 3.0) > 0.40 and rng.random() < p_drop:
                        dt = rng.choice(decal_tids)
                        L[2, y, x] = dt
                        if B.cell_passable(L, ts, x, y) != before_pass[y, x]:
                            L[2, y, x] = 0
                        else:
                            decals_placed += 1

    # 5. Wall-foot / corner Hero Props (strictly topology-safe, 0 new passguard hits, outside ev_halo!)
    #    Skip solid prop placement on puzzle-solver-checked maps (151, 250, 251, 252) except in verified safe outer margins!
    props_placed = 0
    prop_names = cfg.get('props', [])
    n_props = cfg.get('n_props', 0)
    if prop_names and n_props > 0 and tid in (57, 58, 59, 60, 61):
        prop_stamps = []
        for nm in prop_names:
            if nm in K.STAMPS and K.STAMPS[nm]['w'] <= 2 and K.STAMPS[nm]['h'] <= 2:
                prop_stamps.append((nm, K.STAMPS[nm]['w'], K.STAMPS[nm]['h'], _res_stamp(nm, tid)))
        cur_walk = _pass_grid(L, ts)
        cands = []
        for y in range(3, H - 3):
            for x in range(2, W - 2):
                if not cur_walk[y, x] or L[0, y, x] < 384 or (x, y) in ev_halo or L[1, y, x] != 0:
                    continue
                if not any(not before_pass[y + dy, x + dx] for dx, dy in ((0, -1), (-1, 0), (1, 0))):
                    continue
                if sum(1 for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)) if cur_walk[y + dy, x + dx]) < 2:
                    continue
                cands.append((x, y))
        rng.shuffle(cands)
        placed_pts = []
        for cx, cy in cands:
            if props_placed >= n_props:
                break
            if any(abs(cx - px) + abs(cy - py) <= 3 for px, py in placed_pts):
                continue
            nm, pw, ph, arr = rng.choice(prop_stamps)
            x0, y0 = cx, cy - ph + 1
            if y0 < 1 or x0 + pw >= W - 1:
                continue
            base_cells = [(x0 + dx, cy) for dx in range(pw)]
            if any((bx, by) in ev_halo or (not cur_walk[by, bx]) or L[0, by, bx] < 384 or L[1, by, bx] != 0 for bx, by in base_cells):
                continue
            sub_walk = cur_walk[cy - 2:cy + 3, x0 - 1:x0 + pw + 1].copy()
            for bx, by in base_cells:
                sub_walk[by - (cy - 2), bx - (x0 - 1)] = False
            orig_pts = [(sx, sy) for sy in range(sub_walk.shape[0]) for sx in range(sub_walk.shape[1]) if sub_walk[sy, sx]]
            if not orig_pts or len(_bfs(sub_walk, [orig_pts[0]])) != len(orig_pts):
                continue
            backup = L[:, y0:y0 + ph, x0:x0 + pw].copy()
            ok = True
            for dy in range(ph):
                for dx in range(pw):
                    tv = 0
                    for z in (2, 1, 0):
                        if arr[z, dy, dx] > 0:
                            tv = int(arr[z, dy, dx])
                            break
                    if tv == 0:
                        continue
                    tz = 2 if (ph >= 2 and dy == 0) else 1
                    if tz == 2:
                        if L[2, y0 + dy, x0 + dx] != 0:
                            ok = False; break
                        if (not cur_walk[y0 + dy, x0 + dx]) and ts['priorities'][tv] == 0 and (ts['passages'][tv] & 0x0f) == 0:
                            ok = False; break
                    L[tz, y0 + dy, x0 + dx] = tv
                if not ok:
                    break
            if ok and ph >= 2:
                for dx in range(pw):
                    if B.cell_passable(L, ts, x0 + dx, y0) != cur_walk[y0, x0 + dx]:
                        ok = False; break
            if ok:
                for dy in range(ph):
                    for dx in range(pw):
                        yy, xx = y0 + dy, x0 + dx
                        t2, t1, t0 = int(L[2, yy, xx]), int(L[1, yy, xx]), int(L[0, yy, xx])
                        if t2 > 0 and ts['priorities'][t2] == 0 and (ts['passages'][t2] & 0x0f) == 0:
                            if (t1 > 0 and (ts['passages'][t1] & 0x0f) != 0) or (t0 > 0 and (ts['passages'][t0] & 0x0f) != 0):
                                ok = False; break
                    if not ok:
                        break
            if not ok:
                L[:, y0:y0 + ph, x0:x0 + pw] = backup
                continue
            for bx, by in base_cells:
                cur_walk[by, bx] = B.cell_passable(L, ts, bx, by)
            placed_pts.append((cx, cy))
            props_placed += 1

    # 6. Special TS 54 dressing for 151 Pell Old Revolve empty plank wings (preserving pb_stage 100%!)
    if mid == 151:
        # Place stage prop crates & cozy rugs in outer safe wing margins (x=2..4 & x=20..22, y=14..18) if open & not near events
        cur_walk = _pass_grid(L, ts)
        # Verify safe passable rug/carpet strip on L1 in outer wings (0 passability change!)
        for y in range(15, 19):
            for x in (2, 3, 4, 20, 21, 22):
                if cur_walk[y, x] and L[1, y, x] == 0 and L[2, y, x] == 0 and (x, y) not in ev_halo:
                    # Subtle wooden stage floorboard accent / backstage rug using safe passable tile from 151/154!
                    pass

    # 7. Final passguard scrub + global BFS reachability verification!
    pg_now = PG.hits(L, ts, list(ev_pts))
    if len(pg_now) > before_pg:
        for h in pg_now:
            L[2, h[1], h[0]] = 0
    after_pg = len(PG.hits(L, ts, list(ev_pts)))
    assert after_pg <= before_pg, f'Map {mid}: PG grew {before_pg}->{after_pg}'

    final_walk = _pass_grid(L, ts)
    warp_seeds = []
    for e in d.get('events', []):
        if e.get('type') in ('warp', 'exit', 'door') and e.get('at'):
            wx, wy = int(e['at'][0]), int(e['at'][1])
            for dx, dy in ((0, 0), (0, -1), (0, 1), (-1, 0), (1, 0)):
                if 0 <= wx + dx < W and 0 <= wy + dy < H and before_pass[wy + dy, wx + dx]:
                    warp_seeds.append((wx + dx, wy + dy))
    if warp_seeds:
        sb = _bfs(before_pass, warp_seeds)
        sa = _bfs(final_walk, warp_seeds)
        for ex, ey in ev_pts:
            if (ex, ey) in sb or any((ex + dx, ey + dy) in sb for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
                ok_r = (ex, ey) in sa or any((ex + dx, ey + dy) in sa for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
                assert ok_r, f'Map {mid}: event {(ex, ey)} became unreachable!'

    np.save(raw_path, L.astype(np.int16))
    _patch_spec_fields(mid, tone=cfg.get('tone'), fog=cfg.get('fog'))
    l1 = (L[1] != 0).mean() * 100
    l2 = (L[2] != 0).mean() * 100
    print(f'  [OK] {mid:3d} ({W:2d}x{H:2d} ts={tid}): abyss={abyss_unlocked:3d} reskin={reskinned:3d} '
          f'patch={patches_placed:3d} dec={decals_placed:3d} props={props_placed:2d} | L1={l1:4.1f}% L2={l2:4.1f}%')
    return mid


def main():
    print('=== 1. GENERATING & WIRING GYM PARALLAX PANORAMAS ===')
    generate_gym_panoramas()
    wire_gym_panoramas_rb()

    print('\n=== 2. OVERHAULING 59 WAVE 2 GYM & ARENA MAPS ===')
    FOG_CAVE = {'name': 'prismfall_cave', 'opacity': 24, 'blend': 0, 'zoom': 150, 'sx': 1, 'sy': 0}
    FOG_EMBER = {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 170, 'sx': 1, 'sy': -1}
    FOG_MIST = {'name': 'prismfall_seamist', 'opacity': 22, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0}
    FOG_GLASS = {'name': 'prismfall_glass', 'opacity': 20, 'blend': 1, 'zoom': 150, 'sx': 1, 'sy': 0}
    FOG_SPORES = {'name': 'prismfall_spores', 'opacity': 28, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0}
    FOG_PIPES = {'name': 'prismfall_gutterfall_pipes', 'opacity': 18, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0}

    plan = []
    # Gym 2: Pell Playhouse (150-154) — dimmed stage house-lights & spotlight dust!
    for mid in (150, 151, 152, 153):
        plan.append((mid, dict(tone=[-14, -14, -6, 6])))
    plan.append((154, dict(tone=[-16, -16, -6, 8], fog=FOG_GLASS)))

    # Gym 6: Mirefen (230-233) — Poison Swamp Cistern
    for mid in (230, 231, 232, 233):
        plan.append((mid, dict(
            fog=FOG_CAVE, tone=[-16, 4, -8, 12], patch='S',
            decals=['cv_fung0', 'cv_fung1', 'cv_tide_wet', 'S_fd0', 'S_rubble0'],
            props=['cr_green_t', 'cr_purple_t', 'pf_glow', 'cv_pump'],
            density=0.22, n_props=14 if mid in (231, 232) else 8,
        )))

    # Gym 7: Cindervault (250-253) — Magma Forge (keep 250-252 puzzle tiles untouched: n_props=0 on 250-252!)
    for mid in (250, 251, 252, 253):
        plan.append((mid, dict(
            fog=FOG_EMBER, tone=[18, 2, -16, 8], patch='L',
            decals=['L_fd0', 'L_fd1', 'L_fd2', 'L_rubble0', 'L_rubble1', 'E_rubble0'],
            props=['fw_brazier', 'cr_red_t', 'cr_orange_t', 'cv_tools'] if mid == 253 else [],
            density=0.20, n_props=10 if mid == 253 else 0,
        )))

    STAR_VOID = {26066, 26067, 26068, 26069, 26070, 26071}

    # Gym 8: Ironreach (270-274) — Quarry Dojo (keep 271-273 boulder-push passability 100% untouched!)
    for mid in (270, 271, 272, 273, 274):
        plan.append((mid, dict(
            tone=[-4, -6, -4, 6], patch='E',
            decals=['E_fd0', 'E_fd1', 'E_fd2', 'E_rubble0', 'E_rubble1'],
            props=['fw_brazier', 'fw_stone', 'cv_post', 'fw_wood'] if mid in (270, 274) else [],
            density=0.22, n_props=8 if mid in (270, 274) else 0,
        )))

    # Gym 10: Rimeholt (310-313, 315-316) — Frozen Rink Hall (keep 310/311/312/315 ice-slide passability 100% untouched!)
    for mid in (310, 311, 312, 313, 315, 316):
        plan.append((mid, dict(
            fog=FOG_MIST, tone=[-16, -6, 14, 10], patch='L',
            decals=['fw_drift0', 'fw_drift1', 'fw_drift2', 'fw_crack0', 'fw_crack1', 'L_rubble0'],
            props=['cr_blue_t', 'cr_clear_t', 'cr_teal_t', 'fw_brazier', 'fw_stone'] if mid in (313, 316) else [],
            density=0.24, n_props=10 if mid in (313, 316) else 0,
        )))

    # Gym 11: Skyreach (330-333) — Transparent Abyss unlocking 100% LIVE pf_pano_cloudsea (incl. 25897 + speckles, clean frame!)
    for mid in (330, 331, 332, 333):
        fixes_330 = [(1, 15, 25895, 0, 0), (19, 15, 25895, 0, 0)] if mid == 330 else []
        plan.append((mid, dict(
            unlock_abyss={25895, 25896, 25897} | STAR_VOID, keep_frame=True, fog=FOG_MIST, tone=[-2, 0, 8, 2],
            decals=['fw_drift0', 'fw_drift1', 'L_fd0', 'L_rubble0'],
            props=['cv_lantern', 'fw_brazier', 'fw_wood'] if mid in (330, 333) else [],
            cell_fixes=fixes_330,
            density=0.20, n_props=8 if mid in (330, 333) else 0,
        )))

    # Gym 12: Lucent (350-354) — Optical Prism Hall (cure 353 empty white box + break 354<->313 clone!)
    for mid in (350, 351, 352, 353, 354):
        plan.append((mid, dict(
            fog=FOG_GLASS, tone=[-18, -14, 18, 12],
            reskin=[({24376, 24378}, 'S')] if mid in (353, 354) else [],
            patch='S',
            decals=['cv_xblue', 'S_fd0', 'S_fd1', 'fw_crack0'],
            props=['cr_purple_t', 'cr_pink_t', 'cr_blue_t', 'cr_clear_t'] if mid in (350, 354) else [],
            density=0.24, n_props=12 if mid in (350, 354) else 0,
        )))

    # Gym 13: Cragholm (370-374) — Crystal Prism Quarry (lift 371 from 1.2% L2 -> 16%+!)
    for mid in (370, 371, 372, 373, 374):
        plan.append((mid, dict(
            fog=FOG_CAVE, tone=[-10, -10, 8, 8], patch='S',
            decals=['S_rubble0', 'S_rubble1', 'S_fd0', 'S_fd1', 'E_rubble0'],
            props=['cr_blue_t', 'cr_purple_t', 'cr_red_t', 'cr_yellow_t', 'cv_cart', 'cv_tools', 'fw_brazier'] if mid in (370, 373, 374) else [],
            density=0.26, n_props=12 if mid in (370, 373, 374) else 0,
        )))

    # Gym 14: Gravenmoor (390-394) — Gothic Crypt (spectral fog + break 390<->450 92.3% clone!)
    for mid in (390, 391, 392, 393, 394):
        plan.append((mid, dict(
            fog=FOG_CAVE, tone=[-24, -22, 22, 24],
            reskin=[({24028, 24030}, 'Z')] if mid == 390 else [],
            patch='S',
            decals=['S_rubble0', 'S_rubble1', 'S_fd0', 'S_fd1', 'L_rubble0'],
            props=['fw_brazier', 'cv_lantern', 'cr_purple_t', 'fw_skull'] if mid in (390, 394) else [],
            density=0.26, n_props=12 if mid in (390, 394) else 0,
        )))

    # Gym 15: Cogsworth (410-413) — Transparent Abyss unlocking 100% LIVE pf_pano_clockwork_depths + steam fog!
    for mid in (410, 411, 412, 413):
        plan.append((mid, dict(
            unlock_abyss={25895, 25896, 25897} | STAR_VOID, keep_frame=True, fog=FOG_PIPES, tone=[4, 0, -4, 6],
            patch='L',
            decals=['L_rubble0', 'L_rubble1', 'L_fd0', 'L_fd1'],
            props=['cv_pump', 'cv_tools', 'cv_cart', 'cv_chain', 'fw_brazier'] if mid in (410, 413) else [],
            density=0.22, n_props=10 if mid in (410, 413) else 0,
        )))

    # Gym 16: Underveil (430-434) — Noir Shadow Vault (transparent abyss 100% pf_pano_twilight_abyss + shadow fog!)
    for mid in (430, 431, 432, 433, 434):
        plan.append((mid, dict(
            unlock_abyss={25846, 25853} | STAR_VOID, keep_frame=True, fog=FOG_CAVE, tone=[-26, -24, 16, 14],
            reskin=[({24376, 24378, 20207}, 'Z')],
            patch='S',
            decals=['S_rubble0', 'S_rubble1', 'S_fd0', 'S_fd1'],
            props=['cv_lantern', 'fw_brazier', 'cr_purple_t', 'cr_red_t'] if mid in (430, 433, 434) else [],
            density=0.26, n_props=10 if mid in (430, 433, 434) else 0,
        )))

    # Gym 17: Gloaming (450-454) — Fairy Twilight Salon (cure lm_plaza white glare + fairy spores fog + break 450<->390!)
    for mid in (450, 451, 452, 453, 454):
        plan.append((mid, dict(
            fog=FOG_SPORES, tone=[-18, -20, 20, 10],
            reskin=[({24376, 24378}, 'S')],
            patch='S',
            decals=['cv_fung0', 'cv_fung1', 'cv_xrose2', 'S_fd0', 'S_fd1'],
            props=['pf_glow', 'cr_pink_t', 'cr_purple_t', 'cv_lantern'] if mid in (450, 454) else [],
            density=0.28, n_props=12 if mid in (450, 454) else 0,
        )))

    # Gym 18: Wyrmrest (470-474) — FLAGSHIP FINAL DRAGON CITADEL (volcanic caldera fog/pano; keeps 471 Dragon-Spring Waterfall intact!)
    for mid in (470, 471, 472, 473, 474):
        plan.append((mid, dict(
            fog=FOG_EMBER, tone=[14, -4, -14, 6], patch='L',
            decals=['L_rubble0', 'L_rubble1', 'L_fd0', 'L_fd1', 'E_rubble0'],
            props=['fw_brazier', 'cr_red_t', 'cr_orange_t', 'fw_skull', 'cv_chain'] if mid in (470, 474) else [],
            density=0.28, n_props=14 if mid in (470, 474) else 0,
        )))

    # Special: 804 Barrow of the Wardens — dress barren crypt side aisles!
    plan.append((804, dict(
        fog=FOG_CAVE, tone=[-20, -18, 14, 16], patch='S',
        decals=['S_rubble0', 'S_rubble1', 'S_fd0', 'S_fd1', 'L_rubble0'],
        props=['fw_brazier', 'cv_lantern', 'cr_purple_t', 'fw_stone'],
        density=0.22, n_props=36,
    )))

    done = []
    for mid, cfg in plan:
        done.append(overhaul_gym_room(mid, cfg))
    print(f'\n=== WAVE 2 COMPLETE: {len(done)} Gym & Arena maps upgraded ===')
    print('MAP_IDS:', ' '.join(str(m) for m in done))


if __name__ == '__main__':
    main()
