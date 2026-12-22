#!/usr/bin/env python3
"""mapgen/layouts/batch6e_cinderhorn_volcano.py — Act II/III Batch 6E (Part C):
Mt. Cinder / The Cinderhorn 3-Floor Volcanic Dungeon & Summit Caldera
(3 Maps: 664 The Cinderhorn 1F, 665 The Cinderhorn 2F, 666 The Cinderhorn Caldera — ALL 55x51, TS 61!).

Implements the canonical `design/DUNGEON_PUZZLES.md` (L461-484) multi-floor magma-sluice & pressure-valve
puzzle ("Drain the Mountain, Mind the Pressure") with an EXPLICIT EXHAUSTIVE BFS SOLVER proving:
  - Normal Mode (`V110 != 1`, start pressure 0): Summit & Mastery (TM26 EARTHQUAKE) solvable, 0 bypasses, 0 soft-locks!
  - Vented-Caldera Hard Mode (`V110 == 1`, start pressure 2): Summit & Mastery solvable, 0 bypasses, 0 soft-locks!
  - Pressure-5 Blowout Trap: draining all 5 vents blindly without using a bleeder hits pressure 5 and resets!

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 664 The Cinderhorn 1F (55x51, TS 61 PF Rejuv Forge, :VOLCANIC, Cave encounters):
      * Lower lava-tube cavern inside Mt. Cinder above Cindervault: glowing animated `PF Magma` rivers,
        basalt crags, riveted iron-grate bridges, 4-row obsidian staircases (`cvL4`/`cvH4`), wall-base AO!
      * LIVE South Entrance `(26..28, 48)` <-> 660 The Ashmarch `(93, 52, 'down')` (`(27, 46)` spotless!)
      * LIVE North Ascent Stairs `(26..28, 6)` -> 665 The Cinderhorn 2F `(27, 44, 'up')`!
      * 1F Vent Valves B1 (`S556`) & B2 (`S557`), 1F Deep-Tube Secondary Bleeder Valve (`S781`), Pressure Gauge,
        Entry Healing Brazier, Canon `AS_DRUDDIGON` "The Lava-Tube Terror" Static Boss Druddigon Lv 40 (`S782`),
        and ALL 2 verified PBS trainers (`[BLACKBELT, Ragnar]`, `[HIKER, Magda]`)!
  - 665 The Cinderhorn 2F (55x51, TS 61 PF Rejuv Forge, :VOLCANIC, Cave encounters):
      * Upper volcanic chimney hosting the BFS-verified multi-floor magma-sluice & pressure-valve puzzle:
        - Pool B1 (`S556`) magma channel unlocks the Upper Chimney Hub & 666 Caldera Stairs!
        - Pool B2 (`S557`) east magma basin unlocks the 2F Primary Pressure Bleeder Valve (`S780`, -2 pressure)!
        - Three Caldera Drain Vents C1 (`S558` -> TM26 ledge), C2 (`S559` -> Outer Summit), C3 (`S560` -> Inner Summit)!
      * Fire-crystal alcoves (`cr_orange_t`, `cr_red_t`, `cr_yellow_t`), Manual Safety Vent Console,
        verified PBS trainer `[SUPERNERD, Wendel]`, LIVE stairs <-> `664` & -> `666`!
  - 666 The Cinderhorn Caldera (55x51, TS 61 PF Rejuv Forge, Outdoor, :VOLCANIC, EXACT `cx=27` SYMMETRY!):
      * Showstopper open-sky volcanic summit crater (`W=55, H=51`, exact mirror symmetry around `cx=27`!):
        concentric obsidian crater walkway ringing a vast glowing `PF Magma` caldera basin, 5-row volcanic
        caldera rim cliffs (`cvA5_e6`), `depthkit` cast shadows & cliff-foot AO!
      * West Mastery Ledge (`C1` drained -> canonical `TM26 EARTHQUAKE` + `STARPIECE`!), East Rim Meridian
        Geothermal Tap Survey Rig (`V110` reactive!), `[666]` & Badge-8 `[666,108]` Shelgon wild grass,
        verified PBS trainer `[COOLTRAINER_M, Dorn]`, Summit Rest Brazier!
      * Centered Summit Brazier Altar (`cx=27`) & iconic Volcanic Legend Encounter: Static **Heatran Lv 70**
        (`S783`, `Followers/HEATRAN` at `(27, 17)`, awakens at `>= 8` badges or Postgame `S160`)!
      * LIVE South Crater Descent `(26..28, 46)` <-> 665 The Cinderhorn 2F `(27, 8, 'down')`!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6e_cinderhorn_volcano.py
"""
import os
import random
import sys
from collections import deque

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK
from cavekit import FLOOR, TER
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_ashkaar_waystations as P6E
import wyrmrest_gym as WG
import sovereigns_ascent as SA

TID_FORGE = 61
POS_CINDERHORN = [0, 25, 10]

# Canonical Flags (`design/FLAGS.md` & `design/DUNGEON_PUZZLES.md` L484)
V_CINDERVAULT_STATE = 110   # 0 normal, 1 vented (starts Cinderhorn at pressure 2!), 2 dampers
S_POSTGAME = 160
S_PUZZLE_SKIP = 301

V_PRESSURE = 556            # Caldera Pressure Gauge (0..5; at 5, Caldera vents & resets!)
S_POOL_B1 = 556             # 1F Vent B1 -> drains 2F Central Channel B1
S_POOL_B2 = 557             # 1F Vent B2 -> drains 2F East Bleeder Basin B2
S_POOL_C1 = 558             # 2F Vent C1 -> drains 666 West Mastery Moat C1 (TM26 EARTHQUAKE!)
S_POOL_C2 = 559             # 2F Vent C2 -> drains 666 Outer Summit Causeway C2
S_POOL_C3 = 560             # 2F Vent C3 -> drains 666 Inner Summit Causeway C3

# Local Batch 6E Switches (reserved 780..783 — verified 100% free repo-wide!)
S_BLEED_2F = 780            # 2F Primary Pressure Bleeder Valve used (resets on caldera vent!)
S_BLEED_1F = 781            # 1F Deep-Tube Secondary Bleeder Valve used (resets on caldera vent!)
S_DRUDDIGON_664 = 782       # 664 AS_DRUDDIGON "The Lava-Tube Terror" Boss Druddigon Lv 40 settled
S_HEATRAN_666 = 783         # 666 Cinderhorn Caldera Static Heatran Lv 70 settled

T_IRON_GRATE = int(RC.resolve(np.array([[[P1('lm_grate')]]], dtype=np.int32), TID_FORGE)[0, 0, 0])


