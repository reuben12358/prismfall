#!/usr/bin/env python3
"""mapgen/layouts/outer_shatter.py - Post-Game Arc "The Glass Horizon":
The Outer Shatter Archipelago (8 Maps: 970–977, Prismfall v2 Grand Map Standard - v2 Polish).

Every map features:
  - Distinct biome-unique focal landmarks (zero copy-paste lm_sun across biomes)
  - 5-row coastal, marble, basalt, and dark-slate cliffs with clean stair alignments & full south margins
  - Clean water/magma/abyss bridges with zero cliff/shrine/land collisions
  - 100% verified graphics/Characters/ NPC sprites (zero missing sprites)
  - Working, unbypassable dungeon puzzles on 974 (3-Valve Caldera), 975 (3-Lens Observatory),
    and 976 (Ch.1 Switch-Rail 6-wide Gate + Ch.2 4-Beacon Lights-Out 6-wide Gate + visible Distortion Tear)
  - All 18/18 Plate Obelisks + towering Fractured 19th Null-Obelisk + Prism Core Convergence Altar on 977
  - Live panorama alpha-mask compositing in Visual QA proof sheets (/tmp/qa_outer_shatter_v2_*.jpg)

Usage:
    python3 mapgen/layouts/outer_shatter.py
"""
import copy
import glob
import math
import os
import random
import sys
from collections import deque

import numpy as np
import yaml
from PIL import Image, ImageDraw

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import build as B
import craftkit as CK
import depthkit as DK
import lumenkit as LK
import passguard as PG
import puzzles
import rcompose as RC
import render as R
import rkit as K
from rkit import P1, STAMPS
import rmarshal as M
import ruin_route as RR
import postgame_sanctuaries as PS
import storylayer as SL
from terrain import NB2AUTO
import trial_overlay

TID_CITY = 55
TID_LUMEN = 60
TID_FORGE = 61

RAW_DIR = RR.RAW_DIR
SPEC_DIR = RR.SPEC_DIR
OUT_DIR = os.path.join(ROOT, 'maps_out', 'Data')

# Register 5-row Outer Shatter cliff kits
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_os')
_rw5_os = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_os')
_rw5_os['vines'] = None
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_os')
DK.extend_cliff_rows('cvS', total_rows=5, register_as='cvS5_os')


# =================================================================================================
# Shared Helpers
# =================================================================================================
def _assert_charset_exists(sprite):
    p = os.path.join(ROOT, 'graphics', 'Characters', f'{sprite}.png')
    assert os.path.exists(p), f'Missing NPC charset in graphics/Characters/: {sprite}.png'


def _warp_strip(prefix, coords, to_map, to_x, to_y, to_dir='up', se='Door enter'):
    return [{
        'type': 'warp',
        'name': f'{prefix} {idx}',
        'at': [int(x), int(y)],
        'to': {'map': int(to_map), 'x': int(to_x), 'y': int(to_y), 'dir': to_dir},
        'se': se,
    } for idx, (x, y) in enumerate(coords, 1)]


def _npc(name, sprite, at, lines, facing='down'):
    _assert_charset_exists(sprite)
    cmds = [{'text': ln} for ln in lines] if isinstance(lines, list) else [{'text': lines}]
    return {
        'type': 'event', 'name': name, 'at': [int(at[0]), int(at[1])],
        'pages': [{'graphic': {'sprite': sprite, 'dir': facing}, 'trigger': 'action', 'move': 'fixed', 'commands': cmds}],
    }


def _script_npc(name, sprite, at, script, facing='down'):
    _assert_charset_exists(sprite)
    return {
        'type': 'event', 'name': name, 'at': [int(at[0]), int(at[1])],
        'pages': [{'graphic': {'sprite': sprite, 'dir': facing}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': script}]}],
    }


def _heal_npc(name, sprite, at, intro, done_msg, facing='down'):
    rb = (
        f'pbMessage(_INTL("{intro}"))\n'
        'if pbConfirmMessage(_INTL("Rest your team and restore full HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        f'  pbMessage(_INTL("{done_msg}"))\n'
        'end'
    )
    return _script_npc(name, sprite, at, rb, facing=facing)


def _make_rmap(W, H, tid, seed, k1='rw5_os', k2='lmw5_os'):
    kdict = {1: k1, 2: k2, 3: k2, 'default': k1}
    if tid == TID_CITY:
        m = K.RMap(W, H, tid, seed=seed, water='Ocean', kit=kdict)
        m.cls[:] = 'w'
        m.auto = {
            'w': ('Ocean', 'rejuvenation'),
            'W': ('Sea deep', 'rejuvenation'),
            's': ('Sand shore_2', 'rejuvenation'),
            'u': ('Gravel Spring', 'pf'),
            'f': ('Saltmere Flags', 'pf'),
            'c': ('Saltmere Cobbles', 'pf'),
        }
    elif tid == TID_LUMEN:
        m = K.RMap(W, H, tid, seed=seed, water='Still water', kit=kdict)
        m.cls[:] = 'u'
        m.auto = {
            'w': ('Still water', 'rejuvenation'),
            'W': ('Sea deep', 'rejuvenation'),
            'u': ('Gravel Spring', 'pf'),
            'f': ('Gravel Spring', 'pf'),
        }
    else:  # TID_FORGE (61)
        m = K.RMap(W, H, tid, seed=seed, water='Magma', kit=kdict)
        m.cls[:] = 'u'
        m.auto = {
            'w': ('Magma', 'pf'),
            'u': ('Cave Pool', 'pf'),
            'f': ('Cave Pool', 'pf'),
        }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')
    m.ht[:] = 0
    return m


def _paint_inlay_rect(m, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not (0 <= x < m.W and 0 <= y < m.H) or m.cliff[y, x]:
                continue
            on_t, on_b = (y == y0), (y == y1)
            on_l, on_r = (x == x0), (x == x1)
            if not (on_t or on_b or on_l or on_r):
                continue
            k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                 'ne' if on_b and on_l else 'nw' if on_b and on_r else
                 'h' if (on_t or on_b) else 'v')
            m.L[0, y, x] = P1('lm_inlay_' + k)


def _decorate_outdoor_dense(m, W, H, seed, stamps_primary, stamps_secondary, keep_clear_fn, density=0.45):
    """Non-overlapping environmental dressing respecting elevation, cliffs, and paths."""
    rng = random.Random(seed)
    for y in range(2, H - 3):
        for x in range(2, W - 3):
            if m.ht[y, x] < 1 or m.cliff[y, x] or m.taken[y, x] or keep_clear_fn(x, y):
                continue
            if rng.random() > density:
                continue
            pick = rng.choice(stamps_primary if rng.random() < 0.56 else stamps_secondary)
            st = STAMPS[pick]
            ly = st['layers']
            sh, sw = len(ly[0]), len(ly[0][0])
            if x + sw >= W - 1 or y + sh >= H - 1:
                continue
            ok = True
            for dy in range(sh):
                for dx in range(sw):
                    xx, yy = x + dx, y + dy
                    if (m.ht[yy, xx] != m.ht[y, x] or m.cliff[yy, xx] or m.taken[yy, xx]
                            or keep_clear_fn(xx, yy) or int(m.L[1, yy, xx]) != 0 or int(m.L[2, yy, xx]) != 0):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                PS._stamp_into(m, W, H, pick, x, y, solid=True, top_rows=1 if sh >= 3 else None)


def _scatter_ground_details(m, W, H, seed, tiles, keep_clear_fn, prob=0.14):
    """Add organic walkable floor details (cracks, shards, pebbles) onto Layer 1 where L1==0."""
    rng = random.Random(seed)
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not m.taken[y, x] and not keep_clear_fn(x, y):
                if int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0 and rng.random() < prob:
                    m.L[1, y, x] = rng.choice(tiles)


def _pad_water_silhouettes(m, W, H, seed=101, ocean_stamps=('pf_seastack', 'pf_seastack2', 'hb_buoy2')):
    rng = random.Random(seed)
    for y in range(2, H - 5, 4):
        for x in range(2, W - 4, 5):
            if m.ht[y, x] != 0 or m.cliff[y, x] or m.cls[y, x] != 'w':
                continue
            if np.any(m.ht[max(0, y - 2):min(H, y + 6), max(0, x - 2):min(W, x + 5)] != 0):
                continue
            if np.any(m.cls[max(0, y - 2):min(H, y + 6), max(0, x - 2):min(W, x + 5)] == 'b'):
                continue
            if np.any(m.cls[max(0, y - 2):min(H, y + 6), max(0, x - 2):min(W, x + 5)] == 'W'):
                continue
            if rng.random() < 0.36:
                pick = rng.choice(ocean_stamps)
                st = STAMPS[pick]
                sh, sw = len(st['layers'][0]), len(st['layers'][0][0])
                if x + sw < W - 1 and y + sh < H - 1 and not np.any(m.taken[y:y + sh, x:x + sw]):
                    PS._stamp_into(m, W, H, pick, x, y, solid=True, top_rows=1 if sh >= 3 else None)


def _pg_guard(Lr, tid, events):
    PG.guard(Lr, tid, [tuple(e['at']) for e in events if e.get('type') != 'sign' and 'Brazier' not in str(e.get('name', ''))])


# =================================================================================================
# 1. MAP 970 - BREAKWATER REACH (64x48, TS 55, :BEACH, Bustling Outer Harbor Town)
# =================================================================================================
def build_970():
    W, H = 64, 48
    m = _make_rmap(W, H, TID_CITY, seed=970, k1='rw5_os', k2='lmw5_os')

    # Sculpted curved harbor island leaving clean ocean bay south (y=41..47) for moored boats & pier!
    # - Tier 1: Coastal Harbor Market Quay & Sand Beaches (x=6..55, y=19..40)
    m.ht[19:40, 7:55] = 1
    m.ht[22:38, 5:57] = np.maximum(m.ht[22:38, 5:57], 1)
    # - Tier 2: Upper Registry & Guild Cliff Terrace (x=10..54, y=4..20 -> roofs stay 100% on land!)
    m.ht[4:20, 11:53] = 2
    m.ht[6:18, 9:55] = np.maximum(m.ht[6:18, 9:55], 2)
    # - North causeway exit -> 971 Shatterglass Causeway
    m.ht[0:6, 28:37] = 2

    # Grand harbor stairs (y=19..23)
    m.stairs(29, 19, w=6, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 's' if m.ht[y, x] == 1 else 'f'
    m.paint()

    def is_stair(x, y):
        return 29 <= x <= 34 and 19 <= y <= 23

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    ocean_mask = (m.ht == 0) & ~m.cliff
    PS._paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')

    sand_v = K.V('Sand shore_2', 'rejuvenation')
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(9701)

    sand_mask = (m.ht == 1) & ~m.cliff
    for y, x in np.argwhere(sand_mask):
        if is_stair(x, y): continue
        m.L[0, y, x] = sand_v + NB2AUTO[CK.nbits(sand_mask, x, y)]

    # Lower Harbor Paved Quay (x=11..51, y=24..38)
    for y in range(24, 39):
        for x in range(11, 52):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = rng.choice(pave_t)
    # Upper Tier 2 Registry Terrace (clean marble with subtle runner, NO copy-paste lm_sun!)
    for y in range(0, 19):
        for x in range(9, 55):
            if m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]
    _paint_inlay_rect(m, 28, 7, 35, 18)

    # South Ferry Pier Wharf jutting cleanly from Tier 1 cliff-gap into open southern bay (y=38..46)
    PS._paint_bridge_v(m, 29, 34, 38, 46)
    # Pier abutment bollards flanking the cliff-to-pier junction
    PS._stamp_into(m, W, H, 'hb_posts2', 27, 38, solid=True)
    PS._stamp_into(m, W, H, 'hb_posts2', 35, 38, solid=True)
    # East Shoal Boardwalk -> 972 Tide-Vault Shoals
    PS._paint_bridge_h(m, 53, 63, 29, 33, style='fw')

    # ---- Buildings & Rich Bustling Harbor Skyline (ZERO roof overhang over ocean!) ----
    # Tier 2 West: Professor Larch's Registry Annex (gl_hall 11x13 at x=13, y=5 -> y=5..17, 100% on ht=2!)
    PS._stamp_into(m, W, H, 'gl_hall', 13, 5, solid=True, top_rows=3)
    # Tier 2 East: Outer Guild House / Healing Sanctuary (gl_pc 12x14 at x=39, y=4 -> y=4..17, 100% on ht=2!)
    PS._stamp_into(m, W, H, 'gl_pc', 39, 4, solid=True, top_rows=3)
    # Tier 2 Focal Harbor Beacon & Planters framing the upper stair vista (inside 512x384 hero viewport!)
    PS._stamp_into(m, W, H, 'pf_well', 31, 10, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 26, 13, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 37, 13, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_planter0', 25, 17, solid=True)
    PS._stamp_into(m, W, H, 'pf_planter1', 36, 17, solid=True)
    PS._stamp_into(m, W, H, 'pf_stonebench', 25, 11, solid=True)
    PS._stamp_into(m, W, H, 'pf_stonebench', 36, 11, solid=True)

    # Tier 1 Harbor Market & Fish Quay (replaces barren grey slab with rich maritime life!)
    PS._stamp_into(m, W, H, 'hb_fishstall', 18, 25, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'pf_stall0', 24, 26, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_stall1', 36, 26, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_crane', 12, 24, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'hb_tables', 19, 34, solid=True)
    PS._stamp_into(m, W, H, 'hb_crates4', 12, 34, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_barrels', 15, 36, solid=True)
    PS._stamp_into(m, W, H, 'pf_anchor', 24, 34, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'hb_wheelhouse', 42, 24, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_tower_wreck', 47, 25, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_beacon', 50, 23, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_boxes2', 41, 35, solid=True)
    PS._stamp_into(m, W, H, 'hb_banner', 27, 25, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_banner', 35, 25, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_lamp2', 27, 32, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_lamp2', 36, 32, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 38, 35, solid=True, top_rows=1)  # Base at (38, 36)

    # Ferry Wharf Bollards & Moored Cutters IN OPEN OCEAN WATER (y=45..46, south of y=40..44 cliff!)
    PS._stamp_into(m, W, H, 'hb_bollard0', 29, 45, solid=True)
    PS._stamp_into(m, W, H, 'hb_bollard1', 34, 45, solid=True)
    PS._stamp_into(m, W, H, 'hb_boat1', 25, 45, solid=True)
    PS._stamp_into(m, W, H, 'hb_boat2', 36, 45, solid=True)
    PS._stamp_into(m, W, H, 'nr_col', 28, 2, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_col', 35, 2, solid=True, top_rows=1)

    def clear_970(x, y):
        if 28 <= x <= 35 and 0 <= y <= 46: return True
        if 12 <= x <= 63 and 29 <= y <= 34: return True
        if 13 <= x <= 51 and 15 <= y <= 19: return True
        if 17 <= x <= 46 and 25 <= y <= 38: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9702,
        stamps_primary=['mn_palm_big', 'nt_pine_a', 'nt_pine_b', 'nt_pine_blue'],
        stamps_secondary=['nt_shrub0', 'nt_bush0', 'nt_bush1', 'nt_boulder'],
        keep_clear_fn=clear_970, density=0.45,
    )
    _pad_water_silhouettes(m, W, H, seed=9703)

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    E = []
    E += _warp_strip('North Causeway to Shatterglass', [(x, 0) for x in range(29, 36)], 971, 38, 45, 'up')
    E += _warp_strip('East Boardwalk to Tide-Vault Shoals', [(63, y) for y in range(29, 34)], 972, 2, 26, 'right')

    astrid_ferry_rb = (
        'pbMessage(_INTL("\\\\pf[ASTRID,neutral]Captain Astrid: Steady hull and a following wind, Champion. Breakwater Reach is our foothold in the Outer Shatter."))\n'
        'ch = pbMessage(_INTL("Where shall I steer the fast-ferry?"), [\n'
        '  _INTL("Ferrow\'s Landing Pier (Mainland)"),\n'
        '  _INTL("Hallow Strait (Archipelago)"),\n'
        '  _INTL("Stay at Breakwater Reach")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 100; $game_temp.player_new_x = 34; $game_temp.player_new_y = 46; $game_temp.player_new_direction = 8; $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door enter", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 900; $game_temp.player_new_x = 23; $game_temp.player_new_y = 47; $game_temp.player_new_direction = 6; $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append(_script_npc('Captain Astrid (Breakwater Ferry)', 'trainer_CAPTAIN_ASTRID', (31, 44), astrid_ferry_rb, 'up'))
    E.append({'type': 'warp', 'name': 'Ferry Gangplank to Ferrows Landing', 'at': [32, 46],
              'to': {'map': 100, 'x': 34, 'y': 46, 'dir': 'up'}, 'se': 'Door exit'})
    E.append(_npc('RB Professor Larch (Registry Annex)', 'LARCH', (19, 18), [
        "\\pf[LARCH,happy]Professor Larch: Welcome to the Outer Shatter Registry Annex, Champion!",
        "\\pf[LARCH,neutral]Professor Larch: Sixty-nine ancient resonance signatures have woken across Velmora and these outer islands. Fill the Living Atlas as we chart them."
    ]))
    E.append(_heal_npc(
        'Breakwater Guild Medic', 'trainer_WELL_KEEPER', (44, 18),
        "Guild Medic: Salt air bites hard past the strait. Let me patch up your Pokémon.",
        "Guild Medic: Fit for rough seas again. Stay sharp out on the Shatterglass Causeway."
    ))
    E.append({
        'type': 'event', 'name': 'Breakwater Beacon Brazier', 'at': [38, 36],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A wind-shielded maritime hearth crackles brightly beside the harbor quay."
        )}]}],
    })
    E.append(_npc('RB Broker Maren (Harbor Recon)', 'MAREN', (25, 31), [
        "Broker Maren: That splintered hull on the east reef belongs to the Unseen Quorum. Ex-Directorate black-budget auditors working off Orin's old vaults.",
        "Broker Maren: Follow the causeway north to Driftwood Bastion when you're ready."
    ]))
    E.append(_npc('Breakwater Deckhand', 'trainer_HARPOONER', (39, 31), [
        "Deckhand: East boardwalk leads straight into Tide-Vault Shoals. North stairs climb to Shatterglass Causeway."
    ]))
    E.append(RR._sign('Breakwater Reach Town Sign', [28, 37],
                      'BREAKWATER REACH - Outer Shatter Harbor · ↑ Shatterglass Causeway · → Tide-Vault Shoals'))
    E.append(RR._sign('Quorum Wreckage Plaque', [49, 27],
                      'BLOCKADE WRECKAGE - Brass plates stamped "CONTINUITY AUDIT - UNFILED PROTOCOL" lie scorched across the reef.'))
    E.append(RR._visible_item([10, 35], 'MAXREVIVE', 'Item Breakwater Max Revive'))
    E.append(RR._visible_item([49, 18], 'RARECANDY', 'Item Breakwater Rare Candy'))
    E.append(RR._hidden_item([22, 36], 'PEARLSTRING', 'Hidden Breakwater Pearl String'))

    RR._seal_cells(Lr, TID_CITY, [(38, 36), (28, 37), (49, 27)])
    _pg_guard(Lr, TID_CITY, E)
    RR._verify_map_strict(Lr, TID_CITY, E, start=(32, 43), label='970 Breakwater Reach',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(32, 43), (32, 31), (32, 21), (32, 15), (32, 1), (62, 31)])

    spec = {
        'id': 970, 'name': 'Breakwater Reach', 'parent': 900,
        'bgm': 'Route - Borderlands', 'field': 'BEACH', 'panorama': 'pf_pano_ocean_horizon',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'HealingSpot': [970, 43, 18], 'MapPosition': [0, 32, 18]},
        'biome': 'city', 'tileset': TID_CITY, 'events': E,
    }
    RR._write_spec(970, Lr, spec, '970_breakwater_reach.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 970 Breakwater Reach (64x48, TS 55, :BEACH).\n')
    return Lr


