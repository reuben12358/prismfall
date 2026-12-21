#!/usr/bin/env python3
"""mapgen/layouts/batch6h_meridian_hart_hoarwood.py — Act III Batch 6H (Part B):
Meridian Black Site (Explicit Exhaustive BFS-Verified Security-Gate Puzzle!), The Hart's Run & The Hoarwood
(3 Grand v2 Maps: 699 Meridian Black Site, 700 The Hart's Run, 701 The Hoarwood).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 699 Meridian Black Site (59x55, TS 60 PF Rejuv Lumen, Covert Containment Lab, :FACTORY):
      * **EXPLICIT EXHAUSTIVE BFS-VERIFIED Security-Gate / Bus-Routing Puzzle** (`A ^ B ^ C == 0`):
        - 3 Coupled Meridian Power-Bus Terminals (`T1` Main Security Hub flips A+B, `T2` West Cryo-Reactor
          flips B+C, `T3` East Telemetry Wing flips A+C — NEVER traps the player on any wing!)
        - Mainframe Override Console (`S836`, clears North Type: Null Cradle Bulkhead iff `A=0, B=1, C=1`)
        - NW Genesect Prototype Archive Bay (`PG_NULL_ARCHIVE`, reachable from West Cryo Wing iff `A=1, B=0, C=1`!)
        - `verify_black_site_puzzle_bfs()` proves: `20` reachable joint states, `100%` conservation,
          **`0` bypasses**, **`0` soft-locks**, min Cradle = `3` actions, min Prototype Bay = `2` actions,
          + `S301` Puzzle Skip Bypass + `build.py --strict` **`GATE ok`**!
      * Canon Postgame / Ch10 Beats (`TRIAL_EVENTS.yaml`, `story/41_SCRIPT_POSTGAME.md`):
        - **Calla (`CALLA`)** at the Blast Door (`PG_BLACK_SITE_DOOR`)
        - **Type: Null Containment Cradle** (`lm_cradle_cold` + `Followers/TYPENULL`, `PG_NULL_CRADLE`, `S837`)
        - **Genesect Prototype Bay** (`Followers/GENESECT`, `PG_NULL_ARCHIVE`, `S838` -> `DUBIOUSDISC` + `METALCOAT`)
      * LIVE South Blast-Door Airlock `(28..30, 51)` -> `680 The Rootdeep (36, 22, down)`!
  - 700 The Hart's Run (140x70, TS 53 PF Rejuv Wild, Royal Hunt Bridleway, :MEADOW):
      * LIVE East Royal Gate `(139, 32..36)` -> `280 Verdance - Market Terraces (37, 74, up)`!
      * LIVE West Downs Exit `(0, 32..36)` <-> `701 The Hoarwood (77, 114, left)`!
      * LIVE SW Bridleway `(14..18, 69)` <-> `682 The Royal Chase (42, 3, down)`!
      * LIVE SE Silk-Track `(116..120, 69)` <-> `703 Gossamer Heartwood (38, 3, down)`!
      * Twin Royal Hunting Towers (`gt_tower`), **Monumental White Hart Carved in Chalk** on the north downs
        with **Canon Secret "The Carved Hart's Eye Is a Trapdoor"** (`S839` -> `MUSCLEBAND` + `RAREBONE`),
        **Canon Ch11 Juno Thane-Speech Rehearsal #1**, Stantler/Sawsbuck herd, and ALL 4 verified PBS trainers
        (`Wystan`, `Gerent`, `Oswin`, `Leofric`)!
  - 701 The Hoarwood (80x130, TS 52 PF Rejuv Snow, Frosted Conifer Border Forest, :SNOWY_MOUNTAIN):
      * LIVE SE Trail `(79, 112..116)` <-> `700 The Hart's Run (3, 34, right)`!
      * LIVE West Waystation Road `(0, 60..64)` <-> `710 Snowbriar (73, 30, left)`!
      * LIVE North Alpine Gorge `(38..42, 0)` <-> `704 Frostfang Pass 1F (32, 61, up)`!
      * Guarded SW Track `(22..26, 129)` -> `592 The Icecutters' Haul (68, 52, up)` (Sawyer's Cross)!
      * 4-row frosted snow cliffs (`shs4_h6`), dense 3-4 row snow-spruce canopy, Surfable snow streams
        (`Still water snow`, 0 walkable water!) with timber sled-bridges!
      * **Frost-Giant Pine (`pf_g_elder_ice` 12x12)** hiding **Canon Hidden Mega Stone `ABOMASITE`** (`badges >= 13`)!
      * **Royal Winter Hunting Lodges** (`wb_long`, `kf_aframe2`) & **Canon Secret "A Lodge with One Room
        That Is Still Warm"** (`S840` -> free hearth heal + `NEVERMELTICE` + `ICYROCK`)!
      * **Canon `IS_WHITE_STAG` Sighting Clearing** (`Followers/SAWSBUCK_3`, `S841 -> S842`) + Juno Ch11
        "The First Snow" beat + ALL 3 verified PBS trainers (`Stig`, `Frida`, `Halvar`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6h_meridian_hart_hoarwood.py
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
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import wyrmrest_gym as WG
import sovereigns_ascent as SA
import batch6e_cinderhorn_volcano as P6EC
import batch6f_ossaria_highlands as P6FA
import rimeholt_town as RT
import batch6h_elowen_royal_way as P6HA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _mega_stone_event, _verify_no_walkable_water,
)

TID_SNOW = 52    # 701 The Hoarwood
TID_WILD = 53    # 700 The Hart's Run
TID_LUMEN = 60   # 699 Meridian Black Site

POS_699 = [0, 13, 14]
POS_700 = [0, 8, 9]
POS_701 = [0, 6, 9]

# Canonical Story / Postgame Flags (`design/FLAGS.md`, `design/TRIAL_EVENTS.yaml`)
S_POSTGAME = 160
S_BLACK_SITE_OPEN = 172
S_TYPE_NULL_GIFT = 180
S_PG_REGISTRY = 270
S_PUZZLE_SKIP = 301

# Local Batch 6H Part B Switches (strictly >= 833 — verified 0 collisions repo-wide!)
S_GATE_A_699 = 833        # 699 Meridian Black Site: West Cryo-Reactor Laser Catwalk A powered
S_GATE_B_699 = 834        # 699 Meridian Black Site: East Telemetry Laser Catwalk B powered
S_GATE_C_699 = 835        # 699 Meridian Black Site: North Cradle / NW Prototype Catwalk C powered
S_OVERRIDE_699 = 836      # 699 Meridian Black Site: Mainframe Override Clearance (opens Cradle Bulkhead!)
S_CRADLE_CACHE_699 = 837  # 699 Meridian Black Site: Type: Null Cradle Memory-Drive Archive
S_PROTO_CACHE_699 = 838   # 699 Meridian Black Site: Genesect Prototype Bay Mastery Dossier Cache
S_HART_EYE_700 = 839      # 700 The Hart's Run: Secret Carved White Hart's Eye Trapdoor Cache
S_WARM_LODGE_701 = 840    # 701 The Hoarwood: Secret Warm-Room Royal Hunting Lodge Cache
S_STAG_START_710 = 841    # 710 Snowbriar / 701 Hoarwood: IS_WHITE_STAG quest started at Snowbriar Lodge
S_STAG_DONE_701 = 842     # 701 The Hoarwood: IS_WHITE_STAG encounter resolved

# Register 4-row vault-steel (`cvQ4_h6`) & neon-glass (`cvZ4_h6`) kits on TS 60, and 4-row snow (`shs4_h6`) on TS 52!
if 'cvQ4_h6' not in K.KITS and 'cvQ' in K.KITS:
    DK.extend_cliff_rows('cvQ', total_rows=4, register_as='cvQ4_h6')
if 'cvZ4_h6' not in K.KITS and 'cvZ' in K.KITS:
    DK.extend_cliff_rows('cvZ', total_rows=4, register_as='cvZ4_h6')
if 'shs4_h6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=4, register_as='shs4_h6')

T60_GRATE = int(RC.resolve(np.array([[[P1('lm_grate')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])
T60_LASER = int(RC.resolve(np.array([[[P1('cr_red_c')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])


class BlackSiteVault(WG.DragonDenHall):
    """TS 60 (`PF Rejuv Lumen`) 4-row covert Meridian underground containment lab with dark coolant sumps."""
    def __init__(self, W, H, seed, wall_kit='cvQ4_h6', ter_kit='cvZ4_h6'):
        super().__init__(W, H, seed, wall_kit=wall_kit, ter_kit=ter_kit, pool='Cave Pool', base_p='Q')
        self.tid = TID_LUMEN
        self.auto = {
            'w': ('Cave Pool', 'pf'),
            's': ('Still water', 'rejuvenation'),
            'W': ('Sea deep', 'rejuvenation'),
        }
        self.JOIN = dict(K.RMap.JOIN, w='w', s='s', W='W')
        self.AUTO_Z = dict(K.RMap.AUTO_Z, w=0, s=0, W=0)


# =================================================================================================
# EXPLICIT EXHAUSTIVE BFS PUZZLE PROOF (699 Meridian Black Site: 3-Bus Security-Gate & Override!)
# =================================================================================================
def verify_black_site_puzzle_bfs():
    """Exhaustively prove solvability, minimum action budgets, conservation invariant (A^B^C == 0),
    0 bypasses, and 0 soft-locks from EVERY reachable `(zone, a, b, c, override_cleared)` state!

    Zones:
      0 = South Blast-Door Airlock & Central Security Hub (connected to 680 exit; holds Terminal T1 [A^1, B^1],
          Mainframe Override Console [sets ov=1 iff (A=0, B=1, C=1)], and Circuit Breaker Reset)
      1 = West Cryo-Reactor Wing (connected to Zone 0 iff Security Catwalk A == 1; holds Terminal T2 [B^1, C^1]
          — NEVER drops A!)
      2 = East Telemetry & Memory-Drive Wing (connected to Zone 0 iff Security Catwalk B == 1; holds Terminal T3
          [A^1, C^1] — NEVER drops B!)
      3 = North Type: Null Cradle Chamber (connected to Zone 0 iff Catwalk C == 1 AND override_cleared == 1!)
      4 = NW Genesect Prototype Archive Bay (connected to Zone 1 iff Catwalk C == 1 -> requires A=1, B=0, C=1!)
    """
    init = (0, 0, 0, 0, 0)

    def _neighbors(st, allow_terminals=True):
        z, a, b, c, ov = st
        out = []
        if z == 0:
            if a:
                out.append(((1, a, b, c, ov), 'cross_CatwalkA_to_Cryo'))
            if b:
                out.append(((2, a, b, c, ov), 'cross_CatwalkB_to_Telemetry'))
            if c and ov:
                out.append(((3, a, b, c, ov), 'cross_CatwalkC_to_Cradle'))
            if allow_terminals:
                out.append(((0, a ^ 1, b ^ 1, c, ov), 'toggle_T1(A,B)'))
                if a == 0 and b == 1 and c == 1 and ov == 0:
                    out.append(((0, a, b, c, 1), 'authorize_OverrideMainframe'))
                if a or b or c:
                    out.append(((0, 0, 0, 0, ov), 'reset_CircuitBreakers'))
        elif z == 1:
            if a:
                out.append(((0, a, b, c, ov), 'cross_CatwalkA_to_Hub'))
            if c:
                out.append(((4, a, b, c, ov), 'cross_CatwalkC_to_PrototypeBay'))
            if allow_terminals:
                out.append(((1, a, b ^ 1, c ^ 1, ov), 'toggle_T2(B,C)'))
        elif z == 2:
            if b:
                out.append(((0, a, b, c, ov), 'cross_CatwalkB_to_Hub'))
            if allow_terminals:
                out.append(((2, a ^ 1, b, c ^ 1, ov), 'toggle_T3(A,C)'))
        elif z == 3:
            if c and ov:
                out.append(((0, a, b, c, ov), 'cross_CatwalkC_to_Hub'))
        elif z == 4:
            if c:
                out.append(((1, a, b, c, ov), 'cross_CatwalkC_to_Cryo'))
        return out

    # 1. Exhaustive BFS over ALL reachable joint states
    q = deque([(init, [])])
    seen = {init: []}
    cradle_sol = None
    proto_sol = None
    bypass = False

    while q:
        st, path = q.popleft()
        z, a, b, c, ov = st
        if (a ^ b ^ c) != 0:
            bypass = True
        if a == 1 and b == 1 and c == 1:
            bypass = True
        if z == 3 and not (c == 1 and ov == 1):
            bypass = True
        if z == 4 and not (a == 1 and c == 1):
            bypass = True
        if z == 3 and cradle_sol is None:
            cradle_sol = path
        if z == 4 and proto_sol is None:
            proto_sol = path
        for nst, act in _neighbors(st, allow_terminals=True):
            if nst not in seen:
                seen[nst] = path + [act]
                q.append((nst, path + [act]))

    assert not bypass, '699 Meridian Black Site: PUZZLE BYPASS / CONSERVATION VIOLATION!'
    assert cradle_sol is not None, '699 Meridian Black Site: North Cradle Chamber UNSOLVABLE!'
    assert proto_sol is not None, '699 Meridian Black Site: NW Prototype Archive Bay UNSOLVABLE!'

    # 2. Non-triviality check: ZERO goals reachable with terminals untouched
    q0 = deque([init])
    vis0 = {init}
    while q0:
        cur = q0.popleft()
        assert cur[0] not in (3, 4), f'699 Meridian Black Site: Goal zone {cur[0]} reachable without puzzle!'
        for nxt, _ in _neighbors(cur, allow_terminals=False):
            if nxt not in vis0:
                vis0.add(nxt)
                q0.append(nxt)

    # 3. Exhaustive 0-Softlock Proof: from EVERY reachable state, BOTH exit (zone 0), Cradle (zone 3) & Bay (zone 4) remain reachable!
    softlocks = 0
    for st in seen:
        rq = deque([st])
        rvis = {st}
        has_exit = (st[0] == 0)
        has_cradle = (st[0] == 3)
        has_proto = (st[0] == 4)
        while rq:
            cur = rq.popleft()
            if cur[0] == 0:
                has_exit = True
            if cur[0] == 3:
                has_cradle = True
            if cur[0] == 4:
                has_proto = True
            if has_exit and has_cradle and has_proto:
                break
            for nxt, _ in _neighbors(cur, allow_terminals=True):
                if nxt not in rvis:
                    rvis.add(nxt)
                    rq.append(nxt)
        if not (has_exit and has_cradle and has_proto):
            softlocks += 1

    assert softlocks == 0, f'699 Meridian Black Site: {softlocks} SOFTLOCK STATES DETECTED!'
    n_c_acts = sum(1 for a in cradle_sol if a.startswith(('toggle_', 'authorize_')))
    n_p_acts = sum(1 for a in proto_sol if a.startswith(('toggle_', 'authorize_')))
    print(f'  [699 BFS PROOF] PASS | states={len(seen)} | conservation(A^B^C==0)=100% | bypasses=0 | softlocks=0 | '
          f'min_Cradle={n_c_acts} acts ({cradle_sol}) | min_ProtoBay={n_p_acts} acts ({proto_sol})')
    return {'states': len(seen), 'bypasses': 0, 'softlocks': 0, 'min_cradle': n_c_acts, 'min_proto': n_p_acts}


def _switch_bulkhead_tile(name, at, override_sw, catwalk_sw, with_hint=False):
    """North Containment Bulkhead catwalk tile: passable ONLY when BOTH Override AND Catwalk C are ON (or S301 Skip)."""
    p1 = {
        'graphic': {'tile': T60_LASER},
        'trigger': 'action',
        'commands': (
            [{'script': 'pbMessage(_INTL("CONTAINMENT BULKHEAD SEALED — Power Bus C (North Conduit) AND authorize the Central Mainframe Override (requires A=OFF, B=ON, C=ON) to retract the laser barrier!"))'}]
            if with_hint else []
        ),
    }
    p2 = {
        'cond': {'switch': override_sw, 'switch2': catwalk_sw},
        'graphic': {'tile': T60_GRATE},
        'trigger': 'touch',
        'commands': [],
    }
    p3 = {
        'cond': {'switch': S_PUZZLE_SKIP},
        'graphic': {'tile': T60_GRATE},
        'trigger': 'touch',
        'commands': [],
    }
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': [p1, p2, p3]}


# =================================================================================================
# 1. MAP 699 — MERIDIAN BLACK SITE (59x55, TS 60 PF Rejuv Lumen, Covert Lab + BFS Puzzle, :FACTORY)
#    LIVE WARP:
#      - South Blast-Door Airlock (28..30, 51) -> 680 The Rootdeep (36, 22, down)
# =================================================================================================
def build_699():
    """Meridian Black Site: Covert 59x55 subterranean Meridian containment facility hidden off
    The Rootdeep Lift Road. Features an explicit exhaustive BFS-verified 3-Bus Security-Gate &
    Mainframe Override puzzle (0 bypasses, 0 soft-locks, GATE ok), Calla at the Blast Door,
    Type: Null Containment Cradle (PG_NULL_CRADLE), and Genesect Prototype Bay (PG_NULL_ARCHIVE)!"""
    W, H = 59, 55
    cx = 29
    m = BlackSiteVault(W, H, seed=69901, wall_kit='cvQ4_h6', ter_kit='cvZ4_h6')

    # --- 1. 5-Zone Subterranean Containment Layout Separated by Deep Coolant Channels (0 Bypass!) ---
    #   Zone 0 (South Blast-Door Airlock & Central Security Hub): x=19..39, y=26..51
    #   Zone 1 (West Cryo-Reactor Wing):                          x=6..15,  y=22..40
    #     -> connected to Zone 0 ONLY via Retractable Laser Catwalk A (`x=16..18, y=32..34`)!
    #   Zone 2 (East Telemetry & Memory-Drive Wing):              x=43..52, y=22..40
    #     -> connected to Zone 0 ONLY via Retractable Laser Catwalk B (`x=40..42, y=32..34`)!
    #   Zone 3 (North Type: Null Containment Cradle Chamber):     x=20..38, y=7..19
    #     -> connected to Zone 0 ONLY via North Bulkhead Catwalk (`x=28..30, y=20..25`, requires Override + C)!
    #   Zone 4 (NW Genesect Prototype Archive Bay — Mastery!):    x=6..16,  y=7..16
    #     -> connected to Zone 1 ONLY via NW Prototype Catwalk C (`x=9..11, y=17..21`, requires C)!
    m.ht[:] = MASS
    m.cls[:] = '.'
    # Deep Glowing Meridian Coolant Sump Basin enclosing all 5 security bays (`s` = Still water, `w` = glowing Cave Pool!)
    m.box(5, 6, 53, 47, FLOOR, 's')
    m.box(16, 20, 42, 41, FLOOR, 'w')     # Glowing blue reactor coolant ring around Central Hub!
    # Carve 5 Isolated Deck Platforms
    m.box(19, 26, 39, 46, FLOOR, '.')     # Zone 0: Central Security Hub
    m.box(25, 45, 33, 52, FLOOR, '.')     # Zone 0: South Blast-Door Airlock
    m.box(6, 22, 15, 40, FLOOR, '.')      # Zone 1: West Cryo-Reactor Wing
    m.box(43, 22, 52, 40, FLOOR, '.')     # Zone 2: East Telemetry Wing
    m.box(20, 7, 38, 19, FLOOR, '.')      # Zone 3: North Type: Null Containment Cradle Chamber!
    m.box(6, 7, 16, 16, FLOOR, '.')       # Zone 4: NW Genesect Prototype Archive Bay!

    m.plan_cliffs(rows=4)
    m.floor_zone(19, 26, 39, 52, 'plaza')
    m.floor_zone(6, 22, 15, 40, 'slate')
    m.floor_zone(43, 22, 52, 40, 'slate')
    m.floor_zone(20, 7, 38, 19, 'obsidian')
    m.floor_zone(6, 7, 16, 16, 'obsidian')
    m.paint()

    # Crisp Meridian Industrial Lab Decking + Glowing Bus-Routing Light Conduits (guide player by light!)
    pave = (P1('lm_pave0'), P1('lm_pave1'))
    plaza = (P1('lm_plaza0'), P1('lm_plaza1'))
    low = (P1('lm_low0'), P1('lm_low1'))
    strip_h = P1('lm_strip_h_on')
    strip_v = P1('lm_strip_v_on')
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if 20 <= x <= 38 and 7 <= y <= 19:
                m.L[0, y, x] = low[(x + y) % 2] if not (26 <= x <= 32 and 10 <= y <= 18) else plaza[(x + y) % 2]
            elif 6 <= x <= 16 and 7 <= y <= 16:
                m.L[0, y, x] = low[(x + y) % 2] if not (9 <= x <= 13 and 9 <= y <= 15) else plaza[(x + y) % 2]
            elif 25 <= x <= 33 and 27 <= y <= 51:
                m.L[0, y, x] = plaza[(x + y) % 2]
            else:
                m.L[0, y, x] = pave[(x + y) % 2]

    # Glowing Neon Floor Conduits Visually Tracing Bus A (West), Bus B (East) & Bus C (North)!
    for xx in range(20, 26):
        m.L[1, 33, xx] = strip_h
    for xx in range(33, 39):
        m.L[1, 33, xx] = strip_h
    for yy in range(26, 33):
        m.L[1, yy, 29] = strip_v
    for yy in range(13, 19):
        m.L[1, yy, 29] = strip_v
    for yy in range(23, 33):
        m.L[1, yy, 10] = strip_v

    # --- 2. High-Tech Meridian Facility Props: Type: Null Cradle, Prototype Stasis Core, Monitors, Racks & Generators ---
    for nm, px, py in (
        # North Zone 3 — Type: Null Containment Cradle Chamber (`cx=29`)!
        ('lm_cradle_cold', 29, 10),     # Centerpiece Type: Null Containment Cradle (base 29,11)
        ('lm_core', 22, 9), ('lm_core', 34, 9),
        ('lm_monitors', 25, 9), ('lm_monitors', 32, 9),
        ('lm_rack', 21, 14), ('lm_rack', 37, 14),
        ('lm_holo', 26, 15), ('lm_holo', 32, 15),
        ('lm_arclamp', 23, 16), ('lm_arclamp', 35, 16),
        # NW Zone 4 — Genesect Prototype Archive Bay!
        ('lm_vault', 10, 8),            # Prototype Containment Vault!
        ('lm_monitors', 7, 9), ('lm_monitors', 14, 9),
        ('lm_rack', 7, 13), ('lm_rack', 15, 13),
        ('lm_holo', 14, 12),
        # Zone 0 — Central Security Hub Terminals, Override Console & Blast-Door Airlock!
        ('lm_monitors', 24, 30),        # Terminal T1 (Bus A+B) console backdrop!
        ('lm_holo', 29, 27),            # Central Mainframe Override Console (base 29,29 -> interact at 29,29)!
        ('lm_monitors', 33, 30),        # Circuit Breaker Reset Console backdrop!
        ('lm_gen', 20, 28), ('lm_gen', 37, 28),
        ('lm_gen', 20, 42), ('lm_gen', 37, 42),
        ('lm_arclamp', 25, 45), ('lm_arclamp', 33, 45),
        ('lm_arclamp', 21, 36), ('lm_arclamp', 37, 36),
        ('lm_cam', 26, 47), ('lm_cam', 32, 47),
        ('lm_rack', 20, 38), ('lm_rack', 38, 38),
        ('lm_desk', 22, 44),            # Med-Station Supply Desk
        ('pf_signpost', 26, 49),        # Black Site Airlock Plaque (base 26,50)
        # Zone 1 — West Cryo-Reactor Wing (`T2` Bus B+C)!
        ('lm_gen', 7, 24), ('lm_core', 12, 24),
        ('lm_monitors', 9, 27),         # Terminal T2 (Bus B+C) console!
        ('lm_rack', 7, 35), ('lm_rack', 14, 35),
        ('cr_blue_t', 7, 30), ('cr_teal_t', 14, 37),
        # Zone 2 — East Telemetry & Memory-Drive Wing (`T3` Bus A+C)!
        ('lm_gen', 50, 24), ('lm_core', 44, 24),
        ('lm_monitors', 48, 27),        # Terminal T3 (Bus A+C) console!
        ('lm_rack', 44, 35), ('lm_rack', 51, 35),
        ('lm_case', 46, 36), ('lm_case', 49, 36),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # Clear key arrival, terminal-front & chamber tiles cleanly
    avoid = [(29, 49), (29, 51), (29, 30), (25, 32), (34, 32), (10, 29), (49, 29), (29, 13), (11, 12)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [699 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Exit -> 680, BFS Security Catwalks, Calla Blast Door, Type: Null Cradle & Genesect Bay! ---
    E = []
    P6A._warp_strip(E, 'South Blast-Door Airlock to The Rootdeep', [(x, 51) for x in (28, 29, 30)], 680, 36, 22, 'down', se='Door exit')

    # SWITCH-GATED RETRACTABLE LASER CATWALKS (100% matching `verify_black_site_puzzle_bfs()`!)
    idx = 0
    for yy in range(32, 35):
        for xx in range(16, 19):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Catwalk A {idx}', [xx, yy], open_switch=S_GATE_A_699,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T60_GRATE))
    idx = 0
    for yy in range(32, 35):
        for xx in range(40, 43):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Catwalk B {idx}', [xx, yy], open_switch=S_GATE_B_699,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T60_GRATE))
    idx = 0
    for yy in range(17, 22):
        for xx in range(9, 12):
            idx += 1
            E.append(WG._switch_bridge_tile(f'Bridge Catwalk C {idx}', [xx, yy], open_switch=S_GATE_C_699,
                                            skip_switch=S_PUZZLE_SKIP, tile_open=T60_GRATE))
    idx = 0
    for yy in range(20, 26):
        for xx in range(28, 31):
            idx += 1
            E.append(_switch_bulkhead_tile(f'Bridge North Bulkhead {idx}', [xx, yy],
                                           override_sw=S_OVERRIDE_699, catwalk_sw=S_GATE_C_699,
                                           with_hint=(yy == 25)))

    def _st():
        return (
            f'sa = $game_switches[{S_GATE_A_699}] ? "ONLINE" : "LOCKED"\n'
            f'sb = $game_switches[{S_GATE_B_699}] ? "ONLINE" : "LOCKED"\n'
            f'sc = $game_switches[{S_GATE_C_699}] ? "ONLINE" : "LOCKED"\n'
            f'ov = $game_switches[{S_OVERRIDE_699}] ? "CLEARED" : "SEALED"\n'
        )

    t1_rb = (
        _st()
        + 'pbMessage(_INTL("SECURITY TERMINAL T1 (Main Hub) — Couples Bus A (West Cryo) & Bus B (East Telemetry).\\nStatus: Bus A={1} · Bus B={2} · Bus C={3} | Override={4}", sa, sb, sc, ov))\n'
        + 'if pbConfirmMessage(_INTL("Toggle Bus A and Bus B together?"))\n'
        + '  pbSEPlay("PC access", 80, 100) rescue nil\n'
        + f'  $game_switches[{S_GATE_A_699}] = !$game_switches[{S_GATE_A_699}]\n'
        + f'  $game_switches[{S_GATE_B_699}] = !$game_switches[{S_GATE_B_699}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Security catwalks cycle! Bus A={1} · Bus B={2} · Bus C={3}", sa, sb, sc))\n'
        + 'end'
    )
    t2_rb = (
        _st()
        + 'pbMessage(_INTL("SECURITY TERMINAL T2 (West Cryo-Reactor) — Couples Bus B (East) & Bus C (North/NW).\\nStatus: Bus A={1} · Bus B={2} · Bus C={3} | Override={4}", sa, sb, sc, ov))\n'
        + 'if pbConfirmMessage(_INTL("Toggle Bus B and Bus C together?"))\n'
        + '  pbSEPlay("PC access", 80, 100) rescue nil\n'
        + f'  $game_switches[{S_GATE_B_699}] = !$game_switches[{S_GATE_B_699}]\n'
        + f'  $game_switches[{S_GATE_C_699}] = !$game_switches[{S_GATE_C_699}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Cryo bus relays hum! Bus A={1} · Bus B={2} · Bus C={3}", sa, sb, sc))\n'
        + 'end'
    )
    t3_rb = (
        _st()
        + 'pbMessage(_INTL("SECURITY TERMINAL T3 (East Telemetry) — Couples Bus A (West) & Bus C (North/NW).\\nStatus: Bus A={1} · Bus B={2} · Bus C={3} | Override={4}", sa, sb, sc, ov))\n'
        + 'if pbConfirmMessage(_INTL("Toggle Bus A and Bus C together?"))\n'
        + '  pbSEPlay("PC access", 80, 100) rescue nil\n'
        + f'  $game_switches[{S_GATE_A_699}] = !$game_switches[{S_GATE_A_699}]\n'
        + f'  $game_switches[{S_GATE_C_699}] = !$game_switches[{S_GATE_C_699}]\n'
        + '  $game_map.need_refresh = true\n'
        + _st()
        + '  pbMessage(_INTL("Telemetry relays lock in! Bus A={1} · Bus B={2} · Bus C={3}", sa, sb, sc))\n'
        + 'end'
    )
    ov_rb = (
        _st()
        + f'if $game_switches[{S_OVERRIDE_699}]\n'
        + '  pbMessage(_INTL("MAINFRAME OVERRIDE — CLEARED! Whenever Bus C is ONLINE, the North Type: Null Cradle Bulkhead stands open."))\n'
        + f'elsif !$game_switches[{S_GATE_A_699}] && $game_switches[{S_GATE_B_699}] && $game_switches[{S_GATE_C_699}]\n'
        + '  pbMessage(_INTL("East-North security parity verified (Bus A=LOCKED, Bus B=ONLINE, Bus C=ONLINE)!"))\n'
        + '  if pbConfirmMessage(_INTL("Authorize Mainframe Override to retract the North Containment Cradle Bulkhead?"))\n'
        + '    pbSEPlay("Door open", 85, 100) rescue nil\n'
        + f'    $game_switches[{S_OVERRIDE_699}] = true\n'
        + '    $game_map.need_refresh = true\n'
        + '    pbMessage(_INTL("OVERRIDE ACCEPTED — North Type: Null Containment Bulkhead retracted!"))\n'
        + '  end\n'
        + 'else\n'
        + '  pbMessage(_INTL("MAINFRAME OVERRIDE — Parity mismatch.\\nRequired: Bus A=LOCKED, Bus B=ONLINE, Bus C=ONLINE.\\nCurrent: Bus A={1} · Bus B={2} · Bus C={3}", sa, sb, sc))\n'
        + '  pbMessage(_INTL("Calla\'s Note: Only TWO buses can draw load at once! Toggle T1, cross East to T3, then authorize here. (Or cross West to T2 to open the NW Prototype Bay!)"))\n'
        + 'end'
    )
    reset_rb = (
        _st()
        + 'pbMessage(_INTL("CIRCUIT BREAKER RESET — Bus A={1} · Bus B={2} · Bus C={3} | Override={4}", sa, sb, sc, ov))\n'
        + 'if pbConfirmMessage(_INTL("Reset all three power buses back to LOCKED?"))\n'
        + '  pbSEPlay("PC close", 80, 95) rescue nil\n'
        + f'  [{S_GATE_A_699}, {S_GATE_B_699}, {S_GATE_C_699}].each {{ |s| $game_switches[s] = false }}\n'
        + '  $game_map.need_refresh = true\n'
        + '  pbMessage(_INTL("All three security buses reset to LOCKED."))\n'
        + 'end'
    )

    E.append({'type': 'event', 'name': 'Terminal T1 (Bus A+B)', 'at': [25, 31],
              'pages': [{'trigger': 'action', 'commands': [{'script': t1_rb}]}]})
    E.append({'type': 'event', 'name': 'Terminal T2 (Bus B+C)', 'at': [10, 28],
              'pages': [{'trigger': 'action', 'commands': [{'script': t2_rb}]}]})
    E.append({'type': 'event', 'name': 'Terminal T3 (Bus A+C)', 'at': [49, 28],
              'pages': [{'trigger': 'action', 'commands': [{'script': t3_rb}]}]})
    E.append({'type': 'event', 'name': 'Mainframe Override Console', 'at': [29, 29],
              'pages': [{'trigger': 'action', 'commands': [{'script': ov_rb}]}]})
    E.append({'type': 'event', 'name': 'Circuit Breaker Reset', 'at': [34, 31],
              'pages': [{'trigger': 'action', 'commands': [{'script': reset_rb}]}]})

    # CANON EVENT: CALLA AT THE BLACK SITE BLAST DOOR (`PG_BLACK_SITE_DOOR`, `design/TRIAL_EVENTS.yaml`!)
    calla_rb = (
        f'if $game_switches[{S_POSTGAME}] && $game_switches[{S_PG_REGISTRY}]\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: I know the Black Site\'s codes. I wrote half of them before I realised what Quent was keeping behind the north bulkhead."))\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Balance Bus B and Bus C while isolating Bus A to clear the Mainframe Override for Type: Null\'s cradle. Or route Bus A + Bus C from West Cryo to open the NW Prototype Bay."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Keep your voice down. You\'re inside Meridian\'s off-ledger facility beneath the Rootdeep."))\n'
        '  pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Quent wired the catwalks on a two-bus conservation lock — only TWO bridges stay powered at once. Start with Terminal T1 ahead on the left."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Black Site door', 'at': [27, 46],
        'pages': [{'graphic': {'sprite': 'CALLA', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': calla_rb}]}],
    })

    # CANON EVENT: TYPE: NULL CONTAINMENT CRADLE (`PG_NULL_CRADLE`, `Followers/TYPENULL`, `S180` / `S837`!)
    cradle_rb = (
        f'if $game_switches[{S_CRADLE_CACHE_699}]\n'
        '  pbMessage(_INTL("TYPE: NULL CONTAINMENT CRADLE — Empty harness clasps hang warm and quiet. Engraved inside the steel rim: \'PROJECT CHIMERA — RKS COMPATIBLE.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Inside the humming cryo-cradle stands TYPE: NULL, its bronze mask tilting carefully toward the clink of your badge case..."))\n'
        '  pbMessage(_INTL("A sealed Meridian Memory-Drive case clicks open beside the cradle console!"))\n'
        '  pbReceiveItem(:UPGRADE)\n'
        '  pbReceiveItem(:SACHET)\n'
        '  pbReceiveItem(:MAXREVIVE)\n'
        f'  $game_switches[{S_CRADLE_CACHE_699}] = true\n'
        f'  $game_switches[{S_TYPE_NULL_GIFT}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cradle', 'at': [29, 12],
        'pages': [{'graphic': {'sprite': 'Followers/TYPENULL', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': cradle_rb}]}],
    })

    # CANON EVENT: GENESECT PROTOTYPE ARCHIVE BAY (`PG_NULL_ARCHIVE`, `Followers/GENESECT`, `S838` Mastery Reward!)
    proto_rb = (
        f'if $game_switches[{S_PROTO_CACHE_699}]\n'
        '  pbMessage(_INTL("PROTOTYPE ARCHIVE BAY — Stasis logs read: \'Specimen G-01. Cannon calibrator decoupled on Dr. Calla\'s authority. Do not reactivate without Accord seal.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Behind the frost-rimed stasis glass rests an ancient armored insectoid prototype — GENESECT — dormant in deep purple stasis!"))\n'
        '  pbMessage(_INTL("On the archive bench beside the stasis bay lie Quent\'s encrypted hardware modules!"))\n'
        '  pbReceiveItem(:DUBIOUSDISC)\n'
        '  pbReceiveItem(:METALCOAT)\n'
        f'  $game_switches[{S_PROTO_CACHE_699}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Prototype bay', 'at': [11, 11],
        'pages': [{'graphic': {'sprite': 'Followers/GENESECT', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': proto_rb}]}],
    })

    # Field Med-Station (free party heal inside the Black Site!), Logs & Collectibles
    E.append(P6A._medic_npc(
        'Black Site Med-Unit', [23, 45], 'NPC 21', 'right',
        'Med-Tech (whispering): Calla let you in? Keep quiet and let me run your Pokémon through the field auto-healer.',
        'Med-Tech: Full charge! Watch the neon floor strips — they show which bus powers each catwalk.',
    ))
    E.append(P6A._sign('Black Site Airlock Plaque', [26, 50],
                       'MERIDIAN BLACK SITE (SECTOR NULL) — Two-Bus Security Conservation Active: Only TWO laser catwalks hold power at once. T1 (Hub) toggles A+B · T2 (West) toggles B+C · T3 (East) toggles A+C.'))
    E.append(P6A._item_ball([8, 37], 'THUNDERSTONE', 'Item 699 ThunderStone'))
    E.append(P6A._item_ball([50, 38], 'MAGNET', 'Item 699 Magnet'))
    E.append(P6A._item_ball([22, 17], 'HYPERPOTION', 'Item 699 HyperPotion'))
    E.append(P6A._hidden_item([36, 17], 'PPMAX', 'Hidden 699 PPMax'))

    P6A._seal_cells(Lr, TID_LUMEN, [(25, 31), (10, 28), (49, 28), (29, 29), (34, 31), (26, 50)])
    _verify_no_walkable_water(Lr, TID_LUMEN, '699 Meridian Black Site')
    P6EC._verify_cinderhorn_map(
        Lr, TID_LUMEN, E, starts=[(29, 49), (11, 31), (47, 31), (29, 14), (11, 13)],
        label='699 Meridian Black Site',
        must_be_clear=[(29, 49), (29, 51), (29, 30), (25, 32), (10, 29), (49, 29), (29, 14), (11, 13)],
        outdoor=False, check_rubric=False,
    )

    spec = {
        'id': 699,
        'name': 'Meridian Black Site',
        'parent': 680,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Theme - Meridian', 'bgs': 'Machinery - Zenith'},
        'field': 'FACTORY',
        'tone': [-14, -10, 6, 16],
        'fog': {'name': 'prismfall_cave', 'opacity': 18, 'blend': 1, 'zoom': 150, 'sx': 0, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_699,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'rubric': False,
        'walk_from': [[11, 31], [47, 31], [29, 14], [11, 13]],
        'gates': [
            {
                'name': 'Meridian Black Site 3-Bus Security Lock',
                'from': [[29, 49]],
                'sealed': [[29, 14], [29, 12], [11, 13], [11, 11]],
            },
        ],
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(699, Lr, spec, '699_meridian_black_site.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_meridian_hart_hoarwood.py (Batch 6H): 699 Meridian Black Site (59x55, TS 60, BFS-verified 3-Bus Puzzle).\n')
    return Lr


# =================================================================================================
# 2. MAP 700 — THE HART'S RUN (140x70, TS 53 PF Rejuv Wild, Royal Hunt Bridleway, :MEADOW)
#    LIVE WARPS:
#      - East Royal Gate (139, 32..36) -> 280 Verdance - Market Terraces (37, 74, up)
#      - West Downs Exit (0, 32..36)   <-> 701 The Hoarwood (77, 114, left)
#      - SW Bridleway    (14..18, 69)  <-> 682 The Royal Chase (42, 3, down)
#      - SE Silk-Track   (116..120, 69)<-> 703 Gossamer Heartwood (38, 3, down)
# =================================================================================================
def build_700():
    """The Hart's Run: Sweeping 140x70 Elowen royal hunting downs bridleway running west from Verdance
    toward The Hoarwood. Features Twin Royal Hunting Towers, the Monumental White Hart Carved in Chalk
    with Secret Hart's Eye Trapdoor (S839), Canon Ch11 Juno Thane-Speech Rehearsal #1, and ALL 4 PBS trainers!"""
    W, H = 140, 70
    rng = random.Random(70001)
    kdict = {1: 'sh5_h6', 2: 'sh5_h6', 3: 'rw5_h6', 'default': 'sh5_h6'}
    m = K.RMap(W, H, TID_WILD, seed=70001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. 3-Tier Rolling Chalk-Downs Topography (5-Row Vertical Cliffs, Organic Asymmetry!) ---
    #   ht=3 (north chalk hillside): Hosts the Monumental White Hart Carved in Chalk (`x=56..82, y=8..23`)!
    #   ht=2 (central royal gallop line): Wide bridleway running West-East from `(0, 34)` to `(139, 34)`!
    #   ht=1 (southern meadow brook & chase/heartwood approaches): Connects SW `682` & SE `703`!
    m.ht[:] = 1
    m.ht[0:48, :] = 2
    m.ht[0:25, 16:124] = 3
    m.ht[0:21, 0:16] = 3
    m.ht[0:23, 124:140] = 3
    # Organic southern terrace stepping
    m.ht[45:48, 0:26] = 1
    m.ht[48:52, 92:140] = 2

    # 5-Row Downs Stairways
    m.stairs(42, 24, w=5, n=5, c='d')   # West Chalk-Hart Overlook Stair
    m.stairs(95, 24, w=5, n=5, c='d')   # East Chalk-Hart Overlook Stair
    m.stairs(15, 47, w=5, n=5, c='d')   # SW Royal Chase Stair (`ylip=47 -> lands y=52`)
    m.stairs(115, 51, w=5, n=5, c='d')  # SE Gossamer Heartwood Stair (`ylip=51 -> lands y=56`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Southern Hunting-Brook Tarn (Surfable `RJ Still water`, 0 walkable water!) ---
    water_mask = np.zeros((H, W), dtype=bool)
    water_mask[53:63, 44:78] = True
    water_mask[53:56, 44:50] = False
    water_mask[60:63, 72:78] = False
    water_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0

    # --- 3. Wide Gallop Bridleway, Chalk-Hart Hillside Carving & Southern Forest Tracks ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[32:37, 0:140] = True      # Main Royal Gallop Bridleway `(0, 34)` <-> `(139, 34)`!
    road_mask[29:33, 52:88] = True      # Central Grandstands & Hart Viewing Forecourt
    road_mask[24:34, 42:47] = True      # West Chalk-Ridge Approach
    road_mask[16:25, 42:56] = True      # West Hart Overlook Path
    road_mask[24:34, 95:100] = True     # East Chalk-Ridge Approach
    road_mask[16:25, 84:100] = True     # East Hart Overlook Path
    road_mask[19:24, 54:86] = True      # Walkable path across the Chalk Hart's lower shoulder & eye!
    road_mask[36:70, 14:20] = True      # SW Royal Chase Bridleway (`(16, 67)` spotless!)
    road_mask[36:70, 115:121] = True    # SE Gossamer Heartwood Track (`(118, 67)` spotless!)
    road_mask[56:61, 18:45] = True      # South Brook Meadow Trail West
    road_mask[56:61, 78:118] = True     # South Brook Meadow Trail East

    # CARVE THE ICONIC WHITE HART INTO THE CHALK HILLSIDE (`x=56..83, y=10..21` on `ht=3`!)
    # Sculpted stag silhouette (body, legs, stately neck, head & branching antlers in pale chalk flags!)
    chalk_hart = np.zeros((H, W), dtype=bool)
    # Body (horizontal oval-like stag torso)
    chalk_hart[14:19, 61:76] = True
    # Fore & hind legs
    chalk_hart[18:22, 62:64] = True
    chalk_hart[18:22, 66:68] = True
    chalk_hart[18:22, 72:74] = True
    chalk_hart[18:22, 75:77] = True
    # Proud neck & head facing West toward the Hoarwood!
    chalk_hart[11:15, 59:63] = True
    chalk_hart[10:13, 55:61] = True
    # Sweeping branching antlers!
    chalk_hart[8:11, 57:59] = True
    chalk_hart[7:9, 55:60] = True
    chalk_hart[8:11, 61:63] = True
    chalk_hart[7:9, 61:65] = True
    # Short raised tail
    chalk_hart[13:15, 76:79] = True

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    plaza_pair = (P1('lm_plaza0'), P1('lm_plaza1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if chalk_hart[y, x]:
                m.L[0, y, x] = plaza_pair[(x + y) % 2]
                m.L[1, y, x] = 0
            elif road_mask[y, x]:
                m.L[0, y, x] = grv_t if (m.ht[y, x] >= 3 or (52 <= x <= 88 and 29 <= y <= 36)) else drt_t
                m.L[1, y, x] = 0

    # Timber Footbridge crossing the Southern Hunting Brook (`x=44..78, y=57..59` -> connects West & East South Trails!)
    bridges = [
        P6A._paint_bridge_h(m, 43, 78, 57, 59, style='fw'),
    ]

    # --- 4. Wild Meadow Grass Glades (`[700]` Land Encounters: Sawsbuck, Breloom, Leavanny, Lurantis, Tsareena!) ---
    grass_rects = [
        (8, 38, 13, 44), (22, 38, 37, 45),
        (50, 39, 72, 46), (82, 38, 108, 45),
        (122, 38, 132, 46), (22, 10, 39, 21),
        (103, 10, 121, 21), (24, 52, 41, 64),
        (82, 52, 111, 64), (102, 29, 124, 31),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Twin Royal Hunting Towers, Chalk Arch, Hunt Pavilion & Dense 3-4 Row Canopy ---
    bldgs = []
    # TWIN ROYAL HUNTING TOWERS overlooking the gallop line (`gt_tower` 3x6)!
    P6A._stamp_into(m, W, H, 'gt_tower', 48, 28, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 89, 28, solid=True, top_rows=3, record_bldg=bldgs)
    # Ceremonial Chalk Arch (`pf_chalkarch` 7x5) straddling the bridleway & Huntsmen's Rest Pavilion (`sh_cot`)
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 127, 30, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_cot', 25, 29, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_hounds', 35, 30, solid=True, top_rows=2, record_bldg=bldgs)

    # Frosted western pines (`pf_g_tree2_ice` / `nt_pine_blue`) foreshadowing The Hoarwood on the west edge!
    for nm, px, py in (
        ('pf_g_tree2_ice', 5, 26), ('pf_g_tree2_ice', 6, 38),
        ('pf_lantern', 12, 31), ('pf_lantern', 12, 37),
        ('pf_lantern', 52, 31), ('pf_lantern', 86, 31),
        ('pf_lantern', 125, 31), ('pf_lantern', 125, 37),
        ('pf_stonebench', 66, 30), ('pf_stonebench', 72, 30),
        ('pf_hayrick', 22, 30), ('pf_wagon', 105, 37),
        ('pf_signpost', 132, 31),    # East Hart's Run Welcome Sign (base 132,32)
        ('pf_signpost', 10, 31),     # West Hoarwood Border Sign (base 10,32)
        ('pf_signpost', 13, 62),     # SW Royal Chase Sign (base 13,63)
        ('pf_signpost', 114, 62),    # SE Heartwood Sign (base 114,63)
        ('fw_brazier', 33, 35),      # Huntsman Rest Brazier (base 33,36)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense 3-4 Row Overlapping Forest Perimeter (transitions from green Elowen oaks in east -> frosted blue pines in west!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:8, :] = True
    canopy_mask[H - 6:H, :] = True
    canopy_mask[:, 0:9] = True
    canopy_mask[:, W - 9:W] = True
    canopy_mask[0:21, 0:19] = True
    canopy_mask[0:22, 123:140] = True
    canopy_mask[50:70, 0:12] = True
    canopy_mask[53:70, 123:140] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~chalk_hart) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[30:39, 0:14] = False
    canopy_mask[30:39, 124:140] = False
    canopy_mask[61:70, 12:22] = False
    canopy_mask[61:70, 113:123] = False
    west_can = canopy_mask.copy(); west_can[:, 45:] = False
    east_can = canopy_mask.copy(); east_can[:, :45] = False
    _fill_canopy(m, W, H, west_can, rng, trees=('nt_pine_blue', 'nt_pine_a', 'tr_oak', 'nt_olive'), step_x=2, step_y=2)
    _fill_canopy(m, W, H, east_can, rng, trees=('tr_oak', 'tr_oak2', 'nt_lime', 'nt_olive', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~chalk_hart) & (~canopy_mask) & (m.cls != 'w')
    open_mask[7:24, 53:82] = False   # Keep the Monumental White Chalk Hart completely unobstructed!
    open_mask[28:38, 22:42] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('tr_oak', 'nt_olive', 'nt_azalea0', 'nt_azalea1', 'nt_shrub0', 'nt_boulder', 'nt_pine_a'),
        count=165,
    )

    tex = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_stone_gl'), P1('nt_stone_gl2')]
    _dress_ground_natural(m, W, H, tex, rng, road_mask, prob=0.80,
                          exclude_rects=[(0, 31, 12, 38), (126, 31, 139, 38), (12, 62, 22, 69), (113, 62, 123, 69), (54, 7, 81, 22)])
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if road_mask[y, x] and not chalk_hart[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (31 <= y <= 38 and (x <= 10 or x >= 128)) and not (53 <= x <= 82 and 7 <= y <= 24):
                    if rng.random() < 0.22:
                        m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_tuft0'), P1('nt_stone_gl')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_WILD, (136, 34), rng)

    key_pads = [(136, 34), (139, 34), (3, 34), (0, 34), (16, 67), (16, 69), (118, 67), (118, 69), (58, 12), (58, 13)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [700 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps, Secret Hart's Eye Trapdoor (S839), Juno Rehearsal #1 & ALL 4 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'East Royal Gate to Verdance', [(139, y) for y in range(32, 37)], 280, 2, 46, 'right', se='Door exit')
    P6A._warp_strip(E, 'West Downs Exit to The Hoarwood', [(0, y) for y in range(32, 37)], 701, 77, 114, 'left', se='Door exit')
    P6A._warp_strip(E, 'SW Bridleway to The Royal Chase', [(x, 69) for x in range(14, 19)], 682, 42, 3, 'down', se='Door exit')
    P6A._warp_strip(E, 'SE Silk-Track to Gossamer Heartwood', [(x, 69) for x in range(116, 121)], 703, 38, 3, 'down', se='Door exit')

    # CANON SECRET: "The carved hart's eye is a trapdoor" (`WORLD.md`, `S839`!)
    eye_rb = (
        f'if $game_switches[{S_HART_EYE_700}]\n'
        '  pbMessage(_INTL("The bronze-ringed chalk trapdoor set in the giant white hart\'s eye sits cool and empty — an old poacher\'s bolt-hole from the first hunt."))\n'
        'else\n'
        '  pbMessage(_INTL("Wait — the dark stone set as the carved White Hart\'s EYE has a recessed iron latch! You heave open the chalk trapdoor!"))\n'
        '  pbMessage(_INTL("Hidden inside the dry royal bolt-hole rest a worn Muscle Band and an ancient Rare Bone!"))\n'
        '  pbReceiveItem(:MUSCLEBAND)\n'
        '  pbReceiveItem(:RAREBONE)\n'
        f'  $game_switches[{S_HART_EYE_700}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': "Carved Hart's Eye Trapdoor (Secret)", 'at': [58, 11],
              'pages': [{'trigger': 'action', 'commands': [{'script': eye_rb}]}]})

    # CANON CH11 COMEDY BEAT #1: JUNO'S THANE-SPEECH REHEARSAL (`story/30_SCRIPT_CH11.md`!)
    E.append(P6A._npc('Juno (Thane Speech Rehearsal 1)', [69, 32], 'JUNO', 'down', [
        '\\pf[JUNO,happy]Juno: Right! You\'re the Thane. Be the Thane. Look kingly!',
        '\\pf[JUNO,neutral]Juno: "Your Majesty. The Greenward bloc proposes that no Plate should be drawn past the point where its land can—"',
        '\\pf[JUNO,neutral]Juno: Wait — do you think "drawn" sounds rude? It sounds rude. "Tapped"? "Milked"?',
        '\\pf[JUNO,sad]Juno: ...Your Pokémon just sat down. That\'s what the Thane will do as well, isn\'t it.',
    ]))

    # Huntsman Rest Medic & Deer Herd Followers
    E.append(P6A._medic_npc(
        'Royal Hunt-Keeper', [32, 36], 'NPC 06', 'down',
        'Hunt-Keeper: Nobody\'s supposed to gallop on the Hart\'s Run except the Queen — and everybody does! Rest your team by the brazier before the Hoarwood chill hits.',
        'Hunt-Keeper: Fresh as a spring hart! Mind the white stag rumours up in Snowbriar.',
    ))
    E.append(P6A._follower('Downs Stantler', [75, 31], 'STANTLER', 'left',
                           'A regal Stantler gazes up at the giant white hart carved into the chalk hillside!'))
    E.append(P6A._follower('Downs Sawsbuck', [64, 31], 'SAWSBUCK', 'right',
                           'Sawsbuck shakes frost-tipped leaves from its autumn antlers and trots alongside the bridleway.'))

    # ALL 4 VERIFIED PBS TRAINERS FOR MAP 700 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Tamer Wystan', [107, 34], 'trainer_TAMER', 'down', 'TAMER', 'Wystan',
        'Wystan: White stag\'s been seen up in the Hoarwood. Crown says it\'s the Queen\'s; trappers say it\'s nobody\'s. Care to settle ours?',
        'Wystan: Stag says nothing. Most sensible position, I\'ve always thought.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Ace Trainer Gerent', [81, 35], 'trainer_COOLTRAINER_M', 'up', 'COOLTRAINER_M', 'Gerent',
        'Gerent: Crown huntsman on patrol! Nobody gallops the Hart\'s Run without answering my challenge!',
        'Gerent: Crown huntsman. The bloom\'s taken my trails and you\'ve taken the rest.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Hiker Oswin', [53, 58], 'trainer_HIKER', 'right', 'HIKER', 'Oswin',
        'Oswin: Took the lower brook path to stretch my legs, and the meadow\'s knee-high already! Battle me!',
        'Oswin: The wood\'s growing faster than I can walk it.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Hiker Leofric', [16, 35], 'trainer_HIKER', 'right', 'HIKER', 'Leofric',
        'Leofric: Headed west into the Hoarwood, kid? Let\'s see if your team\'s tough enough for Isenmar\'s frost!',
        'Leofric: North\'s the Hoarwood. Bring a coat. Bring two.',
        field='MEADOW', sight=4,
    ))

    # Collectibles & Canonical Signs
    E.append(P6A._item_ball([45, 20], 'EXPERTBELT', 'Item 700 ExpertBelt'))
    E.append(P6A._item_ball([97, 20], 'QUICKCLAW', 'Item 700 QuickClaw'))
    E.append(P6A._item_ball([96, 61], 'MAXPOTION', 'Item 700 MaxPotion'))
    E.append(P6A._hidden_item([72, 17], 'BIGPEARL', 'Hidden 700 BigPearl'))
    E.append(P6A._sign("Hart's Run East Sign", [132, 32],
                       'THE HART\'S RUN — West to The Hoarwood and Isenmar. The Crown\'s deer have the right of way.'))
    E.append(P6A._sign('Hoarwood Border Sign', [10, 32],
                       '← THE HOARWOOD (Elowen / Isenmar Borderland A2) — Snowbriar Lodge & Frostfang Pass ahead. Bring a coat!'))
    E.append(P6A._sign('SW Chase Turning Sign', [13, 63],
                       '↓ THE ROYAL CHASE — Queen Maelis\'s Hunting Reserve.'))
    E.append(P6A._sign('SE Heartwood Turning Sign', [114, 63],
                       '↓ GOSSAMER HEARTWOOD — Ancient Silkwood Clearing.'))

    P6A._seal_cells(Lr, TID_WILD, [(132, 32), (10, 32), (13, 63), (114, 63), (33, 36), (58, 11)])
    _verify_no_walkable_water(Lr, TID_WILD, "700 The Hart's Run", bridges=bridges)
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(136, 34), label="700 The Hart's Run",
        check_rubric=True, outdoor=True,
        must_be_clear=[(136, 34), (139, 34), (3, 34), (0, 34), (16, 67), (16, 69), (118, 67), (118, 69), (58, 12)],
    )

    spec = {
        'id': 700,
        'name': "The Hart's Run",
        'parent': 280,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [2, 2, 4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_700,
            'BattleBack': 'field',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(700, Lr, spec, '700_the_harts_run.yaml',
                    "# GENERATED by mapgen/layouts/batch6h_meridian_hart_hoarwood.py (Batch 6H): 700 The Hart's Run (140x70, TS 53, :MEADOW, Chalk Hart + Juno).\n")
    return Lr


# =================================================================================================
# 3. MAP 701 — THE HOARWOOD (80x130, TS 52 PF Rejuv Snow, Borderland Elowen/Isenmar Forest, :SNOWY_MOUNTAIN)
#    LIVE WARPS:
#      - SE Trail            (79, 112..116) <-> 700 The Hart's Run (3, 34, right)
#      - West Snowbriar Road (0, 60..64)    <-> 710 Snowbriar (73, 30, left)
#      - North Alpine Gorge  (38..42, 0)    <-> 704 Frostfang Pass 1F (32, 61, up)
#      - Guarded SW Track    (22..26, 129)  ->  592 The Icecutters' Haul (68, 52, up)
# =================================================================================================
def build_701():
    """The Hoarwood: Deep 80x130 frosted borderland conifer forest climbing from The Hart's Run (700)
    past Snowbriar (710) up to Frostfang Pass (704). Features the Frost-Giant Pine (`pf_g_elder_ice`)
    hiding Canon `ABOMASITE` (badges >= 13), Royal Hunting Lodges & Secret Warm-Room Lodge (S840),
    Canon `IS_WHITE_STAG` Sighting Clearing (`Followers/SAWSBUCK_3`, S841->S842), Juno First Snow beat,
    and ALL 3 verified PBS trainers (Stig, Frida, Halvar)!"""
    W, H = 80, 130
    rng = random.Random(70101)
    m = RT._snowmap(W, H, 701, kit='shs4_h6')

    # --- 1. Sculpted 3-Tier Winter Forest Terraces (4-Row Frosted Snow Cliffs, Organic Asymmetry!) ---
    #   ht=3 (y=0..38):   Northern Frost-Giant Pine Terrace & Frostfang Pass Gorge Approach (`(40, 3)`)!
    #   ht=2 (y=39..84):  Central Snowbriar Lodge Road (`(3, 62)` <-> `710`), White Stag Glade & Warm Lodge!
    #   ht=1 (y=85..129): Southern Frozen Bride-Briar Woods (`(77, 114)` <-> `700` & SW Sawyer's Cross Track)!
    m.ht[:] = 1
    m.ht[0:85, :] = 2
    m.ht[0:39, :] = 3
    # Asymmetric terrace ledges (prevents flat horizontal stripes!)
    m.ht[39:42, 0:28] = 3
    m.ht[36:39, 54:80] = 2
    m.ht[85:88, 48:80] = 2
    m.ht[82:85, 0:24] = 1

    # 4-Row Frosted Snow Stairways (staggered asymmetrically!)
    m.stairs(36, 38, w=5, n=4, c='d')   # North Frost-Giant Pine Stair (`ylip=38 -> lands y=42`)
    m.stairs(60, 35, w=4, n=4, c='d')   # East Pine-Ridge Stair (`ylip=35 -> lands y=39`)
    m.stairs(27, 84, w=5, n=4, c='d')   # West Hoarwood Ascent Stair (`ylip=84 -> lands y=88`)
    m.stairs(54, 87, w=5, n=4, c='d')   # East Hart-Road Ascent Stair (`ylip=87 -> lands y=91`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Glacial Melt-Brooks (`Still water snow` Surfable/Fishable, 0 walkable water!) ---
    water_mask = np.zeros((H, W), dtype=bool)
    water_mask[50:57, 18:45] = True     # Mid-West Frosted Brook (crossed by Timber Sled-Bridge!)
    water_mask[96:104, 34:62] = True    # South Hoarwood Ice-Stream (crossed by Timber Sled-Bridge!)
    water_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, water_mask, 'Still water snow', 'reborn', cls_char='w')
    m.ht[water_mask] = 0

    # --- 3. Winding Packed-Snow Sled-Road & Lodge Clearings ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:40, 36:43] = True       # North Alpine Gorge -> `704 Frostfang Pass` (`(40, 3)` spotless!)
    road_mask[14:27, 42:66] = True      # NE Frost-Giant Pine Clearing (`ABOMASITE`!)
    road_mask[24:36, 58:65] = True      # East Pine-Ridge Descent
    road_mask[14:26, 15:37] = True      # NW White Stag Dawn Glade (`IS_WHITE_STAG`!)
    road_mask[41:66, 35:42] = True      # Central Hoarwood Spine
    road_mask[60:65, 0:58] = True       # West Waystation Road to `710 Snowbriar` (`(3, 62)` spotless!)
    road_mask[46:63, 52:66] = True      # East Royal Hunting Lodge Courtyard (Warm-Room Secret `S840`!)
    road_mask[64:86, 26:33] = True      # West Sled-Road Spine
    road_mask[64:89, 53:60] = True      # East Sled-Road Spine
    road_mask[88:118, 22:32] = True     # SW Sawyer's Cross Approach (`(24, 129)`!)
    road_mask[116:130, 22:28] = True
    road_mask[90:117, 53:60] = True     # SE Hart's Run Approach
    road_mask[111:117, 25:80] = True    # South East-West Link (`(77, 114)` <-> `700` spotless!)

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = drt_t if (m.ht[y, x] == 1 and y >= 106) else pck_t
                m.L[1, y, x] = 0

    # Twin Timber Sled-Bridges spanning the Glacial Melt-Brooks!
    bridges = [
        P6A._paint_bridge_v(m, 36, 40, 49, 57, style='fw'),
        P6A._paint_bridge_v(m, 54, 58, 95, 104, style='fw'),
    ]

    # --- 4. Wild Snowy Tall-Grass Glades (`[701]` Land Encounters: Snover, Swinub, Snorunt, Cubchoo, Sneasel, Vulpix_1!) ---
    grass_rects = [
        (14, 10, 29, 14), (13, 28, 32, 35),
        (13, 45, 29, 49), (12, 68, 24, 79),
        (36, 69, 49, 80), (62, 69, 71, 80),
        (34, 90, 49, 95), (12, 92, 20, 107),
        (63, 94, 72, 108), (35, 118, 63, 123),
    ]
    _snow_t = K.SNOW_TALL[0] if isinstance(K.SNOW_TALL, (list, tuple)) else K.SNOW_TALL
    _paint_grass_patches(m, grass_rects, tile=_snow_t)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Frost-Giant Pine (12x12!), Royal Hunting Lodges, Frozen Hedges & Winter Canopy ---
    bldgs = []
    # HERO LANDMARK 1: THE FROST-GIANT PINE (`pf_g_elder_ice` 12x12 at `(50, 9)`!) — Hidden `ABOMASITE` at its roots!
    P6A._stamp_into(m, W, H, 'pf_g_elder_ice', 50, 9, solid=True, top_rows=9)
    # HERO LANDMARK 2: Royal Winter Hunting Lodge ("The Lodge with One Room That Is Still Warm", `kf_aframe2` 8x8 at `(55, 45)`!)
    P6A._stamp_into(m, W, H, 'kf_aframe2', 55, 45, solid=True, top_rows=3, record_bldg=bldgs)
    # Secondary Ruined Winter Lodge (`wb_long` 9x6 at `(38, 104)`)
    P6A._stamp_into(m, W, H, 'wb_long', 38, 104, solid=True, top_rows=2, record_bldg=bldgs)
    # Ancient Ice-Crowned Border Pines framing the White Stag Dawn Glade!
    P6A._stamp_into(m, W, H, 'pf_g_tree4_ice', 14, 15, solid=True, top_rows=5)
    P6A._stamp_into(m, W, H, 'pf_g_tree4_ice', 26, 15, solid=True, top_rows=5)

    # Sleds, Woodpiles, Burning Hearth Braziers, Frozen Bride-Briar Lanterns & Signs!
    for nm, px, py in (
        ('fw_brazier', 54, 52),       # Warm-Room Lodge Outdoor Hearth Brazier (base 54,53!)
        ('fw_brazier', 42, 64),       # Snowbriar Crossroad Brazier (base 42,65!)
        ('fw_wood', 64, 51), ('fw_sled', 64, 53),
        ('fw_wood', 48, 108), ('fw_sled', 34, 108),
        ('fw_ban_e', 35, 6), ('fw_ban_i', 43, 6),
        ('fw_ban_e', 72, 111), ('fw_ban_i', 72, 117),
        ('fw_ban_i', 6, 59), ('fw_ban_e', 6, 65),
        ('pf_lantern', 35, 43), ('pf_lantern', 42, 43),
        ('pf_lantern', 35, 58), ('pf_lantern', 42, 58),
        ('pf_lantern', 52, 91), ('pf_lantern', 60, 91),
        ('pf_signpost', 71, 112),     # SE Hoarwood Entry Sign (base 71,113!)
        ('pf_signpost', 8, 60),       # West Snowbriar Sign (base 8,61!)
        ('pf_signpost', 35, 8),       # North Frostfang Pass Sign (base 35,9!)
        ('pf_signpost', 21, 123),     # SW Sawyer's Cross Sign (base 21,124!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:10, :] = True
    canopy_mask[H - 10:H, :] = True
    canopy_mask[:, 0:14] = True
    canopy_mask[:, W - 14:W] = True
    canopy_mask[44:58, 0:18] = True
    canopy_mask[24:41, 64:80] = True
    canopy_mask[68:84, 34:51] = True
    canopy_mask[88:96, 33:52] = True
    canopy_mask[103:111, 29:37] = True
    canopy_mask[118:126, 30:55] = True
    canopy_mask[45:57, 45:52] = True
    canopy_mask[28:37, 13:33] = True
    canopy_mask[67:82, 62:73] = True
    canopy_mask[91:109, 10:21] = True
    canopy_mask[93:109, 62:74] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:12, 34:45] = False
    canopy_mask[58:67, 0:15] = False
    canopy_mask[109:119, 67:80] = False
    canopy_mask[119:130, 20:30] = False
    canopy_mask[9:26, 48:67] = False
    canopy_mask[14:27, 14:36] = False
    canopy_mask[44:56, 51:68] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[9:26, 48:67] = False
    open_mask[14:27, 14:36] = False
    open_mask[44:56, 51:68] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice', 'fw_stone'),
        count=170,
    )

    # Purely transparent winter frost, ice-crack, sled-track & snow-drift decals (ZERO opaque white blocks!)
    snow_tex = [P1('fw_drift0'), P1('fw_drift1'), P1('fw_drift2'),
                P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'),
                P1('fw_crack0'), P1('fw_crack1'), P1('fw_tracks0'), P1('fw_tracks1')]
    _dress_ground_natural(m, W, H, snow_tex, rng, road_mask, prob=0.92,
                          exclude_rects=[(70, 110, 79, 118), (0, 58, 10, 66), (35, 0, 45, 9), (20, 122, 28, 129)])
    track_tex = [P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'), P1('fw_tracks0'), P1('fw_tracks1'), P1('fw_crack0')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w' or m.L[1, y, x] != 0:
                continue
            if road_mask[y, x] and m.L[2, y, x] == 0:
                if rng.random() < 0.62:
                    m.L[1, y, x] = rng.choice(track_tex)
            elif m.L[2, y, x] != 0 and rng.random() < 0.55:
                m.L[1, y, x] = rng.choice((P1('wr_frost0'), P1('wr_frost1'), P1('fw_drift0')))

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_SNOW, (77, 114), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [(77, 114), (79, 114), (3, 62), (0, 62), (40, 3), (40, 0), (24, 127), (24, 129), (56, 22), (59, 53), (23, 22)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SNOW,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [701 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps, ABOMASITE, Warm-Room Lodge (S840), White Stag (S841->S842), Juno & 3 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, "SE Trail to The Hart's Run", [(79, y) for y in range(112, 117)], 700, 3, 34, 'right', se='Door exit')
    P6A._warp_strip(E, 'West Road to Snowbriar', [(0, y) for y in range(60, 65)], 710, 73, 30, 'left', se='Door exit')
    P6A._warp_strip(E, 'North Gorge to Frostfang Pass', [(x, 0) for x in range(38, 43)], 704, 32, 61, 'up', se='Door enter')
    P6A._warp_strip(
        E, "SW Track to Sawyer's Cross (Icecutters' Haul)", [(x, 129) for x in range(22, 27)],
        592, 68, 52, 'down', se='Door exit',
        blocked="Sawyer's Cross Gate: Timber-haul barricades hold the lower southern track toward the Icecutters' Haul.",
    )

    # CANON HIDDEN MEGA STONE: ABOMASITE (`design/TRIAL_EVENTS.yaml` — under the frost-giant pine, badges >= 13!)
    E.append(_mega_stone_event(
        'Mega Stone: ABOMASITE', [56, 22], 'ABOMASITE', badge_req=13, hidden=True,
        msg_locked='Buried beneath the snow-heavy roots of the Frost-Giant Pine glints a glacier-green Mega Stone... (Requires 13 Warden Seals.)',
    ))

    # CANON SECRET: "A lodge with one room that is still warm" (`WORLD.md`, `S840` + free hearth heal!)
    lodge_rb = (
        f'if $game_switches[{S_WARM_LODGE_701}]\n'
        '  pbMessage(_INTL("Behind the frost-caked shutters of the old royal hunting lodge, one hearth-room still glows amber-warm with fresh birch embers. Rest your team by the fire?"))\n'
        '  if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '    pbSEPlay("Heal party", 80, 100)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("Your Pokémon feel completely thawed and rested!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Though the rest of the royal hunting lodge is drifted shut with snow, the east door opens onto ONE room whose hearth still burns bright and warm!"))\n'
        '  pbMessage(_INTL("Beside a steaming kettle on the mantel sit a Never-Melt Ice and an Icy Rock — left for storm-bound travellers."))\n'
        '  pbReceiveItem(:NEVERMELTICE)\n'
        '  pbReceiveItem(:ICYROCK)\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        f'  $game_switches[{S_WARM_LODGE_701}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Warm-Room Royal Hunting Lodge (Secret)', 'at': [59, 52],
              'pages': [{'trigger': 'action', 'commands': [{'script': lodge_rb}]}]})

    # CANON QUEST: "THE WHITE STAG" (`IS_WHITE_STAG` — winter-coat Sawsbuck in the NW Hoarwood dawn glade!)
    stag_rb = (
        f'if $game_switches[{S_STAG_DONE_701}]\n'
        '  pbMessage(_INTL("Deep hoofprints lead out of the frosted pine glade into the high Hoarwood drifts. The White Stag runs free."))\n'
        'else\n'
        '  pbMessage(_INTL("Standing motionless in a shaft of pale dawn light stands THE WHITE STAG — a snow-antlered winter Sawsbuck watching you with calm, ancient eyes!"))\n'
        '  pbMessage(_INTL("Elowen law claims it for Queen Maelis\'s lodge; the Isenmar trappers\' children in Snowbriar only wanted to see it once."))\n'
        '  cmd = pbMessage(_INTL("How will you answer the White Stag?"), [_INTL("Challenge & try to catch it"), _INTL("Report its sighting to Snowbriar Lodge"), _INTL("Let the trappers\' children glimpse it & let it go")], 3)\n'
        '  if cmd == 0\n'
        '    setBattleRule("field", :SNOWY_MOUNTAIN) if defined?(setBattleRule)\n'
        '    stag_lost = !WildBattle.start(:SAWSBUCK, 48)\n'
        '    if !stag_lost\n'
        '    pbMessage(_INTL("Whether caught or released, the Hoarwood grows quiet in respect. You found a gleaming Ice Stone in the snow where it stood!"))\n'
        '    pbReceiveItem(:ICESTONE)\n'
        '    end\n'
        '  elsif cmd == 1\n'
        '    pbMessage(_INTL("You mark the sighting cleanly for the Snowbriar Lodge-Keeper. A royal huntsman\'s pouch ($4000 worth of silver) awaits your name!"))\n'
        '    $player.money += 4000 if $player\n'
        '    pbReceiveItem(:BIGPEARL)\n'
        '  else\n'
        '    pbMessage(_INTL("You lower your Poké Ball and step quietly aside. Two muffled children peek from the spruce-line, gasp in wonder, and the White Stag bows its pale antlers before vanishing into the mist!"))\n'
        '    $player.money += 4000 if $player\n'
        '    pbReceiveItem(:SOOTHEBELL)\n'
        '  end\n'
        f'  $game_switches[{S_STAG_DONE_701}] = true if !stag_lost\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The White Stag (IS_WHITE_STAG)', 'at': [23, 21],
        'pages': [
            {'graphic': {'sprite': 'Followers/SAWSBUCK_3', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': stag_rb}]},
            {'cond': {'switch': S_STAG_DONE_701}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # CANON CH11 BEAT: "THE FIRST SNOW" — JUNO (`story/30_SCRIPT_CH11.md`!)
    E.append(P6A._npc('Juno (First Snow)', [69, 114], 'JUNO', 'left', [
        '\\pf[JUNO,happy]Juno: Oh! Oh, it\'s— I\'ve never— Verdance doesn\'t ever get snow like this!',
        '\\pf[JUNO,neutral]Juno: Wait— it\'s COLD. Why didn\'t anyone tell me it was this cold? ...Okay, you told me twice. I know.',
        '\\pf[JUNO,happy]Juno: Let\'s stop in Snowbriar west along the main sled-road before we climb Frostfang Pass!',
    ]))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 701 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Camper Stig', [56, 80], 'trainer_CAMPER', 'down', 'CAMPER', 'Stig',
        'Stig: Trapper\'s territory north of the Hart\'s Run! Let\'s see if you know Hoarwood rules!',
        'Stig: Trapper\'s law: what you can\'t catch, you salute.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Picnicker Frida', [30, 74], 'trainer_PICNICKER', 'right', 'PICNICKER', 'Frida',
        'Frida: Tried to boil rosehip tea out in the Hoarwood drifts — it froze solid! Warm us up with a battle!',
        'Frida: The tea froze in the cup. Then you happened.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Ranger Halvar', [39, 31], 'trainer_POKEMONRANGER_M', 'down', 'POKEMONRANGER_M', 'Halvar',
        'Halvar: Frostfang Pass climbs straight north from here, and the Thane\'s watch is tight! Show me you\'re ready for the altitude!',
        'Halvar: The white stag\'s nobody\'s. Same as this win isn\'t mine.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))

    # Followers, Collectibles & Road Signs
    E.append(P6A._follower('Hoarwood Abomasnow', [51, 22], 'ABOMASNOW', 'down',
                           'A towering Abomasnow stands silent sentry beside the ancient Frost-Giant Pine!'))
    E.append(P6A._follower('Lodge Beartic', [62, 53], 'BEARTIC', 'left',
                           'Beartic snoozes near the warm hunting lodge woodpile, steam curling from its frozen breath.'))
    E.append(P6A._item_ball([65, 19], 'ICESTONE', 'Item 701 IceStone'))
    E.append(P6A._item_ball([17, 46], 'FULLRESTORE', 'Item 701 FullRestore'))
    E.append(P6A._item_ball([41, 93], 'SNOWBALL', 'Item 701 Snowball'))
    E.append(P6A._hidden_item([46, 75], 'RARECANDY', 'Hidden 701 RareCandy'))
    E.append(P6A._sign('Hoarwood SE Sign', [71, 113],
                       'THE HOARWOOD — Borderland A2 (Elowen / Isenmar). ← Snowbriar Lodge · ↑ Frostfang Pass · → The Hart\'s Run.'))
    E.append(P6A._sign('Snowbriar Turning Sign', [8, 61],
                       '← SNOWBRIAR — Royal Alpine Hearth-Lodge Waystation & Pokémon Center.'))
    E.append(P6A._sign('Frostfang Pass Approach Sign', [35, 9],
                       '↑ FROSTFANG PASS (1F / 2F) — Mountain Pass over the Spine to Rimeholt.'))
    E.append(P6A._sign("Sawyer's Cross Track Sign", [21, 124],
                       '↓ SAWYER\'S CROSS (The Icecutters\' Haul) — Timber-haul road south.'))

    P6A._seal_cells(Lr, TID_SNOW, [(71, 113), (8, 61), (35, 9), (21, 124), (54, 53), (42, 65), (59, 52)])
    _verify_no_walkable_water(Lr, TID_SNOW, '701 The Hoarwood', bridges=bridges)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(77, 114), label='701 The Hoarwood',
        check_rubric=True, outdoor=True,
        must_be_clear=[(77, 114), (79, 114), (3, 62), (0, 62), (40, 3), (40, 0), (24, 127), (56, 22), (59, 53), (23, 22)],
    )

    spec = {
        'id': 701,
        'name': 'The Hoarwood',
        'parent': 710,
        'bgm': 'Route 1',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar'},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-8, -2, 14, 4],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 1, 'zoom': 195, 'sx': -1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_701,
            'BattleBack': 'snow',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(701, Lr, spec, '701_the_hoarwood.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_meridian_hart_hoarwood.py (Batch 6H): 701 The Hoarwood (80x130, TS 52, :SNOWY_MOUNTAIN, ABOMASITE + White Stag).\n')
    return Lr


def build_all():
    print('=== Building Batch 6H Part B: Meridian Black Site, Hart\'s Run & Hoarwood (699, 700, 701) ===')
    verify_black_site_puzzle_bfs()
    out = {}
    out[699] = build_699()
    out[700] = build_700()
    out[701] = build_701()
    print('=== Part B COMPLETE (3/3 Meridian, Hart\'s Run & Hoarwood maps + BFS Proof verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