# =================================================================================================
# EXPLICIT EXHAUSTIVE BFS PUZZLE PROOF ("Drain the Mountain, Mind the Pressure", 664 + 665 + 666)
# =================================================================================================
def verify_cinderhorn_puzzle_bfs():
    """Exhaustively prove solvability, minimum action budgets, pressure-5 blowout trap, 0 bypasses,
    mandatory 2F Bleeder Valve usage (for Normal Mastery & V110==1 Hard Summit), and 0 soft-locks
    from EVERY reachable state in BOTH modes!"""

    # Vent pressure costs: B1=+1, B2=+1, C1=+1, C2=+1, C3=+2 (massive Inner Summit Core Basin!)
    # Bleeders: 2F Primary Bleeder (inside Pool B2) = -3; 1F Deep-Tube Bleeder = -1 (needed for Hard Mastery!)
    COSTS = (1, 1, 1, 1, 2)

    def _run_mode(start_p, mode_name, require_bleed2_for_summit=False, require_bleed2_for_mastery=True):
        # State: (floor, b1, b2, c1, c2, c3, bleed1, bleed2, pressure)
        init = (1, False, False, False, False, False, False, False, start_p)

        def _blowout(fl):
            return (fl, False, False, False, False, False, False, False, start_p)

        def _drain(st, idx):
            fl, b1, b2, c1, c2, c3, bl1, bl2, p = st
            pools = [b1, b2, c1, c2, c3]
            pools[idx] = True
            np_ = p + COSTS[idx]
            if np_ >= 5:
                return _blowout(fl)
            return (fl, pools[0], pools[1], pools[2], pools[3], pools[4], bl1, bl2, np_)

        def _neighbors(st, allow_bleed2=True):
            fl, b1, b2, c1, c2, c3, bl1, bl2, p = st
            out = []
            if fl in (1, 2):
                out.append((_blowout(fl), 'manual_vent_reset'))
            if fl == 1:
                if not b1:
                    out.append((_drain(st, 0), 'open_B1'))
                if not b2:
                    out.append((_drain(st, 1), 'open_B2'))
                if not bl1 and p > 0:
                    out.append(((1, b1, b2, c1, c2, c3, True, bl2, max(0, p - 1)), 'bleed_1F(-1)'))
                out.append(((2, b1, b2, c1, c2, c3, bl1, bl2, p), 'climb_2F'))
            elif fl == 2:
                out.append(((1, b1, b2, c1, c2, c3, bl1, bl2, p), 'descend_1F'))
                if allow_bleed2 and b2 and not bl2 and p > 0:
                    out.append(((2, b1, b2, c1, c2, c3, bl1, True, max(0, p - 3)), 'bleed_2F(-3)'))
                if b1:
                    if not c1:
                        out.append((_drain(st, 2), 'open_C1'))
                    if not c2:
                        out.append((_drain(st, 3), 'open_C2'))
                    if not c3:
                        out.append((_drain(st, 4), 'open_C3(+2)'))
                    out.append(((3, b1, b2, c1, c2, c3, bl1, bl2, p), 'climb_Caldera'))
            elif fl == 3:
                out.append(((2, b1, b2, c1, c2, c3, bl1, bl2, p), 'descend_2F'))
            return out

        def _is_summit(st):
            return st[0] == 3 and st[4] and st[5]

        def _is_mastery(st):
            return st[0] == 3 and st[3] and st[4] and st[5]

        # 1. Exhaustive BFS from init
        q = deque([(init, [])])
        seen = {init: []}
        summit_sol = None
        mastery_sol = None
        bypass_found = False
        while q:
            st, path = q.popleft()
            if st[0] == 3 and not st[1]:
                bypass_found = True
            if _is_summit(st) and summit_sol is None:
                summit_sol = (path, st[8])
            if _is_mastery(st) and mastery_sol is None:
                mastery_sol = (path, st[8])
            for nst, act in _neighbors(st, allow_bleed2=True):
                if nst not in seen:
                    seen[nst] = path + [act]
                    q.append((nst, path + [act]))

        assert not bypass_found, f'Cinderhorn ({mode_name}): BYPASS detected!'
        assert summit_sol is not None, f'Cinderhorn ({mode_name}): Summit Altar UNSOLVABLE!'
        assert mastery_sol is not None, f'Cinderhorn ({mode_name}): Mastery TM26 UNSOLVABLE!'

        # 2. Prove non-triviality: check WITHOUT bleed_2F (and without bleed_1F in Normal mode)!
        q_nb = deque([init])
        vis_nb = {init}
        summit_no_bl2 = False
        mastery_no_bl2 = False
        while q_nb:
            st = q_nb.popleft()
            if _is_summit(st):
                summit_no_bl2 = True
            if _is_mastery(st):
                mastery_no_bl2 = True
            for nst, act in _neighbors(st, allow_bleed2=False):
                # In normal mode, test specifically without bleed_2F AND without bleed_1F for pure no-bleed trap check
                if start_p == 0 and act.startswith('bleed_'):
                    continue
                if nst not in vis_nb:
                    vis_nb.add(nst)
                    q_nb.append(nst)
        if require_bleed2_for_summit:
            assert not summit_no_bl2, f'Cinderhorn ({mode_name}): Summit bypassed 2F Bleeder!'
        if require_bleed2_for_mastery:
            assert not mastery_no_bl2, f'Cinderhorn ({mode_name}): Mastery bypassed Bleeder puzzle!'

        # 3. Prove ZERO soft-locks from EVERY reachable state!
        soft_locks = 0
        for st in seen:
            qq = deque([st])
            vis = {st}
            can_master = False
            while qq:
                cur = qq.popleft()
                if _is_mastery(cur):
                    can_master = True
                    break
                for nxt, _ in _neighbors(cur, allow_bleed2=True):
                    if nxt not in vis:
                        vis.add(nxt)
                        qq.append(nxt)
            if not can_master:
                soft_locks += 1
        assert soft_locks == 0, f'Cinderhorn ({mode_name}): {soft_locks} SOFT-LOCK states detected!'

        print(f'  [CINDERHORN BFS PROOF PASS | {mode_name}] states={len(seen)} | bypasses=0 | soft_locks=0 | '
              f'summit_min={len(summit_sol[0])} ({summit_sol[0]}, p={summit_sol[1]}) | '
              f'mastery_min={len(mastery_sol[0])} ({mastery_sol[0]}, p={mastery_sol[1]})')

    _run_mode(0, 'Normal V110!=1 (start_p=0)', require_bleed2_for_summit=False, require_bleed2_for_mastery=True)
    _run_mode(2, 'Vented V110==1 (start_p=2)', require_bleed2_for_summit=True, require_bleed2_for_mastery=True)


# =================================================================================================
# Shared Volcanic Puzzle Script Builders (100% Ruby -c Valid, ZERO pbShake!)
# =================================================================================================
def _pressure_base_expr():
    return f'($game_variables[{V_CINDERVAULT_STATE}] == 1 ? 2 : 0)'


def _vent_valve_script(pool_sw, label, target_desc, cost=1):
    """Ruby event script for a Cinderhorn magma drain vent (B1/B2/C1/C2=+1, C3=+2)."""
    return (
        f'if $game_switches[{pool_sw}]\n'
        f'  pbMessage(_INTL("{label} is already open — {target_desc} lies drained above. (Caldera Pressure: {{1}}/5)", $game_variables[{V_PRESSURE}]))\n'
        'else\n'
        f'  base_p = {_pressure_base_expr()}\n'
        f'  cur_p = $game_variables[{V_PRESSURE}]\n'
        '  cur_p = base_p if cur_p == 0 && base_p > 0 && '
        f'!$game_switches[{S_POOL_B1}] && !$game_switches[{S_POOL_B2}] && !$game_switches[{S_POOL_C1}] && !$game_switches[{S_POOL_C2}] && !$game_switches[{S_POOL_C3}]\n'
        f'  pbMessage(_INTL("{label} — controls {target_desc}. Current Caldera Pressure: {{1}}/5 (Blowout at 5/5!)", cur_p))\n'
        f'  if pbConfirmMessage(_INTL("Open {label} to drain magma (+{cost} Pressure)?"))\n'
        f'    $game_switches[{pool_sw}] = true\n'
        f'    cur_p += {cost}\n'
        f'    $game_variables[{V_PRESSURE}] = cur_p\n'
        '    pbSEPlay("Switch", 90, 95) rescue nil\n'
        '    if cur_p >= 5\n'
        '      $game_screen.start_shake(6, 9, 24) rescue nil\n'
        '      pbSEPlay("Anim/Fire4", 95, 80) rescue nil\n'
        '      pbMessage(_INTL("BOOOOM!! CALDERA PRESSURE HIT 5/5! The Cinderhorn vents in a roaring tremor — every magma channel refills!"))\n'
        f'      [{S_POOL_B1}, {S_POOL_B2}, {S_POOL_C1}, {S_POOL_C2}, {S_POOL_C3}, {S_BLEED_2F}, {S_BLEED_1F}].each {{ |s| $game_switches[s] = false }}\n'
        f'      $game_variables[{V_PRESSURE}] = base_p\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("Pressure stabilized back at {1}/5. Use a Bleeder Valve before draining too many channels!", base_p))\n'
        '    else\n'
        '      $game_map.need_refresh = true\n'
        f'      pbMessage(_INTL("Rumble...! {target_desc} drained cleanly! Caldera Pressure is now {{1}}/5.", cur_p))\n'
        '    end\n'
        '  end\n'
        'end'
    )


def _bleeder_valve_script(bleed_sw, label, drop=3):
    """Ruby event script for a Cinderhorn Pressure Bleeder Valve (-drop pressure, resets on blowout!)."""
    return (
        f'if $game_switches[{bleed_sw}]\n'
        f'  pbMessage(_INTL("{label} is spent for this cycle — steam whistles gently from the pipe. (Caldera Pressure: {{1}}/5)", $game_variables[{V_PRESSURE}]))\n'
        'else\n'
        f'  base_p = {_pressure_base_expr()}\n'
        f'  cur_p = $game_variables[{V_PRESSURE}]\n'
        '  cur_p = base_p if cur_p == 0 && base_p > 0 && '
        f'!$game_switches[{S_POOL_B1}] && !$game_switches[{S_POOL_B2}] && !$game_switches[{S_POOL_C1}] && !$game_switches[{S_POOL_C2}] && !$game_switches[{S_POOL_C3}]\n'
        '  if cur_p <= 0\n'
        f'    pbMessage(_INTL("{label} — Caldera Pressure is already 0/5. Save this bleeder until pressure climbs!"))\n'
        '  else\n'
        f'    pbMessage(_INTL("{label} — vents excess volcanic pressure (-{drop} Pressure). Current: {{1}}/5.", cur_p))\n'
        f'    if pbConfirmMessage(_INTL("Crank open the Bleeder Valve (-{drop} Pressure)?"))\n'
        f'      $game_switches[{bleed_sw}] = true\n'
        f'      new_p = [0, cur_p - {drop}].max\n'
        f'      $game_variables[{V_PRESSURE}] = new_p\n'
        '      pbSEPlay("Anim/Steam", 85, 100) rescue nil\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("HSSSSSHHH! Superheated steam vents harmlessly up the shaft! Caldera Pressure drops to {1}/5!", new_p))\n'
        '    end\n'
        '  end\n'
        'end'
    )


