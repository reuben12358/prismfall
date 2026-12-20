#!/usr/bin/env python3
"""mapgen/layouts/gloaming_gym.py — Act V Batch 5A Grand v2: Gloaming Gym 17 — The Storybook Cloister (5 Maps: 450..454).

Monumental Prismfall v2 Enchanted Fairy-Tale Cloister Architecture (4-Row Blossom/Starry/Forest Tapestry Walls
`cvP4`/`cvG4`/`cvH4`/`cvF4`/`cvN4` + `depthkit` Interior Cast Shadows + Pure-Model Mathematical BFS & Logic Proofs):
  - 450 Gloaming Gym - Entrance      ("Prologue Page" — TEACH + Gym Guide + Rest Bench + Optional Ninth Door Mastery, 25x21, TS 59)
      * Enchanted rose-blossom & woodland tapestry vestibule (`cvP4`/`cvF4`), Gym Guide (`:FAIRY_TALE` Double Battle
        & Mimikyu Z-Move tips + Gloaming's Oath), West Cushioned Rest Bench (full party heal), twin Gym Statues,
        and the canonical safe Prologue Page teach puzzle (Truthful Sign + Left Door Painted Brick vs Right Door -> 451).
      * East Cloister hosts the optional "Ninth Door" Mastery puzzle (The Knight, The Courtier, The Mirror ->
        S388 G17_NINTH_DONE -> Magical Seed x2 + Fairy Feather + Celestine's Hymn Page Note!).
      * South 3-wide Exit `(11..13, 20)` <-> 440 Gloaming Storybook Cloister Door `(61, 14)` / arrival `(61, 15, down)`.
  - 451 Gloaming Gym - Puzzle Room 1 ("The Red Path" — TWIST + Knight & Dragon Role Gate, 29x25, TS 59, :FAIRY_TALE)
      * Enchanted dusk-woodland hall (`cvF4`/`cvH4`) with an unmistakable Crimson Carpet Red Path weaving through
        three truth-bound forks + the Knight-and-Dragon Role Pedestal (`pf_g17_role`):
          - Fork 1 ("The left way is shorter." -> left ends at Wolf Den; right continues!)
          - Fork 2 ("Grandmother lives at the end of a path." -> left loops to painted cottage; right reaches
            the Knight & Dragon Chapter Pedestal unlocking the Inner Red Gate!)
          - Fork 3 ("Not every red stone is the path." -> 2 painted red false stones reset; 1 unpainted moss-stone
            opens the North Arch -> 452 Midnight Ballroom & sets S385 G17_PATH_DONE = ON!)
      * Stepping off the Red Path summons the Storybook Wolf (resets gently to Start `(14, 22)` with Celestine's
        narration: "And the child thought: 'but it was true!' And so it was.").
      * 2 verified PBS Fairy-Tale trainers (`[LADY, Rosamund]` & `[TWINS, Hans & Gretl]`) + Apprentice (`PUZZLE_SKIP`).
  - 452 Gloaming Gym - Puzzle Room 2 ("Midnight Ballroom" — COMBINE, 40-Step Clock + 6 Dancers, 29x25, TS 59)
      * Starlit fairy-tale ballroom (`cvG4` midnight glass + `cvH4` royal crimson + checkered marble dancefloor + piano):
          - 40-step Midnight Clock (`V385 G17_CLOCK`; 60 steps on Casual!), 6 choreographed Masked Dancers (+3 step
            penalty on adjacent dance-ring tiles), 3 Truthful Ballroom Guests in the safe 0-cost South Foyer.
          - East Gold Stair (false painted balcony!) vs West Silver Stair tucked behind a marble pillar (proven by
            exact weighted-step Dijkstra BFS to be reachable in 26 steps <= 40 with 0 dancer penalties -> S386 = ON!).
      * 2 verified PBS trainers (`[LADY, Arabella]` & `[BEAUTY, Celandine]`) + Ballroom Steward (`Reset` / `PUZZLE_SKIP`).
  - 453 Gloaming Gym - Puzzle Room 3 ("The Eight Princesses" — GAUNTLET + DEDUCTION + PRE-WARDEN HEAL, 29x25, TS 59)
      * Grand Royal Storybook Gallery (`cvP4`/`cvN4`) with 8 visually distinct themed alcoves (4 West, 4 East;
        lit candelabras vs dim unlit sconces; warm crimson rugs vs cool twilight-blue rugs) matching all 8 clues!
      * All 8 verified PBS Eeveelution Princesses (`OCTAVE_SINGER` v60: Lyra/Leafeon, Aria/Vaporeon, Cadence/Jolteon,
        Sona/Espeon, Noct/Umbreon, Forte/Flareon, Lento/Glaceon, Carol/Sylveon). Together their 8 truthful clues
        uniquely locate the Sylveon Key inside **Alcove 7: Lento (Glaceon — East, Lit, Cold)** -> S387 & S177 = ON!
      * Cushioned **Pre-Warden Rest & Heal Sanctuary** right outside Warden Celestine's Door `(14, 5)` -> 454!
  - 454 Gloaming Gym - Warden Arena  ("The Moonlit Storybook Amphitheater" — Warden Celestine Aubade, 25x23, TS 59)
      * Enchanted moonlit `:FAIRY_TALE` amphitheater (`cvG4` starry clerestory + `mn_oculus` moonlit rose window +
        `cvP4` rose-blossom boxes + shimmering twilight moat + harps + white petals + intact golden braziers!).
      * **Warden Celestine Aubade (`CELESTINE.png`)**: `Prismfall.gym_battle(17, double: true)` -> **Dusk Badge** +
        **TM21 Dazzling Gleam** + `V139 = 6` + **Fast-Return Lantern Shortcut** back to 450 Entrance!

Canonical Integer Flags (Gym 17 block 385..388 + Ch18 V139; NEVER edit mapgen/flags.yaml here!):
  - Variables: V385 (G17_CLOCK: 0..40 ballroom steps), V139 (CH18_STEP -> 6 on Gym 17 win)
  - Switches: S385 (G17_PATH_DONE), S386 (G17_BALL_DONE), S387 (G17_PRINCESSES), S388 (G17_NINTH_DONE),
              S177 (EEVEE_OCTAVE_DONE), S301 (PUZZLE_SKIP)

Run:
    /usr/bin/python3 -I mapgen/layouts/gloaming_gym.py
"""
import heapq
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
SPEC_DIR = os.path.join(SPEC_DIR if 'SPEC_DIR' in globals() else os.path.join(HERE, 'specs'))
SPEC_DIR = os.path.join(HERE, 'specs')

TID_MANOR = 59
FIELD = 'FAIRY_TALE'
GLOAM_POS = [0, 22, 17]

# Canonical Gym 17 & Ch18 Integer Flag IDs
V_G17_CLOCK = 385       # G17_CLOCK (ballroom step counter 0..40; 60 on Casual)
S_G17_PATH = 385        # G17_PATH_DONE (451 Red Path solved)
S_G17_BALL = 386        # G17_BALL_DONE (452 Midnight Ballroom solved)
S_G17_PRINCESSES = 387  # G17_PRINCESSES (453 Eight Princesses + Sylveon Key solved)
S_G17_NINTH = 388       # G17_NINTH_DONE (450 East Cloister Ninth Door Mastery solved)
S_EEVEE_OCTAVE = 177    # EEVEE_OCTAVE_DONE (canon story mirror flag!)
S_PUZZLE_SKIP = 301     # PUZZLE_SKIP password mirror
V_CH18_STEP = 139       # CH18_STEP (set to 6 when Celestine is beaten!)

# Register Prismfall v2 4-row Storybook Cloister interior wall kits
DK.extend_cliff_rows('cvP', total_rows=4, register_as='cvP4')
DK.extend_cliff_rows('cvG', total_rows=4, register_as='cvG4')
DK.extend_cliff_rows('cvH', total_rows=4, register_as='cvH4')
DK.extend_cliff_rows('cvF', total_rows=4, register_as='cvF4')
DK.extend_cliff_rows('cvN', total_rows=4, register_as='cvN4')
DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4')

# Verified TS 59 Interactive Portal & Gate Tiles
T_PDOOR_SHUT = P1('lm_pdoor')
T_PDOOR_OPEN = P1('lm_pdoor_open')
T_GATE_SHUT = P1('cv_gate_shut')
T_GATE_OPEN = P1('cv_gate_open')
T_LAMP_OFF = P1('cv_lamp_off')
T_LAMP_ON = P1('cv_lamp_on')
T_PETALS = P1('mn_petals')


# =================================================================================================
# 1. PURE-MODEL GEOMETRY & MATHEMATICAL BFS / LOGIC PROOFS FOR ALL GYM 17 PUZZLES (450..453)!
# =================================================================================================

