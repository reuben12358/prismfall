#!/usr/bin/env python3
"""layouts/skyreach_town.py — Act 3 Batch 3J: Skyreach Town Wards & Interiors (7 Maps: 320..326):
  - 320 Skyreach - Mast Ward          (40x48, TS 60 PF Rejuv Lumen, Outdoor, :STORMFRONT, rubric: true)
      Zenith's wind-swept cliffside airship mooring spire rising into the Stormfront:
      * North Storm-Chasm Rim & Twin Airship Boarding Piers with hovering Gale Post & Sallow Line
        airships (lm_airship), towering mooring masts (lm_mast), wind-banners & lightning beacons.
      * North-Central Gale Post Gym Hangar (lb_council -> SR_GYM -> 330) framed by twin intact
        blazing braziers (fw_brazier, 0 detached pf_glow!), crimson boarding runner & Gym plaque.
      * Upper Spire Plaza: Skyreach Pokémon Center (lb_pc -> SR_PC -> 321, HealingSpot [320, 8, 19]),
        Gale Post Hall (lb_gate -> SR_POST -> 325), Golden Compass Sunburst (lm_sun), Mandate Curfew
        Monitor Screen (dynamic V133 >= 7 dawn news), & East Skybridge Archway (39, 18..20 -> 324).
      * Mid Spire Commercial Terrace: Skyreach Mart (cv_mart -> SR_MART -> 322), Mast Ward Courier
        Row with live Dead-Letter Door (ZE_RETURN_TO_SENDER), & West Gantry Exit (0, 32..34 -> 323).
      * South Cloudstair Summit Terrace: Directorate watchpost & guarded PBMoveRoute::BACKWARD exit
        (18..21, 47 -> 726 Cloudstair Summit).
  - 321 Skyreach Pokémon Center       (15x11, TS 34 Prismfall Interior — Gold Standard 261/301 Layout!)
      Pure black void 5437, symmetrical 5-wide 0x8f U-counter (7 tiles verified), Nurse + Healing balls
      + PC + unobstructed Town Map size(2,1), Mandate Arch Screen (PRIORITY GUEST / SUSPENDED V133>=7),
      Wardens' Circular Board (Juno / Dorian / conditional Anja), Gale Post desk, full 3-wide exit
      carpet (6..8, 10) <-> SR_PC (320).
  - 322 Skyreach Mart                 (12x10, TS 34 Prismfall Interior — Gold Standard 262/302 Layout!)
      Pure black void 5437, flush 5-tile 0x8f L-counter, canonical Ch12 PBS items + dynamic V133 >= 7
      SUSPENDED terminal scene, complete 2x2 crimson doormat with twin exit warps (5..6, 9) <-> SR_MART.
  - 323 Skyreach - Lower Gantries     (30x48, TS 60 PF Rejuv Lumen, Outdoor, :STORMFRONT, rubric: true)
      Three vertical cliffside timber-and-steel gantry tiers clinging beneath Mast Ward: cargo cranes
      (hb_crane), caged cargo lifts (lm_lift), wind turbines, supply yards, Sky-River Guide Master
      awarding HM05 Waterfall once Badge 11 is won, Lower Gantries Dead-Letter Door, bidirectional
      connections to 320 Mast Ward (29, 10..12) & 326 Smugglers' Gantry (0, 36..38), and guarded
      PBMoveRoute::BACKWARD lower lift to 732 The Tetherline (13..16, 47).
  - 324 Skyreach - Skybridge Ward     (48x30, TS 60 PF Rejuv Lumen, Outdoor, :STORMFRONT, rubric: true)
      Sweeping elevated suspension skybridges spanning wind-carved spires over the Stormfront chasm!
      Connects bidirectionally to 320 Mast Ward (0, 14..16) & 325 Gale Post Hall East Balcony (24, 10),
      plus guarded PBMoveRoute::BACKWARD exits north -> 744 Stormwatch Spire (23..25, 0) & east -> 740
      Conductors' Causeway (47, 14..16), Skybridge Child, & Skybridge Dead-Letter Door!
  - 325 Gale Post Hall                (25x17, TS 60 PF Rejuv Lumen cvY Mansion-Guildhouse Interior)
      Odessa's grand airmail sorting hall & courier guildhouse! Floor-to-ceiling pigeonholes, sorting
      counters, hanging brass chandeliers (0 detached pf_glow!), Postmaster Halloran (live
      pf_trial_talk(:GALE_POSTMASTER) for ZE_RETURN_TO_SENDER), Zenith Prize Exchange Board
      (pf_trial_board(:ZENITH)), Professor Larch & Warden Odessa, 3 solid airmail plaques (0
      over_trigger?), visible PPUP (hidden=False), full-width 3-wide south exit carpet (11..13, 16)
      <-> SR_POST (320) + East Skybridge Balcony door (23, 10) <-> 324!
  - 326 Skyreach - Smugglers' Gantry  (30x30, TS 60 PF Rejuv Lumen, Outdoor, :STORMFRONT, rubric: true)
      Hidden lower-cliff contraband catwalk & refugee-smuggling berth tucked under Lower Gantries
      (29, 14..16 <-> 323)! Jutting NW skiff berth with moored Gale Post skiff ("Flight Safety"),
      refugee berths, intact braziers (fw_brazier), rain puddle mirror-gag event, Kit, smugglers,
      2 visible Poké Balls (RARECANDY, DUSKBALL — hidden=False!) + 1 hidden NUGGET (L2==0!).

Canonical sources:
  - design/maps.json (320..326), design/ROUTES.yaml (726, 732, 740, 744), design/FLAGS.md (V133 CH12_STEP)
  - story/31_SCRIPT_CH12.md (Skyreach curfew, Gale Post Hall, Flight Safety, mirror gag, Mart status)
  - plugins/Prismfall Trials/152_Talk_Megas.rb (:GALE_POSTMASTER, :DEAD_LETTER_DOOR)

Run:
    /usr/bin/python3 -I mapgen/layouts/skyreach_town.py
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

import lumenkit as LK
from lumenkit import City, sz
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from terrain import NB2AUTO
from interiorkit import TF

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_SKY = 60        # PF Rejuv Lumen: airships, mooring masts, skybridges, brass railings, mansion props
TID_INT = 34        # Prismfall Interior
VOID34 = 5437
SKY_POS = [0, 19, 14]
SKY_HEAL_SPOT = [320, 8, 19]    # Walkable paved porch tile directly south of lb_pc door (8, 18) on 320!
V_CH12_STEP = 133               # CH12_STEP (design/FLAGS.md)


# =================================================================================================
# Shared Anti-P0 Event, Tile, Syntax, Rubric & Strict Reachability Helpers
# =================================================================================================
def _guarded_unbuilt_transfer(map_id, tx, ty, direction, blocked_text):
    """Guarded exit to an unbuilt connecting map using uppercase PBMoveRoute::BACKWARD (0 meta-text)."""
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    ruby = (
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = %d\n'
        '  $game_temp.player_new_x = %d\n'
        '  $game_temp.player_new_y = %d\n'
        '  $game_temp.player_new_direction = %d\n'
        '  $scene.transfer_player\n'
        'end' % (map_id, tx, ty, dir_num)
    )
    return [{
        'if': 'pbRgssExists?("Data/Map%03d.rxdata")' % map_id,
        'then': [{'script': ruby}],
        'else': [
            blocked_text,
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ],
    }]


def _make_npc(name, at, sprite, d, lines, move='fixed'):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id):
    """Explicit visible Poké Ball item (hidden=False ALWAYS!)."""
    return {'type': 'item', 'name': 'Item', 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id):
    """Explicit hidden item (verified L2 == 0 so no opaque overhead canopy covers it!)."""
    return {'type': 'item', 'name': 'HiddenItem', 'at': list(at), 'item': item_id, 'hidden': True}


def _dead_letter_door(map_id, name, at, idle_text):
    """Live ZE_RETURN_TO_SENDER door event (self-switch A prevents double-delivering to the same door)."""
    ruby = (
        f'if !$game_self_switches[[{map_id}, @event_id, "A"]] && (pf_trial_ready?(:DEAD_LETTER_DOOR) rescue false)\n'
        f'  pbSEPlay("Anim/Knock", 90, 100)\n'
        f'  pbWait(0.25)\n'
        f'  pbSEPlay("Anim/Knock", 90, 100)\n'
        f'  pf_trial_talk(:DEAD_LETTER_DOOR)\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        f'  $game_map.need_refresh = true\n'
        f'elsif $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("The shutters stay drawn. A brass postmark sticker now sits neatly beside the handle."))\n'
        f'else\n'
        f'  pbMessage(_INTL({idle_text!r}))\n'
        f'end'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'trigger': 'action',
            'commands': [{'script': ruby}],
        }],
    }


def _fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        slots = np.unique(layer[auto_mask] // 48)
        for slot in slots:
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _place_arch(m, name, x, y, mark_base=True, force_z1_bot=False):
    st = STAMPS[name]
    h, w = st['h'], st['w']
    for dy in range(h):
        for dx in range(w):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for z in (1, 2):
                t = st['layers'][z][dy][dx]
                if t:
                    tz = 1 if (force_z1_bot and dy == h - 1 and z == 2) else z
                    m.over.append((tz, xx, yy, t))
                    m.keep_clear.add((xx, yy))
                    if mark_base and (z == 1 or dy == h - 1):
                        m.taken[yy, xx] = True


def _abyss_piece(m, name, x, y):
    """Place an airship, mooring mast, storm pylon, or skiff cleanly inside non-walkable sky-void bays."""
    st = STAMPS[name]
    for dy in range(st['h']):
        for dx in range(st['w']):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for z in (1, 2):
                t = st['layers'][z][dy][dx]
                if t:
                    m.over.append((z, xx, yy, t))


def _place_brazier(m, bx, by, braziers_list):
    """Place intact 1x2 fw_brazier (flame on L2 at (bx,by), solid base on L1 at (bx,by+1))."""
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    m.keep_clear.add((bx, by))
    braziers_list.append((bx, by))


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _paint_sunburst(m, sx, sy):
    sun_L = STAMPS['lm_sun']['layers'][0]
    for dy in range(5):
        for dx in range(5):
            xx, yy = sx + dx, sy + dy
            if m.inb(xx, yy) and not m.cliff[yy, xx]:
                m.L[0, yy, xx] = sun_L[dy][dx]
                m.L[1, yy, xx] = 0


def _dress_storm_chasm(m, seed=1):
    """Leave sky-chasm abyss cells clean (zero opaque black lm_nadir night-city boxes floating over the Skyreach Clouds daylight panorama!)."""
    return


def _seal_doors(Lr, tid, door_pts):
    """Seal non-enterable decorative building door tiles (pas=0x0) with invisible PG.blocker(pas=0xf,pri=0) on L2."""
    blk = PG.blocker(R.tilesets()[tid])
    for dx, dy in door_pts:
        if 0 <= dy < Lr.shape[1] and 0 <= dx < Lr.shape[2]:
            Lr[2, dy, dx] = blk


def _strip_tag2_grass(Lr, tid):
    """Ensure ZERO accidental wild-encounter tag==2 bush tiles leak onto urban planter beds."""
    tags = R.tilesets()[tid]['terrain_tags']
    _, H, W = Lr.shape
    for y in range(H):
        for x in range(W):
            for z in (1, 2):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(tags) and tags[t] == 2:
                    Lr[z, y, x] = 0


def _dress_roofs_out(m, seed=1):
    rng = random.Random(m.seed * 29 + seed)
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] == 'f' and m.L[1, y, x] == 0 and rng.random() < 0.10:
                m.L[1, y, x] = P1('lm_grate_off')


def _scatter_wear_out(m, n_per_100=12, on='pq', seed=0, kinds=(1, 4)):
    rng = random.Random(m.seed * 13 + seed)
    for y in range(m.H):
        for x in range(m.W):
            if (m.cls[y, x] in on and not m.taken[y, x] and not m.cliff[y, x]
                    and (x, y) not in m.keep_clear and rng.random() * 100 < n_per_100):
                m.over.append((2, x, y, P1('lm_wear%d' % rng.choice(kinds))))


def _event_footprint(e):
    ax, ay = int(e['at'][0]), int(e['at'][1])
    nm = e.get('name') or ''
    m = re.search(r'size\((\d+),(\d+)\)', nm, re.I)
    if not m:
        return [(ax, ay)]
    w, h = int(m.group(1)), int(m.group(2))
    return [(ax + dx, ay - dy) for dx in range(w) for dy in range(h)]


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                if 'then' in c:
                    _walk(c['then'])
                if 'else' in c:
                    _walk(c['else'])
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake (use pfm_shake)!'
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


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, take_events=None,
                       check_border_leaks=False, exit_row=None, outdoor=False):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found (max={max_tid})!'

    # Anti-P0: ZERO tag==12 slippery ice tiles on ANY Skyreach town/interior map!
    ice_hits = []
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0 and ts['terrain_tags'][t] == 12:
                    ice_hits.append((z, x, y, t))
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles found: {ice_hits[:5]}'

    # Anti-P0: ZERO pf_glow tiles, ZERO wooden ladder 23998 gates, ZERO outdoor cv_shaft!
    if tid == TID_SKY:
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles detected!'
        assert not (Lr == 23998).any(), f'{label}: forbidden wooden-ladder 23998 tile detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft tile detected!'

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    if take_events:
        ev_pts += [tuple(te['at']) for te in take_events if te.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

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
    if take_events:
        for te in take_events:
            if te.get('name') in ('Nurse', 'Healing balls', 'PC'):
                solid_ev.add(tuple(te['at']))

    # Anti-P0: Hidden items MUST have L2 == 0; Visible items MUST have hidden=False!
    for e in events:
        if e.get('type') == 'item':
            ax, ay = int(e['at'][0]), int(e['at'][1])
            assert 'hidden' in e, f'{label}: item at {(ax,ay)} missing explicit hidden=True/False!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax,ay)} covered by L2={Lr[2, ay, ax]}!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax,ay)} on SOLID tile!'

    # Anti-P0: ZERO over_trigger? traps!
    over_traps = []
    for e in events:
        et = e.get('type')
        fp = _event_footprint(e)
        if et == 'sign':
            for fx, fy in fp:
                if B.cell_passable(Lr, ts, fx, fy):
                    over_traps.append((e.get('name'), (fx, fy), 'sign on passable tile'))
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            trig = pg0.get('trigger', 'action')
            g = pg0.get('graphic') or {}
            has_solid_gfx = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
            if trig == 'action' and not has_solid_gfx and pg0.get('commands'):
                for fx, fy in fp:
                    if B.cell_passable(Lr, ts, fx, fy):
                        over_traps.append((e.get('name'), (fx, fy), 'action event w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps detected: {over_traps}'

    # Anti-P0: ZERO NPC / Trainer / Sprite event on solid tile!
    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et in ('trainer', 'npc'):
            assert B.cell_passable(Lr, ts, ax, ay), f'{label}: {et} {e.get("name")} at {(ax,ay)} on SOLID tile!'
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            if (pg0.get('graphic') or {}).get('sprite'):
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax,ay)} on SOLID tile!'

    # Exact 4-bit directional BFS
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
    assert ok[sy, sx], f'{label}: BFS start {start} is NOT walkable!'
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

    # Anti-P0: 100% event reachability!
    missing = []
    for e in events:
        at = tuple(e['at'])
        fp = _event_footprint(e)
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            if pg0.get('trigger') == 'touch':
                is_touch = True
            elif pg0.get('trigger') in ('autorun', 'parallel'):
                continue
        if is_touch:
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: touch/warp/door {e.get("name")} at {at} is SOLID!'
            reach = at in seen
        else:
            reach = any(
                (fx, fy) in seen or any((fx + dx, fy + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
                for fx, fy in fp
            )
            if not reach:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    mx, my = at[0] + dx, at[1] + dy
                    px, py = at[0] + 2 * dx, at[1] + 2 * dy
                    if 0 <= mx < W and 0 <= my < H and (px, py) in seen:
                        if any((int(Lr[z, my, mx]) > 0 and (ts['passages'][int(Lr[z, my, mx])] & 0x80)) for z in (0, 1, 2)):
                            reach = True
                            break
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    # Anti-P0: Zero unguarded border leaks / zero exit pockets!
    touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door') or (
        e.get('type') == 'event' and (e.get('pages') or [{}])[0].get('trigger') == 'touch'
    )}
    if check_border_leaks:
        leaks = []
        for x in range(W):
            for y in (0, H - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        for y in range(H):
            for x in (0, W - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        assert not leaks, f'{label}: unguarded border leaks detected: {leaks}'
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pocket(s) on y={exit_row}: {pockets}'

    _check_ruby_syntax(events, label)

    if check_rubric:
        rub = B.rubric(Lr)
        # On high-altitude panorama maps (Skybridge Ward 324 / Smugglers' Gantry 326), open sky-chasm cells
        # (L0 in 26066..26071, L1==0, L2==0) intentionally stay clean for the Skyreach Clouds panorama!
        is_sky = np.isin(Lr[0], [26066, 26067, 26068, 26069, 26070, 26071]) & (Lr[1] == 0) & (Lr[2] == 0)
        land = ~is_sky
        land_l2 = float((Lr[1][land] > 0).mean() * 100.0) if land.any() else rub['layer2']
        land_bare = float(((Lr[1][land] == 0) & (Lr[2][land] == 0)).mean() * 100.0) if land.any() else rub['bare']
        print(f'{label} RUBRIC:', {k: round(v, 1) for k, v in rub.items()},
              f'(non-sky land_l2={land_l2:.1f}%, land_bare={land_bare:.1f}%, open_sky={is_sky.mean()*100:.1f}%)')
        assert max(rub['layer2'], land_l2) >= 55.0, f'{label}: rubric layer2 {rub["layer2"]:.1f} / land {land_l2:.1f} < 55'
        assert rub['stacks'] >= 10.0, f'{label}: rubric stacks {rub["stacks"]:.1f} < 10'
        assert rub['mirror'] <= 15.0, f'{label}: rubric mirror {rub["mirror"]:.1f} > 15'

    print(f'{label}: PASS (BFS={len(seen)} cells, {len(events)} events, 0 over_trigger, 0 passguard, 0 ice, ruby -c OK)')
    return seen


def _write_sky_spec(mid, Lr, spec, fn, comment):
    os.makedirs(RAW_DIR, exist_ok=True)
    rel = f'data/raw/{mid:03d}.npy'
    np.save(os.path.join(HERE, rel), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = rel
    with open(os.path.join(SPEC_DIR, fn), 'w', encoding='utf-8') as f:
        f.write(comment)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{fn} and {rel}')


# =================================================================================================
# 1. MAP 320 — SKYREACH - MAST WARD (40x48, TS 60, Outdoor, :STORMFRONT, rubric: true)
# =================================================================================================
def build_320():
    W, H = 40, 48
    m = City(W, H, 320, base='p')
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Elevated Spire Silhouette Over Stormfront Chasm ----
    m.cls[0:10, :] = 'x'; m.ht[0:10, :] = 0
    m.cls[:, 0:2] = 'x'; m.ht[:, 0:2] = 0
    m.cls[:, 38:40] = 'x'; m.ht[:, 38:40] = 0
    m.cls[44:48, :] = 'x'; m.ht[44:48, :] = 0

    # North-Central Gym Hangar Promontory (flush with lb_council 12x6 at x=14..25, y=5..10 -> door (20,10)!)
    m.cls[5:14, 14:26] = 'q'; m.ht[5:14, 14:26] = 2
    # West Airship Pier (x=3..11, y=5..13) & East Airship Pier (x=28..36, y=5..13)
    m.cls[5:14, 3:12] = 'q'; m.ht[5:14, 3:12] = 2
    m.cls[5:14, 28:37] = 'q'; m.ht[5:14, 28:37] = 2

    # East Skybridge Ward Bridgehead (x=36..39, y=17..21 -> warps at (39, 18..20)!)
    m.cls[17:22, 36:40] = 'q'; m.ht[17:22, 36:40] = 2
    # West Lower Gantries Exit Ramp (x=0..4, y=31..35 -> warps at (0, 32..34)!)
    m.cls[31:36, 0:5] = 'q'; m.ht[31:36, 0:5] = 2
    # South Cloudstair Summit Arrival Apron (x=17..23, y=42..47 -> guarded exit at (18..21, 47)!)
    m.cls[42:48, 17:24] = 'q'; m.ht[42:48, 17:24] = 2

    # Central Compass Concourse & Commercial Promenades
    m.rect(13, 14, 14, 11, 'q')
    m.rect(4, 19, 32, 4, 'q')
    m.rect(16, 31, 9, 12, 'q')
    m.rect(5, 31, 31, 4, 'p')
    # Bordered wind-swept alpine terrace parterres (asymmetric for rich silhouette & low mirror!)
    m.rect(3, 20, 4, 4, '.')
    m.rect(32, 20, 5, 4, '.')
    m.rect(11, 37, 5, 5, '.')
    m.rect(25, 36, 5, 6, '.')

    # ---- 2. Landmark Buildings, Hovering Airships & Mooring Masts ----
    # Skyreach Gym — The Gale Post Hangar (lb_council 12x6 at (14,5) -> door (20,10) -> SR_GYM -> 330!)
    m.put('lb_council', 14, 5, link='SR_GYM', dname='Skyreach Gym')
    # Skyreach Pokémon Center (lb_pc 10x6 at (3,13) -> door (8,18) -> SR_PC -> 321!)
    m.put('lb_pc', 3, 13, link='SR_PC', dname='Skyreach Pokémon Center')
    # Gale Post Hall (lb_gate 8x5 at (27,14) -> door (31,18) -> SR_POST -> 325!)
    m.put('lb_gate', 27, 14, link='SR_POST', dname='Gale Post Hall')
    # Skyreach Mart (cv_mart 6x6 at (6,25) -> door (7,30) -> SR_MART -> 322!)
    m.put('cv_mart', 6, 25, link='SR_MART', dname='Skyreach Mart')

    # Courier Row & Spire Hangar Workshops (all non-enterable doors sealed with invisible PG.blocker on L2!)
    m.put('lb_t5a', 13, 24)      # x=13..17, y=24..30 -> real door (15, 30) wired as Mast Ward Dead-Letter Door!
    m.put('lb_t6a', 19, 25)      # x=19..24, y=25..30 -> real door (22, 30) wired as Courier Loft Plaque!
    m.put('wh_c', 26, 24)        # x=26..31, y=24..30 -> real door (28, 30) wired as Hangar Workshop Plaque!
    m.put('wh_f', 32, 24)        # x=32..36, y=24..32 -> sealed door (34, 32)
    m.put('wh_b', 3, 36)         # x=3..9, y=36..43 -> sealed door (6, 43)
    m.put('lb_t6b', 31, 36)      # x=31..36, y=36..41 -> sealed door (34, 41)

    # Hovering Airships & Pier-Seated Mooring Masts (towers on solid stone plinths, ZERO inside flowerbeds!)
    _abyss_piece(m, 'lm_airship', 5, 1)    # West Berth: Gale Post Mail-Ship "Tailwind" (x=5..10, y=1..3)
    _abyss_piece(m, 'lm_airship', 29, 1)   # East Berth: Sallow Line "Valkyrie" (x=29..34, y=1..3)
    _place_arch(m, 'lm_mast', 3, 1)        # West Pier outer mast seated at y=5
    _place_arch(m, 'lm_mast', 35, 1)       # East Pier outer mast seated at y=5
    _place_arch(m, 'lm_mast', 11, 6)       # West-Central mooring mast seated at y=10
    _place_arch(m, 'lm_mast', 27, 6)       # East-Central mooring mast seated at y=10
    _place_arch(m, 'lm_pylon', 16, 36)     # SW Stormwatch beacon pylon on paved stone plinth (outside grass!)
    _place_arch(m, 'lm_pylon', 23, 36)     # SE Stormwatch beacon pylon on paved stone plinth (outside grass!)
    _place_arch(m, 'hb_crane', 2, 25)      # West gantry hoist crane overlooking Lower Gantries

    # Twin intact wind-shielded braziers flanking the Gale Post Gym Hangar!
    braziers_320 = []
    _place_brazier(m, 16, 11, braziers_320)
    _place_brazier(m, 24, 11, braziers_320)

    # ---- 3. Boarding Runner, Golden Sunburst & Brass Inlays ----
    for y in range(11, 17):
        for i, x in enumerate((19, 20, 21)):
            m.over.append((1, x, y, P1('lm_carpet_' + ('w' if i == 0 else 'e' if i == 2 else 'c'))))
    m.put('lm_sun', 18, 17, force=True)

    inlays = set()
    for x in range(8, 39):
        inlays.add((x, 19))
    for y in range(11, 33):
        inlays.add((20, y))
    for x in range(2, 34):
        inlays.add((x, 33))
    for y in range(33, 45):
        inlays.add((20, y))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'pq' and not m.taken[pt[1], pt[0]]])

    # ---- 4. Sealed Sky-Parapets, Bridge Railings, Planter Curbs & South Cloudstair Steps ----
    # North pier edges (y=5)
    for rx in (5, 6, 7, 8, 9, 10, 29, 30, 31, 32, 33, 34):
        m.over.append((1, rx, 5, P1('lm_bollard' if rx in (6, 9, 30, 33) else 'lm_railing_m')))
        m.taken[5, rx] = True
    # West edge parapet along x=2 (leaving ONLY West Gantry Exit y=32..34 open!)
    for y in range(10, 44):
        if y in (32, 33, 34):
            continue
        if not m.taken[y, 2] and m.cls[y, 2] != 'x':
            m.over.append((1, 2, y, P1('lm_bollard' if y in (10, 15, 25, 31, 35, 43) else 'nr_wall_v')))
            m.taken[y, 2] = True
    # East edge parapet along x=37 (leaving ONLY East Skybridge Exit y=18..20 open!)
    for y in range(10, 44):
        if y in (18, 19, 20):
            continue
        if not m.taken[y, 37] and m.cls[y, 37] != 'x':
            m.over.append((1, 37, y, P1('lm_bollard' if y in (10, 17, 21, 25, 35, 43) else 'nr_wall_v')))
            m.taken[y, 37] = True
    # Railings lining West Gantry corridor (x=0..1, y=31 & y=35) and East Skybridge corridor (x=38..39, y=17 & y=21)
    for rx in (0, 1):
        for ry in (31, 35):
            m.over.append((1, rx, ry, P1('lm_railing_m')))
            m.taken[ry, rx] = True
    for rx in (38, 39):
        for ry in (17, 21):
            m.over.append((1, rx, ry, P1('lm_railing_m')))
            m.taken[ry, rx] = True
    # South rim parapet (y=43, leaving ONLY Cloudstair Apron x=18..21 open!)
    for rx in range(2, 38):
        if rx in (18, 19, 20, 21):
            continue
        if not m.taken[43, rx] and m.cls[43, rx] != 'x':
            m.over.append((1, rx, 43, P1('lm_bollard' if rx in (17, 22) else 'lm_railing_m')))
            m.taken[43, rx] = True
    # Crisp low stone-and-brass curb borders around all 4 urban terrace planters (P1-320-3!)
    for rx in range(3, 7):
        if not m.taken[24, rx]:
            m.over.append((1, rx, 24, P1('lm_bollard' if rx in (3, 6) else 'lm_railing_m'))); m.taken[24, rx] = True
    for rx in range(32, 37):
        if not m.taken[24, rx]:
            m.over.append((1, rx, 24, P1('lm_bollard' if rx in (32, 36) else 'lm_railing_m'))); m.taken[24, rx] = True
    for rx in range(11, 16):
        if not m.taken[36, rx]:
            m.over.append((1, rx, 36, P1('lm_bollard' if rx in (11, 15) else 'lm_railing_m'))); m.taken[36, rx] = True
    for rx in range(25, 30):
        if not m.taken[35, rx]:
            m.over.append((1, rx, 35, P1('lm_bollard' if rx in (25, 29) else 'lm_railing_m'))); m.taken[35, rx] = True
    # Cloudstair apron vertical cheek rails at x=17 and x=22..23 (y=44..47) -> guarantees ONLY (18..21, 47) reach border!
    for ry in range(44, 48):
        m.over.append((1, 17, ry, P1('nr_wall_v')))
        m.over.append((1, 22, ry, P1('nr_wall_v')))
        m.over.append((1, 23, ry, P1('nr_wall_v')))
        m.taken[ry, 17] = True
        m.taken[ry, 22] = True
        m.taken[ry, 23] = True
    for ry in (45, 46, 47):
        for i, rx in enumerate(range(18, 22)):
            m.over.append((1, rx, ry, P1('lm_stair_' + ('l' if i == 0 else 'r' if i == 3 else 'm'))))

    # Solid signposts & Mandate Curfew Monitor directly under interactive sign events!
    _place_arch(m, 'pf_signpost', 17, 11)    # Base (17,12) solid -> Gym Sign!
    _place_arch(m, 'lm_monitors', 24, 15, force_z1_bot=True)  # Solid base (24..25, 16) -> Curfew Monitor (both halves!)
    _place_arch(m, 'lm_news', 11, 19)        # Base (11,20) solid -> Airship Departure Board!
    _place_arch(m, 'pf_signpost', 4, 31)     # Base (4,32) solid -> Lower Gantries Sign!
    _place_arch(m, 'pf_signpost', 36, 17)    # Base (36,18) solid -> Skybridge Ward Sign!
    _place_arch(m, 'lm_viewer', 35, 8)       # Base (35,9) solid -> Stormfront Telescope!

    # ---- 5. Events (Canonical Ch12 NPCs, Live Dead-Letter Door on REAL DOOR, Warps & Items!) ----
    E = m.events
    # Bidirectional Warps to 324 Skybridge Ward (East) & 323 Lower Gantries (West)
    for wy in (18, 19, 20):
        E.append({
            'type': 'warp',
            'name': f'To Skybridge Ward {wy}',
            'at': [39, wy],
            'to': {'map': 324, 'x': 1, 'y': 15, 'dir': 'right'},
            'se': 'Door enter',
        })
    for wy in (32, 33, 34):
        E.append({
            'type': 'warp',
            'name': f'To Lower Gantries {wy}',
            'at': [0, wy],
            'to': {'map': 323, 'x': 28, 'y': 11, 'dir': 'left'},
            'se': 'Door enter',
        })
    # Guarded South Cloudstair Summit Exit -> 726
    for wx in (18, 19, 20, 21):
        E.append({
            'type': 'event',
            'name': f'Cloudstair Summit Gate {wx}',
            'at': [wx, 47],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_unbuilt_transfer(
                    726, 14, 3, 'down',
                    "Porter: Directorate searchlights are sweeping the Cloudstair descent ledges right now. Give the storm squall a minute to blot out the beams before heading back down!"
                ),
            }],
        })

    # Dynamic Mandate Curfew / Dawn News Screen on BOTH halves (24, 16) & (25, 16) (P1-320-4!)
    curfew_ruby = (
        f'if $game_variables[{V_CH12_STEP}].to_i >= 7\n'
        '  pbMessage(_INTL("SCREEN (Meridian blue): \'—Hollow sympathiser Imelda Larch, who last night bombed Skyreach\\\'s Stormwatch relay—\'"))\n'
        '  pbMessage(_INTL("SCREEN: ◆ LARCH: WANTED FOR QUESTIONING ◆ — Report sightings to the nearest Directorate officer."))\n'
        'else\n'
        '  pbMessage(_INTL("SCREEN: ◆ MANDATE CURFEW IN EFFECT 21:00–06:00 ◆ Remain indoors. The Directorate thanks you for your patience."))\n'
        'end'
    )
    for mx, sfx in ((24, ''), (25, ' East')):
        E.append({
            'type': 'event',
            'name': f'Mandate Curfew Screen{sfx}',
            'at': [mx, 16],
            'pages': [{'trigger': 'action', 'commands': [{'script': curfew_ruby}]}],
        })

    # Solid Signs & Dead-Letter Door DIRECTLY on real sealed doorways (P0-320-1!)
    E.append(_sign(
        'Skyreach Gym Sign', (17, 12),
        "THE GALE POST — SKYREACH GYM. Warden: ODESSA GALE (Flying, Stormfront). 'Hold onto something.'"
    ))
    E.append(_sign(
        'Airship Departure Board', (11, 20),
        "MAST WARD MOORING BOARD — BERTH W1: GALE POST 'TAILWIND' (ISENMAR MAIL). BERTH E1: SALLOW LINE 'VALKYRIE' (CROWNWALL ROUTE). STORMFRONT CEILING: 400 FT."
    ))
    E.append(_sign(
        'Lower Gantries Sign', (4, 32),
        "← LOWER GANTRIES & CARGO LIFTS (Sky-River Guides · Smugglers' Gantry below). Watch your footing in crosswinds."
    ))
    E.append(_sign(
        'Skybridge Ward Sign', (36, 18),
        "→ SKYBRIDGE WARD · Stormwatch Spire Relay & Conductors' Causeway north toward Lucent."
    ))
    E.append(_sign(
        'Stormfront Telescope', (35, 9),
        "Through the brass lens: purple sheet lightning crawls silently inside the permanent storm wall overhead. Something vast shifts in the cloud, then vanishes."
    ))
    E.append(_dead_letter_door(
        320, 'Mast Ward Dead-Letter Door', (15, 30),
        "A wind-battered townhouse door with three tarnished brass knockers. Nobody answers a single knock."
    ))
    E.append(_sign('Courier Loft Plaque', (22, 30), "GALE POST RIGGING & SAILMAKERS — 'Canvas stitched to outlive the storm.'"))
    E.append(_sign('Hangar Workshop Plaque', (28, 30), "SKYREACH BAROMETER WORKS — Stormfront pressure reading: STEADY (UNNATURAL)."))

    # Canonical Ch12 NPCs & Flying Companions (Directorate Clerk on clean stone path (17, 40)!)
    E.append(_make_npc('Dock-Hand', (8, 9), 'trainer_SAILOR', 'down', [
        "Dock-Hand: Gale Post flies war mail for both sides now. Isenmar's letters and Ashkaar's, same sack.",
        "Dock-Hand: Captain Odessa says mail's mail. Nobody argues with her when she's holding the mooring rope.",
    ]))
    E.append(_make_npc('Airship Quartermaster', (31, 9), 'trainer_ENGINEER', 'down', [
        "Quartermaster: Don't stare too long into the lightning wall up north. Crews call what moves in it the Stormfront Wyrm.",
        "Quartermaster: You see it, you don't say you saw it, and you buy the next round.",
    ]))
    E.append(_make_npc('Directorate Clerk', (17, 40), 'NPC 20', 'right', [
        "Directorate Clerk: Prism munitions crates for the front? The Post refused them. Refused!",
        "Directorate Clerk: The Warden said she doesn't carry things that go bang. We'll see about that.",
    ]))
    E.append(_make_npc('Directorate Officer', (23, 41), 'NPC 26', 'left', [
        "Directorate Officer: Curfew begins at 21:00 sharp. Stay off the mooring gantries after the nine-bell.",
        "(A narrow band of steel sits on his wrist, set with a bead of cloudy Lattice-glass.)",
    ]))
    E.append(_make_npc('Gale Post Courier', (29, 20), 'NPC 14', 'down', [
        "Courier: Gale Post Hall is right behind me! If you're looking for Warden Odessa — or a grey-haired woman sorting mail very badly — step right inside.",
    ]))
    E.append(_make_npc('Mast Ward Mechanic', (11, 33), 'NPC 22', 'up', [
        "Mechanic: Take the west ramp down to the Lower Gantries if you want to talk to the sky-river guides — they know every waterfall up on the plateau.",
    ]))
    E.append(_make_npc('Spire Pelipper', (6, 8), 'Followers/PELIPPER', 'down', [
        "Pelipper sleeps perched by a stack of leather mail pouches, completely unbothered by the howling gale!",
    ]))
    E.append(_make_npc('Spire Corvisquire', (33, 19), 'Followers/CORVISQUIRE', 'left', [
        "Corvisquire hops along the brass parapet with a stamped red dispatch tucked under its wing!",
    ]))

    # Visible Items (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((32, 7), 'AIRBALLOON'))
    E.append(_visible_item((13, 35), 'MAXPOTION'))
    E.append(_hidden_item((9, 10), 'SWIFTFEATHER'))

    # Keep clear around all doors, events, warps, and thoroughfares
    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(18, 23) for y in range(10, 48)}
        | {(x, y) for x in range(6, 40) for y in (18, 19, 20)}
        | {(x, y) for x in range(0, 36) for y in (32, 33, 34)}
        | {(x, y) for x in (7, 8, 9) for y in range(18, 22)}
        | {(x, y) for x in (30, 31, 32) for y in range(18, 22)}
        | {(x, y) for x in (6, 7, 8) for y in range(30, 34)}
        | {(x, y) for x in (7, 8, 9) for y in range(6, 14)}
        | {(x, y) for x in (31, 32, 33) for y in range(6, 14)}
    )

    # ---- 6. Honest Zenith Skyport Craft (Arc Lamps, Banner Lamps, Crates, Alpine Planters — ZERO lm_bulbs!) ----
    for x, y in ((14, 14), (25, 14), (14, 21), (25, 21), (17, 36), (22, 36), (6, 11), (33, 11)):
        m.try_put('lm_bannerlamp_w', x, y, on='pq')
    for x, y in ((12, 16), (26, 16), (11, 23), (27, 23), (16, 32), (24, 32), (17, 42), (22, 42), (4, 10), (35, 10), (14, 18), (25, 18), (9, 34), (30, 34)):
        if m.free(x, y - 2, 1, 3, on='pq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for nm, x, y in (
        ('hb_boxes', 4, 7), ('hb_barrels', 10, 8), ('wr_sacks', 5, 11), ('wr_sacks', 30, 11),
        ('hb_boxes2', 33, 11), ('lm_kiosk', 14, 22), ('lm_shelter', 24, 21), ('lm_clock', 26, 17),
        ('lm_bench', 15, 16), ('lm_bench', 22, 16), ('lm_bench', 12, 31), ('lm_bench', 25, 31),
        ('lm_planter', 15, 20), ('lm_planter', 23, 20), ('lm_topiary', 13, 17), ('lm_topiary', 26, 17),
        ('wr_supply', 10, 40), ('hb_crates4', 26, 42),
    ):
        m.try_put(nm, x, y, on='pq')

    # Wind-swept alpine gardens on the bordered terrace parterres (ZERO tr_teal, ZERO tag==2!)
    for nm, x, y in (
        ('tr_pine', 3, 20), ('lm_tree', 5, 21), ('nt_azalea1', 4, 22),
        ('tr_pine', 33, 20), ('lm_tree', 35, 21), ('nt_azalea0', 32, 22),
        ('tr_pine', 11, 37), ('lm_tree', 13, 38), ('nt_shrub0', 11, 40), ('nt_azalea2', 14, 40),
        ('tr_oak', 26, 36), ('tr_pine', 28, 38), ('nt_azalea1', 25, 40), ('nt_shrub1', 28, 40),
    ):
        m.try_put(nm, x, y, on='.')

    # Clean stonework wear ONLY (kinds=(1,) — ZERO autumn orange leaves on ivory masonry!)
    _scatter_wear_out(m, n_per_100=24, on='pq', seed=320, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=18, seed=320, on='.')
    _dress_roofs_out(m, seed=320)
    _dress_storm_chasm(m, seed=320)
    _paint_sunburst(m, 18, 17)

    # Clear L2 over hidden item (9, 10) just in case
    m.L[2, 10, 9] = 0

    Lr = RC.resolve(m.L, TID_SKY).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_SKY)
    _seal_doors(Lr, TID_SKY, [(15, 30), (22, 30), (28, 30), (34, 32), (34, 41), (6, 43)])
    _assert_braziers_intact(Lr, TID_SKY, braziers_320, 'Map 320 Mast Ward')

    ev_pts = [tuple(e['at']) for e in E] + [(8, 19), (20, 11), (31, 19), (7, 31), (20, 44), (1, 33), (38, 19)]
    PG.guard(Lr, TID_SKY, ev_pts, 'Map 320 Mast Ward')
    _verify_map_strict(
        Lr, TID_SKY, E, start=(20, 44), label='Map 320 Skyreach - Mast Ward',
        check_rubric=True, check_border_leaks=True, outdoor=True
    )

    spec = {
        'id': 320,
        'name': 'Skyreach - Mast Ward',
        'bgm': 'Ingido Plateau',
        'field': 'STORMFRONT',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 60},
        'tone': [-6, -4, 6, 8],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': SKY_HEAL_SPOT,
            'MapPosition': SKY_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_SKY,
        'rubric': True,
        'events': E,
    }
    _write_sky_spec(320, Lr, spec, '320_skyreach_mast_ward.yaml',
                    '# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach - Mast Ward.\n')
    return Lr


# =================================================================================================
# Shared TS 34 Interior Helpers (Exact Certified 261 / 262 / 301 / 302 Gold Standard!)
# =================================================================================================
SKY_SLATE = [[1152, 1153, 1154], [1160, 1161, 1162], [1168, 1169, 1170]]
CREAM_STONE = [[5920, 5921, 5922], [5928, 5929, 5930], [5936, 5937, 5938]]
DARK_WOOD = [[5352, 5353, 5354], [5360, 5361, 5362], [5360, 5361, 5362]]
RED_CARPET = [[7172, 7173, 7174], [7180, 7181, 7182], [7188, 7189, 7190]]
BROWN_WOVEN_RUG = [[8620, 8621, 8622], [8628, 8629, 8630], [8636, 8637, 8638]]
POKEBALL_MEDAL_5X4 = [
    [536, 537, 538, 539, 540],
    [544, 545, 546, 547, 548],
    [552, 553, 554, 555, 556],
    [560, 561, 562, 563, 564],
]
WALL_PAINTING_2 = [[3373, 3374], [3381, 3382]]
WALL_PAINTING_3 = [[3398, 3399], [3406, 3407]]
WALL_MONITOR_TV = [[2704, 2705], [2712, 2713]]
WALL_WOOD_SHELF = [[3456, 3457], [3464, 3465]]
GEO_MAP = [[4730, 4731], [4738, 4739]]


def _put_tf34(L, name, x, y):
    rows, top = TF[name]
    H, W = L.shape[1:]
    for dy, row in enumerate(rows):
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = 2 if dy < top else 1
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_grid34(L, grid, x, y, z_rows=None):
    H, W = L.shape[1:]
    for dy, row in enumerate(grid):
        z_def = z_rows[dy] if z_rows is not None else 1
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = z_def
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_9slice34(L, tiles9, x0, y0, x1, y1, z=0, mask=None):
    for y in range(y0, y1 + 1):
        ry = 0 if y == y0 else (2 if y == y1 else 1)
        for x in range(x0, x1 + 1):
            if mask is not None and not mask[y, x]:
                continue
            rx = 0 if x == x0 else (2 if x == x1 else 1)
            L[z, y, x] = tiles9[ry][rx]


def _seam_timber_ts34(L, floor, wall_rows=2):
    H, W = floor.shape
    L[0, :, :] = VOID34
    wall_face = np.zeros((H, W), dtype=bool)
    for y in range(wall_rows, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                for k in range(1, wall_rows + 1):
                    if y - k >= 0:
                        wall_face[y - k, x] = True
    interior = floor | wall_face
    for y in range(H):
        for x in range(W):
            if floor[y, x]:
                L[0, y, x] = 1161
            elif wall_face[y, x]:
                is_lower = (y + 1 < H and floor[y + 1, x])
                left_end = (x == 0) or not wall_face[y, x - 1]
                right_end = (x + 1 >= W) or not wall_face[y, x + 1]
                if left_end:
                    L[0, y, x] = 5571 if is_lower else 5563
                elif right_end:
                    L[0, y, x] = 5572 if is_lower else 5564
                else:
                    L[0, y, x] = 5555 if is_lower else 5547
            else:
                N = y > 0 and interior[y - 1, x]
                S = y + 1 < H and interior[y + 1, x]
                W_ = x > 0 and interior[y, x - 1]
                E = x + 1 < W and interior[y, x + 1]
                NW = y > 0 and x > 0 and interior[y - 1, x - 1]
                NE = y > 0 and x + 1 < W and interior[y - 1, x + 1]
                SW = y + 1 < H and x > 0 and interior[y + 1, x - 1]
                SE = y + 1 < H and x + 1 < W and interior[y + 1, x + 1]
                if S and E:
                    L[0, y, x] = 5562
                elif S and W_:
                    L[0, y, x] = 5561
                elif N and E:
                    L[0, y, x] = 5554
                elif N and W_:
                    L[0, y, x] = 5553
                elif S:
                    L[0, y, x] = 5534
                elif N:
                    L[0, y, x] = 5550
                elif E:
                    L[0, y, x] = 5541
                elif W_:
                    L[0, y, x] = 5543
                elif SE:
                    L[0, y, x] = 5533
                elif SW:
                    L[0, y, x] = 5535
                elif NE:
                    L[0, y, x] = 5549
                elif NW:
                    L[0, y, x] = 5551


def _tiles_list_34(L):
    _, H, W = L.shape
    out = []
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = int(L[z, y, x])
                if z == 0 or t != 0:
                    out.append({'tile': t, 'at': [x, y], 'layer': z})
    return out


# =================================================================================================
# 2. MAP 321 — SKYREACH POKÉMON CENTER (15x11, TS 34 — Gold Standard 261/301 Layout!)
# =================================================================================================
def build_321():
    W, H = 15, 11
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:14] = True
    floor[8, 1] = False
    floor[8, 13] = False
    floor[9, 5:10] = True
    floor[10, 6:9] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, SKY_SLATE, 1, 2, 3, 8, z=0, mask=floor)
    _put_9slice34(L, SKY_SLATE, 11, 2, 13, 8, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 4, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 5, 9, 9, 9, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 6, 10, 8, 10, z=0, mask=floor)
    _put_grid34(L, POKEBALL_MEDAL_5X4, 5, 4, z_rows=(0, 0, 0, 0))
    _put_9slice34(L, RED_CARPET, 6, 9, 8, 10, z=1)

    # North wall: framed painting, wall vent, Mandate Arch Screen CRT monitor [9..10, 0..1], PC [11,2], Town Map [12..13, 1]
    _put_grid34(L, WALL_PAINTING_2, 2, 0, z_rows=(1, 1))
    L[1, 1, 4] = 2358   # Interior brass air-vent detail
    _put_grid34(L, WALL_MONITOR_TV, 9, 0, z_rows=(1, 1))   # Crisp 2x2 blue-screen wall monitor -> Mandate Arch Screen at (10,1)!
    L[2, 1, 11] = 5847
    L[1, 2, 11] = 5855
    _put_grid34(L, GEO_MAP, 12, 0, z_rows=(1, 1))

    # Symmetrical 5-wide 0x8f U-counter centered over medallion (x=5..9, y=2..3)
    L[1, 2, 5] = 5952
    L[1, 2, 9] = 5955
    for dx, t in enumerate((5960, 5961, 5962, 5961, 5963)):
        L[1, 3, 5 + dx] = t
    L[2, 1, 6] = 6035; L[2, 1, 7] = 6036
    L[1, 2, 6] = 6043; L[1, 2, 7] = 6044

    # West Wing: Warm radiator/stove, aviators' lounge & Gale Post Desk (solid props!)
    L[2, 2, 1] = 2470; L[1, 3, 1] = 2478
    _put_grid34(L, [[6024, 6026], [6032, 6034]], 2, 3, z_rows=(2, 1))
    _put_grid34(L, [[3466, 3467], [3474, 3475]], 1, 6, z_rows=(1, 1))
    L[2, 6, 1] = 3428
    L[2, 6, 2] = 4528

    # East Wing: Unobstructed Town Map above (12..13,2), standing bulletin easel for Wardens' Circular Board!
    _put_tf34(L, 'easel1', 12, 4)   # Crisp standing noticeboard easel (12, 4..5) -> Wardens' Circular Board at (12, 5)!
    L[1, 5, 13] = 3614              # Potted ornamental plant beside noticeboard
    _put_tf34(L, 'crate_i', 12, 6)
    L[2, 7, 11] = 2271; L[1, 8, 11] = 2279
    L[1, 9, 5] = 3391   # Matching entry alcove potted planter (replacing cramped stumps!)
    L[1, 9, 9] = 3391
    L[1, 8, 2] = 7177

    # Programmatic 0x8f counter verification on ALL 7 U-counter tiles!
    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((5, 2), (9, 2), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'321 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    # Dynamic Mandate Arch Screen & Wardens' Circular (story/31_SCRIPT_CH12.md:70-71!)
    mandate_ruby = (
        f'if $game_variables[{V_CH12_STEP}].to_i >= 7\n'
        '  pbMessage(_INTL("MANDATE ARCH SCREEN: ◆ FELLOWSHIP STATUS: SUSPENDED ◆ Please present yourself to a Directorate officer."))\n'
        'else\n'
        '  pbMessage(_INTL("MANDATE ARCH SCREEN: ◆ PRIORITY GUEST ◆ Welcome to Skyreach, {1}. Curfew begins at 21:00.", $player ? $player.name : "Traveller"))\n'
        'end'
    )
    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Posted from the Elowen border:"))\n'
        'pbMessage(_INTL("\\"THORNGUARD COUNTED FOUR THOUSAND AND TWELVE. THEY COUNTED THE BABIES TWICE. I MADE THEM. — J.H., WARDEN OF VERDANCE.\\""))\n'
        'pbMessage(_INTL("Margin reply (Dorian Pell): *(Applause.)*"))\n'
        'if (pf_choice(:ch11_anja) == :let_confess rescue false)\n'
        '  pbMessage(_INTL("Margin reply (Anja Sorrel): \\"Twice is right. They\\\'re heavy.\\""))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [6, 10], 'link': 'SR_PC', 'arrive': [7, 10, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [7, 10], 'link': 'SR_PC', 'arrive': [7, 10, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [8, 10], 'link': 'SR_PC', 'arrive': [7, 10, 'up']},
        {
            'type': 'event',
            'name': 'Mandate Arch Screen',
            'at': [10, 1],
            'pages': [{'trigger': 'action', 'commands': [{'script': mandate_ruby}]}],
        },
        {
            'type': 'event',
            'name': 'Wardens Circular Board',
            'at': [12, 5],
            'pages': [{'trigger': 'action', 'commands': [{'script': circular_ruby}]}],
        },
        _make_npc('Gale Post Desk Clerk', (3, 6), 'NPC 14', 'right', [
            "Gale Post Clerk: Welcome to Skyreach's Mast Ward branch! Every parcel bound for Crownhaven or the frozen north passes right over our roofs.",
            "Gale Post Clerk: Step across the plaza east to Gale Post Hall if you're looking for Postmaster Halloran or Warden Odessa!",
        ]),
        _make_npc('Airship Navigator', (10, 6), 'trainer_COOLTRAINER_M', 'left', [
            "Navigator: Heading into Odessa's Gale Post Gym? Respect the Stormfront field!",
            "Navigator: Flying and Electric moves pack an extra wallop, Hurricane and Thunder never miss, and Tailwind holds for six whole turns — bring Rock, Ice, or Electric answers!",
        ]),
        _make_npc('Grounded Porter', (1, 4), 'NPC 20', 'up', [
            "Porter: My legs still shake from climbing the Cloudstair with sixty pounds of Rimeholt dispatches. Warm tea by this stove is worth a badge of its own.",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': [8, 2]},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': [7, 2]},
        {'template': 'pokecenter', 'name': 'PC', 'at': [11, 2]},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': [12, 1]},
    ]

    ev_pts = [(6, 10), (7, 10), (8, 10), (7, 9), (8, 4), (8, 2), (7, 2), (11, 3), (11, 2), (12, 2), (13, 2), (3, 6), (10, 6), (1, 4), (10, 2), (10, 1), (12, 5)]
    PG.guard(L, TID_INT, ev_pts, 'Map 321')
    _verify_map_strict(L, TID_INT, events, start=(7, 9), label='Map 321 Skyreach PC', take_events=take_events, exit_row=10)

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '321.npy'), L.astype(np.int16))
    spec = {
        'id': 321,
        'name': 'Skyreach Pokémon Center',
        'parent': 320,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [-2, -2, 2, 4],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': SKY_HEAL_SPOT,
            'MapPosition': SKY_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': _tiles_list_34(L),
        'events': events,
        'take_events': take_events,
    }
    with open(os.path.join(SPEC_DIR, '321_skyreach_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach Pokémon Center.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/321_skyreach_pc.yaml and data/raw/321.npy')
    return L


# =================================================================================================
# 3. MAP 322 — SKYREACH MART (12x10, TS 34 — Gold Standard 262/302 Layout!)
# =================================================================================================
def build_322():
    W, H = 12, 10
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:11] = True
    floor[8, 1] = False
    floor[8, 10] = False
    floor[9, 5:7] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, SKY_SLATE, 1, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, SKY_SLATE, 5, 9, 6, 9, z=0, mask=floor)
    _put_9slice34(L, DARK_WOOD, 4, 2, 9, 7, z=0, mask=floor)
    _put_9slice34(L, BROWN_WOVEN_RUG, 5, 4, 7, 6, z=1, mask=floor)
    # Complete, un-sliced 2x2 crimson doormat across (5..6, 8..9)!
    L[1, 8, 5] = 7172; L[1, 8, 6] = 7174
    L[1, 9, 5] = 7188; L[1, 9, 6] = 7190

    # North wall: framed painting, wooden wall supply cabinet, regional map (0 sky windows, 0 punching bags!)
    _put_grid34(L, WALL_PAINTING_3, 1, 0, z_rows=(1, 1))
    _put_grid34(L, WALL_WOOD_SHELF, 4, 0, z_rows=(1, 1))
    _put_grid34(L, GEO_MAP, 7, 0, z_rows=(1, 1))

    # Flush 5-tile 0x8f L-counter wrapping Clerk at (2, 3)!
    L[1, 2, 3] = 5971
    L[1, 3, 3] = 5971
    L[1, 4, 1] = 5962
    L[1, 4, 2] = 5961
    L[1, 4, 3] = 5963
    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((3, 2), (3, 3), (1, 4), (2, 4), (3, 4)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'322 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    # Stocked shelves, cargo crates & warm lamp — shelf_bottles shifted to (1,6) so south counter (1..2,5) is 100% open!
    _put_tf34(L, 'shelf_goods', 9, 2)
    _put_tf34(L, 'shelf_bottles', 1, 6)
    _put_tf34(L, 'crate_i', 8, 5)
    L[1, 7, 10] = 3391
    L[2, 7, 9] = 2271
    L[1, 8, 9] = 2279

    mart_items = [
        'POKEBALL', 'GREATBALL', 'ULTRABALL', 'WINGBALL', 'QUICKBALL', 'DUSKBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE',
        'MAXREPEL', 'ESCAPEROPE',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        f'if $game_variables[{V_CH12_STEP}].to_i >= 7 && !$game_self_switches[[322, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Mart Clerk (turning the terminal round, apologetic): I\'m so sorry. It just came through. I didn\'t do it."))\n'
        '  pbMessage(_INTL("TERMINAL: Fellowship status: SUSPENDED. Priority services withdrawn. Please present yourself to a Directorate officer."))\n'
        '  pbMessage(_INTL("Mart Clerk: I can still sell you things. Cash. I\'m not supposed to. I\'m going to."))\n'
        '  $game_self_switches[[322, @event_id, "A"]] = true\n'
        'else\n'
        '  pbMessage(_INTL("Mart Clerk: Welcome to Skyreach Mart! Wing Balls, Full Restores, and Max Potions — stocked for high-altitude flight!"))\n'
        'end\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [5, 9], 'link': 'SR_MART', 'arrive': [5, 9, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [6, 9], 'link': 'SR_MART', 'arrive': [5, 9, 'up']},
        {
            'type': 'event',
            'name': 'Mart Clerk',
            'at': [2, 3],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'right'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Sky-Courier Shopper', (7, 6), 'trainer_BIRDKEEPER', 'right', [
            "Sky-Courier: Wing Balls fly straight even in a crosswind! Best thing Zenith's workshops ever turned out.",
            "Sky-Courier: Don't forget Full Restores before stepping up to Odessa's Captain's Deck — her Tailwind team moves like lightning.",
        ]),
    ]

    ev_pts = [(5, 9), (6, 9), (5, 8), (4, 3), (2, 5), (2, 3), (7, 6)]
    PG.guard(L, TID_INT, ev_pts, 'Map 322')
    _verify_map_strict(L, TID_INT, events, start=(5, 8), label='Map 322 Skyreach Mart', exit_row=9)

    _write_sky_spec(322, L, {
        'id': 322,
        'name': 'Skyreach Mart',
        'parent': 320,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [-2, -2, 2, 4],
        'metadata': {'MapPosition': SKY_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '322_skyreach_mart.yaml', '# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach Mart.\n')
    return L


# =================================================================================================
# 4. MAP 323 — SKYREACH - LOWER GANTRIES (30x48, TS 60, Outdoor, :STORMFRONT, rubric: true)
# =================================================================================================
def build_323():
    W, H = 30, 48
    m = City(W, H, 323, base='l')
    m.kit = 'qy'      # Dark industrial stone-and-iron spire retaining cliffs (distinct from Mast Ward!)
    m.STAIRS = (P1('tb_stair_l'), P1('tb_stair_m'), P1('tb_stair_r'))
    m.roof_kind = 'T'

    # ---- 1. Three Vertical Industrial Spire Tiers Over Storm Chasm ----
    m.cls[:, :] = 'x'; m.ht[:, :] = 0
    # Upper Tier (ht=3, y=4..16, x=3..27) + East Mast Ward Landing (x=27..29, y=9..13)
    m.cls[4:17, 3:28] = 'p'; m.ht[4:17, 3:28] = 3
    m.cls[9:14, 27:30] = 'q'; m.ht[9:14, 27:30] = 3
    # Middle Cargo-Crane Tier (ht=2, y=17..30, x=3..27)
    m.cls[17:31, 3:28] = 'l'; m.ht[17:31, 3:28] = 2
    m.rect(6, 20, 18, 9, 'p')
    # Lower Mooring & Tetherline Base Tier (ht=1, y=31..44, x=3..27) + SW Hidden Catwalk -> 326 (x=0..4, y=35..39)
    m.cls[31:45, 3:28] = 'l'; m.ht[31:45, 3:28] = 1
    m.rect(6, 34, 18, 9, 'p')
    m.cls[35:40, 0:5] = 'p'; m.ht[35:40, 0:5] = 1
    # South Tetherline Cable-Lift Apron (x=12..17, y=44..47 -> guarded exit at (13..16, 47)!)
    m.cls[44:48, 12:18] = 'q'; m.ht[44:48, 12:18] = 1

    # Wide timber-and-iron stairs stepping cleanly down the 3 cliff tiers (n=3 for 3-row qy cliffs!)
    m.stairs(13, 16, w=4, n=3, kit_rows=3, c='q')   # Upper (ht=3) -> Middle (ht=2)
    m.stairs(8, 30, w=3, n=3, kit_rows=3, c='q')    # Middle (ht=2) -> Lower West (ht=1)
    m.stairs(20, 30, w=3, n=3, kit_rows=3, c='q')   # Middle (ht=2) -> Lower East (ht=1)
    m.plan_cliffs(rows=3)

    # ---- 2. Industrial Gantry Buildings, Cargo Cranes, Caged Lifts & Wind Turbines ----
    m.put('lb_l5a', 4, 5)        # x=4..8, y=5..10 -> Upper Gantry Winch Tenement (real door (6,10) -> Dead-Letter Door!)
    m.put('wh_a', 10, 4)         # x=10..15, y=4..12 -> Cargo Rigging Warehouse (sealed door (13,12))
    m.put('lb_l6a', 19, 19)      # x=19..24, y=19..24 -> Mid-Tier Crew Quarters (sealed door (22,24))
    m.put('wh_d', 4, 19)         # x=4..10, y=19..27 -> Sky-River Guides' Boathouse / Depot (sealed door (7,27))
    m.put('lb_l4a', 21, 34)      # x=21..24, y=34..39 -> Lower Cable Shed (sealed door (23,39))
    m.put('wh_f', 6, 33)         # x=6..10, y=33..41 -> Lower Mooring Forge (sealed door (8,41))

    # Cargo Cranes, Covered Winch Shelter, Caged Lifts & Pylons (full footprints protected from wear scatter!)
    _place_arch(m, 'lm_lift', 17, 6)       # Clear 1 tile east of wh_a (x=10..15)
    _place_arch(m, 'lm_shelter', 19, 6)    # Authentic covered winch cargo shelter (replacing amputated wheelhouse!)
    _place_arch(m, 'hb_crates4', 19, 8)
    _place_arch(m, 'hb_crane', 23, 5)
    _place_arch(m, 'hb_crane', 12, 20)
    _place_arch(m, 'hb_crane', 16, 34)
    _place_arch(m, 'lm_lift', 16, 20)
    _place_arch(m, 'lm_pylon', 25, 25)     # Clean open SE pad on middle tier (clear of lb_l6a y=19..24!)
    _place_arch(m, 'lm_pylon', 25, 40)     # Clean open SE pad on lower tier (clear of lb_l4a y=34..39!)
    _abyss_piece(m, 'lm_airship', 1, 0)    # Cargo barge moored cleanly off the NW chasm (0 overhanging masts!)
    _abyss_piece(m, 'lm_airship', 21, 45)  # Second cargo tender gliding through the lower SE storm chasm!

    # Intact industrial braziers warming the windy gantry decks
    braziers_323 = []
    _place_brazier(m, 25, 13, braziers_323)
    _place_brazier(m, 12, 39, braziers_323)

    # ---- 3. Riveted Iron Railings & Sealed Perimeter ----
    for rx in range(3, 28):
        if not m.taken[4, rx] and not m.cliff[4, rx]:
            m.over.append((1, rx, 4, P1('qy_rail_m')))
            m.taken[4, rx] = True
    for ry in range(4, 45):
        if ry not in (36, 37, 38) and not m.taken[ry, 3] and not m.cliff[ry, 3]:
            m.over.append((1, 3, ry, P1('nr_wall_v')))
            m.taken[ry, 3] = True
        if ry not in (10, 11, 12) and not m.taken[ry, 27] and not m.cliff[ry, 27]:
            m.over.append((1, 27, ry, P1('nr_wall_v')))
            m.taken[ry, 27] = True
    # Corridor cheek rails for East (to 320) & SW (to 326) & South (to 732)
    for rx in (28, 29):
        for ry in (9, 13):
            m.over.append((1, rx, ry, P1('qy_rail_m'))); m.taken[ry, rx] = True
    for rx in (0, 1, 2):
        for ry in (35, 39):
            m.over.append((1, rx, ry, P1('qy_rail_m'))); m.taken[ry, rx] = True
    for rx in range(3, 28):
        if rx in (13, 14, 15, 16):
            continue
        if not m.taken[44, rx] and not m.cliff[44, rx]:
            m.over.append((1, rx, 44, P1('lm_bollard' if rx in (12, 17) else 'qy_rail_m')))
            m.taken[44, rx] = True
    for ry in (45, 46, 47):
        m.over.append((1, 12, ry, P1('nr_wall_v'))); m.taken[ry, 12] = True
        m.over.append((1, 17, ry, P1('nr_wall_v'))); m.taken[ry, 17] = True
        for i, rx in enumerate(range(13, 17)):
            m.over.append((1, rx, ry, P1('tb_stair_' + ('l' if i == 0 else 'r' if i == 3 else 'm'))))

    _place_arch(m, 'pf_signpost', 26, 12)   # Base (26,13) solid -> Mast Ward Ascent Sign!
    _place_arch(m, 'pf_signpost', 4, 38)    # Base (4,39) solid -> Smugglers' Gantry Hint Sign!
    _place_arch(m, 'pf_signpost', 11, 41)   # Base (11,42) solid -> Tetherline Warning Sign on bright marble!

    # ---- 4. Events (Bidirectional Warps, HM05 Waterfall Guide, Dead-Letter Door, NPCs, Items) ----
    E = m.events
    for wy in (10, 11, 12):
        E.append({
            'type': 'warp',
            'name': f'To Mast Ward {wy}',
            'at': [29, wy],
            'to': {'map': 320, 'x': 1, 'y': 33, 'dir': 'right'},
            'se': 'Door enter',
        })
    for wy in (36, 37, 38):
        E.append({
            'type': 'warp',
            'name': f'To Smugglers Gantry {wy}',
            'at': [0, wy],
            'to': {'map': 326, 'x': 28, 'y': 15, 'dir': 'left'},
            'se': 'Door enter',
        })
    for wx in (13, 14, 15, 16):
        E.append({
            'type': 'event',
            'name': f'Tetherline Cable Lift {wx}',
            'at': [wx, 47],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_unbuilt_transfer(
                    732, 60, 4, 'down',
                    "Cable Foreman: The Tetherline grating under the main mooring cables is swaying hard in this crosswind. Wait for the winch crew to lock the dampeners before heading down!"
                ),
            }],
        })

    # Sky-River Guide Master: awards HM05 Waterfall once Badge 11 (Odessa) is earned! (WALKTHROUGH.md:118)
    waterfall_ruby = (
        'if $game_self_switches[[323, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Sky-River Guide: With HM05 Waterfall and Odessa\'s Postmark Badge, the Cascade-Guides\' Milotic climbs any cascade at your call. Safe climbs, flyer!"))\n'
        'elsif (pfm_gym_won?(:LEADER_ODESSA) rescue false)\n'
        '  pbMessage(_INTL("Sky-River Guide: Well I\'ll be! That\'s Odessa\'s Postmark Badge on your coat! You actually kept your feet on the Captain\'s Deck!"))\n'
        '  pbMessage(_INTL("Sky-River Guide: By Gale Post charter, anyone who clears the Stormfront gets our sky-river rigging. Take this!"))\n'
        '  pbReceiveItem(:HM05)\n'
        '  pbMessage(_INTL("Sky-River Guide: HM05 Waterfall! Carry that licence with the Postmark Badge and the Skyreach Cascade-Guides\' Milotic hauls you straight up sheer falls, no move slot needed."))\n'
        '  $game_self_switches[[323, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  pbMessage(_INTL("Sky-River Guide: We\'re the guides who haul mail barges up the plateau\'s sky-rivers when the airships are grounded."))\n'
        '  pbMessage(_INTL("Sky-River Guide: Earn Warden Odessa\'s Postmark Badge up in Mast Ward and come back: I\'ve got HM05 Waterfall set aside for flyers who keep their footing!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Sky-River Guide Master',
        'at': [10, 28],
        'pages': [{
            'graphic': {'sprite': 'trainer_SAILOR', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': waterfall_ruby}],
        }],
    })

    # Lower Gantries Dead-Letter Door DIRECTLY on lb_l5a's real sealed iron doorway (6, 10) (P0-323-1!)
    E.append(_dead_letter_door(
        323, 'Lower Gantries Dead-Letter Door', (6, 10),
        "A soot-stained iron door bolted into the upper gantry bulkhead. Chalked beside the jamb: 'TWO KNOCKS ONLY — WIND RATTLE DOESN'T COUNT.'"
    ))

    E.append(_sign('Mast Ward Ascent Sign', (26, 13), "→ MAST WARD (Pokémon Center · Mart · Gale Post Hall · Skyreach Gym)."))
    E.append(_sign('Smugglers Catwalk Sign', (4, 39), "← LOWER MAINTENANCE CATWALK — 'Unlisted berths below. Ask no questions, keep your lantern shuttered.'"))
    E.append(_sign('Tetherline Warning Sign', (11, 42), "↓ THE TETHERLINE — Cable crews only. Do not lean over the grating."))

    E.append(_make_npc('Cargo Winch Foreman', (18, 12), 'trainer_FOREMAN', 'left', [
        "Foreman: Every crate that lands on Mast Ward gets winched up from these gantries first. Brass, mail, grain — never Prism munitions, not while Odessa's Warden.",
    ]))
    E.append(_make_npc('Cable Rigger', (15, 25), 'trainer_ENGINEER', 'down', [
        "Rigger: You hear the spire creak when the Stormfront shifts? That's good. Steel that doesn't sing snaps in a gale.",
    ]))
    E.append(_make_npc('Off-Duty Porter', (15, 39), 'NPC 22', 'right', [
        "Porter: Lifts are for people with nothing to hide. That's nobody, these days. Keep west along the lower catwalk if you want to see where Odessa moors her skiff.",
    ]))
    E.append(_make_npc('Gantry Skarmory', (21, 13), 'Followers/SKARMORY', 'left', [
        "Skarmory preens its steel feathers on the cargo deck, letting out a sharp metallic chime in the wind!",
    ]))

    # Visible Poké Balls (hidden=False) & 1 Hidden Item (L2 == 0)
    E.append(_visible_item((22, 27), 'HEAVYDUTYBOOTS'))
    E.append(_visible_item((6, 14), 'REVIVE'))
    E.append(_hidden_item((19, 39), 'STARPIECE'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(12, 18) for y in range(11, 48)}
        | {(x, y) for x in range(13, 30) for y in (10, 11, 12, 13)}
        | {(x, y) for x in range(7, 25) for y in (26, 27, 28, 29, 30, 31, 32)}
        | {(x, y) for x in range(0, 22) for y in (36, 37, 38)}
    )

    # Industrial gantry props, lamps & cargo yards (ZERO lm_bulbs; barrels cleanly separated >=2 tiles from arclamp!)
    for x, y in ((9, 13), (22, 14), (11, 24), (22, 26), (11, 36), (20, 41)):
        if m.free(x, y - 2, 1, 3, on='plq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for nm, x, y in (
        ('hb_boxes', 18, 10), ('hb_boxes2', 5, 11), ('hb_barrels', 7, 13), ('wr_sacks', 15, 13),
        ('hb_crates4', 18, 27), ('hb_boxes', 11, 21), ('wr_supply', 23, 25), ('hb_barrels', 18, 36),
        ('wr_sacks', 12, 34), ('hb_boxes2', 22, 41), ('lm_shelter', 21, 39), ('lm_bannerlamp', 12, 42),
        ('lm_bannerlamp', 18, 42), ('lm_bannerlamp', 25, 10), ('lm_bannerlamp', 4, 28),
    ):
        m.try_put(nm, x, y, on='plq')

    # Clean stone wear ONLY (kinds=(1,) — ZERO party lm_bulbs, ZERO orange autumn leaves!)
    _scatter_wear_out(m, n_per_100=28, on='plq', seed=323, kinds=(1,))
    m.paint()
    _dress_roofs_out(m, seed=323)
    _dress_storm_chasm(m, seed=323)
    m.L[2, 39, 19] = 0   # Guarantee L2 == 0 over hidden STARPIECE!

    Lr = RC.resolve(m.L, TID_SKY).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _seal_doors(Lr, TID_SKY, [(6, 10), (13, 12), (22, 24), (7, 27), (23, 39), (8, 41)])
    _assert_braziers_intact(Lr, TID_SKY, braziers_323, 'Map 323 Lower Gantries')

    ev_pts = [tuple(e['at']) for e in E] + [(28, 11), (1, 37), (14, 45), (14, 20), (9, 31), (21, 31)]
    PG.guard(Lr, TID_SKY, ev_pts, 'Map 323 Lower Gantries')
    _verify_map_strict(
        Lr, TID_SKY, E, start=(28, 11), label='Map 323 Skyreach - Lower Gantries',
        check_rubric=True, check_border_leaks=True, outdoor=True
    )

    spec = {
        'id': 323,
        'name': 'Skyreach - Lower Gantries',
        'parent': 320,
        'bgm': 'Ingido Plateau',
        'field': 'STORMFRONT',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 65},
        'tone': [-10, -8, 2, 10],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': SKY_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_SKY,
        'rubric': True,
        'events': E,
    }
    _write_sky_spec(323, Lr, spec, '323_skyreach_lower_gantries.yaml',
                    '# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach - Lower Gantries.\n')
    return Lr


# =================================================================================================
# 5. MAP 324 — SKYREACH - SKYBRIDGE WARD (48x30, TS 60, Outdoor, :STORMFRONT, rubric: true)
# =================================================================================================
def build_324():
    W, H = 48, 30
    m = City(W, H, 324, base='p')
    m.ht[:] = 0
    m.cls[:, :] = 'x'
    m.roof_kind = 'S'

    # ---- 1. Three Suspended Spire Islands Linked by Twin Elevated Suspension Skybridges! ----
    # West Bridgehead Island (x=0..11, y=7..22 -> West exit to 320 at (0, 14..16)!)
    m.cls[7:23, 2:12] = 'p'; m.ht[7:23, 2:12] = 2
    m.cls[13:18, 0:4] = 'q'; m.ht[13:18, 0:4] = 2
    m.rect(4, 12, 7, 7, 'q')

    # Central Stormwatch & Gale Post Balcony Island (x=18..31, y=5..25)
    m.cls[5:26, 18:32] = 'p'; m.ht[5:26, 18:32] = 2
    # North Stormwatch Spire Bridgehead Corridor along x=26..30, y=0..5 -> guarded exit (27..29, 0)!
    m.cls[0:6, 26:31] = 'q'; m.ht[0:6, 26:31] = 2
    m.rect(19, 12, 11, 8, 'q')
    m.rect(20, 21, 9, 4, '.')                       # South wind-swept alpine overlook parterre

    # East Conductors' Causeway Island (x=37..47, y=7..22 -> East exit to 740 at (47, 14..16)!)
    m.cls[7:23, 37:46] = 'p'; m.ht[7:23, 37:46] = 2
    m.cls[13:18, 44:48] = 'q'; m.ht[13:18, 44:48] = 2
    m.rect(38, 12, 7, 7, 'q')

    # Leave chasm ht=0 under the twin suspension skybridges (x=12..17 & x=32..36, y=14..16) so NO cliff walls cut them!
    m.plan_cliffs(rows=3)

    # ---- 2. Spire Buildings, Suspension Towers & Hovering Airships ----
    # Central Relay / Gale Post East Skybridge Pavilion: lb_lab (7x6 at (19,6) -> door (22,11) <-> 325 Gale Post Hall!)
    m.put('lb_lab', 19, 6)
    # West Relay Cottage (lb_t4a 4x6 at (4,7) -> real sealed door (6,12) -> Skybridge Ward Dead-Letter Door!)
    m.put('lb_t4a', 4, 7)
    # East Causeway Gatehouse (lb_cycle 6x5 at (39,7) -> real sealed door (42,11) -> Causeway Relay Plaque!)
    m.put('lb_cycle', 39, 7)

    # Four symmetrical suspension bridge masts firmly seated on paved island bridgeheads (0 overlap with lb_lab, 0 floating void towers!)
    _place_arch(m, 'lm_mast', 10, 9)    # West Bridge NW Tower (x=10..11, y=9..13)
    _place_arch(m, 'lm_mast', 18, 17)   # Center Bridge SW Tower (x=18..19, y=17..21 — clear of lb_lab!)
    _place_arch(m, 'lm_mast', 30, 17)   # Center Bridge SE Tower (x=30..31, y=17..21 — symmetric!)
    _place_arch(m, 'lm_mast', 37, 9)    # East Bridge NE Tower (x=37..38, y=9..13)
    # Hovering airships gliding cleanly through the north & south Stormfront canyons!
    _abyss_piece(m, 'lm_airship', 12, 2)
    _abyss_piece(m, 'lm_airship', 32, 2)
    _abyss_piece(m, 'lm_airship', 11, 24)
    _abyss_piece(m, 'lm_airship', 32, 24)

    # Intact wind-shielded braziers framing Gale Post Balcony & Stormwatch Walk
    braziers_324 = []
    _place_brazier(m, 20, 12, braziers_324)
    _place_brazier(m, 25, 12, braziers_324)

    # ---- 3. Sealed Parapets, Bridgehead Bollards & Alpine Parterre Curb ----
    for rx in (0, 1):
        for ry in (13, 17):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    for rx in (46, 47):
        for ry in (13, 17):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    # North Stormwatch corridor cheek rails (x=26 & x=30, y=0..5) -> ONLY (27..29, 0) reach north border!
    for ry in range(0, 6):
        m.over.append((1, 26, ry, P1('nr_wall_v'))); m.taken[ry, 26] = True
        m.over.append((1, 30, ry, P1('nr_wall_v'))); m.taken[ry, 30] = True
    # Island vertical parapets (x=2 & x=45 outside exit bands)
    for ry in range(7, 23):
        if ry not in (14, 15, 16):
            if not m.taken[ry, 2]:
                m.over.append((1, 2, ry, P1('nr_wall_v'))); m.taken[ry, 2] = True
            if not m.taken[ry, 45]:
                m.over.append((1, 45, ry, P1('nr_wall_v'))); m.taken[ry, 45] = True
    # Island north/south horizontal railings
    for rx in range(2, 12):
        for ry in (7, 22):
            if not m.taken[ry, rx] and not m.cliff[ry, rx]:
                m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    for rx in range(37, 46):
        for ry in (7, 22):
            if not m.taken[ry, rx] and not m.cliff[ry, rx]:
                m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    for rx in range(18, 32):
        if not m.taken[25, rx] and not m.cliff[25, rx]:
            m.over.append((1, rx, 25, P1('lm_railing_m'))); m.taken[25, rx] = True
    # Framing brass bridgehead bollards opposite each suspension tower (P1-324-2!)
    for bx, by in ((11, 13), (11, 17), (18, 13), (18, 17), (31, 13), (31, 17), (37, 13), (37, 17)):
        if not m.taken[by, bx] and not m.cliff[by, bx]:
            m.over.append((1, bx, by, P1('lm_bollard'))); m.taken[by, bx] = True
    # Crisp low curb border along north edge of south alpine parterre (20..28, 20), leaving (24,20) entry open (P1-324-3!)
    for rx in range(20, 29):
        if rx == 24:
            continue
        if not m.taken[20, rx]:
            m.over.append((1, rx, 20, P1('lm_bollard' if rx in (20, 23, 25, 28) else 'lm_railing_m')))
            m.taken[20, rx] = True

    # Terminate cyan plaza guide inlays cleanly 1 tile before the timber skybridges (P1-324-2!)
    inlay_xs = list(range(1, 11)) + list(range(19, 31)) + list(range(38, 47))
    inlays = [(x, 15) for x in inlay_xs if m.cls[15, x] in 'pq' and not m.taken[15, x]]
    inlays += [(28, y) for y in range(1, 16) if m.cls[y, 28] in 'pq' and not m.taken[y, 28]]
    inlays += [(22, y) for y in range(12, 20) if m.cls[y, 22] in 'pq' and not m.taken[y, 22]]
    m.inlay(inlays)

    _place_arch(m, 'pf_signpost', 3, 17)    # Base (3,18) solid -> Mast Ward Sign
    _place_arch(m, 'lm_viewer', 8, 19)      # Base (8,20) solid -> Skybridge Telescope
    _place_arch(m, 'pf_signpost', 24, 12)   # Base (24,13) solid -> Gale Post East Balcony Sign
    _place_arch(m, 'pf_signpost', 43, 17)   # Base (43,18) solid -> Conductors' Causeway Sign

    # ---- 4. Events ----
    E = m.events
    for wy in (14, 15, 16):
        E.append({
            'type': 'warp',
            'name': f'To Mast Ward {wy}',
            'at': [0, wy],
            'to': {'map': 320, 'x': 38, 'y': 19, 'dir': 'left'},
            'se': 'Door enter',
        })
    # Bidirectional Door to 325 Gale Post Hall East Balcony!
    E.append({
        'type': 'warp',
        'name': 'Gale Post Hall East Balcony',
        'at': [22, 11],
        'to': {'map': 325, 'x': 22, 'y': 10, 'dir': 'left'},
        'se': 'Door enter',
    })
    # Guarded North Stormwatch Spire Exit -> 744
    for wx in (27, 28, 29):
        E.append({
            'type': 'event',
            'name': f'Stormwatch Spire Lift {wx}',
            'at': [wx, 0],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_unbuilt_transfer(
                    744, 10, 22, 'up',
                    "Relay Engineer: Stormwatch Spire's upper maintenance catwalk is sealed by Directorate curfew until midnight. Only relay crews and Wardens are cleared up there!"
                ),
            }],
        })
    # Guarded East Conductors' Causeway Exit -> 740
    for wy in (14, 15, 16):
        E.append({
            'type': 'event',
            'name': f'Conductors Causeway Exit {wy}',
            'at': [47, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_unbuilt_transfer(
                    740, 2, 65, 'right',
                    "Causeway Guard: Lightning rods along Conductors' Causeway are discharging hard ahead of the Lucent glass-front. Wait until the ground crew vents the pylons!"
                ),
            }],
        })

    # Skybridge Ward Dead-Letter Door & Causeway Relay Plaque DIRECTLY on real sealed doors (6,12) & (42,11) (P0-324-1!)
    E.append(_dead_letter_door(
        324, 'Skybridge Dead-Letter Door', (6, 12),
        "A wind-whistling brass-plated relay cottage door. A small plaque reads: 'KNOCK TWICE OVER THE GALE.'"
    ))
    E.append(_sign('Causeway Relay Plaque', (42, 11), "ZENITH RELAY SUBSTATION #7 — Conductors' Causeway · Glass Road to Lucent."))
    E.append(_sign('Mast Ward West Sign', (3, 18), "← MAST WARD (Airship Piers · Pokémon Center · Skyreach Gym)."))
    E.append(_sign('Skybridge Telescope', (8, 20), "Far beneath the suspension cables, the clouds break for a heartbeat to reveal tiny golden arcs of Zenith's Lattice."))
    E.append(_sign('Gale Post Balcony Sign', (24, 13), "GALE POST HALL — EAST SKYBRIDGE BALCONY ENTRANCE. (↑ Stormwatch Spire Relay Deck)"))
    E.append(_sign('Conductors Causeway Sign', (43, 18), "→ CONDUCTORS' CAUSEWAY (The Glass Road to Lucent). Keep rubber soles dry."))

    # Canonical Ch12 NPCs & Flying Companion
    E.append(_make_npc('Skybridge Child', (9, 14), 'NPC 05', 'up', [
        "Child (pointing up at the storm): My dad says there's a dragon in it.",
        "Child: My mum says there's a dragon in everything if you're drunk enough.",
    ]))
    E.append(_make_npc('Courier Relay Watchman', (26, 11), 'NPC 14', 'down', [
        "Watchman: That glass pavilion opens straight onto the upper balcony of Gale Post Hall — saves our couriers a sprint across Mast Ward when the squalls pick up!",
    ]))
    E.append(_make_npc('Lightning-Rod Engineer', (28, 7), 'trainer_ENGINEER', 'down', [
        "Engineer: Every lightning rod along this skybridge feeds Zenith's Lattice. Funny thing — Stormwatch's core hums even on nights the sky is quiet.",
    ]))
    E.append(_make_npc('Cloud-Gazer', (40, 19), 'NPC 17', 'up', [
        "Cloud-Gazer: East of here the Glass Road drops off the plateau onto Conductors' Causeway. Folks say puddles out that way reflect a half-second late.",
    ]))
    E.append(_make_npc('Skybridge Kilowattrel', (43, 13), 'Followers/KILOWATTREL', 'left', [
        "Kilowattrel spreads its wings into the roaring updraft, sparks crackling lightly along its throat pouch!",
    ]))

    # Visible Items (hidden=False) & 1 Hidden Item (L2 == 0)
    E.append(_visible_item((24, 23), 'FLYINGGEM'))
    E.append(_visible_item((41, 20), 'FULLRESTORE'))
    E.append(_hidden_item((5, 20), 'WINGBALL'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(0, 48) for y in (14, 15, 16)}
        | {(x, y) for x in (27, 28, 29) for y in range(0, 17)}
        | {(x, y) for x in (21, 22, 23) for y in range(11, 20)}
        | {(24, 20), (24, 21), (24, 22)}
    )

    # Skybridge Furniture, Archway Lamps & Alpine Wind-Trees (ZERO detached void lm_cable_h!)
    for x, y in ((4, 18), (9, 12), (19, 13), (30, 13), (39, 18), (44, 12)):
        m.try_put('lm_bannerlamp_w', x, y, on='pq')
    for x, y in ((6, 17), (10, 18), (21, 18), (27, 18), (38, 18), (42, 18)):
        if m.free(x, y - 2, 1, 3, on='pq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for nm, x, y in (
        ('lm_kiosk', 7, 17), ('lm_shelter', 38, 18), ('lm_clock', 26, 17), ('lm_bench', 21, 19),
        ('hb_boxes', 4, 19), ('wr_sacks', 27, 17),
        ('lm_tree', 20, 21), ('tr_pine', 27, 21), ('nt_azalea1', 22, 23), ('nt_azalea2', 26, 23),
    ):
        m.try_put(nm, x, y, on='pq.')

    _scatter_wear_out(m, n_per_100=14, on='pq', seed=324, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=22, seed=324, on='.')
    _dress_storm_chasm(m, seed=324)

    # Paint crisp timber suspension bridge planks spanning seamlessly across chasm AND island cliff rims!
    br_n, br_m, br_s = P1('fw_bridge_n0'), P1('fw_bridge_m0'), P1('fw_bridge_s0')
    for bx in list(range(11, 19)) + list(range(31, 38)):
        m.L[0, 14, bx] = P1('N_f0'); m.L[1, 14, bx] = br_n; m.L[2, 14, bx] = 0
        m.L[0, 15, bx] = P1('N_f1'); m.L[1, 15, bx] = br_m; m.L[2, 15, bx] = 0
        m.L[0, 16, bx] = P1('N_f2'); m.L[1, 16, bx] = br_s; m.L[2, 16, bx] = 0
    # Guarantee L2 == 0 over hidden WINGBALL at (5, 20)!
    m.L[2, 20, 5] = 0

    Lr = RC.resolve(m.L, TID_SKY).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_SKY)
    _seal_doors(Lr, TID_SKY, [(6, 12), (42, 11)])
    _assert_braziers_intact(Lr, TID_SKY, braziers_324, 'Map 324 Skybridge Ward')

    ev_pts = [tuple(e['at']) for e in E] + [(1, 15), (15, 15), (24, 15), (34, 15), (46, 15), (22, 12), (28, 2)]
    PG.guard(Lr, TID_SKY, ev_pts, 'Map 324 Skybridge Ward')
    _verify_map_strict(
        Lr, TID_SKY, E, start=(1, 15), label='Map 324 Skyreach - Skybridge Ward',
        check_rubric=True, check_border_leaks=True, outdoor=True
    )

    spec = {
        'id': 324,
        'name': 'Skyreach - Skybridge Ward',
        'parent': 320,
        'bgm': 'Ingido Plateau',
        'field': 'STORMFRONT',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 70},
        'tone': [-4, -2, 8, 8],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': SKY_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_SKY,
        'rubric': True,
        'events': E,
    }
    _write_sky_spec(324, Lr, spec, '324_skyreach_skybridge_ward.yaml',
                    '# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach - Skybridge Ward.\n')
    return Lr


# =================================================================================================
# 6. MAP 325 — GALE POST HALL (25x17, TS 60 cvY Mansion-Guildhouse Interior)
# =================================================================================================
def build_325():
    W, H = 25, 17
    m = Cave(W, H, 'Y', seed=325, pool='Cave Pool', tid=TID_SKY)
    m.STAIRS = LK.STAIRS_LM or K.STAIRS_STONE
    m.kit = {FLOOR: 'cvY', 'default': 'cvY'}

    # Sculpted Grand Airmail Sorting Guildhouse (ZERO exit pockets on y=16!)
    m.box(1, 3, 23, 14, FLOOR, '.')
    m.box(11, 15, 13, 16, FLOOR, '.')      # Exact 3-wide South Exit Vestibule (11..13, 16)!
    m.mass_at([(1, 14), (2, 14), (22, 14), (23, 14)])
    m.plan_cliffs(rows=3)

    E = m.events
    # Full-width 3-wide South Exit Carpet (11..13, 16) <-> SR_POST (320 Mast Ward)!
    for rx in (11, 12, 13):
        E.append({
            'type': 'exit',
            'name': f'Exit to Mast Ward {rx}',
            'at': [rx, 16],
            'link': 'SR_POST',
            'arrive': [12, 15, 'up'],
        })
    # East Skybridge Balcony Portal (23, 10) <-> 324 Skybridge Ward (22, 12) down!
    E.append({
        'type': 'warp',
        'name': 'East Balcony to Skybridge Ward',
        'at': [23, 10],
        'to': {'map': 324, 'x': 22, 'y': 12, 'dir': 'down'},
        'se': 'Door exit',
    })

    # Live Postmaster Halloran (ZE_RETURN_TO_SENDER — PIDGEOTITE + ELECTRIUMZ at 14+ badges!)
    postmaster_ruby = (
        'if (pf_trial_ready?(:GALE_POSTMASTER) rescue false)\n'
        '  pf_trial_talk(:GALE_POSTMASTER)\n'
        'else\n'
        '  pbMessage(_INTL("Postmaster Halloran: Gale Post Hall. Sorting floor\'s busy — we\'ve got mail sacks backed up from Elowen to the Mast Glacier."))\n'
        '  pbMessage(_INTL("Postmaster Halloran: If you\'re here for Prize Exchange work, check the brass Dispatch Board on the east wall. And once you hold fourteen badges, come back — I\'ve got three dead letters and a very loud drawer."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Postmaster Halloran',
        'at': [12, 7],
        'pages': [{
            'graphic': {'sprite': 'trainer_GENTLEMAN', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': postmaster_ruby}],
        }],
    })
    # Counter-relay action triggers along front central counter (11..13, 8) so Space from carpet talks to Halloran (P0-325-2!)
    for cx in (11, 12, 13):
        E.append({
            'type': 'event',
            'name': f'Postmaster Counter Relay {cx}',
            'at': [cx, 8],
            'pages': [{
                'trigger': 'action',
                'commands': [{'script': postmaster_ruby}],
            }],
        })

    # Live Zenith Prize Exchange Dispatch Board (mounted on brass lm_news bulletin stand at (17, 5)!)
    E.append({
        'type': 'event',
        'name': 'Zenith Dispatch Board',
        'at': [17, 5],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'if': 'defined?(pf_trial_board)',
                'then': [{'script': 'pf_trial_board(:ZENITH)'}],
                'else': ["ZENITH PRIZE EXCHANGE — GALE POST DISPATCH BOARD: 'Calls for Proposals posted daily by Meridian and the Post.'"],
            }],
        }],
    })

    # Professor Larch at the NW Sorting Table (story/31_SCRIPT_CH12.md:77-113!)
    larch_ruby = (
        f'if $game_variables[{V_CH12_STEP}].to_i >= 5 || (pfm_gym_won?(:LEADER_ODESSA) rescue false)\n'
        '  pbMessage(_INTL("Professor Larch: You earned Odessa\'s Postmark Badge! Good — then you\'re ready for what comes next."))\n'
        '  pbMessage(_INTL("Professor Larch: Tonight at midnight, from Stormwatch Spire, I\'m reading my AF 292 Lattice report onto every screen in Velmora. Meridian built me an audience."))\n'
        'else\n'
        '  pbMessage(_INTL("Professor Larch: Oh! You found me! Odessa\'s been kind enough to hide me in plain sight — nobody looks twice at an old woman sorting mail badly."))\n'
        '  pbMessage(_INTL("Professor Larch: Did you see the Directorate officers\' wrist-bands outside? Grown Lattice-glass. They pry heartstones open instead of asking."))\n'
        '  pbMessage(_INTL("Professor Larch: Challenge Odessa in the Gale Post Gym across the plaza first. After tonight\'s broadcast, there may not be a gym tomorrow."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Professor Larch',
        'at': [5, 8],
        'pages': [{
            'graphic': {'sprite': 'LARCH', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': larch_ruby}],
        }],
    })

    # Warden Odessa Gale (present in the sorting hall before Badge 11; greets challengers & heads to Gym!)
    odessa_hall_ruby = (
        'if (pfm_gym_won?(:LEADER_ODESSA) rescue false)\n'
        '  pbMessage(_INTL("Odessa: Still got your sea-legs — or sky-legs, rather! The Post owes you one, flyer."))\n'
        '  pbMessage(_INTL("Odessa: They\'ll try to shut the Post down pending review. Let them. The wind doesn\'t care."))\n'
        'else\n'
        '  pbMessage(_INTL("Odessa: Odessa Gale. I run the Post and the Post runs me. Skyreach\'s got one law: the wind doesn\'t care. Everything else is negotiable."))\n'
        '  pbMessage(_INTL("Odessa: Larch has put three Lumen letters in the Isenmar pigeonhole already this morning, so I\'d better go fly something before I lose my mind."))\n'
        '  pbMessage(_INTL("Odessa: Meet me on the Captain\'s Deck inside the Gale Post Gym across Mast Ward whenever you\'re ready to test your footing!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Odessa',
        'at': [8, 9],
        'pages': [{
            'graphic': {'sprite': 'ODESSA', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': odessa_hall_ruby}],
        }],
    })

    # Three Solid Historical Airmail Plaques (ALL on solid timber furniture/stands -> ZERO over_trigger? traps!)
    E.append(_sign(
        'Gale Post Charter Plaque', (7, 5),
        "THE GALE POST CHARTER (AF 198): 'Letters belong to who wrote them and who they're addressed to. Neither Crown nor Concord opens a sealed sack.'"
    ))
    E.append(_sign(
        'Pneumatic Mail Tubes', (20, 6),
        "A battery of humming brass pneumatic sorting tubes running straight up into the Stormfront rafters — marked ELOWEN, ISENMAR, ASHKAAR, ZENITH, ANTUMBRA."
    ))
    E.append(_sign(
        'Airmail Route Globe', (15, 13),
        "A brass-rimmed globe of Velmora scored with red ink airship lanes: Anchorhold → Mast Ward → Lumen Skyport → Crownhaven."
    ))

    # Couriers & Flying Postal Companions (Senior Mail Sorter behind moved desk at (18, 7), freeing y=10 blue walkway!)
    E.append(_make_npc('Senior Mail Sorter', (18, 7), 'NPC 16', 'down', [
        "Sorter: Pelipper handles the coastal pouches, Corvisquire flies the high-wind dispatches, and nobody touches the black-ribbon archive drawer.",
    ]))
    E.append(_make_npc('Hall Pelipper', (3, 11), 'Followers/PELIPPER', 'right', [
        "Pelipper patiently holds its beak open while a clerk loads three wax-sealed bundles inside!",
    ]))
    E.append(_make_npc('Hall Corvisquire', (21, 12), 'Followers/CORVISQUIRE', 'left', [
        "Corvisquire hops excitedly beside the east balcony doorway leading out to Skybridge Ward!",
    ]))

    # Visible Item (hidden=False EXPLICIT!)
    E.append(_visible_item((21, 7), 'PPUP'))

    # ---- Architecture: Pigeonholes, Sorting Counters, Warm Brass Chandelier (0 windows, 0 lm_chand, 0 pf_glow!) ----
    def place_m(name, x, y, solid=True):
        st = STAMPS[name]
        h, w = st['h'], st['w']
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not m.inb(xx, yy):
                    continue
                for z in (1, 2):
                    t = st['layers'][z][dy][dx]
                    if t:
                        m.over.append((z, xx, yy, t))
                        if solid and z == 1:
                            m.taken[yy, xx] = True

    # North bulkhead heraldry banners (replacing banned bright-blue mn_window!) & warm brass sconces
    for wx in (3, 9, 15, 21):
        place_m('lm_banner' if wx in (3, 21) else 'lm_banner_w', wx, 3, solid=False)
    for sx in (5, 11, 13, 19):
        m.over.append((2, sx, 4, P1('mn_sconce')))
    # Warm timber Charter Lectern (7, 5) under wall poster (7, 4) & Brass Dispatch Board Stand (17, 4..5) (P1-325-1!)
    m.over.append((2, 7, 4, P1('lm_poster0')))
    m.over.append((1, 7, 5, P1('mn_table_s'))); m.taken[5, 7] = True
    place_m('lm_news', 17, 4)

    # Floor-to-ceiling mail pigeonhole bookcases flanking the hall!
    for bx in (1, 4, 19, 22):
        place_m('mn_books2' if bx in (1, 19) else 'mn_books', bx, 5)
    place_m('mn_clock', 12, 4)

    # Central Postmaster Sorting Counter (x=10..14, y=8), NW Larch Desk (4..5, 9), NE Sorter Desk (18..19, 8 — frees y=10!)
    for x, part in ((10, 'l'), (11, 'm'), (12, 'm'), (13, 'm'), (14, 'r')):
        m.over.append((1, x, 8, P1('lm_counter_' + part))); m.taken[8, x] = True
    place_m('mn_sideboard2', 4, 9)
    place_m('lm_desk', 18, 8)
    # Pneumatic rack at (20, 5..6 -> solid base (20, 6)!) & Globe tucked beside SE bench at (15, 13)!
    place_m('lm_rack', 20, 5)
    m.over.append((1, 15, 13, P1('mn_globe'))); m.taken[13, 15] = True
    # Stacked mail sacks & benches
    for sx, sy in ((2, 9), (3, 12), (9, 6), (15, 6), (18, 13), (20, 13)):
        m.over.append((1, sx, sy, P1('wr_sacks'))); m.taken[sy, sx] = True
    place_m('mn_bench', 5, 13)
    place_m('mn_bench', 16, 13)

    # Warm central brass candelabra chandelier ONLY (deleted flat white lm_chand disco-balls!)
    place_m('mn_chandelier', 11, 10, solid=False)

    # Framed East Skybridge Balcony Portal (23, 10) flanked by brass bollards & sconce (P0-325-3!)
    m.over.append((1, 23, 9, P1('lm_bollard'))); m.taken[9, 23] = True
    m.over.append((1, 23, 11, P1('lm_bollard'))); m.taken[11, 23] = True
    m.over.append((2, 23, 8, P1('mn_sconce')))
    m.over.append((1, 23, 10, P1('lm_pdoor_open')))

    for e in E:
        ex, ey = e['at']
        m.keep_clear.add((ex, ey))

    m.paint()

    # Post-Paint Rich Timber & Marble Sorting Hall Floor + Royal Carpet Runner!
    timbers = [P1('N_f%d' % i) for i in range(4)]
    plazas = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 10 <= x <= 14 and 6 <= y <= 16:
                    m.L[0, y, x] = plazas[(x + y) & 1]
                else:
                    m.L[0, y, x] = timbers[(x * 3 + y * 5) % 4]
    # Full-width 3-wide royal crimson carpet from South Exit (11..13, 16) up to Sorting Counter (y=9)!
    for y in range(9, 17):
        for i, x in enumerate((11, 12, 13)):
            part = ('n' if y == 9 else 's' if y == 16 else '') + ('w' if i == 0 else 'e' if i == 2 else '')
            m.L[0, y, x] = P1('lm_carpet_' + (part or 'c'))
    # Royal blue side runner toward East Skybridge Balcony (14..22, 10)!
    for x in range(14, 23):
        if m.L[1, 10, x] == 0:
            m.L[0, 10, x] = P1('mn_rugB_c')

    Lr = RC.resolve(m.L, TID_SKY).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E] + [(12, 15), (12, 9), (22, 10)]
    PG.guard(Lr, TID_SKY, ev_pts, 'Map 325 Gale Post Hall')
    _verify_map_strict(
        Lr, TID_SKY, E, start=(12, 15), label='Map 325 Gale Post Hall',
        check_rubric=False, exit_row=16, outdoor=False
    )

    _write_sky_spec(325, Lr, {
        'id': 325,
        'name': 'Gale Post Hall',
        'parent': 320,
        'bgm': 'Ingido Plateau',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': ''},
        'tone': [4, 2, -2, 0],
        'metadata': {'MapPosition': SKY_POS, 'SnapEdges': True},
        'biome': 'interior',
        'tileset': TID_SKY,
        'events': E,
    }, '325_gale_post_hall.yaml', '# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Gale Post Hall.\n')
    return Lr


# =================================================================================================
# 7. MAP 326 — SKYREACH - SMUGGLERS' GANTRY (30x30, TS 60, Outdoor, :STORMFRONT, rubric: true)
# =================================================================================================
def build_326():
    W, H = 30, 30
    m = City(W, H, 326, base='l')
    m.kit = 'qy'
    m.roof_kind = 'T'

    # ---- 1. Hidden Lower-Cliff Contraband Catwalk & Jutting NW Skiff Berth ----
    m.cls[:, :] = 'x'; m.ht[:, :] = 0
    # Main Contraband Deck (x=10..27, y=9..26, ht=2)
    m.cls[9:27, 10:28] = 'l'; m.ht[9:27, 10:28] = 2
    m.rect(13, 13, 12, 11, 'p')
    # East Entry Catwalk from 323 Lower Gantries (x=27..29, y=13..17 -> warps at (29, 14..16)!)
    m.cls[13:18, 27:30] = 'p'; m.ht[13:18, 27:30] = 2
    # Jutting NW Skiff Berth (x=3..11, y=10..15 -> sticks right out over the storm abyss!)
    m.cls[10:16, 3:12] = 'q'; m.ht[10:16, 3:12] = 2
    # SW Contraband Lookout Spur (x=5..11, y=20..25)
    m.cls[20:26, 5:11] = 'p'; m.ht[20:26, 5:11] = 2
    m.plan_cliffs(rows=3)

    # ---- 2. Smugglers' Berth Structures, Moored Gale Post Skiff & Braziers ----
    m.put('wh_c', 12, 9)         # x=12..17, y=9..15 -> Contraband Goods Shed (sealed door (14,15))
    m.put('lb_l5a', 21, 9)       # x=21..25, y=9..14 -> Refugee Bunkhouse (sealed door (23,14))
    # Moored Gale Post Skiff hovering cleanly north of the NW jutting berth (0 overlap with lm_mast at (3,6)!)
    _abyss_piece(m, 'lm_airship', 2, 1)    # Moored Gale Post air-skiff (x=2..7, y=1..3 — 2 full tiles clear of mast!)
    _place_arch(m, 'lm_mast', 3, 6)        # Skiff tether mast seated on NW berth corner (y=10)!
    _abyss_piece(m, 'lm_airship', 15, 2)   # Cloaked smuggler cutter drifting in the dark mist north!
    _abyss_piece(m, 'lm_airship', 1, 26)   # Refugee tender gliding low beneath the SW lookout spur!
    _place_arch(m, 'hb_crane', 22, 18)     # Contraband hoist crane (full 3x5 protected in m.keep_clear!)
    _place_arch(m, 'lm_lift', 18, 9)       # Hidden supply hoist cage between shed & bunkhouse!

    # Intact warm wind-shielded braziers illuminating the moody smugglers' berth (0 pf_glow!)
    braziers_326 = []
    _place_brazier(m, 13, 19, braziers_326)
    _place_brazier(m, 20, 22, braziers_326)

    # ---- 3. Sealed Iron Railings Along Every Chasm Rim ----
    # NW Skiff Berth railings (y=10, y=15, x=3)
    for rx in range(5, 11):
        m.over.append((1, rx, 10, P1('qy_rail_m'))); m.taken[10, rx] = True
    for rx in range(3, 10):
        m.over.append((1, rx, 15, P1('qy_rail_m'))); m.taken[15, rx] = True
    for ry in range(11, 15):
        m.over.append((1, 3, ry, P1('nr_wall_v'))); m.taken[ry, 3] = True
    # SW Lookout Spur railings
    for rx in range(5, 11):
        m.over.append((1, rx, 20, P1('qy_rail_m'))); m.taken[20, rx] = True
        m.over.append((1, rx, 25, P1('qy_rail_m'))); m.taken[25, rx] = True
    for ry in range(21, 25):
        m.over.append((1, 5, ry, P1('nr_wall_v'))); m.taken[ry, 5] = True
    # Main Deck railings (north y=9, south y=26, east x=27 except y=14..16, west x=10 between spurs)
    for rx in range(10, 28):
        if not m.taken[9, rx] and not m.cliff[9, rx]:
            m.over.append((1, rx, 9, P1('qy_rail_m'))); m.taken[9, rx] = True
        if not m.taken[26, rx] and not m.cliff[26, rx]:
            m.over.append((1, rx, 26, P1('qy_rail_m'))); m.taken[26, rx] = True
    for ry in range(9, 27):
        if ry not in (14, 15, 16) and not m.taken[ry, 27] and not m.cliff[ry, 27]:
            m.over.append((1, 27, ry, P1('nr_wall_v'))); m.taken[ry, 27] = True
    for ry in range(16, 20):
        if not m.taken[ry, 10]:
            m.over.append((1, 10, ry, P1('nr_wall_v'))); m.taken[ry, 10] = True
    for rx in (28, 29):
        for ry in (13, 17):
            m.over.append((1, rx, ry, P1('qy_rail_m'))); m.taken[ry, rx] = True

    _place_arch(m, 'pf_signpost', 6, 10)    # Base (6,11) solid -> Flight Safety Placard!
    _place_arch(m, 'pf_signpost', 26, 12)   # Base (26,13) solid -> Lower Gantries Exit Sign!

    # ---- 4. Events (Flight Safety Skiff, Rain Puddle Mirror Gag, Smugglers, Refugees, Items) ----
    E = m.events
    for wy in (14, 15, 16):
        E.append({
            'type': 'warp',
            'name': f'To Lower Gantries {wy}',
            'at': [29, wy],
            'to': {'map': 323, 'x': 1, 'y': 37, 'dir': 'right'},
            'se': 'Door enter',
        })

    # Flight Safety Placard & Skiff Tether (story/31_SCRIPT_CH12.md:118-137)
    E.append(_sign(
        'Flight Safety Placard', (6, 11),
        "ODESSA'S GALE POST SKIFF — FLIGHT SAFETY BRIEFING: 'There is one rope. Hold it. (P.S. Professor Larch did six feet without letting go!)'"
    ))
    E.append(_sign(
        'Lower Gantries Return Sign', (26, 13),
        "→ LOWER GANTRIES. Keep lanterns shaded past the bend."
    ))

    # Rain Puddle First Mirror Gag (touch-once via self-switch A -> ZERO over_trigger? trap!)
    puddle_ruby = (
        'pbMessage(_INTL("You glance down at a dark rainwater puddle collecting between the iron deck plates."))\n'
        'pbMessage(_INTL("For half a second, your reflection seems caught mid-yawn — then snaps sharply back to attention!"))\n'
        'pbMessage(_INTL("Kit (blinking from the berth): Wait — did you just see that?! Do it again! ...Aw, it won\'t."))\n'
        '$game_self_switches[[326, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event',
        'name': 'Gantry Rain Puddle',
        'at': [14, 17],
        'pages': [
            {'trigger': 'touch', 'through': True, 'commands': [{'script': puddle_ruby}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    E.append(_make_npc('Kit the Courier', (8, 13), 'NPC 05', 'left', [
        "Kit: That's Captain Odessa's emergency skiff right off the rail! Just a wing, a wicker basket, and one good rope.",
        "Kit: Professor Larch yelled 'LECTURE FOURTEEN' when it dropped six feet on the tether. Captain laughed so hard she had to sit down!",
    ]))
    E.append(_make_npc('Smuggler Quartermaster', (17, 19), 'trainer_SAILOR', 'down', [
        "Quartermaster: Keep your voice low, kid. Half the berths down here move medicine and Isenmar refugees past Directorate customs.",
        "Quartermaster: The other half hold mail sacks stamped 'Undeliverable' that Odessa refuses to burn. Dead letters are the last thing some people ever said.",
    ]))
    E.append(_make_npc('Rimeholt Refugee', (18, 22), 'NPC 17', 'right', [
        "Refugee: When Rimeholt's lower town went under during the Thaw, Meridian's airships turned us away at Anchorhold. Odessa's mail-ships didn't.",
    ]))
    E.append(_make_npc('Berth Watch', (23, 16), 'NPC 25', 'left', [
        "Berth Watch: Lantern's shuttered, line's taut. Nobody official climbs down under the Lower Gantries unless they've lost a hat.",
    ]))
    E.append(_make_npc('Smuggler Drifblim', (8, 22), 'Followers/DRIFBLIM', 'right', [
        "Drifblim bobs silently on a hempen mooring line, acting as a living buoyancy balloon for the hidden berth!",
    ]))

    # 2 Visible Poké Balls (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((7, 23), 'RARECANDY'))
    E.append(_visible_item((21, 24), 'DUSKBALL'))
    E.append(_hidden_item((19, 13), 'NUGGET'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(4, 30) for y in (14, 15, 16)}
        | {(x, y) for x in (10, 11) for y in range(11, 16)}
        | {(x, y) for x in range(7, 25) for y in (17, 18, 21, 22, 23)}
    )

    # Contraband Crates, Mail Sacks, Washlines & Moody Shuttered Lanterns (NW berth throat 2-wide open, ZERO party lm_bulbs!)
    for x, y in ((11, 18), (26, 18), (15, 24)):
        if m.free(x, y - 2, 1, 3, on='plq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp_off', x, y - 2)
    for nm, x, y in (
        ('hb_boxes', 13, 21), ('hb_boxes2', 15, 21), ('wr_sacks', 12, 18), ('wr_sacks', 19, 16),
        ('wr_supply', 11, 23), ('hb_barrels', 12, 22), ('hb_crates4', 14, 24), ('lm_washline', 18, 12),
        ('hb_boxes', 6, 12), ('wr_sacks', 9, 12), ('lm_bannerlamp', 10, 21), ('lm_bannerlamp', 26, 22),
    ):
        m.try_put(nm, x, y, on='plq')

    _scatter_wear_out(m, n_per_100=18, on='plq', seed=326, kinds=(1,))
    m.paint()
    _dress_roofs_out(m, seed=326)
    _dress_storm_chasm(m, seed=326)

    # Timber planks on the jutting NW Skiff Berth & damp dark-slate steel patch framing the rain puddle (14, 17)!
    timbers = [P1('N_f%d' % i) for i in range(4)]
    for y in range(11, 15):
        for x in range(4, 11):
            m.L[0, y, x] = timbers[(x + y) % 4]
            if int(m.L[1, y, x]) in (P1('lm_plaza0'), P1('lm_plaza1')):
                m.L[1, y, x] = 0
    damp_slates = [P1('T_f%d' % i) for i in range(4)]
    for py in range(16, 19):
        for px in range(13, 16):
            m.L[0, py, px] = damp_slates[(px + py) % 4]
            if int(m.L[1, py, px]) in (P1('lm_plaza0'), P1('lm_plaza1')):
                m.L[1, py, px] = 0
    m.L[1, 17, 14] = 19270   # Safe tag==0, pas==0 rainwater puddle tile over damp dark slate!
    m.L[2, 13, 19] = 0       # Guarantee L2 == 0 over hidden NUGGET!

    Lr = RC.resolve(m.L, TID_SKY).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _seal_doors(Lr, TID_SKY, [(14, 15), (23, 14)])
    _assert_braziers_intact(Lr, TID_SKY, braziers_326, 'Map 326 Smugglers Gantry')

    ev_pts = [tuple(e['at']) for e in E] + [(28, 15), (7, 13), (8, 22), (16, 18)]
    PG.guard(Lr, TID_SKY, ev_pts, 'Map 326 Smugglers Gantry')
    _verify_map_strict(
        Lr, TID_SKY, E, start=(28, 15), label="Map 326 Skyreach - Smugglers' Gantry",
        check_rubric=True, check_border_leaks=True, outdoor=True
    )

    spec = {
        'id': 326,
        'name': "Skyreach - Smugglers' Gantry",
        'parent': 320,
        'bgm': 'Ingido Plateau',
        'field': 'STORMFRONT',
        'map_audio': {'bgm': 'Town - Nadir', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'tone': [-14, -12, -2, 14],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': SKY_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_SKY,
        'rubric': True,
        'events': E,
    }
    _write_sky_spec(326, Lr, spec, '326_skyreach_smugglers_gantry.yaml',
                    "# GENERATED by mapgen/layouts/skyreach_town.py (Batch 3J): Skyreach - Smugglers' Gantry.\n")
    return Lr


def main():
    build_320()
    build_321()
    build_322()
    build_323()
    build_324()
    build_325()
    build_326()
    print('Done: built & strictly verified all 7 Skyreach Town maps (320..326)!')


if __name__ == '__main__':
    main()