# =================================================================================================
# 2. MAP 971 - SHATTERGLASS CAUSEWAY (76x48, TS 55, :GLASS_DUNES, Organic Sea-Glass Headlands)
# =================================================================================================
def build_971():
    W, H = 76, 48
    m = _make_rmap(W, H, TID_CITY, seed=971, k1='rw5_os', k2='lmw5_os')

    # Organic sculpted headlands with TRUE open ocean channels bridged cleanly on ht=1 <-> ht=1!
    # - South Arrival Peninsula (ht=1, x=28..49, y=28..47) + curved shoulder
    m.ht[28:48, 28:50] = 1
    m.ht[31:45, 26:52] = np.maximum(m.ht[31:45, 26:52], 1)
    # - West Glass-Spire Promontory (ht=1, x=6..20, y=22..38) -> TRUE 6-tile water gap x=20..25!
    m.ht[23:37, 7:20] = 1
    m.ht[25:35, 5:21] = np.maximum(m.ht[25:35, 5:21], 1)
    # - East Tide-Bridge Island (ht=1, x=57..70, y=21..37) -> TRUE 5-tile water gap x=52..56!
    m.ht[22:36, 58:70] = 1
    m.ht[24:34, 57:71] = np.maximum(m.ht[24:34, 57:71], 1)
    # - Central High Sea-Glass Mesa (ht=2, x=22..55, y=12..28) with stepped curved shoulders
    m.ht[12:29, 24:54] = 2
    m.ht[15:27, 21:57] = np.maximum(m.ht[15:27, 21:57], 2)
    # - North Causeway Arch Neck -> 973 Driftwood Bastion (ht=2, x=32..45, y=0..13)
    m.ht[0:14, 32:46] = 2

    m.stairs(36, 28, w=6, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 's' if m.ht[y, x] == 1 else 'f'
    m.paint()

    def is_stair(x, y):
        return 36 <= x <= 41 and 28 <= y <= 32

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    ocean_mask = (m.ht == 0) & ~m.cliff
    PS._paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')

    sand_v = K.V('Sand shore_2', 'rejuvenation')
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(9711)

    sand_mask = (m.ht == 1) & ~m.cliff
    for y, x in np.argwhere(sand_mask):
        if is_stair(x, y): continue
        m.L[0, y, x] = sand_v + NB2AUTO[CK.nbits(sand_mask, x, y)]

    # Clean ht=1 <-> ht=1 timber tide-bridges spanning true ocean channels (zero cliff crashes!)
    PS._paint_bridge_h(m, 19, 27, 32, 34, style='fw')   # West ocean gap x=21..25, lands cleanly on ht=1 y=32..34!
    PS._paint_bridge_h(m, 50, 59, 31, 33, style='fw')   # East ocean gap x=52..56, lands cleanly on ht=1 y=31..33!

    for y in range(33, 48):
        for x in range(35, 43):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = rng.choice(pave_t)
    for y in range(0, 28):
        for x in range(21, 57):
            if m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]

    # Biome-Unique Centerpiece: Towering Prismatic Sea-Glass Archway & Crystal Spire Ring (NO copy-paste lm_sun!)
    PS._stamp_into(m, W, H, 'pf_lacearch', 35, 13, solid=True, top_rows=3)
    PS._stamp_into(m, W, H, 'gd_spire', 32, 16, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_spire', 43, 16, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_spire', 32, 22, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_spire', 43, 22, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_spire', 12, 26, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_spire', 62, 25, solid=True, top_rows=2)
    for sx, sy in ((27, 17), (49, 17), (27, 23), (49, 23), (9, 29), (65, 29), (33, 8), (43, 8)):
        PS._stamp_into(m, W, H, 'cv_xsea2', sx, sy, solid=True, top_rows=1)
    for sx, sy in ((25, 20), (51, 20), (15, 25), (60, 24), (31, 39), (46, 39)):
        PS._stamp_into(m, W, H, 'cv_xblue2', sx, sy, solid=True, top_rows=1)
    for cx, cy in ((33, 3), (44, 3), (33, 10), (44, 10)):
        PS._stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_ruin', 24, 15, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_ruin', 50, 15, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_ruin', 11, 24, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_ruin', 61, 23, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_stonebench', 35, 20, solid=True)
    PS._stamp_into(m, W, H, 'pf_stonebench', 40, 20, solid=True)
    PS._stamp_into(m, W, H, 'pf_beacon', 33, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_beacon', 44, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 46, 20, solid=True, top_rows=1)  # Base at (46, 21)

    def clear_971(x, y):
        if 35 <= x <= 42 and 0 <= y <= 47: return True
        if 15 <= x <= 62 and 31 <= y <= 36: return True
        if 30 <= x <= 47 and 18 <= y <= 27: return True
        if 10 <= x <= 19 and 28 <= y <= 35: return True
        if 58 <= x <= 67 and 27 <= y <= 34: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9712,
        stamps_primary=['nt_pine_blue', 'nt_pine_a', 'nt_pine_b', 'gd_shard0', 'gd_shard1'],
        stamps_secondary=['nt_shrub0', 'nt_bush0', 'nt_boulder', 'mn_palm_big'],
        keep_clear_fn=clear_971, density=0.48,
    )
    _scatter_ground_details(m, W, H, 9714, [P1('gd_crack0'), P1('gd_crack1'), P1('mn_shards')], clear_971, prob=0.16)
    _pad_water_silhouettes(m, W, H, seed=9713)

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    E = []
    E += _warp_strip('South Return to Breakwater Reach', [(x, 47) for x in range(35, 43)], 970, 32, 2, 'down')
    E += _warp_strip('North Arch to Driftwood Bastion', [(x, 0) for x in range(33, 45)], 973, 18, 53, 'up')

    E.append(_npc('Causeway Glass-Scout Caelum', 'trainer_LAMP_RUNNER', (35, 37), [
        "Caelum: Watch your footing on the sea-glass sand - light refracts off these cliffs hard enough to turn any Glass Dunes battle lethal."
    ], 'right'))
    E.append(_npc('Causeway Scout Freya', 'trainer_THORNGUARD', (42, 23), [
        "Freya: A silent woman in a midnight cloak passed beneath the glass arch heading toward Driftwood Bastion. Said she was measuring the new Champion."
    ], 'left'))
    E.append(_npc('Causeway Falconer Halcyon', 'trainer_WYRM_RIDER', (14, 31), [
        "Halcyon: Up on this west promontory you can see the whole Outer Shatter. Even Starfall Observatory's dome glints above the clouds!"
    ]))
    E.append({
        'type': 'event', 'name': 'Causeway Glass Brazier', 'at': [46, 21],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A tall sea-glass lantern warms the windy crest of the Shatterglass Causeway."
        )}]}],
    })
    E.append(RR._sign('Shatterglass Causeway Marker', [34, 43],
                      'SHATTERGLASS CAUSEWAY - ↑ Driftwood Bastion & The Prism Pavilion · ↓ Breakwater Reach'))
    E.append(RR._visible_item([12, 33], 'LIGHTCLAY', 'Item Shatterglass Light Clay'))
    E.append(RR._visible_item([64, 32], 'BOTTLECAP', 'Item Shatterglass Bottle Cap'))
    E.append(RR._hidden_item([29, 20], 'STARPIECE', 'Hidden Shatterglass Star Piece'))

    RR._seal_cells(Lr, TID_CITY, [(46, 21), (34, 43)])
    _pg_guard(Lr, TID_CITY, E)
    RR._verify_map_strict(Lr, TID_CITY, E, start=(38, 45), label='971 Shatterglass Causeway',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(38, 45), (38, 36), (38, 30), (38, 20), (38, 2), (16, 33), (61, 32)])

    spec = {
        'id': 971, 'name': 'Shatterglass Causeway', 'parent': 970,
        'bgm': 'Route - Borderlands', 'field': 'GLASS_DUNES', 'panorama': 'pano_shardfall_isles',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 32, 17]},
        'biome': 'city', 'tileset': TID_CITY, 'events': E,
    }
    RR._write_spec(971, Lr, spec, '971_shatterglass_causeway.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 971 Shatterglass Causeway (76x48, TS 55, :GLASS_DUNES).\n')
    return Lr