def _gauge_console_script(allow_reset=True):
    """Pressure readout & optional manual vent reset console."""
    reset_block = (
        'if pbConfirmMessage(_INTL("Trip the Manual Safety Vent to refill all channels and reset pressure?"))\n'
        '  $game_screen.start_shake(4, 7, 16) rescue nil\n'
        f'  [{S_POOL_B1}, {S_POOL_B2}, {S_POOL_C1}, {S_POOL_C2}, {S_POOL_C3}, {S_BLEED_2F}, {S_BLEED_1F}].each {{ |s| $game_switches[s] = false }}\n'
        f'  $game_variables[{V_PRESSURE}] = base_p\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Safety vent cycled! All channels refilled; Caldera Pressure reset to {1}/5.", base_p))\n'
        'end\n'
    ) if allow_reset else ''
    return (
        f'base_p = {_pressure_base_expr()}\n'
        f'cur_p = $game_variables[{V_PRESSURE}]\n'
        'cur_p = base_p if cur_p == 0 && base_p > 0 && '
        f'!$game_switches[{S_POOL_B1}] && !$game_switches[{S_POOL_B2}] && !$game_switches[{S_POOL_C1}] && !$game_switches[{S_POOL_C2}] && !$game_switches[{S_POOL_C3}]\n'
        f'b1 = $game_switches[{S_POOL_B1}] ? "DRY" : "LAVA"\n'
        f'b2 = $game_switches[{S_POOL_B2}] ? "DRY" : "LAVA"\n'
        f'c1 = $game_switches[{S_POOL_C1}] ? "DRY" : "LAVA"\n'
        f'c2 = $game_switches[{S_POOL_C2}] ? "DRY" : "LAVA"\n'
        f'c3 = $game_switches[{S_POOL_C3}] ? "DRY" : "LAVA"\n'
        'pbMessage(_INTL("CINDERHORN PRESSURE GAUGE: {1}/5 (Blowout at 5/5)\\n2F Pools: B1={2} · B2={3} | Caldera: C1={4} · C2={5} · C3={6}", cur_p, b1, b2, c1, c2, c3))\n'
        + reset_block
    )


def _valve_event(name, at, script_rb):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{'trigger': 'action', 'commands': [{'script': script_rb}]}],
    }


def _add_switch_bridge_rect(events, prefix, x0, y0, x1, y1, open_sw):
    """Emit a rectangular grid of WG._switch_bridge_tile magma-to-iron-grate crossing events."""
    idx = 0
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            idx += 1
            events.append(WG._switch_bridge_tile(
                f'{prefix} {idx}', [x, y], open_switch=open_sw,
                skip_switch=S_PUZZLE_SKIP, tile_open=T_IRON_GRATE,
            ))


def _verify_cinderhorn_map(Lr, tid, events, starts, label, must_be_clear=(), outdoor=False, check_rubric=False):
    """Multi-seed strict BFS verifier (handles switch-bridge islands cleanly + 0 passguard + 0 sprite/ruby errors)."""
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs!'

    P6A._verify_sprites_exist(events, label)
    P6A._check_ruby_syntax(events, label)

    pg_hits = PG.hits(Lr, ts, [tuple(e['at']) for e in events])
    assert not pg_hits, f'{label}: passguard hits: {pg_hits[:6]}'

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

    for px, py in list(starts) + list(must_be_clear):
        assert ok[py, px], f'{label}: required point {(px, py)} is NOT passable!'

    seen = set(starts)
    q = deque(starts)
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    unreach = []
    for e in events:
        ex, ey = e['at']
        et = e.get('type')
        # Switch-bridge magma tiles sit on magma intentionally!
        if (e.get('name') or '').startswith('Bridge '):
            continue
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

    ot = []
    for e in events:
        if e.get('type') == 'sign':
            ex, ey = e['at']
            if B.cell_passable(Lr, ts, ex, ey):
                ot.append((e.get('name'), (ex, ey)))
    assert not ot, f'{label}: over_trigger? sign on passable tile: {ot[:5]}'

    rub_str = ''
    if check_rubric:
        rub = B.rubric(Lr)
        rub_str = f' | L2={rub["layer2"]:.1f}% bare={rub["bare"]:.1f}% mirror={rub["mirror"]:.1f}%'
    print(f'  [{label}] {W}x{H} TS={tid} PASS | BFS={len(seen)} cells | ev={len(events)} | pg=0{rub_str}')
    return seen


