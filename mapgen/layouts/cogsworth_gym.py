#!/usr/bin/env python3
"""mapgen/layouts/cogsworth_gym.py — Act IV Batch 4C: Cogsworth Gym 15 — Foundry Works (4 Maps: 410..413, Warden Magnus).

Monumental Riveted-Steel & Brass Foundry Architecture on Tileset 60 ("PF Rejuv Lumen", `cvQ` hazard-striped steel, `:FACTORY`):
  - 410 Cogsworth Gym - Entrance      (23x19, TS 60 cvQ, :FACTORY)
      * Grand industrial turbine atrium flanked by sunken turbine chasms (`lm_deep0..5` + `lm_gen`, `lm_pylon`, `lm_steam0/1`).
      * Twin brass Warden statues (`lm_statue`), 4 intact blazing foundry braziers (`fw_brazier`), Gym Guide (`:FACTORY` field
        strategy tips), Klink Foreman (`Followers/KLINK`), Foundry Rest Bench (full party heal), interactive Demo Valve & Lamp,
        visible SYNTHETICSEED, 3-wide south exit (10..12, 18) <-> C400_GYM (400), North Portal (11, 4) -> 411!
  - 411 Cogsworth Gym - Puzzle Room 1 ("Gear-Bridge Assembly", 29x25, TS 60 cvQ, :FACTORY)
      * Safe Teach + Coupled Gear-Bridge & Steam-Valve Foundry Puzzle over deep turbine chasm:
          - 5 Suspended Steel Platforms (P0..P4) + 6 Planar Coupled Gear-Bridges (G1..G6) + 3 Brass Steam-Valves
            (A=S375, B=S376, C=S377) + 4-Beat Tolerance Time-Clock (V375: 0..3)!
          - Rules:
              G1 (P0<->P1): A==0 or C==1          G2 (P1<->P2): A==1
              G3 (P0<->P2): A != B (A^B==1)       G4 (P2<->P3): A==1 and B==1 and C==0
              G5 (P3<->P0): C==1                  G6 (P2<->P4): A==0 and B==1 and C==1 and T==2
          - Pure-Model Exhaustive BFS Proof over ALL 5*2*2*2*4 = 160 states: proves exact non-trivial shortest path
            using ALL 3 valves, the Time-Clock, and ALL 6 bridges, 0 bypasses, and 0 soft-locks from every reachable state!
          - 2 Verified [FREE] PBS Gym Trainers: [ENGINEER, Brace] & [SUPERNERD, Garrod] (100% open sightlines!),
            Klink Foreman (live status, 3-tier hints, Reset, S301 Puzzle Skip), visible METALCOAT on P4!
  - 412 Cogsworth Gym - Puzzle Room 2 ("Crane & Press Bay", 29x25, TS 60 cvQ, :FACTORY)
      * Escalated 2-Stage Multi-Valve + Overhead Crane Crate-Jam Foundry Puzzle + Pre-Warden Healing Station:
          - 5 Zones (S South Crane Gantry, W West Valve X, M Mid Safe Alcove, E East Valve Y, N North Heal Landing)
          - Segment 1 (S<->M): Press P1 (slams EVEN beats 0,2) + Press P2 (slams ODD beats 1,3 — jammable via Crate 1 on
            Lane 2 when Valve X=ON & Clock=1 -> S477!)
          - Segment 2 (M<->N): Press P3 (slams ODD beats 1,3) + Press P4 (slams EVEN beats 0,2 — jammable via Crate 2 on
            Lane 3 when Valve Y=ON & Clock=2 -> S379!)
          - Pure-Model Exhaustive BFS Proof over ALL 5*2*2*4*2*2 = 640 states: proves BOTH crane jams are strictly
            mandatory (0 bypasses) and 100% of reachable states can reach N (0 soft-locks)!
          - 4 Verified [FREE] PBS Gym Trainers (completing ALL 6 canonical Gym 15 trainers with 100% open sightlines!):
            [SCIENTIST, Thora], [SUPERNERD, Nim], [COOLTRAINER_M, Galen], [MERIDIAN_DIRECTORATE, Mallory]!
          - Foundry Field-Medic Healing Station on North Landing N right before Warden Magnus + visible FULLRESTORE!
  - 413 Cogsworth Gym - Warden Arena  (23x21, TS 60 cvQ, :FACTORY)
      * Monumental Foundry Turbine Floor: clean white-and-steel battle court (`lm_plaza` + brass `lm_inlay_*`),
        sunken turbine chasms, Elevated 3-Row Brass-and-Iron North Podium with 5-wide steel stairs flanked by twin
        towering `lm_core` turbines, `lm_pylon`s & 4 intact blazing braziers!
      * Warden Magnus Strade (`MAGNUS`) + Metagross "Engine" (`Followers/METAGROSS`): canonical Ch16 dialogue ->
        `Prismfall.gym_battle(15, double: false)` -> Tolerance Badge (`Prismfall.award_badge(15)`) + TM91 Flash Cannon
        + sets V137 = 3!
      * East Fast-Return Turbine Lift Pad (19, 15) -> direct shortcut back to 410 Entrance (11, 16, down)!

Run:
    /usr/bin/python3 -I mapgen/layouts/cogsworth_gym.py
"""
import os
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
from cavekit import Cave, FLOOR, TER, MASS
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID = 60
FIELD = 'FACTORY'
COG_POS = [0, 20, 15]

# Canonical Gym 15 Integer Flag IDs (strictly within 375..379 & 475..479 — ZERO collisions repo-wide!)
V_TICK_411 = 375         # 411 Tolerance Time-Clock (0..3)
V_TICK_412 = 376         # 412 Crane Bay Tolerance Clock (0..3)
V_HINT_411 = 377         # 411 Klink Foreman hint tier
V_HINT_412 = 378         # 412 Klink Foreman hint tier
V_CH16_STEP = 137        # CH16_STEP (413 sets >= 3 on defeating Warden Magnus)

S_VALVE_A = 375          # 411 Steam-Valve A
S_VALVE_B = 376          # 411 Steam-Valve B
S_VALVE_C = 377          # 411 Steam-Valve C
S_LINE_DONE = 378        # 411 Puzzle Skip / Clear flag
S_P4_JAM = 379           # 412 Press P4 Jammed Forever by Crate 2
S_VALVE_X = 475          # 412 Conveyor Valve X (Lane 2 direction)
S_VALVE_Y = 476          # 412 Conveyor Valve Y (Lane 3 direction)
S_P2_JAM = 477           # 412 Press P2 Jammed Forever by Crate 1
S_PUZZLE_SKIP = 301      # Core PUZZLE_SKIP mirror

# Verified TS 60 Industrial Factory Tile IDs
T_LEVER_L = P1('cv_lever_l')
T_LEVER_R = P1('cv_lever_r')
T_DIAL = P1('wr_dial')
T_LAMP_OFF = P1('lm_lamp')
T_LAMP_ON = P1('lm_lamp_on')
T_ALARM_ON = P1('lm_alarm_on')
T_LATCH_SHUT = P1('lm_latch')
T_LATCH_OPEN = P1('lm_latch_open')
T_PDOOR_SHUT = P1('lm_pdoor')
T_PDOOR_OPEN = P1('lm_pdoor_open')
T_GRATE_ON = P1('lm_grate')
T_GRATE_OFF = P1('lm_grate_off')
T_STRIP_H_ON = P1('lm_strip_h_on')
T_STRIP_V_ON = P1('lm_strip_v_on')
T_CART = P1('cv_cart')
T_CRATE = P1('wr_supply')
T_BOLLARD = P1('lm_bollard')
T_HULL_UNDER = P1('qy_f1m0')
T_DEEPS = [P1('lm_deep%d' % i) for i in range(6)]
T_STEELS = [P1('Q_f%d' % i) for i in range(4)]
T_PLATES = [P1('T_f%d' % i) for i in range(4)]
T_OBSIDIAN = [P1('Z_f%d' % i) for i in range(4)]
T_PLAZA = [P1('lm_plaza0'), P1('lm_plaza1')]