# =================================================================================================
# 3. MAP 972 - TIDE-VAULT SHOALS (72x52, TS 55, :WATER_SURFACE, Clean ht=1<->ht=1 Reef Archipelago)
# =================================================================================================
def build_972():
    W, H = 72, 52
    m = _make_rmap(W, H, TID_CITY, seed=972, k1='rw5_os', k2='lmw5_os')

    # Sculpted curved coral-reef archipelago (FIXES BOTH 972 CRITICAL BUGS!):
    # - West Entry Atoll (<-> 970): x=2..17, y=21..35 (ht=1)
    m.ht[22:34, 2:17] = 1
    m.ht[24:32, 2:18] = np.maximum(m.ht[24:32, 2:18], 1)
    # - Central Coral Reef Island:
    #   * Lower reef beach ring (ht=1): x=24..51, y=19..37
    #   * Upper Coral Shrine Overlook (ht=2) tucked cleanly on WEST half (x=26..39, y=18..27),
    #     leaving EAST half (x=40..49, y=19..36) at ht=1 so North Reef Bridge connects ht=1 <-> ht=1!
    m.ht[20:36, 25:50] = 1
    m.ht[22:34, 23:52] = np.maximum(m.ht[22:34, 23:52], 1)
    m.ht[18:27, 26:39] = 2
    # - East Reef Watch Atoll (ht=1): x=56..69, y=22..38
    m.ht[23:37, 57:69] = 1
    m.ht[25:35, 56:70] = np.maximum(m.ht[25:35, 56:70], 1)
    # - North Bastion Landing Atoll (<-> 973, ht=1): x=35..51, y=0..10 (south cliff y=10..14!)
    #   Add a clean bridge pier landing on ht=1 at x=41..47, y=0..11!
    m.ht[0:10, 35:51] = 1

    # South-facing stair climbing from Central Reef beach (ht=1) up onto Coral Shrine Overlook (ht=2, ends y=26)!
    m.stairs(30, 26, w=5, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 's' if m.ht[y, x] == 1 else 'f'
    m.paint()

    def is_stair(x, y):
        return 30 <= x <= 34 and 26 <= y <= 30

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    ocean_mask = (m.ht == 0) & ~m.cliff
    PS._paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')

    # Two clearly ringed Dive Trenches (surrounded by sea-stacks & buoys so they read unmistakably!)
    deep_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in [(13, 39, 20, 45), (42, 40, 49, 46)]:
        deep_mask[y0:y1 + 1, x0:x1 + 1] = True
    deep_mask &= ocean_mask
    PS._paint_water_mask(m, deep_mask, auto_name='Sea deep', cls_char='W')

    sand_v = K.V('Sand shore_2', 'rejuvenation')
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    sand_mask = (m.ht == 1) & ~m.cliff
    for y, x in np.argwhere(sand_mask):
        if is_stair(x, y): continue
        m.L[0, y, x] = sand_v + NB2AUTO[CK.nbits(sand_mask, x, y)]
    for y in range(18, 27):
        for x in range(26, 39):
            if m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]

    # Clean ht=1 <-> ht=1 timber reef boardwalks (ZERO shrine collision, ZERO elevation mismatch!)
    PS._paint_bridge_h(m, 0, 4, 25, 28, style='fw')
    PS._paint_bridge_h(m, 16, 25, 26, 29, style='fw')
    PS._paint_bridge_h(m, 50, 58, 28, 31, style='fw')
    # North Reef Bridge: runs cleanly at x=42..46 from Central East Reef (ht=1, y=21) -> North Islet (ht=1, y=9)
    PS._paint_bridge_v(m, 42, 46, 9, 21)
    PS._stamp_into(m, W, H, 'hb_posts2', 40, 9, solid=True)
    PS._stamp_into(m, W, H, 'hb_posts2', 47, 9, solid=True)

    # Biome-Unique Centerpiece: Coral Sea-Shrine Overlook + Giant Sea-Arches + Reef Wave Formations (NO lm_sun!)
    PS._stamp_into(m, W, H, 'pf_shrine', 31, 19, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xsea2', 28, 20, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xsea2', 35, 20, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xblue2', 28, 23, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xblue2', 35, 23, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_whalebone', 47, 23, solid=True)
    PS._stamp_into(m, W, H, 'pf_seaarch', 18, 12, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'pf_seaarch', 53, 12, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gd_wave', 11, 39, solid=True, top_rows=1)    # Visual ring around West Dive Trench
    PS._stamp_into(m, W, H, 'gd_wave', 43, 39, solid=True, top_rows=1)    # Matching visual ring around East Dive Trench
    PS._stamp_into(m, W, H, 'hb_buoy2', 21, 41, solid=True)
    PS._stamp_into(m, W, H, 'hb_buoy2', 41, 42, solid=True)
    PS._stamp_into(m, W, H, 'pf_seastack2', 50, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_boat3', 59, 39, solid=True)  # Moored in open south water!
    PS._stamp_into(m, W, H, 'pf_anchor', 62, 26, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'hb_barrels', 60, 32, solid=True)
    PS._stamp_into(m, W, H, 'fw_brazier', 10, 23, solid=True, top_rows=1)  # Base at (10, 24)

    def clear_972(x, y):
        if 0 <= x <= 64 and 25 <= y <= 34: return True
        if 40 <= x <= 48 and 0 <= y <= 34: return True
        if 29 <= x <= 36 and 20 <= y <= 33: return True
        if 57 <= x <= 66 and 26 <= y <= 35: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9722,
        stamps_primary=['mn_palm_big', 'nt_pine_blue', 'nt_pine_a', 'cv_xsea2'],
        stamps_secondary=['nt_shrub0', 'nt_bush1', 'nt_boulder', 'pf_whalebone'],
        keep_clear_fn=clear_972, density=0.45,
    )
    _pad_water_silhouettes(m, W, H, seed=9723)

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    E = []
    E += _warp_strip('West Pier to Breakwater Reach', [(0, y) for y in range(25, 29)], 970, 61, 31, 'left')
    E += _warp_strip('North Shoal to Driftwood Bastion', [(x, 0) for x in range(36, 50)], 973, 53, 53, 'up')

    E.append(_npc('Reef Angler Ahab', 'trainer_HARPOONER', (21, 26), [
        "Ahab: Deep Dive trenches south of the boardwalk drop straight to Hallow Strait's seabed! Look for the wave rings and buoys."
    ]))
    E.append(_npc('Tidal Diver Ondine', 'trainer_ISENMAR_TRENCHER', (41, 32), [
        "Ondine: Quorum hydro-scouts dropped siphon buoys around the coral overlook. Envoy Kellen's cutter was anchored east of here an hour ago."
    ]))
    E.append({
        'type': 'event', 'name': 'Shoal Camp Brazier', 'at': [10, 24],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A salt-encrusted tide lantern burns dry and warm on the west coral atoll."
        )}]}],
    })
    E.append(RR._sign('Coral Shrine Tablet', [32, 21],
                      'TIDE-VAULT SANCTUARY - "Where warm shoal meets cold trench, the sea remembers every wing that crossed it."'))
    E.append(RR._visible_item([64, 30], 'MYSTICWATER', 'Item Shoals Mystic Water'))
    E.append(RR._visible_item([37, 33], 'BIGPEARL', 'Item Shoals Big Pearl'))
    E.append(RR._hidden_item([58, 25], 'WATERSTONE', 'Hidden Shoals Water Stone'))

    RR._seal_cells(Lr, TID_CITY, [(10, 24), (32, 21)])
    _pg_guard(Lr, TID_CITY, E)
    RR._verify_map_strict(Lr, TID_CITY, E, start=(2, 26), label='972 Tide-Vault Shoals',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(2, 26), (20, 27), (32, 28), (32, 23), (44, 15), (44, 2), (60, 30)])

    spec = {
        'id': 972, 'name': 'Tide-Vault Shoals', 'parent': 970,
        'bgm': 'Route - Borderlands', 'field': 'WATER_SURFACE', 'panorama': 'pf_pano_ocean_horizon',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 33, 18]},
        'biome': 'city', 'tileset': TID_CITY, 'events': E,
    }
    RR._write_spec(972, Lr, spec, '972_tide_vault_shoals.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 972 Tide-Vault Shoals (72x52, TS 55, :WATER_SURFACE).\n')
    return Lr


