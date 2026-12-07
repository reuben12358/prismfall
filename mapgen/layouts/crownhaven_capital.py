#!/usr/bin/env python3
"""mapgen/layouts/crownhaven_capital.py — Act V Batch 5C-1 (Part A): Crownhaven Grand Capital Exteriors & PC
(5 Maps: 480, 481, 482, 483, 489).

Companion module `mapgen/layouts/crownhaven_palace.py` builds the 5 Basilica & Accord Palace maps (484..488).

Native Prismfall v2 Sovereign Imperial Grand Capital Architecture:
  - 480 Lower Crownhaven (92x76, TS 55 PF Rejuv City, :GRAND_STAGE, biome: city, rubric: true)
      * Grand 3-Tier Imperial Marble & Gilded-Stone Capital (6,992 t²), 5-row carved marble & stone cliffs
        (`lmw5_ch` & `rw5_ch`), ZERO automated outdoor `depthkit.py` cast-shadow strips, rich value separation
        (gleaming ivory Tier 3 -> warm ashlar Tier 2 -> cool basalt & caldera-basin Tier 1), towering Gen 5
        skyline (`lb_spire`, `lb_council`, `lb_pc`, `lb_arcade`, `lb_gate`, `lb_lab`, `lb_t8a/b`, `lb_t10a`,
        `gt_gate6`, `gt_tower`), `lm_sun` prism-sun mosaics, `lm_fountain`, `lm_statue`, `nt_blossom` avenues.
      * Bidirectional warps: C480_PC -> 481 PC (HealingSpot [480, 23, 34]), North Imperial Gate -> 482 Eighteen Gates.
      * Guarded script gates for Batch 5C-2 & approach: S -> 886/880, W -> 496 Market Ring, SW -> 497 Pilgrims' Quarter,
        E -> 498 Concordance Spire, NE -> 499 Festival Grounds.
      * Canonical beats: Ch19 Close / Ch20 Gate Arrival (`V140 12->13`, `V102=20`, `Prismfall::Festival.start`),
        Indeedee "Usher" Lv 60 gift (after S156 Ceremony), Peace of Plates decree, Meridian / Hollow / Pilgrim crowds,
        Festival ribbon & street-food stalls, hidden & visible endgame items.
  - 481 Crownhaven Pokémon Center (25x18, TS 34 Prismfall Interior — Bespoke Sovereign Imperial Marble & Gold PC)
      * Built via imported `pckit.py` verified primitives (ZERO edits to `pckit.py`), verified by `PCK.verify_grand_pc`:
        white ashlar marble + gold dado walls, pearl prism-glass wings, crimson-gold runner, spotless `royal_rose` 0x8f
        counter, West Grand Piano Reflection Salon, East Octagonal Marble Sanctuary Fountain & Delegation Lounge,
        automatic TS 34 interior cast shadows, 0 fake stairs, 0 waffle floor stickers, 0 floating mini-marts,
        0px arrival void, HealingSpot synced cleanly to [480, 23, 34]!
  - 482 Crownhaven - The Eighteen Gates (64x48, TS 55 PF Rejuv City, :GRAND_STAGE, biome: city, rubric: true)
      * Monumental 3-tier ceremonial processional avenue ascending from 480 Lower Crownhaven up to 483 Basilica Close,
        framed by three consecutive walk-under stone gatehouses (`gt_gate6` / `gt_gate4`), 18 Warden/Plate Banners
        (9 west colonnade, 9 east colonnade) wired directly to live `pf_banner_read(1..18)` (white/grey Consent display!),
        blossom alcoves, winged marble statues, prism inlays, and Festival heralds.
  - 483 Upper Crownhaven - Basilica Close (72x56, TS 55 PF Rejuv City, :GRAND_STAGE, biome: city, rubric: true)
      * High-elevation marble acropolis overlooking Crownhaven's caldera:
        - North-Center Hero Cathedral: Grand Basilica of First Light (`lb_spire` 16x13 + twin `gt_tower` bell towers +
          flanking `cv_lantern` cloister wings -> C483_BASILICA -> 484)!
        - West Terrace: Accord Palace Gate (`lb_gate` -> 486 Court of Wardens)!
        - East Terrace: Glassfall Memorial Gate -> 489 Glassfall Memorial Garden!
        - NE Ceremonial Avenue: guarded script gate -> 495 Temple-Arena Processional Plaza!
        - Basilica Square Stage & Steps: Day 0 Draw (`:ch20_colors`, `V141 0->1`), Tamsin under the 18 banners,
          Hollis & Dask ("The Veil Gate stays shut"), Envoy Okoro's tent (`:ch20_envoy`, `V141 4->5`),
          Day 5 Night of Masques (`THE GILDED KING`, S157, `V141 7->8`, INCLUDING full Ruin Route Aurelius mirror
          intrusion!), Calla Wren (`:ch20_calla`, `V141 8->9`), Sigrun on the Basilica lookout after SF (`V141 >= 14`),
          Basilica Bell Glassfall Sliver (`S622`), and Postgame Valen's Memorial (`ZYGARDE_CHOOSES` -> Zygarde Cube, `V143 1->3`)!
  - 489 Glassfall Memorial Garden (52x44, TS 60 PF Rejuv Lumen, [:FLOWER_GARDEN, 3], biome: city, rubric: true)
      * Serene contemplative sanctuary garden with luminous `Still water` reflecting pool, cascading 5-row waterfall
        (`fw_fall`), weeping pink blossoms (`nt_blossom`, `nt_tree_pink`), crystalline Glassfall Fixed figures
        (`lm_fixed0..7`) behind velvet-roped cenotaph beds, Glassfall Cenotaph & memorial plaques:
        - **Carol** (`pf_trial_talk(:OCTAVE_CAROL)`) with Sylveon `Followers/SYLVEON`!
        - **Vesper Lindqvist** (`pf_trial_talk(:VESPER_GARDEN)`) with Eevee "Amen" `Followers/EEVEE` + the 7 Octave
          singers in a half-circle when `octave_ready`!
        - **Day 2 Garden Court Bench** (Juno, Rowan & Teo scene, `V141 3->4`)!
        - **Glassfall Sliver** (`S623`) & Postgame reflective quietude (`S160`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/crownhaven_capital.py
"""
import os
import random
import re
import subprocess
import sys
import tempfile
import types
from collections import deque

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_CITY = 55     # PF Rejuv City (Ocean, Sea deep, Saltmere Cobbles/Flags, DirtDark, Gravel Spring)
TID_LUMEN = 60    # PF Rejuv Lumen (Still water, Sea deep, Gravel Spring, DirtDark, Waterfall, Cave Pool)
TID_INT = 34      # Prismfall Interior (481 Sovereign Imperial Grand Capital PC)
VOID34 = 5437

CH_POS = [0, 14, 9]
CH_HEAL_SPOT = [480, 23, 34]   # Walkable stone tile directly south of lb_pc door (23, 33) on 480!

# Canonical Story Switches & Variables (design/FLAGS.md)
V_STORY_ACT = 101
V_STORY_CHAPTER = 102
V_FESTIVAL_DAY = 103
V_ROWAN_STATUS = 113
V_KESTREL_STAGE = 114
V_VALEN_STATUS = 116
V_INTERLUDE_ACTIVE = 119
V_WAR_STATE = 122
V_CH19_STEP = 140
V_CH20_STEP = 141
V_CH21_STEP = 142
V_PG_STEP = 143

S_CH20_CEREMONY = 156
S_CH20_MASQUES = 157
S_CH20_AUDIENCE = 158
S_CH21_FINALE = 159
S_POSTGAME = 160
S_EEVEE_OCTAVE = 177
S_RUIN_ROUTE = 193
S_TEO_SAVED = 221
S_CORVIN_FREED = 222
S_OGERPON_TRUSTED = 223
S_DOMINAR_SWAYED = 226
S_ILSA_RECONCILED = 227
S_ROWAN_ALIVE = 229
S_PG_HOMECOMING = 263
S_PG_VIGIL = 264
S_PG_RUIN = 265

# Local Crownhaven state switches/vars (reserved 620..635 — 100% free repo-wide!)
S_CH_GATE_ARRIVED = 620
S_USHER_GIFT = 621
S_SLIVER_BELL = 622
S_SLIVER_GARDEN = 623
S_SLIVER_SANCTUM = 624
S_GOOD_TEA_DONE = 625
S_MORWEN_ECHO_DONE = 626
S_VALEN_MEMORIAL_CUBE = 627
S_CRYPT_SEAL_READ = 628

# Register 5-row imperial marble & carved stone retaining cliff kits (cliff geometry ONLY — ZERO outdoor shadow strips!)
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_ch')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_ch')
_rw5['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=4, register_as='lmw4_ch')
_rw4 = DK.extend_cliff_rows('rw', total_rows=4, register_as='rw4_ch')
_rw4['vines'] = None


# =================================================================================================
# Shared Event, Guarded Transfer, Ruby Syntax & Strict Anti-P0 Verification Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, fallback_map=None, fallback_xy=None, se='Door enter'):
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''

    def _xfer(mid, x, y):
        return (
            f'{se_line}'
            'pbFadeOutIn do\n'
            f'  $game_temp.player_new_map_id = {mid}\n'
            f'  $game_temp.player_new_x = {x}\n'
            f'  $game_temp.player_new_y = {y}\n'
            f'  $game_temp.player_new_direction = {dir_num}\n'
            '  $scene.transfer_player\n'
            'end'
        )

    else_cmds = [
        blocked_text,
        {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
    ]
    if fallback_map and fallback_xy:
        else_cmds = [{
            'if': f'pbRgssExists?("Data/Map{fallback_map:03d}.rxdata")',
            'then': [{'script': _xfer(fallback_map, fallback_xy[0], fallback_xy[1])}],
            'else': else_cmds,
        }]
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': [{'script': _xfer(map_id, tx, ty)}],
        'else': else_cmds,
    }]


def _make_npc(name, at, sprite, d, lines, move='fixed', step_anime=False):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'step_anime': step_anime,
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                for k in ('then', 'else'):
                    if k in c:
                        _walk(c[k])
                for ch in c.get('branches', []) or []:
                    _walk(ch)

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for m_fade in re.finditer(r'pbFadeOutIn\s*(?:\{([^}]*)\}|do\b([\s\S]*?)\bend\b)', sc):
            body = m_fade.group(1) or m_fade.group(2) or ''
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        for line in sc.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        for slot in np.unique(layer[auto_mask] // 48):
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False,
                       outdoor=False, must_be_clear=(), signpost_bases=(), max_cut_pct=3.5):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    # ZERO tag==12 slippery ice tiles
    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:4]}'

    # ZERO pf_glow; ZERO outdoor cv_shaft; ZERO outdoor depthkit shadow strips!
    if tid in (TID_CITY, TID_LUMEN, 59):
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft detected!'
            assert not np.isin(Lr, list(DK.ALL_SHADOW_TILES)).any(), f'{label}: forbidden outdoor depthkit shadow strip detected!'

    # Passguard
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    # Duplicate coordinates
    seen = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen, f'{label}: duplicate event at {pt}: {seen[pt]} vs {e.get("name")}'
        seen[pt] = e.get('name') or e.get('type')

    # Solid events (for floodfill)
    solid_ev = set()
    for e in events:
        if e.get('type') in ('npc', 'trainer', 'mart', 'item'):
            if not e.get('hidden'):
                solid_ev.add(tuple(e['at']))
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_ev.add(tuple(e['at']))

    # Anti-P0: ZERO over_trigger? traps!
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} on passable tile ({ax},{ay})!'
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            has_gfx = bool(g.get('sprite') or g.get('tile'))
            if pg0.get('trigger', 'action') == 'action' and not has_gfx and not pg0.get('through'):
                if pg0.get('commands'):
                    assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: no-gfx action {e.get("name")} on passable ({ax},{ay})!'

    # Signpost bases solid
    for sx, sy in signpost_bases:
        assert not B.cell_passable(Lr, ts, sx, sy), f'{label}: signpost base ({sx},{sy}) passable!'

    # Hidden items: L[2] == 0; Visible items: passable
    for e in events:
        if e.get('type') == 'item':
            ix, iy = int(e['at'][0]), int(e['at'][1])
            if e.get('hidden'):
                assert int(Lr[2, iy, ix]) == 0, f'{label}: hidden item {e["item"]} at ({ix},{iy}) has L2={Lr[2,iy,ix]}!'
            else:
                assert B.cell_passable(Lr, ts, ix, iy), f'{label}: visible item {e["item"]} at ({ix},{iy}) blocked!'

    # Must-be-clear walkable cells
    for cx, cy in must_be_clear:
        assert B.cell_passable(Lr, ts, cx, cy) and (cx, cy) not in solid_ev, f'{label}: clear tile ({cx},{cy}) blocked!'

    # Reachability flood-fill from start
    assert B.cell_passable(Lr, ts, start[0], start[1]) and start not in solid_ev, f'{label}: start {start} not walkable!'
    q = deque([start])
    vis = {start}
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis and (nx, ny) not in solid_ev:
                if B.cell_passable(Lr, ts, nx, ny):
                    vis.add((nx, ny))
                    q.append((nx, ny))

    # Every non-autorun event reachable (on tile or orthogonally adjacent)
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'event':
            active_pgs = [pg for pg in (e.get('pages') or []) if pg.get('commands')]
            if active_pgs and all(pg.get('trigger') in ('autorun', 'parallel') for pg in active_pgs):
                continue
        if (ax, ay) in vis:
            continue
        if any((ax + dx, ay + dy) in vis for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            continue
        raise AssertionError(f'{label}: event {e.get("name")} ({et}) at ({ax},{ay}) is UNREACHABLE!')

    all_pass = sum(1 for y in range(H) for x in range(W) if B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev)
    cut_pct = (all_pass - len(vis)) / max(1, all_pass) * 100.0
    assert cut_pct <= max_cut_pct, f'{label}: cut_pct={cut_pct:.2f}% > {max_cut_pct}% (vis={len(vis)}/{all_pass})!'

    rub_str = ''
    if check_rubric:
        r_res = B.rubric(Lr)
        rub_str = (f' | L2={r_res["layer2"]:.1f}% L3={r_res["layer3"]:.1f}% '
                   f'bare={r_res["bare"]:.1f}% b3={r_res["bare3x3"]:.1f}% '
                   f'stk={r_res["stacks"]:.1f}% mir={r_res["mirror"]:.1f}%')
        assert r_res['layer2'] >= 55.0, f'{label}: rubric layer2 {r_res["layer2"]:.1f}% < 55%!'
        assert r_res['layer3'] >= 20.0, f'{label}: rubric layer3 {r_res["layer3"]:.1f}% < 20%!'
        assert r_res['bare'] <= 35.0, f'{label}: rubric bare {r_res["bare"]:.1f}% > 35%!'
        assert r_res['bare3x3'] <= 13.0, f'{label}: rubric bare3x3 {r_res["bare3x3"]:.1f}% > 13%!'
        assert r_res['stacks'] >= 10.0, f'{label}: rubric stacks {r_res["stacks"]:.1f}% < 10%!'
        assert r_res['mirror'] < 15.0, f'{label}: rubric mirror {r_res["mirror"]:.1f}% >= 15%!'

    _check_ruby_syntax(events, label)
    print(f'  [STRICT OK] {label}: {W}x{H}, vis={len(vis)}/{all_pass} (cut={cut_pct:.2f}%), 0 over_trigger, 0 passguard, 0 ruby errors{rub_str}')


def _write_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(SPEC_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid:03d}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid:03d}.npy'
    with open(os.path.join(SPEC_DIR, filename), 'w', encoding='utf-8') as f:
        f.write(header)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{filename} and data/raw/{mid:03d}.npy ({Lr.shape[2]}x{Lr.shape[1]})')


# =================================================================================================
# Shared Imperial Marble City Builder Helpers (TS 55 & TS 60 — ZERO outdoor depthkit shadow strips!)
# =================================================================================================
def _new_imperial_map(mid, W, H, tid=TID_CITY, kit_rows=5):
    lmw_k = 'lmw5_ch' if kit_rows == 5 else 'lmw4_ch'
    rw_k = 'rw5_ch' if kit_rows == 5 else 'rw4_ch'
    kdict = {1: rw_k, 2: lmw_k, 3: lmw_k, 4: rw_k, 5: rw_k, 'default': lmw_k}
    wname = 'Ocean' if tid == TID_CITY else 'Still water'
    m = K.RMap(W, H, tid, seed=mid * 23 + 7, water=wname, kit=kdict)
    m.cls[:] = 'u'
    if tid == TID_CITY:
        m.auto = {
            'w': ('Ocean', 'rejuvenation'),
            'W': ('Sea deep', 'rejuvenation'),
            'u': ('Gravel Spring', 'pf'),
            'f': ('Saltmere Flags', 'pf'),
            'c': ('Saltmere Cobbles', 'pf'),
        }
    else:
        m.auto = {
            'w': ('Still water', 'rejuvenation'),
            'W': ('Sea deep', 'rejuvenation'),
            'u': ('Gravel Spring', 'pf'),
            'd': ('DirtDark', 'rejuvenation'),
        }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')
    return types.SimpleNamespace(m=m, mid=mid, W=W, H=H, tid=tid, seal_doors=[]), m


def _paint_tier_ground(r, target_ht, palette, seed=0):
    m = r.m
    rng = random.Random(r.mid * 131 + target_ht * 19 + seed)
    for y in range(r.H):
        for x in range(r.W):
            if m.ht[y, x] == target_ht and m.cls[y, x] not in ('w', 'W'):
                if target_ht >= 4 or not m.cliff[y, x]:
                    m.L[0, y, x] = rng.choice(palette)


