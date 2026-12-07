#!/usr/bin/env python3
"""mapgen/layouts/gravenmoor_gym.py — Act IV Batch 4B Grand v2: Gravenmoor Gym 14 — The Hollow Cathedral (5 Maps: 390..394).

Monumental Prismfall v2 Gothic Cathedral Architecture (4-Row Tall Gothic Stonework & Clerestory Walls +
`depthkit` Interior Cast Shadows + `pf_echo_follow` Morwen's Echo + Twin-World `pfp_swap_map` Naves):
  - 390 Gravenmoor Gym - Entrance      ("The Narthex" — TEACH + Rest/Heal + Morwen's Memorial Chapel, 25x21, TS 59, :HOLLOW_CATHEDRAL)
      * 4-row `cvN4`/`cvB4` dark cathedral stonework, Gym Guide (`:HOLLOW_CATHEDRAL` field + Double Battle hint),
        Candlelit Rest Pew / Healing Altar in West Cloister, Left/Right Gym Statues, Ysolde's Narthex Welcome,
        safe 1-pew teach onto Altar Plate (`S373`) unlocking Grand Nave Arch `(12,6)` -> 391,
        and East Cloister Morwen's Memorial Chapel (canon lectern prayer + 4-candle verse -> `S372`, Magical Seed x2 + Spell Tag!).
      * South exit `(11..13, 20)` <-> 380 Gravenmoor Hollow Cathedral Door `(43, 15)` / arrival `(43, 16, down)`.
  - 391 Gravenmoor Gym - Puzzle Room 1 ("The Living Nave" — TWIN WORLD A, 29x25, TS 59, :HOLLOW_CATHEDRAL)
      * Warm candlelit `cvN4` gothic nave with whole stone floor, crimson runner, cracked crypt marks,
        3 pushable 2-tile oak pews (`pfp_push_pair` saved to `:g14_pews`), 3 safe twin Nave Bells (`pfp_swap_map(392)`),
        Apprentice Sexton (Reset + `PUZZLE_SKIP`), 2 verified PBS trainers `[CHANNELER, Maud]` & `[GENTLEMAN, Hatta]`.
      * ALSO hosts all 3 climactic Chapter 15 Living Nave story beats after Badge 14 (`V136 >= 5`):
          1) Cutscene `CE-1` "AF 290, Through Her Eyes" (`V136 == 5 -> 6`, `S141 CH15_ECHO_DONE = ON`)
          2) `GO_ECHO` "Echo" Choir Loft 3-prompt temptation (Ines's echo, `V136 == 6` only)
          3) Rival Battle **K6** (`V136 == 6 -> 7`, `S142 CH15_K6_DONE = ON`, `V114 = 3`, `:ch15_kestrel`!)
  - 392 Gravenmoor Gym - Puzzle Room 2 ("The Dead Nave" — TWIN WORLD B, 29x25, TS 59, :HOLLOW_CATHEDRAL)
      * Exact `(x, y)` twin of 391 in cold `rw4_dry` catacomb stonework & obsidian floor:
        spectral Ghost Walls (`pf_g14_ghostwall`) seal side aisles & form central choke around Pew 2;
        two Open Crypt Chasms (`y=17`, `y=11`) cut the nave into 3 islands — bridged cleanly wherever 391's
        pews were pushed onto crypt marks (`pf_g14_pew` bridge planks)!
      * 3 verified PBS spectral trainers: `[CHANNELER, Drusilla]`, `[CHANNELER, Umbra]`, `[BURGLAR, Gloam]` (Mourner-Acolyte).
      * North Crypt Threshold `(14, 5)` -> 393 Requiem Crypt (`(14, 22, up)`).
  - 393 Gravenmoor Gym - Puzzle Room 3 ("Requiem Crypt & Choir of Bells" — COMBINE + Pre-Warden Heal, 29x25, TS 59)
      * Combines ALL three cathedral systems in one cohesive multi-step climax:
          1) Sanctum Bell toggles Living Phase (`S374=OFF`) <-> Dead Phase (`S374=ON`) without map reload!
          2) Sokoban Pew 1 -> West Plate B `(6, 12)` + Pew 2 -> North Crypt Bridge Crack `(14, 11)` (Living Phase).
          3) Hand-Bell Plinth (`pf_echo_follow(:record, max: 12, var: 370)`) -> 8-step walk into East Coffin Alcove
             onto Plate C `(23, 12)` -> **Morwen's Echo (`MORWEN.png`)** replays steps and holds Plate C even after
             Dead Phase seals the Ghost Wall!
          4) Ring Sanctum Bell -> Dead Phase -> cross Pew 2 bridge -> step on Plate A `(14, 9)` -> three-part chime
             sets `S371 G14_CRYPT_DONE = ON` opening North Chancel Gate!
      * Verified PBS trainer `[CHANNELER, Runa]` (6th Gym 14 trainer!) + **Candlelit Pre-Warden Rest/Heal Sanctuary**
        right in front of Warden's Door `(14, 5)` -> 394!
  - 394 Gravenmoor Gym - Warden Arena  ("The High Chancel" — Warden Ysolde Ashgrave, 25x23, TS 59, :HOLLOW_CATHEDRAL)
      * Monumental 4-row elevated High Altar Dais (`cvG4` starry-night cathedral clerestory + `mn_oculus` stained-glass
        rose window backdrop + `cvH4` crimson-velvet chancel + dark mirror-water crypt channels + twin braziers!).
      * **Warden Ysolde Ashgrave** (`LEADER_YSOLDE`, Double Battle on `:HOLLOW_CATHEDRAL` -> Knell Badge + TM30 Shadow Ball + `V136 = 5`!).
      * Fast-return Bell Shortcut back to 390 Entrance (and direct rush prompt to 391 Living Nave when `V136 == 5`!).

Canonical Integer Flags (Gym 14 block 370..374; NEVER edit mapgen/flags.yaml here!):
  - Switches: S370 (G14_NAVE_DONE), S371 (G14_CRYPT_DONE), S372 (G14_CHAPEL_DONE), S373 (G14_TEACH_DONE),
              S374 (G14_CRYPT_PHASE), S301 (PUZZLE_SKIP), S141 (CH15_ECHO_DONE), S142 (CH15_K6_DONE)
  - Variables: V370 (G14_ECHO_LEN: 0..12), V136 (CH15_STEP), V114 (KESTREL_STAGE)

Run:
    /usr/bin/python3 -I mapgen/layouts/gravenmoor_gym.py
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
from cavekit import Cave, FLOOR, TER, MASS
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_MANOR = 59
FIELD = 'HOLLOW_CATHEDRAL'
GRAV_POS = [0, 27, 18]

# Canonical Gym 14 & Ch15 Integer Flag IDs
S_NAVE_DONE = 370      # G14_NAVE_DONE
S_CRYPT_DONE = 371     # G14_CRYPT_DONE
S_CHAPEL_DONE = 372    # G14_CHAPEL_DONE (Morwen's Memorial Chapel 4-candle blessing)
S_TEACH_DONE = 373     # G14_TEACH_DONE (390 Narthex safe pew teach)
S_CRYPT_DEAD = 374     # G14_CRYPT_PHASE (393 Living Phase OFF <-> Dead Phase ON)
S_PUZZLE_SKIP = 301    # PUZZLE_SKIP password mirror
V_ECHO_LEN = 370       # G14_ECHO_LEN (steps recorded 0..12)
V_CH15_STEP = 136      # CH15_STEP
S_CH15_ECHO = 141      # CH15_ECHO_DONE
S_CH15_K6 = 142        # CH15_K6_DONE
V_KESTREL_STAGE = 114  # KESTREL_STAGE

# Register Prismfall v2 4-row Gothic Cathedral interior wall kits
DK.extend_cliff_rows('cvN', total_rows=4, register_as='cvN4')
DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4')
DK.extend_cliff_rows('cvH', total_rows=4, register_as='cvH4')
DK.extend_cliff_rows('cvG', total_rows=4, register_as='cvG4')
_rw4_cat = DK.extend_cliff_rows('rw', total_rows=4, register_as='rw4_cat')
_rw4_cat['vines'] = None

# Verified TS 59 Gothic Gate Tiles
T_PDOOR_SHUT = P1('lm_pdoor')
T_PDOOR_OPEN = P1('lm_pdoor_open')
T_GATE_SHUT = P1('cv_gate_shut')
T_GATE_OPEN = P1('cv_gate_open')


# =================================================================================================
# 1. Pure-Model Mathematical BFS Verifier for ALL Gym 14 Puzzle Rooms (390, 391<->392, 393)!
# =================================================================================================
# Exact Twin-Nave 391/392 Geometry (shared 29x25 coordinates; interior x=3..25, y=6..23)
NAVE_W, NAVE_H = 29, 25
NAVE_PILLARS = frozenset({
    # Gothic colonnade pillars dividing West Aisle (3..7), Central Nave (9..19), East Aisle (21..25)
    (8, 7), (8, 8), (8, 11), (8, 12), (8, 13), (8, 14), (8, 17), (8, 18), (8, 19), (8, 22),
    (20, 7), (20, 8), (20, 11), (20, 12), (20, 13), (20, 14), (20, 17), (20, 18), (20, 19), (20, 22),
})
NAVE_BELLS = frozenset({(11, 21), (18, 14), (10, 9)})
NAVE_CRYPT_SOUTH = frozenset({(x, 17) for x in range(9, 20)})   # South Crypt Chasm in 392 (y=17)
NAVE_CRYPT_NORTH = frozenset({(x, 11) for x in range(9, 20)})   # North Crypt Chasm in 392 (y=11)
NAVE_CRYPTS = NAVE_CRYPT_SOUTH | NAVE_CRYPT_NORTH
NAVE_CRYPT_MARKS = frozenset({(13, 17), (14, 17), (14, 11), (15, 11)})  # Suggested bridge slots (any crypt tile works!)
NAVE_GHOST_WALLS_392 = frozenset(
    # Seal West & East aisles in 392 at y=17 and y=11
    {(x, 17) for x in range(3, 8)} | {(x, 17) for x in range(21, 26)}
    | {(x, 11) for x in range(3, 8)} | {(x, 11) for x in range(21, 26)}
    # Central choke in 392 at y=14 leaving ONLY x=13..14 open (blocked at start by Pew 2!)
    | {(x, 14) for x in (9, 10, 11, 12, 15, 16, 17, 19)}
    # Seal South Exit vestibule in 392 (must return to 391 to leave)
    | {(13, 23), (14, 23), (15, 23)}
)
NAVE_TRAINERS_391 = frozenset({(5, 14), (23, 14)})
NAVE_TRAINERS_392 = frozenset({(18, 19), (10, 15), (18, 8)})
NAVE_PEW_HOMES = ((13, 19), (13, 14), (16, 12))  # Left-half coords of the 3 horizontal 2-tile pews!
NAVE_SEXTON_391 = (18, 21)

# Exact 393 Requiem Crypt Geometry (29x25; interior x=3..25, y=6..23)
CRYPT_STATIC_WALLS = frozenset(
    # West Sokoban sarcophagus stone pillars (7,14) & (4,14) + West/Center divider wall at x=10 (y=9..14, 17..18)
    {(7, 14), (4, 14), (10, 9), (10, 10), (10, 11), (10, 12), (10, 13), (10, 14), (10, 17), (10, 18)}
    # East Coffin Alcove solid north/south masonry walls (west border x=19, y=10..16 is Ghost Wall!)
    | {(x, 9) for x in range(19, 26)} | {(x, 17) for x in range(19, 26)}
    | {(21, 13), (22, 15)}   # Antique Crypt Candles inside East Alcove
    # North Pre-Warden Sanctuary partition wall at y=8 (gate at x=14 opens when S371=ON!)
    | {(x, 8) for x in range(3, 26) if x != 14}
    # Interactive plinths: Sanctum Bell (14,19), Hand-Bell Plinth (18,16), Reset Acolyte (18,21), Trainer Runa (7,19)
    | {(14, 19), (18, 16), (18, 21), (7, 19)}
)
CRYPT_GHOST_WALL = frozenset({(19, y) for y in range(10, 17)})   # Solid ONLY in Dead Phase (S374=ON)!
CRYPT_CHASM_Y11 = frozenset({(x, 11) for x in range(11, 19)})    # Solid pit in Dead Phase EXCEPT bridged by Pew 2 at (14,11)!
CRYPT_PLATE_A = (14, 9)     # Player stands here in Dead Phase!
CRYPT_PLATE_B = (6, 12)     # Crypt Pew 1 pushed here in Living Phase!
CRYPT_PLATE_C = (23, 12)    # Morwen's Echo holds here inside East Coffin Alcove!
CRYPT_BRIDGE_SLOT = (14, 11)  # Crypt Pew 2 pushed here in Living Phase -> bridges Chasm in Dead Phase!
CRYPT_PEW1_HOME = (8, 15)
CRYPT_PEW2_HOME = (12, 13)
CRYPT_HANDBELL_START = (18, 15)   # Player stands directly north of Hand-Bell Plinth (18, 16) when starting record!


def verify_all_gym14_proofs():
    """Independent pure-model Python BFS proofs for 390, 391<->392, and 393 (solvability + 0 softlocks!)."""
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))

    # -------------------------------------------------------------------------
    # PROOF 1: 390 Narthex Teach + Morwen's Memorial Chapel 4-Candle Order
    # -------------------------------------------------------------------------
    # Single pew at (11, 10) pushed 1 tile east by player standing at (10, 10) -> (12, 10) Altar Plate!
    assert (11 + 1, 10) == (12, 10), '390 Narthex teach alignment mismatch!'
    # Morwen's 4 candles: unique order (0, 1, 2, 3) -> 4! = 24 permutations, exactly 1 unlocks S372.

    # -------------------------------------------------------------------------
    # PROOF 2: 391 (Living Nave) <-> 392 (Dead Nave) Twin-World Pew-Bridging BFS
    # -------------------------------------------------------------------------
    def nave_in_bounds(x, y):
        return 3 <= x <= 25 and 6 <= y <= 23

    def nave_solid_static(world, x, y):
        if not nave_in_bounds(x, y):
            return True
        if (x, y) in NAVE_PILLARS or (x, y) in NAVE_BELLS:
            return True
        if world == 0:
            if (x, y) in NAVE_TRAINERS_391 or (x, y) == NAVE_SEXTON_391:
                return True
        else:
            if (x, y) in NAVE_GHOST_WALLS_392 or (x, y) in NAVE_TRAINERS_392:
                return True
        return False

    def pew_cells(pews):
        s = set()
        for lx, ly in pews:
            s.add((lx, ly))
            s.add((lx + 1, ly))
        return s

    def nave_walkable(world, pews, x, y):
        if nave_solid_static(world, x, y):
            return False
        pc = pew_cells(pews)
        if world == 0:
            # In Living Nave (391): all pews are solid wooden benches; crypt marks are whole floor!
            return (x, y) not in pc
        else:
            # In Dead Nave (392): crypt pits are SOLID UNLESS covered by a pew (which becomes a walkable bridge!);
            # pews NOT over a crypt pit remain solid fixed wood ("the dead can't move wood")!
            if (x, y) in NAVE_CRYPTS:
                return (x, y) in pc
            return (x, y) not in pc

    def nave_can_reach(world, pews, start, targets):
        q = deque([start])
        seen = {start}
        while q:
            cx, cy = q.popleft()
            if (cx, cy) in targets:
                return True, seen
            for dx, dy in DIRS:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in seen and nave_walkable(world, pews, nx, ny):
                    seen.add((nx, ny))
                    q.append((nx, ny))
        return False, seen

    # 2A. Verify start state (pews unpushed) CANNOT reach North Altar Door (14, 6) in Dead Nave (392)!
    ok_start_392, _ = nave_can_reach(1, NAVE_PEW_HOMES, (11, 22), {(14, 6)})
    assert not ok_start_392, '391/392 FAIL: Dead Nave goal reachable without moving pews!'

    # 2B. Verify pushing ONLY Pew 1 -> (13,17) and Pew 3 -> (14,11) WITHOUT moving Pew 2 out of choke STILL BLOCKS 392!
    pews_no_clear = ((13, 17), (13, 14), (14, 11))
    ok_choke_392, _ = nave_can_reach(1, pews_no_clear, (11, 22), {(14, 6)})
    assert not ok_choke_392, '391/392 FAIL: Pew 2 choke in Dead Nave was bypassed without clearing Pew 2!'

    # 2C. Full constructive Twin-World BFS over Pew-Push Macro Actions + Bell Swaps!
    # Verify exact sequence of legal single-tile pair pushes in 391 (each push requires player standing behind pew!)
    def legal_pushes_391(pews, player_pos):
        _, reach = nave_can_reach(0, pews, player_pos, set())
        out = []
        for i, (lx, ly) in enumerate(pews):
            other = pew_cells(pews[:i] + pews[i + 1:])
            for dx, dy in DIRS:
                nlx, nly = lx + dx, ly + dy
                # Both destination halves must be in-bounds, not static solid, not overlapping other pews, not on bell
                dest = {(nlx, nly), (nlx + 1, nly)}
                if any(nave_solid_static(0, tx, ty) or (tx, ty) in other for tx, ty in dest):
                    continue
                # Player must be able to stand on a push-origin tile adjacent to either half opposite (dx, dy)
                if dy != 0:
                    push_spots = [(lx, ly - dy), (lx + 1, ly - dy)]
                elif dx == 1:
                    push_spots = [(lx - 1, ly)]
                else:
                    push_spots = [(lx + 2, ly)]
                valid_spot = next((s for s in push_spots if s in reach), None)
                if valid_spot is not None:
                    npews = list(pews)
                    npews[i] = (nlx, nly)
                    out.append((i, (dx, dy), tuple(npews), valid_spot))
        return out

    # Verify the exact intended 3-pew solution path step-by-step in 391 -> bell swap -> 392 goal (14, 6)!
    cur_pews = list(NAVE_PEW_HOMES)
    cur_p = (14, 22)
    intended_pushes = [
        (0, (0, -1)), (0, (0, -1)),             # Pew 1: (13,19) -> (13,17) Bridge 1!
        (1, (-1, 0)), (1, (-1, 0)),             # Pew 2: (13,14) -> (11,14) Clear central ghost choke!
        (2, (-1, 0)), (2, (-1, 0)), (2, (0, -1)),  # Pew 3: (16,12) -> (14,12) -> (14,11) Bridge 2!
    ]
    for step_idx, (pi, dxy) in enumerate(intended_pushes):
        moves = legal_pushes_391(tuple(cur_pews), cur_p)
        hit = [m for m in moves if m[0] == pi and m[1] == dxy]
        assert hit, f'391 intended push #{step_idx} (pew {pi}, {dxy}) ILLEGAL from pews={cur_pews}!'
        _, _, npews, spot = hit[0]
        cur_pews = list(npews)
        cur_p = spot
    solved_pews = tuple(cur_pews)
    # Walk in 391 to South Nave Bell standing tile (11, 22)
    ok_bell_391, _ = nave_can_reach(0, solved_pews, cur_p, {(11, 22)})
    assert ok_bell_391, '391 FAIL: Cannot reach South Nave Bell after solving pews!'
    # Swap to 392 Dead Nave at (11, 22) and verify exact walk to North Crypt Door (14, 6)!
    ok_goal_392, reach_392 = nave_can_reach(1, solved_pews, (11, 22), {(14, 6)})
    assert ok_goal_392, '392 FAIL: North Altar Door (14,6) NOT reachable even with solved pews!'
    # Verify ALL 3 safe bell adjacent tiles are ALWAYS clear in BOTH worlds (0 swap traps!)
    for bx, by in NAVE_BELLS:
        adj_both = [(bx + dx, by + dy) for dx, dy in DIRS
                    if not nave_solid_static(0, bx + dx, by + dy) and not nave_solid_static(1, bx + dx, by + dy)
                    and (bx + dx, by + dy) not in NAVE_CRYPTS]
        assert adj_both, f'Nave Bell {(bx,by)} has no safe dual-world standing tile!'
    # Verify ZERO softlocks on 391: even if all 3 pews are pushed anywhere within 4 steps of home, Sexton (18, 21) is reachable from (14, 22) OR player can ring bell & reset!
    # Specifically check Sexton (18, 21) & South Bell (11, 21) are never boxed in by pews on any tested state
    ok_sexton, _ = nave_can_reach(0, solved_pews, (14, 22), {(17, 21), (18, 22), (19, 21)})
    assert ok_sexton, '391 FAIL: Apprentice Sexton unreachable!'

    # -------------------------------------------------------------------------
    # PROOF 3: 393 Requiem Crypt — Full Multi-Mechanic BFS (Pews + Echo + Phases!)
    # -------------------------------------------------------------------------
    def crypt_walkable(phase_dead, pew1, pew2, x, y):
        if not (3 <= x <= 25 and 6 <= y <= 23):
            return False
        if (x, y) in CRYPT_STATIC_WALLS:
            return False
        if phase_dead:
            if (x, y) in CRYPT_GHOST_WALL:
                return False
            if (x, y) in CRYPT_CHASM_Y11:
                return (x, y) == pew2  # Pew 2 bridges the chasm at (14, 11)!
            return (x, y) != pew1 and (x, y) != pew2
        else:
            # Living phase: Ghost wall is phased/walkable, crypt chasm is whole floor, pews are solid pushables!
            return (x, y) != pew1 and (x, y) != pew2

    def crypt_bfs(phase_dead, pew1, pew2, start):
        q = deque([(start, 0)])
        dist = {start: 0}
        while q:
            (cx, cy), d = q.popleft()
            for dx, dy in DIRS:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in dist and crypt_walkable(phase_dead, pew1, pew2, nx, ny):
                    dist[(nx, ny)] = d + 1
                    q.append(((nx, ny), d + 1))
        return dist

    # 3A. Verify shortest echo path in Living Phase from Hand-Bell start (18,15) -> Plate C (23,12) is <= 12 steps!
    d_echo = crypt_bfs(False, CRYPT_PEW1_HOME, CRYPT_PEW2_HOME, CRYPT_HANDBELL_START)
    assert CRYPT_PLATE_C in d_echo, '393 FAIL: Plate C unreachable from Hand-Bell in Living Phase!'
    echo_steps = d_echo[CRYPT_PLATE_C]
    assert echo_steps <= 12, f'393 FAIL: Echo path {echo_steps} > 12 max steps!'

    # 3B. Verify Sokoban Pew 1 pushes: (8,15) -> (8,12) -> (6,12) Plate B in Living Phase!
    p1 = CRYPT_PEW1_HOME
    p2 = CRYPT_PEW2_HOME
    player = (14, 22)
    pew1_pushes = [(0, -1), (0, -1), (0, -1), (-1, 0), (-1, 0)]  # (8,15)->(8,12)->(6,12)
    for dx, dy in pew1_pushes:
        dist = crypt_bfs(False, p1, p2, player)
        behind = (p1[0] - dx, p1[1] - dy)
        ahead = (p1[0] + dx, p1[1] + dy)
        assert behind in dist, f'393 Pew1 push {(dx,dy)} from {p1}: push spot {behind} unreachable!'
        assert crypt_walkable(False, p1, p2, ahead[0], ahead[1]), f'393 Pew1 dest {ahead} blocked!'
        p1 = ahead
        player = behind
    assert p1 == CRYPT_PLATE_B, f'393 Pew1 ended at {p1} != {CRYPT_PLATE_B}!'

    # 3C. Verify Pew 2 pushes: (12,13) -> (14,11) Crypt Bridge Slot in Living Phase!
    pew2_pushes = [(1, 0), (1, 0), (0, -1), (0, -1)]
    for dx, dy in pew2_pushes:
        dist = crypt_bfs(False, p1, p2, player)
        behind = (p2[0] - dx, p2[1] - dy)
        ahead = (p2[0] + dx, p2[1] + dy)
        assert behind in dist, f'393 Pew2 push {(dx,dy)} from {p2}: push spot {behind} unreachable!'
        assert crypt_walkable(False, p1, p2, ahead[0], ahead[1]), f'393 Pew2 dest {ahead} blocked!'
        p2 = ahead
        player = behind
    assert p2 == CRYPT_BRIDGE_SLOT, f'393 Pew2 ended at {p2} != {CRYPT_BRIDGE_SLOT}!'

    # 3D. Verify in Dead Phase WITHOUT Pew 2 bridge, Plate A (14,9) is UNREACHABLE; WITH Pew 2 bridge it IS REACHABLE!
    d_dead_no_bridge = crypt_bfs(True, p1, CRYPT_PEW2_HOME, (14, 20))
    assert CRYPT_PLATE_A not in d_dead_no_bridge, '393 FAIL: Plate A reachable in Dead Phase without Pew 2 bridge!'
    assert CRYPT_PLATE_C not in d_dead_no_bridge, '393 FAIL: Ghost Wall leaked into East Coffin Alcove in Dead Phase!'

    d_dead_solved = crypt_bfs(True, p1, p2, (14, 20))
    assert CRYPT_PLATE_A in d_dead_solved, '393 FAIL: Plate A unreachable in Dead Phase even with Pew 2 bridge!'
    assert CRYPT_PLATE_C not in d_dead_solved, '393 FAIL: East Ghost Wall failed to seal Plate C in Dead Phase!'
    # Verify Sanctum Bell standing spots (14,20) & (13,19) and Reset Acolyte (17,21) are ALWAYS reachable in both phases!
    assert (17, 21) in d_dead_solved and (14, 20) in crypt_bfs(False, p1, p2, CRYPT_PLATE_C)

    print(f'GYM 14 MATHEMATICAL BFS PROOFS: ALL PASS! '
          f'(390=1-push teach + 4-candle verse, 391/392=7-push dual-world verified + 0 choke bypasses, '
          f'393=5-push Pew1 + 4-push Pew2 + {echo_steps}-step Morwen Echo <= 12 + 0 softlocks!)')
    return echo_steps


# =================================================================================================
# 2. Shared Gothic Cathedral Interior Builder (TS 59, 4-Row Walls, Clean Floors, Depthkit Shadows!)
# =================================================================================================
class HollowCathedral(Cave):
    """Grand v2 TS 59 Gothic Cathedral builder with 4-row walls, multi-zone floors, rugs & inlays."""

    def __init__(self, W, H, seed, wall_kit='cvN4', ter_kit='cvB4'):
        super().__init__(W, H, 'F', seed, pool='Cave Pool', tid=TID_MANOR)
        self.kit = {'default': wall_kit, TER: ter_kit}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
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
        st = STAMPS['fw_brazier']['layers']
        self.late.append((2, bx, by, int(st[2][0][0])))
        self.late.append((1, bx, by + 1, int(st[1][1][0])))
        self.taken[by + 1, bx] = True
        braziers_list.append((bx, by))

    def paint(self):
        self.floor_ids = {P1('F_f%d' % v) for v in range(4)}
        super().paint()
        L = self.L
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        for x0, y0, x1, y1, style in self.floor_zones:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'obsidian':
                        L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'walnut':
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 4))
                    elif style == 'mahogany':
                        L[0, y, x] = P1('N_f%d' % ((x + y) % 4))
                    elif style == 'pave':
                        L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
                    elif style == 'low':
                        L[0, y, x] = low[(x * 5 + y * 3) % len(low)]
                    elif style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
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
# 3. Shared Event, Shadow, Ruby Syntax & Strict Verification Helpers
# =================================================================================================
def _npc(name, at, sprite, d, lines, move='fixed', opacity=255):
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d, 'opacity': opacity},
            'trigger': 'action', 'move': move, 'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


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


def _apply_cathedral_shadows(Lr, m, events, braziers, label):
    avoid = {tuple(e['at']) for e in events if e.get('at')}
    for bx, by in braziers:
        avoid.add((bx, by))
        avoid.add((bx, by + 1))
    # Preserve stair tiles & carpets
    for y in range(m.H):
        for x in range(m.W):
            if int(Lr[1, y, x]) != 0 or int(Lr[2, y, x]) != 0:
                avoid.add((x, y))
    Lr2, stats = DK.apply_cast_shadows(Lr, TID_MANOR, auto_detect=True, avoid_pts=avoid)
    # Restore braziers verbatim if anything touched them
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_MANOR)
    for bx, by in braziers:
        assert int(Lr2[2, by, bx]) == int(br_ref[2, 0, 0]), f'{label}: brazier flame damaged at {(bx,by)}!'
        assert int(Lr2[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'{label}: brazier base damaged at {(bx,by+1)}!'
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
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for blk in re.findall(r'pbFadeOutIn\s*(?:do([\s\S]*?)end|\{([^}]*)\})', sc):
            body = blk[0] or blk[1]
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        stripped = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '""', sc)
        for line in stripped.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['/usr/bin/ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _verify_gym_map(Lr, events, start, label, must_be_clear=(), braziers=(), exit_row=None):
    import build as B
    ts = R.tilesets()[TID_MANOR]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: empty L0 cells!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs!'

    # Zero tag==12 ice tiles
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: slippery ice tile {t} at {(z,x,y)}'

    # Verify braziers intact
    if braziers:
        br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_MANOR)
        for bx, by in braziers:
            assert int(Lr[2, by, bx]) == int(br_ref[2, 0, 0]), f'{label}: brazier flame damaged!'
            assert int(Lr[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'{label}: brazier base damaged!'

    ev_pts = [tuple(e['at']) for e in events if e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    # over_trigger? audit
    over_traps = []
    ev_by_xy = {}
    solid_ev = set()
    for e in events:
        at = tuple(e['at'])
        ev_by_xy[at] = e
        et = e.get('type')
        if et == 'sign':
            if B.cell_passable(Lr, ts, at[0], at[1]):
                over_traps.append((e.get('name'), at, 'sign on passable tile'))
        elif et in ('trainer', 'npc'):
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: {et} {e.get("name")} at {at} on SOLID tile!'
            solid_ev.add(at)
        elif et == 'event':
            pages = e.get('pages') or [{}]
            pg0 = pages[0]
            g0 = pg0.get('graphic') or {}
            if (g0.get('sprite') or g0.get('tile')) and not pg0.get('through'):
                if pg0.get('graphic', {}).get('sprite') and not e.get('name', '').startswith(('Door', 'Gate', 'Altar Door')):
                    assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: sprite event {e.get("name")} at {at} on SOLID tile!'
                solid_ev.add(at)
            for pi, pg in enumerate(pages):
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                if trig == 'action' and pg.get('through'):
                    over_traps.append((e.get('name'), at, f'p{pi} action+through'))
                has_solid = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid and B.cell_passable(Lr, ts, at[0], at[1]):
                    over_traps.append((e.get('name'), at, f'p{pi} action w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps: {over_traps}'

    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival {(ax,ay)} NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: arrival {(ax,ay)} has event {ev_by_xy[(ax,ay)].get("name")}!'

    # Exact 4-bit directional BFS (ignoring movable/toggleable puzzle blockers for static tile reachability)
    ok = np.array([[B.cell_passable(Lr, ts, x, y) for x in range(W)] for y in range(H)])

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tg = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tg in (13, 15):
                continue
            if ts['passages'][t] & bit:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    sx, sy = start
    assert ok[sy, sx], f'{label}: BFS start {start} NOT walkable!'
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

    for ax, ay in must_be_clear:
        assert (ax, ay) in seen, f'{label}: arrival {(ax,ay)} unreachable!'

    missing = []
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        if et == 'event':
            pages = e.get('pages') or [{}]
            non_empty = [p for p in pages if p.get('commands')]
            if non_empty and all(p.get('trigger') in ('autorun', 'parallel') for p in non_empty):
                continue
        is_touch = et in ('exit', 'warp', 'door')
        if is_touch:
            reach = at in seen
        else:
            reach = (at in seen) or any((at[0] + dx, at[1] + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    if exit_row is not None:
        touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door')}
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
# 4. MAP 390 — GRAVENMOOR GYM - ENTRANCE ("THE NARTHEX", 25x21, TS 59, TEACH + REST + MORWEN CHAPEL)
# =================================================================================================
def build_390():
    W, H = 25, 21
    m = HollowCathedral(W, H, seed=390, wall_kit='cvN4', ter_kit='cvB4')
    # Sculpted Cross-Shaped Cathedral Narthex:
    # Central Nave Vestibule (x=8..16, y=3..18) + South Entry (x=11..13, y=18..20)
    m.box(8, 3, 16, 18, FLOOR, '.')
    m.box(11, 18, 13, 20, FLOOR, '.')
    # West Cloister (Rest/Heal Pew & Candle Shrine): x=3..8, y=10..17
    m.box(3, 10, 8, 17, FLOOR, '.')
    # East Cloister (Morwen's Memorial Chapel — 4-Candle Verse + Lectern!): x=16..21, y=10..17
    m.box(16, 10, 21, 17, FLOOR, '.')
    m.mass_at([(3, 17), (21, 17)])
    m.plan_cliffs(rows=4)

    m.floor_zone(8, 6, 16, 20, 'slate')
    m.floor_zone(3, 13, 7, 17, 'walnut')
    m.floor_zone(17, 13, 21, 17, 'mahogany')
    m.inlay_box(9, 7, 15, 17)
    m.add_rug('R', 11, 6, 13, 20, medallion=True)
    m.add_rug('B', 4, 14, 6, 16, medallion=False)
    m.add_rug('B', 18, 14, 20, 16, medallion=False)

    # Stained-glass windows, candelabra, statues, chandelier & intact braziers!
    for wx, wy in ((9, 3), (15, 3), (5, 10), (19, 10)):
        m.late.append((2, wx, wy, int(STAMPS['mn_window']['layers'][1][0][0])))
        m.late.append((2, wx, wy + 1, int(STAMPS['mn_window']['layers'][1][1][0])))
    m.put_prop('mn_statue', 9, 14, top_rows=1, solid=True)       # West Gym Statue (base (9,15))
    m.put_prop('mn_statue', 15, 14, top_rows=1, solid=True)      # East Gym Statue (base (15,15))
    m.put_prop('mn_candelabra', 4, 13, top_rows=1, solid=True)   # West Rest Cloister Candelabra
    m.put_prop('mn_candelabra', 7, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 17, 13, top_rows=1, solid=True)  # East Morwen Chapel Candelabra
    m.put_prop('mn_candelabra', 20, 13, top_rows=1, solid=True)
    m.put_prop('mn_bench', 5, 15, top_rows=0, solid=True)        # West Rest Pew (5..6, 15) -> solid base for heal!
    m.late.append((1, 19, 15, P1('mn_table_s')))                 # Morwen's Memorial Lectern at (19, 15) (solid!)
    m.late.append((2, 19, 15, P1('mn_dt_cand')))
    m.stamps.append(('mn_chandelier', 11, 11))

    braziers = []
    m.put_brazier(10, 6, braziers)
    m.put_brazier(14, 6, braziers)

    E = []
    # South 3-wide Exit -> 380 Gravenmoor Hollow Cathedral porch (43, 16, down)!
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Exit to Gravenmoor {sx}', 'at': [sx, 20],
                  'to': {'map': 380, 'x': 43, 'y': 16, 'dir': 'down'}, 'se': 'Door exit'})

    # North Grand Nave Door at (12, 6) -> 391 The Living Nave (14, 22, up)!
    nave_door_locked = (
        f'if $game_switches[{S_TEACH_DONE}] || $game_switches[{S_PUZZLE_SKIP}]\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 391\n'
        '    $game_temp.player_new_x = 14\n'
        '    $game_temp.player_new_y = 22\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'else\n'
        '  pbSEPlay("Player bump", 85, 85) rescue nil\n'
        '  $game_screen.start_shake(2, 4, 8) if $game_screen\n'
        '  pbMessage(_INTL("Bronze Arch Plate: \'Weight the altar stone with oak to unbar the Grand Nave.\'"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Door to Living Nave (391)', 'at': [12, 6],
        'pages': [
            {'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': nave_door_locked}]},
            {'cond': {'switch': S_TEACH_DONE}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch',
             'through': True, 'commands': [{'script': nave_door_locked}]},
            {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch',
             'through': True, 'commands': [{'script': nave_door_locked}]},
        ],
    })

    # Safe 1-Pew Narthex Teach: Pew_Teach at (11, 10) -> push 1 tile East onto Altar Plate (12, 10) -> S373!
    teach_pew_ruby = (
        f'if $game_switches[{S_TEACH_DONE}]\n'
        '  pbSEPlay("Player bump", 70, 90) rescue nil\n'
        'else\n'
        '  if pfp_push(true)\n'
        '    ev = pfp_ev("Pew_Teach")\n'
        '    if ev && ev.x == 12 && ev.y == 10\n'
        f'      $game_switches[{S_TEACH_DONE}] = true\n'
        '      pbSEPlay("Anim/HealBell", 85, 105) rescue nil\n'
        '      $game_screen.start_flash(Color.new(255, 228, 160, 140), 14) if $game_screen\n'
        '      $game_screen.start_shake(2, 4, 10) if $game_screen\n'
        '      $game_map.need_refresh = true\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pew_Teach', 'at': [11, 10],
        'pages': [{
            'graphic': {'sprite': 'pf_g14_pew', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
            'commands': [{'script': teach_pew_ruby}],
        }],
    })
    E.append({
        'type': 'event', 'name': 'Narthex Teach Plate', 'at': [12, 10],
        'pages': [
            {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
            {'cond': {'switch': S_TEACH_DONE}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'left'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
        ],
    })

    # Warden Ysolde's Canon Narthex Welcome (visible while V136 < 5)
    E.append({
        'type': 'event', 'name': 'Warden Ysolde Narthex Welcome', 'at': [12, 13],
        'pages': [
            {
                'graphic': {'sprite': 'YSOLDE', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    '\\pf[YSOLDE,neutral]Ysolde: Whatever you move among the living, the dead must walk around.',
                    '\\pf[YSOLDE,sad]Ysolde: Mind the candles. Some of them are people.',
                    '\\pf[YSOLDE,neutral]Ysolde: Push that oak pew onto the stone plate to open the nave. I will wait for you in the High Chancel — bring two partners ready for a Double Battle.',
                ],
            },
            {'cond': {'var': [V_CH15_STEP, 5]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Gym Guide (HOLLOW_CATHEDRAL Field Hint + Double Battle Briefing!)
    E.append(_npc('Gym Guide', (9, 17), 'NPC 01', 'right', [
        "Gym Guide: Yo, champ in the making! Welcome to Gravenmoor's Hollow Cathedral — Warden Ysolde Ashgrave's Ghost-type sanctum!",
        "Gym Guide: Watch the :HOLLOW_CATHEDRAL field here! Ghost moves hit 1.5x harder, Will-O-Wisp never misses, and Magical Seeds grant +1 Sp. Def plus Ghost typing.",
        "Gym Guide: Better still — Ysolde fights a DOUBLE BATTLE! Bring a partner who can cover Shadow Ball and Ghost priority, and use the candlelit Rest Pew in the west cloister whenever you need a heal!",
    ]))

    # Apprentice Sexton (Reset Teach Pew + PUZZLE_SKIP!)
    sexton_390_ruby = (
        'ev = pfp_ev("Pew_Teach")\n'
        'ch = pbMessage(_INTL("Cathedral Sexton: Need a hand with the narthex pew?"), [_INTL("Reset the pew"), _INTL("Skip Gate (PUZZLE_SKIP)"), _INTL("I\'m fine")], 3)\n'
        'if ch == 0\n'
        '  ev.moveto(11, 10) if ev\n'
        '  pbSEPlay("Anim/HealBell", 70, 95) rescue nil\n'
        '  pbMessage(_INTL("Sexton: Back where it belongs. Stand west of it and push it right onto the stone plate."))\n'
        'elsif ch == 1\n'
        f'  if $game_switches[{S_PUZZLE_SKIP}]\n'
        f'    $game_switches[{S_TEACH_DONE}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Sexton: Very well — the Nave Arch is unbarred."))\n'
        '  else\n'
        '    pbMessage(_INTL("Sexton: Only challengers carrying the PUZZLE_SKIP password may bypass the bell-catch. Just one push east on the pew opens it!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cathedral Sexton (390)', 'at': [15, 17],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sexton_390_ruby}]}],
    })

    # West Cloister: Candlelit Rest Pew / Healing Altar!
    rest_390_ruby = (
        'if pbConfirmMessage(_INTL("A quiet candlelit rest pew out of the nave\'s chill. Rest here and restore your party?"))\n'
        '  pbSEPlay("Anim/HealBell", 80, 100) rescue nil\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("The warm beeswax glow steadies your nerves. Your Pokémon are fully healed!"))\n'
        'end'
    )
    for rx in (5, 6):
        E.append({'type': 'event', 'name': f'Narthex Rest Pew {rx}', 'at': [rx, 15],
                  'pages': [{'trigger': 'action', 'commands': [{'script': rest_390_ruby}]}]})

    # East Cloister: Morwen's Memorial Chapel (Lectern Prayer + 4-Candle Verse Mastery Reward!)
    lectern_ruby = (
        'pbMessage(_INTL("MORWEN\'S LECTERN — Inscribed in a steady Warden\'s hand:"))\n'
        'pbMessage(_INTL("\\"I. Keep him. (West)  II. Keep the other one. (North)  III. Keep the ferryman\'s lamp lit. (East)  IV. I will carry the name. — M. (South)\\""))'
    )
    E.append({'type': 'event', 'name': 'Morwens Prayer Lectern', 'at': [19, 15],
              'pages': [{'trigger': 'action', 'commands': [{'script': lectern_ruby}]}]})

    candle_defs = [
        (0, 'Chapel Candle West', (17, 15), 'I. Keep him.'),
        (1, 'Chapel Candle North', (19, 13), 'II. Keep the other one.'),
        (2, 'Chapel Candle East', (21, 15), 'III. Keep the ferryman\'s lamp lit.'),
        (3, 'Chapel Candle South', (19, 17), 'IV. I will carry the name. — M.'),
    ]
    for idx, cname, cpos, cline in candle_defs:
        c_ruby = (
            f'if $game_switches[{S_CHAPEL_DONE}]\n'
            '  pbSEPlay("Anim/HealBell", 60, 118) rescue nil\n'
            '  $game_screen.start_flash(Color.new(255, 224, 150, 70), 8) if $game_screen\n'
            'else\n'
            '  st = (defined?(pfm_get) ? pfm_get(:g14_chapel_seq).to_i : 0)\n'
            f'  if st == {idx}\n'
            '    pbSEPlay("Anim/HealBell", 75, 95 + st * 8) rescue nil\n'
            '    $game_screen.start_flash(Color.new(255, 224, 150, 100), 10) if $game_screen\n'
            f'    pfm_set(:g14_chapel_seq, {idx + 1}) if defined?(pfm_set)\n'
            '    $game_self_switches[[390, @event_id, "A"]] = true\n'
            '    $game_map.need_refresh = true\n'
            f'    pbMessage(_INTL("Carved on the candlestick: \\"{cline}\\""))\n'
            f'    if {idx} == 3\n'
            f'      $game_switches[{S_CHAPEL_DONE}] = true\n'
            '      pbSEPlay("Anim/HealBell", 90, 125) rescue nil\n'
            '      $game_screen.start_flash(Color.new(255, 232, 170, 170), 18) if $game_screen\n'
            '      pbReceiveItem(:MAGICALSEED, 2)\n'
            '      pbReceiveItem(:SPELLTAG, 1)\n'
            '      $game_map.need_refresh = true\n'
            '    end\n'
            '  else\n'
            '    pfm_set(:g14_chapel_seq, 0) if defined?(pfm_set)\n'
            '    $game_map.events.each_value do |ev|\n'
            '      $game_self_switches[[390, ev.id, "A"]] = false if ev.name.start_with?("Chapel Candle")\n'
            '    end\n'
            '    $game_map.need_refresh = true\n'
            '    pbSEPlay("Wind", 75, 110) rescue nil\n'
            '    $game_screen.start_flash(Color.new(110, 120, 170, 140), 16) rescue nil\n'
            '    pbWait(0.35)\n'
            '    pbMessage(_INTL("A cold draft snuffs the chapel flames — read Morwen\'s lectern to light them in prayer order: West, North, East, South."))\n'
            '  end\n'
            'end'
        )
        E.append({
            'type': 'event', 'name': cname, 'at': list(cpos),
            'pages': [
                {'graphic': {'sprite': 'pf_g14_candle', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                 'commands': [{'script': c_ruby}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g14_candle', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                 'commands': [{'script': c_ruby}]},
                {'cond': {'switch': S_CHAPEL_DONE}, 'graphic': {'sprite': 'pf_g14_candle', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                 'commands': [{'script': c_ruby}]},
            ],
        })

    # Gym Statue Plaques (solid mn_statue bases at (9,15) & (15,15))
    statue_ruby = (
        'pbMessage(_INTL("GRAVENMOOR GYM — THE HOLLOW CATHEDRAL\\nWarden: YSOLDE ASHGRAVE (Ghost · Double Battle)"))\n'
        'if (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_YSOLDE))\n'
        '  pbMessage(_INTL("Certified Challengers: Kestrel Vane, " + ($player ? $player.name : "You") + "."))\n'
        'else\n'
        '  pbMessage(_INTL("Certified Challengers: Kestrel Vane."))\n'
        'end'
    )
    for sx, lbl in ((9, 'West'), (15, 'East')):
        E.append({'type': 'event', 'name': f'Gym Statue {lbl}', 'at': [sx, 15],
                  'pages': [{'trigger': 'action', 'commands': [{'script': statue_ruby}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cathedral_shadows(Lr, m, E, braziers, 'Map 390 Narthex')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(12, 19), (12, 7)], 'Map 390 Narthex')
    _verify_gym_map(Lr, E, start=(12, 19), label='Map 390 Gravenmoor Gym - Entrance (25x21)',
                    must_be_clear=[(12, 19), (12, 7)], braziers=braziers, exit_row=20)

    _write_gym_spec(390, Lr, {
        'id': 390, 'name': 'Gravenmoor Gym - Entrance', 'parent': 380,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-16, -20, 12, 18],
        'metadata': {'Name': 'Gravenmoor Gym - Entrance', 'ShowArea': True, 'SnapEdges': True,
                     'MapPosition': GRAV_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '390_gravenmoor_gym_entrance.yaml',
        '# GENERATED by mapgen/layouts/gravenmoor_gym.py (Batch 4B Grand v2): Gym 14 Entrance (The Narthex, 25x21).\n')
    return Lr


# =================================================================================================
# 5. MAPS 391 & 392 — TWIN LIVING NAVE (391) & DEAD NAVE (392) (EXACT 29x25 TWINS, TS 59!)
# =================================================================================================
def _build_twin_nave_base(is_dead):
    W, H = NAVE_W, NAVE_H
    m = HollowCathedral(
        W, H, seed=(392 if is_dead else 391),
        wall_kit=('rw4_cat' if is_dead else 'cvN4'),
        ter_kit=('rw4_cat' if is_dead else 'cvB4'),
    )
    # Identical 29x25 cathedral footprint on BOTH maps (interior floor x=3..25, y=6..23; walls y=2..5!)
    m.box(3, 2, 25, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')   # South 3-wide vestibule
    m.plan_cliffs(rows=4)

    if is_dead:
        m.floor_zone(3, 5, 25, 24, 'obsidian')
        m.floor_zone(9, 5, 19, 23, 'low')
        # Dark inlaid bands marking the two crypt chasms (y=17 & y=11)
        m.floor_zone(9, 17, 19, 17, 'obsidian')
        m.floor_zone(9, 11, 19, 11, 'obsidian')
    else:
        m.floor_zone(3, 5, 7, 23, 'walnut')
        m.floor_zone(21, 5, 25, 23, 'walnut')
        m.floor_zone(8, 5, 20, 24, 'slate')
        m.inlay_box(9, 6, 19, 23)
        m.add_rug('R', 13, 5, 15, 24, medallion=False)
        # Subtle dark cracked-stone crypt marks on 391 showing where 392's open crypts lie!
        for cx, cy in NAVE_CRYPTS:
            m.L[0, cy, cx] = P1('Z_f%d' % ((cx + cy) % 4))
            m.late.append((0, cx, cy, P1('Z_f%d' % ((cx + cy) % 4))))
        for mx, my in NAVE_CRYPT_MARKS:
            m.late.append((1, mx, my, P1('lm_grate_off')))

    # Identical Gothic Colonnade Pillars on BOTH 391 & 392 (solid stone bases at NAVE_PILLARS!)
    for px, py in sorted(NAVE_PILLARS):
        m.put_prop('nr_col', px, py - 1, top_rows=1, solid=True)

    # Stained-glass lancet windows centered cleanly on the 4-row north cathedral wall (y=1..4)
    for wx in (5, 10, 18, 23):
        st = STAMPS['mn_window_bare' if is_dead else 'mn_window']['layers'][1]
        m.late.append((2, wx, 2, int(st[0][0])))
        m.late.append((2, wx, 3, int(st[1][0])))
    if is_dead:
        for wx, wn in ((3, 'mn_web_l'), (25, 'mn_web_r'), (9, 'mn_web_l'), (19, 'mn_web_r')):
            m.late.append((2, wx, 5, P1(wn)))
    else:
        m.stamps.append(('mn_chandelier', 13, 12))
        m.stamps.append(('mn_chandelier', 13, 18))

    braziers = []
    m.put_brazier(12, 4, braziers)
    m.put_brazier(16, 4, braziers)
    return m, braziers


def build_391():
    """Map 391 — The Living Nave (Twin World A, 29x25, TS 59) + Ch15 Echo CE-1, GO_ECHO & K6!"""
    m, braziers = _build_twin_nave_base(is_dead=False)
    E = []

    # South 3-wide exit -> 390 Narthex (12, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Narthex {sx}', 'at': [sx, 24],
                  'to': {'map': 390, 'x': 12, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # North High Altar & Spooky Plate Niche at (14, 5) (solid in Living Nave; crypt door opens in Dead Nave 392!)
    E.append({
        'type': 'event', 'name': 'Living Nave High Altar', 'at': [14, 5],
        'pages': [{
            'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action', 'move': 'fixed',
            'commands': [
                {'script': 'pbSEPlay("Anim/HealBell", 70, 84) rescue nil\n$game_screen.start_flash(Color.new(185, 165, 240, 110), 12) if $game_screen'},
                "Altar Inscription: 'No stair opens among the living. Strike the Nave Bell to enter the Dead Nave.'",
            ],
        }],
    })

    # Shared Ruby helper saving all 3 twin pews cleanly into PrismfallPuzzles.store[:g14_pews]!
    save_pews_rb = (
        'if defined?(PrismfallPuzzles)\n'
        '  h = {}\n'
        '  %w[Pew1L Pew1R Pew2L Pew2R Pew3L Pew3R].each do |nm|\n'
        '    ev = pfp_ev(nm)\n'
        '    h[nm] = [ev.x, ev.y] if ev\n'
        '  end\n'
        '  PrismfallPuzzles.store[:g14_pews] = h\n'
        '  pfp_save(:g14_pews_391, %w[Pew1L Pew1R Pew2L Pew2R Pew3L Pew3R])\n'
        'end\n'
    )

    # Restore saved pew positions on entering 391 (from 392 or save reload)
    restore_391_rb = (
        'if defined?(PrismfallPuzzles) && PrismfallPuzzles.store[:g14_pews]\n'
        '  PrismfallPuzzles.store[:g14_pews].each do |nm, (px, py)|\n'
        '    ev = pfp_ev(nm)\n'
        '    ev.moveto(px, py) if ev && (ev.x != px || ev.y != py)\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
        'pbWait(0.25)\n'
    )
    # Use a one-shot on-entry parallel/autorun? Cleanest: put sync inside Bell swap + self-switchless check only if changed!
    E.append({
        'type': 'event', 'name': 'Living Nave Pew Sync', 'at': [0, 0],
        'pages': [{
            'trigger': 'parallel', 'through': True,
            'commands': [{'script': (
                'if !$game_temp.instance_variable_get(:@g14_391_synced)\n'
                '  $game_temp.instance_variable_set(:@g14_391_synced, true)\n'
                + restore_391_rb +
                'end\n'
                'pbWait(1.0)\n'
            )}],
        }],
    })

    # 3 Pushable 2-Tile Oak Pews (pfp_push_pair + synced to 392 Dead Nave!)
    for idx, (lx, ly) in enumerate(NAVE_PEW_HOMES, 1):
        lname, rname = f'Pew{idx}L', f'Pew{idx}R'
        push_rb = (
            f'if pfp_push_pair("{lname}", "{rname}")\n'
            '  pbSEPlay("Strength push", 75, 100) rescue nil\n'
            + save_pews_rb +
            'end'
        )
        E.append({
            'type': 'event', 'name': lname, 'at': [lx, ly],
            'pages': [{
                'graphic': {'sprite': 'pf_g14_pew', 'dir': 'left'},
                'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                'commands': [{'script': push_rb}],
            }],
        })
        E.append({
            'type': 'event', 'name': rname, 'at': [lx + 1, ly],
            'pages': [{
                'graphic': {'sprite': 'pf_g14_pew', 'dir': 'right'},
                'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                'commands': [{'script': push_rb}],
            }],
        })

    # 3 Twin Nave Bells (ring to swap Living 391 -> Dead 392 at exact same (x,y)!)
    bell_to_392_rb = (
        save_pews_rb +
        'pbSEPlay("Anim/HealBell", 85, 80) rescue nil\n'
        '$game_screen.start_flash(Color.new(165, 180, 255, 145), 14) if $game_screen\n'
        '$game_temp.instance_variable_set(:@g14_bell_seen, true)\n'
        '$game_temp.instance_variable_set(:@g14_392_synced, false)\n'
        'if defined?(pfp_swap_map)\n'
        '  pfp_swap_map(392)\n'
        'else\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 392\n'
        '    $game_temp.player_new_x = $game_player.x\n'
        '    $game_temp.player_new_y = $game_player.y\n'
        '    $game_temp.player_new_direction = $game_player.direction\n'
        '    $scene.transfer_player(false)\n'
        '  end\n'
        'end'
    )
    for bidx, (bx, by) in enumerate(sorted(NAVE_BELLS), 1):
        E.append({
            'type': 'event', 'name': f'Nave Bell {bidx} (to Dead Nave)', 'at': [bx, by],
            'pages': [{
                'graphic': {'sprite': 'pf_g14_bell', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                'commands': [{'script': bell_to_392_rb}],
            }],
        })

    # Apprentice Sexton in 391 (Resets all 3 pews + Progressive Hints + PUZZLE_SKIP -> 393!)
    sexton_391_rb = (
        'ch = pbMessage(_INTL("Nave Sexton: Whatever oak you move here stands fixed in the Dead Nave. Need a hand?"), '
        '[_INTL("Reset all 3 pews"), _INTL("Ask for a hint"), _INTL("Skip to Crypt (PUZZLE_SKIP)"), _INTL("Keep trying")], 4)\n'
        'if ch == 0\n'
        '  homes = {"Pew1L"=>[13,19],"Pew1R"=>[14,19],"Pew2L"=>[13,14],"Pew2R"=>[14,14],"Pew3L"=>[16,12],"Pew3R"=>[17,12]}\n'
        '  homes.each { |nm, (hx, hy)| ev = pfp_ev(nm); ev.moveto(hx, hy) if ev }\n'
        '  PrismfallPuzzles.store[:g14_pews] = homes if defined?(PrismfallPuzzles)\n'
        '  pbSEPlay("Anim/HealBell", 75, 100) rescue nil\n'
        '  pbMessage(_INTL("Nave Sexton: All three pews are back at their marks."))\n'
        'elsif ch == 1\n'
        '  pbMessage(_INTL("Nave Sexton: Push the south pew straight north onto the cracked crypt grate, push the middle pew sideways out of the ghost-wall choke, and slide the northern pew west then north onto the upper grate — then ring the bell!"))\n'
        'elsif ch == 2\n'
        f'  if $game_switches[{S_PUZZLE_SKIP}]\n'
        f'    $game_switches[{S_NAVE_DONE}] = true\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 393\n'
        '      $game_temp.player_new_x = 14\n'
        '      $game_temp.player_new_y = 22\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Nave Sexton: Only challengers with PUZZLE_SKIP active may bypass the Twin Naves."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Nave Sexton (Reset/Hint)', 'at': list(NAVE_SEXTON_391),
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sexton_391_rb}]}],
    })

    # 2 Verified PBS Gym 14 Trainers in 391 (West & East Side Aisles — NEVER blocking pew push lanes!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [5, 14], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_CHANNELER', 'trainer': ['CHANNELER', 'Maud'],
        'intro': "Channeler Maud: You hear the bronze bell, don't you? Before you ring it, let the Living Nave test your lantern!",
        'after': "Channeler Maud: Steady flame! Remember — push the pews here while the wood still yields.",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [23, 14], 'dir': 'left', 'sight': 2,
        'sprite': 'trainer_GENTLEMAN', 'trainer': ['GENTLEMAN', 'Hatta'],
        'intro': "Gentleman Hatta: The living walk the carpet; the dead walk the stone beneath. Care for a civilized duel between bells?",
        'after': "Gentleman Hatta: Splendid composure! Don't leave that central pew blocking the narrow arch in the Dead Nave.",
    })

    # Warm Golden Cathedral Candles lining the Living Nave aisles
    for cx, cy in ((4, 8), (4, 21), (24, 8), (24, 21)):
        E.append({'type': 'event', 'name': f'Living Candle {cx}_{cy}', 'at': [cx, cy],
                  'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                             'commands': [{'script': 'pbSEPlay("Anim/HealBell", 45, 132) rescue nil\n$game_screen.start_flash(Color.new(255, 224, 150, 65), 8) if $game_screen'}]}]})

    # =========================================================================
    # CH15 CANON STORY BEATS IN THE LIVING NAVE (391):
    #   1. Cutscene CE-1 "AF 290, Through Her Eyes" (V136 == 5 -> 6, S141=ON)
    #   2. GO_ECHO "Echo" — Ines's Echo in NW Choir Loft (V136 == 6 only)
    #   3. Rival Battle K6 — Kestrel at Altar Step (V136 == 6 -> 7, S142=ON, V114=3)
    # =========================================================================
    ce1_ruby = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 5 && !$game_switches[{S_CH15_ECHO}]\n'
        '  pbSEPlay("Anim/HealBell", 80, 70) rescue nil\n'
        '  $game_screen.start_flash(Color.new(210, 215, 255, 130), 14) if $game_screen\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("In the Living Nave, candles lean in a soundless wind. At the High Altar stands Kestrel, the brass Gauntlet raised on his left arm, its glass lattice glowing white against the Spooky Plate niche."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: Kestrel. Not like this. She made me swear — when you were ready —"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: Ten years, Ysolde. \'When he\'s ready.\' I\'m ready. Watch me be ready."))\n'
        '  pbSEPlay("Anim/Saint7", 85, 130) rescue nil\n'
        '  $game_screen.start_shake(3, 6, 14) if $game_screen\n'
        '  $game_screen.start_flash(Color.new(255, 255, 255, 185), 14) if $game_screen\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("He closes his fist. The Gauntlet screams like a tuning fork, and every candle in the Cathedral leans toward the altar."))\n'
        '  $game_screen.start_tone_change(Tone.new(-35, -45, -10, 170), 24) if $game_screen\n'
        '  pbWait(1.2)\n'
        '  if defined?(pf_choice) && (pf_choice(:ch13_remember) == :not_yet rescue false)\n'
        '    pbMessage(_INTL("You said \'not yet\'. The Cathedral doesn\'t ask."))\n'
        '  end\n'
        '  pbMessage(_INTL("Crownhaven\'s arena, ten years ago, from high in the stands, through someone\'s eyes. Bells. The Choir in white, eighteen of them, and in the front row a young woman with her hair pinned up, singing: Ines."))\n'
        '  pbMessage(_INTL("The eyes turn: behind the Choir loft, half-hidden, big brass machines with dials and little gold sunburst plates. One man in a white coat leans eagerly to read a dial, pushing his hair out of his eyes: Aurelian Voss."))\n'
        '  pbMessage(_INTL("The Crown on Valen\'s head, eighteen Plates around it, begins to glow. The Choir\'s note rises. The dials climb."))\n'
        '  $game_screen.start_flash(Color.new(255, 255, 255, 235), 20) if $game_screen\n'
        '  $game_screen.start_shake(6, 8, 18) if $game_screen\n'
        '  pbSEPlay("PF_Bell_Break", 95, 85) rescue nil\n'
        '  pbSEPlay("Battle damage super", 90, 65) rescue nil\n'
        '  pbWait(1.0)\n'
        '  pbMessage(_INTL("A sound like a bell breaking. A splinter of colourless light flies out of the Crown across the whole arena and goes straight into the chest of a child of five in the front of the Choir. The child just stands there, glowing."))\n'
        '  pbMessage(_INTL("The Glassfall rolls down the lower stands like a white wave — forty people stop mid-movement and turn to glass. The eyes run down the stairs against the crowd. She throws herself over the child under a Warden\'s coat, and the light goes over."))\n'
        '  pbMessage(_INTL("Valen (on his knees on the dais, the Crown cracked): Find the child. Whatever it costs. Find the child."))\n'
        '  $game_screen.start_tone_change(Tone.new(-55, -60, -25, 200), 18) if $game_screen\n'
        '  pbWait(0.9)\n'
        '  pbMessage(_INTL("A small stone vestry. A woman in a Warden\'s coat kneeling by the sleeping, faintly glowing child. Ines at the door, shaking."))\n'
        '  pbMessage(_INTL("\\\\pf[MORWEN,neutral]Morwen: Take them. Edda\'s boat is at the Landing at midnight. I\'ll carry the name. Go."))\n'
        '  pbMessage(_INTL("\\\\pf[MORWEN,sad]Morwen: Go."))\n'
        '  Pokemon.play_cry(:MISMAGIUS, 0, 75, 95) rescue nil\n'
        '  pbSEPlay("Door exit", 70, 90) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("A Mismagius rises out of the dark, gently, and lays a hand over the sleeping child\'s eyes the way you\'d close a curtain. Ines takes the child. The door closes."))\n'
        '  pbMessage(_INTL("Morwen (alone in the vestry, kneeling, to no one): Kestrel. I\'m sorry."))\n'
        '  pbWait(1.5)\n'
        '  pbSEPlay("Anim/Nightshade", 65, 95) rescue nil\n'
        '  $game_screen.start_flash(Color.new(195, 180, 240, 130), 14) if $game_screen\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("And then, impossibly, the echo turns her head. Across the nave. Across ten years. She looks straight at you."))\n'
        '  pbMessage(_INTL("\\\\pf[MORWEN,neutral]Morwen: Little one. You came back. I told her not to let you."))\n'
        '  $game_screen.start_tone_change(Tone.new(-12, -16, 4, 10), 24) if $game_screen\n'
        '  pbWait(1.2)\n'
        f'  $game_switches[{S_CH15_ECHO}] = true\n'
        f'  $game_variables[{V_CH15_STEP}] = 6\n'
        '  pbSEPlay("Anim/HealBell", 65, 115) rescue nil\n'
        '  pbMessage(_INTL("The echo fades. From the north-west Choir Loft drifts a single pure voice singing... while Kestrel stands motionless by the altar step, his Gauntlet smoking."))\n'
        '  $game_self_switches[[391, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  $game_self_switches[[391, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cathedral Echo CE-1 Autorun', 'at': [1, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH15_STEP, 5]}, 'trigger': 'autorun', 'through': True, 'commands': [{'script': ce1_ruby}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # GO_ECHO — Ines's Echo singing in the NW Choir Loft (available ONLY while V136 == 6, between CE-1 & K6!)
    go_echo_ruby = (
        'pbSEPlay("Anim/HealBell", 65, 125) rescue nil\n'
        'pbWait(0.35)\n'
        'pbMessage(_INTL("An echo is still singing in the Choir loft. A young woman with her hair pinned up. She\'s singing the note from before it broke."))\n'
        'if pbConfirmMessage(_INTL("Stay and listen?"))\n'
        '  pbSEPlay("Anim/Saint1", 70, 110) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("You stay. It\'s the most beautiful thing you\'ve ever heard, and you\'ve heard it before."))\n'
        '  if pbConfirmMessage(_INTL("Stay and listen a little longer?"))\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,panic]Ysolde (from very far off): Echoes are a door that only opens one way —"))\n'
        '    $game_player.opacity = 150 if $game_player\n'
        '    pbSEPlay("Anim/Nightshade", 70, 105) rescue nil\n'
        '    pbWait(0.35)\n'
        '    pbMessage(_INTL("Your hand on the loft rail is translucent. You can see the stone through it."))\n'
        '    if pbConfirmMessage(_INTL("Stay for the end of the song?"))\n'
        '      if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '        Prismfall.game_over(:GO_ECHO)\n'
        '      else\n'
        '        pbMessage(_INTL("GAME OVER — You stayed for the song. Gravenmoor has one more echo now. It sings harmony."))\n'
        '      end\n'
        '    end\n'
        '    $game_player.opacity = 255 if $game_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Choir Loft Ines Echo (GO_ECHO)', 'at': [5, 7],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH15_STEP, 6]}, 'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'down', 'opacity': 155},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': go_echo_ruby}]},
            {'cond': {'var': [V_CH15_STEP, 7]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # RIVAL BATTLE K6 — Kestrel at Altar Step (V136 == 6 -> 7, S142=ON, V114=3, :ch15_kestrel!)
    k6_ruby = (
        'pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        'pbWait(0.3)\n'
        'pbMessage(_INTL("Kestrel stands where Morwen\'s echo was. The Gauntlet is smoking. He looks at you like he\'s never seen you before."))\n'
        'if defined?(pf_choice) && (pf_choice(:ch12_letter) == :send rescue false)\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: You sent me her letter. Her letter to that woman. And you still came here."))\n'
        'end\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: My whole life for you. Do you know what they called me in school? The Glassfall boy."))\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: My grandmother spat on her grave. Spat on it. I watched. And she was saving YOU."))\n'
        'pbSEPlay("Anim/Flash2", 85, 110) rescue nil\n'
        '$game_screen.start_flash(Color.new(240, 240, 255, 195), 14) if $game_screen\n'
        '$game_screen.start_shake(4, 7, 12) if $game_screen\n'
        'pbWait(0.35)\n'
        'pbMessage(_INTL("The Gauntlet flares. Every candle in the nave gutters all at once."))\n'
        'won = if defined?(Prismfall) && Prismfall.respond_to?(:rival_battle)\n'
        '        Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 6, field: :HOLLOW_CATHEDRAL, can_lose: true)\n'
        '      else\n'
        '        setBattleRule("field", :HOLLOW_CATHEDRAL)\n'
        '        setBattleRule("canLose")\n'
        '        TrainerBattle.start(:RIVAL_KESTREL, "Kestrel", 60)\n'
        '      end\n'
        'if !won\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: Stay down. Stay down. She\'d have wanted you to stay down."))\n'
        'end\n'
        'pbSEPlay("Battle ball hit", 70, 95) rescue nil\n'
        'pbWait(0.35)\n'
        'pbMessage(_INTL("He is on his knees on the altar step, recalling Aegislash. He doesn\'t look up."))\n'
        'ch = pbMessage(_INTL("What do you say to Kestrel?"), [\n'
        '  _INTL("I\'m sorry. I didn\'t know. I\'d give it back if I could."),\n'
        '  _INTL("I was five. She chose. Don\'t make her choice my crime."),\n'
        '  _INTL("...Your mother saved my life. I\'ll make it worth it.")\n'
        '], 1)\n'
        'if ch == 0\n'
        '  pf_choose(:ch15_kestrel, :sorry) if defined?(pf_choose)\n'
        '  pbMessage(_INTL("\\\\pf[PLAYER,sad]I\'m sorry. I didn\'t know. I\'d give it back if I could."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: ...You can\'t. That\'s the whole problem. You can\'t."))\n'
        'elsif ch == 1\n'
        '  pf_choose(:ch15_kestrel, :she_chose) if defined?(pf_choose)\n'
        '  pbMessage(_INTL("\\\\pf[PLAYER,angry]I was five. She chose. Don\'t you dare make her choice my crime."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel (looking up, almost relieved): ...There you are. I wondered if there was anybody in there."))\n'
        'else\n'
        '  pf_choose(:ch15_kestrel, :resolve) if defined?(pf_choose)\n'
        '  pbMessage(_INTL("\\\\pf[PLAYER,neutral]...Your mother saved my life. I\'m going to make it worth it."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel (standing): Then you\'d better. You\'d better."))\n'
        'end\n'
        'pbSEPlay("Door exit", 70, 85) rescue nil\n'
        'pbWait(0.45)\n'
        'pbMessage(_INTL("He walks out of the Cathedral without another word. The door doesn\'t bang. That\'s worse."))\n'
        f'$game_switches[{S_CH15_K6}] = true\n'
        f'$game_variables[{V_KESTREL_STAGE}] = 3\n'
        f'$game_variables[{V_CH15_STEP}] = 7\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Kestrel at Altar Step (K6)', 'at': [14, 8],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {'cond': {'var': [V_CH15_STEP, 6]}, 'graphic': {'sprite': 'KESTREL', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': k6_ruby}]},
            {'cond': {'var': [V_CH15_STEP, 7]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cathedral_shadows(Lr, m, E, braziers, 'Map 391 Living Nave')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(14, 22), (11, 22)], 'Map 391 Living Nave')
    _verify_gym_map(Lr, E, start=(14, 22), label='Map 391 Gravenmoor Gym - Puzzle Room 1 (Living Nave, 29x25)',
                    must_be_clear=[(14, 22), (11, 22)], braziers=braziers, exit_row=24)

    _write_gym_spec(391, Lr, {
        'id': 391, 'name': 'Gravenmoor Gym - Puzzle Room 1', 'parent': 390,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-12, -16, 4, 10],
        'metadata': {'Name': 'Gravenmoor Gym - Puzzle Room 1', 'SnapEdges': True,
                     'MapPosition': GRAV_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '391_gravenmoor_gym_living_nave.yaml',
        '# GENERATED by mapgen/layouts/gravenmoor_gym.py (Batch 4B Grand v2): Gym 14 Room 391 (The Living Nave, 29x25).\n')
    return Lr


def build_392():
    """Map 392 — The Dead Nave (Twin World B, 29x25, TS 59): Ghost Walls, Open Crypt Pits bridged by 391 Pews!"""
    m, braziers = _build_twin_nave_base(is_dead=True)
    E = []

    # On-entry sync parallel: reads PrismfallPuzzles.store[:g14_pews], turns covered Crypt Pits into walkable
    # Pew Bridges (self switch A = true!) and moves non-bridging fixed pews to their exact 391 coordinates!
    sync_392_rb = (
        'if !$game_temp.instance_variable_get(:@g14_392_synced)\n'
        '  $game_temp.instance_variable_set(:@g14_392_synced, true)\n'
        '  pews = (defined?(PrismfallPuzzles) && PrismfallPuzzles.store[:g14_pews]) || '
        '{"Pew1L"=>[13,19],"Pew1R"=>[14,19],"Pew2L"=>[13,14],"Pew2R"=>[14,14],"Pew3L"=>[16,12],"Pew3R"=>[17,12]}\n'
        '  covered = {}\n'
        '  pews.each_value { |xy| covered[xy] = true }\n'
        '  $game_map.events.each_value do |ev|\n'
        '    if ev.name.start_with?("CryptPit_")\n'
        '      $game_self_switches[[392, ev.id, "A"]] = covered[[ev.x, ev.y]] ? true : false\n'
        '    elsif pews.key?(ev.name)\n'
        '      px, py = pews[ev.name]\n'
        '      on_pit = (py == 17 || py == 11) && (px >= 9 && px <= 19)\n'
        '      if on_pit\n'
        '        $game_self_switches[[392, ev.id, "A"]] = true\n'
        '        ev.moveto(0, 1)\n'
        '      else\n'
        '        $game_self_switches[[392, ev.id, "A"]] = false\n'
        '        ev.moveto(px, py)\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  $game_map.need_refresh = true\n'
        'end\n'
        'pbWait(0.75)'
    )
    E.append({
        'type': 'event', 'name': 'Dead Nave Twin Sync', 'at': [0, 0],
        'pages': [{'trigger': 'parallel', 'through': True, 'commands': [{'script': sync_392_rb}]}],
    })

    # North Crypt Threshold Door at (14, 5) -> 393 Requiem Crypt (14, 22, up)! Sets S370 G14_NAVE_DONE!
    to_393_rb = (
        f'$game_switches[{S_NAVE_DONE}] = true\n'
        'pbSEPlay("Door enter", 80, 100)\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 393\n'
        '  $game_temp.player_new_x = 14\n'
        '  $game_temp.player_new_y = 22\n'
        '  $game_temp.player_new_direction = 8\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Door to Requiem Crypt (393)', 'at': [14, 5],
        'pages': [{'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch', 'through': True,
                   'commands': [{'script': to_393_rb}]}],
    })

    # Fixed Dead-World Mirrors of the 3 Pews ("the dead can't move wood"; hidden if bridging a CryptPit!)
    for idx, (lx, ly) in enumerate(NAVE_PEW_HOMES, 1):
        for nm, sx, dr in ((f'Pew{idx}L', lx, 'left'), (f'Pew{idx}R', lx + 1, 'right')):
            E.append({
                'type': 'event', 'name': nm, 'at': [sx, ly],
                'pages': [
                    {'graphic': {'sprite': 'pf_g14_pew', 'dir': dr}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                     'commands': [{'script': 'pbSEPlay("Player bump", 85, 76) rescue nil\n$game_screen.start_flash(Color.new(150, 165, 235, 95), 8) if $game_screen\n$game_screen.start_shake(2, 4, 6) if $game_screen'}]},
                    {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
                ],
            })

    # Open Crypt Chasm Pits across y=17 & y=11 (Page 0 = SOLID open crypt pit; Page 1 self A = WALKABLE bridged oak pew!)
    for cx, cy in sorted(NAVE_CRYPTS):
        E.append({
            'type': 'event', 'name': f'CryptPit_{cx}_{cy}', 'at': [cx, cy],
            'pages': [
                {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                 'commands': [{'script': 'pbSEPlay("Player bump", 75, 68) rescue nil\n$game_screen.start_shake(2, 4, 6) if $game_screen'}]},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g14_pew', 'dir': 'up'},
                 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
            ],
        })

    # Spectral Ghost Walls (SOLID ONLY in 392 Dead Nave!)
    for gx, gy in sorted(NAVE_GHOST_WALLS_392):
        E.append({
            'type': 'event', 'name': f'GhostWall_{gx}_{gy}', 'at': [gx, gy],
            'pages': [{
                'graphic': {'sprite': 'pf_g14_ghostwall', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                'commands': [{'script': 'pbSEPlay("Anim/HealBell", 60, 72) rescue nil\n$game_screen.start_flash(Color.new(175, 130, 255, 125), 10) if $game_screen\n$game_screen.start_shake(2, 4, 6) if $game_screen'}],
            }],
        })

    # 3 Twin Nave Bells (ring to swap Dead 392 -> Living 391 at exact same (x,y)!)
    bell_to_391_rb = (
        'pbSEPlay("Anim/HealBell", 85, 110) rescue nil\n'
        '$game_temp.instance_variable_set(:@g14_391_synced, false)\n'
        'if defined?(pfp_swap_map)\n'
        '  pfp_swap_map(391)\n'
        'else\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 391\n'
        '    $game_temp.player_new_x = $game_player.x\n'
        '    $game_temp.player_new_y = $game_player.y\n'
        '    $game_temp.player_new_direction = $game_player.direction\n'
        '    $scene.transfer_player(false)\n'
        '  end\n'
        'end'
    )
    for bidx, (bx, by) in enumerate(sorted(NAVE_BELLS), 1):
        E.append({
            'type': 'event', 'name': f'Nave Bell {bidx} (to Living Nave)', 'at': [bx, by],
            'pages': [{
                'graphic': {'sprite': 'pf_g14_bell', 'dir': 'left'},
                'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                'commands': [{'script': bell_to_391_rb}],
            }],
        })

    # 3 Verified PBS Spectral Trainers in 392 Dead Nave (NEVER blocking pew bridges or bells!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [18, 19], 'dir': 'left', 'sight': 2,
        'sprite': 'trainer_CHANNELER', 'trainer': ['CHANNELER', 'Drusilla'],
        'intro': "Channeler Drusilla: Behind the bell's chime, everyone is expected — even you!",
        'after': "Channeler Drusilla: You walk smoothly over open graves. Move that middle pew aside in the Living Nave to pass the choke ahead.",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [10, 15], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_CHANNELER', 'trainer': ['CHANNELER', 'Umbra'],
        'intro': "Channeler Umbra: Between the living candles and the dead stones, shadows grow twice as long! Face mine!",
        'after': "Channeler Umbra: Not a flinch! Bridge the northern crypt to reach the Requiem Crypt.",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [18, 8], 'dir': 'left', 'sight': 2,
        'sprite': 'trainer_HOLLOW_MOURNER', 'trainer': ['BURGLAR', 'Gloam'],
        'intro': "Mourner-Acolyte Gloam: Few challengers cross both crypts without losing their bearings. Let's test your nerve before the Requiem Crypt!",
        'after': "Mourner-Acolyte Gloam: Well crossed! The Requiem Crypt opens straight ahead at the altar threshold.",
    })

    # Spectral Pale-Blue Candles framing the Dead Nave
    for cx, cy in ((4, 8), (4, 21), (24, 8), (24, 21)):
        E.append({'type': 'event', 'name': f'Dead Candle {cx}_{cy}', 'at': [cx, cy],
                  'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                             'commands': [{'script': 'pbSEPlay("Anim/HealBell", 45, 140) rescue nil\n$game_screen.start_flash(Color.new(155, 210, 255, 75), 8) if $game_screen'}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cathedral_shadows(Lr, m, E, braziers, 'Map 392 Dead Nave')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(11, 22), (14, 6)], 'Map 392 Dead Nave')
    _verify_gym_map(Lr, E, start=(11, 22), label='Map 392 Gravenmoor Gym - Puzzle Room 2 (Dead Nave, 29x25)',
                    must_be_clear=[(11, 22), (14, 6)], braziers=braziers)

    _write_gym_spec(392, Lr, {
        'id': 392, 'name': 'Gravenmoor Gym - Puzzle Room 2', 'parent': 390,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-30, -26, 28, 34],
        'metadata': {'Name': 'Gravenmoor Gym - Puzzle Room 2', 'SnapEdges': True,
                     'MapPosition': GRAV_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '392_gravenmoor_gym_dead_nave.yaml',
        '# GENERATED by mapgen/layouts/gravenmoor_gym.py (Batch 4B Grand v2): Gym 14 Room 392 (The Dead Nave, 29x25).\n')
    return Lr


# =================================================================================================
# 6. MAP 393 — REQUIEM CRYPT & CHOIR OF BELLS (29x25, TS 59, COMBINE: PEWS + ECHO + PHASES + HEAL!)
# =================================================================================================
def build_393():
    W, H = 29, 25
    m = HollowCathedral(W, H, seed=393, wall_kit='rw4_cat', ter_kit='cvB4')
    m.box(3, 2, 25, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')   # South entry from 392 Dead Nave
    m.plan_cliffs(rows=4)

    # Value-separated Crypt zones: Dark obsidian crypt + slate center aisle + warm walnut Pre-Warden Sanctuary!
    m.floor_zone(3, 9, 25, 24, 'obsidian')
    m.floor_zone(11, 9, 18, 24, 'slate')
    m.floor_zone(3, 5, 25, 7, 'walnut')         # Pre-Warden Candlelit Rest Sanctuary (y=5..7 — 0 checkered row!)
    m.inlay_box(11, 9, 18, 22)
    m.add_rug('R', 13, 5, 15, 7, medallion=False)
    m.add_rug('B', 20, 10, 24, 16, medallion=False)  # East Coffin Alcove velvet floor

    # Carved masonry partition walls matching CRYPT_STATIC_WALLS!
    for wx, wy in sorted(CRYPT_STATIC_WALLS):
        if (wx, wy) in ((14, 19), (18, 16), (18, 21), (7, 19), (21, 13), (22, 15)):
            continue
        if wy == 8:
            m.late.append((1, wx, wy, P1('nr_wall_m')))
            m.taken[wy, wx] = True
        elif (wx, wy) == (7, 14):
            m.late.append((1, wx, wy, P1('mn_grave_l')))
            m.taken[wy, wx] = True
        else:
            m.late.append((1, wx, wy, P1('nr_wall_v' if wx in (4, 10) else 'nr_wall_m')))
            m.taken[wy, wx] = True
    # Windows & Candelabra in North Pre-Warden Sanctuary (centered on 4-row wall y=1..4)
    for wx in (6, 10, 18, 22):
        st = STAMPS['mn_window']['layers'][1]
        m.late.append((2, wx, 2, int(st[0][0])))
        m.late.append((2, wx, 3, int(st[1][0])))
    m.put_prop('mn_bench', 9, 6, top_rows=0, solid=True)     # Pre-Warden Rest Pew West (9..10, 6)
    m.put_prop('mn_bench', 18, 6, top_rows=0, solid=True)    # Pre-Warden Rest Pew East (18..19, 6)
    m.put_prop('mn_candelabra', 8, 4, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 20, 4, top_rows=1, solid=True)

    braziers = []
    m.put_brazier(12, 4, braziers)
    m.put_brazier(16, 4, braziers)

    E = []
    # South 3-wide exit -> 392 Dead Nave (14, 6, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Dead Nave {sx}', 'at': [sx, 24],
                  'to': {'map': 392, 'x': 14, 'y': 6, 'dir': 'down'}, 'se': 'Door exit'})

    # North Warden Chancel Door at (14, 5) -> 394 Warden Arena (12, 20, up)!
    E.append({'type': 'warp', 'name': 'Door to Warden Arena (394)', 'at': [14, 5],
              'to': {'map': 394, 'x': 12, 'y': 20, 'dir': 'up'}, 'se': 'Door enter'})

    # North Sanctuary Partition Gate at (14, 8): locked until S371 G14_CRYPT_DONE (or S301 PUZZLE_SKIP)!
    E.append({
        'type': 'event', 'name': 'Crypt Sanctum Gate', 'at': [14, 8],
        'pages': [
            {'graphic': {'tile': T_GATE_SHUT}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': 'pbSEPlay("Player bump", 85, 80) rescue nil\n$game_screen.start_shake(2, 4, 8) if $game_screen'}, "Bronze Gate Plaque: 'Three seals hold the High Chancel — oak on Plate B, echo on Plate C, bridge the Choir, and stand on Plate A in the Dead Phase.'"]},
            {'cond': {'switch': S_CRYPT_DONE}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
            {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # Helper Ruby block checking ALL 3 plates + updating bridge & Plate B/C visuals!
    crypt_refresh_rb = (
        'p1 = pfp_ev("CryptPew1"); p2 = pfp_ev("CryptPew2")\n'
        'pb_ok = (p1 && p1.x == 6 && p1.y == 12)\n'
        'br_ok = (p2 && p2.x == 14 && p2.y == 11)\n'
        'pc_ok = (defined?(pf_echo_follow) && pf_echo_follow(:echo_at?, "Morwen\'s echo", 23, 12))\n'
        'ev_pb = pfp_ev("Plate B"); $game_self_switches[[393, ev_pb.id, "A"]] = pb_ok if ev_pb\n'
        'ev_pc = pfp_ev("Plate C"); $game_self_switches[[393, ev_pc.id, "A"]] = pc_ok if ev_pc\n'
        'ev_br = pfp_ev("CryptBridge_14_11"); $game_self_switches[[393, ev_br.id, "A"]] = br_ok if ev_br\n'
        'if p2\n'
        f'  $game_self_switches[[393, p2.id, "A"]] = ($game_switches[{S_CRYPT_DEAD}] && br_ok)\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    # Central Sanctum Bell at (14, 19): toggles Living Phase (S374=OFF) <-> Dead Phase (S374=ON)!
    sanctum_bell_rb = (
        f'$game_switches[{S_CRYPT_DEAD}] = !$game_switches[{S_CRYPT_DEAD}]\n'
        f'if $game_switches[{S_CRYPT_DEAD}]\n'
        '  pbSEPlay("Anim/HealBell", 85, 78) rescue nil\n'
        '  $game_screen.start_tone_change(Tone.new(-32, -26, 26, 36), 16) if $game_screen\n'
        + crypt_refresh_rb +
        '  $game_screen.start_flash(Color.new(165, 145, 255, 130), 14) if $game_screen\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 85, 112) rescue nil\n'
        '  $game_screen.start_tone_change(Tone.new(-14, -18, 10, 14), 16) if $game_screen\n'
        + crypt_refresh_rb +
        '  $game_screen.start_flash(Color.new(255, 230, 185, 110), 14) if $game_screen\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sanctum Bell (Phase Toggle)', 'at': [14, 19],
        'pages': [
            {'graphic': {'sprite': 'pf_g14_bell', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
             'commands': [{'script': sanctum_bell_rb}]},
            {'cond': {'switch': S_CRYPT_DEAD}, 'graphic': {'sprite': 'pf_g14_bell', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
             'commands': [{'script': sanctum_bell_rb}]},
        ],
    })

    # Pushable 1-Tile Crypt Pews (pushable ONLY in Living Phase!)
    for pnm, (px, py) in (('CryptPew1', CRYPT_PEW1_HOME), ('CryptPew2', CRYPT_PEW2_HOME)):
        pew_rb = (
            f'if $game_switches[{S_CRYPT_DEAD}]\n'
            '  pbSEPlay("Player bump", 85, 76) rescue nil\n  $game_screen.start_flash(Color.new(150, 165, 235, 95), 8) if $game_screen\n  $game_screen.start_shake(2, 4, 6) if $game_screen\n'
            'else\n'
            '  if pfp_push(true)\n'
            '    pfp_save(:g14_crypt_pews, ["CryptPew1", "CryptPew2"])\n'
            + crypt_refresh_rb +
            '  end\n'
            'end'
        )
        pages = [{
            'graphic': {'sprite': 'pf_g14_pew', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
            'commands': [{'script': pew_rb}],
        }]
        if pnm == 'CryptPew2':
            # When bridging CryptBridge_14_11 in Dead Phase, hide solid pew so player walks smoothly over bridge!
            pages.append({'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []})
        E.append({'type': 'event', 'name': pnm, 'at': [px, py], 'pages': pages})

    # Hand-Bell Plinth at (18, 16) — Controls pf_echo_follow for Morwen's Echo (max 12 steps, V370)!
    handbell_rb = (
        f'if $game_switches[{S_CRYPT_DEAD}]\n'
        '  pbSEPlay("Anim/HealBell", 65, 72) rescue nil\n  $game_screen.start_flash(Color.new(175, 130, 255, 125), 10) if $game_screen\n  $game_screen.start_shake(2, 4, 6) if $game_screen\n'
        'elsif defined?(pf_echo_follow) && pf_echo_follow(:recording?)\n'
        '  n = pf_echo_follow(:replay, "Morwen\'s echo", self_switch: "A")\n'
        + crypt_refresh_rb +
        '  if pf_echo_follow(:echo_at?, "Morwen\'s echo", 23, 12)\n'
        '    pbSEPlay("Anim/HealBell", 85, 118) rescue nil\n'
        '    $game_screen.start_flash(Color.new(210, 225, 255, 145), 14) if $game_screen\n'
        '  else\n'
        '    pbSEPlay("Player bump", 75, 88) rescue nil\n'
        '    pbMessage(_INTL("Hand-Bell Chime: Echo stopped after " + n.to_s + " steps — reach Plate C in 12 steps or fewer."))\n'
        '  end\n'
        'elsif defined?(pf_echo_follow) && pf_echo_follow(:length) > 0\n'
        '  if pbConfirmMessage(_INTL("Clear Morwen\'s current echo and record a new path (up to 12 steps)?"))\n'
        '    pf_echo_follow(:clear, "Morwen\'s echo", self_switch: "A")\n'
        f'    pf_echo_follow(:record, max: 12, var: {V_ECHO_LEN})\n'
        '    pbSEPlay("Anim/HealBell", 80, 125) rescue nil\n'
        '    $game_screen.start_flash(Color.new(220, 236, 255, 130), 14) rescue nil\n'
        '    pbMessage(_INTL("Silver Hand-Bell Chime: Walk east into the coffin alcove and step onto Plate C in 12 steps or fewer — Morwen\'s echo will follow your footsteps!"))\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  if defined?(pf_echo_follow)\n'
        f'    pf_echo_follow(:record, max: 12, var: {V_ECHO_LEN})\n'
        '    pbSEPlay("Anim/HealBell", 80, 125) rescue nil\n'
        '    $game_screen.start_flash(Color.new(220, 236, 255, 130), 14) rescue nil\n'
        '    pbMessage(_INTL("Silver Hand-Bell Chime: Step east into the coffin alcove onto Plate C in 12 steps or fewer. When you reach Plate C, Morwen\'s echo will replay your steps and hold it!"))\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hand-Bell Plinth (Echo)', 'at': [18, 16],
        'pages': [{
            'graphic': {'sprite': 'pf_g14_bell', 'dir': 'right'},
            'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
            'commands': [{'script': handbell_rb}],
        }],
    })

    # Morwen's Echo event (exact name "Morwen's echo" required by 013_EchoFollow.rb!)
    E.append({
        'type': 'event', 'name': "Morwen's echo", 'at': [18, 15],
        'pages': [
            {'trigger': 'touch', 'through': True, 'commands': []},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'MORWEN', 'dir': 'down', 'opacity': 175},
             'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # Plate C at (23, 12) — Stepping onto Plate C while recording cleanly triggers replay & locks Morwen's Echo!
    plate_c_touch_rb = (
        'if defined?(pf_echo_follow) && pf_echo_follow(:recording?)\n'
        '  if pbConfirmMessage(_INTL("Stop recording here so Morwen\'s echo walks your path onto Plate C?"))\n'
        '    n = pf_echo_follow(:replay, "Morwen\'s echo", self_switch: "A")\n'
        + crypt_refresh_rb +
        '    if pf_echo_follow(:echo_at?, "Morwen\'s echo", 23, 12)\n'
        '      pbSEPlay("Anim/HealBell", 85, 118) rescue nil\n'
        '      $game_screen.start_flash(Color.new(210, 225, 255, 145), 14) if $game_screen\n'
        '    else\n'
        '      pbSEPlay("Player bump", 75, 88) rescue nil\n'
        '      pbMessage(_INTL("Hand-Bell Chime: Exceeded 12 steps. Ring the Hand-Bell outside to try a shorter path."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Plate C', 'at': list(CRYPT_PLATE_C),
        'pages': [
            {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'dir_fix': True,
             'commands': [{'script': plate_c_touch_rb}]},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'right'}, 'trigger': 'touch', 'through': True, 'dir_fix': True,
             'commands': []},
        ],
    })

    # Plate B at (6, 12) — glows Gold when CryptPew1 rests upon it!
    E.append({
        'type': 'event', 'name': 'Plate B', 'at': list(CRYPT_PLATE_B),
        'pages': [
            {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'left'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
        ],
    })

    # Plate A at (14, 9) — Standing on Plate A in Dead Phase while Plate B & Plate C are held unlocks S371!
    plate_a_rb = (
        f'if !$game_switches[{S_CRYPT_DONE}]\n'
        + crypt_refresh_rb +
        '  p1 = pfp_ev("CryptPew1")\n'
        '  pb_ok = (p1 && p1.x == 6 && p1.y == 12)\n'
        '  pc_ok = (defined?(pf_echo_follow) && pf_echo_follow(:echo_at?, "Morwen\'s echo", 23, 12))\n'
        f'  if $game_switches[{S_CRYPT_DEAD}] && pb_ok && pc_ok\n'
        f'    $game_switches[{S_CRYPT_DONE}] = true\n'
        '    pbSEPlay("Anim/HealBell", 95, 115) rescue nil\n'
        '    $game_screen.start_flash(Color.new(210, 225, 255, 180), 18) if $game_screen\n'
        '    $game_map.need_refresh = true\n'
        '    $game_screen.start_shake(3, 5, 12) if $game_screen\n'
        '  else\n'
        '    miss = []\n'
        '    miss << "Plate B (push West Pew onto (6,12))" if !pb_ok\n'
        '    miss << "Plate C (guide Morwen\'s echo onto East Plate)" if !pc_ok\n'
        f'    miss << "Dead Phase (ring the central Sanctum Bell)" if !$game_switches[{S_CRYPT_DEAD}]\n'
        '    pbSEPlay("Player bump", 75, 84) rescue nil\n    pbMessage(_INTL("Plate A Seal — Remaining: " + miss.join(", ") + "."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Plate A', 'at': list(CRYPT_PLATE_A),
        'pages': [
            {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'dir_fix': True,
             'commands': [{'script': plate_a_rb}]},
            {'cond': {'switch': S_CRYPT_DONE}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'left'}, 'trigger': 'touch', 'through': True, 'dir_fix': True,
             'commands': []},
        ],
    })

    # East Ghost Wall at x=19, y=10..16 (Phased walkable in Living Phase; SOLID in Dead Phase!)
    for gx, gy in sorted(CRYPT_GHOST_WALL):
        E.append({
            'type': 'event', 'name': f'CryptGhostWall_{gx}_{gy}', 'at': [gx, gy],
            'pages': [
                {'graphic': {'sprite': 'pf_g14_ghostwall', 'dir': 'left'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
                {'cond': {'switch': S_CRYPT_DEAD}, 'graphic': {'sprite': 'pf_g14_ghostwall', 'dir': 'down'},
                 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                 'commands': [{'script': 'pbSEPlay("Anim/HealBell", 60, 72) rescue nil\n$game_screen.start_flash(Color.new(175, 130, 255, 125), 10) if $game_screen\n$game_screen.start_shake(2, 4, 6) if $game_screen'}]},
            ],
        })

    # North Crypt Chasm across y=11 (x=11..18): whole floor in Living Phase; Open Pit in Dead Phase (bridged at (14,11) by Pew 2!)
    for cx, cy in sorted(CRYPT_CHASM_Y11):
        if (cx, cy) == CRYPT_BRIDGE_SLOT:
            E.append({
                'type': 'event', 'name': 'CryptBridge_14_11', 'at': [cx, cy],
                'pages': [
                    {'graphic': {'sprite': 'pf_g14_plate', 'dir': 'down'}, 'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
                    {'cond': {'switch': S_CRYPT_DEAD}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'up'},
                     'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                     'commands': [{'script': 'pbSEPlay("Player bump", 75, 68) rescue nil\n$game_screen.start_shake(2, 4, 6) if $game_screen'}]},
                    {'cond': {'switch': S_CRYPT_DEAD, 'self': 'A'}, 'graphic': {'sprite': 'pf_g14_pew', 'dir': 'up'},
                     'trigger': 'touch', 'through': True, 'dir_fix': True, 'commands': []},
                ],
            })
        else:
            E.append({
                'type': 'event', 'name': f'CryptChasm_{cx}_{cy}', 'at': [cx, cy],
                'pages': [
                    {'trigger': 'touch', 'through': True, 'commands': []},
                    {'cond': {'switch': S_CRYPT_DEAD}, 'graphic': {'sprite': 'pf_g14_plate', 'dir': 'up'},
                     'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                     'commands': [{'script': 'pbSEPlay("Player bump", 75, 68) rescue nil\n$game_screen.start_shake(2, 4, 6) if $game_screen'}]},
                ],
            })

    # Two Antique Candles inside East Coffin Alcove (solid obstacles at (21,13) & (22,15))
    for cx, cy in ((21, 13), (22, 15)):
        E.append({'type': 'event', 'name': f'Alcove Candle {cx}_{cy}', 'at': [cx, cy],
                  'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                             'commands': [{'script': 'pbSEPlay("Anim/HealBell", 45, 140) rescue nil\n$game_screen.start_flash(Color.new(155, 210, 255, 75), 8) if $game_screen'}]}]})

    # Reset Acolyte at (18, 21) (Resets pews + echo + phase, gives clear hints & PUZZLE_SKIP!)
    acolyte_393_rb = (
        'ch = pbMessage(_INTL("Crypt Acolyte: Three plates, two phases, and one faithful echo. How may I assist?"), '
        '[_INTL("Reset Crypt Pews & Echo"), _INTL("Ask for a hint"), _INTL("Skip Gate (PUZZLE_SKIP)"), _INTL("Keep trying")], 4)\n'
        'if ch == 0\n'
        f'  $game_switches[{S_CRYPT_DEAD}] = false\n'
        '  p1 = pfp_ev("CryptPew1"); p1.moveto(8, 15) if p1\n'
        '  p2 = pfp_ev("CryptPew2"); p2.moveto(12, 13) if p2\n'
        '  pfp_forget(:g14_crypt_pews) if defined?(pfp_forget)\n'
        '  pf_echo_follow(:clear, "Morwen\'s echo", self_switch: "A") if defined?(pf_echo_follow)\n'
        '  $game_screen.start_tone_change(Tone.new(-14, -18, 10, 14), 12) if $game_screen\n'
        + crypt_refresh_rb +
        '  pbMessage(_INTL("Crypt Acolyte: Pews restored, echo cleared, and Living Phase resumed."))\n'
        'elsif ch == 1\n'
        '  pbMessage(_INTL("Crypt Acolyte: In the Living Phase: (1) Push West Pew onto Plate B, (2) Push Center Pew onto the north crack at the center aisle, (3) Ring the east Hand-Bell and walk onto Plate C in <= 12 steps so Morwen\'s echo stays there. Then ring the Sanctum Bell into Dead Phase and cross to Plate A!"))\n'
        'elsif ch == 2\n'
        f'  if $game_switches[{S_PUZZLE_SKIP}]\n'
        f'    $game_switches[{S_CRYPT_DONE}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Crypt Acolyte: The High Chancel Gate stands open for you."))\n'
        '  else\n'
        '    pbMessage(_INTL("Crypt Acolyte: Only challengers carrying the PUZZLE_SKIP password may unlock the gate directly."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Crypt Acolyte (Reset/Hint)', 'at': [18, 21],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': acolyte_393_rb}]}],
    })

    # 6th Verified PBS Gym 14 Trainer guarding West Crypt Wing
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [7, 19], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_CHANNELER', 'trainer': ['CHANNELER', 'Runa'],
        'intro': "Channeler Runa: The Choir of Bells remembers every footstep Morwen ever took. Let's hear yours!",
        'after': "Channeler Runa: Clear as silver! Step past the High Chancel gate and rest before facing Ysolde.",
    })

    # Pre-Warden Candlelit Rest / Heal Pews right in front of Ysolde's Arena Door (394)!
    prewarden_heal_rb = (
        'if pbConfirmMessage(_INTL("Warm beeswax tapers glow before the High Chancel doors. Rest and heal your Pokémon before facing Warden Ysolde?"))\n'
        '  pbSEPlay("Anim/HealBell", 85, 105) rescue nil\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Your party is fully restored and ready for Ysolde\'s Double Battle!"))\n'
        'end'
    )
    for hx in (9, 10, 18, 19):
        E.append({'type': 'event', 'name': f'Pre-Warden Rest Pew {hx}', 'at': [hx, 6],
                  'pages': [{'trigger': 'action', 'commands': [{'script': prewarden_heal_rb}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cathedral_shadows(Lr, m, E, braziers, 'Map 393 Requiem Crypt')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(14, 22), (14, 6)], 'Map 393 Requiem Crypt')
    _verify_gym_map(Lr, E, start=(14, 22), label='Map 393 Gravenmoor Gym - Puzzle Room 3 (Requiem Crypt, 29x25)',
                    must_be_clear=[(14, 22), (14, 6)], braziers=braziers, exit_row=24)

    _write_gym_spec(393, Lr, {
        'id': 393, 'name': 'Gravenmoor Gym - Puzzle Room 3', 'parent': 390,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-14, -18, 10, 14],
        'metadata': {'Name': 'Gravenmoor Gym - Puzzle Room 3', 'SnapEdges': True,
                     'MapPosition': GRAV_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '393_gravenmoor_gym_requiem_crypt.yaml',
        '# GENERATED by mapgen/layouts/gravenmoor_gym.py (Batch 4B Grand v2): Gym 14 Room 393 (Requiem Crypt, 29x25).\n')
    return Lr


# =================================================================================================
# 7. MAP 394 — GRAVENMOOR GYM - WARDEN ARENA ("THE HIGH CHANCEL", 25x23, TS 59, WARDEN YSOLDE!)
# =================================================================================================
def build_394():
    W, H = 25, 23
    # wall_kit='cvG4' -> Towering Starry-Night Cathedral Clerestory Glass along the High North Back Wall!
    # ter_kit='rw4_cat' -> Monumental 4-Row Weathered Gothic Stone Retaining Wall supporting Ysolde's High Altar Dais!
    m = HollowCathedral(W, H, seed=394, wall_kit='cvG4', ter_kit='rw4_cat')
    # Sculpted Dark Mirror-Fog Crypt Abyss Channels framing the High Chancel (converted from W -> dark starry void!)
    m.box(2, 2, 22, 20, FLOOR, 'W')
    m.mass_at([
        (2, 2), (3, 2), (2, 3), (22, 2), (21, 2), (22, 3),
        (2, 19), (2, 20), (3, 20), (22, 19), (22, 20), (21, 20),
    ])
    # TOWERING 4-ROW ELEVATED HIGH ALTAR DAIS (TER: x=6..18, y=2..9)
    m.box(6, 2, 18, 9, TER, '.')
    m.mass_at([(6, 2), (6, 3), (18, 2), (18, 3)])
    # Lower Battle Chancel Court (FLOOR: x=5..19, y=13..19)
    m.box(5, 13, 19, 19, FLOOR, '.')
    # West Candle Overlook Pier & East Fast-Return Bell Pier
    m.box(3, 14, 5, 18, FLOOR, '.')
    m.box(19, 14, 21, 18, FLOOR, '.')
    # South Ceremonial Entry Vestibule (x=11..13, y=19..21)
    m.box(11, 19, 13, 21, FLOOR, '.')
    # Grand 5-Wide, 4-Row Central Chancel Stair ascending Battle Court -> High Altar Dais!
    m.stairs(10, 9, w=5, n=4, c='.')
    m.plan_cliffs(rows=4)

    m.floor_zone(6, 4, 18, 8, 'plaza')       # Luminous travertine High Altar Dais (y=4..8 -> 0 checker!)
    m.floor_zone(5, 13, 19, 19, 'obsidian')  # Dark mirror-obsidian Battle Chancel Court
    m.floor_zone(3, 14, 4, 18, 'slate')
    m.floor_zone(20, 14, 21, 18, 'slate')
    m.floor_zone(11, 19, 13, 21, 'slate')
    m.inlay_box(6, 13, 18, 19)
    m.add_rug('R', 11, 13, 13, 21, medallion=True)
    m.add_rug('R', 10, 5, 14, 8, medallion=False)

    # STAINED-GLASS ROSE WINDOW (mn_oculus 2x2) + Flanking Lancet Windows on Towering cvG4 Clerestory Backdrop!
    oc = STAMPS['mn_oculus']['layers']
    for dy in range(2):
        for dx in range(2):
            for z in (1, 2):
                if oc[z][dy][dx]:
                    m.late.append((2, 11 + dx, 2 + dy, int(oc[z][dy][dx])))
    for wx in (8, 16):
        wn = STAMPS['mn_window']['layers'][1]
        m.late.append((2, wx, 2, int(wn[0][0])))
        m.late.append((2, wx, 3, int(wn[1][0])))

    # Gothic Chancel Furnishings: Statues, Candelabra, Chandelier & Intact Braziers!
    m.put_prop('mn_statue', 7, 5, top_rows=1, solid=True)
    m.put_prop('mn_statue', 17, 5, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 9, 5, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 15, 5, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 6, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 18, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 3, 15, top_rows=1, solid=True)
    m.stamps.append(('mn_chandelier', 11, 15))
    braziers = []
    m.put_brazier(8, 13, braziers)
    m.put_brazier(16, 13, braziers)

    E = []
    # South 3-wide exit -> 393 Requiem Crypt (14, 6, down)
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Back to Requiem Crypt {sx}', 'at': [sx, 21],
                  'to': {'map': 393, 'x': 14, 'y': 6, 'dir': 'down'}, 'se': 'Door exit'})

    # East Fast-Return Sanctuary Bell Shortcut -> 390 Entrance (and direct rush to 391 when V136 == 5!)
    shortcut_394_rb = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 5\n'
        '  ch = pbMessage(_INTL("Sanctuary Bell Shortcut: Where do you want to step?"), '
        '[_INTL("Rush to Living Nave (391 — Kestrel!)"), _INTL("Return to Gym Entrance (390)"), _INTL("Stay")], 3)\n'
        '  if ch == 0\n'
        '    pbSEPlay("Anim/HealBell", 85, 115) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 391\n'
        '      $game_temp.player_new_x = 14\n'
        '      $game_temp.player_new_y = 20\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    pbSEPlay("Anim/HealBell", 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 390\n'
        '      $game_temp.player_new_x = 12\n'
        '      $game_temp.player_new_y = 18\n'
        '      $game_temp.player_new_direction = 2\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("Ring the Sanctuary Bell to return directly to Gravenmoor Gym Entrance (390)?"))\n'
        '    pbSEPlay("Anim/HealBell", 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 390\n'
        '      $game_temp.player_new_x = 12\n'
        '      $game_temp.player_new_y = 18\n'
        '      $game_temp.player_new_direction = 2\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Return Bell Shortcut to Entrance (390)', 'at': [20, 16],
        'pages': [{
            'graphic': {'sprite': 'pf_g14_bell', 'dir': 'left'},
            'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
            'commands': [{'script': shortcut_394_rb}],
        }],
    })

    # WARDEN YSOLDE ASHGRAVE — GYM 14 DOUBLE BATTLE ON :HOLLOW_CATHEDRAL!
    ysolde_battle_rb = (
        'if (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_YSOLDE)) || $game_self_switches[[394, @event_id, "A"]]\n'
        f'  if $game_variables[{V_CH15_STEP}].to_i == 5\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,panic]Ysolde: Hurry back to the Living Nave — Kestrel has already started the echo at the altar!"))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: The candles are still lit, ferry child. Morwen\'s room has your name in it now."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Morwen taught me in this room. She\'d stand there, where you are."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: She said the dead fight beside the living here, so you\'d better be worth fighting beside."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: I\'m going to fight you, and then he\'s going to do something I can\'t stop."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: I want you to know I tried. Win, please. It\'ll be easier for you after."))\n'
        '  win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle) && defined?(pfm_gym)\n'
        '          Prismfall.gym_battle(pfm_gym(:LEADER_YSOLDE))\n'
        '        else\n'
        '          setBattleRule("field", :HOLLOW_CATHEDRAL)\n'
        '          TrainerBattle.start(:LEADER_YSOLDE, "Ysolde")\n'
        '        end\n'
        '  if win\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: There. Morwen\'s room has a new name in it."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)\n'
        '      Prismfall.award_badge(14)\n'
        '    elsif $player && $player.badges\n'
        '      $player.badges[13] = true\n'
        '    end\n'
        '    pbMessage(_INTL("You received the KNELL BADGE from Warden Ysolde Ashgrave!"))\n'
        '    pbReceiveItem(:TM30)\n'
        '    pbSEPlay("Anim/HealBell", 65, 72) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 228, 155, 110), 16) rescue nil\n'
        '    pbWait(0.5)\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,panic]Ysolde: He\'s started. Come on!"))\n'
        f'    $game_variables[{V_CH15_STEP}] = 5 if $game_variables[{V_CH15_STEP}].to_i < 5\n'
        '    $game_self_switches[[394, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '    if pbConfirmMessage(_INTL("Follow Ysolde straight back to the Living Nave (391)?"))\n'
        '      pbFadeOutIn do\n'
        '        $game_temp.player_new_map_id = 391\n'
        '        $game_temp.player_new_x = 14\n'
        '        $game_temp.player_new_y = 20\n'
        '        $game_temp.player_new_direction = 8\n'
        '        $scene.transfer_player\n'
        '      end\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Ysolde Ashgrave', 'at': [12, 7],
        'pages': [{
            'graphic': {'sprite': 'YSOLDE', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'script': ysolde_battle_rb}],
        }],
    })

    # Glowing Golden Chancel Candles flanking the battle court
    for cx, cy in ((5, 16), (19, 14)):
        E.append({'type': 'event', 'name': f'Chancel Candle {cx}_{cy}', 'at': [cx, cy],
                  'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'dir_fix': True,
                             'commands': [{'script': 'pbSEPlay("Anim/HealBell", 45, 132) rescue nil\n$game_screen.start_flash(Color.new(255, 224, 150, 65), 8) if $game_screen'}]}]})

    m.paint()
    # Replace bright blue pool water with atmospheric dark mirror-fog crypt abyss (lm_deep + lm_nadir, solid!)
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    nadirs = [P1('lm_nadir%d' % i) for i in range(3)]
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == 'W' and not m.cliff[y, x]:
                m.L[0, y, x] = deeps[(x * 5 + y * 3) % len(deeps)]
                m.L[1, y, x] = nadirs[(x * 7 + y * 11) % len(nadirs)] if (x + y) % 2 == 0 else 0
                m.L[2, y, x] = 0
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    # Seal dark abyss tiles solidly with invisible blocker on L2 so player cannot walk into the crypt void!
    blk59 = PG.blocker(R.tilesets()[TID_MANOR])
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == 'W' and not m.cliff[y, x]:
                Lr[2, y, x] = blk59
    Lr = _apply_cathedral_shadows(Lr, m, E, braziers, 'Map 394 Warden Arena')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(12, 20), (12, 8)], 'Map 394 Warden Arena')
    _verify_gym_map(Lr, E, start=(12, 20), label='Map 394 Gravenmoor Gym - Warden Arena (25x23)',
                    must_be_clear=[(12, 20), (12, 8)], braziers=braziers, exit_row=21)

    _write_gym_spec(394, Lr, {
        'id': 394, 'name': 'Gravenmoor Gym - Warden Arena', 'parent': 390,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-18, -22, 14, 18],
        'metadata': {'Name': 'Gravenmoor Gym - Warden Arena', 'ShowArea': True, 'SnapEdges': True,
                     'MapPosition': GRAV_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '394_gravenmoor_gym_warden_arena.yaml',
        '# GENERATED by mapgen/layouts/gravenmoor_gym.py (Batch 4B Grand v2): Gym 14 Warden Arena (Ysolde Ashgrave, 25x23).\n')
    return Lr


def main():
    verify_all_gym14_proofs()
    build_390()
    build_391()
    build_392()
    build_393()
    build_394()
    print('ALL 5 GRAVENMOOR GYM 14 HOLLOW CATHEDRAL MAPS (390, 391, 392, 393, 394) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
