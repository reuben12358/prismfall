#!/usr/bin/env python3
"""mapgen/layouts/act4_drowned_descent.py — Act IV Batch 6B (Part A): The Drowned Road Descent
(6 Maps: 832 The Brink, 820 The Hanging Stair, 830 Midstair, 831 Midstair PC, 828 Ironbloom, 821 The Drownings).

Companion module `mapgen/layouts/act4_sunken_aurelia.py` builds the 4 Sunken Seabed & Aurelia Palace Climax
maps (822 Under the Drownings, 824 Aurelia - Drowned Spires, 825 Aurelia - Air Halls, 826 Aurelia - Gilded Throne Vault).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 4-6 row curved/stepped cliffs & retaining walls (never flat 2-row bars)
  - `depthkit.py` directional NW-key-light cast ground shadows, bridge under-shadows & continuous 100% cliff-foot AO
    with mathematically verified ZERO passability regressions
  - Value-separated elevation tiers & 1:2:3 tall staggered skylines
  - Bespoke 21x16 regional Pokémon Center (`831`) via `pckit.py` (Zenith-brass / Nadir-slate skin, 0px void)
  - Exact inbound warp coordinate parity with certified neighbor maps (`400 Cogsworth`, `420 Underveil`)
  - 100% 1-to-1 DeepWater Dive trench parity between `821 The Drownings` and `822 Under the Drownings`

Run:
    /usr/bin/python3 -I mapgen/layouts/act4_drowned_descent.py
"""
import math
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
import pckit as PCK
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_CITY = 55    # PF Rejuv City: 821 The Drownings (Ocean, Sea deep tag=5 Dive!, Sand shore_2, DirtDark mud, Saltmere Flags/Cobbles)
TID_LUMEN = 60   # PF Rejuv Lumen: 832 The Brink, 820 The Hanging Stair, 830 Midstair, 828 Ironbloom
TID_INT = 34     # Prismfall Interior: 831 Midstair Pokémon Center (21x16 via pckit.py)
VOID34 = 5437

# Canonical Act IV Ch17 Flags (design/FLAGS.md)
V_STORY_ACT = 101
V_STORY_CHAPTER = 102
V_CH16_STEP = 137
V_CH17_STEP = 138
S_CH16_PURGE = 146
S_CH17_AURELIA_DONE = 147
S_CH17_SHARD_NAMED = 148
S_CH17_NADIR_INDEP = 149

# Local Batch 6B Switches (reserved 720..735 — 100% free repo-wide!)
S_ROOK_MIDSTAIR_DONE = 720   # 830 Rook's Ch17 goodbye scene completed
S_LIFT_STRIKE_DONE = 721     # 830 NA_LIFT_STRIKE union settlement completed
S_SLIVER_BRINK = 722         # 832 Glassfall Sliver #1 (Brink cairn)
S_SLIVER_STAIR = 723         # 820 Glassfall Sliver #2 (Scrap-tower summit)
S_SLIVER_SEABED = 724        # 822 Glassfall Sliver #4 (Sunken barge seabed)
S_SLIVER_IRONBLOOM = 725     # 828 Glassfall Sliver #5 (Ironbloom heart)

# Midstair HealingSpot (walkable plaza directly south of cv_pc door on 830)
MIDSTAIR_POS = [0, 19, 17]
MIDSTAIR_HEAL_SPOT = [830, 32, 23]

# Shared 1-to-1 Dive Trench Rectangles (821 The Drownings <-> 822 Under the Drownings)
# ALL coordinates strictly inside 822's 66x54 walkable seabed canyon!
# Format: (x0, y0, x1, y1) inclusive
DROWN_DIVE_ZONES = [
    (12, 27, 17, 32),   # West Sunken Hull Trench -> 822 West Wreckage & Barge Sliver
    (28, 30, 34, 35),   # Central Aqueduct Trench -> 822 Central Ruined Colonnade
    (46, 26, 51, 31),   # East Shrine Trench      -> 822 East Drowned Shrine (Waterium Z)
]

# Register Tall 4-6 Row Curved/Stepped Cliff Kits for Batch 6B
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_b6b')
DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_b6b')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_b6b')
_rw5['vines'] = None
_rw6 = DK.extend_cliff_rows('rw', total_rows=6, register_as='rw6_b6b')
_rw6['vines'] = None
_rw4 = DK.extend_cliff_rows('rw', total_rows=4, register_as='rw4_b6b')
_rw4['vines'] = None
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_b6b')


# =================================================================================================
# Shared Helpers (Transfers, Events, Stamping, Bridges, Ruby Syntax, Anti-P0 Strict Verifier)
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


def _npc(name, at, sprite, direction, lines, move='fixed'):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': direction},
            'trigger': 'action', 'move': move,
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _item_ball(at, item_id, name=None):
    return {'type': 'item', 'name': name or f'Item {item_id}', 'at': list(at), 'item': item_id}


def _hidden_item(at, item_id, name=None):
    return {'type': 'item', 'name': name or f'Hidden {item_id}', 'at': list(at), 'item': item_id, 'hidden': True}


def _mega_stone_event(map_id, at, stone_sym, hint_text, found_text, done_text, req_badges=15, name=None):
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{stone_sym})\n'
        '  got = if defined?(pf_mega_stone)\n'
        f'    pf_mega_stone(:{stone_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif $bag.has?(:{stone_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name or f'Mega Stone {stone_sym}',
        'at': list(at),
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': [{'script': sc}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True,
             'commands': [done_text]},
        ],
    }


def _sliver_event(switch_id, sliver_num, at, intro_text, claim_text, done_text, name=None):
    sc = (
        f'if $game_switches[{switch_id}]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{intro_text}"))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{switch_id}] = true\n'
        f'  pbMessage(_INTL("{claim_text}"))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name or f'Glassfall Sliver {sliver_num}',
        'at': list(at),
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'if': {'switch': switch_id}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _trainer_event(name, at, sprite, direction, ttype, tname, intro, after, field=None, sight=4):
    """Standard sight-or-talk trainer event backed by verified PBS trainer with +100/+200 variants."""
    ev = {
        'type': 'trainer',
        'name': name,
        'at': list(at),
        'sprite': sprite,
        'dir': direction,
        'sight': sight,
        'trainer': [ttype, tname],
        'intro': intro,
        'after': after,
    }
    if field:
        ev['field'] = field
    return ev


def _stamp_into(m, W, H, name, x, y, solid=True, top_rows=None, copy_l0=False, record_bldg=None):
    """Stamp a PF Rejuv stamp directly into m.L cleanly (optional building rect tracking for depthkit)."""
    st = STAMPS[name]
    ly = st['layers']
    sh, sw = len(ly[0]), len(ly[0][0])
    zs = (0, 1, 2) if copy_l0 else (1, 2)
    for dy in range(sh):
        for dx in range(sw):
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            for sz in zs:
                t = int(ly[sz][dy][dx])
                if t:
                    tz = sz
                    if top_rows is not None and sz == 1 and dy < top_rows:
                        tz = 2
                    m.L[tz, yy, xx] = t
            if copy_l0:
                m.L[1, yy, xx] = 0
            if solid and (ly[1][dy][dx] or ly[2][dy][dx]):
                m.taken[yy, xx] = True
    if record_bldg is not None:
        record_bldg.append((x, y, sw, sh))
    return (sw, sh)


def _paint_rail_h(m, x0, x1, y, style='lm'):
    """Paint a crisp horizontal Zenith brass/marble railing (`lm_railing_w/m/e`) on L1."""
    tw = P1('lm_railing_w') if style == 'lm' else P1('rw_rail_w')
    tm = P1('lm_railing_m') if style == 'lm' else P1('rw_rail_m')
    te = P1('lm_railing_e') if style == 'lm' else P1('rw_rail_e')
    for x in range(x0, x1 + 1):
        if 0 <= x < m.W and 0 <= y < m.H:
            t = tw if x == x0 else (te if x == x1 else tm)
            m.L[1, y, x] = t
            m.taken[y, x] = True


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


def _paint_water_mask(m, mask, auto_name='Ocean', cls_char='w'):
    w0 = K.V(auto_name, 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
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
                       outdoor=False, must_be_clear=(), allow_surf_events=()):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:4]}'

    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'
    if outdoor:
        shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft detected!'

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    seen = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen, f'{label}: duplicate event at {pt}: {seen[pt]} vs {e.get("name")}'
        seen[pt] = e.get('name') or e.get('type')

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

    for pt in must_be_clear:
        assert B.cell_passable(Lr, ts, pt[0], pt[1]), f'{label}: arrival/key cell {pt} is BLOCKED!'
        assert pt not in solid_ev, f'{label}: arrival/key cell {pt} covered by solid event!'

    # Walk + optional Surf BFS reachability check from start
    def _is_surf(x, y):
        t0 = int(Lr[0, y, x])
        return t0 > 0 and ts['terrain_tags'][t0] in (5, 6, 7)

    q = deque([start])
    vis_walk = {start}
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis_walk:
                if B.cell_passable(Lr, ts, nx, ny) and (nx, ny) not in solid_ev:
                    vis_walk.add((nx, ny))
                    q.append((nx, ny))

    # Full walk+surf reachability (for water routes like 821)
    vis_all = set(vis_walk)
    if allow_surf_events:
        q2 = deque(vis_walk)
        while q2:
            cx, cy = q2.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis_all and (nx, ny) not in solid_ev:
                    if B.cell_passable(Lr, ts, nx, ny) or (_is_surf(nx, ny) and int(Lr[1, ny, nx]) == 0):
                        vis_all.add((nx, ny))
                        q2.append((nx, ny))

    surf_ok = set(allow_surf_events)
    for e in events:
        ex, ey = e['at']
        nm = e.get('name') or e.get('type')
        reach_set = vis_all if nm in surf_ok else vis_walk
        ok = (ex, ey) in reach_set or any((ex + dx, ey + dy) in reach_set for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
        assert ok, f'{label}: UNREACHABLE event "{nm}" at ({ex},{ey}) from start {start}!'

    _check_ruby_syntax(events, label)
    if check_rubric:
        rb = B.rubric(Lr)
        print(f'  [{label}] {W}x{H} OK | walk={len(vis_walk)} | events={len(events)} | '
              f'L2={rb["layer2"]:.1f}% L3={rb["layer3"]:.1f}% bare={rb["bare"]:.1f}% bare3={rb["bare3x3"]:.1f}%')
    else:
        print(f'  [{label}] {W}x{H} OK | walk={len(vis_walk)} | events={len(events)}')


def _write_spec(map_id, Lr, spec, fn, header_comment):
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{map_id}.npy'), Lr.astype(np.int32))
    spec['raw'] = f'data/raw/{map_id}.npy'
    spec['size'] = [int(Lr.shape[2]), int(Lr.shape[1])]
    out_path = os.path.join(SPEC_DIR, fn)
    with open(out_path, 'w') as f:
        f.write(header_comment)
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True, width=120)
    print(f'  -> wrote {out_path} + data/raw/{map_id}.npy')


def _apply_ground_paving(m, rect, style='pave'):
    """Helper to paint L0 ground stone/road/dirt cleanly on RMap (leaving L1 free for shadows & props!)."""
    x0, y0, x1, y1 = rect
    pave = [P1('lm_pave%d' % i) for i in range(8)]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    low = [P1('lm_low%d' % i) for i in range(4)]
    road = [P1('lm_road0'), P1('lm_road1')]
    deep = [P1('lm_deep%d' % i) for i in range(6)]
    nadir = [P1('lm_nadir%d' % i) for i in range(3)]
    for y in range(max(0, y0), min(m.H, y1 + 1)):
        for x in range(max(0, x0), min(m.W, x1 + 1)):
            if m.cliff[y, x]:
                continue
            if style == 'plaza':
                m.L[0, y, x] = plaza[(x + y) % 2]
            elif style == 'pave':
                m.L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
            elif style == 'low':
                m.L[0, y, x] = low[(x * 5 + y * 3) % len(low)]
            elif style == 'road':
                m.L[0, y, x] = road[(x + y) % 2]
            elif style == 'slate':
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
            elif style == 'iron':
                m.L[0, y, x] = P1('Q_f%d' % ((x * 3 + y * 5) % 4))
            elif style == 'obsidian':
                m.L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
            elif style == 'deep':
                m.L[0, y, x] = deep[(x * 3 + y * 7) % len(deep)]
            elif style == 'nadir':
                m.L[0, y, x] = nadir[(x * 5 + y * 3) % len(nadir)]