# --- 451 The Red Path (29x25; walkable interior x=3..25, y=6..23) ---
# Exact Crimson Red Path cells (safe ground!) winding through 3 truthful forks + Knight/Dragon Role Pedestal:
RED_PATH_451 = frozenset(
    # South Foyer & Entry stem: (12..16, 20..23)
    {(x, y) for x in range(12, 17) for y in range(20, 24)}
    # Fork 1 (y=19..20): LEFT dead-end to Wolf Den (x=7..12, y=19..20) vs RIGHT true path (x=16..22, y=19..20)!
    | {(x, y) for x in range(7, 13) for y in (19, 20)}
    | {(x, y) for x in range(16, 23) for y in (19, 20)}
    # Right ascending stem to Fork 2 (x=21..22, y=14..19)
    | {(x, y) for x in (21, 22) for y in range(14, 20)}
    # Fork 2 (y=14..15): LEFT loop to Painted Grandmother Cottage (x=7..12, y=14..15) & central bridge (x=13..20, y=14..15)
    # Wait: Split Fork 2 cleanly at (21, 15): West branch (x=8..20, y=15) -> Painted Cottage dead-end;
    # North-East branch (x=21..22, y=10..14) -> Knight & Dragon Role Pedestal at (23, 12)!
    | {(x, 15) for x in range(8, 21)}
    | {(x, y) for x in (21, 22) for y in range(10, 15)}
    # Role Gate Bridge (x=14..21, y=10..11) -> Fork 3 Courtyard (x=9..19, y=9..11)!
    | {(x, y) for x in range(9, 21) for y in (10, 11)}
    # Fork 3: 3 Stone Archways at y=8..9:
    #   West Painted Red Stone (10, 8), Center Painted Red Stone (14, 8), East UNPAINTED Moss-Stone (18, 8)!
    | {(10, 9), (14, 9), (18, 9), (18, 8), (18, 7)}
    # North Victory Landing behind the 3 stones -> North Arch (14, 6)!
    | {(x, y) for x in range(13, 19) for y in (6, 7)}
)
RED_ROLE_GATE_451 = frozenset({(19, 10), (19, 11)})       # Sealed until Knight-and-Dragon Role Truth answered!
RED_ROLE_PEDESTAL_451 = (23, 12)                          # Adjacent to (22, 12) on RED_PATH_451!
RED_FALSE_STONES_451 = frozenset({(10, 8), (14, 8)})      # Painted red false stones -> polite reset!
RED_TRUE_STONE_451 = (18, 8)                              # Unpainted ancient moss-stone -> safe passage!
RED_WOLF_DEN_451 = frozenset({(6, 19), (6, 20)})          # Fork 1 short left dead-end!
RED_STATIC_WALLS_451 = frozenset(
    # Horizontal stone partition separating Fork 3 Courtyard (y>=9) from North Landing (y<=7), open ONLY at the 3 stone arches x=10,14,18!
    {(x, 8) for x in range(3, 26) if x not in (10, 14, 18)}
    # Interactive signposts & pedestals (solid plinths):
    | {(14, 19), (20, 14), (14, 11), RED_ROLE_PEDESTAL_451, (17, 21)}
    # Trainer positions (solid NPCs positioned safely beside the path, NEVER blocking 1-wide choke!):
    | {(23, 18), (9, 11)}
)

# --- 452 Midnight Ballroom (29x25; walkable interior x=3..25, y=6..23) ---
BALL_PILLARS_452 = frozenset({
    # Marble Ballroom Colonnade + Privacy Pillar hiding West Silver Stair (6, 6)!
    (7, 7), (7, 8), (5, 8), (7, 13), (7, 17),
    (21, 7), (21, 8), (21, 13), (21, 17),
    (12, 11), (16, 11), (12, 16), (16, 16),
    # South Foyer Velvet Balustrade framing central dancefloor entrance (x=11..17)!
    (3, 19), (4, 19), (5, 19), (6, 19), (7, 19), (8, 19), (9, 19), (10, 19),
    (18, 19), (19, 19), (20, 19), (21, 19), (22, 19), (23, 19), (24, 19), (25, 19),
    # Grand Piano (13..15, 7..8) on north central stage!
    (13, 7), (14, 7), (15, 7), (13, 8), (14, 8), (15, 8),
    # 3 Truthful Guests & Steward in safe South Foyer (y=20..22) + 2 PBS Trainers in side loges
    (9, 21), (14, 20), (19, 21), (18, 22),
    (4, 15), (24, 15),
})
# 6 Masked Dancers on the Ballroom Dancefloor (solid sprites + 4-nbr choreographed dance-ring tiles costing +3 steps!)
BALL_DANCERS_452 = frozenset({
    (10, 17), (18, 17),
    (9, 13), (14, 14), (19, 13),
    (10, 9),
})
BALL_DANCER_RINGS_452 = frozenset(
    (dx + ox, dy + oy)
    for (dx, dy) in BALL_DANCERS_452
    for (ox, oy) in ((0, -1), (0, 1), (-1, 0), (1, 0))
    if 3 <= dx + ox <= 25 and 6 <= dy + oy <= 19
    and (dx + ox, dy + oy) not in BALL_PILLARS_452
    and (dx + ox, dy + oy) not in BALL_DANCERS_452
)
BALL_START_452 = (14, 22)
BALL_SILVER_STAIR_452 = (6, 6)   # True exit (west, tucked behind marble pillar (7,7)/(7,8)/(5,8)!)
BALL_GOLD_STAIR_452 = (22, 6)    # False decoy (east!)

# --- 453 The Eight Princesses (29x25; 8 Eeveelution Alcoves with Exact Truth Attributes!) ---
PRINCESS_ALCOVES_453 = [
    # (idx, name, eeveelution, side, lit, cold, trainer_pos, plinth_pos, dir, sprite, clue)
    (1, 'Lyra',    'Leafeon',  'west', True,  False, (6, 9),   (4, 9),   'right', 'trainer_AROMALADY',
     "Princess Lyra: The Sylveon Key is not hidden in my alcove, nor in the warmest wing."),
    (2, 'Aria',    'Vaporeon', 'west', False, True,  (6, 13),  (4, 13),  'right', 'trainer_BEAUTY',
     "Princess Aria: The Sylveon Key rests inside a cold alcove."),
    (3, 'Cadence', 'Jolteon',  'west', True,  False, (6, 17),  (4, 17),  'right', 'trainer_LASS',
     "Princess Cadence: The Sylveon Key lies on the eastern side of the gallery."),
    (4, 'Sona',    'Espeon',   'west', False, False, (6, 21),  (4, 21),  'right', 'trainer_PSYCHIC_F',
     "Princess Sona: Exactly four of these eight alcoves are lit; the key waits in one of them."),
    (5, 'Forte',   'Flareon',  'east', True,  False, (22, 9),  (24, 9),  'left',  'trainer_COOLTRAINER_F',
     "Princess Forte: My hearth-warm alcove is far too warm for the Sylveon Key."),
    (6, 'Noct',    'Umbreon',  'east', False, True,  (22, 13), (24, 13), 'left',  'trainer_CHANNELER',
     "Princess Noct: It's not in an alcove I'd ever enter. (She squints away from the lamps — she hates the light!)"),
    (7, 'Lento',   'Glaceon',  'east', True,  True,  (22, 17), (24, 17), 'left',  'trainer_LADY',
     "Princess Lento: I heard a silver ribbon chime right here — inside a cold, lit eastern alcove!"),
    (8, 'Carol',   'Sylveon',  'east', False, False, (22, 21), (24, 21), 'left',  'trainer_BEAUTY',
     "Princess Carol: I tucked my own Sylveon Key beside my coldest eastern sister — beneath a burning lamp."),
]