# =================================================================================================
# PURE-MODEL MATHEMATICAL BFS PROOFS (411 Gear-Bridge Assembly & 412 Crane & Press Bay)
# =================================================================================================
def prove_411_bfs():
    """Exhaustive pure-model BFS over ALL 5*2*2*2*4 = 160 states of Room 411.
    Proves:
      1) Non-trivial shortest path from (P0, 0,0,0,0) to P4 using ALL 3 valves, Time-Clock & ALL 6 bridges!
      2) 0 bypasses (cannot reach P4 without A=0, B=1, C=1, T=2; cannot reach P3 without A=1, B=1).
      3) 0 soft-locks: EVERY SINGLE reachable state has a valid path to P4!
    """
    def bridges_open(a, b, c, t):
        edges = []
        if (a == 0) or (c == 1):
            edges.append(('G1', 0, 1))
        if a == 1:
            edges.append(('G2', 1, 2))
        if (a ^ b) == 1:
            edges.append(('G3', 0, 2))
        if (a == 1) and (b == 1) and (c == 0):
            edges.append(('G4', 2, 3))
        if c == 1:
            edges.append(('G5', 3, 0))
        if (a == 0) and (b == 1) and (c == 1) and (t == 2):
            edges.append(('G6', 2, 4))
        return edges

    def neighbors(st):
        p, a, b, c, t = st
        out = []
        for gname, u, v in bridges_open(a, b, c, t):
            if p == u:
                out.append((f'cross_{gname}({u}->{v})', (v, a, b, c, t)))
            elif p == v:
                out.append((f'cross_{gname}({v}->{u})', (u, a, b, c, t)))
        if p == 1:
            out.append(('flip_A', (p, 1 - a, b, c, t)))
        if p == 2:
            out.append(('flip_B', (p, a, 1 - b, c, t)))
            out.append(('punch_Clock', (p, a, b, c, (t + 1) % 4)))
        if p == 3:
            out.append(('flip_C', (p, a, b, 1 - c, t)))
        return out

    start = (0, 0, 0, 0, 0)
    q = deque([start])
    parent = {start: (None, None)}
    first_goal = None
    while q:
        st = q.popleft()
        if st[0] == 4 and first_goal is None:
            first_goal = st
        for act, nxt in neighbors(st):
            if nxt not in parent:
                parent[nxt] = (st, act)
                q.append(nxt)

    assert first_goal is not None, '411 BFS FAIL: Goal P4 unreachable!'
    # Reconstruct shortest path
    path = []
    cur = first_goal
    while cur != start:
        prev, act = parent[cur]
        path.append(act)
        cur = prev
    path.reverse()

    # Check ALL 6 bridges & all 3 valves & clock are exercised in the optimal solution!
    joined = ' '.join(path)
    for req in ('G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'flip_A', 'flip_B', 'flip_C', 'punch_Clock'):
        assert req in joined, f'411 BFS FAIL: shortest path bypassed {req}! path={path}'

    # Reverse-BFS from ALL goal states (p == 4) to prove 0 soft-locks from EVERY reachable state!
    all_reachable = set(parent.keys())
    rev = {st: [] for st in all_reachable}
    for st in all_reachable:
        for _, nxt in neighbors(st):
            if nxt in rev:
                rev[nxt].append(st)
    can_win = {st for st in all_reachable if st[0] == 4}
    rq = deque(can_win)
    while rq:
        st = rq.popleft()
        for prev in rev[st]:
            if prev not in can_win:
                can_win.add(prev)
                rq.append(prev)
    softlocks = all_reachable - can_win
    assert not softlocks, f'411 BFS FAIL: {len(softlocks)} soft-lock states found: {list(softlocks)[:5]}'

    print(f'  [BFS PROOF] Map 411 Gear-Bridge Assembly: {len(all_reachable)}/160 reachable states, 0 soft-locks, '
          f'exact {len(path)}-action optimal solution using G1..G6 + A,B,C + Clock!')
    print(f'              Optimal path: {" -> ".join(path)}')
    return path


def prove_412_bfs():
    """Exhaustive pure-model BFS over ALL 5*2*2*4*2*2 = 640 states of Room 412.
    Zones: 0=S (South Crane Gantry), 1=W (West Valve X), 2=M (Mid Safe Alcove & Upper Crane Relay),
           3=E (East Valve Y), 4=N (North Pre-Warden Heal Landing).
    Proves:
      1) BOTH Crate 1 (jamming P2) and Crate 2 (jamming P4) are strictly mandatory (0 bypasses!).
      2) Exact optimal action path from (0, 0, 0, 0, 0, 0) to zone 4 (N).
      3) 0 soft-locks: EVERY SINGLE reachable state has a valid path to N!
    """
    def neighbors(st):
        z, x, y, t, j2, j4 = st
        out = []
        # S <-> W always open
        if z == 0:
            out.append(('walk_S->W', (1, x, y, t, j2, j4)))
        elif z == 1:
            out.append(('walk_W->S', (0, x, y, t, j2, j4)))
        # M <-> E always open
        if z == 2:
            out.append(('walk_M->E', (3, x, y, t, j2, j4)))
        elif z == 3:
            out.append(('walk_E->M', (2, x, y, t, j2, j4)))

        # Segment 1 (S <-> M): P1 open on ODD beats (1,3), P2 open on EVEN beats (0,2) OR j2==1
        seg1_open = (t in (1, 3)) and ((t in (0, 2)) or j2 == 1)
        if seg1_open:
            if z == 0:
                out.append(('cross_Seg1(S->M)', (2, x, y, t, j2, j4)))
            elif z == 2:
                out.append(('cross_Seg1(M->S)', (0, x, y, t, j2, j4)))

        # Segment 2 (M <-> N): P3 open on EVEN beats (0,2), P4 open on ODD beats (1,3) OR j4==1
        seg2_open = (t in (0, 2)) and ((t in (1, 3)) or j4 == 1)
        if seg2_open:
            if z == 2:
                out.append(('cross_Seg2(M->N)', (4, x, y, t, j2, j4)))
            elif z == 4:
                out.append(('cross_Seg2(N->M)', (2, x, y, t, j2, j4)))

        # Valves
        if z == 1:
            out.append(('flip_X', (z, 1 - x, y, t, j2, j4)))
        if z == 3:
            out.append(('flip_Y', (z, x, 1 - y, t, j2, j4)))
        # Clocks on S (0) and M (2)
        if z in (0, 2):
            out.append(('punch_Clock', (z, x, y, (t + 1) % 4, j2, j4)))
        # Crane consoles on S (0) and M (2): Drop Lane 2 (jams P2 if X==1 & t==1); Drop Lane 3 (jams P4 if Y==1 & t==2)
        if z in (0, 2):
            if x == 1 and t == 1 and j2 == 0:
                out.append(('drop_Crate1_JamP2', (z, x, y, t, 1, j4)))
            if y == 1 and t == 2 and j4 == 0:
                out.append(('drop_Crate2_JamP4', (z, x, y, t, j2, 1)))
        return out

    start = (0, 0, 0, 0, 0, 0)
    q = deque([start])
    parent = {start: (None, None)}
    first_goal = None
    while q:
        st = q.popleft()
        if st[0] == 4 and first_goal is None:
            first_goal = st
        for act, nxt in neighbors(st):
            if nxt not in parent:
                parent[nxt] = (st, act)
                q.append(nxt)

    assert first_goal is not None, '412 BFS FAIL: Goal N unreachable!'
    assert first_goal[4] == 1 and first_goal[5] == 1, f'412 BFS FAIL: Goal reached without jamming both presses! {first_goal}'

    path = []
    cur = first_goal
    while cur != start:
        prev, act = parent[cur]
        path.append(act)
        cur = prev
    path.reverse()

    # Verify 0 bypasses: NO state with z==4 has j2==0 or j4==0
    for st in parent:
        if st[0] == 4:
            assert st[4] == 1 and st[5] == 1, f'412 BFS FAIL: Bypass found at {st}!'

    # Reverse-BFS from all goal states to prove 0 soft-locks from EVERY reachable state!
    all_reachable = set(parent.keys())
    rev = {st: [] for st in all_reachable}
    for st in all_reachable:
        for _, nxt in neighbors(st):
            if nxt in rev:
                rev[nxt].append(st)
    can_win = {st for st in all_reachable if st[0] == 4}
    rq = deque(can_win)
    while rq:
        st = rq.popleft()
        for prev in rev[st]:
            if prev not in can_win:
                can_win.add(prev)
                rq.append(prev)
    softlocks = all_reachable - can_win
    assert not softlocks, f'412 BFS FAIL: {len(softlocks)} soft-lock states found: {list(softlocks)[:5]}'

    print(f'  [BFS PROOF] Map 412 Crane & Press Bay: {len(all_reachable)}/640 reachable states, 0 bypasses, 0 soft-locks, '
          f'exact {len(path)}-action optimal solution!')
    print(f'              Optimal path: {" -> ".join(path)}')
    return path


# =================================================================================================
# Shared Foundry Gym Architecture, Floating Deck Chasms & Strict Anti-P0 Verifier
# =================================================================================================
def _new_foundry_hall(W, H, seed):
    m = Cave(W, H, 'Q', seed=seed, pool='Cave Pool', tid=TID)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'qy', FLOOR: 'cvQ', MASS: 'cvQ', 'default': 'cvQ'}
    return m


def _put_over(m, name, x, y, solid=True):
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


def _place_brazier(m, bx, by, braziers):
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    braziers.append((bx, by))


def _dress_north_bulkhead(m, mon_xs=(), vent_xs=(), alarm_xs=()):
    """Mount industrial telemetry screens, exhaust louvers & indicator beacons cleanly on cvQ north wall (y=1..2)."""
    mon = STAMPS['lm_monitors']['layers']
    for mx in mon_xs:
        for dy in range(2):
            for dx in range(2):
                t = next((int(mon[z][dy][dx]) for z in (2, 1, 0) if int(mon[z][dy][dx])), 0)
                if t and m.inb(mx + dx, 1 + dy):
                    m.over.append((2, mx + dx, 1 + dy, t))
    for vx in vent_xs:
        if m.inb(vx, 1):
            m.over.append((2, vx, 1, P1('lm_vent')))
            m.over.append((2, vx, 2, P1('lm_junction_on')))
    for ax in alarm_xs:
        if m.inb(ax, 2):
            m.over.append((2, ax, 2, P1('lm_alarm_on')))


