#!/usr/bin/env python3
"""mapgen/layouts/batch6c_war_fortresses.py — Act III/IV Batch 6C (Part A): The Two Rival War Fortresses
(4 Maps: 921 Skaldfast - Outer Walls, 922 Skaldfast - Rime Keep, 923 Skaldfast - Great Hall, 927 Cinder Cape Warfort).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 921 Skaldfast - Outer Walls (80x60, TS 52 PF Rejuv Snow, Outdoor, :SNOWY_MOUNTAIN):
      Isenmar's monumental northern ice-and-granite border fortress at the foot of the Mast Glacier:
      * 3-Tier value-separated snowy granite terraces sculpted with 5-row cliffs (`shs5_b6c` & dry `rw5_b6c`)
        above a deep glacial moat (`RJ KristilineWatersFrozen` & `RB Still water snow`, ZERO sliding-ice traps!)
      * `depthkit.py` directional NW-key-light cast ground shadows, 100% continuous cliff-foot AO & bridge
        under-shadows over the glacier moat (0 passability regressions!)
      * Towering North Rime Keep Gatehouse (`gt_gate6` 12x8 + stacked keep parapet + flanking `gt_tower`s)
        leading live north into 922 Skaldfast - Rime Keep!
      * East Breached Siege Gatehouse & Glacier-Moat Drawbridge leading live east into 920 The Rimed Sands (2, 15)!
      * West Ebb-Guild Midnight Sled-Yards (`wr_sledfort`, `wr_supply`, `pf_sledge`, Marisol's sled-runners)
        leading west to guarded 721 The Mast Glacier!
      * Central Skalds' Fire hosting canon **Bersi Gullsong** & **Lapras "Saga"** (`IS_SAGA_OF_THE_ICE` lore hook),
        Field Medic (free full heal), scorched eastern dragonfire turret (`wr_tower_wreck`, `wr_ember`), and
        optional garrison sparring duel (`[ISENMAR_TRENCHER, Skarde]`)!
  - 922 Skaldfast - Rime Keep (68x54, TS 52 PF Rejuv Snow, Outdoor, :FROZEN_LAKE):
      Skaldfast's inner frozen citadel built directly over a deep glacial spring fissure:
      * Mathematically centered (`cx = 34`) grand elevated Bastion Bridge spanning a deep 14-row glacial fissure
        fed by cascading frozen-spring waterfalls (`fw_fall`), casting crisp `depthkit.py` under-bridge shadows!
      * Towering North Great Hall Acropolis (`gt_gate6` + twin `gt_tower`s + flanking Nordic war-council longhouses)
        leading live north into 923 Skaldfast - Great Hall (18, 25)!
      * West Prison-Keep Bastion holding the Dominar's nephew (`:war_prisoner` lore hook!) & East Frozen Spring
        Shrine with Anja's frost-gauge survey instruments!
  - 923 Skaldfast - Great Hall (37x29, TS 59 PF Rejuv Manor, Interior, :FROZEN_LAKE):
      Mathematically centered (`cx = 18`) grand Nordic timber-and-ice sovereign war hall (`NordicKeep`):
      * Sweeping central sovereign carpet, colonnade of 8 Nordic pillars, hanging Isenmar banners, 6 intact
        roaring hearth braziers (`fw_brazier`), West Field Hospital wing (Sister Astrid free full heal!),
        East Skald's Chronicle & War-Map wing, central **Long Armistice Table** (`:war_terms` Thane Eirik +
        Dominar + Prince-Elector Kassan eating dates uninvited!), and elevated Northern Sovereign Dais!
  - 927 Cinder Cape Warfort (80x60, TS 61 PF Rejuv Forge, Outdoor, :VOLCANIC):
      Ashkaar's volcanic basalt coastal staging fortress overlooking the dark Ember Sea on the northeast cape:
      * 3-Tier volcanic basalt & iron terraces sculpted with 5-row cliffs (`cvA5_b6c` & dry `rw5_b6c`),
        glowing `PF Magma` lava moats crossed by riveted iron-grate drawbridges, and dark `RJ Sea deep` Ember Sea
        cliffs along the east & northeast shoreline!
      * Cantilevered East Dragon Launch Ramps jutting out over the Ember Sea with landing braziers, Ashkaar red
        standards, and perched Charizard & Salamence; towering North Citadel Keep (`cv_lantern` 12x9 + twin
        `gt_tower` watchtowers + `wr_wartent` Dominion logistics command tent); South-West Iron Siege Gatehouse
        (`gt_gate6` 12x8) leading to guarded 673 The Wyrmtongue!
      * `depthkit.py` directional NW-key-light cast shadows, cliff-foot AO & bridge under-shadows (0 regressions)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6c_war_fortresses.py
"""
import os
import random
import re
import subprocess
import sys
import tempfile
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
import lumenkit as LK
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO
from whalebone_keep import NordicKeep, _assert_braziers_intact
from rimeholt_town import (
    KF_TEAL_PINE_A, KF_TEAL_PINE_B, KF_SPRUCE_A, KF_SPRUCE_B,
    KF_SHRUB_A, KF_BOULDER, SNOW_BASE, SAFE_CRACKS, SAFE_PUDDLES, SAFE_FROST,
    _put_sprite,
)

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')
CHAR_DIR = os.path.join(os.environ.get('PRISMFALL_GFX', os.path.join(os.path.dirname(HERE), 'graphics')), 'Characters')

TID_SNOW = 52    # PF Rejuv Snow: 921 Skaldfast Outer Walls, 922 Skaldfast Rime Keep
TID_MANOR = 59   # PF Rejuv Manor: 923 Skaldfast Great Hall
TID_FORGE = 61   # PF Rejuv Forge: 927 Cinder Cape Warfort

SKALD_POS = [0, 9, 2]
CINDER_POS = [0, 26, 3]

# Canonical War & Story Flag IDs (design/FLAGS.md)
V_WAR_STATE = 122
V_CH19_STEP = 140
S_POSTGAME = 160

# Register Prismfall v2 5-Row Tall Cliffs (ZERO green ivy on winter/volcanic masonry!)
DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_b6c')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_b6c')
_rw5['vines'] = None
_rw4 = DK.extend_cliff_rows('rw', total_rows=4, register_as='rw4_b6c')
_rw4['vines'] = None
DK.extend_cliff_rows('cvA', total_rows=5, register_as='cvA5_b6c')
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_b6c')


# =================================================================================================
# Shared Batch 6C Helpers (Transfers, Events, Stamping, Bridges, Sprite Audit, Strict Verifier)
# =================================================================================================
def _transfer_rb(map_id, tx, ty, direction, se='Door enter'):
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''
    return (
        f'{se_line}'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )


def _guarded_transfer(map_id, tx, ty, direction, blocked_text, se='Door enter'):
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': [{'script': _transfer_rb(map_id, tx, ty, direction, se=se)}],
        'else': [
            blocked_text,
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ],
    }]


def _warp_strip(events, prefix, coords, to_map, tx, ty, direction, se='Door enter', blocked=None):
    for i, (x, y) in enumerate(coords):
        if blocked:
            events.append({
                'type': 'event', 'name': f'{prefix} {i + 1}', 'at': [x, y],
                'pages': [{
                    'trigger': 'touch', 'through': True,
                    'commands': _guarded_transfer(to_map, tx, ty, direction, blocked, se=se),
                }],
            })
        else:
            events.append({
                'type': 'warp', 'name': f'{prefix} {i + 1}', 'at': [x, y],
                'to': {'map': to_map, 'x': tx, 'y': ty, 'dir': direction}, 'se': se,
            })


def _npc(name, at, sprite, direction, lines, move='fixed', opacity=255):
    pg = {'graphic': {'sprite': sprite, 'dir': direction}, 'trigger': 'action', 'move': move, 'commands': list(lines)}
    if opacity != 255:
        pg['graphic']['opacity'] = opacity
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': [pg]}


def _follower(name, at, species, direction, line):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': f'Followers/{species}', 'dir': direction},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'se': f'Cries/{species}'}, line],
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _item_ball(at, item_id, name=None):
    return {'type': 'item', 'name': name or f'Item {item_id}', 'at': list(at), 'item': item_id}


def _hidden_item(at, item_id, name=None):
    return {'type': 'item', 'name': name or f'Hidden {item_id}', 'at': list(at), 'item': item_id, 'hidden': True}