# =================================================================================================
# 4. MAP 973 - DRIFTWOOD BASTION (72x56, TS 55, :CITY, Grand Outer Hub & Prism Pavilion!)
# =================================================================================================
def build_973():
    W, H = 72, 56
    m = _make_rmap(W, H, TID_CITY, seed=973, k1='lmw5_os', k2='lmw5_os')

    # FIXES ALL 973 CRITICAL BUGS:
    # - South rim raised to y=49 so FULL 5-row south cliff (y=49..53) + ocean (y=54..55) render cleanly!
    # - Tier 2 south lip pulled north to y=22 (cliff y=22..26), leaving y=27..48 open so gl_pc (y=30..43)
    #   and gl_mart (y=32..37) sit 4+ tiles clear of the Tier-2 cliff foot!
    m.ht[22:49, 6:66] = 1
    m.ht[48:56, 15:23] = 1   # SW stone causeway -> 971
    m.ht[48:56, 50:58] = 1   # SE stone causeway -> 972
    m.ht[34:41, 0:7] = 1     # West Basalt Gate -> 974
    m.ht[3:22, 11:61] = 2    # Tier 2 Monumental Prism Pavilion Citadel
    m.ht[0:4, 32:40] = 2     # North Arch -> 975 Starfall Observatory

    m.stairs(33, 21, w=6, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 'f'
    m.paint()

    def is_stair(x, y):
        return 33 <= x <= 38 and 21 <= y <= 25

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    ocean_mask = (m.ht == 0) & ~m.cliff
    PS._paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')

    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(9731)

    # Clean dressed stone promenade on Tier 1 (NO muddy brown dirt borders!) + white-gold marble Tier 2!
    for y in range(22, 56):
        for x in range(0, 66):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = rng.choice(pave_t)
    for y in range(0, 22):
        for x in range(11, 61):
            if m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]
    _paint_inlay_rect(m, 26, 28, 45, 41)
    _paint_inlay_rect(m, 30, 14, 41, 20)

    # ---- Tall 1:2:3 Staggered Skyline (ZERO cliff overlaps!) ----
    # Tier 2 Hero Focal Citadel: THE PRISM PAVILION (gl_gym 9x17 at x=21, y=3 -> y=3..19 + gl_hall 11x13 at x=42, y=6 -> y=6..18!)
    PS._stamp_into(m, W, H, 'gl_gym', 21, 3, solid=True, top_rows=4)
    PS._stamp_into(m, W, H, 'gl_hall', 42, 6, solid=True, top_rows=3)
    PS._stamp_into(m, W, H, 'lm_statue', 31, 14, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_statue', 39, 14, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 31, 18, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 40, 18, solid=True, top_rows=1)

    # Tier 1 West: Grand Outer Pokémon Center (gl_pc 12x14 at x=8, y=29 -> 3 tiles south of cliff y=22..26!)
    PS._stamp_into(m, W, H, 'gl_pc', 8, 29, solid=True, top_rows=3)
    # Tier 1 East: Battle Supply Mart & Mint Exchange (gl_mart 7x6 at x=53, y=30 -> 4 tiles south of cliff!)
    PS._stamp_into(m, W, H, 'gl_mart', 53, 30, solid=True, top_rows=2)
    # Rich Grand Promenade Plaza Centerpiece: lm_fountain (6x5) + Market Stalls + Kiosks + Planters + Benches!
    PS._stamp_into(m, W, H, 'lm_fountain', 33, 31, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_stall_a', 23, 29, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_stall_b', 46, 29, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_kiosk', 23, 37, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_stall_c', 46, 37, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_planter3', 28, 30, solid=True)
    PS._stamp_into(m, W, H, 'lm_planter3', 41, 30, solid=True)
    PS._stamp_into(m, W, H, 'lm_bench', 29, 36, solid=True)
    PS._stamp_into(m, W, H, 'lm_bench', 41, 36, solid=True)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 28, 34, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bannerlamp', 43, 34, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_topiary', 31, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_topiary', 40, 41, solid=True, top_rows=1)
    # Foreground Civic Houses (y=41..47, well above y=49 south cliff!)
    PS._stamp_into(m, W, H, 'gl_flat1', 24, 41, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'gl_flat2', 42, 41, solid=True, top_rows=2)
    for cx, cy in ((32, 1), (39, 1), (15, 49), (22, 49), (50, 49), (57, 49)):
        PS._stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)

    def clear_973(x, y):
        if 31 <= x <= 40 and 0 <= y <= 48: return True
        if 0 <= x <= 62 and 36 <= y <= 41: return True
        if 15 <= x <= 57 and 44 <= y <= 55: return True
        if 14 <= x <= 57 and 17 <= y <= 21: return True
        if 20 <= x <= 51 and 27 <= y <= 41: return True
        if 10 <= x <= 22 and 42 <= y <= 55: return True
        if 50 <= x <= 60 and 35 <= y <= 55: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9732,
        stamps_primary=['nt_pine_blue', 'nt_pine_a', 'nt_pine_b', 'lm_tree'],
        stamps_secondary=['nt_shrub0', 'nt_bush0', 'lm_topiary', 'lm_planter'],
        keep_clear_fn=clear_973, density=0.45,
    )
    _pad_water_silhouettes(m, W, H, seed=9733)

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    E = []
    E += _warp_strip('SW Gate to Shatterglass Causeway', [(x, 55) for x in range(16, 22)], 971, 38, 2, 'down')
    E += _warp_strip('SE Gate to Tide-Vault Shoals', [(x, 55) for x in range(51, 57)], 972, 44, 2, 'down')
    E += _warp_strip('West Basalt Gate to Ashen Atoll', [(0, y) for y in range(34, 41)], 974, 75, 26, 'left')
    E += _warp_strip('North Arch to Starfall Observatory', [(x, 0) for x in range(33, 39)], 975, 36, 53, 'up')

    pavilion_desk_rb = (
        'if defined?(pf_spire_desk)\n'
        '  pf_spire_desk do\n'
        '    pbMessage(_INTL("Pavilion Steward: The Prism Pavilion shares the Concordance Spire\'s circuit ledger. Step in whenever the Festival is complete!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Pavilion Steward: Welcome to the Prism Pavilion! Battle streaks and Sovereign Rush circuits are recorded here."))\n'
        'end'
    )
    E.append(_script_npc('Prism Pavilion Desk Steward', 'trainer_CANTOR', (25, 20), pavilion_desk_rb, 'down'))
    E.append(_npc('RB Pavilion Director Tove', 'TOVE', (47, 19), [
        "Mentor Tove: Good to see you standing tall in Driftwood Bastion, Champion. The Prism Pavilion is where Velmora's finest test their mettle.",
        "Mentor Tove: Beat thirty-five challengers and Wardens, and I'll step onto the floor myself for the thirty-sixth."
    ]))
    E.append(_heal_npc(
        'Bastion Guild Healer', 'trainer_LANTERN_ACOLYTE', (14, 43),
        "Bastion Healer: Welcome to Driftwood Bastion! Let me restore your team before you head west to Ashen Atoll or north to Starfall.",
        "Bastion Healer: Fully restored. The whole Outer Shatter is rooting for you!"
    ))
    bastion_mart_rb = (
        'pbMessage(_INTL("Bastion Quartermaster: Competitive provisions for Outer Shatter Champions!"))\n'
        'pbPokemonMart([\n'
        '  :FULLRESTORE, :MAXPOTION, :MAXREVIVE, :MAXELIXIR, :ULTRABALL, :DUSKBALL, :QUICKBALL,\n'
        '  :RARECANDY, :BOTTLECAP, :ABILITYCAPSULE, :CHOICEBAND, :CHOICESPECS, :CHOICESCARF, :FOCUSSASH, :HEAVYDUTYBOOTS\n'
        '])'
    )
    E.append(_script_npc('Bastion Quartermaster', 'trainer_MOON_BROKER', (56, 36), bastion_mart_rb, 'down'))
    E.append(_npc('Bastion Move Scholar', 'trainer_LANTERN_ACOLYTE', (36, 38), [
        "Move Scholar: Driftwood Bastion's archives hold battle records from every Kingdom. West lies volcanic Ashen Atoll; north climbs to Starfall Observatory."
    ]))
    E.append(RR._sign('Driftwood Bastion Town Sign', [31, 45],
                      'DRIFTWOOD BASTION - Outer Shatter Capital · ↑ Starfall Observatory · ← Ashen Atoll · ↙ Shatterglass · ↘ Tide-Vault'))
    E.append(RR._sign('Prism Pavilion Plaque', [29, 20],
                      'THE PRISM PAVILION - Grand Outer Battle Facility (Linked to Concordance Spire BP Ledger)'))
    E.append(RR._visible_item([15, 20], 'PPMAX', 'Item Bastion PP Max'))
    E.append(RR._visible_item([56, 20], 'GOLDBOTTLECAP', 'Item Bastion Gold Bottle Cap'))
    E.append(RR._hidden_item([36, 36], 'RARECANDY', 'Hidden Bastion Rare Candy'))

    RR._seal_cells(Lr, TID_CITY, [(31, 45), (29, 20)])
    _pg_guard(Lr, TID_CITY, E)
    RR._verify_map_strict(Lr, TID_CITY, E, start=(18, 53), label='973 Driftwood Bastion',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(18, 53), (53, 53), (36, 46), (36, 39), (36, 23), (36, 17), (36, 2), (2, 37)])

    spec = {
        'id': 973, 'name': 'Driftwood Bastion', 'parent': 970,
        'bgm': 'Town - Crownhaven', 'field': 'CITY', 'panorama': 'pano_crownhaven_horizon',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'HealingSpot': [973, 14, 44], 'MapPosition': [0, 32, 16]},
        'biome': 'city', 'tileset': TID_CITY, 'events': E,
    }
    RR._write_spec(973, Lr, spec, '973_driftwood_bastion.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 973 Driftwood Bastion (72x56, TS 55, :CITY).\n')
    return Lr