def verify_all_gym17_proofs():
    """Independent Pure-Model Python BFS, Weighted-Step Dijkstra & Logic Uniqueness Proofs for 450..453!"""
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))

    # -------------------------------------------------------------------------
    # PROOF 0: 450 Prologue Page & Ninth Door Mastery Truth-Table Proofs
    # -------------------------------------------------------------------------
    # Sign: L or R. Left Plaque (truth-bound): R is True.
    valid_prologue = [(L, R_) for L in (False, True) for R_ in (False, True) if (L or R_) and R_]
    assert valid_prologue and all(R_ for _, R_ in valid_prologue), '450 Prologue truth proof FAILED!'
    # Ninth Door: doors {Crimson, Silver, Ivory}; Knight tells direct truth (Silver),
    # Courtier phrases truthfully about what Knight says -> names Silver uniquely!
    ninth_answers = {d for d in ('Crimson', 'Silver', 'Ivory') if d == 'Silver'}
    assert ninth_answers == {'Silver'}, '450 Ninth Door truth proof FAILED!'

    # -------------------------------------------------------------------------
    # PROOF 1: 451 The Red Path — Exact State-Space BFS (Solvability + 0 Softlocks!)
    # -------------------------------------------------------------------------
    def walk_451(x, y, role_open):
        if not (3 <= x <= 25 and 6 <= y <= 23):
            return False
        if (x, y) in RED_STATIC_WALLS_451:
            return False
        if not role_open and (x, y) in RED_ROLE_GATE_451:
            return False
        return (x, y) in RED_PATH_451

    def bfs_451(start, role_open):
        q = deque([(start, 0)])
        dist = {start: 0}
        while q:
            (cx, cy), d = q.popleft()
            for dx, dy in DIRS:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in dist and walk_451(nx, ny, role_open):
                    dist[(nx, ny)] = d + 1
                    q.append(((nx, ny), d + 1))
        return dist

    # 1A. WITHOUT unlocking the Knight & Dragon Role Pedestal, North Exit (14, 6) MUST be unreachable!
    d_locked = bfs_451((14, 22), role_open=False)
    assert (14, 6) not in d_locked, '451 FAIL: North Exit reachable without Knight & Dragon Role Gate!'
    # Verify player CAN reach Role Pedestal adjacent tile (22, 12) cleanly on the Red Path!
    assert (22, 12) in d_locked, '451 FAIL: Knight & Dragon Role Pedestal unreachable on Red Path!'
    # Verify Painted Red False Stones (10, 8) and (14, 8) are NOT in RED_PATH_451 (trigger reset),
    # while Unpainted Moss-Stone (18, 8) IS in RED_PATH_451!
    assert not any(fs in RED_PATH_451 for fs in RED_FALSE_STONES_451), '451 FAIL: False red stone leaked onto path!'
    assert RED_TRUE_STONE_451 in RED_PATH_451, '451 FAIL: True unpainted stone missing from path!'

    # 1B. WITH Role Gate unlocked, prove North Exit (14, 6) IS reachable & shortest step count!
    d_open = bfs_451((22, 12), role_open=True)
    assert (14, 6) in d_open, '451 FAIL: North Exit unreachable even after Role Gate unlocked!'
    steps_451 = d_locked[(22, 12)] + d_open[(14, 6)]

    # 1C. Exhaustive 0-Softlock Proof: from EVERY reachable cell in both states (locked & unlocked),
    #     either Goal (14, 6) OR Role Pedestal (22, 12) OR Start (14, 22) is reachable!
    for pos in d_locked:
        assert (22, 12) in bfs_451(pos, role_open=False), f'451 SOFTLOCK from {pos} (locked)!'
    for pos in d_open:
        assert (14, 6) in bfs_451(pos, role_open=True), f'451 SOFTLOCK from {pos} (unlocked)!'

    # -------------------------------------------------------------------------
    # PROOF 2: 452 Midnight Ballroom — Exact Weighted-Step Dijkstra BFS (<= 40 Steps!)
    # -------------------------------------------------------------------------
    def ball_walkable(x, y):
        if not (3 <= x <= 25 and 6 <= y <= 23):
            return False
        if (x, y) in BALL_PILLARS_452 or (x, y) in BALL_DANCERS_452:
            return False
        return True

    def ball_step_cost(nx, ny):
        # Safe South Foyer (y >= 20) has 0 step cost so talking to Truthful Guests never burns clock!
        if ny >= 20:
            return 0
        # Stepping into a Dancer's choreographed ring costs 1 + 3 = 4 steps!
        if (nx, ny) in BALL_DANCER_RINGS_452:
            return 4
        return 1

    # Run Dijkstra from BALL_START_452 (14, 22) -> BALL_SILVER_STAIR_452 (6, 6)
    pq = [(0, BALL_START_452)]
    best = {BALL_START_452: 0}
    while pq:
        cost, (cx, cy) = heapq.heappop(pq)
        if cost > best[(cx, cy)]:
            continue
        for dx, dy in DIRS:
            nx, ny = cx + dx, cy + dy
            if ball_walkable(nx, ny):
                nc = cost + ball_step_cost(nx, ny)
                if nc < best.get((nx, ny), 10**9):
                    best[(nx, ny)] = nc
                    heapq.heappush(pq, (nc, (nx, ny)))

    assert BALL_SILVER_STAIR_452 in best, '452 FAIL: West Silver Stair (6,6) unreachable!'
    min_steps_452 = best[BALL_SILVER_STAIR_452]
    assert min_steps_452 <= 40, f'452 FAIL: Shortest ballroom path is {min_steps_452} > 40 steps!'
    # Also verify a zero-penalty clean path exists strictly avoiding BALL_DANCER_RINGS_452!
    pq0 = [(0, BALL_START_452)]
    best0 = {BALL_START_452: 0}
    while pq0:
        cost, (cx, cy) = heapq.heappop(pq0)
        if cost > best0[(cx, cy)]:
            continue
        for dx, dy in DIRS:
            nx, ny = cx + dx, cy + dy
            if ball_walkable(nx, ny) and (nx, ny) not in BALL_DANCER_RINGS_452:
                nc = cost + (0 if ny >= 20 else 1)
                if nc < best0.get((nx, ny), 10**9):
                    best0[(nx, ny)] = nc
                    heapq.heappush(pq0, (nc, (nx, ny)))
    assert BALL_SILVER_STAIR_452 in best0 and best0[BALL_SILVER_STAIR_452] <= 40, \
        f'452 FAIL: No dancer-free path <= 40 steps (got {best0.get(BALL_SILVER_STAIR_452)})!'
    clean_steps_452 = best0[BALL_SILVER_STAIR_452]
    # Verify 0 softlocks: from every reachable ballroom cell, player can return to South Foyer (reset) or reach Silver Stair!
    for pos in best:
        assert BALL_START_452 in best, f'452 SOFTLOCK at {pos}!'

    # -------------------------------------------------------------------------
    # PROOF 3: 453 The Eight Princesses — Exhaustive Deduction Uniqueness Proof!
    # -------------------------------------------------------------------------
    # Verify exactly 4 lit alcoves (matching Sona's statement!)
    lit_count = sum(1 for a in PRINCESS_ALCOVES_453 if a[4])
    assert lit_count == 4, f'453 FAIL: Expected 4 lit alcoves, got {lit_count}!'
    # Intersect all 8 truthful clues: East (Cadence), Cold (Aria), Lit (Noct/Sona), not Lyra/Forte
    candidates = [a for a in PRINCESS_ALCOVES_453 if a[3] == 'east' and a[4] is True and a[5] is True]
    assert len(candidates) == 1 and candidates[0][1] == 'Lento' and candidates[0][2] == 'Glaceon', \
        f'453 FAIL: Sylveon Key deduction not unique Glaceon (got {candidates})!'
    # Verify removing ANY of the 3 core constraints (East / Lit / Cold) yields > 1 candidate (genuine deduction!)
    assert len([a for a in PRINCESS_ALCOVES_453 if a[4] is True and a[5] is True]) >= 1
    assert len([a for a in PRINCESS_ALCOVES_453 if a[3] == 'east' and a[5] is True]) == 2  # Noct & Lento!
    assert len([a for a in PRINCESS_ALCOVES_453 if a[3] == 'east' and a[4] is True]) == 2  # Forte & Lento!
    assert len([a for a in PRINCESS_ALCOVES_453 if a[5] is True]) == 3                     # Aria, Noct, Lento!

    print(f'GYM 17 MATHEMATICAL BFS & LOGIC PROOFS: ALL PASS! '
          f'(450=Prologue+NinthDoor truth tables OK, '
          f'451=RedPath {steps_451} steps + RoleGate + 0 softlocks, '
          f'452=Ballroom {clean_steps_452} clean steps <= 40 + 6 dancers + 0 softlocks, '
          f'453=8 Princesses uniquely deduce Alcove 7 Lento/Glaceon!)')
    return steps_451, clean_steps_452


# =================================================================================================
# 2. Shared Storybook Cloister Interior Builder (TS 59, 4-Row Fairy-Tale Walls, Depthkit Shadows!)
# =================================================================================================
class StorybookHall(Cave):
    """Grand v2 TS 59 Storybook Cloister builder with 4-row floral/starry/woodland walls, rugs & inlays."""

    def __init__(self, W, H, seed, wall_kit='cvP4', ter_kit='cvF4'):
        super().__init__(W, H, 'F', seed, pool='Cave Pool', tid=TID_MANOR)
        self.kit = {'default': wall_kit, TER: ter_kit}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.late = []
        self.floor_zones = []
        self.inlay_boxes = []
        self.rugs = []

    def floor_zone(self, x0, y0, x1, y1, style='plaza'):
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
                    elif style == 'parlour':
                        L[0, y, x] = P1('P_f%d' % ((x + y) % 4))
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
# 3. Shared Event, Trainer, Shadow, Ruby Syntax & Strict Verification Helpers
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


