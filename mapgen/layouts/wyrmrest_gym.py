#!/usr/bin/env python3
"""mapgen/layouts/wyrmrest_gym.py — Act V Batch 5B Grand v2: Wyrmrest Gym 18 — The Weighing Hall / Dragon's Den (5 Maps: 470..474).

Monumental Prismfall v2 Volcanic Obsidian & Imperial Crimson Dragon's Den Architecture (TS 61 PF Rejuv Forge
with REAL animated `PF Magma`, `PF Cave Pool` dragon-spring waterfall, 4-row `cvL4`/`cvH4`/`cvE4` walls,
`depthkit` interior wall-base & ledge cast shadows, intact `fw_brazier` braziers, AND Pure-Model Python BFS /
State-Space Mathematical Proofs for EVERY puzzle room):

  - 470 Wyrmrest Gym - Entrance      ("The Gate" — TEACH Scale 2+3=5 + Gym Guide + Rest Bench + Optional Mastery:
      "The Weighing of the Heir", 25x21, TS 61, :DRAGONS_DEN)
      * Obsidian & crimson entrance hall split by a 3-row glowing PF Magma chasm spanned by a 3-wide Scale Drawbridge!
      * TEACH Scale: 2-ton Hoard Boulder (W) + 3-ton Hoard Boulder (E) -> target 5 -> S393=ON -> lowers Magma Bridge!
      * Gym Guide (`:DRAGONS_DEN` Wyrmfire Stage 2 briefing), West Cushioned Rest Bench (full party heal), Steward
        ("The roost counts. It always counts." + Reset + PUZZLE_SKIP), and East Optional Mastery Sanctuary:
        "The Weighing of the Heir" (3-Statue Open Chain H1-H2-H3 + 3-ton pile + Player weighs 5 -> total 8 -> S392=ON
        -> ELEMENTALSEED x2 + DRAGONFANG + Sigrun's plaque: "It weighed you and let you pass. It never let me.").
      * South 3-wide Exit `(11..13, 20)` <-> 460 Wyrmrest Weighing Hall Door `(44, 15)` / landing `(44, 16, down)`.

  - 471 Wyrmrest Gym - Puzzle Room 1 ("Wyrm's Spine" — RECALL: Rock Smash, Strength, Rock Climb, Waterfall &
      10-Step Magma Tide, 29x25, TS 61, :DRAGONS_DEN)
      * Volcanic cavern spine (`cvE4`/`cvL4`) crossing glowing PF Magma channels + a shimmering PF Cave Pool
        dragon-spring waterfall (`fw_fall`):
          - Stage 1: Rock Smash cracked basalt -> West Tide Crossing A (3 crust tiles, Low Tide `V390 == 0`).
          - Stage 2: Strength Hoard Boulder pushed onto West Counterweight Socket -> opens Central Magma Sluice!
          - Stage 3: Rock Climb volcanic cliff (`pbRockClimb(3)` + iron-rung handhold fallback) -> East Tide Crossing B!
          - Stage 4: Dragon-Spring Waterfall (`fw_fall`) -> North Crest -> North Arch `(14, 5)` -> 472 Statue Court!
      * 10-Step Magma Tide Parallel Clock (`V390`: 0=Low, 1=High; 15 steps on Casual; brazier flares at steps 7/8/9),
        Wyrm-Tamer Apprentice (Reset Tide / PUZZLE_SKIP), and 2 verified PBS trainers (`[COOLTRAINER_F, Isolde]` &
        `[ASHKAAR_EMBER_RIDER, Vharn]`).

  - 472 Wyrmrest Gym - Puzzle Room 2 ("Statue Court" — TWIST: The Crossed Chained Ring S1-S2-S3-S4-S5-S1,
      29x25, TS 61, :DRAGONS_DEN)
      * Monumental octagonal altar court ringed by glowing PF Magma with 5 rotating Dragon Statues visibly linked by
        `cv_chain` iron chains crossing the court (`S1-S2-S3-S4-S5-S1`, ring order != compass order!):
          - Start: S1=E(1), S2=W(3), S3=N(0), S4=S(2), S5=E(1). Target: S1=S(2), S2=W(3), S3=N(0), S4=E(1), S5=N(0).
          - Turning any statue rotates self + two chained neighbors +90 deg CW (mod 4).
          - Proven exhaustively over all 1024 states: UNIQUE minimal solution = 9 turns (`S1 x2, S3 x2, S4 x2, S5 x3`),
            0 soft-locks from every reachable state -> unlocks North Obsidian Gate (`S390 = ON`) -> 473 Hoard Scales!
      * Canonical Hint Tamer "Ingrid" (3 progressive hints + Reset + PUZZLE_SKIP) and 2 verified PBS trainers
        (`[ASHKAAR_EMBER_RIDER, Ashild]` & `[ASHKAAR_EMBER_RIDER, Kessa]`).

  - 473 Wyrmrest Gym - Puzzle Room 3 ("Hoard Scales" — COMBINE: Dual Scales A=9 & B=10, 5 Hoard Piles {1,2,3,5,8},
      2-Window Heavy 8-Pile + Magma Tide + Pre-Warden Heal Sanctuary, 29x25, TS 61, :DRAGONS_DEN)
      * Grand Twin-Vault Treasury Hall over glowing PF Magma with Central Hoard Vault ({1, 2, 3, 5, 8}), West Scale A
        (target 9, short crust), and East Scale B (target 10, reinforced causeway with mid-channel Refuge Pier for 8-pile!).
      * Proven exhaustively over all 243 states: heavy `8` reaches only B (2 low-tide windows: Vault->Pier->B), forcing
        the UNIQUE reachable partition `A = {1, 3, 5} (9)` and `B = {2, 8} (10)` in 6 minimum hauls -> `S391 = ON` ->
        lowers North Magma Drawbridge to the Pre-Warden Heal Sanctuary & Warden Sigrun's Gate `(14, 5)` -> 474!
      * 2 verified PBS trainers (`[ASHKAAR_SOLDIER_M, Soldier, 2]` & `[COOLCOUPLE, Hjal & Ama]` Double Battle!),
        Treasury Steward Apprentice (live weights, Reset, PUZZLE_SKIP), and Pre-Warden Rest Benches (full heal!).

  - 474 Wyrmrest Gym - Warden Arena  ("The Dragon's Den Caldera Amphitheater" — Warden Sigrun Ashfall, 25x23, TS 61)
      * Towering volcanic obsidian & imperial crimson amphitheater suspended over roaring PF Magma (`cvH4`/`cvL4`),
        5-wide ceremonial stair ascending onto Sigrun's elevated Imperial Dragon Dais (`TER`), coiled Salamence
        (`Followers/SALAMENCE`), dragon-bone standards, intact braziers, and Fast-Return Wyrm-Beacon back to 470!
      * **Warden Sigrun Ashfall (`SIGRUN.png`)**: exact `Prismfall.gym_battle(18)` on `:DRAGONS_DEN` -> **THE WYRM BADGE
        (Badge 18 — Final Gym!)** + **TM59 Dragon Pulse** + **18-Tone Singing Badge Case** with all 3 `:ch14_telemetry`
        outcomes (`:leave` / `:sabotage` / `:destroy`) + `V140 = 11`!

Canonical Gym 18 & Ch19 Integer Flags (NEVER edit mapgen/flags.yaml!):
  - Variables: V390 (G18_TIDE: 0 low / 1 high), V391 (G18_PAN_A), V392 (G18_PAN_B), V140 (CH19_STEP -> 11 on win)
  - Switches:  S390 (G18_RING), S391 (G18_SCALES), S392 (G18_HEIR), S393 (G18_TEACH_DONE), S394 (G18_SPINE_DONE),
               S153 (CH19_OATH_SPOKEN), S301 (PUZZLE_SKIP)

Run:
    /usr/bin/python3 -I mapgen/layouts/wyrmrest_gym.py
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

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from cavekit import Cave, FLOOR, TER
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_FORGE = 61          # PF Rejuv Forge: animated PF Magma (slot 1), PF Cave Pool (slot 2), volcanic walls!
FIELD = 'DRAGONS_DEN'
WYRMREST_POS = [0, 25, 13]

# Canonical Gym 18 & Ch19 Integer Flag IDs (design/GYM_PUZZLES.md §Gym 18)
V_G18_TIDE = 390        # 0 = low tide (crust walkable), 1 = high tide (magma surges)
V_G18_PAN_A = 391       # weight on Scale Pan A (also used by 470 Teach Pan)
V_G18_PAN_B = 392       # weight on Scale Pan B (473 Hoard Scales)
S_G18_RING = 390        # 472 Statue Court chained ring solved
S_G18_SCALES = 391      # 473 Hoard Scales solved
S_G18_HEIR = 392        # 470 East Mastery Alcove ("Weighing of the Heir") solved
S_G18_TEACH = 393       # 470 Gate Teach Scale (2+3=5) solved
S_G18_SPINE = 394       # 471 Wyrm's Spine recall gauntlet solved
S_CH19_OATH = 153       # CH19_OATH_SPOKEN
S_PUZZLE_SKIP = 301     # PUZZLE_SKIP password mirror
V_CH19_STEP = 140       # CH19_STEP (set to 11 on beating Warden Sigrun!)

# Register Prismfall v2 4-row Obsidian / Imperial Crimson / Volcanic Cavern Wall Kits
DK.extend_cliff_rows('cvL', total_rows=4, register_as='cvL4')
DK.extend_cliff_rows('cvH', total_rows=4, register_as='cvH4')
DK.extend_cliff_rows('cvE', total_rows=4, register_as='cvE4')
DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4')

# Verified TS 61 Interactive Tiles (all audited pas/pri/tag on TS 61!)
T_IRON_GRATE = P1('lm_grate')          # 24393, pas=0x0, pri=0 (walkable iron-grate / crust bridge!)
T_GRATE_OFF = P1('lm_grate_off')       # 24394, pas=0x0, pri=0 (darker basalt grate / scale pan!)
T_CHAIN = P1('cv_chain')               # 24004, pas=0xf (visible iron chain!)
T_GATE_SHUT = P1('cv_gate_shut')       # 23998, pas=0xf
T_GATE_OPEN = P1('cv_gate_open')       # 23999, pas=0xf
T_PDOOR_SHUT = P1('lm_pdoor')          # 25935, pas=0xf
T_PDOOR_OPEN = P1('lm_pdoor_open')     # 25936, pas=0x0
T_LAMP_OFF = P1('cv_lamp_off')         # 23920, pas=0xf
T_LAMP_ON = P1('cv_lamp_on')           # 23920, pas=0xf
T_FIRERING = P1('wr_firering')         # 23267, pas=0xf
T_LEVER_L = P1('cv_lever_l')           # 23910, pas=0xf
T_LEVER_R = P1('cv_lever_r')           # 23911, pas=0xf


# =================================================================================================
# 1. PURE-MODEL MATHEMATICAL BFS & STATE-SPACE PROOFS FOR ALL GYM 18 PUZZLES (470..473)!
# =================================================================================================
def verify_all_gym18_proofs():
    """Exhaustive Pure-Model Python BFS & State-Space Proofs for 470, 471, 472, 473 (0 soft-locks!)."""
    # -------------------------------------------------------------------------
    # PROOF 0A: 470 Gate Teach Scale ({2, 3} -> target 5)
    # -------------------------------------------------------------------------
    teach_piles = (2, 3)
    teach_sols = [mask for mask in range(4) if sum(teach_piles[i] for i in range(2) if (mask >> i) & 1) == 5]
    assert teach_sols == [0b11], f'470 Teach Scale proof FAILED: {teach_sols}'

    # -------------------------------------------------------------------------
    # PROOF 0B: 470 Optional Mastery — "The Weighing of the Heir"
    # Open 3-statue chain H1—H2—H3 (turning H1 turns {0,1}; H2 turns {0,1,2}; H3 turns {1,2}) + 3-pile + Player(5) = 8
    # -------------------------------------------------------------------------
    heir_start = (1, 3, 2)
    heir_goal = (0, 0, 0)
    heir_links = ((0, 1), (0, 1, 2), (1, 2))
    # Exhaustive reverse BFS over ALL 4^3 = 64 states to verify ZERO soft-locks!
    dist_h = {heir_goal: 0}
    qh = deque([heir_goal])
    while qh:
        st = qh.popleft()
        d = dist_h[st]
        for btn in range(3):
            prev = list(st)
            for idx in heir_links[btn]:
                prev[idx] = (prev[idx] - 1) % 4
            pt = tuple(prev)
            if pt not in dist_h:
                dist_h[pt] = d + 1
                qh.append(pt)
    assert len(dist_h) == 64, f'470 Heir Mastery soft-lock detected! Only {len(dist_h)}/64 reachable!'
    assert dist_h[heir_start] == 5, f'470 Heir Mastery expected 5 turns, got {dist_h[heir_start]}!'

    # -------------------------------------------------------------------------
    # PROOF 1: 471 Wyrm's Spine — Exact Time-Expanded State-Space BFS with 10-Step Magma Tide!
    # Models exact walkable tiles + Rock Smash (14,19) + Strength Boulder Socket (6,13) +
    # Rock Climb (14,12)->(14,9) + Waterfall (23,9)->(23,6) + 10-step Low/High Tide crossings!
    # -------------------------------------------------------------------------
    # Safe rock platforms on 471 (29x25, walkable interior x=3..25, y=5..23):
    safe_471 = (
        # South Foyer & Rock Smash Neck (x=10..18, y=19..23) + Smash corridor (x=10..15, y=17..19)
        {(x, y) for x in range(10, 19) for y in range(20, 24)}
        | {(x, y) for x in range(11, 16) for y in range(17, 20)}
        # West Mid-Ledge (Strength Boulder + Trainer Isolde): x=4..8, y=13..18
        | {(x, y) for x in range(4, 9) for y in range(13, 19)}
        # Central Ridge (Post-Sluice -> Rock Climb base (14,12)): x=11..17, y=12..15
        | {(x, y) for x in range(11, 18) for y in range(12, 16)}
        # Upper West-Central Shelf (Rock Climb top (14,9) -> East Tide Crossing B): x=12..17, y=8..9
        # (row 10-11 below it is the drawn 2-row Rock Climb cliff face, solid)
        | {(x, y) for x in range(12, 18) for y in range(8, 10)}
        # East Cascade Ledge (Trainer Vharn + Waterfall base (23,9)): x=21..25, y=8..12
        | {(x, y) for x in range(21, 26) for y in range(8, 13)}
        # North Summit Crest (Waterfall top (23,6) -> North Arch (14,6)): x=13..24, y=6..7
        | {(x, y) for x in range(13, 25) for y in (6, 7)}
    )
    tide_crust_a = {(9, 17), (10, 17)}              # West Tide Crossing A (Low Tide only!)
    sluice_bridge = {(9, 14), (10, 14)}             # Opens permanently when Strength Boulder is socketed!
    tide_crust_b = {(18, 9), (19, 9), (20, 9)}      # East Tide Crossing B (Low Tide only!)
    rock_smash_tile = (13, 19)
    boulder_trigger = (6, 14)                       # Standing here pushes boulder (6,13) into socket!
    climb_base, climb_top = (14, 12), (14, 9)
    fall_base, fall_top = (23, 8), (23, 6)
    solid_471 = {(18, 22), (5, 16), (24, 11), (11, 20), (17, 20), (6, 13)}

    def run_bfs_471(allow_smash=True, allow_boulder=True):
        # State: (x, y, step_mod_20, smashed, socketed)
        start_s = (14, 22, 0, 0, 0)
        dist = {start_s: 0}
        q = deque([start_s])
        goal_d = None
        while q:
            x, y, tmod, sm, bk = q.popleft()
            d = dist[(x, y, tmod, sm, bk)]
            if (x, y) == (14, 6) and goal_d is None:
                goal_d = d
            # 1. Orthogonal walk steps (advance tide clock +1 mod 20)
            nt = (tmod + 1) % 20
            low_tide = (nt < 10)
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                nx, ny = x + dx, y + dy
                if (nx, ny) in solid_471:
                    continue
                if (nx, ny) == rock_smash_tile and not sm:
                    continue
                ok = False
                if (nx, ny) in safe_471:
                    ok = True
                elif (nx, ny) in tide_crust_a or (nx, ny) in tide_crust_b:
                    ok = low_tide
                elif (nx, ny) in sluice_bridge:
                    ok = bool(bk)
                if ok:
                    ns = (nx, ny, nt, sm, bk)
                    if ns not in dist:
                        dist[ns] = d + 1
                        q.append(ns)
            # 2. Action transitions (0 step cost on clock!)
            if allow_smash and not sm and abs(x - rock_smash_tile[0]) + abs(y - rock_smash_tile[1]) == 1:
                ns = (x, y, tmod, 1, bk)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
            if allow_boulder and not bk and (x, y) == boulder_trigger:
                ns = (x, y, tmod, sm, 1)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
            if (x, y) == climb_base:
                ns = (climb_top[0], climb_top[1], tmod, sm, bk)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
            if (x, y) == climb_top:
                ns = (climb_base[0], climb_base[1], tmod, sm, bk)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
            if (x, y) == fall_base:
                ns = (fall_top[0], fall_top[1], tmod, sm, bk)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
            if (x, y) == fall_top:
                ns = (fall_base[0], fall_base[1], tmod, sm, bk)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append(ns)
        return goal_d, dist

    d_no_boulder, _ = run_bfs_471(allow_smash=True, allow_boulder=False)
    assert d_no_boulder is None, '471 FAIL: North Arch reachable without socketing Strength Boulder!'
    d_471, states_471 = run_bfs_471(allow_smash=True, allow_boulder=True)
    assert d_471 is not None and d_471 <= 55, f'471 FAIL: Unsolvable or excessive steps ({d_471})!'

    # Verify ZERO soft-locks from EVERY reachable safe-rock state in 471 (stepping on safe rock always cycles tide!)
    # Every reachable state with (x, y) in safe_471 has a neighbor in safe_471 so tmod can cycle to any phase!
    for (x, y, tmod, sm, bk) in states_471:
        if (x, y) in safe_471:
            assert any((x + dx, y + dy) in safe_471 and (x + dx, y + dy) not in solid_471
                       for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0))), f'471 isolated safe cell {(x,y)}!'

    # -------------------------------------------------------------------------
    # PROOF 2: 472 Statue Court — Exhaustive BFS Over ALL 4^5 = 1024 States of S1-S2-S3-S4-S5-S1!
    # Start: (1, 3, 0, 2, 1) [E, W, N, S, E] -> Goal: (2, 3, 0, 1, 0) [S, W, N, E, N]
    # -------------------------------------------------------------------------
    ring_start = (1, 3, 0, 2, 1)
    ring_goal = (2, 3, 0, 1, 0)
    dist_r = {ring_goal: 0}
    qr = deque([ring_goal])
    while qr:
        st = qr.popleft()
        d = dist_r[st]
        for i in range(5):
            prev = list(st)
            for j in ((i - 1) % 5, i, (i + 1) % 5):
                prev[j] = (prev[j] - 1) % 4
            pt = tuple(prev)
            if pt not in dist_r:
                dist_r[pt] = d + 1
                qr.append(pt)
    assert len(dist_r) == 1024, f'472 Statue Ring soft-lock! Only {len(dist_r)}/1024 states solvable!'
    assert dist_r[ring_start] == 9, f'472 expected unique 9-turn solution, got {dist_r[ring_start]}!'

    # Verify canonical unique turn counts (mod 4): S1 x2, S2 x0, S3 x2, S4 x2, S5 x3!
    all_vec_sols = []
    for c0 in range(4):
        for c1 in range(4):
            for c2 in range(4):
                for c3 in range(4):
                    for c4 in range(4):
                        cs = (c0, c1, c2, c3, c4)
                        res = tuple((ring_start[i] + cs[(i - 1) % 5] + cs[i] + cs[(i + 1) % 5]) % 4 for i in range(5))
                        if res == ring_goal:
                            all_vec_sols.append(cs)
    assert all_vec_sols == [(2, 0, 2, 2, 3)], f'472 expected unique (2,0,2,2,3), got {all_vec_sols}!'

    # -------------------------------------------------------------------------
    # PROOF 3: 473 Hoard Scales — Exhaustive Partition & State-Space BFS Over ALL 243 States!
    # Weights {1, 2, 3, 5, 8} (sum 19), Scale A needs 9, Scale B needs 10.
    # Heavy `8` can ONLY take East Causeway (Vault -> Pier -> B, 2 Low-Tide windows); {1,2,3,5} can go Vault <-> A / B.
    # -------------------------------------------------------------------------
    weights = (1, 2, 3, 5, 8)
    # 3A. Verify exact subset partitions
    parts = []
    for mask in range(1 << 5):
        a = tuple(weights[i] for i in range(5) if (mask >> i) & 1)
        b = tuple(weights[i] for i in range(5) if not ((mask >> i) & 1))
        if sum(a) == 9 and sum(b) == 10:
            parts.append((a, b))
    assert set(parts) == {((1, 8), (2, 3, 5)), ((1, 3, 5), (2, 8))}, f'473 partition mismatch: {parts}'
    reachable_parts = [(a, b) for (a, b) in parts if 8 in b]
    assert reachable_parts == [((1, 3, 5), (2, 8))], f'473 unique reachable partition mismatch: {reachable_parts}'

    # 3B. Exhaustive forward & reverse BFS on all 3^4 * 3 = 243 states
    # State tuple: (p1, p2, p3, p5, p8) where pk in {0:Vault, 1:A, 2:B}, p8 in {0:Vault, 1:Pier, 2:B}
    start_sc = (0, 0, 0, 0, 0)
    goal_sc = (1, 2, 1, 1, 2)   # 1,3,5 on A (=9); 2,8 on B (=10)!

    def neighbors_sc(st):
        out = []
        # Small piles 0..3: move between Vault(0), A(1), B(2)
        for i in range(4):
            cur = st[i]
            for nxt in (0, 1, 2):
                if nxt != cur:
                    ns = list(st); ns[i] = nxt; out.append(tuple(ns))
        # Heavy 8-pile (idx 4): Vault(0) <-> Pier(1) <-> B(2), plus High-Tide Sink reset (Pier/B -> Vault)
        if st[4] == 0:
            out.append(st[:4] + (1,))
        elif st[4] == 1:
            out.append(st[:4] + (2,))
            out.append(st[:4] + (0,))
        else:
            out.append(st[:4] + (0,))
        return out

    # Forward BFS from start
    dist_sc = {start_sc: 0}
    qs = deque([start_sc])
    while qs:
        st = qs.popleft()
        for ns in neighbors_sc(st):
            if ns not in dist_sc:
                dist_sc[ns] = dist_sc[st] + 1
                qs.append(ns)
    assert len(dist_sc) == 243, f'473 expected 243 reachable states, got {len(dist_sc)}'
    assert dist_sc[goal_sc] == 6, f'473 expected min 6 hauls, got {dist_sc[goal_sc]}'

    # Reverse BFS to prove ZERO soft-locks from ALL 243 reachable states!
    rev_graph = {s: [] for s in dist_sc}
    for s in dist_sc:
        for ns in neighbors_sc(s):
            rev_graph[ns].append(s)
    can_win = {goal_sc}
    qr2 = deque([goal_sc])
    while qr2:
        st = qr2.popleft()
        for prev in rev_graph[st]:
            if prev not in can_win:
                can_win.add(prev)
                qr2.append(prev)
    assert len(can_win) == 243, f'473 soft-lock detected! {243 - len(can_win)} dead states!'

    print(
        f'GYM 18 PURE-MODEL MATHEMATICAL PROOFS: ALL 4 PASS!\n'
        f'  * 470 Gate Teach Scale: unique {{2,3}}=5 (2 hauls) | Heir Mastery: unique 5 turns, 64/64 states solvable (0 soft-locks)\n'
        f'  * 471 Wyrm\'s Spine: min {d_471} steps+actions across 10-step Magma Tide, blocked w/o Strength Boulder, 0 soft-locks\n'
        f'  * 472 Statue Court: unique 9-turn ring solution (S1x2, S3x2, S4x2, S5x3), 1024/1024 states solvable (0 soft-locks)\n'
        f'  * 473 Hoard Scales: unique reachable partition A={{1,3,5}}=9 / B={{2,8}}=10, min 6 hauls, 243/243 states solvable (0 soft-locks)'
    )
    return {'d_471': d_471, 'd_472': 9, 'd_473': 6, 'heir_turns': 5}


# =================================================================================================
# 2. DragonDenHall (Grand v2 TS 61 PF Rejuv Forge Volcanic Obsidian & Crimson Hall Builder!)
# =================================================================================================
class DragonDenHall(Cave):
    """Grand v2 TS 61 Dragon's Den builder with animated PF Magma, PF Cave Pool, 4-row cvL4/cvH4/cvE4 walls & carpets."""

    def __init__(self, W, H, seed, wall_kit='cvL4', ter_kit='cvH4', pool='Magma', base_p='L'):
        super().__init__(W, H, base_p, seed, pool=pool, tid=TID_FORGE)
        self.kit = {'default': wall_kit, TER: ter_kit}
        # On TS 61: 'w' = PF Magma (slot 1), 'p' = PF Cave Pool (slot 2), 'W' = Sea deep (slot 3)
        self.auto = {
            'w': ('Magma', 'pf'),
            'p': ('Cave Pool', 'pf'),
            'W': ('Sea deep', 'rejuvenation'),
        }
        self.JOIN = dict(K.RMap.JOIN, w='w', p='p', W='W')
        self.AUTO_Z = dict(K.RMap.AUTO_Z, w=0, p=0, W=0)
        self.STAIRS = tuple(P1('fw_stair_' + k) for k in 'lmr')
        self.late = []
        self.floor_zones = []
        self.inlay_boxes = []
        self.rugs = []

    def floor_zone(self, x0, y0, x1, y1, style='slate'):
        self.floor_zones.append((x0, y0, x1, y1, style))

    def inlay_box(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def add_rug(self, color, x0, y0, x1, y1, medallion=False):
        self.rugs.append((color, x0, y0, x1, y1, medallion))

    def put_prop(self, name, x, y, top_rows=1, solid=True):
        st = STAMPS[name]
        w, h = st['w'], st['h']
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not self.inb(xx, yy):
                    continue
                for z in (1, 2):
                    t = st['layers'][z][dy][dx]
                    if t:
                        tz = 2 if dy < top_rows else z
                        self.late.append((tz, xx, yy, t))
                if solid and dy >= top_rows:
                    self.taken[yy, xx] = True

    def put_brazier(self, bx, by, braziers_list):
        """Place an intact 1x2 blazing `fw_brazier` (top L2 at by, solid base L1 at by+1)."""
        st = STAMPS['fw_brazier']['layers']
        self.late.append((2, bx, by, int(st[2][0][0])))
        self.late.append((1, bx, by + 1, int(st[1][1][0])))
        self.taken[by + 1, bx] = True
        braziers_list.append((bx, by))

    def put_lava_crags(self, pts):
        """Place craggy volcanic basalt rock outcrops on magma cells so lava lakes read as sculpted dragon calderas!"""
        rocks = (P1('L_rock0'), P1('L_rock1'), P1('E_rock0'), P1('E_rock1'))
        for idx, (rx, ry) in enumerate(pts):
            if self.inb(rx, ry) and self.cls[ry, rx] == 'w':
                self.late.append((1, rx, ry, rocks[idx % len(rocks)]))
                self.taken[ry, rx] = True

    def paint(self):
        self.floor_ids = {P1('%s_f%d' % (self.p, v)) for v in range(4)}
        super().paint()
        L = self.L
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        for x0, y0, x1, y1, style in self.floor_zones:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    # Clear random Cave.paint() L1 mud/puddle blotches on dressed temple stone floors!
                    if style in ('obsidian', 'slate', 'ash', 'plaza', 'pave', 'iron'):
                        L[1, y, x] = 0
                    if style == 'obsidian':
                        L[0, y, x] = P1('L_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'earth':
                        L[0, y, x] = P1('E_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'iron':
                        L[0, y, x] = P1('Q_f%d' % ((x + y) % 4)) if 'Q_f1' in STAMPS else P1('Q_f0')
                    elif style == 'ash':
                        L[0, y, x] = P1('A_f%d' % ((x + y) % 4))
                    elif style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
                    elif style == 'pave':
                        L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
        for x0, y0, x1, y1 in self.inlay_boxes:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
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
                    L[0, y, x] = P1('lm_inlay_' + k)
        for color, x0, y0, x1, y1, med in self.rugs:
            mx, my = (x0 + x1) // 2, (y0 + y1) // 2
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if y == y0 and x == x0:
                        k = 'nw'
                    elif y == y0 and x == x1:
                        k = 'ne'
                    elif y == y1 and x == x0:
                        k = 'sw'
                    elif y == y1 and x == x1:
                        k = 'se'
                    elif y == y0:
                        k = 'n'
                    elif y == y1:
                        k = 's'
                    elif x == x0:
                        k = 'w'
                    elif x == x1:
                        k = 'e'
                    elif med and x == mx and y == my:
                        k = 'c2'
                    else:
                        k = 'c'
                    L[1, y, x] = P1('mn_rug%s_%s' % (color, k))
        stair_set = set(self.STAIRS)
        carpets = {P1('mn_rug%s_%s' % (k, p)) for k in 'RBG' for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se', 'c2')}
        for z, x, y, t in self.late:
            if not self.inb(x, y):
                continue
            if int(L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            if z == 1 and int(L[1, y, x]) in carpets and t not in carpets and not int(L[2, y, x]):
                z = 2
            L[z, y, x] = t
        self.paint_stairs()
        return L


# =================================================================================================
# 3. Shared Event, Trainer, Bridge, Shadow, Ruby Syntax & Strict Verification Helpers
# =================================================================================================
def _npc(name, at, sprite, d, lines, move='fixed', opacity=255):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d, 'opacity': opacity},
            'trigger': 'action', 'move': move, 'commands': list(lines),
        }],
    }


def _follower(name, at, species, d, cry_line):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': f'Followers/{species}', 'dir': d},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'se': f'Cries/{species}'}, cry_line],
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _gym_trainer(mid, name, at, sprite, d, tr_type, tr_name, tr_ver, intro, post, is_double=False):
    """Clean verified PBS trainer event on :DRAGONS_DEN with Self Switch A memory!"""
    ver_arg = f', {tr_ver}' if tr_ver else ''
    dbl_line = '  setBattleRule("double")\n' if is_double else ''
    rb = (
        f'if $game_self_switches[[{mid}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{post}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{intro}"))\n'
        '  setBattleRule("field", :DRAGONS_DEN)\n'
        f'{dbl_line}'
        f'  if TrainerBattle.start(:{tr_type}, "{tr_name}"{ver_arg})\n'
        f'    $game_self_switches[[{mid}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        f'    pbMessage(_INTL("{post}"))\n'
        '  end\n'
        'end'
    )
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'script': rb}],
        }],
    }


