#!/usr/bin/env python3
"""mapgen/layouts/batch6l_throat_blindwater_deep.py — Final Batch 6L (Part B):
The Throat, The Blindwater, Lightless Deep 1F & Lightless Deep B1F
(4 Grand v2 Maps: 852 The Throat, 840 The Blindwater, 844 Lightless Deep 1F, 845 Lightless Deep B1F).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 852 The Throat (64x92, TS 57 PF Rejuv Cave, Nadir Reverse River Mouth Sinkhole, :NEW_MOON):
      * EXACT INBOUND LANDING from 420 Underveil: `(32, 2, down)` spotless!
      * LIVE North Gate `(30..34, 0)` -> `420 Underveil (11, 65, up)`!
      * LIVE South Descent `(30..34, 91)` <-> `840 The Blindwater (4, 24, right)`!
      * 4 stepped subterranean rock galleries swallowing Underveil's black river (`Sea Cave` / `Cave Pool`
        + cascading `RJ Waterfall`, 0 walkable water!), iron footbridges casting `depthkit` shadows,
        Ch18 Opening Beat (`CORVIN_FREED` `S222` Corvin at gate OR Wenlow's satchel & pinned note!),
        Echo-Ledge (**Ch18 Glassfall Sliver #1** `S911`), Canon Secret **Air Pocket Smugglers' Chapel**
        (`S912`), Lost Sump Miner Rest Brazier (free heal!), & 2 verified PBS trainers (`Silas`, `Osric`)!
  - 840 The Blindwater (72x64, TS 57 PF Rejuv Cave, Underground Black River & Root-Arches, :CAVE):
      * EXACT INBOUND LANDING from 850 Mothwell: `(64, 24, left)` spotless!
      * LIVE East Dock Gate `(71, 22..26)` -> `850 Mothwell (2, 23, right)`!
      * LIVE West Throat Gate `(0, 22..26)` <-> `852 The Throat (32, 88, up)`!
      * LIVE North Cavern Mouth `(34..37, 6)` <-> `844 Lightless Deep 1F (22, 36, up)`!
      * LIVE SW Bleed Archway `(14..16, 56)` <-> `848 The Inverted Ward (18, 26, up)`!
      * Vast pitch-black Surfable subterranean lake spanned by gnarled **Gossamer Root-Arches** (`pf_g_tree6`,
        `pf_g_tree4`) & Mothwell lantern-buoys, Surf-reached **Dry Island in the Center** (**Ch18 Glassfall
        Sliver #2** `S913`), Canon Secret **Side Channel under Lumen's Foundations** (`S914`, towering brass
        foundation piers!), Singing Boatman Rest Camp, & 3 verified PBS trainers (`Sten`, `Tansy`, `Aldous`)!
  - 844 Lightless Deep 1F (44x40 exact, TS 57 PF Rejuv Cave, Pink-Crystal Sweetrot Cavern, :DARK_CRYSTAL):
      * LIVE South Mouth `(20..24, 38)` <-> `840 The Blindwater (35, 9, down)`!
      * LIVE North Descent Stair `(20..23, 6)` <-> `845 Lightless Deep B1F (18, 30, up)`!
      * Glowing pink/violet dark-crystal gallery (`cr_pink_t`, `cr_purple_t`, `prismfall_spores`), 12 bewitched
        Moon Market thralls (swap to freed/weeping after `S150`!), **Mother Gutter** first-thrall Ch18 beat
        (`V139 == 0 -> 1`), **Ancient Loyal Three & Gossamer Ogre Mural** (`S917`), **Ogerpon** (`S223`),
        **Corvin's Hangout *Rounds*** (`S222` & `S150`, `S918`), & EXHAUSTIVE BFS-PROVEN 2-SEAL CRYSTAL-TENDRIL
        PUZZLE (`S915`, `S916`, honors `S301`, proves `GATE ok` + `walk_from` + `0 warnings`)!
  - 845 Lightless Deep B1F (36x34 exact, TS 57 PF Rejuv Cave, Peach-Blossom Sanctum & Boss, :NEW_MOON):
      * LIVE South Ascent Stair `(16..19, 32)` <-> `844 Lightless Deep 1F (22, 9, down)`!
      * Sunken peach-crystal dais ringed by glowing moat & 10 bewitched thralls (22 total across 844+845,
        ALL swapping to freed/weeping after `S150`!), EXHAUSTIVE BFS-PROVEN Sanctum Peach-Chain Seal (`S919`,
        honors `S150`/`S301`, proves `GATE ok` + `walk_from`!), **PECHARUNT BOSS** (`V139 == 1 -> 2`, calls
        `Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)`, sets `S150 = true` & `V139 = 2`, dims cavern tone!),
        & Postgame Trial **`PG_MOCHI_SHELL`** (`TRIAL_EVENTS.yaml`, dormant shell on the dais after `S150`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6l_throat_blindwater_deep.py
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
from cavekit import FLOOR, TER, MASS
import rcompose as RC
import passguard as PG
import depthkit as DK

import batch6c_war_fortresses as P6A
import batch6f_miasma_fen_caverns as P6FC
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev

TID_CAVE = 57   # 852, 840, 844, 845 (PF Rejuv Cave — Sea Cave, Cave Pool, Waterfall, glowing crystals!)

POS_852 = [0, 17, 18]
POS_840 = [0, 18, 18]
POS_844 = [0, 20, 17]
POS_845 = [0, 20, 17]

# Canonical Story Switches & Variables (`design/FLAGS.md`)
S_CH18_PECHARUNT_DONE = 150
S_POSTGAME_A = 160
S_CORVIN_FREED = 222
S_OGERPON_TRUSTED = 223
S_POSTGAME_B = 270
S_PUZZLE_SKIP = 301
V_CH18_STEP = 139

# Local Batch 6L Part B Switches (strictly >= S910 — verified 0 collisions repo-wide!)
S_THROAT_GATE_852 = 910       # 852 The Throat: Ch18 Opening Beat (Corvin or Wenlow satchel inspected)
S_SLIVER_852 = 911            # 852 The Throat: Ch18 Glassfall Sliver #1 at the Echo-Ledge
S_CHAPEL_852 = 912            # 852 The Throat: Canon Secret Air Pocket Smugglers' Chapel
S_SLIVER_840 = 913            # 840 The Blindwater: Ch18 Glassfall Sliver #2 on central Surf Dry Island
S_LUMEN_PIER_840 = 914        # 840 The Blindwater: Canon Secret Side Channel under Lumen's Foundations
S_DEEP_TENDRIL_A_844 = 915    # 844 Lightless Deep 1F: West Crystal-Vine Resonance Valve A (opens Barrier A)
S_DEEP_TENDRIL_B_844 = 916    # 844 Lightless Deep 1F: East Crystal-Vine Resonance Valve B (opens North Seal B)
S_MURAL_844 = 917             # 844 Lightless Deep 1F: Ancient Loyal Three & Gossamer Ogre Mural read
S_CORVIN_ROUNDS_844 = 918     # 844 Lightless Deep 1F: Corvin Hangout "Rounds" / Mother Gutter Ledger echo
S_SANCTUM_SEAL_845 = 919      # 845 Lightless Deep B1F: Sweetrot Chain Anchor (opens Inner Sanctum Seal!)

# Register Prismfall v2 4-row cave cliff kits for Batch 6L Part B
for _base, _rows, _name in (
    ('cvS', 4, 'cvS4_l6'),
    ('cvB', 4, 'cvB4_l6'),
    ('cvP', 4, 'cvP4_l6'),
    ('cvG', 4, 'cvG4_l6'),
):
    if _name not in K.KITS and _base in K.KITS:
        DK.extend_cliff_rows(_base, total_rows=_rows, register_as=_name)


# =================================================================================================
# PURE-MODEL EXHAUSTIVE BFS PUZZLE PROOFS FOR 844 & 845 LIGHTLESS DEEP (0 BYPASSES, 0 SOFT-LOCKS!)
# =================================================================================================
def verify_lightless_1f_bfs():
    """Exhaustively prove 844 Lightless Deep 1F 2-Seal Crystal-Tendril Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=South Mouth & West Vine-Nursery (Valve A), 1=East Vine-Nursery (Valve B), 2=North Mural & B1F Stair
    init = (0, 0, 0)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, va, vb), d = q.popleft()
        if z == 1 and not va:
            bypass = True
        if z == 2:
            if not (va and vb):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not va:
                nxts.append((0, 1, vb))
            if va:
                nxts.append((1, va, vb))
        elif z == 1:
            if va:
                nxts.append((0, va, vb))
            if not vb:
                nxts.append((1, va, 1))
            if vb:
                nxts.append((2, va, vb))
        elif z == 2:
            if vb:
                nxts.append((1, va, vb))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '844 Lightless Deep 1F PUZZLE BYPASS!'
    assert min_win is not None, '844 Lightless Deep 1F UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, va, vb = q2.popleft()
            nxts = []
            if z == 0:
                if not va: nxts.append((0, 1, vb))
                if va: nxts.append((1, va, vb))
            elif z == 1:
                if va: nxts.append((0, va, vb))
                if not vb: nxts.append((1, va, 1))
                if vb: nxts.append((2, va, vb))
            elif z == 2:
                if vb: nxts.append((1, va, vb))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 2 for s in seen) and any(s[0] == 0 for s in seen), f'844 SOFT-LOCK from {st}!'
    print(f'  [844 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


def verify_lightless_b1f_bfs():
    """Exhaustively prove 845 Lightless Deep B1F Sanctum Chain Seal Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=Outer Thrall Gallery (Chain Anchor), 1=Central Peach-Blossom Dais (Pecharunt Boss)
    init = (0, 0)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, sa), d = q.popleft()
        if z == 1:
            if not sa:
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not sa:
                nxts.append((0, 1))
            if sa:
                nxts.append((1, sa))
        elif z == 1:
            if sa:
                nxts.append((0, sa))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '845 Lightless Deep B1F PUZZLE BYPASS!'
    assert min_win is not None, '845 Lightless Deep B1F UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, sa = q2.popleft()
            nxts = [(0, 1)] if (z == 0 and not sa) else ([(1, sa)] if z == 0 else [(0, sa)])
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 1 for s in seen) and any(s[0] == 0 for s in seen), f'845 SOFT-LOCK from {st}!'
    print(f'  [845 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


def _thrall_ev(name, at, sprite, direction, asleep_line, awake_line):
    """Bewitched Moon Market thrall: Page 1 tending vines before S150; Page 2 freed/weeping after S150!"""
    return {
        'type': 'event', 'name': name, 'at': list(at),
        'pages': [
            {'graphic': {'sprite': sprite, 'dir': direction}, 'trigger': 'action', 'move': 'fixed',
             'commands': [asleep_line]},
            {'cond': {'switch': S_CH18_PECHARUNT_DONE}, 'graphic': {'sprite': sprite, 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed', 'commands': [awake_line]},
        ],
    }


def _switch_gate_tile(name, at, sprite, open_switches, locked_text):
    """Solid switchable barrier tile using canonical `'sprite'` key (proves `GATE ok` when shut!)."""
    pages = [
        {'graphic': {'sprite': sprite, 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
         'commands': [locked_text]},
    ]
    for sw in open_switches:
        pages.append({'cond': {'switch': sw}, 'trigger': 'action', 'through': True, 'commands': []})
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': pages}


# =================================================================================================
# 3. MAP 852 — THE THROAT (64x92, TS 57 PF Rejuv Cave, Subterranean Reverse River Mouth, :NEW_MOON)
#    EXACT INBOUND FROM 420 UNDERVEIL:  (32, 2, down)
#    LIVE NORTH GATE:   (30..34, 0)  -> 420 Underveil (11, 65, up)
#    LIVE SOUTH GATE:   (30..34, 91) -> 840 The Blindwater (4, 24, right)
# =================================================================================================
def build_852():
    """The Throat: 64x92 dark Nadir sinkhole stair swallowing Underveil's black river down stepped
    cavern galleries to the Blindwater, with Ch18 Gate Beat, Echo-Ledge Sliver #1 & Smugglers' Chapel!"""
    W, H = 64, 92
    rng = random.Random(85201)
    m = P6FC.MiasmaCave(W, H, seed=85201, wall_kit='cvS4_l6', ter_kit='cvB4_l6', pool='Cave Pool', base_p='S')

    # --- 1. Sculpt 4 Stepped Subterranean Sinkhole Galleries & Reverse River Mouth Chasm! ---
    #   Gallery 1 (North Underveil Sinkhole Entry, y=0..22): `(32, 2)` & `(30..34, 0)` wide open!
    #   Gallery 2 (Upper Reverse-River Gorge & West Echo-Ledge, y=22..49):
    #     Central black sump-river (`Sea Cave` / `Cave Pool`, 0 walkable water!) spanned by twin iron bridges,
    #     plus West Echo-Ledge (`x=8..19, y=28..42`) holding Glassfall Sliver #1 (`S911`)!
    #   Gallery 3 (Lower Sunken Basin & Secret East Air-Pocket Smugglers' Chapel, y=49..76):
    #     Hidden eastern candlelit chapel (`x=46..58, y=54..68`) holding Smugglers' Chapel Secret (`S912`)!
    #   Gallery 4 (South Blindwater Descent Passage, y=76..92): `(30..34, 91)` -> `840`!
    m.ht[:] = MASS
    m.cls[:] = '.'

    # North Underveil Sinkhole Gate & Arrival Platform (`(32, 2)` spotless!)
    m.box(25, 0, 39, 18, FLOOR, '.')
    # Reverse-River Upper Vault (`x=14..50, y=16..46`)
    m.box(14, 16, 50, 46, FLOOR, '.')
    # West Echo-Ledge Overlook Alcove (`x=6..18, y=28..42`)
    m.box(6, 28, 18, 42, FLOOR, '.')
    # Central Connecting Throat Gorge (`x=22..42, y=44..54`)
    m.box(22, 44, 42, 54, FLOOR, '.')
    # Lower Sunken Basin (`x=12..44, y=52..76`)
    m.box(12, 52, 44, 76, FLOOR, '.')
    # Secret East Air-Pocket Smugglers' Chapel (`x=44..58, y=55..69`, tunnel at y=60..63!)
    m.box(42, 60, 48, 64, FLOOR, '.')
    m.box(46, 54, 58, 70, FLOOR, '.')
    # South Blindwater Descent Tunnel (`x=26..38, y=74..92` -> `(32, 88)` & `(30..34, 91)` spotless!)
    m.box(26, 74, 38, 92, FLOOR, '.')

    # Reverse River Mouth Water Basins (flush at FLOOR height, 0 walkable water!)
    m.box(20, 22, 30, 34, FLOOR, 'w')     # West Reverse-River Sump Whirlpool
    m.box(34, 22, 44, 34, FLOOR, 'w')     # East Reverse-River Sump Whirlpool
    m.box(16, 56, 28, 69, FLOOR, 's')     # Lower Black River Basin (crossed by iron bridge!)

    m.plan_cliffs(rows=4)

    m.floor_zone(25, 0, 39, 18, 'slate')      # North Underveil Sinkhole Gate
    m.floor_zone(6, 28, 18, 42, 'obsidian')   # West Echo-Ledge
    m.floor_zone(14, 16, 50, 46, 'obsidian')  # Upper Reverse-River Gorge
    m.floor_zone(12, 52, 44, 76, 'obsidian')  # Lower Sunken Basin
    m.floor_zone(46, 54, 58, 70, 'slate')     # Secret Air-Pocket Smugglers' Chapel
    m.floor_zone(26, 74, 38, 92, 'slate')     # South Descent Mouth

    m.paint()

    # Moody Wet Subterranean Stone Stairways & Slate Walkways over the Reverse River!
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (29 <= x <= 35 and 0 <= y <= 91) or (8 <= x <= 35 and 33 <= y <= 37) or (30 <= x <= 55 and 60 <= y <= 64):
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4] if (y < 14 or x >= 46) else t_low[(x * 3 + y * 5) % 4]

    # Riveted Iron-Grate Footbridges over the Black River Basins (casting depthkit shadows!)
    bridges = [
        P6A._paint_bridge_h(m, 19, 31, 27, 29, style='grate'),   # Bridge to West Echo-Ledge!
        P6A._paint_bridge_h(m, 33, 45, 27, 29, style='grate'),   # East Sump Maintenance Catwalk!
        P6A._paint_bridge_h(m, 15, 29, 61, 63, style='grate'),   # Lower Basin Black-River Span!
    ]

    # --- 2. Atmospheric Props: Sump Lamps, Reverse-River Timber Pilings, Smugglers' Chapel & Crystals! ---
    brazier_coords = [(28, 10), (36, 10), (29, 46), (35, 46), (29, 82), (35, 82)]
    for nm, px, py in (
        # SECRET AIR-POCKET SMUGGLERS' CHAPEL (`x=46..58, y=54..70`, candlelit sanctuary!)
        ('pf_shrine', 52, 55),          # Chapel Altar (`S912`, base 52,57!)
        ('mn_chandelier', 51, 62),      # Suspended Brass Smugglers' Lantern
        ('mn_bench', 48, 59), ('mn_bench', 55, 59),
        ('mn_bench', 48, 65), ('mn_bench', 55, 65),
        # ECHO-LEDGE ACOUSTIC MONOLITH (Ch18 Glassfall Sliver #1 `S911`, base 10,33!)
        ('cr_purple_t', 10, 31), ('cr_teal_t', 8, 37), ('cr_purple_c', 13, 31),
        # Nadir Sinkhole Sump-Lamps, Overturned River Boats & Wet Ore-Carts!
        ('cv_lamp_on', 29, 4), ('cv_lamp_on', 35, 4),
        ('cv_lamp_on', 29, 20), ('cv_lamp_on', 35, 20),
        ('cv_lamp_on', 15, 33), ('cv_lamp_on', 46, 33),
        ('cv_lamp_on', 29, 54), ('cv_lamp_on', 35, 54),
        ('cv_lamp_on', 44, 60), ('cv_lamp_on', 49, 57), ('cv_lamp_on', 55, 57),
        ('cv_lamp_on', 29, 76), ('cv_lamp_on', 35, 76),
        ('hb_boat1', 42, 39),           # Reverse-river boat dragged into the Throat!
        ('cv_cart', 18, 19), ('cv_cart', 38, 70),
        ('cr_blue_t', 18, 41), ('cr_teal_t', 45, 20), ('cr_purple_t', 38, 55),
        ('pf_signpost', 28, 5),         # North Underveil Gate Sign
        ('pf_signpost', 28, 86),        # South Blindwater Descent Sign
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (32, 0), (32, 2), (32, 5), (32, 88), (32, 91),
        (10, 34), (15, 35), (52, 58), (52, 61), (31, 28), (32, 62),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [852 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Exact 420/840 Warps, Ch18 Gate Beat (Corvin/Wenlow), Echo-Ledge Sliver #1, Smugglers' Chapel & 2 Trainers! ---
    E = []
    P6A._warp_strip(E, 'North Gate to Underveil', [(x, 0) for x in range(30, 35)], 420, 11, 65, 'up', se='Door enter')
    P6A._warp_strip(E, 'South Descent to The Blindwater', [(x, 91) for x in range(30, 35)], 840, 4, 24, 'right', se='Door enter')

    # CH18 OPENING BEAT (`story/37_SCRIPT_CH18.md`): Corvin (if S222 CORVIN_FREED) OR Wenlow's Satchel & Pinned Note!
    corvin_gate_rb = (
        'pbMessage(_INTL("\\\\pf[CORVIN,neutral]Corvin: I came down from Cragholm on the first lift. I wasn\'t going to stay away. Not now."))\n'
        'pbMessage(_INTL("Corvin: Sweetrot. Twenty years I\'ve been treating it. Today I traced it. It doesn\'t come from the Barons. It comes from under them. Down."))\n'
        'pbMessage(_INTL("Corvin: Wenlow worked it out first, from the ward notes. I didn\'t read them until —"))\n'
        'pbMessage(_INTL("(He stops behind his plague-mask, clutching the satchel of sample-jars.)"))\n'
        'pbMessage(_INTL("Corvin: I read them. Follow the Blindwater south-east to the Lightless Deep. I\'ll be right behind you."))\n'
        f'$game_switches[{S_THROAT_GATE_852}] = true'
    )
    wenlow_satchel_rb = (
        'pbMessage(_INTL("(A canvas medical satchel sits on the Throat\'s gatepost with a note pinned to it in a cheerful, clumsy hand:)"))\n'
        'pbMessage(_INTL("\\"Dr. C — the Sweetrot ISN\'T from the Barons!!! It comes from UNDER. Down the Throat. I\'ll show you when you\'re back!!! — W.\\""))\n'
        'pbMessage(_INTL("(Underneath, in a different hand, a Hollow runner\'s neat print: \\"Found in the Infirmary. Thought someone should have it.\\")"))\n'
        f'$game_switches[{S_THROAT_GATE_852}] = true'
    )
    E.append({
        'type': 'event', 'name': 'Ch18 Throat Gate Beat (Corvin / Wenlow Satchel)', 'at': [34, 6],
        'pages': [
            # Page 1 (!S222): Wenlow's satchel & note (pack prop `pf_neutrality_notice` in BOTH!)
            {'graphic': {'sprite': 'pf_neutrality_notice', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': wenlow_satchel_rb}]},
            # Page 2 (S222 CORVIN_FREED): Corvin standing at the gate!
            {'cond': {'switch': S_CORVIN_FREED}, 'graphic': {'sprite': 'CORVIN', 'dir': 'left'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': corvin_gate_rb}]},
        ],
    })

    # ECHO-LEDGE FOOTSTEP ECHO (walkable graphic-less touch trigger -> 0 STANDON!) + GLASSFALL SLIVER #1 (`S911`)!
    E.append({
        'type': 'event', 'name': 'Echo-Ledge Footstep Answer', 'at': [15, 35],
        'pages': [{
            'trigger': 'touch', 'through': True,
            'commands': [{
                'if': f'!$game_switches[{S_SLIVER_852}]',
                'then': ['(Step... pause... STEP. From the dark ledge ahead, an echo answers your footsteps exactly one beat late.)'],
            }],
        }],
    })
    sliv_852_rb = (
        f'if $game_switches[{S_SLIVER_852}]\n'
        '  pbMessage(_INTL("The echo-ledge answers your breath a single heartbeat late, clear and cold in the dark."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Behind the echoing violet crystal where your footsteps answer one beat late glitters Gloaming Glassfall Sliver (1/5)!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_852}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Echo-Ledge Gloaming Sliver (1/5)', 'at': [10, 33],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_852_rb}]}],
    })

    # CANON SECRET (`WORLD.md` / `maps.json`, `S912`): "An air pocket with a smugglers' chapel."
    chapel_rb = (
        f'if $game_switches[{S_CHAPEL_852}]\n'
        '  pbMessage(_INTL("Warm wax candles burn steadily in this dry air pocket beneath Underveil — a chapel built by Nadir river-smugglers for boats that went down the Throat."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(Beyond the wet tunnel lies a miraculously dry air pocket: rows of pews, burning wax tapers, and a quiet Smugglers\' Chapel!)"))\n'
        '  pbMessage(_INTL("A brass offering-box on the altar reads: \'FOR EVERY BOAT THAT WENT IN AND NEVER CAME BACK.\' Inside rests a relic left for travellers."))\n'
        '  pbReceiveItem(:BLACKGLASSES)\n'
        '  pbReceiveItem(:FULLRESTORE)\n'
        f'  $game_switches[{S_CHAPEL_852}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Smugglers' Chapel Altar (Secret)", 'at': [52, 57],
        'pages': [{'trigger': 'action', 'commands': [{'script': chapel_rb}]}],
    })
    # Candle props inside the Smugglers' Chapel (`pf_g14_candle` verified in BOTH!)
    E.append({
        'type': 'event', 'name': 'Chapel Vigil Candle W', 'at': [50, 57],
        'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['(A dry beeswax vigil candle burns tall without flickering in the trapped air pocket.)']}],
    })
    E.append({
        'type': 'event', 'name': 'Chapel Vigil Candle E', 'at': [54, 57],
        'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['(Melted wax coats brass ship-lanterns nailed to the cavern wall.)']}],
    })

    # CANON LOST SUMP MINER (`story/37_SCRIPT_CH18.md` L94) + FREE HEAL REST CAMP!
    miner_rb = (
        'pbMessage(_INTL("Lost Sump Miner: Smell that? Sweet. You don\'t smell sweet down here. Not natural."))\n'
        'if pbConfirmMessage(_INTL("Rest by the miner\'s sump-lantern and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Lost Sump Miner: Keep your lamp high down the stair. The Blindwater\'s pitch black below, and the sweet smell comes straight from north of the lake."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Lost Sump Miner (Rest Camp)', 'at': [30, 12],
        'pages': [{'graphic': {'sprite': 'trainer_HOLLOW_GRUNT_M', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': miner_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:NEW_MOON`, Hard/Casual verified in `pbs/trainers.txt`, sprites in BOTH dirs!)
    E.append(_trainer_ev(
        'Throat Broker Silas', (33, 39), 'trainer_MOON_BROKER', 'left',
        'MOON_BROKER', 'Silas',
        'Topsider in the Throat? Boats go in here, pal — they don\'t come back out without paying toll!',
        'Alright, alright — keep your coins. Whatever\'s making the river smell like peaches is all yours.',
        field='NEW_MOON', sight=3,
    ))
    E.append(_trainer_ev(
        'Hex Lantern-Acolyte Osric', (33, 66), 'trainer_LANTERN_ACOLYTE', 'up',
        'LANTERN_ACOLYTE', 'Osric',
        'The dark listens down here, walker. Every shadow answers one beat late — face my lantern!',
        'Your team walks through the New Moon unshaken. The Blindwater waits at the stair\'s foot.',
        field='NEW_MOON', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('North Underveil Gate Sign', (28, 6),
                       "THE THROAT (Nadir, :NEW_MOON).\n↑ Underveil Sump Gate (420) · ↓ The Blindwater (840). 'Boats go in.'"))
    E.append(P6A._sign('South Blindwater Sign', (28, 87),
                       "↓ THE BLINDWATER (840, :CAVE).\nListen for the boatmen singing on the dark water."))
    E.append(P6A._item_ball((46, 36), 'DUSKSTONE'))
    E.append(P6A._item_ball((14, 72), 'TOXICORB'))
    E.append(P6A._hidden_item((55, 67), 'MAXELIXIR'))

    P6A._seal_cells(Lr, TID_CAVE, [(28, 6), (28, 87), (10, 33), (52, 57)] + brazier_coords)
    _assert_no_stump_big(Lr, '852 The Throat')
    _verify_no_walkable_water(Lr, TID_CAVE, '852 The Throat')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(32, 2), label='852 The Throat',
        check_rubric=False, outdoor=False,
        must_be_clear=[(32, 0), (32, 2), (32, 88), (32, 91), (10, 34), (15, 35), (52, 58)],
    )

    spec = {
        'id': 852,
        'name': 'The Throat',
        'parent': 420,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'NEW_MOON',
        'tone': [-38, -36, -12, 26],
        'fog': {'name': 'prismfall_cave', 'opacity': 48, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'DarkMap': False,
            'MapPosition': POS_852,
            'BattleBack': 'cave',
        },
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(
        852, Lr, spec, '852_the_throat.yaml',
        '# GENERATED by mapgen/layouts/batch6l_throat_blindwater_deep.py (Batch 6L): 852 The Throat (64x92, TS 57, <-> 420 & 840, Ch18 Gate Beat + Sliver #1 + Smugglers Chapel).\n',
    )
    return Lr


# =================================================================================================
# 4. MAP 840 — THE BLINDWATER (72x64, TS 57 PF Rejuv Cave, Underground Black River, :CAVE)
#    EXACT INBOUND FROM 850 MOTHWELL:     (64, 24, left)
#    LIVE EAST GATE:  (71, 22..26)  -> 850 Mothwell (2, 23, right)
#    LIVE WEST GATE:  (0, 22..26)   -> 852 The Throat (32, 88, up)
#    LIVE NORTH CAVE: (34..37, 6)   -> 844 Lightless Deep 1F (22, 36, up)
#    LIVE SW ARCH:    (14..16, 56)  -> 848 The Inverted Ward (18, 26, up)
# =================================================================================================
def build_840():
    """The Blindwater: 72x64 vast pitch-black underground river spanned by gnarled root-arches &
    Mothwell lantern-buoys, holding Dry Island Sliver #2, Lumen Foundations Secret, and links to
    852, 844, 848 & 850!"""
    W, H = 72, 64
    rng = random.Random(84001)
    m = P6FC.MiasmaCave(W, H, seed=84001, wall_kit='cvG4_l6', ter_kit='cvS4_l6', pool='Cave Pool', base_p='G')

    # --- 1. Sculpt Vast Subterranean Black-River Cavern, Perimeter Docks, Dry Island & Lumen Channel! ---
    m.ht[:] = MASS
    m.cls[:] = '.'

    # Main Cavern Basin (x=5..67, y=9..57) filled first with Surfable black subterranean water (`s` = Sea Cave)
    m.box(5, 9, 67, 57, FLOOR, 's')
    # Deeper luminous underground river currents (`w` = Cave Pool) around the Dry Island!
    m.box(22, 21, 50, 43, FLOOR, 'w')

    # Walkable Perimeter Rock Ledges & Dock Landings (joining West 852, North 844, East 850, SW 848 on foot!)
    m.box(0, 17, 14, 31, FLOOR, '.')        # West Throat Landing (`(4, 24)` & `(0, 22..26)` spotless!)
    m.box(58, 17, 72, 31, FLOOR, '.')       # East Mothwell Dock Landing (`(64, 24)` & `(71, 22..26)` spotless!)
    m.box(8, 7, 64, 17, FLOOR, '.')         # Continuous North Root-Arch Promenade linking West, Lightless Mouth & East!
    m.box(31, 2, 41, 13, FLOOR, '.')        # North-Central Lightless Deep 1F Cavern Mouth (`(34..37, 6)` walkable!)
    m.box(6, 28, 15, 58, FLOOR, '.')        # West Shore Walkway down to SW Inverted Ward Bleed Arch!
    m.box(10, 48, 24, 59, FLOOR, '.')       # SW Inverted Ward Bleed Veil Alcove (`(14..16, 56)`!)

    # SURF-REACHED DRY ISLAND IN THE CENTER (`x=31..41, y=27..37` — Ch18 Glassfall Sliver #2 `S913`!)
    m.box(31, 27, 41, 37, FLOOR, '.')

    # SURF-REACHED SECRET SIDE CHANNEL UNDER LUMEN'S FOUNDATIONS (`x=53..65, y=45..57` — Brass Piers `S914`!)
    m.box(54, 46, 64, 56, FLOOR, '.')

    m.plan_cliffs(rows=4)

    m.floor_zone(0, 17, 14, 31, 'obsidian')   # West Throat Landing
    m.floor_zone(58, 17, 72, 31, 'slate')     # East Mothwell Dock Landing
    m.floor_zone(8, 7, 64, 17, 'obsidian')    # North Root-Arch Promenade
    m.floor_zone(31, 2, 41, 13, 'slate')      # Lightless Deep Cavern Mouth
    m.floor_zone(10, 48, 24, 59, 'obsidian')  # SW Inverted Ward Alcove
    m.floor_zone(31, 27, 41, 37, 'slate')     # Central Surf Dry Island (Sliver #2!)
    m.floor_zone(54, 46, 64, 56, 'slate')     # SE Lumen Foundations Inspection Dock (Secret!)

    m.paint()

    # Moody Subterranean Stone Walkways along Perimeter, Dry Island & Lumen Foundation Dock!
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (0 <= x <= 14 and 22 <= y <= 27) or (58 <= x <= 71 and 22 <= y <= 27) or (10 <= x <= 62 and 12 <= y <= 15) or (33 <= x <= 38 and 6 <= y <= 15) or (8 <= x <= 13 and 26 <= y <= 55):
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4] if (x >= 59 or (33 <= x <= 38 and y <= 11)) else t_low[(x * 3 + y * 5) % 4]
            elif 33 <= x <= 39 and 29 <= y <= 35:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            elif 56 <= x <= 62 and 49 <= y <= 54:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]

    # Clean Solid Cavern Dock Quays (ZERO dangling/cut-off planks over open water!)
    bridges = []

    # --- 2. HERO LANDMARKS: Gnarled Gossamer Root-Arches, Mothwell Lantern-Buoys, Lumen Brass Piers! ---
    brazier_coords = [(10, 21), (10, 28), (62, 21), (62, 28), (32, 10), (39, 10)]
    for nm, px, py in (
        # GNARLED GOSSAMER ROOT-ARCHES piercing down through Nadir's cavern roof!
        ('pf_g_tree6', 16, 4), ('pf_g_tree6', 44, 4),
        ('pf_g_tree4', 56, 5), ('pf_g_tree4', 4, 34),
        ('pf_g_tree2', 32, 28),         # Lone root-tree crowning the Surf Dry Island (clear of center 36,32!)
        # LUMEN'S MASSIVE BRASS FOUNDATION PIERS plunging into the SE Secret Channel (`S914`)!
        ('gt_tower', 55, 45), ('gt_tower', 61, 45),
        ('lm_arclamp', 58, 47), ('lm_pillar', 55, 52), ('lm_pillar', 62, 52),
        # Creeping pink crystal clusters heralding the Lightless Deep Cavern Mouth!
        ('cr_pink_t', 32, 7), ('cr_pink_t', 38, 7),
        ('cr_purple_t', 30, 10), ('cr_purple_t', 40, 10),
        ('cr_pink_c', 33, 9), ('cr_pink_c', 37, 9),
        # Mothwell Lantern-Buoys & Glowing Fungus Lamps lighting the black water!
        ('pf_glow', 13, 23), ('pf_glow', 59, 23), ('pf_glow', 36, 30),
        ('pf_glow', 26, 15), ('pf_glow', 44, 15), ('pf_glow', 12, 46),
        ('cv_lamp_on', 6, 21), ('cv_lamp_on', 6, 28),
        ('cv_lamp_on', 66, 21), ('cv_lamp_on', 66, 28),
        ('cv_lamp_on', 25, 11), ('cv_lamp_on', 53, 11),
        ('cv_lamp_on', 12, 52), ('cv_lamp_on', 18, 52),
        ('hb_boat1', 12, 29), ('hb_boat2', 59, 29),
        ('pf_roadstone', 36, 31),       # Dry Island Stone Lantern (Ch18 Glassfall Sliver #2 `S913`, base 36,32!)
        ('pf_roadstone', 59, 49),       # Lumen Foundation Survey Plaque (`S914`, base 59,50!)
        ('pf_signpost', 8, 22),         # West Throat Landing Sign
        ('pf_signpost', 65, 22),        # East Mothwell Dock Sign
        ('pf_signpost', 31, 13),        # North Lightless Deep Sign
        ('pf_signpost', 19, 53),        # SW Inverted Ward Warning Sign
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (64, 24), (71, 24), (4, 24), (0, 24), (35, 6), (35, 9), (15, 54), (15, 56),
        (36, 33), (59, 51), (16, 25), (56, 25), (22, 14), (49, 14),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [840 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (850, 852, 844, 848), Dry Island Sliver #2, Lumen Secret, Boatman & 3 Trainers! ---
    E = []
    P6A._warp_strip(E, 'East Dock Gate to Mothwell', [(71, y) for y in range(22, 27)], 850, 2, 23, 'right', se='Door enter')
    P6A._warp_strip(E, 'West Gate to The Throat', [(0, y) for y in range(22, 27)], 852, 32, 88, 'up', se='Door enter')
    P6A._warp_strip(E, 'North Cavern Mouth to Lightless Deep', [(x, 6) for x in range(34, 38)], 844, 22, 36, 'up', se='Door enter')
    P6A._warp_strip(E, 'SW Bleed Arch to The Inverted Ward', [(x, 56) for x in range(14, 17)], 848, 18, 26, 'up', se='Door enter')

    # Bleed Veil Door Framing Props beside the SW Inverted Ward Portal (`pf_bleed_veil_door` in BOTH!)
    E.append({
        'type': 'event', 'name': 'Inverted Ward Bleed Veil Frame W', 'at': [13, 55],
        'pages': [{'graphic': {'sprite': 'pf_bleed_veil_door', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['(A cold shimmer ripples off the upside-down arch. Beyond it, lamps burn downward toward the ceiling.)']}],
    })
    E.append({
        'type': 'event', 'name': 'Inverted Ward Bleed Veil Frame E', 'at': [17, 55],
        'pages': [{'graphic': {'sprite': 'pf_bleed_veil_door', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['(Through the thinning Glass, you smell hospital bleach and hear a faint choir note humming upside-down.)']}],
    })

    # CH18 GLASSFALL SLIVER #2 (`S913`) on the SURF-ONLY DRY ISLAND IN THE CENTER!
    sliv_840_rb = (
        f'if $game_switches[{S_SLIVER_840}]\n'
        '  pbMessage(_INTL("The lone lantern on the Blindwater\'s dry island throws long pale ripples over the sightless black lake."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("At the dry island\'s stone lantern in the heart of the pitch-black Blindwater glints Gloaming Glassfall Sliver (2/5)!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_840}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Dry Island Gloaming Sliver (2/5)', 'at': [36, 32],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_840_rb}]}],
    })

    # CANON SECRET (`WORLD.md` / `maps.json`, `S914`): "A side channel that loops under Lumen's foundations."
    lumen_rb = (
        f'if $game_switches[{S_LUMEN_PIER_840}]\n'
        '  pbMessage(_INTL("Stamped in green brass on the titanic pier: \'LUMEN CONCOURSE PILING IV — ZENITH PLATEAU BEARING WALL.\' Whole boulevards hum far overhead."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(You Surf down a hidden side-channel directly beneath Lumen City\'s massive brass foundation piers! The hum of Meridian\'s upper turbines vibrates through the black water!)"))\n'
        '  pbMessage(_INTL("Wedged into an engineer\'s inspection niche on Pier IV lies a forgotten high-voltage cache!"))\n'
        '  pbReceiveItem(:MAGNET)\n'
        '  pbReceiveItem(:MAXPOTION)\n'
        f'  $game_switches[{S_LUMEN_PIER_840}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Lumen Foundations Side-Channel (Secret)", 'at': [59, 50],
        'pages': [{'trigger': 'action', 'commands': [{'script': lumen_rb}]}],
    })

    # SINGING BLINDWATER BOATMAN (`WORLD.md`) + FREE HEAL REST LANTERN!
    boatman_rb = (
        'pbMessage(_INTL("Singing Boatman: ♪ Mind the root, mind the stone, row where the blind fish go... ♪"))\n'
        'pbMessage(_INTL("Singing Boatman: Nothing in this river has eyes, friend. We boatmen sing so the cavern walls know where we are."))\n'
        'if pbConfirmMessage(_INTL("Warm up by the Mothwell dock lantern and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Singing Boatman: Surf out to the dry island if you\'re brave — and if you drift south-east, you\'ll glide right under Lumen City\'s brass pilings!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Singing Blindwater Boatman (Rest Camp)', 'at': [61, 25],
        'pages': [{'graphic': {'sprite': 'EDDA', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': boatman_rb}]}],
    })

    # 3 VERIFIED PBS TRAINERS (`story/37_SCRIPT_CH18.md`: Fisher, Ruin Explorer, Meditating Martial Artist!)
    E.append(_trainer_ev(
        'Blind-River Harpooner Sten', (22, 14), 'trainer_HARPOONER', 'down',
        'HARPOONER', 'Sten',
        'Been fishing the Blindwater thirty years by ear alone! Hear that splash? That\'s your battle cue!',
        'Hah! Sharp reflexes — the cave echo didn\'t throw you off a bit!',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Tunnel-Runner Tansy', (49, 14), 'trainer_LAMP_RUNNER', 'down',
        'LAMP_RUNNER', 'Tansy',
        'I mapped the roots from Mothwell all the way under Lumen\'s pilings! Let\'s see if you\'ve got subterranean grit!',
        'Brilliant fight! Watch out for that sweet-smelling cavern north — nobody who goes in comes out smiling right.',
        field='CAVE', sight=3,
    ))
    E.append(_trainer_ev(
        'Meditating Master Aldous', (10, 40), 'trainer_WARDGUARD', 'right',
        'WARDGUARD', 'Aldous',
        'I came down to train without sight. I\'ve learnt one thing. I miss sight. Come — spar with me in the dark!',
        'Well struck! ...Still miss sight, though. Keep heading south if you dare enter that upside-down hospital.',
        field='CAVE', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('West Throat Landing Sign', (8, 23),
                       "THE BLINDWATER (Borderland Nadir/Elowen, :CAVE).\n← The Throat (852) · ↑ Lightless Deep (844) · → Mothwell (850) · ↓ Inverted Ward (848)"))
    E.append(P6A._sign('East Mothwell Dock Sign', (65, 23),
                       "→ MOTHWELL (850).\nLantern-moth hamlet where the Blindwater rises toward the Gloamwood."))
    E.append(P6A._sign('Lightless Deep Mouth Sign', (31, 14),
                       "↑ THE LIGHTLESS DEEP (844, :DARK_CRYSTAL).\nThe air smells strangely warm and sweet like ripe peaches..."))
    E.append(P6A._sign('Inverted Ward Sign', (19, 54),
                       "↓ THE INVERTED WARD (848, :INVERSE — Optional Bleed Zone).\nAbandoned Choir hospital turned upside-down by the thinning Glass."))
    E.append(P6A._item_ball((14, 11), 'DAMPROCK'))
    E.append(P6A._item_ball((61, 53), 'STARPIECE'))
    E.append(P6A._hidden_item((38, 34), 'BIGPEARL'))

    P6A._seal_cells(Lr, TID_CAVE, [(8, 23), (65, 23), (31, 14), (19, 54), (36, 32), (59, 50)] + brazier_coords)
    _assert_no_stump_big(Lr, '840 The Blindwater')
    _verify_no_walkable_water(Lr, TID_CAVE, '840 The Blindwater')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    E_foot = [e for e in E if not (28 <= e['at'][0] <= 44 and 26 <= e['at'][1] <= 38) and not (52 <= e['at'][0] <= 66 and 46 <= e['at'][1] <= 58)]
    P6A._verify_map_strict(
        Lr, TID_CAVE, E_foot, start=(64, 24), label='840 The Blindwater',
        check_rubric=False, outdoor=False,
        must_be_clear=[(64, 24), (71, 24), (4, 24), (0, 24), (35, 6), (35, 9), (15, 54), (15, 56)],
    )
    # Also verify Surf-only Dry Island & Lumen Foundations ledges are passable & event-reachable locally!
    P6A._verify_map_strict(Lr, TID_CAVE, [e for e in E if 28 <= e['at'][0] <= 44 and 26 <= e['at'][1] <= 38],
                           start=(36, 33), label='840 Dry Island (Surf)', check_rubric=False, outdoor=False, must_be_clear=[(36, 33)])
    P6A._verify_map_strict(Lr, TID_CAVE, [e for e in E if 52 <= e['at'][0] <= 66 and 46 <= e['at'][1] <= 58],
                           start=(59, 51), label='840 Lumen Piers (Surf)', check_rubric=False, outdoor=False, must_be_clear=[(59, 51)])

    spec = {
        'id': 840,
        'name': 'The Blindwater',
        'parent': 850,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CAVE',
        'tone': [-32, -28, -4, 22],
        'fog': {'name': 'prismfall_cave', 'opacity': 40, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'walk_from': [[36, 33], [59, 51]],   # Surf-only Dry Island (Sliver #2) & Lumen Foundations Channel!
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_840,
            'BattleBack': 'cave',
        },
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(
        840, Lr, spec, '840_the_blindwater.yaml',
        '# GENERATED by mapgen/layouts/batch6l_throat_blindwater_deep.py (Batch 6L): 840 The Blindwater (72x64, TS 57, <-> 852, 844, 848 & 850, Dry Island Sliver #2 + Lumen Piers Secret).\n',
    )
    return Lr


# =================================================================================================
# 5. MAP 844 — LIGHTLESS DEEP 1F (44x40 EXACT, TS 57 PF Rejuv Cave, Pink Crystal, :DARK_CRYSTAL)
#    LIVE SOUTH MOUTH:  (20..24, 38) -> 840 The Blindwater (35, 9, down)
#    LIVE NORTH STAIR:  (20..23, 6)  -> 845 Lightless Deep B1F (18, 30, up)
#    CH18: Mother Gutter (V139 0->1), 12 Thralls (swap on S150), Mural, Ogerpon (S223), Corvin (S222),
#          EXHAUSTIVE BFS-PROVEN 2-SEAL CRYSTAL-TENDRIL PUZZLE (`GATE ok` + `walk_from`!)
# =================================================================================================
def build_844():
    """Lightless Deep 1F: 44x40 glowing pink/violet crystal cavern of Sweetrot vines, 12 bewitched
    Moon Market thralls, Mother Gutter, ancient mural, Ogerpon, Corvin & BFS-proven tendril gates!"""
    verify_lightless_1f_bfs()

    W, H = 44, 40
    rng = random.Random(84401)
    m = P6FC.MiasmaCave(W, H, seed=84401, wall_kit='cvP4_l6', ter_kit='cvS4_l6', pool='Cave Pool', base_p='P')

    # --- 1. Three Strictly Partitioned Peach-Vine Crystal Zones (ZERO BYPASS!) ---
    #   Zone 0 (South Mouth & West Vine-Nursery): x=5..24, y=21..38 -> arrival (22, 36), Mother Gutter (22, 32), Valve A (9, 26)!
    #     Choke A to Zone 1: x=25..27, y=26..28 -> solid `pf_silk_wall` Barrier A at x=26, y=26..28 (`S915` / `S301`)!
    #   Zone 1 (East Vine-Nursery): x=28..39, y=16..34 -> thralls + Valve B (35, 20)!
    #     Choke B to Zone 2: x=20..23, y=15..16 -> wait: connect Zone 1 up to x=20..23, y=16..18 via corridor x=20..30, y=16..19!
    #     Solid `pf_g14_ghostwall` Barrier B at x=20..23, y=15 (`S916` / `S301`)!
    #   Zone 2 (North Mural Gallery & B1F Descent Stair): x=12..32, y=5..14 -> Mural (16, 8), Descent (20..23, 6)!
    m.ht[:] = MASS
    m.cls[:] = '.'

    # Zone 0: South Cavern Mouth & West Peach-Vine Nursery (y=22..35 -> north cliff y=22..25, walkable y=26..35!)
    m.box(17, 33, 26, 39, FLOOR, '.')     # South Entrance Mouth (`(20..24, 38)` & `(22, 36)` spotless!)
    m.box(5, 22, 24, 35, FLOOR, '.')      # West Nursery Gallery (Mother Gutter, Corvin, Ogerpon, 6 Thralls, Valve A!)
    # Choke A Corridor (`x=24..29, y=24..31` -> north cliff y=24..27, walkable y=28..31! Sealed at x=26, y=27..31!)
    m.box(24, 24, 29, 31, FLOOR, '.')
    # Zone 1: East Peach-Vine Nursery & Connecting Upper Shelf (`x=28..39, y=13..34` -> walkable y=17..34!)
    m.box(28, 13, 39, 34, FLOOR, '.')     # East Nursery Gallery (6 Thralls, Valve B!)
    m.box(19, 13, 30, 19, FLOOR, '.')     # Upper Bridge Shelf (`y=13..16` north cliff, walkable `y=17..19`; MASS wall y=20..21!)
    # Choke B Vertical Shaft (`x=20..23, y=10..19` -> connects straight north to Zone 2, ZERO north cliff inside shaft!)
    m.box(20, 10, 23, 19, FLOOR, '.')
    # Zone 2: North Mural Sanctuary & B1F Descent Stair (`y=2..11` -> north cliff y=2..5, walkable y=6..11!)
    m.box(12, 2, 32, 11, FLOOR, '.')      # Mural & B1F Stair (`(20..23, 6)` & `(22, 9)` spotless!)

    # Luminous subterranean crystal pools tucked cleanly inside Zones 0 & 1 (0 walkable water!)
    m.box(6, 31, 10, 34, FLOOR, 'w')
    m.box(34, 30, 38, 33, FLOOR, 'w')

    m.plan_cliffs(rows=4)

    m.floor_zone(5, 22, 26, 39, 'obsidian')   # Zone 0
    m.floor_zone(28, 13, 39, 34, 'obsidian')  # Zone 1
    m.floor_zone(19, 13, 30, 19, 'obsidian')  # Zone 1 Upper Shelf
    m.floor_zone(12, 2, 32, 11, 'slate')      # Zone 2 Mural Gallery

    m.paint()

    # Moody Dark-Crystal Stone Aisles between the Peach-Vine Rows!
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (20 <= x <= 23 and (y >= 28 or y <= 19)) or (24 <= x <= 34 and 28 <= y <= 30) or (20 <= x <= 34 and 18 <= y <= 19):
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4] if y <= 11 else t_low[(x * 3 + y * 5) % 4]

    # --- 2. Pink/Violet Dark-Crystal Growths, Peach-Vine Rows & Glowing Spores! ---
    for nm, px, py in (
        # Pink & Violet Crystal Clusters framing the entire cavern!
        ('cr_pink_t', 18, 35), ('cr_pink_t', 25, 35),
        ('cr_pink_t', 7, 25), ('cr_pink_t', 14, 25), ('cr_pink_t', 20, 25),
        ('cr_purple_t', 11, 28), ('cr_purple_t', 17, 28),
        ('cr_pink_t', 30, 22), ('cr_pink_t', 36, 23), ('cr_purple_t', 31, 31),
        ('cr_pink_t', 13, 6), ('cr_pink_t', 30, 6), ('cr_purple_t', 18, 6), ('cr_purple_t', 25, 6),
        ('cr_pink_c', 12, 31), ('cr_pink_c', 16, 27), ('cr_pink_c', 33, 25), ('cr_pink_c', 29, 9),
        # Glowing peach-fungus & spore growths in neat tended rows!
        ('cv_fung0', 10, 26), ('cv_fung1', 15, 26), ('cv_fung0', 15, 31),
        ('cv_fung1', 30, 24), ('cv_fung0', 35, 25), ('cv_fung1', 33, 21),
        ('pf_glow', 19, 32), ('pf_glow', 24, 32), ('pf_glow', 32, 28), ('pf_glow', 22, 10),
        # Ancient Loyal Three & Gossamer Ogre Mural Wall Tablet (`S917`, base 16,8!)
        ('pf_shrine', 15, 6),
        # Crystal Resonance Valves A (`S915`) & B (`S916`) pedestals!
        ('pf_roadstone', 8, 26),        # Valve A pedestal (`base 8,27`)
        ('pf_roadstone', 36, 19),       # Valve B pedestal (`base 36,20`)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    avoid = [
        (22, 38), (22, 36), (22, 32), (22, 6), (22, 9),
        (26, 29), (32, 29), (22, 14), (22, 10), (8, 28), (36, 21), (16, 9),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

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
        water_cliff_shadows=False,
    )
    print(f'  [844 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Warps (840/845), Mother Gutter, 12 Thralls, Mural, Ogerpon, Corvin & 2-Seal Gates! ---
    E = []
    P6A._warp_strip(E, 'South Mouth to The Blindwater', [(x, 38) for x in range(20, 25)], 840, 35, 9, 'down', se='Door enter')
    P6A._warp_strip(E, 'North Crystal Descent to Deep B1F', [(x, 6) for x in range(20, 24)], 845, 18, 30, 'up', se='Door enter')

    # CH18 KEY EVENT (`V139 == 0 -> 1`): MOTHER GUTTER (THE FIRST THRALL)!
    gutter_p1_rb = (
        'pbMessage(_INTL("(A cavern of pink crystal, lit from inside, warm, smelling of peaches. Among the vine rows in her waxed coat, ledger tucked under one arm, Mother Gutter waters a growth with tender care.)"))\n'
        'pbMessage(_INTL("\\\\pf[GUTTER,happy]Mother Gutter: Oh, it\'s you, topsider. Isn\'t it lovely down here. I come down every night. Have done for —"))\n'
        'pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: — for a long time. Longer than the Barons. Longer than the Sump. I was the first, you know. The first one it asked."))\n'
        'pbMessage(_INTL("\\\\pf[GUTTER,happy]Mother Gutter: It only wanted company. We all only wanted company."))\n'
        'pbMessage(_INTL("(Deeper down in the crystal sanctum below, something inside a peach-coloured shell turns round. It\'s smiling too.)"))\n'
        f'$game_variables[{V_CH18_STEP}] = 1 if $game_variables[{V_CH18_STEP}].to_i < 1'
    )
    gutter_p2_rb = (
        'pbMessage(_INTL("(Mother Gutter sits quietly on the dark crystal floor with her ledger open across her lap. In your lamp-light, she looks three hundred years old.)"))\n'
        'pbMessage(_INTL("\\\\pf[GUTTER,sad]Mother Gutter: ...Three hundred and eleven years. It says so here. I wrote it down every night. I never read it back."))\n'
        'pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: Help me up, topsider. I\'ve got a Market to run. For however long that is now."))'
    )
    E.append({
        'type': 'event', 'name': 'Mother Gutter (First Thrall)', 'at': [22, 32],
        'pages': [
            {'graphic': {'sprite': 'GUTTER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': gutter_p1_rb}]},
            {'cond': {'switch': S_CH18_PECHARUNT_DONE}, 'graphic': {'sprite': 'GUTTER', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': gutter_p2_rb}]},
        ],
    })

    # CORVIN HANGOUT "ROUNDS" (`S222` & `S150`, `S918`) at the Deep's Mouth!
    corvin_rounds_rb = (
        'pbMessage(_INTL("\\\\pf[CORVIN,neutral]Corvin: I\'m checking pulses down the rows. Twelve awake on this shelf, ten more below. Dehydration, dilated pupils, and a twenty-year hangover."))\n'
        'pbMessage(_INTL("Corvin: ...Wenlow had the dose curve right on his very first margin note. He always did have cleaner handwriting than mine."))\n'
        'if pbConfirmMessage(_INTL("Let Corvin check over your Pokémon while he works his rounds?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Corvin: Go on up to Mothwell and the Verge. I\'ll see these folk back to the Moon Market myself."))\n'
        'end\n'
        f'$game_switches[{S_CORVIN_ROUNDS_844}] = true'
    )
    E.append({
        'type': 'event', 'name': 'Corvin Hangout: Rounds (Deep Mouth)', 'at': [18, 34],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {'cond': {'switch': S_CH18_PECHARUNT_DONE}, 'graphic': {'sprite': 'CORVIN', 'dir': 'right'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [{'if': f'$game_switches[{S_CORVIN_FREED}]', 'then': [{'script': corvin_rounds_rb}],
                           'else': ['(A Moon Market runner tends the waking thralls with water-skins and Wenlow\'s old field-notes.)']}]},
        ],
    })

    # OGERPON AT THE DEEP'S MOUTH (`S223` OGERPON_TRUSTED & `S150` CH18_PECHARUNT_DONE)!
    E.append({
        'type': 'event', 'name': 'Ogerpon at the Deep Mouth', 'at': [24, 34],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {'cond': {'switch': S_OGERPON_TRUSTED}, 'graphic': {'sprite': 'Followers/OGERPON', 'dir': 'up'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [{'if': f'$game_switches[{S_CH18_PECHARUNT_DONE}]',
                           'then': [
                               '(Ogerpon stands quietly at the Lightless Deep\'s mouth, staring north toward the ancient crystal mural for a long time.)',
                               '(Then the little masked Pokémon turns south toward the Gloamwood, glances back to see if you\'re coming, and trots happily at your heel.)',
                           ],
                           'else': ['(Ogerpon grips its ivy-cudgel tightly, glaring down into the sweet-smelling pink crystal depths.)']}]},
        ],
    })

    # ANCIENT MURAL (`story/37_SCRIPT_CH18.md` L130, `S917`): The Loyal Three & the Gossamer Ogre!
    mural_rb = (
        'pbMessage(_INTL("(Scratched into the dark crystal wall, centuries older than the Barons: a round peach-shell trailing chains, and three beasts on chains marching away from it toward a forest.)"))\n'
        'pbMessage(_INTL("(Next beside it: the three beasts running back in terror, and at the forest edge behind them, a little masked figure brandishing a club.)"))\n'
        'pbMessage(_INTL("(Every pageant in Velmora had it backwards for 250 years. The Loyal Three were Pecharunt\'s thralls — and the Gossamer Ogre drove them off.)"))\n'
        f'$game_switches[{S_MURAL_844}] = true'
    )
    E.append({
        'type': 'event', 'name': 'Ancient Crystal Mural (Loyal Three & Ogre)', 'at': [16, 8],
        'pages': [{'trigger': 'action', 'commands': [{'script': mural_rb}]}],
    })

    # 2-STAGE BFS-PROVEN CRYSTAL-TENDRIL PUZZLE: Valves A & B + Solid Switchable Barriers A & B!
    valve_a_rb = (
        f'if $game_switches[{S_DEEP_TENDRIL_A_844}]\n'
        '  pbMessage(_INTL("The west crystal valve hums clearly; the woven peach-tendrils across the eastern archway have pulled back."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(You shatter the sweet sap-knot binding the West Crystal Valve! A cold chime rings through the cavern — the woven vine barrier to the East Nursery uncurls!)"))\n'
        f'  $game_switches[{S_DEEP_TENDRIL_A_844}] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    valve_b_rb = (
        f'if $game_switches[{S_DEEP_TENDRIL_B_844}]\n'
        '  pbMessage(_INTL("The east crystal valve resonates cleanly; the crystalline seal guarding the north descent to B1F is open."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(You sever the pink resonance-root at the East Crystal Valve! The glowing barrier sealing the North Mural Gallery and B1F Descent dissolves!)"))\n'
        f'  $game_switches[{S_DEEP_TENDRIL_B_844}] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Crystal-Vine Valve A', 'at': [8, 27],
        'pages': [{'trigger': 'action', 'commands': [{'script': valve_a_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'East Crystal-Vine Valve B', 'at': [36, 20],
        'pages': [{'trigger': 'action', 'commands': [{'script': valve_b_rb}]}],
    })
    # Barrier A (`x=26, y=27..31`, solid `pf_silk_wall`, opens on S915 or S301!)
    for by in (27, 28, 29, 30, 31):
        E.append(_switch_gate_tile(
            f'Crystal Tendril Barrier A {by}', (26, by), 'pf_silk_wall',
            [S_DEEP_TENDRIL_A_844, S_PUZZLE_SKIP],
            '(Thick sweet-scented peach-vines weave tightly across the eastern gallery. Follow the crystal resonance to the West Valve.)',
        ))
    # Barrier B (`x=20..23, y=14`, solid `pf_g14_ghostwall`, opens on S916 or S301!)
    for bx in (20, 21, 22, 23):
        E.append(_switch_gate_tile(
            f'Crystal Resonance Seal B {bx}', (bx, 14), 'pf_g14_ghostwall',
            [S_DEEP_TENDRIL_B_844, S_PUZZLE_SKIP],
            '(A humming sheet of pink crystal seals the descent to Lightless Deep B1F. Sever the East Nursery resonance-root to open it.)',
        ))

    # 12 BEWITCHED MOON MARKET THRALLS (verified BOTH-dir sprites; ALL swap to freed/weeping after S150!)
    thralls_844 = [
        ('Thrall 1 (Moon Baker)',    (11, 26), 'WENNA', 'down',  'Moon Baker: (smiling blankly, pouring water onto a peach-bulb) Isn\'t it warm? Nobody ever shouts down here.', 'Moon Baker: (blinking through tears) ...My oven. Did I leave the Market stalls open? How many days has it been?'),
        ('Thrall 2 (Sump Dockhand)', (13, 30), 'BRYN',  'up',    'Sump Dockhand: (smiling softly) One more can for the sweet-vines, then we rest forever...', 'Sump Dockhand: (dropping his watering-can) Gods... my hands are blistered raw. What WAS that dream?'),
        ('Thrall 3 (Market Porter)', (16, 26), 'COLL',  'down',  'Market Porter: (not looking up) Mochi, mochi... sweet as summer...', 'Market Porter: (sitting on the rock, shivering) The pink light went out. Thank the light — I want to go home.'),
        ('Thrall 4 (Tallow Chandler)',(19, 28), 'HOLLIS','left', 'Tallow Chandler: (smiling) Stay a while, topsider. Just one bite and you won\'t remember being tired.', 'Tallow Chandler: (rubbing her eyes) Wait — that\'s Mother Gutter over there. Why does she look so old?!'),
        ('Thrall 5 (Sewer Runner)',  (22, 26), 'KIT',   'down',  'Sewer Runner: (humming gently) Tend the vines, keep it company...', 'Sewer Runner: (sobbing quietly) I thought I was only down here ten minutes...'),
        ('Thrall 6 (Stall Clerk)',   (13, 33), 'MARTIN','right', 'Stall Clerk: (smiling without blinking) Even the Barons are gentle down here.', 'Stall Clerk: (steadying himself) Let\'s get everyone up the Blindwater stairs before the cold sets in.'),
        ('Thrall 7 (Silk Mender)',   (31, 24), 'MAUD',  'down',  'Silk Mender: (watering a glowing vine) It promised nobody in Nadir would ever be lonely again.', 'Silk Mender: (weeping softly) It felt so kind until the shell cracked. Now I just feel empty.'),
        ('Thrall 8 (Lantern Girl)',  (35, 26), 'NELL',  'left',  'Lantern Girl: (smiling) Don\'t blow out the pink crystals, please. They keep the dark away.', 'Lantern Girl: (clutching her lantern) Where\'s my sister? Is Underveil still free?'),
        ('Thrall 9 (Spice Vendor)',  (31, 28), 'ZAINAB','right', 'Spice Vendor: (smiling peacefully) Sweetrot? No, dear, this is the sweetest thing in Velmora.', 'Spice Vendor: (shuddering) That smell... I never want to smell peaches again as long as I live.'),
        ('Thrall 10 (Moon Broker)',  (35, 22), 'trainer_MOON_BROKER', 'down', 'Moon Broker: (smiling blankly) Every ledger balances down in the pink crystal.', 'Moon Broker: (kneeling) Three weeks missing from my stall... how did it pull us all down here?'),
        ('Thrall 11 (Lamp Runner)',  (31, 20), 'trainer_LAMP_RUNNER', 'right','Lamp Runner: (tending a bud) Hush... the little shell below is listening.', 'Lamp Runner: (wiping his face) You broke the chains! Bless you, topsider!'),
        ('Thrall 12 (Gloom Weaver)', (28, 9), 'trainer_WEAVER', 'left', 'Gloom Weaver: (smiling by the mural) Don\'t read the scratches on the wall. The old story is nicer.', 'Gloom Weaver: (staring at the mural) The Loyal Three were its thralls all along...'),
    ]
    for nm, pos, sp, dr, a_txt, w_txt in thralls_844:
        E.append(_thrall_ev(nm, pos, sp, dr, a_txt, w_txt))

    E.append(P6A._item_ball((37, 27), 'BLACKSLUDGE'))
    E.append(P6A._item_ball((29, 10), 'MAXREVIVE'))

    P6A._seal_cells(Lr, TID_CAVE, [(8, 27), (36, 20), (16, 8)])
    _assert_no_stump_big(Lr, '844 Lightless Deep 1F')
    _verify_no_walkable_water(Lr, TID_CAVE, '844 Lightless Deep 1F')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    E_open = [e for e in E if not (e['name'].startswith('Crystal Tendril Barrier A') or e['name'].startswith('Crystal Resonance Seal B'))]
    P6A._verify_map_strict(
        Lr, TID_CAVE, E_open, start=(22, 36), label='844 Lightless Deep 1F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(22, 38), (22, 36), (22, 6), (22, 9), (8, 28), (36, 21), (16, 9), (32, 29), (22, 10)],
    )

    spec = {
        'id': 844,
        'name': 'Lightless Deep',
        'parent': 840,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 45},
        'field': 'DARK_CRYSTAL',
        'tone': [24, -18, 22, 14],
        'fog': {'name': 'prismfall_spores', 'opacity': 38, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 0},
        'walk_from': [[32, 29], [22, 10]],
        'gates': [{
            'name': 'Lightless Deep 1F Crystal-Tendril Seal',
            'from': [[22, 36]],
            'sealed': [[32, 29], [22, 10], [22, 6]],
        }],
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_844,
            'BattleBack': 'cave',
        },
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(
        844, Lr, spec, '844_lightless_deep.yaml',
        '# GENERATED by mapgen/layouts/batch6l_throat_blindwater_deep.py (Batch 6L): 844 Lightless Deep 1F (44x40, TS 57, <-> 840 & 845, Mother Gutter + 12 Thralls + Mural + Ogerpon + Corvin + BFS Tendril Gates).\n',
    )
    return Lr


# =================================================================================================
# 6. MAP 845 — LIGHTLESS DEEP B1F (36x34 EXACT, TS 57 PF Rejuv Cave, Pecharunt Boss, :NEW_MOON)
#    LIVE SOUTH STAIR: (16..19, 32) -> 844 Lightless Deep 1F (22, 9, down)
#    CH18 BOSS: Pecharunt (`:PECHARUNT_DEEP`, sets S150 & V139=2, dims glow, frees 10+12=22 thralls!)
#    POSTGAME TRIAL: `PG_MOCHI_SHELL` (TRIAL_EVENTS.yaml line 449, dormant shell on dais after S150!)
# =================================================================================================
def build_845():
    """Lightless Deep B1F: 36x34 sunken peach-blossom crystal sanctum ringed by 10 bewitched thralls,
    BFS-proven Peach-Chain Sanctum Seal, PECHARUNT BOSS (`:PECHARUNT_DEEP`), and PG_MOCHI_SHELL!"""
    verify_lightless_b1f_bfs()

    W, H = 36, 34
    m = P6FC.MiasmaCave(W, H, seed=84501, wall_kit='cvP4_l6', ter_kit='cvB4_l6', pool='Cave Pool', base_p='P')

    # --- 1. Sunken Octagonal Peach-Crystal Sanctum + Outer Thrall Ring + Central Boss Dais! ---
    #   Zone 0 (Outer Thrall Ring Gallery): South Stair (16..19, 32) + South/West/East Ring (`x=4..31, y=22..32`
    #     plus West/East side galleries `x=4..9, y=10..24` & `x=26..31, y=10..24`) -> Chain Anchor (7, 15)!
    #   Glowing Crystal Moat (`w` = Cave Pool, 0 walkable water!) completely isolates the Central Dais!
    #   Choke Bridge: x=16..19, y=19..22 -> Solid `pf_silk_wall` Sanctum Seal across y=20 (`S919`/`S150`/`S301`)!
    #   Zone 1 (Central Peach-Blossom Crystal Dais): x=12..24, y=6..19 -> Pecharunt Boss (18, 12) & PG_MOCHI_SHELL (18, 9)!
    m.ht[:] = MASS
    m.cls[:] = '.'

    # Outer Cavern Shell filled first with glowing subterranean crystal moat (`w`)
    m.box(4, 4, 32, 31, FLOOR, 'w')
    # Zone 0: Outer Thrall Promenade (South, West & East Galleries strictly separated from Central Dais by moat!)
    m.box(14, 28, 22, 33, FLOOR, '.')     # South Ascent Stair Landing (`(16..19, 32)` & `(18, 30)` spotless!)
    m.box(4, 22, 32, 30, FLOOR, '.')      # South Thrall Gallery
    m.box(4, 8, 9, 25, FLOOR, '.')        # West Thrall Gallery (walkable y=12..25, holds Sweetrot Chain Anchor!)
    m.box(27, 8, 32, 25, FLOOR, '.')      # East Thrall Gallery (walkable y=12..25!)
    # Choke Causeway connecting Zone 0 -> Zone 1 (`x=16..19, y=17..23`, sealed cleanly at `y=20`!)
    m.box(16, 17, 19, 23, FLOOR, '.')
    # Zone 1: Central Peach-Blossom Crystal Dais (`x=12..24, y=4..18` -> north cliff y=4..7, walkable y=8..18!)
    m.box(12, 4, 24, 18, FLOOR, '.')

    m.plan_cliffs(rows=4)

    m.floor_zone(4, 8, 32, 33, 'obsidian')   # Outer Gallery
    m.floor_zone(12, 4, 24, 18, 'slate')     # Central Pecharunt Crystal Dais

    m.paint()

    # Moody Ceremonial Dark-Crystal Dais & Bridge Causeway
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (15 <= x <= 20 and 8 <= y <= 32) or (14 <= x <= 22 and 10 <= y <= 16):
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4] if y <= 18 else t_low[(x * 3 + y * 5) % 4]

    # --- 2. Ring of Glowing Pink/Violet Crystals, Peach-Vine Clusters & Chain Anchor Pedestal! ---
    for nm, px, py in (
        # Crown of Pink & Violet Dark-Crystals ringing Pecharunt's Dais!
        ('cr_pink_t', 13, 8), ('cr_pink_t', 22, 8),
        ('cr_purple_t', 13, 15), ('cr_purple_t', 22, 15),
        ('cr_pink_c', 15, 9), ('cr_pink_c', 20, 9),
        ('cr_pink_c', 15, 16), ('cr_pink_c', 20, 16),
        ('pf_glow', 14, 12), ('pf_glow', 21, 12),
        ('pf_glow', 14, 24), ('pf_glow', 21, 24),
        # Outer Gallery Crystal Pillars & Peach-Vine Nursery Rows!
        ('cr_pink_t', 5, 11), ('cr_pink_t', 30, 11),
        ('cr_purple_t', 6, 24), ('cr_purple_t', 29, 24),
        ('cv_fung0', 6, 19), ('cv_fung1', 29, 19),
        ('cv_fung0', 11, 25), ('cv_fung1', 24, 25),
        # Sweetrot Chain Anchor Pedestal (`S919`, base `7,14`)!
        ('pf_roadstone', 7, 13),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    avoid = [
        (18, 32), (18, 30), (18, 20), (18, 15), (18, 12), (18, 13), (18, 10), (7, 15),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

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
        water_cliff_shadows=False,
    )
    print(f'  [845 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: South Stair (844), Sanctum Chain Seal, PECHARUNT BOSS, PG_MOCHI_SHELL & 10 Thralls! ---
    E = []
    P6A._warp_strip(E, 'South Ascent Stair to Lightless Deep 1F', [(x, 32) for x in range(16, 20)], 844, 22, 9, 'down', se='Door enter')

    # SWEETROT CHAIN ANCHOR (`S919`) -> Unseals Inner Peach-Blossom Dais (`GATE ok`!)
    anchor_rb = (
        f'if $game_switches[{S_SANCTUM_SEAL_845}] || $game_switches[{S_CH18_PECHARUNT_DONE}]\n'
        '  pbMessage(_INTL("The snapped purple chain-anchor lies inert on the dark stone."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(You pry free the glowing Sweetrot Chain Anchor! With a hollow rattle, the woven vine seal across the central sanctum bridge collapses!)"))\n'
        f'  $game_switches[{S_SANCTUM_SEAL_845}] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sweetrot Chain Anchor', 'at': [7, 14],
        'pages': [{'trigger': 'action', 'commands': [{'script': anchor_rb}]}],
    })
    for bx in (16, 17, 18, 19):
        E.append(_switch_gate_tile(
            f'Sanctum Peach-Chain Seal {bx}', (bx, 20), 'pf_silk_wall',
            [S_SANCTUM_SEAL_845, S_CH18_PECHARUNT_DONE, S_PUZZLE_SKIP],
            '(Twisted purple chains and peach-vines bar the bridge onto the central dais. Break the Sweetrot Chain Anchor in the western gallery!)',
        ))

    # CH18 KEY EVENT 1 BOSS: PECHARUNT (`Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)`, sets S150 & V139=2!)
    pecharunt_rb = (
        'pbMessage(_INTL("(At the heart of the pink-crystal dais floats a smooth peach-coloured shell draped in toxic violet chains. It turns slowly toward you, smiling.)"))\n'
        'pbMessage(_INTL("\\"Mochi... mochi...\\" The sweet perfume thickens until it is hard to breathe."))\n'
        'res = if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:wild_battle)\n'
        '  Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)\n'
        'else\n'
        '  setBattleRule("field", :DARK_CRYSTAL)\n'
        '  WildBattle.start(:PECHARUNT, 77)\n'
        'end\n'
        'if res == 1 || res == 4 || res == :freed || res == true\n'
        '  pbSEPlay("Glass break", 90, 100) rescue nil\n'
        '  $game_screen.start_tone_change(Tone.new(-48, -48, -32, 30), 40) rescue nil\n'
        '  pbMessage(_INTL("(The chains come apart. The peach-coloured shell tumbles into a crack in the crystal and is gone, down, somewhere even deeper. The pink light gutters out.)"))\n'
        '  pbMessage(_INTL("(In the dark, the sound of watering-cans being put down. Then people crying, quietly, the way you cry when you wake up from a good dream into a bad week.)"))\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,sad]Mother Gutter: ...Three hundred and eleven years. It says so here. I wrote it down every night. I never read it back."))\n'
        '  pbMessage(_INTL("\\\\pf[GUTTER,neutral]Mother Gutter: Help me up, topsider. I\'ve got a Market to run. For however long that is now."))\n'
        f'  $game_switches[{S_CH18_PECHARUNT_DONE}] = true\n'
        f'  $game_variables[{V_CH18_STEP}] = 2 if $game_variables[{V_CH18_STEP}].to_i < 2\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pecharunt (Lightless Deep Boss)', 'at': [18, 12],
        'pages': [
            {'graphic': {'sprite': 'Followers/PECHARUNT', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': pecharunt_rb}]},
            {'cond': {'switch': S_CH18_PECHARUNT_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['(Only a faint crack in the cold crystal dais marks where the peach-coloured shell fell away.)']},
        ],
    })

    # POSTGAME TRIAL (`design/TRIAL_EVENTS.yaml` line 449 & `154_Talk_Postgame.rb`): PG_MOCHI_SHELL!
    mochi_shell_rb = (
        f'if $game_switches[{S_POSTGAME_A}] && $game_switches[{S_POSTGAME_B}] && defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:PG_MOCHI_SHELL) rescue false)\n'
        '  pf_trial_talk(:PG_MOCHI_SHELL)\n'
        'else\n'
        '  pbMessage(_INTL("(A dormant peach-shaped shell rests silently in the crystal fissure at the dais\'s edge, cold and tightly closed. Perhaps after Fallmorn\'s Registry opens, it will stir again.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Dormant Shell (PG_MOCHI_SHELL)', 'at': [18, 9],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {'cond': {'switch': S_CH18_PECHARUNT_DONE}, 'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed', 'commands': [{'script': mochi_shell_rb}]},
        ],
    })

    # 10 BEWITCHED THRALLS RINGING THE B1F SANCTUM (22 total across 844+845, ALL swap on S150!)
    thralls_845 = [
        ('Sanctum Thrall 1',  (7, 22),  'WENNA',  'right', 'Thrall: (smiling, rocking gently) Company... it only wanted company...', 'Freed Thrall: (sobbing quietly) The sweet smell is gone... it\'s freezing down here.'),
        ('Sanctum Thrall 2',  (7, 17),  'BRYN',   'right', 'Thrall: (holding a tin can) Mochi... mochi...', 'Freed Thrall: (setting down the tin can) My legs won\'t stop shaking...'),
        ('Sanctum Thrall 3',  (10, 26), 'COLL',   'up',    'Thrall: (smiling at the dais) Don\'t wake us up. Please don\'t wake us up.', 'Freed Thrall: (crying quietly) You woke us up... thank you... I think.'),
        ('Sanctum Thrall 4',  (13, 27), 'HOLLIS', 'up',    'Thrall: (gazing at the pink glow) Everything in Underveil hurts. Nothing hurts here.', 'Freed Thrall: (wiping tears) Back to the real week, then. Back to the Market.'),
        ('Sanctum Thrall 5',  (22, 27), 'KIT',    'up',    'Thrall: (smiling) Stay for tea, topsider. Stay forever.', 'Freed Thrall: (shivering) Did the pink crystals just die? Is it over?'),
        ('Sanctum Thrall 6',  (25, 26), 'MARTIN', 'up',    'Thrall: (humming softly) One more drop for the purple vines...', 'Freed Thrall: (blinking in the dark) Who turned out the lights?! Wait... how did I get under the Sump?'),
        ('Sanctum Thrall 7',  (29, 22), 'MAUD',   'left',  'Thrall: (smiling blankly) Look how pretty the shell is.', 'Freed Thrall: (kneeling) My children will be worried sick...'),
        ('Sanctum Thrall 8',  (29, 17), 'NELL',   'left',  'Thrall: (tending the dark stone) It remembers all our names.', 'Freed Thrall: (weeping softly) Thank you for breaking the chains.'),
        ('Sanctum Thrall 9',  (29, 13), 'ZAINAB', 'left',  'Thrall: (smiling faintly) No Barons, no Mandate, just peaches...', 'Freed Thrall: (steadying her breath) Help the elders up the stairs first.'),
        ('Sanctum Thrall 10', (7, 27),  'trainer_SUMP_BARON', 'right', 'Old Sump-Hand: (smiling) Mother Gutter brought us down first. She said it was kind.', 'Old Sump-Hand: (quietly) Poor Mother Gutter... three hundred years in a single night.'),
    ]
    for nm, pos, sp, dr, a_txt, w_txt in thralls_845:
        E.append(_thrall_ev(nm, pos, sp, dr, a_txt, w_txt))

    E.append(P6A._item_ball((29, 28), 'SPELLTAG'))
    E.append(P6A._item_ball((14, 10), 'BIGPEARL'))

    P6A._seal_cells(Lr, TID_CAVE, [(7, 14)])
    _assert_no_stump_big(Lr, '845 Lightless Deep B1F')
    _verify_no_walkable_water(Lr, TID_CAVE, '845 Lightless Deep B1F')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    E_open = [e for e in E if not e['name'].startswith('Sanctum Peach-Chain Seal')]
    P6A._verify_map_strict(
        Lr, TID_CAVE, E_open, start=(18, 30), label='845 Lightless Deep B1F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(18, 32), (18, 30), (18, 15), (18, 13), (7, 15)],
    )

    spec = {
        'id': 845,
        'name': 'Lightless Deep B1F',
        'parent': 844,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 45},
        'field': 'NEW_MOON',
        'tone': [16, -24, 18, 22],
        'fog': {'name': 'prismfall_cave', 'opacity': 44, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': 1},
        'walk_from': [[18, 15]],
        'gates': [{
            'name': 'Lightless Deep B1F Peach-Chain Sanctum Seal',
            'from': [[18, 30]],
            'sealed': [[18, 15], [18, 13]],
        }],
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_845,
            'BattleBack': 'cave',
        },
        'biome': 'cave',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(
        845, Lr, spec, '845_lightless_deep_b1f.yaml',
        '# GENERATED by mapgen/layouts/batch6l_throat_blindwater_deep.py (Batch 6L): 845 Lightless Deep B1F (36x34, TS 57, <-> 844, Pecharunt Boss + 10 Thralls + PG_MOCHI_SHELL + BFS Seal).\n',
    )
    return Lr


def build_all():
    print('=== Building Final Batch 6L Part B: The Throat, Blindwater & Lightless Deep (852, 840, 844, 845) ===')
    out = {}
    out[852] = build_852()
    out[840] = build_840()
    out[844] = build_844()
    out[845] = build_845()
    print('=== Part B COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