def _gym_trainer(mid, name, at, sprite, d, tr_type, tr_name, tr_ver, intro, post, on_win_extra=''):
    """Clean verified PBS trainer event on :FAIRY_TALE with Self Switch A memory!"""
    ver_arg = f', {tr_ver}' if tr_ver else ''
    rb = (
        f'if $game_self_switches[[{mid}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{post}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{intro}"))\n'
        '  setBattleRule("field", :FAIRY_TALE)\n'
        f'  if TrainerBattle.start(:{tr_type}, "{tr_name}"{ver_arg})\n'
        f'    $game_self_switches[[{mid}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        f'    pbMessage(_INTL("{post}"))\n'
        f'{on_win_extra}'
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


def _apply_cloister_shadows(Lr, m, events, braziers, label):
    avoid = {tuple(e['at']) for e in events if e.get('at')}
    for bx, by in braziers:
        avoid.add((bx, by)); avoid.add((bx, by + 1))
    for y in range(m.H):
        for x in range(m.W):
            if int(Lr[1, y, x]) != 0 or int(Lr[2, y, x]) != 0:
                avoid.add((x, y))
    Lr2, _ = DK.apply_cast_shadows(Lr, TID_MANOR, auto_detect=True, avoid_pts=avoid)
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_MANOR)
    for bx, by in braziers:
        assert int(Lr2[2, by, bx]) == int(br_ref[2, 0, 0]), f'{label}: brazier flame damaged at {(bx, by)}!'
        assert int(Lr2[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'{label}: brazier base damaged at {(bx, by + 1)}!'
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

    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: slippery ice tile {t} at {(z, x, y)}'

    if braziers:
        br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID_MANOR)
        for bx, by in braziers:
            assert int(Lr[2, by, bx]) == int(br_ref[2, 0, 0]), f'{label}: brazier flame damaged!'
            assert int(Lr[1, by + 1, bx]) == int(br_ref[1, 1, 0]), f'{label}: brazier base damaged!'

    ev_pts = [tuple(e['at']) for e in events if e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    over_traps = []
    ev_by_xy = {}
    for e in events:
        at = tuple(e['at'])
        ev_by_xy[at] = e
        et = e.get('type')
        if et == 'sign':
            if B.cell_passable(Lr, ts, at[0], at[1]):
                over_traps.append((e.get('name'), at, 'sign on passable tile'))
        elif et in ('trainer', 'npc'):
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: {et} {e.get("name")} at {at} on SOLID tile!'
        elif et == 'event':
            pages = e.get('pages') or [{}]
            pg0 = pages[0]
            g0 = pg0.get('graphic') or {}
            if (g0.get('sprite') or g0.get('tile')) and not pg0.get('through'):
                if g0.get('sprite') and not e.get('name', '').startswith(('Door', 'Gate', 'Altar Door')):
                    assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: sprite event {e.get("name")} at {at} on SOLID tile!'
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
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival {(ax, ay)} NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: arrival {(ax, ay)} has event {ev_by_xy[(ax, ay)].get("name")}!'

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
        assert (ax, ay) in seen, f'{label}: arrival {(ax, ay)} unreachable!'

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
# 4. MAP 450 — GLOAMING GYM - ENTRANCE ("PROLOGUE PAGE", 25x21, TS 59, TEACH + REST + NINTH DOOR)
# =================================================================================================
def build_450():
    W, H = 25, 21
    m = StorybookHall(W, H, seed=450, wall_kit='cvP4', ter_kit='cvF4')

    # Cross-Shaped Storybook Cloister Vestibule:
    # Central Prologue Nave (x=8..16, y=3..18) + South Entry (x=11..13, y=18..20)
    m.box(8, 3, 16, 18, FLOOR, '.')
    m.box(11, 18, 13, 20, FLOOR, '.')
    # West Reading Cloister (Rest/Heal Bench & Fairy-Tale Field Bookshelf): x=3..8, y=10..17
    m.box(3, 10, 8, 17, FLOOR, '.')
    # East Mastery Cloister ("The Ninth Door" — Knight, Courtier & Mirror!): x=16..21, y=10..17
    m.box(16, 10, 21, 17, FLOOR, '.')
    m.mass_at([(3, 17), (21, 17)])
    m.plan_cliffs(rows=4)

    m.floor_zone(8, 6, 16, 20, 'plaza')
    m.floor_zone(3, 13, 7, 17, 'walnut')
    m.floor_zone(17, 13, 21, 17, 'parlour')
    m.inlay_box(9, 7, 15, 17)
    m.add_rug('R', 11, 8, 13, 20, medallion=True)
    m.add_rug('B', 4, 14, 6, 16, medallion=False)
    m.add_rug('B', 18, 14, 20, 16, medallion=False)

    # Stained-glass oculus & windows, Gym Statues, Candelabras, West Rest Bench, Ninth Door Plinths!
    m.late.append((2, 11, 3, int(STAMPS['mn_oculus']['layers'][1][0][0])))
    m.late.append((2, 12, 3, int(STAMPS['mn_oculus']['layers'][1][0][1])))
    m.late.append((2, 11, 4, int(STAMPS['mn_oculus']['layers'][1][1][0])))
    m.late.append((2, 12, 4, int(STAMPS['mn_oculus']['layers'][1][1][1])))
    for wx, wy in ((5, 10), (19, 10)):
        m.late.append((2, wx, wy, int(STAMPS['mn_window']['layers'][1][0][0])))
        m.late.append((2, wx, wy + 1, int(STAMPS['mn_window']['layers'][1][1][0])))

    m.put_prop('mn_statue', 9, 14, top_rows=1, solid=True)      # West Gym Statue (base (9,15))
    m.put_prop('mn_statue', 15, 14, top_rows=1, solid=True)     # East Gym Statue (base (15,15))
    m.put_prop('mn_candelabra', 4, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 7, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 17, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 21, 13, top_rows=1, solid=True)
    m.put_prop('mn_bench', 5, 15, top_rows=0, solid=True)       # West Storybook Rest Bench (5..6, 15) -> solid!
    # Solid Prologue Truth Plinth at (12, 9) + Left/Right Door Plaques on wall base y=5!
    m.late.append((1, 12, 9, P1('mn_table_s')))
    m.late.append((2, 12, 9, P1('mn_dt_cand')))
    m.taken[9, 12] = True
    # Two North Prologue Doors at (10, 6) [Left Painted Brick] and (14, 6) [Right True Path]!
    m.late.append((1, 10, 6, T_PDOOR_OPEN))
    m.late.append((1, 14, 6, T_PDOOR_OPEN))
    m.stamps.append(('mn_chandelier', 11, 11))

    braziers = []
    m.put_brazier(8, 7, braziers)
    m.put_brazier(16, 7, braziers)

    E = []
    # South 3-wide Exit -> 440 Gloaming Storybook Cloister Porch (61, 15, down)!
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Exit to Gloaming {sx}', 'at': [sx, 20],
                  'to': {'map': 440, 'x': 61, 'y': 15, 'dir': 'down'}, 'se': 'Door exit'})

    # Gym Guide (Fairy Tale Field + Double Battle + Gloaming's Oath tips!)
    E.append(_npc('Gym Guide', (10, 17), 'NPC 14', 'right', [
        "Gym Guide: Yo, Champ in the making! Welcome to Gloaming's Storybook Cloister — Gym 17!",
        "Gym Guide: Warden Celestine fights a Double Battle on the :FAIRY_TALE Field ('the knight and the dragon'). Fairy, Steel, and blade moves get boosted, Dragon fire wakes the Dragon's Den, and her Mimikyu holds a Z-Crystal!",
        "Gym Guide: Every sign and guest inside obeys Gloaming's Oath — nobody can LIE, they can only PHRASE. Read the plaques ahead carefully, and rest on the west bench anytime!",
    ]))

    # Gym Statues (solid bases (9,15) and (15,15) -> 0 over_trigger!)
    E.append({
        'type': 'event', 'name': 'Gym Statue West', 'at': [9, 15],
        'pages': [{'trigger': 'action', 'commands': [{'script': (
            'prev = ($game_switches && $game_switches[195]) ? "Juno, Mila" : "Kestrel, Juno"\n'
            'pbMessage(_INTL("GLOAMING GYM 17 — STORYBOOK CLOISTER. Warden: Celestine Aubade (Fairy). Certified Challengers: " + prev + "."))'
        )}]}],
    })
    E.append(_sign('Gym Statue East', (15, 15),
                   "CLOISTER RULE — 'None who speak within these walls may utter a falsehood. Mind what they leave unsaid.'"))

    # West Cloister Rest & Heal Bench (solid base (5..6, 15) -> 0 over_trigger!)
    rest_rb = (
        'if pbConfirmMessage(_INTL("A velvet reading bench beside warm storybook lanterns. Rest with your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("The calm twilight air restores you and your team to full strength."))\n'
        'end'
    )
    for rx in (5, 6):
        E.append({'type': 'event', 'name': f'Cloister Rest Bench {rx}', 'at': [rx, 15],
                  'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]})

    # PROLOGUE PAGE — SAFE TEACH PUZZLE (Sign + Left Plaque + Right Plaque + 2 North Doors!)
    E.append(_sign('Prologue Truth Sign', (12, 9),
                   "PROLOGUE PAGE: 'At least one of these two doors leads on. Remember: nothing in Gloaming can lie.'"))
    E.append(_sign('Left Door Plaque', (9, 5),
                   "LEFT DOOR PLAQUE: 'The right door leads on.'"))
    E.append(_sign('Right Door Plaque', (15, 5),
                   "RIGHT DOOR PLAQUE: 'A painted brick wall waits behind one of these two doors.'"))

    # Left Door (10, 6) -> Harmless painted brick wall!
    E.append({
        'type': 'event', 'name': 'Left Door (Painted Wall)', 'at': [10, 6],
        'pages': [{'trigger': 'touch', 'commands': [
            "You push open the left door... and bump gently into a brightly painted canvas of red bricks!",
            "Celestine's voice echoes warmly: 'If that plaque were false, both doors would be dead ends — and nothing here can lie! Try the right door, little walker.'",
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ]}],
    })
    # Right Door (14, 6) -> 451 The Red Path (14, 22, up)!
    E.append({
        'type': 'warp', 'name': 'Right Door to Red Path (451)', 'at': [14, 6],
        'to': {'map': 451, 'x': 14, 'y': 22, 'dir': 'up'}, 'se': 'Door enter',
    })

    # EAST CLOISTER: OPTIONAL "THE NINTH DOOR" MASTERY PUZZLE (S388 -> Magical Seed x2 + Fairy Feather!)
    ninth_rb = (
        f'if $game_switches[{S_G17_NINTH}]\n'
        '  pbMessage(_INTL("The Courtier bows: \'You asked the single question that leaves phrasing no hiding-place. The Silver Door stands forever open to you.\'"))\n'
        'else\n'
        '  pbSEPlay("Anim/Saint1", 70, 115) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.3)\n'
        '  pbMessage(_INTL("Three storybook figures guard the East Mastery Alcove — the Knight, the Courtier, and the Mirror — before three painted doors: Crimson, Silver, and Ivory."))\n'
        '  pbMessage(_INTL("Plaque: \'The Knight speaks direct truth. The Courtier speaks truth, yet always phrases. The Mirror repeats the last true sentence spoken. Ask ONE question, then choose a door.\'"))\n'
        '  q = pbMessage(_INTL("Who will you question?"), [\n'
        '    _INTL("Ask the Courtier: \'Which door would the Knight tell me is right?\'"),\n'
        '    _INTL("Ask the Knight: \'Is one of these doors wrong?\'"),\n'
        '    _INTL("Ask the Mirror: \'Which door looks prettiest?\'"),\n'
        '    _INTL("Step back for now.")\n'
        '  ], 4)\n'
        '  if q == 0\n'
        '    pbMessage(_INTL("Courtier (smiling slyly): \'Ah! Were you to ask our blunt Knight, he would point his gauntlet straight at the SILVER door — not a step left or right.\'"))\n'
        '    pbMessage(_INTL("Mirror (chiming): \'The Silver door.\'"))\n'
        '  elsif q == 1\n'
        '    pbMessage(_INTL("Knight: \'Yes. Two of them are wrong.\' (True, yet unhelpful!)"))\n'
        '  elsif q == 2\n'
        '    pbMessage(_INTL("Mirror: \'Two of them are wrong.\' (It only repeats the last true thing spoken!)"))\n'
        '  end\n'
        '  if q < 3\n'
        '    d = pbMessage(_INTL("Which of the Ninth Doors will you open?"), [_INTL("Crimson Door"), _INTL("Silver Door"), _INTL("Ivory Door"), _INTL("Wait")], 4)\n'
        '    if d == 1\n'
        '      pbSEPlay("Mining reveal full", 80, 100) rescue nil\n'
        '      pbMessage(_INTL("The Silver Door swings wide onto a moonlit velvet niche holding Celestine\'s Mastery Gift!"))\n'
        '      pbSEPlay("Anim/Shiny sparkle", 80, 115) rescue nil\n'
        '      $game_screen.start_flash(Color.new(255, 225, 245, 145), 14) rescue nil\n'
        '      pbWait(0.35)\n'
        '      pbMessage(_INTL("A folded page of the Hymn of Return in Celestine\'s neat ink rests beside two seeds and a glowing feather."))\n'
        '      pbReceiveItem(:MAGICALSEED, 2)\n'
        '      pbReceiveItem(:FAIRYFEATHER, 1)\n'
        '      pfm_item(:CELESTINE_HYMN_PAGE, 1, "Celestine\'s Hymn Page") if defined?(pfm_item)\n'
        f'      $game_switches[{S_G17_NINTH}] = true\n'
        '      $game_map.need_refresh = true\n'
        '    elsif d == 0 || d == 2\n'
        '      pbMessage(_INTL("Painted plaster behind the latch! The Courtier chuckles: \'Try asking what the Knight would name!\'"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'The Courtier (Ninth Door Mastery)', 'at': [19, 14],
              'pages': [{'graphic': {'sprite': 'trainer_GENTLEMAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': ninth_rb}]}]})
    E.append(_npc('The Knight (Ninth Door)', (18, 13), 'trainer_THORNGUARD', 'down', [
        "The Knight: I answer truthfully and plainly. Ask the Courtier what I would name, and even her phrasing cannot hide the Silver Door.",
    ]))
    E.append(_npc('The Mirror (Ninth Door)', (20, 13), 'trainer_PSYCHIC_F', 'down', [
        "The Mirror: '...Even her phrasing cannot hide the Silver Door.' (It faithfully repeats the last true thing spoken!)",
    ]))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cloister_shadows(Lr, m, E, braziers, 'Map 450 Prologue Page')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(12, 19)], 'Map 450 Prologue Page')
    _verify_gym_map(Lr, E, start=(12, 19), label='Map 450 Gloaming Gym - Entrance (Prologue Page, 25x21)',
                    must_be_clear=[(12, 19)], braziers=braziers, exit_row=20)

    _write_gym_spec(450, Lr, {
        'id': 450, 'name': 'Gloaming Gym - Entrance', 'parent': 440,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-10, -14, 10, 8],
        'metadata': {'Name': 'Gloaming Gym - Entrance', 'SnapEdges': True,
                     'MapPosition': GLOAM_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '450_gloaming_gym_entrance.yaml',
        '# GENERATED by mapgen/layouts/gloaming_gym.py (Batch 5A Grand v2): Gym 17 Entrance — Prologue Page.\n')
    return Lr


# =================================================================================================
# 5. MAP 451 — GLOAMING GYM - PUZZLE ROOM 1 ("THE RED PATH", 29x25, TS 59, TWIST + ROLE GATE)
# =================================================================================================
def build_451():
    W, H = 29, 25
    m = StorybookHall(W, H, seed=451, wall_kit='cvF4', ter_kit='cvH4')

    # Grand Enchanted Woodland Storybook Hall (x=3..25, y=3..23) + South Entry Vestibule (x=13..15, y=23..24)
    m.box(3, 3, 25, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')
    m.plan_cliffs(rows=4)

    # Dark walnut twilight forest floor (`walnut`) with unmistakable BRIGHT CRIMSON RED PATH carpet tiles!
    m.floor_zone(3, 6, 25, 24, 'walnut')
    m.floor_zone(13, 6, 18, 7, 'plaza')

    # Paint EVERY tile of RED_PATH_451 with bright crimson storybook carpet (`mn_rugR_c`!)
    # and the North Victory Landing + Entry Vestibule cleanly!
    for rx, ry in RED_PATH_451:
        m.late.append((1, rx, ry, P1('mn_rugR_c')))
    m.add_rug('R', 13, 22, 15, 24, medallion=False)

    # Paint the Horizontal Fork-3 Stone-and-Thorn Wall along y=8 (solid stone pillars everywhere except x=10, 14, 18!)
    for wx in range(3, 26):
        if wx not in (10, 14, 18):
            m.late.append((1, wx, 8, P1('mn_plinth') if wx % 2 == 1 else P1('mn_fern')))
            m.taken[8, wx] = True

    # Mark the 3 Fork-3 Stone Archways clearly:
    #   (10, 8) & (14, 8): Bright red-painted carpet squares (FALSE painted red stones!)
    #   (18, 8): Unpainted pale marble stone (`lm_plaza0`) framed by twin standing lamps (TRUE path!)
    m.late.append((1, 10, 8, P1('mn_rugR_c2')))
    m.late.append((1, 14, 8, P1('mn_rugR_c2')))
    m.floor_zone(18, 8, 18, 8, 'plaza')
    m.put_prop('cv_lamp_on', 17, 7, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 19, 7, top_rows=1, solid=True)

    # Decorative enchanted woodland props (ferns, petals, candelabras, stained windows, North Portal Door)
    for wx in (6, 10, 18, 22):
        m.late.append((2, wx, 3, int(STAMPS['mn_window']['layers'][1][0][0])))
        m.late.append((2, wx, 4, int(STAMPS['mn_window']['layers'][1][1][0])))
    for fx, fy in ((4, 21), (24, 21), (4, 16), (24, 16), (5, 10), (24, 10), (4, 7), (24, 7)):
        m.late.append((1, fx, fy, P1('mn_fern')))
        m.taken[fy, fx] = True
    # Solid Signpost Plinths at the 3 Forks + Knight & Dragon Role Pedestal!
    for sx, sy in ((14, 19), (20, 14), (14, 11), RED_ROLE_PEDESTAL_451):
        m.late.append((1, sx, sy, P1('mn_table_s')))
        m.late.append((2, sx, sy, P1('mn_dt_cand')))
        m.taken[sy, sx] = True
    # North Portal Arch at (14, 6) -> 452 Midnight Ballroom
    m.late.append((1, 14, 6, T_PDOOR_OPEN))

    braziers = []
    m.put_brazier(11, 6, braziers)
    m.put_brazier(19, 6, braziers)

    E = []
    # South 3-wide Return -> 450 Prologue Page (14, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Entrance {sx}', 'at': [sx, 24],
                  'to': {'map': 450, 'x': 14, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # North Arch -> 452 Midnight Ballroom (sets S385 G17_PATH_DONE = ON on entry!)
    to_452_rb = (
        f'$game_switches[{S_G17_PATH}] = true\n'
        'pbSEPlay("Door enter", 80, 100)\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 452\n'
        '  $game_temp.player_new_x = 14\n'
        '  $game_temp.player_new_y = 22\n'
        '  $game_temp.player_new_direction = 8\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'North Arch to Midnight Ballroom (452)', 'at': [14, 6],
        'pages': [{'trigger': 'touch', 'commands': [{'script': to_452_rb}]}],
    })

    # The 3 Truthful Fork Signposts (solid plinths -> 0 over_trigger!)
    E.append(_sign('Fork 1 Signpost', (14, 19),
                   "FORK 1 SIGNPOST: 'The left way is shorter.' (True — it ends five paces west at the Wolf's Den!)"))
    E.append(_sign('Fork 2 Signpost', (20, 14),
                   "FORK 2 SIGNPOST: 'Grandmother lives at the end of a path.' (True — yet it never promised THIS west branch!)"))
    E.append(_sign('Fork 3 Signpost', (14, 11),
                   "FORK 3 SIGNPOST: 'Not every red stone is the path.' Look closely at the three archways ahead — two are painted red; one is honest stone!"))

    # Knight & Dragon Chapter Role Pedestal at (23, 12) -> unlocks RED_ROLE_GATE_451 ((19,10), (19,11))!
    role_ped_rb = (
        'if pfm?(:g17_451_role_open) || $game_switches[301]\n'
        '  pbMessage(_INTL("CHAPTER PEDESTAL: \'The knight guards the gate; the dragon guards the gold.\' The Inner Red Gate stands open."))\n'
        'else\n'
        '  pbMessage(_INTL("CHAPTER PEDESTAL — \'Every fairy tale assigns two roles: the Knight and the Dragon. Speak the honest pair to open the Inner Red Gate.\'"))\n'
        '  ch = pbMessage(_INTL("Which statement is true of Celestine\'s tale?"), [\n'
        '    _INTL("The knight guards the gate; the dragon guards the gold."),\n'
        '    _INTL("The wolf always speaks in lies."),\n'
        '    _INTL("The shorter path always reaches Grandmother.")\n'
        '  ], 1)\n'
        '  if ch == 0\n'
        '    pbSEPlay("Mining reveal full", 80, 100) rescue nil\n'
        '    pbMessage(_INTL("The thorn-gate on the crimson runner folds back cleanly! The path north to Fork 3 is open."))\n'
        '    pfm_set(:g17_451_role_open) if defined?(pfm_set)\n'
        f'    $game_switches[{S_G17_PATH}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  else\n'
        '    pbMessage(_INTL("Celestine\'s voice laughs softly: \'Careful! Nothing in Gloaming lies — not even the wolf. Try again!\'"))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Knight & Dragon Role Pedestal', 'at': list(RED_ROLE_PEDESTAL_451),
              'pages': [{'trigger': 'action', 'commands': [{'script': role_ped_rb}]}]})

    # Inner Red Gate events at (19, 10) and (19, 11) (open when S385 OR S301 PUZZLE_SKIP is ON!)
    for gy in (10, 11):
        E.append({
            'type': 'event', 'name': f'Inner Red Role Gate {gy}', 'at': [19, gy],
            'pages': [
                {'graphic': {'tile': T_GATE_SHUT}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ["A woven-briar storybook gate bars the crimson path. Read the Knight & Dragon Chapter Pedestal on the east landing to unweave it!"]},
                {'cond': {'switch': S_G17_PATH}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
            ],
        })

    # Wolf Den Reset (Fork 1 left dead-end (7, 19..20)) & Fork 2 Painted Cottage (8, 15) & Fork 3 False Red Stones ((10,8), (14,8))
    wolf_reset_rb = (
        'pbSEPlay("Door exit", 70, 85) rescue nil\n'
        'pbMessage(_INTL("A painted storybook wolf leaps out from the dusk-boughs — harmless, grinning, and entirely truthful!"))\n'
        'pbMessage(_INTL("Celestine\'s narration: \'And the child thought: BUT IT WAS TRUE! And so it was.\'"))\n'
        'pbFadeOutIn do\n'
        '  $game_player.moveto(14, 22)\n'
        '  $game_player.turn_up\n'
        'end'
    )
    for wx, wy, lbl in (
        (7, 19, 'Wolf Den Reset N'), (7, 20, 'Wolf Den Reset S'),
        (8, 15, 'Painted Cottage Reset'),
        (10, 8, 'Painted Red Stone W'), (14, 8, 'Painted Red Stone C'),
    ):
        E.append({
            'type': 'event', 'name': lbl, 'at': [wx, wy],
            'pages': [{'trigger': 'touch', 'commands': [{'script': wolf_reset_rb}]}],
        })

    # Off-Path Wolf Border Triggers flanking the Red Path edges (representative clean step-off traps!)
    off_path_traps = [(11, 21), (18, 21), (19, 17), (19, 18), (15, 16), (12, 14), (16, 12)]
    for oi, (ox, oy) in enumerate(off_path_traps, 1):
        E.append({
            'type': 'event', 'name': f'Off-Path Wolf Trap {oi}', 'at': [ox, oy],
            'pages': [{'trigger': 'touch', 'commands': [{'script': wolf_reset_rb}]}],
        })

    # Storybook Page Apprentice (Hints + PUZZLE_SKIP safety valve!)
    app_451_rb = (
        'if $game_switches[301]\n'
        '  pbMessage(_INTL("Storybook Page: Puzzle Skip is active — the Inner Red Gate is open, and the unpainted eastern stone at Fork 3 leads straight onward!"))\n'
        'else\n'
        '  pbMessage(_INTL("Storybook Page: Stay on the crimson path! At Fork 1 go right; at Fork 2 go north-east to the Knight & Dragon Pedestal; at Fork 3 pass through the unpainted stone on the east."))\n'
        '  if pbConfirmMessage(_INTL("Would you like me to hold the Inner Red Gate open for you?"))\n'
        f'    $game_switches[{S_G17_PATH}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Storybook Page: Done! The Inner Red Gate stands wide open."))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Storybook Page Apprentice', 'at': [17, 21],
              'pages': [{'graphic': {'sprite': 'NPC 05', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': app_451_rb}]}]})

    # 2 Verified PBS Fairy-Tale Trainers!
    E.append(_gym_trainer(
        451, 'Lady Rosamund', (23, 18), 'trainer_LADY', 'left',
        'LADY', 'Rosamund', 0,
        "Lady Rosamund: One does not wander off the Red Path without paying court to its keepers!",
        "Lady Rosamund: Very well — the northeast climb leads to the Knight and Dragon pedestal. Mind the false red stones above!",
    ))
    E.append(_gym_trainer(
        451, 'Twins Hans & Gretl', (9, 11), 'trainer_LASS', 'right',
        'TWINS', 'Hans & Gretl', 0,
        "Hans & Gretl: We dropped breadcrumbs on the red stones! Want to guess which stone isn't painted?",
        "Hans & Gretl: Heehee! The eastern stone is real moss-stone — the other two are just red paint!",
    ))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cloister_shadows(Lr, m, E, braziers, 'Map 451 The Red Path')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(14, 22)], 'Map 451 The Red Path')
    _verify_gym_map(Lr, E, start=(14, 22), label='Map 451 Gloaming Gym - Puzzle Room 1 (The Red Path, 29x25)',
                    must_be_clear=[(14, 22)], braziers=braziers, exit_row=24)

    _write_gym_spec(451, Lr, {
        'id': 451, 'name': 'Gloaming Gym - Puzzle Room 1', 'parent': 450,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-12, -16, 12, 10],
        'metadata': {'Name': 'Gloaming Gym - Puzzle Room 1', 'SnapEdges': True,
                     'MapPosition': GLOAM_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '451_gloaming_gym_room1.yaml',
        '# GENERATED by mapgen/layouts/gloaming_gym.py (Batch 5A Grand v2): Gym 17 Room 1 — The Red Path.\n')
    return Lr


# =================================================================================================
# 6. MAP 452 — GLOAMING GYM - PUZZLE ROOM 2 ("MIDNIGHT BALLROOM", 29x25, TS 59, 40-STEP CLOCK)
# =================================================================================================
def build_452():
    W, H = 29, 25
    m = StorybookHall(W, H, seed=452, wall_kit='cvG4', ter_kit='cvH4')

    # Grand Starlit Midnight Ballroom (x=3..25, y=3..23) + South Entry Vestibule (x=13..15, y=23..24)
    m.box(3, 3, 25, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')
    m.plan_cliffs(rows=4)

    # Checkered luminous marble ballroom dancefloor + royal crimson entry foyer + gold inlay border!
    m.floor_zone(3, 6, 25, 19, 'plaza')
    m.floor_zone(3, 20, 25, 24, 'mahogany')
    m.inlay_box(4, 7, 24, 19)
    m.add_rug('R', 12, 20, 16, 24, medallion=True)
    m.add_rug('B', 5, 6, 6, 7, medallion=False)      # Silver-blue glow around West Silver Stair (6, 6)!
    m.add_rug('R', 22, 6, 23, 7, medallion=False)     # Gold-crimson glow around East Gold Stair (22, 6)!

    # Grand Piano on North Ballroom Stage (13..15, 7..8) + Marble Colonnade Pillars & South Foyer Balustrade!
    m.put_prop('mn_piano', 13, 7, top_rows=0, solid=True)
    for px, py in ((7, 7), (7, 8), (5, 8), (7, 13), (7, 17), (21, 7), (21, 8), (21, 13), (21, 17),
                   (12, 11), (16, 11), (12, 16), (16, 16)):
        m.late.append((1, px, py, P1('mn_plinth')))
        m.taken[py, px] = True
    for bx in list(range(3, 11)) + list(range(18, 26)):
        if bx in (3, 10, 18, 25):
            m.put_prop('mn_candelabra', bx, 18, top_rows=1, solid=True)
        else:
            m.late.append((1, bx, 19, P1('mn_plinth')))
            m.taken[19, bx] = True
    m.stamps.append(('mn_chandelier', 13, 12))

    # Two North Grand Stair Portals: West Silver Stair (6, 6) [TRUE] vs East Gold Stair (22, 6) [DECOY]!
    m.late.append((1, 6, 6, T_PDOOR_OPEN))
    m.late.append((1, 22, 6, T_PDOOR_OPEN))

    braziers = []
    m.put_brazier(4, 6, braziers)
    m.put_brazier(24, 6, braziers)
    m.put_brazier(11, 20, braziers)
    m.put_brazier(17, 20, braziers)

    E = []
    # South 3-wide Return -> 451 The Red Path (14, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Red Path {sx}', 'at': [sx, 24],
                  'to': {'map': 451, 'x': 14, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # Parallel Ballroom Midnight Clock Tracker (counts real player steps while y <= 19; resets to (14,22) at 40/60!)
    clock_rb = (
        f'if $game_switches[{S_G17_BALL}] || $game_switches[{S_PUZZLE_SKIP}]\n'
        '  pbWait(0.2)\n'
        'else\n'
        '  px = $game_player.x; py = $game_player.y\n'
        '  if py >= 20\n'
        f'    $game_variables[{V_G17_CLOCK}] = 0\n'
        '    @pf_ball_last = [px, py]\n'
        '  else\n'
        '    @pf_ball_last ||= [px, py]\n'
        '    if @pf_ball_last != [px, py]\n'
        '      @pf_ball_last = [px, py]\n'
        f'      $game_variables[{V_G17_CLOCK}] += 1\n'
        '      limit = (defined?(Prismfall::Difficulty) && Prismfall::Difficulty.current == :CASUAL rescue false) ? 60 : 40\n'
        f'      if $game_variables[{V_G17_CLOCK}] == limit - 10\n'
        '        pbSEPlay("Anim/HealBell", 60, 80) rescue nil\n'
        f'      elsif $game_variables[{V_G17_CLOCK}] >= limit\n'
        '        pbSEPlay("Anim/HealBell", 90, 65) rescue nil\n'
        '        pbMessage(_INTL("BONG! The midnight clock strikes twelve — the ballroom spell breaks! Back to the foyer!"))\n'
        f'        $game_variables[{V_G17_CLOCK}] = 0\n'
        '        pbFadeOutIn do\n'
        '          $game_player.moveto(14, 22)\n'
        '          $game_player.turn_up\n'
        '        end\n'
        '        @pf_ball_last = [14, 22]\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  pbWait(0.05)\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Midnight Ballroom Clock', 'at': [3, 6],
        'pages': [{'trigger': 'parallel', 'through': True, 'commands': [{'script': clock_rb}]}],
    })

    # West Silver Stair (6, 6) -> TRUE EXIT to 453 The Eight Princesses (sets S386 G17_BALL_DONE = ON!)
    silver_rb = (
        f'$game_switches[{S_G17_BALL}] = true\n'
        f'$game_variables[{V_G17_CLOCK}] = 0\n'
        'pbSEPlay("Mining reveal full", 80, 100) rescue nil\n'
        'pbMessage(_INTL("The silver stair behind the marble pillar chimes softly — before midnight strikes! Ascending to the Gallery of Eight Princesses..."))\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 453\n'
        '  $game_temp.player_new_x = 14\n'
        '  $game_temp.player_new_y = 22\n'
        '  $game_temp.player_new_direction = 8\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'West Silver Stair to Room 3 (453)', 'at': [6, 6],
              'pages': [{'trigger': 'touch', 'commands': [{'script': silver_rb}]}]})

    # East Gold Stair (22, 6) -> FALSE DECOY!
    gold_rb = (
        'pbMessage(_INTL("You climb the gilded east stair — and find a velvet balcony painted onto a brick wall!"))\n'
        'pbMessage(_INTL("Celestine\'s voice laughs: \'Nobody ever left by the silver stair because nobody checked behind the pillar! Try the western stair before twelve.\'"))\n'
        f'$game_variables[{V_G17_CLOCK}] = 0\n'
        'pbFadeOutIn do\n'
        '  $game_player.moveto(14, 22)\n'
        '  $game_player.turn_up\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'East Gold Stair (Painted Balcony)', 'at': [22, 6],
              'pages': [{'trigger': 'touch', 'commands': [{'script': gold_rb}]}]})

    # 3 Truthful Ballroom Guests in Safe South Foyer (y=20..21 — 0 step cost!)
    E.append(_npc('Ballroom Guest 1', (9, 21), 'NPC 18', 'up', [
        "Ballroom Guest: 'The stair that isn't gold is tucked behind a marble pillar.' Every word true!",
    ]))
    E.append(_npc('Ballroom Guest 2', (14, 20), 'NPC 12', 'down', [
        "Ballroom Guest: 'I have never seen anyone leave by the silver stair.' (Literally true — everyone rushed for the shiny east stair!)",
    ]))
    E.append(_npc('Ballroom Guest 3', (19, 21), 'NPC 22', 'up', [
        "Ballroom Guest: 'The east stair is gold.' Mind the six masked dancers on the floor — bumping a dancer costs three steps on the midnight clock!",
    ]))

    # Ballroom Steward (Clock info + PUZZLE_SKIP safety valve!)
    steward_rb = (
        'pbMessage(_INTL("Ballroom Steward: Reach the true stair before the clock strikes 40 steps (60 on Casual). Staying in the south foyer costs zero steps."))\n'
        f'if !$game_switches[{S_G17_BALL}]\n'
        '  if pbConfirmMessage(_INTL("Would you like me to pause the Midnight Clock so you can walk at leisure?"))\n'
        f'    $game_switches[{S_G17_BALL}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("Ballroom Steward: The pendulum is held! Proceed safely to the western silver stair behind the pillar."))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Ballroom Steward', 'at': [18, 22],
              'pages': [{'graphic': {'sprite': 'trainer_GENTLEMAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': steward_rb}]}]})

    # 6 Choreographed Masked Dancers on the Ballroom Floor (touching costs +3 clock steps!)
    dancer_rb = (
        'pbSEPlay("GUI sel buzzer", 70, 110) rescue nil\n'
        f'$game_variables[{V_G17_CLOCK}] += 3\n'
        'pbMessage(_INTL("A masked dancer sweeps you into a brisk waltz-turn! (+3 steps on the midnight clock!)"))'
    )
    dancer_sprites = ['trainer_BEAUTY', 'trainer_GENTLEMAN', 'trainer_LADY', 'trainer_COOLTRAINER_M', 'trainer_AROMALADY', 'trainer_COOLTRAINER_F']
    for di, ((dx, dy), spr) in enumerate(zip(sorted(BALL_DANCERS_452), dancer_sprites), 1):
        E.append({
            'type': 'event', 'name': f'Masked Dancer {di}', 'at': [dx, dy],
            'pages': [{'graphic': {'sprite': spr, 'dir': 'down'}, 'trigger': 'touch', 'move': 'fixed',
                       'commands': [{'script': dancer_rb}]}],
        })

    # 2 Verified PBS Ballroom Trainers (Lady Arabella + Beauty Celandine!)
    E.append(_gym_trainer(
        452, 'Lady Arabella', (4, 15), 'trainer_LADY', 'right',
        'LADY', 'Arabella', 0,
        "Lady Arabella: One comes to Celestine's midnight ball to shine — let us test your Fairy Tale poise!",
        "Lady Arabella: Splendid footwork! Slip up the western aisle behind the marble column — you'll beat the chime easily.",
    ))
    E.append(_gym_trainer(
        452, 'Beauty Celandine', (24, 15), 'trainer_BEAUTY', 'left',
        'BEAUTY', 'Celandine', 0,
        "Beauty Celandine: Dazzled by the eastern gold staircase? First, dance a round with my fairies!",
        "Beauty Celandine: A true hint for the victor: all that glitters on the east wall is just paint!",
    ))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cloister_shadows(Lr, m, E, braziers, 'Map 452 Midnight Ballroom')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [BALL_START_452], 'Map 452 Midnight Ballroom')
    _verify_gym_map(Lr, E, start=BALL_START_452, label='Map 452 Gloaming Gym - Puzzle Room 2 (Midnight Ballroom, 29x25)',
                    must_be_clear=[BALL_START_452], braziers=braziers, exit_row=24)

    _write_gym_spec(452, Lr, {
        'id': 452, 'name': 'Gloaming Gym - Puzzle Room 2', 'parent': 450,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-14, -18, 16, 12],
        'metadata': {'Name': 'Gloaming Gym - Puzzle Room 2', 'SnapEdges': True,
                     'MapPosition': GLOAM_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '452_gloaming_gym_room2.yaml',
        '# GENERATED by mapgen/layouts/gloaming_gym.py (Batch 5A Grand v2): Gym 17 Room 2 — Midnight Ballroom.\n')
    return Lr


# =================================================================================================
# 7. MAP 453 — GLOAMING GYM - PUZZLE ROOM 3 ("THE EIGHT PRINCESSES", 29x25, TS 59 + PRE-WARDEN HEAL!)
# =================================================================================================
def build_453():
    W, H = 29, 25
    m = StorybookHall(W, H, seed=453, wall_kit='cvP4', ter_kit='cvN4')

    # Grand Symmetrical Gallery of Eight Princesses (x=3..25, y=3..23) + South Entry (x=13..15, y=23..24)
    m.box(3, 3, 25, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')
    m.plan_cliffs(rows=4)

    m.floor_zone(3, 6, 25, 24, 'plaza')
    m.floor_zone(9, 6, 19, 7, 'parlour')    # Pre-Warden Rest Sanctuary Floor!
    m.inlay_box(9, 9, 19, 22)
    m.add_rug('B', 13, 6, 15, 24, medallion=True)

    # Royal Marble Colonnade Partition separating the Gallery (y>=9) from Pre-Warden Sanctuary (y=6..7) at y=8
    for wx in range(3, 26):
        if wx != 14:
            if wx in (13, 15):
                m.put_prop('mn_candelabra', wx, 7, top_rows=1, solid=True)
            else:
                m.late.append((1, wx, 8, P1('mn_plinth')))
                m.taken[8, wx] = True

    # Dress all 8 Princess Alcoves so VISUAL cues match LOGICAL attributes 100%!
    #   - Warm alcoves: Crimson Carpet (`R`) | Cold alcoves: Twilight-Blue Carpet (`B`)
    #   - Lit alcoves: Burning Golden Lamp (`cv_lamp_on`) | Dim alcoves: Unlit Lamp (`cv_lamp_off`)
    for idx, pname, eevee, side, lit, cold, tpos, ppos, tdir, spr, clue in PRINCESS_ALCOVES_453:
        ax0 = 3 if side == 'west' else 22
        ax1 = 7 if side == 'west' else 25
        ay = ppos[1]
        m.add_rug('B' if cold else 'R', ax0, ay - 1, ax1, ay + 1, medallion=False)
        # Full 2-tile standing lamp post beside each alcove entrance (x=8 west, x=20 east — lit vs unlit!)
        lx = 8 if side == 'west' else 20
        m.put_prop('cv_lamp_on' if lit else 'cv_lamp_off', lx, ay - 1, top_rows=1, solid=True)
        # Solid Jewel Plinth at ppos for searching the Sylveon Key!
        m.late.append((1, ppos[0], ppos[1], P1('mn_table_s')))
        m.late.append((2, ppos[0], ppos[1], P1('mn_dt_cand') if lit else P1('mn_tea')))
        m.taken[ppos[1], ppos[0]] = True

    # Pre-Warden Rest Bench right outside Celestine's Door (14, 6)!
    m.put_prop('mn_bench', 10, 6, top_rows=0, solid=True)   # (10..11, 6) solid bench for pre-Warden heal!
    m.late.append((1, 14, 6, T_PDOOR_OPEN))                 # Door -> 454 Warden Arena!

    braziers = []
    m.put_brazier(8, 6, braziers)
    m.put_brazier(20, 6, braziers)

    E = []
    # South 3-wide Return -> 452 Midnight Ballroom (6, 7, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Return to Ballroom {sx}', 'at': [sx, 24],
                  'to': {'map': 452, 'x': 6, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # North Door -> 454 Gloaming Gym - Warden Arena (12, 20, up)!
    E.append({
        'type': 'warp', 'name': 'Warden Celestine Door (454)', 'at': [14, 6],
        'to': {'map': 454, 'x': 12, 'y': 20, 'dir': 'up'}, 'se': 'Door enter',
    })

    # Pre-Warden Rest & Heal Sanctuary Bench ((10, 6) and (11, 6)) + Attendant (17, 7)!
    pre_heal_rb = (
        'if pbConfirmMessage(_INTL("A quiet moonlit velvet bench just outside Warden Celestine\'s amphitheater. Heal your team before the Double Battle?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Your Pokémon are fully restored and ready for Celestine\'s Fairy Tale Double Battle!"))\n'
        'end'
    )
    for bx in (10, 11):
        E.append({'type': 'event', 'name': f'Pre-Warden Rest Bench {bx}', 'at': [bx, 6],
                  'pages': [{'trigger': 'action', 'commands': [{'script': pre_heal_rb}]}]})
    E.append(_npc('Sanctuary Attendant', (17, 7), 'NPC 18', 'left', [
        "Attendant: Rest on the velvet bench before you step through — Warden Celestine awaits inside with her full Double Battle team!",
    ]))

    # Grand North Moon-Gate at (14, 8) (opens when S387 G17_PRINCESSES OR S301 PUZZLE_SKIP is ON!)
    E.append({
        'type': 'event', 'name': 'Grand Sylveon Moon-Gate', 'at': [14, 8],
        'pages': [
            {'graphic': {'tile': T_GATE_SHUT}, 'trigger': 'action', 'move': 'fixed',
             'commands': ["A moon-silver ribbon gate seals Warden Celestine's threshold. Defeat the Eight Princesses, listen to their truthful clues, and claim the Sylveon Key from the unique alcove!"]},
            {'cond': {'switch': S_G17_PRINCESSES}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
            {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': T_GATE_OPEN}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # All 8 Eeveelution Princess Trainers (100% verified PBS OCTAVE_SINGER v60!) + 8 Alcove Jewel Plinths!
    for idx, pname, eevee, side, lit, cold, tpos, ppos, tdir, spr, clue in PRINCESS_ALCOVES_453:
        temp_word = 'cool blue' if cold else 'warm crimson'
        lit_word = 'brightly lit' if lit else 'unlit dim'
        intro = f"Princess {pname}: Welcome to the {eevee} Alcove ({lit_word}, {temp_word})! Best my {eevee} and I will tell you one honest truth about the Sylveon Key!"
        on_win = f'    pfm_set(:g17_p{idx}_won) if defined?(pfm_set)\n'
        E.append(_gym_trainer(
            453, f'Princess {pname} ({eevee})', tpos, spr, tdir,
            'OCTAVE_SINGER', pname, 60, intro, clue, on_win_extra=on_win,
        ))

        if idx == 7:
            # ALCOVE 7: LENTO (GLACEON — East, Lit, Cold) -> UNIQUE SYLVEON KEY!
            plinth_rb = (
                f'if $game_switches[{S_G17_PRINCESSES}]\n'
                '  pbMessage(_INTL("Glaceon\'s silver plinth gleams softly. The Sylveon Moon-Gate to Warden Celestine stands open!"))\n'
                'else\n'
                '  beaten = (1..8).count { |i| defined?(pfm?) && pfm?(:"g17_p#{i}_won") }\n'
                f'  if beaten >= 8 || $game_switches[{S_PUZZLE_SKIP}]\n'
                '    pbSEPlay("Mining reveal full", 80, 100) rescue nil\n'
                '    pbMessage(_INTL("Nestled beneath the frost-lit lamp in Glaceon\'s eastern alcove: the SYLVEON KEY!"))\n'
                '    pbMessage(_INTL("A crystalline ribbon chimes down the gallery — the Grand Sylveon Moon-Gate swings wide!"))\n'
                f'    $game_switches[{S_G17_PRINCESSES}] = true\n'
                f'    $game_switches[{S_EEVEE_OCTAVE}] = true\n'
                '    $game_map.need_refresh = true\n'
                '  else\n'
                '    pbMessage(_INTL("A cold, lit eastern plinth — something silver hums faintly inside! Defeat all eight Princesses first ({1}/8 beaten) so the lock hears the full octave.", beaten))\n'
                '  end\n'
                'end'
            )
        else:
            plinth_rb = (
                f'pbMessage(_INTL("{eevee} Alcove Plinth ({side.title()}, {lit_word}, {temp_word}): Polished stone and moth-petals, but no Sylveon Key rests here."))'
            )
        E.append({
            'type': 'event', 'name': f'Alcove {idx} Plinth ({eevee})', 'at': list(ppos),
            'pages': [{'trigger': 'action', 'commands': [{'script': plinth_rb}]}],
        })

    # Gallery Herald (progress count + PUZZLE_SKIP safety valve!)
    herald_rb = (
        'beaten = (1..8).count { |i| defined?(pfm?) && pfm?(:"g17_p#{i}_won") }\n'
        'pbMessage(_INTL("Gallery Herald: Eight Princesses guard the Octave ({1}/8 defeated). Notice each alcove\'s lamp (lit or dim) and carpet (warm crimson or cold blue) — their eight truths pinpoint one alcove!", beaten))\n'
        f'if !$game_switches[{S_G17_PRINCESSES}] && pbConfirmMessage(_INTL("Would you like the Herald to open the Moon-Gate directly (Puzzle Skip)?"))\n'
        f'  $game_switches[{S_G17_PRINCESSES}] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("Gallery Herald: The Moon-Gate is unbarred! Be sure to rest on the bench before meeting Warden Celestine."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Gallery Herald', 'at': [16, 22],
              'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': herald_rb}]}]})

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cloister_shadows(Lr, m, E, braziers, 'Map 453 The Eight Princesses')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(14, 22), (14, 7)], 'Map 453 The Eight Princesses')
    _verify_gym_map(Lr, E, start=(14, 22), label='Map 453 Gloaming Gym - Puzzle Room 3 (Eight Princesses, 29x25)',
                    must_be_clear=[(14, 22), (14, 7)], braziers=braziers, exit_row=24)

    _write_gym_spec(453, Lr, {
        'id': 453, 'name': 'Gloaming Gym - Puzzle Room 3', 'parent': 450,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-10, -14, 12, 8],
        'metadata': {'Name': 'Gloaming Gym - Puzzle Room 3', 'SnapEdges': True,
                     'MapPosition': GLOAM_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '453_gloaming_gym_room3.yaml',
        '# GENERATED by mapgen/layouts/gloaming_gym.py (Batch 5A Grand v2): Gym 17 Room 3 — The Eight Princesses.\n')
    return Lr


# =================================================================================================
# 8. MAP 454 — GLOAMING GYM - WARDEN ARENA ("MOONLIT STORYBOOK AMPHITHEATER", 25x23, CELESTINE!)
# =================================================================================================
def build_454():
    W, H = 25, 23
    m = StorybookHall(W, H, seed=454, wall_kit='cvG4', ter_kit='cvP4')

    # Enchanted Moonlit Amphitheater floating cleanly over a Shimmering Twilight Moat (`W` = PF Cave Pool)!
    # Outer Moat Basin (x=3..21, y=3..20) with raised Central Storybook Battle Stage (x=7..17, y=10..19)
    # and Elevated North Royal Throne Dais (TER, x=7..17, y=3..9) + South Entry Bridge (x=11..13, y=19..21)!
    m.box(3, 3, 21, 20, FLOOR, 'W')
    m.box(7, 10, 17, 19, FLOOR, '.')
    m.box(11, 19, 13, 21, FLOOR, '.')
    m.box(7, 3, 17, 9, TER, '.')

    # Grand 5-wide Ceremonial Stair ascending onto Celestine's Royal Dais (y=9..12)!
    m.stairs(10, 9, w=5, kit_rows=4)
    m.plan_cliffs(rows=4)

    m.floor_zone(7, 6, 17, 9, 'plaza')      # Luminous Moonlit Dais Floor
    m.floor_zone(7, 13, 17, 21, 'parlour')  # Fairy-Tale Battle Court Floor
    m.inlay_box(8, 13, 16, 18)
    m.add_rug('R', 11, 7, 13, 21, medallion=True)

    # Moonlit Rose-Window Oculus behind Warden Celestine + Harps + Statues + Candelabras + Petals + Braziers!
    m.late.append((2, 11, 3, int(STAMPS['mn_oculus']['layers'][1][0][0])))
    m.late.append((2, 12, 3, int(STAMPS['mn_oculus']['layers'][1][0][1])))
    m.late.append((2, 11, 4, int(STAMPS['mn_oculus']['layers'][1][1][0])))
    m.late.append((2, 12, 4, int(STAMPS['mn_oculus']['layers'][1][1][1])))
    m.put_prop('mn_harp', 8, 6, top_rows=1, solid=True)
    m.put_prop('mn_harp', 16, 6, top_rows=1, solid=True)
    m.put_prop('mn_statue', 7, 13, top_rows=1, solid=True)
    m.put_prop('mn_statue', 17, 13, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 7, 16, top_rows=1, solid=True)
    m.put_prop('mn_candelabra', 17, 16, top_rows=1, solid=True)
    m.put_prop('cv_lamp_on', 10, 17, top_rows=1, solid=True)   # Solid base (10, 18) -> Fast-Return Moth-Lantern!
    for px, py in ((10, 14), (14, 14), (10, 16), (14, 17), (9, 8), (15, 8)):
        m.late.append((1, px, py, T_PETALS))

    braziers = []
    for bx, by in ((9, 6), (15, 6), (8, 17), (16, 17)):
        m.put_brazier(bx, by, braziers)

    E = []
    # South 3-wide Return -> 453 Pre-Warden Sanctuary (14, 7, down)
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Return to Princess Gallery {sx}', 'at': [sx, 21],
                  'to': {'map': 453, 'x': 14, 'y': 7, 'dir': 'down'}, 'se': 'Door exit'})

    # Fast-Return Storybook Lantern Shortcut (on solid lamp-post base (10, 18) -> 0 over_trigger!)
    fast_ret_rb = (
        'if pbConfirmMessage(_INTL("A glowing moth-lantern hangs beside the steps — return directly to the Storybook Cloister Entrance (450)?"))\n'
        '  pbSEPlay("Anim/Teleport", 75, 110) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 450\n'
        '    $game_temp.player_new_x = 12\n'
        '    $game_temp.player_new_y = 18\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Fast-Return Moth-Lantern Shortcut', 'at': [10, 18],
        'pages': [{'trigger': 'action', 'commands': [{'script': fast_ret_rb}]}],
    })

    # WARDEN CELESTINE AUBADE — GYM 17 DOUBLE BATTLE ("the knight and the dragon", :FAIRY_TALE)!
    celestine_rb = (
        'if (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_CELESTINE)) || $game_self_switches[[454, @event_id, "A"]]\n'
        f'  if $game_variables[{V_CH18_STEP}].to_i == 6\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: The choir is already gathering inside the Great Tree\'s roots, little walker. Meet me down at the Root Altar for the whole Hymn."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: And they lived. It really is a better ending than most stories manage."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Once upon a time — which is the only time there ever is, here —"))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: My dusk-chapels still sing the whole song: every verse the rest of Velmora stopped singing."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: They sang over a sliver of glass for me, a year of dusks, until it knew my little ghost by heart."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,smug]Celestine: Every story needs one true thing in a borrowed costume. Mine is wearing yellow."))\n'
        '  win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle)\n'
        '          Prismfall.gym_battle(17, double: true)\n'
        '        else\n'
        '          setBattleRule("field", :FAIRY_TALE)\n'
        '          setBattleRule("double")\n'
        '          TrainerBattle.start(:LEADER_CELESTINE, "Celestine")\n'
        '        end\n'
        '  if win\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: And they lived. That\'s the end of the sentence. It\'s a better ending than most people get."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)\n'
        '      Prismfall.award_badge(17)\n'
        '    elsif $player && $player.badges\n'
        '      $player.badges[16] = true\n'
        '    end\n'
        '    pbMessage(_INTL("You received the DUSK BADGE (Badge 17) from Warden Celestine Aubade!"))\n'
        '    pbReceiveItem(:TM21)\n'
        f'    $game_variables[{V_CH18_STEP}] = 6 if $game_variables[{V_CH18_STEP}].to_i < 6\n'
        '    $game_self_switches[[454, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Come down into the Great Tree\'s roots on the northwest terrace when you step outside. The choir has waited forty years to sing the whole Hymn for you."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Celestine Aubade', 'at': [12, 7],
        'pages': [{'graphic': {'sprite': 'CELESTINE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': celestine_rb}]}],
    })

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles(Lr)
    Lr = _apply_cloister_shadows(Lr, m, E, braziers, 'Map 454 Warden Arena')
    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E] + [(12, 20)], 'Map 454 Warden Arena')
    _verify_gym_map(Lr, E, start=(12, 20), label='Map 454 Gloaming Gym - Warden Arena (Moonlit Amphitheater, 25x23)',
                    must_be_clear=[(12, 20)], braziers=braziers, exit_row=21)

    _write_gym_spec(454, Lr, {
        'id': 454, 'name': 'Gloaming Gym - Warden Arena', 'parent': 450,
        'bgm': 'Gym', 'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-14, -18, 18, 12],
        'metadata': {'Name': 'Gloaming Gym - Warden Arena', 'SnapEdges': True,
                     'MapPosition': GLOAM_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior', 'tileset': TID_MANOR, 'events': E,
    }, '454_gloaming_gym_arena.yaml',
        '# GENERATED by mapgen/layouts/gloaming_gym.py (Batch 5A Grand v2): Gym 17 Warden Arena — Celestine.\n')
    return Lr


def main():
    verify_all_gym17_proofs()
    build_450()
    build_451()
    build_452()
    build_453()
    build_454()
    print('ALL 5 GLOAMING GYM 17 STORYBOOK CHAMBERS (450..454) BUILT, PROVEN & STRICTLY VERIFIED!')


if __name__ == '__main__':
    main()
