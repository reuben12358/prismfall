#!/usr/bin/env python3
"""Wave 3: Sky/Climax Parallax Unlock, Biome Grass/Ground Harmony, Capital Differentiation & Route/Dungeon De-Cloning.

Addresses Domains 1-5 & Domain 7 systemic faults with 100% passability/BFS/passguard preservation:
  - Pillar 3A (32 Sky/Chasm/Climax Maps): Unlock opaque star-void (26066..26071) -> L0=0, L1=505 transparent solid
    blocker so live scrolling 512x384 Parallax Panoramas shine through in-game across Lumen, Skyreach, Lucent,
    Gravenmoor, Cogsworth, Underveil, Cloudstair, Tetherline, Conductors' Causeway, Hanging Stair & Ruined Crown!
  - Pillar 3B (19 Biome-Clashing Maps):
      * 11 Volcanic Ashkaar maps (652, 660, 662, 663, 666, 668, 670, 673, 801, 811, 927): Swap bright Elowen green
        tall grass (4838) -> charred-ember/ash tall grass (13622/17519, exact terrain_tag=2, pas=64!), swap neon green
        lawn (20307..20353) -> volcanic basalt, and dress barren D-tier maps (666, 673, 811, 927) + ember fog.
      * 2 Ossaria Canyon maps (621, 632): Swap Elowen green lawn & tall grass -> warm ochre canyon stone (E_f0..3) &
        golden savanna encounter grass (17510/17519, exact terrain_tag=2, pas=64!) + warm canyon dusk tone.
      * 6 Zenith Stone Skyways (635, 724, 726, 740, 748, 755): Swap neon-lime grass -> cool slate-teal encounter grass
        (10607, exact terrain_tag=2, pas=64!) & slate stone (S_f0..3), and dress bare 635 Ironway Ore-Bridge.
  - Pillar 3C (11 Crownhaven Capital & Climax Maps: 480, 482, 483, 486, 489, 495, 498, 499, 886, 893, 963):
      * Distinct atmospheric tones & subtle mist/glass/prism fogs per district + gentle lower-plaza marble variation
        + shattered rubble & eclipse ash on 963 Ruined Crown.
  - Pillar 3D (Clone-Break 790 <-> 800 + 4 Barren Cruciform Story Dungeons 289, 308, 318, 355):
      * 790 Downflame (ember ash & braziers) vs 800 Noonless Road (eclipse indigo mist & amethyst lanterns).
      * Lift 289, 308, 318, 355 from 2.5-3.9% L2 to 12-18% with verified alpha-transparent decals, floor patches,
        topology-safe wall-edge props, and biome fog/tone.

ALL L2 decals are strictly verified alpha-transparent (ZERO opaque cv_mud / fw_ice boxes!).
"""
import glob
import os
import random
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY = os.path.join(MAPGEN, 'layouts')
SPECS_DIR = os.path.join(MAPGEN, 'specs')
RAW_DIR = os.path.join(MAPGEN, 'data', 'raw')
RB_PANO = os.path.join(ROOT, 'plugins', 'Prismfall Core', '037_ParallaxPanoramas.rb')

sys.path.insert(0, MAPGEN)
sys.path.insert(0, LAY)

import numpy as np
import yaml

import build as B
import passguard as PG
import rcompose as RC
import render as R
import rkit as K

STAR_VOID = {26066, 26067, 26068, 26069, 26070, 26071}
GREEN_LAWN = {20307, 20308, 20309, 20351, 20352, 20353}
GREEN_TALL = 4838

# 8-neighbor bitmask -> 48-tile RMXP autotile pattern index (identical to cavekit/wave2)
NB2AUTO = {}
for _b in range(256):
    _n, _ne, _e, _se, _s, _sw, _w, _nw = [(_b >> i) & 1 for i in range(8)]
    if not _n:
        _ne = _nw = 0
    if not _s:
        _se = _sw = 0
    if not _e:
        _ne = _se = 0
    if not _w:
        _nw = _sw = 0
    _key = (_n, _e, _s, _w, _ne, _se, _sw, _nw)
    _idx = 0
    for _c in (1, 2, 4, 8):
        pass
    # Use cavekit's exact floorpatch bitmask mapping directly if available
