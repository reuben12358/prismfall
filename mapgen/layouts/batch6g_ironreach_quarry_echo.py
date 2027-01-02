#!/usr/bin/env python3
"""mapgen/layouts/batch6g_ironreach_quarry_echo.py — Act III Batch 6G (Part B):
The Long Drop, Grudgestone Quarry (1F BFS-Verified Counterweight Puzzle + B1F Symmetrical Gem Sanctum),
Echo Coliseum & The Tailings
(5 Grand v2 Maps: 672 The Long Drop, 684 Grudgestone Quarry, 685 Grudgestone Quarry B1F,
 688 Echo Coliseum, 692 The Tailings).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 672 The Long Drop (64x130, TS 58 PF Rejuv Locks, Outdoor Shaft-Road Canyon, :SCRAPYARD):
      Ironreach's front-door vertical shaft road plunging off Zenith's west rim into Nadir:
      * EXACT LIVE NORTH LANDING from built `594_wallshadow_row.yaml`: `(32, 4, down)` spotless!
      * EXACT LIVE SOUTH LANDING from built `260_ironreach.yaml`: `(32, 126, up)` spotless!
      * LIVE North `(30..34, 0)` -> `594 (122, 69, up)` & LIVE South `(30..34, 129)` -> `260 (20, 7, down)`!
      * Winding-Tower headhouse, Canon Ch9 **"The Cage"** Directorate checkpoint (`V130 1 -> 2`, NULL scan,
        cage wall tally `"COUNT THEM. IT HELPS."`), 5-row descending canyon switchbacks, sump bridges & blue
        waterfalls, Secret Pit-Fighter's Iron-Handprint Side Adit (`S812` -> `BLACKBELT` + `METALCOAT`),
        and ALL 3 verified PBS trainers (`Latch`, `Dregs`, `Marlow`)!
  - 692 The Tailings (100x70, TS 58 PF Rejuv Locks, Outdoor Terraced Mine-Waste Hills, :SCRAPYARD):
      Sweeping grey mine-waste cones outside Ironreach linking Ironreach (`260`), Rootdeep (`680`),
      Grudgestone Quarry (`684`) & Echo Coliseum (`688`):
      * EXACT LIVE EAST LANDING from built `260_ironreach.yaml`: `(98, 35, left)` spotless!
      * LIVE East `(99, 33..37)` -> `260 (2, 21, right)`, LIVE West `(0, 22..26)` -> `680 (69, 98, left)`,
        LIVE South Quarry Mouth `(49, 61)` -> `684 (27, 46, up)`, LIVE SE Gorge `(80..84, 69)` -> `688 (37, 4, down)`!
      * Canon Ch10 **Sledging Boy & Directorate Checkpoint Ramp** (`pf_sledge`, Mandate Notice + Hollow chalk),
        Secret Tailings Slide Buried Engine House (`S823` -> `ASSAULTVEST` + `IRONBALL`), ore rails & waste cones,
        and ALL 3 verified PBS trainers (`Tully`, `Garrod`, `Maul`)!
  - 684 Grudgestone Quarry (55x51, TS 57 PF Rejuv Cave, Subterranean Quarry Dungeon, :CAVE):
      * **EXPLICIT EXHAUSTIVE BFS-VERIFIED Counterweight Haul-Bridge & Derrick Brake Puzzle** (`A ^ B ^ C == 0`):
        - 3 Coupled Quarry Capstans (`C1` Hub flips A+B, `C2` West Ledge flips B+C, `C3` East Bench flips A+C)
        - Central Derrick Brake Lock (`S817`, releases North B1F Stone Portcullis iff `A=0, B=1, C=1`)
        - NW Quarry Mastery Seam (`TM80 ROCKSLIDE` + `HARDSTONE`, open from West Ledge iff `A=1, B=0, C=1`)
        - `verify_grudgestone_puzzle_bfs()` proves: `20` joint states, `100%` conservation, `0` bypasses,
          `0` soft-locks, min B1F = `3` actions, min Mastery Seam = `2` actions + `S301` Puzzle Skip + `GATE ok`!
      * LIVE South `(26..28, 48)` <-> `692 (49, 63, down)` & LIVE North `(26..28, 6)` <-> `685 (27, 44, up)`!
      * ALL 2 verified PBS trainers (`BLACKBELT Harlan`, `HIKER Slate`)!
  - 685 Grudgestone Quarry B1F (55x51, TS 57 PF Rejuv Cave, Exact `cx=27` Symmetrical Gem Sanctum, :CAVE):
      * Exact `cx=27` mirrored crystal-seam colonnade over subterranean quarry sumps!
      * Static Gem-Seam Guardian **Sableye (Lv 44)** (`S818`, `Followers/SABLEYE` at `(27, 17)`),
        **Canon Hidden Z-Crystal `ROCKIUMZ`** (`design/TRIAL_EVENTS.yaml`, `badges >= 8`, `(27, 15)`),
        **Canon `TM60` Drain Punch + `ROCKGEM` Relic Pedestal** (`WORLD.md`, `S819`, `(27, 21)`),
        Hanging Root Curtain (`S171` Hollow Sanctuary hook), LIVE South `(26..28, 46)` <-> `684 (27, 8, down)`,
        and ALL 2 verified PBS trainers (`CRUSHGIRL Rhona`, `POKEMANIAC Digby`)!
  - 688 Echo Coliseum (74x58, TS 60 PF Rejuv Lumen, Outdoor Concentric Bleed Amphitheatre, :BLEED):
      * Dramatic 3-tier concentric terraced stone fighting amphitheatre (`cx=37, cy=31`) with sunken
        glass-rimmed Bleed pit, Field Notes trigger, Canon 3-line **Echo** memory loop (`"...Uncle Rowan?"`),
        Static Bleed-Touched **Timburr (Lv 42)** (`S820`, `Followers/TIMBURR`), Echo Reliquary (`S821` ->
        `EXPERTBELT` + `MUSCLEBAND`), LIVE North `(35..39, 0)` <-> `692 (82, 67, up)`, and ALL 1 verified
        PBS trainer (`CHANNELER Calliope`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6g_ironreach_quarry_echo.py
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
from cavekit import FLOOR, TER, MASS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import wyrmrest_gym as WG
import sovereigns_ascent as SA
import batch6e_ashkaar_highways as P6EH
import batch6e_cinderhorn_volcano as P6EC
import batch6f_ossaria_highlands as P6FA
import batch6f_miasma_fen_caverns as P6FC
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents,
    _embed_minemouth, _seal_cutoff_rims, _paint_waterfall,
)

TID_CAVE = 57    # 684 Grudgestone Quarry, 685 Grudgestone Quarry B1F
TID_LOCKS = 58   # 672 The Long Drop, 692 The Tailings (matches 260 Ironreach!)
TID_LUMEN = 60   # 688 Echo Coliseum

POS_672 = [0, 16, 12]
POS_684 = [0, 15, 14]
POS_688 = [0, 17, 14]
POS_692 = [0, 15, 13]

# Canonical Story Flag IDs (`design/FLAGS.md`)
V_CH9_STEP = 130
S_HOLLOW_SANC_OPEN = 171
S_PUZZLE_SKIP = 301

# Local Batch 6G Part B Switches (reserved 812, 814..821, 823 — verified 100% free repo-wide!)
S_ADIT_672 = 812            # 672 The Long Drop: Secret Pit-Fighter's Iron-Handprint Side Adit
S_BRIDGE_A_684 = 814        # 684 Grudgestone Quarry 1F: West Counterweight Haul-Span A raised
S_BRIDGE_B_684 = 815        # 684 Grudgestone Quarry 1F: East Counterweight Haul-Span B raised
S_BRIDGE_C_684 = 816        # 684 Grudgestone Quarry 1F: North Derrick & NW Seam Haul-Span C raised
S_DERRICK_BRAKE_684 = 817   # 684 Grudgestone Quarry 1F: Central Derrick Brake released (opens North B1F portcullis!)
S_SABLEYE_685 = 818         # 685 Grudgestone Quarry B1F: Static Gem-Seam Guardian Sableye (Lv 44) settled
S_TM60_685 = 819            # 685 Grudgestone Quarry B1F: Grudgestone Relic Pedestal (TM60 Drain Punch + ROCKGEM)
S_TIMBURR_688 = 820         # 688 Echo Coliseum: Static Bleed-Touched Timburr (Lv 42) settled
S_RELIQ_688 = 821           # 688 Echo Coliseum: Echo Coliseum Bleed Reliquary (EXPERTBELT + MUSCLEBAND)
S_ENGINE_692 = 823          # 692 The Tailings: Secret Tailings Slide Buried Engine House (ASSAULTVEST + IRONBALL)

# Register 4-row quarry stone (`cvB4_g6`) & slate (`cvZ4_g6`) cave kits on TS 57!
if 'cvB4_g6' not in K.KITS:
    DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4_g6')
if 'cvZ4_g6' not in K.KITS:
    DK.extend_cliff_rows('cvZ', total_rows=4, register_as='cvZ4_g6')

T57_GRATE = int(RC.resolve(np.array([[[P1('lm_grate')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
T57_GATE = int(RC.resolve(np.array([[[P1('cr_yellow_c')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])


def _seal_cutoff_strict(Lr, tid, start, rng, rock_keys=('E_rock0', 'E_rock1')):
    """Guarantee ZERO cut-off walkable cells remain (e.g. under L2 treetop overhangs on decorative outer rims)."""
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1], Lr.shape[2]
    ok = np.array([[B.cell_passable(Lr, ts, x, y) for x in range(W)] for y in range(H)])
    seen = np.zeros_like(ok)
    q = deque([start])
    seen[start[1], start[0]] = True
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and ok[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((nx, ny))
    cut = ok & (~seen)
    ys, xs = np.where(cut)
    if len(xs) == 0:
        return 0
    rocks = [int(RC.resolve(np.array([[[P1(k)]]], dtype=np.int32), tid)[0, 0, 0]) for k in rock_keys]
    n = 0
    for x, y in zip(xs, ys):
        xi, yi = int(x), int(y)
        if B.cell_passable(Lr, ts, xi, yi):
            Lr[1, yi, xi] = rng.choice(rocks)
            if B.cell_passable(Lr, ts, xi, yi):
                Lr[2, yi, xi] = 0
            n += 1
    return n


# =================================================================================================
# EXPLICIT EXHAUSTIVE BFS PUZZLE PROOF (684 Grudgestone Quarry 1F: Counterweight Haul-Bridges & Derrick Brake!)
# =================================================================================================
def verify_grudgestone_puzzle_bfs():
    """Exhaustively prove solvability, minimum action budgets, conservation invariant (A^B^C == 0),
    0 bypasses, and 0 soft-locks from EVERY reachable `(zone, a, b, c, brake_released)` state!

    Zones:
      0 = South Quarry Floor & Central Derrick Hub (connected to 692 entrance; holds Capstan C1 [A^1, B^1],
          Central Derrick Brake Lever [sets brake=1 iff (A=0, B=1, C=1)], and Foreman Reset Pulley)
      1 = West Slate Ledge (connected to Zone 0 iff Bridge A == 1; holds Capstan C2 [B^1, C^1] — never drops A!)
      2 = East Derrick Bench (connected to Zone 0 iff Bridge B == 1; holds Capstan C3 [A^1, C^1] — never drops B!)
      3 = North B1F Descent Chamber -> 685 (connected to Zone 0 iff Bridge C == 1 AND brake_released == 1!)
      4 = NW Quarry Mastery Seam -> TM80 ROCKSLIDE (connected to Zone 1 iff Bridge C == 1!)
    """
    init = (0, 0, 0, 0, 0)  # (zone, A, B, C, brake_released)

    def _neighbors(st, allow_capstans=True):
        z, a, b, c, brk = st
        out = []
        if z == 0:
            if a:
                out.append(((1, a, b, c, brk), 'cross_BridgeA_to_West'))
            if b:
                out.append(((2, a, b, c, brk), 'cross_BridgeB_to_East'))
            if c and brk:
                out.append(((3, a, b, c, brk), 'cross_BridgeC_to_B1F'))
            if allow_capstans:
                out.append(((0, a ^ 1, b ^ 1, c, brk), 'crank_C1(A,B)'))
                if a == 0 and b == 1 and c == 1 and brk == 0:
                    out.append(((0, a, b, c, 1), 'release_DerrickBrake'))
                if a or b or c:
                    out.append(((0, 0, 0, 0, brk), 'reset_Counterweights'))
        elif z == 1:
            if a:
                out.append(((0, a, b, c, brk), 'cross_BridgeA_to_Hub'))
            if c:
                out.append(((4, a, b, c, brk), 'cross_BridgeC_to_MasterySeam'))
            if allow_capstans:
                out.append(((1, a, b ^ 1, c ^ 1, brk), 'crank_C2(B,C)'))
        elif z == 2:
            if b:
                out.append(((0, a, b, c, brk), 'cross_BridgeB_to_Hub'))
            if allow_capstans:
                out.append(((2, a ^ 1, b, c ^ 1, brk), 'crank_C3(A,C)'))
        elif z == 3:
            if c and brk:
                out.append(((0, a, b, c, brk), 'cross_BridgeC_to_Hub'))
        elif z == 4:
            if c:
                out.append(((1, a, b, c, brk), 'cross_BridgeC_to_West'))
        return out

    # 1. Exhaustive BFS over ALL reachable joint states
    q = deque([(init, [])])
    seen = {init: []}
    b1f_sol = None
    seam_sol = None
    bypass = False

    while q:
        st, path = q.popleft()
        z, a, b, c, brk = st
        if (a ^ b ^ c) != 0:
            bypass = True
        if a == 1 and b == 1 and c == 1:
            bypass = True
        if z == 3 and not (c == 1 and brk == 1):
            bypass = True
        if z == 4 and not (a == 1 and c == 1):
            bypass = True
        if z == 3 and b1f_sol is None:
            b1f_sol = path
        if z == 4 and seam_sol is None:
            seam_sol = path
        for nst, act in _neighbors(st, allow_capstans=True):
            if nst not in seen:
                seen[nst] = path + [act]
                q.append((nst, path + [act]))

    assert not bypass, 'Grudgestone Quarry 1F: PUZZLE BYPASS / CONSERVATION VIOLATION!'
    assert b1f_sol is not None, 'Grudgestone Quarry 1F: B1F Descent UNSOLVABLE!'
    assert seam_sol is not None, 'Grudgestone Quarry 1F: NW Mastery Seam UNSOLVABLE!'

    # 2. Prove non-triviality: ZERO goals reachable with capstans untouched!
    q0 = deque([init])
    vis0 = {init}
    while q0:
        cur = q0.popleft()
        assert cur[0] not in (3, 4), f'Grudgestone Quarry 1F: Goal zone {cur[0]} reachable without puzzle!'
        for nxt, _ in _neighbors(cur, allow_capstans=False):
            if nxt not in vis0:
                vis0.add(nxt)
                q0.append(nxt)

    # 3. Prove ZERO soft-locks from EVERY reachable state!
    soft_locks = 0
    for st in seen:
        qq = deque([st])
        vis = {st}
        got_hub = got_b1f = got_seam = False
        while qq:
            cur = qq.popleft()
            if cur[0] == 0:
                got_hub = True
            if cur[0] == 3:
                got_b1f = True
            if cur[0] == 4:
                got_seam = True
            for nxt, _ in _neighbors(cur, allow_capstans=True):
                if nxt not in vis:
                    vis.add(nxt)
                    qq.append(nxt)
        if not (got_hub and got_b1f and got_seam):
            soft_locks += 1
    assert soft_locks == 0, f'Grudgestone Quarry 1F: {soft_locks} soft-lock state(s) detected!'

    b1f_acts = [a for a in b1f_sol if a.startswith(('crank_', 'release_'))]
    seam_acts = [a for a in seam_sol if a.startswith(('crank_', 'release_'))]
    print(f'  [GRUDGESTONE 684 BFS PROOF PASS] joint_states={len(seen)} | conservation(A^B^C==0)=100% | '
          f'bypasses=0 | soft_locks=0 | B1F_min_acts={len(b1f_acts)} ({b1f_acts}) | '
          f'MasterySeam_min_acts={len(seam_acts)} ({seam_acts})')
    return {
        'states': len(seen),
        'b1f_acts': b1f_acts,
        'seam_acts': seam_acts,
        'bypasses': 0,
        'soft_locks': 0,
    }


def _switch_portcullis_tile(name, at, brake_sw, bridge_sw, with_hint=False):
    """Passable iron haul-grate ONLY when BOTH Derrick Brake (`brake_sw`) AND Bridge C (`bridge_sw`) are ON (or `S_PUZZLE_SKIP`)."""
    hint_cmds = [
        'Heavy quarry counterweight blocks lock the northern descent! Balance the haul-spans to A=SLACK, B=RAISED, C=RAISED, then pull the Central Derrick Brake Lever!',
    ] if with_hint else []
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'tile': T57_GATE},
                'trigger': 'action',
                'through': False,
                'commands': hint_cmds,
            },
            {
                'cond': {'switch': brake_sw, 'switch2': bridge_sw},
                'graphic': {'tile': T57_GRATE},
                'trigger': 'action',
                'through': True,
                'priority': 0,
                'commands': [],
            },
            {
                'cond': {'switch': S_PUZZLE_SKIP},
                'graphic': {'tile': T57_GRATE},
                'trigger': 'action',
                'through': True,
                'priority': 0,
                'commands': [],
            },
        ],
    }


# =================================================================================================
# 1. MAP 672 — THE LONG DROP (64x130, TS 58 PF Rejuv Locks, Shaft Road Canyon, :SCRAPYARD)
#    CRITICAL LIVE INCOMING WARPS:
#      - 594_wallshadow_row.yaml -> 672 (32, 4, down)
#      - 260_ironreach.yaml      -> 672 (32, 126, up)
# =================================================================================================
def build_672():
    """The Long Drop: Ironreach's dramatic 64x130 vertical shaft-road plunging off Zenith's west rim
    straight down into Nadir, featuring the Winding-Tower, Canon Ch9 'The Cage' Mandate checkpoint
    (`V130 1->2`), 5-row descending switchbacks, blue waterfall sump chasms, Secret Pit-Fighter's
    Iron-Handprint Side Adit (`S812`), and ALL 3 verified PBS trainers (`Latch`, `Dregs`, `Marlow`)."""
    W, H = 64, 130
    rng = random.Random(67201)
    z_kit = 'cvZ5_f6' if 'cvZ5_f6' in K.KITS else 'rw5_f6'
    q_kit = 'qy5_f6' if 'qy5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'rw5_f6', 2: q_kit, 3: z_kit, 'default': 'rw5_f6'}
    m = K.RMap(W, H, TID_LOCKS, seed=67201, water='Sea Cave', kit=kdict)
    m.auto = {
        'w': ('Sea Cave', 'pf'),
        'p': ('Cave Pool', 'pf'),
        'l': ('Lock Water', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Monumental Descending Multi-Tier Shaft-Road Gorge (5-Row Industrial Cliffs!) ---
    # Every terrace steps DOWN southward from Crown Road (`y=0`, `(32, 4)`) to Ironreach (`y=129`, `(32, 126)`):
    #   Tier A (ht=3, y=0..22): Crown Road Winding-Tower Junction & Mandate Checkpoint (`V130 1->2`)!
    #   Tier B (ht=2, y=23..47): Upper Shaft Switchback & Ore-Cart Gantry!
    #   Tier C (ht=1, y=48..83): Mid-Shaft Gallery (West Iron-Handprint Side Adit `S812`, Campfire, Sump Chasm!)
    #   Tier D (ht=2, y=84..104): Lower Switching Shelf (approached via south side-stair? No — keep `ht=2` step
    #           stepping DOWN only: better yet, use `ht=3` y=0..28 -> `ht=2` y=29..68 -> `ht=1` y=69..129, with
    #           two dramatic lateral cliff-gallery ledges at `ht=2` flanking the lower canyon so EVERY main drop goes down!)
    m.ht[:] = 1
    m.ht[0:68, 5:59] = 2
    m.ht[0:26, 5:59] = 3
    # Sculpted curved cliff setbacks breaking straight lines
    m.ht[23:26, 5:14] = 2
    m.ht[23:26, 50:59] = 2
    m.ht[64:68, 5:15] = 1
    m.ht[64:68, 49:59] = 1
    # Lower Canyon Side-Terraces (`ht=2`) framing the Ironreach approach!
    m.ht[88:106, 6:22] = 2
    m.ht[88:106, 42:58] = 2
    # Deep outer canyon walls (`ht=3`) along extreme East/West rock edges
    m.ht[0:130, 0:5] = 3
    m.ht[0:130, 59:64] = 3

    # Grand 5-Row Shaft-Road Descending Staircases!
    m.stairs(29, 25, w=6, n=5, c='.')     # Winding-Tower Grand Descent Stair (`ylip=25 -> lands y=30`)!
    m.stairs(16, 67, w=5, n=5, c='.')     # West Mid-Shaft Switchback Descent (`ylip=67 -> lands y=72`)!
    m.stairs(42, 67, w=5, n=5, c='.')     # East Mid-Shaft Switchback Descent (`ylip=67 -> lands y=72`)!
    m.stairs(13, 105, w=4, n=5, c='.')    # Lower West Gallery Stair (`ylip=105 -> lands y=110`)!
    m.stairs(47, 105, w=4, n=5, c='.')    # Lower East Gallery Stair (`ylip=105 -> lands y=110`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Subterranean Sump Chasms (`PF Sea Cave` + glowing `PF Cave Pool`, 0 walkable water!) spanned by iron-grate bridges!
    chasm_mask = np.zeros((H, W), dtype=bool)
    chasm_mask[44:54, 10:54] = True       # Upper Sump Chasm (`ht=2`, bridged West & East!)
    chasm_mask[64:67, 27:38] = True       # Upper Waterfall Runoff Trough feeding twin falls cleanly!
    chasm_mask[72:76, 26:39] = True       # Lower Recessed Waterfall Plunge Basin receiving both cascades!
    chasm_mask[78:86, 10:54] = True       # Lower Sump Chasm (`ht=1`, bridged Center along `x=28..36`!)
    chasm_mask[112:120, 8:24] = True      # SW Cage-Foot Drainage Sump
    chasm_mask[112:120, 40:56] = True     # SE Cage-Foot Drainage Sump
    chasm_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, chasm_mask, 'Sea Cave', 'pf', cls_char='w')
    m.ht[chasm_mask] = 0

    glow_mask = np.zeros((H, W), dtype=bool)
    glow_mask[46:52, 26:38] = True
    glow_mask[73:75, 28:37] = True        # Glowing plunge-pool core right beneath twin waterfalls!
    glow_mask[80:84, 14:24] = True
    glow_mask[80:84, 40:50] = True
    glow_mask &= chasm_mask
    P6A._paint_auto_mask(m, glow_mask, 'Cave Pool', 'pf', cls_char='p')

    # Twin Animated Blue Runoff Waterfalls pouring down the 5-row industrial shaft cliffs into the plunge basin!
    _paint_waterfall(m, 28, 30, 67, 72, bottom_row=True)
    _paint_waterfall(m, 34, 36, 67, 72, bottom_row=True)

    # Value-Separated Industrial Shaft Road & Switching Yards
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:26, 29:36] = True         # North Crown Road Winding-Tower Avenue (`(32, 4)` spotless!)
    road_mask[14:22, 16:48] = True        # Winding-Tower & Mandate Checkpoint Courtyard!
    road_mask[25:44, 29:36] = True        # Upper Descent Spine
    road_mask[38:44, 15:49] = True        # Upper Sump North Gantry!
    road_mask[43:68, 16:22] = True        # West Switchback Shaft Gallery!
    road_mask[43:68, 42:48] = True        # East Switchback Shaft Gallery!
    road_mask[56:62, 16:48] = True        # Mid-Shaft Cross-Gallery & Secret Adit Approach (`x=10..22`)!
    road_mask[56:62, 10:20] = True        # West Iron-Handprint Side Adit Forecourt!
    road_mask[71:79, 15:26] = True        # Lower West Campfire Platform (flanks plunge basin!)
    road_mask[71:79, 39:49] = True        # Lower East Platform (flanks plunge basin!)
    road_mask[76:79, 15:49] = True        # Lower Sump North Promenade curving south of plunge basin!
    road_mask[76:130, 29:36] = True       # GRAND LOWER SHAFT AVENUE -> `260 Ironreach` (`(32, 126)` spotless!)
    road_mask[106:112, 12:52] = True      # Lower Gallery Approach Crosswalk!
    road_mask[92:106, 12:18] = True       # Lower West Gallery Deck
    road_mask[92:106, 46:52] = True       # Lower East Gallery Deck

    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    low_f = [P1('lm_low0'), P1('lm_low1'), P1('lm_road0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if h == 3 else pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = pave[(x + y) % 2]
            else:
                m.L[0, y, x] = low_f[(x * 3 + y) % 3]

    # Riveted Iron-Grate Catwalk Bridges crossing the Sump Chasms (`depthkit` casts crisp under-bridge shadows!)
    bridges = [
        P6A._paint_bridge_v(m, 16, 21, 43, 55, style='grate'),  # West Upper Sump Catwalk!
        P6A._paint_bridge_v(m, 42, 47, 43, 55, style='grate'),  # East Upper Sump Catwalk!
        P6A._paint_bridge_v(m, 29, 35, 77, 87, style='grate'),  # Center Lower Sump Grand Gantry!
    ]

    # --- 2. HERO LANDMARKS: Winding-Tower, Mandate Checkpoint, Iron-Handprint Adit & Ore Rails ---
    bldgs = []
    # Winding-Tower Headhouse flanking the North Crown Road Shaft Entry (`(32, 4)` wide open!)
    P6A._stamp_into(m, W, H, 'gt_tower', 24, 3, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 37, 3, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_crane', 19, 12, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 42, 13, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_lift', 24, 15, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_lift', 38, 15, solid=True, top_rows=2, record_bldg=bldgs)
    # Lower Ironreach Cage-Foot Gate Towers (`y=118..124`, flanking `(32, 126)` cleanly!)
    P6A._stamp_into(m, W, H, 'gt_tower', 24, 120, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 37, 120, solid=True, top_rows=2, record_bldg=bldgs)
    # Secret Pit-Fighter's Iron-Handprint Side Adit (`pf_minemouth` at `(9, 55)` -> doorway `(10, 57)`!)
    _embed_minemouth(m, W, H, 9, 55)

    # Nadir Ore-Cart Rail Spurs along the Shaft Galleries
    P6EH._paint_rail_line(m, [(15, 34), (27, 34)])
    P6EH._paint_rail_line(m, [(37, 34), (49, 34)])
    P6EH._paint_rail_line(m, [(24, 59), (40, 59)])
    P6EH._paint_rail_line(m, [(20, 74), (27, 74)])
    P6EH._paint_rail_line(m, [(37, 74), (44, 74)])

    # Industrial Gantry Lamps, Braziers, Ore Carts, Barricades & Mid-Shaft Campfire
    for nm, px, py in (
        ('sh_campfire', 23, 75),
        ('pf_barricade', 27, 18), ('pf_barricade', 36, 18),
        ('lm_arclamp', 28, 7), ('lm_arclamp', 36, 7),
        ('lm_arclamp', 28, 22), ('lm_arclamp', 36, 22),
        ('lm_arclamp', 28, 88), ('lm_arclamp', 36, 88),
        ('lm_arclamp', 28, 122), ('lm_arclamp', 36, 122),
        ('pf_lantern', 15, 42), ('pf_lantern', 48, 42),
        ('pf_lantern', 15, 56), ('pf_lantern', 48, 56),
        ('pf_lantern', 12, 96), ('pf_lantern', 51, 96),
        ('cv_cart', 17, 34), ('cv_cart', 47, 34), ('cv_cart', 32, 59),
        ('hb_barrels', 14, 17), ('hb_boxes', 47, 17),
        ('hb_crates4', 20, 91), ('hb_crates4', 42, 91),
        ('fw_brazier', 12, 58), ('fw_brazier', 32, 110),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense Dark Industrial Rim Boulders & Twisted Canyon Pines on Outer Canyon Walls
    rim_mask = np.zeros((H, W), dtype=bool)
    rim_mask[:, 0:14] = True
    rim_mask[:, 50:64] = True
    rim_mask[28:38, 11:27] = True
    rim_mask[28:38, 37:53] = True
    rim_mask[88:104, 21:28] = True
    rim_mask[88:104, 36:43] = True
    rim_mask[112:128, 6:26] = True
    rim_mask[112:128, 38:58] = True
    rim_mask &= (~road_mask) & (~chasm_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_canopy(m, W, H, rim_mask, rng,
                 trees=('nt_pine_a', 'nt_pine_blue', 'nt_deadtree', 'ak_rock2'),
                 step_x=2, step_y=2)

    # Crisp Natural Shaft-Rock & Industrial Moss Dressings (ZERO opaque lm_wear/lm_junk squares on paved stone plazas!)
    _dress_ground_natural(m, W, H, [
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('cv_mud0'), P1('gr_tuft0'), P1('gr_tuft1'),
        P1('cv_fung0'), P1('lm_bleed0'),
    ], rng, road_mask, prob=0.92, exclude_rects=[(24, 0, 40, 24), (28, 120, 36, 130), (9, 54, 14, 60)])

    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2'), P1('cs_wrockb0')]
    for y in range(2, H - 2):
        for x in range(5, W - 5):
            if chasm_mask[y, x] and m.cls[y, x] in ('w', 'p') and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                in_wf_zone = (64 <= y <= 73 and 27 <= x <= 37)
                r = rng.random()
                if r < 0.42 and not in_wf_zone and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                    P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                elif r < 0.50 and not in_wf_zone and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                    P6A._stamp_into(m, W, H, 'hb_post1', x, y - 1, solid=True, top_rows=1)
                elif r < 0.84 and not (67 <= y <= 72 and 27 <= x <= 37):
                    m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'p', 'b') and m.L[1, y, x] == 0:
                if not (24 <= x <= 40 and y <= 24) and not (29 <= x <= 35 and y >= 120):
                    if rng.random() < 0.26:
                        m.L[1, y, x] = rng.choice((P1('gr_tuft0'), P1('lm_bleed0')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~chasm_mask) & (~m.cliff) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_deadtree', 'ak_rock2', 'nt_boulder', 'nt_pine_a', 'gd_spire'), count=340)

    Lr = RC.resolve(m.L, TID_LOCKS).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_LOCKS, start=(32, 4), rng=rng,
                      canopy_keys=('nt_pine_a', 'nt_deadtree', 'ak_rock2'))

    avoid_pts = [(32, 0), (32, 4), (32, 126), (32, 129), (10, 57), (10, 58), (32, 20)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LOCKS,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid_pts,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [672 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (594, 260), Canon Ch9 "The Cage" Checkpoint, Secret Adit S812 & ALL 3 PBS Trainers ---
    E = []
    # LIVE North Exit -> `594 Wallshadow Row (122, 69, 'up')` (594 transfers to 672 `(32, 4, down)`)!
    P6A._warp_strip(E, 'North Crown Road to Wallshadow Row', [(x, 0) for x in range(30, 35)], 594, 122, 69, 'up', se='Door exit')
    # LIVE South Exit -> `260 Ironreach (20, 7, 'down')` (260 transfers to 672 `(32, 126, up)`)!
    P6A._warp_strip(E, 'South Cage-Foot to Ironreach', [(x, 129) for x in range(30, 35)], 260, 20, 7, 'down', se='Door enter')

    # CANON CH9 BEAT "THE CAGE" (`story/27_SCRIPT_CH9.md`, advances `V130 1 -> 2`!)
    cage_rb = (
        f'if $game_variables[{V_CH9_STEP}] >= 2\n'
        '  pbMessage(_INTL("Directorate Officer: You\'re already cleared on the list, Null. Take the shaft road on down to Ironreach."))\n'
        'else\n'
        '  pbMessage(_INTL("Directorate Officer: Mandate checkpoint. Nadir lifts are Lattice assets. Hand on the plate."))\n'
        '  pbSEPlay("Mining reveal", 80, 120) rescue nil\n'
        '  pbMessage(_INTL("You press your palm to the brass scanner plate. It chimes once... and prints: NULL."))\n'
        '  pbMessage(_INTL("Directorate Officer: ...You\'re the null. You\'re on everybody\'s list. \'Do not detain.\' I\'d love to know why."))\n'
        '  pbMessage(_INTL("Directorate Officer: That\'s the one who walked in the Lowlight."))\n'
        '  pbMessage(_INTL("The brass barrier rattles open! Scratched into the shaft-wall beside the hoist are hundreds of tiny tally marks: \'COUNT THEM. IT HELPS.\'"))\n'
        f'  $game_variables[{V_CH9_STEP}] = 2 if $game_variables[{V_CH9_STEP}] < 2\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Directorate Checkpoint Officer W', 'at': [30, 18],
        'pages': [{'graphic': {'sprite': 'trainer_MERIDIAN_DIRECTORATE', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': cage_rb}]}],
    })
    E.append(P6A._npc('Directorate Checkpoint Officer E', [34, 18], 'trainer_MERIDIAN_DIRECTORATE', 'left', [
        'Directorate Officer: Keep moving, traveller. The winding-cage hauls ore up two hours and drops miners down one.',
    ]))
    # Touch trigger on the checkpoint lane (`y=19`) so arriving from Crown Road plays "The Cage" automatically once if V130 == 1!
    cage_auto_rb = (
        f'if $game_variables[{V_CH9_STEP}] == 1\n'
        + cage_rb + '\n'
        + 'end'
    )
    for idx, cx_t in enumerate((30, 31, 32, 33, 34), 1):
        E.append({
            'type': 'event', 'name': f'The Cage Checkpoint Trigger {idx}', 'at': [cx_t, 19],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': cage_auto_rb}]},
            ],
        })

    # Secret Pit-Fighter's Iron-Handprint Side Adit (`S812` -> `BLACKBELT` + `METALCOAT`)!
    adit_rb = (
        f'if $game_switches[{S_ADIT_672}]\n'
        '  pbMessage(_INTL("PIT-FIGHTER\'S HANDPRINT ADIT — A deep five-fingered print pressed straight into cold iron by an Ironreach Open champion."))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 75, 115) rescue nil\n'
        '  pbMessage(_INTL("Inside the side adit sealed with a pit-fighter\'s iron handprint rest a seasoned Black Belt and a gleaming Metal Coat!"))\n'
        '  pbReceiveItem(:BLACKBELT)\n'
        '  pbReceiveItem(:METALCOAT)\n'
        f'  $game_switches[{S_ADIT_672}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Iron-Handprint Side Adit Secret', 'at': [10, 57],
              'pages': [{'trigger': 'action', 'commands': [{'script': adit_rb}]}]})

    # Mid-Shaft Campfire Medic & Miner NPCs
    E.append(P6A._medic_npc(
        'Shaft-Road Stoker', [26, 77], 'NPC 21', 'left',
        'Stoker: Halfway down the Long Drop! Miners stop here to catch their breath on the haul back up. Warm up your Pokémon by the fire?',
        'Stoker: All patched up! Ironreach\'s chalk circles aren\'t far below.',
    ))
    E.append(P6A._npc('Winding-Tower Brakeman', [40, 17], 'NPC 20', 'down', [
        'Brakeman: Why\'s it one hour down and two hours up? Gravity\'s free on the way down and the Lattice taxes the steam on the way back up!',
    ]))
    E.append(P6A._sign('Cage Wall Tally', [29, 21],
                       'Scratched into the dark iron shaft wall are hundreds of neat vertical tally marks. Beneath them: "COUNT THEM. IT HELPS."'))
    E.append(P6A._sign('Long Drop Road Sign', [35, 8],
                       'THE LONG DROP — Ironreach\'s front door. ↓ Ironreach (NADIR) · ↑ the Crown Road. One hour down. Two hours up. Nobody knows why it\'s an extra hour up. Everybody knows.'))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 672 (`pbs/trainers.txt: # Map 672 The Long Drop`)!
    E.append(P6B._trainer_event(
        'Burglar Latch', [19, 39], 'trainer_BURGLAR', 'right',
        'BURGLAR', 'Latch',
        'Burglar Latch: Directorate put scanners at the top, so folks like me work the shaft galleries! Empty your pockets!',
        'Burglar Latch: The cage only goes down. Like my luck.',
        field='SCRAPYARD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Cue Ball Dregs', [45, 58], 'trainer_CUEBALL', 'left',
        'CUEBALL', 'Dregs',
        'Cue Ball Dregs: Think you\'re tough enough for Ironreach\'s Iron Pit? Let\'s test your footing on the Long Drop first!',
        'Cue Ball Dregs: Nobody takes the lift for the view.',
        field='SCRAPYARD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Gambler Marlow', [31, 98], 'trainer_GAMBLER', 'right',
        'GAMBLER', 'Marlow',
        'Gambler Marlow: I\'ve got twenty-to-one odds on myself against any kid coming down from Topside! Care to take the action?',
        'Gambler Marlow: I had odds on myself. Long ones, it turns out.',
        field='SCRAPYARD', sight=4,
    ))

    # Collectibles
    E.append(P6A._item_ball([15, 96], 'IRONBALL', 'Item 672 IronBall'))
    E.append(P6A._item_ball([49, 96], 'MAXPOTION', 'Item 672 MaxPotion'))
    E.append(P6A._item_ball([47, 37], 'ULTRABALL', 'Item 672 UltraBall'))
    E.append(P6A._hidden_item([32, 114], 'NUGGET', 'Hidden 672 Nugget'))

    P6A._seal_cells(Lr, TID_LOCKS, [(35, 8), (29, 21), (10, 57)])
    PG.guard(Lr, TID_LOCKS, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LOCKS, E, start=(32, 4), label='672 The Long Drop',
        check_rubric=True, outdoor=True,
        must_be_clear=[(32, 0), (32, 4), (32, 126), (32, 129), (10, 58), (32, 20), (32, 82)],
    )

    spec = {
        'id': 672,
        'name': 'The Long Drop',
        'parent': 260,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 50},
        'field': 'SCRAPYARD',
        'tone': [-14, -8, -4, 14],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_672,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LOCKS,
        'events': E,
    }
    P6A._write_spec(672, Lr, spec, '672_the_long_drop.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ironreach_quarry_echo.py (Batch 6G): 672 The Long Drop (64x130, TS 58, live <-> 594/260 + Ch9 The Cage).\n')
    return Lr


# =================================================================================================
# 2. MAP 692 — THE TAILINGS (100x70, TS 58 PF Rejuv Locks, Outdoor Mine-Waste Hills, :SCRAPYARD)
#    CRITICAL LIVE INCOMING WARP:
#      - 260_ironreach.yaml Tailings Road Exit -> 692 (98, 35, left)
# =================================================================================================
def build_692():
    """The Tailings: Sweeping 100x70 grey mine-waste cones outside Ironreach linking Ironreach (260),
    The Rootdeep (680), Grudgestone Quarry (684) & Echo Coliseum (688). Hosts canon Ch10 Sledging Boy &
    Directorate Barrier Ramp, Mandate Notice, Secret Buried Engine House (`S823`), and ALL 3 PBS trainers!"""
    W, H = 100, 70
    rng = random.Random(69201)
    q_kit = 'qy5_f6' if 'qy5_f6' in K.KITS else 'rw5_f6'
    z_kit = 'cvZ5_f6' if 'cvZ5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'rw5_f6', 2: q_kit, 3: z_kit, 'default': 'rw5_f6'}
    m = K.RMap(W, H, TID_LOCKS, seed=69201, water='Sea Cave', kit=kdict)
    m.auto = {
        'w': ('Sea Cave', 'pf'),
        'p': ('Cave Pool', 'pf'),
        'l': ('Lock Water', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Grey Mine-Waste Tailings Cones & Quarry Approach (5-Row Cliffs!) ---
    m.ht[:] = 1
    # NW Giant Slag Cone (hosts Secret Tailings Slide Buried Engine House `S823`!)
    m.ht[8:22, 8:32] = 2
    m.ht[8:13, 8:16] = 3
    # North-Central Sledging Cone (where the Sledging Boy rides his shovel down toward the Directorate Barrier!)
    m.ht[8:26, 40:68] = 2
    m.ht[8:14, 46:62] = 3
    m.ht[22:26, 40:46] = 1
    m.ht[22:26, 62:68] = 1
    # NE Ore-Dumping Cone overlooking Ironreach East Gate (`(98, 35)` wide open at `ht=1`!)
    m.ht[8:25, 74:94] = 2
    # SW Tailings Rim Cone flanking the South-Center Grudgestone Quarry Mouth (`x=48..50, y=59..61`!)
    m.ht[44:58, 12:36] = 2
    # Quarry Entrance Cliff Wall (`ht=2`, y=50..57, x=41..58) -> 5-row cliff covers y=57..61, `pf_minemouth` at (48, 59) opens straight onto y=62!
    m.ht[50:58, 41:58] = 2
    # Outer perimeter waste ridges (`ht=3`)
    m.ht[0:6, 0:100] = 3
    m.ht[64:70, 0:42] = 3
    m.ht[64:70, 56:76] = 3
    m.ht[64:70, 88:100] = 3

    # Grand 5-Row Slag-Cone & Quarry Stairs!
    m.stairs(18, 21, w=4, n=5, c='.')     # NW Engine House Cone Stair (`ylip=21 -> lands y=26`)!
    m.stairs(52, 25, w=5, n=5, c='.')     # North-Central Sledging Cone Stair (`ylip=25 -> lands y=30`)!
    m.stairs(82, 24, w=4, n=5, c='.')     # NE Ore-Dump Overlook Stair (`ylip=24 -> lands y=29`)!
    m.stairs(22, 57, w=4, n=5, c='.')     # SW Waste Cone Stair (`ylip=57 -> lands y=62`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Subterranean Mine-Runoff Sumps (`PF Sea Cave` + glowing `PF Cave Pool`, 0 walkable water!)
    sump_mask = np.zeros((H, W), dtype=bool)
    sump_mask[38:48, 62:76] = True        # East Tailings Sump Pond (spanned by iron-grate bridge!)
    sump_mask[36:44, 24:36] = True        # West Leach Basin
    sump_mask[50:58, 66:76] = True        # SE Echo Gorge Sump
    sump_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, sump_mask, 'Sea Cave', 'pf', cls_char='w')
    m.ht[sump_mask] = 0

    glow_mask = np.zeros((H, W), dtype=bool)
    glow_mask[40:46, 65:73] = True
    glow_mask[38:42, 27:33] = True
    glow_mask &= sump_mask
    P6A._paint_auto_mask(m, glow_mask, 'Cave Pool', 'pf', cls_char='p')

    # Animated Runoff Waterfall pouring down the Quarry Bluff face!
    _paint_waterfall(m, 43, 45, 57, 61, bottom_row=True)

    # Value-Separated Haul Roads, Rail Yards & Quarry Approach
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[32:38, 34:100] = True       # MAIN EAST-WEST HAUL ROAD from `260 Ironreach` (`(98,35)` spotless!)
    road_mask[22:28, 0:42] = True         # WEST ROOTDEEP APPROACH -> `680 The Rootdeep` (`(0, 24)`)!
    road_mask[24:38, 35:42] = True        # West Junction connecting Main Road <-> Rootdeep Trail!
    road_mask[34:51, 47:54] = True        # South-Center Quarry Haul Road north of Quarry Bluff!
    road_mask[42:65, 58:63] = True        # East Quarry Bluff Approach Bypass -> Quarry Mouth Forecourt!
    road_mask[61:66, 45:63] = True        # Grudgestone Quarry Mouth Forecourt (`(49, 63)` spotless!)
    road_mask[34:70, 79:86] = True        # SE Echo Gorge Road -> `688 Echo Coliseum` (`(82, 69)`)!
    road_mask[25:36, 51:58] = True        # Central Sledging Ramp & Directorate Checkpoint Plaza!
    road_mask[15:26, 48:61] = True        # Upper Sledging Cone Deck!
    road_mask[14:27, 16:25] = True        # NW Buried Engine House Deck & Stair!
    road_mask[14:35, 80:87] = True        # NE Ore-Dump Overlook!
    road_mask[48:63, 21:28] = True        # SW Waste Cone Trail!

    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    low_f = [P1('lm_low0'), P1('lm_low1'), P1('lm_road0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if h >= 2 else pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif h >= 2:
                m.L[0, y, x] = low_f[(x + y) % 3]
            else:
                m.L[0, y, x] = low_f[(x * 5 + y * 3) % 3]

    # Riveted Iron-Grate Bridge crossing the East Sump Pond (`y=42..45, x=60..78`?) — connect Quarry Forecourt <-> Echo Gorge!
    bridges = [
        P6A._paint_bridge_h(m, 61, 77, 41, 44, style='grate'),
    ]

    # --- 2. HERO LANDMARKS: Grudgestone Quarry Mouth, Buried Engine House, Sledging Ramp & Ore Rails ---
    bldgs = []
    # Grudgestone Quarry Entrance (`pf_minemouth` embedded at `(48, 59)` -> doorway `(49, 61)` -> `684`!)
    _embed_minemouth(m, W, H, 48, 59)
    for ay in (60, 61, 62):
        m.cliff[ay, 49] = False
        m.taken[ay, 49] = False
        m.L[0, ay, 49] = P1('lm_plaza0')
        m.L[1, ay, 49] = 0
        m.L[2, ay, 49] = 0
    # Secret Tailings Slide Buried Engine House (`pf_minemouth` embedded at `(17, 11)` -> doorway `(18, 13)` -> `S823`!)
    _embed_minemouth(m, W, H, 17, 11)
    # Industrial Tailings Dumping Cranes, Wheelhouse & Salvage Sheds
    P6A._stamp_into(m, W, H, 'hb_crane', 56, 52, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 88, 28, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gl_shed', 11, 29, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 75, 58, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 87, 58, solid=True, top_rows=2, record_bldg=bldgs)

    # Nadir Ore-Cart Dump Rails running out of Ironreach across the Tailings (cleanly clear of Sledging Ramp!)
    P6EH._paint_rail_line(m, [(58, 35), (94, 35)])
    P6EH._paint_rail_line(m, [(54, 38), (54, 51)])
    P6EH._paint_rail_line(m, [(6, 25), (36, 25)])

    # Canon Ch10 Sledging Shovel (`pf_sledge`) + Directorate Barrier (`pf_barricade`) at bottom of central waste cone!
    for nm, px, py in (
        ('pf_sledge', 53, 30),
        ('pf_barricade', 51, 31), ('pf_barricade', 55, 31),
        ('sh_campfire', 64, 30),
        ('cv_cart', 60, 35), ('cv_cart', 84, 35), ('cv_cart', 18, 25),
        ('lm_arclamp', 92, 32), ('lm_arclamp', 92, 38),
        ('lm_arclamp', 5, 22), ('lm_arclamp', 5, 28),
        ('pf_lantern', 46, 61), ('pf_lantern', 53, 61),
        ('pf_lantern', 78, 64), ('pf_lantern', 86, 64),
        ('hb_barrels', 57, 37), ('hb_boxes', 44, 38),
        ('hb_crates4', 86, 15), ('fw_brazier', 53, 18),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense Rim Slag Crags & Twisted Nadir Pines around Outer Edges
    rim_mask = np.zeros((H, W), dtype=bool)
    rim_mask[0:8, 0:100] = True
    rim_mask[63:70, 0:43] = True
    rim_mask[63:70, 56:76] = True
    rim_mask[63:70, 88:100] = True
    rim_mask[6:20, 0:8] = True
    rim_mask[30:64, 0:10] = True
    rim_mask[40:64, 90:100] = True
    rim_mask &= (~road_mask) & (~sump_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_canopy(m, W, H, rim_mask, rng,
                 trees=('nt_pine_a', 'nt_deadtree', 'ak_rock2', 'nt_pine_blue'),
                 step_x=2, step_y=2)

    _dress_ground_natural(m, W, H, [
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('cv_mud0'), P1('gr_tuft0'), P1('gr_tuft1'),
        P1('cv_fung0'), P1('lm_bleed0'),
    ], rng, road_mask, prob=0.90, exclude_rects=[(45, 26, 62, 39), (92, 32, 100, 39), (0, 21, 8, 29), (46, 58, 53, 65), (78, 63, 87, 70)])

    # 100% Water-Safe Sump Accents (steam plumes, shoal rocks) — keep Sledging Ramp & paved haul roads clean!
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2'), P1('cs_wrockb0')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if sump_mask[y, x] and m.cls[y, x] in ('w', 'p') and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if (x + y) % 2 == 0 or (x * 3 + y) % 3 == 0:
                    r = rng.random()
                    if r < 0.36 and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                        P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                    elif r < 0.80:
                        m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'p', 'b') and m.L[1, y, x] == 0:
                if not (45 <= x <= 62 and 26 <= y <= 39) and not (x >= 93 and 32 <= y <= 38) and not (x <= 6 and 22 <= y <= 27) and not (47 <= x <= 52 and 59 <= y <= 65):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = rng.choice((P1('gr_tuft0'), P1('lm_bleed0')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~sump_mask) & (~m.cliff) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_deadtree', 'ak_rock2', 'nt_boulder', 'gd_spire', 'nt_pine_a'), count=130)

    Lr = RC.resolve(m.L, TID_LOCKS).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_LOCKS, start=(98, 35), rng=rng,
                      canopy_keys=('nt_pine_a', 'nt_deadtree', 'ak_rock2'))
    _seal_cutoff_strict(Lr, TID_LOCKS, start=(98, 35), rng=rng)

    avoid_pts = [(98, 35), (99, 35), (0, 24), (2, 24), (49, 61), (49, 63), (82, 67), (82, 69), (18, 13), (18, 14)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LOCKS,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid_pts,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [692 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (260, 680, 684, 688!), Ch10 Sledging Boy & Mandate Ramp, Secret S823 & 3 PBS Trainers ---
    E = []
    # LIVE East Exit -> `260 Ironreach (2, 21, 'right')` (260 transfers to 692 `(98, 35, left)`)!
    P6A._warp_strip(E, 'East Exit to Ironreach', [(99, y) for y in range(33, 38)], 260, 1, 21, 'right', se='Door exit')
    # LIVE West Exit -> `680 The Rootdeep (69, 98, 'left')`!
    P6A._warp_strip(E, 'West Road to The Rootdeep', [(0, y) for y in range(22, 27)], 680, 69, 98, 'left', se='Door enter')
    # LIVE South-Center Quarry Entrance -> `684 Grudgestone Quarry (27, 46, 'up')`!
    P6A._warp_strip(E, 'Entrance to Grudgestone Quarry', [(49, 61)], 684, 27, 46, 'up', se='Door enter')
    # LIVE South-East Gorge Trail -> `688 Echo Coliseum (37, 4, 'down')`!
    P6A._warp_strip(E, 'South-East Gorge to Echo Coliseum', [(x, 69) for x in range(80, 85)], 688, 37, 4, 'down', se='Door enter')

    # CANON CH10 SLEDGING BOY & DIRECTORATE CHECKPOINT RAMP (`story/28_SCRIPT_CH10.md` L54-58)!
    E.append(P6A._npc('Sledging Boy', [54, 29], 'NPC 18', 'down', [
        'Sledging Boy: They put a barrier at the bottom of the biggest slag cone! It\'s the best jump in Nadir now!',
    ]))
    E.append(P6A._npc('Directorate Barrier Officer', [57, 31], 'trainer_MERIDIAN_DIRECTORATE', 'left', [
        'Directorate Officer: It is NOT a jump.',
        'Directorate Officer: ...It\'s quite a good jump.',
    ]))
    E.append(P6A._sign('Mandate Barrier Notice', [50, 31],
                       'NOTICE: "BY MANDATE OF THE ACCORD (AF 300): THE DIRECTORATE OPERATES IN ALL LATTICE TERRITORIES."\\nUnder it, chalked: "NOT OURS. — the Quarry Miners". Under that, a hammer, scrubbed half out.'))

    # Secret Tailings Slide Buried Engine House (`S823` -> `ASSAULTVEST` + `IRONBALL`)!
    eng_rb = (
        f'if $game_switches[{S_ENGINE_692}]\n'
        '  pbMessage(_INTL("BURIED AUREL-ERA ENGINE HOUSE — Silent brass flywheels rest beneath three centuries of mine tailings."))\n'
        'else\n'
        '  pbSEPlay("Door slide", 75, 85) rescue nil\n'
        '  pbMessage(_INTL("Sliding down the loose slag seam reveals a forgotten Aurel-era engine house! Inside the foreman\'s locker sit an Assault Vest and an Iron Ball!"))\n'
        '  pbReceiveItem(:ASSAULTVEST)\n'
        '  pbReceiveItem(:IRONBALL)\n'
        f'  $game_switches[{S_ENGINE_692}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Buried Engine House Secret', 'at': [18, 13],
              'pages': [{'trigger': 'action', 'commands': [{'script': eng_rb}]}]})

    # Salvage Campfire Medic + Road Signs
    E.append(P6A._medic_npc(
        'Tailings Salvager', [67, 32], 'NPC 25', 'left',
        'Salvager: Grudgestone Quarry\'s south and Echo Coliseum\'s down the south-east gorge — tough fights both ways. Rest your team by the fire?',
        'Salvager: All mended! Watch your boots — the grey cones shift when a heavy cart rolls by.',
    ))
    E.append(P6A._sign('Tailings Road Sign', [90, 36],
                       'THE TAILINGS — Nadir. ← the Rootdeep & Lift Road · → Ironreach · ↓ Grudgestone Quarry & Echo Coliseum. Mind the cones. They move.'))
    E.append(P6A._sign('Grudgestone Quarry Sign', [46, 62],
                       'GRUDGESTONE QUARRY (1F & B1F) — Deep counterweight quarry shafts. Watch the derrick cables!'))
    E.append(P6A._sign('Echo Coliseum Gorge Sign', [79, 63],
                       'ECHO COLISEUM (BLEED ZONE) — ↓ An old fighting pit past the eastern waste cones. Don\'t argue with the echo.'))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 692 (`pbs/trainers.txt: # Map 692 The Tailings`)!
    E.append(P6B._trainer_event(
        'Burglar Tully', [72, 36], 'trainer_BURGLAR', 'up',
        'BURGLAR', 'Tully',
        'Burglar Tully: Grey cones as far as you can see, and folks still drop good loot on the road out of Ironreach! Let\'s battle!',
        'Burglar Tully: Grey cones as far as you can see, and all of it somebody\'s leavings.',
        field='SCRAPYARD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Super Nerd Garrod', [49, 46], 'trainer_SUPERNERD', 'right',
        'SUPERNERD', 'Garrod',
        'Super Nerd Garrod: I sift the waste cones with magnets for Steel-type alloys Grudgestone Quarry missed! Test my finds!',
        'Super Nerd Garrod: I sift the waste for what the Quarry missed. It missed nothing.',
        field='SCRAPYARD', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Cue Ball Maul', [25, 25], 'trainer_CUEBALL', 'down',
        'CUEBALL', 'Maul',
        'Cue Ball Maul: Grudgestone Quarry spat me out with a bruised ego — time to settle the score right here on the Root Road!',
        'Cue Ball Maul: The Quarry spat me out. Now you have.',
        field='SCRAPYARD', sight=4,
    ))

    # Collectibles
    E.append(P6A._item_ball([84, 18], 'STEELGEM', 'Item 692 SteelGem'))
    E.append(P6A._item_ball([24, 52], 'FULLRESTORE', 'Item 692 FullRestore'))
    E.append(P6A._item_ball([55, 19], 'DUSKBALL', 'Item 692 DuskBall'))
    E.append(P6A._hidden_item([82, 54], 'RAREBONE', 'Hidden 692 RareBone'))

    P6A._seal_cells(Lr, TID_LOCKS, [(90, 36), (46, 62), (79, 63), (50, 31), (18, 13)])
    PG.guard(Lr, TID_LOCKS, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LOCKS, E, start=(98, 35), label='692 The Tailings',
        check_rubric=True, outdoor=True,
        must_be_clear=[(98, 35), (99, 35), (0, 24), (2, 24), (49, 61), (49, 63), (82, 67), (82, 69), (18, 14)],
    )

    spec = {
        'id': 692,
        'name': 'The Tailings',
        'parent': 260,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'SCRAPYARD',
        'tone': [-10, -8, -6, 14],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_692,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LOCKS,
        'events': E,
    }
    P6A._write_spec(692, Lr, spec, '692_the_tailings.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ironreach_quarry_echo.py (Batch 6G): 692 The Tailings (100x70, TS 58, live <-> 260/680/684/688 + Sledging Ramp).\n')
    return Lr


# =================================================================================================
# 3. MAP 684 — GRUDGESTONE QUARRY (55x51, TS 57 PF Rejuv Cave, BFS-Verified Counterweight Puzzle, :CAVE)
# =================================================================================================
def build_684():
    """Grudgestone Quarry 1F: Subterranean Nadir stone quarry hosting an EXHAUSTIVE BFS-VERIFIED
    Counterweight Haul-Bridge & Derrick Brake Conservation Puzzle (A^B^C == 0, 20 joint states,
    0 bypasses, 0 soft-locks, GATE ok, S301 Puzzle Skip) + ALL 2 verified PBS trainers (`Harlan`, `Slate`)!"""
    W, H = 55, 51
    cx = 27
    rng = random.Random(68401)
    m = P6FC.MiasmaCave(W, H, seed=68401, wall_kit='cvB4_g6', ter_kit='cvZ4_g6', pool='Sea Cave', base_p='Q')

    # --- 1. Sculpted 5-Zone Quarry Cavern separated cleanly by Floor-Level Quarry Sumps (`w` = PF Sea Cave) ---
    #   Zone 0 (South Quarry Floor & Central Derrick Hub): x=19..35, y=23..48 + south entrance stair (26..28, 48)
    #   Zone 1 (West Slate Ledge): x=5..15, y=20..36 (joined to Zone 0 ONLY via Bridge A x=16..18, y=31..33!)
    #   Zone 2 (East Derrick Bench): x=39..49, y=20..36 (joined to Zone 0 ONLY via Bridge B x=36..38, y=31..33!)
    #   Zone 3 (North B1F Descent Chamber -> 685): x=21..33, y=5..16 (joined to Zone 0 ONLY via North Derrick Portcullis C+Brake x=26..28, y=17..22!)
    #   Zone 4 (NW Quarry Mastery Seam -> TM80 ROCKSLIDE): x=5..15, y=6..15 (joined to Zone 1 ONLY via Bridge C x=9..11, y=16..19!)
    m.box(3, 3, 51, 48, FLOOR, 'w')

    m.box(19, 23, 35, 48, FLOOR, '.')    # Zone 0: South Entry & Central Derrick Hub!
    m.box(5, 20, 15, 36, FLOOR, '.')     # Zone 1: West Slate Ledge (Capstan C2 + Hiker Slate!)
    m.box(39, 20, 49, 36, FLOOR, '.')    # Zone 2: East Derrick Bench (Capstan C3 + Black Belt Harlan!)
    m.box(21, 5, 33, 16, FLOOR, '.')     # Zone 3: North B1F Descent Chamber (`(27, 6)` -> 685)!
    m.box(5, 6, 15, 15, FLOOR, '.')      # Zone 4: NW Quarry Mastery Seam (`TM80` + `HARDSTONE`)!
    # Decorative NE Raised Quarry Overlook Ridge (`TER` 4-row quarry stone face above the NE sump!)
    m.box(39, 5, 49, 10, TER, '.')

    # Strict water moats isolating all 5 zones (ZERO bypasses without raising the corresponding haul-spans!)
    m.box(16, 16, 18, 46, FLOOR, 'w')    # West Haul-Span A Channel (`x=16..18`)
    m.box(36, 16, 38, 46, FLOOR, 'w')    # East Haul-Span B Channel (`x=36..38`)
    m.box(19, 17, 35, 22, FLOOR, 'w')    # North Derrick Portcullis Channel (`y=17..22`)
    m.box(4, 16, 15, 19, FLOOR, 'w')     # NW Mastery Seam Span C Channel (`y=16..19`)

    m.plan_cliffs(rows=4)

    # Value-separated quarry flagstone zones
    m.floor_zone(19, 35, 35, 48, 'obsidian')   # Zone 0 South Entry Yard
    m.floor_zone(19, 23, 35, 35, 'plaza')      # Zone 0 Central Derrick Hub (C1 + Brake + Reset!)
    m.floor_zone(5, 20, 15, 36, 'slate')       # Zone 1 West Slate Ledge (C2 + Slate!)
    m.floor_zone(39, 20, 49, 36, 'slate')      # Zone 2 East Derrick Bench (C3 + Harlan!)
    m.floor_zone(21, 5, 33, 16, 'plaza')       # Zone 3 North B1F Descent Chamber!
    m.floor_zone(5, 6, 15, 15, 'ash')          # Zone 4 NW Quarry Mastery Seam (`TM80`!)

    for nm, px, py in (
        ('cv_lamp_on', 23, 44), ('cv_lamp_on', 31, 44),
        ('cv_lamp_on', 23, 24), ('cv_lamp_on', 31, 24),
        ('cv_lamp_on', 23, 8), ('cv_lamp_on', 31, 8),
        ('cv_lamp_on', 7, 21), ('cv_lamp_on', 47, 21),
        ('cr_yellow_t', 21, 36), ('cr_yellow_t', 33, 36),
        ('cr_orange_t', 7, 9), ('cr_orange_t', 13, 9),
        ('cr_yellow_t', 22, 12), ('cr_yellow_t', 32, 12),
        ('cr_blue_t', 7, 34), ('cr_blue_t', 47, 34),
        ('cr_yellow_t', 41, 6), ('cr_orange_t', 46, 6),
        ('cv_cart', 22, 41), ('cv_cart', 46, 27),
        ('cv_lever_l', 24, 29),          # Capstan C1 (A+B) visual anchor!
        ('cv_lever_r', 29, 29),          # Foreman Reset Pulley visual anchor!
        ('cv_lever_l', 27, 24),          # Central Derrick Brake Lever visual anchor!
        ('cv_lever_l', 10, 23),          # Capstan C2 (B+C) visual anchor!
        ('cv_lever_r', 44, 24),          # Capstan C3 (A+C) visual anchor!
        ('fw_brazier', 22, 43),          # Entry Rest Brazier (base `(22, 44)`)!
        ('fw_brazier', 32, 43),
        ('pf_signpost', 24, 45),         # Quarry 1F Sign (base `(24, 46)`)!
    ):
        m.put_prop(nm, px, py, top_rows=1 if STAMPS[nm]['h'] >= 2 else 0, solid=True)

    m.paint()

    # Quarry ore-cart haul rails on dry decks (after m.paint() so L1 rails sit cleanly on stone floor!)
    P6EH._paint_rail_line(m, [(23, 42), (31, 42)])
    P6EH._paint_rail_line(m, [(8, 28), (13, 28)])
    P6EH._paint_rail_line(m, [(41, 28), (45, 28)])

    # Crisp passable stone descent stairs at North B1F Portal `(26..28, 6)`
    for sx, st_k in ((26, 'st_stair_l'), (27, 'st_stair_m'), (28, 'st_stair_r')):
        m.L[0, 6, sx] = P1(st_k)
        m.L[1, 6, sx] = 0
        m.L[2, 6, sx] = 0

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # Clear arrival / stair / capstan / bridge-head stand tiles cleanly
    for x, y in [(27, 46), (27, 48), (27, 8), (27, 6), (27, 25), (27, 23), (27, 16), (10, 25), (10, 20), (10, 15), (44, 26), (10, 11)]:
        for dx, dy in ((0, 0), (-1, 0), (1, 0)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H and m.ht[yy, xx] >= FLOOR and m.cls[yy, xx] == '.':
                Lr[1, yy, xx] = 0

    # --- 2. depthkit.py Subterranean Wall-Base AO ---
    avoid = [(27, 46), (27, 48), (27, 6), (27, 8), (27, 25), (10, 11)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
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
    print(f'  [684 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Transfers (692, 685), BFS-Verified Counterweight Puzzle, S301 Skip & 2 PBS Trainers ---
    E = []
    # LIVE South Exit -> `692 The Tailings (49, 63, 'down')`!
    P6A._warp_strip(E, 'South Exit to The Tailings', [(x, 48) for x in (26, 27, 28)], 692, 49, 63, 'down', se='Door exit')
    # LIVE North B1F Descent -> `685 Grudgestone Quarry B1F (27, 44, 'up')`!
    P6A._warp_strip(E, 'Descend to Grudgestone Quarry B1F', [(x, 6) for x in (26, 27, 28)], 685, 27, 44, 'up', se='Door enter')

    # SWITCH-GATED COUNTERWEIGHT HAUL-BRIDGES & NORTH DERRICK PORTCULLIS!
    # 1. West Haul-Span A (`x=16..18, y=31..33`, open when `S_BRIDGE_A_684` ON!)
    idx = 0
    for yy in range(31, 34):
        for xx in range(16, 19):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Haul A {idx}', [xx, yy], open_switch=S_BRIDGE_A_684,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T57_GRATE))
    # 2. East Haul-Span B (`x=36..38, y=31..33`, open when `S_BRIDGE_B_684` ON!)
    idx = 0
    for yy in range(31, 34):
        for xx in range(36, 39):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Haul B {idx}', [xx, yy], open_switch=S_BRIDGE_B_684,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T57_GRATE))
    # 3. NW Mastery Seam Span C (`x=9..11, y=16..19`, open when `S_BRIDGE_C_684` ON!)
    idx = 0
    for yy in range(16, 20):
        for xx in range(9, 12):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Seam C {idx}', [xx, yy], open_switch=S_BRIDGE_C_684,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T57_GRATE))
    # 4. North B1F Derrick Portcullis (`x=26..28, y=17..22`, open ONLY when BOTH `S_DERRICK_BRAKE_684` AND `S_BRIDGE_C_684` ON!)
    idx = 0
    for yy in range(17, 23):
        for xx in range(26, 29):
            idx += 1
            E.append(_switch_portcullis_tile(f'Bridge North Derrick {idx}', [xx, yy],
                                             brake_sw=S_DERRICK_BRAKE_684, bridge_sw=S_BRIDGE_C_684,
                                             with_hint=(yy == 22)))

    # PUZZLE CONTROLS (100% matching `verify_grudgestone_puzzle_bfs()`!)
    def _st():
        return (
            f'sa = $game_switches[{S_BRIDGE_A_684}] ? "RAISED" : "SLACK"\n'
            f'sb = $game_switches[{S_BRIDGE_B_684}] ? "RAISED" : "SLACK"\n'
            f'sc = $game_switches[{S_BRIDGE_C_684}] ? "RAISED" : "SLACK"\n'
            f'sk = $game_switches[{S_DERRICK_BRAKE_684}] ? "RELEASED" : "LOCKED"\n'
        )

    c1_rb = (
        _st()
        + 'pbMessage(_INTL("CAPSTAN C1 (Main Hoist) — Couples West Haul-Span A & East Haul-Span B.\\nStatus: Span A={1} · Span B={2} · Span C={3} | Derrick Brake={4}", sa, sb, sc, sk))\n'
        + 'if pbConfirmMessage(_INTL("Crank Capstan C1 to toggle Haul-Span A and Haul-Span B together?"))\n'
        + '  pbSEPlay("Mining reveal", 80, 90) rescue nil\n'
        + f'  $game_switches[{S_BRIDGE_A_684}] = !$game_switches[{S_BRIDGE_A_684}]\n'
        + f'  $game_switches[{S_BRIDGE_B_684}] = !$game_switches[{S_BRIDGE_B_684}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Iron haul-chains rattle across the quarry! Span A={1} · Span B={2} · Span C={3}", sa, sb, sc))\n'
        + 'end'
    )
    c2_rb = (
        _st()
        + 'pbMessage(_INTL("CAPSTAN C2 (West Slate Ledge) — Couples East Haul-Span B & North/Seam Span C.\\nStatus: Span A={1} · Span B={2} · Span C={3} | Derrick Brake={4}", sa, sb, sc, sk))\n'
        + 'if pbConfirmMessage(_INTL("Crank Capstan C2 to toggle Haul-Span B and Span C together?"))\n'
        + '  pbSEPlay("Mining reveal", 80, 90) rescue nil\n'
        + f'  $game_switches[{S_BRIDGE_B_684}] = !$game_switches[{S_BRIDGE_B_684}]\n'
        + f'  $game_switches[{S_BRIDGE_C_684}] = !$game_switches[{S_BRIDGE_C_684}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Stone counterweights rumble! Span A={1} · Span B={2} · Span C={3}", sa, sb, sc))\n'
        + 'end'
    )
    c3_rb = (
        _st()
        + 'pbMessage(_INTL("CAPSTAN C3 (East Derrick Bench) — Couples West Haul-Span A & North/Seam Span C.\\nStatus: Span A={1} · Span B={2} · Span C={3} | Derrick Brake={4}", sa, sb, sc, sk))\n'
        + 'if pbConfirmMessage(_INTL("Crank Capstan C3 to toggle Haul-Span A and Span C together?"))\n'
        + '  pbSEPlay("Mining reveal", 80, 90) rescue nil\n'
        + f'  $game_switches[{S_BRIDGE_A_684}] = !$game_switches[{S_BRIDGE_A_684}]\n'
        + f'  $game_switches[{S_BRIDGE_C_684}] = !$game_switches[{S_BRIDGE_C_684}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Heavy quarry winches groan! Span A={1} · Span B={2} · Span C={3}", sa, sb, sc))\n'
        + 'end'
    )
    brake_rb = (
        _st()
        + f'if $game_switches[{S_DERRICK_BRAKE_684}]\n'
        + '  pbMessage(_INTL("CENTRAL DERRICK BRAKE — Permanently RELEASED! Cross North Span C whenever C=RAISED to descend to Grudgestone B1F!"))\n'
        + f'elsif !$game_switches[{S_BRIDGE_A_684}] && $game_switches[{S_BRIDGE_B_684}] && $game_switches[{S_BRIDGE_C_684}]\n'
        + '  pbMessage(_INTL("Eastern counterweight balance achieved! (Span A=SLACK, Span B=RAISED, Span C=RAISED — brake pin free!)"))\n'
        + '  if pbConfirmMessage(_INTL("Pull the Central Derrick Brake to drop the North B1F Stone Portcullis?"))\n'
        + '    pbSEPlay("Anim/Rock", 90, 90) rescue nil\n'
        + f'    $game_switches[{S_DERRICK_BRAKE_684}] = true\n'
        + '    $game_map.need_refresh = true\n'
        + '    pbMessage(_INTL("CLANG!! The massive iron counterweight drops! The north haul-span to Grudgestone Quarry B1F is open!"))\n'
        + '  end\n'
        + 'else\n'
        + '  pbMessage(_INTL("CENTRAL DERRICK BRAKE — Counterweight load misaligned!\\nRequired: Span A=SLACK, Span B=RAISED, Span C=RAISED.\\nCurrent: Span A={1} · Span B={2} · Span C={3}", sa, sb, sc))\n'
        + '  pbMessage(_INTL("Hint: Only TWO haul-spans can hold load at once! Crank C1, cross East to C3, then pull this brake!"))\n'
        + 'end'
    )
    reset_rb = (
        _st()
        + 'pbMessage(_INTL("QUARRY FOREMAN RESET PULLEY — Span A={1} · Span B={2} · Span C={3} | Brake={4}", sa, sb, sc, sk))\n'
        + 'if pbConfirmMessage(_INTL("Slack all three counterweight haul-spans back to initial state?"))\n'
        + '  pbSEPlay("Mining reveal", 75, 80) rescue nil\n'
        + f'  [{S_BRIDGE_A_684}, {S_BRIDGE_B_684}, {S_BRIDGE_C_684}].each {{ |s| $game_switches[s] = false }}\n'
        + '  $game_map.need_refresh = true\n'
        + '  pbMessage(_INTL("All three haul-spans returned to SLACK."))\n'
        + 'end'
    )
    E.append({'type': 'event', 'name': 'Capstan C1 (A+B)', 'at': [24, 29],
              'pages': [{'trigger': 'action', 'commands': [{'script': c1_rb}]}]})
    E.append({'type': 'event', 'name': 'Capstan C2 (B+C)', 'at': [10, 23],
              'pages': [{'trigger': 'action', 'commands': [{'script': c2_rb}]}]})
    E.append({'type': 'event', 'name': 'Capstan C3 (A+C)', 'at': [44, 24],
              'pages': [{'trigger': 'action', 'commands': [{'script': c3_rb}]}]})
    E.append({'type': 'event', 'name': 'Central Derrick Brake', 'at': [27, 24],
              'pages': [{'trigger': 'action', 'commands': [{'script': brake_rb}]}]})
    E.append({'type': 'event', 'name': 'Foreman Reset Pulley', 'at': [29, 29],
              'pages': [{'trigger': 'action', 'commands': [{'script': reset_rb}]}]})

    # Entry Healing Brazier + Quarry Foreman NPC + Sign
    E.append(SA._heal_brazier_ev(
        'Grudgestone Entry Brazier', (22, 44),
        'A crackling coal brazier warms the damp granite walls of Grudgestone Quarry.',
    ))
    E.append(P6A._npc('Quarry Foreman', [30, 44], 'NPC 21', 'left', [
        'Foreman: Grudgestone\'s derrick cables run on counterweight conservation — only TWO haul-spans can hold load at once!',
        'Foreman: Balance East (A=SLACK, B=RAISED, C=RAISED) for the Central Brake to the lower pit, or West (A=RAISED, B=SLACK, C=RAISED) for the NW Mastery Seam!',
    ]))
    E.append(P6A._sign('Grudgestone Quarry 1F Sign', [24, 46],
                       'GRUDGESTONE QUARRY 1F — Counterweight Puzzle: Only TWO haul-spans stay raised at once! Balance A=SLACK, B=RAISED, C=RAISED to unlock the North B1F Descent; balance A=RAISED, C=RAISED for the NW Mastery Seam!'))

    # ALL 2 VERIFIED PBS TRAINERS FOR MAP 684 (`pbs/trainers.txt: # Map 684 Grudgestone Quarry`)!
    E.append(P6B._trainer_event(
        'Black Belt Harlan', [43, 30], 'trainer_BLACKBELT', 'left',
        'BLACKBELT', 'Harlan',
        'Black Belt Harlan: Ironreach pit-fighters come down to Grudgestone to punch granite until their knuckles sing! Square up!',
        'Black Belt Harlan: Down here a grudge is a kind of training. I\'ve a new one.',
        field='CAVE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Hiker Slate', [11, 30], 'trainer_HIKER', 'right',
        'HIKER', 'Slate',
        'Hiker Slate: Every slab in this quarry\'s been chiseled out of pure stubbornness — let\'s see how hard your team hits!',
        'Hiker Slate: Every stone in here\'s been thrown at somebody.',
        field='CAVE', sight=4,
    ))

    # NW Mastery Seam Reward (`TM80 ROCKSLIDE` + `HARDSTONE` behind Bridge A + Seam Bridge C!) + Collectibles
    E.append(P6A._item_ball([10, 9], 'TM80', 'Item 684 TM80 RockSlide'))
    E.append(P6A._item_ball([8, 12], 'HARDSTONE', 'Item 684 HardStone'))
    E.append(P6A._item_ball([46, 33], 'DUSKBALL', 'Item 684 DuskBall'))
    E.append(P6A._hidden_item([27, 12], 'STARPIECE', 'Hidden 684 StarPiece'))

    P6A._seal_cells(Lr, TID_CAVE, [(22, 44), (24, 29), (27, 24), (29, 29), (10, 23), (44, 24), (24, 46)])
    P6EC._verify_cinderhorn_map(
        Lr, TID_CAVE, E, starts=[(27, 46), (11, 26), (43, 28), (27, 10), (10, 11)], label='684 Grudgestone Quarry 1F',
        must_be_clear=[(27, 46), (27, 48), (27, 8), (27, 6), (10, 11)],
        outdoor=False, check_rubric=False,
    )

    spec = {
        'id': 684,
        'name': 'Grudgestone Quarry',
        'parent': 692,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CAVE',
        'tone': [-14, -10, -4, 14],
        'fog': {'name': 'prismfall_cave', 'opacity': 22, 'blend': 0, 'zoom': 140, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_684,
            'BattleBack': 'cave1',
        },
        'biome': 'cave',
        'rubric': False,
        'walk_from': [[11, 26], [43, 28], [27, 10], [10, 11]],
        'gates': [
            {
                'name': 'Grudgestone 1F Counterweight & Derrick Lock',
                'from': [[27, 46]],
                'sealed': [[27, 6], [27, 10], [10, 9]],
            },
        ],
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(684, Lr, spec, '684_grudgestone_quarry.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ironreach_quarry_echo.py (Batch 6G): 684 Grudgestone Quarry 1F (55x51, TS 57, BFS-verified Counterweight Puzzle).\n')
    return Lr


# =================================================================================================
# 4. MAP 685 — GRUDGESTONE QUARRY B1F (55x51, TS 57 PF Rejuv Cave, Exact cx=27 Symmetry, :CAVE)
# =================================================================================================
def build_685():
    """Grudgestone Quarry B1F: Exact `cx=27` ceremonial symmetry deep gem-seam quarry sanctum!
    Features mirrored amber/amethyst/sapphire crystal seams, static Gem-Seam Guardian Sableye (Lv 44, `S818`),
    canon hidden Z-Crystal `ROCKIUMZ` (`TRIAL_EVENTS.yaml`, `badges >= 8`), canon `TM60` Drain Punch Relic
    Pedestal (`WORLD.md`, `S819`), Hanging Root Curtain (`S171` Hollow Sanctuary hook), and ALL 2 PBS trainers!"""
    W, H = 55, 51
    cx = 27
    m = P6FC.MiasmaCave(W, H, seed=68501, wall_kit='cvZ4_g6', ter_kit='cvB4_g6', pool='Sea Cave', base_p='Z')

    # --- 1. EXACT `cx=27` CEREMONIAL SYMMETRY QUARRY GEM-SEAM SANCTUM ---
    # Deep quarry sump lake filling the cavern floor (`w` = PF Sea Cave)
    m.box(3, 3, 51, 48, FLOOR, 'w')

    # South Ascent Chamber (`cx=27`, x=21..33, y=38..47; 21+33=54!)
    m.box(21, 38, 33, 47, FLOOR, '.')
    # Central Processional Causeway (`cx=27`, x=25..29, y=10..38; 25+29=54!)
    m.box(25, 10, 29, 38, FLOOR, '.')
    # Symmetrical Grand Central Gem-Seam Dais (`cx=27`, x=19..35, y=13..26; 19+35=54!)
    m.box(19, 13, 35, 26, FLOOR, '.')
    # Symmetrical North Hanging Root Curtain Alcove (`cx=27`, x=24..30, y=10..14; 24+30=54!)
    m.box(24, 10, 30, 14, FLOOR, '.')
    # Symmetrical West & East Crystal Gallery Wings (`x=7..15` mirrored with `x=39..47`, y=19..35!)
    m.box(7, 19, 15, 35, FLOOR, '.')
    m.box(39, 19, 47, 35, FLOOR, '.')
    # Symmetrical East-West Iron-Grate Crosswalks (`y=27..30`, joining Center Spine to Both Wings!)
    m.box(15, 27, 39, 30, FLOOR, '.')
    # Elevated North Gem-Seam Backdrop (`TER` `x=22..32, y=3..6`, 4-row cliff drops y=6..9 framing Root Curtain `(27, 10)`!)
    m.box(22, 3, 32, 6, TER, '.')

    m.plan_cliffs(rows=4)

    # Value-Separated Symmetrical Sanctuary Floor Zones (EXACT `cx=27` mirror symmetry!)
    m.floor_zone(21, 38, 33, 47, 'obsidian')
    m.floor_zone(7, 19, 15, 35, 'slate')
    m.floor_zone(39, 19, 47, 35, 'slate')
    m.floor_zone(19, 13, 35, 26, 'plaza')      # Centered Grand Gem-Seam Dais!
    m.floor_zone(25, 10, 29, 38, 'ash')        # Central Processional Causeway!

    # MIRRORED CRYSTAL-SEAM COLONNADE (EXACT `cx=27` SYMMETRY: `x` <-> `54 - x`!)
    sym_props = [
        ('cr_yellow_t', 21, 14), ('cr_purple_t', 23, 14), ('cr_blue_t', 21, 22), ('cr_orange_t', 23, 22),
        ('cr_purple_t', 24, 34), ('cr_yellow_t', 24, 38),
        ('cr_orange_t', 9, 20), ('cr_blue_t', 14, 20), ('cr_purple_t', 9, 32), ('cr_yellow_t', 14, 32),
        ('cv_lamp_on', 22, 18), ('cv_lamp_on', 22, 41), ('cv_lamp_on', 12, 26),
        ('nr_col', 24, 11),
        ('fw_brazier', 22, 42),                # Entry Rest Brazier base `(22, 43)` mirrored with `(32, 43)`!
    ]
    for nm, px, py in sym_props:
        sw = STAMPS[nm]['w']
        mx = W - px - sw
        m.put_prop(nm, px, py, top_rows=1 if STAMPS[nm]['h'] >= 2 else 0, solid=True)
        if mx != px:
            m.put_prop(nm, mx, py, top_rows=1 if STAMPS[nm]['h'] >= 2 else 0, solid=True)

    # Centered Ceremonial Relic Pedestal (`pf_shrine` 2x3 at `(26, 19)` -> base `(26..27, 21)`, `TM60`!)
    m.put_prop('pf_shrine', 26, 19, top_rows=1, solid=True)

    m.paint()

    # Crisp Iron-Grate Crosswalks & South Ascent Stone Stairs (`(26..28, 46)`)!
    grate = P1('lm_grate')
    for y in (28, 29):
        for x in list(range(16, 25)) + list(range(30, 39)):
            m.L[0, y, x] = grate
            m.L[1, y, x] = 0
    for sx, st_k in ((26, 'st_stair_l'), (27, 'st_stair_m'), (28, 'st_stair_r')):
        m.L[0, 46, sx] = P1(st_k)
        m.L[1, 46, sx] = 0
        m.L[2, 46, sx] = 0

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    for x, y in [(27, 44), (27, 46), (27, 22), (27, 18), (27, 15), (27, 11)]:
        for dx, dy in ((0, 0), (-1, 0), (1, 0)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H and m.ht[yy, xx] >= FLOOR and m.cls[yy, xx] == '.':
                Lr[1, yy, xx] = 0

    # --- 2. depthkit.py Wall-Base AO ---
    avoid = [(27, 44), (27, 46), (27, 22), (27, 17), (27, 15), (27, 10)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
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
    print(f'  [685 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Ascent -> 684, Static Sableye Lv 44, Hidden ROCKIUMZ, TM60 Pedestal, Root Curtain & 2 PBS Trainers ---
    E = []
    # LIVE South Ascent -> `684 Grudgestone Quarry (27, 8, 'down')`!
    P6A._warp_strip(E, 'Ascend to Grudgestone Quarry 1F', [(x, 46) for x in (26, 27, 28)], 684, 27, 8, 'down', se='Door exit')

    # Entry Rest Brazier (`(22, 43)`)
    E.append(SA._heal_brazier_ev(
        'Quarry Sanctum Rest Brazier', (22, 43),
        'A warm amber-flame brazier illuminates the glittering gem seams of Grudgestone B1F.',
    ))

    # STATIC GEM-SEAM GUARDIAN ENCOUNTER: SABLEYE (Lv 44, `cx=27`, `S_SABLEYE_685`!)
    sab_rb = (
        'Pokemon.play_cry(:SABLEYE, 0, 95, 95) rescue nil\n'
        'pfm_flash(255, 200, 110, 10, 140)\n'
        'pbMessage(_INTL("A keen-eyed wild SABLEYE turns from the glittering amber gem seam, its crystal eyes flashing in the torchlight!"))\n'
        'if pbConfirmMessage(_INTL("Challenge the Gem-Seam Guardian SABLEYE (Lv 44)?"))\n'
        '  setBattleRule("field", :CAVE) rescue nil\n'
        '  setBattleRule("cannotRun")\n'
        '  setBattleRule("outcomeVar", 97)\n'
        '  setBattleRule("disablePokeBalls") if $player.badge_count < 12\n'
        '  WildBattle.start(:SABLEYE, 44)\n'
        '  if [1, 4].include?($game_variables[97])\n'
        f'    $game_switches[{S_SABLEYE_685}] = true\n'
        '    pbSEPlay("Mining ping", 75, 130) rescue nil\n'
        '    pbMessage(_INTL("Sableye scurries back into the crystal crevices, revealing the untouched gem vein directly behind it!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Sableye chuckles softly and goes back to gnawing on a raw amber crystal."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sableye (Gem-Seam Guardian Lv 44)', 'at': [27, 17],
        'pages': [
            {'graphic': {'sprite': 'Followers/SABLEYE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': sab_rb}]},
            {'cond': {'switch': S_SABLEYE_685}, 'trigger': 'action', 'through': True,
             'commands': ['Gnawed amber and amethyst crystal chips glitter along the silent quarry seam.']},
        ],
    })

    # CANON HIDDEN Z-CRYSTAL: ROCKIUMZ (`design/TRIAL_EVENTS.yaml` L503-507, badges >= 8, hidden Itemfinder target!)
    rockz_rb = (
        'if $game_self_switches[[685, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The gnawed gem seam glitters faintly where the Rockium Z once rested."))\n'
        'elsif $player && $player.badge_count >= 8 && !$bag.has?(:ROCKIUMZ)\n'
        '  got = if defined?(pf_z_crystal)\n'
        '    pf_z_crystal(:ROCKIUMZ, "Among the gnawed gems, one sliver of glass that nothing has dared to bite.")\n'
        '  else\n'
        '    pbMessage(_INTL("Among the gnawed gems, one sliver of glass that nothing has dared to bite."))\n'
        '    pbReceiveItem(:ROCKIUMZ)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[685, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'elsif $bag.has?(:ROCKIUMZ)\n'
        '  $game_self_switches[[685, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("The gnawed gem seam glitters faintly where the Rockium Z once rested."))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 65, 130) rescue nil\n'
        '  pbMessage(_INTL("Deep among the gnawed gems, an untouched sliver of amber glass rings softly — wait until you hold 8 Warden Seals."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Z-Crystal: ROCKIUMZ', 'at': [27, 15],
        'pages': [
            {'trigger': 'action', 'commands': [{'script': rockz_rb}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True,
             'commands': ['The gnawed gem seam glitters faintly where the Rockium Z once rested.']},
        ],
    })

    # CANON GRUDGESTONE RELIC PEDESTAL (`WORLD.md` L136: `Drain Punch TM60 (Grudgestone)` + `ROCKGEM`!)
    tm60_rb = (
        f'if $game_switches[{S_TM60_685}]\n'
        '  pbMessage(_INTL("THE GRUDGESTONE ALTAR — Deep beneath Ironreach\'s tailings, carved by pit-fighters who never forgot a bout."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 80, 110) rescue nil\n'
        '  pfm_flash(255, 200, 130, 10, 140)\n'
        '  pbMessage(_INTL("Set into the polished quarry pedestal rest the coveted TM60 Drain Punch and a dense Rock Gem!"))\n'
        '  pbReceiveItem(:TM60)\n'
        '  pbReceiveItem(:ROCKGEM)\n'
        f'  $game_switches[{S_TM60_685}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Grudgestone TM60 Relic Pedestal', 'at': [27, 21],
              'pages': [{'trigger': 'action', 'commands': [{'script': tm60_rb}]}]})

    # Canon Hanging Root Curtain (`S171 HOLLOW_SANCTUARY_OPEN` -> future Map 698 Hollow Sanctuary!)
    curtain_rb = (
        f'if $game_switches[{S_HOLLOW_SANC_OPEN}]\n'
        '  pbMessage(_INTL("Behind the curtain of hanging Gossamer roots, warm lamp-light and the smell of kettle-tea drift from the root-wayfarers\' camp deeper within."))\n'
        'else\n'
        '  pbMessage(_INTL("A dense curtain of pale Gossamer roots hangs flush against the northern quarry wall. Faint voices murmur far beyond, hushed and hidden."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Hanging Root Curtain (Hollow Sanctuary Hook)', 'at': [27, 10],
              'pages': [{'trigger': 'action', 'commands': [{'script': curtain_rb}]}]})

    # ALL 2 VERIFIED PBS TRAINERS FOR MAP 685 (`pbs/trainers.txt: # Map 685 Grudgestone Quarry B1F`)!
    E.append(P6B._trainer_event(
        'Crush Girl Rhona', [11, 29], 'trainer_CRUSHGIRL', 'right',
        'CRUSHGIRL', 'Rhona',
        'Crush Girl Rhona: You made it past the counterweight winches upstairs? Good — down here in the pit we don\'t pull punches!',
        'Crush Girl Rhona: Nobody books a fight this deep unless they mean it.',
        field='CAVE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Poké Maniac Digby', [43, 29], 'trainer_POKEMANIAC', 'left',
        'POKEMANIAC', 'Digby',
        'Poké Maniac Digby: I followed shed dragon-scales straight through the deep-pit scree — and walked right into a challenger!',
        'Poké Maniac Digby: Scales in the scree. I followed them to you. Mistake.',
        field='CAVE', sight=4,
    ))

    # Mirrored Collectibles
    E.append(P6A._item_ball([11, 22], 'DUSKSTONE', 'Item 685 DuskStone'))
    E.append(P6A._item_ball([43, 22], 'PPUP', 'Item 685 PPUp'))
    E.append(P6A._item_ball([27, 34], 'MAXREVIVE', 'Item 685 MaxRevive'))

    P6A._seal_cells(Lr, TID_CAVE, [(22, 43), (26, 21), (27, 21), (27, 10)])
    P6EC._verify_cinderhorn_map(
        Lr, TID_CAVE, E, starts=[(27, 44)], label='685 Grudgestone Quarry B1F',
        must_be_clear=[(27, 44), (27, 46), (27, 22), (27, 18), (27, 14), (27, 11)],
        outdoor=False, check_rubric=False,
    )

    spec = {
        'id': 685,
        'name': 'Grudgestone Quarry B1F',
        'parent': 684,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CAVE',
        'tone': [-18, -12, 6, 16],
        'fog': {'name': 'prismfall_cave', 'opacity': 20, 'blend': 1, 'zoom': 150, 'sx': 0, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_684,
            'BattleBack': 'cave1',
        },
        'biome': 'cave',
        'rubric': False,
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(685, Lr, spec, '685_grudgestone_quarry_b1f.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ironreach_quarry_echo.py (Batch 6G): 685 Grudgestone Quarry B1F (55x51, TS 57, cx=27 symmetry, Sableye + ROCKIUMZ + TM60).\n')
    return Lr


# =================================================================================================
# 5. MAP 688 — ECHO COLISEUM (74x58, TS 60 PF Rejuv Lumen, Concentric Bleed Amphitheatre, :BLEED)
# =================================================================================================
def build_688():
    """Echo Coliseum: Dramatic 3-tier terraced concentric stone fighting amphitheatre in a Bleed gorge
    south-east of The Tailings! Features Field Notes trigger, Canon 3-line Echo memory loop ('...Uncle Rowan?'),
    Static Bleed-Touched Timburr (Lv 42, `S820`), Echo Reliquary (`S821`), and ALL 1 verified PBS trainer (`Calliope`)."""
    W, H = 74, 58
    cx, cy = 37, 32
    rng = random.Random(68801)
    kdict = {1: 'rw5_f6', 2: 'rw5_f6', 3: 'rw5_f6', 'default': 'rw5_f6'}
    m = K.RMap(W, H, TID_LUMEN, seed=68801, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'p': ('Cave Pool', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. DRAMATIC 3-TIER CONCENTRIC STONE AMPHITHEATRE (`cx=37, cy=32`, 5-Row Stepped Stadium Cliffs!) ---
    #   Tier 3 (`ht=3`): Outer Upper Stadium Rim & Gorge Approach (`y=0..11`, plus outer flanks breaking symmetry!)
    #   Tier 2 (`ht=2`): Middle Concentric Spectator Ring encircling the sunken arena (`x=10..64, y=12..50`!)
    #   Tier 1 (`ht=1`): SUNKEN GLASS-RIMMED FIGHTING PIT (`x=22..52, y=24..44`)!
    m.ht[:] = 3
    # Carve Middle Spectator Ring (`ht=2`)
    m.ht[11:53, 8:66] = 2
    # Organic curved outer corners breaking boxiness & L-R mirror symmetry cleanly!
    m.ht[11:16, 8:15] = 3
    m.ht[11:15, 59:66] = 3
    m.ht[48:53, 8:16] = 3
    m.ht[47:53, 57:66] = 3
    # Keep North Gorge Entry (`x=33..41, y=0..11`) flat at `ht=3` descending via Grand North Stadium Stair!
    # Carve Sunken Central Fighting Pit (`ht=1`, centered at `cx=37, cy=33`, `x=21..53, y=24..43`)!
    m.ht[24:43, 21:53] = 1
    m.ht[24:27, 21:25] = 2
    m.ht[24:27, 49:53] = 2
    m.ht[40:43, 21:25] = 2
    m.ht[40:43, 49:53] = 2

    # GRAND AXIAL CEREMONIAL AMPHITHEATRE STAIRCASES (5-Row Stone Steps)!
    # 1. North Gorge Entry -> Middle Spectator Ring (`ylip=10 -> lands y=15`)!
    m.stairs(35, 10, w=5, n=5, c='d')
    # 2. North Spectator Ring -> Sunken Fighting Pit (`ylip=23 -> lands y=28`)!
    m.stairs(35, 23, w=5, n=5, c='d')
    # 3. West & East Spectator Overlook Steps down into the Arena Rim!
    m.stairs(16, 10, w=3, n=5, c='d')     # NW Bleacher Stair (`ylip=10 -> lands y=15`)!
    m.stairs(55, 10, w=3, n=5, c='d')     # NE Bleacher Stair (`ylip=10 -> lands y=15`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Glowing Glass-Bleed Resonance Pools (`PF Cave Pool`) embedded asymmetrically on outer flanks (0 walkable water!)
    pool_mask = np.zeros((H, W), dtype=bool)
    pool_mask[27:36, 11:17] = True        # West Resonance Cistern
    pool_mask[29:38, 57:63] = True        # East Resonance Cistern
    pool_mask &= (m.ht == 2) & (~m.cliff)
    P6A._paint_auto_mask(m, pool_mask, 'Cave Pool', 'pf', cls_char='p')
    m.ht[pool_mask] = 0

    # Value-Separated Concentric Stadium Paving:
    #   Sunken Pit (`ht=1`): Dark slate ring + luminous travertine center octagon (`cx=37, cy=33`)!
    #   Middle Spectator Ring (`ht=2`): Weathered stone bleachers & concentric walkway!
    #   Upper Gorge Rim (`ht=3`): Gravel gorge approach & dark outer cliffs!
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:11, 34:41] = True         # North Gorge Entry (`(37, 4)` spotless!)
    road_mask[15:24, 15:60] = True        # North Spectator Concourse!
    road_mask[15:48, 17:21] = True        # West Spectator Concourse!
    road_mask[15:48, 53:57] = True        # East Spectator Concourse!
    road_mask[43:49, 17:57] = True        # South Champion's Overlook Concourse!
    road_mask[27:41, 24:50] = True        # SUNKEN FIGHTING PIT FLOOR (`cx=37, cy=33`)!

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            dx = x - 37
            dy = y - 34
            r2 = dx * dx + dy * dy
            if h == 1 and r2 <= 42:
                # Luminous inner fighting ring (`cx=37, cy=34`) surrounded by dark glass-rimmed pit floor!
                m.L[0, y, x] = plaza[(x + y) % 2] if r2 <= 25 else pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = drk_t
            elif road_mask[y, x]:
                m.L[0, y, x] = pave[(x + y) % 2] if h == 2 else grv_t
                m.L[1, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = drk_t
            else:
                m.L[0, y, x] = drk_t

    # --- 2. HERO ARCHITECTURE: Shattered Amphitheatre Colonnade, Glass-Bleed Ring & Echo Pedestal ---
    bldgs = []
    # Monumental Ruined Arena Gate & Flanking Towers at North Rim (`(37, 4)` wide open!)
    P6A._stamp_into(m, W, H, 'gt_tower', 30, 2, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 41, 2, solid=True, top_rows=2, record_bldg=bldgs)
    # Asymmetric Shattered Spectator Ruins & Fallen Columns around the Amphitheatre Ring!
    for rx, ry in ((12, 18), (58, 17), (12, 41), (57, 41), (26, 45), (45, 45)):
        P6A._stamp_into(m, W, H, 'nr_ruin', rx, ry, solid=True, top_rows=1, record_bldg=bldgs)
    # Ring of Standing Amphitheatre Columns & Glass-Bleed Spires ringing the Pit!
    for col_x, col_y in (
        (25, 29), (48, 29), (25, 38), (48, 38),
        (31, 28), (43, 28), (31, 40), (43, 40),
        (22, 17), (51, 17), (22, 46), (51, 46),
    ):
        P6A._stamp_into(m, W, H, 'nr_col', col_x, col_y, solid=True, top_rows=1)
    for gx, gy in (
        (18, 22), (54, 21), (19, 36), (55, 38), (32, 45), (41, 45),
        (26, 15), (46, 15), (10, 24), (62, 24),
    ):
        P6A._stamp_into(m, W, H, 'gd_spire', gx, gy, solid=True, top_rows=2)
    # Resonating Glass-Bleed Crystals & Unlit Arena Braziers
    for nm, px, py in (
        ('cr_blue_t', 27, 33), ('cr_purple_t', 46, 33),
        ('cr_blue_t', 33, 20), ('cr_purple_t', 41, 20),
        ('pf_shrine', 36, 44),             # South Champion's Echo Reliquary Dais (`S821`)!
        ('fw_brazier', 33, 16), ('fw_brazier', 41, 16),
        ('fw_brazier', 33, 46), ('fw_brazier', 41, 46),
        ('pf_lantern', 33, 6), ('pf_lantern', 41, 6),
        ('sh_campfire', 23, 18),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense Rim Pines & Jagged Crags along Outer Canyon Walls (asymmetric density keeps `mirror <= 12%`!)
    rim_mask = np.zeros((H, W), dtype=bool)
    rim_mask[0:11, 0:29] = True
    rim_mask[0:11, 45:74] = True
    rim_mask[50:58, 0:74] = True
    rim_mask[10:50, 0:9] = True
    rim_mask[10:50, 65:74] = True
    rim_mask &= (~road_mask) & (~pool_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_canopy(m, W, H, rim_mask, rng,
                 trees=('nt_pine_a', 'nt_pine_blue', 'nt_pine_purp', 'nt_deadtree', 'ak_rock2'),
                 step_x=2, step_y=2)

    # Wild `[688]` Echo Coliseum Fighting Grass Patches (Hitmonlee/chan/top, Falinks, Lucario, Annihilape, Medicham!)
    _paint_grass_patches(m, [
        (11, 20, 16, 25),
        (58, 20, 63, 27),
        (12, 37, 16, 42),
        (58, 39, 63, 44),
        (22, 32, 24, 37),
        (49, 32, 51, 37),
        (27, 46, 31, 50),
        (43, 46, 49, 50),
    ])

    # Bleed Glass Shards & Asymmetric Water-Safe Cistern Steam (`mirror <= 12%`!)
    _dress_ground_natural(m, W, H, [
        P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2'),
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('gr_tuft0'),
    ], rng, road_mask, prob=0.90, exclude_rects=[(33, 0, 41, 10), (26, 28, 48, 40)])

    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if pool_mask[y, x] and m.cls[y, x] == 'p' and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if (x + y) % 2 == 0:
                    if rng.random() < 0.45 and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                        P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                    else:
                        m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'p', 'b') and m.L[1, y, x] == 0:
                if not (34 <= x <= 40 and y <= 8) and not (26 <= x <= 48 and 28 <= y <= 40):
                    if rng.random() < 0.24:
                        m.L[1, y, x] = rng.choice((P1('lm_bleed0'), P1('lm_bleed1')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~pool_mask) & (~m.cliff) & (~m.taken)
    acc_mask[28:40, 26:48] = False
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('gd_spire', 'nt_deadtree', 'ak_rock2', 'nt_boulder', 'gd_shard0'), count=90)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_LUMEN, start=(37, 4), rng=rng,
                      canopy_keys=('nt_pine_blue', 'nt_deadtree', 'ak_rock2'))

    avoid_pts = [(37, 0), (37, 4), (37, 34), (42, 34), (37, 47)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid_pts,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=False,
        prop_shadows=False,
    )
    print(f'  [688 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live North -> 692, Field Notes, Canon 3-Line Echo, Static Timburr Lv 42, Reliquary & Calliope ---
    E = []
    # LIVE North Gorge Exit -> `692 The Tailings (82, 67, 'up')`!
    P6A._warp_strip(E, 'North Gorge to The Tailings', [(x, 0) for x in range(35, 40)], 692, 82, 67, 'up', se='Door exit')

    # Canon Ch10 Field Notes Pop-up (`through: True`, fires once on arrival!)
    fn_rb = (
        'pbSEPlay("GUI sel decision", 75, 100) rescue nil\n'
        'pbMessage(_INTL("FIELD NOTES — ECHO COLISEUM (BLEED):\\nAn old pit, out past the Tailings. The Fist Plate\'s burst came down the seams to it and it hasn\'t stopped ringing. It plays back.\\n(Larch, in the margin, older ink: \'It isn\'t a recording. Don\'t argue with it.\')"))\n'
        '$game_self_switches[[688, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    for idx, fx in enumerate((35, 36, 37, 38, 39), 1):
        E.append({
            'type': 'event', 'name': f'Echo Coliseum Field Notes {idx}', 'at': [fx, 6],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': fn_rb}]},
                {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON CENTER-OF-THE-PIT ECHO (`story/28_SCRIPT_CH10.md` L66-70)!
    echo_rb = (
        'pbSEPlay("Anim/EchoedVoice", 85, 90) rescue nil\n'
        '$game_screen.start_flash(Color.new(175, 130, 230, 150), 16) rescue nil\n'
        'pbWait(0.45)\n'
        'pbMessage(_INTL("Masked voice: Not now — you don\'t understand — get back."))\n'
        'pbSEPlay("Anim/Rock Smash", 95, 125) rescue nil\n'
        '$game_screen.start_shake(5, 8, 12) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 240, 255, 190), 8) rescue nil\n'
        'pbWait(0.4)\n'
        'pbMessage(_INTL("Girl\'s voice: ...Uncle Rowan?"))\n'
        'pbWait(0.55)\n'
        'pbSEPlay("Anim/EchoedVoice", 60, 82) rescue nil\n'
        '$game_screen.start_flash(Color.new(140, 110, 200, 95), 14) rescue nil\n'
    )
    E.append({
        'type': 'event', 'name': 'The Echo (Center of the Pit)', 'at': [37, 34],
        'pages': [{'graphic': {'sprite': 'pf_lantern_cocoon', 'dir': 'down', 'opacity': 160}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': echo_rb}]}],
    })

    # CANON STATIC BLEED-TOUCHED TIMBURR (Lv 42, catchable on `:BLEED` field, `S_TIMBURR_688`!)
    timb_rb = (
        'Pokemon.play_cry(:TIMBURR, 0, 95, 100) rescue nil\n'
        'pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        'pbWait(0.3)\n'
        'if pbConfirmMessage(_INTL("A Bleed-touched TIMBURR (Lv 42) grips its timber beam tightly by the pit rim. Battle it?"))\n'
        '  setBattleRule("field", :BLEED) rescue nil\n'
        '  setBattleRule("cannotRun")\n'
        '  setBattleRule("outcomeVar", 97)\n'
        '  setBattleRule("disablePokeBalls") if $player.badge_count < 12   # line floor\n'
        '  WildBattle.start(:TIMBURR, 42)\n'
        '  if [1, 4].include?($game_variables[97])\n'
        f'    $game_switches[{S_TIMBURR_688}] = true\n'
        '    $game_screen.start_flash(Color.new(175, 150, 235, 140), 14) rescue nil\n'
        '    pbWait(0.35)\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Timburr rests its chin on its timber beam and keeps listening to the ringing air."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bleed-Touched Timburr (Lv 42)', 'at': [42, 34],
        'pages': [
            {'graphic': {'sprite': 'Followers/TIMBURR', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': timb_rb}]},
            {'cond': {'switch': S_TIMBURR_688}, 'trigger': 'action', 'through': True,
             'commands': ['Faint crystal dust marks where the listening Timburr rested its timber beam.']},
        ],
    })

    # South Champion's Dais Echo Reliquary (`S821` -> `EXPERTBELT` + `MUSCLEBAND`)!
    rel_rb = (
        f'if $game_switches[{S_RELIQ_688}]\n'
        '  pbMessage(_INTL("CHAMPION\'S ECHO RELIQUARY — Engraved in Nadir chalk-script: \'Every bout leaves an echo in the stone.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Resting upon the Champion\'s Dais are a pristine Expert Belt and a weathered Muscle Band!"))\n'
        '  pbReceiveItem(:EXPERTBELT)\n'
        '  pbReceiveItem(:MUSCLEBAND)\n'
        f'  $game_switches[{S_RELIQ_688}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Echo Coliseum Reliquary', 'at': [37, 46],
              'pages': [{'trigger': 'action', 'commands': [{'script': rel_rb}]}]})

    # Arena Campfire Medic + ALL 1 VERIFIED PBS TRAINER (`pbs/trainers.txt: # Map 688 Echo Coliseum`)!
    E.append(P6A._medic_npc(
        'Bleed-Watcher Monk', [26, 20], 'NPC 22', 'left',
        'Monk: The Fist Plate\'s echo still makes Pokémon dizzy down in the pit. Rest your team by our quiet flame?',
        'Monk: Steady hands and clear ears. Listen to the pit, if you dare — but never argue with it.',
    ))
    E.append(P6B._trainer_event(
        'Channeler Calliope', [45, 20], 'trainer_CHANNELER', 'down',
        'CHANNELER', 'Calliope',
        'Channeler Calliope: Can you hear the old Ironreach crowd cheering from the stones? Let\'s give them a fight worthy of the echo!',
        'Channeler Calliope: They\'re still cheering. Listen. Not for me.',
        field='BLEED', sight=4,
    ))

    # Collectibles & Sign
    E.append(P6A._item_ball([19, 32], 'FIGHTINGGEM', 'Item 688 FightingGem'))
    E.append(P6A._item_ball([55, 32], 'HYPERPOTION', 'Item 688 HyperPotion'))
    E.append(P6A._hidden_item([37, 29], 'SPELLTAG', 'Hidden 688 SpellTag'))
    E.append(P6A._sign('Echo Coliseum Sign', [34, 8],
                       'ECHO COLISEUM — BLEED AMPHITHEATRE. ↑ The Tailings · ↓ Sunken Fighting Pit. Stand at the ring center to hear what the stone kept.'))

    P6A._seal_cells(Lr, TID_LUMEN, [(34, 8), (37, 46)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(37, 4), label='688 Echo Coliseum',
        check_rubric=True, outdoor=True,
        must_be_clear=[(37, 0), (37, 4), (37, 35), (41, 34), (37, 47)],
    )

    spec = {
        'id': 688,
        'name': 'Echo Coliseum',
        'parent': 692,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'BLEED',
        'tone': [-16, -8, 16, 14],
        'fog': {'name': 'prismfall_glass', 'opacity': 24, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': False,
            'MapPosition': POS_688,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(688, Lr, spec, '688_echo_coliseum.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ironreach_quarry_echo.py (Batch 6G): 688 Echo Coliseum (74x58, TS 60, Concentric Bleed Arena + Echo + Timburr).\n')
    return Lr


def build_all():
    print('=== Building Batch 6G Part B: Long Drop, Tailings, Grudgestone Quarry (1F+B1F) & Echo Coliseum (672, 684, 685, 688, 692) ===')
    verify_grudgestone_puzzle_bfs()
    out = {}
    out[672] = build_672()
    out[692] = build_692()
    out[684] = build_684()
    out[685] = build_685()
    out[688] = build_688()
    print('=== Part B COMPLETE (5/5 Ironreach/Quarry/Echo maps + BFS Proof verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