# =================================================================================================
# 5. MAP 974 - ASHEN ATOLL (78x52, TS 61, :VOLCANIC, Geothermal Caldera + 3-Valve Puzzle)
# =================================================================================================
def build_974():
    W, H = 78, 52
    m = _make_rmap(W, H, TID_FORGE, seed=974, k1='cvZ5_os', k2='cvZ5_os')

    # FIXES ALL 974 STRUCTURAL BUGS:
    # - South rim raised to y=45 (leaving full 5-row basalt cliff y=45..49 + magma y=50..51!)
    # - Sculpted continuous basalt causeway spine (x=36..41, y=21..35) at ht=1 -> ZERO cliff stubs
    #   and ZERO stair overwrite!
    m.ht[17:38, 53:78] = 1     # East Arrival Shelf (<-> 973)
    m.ht[33:45, 13:62] = 1     # South Geothermal Vent Basin
    m.ht[13:38, 6:25] = 1      # West Basalt Shelf (Thermal Shrine)
    m.ht[21:35, 36:42] = 1     # Continuous basalt causeway spine to central stair foot!
    m.ht[4:22, 26:52] = 2      # Central-North Obsidian Bridgehead (Falk #14 + Vault Blast-Door)
    m.ht[0:6, 35:43] = 2

    m.stairs(36, 21, w=6, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 'f'
    m.paint()

    def is_stair(x, y):
        return 36 <= x <= 41 and 21 <= y <= 25

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    magma_t = K.V('Magma', 'pf')
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 0 and not m.cliff[y, x]:
                m.L[0, y, x] = magma_t
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
                m.cls[y, x] = 'w'

    # Value-separated volcanic stone: charcoal obsidian on Tier 1, dressed slate on Tier 2, iron grate over causeway
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
            elif m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = P1('T_f%d' % ((x * 5 + y * 3) % 4))

    grate = P1('lm_grate')
    for y in range(26, 34):
        for x in range(37, 41):
            m.L[0, y, x] = grate
    # Bridge abutment piers framing the causeway cleanly!
    for px, py in ((36, 27), (41, 27), (36, 32), (41, 32)):
        PS._stamp_into(m, W, H, 'nr_col', px, py, solid=True, top_rows=1)

    # Biome-Unique Centerpiece: Industrial Quorum Geothermal Forge & Magma Conduit Ring (NO lm_sun!)
    PS._stamp_into(m, W, H, 'pf_minemouth', 37, 5, solid=True, top_rows=2)  # North Vault Blast Portal arch!
    PS._stamp_into(m, W, H, 'cv_pump', 31, 11, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_pump', 45, 11, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_gen', 31, 15, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_gen', 45, 15, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_steam0', 34, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_steam1', 43, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_ban_ash', 34, 16, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_ban_ash', 43, 16, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_col', 28, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_col', 48, 12, solid=True, top_rows=1)
    # Central Geothermal Crucible & Anvil Hearth (tight 512x384 viewport focal hook, keeping (38, 13) clear!)
    for hy in range(11, 15):
        for hx in range(36, 41):
            m.L[0, hy, hx] = grate
    PS._stamp_into(m, W, H, 'lm_cradle_plate', 38, 10, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 36, 11, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 40, 11, solid=True, top_rows=1)

    # Richly populate South Basin, East Shelf & West Thermal Shelf (eliminating barren black slabs!)
    PS._stamp_into(m, W, H, 'wr_wartent', 60, 19, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'wr_supply', 67, 21, solid=True)
    PS._stamp_into(m, W, H, 'wr_tower_wreck', 55, 18, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_treb_broken', 26, 35, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_pump', 46, 36, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_steam0', 49, 36, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_steam1', 21, 36, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_ban_ash', 35, 35, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_ban_ash', 42, 35, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'pf_shrine', 11, 16, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_cradle_cold', 15, 17, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'wr_supply', 9, 26, solid=True)
    for bx, by in ((59, 23), (32, 39), (45, 39), (14, 19), (35, 18), (42, 18)):
        PS._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)

    def clear_974(x, y):
        if 35 <= x <= 42 and 0 <= y <= 43: return True
        if 53 <= x <= 77 and 24 <= y <= 32: return True
        if 12 <= x <= 60 and 38 <= y <= 43: return True
        if 10 <= x <= 22 and 18 <= y <= 41: return True
        if 32 <= x <= 46 and 9 <= y <= 20: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9742,
        stamps_primary=['ak_rock2', 'nt_deadtree', 'lm_steam0', 'lm_steam1'],
        stamps_secondary=['ak_boulder', 'ak_fern', 'nt_boulder'],
        keep_clear_fn=clear_974, density=0.45,
    )
    _scatter_ground_details(m, W, H, 9744, [P1('gd_crack0'), P1('gd_crack1'), P1('fw_crack0')], clear_974, prob=0.18)

    Lr = RC.resolve(m.L, TID_FORGE)
    RR._fix_autotiles_single_layer(Lr)

    E = []
    E += _warp_strip('East Gate to Driftwood Bastion', [(77, y) for y in range(23, 37)], 973, 2, 37, 'right')
    E += _warp_strip('North Blast-Door to Unfiled Vault', [(x, 0) for x in range(36, 42)], 976, 32, 61, 'up')

    def _valve_ev(idx, label, at):
        rb = (
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            'v = (st[:os_valves] ||= [false, false, false])\n'
            f'if v[{idx}]\n'
            f'  pbMessage(_INTL("{label} is already vented. Pressure is dropping along the Vault blast-door."))\n'
            'else\n'
            '  pbSEPlay("Anim/Switch", 85, 95) rescue nil\n'
            '  $game_screen.start_shake(4, 5, 14) rescue nil\n'
            f'  v[{idx}] = true\n'
            '  pbSetSelfSwitch(@event_id, "A", true)\n'
            '  done = v.count(true)\n'
            '  if done >= 3\n'
            '    $game_map.events.each { |eid, ev| $game_self_switches[[974, eid, "A"]] = true if ev.name.to_s.start_with?("Atoll Steam Gate") }\n'
            '    $game_map.need_refresh = true\n'
            '    pbSEPlay("Mining reveal full", 90, 100) rescue nil\n'
            '    pbMessage(_INTL("All three geothermal valves vented! The steam lock on the Unfiled Vault blast-door collapses!"))\n'
            '  else\n'
            f'    pbMessage(_INTL("{label} vented! (" + done.to_s + "/3 geothermal valves released.)"))\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event', 'name': f'Atoll Valve {idx + 1}', 'at': [int(at[0]), int(at[1])],
            'pages': [
                {'graphic': {'sprite': 'pf_road_lantern_off', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': rb}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_road_lantern_lit', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'step_anime': True, 'commands': [{'script': rb}]},
            ],
        }

    E.append(_valve_ev(0, 'East Caldera Valve', (64, 31)))
    E.append(_valve_ev(1, 'South Vent Valve', (39, 41)))
    E.append(_valve_ev(2, 'West Thermal Valve', (14, 24)))

    for idx in range(6):
        E.append({
            'type': 'event', 'name': f'Atoll Steam Gate {idx + 1}', 'at': [36 + idx, 3],
            'pages': [
                {'graphic': {'sprite': 'pf_road_gate_stone', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'text': 'Superheated basalt locks bar the Unfiled Vault blast-door. Vent all three geothermal valves across Ashen Atoll to release it.'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': []},
            ],
        })
    Lr[1, 3, 35] = 22717; Lr[1, 3, 42] = 22717

    E.append(_npc('Atoll Engineer Calder', 'trainer_FOREMAN', (56, 28), [
        "Calder: Quorum demolition crews locked the north blast-door behind three geothermal valves - East shelf, South basin, and West thermal shrine."
    ]))
    E.append(_npc('Atoll Ace Ignis', 'trainer_ASHKAAR_EMBER_RIDER', (24, 40), [
        "Ignis: Arch-Auditor Falk stood right atop that central obsidian bridge ten minutes ago, calm as a bank clerk while lava boiled beneath him."
    ]))
    E.append({
        'type': 'event', 'name': 'Atoll Obsidian Brazier', 'at': [59, 24],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A sheltered iron brazier steadies the air at the eastern entrance of Ashen Atoll."
        )}]}],
    })
    E.append(RR._sign('Ashen Atoll Signpost', [70, 25],
                      'ASHEN ATOLL - Geothermal Caldera · ↑ The Unfiled Vault (Vent 3 Valves) · → Driftwood Bastion'))
    E.append(RR._sign('Thermal Shrine Tablet', [12, 18],
                      'CALDERA THERMAL SHRINE - "Beads of ancient envy and steam-forged iron slumber beneath the black sand."'))
    E.append(RR._visible_item([16, 40], 'CHARCOAL', 'Item Atoll Charcoal'))
    E.append(RR._visible_item([46, 10], 'ABILITYPATCH', 'Item Atoll Ability Patch'))
    E.append(RR._hidden_item([30, 10], 'FIRESTONE', 'Hidden Atoll Fire Stone'))

    RR._seal_cells(Lr, TID_FORGE, [(59, 24), (70, 25), (12, 18)])
    _pg_guard(Lr, TID_FORGE, E)
    E_pre = [e for e in E if e['at'][1] > 2]
    RR._verify_map_strict(Lr, TID_FORGE, E_pre, start=(74, 26), label='974 Ashen Atoll',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(74, 26), (64, 32), (39, 40), (14, 25), (38, 30), (38, 13), (38, 8)])

    spec = {
        'id': 974, 'name': 'Ashen Atoll', 'parent': 973,
        'bgm': 'Route - Ashkaar', 'field': 'VOLCANIC', 'panorama': 'pf_pano_volcanic_caldera',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 31, 16]},
        'biome': 'city', 'tileset': TID_FORGE, 'events': E,
    }
    RR._write_spec(974, Lr, spec, '974_ashen_atoll.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 974 Ashen Atoll (78x52, TS 61, :VOLCANIC).\n')
    return Lr


# =================================================================================================
# 6. MAP 975 - STARFALL OBSERVATORY (72x56, TS 60, :STARLIGHT, True Sculpted Cliff Wings + Astrolabe!)
# =================================================================================================
def build_975():
    W, H = 72, 56
    m = _make_rmap(W, H, TID_LUMEN, seed=975, k1='cvZ5_os', k2='lmw5_os')

    # FIXES ALL 975 CRITICAL BUGS:
    # - West & East wing stone causeways placed directly in m.ht BEFORE plan_cliffs(rows=5)
    #   so they get genuine 5-row sculpted dark-marble cliff underbellies (ZERO floating sticky-notes!)
    m.ht[37:56, 22:51] = 1     # South Ascent Terrace (<-> 973)
    m.ht[31:38, 30:43] = 1     # Central Stair Landing
    m.ht[19:37, 6:21] = 1      # West Lens Observatory Wing
    m.ht[34:41, 15:24] = 1     # Sculpted West Wing Causeway (real 5-row cliff underbelly!)
    m.ht[19:37, 52:67] = 1     # East Lens Observatory Wing
    m.ht[34:41, 49:58] = 1     # Sculpted East Wing Causeway (real 5-row cliff underbelly!)
    m.ht[9:32, 22:51] = 2      # Grand Central Astrolabe Summit
    m.ht[0:10, 32:41] = 2      # North Sky-Bridge -> 977 The Nineteenth Dais

    m.stairs(33, 31, w=6, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 'f'
    m.paint()

    def is_stair(x, y):
        return 33 <= x <= 38 and 31 <= y <= 35

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Transparent sky abyss on ht==0 -> live pf_pano_cloudsea shows through!
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 0 and not m.cliff[y, x]:
                m.L[0, y, x] = 0; m.L[1, y, x] = 0; m.L[2, y, x] = 0; m.cls[y, x] = ' '

    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
            elif m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]

    # Biome-Unique Centerpiece: Astronomical Astrolabe Orrery (lm_clock + twin mn_mirror + lm_cradle_plate + lm_mast - NO lm_core, NO lm_sun!)
    _paint_inlay_rect(m, 26, 12, 46, 28)
    _paint_inlay_rect(m, 30, 16, 42, 24)
    for ay in range(18, 22):
        for ax in range(34, 39):
            m.L[0, ay, ax] = P1('lm_grate')
    PS._stamp_into(m, W, H, 'lm_clock', 36, 17, solid=True, top_rows=1)         # Central Celestial Astrolabe Spire!
    PS._stamp_into(m, W, H, 'mn_mirror', 34, 18, solid=True, top_rows=1)        # West Meridian Mirror
    PS._stamp_into(m, W, H, 'mn_mirror', 38, 18, solid=True, top_rows=1)        # East Meridian Mirror
    PS._stamp_into(m, W, H, 'lm_cradle_plate', 36, 20, solid=True, top_rows=1)  # Brass Star-Chart Pedestal
    PS._stamp_into(m, W, H, 'lm_mast', 27, 13, solid=True, top_rows=2)          # West Celestial Telescope Mast (2x5)
    PS._stamp_into(m, W, H, 'lm_mast', 44, 13, solid=True, top_rows=2)          # East Celestial Telescope Mast (2x5)
    PS._stamp_into(m, W, H, 'lm_pylon', 27, 23, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_pylon', 44, 23, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'mn_oculus', 31, 18, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'mn_oculus', 40, 18, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 31, 22, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 41, 22, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 31, 6, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 40, 6, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_col', 32, 1, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'nr_col', 39, 1, solid=True, top_rows=1)

    # Rich Observatory Wings (disciplined blue/brass astronomical palette)
    for wx in (9, 55):
        PS._stamp_into(m, W, H, 'lm_pylon', wx, 21, solid=True, top_rows=2)
        PS._stamp_into(m, W, H, 'lm_monitors', wx + 4, 21, solid=True, top_rows=1)
        PS._stamp_into(m, W, H, 'mn_mirror', wx + 1, 28, solid=True, top_rows=1)
        PS._stamp_into(m, W, H, 'lm_arclamp', wx + 6, 28, solid=True, top_rows=1)
        PS._stamp_into(m, W, H, 'cv_xblue2', wx + 8, 22, solid=True, top_rows=1)

    # Disciplined Symmetrical Starlight Colonnade on South Ascent Terrace (ZERO multicolor confetti!)
    _paint_inlay_rect(m, 27, 40, 45, 52)
    for cx, cy in ((24, 41), (48, 41), (24, 47), (48, 47), (24, 52), (48, 52)):
        PS._stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)
    for sx, sy in ((26, 40), (46, 40), (26, 47), (46, 47)):
        PS._stamp_into(m, W, H, 'lm_arclamp', sx, sy, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 29, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 43, 41, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_bench', 29, 48, solid=True)
    PS._stamp_into(m, W, H, 'lm_bench', 42, 48, solid=True)
    PS._stamp_into(m, W, H, 'cv_xblue2', 28, 44, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xblue2', 44, 44, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 42, 44, solid=True, top_rows=1)  # Base at (42, 45)

    def clear_975(x, y):
        if y >= 38: return True   # Keep South Ascent Terrace crisp & architectural (no random scatter!)
        if 32 <= x <= 40 and 0 <= y <= 55: return True
        if 15 <= x <= 57 and 35 <= y <= 41: return True
        if 11 <= x <= 19 and 24 <= y <= 36: return True
        if 53 <= x <= 62 and 24 <= y <= 36: return True
        if 28 <= x <= 45 and 12 <= y <= 31: return True
        return False

    _decorate_outdoor_dense(
        m, W, H, 9752,
        stamps_primary=['cv_xblue2', 'nr_col'],
        stamps_secondary=['cv_xblue2', 'lm_arclamp'],
        keep_clear_fn=clear_975, density=0.18,
    )
    _scatter_ground_details(m, W, H, 9754, [P1('gd_crack0'), P1('mn_shards')], clear_975, prob=0.10)

    Lr = RC.resolve(m.L, TID_LUMEN)
    RR._fix_autotiles_single_layer(Lr)
    # REVIEW 24 #4: Block all empty sky-abyss cells with TS60 transparent impassable tile 505 (0 walkable void!)
    abyss_mask = (m.ht == 0) & (~m.cliff)
    Lr[1][abyss_mask] = 505

    E = []
    E += _warp_strip('South Stair to Driftwood Bastion', [(x, 55) for x in range(33, 39)], 973, 36, 2, 'down')
    E += _warp_strip('North Sky-Bridge to Nineteenth Dais', [(x, 0) for x in range(33, 39)], 977, 26, 48, 'up')

    def _lens_ev(idx, label, at):
        rb = (
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            'ls = (st[:os_lenses] ||= [false, false, false])\n'
            f'if ls[{idx}]\n'
            f'  pbMessage(_INTL("{label} is locked onto the central astrolabe, beaming pure starlight."))\n'
            'else\n'
            '  pbSEPlay("Anim/Silverwind", 85, 115) rescue nil\n'
            '  $game_screen.start_flash(Color.new(210, 230, 255, 150), 14) rescue nil\n'
            f'  ls[{idx}] = true\n'
            '  pbSetSelfSwitch(@event_id, "A", true)\n'
            '  done = ls.count(true)\n'
            '  if done >= 3\n'
            '    $game_map.events.each { |eid, ev| $game_self_switches[[975, eid, "A"]] = true if ev.name.to_s.start_with?("Starfall Bridge Gate") }\n'
            '    $game_map.need_refresh = true\n'
            '    pbSEPlay("Mining reveal full", 90, 110) rescue nil\n'
            '    pbMessage(_INTL("All three celestial lenses converge! The starlight seal across the Sky-Bridge to The Nineteenth Dais parts!"))\n'
            '  else\n'
            f'    pbMessage(_INTL("You align {label} toward the astrolabe ring (" + done.to_s + "/3 starlight lenses aligned)."))\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event', 'name': f'Starfall Lens {idx + 1}', 'at': [int(at[0]), int(at[1])],
            'pages': [
                {'graphic': {'sprite': 'pf_road_lantern_off', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': rb}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_road_lantern_lit', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'step_anime': True, 'commands': [{'script': rb}]},
            ],
        }

    E.append(_lens_ev(0, 'the West Meridian Lens', (14, 26)))
    E.append(_lens_ev(1, 'the East Zenith Lens', (58, 26)))
    E.append(_lens_ev(2, 'the Apex Astrolabe Lens', (36, 14)))

    for i, gx in enumerate(range(33, 39)):
        E.append({
            'type': 'event', 'name': f'Starfall Bridge Gate {i + 1}', 'at': [gx, 3],
            'pages': [
                {'graphic': {'sprite': 'pf_road_gate_blue_shut', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'text': 'A shimmering starlight barrier holds the Sky-Bridge. Align all three Observatory lenses toward the central astrolabe.'}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_road_gate_blue_open', 'dir': 'down'},
                 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': []},
            ],
        })
    Lr[1, 3, 32] = 22717; Lr[1, 3, 39] = 22717

    E.append(_npc('Observatory Scholar Kepler', 'trainer_LANTERN_ACOLYTE', (31, 45), [
        "Dr. Kepler: Three celestial lenses sit on the west wing, east wing, and summit astrolabe. Align all three to unlock the Sky-Bridge north to The Nineteenth Dais."
    ]))
    E.append(_npc('Starlight Ace Orion', 'trainer_WYRM_RIDER', (39, 25), [
        "Orion: Space, time, and paradox rifts all bend over this astrolabe. Envoy Mireya waited right here beneath the stars."
    ]))
    E.append({
        'type': 'event', 'name': 'Observatory Hearth Brazier', 'at': [42, 45],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A silver-flamed observatory brazier wards off the high-altitude chill."
        )}]}],
    })
    E.append(RR._sign('Starfall Observatory Plaque', [31, 50],
                      'STARFALL OBSERVATORY - ↑ The Nineteenth Dais (Align 3 Starlight Lenses) · ↓ Driftwood Bastion'))
    E.append(RR._visible_item([14, 31], 'STARPIECE', 'Item Starfall Star Piece'))
    E.append(RR._visible_item([58, 31], 'MOONSTONE', 'Item Starfall Moon Stone'))
    E.append(RR._hidden_item([36, 26], 'COMETSHARD', 'Hidden Starfall Comet Shard'))

    RR._seal_cells(Lr, TID_LUMEN, [(42, 45), (31, 50)])
    _pg_guard(Lr, TID_LUMEN, E)
    E_pre = [e for e in E if e['at'][1] > 2]
    Lr_chk = Lr.copy(); Lr_chk[0][Lr_chk[0] == 0] = P1('lm_deep0')
    RR._verify_map_strict(Lr_chk, TID_LUMEN, E_pre, start=(36, 53), label='975 Starfall Observatory',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(36, 53), (36, 43), (14, 28), (58, 28), (36, 33), (36, 24), (36, 6)])

    spec = {
        'id': 975, 'name': 'Starfall Observatory', 'parent': 973,
        'bgm': 'Route - Zenith', 'field': 'STARLIGHT', 'panorama': 'pf_pano_cloudsea',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 32, 15]},
        'biome': 'city', 'tileset': TID_LUMEN, 'events': E,
    }
    RR._write_spec(975, Lr, spec, '975_starfall_observatory.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 975 Starfall Observatory (72x56, TS 60, :STARLIGHT).\n')
    return Lr


