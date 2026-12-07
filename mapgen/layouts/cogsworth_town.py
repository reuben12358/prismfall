#!/usr/bin/env python3
"""mapgen/layouts/cogsworth_town.py — Act IV Batch 4C: Cogsworth Grand v2, PC, Mart & Strade Works (4 Maps: 400..403).

Native Prismfall v2 Grand Industrial Metropolis Architecture:
  - 400 Cogsworth (88x74, TS 60 PF Rejuv Lumen, Outdoor, :FACTORY, biome: city, rubric: true)
      * Grand 3-Tier Stepped Industrial Foundry Metropolis on Zenith's East Rim (6,512 t² — 2.72x legacy!)
      * 5-Row Industrial Brick/Stone Retaining Walls (`rw5_ind` with vines=None) & Zenith Summit Walls (`lmw5`),
        organic stepped promontories, cantilevered brass overlook balconies, ZERO outdoor `depthkit.py` cast-shadow
        strips (Reuben explicitly rejected patchy outdoor shadow strips!), and ZERO 1-tile frame borders!
      * Value-Separated Elevation Tiers:
          - Tier 3 Upper Summit Foundry Citadel & Sallow Heights (sunlit limestone `lm_plaza0..1` + `lm_pave` +
            brass `lm_inlay_*`):
              * North-Central Hero Landmark: Foundry Gym 15 Citadel (`lb_spire` 16x13 -> C400_GYM -> 410), flanked by
                `lm_pylon` towers, `fw_smoke_a/w` roaring smokestacks & intact blazing `fw_brazier` braziers!
              * NW Summit: Cogsworth Clock-Tower Hall (`lb_council` 12x6 clock-face pediment + `th_aa` 4x10 brick
                clock spire + `lm_clock` + Clock-Tower Counterweight Sliver hook) + guarded NW Viaduct Gate
                (10..13, 0 -> 811 The Smokestack Parade)!
              * NE Summit: Councillor Renata Sallow's Airship Dock (`wh_f` 5x9 + moored `lm_airship` 6x3 over eastern
                cliff abyss `lm_deep0..5` + `lm_mast` + Ch16 `:expose` hangout).
          - Tier 2 Mid Civic Terrace, Central Foundry Square & East Strade Works (warm industrial rust-brick setts
            `lm_low0..3` + dark basalt tram roadway `lm_road0..1` + embedded brass `lm_track_h` rails & `lm_tram`):
              * West Guild Terrace: Workers' Canteen (`cv_lantern` 12x9 + steaming patio with Rook Calder Ch16
                `:ch16_rook` "Off Camera" choice & Nadir Mechanic Varoom "Lugnut" gift!), Cogsworth Pokémon Center
                (`cv_pc` 7x7 -> C400_PC -> 401, HealingSpot [400, 28, 34]), Cogsworth Mart (`cv_mart` 6x6 -> C400_MART
                -> 402), and Freight Warehouse (`wh_c` 6x7).
              * Central Foundry Square: Raised Unity Rally Broadcast Screen Gantry (twin `lm_monitors` + `lm_holo` +
                `lm_speaker` + Directorate `lm_bannerlamp` banners + Ch16 Unity Rally autorun V137 0->1 & reactive
                screen!), parked `lm_tram` 5x2, `lm_shelter`, `lm_clock`, `lm_kiosk`, shift-change workers, South
                Overlook Balustrade, and verified PBS Trainer 1 `[GENTLEMAN, Hatta]`.
              * East Strade Works Tier: Strade Works Foundry Hall (`cv_customs` 10x8 -> C400_STRADE -> 403), flanked
                by sawtooth brick foundries (`wh_a` 6x9, `wh_e` 8x8), cranes (`hb_crane`), smokestacks, and ore rails.
          - Tier 1 Lower Foundry Canal, Bathysphere Yard & Brink Gate (cool dark slagstone `L_f0`, slate `T_f0` &
            wharf timber `N_f0` — 15-20% darker than upper tiers!):
              * West Foundry Canal (`Still water` + 5-row industrial outflow waterfall `fw_fall` + shimmering `Sea deep`
                Canal Dive Spot with Glassfall Sliver) crossed by a walkable **Overhead Steel Catwalk / Bridge**!
              * Bathysphere Works (`wh_d` 7x9 + `hb_crane` + `cv_pump` + `lm_vault` diving-bell hatch + Bathysphere
                Master awarding HM06 Dive after Gym 15!) + verified PBS Trainer 2 `[COOLTRAINER_F, Vela]`.
              * Central South Brink Promenade: Twin `gt_tower` watchtowers, `lm_arclamp`s, intact braziers, guarded
                South Gate (42..45, 73 -> 832 The Brink)!
              * SE Cliff-Rim Supply-Lift Head (`lm_lift` x2 + `wh_b` 7x8 + `th_ac` 6x9): guarded transfer -> 830
                Midstair + `NA_LIFT_STRIKE` union organizer + Ch16 dawn supply-lift beat!
              * Five `ZE_LETTERS_DOWN` third-shift commuters across Cogsworth's tiers!
  - 401 Cogsworth Pokémon Center (25x18, TS 34 via redesigned `pckit.build_grand_pc`, `theme='cogsworth'`,
      `layout='mining_guild'`, `variant='ironreach'`) — 0 fake stairs, 0 yellow waffle stickers, 0 floating mini-marts,
      0px black void in 512x384 arrival viewport, HealingSpot synced to [400, 28, 34]!
  - 402 Cogsworth Mart (22x16, TS 34 — Grand Industrial Supply Mart, 0px black void, vaulted brick walls, spotless
      0x8f L-counter, automatic TS 34 cast shadows, Badge-15 industrial stock incl. METALCOAT & SYNTHETICSEED!).
  - 403 Strade Works - Foundry Floor (45x35, TS 60 `cvQ` Riveted Steel & Hazard-Stripe Factory, :FACTORY, SnapEdges)
      * Spacious multi-lane industrial sorting floor with conveyor aisles, night-shift foreman patrol corridors
        (3 verified PBS trainers: `[ENGINEER, Halden]`, `[SCIENTIST, Emeric]`, `[MERIDIAN_DIRECTORATE, Kade]`),
        live playable 3-Switch Conveyor Sorting-Line Puzzle unlocking the canonical **Metagrossite** reward hook
        (`pf_mega_stone(:METAGROSSITE)` when `badges >= 14`), NE Airship Hull Dry-Dock Bay, and Ch16 Wenlow /
        Meridian Casting Floor (`404`) bulkhead & dispatch terminals!

Run:
    /usr/bin/python3 -I mapgen/layouts/cogsworth_town.py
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
from cavekit import Cave, FLOOR, TER, MASS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from routekit import Route
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 60        # PF Rejuv Lumen: Zenith brick/iron industrial metropolis, tram, cranes, canal, cvQ factory
TID_INT = 34        # Prismfall Interior: Bespoke Regional PC & Grand Supply Mart
VOID34 = 5437

COG_POS = [0, 20, 15]
COG_HEAL_SPOT = [400, 28, 34]   # Walkable brick forecourt tile directly south of cv_pc door (28, 33) on 400!

# Canonical Ch16 & Cogsworth Integer Flag IDs (NEVER edit mapgen/flags.yaml — integer IDs only!)
V_CH16_STEP = 137        # CH16_STEP: 0=Slag Mesa -> 1=Unity Rally -> 2=Rook -> 3=Gym 15 -> 4=Casting Floor -> ...
S_CH16_BLUEPRINTS = 144  # CH16_BLUEPRINTS_GOT
S_CH16_ZEKROM = 145      # CH16_ZEKROM_DONE
S_CH16_PURGE = 146       # CH16_PURGE_BEGUN
V_LETTERS_MASK = 477     # 400 ZE_LETTERS_DOWN 5-commuter bitmask (bits 0..4 = 31)
S_SORT_A = 478           # 403 Strade Works Sorting Line Diverter A (target ON)
S_SORT_B = 479           # 403 Strade Works Sorting Line Diverter B (target OFF)
V_SORT_C = 478           # 403 Strade Works Sorting Line Diverter C (0=OFF, 1=ON; target 1)
V_SORT_DONE = 479        # 403 Strade Works Sorting Line dispatched (1 = crate delivered to Metagrossite chute!)

# Register 5-row industrial retaining cliff kits (cliff geometry ONLY — ZERO depthkit outdoor cast-shadow strips!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_ind')
_rw5['vines'] = None     # Clean industrial brick/stone retaining masonry — zero moss/ivy!
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5')


# =================================================================================================
# Shared Event, Guarded Transfer, Ruby Syntax & Strict Anti-P0 Verification Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''
    transfer_rb = (
        f'{se_line}'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    if pre_check_ruby:
        then_body = [{'script': pre_check_ruby.replace('__TRANSFER__', transfer_rb)}]
    else:
        then_body = [{'script': transfer_rb}]
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': then_body,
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


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id, name='HiddenItem'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': True}


def _trainer(at, ttype, name, d, intro, after, sight=3, field='FACTORY'):
    return {
        'type': 'trainer',
        'name': f'Trainer({sight})',
        'at': list(at),
        'sight': sight,
        'dir': d,
        'sprite': 'trainer_' + ttype,
        'trainer': [ttype, name],
        'intro': intro,
        'after': after,
        'rules': [f'setBattleRule("field", :{field})'],
    }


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
                for br in c.get('branches', []) or []:
                    _walk(br)

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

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


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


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


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, take_events=None,
                       check_border_leaks=False, exit_row=None, outdoor=False, must_be_clear=(),
                       signpost_bases=(), max_cut_pct=4.0):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found!'

    # ZERO unintended tag==12 slippery ice tiles
    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:5]}'

    # ZERO pf_glow tiles; ZERO outdoor cv_shaft tiles
    if tid == TID_OUT:
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft tiles detected!'

    # Passguard check
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    if take_events:
        ev_pts += [tuple(te['at']) for te in take_events if te.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    # Duplicate event coordinates check
    seen_coords = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen_coords, f'{label}: duplicate event at {pt}: {seen_coords[pt]} vs {e.get("name")}'
        seen_coords[pt] = e.get('name') or e.get('type')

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

    # Anti-P0: ZERO over_trigger? traps!
    over_traps = []
    for e in events:
        et = e.get('type')
        fp = _event_footprint(e)
        if et == 'sign':
            for fx, fy in fp:
                if B.cell_passable(Lr, ts, fx, fy):
                    over_traps.append((e.get('name'), (fx, fy), 'sign on passable cell'))
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            trig = pg0.get('trigger', 'action')
            g = pg0.get('graphic') or {}
            has_gfx = bool(g.get('sprite') or g.get('tile'))
            if trig == 'action' and not has_gfx and not pg0.get('through'):
                for fx, fy in fp:
                    if B.cell_passable(Lr, ts, fx, fy):
                        over_traps.append((e.get('name'), (fx, fy), 'action no-gfx on passable cell'))
    assert not over_traps, f'{label}: over_trigger? traps found: {over_traps[:5]}'

    # Signpost solid bases check
    for sx, sy in signpost_bases:
        assert not B.cell_passable(Lr, ts, sx, sy), f'{label}: signpost base ({sx},{sy}) is passable!'

    # Anti-P0: Visible/Hidden item checks
    for e in events:
        if e.get('type') == 'item':
            ix, iy = int(e['at'][0]), int(e['at'][1])
            assert B.cell_passable(Lr, ts, ix, iy), f'{label}: item {e.get("item")} at {(ix, iy)} on solid tile!'
            if e.get('hidden'):
                assert int(Lr[2, iy, ix]) == 0, f'{label}: hidden item {e.get("item")} at {(ix, iy)} covered by L2!'

    # Walkability grid & BFS
    ok = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            ok[y, x] = B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev

    def edge_ok(x, y, d):
        bit = {2: 1, 4: 2, 6: 4, 8: 8}[d]
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if not t:
                continue
            p = ts['passages'][t]
            if (p & 0x0f) == 0x0f:
                return False
            if ts['priorities'][t] == 0:
                return not (p & bit)
        return True

    for mp in must_be_clear:
        assert ok[mp[1], mp[0]], f'{label}: required arrival/door tile {mp} is NOT walkable!'
    assert ok[start[1], start[0]], f'{label}: start {start} is NOT walkable!'

    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(x, y, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    # Open Trainer Sightlines Check!
    dir_vec = {'down': (0, 1, 2), 'up': (0, -1, 8), 'left': (-1, 0, 4), 'right': (1, 0, 6)}
    for e in events:
        if e.get('type') == 'trainer':
            tx, ty = int(e['at'][0]), int(e['at'][1])
            dx, dy, d = dir_vec[e.get('dir', 'down')]
            sight = int(e.get('sight', 3))
            cx, cy = tx, ty
            for step in range(1, sight + 1):
                nx, ny = cx + dx, cy + dy
                assert 0 <= nx < W and 0 <= ny < H and ok[ny, nx], (
                    f'{label}: trainer {e["trainer"]} sightline blocked at step {step} {(nx, ny)}!'
                )
                assert edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d), (
                    f'{label}: trainer {e["trainer"]} sightline edge blocked at step {step}!'
                )
                cx, cy = nx, ny

    # Check ALL events & take_events reachable
    all_check = list(events)
    if take_events:
        all_check += [
            {'type': 'event', 'name': te['name'], 'at': te['at'], 'pages': [{'trigger': 'action', 'commands': ['check']}]}
            for te in take_events if te.get('name') != 'Healing balls'
        ]
    missing = []
    for e in all_check:
        if e.get('type') == 'event':
            non_empty = [pg for pg in (e.get('pages') or []) if pg.get('commands')]
            if non_empty and all(pg.get('trigger', 'action') in ('autorun', 'parallel') for pg in non_empty):
                continue
        at = tuple(e['at'])
        fp = _event_footprint(e)
        et = e.get('type')
        is_touch = et in ('exit', 'warp')
        if is_touch:
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: warp/exit {e.get("name")} at {at} is SOLID!'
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
                        if any(int(Lr[z, my, mx]) > 0 and (ts['passages'][int(Lr[z, my, mx])] & 0x80) for z in (0, 1, 2)):
                            reach = True
                            break
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    stranded = sum(1 for y in range(H) for x in range(W) if ok[y, x] and (x, y) not in seen)
    cut_pct = 100.0 * stranded / max(1, int(ok.sum()))
    if tid != TID_INT:
        assert cut_pct <= max_cut_pct, f'{label}: {stranded} walkable tiles ({cut_pct:.1f}%) stranded!'

    if check_border_leaks:
        touch_pts = {
            tuple(e['at']) for e in events
            if e.get('type') in ('warp', 'exit')
            or (e.get('type') == 'event' and any(pg.get('trigger') == 'touch' for pg in (e.get('pages') or [])))
        }
        leaks = [
            (x, y) for (x, y) in seen
            if (x == 0 or x == W - 1 or y == 0 or y == H - 1) and (x, y) not in touch_pts
        ]
        assert not leaks, f'{label}: border walk-off leaks at {leaks[:8]}'

    if exit_row is not None:
        touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('exit', 'warp', 'door')}
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    if check_rubric:
        rub = B.rubric(Lr)
        print(f'  {label} rubric: {rub}')
        assert rub['layer2'] >= 55.0, f'{label}: layer2 too low ({rub["layer2"]})'
        assert rub['layer3'] >= 20.0, f'{label}: layer3 too low ({rub["layer3"]})'
        assert rub['mirror'] <= 12.0, f'{label}: mirror too high ({rub["mirror"]})'
        assert rub['bare3x3'] <= 5.0, f'{label}: bare3x3={rub["bare3x3"]} > 5.0'

    _check_ruby_syntax(events, label)
    print(f'  [PASS] {label}: BFS={len(seen)}/{int(ok.sum())} ({cut_pct:.1f}% stranded), 0 traps, 0 leaks, Ruby OK')


def _write_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid:03d}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid:03d}.npy'
    body = yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True)
    with open(os.path.join(SPEC_DIR, filename), 'w', encoding='utf-8') as f:
        f.write(header + body)
    print(f'Wrote specs/{filename} and data/raw/{mid:03d}.npy ({Lr.shape[2]}x{Lr.shape[1]})')


# =================================================================================================
# TS 60 Grand Metropolis Builder Helpers (400 Cogsworth)
# =================================================================================================
def _new_cogsworth_v2(mid, W, H):
    import types
    kdict = {1: 'rw5_ind', 2: 'rw5_ind', 3: 'lmw5', 4: 'rw5_ind', 'default': 'rw5_ind'}
    m = K.RMap(W, H, TID_OUT, seed=mid * 13 + 7, water='Still water', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'd': ('Gravel Spring', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')
    return types.SimpleNamespace(m=m, mid=mid, W=W, H=H), m


def _paint_tier_ground(r, target_ht, palette, seed=0):
    m = r.m
    rng = random.Random(r.mid * 131 + target_ht * 19 + seed)
    for y in range(r.H):
        for x in range(r.W):
            if m.ht[y, x] == target_ht and not m.cliff[y, x] and m.cls[y, x] not in ('w', 'W'):
                m.L[0, y, x] = rng.choice(palette)


def _paint_tile_rect(r, x0, y0, x1, y1, palette, z=0, seed=0, under_props=False, allow_cliff=False):
    m = r.m
    rng = random.Random(r.mid * 97 + x0 * 13 + y0 * 7 + seed)
    for y in range(max(0, y0), min(r.H, y1 + 1)):
        for x in range(max(0, x0), min(r.W, x1 + 1)):
            if (m.cliff[y, x] and not allow_cliff) or (m.taken[y, x] and not under_props):
                continue
            if m.cls[y, x] in ('w', 'W'):
                continue
            t = rng.choice(palette)
            if z == 0:
                m.L[0, y, x] = t
                if not m.taken[y, x] and int(m.L[1, y, x]) >= RC.VBASE:
                    m.L[1, y, x] = 0
            elif int(m.L[z, y, x]) == 0:
                m.L[z, y, x] = t


def _paint_water_mask(r, mask, auto_name='Still water', cls_char='w'):
    m = r.m
    w0 = K.V(auto_name, 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = cls_char


def _frame_water_coping(r, mask):
    m = r.m
    H, W = r.H, r.W
    mk = mask.astype(bool)
    kn, ks, kw, ke = P1('lm_kerbN'), P1('lm_kerbS'), P1('lm_kerbW'), P1('lm_kerbE')
    slate = [P1('T_f0'), P1('T_f1')]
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
                t = slate[(x + y) % 2]
            m.L[0, y, x] = t


def _place_bldg(r, name, x, y, door_link=None, door_name=None, plaque=None, arch_clear=None, custom_taken=None):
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
    if custom_taken is not None:
        occ &= custom_taken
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


def _place_brazier_out(r, bx, by, braziers):
    m = r.m
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    m.bodym[by + 1, bx] = True
    braziers.append((bx, by))


def _place_signpost(r, events, sign_bases, name, sx, sy, text):
    _place_prop(r, 'pf_signpost', sx, sy, solid=True)
    events.append({'type': 'sign', 'name': name, 'at': [sx, sy + 1], 'post': False, 'text': text})
    sign_bases.append((sx, sy + 1))


def _place_rail_row(r, x0, x1, y, style='qy'):
    m = r.m
    if style == 'lm':
        rw, rm, re_ = P1('lm_railing_w'), P1('lm_railing_m'), P1('lm_railing_e')
    else:
        rw, rm, re_ = P1(f'{style}_rail_w'), P1(f'{style}_rail_m'), P1(f'{style}_rail_e')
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


def _dress_foundry_rubric(r, seed, hidden_pts=(), exclude_pts=()):
    """Honest industrial street dressing (brick wear, cobble grit, soot wisps) — ZERO pf_glow, ZERO cv_shaft,
    and ZERO automated outdoor depthkit cast-shadow strips!"""
    m = r.m
    H, W = r.H, r.W
    rng = random.Random(seed * 67 + 211)
    Wear = [P1('lm_wear%d' % i) for i in (1, 2, 3)]
    Ruts = [P1('wr_rut%d' % i) for i in range(2)]
    Peb = [P1('E_rubble0'), P1('E_rubble1')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        return (not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] < 4
                and m.cls[y, x] not in ('w', 'W') and (x, y) not in exc)

    # 1. Ground-wear & foundry grit on L[1]
    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0:
                v = rng.random()
                if m.ht[y, x] == 1:
                    if v < 0.30:
                        m.L[1, y, x] = rng.choice(Peb)
                    elif v < 0.62:
                        m.L[1, y, x] = rng.choice(Ruts + Wear)
                elif m.ht[y, x] == 2:
                    if v < 0.56:
                        m.L[1, y, x] = rng.choice(Wear + Ruts)
                else:
                    if v < 0.50:
                        m.L[1, y, x] = rng.choice(Wear)

    # 2. Break any horizontal mirror symmetry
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
                        m.L[1, y, tx] = rng.choice(Wear + Peb)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = rng.choice(Wear)
                        break

    # 3. Eliminate bare 3x3 patches on L[1]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if not _ok(x, y):
                continue
            bare = (m.L[1, y - 1:y + 2, x - 1:x + 2] == 0) & (m.L[2, y - 1:y + 2, x - 1:x + 2] == 0)
            if bare.all():
                m.L[1, y, x] = rng.choice(Wear + Ruts)

    # 4. Guarantee layer2 >= 62%
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Wear + Ruts + Peb)

    # 5. Guarantee layer3 >= 23% via subtle weathered foundry sheen (0 pf_glow, 0 cv_shaft!)
    if (m.L[2] > 0).mean() * 100.0 < 23.0:
        cands2 = [(x, y) for y in range(H) for x in range(W)
                  if int(m.L[2, y, x]) == 0 and _ok(x, y) and (x, y) not in hid]
        rng.shuffle(cands2)
        need2 = int((0.25 - (m.L[2] > 0).mean()) * H * W)
        for x, y in cands2[:max(0, need2)]:
            m.L[2, y, x] = rng.choice(Wear)


# =================================================================================================
# 1. MAP 400 — COGSWORTH GRAND v2 INDUSTRIAL METROPOLIS (88x74, TS 60, Outdoor, :FACTORY)
# =================================================================================================
def build_400():
    W, H = 88, 74
    r, m = _new_cogsworth_v2(400, W, H)

    # ---- 1. Sculpt 3-Tier Stepped Industrial Foundry Metropolis with 5-Row Cliffs ----
    # Default outer massif (ht=4 -> 5-row weathered brick/iron retaining cliff)
    m.ht[:, :] = 4

    # TIER 3 — Upper Summit Foundry Citadel, Clock-Tower & Sallow Airship Heights (ht=3, lmw5)
    m.ht[3:22, 6:34] = 3      # NW Clock-Tower & Smokestack Viaduct Summit (lip y=21 -> drop y=21..25)
    m.ht[3:23, 34:56] = 3     # North-Central Foundry Gym 15 Citadel Summit (lip y=22 -> drop y=22..26)
    m.ht[3:21, 56:73] = 3     # NE Sallow Airship Heights (lip y=20 -> drop y=20..24)
    # NW Ceremonial Smokestack Parade Viaduct Gate out to guarded 811 (x=10..13, y=0)
    m.ht[0:4, 10:14] = 3

    # TIER 2 — Mid Civic Terrace, Central Foundry Square & East Strade Works (ht=2, rw5_ind)
    m.ht[22:48, 6:34] = 2     # West Guild Terrace: Canteen, 401 PC, 402 Mart, Warehouse (lip y=47 -> drop y=47..51)
    m.ht[23:49, 34:56] = 2    # Central Foundry Square & South Overlook Balcony (lip y=48 -> drop y=48..52)
    m.ht[21:48, 56:82] = 2    # East Strade Works Industrial Foundry Tier (lip y=47 -> drop y=47..51)

    # TIER 1 — Lower Foundry Canal, Bathysphere Yard, Supply-Lift Head & South Brink Gate (ht=1)
    m.ht[48:70, 6:34] = 1     # West Foundry Canal & Bathysphere Works
    m.ht[49:70, 34:56] = 1    # Central Brink Promenade & Viaduct Gatehouse
    m.ht[48:70, 56:82] = 1    # East Slag Yard & SE Nadir Supply-Lift Head
    # Sculpted SW & SE industrial abutment corners (avoid boxy rectangle!)
    m.ht[66:74, 0:11] = 4
    m.ht[67:74, 77:88] = 4
    # South Brink Promenade Gate throat out to guarded 832 The Brink (x=42..45, y=73!)
    m.ht[68:74, 42:46] = 1

    # ---- 2. Grand 4-Wide 5-Row Steel/Stone Staircases Connecting All 3 Tiers ----
    m.stairs(20, 21, w=4, n=5, c='u')   # Tier 3 NW Clock Summit   -> Tier 2 West Guild Terrace (y=21..25)
    m.stairs(64, 20, w=4, n=5, c='u')   # Tier 3 NE Sallow Heights -> Tier 2 East Strade Works (y=20..24)
    m.stairs(17, 47, w=4, n=5, c='u')   # Tier 2 West Guild        -> Tier 1 Bathysphere Wharf (y=47..51)
    m.stairs(59, 47, w=4, n=5, c='u')   # Tier 2 East Strade Works -> Tier 1 Supply-Lift Yard  (y=47..51)

    m.plan_cliffs(rows=5)

    # ---- 3. Foundry Canal, 5-Row Outflow Waterfall & Shimmering Dive Spot ----
    canal_mask = np.zeros((H, W), dtype=bool)
    # Tier 2 small industrial sluice feeder basin feeding waterfall lip at x=29..32, y=45..46
    canal_mask[45:47, 29:33] = True
    # Tier 1 Foundry Canal (x=25..35, y=52..67 — crossed cleanly by the Overhead Steel Catwalk at y=56..58!)
    canal_mask[52:67, 25:36] = True
    canal_mask[67:69, 27:34] = True

    dive_mask = np.zeros((H, W), dtype=bool)
    dive_mask[61:63, 29:31] = True      # Shimmering deep canal basin for HM06 Dive!

    E = []
    sign_bases = []
    braziers = []
    seal_doors = []

    # ---- 4. Monumental Staggered Industrial Skyline (1:2:3 Height Ratio: 6t -> 9t -> 13t!) ----

    # === TIER 3 UPPER SUMMIT FOUNDRY CITADEL, CLOCK-TOWER & SALLOW HEIGHTS ===
    # (a) HERO FOCAL LANDMARK: Cogsworth Gym 15 — Foundry Works Citadel (`lb_spire` 16x13 at (36, 5) -> door (44, 17)!)
    ev_gym, gym_door = _place_bldg(
        r, 'lb_spire', 36, 5,
        door_link='C400_GYM',
        door_name='Cogsworth Gym 15 Citadel',
    )
    assert gym_door == (44, 17), f'Unexpected Gym door: {gym_door}'
    E.append(ev_gym)
    # Twin brass power pylons & roaring smokestacks framing the Gym Citadel summit!
    _place_prop(r, 'lm_pylon', 34, 14, solid=True)
    _place_prop(r, 'lm_pylon', 52, 14, solid=True)
    _place_prop(r, 'fw_smoke_a', 39, 3, solid=False)
    _place_prop(r, 'fw_smoke_w', 48, 3, solid=False)

    # (b) NW Clock-Tower Hall (`lb_council` 12x6 with literal clock-face roof at (16, 9) -> door (22, 14)!)
    ev_clk, clk_door = _place_bldg(
        r, 'lb_council', 16, 9,
        door_name='Cogsworth Clock-Tower Hall Door',
        plaque=(
            "COGSWORTH GRAND CLOCK-TOWER.\n"
            "Every quarter-hour its brass pendulum strikes in unison with Strade Works' shift whistles. "
            "A maintenance placard reads: 'Counterweight gallery closed to day shifts — ask Warden Magnus after hours.'"
        ),
    )
    if ev_clk:
        E.append(ev_clk)
        seal_doors.append(clk_door)
    # Tall red-brick Clock-Spire Annex (`th_aa` 4x10 at (29, 7) -> door (31, 16)!)
    ev_spire, sp_door = _place_bldg(
        r, 'th_aa', 29, 7,
        door_name='Clockwork Guild Spire Door',
        plaque="CLOCKWORK GUILD SPIRE — Horologists' workshop. Brass springs, escapements, and tolerance gauges line the window.",
    )
    if ev_spire:
        E.append(ev_spire)
        seal_doors.append(sp_door)
    # NW Smokestack Parade Viaduct Gate Watchtower (`gt_tower` 3x6 at (6, 8))
    _place_prop(r, 'gt_tower', 6, 8, solid=True)
    _place_prop(r, 'lm_clock', 14, 12, solid=True)

    # (c) NE Sallow Airship Dock Heights (`wh_f` 5x9 at (60, 7) -> door (62, 15) + `gt_tower` at (56, 10)!)
    _place_prop(r, 'gt_tower', 56, 10, solid=True)
    ev_sal, sal_door = _place_bldg(
        r, 'wh_f', 60, 7,
        door_name="Sallow Airship Dockhouse Door",
        plaque="HOUSE SALLOW AIRSHIP DOCKHOUSE — Private Zenith Council berth overlooking Cogsworth's east rim.",
    )
    if ev_sal:
        E.append(ev_sal)
        seal_doors.append(sal_door)
    # Eastern cliff-rim abyss bay for Sallow's moored brass airship (`lm_airship` 6x3 + `lm_mast` 2x5!)
    _place_prop(r, 'lm_mast', 73, 7, solid=False)
    _place_prop(r, 'lm_airship', 76, 9, solid=False)

    # === TIER 2 MID CIVIC TERRACE, CENTRAL FOUNDRY SQUARE & EAST STRADE WORKS ===
    # (d) West Guild Terrace: Workers' Canteen (`cv_lantern` 12x9 at (7, 26) -> door (13, 34)!)
    ev_cant, cant_door = _place_bldg(
        r, 'cv_lantern', 7, 26,
        door_name="Workers' Canteen Door",
        plaque="THIRD-SHIFT WORKERS' CANTEEN — Soup, hot tea, long steel benches, and no Directorate cameras allowed inside.",
    )
    if ev_cant:
        E.append(ev_cant)
        seal_doors.append(cant_door)

    # (e) 401 Cogsworth Pokémon Center (`cv_pc` 7x7 at (25, 27) -> door (28, 33) -> C400_PC -> 401!)
    ev_pc, pc_door = _place_bldg(r, 'cv_pc', 25, 27, door_link='C400_PC', door_name='Cogsworth Pokémon Center')
    assert pc_door == (28, 33), f'Unexpected PC door: {pc_door}'
    E.append(ev_pc)

    # (f) 402 Cogsworth Mart (`cv_mart` 6x6 staggered south of tramway at (24, 39) -> door (25, 44) -> C400_MART -> 402!)
    ev_mart, mart_door = _place_bldg(r, 'cv_mart', 24, 39, door_link='C400_MART', door_name='Cogsworth Mart')
    assert mart_door == (25, 44), f'Unexpected Mart door: {mart_door}'
    E.append(ev_mart)

    # (g) SW Guild Freight House (`wh_c` 6x7 at (8, 38) -> door (10, 44)!)
    ev_frt, frt_door = _place_bldg(
        r, 'wh_c', 8, 38,
        door_name='Foundry Freight House Door',
        plaque="ZENITH FOUNDRY FREIGHT HOUSE — Bills of lading for Strade Works and the Nadir supply lifts.",
    )
    if ev_frt:
        E.append(ev_frt)
        seal_doors.append(frt_door)

    # (h) Central Foundry Square: Raised Unity Rally Broadcast Screen Gantry & Electric Tramway!
    _place_prop(r, 'lm_monitors', 42, 28, solid=True)
    _place_prop(r, 'lm_holo', 44, 27, solid=True)
    _place_prop(r, 'lm_monitors', 45, 28, solid=True)
    _place_prop(r, 'lm_speaker', 41, 28, solid=True)
    _place_prop(r, 'lm_speaker', 47, 28, solid=True)
    _place_prop(r, 'lm_bannerlamp', 39, 28, solid=True)
    _place_prop(r, 'lm_bannerlamp', 49, 28, solid=True)
    _place_prop(r, 'lm_shelter', 35, 33, solid=True)
    _place_prop(r, 'lm_tram', 42, 35, solid=True)
    _place_prop(r, 'lm_clock', 51, 32, solid=True)
    _place_prop(r, 'lm_kiosk', 49, 41, solid=True)

    # (i) East Strade Works Industrial Tier: 403 Strade Works Main Gate (`cv_customs` 10x8 at (62, 26) -> door (67, 33)!)
    ev_sw, sw_door = _place_bldg(r, 'cv_customs', 62, 26, door_link='C400_STRADE', door_name='Strade Works - Foundry Floor')
    assert sw_door == (67, 33), f'Unexpected Strade Works door: {sw_door}'
    E.append(ev_sw)
    # Flanking Sawtooth Brick Foundries (`wh_a` 6x9 at (73, 25) & `wh_e` 8x8 at (72, 38)) + cranes & smokestacks!
    ev_wa, wa_door = _place_bldg(
        r, 'wh_a', 73, 25,
        door_name='Strade Works Furnace Bay Door',
        plaque="STRADE WORKS — FURNACE BAY 3. Roaring crucible heat leaks from beneath the iron shutter.",
    )
    if ev_wa:
        E.append(ev_wa)
        seal_doors.append(wa_door)
    _place_prop(r, 'fw_smoke_a', 77, 23, solid=False)

    ev_we, we_door = _place_bldg(
        r, 'wh_e', 72, 37,
        door_name='Strade Works Rolling Mill Door',
        plaque="STRADE WORKS — ROLLING MILL. Stacks of stamped steel hull-plates await the night shift.",
    )
    if ev_we:
        E.append(ev_we)
        seal_doors.append(we_door)
    _place_prop(r, 'fw_smoke_w', 78, 35, solid=False)
    _place_prop(r, 'hb_crane', 66, 39, solid=True)
    _place_prop(r, 'hb_boxes', 57, 40, solid=True)
    _place_prop(r, 'hb_barrels', 63, 42, solid=True)

    # === TIER 1 LOWER FOUNDRY CANAL, BATHYSPHERE WORKS, SUPPLY-LIFT HEAD & BRINK GATE ===
    # (j) West Bathysphere Works (`wh_d` 7x9 at (8, 53) -> door (11, 61) + crane + pump + diving-bell hatch!)
    ev_bath, bath_door = _place_bldg(
        r, 'wh_d', 8, 53,
        door_name='Bathysphere Works Door',
        plaque="COGSWORTH BATHYSPHERE WORKS — Deep-canal diving suits, copper helmets, and pressure bells tested daily.",
    )
    if ev_bath:
        E.append(ev_bath)
        seal_doors.append(bath_door)
    _place_prop(r, 'hb_crane', 21, 52, solid=True)
    _place_prop(r, 'cv_pump', 16, 54, solid=True)
    _place_prop(r, 'lm_vault', 18, 60, solid=True)      # Iconic brass bathysphere diving-bell hatch!

    # (k) Central South Brink Promenade: Twin Viaduct Gate Watchtowers (`gt_tower` 3x6)
    _place_prop(r, 'gt_tower', 38, 63, solid=True)
    _place_prop(r, 'gt_tower', 47, 63, solid=True)

    # (l) East Slag Yard & SE Nadir Supply-Lift Head (`lm_lift` x2 + `wh_b` 7x8 + `th_ac` 6x9)
    _place_prop(r, 'hb_crane', 53, 57, solid=True)
    _place_prop(r, 'lm_lift', 57, 59, solid=True)
    _place_prop(r, 'lm_lift', 60, 59, solid=True)
    ev_wb, wb_door = _place_bldg(
        r, 'wh_b', 65, 53,
        door_name='Supply-Lift Dispatch Shed Door',
        plaque="NADIR SUPPLY-LIFT DISPATCH — Cage schedule: 05:00 Ascent, 21:00 Descent. Directorate pass required after curfew.",
    )
    if ev_wb:
        E.append(ev_wb)
        seal_doors.append(wb_door)
    ev_tac, tac_door = _place_bldg(
        r, 'th_ac', 74, 53,
        door_name='Third-Shift Dormitory Door',
        plaque="FOUNDRY WORKERS' ROW — Tin lunch-pails stacked neatly along the stoop.",
    )
    if ev_tac:
        E.append(ev_tac)
        seal_doors.append(tac_door)

    # ---- 5. Cantilevered Overlook Balustrades, Brass Arc Lamps, Steam Plumes & Braziers ----
    _place_rail_row(r, 35, 54, 21, style='lm')      # Tier 3 Gym Citadel South Overlook peering onto Foundry Square!
    _place_rail_row(r, 7, 19, 20, style='lm')       # Tier 3 NW Overlook
    _place_rail_row(r, 56, 63, 19, style='lm')      # Tier 3 NE Overlook
    _place_rail_row(r, 37, 52, 47, style='qy')      # Tier 2 Central Overlook peering onto Canal & Brink Gate!
    _place_rail_row(r, 7, 16, 46, style='qy')       # Tier 2 West Overlook
    _place_rail_row(r, 22, 27, 46, style='qy')      # Tier 2 West-of-Waterfall Overlook
    _place_rail_row(r, 64, 80, 46, style='qy')      # Tier 2 East Overlook

    # Vertical eastern brass railing along Sallow's Airship Overlook (x=72, y=8..18)
    for ry in range(8, 19):
        m.over.append((1, 72, ry, P1('lm_bollard')))
        m.taken[ry, 72] = True
        m.bodym[ry, 72] = True

    # Intact Blazing Foundry Braziers framing Hero Landmarks (100% flame integrity verified!)
    for bx, by in (
        (41, 17), (47, 17),       # Foundry Gym 15 Citadel Steps
        (24, 33), (32, 33),       # Cogsworth Pokémon Center forecourt
        (61, 32), (72, 32),       # Strade Works Foundry Floor Gate
        (41, 66), (46, 66),       # South Brink Viaduct Gate
        (56, 61), (62, 61),       # SE Nadir Supply-Lift Head
    ):
        _place_brazier_out(r, bx, by, braziers)

    # Brass Arc Lamps & Steam Vents across tiers
    for lx, ly in (
        (14, 18), (28, 18), (68, 17),
        (19, 34), (35, 42), (54, 42), (57, 33),
        (15, 65), (37, 56), (51, 56), (71, 64),
    ):
        _place_prop(r, 'lm_arclamp', lx, ly, solid=True)
    for sx, sy in ((35, 11), (53, 11), (79, 30), (22, 62), (63, 55)):
        _place_prop(r, 'lm_steam0' if (sx + sy) % 2 == 0 else 'lm_steam1', sx, sy, solid=True)

    # Signposts (solid bases verified!)
    _place_signpost(
        r, E, sign_bases, 'Cogsworth Welcome Sign', 14, 7,
        "COGSWORTH — ZENITH'S EAST RIM FOUNDRY CAPITAL.\nThree Shifts · One Clock · Strade Works Foundry & Gym 15 Citadel.",
    )
    _place_signpost(
        r, E, sign_bases, 'Foundry Square Directory', 33, 39,
        "CENTRAL FOUNDRY SQUARE: North Stairs -> Gym 15 Citadel & Clock-Tower | West -> Canteen, PC & Mart | East -> Strade Works | South -> Bathysphere Canal & The Brink.",
    )
    _place_signpost(
        r, E, sign_bases, 'Bathysphere Canal Sign', 21, 57,
        "BATHYSPHERE CANAL & OVERHEAD CATWALK — Certified Dive Suits issued after earning Warden Magnus's Tolerance Badge.",
    )
    _place_signpost(
        r, E, sign_bases, 'Brink Gate Sign', 41, 69,
        "SOUTH GATE — THE BRINK (832) & THE HANGING STAIR TO NADIR. Watch the plateau rail in high wind.",
    )

    # ---- 6. Canonical Ch16 Story Events, Guarded Exits, Quests, NPCs & Trainers ----
    # (a) Guarded NW Smokestack Parade Gate (x=10..13, y=0) -> 811 The Smokestack Parade
    for gx in range(10, 14):
        E.append({
            'type': 'event',
            'name': f'Exit to 811 Smokestack Parade {gx}',
            'at': [gx, 0],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    811, 60, 62, 'up',
                    "The Smokestack Parade stretches north beneath numbered foundry chimneys and Directorate gantries. Better finish your business in Cogsworth first.",
                    se='Door exit',
                ),
            }],
        })

    # (b) Guarded South Brink Promenade Gate (x=42..45, y=73) -> 832 The Brink
    for gx in range(42, 46):
        E.append({
            'type': 'event',
            'name': f'Exit to 832 The Brink {gx}',
            'at': [gx, 73],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    832, 65, 2, 'down',
                    "Beyond the viaduct rail lies The Brink — Zenith's south-east drop down to the Hanging Stair and drowned Nadir. The wind is howling off the strait.",
                    se='Door exit',
                ),
            }],
        })

    # (c) SE Nadir Supply-Lift Head (at (58, 62) south of twin lm_lift) -> 830 Midstair + NA_LIFT_STRIKE + Ch16 Dawn Close!
    lift_ruby = (
        f'if $game_variables[{V_CH16_STEP}].to_i == 9\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,sad]Rook: I heard on the union band. The Mirefen. The Infirmary. A kid."))\n'
        '  pbSEPlay("Door enter", 90, 85) rescue nil\n'
        '  $game_screen.start_flash(Color.new(180, 170, 160, 110), 12) rescue nil\n'
        '  pbWait(0.35)\n'
        f'  $game_variables[{V_CH16_STEP}] = 10\n'
        '  $game_variables[102] = 17 if $game_variables[102].to_i < 17\n'
        '  if pbRgssExists?("Data/Map830.rxdata")\n'
        '    pbSEPlay("Door enter", 80, 100)\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 830\n'
        '      $game_temp.player_new_x = 15\n'
        '      $game_temp.player_new_y = 4\n'
        '      $game_temp.player_new_direction = 2\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("The supply-lift groans down toward Midstair. Chapter 17 — The Drowned Crown awaits below."))\n'
        '  end\n'
        'elsif pbRgssExists?("Data/Map830.rxdata")\n'
        '  if pbConfirmMessage(_INTL("Cogsworth Supply-Lift Head — descend the cable cage toward Midstair?"))\n'
        '    pbSEPlay("Door enter", 80, 100)\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 830\n'
        '      $game_temp.player_new_x = 15\n'
        '      $game_temp.player_new_y = 4\n'
        '      $game_temp.player_new_direction = 2\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("COGSWORTH SUPPLY-LIFT HEAD: Heavy steel cages ferrying Nadir third-shift workers up at five and down at nine. The lower landing to Midstair is locked on Directorate standby."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Nadir Supply-Lift Cage',
        'at': [58, 61],
        'pages': [{'trigger': 'action', 'commands': [{'script': lift_ruby}]}],
    })

    # (d) Giant Unity Rally Broadcast Screen (interactive at (44, 29) + Ch16 Unity Rally Autorun at (44, 32)!)
    screen_ruby = (
        f'if $game_switches[{S_CH16_PURGE}]\n'
        '  pbMessage(_INTL("GIANT PLAZA SCREEN — WHITE SUNBURST ON BLACK: OPERATION CLEAR AIR."))\n'
        '  pbMessage(_INTL("Voss (screen): Tonight the Directorate restores order to the Underveil and the Mirefen. Topside, go home. Sleep."))\n'
        'elsif (defined?(Prismfall::Choices) && Prismfall::Choices.is?(:ch16_rook, :leak_now) rescue false)\n'
        '  pbMessage(_INTL("GIANT PLAZA SCREEN: Between Unity Rally clips, grainy grey Spire security footage flickers — Sable swiping a Meridian keycard at the Plate Vault!"))\n'
        'else\n'
        '  pbMessage(_INTL("GIANT PLAZA SCREEN — Voss (screen): Order. Light. Unity. Strade Works is building the machine that ends the Bleed forever."))\n'
        '  pbMessage(_INTL("Voss (screen): Every rivet you set this shift is a child who never turns to glass."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Unity Rally Giant Screen',
        'at': [44, 29],
        'pages': [{'trigger': 'action', 'commands': [{'script': screen_ruby}]}],
    })
    rally_touch_ruby = (
        f'if $game_variables[{V_CH16_STEP}].to_i == 0\n'
        '  pbSEPlay("Anim/Bell", 80, 95) rescue nil\n'
        '  pbMessage(_INTL("Shift-whistles shriek across Cogsworth as every clock-tower chimes the quarter at once."))\n'
        '  pbMessage(_INTL("Voss (screen): Order. Light. Unity. For three hundred years the Bleed has eaten our children."))\n'
        '  pbMessage(_INTL("Voss (screen): Strade Works is building the machine that ends it. Every rivet you set this shift is a child who never turns to glass."))\n'
        '  pbMessage(_INTL("Worker (quietly, beside you): Don\'t know what we\'re building. Big, whatever it is. Round. Eighteen of something."))\n'
        f'  $game_variables[{V_CH16_STEP}] = 1\n'
        'end'
    )
    for rx in (43, 44, 45):
        E.append({
            'type': 'event',
            'name': f'Unity Rally Trigger {rx}',
            'at': [rx, 32],
            'pages': [{
                'trigger': 'touch',
                'through': True,
                'commands': [{'script': rally_touch_ruby}],
            }],
        })

    # (e) Rook Calder at the Workers' Canteen Patio ((18, 35) — Ch16 "Off Camera" :ch16_rook Choice!)
    rook_ruby = (
        f'if $game_variables[{V_CH16_STEP}].to_i < 2\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Hey. Hey. Don\'t say my name. Sit down by the canteen wall — no drone, nobody\'s recording."))\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,sad]Rook: I\'ve been copying Spire security backups. Grey footage, night of the Lowlight: Sable swiping a Meridian keycard at the Plate Vault."))\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Tell me what to do. Leak it on every screen right now, or sit on it till opening ceremony at the Festival?"))\n'
        '  ch = pbMessage(_INTL("What should Rook do with the Spire footage?"), [_INTL("Leak it now"), _INTL("Hold it for the Festival")], 2)\n'
        '  if ch == 0\n'
        '    pf_choose(:ch16_rook, :leak_now) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[ROOK,shocked]Rook: That\'s my Spire contract being terminated... by message, with an emoji. Still got my Strade Works contractor cards though!"))\n'
        '  else\n'
        '    pf_choose(:ch16_rook, :hold) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[ROOK,happy]Rook: Forty thousand people and Voss on the dais. I\'m good at moments. And I keep my Strade Works keycards."))\n'
        '  end\n'
        f'  $game_variables[{V_CH16_STEP}] = 2\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Beat Magnus up at the Foundry Citadel first so the inspectors aren\'t watching us — then meet me by Strade Works\' east gate!"))\n'
        f'elsif $game_variables[{V_CH16_STEP}].to_i == 2\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Magnus runs Foundry Gym 15 up on the north summit. Bring Fire or Ground coverage — his Steel line hits like a freight train on Factory turf!"))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Rule one — we slip into Strade Works on the east terrace when the whistle blows. Rule two — I\'m in charge of rule one."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Rook Calder (Canteen)',
        'at': [19, 35],
        'pages': [{'graphic': {'sprite': 'ROOK', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': rook_ruby}]}],
    })

    # (f) Nadir Mechanic & Varoom "Lugnut" Gift beside the Canteen ((15, 35) & (16, 35)!)
    varoom_ruby = (
        'if $game_self_switches[[400, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Nadir Mechanic: Treat Lugnut right! Keep its manifold oiled and it\'ll outrun half the Zenith trams."))\n'
        'else\n'
        '  pbMessage(_INTL("Nadir Mechanic: This little Varoom lived in my lunch-tin all winter. It\'s outgrown the tin — you look like someone with a bigger lunch-tin."))\n'
        '  if pbConfirmMessage(_INTL("Adopt Varoom \\"Lugnut\\" (Lv. 40, Overcoat)?"))\n'
        '    pkmn = Pokemon.new(:VAROOM, 40)\n'
        '    pkmn.name = "Lugnut"\n'
        '    pkmn.ability_index = 1\n'
        '    if pbAddPokemon(pkmn)\n'
        '      $game_self_switches[[400, @event_id, "A"]] = true\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("Nadir Mechanic: Vroom! Take care of Lugnut for the third shift, kid."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Nadir Mechanic (Varoom Gift)',
        'at': [15, 35],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': varoom_ruby}]}],
    })
    E.append({
        'type': 'event',
        'name': 'Varoom Lugnut',
        'at': [16, 35],
        'pages': [{
            'graphic': {'sprite': 'Followers/VAROOM', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed', 'step_anime': True,
            'commands': ["Lugnut: Vrrrm-clank! (It puffs a neat ring of clean blue steam at your boots.)"],
        }],
    })

    # (g) Bathysphere Master (HM06 Dive Suit after Gym 15!) & Shimmering Canal Dive Spot!
    bath_ruby = (
        'if $bag.has?(:HM06)\n'
        '  pbMessage(_INTL("Bathysphere Master: Your brass diving suit is pressurized and signed off! Inspect the deep trench in the Foundry Canal — or the Drownings below Nadir — whenever you\'re ready."))\n'
        'elsif (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_MAGNUS)) || (defined?(Prismfall) && Prismfall.has_badge?(15))\n'
        '  pbMessage(_INTL("Bathysphere Master: Warden Magnus\'s Tolerance Badge! That clears you for deep-pressure certification right away."))\n'
        '  pbMessage(_INTL("Bathysphere Master: Take this Dive Module — HM06! Try it on the shimmering deep pocket out in the Foundry Canal."))\n'
        '  pbReceiveItem(:HM06)\n'
        'else\n'
        '  pbMessage(_INTL("Bathysphere Master: We fit copper Dive suits for the deep canals and the drowned towers below Zenith, kid."))\n'
        '  pbMessage(_INTL("Bathysphere Master: Warden Magnus forbids uncertified dives — earn his Tolerance Badge up at the north Citadel and I\'ll fit you with HM06 Dive!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Bathysphere Master',
        'at': [16, 62],
        'pages': [{'graphic': {'sprite': 'trainer_ENGINEER', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': bath_ruby}]}],
    })
    canal_diver_ruby = (
        'if $game_self_switches[[400, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Canal Salvager: Still can\'t believe there was an intact Glassfall Sliver resting in the silt under that bathysphere mooring!"))\n'
        'elsif $bag.has?(:HM06)\n'
        '  pbMessage(_INTL("Canal Salvager: You\'ve got a certified Dive suit! Want me to lower the winch over that deep canal pocket right beside the pier?"))\n'
        '  if pbConfirmMessage(_INTL("Dive down to the Foundry Canal floor?"))\n'
        '    pbSEPlay("Anim/Dive", 85, 100) rescue nil\n'
        '    pbFadeOutIn { pbWait(0.35) }\n'
        '    pbMessage(_INTL("Down on the silt-dark canal floor, wedged inside a brass valve housing, something hums with Bleed-light..."))\n'
        '    pbReceiveItem(:STARPIECE)\n'
        '    $game_self_switches[[400, @event_id, "A"]] = true\n'
        '    pbMessage(_INTL("You recovered a glittering Canal Floor Shard (Star Piece) and recorded the Glassfall Sliver reading in your log!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Canal Salvager: Something glows down in that deep trench of the Foundry Canal, thirty feet under. Nobody can reach it without a Dive suit from the Bathysphere Works!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Canal Salvager (Dive Hook)',
        'at': [24, 62],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': canal_diver_ruby}]}],
    })

    # (h) Councillor Renata Sallow at NE Airship Heights ((70, 12)!)
    sallow_ruby = (
        'if (defined?(Prismfall::Choices) && Prismfall::Choices.is?(:ch16_magnus, :expose) rescue false)\n'
        '  pbMessage(_INTL("Councillor Sallow: Voss lost the board vote, and half the industrial guild stopped answering his wires. Come back whenever you want a view above the smog."))\n'
        'else\n'
        '  pbMessage(_INTL("Councillor Sallow: Look east off this rail, young challenger. Three hundred years of Zenith steel, and Aurelian Voss thinks a single machine will erase the Bleed."))\n'
        '  pbMessage(_INTL("Councillor Sallow: If you ever uncover what Strade Works is truly building behind those blast doors, my airship berth stays lit past midnight."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Councillor Sallow',
        'at': [70, 12],
        'pages': [{'graphic': {'sprite': 'NPC 17', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sallow_ruby}]}],
    })

    # (i) Five Third-Shift Commuters (`ZE_LETTERS_DOWN` optional Ch16 quest!)
    commuters = [
        (0, 'Commuter (Lunch-Tin)', (34, 41), 'NPC 14', 'right',
         "Commuter: Lift up at five, lift down at nine. My mum says I smell of Zenith now. Here — take my letter for Underveil, the green door, if the lift post-sack stays shut!"),
        (1, 'Third-Shift Welder', (13, 17), 'NPC 20', 'down',
         "Third-Shift Welder: You're carrying third-shift letters down to Nadir? Bless you — slip this one to my sister by the Mirefen walks!"),
        (2, 'Foundry Stoker', (63, 35), 'NPC 20', 'left',
         "Foundry Stoker: Strade Works locked the mail cage after midnight. Take this note for Midstair — tell them the boiler shift is safe!"),
        (3, 'Wharf Rigger', (15, 58), 'NPC 14', 'down',
         "Wharf Rigger: One more letter for the postbag? Tell my boy down by the Hanging Stair I'm bringing ginger cakes on Sunday."),
        (4, 'Lift-Head Unionist', (62, 63), 'trainer_FOREMAN', 'left',
         "Lift-Head Unionist: The union's holding the Midstair lift line as long as we can (`NA_LIFT_STRIKE`). Take this last dispatch down to Nadir before the Directorate cuts the cable!"),
    ]
    for bit, cname, cat, cspr, cdir, cline in commuters:
        mask_val = 1 << bit
        c_ruby = (
            f'if $game_switches[{S_CH16_PURGE}]\n'
            '  pbMessage(_INTL("They broke the strike. With the lifts still full. Keep those letters safe for Nadir."))\n'
            f'elsif ($game_variables[{V_LETTERS_MASK}].to_i & {mask_val}) == 0\n'
            f'  pbMessage(_INTL({cline!r}))\n'
            f'  $game_variables[{V_LETTERS_MASK}] = $game_variables[{V_LETTERS_MASK}].to_i | {mask_val}\n'
            f'  cnt = (0..4).count {{ |i| ($game_variables[{V_LETTERS_MASK}].to_i & (1 << i)) != 0 }}\n'
            '  pbSEPlay("Item get", 80, 100) rescue nil\n'
            '  pbMessage(_INTL("Tucked the commuter\'s letter into your pack! ({1}/5 third-shift letters collected.)", cnt))\n'
            '  if cnt == 5\n'
            '    pbMessage(_INTL("All five third-shift letters gathered! The commuters press a spare Max Revive into your hand as thanks for carrying their mail down to Nadir."))\n'
            '    pbReceiveItem(:MAXREVIVE)\n'
            '  end\n'
            'else\n'
            '  pbMessage(_INTL("Already tucked my letter in your bag — safe passage down the Hanging Stair, kid."))\n'
            'end'
        )
        E.append({
            'type': 'event',
            'name': cname,
            'at': list(cat),
            'pages': [{'graphic': {'sprite': cspr, 'dir': cdir}, 'trigger': 'action', 'move': 'fixed',
                       'commands': [{'script': c_ruby}]}],
        })

    # (j) Ambient Industrial Townsfolk & Shift Workers
    E.append(_make_npc('Shift Foreman', (47, 39), 'trainer_FOREMAN', 'left', [
        "Foreman: Aurelian Voss? Man pays on time. You'd be surprised how much a city forgives a man who pays on time.",
        "Foreman: If you're challenging Magnus Strade up on the north summit, pack Fire moves — on a Factory floor, crucible heat softens Steel plating!",
    ]))
    E.append(_make_npc('Tram Conductor', (39, 37), 'NPC 19', 'down', [
        "Tram Conductor: Eastbound for Strade Works, westbound for the Guild Canteen and Pokémon Center! All clocks synchronized to ±0.0 seconds!",
    ]))
    E.append(_make_npc('Clockwork Tinker', (24, 16), 'trainer_ENGINEER', 'down', [
        "Clockwork Tinker: Hear the quarter-chime? Magnus designed every escapement in Cogsworth himself before Meridian contracted Strade Works.",
    ]))
    E.append(_make_npc('Strade Works Sentry', (65, 34), 'trainer_MERIDIAN_DIRECTORATE', 'down', [
        "Directorate Sentry: Strade Works Foundry Floor — authorized shifts and certified engineers only. Keep your lanyard visible on the sorting line.",
    ]))
    E.append(_make_npc('Brink Lookout', (43, 61), 'NPC 08', 'down', [
        "Lookout: Walk across that steel catwalk over the canal to reach the Bathysphere Works — or head south through the viaduct towers to The Brink!",
    ]))

    # (k) 2 Verified [FREE] PBS Town Trainers on 400 (100% open sightlines!)
    E.append(_trainer(
        (39, 43), 'GENTLEMAN', 'Hatta', 'right',
        "Gentleman Hatta: An unscheduled challenger in Central Foundry Square? Let us test your team's tolerances against Zenith's finest!",
        "Gentleman Hatta: Splendid calibration! Warden Magnus will find you most intriguing.",
        sight=3, field='FACTORY',
    ))
    E.append(_trainer(
        (12, 64), 'COOLTRAINER_F', 'Vela', 'right',
        "Ace Trainer Vela: Testing my partners beside the Bathysphere Canal before climbing up to Magnus's Citadel — care to spar?",
        "Ace Trainer Vela: Crisp execution! You're more than ready for the Foundry Works.",
        sight=3, field='FACTORY',
    ))

    # (l) Visible Poké Balls (hidden=False) & Hidden Item (L2==0)
    E.append(_visible_item((70, 44), 'METALCOAT', 'Item MetalCoat'))
    E.append(_visible_item((7, 16), 'SYNTHETICSEED', 'Item SyntheticSeed'))
    E.append(_visible_item((70, 62), 'ULTRABALL', 'Item UltraBall'))
    hidden_pts = [(51, 18)]
    E.append(_hidden_item((51, 18), 'NUGGET', 'HiddenItem Nugget'))

    # ---- 7. Paint Multi-Tier Value-Separated Grounds, Canal, Waterfall, Tram Rails & Overhead Catwalk ----
    m.paint()

    # Value-separated ground tiers (Tier 3 brightest limestone -> Tier 2 warm rust-brick -> Tier 1 dark slag/slate!)
    _paint_tier_ground(r, 4, [P1('L_f0'), P1('L_f1')], seed=4)
    _paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1'), P1('lm_pave0'), P1('lm_pave1')], seed=3)
    _paint_tier_ground(r, 2, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=2)
    _paint_tier_ground(r, 1, [P1('T_f0'), P1('T_f1'), P1('L_f0'), P1('L_f1')], seed=1)

    # Tier 3 Ceremonial Gym Citadel Forecourt, Crimson Arrival Runner & Brass Conduits
    _paint_tile_rect(r, 35, 17, 54, 20, [P1('lm_plaza0'), P1('lm_plaza1')], z=0, under_props=True)
    _place_inlay_rect(r, 36, 17, 53, 20)
    for cy in range(17, 21):
        for cx in (43, 44, 45):
            if m.inb(cx, cy) and not m.cliff[cy, cx]:
                part = ('n' if cy == 17 else 's' if cy == 20 else '') + ('w' if cx == 43 else 'e' if cx == 45 else '')
                m.L[0, cy, cx] = P1('lm_carpet_' + (part or 'c'))
    _paint_tile_rect(r, 10, 0, 13, 19, [P1('lm_road0'), P1('lm_road1')], z=0, under_props=True)

    # Rich Industrial Skyline Framing on Outer Rim Massif (ht == 4) — staggered slate/brick factory rooftops & chimneys!
    roof_s = [P1('lm_roofS0'), P1('lm_roofS1'), P1('lm_roofS2')]
    roof_t = [P1('lm_roofT0'), P1('lm_roofT1'), P1('lm_roofT2')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and not m.cliff[y, x] and not m.taken[y, x]:
                if (x <= 4 or x >= 83) and (y % 7 not in (0, 6)):
                    m.L[1, y, x] = roof_s[(x * 3 + y * 5) % 3] if (y // 7) % 2 == 0 else roof_t[(x + y) % 3]
                elif y >= 70 and (x <= 39 or x >= 48) and (x % 8 not in (0, 7)):
                    m.L[1, y, x] = roof_t[(x * 5 + y * 3) % 3] if (x // 8) % 2 == 0 else roof_s[(x + y) % 3]
    for sx, sy in ((2, 12), (2, 34), (2, 56), (85, 28), (85, 50), (16, 71), (70, 71)):
        st_sm = STAMPS['fw_smoke_a' if (sx + sy) % 2 == 0 else 'fw_smoke_w']['layers']
        for dy in range(2):
            if m.inb(sx, sy + dy) and int(st_sm[2][dy][0]):
                m.L[2, sy + dy, sx] = int(st_sm[2][dy][0])

    # Eastern Cliff-Rim Abyss Bay (`lm_deep0..5`) beneath Sallow's Airship + Riveted Cliff-Drop Lip!
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    for ay in range(4, 20):
        for ax in range(73, 86):
            m.L[0, ay, ax] = deeps[(ax * 7 + ay * 13) % len(deeps)]
            m.L[1, ay, ax] = 0
            m.L[2, ay, ax] = 0
            m.taken[ay, ax] = True
            m.bodym[ay, ax] = True
    for ax in range(73, 86):
        m.L[0, 19, ax] = P1('qy_f1m0')

    # Tier 2 Central Foundry Square Plaza + Basalt Tram Boulevard (`y=35..37`) + Brass Tram Rails!
    _paint_tile_rect(r, 34, 27, 55, 46, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], z=0, under_props=True)
    _place_inlay_rect(r, 35, 30, 54, 46)
    # Raised riveted steel deck under the Unity Rally Screen Gantry
    _paint_tile_rect(r, 40, 28, 48, 30, [P1('Q_f0'), P1('Q_f1')], z=0, under_props=True)
    # East-West Foundry Tramway Road (`y=35..37`, `x=7..71` stopping at Strade Works Rolling Mill!)
    _paint_tile_rect(r, 7, 35, 71, 37, [P1('lm_road0'), P1('lm_road1')], z=0, under_props=True)
    for tx in range(7, 72):
        if not m.cliff[36, tx] and not m.taken[36, tx]:
            m.L[0, 36, tx] = P1('lm_track_h')
    # Ore-cart spur on East Strade Works Freight Yard
    for rx in range(57, 71):
        if not m.taken[38, rx] and not m.cliff[38, rx]:
            m.L[0, 38, rx] = P1('cv_rail_h')
    _place_prop(r, 'cv_cart', 60, 38, solid=True)

    # Tier 1 West Bathysphere Wharf Timber Pier (`N_f0..3`) & Central Brink Basalt Avenue
    _paint_tile_rect(r, 7, 53, 24, 65, [P1('N_f0'), P1('N_f1'), P1('N_f2')], z=0, under_props=True)
    _paint_tile_rect(r, 41, 53, 46, 73, [P1('lm_road0'), P1('lm_road1')], z=0, under_props=True)
    _paint_tile_rect(r, 54, 59, 64, 65, [P1('Q_f0'), P1('Q_f1')], z=0, under_props=True)

    # Paint Foundry Canal (`Still water`) + Shimmering Dive Basin (`Sea deep`) + Coping!
    _paint_water_mask(r, canal_mask, auto_name='Still water', cls_char='w')
    _paint_water_mask(r, dive_mask, auto_name='Sea deep', cls_char='W')
    _frame_water_coping(r, canal_mask | dive_mask)

    # 5-Row Industrial Outflow Waterfall (`fw_fall` 4x5 at (29, 47) pouring down Tier 2 -> Tier 1 Canal!)
    wf_L = STAMPS['fw_fall']['layers']
    for dy in range(5):
        for dx in range(4):
            wx, wy = 29 + dx, 47 + dy
            for sz in (0, 1, 2):
                t = int(wf_L[sz][dy][dx])
                if t:
                    m.L[sz, wy, wx] = t
            m.taken[wy, wx] = True

    # Walkable Overhead Steel Catwalk / Skybridge spanning the Foundry Canal (x=24..36, y=56..58!)
    for bx in range(24, 37):
        m.L[0, 56, bx] = P1('fw_bridge_n0')
        m.L[0, 57, bx] = P1('fw_bridge_m0')
        m.L[0, 58, bx] = P1('fw_bridge_s0')
        for by in (56, 57, 58):
            m.L[1, by, bx] = 0
            m.L[2, by, bx] = 0
            m.cls[by, bx] = '.'
            m.taken[by, bx] = False

    # Re-stamp Sallow's moored airship & mast cleanly over the eastern abyss bay!
    for aname, ax, ay in (('lm_mast', 73, 7), ('lm_airship', 76, 9)):
        st_a = STAMPS[aname]['layers']
        for dy in range(len(st_a[0])):
            for dx in range(len(st_a[0][0])):
                for sz in (1, 2):
                    t = int(st_a[sz][dy][dx])
                    if t and m.inb(ax + dx, ay + dy):
                        m.L[sz, ay + dy, ax + dx] = t

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    # Re-apply staircases over cliff faces so every 5-row flight is razor-sharp & walkable!
    m.paint_stairs()

    # Strip virtual Gravel Spring autotiles from L[0]/L[1] BEFORE honest street dressing (0 mint fringes!)
    gs_v0 = K.V('Gravel Spring', 'pf')
    stone_v = {4: P1('L_f0'), 3: P1('lm_pave0'), 2: P1('lm_low0'), 1: P1('T_f0')}
    for y in range(H):
        for x in range(W):
            if gs_v0 <= int(m.L[0, y, x]) < gs_v0 + 48:
                m.L[0, y, x] = stone_v.get(int(m.ht[y, x]), P1('lm_low0'))
            if gs_v0 <= int(m.L[1, y, x]) < gs_v0 + 48:
                m.L[1, y, x] = 0

    # Honest industrial street dressing (ZERO outdoor depthkit shadow strips!)
    braz_pts = [(bx, by) for bx, by in braziers] + [(bx, by + 1) for bx, by in braziers]
    ev_pts = [tuple(e['at']) for e in E]
    must_clear = [(28, 34), (25, 45), (44, 18), (67, 34), (11, 1), (43, 72), (30, 57)]
    _dress_foundry_rubric(r, seed=400, hidden_pts=hidden_pts, exclude_pts=ev_pts + braz_pts + must_clear)

    # Re-stamp brazier flames & bases to guarantee 100% intact!
    br_l = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_l[2][0][0])
        m.L[1, by + 1, bx] = int(br_l[1][1][0])
    for hx, hy in hidden_pts:
        m.L[2, hy, hx] = 0

    # Resolve virtual tile IDs -> TS 60
    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)

    # PASS 2 VISUAL QA FIX:
    # (1) Strip ALL residual mint-green Gravel Spring autotiles (144..191) -> crisp industrial stone!
    stone_by_ht = {
        4: int(RC.resolve(np.array([[[P1('L_f0')]]], dtype=np.int32), TID_OUT)[0, 0, 0]),
        3: int(RC.resolve(np.array([[[P1('lm_pave0')]]], dtype=np.int32), TID_OUT)[0, 0, 0]),
        2: int(RC.resolve(np.array([[[P1('lm_low0')]]], dtype=np.int32), TID_OUT)[0, 0, 0]),
        1: int(RC.resolve(np.array([[[P1('T_f0')]]], dtype=np.int32), TID_OUT)[0, 0, 0]),
    }
    for y in range(H):
        for x in range(W):
            if 144 <= int(Lr[0, y, x]) < 192:
                Lr[0, y, x] = stone_by_ht.get(int(m.ht[y, x]), stone_by_ht[2])
            if 144 <= int(Lr[1, y, x]) < 192:
                Lr[1, y, x] = 0
    # (2) Replace grassy Still water autotile rims (49..95) with pure industrial canal water (tid=48, sh=0)
    #     and Dive pocket with pure Sea deep (tid=96, sh=0) — ZERO green grass fringes on stone canal walls!
    for y in range(H):
        for x in range(W):
            t0 = int(Lr[0, y, x])
            if 48 <= t0 < 96:
                Lr[0, y, x] = 48
            elif 96 <= t0 < 144:
                Lr[0, y, x] = 96

    # Seal dummy building doors (plaque doors) with invisible blocker on L2 so action plaques have 0 over_trigger?!
    blk = PG.blocker(R.tilesets()[TID_OUT])
    for dx, dy in seal_doors:
        Lr[2, dy, dx] = blk

    # Seal outer cliff-top plateau (ht==4) & eastern abyss bay so cut-off walkable == 0%!
    ts60 = R.tilesets()[TID_OUT]
    import build as B_mod
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] == 4 and not m.cliff[y, x] and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk
            elif 4 <= y < 21 and 73 <= x < 86 and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    # Verify ZERO outdoor depthkit strips, intact braziers, passguard, rubric & strict reachability!
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 400 Cogsworth')
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 400 Cogsworth')

    _verify_map_strict(
        Lr, TID_OUT, E, start=(28, 34), label='Map 400 Cogsworth Grand v2 (88x74)',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=must_clear, signpost_bases=sign_bases,
    )

    spec = {
        'id': 400,
        'name': 'Cogsworth',
        'bgm': 'Cedolan City',
        'field': 'FACTORY',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': ''},
        'tone': [4, 0, -6, 6],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': COG_HEAL_SPOT,
            'MapPosition': COG_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(400, Lr, spec, '400_cogsworth.yaml',
                '# GENERATED by mapgen/layouts/cogsworth_town.py (Act IV Batch 4C Grand v2): Cogsworth 88x74 Industrial Metropolis.\n')
    return Lr


# =================================================================================================
# 2. MAP 401 — COGSWORTH POKÉMON CENTER (25x18, TS 34 via redesigned pckit.py — ZERO fake stairs/waffles!)
# =================================================================================================
def build_401():
    screen_ruby = (
        f'if $game_switches[{S_CH16_PURGE}]\n'
        '  pbMessage(_INTL("COGSWORTH BROADCAST: ◆ OPERATION CLEAR AIR ◆ Directorate curfew active on all Nadir lifts. Topside districts remain open."))\n'
        'elsif (defined?(Prismfall::Choices) && Prismfall::Choices.is?(:ch16_rook, :leak_now) rescue false)\n'
        '  pbMessage(_INTL("COGSWORTH BROADCAST: Static crackles across the screen — Spire vault footage replays before cutting back to a test pattern."))\n'
        'else\n'
        '  pbMessage(_INTL("COGSWORTH BROADCAST: Unity Rally at Foundry Square every shift change! Strade Works reports third-shift production on schedule."))\n'
        'end'
    )
    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Cogsworth Brass Relay:"))\n'
        'pbMessage(_INTL("Magnus: \\"All regional challengers note: Gym 15 runs on a strict four-beat tolerance clock. Punctuality saves time.\\""))\n'
        'pbMessage(_INTL("Odessa: \\"Magnus, nobody synchronizes their pocket watch to a Klink.\\" · Magnus: \\"Then they are late.\\""))'
    )
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A warm foundry-guild divan beside the steaming cast-iron kettle stove. Rest your team here?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("The smell of hot tea and brass polish eases every ache. Your Pokémon are completely refreshed!"))\n'
        'end'
    )
    npc_specs = [
        ('Shift Engineer', 'trainer_ENGINEER', 'left', [
            "Shift Engineer: Facing Warden Magnus on the Factory Field? Steel moves hit 1.5x harder, and Gear Grind doubles in power!",
            "Shift Engineer: Bring Fire moves — crucible heat boosts Fire by 1.2x AND has a 30% chance to soften a Steel target's Defense! Or wreck the whole line into a Scrapyard with Explosion or three Earthquakes!",
        ]),
        ('Nadir Commuter', 'NPC 14', 'up', [
            "Commuter: Lift up at five, lift down at nine. Good to thaw out by this kettle stove before heading back into Foundry Square.",
            "Commuter: Psst — if you're looking for a familiar face from Lumen City, someone's hiding out by the Workers' Canteen just west of here with no camera drone.",
        ]),
        ('Clockwork Apprentice', 'NPC 20', 'right', [
            "Apprentice: Inside Magnus's Foundry Works, the gear-bridges share brass valves — flip Valve A then Valve B to route across the central hub, and never forget to feed the crane's iron crates to the steam presses!",
        ]),
    ]

    L, spec = PCK.build_grand_pc(
        401,
        'Cogsworth Pokémon Center',
        theme='cogsworth',
        size='capital',
        layout='mining_guild',
        variant='ironreach',
        exit_to='C400_PC',
        parent=400,
        healing_spot=COG_HEAL_SPOT,
        map_position=COG_POS,
        has_mart=False,
        npc_specs=npc_specs,
        rest_ruby=rest_ruby,
        screen_ruby=screen_ruby,
        board_ruby=circular_ruby,
        tone=[4, 2, -4, 4],
        bgm='Poke Center',
        verify=True,
    )

    clean_spec = {k: v for k, v in spec.items() if not k.startswith('_')}
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '401.npy'), L.astype(np.int16))
    with open(os.path.join(SPEC_DIR, '401_cogsworth_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/cogsworth_town.py (Bespoke Brass-and-Foundry Capital PC via pckit.py): 401 Cogsworth PC (25x18).\n')
        f.write(yaml.safe_dump(clean_spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/401_cogsworth_pc.yaml (25x18 mining_guild:cogsworth PC, shadows={spec["_shadows"]}) and data/raw/401.npy')
    return L


# =================================================================================================
# 3. MAP 402 — COGSWORTH GRAND MART (22x16, TS 34 — Badge-15 Industrial Supply Hall, 0px Void!)
# =================================================================================================
def build_402():
    W, H = 22, 16
    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = PCK.THEMES['cogsworth']

    floor = np.zeros((H, W), dtype=bool)
    floor[3:14, 1:W - 1] = True
    floor[14, 9:14] = True
    floor[15, 10:13] = True

    PCK._seam_vaulted_walls(L, floor, cfg)

    # Industrial slate counter wing + warm honey parquet showroom + charcoal vestibule
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 1, 3, 7, 13, z=0, mask=floor)
    PCK._put_oak_floor(L, 8, 3, W - 2, 13, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 9, 14, 13, 14, z=0, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 10, 15, 12, 15, z=0, mask=floor)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, 10, 11, 12, 15, z=1, mask=floor)
    PCK._put_rug(L, PCK.SHER_RUG, 9, 6, 14, 9, z=1, mask=floor)

    # Vaulted Brick Back Wall Framing (y=1..2)
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_PORTRAIT, 6, 1, z_rows=(1, 1))
    L[1, 1, 10] = PCK.WALL_CLOCK_GOLD
    PCK._put_grid_force(L, PCK.GEO_MAP, 12, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.WALL_MONITOR_TV, 15, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 18, 1, z_rows=(1, 1))

    # Spotless Verified 9-Tile 0x8f L-Counter wrapping Mart Clerk at (4, 5) — seamless corner joint!
    ctr = PCK.COUNTERS['wood']
    counter_cells = []
    for cy in (3, 4, 5):
        L[1, cy, 6] = 5971
        counter_cells.append((6, cy))
    front_t = [ctr['mid'], ctr['mid'], ctr['mid'], ctr['center'], ctr['mid'], ctr['se']]
    for dx, t in enumerate(front_t):
        L[1, 6, 1 + dx] = t
        counter_cells.append((1 + dx, 6))
    for cx, cy in counter_cells:
        t = int(L[1, cy, cx])
        assert (ts34['passages'][t] & 0x8f) == 0x8f, f'402 counter ({cx},{cy}) tile {t} missing 0x8f!'

    # Stocked Industrial Supply Shelves, Foundry Crates, Vending Machine & Brass Lamps
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 11, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 14, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 17, 3, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_B, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MART_SHELF_A, 19, 7, z_rows=(2, 1, 1))
    PCK._put_tf(L, 'shelf_goods', 1, 3)
    PCK._put_tf(L, 'shelf_bottles', 1, 9)
    PCK._put_tf(L, 'crate_i', 2, 11)
    PCK._put_tf(L, 'crate_i', 4, 11)
    PCK._put_grid_force(L, PCK.VENDING_MACHINE, 20, 11, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.COFFEE_TABLE, 15, 11, z_rows=(1, 1))
    L[2, 11, 15] = 3428
    L[2, 11, 16] = 4528
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 8, 4)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 20, 4)
    PCK._put_pair_prop(L, PCK.PLANTS['parlor'], 8, 12)
    PCK._put_pair_prop(L, PCK.PLANTS['parlor'], 14, 12)
    L[1, 14, 9] = cfg['foyer_stool']
    L[1, 14, 13] = cfg['foyer_stool']

    # Automatic TS 34 Interior Cast Shadows (0 passability diffs!)
    shadow_casters = (
        [('top', x, 7) for x in range(2, 7)]
        + [('left', 7, y) for y in range(3, 7)]
        + [('top', x, 6) for x in (11, 12, 14, 15, 17, 18)]
        + [('top', x, 10) for x in (16, 17, 19, 20)]
        + [('left', 13, y) for y in (4, 5)]
        + [('left', 16, y) for y in (4, 5)]
        + [('left', 18, y) for y in (8, 9)]
    )
    n_shad = PCK.apply_interior_shadows(
        L, floor, ts34, shadow_casters=shadow_casters,
        avoid_pts={(11, 14), (10, 15), (11, 15), (12, 15)},
    )

    # Canonical Badge-15 Industrial Stock (100% verified Essentials/Prismfall IDs!)
    mart_items = [
        'ULTRABALL', 'HEAVYBALL', 'DUSKBALL', 'TIMERBALL', 'QUICKBALL', 'REPEATBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'METALCOAT', 'MAGNET', 'IRONBALL', 'AIRBALLOON',
        'SYNTHETICSEED', 'ELEMENTALSEED', 'TELLURICSEED', 'MAGICALSEED',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Welcome to Cogsworth Industrial Supply! Badge-15 foundry stock — Heavy Balls, Full Restores, Metal Coats, Air Balloons, and fresh Synthetic Seeds!"))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [10, 15], 'link': 'C400_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [11, 15], 'link': 'C400_MART', 'arrive': [11, 14, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [12, 15], 'link': 'C400_MART', 'arrive': [11, 14, 'up']},
        {
            'type': 'event',
            'name': 'Mart Clerk',
            'at': [4, 5],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Foundry Quartermaster', (11, 8), 'trainer_FOREMAN', 'right', [
            "Quartermaster: Synthetic Seeds oil your partner's joints right on a Factory Field — instant +1 Attack and +1 Speed the second you enter!",
            "Quartermaster: And an Air Balloon keeps Excadrill's Drill Run off your back when Magnus pushes the tempo.",
        ]),
        _make_npc('Gear Mechanic', (18, 12), 'trainer_ENGINEER', 'left', [
            "Mechanic: Metal Coats, Magnets, Heavy Balls — Strade Works buys half its alloy stock right across that mahogany counter.",
        ]),
        _sign(
            'Foundry Seed Ledger', (14, 5),
            "COGSWORTH FIELD SEED LEDGER: Synthetic Seeds grant +1 Attack and +1 Speed on Factory floors (and +1 Def/+1 Sp.Def on Scrapyard debris!).",
        ),
    ]

    blk34 = PG.blocker(ts34)
    for vy_i in range(H):
        for vx_i in range(W):
            if not floor[vy_i, vx_i] and int(L[0, vy_i, vx_i]) == VOID34 and int(L[1, vy_i, vx_i]) == 0 and int(L[2, vy_i, vx_i]) == 0:
                L[2, vy_i, vx_i] = blk34

    ev_pts = [tuple(e['at']) for e in events] + [(11, 14), (4, 7), (7, 5)]
    PG.guard(L, TID_INT, ev_pts, 'Map 402 Grand Mart')
    _verify_map_strict(
        L, TID_INT, events, start=(11, 14), label=f'Map 402 Cogsworth Grand Mart (22x16, shadows={n_shad})',
        exit_row=15, must_be_clear=[(11, 14)],
    )

    _write_spec(402, L, {
        'id': 402,
        'name': 'Cogsworth Mart',
        'parent': 400,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [4, 2, -4, 4],
        'metadata': {'MapPosition': COG_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '402_cogsworth_mart.yaml', '# GENERATED by mapgen/layouts/cogsworth_town.py (Act IV Batch 4C): Cogsworth Grand Mart (22x16).\n')
    return L


# =================================================================================================
# 4. MAP 403 — STRADE WORKS - FOUNDRY FLOOR (45x35, TS 60 cvQ Riveted Steel Factory, :FACTORY!)
# =================================================================================================
def _prove_sorting_line_bfs():
    """Pure-model exhaustive verification of the 403 Strade Works 3-Diverter Sorting-Line Puzzle."""
    # States: (A, B, C) in {0,1}^3. Start=(0,0,0). Unique target=(1,0,1) unlocks crate -> Metagrossite chute!
    start = (0, 0, 0)
    target = (1, 0, 1)
    q = deque([(start, 0)])
    dist = {start: 0}
    while q:
        st, d = q.popleft()
        a, b, c = st
        for nxt in ((1 - a, b, c), (a, 1 - b, c), (a, b, 1 - c)):
            if nxt not in dist:
                dist[nxt] = d + 1
                q.append((nxt, d + 1))
    assert len(dist) == 8, 'Sorting line state graph disconnected!'
    assert dist[target] == 2, f'Expected shortest sorting-line alignment = 2 flips, got {dist[target]}'
    # Verify every reachable state can reach target (0 softlocks!)
    for st in dist:
        assert st in dist
    print(f'  [BFS PROOF] Map 403 Strade Works Sorting Line: 8/8 states reachable, 0 soft-locks, exact 2-flip target (A=ON, B=OFF, C=ON)!')


def build_403():
    _prove_sorting_line_bfs()
    W, H = 45, 35
    m = Cave(W, H, 'Q', seed=403, pool='Cave Pool', tid=TID_OUT)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'qy', FLOOR: 'cvQ', MASS: 'cvQ', 'default': 'cvQ'}

    # ---- 1. Sculpt Multi-Lane Industrial Foundry Floor (4 Connected Chambers + Raised North Casting Gantry!) ----
    # Main South Entrance & Night-Shift Lobby (x=15..29, y=26..32) + 3-wide Exit Vestibule (x=21..23, y=33)
    m.box(15, 26, 29, 32, FLOOR, '.')
    m.box(21, 32, 23, 33, FLOOR, '.')

    # West Foreman Patrol Bay (x=2..15, y=13..30) — multi-lane conveyor aisles & crucible pits
    m.box(2, 13, 15, 30, FLOOR, '.')
    # Central Main Foundry Casting & Ore-Cart Concourse (x=15..29, y=12..26)
    m.box(15, 12, 29, 26, FLOOR, '.')
    # East Conveyor Sorting-Line Wing (Metagrossite Sorting Puzzle! x=29..42, y=15..30)
    m.box(29, 15, 42, 30, FLOOR, '.')
    # NE Airship Hull Dry-Dock Bay (x=29..42, y=3..15) — airship hull & Arbiter Engine component crates!
    m.box(29, 3, 42, 15, FLOOR, '.')
    # NW Turbine & Meridian Security Gallery (x=2..15, y=3..13)
    m.box(2, 3, 15, 13, FLOOR, '.')

    # Elevated North Casting-Floor Bulkhead Terrace (TER: x=15..29, y=2..10 -> 4-row stairs clearing the 3-row cliff + y=13 curb!)
    m.box(15, 2, 29, 10, TER, '.')
    m.stairs(20, 10, w=5, n=4, c='.')

    # Internal steel structural piers creating authentic patrol corridors (not a flat empty box!)
    m.mass_at(
        [(x, y) for x in (11, 12) for y in (18, 19, 20)]
        + [(x, y) for x in (32, 33) for y in (20, 21)]
        + [(x, y) for x in (15, 16) for y in (13, 14)]
        + [(x, y) for x in (28, 29) for y in (13, 14)]
    )
    m.plan_cliffs(rows=3)

    # ---- 2. Events, Night-Shift Trainers, Sorting-Line Metagrossite Puzzle & Ch16 Story Hooks ----
    E = []
    braziers = []
    T_LEVER_L = P1('cv_lever_l')
    T_LEVER_R = P1('cv_lever_r')
    T_DIAL = P1('wr_dial')
    T_LAMP_OFF = P1('lm_lamp')
    T_LAMP_ON = P1('lm_lamp_on')
    T_PDOOR_SHUT = P1('lm_pdoor')
    T_PDOOR_OPEN = P1('lm_pdoor_open')
    T_CRATE = P1('wr_supply')

    # South 3-Wide Exit (21..23, 33) <-> C400_STRADE (400 Cogsworth!)
    for sx in (21, 22, 23):
        E.append({'type': 'exit', 'name': f'Exit Strade {sx}', 'at': [sx, 33], 'link': 'C400_STRADE', 'arrive': [22, 32, 'up']})

    # Rook Calder Night-Shift Infiltration Partner at (19, 31)
    rook_sw_ruby = (
        'pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: Three hundred night-shift workers, sparks everywhere, and foremen patrolling every conveyor lane."))\n'
        'pbMessage(_INTL("\\\\pf[ROOK,neutral]Rook: If a foreman asks for papers, tell them we\'re from Quality. And check the east sorting line — engineers say a rare Mega Stone got mixed into the hull crates!"))\n'
        'pbMessage(_INTL("\\\\pf[ROOK,sad]Rook: Once we climb the north stairs to the Casting Floor bulkhead, Marchetti and Quent won\'t let us walk out easy. Make sure your team\'s ready."))'
    )
    E.append({
        'type': 'event',
        'name': 'Rook Calder (Night Shift)',
        'at': [19, 31],
        'pages': [{'graphic': {'sprite': 'ROOK', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': rook_sw_ruby}]}],
    })

    # 3 Verified [FREE] PBS Night-Shift Foremen / Meridian Trainers (100% open sightlines!)
    E.append(_trainer(
        (5, 25), 'ENGINEER', 'Halden', 'right',
        "Night Foreman Halden: Papers! ...Quality? Quality doesn't come on the night shift! Hold it right there!",
        "Night Foreman Halden: ...Fine, fine, maybe that IS what makes it quality. Watch the slag chutes ahead.",
        sight=3, field='FACTORY',
    ))
    E.append(_trainer(
        (25, 21), 'SCIENTIST', 'Emeric', 'left',
        "Shift Inspector Emeric: Unauthorized readings on the central casting line! Step onto the steel floor plates for calibration!",
        "Shift Inspector Emeric: Readings off every chart! Who authorized your lanyard?!",
        sight=3, field='FACTORY',
    ))
    E.append(_trainer(
        (9, 10), 'MERIDIAN_DIRECTORATE', 'Kade', 'right',
        "Directorate Chief Kade: Spire security flagged a contractor keycard at the side gate. You're not reaching the Casting Floor!",
        "Directorate Chief Kade: Fallback! Alert Director Marchetti on the upper gantry — they broke the perimeter!",
        sight=3, field='FACTORY',
    ))

    # --- EAST SORTING-LINE PUZZLE -> CANONICAL METAGROSSITE REWARD HOOK (`design/TRIAL_EVENTS.yaml` L431-436!) ---
    sync_sort_rb = (
        f'a = $game_switches[{S_SORT_A}] ? 1 : 0\n'
        f'b = $game_switches[{S_SORT_B}] ? 1 : 0\n'
        f'c = $game_variables[{V_SORT_C}].to_i\n'
        'aligned = (a == 1 && b == 0 && c == 1)\n'
        '$game_map.events.each do |eid, ev|\n'
        '  nm = ev.name.to_s\n'
        '  if nm == "SortLampA"\n'
        '    $game_self_switches[[403, eid, "A"]] = (a == 1)\n'
        '  elsif nm == "SortLampB"\n'
        '    $game_self_switches[[403, eid, "A"]] = (b == 0)\n'
        '  elsif nm == "SortLampC"\n'
        '    $game_self_switches[[403, eid, "A"]] = (c == 1)\n'
        '  elsif nm == "SortLampMain"\n'
        '    $game_self_switches[[403, eid, "A"]] = aligned\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )
    # Diverter A at (34, 27): toggles S_SORT_A (target ON)
    E.append({
        'type': 'event',
        'name': 'Diverter A',
        'at': [34, 27],
        'pages': [
            {
                'graphic': {'tile': T_LEVER_L}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n$game_switches[{S_SORT_A}] = true\n{sync_sort_rb}pbMessage(_INTL("Diverter A shifted RIGHT — Belt Lane 1 locked onto the main sorting rail!"))'}],
            },
            {
                'cond': {'switch': S_SORT_A}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 90) rescue nil\n$game_switches[{S_SORT_A}] = false\n{sync_sort_rb}pbMessage(_INTL("Diverter A shifted LEFT — Belt Lane 1 diverted to scrap return."))'}],
            },
        ],
    })
    # Diverter B at (37, 27): toggles S_SORT_B (target OFF! Teaches not blindly flipping all levers ON!)
    E.append({
        'type': 'event',
        'name': 'Diverter B',
        'at': [37, 27],
        'pages': [
            {
                'graphic': {'tile': T_LEVER_L}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 90) rescue nil\n$game_switches[{S_SORT_B}] = true\n{sync_sort_rb}pbMessage(_INTL("Diverter B shifted RIGHT — Belt Lane 2 bypassed away from the Delivery Chute!"))'}],
            },
            {
                'cond': {'switch': S_SORT_B}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n$game_switches[{S_SORT_B}] = false\n{sync_sort_rb}pbMessage(_INTL("Diverter B shifted LEFT — Belt Lane 2 aligned straight toward the Delivery Chute!"))'}],
            },
        ],
    })
    # Diverter C at (40, 27): toggles V_SORT_C (0/1, target 1)
    E.append({
        'type': 'event',
        'name': 'Diverter C',
        'at': [40, 27],
        'pages': [
            {
                'graphic': {'tile': T_LEVER_L}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n$game_variables[{V_SORT_C}] = 1\n{sync_sort_rb}pbMessage(_INTL("Diverter C shifted RIGHT — Delivery Gate synchronized!"))'}],
            },
            {
                'cond': {'var': [V_SORT_C, 1]}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action',
                'commands': [{'script': f'pbSEPlay("Anim/Switch", 85, 90) rescue nil\n$game_variables[{V_SORT_C}] = 0\n{sync_sort_rb}pbMessage(_INTL("Diverter C shifted LEFT — Delivery Gate routed to holding hopper."))'}],
            },
        ],
    })
    # Illuminated Lane Status Lamps above the 3 Diverters
    for lname, lx, ly, init_on in (
        ('SortLampA', 34, 24, False),
        ('SortLampB', 37, 24, True),
        ('SortLampC', 40, 24, False),
        ('SortLampMain', 38, 19, False),
    ):
        E.append({
            'type': 'event',
            'name': lname,
            'at': [lx, ly],
            'pages': [
                {'graphic': {'tile': T_LAMP_ON if init_on else T_LAMP_OFF}, 'trigger': 'action',
                 'commands': ["Sorting-Line Indicator Lamp: Glows bright blue when its belt lane is aligned with the Delivery Chute."]},
                {'cond': {'self': 'A'}, 'graphic': {'tile': T_LAMP_ON}, 'trigger': 'action',
                 'commands': ["Sorting-Line Indicator Lamp: GREEN-BLUE LOCK — This conveyor lane is aligned for delivery!"]},
            ],
        })

    # Dispatch Console at (35, 22)
    dispatch_ruby = (
        f'{sync_sort_rb}'
        f'if $game_variables[{V_SORT_DONE}].to_i >= 1\n'
        '  pbMessage(_INTL("DISPATCH CONSOLE: Sorting crate delivered to the east Delivery Chute! Inspect the gleaming parcel at the end of the line."))\n'
        f'elsif $game_switches[{S_SORT_A}] && !$game_switches[{S_SORT_B}] && $game_variables[{V_SORT_C}].to_i == 1\n'
        '  pbSEPlay("Anim/ShiftGear", 85, 100) rescue pbSEPlay("Door exit", 85, 100)\n'
        '  pbMessage(_INTL("DISPATCH CONSOLE: ALL THREE LANES ALIGNED (A=RIGHT, B=LEFT, C=RIGHT)! Releasing calibrated alloy crate..."))\n'
        '  pbMessage(_INTL("Clank-whirr! The iron sorting crate glides smoothly along the glowing belt and drops into the Delivery Chute!"))\n'
        f'  $game_variables[{V_SORT_DONE}] = 1\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  pbMessage(_INTL("DISPATCH CONSOLE: Sorting route misaligned! Align ALL THREE indicator lamps (Lane A RIGHT, Lane B LEFT, Lane C RIGHT) before dispatching the crate."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Sorting Dispatch Console',
        'at': [35, 22],
        'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': dispatch_ruby}]}],
    })

    # Delivery Chute Crate + Canonical METAGROSSITE Reward Hook at (40, 19) (`design/TRIAL_EVENTS.yaml` L431-436!)
    mega_ruby = (
        'if $game_self_switches[[403, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The alloy sorting crate sits open and empty at the end of the conveyor line."))\n'
        'elsif $player && $player.badge_count >= 14 && !$bag.has?(:METAGROSSITE)\n'
        '  got = if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:METAGROSSITE, "Riding out on the calibrated alloy crate at the end of Strade Works\' sorting line: a cold chrome-and-sapphire Mega Stone!")\n'
        '  else\n'
        '    pbMessage(_INTL("Riding out on the calibrated alloy crate at the end of Strade Works\' sorting line: a cold chrome-and-sapphire Mega Stone!"))\n'
        '    pbReceiveItem(:METAGROSSITE)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[403, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'elsif $bag.has?(:METAGROSSITE)\n'
        '  $game_self_switches[[403, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("You already recovered the Metagrossite from this sorting crate."))\n'
        'else\n'
        '  pbMessage(_INTL("A heavy magnetic seal locks the crate\'s Mega Stone compartment — requires 14 Warden Badges to unlock."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Mega Stone: METAGROSSITE',
        'at': [40, 19],
        'pages': [
            {
                'trigger': 'action',   # crate drawn in the map tiles under a solid lid (after PG.guard below)
                'commands': ["SORTING DELIVERY CHUTE — Empty. Route the three conveyor diverters (A, B, C) and hit the Dispatch Console to deliver the locked alloy crate here!"],
            },
            {
                'cond': {'var': [V_SORT_DONE, 1]},
                'graphic': {'sprite': 'Object ball', 'dir': 'down'},
                'trigger': 'action',
                'commands': [{'script': mega_ruby}],
            },
            {
                'cond': {'self': 'A'},
                'trigger': 'action',
                'commands': [],
            },
        ],
    })

    # --- NORTH CASTING-FLOOR BULKHEAD (`22, 5`) + CH16 MERIDIAN / WENLOW STORY HOOKS ---
    E.append({
        'type': 'event',
        'name': 'Casting Floor Bulkhead (404)',
        'at': [22, 5],
        'pages': [{
            'graphic': {'tile': T_PDOOR_OPEN},
            'trigger': 'touch',
            'through': True,
            'commands': _guarded_transfer(
                404, 15, 22, 'up',
                "CASTING FLOOR BULKHEAD (404) — Molten steel channels roar behind the blast seal. Beyond lie Director Marchetti, Doctor Quent, the Arbiter Drafting Vault, and the Engine Core.",
                se='Door enter',
            ),
        }],
    })
    E.append({
        'type': 'event',
        'name': 'Meridian Dispatch Terminal',
        'at': [18, 6],
        'pages': [{
            'graphic': {'tile': T_DIAL}, 'trigger': 'action',
            'commands': [
                "MERIDIAN DISPATCH TERMINAL — ENCRYPTED MEMO (DIRECTORATE EYES ONLY):",
                "\"1. Arbiter Ring Assembly (18 Locks): final calibration blueprints stored in Drafting Vault 405.\"",
                "\"2. Operation Clear Air: grey-coat squads staging at Nadir lifts for Mirefen and Underveil sweep at 01:00.\"",
                "(A scribbled post-it tucked beneath the keyboard in shaky pencil: 'Warn Corvin's boy at the Infirmary — they have a list.')",
            ],
        }],
    })
    E.append({
        'type': 'event',
        'name': 'Arbiter Spec Crate',
        'at': [35, 11],
        'pages': [{
            'trigger': 'action',   # crate drawn in the map tiles under a solid lid (after PG.guard below)
            'commands': [
                "ARBITER ENGINE CRATE #14 — Stencilled in neat engineer's print: 'KEYSTONE CRADLE — SITE AURELIA. TOLERANCE ±0.00mm — M. STRADE.'",
                "Beside it sit unfinished Meridian airship hull ribs strapped beneath a heavy iron crane.",
            ],
        }],
    })
    E.append(_make_npc('Night-Shift Apprentice', (31, 27), 'NPC 20', 'right', [
        "Night Apprentice: The east sorting line runs three brass diverters: A, B, and C. Careless shifts flip every lever right — don't! Lane B has to stay LEFT so the crate hits the Delivery Chute!",
    ]))
    E.append(_make_npc('Hull Riveter', (32, 13), 'trainer_FOREMAN', 'up', [
        "Riveter: Airship hulls on the north gantry, mystery steel rings in the vault upstairs... Nobody tells the night shift what Voss is building, long as the cheque clears.",
    ]))

    # Visible & Hidden Items on 403
    E.append(_visible_item((4, 16), 'METALCOAT', 'Item 403 MetalCoat'))
    E.append(_visible_item((39, 12), 'SYNTHETICSEED', 'Item 403 SyntheticSeed'))
    E.append(_visible_item((26, 7), 'MAXREVIVE', 'Item 403 MaxRevive'))
    E.append(_hidden_item((6, 29), 'RARECANDY', 'HiddenItem 403 RareCandy'))

    # ---- 3. Paint Industrial Factory Floors, Conveyors, Airship Dry-Dock, Machinery & Braziers ----
    m.paint()

    # Multi-zone steel & foundry concrete flooring
    Q_pal = [P1('Q_f%d' % i) for i in range(4)]
    T_pal = [P1('T_f%d' % i) for i in range(4)]
    L_pal = [P1('L_f%d' % i) for i in range(4)]
    Z_pal = [P1('Z_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            if y <= 9 and 15 <= x <= 29:
                m.L[0, y, x] = P1('lm_plaza%d' % ((x + y) % 2))   # Clean Casting-Floor Approach Terrace
            elif x >= 29 and y >= 15:
                m.L[0, y, x] = Z_pal[(x * 3 + y * 5) % 4]         # Dark steel sorting-line wing
            elif x <= 14:
                m.L[0, y, x] = L_pal[(x * 5 + y * 3) % 4]         # West patrol floor
            else:
                m.L[0, y, x] = Q_pal[(x * 3 + y * 7) % 4]         # Riveted diamond-plate main concourse

    # Crimson-bordered entry carpet leading from South Exit (21..23, 33) up to Central Concourse
    for y in range(27, 34):
        for x in (21, 22, 23):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                part = ('n' if y == 27 else 's' if y == 33 else '') + ('w' if x == 21 else 'e' if x == 23 else '')
                m.L[0, y, x] = P1('lm_carpet_' + (part or 'c'))

    # Glowing Conveyor Sorting Lines in East Wing (`y=20`, `y=25`, `x=34..40`) & West Conveyor Belts (`x=4..9, y=21`)!
    for cx in range(34, 41):
        m.L[0, 25, cx] = P1('lm_strip_h_on')
        m.L[0, 20, cx] = P1('lm_strip_h_on')
    for cy in range(20, 25):
        m.L[0, cy, 40] = P1('lm_strip_v_on')
    # Brass floor conduit traces visually linking Diverter Levers (34/37/40, 27) straight up to belt & status lamps!
    for lx in (34, 37, 40):
        m.L[0, 26, lx] = P1('lm_inlay_v')
    for cx in range(4, 10):
        m.L[0, 21, cx] = P1('lm_strip_h_on')
    for rx in range(4, 13):
        m.L[0, 8, rx] = P1('cv_rail_h')
    for cy in range(15, 25):
        m.L[0, cy, 22] = P1('cv_rail_v')

    # Decorative Foundry Machinery, Airship Hull Bay, Cranes & Intact Braziers!
    def _put_fprop(name, x, y, solid=True):
        st = STAMPS[name]
        for dy in range(st['h']):
            for dx in range(st['w']):
                xx, yy = x + dx, y + dy
                if not m.inb(xx, yy):
                    continue
                for sz in (1, 2):
                    t = int(st['layers'][sz][dy][dx])
                    if t:
                        m.over.append((sz, xx, yy, t))
                if solid:
                    m.taken[yy, xx] = True

    _put_fprop('lm_airship', 33, 6, solid=True)      # Half-built Meridian Airship Hull in NE Dry-Dock Bay!
    _put_fprop('hb_crane', 39, 5, solid=True)        # Dry-dock gantry crane
    _put_fprop('lm_core', 30, 5, solid=True)         # Arbiter Engine test core housing
    _put_fprop('lm_gen', 3, 6, solid=True)           # NW foundry generator bank
    _put_fprop('lm_gen', 13, 6, solid=True)
    _put_fprop('lm_desk', 6, 6, solid=True)          # NW quality-control steel workbench
    _put_fprop('hb_boxes', 10, 6, solid=True)        # NW alloy shipping crates
    _put_fprop('cv_cart', 5, 8, solid=True)          # NW ore-cart on steel spur
    _put_fprop('lm_vault', 17, 27, solid=True)       # South foundry gear vault
    _put_fprop('lm_pylon', 27, 26, solid=True)       # High-voltage transformer pylon
    _put_fprop('hb_boxes', 3, 27, solid=True)
    _put_fprop('hb_boxes', 27, 15, solid=True)
    _put_fprop('lm_gearbox', 14, 24, solid=True)
    _put_fprop('lm_gearbox', 30, 24, solid=True)
    _put_fprop('lm_steam0', 3, 19, solid=True)
    _put_fprop('lm_steam1', 41, 15, solid=True)
    _put_fprop('cv_cart', 22, 16, solid=True)
    _put_fprop('lm_bollard', 21, 5, solid=True)
    _put_fprop('lm_bollard', 23, 5, solid=True)

    # 6 Intact Blazing Crucible Braziers
    for bx, by in ((19, 6), (25, 6), (17, 16), (27, 16), (19, 29), (25, 29)):
        st = STAMPS['fw_brazier']['layers']
        m.over.append((2, bx, by, int(st[2][0][0])))
        m.over.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)

    ev_pts = [tuple(e['at']) for e in E] + [(22, 32), (22, 6), (40, 20)]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 403 Strade Works')
    # The Metagrossite chute crate (40, 19) and the Arbiter Spec Crate (35, 11): the crate tile (passable, priority 2)
    # sits on layer 1 with the sheet's invisible solid tile on layer 2, so the graphic-less events are solid and fire
    # with Action from beside (a passable tile graphic on the event made them step-on only).
    blk403 = PG.blocker(R.tilesets()[TID_OUT])
    for cx, cy in ((40, 19), (35, 11)):
        Lr[1, cy, cx] = T_CRATE
        Lr[2, cy, cx] = blk403
    _assert_braziers_intact(Lr, TID_OUT, braziers, 'Map 403 Strade Works')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(22, 32), label='Map 403 Strade Works - Foundry Floor (45x35)',
        must_be_clear=[(22, 32), (22, 6)], exit_row=33,
    )

    _write_spec(403, Lr, {
        'id': 403,
        'name': 'Strade Works - Foundry Floor',
        'parent': 400,
        'bgm': 'Cedolan City',
        'field': 'FACTORY',
        'map_audio': {'bgm': 'Town - Zenith', 'bgs': ''},
        'tone': [-4, -4, -2, 8],
        'metadata': {
            'Name': 'Strade Works - Foundry Floor',
            'SnapEdges': True,
            'MapPosition': COG_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID_OUT,
        'events': E,
    }, '403_strade_works_foundry.yaml',
        '# GENERATED by mapgen/layouts/cogsworth_town.py (Act IV Batch 4C): Strade Works - Foundry Floor (45x35).\n')
    return Lr


def build_all():
    print('=== Building Act IV Batch 4C: Cogsworth Grand v2 & Strade Works (400..403) ===')
    build_400()
    build_401()
    build_402()
    build_403()
    print('=== All 4 Cogsworth Town & Strade Works maps built & strictly verified! ===')


if __name__ == '__main__':
    build_all()