def _inlay_box(m, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not (0 <= x < m.W and 0 <= y < m.H) or m.cliff[y, x]:
                continue
            ot, ob, ol, or_ = (y == y0), (y == y1), (x == x0), (x == x1)
            if not (ot or ob or ol or or_):
                continue
            if ot and ol:
                k = 'se'
            elif ot and or_:
                k = 'sw'
            elif ob and ol:
                k = 'ne'
            elif ob and or_:
                k = 'nw'
            elif ot or ob:
                k = 'h'
            else:
                k = 'v'
            m.L[0, y, x] = P1('lm_inlay_' + k)


def _inlay_line(m, pts, kind='h'):
    for x, y in pts:
        if 0 <= x < m.W and 0 <= y < m.H and not m.cliff[y, x]:
            m.L[0, y, x] = P1('lm_inlay_' + kind)


# =================================================================================================
# 1. MAP 832 — THE BRINK (88x56, TS 60 PF Rejuv Lumen, :STORMFRONT)
# =================================================================================================
def build_832():
    """Where Zenith stops: grand cliff-rim promenade with brass railings, arc-lamps, twin telescopes
    (one fixed on a window in Underveil!), multi-tier stepped cliffs overlooking the plunging chasm
    to Nadir & the Drownings, East Spur to 828 Ironbloom, West Stairhead to 820 The Hanging Stair,
    North Viaduct Arrival Gate synced at (65, 2) with 400 Cogsworth!"""
    W, H = 88, 56
    kdict = {1: 'rw5_b6b', 2: 'lmw5_b6b', 3: 'lmw5_b6b', 'default': 'lmw5_b6b'}
    m = K.RMap(W, H, TID_LUMEN, seed=83217, water='Still water', kit=kdict)
    m.cls[:] = 'x'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-Tier Stepped Promontory Heights (5-row curved/stepped cliffs plunging into the South Abyss!):
    # ht=0: Plunging South Chasm Abyss over Nadir / Drownings (`lm_deep0..5` & distant Aurelian spire silhouettes!)
    # ht=1: Lower Wind-Scoured Cliff Ledge (Charizardite Y Mega Stone ledge + lower brass signal walkway!)
    # ht=2: Grand Zenith Rim Promenade (telescopes, brass railings, Glassfall Sliver #1 Cairn, West Stairhead -> 820, East Ironbloom Spur -> 828!)
    # ht=3: Upper North Cogsworth Viaduct Approach (arrives from 400 Cogsworth at (65, 2)!) & NW Windbreak Bastion!
    m.ht[:] = 0

    # Tier 3: Upper North Viaduct & Cogsworth Rim Bastions (curved stepped plateau)
    m.ht[0:15, 52:78] = 3         # NE Cogsworth Viaduct Approach enclosing (65, 2)!
    m.ht[2:14, 76:86] = 3         # Far NE Signal Terrace
    m.ht[3:16, 10:36] = 3         # NW Wind-Tower Bastion & Guardhouse Terrace
    m.ht[5:15, 34:54] = 3         # Central-North Skywalk Ridge connecting NW & NE upper terraces

    # Tier 2: Grand Cliff-Rim Brass Promenade (sculpted curved promontory bays jutting out over the chasm!)
    m.ht[15:35, 6:84] = np.maximum(m.ht[15:35, 6:84], 2)
    # Sculpt 3 dramatic cantilevered overlook prows along the south edge (curved/stepped — zero flat bar!)
    m.ht[35:40, 14:29] = 2        # West Overlook Prow (Hanging Stairhead lookout)
    m.ht[35:42, 37:53] = 2        # Central Grand Telescope Prow (main vista & Underveil Telescope!)
    m.ht[35:39, 60:74] = 2        # East Overlook Prow (Cairn & Ironbloom overlook)
    # Carve organic chasm coves between prows so silhouette breathes dramatically
    m.ht[33:35, 30:36] = 0
    m.ht[33:35, 54:59] = 0
    # West Stairhead exit arm (x=0..8, y=22..29 -> 820 The Hanging Stair)
    m.ht[21:30, 0:8] = 2
    # East Ironbloom Gorge Spur (x=82..87, y=21..28 -> 828 Ironbloom)
    m.ht[20:29, 82:88] = 2

    # Tier 1: Wind-Scoured Lower Cliff Ledge (accessed via East-Central stair down from Tier 2!)
    # Hosts the canonical Charizardite Y Mega Stone ("the wind-scoured ledge above the drop")!
    m.ht[39:51, 58:78] = np.maximum(m.ht[39:51, 58:78], 1)
    m.ht[41:50, 55:62] = np.maximum(m.ht[41:50, 55:62], 1)

    # Grand Stepped Marble Stairways (ylip = last high row of upper tier!)
    m.stairs(63, 14, w=5, n=5)    # Main Cogsworth Arrival Grand Stair (x=63..67, aligned with arrival (65, 2)!)
    m.stairs(20, 15, w=4, n=5)    # NW Bastion Grand Stair (x=20..23)
    m.stairs(43, 14, w=4, n=5)    # Central Skywalk Stair (x=43..46)
    m.stairs(68, 38, w=4, n=5)    # Descent Stair from East Prow down to Tier 1 Wind-Scoured Ledge (Charizardite Y!)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = 'd'
    m.cliffs()
    m.paint()

    # Value-Separated Elevation Grounding (bright sunlit Zenith limestone -> mid weathered cobble -> dark wind-scoured slate -> abyss!)
    _apply_ground_paving(m, (0, 0, W - 1, H - 1), 'deep')
    # Clear L1 auto-gravel on elevated land so zero autotile seam borders appear under lamps, benches & buildings!
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                m.L[1, y, x] = 0
            if h == 3:
                m.L[0, y, x] = P1('lm_plaza%d' % ((x + y) % 2))
            elif h == 2:
                m.L[0, y, x] = P1('lm_pave%d' % ((x * 7 + y * 11) % 8))
            elif h == 1:
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))  # 15% darker wind-scoured cliff slate!

    # Main Promenade Boulevard (basalt roadway & golden brass inlay strips guiding the eye from (65,2) -> telescopes -> West Stairhead!)
    _apply_ground_paving(m, (61, 0, 69, 13), 'pave')
    _apply_ground_paving(m, (10, 23, 79, 28), 'road')
    _apply_ground_paving(m, (0, 23, 10, 27), 'low')
    _apply_ground_paving(m, (79, 22, 87, 26), 'low')
    # Central Grand Telescope Prow mosaic plaza
    _apply_ground_paving(m, (39, 30, 51, 40), 'plaza')
    _inlay_box(m, 40, 31, 50, 39)
    _inlay_line(m, [(65, y) for y in range(2, 14)], 'v')
    _inlay_line(m, [(x, 22) for x in range(12, 78)], 'h')
    _inlay_line(m, [(x, 29) for x in range(12, 78)], 'h')
    # Sunburst Crest in the center of the Grand Overlook Prow
    _stamp_into(m, W, H, 'lm_sun', 43, 33, solid=False, copy_l0=True)

    # Distant Drowned Spire Silhouettes & Cloud-Mist Abyss below the cliff (visual depth in the chasm!)
    for sx, sy in ((8, 47), (26, 48), (44, 49), (80, 46)):
        _stamp_into(m, W, H, 'nr_col', sx, sy, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_seastack', 32, 46, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack2', 51, 48, solid=True, top_rows=2)

    # 1:2:3 Tall Staggered Zenith Rim Skyline (Watchtowers, Viaduct Gatehouse, Lift-Head House, Signal Spire!)
    b_rects = []
    # Twin North Viaduct Gate Towers flanking the Cogsworth arrival at x=65!
    _stamp_into(m, W, H, 'gt_tower', 57, 3, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 70, 3, solid=True, top_rows=2, record_bldg=b_rects)
    # NW Wind-Watch Bastion & Supply Cable-House (1:2:3 tall silhouette!)
    _stamp_into(m, W, H, 'wh_a', 12, 4, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'th_aa', 25, 3, solid=True, top_rows=4, record_bldg=b_rects)   # Tall 10h Zenith Clock/Wind Tower!
    _stamp_into(m, W, H, 'wh_c', 38, 6, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wh_f', 77, 4, solid=True, top_rows=3, record_bldg=b_rects)
    # Mid-promenade cable-winch shelter & kiosk
    _stamp_into(m, W, H, 'lm_shelter', 31, 18, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'lm_kiosk', 52, 18, solid=True, top_rows=1, record_bldg=b_rects)
    # West Stairhead Cable-Lift Head & Crane
    _stamp_into(m, W, H, 'lm_lift', 9, 17, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_crane', 13, 16, solid=True, top_rows=2)
    # East Ironbloom Bleed-Cordon Archway
    _stamp_into(m, W, H, 'gt_tower', 81, 15, solid=True, top_rows=2, record_bldg=b_rects)

    # Signature Brass Cliff-Rim Railings set cleanly 1 tile north of the marble cliff lip (skipping stairs!)
    _paint_rail_h(m, 16, 27, 38, 'lm')
    _paint_rail_h(m, 39, 51, 40, 'lm')
    _paint_rail_h(m, 57, 76, 49, 'rw')     # Lower Wind-Scoured Ledge Safety Rail!

    # Signature Telescopes (`lm_viewer` 1x2 -> base at y+1), Arc-Lamps (`lm_arclamp`), Pylons, Benches & Wind-Swept Banners!
    for tx, ty in ((20, 36), (43, 38), (47, 38), (63, 35)):
        _stamp_into(m, W, H, 'lm_viewer', tx, ty, solid=True, top_rows=1)
    for lx, ly in ((61, 4), (69, 4), (61, 10), (69, 10), (16, 20), (28, 20), (41, 20), (50, 20),
                   (60, 20), (72, 20), (16, 31), (38, 31), (52, 31), (62, 31), (75, 21)):
        _stamp_into(m, W, H, 'lm_arclamp', lx, ly, solid=True, top_rows=2)
    for px, py in ((10, 31), (76, 30), (58, 41)):
        _stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2)
    for bx, by in ((34, 21), (56, 21), (41, 35), (48, 35)):
        _stamp_into(m, W, H, 'lm_bench', bx, by, solid=True, top_rows=0)
    # Stone Cairn at the East Prow lip (Glassfall Sliver #1!)
    _stamp_into(m, W, H, 'pf_roadstone', 65, 35, solid=True, top_rows=1)
    # Bleed Veil shimmer warning at the East Ironbloom Spur (x=84..86, y=22..26)
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for yy in range(22, 27):
        m.L[2, yy, 85] = veil_t[yy % 3]

    # Small windswept coastal grass tufts along the upper windbreaks (visual variety, non-blocking)
    for gx, gy in ((11, 21), (12, 21), (18, 34), (19, 34), (24, 34), (58, 33), (59, 33), (62, 44), (63, 44), (73, 44)):
        if m.L[1, gy, gx] == 0:
            m.L[1, gy, gx] = P1('gr_tuft0')

    Lr = RC.resolve(m.L, TID_LUMEN)
    _fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Directional Cast Ground Shadows & 100% Continuous Cliff-Base AO (0 passability regressions!)
    avoid = [(65, 2), (64, 2), (66, 2), (65, 1), (2, 25), (86, 24), (45, 37), (65, 37), (74, 46)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [832 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, bldg_ao={sh_stats["building_ao"]}, cliff_ao={sh_stats["cliff_ao"]})')

    # ---- Events (Canonical Ch17 The Brink) ----
    E = []
    # 1. North Viaduct Gate <-> 400 Cogsworth (South Brink Gate at 43, 72!)
    _warp_strip(E, 'Gate to Cogsworth', [(x, 0) for x in range(63, 68)], 400, 43, 71, 'up', se='Door exit')
    # 2. West Stairhead Gate <-> 820 The Hanging Stair (North Arrival at 36, 2!)
    _warp_strip(E, 'Gate to Hanging Stair', [(0, y) for y in range(23, 28)], 820, 36, 2, 'down', se='Door enter')
    # 3. East Ironbloom Gorge Spur <-> 828 Ironbloom (West Entrance at 2, 27!)
    _warp_strip(E, 'Bleed Veil to Ironbloom', [(87, y) for y in range(22, 27)], 828, 2, 27, 'right', se='Door enter')

    # 4. Canonical Underveil Telescope Secret ("One telescope is fixed on a window in Underveil.")
    E.append({
        'type': 'event', 'name': 'Underveil Brass Telescope', 'at': [47, 39],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'You press your eye to the brass telescope bolted onto the central prow.',
            'Far below through the storm mist, the Hallow Strait has pulled back into miles of glistening tidal mud.',
            'Rising out of the drained Sump like broken teeth are the highest spires of drowned Aurelia — Underveil.',
            'Someone jammed the elevation screw with a copper penny so this lens stays fixed on a single lit green-shuttered window down in the Lantern Tiers.',
        ]}],
    })
    E.append({
        'type': 'event', 'name': 'Drownings Brass Telescope', 'at': [43, 39],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'Through the west lens, the Hanging Stair zigzags down Zenith\'s sheer cliff face in tiers of riveted iron, rope bridges, and cascading outflow falls.',
            'Halfway down the rock wall, Midstair\'s stalled lift cages sway gently in the updraft.',
        ]}],
    })

    # 5. Canonical Glassfall Sliver #1 at the Brink Cairn (story/36_SCRIPT_CH17.md L77)
    E.append(_sliver_event(
        S_SLIVER_BRINK, 1, [66, 36],
        'Wedged inside the weathered travellers\' cairn on the Brink lip, a needle of colourless glass rings softly against the gale.',
        'Recovered Nadir Glassfall Sliver (1/5) (plus a Star Piece) from the Brink\'s cliff-edge cairn!',
        'Only wind-polished stones remain in the cliff-edge cairn.',
        name='Glassfall Sliver 1 (Brink Cairn)',
    ))

    # 6. Canonical Hidden Mega Stone: CHARIZARDITEY on the Tier 1 Wind-Scoured Ledge!
    # (`plugins/Prismfall Mega/001_Mega_Config.rb` L98 & `design/TRIAL_EVENTS.yaml` L604)
    E.append(_mega_stone_event(
        832, [74, 46], 'CHARIZARDITEY',
        'A scorched prism-stone glints inside a wind-scoured hollow above the sheer drop — requires 15 Warden Badges to claim.',
        'Caught in the wind-scoured ledge above Zenith\'s drop: a warm ember-veined Mega Stone!',
        'Only the wind-carved hollow remains on the lower cliff ledge.',
        req_badges=15, name='Mega Stone: CHARIZARDITEY',
    ))

    # 7. Two Canonical Stormfront Route Trainers (verified FREE PBS trainers with +100/+200!)
    E.append(_trainer_event(
        'Bird Keeper Skye', [34, 25], 'trainer_BIRDKEEPER', 'down',
        'BIRDKEEPER', 'Skye',
        'Stand steady against the crosswind! Out here on the Brink, only Flying-types keep their footing!',
        'You held the line in a Stormfront gale. Watch your step going down the Hanging Stair!',
        field='STORMFRONT', sight=4,
    ))
    E.append(_trainer_event(
        'Ace Watcher Astra', [56, 26], 'trainer_PSYCHIC_F', 'up',
        'PSYCHIC_F', 'Astra',
        'The Fault dropped the sea three hundred feet in a single night. Let\'s see if your team handles pressure!',
        'Sharp focus. If you\'re heading east past the cordon, beware — the rust in Ironbloom is alive.',
        field='STORMFRONT', sight=4,
    ))

    # 8. Atmosphere NPCs & Signs
    E.append(_npc('Brink Lookout', [63, 7], 'NPC 15', 'right', [
        'Brink Lookout: Mind your hat past the viaduct towers! The wind shears straight up off the Hallow Strait.',
        'Brink Lookout: West takes you down the Hanging Stair to Midstair and Underveil. East leads into Ironbloom — don\'t cross the violet shimmer unless you can stomach the Bleed.',
    ]))
    E.append(_npc('Refugee Watcher', [16, 27], 'NPC 08', 'left', [
        'Zenith Clerk: Smoke\'s been rising from Underveil since dawn. Half the Hanging Stair is jammed with families climbing up with whatever they could carry.',
    ]))
    E.append(_npc('Cordon Engineer', [81, 24], 'trainer_ENGINEER', 'left', [
        'Cordon Engineer: That violet veil east of here seals off Ironbloom — an old Gilder foundry where Cogsworth\'s Steel Imprint went wild.',
        'Cordon Engineer: Our suits blister within ten paces. Only an Unimprinted trainer can walk straight through.',
    ]))
    E.append(_sign('Brink Promenade Sign', [62, 13], 'THE BRINK — Zenith South-East Rim. West: The Hanging Stair (820) & Midstair (830). East: Ironbloom Bleed Cordon (828).'))
    E.append(_sign('Stairhead Warning Sign', [8, 22], 'THE HANGING STAIR (820) — Steep scaffolding descent to Midstair and the Drownings. Directorate curfew in effect below.'))
    E.append(_item_ball([17, 10], 'MAGNET', 'Item 832 Magnet'))
    E.append(_item_ball([59, 45], 'MAXREVIVE', 'Item 832 MaxRevive'))

    _seal_cells(Lr, TID_LUMEN, [(62, 13), (8, 22)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_LUMEN, E, start=(65, 2), label='832 The Brink',
        check_rubric=True, outdoor=True,
        must_be_clear=[(65, 2), (65, 0), (0, 25), (87, 24), (45, 37), (74, 46)],
    )

    spec = {
        'id': 832,
        'name': 'The Brink',
        'parent': 400,
        'bgm': 'Route 3',
        'field': 'STORMFRONT',
        'tone': [-10, -8, 8, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 36, 'blend': 0, 'zoom': 200, 'sx': 3, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Weather': ['Storm', 40],
            'MapPosition': [0, 20, 16],
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    _write_spec(832, Lr, spec, '832_the_brink.yaml',
                '# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 832 The Brink (88x56, TS 60, :STORMFRONT).\n')
    return Lr


# =================================================================================================
# 2. MAP 820 — THE HANGING STAIR (72x72, TS 60 PF Rejuv Lumen, :SCRAPYARD)
# =================================================================================================
def build_820():
    """Route 31 — The Hanging Stair: dramatic 4-tier switchback vertical descent down Zenith's cliff face!
    Features 5-6 row retaining walls, cascading twin industrial outflow waterfalls plunging down the cliff,
    riveted steel catwalks & weathered timber bridges with cast under-shadows, cable-lift landings,
    climbing refugees, an optional Scrap-Tower climb holding Glassfall Sliver #2, East Mid-Cliff Spur
    to 830 Midstair, and South Descent Gate to 821 The Drownings & Underveil (420)!"""
    W, H = 72, 72
    kdict = {1: 'rw5_b6b', 2: 'rw5_b6b', 3: 'rw6_b6b', 4: 'lmw5_b6b', 'default': 'rw5_b6b'}
    m = K.RMap(W, H, TID_LUMEN, seed=82031, water='Still water', kit=kdict)
    m.cls[:] = 'x'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Dramatic 4-Tier Vertical Switchback Cliff Descent (ht=4 top -> ht=3 upper -> ht=2 mid -> ht=1 lower -> ht=0 abyss/outflow basins!)
    m.ht[:] = 0

    # Tier 4 (Top Zenith Rim Stairhead, y=0..11): receives arrival from 832 The Brink at (36, 2)!
    m.ht[0:11, 20:52] = 4
    m.ht[2:10, 12:22] = 4          # NW Cable-Anchor Spur

    # Tier 3 (Upper Switchback Landing & Scrap-Tower Climb, y=16..27):
    m.ht[11:27, 8:64] = np.maximum(m.ht[11:27, 8:64], 3)
    # Sculpt chasm notch in the center-east so the upper catwalk bridges dramatically over the drop!
    m.ht[18:27, 41:48] = 1
    # West Scrap-Tower Platform (elevated mini-spur at ht=4, x=8..19, y=14..21 — Sliver #2 climb!)
    m.ht[14:21, 9:19] = 4

    # Tier 2 (Mid Switchback Terrace & East Spur to 830 Midstair, y=33..45):
    m.ht[27:45, 10:66] = np.maximum(m.ht[27:45, 10:66], 2)
    m.ht[34:41, 64:72] = 2         # East Cliff Catwalk Spur -> 830 Midstair (West Gate)!
    # Outflow Waterfall Gorge Notch on the west (x=22..27) bridged by riveted steel catwalk!
    m.ht[33:45, 22:28] = 0

    # Tier 1 (Lower Shanty Quay, Outflow Basin & Descent Gate to 821 The Drownings / 420 Underveil, y=50..71):
    m.ht[45:65, 8:64] = np.maximum(m.ht[45:65, 8:64], 1)
    m.ht[62:72, 26:46] = 1         # South Descent Causeway -> 821 The Drownings & Underveil!
    # Carve dramatic twin lower outflow pools at ht=0 (water basins fed by the cliff waterfalls!)
    m.ht[51:61, 21:29] = 0         # West Outflow Plunge Pool
    m.ht[51:61, 45:53] = 0         # East Outflow Plunge Pool

    # Switchback Grand Staircases connecting every cliff tier (ylip = last high row of upper tier!)
    m.stairs(34, 10, w=5, n=5)     # Tier 4 -> Tier 3 Central Arrival Stair (x=34..38)
    m.stairs(12, 20, w=4, n=5)     # Tier 3 -> Tier 4 West Scrap-Tower Climb (x=12..15 -> Sliver #2!)
    m.stairs(52, 26, w=5, n=6)     # Tier 3 -> Tier 2 East Switchback Grand Stair (6-row rw6 drop! x=52..56)
    m.stairs(31, 44, w=5, n=5)     # Tier 2 -> Tier 1 Central-West Switchback Stair (x=31..35)
    m.stairs(56, 44, w=4, n=5)     # Tier 2 -> Tier 1 East Auxiliary Stair (x=56..59)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = 'd'
    m.cliffs()
    m.paint()

    # Value-Separated Vertical Descent Grounding (getting cooler & darker as you descend toward Nadir!)
    _apply_ground_paving(m, (0, 0, W - 1, H - 1), 'deep')
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                m.L[1, y, x] = 0
            if h == 4:
                m.L[0, y, x] = P1('lm_pave%d' % ((x * 7 + y * 11) % 8))   # Upper sunlit Zenith stone
            elif h == 3:
                m.L[0, y, x] = P1('lm_low%d' % ((x * 5 + y * 3) % 4))     # Upper-mid weathered brick setts
            elif h == 2:
                m.L[0, y, x] = P1('Q_f%d' % ((x * 3 + y * 5) % 4))        # Mid riveted iron & industrial decking
            elif h == 1:
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))        # Deep damp Nadir cliff slate!

    # Paint Twin Outflow Water Plunge Pools (`Still water` at ht=0 pools!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[53:61, 21:29] = True
    pool_mask[53:61, 45:53] = True
    pool_mask[35:45, 22:28] = True
    _paint_water_mask(m, pool_mask, auto_name='Still water', cls_char='w')

    # Dramatic Overhead Steel Grate & Timber Bridges spanning the Outflow Gorges & Pools (overlaps rims cleanly!)
    br_rects = []
    br_rects.append(_paint_bridge_h(m, 39, 49, 22, 24, style='grate'))   # Tier 3 East Chasm Iron Catwalk!
    br_rects.append(_paint_bridge_h(m, 20, 29, 38, 40, style='fw'))      # Tier 2 West Waterfall Timber Bridge!
    br_rects.append(_paint_bridge_h(m, 19, 30, 56, 58, style='fw'))      # Tier 1 West Plunge-Pool Boardwalk!
    br_rects.append(_paint_bridge_h(m, 43, 54, 56, 58, style='fw'))      # Tier 1 East Plunge-Pool Boardwalk!

    # Riveted Steel Walkway Runner guiding the eye across Tier 2 from the West Waterfall Bridge to the Secret Lift & Stairs!
    for xx in range(30, 56):
        for yy in (38, 39):
            if not m.cliff[yy, xx] and m.ht[yy, xx] == 2:
                m.L[0, yy, xx] = P1('lm_grate')

    # Cascading Outflow Waterfalls (`fw_fall` 4x5) plunging right down the cliff walls into the pools!
    _stamp_into(m, W, H, 'fw_fall', 23, 29, solid=True, top_rows=0)
    _stamp_into(m, W, H, 'fw_fall', 23, 47, solid=True, top_rows=0)
    _stamp_into(m, W, H, 'fw_fall', 47, 47, solid=True, top_rows=0)

    # Scaffolding Architecture, Cable-Lift Towers, Shanties & Cranes (1:2:3 staggered vertical rhythm!)
    b_rects = []
    _stamp_into(m, W, H, 'gt_tower', 30, 1, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 40, 1, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wh_b', 21, 1, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wh_c', 45, 2, solid=True, top_rows=2, record_bldg=b_rects)
    # Tier 3 Scrap-Tower Crane & Scaffolding Warehouse
    _stamp_into(m, W, H, 'hb_crane', 10, 14, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'lm_pylon', 16, 14, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'wh_d', 54, 15, solid=True, top_rows=3, record_bldg=b_rects)
    # Tier 2 Mid-Cliff Cable-Lift Cages, Shanty Stalls & Brazier Landings
    _stamp_into(m, W, H, 'lm_lift', 12, 34, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'lm_lift', 39, 34, solid=True, top_rows=1)     # "A lift cage that stops between floors on purpose!"
    _stamp_into(m, W, H, 'wh_f', 58, 32, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'lm_stall_a', 44, 34, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_crates4', 35, 34, solid=True, top_rows=0)
    # Tier 1 Lower Sump-Edge Shanties & Gatehouse
    _stamp_into(m, W, H, 'wh_c', 10, 52, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'lm_shelter', 36, 52, solid=True, top_rows=1, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 26, 62, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 43, 62, solid=True, top_rows=2, record_bldg=b_rects)

    # Industrial Scrapyard Props: Lamps, Braziers, Crates, Steam Vents, Barricade Grilles, Safety Rails!
    for lx, ly in ((33, 4), (39, 4), (24, 18), (38, 18), (50, 21), (17, 36), (34, 35), (51, 37),
                   (63, 35), (17, 54), (33, 55), (55, 55), (32, 65), (40, 65)):
        _stamp_into(m, W, H, 'lm_arclamp', lx, ly, solid=True, top_rows=2)
    for cx, cy in ((20, 22), (49, 20), (15, 40), (48, 40), (57, 53)):
        _stamp_into(m, W, H, 'hb_boxes', cx, cy, solid=True, top_rows=1)
    for sx, sy in ((27, 23), (42, 41), (38, 60)):
        _stamp_into(m, W, H, 'lm_steam0', sx, sy, solid=True, top_rows=1)
    for bx, by in ((30, 42), (37, 42), (31, 66), (40, 66)):
        _stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)

    # Lush Scrapyard Wild Encounter Patches (`K.SH_TALL` — triggers [820] Magneton/Klinklang/Bisharp/Muk/Scrafty!)
    grass_zones = [
        (22, 18, 30, 23),   # Tier 3 West Scrap Weed Bed
        (49, 19, 53, 24),   # Tier 3 East Scrap Weed Bed
        (11, 38, 18, 43),   # Tier 2 West Cliff Moss & Scrap Grass
        (33, 39, 42, 43),   # Tier 2 Mid-Terrace Scrap Grass
        (10, 60, 18, 63),   # Tier 1 West Sump Weeds
        (55, 59, 62, 63),   # Tier 1 East Sump Weeds
    ]
    for x0, y0, x1, y1 in grass_zones:
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    Lr = RC.resolve(m.L, TID_LUMEN)
    _fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Cast Ground Shadows, Bridge Under-Shadows & Continuous Cliff-Base AO!
    avoid = [(36, 2), (36, 1), (36, 0), (36, 69), (36, 70), (36, 71), (70, 37), (71, 37), (14, 18)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [820 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # ---- Events (Canonical Ch17 The Hanging Stair) ----
    E = []
    # 1. North Stairhead <-> 832 The Brink (West Gate at 2, 25!)
    _warp_strip(E, 'Gate to The Brink', [(x, 0) for x in range(34, 39)], 832, 2, 25, 'right', se='Door exit')
    # 2. East Mid-Cliff Catwalk <-> 830 Midstair (West Gate at 2, 25!)
    _warp_strip(E, 'Catwalk to Midstair', [(71, y) for y in range(35, 40)], 830, 2, 25, 'right', se='Door enter')
    # 3. South Descent Causeway <-> 821 The Drownings (North Arrival at 42, 2!)
    _warp_strip(E, 'Gate to The Drownings', [(x, 71) for x in range(32, 41)], 821, 42, 2, 'down', se='Door enter')

    # 4. Direct Lift-Cage Shortcut to Underveil Lantern Tiers (420 NE Gate at 74, 2!)
    E.append({
        'type': 'event', 'name': 'Secret Between-Floors Lift Cage', 'at': [40, 37],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            {'script': (
                'pbMessage(_INTL("An unnumbered iron lift cage hangs paused between floors on purpose — a brass plate inside reads: \'UNDERVEILED EXPRESS — DIRECT TO LANTERN TIERS.\'"))\n'
                'if pbConfirmMessage(_INTL("Ride the hidden lift cage straight down to Underveil - Lantern Tiers (420)?"))\n'
                + _transfer_rb(420, 74, 2, 'down', se='Door enter') + '\n'
                'end'
            )},
        ]}],
    })

    # 5. Canonical Glassfall Sliver #2 atop the West Scrap-Tower Platform!
    E.append(_sliver_event(
        S_SLIVER_STAIR, 2, [14, 18],
        'Balanced beside the rusted winch-hook at the summit of the scrap-tower, a colourless prism splinter hums in the updraft.',
        'Recovered Nadir Glassfall Sliver (2/5) (plus a Star Piece) atop the Hanging Stair scrap-tower!',
        'Only rusted cable drums remain atop the scrap-tower.',
        name='Glassfall Sliver 2 (Scrap-Tower)',
    ))

    # 6. Three Canonical Hanging Stair Trainers (verified FREE PBS trainers with +100/+200!)
    E.append(_trainer_event(
        'Lift-Hand Baz', [36, 22], 'trainer_BLACKBELT', 'up',
        'BLACKBELT', 'Baz',
        'Hold it! Half these bolts are rattling loose from the Fault — let\'s test your balance before you go lower!',
        'Solid stance. Keep left at the mid-landing if you need Midstair\'s Pokémon Center!',
        field='SCRAPYARD', sight=3,
    ))
    E.append(_trainer_event(
        'Scaffold Punk Zia', [30, 38], 'trainer_CRUSHGIRL', 'right',
        'CRUSHGIRL', 'Zia',
        'Everyone else is scrambling up to Zenith, and you\'re marching DOWN? Show me what you\'ve got!',
        'Alright, you\'ve got guts. Nyx\'s people down in the Lantern Tiers could use someone like you.',
        field='SCRAPYARD', sight=4,
    ))
    E.append(_trainer_event(
        'Hollow Medic Ivy', [36, 59], 'trainer_POKEMONRANGER_F', 'up',
        'POKEMONRANGER_F', 'Ivy',
        'Out of the way — I\'m running bandages down to Underveil! Prove you\'re not Directorate first!',
        'Good — you\'re with the ferry kid, aren\'t you? Hurry down through the Drownings. Mother Gutter\'s holding the stair.',
        field='SCRAPYARD', sight=3,
    ))

    # 7. Canonical Refugees Climbing Up & Signs & Items
    E.append(_npc('Refugee Mother', [35, 16], 'NPC 04', 'up', [
        'Refugee Mother (clutching a child on her back): Don\'t go down. There\'s nothing down there but smoke and Nyx\'s people.',
        'Refugee Mother: The Directorate locked the main cages at midnight. We climbed forty flights of chain-ladders to get clear.',
    ], move='random'))
    E.append(_npc('Fleeing Dockhand', [51, 34], 'NPC 19', 'up', [
        'Fleeing Dockhand: The Sump drained overnight — whole towers nobody\'s seen in three hundred years are sticking out of the mud down at the Drownings!',
    ]))
    E.append(_npc('Lift Striker', [66, 37], 'NPC 16', 'left', [
        'Lift Striker: Midstair\'s just east along this catwalk. The Pokémon Center\'s keeping its doors open for anyone caught between Zenith and Nadir.',
    ]))
    E.append(_sign('Hanging Stair Notice', [39, 9], 'THE HANGING STAIR (Route 31) — East Mid-Catwalk: Midstair (830) & Pokémon Center. South Descent: The Drownings (821) & Underveil (420).'))
    E.append(_sign('Scrap-Tower Sign', [15, 25], 'AUXILIARY WINCH TOWER — Authorized riggers only. Loose footing above!'))
    E.append(_item_ball([59, 24], 'METALCOAT', 'Item 820 MetalCoat'))
    E.append(_item_ball([13, 59], 'FULLRESTORE', 'Item 820 FullRestore'))
    E.append(_hidden_item([52, 62], 'STARPIECE', 'Hidden 820 StarPiece'))

    _seal_cells(Lr, TID_LUMEN, [(39, 9), (15, 25)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_LUMEN, E, start=(36, 2), label='820 The Hanging Stair',
        check_rubric=True, outdoor=True,
        must_be_clear=[(36, 2), (36, 0), (71, 37), (36, 71), (14, 19)],
    )

    spec = {
        'id': 820,
        'name': 'The Hanging Stair',
        'parent': 832,
        'bgm': 'Route 3',
        'field': 'SCRAPYARD',
        'tone': [-16, -12, 4, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 44, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 19, 16],
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    _write_spec(820, Lr, spec, '820_the_hanging_stair.yaml',
                '# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 820 The Hanging Stair (72x72, TS 60, :SCRAPYARD).\n')
    return Lr


# =================================================================================================
# 3. MAP 830 — MIDSTAIR (64x52, TS 60 PF Rejuv Lumen, :SCRAPYARD)
# =================================================================================================
def build_830():
    """Borderland cliffside waystation carved halfway down Zenith's cliff face!
    HONORS ALL EXISTING CERTIFIED NEIGHBOR ARRIVAL COORDINATES:
      - From 400 Cogsworth Supply-Lift Head -> arrives at (15, 4) dir=down!
      - From 420 Underveil NW Midstair Gate -> arrives at (20, 34) dir=up!
    Features 3 terraced stone/brass ledges, 5-row retaining walls, crane docks, stalled lift cages,
    torn union strike banner, Rook Calder's Ch17 Goodbye beat, `NA_LIFT_STRIKE` union quest,
    and Midstair Pokémon Center exterior (`cv_pc` door at (32, 22) -> T830_PC -> 831)!"""
    W, H = 64, 52
    kdict = {1: 'rw5_b6b', 2: 'rw5_b6b', 3: 'lmw5_b6b', 'default': 'rw5_b6b'}
    m = K.RMap(W, H, TID_LUMEN, seed=83017, water='Still water', kit=kdict)
    m.cls[:] = 'x'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-Tier Cliffside Town Heights (5-row stepped/curved ledges!)
    m.ht[:] = 0
    # Tier 3 (NW Upper Cogsworth Supply-Lift Platform, y=0..10, enclosing (15, 4)!)
    m.ht[0:10, 8:28] = 3
    m.ht[2:10, 28:54] = 3          # NE Cliffside Crane & Union Dispatch Terrace

    # Tier 2 (Central Midstair Town Square, PC Plaza & West Hanging Stair Link, y=10..28):
    m.ht[10:28, 6:58] = np.maximum(m.ht[10:28, 6:58], 2)
    m.ht[22:29, 0:8] = 2           # West Catwalk Entrance <-> 820 The Hanging Stair!

    # Tier 1 (Lower Underveil Lift-Dock & Wayfarers' Overlook Promontory, y=28..45):
    # Encloses exact arrival tile (20, 34) from 420 Underveil!
    m.ht[28:42, 10:54] = np.maximum(m.ht[28:42, 10:54], 1)
    # Sculpted South Wayfarers' Overlook Prow jutting out over the chasm toward Underveil!
    m.ht[42:46, 26:42] = 1

    # Grand Stepped Stairs connecting Tier 3 <-> Tier 2 <-> Tier 1 (ylip = last high row!)
    m.stairs(16, 9, w=5, n=5)      # Upper Supply-Lift Grand Stair (x=16..20, directly below (15, 4)!)
    m.stairs(42, 9, w=4, n=5)      # NE Dispatch Terrace Stair (x=42..45)
    m.stairs(20, 27, w=5, n=5)     # Lower Underveil Dock Grand Stair (x=20..24, aligns directly with (20, 34)!)
    m.stairs(44, 27, w=4, n=5)     # SE Crane Dock Stair (x=44..47)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = 'd'
    m.cliffs()
    m.paint()

    # Value-Separated Elevation Flooring (clear L1 gravel auto-seams cleanly!)
    _apply_ground_paving(m, (0, 0, W - 1, H - 1), 'deep')
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                m.L[1, y, x] = 0
            if h == 3:
                m.L[0, y, x] = P1('lm_pave%d' % ((x * 7 + y * 11) % 8))
            elif h == 2:
                m.L[0, y, x] = P1('lm_low%d' % ((x * 5 + y * 3) % 4))
            elif h == 1:
                m.L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))

    # Central Pokémon Center Marble Forecourt & Wayfarers' Overlook Mosaic
    _apply_ground_paving(m, (27, 21, 38, 27), 'plaza')
    _inlay_box(m, 27, 21, 38, 27)
    _apply_ground_paving(m, (13, 3, 22, 9), 'plaza')
    _apply_ground_paving(m, (17, 33, 26, 39), 'low')
    _apply_ground_paving(m, (28, 39, 40, 44), 'pave')
    _inlay_box(m, 28, 39, 40, 44)

    # 1:2:3 Staggered Midstair Cliffside Architecture
    b_rects = []
    # Tier 3: Cogsworth Supply-Lift Head at (14, 1) (right north of arrival (15, 4)!), Crane & Union Hall!
    _stamp_into(m, W, H, 'lm_lift', 14, 1, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'lm_lift', 22, 2, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_crane', 10, 3, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'wh_a', 31, 1, solid=True, top_rows=3, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wh_b', 47, 1, solid=True, top_rows=2, record_bldg=b_rects)

    # Tier 2: Midstair Pokémon Center (`cv_pc` 7x7 -> door at x+3, y+6 = (32, 22)!), Commuter Shanties, Tollhouse!
    _stamp_into(m, W, H, 'cv_pc', 29, 16, solid=True, top_rows=2, record_bldg=b_rects)
    # Ensure door tile (32, 22) is walkable on L0/L1 cleanly
    m.L[1, 22, 32] = 0
    m.taken[22, 32] = False
    _stamp_into(m, W, H, 'cv_lantern', 46, 15, solid=True, top_rows=3, record_bldg=b_rects)   # Lift-Workers' Union Hall (12x9!)
    _stamp_into(m, W, H, 'lm_kiosk', 10, 17, solid=True, top_rows=1, record_bldg=b_rects)      # Meridian Toll Booth
    _stamp_into(m, W, H, 'lm_stall_b', 22, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'lm_stall_c', 39, 18, solid=True, top_rows=1)

    # Tier 1: Lower Underveil Lift Cage Dock at (19, 37) (directly south of arrival (20, 34)!) & Crane Wharf!
    _stamp_into(m, W, H, 'lm_lift', 19, 37, solid=True, top_rows=1)     # Underveil Descent Lift Cage!
    _stamp_into(m, W, H, 'hb_crane', 12, 34, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'hb_crane', 48, 34, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'lm_shelter', 31, 34, solid=True, top_rows=1, record_bldg=b_rects)

    # Brass Overlook Railings, Telescopes, Lanterns, Stalled Union Banners & Crates
    _paint_rail_h(m, 28, 40, 44, 'lm')
    _stamp_into(m, W, H, 'lm_viewer', 34, 42, solid=True, top_rows=1)
    for lx, ly in ((13, 5), (21, 6), (28, 21), (36, 21), (14, 24), (43, 23), (25, 34), (41, 36), (29, 41), (39, 41)):
        _stamp_into(m, W, H, 'lm_arclamp', lx, ly, solid=True, top_rows=2)
    for bx, by in ((30, 24), (35, 24), (31, 43), (37, 43)):
        _stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    # Torn strike banner & union barricade crates
    _stamp_into(m, W, H, 'lm_banner', 45, 22, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_boxes', 16, 39, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_crates4', 36, 38, solid=True, top_rows=0)
    _stamp_into(m, W, H, 'lm_bench', 29, 25, solid=True, top_rows=0)

    # Distant abyss spires below the south overlook
    _stamp_into(m, W, H, 'nr_col', 20, 48, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_col', 46, 48, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_LUMEN)
    _fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Directional Cast Ground Shadows & Cliff-Base AO (skipping PC door (32,22) & arrival pads!)
    avoid = [(15, 4), (20, 34), (32, 22), (32, 23), (31, 22), (33, 22), (1, 25), (0, 25)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=b_rects,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [830 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, bldg_ao={sh_stats["building_ao"]}, cliff_ao={sh_stats["cliff_ao"]})')

    # ---- Events (Canonical Ch17 Midstair) ----
    E = []
    # 1. Bidirectional Door to 831 Midstair Pokémon Center!
    E.append({
        'type': 'door', 'name': 'Midstair Pokemon Center', 'at': [32, 22],
        'link': 'T830_PC', 'se': 'Door enter',
    })
    # 2. West Catwalk Exit <-> 820 The Hanging Stair (East Catwalk at 69, 37!)
    _warp_strip(E, 'Catwalk to Hanging Stair', [(0, y) for y in range(23, 28)], 820, 69, 37, 'left', se='Door enter')

    # 3. Upper Cogsworth Supply-Lift Cage (returns to 400 Cogsworth at (58, 62)!)
    E.append({
        'type': 'event', 'name': 'Cogsworth Supply-Lift Cage', 'at': [15, 3],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            {'script': (
                'pbMessage(_INTL("COGSWORTH SUPPLY-LIFT HEAD — Cables groan upward toward Zenith\'s foundry rim."))\n'
                'if pbConfirmMessage(_INTL("Ride the cable cage back up to Cogsworth (400)?"))\n'
                + _transfer_rb(400, 58, 62, 'down', se='Door enter') + '\n'
                'end'
            )},
        ]}],
    })

    # 4. Lower Underveil Lift Cage (descends directly to 420 Underveil NW Gate at (11, 2)!)
    E.append({
        'type': 'event', 'name': 'Underveil Descent Lift Cage', 'at': [20, 36],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            {'script': (
                'pbMessage(_INTL("UNDERVEILED LOWER LIFT — Lantern glow and coal smoke drift up from the Lantern Tiers below."))\n'
                'if pbConfirmMessage(_INTL("Descend the lift shaft to Underveil - Lantern Tiers (420)?"))\n'
                + _transfer_rb(420, 11, 2, 'down', se='Door enter') + '\n'
                'end'
            )},
        ]}],
    })

    # 5. Canonical Ch17 Opening Beat: Rook Calder's Goodbye at the Upper Lift-Head (`story/36_SCRIPT_CH17.md` L75)!
    rook_rb = (
        f'if $game_switches[{S_ROOK_MIDSTAIR_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: I\'m heading back up on the next winch cycle. Keep your head down in Underveil — we\'ll see each other at the Festival."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: The union\'s strike banner is in shreds. Directorate traffic only now."))\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,sad]Rook: I\'m going back up. If I\'m holding the footage I\'ve got to be smiling on a screen by nine. If I leaked it — I\'ve got nowhere to be."))\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: I\'ll go anyway. Somebody should be up there who saw this. Good luck down in the Lantern Tiers."))\n'
        f'  $game_switches[{S_ROOK_MIDSTAIR_DONE}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Rook Calder (Midstair Goodbye)', 'at': [17, 5],
        'pages': [{'graphic': {'sprite': 'ROOK', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': rook_rb}]}],
    })

    # 6. Canonical Trial Sidequest: `NA_LIFT_STRIKE` ("The Lift Strike")!
    # Closes after S146 (the Purge), per `story/35_SCRIPT_CH16.md` L72!
    strike_rb = (
        f'if $game_switches[{S_CH16_PURGE}]\n'
        '  pbMessage(_INTL("Union Steward: They broke it. With the lifts still full. Directorate cables only until Nyx takes the tiers back."))\n'
        f'elsif $game_switches[{S_LIFT_STRIKE_DONE}]\n'
        '  pbMessage(_INTL("Union Steward: Thanks for arbitrating the hazard-pay ledger! Nadir commuters and Zenith servants both ride safe tonight."))\n'
        'else\n'
        '  pbMessage(_INTL("Union Steward: Welcome to Midstair — tolls on everything going up or down, and Meridian just doubled the shift quota (`NA_LIFT_STRIKE`)."))\n'
        '  if pbConfirmMessage(_INTL("Help mediate the lift-operators\' strike ledger between the Zenith clerks and Nadir riggers?"))\n'
        '    pbMessage(_INTL("You witness both manifests and sign the Accord fair-haulage charter. Cheers break out along the gantry!"))\n'
        '    pbReceiveItem(:FULLRESTORE)\n'
        '    pbReceiveItem(:METALCOAT)\n'
        f'    $game_switches[{S_LIFT_STRIKE_DONE}] = true\n'
        '    pbMessage(_INTL("Union Steward: Take this spare Metal Coat and Full Restore from the winch locker. The cages are yours anytime!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Lift-Workers Union Steward', 'at': [48, 25],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': strike_rb}]}],
    })

    # 7. Town Folk, Wayfarers' Telescope, Signs & Collectibles
    E.append(_npc('Commuting Servant', [24, 24], 'NPC 03', 'right', [
        'Zenith Servant: Half of us live down in Midstair and commute up to Lumen; half commute down to the Sump workshops. Everybody meets at the Pokémon Center for hot tea.',
    ]))
    E.append(_npc('Toll Clerk', [12, 20], 'NPC 14', 'down', [
        'Toll Clerk: Directorate curfew means no cargo barges up or down — just refugees and stubborn trainers.',
    ]))
    E.append(_npc('Crane Rigger', [46, 37], 'NPC 20', 'left', [
        'Crane Rigger: If you\'re heading to the Drownings, take the west catwalk back onto the Hanging Stair and climb all the way down — or take our lower lift straight into Underveil!',
    ]))
    E.append({
        'type': 'event', 'name': 'Midstair Overlook Telescope', 'at': [34, 43],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'From Midstair\'s hanging promontory, you can look UP at Cogsworth\'s brass smokestacks and DOWN into Underveil\'s lantern-lit spires simultaneously.',
        ]}],
    })
    E.append(_sign('Midstair Town Sign', [29, 24], 'MIDSTAIR — Borderland Waystation (Zenith / Nadir). Upper Lift: Cogsworth (400). West Catwalk: Hanging Stair (820). Lower Lift: Underveil (420).'))
    E.append(_sign('Strike Notice Board', [44, 24], 'LIFT-WORKERS\' UNION HALL — "Tolls on every crate, fair cable-pay for every rigger."'))
    E.append(_item_ball([39, 7], 'DUSKBALL', 'Item 830 DuskBall'))
    E.append(_hidden_item([39, 42], 'MAXPOTION', 'Hidden 830 MaxPotion'))

    _seal_cells(Lr, TID_LUMEN, [(29, 24), (44, 24)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_LUMEN, E, start=(15, 4), label='830 Midstair',
        check_rubric=True, outdoor=True,
        must_be_clear=[(15, 4), (20, 34), (32, 22), (32, 23), (0, 25), (33, 43)],
    )

    spec = {
        'id': 830,
        'name': 'Midstair',
        'parent': 820,
        'bgm': 'Lerucean Town',
        'field': 'SCRAPYARD',
        'tone': [-14, -10, 4, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 38, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': MIDSTAIR_HEAL_SPOT,
            'MapPosition': MIDSTAIR_POS,
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    _write_spec(830, Lr, spec, '830_midstair.yaml',
                '# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 830 Midstair (64x52, TS 60, :SCRAPYARD).\n')
    return Lr


# =================================================================================================
# 4. MAP 831 — MIDSTAIR POKÉMON CENTER (21x16, TS 34 via pckit.py — Zenith-Brass / Nadir-Slate Skin!)
# =================================================================================================
def build_831():
    """Bespoke 21x16 Town Regional Pokémon Center built via `pckit.py`!
    Combines Zenith-brass iron trim (`cogsworth`) with Nadir cliffside slate masonry (`underveil`):
      - 3-tile vaulted dark-slate cliffside stone back wall with warm brass cornice & twin gold banners
      - 7-wide unobstructed Healing Sanctuary (`slate_recessed` spotless 0x8f counter, ZERO white blotches!)
      - West Wayfarers' Tea Hearth & Rest Lounge (glowing iron stove + kettle, dark sofa, coffee table)
      - East Lift-Union Dispatch Desk, Chronicle Bookcase & Wayfarer Notice Board (ZERO floating mini-marts!)
      - Automatic TS 34 `PCK.apply_interior_shadows`, ZERO banned tiles, ZERO black void in 512x384 arrival viewport!"""
    W, H = 21, 16
    cx = 10
    fy0, fy1 = 3, 13
    vy, ey = 14, 15
    nx, ny = 10, 4
    c_x0, c_x1 = nx - 3, nx + 3   # 7..13 (7-wide unobstructed Healing Sanctuary!)
    cy = ny + 1                   # 5

    anc = {
        'size': (W, H), 'cx': cx, 'floor_y': (fy0, fy1),
        'vestibule_y': vy, 'exit_y': ey, 'exit_xs': (cx - 1, cx, cx + 1),
        'arrive': (cx, vy),
        'nurse': (nx, ny), 'healing_balls': (nx - 1, ny), 'heal_pod': (nx - 2, ny - 2),
        'counter_xs': (c_x0, c_x1), 'counter_y': cy, 'nurse_stand': (nx, ny + 2),
        'pc': (14, 3), 'pc_stand': (14, 4),
        'screen': (16, 2), 'town_map': (18, 2),
        'rest_bench': ((2, 9), (3, 9)), 'board': (15, 12),
        'npc_spots': ((6, 10), (14, 10), (7, 12)),
    }

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    # Hybrid Zenith-Brass / Nadir-Slate Regional Skin!
    cfg = dict(PCK.THEMES['underveil'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['banner_l'] = PCK.BANNER_GOLD_L
    cfg['banner_r'] = PCK.BANNER_GOLD_R
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [-4, -4, 4, 4]

    # Sculpted 21x16 Cliff-Waystation Footprint (chamfers strictly outside 512x384 arrival viewport -> 0px black void!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Floor Zones: Nadir dark charcoal hearth apron + Alpine slate wings + Zenith travertine Sanctuary Dais!
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 5, 6, z=0, mask=floor)     # West Wayfarer Hearth Slate Apron
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)     # Central Zenith-Trimmed Sanctuary Dais
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized Woven Sanctuary Runner & Warm Crimson/Silver Rugs (ZERO banned Gen-3 yellow floor stickers!)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 14, 7, 19, 11, z=1, mask=floor)

    # 3-Tile Vaulted Cliffside Back Wall: Lancet Windows, Zenith Gold Banners, Stone Pilasters & Media Bay!
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GOTHIC_LANCET_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North 7-Wide Unobstructed Healing Sanctuary (`slate_recessed` spotless 0x8f stone bar + brass lamps!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'slate_recessed', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='fern')
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 6, 5)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 14, 5)

    # West Wing: Cliffside Wayfarer's Iron Stove, Steaming Kettle & Rest Bench Lounge (ZERO fake stairs!)
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.BROWN_WOVEN_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_BLK, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.BROWN_WOVEN_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Lift-Union Dispatch Table, Ore Samples, Bookcase & Wayfarer Notice Board (ZERO floating mini-marts!)
    PCK._put_grid_force(L, PCK.ORE_RUBY, 17, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537
    L[2, 8, 17] = 4541
    L[2, 8, 18] = 4557
    L[1, 8, 19] = 4077
    PCK._put_grid_force(L, PCK.SHER_BOOKCASE, 17, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Events & Standard Poké Center Services
    board_rb = (
        'pbMessage(_INTL("MIDSTAIR CLIFFSIDE WAYSTATION BOARD — Act IV Notices:"))\n'
        'pbMessage(_INTL("1. HANGING STAIR (820): West catwalk rejoins the switchback descent to The Drownings (821)."))\n'
        'pbMessage(_INTL("2. LOWER LIFT DOCK: South terrace cage descends directly into Underveil - Lantern Tiers (420)."))\n'
        'pbMessage(_INTL("3. DIVE ADVISORY: Bring HM06 Dive (from Cogsworth Bathysphere Works) before exploring The Drownings and sunken Aurelia!"))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("MIDSTAIR TELEMETRY — Stormfront winds howling across The Brink (832); Sump water levels fallen 100 yards at The Drownings (821)."))\n'
        'pbMessage(_INTL("FIELD ADVISORY: Hanging Stair & Midstair fight on :SCRAPYARD, The Brink on :STORMFRONT, Drownings on :WATER_SURFACE, and Sunken Aurelia on :UNDERWATER / :CAVE."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("The iron stove radiates steady warmth against the cliffside chill. Rest on the bench?"))\n'
        'if pbConfirmMessage(_INTL("Take a breather and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon look refreshed and ready for the descent into Nadir!"))\n'
        'end'
    )
    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T830_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T830_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T830_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Midstair Telemetry Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Notice Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Wayfarer Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        _npc('Off-Duty Rigger', anc['npc_spots'][0], 'NPC 18', 'right', [
            'Off-Duty Rigger: Halfway up the cliff, nobody cares if your boots have Zenith brass or Nadir sump mud on them. Sit by the stove!',
        ]),
        _npc('Wayfarer Diver', anc['npc_spots'][1], 'NPC 15', 'left', [
            'Wayfarer Diver: The Fault pulled the sea back a hundred yards at the Drownings. If you have Dive, whole sunken streets of Aurelia are open below the mud flats!',
        ]),
        _npc('Refugee Elder', anc['npc_spots'][2], 'NPC 06', 'up', [
            'Refugee Elder: Nurse Joy hasn\'t slept since the Purge started down in Underveil. She\'s healed thirty exhausted teams already.',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 831 Midstair Pokémon Center')
    _check_ruby_syntax(events, '831 Midstair Pokémon Center')

    spec = {
        'id': 831,
        'name': 'Midstair Pokémon Center',
        'parent': 830,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': MIDSTAIR_HEAL_SPOT,
            'MapPosition': MIDSTAIR_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'underveil',
        '_layout': 'midstair_zenith_nadir',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 831 Midstair Pokémon Center (zenith_brass_nadir_slate/21x16)')
    print(f'  [831 Midstair PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '831.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(SPEC_DIR, '831_midstair_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 831 Midstair Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/831.npy')
    return L


# =================================================================================================
# 5. MAP 828 — IRONBLOOM (66x54, TS 60 PF Rejuv Lumen, :BLEED)
# =================================================================================================
def build_828():
    """Optional Bleed Zone (Cogsworth Steel Imprint): Rust that flowers — a flooded Gilder foundry
    and forged-iron botanical conservatory where iron has grown living petals in the Bleed!
    Features brass arbors, steam vents, flooded iron-oxide basins crossed by steel grates, crystalline
    blossom groves, Glassfall Sliver #5 at the heart of the Giant Rust-Flower Sanctuary, and Dr. Rennick's
    research camp!"""
    W, H = 66, 54
    kdict = {1: 'cvZ5_b6b', 2: 'rw5_b6b', 3: 'lmw5_b6b', 'default': 'cvZ5_b6b'}
    m = K.RMap(W, H, TID_LUMEN, seed=82817, water='Still water', kit=kdict)
    m.cls[:] = 'x'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Sculpted 3-Tier Flooded Foundry Conservatory (5-row dark obsidian & iron-brick cliffs!)
    m.ht[:] = 0
    m.ht[4:48, 6:60] = 1           # Flooded Foundry Floor & Canal Level
    m.ht[24:31, 0:8] = 1           # West Bleed Veil Entrance Arm <-> 832 The Brink!
    # North Elevated Conservatory Arbor Terrace (ht=2)
    m.ht[5:17, 12:54] = 2
    # East Giant Rust-Flower Sanctuary Dais (ht=2) connected to North Terrace via NE Bridge & flanked by ht=1 landing apron!
    m.ht[16:19, 43:49] = 2         # Seamless ht=2 connection from North Conservatory down onto East Sanctuary Dais!
    m.ht[18:33, 38:55] = 2         # Raised East Rust-Flower Sanctuary Dais!
    m.ht[33:39, 36:56] = 1         # South ht=1 landing apron below Dais!
    # Carve flooded water moat wrapping the Rust-Flower Heart Island & South Greenhouse Ruins!
    m.ht[17:45, 24:35] = 0         # Central Flooded Foundry Canal (crossed by 2 iron grate bridges!)
    m.ht[39:46, 35:55] = 0         # South Flooded Foundry Lagoon
    m.ht[34:46, 8:24] = 1          # SW Overgrown Slag Garden Loop (trainer + hidden loot!)

    # Stairs connecting Tiers (ylip = last high row!)
    m.stairs(18, 16, w=4, n=5)     # NW Arbor Stair (Tier 1 -> Tier 2 North Terrace)
    m.stairs(44, 32, w=4, n=5)     # South Dais Stair (Tier 1 apron -> Tier 2 East Sanctuary Dais!)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = 'd'
    m.cliffs()
    m.paint()

    # Value-Separated Bleed Foundry Flooring (deep chasm abyss -> cool riveted iron -> warm rusted brick -> brass-inlaid Heart!)
    _apply_ground_paving(m, (0, 0, W - 1, H - 1), 'deep')
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                m.L[1, y, x] = 0
            if h == 2:
                m.L[0, y, x] = P1('lm_low%d' % ((x * 5 + y * 3) % 4))
            elif h == 1:
                m.L[0, y, x] = P1('Q_f%d' % ((x * 3 + y * 5) % 4))

    # Flooded Foundry Water Basins (`Still water`)
    wmask = np.zeros((H, W), dtype=bool)
    wmask[18:46, 24:35] = True
    wmask[39:46, 35:55] = True
    wmask[m.ht > 0] = False
    _paint_water_mask(m, wmask, auto_name='Still water', cls_char='w')

    # Iron-Grate Bridges spanning the Flooded Foundry Canal (connecting ht=1 west <-> ht=1 east apron seamlessly!)
    br_rects = []
    br_rects.append(_paint_bridge_h(m, 22, 37, 35, 37, style='grate'))   # Main Mid-Canal Grate Bridge -> South Apron!
    br_rects.append(_paint_bridge_h(m, 22, 37, 41, 43, style='fw'))      # South Conservatory Timber Walk (loop!)
    br_rects.append(_paint_bridge_v(m, 36, 38, 36, 43, style='grate'))   # Connects South Walk onto ht=1 East Apron!

    # Giant Rust-Flower Sanctuary Plaza on East Heart Island (centered at x=46, y=26!)
    _apply_ground_paving(m, (40, 21, 52, 32), 'plaza')
    _inlay_box(m, 40, 21, 52, 32)
    _stamp_into(m, W, H, 'lm_sun', 44, 24, solid=False, copy_l0=True)

    # Ruined Ironwork Conservatory Architecture & Brass Arbors
    b_rects = []
    _stamp_into(m, W, H, 'wh_e', 14, 6, solid=True, top_rows=3, record_bldg=b_rects)        # Ruined Greenhouse North Hall
    _stamp_into(m, W, H, 'wh_a', 46, 6, solid=True, top_rows=3, record_bldg=b_rects)        # East Steam Foundry Conservatory
    _stamp_into(m, W, H, 'cv_customs', 27, 6, solid=True, top_rows=2, record_bldg=b_rects)  # Brass Glasshouse Pavilion
    _stamp_into(m, W, H, 'nr_ruin', 10, 36, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 49, 20, solid=True, top_rows=1)

    # Signature Living Rust-Flowers, Crystalline Iron-Petals, Steam Vents & Bleed Fissures!
    for fx, fy, st_nm in (
        (10, 21, 'nt_blossom'), (18, 22, 'nt_tree_pink'), (14, 30, 'nt_blossom'),
        (39, 20, 'nt_blossom'), (51, 22, 'nt_tree_pink'), (39, 30, 'nt_tree_red'), (51, 30, 'nt_blossom'),
        (10, 41, 'nt_tree_purp'), (20, 41, 'nt_blossom'), (38, 12, 'nt_tree_pink'), (23, 12, 'nt_blossom'),
    ):
        _stamp_into(m, W, H, st_nm, fx, fy, solid=True, top_rows=2)

    # Crystalline Iron-Petal Clusters (`cv_xrose2`, `cv_xsea2`, `gd_spire`) around the Rust-Flower Heart!
    for cx, cy, nm in (
        (42, 22, 'cv_xrose2'), (50, 22, 'cv_xrose2'), (42, 30, 'cv_xrose2'), (50, 30, 'cv_xrose2'),
        (46, 20, 'gd_spire'), (41, 26, 'cv_xsea2'), (51, 26, 'cv_xsea2'),
        (12, 26, 'cv_xrose2'), (16, 35, 'cv_xblue2'), (21, 14, 'cv_xrose2'), (42, 13, 'cv_xrose2'),
    ):
        _stamp_into(m, W, H, nm, cx, cy, solid=True, top_rows=1)

    # Steam Vents, Arc Lamps & Bleed Shimmer Floor Accents
    for sx, sy in ((8, 25), (21, 29), (38, 25), (53, 25), (15, 42)):
        _stamp_into(m, W, H, 'lm_steam0', sx, sy, solid=True, top_rows=1)
    for lx, ly in ((6, 24), (21, 25), (37, 25), (41, 15), (49, 15), (17, 34)):
        _stamp_into(m, W, H, 'lm_arclamp', lx, ly, solid=True, top_rows=2)

    # Bleed Veil Shimmer at the West Entrance (x=2, y=24..30) & Bleed Floor Veins
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for yy in range(25, 30):
        m.L[2, yy, 2] = veil_t[yy % 3]
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    for bx, by in ((11, 27), (15, 28), (19, 24), (43, 27), (48, 27), (45, 29), (14, 38), (18, 39)):
        if m.L[1, by, bx] == 0:
            m.L[1, by, bx] = bleed_t[(bx + by) % 3]

    # Lush Bleed Wild Encounter Grass Beds (triggers [828] Ferrothorn/Klefki/Aggron/Steelix/Scizor/Aegislash/Metagross!)
    for x0, y0, x1, y1 in (
        (8, 28, 17, 33),
        (12, 37, 21, 43),
        (25, 13, 37, 16),
        (38, 21, 41, 25),
        (51, 25, 55, 33),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    Lr = RC.resolve(m.L, TID_LUMEN)
    _fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Directional Shadows, Bridge Under-Shadows & Cliff-Base AO
    avoid = [(2, 27), (1, 27), (0, 27), (46, 26)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [828 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # ---- Events (Canonical Ch17 Ironbloom) ----
    E = []
    # 1. West Bleed Veil Exit <-> 832 The Brink (East Spur at 85, 24!)
    _warp_strip(E, 'Bleed Veil to The Brink', [(0, y) for y in range(25, 30)], 832, 85, 24, 'left', se='Door exit')

    # 2. Canonical Glassfall Sliver #5 at the heart of the Giant Rust-Flower! (`story/36_SCRIPT_CH17.md` L415)
    E.append(_sliver_event(
        S_SLIVER_IRONBLOOM, 5, [46, 26],
        'At the pulsing heart of the largest forged-iron blossom, hammered petals curl gently around a singing splinter of Glassfall crystal.',
        'Recovered Nadir Glassfall Sliver (5/5) (plus a Star Piece) from the heart of Ironbloom!',
        'The giant rust-flower\'s iron petals sway quietly in the Bleed.',
        name='Glassfall Sliver 5 (Ironbloom Heart)',
    ))

    # 3. Canonical Ironbloom Field Researcher Trainer (verified FREE PBS trainer with +100/+200!)
    E.append(_trainer_event(
        'Researcher Odilon', [17, 36], 'trainer_PAINTER', 'up',
        'PAINTER', 'Odilon',
        'They\'re iron. They\'re also, measurably, alive. I\'ve stopped writing "impossible" in my notes — I just write "Tuesday"! Care for a field test?',
        'Remarkable resonance! Take a look at the central blossom across the iron grate — the Bleed is strongest there.',
        field='BLEED', sight=3,
    ))

    # 4. Lore Plaques, Static Ferrothorn Flora Flavor & Items
    E.append({
        'type': 'event', 'name': 'Blooming Ferrothorn', 'at': [43, 29],
        'pages': [{'graphic': {'sprite': 'Followers/FERROTHORN', 'dir': 'down'}, 'trigger': 'action', 'commands': [
            'A wild Ferrothorn rests peacefully among the metallic rose-petals, humming in key with Cogsworth\'s Steel Imprint.',
        ]}],
    })
    E.append(_sign('Ironbloom Conservatory Plaque', [11, 25], 'IRONBLOOM — Old Gilder Foundry & Botanical Annex (BLEED ZONE). Warning: Steel Imprint saturation extreme. Escape Ropes function normally.'))
    E.append(_item_ball([32, 14], 'IRONPLATE', 'Item 828 IronPlate'))
    E.append(_item_ball([53, 37], 'SYNTHETICSEED', 'Item 828 SyntheticSeed'))
    E.append(_hidden_item([14, 42], 'MAXREVIVE', 'Hidden 828 MaxRevive'))

    _seal_cells(Lr, TID_LUMEN, [(11, 25)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_LUMEN, E, start=(2, 27), label='828 Ironbloom',
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 27), (0, 27), (46, 27), (17, 35)],
    )

    spec = {
        'id': 828,
        'name': 'Ironbloom',
        'parent': 832,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [12, -16, 18, 22],
        'fog': {'name': 'prismfall_spores', 'opacity': 48, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': -1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 21, 16],
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    _write_spec(828, Lr, spec, '828_ironbloom.yaml',
                '# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 828 Ironbloom (66x54, TS 60, :BLEED).\n')
    return Lr


# =================================================================================================
# 6. MAP 821 — THE DROWNINGS (84x68, TS 55 PF Rejuv City, :WATER_SURFACE, DiveMap: 822)
# =================================================================================================
def build_821():
    """Route 32 — The Drownings: Nadir's sunken drowned coast drained by the Fault!
    Features:
      - Exposed tidal mud flats (`DirtDark`), drying kelp, tide pools (`Ocean`), half-submerged Aurelian
        marble arches (`pf_seaarch`, `nr_ruin`, `nr_col`), storm-weathered timber piers & elevated boardwalks!
      - Stranded boats (`hb_boat1..4`), stilt fish-gutting sheds, and the canonical Mudlark's Grand Piano (`mn_piano`)!
      - 3 Deep-Blue Dive Trenches (`Sea deep`, tag=5) 100% 1-to-1 coordinate synced with `822 Under the Drownings`!
      - SW Mud-Bank Surf Islet hiding canonical **SWAMPERTITE** (`pf_mega_stone(:SWAMPERTITE)`)!
      - East Cliff Coastwatch Vault Door to **838 Accord Archive** (`standing(:ACCORD) >= 4` branch hook)!
      - North Gate <-> `820 The Hanging Stair`, West Harbor Pier <-> `420 Underveil` & Bathysphere Diver -> `822`!"""
    W, H = 84, 68
    kdict = {1: 'rw5_b6b', 2: 'lmw5_b6b', 3: 'lmw5_b6b', 'default': 'rw5_b6b'}
    m = K.RMap(W, H, TID_CITY, seed=82132, water='Ocean', kit=kdict)
    m.cls[:] = 'w'
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        's': ('Sand shore_2', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
        'u': ('Gravel Spring', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-Tier Drained Coast Topography (leaving ALL 3 DROWN_DIVE_ZONES 100% open ocean water!)
    # DROWN_DIVE_ZONES: (12..17, 27..32), (28..34, 30..35), (46..51, 26..31)
    m.ht[:] = 0
    # 1. North Cliffside Foot & Hanging Stair Landing (ht=2 -> steps down to ht=1 tidal causeway!)
    m.ht[0:12, 26:58] = 2          # North Arrival Cliff Terrace (encloses 42, 2 from 820!)
    m.ht[12:19, 20:64] = 1         # North Drained Wharf & Mudlark Settlement Strip

    # 2. West Harbor Headland -> 420 Underveil Lantern Tiers (ht=1, x=0..11, y=38..54)
    m.ht[38:54, 0:11] = 1
    m.ht[40:50, 11:18] = 1

    # 3. Central-South Drained Mudflat & Piano Bar Islet (ht=1, south of Dive Trenches: x=24..54, y=42..56)
    m.ht[42:56, 24:54] = 1
    m.ht[45:53, 52:60] = 1

    # 4. East Coastwatch Cliff Headland (ht=2 cliff housing the sealed 838 Accord Archive Vault Door!)
    m.ht[10:26, 62:82] = 2
    m.ht[26:55, 60:80] = 1         # Lower East Tidal Causeway & Lighthouse Crag Apron
    m.ht[38:48, 66:80] = 2         # SE Storm-Beacon Crag

    # 5. SW Mud-Bank Islet (ht=1, linked by low-tide storm planks & surrounded by Surf water — hosts canonical SWAMPERTITE!)
    m.ht[56:64, 8:19] = 1

    # Grand Stepped Stairs (ylip = last high row!)
    m.stairs(40, 11, w=5, n=5)     # North Cliff Landing Stair (x=40..44, aligned with arrival (42, 2)!)
    m.stairs(66, 25, w=4, n=5)     # East Coastwatch Vault Approach Stair (x=66..69)
    m.stairs(69, 47, w=4, n=5)     # SE Beacon Crag Stair (x=69..72)

    # Surface Classes: Keep clean walkable '.' so m.paint() doesn't leave snowy Sand shore_2 on L1 over blue ocean!
    m.cls[:] = 'w'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Paint Open Ocean (`Ocean`) + Exact 1-to-1 Deep-Blue Dive Trenches (`Sea deep`, tag=5!)
    ocean_mask = (m.ht == 0)
    _paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')
    deep_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in DROWN_DIVE_ZONES:
        deep_mask[y0:y1 + 1, x0:x1 + 1] = True
    assert not (deep_mask & (m.ht > 0)).any(), '821 Dive zone overlaps elevated land!'
    _paint_water_mask(m, deep_mask, auto_name='Sea deep', cls_char='W')

    # Clean Value-Separated Coastal Land Flooring directly on L0 (L1=0 -> ZERO blue square holes under piano or boats!)
    mud_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if h == 2:
                m.L[0, y, x] = cob_t
            elif 12 <= y <= 18 and 34 <= x <= 49:
                m.L[0, y, x] = flg_t         # North Wharf Flagstones
            elif (42 <= y <= 55 and 30 <= x <= 47) or (56 <= y <= 63 and 8 <= x <= 18):
                m.L[0, y, x] = grv_t         # Drained Tidal Gravel-Sand Mudbar (Piano Flat & Swampertite Islet!)
            else:
                m.L[0, y, x] = mud_t         # Dark Drained Sump Mudflats!

    # Storm-Weathered Elevated Timber Boardwalks & Piers linking ALL Walkable Headlands around the Dive Trenches!
    br_rects = []
    # 1. North Wharf -> West Harbor Boardwalk (skirting north of West Dive Trench y=27..32!)
    br_rects.append(_paint_bridge_h(m, 6, 23, 19, 21, style='fw'))
    br_rects.append(_paint_bridge_v(m, 6, 8, 21, 40, style='fw'))
    # 2. West Harbor -> Central Mudflat Islet Pier (south of Dive Trenches y=30..35!)
    br_rects.append(_paint_bridge_h(m, 16, 26, 44, 46, style='fw'))
    # 3. North Wharf -> Central Dive-Watch Jetty (between West & Central Dive Trenches, x=21..23!)
    br_rects.append(_paint_bridge_v(m, 21, 23, 17, 45, style='fw'))
    # 4. Central Mudflat Islet -> East Coastwatch Causeway Bridge (x=53..62, y=45..47)
    br_rects.append(_paint_bridge_h(m, 53, 62, 45, 47, style='fw'))
    # 5. Central Dive-Bell Viewing Pier extending right to the north rim of Central Dive Trench (x=30..32, y=17..28!)
    br_rects.append(_paint_bridge_v(m, 30, 32, 17, 28, style='fw'))
    # 6. Weathered Low-Tide Timber Causeway out to SW Mud-Bank Islet (x=9..10, y=52..57!)
    br_rects.append(_paint_bridge_v(m, 9, 10, 52, 57, style='fw'))

    # 1:2:3 Coastal Ruin & Stilt-Harbor Architecture (Half-Submerged Aurelian Spires, Sea-Arches, Fish Sheds, Lighthouse!)
    b_rects = []
    _stamp_into(m, W, H, 'gt_tower', 36, 1, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'gt_tower', 46, 1, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'wh_d', 27, 2, solid=True, top_rows=3, record_bldg=b_rects)        # North Stilt Fish-Gutting Shed
    _stamp_into(m, W, H, 'wh_c', 50, 3, solid=True, top_rows=2, record_bldg=b_rects)
    # East Coastwatch Cliff Vault Facade (`lb_gate` 8x5 — sealed door to 838 Accord Archive!)
    _stamp_into(m, W, H, 'lb_gate', 67, 13, solid=True, top_rows=2, record_bldg=b_rects)
    # Towering Drowned-Coast Lighthouse on SE Storm-Beacon Crag (5x16 tall!)
    _stamp_into(m, W, H, 'lighthouse', 72, 26, solid=True, top_rows=11, record_bldg=b_rects)
    # West Underveil Harbor Wharf House
    _stamp_into(m, W, H, 'sp_fish', 10, 41, solid=True, top_rows=2, record_bldg=b_rects)
    _stamp_into(m, W, H, 'hb_crane', 15, 41, solid=True, top_rows=2)

    # Half-Submerged Aurelian Marble Arches, Sea Stacks & Sunken Tower-Tops rising out of the water!
    _stamp_into(m, W, H, 'pf_seaarch', 36, 22, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 53, 35, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 35, 58, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seaarch', 64, 57, solid=True, top_rows=3)
    _stamp_into(m, W, H, 'pf_seastack', 13, 50, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack2', 56, 22, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack', 24, 59, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack2', 49, 59, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack', 3, 28, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_seastack2', 2, 12, solid=True, top_rows=2)
    for rx, ry in ((42, 60), (57, 60)):
        _stamp_into(m, W, H, 'nr_ruin', rx, ry, solid=True, top_rows=1)
    for cx, cy in ((26, 44), (50, 44), (35, 51), (46, 51), (62, 34), (75, 19), (28, 60), (75, 59), (4, 58)):
        _stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)
    # Ocean water glints, sea-rocks, buoys & drying kelp fringes for rich coastal texture!
    for gx, gy in ((10, 25), (19, 34), (26, 27), (36, 37), (44, 34), (54, 28), (42, 20), (15, 36), (25, 40), (52, 41), (32, 62), (55, 57), (21, 58)):
        if not deep_mask[gy, gx] and m.ht[gy, gx] == 0 and m.L[1, gy, gx] == 0:
            m.L[1, gy, gx] = P1('hb_glint%d' % ((gx + gy) % 4))
    for bx, by in ((11, 26), (27, 29), (45, 25), (53, 31), (19, 26), (35, 34)):
        if not deep_mask[by, bx] and m.ht[by, bx] == 0 and m.L[1, by, bx] == 0:
            _stamp_into(m, W, H, 'hb_buoy', bx, by, solid=True, top_rows=0)
    for wrx, wry in ((14, 15), (18, 24), (25, 36), (38, 38), (48, 37), (56, 33), (22, 54), (44, 58), (60, 56), (78, 44)):
        if not deep_mask[wry, wrx] and m.ht[wry, wrx] == 0 and m.L[1, wry, wrx] == 0:
            m.L[1, wry, wrx] = P1('cs_wrock%d' % ((wrx + wry) % 3))

    # Stranded Boats in the Mud, Drying Kelp, Anchor, Lamps & THE MUDLARK'S GRAND PIANO (`mn_piano`)!
    _stamp_into(m, W, H, 'hb_boat1', 29, 46, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_boat2', 47, 49, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_boat3', 55, 14, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_boat4', 10, 58, solid=True, top_rows=1)      # Stranded boat on SW Swampertite islet!
    _stamp_into(m, W, H, 'mn_piano', 38, 47, solid=True, top_rows=1)      # Canonical Mudlark's Piano!
    _stamp_into(m, W, H, 'pf_anchor', 33, 50, solid=True, top_rows=2)
    for lx, ly in ((39, 14), (45, 14), (9, 44), (27, 45), (52, 46), (65, 22), (71, 22), (31, 27)):
        _stamp_into(m, W, H, 'hb_lamp2', lx, ly, solid=True, top_rows=1)

    # Coastal Wild Encounter Grass / Sea-Reeds (`K.SH_TALL` — triggers [821] Skuntank/Kilowattrel/Pelipper/Corviknight/Pincurchin!)
    for x0, y0, x1, y1 in (
        (22, 14, 30, 18),
        (50, 14, 59, 18),
        (27, 51, 35, 55),
        (45, 51, 53, 55),
        (61, 31, 67, 39),
        (13, 59, 18, 63),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    Lr = RC.resolve(m.L, TID_CITY)
    _fix_autotiles_single_layer(Lr)

    # Apply depthkit.py Directional Shadows, Bridge Under-Shadows over Water & Cliff/Quay Water AO!
    avoid = [(42, 2), (42, 1), (42, 0), (1, 46), (0, 46), (71, 18), (15, 60)] + [
        (x, y) for x0, y0, x1, y1 in DROWN_DIVE_ZONES for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)
    ]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CITY,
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
    print(f'  [821 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # ---- Events (Canonical Ch17 The Drownings) ----
    E = []
    # 1. North Gate <-> 820 The Hanging Stair (South Causeway at 36, 69!)
    _warp_strip(E, 'Gate to Hanging Stair', [(x, 0) for x in range(40, 45)], 820, 36, 69, 'up', se='Door exit')
    # 2. West Harbor Pier <-> 420 Underveil - Lantern Tiers (NE Gate at 74, 2!)
    _warp_strip(E, 'Pier to Underveil', [(0, y) for y in range(44, 49)], 420, 74, 2, 'down', se='Door enter')

    # 3. Bathysphere Dive Guide at Central Dive-Bell Pier (also lets players dive straight into 822!)
    dive_821_rb = (
        'pbMessage(_INTL("Coastwatch Diver: Three deep-blue trenches drop straight down into Under the Drownings (822) — old Aurelian streets with fish swimming through the arches."))\n'
        'pbMessage(_INTL("Coastwatch Diver: Surf out and use HM06 Dive anywhere over the dark indigo trenches, or take my winch bell straight down."))\n'
        'if pbConfirmMessage(_INTL("Descend in the diving bell to Under the Drownings (822)?"))\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.surfing = false if $PokemonGlobal\n'
        '    $PokemonGlobal.diving = true if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 822\n'
        '    $game_temp.player_new_x = 31\n'
        '    $game_temp.player_new_y = 32\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Coastwatch Dive Master', 'at': [31, 26],
        'pages': [{'graphic': {'sprite': 'NPC 15', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': dive_821_rb}]}],
    })

    # 4. Canonical Coastwatch Vault Door -> 838 Accord Archive (`standing(:ACCORD) >= 4` branch hook!)
    archive_rb = (
        'acc = (defined?(pf_standing) ? pf_standing(:ACCORD).to_i : 0)\n'
        'if acc >= 4\n'
        '  if pbRgssExists?("Data/Map838.rxdata")\n'
        '    pbMessage(_INTL("The Accord seal recognizes your standing! The bronze Coastwatch bulkhead swings inward with a hiss of dry three-hundred-year-old air."))\n'
        + '    ' + _transfer_rb(838, 17, 27, 'up', se='Door enter').replace('\n', '\n    ') + '\n'
        '  else\n'
        '    pbMessage(_INTL("ACCORD ARCHIVE (838) — Your Accord standing unlocks the Coastwatch vault seal! Inside, Brann Holloway guards Maren\'s original Concordance Articles (Map 838 branch pending)."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("A heavy bronze Coastwatch vault door, exposed by the drained sea for the first time in three hundred years. Its Accord crest refuses to turn (requires high Accord Standing >= 4)."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Coastwatch Archive Door (838)', 'at': [71, 18],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': archive_rb}]}],
    })

    # 5. Canonical Mudlark & Grand Piano (`story/36_SCRIPT_CH17.md` L88!)
    E.append(_npc('Mudlark Collector', [41, 48], 'NPC 20', 'left', [
        'Mudlark: Sump went in a night. Fault pulled the plug.',
        'Mudlark: Everything the Barons ever dropped in it\'s lying out here. Cracked Poké Balls. Synchro-Collars. A grand piano. I\'m keeping the piano.',
    ]))
    E.append({
        'type': 'event', 'name': 'Stranded Grand Piano', 'at': [39, 49],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'A salt-warped rosewood grand piano half-buried in tidal mud. Striking middle C rings out startlingly clear across the Drownings.',
        ]}],
    })

    # 6. Canonical Hidden Mega Stone: SWAMPERTITE on the SW Mud-Bank Surf Islet!
    # (`plugins/Prismfall Mega/001_Mega_Config.rb` L97 & `design/TRIAL_EVENTS.yaml` L589)
    E.append(_mega_stone_event(
        821, [15, 60], 'SWAMPERTITE',
        'A mud-caked stone pulses beneath the tide-line of this surf islet — requires 15 Warden Badges to claim.',
        'Half-buried in the warm tidal clay of the mud-bank islet: a glistening Swampertite!',
        'Only a smooth hollow in the mud-bank remains.',
        req_badges=15, name='Mega Stone: SWAMPERTITE',
    ))

    # 7. Three Canonical Drownings Trainers (verified FREE PBS trainers with +100/+200!)
    E.append(_trainer_event(
        'Old Fisher Aegir', [22, 36], 'trainer_FISHERMAN', 'right',
        'FISHERMAN', 'Aegir',
        'Thirty years I cast off these pilings, and now I can walk to my best fishing hole! Let\'s see what you caught!',
        'Ha! Strong line you\'ve got. Try Diving in those indigo trenches if you want to see real sunken Aurelia!',
        field='WATER_SURFACE', sight=3,
    ))
    E.append(_trainer_event(
        'Puddle Swimmer Ondine', [45, 45], 'trainer_SWIMMER_F', 'up',
        'SWIMMER_F', 'Ondine',
        'The tide-line\'s a hundred yards out, so we\'re claiming the deep puddle-lakes! Ready for a Water Surface clash?',
        'Made a splash! Watch your step around the broken Aurelian arches — the stone\'s slick with kelp.',
        field='WATER_SURFACE', sight=4,
    ))
    E.append(_trainer_event(
        'Mudlark Rolf', [63, 41], 'trainer_SAILOR', 'left',
        'SAILOR', 'Rolf',
        'Finders keepers on the drained coast! If you want past my salvage claim toward the Coastwatch cliff, battle me for it!',
        'Fair salvage! That old bronze door up the cliff stairs has the Accord\'s crest stamped right on it.',
        field='WATER_SURFACE', sight=3,
    ))

    # 8. Field Medic, Signs & Collectibles
    E.append({
        'type': 'event', 'name': 'Drownings Wharf Medic', 'at': [37, 16],
        'pages': [{'graphic': {'sprite': 'NPC 06', 'dir': 'down'}, 'trigger': 'action', 'commands': [{
            'script': (
                'pbMessage(_INTL("Coastwatch Medic: The drained Sump stinks of salt and old poison. Want me to patch up your party before you cross?"))\n'
                'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
                '  pbSEPlay("Heal party", 80, 100)\n'
                '  pbFadeOutIn do\n'
                '    $player.heal_party if $player\n'
                '  end\n'
                '  pbMessage(_INTL("Coastwatch Medic: Good as new. Keep Dive ready if you head into the trenches!"))\n'
                'end'
            ),
        }]}],
    })
    E.append(_sign('Drownings Sign', [45, 16], 'THE DROWNINGS (Route 32) — West Pier: Underveil Lantern Tiers (420). Deep Trenches: Dive to Under the Drownings (822) & Aurelia (824).'))
    E.append(_sign('Coastwatch Cliff Plaque', [65, 21], 'COASTWATCH ARCHIVE VAULT — Sealed AF 0 by the Accord. High Standing required.'))
    E.append(_item_ball([68, 52], 'DIVEBALL', 'Item 821 DiveBall'))
    E.append(_item_ball([12, 49], 'BIGPEARL', 'Item 821 BigPearl'))
    E.append(_hidden_item([49, 53], 'MYSTICWATER', 'Hidden 821 MysticWater'))

    _seal_cells(Lr, TID_CITY, [(45, 16), (65, 21)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    _verify_map_strict(
        Lr, TID_CITY, E, start=(42, 2), label='821 The Drownings',
        check_rubric=True, outdoor=True,
        must_be_clear=[(42, 2), (42, 0), (0, 46), (71, 18), (31, 25)],
        allow_surf_events=('Mega Stone: SWAMPERTITE',),
    )

    spec = {
        'id': 821,
        'name': 'The Drownings',
        'parent': 820,
        'bgm': 'Surfing',
        'field': 'WATER_SURFACE',
        'tone': [-14, -6, 12, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 42, 'blend': 0, 'zoom': 200, 'sx': 2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'DiveMap': 822,
            'Weather': ['Rain', 20],
            'MapPosition': [0, 18, 19],
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    _write_spec(821, Lr, spec, '821_the_drownings.yaml',
                '# GENERATED by mapgen/layouts/act4_drowned_descent.py (Act IV Batch 6B): 821 The Drownings (84x68, TS 55, :WATER_SURFACE, DiveMap 822).\n')
    return Lr


def build_all():
    print('=== Building Act IV Batch 6B Part A (6 Maps: 832, 820, 830, 831, 828, 821) ===')
    out = {}
    out[832] = build_832()
    out[820] = build_820()
    out[830] = build_830()
    out[831] = build_831()
    out[828] = build_828()
    out[821] = build_821()
    print('=== Part A COMPLETE (6/6 maps built & strictly verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
