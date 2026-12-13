#!/usr/bin/env python3
"""mapgen/layouts/batch6k_darkglass_stonesleep.py — Act IV Batch 6K (Part B):
Darkglass Mine 1F, Darkglass Mine B1F & Stonesleep
(3 Grand v2 Maps: 784 Darkglass Mine 1F, 785 Darkglass Mine B1F, 788 Stonesleep).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 784 Darkglass Mine 1F (56x50, TS 57 PF Rejuv Cave, Obsidian & Fused-Glass Mine Shafts, :DARK_CRYSTAL):
      * EXACT INBOUND LANDING from 363 Cragholm Lift Galleries: `(22, 37, up)` spotless!
      * LIVE West Lift-Seam Passage `(14, 36..38)` -> `363 Cragholm - Lift Galleries (39, 45, up)`!
      * LIVE South Headframe Lift `(21..23, 46)` <-> `780 The Jawbone Ridge (48, 16, down)`!
      * LIVE North Deep-Shaft Lift `(26..28, 9)` <-> `785 Darkglass Mine B1F (27, 45, up)`!
      * 4-row obsidian-crystal cavern walls (`cvS4_k6`, `cvB4_k6`), `Cave Pool` reflective sumps (0 walkable water!),
        iron-grate & timber mine-cart bridges casting `depthkit` shadows, mine rails, shot-out & amber work-lamps,
        Refugee Miner Rest Lantern (free heal!), verified PBS Directorate Officer `[MERIDIAN_DIRECTORATE, Grane]`,
        & EXHAUSTIVE BFS-PROVEN 2-BLAST-DOOR MINE PUZZLE (`S897` Breaker A -> solid sprite Blast Door A;
        `S898` Hoist Lever B -> solid sprite Blast Door B to B1F; honors `S301`, proves `GATE ok` + `walk_from`!).
  - 785 Darkglass Mine B1F (56x50, TS 57 PF Rejuv Cave, Deep Fused-Glass Gallery Core, :DARK_CRYSTAL):
      * LIVE South Deep-Shaft Ascent `(26..28, 47)` <-> `784 Darkglass Mine 1F (27, 11, down)`!
      * 4-row dark-glass cathedral walls (`cvS4_k6`, `cvB4_k6`), concentric `Cave Pool` black-mirror moat
        (0 walkable water!), riveted iron-grate bridges casting `depthkit` shadows, verified PBS Directorate Officer
        `[MERIDIAN_DIRECTORATE, Tull]`, EXHAUSTIVE BFS-PROVEN 2-CIRCUIT DARKGLASS VAULT PUZZLE (`S899` Relay A ->
        solid sprite Bulkhead A; `S900` Fuse Box B -> solid sprite Vault Door B to North Darkglass Gallery;
        honors `S301`, proves `GATE ok` + `walk_from`!), Quick-Return Lift Shortcut!
      * **CH14 RAID CLIMAX**: Professor **Larch** backed against the dark-glass wall, Director **Helene Marchetti**
        + Mega Houndoom (`TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1)`, `:DARK_CRYSTAL`, `:ch14_marchetti`
        evidence choice, sets `S139` & `V135=10`!), & Canon Hidden Z-Crystal **`FAIRIUMZ`** (`TRIAL_EVENTS.yaml`,
        `badges >= 13`, *"a pink glint under the shot-out lamps"*)!
  - 788 Stonesleep (60x50, TS 56 PF Rejuv Shore, Ancient Quiet Petrified-Basalt Basin, :BLEED):
      * LIVE North Rim Trail `(28..32, 0)` <-> `780 The Jawbone Ridge (78, 54, up)`!
      * LIVE West Collapse Tunnel `(0, 23..27)` <-> `783 Duneholt Undersands (50, 26, left)`!
      * 5-row sandstone & dark-basalt ring-cliffs (`sdc5_k6`, `rw5_k6`) enclosing a sunlit-silver ancient seabed
        (`Sand shore` + `Ocean` dream-tide pools, 0 walkable water!), half-buried giant skeletons & petrified ruins,
        **CANON POSTGAME `TRIAL_EVENTS.yaml` BRAILLE MONOLITH (`PG_SAHAR_MONOLITH`) & WEST ROCK CHAMBER
        (`PG_REGI_ROCK`)** + 5 Braille Network Steles, Ch14 Dig Lab Intern, Bonewright Fossil Relic (`S901`),
        wild fossil grass (`[788]` Land), & awakening fossil Followers!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6k_darkglass_stonesleep.py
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
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6d_waystations as P6D
import batch6f_miasma_fen_caverns as P6FC
from batch6f_ossaria_highlands import _paint_grass_patches
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev
from batch6j_widdershins_kingsmead_barrows import _scatter_canopy_accents

TID_SHORE = 56   # 788 Stonesleep
TID_CAVE = 57    # 784 Darkglass Mine 1F, 785 Darkglass Mine B1F

POS_784 = [0, 19, 2]
POS_785 = [0, 19, 2]
POS_788 = [0, 18, 2]

# Canonical Story Flags (`design/FLAGS.md`)
S_CH14_RAID_DONE = 139
S_POSTGAME_A = 160
S_POSTGAME_B = 270
S_PUZZLE_SKIP = 301
V_CH14_STEP = 135

# Local Batch 6K Part B Switches (strictly >= S897 — verified 0 collisions repo-wide!)
S_MINE1F_BREAKER_A = 897   # 784 Darkglass Mine 1F: West Junction Breaker A (opens East Blast Door A)
S_MINE1F_HOIST_B = 898     # 784 Darkglass Mine 1F: East Hoist Counterweight Lever B (opens North Blast Door B)
S_MINEB1_RELAY_A = 899     # 785 Darkglass Mine B1F: West Directorate Relay A (opens East Bulkhead A)
S_MINEB1_FUSE_B = 900      # 785 Darkglass Mine B1F: East Shot-Lamp Fuse Box B (opens North Darkglass Vault Door B)
S_BONEWRIGHT_788 = 901     # 788 Stonesleep: Bonewright Petrified Tooth Fossil Relic claimed

# Register Prismfall v2 4- and 5-row cliff kits for Batch 6K Part B
for base, rows, name in (
    ('cvS', 4, 'cvS4_k6'),
    ('cvB', 4, 'cvB4_k6'),
    ('sdc', 5, 'sdc5_k6'),
    ('rw', 5, 'rw5_k6'),
):
    if name not in K.KITS and base in K.KITS:
        DK.extend_cliff_rows(base, total_rows=rows, register_as=name)


# =================================================================================================
# PURE-MODEL EXHAUSTIVE BFS PUZZLE & REACHABILITY PROOFS FOR 784 & 785 DARKGLASS MINE
# =================================================================================================
def verify_darkglass_1f_bfs():
    """Exhaustively prove 784 Darkglass Mine 1F 2-Blast-Door Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=South/West Entry & Breaker A, 1=East Obsidian Seam & Hoist Lever B, 2=North Deep-Shaft B1F Lift
    init = (0, 0, 0)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, ba, hb), d = q.popleft()
        if z == 1 and not ba:
            bypass = True
        if z == 2:
            if not (ba and hb):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not ba:
                nxts.append((0, 1, hb))
            if ba:
                nxts.append((1, ba, hb))
        elif z == 1:
            if ba:
                nxts.append((0, ba, hb))
            if not hb:
                nxts.append((1, ba, 1))
            if hb:
                nxts.append((2, ba, hb))
        elif z == 2:
            if hb:
                nxts.append((1, ba, hb))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '784 Darkglass Mine 1F PUZZLE BYPASS!'
    assert min_win is not None, '784 Darkglass Mine 1F UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, ba, hb = q2.popleft()
            nxts = []
            if z == 0:
                if not ba: nxts.append((0, 1, hb))
                if ba: nxts.append((1, ba, hb))
            elif z == 1:
                if ba: nxts.append((0, ba, hb))
                if not hb: nxts.append((1, ba, 1))
                if hb: nxts.append((2, ba, hb))
            elif z == 2:
                if hb: nxts.append((1, ba, hb))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 2 for s in seen) and any(s[0] == 0 for s in seen), f'784 SOFT-LOCK from {st}!'
    print(f'  [784 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


def verify_darkglass_b1f_bfs():
    """Exhaustively prove 785 Darkglass Mine B1F 2-Circuit Vault Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=South Ascent & West Relay A, 1=East Shot-Lamp Gallery & Fuse Box B, 2=North Darkglass Boss Gallery (+ Quick-Return!)
    init = (0, 0, 0)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, ra, fb), d = q.popleft()
        if z == 1 and not ra:
            bypass = True
        if z == 2:
            if not (ra and fb):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not ra:
                nxts.append((0, 1, fb))
            if ra:
                nxts.append((1, ra, fb))
        elif z == 1:
            if ra:
                nxts.append((0, ra, fb))
            if not fb:
                nxts.append((1, ra, 1))
            if fb:
                nxts.append((2, ra, fb))
        elif z == 2:
            if fb:
                nxts.append((1, ra, fb))
            nxts.append((0, ra, fb))  # Quick-return elevator shortcut!
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '785 Darkglass Mine B1F PUZZLE BYPASS!'
    assert min_win is not None, '785 Darkglass Mine B1F UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, ra, fb = q2.popleft()
            nxts = []
            if z == 0:
                if not ra: nxts.append((0, 1, fb))
                if ra: nxts.append((1, ra, fb))
            elif z == 1:
                if ra: nxts.append((0, ra, fb))
                if not fb: nxts.append((1, ra, 1))
                if fb: nxts.append((2, ra, fb))
            elif z == 2:
                if fb: nxts.append((1, ra, fb))
                nxts.append((0, ra, fb))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 2 for s in seen) and any(s[0] == 0 for s in seen), f'785 SOFT-LOCK from {st}!'
    print(f'  [785 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


# =================================================================================================
# 5. MAP 784 — DARKGLASS MINE 1F (56x50, TS 57 PF Rejuv Cave, Obsidian Mine Shafts, :DARK_CRYSTAL)
#    EXACT INBOUND FROM 363 LIFT GALLERIES: (22, 37, up)
#    LIVE WEST LIFT-SEAM:   (14, 36..38) -> 363 Cragholm - Lift Galleries (39, 45, up)
#    LIVE SOUTH HEADFRAME:  (21..23, 46) -> 780 The Jawbone Ridge (48, 16, down)
#    LIVE NORTH DEEP-SHAFT: (26..28, 9)  -> 785 Darkglass Mine B1F (27, 45, up)
# =================================================================================================
def build_784():
    """Darkglass Mine 1F: 56x50 obsidian & fused-glass industrial mine shafts with BFS-proven Blast Doors!"""
    verify_darkglass_1f_bfs()

    W, H = 56, 50
    rng = random.Random(78401)
    m = P6FC.MiasmaCave(W, H, seed=78401, wall_kit='cvS4_k6', ter_kit='cvB4_k6', pool='Cave Pool', base_p='S')

    # --- 1. Three Strictly Partitioned Industrial Mine Shaft Zones (ZERO BYPASS!) ---
    #   Zone 0 (South Headframe & West Lift-Seam Drift): `x=6..28, y=24..46` -> `(22, 37)` & `(22, 44)` spotless!
    #       West Junction Breaker A at `(10, 28)` -> unlocks solid sprite Blast Door A on East Bridge (`x=31, y=31..33`)!
    #   Zone 1 (East Obsidian Seam): `x=34..49, y=18..43` + North Stair Foot (`x=24..36, y=18..23`)!
    #       Directorate Officer Grane + East Hoist Lever B at `(45, 25)` -> unlocks solid sprite Blast Door B (`x=25..28, y=20`)!
    #   Zone 2 (Elevated North Deep-Shaft Shelf, `TER`): `x=16..39, y=5..16`, stair `(25..28, ylip=16 -> lands y=20)`!
    m.ht[:] = MASS
    m.cls[:] = '.'
    m.box(18, 35, 28, 46, FLOOR, '.')     # South Headframe & Cragholm Seam Hub (`(22, 37)` spotless!)
    m.box(6, 24, 28, 40, FLOOR, '.')      # West Lamp-Junction Drift (`(14, 36..38)` West Seam Alcove!)
    m.box(28, 22, 34, 43, FLOOR, 'w')     # Deep Obsidian Mineral Sump dividing Zone 0 from Zone 1!
    m.box(7, 39, 13, 44, FLOOR, 'w')      # SW Sump Pool
    m.box(34, 16, 49, 43, FLOOR, '.')     # East Obsidian Seam (Zone 1)
    m.box(39, 36, 47, 42, FLOOR, 'w')     # SE Sump Pool
    m.box(24, 16, 36, 23, FLOOR, '.')     # North Deep-Shaft Stair Foot (ONLY reached from East Zone 1!)
    m.box(16, 5, 39, 16, TER, '.')        # Elevated North Deep-Shaft Landing (Zone 2)

    # Grand 4-Row Deep-Shaft Stair (`x=25..28, ylip=16 -> lands y=20`!)
    m.stairs(25, 16, w=4, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(18, 35, 28, 46, 'plaza')
    m.floor_zone(6, 24, 28, 40, 'obsidian')
    m.floor_zone(34, 18, 49, 43, 'slate')
    m.floor_zone(24, 18, 36, 23, 'obsidian')
    m.floor_zone(16, 5, 39, 16, 'plaza')
    m.paint()

    # Mid-Mine Iron-Grate Bridge linking Zone 0 -> Zone 1 (`x=27..35, y=31..33`, gated at `x=31` by Blast Door A!)
    bridges = [P6A._paint_bridge_h(m, 27, 35, 31, 33, style='grate')]

    # Strictly seal mineral sump moat so Zone 0 CANNOT bypass Bridge A (`x=31, y=31..33`)!
    moat = np.zeros((H, W), dtype=bool)
    moat[23:31, 24:34] = True
    moat[34:44, 28:34] = True
    moat[20:28, 20:24] = True
    moat &= (~m.cliff)
    P6A._paint_auto_mask(m, moat, 'Cave Pool', 'pf', cls_char='w')
    m.ht[moat] = 0

    # --- 2. Obsidian Dark-Glass Spires, Mine Rails, Shot-Out Lamps & Deep-Shaft Portal! ---
    brazier_coords = [(19, 44), (25, 44), (15, 28), (43, 28), (23, 13), (31, 13)]
    for nm, px, py in (
        ('pf_minemouth', 26, 6),        # North B1F Deep-Shaft Tunnel (`y=6..8` -> open landing `(26..28, 9)`!)
        ('pf_minemouth', 13, 33),       # West Cragholm Lift-Seam Arch (`y=33..35` -> `(14, 36..38)`!)
        ('cr_purple_t', 22, 9), ('cr_purple_t', 31, 9),
        ('cr_purple_t', 7, 25), ('cr_purple_t', 13, 25),
        ('cr_blue_t', 41, 20), ('cr_purple_t', 47, 20),
        ('cr_grey_c', 18, 31), ('cr_grey_c', 37, 28),
        ('lm_gen', 8, 28), ('lm_gen', 47, 25),            # Industrial Breaker & Hoist Generators!
        ('cv_lamp_on', 20, 40), ('cv_lamp_on', 25, 40),   # Emergency amber work-lamps!
        ('cv_lamp_off', 36, 22), ('cv_lamp_off', 44, 32), # Shot-out lamps hinting at Marchetti's raid!
        ('lm_banner', 38, 19), ('lm_banner', 30, 10),     # Meridian Directorate seizure banners!
        ('pf_signpost', 19, 45),        # Darkglass Mine 1F Survey Notice (base 19,46!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Industrial mine-cart tracks along main drifts (priority-0 ground detail)
    for x in range(18, 28):
        if m.ht[36, x] >= FLOOR and not m.cliff[36, x] and not m.taken[36, x]:
            m.L[1, 36, x] = P1('lm_track_h')
    for x in range(36, 46):
        if m.ht[32, x] >= FLOOR and not m.cliff[32, x] and not m.taken[32, x]:
            m.L[1, 32, x] = P1('lm_track_h')

    for y in range(10, H - 3):
        for x in range(6, W - 6):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (20 <= x <= 29 and (y <= 13 or y >= 35)) and not (27 <= x <= 35 and 30 <= y <= 34):
                    if rng.random() < 0.07:
                        m.L[1, y, x] = P1(rng.choice(('cr_grey_c', 'cr_purple_c')))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (22, 37), (22, 44), (22, 46), (14, 37), (15, 37), (27, 9), (27, 10), (27, 11),
        (27, 12), (27, 16), (27, 20), (25, 20), (26, 20), (28, 20),
        (10, 28), (10, 29), (45, 25), (45, 26), (31, 32), (40, 32),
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
    print(f'  [784 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live 363/780/785 Warps, BFS-Proven Solid Sprite Blast Doors, Grane & Rest Camp! ---
    E = []
    P6A._warp_strip(E, 'West Lift-Seam to Cragholm Galleries', [(14, 36), (14, 37), (14, 38)], 363, 39, 45, 'up', se='Door exit')
    P6A._warp_strip(E, 'South Headframe to Jawbone Ridge', [(21, 46), (22, 46), (23, 46)], 780, 48, 16, 'down', se='Door exit')
    P6A._warp_strip(E, 'North Deep-Shaft to Darkglass Mine B1F', [(26, 9), (27, 9), (28, 9)], 785, 27, 45, 'up', se='Door enter')

    sw_off = int(RC.resolve(np.array([[[P1('lm_junction')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    sw_on = int(RC.resolve(np.array([[[P1('lm_junction_on')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])

    # BREAKER A (Zone 0 West `(10, 28)` -> sets `S897`, opens East Blast Door A!)
    ba_rb = (
        f'if $game_switches[{S_MINE1F_BREAKER_A}]\n'
        '  pbMessage(_INTL("WEST JUNCTION BREAKER — Green indicator steady! East Blast Door A across the sump grate stands retracted."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_flash(Color.new(255, 200, 110, 140), 12)\n'
        f'  $game_switches[{S_MINE1F_BREAKER_A}] = true\n'
        '  pbMessage(_INTL("You throw the West Mine Junction Breaker! Heavy iron bolts thunder back — East Blast Door A across the grate bridge slides open!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Mine Junction Breaker A (West)', 'at': [10, 28],
        'pages': [
            {'graphic': {'tile': sw_off}, 'trigger': 'action', 'commands': [{'script': ba_rb}]},
            {'cond': {'switch': S_MINE1F_BREAKER_A}, 'graphic': {'tile': sw_on}, 'trigger': 'action', 'commands': [{'script': ba_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE BLAST DOOR A across `(31, 31..33)` -> proves `GATE ok`!
    for by in (31, 32, 33):
        E.append({
            'type': 'event', 'name': f'Mine Blast Door A {by}', 'at': [31, by],
            'pages': [
                {'graphic': {'sprite': 'pf_cragholm_timber_door', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['A timber-and-steel blast door seals the eastern mine grate! Throw the West Mine Junction Breaker to retract its bolts.']},
                {'cond': {'switch': S_MINE1F_BREAKER_A}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # HOIST LEVER B (Zone 1 East `(45, 25)` -> sets `S898`, opens North Deep-Shaft Blast Door B!)
    hb_rb = (
        f'if $game_switches[{S_MINE1F_HOIST_B}]\n'
        '  pbMessage(_INTL("DEEP-SHAFT HOIST COUNTERWEIGHT — Locked open! The northern blast gate to Darkglass Mine B1F is clear."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 90) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_shake(4, 4, 16)\n'
        f'  $game_switches[{S_MINE1F_HOIST_B}] = true\n'
        '  pbMessage(_INTL("You release the East Hoist Counterweight! Chains clatter overhead as the North Deep-Shaft Blast Door slides up, clearing the way down to Darkglass Mine B1F!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Deep-Shaft Hoist Lever B (East)', 'at': [45, 25],
        'pages': [
            {'graphic': {'tile': sw_off}, 'trigger': 'action', 'commands': [{'script': hb_rb}]},
            {'cond': {'switch': S_MINE1F_HOIST_B}, 'graphic': {'tile': sw_on}, 'trigger': 'action', 'commands': [{'script': hb_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE BLAST DOOR B across `(25..28, 20)` -> proves `GATE ok`!
    for bx in (25, 26, 27, 28):
        E.append({
            'type': 'event', 'name': f'Deep-Shaft Blast Door B {bx}', 'at': [bx, 20],
            'pages': [
                {'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['A Directorate Mandate blast bulkhead seals the descent stair to Darkglass Mine B1F! Release the East Hoist Counterweight Lever to raise it.']},
                {'cond': {'switch': S_MINE1F_HOIST_B}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # VERIFIED PBS DIRECTORATE OFFICER (`[MERIDIAN_DIRECTORATE, Grane]`, Lv 60-62, Hard/Casual in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Directorate Officer Grane', (40, 32), 'trainer_MERIDIAN_DIRECTORATE', 'left',
        'MERIDIAN_DIRECTORATE', 'Grane',
        'Halt! Darkglass Mine is under Meridian Directorate cordon! Director Marchetti went down to the lower shaft after Professor Larch — nobody follows!',
        'Noted. Your name goes straight onto the Directorate list... go ahead down into the lower shaft if you dare.',
        field='DARK_CRYSTAL', sight=3,
    ))

    # REFUGEE MINER REST LANTERN (FREE FULL HEAL IN ZONE 0!)
    rest_784_rb = (
        'pbMessage(_INTL("Cragholm Lamp-Runner: Bastian sent me to keep one emergency lamp lit in here — the Directorate smashed out every bulb down the Darkglass gallery! Need a quick rest?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP by the emergency miner\'s lamp?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Lamp-Runner: Flip the West Junction Breaker first to open the east grate, then pull the Hoist Lever to unlock the deep shaft!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cragholm Lamp-Runner (Rest Camp)', 'at': [25, 42],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': rest_784_rb}]}],
    })

    # Atmospheric Dark-Crystal Mine Followers, Signs & Collectibles
    E.append(P6A._follower('Seam Sableye', (12, 31), 'SABLEYE', 'right',
                           'A dark-eyed Sableye crouches beside the fused obsidian veins, clutching a black-glass shard.'))
    E.append(P6A._follower('Drift Carbink', (44, 34), 'CARBINK', 'left',
                           'A glowing Carbink reflects faint indigo sparks across the shot-out mine drift.'))
    E.append(P6A._follower('Shaft Glimmora', (32, 12), 'GLIMMORA', 'left',
                           'A crystalline Glimmora unfolds slowly beside the deep-shaft lift to Darkglass B1F!'))
    E.append(P6A._sign('Darkglass Mine 1F Survey Notice', (19, 46),
                       "DARKGLASS MINE 1F (Ossaria, :DARK_CRYSTAL).\n↓ Jawbone Ridge Headframe (780) · ← Cragholm Lift-Seam (363) · ↑ Deep Darkglass Gallery B1F (785)"))
    E.append(P6A._item_ball((14, 26), 'DUSKSTONE'))
    E.append(P6A._item_ball((47, 30), 'FULLRESTORE'))
    E.append(P6A._hidden_item((21, 13), 'BLACKGLASSES'))

    P6A._seal_cells(Lr, TID_CAVE, [(19, 46)] + brazier_coords)
    _assert_no_stump_big(Lr, '784 Darkglass Mine 1F')
    _verify_no_walkable_water(Lr, TID_CAVE, '784 Darkglass Mine 1F')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_sprites_exist(E, '784 Darkglass Mine 1F')
    P6A._check_ruby_syntax(E, '784 Darkglass Mine 1F')
    E_open = [ev for ev in E if not ev.get('name', '').startswith(('Mine Blast Door', 'Deep-Shaft Blast Door'))]
    P6A._verify_map_strict(
        Lr, TID_CAVE, E_open, start=(22, 37), label='784 Darkglass Mine 1F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(22, 37), (22, 44), (22, 46), (14, 37), (27, 9), (27, 11), (31, 32), (26, 20), (40, 33)],
    )

    spec = {
        'id': 784,
        'name': 'Darkglass Mine',
        'parent': 360,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'DARK_CRYSTAL',
        'tone': [-26, -24, -6, 24],
        'fog': {'name': 'prismfall_cave', 'opacity': 28, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_784,
            'BattleBack': 'cave1',
        },
        'walk_from': [[40, 32], [27, 12]],
        'gates': [
            {
                'name': 'Darkglass 1F Dual Blast-Door Lock',
                'from': [[22, 37]],
                'sealed': [[40, 32], [27, 12], [27, 9]],
            },
        ],
        'biome': 'city',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(784, Lr, spec, '784_darkglass_mine.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_darkglass_stonesleep.py (Batch 6K): 784 Darkglass Mine 1F (56x50, TS 57, <-> 363, 780 & 785, BFS 2-Blast-Door Puzzle).\n')
    return Lr


# =================================================================================================
# 6. MAP 785 — DARKGLASS MINE B1F (56x50, TS 57 PF Rejuv Cave, Deep Fused-Glass Gallery, :DARK_CRYSTAL)
#    LIVE SOUTH ASCENT: (26..28, 47) <-> 784 Darkglass Mine 1F (27, 11, down)
#    CH14 RAID BOSS: DIRECTOR HELENE MARCHETTI (`[MERIDIAN_MARCHETTI, Helene, 1]`) + LARCH + `FAIRIUMZ`!
# =================================================================================================
def build_785():
    """Darkglass Mine B1F: 56x50 deep fused-glass cathedral core with Marchetti Ch14 Raid Boss & FAIRIUMZ!"""
    verify_darkglass_b1f_bfs()

    W, H = 56, 50
    rng = random.Random(78501)
    m = P6FC.MiasmaCave(W, H, seed=78501, wall_kit='cvS4_k6', ter_kit='cvB4_k6', pool='Cave Pool', base_p='S')

    # --- 1. Strictly Partitioned 3-Zone Fused-Glass Core (ZERO BYPASS!) ---
    #   Zone 0 (South Ascent & West Sump Gallery): `x=6..30, y=26..47` -> Relay Circuit A at `(10, 30)`!
    #   Zone 1 (East Shot-Lamp Gallery): `x=37..49, y=18..44` + North Vault Stair Foot (`x=24..39, y=18..23`)
    #       (reached ONLY across SE Iron Grate Bridge `x=29..38, y=38..40`, gated at `x=33` by Bulkhead A `S899`!)
    #       Directorate Officer Tull + Vault Fuse Box B at `(45, 25)` -> opens North Vault Door B (`x=25..29, y=20`)!
    #   Zone 2 (Elevated North Darkglass Gallery Boss Dais, `TER`): `x=12..44, y=5..16`, stair `(25..29, ylip=16 -> y=20)`!
    m.ht[:] = MASS
    m.cls[:] = '.'
    m.box(20, 37, 30, 47, FLOOR, '.')     # South Deep-Shaft Ascent (`(27, 45)` & `(26..28, 47)` spotless!)
    m.box(6, 26, 29, 43, FLOOR, '.')      # West Darkglass Sump Gallery
    m.box(30, 23, 37, 46, FLOOR, 'w')     # Deep Dark-Mirror Moat separating Zone 0 from Zone 1!
    m.box(15, 25, 29, 36, FLOOR, 'w')     # Inner Central Dark-Glass Sump Pool
    m.box(37, 16, 49, 44, FLOOR, '.')     # East Shot-Lamp Gallery (Zone 1)
    m.box(24, 16, 39, 23, FLOOR, '.')     # North Vault Stair Foot (ONLY reached from Zone 1 East!)
    m.box(12, 5, 44, 16, TER, '.')        # Elevated North Darkglass Gallery Boss Chamber (Zone 2!)

    # Grand 5-Wide 4-Row Boss Gallery Stair (`x=25..29, ylip=16 -> lands y=20`!)
    m.stairs(25, 16, w=5, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(20, 37, 30, 47, 'plaza')
    m.floor_zone(6, 26, 15, 43, 'obsidian')
    m.floor_zone(37, 18, 49, 44, 'slate')
    m.floor_zone(24, 18, 39, 23, 'obsidian')
    m.floor_zone(12, 5, 44, 16, 'obsidian')  # Black-crystal light-drinking Boss Gallery!
    m.paint()

    # SE Iron-Grate Bridge linking Zone 0 -> Zone 1 (`x=29..38, y=38..40`, gated at `x=33` by Bulkhead A!)
    bridges = [P6A._paint_bridge_h(m, 29, 38, 38, 40, style='grate')]

    # Strictly seal black-mirror moat so ZERO bypass exists around Bulkhead A or Vault Door B!
    moat = np.zeros((H, W), dtype=bool)
    moat[23:38, 29:37] = True
    moat[41:47, 30:37] = True
    moat[21:27, 6:24] = True
    moat &= (~m.cliff)
    P6A._paint_auto_mask(m, moat, 'Cave Pool', 'pf', cls_char='w')
    m.ht[moat] = 0

    # --- 2. Shot-Out Work-Lamp Row, Dark-Crystal Monoliths & Boss Dais! ---
    brazier_coords = [(23, 45), (30, 45), (17, 14), (37, 14)]
    for nm, px, py in (
        # North Darkglass Gallery: Shot-Out Work-Lamp Row (`cv_lamp_off`) flanking Marchetti & Larch!
        ('cv_lamp_off', 19, 10), ('cv_lamp_off', 23, 10),
        ('cv_lamp_off', 31, 10), ('cv_lamp_off', 35, 10),
        ('cv_lamp_off', 34, 12),        # Shot-out lamp with pink glint beneath it (`FAIRIUMZ` Z-Crystal at 34,13!)
        ('cr_purple_t', 14, 8), ('cr_purple_t', 40, 8),
        ('cr_purple_t', 14, 13), ('cr_purple_t', 40, 13),
        ('cr_blue_t', 21, 7), ('cr_blue_t', 33, 7),
        ('cr_grey_c', 18, 12), ('cr_grey_c', 36, 12),
        ('lm_gen', 8, 30), ('lm_gen', 47, 25),            # Relay & Fuse Generators!
        ('cv_lamp_on', 22, 42), ('cv_lamp_on', 29, 42),   # South Ascent Emergency Lamps
        ('cv_lamp_off', 40, 29), ('cv_lamp_off', 45, 35), # Shot-out lamps in East Gallery!
        ('lm_banner', 24, 7), ('lm_banner', 30, 7),
        ('pf_shrine', 15, 10),          # Quick-Return Lift Console (base 15,12!)
        ('pf_signpost', 24, 46),        # B1F Gallery Warning Sign (base 24,47!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    for y in range(10, H - 3):
        for x in range(6, W - 6):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (22 <= x <= 32 and (y <= 15 or y >= 40)) and not (29 <= x <= 38 and 37 <= y <= 41):
                    if rng.random() < 0.07:
                        m.L[1, y, x] = P1(rng.choice(('cr_grey_c', 'cr_purple_c')))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (27, 45), (27, 47), (10, 30), (10, 31), (45, 25), (45, 26), (33, 39), (42, 32),
        (27, 20), (25, 20), (26, 20), (28, 20), (29, 20), (27, 16), (27, 13), (27, 12),
        (27, 11), (27, 8), (27, 9), (34, 13), (34, 14), (15, 13),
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
    print(f'  [785 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live 784 Ascent, BFS Solid Sprite Vault Gates, MARCHETTI BOSS, LARCH & FAIRIUMZ! ---
    E = []
    P6A._warp_strip(E, 'South Ascent to Darkglass Mine 1F', [(26, 47), (27, 47), (28, 47)], 784, 27, 11, 'down', se='Door exit')

    sw_off = int(RC.resolve(np.array([[[P1('lm_junction')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])
    sw_on = int(RC.resolve(np.array([[[P1('lm_junction_on')]]], dtype=np.int32), TID_CAVE)[0, 0, 0])

    # RELAY CIRCUIT A (Zone 0 West `(10, 30)` -> sets `S899`, opens East Blast Bulkhead A!)
    ra_rb = (
        f'if $game_switches[{S_MINEB1_RELAY_A}]\n'
        '  pbMessage(_INTL("WEST DIRECTORATE RELAY — Cut cleanly! East Blast Bulkhead A across the sump grate stands open."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_flash(Color.new(170, 140, 255, 140), 12)\n'
        f'  $game_switches[{S_MINEB1_RELAY_A}] = true\n'
        '  pbMessage(_INTL("You short the Directorate Relay Circuit! Across the black-mirror sump, East Blast Bulkhead A groans open!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Directorate Relay Circuit A (West)', 'at': [10, 30],
        'pages': [
            {'graphic': {'tile': sw_off}, 'trigger': 'action', 'commands': [{'script': ra_rb}]},
            {'cond': {'switch': S_MINEB1_RELAY_A}, 'graphic': {'tile': sw_on}, 'trigger': 'action', 'commands': [{'script': ra_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE BULKHEAD A across `(33, 38..40)` -> proves `GATE ok`!
    for by in (38, 39, 40):
        E.append({
            'type': 'event', 'name': f'Darkglass Bulkhead A {by}', 'at': [33, by],
            'pages': [
                {'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['A locked Directorate bulkhead seals the eastern gallery bridge! Cut the West Directorate Relay Circuit to override it.']},
                {'cond': {'switch': S_MINEB1_RELAY_A}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # FUSE BOX B (Zone 1 East `(45, 25)` -> sets `S900`, opens North Darkglass Gallery Vault Door B!)
    fb_rb = (
        f'if $game_switches[{S_MINEB1_FUSE_B}]\n'
        '  pbMessage(_INTL("VAULT FUSE BOX — Tripped! The North Darkglass Gallery Vault Door is unlocked."))\n'
        'else\n'
        '  pbSEPlay("Switch", 90, 90) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_flash(Color.new(255, 130, 180, 140), 12)\n'
        f'  $game_switches[{S_MINEB1_FUSE_B}] = true\n'
        '  if $game_variables[135].to_i == 9\n'
        '    pbMessage(_INTL("You pull the East Vault Fuse Box! Heavy hydraulic locks hiss open along the North Stair — Professor Larch and Director Marchetti are just ahead!"))\n'
        '  else\n'
        '    pbMessage(_INTL("You pull the East Vault Fuse Box! Heavy hydraulic locks hiss open along the North Stair."))\n'
        '  end\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Darkglass Vault Fuse Box B (East)', 'at': [45, 25],
        'pages': [
            {'graphic': {'tile': sw_off}, 'trigger': 'action', 'commands': [{'script': fb_rb}]},
            {'cond': {'switch': S_MINEB1_FUSE_B}, 'graphic': {'tile': sw_on}, 'trigger': 'action', 'commands': [{'script': fb_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE VAULT DOOR B across `(25..29, 20)` -> proves `GATE ok`!
    for bx in (25, 26, 27, 28, 29):
        E.append({
            'type': 'event', 'name': f'Darkglass Vault Door B {bx}', 'at': [bx, 20],
            'pages': [
                {'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['The Darkglass Gallery blast vault is bolted shut from outside! Trip the Fuse Box in the East Shot-Lamp Gallery to force it open.']},
                {'cond': {'switch': S_MINEB1_FUSE_B}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # VERIFIED PBS DIRECTORATE OFFICER (`[MERIDIAN_DIRECTORATE, Tull]`, Lv 60-62, Hard/Casual in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Directorate Officer Tull', (42, 32), 'trainer_MERIDIAN_DIRECTORATE', 'down',
        'MERIDIAN_DIRECTORATE', 'Tull',
        'Shoot out the rest of the lamps! Nobody reaches the Darkglass Gallery while Director Marchetti takes Professor Larch into custody!',
        'You\'re obstructing a Mandate raid... there\'s a list, and your name is at the top of it.',
        field='DARK_CRYSTAL', sight=3,
    ))

    # CH14 RAID CLIMAX: DIRECTOR HELENE MARCHETTI (`[MERIDIAN_MARCHETTI, Helene, 1]`, `:DARK_CRYSTAL`, Mega Houndoom!)
    # Exact canonical beat (`story/33_SCRIPT_CH14.md` L335-380)!
    marchetti_rb = (
        f'if $game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("(Only shattered lamp-glass and cold black crystal remain where Director Marchetti stood down and ordered the Directorate back to the lifts.)"))\n'
        'else\n'
        '  pbMessage(_INTL("(Black crystal drinks every gleam of light in the gallery. Professor Larch stands backed against the far wall. Between you and her waits Director Helene Marchetti, Houndoom snarling at her heel.)"))\n'
        '  pbMessage(_INTL("Marchetti: Professor Larch is a fugitive under the Mandate. You\'re obstructing. You\'re not under arrest. You\'re under — no. I\'m not saying \'protection\' again. I\'ve stopped believing it."))\n'
        '  pbMessage(_INTL("Marchetti: Fight me or step aside."))\n'
        '  pbSEPlay("Break", 90, 90) rescue nil\n'
        '  $game_screen.start_flash(Color.new(120, 60, 180, 150), 14)\n'
        '  pbMessage(_INTL("(A Directorate trooper shoots out the last work-lamps in a line! The dark crystal hums as both Mega Rings catch the gloom!)"))\n'
        '  setBattleRule("field", :DARK_CRYSTAL)\n'
        '  if TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 1)\n'
        '    pbMessage(_INTL("Marchetti: (recalling Houndoom, breathing hard in the dark) Lights. ...Someone get the lights. Well. That\'s that."))\n'
        '    has_ev = (pfm_has?(:SPLITTER_CASING) rescue false) || (defined?(pf_flag?) && (pf_flag?(:IRONREACH_EVIDENCE) rescue false))\n'
        '    if has_ev\n'
        '      ch = pbMessage(_INTL("Hold out the Skyreach Splitter evidence to Marchetti?"), [_INTL("Show her the evidence"), _INTL("Say nothing")], 1)\n'
        '      if ch == 0\n'
        '        pf_choose(:ch14_marchetti, :show_evidence) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("Marchetti: (reads the MERIDIAN SPECIAL ACCOUNTS stamp twice, going very still) ...I was on those catwalks. I had people on those catwalks."))\n'
        '        pbMessage(_INTL("Marchetti: Keep that. Somewhere dry. — Gallery\'s empty! Pull back to the lifts!"))\n'
        '      else\n'
        '        pf_choose(:ch14_marchetti, :none) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("Marchetti: You\'re a good fighter in a bad cause, and I\'m the reverse, and we\'re both very tired. Fall back — we\'ll come back with more lamps."))\n'
        '      end\n'
        '    else\n'
        '      ch = pbMessage(_INTL("Confront Marchetti about Meridian Special Accounts?"), [_INTL("Tell her what you saw at Skyreach"), _INTL("Say nothing")], 1)\n'
        '      if ch == 0\n'
        '        pf_choose(:ch14_marchetti, :show_evidence) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("Marchetti: ...I was on those catwalks. I had people on those catwalks. Gallery\'s empty! Pull back to the lifts!"))\n'
        '      else\n'
        '        pf_choose(:ch14_marchetti, :none) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("Marchetti: Fall back. We\'ll come back with more lamps."))\n'
        '      end\n'
        '    end\n'
        f'    $game_switches[{S_CH14_RAID_DONE}] = true\n'
        f'    $game_variables[{V_CH14_STEP}] = 10 if $game_variables[{V_CH14_STEP}].to_i < 10\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Director Helene Marchetti (Ch14 Raid)', 'at': [27, 12],
        'pages': [
            {'graphic': {'sprite': 'MARCHETTI', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': marchetti_rb}]},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['(Shattered lamp glass crunches quietly where Director Marchetti recalled her troopers.)']},
        ],
    })
    E.append({
        'type': 'event', 'name': "Marchetti's Houndoom", 'at': [25, 12],
        'pages': [
            {'graphic': {'sprite': 'Followers/HOUNDOOM', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': ['Houndoom lets out a low, cinder-hot growl across the dark crystal floor!']},
            {'cond': {'switch': S_CH14_RAID_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # PROFESSOR LARCH IN THE NORTH DARKGLASS GALLERY `(27, 8)`!
    larch_785_rb = (
        f'if $game_switches[{S_CH14_RAID_DONE}]\n'
        '  pbMessage(_INTL("Professor Larch: You stood toe-to-toe with a Directorate Mega Ring and won. Bastian says Duneholt\'s well has gone dry — head south to Sahar, then west to Gravenmoor."))\n'
        '  pbMessage(_INTL("Larch: And check beneath those shot-out lamps on the east wall before you leave — something pink is catching the dark crystal."))\n'
        'else\n'
        '  pbMessage(_INTL("Professor Larch: Stay sharp! Marchetti\'s troopers shot the lamps out to turn the field to Dark Crystal — and she wears a Meridian Lattice-glass ring!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch (Darkglass Gallery)', 'at': [27, 8],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': larch_785_rb}]}],
    })

    # CANON HIDDEN Z-CRYSTAL (`TRIAL_EVENTS.yaml` & `Z_MOVES.md`): FAIRIUMZ (`badges >= 13`, under shot-out lamps!)
    # Graphic-less action event on the shot-out lamp tile `(34, 13)` -> STANDON = 0!
    E.append(P6D._z_crystal_event(
        785, (34, 13), 'FAIRIUMZ',
        hint_text='A faint rose-pink glint pulses amid the shattered lamp glass. (Wait until you hold 13 Badges and your ring.)',
        found_text='Beneath the shattered work-lamps gleams a flawless rose-pink Z-Crystal — Fairium Z!',
        done_text='Only cold black-crystal dust lies beneath the shot-out work-lamps now.',
        req_badges=13,
        name='Z-Crystal: FAIRIUMZ',
    ))

    # QUICK-RETURN LIFT CONSOLE `(15, 12)` in Zone 2 -> smooth return to South Ascent `(27, 45)`!
    qret_rb = (
        'if pbConfirmMessage(_INTL("Ride the Emergency Service Lift directly back to the South Ascent Landing?"))\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_player.moveto(27, 45)\n'
        '    $game_player.turn_down\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Quick-Return Service Lift Console', 'at': [15, 12],
        'pages': [{'trigger': 'action', 'commands': [{'script': qret_rb}]}],
    })

    # EMERGENCY FIRST-AID MINER REST CAMP IN ZONE 0 (FREE FULL HEAL BEFORE MARCHETTI!)
    rest_785_rb = (
        'pbMessage(_INTL("Hollow Scout: Thistle held the main lift-shaft above — Larch is pinned in the North Gallery! Let me patch your team up before you face Marchetti!"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP at the Hollow Aid Crate?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Hollow Scout: Cut the West Relay first to open the east bulkhead, then trip the East Fuse Box to breach the Darkglass Vault!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hollow Scout (Aid Camp)', 'at': [24, 43],
        'pages': [{'graphic': {'sprite': 'NPC 12', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': rest_785_rb}]}],
    })

    # Atmospheric Dark-Glass Followers, Sign & Collectibles
    E.append(P6A._follower('Gallery Bisharp', (11, 37), 'BISHARP', 'right',
                           'A sharp-bladed Bisharp stands motionless in the obsidian gloom, reflecting faint violet light.'))
    E.append(P6A._follower('Seam Zweilous', (45, 39), 'ZWEILOUS', 'left',
                           'A watchful Zweilous prowls near the eastern black-mirror sump.'))
    E.append(P6A._follower('Vault Tyranitar', (38, 12), 'TYRANITAR', 'left',
                           'A massive Tyranitar rumbles softly beside the fused-glass crystal spires of B1F!'))
    E.append(P6A._sign('B1F Darkglass Warning Sign', (24, 47),
                       "DARKGLASS MINE B1F (Ossaria, :DARK_CRYSTAL).\n↓ Ascend to Darkglass Mine 1F (784) · ↑ North Darkglass Gallery\n'Two light moves relight the dark crystal!'"))
    E.append(P6A._item_ball((10, 41), 'MAXREVIVE'))
    E.append(P6A._item_ball((46, 33), 'SHADOWBALL' if False else 'DUSKBALL'))
    E.append(P6A._hidden_item((21, 13), 'COMETSHARD'))

    P6A._seal_cells(Lr, TID_CAVE, [(24, 47), (15, 12), (34, 13)] + brazier_coords)
    _assert_no_stump_big(Lr, '785 Darkglass Mine B1F')
    _verify_no_walkable_water(Lr, TID_CAVE, '785 Darkglass Mine B1F')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_sprites_exist(E, '785 Darkglass Mine B1F')
    P6A._check_ruby_syntax(E, '785 Darkglass Mine B1F')
    E_open = [ev for ev in E if not ev.get('name', '').startswith(('Darkglass Bulkhead', 'Darkglass Vault Door'))]
    P6A._verify_map_strict(
        Lr, TID_CAVE, E_open, start=(27, 45), label='785 Darkglass Mine B1F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(27, 45), (27, 47), (33, 39), (42, 33), (27, 20), (27, 13), (27, 9), (34, 14)],
    )

    spec = {
        'id': 785,
        'name': 'Darkglass Mine B1F',
        'parent': 784,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'DARK_CRYSTAL',
        'tone': [-32, -28, -4, 30],
        'fog': {'name': 'prismfall_cave', 'opacity': 32, 'blend': 0, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_785,
            'BattleBack': 'cave1',
        },
        'walk_from': [[42, 32], [27, 13]],
        'gates': [
            {
                'name': 'Darkglass B1F Dual Vault Lock',
                'from': [[27, 45]],
                'sealed': [[42, 32], [27, 13], [27, 9]],
            },
        ],
        'biome': 'city',
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(785, Lr, spec, '785_darkglass_mine_b1f.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_darkglass_stonesleep.py (Batch 6K): 785 Darkglass Mine B1F (56x50, TS 57, <-> 784, Marchetti Ch14 Raid + FAIRIUMZ + BFS Vault).\n')
    return Lr


# =================================================================================================
# 7. MAP 788 — STONESLEEP (60x50, TS 56 PF Rejuv Shore, Petrified-Basalt Fossil Basin, :BLEED)
#    LIVE NORTH RIM:      (28..32, 0)  <-> 780 The Jawbone Ridge (78, 54, up)
#    LIVE WEST COLLAPSE:  (0, 23..27)  <-> 783 Duneholt Undersands (50, 26, left)
#    CANON TRIALS (`TRIAL_EVENTS.yaml`): `PG_SAHAR_MONOLITH`, `PG_REGI_ROCK` + 5 Braille Network Steles!
# =================================================================================================
def build_788():
    """Stonesleep: 60x50 ancient quiet petrified-basalt basin under a sea-dream Bleed sky!"""
    W, H = 60, 50
    rng = random.Random(78801)
    kdict = {1: 'sdc5_k6', 2: 'rw5_k6', 3: 'rw5_k6', 'default': 'sdc5_k6'}
    m = K.RMap(W, H, TID_SHORE, seed=78801, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        's': ('Sand shore', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Amphitheatre Petrified-Basalt Fossil Basin (5-Row Sandstone & Basalt Ring Cliffs!) ---
    # Tier 1 (`ht=1`, Central Ancient Seabed & Braille Monolith Basin, y=14..42)
    # Tier 2 (`ht=2`, North Jawbone Rim Terrace y=0..13, NW Rock Chamber Terrace x=4..22 y=4..16,
    #        NE Petrified Village Ruins Terrace x=38..56 y=4..16 & South Framing Basalt Rim y=42..50!)
    m.ht[:] = 1
    m.ht[0:14, 0:60] = 2          # North Rim & Flanking Sanctuary Terraces (5-row cliff y=14..18!)
    m.ht[42:50, 0:60] = 2         # South Petrified-Basalt Basin Rim
    m.ht[28:42, 48:60] = 2        # East Framing Basalt Buttress
    m.ht[29:42, 0:10] = 2         # SW Framing Basalt Buttress (keeps West Collapse Tunnel `y=23..27` wide open!)

    # Three 5-Row Petrified Basalt Stairways descending into the central ancient seabed!
    m.stairs(28, 13, w=5, n=5, c='g')     # Central North Basin Stair (`ht=2 -> ht=1`, lands y=18!)
    m.stairs(12, 13, w=4, n=5, c='g')     # NW Rock Chamber Stair (`ht=2 -> ht=1`, lands y=18!)
    m.stairs(44, 13, w=4, n=5, c='g')     # NE Petrified Village Stair (`ht=2 -> ht=1`, lands y=18!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Dream-of-the-Sea Bleed Mirage Tide-Pools (`Ocean`, 0 Walkable Water!) ---
    tide = np.zeros((H, W), dtype=bool)
    tide[27:38, 13:23] = True     # SW Ancient Sea-Dream Pool
    tide[27:38, 37:46] = True     # SE Ancient Sea-Dream Pool
    tide &= (~m.cliff)
    P6A._paint_auto_mask(m, tide, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[tide] = 0

    # --- 3. Sculpt Ancient Sand-Seabed Paths, Braille Monolith Ring & Petrified Village Street ---
    road = np.zeros((H, W), dtype=bool)
    road[0:15, 27:34] = True      # North Jawbone Rim Arrival (`(30, 4)` & `(30, 0)` spotless!)
    road[22:29, 0:34] = True      # West Undersands Collapse Tunnel Avenue (`(4, 25)` & `(0, 25)` spotless!)
    road[18:30, 26:35] = True     # Central Braille Monolith Plaza (`(30, 22)` Monolith, `(30, 25)` Sahar!)
    road[22:28, 10:49] = True     # Cross-Basin Fossil Spine Promenade!
    road[8:25, 11:17] = True      # NW West Rock Chamber (`PG_REGI_ROCK`) Approach!
    road[8:25, 43:49] = True      # NE Petrified Village Ruins Approach!
    road[37:42, 18:43] = True     # South Seabed Loop connecting behind the Twin Tide-Pools!

    sand_t = K.V('Sand shore', 'rejuvenation') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = grv_t if m.ht[y, x] == 2 else sand_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = sand_t if ((x * 5 + y * 3) % 4 != 0) else dark_t
            else:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]

    # Twin Bone-Timber Footbridges skirting the ancient sea-dream tide pools!
    bridges = [
        P6A._paint_bridge_h(m, 12, 24, 31, 33, style='fw'),
        P6A._paint_bridge_h(m, 36, 47, 31, 33, style='fw'),
    ]

    # Wild Stonesleep Awakening-Fossil Grass (`[788]` Land encounters, `K.SH_TALL`)!
    grass_rects = [
        (5, 5, 10, 11), (18, 4, 25, 11), (35, 4, 42, 11), (50, 5, 56, 11),
        (5, 19, 10, 21), (17, 19, 24, 21), (36, 19, 42, 21),
        (25, 30, 35, 36), (11, 38, 17, 41), (42, 38, 47, 41),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. Landmarks: Central Braille Monolith, West Rock Chamber, Petrified Ruins & Half-Buried Skeletons! ---
    bldgs = []
    # WEST PETRIFIED ROCK CHAMBER (`PG_REGI_ROCK` at `(12..14, 8)`)!
    P6A._stamp_into(m, W, H, 'pf_minemouth', 12, 6, solid=True, top_rows=2, record_bldg=bldgs)
    # NE PETRIFIED VILLAGE RUINS (`nr_ruin` + Bonewright Fossil Tooth Relic `S901`)!
    P6A._stamp_into(m, W, H, 'nr_ruin', 44, 6, solid=True, top_rows=2, record_bldg=bldgs)
    # Colossal Fossil Arch crowning the North Arrival stair exit cleanly!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 27, 16, solid=False, top_rows=4)

    brazier_coords = [(26, 24), (34, 24), (11, 10), (15, 10), (4, 22), (4, 28)]
    for nm, px, py in (
        # CENTRAL BRAILLE MONOLITH (`PG_SAHAR_MONOLITH`, carved basalt obelisk base `(30, 23)`)!
        ('pf_roadstone', 30, 22),
        # Five Braille Resonance Steles ringing the ancient basin (pointing to Ice, Steel, Eleki, Drago, Gigas)!
        ('pf_roadstone', 24, 22),       # Braille Stele I (Ice — Whalebone Vault 308)
        ('pf_roadstone', 36, 22),       # Braille Stele II (Steel — Cogsworth Core)
        ('pf_roadstone', 24, 28),       # Braille Stele III (Eleki — Static Tunnels)
        ('pf_roadstone', 36, 28),       # Braille Stele IV (Drago — Wyrmscar)
        ('pf_roadstone', 30, 38),       # Braille Stele V (Sixth Door — Aurelia Ruin Vault)
        # Half-buried colossus ribs & petrified columns!
        ('pf_whalebone', 17, 24), ('pf_whalebone', 40, 24),
        ('nr_col', 26, 20), ('nr_col', 34, 20),
        ('nr_colfall', 20, 39), ('nr_colfall', 38, 39),
        ('pf_signpost', 26, 4),         # North Jawbone Rim Sign (base 26,5!)
        ('pf_signpost', 6, 22),         # West Undersands Tunnel Sign (base 6,23!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~tide) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('sk_boulder', 'fw_stone', 'nt_deadtree', 'sk_rock_big'), count=45)
    for y in range(4, H - 3):
        for x in range(3, W - 3):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.08:
                    m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1', 'sk_pebbles')))

    Lr = RC.resolve(m.L, TID_SHORE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (30, 0), (30, 4), (0, 25), (4, 25), (30, 13), (30, 18), (13, 13), (13, 18),
        (45, 13), (45, 18), (30, 24), (30, 25), (13, 8), (13, 9), (45, 9), (30, 39),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SHORE,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [788 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Live 780/783 Warps, CANON PG_SAHAR_MONOLITH & PG_REGI_ROCK, Steles & Fossil Intern! ---
    E = []
    P6A._warp_strip(E, 'North Rim Trail to The Jawbone Ridge', [(x, 0) for x in range(28, 33)], 780, 78, 54, 'up', se='Door enter')
    P6A._warp_strip(E, 'West Collapse Arch to Duneholt Undersands', [(0, y) for y in range(23, 28)], 783, 50, 26, 'left', se='Door enter')

    # CANON TRIAL EVENT (`TRIAL_EVENTS.yaml` & `154_Talk_Postgame.rb`): PG_SAHAR_MONOLITH!
    sahar_mono_rb = (
        f'if $game_switches[{S_POSTGAME_A}] && $game_switches[{S_POSTGAME_B}] && defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:PG_SAHAR_MONOLITH) rescue false)\n'
        '  pf_trial_talk(:PG_SAHAR_MONOLITH)\n'
        'else\n'
        '  pbMessage(_INTL("Professor Sahar: Look at the Braille dots cut into this basalt monolith beneath Stonesleep. The collapse exposed an older layer than even the Electors\' tombs."))\n'
        '  pbMessage(_INTL("Sahar: For now, gather whatever rare fossils wake in this Bleed-basin. Come back after Fallmorn when the sky clears — I think this stone is an invitation."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sahar (Braille Monolith - PG_SAHAR_MONOLITH)', 'at': [30, 25],
        'pages': [{'graphic': {'sprite': 'SAHAR', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sahar_mono_rb}]}],
    })
    # Central Braille Monolith inscription (graphic-less action event on shrine base `(30, 23)`)
    E.append({
        'type': 'event', 'name': 'Stonesleep Central Braille Monolith', 'at': [30, 23],
        'pages': [{'trigger': 'action', 'commands': [
            '(Rows of raised stone dots line the ancient basalt monolith: "SIX DOORS SLEEP IN STONE, ICE, IRON, SPARK, FANG, AND SILENCE. OPEN THREE, THEN TWO, THEN THE LAST.")',
        ]}],
    })

    # CANON TRIAL EVENT (`TRIAL_EVENTS.yaml` & `154_Talk_Postgame.rb`): PG_REGI_ROCK (West Chamber)!
    regirock_rb = (
        'if defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:PG_REGI_ROCK) rescue false)\n'
        '  pf_trial_talk(:PG_REGI_ROCK)\n'
        'else\n'
        '  pbMessage(_INTL("(A sealed basalt chamber carved with Braille dots: \'ROCK WAITS IN THE WEST OF STONESLEEP.\' It hums faintly, awaiting Professor Sahar\'s post-game key.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Rock Chamber (PG_REGI_ROCK)', 'at': [13, 8],
        'pages': [{'trigger': 'action', 'commands': [{'script': regirock_rb}]}],
    })

    # Five Braille Resonance Steles around Stonesleep referencing the full Regi network!
    steles = [
        ((24, 23), 'Braille Stele: Ice Chamber', "BRAILLE TABLET I — 'ICE SLEEPS IN THE WHALEBONE VAULT (308). SEEK THE FAR NORTH WHEN THREE DOORS WAKE.'"),
        ((36, 23), 'Braille Stele: Steel Chamber', "BRAILLE TABLET II — 'STEEL SLEEPS BENEATH COGSWORTH CORE. SEEK THE FOUNDRY HEART WHEN THREE DOORS WAKE.'"),
        ((24, 29), 'Braille Stele: Electromagnet Chamber', "BRAILLE TABLET III — 'SPARK SLEEPS IN THE STATIC TUNNELS. WHEN THE THREE BOW, THE TWINS ANSWER.'"),
        ((36, 29), 'Braille Stele: Dragon-Fang Chamber', "BRAILLE TABLET IV — 'FANG SLEEPS DEEP IN WYRMSCAR. WHEN THE THREE BOW, THE TWINS ANSWER.'"),
        ((30, 39), 'Braille Stele: Sixth Door', "BRAILLE TABLET V — 'THE SIXTH DOOR WAITS IN THE AURELIA RUIN VAULT. ONLY ALL FIVE KEYS MAY TURN IT.'"),
    ]
    for pt, sname, stxt in steles:
        E.append(P6A._sign(sname, pt, stxt))

    # CANON CH14 DIG LAB INTERN (`story/33_SCRIPT_CH14.md` L480) + FREE HEAL REST CAMP!
    intern_rb = (
        'pbMessage(_INTL("Dig Lab Intern: Professor Ostrand says don\'t touch anything that looks at you. Everything looks at you! I\'ve stopped touching things."))\n'
        'if pbConfirmMessage(_INTL("Rest your team at the Dig Lab Campfire while the Bleed-sky flickers?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Intern: All patched up! The fossils in the tall grass here are waking up on their own — Aerodactyl, Tyrantrum, Aurorus, everything!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Dig Lab Intern (Rest Camp)', 'at': [33, 25],
        'pages': [{'graphic': {'sprite': 'trainer_SCIENTIST', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': intern_rb}]}],
    })

    # CANON BONEWRIGHT FOSSIL RELIC (`S901`) in NE Petrified Village Ruins!
    bw_rb = (
        f'if $game_switches[{S_BONEWRIGHT_788}]\n'
        '  pbMessage(_INTL("Only smooth petrified flagstones remain inside the ancient ruin where the fossil tooth rested."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal full", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  pbMessage(_INTL("Half-buried in the petrified doorstep gleams a pristine ancient fossil relic — just what Sahar and Nasrin\'s Dig Lab have been searching for!"))\n'
        '  pbReceiveItem(:OLDAMBER)\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_BONEWRIGHT_788}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Petrified Ruin Fossil Relic', 'at': [45, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': bw_rb}]}],
    })

    # Awakening Fossil Followers, Signs & Collectibles
    E.append(P6A._follower('Awakened Tyrantrum', (21, 10), 'TYRANTRUM', 'down',
                           'A regal Tyrantrum regards you silently from the petrified terrace — blinking once in the sea-dream light!'))
    E.append(P6A._follower('Awakened Aurorus', (39, 10), 'AURORUS', 'down',
                           'A shimmering Aurorus catches rainbow Bleed-ripples across its crystalline sails.'))
    E.append(P6A._follower('Basalt Stonjourner', (16, 25), 'STONJOURNER', 'right',
                           'A towering Stonjourner blends almost perfectly into the standing Braille stones — until it turns to watch you pass!'))
    E.append(P6A._follower('Dream-Sea Relicanth', (25, 32), 'RELICANTH', 'left',
                           'An ancient Relicanth hovers beside the mirrored tide-pool as though the forgotten sea never drained.'))
    E.append(P6A._follower('Basin Aerodactyl', (43, 25), 'AERODACTYL', 'left',
                           'A sharp-winged Aerodactyl perches beside the colossus ribs, eyeing the northern ridge.'))
    E.append(P6A._sign('North Jawbone Rim Sign', (26, 5),
                       "STONESLEEP (Ossaria, :BLEED).\n↑ The Jawbone Ridge (780) · ← Duneholt Undersands Collapse Tunnel (783)\n'A petrified village beneath a sky that dreams of the sea.'"))
    E.append(P6A._sign('West Undersands Tunnel Sign', (6, 23),
                       "← COLLAPSE TUNNEL TO DUNEHOLT UNDERSANDS (783).\nWarm desert air rises from beneath Duneholt's dry well."))
    E.append(P6A._item_ball((8, 12), 'HARDSTONE'))
    E.append(P6A._item_ball((49, 25), 'RAREBONE'))
    E.append(P6A._hidden_item((30, 34), 'STARPIECE'))

    P6A._seal_cells(Lr, TID_SHORE, [(26, 5), (6, 23), (30, 23), (13, 8), (45, 9), (24, 23), (36, 23), (24, 29), (36, 29), (30, 39)] + brazier_coords)
    _assert_no_stump_big(Lr, '788 Stonesleep')
    _verify_no_walkable_water(Lr, TID_SHORE, '788 Stonesleep')
    PG.guard(Lr, TID_SHORE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SHORE, E, start=(30, 4), label='788 Stonesleep',
        check_rubric=False, outdoor=True,
        must_be_clear=[(30, 0), (30, 4), (0, 25), (4, 25), (30, 24), (30, 26), (13, 9), (45, 10)],
    )

    spec = {
        'id': 788,
        'name': 'Stonesleep',
        'parent': 360,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Glassfall Bleed', 'bgs_volume': 50},
        'field': 'BLEED',
        'tone': [-14, -6, 14, 26],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_788,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_SHORE,
        'events': E,
    }
    P6A._write_spec(788, Lr, spec, '788_stonesleep.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_darkglass_stonesleep.py (Batch 6K): 788 Stonesleep (60x50, TS 56, <-> 780 & 783, PG_SAHAR_MONOLITH + PG_REGI_ROCK).\n')
    return Lr


def build_all():
    print('=== Building Batch 6K Part B: Darkglass Mine 1F/B1F & Stonesleep (784, 785, 788) ===')
    out = {}
    out[784] = build_784()
    out[785] = build_785()
    out[788] = build_788()
    print('=== Part B COMPLETE (3/3 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