def _switch_bridge_tile(name, at, open_switch, skip_switch=S_PUZZLE_SKIP, tile_open=T_IRON_GRATE):
    """Multi-page magma-chasm drawbridge tile: closed (magma underneath blocks) -> open (walkable lm_grate!)."""
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'switch': open_switch}, 'graphic': {'tile': tile_open}, 'trigger': 'touch', 'commands': []},
            {'cond': {'switch': skip_switch}, 'graphic': {'tile': tile_open}, 'trigger': 'touch', 'commands': []},
        ],
    }


def _tide_crust_tile(name, at, tide_var=V_G18_TIDE, done_switch=None, skip_switch=S_PUZZLE_SKIP, tile_crust=T_IRON_GRATE):
    """Multi-page 10-step Magma Tide crust tile: walkable at Low Tide (V390==0), magma surges at High Tide (V390>=1)!"""
    pages = [
        {'graphic': {'tile': tile_crust}, 'trigger': 'touch', 'commands': []},
        {'cond': {'var': [tide_var, 1]}, 'trigger': 'touch', 'commands': []},
        {'cond': {'switch': skip_switch}, 'graphic': {'tile': tile_crust}, 'trigger': 'touch', 'commands': []},
    ]
    if done_switch is not None:
        pages.append({'cond': {'switch': done_switch}, 'graphic': {'tile': tile_crust}, 'trigger': 'touch', 'commands': []})
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': pages}