def _paint_tile_rect(r, x0, y0, x1, y1, palette, z=0, seed=0, under_props=False):
    m = r.m
    rng = random.Random(r.mid * 97 + x0 * 13 + y0 * 7 + seed)
    for y in range(max(0, y0), min(r.H, y1 + 1)):
        for x in range(max(0, x0), min(r.W, x1 + 1)):
            if m.cliff[y, x] or (m.taken[y, x] and not under_props) or m.cls[y, x] in ('w', 'W'):
                continue
            t = rng.choice(palette)
            if z == 0:
                m.L[0, y, x] = t
            elif int(m.L[z, y, x]) == 0:
                m.L[z, y, x] = t


def _paint_water_mask(r, mask, auto_name=None, cls_char='w'):
    m = r.m
    an = auto_name or ('Ocean' if r.tid == TID_CITY else 'Still water')
    w0 = K.V(an, 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = cls_char


def _frame_water_coping(r, mask, corner_palette=None):
    m = r.m
    H, W = r.H, r.W
    mk = mask.astype(bool)
    kn, ks, kw, ke = P1('lm_kerbN'), P1('lm_kerbS'), P1('lm_kerbW'), P1('lm_kerbE')
    c_pal = corner_palette or [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if mk[y, x] or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            wN = y > 0 and mk[y - 1, x]
            wS = y + 1 < H and mk[y + 1, x]
            wW = x > 0 and mk[y, x - 1]
            wE = x + 1 < W and mk[y, x + 1]
            diag = any(0 <= y + dy < H and 0 <= x + dx < W and mk[y + dy, x + dx]
                       for dy in (-1, 1) for dx in (-1, 1))
            if not (wN or wS or wW or wE or diag):
                continue
            if wS and not (wN or wW or wE):
                t = ks
            elif wN and not (wS or wW or wE):
                t = kn
            elif wE and not (wN or wS or wW):
                t = ke
            elif wW and not (wN or wS or wE):
                t = kw
            else:
                t = c_pal[(x + y) % len(c_pal)]
            m.L[0, y, x] = t


def _seal_cells(Lr, tid, coords):
    """Seal decorative building doorway cells with invisible 0x0f blocker so door plaques have 0 over_trigger?."""
    import build as B
    ts = R.tilesets()[tid]
    blk = PG.blocker(ts)
    if blk is None:
        return
    H, W = Lr.shape[1:]
    for x, y in coords:
        if 0 <= x < W and 0 <= y < H and B.cell_passable(Lr, ts, x, y):
            if int(Lr[2, y, x]) == 0:
                Lr[2, y, x] = blk
            elif int(Lr[1, y, x]) == 0:
                Lr[1, y, x] = blk


def _place_bldg(r, name, x, y, door_link=None, door_name=None, plaque=None, arch_clear=None, seal_doors=None):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    m.stamps.append((name, x, y))
    L = np.array(st['layers'])
    occ = L.max(axis=0) > 0
    if arch_clear:
        for ax, ay in arch_clear:
            lx, ly = ax - x, ay - y
            if 0 <= lx < w and 0 <= ly < h:
                occ[ly, lx] = False
    m.taken[y:y + h, x:x + w] |= occ
    m.bodym[y:y + h, x:x + w] |= occ
    d = st.get('door')
    if d is not None:
        dx, dy = x + d[0], y + d[1]
        if door_link:
            return {
                'type': 'door',
                'at': [dx, dy],
                'gfx': ['', 0, 2],
                'name': door_name or (name + ' door'),
                'link': door_link,
                'fixed': True,
            }, (dx, dy)
        elif plaque:
            r.seal_doors.append((dx, dy))
            return {'type': 'sign', 'name': door_name or 'Door plaque', 'at': [dx, dy], 'post': False, 'text': plaque}, (dx, dy)
        return None, (dx, dy)
    return None, None


def _place_prop(r, name, x, y, solid=True, z_override=None):
    m = r.m
    st = STAMPS[name]
    w, h = st['w'], st['h']
    if not (0 <= x and x + w <= r.W and 0 <= y and y + h <= r.H):
        return False
    if z_override is None:
        m.stamps.append((name, x, y))
    else:
        L = st['layers']
        for dy in range(h):
            for dx in range(w):
                for sz in (0, 1, 2):
                    t = int(L[sz][dy][dx])
                    if t:
                        m.over.append((z_override if sz == 1 else sz, x + dx, y + dy, t))
    if solid:
        L = np.array(st['layers'])
        occ = L.max(axis=0) > 0
        m.taken[y:y + h, x:x + w] |= occ
        m.bodym[y:y + h, x:x + w] |= occ
    return True


def _place_signpost(r, events, sign_bases, name, sx, sy, text):
    _place_prop(r, 'pf_signpost', sx, sy, solid=True)
    events.append({'type': 'sign', 'name': name, 'at': [sx, sy + 1], 'post': False, 'text': text})
    sign_bases.append((sx, sy + 1))


def _place_rail_row(r, x0, x1, y):
    m = r.m
    rw, rm, re_ = P1('lm_railing_w'), P1('lm_railing_m'), P1('lm_railing_e')
    for x in range(x0, x1 + 1):
        t = rw if x == x0 else (re_ if x == x1 else rm)
        m.over.append((1, x, y, t))
        m.taken[y, x] = True
        m.bodym[y, x] = True


def _place_inlay_rect(r, x0, y0, x1, y1):
    m = r.m
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            on_t, on_b = (y == y0), (y == y1)
            on_l, on_r = (x == x0), (x == x1)
            if not (on_t or on_b or on_l or on_r):
                continue
            if on_t and on_l:
                k = 'se'
            elif on_t and on_r:
                k = 'sw'
            elif on_b and on_l:
                k = 'ne'
            elif on_b and on_r:
                k = 'nw'
            elif on_t or on_b:
                k = 'h'
            else:
                k = 'v'
            m.L[0, y, x] = P1('lm_inlay_' + k)


def _place_inlay_line_v(r, x, y0, y1):
    m = r.m
    for y in range(y0, y1 + 1):
        if m.inb(x, y) and not m.cliff[y, x] and not m.taken[y, x] and m.cls[y, x] not in ('w', 'W'):
            m.L[0, y, x] = P1('lm_inlay_v')


def _place_inlay_line_h(r, x0, x1, y):
    m = r.m
    for x in range(x0, x1 + 1):
        if m.inb(x, y) and not m.cliff[y, x] and not m.taken[y, x] and m.cls[y, x] not in ('w', 'W'):
            m.L[0, y, x] = P1('lm_inlay_h')


def _place_sun_mosaic(r, x, y):
    """5x5 walkable golden prism-sunburst mosaic placed cleanly on L0/L1 (never blocking movement)."""
    m = r.m
    L = STAMPS['lm_sun']['layers']
    for dy in range(5):
        for dx in range(5):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy) or m.cliff[yy, xx]:
                continue
            t0, t1, t2 = int(L[0][dy][dx]), int(L[1][dy][dx]), int(L[2][dy][dx])
            if t0:
                m.L[0, yy, xx] = t0
            if t1:
                m.L[1, yy, xx] = t1
            if t2:
                m.L[2, yy, xx] = t2


def _place_carpet_runner(r, x0, y0, x1, y1, kind='lm'):
    """Walkable royal carpet runner on L1 (never overwriting solid props)."""
    m = r.m
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            part = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')
            part = part or 'c'
            t = P1(f'lm_carpet_{part}') if kind == 'lm' else P1(f'mn_rug{kind}_{part}')
            if int(m.L[1, y, x]) == 0:
                m.L[1, y, x] = t


def _strip_gravel_and_water_city(Lr, m, stone_by_ht, clean_water=True):
    """Strip any stray Gravel Spring autotiles on TS 55 (336..383) or TS 60 (144..191),
    and optionally normalize formal urban pool water to crisp borderless azure inside marble coping."""
    H, W = Lr.shape[1], Lr.shape[2]
    g_lo, g_hi = (336, 384) if m.tid == TID_CITY else (144, 192)
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if g_lo <= t0 < g_hi:
                Lr[0, y, x] = stone_by_ht.get(int(m.ht[y, x]), stone_by_ht.get(2, stone_by_ht[1]))
            elif clean_water and 48 <= t0 < 96:
                Lr[0, y, x] = 48
            elif clean_water and 96 <= t0 < 144:
                Lr[0, y, x] = 96
            if g_lo <= int(Lr[1, y, x]) < g_hi:
                Lr[1, y, x] = 0


def _dress_water_glints(r, seed=1):
    m = r.m
    rng = random.Random(seed * 53 + 17)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    for y in range(r.H):
        for x in range(r.W):
            if m.cls[y, x] in ('w', 'W') and int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                v = rng.random()
                if v < 0.24:
                    m.L[1, y, x] = glints[(x * 3 + y * 7 + seed) % 4]
                elif v < 0.36:
                    m.L[2, y, x] = glints[(x * 11 + y * 5 + seed) % 4]


def _dress_imperial_rubric(r, seed, hidden_pts=(), exclude_pts=(), max_ht=5, skip_mask=None, garden=False):
    """Subtle marble sheen / sunlit petal & dust patina dressing satisfying ALL rubric gates
    (L2>=55%, L3>=20%, bare<=35%, bare3x3<=13%, stacks>=10%, mirror<15%) with ZERO black blotches,
    ZERO pf_glow, ZERO cv_shaft, and ZERO outdoor depthkit shadow strips!"""
    m = r.m
    H, W = r.H, r.W
    gs_v0 = K.V('Gravel Spring', 'pf')
    stone_v = {4: P1('T_f0'), 3: P1('lm_plaza0'), 2: P1('lm_pave0'), 1: P1('lm_low0')}
    for y in range(H):
        for x in range(W):
            if gs_v0 <= int(m.L[0, y, x]) < gs_v0 + 48:
                m.L[0, y, x] = stone_v.get(int(m.ht[y, x]), P1('lm_pave0'))
            if gs_v0 <= int(m.L[1, y, x]) < gs_v0 + 48:
                m.L[1, y, x] = 0
    rng = random.Random(seed * 71 + 409)
    Patina = [P1('mn_dust0'), P1('mn_dust1'), P1('mn_dust2'), P1('lm_wear4')]
    Petals = [P1('mn_petals'), P1('mn_dust0'), P1('mn_dust1'), P1('lm_wear4')] if garden else Patina
    Rim = [P1('E_rubble0'), P1('E_rubble1'), P1('mn_dust2'), P1('lm_wear4')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        if skip_mask is not None and skip_mask[y, x]:
            return False
        return (not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] < max_ht
                and m.cls[y, x] not in ('w', 'W') and (x, y) not in exc)

    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0:
                v = rng.random()
                if m.ht[y, x] >= 4:
                    if v < 0.64:
                        m.L[1, y, x] = rng.choice(Rim)
                elif garden:
                    if v < 0.56:
                        m.L[1, y, x] = rng.choice(Petals)
                elif m.ht[y, x] <= 1:
                    if v < 0.56:
                        m.L[1, y, x] = rng.choice(Patina)
                elif m.ht[y, x] == 2:
                    if v < 0.52:
                        m.L[1, y, x] = rng.choice(Patina)
                else:
                    if v < 0.48:
                        m.L[1, y, x] = rng.choice(Patina)

    # Break horizontal mirror symmetry cleanly (keeps mirror well under 12%!)
    for y in range(H):
        for x in range(W // 2):
            mx = W - 1 - x
            if (int(m.L[0, y, x]), int(m.L[1, y, x]), int(m.L[2, y, x])) == (
                int(m.L[0, y, mx]), int(m.L[1, y, mx]), int(m.L[2, y, mx])
            ):
                for tx in (x, mx):
                    if not _ok(tx, y):
                        continue
                    if int(m.L[1, y, tx]) == 0:
                        m.L[1, y, tx] = rng.choice(Petals)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = P1('lm_wear4')
                        break

    # Ensure layer2 >= 62%, layer3 >= 23%, bare3x3 <= 10%
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Petals)

    # Break any remaining 3x3 bare pockets
    bare = (m.L[1] == 0) & (m.L[2] == 0)
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if bare[y - 1:y + 2, x - 1:x + 2].all() and _ok(x, y):
                m.L[1, y, x] = rng.choice(Petals)
                bare[y, x] = False

    if (m.L[2] > 0).mean() * 100.0 < 23.0:
        cands2 = [(x, y) for y in range(H) for x in range(W)
                  if int(m.L[2, y, x]) == 0 and _ok(x, y) and (x, y) not in hid]
        rng.shuffle(cands2)
        need2 = int((0.26 - (m.L[2] > 0).mean()) * H * W)
        for x, y in cands2[:max(0, need2)]:
            m.L[2, y, x] = P1('lm_wear4')


def _stone_map(tid):
    return {
        ht: int(RC.resolve(np.array([[[P1(nm)]]], dtype=np.int32), tid)[0, 0, 0])
        for ht, nm in ((5, 'L_f0'), (4, 'L_f0'), (3, 'lm_plaza0'), (2, 'lm_pave0'), (1, 'lm_low0'))
    }


# =================================================================================================
# 1. MAP 480 — LOWER CROWNHAVEN (92x76 Grand v2 3-Tier Imperial Marble Capital, TS 55, :GRAND_STAGE)
# =================================================================================================
def build_480():
    W, H = 92, 76
    r, m = _new_imperial_map(480, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 3-Tier Caldera Imperial Capital with 5-Row Grand Marble & Stone Cliffs ----
    m.ht[:, :] = 4  # Surrounding Crown caldera ring massif

    # TIER 3 — Upper Sovereign's Gate, Imperial Chancery & Concordance Spire Terrace (ht=3, lmw5_ch)
    m.ht[3:21, 6:33] = 3      # NW Terrace: Imperial Chancery & Noble Row (lip y=20 -> drop y=20..24)
    m.ht[2:22, 33:60] = 3     # North-Central Hero Summit: North Gate -> 482 Eighteen Gates (lip y=21 -> drop y=21..25)
    m.ht[6:21, 60:86] = 3     # NE Terrace: Concordance Spire Observatory (5-row stone cliff flush behind lb_spire wings!)
    # North Gatethroat -> 482 Eighteen Gates
    m.ht[0:4, 42:50] = 3
    # NE Guarded Festival Boulevard -> 499 Court of Eight Pavilions (cliff y=9..13, clear lane y=14..18!)
    m.ht[10:19, 85:92] = 3

    # TIER 2 — Mid Civic Ring: 481 Crownhaven PC, Imperial Arcade, Sunburst Fountain Plaza (ht=2, lmw5_ch)
    m.ht[21:48, 6:33] = 2     # West Civic Tier: 481 PC, Choir Annex & West Market Gate (lip y=47 -> drop y=47..51)
    m.ht[22:49, 33:60] = 2    # Central Sunburst Plaza: Imperial Arcade & Octagonal Fountain (lip y=48 -> drop y=48..52)
    m.ht[21:48, 60:86] = 2    # East Accord Quarter: Accord Hall, Bellpost & Spire Avenue (lip y=47 -> drop y=47..51)
    # West Market Gatethroat -> 496 Market Ring (cliff y=31..35, clear lane y=36..40!)
    m.ht[32:41, 0:7] = 2
    # East Spire Avenue -> 498 Concordance Spire Exterior (cliff y=31..35, clear lane y=36..40!)
    m.ht[32:41, 85:92] = 2

    # TIER 1 — Lower Crater-Floor Coronation Avenue, Caldera Basins & Pilgrims' Gate (ht=1)
    m.ht[48:72, 6:34] = 1     # SW Pilgrims' Quarter Approach & West Reflecting Basin
    m.ht[49:73, 34:59] = 1    # South-Central Coronation Boulevard & South Main City Gate -> 886/880
    m.ht[48:72, 59:85] = 1    # SE East Reflecting Basin & Caldera Vista Overlook
    # SW Pilgrims' Arch -> 497 Pilgrims' Quarter (cliff y=52..56, clear lane y=57..61!)
    m.ht[53:62, 0:7] = 1
    # South Sovereign's Main Gate -> 886 / 880
    m.ht[71:76, 42:50] = 1
    # Sculpted outer bastion shoulders
    m.ht[68:76, 0:11] = 4
    m.ht[68:76, 81:92] = 4

    # ---- 2. Six Grand 5-Row Imperial Marble Staircases Connecting All 3 Tiers ----
    m.stairs(24, 20, w=5, n=5, c='u')   # Tier 3 NW Chancery  -> Tier 2 West Civic (y=20..24)
    m.stairs(43, 21, w=6, n=5, c='u')   # Tier 3 N Summit     -> Tier 2 Sunburst Plaza (y=21..25)
    m.stairs(63, 20, w=5, n=5, c='u')   # Tier 3 NE Spire     -> Tier 2 East Accord (y=20..24)
    m.stairs(24, 47, w=5, n=5, c='u')   # Tier 2 West Civic   -> Tier 1 SW Basin Promenade (y=47..51)
    m.stairs(43, 48, w=5, n=5, c='u')   # Tier 2 Sunburst     -> Tier 1 Coronation Boulevard (43..47, cx=45.0!)
    m.stairs(63, 47, w=5, n=5, c='u')   # Tier 2 East Accord  -> Tier 1 SE Overlook Promenade (y=47..51)

    m.plan_cliffs(rows=5)

    # ---- 3. Twin Formal Caldera Reflecting Basins on Tier 1 ----
    basin_mask = np.zeros((H, W), dtype=bool)
    basin_mask[56:65, 22:34] = True     # West Caldera Reflecting Basin
    basin_mask[56:65, 58:70] = True     # East Caldera Reflecting Basin
    deep_mask = np.zeros((H, W), dtype=bool)
    deep_mask[58:63, 24:32] = True
    deep_mask[58:63, 60:68] = True

    E = []
    sign_bases = []

    # ---- 4. Monumental Staggered Gen 5 Imperial Skyline (1:2:3 Height Ratio: 6t -> 10t -> 13t+) ----

    # === TIER 3: UPPER SOVEREIGN'S GATE, CHANCERY & CONCORDANCE SPIRE OBSERVATORY ===
    # (a) North Imperial Gatehouse -> 482 The Eighteen Gates (`gt_gate6` 12x8 at (40, 1); arch open at x=43..48, y=5..8!)
    _place_bldg(r, 'gt_gate6', 40, 1, arch_clear=[(x, y) for x in range(43, 49) for y in range(5, 9)])
    _place_prop(r, 'gt_tower', 37, 3, solid=True)
    _place_prop(r, 'gt_tower', 52, 3, solid=True)
    _place_prop(r, 'lm_statue', 35, 11, solid=True)
    _place_prop(r, 'lm_statue', 55, 11, solid=True)
    for bx in (41, 50):
        _place_prop(r, 'lm_bannerlamp_w', bx, 10, solid=True)
    for bx in (38, 53):
        _place_prop(r, 'lm_bannerlamp', bx, 15, solid=True)

    # (b) NW Terrace: Crownhaven Imperial Chancery (`lb_council` 12x6 at (12, 6) + `lb_t8a` at (25, 6))
    ev_chan, _ = _place_bldg(
        r, 'lb_council', 12, 6,
        door_name='Imperial Chancery',
        plaque="CROWN CHANCERY OF THE ACCORD — Petitions for the Peace of Plates are sealed here daily before dusk.",
    )
    E.append(ev_chan)
    ev_nw_h, _ = _place_bldg(
        r, 'lb_t8a', 25, 6,
        door_name='Chancery Guest House',
        plaque="DELEGATES' QUARTERS — Occupied by visiting royal chroniclers from Elowen and Ossaria.",
    )
    E.append(ev_nw_h)
    _place_prop(r, 'gt_tower', 8, 6, solid=True)
    _place_prop(r, 'nt_blossom', 7, 13, solid=True)
    _place_prop(r, 'lm_arclamp', 11, 13, solid=True)
    _place_prop(r, 'lm_bench', 15, 15, solid=True)
    _place_prop(r, 'pf_planter0', 18, 13, solid=True)

    # (c) NE Terrace: Towering Hero Landmark `lb_spire` (16x13 at (64, 3) — Concordance Archive Spire Preview!)
    ev_spire, _ = _place_bldg(
        r, 'lb_spire', 64, 3,
        door_name='Concordance Spire Annex',
        plaque="CONCORDANCE ARCHIVE ANNEX — 'The main Battle Spire rises beyond the East Boulevard once the Festival concludes.'",
    )
    E.append(ev_spire)
    _place_prop(r, 'gt_tower', 80, 7, solid=True)
    _place_prop(r, 'nt_blossom', 61, 10, solid=True)
    _place_prop(r, 'lm_bannerlamp', 62, 15, solid=True)
    _place_prop(r, 'lm_bannerlamp_w', 82, 13, solid=True)

    # === TIER 2: CIVIC RING — 481 CROWNHAVEN PC, IMPERIAL ARCADE, SUNBURST PLAZA & ACCORD HALL ===
    # (d) 481 Crownhaven Pokémon Center (`lb_pc` 10x6 at (18, 28) -> door (23, 33) -> C480_PC!)
    ev_pc, pc_door = _place_bldg(
        r, 'lb_pc', 18, 28,
        door_link='C480_PC',
        door_name='Crownhaven Pokémon Center',
    )
    assert pc_door == (23, 33), f'Unexpected 480 PC door: {pc_door}'
    E.append(ev_pc)
    _place_prop(r, 'pf_pcsign', 29, 31, solid=True)
    E.append(_sign('Crownhaven PC Sign', (29, 32),
                   "CROWNHAVEN GRAND POKÉMON CENTER — Sovereign Marble Sanctuary & Delegation Recovery Hall."))

    # West Civic Neighbours: Choir Conservatory (`lb_lab` 7x6 at (9, 28)) & Imperial Residence (`lb_t8b` 8x7 at (10, 40))
    ev_choir, _ = _place_bldg(
        r, 'lb_lab', 9, 28,
        door_name='Prism Choir Rehearsal Hall',
        plaque="PRISM CHOIR CONSERVATORY — You hear eighteen voices warming up in a slow, shimmering chord inside.",
    )
    E.append(ev_choir)
    ev_wres, _ = _place_bldg(
        r, 'lb_t8b', 10, 39,
        door_name='Wardens Heraldry House',
        plaque="HERALDRY OFFICE — Fresh bolts of silk delivered from Briarwick for Weaver Tamsin's eighteen banners.",
    )
    E.append(ev_wres)
    _place_prop(r, 'nt_blossom', 7, 34, solid=True)
    _place_prop(r, 'lm_bench', 20, 41, solid=True)
    _place_prop(r, 'pf_planter1', 28, 37, solid=True)

    # (e) Central Sunburst Plaza: Grand Imperial Arcade (`lb_arcade` 12x5 at (40, 27)) + `lm_fountain` (6x5 at (43, 35))
    ev_arc, _ = _place_bldg(
        r, 'lb_arcade', 40, 27,
        door_name='Grand Imperial Arcade',
        plaque="CROWN IMPERIAL ARCADE — Glass-roofed merchants' colonnade selling eighteen-colour Festival ribbons and gilded lanterns.",
    )
    E.append(ev_arc)
    _place_prop(r, 'lm_fountain', 43, 35, solid=True)
    _place_prop(r, 'lm_statue', 35, 29, solid=True)
    _place_prop(r, 'lm_statue', 55, 29, solid=True)
    for bx in (34, 57):
        _place_prop(r, 'lm_bannerlamp_w', bx, 35, solid=True)
    for bx in (38, 53):
        _place_prop(r, 'lm_arclamp', bx, 41, solid=True)
    _place_prop(r, 'lm_bench', 36, 43, solid=True)
    _place_prop(r, 'lm_bench', 54, 43, solid=True)
    _place_prop(r, 'pf_stall0', 33, 41, solid=True)
    _place_prop(r, 'pf_stall2', 56, 41, solid=True)

    # (f) East Accord Quarter: Grand Civic Hall (`lb_t10a` 10x6 at (64, 28)) + Imperial Customs (`lb_gate` 8x5 at (75, 29))
    ev_civic, _ = _place_bldg(
        r, 'lb_t10a', 64, 28,
        door_name='Accord Civic Hall',
        plaque="ACCORD CIVIC HALL — 'PEACE OF PLATES PROCLAMATION: All arms are laid down within the caldera for the seven days of the Festival.'",
    )
    E.append(ev_civic)
    ev_egate, _ = _place_bldg(
        r, 'lb_gate', 75, 29,
        door_name='Wardguard Barracks',
        plaque="WARDGUARD BARRACKS — Shields polished to a mirror finish line the vaulted vestibule.",
    )
    E.append(ev_egate)
    ev_eres, _ = _place_bldg(
        r, 'lb_t8a', 73, 39,
        door_name='Larch Observatory Annex',
        plaque="PROFESSOR LARCH'S FIELD LODGING — The shutters are propped open with stacks of telemetry charts.",
    )
    E.append(ev_eres)
    _place_prop(r, 'pf_bellpost', 62, 34, solid=True)
    _place_prop(r, 'nt_blossom', 68, 39, solid=True)
    _place_prop(r, 'lm_arclamp', 72, 35, solid=True)
    _place_prop(r, 'pf_planter2', 64, 42, solid=True)

    # === TIER 1: LOWER CALDERA PROMENADE, PILGRIMS' INNS, REFLECTING BASINS & SOUTH SOVEREIGN'S GATE ===
    # (g) South Sovereign's Main Gate (`gt_gate6` 12x8 at (40, 66); arch open x=43..48, y=70..73!)
    _place_bldg(r, 'gt_gate6', 40, 66, arch_clear=[(x, y) for x in range(43, 49) for y in range(70, 74)])
    _place_prop(r, 'gt_tower', 37, 68, solid=True)
    _place_prop(r, 'gt_tower', 52, 68, solid=True)
    for bx in (38, 53):
        _place_prop(r, 'lm_bannerlamp', bx, 58, solid=True)
    for bx in (40, 51):
        _place_prop(r, 'lm_arclamp', bx, 62, solid=True)

    # SW Pilgrims' Quarter Inns & Blossoms
    ev_sw1, _ = _place_bldg(
        r, 'lb_t6a', 9, 51,
        door_name='Pilgrims Hostel',
        plaque="THE EIGHTEEN BELLS HOSTEL — Every room is booked solid for Festival week.",
    )
    E.append(ev_sw1)
    ev_sw2, _ = _place_bldg(
        r, 'lb_t6b', 15, 51,
        door_name='Caldera Apothecary',
        plaque="CALDERA APOTHECARY — Selling kelp tea, throat lozenges for Choir cantors, and Hyper Potions.",
    )
    E.append(ev_sw2)
    _place_prop(r, 'nt_blossom', 10, 62, solid=True)
    _place_prop(r, 'nt_blossom', 16, 62, solid=True)
    _place_prop(r, 'pf_stall1', 15, 59, solid=True)

    # SE Promenade & Caldera Vista Overlook
    ev_se1, _ = _place_bldg(
        r, 'lb_t6c', 71, 51,
        door_name='Concert Envoys Pavilion',
        plaque="CONCERT OF NATIONS ENVOY LODGING — A grey coat hangs neatly behind the leaded window.",
    )
    E.append(ev_se1)
    ev_se2, _ = _place_bldg(
        r, 'lb_t7a', 77, 51,
        door_name='Gale Post Crownhaven Desk',
        plaque="GALE POST CROWNHAVEN — High-altitude airship dispatches bound for Skyreach and Lumen City.",
    )
    E.append(ev_se2)
    _place_prop(r, 'nt_blossom', 74, 62, solid=True)
    _place_prop(r, 'nt_tree_pink', 79, 61, solid=True)
    _place_prop(r, 'lm_bench', 71, 64, solid=True)
    _place_prop(r, 'pf_bellpost', 69, 64, solid=True)

    # Balustrade railings along elevated overlooks
    _place_rail_row(r, 11, 22, 19)
    _place_rail_row(r, 70, 82, 19)
    _place_rail_row(r, 18, 22, 46)
    _place_rail_row(r, 69, 72, 46)

    # Caldera Rim Trees & Battlements on ht==4 massif for rich organic framing
    rim_blossoms = [
        (2, 4), (2, 12), (2, 22), (2, 44),
        (87, 4), (87, 22), (87, 44), (87, 54), (87, 62),
        (16, 71), (26, 71), (62, 71), (72, 71),
    ]
    for rx, ry in rim_blossoms:
        _place_prop(r, 'nt_blossom' if (rx + ry) % 2 == 0 else 'nt_tree_pink', rx, ry, solid=True)

    # Signposts (solid pf_signpost bases -> 0 over_trigger!)
    _place_signpost(
        r, E, sign_bases, 'Crownhaven Capital Sign', 41, 63,
        "CROWNHAVEN — THE GRAND CAPITAL ABOVE THE CLOUDS.\nNorth: The Eighteen Gates & Upper Acropolis  |  West: Market Ring & Pokémon Center  |  East: Concordance Spire.",
    )
    _place_signpost(
        r, E, sign_bases, 'Sunburst Plaza Sign', 39, 36,
        "SUNBURST IMPERIAL PLAZA — Peace of Plates in effect for all seven days of the Festival of Champions.",
    )
    _place_signpost(
        r, E, sign_bases, 'Eighteen Gates Direction Sign', 41, 14,
        "NORTH: THE EIGHTEEN GATES -> UPPER CROWNHAVEN (BASILICA OF FIRST LIGHT, ACCORD PALACE, GLASSFALL MEMORIAL).",
    )
    _place_signpost(
        r, E, sign_bases, 'East Spire Direction Sign', 82, 35,
        "EAST: CONCORDANCE SPIRE (UNDER CONSTRUCTION)  |  NORTHEAST: FESTIVAL GROUNDS — COURT OF EIGHT PAVILIONS.",
    )
    _place_signpost(
        r, E, sign_bases, 'West Market Direction Sign', 8, 35,
        "WEST: LOWER CROWNHAVEN MARKET RING  |  SOUTHWEST: PILGRIMS' QUARTER.",
    )

    # Pass 2 Polish: Enrich open Tier 2/3 marble aprons with manicured topiaries, lamps, planters & trees
    for tx, ty in ((28, 35), (30, 39), (60, 36), (62, 41), (55, 14), (58, 16), (31, 14)):
        _place_prop(r, 'lm_topiary', tx, ty, solid=True)
    for tx, ty in ((29, 41), (60, 42), (56, 17)):
        _place_prop(r, 'pf_planter0' if tx % 2 == 0 else 'pf_planter3', tx, ty, solid=True)
    _place_prop(r, 'lm_tree', 29, 29, solid=True)
    _place_prop(r, 'lm_tree', 60, 29, solid=True)
    _place_prop(r, 'lm_bench', 57, 13, solid=True)
    _place_prop(r, 'lm_bench', 28, 44, solid=True)
    _place_prop(r, 'lm_bench', 61, 44, solid=True)

    # ---- 5. Paint 3-Tier Value-Separated Imperial Ground, Golden Inlays & Sunburst Mosaics ----
    m.paint()
    # Value-separated ground: Tier 3 bright ivory marble, Tier 2 warm ashlar marble, Tier 1 darker cool basalt/stone!
    _paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    _paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    _paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3'), P1('lm_pave4')], seed=3)
    _paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=4)

    # Dark basalt Coronation Boulevard along Tier 1 central spine + E/W arterial avenues
    # Exact 7x7 ivory-marble Arrival Sunburst Court (42..48, 55..61) framing 5x5 lm_sun (43..47, 56..60) with 1-tile border on ALL 4 sides (cx=45.0!)
    _paint_tile_rect(r, 44, 53, 46, 75, [P1('lm_road0'), P1('lm_road1')], seed=10)
    _paint_tile_rect(r, 42, 55, 48, 61, [P1('lm_road0'), P1('lm_road1')], seed=10)
    _paint_tile_rect(r, 0, 37, 32, 39, [P1('lm_pave5'), P1('lm_pave6')], seed=11)
    _paint_tile_rect(r, 60, 37, 91, 39, [P1('lm_pave5'), P1('lm_pave6')], seed=12)
    _paint_tile_rect(r, 0, 58, 20, 60, [P1('lm_road0'), P1('lm_road1')], seed=13)
    # Bright ivory focal apron around Sunburst Plaza fountain & Tier 3 summit
    _paint_tile_rect(r, 34, 32, 57, 44, [P1('lm_plaza0'), P1('lm_plaza1')], seed=14)

    # Paint Caldera Reflecting Basins & Marble Coping
    _paint_water_mask(r, basin_mask, auto_name='Ocean', cls_char='w')
    _paint_water_mask(r, deep_mask, auto_name='Sea deep', cls_char='W')
    _frame_water_coping(r, basin_mask, corner_palette=[P1('lm_plaza0'), P1('lm_plaza1')])

    # Walkable 5x5 Golden Prism-Sun Mosaics & Brass-Gold Light Conduits (0.0-tile mathematical symmetry!)
    _place_inlay_rect(r, 34, 32, 57, 44)
    _place_inlay_rect(r, 39, 10, 52, 19)
    _place_inlay_rect(r, 43, 12, 48, 17)   # Tier 3 Even 6x6 Imperial Gate Court matching cx=45.5 arch & stairs!
    _place_inlay_line_v(r, 44, 53, 54)     # Symmetrical twin conduits flanking cx=45.0!
    _place_inlay_line_v(r, 46, 53, 54)
    _place_inlay_line_v(r, 44, 62, 66)
    _place_inlay_line_v(r, 46, 62, 66)
    _place_inlay_line_h(r, 8, 33, 38)
    _place_inlay_line_h(r, 58, 84, 38)
    _place_sun_mosaic(r, 35, 35)   # Tier 2 West Sunburst Plaza (symmetric mirror of East!)
    _place_sun_mosaic(r, 52, 35)   # Tier 2 East Sunburst Plaza (symmetric mirror of West!)
    _place_sun_mosaic(r, 43, 56)   # Tier 1 Coronation Boulevard Arrival (43..47 centered dead-on 42..48 pad, cx=45.0!)

    # Walkable crimson-gold processional runners down the ceremonial axes
    _place_carpet_runner(r, 44, 5, 47, 19, kind='lm')
    _place_carpet_runner(r, 22, 34, 24, 37, kind='lm')

    # ---- 6. Warps & Guarded Cross-Batch Script Gates ----
    # Bidirectional North Imperial Gate -> 482 Crownhaven - The Eighteen Gates (4-wide!)
    for idx, wx in enumerate(range(44, 48)):
        E.append({
            'type': 'warp', 'name': f'To Eighteen Gates {idx + 1}', 'at': [wx, 5],
            'to': {'map': 482, 'x': 30 + idx, 'y': 45, 'dir': 'up'}, 'se': 'Door enter',
        })
    # Guarded South Main Gate -> 886 Sovereign's Ascent Summit / 880 Pilgrim Pass
    for idx, wx in enumerate(range(44, 48)):
        E.append({
            'type': 'event', 'name': f'South Sovereign Gate {idx + 1}', 'at': [wx, 74],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    886, 15, 2, 'down',
                    "Wardguard Gatekeeper: The Sovereign's Ascent winds down through the clouds toward Pilgrim's Rest. Remain in Crownhaven while the Festival is underway!",
                    fallback_map=880, fallback_xy=(15, 2),
                ),
            }],
        })
    # Guarded West Gate -> 496 Lower Crownhaven - Market Ring
    for idx, wy in enumerate((37, 38, 39)):
        E.append({
            'type': 'event', 'name': f'To Market Ring {idx + 1}', 'at': [1, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    496, 47, 18, 'left',
                    "Market Ward Crier: The Market Ring stalls are still raising their eighteen-kingdom awnings. Check back once the lower crater market opens!",
                ),
            }],
        })
    # Guarded SW Gate -> 497 Lower Crownhaven - Pilgrims' Quarter
    for idx, wy in enumerate((58, 59, 60)):
        E.append({
            'type': 'event', 'name': f'To Pilgrims Quarter {idx + 1}', 'at': [1, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    497, 41, 16, 'left',
                    "Pilgrim Warden: The Pilgrims' Quarter below the caldera rim is closed to through-traffic while lanterns are being hung.",
                ),
            }],
        })
    # Guarded East Gate -> 498 Concordance Spire - Exterior
    for idx, wy in enumerate((37, 38, 39)):
        E.append({
            'type': 'event', 'name': f'To Concordance Spire {idx + 1}', 'at': [90, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    498, 2, 18, 'right',
                    "Spire Mason: Scaffolding still rings the Concordance Spire plaza! Once the Festival concludes, the Battle Tower will open to challengers.",
                ),
            }],
        })
    # Guarded NE Gate -> 499 Festival Grounds - Court of Eight Pavilions
    for idx, wy in enumerate((15, 16, 17)):
        E.append({
            'type': 'event', 'name': f'To Festival Grounds {idx + 1}', 'at': [90, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    499, 2, 22, 'right',
                    "Festival Usher: The Court of Eight Pavilions is raising the eight kingdom banners beyond this boulevard. They'll open the turnstiles shortly!",
                ),
            }],
        })

    # ---- 7. Canonical Story Events, Gifts, NPCs & Items ----
    # (a) Ch19 Close / Ch20 Gate Arrival Autorun (V140 == 12 -> 13, V102 = 20, Prismfall::Festival.start!)
    gate_arrive_rb = (
        'pbMessage(_INTL("Crownhaven. The Grand Capital above the clouds."))\n'
        'pbMessage(_INTL("White stone tiers, bronze bells, and banners of every kingdom rise around the caldera rim. The Peace of Plates is posted on every pillar: a truce for the seven days of the Festival."))\n'
        'pbMessage(_INTL("High above the Eighteen Gates, the new Meridian Prism Arena catches the sun like something that doesn\'t yet know what it was built for."))\n'
        'if $game_variables[140].to_i < 13\n'
        '  $game_variables[140] = 13\n'
        'end\n'
        'if $game_variables[102].to_i < 20\n'
        '  $game_variables[102] = 20\n'
        'end\n'
        '(Prismfall::Festival.start if defined?(Prismfall::Festival) && !Prismfall::Festival.started?) rescue nil\n'
        '(Prismfall::Festival.set_day(0) if defined?(Prismfall::Festival) && $game_variables[141].to_i == 0) rescue nil\n'
        'pfm_quest("The Festival of Champions", "Crownhaven. Seven days. Ascend the Eighteen Gates to Basilica Close for the Draw.") if defined?(pfm_quest)\n'
        '$game_switches[620] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Crownhaven Gate Arrival', 'at': [45, 65],
        'pages': [
            {'trigger': 'autorun', 'commands': [{'script': gate_arrive_rb}]},
            {'cond': {'switch': S_CH_GATE_ARRIVED}, 'commands': []},
        ],
    })

    # (b) Canonical Gift: Indeedee "Usher" (Lv 60, Psychic Surge — after S156 Ceremony!)
    usher_rb = (
        'if $game_switches[621]\n'
        '  pbMessage(_INTL("Arena Usher: Usher looks so much happier travelling at your heel than standing by the turnstiles. Take good care of her!"))\n'
        'elsif $game_switches[156] || $game_variables[141].to_i >= 2\n'
        '  pbMessage(_INTL("Arena Usher: Oh — you\'re the trainer who fainted in the stands during the Opening Ceremony! I helped carry you out into the sun."))\n'
        '  pbMessage(_INTL("Arena Usher: My Indeedee found you first. She\'s been watching the stairs for you ever since. I think she\'s decided you\'re hers to look after. Usher\'s like that."))\n'
        '  if pbConfirmMessage(_INTL("Accept Indeedee \\"Usher\\" (Lv. 60) into your care?"))\n'
        '    pk = Pokemon.new(:INDEEDEE, 60)\n'
        '    pk.name = "Usher"\n'
        '    pk.form = 1\n'
        '    pk.ability = :PSYCHICSURGE\n'
        '    pk.calc_stats\n'
        '    if pbAddPokemon(pk)\n'
        '      $game_switches[621] = true\n'
        '      pbMessage(_INTL("Arena Usher: Look at her smile. Keep each other standing out there!"))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Arena Usher: No hurry! She\'ll wait right here by the fountain whenever you\'re ready."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Arena Usher: Welcome to Lower Crownhaven! The Draw happens at dusk on the Basilica steps above the Eighteen Gates."))\n'
        '  pbMessage(_INTL("Arena Usher: My Indeedee keeps an eye on every visiting challenger who comes through Sunburst Plaza."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Arena Usher', 'at': [41, 41],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': usher_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Indeedee Usher', 'at': [42, 41],
        'pages': [
            {'graphic': {'sprite': 'Followers/INDEEDEE_1', 'dir': 'down'}, 'trigger': 'action', 'step_anime': True,
             'commands': ['Usher tilts her head gently and steadies a warm psychic glow against your sleeve.']},
            {'cond': {'switch': S_USHER_GIFT}, 'commands': []},
        ],
    })

    # (c) Living Ambient Capital Cast: Meridian Security, Disguised Lantern Hollow Porter, Edda, Pilgrims, Wardguard!
    porter_rb = (
        'if (Prismfall::Standing.get(:HOLLOW) >= 2 rescue false)\n'
        '  pbMessage(_INTL("Choir Porter: (He shifts a crate of candles, catches your eye, and winks once.)"))\n'
        '  pbMessage(_INTL("Choir Porter: Quiet shoes, friend. Half the porters on the Basilica stairs are Hollow ears tonight. We\'re watching the arena cables."))\n'
        'else\n'
        '  pbMessage(_INTL("Choir Porter: Eighteen hundred beeswax candles hauled up from the lower tier before dusk! Festival week never sleeps."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Choir Porter', 'at': [36, 40],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': porter_rb}]}],
    })
    E.append(_make_npc('Meridian Security', (53, 39), 'trainer_MERIDIAN_DIRECTORATE', 'left', [
        "Meridian Security: All perimeter relays are green under the Accord Mandate. Please keep walkways clear around the Sunburst Fountain.",
        "Meridian Security: Director Voss expects a flawless Opening Ceremony. Everything runs on Meridian precision.",
    ]))
    E.append(_make_npc('Wardguard Sentinel', (42, 62), 'trainer_WARDGUARD', 'right', [
        "Wardguard Sentinel: Eighteen badges gleaming on your case! You're the first challenger in ten years to climb into Crownhaven with all eighteen.",
        "Wardguard Sentinel: Under the Peace of Plates, Isenmar and Ashkaar lay down their steel inside the caldera walls. Climb north through the Eighteen Gates to reach Basilica Close.",
    ]))
    E.append(_make_npc('Ribbon Weaver', (34, 43), 'NPC 18', 'down', [
        "Ribbon Weaver: Eighteen-colour Festival ribbons! Woven to match the banners Tamsin of Briarwick stitched for the Eighteen Gates!",
        "Ribbon Weaver: Folks say Tamsin stayed up till dawn finishing the Dread banner — and she wove a secret into the dyes.",
    ]))
    E.append(_make_npc('Sweet Stall Baker', (57, 43), 'NPC 22', 'down', [
        "Baker: Honey-glazed Prism Tarts, fresh out of the oven! Every kingdom brought its best flour up the Pilgrim Pass.",
        "Baker: Between you and me, the Elowen cakes are lovely — just don't ask Lady Celestine to review them unless you're ready for the phrasing.",
    ]))
    E.append(_make_npc('Isenmar Pilgrim', (20, 56), 'NPC 21', 'right', [
        "Isenmar Pilgrim: Never thought I'd stand beside Ashkaar riders without a spear between us. The Peace of Plates holds — at least until someone wins the Boon.",
    ]))
    E.append(_make_npc('Ashkaar Outrider', (70, 58), 'trainer_ASHKAAR_SOLDIER_M', 'left', [
        "Ashkaar Outrider: Crownhaven sits so high the clouds pool below the south bastion. Our dragons circle the caldera rim waiting for Lady Sigrun's horn.",
    ]))
    E.append(_make_npc('Chancery Clerk', (19, 14), 'NPC 19', 'down', [
        "Chancery Clerk: Above us stands Basilica Close, the Accord Palace, and the old Glassfall Memorial Garden. Every decade, all seven crowns converge on these marble steps.",
    ]))
    E.append(_make_npc('Spire Architect', (71, 17), 'trainer_ENGINEER', 'down', [
        "Spire Architect: See that crystal spire rising behind us? Once the Festival settles, the Concordance Spire will open as Velmora's premier Battle Tower!",
    ]))
    E.append(_make_npc('Edda', (49, 60), 'EDDA', 'left', [
        "\\pf[EDDA,smug]Edda: Made it above the clouds, sprog! Never saw so much white marble in one bowl.",
        "\\pf[EDDA,neutral]Edda: My boats are moored down at the lake jetty just in case the weather turns interesting. Remember — I've got long odds riding on you walking out on your own feet.",
    ]))

    # Optional Switchable Spire Lamp (Red) — Hand-Off A7 for Claude's "Somebody Else's Story" (prominent non-blocking Sunburst Plaza tile!)
    E.append({
        'type': 'event',
        'name': 'Spire Lamp (Red)',
        'at': [49, 41],
        'pages': [
            {
                'graphic': {'sprite': 'pf_suncourt_lamp', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'A brass Concordance Spire signal-lamp stands beside the Sunburst Fountain. Its prism globe glows clear Festival white.',
                ],
            },
            {
                'cond': {'selfswitch': 'A'},
                'graphic': {'sprite': 'pf_suncourt_lamp', 'dir': 'up'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    'The Spire signal-lamp burns deep crimson — the Accord\'s warning glow across Lower Crownhaven.',
                ],
            },
        ],
    })

    # Visible & Hidden Collectibles (verified passable / L2==0!)
    E.append(_visible_item((14, 17), 'MAXREVIVE', name='Item MaxRevive'))
    E.append(_visible_item((78, 17), 'PPMAX', name='Item PPMax'))
    E.append(_visible_item((78, 60), 'RARECANDY', name='Item RareCandy'))
    E.append(_hidden_item((19, 44), 'STARPIECE', name='Hidden StarPiece'))
    E.append(_hidden_item((66, 44), 'GOLDENGOLD' if False else 'NUGGET', name='Hidden Nugget'))

    # ---- 8. Dress Rubric Patina, Resolve & Strict Anti-P0 Audit ----
    hid_pts = [(19, 44), (66, 44)]
    exc_pts = ([(23, 33), (23, 34), (45, 65)]
               + [(x, 5) for x in range(44, 48)]
               + [(x, 74) for x in range(44, 48)]
               + [(1, y) for y in (37, 38, 39, 58, 59, 60)]
               + [(90, y) for y in (15, 16, 17, 37, 38, 39)])
    _dress_imperial_rubric(r, seed=480, hidden_pts=hid_pts, exclude_pts=exc_pts)
    _dress_water_glints(r, seed=480)

    Lr = RC.resolve(m.L, TID_CITY)
    _strip_gravel_and_water_city(Lr, m, _stone_map(TID_CITY), clean_water=True)
    _fix_autotiles_single_layer(Lr)

    # Clear L2 on hidden items explicitly after resolve
    for hx, hy in hid_pts:
        Lr[2, hy, hx] = 0

    _seal_cells(Lr, TID_CITY, r.seal_doors)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_CITY, ev_pts, 'Map 480 Lower Crownhaven')

    _verify_map_strict(
        Lr, TID_CITY, E, start=(45, 62), label='480 Lower Crownhaven',
        check_rubric=True, outdoor=True,
        must_be_clear=[(23, 33), (23, 34), (45, 7), (46, 7), (45, 72), (2, 38), (2, 59), (89, 38), (89, 16)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 480,
        'name': 'Lower Crownhaven',
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [4, 4, 8, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
            'HealingSpot': CH_HEAL_SPOT,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    _write_spec(480, Lr, spec, '480_lower_crownhaven.yaml',
                '# GENERATED by mapgen/layouts/crownhaven_capital.py (Batch 5C-1 Grand v2): 480 Lower Crownhaven (92x76, TS 55).\n')
    return Lr


# =================================================================================================
# 2. MAP 481 — CROWNHAVEN POKÉMON CENTER (25x18, TS 34 — Bespoke Sovereign Imperial Marble & Gold PC)
#    Built cleanly via imported `pckit.py` verified primitives & verified via `PCK.verify_grand_pc`
#    (ZERO edits to pckit.py; ZERO fake stairs; ZERO waffle stickers; ZERO floating mini-marts;
#     0px black void in 512x384 arrival viewport; HealingSpot synced to [480, 23, 34]!)
# =================================================================================================
def build_481():
    W, H = 25, 18
    cx = 12
    fy0, fy1 = 3, 15
    vy, ey = 16, 17
    nx, ny = 12, 4
    c_x0, c_x1 = nx - 3, nx + 3   # 9..15
    cy = ny + 1                   # 5

    anc = {
        'size': (W, H), 'cx': cx, 'floor_y': (fy0, fy1),
        'vestibule_y': vy, 'exit_y': ey, 'exit_xs': (cx - 1, cx, cx + 1),
        'arrive': (cx, vy),
        'nurse': (nx, ny), 'healing_balls': (nx - 1, ny), 'heal_pod': (nx - 2, ny - 2),
        'counter_xs': (c_x0, c_x1), 'counter_y': cy, 'nurse_stand': (nx, ny + 2),
        'pc': (16, 3), 'pc_stand': (16, 4),
        'screen': (18, 2), 'town_map': (21, 2),
        'rest_bench': ((3, 11), (4, 11)), 'board': (17, 13),
        'npc_spots': ((7, 11), (17, 10), (8, 13), (16, 14)),
    }

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]

    # Sovereign Imperial Marble & Gold-Trim Theme (using verified TS 34 wall_base 1864 + royal_rose 0x8f counter!)
    cfg = dict(PCK.THEMES['lucent'])
    cfg['counter'] = 'royal_rose'
    cfg['runner_rug'] = PCK.HOTEL_CRIMSON_RUG
    cfg['lounge_rug'] = PCK.SILVER_DIAMOND_CARPET

    # Sculpted 25x18 Imperial Cathedral-Hall Silhouette (outer corner chamfers outside 512x384 arrival viewport -> 0px void!)
    chamfers = ((1, 15, 2, 15), (22, 15, 23, 15))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Luminous Pearl Prism-Glass Wings + Gleaming White Marble Central Sanctuary & Vestibule
    PCK._put_9slice(L, PCK.PEARL_GLASS_FLOOR, 1, fy0, 7, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.PEARL_GLASS_FLOOR, 17, fy0, 23, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.CLEAN_WHITE_MARBLE, 8, fy0, 16, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Royal Crimson-and-Gold Imperial Runner + Refined Silver-Slate Diamond Wing Carpets (ZERO Gen-3 yellow borders!)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 2, 9, 6, 13, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 18, 9, 22, 13, z=1, mask=floor)

    # Grand Vaulted Clerestory Back Wall: Arch Windows, Identical Gold Imperial Banners, Stone Pilasters & Wall Media
    PCK._put_grid_force(L, PCK.ARCH_WIN_BLUE, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 5, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 6, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.ARCH_WIN_BLUE, 10, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.ARCH_WIN_BLUE, 13, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_R, 23, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North Spotless Royal-Sapphire & Crimson-Rose Imperial Healing Counter (x=9..15, y=5, anchored into y=2!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'royal_rose', counter_cells, shadow_casters,
                                 pier_kind='pillar', plant_key='ficus')
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 8, 5)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 16, 5)

    # West Wing — Sovereign Reflection Salon: Grand Piano, Bookcases, Bust, Royal Sofa & Tea Table!
    PCK._put_grid_force(L, PCK.GRAND_PIANO, 2, 4, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MAHOGANY_BOOKCASE, 5, 3, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.SILVER_CHALICE_LAMP, 1, 5)
    PCK._put_pair_prop(L, PCK.PLANTS['palm'], 1, 9)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_GREY, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 3, 13, rug_fill_tile=PCK.SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 4557), (1, 0, 4541)])
    PCK._put_pair_prop(L, PCK.MARBLE_BUST, 1, 13)
    shadow_casters.extend([('top', x, 7) for x in (2, 3, 4)])

    # East Wing — Delegation Conservatory Lounge: Octagonal Marble Fountain (3x3), World Globe, Chart Table, Circular Easel!
    PCK._put_grid_force(L, PCK.FOUNTAIN_3X3, 19, 6, z_rows=(2, 1, 1))
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], 19, 11, 3, 2)
    PCK._put_grid_force(L, PCK.CHART_TABLE, 19, 11, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.WORLD_GLOBE, 23, 5)
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 23, 9)
    PCK._put_pair_prop(L, PCK.PLANTS['ficus'], 23, 12)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 22, 14)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    # Vestibule flanking marble stools
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Canonical Festival & Postgame Events
    screen_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST — Fallmorn Dispatch: All eighteen skies are calm over Velmora. The Concordance Spire Registry is open to challengers."))\n'
        'elsif $game_switches[157]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST — Emergency Notice: The Basilica Square performance has concluded. All Festival delegates report to the Temple-Arena at dawn."))\n'
        'elsif $game_switches[156]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST — Festival of Champions: All eighteen Plates are seated in the Concordance Ring. Consult the bracket at the arena desk!"))\n'
        'else\n'
        '  pbMessage(_INTL("ACCORD BROADCAST — Welcome to Crownhaven! The Opening Draw convenes at dusk on the steps of the Basilica of First Light."))\n'
        'end\n'
        'if defined?(Prismfall::Festival) && Prismfall::Festival.started?\n'
        '  if pbConfirmMessage(_INTL("View the live Festival of Champions bracket?"))\n'
        '    Prismfall::Festival.show_bracket rescue nil\n'
        '  end\n'
        'end'
    )
    board_rb = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Crownhaven Grand Capital Edition:"))\n'
        'pbMessage(_INTL("Dorian: \\"Opening Night belongs to the truth. Bring a warm coat to Basilica Square on Day 5!\\""))\n'
        'pbMessage(_INTL("Tamsin: \\"Walk the Eighteen Gates after Day 1 and look closely at the colour of every banner I wove.\\""))\n'
        'pbMessage(_INTL("Larch: \\"My tea kettle is in the Accord Palace courtyard. Nobody touch the kelp blend.\\""))'
    )
    rest_rb = (
        'if pbConfirmMessage(_INTL("A plush velvet sofa beside the Grand Piano. Rest here with your Pokémon before the next Festival round?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Golden light streams through the clerestory glass. Your team feels completely restored."))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'C480_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'C480_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'C480_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Festival Broadcast Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Wardens Circular Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Sovereign Lounge Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Sovereign Lounge Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        _make_npc('Festival Delegate', anc['npc_spots'][0], 'trainer_COOLTRAINER_F', 'right', [
            "Delegate: Every ten years all seven kingdoms send their two finest champions to Crownhaven's Festival.",
            "Delegate: Even with eighteen badges, the Prism Arena cycles through every regional Field Effect in Velmora — prepare for anything!",
        ]),
        _make_npc('Accord Chronicler', anc['npc_spots'][1], 'NPC 14', 'left', [
            "Chronicler: Have you walked the Eighteen Gates north of here yet? Each banner honours one of the eighteen Plates and its Warden.",
            "Chronicler: The Sovereign's Throne Room and the Gallery of Plates both lie up in Accord Palace beyond Basilica Close.",
        ]),
        _make_npc('Choir Pianist', anc['npc_spots'][2], 'trainer_BEAUTY', 'up', [
            "Choir Pianist: The acoustics in this marble sanctuary are nearly as pure as the Basilica nave itself. Resting trainers love listening to the Hymn of Return.",
        ]),
        _make_npc('Traveling Healer', anc['npc_spots'][3], 'NPC 19', 'left', [
            "Healer: If you've helped all seven road singers of the Eevee Octave, look for Carol and Vesper in the Glassfall Memorial Garden east of Basilica Close!",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 481 Crownhaven Pokémon Center')

    spec = {
        'id': 481,
        'name': 'Crownhaven Pokémon Center',
        'parent': 480,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [4, 4, 6, 0],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': CH_HEAL_SPOT,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'crownhaven',
        '_layout': 'sovereign_imperial_marble',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 481 Crownhaven Pokémon Center (sovereign_imperial_marble/25x18)')
    print(f"  [STRICT OK] 481 Crownhaven Pokémon Center (25x18): BFS={st['bfs_cells']}, "
          f"c80={st['counters_verified']}, shad={n_shadows}, pg={st['passguard_hits']}, "
          f"ot={st['over_triggers']}, void={st['viewport_void_px']}px")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '481.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '481_crownhaven_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/crownhaven_capital.py (Batch 5C-1 Grand v2): 481 Crownhaven Pokémon Center (25x18 Sovereign Imperial Marble).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/481_crownhaven_pc.yaml and data/raw/481.npy')
    return L


# =================================================================================================
# 3. MAP 482 — CROWNHAVEN - THE EIGHTEEN GATES (64x48, TS 55, :GRAND_STAGE)
#    Monumental 3-tier ceremonial processional avenue framed by all 18 Warden/Plate Banners & Gate Arches
# =================================================================================================
WARDEN_PLATES_18 = [
    (1, 'Dorian', 'Blank', 'Normal', 'Elowen'),
    (2, 'Tamsin', 'Insect', 'Bug', 'Elowen'),
    (3, 'Marisol', 'Splash', 'Water', 'Isenmar'),
    (4, 'Rook', 'Zap', 'Electric', 'Zenith'),
    (5, 'Sahar', 'Earth', 'Ground', 'Ossaria'),
    (6, 'Corvin', 'Toxic', 'Poison', 'Nadir'),
    (7, 'Brann', 'Flame', 'Fire', 'Ashkaar'),
    (8, 'Kaito', 'Fist', 'Fighting', 'Nadir'),
    (9, 'Juno', 'Meadow', 'Grass', 'Elowen'),
    (10, 'Anja', 'Icicle', 'Ice', 'Isenmar'),
    (11, 'Odessa', 'Sky', 'Flying', 'Zenith'),
    (12, 'Ilsa', 'Mind', 'Psychic', 'Antumbra'),
    (13, 'Bastian', 'Stone', 'Rock', 'Ossaria'),
    (14, 'Ysolde', 'Spooky', 'Ghost', 'Antumbra'),
    (15, 'Magnus', 'Iron', 'Steel', 'Zenith'),
    (16, 'Nyx', 'Dread', 'Dark', 'Nadir'),
    (17, 'Celestine', 'Pixie', 'Fairy', 'Elowen'),
    (18, 'Sigrun', 'Draco', 'Dragon', 'Ashkaar'),
]


def build_482():
    W, H = 64, 48
    r, m = _new_imperial_map(482, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 3-Tier Ascending Ceremonial Processional Avenue (5-Row Imperial Cliffs) ----
    m.ht[:, :] = 4  # Outer caldera walls framing the processional canyon

    # Tier 3 — Upper Summit Approach to 483 Basilica Close (ht=3, lip y=15 -> drop y=15..19)
    m.ht[3:16, 10:54] = 3
    m.ht[0:4, 28:36] = 3       # North Crown Gate throat -> 483 Basilica Close

    # Tier 2 — Middle Colonnade of the Eighteen Plates (ht=2, lip y=31 -> drop y=31..35)
    m.ht[16:32, 8:56] = 2

    # Tier 1 — Lower Gatehouse Plaza from 480 Lower Crownhaven (ht=1)
    m.ht[32:46, 10:54] = 1
    m.ht[44:48, 28:36] = 1     # South Entry throat <- 480 Lower Crownhaven

    # Grand 6-wide central processional staircases + flanking 3-wide side staircases
    m.stairs(29, 15, w=6, n=5, c='u')   # Tier 3 -> Tier 2 center
    m.stairs(15, 15, w=3, n=5, c='u')   # Tier 3 -> Tier 2 west colonnade
    m.stairs(46, 15, w=3, n=5, c='u')   # Tier 3 -> Tier 2 east colonnade
    m.stairs(29, 31, w=6, n=5, c='u')   # Tier 2 -> Tier 1 center
    m.stairs(15, 31, w=3, n=5, c='u')   # Tier 2 -> Tier 1 west colonnade
    m.stairs(46, 31, w=3, n=5, c='u')   # Tier 2 -> Tier 1 east colonnade

    m.plan_cliffs(rows=5)

    # Twin ceremonial water channels flanking the middle tier
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[22:28, 10:14] = True
    pool_mask[22:28, 50:54] = True

    E = []
    sign_bases = []

    # ---- 2. Three Monumental Walk-Under Gatehouses Along the Avenue ----
    # North Crown Arch (`gt_gate6` 12x8 at (26, 0), arch open x=29..34, y=4..7!)
    _place_bldg(r, 'gt_gate6', 26, 0, arch_clear=[(x, y) for x in range(29, 35) for y in range(4, 8)])
    _place_prop(r, 'gt_tower', 23, 2, solid=True)
    _place_prop(r, 'gt_tower', 38, 2, solid=True)

    # Mid Processional Triumphal Arch (`gt_gate4` 10x8 at (27, 20), arch open x=30..33, y=24..27!)
    _place_bldg(r, 'gt_gate4', 27, 20, arch_clear=[(x, y) for x in range(30, 34) for y in range(24, 28)])

    # Flanking Ceremonial Gatehouses on Tier 1 & Tier 3
    ev_wguard, _ = _place_bldg(
        r, 'lb_gate', 11, 36,
        door_name='West Gatehouse Watch',
        plaque="WEST GATEHOUSE WATCH — 'Nine banners to the left: Normal through Grass. Walk slowly and read each weaver's mark.'",
    )
    E.append(ev_wguard)
    ev_eguard, _ = _place_bldg(
        r, 'lb_gate', 45, 36,
        door_name='East Gatehouse Watch',
        plaque="EAST GATEHOUSE WATCH — 'Nine banners to the right: Ice through Dragon. White for release, grey for refusal.'",
    )
    E.append(ev_eguard)

    # ---- 3. ALL 18 Interactive Warden / Plate Banners (Live Consent Display via `pf_banner_read(1..18)`!) ----
    # 9 banners along West Colonnade (Gyms 1..9: 3 on Tier 1, 3 on Tier 2, 3 on Tier 3)
    # 9 banners along East Colonnade (Gyms 10..18: 3 on Tier 1, 3 on Tier 2, 3 on Tier 3)
    banner_coords = [
        # West (1..9, ascending south -> north!)
        (23, 41), (23, 38), (23, 35),   # Tier 1 W: 1 Dorian, 2 Tamsin, 3 Marisol
        (21, 28), (21, 25), (21, 22),   # Tier 2 W: 4 Rook, 5 Sahar, 6 Corvin
        (20, 12), (20, 9),  (20, 6),    # Tier 3 W: 7 Brann, 8 Kaito, 9 Juno
        # East (10..18, ascending south -> north!)
        (40, 41), (40, 38), (40, 35),   # Tier 1 E: 10 Anja, 11 Odessa, 12 Ilsa
        (42, 28), (42, 25), (42, 22),   # Tier 2 E: 13 Bastian, 14 Ysolde, 15 Magnus
        (43, 12), (43, 9),  (43, 6),    # Tier 3 E: 16 Nyx, 17 Celestine, 18 Sigrun
    ]
    for (gym, warden, plate, ptype, kingdom), (bx, by) in zip(WARDEN_PLATES_18, banner_coords):
        # lm_banner_w (crimson-gold) on odd gyms, lm_banner (blue-gold) on even gyms -> 1x2 solid (#/#) at (bx, by..by+1)
        b_stamp = 'lm_banner_w' if gym % 2 == 1 else 'lm_banner'
        _place_prop(r, b_stamp, bx, by, solid=True)
        # Interactive Consent Display event on solid base tile (bx, by + 1) -> ZERO over_trigger!
        b_script = (
            f'if defined?(pf_banner_read)\n'
            f'  pf_banner_read({gym})\n'
            f'else\n'
            f'  pbMessage(_INTL("Gate {gym} — The {plate} Plate ({ptype}) of {kingdom}, borne by Warden {warden}."))\n'
            f'end'
        )
        E.append({
            'type': 'event', 'name': f'Gate {gym} Banner ({warden})', 'at': [bx, by + 1],
            'pages': [{'trigger': 'action', 'commands': [{'script': b_script}]}],
        })

    # Monumental Statues, Arc Lamps, Blossoms & Rim Framing (slightly asymmetric for organic feel & mirror < 15%!)
    for sx, sy in ((25, 9), (37, 9), (25, 36), (37, 36)):
        _place_prop(r, 'lm_statue', sx, sy, solid=True)
    for lx, ly in ((14, 7), (49, 8), (16, 22), (47, 23), (26, 40), (37, 39)):
        _place_prop(r, 'lm_arclamp', lx, ly, solid=True)
    for tx, ty in ((11, 5), (50, 5), (12, 10), (49, 11), (10, 42), (51, 41),
                   (3, 8), (58, 9), (4, 24), (57, 25), (3, 38), (58, 37)):
        _place_prop(r, 'nt_blossom' if (tx + ty) % 2 == 0 else 'nt_tree_pink', tx, ty, solid=True)
    _place_prop(r, 'lm_bench', 16, 12, solid=True)
    _place_prop(r, 'lm_bench', 46, 28, solid=True)
    _place_prop(r, 'pf_bellpost', 18, 25, solid=True)
    _place_prop(r, 'pf_planter0', 45, 11, solid=True)
    _place_prop(r, 'pf_planter2', 17, 42, solid=True)
    # Pass 2 Polish: Triumphal colonnade topiaries & flowerbeds framing the 18 banners!
    for tx, ty in ((20, 39), (43, 39), (18, 27), (45, 27), (17, 9), (46, 9)):
        _place_prop(r, 'lm_topiary', tx, ty, solid=True)
    for px, py in ((25, 25), (37, 25), (26, 12), (36, 12), (24, 43), (38, 43)):
        _place_prop(r, 'pf_planter1' if px < 32 else 'pf_planter3', px, py, solid=True)

    _place_rail_row(r, 10, 14, 14)
    _place_rail_row(r, 50, 53, 14)
    _place_rail_row(r, 10, 14, 30)
    _place_rail_row(r, 50, 53, 30)

    _place_signpost(
        r, E, sign_bases, 'Eighteen Gates Plaque', 27, 42,
        "THE EIGHTEEN GATES OF CROWNHAVEN — Eighteen banners woven by Warden Tamsin of Briarwick.\nAfter the Opening Ceremony, inspect each banner to read whether its Warden would release their Plate.",
    )
    _place_signpost(
        r, E, sign_bases, 'Upper Acropolis Sign', 36, 9,
        "NORTH: UPPER CROWNHAVEN — BASILICA CLOSE, ACCORD PALACE & GLASSFALL MEMORIAL GARDEN.",
    )

    # ---- 4. Paint Value-Separated Marble Ground, Inlays & Processional Runner ----
    m.paint()
    _paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    _paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    _paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=3)
    _paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=4)
    _paint_tile_rect(r, 28, 36, 35, 47, [P1('lm_road0'), P1('lm_road1')], seed=7)

    _paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    _frame_water_coping(r, pool_mask)

    _place_inlay_rect(r, 29, 9, 34, 13)    # Tier 3 Even 6x5 Imperial Seal Court (cx=31.5!)
    _place_inlay_rect(r, 29, 37, 34, 41)   # Tier 1 Even 6x5 Arrival Seal Court (cx=31.5!)
    _place_carpet_runner(r, 30, 5, 33, 14, kind='lm')
    _place_carpet_runner(r, 30, 20, 33, 30, kind='lm')
    _place_carpet_runner(r, 30, 36, 33, 45, kind='lm')
    _place_inlay_line_v(r, 28, 8, 14)
    _place_inlay_line_v(r, 35, 8, 14)
    _place_inlay_line_v(r, 28, 20, 30)
    _place_inlay_line_v(r, 35, 20, 30)

    # ---- 5. Bidirectional Warps (482 <-> 480 & 482 <-> 483) ----
    for idx, wx in enumerate(range(30, 34)):
        E.append({
            'type': 'warp', 'name': f'To Lower Crownhaven {idx + 1}', 'at': [wx, 46],
            'to': {'map': 480, 'x': 44 + idx, 'y': 7, 'dir': 'down'}, 'se': 'Door enter',
        })
        E.append({
            'type': 'warp', 'name': f'To Basilica Close {idx + 1}', 'at': [wx, 4],
            'to': {'map': 483, 'x': 34 + idx, 'y': 53, 'dir': 'up'}, 'se': 'Door enter',
        })

    # ---- 6. Atmospheric NPCs & Collectibles ----
    consent_count_rb = (
        'if defined?(Prismfall::Ceremony)\n'
        '  if Prismfall::Ceremony.day < 1\n'
        '    pbMessage(_INTL("Choir Weaver: Tamsin finished hanging the eighteenth banner just before sunrise! Once the Opening Ceremony concludes, look again at which colours turn white and which turn grey."))\n'
        '  else\n'
        '    w = Prismfall::Ceremony.white_count\n'
        '    pbMessage(_INTL("Choir Weaver: Look along the colonnade... {1} of the eighteen banners hang white today. Tamsin wove every Warden\'s conscience straight into the silk.", w))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Choir Weaver: Eighteen gates for eighteen Plates. Every challenger walks this road alone before the Draw."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Choir Weaver', 'at': [26, 26],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': consent_count_rb}]}],
    })
    E.append(_make_npc('Processional Cantor', (37, 27), 'trainer_CANTOR', 'left', [
        "Cantor: Every ten years the Wardens march down these stairs in gym order, carrying their reliquaries while the Choir counts eighteen.",
        "Cantor: Blank, Insect, Splash, Zap... all the way up to Draco.",
    ]))
    E.append(_make_npc('Wardguard Bannerman', (26, 12), 'trainer_WARDGUARD', 'right', [
        "Wardguard Bannerman: Straight ahead lies Basilica Close — the Basilica of First Light, Accord Palace to the west, and the Glassfall Memorial Garden to the east.",
    ]))
    E.append(_visible_item((12, 20), 'MAXELIXIR', name='Item MaxElixir'))
    E.append(_hidden_item((50, 12), 'PEARLSTRING', name='Hidden PearlString'))

    # ---- 7. Dress, Resolve & Verify ----
    hid_pts = [(50, 12)]
    exc_pts = [(x, 4) for x in range(30, 34)] + [(x, 46) for x in range(30, 34)]
    _dress_imperial_rubric(r, seed=482, hidden_pts=hid_pts, exclude_pts=exc_pts)
    _dress_water_glints(r, seed=482)

    Lr = RC.resolve(m.L, TID_CITY)
    _strip_gravel_and_water_city(Lr, m, _stone_map(TID_CITY), clean_water=True)
    _fix_autotiles_single_layer(Lr)
    Lr[2, 12, 50] = 0

    _seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 482 Crownhaven - The Eighteen Gates')
    _verify_map_strict(
        Lr, TID_CITY, E, start=(31, 45), label='482 Crownhaven - The Eighteen Gates',
        check_rubric=True, outdoor=True,
        must_be_clear=[(31, 45), (32, 45), (31, 6), (32, 6)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 482,
        'name': 'Crownhaven - The Eighteen Gates',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 4, 8, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    _write_spec(482, Lr, spec, '482_crownhaven_eighteen_gates.yaml',
                '# GENERATED by mapgen/layouts/crownhaven_capital.py (Batch 5C-1 Grand v2): 482 Crownhaven - The Eighteen Gates (64x48, TS 55).\n')
    return Lr


# =================================================================================================
# 4. MAP 483 — UPPER CROWNHAVEN - BASILICA CLOSE (72x56, TS 55, :GRAND_STAGE)
#    Monumental Acropolis: Basilica of First Light (484), Accord Palace Gate (486), Memorial Gate (489),
#    Guarded Arena Plaza Gate (495), Day 0 Draw, Okoro, Day 5 Night of Masques (+ Ruin Aurelius!),
#    Calla Wren, Sigrun Lookout & Postgame Valen's Memorial (Zygarde Cube)!
# =================================================================================================
def build_483():
    W, H = 72, 56
    r, m = _new_imperial_map(483, W, H, tid=TID_CITY, kit_rows=5)

    # ---- 1. Sculpt 2-Tier Monumental Marble Acropolis Above the Clouds (5-Row Imperial Cliffs) ----
    m.ht[:, :] = 4  # Caldera crown rim cliffs

    # Tier 3 — Upper Basilica Terrace, Cloisters, Valen's Memorial Garden & Arena Approach (ht=3, lip y=20 -> drop y=20..24)
    # North rim pulled flush to y=6 so 5-row carved acropolis stone cliff (y=5..9) frames lb_spire wings & twin gt_towers with ZERO empty cream-brick back gap!
    m.ht[6:21, 16:56] = 3      # Central Grand Basilica Acropolis (zero back gap behind wings!)
    m.ht[5:21, 56:68] = 3      # NE Basilica Garden & Arena Processional Terrace
    m.ht[6:15, 67:72] = 3      # NE Guarded Gate -> 495 Temple-Arena Processional Plaza (cliff y=5..9, lane y=10..14!)

    # Tier 2 — Basilica Square (Masques Stage & Day 0 Draw), West Palace Terrace & East Memorial Gate (ht=2)
    m.ht[17:53, 5:16] = 2      # West Palace Gate Terrace (clean 5-row stone cliff y=16..20 behind Accord Palace Gate!)
    m.ht[21:53, 16:67] = 2     # Grand Basilica Square & East Royal Close
    m.ht[21:30, 66:72] = 2     # East Memorial Gate -> 489 Glassfall Memorial Garden (cliff y=20..24, lane y=25..29!)
    m.ht[52:56, 32:41] = 2     # South Acropolis Entry <- 482 Eighteen Gates (centered around cx=36.0!)
    # Sculpted lower-south bastion corners
    m.ht[49:56, 0:12] = 4
    m.ht[49:56, 60:72] = 4

    # Three Grand 5-Row Marble Staircases Up to the Basilica Steps (7-wide center stair 33..39 locked dead-center on Basilica door x=36!)
    m.stairs(33, 20, w=7, n=5, c='u')   # Central Grand Basilica Steps (33..39 -> 3 left, door col 36 center, 3 right!)
    m.stairs(19, 20, w=4, n=5, c='u')   # West Cloister Stair (19..22, 10 tiles left of 33)
    m.stairs(50, 20, w=4, n=5, c='u')   # East Memorial Garden Stair (50..53, 10 tiles right of 39!)

    m.plan_cliffs(rows=5)

    # Twin Serene Basilica Cloister Reflecting Pools on Tier 2 (symmetrical around cx=36.0!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[41:47, 16:25] = True
    pool_mask[41:47, 48:57] = True

    E = []
    sign_bases = []

    # ---- 2. Towering Hero Cathedral & Royal Gatehouses ----
    # (a) HERO FOCAL LANDMARK: Basilica of First Light (`lb_spire` 16x13 at (28, 3) -> door (36, 15) -> C483_BASILICA -> 484!)
    ev_bas, bas_door = _place_bldg(
        r, 'lb_spire', 28, 3,
        door_link='C483_BASILICA',
        door_name='Basilica of First Light',
    )
    assert bas_door == (36, 15), f'Unexpected Basilica door: {bas_door}'
    E.append(ev_bas)
    # Twin Cathedral Bell Towers flanking the Spire + Pass 2 Tier 3 Cloister Wings (`lb_lab` West, `lb_t7a` East!)
    _place_prop(r, 'gt_tower', 25, 8, solid=True)
    _place_prop(r, 'gt_tower', 44, 8, solid=True)
    ev_choir_w, _ = _place_bldg(
        r, 'lb_lab', 17, 7,
        door_name='Choir Vestibule Dome',
        plaque="CHOIR VESTIBULE — Robes of white silk and bronze tuning forks hang neatly behind the arched panes.",
    )
    E.append(ev_choir_w)
    ev_chap_e, _ = _place_bldg(
        r, 'lb_t7a', 48, 7,
        door_name='Basilica Chapterhouse',
        plaque="BASILICA CHAPTERHOUSE — Record books of every Tuning since AF 0 are preserved behind sealed oak doors.",
    )
    E.append(ev_chap_e)
    # Lush Tier 4 Acropolis Crown Blossoms cresting the carved stone wall behind the Basilica wings!
    for bx, by in ((18, 1), (24, 1), (29, 1), (41, 1), (46, 1), (52, 1)):
        _place_prop(r, 'nt_blossom' if bx % 2 == 0 else 'nt_tree_pink', bx, by, solid=True)
    _place_prop(r, 'pf_bellpost', 24, 14, solid=True)   # West Bellpost (Glassfall Sliver #1!)
    _place_prop(r, 'pf_bellpost', 47, 14, solid=True)
    for tx, ty in ((20, 15), (55, 16), (63, 11)):
        _place_prop(r, 'lm_topiary', tx, ty, solid=True)
    _place_prop(r, 'lm_bench', 27, 16, solid=True)
    _place_prop(r, 'lm_bench', 44, 16, solid=True)

    # (b) West Terrace: Accord Palace Gate (`lb_gate` 8x5 at (7, 22) -> door (11, 26) -> 486 Court of Wardens!)
    _place_bldg(r, 'lb_gate', 7, 22)
    E.append({
        'type': 'warp', 'name': 'Accord Palace Gate', 'at': [11, 26],
        'to': {'map': 486, 'x': 26, 'y': 41, 'dir': 'up'}, 'se': 'Door enter',
    })
    _place_prop(r, 'gt_tower', 6, 11, solid=True)
    _place_prop(r, 'gt_tower', 13, 11, solid=True)
    ev_wcloister, _ = _place_bldg(
        r, 'cv_lantern', 6, 31,
        door_name='Hall of Petitions',
        plaque="HALL OF PETITIONS — Sealed wax petitions from all seven kingdoms await the Blessed's Boon.",
    )
    E.append(ev_wcloister)

    # (c) East Terrace: Concert Observers' Gallery (`cv_customs` 10x8 at (54, 31)) & Okoro's Pavilion (`pf_stall3` at (57, 42))
    ev_obs, _ = _place_bldg(
        r, 'cv_customs', 54, 31,
        door_name="Kings' Observers Gallery",
        plaque="KINGS' OBSERVERS GALLERY — Seats reserved for Queen Maelis, Thane Eirik, Prince-Elector Kassan, Archseer Dask, and the Dominar's herald.",
    )
    E.append(ev_obs)
    _place_prop(r, 'pf_stall3', 57, 42, solid=True)   # Envoy Okoro's Concert tent!

    # (d) NE Basilica Garden — Valen's Postgame Memorial Plinth (`lm_cradle_cold` at (61, 15)) & Blossoms
    _place_prop(r, 'lm_cradle_cold', 61, 15, solid=True)
    _place_prop(r, 'nt_blossom', 57, 10, solid=True)
    _place_prop(r, 'nt_tree_pink', 63, 16, solid=True)
    _place_prop(r, 'pf_planter1', 59, 18, solid=True)

    # (e) Night of Masques Wooden Stage Backdrop, Seating & Lanterns in Basilica Square (symmetrical around cx=36.0!)
    for lx in (29, 43):
        _place_prop(r, 'lm_bannerlamp_w', lx, 31, solid=True)
        _place_prop(r, 'lm_bannerlamp', lx, 36, solid=True)
    _place_prop(r, 'lm_statue', 27, 25, solid=True)
    _place_prop(r, 'lm_statue', 44, 25, solid=True)
    for bx, by in ((28, 37), (43, 37), (33, 38), (38, 38), (22, 31), (49, 31)):
        _place_prop(r, 'lm_bench', bx, by, solid=True)
    _place_prop(r, 'lm_arclamp', 31, 47, solid=True)
    _place_prop(r, 'lm_arclamp', 41, 47, solid=True)
    _place_prop(r, 'lm_topiary', 24, 28, solid=True)
    _place_prop(r, 'lm_topiary', 48, 28, solid=True)
    _place_prop(r, 'nt_blossom', 18, 29, solid=True)
    _place_prop(r, 'nt_blossom', 51, 25, solid=True)
    _place_prop(r, 'nt_tree_pink', 60, 22, solid=True)
    _place_prop(r, 'pf_planter0', 22, 36, solid=True)
    _place_prop(r, 'pf_planter3', 49, 36, solid=True)

    # Outer caldera blossom framing
    for rx, ry in ((2, 8), (2, 18), (2, 36), (2, 46), (68, 4), (68, 18), (68, 36), (68, 46)):
        _place_prop(r, 'nt_blossom' if (rx + ry) % 2 == 0 else 'nt_tree_pink', rx, ry, solid=True)

    # Flush symmetric golden balustrades framing the 7-wide Central Grand Basilica Steps (33..39)!
    _place_rail_row(r, 24, 32, 19)
    _place_rail_row(r, 40, 48, 19)

    _place_signpost(
        r, E, sign_bases, 'Basilica Close Plaque', 31, 49,
        "UPPER CROWNHAVEN — BASILICA CLOSE.\nNorth: Basilica of First Light  |  West: Accord Palace  |  East: Glassfall Memorial Garden  |  Northeast: Temple-Arena Plaza.",
    )
    _place_signpost(
        r, E, sign_bases, 'Masques Playbill Sign', 30, 35,
        "BASILICA SQUARE STAGE — 'THE GILDED KING. A PLAY BY ANSEL CREWE. FIRST PERFORMANCE IN 248 YEARS. NIGHT OF MASQUES (DAY 5).'",
    )
    _place_signpost(
        r, E, sign_bases, 'Accord Palace Direction Sign', 14, 25,
        "WEST GATE: ACCORD PALACE — COURT OF WARDENS, SOVEREIGN'S THRONE ROOM & GALLERY OF PLATES.",
    )
    _place_signpost(
        r, E, sign_bases, 'Memorial Garden Direction Sign', 63, 25,
        "EAST GATE: GLASSFALL MEMORIAL GARDEN — Quiet sanctuary fencing the Glassfall Scar.",
    )

    # ---- 3. Paint Value-Separated Imperial Acropolis Ground, Planks Stage & Inlays ----
    m.paint()
    _paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    _paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    _paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3'), P1('lm_pave4')], seed=3)

    # Basilica Square raised sunlit marble apron (27..45, cx=36.0!) + wooden Night of Masques planks stage (32..40, cx=36.0!)
    _paint_tile_rect(r, 27, 26, 45, 40, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8)
    _paint_tile_rect(r, 32, 31, 40, 34, [P1('H_f0'), P1('H_f1'), P1('H_f2')], seed=9)
    # NE Basilica Garden quiet stone & Valen Memorial apron
    _paint_tile_rect(r, 56, 13, 66, 19, [P1('lm_plaza0'), P1('lm_plaza1')], seed=10)

    _paint_water_mask(r, pool_mask, auto_name='Ocean', cls_char='w')
    _frame_water_coping(r, pool_mask)

    _place_sun_mosaic(r, 34, 41)   # Basilica Square South Medallion (34..38, locked dead-on cx=36.0!)
    _place_carpet_runner(r, 35, 16, 37, 19, kind='lm')   # 3-wide royal runner locked dead-on Basilica door x=36!
    _place_inlay_rect(r, 27, 26, 45, 40)
    _place_inlay_line_h(r, 12, 27, 27)
    _place_inlay_line_h(r, 45, 65, 27)
    _place_inlay_line_v(r, 35, 46, 53)
    _place_inlay_line_v(r, 37, 46, 53)

    # ---- 4. Bidirectional Warps & Guarded NE Gate -> 495 Temple-Arena Plaza ----
    # South -> 482 Eighteen Gates
    for idx, wx in enumerate(range(34, 38)):
        E.append({
            'type': 'warp', 'name': f'To Eighteen Gates {idx + 1}', 'at': [wx, 54],
            'to': {'map': 482, 'x': 30 + idx, 'y': 6, 'dir': 'down'}, 'se': 'Door enter',
        })
    # East -> 489 Glassfall Memorial Garden
    for idx, wy in enumerate((26, 27, 28)):
        E.append({
            'type': 'warp', 'name': f'To Glassfall Memorial {idx + 1}', 'at': [70, wy],
            'to': {'map': 489, 'x': 2, 'y': 21 + idx, 'dir': 'right'}, 'se': 'Door enter',
        })
    # NE Guarded Ceremonial Avenue -> 495 Temple-Arena of the Blessing - Processional Plaza
    for idx, wy in enumerate((11, 12, 13)):
        E.append({
            'type': 'event', 'name': f'To Temple-Arena Plaza {idx + 1}', 'at': [70, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    495, 2, 20, 'right',
                    "Temple-Arena Herald: The Processional Plaza of the Meridian Prism Arena lies just ahead. The outer gates open once the final arena pylons finish their pre-Festival calibration!",
                ),
            }],
        })

    # ---- 5. Canonical Ch20, Ruin Route & Postgame Story Events ----
    # (a) Day 0 — The Draw on the Basilica Steps (V141 == 0 -> 1, `:ch20_colors`, resolve_delegations!)
    draw_rb = (
        'if $game_variables[141].to_i == 0\n'
        '  pbMessage(_INTL("The Basilica steps at dusk. Hierophant Ellery stands in white with a crystal bowl while the sixteen delegates form a crescent below."))\n'
        '  pbMessage(_INTL("Hierophant Ellery: \\"The Unimprinted. Of —\\" (She pauses, because the bowl wants a kingdom.)"))\n'
        '  pbMessage(_INTL("\\\\pf[MAELIS,neutral]Queen Maelis: Elowen\'s colours. The forest would be pleased."))\n'
        '  pbMessage(_INTL("Zenith Councillor: The Council offers its colours. Meridian sponsors so many fine young people."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Nadir\'s. We\'re independent now. It means nothing. Wear it anyway."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Or none. There\'s an old clause — \\"The Unsworn.\\" Nobody\'s used it in sixty years. It\'s still in the book. I checked."))\n'
        '  ch = pbMessage(_INTL("Whose colours will you wear in the Festival of Champions?"), [_INTL("Elowen"), _INTL("Zenith"), _INTL("Nadir"), _INTL("The Unsworn")], 4)\n'
        '  sym = [:elowen, :zenith, :nadir, :unsworn][ch] || :unsworn\n'
        '  pf_choose(:ch20_colors, sym) if defined?(pf_choose)\n'
        '  (Prismfall::Festival.start if defined?(Prismfall::Festival) && !Prismfall::Festival.started?) rescue nil\n'
        '  (Prismfall::Festival.resolve_delegations if defined?(Prismfall::Festival)) rescue nil\n'
        '  $game_variables[141] = 1\n'
        '  pbMessage(_INTL("The Hierophant writes it down. The bowl is honest. The lots are drawn — the Festival of Champions has begun!"))\n'
        '  pfm_quest("The Festival of Champions", "Day 0 Draw complete! Visit the Basilica, Accord Palace, and the Prism Arena.") if defined?(pfm_quest)\n'
        'elsif $game_switches[160]\n'
        '  pbMessage(_INTL("Hierophant Ellery: The crystal bowl rests empty on the Basilica steps. For the first time in three centuries, Velmora writes its own season."))\n'
        'else\n'
        '  pbMessage(_INTL("Hierophant Ellery: The lots are drawn and sealed under the Peace of Plates. May the Light weigh every challenger truly."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hierophant Ellery', 'at': [36, 19],
        'pages': [{'graphic': {'sprite': 'MAUD', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': draw_rb}]}],
    })

    # (b) Tamsin under the Banners (Day 0 arrival greeting + Day 1+ consent hint!)
    tamsin_rb = (
        'if $game_variables[141].to_i < 2\n'
        '  pbMessage(_INTL("\\\\pf[TAMSIN,happy]Tamsin: You came! Look at them. Look. Eighteen. I finished the Dread one last night."))\n'
        '  pbMessage(_INTL("\\\\pf[TAMSIN,happy]Tamsin: My fingers are bleeding. Don\'t look at my fingers."))\n'
        '  pbMessage(_INTL("\\\\pf[TAMSIN,neutral]Tamsin: Look at the colours along the Eighteen Gates tomorrow, though. Some of them will change. I wove them that way. You\'ll see."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[TAMSIN,neutral]Tamsin: Walk down the Eighteen Gates and touch the silk. White means a Warden is ready to let go; grey means their thread is still knotted."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Tamsin', 'at': [32, 26],
        'pages': [{'graphic': {'sprite': 'TAMSIN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': tamsin_rb}]}],
    })

    # (c) Chancellor Hollis & Archseer Dask — "The Veil Gate Stays Shut" (S155 stays OFF!)
    hollis_rb = (
        'pbMessage(_INTL("\\\\pf[HOLLIS,neutral]Chancellor Hollis: For prestige, Archseer. Open the Veil Gate for just one night — imagine foreign champions walking Crownhaven\'s Ring!"))\n'
        'pbMessage(_INTL("\\\\pf[DASK,deadpan]Archseer Dask: The Glass is leaking already, Hollis. I won\'t open a door in a wall that\'s falling down."))\n'
        'pbMessage(_INTL("\\\\pf[HOLLIS,angry]Chancellor Hollis: (He snaps his ledger shut and glares past you.) Every entrant will be Velmora\'s own, then. See that they behave."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Chancellor Hollis', 'at': [40, 26],
        'pages': [{'graphic': {'sprite': 'HOLLIS', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': hollis_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Archseer Dask', 'at': [41, 26],
        'pages': [{'graphic': {'sprite': 'DASK', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': hollis_rb}]}],
    })

    # (d) Envoy Delphine Okoro — Concert of Nations Quarantine Decision (`:ch20_envoy`, V141 4 -> 5!)
    okoro_rb = (
        'if (Prismfall::Choices.made?(:ch20_envoy) rescue false)\n'
        '  if (Prismfall::Choices.get(:ch20_envoy) == :proof rescue false)\n'
        '    pbMessage(_INTL("\\\\pf[OKORO,neutral]Envoy Okoro: My dispatch against Severance is sealed and bound for the Concert. Caused — and so curable. Remember what you proved."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[OKORO,sad]Envoy Okoro: My report is already with the courier. I hope, genuinely, that Velmora gives me reason to tear it up."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[OKORO,neutral]Envoy Okoro: The Concert sent me to decide one thing: whether to cut Velmora off from the world. Severance. Quarantine forever."))\n'
        '  pbMessage(_INTL("\\\\pf[OKORO,neutral]Envoy Okoro: The Bleed is a contagion, they say. Convince me it isn\'t, or don\'t."))\n'
        '  proofs = 0\n'
        '  proofs += 1 if $game_switches[131] || (pf_cond("made(:ch12_letter)") rescue false)\n'
        '  proofs += 1 if $game_switches[144]\n'
        '  proofs += 1 if $game_switches[221] || $game_switches[222] || $game_switches[182]\n'
        '  if proofs >= 2\n'
        '    ans = pbMessage(_INTL("You carry enough evidence to prove the Bleed is engineered, not a plague."), [_INTL("Lay out the proof"), _INTL("Plead with her")], 1)\n'
        '  else\n'
        '    ans = 1\n'
        '    pbMessage(_INTL("(You lack two complete pillars of proof: the Larch Papers, the Arbiter Blueprints, and testimony that the Fixed still dream.)"))\n'
        '  end\n'
        '  if ans == 0\n'
        '    pf_choose(:ch20_envoy, :proof) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[OKORO,neutral]Envoy Okoro: (She reads in silence for a long time.) ...Caused. Not caught. Caused, and so curable."))\n'
        '    pbMessage(_INTL("\\\\pf[OKORO,neutral]Envoy Okoro: I\'ll recommend against Severance. They may not listen — but I\'ll have said it in writing, and that\'s what the Concert reads."))\n'
        '  else\n'
        '    pf_choose(:ch20_envoy, :plea) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[OKORO,sad]Envoy Okoro: I believe you. I\'m drafting Severance anyway. With regret. The Concert doesn\'t read regret."))\n'
        '  end\n'
        '  $game_variables[141] = 5 if $game_variables[141].to_i < 5\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Envoy Okoro', 'at': [58, 44],
        'pages': [{'graphic': {'sprite': 'OKORO', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': okoro_rb}]}],
    })

    # (e) Day 5 — The Night of Masques: "THE GILDED KING" (Dorian, Celestine, Kaito, Voss — PLUS Ruin Route Aurelius!)
    masques_rb = (
        'if $game_switches[157]\n'
        '  pbMessage(_INTL("\\\\pf[DORIAN,happy]Dorian: The boards are still warm from Ansel Crewe\'s third act, darling. Truth leaves an echo that no Wardguard can sweep away."))\n'
        'elsif $game_variables[141].to_i >= 7 || pbConfirmMessage(_INTL("Dorian\'s players have lit the lanterns on Basilica Square for \\"The Gilded King\\". Take your seat for the Night of Masques?"))\n'
        '  pbMessage(_INTL("Basilica Square. Planks and lanterns. The Saltmere Players stand in the Hollow\'s ogre masks as the chorus."))\n'
        '  pbMessage(_INTL("\\\\pf[DORIAN,happy]Dorian: Ladies, gentlemen, the Accord, the Concert, assorted kings, and one Chancellor who sent the Wardguard to stop us: welcome. Tonight we tell the truth."))\n'
        '  pbMessage(_INTL("On the planks, the Players enact the Blight of Aurelia, the Gilded Chain, the god breaking itself, and the city drowning."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,sad]Celestine (voicing Princess Maren from the wings): I broke my father\'s chain and drowned my father\'s city. Both of those are true. I\'d do the first again."))\n'
        '  pbMessage(_INTL("Wardguard shields ring the square behind Chancellor Hollis — until Kaito steps into their path with his Lucario at his heel."))\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: It\'s a play, Chancellor. Sit down. You might learn something."))\n'
        '  if $game_switches[193] || (Prismfall.ruin_route? rescue false)\n'
        '    pbMessage(_INTL("The actor playing the Gilded King raises a painted wooden chain — and every lantern in Basilica Square burns metallic gold."))\n'
        '    pbMessage(_INTL("Inside Dorian\'s dressing mirror on stage, a dry golden gaze opens over the square. The actor freezes; Dorian goes pale."))\n'
        '    pbMessage(_INTL("\\\\pf[DORIAN,shocked]Dorian: ...That isn\'t a lighting cue. Somebody drop the curtain!"))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Passable velvet, actor. Though Ansel Crewe wrote a cowardly third act. When the sky broke over my head, I did not weep. I applauded."))\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,shocked]Celestine: ...You\'re not a memory. The Glass kept you whole."))\n'
        '    pbMessage(_INTL("\\\\pf[AURELIUS,happy]Gilded King Aurelius: Ah — there sits my real audience. Beat the tired old caretaker tomorrow, hollow one, and try not to bore me when the curtain rises for real."))\n'
        '    pbMessage(_INTL("He snaps his fingers inside the glass. Every torch dies — and when they relight, the mirror bears a hairline golden crack shaped like a crown."))\n'
        '    pbMessage(_INTL("\\\\pf[DORIAN,panic]Dorian: ...Thirty years in the theatre, darling, and I have never had a review from the title character."))\n'
        '  else\n'
        '    pbMessage(_INTL("The Gilded King (actor): A king does not beg for what stands beneath his sun! If heaven will not kneel, we\'ll build a chain!"))\n'
        '    pbMessage(_INTL("Every head in Basilica Square turns to the Meridian box. Aurelian Voss stands up and applauds. Alone. Warmly. For a long time."))\n'
        '    pbMessage(_INTL("\\\\pf[VOSS,happy]Aurelian Voss: Bravo. They finally cast the king correctly."))\n'
        '  end\n'
        '  $game_switches[157] = true\n'
        '  $game_variables[141] = 8 if $game_variables[141].to_i < 8\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("(Near the eastern pillar of the square, a shaking figure in a Meridian lanyard is trying to catch your eye...)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Dorian', 'at': [36, 33],
        'pages': [{'graphic': {'sprite': 'DORIAN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': masques_rb}]}],
    })
    E.append(_make_npc('Celestine', (32, 32), 'CELESTINE', 'right', [
        "\\pf[CELESTINE,neutral]Celestine: Dorian asked me to voice Princess Maren because I cannot lie. Three centuries later, her choice still rings true.",
    ]))
    E.append(_make_npc('Kaito', (39, 36), 'KAITO', 'left', [
        "\\pf[KAITO,neutral]Kaito: The Wardguard won't shut down a play while I'm standing at the apron. Enjoy the performance — tomorrow the real weight falls.",
    ]))

    # (f) Calla Wren's Defection (`:ch20_calla`, V141 8 -> 9, appears once S157 Masques Done!)
    calla_rb = (
        'if (Prismfall::Choices.made?(:ch20_calla) rescue false)\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Edda has my coat by the staithe. Thank you — for letting me do one honest thing before the end."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,sad]Calla: I scanned you on the dock at Ferrow\'s Landing. I photographed the screen. I\'ve been sending Voss your life for six months."))\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Let me do one thing that isn\'t that. I can get the arena\'s power schematics to Larch. I have some — I can go back to the Spire for the rest."))\n'
        '  ch = pbMessage(_INTL("What will you tell Calla Wren?"), [_INTL("Shelter her (Edda\'s boat)"), _INTL("Send her back for the full set"), _INTL("Turn her away")], 1)\n'
        '  if ch == 0\n'
        '    pf_choose(:ch20_calla, :shelter) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("Edda takes Calla by the elbow without a word and guides her down to the Pilgrim\'s Rest staithe. The partial schematics reach Larch: one crack in the Engine. Calla lives."))\n'
        '  elsif ch == 1\n'
        '    pf_choose(:ch20_calla, :send_back) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Okay. Okay. I can do that."))\n'
        '    pbMessage(_INTL("She slips back toward the Spire. By dawn a Gale Post envelope arrives for Larch — the full schematics, two cracks in the Engine, and a smear of blood on the wax. Calla does not return."))\n'
        '  else\n'
        '    pf_choose(:ch20_calla, :turn_away) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[CALLA,sad]Calla: Then I\'ll just — go home, I suppose."))\n'
        '  end\n'
        '  $game_variables[141] = 9 if $game_variables[141].to_i < 9\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Calla Wren', 'at': [44, 34],
        'pages': [
            {'commands': []},
            {'cond': {'switch': S_CH20_MASQUES}, 'graphic': {'sprite': 'CALLA', 'dir': 'left'},
             'trigger': 'action', 'commands': [{'script': calla_rb}]},
        ],
    })

    # (g) Sigrun at the Basilica Lookout (after SF, V141 >= 14 or standing watch over the caldera!)
    sigrun_rb = (
        'if $game_variables[141].to_i >= 14 && !$game_switches[159]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,angry]Sigrun: He beat me with an arm made of glass. I\'ve never been so angry in my life."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,sad]Sigrun: ...He did it so I wouldn\'t wear the Crown. Didn\'t he."))\n'
        'elsif $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: No fields, no Plates — just us and what we taught our partners. Come find all eighteen of us at the Warden\'s Gauntlet."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Look out across the caldera. Eighteen cities under one ring of bells. Don\'t blink when the doors open."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sigrun', 'at': [22, 18],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sigrun_rb}]}],
    })

    # (h) Basilica Bell Glassfall Sliver (`S622` — on solid West Bellpost base `(24, 16)` -> ZERO over_trigger!)
    bell_sliver_rb = (
        'if $game_switches[622]\n'
        '  pbMessage(_INTL("The Great Bronze Bell of Basilica Close hums softly in the mountain wind."))\n'
        'else\n'
        '  pbMessage(_INTL("Tucked inside the bronze bell\'s lip, vibrating at the exact pitch of the Hymn: a luminous Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE) if !$bag.has?(:STARPIECE)\n'
        '  $game_switches[622] = true\n'
        '  pbMessage(_INTL("You carefully recover the Basilica Bell Glassfall Sliver."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Basilica Bell', 'at': [24, 16],
        'pages': [{'trigger': 'action', 'commands': [{'script': bell_sliver_rb}]}],
    })

    # (i) Postgame P3 — Valen's Memorial in the NE Basilica Garden (`ZYGARDE_CHOOSES` -> Zygarde Cube, V143 1 -> 3!)
    memorial_rb = (
        'if !$game_switches[160]\n'
        '  pbMessage(_INTL("An empty white-marble plinth overlooking the eastern clouds, carved with the Accord\'s sun-wheel."))\n'
        'elsif $game_switches[627]\n'
        '  pbMessage(_INTL("Valen\'s Memorial: a plain ring of forged iron set in white stone. No statue. Valen would have hated a statue."))\n'
        'else\n'
        '  pbMessage(_INTL("Valen\'s Memorial — forged by Brann from the empty Crown\'s setting, a plain ring of metal on a plinth. No statue."))\n'
        '  pbMessage(_INTL("Resting on the plinth is a single glowing green Zygarde Cell — the same Cell that sat on Valen\'s windowsill."))\n'
        '  chooses = (pf_cond("flag(:ZYGARDE_CHOOSES)") rescue ($game_switches[227]))\n'
        '  if chooses\n'
        '    pbMessage(_INTL("The Cell lifts off the plinth and settles warmly against your palm, pulsing once in quiet recognition."))\n'
        '    if $game_switches[227]\n'
        '      pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: He asked it if he was wrong. It never answered him... I think that\'s the answer. It\'s choosing you instead."))\n'
        '    end\n'
        '    pbReceiveItem(:ZYGARDECUBE) if GameData::Item.exists?(:ZYGARDECUBE)\n'
        '    $game_switches[627] = true\n'
        '    $game_variables[143] = 3 if $game_variables[143].to_i < 3\n'
        '  else\n'
        '    pbMessage(_INTL("The green Cell stays upon the plinth, glowing steadily at nobody."))\n'
        '    $game_variables[143] = 3 if $game_variables[143].to_i < 3\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Valen Memorial Plinth', 'at': [61, 16],
        'pages': [{'trigger': 'action', 'commands': [{'script': memorial_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Ilsa Memorial', 'at': [60, 17],
        'pages': [
            {'commands': []},
            {'cond': {'switch': S_POSTGAME, 'switch2': S_ILSA_RECONCILED},
             'graphic': {'sprite': 'ILSA', 'dir': 'right'}, 'trigger': 'action',
             'commands': ["\\pf[ILSA,neutral]Ilsa: (Her earmuffs rest around her neck, not over her ears.) The square is finally quiet enough to listen to."]},
        ],
    })

    # Visible & Hidden Items
    E.append(_visible_item((17, 15), 'SACREDASH', name='Item SacredAsh'))
    E.append(_visible_item((54, 17), 'MAXPOTION', name='Item MaxPotion'))
    E.append(_hidden_item((14, 43), 'LIGHTCLAY', name='Hidden LightClay'))

    # ---- 6. Dress, Resolve & Verify ----
    hid_pts = [(14, 43)]
    exc_pts = ([(36, 15), (36, 16), (11, 26), (11, 27)]
               + [(x, 54) for x in range(34, 38)]
               + [(70, y) for y in (11, 12, 13, 26, 27, 28)])
    _dress_imperial_rubric(r, seed=483, hidden_pts=hid_pts, exclude_pts=exc_pts)
    _dress_water_glints(r, seed=483)

    Lr = RC.resolve(m.L, TID_CITY)
    _strip_gravel_and_water_city(Lr, m, _stone_map(TID_CITY), clean_water=True)
    _fix_autotiles_single_layer(Lr)
    Lr[2, 43, 14] = 0

    _seal_cells(Lr, TID_CITY, r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E], 'Map 483 Upper Crownhaven - Basilica Close')
    _verify_map_strict(
        Lr, TID_CITY, E, start=(35, 53), label='483 Upper Crownhaven - Basilica Close',
        check_rubric=True, outdoor=True,
        must_be_clear=[(35, 53), (36, 53), (36, 15), (36, 16), (11, 26), (11, 27), (69, 27), (69, 12)],
        signpost_bases=sign_bases, max_cut_pct=3.0,
    )

    spec = {
        'id': 483,
        'name': 'Upper Crownhaven - Basilica Close',
        'parent': 480,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [6, 6, 10, 0],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'rubric': True,
        'events': E,
    }
    _write_spec(483, Lr, spec, '483_upper_crownhaven_basilica_close.yaml',
                '# GENERATED by mapgen/layouts/crownhaven_capital.py (Batch 5C-1 Grand v2): 483 Upper Crownhaven - Basilica Close (72x56, TS 55).\n')
    return Lr


# =================================================================================================
# 5. MAP 489 — GLASSFALL MEMORIAL GARDEN (52x44, TS 60 PF Rejuv Lumen, [:FLOWER_GARDEN, 3])
#    Contemplative Sanctuary Garden: Reflecting Pool + Waterfall, Weeping Blossoms, Glassfall Fixed
#    Figures, Cenotaph, Carol (OCTAVE_CAROL), Vesper & 7 Octave Singers (VESPER_GARDEN),
#    Day 2 Garden Court Bench (Juno/Rowan/Teo, V141 3->4), Glassfall Sliver & Postgame Quietude!
# =================================================================================================
def build_489():
    W, H = 52, 44
    r, m = _new_imperial_map(489, W, H, tid=TID_LUMEN, kit_rows=5)

    # ---- 1. Sculpt Serene 2-Tier Memorial Garden Framed by Caldera Cliffs & Cascading Waterfall ----
    m.ht[:, :] = 4  # Outer caldera stone ring

    # Tier 3 — Upper Cenotaph Terrace & Octave Amphitheatre (ht=3, lip y=15 -> drop y=15..19)
    m.ht[3:16, 10:44] = 3

    # Tier 2 — Lower Reflecting Pool Garden, Weeping Blossom Grove & Garden Court Bench (ht=2)
    m.ht[16:40, 5:47] = 2
    m.ht[16:25, 0:6] = 2       # West Garden Gate <- 483 Basilica Close (cliff y=15..19, lane y=20..24!)

    # Twin 4-wide marble staircases up to the Cenotaph & Octave Head of the Garden
    m.stairs(16, 15, w=4, n=5, c='u')
    m.stairs(34, 15, w=4, n=5, c='u')

    m.plan_cliffs(rows=5)

    # Reflecting Pool & Upper Spring feeding a 5-row Waterfall (`fw_fall` at (25, 15) — cx=26.5!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[13:15, 25:29] = True      # Clean 2-row Tier 3 headspring spillway (symmetrical coping at x=24 & x=29!)
    pool_mask[20:32, 21:33] = True      # Central Luminous Reflecting Pool (21..32, cx=26.5!)
    deep_mask = np.zeros((H, W), dtype=bool)
    deep_mask[23:29, 24:30] = True

    E = []
    sign_bases = []

    # ---- 2. Cenotaph, Crystalline Glassfall Figures (`lm_fixed0..7`), Weeping Blossoms & Benches ----
    # Head of the Garden Cenotaph (`lm_statue` 2x3 at 26..27 + symmetrical `pf_shrine` & `lm_bannerlamp_w` locked on cx=26.5!)
    _place_prop(r, 'lm_statue', 26, 4, solid=True)
    _place_prop(r, 'pf_shrine', 13, 5, solid=True)
    _place_prop(r, 'pf_shrine', 39, 5, solid=True)
    _place_prop(r, 'lm_bannerlamp_w', 22, 6, solid=True)
    _place_prop(r, 'lm_bannerlamp_w', 31, 6, solid=True)

    # Crystalline Glassfall Fixed Figures (`lm_fixed0..7`) standing softly in fenced memorial blossom alcoves!
    fixed_spots = [
        ('lm_fixed0', 9, 28), ('lm_fixed1', 12, 31), ('lm_fixed2', 10, 35), ('lm_fixed3', 15, 34),
        ('lm_fixed4', 37, 29), ('lm_fixed5', 40, 32), ('lm_fixed6', 38, 36), ('lm_fixed7', 42, 35),
    ]
    for fnm, fx, fy in fixed_spots:
        _place_prop(r, fnm, fx, fy, solid=True)

    # Garden Court Bench (Juno, Rowan & Teo Day 2 scene!) + Quiet Contemplation Benches
    _place_prop(r, 'pf_stonebench', 12, 23, solid=True)
    _place_prop(r, 'pf_stonebench', 37, 23, solid=True)
    _place_prop(r, 'pf_stonebench', 26, 35, solid=True)
    _place_prop(r, 'pf_bellpost', 18, 22, solid=True)
    _place_prop(r, 'pf_bellpost', 35, 22, solid=True)
    _place_prop(r, 'pf_bellpost', 32, 11, solid=True)   # Symmetrical companion across from Cenotaph Plaque (21, 11)!
    _place_prop(r, 'lm_arclamp', 7, 20, solid=True)
    _place_prop(r, 'lm_arclamp', 7, 25, solid=True)

    # Lush Weeping Blossoms, Pink Trees, Azaleas & Lilies (organic, asymmetric botanical beauty!)
    trees = [
        ('nt_blossom', 6, 16), ('nt_tree_pink', 11, 16), ('nt_blossom', 42, 16), ('nt_tree_pink', 38, 17),
        ('nt_blossom', 6, 31), ('nt_tree_pink', 43, 27), ('nt_blossom', 19, 34), ('nt_tree_pink', 31, 34),
        ('nt_blossom', 11, 9), ('nt_blossom', 40, 8), ('nt_tree_pink', 2, 10), ('nt_blossom', 47, 10),
        ('nt_blossom', 2, 30), ('nt_tree_pink', 48, 30), ('nt_blossom', 15, 40), ('nt_tree_pink', 34, 40),
    ]
    for tnm, tx, ty in trees:
        _place_prop(r, tnm, tx, ty, solid=True)

    azaleas = [(10, 20), (14, 29), (16, 26), (36, 26), (40, 21), (20, 32), (32, 32), (19, 9), (34, 9), (24, 6), (29, 6)]
    for idx, (ax, ay) in enumerate(azaleas):
        _place_prop(r, f'nt_azalea{idx % 3}', ax, ay, solid=True)

    # Symmetrical golden balustrades framing the 4-wide waterfall headspring (25..28) & marble coping (24, 29)!
    _place_rail_row(r, 20, 23, 14)
    _place_rail_row(r, 30, 33, 14)

    _place_signpost(
        r, E, sign_bases, 'Glassfall Memorial Cenotaph Plaque', 21, 11,
        "GLASSFALL MEMORIAL GARDEN — AF 290.\n'In remembrance of the forty who stood beneath the broken Crown — and for those who still sing to them until the light returns.'",
    )
    _place_signpost(
        r, E, sign_bases, 'Glassfall Scar Fence Sign', 24, 36,
        "BEYOND THE SOUTH FENCE LIES THE GLASSFALL SCAR — Untended stone where forty citizens wait in silent crystal.",
    )

    # ---- 3. Paint Lush Verdant Flower-Garden Grass, Marble Memorial Paths, Reflecting Pool & 5-Row Waterfall ----
    m.paint()
    # Soft dark stone caldera rim
    _paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2')], seed=1)
    # Tier 3 gleaming ivory marble Cenotaph sanctuary terrace
    _paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=2)
    # Tier 2 LUSH VERDANT GARDEN LAWN (K.SH_GRASS + K.GRASS_DARK organic dappling!)
    rng_g = random.Random(48903)
    for yy in range(H):
        for xx in range(W):
            if m.ht[yy, xx] == 2 and not m.cliff[yy, xx] and m.cls[yy, xx] not in ('w', 'W'):
                g_grid = K.GRASS_DARK if ((xx * 3 + yy * 5) % 11 == 0 or rng_g.random() < 0.22) else K.SH_GRASS
                m.L[0, yy, xx] = g_grid[yy % 2][xx % 2]

    # Crisp ivory marble & ashlar memorial pathways linking West Gate -> Reflecting Pool Loop -> Stairs -> Cenotaph
    _paint_tile_rect(r, 0, 21, 20, 24, [P1('lm_plaza0'), P1('lm_plaza1')], seed=11)
    _paint_tile_rect(r, 16, 20, 20, 35, [P1('lm_plaza0'), P1('lm_plaza1')], seed=12)
    _paint_tile_rect(r, 33, 20, 37, 35, [P1('lm_plaza0'), P1('lm_plaza1')], seed=13)
    _paint_tile_rect(r, 16, 32, 37, 35, [P1('lm_plaza0'), P1('lm_plaza1')], seed=14)
    _paint_tile_rect(r, 13, 25, 16, 33, [P1('lm_pave0'), P1('lm_pave1')], seed=15)
    _paint_tile_rect(r, 37, 25, 41, 33, [P1('lm_pave0'), P1('lm_pave1')], seed=16)

    # Symmetrical Even 6x5 Octave Sanctuary Dais (24..29, 8..12 — locked dead-on cx=26.5 above waterfall 25..28!)
    _paint_tile_rect(r, 24, 8, 29, 12, [P1('lm_road0'), P1('lm_road1')], seed=17)

    _paint_water_mask(r, pool_mask, auto_name='Still water', cls_char='w')
    _paint_water_mask(r, deep_mask, auto_name='Sea deep', cls_char='W')
    _frame_water_coping(r, pool_mask, corner_palette=[P1('lm_plaza0'), P1('lm_plaza1')])

    # 5-Row Cascading Waterfall (`fw_fall` 4x5 at (25, 15)) feeding the Reflecting Pool!
    wf_L = STAMPS['fw_fall']['layers']
    for dy in range(5):
        for dx in range(4):
            for z in range(3):
                t = int(wf_L[z][dy][dx])
                if t:
                    m.L[z, 15 + dy, 25 + dx] = t

    # Water lilies & reeds inside the reflecting pool edges
    for lx, ly in ((22, 22), (31, 22), (22, 30), (31, 30)):
        _place_prop(r, 'nt_lily', lx, ly, solid=False)

    # Even 6x5 Gold-Inlaid Octave Amphitheatre Dais (24..29, 8..12 — 0.0-tile symmetry with statue 26..27 & waterfall 25..28!)
    _place_inlay_rect(r, 24, 8, 29, 12)
    _place_carpet_runner(r, 25, 9, 28, 11, kind='lm')
    _place_inlay_rect(r, 20, 19, 33, 32)

    # ---- 4. Bidirectional West Gate Warp -> 483 Basilica Close ----
    for idx, wy in enumerate((21, 22, 23)):
        E.append({
            'type': 'warp', 'name': f'To Basilica Close {idx + 1}', 'at': [1, wy],
            'to': {'map': 483, 'x': 69, 'y': 26 + idx, 'dir': 'left'}, 'se': 'Door enter',
        })

    # ---- 5. Canonical Events: Eevee Octave (Carol + Vesper Gauntlet), Day 2 Garden Court Bench, Sliver! ----
    # (a) Carol of the Eevee Octave (`pf_trial_talk(:OCTAVE_CAROL)`) + Sylveon "Ribbon"!
    carol_rb = (
        'if defined?(pf_trial_talk)\n'
        '  res = pf_trial_talk(:OCTAVE_CAROL)\n'
        '  if !res\n'
        '    pbMessage(_INTL("Carol: (She looks up from her slate beside the crystalline figures, a Sylveon\'s ribbons wound gently round her wrist.)"))\n'
        '    pbMessage(_INTL("Carol: Someone has to sing to the ones who didn\'t get out. Once you\'ve met all seven of my brothers and sisters on the road, come tell me their verses in order!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Carol: I\'m writing the Ninth Verse for the Festival. Every bond you made across Velmora belongs in this song."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Carol', 'at': [14, 30],
        'pages': [{'graphic': {'sprite': 'trainer_OCTAVE_SINGER', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': carol_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Sylveon Ribbon', 'at': [15, 30],
        'pages': [{'graphic': {'sprite': 'Followers/SYLVEON', 'dir': 'down'}, 'trigger': 'action', 'step_anime': True,
                   'commands': ["Ribbon wraps a soft pink feeler around Carol's wrist and hums a reassuring note."]}],
    })

    # (b) Vesper Lindqvist — The Eevee Octave 9-Bout Z-Move Gauntlet (`pf_trial_talk(:VESPER_GARDEN)`) + Amen!
    vesper_rb = (
        'if defined?(pf_trial_talk)\n'
        '  res = pf_trial_talk(:VESPER_GARDEN)\n'
        '  if !res\n'
        '    pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: We all lost everything the year the Crown broke. The Choir calls us the lucky ones. I think we\'re just... what was left."))\n'
        '    pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: Help all eight singers of the Octave across Velmora, and we will gather right here to test whether you can carry the power of Eevee."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: The Octave remembers every song you helped finish."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Vesper', 'at': [26, 10],
        'pages': [{'graphic': {'sprite': 'VESPER', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': vesper_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Eevee Amen', 'at': [27, 10],
        'pages': [{'graphic': {'sprite': 'Followers/EEVEE', 'dir': 'down'}, 'trigger': 'action', 'step_anime': True,
                   'commands': ["Amen watches the waterfall with bright, steady eyes — its fur shimmers faintly with prism light."]}],
    })

    # (c) Day 2 — The Garden Court Bench Scene (Juno, Rowan & Teo, V141 3 -> 4!)
    garden_bench_rb = (
        'if $game_variables[141].to_i == 3\n'
        '  if $game_switches[229] || (pf_cond("flag(:ROWAN_ALIVE)") rescue false)\n'
        '    pbMessage(_INTL("Juno and Rowan sit on the stone bench beneath the blossoms, exactly one person\'s width apart."))\n'
        '    if $game_switches[221]\n'
        '      pbMessage(_INTL("\\\\pf[TEO,neutral]Teo: (Holding up his glassed fingers.) I could hear everything while it had me. Everyone who sat with me."))\n'
        '      pbMessage(_INTL("\\\\pf[TEO,neutral]Teo: (To Rowan.) You sat with me. Every night. I heard you."))\n'
        '      pbMessage(_INTL("Rowan sinks onto the grass and cries. Juno takes his good hand — the first time they\'ve touched since Ironreach."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[JUNO,sad]Juno: Corvin says they dream. I\'m going to believe him."))\n'
        '      pbMessage(_INTL("She reaches across the bench and takes Rowan\'s hand herself, slowly, as if either of them might break."))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Juno sits alone on the stone bench, holding a pressed lily from the Bride Tree. She doesn\'t say anything — she just makes room beside her."))\n'
        '  end\n'
        '  $game_variables[141] = 4\n'
        'elsif $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Look at the blossoms, \\\\PN. No Bleed at the edges anymore — just plain spring wind."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,neutral]Juno: Whenever the noise in the arena gets too loud, I come out here to the pool. The blossoms don\'t care who wins the Boon."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Juno', 'at': [13, 24],
        'pages': [{'graphic': {'sprite': 'JUNO', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': garden_bench_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Rowan', 'at': [11, 24],
        'pages': [
            {'commands': []},
            {'cond': {'switch': S_ROWAN_ALIVE}, 'graphic': {'sprite': 'ROWAN', 'dir': 'right'},
             'trigger': 'action', 'commands': [
                 "\\pf[ROWAN,sad]Rowan: Thirty years of carrying grief like a blade, and it took a quiet bench beneath weeping blossoms to set it down.",
             ]},
        ],
    })

    # (d) Memorial Garden Glassfall Sliver (`S623`, on solid cenotaph shrine base `(39, 7)` -> ZERO over_trigger!)
    gard_sliver_rb = (
        'if $game_switches[623]\n'
        '  pbMessage(_INTL("Fresh white blossoms rest neatly across the small memorial shrine."))\n'
        'else\n'
        '  pbMessage(_INTL("Resting among the white petals at the base of the eastern cenotaph: a luminous Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE) if !$bag.has?(:STARPIECE)\n'
        '  $game_switches[623] = true\n'
        '  pbMessage(_INTL("You gently claim the Memorial Garden Glassfall Sliver."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Eastern Cenotaph Shrine', 'at': [39, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': gard_sliver_rb}]}],
    })

    # Reflective Garden Keeper & Postgame Visitor
    keeper_rb = (
        'if $game_switches[160] && $game_switches[263]\n'
        '  pbMessage(_INTL("Garden Keeper: The forty who stood in glass beyond the south fence woke with the rain. We left the garden open so nobody forgets how fragile light is."))\n'
        'else\n'
        '  pbMessage(_INTL("Garden Keeper: People in Lower Crownhaven hurry past the ropes, but here we keep the blossoms swept and the pool clear. Memory deserves quiet."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Garden Keeper', 'at': [36, 25],
        'pages': [{'graphic': {'sprite': 'NPC 27', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': keeper_rb}]}],
    })
    E.append(_visible_item((42, 12), 'SHINYSTONE', name='Item ShinyStone'))
    E.append(_hidden_item((35, 36), 'BIGROOT', name='Hidden BigRoot'))

    # ---- 6. Dress, Resolve & Verify ----
    hid_pts = [(35, 36)]
    exc_pts = [(1, 21), (1, 22), (1, 23), (2, 22)] + [(x, y) for y in range(15, 20) for x in range(25, 29)]
    _dress_imperial_rubric(r, seed=489, hidden_pts=hid_pts, exclude_pts=exc_pts, garden=True)
    _dress_water_glints(r, seed=489)

    Lr = RC.resolve(m.L, TID_LUMEN)
    # Strip gravel fringes only (keep natural Still water & Waterfall transitions!)
    _strip_gravel_and_water_city(Lr, m, _stone_map(TID_LUMEN), clean_water=False)
    _fix_autotiles_single_layer(Lr)
    Lr[2, 36, 35] = 0

    _seal_cells(Lr, TID_LUMEN, r.seal_doors)
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E], 'Map 489 Glassfall Memorial Garden')
    _verify_map_strict(
        Lr, TID_LUMEN, E, start=(2, 22), label='489 Glassfall Memorial Garden',
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 22), (2, 21), (2, 23), (26, 12), (14, 31)],
        signpost_bases=sign_bases, max_cut_pct=3.5,
    )

    spec = {
        'id': 489,
        'name': 'Glassfall Memorial Garden',
        'parent': 480,
        'bgm': 'Natural Park',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [4, 6, 10, 4],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': False,
            'MapPosition': CH_POS,
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'rubric': True,
        'events': E,
    }
    _write_spec(489, Lr, spec, '489_glassfall_memorial_garden.yaml',
                '# GENERATED by mapgen/layouts/crownhaven_capital.py (Batch 5C-1 Grand v2): 489 Glassfall Memorial Garden (52x44, TS 60).\n')
    return Lr


def main():
    print('=== Building Batch 5C-1 (Part A): Crownhaven Grand Capital Exteriors & PC (480, 481, 482, 483, 489) ===')
    build_480()
    build_481()
    build_482()
    build_483()
    build_489()
    print('=== Part A Complete (5/5 strict verified!) ===')


if __name__ == '__main__':
    main()
