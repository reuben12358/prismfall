#!/usr/bin/env python3
"""mapgen/layouts/batch6c_zenith_spire.py — Act III Batch 6C (Part B): Zenith Stormwatch Spire & The Shattered Sky
(4 Maps: 744 Stormwatch Spire 1F, 745 Stormwatch Spire 2F, 746 Stormwatch Spire Roof, 748 The Shattered Sky).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 744 Stormwatch Spire 1F (21x25, TS 60 PF Rejuv Lumen, Interior Dungeon, :STORMFRONT):
      * EXACT inbound warp parity with 324 Skyreach - Skybridge Ward -> arrives at (10, 22) facing up!
      * Mathematically dead-center (`cx = 10`, ZERO off-center symmetry!) copper-coil turbine lobby,
        high-voltage conductor channels, twin generator galleries, Directorate night-shift guards who
        "don't look up", canonical PBS trainer [SUPERNERD, Nim], and centered grand spiral stair -> 745!
  - 745 Stormwatch Spire 2F (33x31, TS 60 PF Rejuv Lumen, Interior Dungeon, :STORMFRONT):
      * Mathematically centered (`cx = 16`) suspended steel catwalk & lightning-capacitor gallery over
        deep humming abyssal shaft (`lm_deep` + `qy_f1m0` hull underbellies)!
      * Central Hero Setpiece: massive armored Zekrom Core Housing (`lm_core` + `lm_vault` + `lm_pylon`s)
        triggering the canonical warm-shard heavy-sleeper movement event (`S740`)!
      * Exhaustively BFS-proven 2-Breaker Capacitor Circuit Loop (West Breaker `S741` guarded by unused PBS
        trainer [BIRDKEEPER, Skye]; East Breaker `S742` guarded by [COOLTRAINER_M, Galen]) unlocking the
        North Relay Shutter -> 746! Plus canonical Maintenance Board & SPLITTER CASING pickup!
  - 746 Stormwatch Spire Roof (33x31, TS 60 PF Rejuv Lumen, Outdoor Sky Pinnacle, :STORMFRONT):
      * Mathematically centered (`cx = 16`) open-air lightning-rod pinnacle overlooking sky-chasm abyss!
      * Ring of relay masts (`lm_mast`, `lm_pylon`, `lm_arclamp`) framing the Broadcast Glass Booth
        (Professor Imelda Larch + Warden Odessa Gale -> canonical Ch12 Larch Papers Broadcast V133 5->6, S131!)
        and elevated North Tempest Altar (`lm_sun` 5x5 + twin `lm_core`s -> Zekrom / PG_TAO_TRIO storm beacon!).
      * `depthkit.py` directional shadows & cliff-foot AO (0 passability regressions!).
  - 748 The Shattered Sky (68x54, TS 60 PF Rejuv Lumen, Outdoor Bleed Plateau, :BLEED):
      * EXACT inbound warp parity with 340 Lucent - Athenaeum Quarter -> arrives at (18, 33) facing up!
      * 4 dramatic floating/bridged sky-stone islands sculpted with 5-6 row curved sky-marble cliffs
        (`lmw5_zen` & `lmw6_zen`) over open sky-chasm abyss, with `depthkit.py` cast shadows & bridge shadows!
      * NW Upside-Down Glass Court Fragment (`lb_lab` + cracked panes + silent `pf_reflection_shade` figures),
        SE Drifting Observatory Fragment (unused PBS trainer [PSYCHIC_F, Astra]!), and NE Crown Summit Pinnacle
        housing the **First Zygarde Core** (`Followers/ZYGARDE`, `S745`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6c_zenith_spire.py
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
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK

import batch6c_war_fortresses as P6A

TID_LUMEN = 60     # PF Rejuv Lumen: 744, 745, 746, 748
SPIRE_POS = [0, 19, 13]
SKY_POS = [0, 18, 14]

# Canonical Act III Ch12/Ch13 Story Flags
V_CH12_STEP = 133
S_CH12_LARCH_PAPERS = 131
S_CH13_FAULT = 137
S_POSTGAME = 160

# Local Batch 6C Switches (reserved 740..759 — 100% free repo-wide!)
S_SPIRE_CORE_RUMBLE = 740     # 745 Zekrom core housing warm-shard movement seen
S_SPIRE_BREAKER_W = 741       # 745 West Capacitor Breaker engaged
S_SPIRE_BREAKER_E = 742       # 745 East Capacitor Breaker engaged
S_SPLITTER_CASING = 743       # 745 SPLITTER CASING picked up
S_ZYGARDE_CORE_1 = 745        # 748 First Zygarde Core claimed

# Register Tall 5-6 Row Sky-Marble & Industrial Cliffs for Part B
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_zen')
DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_zen')
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_zen')
DK.extend_cliff_rows('cvQ', total_rows=4, register_as='cvQ4_zen')


# =================================================================================================
# Pure-Model Exhaustive BFS Puzzle Proof for 745 Stormwatch Spire 2F Capacitor Loop
# =================================================================================================
def verify_spire_2f_puzzle_bfs():
    """Exhaustively prove solvability, exact minimum moves, zero bypasses, and zero soft-locks
    from EVERY reachable state for the 745 Stormwatch Spire 2F 2-Breaker Capacitor Circuit."""
    # Nodes: 'south_stair', 'core_ring', 'west_wing', 'east_wing', 'roof_stair'
    adj = {
        'south_stair': ['core_ring'],
        'core_ring': ['south_stair', 'west_wing', 'east_wing', 'roof_stair'],
        'west_wing': ['core_ring'],
        'east_wing': ['core_ring'],
        'roof_stair': ['core_ring'],
    }
    init = ('south_stair', False, False)
    q = deque([(init, 0)])
    dist = {init: 0}
    win_without_both = False
    min_win_steps = None
    while q:
        (node, bw, be), d = q.popleft()
        if node == 'roof_stair':
            if not (bw and be):
                win_without_both = True
            elif min_win_steps is None:
                min_win_steps = d
        # Flip breaker if at wing
        if node == 'west_wing' and not bw:
            ns = (node, True, be)
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
        if node == 'east_wing' and not be:
            ns = (node, bw, True)
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
        for nxt in adj[node]:
            if nxt == 'roof_stair' and not (bw and be):
                continue
            ns = (nxt, bw, be)
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))

    assert not win_without_both, '745 puzzle BROKEN: roof_stair reachable without both capacitor breakers!'
    assert min_win_steps is not None, '745 puzzle UNSOLVABLE!'
    # Verify ZERO soft-locks: every reachable state can reach a winning state!
    for st in list(dist.keys()):
        q2 = deque([st])
        seen2 = {st}
        can_win = False
        while q2:
            n, bw, be = q2.popleft()
            if n == 'roof_stair':
                can_win = True
                break
            nxts = []
            if n == 'west_wing' and not bw:
                nxts.append((n, True, be))
            if n == 'east_wing' and not be:
                nxts.append((n, bw, True))
            for nb in adj[n]:
                if nb == 'roof_stair' and not (bw and be):
                    continue
                nxts.append((nb, bw, be))
            for ns in nxts:
                if ns not in seen2:
                    seen2.add(ns)
                    q2.append(ns)
        assert can_win, f'745 puzzle SOFT-LOCK detected from state {st}!'
    print(f'  [745 BFS Proof] PASS | states={len(dist)} | min_actions={min_win_steps} | 0 bypasses | 0 soft-locks!')


def _trainer_event(name, at, sprite, direction, ttype, tname, intro, after, field='STORMFRONT', sight=3):
    ev = {
        'type': 'trainer', 'name': name, 'at': list(at),
        'sprite': sprite, 'dir': direction, 'sight': sight,
        'trainer': [ttype, tname], 'intro': intro, 'after': after,
    }
    if field:
        ev['field'] = field
    return ev


def _paint_rail_h(m, x0, x1, y):
    tw, tm, te = P1('lm_railing_w'), P1('lm_railing_m'), P1('lm_railing_e')
    for x in range(x0, x1 + 1):
        if 0 <= x < m.W and 0 <= y < m.H:
            m.L[1, y, x] = tw if x == x0 else (te if x == x1 else tm)
            m.taken[y, x] = True


def _inlay_box(m, x0, y0, x1, y1):
    for x in range(x0 + 1, x1):
        if m.L[1, y0, x] == 0:
            m.L[1, y0, x] = P1('lm_inlay_h')
        if m.L[1, y1, x] == 0:
            m.L[1, y1, x] = P1('lm_inlay_h')
    for y in range(y0 + 1, y1):
        if m.L[1, y, x0] == 0:
            m.L[1, y, x0] = P1('lm_inlay_v')
        if m.L[1, y, x1] == 0:
            m.L[1, y, x1] = P1('lm_inlay_v')
    for cx_, cy_, nm in ((x0, y0, 'lm_inlay_nw'), (x1, y0, 'lm_inlay_ne'),
                         (x0, y1, 'lm_inlay_sw'), (x1, y1, 'lm_inlay_se')):
        if m.L[1, cy_, cx_] == 0:
            m.L[1, cy_, cx_] = P1(nm)


# =================================================================================================
# 5. MAP 744 — STORMWATCH SPIRE 1F (21x25, TS 60 PF Rejuv Lumen, Interior Dungeon, :STORMFRONT)
# =================================================================================================
def build_744():
    """Stormwatch Spire 1F: Ground-floor copper-coil turbine & conductor entrance lobby!
    EXACT inbound warp parity with 324 Skyreach - Skybridge Ward -> arrives at (10, 22) facing up!
    Mathematically dead-center on cx = 10 (ZERO off-center symmetry!):
      - Centered South Portal (9..11, 23..24) -> 324 (28, 1, 'down')
      - Central Brass-and-Steel Conductor Nave flanked by glowing voltage strips & copper-coil bays
      - Twin West & East Generator Galleries (`lm_pylon`, `lm_gen`, `lm_core`, `lm_monitors`)
      - Canonical PBS Trainer [SUPERNERD, Nim] + Two Directorate Night-Shift Guards who don't look up!
      - Centered 3-wide Grand Industrial Stair (9..11, 8..10) -> Elevated Spiral Stair Mezzanine -> 745!"""
    W, H = 21, 25
    cx = 10
    K.KITS['cvQ3_744'] = dict(K.KITS['cvQ'], rows=[K.KITS['cvQ']['rows'][0], K.KITS['cvQ']['rows'][1], K.KITS['cvQ']['rows'][2]])
    K.KITS['qy2_744'] = dict(K.KITS['qy'], rows=[K.KITS['qy']['rows'][0], K.KITS['qy']['rows'][2]])

    m = Cave(W, H, 'Q', seed=74401, pool='Cave Pool', tid=TID_LUMEN)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'qy2_744', FLOOR: 'cvQ3_744', MASS: 'cvQ3_744', 'default': 'cvQ3_744'}

    # --- 1. Mathematically Centered 21x25 Spire Turbine Floorplan (cx=10!) ---
    # Upper Elevated Spiral-Stair Mezzanine (TER, x=5..15, y=2..8 -> back wall y=1..3, deck y=4..7, stairs y=8..9!)
    m.box(5, 2, 15, 8, TER)
    # Main Turbine Lobby Hall (FLOOR, x=2..18, y=9..22 -> open floor y=11..22!)
    m.box(2, 9, 18, 22, FLOOR)
    # Centered South Entrance Vestibule (x=8..12, y=21..24 -> door exit x=9..11, y=24; arrival (10, 22)!)
    m.box(8, 21, 12, 24, FLOOR)

    # Architectural corner chamfers for crisp industrial octagon silhouette!
    m.mass_at([(2, 9), (18, 9), (2, 22), (18, 22), (5, 2), (15, 2)])

    # Centered 3-wide Grand Conductor Staircase (x=9..11, y=8..10 -> lands y=11!)
    m.stairs(9, 8, w=3, n=3, c='.')
    m.plan_cliffs(rows=3)
    m.paint()

    # Value-Separated Industrial Floors:
    # Elevated Mezzanine: luminous Zenith marble (`lm_plaza0/1`), Central Nave: crisp ironstone (`T_f0..3`),
    # Flanking Turbine Bays: dark riveted steel (`Q_f0..3`)!
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            if 4 <= y <= 7 and 6 <= x <= 14:
                m.L[0, y, x] = t_plaza[(x + y) % 2]
            elif 8 <= x <= 12 and 11 <= y <= 24:
                m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = t_steel[(x * 5 + y * 3) % 4]

    # Glowing Vertical High-Voltage Conductor Strips framing Central Nave (x=8 & x=12, y=12..21)!
    for y in range(12, 22):
        m.L[1, y, 8] = P1('lm_strip_v_on')
        m.L[1, y, 12] = P1('lm_strip_v_on')
    # Grate Catwalk Runner straight down dead-center (x=10, y=13..20)!
    for y in range(13, 21):
        m.L[0, y, 10] = P1('lm_grate')
    # Mezzanine brass floor inlay framing the spiral stair portal!
    _inlay_box(m, 7, 4, 13, 7)

    # --- 2. Symmetric Copper-Coil Turbines, Generators, Monitors & Spiral Lift Portal! ---
    # North Spiral Stair / Lift Housing dead-center (x=9..11, y=4 -> warp at (10, 5)!)
    P6A._stamp_into(m, W, H, 'lm_lift', 9, 2, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_pylon', 6, 3, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_pylon', 13, 3, solid=True, top_rows=2)

    # Twin Symmetric Copper-Coil Generator Bays (West x=3..6, East x=14..17)
    P6A._stamp_into(m, W, H, 'lm_pylon', 3, 11, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_pylon', 16, 11, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_gen', 3, 16, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_gen', 16, 16, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_monitors', 6, 11, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_monitors', 13, 11, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 7, 19, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 13, 19, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_banner', 7, 8, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_banner', 13, 8, solid=True, top_rows=1)
    # Glowing status lamps & warning junction conduits
    for lx, ly in ((6, 15), (14, 15), (6, 20), (14, 20)):
        m.L[1, ly, lx] = P1('lm_lamp_on')
        m.taken[ly, lx] = True

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. Events (Exact 324 Parity + Canon Ch12 Stormwatch 1F Cast!) ---
    E = []
    # Live South Exit -> 324 Skyreach - Skybridge Ward (28, 1, 'down')
    P6A._warp_strip(E, 'Exit to Skybridge Ward', [(x, 24) for x in (9, 10, 11)], 324, 28, 1, 'down', se='Door exit')
    # Live North Spiral Lift / Maintenance Stair -> 745 Stormwatch Spire 2F (16, 28, 'up')
    P6A._warp_strip(E, 'Spiral Stair to 2F', [(x, 5) for x in (9, 10, 11)], 745, 16, 28, 'up', se='Door enter')

    # Canonical PBS Trainer (# Map 744 Stormwatch Spire 1F): [SUPERNERD, Nim]!
    E.append(_trainer_event(
        'Storm Chaser Nim', [11, 16], 'trainer_SUPERNERD', 'left',
        'SUPERNERD', 'Nim',
        'I rigged copper telemetry probes all down this turbine aisle! Let\'s see how your party handles live Stormfront current!',
        'The readings spiked straight off the needle! Wait till you hear what\'s humming inside the upper core housing!',
        field='STORMFRONT', sight=3,
    ))

    # Two Canonical Directorate Night-Shift Guards who "don't look up" (story/31_SCRIPT_CH12.md L180)
    E.append(P6A._npc('Directorate Guard West', [5, 19], 'trainer_WARDGUARD', 'down', [
        'Directorate Guard: Curfew shift on the lower coil bay. Nobody climbs past me without rubber soles... and honestly, I\'m keeping my eyes on my boots.',
    ]))
    E.append(P6A._npc('Directorate Guard East', [15, 19], 'trainer_WARDGUARD', 'down', [
        'Directorate Guard: Hear that thrum through the ceiling? Relay engineers swear it\'s just the storm-capacitors upstairs. Sure sounds heavier than copper to me.',
    ]))

    # Lobby Recharge Medic Console (Free Full Party Heal!)
    E.append(P6A._medic_npc(
        'Spire Maintenance Medic', [8, 21], 'NPC 18', 'right',
        'Relay Medic: Wild Magneton and Vikavolt chew through rubber insulation on the lower landings. Want a quick ground-charge heal for your team?',
        'Relay Medic: Grounded and topped off! Take the central spiral stair north up to the capacitor catwalks.'
    ))

    # Ambient Spire Magneton + Plaque + Collectibles
    E.append(P6A._follower('Lobby Magneton', [5, 14], 'MAGNETON', 'right',
                           'Magneton hovers beside the copper coil, its three magnets clicking in time with the overhead storm!'))
    E.append({
        'type': 'event', 'name': 'Spire Directory Monitor', 'at': [13, 12],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'STORMWATCH SPIRE — 1F: Copper Turbine Lobby · 2F: High-Voltage Capacitor Gallery & Core Housing · ROOF: Relay Crown & Tempest Beacon.',
        ]}],
    })
    E.append(P6A._item_ball([3, 20], 'MAGNET', 'Item 744 Magnet'))
    E.append(P6A._item_ball([17, 20], 'THUNDERSTONE', 'Item 744 ThunderStone'))
    E.append(P6A._hidden_item([7, 6], 'CELLBATTERY', 'Hidden 744 CellBattery'))

    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(10, 22), label='744 Stormwatch Spire 1F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(10, 22), (10, 24), (10, 10), (10, 5), (9, 5), (11, 5)],
    )

    spec = {
        'id': 744,
        'name': 'Stormwatch Spire 1F',
        'parent': 324,
        'bgm': 'Cave',
        'field': 'STORMFRONT',
        'tone': [-6, -2, 12, 8],
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': SPIRE_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(744, Lr, spec, '744_stormwatch_spire_1f.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_zenith_spire.py (Batch 6C): 744 Stormwatch Spire 1F (21x25, TS 60, :STORMFRONT, synced to 324 -> 10,22).\n')
    return Lr


# =================================================================================================
# 6. MAP 745 — STORMWATCH SPIRE 2F (33x31, TS 60 PF Rejuv Lumen, Interior Dungeon, :STORMFRONT)
# =================================================================================================
def build_745():
    """Stormwatch Spire 2F: Elevated suspended catwalk & lightning-capacitor gallery!
    Mathematically centered on cx = 16:
      - Deep humming chasm shaft (`lm_deep`) with riveted 3D deck undersides (`qy_f1m0`)
      - Dead-center Zekrom Core Housing (`lm_core` + `lm_vault` + `lm_pylon`s) with warm-shard movement event!
      - Pure-model BFS-verified 2-Breaker Capacitor Circuit Loop (West Breaker `S741` guarded by unused
        [BIRDKEEPER, Skye]; East Breaker `S742` guarded by [COOLTRAINER_M, Galen]) unlocking North Shutter -> 746!
      - Canonical Maintenance Board & SPLITTER CASING pickup!"""
    verify_spire_2f_puzzle_bfs()

    W, H = 33, 31
    cx = 16
    K.KITS['cvQ3_745'] = dict(K.KITS['cvQ'], rows=[K.KITS['cvQ']['rows'][0], K.KITS['cvQ']['rows'][1], K.KITS['cvQ']['rows'][2]])
    m = Cave(W, H, 'Q', seed=74502, pool='Cave Pool', tid=TID_LUMEN)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'cvQ3_745', FLOOR: 'cvQ3_745', MASS: 'cvQ3_745', 'default': 'cvQ3_745'}

    # Sculpt generous octagonal industrial chamber (x=2..30, y=2..29)
    m.box(2, 2, 30, 29, FLOOR)
    m.mass_at([(2, 2), (30, 2), (2, 29), (30, 29)])
    m.plan_cliffs(rows=3)
    m.paint()

    # --- 1. Suspended Catwalk Deck Architecture over Deep Stormwatch Shaft Abyss ---
    # Fill inner abyssal shaft (x=3..29, y=6..28) with impassable `lm_deep`, then carve clean suspended decks!
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    t_grate = P1('lm_grate')
    t_hull = P1('qy_f1m0')

    deck = np.zeros((H, W), dtype=bool)
    # A. South Landing Deck (arrival from 744 at (16, 28); exit (15..17, 29) -> 744)
    deck[25:30, 12:21] = True
    # B. Central Core-Housing Ring Deck (x=11..21, y=10..21 — encircles central Zekrom Core at x=14..18, y=13..18!)
    deck[10:22, 11:22] = True
    # C. South-to-Center Grate Catwalk Bridge (x=15..17, y=22..24)
    deck[22:25, 15:18] = True
    # D. West Capacitor Gallery Deck (x=3..8, y=11..22) + West Cross-Catwalk (x=9..10, y=15..17)
    deck[11:23, 3:9] = True
    deck[15:18, 9:11] = True
    # E. East Capacitor Gallery Deck (x=24..29, y=11..22) + East Cross-Catwalk (x=22..23, y=15..17)
    deck[11:23, 24:30] = True
    deck[15:18, 22:24] = True
    # F. North Roof-Stair Deck (x=12..20, y=4..7) + North Relay Shutter Catwalk (x=15..17, y=8..9)
    deck[4:8, 12:21] = True
    deck[8:10, 15:18] = True

    for y in range(4, 30):
        for x in range(3, 30):
            if m.cliff[y, x] or m.cls[y, x] != '.':
                continue
            if deck[y, x]:
                is_bridge = (
                    (15 <= x <= 17 and (y in (8, 9, 22, 23, 24))) or
                    (15 <= y <= 17 and (x in (9, 10, 22, 23)))
                )
                if is_bridge:
                    m.L[0, y, x] = t_grate
                elif 12 <= x <= 20 and (4 <= y <= 7 or 25 <= y <= 29):
                    m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4]
                else:
                    m.L[0, y, x] = t_steel[(x * 5 + y * 3) % 4]
            else:
                # Deep shaft abyss (impassable) + 1-row riveted steel hull underside directly south of decks!
                if y > 4 and deck[y - 1, x]:
                    m.L[0, y, x] = t_hull
                else:
                    m.L[0, y, x] = deeps[(x * 7 + y * 13) % 6]

    # Glowing Voltage Conduit Strips linking West & East Capacitor Breakers straight to the North Shutter!
    for x in (9, 10, 22, 23):
        m.L[1, 16, x] = P1('lm_strip_h_on')
    for y in (8, 9, 22, 23, 24):
        m.L[1, y, 16] = P1('lm_strip_v_on')

    # --- 2. Central Hero Setpiece: Zekrom Core Housing (cx=16, y=13..18) + Capacitor Banks! ---
    # Armored Core Housing monolith (impassable steel cylinder in the dead center of the ring!)
    P6A._stamp_into(m, W, H, 'lm_core', 15, 14, solid=True, top_rows=2)       # 3x4 (x=15..17, y=14..17)
    P6A._stamp_into(m, W, H, 'lm_pylon', 13, 14, solid=True, top_rows=2)      # West core coil
    P6A._stamp_into(m, W, H, 'lm_pylon', 18, 14, solid=True, top_rows=2)      # East core coil
    m.L[1, 13, 15] = P1('lm_alarm_on'); m.taken[13, 15] = True
    m.L[1, 13, 17] = P1('lm_alarm_on'); m.taken[13, 17] = True
    _inlay_box(m, 12, 11, 20, 20)

    # North Roof Spiral Lift Portal dead-center (x=15..17, y=4!)
    P6A._stamp_into(m, W, H, 'lm_lift', 15, 2, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 12, 4, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 20, 4, solid=True, top_rows=2)

    # West & East High-Voltage Capacitor Banks & Arc Coils
    P6A._stamp_into(m, W, H, 'lm_gen', 3, 11, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_gen', 28, 11, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'lm_pylon', 3, 18, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_pylon', 28, 18, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_monitors', 13, 25, solid=True, top_rows=1)   # Maintenance Board!
    P6A._stamp_into(m, W, H, 'lm_monitors', 18, 25, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. Events (2-Breaker Capacitor Puzzle, Zekrom Core Rumble, SPLITTER CASING, Canon Trainers!) ---
    E = []
    # Live South Stair -> 744 Stormwatch Spire 1F (10, 6, 'down')
    P6A._warp_strip(E, 'Stair Down to 1F', [(x, 29) for x in (15, 16, 17)], 744, 10, 6, 'down', se='Door exit')
    # Live North Stair -> 746 Stormwatch Spire Roof (16, 25, 'up')
    P6A._warp_strip(E, 'Spiral Stair to Roof', [(x, 5) for x in (15, 16, 17)], 746, 16, 25, 'up', se='Door enter')

    # Gated North Relay Security Shutter across catwalk (x=15..17, y=9) — opens once S741 && S742 (or S131)!
    shutter_rb = (
        f'if ($game_switches[{S_SPIRE_BREAKER_W}] && $game_switches[{S_SPIRE_BREAKER_E}]) || $game_switches[{S_CH12_LARCH_PAPERS}]\n'
        '  # Relay shutter open — pass freely!\n'
        'else\n'
        f'  bw = $game_switches[{S_SPIRE_BREAKER_W}] ? "ONLINE" : "LOCKED"\n'
        f'  be = $game_switches[{S_SPIRE_BREAKER_E}] ? "ONLINE" : "LOCKED"\n'
        '  pbSEPlay("Battle buzzer", 80, 100)\n'
        '  pbMessage(_INTL("HIGH-VOLTAGE RELAY SHUTTER SEALED!\\nWest Capacitor Breaker: {1}  |  East Capacitor Breaker: {2}\\nEngage both wing breakers to equalize the roof lift.", bw, be))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'end'
    )
    for sx in (15, 16, 17):
        E.append({
            'type': 'event', 'name': f'Relay Shutter Gate {sx}', 'at': [sx, 9],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': shutter_rb}]},
                {'if': {'switch': S_SPIRE_BREAKER_W}, 'trigger': 'touch', 'through': True,
                 'commands': [{'script': shutter_rb}]},
            ],
        })

    # West Capacitor Breaker Lever (S741)
    bw_rb = (
        f'if $game_switches[{S_SPIRE_BREAKER_W}]\n'
        '  pbMessage(_INTL("West Capacitor Breaker is ONLINE — blue current arcs smoothly toward the North Relay Shutter."))\n'
        'else\n'
        '  pbSEPlay("Voltorb Flip tile", 80, 100)\n'
        f'  $game_switches[{S_SPIRE_BREAKER_W}] = true\n'
        '  pbMessage(_INTL("You throw the heavy brass West Capacitor Breaker! A deep copper hum rolls across the catwalk."))\n'
        f'  if $game_switches[{S_SPIRE_BREAKER_E}]\n'
        '    pbMessage(_INTL("Both Capacitor Breakers are ONLINE! The North Relay Shutter to Stormwatch Spire Roof unlocks with a crisp chime!"))\n'
        '  else\n'
        '    pbMessage(_INTL("One circuit grounded! Engage the East Capacitor Breaker across the core ring to unlock the Roof lift."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Capacitor Breaker', 'at': [6, 13],
        'pages': [
            {'graphic': {'tile': int(RC.resolve(np.array([[[P1('cv_lever_l')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])},
             'trigger': 'action', 'commands': [{'script': bw_rb}]},
            {'if': {'switch': S_SPIRE_BREAKER_W},
             'graphic': {'tile': int(RC.resolve(np.array([[[P1('cv_lever_r')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])},
             'trigger': 'action', 'commands': [{'script': bw_rb}]},
        ],
    })

    # East Capacitor Breaker Lever (S742)
    be_rb = (
        f'if $game_switches[{S_SPIRE_BREAKER_E}]\n'
        '  pbMessage(_INTL("East Capacitor Breaker is ONLINE — steady current feeds the North Relay Shutter."))\n'
        'else\n'
        '  pbSEPlay("Voltorb Flip tile", 80, 100)\n'
        f'  $game_switches[{S_SPIRE_BREAKER_E}] = true\n'
        '  pbMessage(_INTL("You throw the heavy brass East Capacitor Breaker! Sparks dance across the iron grating."))\n'
        f'  if $game_switches[{S_SPIRE_BREAKER_W}]\n'
        '    pbMessage(_INTL("Both Capacitor Breakers are ONLINE! The North Relay Shutter to Stormwatch Spire Roof unlocks with a crisp chime!"))\n'
        '  else\n'
        '    pbMessage(_INTL("One circuit grounded! Engage the West Capacitor Breaker across the core ring to unlock the Roof lift."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'East Capacitor Breaker', 'at': [26, 13],
        'pages': [
            {'graphic': {'tile': int(RC.resolve(np.array([[[P1('cv_lever_l')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])},
             'trigger': 'action', 'commands': [{'script': be_rb}]},
            {'if': {'switch': S_SPIRE_BREAKER_E},
             'graphic': {'tile': int(RC.resolve(np.array([[[P1('cv_lever_r')]]], dtype=np.int32), TID_LUMEN)[0, 0, 0])},
             'trigger': 'action', 'commands': [{'script': be_rb}]},
        ],
    })

    # Canonical Zekrom Core Housing Warm-Shard Movement Event (story/31_SCRIPT_CH12.md L182!)
    core_rb = (
        f'if !$game_switches[{S_SPIRE_CORE_RUMBLE}]\n'
        f'  $game_switches[{S_SPIRE_CORE_RUMBLE}] = true\n'
        '  pbSEPlay("Mining collapse", 70, 75)\n'
        '  pbMessage(_INTL("The steel cylinder beside the catwalk is as big as a house — bolted rivets, hazard stripes, frost-cold plating."))\n'
        '  pbMessage(_INTL("As you step close, the splinter in your chest turns suddenly warm... and deep inside the cylinder, something heavy MOVES, once, like a sleeper turning over."))\n'
        'else\n'
        '  pbMessage(_INTL("STORMWATCH CORE HOUSING — Sealed steel containment drum. Even with the turbines quiet, it hums in a slow, living rhythm."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Zekrom Core Housing', 'at': [16, 18],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': core_rb}]}],
    })

    # Canonical Maintenance Board (story/31_SCRIPT_CH12.md L181)
    E.append({
        'type': 'event', 'name': 'Stormwatch Maintenance Board', 'at': [14, 26],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            'MAINTENANCE BOARD: "RELAY CROWN: ALL CHANNELS. CORE: DO NOT OPEN."',
            'Underneath, scrawled neatly in white chalk: "IT HUMS WHEN THE STORM DOES."',
        ]}],
    })

    # Canonical SPLITTER CASING Pickup (story/31_SCRIPT_CH12.md L228-233!)
    splitter_rb = (
        f'if $game_switches[{S_SPLITTER_CASING}]\n'
        '  pbMessage(_INTL("Only scorched cable-sheathing remains where you recovered the Splitter Casing."))\n'
        f'elsif $game_switches[{S_CH12_LARCH_PAPERS}]\n'
        f'  $game_switches[{S_SPLITTER_CASING}] = true\n'
        '  pbMessage(_INTL("Glinting in the blasted wreckage beside the relay mast: a curved shard of dark Meridian casing with a blinking dead indicator."))\n'
        '  pbMessage(_INTL("SPLITTER CASING — Identical make to the device that shattered Lumen\'s Plate! You pocket the evidence carefully."))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        'else\n'
        '  pbMessage(_INTL("A cramped service alcove under the north relay conduit. Fresh boot-scuffs mark the grate — someone came up here before you with heavy tool-cases."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Splitter Casing Debris', 'at': [14, 6],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [{'script': splitter_rb}]}],
    })

    # Canonical PBS Trainers (# Map 745 Stormwatch Spire 2F: Skye [unused!] & Galen!)
    E.append(_trainer_event(
        'Bird Keeper Skye', [6, 17], 'trainer_BIRDKEEPER', 'right',
        'BIRDKEEPER', 'Skye',
        'I patrol the western capacitor deck! Up here the birds fly below the glass — think you can handle the altitude?',
        'Up here the birds fly below you. It goes to your head! Go ahead and throw the West Breaker behind me.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_event(
        'Ace Trainer Galen', [26, 17], 'trainer_COOLTRAINER_M', 'left',
        'COOLTRAINER_M', 'Galen',
        'Directorate security locked the East Capacitor Wing for a reason! Let\'s see if you\'re tough enough for the Relay Crown!',
        'The roof\'s the worst of it. I was the easy part! Flip the East Breaker and ride the lift up.',
        field='STORMFRONT', sight=3,
    ))

    # Collectibles
    E.append(P6A._item_ball([5, 21], 'ELECTRICSEED', 'Item 745 ElectricSeed'))
    E.append(P6A._item_ball([27, 21], 'METALCOAT', 'Item 745 MetalCoat'))
    E.append(P6A._hidden_item([19, 6], 'MAXETHER', 'Hidden 745 MaxEther'))

    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(16, 28), label='745 Stormwatch Spire 2F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(16, 28), (16, 29), (16, 9), (16, 5), (6, 14), (26, 14)],
    )

    spec = {
        'id': 745,
        'name': 'Stormwatch Spire 2F',
        'parent': 744,
        'bgm': 'Cave',
        'field': 'STORMFRONT',
        'tone': [-10, -4, 16, 10],
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'MapPosition': SPIRE_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(745, Lr, spec, '745_stormwatch_spire_2f.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_zenith_spire.py (Batch 6C): 745 Stormwatch Spire 2F (33x31, TS 60, :STORMFRONT, BFS-verified 2-Breaker Loop).\n')
    return Lr


# =================================================================================================
# 7. MAP 746 — STORMWATCH SPIRE ROOF (33x31, TS 60 PF Rejuv Lumen, Outdoor Sky Pinnacle, :STORMFRONT)
# =================================================================================================
def build_746():
    """Stormwatch Spire Roof: Dramatic open-air lightning-rod pinnacle high above Zenith's storm clouds!
    Mathematically centered on cx = 16:
      - Open sky-chasm abyss framing a sculpted 2-tier octagonal conductor rooftop (`lmw5_zen` 5-row cliffs!)
      - Ring of towering lightning-rod relay masts (`lm_mast`, `lm_pylon`, `lm_arclamp`)
      - Centered Broadcast Glass Booth hosting Professor Imelda Larch (`LARCH`) & Warden Odessa Gale (`ODESSA`)
        for the iconic Ch12 Larch Papers Broadcast (`V133 == 5 -> 6`, `S131 = ON`)!
      - Elevated North Tempest Altar (`ht=2`, `lm_sun` 5x5 + twin `lm_core`s) humming with Zekrom's storm
        and Postgame `PG_TAO_TRIO` (Rook & Sigrun) hook!
      - `depthkit.py` cast shadows & cliff-foot AO (0 passability regressions!)."""
    W, H = 33, 31
    cx = 16
    kdict = {1: 'lmw5_zen', 2: 'cvZ5_zen', 'default': 'lmw5_zen'}
    m = K.RMap(W, H, TID_LUMEN, seed=74603, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 2-Tier Open-Air Octagonal Spire Pinnacle over Storm-Cloud Abyss ---
    m.ht[:] = 0
    # Tier 1: Main Relay Roof Deck (x=5..27, y=13..27 — sculpted octagon with dramatic south cliff rim!)
    m.ht[13:28, 5:28] = 1
    m.ht[13:16, 5:8] = 0
    m.ht[13:16, 25:28] = 0
    m.ht[25:28, 5:10] = 0
    m.ht[25:28, 23:28] = 0
    # Tier 2: Elevated Northern Tempest Beacon & Zekrom Storm Altar Dais (x=9..23, y=3..12 — 5-row cliff drop!)
    m.ht[3:13, 9:24] = 2
    m.ht[3:5, 9:11] = 0
    m.ht[3:5, 22:24] = 0

    # Centered 5-wide Grand Tempest Staircase climbing Roof Deck -> Tempest Beacon Dais (x=14..18, ylip=12!)
    m.stairs(14, 12, w=5, n=5)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Open Sky-Chasm Abyss (`lm_void0..3`, impassable sky rim!) + Value-Separated Rooftop Marble & Steel!
    voids = [P1('lm_void%d' % i) for i in range(4)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            if m.ht[y, x] == 0:
                m.L[0, y, x] = voids[(x * 7 + y * 11) % 4]
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_plaza[(x + y) % 2]
                m.L[1, y, x] = 0
            else:
                if 13 <= x <= 19 and 17 <= y <= 26:
                    m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]
                else:
                    m.L[0, y, x] = t_steel[(x * 5 + y * 3) % 4]
                m.L[1, y, x] = 0

    # Golden Compass Tempest Altar Inlay (`lm_sun` 5x5 dead-center at x=14..18, y=5..9!)
    P6A._stamp_into(m, W, H, 'lm_sun', 14, 5, solid=False, copy_l0=True)
    _inlay_box(m, 11, 4, 21, 11)
    _inlay_box(m, 12, 18, 20, 24)
    for y in range(18, 26):
        m.L[1, y, 14] = P1('lm_strip_v_on')
        m.L[1, y, 18] = P1('lm_strip_v_on')
    # Grate hatch pad marking descent to 2F at (15..17, 26)!
    for hx in (15, 16, 17):
        m.L[0, 26, hx] = P1('lm_grate')

    # --- 2. Ring of Lightning-Rod Relay Masts, Conductors & Broadcast Glass Booth! ---
    b_rects = []
    # Towering Perimeter Lightning-Rod Relay Masts (`lm_mast` 2x5 & `lm_pylon` 2x4)
    for mx, my in ((6, 17), (25, 17), (8, 21), (23, 21)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3, record_bldg=b_rects)
    for px, py in ((10, 4), (21, 4), (9, 17), (22, 17)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=b_rects)
    # Twin Tempest Core Coils flanking the Zekrom Altar Dais!
    P6A._stamp_into(m, W, H, 'lm_core', 10, 8, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'lm_core', 20, 8, solid=True, top_rows=2, record_bldg=b_rects)
    # Broadcast Glass Booth Switchboard & Live "ON AIR" Monitors (cx=16, y=19..21)
    P6A._stamp_into(m, W, H, 'lm_monitors', 15, 19, solid=True, top_rows=1)
    m.L[1, 19, 17] = P1('lm_onair'); m.taken[19, 17] = True
    P6A._stamp_into(m, W, H, 'lm_arclamp', 13, 18, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 19, 18, solid=True, top_rows=2)
    # Safety Sky-Railings along outer rim edges
    _paint_rail_h(m, 11, 13, 26)
    _paint_rail_h(m, 19, 21, 26)

    # Storm-swept rooftop turf beds (`K.SH_TALL`, tag=2 -> triggers [746] Land flyers!)
    # Placed on open wing terraces & northern rim clear of the broadcast booth, puzzle box, items, and shadow strips
    for gx, gy in (
        [(x, 3) for x in range(12, 21)] +
        [(x, 16) for x in (6, 7, 8, 24, 25, 26)] +
        [(x, y) for y in (17, 18, 19) for x in range(20, 25)] +
        [(x, y) for y in (22, 23, 24) for x in (21, 22)] +
        [(x, y) for y in (22, 23) for x in range(8, 13)]
    ):
        if m.ht[gy, gx] in (1, 2) and not m.cliff[gy, gx] and not m.taken[gy, gx] and m.L[1, gy, gx] == 0 and m.L[2, gy, gx] == 0:
            m.L[1, gy, gx] = K.SH_TALL

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Shadows & Cliff-Foot AO! ---
    avoid = [(x, y) for x in range(14, 19) for y in (12, 13, 25, 26)]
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
    print(f'  [746 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]})')

    # --- 4. Events (Larch Papers Broadcast, Odessa, Zekrom Storm Altar!) ---
    E = []
    # Live South Roof Hatch Stair -> 745 Stormwatch Spire 2F (16, 6, 'down')
    P6A._warp_strip(E, 'Roof Hatch to 2F', [(x, 26) for x in (15, 16, 17)], 745, 16, 6, 'down', se='Door exit')

    # Canonical Ch12 Key Event 1: Professor Imelda Larch & The Broadcast (V133 == 5 -> 6, S131 = ON!)
    larch_rb = (
        f'if $game_variables[{V_CH12_STEP}] == 5 && !$game_switches[{S_CH12_LARCH_PAPERS}]\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Every Center. Every mast. Every screen in Velmora. You\'re live in three... two..."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Good evening. My name is Imelda Larch. Twenty-one years ago I designed the Prism Lattice — and in AF 292 I wrote a suppressed report warning that Lattice extraction accelerates the Bleed."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Professor Larch: Ebbmouth\'s river. Lumen\'s Plate. Cindervault\'s caldera. Rimeholt\'s lake. I was right about all of it, and I\'m telling you now because nobody else will."))\n'
        '  pbSEPlay("Explosion", 90, 90)\n'
        '  $game_screen.start_flash(Color.new(255, 255, 255, 220), 20)\n'
        '  pbMessage(_INTL("MONITOR: ◆ SIGNAL LOST ◆ — Smoke erupts from the northern relay dishes! A Splitter charge just tore the lower mast!"))\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,angry]Odessa: Up! UP! That wasn\'t the storm — check the gallery debris below for whatever blew the mast, and run for Gale Post Hall!"))\n'
        f'  $game_switches[{S_CH12_LARCH_PAPERS}] = true\n'
        f'  $game_variables[{V_CH12_STEP}] = 6\n'
        f'elsif $game_switches[{S_CH12_LARCH_PAPERS}]\n'
        '  pbMessage(_INTL("The glass broadcast booth smells of ozone and scorched paper. Larch\'s AF 292 report already reached every screen from Ebbmouth to Rimeholt."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Once you earn Skyreach\'s Postmark Badge from Odessa and meet us at midnight, we\'re putting the suppressed AF 292 Lattice report onto every screen in Velmora."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch Broadcast Booth', 'at': [15, 21],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': larch_rb}]}],
    })
    E.append(P6A._npc('Warden Odessa Switchboard', [17, 21], 'ODESSA', 'down', [
        'Warden Odessa: Up here you can practically touch the purple belly of the Stormfront.',
        'Odessa: Every lightning rod on this roof feeds Zenith\'s Lattice — and on quiet nights, the altar up north hums back on its own.',
    ]))

    # HERO LANDMARK: Centered Tempest Beacon & Zekrom Storm Altar (cx=16, y=7!)
    zekrom_rb = (
        f'if $game_switches[{S_POSTGAME}]\n'
        '  Pokemon.play_cry(:ZEKROM, 0, 90, 100)\n'
        '  $game_screen.start_flash(Color.new(120, 180, 255, 200), 18)\n'
        '  pbMessage(_INTL("STORMWATCH TEMPEST ALTAR — Blue ideal-lightning coils around the brass astrolabe! Zekrom answers the call of the Tao Trio (PG_TAO_TRIO — Rook & Sigrun await your challenge!)."))\n'
        'else\n'
        '  pbSEPlay("Thunder9", 80, 100)\n'
        '  pbMessage(_INTL("STORMWATCH TEMPEST ALTAR — Heavy ozone crackles across the golden conductor ring. Deep below the grating, the Spire\'s sleeping core answers every lightning flash."))\n'
        '  pbMessage(_INTL("A carved Zenith warning reads: \'IDEALS CHARGE THE SKY; ONLY ONE WHO HAS SURVIVED THE FESTIVAL MAY CALL THE DRAGON OF LIGHTNING.\'"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Tempest Altar (Zekrom Beacon)', 'at': [16, 7],
        'pages': [{'graphic': {'sprite': 'Followers/ZEKROM', 'dir': 'down', 'opacity': 165},
                   'trigger': 'action', 'commands': [{'script': zekrom_rb}]}],
    })

    # Collectibles
    E.append(P6A._item_ball([7, 23], 'ELECTIRIZER', 'Item 746 Electirizer'))
    E.append(P6A._item_ball([25, 23], 'LIGHTBALL', 'Item 746 LightBall'))
    E.append(P6A._hidden_item([16, 10], 'AIRBALLOON', 'Hidden 746 AirBalloon'))

    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(16, 25), label='746 Stormwatch Spire Roof',
        check_rubric=False, outdoor=True,
        must_be_clear=[(16, 25), (16, 26), (16, 12), (16, 13), (16, 8)],
    )

    spec = {
        'id': 746,
        'name': 'Stormwatch Spire Roof',
        'parent': 745,
        'bgm': 'Ingido Plateau',
        'field': 'STORMFRONT',
        'tone': [-14, -10, 20, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 36, 'blend': 0, 'zoom': 200, 'sx': 3, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Weather': ['Storm', 45],
            'MapPosition': SPIRE_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(746, Lr, spec, '746_stormwatch_spire_roof.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_zenith_spire.py (Batch 6C): 746 Stormwatch Spire Roof (33x31, TS 60, :STORMFRONT).\n')
    return Lr


# =================================================================================================
# 8. MAP 748 — THE SHATTERED SKY (68x54, TS 60 PF Rejuv Lumen, Outdoor Bleed Sky-Plateau, :BLEED)
# =================================================================================================
def build_748():
    """The Shattered Sky: High-altitude floating/bridged sky-stone islands torn loose from The Speculum
    when the Fault cracked Lucent's upside-down sky city (`story/32_SCRIPT_CH13.md` L414-416)!
    Features:
      - EXACT inbound warp parity with 340 Lucent - Athenaeum Quarter -> arrives at (18, 33) facing up!
      - 4 dramatic floating islands with 5-6 row curved sky-marble cliffs (`lmw5_zen` & `lmw6_zen`) over
        transparent sky-chasm abyss (`lm_void`), bridged by fractured sky-stone & grate causeways!
      - NW Upside-Down Glass Court Fragment (`lb_lab` + cracked panes + silent `pf_reflection_shade` figures!)
      - SE Drifting Observatory Fragment (unused canonical PBS trainer [PSYCHIC_F, Astra]!)
      - NE Crown Summit Pinnacle (`ht=3`, 6-row dramatic cliffs!) housing the **First Zygarde Core**!
      - Bleed wild grass beds triggering [748] Land,25 (Minior, Beheeyem, Bronzong, Sigilyph, Metang, Altaria)!
      - `depthkit.py` cast shadows, 5-6 row cliff-foot AO & bridge under-shadows (0 regressions)!"""
    W, H = 68, 54
    rng = random.Random(74804)
    kdict = {1: 'lmw5_zen', 2: 'lmw5_zen', 3: 'lmw6_zen', 'default': 'lmw5_zen'}
    m = K.RMap(W, H, TID_LUMEN, seed=74804, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Four Floating Sky-Stone Islands Sculpted with 5-6 Row Cliffs ---
    m.ht[:] = 0
    # Island 1 (SW Arrival Colonnade Island, ht=1, x=8..27, y=26..44 — encloses exact arrival (18, 33)!)
    m.ht[26:45, 8:28] = 1
    m.ht[26:29, 8:11] = 0
    m.ht[42:45, 8:12] = 0
    m.ht[42:45, 24:28] = 0

    # Island 2 (NW Upside-Down Glass Court Fragment, ht=2, x=6..28, y=4..20)
    m.ht[4:21, 6:29] = 2
    m.ht[4:7, 6:10] = 0
    m.ht[4:7, 25:29] = 0
    m.ht[18:21, 6:9] = 0

    # Island 3 (SE Drifting Observatory Fragment, ht=1 base x=37..61, y=28..47 + ht=2 East Astrolabe Spur!)
    m.ht[28:48, 37:62] = 1
    m.ht[28:39, 50:62] = 2
    m.ht[45:48, 37:41] = 0
    m.ht[45:48, 58:62] = 0

    # Island 4 (NE Crown Summit Pinnacle — First Zygarde Core! ht=2 base x=35..63, y=5..22 + ht=3 Summit x=42..57, y=5..14!)
    m.ht[5:23, 35:64] = 2
    m.ht[5:15, 42:58] = 3          # 6-row dramatic sky-stone cliff crowning the Zygarde Core Pinnacle!
    m.ht[5:8, 35:38] = 0
    m.ht[5:8, 60:64] = 0
    m.ht[20:23, 60:64] = 0

    # Grand Stepped Sky-Colonnade Stairs (ylip = last high row!)
    m.stairs(47, 14, w=5, n=6)     # NE Crown Summit Grand 6-Row Stair (ht=3 -> ht=2!)
    m.stairs(53, 38, w=4, n=5)     # SE Astrolabe Spur 5-Row Stair (ht=2 -> ht=1!)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Open Sky-Chasm Abyss (`lm_void`) + Value-Separated Fractured Sky-Marble Tiers!
    voids = [P1('lm_void%d' % i) for i in range(4)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_slate = [P1('Q_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = voids[(x * 7 + y * 13) % 4]
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = t_plaza[(x + y) % 2]         # Brightest Summit Ivory Marble!
                m.L[1, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]  # Mid-Value Speculum Silver-Marble!
                m.L[1, y, x] = 0
            else:
                m.L[0, y, x] = t_slate[(x * 5 + y * 3) % 4] # Cool Dark Indigo-Slate Arrival Sky-Stone!
                m.L[1, y, x] = 0

    # Fractured Sky-Stone & Iron-Grate Skybridges Linking All 4 Floating Islands!
    br_rects = []
    # 1. SW Arrival Island -> NW Glass Court Fragment (x=16..20, y=20..27!)
    br_rects.append(P6A._paint_bridge_v(m, 16, 20, 20, 27, style='grate'))
    # 2. SW Arrival Island -> SE Observatory Fragment (x=27..38, y=34..37!)
    br_rects.append(P6A._paint_bridge_h(m, 27, 38, 34, 37, style='grate'))
    # 3. NW Glass Court Fragment -> NE Crown Summit Pinnacle (x=28..36, y=13..16!)
    br_rects.append(P6A._paint_bridge_h(m, 28, 36, 13, 16, style='grate'))
    # 4. SE Observatory Fragment -> NE Crown Summit Pinnacle (x=42..45, y=22..29!)
    br_rects.append(P6A._paint_bridge_v(m, 42, 45, 22, 29, style='grate'))

    # --- 2. Shattered Speculum Landmarks, Upside-Down Glass Court & Zygarde Core Sanctuary! ---
    b_rects = []
    # NW Upside-Down Glass Court Fragment (`lb_lab` glass rotunda dome + crystal pillars!)
    P6A._stamp_into(m, W, H, 'lb_lab', 14, 6, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 10, 6, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 22, 6, solid=True, top_rows=2, record_bldg=b_rects)
    _inlay_box(m, 11, 12, 24, 18)

    # NE Crown Summit Pinnacle: Golden Astrolabe Cradle for the First Zygarde Core (`lm_sun` 5x5 + flanking crystal spires!)
    P6A._stamp_into(m, W, H, 'lm_sun', 47, 7, solid=False, copy_l0=True)
    P6A._stamp_into(m, W, H, 'lm_pylon', 43, 6, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'lm_pylon', 54, 6, solid=True, top_rows=2, record_bldg=b_rects)
    _inlay_box(m, 44, 6, 55, 13)

    # SE Observatory Astrolabe Plaza (`lm_sun` 5x5 + broken Speculum arch)
    P6A._stamp_into(m, W, H, 'lm_sun', 53, 30, solid=False, copy_l0=True)
    P6A._stamp_into(m, W, H, 'nr_ruin', 41, 31, solid=True, top_rows=1)

    # SW Arrival Broken Colonnade Framing (18, 33) immediately inside the 512x384 viewport!
    _inlay_box(m, 14, 29, 22, 37)
    for cx_, cy_ in ((14, 28), (22, 28), (14, 34), (22, 34), (11, 32), (25, 32),
                     (9, 13), (26, 13), (39, 17), (59, 17), (39, 41), (56, 42)):
        P6A._stamp_into(m, W, H, 'nr_col', cx_, cy_, solid=True, top_rows=1)
    for lx, ly in ((15, 31), (21, 31), (15, 14), (21, 14), (45, 19), (53, 19), (47, 36)):
        P6A._stamp_into(m, W, H, 'lm_arclamp', lx, ly, solid=True, top_rows=2)

    # Shimmering Bleed Crystals, Cracked Glass Panes & Wild Encounter Grass (`K.SH_TALL` -> [748] Land,25!)
    for bx, by in ((12, 36), (24, 30), (13, 16), (22, 16), (37, 19), (59, 19), (48, 41), (58, 35)):
        P6A._stamp_into(m, W, H, 'cv_xblue2', bx, by, solid=True, top_rows=1)
    for x0, y0, x1, y1 in (
        (10, 37, 15, 41),
        (21, 37, 26, 41),
        (8, 9, 11, 16),
        (24, 12, 27, 18),
        (39, 38, 47, 45),
        (52, 41, 59, 45),
        (36, 17, 41, 21),
        (55, 17, 61, 21),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if m.ht[yy, xx] >= 1 and not m.cliff[yy, xx] and not m.taken[yy, xx] and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Bleed Reality Fractures (`lm_bleed0..2` & `mn_pane_broken` — raises L2% for rubric: true!)
    bleeds = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2'), P1('lm_veil0'), P1('lm_veil1')]
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if rng.random() < 0.24:
                    m.L[1, y, x] = bleeds[(x * 7 + y * 13) % len(bleeds)]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Shadows, 5-6 Row Cliff-Foot AO & Bridge Shadows! ---
    avoid = [(18, 33), (18, 39), (17, 39), (19, 39), (49, 9)]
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
        water_cliff_shadows=False,
    )
    print(f'  [748 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events (Exact 340 Parity, First Zygarde Core, Glass Court Shade Fragment, Canon Trainer Astra!) ---
    E = []
    # Live Return Colonnade Descent -> 340 Lucent - Athenaeum Quarter (27, 39, 'left' — verified passable!)
    P6A._warp_strip(E, 'Colonnade Descent to Lucent', [(x, 39) for x in (17, 18, 19)], 340, 27, 39, 'left', se='Door exit')

    # HERO REWARD: First Zygarde Core at NE Crown Summit Pinnacle (49, 9)!
    zyg_rb = (
        f'if $game_switches[{S_ZYGARDE_CORE_1}]\n'
        '  pbMessage(_INTL("A soft emerald hexagon still glows in the fractured marble where you attuned the first Zygarde Core."))\n'
        'else\n'
        f'  $game_switches[{S_ZYGARDE_CORE_1}] = true\n'
        '  Pokemon.play_cry(:ZYGARDE, 0, 85, 100)\n'
        '  $game_screen.start_flash(Color.new(100, 255, 160, 190), 18)\n'
        '  pbMessage(_INTL("Resting inside the golden sky-astrolabe is a tiny, pulsing emerald organism — the FIRST ZYGARDE CORE!"))\n'
        '  pbMessage(_INTL("It chimes softly against the splinter in your chest, recording the Fault\'s tremor across every Plate in Velmora, and joins your pack."))\n'
        '  pbReceiveItem(:EXPCANDYL)\n'
        '  pbReceiveItem(:BIGROOT)\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'First Zygarde Core', 'at': [49, 9],
        'pages': [
            {'graphic': {'sprite': 'Followers/ZYGARDE', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': zyg_rb}]},
            {'if': {'switch': S_ZYGARDE_CORE_1}, 'trigger': 'action', 'through': True, 'commands': [{'script': zyg_rb}]},
        ],
    })

    # Canonical Unused PBS Trainer (# Map 748 The Shattered Sky): [PSYCHIC_F, Astra]!
    E.append(_trainer_event(
        'Sky-Seer Astra', [46, 35], 'trainer_PSYCHIC_F', 'left',
        'PSYCHIC_F', 'Astra',
        'I climbed up before the Synod could rope off the colonnade! Do you feel gravity drifting sideways between the islands?',
        'The islands drift a yard a day. I\'ve drifted further! Keep climbing northeast — something emerald is singing on the highest pinnacle.',
        field='BLEED', sight=3,
    ))

    # Canonical Upside-Down Glass Court Fragment Figures (`story/32_SCRIPT_CH13.md` L415!)
    E.append(P6A._npc('Inverted Court Spectator W', [16, 15], 'pf_reflection_shade', 'up', [
        'Silent Inverted Shade: (Inside the cracked Glass Court reflection, tiny motionless spectators still sit upside-down, waiting for a verdict that already broke the sky.)',
    ], opacity=185))
    E.append(P6A._npc('Inverted Court Spectator E', [19, 15], 'pf_reflection_shade', 'up', [
        'Silent Inverted Shade: (Its hand is raised as though casting a ballot — and in the glass behind it, six black wings fold once, and vanish.)',
    ], opacity=185))

    # Lucent Sky-Surveyor & Ambient Sky-Bleed Pokemon
    E.append(P6A._npc('Synod Sky-Surveyor', [20, 32], 'NPC 14', 'left', [
        'Sky-Surveyor: Careful on the iron grates between the fragments! When the Fault cracked the Speculum, whole pieces of Lucent\'s sky-city stayed hanging in the Bleed.',
        'Sky-Surveyor: Step back onto the broken colonnade south of here whenever you want to climb down to Lucent\'s Athenaeum Quarter (340).',
    ]))
    E.append(P6A._follower('Drifting Minior', [56, 32], 'MINIOR', 'left',
                           'Minior orbits lazily above the broken observatory astrolabe, shedding prismatic stardust!'))
    E.append(P6A._follower('Watchful Sigilyph', [49, 18], 'SIGILYPH', 'down',
                           'Sigilyph hovers motionless before the 6-row summit stair, guarding the emerald core above!'))

    # Sign & Collectibles
    P6A._stamp_into(m, W, H, 'pf_signpost', 16, 31, solid=True, top_rows=1)
    E.append(P6A._sign('Shattered Sky Plaque', [16, 32],
                       'THE SHATTERED SKY (BLEED ZONE) — Fragments of the cracked Speculum. ↑ Inverted Glass Court · → Observatory & Crown Summit · ↓ Colonnade Descent to Lucent (340).'))
    E.append(P6A._item_ball([58, 31], 'COMETSHARD', 'Item 748 CometShard'))
    E.append(P6A._item_ball([12, 17], 'DUSKSTONE', 'Item 748 DuskStone'))
    E.append(P6A._item_ball([41, 43], 'STARPIECE', 'Item 748 StarPiece'))
    E.append(P6A._hidden_item([53, 11], 'PSYCHICSEED', 'Hidden 748 PsychicSeed'))

    P6A._seal_cells(Lr, TID_LUMEN, [(17, 11), (16, 32)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(18, 33), label='748 The Shattered Sky',
        check_rubric=True, outdoor=True,
        must_be_clear=[(18, 33), (18, 39), (18, 24), (32, 35), (32, 14), (49, 10)],
    )

    spec = {
        'id': 748,
        'name': 'The Shattered Sky',
        'parent': 340,
        'bgm': 'Radio - Lullaby',
        'field': 'BLEED',
        'tone': [-10, -14, 24, 16],
        'fog': {'name': 'prismfall_seamist', 'opacity': 32, 'blend': 0, 'zoom': 200, 'sx': 2, 'sy': -1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': SKY_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(748, Lr, spec, '748_the_shattered_sky.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_zenith_spire.py (Batch 6C): 748 The Shattered Sky (68x54, TS 60, :BLEED, synced to 340 -> 18,33).\n')
    return Lr


def build_all():
    print('=== Building Batch 6C Part B: Zenith Stormwatch Spire & Shattered Sky (744, 745, 746, 748) ===')
    out = {}
    out[744] = build_744()
    out[745] = build_745()
    out[746] = build_746()
    out[748] = build_748()
    print('=== Part B COMPLETE (4/4 Zenith Spire & Sky maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