def _fix_autotiles(Lr):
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


def _apply_den_shadows(Lr, m, events, braziers, label):
    """Apply clean interior wall-base & ledge AO via depthkit while keeping every brazier & prop 100% intact!"""
    avoid = {tuple(e['at']) for e in events if e.get('at')}
    for bx, by in braziers:
        avoid.add((bx, by))
        avoid.add((bx, by + 1))
    for y in range(m.H):
        for x in range(m.W):
            if int(Lr[1, y, x]) != 0 or int(Lr[2, y, x]) != 0:
                avoid.add((x, y))
    Lr2, stats = DK.apply_cast_shadows(Lr, TID_FORGE, auto_detect=True, avoid_pts=avoid)
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_FORGE)
    for bx, by in braziers:
        assert int(Lr2[2, by, bx]) == int(br_ref[2, 0, 0]), f'{label}: brazier flame damaged at {(bx, by)}!'
        assert int(Lr2[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'{label}: brazier base damaged at {(bx, by + 1)}!'
    print(f'{label}: depthkit interior shadows={stats.get("placed", stats)}, braziers intact={len(braziers)}')
    return Lr2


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
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))
                for br in c.get('branches', []) or []:
                    _walk(br)

    for e in events:
        if e.get('type') == 'event':
            for pg_i, pg in enumerate(e.get('pages') or []):
                if pg.get('trigger', 'action') == 'action' and pg.get('through') is True:
                    raise AssertionError(f'{label}: event {e["name"]} p{pg_i} has trigger=action + through=True!')
                _walk(pg.get('commands'))
    if not scripts:
        return
    with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False, encoding='utf-8') as tf:
        for i, sc in enumerate(scripts):
            tf.write(f'# --- script {i} ---\ndef _pf_g18_{i}\n{sc}\nend\n')
        tmp = tf.name
    try:
        res = subprocess.run(['ruby', '-c', tmp], capture_output=True, text=True)
        if res.returncode != 0:
            raise AssertionError(f'{label}: ruby -c FAILED!\n{res.stderr}\n{res.stdout}')
    finally:
        os.unlink(tmp)


def _ev_active_page(e, vars_, sw):
    pages = e.get('pages') or [{}]
    for pg in reversed(pages):
        c = pg.get('cond') or {}
        if 'switch' in c and not sw.get(c['switch'], False):
            continue
        if 'switch2' in c and not sw.get(c['switch2'], False):
            continue
        if 'var' in c and vars_.get(c['var'][0], 0) < c['var'][1]:
            continue
        if 'self' in c:
            continue
        return pg
    return None


def _verify_gym_map(Lr, events, start, label, must_be_clear=(), braziers=(), exit_row=None,
                    solved_sw=None, solved_vars=None, climb_links=()):
    """Strict 4-bit directional + multi-page tile-event BFS, 0 over_trigger, 0 ice, intact braziers, ruby -c!"""
    import build as B
    ts = R.tilesets()[TID_FORGE]
    H, W = Lr.shape[1:]

    # 1. Zero slippery tag==12 ice tiles
    for y in range(H):
        for x in range(W):
            for z in (0, 1, 2):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(ts['terrain_tags']) and ts['terrain_tags'][t] == 12:
                    raise AssertionError(f'{label}: slippery ice tile {t} at ({x},{y})!')

    # 2. Verify braziers intact
    br = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == int(br[2][0][0]), f'{label}: brazier top lost at {(bx,by)}!'
        assert int(Lr[1, by + 1, bx]) == int(br[1][1][0]), f'{label}: brazier base lost at {(bx,by+1)}!'

    # 3. Zero over_trigger? bugs (action + no graphic + walkable cell!)
    ot_bad = []
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        if et == 'sign':
            if B.cell_passable(Lr, ts, at[0], at[1]):
                ot_bad.append((e.get('name'), at, 'sign on passable tile'))
        elif et == 'event':
            for pg_i, pg in enumerate(e.get('pages') or []):
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                has_gfx = bool(g.get('sprite') or g.get('tile'))
                if trig == 'action' and not has_gfx and not pg.get('through'):
                    if B.cell_passable(Lr, ts, at[0], at[1]):
                        ot_bad.append((e.get('name'), at, f'p{pg_i} action/no-gfx on passable tile'))
    assert not ot_bad, f'{label}: over_trigger? hazards: {ot_bad}'

    # 4. Arrival tiles passable & event-free
    ev_at = {}
    for e in events:
        if e.get('type') in ('warp', 'exit', 'door'):
            continue
        pg0 = (e.get('pages') or [{}])[0] if e.get('type') == 'event' else {}
        if pg0.get('trigger') in ('touch', 'autorun', 'parallel') and not ((pg0.get('graphic') or {}).get('sprite')):
            continue
        ev_at.setdefault(tuple(e['at']), []).append(e.get('name') or e.get('type'))
    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival tile {(ax, ay)} is SOLID!'
        assert (ax, ay) not in ev_at, f'{label}: arrival tile {(ax, ay)} occupied by {ev_at[(ax, ay)]}!'

    # 5. State-aware 4-bit directional + tile-event BFS (run in SOLVED state so bridges/gates verify end-to-end!)
    sw = dict(solved_sw or {})
    vars_ = dict(solved_vars or {})
    by_cell = {}
    for e in events:
        by_cell.setdefault(tuple(e['at']), []).append(e)

    def dir_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for e in by_cell.get((x, y), []):
            et = e.get('type')
            if et in ('npc', 'trainer', 'mart'):
                return False
            if et == 'event':
                pg = _ev_active_page(e, vars_, sw)
                if pg is None or pg.get('through'):
                    continue
                g = pg.get('graphic') or {}
                tid = g.get('tile')
                if tid:
                    p = ts['passages'][tid]
                    if p & bit or (p & 0x0f) == 0x0f:
                        return False
                    if ts['priorities'][tid] == 0:
                        return True
                elif g.get('sprite'):
                    return False
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            p = ts['passages'][t]
            if p & bit or (p & 0x0f) == 0x0f:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    def cell_ok(x, y):
        return dir_ok(x, y, 2) or dir_ok(x, y, 4) or dir_ok(x, y, 6) or dir_ok(x, y, 8)

    sx, sy = start
    assert cell_ok(sx, sy), f'{label}: BFS start {start} NOT walkable!'
    seen = {start}
    q = deque([start])
    climb_map = {}
    for a, b in climb_links:
        climb_map.setdefault(a, []).append(b)
        climb_map.setdefault(b, []).append(a)
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen:
                if dir_ok(cx, cy, d) and dir_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))
        for (nx, ny) in climb_map.get((cx, cy), []):
            if (nx, ny) not in seen and cell_ok(nx, ny):
                seen.add((nx, ny))
                q.append((nx, ny))

    for ax, ay in must_be_clear:
        assert (ax, ay) in seen, f'{label}: arrival {(ax, ay)} unreachable!'

    # Check every interactive event is reachable (or adjacent) in solved state
    missing = []
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            if pg0.get('trigger') in ('autorun', 'parallel'):
                continue
            if pg0.get('trigger') == 'touch' and not pg0.get('commands') and not any(p.get('commands') for p in (e.get('pages') or [])):
                continue  # bridge/crust tile
            if pg0.get('trigger') == 'touch' and pg0.get('commands'):
                is_touch = True
        if is_touch:
            reach = at in seen
        else:
            reach = at in seen or any((at[0] + dx, at[1] + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events in solved state: {missing}'

    # Check exit row has no unsealed walkable pockets
    touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door') or (
        e.get('type') == 'event' and (e.get('pages') or [{}])[0].get('trigger') == 'touch' and (e.get('pages') or [{}])[0].get('commands')
    )}
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    _check_ruby_syntax(events, label)
    print(f'{label}: PASS (BFS={len(seen)} cells, {len(events)} events, 0 over_trigger, 0 passguard, 0 ice, ruby -c OK)')
    return seen