# =================================================================================================
# 7. MAP 976 - THE UNFILED VAULT (64x64, TS 60, :FACTORY, Unbypassable 3-Chamber Stronghold!)
# =================================================================================================
def build_976():
    W, H = 64, 64
    m = RR.RuinHall(W, H, seed=976, wall_pal='Z', floor_pal='T', kit_default='cvZ', ter_kit='lmw', tid=TID_LUMEN)
    m.pit_style = 'deep'

    m.box(3, 3, 60, 60, RR.PIT, 'p')
    m.box(26, 54, 37, 62, RR.FLOOR, '.')     # South Airlock
    m.box(10, 41, 53, 52, RR.FLOOR, '.')     # Chamber 1: Resonance Switch-Rails
    m.box(30, 52, 33, 55, RR.FLOOR, '.')
    m.box(29, 35, 34, 41, RR.FLOOR, '.')     # Ch.1 -> Ch.2 Conduit Bridge (6-wide, GATED at y=40!)
    m.box(12, 23, 51, 35, RR.FLOOR, '.')     # Chamber 2: Null-Shield 4-Beacon Mirror Hall
    m.box(29, 17, 34, 23, RR.FLOOR, '.')     # Ch.2 -> Ch.3 Core Bridge (6-wide, GATED at y=22!)
    m.box(16, 4, 47, 16, RR.TER, '.')        # Chamber 3: Elevated Containment Core (4-row cliffs!)
    m.stairs(30, 16, w=4, n=4, c='.')
    m.plan_cliffs(rows=4)

    m.floor_overrides = [
        (26, 54, 37, 62, 'iron'),
        (10, 41, 53, 52, 'obsidian'),
        (12, 23, 51, 35, 'slate'),
        (16, 4, 47, 16, 'plaza'),
    ]
    m.inlay_boxes = [(22, 6, 41, 14), (20, 25, 43, 33), (15, 43, 48, 50)]
    m.paint()

    # ---- Rich Industrial Stronghold Interior Dressing (fixes 0.7% L2 barrenness! NO copy-paste lm_sun!) ----
    # Chamber 3: Containment Core Centerpiece (lm_core 3x4 + lm_vault + server banks + visible Distortion Tear portal!)
    PS._stamp_into(m, W, H, 'lm_core', 30, 7, solid=True, top_rows=2)          # Null-Crown Containment Core!
    PS._stamp_into(m, W, H, 'lm_vault', 30, 4, solid=True, top_rows=1)         # Back Blast Vault Door
    PS._stamp_into(m, W, H, 'lm_pylon', 25, 6, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_pylon', 37, 6, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_monitors', 18, 5, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_monitors', 43, 5, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_cradle_plate', 27, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_cradle_cracked', 36, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 18, 12, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 44, 12, solid=True, top_rows=1)
    # Visible Distortion Tear Shrine at [22, 10] (twin violet crystals + mirror arch + glowing floor rune!)
    PS._stamp_into(m, W, H, 'mn_mirror', 22, 8, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xrose2', 20, 9, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'cv_xrose2', 24, 9, solid=True, top_rows=1)
    m.L[0, 10, 22] = P1('lm_grate')
    m.L[0, 10, 21] = P1('lm_plaza1')
    m.L[0, 10, 23] = P1('lm_plaza1')

    # Chamber 2: Mirror Interlock Hall (generators, racks, holo consoles, columns, bridge balustrades!)
    for cx, cy in ((14, 24), (49, 24), (14, 32), (49, 32), (28, 19), (35, 19), (28, 36), (35, 36)):
        PS._stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)
    for mx, my in ((17, 24), (44, 24), (22, 24), (39, 24)):
        PS._stamp_into(m, W, H, 'lm_monitors', mx, my, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_gen', 16, 30, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_gen', 46, 30, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 23, 31, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_holo', 40, 31, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 19, 27, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 44, 27, solid=True, top_rows=1)

    # Chamber 1: Resonance Switch-Rail Factory Floor (cranes, crates, racks, generators, desks, lamps)
    for cx, cy in ((12, 42), (51, 42), (12, 50), (51, 50)):
        PS._stamp_into(m, W, H, 'lm_pylon', cx, cy - 2, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_gen', 23, 43, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_gen', 39, 43, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_rack', 16, 42, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_rack', 46, 42, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_crates4', 22, 49, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'hb_crates4', 38, 49, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_desk', 26, 45, solid=True)
    PS._stamp_into(m, W, H, 'lm_desk', 36, 45, solid=True)
    PS._stamp_into(m, W, H, 'lm_arclamp', 27, 56, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 36, 56, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 28, 57, solid=True, top_rows=1)  # Base at (28, 58)

    Lr = RC.resolve(m.L, TID_LUMEN)
    RR._fix_autotiles_single_layer(Lr)
    RR._apply_interior_wall_ao(Lr, TID_LUMEN, skip_pts=[(31, 61), (32, 61)])

    # ---- UNBYPASSABLE Ch.1 (6-wide Blue Gate) + Ch.2 (6-wide Lights-Out Gate) + Ch.3 Tear ----
    E = []
    E += _warp_strip('South Blast-Door to Ashen Atoll', [(x, 62) for x in range(30, 34)], 974, 38, 4, 'down')
    E.append({
        'type': 'warp', 'name': 'Vault Distortion Tear to 910', 'at': [22, 10],
        'sprite': 'pf_road_lantern_lit', 'dir': 'down',
        'to': {'map': 910, 'x': 21, 'y': 38, 'dir': 'up'}, 'se': 'Anim/Silverwind',
    })

    # Chamber 1: FULL 6-WIDE UNBYPASSABLE Blue Resonance Gate across x=29..34, y=40!
    ch1_switch_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        'st[:os_v1_blue] = !st[:os_v1_blue]\n'
        'blue_open = st[:os_v1_blue]\n'
        'pbSEPlay("Anim/Switch", 85, 115) rescue nil\n'
        '$game_map.events.each do |eid, ev|\n'
        '  $game_self_switches[[976, eid, "A"]] = blue_open if ev.name.to_s.start_with?("Vault Ch1 Blue Gate")\n'
        'end\n'
        '$game_map.need_refresh = true\n'
        'pbMessage(_INTL(blue_open ? "Blue resonance rails drop open! The Chamber 2 conduit bridge is clear." : "Blue resonance rails lock shut."))'
    )
    E.append({
        'type': 'event', 'name': 'Vault Ch1 Switch West', 'at': [18, 46],
        'pages': [{'graphic': {'sprite': 'pf_road_switch', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': [{'script': ch1_switch_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Vault Ch1 Switch East', 'at': [45, 46],
        'pages': [{'graphic': {'sprite': 'pf_road_switch', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': [{'script': ch1_switch_rb}]}],
    })
    for idx, gx in enumerate(range(29, 35)):
        E.append({
            'type': 'event', 'name': f'Vault Ch1 Blue Gate {idx + 1}', 'at': [gx, 40],
            'pages': [
                {'graphic': {'sprite': 'pf_road_gate_blue_shut', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'text': 'Blue resonance rails seal the Chamber 2 conduit. Step on a colour switch pad on the east or west wing to unlock it.'}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_road_gate_blue_open', 'dir': 'down'},
                 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': []},
            ],
        })

    # Chamber 2: 4-Beacon Lights-Out Puzzle unlocking FULL 6-WIDE UNBYPASSABLE Mirror Gate across x=29..34, y=22!
    for bidx, bx in enumerate((26, 29, 34, 37)):
        rb_b = (
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            'bits = (st[:os_v2] ||= [1, 0, 1, 0])\n'
            f'k = {bidx}\n'
            '([k - 1, k, k + 1]).each { |j| bits[j] = 1 - bits[j] if j >= 0 && j < 4 }\n'
            'pbSEPlay("Anim/Switch", 85, 110) rescue nil\n'
            'start_b = [1, 0, 1, 0]\n'
            'solved = bits.all? { |b| b == 1 }\n'
            '$game_map.events.each do |eid, ev|\n'
            '  nm = ev.name.to_s\n'
            '  if nm =~ /^Vault Ch2 Beacon (\\d+)$/\n'
            '    j = $1.to_i - 1\n'
            '    $game_self_switches[[976, eid, "A"]] = (bits[j] != start_b[j])\n'
            '  elsif nm.start_with?("Vault Ch2 Mirror Gate")\n'
            '    $game_self_switches[[976, eid, "A"]] = solved\n'
            '  end\n'
            'end\n'
            '$game_map.need_refresh = true\n'
            'if solved\n'
            '  pbSEPlay("Mining reveal full", 90, 105) rescue nil\n'
            '  pbMessage(_INTL("All four Null-Shield beacons resonate in unison! The Containment Core gate slides open!"))\n'
            'end'
        )
        start_lit = [1, 0, 1, 0][bidx] == 1
        lit_p = {'graphic': {'sprite': 'pf_road_lantern_lit', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'step_anime': True, 'commands': [{'script': rb_b}]}
        off_p = {'graphic': {'sprite': 'pf_road_lantern_off', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': rb_b}]}
        p1 = dict(lit_p if start_lit else off_p)
        p2 = dict(off_p if start_lit else lit_p, cond={'self': 'A'})
        E.append({'type': 'event', 'name': f'Vault Ch2 Beacon {bidx + 1}', 'at': [bx, 28], 'pages': [p1, p2]})

    for idx, gx in enumerate(range(29, 35)):
        E.append({
            'type': 'event', 'name': f'Vault Ch2 Mirror Gate {idx + 1}', 'at': [gx, 22],
            'pages': [
                {'graphic': {'sprite': 'pf_road_gate_stone', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'text': 'A Null-Shield bulkhead seals the Containment Core. Synchronize all four Chamber 2 beacons to open it.'}]},
                {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'move': 'fixed', 'commands': []},
            ],
        })

    E.append(_npc('Vault Captain Callum', 'trainer_WARDGUARD', (35, 58), [
        "Callum: You made it past the blast-door? Welcome to the Unfiled Vault - three chambers deep, and Arch-Auditor Falk holds the Containment Core up north."
    ]))
    E.append(_npc('Vault Engineer Alaric', 'trainer_FOREMAN', (21, 46), [
        "Alaric: Chamber 1 runs on paired Resonance switches. Step on the west or east pad to drop the blue conduit barrier."
    ]))
    E.append(_npc('RB Dr. Solis (Vault Console)', 'SOLIS', (35, 11), [
        "\\pf[SOLIS,neutral]Dr. Solis: This is Falk's Unfiled Core - the prototype cradle for his synthetic Nineteenth Plate. The glowing mirror tear on the west dais opens straight into Antumbra's Distortion Core."
    ]))
    E.append({
        'type': 'event', 'name': 'Vault Entry Brazier', 'at': [28, 58],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "An emergency continuity-vault beacon hums warmly beside the airlock."
        )}]}],
    })
    E.append(RR._sign('Vault Chamber 2 Plaque', [31, 33],
                      'NULL-SHIELD CONSOLE - Synchronize all four resonance beacons to open the Containment Core bulkhead.'))
    E.append(RR._visible_item([14, 49], 'ASSAULTVEST', 'Item Vault Assault Vest'))
    E.append(RR._visible_item([48, 26], 'MASTERBALL', 'Item Vault Continuity Master Ball'))
    E.append(RR._hidden_item([40, 10], 'PPMAX', 'Hidden Vault PP Max'))

    RR._seal_cells(Lr, TID_LUMEN, [(28, 58), (31, 33)])
    _pg_guard(Lr, TID_LUMEN, E)

    # Verify BOTH: (a) with gates shut, Ch.1->Ch.2 and Ch.2->Ch.3 are 100% UNBYPASSABLE; (b) with gates open, 100% of events are reachable!
    E_open = []
    for ev in E:
        if ev['name'].startswith(('Vault Ch1 Blue Gate', 'Vault Ch2 Mirror Gate')):
            ev2 = copy.deepcopy(ev)
            ev2['pages'][0]['through'] = True
            E_open.append(ev2)
        else:
            E_open.append(ev)
    RR._verify_map_strict(Lr, TID_LUMEN, E_open, start=(32, 60), label='976 The Unfiled Vault (Gates Open)',
                          check_rubric=False, outdoor=False,
                          must_be_clear=[(32, 60), (32, 47), (31, 40), (32, 30), (31, 22), (32, 18), (32, 12), (22, 10)])
    # Also assert Ch.1 & Ch.2 gates are genuinely UNBYPASSABLE when closed!
    ts = R.tilesets()[TID_LUMEN]
    solid_shut = {tuple(e['at']) for e in E if e['name'].startswith(('Vault Ch1 Blue Gate', 'Vault Ch2 Mirror Gate'))}
    q = deque([(32, 60)]); vis_shut = {(32, 60)}
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis_shut and (nx, ny) not in solid_shut and B.cell_passable(Lr, ts, nx, ny):
                vis_shut.add((nx, ny)); q.append((nx, ny))
    assert (32, 30) not in vis_shut, '976 Ch.1 Blue Gate is bypassable!'
    assert (32, 12) not in vis_shut, '976 Ch.2 Mirror Gate is bypassable!'
    print('  [PUZZLE LOCK OK] 976 Ch.1 Blue Gate & Ch.2 Mirror Gate verified 100% UNBYPASSABLE!')

    spec = {
        'id': 976, 'name': 'The Unfiled Vault', 'parent': 974,
        'bgm': 'Dungeon - Deep', 'field': 'FACTORY', 'panorama': 'pf_pano_clockwork_depths',
        'metadata': {'ShowArea': True, 'MapPosition': [0, 31, 15]},
        'biome': 'interior', 'tileset': TID_LUMEN, 'events': E,
    }
    RR._write_spec(976, Lr, spec, '976_the_unfiled_vault.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 976 The Unfiled Vault (64x64, TS 60, :FACTORY).\n')
    return Lr


# =================================================================================================
# 8. MAP 977 - THE NINETEENTH DAIS (52x52, TS 60, :PRISM_ARENA, All 18/18 Obelisks + Core + 19th Spire!)
# =================================================================================================
def build_977():
    W, H = 52, 52
    m = _make_rmap(W, H, TID_LUMEN, seed=977, k1='cvZ5_os', k2='lmw5_os')

    cx0, cy0 = 26, 25
    for y in range(H):
        for x in range(W):
            d = math.hypot(x - cx0, y - cy0)
            if d <= 19.0:
                m.ht[y, x] = 1
            if d <= 11.4:
                m.ht[y, x] = 2
    # Clean wide South Sky-Bridge landing blending smoothly into ring (no 1-tile jagged cliff teeth!)
    m.ht[40:52, 22:31] = 1

    m.stairs(24, 36, w=5, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 'f'
    m.paint()

    def is_stair(x, y):
        return 24 <= x <= 28 and 36 <= y <= 40

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 0 and not m.cliff[y, x]:
                m.L[0, y, x] = 0; m.L[1, y, x] = 0; m.L[2, y, x] = 0; m.cls[y, x] = ' '

    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
            elif m.ht[y, x] == 2 and not m.cliff[y, x] and not is_stair(x, y):
                m.L[0, y, x] = plaza_t[(x + y) % 2]

    # Monumental Convergence Altar Centerpiece (THE ONLY map using lm_sun - 100% UNOBSTRUCTED golden sunburst mosaic!)
    _paint_inlay_rect(m, 19, 18, 33, 32)
    _paint_inlay_rect(m, 22, 21, 30, 29)
    PS._stamp_into(m, W, H, 'lm_sun', 24, 23, solid=False, copy_l0=True)
    # 4 Cardinal Prism Crystals & Pylons framing the Inner Dais symmetrically inside the 512x384 hero viewport!
    for sx, sy in ((20, 20), (31, 20), (20, 29), (31, 29)):
        PS._stamp_into(m, W, H, 'cv_xsea2', sx, sy, solid=True, top_rows=1)
    for sx, sy in ((22, 25), (30, 25), (26, 29)):
        PS._stamp_into(m, W, H, 'cv_xblue2', sx, sy, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_pylon', 19, 23, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_pylon', 32, 23, solid=True, top_rows=2)

    # Falk's Towering SYMMETRICAL FRACTURED 19TH NULL-OBELISK at North Crescent (centered cleanly on x=25..26!)
    PS._stamp_into(m, W, H, 'lm_pylon_off', 25, 14, solid=True, top_rows=2)       # x=25..26, y=14..17 dead-center!
    PS._stamp_into(m, W, H, 'lm_cradle_cracked', 23, 17, solid=True, top_rows=1)  # Symmetric West fractured cradle
    PS._stamp_into(m, W, H, 'lm_cradle_cracked', 28, 17, solid=True, top_rows=1)  # Symmetric East fractured cradle
    PS._stamp_into(m, W, H, 'cv_xrose2', 21, 17, solid=True, top_rows=1)          # Symmetric West void crystal
    PS._stamp_into(m, W, H, 'cv_xrose2', 30, 17, solid=True, top_rows=1)          # Symmetric East void crystal

    # ALL 18/18 PLATE OBELISKS guaranteed on walkable ht==1 outer ring (assert len == 18!)
    plate_names = [
        'Flame Plate', 'Splash Plate', 'Zap Plate', 'Meadow Plate', 'Icicle Plate', 'Fist Plate',
        'Toxic Plate', 'Earth Plate', 'Sky Plate', 'Mind Plate', 'Insect Plate', 'Stone Plate',
        'Spooky Plate', 'Draco Plate', 'Dread Plate', 'Iron Plate', 'Pixie Plate', 'Blank Plate',
    ]
    obelisk_coords = []
    used_ob = set()
    # Sweep cleanly from 124 deg (SW) clockwise round North to 416 deg (SE) - completely clear of south stair & cliffs!
    for i in range(18):
        ang_deg = 124.0 + (292.0 * i / 17.0)
        rad = math.radians(ang_deg)
        placed = None
        for r_try in (15.2, 14.4, 16.0, 13.8):
            ox = int(round(cx0 + r_try * math.cos(rad)))
            oy = int(round(cy0 + r_try * math.sin(rad)))
            if (ox, oy) in used_ob or oy - 1 < 2:
                continue
            if (2 <= ox < W - 2 and 2 <= oy < H - 2 and m.ht[oy, ox] == 1 and not m.cliff[oy, ox]
                    and m.ht[oy - 1, ox] == 1 and not m.cliff[oy - 1, ox]):
                placed = (ox, oy)
                break
        assert placed is not None, f'977: Could not place Plate Obelisk {i + 1} ({plate_names[i]})!'
        ox, oy = placed
        used_ob.add((ox, oy))
        obelisk_coords.append((ox, oy, plate_names[i]))
        PS._stamp_into(m, W, H, 'nr_col', ox, oy - 1, solid=True, top_rows=1)
    assert len(obelisk_coords) == 18, f'Expected 18 Plate Obelisks, got {len(obelisk_coords)}'

    # Bridgehead Guardians framing the South Sky-Bridge cleanly!
    PS._stamp_into(m, W, H, 'lm_pylon', 22, 42, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_pylon', 29, 42, solid=True, top_rows=2)
    PS._stamp_into(m, W, H, 'lm_arclamp', 23, 47, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'lm_arclamp', 29, 47, solid=True, top_rows=1)
    PS._stamp_into(m, W, H, 'fw_brazier', 24, 44, solid=True, top_rows=1)  # Base at (24, 45)

    Lr = RC.resolve(m.L, TID_LUMEN)
    RR._fix_autotiles_single_layer(Lr)
    # REVIEW 24 #4: Block all empty sky-abyss cells with TS60 transparent impassable tile 505 (0 walkable void!)
    abyss_mask = (m.ht == 0) & (~m.cliff)
    Lr[1][abyss_mask] = 505

    E = []
    E += _warp_strip('South Sky-Bridge to Starfall Observatory', [(x, 51) for x in range(24, 29)], 975, 36, 5, 'down')

    for idx, (ox, oy, pname) in enumerate(obelisk_coords, 1):
        E.append(RR._sign(f'Obelisk {idx:02d} ({pname})', [ox, oy],
                          f'PLATE OBELISK {idx} - {pname}. Standing bright and unchained above Velmora\'s open sea.'))

    E.append(RR._sign('The Fractured Nineteenth Obelisk', [26, 18],
                      'THE NINETEENTH OBELISK - Arch-Auditor Falk\'s synthetic Null-Crown pylon, built to damp all Plate resonance into silence.'))

    arceus_dais_rb = (
        'if $game_switches[294]\n'
        '  pbMessage(_INTL("Warm, unchained light washes across The Nineteenth Dais. All eighteen Plates hum in harmony with the open sea."))\n'
        'elsif !$game_switches[160]\n'
        '  pbMessage(_INTL("An empty marble ring floats above the clouds. Eighteen Plate obelisks wait quietly for a Champion who has crossed the Festival."))\n'
        'else\n'
        '  pbMessage(_INTL("Light gathers around the Convergence Core - not chained, not summoned by ledger, but answering freely."))\n'
        '  if pbConfirmMessage(_INTL("Step before the Convergence Altar?"))\n'
        '    if defined?(Prismfall::EventMons) && Prismfall::EventMons.exists?(:PG_ARCEUS)\n'
        '      res = Prismfall::EventMons.battle(:PG_ARCEUS)\n'
        '      $game_switches[294] = true if [:caught, :joined, :won].include?(res)\n'
        '    else\n'
        '      pbMessage(_INTL("The radiant crest shimmers - awaiting the final Convergence registry."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Convergence Altar', 'at': [26, 25],
        'pages': [{'graphic': {'sprite': 'pf_road_lantern_lit', 'dir': 'down'}, 'step_anime': True,
                   'trigger': 'action', 'move': 'fixed', 'commands': [{'script': arceus_dais_rb}]}],
    })
    E.append(_npc('RB Champion Harlan (Dais Watch)', 'HARLAN', (28, 45), [
        "\\pf[HARLAN,neutral]Champion Harlan: Eighteen Wardens hold the outer ring, and the sea below is wide open. Whatever waits on the Convergence Altar, Velmora stands with you."
    ], 'left'))
    E.append({
        'type': 'event', 'name': 'Dais Sky-Bridge Brazier', 'at': [24, 45],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "A clear golden lantern burns steadier than the stars at the foot of The Nineteenth Dais."
        )}]}],
    })

    RR._seal_cells(Lr, TID_LUMEN, [(24, 45), (26, 18), (26, 25)] + [(ox, oy) for ox, oy, _ in obelisk_coords])
    _pg_guard(Lr, TID_LUMEN, E)
    Lr_chk = Lr.copy(); Lr_chk[0][Lr_chk[0] == 0] = P1('lm_deep0')
    RR._verify_map_strict(Lr_chk, TID_LUMEN, E, start=(26, 48), label='977 The Nineteenth Dais',
                          check_rubric=False, outdoor=True,
                          must_be_clear=[(26, 48), (26, 42), (26, 38), (26, 27), (26, 19)])

    spec = {
        'id': 977, 'name': 'The Nineteenth Dais', 'parent': 975,
        'bgm': 'Battle - Arceus', 'field': 'PRISM_ARENA', 'panorama': 'pf_pano_twilight_abyss',
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 32, 14]},
        'biome': 'city', 'tileset': TID_LUMEN, 'events': E,
    }
    RR._write_spec(977, Lr, spec, '977_the_nineteenth_dais.yaml',
                   '# GENERATED by mapgen/layouts/outer_shatter.py (Glass Horizon v2): 977 The Nineteenth Dais (52x52, TS 60, :PRISM_ARENA).\n')
    return Lr