def _assert_braziers_intact(Lr, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _paint_carpet(m, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            part = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')
            m.L[0, y, x] = P1('lm_carpet_' + (part or 'c'))


def _paint_inlay_box(m, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cls[y, x] != '.' or m.cliff[y, x]:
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


def _paint_chasm_and_decks(m, chasm_box, decks, bridges=(), hull_under=True):
    """Fill chasm_box with dark turbine chasm (lm_deep, solid), then paint suspended steel decks & walkable bridges!"""
    palettes = {
        'steel': T_STEELS,
        'plate': T_PLATES,
        'obsidian': T_OBSIDIAN,
        'plaza': T_PLAZA,
    }
    cx0, cy0, cx1, cy1 = chasm_box
    is_walk = np.zeros((m.H, m.W), dtype=bool)
    for x0, y0, x1, y1, _ in decks:
        for y in range(max(0, y0), min(m.H, y1 + 1)):
            for x in range(max(0, x0), min(m.W, x1 + 1)):
                if m.cls[y, x] == '.' and not m.cliff[y, x]:
                    is_walk[y, x] = True
    bridge_set = set()
    for bpts, _ in bridges:
        for bx, by in bpts:
            if m.inb(bx, by):
                is_walk[by, bx] = True
                bridge_set.add((bx, by))

    # 1) Chasm abyss
    for y in range(max(0, cy0), min(m.H, cy1 + 1)):
        for x in range(max(0, cx0), min(m.W, cx1 + 1)):
            if m.cls[y, x] == '.' and not m.cliff[y, x] and not is_walk[y, x]:
                m.L[0, y, x] = T_DEEPS[(x * 7 + y * 13) % len(T_DEEPS)]
                if hull_under and y > 0 and is_walk[y - 1, x]:
                    m.L[0, y, x] = T_HULL_UNDER

    # 2) Deck plating
    for x0, y0, x1, y1, kind in decks:
        pal = palettes[kind]
        for y in range(max(0, y0), min(m.H, y1 + 1)):
            for x in range(max(0, x0), min(m.W, x1 + 1)):
                if m.cls[y, x] == '.' and not m.cliff[y, x]:
                    m.L[0, y, x] = pal[(x * 3 + y * 5) % len(pal)]

    # 3) Walkable steel grate bridges with glowing directional conduit strips!
    for bpts, kind in bridges:
        tile = T_GRATE_ON if kind == 'grate' else (T_STRIP_H_ON if kind == 'h' else T_STRIP_V_ON)
        for bx, by in bpts:
            if m.inb(bx, by) and m.cls[by, bx] == '.' and not m.cliff[by, bx]:
                m.L[0, by, bx] = tile
    return is_walk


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


def _trainer(at, ttype, name, d, intro, after, sight=2):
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
        'rules': [f'setBattleRule("field", :{FIELD})'],
    }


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


def _verify_gym_map(Lr, events, start, label, must_be_clear=(), braziers=(), exit_row=None, ignore_solid_gates=False):
    import build as B
    ts = R.tilesets()[TID]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs!'

    # ZERO tag==12 ice, ZERO pf_glow!
    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), TID).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: unintended tag==12 ice tile {t} at {(x,y)}'

    # Duplicate event coords check
    seen_xy = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen_xy, f'{label}: duplicate event at {pt}: {seen_xy[pt]} vs {e.get("name")}'
        seen_xy[pt] = e.get('name') or e.get('type')

    # Passguard
    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')] + list(must_be_clear)
    PG.guard(Lr, TID, ev_pts, label)
    if braziers:
        _assert_braziers_intact(Lr, braziers, label)

    # Zero over_trigger? traps!
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} at {(ax,ay)} on passable tile!'
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            trig = pg0.get('trigger', 'action')
            g = pg0.get('graphic') or {}
            if trig == 'action' and not (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: no-gfx action event {e.get("name")} at {(ax,ay)} on passable tile!'

    # Walkable grid (optionally treating switchable Hydraulic Bridge Gates / Presses as passable so static BFS matches build.py!)
    solid_ev = set()
    for e in events:
        if e.get('type') in ('npc', 'trainer', 'item'):
            if not e.get('hidden'):
                solid_ev.add(tuple(e['at']))
        elif e.get('type') == 'event':
            nm = e.get('name', '')
            if ignore_solid_gates and (nm.startswith('Gate_') or nm.startswith('Press_')):
                continue
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_ev.add(tuple(e['at']))

    ok = np.array([[B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)], dtype=bool)
    for mp in must_be_clear:
        assert ok[mp[1], mp[0]], f'{label}: must_be_clear {mp} is NOT walkable!'
    assert ok[start[1], start[0]], f'{label}: start {start} is NOT walkable!'

    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                seen.add((nx, ny))
                q.append((nx, ny))

    # Open trainer sightlines!
    dir_vec = {'down': (0, 1), 'up': (0, -1), 'left': (-1, 0), 'right': (1, 0)}
    for e in events:
        if e.get('type') == 'trainer':
            tx, ty = int(e['at'][0]), int(e['at'][1])
            dx, dy = dir_vec[e.get('dir', 'down')]
            for step in range(1, int(e.get('sight', 2)) + 1):
                nx, ny = tx + dx * step, ty + dy * step
                assert 0 <= nx < W and 0 <= ny < H and ok[ny, nx], (
                    f'{label}: trainer {e["trainer"]} sightline blocked at step {step} {(nx,ny)}!'
                )

    # All events reachable
    missing = []
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        if et in ('exit', 'warp'):
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: warp/exit {e.get("name")} at {at} is solid!'
            if at not in seen:
                missing.append((e.get('name'), at))
        else:
            reach = (at in seen) or any((at[0] + dx, at[1] + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
            if not reach:
                missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    stranded = sum(1 for y in range(H) for x in range(W) if ok[y, x] and (x, y) not in seen)
    cut_pct = 100.0 * stranded / max(1, int(ok.sum()))
    assert cut_pct <= 2.0, f'{label}: {stranded} walkable tiles ({cut_pct:.1f}%) stranded!'

    if exit_row is not None:
        touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('exit', 'warp')}
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    _check_ruby_syntax(events, label)
    print(f'  [PASS] {label}: BFS={len(seen)}/{int(ok.sum())} ({cut_pct:.1f}% stranded), 0 traps, 0 leaks, Ruby OK')


def _write_gym_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid:03d}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid:03d}.npy'
    body = yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True)
    with open(os.path.join(SPEC_DIR, filename), 'w', encoding='utf-8') as f:
        f.write(header + body)
    print(f'Wrote specs/{filename} and data/raw/{mid:03d}.npy ({Lr.shape[2]}x{Lr.shape[1]})')