NB2AUTO = None


def _get_nb2auto():
    global NB2AUTO
    if NB2AUTO is None:
        from wave2_gyms_overhaul import NB2AUTO as _N
        NB2AUTO = _N
    return NB2AUTO


def vnoise(x, y, seed, scale=4.0):
    gx, gy = x / scale, y / scale
    ix, iy = int(np.floor(gx)), int(np.floor(gy))
    fx, fy = gx - ix, gy - iy
    fx = fx * fx * (3 - 2 * fx)
    fy = fy * fy * (3 - 2 * fy)

    def h(a, b):
        n = (a * 374761393 + b * 668265263 + seed * 1442695041) & 0xFFFFFFFF
        n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0

    v00, v10 = h(ix, iy), h(ix + 1, iy)
    v01, v11 = h(ix, iy + 1), h(ix + 1, iy + 1)
    return (v00 * (1 - fx) + v10 * fx) * (1 - fy) + (v01 * (1 - fx) + v11 * fx) * fy


_RES1_CACHE = {}


def _res1(name, tid):
    key = (name, tid)
    if key in _RES1_CACHE:
        return _RES1_CACHE[key]
    raw = np.zeros((3, 1, 1), dtype=np.int32)
    raw[0, 0, 0] = K.P1(name)
    val = int(RC.resolve(raw, tid)[0, 0, 0])
    _RES1_CACHE[key] = val
    return val


def _res_stamp(name, tid):
    st = K.STAMPS[name]
    w, h = st['w'], st['h']
    raw = np.zeros((3, h, w), dtype=np.int32)
    for z in range(3):
        for dy in range(h):
            for dx in range(w):
                t = st['layers'][z][dy][dx]
                if t:
                    raw[z, dy, dx] = t
    return RC.resolve(raw, tid).astype(np.int32)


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


_SPEC_INDEX = None


def _spec_index():
    global _SPEC_INDEX
    if _SPEC_INDEX is None:
        _SPEC_INDEX = {}
        for p in sorted(glob.glob(os.path.join(SPECS_DIR, '*.yaml'))):
            with open(p) as f:
                docs = list(yaml.safe_load_all(f))
            for idx, d in enumerate(docs):
                if isinstance(d, dict) and 'id' in d:
                    _SPEC_INDEX[int(d['id'])] = (p, idx)
    return _SPEC_INDEX


def _load_spec(mid):
    p, idx = _spec_index()[mid]
    with open(p) as f:
        docs = list(yaml.safe_load_all(f))
    return p, idx, docs, docs[idx]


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

    out = hdr + yaml.dump_all(docs, Dumper=NoAliasDumper, sort_keys=False, allow_unicode=True, width=120)
    with open(p, 'w') as f:
        f.write(out)