def _medic_npc(name, at, sprite, direction, intro, after):
    sc = (
        f'pbMessage(_INTL("{intro}"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        f'  pbMessage(_INTL("{after}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': direction}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _optional_spar_npc(name, at, sprite, direction, ttype, tname, prompt, win_msg, decline_msg):
    sc = (
        f'pbMessage(_INTL("{prompt}"))\n'
        'if pbConfirmMessage(_INTL("Accept the sparring battle?"))\n'
        f'  if TrainerBattle.start(:{ttype}, "{tname}")\n'
        f'    pbMessage(_INTL("{win_msg}"))\n'
        '  end\n'
        'else\n'
        f'  pbMessage(_INTL("{decline_msg}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'graphic': {'sprite': sprite, 'dir': direction}, 'trigger': 'action', 'commands': [{'script': sc}]}],
    }


def _stamp_into(m, W, H, name, x, y, solid=True, top_rows=None, copy_l0=False, record_bldg=None):
    st = STAMPS[name]
    ly = st['layers']
    sh, sw = len(ly[0]), len(ly[0][0])
    for dy in range(sh):
        for dx in range(sw):
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            t0 = int(ly[0][dy][dx])
            if t0:
                m.L[0, yy, xx] = t0
                if copy_l0 and not int(ly[1][dy][dx]):
                    m.L[1, yy, xx] = 0
            for sz in (1, 2):
                t = int(ly[sz][dy][dx])
                if t:
                    tz = sz
                    if top_rows is not None and sz == 1 and dy < top_rows:
                        tz = 2
                    m.L[tz, yy, xx] = t
            if solid and (ly[0][dy][dx] or ly[1][dy][dx] or ly[2][dy][dx]):
                m.taken[yy, xx] = True
    if record_bldg is not None:
        record_bldg.append((x, y, sw, sh))
    return (sw, sh)


def _paint_bridge_h(m, x0, x1, y0, y1, style='fw'):
    if style == 'grate':
        tg = P1('lm_grate')
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                m.L[0, y, x] = tg
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
                m.cls[y, x] = 'b'
        return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    tn, tm, ts_ = P1('fw_bridge_n0'), P1('fw_bridge_m0'), P1('fw_bridge_s0')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = tn if y == y0 else (ts_ if y == y1 else tm)
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'
    return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)


def _paint_bridge_v(m, x0, x1, y0, y1, style='fw'):
    if style == 'grate':
        tg = P1('lm_grate')
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                m.L[0, y, x] = tg
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
                m.cls[y, x] = 'b'
        return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    tm0, tm1 = P1('fw_bridge_m0'), P1('fw_bridge_m1')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = tm0 if (x + y) % 2 == 0 else tm1
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'
    return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)


def _paint_auto_mask(m, mask, auto_name, source='rejuvenation', cls_char='w', layer=0):
    w0 = K.V(auto_name, source)
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[layer, y, x] = w0 + sh
        if layer == 0:
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = cls_char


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


def _seal_cells(Lr, tid, coords):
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


def _verify_sprites_exist(events, label):
    missing = []
    for e in events:
        sp_list = []
        if e.get('sprite'):
            sp_list.append(e['sprite'])
        for pg in e.get('pages') or []:
            sp = (pg.get('graphic') or {}).get('sprite')
            if sp:
                sp_list.append(sp)
        for sp in sp_list:
            cand = os.path.join(CHAR_DIR, f'{sp}.png')
            if not os.path.exists(cand):
                missing.append((e.get('name'), sp))
    assert not missing, f'{label}: MISSING character sprite files: {missing}'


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


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False,
                       outdoor=False, must_be_clear=(), allow_ice=False):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    if not allow_ice:
        ice_hits = [
            (z, x, y, int(Lr[z, y, x]))
            for z in range(Z) for y in range(H) for x in range(W)
            if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
        ]
        assert not ice_hits, f'{label}: unexpected tag==12 sliding ice tiles: {ice_hits[:5]}'

    _verify_sprites_exist(events, label)
    _check_ruby_syntax(events, label)

    pg_hits = PG.hits(Lr, ts, [tuple(e['at']) for e in events])
    assert not pg_hits, f'{label}: passguard hits: {pg_hits[:6]}'

    # 4-bit Essentials directional BFS
    solid_ev = set()
    for e in events:
        if e.get('type') in ('npc', 'trainer', 'mart'):
            solid_ev.add(tuple(e['at']))
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            if (pg0.get('graphic') or {}).get('sprite') and not pg0.get('through'):
                solid_ev.add(tuple(e['at']))
        elif e.get('type') == 'item' and not e.get('hidden'):
            solid_ev.add(tuple(e['at']))

    ok = np.array([[B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)])

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            if ts['passages'][t] & bit:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    sx, sy = start
    assert ok[sy, sx], f'{label}: start {start} is NOT passable!'
    for px, py in must_be_clear:
        assert ok[py, px], f'{label}: must_be_clear {(px, py)} is NOT passable!'

    seen = {start}
    q = deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    # Every event reachable (on-tile for touch/warp, adjacent or on-tile for action/sign/item)
    unreach = []
    for e in events:
        ex, ey = e['at']
        et = e.get('type')
        pg0 = (e.get('pages') or [{}])[0] if et == 'event' else {}
        if pg0.get('trigger') == 'parallel':
            continue
        need_on = et in ('warp', 'exit', 'door') or pg0.get('trigger') == 'touch'
        if need_on:
            if (ex, ey) not in seen:
                unreach.append((e.get('name'), (ex, ey)))
        else:
            if (ex, ey) not in seen and not any((ex + dx, ey + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
                unreach.append((e.get('name'), (ex, ey)))
    assert not unreach, f'{label}: unreachable events: {unreach[:8]}'

    # Check over_trigger? (action trigger on passable non-graphic tile with no blocker/counter)
    ot = []
    for e in events:
        et = e.get('type')
        ex, ey = e['at']
        if et == 'sign':
            if B.cell_passable(Lr, ts, ex, ey):
                ot.append((e.get('name'), (ex, ey)))
    assert not ot, f'{label}: over_trigger? sign on passable tile: {ot[:5]}'

    rub_str = ''
    if check_rubric:
        rub = B.rubric(Lr)
        rub_str = f' | L2={rub["layer2"]:.1f}% bare={rub["bare"]:.1f}% mirror={rub["mirror"]:.1f}%'
    print(f'  [{label}] {W}x{H} TS={tid} PASS | BFS={len(seen)} cells | ev={len(events)} | pg=0{rub_str}')
    return seen


def _write_spec(map_id, Lr, spec, filename, header_comment):
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{map_id}.npy'), Lr.astype(np.int16))
    spec['raw'] = f'data/raw/{map_id}.npy'
    out_path = os.path.join(SPEC_DIR, filename)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header_comment)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/{map_id}.npy')


def _put_winter_forest_border(m, W, H, mask, rng):
    """Fill dense overlapping 3-4 row winter spruce & teal pine woods over a boolean mask."""
    H_, W_ = m.L.shape[1:]
    placed = np.zeros((H_, W_), dtype=bool)
    for y in range(0, H_ - 2, 2):
        for x in range(0, W_ - 2, 2):
            ox = x + (1 if (y // 2) % 2 else 0)
            if ox + 2 >= W_ or y + 3 >= H_:
                continue
            if not mask[y + 2, ox + 1] or m.cliff[y + 2, ox + 1] or m.taken[y + 2, ox + 1]:
                continue
            if placed[y + 2, ox + 1]:
                continue
            spr = rng.choice((KF_TEAL_PINE_A, KF_TEAL_PINE_B, KF_SPRUCE_A, KF_SPRUCE_B))
            _put_sprite(m, ox, y, *spr)
            m.taken[y + 1:y + 3, ox:ox + 2] = True
            placed[y + 1:y + 3, ox:ox + 2] = True


def _dress_snow_terrain(m, W, H, rng, exclude_mask=None):
    """Dress bare packed-snow cells with crisp subtle snow drifts, frost glints & stone tufts (raises L2%)."""
    frost = [P1('fw_drift0'), P1('fw_drift1'), P1('fw_drift2'), P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2')]
    sn_g = [P1('sn_g0'), P1('sn_g1'), P1('sn_g2'), P1('sn_g3')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if exclude_mask is not None and exclude_mask[y, x]:
                continue
            c = m.cls[y, x]
            if c == '.':
                r = rng.random()
                if r < 0.22:
                    m.L[1, y, x] = frost[(x * 7 + y * 13) % len(frost)]
                elif r < 0.34:
                    m.L[1, y, x] = sn_g[(x * 5 + y * 11) % len(sn_g)]
            elif c == 'd':
                if rng.random() < 0.14:
                    m.L[1, y, x] = P1('fw_tracks0' if (x + y) % 2 == 0 else 'fw_tracks1')


# =================================================================================================
# 1. MAP 921 — SKALDFAST - OUTER WALLS (80x60, TS 52 PF Rejuv Snow, Outdoor, :SNOWY_MOUNTAIN)
# =================================================================================================
def build_921():
    """Skaldfast - Outer Walls: Isenmar's monumental oldest northern border fortress facing Ossaria's
    western dunes (920 The Rimed Sands). Built on 3 terraced glacier-basalt tiers with 5-row cliffs,
    a deep frozen glacier moat, breached eastern siege gatehouse, western Ebb-Guild sled-yards,
    Bersi Gullsong's Skalds' Fire, and the towering North Rime Keep Gatehouse -> 922!"""
    W, H = 80, 60
    rng = random.Random(92101)
    kdict = {1: 'shs5_b6c', 2: 'rw5_b6c', 3: 'rw5_b6c', 'default': 'shs5_b6c'}
    m = K.RMap(W, H, TID_SNOW, seed=92101, water='KristilineWatersFrozen', kit=kdict)
    m.auto = {
        'w': ('KristilineWatersFrozen', 'rejuvenation'),
        's': ('Still water snow', 'reborn'),
        'd': ('Packed Snow', 'pf'),
        'k': ('KristilineDirt', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Glacier-Cliff Fortress Topography ---
    # ht=0: Deep Glacier Moat (East & South) + East Outer Siege Approach Strip (x=66..79, y=28..45)
    # ht=1: Main Fortress Outer Ward — West Sled-Yards (x=0..30), Central Skalds' Courtyard (x=28..56),
    #       East Siege Battlements (x=50..60)
    # ht=2: North Rime Keep Acropolis Curtain Wall (x=14..64, y=0..18)
    m.ht[:] = 0
    m.ht[0:19, 12:66] = 2          # Tier 2: North Keep Curtain Acropolis (curved west/east flanks!)
    m.ht[0:14, 0:16] = 2           # NW Mast Glacier Snow-Crag Bastion
    m.ht[0:14, 62:80] = 2          # NE Glacier Watch Crag

    m.ht[19:47, 6:60] = 1          # Tier 1: Main Fortress Ward (Sled-Yards + Skalds' Plaza + Battlements)
    m.ht[24:44, 0:8] = 1           # West Mast Glacier Sled-Road Entry Corridor (x=0, y=32..35!)
    m.ht[19:30, 56:63] = 1         # NE Rampart Spur overlooking moat
    m.ht[38:47, 56:62] = 1         # SE Rampart Spur overlooking moat
    # Carve organic stepped corners so cliffs read curved, never ruler-straight boxes
    m.ht[44:47, 6:12] = 0
    m.ht[45:47, 54:62] = 0
    m.ht[15:19, 12:17] = 1
    m.ht[15:19, 61:66] = 1

    # East Outer Siege Causeway Island across the Glacier Moat -> 920 Rimed Sands (x=67..79, y=29..43)
    m.ht[29:43, 67:80] = 1

    # Grand 5-Row Fortress Stairs (ylip = last high row!)
    m.stairs(37, 18, w=6, n=5)     # Central Keep Grand Stair (ht=2 -> ht=1, aligned with gt_gate6 at x=34..45!)
    m.stairs(20, 18, w=4, n=5)     # West Rampart Bastion Stair (ht=2 -> ht=1)
    m.stairs(54, 18, w=4, n=5)     # East Watchtower Bastion Stair (ht=2 -> ht=1)

    # Surface Classes
    m.cls[:] = 'w'                 # Frozen glacial moat (ht=0)
    m.cls[m.ht >= 1] = '.'         # Snow ground
    m.cliffs()
    m.paint()

    # Paint Deep Glacier Moat (ht=0) with Still water snow center channel + KristilineWatersFrozen ice shelves
    moat_mask = (m.ht == 0)
    _paint_auto_mask(m, moat_mask, 'KristilineWatersFrozen', 'rejuvenation', cls_char='w')
    deep_channel = np.zeros((H, W), dtype=bool)
    deep_channel[22:57, 61:66] = True
    deep_channel[49:58, 8:66] = True
    deep_channel &= moat_mask
    _paint_auto_mask(m, deep_channel, 'Still water snow', 'reborn', cls_char='s')

    # Value-Separated Snow & Basalt-Gravel Fortress Paving (L0 direct, ZERO L1 voids!)
    snow_t = SNOW_BASE
    pack_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    dirt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if h == 2:
                # Upper Keep Acropolis: bright crisp snow + packed snow processional court
                if 34 <= x <= 45 and 10 <= y <= 18:
                    m.L[0, y, x] = pack_t
                    m.cls[y, x] = 'd'
                else:
                    m.L[0, y, x] = snow_t
                    m.cls[y, x] = '.'
            else:
                # Tier 1 roads & plazas: packed snow avenues + dark basalt dirt in scorched eastern siege zone!
                is_road = (
                    (36 <= x <= 43 and 22 <= y <= 40) or          # Central North-South Processional Spine
                    (0 <= x <= 79 and 33 <= y <= 37) or           # Main West-to-East Sled-Road & Siege Axis
                    (18 <= x <= 57 and 23 <= y <= 26)             # Upper Ward Cross-Walk
                )
                is_scorch = (51 <= x <= 59 and 28 <= y <= 42) or (68 <= x <= 76 and 30 <= y <= 41)
                if is_road:
                    m.L[0, y, x] = pack_t
                    m.cls[y, x] = 'd'
                elif is_scorch:
                    m.L[0, y, x] = dirt_t
                    m.cls[y, x] = 'k'
                else:
                    m.L[0, y, x] = snow_t
                    m.cls[y, x] = '.'

    # Grand Glacier-Moat Drawbridge connecting Main Fortress Ward (x=59) -> East Breached Siege Causeway (x=67)
    br_rects = []
    br_rects.append(_paint_bridge_h(m, 59, 68, 33, 37, style='fw'))

    # --- 2. Monumental 1:2:3 Fortress Architecture & Skyline ---
    b_rects = []
    # Tier 2: HERO LANDMARK — North Rime Keep Gatehouse (12x8) flanked by twin bastion towers & Nordic war-halls!
    _stamp_into(m, W, H, 'gt_gate6', 34, 4, solid=True, top_rows=3, record_bldg=b_rects)   # Open arch x=37..42, y=11!
    _stamp_into(m, W, H, 'gt_tower', 30, 5, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 47, 5, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wb_inn', 17, 6, solid=True, top_rows=2, record_bldg=b_rects)     # West Garrison Barracks
    _stamp_into(m, W, H, 'wb_long3', 51, 6, solid=True, top_rows=2, record_bldg=b_rects)   # East Watch-Captains' Hall
    _stamp_into(m, W, H, 'gt_tower', 13, 7, solid=True, top_rows=2, record_bldg=b_rects)   # NW Bastion Tower
    _stamp_into(m, W, H, 'gt_tower', 63, 7, solid=True, top_rows=2, record_bldg=b_rects)   # NE Bastion Tower

    # Tier 1: West Ebb-Guild Sled-Yards & Central Skalds' Courtyard Buildings
    _stamp_into(m, W, H, 'wb_long', 11, 25, solid=True, top_rows=2, record_bldg=b_rects)   # Sled-Wright Shed
    _stamp_into(m, W, H, 'wb_smoke', 12, 39, solid=True, top_rows=2, record_bldg=b_rects)  # Smoke-House & Ration Depot
    _stamp_into(m, W, H, 'wb_hut', 23, 39, solid=True, top_rows=2, record_bldg=b_rects)    # Harbour-Runner Bunker
    _stamp_into(m, W, H, 'wb_short', 45, 38, solid=True, top_rows=2, record_bldg=b_rects)  # Medic / Ammunition Store

    # East Breached Outer Siege Gatehouse (across the glacier moat!)
    _stamp_into(m, W, H, 'wb_gate', 70, 32, solid=True, top_rows=2, record_bldg=b_rects)   # Open 3-wide arch x=71..73, y=36!
    _stamp_into(m, W, H, 'gt_tower', 68, 29, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 74, 29, solid=True, top_rows=2, record_bldg=b_rects)

    # Central Skalds' Bonfire & War-Camp Tents
    _stamp_into(m, W, H, 'sh_campfire', 31, 28, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_tent_b', 24, 26, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wr_tent_w', 46, 26, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wr_tally', 31, 31, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_logbench', 29, 30, solid=True, top_rows=0)
    _stamp_into(m, W, H, 'pf_logbench', 36, 30, solid=True, top_rows=0)

    # West Sled-Fort Logistics Props (Marisol's Midnight Convoys!)
    _stamp_into(m, W, H, 'wr_sledfort', 7, 27, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_sledfort2', 7, 38, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_supply', 21, 29, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_sledge', 15, 31, solid=True, top_rows=0)
    _stamp_into(m, W, H, 'pf_whalebone', 9, 31, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_rack', 21, 39, solid=True, top_rows=1)

    # East Dragonfire-Scorched Battlements, Siege Trebuchet & Palisades!
    _stamp_into(m, W, H, 'wr_trebuchet', 53, 27, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_tower_wreck', 52, 39, solid=True, top_rows=1)
    for px in range(52, 59):
        if m.L[1, 22, px] == 0:
            m.L[1, 22, px] = P1('wr_pal_h')
            m.taken[22, px] = True
    for sy in (29, 30, 31, 39, 40):
        m.L[1, sy, 58] = P1('wr_sandbags')
        m.taken[sy, 58] = True
    # Dragonfire scorch & embers near breached eastern battlements!
    for ex, ey in ((55, 32), (57, 32), (54, 38), (56, 41), (70, 38), (74, 38), (76, 33)):
        if m.L[1, ey, ex] == 0 and not m.taken[ey, ex]:
            m.L[1, ey, ex] = P1('wr_ember%d' % ((ex + ey) % 3))

    # War-Camp Banners & Roaring Braziers flanking Keep Gatehouse, Stairs & Drawbridge!
    for bx, by in ((33, 10), (46, 10), (35, 22), (44, 22), (58, 32), (58, 38), (69, 38), (75, 38)):
        _stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for bx, by in ((32, 13), (47, 13), (35, 31), (44, 31), (28, 38), (44, 38)):
        _stamp_into(m, W, H, 'wr_ban_ise', bx, by, solid=True, top_rows=2)

    # Dense Multi-Row Alpine Spruce Framing on NW/NE Crags & Glacier Rim (3-4 rows deep!)
    forest_mask = np.zeros((H, W), dtype=bool)
    forest_mask[0:13, 0:12] = True
    forest_mask[0:13, 66:80] = True
    forest_mask[14:24, 0:7] = True
    forest_mask[40:47, 0:8] = True
    _put_winter_forest_border(m, W, H, forest_mask, rng)

    # Subtle Snow Drift & Track Texture (raises L2% cleanly for rubric: true!)
    _dress_snow_terrain(m, W, H, rng)

    Lr = RC.resolve(m.L, TID_SNOW)
    _fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Moat Bridge Shadows! ---
    avoid = [(x, y) for x in range(37, 43) for y in (11, 12)] + \
            [(x, y) for x in (0, 1, 78, 79) for y in range(32, 38)] + \
            [(x, y) for x in range(71, 74) for y in (36, 37)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SNOW,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=br_rects,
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
    print(f'  [921 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Canonical Events & NPCs ---
    E = []
    # Live North Keep Gatehouse -> 922 Skaldfast - Rime Keep (34, 51, 'up')
    _warp_strip(E, 'Gate to Rime Keep', [(x, 11) for x in range(37, 43)], 922, 34, 51, 'up', se='Door enter')
    # Live East Breached Siege Gate -> 920 The Rimed Sands (2, 15, 'right')
    _warp_strip(E, 'East Road to Rimed Sands', [(79, y) for y in range(33, 38)], 920, 2, 15, 'right', se='Door exit')
    # Guarded West Glacier Sled-Road -> 721 The Mast Glacier
    _warp_strip(
        E, 'West Road to Mast Glacier', [(0, y) for y in range(33, 38)],
        721, 36, 65, 'left', se='Door exit',
        blocked='Sled-Runner Watch: Ashkaar riders burned the upper glacier trestles last night — Marisol\'s sled-convoys only cross the Mast Glacier after dark!'
    )

    # Canonical Trial Giver: Bersi Gullsong (IS_SAGA_OF_THE_ICE) + Lapras "Saga"!
    bersi_rb = (
        'badges = ($player ? $player.badge_count : 0)\n'
        'if badges >= 13\n'
        '  pbMessage(_INTL("Bersi Gullsong: You\'ve walked the bone sands and stood on the glass — good. I\'ve spent forty years singing half-truths for ale."))\n'
        '  pbMessage(_INTL("Bersi Gullsong: This time I\'m singing Skaldfast straight: the frost-trenches, the flood, the glass, and the bone-carters. No boasts. Just what happened."))\n'
        '  pbMessage(_INTL("Bersi Gullsong: Saga here hums the low verse whenever the glacier shifts. Stand with me by the hearth when the war\'s settled and witness the Saga of the Glass Dunes."))\n'
        'else\n'
        '  pbMessage(_INTL("Bersi Gullsong: I\'m Bersi, skald of Skaldfast. Bring me thirteen Warden Badges and boots dusted with Ossarian sand, and I\'ll sing you a war-saga with no lies in it."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bersi Gullsong (IS_SAGA_OF_THE_ICE)', 'at': [34, 31],
        'pages': [{'graphic': {'sprite': 'NPC 28', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': bersi_rb}]}],
    })
    E.append(_follower('Saga the Lapras', [36, 31], 'LAPRAS', 'left',
                       'Lapras ("Saga") lets out a low, resonant chorus that vibrates across the frozen stones like a harp string!'))

    # Optional Garrison Sparring Battle (verified PBS trainer with +100/+200!)
    E.append(_optional_spar_npc(
        'Trencher Skarde Spar', [48, 34], 'trainer_ISENMAR_SOLDIER_M', 'left',
        'ISENMAR_TRENCHER', 'Skarde',
        'Hird-Trencher: East wall\'s holding, but the recruits are stiff from the cold! Care to sharpen your team on a real Skaldfast winter drill?',
        'Hird-Trencher: Now THAT melts the rime off a shield! The Thane\'s lucky you\'re walking these walls.',
        'Hird-Trencher: Keep your cloak dry — dragonfire runs don\'t wait for anyone.'
    ))

    # Field Medic (Free Full Party Heal!)
    E.append(_medic_npc(
        'Skaldfast Field Medic', [47, 36], 'NPC 06', 'down',
        'Field Medic: Frostbite, cinder-burn, or just miles of glacier mud — let me warm your team up by the cauldron.',
        'Field Medic: All patched and rested! Rime Keep lies straight up the northern stairs.'
    ))

    # Canonical War-Camp Cast & Atmosphere
    E.append(_npc('Ebb-Guild Sled Captain', [15, 35], 'NPC 15', 'right', [
        'Ebb-Guild Sled Captain: Marisol\'s runners hauled grain and harpoon-shafts over the Mast Glacier with lamps shuttered.',
        'Sled Captain: If you see the bone-carters\' white banner on the Rimed Sands east of here, let them pass. Nobody shoots at a burial cart.',
    ]))
    E.append(_npc('Wall Captain', [56, 35], 'trainer_ISENMAR_SOLDIER_M', 'right', [
        'Wall Captain: Look east across the drawbridge — that\'s the Rimed Sands where our Glaceon froze Ashkaar\'s dunes a yard deep.',
        'Wall Captain: Three nights ago a Charizard wing grazed that southeast turret. Still smells like pine pitch and charcoal.',
    ]))
    E.append(_npc('Keep Gate Guard', [36, 13], 'trainer_ISENMAR_SOLDIER_M', 'down', [
        'Keep Guard: Beyond these doors lies Rime Keep, built straight over the frozen spring, and above it the Great Hall.',
        'Keep Guard: Thane Eirik\'s captains hold council inside — step lightly on the bridge.',
    ]))
    E.append(_npc('Glacier Scout', [22, 16], 'NPC 11', 'down', [
        'Glacier Scout: Skaldfast is the oldest fastness in Isenmar. The first thanes mortared these granite blocks with glacier melt.',
    ]))
    E.append(_follower('Garrison Mamoswine', [19, 32], 'MAMOSWINE', 'right',
                       'Mamoswine stomps its frosty tusks firmly against the sled-yard snow, ready to haul supply runners across the ice!'))
    E.append(_follower('Rampart Glaceon', [54, 33], 'GLACEON', 'right',
                       'Glaceon shivers with crystalline frost, glazing the eastern rampart stones against dragonfire!'))

    # Signs & Collectibles
    _stamp_into(m, W, H, 'pf_signpost', 43, 31, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_signpost', 69, 37, solid=True, top_rows=1)
    E.append(_sign('Skaldfast Courtyard Sign', [43, 32],
                   'SKALDFAST — OUTER WALLS (Isenmar Border Fortress). ↑ Rime Keep & Great Hall (922) · ← Mast Glacier · → The Rimed Sands (920).'))
    E.append(_sign('Breached Siege Gate Plaque', [69, 38],
                   'EASTERN BREACH — CAUTION: Active front toward The Rimed Sands (920). Watch for Ashkaar sorties and frozen trench-lines.'))
    E.append(_item_ball([56, 24], 'NEVERMELTICE', 'Item 921 NeverMeltIce'))
    E.append(_item_ball([20, 43], 'ICYROCK', 'Item 921 IcyRock'))
    E.append(_item_ball([58, 15], 'FULLRESTORE', 'Item 921 FullRestore'))
    E.append(_hidden_item([75, 40], 'MAXREVIVE', 'Hidden 921 MaxRevive'))

    # Seal decorative building doors & signposts so 0 passguard / over_trigger warnings!
    seal_pts = [
        (23, 11), (58, 11), (15, 30), (15, 44), (25, 44), (48, 43), (25, 28), (47, 28),
        (43, 32), (69, 38),
    ]
    _seal_cells(Lr, TID_SNOW, seal_pts)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_SNOW, E, start=(39, 13), label='921 Skaldfast - Outer Walls',
        check_rubric=True, outdoor=True,
        must_be_clear=[(39, 11), (39, 13), (78, 35), (79, 35), (1, 35), (0, 35)],
    )

    spec = {
        'id': 921,
        'name': 'Skaldfast - Outer Walls',
        'parent': 920,
        'bgm': 'Ingido Plateau',
        'field': 'SNOWY_MOUNTAIN',
        'tone': [6, 4, 14, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Weather': ['Snow', 25],
            'MapPosition': SKALD_POS,
            'BattleBack': 'snow',
        },
        'biome': 'snow',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    _write_spec(921, Lr, spec, '921_skaldfast_outer_walls.yaml',
                '# GENERATED by mapgen/layouts/batch6c_war_fortresses.py (Batch 6C): 921 Skaldfast - Outer Walls (80x60, TS 52, :SNOWY_MOUNTAIN).\n')
    return Lr


# =================================================================================================
# 2. MAP 922 — SKALDFAST - RIME KEEP (68x54, TS 52 PF Rejuv Snow, Outdoor, :FROZEN_LAKE)
# =================================================================================================
def build_922():
    """Skaldfast - Rime Keep: Isenmar's inner frozen citadel built over a deep glacial spring fissure!
    Features a dramatic centered Bastion Bridge (cx=34) spanning the glowing 14-row glacial fissure,
    twin frozen-spring waterfalls, West Prison-Tower holding the Dominar's nephew (:war_prisoner),
    East Anja Frost-Gauge Shrine, and towering North Great Hall Citadel -> 923!"""
    W, H = 68, 54
    cx = 34
    rng = random.Random(92202)
    kdict = {1: 'shs5_b6c', 2: 'rw5_b6c', 3: 'rw5_b6c', 'default': 'shs5_b6c'}
    m = K.RMap(W, H, TID_SNOW, seed=92202, water='KristilineWatersFrozen', kit=kdict)
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'i': ('KristilineWatersFrozen', 'rejuvenation'),
        'd': ('Packed Snow', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Centered Inner Citadel Split by a Deep Glacial Spring Fissure ---
    # ht=0: Deep Glacial Fissure spanning y=24..37 across the middle of the keep + flanking cliff moat!
    # ht=1: South Outer Keep Courtyard (y=38..53, x=10..58) & Mid Citadel Flanks (y=15..24, x=6..62)
    # ht=2: North Sovereign Great Hall Acropolis (y=0..15, x=14..54) + West Prison Crag & East Spring Shrine!
    m.ht[:] = 0
    m.ht[0:16, 12:56] = 2          # North Great Hall Acropolis (5-row fortress retaining wall!)
    m.ht[16:25, 6:62] = 1          # North Citadel Bastion Promenade (West Prison-Keep + East Spring Shrine!)
    m.ht[38:54, 10:58] = 1         # South Arrival Forecourt (from 921 Skaldfast Outer Walls!)
    m.ht[40:49, 10:18] = 1
    m.ht[40:49, 50:58] = 1
    # Organic curved shoulders
    m.ht[38:41, 10:14] = 0
    m.ht[38:41, 54:58] = 0
    m.ht[50:54, 10:18] = 0
    m.ht[50:54, 50:58] = 0

    # Grand Symmetric 5-Row Citadel Stairs (centered on cx=34!)
    m.stairs(31, 15, w=6, n=5)     # Central Sovereign Approach Stair (x=31..36, ht=2 -> ht=1!)
    m.stairs(16, 15, w=4, n=5)     # West Keep Stair
    m.stairs(48, 15, w=4, n=5)     # East Keep Stair

    m.cls[:] = 'w'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Paint Deep Glacial Fissure (`Still water snow` outer shelves + `Sea deep` abyssal spring core cleanly below waterfalls!)
    fissure = (m.ht == 0)
    _paint_auto_mask(m, fissure, 'Still water snow', 'reborn', cls_char='w')
    abyss = np.zeros((H, W), dtype=bool)
    abyss[30:36, 10:58] = True
    abyss &= fissure
    _paint_auto_mask(m, abyss, 'Sea deep', 'rejuvenation', cls_char='W')
    # Ice shelves clinging to outer rim (y=0..18, x=0..6 and x=62..67)
    rim_ice = np.zeros((H, W), dtype=bool)
    rim_ice[0:24, 0:6] = True
    rim_ice[0:24, 62:68] = True
    rim_ice &= fissure
    _paint_auto_mask(m, rim_ice, 'KristilineWatersFrozen', 'rejuvenation', cls_char='i')

    # Value-Separated Citadel Paving (Packed Snow + Crisp Snow)
    snow_t = SNOW_BASE
    pack_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            is_axe = (
                (31 <= x <= 36 and 10 <= y <= 53) or
                (15 <= x <= 52 and 20 <= y <= 23) or
                (18 <= x <= 49 and 42 <= y <= 46)
            )
            if is_axe:
                m.L[0, y, x] = pack_t
                m.cls[y, x] = 'd'
            else:
                m.L[0, y, x] = snow_t
                m.cls[y, x] = '.'

    # HERO SETPIECE: Wide Elevated Central Bastion Bridge spanning the Glacial Fissure (x=31..36, y=24..38)!
    br_rects = []
    br_rects.append(_paint_bridge_v(m, 31, 36, 24, 38, style='fw'))
    # Secondary narrow West & East Maintenance Catwalks for rich loop exploration (optional side vistas!)
    br_rects.append(_paint_bridge_v(m, 19, 21, 24, 38, style='fw'))
    br_rects.append(_paint_bridge_v(m, 46, 48, 24, 38, style='fw'))

    # --- 2. Towering Citadel Architecture (Mathematically Centered on cx=34!) ---
    b_rects = []
    # North Great Hall Portal Facade (`gt_gate6` centered: x=28..39 -> arch x=31..36, y=10!)
    _stamp_into(m, W, H, 'gt_gate6', 28, 3, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 24, 4, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 41, 4, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wb_long2', 14, 5, solid=True, top_rows=2, record_bldg=b_rects)   # West Council Wing
    _stamp_into(m, W, H, 'wb_long2', 46, 5, solid=True, top_rows=2, record_bldg=b_rects)   # East Council Wing

    # West Prison-Tower Keep (Dominar's nephew held here during :war_prisoner!)
    _stamp_into(m, W, H, 'wb_short', 8, 16, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 6, 17, solid=True, top_rows=2, record_bldg=b_rects)
    # East Frozen Spring Shrine & Watchtower
    _stamp_into(m, W, H, 'wb_hut', 54, 17, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 59, 17, solid=True, top_rows=2, record_bldg=b_rects)

    # South Arrival Forecourt Guardhouses
    _stamp_into(m, W, H, 'wb_hut', 12, 40, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wb_hut', 51, 40, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 23, 46, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 42, 46, solid=True, top_rows=2, record_bldg=b_rects)

    # Cascading Frozen-Spring Waterfalls plunging into the glacial fissure (`fw_fall` 4x5)
    _stamp_into(m, W, H, 'fw_fall', 25, 24, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'fw_fall', 39, 24, solid=True, top_rows=2)

    # Symmetric Braziers, Banners, Anja's Frost-Gauge Instruments & Prison Bars!
    for bx, by in ((27, 9), (40, 9), (29, 21), (38, 21), (29, 39), (38, 39), (29, 49), (38, 49)):
        _stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for bx, by in ((26, 12), (41, 12), (28, 42), (39, 42)):
        _stamp_into(m, W, H, 'wr_ban_ise', bx, by, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_bellpost', 52, 20, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_tripod', 50, 22, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_whalebone', 16, 44, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_whalebone', 50, 44, solid=True, top_rows=1)

    # Dense Winter Spruce Borders framing outer flanks
    fmask = np.zeros((H, W), dtype=bool)
    fmask[0:10, 6:13] = True
    fmask[0:10, 55:62] = True
    fmask[46:54, 18:24] = True
    fmask[46:54, 44:50] = True
    _put_winter_forest_border(m, W, H, fmask, rng)
    _dress_snow_terrain(m, W, H, rng)

    Lr = RC.resolve(m.L, TID_SNOW)
    _fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Bridge Under-Shadows! ---
    avoid = [(x, y) for x in range(31, 37) for y in (10, 11, 52, 53)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SNOW,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=br_rects,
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
    print(f'  [922 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events & Canon Story Hooks ---
    E = []
    # Live South Gate -> 921 Skaldfast - Outer Walls (39, 13, 'down')
    _warp_strip(E, 'South to Outer Walls', [(x, 53) for x in range(31, 37)], 921, 39, 13, 'down', se='Door exit')
    # Live North Great Hall Portal -> 923 Skaldfast - Great Hall (18, 25, 'up')
    _warp_strip(E, 'Portal to Great Hall', [(x, 10) for x in range(31, 37)], 923, 18, 25, 'up', se='Door enter')

    # Canon :war_prisoner Lore Hook (West Prison-Keep Bastion)
    E.append(_npc('Rime Keep Jailer', [14, 22], 'trainer_ISENMAR_SOLDIER_M', 'down', [
        'Rime Keep Jailer: Inside that frost-iron turret sits the Dominar\'s own nephew — taken in a raid on the western dunes.',
        'Jailer: Thane Eirik gave strict orders: warm hearth, hot salt-fish, and an iron latch. If Ashkaar holds Warden Anja, we hold a prince to trade.',
    ]))
    E.append(_npc('Ashkaar Hostage Window', [11, 22], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Captive Prince (from the iron grate): Tell my uncle the food is terrible and the fish smells like glacier mud — and tell Warden Anja I didn\'t drop her notebooks.',
    ]))

    # Anja's Frost-Gauge Survey Station (East Spring Terrace)
    E.append(_npc('Spring-Watch Scholar', [50, 23], 'NPC 14', 'left', [
        'Spring-Watch Scholar: Warden Anja set this brass tripod here right before she rode out onto the Rimed Sands.',
        'Scholar: She said Rime Keep\'s spring hasn\'t frozen all the way to the bottom since AF 290 — something under the ice is still breathing.',
    ]))
    E.append(_npc('Bridge Hirdman', [31, 31], 'trainer_ISENMAR_SOLDIER_M', 'right', [
        'Bridge Hirdman: Look straight down over the timbers — seventy feet to the spring, and every drop is clear as blown glass.',
    ]))
    E.append(_follower('Keep Walrein', [40, 44], 'WALREIN', 'left',
                       'Walrein barks proudly across the inner courtyard, steam pluming from its whiskers into the cold air!'))

    # Signpost & Collectibles
    _stamp_into(m, W, H, 'pf_signpost', 29, 44, solid=True, top_rows=1)
    E.append(_sign('Rime Keep Plaque', [29, 45],
                   'SKALDFAST — RIME KEEP. ↑ Skaldfast Great Hall (923) · ← Hostage Watchtower · → Frozen Spring Overlook · ↓ Outer Walls (921).'))
    E.append(_item_ball([56, 23], 'ICEGEM', 'Item 922 IceGem'))
    E.append(_item_ball([17, 46], 'STARPIECE', 'Item 922 StarPiece'))
    E.append(_hidden_item([48, 12], 'PPUP', 'Hidden 922 PPUp'))

    seal_pts = [
        (16, 10), (48, 10), (11, 21), (56, 21), (14, 44), (53, 44), (29, 45),
    ]
    _seal_cells(Lr, TID_SNOW, seal_pts)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_SNOW, E, start=(34, 51), label='922 Skaldfast - Rime Keep',
        check_rubric=True, outdoor=True,
        must_be_clear=[(34, 51), (34, 53), (34, 10), (34, 12), (34, 30)],
    )

    spec = {
        'id': 922,
        'name': 'Skaldfast - Rime Keep',
        'parent': 921,
        'bgm': 'Ingido Plateau',
        'field': 'FROZEN_LAKE',
        'tone': [2, 6, 18, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 20, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Weather': ['Snow', 15],
            'MapPosition': SKALD_POS,
            'BattleBack': 'snow',
        },
        'biome': 'snow',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    _write_spec(922, Lr, spec, '922_skaldfast_rime_keep.yaml',
                '# GENERATED by mapgen/layouts/batch6c_war_fortresses.py (Batch 6C): 922 Skaldfast - Rime Keep (68x54, TS 52, :FROZEN_LAKE).\n')
    return Lr


# =================================================================================================
# 3. MAP 923 — SKALDFAST - GREAT HALL (37x29, TS 59 PF Rejuv Manor, Interior, :FROZEN_LAKE)
# =================================================================================================
def build_923():
    """Skaldfast - Great Hall: Grand mathematically symmetric (cx=18) Nordic timber-and-ice sovereign
    war hall! Features sweeping central blue/crimson carpets, 8 colonnade pillars & Isenmar banners,
    6 intact roaring hearth braziers, West Field Hospital (free heal!), East War-Council Chronicle
    alcove, central Long Armistice Table (:war_terms with Thane Eirik & Kassan's uninvited seat!),
    and elevated Northern Sovereign Dais!"""
    return _build_923_impl()


def _build_923_impl():
    """Clean implementation of 923 Skaldfast - Great Hall using exact verified NordicKeep methods."""
    from cavekit import FLOOR, TER
    W, H = 37, 29
    cx = 18
    h = NordicKeep(W, H, seed=92303, tid=TID_MANOR)
    Rb = h.room_box

    # 1. Symmetric Vaulted Nordic Hall (cx=18) with Elevated Northern Sovereign Dais & Flanking Wings
    # Elevated Northern Sovereign Dais (TER, x=11..25, y=3..9 -> back wall y=2..4, dais floor y=5..8, stairs y=9..11!)
    Rb(11, 3, 25, 9, TER, 'T', 'T')
    # Central Ceremonial Sovereign Nave (FLOOR, x=11..25, y=10..26 -> open floor y=12..26!)
    Rb(11, 10, 25, 26, FLOOR, 'T', 'T')
    # West Field Hospital Wing (FLOOR, x=3..11, y=10..25 -> back wall y=9..11, floor y=12..25!)
    Rb(3, 10, 11, 25, FLOOR, 'T', 'N')
    # East Skald Chronicle & Tactical War-Map Wing (FLOOR, x=25..33, y=10..25 -> back wall y=9..11, floor y=12..25!)
    Rb(25, 10, 33, 25, FLOOR, 'T', 'N')
    # Centered Monumental South Entry Portal framing 3-wide exit warps (17..19, 27)!
    h.box(15, 25, 21, 27, FLOOR)

    # Architectural corner chamfers (ZERO boxy rectangle!)
    h.mass_at([
        (3, 10), (4, 10), (3, 24), (3, 25), (4, 25),
        (32, 10), (33, 10), (33, 24), (33, 25), (32, 25),
        (11, 3), (25, 3),
    ])

    # Centered 5-wide Sovereign Grand Staircase descending from Dais (x=16..20, y=9..11 -> lands y=12!)
    h.stairs(16, 9, w=5, n=3, c='.')
    h.plan_cliffs(rows=3)

    # Value-Separated Floors (Slate nave, Warm timber wings, Dark planks dais!)
    h.hall_floor(11, 5, 25, 9, 'planks')       # Northern Sovereign Dais
    h.hall_floor(12, 12, 24, 27, 'slate')      # Central Ceremonial Nave
    h.hall_floor(3, 12, 11, 25, 'walnut')      # West Field Hospital Wing
    h.hall_floor(25, 12, 33, 25, 'walnut')     # East War-Map & Skald Chronicle Wing

    # Harmonized Symmetric Carpets (Centered on cx=18!)
    h.rug('B', 16, 18, 20, 27, medallion=True)   # Sweeping North-South Royal Isenmar Blue Carpet!
    h.rug('R', 13, 13, 23, 17, medallion=False)  # Crimson Armistice Council Carpet under Long Table!
    h.rug('B', 15, 6, 21, 8, medallion=False)    # Sovereign Dais Carpet

    # 8 Intact Roaring Hearth Braziers framing the Sovereign Dais, Long Armistice Table & Ceremonial Nave (`fw_brazier`)
    braziers = [(12, 6), (24, 6), (12, 14), (24, 14), (15, 20), (21, 20), (15, 24), (21, 24)]
    for bx, by in braziers:
        h.on('fw_brazier', bx, by)

    # 8 Symmetric Nordic Colonnade Pillars (`nr_col`), Wall Sconces & Hanging Isenmar + Ashkaar War Banners!
    for py in (13, 17, 21, 24):
        h.on('nr_col', 11, py)
        h.on('nr_col', 25, py)
    # Isenmar blue standards on West/North dais; Ashkaar crimson war-banners on East council wing (`:war_terms`!)
    for bx, by in ((12, 3), (14, 3), (22, 3), (24, 3), (10, 10)):
        h.on('fw_ban_i', bx, by)
    ash_ban = 'fw_ban_e' if 'fw_ban_e' in STAMPS else 'fw_ban_i'
    for bx, by in ((26, 10), (30, 10)):
        h.on(ash_ban, bx, by)
    for sx, sy in ((13, 4), (23, 4), (16, 4), (20, 4), (5, 11), (9, 11), (27, 11), (31, 11)):
        h.late.append((2, sx, sy, P1('mn_sconce')))

    # Twin Wing Roaring Viking Hearth Fireplaces (`mn_fire_lit` 3x2)
    h.on('mn_fire_lit', 6, 11)                 # West Field Hospital Hearth
    h.on('mn_fire_lit', 28, 11)                # East Chronicle Hearth

    # Twin Overhead Chandeliers along the central axis (cx=18 -> x=17..19)
    h.on('mn_chandelier', 17, 12, z=2)
    h.on('mn_chandelier', 17, 19, z=2)

    # CENTER SETPIECE: The Long Armistice Table (x=15..21, y=14..16, dead-center on cx=18!)
    h.table(15, 14, 21, 16)
    h.late.append((2, 18, 15, P1('mn_dt_cand')))
    h.late.append((2, 16, 15, P1('mn_dt_plate')))
    h.late.append((2, 20, 15, P1('mn_dt_plate')))
    # Council Chairs (Thane's west end, Dominar's east end, Kassan's uninvited south-side seat!)
    h.on('mn_chairR_right', 14, 15)
    h.on('mn_chairR_left', 22, 15)
    h.on('mn_chair_up', 18, 17)

    # Northern Sovereign Dais High Seat, Guard Armour & Relic Coffers (cx=18!)
    h.on('mn_chairR_down', 18, 5)
    h.on('mn_armour', 15, 5)
    h.on('mn_armour', 21, 5)
    h.on('mn_candelabra', 14, 6)
    h.on('mn_candelabra', 22, 6)
    h.late.append((1, 13, 5, P1('mn_trunk')))
    h.late.append((1, 23, 5, P1('mn_trunk')))

    # West Wing: Skaldfast Field Hospital (Cots, Medicine Shelf, Healer's Station)
    for cy in (16, 20, 23):
        h.on('mn_sofa', 4, cy)
        h.on('mn_sofa', 8, cy)
    h.on('mn_books2', 4, 12)
    h.late.append((1, 9, 13, P1('mn_sideboard')))

    # East Wing: Skald's Chronicle & Tactical War-Map Table
    h.on('mn_books2', 26, 13)
    h.on('mn_books2', 31, 13)
    for tx in (28, 29, 30):
        h.late.append((1, tx, 18, P1('mn_table_s')))
    h.late.append((2, 29, 18, P1('mn_globe')))
    h.on('mn_bench', 28, 22)
    h.on('mn_armour', 32, 19)

    h.paint()
    Lr = RC.resolve(h.L, TID_MANOR)

    # Grand Map v2 Depth Pass: Interior Wall-Base AO + Colonnade Pillar & Armistice Table Directional Cast Shadows!
    import ruin_route as RR
    RR._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(17, 27), (18, 27), (19, 27), (17, 26), (18, 26), (19, 26)])
    pillar_boxes = [(11, py, 1, 2) for py in (13, 17, 21, 24)] + [(25, py, 1, 2) for py in (13, 17, 21, 24)] + [(15, 14, 7, 3)]
    Lr, sh923 = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        building_rects=pillar_boxes,
        avoid_pts=[(17, 27), (18, 27), (19, 27), (18, 25), (18, 17), (18, 6)],
        auto_detect=False,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [923 Grand v2 depthkit] shadows={sh923["total"]} ({sh923})')
    _assert_braziers_intact(Lr, TID_MANOR, braziers, '923 Skaldfast - Great Hall')

    # --- Events (Canon War Council, Field Hospital & Ch19 Armistice Table!) ---
    E = []
    # Centered 3-wide South Exit -> 922 Skaldfast - Rime Keep (34, 12, 'down')
    _warp_strip(E, 'South to Rime Keep', [(x, 27) for x in (17, 18, 19)], 922, 34, 12, 'down', se='Door exit')

    # Thane Eirik on the Sovereign Dais!
    thane_rb = (
        'ws = $game_variables[122]\n'
        'if ws >= 5\n'
        '  pbMessage(_INTL("Thane Eirik: The long table held both banners without splitting. That\'s more than half my ancestors ever managed."))\n'
        '  pbMessage(_INTL("Thane Eirik: Skaldfast stands on glacier rock. Remember what you promised when you stood on the glass."))\n'
        'else\n'
        '  pbMessage(_INTL("Thane Eirik: You\'re looking at Isenmar\'s oldest timber hall — half war-council, half field hospital."))\n'
        '  pbMessage(_INTL("Thane Eirik: If the Dominar wants our dunes, he can come sit at this table and argue over salt-fish like a civilized man. Until then, Skaldfast holds."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Thane Eirik', 'at': [18, 6],
        'pages': [{'graphic': {'sprite': 'EIRIK', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': thane_rb}]}],
    })

    # Canon Ch19 Armistice Table & Prince-Elector Kassan's Uninvited Seat (:war_terms)!
    armistice_rb = (
        'pbMessage(_INTL("THE LONG ARMISTICE TABLE — A single plank of whale-oil oak spanning Isenmar\'s seal at the west end and Ashkaar\'s crimson wax at the east."))\n'
        'if $game_variables[140] >= 8\n'
        '  pbMessage(_INTL("A porcelain dish of Ossarian dates still sits uninvited at the center chair — Prince-Elector Kassan\'s reminder that nobody signs anything about his sand without him."))\n'
        'else\n'
        '  pbMessage(_INTL("Carved tallies mark every truce and boundary signed between glacier and desert over three hundred winters."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Armistice Table Inspect', 'at': [17, 16],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': armistice_rb}]}],
    })
    E.append(_npc('Prince-Elector Kassan Envoy', [20, 18], 'KASSAN', 'up', [
        'Prince-Elector Kassan: Charming hall — drafty, smells faintly of seal-oil, and terribly short on cushions.',
        'Kassan: Should the Thane and the Dominar ever finish burning my sand, remind them I\'ve already reserved the center chair. With dates.',
    ]))

    # West Wing: Field Hospital Healer (Free Full Party Heal!) + Wounded Harpooner + Hearth Beartic
    E.append(_medic_npc(
        'Sister Astrid (Field Hospital)', [7, 15], 'NPC 06', 'down',
        'Sister Astrid: We turned the western aisle into a triage ward when the siege began. Bring your Pokémon close to the hearth — I\'ll see to every scrape.',
        'Sister Astrid: Warm, rested, and steady! Keep your mittens dry out on the keep bridge.'
    ))
    E.append(_npc('Wounded Harpooner', [6, 20], 'trainer_ISENMAR_SOLDIER_F', 'right', [
        'Wounded Harpooner: Caught a Charizard tail-draft off the eastern wall. Sister Astrid says I\'ll be back on my sled by Friday.',
    ]))
    E.append(_follower('Hospital Beartic', [6, 14], 'BEARTIC', 'down',
                       'Beartic rumbles gently beside the field-hospital hearth, keeping ice-packs chilled for burn dressings!'))

    # East Wing: War-Map Chronicle Clerk & Tactical Map
    E.append(_npc('War-Council Skald-Clerk', [28, 19], 'NPC 28', 'up', [
        'Skald-Clerk: Here\'s the western front on lacquer: Skaldfast here on the glacier snout, our white trenches on the Rimed Sands, the Steamline between, and Ashkaar\'s Siege Camp east.',
        'Skald-Clerk: And far to the northeast on Ashkaar\'s coast — Cinder Cape Warfort, launching supply dragons across the Ember Sea.',
    ]))
    E.append(_npc('Hirdman Banner-Bearer', [14, 19], 'trainer_ISENMAR_SOLDIER_M', 'right', [
        'Banner-Bearer: Every king\'s envoy who enters this hall walks beneath the old glacier standards first.',
    ]))

    # Collectibles
    E.append(_item_ball([13, 6], 'EXPCANDYXL', 'Item 923 ExpCandyXL'))
    E.append(_item_ball([23, 6], 'MAXELIXIR', 'Item 923 MaxElixir'))
    E.append(_hidden_item([31, 23], 'STARPIECE', 'Hidden 923 StarPiece'))

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(18, 25), label='923 Skaldfast - Great Hall',
        check_rubric=False, outdoor=False,
        must_be_clear=[(18, 25), (18, 27), (18, 18), (18, 10), (18, 8)],
    )

    spec = {
        'id': 923,
        'name': 'Skaldfast - Great Hall',
        'parent': 922,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Theme - Accord', 'bgs': ''},
        'field': 'FROZEN_LAKE',
        'tone': [8, 2, -6, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': SKALD_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(923, Lr, spec, '923_skaldfast_great_hall.yaml',
                '# GENERATED by mapgen/layouts/batch6c_war_fortresses.py (Batch 6C): 923 Skaldfast - Great Hall (37x29, TS 59, :FROZEN_LAKE).\n')
    return Lr


# =================================================================================================
# 4. MAP 927 — CINDER CAPE WARFORT (80x60, TS 61 PF Rejuv Forge, Outdoor, :VOLCANIC)
# =================================================================================================
def build_927():
    """Cinder Cape Warfort: Ashkaar's monumental volcanic basalt coastal staging fortress perched on
    the northeast Cape of Cinders overlooking the dark Ember Sea!
    Features:
      - 3-Tier volcanic basalt & iron terraces sculpted with 5-row cliffs (`cvA5_b6c` & dry `rw5_b6c`)
      - Blazing `PF Magma` volcanic moat channels crossed by riveted iron-grate drawbridges + dark
        `RJ Sea deep` Ember Sea cliffs ringing the east & northeast shoreline!
      - Cantilevered East Dragon Launch Ramps with roaring landing braziers, Ashkaar crimson standards,
        and perched Charizard & Salamence!
      - Towering North Citadel Keep (`cv_lantern` 12x9 + twin `gt_tower`s + `wr_wartent` Dominion logistics
        command tent), Arsenal Staging Courtyard, and South-West Iron Siege Gatehouse (`gt_gate6` 12x8)
        -> guarded 673 The Wyrmtongue!
      - `depthkit.py` directional NW-key-light cast shadows, cliff-foot AO & bridge under-shadows!"""
    W, H = 80, 60
    rng = random.Random(92704)
    kdict = {1: 'cvA5_b6c', 2: 'cvA5_b6c', 3: 'cvA5_b6c', 'default': 'cvA5_b6c'}
    m = K.RMap(W, H, TID_FORGE, seed=92704, water='Sea deep', kit=kdict)
    m.auto = {
        'w': ('Sea deep', 'rejuvenation'),
        'm': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Volcanic Basalt Cape Promontory ---
    # ht=0: Dark Ember Sea (East x=64..79 & North-East x=50..79, y=0..12) + Glowing Magma Moat!
    # ht=1: South-West Siege Gatehouse Approach (x=6..36, y=42..59) + Central Arsenal Courtyard (x=8..58, y=22..44)
    # ht=2: North Citadel Keep Acropolis (x=14..54, y=2..21) + East Cantilevered Dragon Launch Cape (x=48..65, y=14..36)!
    m.ht[:] = 0
    # North Citadel Keep & Logistics Acropolis (ht=2)
    m.ht[2:22, 12:52] = 2
    m.ht[14:37, 46:65] = 2         # East Elevated Dragon Launch Cape overlooking the Ember Sea!
    # Sculpt organic cape edges
    m.ht[2:6, 46:52] = 0
    m.ht[14:17, 62:65] = 0
    m.ht[34:37, 62:65] = 0

    # Central Lava-Lit Siege Courtyard & Arsenal Foundry (ht=1)
    m.ht[22:45, 8:46] = 1
    m.ht[37:49, 44:62] = 1         # SE Coastal Overlook Terrace above the Ember Sea!
    m.ht[45:60, 14:36] = 1         # SW Iron Siege Gatehouse & Wyrmtongue Causeway (south exit x=22..27, y=59!)
    # Carve internal glowing Magma Moat channel separating South Gate Forecourt (y=45..59) from Central Courtyard (y=22..38)!
    m.ht[39:44, 12:44] = 0         # Blazing interior Magma Moat (crossed by Twin Iron Grate Bridges!)
    # Carve curved western caldera rim
    m.ht[22:26, 8:11] = 0
    m.ht[45:49, 58:62] = 0

    # Grand 5-Row Basalt Fortress Stairs (ylip = last high row!)
    m.stairs(28, 21, w=6, n=5)     # Central Citadel Grand Stair (ht=2 -> ht=1, aligned with cv_lantern Keep!)
    m.stairs(16, 21, w=4, n=5)     # West Arsenal Bastion Stair
    m.stairs(50, 36, w=5, n=5)     # SE Overlook -> Dragon Launch Cape Stair (ht=2 -> ht=1!)

    m.cls[:] = 'w'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Paint Ember Sea (outer East/NE/South water) + Glowing Interior Volcanic Magma Moats (`PF Magma`)!
    sea_mask = (m.ht == 0)
    _paint_auto_mask(m, sea_mask, 'Sea deep', 'rejuvenation', cls_char='w')

    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[39:44, 12:44] = True      # Interior Courtyard Lava Moat!
    magma_mask[2:45, 0:8] = True         # West Volcanic Caldera Lava River!
    magma_mask[44:60, 0:14] = True       # SW Lava Trench!
    magma_mask[0:4, 0:46] = True         # North Caldera Lava Rim!
    magma_mask &= sea_mask
    _paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='m')

    # Value-Separated Volcanic Basalt & Forged-Steel Paving (L0 direct!)
    # Tier 2 (Keep & Launch Cape): light ashlar ironstone (`T_f0..3`), Tier 1: darker volcanic slate (`A_f0..3` / `Q_f0..3`)!
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_road = (
                (22 <= x <= 27 and 44 <= y <= 59) or         # South Siege Gate Causeway
                (28 <= x <= 33 and 14 <= y <= 38) or         # Central Citadel Processional Spine
                (14 <= x <= 55 and 29 <= y <= 33) or         # Main East-West Arsenal Avenue
                (52 <= x <= 64 and 20 <= y <= 28)            # Dragon Launch Deck Runway!
            )
            if h == 2:
                if is_road:
                    m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4]
                else:
                    m.L[0, y, x] = t_steel[(x * 5 + y * 3) % 4]
            else:
                if is_road:
                    m.L[0, y, x] = t_steel[(x * 3 + y * 7) % 4]
                else:
                    m.L[0, y, x] = t_ash[(x * 7 + y * 5) % 4]

    # Riveted Iron-Grate Drawbridges over the Blazing Magma Moat + Cantilevered East Dragon Launch Ramps over the Ember Sea!
    br_rects = []
    br_rects.append(_paint_bridge_v(m, 23, 26, 38, 45, style='grate'))   # Main West Lava-Moat Iron Drawbridge!
    br_rects.append(_paint_bridge_v(m, 36, 39, 38, 45, style='grate'))   # East Arsenal Lava-Moat Iron Drawbridge!
    # Twin Cantilevered Dragon Launch Ramps jutting out over the dark Ember Sea (x=65..74)!
    br_rects.append(_paint_bridge_h(m, 64, 74, 18, 21, style='grate'))   # North Dragon Launch Ramp!
    br_rects.append(_paint_bridge_h(m, 64, 74, 28, 31, style='grate'))   # South Dragon Launch Ramp!

    # --- 2. Towering Ashkaar Volcanic Warfort Skyline (1:2:3 Height Ratio!) ---
    b_rects = []
    # Tier 2 HERO LANDMARK: Warfort Citadel Keep (`cv_lantern` 12x9) flanked by twin basalt watchtowers & Command Pavilion!
    _stamp_into(m, W, H, 'cv_lantern', 25, 6, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 21, 8, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 38, 8, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wr_wartent', 14, 10, solid=True, top_rows=1, record_bldg=b_rects)  # Dominion Logistics Tent
    _stamp_into(m, W, H, 'gt_tower', 44, 9, solid=True, top_rows=2, record_bldg=b_rects)     # Launch Control Watchtower
    _stamp_into(m, W, H, 'gt_tower', 56, 14, solid=True, top_rows=2, record_bldg=b_rects)    # NE Cape Beacon Tower

    # Tier 0/1 HERO GATE: South-West Iron Siege Gatehouse (`gt_gate6` 12x8 at x=19..30, y=47..54 -> open arch x=22..27, y=54!)
    _stamp_into(m, W, H, 'gt_gate6', 19, 47, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 15, 49, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 32, 49, solid=True, top_rows=2, record_bldg=b_rects)

    # Central Arsenal & Siege Foundry Structures
    _stamp_into(m, W, H, 'wr_tent_r', 12, 27, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wr_tent_r', 12, 34, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wr_trebuchet', 40, 27, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_supply', 19, 27, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_supply', 35, 34, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_rack', 17, 34, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_pump', 47, 42, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'sh_campfire', 29, 34, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'wr_telegraph', 55, 41, solid=True, top_rows=2)

    # Basalt Sea Stacks & Volcanic Crags rising from the dark Ember Sea!
    for sx, sy, stn in ((74, 8, 'pf_seastack'), (68, 11, 'pf_seastack2'), (75, 23, 'pf_seastack'),
                        (70, 39, 'pf_seastack2'), (75, 48, 'pf_seastack'), (64, 52, 'pf_seastack2'), (46, 53, 'pf_seastack')):
        _stamp_into(m, W, H, stn, sx, sy, solid=True, top_rows=2)

    # Blazing Landing Braziers & Ashkaar Crimson War-Standards framing Ramps, Keep & Gatehouse!
    for bx, by in ((24, 14), (37, 14), (21, 54), (28, 54), (22, 37), (27, 37),
                   (63, 17), (63, 22), (63, 27), (63, 32), (73, 17), (73, 32)):
        _stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for bx, by in ((23, 17), (38, 17), (18, 49), (31, 49), (58, 23), (58, 26)):
        _stamp_into(m, W, H, 'wr_ban_ash', bx, by, solid=True, top_rows=2)

    # Volcanic Ember/Ash Crust Texture & Sandbag Battlements (raises L2% cleanly for rubric: true!)
    for px in range(47, 56):
        if m.L[1, 46, px] == 0 and not m.taken[46, px]:
            m.L[1, 46, px] = P1('wr_sandbags')
            m.taken[46, px] = True
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if rng.random() < 0.20:
                m.L[1, y, x] = embers[(x * 7 + y * 11) % len(embers)]

    Lr = RC.resolve(m.L, TID_FORGE)
    _fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Iron Bridge Shadows! ---
    avoid = [(x, y) for x in range(22, 28) for y in (54, 55, 58, 59)] + \
            [(x, y) for x in range(28, 34) for y in (20, 21, 22)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=br_rects,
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
    print(f'  [927 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events & Canonical Ashkaar Staging Lore ---
    E = []
    # South-West Causeway Exit -> guarded 673 The Wyrmtongue
    _warp_strip(
        E, 'South Road to Wyrmtongue', [(x, 59) for x in range(22, 28)],
        673, 32, 2, 'down', se='Door exit',
        blocked='Legion Gate-Guard: The Wyrmtongue basalt causeway south to Glasswake is under heavy dragon-supply traffic. Only couriers and Wardens may pass once the road clears!'
    )

    # Optional Ashkaar Garrison Sparring Duel (verified PBS trainer with +100/+200!)
    E.append(_optional_spar_npc(
        'Launch-Master Ilka Spar', [57, 25], 'trainer_ASHKAAR_SOLDIER_F', 'left',
        'COOLTRAINER_F', 'Ilka',
        'Dragon-Flight Captain: You walked all the way up the basalt ramps of Cinder Cape Warfort! Care to test your heat-tolerance in a volcanic deck bout?',
        'Dragon-Flight Captain: Fired in clean iron! No wonder Warden Sigrun talks about you.',
        'Dragon-Flight Captain: Stand clear of the east grates when the Charizard wings take off!'
    ))

    # Warfort Field Medic (Free Full Party Heal!)
    E.append(_medic_npc(
        'Legion Cinder-Medic', [20, 34], 'NPC 06', 'down',
        'Legion Medic: Ash-dust clogs lungs and burns paws fast out on the cape. Let me cool your Pokémon down.',
        'Legion Medic: Fit for the flight deck! Watch your footing on the iron grates over the magma channel.'
    ))

    # Canonical NPCs & Perched Ashkaar War-Dragons!
    E.append(_npc('Warfort Quartermaster', [31, 16], 'trainer_ASHKAAR_SOLDIER_F', 'down', [
        'Quartermaster: Every dragon-barge, siege sling, and coal-sack bound for the Ashkaar Siege Camp in Ossaria stages right here on Cinder Cape.',
        'Quartermaster: From these basalt cliffs we see straight across the Ember Sea — and west all the way to the smoke over Glasswake.',
    ]))
    E.append(_npc('Siege Gate Sentry', [24, 52], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Sentry: Cinder Cape Warfort — the Dominion\'s northeast iron fist. State your business and mind the molten moat.',
    ]))
    E.append(_npc('Dragon-Handler', [61, 20], 'NPC 25', 'right', [
        'Dragon-Handler: Both cantilevered iron ramps catch the updraft off the Ember Sea. A Salamence leaps off that edge and hits cloud-height in six heartbeats.',
    ]))
    E.append(_npc('Signal Telegrapher', [54, 43], 'NPC 18', 'up', [
        'Signal Telegrapher: Clack-clack-clack — supply tally from Glasswake\'s furnaces, and a coded dispatch from the Dominar\'s Command Pavilion on the bone sands.',
    ]))
    E.append(_follower('Cape Charizard', [70, 19], 'CHARIZARD', 'right',
                       'Charizard flares its wings over the Ember Sea updraft, tail-flame roaring orange against the dark basalt!'))
    E.append(_follower('Cape Salamence', [70, 29], 'SALAMENCE', 'right',
                       'Salamence crouches along the cantilevered iron launch ramp, gazing west toward Ossaria\'s distant smoke!'))
    E.append(_follower('Arsenal Torkoal', [33, 35], 'TORKOAL', 'left',
                       'Torkoal puffs thick amber furnace-smoke beside the siege bonfire, warming the iron drawbridge chains!'))

    # Signposts & Collectibles
    _stamp_into(m, W, H, 'pf_signpost', 28, 46, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_signpost', 60, 25, solid=True, top_rows=1)
    E.append(_sign('Cinder Cape Gate Sign', [28, 47],
                   'CINDER CAPE WARFORT — Ashkaar Dragonfire Dominion Staging Fortress. ↑ Citadel Keep & Logistics · → Ember Sea Dragon Launch Ramps · ↓ The Wyrmtongue (673).'))
    E.append(_sign('Launch Ramp Warning', [60, 26],
                   'DRAGON LAUNCH DECK — Clear all iron grates during updraft launches. Look east across the Ember Sea.'))
    E.append(_item_ball([73, 20], 'DRAGONFANG', 'Item 927 DragonFang'))
    E.append(_item_ball([15, 16], 'HEATROCK', 'Item 927 HeatRock'))
    E.append(_item_ball([56, 44], 'CHARCOAL', 'Item 927 Charcoal'))
    E.append(_hidden_item([43, 32], 'FIREGEM', 'Hidden 927 FireGem'))

    seal_pts = [
        (31, 14), (16, 13), (28, 47), (60, 26),
    ]
    _seal_cells(Lr, TID_FORGE, seal_pts)
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_FORGE, E, start=(25, 57), label='927 Cinder Cape Warfort',
        check_rubric=True, outdoor=True,
        must_be_clear=[(25, 57), (25, 59), (25, 54), (30, 22), (71, 20), (71, 30)],
    )

    spec = {
        'id': 927,
        'name': 'Cinder Cape Warfort',
        'parent': 924,
        'bgm': 'Ingido Plateau',
        'field': 'VOLCANIC',
        'tone': [16, -2, -14, 8],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': CINDER_POS,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    _write_spec(927, Lr, spec, '927_cinder_cape_warfort.yaml',
                '# GENERATED by mapgen/layouts/batch6c_war_fortresses.py (Batch 6C): 927 Cinder Cape Warfort (80x60, TS 61, :VOLCANIC).\n')
    return Lr


def build_all():
    print('=== Building Batch 6C Part A: Rival War Fortresses (921, 922, 923, 927) ===')
    out = {}
    out[921] = build_921()
    out[922] = build_922()
    out[923] = build_923()
    out[927] = build_927()
    print('=== Part A COMPLETE (4/4 War Fortress maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