# =================================================================================================
# 1. MAP 410 — COGSWORTH GYM - ENTRANCE (23x19, Grand Industrial Turbine Atrium, :FACTORY!)
# =================================================================================================
def build_410():
    W, H = 23, 19
    m = _new_foundry_hall(W, H, seed=410)
    m.box(2, 2, 20, 16, FLOOR, '.')
    m.box(9, 16, 13, 17, FLOOR, '.')
    m.box(10, 17, 12, 18, FLOOR, '.')
    m.plan_cliffs(rows=3)

    E = []
    braziers = []

    # South 3-wide Exit (10..12, 18) <-> C400_GYM (400 Cogsworth!)
    for sx in (10, 11, 12):
        E.append({'type': 'exit', 'name': f'Exit Gym 15 {sx}', 'at': [sx, 18], 'link': 'C400_GYM', 'arrive': [11, 17, 'up']})

    # North Bulkhead Portal (11, 4) -> 411 Puzzle Room 1 (14, 22, up)
    E.append({
        'type': 'warp',
        'name': 'Portal to Puzzle Room 1 (411)',
        'at': [11, 4],
        'to': {'map': 411, 'x': 14, 'y': 22, 'dir': 'up'},
        'se': 'Door enter',
    })

    # Gym Guide (:FACTORY Field Strategy Tips!)
    E.append(_make_npc('Gym Guide', (9, 14), 'NPC 21', 'right', [
        "Gym Guide: Yo, champ in the making! Welcome to Cogsworth's Foundry Works — Warden Magnus Strade's Steel-type fortress!",
        "Gym Guide: Every battle in here runs on the FACTORY FIELD: Steel moves hit 1.5x harder, Electric and Fire hit 1.2x harder, and Gear Grind hits DOUBLE!",
        "Gym Guide: Hot tip — damaging Fire moves have a 30% chance to soften a Steel target's Defense by 1 stage! Or bring Explosion / three Earthquakes to smash the catwalks into a Scrapyard!",
        "Gym Guide: Synthetic Seeds boost Attack and Speed on entry here. Good luck — Magnus hates anyone running late!",
    ]))

    # Klink Foreman (canonical GYM_PUZZLES.md L1681!)
    E.append(_make_npc('Klink Foreman', (13, 14), 'Followers/KLINK', 'left', [
        "Klink Foreman: Krr-clack! \"The line moves when you move. Mr. Strade likes it that way.\"",
        "Klink Foreman: Ahead lie the Gear-Bridge Assembly (411) and the Crane & Press Bay (412). Pull the brass steam-valves in sequence, synchronize the four-beat tolerance clock, and feed iron crates to the steam presses!",
    ], step_anime=True))

    # Foundry Rest Bench (West Turbine Alcove: (4, 15) & (5, 15) — solid bench prop!)
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A riveted leather-and-brass foundry rest bench humming gently beside the warm steam ducts. Rest your team?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Your Pokémon feel refreshed and calibrated to ±0.00mm!"))\n'
        'end'
    )
    for bx in (4, 5):
        E.append({
            'type': 'event',
            'name': f'Foundry Rest Bench {bx}',
            'at': [bx, 15],
            'pages': [{'trigger': 'action', 'commands': [{'script': rest_ruby}]}],
        })

    # Twin Brass Warden Statues plaques (on solid statue bases (7, 15) & (15, 15)!)
    statue_txt = (
        "COGSWORTH GYM — FOUNDRY WORKS.\n"
        "WARDEN: MAGNUS STRADE (Artificer · Steel · :FACTORY Field).\n"
        "CERTIFIED CHALLENGERS: Rook Calder · Renata Sallow."
    )
    E.append(_sign('Brass Statue West', (7, 15), statue_txt))
    E.append(_sign('Brass Statue East', (15, 15), statue_txt))

    # Interactive Demo Brass Valve & Indicator Lamp (East Practice Bay — safe teach preview!)
    demo_valve_ruby = (
        'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
        'cur = $game_self_switches[[410, @event_id, "A"]]\n'
        '$game_self_switches[[410, @event_id, "A"]] = !cur\n'
        '$game_map.events.each do |eid, ev|\n'
        '  if ev.name.to_s == "DemoLamp"\n'
        '    $game_self_switches[[410, eid, "A"]] = !cur\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
        'if !cur\n'
        '  pbMessage(_INTL("Click-hiss! Practice Valve shifted RIGHT — the cyan gear-bridge indicator lamp above it lit up!"))\n'
        'else\n'
        '  pbMessage(_INTL("Click-hiss! Practice Valve shifted LEFT — indicator lamp powered down."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Demo Steam-Valve',
        'at': [15, 8],
        'pages': [
            {'graphic': {'tile': T_LEVER_L}, 'trigger': 'action', 'commands': [{'script': demo_valve_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action', 'commands': [{'script': demo_valve_ruby}]},
        ],
    })
    E.append({
        'type': 'event',
        'name': 'DemoLamp',
        'at': [16, 7],
        'pages': [
            {'graphic': {'tile': T_LAMP_OFF}, 'trigger': 'action',
             'commands': ["Practice Indicator Lamp: Dim. Flip the brass valve beside me to watch how Strade Works' coupled valves signal active bridges!"]},
            {'cond': {'self': 'A'}, 'graphic': {'tile': T_LAMP_ON}, 'trigger': 'action',
             'commands': ["Practice Indicator Lamp: LIT CYAN — Bridge/conveyor line active!"]},
        ],
    })

    # Visible SYNTHETICSEED Poké Ball in East Gear Alcove
    E.append(_visible_item((18, 15), 'SYNTHETICSEED', 'Item 410 SyntheticSeed'))

    # Paint Atrium Deck + Flanking Sunken Turbine Chasms
    m.paint()
    decks = [
        (5, 4, 17, 16, 'steel'),
        (2, 13, 20, 16, 'plate'),
        (9, 16, 13, 17, 'steel'),
        (10, 17, 12, 18, 'steel'),
    ]
    _paint_chasm_and_decks(m, (2, 4, 20, 16), decks, hull_under=True)
    _paint_carpet(m, 10, 5, 12, 18)
    _paint_inlay_box(m, 6, 5, 16, 12)

    # Sunken Turbine Pit Machinery (in non-walkable chasm x=2..4 & x=18..20, y=5..12)
    _put_over(m, 'lm_gen', 2, 6, solid=False)
    _put_over(m, 'lm_pylon', 3, 8, solid=False)
    _put_over(m, 'lm_steam0', 2, 10, solid=False)
    _put_over(m, 'lm_gen', 19, 6, solid=False)
    _put_over(m, 'lm_pylon', 18, 8, solid=False)
    _put_over(m, 'lm_steam1', 20, 10, solid=False)

    # Twin Brass Warden Statues (`lm_statue` 2x3 at (6, 13) & (15, 13)) + Rest Bench (`lm_bench` 2x1 at (4, 15))
    _put_over(m, 'lm_statue', 6, 13, solid=True)
    _put_over(m, 'lm_statue', 15, 13, solid=True)
    _put_over(m, 'lm_bench', 4, 15, solid=True)
    _put_over(m, 'lm_clock', 6, 5, solid=True)
    _put_over(m, 'lm_gearbox', 16, 10, solid=True)

    # North Portal Framing & 4 Intact Blazing Braziers
    m.L[1, 4, 11] = T_PDOOR_OPEN
    m.L[1, 4, 10] = T_BOLLARD
    m.L[1, 4, 12] = T_BOLLARD
    for bx, by in ((8, 5), (14, 5), (8, 12), (14, 12)):
        _place_brazier(m, bx, by, braziers)

    _dress_north_bulkhead(m, mon_xs=(6, 15), vent_xs=(4, 9, 13, 18), alarm_xs=(10, 12))
    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _verify_gym_map(Lr, E, start=(11, 17), label='Map 410 Cogsworth Gym - Entrance (23x19)',
                    must_be_clear=[(11, 17), (11, 5)], braziers=braziers, exit_row=18)

    _write_gym_spec(410, Lr, {
        'id': 410,
        'name': 'Cogsworth Gym - Entrance',
        'parent': 400,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-4, -4, 0, 6],
        'metadata': {'Name': 'Cogsworth Gym - Entrance', 'SnapEdges': True, 'MapPosition': COG_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }, '410_cogsworth_gym_410.yaml', '# GENERATED by mapgen/layouts/cogsworth_gym.py (Batch 4C): Gym 15 Entrance Atrium (23x19).\n')
    return Lr


# =================================================================================================
# 2. MAP 411 — COGSWORTH GYM - PUZZLE ROOM 1 ("Gear-Bridge Assembly", 29x25, TS 60 cvQ, :FACTORY!)
# =================================================================================================
def build_411():
    prove_411_bfs()
    W, H = 29, 25
    m = _new_foundry_hall(W, H, seed=411)
    m.box(2, 2, 26, 22, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    m.plan_cliffs(rows=3)

    E = []
    braziers = []

    # South 3-wide Exit (13..15, 24) -> 410 Entrance (11, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Entrance {sx}', 'at': [sx, 24],
                  'to': {'map': 410, 'x': 11, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Bulkhead Portal (14, 4) -> 412 Puzzle Room 2 (14, 22, up)
    E.append({
        'type': 'warp',
        'name': 'Portal to Puzzle Room 2 (412)',
        'at': [14, 4],
        'to': {'map': 412, 'x': 14, 'y': 22, 'dir': 'up'},
        'se': 'Door enter',
    })

    # Master Sync Snippet for ALL 6 Coupled Gear-Bridges (G1..G6) & Indicator Lamps!
    sync_411_rb = (
        f'a = $game_switches[{S_VALVE_A}] ? 1 : 0\n'
        f'b = $game_switches[{S_VALVE_B}] ? 1 : 0\n'
        f'c = $game_switches[{S_VALVE_C}] ? 1 : 0\n'
        f't = $game_variables[{V_TICK_411}].to_i % 4\n'
        f'skip = $game_switches[{S_LINE_DONE}]\n'
        'g1 = (a == 0) || (c == 1) || skip\n'
        'g2 = (a == 1) || skip\n'
        'g3 = ((a ^ b) == 1) || skip\n'
        'g4 = (a == 1 && b == 1 && c == 0) || skip\n'
        'g5 = (c == 1) || skip\n'
        'g6 = (a == 0 && b == 1 && c == 1 && t == 2) || skip\n'
        '$game_map.events.each do |eid, ev|\n'
        '  nm = ev.name.to_s\n'
        '  if nm.start_with?("Gate_G1") || nm.start_with?("Lamp_G1")\n'
        '    $game_self_switches[[411, eid, "A"]] = g1\n'
        '  elsif nm.start_with?("Gate_G2") || nm.start_with?("Lamp_G2")\n'
        '    $game_self_switches[[411, eid, "A"]] = g2\n'
        '  elsif nm.start_with?("Gate_G3") || nm.start_with?("Lamp_G3")\n'
        '    $game_self_switches[[411, eid, "A"]] = g3\n'
        '  elsif nm.start_with?("Gate_G4") || nm.start_with?("Lamp_G4")\n'
        '    $game_self_switches[[411, eid, "A"]] = g4\n'
        '  elsif nm.start_with?("Gate_G5") || nm.start_with?("Lamp_G5")\n'
        '    $game_self_switches[[411, eid, "A"]] = g5\n'
        '  elsif nm.start_with?("Gate_G6") || nm.start_with?("Lamp_G6")\n'
        '    $game_self_switches[[411, eid, "A"]] = g6\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    # Arrival Entry Sync Pad on (14, 22) so initial G1 gate state is always synchronized on entry!
    E.append({
        'type': 'event',
        'name': 'Entry Sync 411',
        'at': [14, 22],
        'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': sync_411_rb}]}],
    })

    # Helper to add synchronized Hydraulic Bridge Gates (closed=lm_latch solid, open=lm_latch_open through!)
    def _add_gate(name, gx, gy, rule_txt, init_open=False):
        if init_open:
            # G1 starts open when A==0; Page 1 open, synced by self-switch A OR default when A==0 & C==0!
            # Even cleaner: Page 1 closed, Page 2 (self A) open — and Entry Sync at (14,22) runs the instant player arrives,
            # PLUS we make G1's default Page 1 open when S_VALVE_A is OFF using switch condition!
            E.append({
                'type': 'event',
                'name': name,
                'at': [gx, gy],
                'pages': [
                    {'graphic': {'tile': T_LATCH_OPEN}, 'trigger': 'action', 'through': True, 'commands': []},
                    {'cond': {'switch': S_VALVE_A}, 'graphic': {'tile': T_LATCH_SHUT}, 'trigger': 'action', 'through': False,
                     'commands': [f'HYDRAULIC GEAR-BRIDGE RETRACTED — {rule_txt}']},
                    {'cond': {'self': 'A'}, 'graphic': {'tile': T_LATCH_OPEN}, 'trigger': 'action', 'through': True, 'commands': []},
                ],
            })
        else:
            E.append({
                'type': 'event',
                'name': name,
                'at': [gx, gy],
                'pages': [
                    {'graphic': {'tile': T_LATCH_SHUT}, 'trigger': 'action', 'through': False,
                     'commands': [f'HYDRAULIC GEAR-BRIDGE RETRACTED — {rule_txt}']},
                    {'cond': {'self': 'A'}, 'graphic': {'tile': T_LATCH_OPEN}, 'trigger': 'action', 'through': True, 'commands': []},
                ],
            })

    # 6 Coupled Gear-Bridge Hydraulic Gates (BOTH ends synchronized!)
    _add_gate('Gate_G1_S', 9, 20, 'Bridge G1 (P0<->P1) extends when Valve A is OFF (or Valve C is ON).', init_open=True)
    _add_gate('Gate_G1_N', 5, 18, 'Bridge G1 (P0<->P1) extends when Valve A is OFF (or Valve C is ON).', init_open=True)

    _add_gate('Gate_G2_W', 8, 14, 'Bridge G2 (P1<->P2) extends when Valve A is ON.')
    _add_gate('Gate_G2_E', 10, 14, 'Bridge G2 (P1<->P2) extends when Valve A is ON.')

    _add_gate('Gate_G3_S', 14, 18, 'Bridge G3 (P0<->P2) extends when Valve A and Valve B are OPPOSITE (one ON, one OFF).')
    _add_gate('Gate_G3_N', 14, 16, 'Bridge G3 (P0<->P2) extends when Valve A and Valve B are OPPOSITE (one ON, one OFF).')

    _add_gate('Gate_G4_W', 18, 14, 'Bridge G4 (P2<->P3) extends when Valve A is ON, Valve B is ON, and Valve C is OFF.')
    _add_gate('Gate_G4_E', 20, 14, 'Bridge G4 (P2<->P3) extends when Valve A is ON, Valve B is ON, and Valve C is OFF.')

    _add_gate('Gate_G5_N', 23, 18, 'Bridge G5 (P3<->P0) extends when Valve C is ON.')
    _add_gate('Gate_G5_S', 19, 20, 'Bridge G5 (P3<->P0) extends when Valve C is ON.')

    _add_gate('Gate_G6_S', 14, 10, 'North Press-Bridge G6 (P2<->P4) extends when Valve A is OFF, Valve B is ON, Valve C is ON, and Tolerance Clock is Beat 2!')
    _add_gate('Gate_G6_N', 14, 8, 'North Press-Bridge G6 (P2<->P4) extends when Valve A is OFF, Valve B is ON, Valve C is ON, and Tolerance Clock is Beat 2!')

    # 3 Brass Steam-Valves (A on P1, B on P2, C on P3) + Time-Clock Punch on P2!
    def _add_valve(name, vx, vy, sw_id, label_v, effect_on, effect_off):
        rb_on = (
            'pbSEPlay("Anim/Switch", 85, 105) rescue nil\n'
            f'$game_switches[{sw_id}] = true\n'
            f'{sync_411_rb}'
            f'pbMessage(_INTL("{label_v} turned ON! {effect_on}"))'
        )
        rb_off = (
            'pbSEPlay("Anim/Switch", 85, 90) rescue nil\n'
            f'$game_switches[{sw_id}] = false\n'
            f'{sync_411_rb}'
            f'pbMessage(_INTL("{label_v} turned OFF! {effect_off}"))'
        )
        E.append({
            'type': 'event',
            'name': name,
            'at': [vx, vy],
            'pages': [
                {'graphic': {'tile': T_LEVER_L}, 'trigger': 'action', 'commands': [{'script': rb_on}]},
                {'cond': {'switch': sw_id}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action', 'commands': [{'script': rb_off}]},
            ],
        })

    _add_valve('Steam-Valve A', 5, 14, S_VALVE_A, 'Steam-Valve A',
               'Bridge G2 (P1<->P2) extended! G1/G3/G4/G6 recalibrated.',
               'Bridge G1 (P0<->P1) extended! G2/G3/G4/G6 recalibrated.')
    _add_valve('Steam-Valve B', 12, 13, S_VALVE_B, 'Steam-Valve B',
               'Shared coupling shifted — check Bridges G3, G4, and G6!',
               'Shared coupling shifted — check Bridges G3, G4, and G6!')
    _add_valve('Steam-Valve C', 23, 14, S_VALVE_C, 'Steam-Valve C',
               'SE Return Bridge G5 (P3<->P0) extended and Exit Press armed! (G4 retracted.)',
               'SE Return Bridge G5 retracted! (G4 restored when A & B are ON.)')

    # Time-Clock Punch on P2 (16, 13) — cycles V_TICK_411 (0 -> 1 -> 2 -> 3 -> 0)
    clock_411_rb = (
        'pbSEPlay("Anim/Bell", 80, 115) rescue pbSEPlay("Anim/Switch", 85, 110)\n'
        f't = ($game_variables[{V_TICK_411}].to_i + 1) % 4\n'
        f'$game_variables[{V_TICK_411}] = t\n'
        f'{sync_411_rb}'
        'if t == 2\n'
        '  pbMessage(_INTL("CLACK-DING! Tolerance Clock punched to BEAT 2! The Beat-2 Steam Press over North Bridge G6 lifted!"))\n'
        'else\n'
        '  pbMessage(_INTL("CLACK! Tolerance Clock punched to BEAT {1} (of 0-3). Beat 2 lifts the North Press on Bridge G6.", t))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Tolerance Time-Clock 411',
        'at': [16, 13],
        'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': clock_411_rb}]}],
    })

    # Status Indicator Lamps beside G6 Exit Bridge
    for lname, lx, ly in (('Lamp_G6_W', 13, 11), ('Lamp_G6_E', 15, 11)):
        E.append({
            'type': 'event',
            'name': lname,
            'at': [lx, ly],
            'pages': [
                {'graphic': {'tile': T_LAMP_OFF}, 'trigger': 'action',
                 'commands': ["EXIT BRIDGE G6 LAMP (DIM): Requires Valve A = OFF, Valve B = ON, Valve C = ON, and Time-Clock = Beat 2!"]},
                {'cond': {'self': 'A'}, 'graphic': {'tile': T_LAMP_ON}, 'trigger': 'action',
                 'commands': ["EXIT BRIDGE G6 LAMP (LIT CYAN): North Exit Press-Bridge G6 is OPEN! Proceed to Puzzle Room 2!"]},
            ],
        })

    # Brass Reset Console on P0 (17, 21)
    reset_411_rb = (
        'if pbConfirmMessage(_INTL("Reset all three Steam-Valves (A, B, C) and the Tolerance Clock back to zero?"))\n'
        '  pbSEPlay("Anim/Switch", 80, 85) rescue nil\n'
        f'  $game_switches[{S_VALVE_A}] = false\n'
        f'  $game_switches[{S_VALVE_B}] = false\n'
        f'  $game_switches[{S_VALVE_C}] = false\n'
        f'  $game_variables[{V_TICK_411}] = 0\n'
        f'  {sync_411_rb}'
        '  pbMessage(_INTL("All valves and clock reset to (A=OFF, B=OFF, C=OFF, Beat=0). Bridge G1 is open."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Reset Console 411',
        'at': [17, 21],
        'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': reset_411_rb}]}],
    })

    # Klink Foreman on P0 (11, 21): Live Status Readout, 3-Tier Hints, Reset & S301 Puzzle Skip!
    klink_411_rb = (
        f'a = $game_switches[{S_VALVE_A}] ? "ON" : "OFF"\n'
        f'b = $game_switches[{S_VALVE_B}] ? "ON" : "OFF"\n'
        f'c = $game_switches[{S_VALVE_C}] ? "ON" : "OFF"\n'
        f't = $game_variables[{V_TICK_411}].to_i % 4\n'
        'opts = [_INTL("Check Bridge Rules & Status"), _INTL("Ask for a Hint"), _INTL("Never mind")]\n'
        f'opts.insert(2, _INTL("Unlock All Bridges (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]\n'
        'ch = pbMessage(_INTL("Klink Foreman: Clack! Status — A:{1} B:{2} C:{3} Clock:Beat {4}. Need assistance?", a, b, c, t), opts, opts.length)\n'
        'if ch == 0\n'
        '  pbMessage(_INTL("Klink Foreman: G1(P0-P1)=A OFF or C ON | G2(P1-P2)=A ON | G3(P0-P2)=A!=B | G4(P2-P3)=A&B ON, C OFF | G5(P3-P0)=C ON | G6(Exit)=A OFF, B ON, C ON, Beat 2!"))\n'
        'elsif ch == 1\n'
        f'  h = $game_variables[{V_HINT_411}].to_i\n'
        '  if h == 0\n'
        '    pbMessage(_INTL("Klink Foreman (Hint 1): Start west across G1 to flip Valve A ON, then cross G2 to the central hub and flip Valve B ON to extend Bridge G4 east!"))\n'
        '  elsif h == 1\n'
        '    pbMessage(_INTL("Klink Foreman (Hint 2): Once you flip Valve C ON at the east deck, ride the SE return bridge G5 back here — notice G1 stays open while C is ON!"))\n'
        '  else\n'
        '    pbMessage(_INTL("Klink Foreman (Full Solution): Cross G1 -> flip A ON -> G2 -> flip B ON -> G4 -> flip C ON -> G5 back to P0 -> G1 to P1 -> flip A OFF -> G1 to P0 -> G3 to P2 -> punch Clock to Beat 2 -> cross G6 north!"))\n'
        '  end\n'
        f'  $game_variables[{V_HINT_411}] = [h + 1, 2].min\n'
        f'elsif $game_switches[{S_PUZZLE_SKIP}] && ch == 2\n'
        f'  $game_switches[{S_LINE_DONE}] = true\n'
        f'  {sync_411_rb}'
        '  pbMessage(_INTL("Klink Foreman: Puzzle Skip active! All six hydraulic gear-bridges are locked OPEN."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Klink Foreman 411',
        'at': [11, 21],
        'pages': [{'graphic': {'sprite': 'Followers/KLINK', 'dir': 'right'}, 'trigger': 'action',
                   'move': 'fixed', 'step_anime': True, 'commands': [{'script': klink_411_rb}]}],
    })

    # 2 Verified [FREE] PBS Gym 15 Trainers (100% open sightlines!)
    E.append(_trainer(
        (4, 16), 'ENGINEER', 'Brace', 'right',
        "Engineer Brace: Clip on before you cross the gear-bridges! Let's see if your team holds under Foundry pressure!",
        "Engineer Brace: Clean alloy! Flip Valve A and cross east to the central hub.",
        sight=2,
    ))
    E.append(_trainer(
        (24, 16), 'SUPERNERD', 'Garrod', 'left',
        "Mechanic Garrod: You routed A and B together to reach Valve C? Impress me on the steel floor plates first!",
        "Mechanic Garrod: Precise! Flip Valve C and loop back via the southeast catwalk.",
        sight=2,
    ))

    # Visible METALCOAT reward on North Exit Deck P4!
    E.append(_visible_item((17, 6), 'METALCOAT', 'Item 411 MetalCoat'))

    # Paint Suspended Platforms, Deep Chasm & 6 Planar Gear-Bridges!
    m.paint()
    decks = [
        (10, 19, 18, 22, 'steel'),   # P0 South Entry Deck
        (13, 22, 15, 24, 'steel'),   # South Exit Vestibule
        (3, 12, 7, 17, 'plate'),     # P1 West Valve A Platform
        (11, 11, 17, 15, 'steel'),   # P2 Central Hub Deck
        (21, 12, 25, 17, 'plate'),   # P3 East Valve C Platform
        (10, 4, 18, 7, 'plaza'),     # P4 North Exit Deck
    ]
    bridges = [
        ([(x, 20) for x in range(5, 10)] + [(5, 19), (5, 18)], 'grate'),    # G1 (P0 <-> P1)
        ([(8, 14), (9, 14), (10, 14)], 'h'),                                # G2 (P1 <-> P2)
        ([(14, 16), (14, 17), (14, 18)], 'v'),                              # G3 (P0 <-> P2)
        ([(18, 14), (19, 14), (20, 14)], 'h'),                              # G4 (P2 <-> P3)
        ([(x, 20) for x in range(19, 24)] + [(23, 19), (23, 18)], 'grate'), # G5 (P3 <-> P0)
        ([(14, 8), (14, 9), (14, 10)], 'v'),                                # G6 (P2 <-> P4)
    ]
    _paint_chasm_and_decks(m, (2, 4, 26, 22), decks, bridges=bridges, hull_under=True)
    _paint_carpet(m, 13, 21, 15, 24)
    _paint_inlay_box(m, 11, 5, 17, 7)

    # Decorative Chasm Machinery (turbines & steam plumes inside non-walkable chasm gaps!)
    _put_over(m, 'lm_gen', 3, 6, solid=False)
    _put_over(m, 'lm_pylon', 6, 5, solid=False)
    _put_over(m, 'lm_gen', 24, 6, solid=False)
    _put_over(m, 'lm_pylon', 21, 5, solid=False)
    _put_over(m, 'lm_steam0', 9, 9, solid=False)
    _put_over(m, 'lm_steam1', 19, 9, solid=False)
    _put_over(m, 'lm_gearbox', 3, 12, solid=True)
    _put_over(m, 'lm_gearbox', 25, 12, solid=True)

    # North Portal Framing & Intact Braziers
    m.L[1, 4, 14] = T_PDOOR_OPEN
    m.L[1, 4, 13] = T_BOLLARD
    m.L[1, 4, 15] = T_BOLLARD
    for bx, by in ((11, 5), (17, 5)):
        _place_brazier(m, bx, by, braziers)

    _dress_north_bulkhead(m, mon_xs=(9, 18), vent_xs=(5, 12, 16, 23), alarm_xs=(13, 15))
    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _verify_gym_map(Lr, E, start=(14, 22), label='Map 411 Cogsworth Gym - Puzzle Room 1 (29x25)',
                    must_be_clear=[(14, 22), (14, 5)], braziers=braziers, exit_row=24, ignore_solid_gates=True)

    _write_gym_spec(411, Lr, {
        'id': 411,
        'name': 'Cogsworth Gym - Puzzle Room 1',
        'parent': 410,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-4, -4, 0, 6],
        'metadata': {'Name': 'Cogsworth Gym - Puzzle Room 1', 'SnapEdges': True, 'MapPosition': COG_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }, '411_cogsworth_gym_411.yaml', '# GENERATED by mapgen/layouts/cogsworth_gym.py (Batch 4C): Gym 15 Puzzle Room 1 (29x25).\n')
    return Lr