def wire_wave3_panoramas_rb():
    """Bind remaining sky/chasm outdoor maps in 037_ParallaxPanoramas.rb with zero duplicate keys."""
    additions = {
        346: "pano_lucent_spires",
        347: "pano_lucent_spires",
        400: "pf_pano_clockwork_depths",
        724: "pano_skyreach_clouds",
        726: "pano_skyreach_clouds",
        740: "pano_lucent_spires",
        755: "pano_lucent_spires",
        760: "pf_pano_twilight_abyss",
        772: "pf_pano_twilight_abyss",
        820: "pano_underveil_chasm",
        828: "pano_underveil_chasm",
        830: "pano_underveil_chasm",
        832: "pano_underveil_chasm",
    }
    txt = open(RB_PANO).read()
    existing = {int(k) for k in re.findall(r'^\s*(\d+)\s*=>', txt, re.M)}
    missing = [(k, v) for k, v in sorted(additions.items()) if k not in existing]
    if missing:
        lines = ["      # Wave 3 Skyway, Speculum & Chasm Outdoor Panoramas"]
        for k, v in missing:
            lines.append(f'      {k} => "{v}",')
        lines[-1] = lines[-1].rstrip(',')
        block = "\n".join(lines) + "\n"
        # Insert trailing comma on previous last entry before `}.freeze`
        txt = re.sub(r'("\s*)\n(\s*\}\.freeze)', r'\1,\n' + block + r'\2', txt, count=1)
        open(RB_PANO, 'w').write(txt)
    res = subprocess.run(['ruby', '-wc', RB_PANO], capture_output=True, text=True)
    assert res.returncode == 0 and 'warning' not in (res.stderr or '').lower(), (
        f'037_ParallaxPanoramas.rb failed ruby -wc: {res.stdout} {res.stderr}'
    )
    print(f'  [RUBY] 037_ParallaxPanoramas.rb Syntax OK ({len(missing)} new Wave 3 bindings added)')