# =================================================================================================
# Mainland Ferry Links (100 & 900 -> 970)
# =================================================================================================
def _postgame_script_npc(name, sprite, at, script_rb, direction='down'):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': sprite, 'dir': direction},
                'trigger': 'action', 'move': 'fixed',
                'commands': [{'script': script_rb}],
            },
        ],
    }


def patch_ferry_links():
    astrid_100_rb = (
        'pbMessage(_INTL("\\\\pf[ASTRID,happy]Captain Astrid: Fair tide, Champion! Ready to cross out to Breakwater Reach in the Outer Shatter?"))\n'
        'if pbConfirmMessage(_INTL("Sail to Breakwater Reach (Outer Shatter)?"))\n'
        '  pbSEPlay("Door enter", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 970; $game_temp.player_new_x = 32; $game_temp.player_new_y = 43; $game_temp.player_new_direction = 8; $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    SL.patch('100_ferrows_landing.yaml', 100, [
        _postgame_script_npc('RB Captain Astrid (Outer Shatter Ferry)', 'trainer_CAPTAIN_ASTRID', (36, 46), astrid_100_rb, 'left'),
    ], tag='outer_shatter_ferry')

    astrid_900_rb = (
        'pbMessage(_INTL("\\\\pf[ASTRID,happy]Captain Astrid: Quick hop east to Breakwater Reach from Hallow Strait?"))\n'
        'if pbConfirmMessage(_INTL("Sail to Breakwater Reach (Outer Shatter)?"))\n'
        '  pbSEPlay("Door enter", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 970; $game_temp.player_new_x = 32; $game_temp.player_new_y = 43; $game_temp.player_new_direction = 8; $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    SL.patch('900_hallow_strait.yaml', 900, [
        _postgame_script_npc('RB Captain Astrid (Outer Shatter Skiff)', 'trainer_CAPTAIN_ASTRID', (24, 47), astrid_900_rb, 'up'),
    ], tag='outer_shatter_ferry')
    # REVIEW 24 #8: Add return Distortion Tear on 910 Antumbra Distortion Core -> 976 Unfiled Vault
    p910 = os.path.join(ROOT, 'mapgen', 'specs', '910_antumbra_distortion_core.yaml')
    with open(p910, 'r', encoding='utf-8') as f:
        s910 = yaml.safe_load(f)
    s910['events'] = [e for e in (s910.get('events') or []) if e.get('name') != 'Distortion Tear to Unfiled Vault']
    s910['events'].append({
        'type': 'warp', 'name': 'Distortion Tear to Unfiled Vault', 'at': [21, 39],
        'to': {'map': 976, 'x': 22, 'y': 11, 'dir': 'down'}, 'se': 'Anim/Silverwind',
    })
    with open(p910, 'w', encoding='utf-8') as f:
        yaml.safe_dump(s910, f, sort_keys=False, allow_unicode=True)
    print("Patched post-game Outer Shatter ferry links onto 100, 900 & 910 return tear.")