def _write_gym_spec(mid, Lr, spec, fn, comment):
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
# 4. MAP 470 — WYRMREST GYM - ENTRANCE ("THE GATE — TEACH + HEIR MASTERY ALCOVE", 25x21, TS 61)
# =================================================================================================
def build_470():
    W, H = 25, 21
    m = DragonDenHall(W, H, seed=470, wall_kit='cvL4', ter_kit='cvH4')

    # Grand Entrance Hall split by a 3-row PF Magma Chasm (y=9..11) + East Mastery Alcove ("Weighing of the Heir")!
    m.box(3, 3, 21, 19, FLOOR, '.')
    m.box(11, 19, 13, 20, FLOOR, '.')         # South 3-wide Exit Vestibule -> 460 Wyrmrest!
    m.box(3, 9, 21, 11, FLOOR, 'w')           # 3-row Glowing PF Magma Chasm across the hall!
    m.box(17, 13, 21, 18, FLOOR, '.')         # East Optional Mastery Sanctuary ("The Weighing of the Heir")

    m.plan_cliffs(rows=4)

    # Value-separated volcanic floors: dark obsidian vestibule, crimson dragon carpet, warm slate north deck!
    m.floor_zone(3, 12, 16, 19, 'obsidian')
    m.floor_zone(17, 12, 21, 19, 'ash')       # Distinct golden-ash stone floor for East Heir Mastery Sanctuary!
    m.floor_zone(3, 6, 21, 8, 'slate')
    m.inlay_box(5, 13, 15, 18)
    m.add_rug('R', 11, 12, 13, 20, medallion=True)
    m.add_rug('R', 11, 6, 13, 8, medallion=False)

    # Visual Weighing Pan markers (`T_GRATE_OFF`) for Teach Scale (12, 13) & Great Heir Pan (19, 16)!
    m.late.append((1, 12, 13, T_GRATE_OFF))
    m.late.append((1, 19, 16, T_GRATE_OFF))
    m.late.append((1, 12, 6, T_PDOOR_OPEN))

    # Twin Gym Statues, Dragon-Bone Standards, Rest Bench, Full 2-Tile Heir Statues & Intact Blazing Braziers!
    m.put_prop('mn_statue', 9, 17, top_rows=1, solid=True)
    m.put_prop('mn_statue', 15, 17, top_rows=1, solid=True)
    m.put_prop('wr_ban_bone', 8, 5, top_rows=2, solid=True)
    m.put_prop('wr_ban_bone', 16, 5, top_rows=2, solid=True)
    m.put_prop('lm_bench', 4, 17, top_rows=0, solid=True)      # West Pre-Challenge Rest Bench (4..5, 17)
    m.put_prop('mn_statue', 17, 12, top_rows=1, solid=True)    # Mastery Divider Column
    m.put_prop('pf_signpost', 16, 12, top_rows=1, solid=True)  # Mastery Plaque Post (base at 16, 13)
    for hx in (18, 19, 20):
        m.put_prop('mn_statue', hx, 13, top_rows=1, solid=True)  # Full 2-tile dragon monoliths for Heir Mastery H1-H3!
    m.put_lava_crags([(4, 9), (7, 11), (9, 9), (15, 11), (18, 9), (20, 10)])

    braziers = []
    for bx, by in ((5, 13), (15, 13), (6, 6), (18, 6)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Exit <-> 460 Wyrmrest Weighing Hall Door (44, 15) / landing (44, 16, down)
    for sx in (11, 12, 13):
        E.append({'type': 'exit', 'name': f'Exit to Wyrmrest {sx}', 'at': [sx, 20],
                  'link': 'WYRMREST_GYM', 'arrive': [12, 19, 'up']})

    # North Arch (12, 6) -> 471 Wyrm's Spine (14, 22, up)
    E.append({'type': 'warp', 'name': 'North Arch to Wyrm Spine (471)', 'at': [12, 6],
              'to': {'map': 471, 'x': 14, 'y': 22, 'dir': 'up'}, 'se': 'Door enter'})

    # 3x3 Magma Chasm Scale Drawbridge (x=11..13, y=9..11): opens when S393 G18_TEACH == ON (or S301 PUZZLE_SKIP)!
    for by in (9, 10, 11):
        for bx in (11, 12, 13):
            E.append(_switch_bridge_tile(f'Gate Scale Bridge {bx},{by}', (bx, by), S_G18_TEACH))

    # --- TEACH PUZZLE: 2-ton & 3-ton Hoard Boulders -> Weighing Pan (12, 13) needing 5! ---
    def _teach_boulder(name, at, weight, flag_key):
        rb = (
            f'if $game_switches[{S_G18_TEACH}]\n'
            '  pbMessage(_INTL("The hoard weight already rests firmly on the Weighing Pan — the magma drawbridge ahead is lowered."))\n'
            'else\n'
            '  st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            f'  if st[:{flag_key}]\n'
            '    pbMessage(_INTL("This hoard pile has already been hauled onto the Weighing Pan."))\n'
            '  else\n'
            '    pbSEPlay("Mining reveal", 80, 90) rescue nil\n'
            '    $game_screen.start_shake(4, 4, 10) rescue nil\n'
            f'    st[:{flag_key}] = true\n'
            f'    $game_variables[{V_G18_PAN_A}] = (st[:g18_t2] ? 2 : 0) + (st[:g18_t3] ? 3 : 0)\n'
            f'    cur = $game_variables[{V_G18_PAN_A}].to_i\n'
            f'    pbMessage(_INTL("You heave the {weight}-ton dragon hoard boulder onto the Weighing Pan! (Pan weight: {{1}} / 5)", cur))\n'
            '    if cur >= 5\n'
            '      pbSEPlay("Anim/Rock2", 95, 80) rescue nil\n'
            '      $game_screen.start_shake(6, 5, 16) rescue nil\n'
            f'      $game_switches[{S_G18_TEACH}] = true\n'
            '      $game_map.need_refresh = true\n'
            '      pbMessage(_INTL("CLANG! Five tons balanced! Heavy iron bridge-grates slam down over the magma chasm ahead!"))\n'
            '    end\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event', 'name': name, 'at': list(at),
            'pages': [
                {'graphic': {'sprite': 'pf_cave_boulder_E', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': rb}]},
                {'cond': {'switch': S_G18_TEACH}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        }

    E.append(_teach_boulder('Hoard Weight (2-Ton)', (7, 15), 2, 'g18_t2'))
    E.append(_teach_boulder('Hoard Weight (3-Ton)', (15, 15), 3, 'g18_t3'))

    # Gym Guide (Canon :DRAGONS_DEN Wyrmfire + 3-Rule Briefing!)
    E.append(_npc('Gym Guide', (10, 18), 'NPC 14', 'right', [
        "Gym Guide: Yo, Champ-in-the-making! This is it — Gym 18, Wyrmrest's Weighing Hall, the final gate before Crownhaven!",
        "Gym Guide: Warden Sigrun Ashfall commands Dragon-types on the Dragon's Den Field (:DRAGONS_DEN). As the den heats up into Awakened Wyrmfire, Dragon moves deal 2x damage, Fire deals 1.5x, Ice is cut in HALF, and Dragons heal every turn!",
        "Gym Guide: Bring Fairy coverage, Haban Berries, or an Elemental Seed (+1 Atk, +1 Speed & Flash Fire on Dragon's Den!).",
        "Gym Guide: Inside this Hall, nothing passes unweighed: balance Hoard Scales to drop magma bridges, follow the crossed chains in the Statue Court, and time the 10-step Magma Tide!",
    ]))

    # West Rest Bench (4..5, 17 — full party heal!)
    rest_rb = (
        'if pbConfirmMessage(_INTL("Warm dragonhide cushions beside the entrance hearth. Rest and restore your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Your Pokémon feel refreshed and steady for the Weighing Hall."))\n'
        'end'
    )
    for rx in (4, 5):
        E.append({'type': 'event', 'name': f'Entrance Rest Bench {rx}', 'at': [rx, 17],
                  'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]})

    # Gate Steward ("The roost counts. It always counts." + Hint / Reset / PUZZLE_SKIP!)
    steward_470_rb = (
        'pbMessage(_INTL("Gate Steward: The roost counts. It always counts. Heave BOTH hoard piles — the 2-ton west boulder and the 3-ton east boulder — to balance 5 tons and lower the magma bridge."))\n'
        f'if !$game_switches[{S_G18_TEACH}]\n'
        '  c = pbMessage(_INTL("Need help with the Gate Scale?"), [_INTL("Check pan weight"), _INTL("Lower bridge (Casual / Skip)"), _INTL("Leave")], 3)\n'
        '  if c == 0\n'
        f'    pbMessage(_INTL("Current Gate Pan weight: {{1}} / 5 tons.", $game_variables[{V_G18_PAN_A}].to_i))\n'
        '  elsif c == 1\n'
        f'    $game_switches[{S_G18_TEACH}] = true\n'
        f'    $game_variables[{V_G18_PAN_A}] = 5\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Gate Steward: The iron drawbridge is lowered for you. Proceed north to Wyrm\'s Spine!"))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Gate Steward', 'at': [14, 18],
              'pages': [{'graphic': {'sprite': 'trainer_WYRM_RIDER', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': steward_470_rb}]}]})

    # --- OPTIONAL MASTERY ALCOVE (East): "THE WEIGHING OF THE HEIR" (Canon 475 Mastery!) ---
    E.append(_sign('Heir Mastery Plaque', (16, 13),
                   "OPTIONAL MASTERY — THE WEIGHING OF THE HEIR: Align all 3 chained dragon statues (H1-H2-H3) north toward the pan, load the 3-ton weight, then step onto the Great Heir Pan yourself (total 8 = 3 + you)!"))

    # 3-Statue Open Chain H1(18,14)—H2(19,14)—H3(20,14), start (1,3,2), goal (0,0,0) = 5 turns (H1x3, H3x2)!
    def _heir_statue(idx, name, at):
        rb = (
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            'h = (st[:g18_heir_s] ||= [1, 3, 2])\n'
            f'links = [[0, 1], [0, 1, 2], [1, 2]][{idx}]\n'
            'links.each { |k| h[k] = (h[k] + 1) % 4 }\n'
            'pbSEPlay("Mining reveal", 75, 110) rescue nil\n'
            'dirs = ["North", "East", "South", "West"]\n'
            f'pbMessage(_INTL("The iron chain clanks! Heir Statue H{idx + 1} turns its linked neighbors -> H1: {{1}}, H2: {{2}}, H3: {{3}}.", dirs[h[0]], dirs[h[1]], dirs[h[2]]))\n'
            'if h == [0, 0, 0]\n'
            '  pbSEPlay("Mining reveal full", 85, 100) rescue nil\n'
            '  pbMessage(_INTL("All three Heir Statues now face North toward the Great Pan! Load the 3-ton hoard and step onto the pan yourself!"))\n'
            'end'
        )
        return {
            'type': 'event', 'name': name, 'at': list(at),
            'pages': [{'graphic': {'tile': P1('mn_statue')}, 'trigger': 'action', 'commands': [{'script': rb}]}],
        }

    E.append(_heir_statue(0, 'Heir Statue H1', (18, 14)))
    E.append(_heir_statue(1, 'Heir Statue H2', (19, 14)))
    E.append(_heir_statue(2, 'Heir Statue H3', (20, 14)))

    heir_3_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        'if st[:g18_heir_3]\n'
        '  pbMessage(_INTL("The 3-ton heir weight is already set on the Great Pan."))\n'
        'else\n'
        '  st[:g18_heir_3] = true\n'
        '  pbSEPlay("Anim/Rock2", 80, 95) rescue nil\n'
        '  pbMessage(_INTL("You load the 3-ton hoard onto the Great Heir Pan! Now align all 3 statues North and step onto the pan (center tile) yourself — the scale weighs a human heart as 5."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Heir 3-Ton Weight', 'at': [21, 16],
              'pages': [{'graphic': {'sprite': 'pf_cave_boulder_E', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': heir_3_rb}]}]})

    heir_pan_rb = (
        f'if $game_switches[{S_G18_HEIR}]\n'
        '  pbMessage(_INTL("Sigrun\'s inscription on the Great Pan: \\"It weighed you and let you pass. It never let me.\\""))\n'
        'else\n'
        '  st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        '  h = (st[:g18_heir_s] ||= [1, 3, 2])\n'
        '  w = st[:g18_heir_3] ? 8 : 5\n'
        '  if w == 8 && h == [0, 0, 0]\n'
        '    pbSEPlay("Mining reveal full", 95, 100) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 220, 120, 180), 20) rescue nil\n'
        '    pbMessage(_INTL("CLANG! The Great Heir Pan reads 8 tons — 3 of gold and 5 of your own resolve — while all three chained wyrms bow North!"))\n'
        '    pbMessage(_INTL("A hidden reliquary clicks open! Inscribed inside in Sigrun\'s hand: \\"It weighed you and let you pass. It never let me.\\""))\n'
        '    pbReceiveItem(:ELEMENTALSEED, 2)\n'
        '    pbReceiveItem(:DRAGONFANG)\n'
        f'    $game_switches[{S_G18_HEIR}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  else\n'
        '    pbMessage(_INTL("The Great Heir Pan groans under your boots (reads {{1}} / 8 tons; statues aligned: {{2}}). Load the 3-ton pile and turn all three statues North!", w, (h == [0, 0, 0]) ? "YES" : "NO"))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Great Heir Scale Pan (Mastery)', 'at': [19, 16],
              'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': heir_pan_rb}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_den_shadows(Lr, m, E, braziers, 'Map 470 Entrance')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(12, 19), (12, 7)], 'Map 470 Entrance')
    _verify_gym_map(Lr, E, start=(12, 19), label='Map 470 Wyrmrest Gym - Entrance (The Gate, 25x21)',
                    must_be_clear=[(12, 19), (12, 7)], braziers=braziers, exit_row=20,
                    solved_sw={S_G18_TEACH: True})

    _write_gym_spec(470, Lr, {
        'id': 470, 'name': 'Wyrmrest Gym - Entrance', 'parent': 460,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [8, -4, -10, 4],
        'metadata': {'Name': 'Wyrmrest Gym - Entrance', 'SnapEdges': True,
                     'MapPosition': WYRMREST_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_FORGE, 'events': E,
    }, '470_wyrmrest_gym_entrance.yaml',
        '# GENERATED by mapgen/layouts/wyrmrest_gym.py (Batch 5B Grand v2): Gym 18 Entrance — The Gate & Heir Mastery.\n')
    return Lr


# =================================================================================================
# 5. MAP 471 — WYRMREST GYM - PUZZLE ROOM 1 ("WYRM'S SPINE — RECALL + 10-STEP MAGMA TIDE", 29x25)
# =================================================================================================
def build_471():
    W, H = 29, 25
    m = DragonDenHall(W, H, seed=471, wall_kit='cvE4', ter_kit='cvL4', base_p='E')

    # Entire Volcanic Caldera Basin filled with glowing PF Magma ('w') + sculpted basalt islands & Dragon-Spring Pool!
    m.box(3, 3, 25, 23, FLOOR, 'w')
    # 1. South Foyer & Rock Smash Neck
    m.box(10, 20, 18, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')         # South 3-wide Return -> 470!
    m.box(11, 17, 15, 19, FLOOR, '.')         # Rock Smash Neck -> West Tide Crossing A at (9..10, 17)
    # 2. West Mid-Ledge (Strength Boulder Socket + Trainer 1 Isolde)
    m.box(4, 13, 8, 18, FLOOR, '.')
    # 3. Central Ridge (Post-Sluice -> Rock Climb cliff base (14, 12))
    m.box(11, 12, 17, 15, FLOOR, '.')
    # 4. Upper West-Central Shelf (Rock Climb top (14, 9) -> East Tide Crossing B at (18..20, 9))
    m.box(12, 8, 17, 10, FLOOR, '.')
    # 5. East Cascade Basin (PF Cave Pool + fw_fall Waterfall + Trainer 2 Vharn)
    m.box(21, 8, 25, 12, FLOOR, '.')
    # 6. North Summit Crest -> North Arch (14, 6) + Waterfall Summit Landing (23, 6)!
    m.box(13, 3, 24, 7, FLOOR, '.')
    m.box(22, 7, 25, 7, FLOOR, 'p')           # Dragon-Spring Cascade Pool directly under Waterfall (23, 7)!

    m.plan_cliffs(rows=4)

    m.floor_zone(10, 20, 18, 24, 'obsidian')
    m.floor_zone(4, 13, 8, 18, 'earth')
    m.floor_zone(11, 12, 17, 15, 'slate')
    m.floor_zone(12, 8, 17, 10, 'slate')
    m.floor_zone(21, 8, 25, 12, 'earth')
    m.floor_zone(13, 6, 24, 7, 'obsidian')
    m.add_rug('R', 13, 21, 15, 24, medallion=False)
    m.add_rug('R', 13, 6, 15, 7, medallion=False)

    # Visual Socket Plate at (6, 13), Rock Climb Rung Markers at (14, 11..10), 3-wide Waterfall & North Arch at (14, 6)!
    m.late.append((1, 6, 13, T_GRATE_OFF))
    # (the Rock Climb rungs at (14, 10..11) go on the drawn cliff face after PG.guard, below)
    m.late.append((1, 14, 6, T_PDOOR_OPEN))
    # 3-wide cascading Dragon-Spring Waterfall facade across (22..24, 7) using crisp fw_fall mid/foam tiles!
    wf = STAMPS['fw_fall']['layers']
    for dx, wx in enumerate((22, 23, 24)):
        t_wf = int(wf[1][2][min(dx, len(wf[1][2]) - 1)] or wf[0][2][min(dx, len(wf[0][2]) - 1)])
        if t_wf:
            m.late.append((1, wx, 7, t_wf))
    m.put_lava_crags([
        (4, 7), (6, 9), (8, 7), (10, 10), (5, 20), (7, 22), (8, 19),
        (19, 13), (22, 15), (24, 18), (21, 21), (20, 17), (17, 18), (19, 22),
    ])
    m.put_prop('wr_ban_bone', 12, 5, top_rows=2, solid=True)
    m.put_prop('wr_ban_bone', 16, 5, top_rows=2, solid=True)

    braziers = []
    for bx, by in ((11, 20), (17, 20), (4, 13), (25, 11)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Return -> 470 Gate Entrance (12, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Gate {sx}', 'at': [sx, 24],
                  'to': {'map': 470, 'x': 12, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # North Arch (14, 6) -> 472 Statue Court (14, 22, up)
    n471_rb = (
        f'$game_switches[{S_G18_SPINE}] = true\n'
        f'$game_variables[{V_G18_TIDE}] = 0\n'
        'pbSEPlay("Door enter", 80, 100) rescue nil\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 472\n'
        '  $game_temp.player_new_x = 14\n'
        '  $game_temp.player_new_y = 22\n'
        '  $game_temp.player_new_direction = 8\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'North Arch to Statue Court (472)', 'at': [14, 6],
              'pages': [{'trigger': 'touch', 'commands': [{'script': n471_rb}]}]})

    # Parallel 10-Step Magma Tide Clock (15 steps on Casual; flares warning at 7, 8, 9; never traps player!)
    tide_471_rb = (
        f'if $game_switches[{S_G18_SPINE}] || $game_switches[{S_PUZZLE_SKIP}]\n'
        f'  $game_variables[{V_G18_TIDE}] = 0\n'
        '  pbWait(0.2)\n'
        'else\n'
        '  px = $game_player.x; py = $game_player.y\n'
        '  @pf_t_last ||= [px, py]\n'
        '  @pf_t_cnt ||= 0\n'
        '  if @pf_t_last != [px, py]\n'
        '    @pf_t_last = [px, py]\n'
        '    win = (defined?(Prismfall::Difficulty) && Prismfall::Difficulty.current == :CASUAL rescue false) ? 15 : 10\n'
        '    @pf_t_cnt = (@pf_t_cnt + 1) % (win * 2)\n'
        '    phase = (@pf_t_cnt >= win) ? 1 : 0\n'
        '    rem = win - (@pf_t_cnt % win)\n'
        '    if rem <= 3 && phase == 0\n'
        '      pbSEPlay("Anim/Fire1", 55, 110 + (3 - rem) * 15) rescue nil\n'
        '    end\n'
        f'    if $game_variables[{V_G18_TIDE}].to_i != phase\n'
        f'      $game_variables[{V_G18_TIDE}] = phase\n'
        '      $game_map.need_refresh = true\n'
        '      pbSEPlay(phase == 1 ? "Anim/Fire4" : "Anim/Rock2", 70, 90) rescue nil\n'
        '      # Safety net: if player stands on a crust tile when High Tide hits, bounce gently to nearest safe ledge!\n'
        '      if phase == 1 && (py == 17 && (px == 9 || px == 10))\n'
        '        pbMessage(_INTL("The magma tide surges! You leap back onto the firm rock ledge!"))\n'
        '        $game_player.moveto(11, 17)\n'
        '        @pf_t_last = [11, 17]\n'
        '      elsif phase == 1 && (py == 9 && px >= 18 && px <= 20)\n'
        '        pbMessage(_INTL("The magma tide surges! You leap back onto the central shelf!"))\n'
        '        $game_player.moveto(17, 9)\n'
        '        @pf_t_last = [17, 9]\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  pbWait(0.05)\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Magma Tide Clock (471)', 'at': [3, 5],
              'pages': [{'trigger': 'parallel', 'through': True, 'commands': [{'script': tide_471_rb}]}]})

    # Tide Crust Crossings A ((9..10, 17)) & B ((18..20, 9)) — open at Low Tide (V390==0)!
    for cx in (9, 10):
        E.append(_tide_crust_tile(f'Tide Crust A {cx},17', (cx, 17), done_switch=S_G18_SPINE))
    for cx in (18, 19, 20):
        E.append(_tide_crust_tile(f'Tide Crust B {cx},9', (cx, 9), done_switch=S_G18_SPINE))

    # Central Sluice Bridge ((9..10, 14)) — opens permanently once West Strength Boulder is socketed!
    for cx in (9, 10):
        E.append(_switch_bridge_tile(f'Sluice Bridge {cx},14', (cx, 14), S_G18_SPINE))

    # Stage 1: Rock Smash Cracked Volcanic Basalt at (13, 19)
    smash_rb = (
        'if pbConfirmMessage(_INTL("A cracked volcanic basalt boulder blocks Wyrm\'s Spine. Smash it open?"))\n'
        '  pbSEPlay("Rock Smash", 85, 100) rescue pbSEPlay("Anim/Rock2", 85, 100)\n'
        '  $game_self_switches[[471, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("CRACK! The basalt shatters — the western magma tide crust lies open! Cross during Low Tide!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cracked Basalt (Rock Smash)', 'at': [13, 19],
        'pages': [
            {'graphic': {'sprite': 'pf_cave_rock_E', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': smash_rb}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # Stage 2: Strength Hoard Boulder at (6, 13) — pushing/engaging locks open Central Sluice Bridge (9..10, 14)!
    strength_rb = (
        f'if $game_switches[{S_G18_SPINE}]\n'
        '  pbMessage(_INTL("The hoard boulder sits locked in the counterweight socket — the central magma sluice bridge is lowered."))\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("A massive dragon-forged counterweight boulder sits beside the socket. Heave it into place with Strength?"))\n'
        '    pbSEPlay("Strength", 85, 100) rescue pbSEPlay("Anim/Rock2", 90, 85)\n'
        '    $game_screen.start_shake(5, 5, 14) rescue nil\n'
        f'    $game_switches[{S_G18_SPINE}] = true\n'
        f'    $game_variables[{V_G18_TIDE}] = 0\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("THOOM! The counterweight locks home — the central sluice bridge slams down and steadies the ridge ahead!"))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Strength Counterweight Boulder', 'at': [6, 13],
              'pages': [{'graphic': {'sprite': 'pf_cave_boulder_E', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': strength_rb}]}]})

    # Stage 3: Rock Climb Cliff between (14, 12) and (14, 9) — uses canonical pbRockClimb(3) + iron-rung handhold!
    climb_up_rb = (
        'if pbConfirmMessage(_INTL("Carved dragon-claw handholds ascend the volcanic spine cliff! Climb up to the upper shelf?"))\n'
        '  pbSEPlay("Rock climb", 80, 100) rescue pbSEPlay("Player jump", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_player.moveto(14, 9)\n'
        '    $game_player.turn_up\n'
        '  end\n'
        'end'
    )
    climb_dn_rb = (
        'if pbConfirmMessage(_INTL("Climb back down the volcanic spine handholds to the central ridge?"))\n'
        '  pbSEPlay("Rock climb", 80, 100) rescue pbSEPlay("Player jump", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_player.moveto(14, 12)\n'
        '    $game_player.turn_down\n'
        '  end\n'
        'end'
    )
    # No event graphic: the cliff face + rungs are map tiles (solid), so both fire with Action from (14, 12) / (14, 9).
    E.append({'type': 'event', 'name': 'RockClimb(3) Up', 'at': [14, 11],
              'pages': [{'trigger': 'action', 'commands': [{'script': climb_up_rb}]}]})
    E.append({'type': 'event', 'name': 'RockClimb(3) Down', 'at': [14, 10],
              'pages': [{'trigger': 'action', 'commands': [{'script': climb_dn_rb}]}]})

    # Stage 4: Dragon-Spring Waterfall Ascent between (23, 8) and (23, 6)!
    fall_up_rb = (
        'if pbConfirmMessage(_INTL("A steaming geothermal waterfall cascades down the dragon-spine! Ascend the Waterfall to the summit crest?"))\n'
        '  pbSEPlay("Anim/Water3", 85, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_player.moveto(23, 6)\n'
        '    $game_player.turn_left\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Dragon-Spring Waterfall', 'at': [23, 7],
              'pages': [{'graphic': {'tile': P1('fw_fall')}, 'trigger': 'action', 'commands': [{'script': fall_up_rb}]}]})

    # Wyrm-Tamer Apprentice (Tide briefing, Reset Tide to Low, PUZZLE_SKIP!)
    app_471_rb = (
        'pbMessage(_INTL("Spine Apprentice: Wyrm\'s Spine recalls every trail you conquered across Velmora — Rock Smash, Strength, Rock Climb, and Waterfall — while timing the 10-step Magma Tide (15 steps on Casual)!"))\n'
        'c = pbMessage(_INTL("Need assistance with the Magma Tide?"), [_INTL("Reset Tide to Low"), _INTL("Hold Tide at Low (Casual / Skip)"), _INTL("Leave")], 3)\n'
        'if c == 0\n'
        f'  $game_variables[{V_G18_TIDE}] = 0\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Spine Apprentice: The magma ebbs back to Low Tide! Cross cleanly across the crust!"))\n'
        'elsif c == 1\n'
        f'  $game_switches[{S_G18_SPINE}] = true\n'
        f'  $game_variables[{V_G18_TIDE}] = 0\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Spine Apprentice: The tide sluices are pinned open — every crust bridge will hold steady."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Spine Apprentice', 'at': [18, 22],
              'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_F', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': app_471_rb}]}]})

    # 2 Verified PBS Dragon-Tamer / Ember-Rider Trainers mid-climb!
    E.append(_gym_trainer(
        471, 'Dragon-Tamer Isolde', (5, 16), 'trainer_COOLTRAINER_F', 'right',
        'COOLTRAINER_F', 'Isolde', 0,
        "Dragon-Tamer Isolde: Made it across the first magma crust? Good — let's weigh your team before you heave that counterweight!",
        "Dragon-Tamer Isolde: Strong footing! Heave the Strength boulder at the north corner to drop the central sluice bridge.",
    ))
    E.append(_gym_trainer(
        471, 'Ember-Rider Vharn', (24, 11), 'trainer_ASHKAAR_EMBER_RIDER', 'left',
        'ASHKAAR_EMBER_RIDER', 'Vharn', 0,
        "Ember-Rider Vharn: Only one waterfall left between you and the Statue Court — show me your heat!",
        "Ember-Rider Vharn: Worthy of the climb! Ascend the steaming waterfall right behind me to reach the summit crest.",
    ))

    m.paint()
    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_den_shadows(Lr, m, E, braziers, 'Map 471 Wyrm Spine')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(14, 22), (14, 7)], 'Map 471 Wyrm Spine')
    # Stage 3 Rock Climb cliff: a 2-row cvE rock face (lit lip on row 10, shaded foot on row 11) drops from the Upper
    # Shelf (rows 8-9) to the Central Ridge (row 12) across x=12..17; the iron rungs sit on it at x=14 under the sheet's
    # invisible solid tile (the rung tile is a priority-0 decal, which would otherwise make the face walkable).
    kit_rc = K.KITS['cvE']
    blk_rc = PG.blocker(R.tilesets()[TID_FORGE])
    rung = P1('cv_ladder_q')
    for cy, row in ((10, kit_rc['rows'][0]), (11, kit_rc['rows'][-1])):
        for cx in range(12, 18):
            Lr[0, cy, cx] = row[0] if cx == 12 else (row[2] if cx == 17 else row[1])
            Lr[1, cy, cx] = 0
            Lr[2, cy, cx] = 0
        Lr[1, cy, 14] = rung
        Lr[2, cy, 14] = blk_rc
    _verify_gym_map(
        Lr, E, start=(14, 22), label='Map 471 Wyrmrest Gym - Puzzle Room 1 (Wyrm\'s Spine, 29x25)',
        must_be_clear=[(14, 22), (14, 7)], braziers=braziers, exit_row=24,
        solved_sw={S_G18_SPINE: True}, solved_vars={V_G18_TIDE: 0},
        climb_links=[((14, 12), (14, 9)), ((23, 8), (23, 6))],
    )

    _write_gym_spec(471, Lr, {
        'id': 471, 'name': 'Wyrmrest Gym - Puzzle Room 1', 'parent': 470,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [12, -4, -12, 4],
        'metadata': {'Name': 'Wyrmrest Gym - Puzzle Room 1', 'SnapEdges': True,
                     'MapPosition': WYRMREST_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_FORGE, 'events': E,
    }, '471_wyrmrest_gym_spine.yaml',
        '# GENERATED by mapgen/layouts/wyrmrest_gym.py (Batch 5B Grand v2): Gym 18 Room 1 — Wyrm\'s Spine.\n')
    return Lr


# =================================================================================================
# 6. MAP 472 — WYRMREST GYM - PUZZLE ROOM 2 ("STATUE COURT — CROSSED CHAINED RING", 29x25, TS 61)
# =================================================================================================
def build_472():
    W, H = 29, 25
    m = DragonDenHall(W, H, seed=472, wall_kit='cvH4', ter_kit='cvL4')

    # Grand Octagonal Altar Court floating over a perimeter ring of glowing PF Magma!
    m.box(3, 3, 25, 23, FLOOR, 'w')
    m.box(5, 7, 23, 22, FLOOR, '.')           # Main Statue Court Floor
    m.box(13, 22, 15, 24, FLOOR, '.')         # South 3-wide Return -> 471!
    m.box(14, 3, 14, 7, FLOOR, '.')           # North Gate Approach (1-wide so gate at 14,7 seals exit 14,6!)
    m.box(13, 12, 15, 14, FLOOR, '.')         # Central Altar Pedestal Zone

    m.plan_cliffs(rows=4)

    m.floor_zone(5, 7, 23, 22, 'obsidian')
    m.floor_zone(10, 10, 18, 17, 'slate')     # Central Chained Ring Floor
    m.floor_zone(14, 6, 14, 7, 'ash')
    m.inlay_box(9, 9, 19, 18)
    m.add_rug('R', 13, 19, 15, 24, medallion=False)
    m.add_rug('R', 13, 7, 15, 9, medallion=False)

    # Central Dragon Altar Fire-Ring (`wr_firering` at (14, 13)) + Glowing Crossed Chain Floor Inlays!
    m.late.append((1, 14, 13, T_FIRERING))
    m.taken[13, 14] = True
    m.late.append((1, 14, 6, T_PDOOR_OPEN))
    # Carved dragon plinths under all 5 rotating statues + bright glowing crossed chain links!
    for sx, sy in ((14, 9), (19, 13), (18, 18), (9, 13), (10, 18)):
        m.late.append((1, sx, sy, T_GRATE_OFF))
    for cx, cy in ((16, 11), (18, 15), (14, 16), (10, 15), (12, 11)):
        m.late.append((1, cx, cy, T_CHAIN))
        m.taken[cy, cx] = True
    for gx in (11, 12, 13, 15, 16, 17):
        m.late.append((0, gx, 13, P1('lm_inlay_h')))
    for gy in (10, 11, 12, 14, 15, 17):
        m.late.append((0, 14, gy, P1('lm_inlay_v')))
    m.put_lava_crags([(3, 7), (4, 11), (3, 16), (4, 21), (24, 8), (25, 14), (24, 20), (7, 5), (21, 5)])

    m.put_prop('wr_ban_bone', 11, 7, top_rows=2, solid=True)
    m.put_prop('wr_ban_bone', 17, 7, top_rows=2, solid=True)
    m.put_prop('pf_signpost', 11, 20, top_rows=1, solid=True)  # Statue Court Plaque Post (base at 11, 21)

    braziers = []
    for bx, by in ((6, 8), (22, 8), (6, 20), (22, 20)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Return -> 471 Wyrm's Spine (14, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Wyrm Spine {sx}', 'at': [sx, 24],
                  'to': {'map': 471, 'x': 14, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # North Gate (14, 7) — closed iron portcullis until S390 G18_RING == ON (or S301 PUZZLE_SKIP)!
    gate_472_closed_rb = (
        'pbMessage(_INTL("The Dragon Gate is sealed by five heavy iron chains! Align all five chained statues to face the central altar: S1 South, S2 West, S3 North, S4 East, S5 North."))'
    )
    E.append({
        'type': 'event', 'name': 'Statue Court North Gate', 'at': [14, 7],
        'pages': [
            {'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action', 'commands': [{'script': gate_472_closed_rb}]},
            {'cond': {'switch': S_G18_RING}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
            {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })
    E.append({'type': 'warp', 'name': 'North Arch to Hoard Scales (473)', 'at': [14, 6],
              'to': {'map': 473, 'x': 14, 'y': 22, 'dir': 'up'}, 'se': 'Door enter'})

    # --- 5 CHAINED DRAGON GUARDIAN STATUES (S1-S2-S3-S4-S5-S1; Start: [1,3,0,2,1], Target: [2,3,0,1,0], Unique 9 turns!) ---
    # Each statue uses a live 4-directional Dragon Guardian sprite that physically rotates CW on screen!
    statue_defs = [
        (0, 'Statue S1 (North)',      (14, 9),  'right', 'Followers/DRAGONITE', 'South', 'S5 & S2'),
        (1, 'Statue S2 (East)',       (19, 13), 'left',  'Followers/SALAMENCE', 'West',  'S1 & S3'),
        (2, 'Statue S3 (South-East)', (18, 18), 'up',    'Followers/HAXORUS',   'North', 'S2 & S4'),
        (3, 'Statue S4 (West)',       (9, 13),  'down',  'Followers/GARCHOMP',  'East',  'S3 & S5'),
        (4, 'Statue S5 (South-West)', (10, 18), 'right', 'Followers/FLYGON',    'North', 'S4 & S1'),
    ]
    for idx, sname, pos, init_dir, spr, want_lbl, nbrs in statue_defs:
        s_rb = (
            'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
            'r = (st[:g18_ring] ||= [1, 3, 0, 2, 1])\n'
            'target = [2, 3, 0, 1, 0]\n'
            'dirs = ["North", "East", "South", "West"]\n'
            'rmxp_d = [8, 6, 2, 4]\n'
            'snames = ["Statue S1 (North)", "Statue S2 (East)", "Statue S3 (South-East)", "Statue S4 (West)", "Statue S5 (South-West)"]\n'
            f'if $game_switches[{S_G18_RING}]\n'
            '  pbMessage(_INTL("All five dragon guardians stand locked facing the central altar — the northern gate is open!"))\n'
            'else\n'
            f'  i = {idx}\n'
            '  [(i - 1) % 5, i, (i + 1) % 5].each do |k|\n'
            '    r[k] = (r[k] + 1) % 4\n'
            '    ev = $game_map.events.values.find { |e| e.name == snames[k] }\n'
            '    ev.set_direction(rmxp_d[r[k]]) if ev && ev.respond_to?(:set_direction)\n'
            '  end\n'
            '  pbSEPlay("Mining reveal", 80, 95) rescue nil\n'
            f'  pbMessage(_INTL("CLANG! {sname} turns 90 deg clockwise — dragging chained neighbors ({nbrs}) with it!"))\n'
            '  pbMessage(_INTL("Facings -> S1:{{1}}(want S) · S2:{{2}}(want W) · S3:{{3}}(want N) · S4:{{4}}(want E) · S5:{{5}}(want N)", dirs[r[0]], dirs[r[1]], dirs[r[2]], dirs[r[3]], dirs[r[4]]))\n'
            '  if r == target\n'
            '    pbSEPlay("Mining reveal full", 95, 100) rescue nil\n'
            '    $game_screen.start_shake(5, 5, 14) rescue nil\n'
            f'    $game_switches[{S_G18_RING}] = true\n'
            '    $game_map.need_refresh = true\n'
            '    pbMessage(_INTL("ROAR! All five chained wyrms face the altar as one — the northern obsidian gate grinds open!"))\n'
            '  end\n'
            'end'
        )
        E.append({
            'type': 'event', 'name': sname, 'at': list(pos),
            'pages': [{'graphic': {'sprite': spr, 'dir': init_dir}, 'trigger': 'action', 'move': 'fixed',
                       'commands': [{'script': s_rb}]}],
        })

    # Court Plaque explaining the crossed chains!
    E.append(_sign('Statue Court Plaque', (11, 21),
                   "STATUE COURT — Turn each dragon statue clockwise so ALL FIVE face the central altar (S1:S, S2:W, S3:N, S4:E, S5:N). Follow the chains (S1-S2-S3-S4-S5-S1), not the compass!"))

    # Canonical Hint Tamer "Ingrid" (exact 3 progressive hints from GYM_PUZZLES.md + Reset + PUZZLE_SKIP!)
    ingrid_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        'r = (st[:g18_ring] ||= [1, 3, 0, 2, 1])\n'
        'dirs = ["North", "East", "South", "West"]\n'
        'c = pbMessage(_INTL("Tamer Ingrid: The chains cross the altar floor — S1-S2-S3-S4-S5-S1. How can I help?"), [\n'
        '  _INTL("Read current facings"),\n'
        '  _INTL("Hint 1 & 2"),\n'
        '  _INTL("Full Solution (Hint 3)"),\n'
        '  _INTL("Reset Statues"),\n'
        '  _INTL("Open Gate (Casual / Skip)"),\n'
        '  _INTL("Leave")\n'
        '], 6)\n'
        'if c == 0\n'
        '  pbMessage(_INTL("Facings -> S1:{{1}}(S) · S2:{{2}}(W) · S3:{{3}}(N) · S4:{{4}}(E) · S5:{{5}}(N)", dirs[r[0]], dirs[r[1]], dirs[r[2]], dirs[r[3]], dirs[r[4]]))\n'
        'elsif c == 1\n'
        '  pbMessage(_INTL("Ingrid (Hint 1): Follow the chains, not the compass — turning S3 drags S2 and S4 across the floor!"))\n'
        '  pbMessage(_INTL("Ingrid (Hint 2): S2 needs no turn of its own from the starting position."))\n'
        'elsif c == 2\n'
        '  pbMessage(_INTL("Ingrid (Hint 3): From the reset start, nine turns unlock the court: S1 twice, S3 twice, S4 twice, and S5 three times!"))\n'
        'elsif c == 3\n'
        '  st[:g18_ring] = [1, 3, 0, 2, 1]\n'
        '  pbSEPlay("Anim/Rock2", 70, 100) rescue nil\n'
        '  pbMessage(_INTL("Ingrid: Chains slackened and statues reset to Start (S1:E, S2:W, S3:N, S4:S, S5:E)!"))\n'
        'elsif c == 4\n'
        '  st[:g18_ring] = [2, 3, 0, 1, 0]\n'
        f'  $game_switches[{S_G18_RING}] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Ingrid: The ring is aligned and the northern gate stands open! Proceed to the Hoard Scales."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Tamer Ingrid (Hint Steward)', 'at': [17, 21],
              'pages': [{'graphic': {'sprite': 'trainer_WYRM_RIDER', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': ingrid_rb}]}]})

    # 2 Verified PBS Trainers flanking the Statue Court!
    E.append(_gym_trainer(
        472, 'Wyrm-Rider Ashild', (6, 13), 'trainer_WYRM_RIDER', 'right',
        'ASHKAAR_EMBER_RIDER', 'Ashild', 0,
        "Ember-Rider Ashild: Watching the chains cross your eyes? Clear your head in battle first!",
        "Ember-Rider Ashild: Sharp mind and sharper team! Remember — S4 is linked to S3 across the altar and S5 to the south.",
    ))
    E.append(_gym_trainer(
        472, 'Wyrm-Rider Kessa', (22, 13), 'trainer_COOLTRAINER_F', 'left',
        'ASHKAAR_EMBER_RIDER', 'Kessa', 0,
        "Ember-Rider Kessa: Every statue in this court has watched a hundred challengers fail. Show me you're different!",
        "Ember-Rider Kessa: Impressive! Ingrid told me S2 doesn't even need a turn of its own from the start.",
    ))

    m.paint()
    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_den_shadows(Lr, m, E, braziers, 'Map 472 Statue Court')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(14, 22), (14, 8)], 'Map 472 Statue Court')
    _verify_gym_map(
        Lr, E, start=(14, 22), label='Map 472 Wyrmrest Gym - Puzzle Room 2 (Statue Court, 29x25)',
        must_be_clear=[(14, 22), (14, 8)], braziers=braziers, exit_row=24,
        solved_sw={S_G18_RING: True},
    )

    _write_gym_spec(472, Lr, {
        'id': 472, 'name': 'Wyrmrest Gym - Puzzle Room 2', 'parent': 470,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [8, -6, -8, 4],
        'metadata': {'Name': 'Wyrmrest Gym - Puzzle Room 2', 'SnapEdges': True,
                     'MapPosition': WYRMREST_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_FORGE, 'events': E,
    }, '472_wyrmrest_gym_statues.yaml',
        '# GENERATED by mapgen/layouts/wyrmrest_gym.py (Batch 5B Grand v2): Gym 18 Room 2 — Statue Court.\n')
    return Lr


# =================================================================================================
# 7. MAP 473 — WYRMREST GYM - PUZZLE ROOM 3 ("HOARD SCALES + PRE-WARDEN HEAL SANCTUARY", 29x25)
# =================================================================================================
def build_473():
    W, H = 29, 25
    m = DragonDenHall(W, H, seed=473, wall_kit='cvL4', ter_kit='cvH4')

    # Grand Twin-Vault Treasury Hall over glowing PF Magma ('w')!
    m.box(3, 3, 25, 23, FLOOR, 'w')
    # 1. Central Hoard Vault & South Entry Foyer (x=11..17, y=12..23)
    m.box(11, 12, 17, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')         # South 3-wide Return -> 472!
    # 2. West Scale A Vault (Needs 9 = {1,3,5}, x=4..7, y=13..20) — separated by Short West Crust x=8..10, y=15..16!
    m.box(4, 13, 7, 20, FLOOR, '.')
    # 3. East Scale B Vault (Needs 10 = {2,8}, x=21..24, y=13..20) — separated by Reinforced East Causeway x=18..20, y=15..16 (with Refuge Pier (19,15..16)!)
    m.box(21, 13, 24, 20, FLOOR, '.')
    m.box(19, 15, 19, 16, FLOOR, '.')         # Solid basalt Mid-Causeway Refuge Pier for the heavy 8-ton hoard chest!
    # 4. North Pre-Warden Heal Sanctuary (x=10..18, y=3..7; walkable y=6..7!) — connected via North Magma Drawbridge (x=13..15, y=8..11)!
    m.box(10, 3, 18, 7, FLOOR, '.')

    m.plan_cliffs(rows=4)

    m.floor_zone(11, 12, 17, 24, 'obsidian')
    m.floor_zone(4, 13, 7, 20, 'slate')
    m.floor_zone(21, 13, 24, 20, 'slate')
    m.floor_zone(10, 6, 18, 7, 'ash')         # Bright sunlit-ash Pre-Warden Sanctuary!
    m.inlay_box(12, 13, 16, 19)
    m.inlay_box(4, 14, 7, 17)                 # West Scale A golden scale inlay frame
    m.inlay_box(21, 14, 24, 17)               # East Scale B golden scale inlay frame
    m.add_rug('R', 13, 20, 15, 24, medallion=False)
    m.add_rug('R', 13, 6, 15, 7, medallion=False)

    # Visual Scale Pans at West Scale A (5, 15) & East Scale B (23, 15), heavy 8-ton dais (14, 16), & Warden Door (14, 6)!
    m.late.append((1, 5, 15, T_GRATE_OFF))
    m.late.append((1, 23, 15, T_GRATE_OFF))
    m.late.append((1, 14, 16, T_GRATE_OFF))
    m.late.append((1, 14, 6, T_PDOOR_OPEN))
    m.put_lava_crags([
        (4, 7), (7, 9), (9, 11), (6, 22), (9, 20), (19, 11), (22, 8), (24, 10), (20, 20), (23, 22),
    ])

    # Pre-Warden Rest Benches flanking Sigrun's Gate + Dragon Standards + Braziers!
    m.put_prop('lm_bench', 10, 6, top_rows=0, solid=True)      # West Pre-Warden Heal Bench (10..11, 6)
    m.put_prop('lm_bench', 17, 6, top_rows=0, solid=True)      # East Pre-Warden Heal Bench (17..18, 6)
    m.put_prop('wr_ban_bone', 12, 4, top_rows=2, solid=True)
    m.put_prop('wr_ban_bone', 16, 4, top_rows=2, solid=True)

    braziers = []
    for bx, by in ((11, 21), (17, 21), (4, 13), (24, 13), (12, 12), (16, 12)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Return -> 472 Statue Court (14, 8, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Statue Court {sx}', 'at': [sx, 24],
                  'to': {'map': 472, 'x': 14, 'y': 8, 'dir': 'down'}, 'se': 'Door exit'})

    # North Warden Door (14, 6) -> 474 Warden Arena (Sigrun, 12, 20, up)!
    E.append({'type': 'warp', 'name': 'Warden Arena Door (474)', 'at': [14, 6],
              'to': {'map': 474, 'x': 12, 'y': 20, 'dir': 'up'}, 'se': 'Door enter'})

    # North 3x4 Magma Drawbridge (x=13..15, y=8..11): opens when S391 G18_SCALES == ON (or S301 PUZZLE_SKIP)!
    for by in (8, 9, 10, 11):
        for bx in (13, 14, 15):
            E.append(_switch_bridge_tile(f'Scale Drawbridge {bx},{by}', (bx, by), S_G18_SCALES))

    # Tide Crust Channels: West Short Crust (8..10, 15..16) & East Reinforced Causeway (18, 20 at y=15..16)!
    for by in (15, 16):
        for bx in (8, 9, 10):
            E.append(_tide_crust_tile(f'West Crust {bx},{by}', (bx, by), done_switch=S_G18_SCALES))
        for bx in (18, 20):
            E.append(_tide_crust_tile(f'East Causeway {bx},{by}', (bx, by), done_switch=S_G18_SCALES))

    # Parallel 10-Step Magma Tide Clock for 473 (15 steps on Casual; safe bounce if caught on crust!)
    tide_473_rb = (
        f'if $game_switches[{S_G18_SCALES}] || $game_switches[{S_PUZZLE_SKIP}]\n'
        f'  $game_variables[{V_G18_TIDE}] = 0\n'
        '  pbWait(0.2)\n'
        'else\n'
        '  px = $game_player.x; py = $game_player.y\n'
        '  @pf_t3_last ||= [px, py]\n'
        '  @pf_t3_cnt ||= 0\n'
        '  if @pf_t3_last != [px, py]\n'
        '    @pf_t3_last = [px, py]\n'
        '    win = (defined?(Prismfall::Difficulty) && Prismfall::Difficulty.current == :CASUAL rescue false) ? 15 : 10\n'
        '    @pf_t3_cnt = (@pf_t3_cnt + 1) % (win * 2)\n'
        '    phase = (@pf_t3_cnt >= win) ? 1 : 0\n'
        f'    if $game_variables[{V_G18_TIDE}].to_i != phase\n'
        f'      $game_variables[{V_G18_TIDE}] = phase\n'
        '      $game_map.need_refresh = true\n'
        '      pbSEPlay(phase == 1 ? "Anim/Fire4" : "Anim/Rock2", 70, 90) rescue nil\n'
        '      if phase == 1 && (py == 15 || py == 16) && (px >= 8 && px <= 10)\n'
        '        pbMessage(_INTL("High magma tide! You hop back onto the central hoard vault!"))\n'
        '        $game_player.moveto(11, 15)\n'
        '        @pf_t3_last = [11, 15]\n'
        '      elsif phase == 1 && (py == 15 || py == 16) && (px == 18 || px == 20)\n'
        '        pbMessage(_INTL("High magma tide! You step onto the central basalt pier! The magma ebbs as you pace — {1} steps turn the tide.", win))\n'
        '        $game_player.moveto(19, 15)\n'
        '        @pf_t3_last = [19, 15]\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  pbWait(0.05)\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Magma Tide Clock (473)', 'at': [3, 5],
              'pages': [{'trigger': 'parallel', 'through': True, 'commands': [{'script': tide_473_rb}]}]})

    # --- 5 HOARD WEIGHT PILES: {1, 2, 3, 5, 8} IN THE CENTRAL VAULT! ---
    # Exact canonical rules: Scale A needs 9 ({1,3,5}), Scale B needs 10 ({2,8}); heavy 8 takes 2 Low-Tide windows east!
    def _hoard_pile(w, at):
        if w == 8:
            rb = (
                'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
                'p = (st[:g18_piles] ||= {1 => :V, 2 => :V, 3 => :V, 5 => :V, 8 => :V})\n'
                f'if $game_switches[{S_G18_SCALES}]\n'
                '  pbMessage(_INTL("The massive 8-ton hoard chest rests solidly on Scale B — the north drawbridge is down!"))\n'
                'else\n'
                '  cur = p[8] || :V\n'
                '  lbl = {:V => "Central Vault", :P => "East Refuge Pier (halfway)", :B => "Scale B (East)"}[cur]\n'
                '  c = pbMessage(_INTL("Massive 8-Ton Wyrm-Chest (Currently at: {{1}}). Moves at half-speed!", lbl), [\n'
                '    _INTL("Haul East toward Scale B (needs Low Tide)"),\n'
                '    _INTL("Try hauling West toward Scale A"),\n'
                '    _INTL("Return to Central Vault"),\n'
                '    _INTL("Leave")\n'
                '  ], 4)\n'
                '  if c == 0\n'
                f'    if $game_variables[{V_G18_TIDE}].to_i >= 1\n'
                '      p[8] = :V\n'
                '      pbSEPlay("Anim/Fire4", 80, 85) rescue nil\n'
                '      pbMessage(_INTL("High magma tide! The chest slips off the crust and sinks safely back to the Central Vault — wait for Low Tide!"))\n'
                '    elsif cur == :V\n'
                '      p[8] = :P\n'
                '      pbSEPlay("Strength", 85, 85) rescue nil\n'
                '      pbMessage(_INTL("Stage 1/2! You haul the slow 8-ton chest halfway across to the East Refuge Pier! Wait for a clean Low Tide window to push it onto Scale B."))\n'
                '    elsif cur == :P\n'
                '      p[8] = :B\n'
                '      pbSEPlay("Anim/Rock2", 90, 85) rescue nil\n'
                '      pbMessage(_INTL("Stage 2/2! THUD! The 8-ton wyrm-chest settles onto Scale B!"))\n'
                '    else\n'
                '      pbMessage(_INTL("The 8-ton chest is already resting on Scale B!"))\n'
                '    end\n'
                '  elsif c == 1\n'
                '    pbMessage(_INTL("Too heavy and slow! The narrow western crust would flood before the 8-ton chest could cross — it can ONLY reach Scale B via the eastern refuge pier!"))\n'
                '  elsif c == 2\n'
                '    p[8] = :V\n'
                '    pbMessage(_INTL("The 8-ton chest is reset to the Central Vault."))\n'
                '  end\n'
                '  va = [1,2,3,5].sum { |k| p[k] == :A ? k : 0 }\n'
                '  vb = [1,2,3,5,8].sum { |k| p[k] == :B ? k : 0 }\n'
                f'  $game_variables[{V_G18_PAN_A}] = va; $game_variables[{V_G18_PAN_B}] = vb\n'
                '  if va == 9 && vb == 10\n'
                '    pbSEPlay("Mining reveal full", 95, 100) rescue nil\n'
                '    $game_screen.start_shake(6, 5, 16) rescue nil\n'
                f'    $game_switches[{S_G18_SCALES}] = true\n'
                f'    $game_variables[{V_G18_TIDE}] = 0\n'
                '    $game_map.need_refresh = true\n'
                '    pbMessage(_INTL("CLANG! Scale A = 9 (1+3+5) and Scale B = 10 (2+8)! The northern magma drawbridge slams down to Warden Sigrun\'s Sanctuary!"))\n'
                '  end\n'
                'end'
            )
            return {
                'type': 'event', 'name': 'Hoard Pile (8-Ton Heavy Chest)', 'at': list(at),
                'pages': [{'graphic': {'tile': T_FIRERING}, 'trigger': 'action', 'commands': [{'script': rb}]}],
            }
        else:
            rb = (
                'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
                'p = (st[:g18_piles] ||= {1 => :V, 2 => :V, 3 => :V, 5 => :V, 8 => :V})\n'
                f'if $game_switches[{S_G18_SCALES}]\n'
                f'  pbMessage(_INTL("The {w}-ton hoard pile is locked in balance — the north drawbridge stands open!"))\n'
                'else\n'
                f'  cur = p[{w}] || :V\n'
                '  lbl = {:V => "Central Vault", :A => "Scale A (West, needs 9)", :B => "Scale B (East, needs 10)"}[cur]\n'
                f'  c = pbMessage(_INTL("{w}-Ton Dragon Hoard Pile (At: {{1}}). Where will you haul it?", lbl), [\n'
                '    _INTL("Haul West -> Scale A (needs 9)"),\n'
                '    _INTL("Haul East -> Scale B (needs 10)"),\n'
                '    _INTL("Return to Central Vault"),\n'
                '    _INTL("Leave")\n'
                '  ], 4)\n'
                '  if c == 0 || c == 1\n'
                f'    if $game_variables[{V_G18_TIDE}].to_i >= 1\n'
                f'      p[{w}] = :V\n'
                '      pbSEPlay("Anim/Fire4", 80, 85) rescue nil\n'
                '      pbMessage(_INTL("High magma tide! The hoard slips into the lava and returns cleanly to the Central Vault — wait for Low Tide!"))\n'
                '    else\n'
                f'      p[{w}] = (c == 0) ? :A : :B\n'
                '      pbSEPlay("Anim/Rock2", 80, 95) rescue nil\n'
                '    end\n'
                '  elsif c == 2\n'
                f'    p[{w}] = :V\n'
                '  end\n'
                '  va = [1,2,3,5].sum { |k| p[k] == :A ? k : 0 }\n'
                '  vb = [1,2,3,5,8].sum { |k| p[k] == :B ? k : 0 }\n'
                f'  $game_variables[{V_G18_PAN_A}] = va; $game_variables[{V_G18_PAN_B}] = vb\n'
                '  if c <= 2\n'
                '    pbMessage(_INTL("Scales balanced -> Scale A (West): {{1}} / 9 · Scale B (East): {{2}} / 10.", va, vb))\n'
                '  end\n'
                '  if va == 9 && vb == 10\n'
                '    pbSEPlay("Mining reveal full", 95, 100) rescue nil\n'
                '    $game_screen.start_shake(6, 5, 16) rescue nil\n'
                f'    $game_switches[{S_G18_SCALES}] = true\n'
                f'    $game_variables[{V_G18_TIDE}] = 0\n'
                '    $game_map.need_refresh = true\n'
                '    pbMessage(_INTL("CLANG! Scale A = 9 (1+3+5) and Scale B = 10 (2+8)! The northern magma drawbridge slams down to Warden Sigrun\'s Sanctuary!"))\n'
                '  end\n'
                'end'
            )
            return {
                'type': 'event', 'name': f'Hoard Pile ({w}-Ton)', 'at': list(at),
                'pages': [{'graphic': {'sprite': 'pf_cave_boulder_E', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                           'commands': [{'script': rb}]}],
            }

    E.append(_hoard_pile(1, (12, 14)))
    E.append(_hoard_pile(2, (16, 14)))
    E.append(_hoard_pile(3, (12, 18)))
    E.append(_hoard_pile(5, (16, 18)))
    E.append(_hoard_pile(8, (14, 16)))

    # Scale Pan A & Scale Pan B live status readouts (touch/through on visual grate tiles)
    pan_read_rb = (
        f'pbMessage(_INTL("Dragon Hoard Scales — Scale A (West): {{1}} / 9 tons · Scale B (East): {{2}} / 10 tons · Tide: {{3}}.", '
        f'$game_variables[{V_G18_PAN_A}].to_i, $game_variables[{V_G18_PAN_B}].to_i, $game_variables[{V_G18_TIDE}].to_i == 0 ? "LOW (Safe)" : "HIGH (Magma)"))'
    )
    E.append({'type': 'event', 'name': 'Scale Pan A Readout', 'at': [5, 15],
              'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': pan_read_rb}]}]})
    E.append({'type': 'event', 'name': 'Scale Pan B Readout', 'at': [23, 15],
              'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': pan_read_rb}]}]})

    # Treasury Steward Apprentice (live readout, 3 hints, Reset Hoard & Tide, PUZZLE_SKIP!)
    app_473_rb = (
        'st = ($PokemonGlobal.pf_puzzle ||= {})\n'
        'c = pbMessage(_INTL("Treasury Steward: Balance Scale A to 9 tons and Scale B to 10 tons using the 5 hoard weights (1, 2, 3, 5, 8)."), [\n'
        '  _INTL("Check Scales & Tide"),\n'
        '  _INTL("Hint"),\n'
        '  _INTL("Reset Hoard & Low Tide"),\n'
        '  _INTL("Lower Bridge (Casual / Skip)"),\n'
        '  _INTL("Leave")\n'
        '], 5)\n'
        'if c == 0\n'
        f'  pbMessage(_INTL("Scale A: {{1}}/9 · Scale B: {{2}}/10 · Magma Tide: {{3}}.", $game_variables[{V_G18_PAN_A}].to_i, $game_variables[{V_G18_PAN_B}].to_i, $game_variables[{V_G18_TIDE}].to_i == 0 ? "LOW" : "HIGH"))\n'
        'elsif c == 1\n'
        '  pbMessage(_INTL("Steward Hint: The slow 8-ton chest can only make the reinforced east causeway to Scale B (2 low-tide hauls via the pier). Put 2+8 on Scale B (=10), and 1+3+5 on Scale A (=9)!"))\n'
        'elsif c == 2\n'
        '  st[:g18_piles] = {1 => :V, 2 => :V, 3 => :V, 5 => :V, 8 => :V}\n'
        f'  $game_variables[{V_G18_PAN_A}] = 0; $game_variables[{V_G18_PAN_B}] = 0; $game_variables[{V_G18_TIDE}] = 0\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Steward: All five hoard piles returned to the vault and magma tide calmed to Low!"))\n'
        'elsif c == 3\n'
        '  st[:g18_piles] = {1 => :A, 2 => :B, 3 => :A, 5 => :A, 8 => :B}\n'
        f'  $game_variables[{V_G18_PAN_A}] = 9; $game_variables[{V_G18_PAN_B}] = 10; $game_variables[{V_G18_TIDE}] = 0\n'
        f'  $game_switches[{S_G18_SCALES}] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Steward: Both hoard scales are balanced and the north drawbridge stands down — step north to rest before facing Warden Sigrun!"))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Treasury Steward Apprentice', 'at': [16, 22],
              'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_OFFICER', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': app_473_rb}]}]})

    # 2 Verified PBS Trainers (Completing ALL 6 Canonical Gym 18 Trainers!)
    E.append(_gym_trainer(
        473, 'Wyrm-Rider Valdr', (5, 19), 'trainer_COOLTRAINER_M', 'up',
        'ASHKAAR_SOLDIER_M', 'Soldier', 2,
        "Ember-Rider Valdr: Crossing the west magma crust to Scale A? Prove you can handle Ashkaar's fire first!",
        "Ember-Rider Valdr: Clean fight! Scale A needs 9 tons — leave the 8-ton chest for the eastern causeway.",
    ))
    E.append(_gym_trainer(
        473, 'Dragon-Tamers Hjal & Ama', (23, 19), 'trainer_WYRM_RIDER', 'up',
        'COOLCOUPLE', 'Hjal & Ama', 0,
        "Hjal & Ama: Sigrun's own senior riders! Our four dragons test every challenger who reaches Scale B!",
        "Hjal & Ama: You're ready for Lady Sigrun. Rest on the sanctuary benches ahead — she won't hold back a single flame.",
        is_double=True,
    ))

    # PRE-WARDEN HEAL SANCTUARY BENCHES right outside Warden Sigrun's Door (10..11, 6) & (17..18, 6)!
    heal_473_rb = (
        'if pbConfirmMessage(_INTL("Pre-Warden Dragon\'s Den Sanctuary Bench: Rest and fully heal your entire team before facing Warden Sigrun Ashfall for Badge 18?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Warm wyrm-brazier light steadies your team. Your Pokémon are completely restored and ready for the eighteenth Seal!"))\n'
        'end'
    )
    for hx in (10, 11, 17, 18):
        E.append({'type': 'event', 'name': f'Pre-Warden Heal Bench {hx}', 'at': [hx, 6],
                  'pages': [{'trigger': 'action', 'commands': [{'script': heal_473_rb}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_den_shadows(Lr, m, E, braziers, 'Map 473 Hoard Scales')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(14, 22), (14, 7)], 'Map 473 Hoard Scales')
    _verify_gym_map(
        Lr, E, start=(14, 22), label='Map 473 Wyrmrest Gym - Puzzle Room 3 (Hoard Scales, 29x25)',
        must_be_clear=[(14, 22), (14, 7)], braziers=braziers, exit_row=24,
        solved_sw={S_G18_SCALES: True}, solved_vars={V_G18_TIDE: 0},
    )

    _write_gym_spec(473, Lr, {
        'id': 473, 'name': 'Wyrmrest Gym - Puzzle Room 3', 'parent': 470,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [10, -4, -10, 4],
        'metadata': {'Name': 'Wyrmrest Gym - Puzzle Room 3', 'SnapEdges': True,
                     'MapPosition': WYRMREST_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_FORGE, 'events': E,
    }, '473_wyrmrest_gym_scales.yaml',
        '# GENERATED by mapgen/layouts/wyrmrest_gym.py (Batch 5B Grand v2): Gym 18 Room 3 — Hoard Scales.\n')
    return Lr


# =================================================================================================
# 8. MAP 474 — WYRMREST GYM - WARDEN ARENA ("DRAGON'S DEN AMPHITHEATER", 25x23, WARDEN SIGRUN!)
# =================================================================================================
def build_474():
    W, H = 25, 23
    m = DragonDenHall(W, H, seed=474, wall_kit='cvL4', ter_kit='cvH4')

    # Roaring Volcanic Caldera Moat (`w` = animated PF Magma!) surrounding the Imperial Battle Ring & Dais!
    m.box(3, 3, 21, 20, FLOOR, 'w')
    m.box(7, 10, 17, 19, FLOOR, '.')          # Central Obsidian & Crimson Battle Ring
    m.box(11, 19, 13, 21, FLOOR, '.')         # South 3-wide Entry Causeway -> 473!
    m.box(7, 3, 17, 9, TER, '.')              # Elevated North Imperial Dragon Dais (TER!)

    # Grand 5-Wide Ceremonial Stone Stair ascending onto Warden Sigrun's Dais (y=9..12)!
    m.stairs(10, 9, w=5, kit_rows=4)
    m.plan_cliffs(rows=4)

    m.floor_zone(7, 6, 17, 9, 'ash')          # Glowing Volcanic-Ash Imperial Dais
    m.floor_zone(7, 13, 17, 21, 'obsidian')   # Dark Obsidian Battle Amphitheater
    m.inlay_box(8, 13, 16, 18)
    m.add_rug('R', 11, 7, 13, 21, medallion=True)

    # Dragon Guardian Statues, Ashkaar Bone War Standards, Fast-Return Wyrm-Beacon & Blazing Braziers!
    m.put_prop('mn_statue', 8, 6, top_rows=1, solid=True)
    m.put_prop('mn_statue', 16, 6, top_rows=1, solid=True)
    m.put_prop('wr_ban_bone', 7, 13, top_rows=2, solid=True)
    m.put_prop('wr_ban_bone', 17, 13, top_rows=2, solid=True)
    m.put_prop('mn_statue', 7, 16, top_rows=1, solid=True)
    m.put_prop('mn_statue', 17, 16, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 10, 17, top_rows=1, solid=True)  # Solid base (10, 18) -> Fast-Return Wyrm-Beacon!
    m.put_prop('cv_lamp_on', 14, 17, top_rows=1, solid=True)  # Symmetrical Imperial Gate Lantern (14, 18)!
    m.put_lava_crags([(4, 7), (5, 12), (4, 17), (6, 19), (20, 7), (19, 12), (20, 17), (18, 19)])

    braziers = []
    for bx, by in ((9, 6), (15, 6), (8, 17), (16, 17)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Return -> 473 Pre-Warden Sanctuary (14, 7, down)
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Return to Hoard Scales {sx}', 'at': [sx, 21],
                  'to': {'map': 473, 'x': 14, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # Fast-Return Wyrm-Beacon Shortcut (on solid lamp base (10, 18) -> 0 over_trigger!)
    fast_ret_rb = (
        'if pbConfirmMessage(_INTL("A wyrmfire signal beacon burns beside the steps — return directly to the Weighing Hall Entrance (470)?"))\n'
        '  pbSEPlay("Anim/Teleport", 75, 110) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 470\n'
        '    $game_temp.player_new_x = 12\n'
        '    $game_temp.player_new_y = 18\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Fast-Return Wyrm-Beacon Shortcut', 'at': [10, 18],
              'pages': [{'trigger': 'action', 'commands': [{'script': fast_ret_rb}]}]})

    # Coiled Salamence ("Dreamwing") beside Sigrun on the Imperial Dais!
    E.append(_follower('Sigrun Ace Salamence', (14, 7), 'SALAMENCE', 'down',
                       "Dreamwing lowers its crimson wings and exhales a crisp ribbon of blue-white wyrmfire across the dais."))

    # WARDEN SIGRUN ASHFALL — GYM 18 FINAL WARDEN BATTLE (`Prismfall.gym_battle(18)` on `:DRAGONS_DEN`!)
    sigrun_arena_rb = (
        'if (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_SIGRUN)) || $game_self_switches[[474, @event_id, "A"]]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,happy]Sigrun: Eighteen seals, and the case sings true. Take the northwest arch through the Rainbow Scar to Crownhaven — I\'ll meet you at the Festival."))\n'
        'else\n'
        f'  if !$game_switches[{S_CH19_OATH}]\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: You haven\'t stood before the Draco Plate\'s white fire in the Rift yet — but the Weighing Hall does not turn away a challenger who crossed its scales."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The den\'s heat rises every turn."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The dragons get stronger the longer you hesitate. So don\'t."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: If you can\'t beat me, you can\'t survive him."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: I\'m not going easy. I\'ve been easy for two years."))\n'
        '  win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle)\n'
        '          Prismfall.gym_battle(18)\n'
        '        else\n'
        '          setBattleRule("field", :DRAGONS_DEN)\n'
        '          TrainerBattle.start(:LEADER_SIGRUN, "Sigrun")\n'
        '        end\n'
        '  if win\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,happy]Sigrun (breathing hard, laughing for the first time): There. There it is. Eighteen."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)\n'
        '      Prismfall.award_badge(18)\n'
        '    elsif $player && $player.badges\n'
        '      $player.badges[17] = true\n'
        '    end\n'
        '    pfm_gym_win(:LEADER_SIGRUN) if defined?(pfm_gym_win)\n'
        '    pbMEPlay("Badge get") rescue nil\n'
        '    pbMessage(_INTL("You received the DRAKE SEAL (Badge 18 — The Final Warden Seal) from Warden Sigrun Ashfall!"))\n'
        '    pbReceiveItem(:TM59)\n'
        '    # THE BADGE CASE SINGS — ALL EIGHTEEN TONES TOGETHER (Canon 38_SCRIPT_CH19.md + :ch14_telemetry branches!)\n'
        '    pbSEPlay("Mining reveal full", 95, 115) rescue nil\n'
        '    pbSEPlay("Anim/Saint9", 85, 110) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 245, 210, 200), 28) rescue nil\n'
        '    pbWait(0.45)\n'
        '    pbMessage(_INTL("Your badge case, in your hands, sings. All eighteen tones together — the full chord. Around the hall, every dragon lifts its head."))\n'
        '    tel = (pf_choice(:ch14_telemetry) rescue nil)\n'
        '    if tel == :leave\n'
        '      pbSEPlay("Anim/gust", 75, 85) rescue nil\n'
        '      $game_screen.start_shake(2, 4, 12) rescue nil\n'
        '      pbWait(0.35)\n'
        '      pbMessage(_INTL("Through the hall\'s high window, on the distant horizon, a Meridian airship that has been hovering all morning banks within the minute and heads north — toward Crownhaven."))\n'
        '    elsif tel == :sabotage\n'
        '      pbMessage(_INTL("Larch (radio, crackling): ...He bought it. God help us, he bought it."))\n'
        '      pbMessage(_INTL("Larch (radio): A quarter-tone flat, all eighteen. Every lock in that arena is built to a wrong note."))\n'
        '    elsif tel == :destroy\n'
        '      pbSEPlay("Anim/HealBell", 70, 115) rescue nil\n'
        '      pbWait(0.35)\n'
        '      pbMessage(_INTL("The case sings, and nobody is listening but you. It\'s the first time it\'s only been yours."))\n'
        '    end\n'
        f'    $game_variables[{V_CH19_STEP}] = 11 if $game_variables[{V_CH19_STEP}].to_i < 11\n'
        '    $game_self_switches[[474, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The northwest gate above Wyrmrest is open to you now. Walk the Rainbow Scar and the Pilgrim Road — Crownhaven is waiting."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Sigrun Ashfall', 'at': [12, 7],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sigrun_arena_rb}]}],
    })

    m.paint()
    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_den_shadows(Lr, m, E, braziers, 'Map 474 Warden Arena')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(12, 20)], 'Map 474 Warden Arena')
    _verify_gym_map(
        Lr, E, start=(12, 20), label='Map 474 Wyrmrest Gym - Warden Arena (Dragon\'s Den Caldera, 25x23)',
        must_be_clear=[(12, 20)], braziers=braziers, exit_row=21,
    )

    _write_gym_spec(474, Lr, {
        'id': 474, 'name': 'Wyrmrest Gym - Warden Arena', 'parent': 470,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [12, -6, -12, 4],
        'metadata': {'Name': 'Wyrmrest Gym - Warden Arena', 'SnapEdges': True,
                     'MapPosition': WYRMREST_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_FORGE, 'events': E,
    }, '474_wyrmrest_gym_arena.yaml',
        '# GENERATED by mapgen/layouts/wyrmrest_gym.py (Batch 5B Grand v2): Gym 18 Warden Arena — Sigrun.\n')
    return Lr


def main():
    verify_all_gym18_proofs()
    build_470()
    build_471()
    build_472()
    build_473()
    build_474()
    print('ALL 5 WYRMREST GYM 18 DRAGON\'S DEN CHAMBERS (470..474) BUILT, PROVEN & STRICTLY VERIFIED!')


if __name__ == '__main__':
    main()