# =================================================================================================
# 3. MAP 412 — COGSWORTH GYM - PUZZLE ROOM 2 ("Crane & Press Bay", 29x25, TS 60 cvQ, :FACTORY!)
# =================================================================================================
def build_412():
    prove_412_bfs()
    W, H = 29, 25
    m = _new_foundry_hall(W, H, seed=412)
    m.box(2, 2, 26, 22, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    m.plan_cliffs(rows=3)

    E = []
    braziers = []

    # South 3-wide Exit (13..15, 24) -> 411 Puzzle Room 1 (14, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Puzzle Room 1 {sx}', 'at': [sx, 24],
                  'to': {'map': 411, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Bulkhead Portal (14, 4) -> 413 Warden Arena (11, 19, up)
    E.append({
        'type': 'warp',
        'name': 'Portal to Warden Arena (413)',
        'at': [14, 4],
        'to': {'map': 413, 'x': 11, 'y': 19, 'dir': 'up'},
        'se': 'Door enter',
    })

    # Master Sync Snippet for ALL 4 Steam Presses (P1..P4) & Lamps!
    sync_412_rb = (
        f't = $game_variables[{V_TICK_412}].to_i % 4\n'
        f'j2 = $game_switches[{S_P2_JAM}]\n'
        f'j4 = $game_switches[{S_P4_JAM}]\n'
        'sk = (defined?(pfm?) && pfm?(:g15_412_skipped))\n'
        'p1_open = (t == 1 || t == 3) || sk\n'
        'p2_open = (t == 0 || t == 2) || j2 || sk\n'
        'p3_open = (t == 0 || t == 2) || sk\n'
        'p4_open = (t == 1 || t == 3) || j4 || sk\n'
        '$game_map.events.each do |eid, ev|\n'
        '  nm = ev.name.to_s\n'
        '  if nm == "Press_P1"\n'
        '    $game_self_switches[[412, eid, "A"]] = p1_open\n'
        '  elsif nm == "Press_P2"\n'
        '    $game_self_switches[[412, eid, "A"]] = p2_open\n'
        '    $game_self_switches[[412, eid, "B"]] = j2\n'
        '  elsif nm == "Press_P3"\n'
        '    $game_self_switches[[412, eid, "A"]] = p3_open\n'
        '  elsif nm == "Press_P4"\n'
        '    $game_self_switches[[412, eid, "A"]] = p4_open\n'
        '    $game_self_switches[[412, eid, "B"]] = j4\n'
        '  elsif nm == "Lamp_Seg1"\n'
        '    $game_self_switches[[412, eid, "A"]] = (p1_open && p2_open)\n'
        '  elsif nm == "Lamp_Seg2"\n'
        '    $game_self_switches[[412, eid, "A"]] = (p3_open && p4_open)\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    E.append({
        'type': 'event',
        'name': 'Entry Sync 412',
        'at': [14, 22],
        'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': sync_412_rb}]}],
    })

    # 4 Steam Presses guarding Segment 1 (P1, P2) & Segment 2 (P3, P4)!
    def _add_press(name, px, py, down_txt, jammable=False):
        pages = [
            {'graphic': {'tile': T_LATCH_SHUT}, 'trigger': 'action', 'through': False, 'commands': [down_txt]},
            {'cond': {'self': 'A'}, 'graphic': {'tile': T_GRATE_ON}, 'trigger': 'action', 'through': True, 'commands': []},
        ]
        if jammable:
            pages.append({
                'cond': {'self': 'B'}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'action', 'through': True, 'commands': [],
            })
        E.append({'type': 'event', 'name': name, 'at': [px, py], 'pages': pages})

    _add_press('Press_P1', 14, 18,
               "STEAM PRESS P1 (SLAMMED DOWN): Slams on EVEN beats (0, 2) and lifts on ODD beats (1, 3).")
    _add_press('Press_P2', 14, 16,
               "STEAM PRESS P2 (SLAMMED DOWN): Slams on ODD beats (1, 3)! Feed it an Iron Crate from the Overhead Crane (Valve X=ON, Beat=1) to jam it open forever!",
               jammable=True)
    _add_press('Press_P3', 14, 10,
               "STEAM PRESS P3 (SLAMMED DOWN): Slams on ODD beats (1, 3) and lifts on EVEN beats (0, 2).")
    _add_press('Press_P4', 14, 8,
               "STEAM PRESS P4 (SLAMMED DOWN): Slams on EVEN beats (0, 2)! Feed it an Iron Crate from the Overhead Crane (Valve Y=ON, Beat=2) to jam it open forever!",
               jammable=True)

    # Illuminated Segment Clearance Lamps
    for lname, lx, ly, desc in (
        ('Lamp_Seg1', 15, 19, 'SEGMENT 1 CLEARANCE LAMP: Glows bright blue when BOTH Press P1 and Press P2 are open (jam P2, then set Beat 1 or 3)!'),
        ('Lamp_Seg2', 15, 11, 'SEGMENT 2 CLEARANCE LAMP: Glows bright blue when BOTH Press P3 and Press P4 are open (jam P4, then set Beat 0 or 2)!'),
    ):
        E.append({
            'type': 'event',
            'name': lname,
            'at': [lx, ly],
            'pages': [
                {'graphic': {'tile': T_LAMP_OFF}, 'trigger': 'action', 'commands': [desc]},
                {'cond': {'self': 'A'}, 'graphic': {'tile': T_LAMP_ON}, 'trigger': 'action',
                 'commands': ["CLEARANCE LAMP (LIT CYAN): Both presses in this corridor are OPEN! Walk straight through!"]},
            ],
        })

    # Conveyor Reversing Valves: Valve X on West Deck W (5, 18), Valve Y on East Deck E (23, 11)
    for vname, vx, vy, sw_id, lane_desc in (
        ('Conveyor Valve X', 5, 18, S_VALVE_X, 'Lane 2 conveyor belt (feeds Press P2)'),
        ('Conveyor Valve Y', 23, 11, S_VALVE_Y, 'Lane 3 conveyor belt (feeds Press P4)'),
    ):
        rb_on = (
            'pbSEPlay("Anim/Switch", 85, 105) rescue nil\n'
            f'$game_switches[{sw_id}] = true\n'
            f'{sync_412_rb}'
            f'pbMessage(_INTL("{vname} set to ON — {lane_desc} now flows directly toward its Steam Press!"))'
        )
        rb_off = (
            'pbSEPlay("Anim/Switch", 85, 90) rescue nil\n'
            f'$game_switches[{sw_id}] = false\n'
            f'{sync_412_rb}'
            f'pbMessage(_INTL("{vname} set to OFF — {lane_desc} reversed away from the press."))'
        )
        E.append({
            'type': 'event',
            'name': vname,
            'at': [vx, vy],
            'pages': [
                {'graphic': {'tile': T_LEVER_L}, 'trigger': 'action', 'commands': [{'script': rb_on}]},
                {'cond': {'switch': sw_id}, 'graphic': {'tile': T_LEVER_R}, 'trigger': 'action', 'commands': [{'script': rb_off}]},
            ],
        })

    # Tolerance Time-Clocks on South Gantry S (17, 20) & Mid Safe Alcove M (17, 13)
    clock_412_rb = (
        'pbSEPlay("Anim/Bell", 80, 115) rescue pbSEPlay("Anim/Switch", 85, 110)\n'
        f't = ($game_variables[{V_TICK_412}].to_i + 1) % 4\n'
        f'$game_variables[{V_TICK_412}] = t\n'
        f'{sync_412_rb}'
        'parity = (t % 2 == 0) ? "EVEN" : "ODD"\n'
        'pbMessage(_INTL("CLACK-DING! Crane Bay Tolerance Clock set to BEAT {1} ({2}).", t, parity))'
    )
    for cname, cx, cy in (('Time-Clock South 412', 17, 20), ('Time-Clock Mid 412', 17, 13)):
        E.append({
            'type': 'event',
            'name': cname,
            'at': [cx, cy],
            'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': clock_412_rb}]}],
        })

    # Overhead Crane Consoles on South Gantry S (11, 20) & Mid Relay M (11, 13)!
    crane_ruby = (
        f'x = $game_switches[{S_VALVE_X}] ? 1 : 0\n'
        f'y = $game_switches[{S_VALVE_Y}] ? 1 : 0\n'
        f't = $game_variables[{V_TICK_412}].to_i % 4\n'
        f'j2 = $game_switches[{S_P2_JAM}]\n'
        f'j4 = $game_switches[{S_P4_JAM}]\n'
        'ch = pbMessage(_INTL("OVERHEAD CRANE GANTRY — Beat:{1} | Valve X:{2} | Valve Y:{3} | P2:{4} | P4:{5}", t, x==1 ? "ON" : "OFF", y==1 ? "ON" : "OFF", j2 ? "JAMMED" : "ACTIVE", j4 ? "JAMMED" : "ACTIVE"),\n'
        '  [_INTL("Drop Crate on Lane 2 (Press P2)"), _INTL("Drop Crate on Lane 3 (Press P4)"), _INTL("Tolerance Chart"), _INTL("Cancel")], 4)\n'
        'if ch == 0\n'
        '  if j2\n'
        '    pbMessage(_INTL("Press P2 is already jammed wide open with an alloy crate!"))\n'
        '  elsif x == 1 && t == 1\n'
        '    pbSEPlay("Anim/MetalClaw", 90, 85) rescue pbSEPlay("Door exit", 90, 85)\n'
        f'    $game_switches[{S_P2_JAM}] = true\n'
        f'    {sync_412_rb}'
        '    pbMessage(_INTL("CLANG!! The iron crate rode Lane 2 right into Press P2 on Beat 1 — JAMMING IT OPEN FOREVER!")) \n'
        '    pbMessage(_INTL("Now on ODD beats (1 or 3), BOTH Press P1 and Press P2 stay open!"))\n'
        '  else\n'
        '    pbSEPlay("Buzzer", 80, 100) rescue nil\n'
        '    pbMessage(_INTL("CRUNCH! \\"Tolerance exceeded.\\" The crate was crushed to scrap — crane hopper refilled! (Hint: Lane 2 requires Valve X = ON and Clock = Beat 1.)"))\n'
        '  end\n'
        'elsif ch == 1\n'
        '  if j4\n'
        '    pbMessage(_INTL("Press P4 is already jammed wide open with an alloy crate!"))\n'
        '  elsif y == 1 && t == 2\n'
        '    pbSEPlay("Anim/MetalClaw", 90, 85) rescue pbSEPlay("Door exit", 90, 85)\n'
        f'    $game_switches[{S_P4_JAM}] = true\n'
        f'    {sync_412_rb}'
        '    pbMessage(_INTL("CLANG!! The iron crate rode Lane 3 right into Press P4 on Beat 2 — JAMMING IT OPEN FOREVER!"))\n'
        '    pbMessage(_INTL("Now on EVEN beats (0 or 2), BOTH Press P3 and Press P4 stay open! Proceed north to Warden Magnus!"))\n'
        '  else\n'
        '    pbSEPlay("Buzzer", 80, 100) rescue nil\n'
        '    pbMessage(_INTL("CRUNCH! \\"Tolerance exceeded.\\" The crate was crushed to scrap — crane hopper refilled! (Hint: Lane 3 requires Valve Y = ON and Clock = Beat 2.)"))\n'
        '  end\n'
        'elsif ch == 2\n'
        '  pbMessage(_INTL("TOLERANCE CHART: Seg 1 = P1(open ODD) + P2(open EVEN, jam w/ X=ON & Beat 1). Seg 2 = P3(open EVEN) + P4(open ODD, jam w/ Y=ON & Beat 2)."))\n'
        'end'
    )
    for cname, cx, cy in (('Crane Console South', 11, 20), ('Crane Relay Mid', 11, 13)):
        E.append({
            'type': 'event',
            'name': cname,
            'at': [cx, cy],
            'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': crane_ruby}]}],
        })

    # Klink Foreman on South Gantry (10, 21): Hints, Reset & S301 Puzzle Skip!
    klink_412_rb = (
        'opts = [_INTL("Ask for a Hint"), _INTL("Reset Clock & Valves"), _INTL("Never mind")]\n'
        f'opts.insert(2, _INTL("Jam All Presses (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]\n'
        'ch = pbMessage(_INTL("Klink Foreman: Clack-whirr! Every beat slams one press in each pair — you don\'t outrun the machine, you FEED it!"), opts, opts.length)\n'
        'if ch == 0\n'
        f'  h = $game_variables[{V_HINT_412}].to_i\n'
        '  if h == 0\n'
        '    pbMessage(_INTL("Klink Foreman (Hint 1): Walk west to flip Conveyor Valve X ON, punch the Clock to Beat 1, then drop Crate 1 on Lane 2 at the Crane Console to jam Press P2!"))\n'
        '  else\n'
        '    pbMessage(_INTL("Klink Foreman (Hint 2): Cross Segment 1 on Beat 1 to the Mid Alcove, walk east to flip Valve Y ON, punch the Mid Clock to Beat 2, and drop Crate 2 on Lane 3 to jam Press P4! Then walk straight north!"))\n'
        '  end\n'
        f'  $game_variables[{V_HINT_412}] = 1\n'
        'elsif ch == 1\n'
        f'  $game_switches[{S_VALVE_X}] = false\n'
        f'  $game_switches[{S_VALVE_Y}] = false\n'
        f'  $game_variables[{V_TICK_412}] = 0\n'
        '  pfm_set(:g15_412_skipped, false) if defined?(pfm_set)\n'
        f'  {sync_412_rb}'
        '  pbMessage(_INTL("Clock and valves reset (jammed presses stay safely wedged open!)."))\n'
        f'elsif $game_switches[{S_PUZZLE_SKIP}] && ch == 2\n'
        f'  $game_switches[{S_P2_JAM}] = true\n'
        f'  $game_switches[{S_P4_JAM}] = true\n'
        '  pfm_set(:g15_412_skipped, true) if defined?(pfm_set)\n'
        f'  $game_variables[{V_TICK_412}] = 1\n'
        f'  {sync_412_rb}'
        '  pbMessage(_INTL("Klink Foreman: Master override engaged! All four steam presses are locked open — head straight through to Warden Magnus!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Klink Foreman 412',
        'at': [10, 21],
        'pages': [{'graphic': {'sprite': 'Followers/KLINK', 'dir': 'right'}, 'trigger': 'action',
                   'move': 'fixed', 'step_anime': True, 'commands': [{'script': klink_412_rb}]}],
    })

    # MANDATORY Pre-Warden Healing Station on North Landing N (11, 6)!
    medic_ruby = (
        'if pbConfirmMessage(_INTL("Foundry Field-Medic: Warden Magnus Strade awaits directly through that northern bulkhead. Shall I restore your Pokémon to peak condition first?"))\n'
        '  pbSEPlay("Heal party", 85, 100) rescue nil\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Foundry Field-Medic: All calibrated and fully healed! Watch out for Mega Metagross \\"Engine\\" on the Factory Field!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Foundry Field-Medic (Pre-Warden Heal)',
        'at': [11, 6],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': medic_ruby}]}],
    })

    # Visible FULLRESTORE on North Landing N (18, 6)!
    E.append(_visible_item((18, 6), 'FULLRESTORE', 'Item 412 FullRestore'))

    # 4 Verified [FREE] PBS Gym 15 Trainers (completing ALL 6 canonical Gym 15 trainers, 100% open sightlines!)
    E.append(_trainer(
        (4, 21), 'SCIENTIST', 'Thora', 'right',
        "Scientist Thora: Reversing Conveyor Lane 2? Show me your team handles high-voltage factory harmonics first!",
        "Scientist Thora: Clean frequency! Flip Valve X and drop your crate on Beat 1.",
        sight=2,
    ))
    E.append(_trainer(
        (24, 14), 'SUPERNERD', 'Nim', 'left',
        "Technician Nim: You jammed Press P2 and made it to the East Valve deck? Let's test your output!",
        "Technician Nim: Full wattage! Flip Valve Y and drop Crate 2 on Beat 2.",
        sight=2,
    ))
    E.append(_trainer(
        (10, 12), 'COOLTRAINER_M', 'Galen', 'right',
        "Ace Engineer Galen: Halfway through the Crane Bay! Nobody reaches Magnus without passing mid-floor inspection!",
        "Ace Engineer Galen: Within tolerance! Good luck against Meridian's foreman on the east side.",
        sight=2,
    ))
    E.append(_trainer(
        (18, 12), 'MERIDIAN_DIRECTORATE', 'Mallory', 'left',
        "Meridian Foreman Mallory: Strade Works runs on Directorate schedule now! Step up and show your clearance!",
        "Meridian Foreman Mallory: ...Hmph. You've earned the right to face Magnus Strade. Heal up on the north landing.",
        sight=2,
    ))

    # Paint Suspended Crane Bay Platforms, Press Corridors & Decorative Conveyor Feed Lanes!
    m.paint()
    decks = [
        (9, 19, 19, 22, 'steel'),     # S South Crane Gantry
        (13, 22, 15, 24, 'steel'),    # South Exit Vestibule
        (3, 17, 7, 22, 'plate'),      # W West Valve X Deck
        (9, 11, 19, 14, 'steel'),     # M Mid Safe Alcove & Upper Crane Relay
        (21, 10, 25, 15, 'plate'),    # E East Valve Y Deck
        (9, 4, 19, 7, 'plaza'),       # N North Pre-Warden Heal Landing
    ]
    bridges = [
        ([(8, 20)], 'h'),                                         # S <-> W Catwalk
        ([(20, 13)], 'h'),                                        # M <-> E Catwalk
        ([(14, 15), (14, 16), (14, 17), (14, 18)], 'grate'),      # Segment 1 Press Corridor (S <-> M)
        ([(14, 8), (14, 9), (14, 10)], 'grate'),                  # Segment 2 Press Corridor (M <-> N)
    ]
    _paint_chasm_and_decks(m, (2, 4, 26, 22), decks, bridges=bridges, hull_under=True)
    _paint_carpet(m, 13, 21, 15, 24)
    _paint_inlay_box(m, 10, 5, 18, 7)

    # Visual Conveyor Feed Belts over chasm feeding Crate 1 -> Press P2 & Crate 2 -> Press P4 (blocked on L2!)
    belt_decor = [(x, 16) for x in range(8, 14)] + [(x, 8) for x in range(15, 21)]
    for bx, by in belt_decor:
        m.L[1, by, bx] = T_STRIP_H_ON
    # Queued iron alloy carts (1x1 solid pas=0x0f) resting on the hopper ends of Lane 2 & Lane 3!
    m.over.append((2, 8, 16, T_CART))
    m.over.append((2, 20, 8, T_CART))

    # Overhead Cranes, Generators, Crates & Intact Braziers!
    _put_over(m, 'hb_crane', 5, 10, solid=False)
    _put_over(m, 'hb_crane', 21, 4, solid=False)
    _put_over(m, 'lm_gen', 3, 5, solid=False)
    _put_over(m, 'lm_gen', 24, 18, solid=False)
    _put_over(m, 'lm_gen', 9, 5, solid=True)      # Glowing Healing Station Console beside Field-Medic!
    _put_over(m, 'lm_steam0', 8, 15, solid=False)
    _put_over(m, 'lm_steam1', 20, 9, solid=False)
    _dress_north_bulkhead(m, mon_xs=(9, 18), vent_xs=(5, 12, 16, 23), alarm_xs=(13, 15))

    m.L[1, 4, 14] = T_PDOOR_OPEN
    m.L[1, 4, 13] = T_BOLLARD
    m.L[1, 4, 15] = T_BOLLARD
    for bx, by in ((12, 5), (16, 5)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    # Ensure visual chasm conveyor belts & NE crane chasm cells stay non-walkable (0.0% stranded!)
    import build as B_mod
    ts60 = R.tilesets()[TID]
    blk = PG.blocker(ts60)
    for bx, by in belt_decor + [(24, 4), (25, 4), (26, 4)]:
        if B_mod.cell_passable(Lr, ts60, bx, by):
            if int(Lr[2, by, bx]) == 0:
                Lr[2, by, bx] = blk
            else:
                Lr[1, by, bx] = blk

    _verify_gym_map(Lr, E, start=(14, 22), label='Map 412 Cogsworth Gym - Puzzle Room 2 (29x25)',
                    must_be_clear=[(14, 22), (14, 5)], braziers=braziers, exit_row=24, ignore_solid_gates=True)

    _write_gym_spec(412, Lr, {
        'id': 412,
        'name': 'Cogsworth Gym - Puzzle Room 2',
        'parent': 410,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-4, -4, 0, 6],
        'metadata': {'Name': 'Cogsworth Gym - Puzzle Room 2', 'SnapEdges': True, 'MapPosition': COG_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }, '412_cogsworth_gym_412.yaml', '# GENERATED by mapgen/layouts/cogsworth_gym.py (Batch 4C): Gym 15 Puzzle Room 2 (29x25).\n')
    return Lr


# =================================================================================================
# 4. MAP 413 — COGSWORTH GYM - WARDEN ARENA (WARDEN MAGNUS, 23x21, Monumental Foundry Turbine Floor!)
# =================================================================================================
def build_413():
    W, H = 23, 21
    m = _new_foundry_hall(W, H, seed=413)
    # Sculpted Foundry Turbine Arena with Elevated 3-Row Brass-and-Iron North Podium!
    m.box(2, 2, 20, 18, FLOOR, '.')
    m.box(10, 18, 12, 20, FLOOR, '.')
    # Elevated North Warden Podium (TER: x=6..16, y=2..8 -> 3-row cliff drop y=9..11, 5-wide stairs x=9..13!)
    m.box(6, 2, 16, 8, TER, '.')
    m.stairs(9, 9, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    E = []
    braziers = []

    # South 3-Wide Exit (10..12, 20) -> 412 Puzzle Room 2 (14, 5, down)
    for sx in (10, 11, 12):
        E.append({'type': 'warp', 'name': f'Back to Crane Bay {sx}', 'at': [sx, 20],
                  'to': {'map': 412, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # East Fast-Return Turbine Lift Pad (19, 15) -> Direct Exit Shortcut back to 410 Entrance (11, 16, down)!
    shortcut_ruby = (
        'pbSEPlay("Door exit", 85, 105) rescue nil\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 410\n'
        '  $game_temp.player_new_x = 11\n'
        '  $game_temp.player_new_y = 16\n'
        '  $game_temp.player_new_direction = 2\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Fast-Return Turbine Lift (to 410)',
        'at': [19, 15],
        'pages': [{
            'graphic': {'tile': T_PDOOR_OPEN},
            'trigger': 'touch',
            'through': True,
            'commands': [{'script': shortcut_ruby}],
        }],
    })
    E.append(_sign('Return Lift Plaque', (18, 14),
                   "FAST-RETURN TURBINE LIFT — Step onto the east pad to descend directly to Cogsworth Gym Entrance (410)."))

    # WARDEN MAGNUS STRADE (`MAGNUS` sprite, canonical story/35_SCRIPT_CH16.md L133-150!)
    magnus_ruby = (
        'already = (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_MAGNUS)) || (defined?(Prismfall) && Prismfall.has_badge?(15))\n'
        'if already\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Within tolerance. Yours, not mine."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Visit the Bathysphere Works down by Cogsworth\'s canal — they will fit you with a certified Dive suit (HM06)."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: The canals here go down further than people think. Most things do."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Four minutes and twelve seconds through the Crane Bay. Two seconds over tolerance. Acceptable."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Faith gave us three hundred years of the Bleed. Engineering will give us the next three hundred without it."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: I\'m told that\'s a slogan now. I wrote it as a sentence."))\n'
        '  pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Begin when ready. I\'m always ready. It saves time."))\n'
        '  win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle)\n'
        '          Prismfall.gym_battle(15, double: false)\n'
        '        else\n'
        '          setBattleRule("field", :FACTORY)\n'
        '          TrainerBattle.start(:LEADER_MAGNUS, "Magnus")\n'
        '        end\n'
        '  if win\n'
        '    pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Within tolerance. Yours, not mine."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)\n'
        '      Prismfall.award_badge(15)\n'
        '    elsif $player && $player.badges.is_a?(Array)\n'
        '      $player.badges[14] = true\n'
        '    end\n'
        '    pbMessage(_INTL("You received the TOLERANCE BADGE from Warden Magnus!"))\n'
        '    pbReceiveItem(:TM91) if !$bag.has?(:TM91)\n'
        f'    $game_variables[{V_CH16_STEP}] = 3 if $game_variables[{V_CH16_STEP}].to_i < 3\n'
        '    pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: Take TM91 Flash Cannon as well. The Bathysphere Works by the lower canal will now fit you for a Dive suit."))\n'
        '    pbMessage(_INTL("\\\\pf[MAGNUS,neutral]Magnus: The canals here go down further than people think. Most things do."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Magnus',
        'at': [11, 6],
        'pages': [{'graphic': {'sprite': 'MAGNUS', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': magnus_ruby}]}],
    })
    E.append(_make_npc('Metagross Engine', (13, 6), 'Followers/METAGROSS', 'down', [
        "Engine (Metagross): Mrr-KRRANG! (Four chrome-plated legs lock into the foundry floor plates with zero vibration.)",
    ], step_anime=True))

    # Paint Monumental Foundry Turbine Floor: Clean White Battle Court + Elevated Brass Podium + Sunken Chasms!
    m.paint()
    decks = [
        (6, 5, 16, 8, 'plaza'),       # Elevated North Brass-and-White Warden Podium
        (6, 12, 16, 18, 'plaza'),     # Clean White Foundry Battle Court (per story/35_SCRIPT_CH16.md!)
        (17, 14, 20, 17, 'steel'),    # East Fast-Return Turbine Lift Pier
        (10, 18, 12, 20, 'steel'),    # South Ceremonial Exit Causeway
    ]
    _paint_chasm_and_decks(m, (2, 4, 20, 18), decks, hull_under=True)
    _paint_inlay_box(m, 7, 12, 15, 17)
    _paint_inlay_box(m, 7, 6, 15, 8)
    _paint_carpet(m, 10, 17, 12, 20)

    # Twin Towering Core Turbines (`lm_core` 3x4), Power Pylons & Sunken Turbine Machinery!
    _put_over(m, 'lm_core', 2, 4, solid=False)
    _put_over(m, 'lm_core', 18, 4, solid=False)
    _put_over(m, 'lm_pylon', 3, 9, solid=False)
    _put_over(m, 'lm_pylon', 18, 9, solid=False)
    _put_over(m, 'lm_gen', 2, 14, solid=False)
    _put_over(m, 'lm_steam0', 4, 15, solid=False)
    _put_over(m, 'lm_steam1', 18, 13, solid=False)
    _put_over(m, 'lm_bollard', 18, 14, solid=True)      # Solid Return Lift Plaque post!
    _put_over(m, 'lm_clock', 9, 5, solid=True)
    _put_over(m, 'lm_clock', 13, 5, solid=False)        # Behind Metagross? Move to (14, 5)!
    m.over = [o for o in m.over if not (o[1] == 13 and o[2] in (3, 4, 5))]
    _put_over(m, 'lm_clock', 15, 5, solid=True)

    # 4 Intact Blazing Crucible Braziers flanking the Podium & Battle Court!
    for bx, by in ((7, 6), (15, 6), (7, 15), (15, 15)):
        _place_brazier(m, bx, by, braziers)

    _dress_north_bulkhead(m, mon_xs=(7, 14), vent_xs=(5, 10, 12, 17), alarm_xs=(11,))
    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t
    m.paint_stairs()

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _verify_gym_map(Lr, E, start=(11, 19), label='Map 413 Cogsworth Gym - Warden Arena (23x21)',
                    must_be_clear=[(11, 19), (11, 7), (19, 15)], braziers=braziers, exit_row=20)

    _write_gym_spec(413, Lr, {
        'id': 413,
        'name': 'Cogsworth Gym - Warden Arena',
        'parent': 410,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-2, -2, 0, 4],
        'metadata': {'Name': 'Cogsworth Gym - Warden Arena', 'SnapEdges': True, 'MapPosition': COG_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }, '413_cogsworth_gym_413.yaml', '# GENERATED by mapgen/layouts/cogsworth_gym.py (Batch 4C): Gym 15 Warden Arena — Magnus (23x21).\n')
    return Lr


def build_all():
    print('=== Building Act IV Batch 4C: Cogsworth Gym 15 — Foundry Works (410..413) ===')
    build_410()
    build_411()
    build_412()
    build_413()
    print('=== All 4 Cogsworth Gym 15 Foundry Chambers built, BFS-proven & strictly verified! ===')


if __name__ == '__main__':
    build_all()