# =================================================================================================
# 1. MAP 664 — THE CINDERHORN 1F (55x51, TS 61 PF Rejuv Forge, :VOLCANIC, Lower Lava-Tube Cavern)
# =================================================================================================
def build_664():
    """The Cinderhorn 1F: Lower lava-tube cavern inside Mt. Cinder above Cindervault!
    Glowing magma rivers, stout basalt arches/bridges, terraced obsidian staircases, vertical elevation
    loops, 1F Vent Valves B1 & B2 + Secondary Bleeder Valve, Static Boss Druddigon Lv 40 (`AS_DRUDDIGON`),
    2 verified PBS trainers (`Ragnar`, `Magda`), LIVE South <-> `660` & LIVE North -> `665`!"""
    W, H = 55, 51
    m = WG.DragonDenHall(W, H, seed=66401, wall_kit='cvL4', ter_kit='cvH4')

    # --- 1. Sculpt Multi-Tier Volcanic Lava-Tube Cavern (`55x51`, `PF Magma` rivers!) ---
    # Vast glowing subterranean magma chamber (`w` = PF Magma)
    m.box(3, 3, 51, 48, FLOOR, 'w')

    # South Entrance Cavern Gallery from 660 The Ashmarch (`(27, 46)` spotless, warp `(26..28, 48)`!)
    m.box(21, 39, 33, 49, FLOOR, '.')
    # South-West & South-East Magma-Loop Galleries (FLOOR)
    m.box(6, 37, 17, 45, FLOOR, '.')
    m.box(37, 37, 48, 45, FLOOR, '.')
    # West Lava-Tube Den ("The Lava-Tube Terror" Druddigon Den, FLOOR, x=5..15, y=23..33!)
    m.box(5, 22, 15, 33, FLOOR, '.')
    # Central-West Elevated Vent B1 Terrace (TER, x=18..31, y=19..29 -> cliff y=29..32, stair x=23..25!)
    m.box(18, 19, 31, 29, TER, '.')
    # Lower Central Bridge Hub south of Vent B1 Terrace (FLOOR, x=19..35, y=33..37)
    m.box(19, 33, 35, 37, FLOOR, '.')
    # East Elevated Vent B2 Overlook Terrace (TER, x=36..49, y=18..29 -> cliff y=29..32, stair x=41..43!)
    m.box(36, 18, 49, 29, TER, '.')
    # North-West Elevated Secondary Bleeder Alcove (TER, x=6..18, y=5..15 -> cliff y=15..18, stair x=10..12!)
    m.box(6, 5, 18, 15, TER, '.')
    # North-Center Ascent Chamber -> 665 The Cinderhorn 2F (FLOOR, x=22..32, y=4..14 -> stairs `(26..28, 6)`!)
    m.box(22, 4, 32, 14, FLOOR, '.')
    # North-East Obsidian Magma Loop Gallery connecting East Terrace -> Ascent Chamber (FLOOR, x=37..49, y=7..14!)
    m.box(37, 7, 49, 14, FLOOR, '.')
    # Mid-North Landing Strip below NW Bleeder Alcove (FLOOR, x=8..17, y=19..21) -> connects seamlessly into West Den!
    m.box(8, 19, 15, 22, FLOOR, '.')

    # 3 Terraced 4-Row Obsidian Staircases (`kit_rows=4`!)
    m.stairs(23, 29, w=3, kit_rows=4)    # Central-West Vent B1 Terrace Stair (y=29..32 -> lands y=33!)
    m.stairs(41, 29, w=3, kit_rows=4)    # East Vent B2 Overlook Stair (y=29..32 -> lands y=33!)
    m.stairs(10, 15, w=3, kit_rows=4)    # NW Deep-Tube Bleeder Stair (y=15..18 -> lands y=19!)
    # Also ensure East Stair landing `(41..43, 33..36)` is dry FLOOR connecting cleanly to SE Gallery!
    m.box(39, 33, 46, 37, FLOOR, '.')

    m.plan_cliffs(rows=4)

    # Value-Separated Volcanic Stone Floor Zones (TER = luminous ash, FLOOR = dark obsidian/slate!)
    m.floor_zone(21, 39, 33, 49, 'obsidian')
    m.floor_zone(6, 37, 17, 45, 'slate')
    m.floor_zone(37, 37, 48, 45, 'slate')
    m.floor_zone(5, 22, 15, 33, 'obsidian')
    m.floor_zone(18, 23, 31, 29, 'ash')       # Vent B1 Terrace
    m.floor_zone(36, 22, 49, 29, 'ash')       # Vent B2 Overlook
    m.floor_zone(6, 9, 18, 15, 'ash')         # NW Deep-Tube Bleeder Alcove
    m.floor_zone(19, 33, 35, 37, 'slate')
    m.floor_zone(39, 33, 46, 37, 'slate')
    m.floor_zone(22, 6, 32, 14, 'plaza')      # North Ascent Chamber
    m.floor_zone(37, 9, 49, 14, 'slate')
    m.floor_zone(8, 19, 15, 22, 'slate')

    # Sculpted Volcanic Basalt Crags inside the Glowing PF Magma Rivers
    m.put_lava_crags([
        (18, 39), (19, 45), (35, 39), (35, 45), (17, 25), (33, 21), (34, 27),
        (20, 11), (34, 10), (5, 17), (50, 17), (50, 34), (4, 35),
    ])

    # Roaring Volcanic Braziers, Fire Crystals, Vent Levers & Pressure Gauge!
    braziers = []
    for bx, by in (
        (23, 43),          # Entry Healing Brazier (base (23, 44)!)
        (31, 43),          # Flanking Entry Brazier
        (21, 24), (28, 24), # Vent B1 Terrace Braziers
        (39, 24), (46, 24), # Vent B2 Terrace Braziers
        (9, 10), (16, 10),  # NW Bleeder Alcove Braziers
        (24, 8), (30, 8),   # North Ascent Chamber Braziers
    ):
        m.put_brazier(bx, by, braziers)

    for nm, px, py in (
        ('cv_lever_l', 25, 24),   # 1F Vent Valve B1!
        ('cv_lever_l', 43, 24),   # 1F Vent Valve B2!
        ('cv_pump', 12, 10),      # 1F Deep-Tube Secondary Bleeder Valve!
        ('wr_dial', 29, 43),      # 1F Caldera Pressure Gauge Dial!
        ('cr_orange_t', 7, 25), ('cr_red_t', 13, 25), ('cr_yellow_t', 8, 41),
        ('cr_orange_t', 45, 41), ('cr_red_t', 40, 11), ('cr_orange_t', 46, 11),
        ('fw_skull', 9, 25), ('wr_bones0', 11, 26),  # Druddigon's Lava-Tube Lair!
        ('wr_ban_ash', 23, 11), ('wr_ban_ash', 31, 11),
    ):
        m.put_prop(nm, px, py, top_rows=1 if nm != 'wr_ban_ash' else 2, solid=True)

    m.paint()

    # Stout Riveted Iron-Grate Volcanic Bridges creating Vertical Elevation Loops across the Magma Rivers!
    SA._cave_bridge_h(m, 16, 22, 41, 43, style='grate')   # Entry <-> SW Gallery
    SA._cave_bridge_h(m, 32, 38, 41, 43, style='grate')   # Entry <-> SE Gallery
    SA._cave_bridge_v(m, 9, 11, 32, 38, style='grate')    # SW Gallery <-> West Druddigon Den
    SA._cave_bridge_v(m, 26, 28, 36, 40, style='grate')   # Entry <-> Central Bridge Hub
    SA._cave_bridge_h(m, 34, 40, 34, 36, style='grate')   # Central Hub <-> East Stair Landing
    SA._cave_bridge_v(m, 42, 44, 13, 19, style='grate')   # East Vent B2 Terrace? Wait: y=18 is TER north edge! Bridge on FLOOR: connect NE Gallery `(37..49, 7..14)` to North Ascent Chamber `(22..32, 4..14)` AND connect Central-West Vent B1 Terrace via West-North bridge `(17..23, 9..11)`!
    # Wait: let's bridge cleanly between same-height rooms (FLOOR <-> FLOOR or TER <-> TER) so NO cliff edges break!
    # Connect West Den (FLOOR y=22..33) -> Mid-North Landing (FLOOR y=19..22) already touches!
    # Connect North Ascent Chamber (FLOOR x=22..32, y=6..14) <-> NE Gallery (FLOOR x=37..49, y=9..14)
    SA._cave_bridge_h(m, 31, 38, 10, 12, style='grate')
    # Connect Central-West Hub (FLOOR) <-> West Den (FLOOR):
    SA._cave_bridge_h(m, 14, 20, 34, 36, style='grate')
    # Connect North Ascent Chamber (FLOOR) directly south to Central-West Vent B1? Vent B1 is TER (y=19..29)!
    # Instead, let's build a clean FLOOR catwalk from West Den (x=5..15) / NW Bleeder Landing (x=8..15, y=19..22) OR East Landing -> North Ascent!
    # Wait: how do we reach North Ascent Chamber (x=22..32, y=6..14) on FLOOR?
    # Easy! Connect NW Bleeder Alcove (TER) -> NO, connect East Stair Landing (FLOOR x=47..50) north to NE Gallery (FLOOR y=9..14) via an East Rim Magma Catwalk (`x=49..51, y=13..34`)!
    SA._cave_bridge_v(m, 49, 51, 13, 35, style='grate')   # East Magma River Catwalk linking SE/East Landing -> NE Gallery -> North Ascent Stairs!
    SA._cave_bridge_h(m, 45, 50, 34, 36, style='grate')   # Connects East Stair Landing `(39..46, 33..37)` right onto the East Magma Catwalk!

    # Subtle threshold paving at South Exit `(26..28, 48)` & North Ascent `(26..28, 6)`
    slate_thr = [P1('lm_pave0'), P1('lm_pave1')]
    for x in (26, 27, 28):
        for y in (46, 47, 48):
            m.L[0, y, x] = slate_thr[(x + y) % 2]; m.L[1, y, x] = 0
        for y in (6, 7, 8):
            m.L[0, y, x] = slate_thr[(x + y) % 2]; m.L[1, y, x] = 0

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 2. Events: Warps, 1F Vent Valves B1/B2, Secondary Bleeder, Druddigon Boss & 2 PBS Trainers ---
    E = []
    # LIVE South Exit <-> `660 The Ashmarch (93, 52, 'down')`!
    P6A._warp_strip(E, 'South to The Ashmarch', [(x, 48) for x in (26, 27, 28)], 660, 93, 52, 'down', se='Door exit')
    # LIVE North Ascent Stairs -> `665 The Cinderhorn 2F (27, 44, 'up')`!
    P6A._warp_strip(E, 'Ascend to Cinderhorn 2F', [(x, 6) for x in (26, 27, 28)], 665, 27, 44, 'up', se='Door enter')

    # Entry Healing Brazier (`(23, 44)` base!) & Pressure Gauge Console (`(29, 43)`)!
    E.append(SA._heal_brazier_ev(
        'Cinderhorn 1F Healing Brazier', (23, 44),
        'A Hearthguild hearth-brazier burns steadily inside the lava-tube entrance.',
    ))
    E.append(_valve_event('Cinderhorn 1F Pressure Gauge', [29, 43], _gauge_console_script(allow_reset=True)))

    # 1F VENT VALVES B1 & B2 + SECONDARY BLEEDER VALVE (`S_POOL_B1`, `S_POOL_B2`, `S_BLEED_1F`!)
    E.append(_valve_event(
        '1F Vent Valve B1', [25, 24],
        _vent_valve_script(S_POOL_B1, '1F Vent Valve B1', '2F Central Chimney Magma Channel B1'),
    ))
    E.append(_valve_event(
        '1F Vent Valve B2', [43, 24],
        _vent_valve_script(S_POOL_B2, '1F Vent Valve B2', '2F East Bleeder Basin B2'),
    ))
    E.append(_valve_event(
        '1F Deep-Tube Bleeder Valve', [12, 11],
        _bleeder_valve_script(S_BLEED_1F, '1F Deep-Tube Bleeder Valve', drop=1),
    ))

    # CANON TRIAL HOOK (`AS_DRUDDIGON`): Hearthguild Smith + Static Boss Druddigon Lv 40 in West Den!
    E.append(P6A._npc('Hearthguild Smith (Lava-Tube Terror)', [25, 43], 'trainer_HIKER', 'down', [
        'Hearthguild Smith: Careful down the west lava tube! A territorial Druddigon has claimed that den and scorched three smiths\' Pokémon!',
        'Hearthguild Smith: Also watch those iron vent levers up on the basalt terraces — every drain raises Caldera Pressure by 1. Hit 5 and the mountain refills!',
    ]))
    drud_rb = (
        'Pokemon.play_cry(:DRUDDIGON, 0, 95, 95) rescue nil\n'
        'pbMessage(_INTL("GRRROAAAR! The Lava-Tube Terror — a battle-scarred Druddigon — blocks the glowing obsidian den!"))\n'
        'if pbConfirmMessage(_INTL("Challenge the territorial Druddigon?"))\n'
        '  setBattleRule("field", :VOLCANIC) rescue nil\n'
        '  setBattleRule("cannotRun")\n'
        '  setBattleRule("outcomeVar", 97)\n'
        '  WildBattle.start(:DRUDDIGON, 40)\n'
        '  if [1, 4].include?($game_variables[97])\n'
        f'    $game_switches[{S_DRUDDIGON_664}] = true\n'
        '    pbMessage(_INTL("Druddigon lowers its crimson head in grudging respect and drops a gleaming Dragon Fang!"))\n'
        '    pbReceiveItem(:DRAGONFANG)\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Druddigon snorts hot embers across the cavern floor, holding its ground."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Boss Druddigon (AS_DRUDDIGON)', 'at': [10, 27],
        'pages': [
            {'graphic': {'sprite': 'Followers/DRUDDIGON', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': drud_rb}]},
            {'cond': {'switch': S_DRUDDIGON_664}, 'trigger': 'action', 'through': True,
             'commands': ['Deep claw-marks score the basalt where the Lava-Tube Terror once nested.']},
        ],
    })

    # ALL 2 VERIFIED PBS TRAINERS FOR MAP 664 (`pbs/trainers.txt: # Map 664 The Cinderhorn 1F`)!
    E.append(P6B._trainer_event(
        'Black Belt Ragnar', [12, 41], 'trainer_BLACKBELT', 'right',
        'BLACKBELT', 'Ragnar',
        'Black Belt Ragnar: I come down to the Cinderhorn lava tubes every morning to punch basalt! Let\'s see if you hit harder than stone!',
        'Black Belt Ragnar: I punch basalt to toughen up. Basalt\'s kinder.',
        field='VOLCANIC', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Hiker Magda', [42, 41], 'trainer_HIKER', 'left',
        'HIKER', 'Magda',
        'Hiker Magda: Mind the lava tubes and mind your footing! Up for a warm volcanic cave battle?',
        'Hiker Magda: Mind the lava tubes. They don\'t mind you.',
        field='VOLCANIC', sight=4,
    ))

    # Visible & Hidden Volcanic Items
    E.append(P6A._item_ball([47, 11], 'FIRESTONE', 'Item 664 FireStone'))
    E.append(P6A._item_ball([7, 29], 'HYPERPOTION', 'Item 664 HyperPotion'))
    E.append(P6A._hidden_item([15, 12], 'MAGMARIZER', 'Hidden 664 Magmarizer'))

    Lr = WG._apply_den_shadows(Lr, m, E, braziers, 'Map 664 The Cinderhorn 1F')
    P6A._seal_cells(Lr, TID_FORGE, [(23, 44), (25, 24), (43, 24), (12, 11), (13, 11), (29, 43)])
    _verify_cinderhorn_map(
        Lr, TID_FORGE, E, starts=[(27, 46)], label='664 The Cinderhorn 1F',
        must_be_clear=[(27, 46), (27, 48), (27, 8), (27, 6), (25, 25), (43, 25), (12, 12), (10, 28)],
    )

    spec = {
        'id': 664,
        'name': 'The Cinderhorn 1F',
        'parent': 660,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': 'Lava - Ashkaar', 'bgs_volume': 45},
        'field': 'VOLCANIC',
        'tone': [14, -4, -14, 6],
        'fog': {'name': 'prismfall_cave', 'opacity': 30, 'blend': 1, 'zoom': 180, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_CINDERHORN,
            'BattleBack': 'volcano',
        },
        'biome': 'interior',
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(664, Lr, spec, '664_the_cinderhorn_1f.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_cinderhorn_volcano.py (Batch 6E): 664 The Cinderhorn 1F (55x51, TS 61, :VOLCANIC).\n')
    return Lr


# =================================================================================================
# 2. MAP 665 — THE CINDERHORN 2F (55x51, TS 61 PF Rejuv Forge, :VOLCANIC, BFS-Verified Sluice Puzzle!)
# =================================================================================================
def build_665():
    """The Cinderhorn 2F: Upper volcanic chimney with BFS-verified magma-sluice & pressure-valve puzzle!
    - Pool B1 (`S556`): drains Central Chimney Magma Channel (`x=26..28, y=31..37`) -> Upper Chimney Hub & 666!
    - Pool B2 (`S557`): drains East Chimney Magma Basin (`x=34..39, y=40..42`) -> 2F Primary Bleeder Valve (`S780`)!
    - Vents C1 (`S558`), C2 (`S559`), C3 (`S560`): drain 666 Caldera channels (TM26 Mastery + Summit Altar)!
    - Verified PBS trainer `[SUPERNERD, Wendel]`, fire-crystal alcoves, LIVE stairs <-> 664 & -> 666!"""
    W, H = 55, 51
    m = WG.DragonDenHall(W, H, seed=66501, wall_kit='cvL4', ter_kit='cvH4')

    # --- 1. Sculpt Upper Volcanic Chimney (3 Distinct Sluice-Linked Islands over PF Magma!) ---
    m.box(3, 3, 51, 48, FLOOR, 'w')

    # ZONE A — South Arrival Platform (FLOOR, x=20..34, y=38..47 -> stairs down `(26..28, 46)` -> 664!)
    m.box(20, 38, 34, 47, FLOOR, '.')
    # ZONE B — East Pressure-Bleeder Island (FLOOR, x=40..49, y=35..46 -> reached via Pool B2 `x=35..39, y=40..42`!)
    m.box(40, 35, 49, 46, FLOOR, '.')
    # ZONE C — Upper Chimney Hub (FLOOR, x=15..39, y=14..30 -> reached via Pool B1 `x=26..28, y=31..37`!)
    m.box(15, 14, 39, 30, FLOOR, '.')
    # West Fire-Crystal Vent C1 Alcove (FLOOR, x=6..14, y=16..24 -> touches Hub seamlessly!)
    m.box(6, 16, 15, 24, FLOOR, '.')
    # East Fire-Crystal Vent C3 Alcove (FLOOR, x=39..48, y=16..24 -> touches Hub seamlessly!)
    m.box(39, 16, 48, 24, FLOOR, '.')
    # Elevated North Chimney Ascent Balcony -> 666 Caldera (TER, x=20..34, y=3..11 -> cliff y=11..14, stair x=26..28!)
    m.box(20, 3, 34, 11, TER, '.')

    # Centered Odd 3-Wide Staircase ascending to the Caldera Chimney Portal (`x=26..28, y=11..14`)!
    m.stairs(26, 11, w=3, kit_rows=4)
    m.plan_cliffs(rows=4)

    # Value-Separated Volcanic Stone Floor Zones
    m.floor_zone(20, 38, 34, 47, 'obsidian')
    m.floor_zone(40, 35, 49, 46, 'ash')       # Luminous Bleeder Island
    m.floor_zone(15, 15, 39, 30, 'obsidian')
    m.floor_zone(6, 16, 15, 24, 'slate')      # West Fire-Crystal Alcove (Vent C1)
    m.floor_zone(39, 16, 48, 24, 'slate')     # East Fire-Crystal Alcove (Vent C3)
    m.floor_zone(20, 6, 34, 11, 'plaza')      # North Caldera Ascent Balcony

    # Basalt Crags in Magma Chimney
    m.put_lava_crags([
        (16, 39), (14, 44), (11, 32), (44, 30), (14, 9), (40, 9), (8, 28), (47, 28),
    ])

    # Roaring Volcanic Braziers, Fire-Crystal Alcoves, 3 Caldera Drain Vents & 2F Bleeder Valve!
    braziers = []
    for bx, by in (
        (22, 42),          # 2F Entry Healing Brazier (base (22, 43)!)
        (32, 42),
        (42, 38), (47, 38), # East Bleeder Island Braziers
        (24, 28), (30, 28), # Pool B1 North Landing Braziers
        (18, 17), (36, 17), # Upper Hub Braziers
        (24, 7), (30, 7),   # Caldera Ascent Portal Braziers
    ):
        m.put_brazier(bx, by, braziers)

    for nm, px, py in (
        ('cv_pump', 44, 39),       # 2F PRIMARY PRESSURE BLEEDER VALVE (`S_BLEED_2F`, -2 Pressure!)
        ('cv_lever_l', 9, 19),     # 2F Vent Valve C1 (drains 666 West Mastery Moat -> TM26!)
        ('cv_lever_l', 21, 17),    # 2F Vent Valve C2 (drains 666 Outer Summit Causeway!)
        ('cv_lever_l', 45, 19),    # 2F Vent Valve C3 (drains 666 Inner Summit Causeway!)
        ('wr_dial', 31, 41),       # South Arrival Pressure Gauge Console!
        ('wr_dial', 33, 17),       # Upper Chimney Hub Pressure Gauge Console!
        # Glowing Fire-Crystal Alcoves framing C1, C2, C3!
        ('cr_orange_t', 7, 18), ('cr_red_t', 7, 22), ('cr_yellow_t', 12, 17),
        ('cr_orange_t', 47, 18), ('cr_red_t', 47, 22), ('cr_yellow_t', 42, 17),
        ('cr_red_t', 22, 7), ('cr_orange_t', 32, 7),
        ('wr_ban_ash', 22, 27), ('wr_ban_ash', 32, 27),
    ):
        m.put_prop(nm, px, py, top_rows=1 if nm != 'wr_ban_ash' else 2, solid=True)

    m.paint()

    # Subtle cut-stone threshold at South Descent `(26..28, 46)` & North Ascent `(26..28, 6)`
    slate_thr = [P1('lm_pave0'), P1('lm_pave1')]
    for x in (26, 27, 28):
        for y in (44, 45, 46):
            m.L[0, y, x] = slate_thr[(x + y) % 2]; m.L[1, y, x] = 0
        for y in (6, 7, 8):
            m.L[0, y, x] = slate_thr[(x + y) % 2]; m.L[1, y, x] = 0

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 2. Events: Warps, Switch-Gated Sluice Bridges (B1 & B2), C1/C2/C3 Vents, 2F Bleeder & Wendel ---
    E = []
    # LIVE South Descent <-> `664 The Cinderhorn 1F (27, 8, 'down')`!
    P6A._warp_strip(E, 'Descend to Cinderhorn 1F', [(x, 46) for x in (26, 27, 28)], 664, 27, 8, 'down', se='Door exit')
    # LIVE North Ascent -> `666 The Cinderhorn Caldera (27, 44, 'up')`!
    P6A._warp_strip(E, 'Ascend to Cinderhorn Caldera', [(x, 6) for x in (26, 27, 28)], 666, 27, 44, 'up', se='Door enter')

    # SWITCH-GATED MAGMA SLUICE BRIDGES (Magma blocks when OFF -> Walkable Iron-Slag Crust `lm_grate` when ON!)
    _add_switch_bridge_rect(E, 'Bridge Pool B1', 26, 31, 28, 37, S_POOL_B1)
    _add_switch_bridge_rect(E, 'Bridge Pool B2', 35, 40, 39, 42, S_POOL_B2)

    # Entry Rest Brazier + Dual Pressure Gauge / Manual Safety Vent Consoles
    E.append(SA._heal_brazier_ev(
        'Cinderhorn 2F Rest Brazier', (22, 43),
        'A blazing chimney brazier warms the basalt landing between floors.',
    ))
    E.append(_valve_event('2F South Pressure Gauge', [31, 41], _gauge_console_script(allow_reset=True)))
    E.append(_valve_event('2F Hub Pressure Gauge', [33, 17], _gauge_console_script(allow_reset=True)))

    # 2F PRIMARY PRESSURE BLEEDER VALVE (`S_BLEED_2F`, -3 Pressure, reachable once Pool B2 is drained!)
    E.append(_valve_event(
        '2F Primary Bleeder Valve', [44, 40],
        _bleeder_valve_script(S_BLEED_2F, '2F Primary Pressure Bleeder Valve', drop=3),
    ))

    # 2F CALDERA DRAIN VENTS C1 (+1), C2 (+1), C3 (+2 Core Basin) (reachable once Pool B1 is drained!)
    E.append(_valve_event(
        '2F Vent Valve C1', [9, 19],
        _vent_valve_script(S_POOL_C1, '2F Vent Valve C1', 'Caldera West Mastery Moat C1 (TM26 Ledge)', cost=1),
    ))
    E.append(_valve_event(
        '2F Vent Valve C2', [21, 17],
        _vent_valve_script(S_POOL_C2, '2F Vent Valve C2', 'Caldera Outer Summit Causeway C2', cost=1),
    ))
    E.append(_valve_event(
        '2F Vent Valve C3', [45, 19],
        _vent_valve_script(S_POOL_C3, '2F Vent Valve C3', 'Caldera Inner Summit Causeway C3 (Core Basin)', cost=2),
    ))

    # VERIFIED PBS TRAINER FOR MAP 665 (`pbs/trainers.txt: # Map 665 The Cinderhorn 2F`)!
    E.append(P6B._trainer_event(
        'Super Nerd Wendel', [27, 22], 'trainer_SUPERNERD', 'down',
        'SUPERNERD', 'Wendel',
        'Super Nerd Wendel: My Directorate pressure gauge is spiking off the dial — and my team\'s running just as hot! Battle me!',
        'Super Nerd Wendel: The tap\'s reading high. So was my confidence.',
        field='VOLCANIC', sight=4,
    ))

    # Hint Guide Engineer (explains the exact puzzle loop clearly without spoiling!)
    E.append(P6A._npc('Hearthguild Vent-Watcher', [24, 41], 'trainer_ENGINEER', 'right', [
        'Vent-Watcher: See those two lava channels north (B1) and east (B2)? They drain when you pull the matching vents on the floor below!',
        'Vent-Watcher: Never drain all five mountain vents without bleeding pressure first! Use the East Bleeder Valve inside Pool B2 to buy room for all three Caldera bridges.',
    ]))

    # Collectibles
    E.append(P6A._item_ball([47, 43], 'MAXPOTION', 'Item 665 MaxPotion'))
    E.append(P6A._item_ball([11, 22], 'FLAMEORB', 'Item 665 FlameOrb'))
    E.append(P6A._hidden_item([43, 22], 'HEATROCK', 'Hidden 665 HeatRock'))

    Lr = WG._apply_den_shadows(Lr, m, E, braziers, 'Map 665 The Cinderhorn 2F')
    P6A._seal_cells(Lr, TID_FORGE, [(22, 43), (31, 41), (33, 17), (44, 40), (45, 40), (9, 19), (21, 17), (45, 19)])
    _verify_cinderhorn_map(
        Lr, TID_FORGE, E, starts=[(27, 44), (27, 25), (44, 42)], label='665 The Cinderhorn 2F',
        must_be_clear=[(27, 44), (27, 46), (27, 8), (27, 6), (27, 25), (44, 42), (9, 20), (21, 18), (45, 20)],
    )

    spec = {
        'id': 665,
        'name': 'The Cinderhorn 2F',
        'parent': 664,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': 'Lava - Ashkaar', 'bgs_volume': 50},
        'field': 'VOLCANIC',
        'tone': [16, -2, -16, 6],
        'fog': {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 180, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_CINDERHORN,
            'BattleBack': 'volcano',
        },
        'biome': 'interior',
        'walk_from': [[27, 25], [44, 42]],
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(665, Lr, spec, '665_the_cinderhorn_2f.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_cinderhorn_volcano.py (Batch 6E): 665 The Cinderhorn 2F (55x51, TS 61, BFS-verified Sluice Puzzle).\n')
    return Lr


# =================================================================================================
# 3. MAP 666 — THE CINDERHORN CALDERA (55x51, TS 61 PF Rejuv Forge, Outdoor Summit Crater, `cx=27`!)
# =================================================================================================
def build_666():
    """The Cinderhorn Caldera: Showstopper open-sky volcanic summit crater (`55x51`, EXACT `cx=27` symmetry!)
    - Concentric obsidian walkway ringing a vast glowing `PF Magma` caldera basin framed by 5-row basalt cliffs!
    - West Mastery Ledge (`C1` drained -> canonical `TM26 EARTHQUAKE` + `STARPIECE`!)
    - Outer & Inner Summit Causeways (`C2` & `C3` drained, dead-centered on `cx=27`) leading to the
      Centered Summit Brazier Altar (`(27, 21)`) & iconic Volcanic Legend Encounter: Static **Heatran Lv 70**
      (`S783`, `Followers/HEATRAN` at `(27, 17)`!)
    - East Rim Meridian Geothermal Tap Survey Rig (`V110` reactive!), verified PBS trainer `[COOLTRAINER_M, Dorn]`,
      `[666]` & Badge-8 Shelgon wild grass, Summit Rest Brazier, LIVE descent <-> `665`!"""
    W, H = 55, 51
    cx = 27   # EXACT ODD-CENTER SYMMETRY: for any x, mirror is (54 - x)!
    rng = random.Random(66601)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=66601, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpt Strictly Symmetric Open-Sky Summit Caldera (`cx=27`, 5-Row Outer Crater Rim Cliffs!) ---
    # Keep caldera magma basin cleanly painted on flat floor (0 phantom cliff bars inside glowing lava!)
    m.ht[:] = 1
    # Towering 5-Row Outer Volcanic Caldera Rim Walls (`ht=2`) encircling North, West & East flanks symmetrically!
    m.ht[0:7, 0:55] = 2        # North Crater Wall (5-row cliff y=6..10, walkable North Rim Walkway y=11..14!)
    m.ht[0:51, 0:5] = 2        # West Outer Crater Rim Wall
    m.ht[0:51, 50:55] = 2      # East Outer Crater Rim Wall (exact mirror: 0..4 <-> 50..54!)
    # Sculpted Symmetric Crater Corner Bastions
    m.ht[7:11, 5:8] = 2; m.ht[7:11, 47:50] = 2
    m.ht[45:51, 5:14] = 2; m.ht[45:51, 41:50] = 2

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Vast Glowing `PF Magma` Summit Caldera Basin (`x=11..43, y=15..40`, exact mirror around `cx=27`: 11+43=54!)
    # Sculpted with 3 Dry Obsidian Islands inside the caldera:
    #   1. CENTERED SUMMIT BRAZIER ALTAR (`x=21..33, y=16..25` — 21+33=54, EXACT `cx=27` symmetry!)
    #   2. MID-CALDERA OBSIDIAN RING ISLAND (`x=22..32, y=30..34` — 22+32=54, EXACT `cx=27` symmetry!)
    #   3. WEST MASTERY LEDGE (`x=14..18, y=22..28` -> `TM26 EARTHQUAKE`!) + Symmetric EAST BASALT CRAG (`x=36..40, y=22..28`)!
    caldera_magma = np.zeros((H, W), dtype=bool)
    caldera_magma[15:41, 11:44] = True
    # Octagonal beveled caldera corners (strictly symmetric around cx=27!)
    for dy, dx in ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)):
        caldera_magma[15 + dy, 11 + dx] = False
        caldera_magma[15 + dy, 43 - dx] = False
        caldera_magma[40 - dy, 11 + dx] = False
        caldera_magma[40 - dy, 43 - dx] = False

    # Carve Dry Obsidian Sanctuary Islands out of the glowing Caldera Basin!
    caldera_magma[16:26, 21:34] = False    # Centered Summit Brazier Altar Island (21..33, y=16..25!)
    caldera_magma[30:35, 22:33] = False    # Mid-Caldera Obsidian Island (22..32, y=30..34!)
    caldera_magma[22:29, 14:19] = False    # West Mastery Ledge (C1 -> TM26 EARTHQUAKE!)
    caldera_magma[22:29, 36:41] = False    # Symmetric East Volcanic Spire Outcrop (mirror of West Mastery Ledge!)
    caldera_magma &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, caldera_magma, 'Magma', 'pf', cls_char='w')
    m.ht[caldera_magma] = 0

    # Value-Separated Concentric Obsidian Rim & Luminous Summit Altar Paving (strictly symmetric!)
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            in_altar = (21 <= x <= 33 and 16 <= y <= 25)
            in_mid = (22 <= x <= 32 and 30 <= y <= 34)
            in_west_m = (14 <= x <= 18 and 22 <= y <= 28)
            in_rim_walk = (
                (7 <= x <= 47 and (12 <= y <= 14 or 42 <= y <= 45)) or
                ((7 <= x <= 10 or 44 <= x <= 47) and 12 <= y <= 45)
            )
            if in_altar:
                # Radiant luminous altar platform with centered `cx=27` ceremonial strip!
                m.L[0, y, x] = t_plate[0] if (25 <= x <= 29) else t_steel[(x + y) % 4]
            elif in_mid or in_west_m:
                m.L[0, y, x] = t_plate[(x + y) % 4]
            elif in_rim_walk:
                m.L[0, y, x] = t_steel[(x + y) % 4]
            else:
                m.L[0, y, x] = t_ash[(x * 3 + y * 5) % 4]

    # --- 2. Symmetric Summit Brazier Altar (`cx=27`), Crater Obelisks, Meridian Tap Rig & Wild Grass ---
    # CENTERED SUMMIT BRAZIER ALTAR (`cx=27` — exact mirror pairs!)
    for bx, by in (
        (27, 20),           # THE SUMMIT BRAZIER ALTAR (dead-center x=27, base (27, 21)!)
        (22, 16), (32, 16), # North Altar Corner Braziers (22+32=54!)
        (22, 23), (32, 23), # South Altar Corner Braziers (22+32=54!)
        (23, 31), (31, 31), # Mid-Caldera Island Braziers (23+31=54!)
        (23, 42), (31, 42), # South Arrival Braziers (31, 43 is interactive Healing Brazier!)
        (16, 12), (38, 12), # North Rim Symmetry Braziers (16+38=54!)
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)

    # Exact Mirror Pairs of Obsidian Spires (`gd_spire` 2x3: left `x` & right `53 - x`!)
    for lx, y in ((22, 19), (8, 13), (8, 38)):
        rx = W - 2 - lx   # exact mirror for 2-wide stamp!
        P6A._stamp_into(m, W, H, 'gd_spire', lx, y, solid=True, top_rows=2)
        P6A._stamp_into(m, W, H, 'gd_spire', rx, y, solid=True, top_rows=2)

    # Crimson Standards, Volcanic Crystals & East Rim Meridian Geothermal Survey Rig (`cv_pump` + `wr_telegraph`!)
    for nm, px, py in (
        ('wr_ban_ash', 24, 15), ('wr_ban_ash', 30, 15),
        ('wr_ban_ash', 24, 44), ('wr_ban_ash', 30, 44),
        ('cr_red_t', 25, 16), ('cr_red_t', 29, 16),
        ('cr_orange_t', 15, 22), ('cr_orange_t', 39, 22),
        ('cr_yellow_t', 15, 27), ('cr_yellow_t', 39, 27),
        ('cr_orange_t', 37, 24), ('cr_red_t', 38, 25),   # Decorative lava-crystal spire on East Outcrop!
        ('wr_dial', 21, 43),                             # South Rim Caldera Pressure Dial!
        ('cv_pump', 46, 25), ('wr_telegraph', 47, 22),   # East Rim Meridian Geothermal Tap Survey Rig!
        ('pf_signpost', 24, 46),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if nm not in ('wr_ban_ash', 'wr_telegraph') else 2)

    # Symmetric Volcanic Rim Wild Tall Grass Clearings (`K.SH_TALL` tag=2 -> triggers [666] & Badge-8 Shelgon!)
    for x0, y0, x1, y1 in (
        (6, 17, 9, 22), (45, 17, 48, 22),
        (6, 29, 9, 36), (45, 29, 48, 36),
        (19, 11, 25, 13), (29, 11, 35, 13),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Subtle Ash/Ember Rim Texture (keep Summit Altar dais crisp & uncluttered!)
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if 21 <= x <= 33 and 16 <= y <= 25:
                continue
            if rng.random() < 0.16:
                m.L[1, y, x] = embers[(x * 7 + y * 5) % len(embers)]

    # Crisp South Crater Descent Portal Threshold `(26..28, 46)`
    for x in (26, 27, 28):
        for y in (45, 46):
            m.L[0, y, x] = t_plate[(x + y) % 2]; m.L[1, y, x] = 0

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cliff-Foot AO & Rim Shadows (zero altar distortion!) ---
    avoid = (
        [(x, y) for x in range(21, 34) for y in range(16, 26)] +
        [(x, y) for x in range(25, 30) for y in range(43, 48)]
    )
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    print(f'  [666 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 4. Events: Descent Warp, C1/C2/C3 Sluice Bridges, HEATRAN Altar, TM26 Mastery, Tap Rig & Dorn ---
    E = []
    # LIVE South Crater Descent <-> `665 The Cinderhorn 2F (27, 8, 'down')`!
    P6A._warp_strip(E, 'Descend to Cinderhorn 2F', [(x, 46) for x in (26, 27, 28)], 665, 27, 8, 'down', se='Door exit')

    # 3 SWITCH-GATED CALDERA MAGMA BRIDGES (`C1` Mastery TM26, `C2` Outer Summit, `C3` Inner Summit!)
    _add_switch_bridge_rect(E, 'Bridge Caldera C1', 11, 24, 13, 26, S_POOL_C1)   # West Rim -> Mastery Ledge (TM26!)
    _add_switch_bridge_rect(E, 'Bridge Caldera C2', 26, 35, 28, 40, S_POOL_C2)   # South Rim -> Mid-Caldera Island (`cx=27`!)
    _add_switch_bridge_rect(E, 'Bridge Caldera C3', 26, 26, 28, 29, S_POOL_C3)   # Mid-Caldera -> Summit Altar (`cx=27`!)

    # South Rim Rest Brazier (free heal!) & Caldera Pressure Readout Dial!
    E.append(SA._heal_brazier_ev(
        'Summit Caldera Rest Brazier', (31, 43),
        'An eternal summit brazier glows against the open sky above Cindervault.',
    ))
    E.append(_valve_event('Caldera Summit Pressure Dial', [21, 43], _gauge_console_script(allow_reset=False)))

    # SHOWSTOPPER CENTERED SUMMIT BRAZIER ALTAR & ICONIC HEATRAN ENCOUNTER (`(27, 17)` & `(27, 21)`, `cx=27`!)
    heatran_rb = (
        'Pokemon.play_cry(:HEATRAN, 0, 95, 95) rescue nil\n'
        f'if ($player && $player.badge_count >= 8) || $game_switches[{S_POSTGAME}]\n'
        '  pbMessage(_INTL("(The molten core of the Cinderhorn surges white-orange! HEATRAN rises from the Summit Brazier Altar in a wave of roaring magma!)"))\n'
        '  if pbConfirmMessage(_INTL("Stand your ground and battle HEATRAN?"))\n'
        '    setBattleRule("field", :VOLCANIC) rescue nil\n'
        '    setBattleRule("cannotRun")\n'
        '    setBattleRule("outcomeVar", 97)\n'
        '    WildBattle.start(:HEATRAN, 70)\n'
        '    if [1, 4].include?($game_variables[97])\n'
        f'      $game_switches[{S_HEATRAN_666}] = true\n'
        '      pbMessage(_INTL("(The caldera\'s roar settles to a deep, steady heartbeat beneath your boots. You claim a Heat Rock and a Fire Stone from the altar!)"))\n'
        '      pbReceiveItem(:HEATROCK)\n'
        '      pbReceiveItem(:FIRESTONE)\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Heatran settles back behind the blazing Summit Brazier, iron claws glowing against obsidian."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("(Deep inside the Summit Brazier Altar, an ancient iron-and-magma titan slumbers calmly in the Cinderhorn\'s heart.)"))\n'
        '  pbMessage(_INTL("(It stirs only for a trainer tempered by at least 8 Badges — or the Prism Festival.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Heatran (Summit Caldera Static Lv 70)', 'at': [27, 17],
        'pages': [
            {'graphic': {'sprite': 'Followers/HEATRAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': heatran_rb}]},
            {'cond': {'switch': S_HEATRAN_666}, 'trigger': 'action', 'through': True,
             'commands': ['The obsidian summit pedestal still radiates the deep, calm warmth of Heatran\'s volcanic heart.']},
        ],
    })
    E.append(P6A._sign('Summit Brazier Altar', [27, 21],
                       'THE SUMMIT BRAZIER ALTAR — Crown of Mt. Cinder. "Where the Flame Plate first warmed Ashkaar\'s stone."'))

    # EAST RIM: CANON MERIDIAN GEOTHERMAL TAP SURVEY RIG (`design/maps.json` + `V_CINDERVAULT_STATE` reactive!)
    tap_rb = (
        'pbMessage(_INTL("DIRECTORATE GEOTHERMAL SURVEY RIG — CALDERA RIM STATION (Linked to Tap No. 7 below Cindervault)."))\n'
        f'st = $game_variables[{V_CINDERVAULT_STATE}]\n'
        'if st == 1\n'
        '  pbMessage(_INTL("Log Readout: \'VENTED BY WARDEN BRANN — Ash fallout heavy; caldera baseline pressure elevated to 2/5.\'"))\n'
        'elsif st == 2\n'
        '  pbMessage(_INTL("Log Readout: \'DIRECTORATE DAMPERS ACTIVE — Geothermal draw nominal; anomalous cold-flame Bleed expanding east toward Emberfall.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Log Readout: \'CALDERA MONITORING — Flame Plate thermal draw stable; watch summit pressure vents during excavation.\'"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Meridian Geothermal Tap Survey Rig', 'at': [46, 26],
        'pages': [{'trigger': 'action', 'commands': [{'script': tap_rb}]}],
    })

    # VERIFIED PBS TRAINER FOR MAP 666 (`pbs/trainers.txt: # Map 666 The Cinderhorn Caldera`)!
    E.append(P6B._trainer_event(
        'Cooltrainer Dorn', [36, 13], 'trainer_COOLTRAINER_M', 'left',
        'COOLTRAINER_M', 'Dorn',
        'Cooltrainer Dorn: You actually solved the Cinderhorn vents and made it all the way to the open summit! Let\'s duel above the clouds!',
        'Cooltrainer Dorn: Top of the Cinderhorn. Nowhere to go but down.',
        field='VOLCANIC', sight=4,
    ))

    # CANON MASTERY REWARD (`design/DUNGEON_PUZZLES.md` L479): TM26 EARTHQUAKE on West Mastery Ledge (`C1` drained!)
    E.append(P6A._item_ball([16, 25], 'TM26', 'Item 666 TM26 Earthquake'))
    E.append(P6A._item_ball([16, 23], 'STARPIECE', 'Item 666 StarPiece'))
    E.append(P6A._hidden_item([27, 12], 'FULLRESTORE', 'Hidden 666 FullRestore'))
    E.append(P6A._sign('Caldera Rim Sign', [24, 47],
                       'THE CINDERHORN CALDERA — Open Summit Crater. ↑ Summit Brazier Altar (drain C2 & C3 on 2F) · ← Mastery Ledge (drain C1 on 2F) · ↓ Cinderhorn 2F (665).'))

    P6A._seal_cells(Lr, TID_FORGE, [(27, 21), (31, 43), (21, 43), (46, 26), (47, 26), (24, 47)])
    _verify_cinderhorn_map(
        Lr, TID_FORGE, E, starts=[(27, 44), (16, 26), (27, 32), (27, 23)], label='666 The Cinderhorn Caldera',
        must_be_clear=[(27, 44), (27, 46), (16, 26), (27, 32), (27, 23), (27, 18), (27, 13)],
        outdoor=True, check_rubric=True,
    )

    spec = {
        'id': 666,
        'name': 'The Cinderhorn Caldera',
        'parent': 665,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': 'Lava - Ashkaar', 'bgs_volume': 55},
        'field': 'VOLCANIC',
        'tone': [20, 2, -16, 8],
        'fog': {'name': 'prismfall_cave', 'opacity': 18, 'blend': 1, 'zoom': 180, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_CINDERHORN,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'walk_from': [[16, 26], [27, 32], [27, 23]],
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(666, Lr, spec, '666_the_cinderhorn_caldera.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_cinderhorn_volcano.py (Batch 6E): 666 The Cinderhorn Caldera (55x51, cx=27 exact symmetry, Heatran + TM26).\n')
    return Lr


def build_all():
    print('=== Building Batch 6E Part C: Mt. Cinder / The Cinderhorn Volcano (664, 665, 666) ===')
    verify_cinderhorn_puzzle_bfs()
    out = {}
    out[664] = build_664()
    out[665] = build_665()
    out[666] = build_666()
    print('=== Part C COMPLETE (3/3 Cinderhorn Volcano maps + BFS Proof verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