def _render_with_panorama(m2, mid):
    """Render map and properly alpha-mask L0==L1==L2==0 sky-abyss cells so live panoramas composite cleanly!"""
    rgba = R.render(m2).convert('RGBA')
    pano_name = {975: 'pf_pano_cloudsea.png', 977: 'pf_pano_twilight_abyss.png'}.get(mid)
    if pano_name:
        pp = os.path.join(ROOT, 'graphics', 'Panoramas', pano_name)
        if os.path.exists(pp):
            arr_img = np.array(rgba)
            raw = m2.data.data  # (3, H, W)
            empty = (raw[0] == 0) & (raw[1] == 0) & (raw[2] == 0)
            # Upsample empty tile mask 32x32 to pixel mask!
            px_empty = np.repeat(np.repeat(empty, 32, axis=0), 32, axis=1)
            arr_img[px_empty, 3] = 0
            fg = Image.fromarray(arr_img, 'RGBA')
            bg = Image.open(pp).convert('RGBA')
            tiled = Image.new('RGBA', rgba.size, (10, 12, 22, 255))
            for py in range(0, rgba.size[1], bg.size[1]):
                for px in range(0, rgba.size[0], bg.size[0]):
                    tiled.paste(bg, (px, py))
            rgba = Image.alpha_composite(tiled, fg)
    return rgba.convert('RGB')


def compile_and_render_qa(targets):
    print(f'Compiling {len(targets)} maps into maps_out/Data/...')
    tsets = R.tilesets()
    specs = []
    for f in sorted(glob.glob(os.path.join(SPEC_DIR, '*.yaml'))):
        for s in yaml.load_all(open(f, encoding='utf-8'), Loader=yaml.CSafeLoader):
            if s:
                s['_file'] = os.path.basename(f)
                specs.append(s)
    for mod in puzzles.modules():
        for mid, evs in getattr(mod, 'EVENTS', {}).items():
            for s in specs:
                if s['id'] == mid:
                    s.setdefault('events', [])
                    s['events'] = list(s['events']) + copy.deepcopy(evs)
    trial_overlay.apply(specs, B.cell_passable, tsets)
    ctx = B.Ctx()
    for s in specs:
        B.prepare(s, ctx)
    for s in specs:
        if s['id'] not in targets:
            continue
        m = B.build_map(s, ctx)
        out = os.path.join(OUT_DIR, 'Map%03d.rxdata' % s['id'])
        M.dump_file(m, out)
        m2 = M.load_file(out)
        assert m2.width == m.width and len(m2.events) == len(m.events)
        print(f'built {s["id"]:3d} {s["name"]:<30} {m.width}x{m.height} ts={m.tileset_id} events={len(m.events)}')

    # Hero viewport centers showcasing each map's unique centerpiece!
    centers = {
        970: (31, 29, '970 Breakwater Reach (Market Quay)'),
        971: (38, 19, '971 Shatterglass Causeway (Glass Arch)'),
        972: (34, 24, '972 Tide-Vault Shoals (Coral Shrine)'),
        973: (36, 33, '973 Driftwood Bastion (Pavilion Plaza)'),
        974: (38, 14, '974 Ashen Atoll (Caldera Forge)'),
        975: (36, 20, '975 Starfall Observatory (Astrolabe)'),
        976: (31, 10, '976 Unfiled Vault (Core & Tear)'),
        977: (26, 22, '977 Nineteenth Dais (Altar & 19th Spire)'),
    }
    sheet = Image.new('RGB', (512 * 4, 384 * 2), (16, 18, 26))
    draw = ImageDraw.Draw(sheet)
    ov = Image.new('RGB', (480 * 4, 360 * 2), (12, 14, 22))
    od = ImageDraw.Draw(ov)
    for idx, mid in enumerate(range(970, 978)):
        m2 = M.load_file(os.path.join(OUT_DIR, f'Map{mid:03d}.rxdata'))
        img = _render_with_panorama(m2, mid)
        cx, cy, title = centers[mid]
        mw, mh = img.size[0] // 32, img.size[1] // 32
        x0 = max(0, min(mw - 16, cx - 8))
        y0 = max(0, min(mh - 12, cy - 6))
        crop = img.crop((x0 * 32, y0 * 32, (x0 + 16) * 32, (y0 + 12) * 32))
        col, row = idx % 4, idx // 4
        sheet.paste(crop, (col * 512, row * 384))
        draw.rectangle([col * 512 + 4, row * 384 + 4, col * 512 + 300, row * 384 + 24], fill=(0, 0, 0))
        draw.text((col * 512 + 10, row * 384 + 8), title, fill=(255, 240, 150))

        thumb = img.copy()
        thumb.thumbnail((472, 336), Image.Resampling.LANCZOS)
        ov.paste(thumb, (col * 480 + (480 - thumb.width) // 2, row * 360 + 22))
        od.rectangle([col * 480 + 4, row * 360 + 2, col * 480 + 300, row * 360 + 20], fill=(0, 0, 0))
        od.text((col * 480 + 10, row * 360 + 5), title, fill=(180, 235, 255))

    qa_path = '/tmp/qa_outer_shatter_v2_970_977.jpg'
    ov_path = '/tmp/qa_outer_shatter_v2_overview.jpg'
    sheet.save(qa_path, quality=86)
    ov.save(ov_path, quality=84)
    print(f'Saved v2 Visual QA sheets: {qa_path} ({os.path.getsize(qa_path)} B), {ov_path} ({os.path.getsize(ov_path)} B)')


def main():
    print('=== Building Outer Shatter Post-Game Region (970-977) - v2 Craft Overhaul ===')
    build_970()
    build_971()
    build_972()
    build_973()
    build_974()
    build_975()
    build_976()
    build_977()
    patch_ferry_links()
    compile_and_render_qa({100, 900, 910, 970, 971, 972, 973, 974, 975, 976, 977})
    print('=== Outer Shatter v2 Build Complete! ===')


if __name__ == '__main__':
    main()