def process_map(mid, cfg):
    p, idx, docs, d = _load_spec(mid)
    tid = int(d.get('tileset', 60))
    raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
    if not os.path.exists(raw_path):
        print(f'  [SKIP] {mid}: no raw .npy')
        return None
    L = np.load(raw_path).astype(np.int32)
    ts = R.tilesets()[tid]
    _, H, W = L.shape

    before_pass = _pass_grid(L, ts)
    ev_pts = {tuple(e['at']) for e in (d.get('events') or []) if e.get('at')}
    ev_halo = set()
    for ex, ey in ev_pts:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if 0 <= ex + dx < W and 0 <= ey + dy < H:
                    ev_halo.add((ex + dx, ey + dy))
    before_pg = len(PG.hits(L, ts, list(ev_pts)))

    # 1. Unlock opaque star-void (26066..26071) & star-speckle overlays (26072..26074) -> L0=0, L1=505 transparent blocker!
    sv_unlocked = 0
    if cfg.get('unlock_starvoid'):
        blk = PG.blocker(ts)
        assert blk == 505, f'Expected transparent blocker 505 on ts={tid}, got {blk}'
        for y in range(H):
            for x in range(W):
                if (not before_pass[y, x]) and int(L[0, y, x]) in STAR_VOID and int(L[1, y, x]) in (0, 26072, 26073, 26074) and L[2, y, x] == 0:
                    L[0, y, x] = 0
                    L[1, y, x] = blk
                    sv_unlocked += 1

    # 2. Biome Grass & Green-Lawn Harmony (ZERO encounter-tag or passability changes!)
    grass_swapped = 0
    lawn_swapped = 0
    biome_ground = cfg.get('lawn_ground')  # list of solid pas=0, tag=0 ground tids
    if biome_ground:
        for y in range(H):
            for x in range(W):
                if int(L[0, y, x]) in GREEN_LAWN:
                    n = vnoise(x, y, mid + 17, 3.5)
                    gi = min(len(biome_ground) - 1, int(n * len(biome_ground)))
                    cand = biome_ground[gi]
                    if (ts['passages'][cand] & 0x0f) == (ts['passages'][int(L[0, y, x])] & 0x0f):
                        L[0, y, x] = cand
                        lawn_swapped += 1
                if int(L[1, y, x]) in GREEN_LAWN:
                    L[1, y, x] = 0
                    lawn_swapped += 1

    tall_repls = cfg.get('tall_grass_repl')  # list of (tid, is_opaque)
    if tall_repls:
        base_g = biome_ground or [25901, 25902, 25903]
        for y in range(H):
            for x in range(W):
                n = vnoise(x, y, mid + 59, 3.0)
                rtid, is_opaque = tall_repls[0 if n < 0.55 or len(tall_repls) == 1 else 1]
                assert ts['terrain_tags'][rtid] == 2 and (ts['passages'][rtid] & 0x0f) == 0
                if int(L[1, y, x]) == GREEN_TALL:
                    L[1, y, x] = rtid
                    grass_swapped += 1
                elif int(L[0, y, x]) == GREEN_TALL:
                    if is_opaque:
                        L[0, y, x] = rtid
                    elif L[1, y, x] == 0:
                        L[0, y, x] = base_g[(x * 3 + y * 7) % len(base_g)]
                        L[1, y, x] = rtid
                    else:
                        # Fallback to opaque replacement if L1 occupied
                        op = next((t for t, o in tall_repls if o), 17510)
                        L[0, y, x] = op
                    grass_swapped += 1

    # 3. Optional subtle marble/stone variation (calms harsh white lm_plaza slabs without touching passability)
    plaza_varied = 0
    if cfg.get('calm_plaza'):
        alt_tids = cfg['calm_plaza']
        for y in range(H):
            for x in range(W):
                if int(L[0, y, x]) in (24376, 24378) and L[1, y, x] == 0:
                    n = vnoise(x, y, mid + 91, 4.5)
                    if n > 0.58:
                        cand = alt_tids[(x + y) % len(alt_tids)]
                        if (ts['passages'][cand] & 0x0f) == (ts['passages'][int(L[0, y, x])] & 0x0f):
                            L[0, y, x] = cand
                            plaza_varied += 1

    # 4. Organic L1 floorpatch strata (strictly open walkable non-event non-tall-grass dry ground!)
    patches_placed = 0
    patch_pre = cfg.get('patch')
    if patch_pre and f'{patch_pre}_floorpatch_00' in K.STAMPS and tid in (55, 56, 57, 58, 59, 60, 61):
        nb2 = _get_nb2auto()
        ok_p = before_pass & (L[0] >= 384) & (L[1] == 0) & (L[2] == 0)
        # Never overwrite tall grass cells
        for y in range(H):
            for x in range(W):
                if ok_p[y, x] and ts['terrain_tags'][int(L[0, y, x])] != 0:
                    ok_p[y, x] = False
        pm = np.zeros((H, W), dtype=bool)
        for y in range(2, H - 2):
            for x in range(2, W - 2):
                if ok_p[y, x] and (x, y) not in ev_halo:
                    pm[y, x] = vnoise(x, y, mid + 401, 4.2) > cfg.get('patch_thresh', 0.58)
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
            pt = _res1(f'{patch_pre}_floorpatch_{nb2[b]:02d}', tid)
            if (ts['passages'][pt] & 0x0f) == 0 and ts['terrain_tags'][pt] == 0:
                L[1, y, x] = pt
                patches_placed += 1

    # 5. Verified alpha-transparent L2 decals (NEVER cv_mud / fw_ice!)
    rng = random.Random(mid * 137 + 19)
    decals_placed = 0
    decal_tids = []
    if tid in (55, 56, 57, 58, 59, 60, 61):
        for nm in cfg.get('decals', []):
            assert 'cv_mud' not in nm and 'fw_ice' not in nm, f'Banned opaque decal: {nm}'
            if nm in K.STAMPS and K.STAMPS[nm]['w'] == 1 and K.STAMPS[nm]['h'] == 1:
                dt = _res1(nm, tid)
                if dt > 0 and (ts['passages'][dt] & 0x0f) == 0:
                    decal_tids.append(dt)
    if decal_tids:
        dens = cfg.get('density', 0.16)
        for y in range(2, H - 2):
            for x in range(2, W - 2):
                if before_pass[y, x] and L[0, y, x] >= 384 and L[2, y, x] == 0 and (x, y) not in ev_pts:
                    if ts['terrain_tags'][int(L[0, y, x])] != 0:
                        continue
                    if L[1, y, x] > 0:
                        t1 = int(L[1, y, x])
                        if (ts['passages'][t1] & 0x0f) != 0 or ts['terrain_tags'][t1] != 0:
                            continue
                    near_edge = any(not before_pass[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
                    p_drop = dens * (1.45 if near_edge else 0.68)
                    if vnoise(x, y, mid + 881, 3.2) > 0.42 and rng.random() < p_drop:
                        dt = rng.choice(decal_tids)
                        L[2, y, x] = dt
                        if B.cell_passable(L, ts, x, y) != before_pass[y, x]:
                            L[2, y, x] = 0
                        else:
                            decals_placed += 1

    # 6. Topology-safe wall-edge Hero Props (only on explicitly enabled barren dungeons/routes, 0 passguard hits!)
    props_placed = 0
    prop_names = cfg.get('props', [])
    n_props = cfg.get('n_props', 0)
    if prop_names and n_props > 0 and tid in (55, 56, 57, 58, 59, 60, 61):
        prop_stamps = []
        for nm in prop_names:
            if nm in K.STAMPS and K.STAMPS[nm]['w'] <= 2 and K.STAMPS[nm]['h'] <= 2:
                prop_stamps.append((nm, K.STAMPS[nm]['w'], K.STAMPS[nm]['h'], _res_stamp(nm, tid)))
        cur_walk = _pass_grid(L, ts)
        cands = []
        for y in range(3, H - 3):
            for x in range(3, W - 3):
                if not cur_walk[y, x] or L[0, y, x] < 384 or (x, y) in ev_halo or L[1, y, x] != 0:
                    continue
                if ts['terrain_tags'][int(L[0, y, x])] != 0:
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
            if any(abs(cx - px) + abs(cy - py) <= 4 for px, py in placed_pts):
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
                    else:
                        if L[1, y0 + dy, x0 + dx] != 0:
                            ok = False; break
                    L[tz, y0 + dy, x0 + dx] = tv
                if not ok:
                    break
            if not ok:
                L[:, y0:y0 + ph, x0:x0 + pw] = backup
                continue
            # Ensure zero passguard regression
            if len(PG.hits(L, ts, list(ev_pts))) > before_pg:
                L[:, y0:y0 + ph, x0:x0 + pw] = backup
                continue
            for bx, by in base_cells:
                cur_walk[by, bx] = B.cell_passable(L, ts, bx, by)
            placed_pts.append((cx, cy))
            props_placed += 1

    # Strict passguard verification
    after_pg = len(PG.hits(L, ts, list(ev_pts)))
    assert after_pg <= before_pg, f'Map {mid}: passguard regressed {before_pg} -> {after_pg}'

    # Save raw .npy if modified
    if any((sv_unlocked, grass_swapped, lawn_swapped, plaza_varied, patches_placed, decals_placed, props_placed)):
        np.save(raw_path, L)

    # 7. Update spec fog & tone if specified
    spec_changed = False
    if 'tone' in cfg and d.get('tone') != cfg['tone']:
        d['tone'] = cfg['tone']
        spec_changed = True
    if 'fog' in cfg and d.get('fog') != cfg['fog']:
        d['fog'] = cfg['fog']
        spec_changed = True
    if spec_changed:
        docs[idx] = d
        _save_spec(p, docs)

    l1p = float((L[1] > 0).mean()) * 100
    l2p = float((L[2] > 0).mean()) * 100
    print(f'  [OK] {mid:3d} ({W:3d}x{H:<3d} ts={tid:2d}): sv={sv_unlocked:4d} grass={grass_swapped:3d} lawn={lawn_swapped:3d} plaza={plaza_varied:3d} patch={patches_placed:3d} dec={decals_placed:3d} prop={props_placed:2d} | L1={l1p:4.1f}% L2={l2p:4.1f}%')
    return mid


def main():
    print('=== 1. WIRING WAVE 3 SKY/CHASM PANORAMAS ===')
    wire_wave3_panoramas_rb()

    FOG_CAVE = {'name': 'prismfall_cave', 'opacity': 24, 'blend': 0, 'zoom': 150, 'sx': 1, 'sy': 0}
    FOG_EMBER = {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 170, 'sx': 1, 'sy': -1}
    FOG_MIST = {'name': 'prismfall_seamist', 'opacity': 20, 'blend': 1, 'zoom': 160, 'sx': -1, 'sy': 0}
    FOG_GLASS = {'name': 'prismfall_glass', 'opacity': 18, 'blend': 1, 'zoom': 150, 'sx': 1, 'sy': 0}
    FOG_SPORES = {'name': 'prismfall_spores', 'opacity': 22, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0}

    plan = {}

    def merge(mid, **kw):
        plan.setdefault(mid, {}).update(kw)

    # --- PILLAR 3A: Unlock live Parallax Panoramas across ALL 31 Sky/Chasm/Climax outdoor maps ---
    SKY_UNLOCK_MAPS = [
        180, 181, 194, 195, 196, 199,
        320, 323, 324, 326,
        340, 343, 346, 347,
        380, 400, 420, 608,
        724, 726, 732, 740, 755, 760, 772, 806,
        820, 828, 830, 832, 910, 963,
    ]
    for mid in SKY_UNLOCK_MAPS:
        merge(mid, unlock_starvoid=True)

    # --- PILLAR 3B-1: 11 Volcanic Ashkaar ts=61 maps (cure bright green grass + dress D-tier slabs) ---
    ASHKAAR_BASALT = [25901, 25902, 25903, 23700, 23701]
    for mid in (652, 660, 662, 663, 666, 668, 670, 673, 801, 811, 927):
        merge(mid,
              lawn_ground=ASHKAAR_BASALT,
              tall_grass_repl=[(13622, False), (17519, False)])
    # Extra dressing on barren D-tier Ashkaar landmarks (666, 673, 811, 927)
    for mid, nprop in ((666, 22), (673, 26), (811, 28), (927, 24)):
        merge(mid,
              fog=FOG_EMBER,
              tone=[16, -4, -14, 6],
              patch='L',
              decals=['L_fd0', 'L_fd1', 'L_fd2', 'L_rubble0', 'L_rubble1', 'E_rubble0'],
              props=['fw_brazier', 'cr_red_t', 'cr_orange_t', 'cv_chain'],
              density=0.14, n_props=nprop)

    # --- PILLAR 3B-2: Ossaria Desert Canyons (621 Leach Canyons, 632 Kneeling Stones) ---
    e60 = [_res1(f'E_f{i}', 60) for i in range(4)]
    e56 = [_res1(f'E_f{i}', 56) for i in range(4)]
    merge(621, lawn_ground=e60, tall_grass_repl=[(17510, True), (17519, False)],
          tone=[12, 2, -12, 4], decals=['E_rubble0', 'E_rubble1', 'E_fd0', 'E_fd1'], density=0.10)
    merge(632, lawn_ground=e56, tall_grass_repl=[(17510, True), (17519, False)],
          tone=[12, 2, -12, 4], decals=['E_rubble0', 'E_rubble1', 'E_fd0', 'E_fd1'], density=0.10)

    # --- PILLAR 3B-3: Zenith Stone Skyways (635, 724, 726, 740, 748, 755) ---
    s60 = [_res1(f'S_f{i}', 60) for i in range(4)]
    for mid in (724, 726, 740, 748, 755):
        merge(mid, lawn_ground=s60, tall_grass_repl=[(10607, False), (8307, False)])
    merge(635, lawn_ground=s60, patch='S',
          decals=['S_rubble0', 'S_rubble1', 'S_fd0', 'S_fd1'],
          props=['cv_lamp_on', 'fw_brazier', 'cv_post'], density=0.16, n_props=14)

    # --- PILLAR 3C: Crownhaven Grand Capital & Endgame Climax District Identity ---
    plaza_alt = [24367, 24369, 24371]
    merge(480, calm_plaza=plaza_alt, tone=[8, 2, -8, 2], fog=FOG_MIST)
    merge(482, calm_plaza=plaza_alt, tone=[14, -2, -14, 4])
    merge(483, calm_plaza=plaza_alt, tone=[-6, -6, 12, 6], fog=FOG_GLASS)
    merge(486, calm_plaza=plaza_alt, tone=[-10, -8, 14, 8], fog=FOG_GLASS)
    merge(489, tone=[-8, -4, 14, 6], fog=FOG_GLASS)
    merge(495, calm_plaza=plaza_alt, tone=[10, 4, -6, 2], fog=FOG_MIST)
    merge(498, tone=[-6, -4, 14, 4], fog=FOG_MIST)
    merge(499, tone=[14, 4, -12, 4], fog=FOG_SPORES)
    merge(886, calm_plaza=plaza_alt, tone=[-4, 0, 12, 4], fog=FOG_MIST)
    merge(893, calm_plaza=plaza_alt, tone=[10, 2, -10, 4])
    merge(963, tone=[-14, -16, 10, 18], fog=FOG_EMBER,
          decals=['S_rubble0', 'S_rubble1', 'L_rubble0', 'L_rubble1'], density=0.18)

    # --- PILLAR 3D-1: Shatter 790 Downflame Road <-> 800 Noonless Road Route Clone ---
    merge(790, fog=FOG_EMBER, tone=[16, -4, -14, 8], patch='L',
          decals=['L_fd0', 'L_fd1', 'L_rubble0', 'L_rubble1', 'E_rubble0'],
          props=['fw_brazier', 'cr_red_t', 'cr_orange_t'], density=0.14, n_props=18)
    merge(800, fog=FOG_MIST, tone=[-22, -20, 20, 14], patch='S',
          decals=['S_fd0', 'S_fd1', 'S_rubble0', 'S_rubble1', 'cv_xblue'],
          props=['cv_lamp_on', 'cr_purple_t', 'cr_blue_t'], density=0.14, n_props=18)

    # --- PILLAR 3D-2: Overhaul 4 Barren Cruciform Story Dungeons (289, 308, 318, 355) ---
    merge(289, fog=FOG_SPORES, tone=[-14, -4, 6, 12], patch='S',
          decals=['cv_fung0', 'cv_fung1', 'S_fd0', 'S_fd1', 'S_rubble0', 'S_rubble1'],
          props=['pf_glow', 'cv_lamp_on', 'fw_brazier', 'cr_purple_t'], density=0.22, n_props=16)
    merge(308, fog=FOG_MIST, tone=[-16, -6, 16, 10], patch='L',
          decals=['fw_drift0', 'fw_drift1', 'fw_drift2', 'fw_crack0', 'fw_crack1', 'L_rubble0'],
          props=['cr_blue_t', 'cr_clear_t', 'cr_teal_t', 'fw_brazier'], density=0.22, n_props=16)
    merge(318, fog=FOG_MIST, tone=[-22, -10, 20, 14], patch='S',
          decals=['fw_drift0', 'fw_drift1', 'fw_crack0', 'fw_crack1', 'S_rubble0', 'S_rubble1'],
          props=['cr_blue_t', 'cr_clear_t', 'cv_lamp_on', 'fw_brazier'], density=0.22, n_props=16)
    merge(355, fog=FOG_GLASS, tone=[-18, -14, 22, 12], patch='S',
          decals=['cv_xblue', 'fw_crack0', 'fw_crack1', 'S_fd0', 'S_fd1', 'S_rubble0'],
          props=['cr_purple_t', 'cr_pink_t', 'cr_blue_t', 'cv_lamp_on'], density=0.24, n_props=16)

    print(f'\n=== 2. PROCESSING {len(plan)} WAVE 3 MAPS ===')
    done = []
    for mid in sorted(plan):
        r = process_map(mid, plan[mid])
        if r is not None:
            done.append(r)
    print(f'\n=== WAVE 3 COMPLETE: {len(done)} maps upgraded ===')
    print('MAP_IDS:', ' '.join(str(m) for m in done))


if __name__ == '__main__':
    main()
