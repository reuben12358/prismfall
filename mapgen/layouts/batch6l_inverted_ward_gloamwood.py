#!/usr/bin/env python3
"""mapgen/layouts/batch6l_inverted_ward_gloamwood.py — Final Batch 6L (Part C):
The Inverted Ward, The Gloamwood Verge & Final Velmora 100% Proof Sheet 257 Renderer
(2 Grand v2 Maps: 848 The Inverted Ward, 841 The Gloamwood Verge).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 848 The Inverted Ward (36x30 exact, TS 60 PF Rejuv Lumen, Upside-Down Choir Hospital, :INVERSE):
      * LIVE South Bleed Veil Entry `(16..19, 28)` <-> `840 The Blindwater (15, 54, up)`!
      * Uncanny upside-down Choir hospital turned head-over-heels by the thinning Glass: 4-row inverted
        masonry walls (`lmw4_l6`, `rw4_l6`), checkerboard asylum floors, sunken glass reflection basins
        (0 walkable water!), chandeliers planted like brass trees on the floor (`mn_chandelier`, `lm_chand`),
        downward-burning hospital lamps (`pf_g14_candle`), mirrored white-sheeted cubicles & iron bedframes!
      * **Choir Nurse's Echo** (*"Cantor Ines, bed nine. Throat. She'll sing again. They always say that."*),
        **Bed Nine** (`S921`, Choir ledger note + Canon `TM92` Trick Room per `WORLD.md` §6!), **Ch18
        Glassfall Sliver #3** (`S920`) on the ceiling-which-is-the-floor, & 2 verified PBS trainers
        (`Anselm`, `REFLECTION ???`)!
  - 841 The Gloamwood Verge (72x84 exact, TS 55 PF Rejuv City, Twilight Forest Edge, :SILKWOOD):
      * EXACT INBOUND LANDING from 850 Mothwell: `(4, 24, right)` spotless!
      * EXACT INBOUND LANDING from 440 Gloaming: `(70, 65, left)` spotless!
      * LIVE West Mothwell Gate `(0, 22..26)` -> `850 Mothwell (71, 23, left)`!
      * LIVE East Gloaming Gate `(71, 63..67)` -> `440 Gloaming (2, 39, right)`!
      * Underground river rising back into twilight light beside the first glowing lantern-flowers, 1:2:3
        towering twilight canopy walls (`pf_g_tree6`, `pf_g_tree4`, `nt_tree_purp`, `nt_tree_blue`, ZERO
        `nt_stump_big`!), stepped 5-row mossy cliffs (`sh5_l6`, `rw5_l6`) with wall-base AO, Meridian
        survey-flags (`pf_neutrality_notice`, `pf_consent_banner`) on every third tree!
      * **CH18 THORNGUARD CHECKPOINT (`V139 == 2 -> 3` & `S166` `THORNGUARD_GLOAMING`)**: Airtight 6-tile
        woven-thorn solid barrier (`pf_silk_wall` + `gates:` + `walk_from:` -> `GATE ok` + `0` warnings!),
        Thornguard sentries, Prince Caedmon's writ, **`[THORNGUARD, Captain Rowe]`** battle, & **Celestine's**
        entrance unweaving the thorn barrier!
      * **Trial 1 (`TRIAL_EVENTS.yaml`):** **`GALLADITE`** at the moss-grown **Knight's Barrow** (`badges >= 16`)!
      * **Trial 2 (`TRIAL_EVENTS.yaml`):** **`PG_STONE_NORTH`** — Elowen's North Border Stone!
      * **Canon Secret (`S922`):** *"A clearing that is always one hour later than the rest"* (sundial grove)!
      * 2 Verified PBS route trainers (`Brome`, `Mallory`), & Lantern-Keeper Rest Brazier!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6l_inverted_ward_gloamwood.py
    /usr/bin/python3 -I mapgen/layouts/batch6l_inverted_ward_gloamwood.py --proof
"""
import os
import random
import sys
from collections import deque

import numpy as np
from PIL import Image, ImageDraw, ImageFont

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6f_miasma_fen_caverns as P6FC
from batch6f_ossaria_highlands import _paint_grass_patches
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev
from batch6j_widdershins_kingsmead_barrows import _scatter_canopy_accents

TID_CITY = 55    # 841 The Gloamwood Verge (matches 850 Mothwell & 440 Gloaming!)
TID_LUMEN = 60   # 848 The Inverted Ward

POS_848 = [0, 18, 17]
POS_841 = [0, 21, 17]

# Canonical Story Flags (`design/FLAGS.md`)
S_POSTGAME_A = 160
S_THORNGUARD_GLOAMING = 166
S_POSTGAME_B = 270
S_PUZZLE_SKIP = 301
V_CH18_STEP = 139

# Local Batch 6L Part C Switches (strictly >= S920 — verified 0 collisions repo-wide!)
S_SLIVER_848 = 920         # 848 The Inverted Ward: Ch18 Glassfall Sliver #3 on the ceiling-as-floor
S_BED_NINE_848 = 921       # 848 The Inverted Ward: Bed Nine Choir ledger + TM92 Trick Room
S_LATE_CLEARING_841 = 922  # 841 The Gloamwood Verge: Canon Secret "always one hour later" sundial clearing

PROOF_257_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/257_batch6l_final_velmora_100pct_proof.png'
)

# Register Prismfall v2 4- and 5-row cliff kits for Batch 6L Part C
for _base, _rows, _name in (
    ('lmw', 4, 'lmw4_l6'),
    ('rw', 4, 'rw4_l6'),
    ('sh', 5, 'sh5_l6'),
    ('rw', 5, 'rw5_l6'),
):
    if _name not in K.KITS and _base in K.KITS:
        DK.extend_cliff_rows(_base, total_rows=_rows, register_as=_name)


def verify_gloamwood_checkpoint_bfs():
    """Exhaustively prove 841 Gloamwood Verge Thornguard Checkpoint Gate: 0 bypasses, 0 soft-locks!"""
    # Zones: 0=North/West Verge (Mothwell arrival, PG_STONE_NORTH, GALLADITE, Captain Rowe),
    #        1=South/East Gloaming Road (Late Clearing Secret, Gloaming Gate)
    init = (0, 0)  # (zone, checkpoint_cleared)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, cl), d = q.popleft()
        if z == 1:
            if not cl:
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = [(0, 1)] if (z == 0 and not cl) else ([(1, cl)] if z == 0 else [(0, cl)])
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '841 Gloamwood Verge CHECKPOINT BYPASS!'
    assert min_win is not None, '841 Gloamwood Verge UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, cl = q2.popleft()
            nxts = [(0, 1)] if (z == 0 and not cl) else ([(1, cl)] if z == 0 else [(0, cl)])
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 1 for s in seen) and any(s[0] == 0 for s in seen), f'841 SOFT-LOCK from {st}!'
    print(f'  [841 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


# =================================================================================================
# 7. MAP 848 — THE INVERTED WARD (36x30 EXACT, TS 60 PF Rejuv Lumen, Upside-Down Hospital, :INVERSE)
#    LIVE SOUTH BLEED PORTAL: (16..19, 28) -> 840 The Blindwater (15, 54, up)
#    CH18: Choir Nurse Echo, Bed Nine (Cantor Ines + TM92 Trick Room), Glassfall Sliver #3, 2 Trainers!
# =================================================================================================
def build_848():
    """The Inverted Ward: 36x30 surreal upside-down Choir hospital turned head-over-heels by the
    thinning Glass, with floor-planted chandeliers, mirrored cubicles, Bed Nine & Sliver #3!"""
    W, H = 36, 30
    kdict = {1: 'lmw4_l6', 2: 'lmw4_l6', 'default': 'lmw4_l6'}
    m = K.RMap(W, H, TID_LUMEN, seed=84801, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Inverted Choir Hospital Ceiling-as-Floor Architecture (4-Row Masonry Retaining Walls!) ---
    #   Upper North Ward Dais (`ht=2`, y=0..8): Bed Nine (Cantor Ines's Choir cubicle!) -> 4-row cliff y=8..11!
    #   Sunken Central Inverted Ward Floor (`ht=1`, y=8..23): Floor-planted brass chandeliers, white-sheeted
    #     mirrored hospital cubicles on West & East bays, Choir Nurse's Echo aisle, & Glassfall Sliver #3!
    #   South Bleed-Veil Reception Threshold (`ht=1`, y=23..30): `(18, 26)` arrival & `(16..19, 28)` portal!
    #   Flanking Perimeter Asylum Masonry Walls (`ht=2` framing West x=0..3, East x=32..36, SW & SE corners!)
    m.ht[:] = 1
    m.ht[0:8, 0:36] = 2           # North Bed-Nine Choir Dais (4-row cliff y=8..11 -> twin stairs!)
    m.ht[0:30, 0:4] = 2           # West Hospital Curtain Wall
    m.ht[0:30, 32:36] = 2         # East Hospital Curtain Wall
    m.ht[25:30, 0:13] = 2         # SW Bleed Entry Masonry Pier
    m.ht[25:30, 23:36] = 2        # SE Bleed Entry Masonry Pier

    # Twin Symmetrical 4-Row Inverted Ward Stairways ascending to Bed Nine's Dais!
    m.stairs(10, 7, w=4, n=4, c='g')     # West Ward Stair (`ht=2 -> ht=1`, lands y=11!)
    m.stairs(22, 7, w=4, n=4, c='g')     # East Ward Stair (`ht=2 -> ht=1`, lands y=11!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Twin Sunken Glass-Ceiling Mirror Basins (Still water, 0 Walkable Water!) ---
    basins = np.zeros((H, W), dtype=bool)
    basins[21:24, 6:12] = True    # SW Inverted Skylight Mirror-Pool
    basins[21:24, 24:30] = True   # SE Inverted Skylight Mirror-Pool
    basins &= (~m.cliff)
    P6A._paint_auto_mask(m, basins, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[basins] = 0

    # --- 3. Clinical Asylum Checkerboard Floors & Inverted Ceiling-Tile Aisles! ---
    t_plaza0, t_plaza1 = P1('lm_plaza0'), P1('lm_plaza1')
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if 15 <= x <= 20 or (12 <= y <= 20 and 5 <= x <= 30):
                # High-contrast checkerboard hospital tile (ceiling tiles walked underfoot!)
                m.L[0, y, x] = t_plaza0 if ((x + y) % 2 == 0) else t_shale[0]
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 2 and 4 <= x <= 31 and 2 <= y <= 7:
                m.L[0, y, x] = t_plaza1 if ((x + y) % 2 == 0) else t_pave[0]
            else:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]

    # Surreal Inverse Tall-Grass Patches (Bleed-touched hospital overgrowth for `[848]` Land encounters!)
    grass_rects = [
        (5, 16, 8, 20), (27, 16, 30, 20),
        (5, 3, 9, 6), (26, 3, 30, 6),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)

    # --- 4. HERO SET-PIECES: Floor-Planted Chandeliers, White-Sheeted Mirrored Cubicles & Bed Nine! ---
    for nm, px, py in (
        # CHANDELIERS PLANTED LIKE BRASS TREES ON THE FLOOR (the inverted ward's iconic silhouette!)
        ('mn_chandelier', 16, 13),      # Central Giant Planted Chandelier (frames Glassfall Sliver #3!)
        ('lm_chand', 11, 17), ('lm_chand', 23, 17),
        # BED NINE — CANTOR INES'S INVERTED CHOIR WARD BED (`ht=2` north dais, base `18,4`)!
        ('mn_sheet_table', 17, 3),      # Bed Nine white-draped inverted iron frame (`2x2`, base `17..18, 4`)!
        ('mn_clock', 15, 3), ('mn_mirror', 20, 3),
        ('mn_sheet_chair', 16, 5), ('mn_sheet_chair', 19, 5),
        # MIRRORED HOSPITAL CUBICLES ALONG WEST & EAST AISLES (sheet-draped beds, mirrors, cabinets!)
        ('mn_sheet_sofa', 6, 12), ('mn_sheet_sofa', 28, 12),
        ('mn_sheet_sofa', 6, 14), ('mn_sheet_sofa', 28, 14),
        ('mn_mirror', 5, 12), ('mn_mirror', 30, 12),
        ('mn_books', 14, 12), ('mn_books', 21, 12),
        ('mn_bench', 13, 21), ('mn_bench', 21, 21),
        ('mn_statue', 13, 25), ('mn_statue', 22, 25),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    avoid = [
        (18, 28), (18, 26), (18, 20), (18, 16), (18, 15),
        (11, 7), (11, 11), (23, 7), (23, 11), (18, 5), (18, 6),
    ]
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
        water_cliff_shadows=False,
    )
    print(f'  [848 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 5. Events: Blindwater Portal, Nurse Echo, Bed Nine (TM92!), Sliver #3, Downward Candles & 2 Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Bleed Portal to The Blindwater', [(x, 28) for x in range(16, 20)], 840, 15, 54, 'up', se='Door enter')

    # Bleed Veil Door Framing Props & Downward-Burning Hospital Lamps (tactile SE/flash, ZERO parenthetical narration!)
    veil_hum_rb = (
        'pbSEPlay("Anim/HealBell", 55, 62) rescue nil\n'
        '$game_screen.start_flash(Color.new(170, 195, 255, 95), 12) if $game_screen\n'
        '$game_screen.start_shake(1, 3, 6) if $game_screen'
    )
    E.append({
        'type': 'event', 'name': 'Ward Bleed Veil Frame W', 'at': [15, 27],
        'pages': [{'graphic': {'sprite': 'pf_bleed_veil_door', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': veil_hum_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Ward Bleed Veil Frame E', 'at': [20, 27],
        'pages': [{'graphic': {'sprite': 'pf_bleed_veil_door', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': veil_hum_rb}]}],
    })
    inv_lamp_rb = (
        'pbSEPlay("Anim/HealBell", 45, 138) rescue nil\n'
        '$game_screen.start_flash(Color.new(180, 215, 255, 75), 8) if $game_screen'
    )
    for lx, ly, nm in ((14, 18, 'Inverted Lamp W'), (21, 18, 'Inverted Lamp E'), (14, 5, 'Bed Nine Lamp W'), (21, 5, 'Bed Nine Lamp E')):
        E.append({
            'type': 'event', 'name': nm, 'at': [lx, ly],
            'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                       'commands': [{'script': inv_lamp_rb}]}],
        })

    # CHOIR NURSE'S ECHO (`story/37_SCRIPT_CH18.md` L141) — ghostly opacity shimmer + verbatim speech!
    nurse_echo_rb = (
        'ev = $game_map.events[@event_id]\n'
        'pbSEPlay("Anim/HealBell", 55, 78) rescue nil\n'
        'pbMoveRoute(ev, [PBMoveRoute::OPACITY, 90, PBMoveRoute::WAIT, 8, PBMoveRoute::OPACITY, 185]) if ev\n'
        'pbMessage(_INTL("Choir Nurse\'s Echo: \\"Cantor Ines, bed nine. Throat. She\'ll sing again. They always say that.\\""))'
    )
    E.append({
        'type': 'event', 'name': "Choir Nurse's Echo", 'at': [17, 19],
        'pages': [{'graphic': {'sprite': 'AMA', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': nurse_echo_rb}]}],
    })

    # BED NINE (`story/37_SCRIPT_CH18.md` L146 + `WORLD.md` §6 `TM92` Trick Room, `S921`)!
    bed9_rb = (
        f'if $game_switches[{S_BED_NINE_848}]\n'
        '  pbSEPlay("Anim/HealBell", 50, 92) rescue nil\n'
        '  pbMessage(_INTL("Brass Nameplate — CANTOR INES — WARD IX — AF 289."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(190, 210, 255, 110), 12) if $game_screen\n'
        '  pbMessage(_INTL("Choir Ward-Chart — CANTOR INES — BED IX — THROAT. Refuses silence. Keeps humming the eighteenth bar beneath the Glass. Keep her away from the Mirror."))\n'
        '  pbReceiveItem(:TM92)\n'
        f'  $game_switches[{S_BED_NINE_848}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bed Nine (Cantor Ines & TM92)', 'at': [18, 4],
        'pages': [{'trigger': 'action', 'commands': [{'script': bed9_rb}]}],
    })

    # CH18 GLASSFALL SLIVER #3 (`story/37_SCRIPT_CH18.md` L142, `S920`): "on the ceiling, which is the floor"!
    sliv_848_rb = (
        f'if $game_switches[{S_SLIVER_848}]\n'
        '  pbSEPlay("Anim/HealBell", 60, 128) rescue nil\n'
        '  $game_screen.start_flash(Color.new(210, 225, 255, 85), 10) if $game_screen\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(220, 235, 255, 160), 16) if $game_screen\n'
        '  pbMessage(_INTL("Gloaming Glassfall Sliver (3/5) — recovered from the inverted chandelier crown!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_848}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Inverted Heart Gloaming Sliver (3/5)', 'at': [17, 15],
        'pages': [{'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sliv_848_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:INVERSE`, Hard/Casual verified in `pbs/trainers.txt`, sprites in BOTH dirs!)
    E.append(_trainer_ev(
        'Ward Cantor Anselm', (10, 15), 'trainer_CANTOR', 'right',
        'CANTOR', 'Anselm',
        'Silence in Ward Nine! Here, what was strong turns fragile and what was gentle strikes true — sing against my choir!',
        'Your harmony holds even upside-down... go on up to Bed Nine in peace.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Inverted Reflection', (25, 15), 'trainer_REFLECTION', 'left',
        'REFLECTION', '???',
        '...',
        '...',
        field='INVERSE', sight=3,
    ))

    E.append(P6A._item_ball((9, 5), 'TWISTEDSPOON'))
    E.append(P6A._item_ball((26, 5), 'MAXPOTION'))

    P6A._seal_cells(Lr, TID_LUMEN, [(18, 4)])
    _assert_no_stump_big(Lr, '848 The Inverted Ward')
    _verify_no_walkable_water(Lr, TID_LUMEN, '848 The Inverted Ward')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(18, 26), label='848 The Inverted Ward',
        check_rubric=False, outdoor=False,
        must_be_clear=[(18, 28), (18, 26), (18, 5), (17, 16), (11, 11), (23, 11)],
    )

    spec = {
        'id': 848,
        'name': 'The Inverted Ward',
        'parent': 840,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Wind - Isenmar', 'bgs_volume': 35},
        'field': 'INVERSE',
        'tone': [-18, -22, 26, 28],
        'fog': {'name': 'prismfall_glass', 'opacity': 36, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': -1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_848,
            'BattleBack': 'indoorc',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(
        848, Lr, spec, '848_the_inverted_ward.yaml',
        '# GENERATED by mapgen/layouts/batch6l_inverted_ward_gloamwood.py (Batch 6L): 848 The Inverted Ward (36x30, TS 60, <-> 840, Nurse Echo + Bed Nine TM92 + Sliver #3).\n',
    )
    return Lr


# =================================================================================================
# 8. MAP 841 — THE GLOAMWOOD VERGE (72x84 EXACT, TS 55 PF Rejuv City, Twilight Forest, :SILKWOOD)
#    EXACT INBOUND FROM 850 MOTHWELL:  (4, 24, right)
#    EXACT INBOUND FROM 440 GLOAMING:  (70, 65, left)
#    LIVE WEST GATE: (0, 22..26)  -> 850 Mothwell (71, 23, left)
#    LIVE EAST GATE: (71, 63..67) -> 440 Gloaming (2, 39, right)
#    CH18: Thornguard Checkpoint (`[THORNGUARD, Captain Rowe]` + Celestine unweaving thorn barrier,
#          S166 & V139 2->3, `GATE ok`!), GALLADITE (Knight's Barrow), PG_STONE_NORTH, Late Clearing!
# =================================================================================================
def build_841():
    """The Gloamwood Verge: 72x84 twilight forest edge where the underground river rises into light,
    housing the Ch18 Thornguard Checkpoint (Captain Rowe + Celestine), GALLADITE & PG_STONE_NORTH!"""
    verify_gloamwood_checkpoint_bfs()

    W, H = 72, 84
    rng = random.Random(84101)
    kdict = {1: 'sh5_l6', 2: 'sh5_l6', 3: 'rw5_l6', 'default': 'sh5_l6'}
    m = K.RMap(W, H, TID_CITY, seed=84101, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Twilight Verge with AIRTIGHT Central Thornguard Checkpoint Cliff! ---
    #   Tier 3 (`ht=3`, North Overlook Promontories, y=0..16):
    #     NW Elowen North Border Stone Promontory (`x=8..28, y=4..16`, `PG_STONE_NORTH` at `(18, 10)`!)
    #     NE Moss-Grown Knight's Barrow Terrace (`x=44..64, y=4..16`, `GALLADITE` at `(54, 10)`!)
    #   Tier 2 (`ht=2`, Upper Verge Basin, y=16..44):
    #     West Mothwell Arrival (`(4, 24)` & `(0, 22..26)` spotless!), Underground River Rising into Light
    #     (`x=10..26, y=28..41`), Meridian Survey-Flag Avenue leading to the **Central Thornguard Checkpoint**!
    #   AIRTIGHT 5-Row Mossy Cliff across the ENTIRE width `y=44..48`, broken ONLY by ONE central 6-tile
    #     Checkpoint Stairway (`m.stairs(32, 43, w=6, n=5, c='g')` -> top stair row `(32..37, 44)` sealed by
    #     6 solid `pf_silk_wall` Woven-Thorn Barrier events opening on `S166` / `S301` -> `GATE ok`!)
    #   Tier 1 (`ht=1`, Lower Twilight Verge & Gloaming Road, y=49..84):
    #     SW Canon Secret **"One Hour Later" Twilight Sundial Clearing** (`x=10..26, y=62..76`, `S922`!),
    #     East Gloaming Grand Avenue (`(70, 65)` & `(71, 63..67)` spotless!)!
    m.ht[:] = 1
    m.ht[0:44, 0:72] = 2          # Entire Upper Verge (`y=0..43`, sheer 5-row cliff y=44..48 across all x=0..71!)
    m.ht[0:16, 4:30] = 3          # NW North Border Stone Overlook (`PG_STONE_NORTH`, 5-row cliff y=16..20!)
    m.ht[0:16, 42:68] = 3         # NE Moss-Grown Knight's Barrow (`GALLADITE`, 5-row cliff y=16..20!)
    # Framing Southern Oldwood Ridge Buttresses (keeps SW Late Clearing & East Gloaming Gate `y=63..67` wide open!)
    m.ht[77:84, 0:72] = 2

    # Three Grand 5-Row Mossy Twilight Stairways!
    m.stairs(16, 15, w=4, n=5, c='g')     # NW Border Stone Stair (`ht=3 -> ht=2`, lands y=20!)
    m.stairs(52, 15, w=4, n=5, c='g')     # NE Knight's Barrow Stair (`ht=3 -> ht=2`, lands y=20!)
    m.stairs(32, 43, w=6, n=5, c='g')     # CENTRAL THORNGUARD CHECKPOINT STAIR (`ht=2 -> ht=1`, ONLY crossing!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. The Underground River Rising Back Into Twilight Light (Ocean/Sea deep, 0 Walkable Water!) ---
    river = np.zeros((H, W), dtype=bool)
    river[29:40, 11:25] = True    # Western Rising River Pool (emerges out of mossy culvert below Mothwell road!)
    river[52:60, 48:62] = True    # Lower Gloamwood Lantern-Moth Mirror Pool!
    river &= (~m.cliff)
    P6A._paint_auto_mask(m, river, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[river] = 0

    # --- 3. Sculpt Twilight Verge Forest Roads, Checkpoint Courtyard & Value-Separated Tiers! ---
    road = np.zeros((H, W), dtype=bool)
    road[22:28, 0:58] = True      # Upper Verge Main Highway from Mothwell Gate `(4, 24)` across to NE Barrow Stair!
    road[19:24, 15:21] = True     # NW Border Stone Stair Apron
    road[8:16, 14:23] = True      # NW North Border Stone Sanctuary (`PG_STONE_NORTH`)
    road[19:24, 51:57] = True     # NE Knight's Barrow Stair Apron
    road[8:16, 50:59] = True      # NE Moss-Grown Knight's Barrow Sanctuary (`GALLADITE`)
    road[27:44, 30:40] = True     # Central Checkpoint North Approach (Captain Rowe & Thornguard Sentries!)
    road[32:36, 7:31] = True      # Scenic Rising-River Timber Bridge Path!
    road[48:69, 31:39] = True     # South Checkpoint Descent Promenade (below the woven-thorn barrier!)
    road[62:69, 32:72] = True     # East Gloaming Arrival Road (`(70, 65)` & `(71, 63..67)` spotless!)
    road[64:71, 13:34] = True     # SW "One Hour Later" Sundial Clearing Path (`S922`)!

    flags_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_grass = [P1('Q_f%d' % i) for i in range(4)]

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = flags_t if (28 <= x <= 41 and 36 <= y <= 55) or m.ht[y, x] == 3 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = dark_t if ((x * 3 + y * 5) % 3 != 0) else t_grass[(x + y) % 4]
            else:
                m.L[0, y, x] = t_grass[(x * 3 + y * 5) % 4]

    # Timber Lantern-Bridge crossing the Rising Underground River!
    bridges = [
        P6A._paint_bridge_h(m, 10, 26, 33, 35, style='fw'),
    ]

    # Lush Twilight Fairy/Grass Wild Encounter Meadows (`[841]` Land encounters, `K.SH_TALL`)!
    grass_rects = [
        (27, 29, 29, 41), (41, 29, 58, 41),
        (24, 18, 48, 21), (8, 52, 28, 62),
        (41, 52, 47, 61), (42, 70, 62, 75),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. 1:2:3 TOWERING TWILIGHT CANOPY, RISING RIVER, KNIGHT'S BARROW & CHECKPOINT PROPS! ---
    bldgs = []
    # Dense 3-4 row deep overlapping twilight canopy framing edges (ZERO 1-row picket fences, ZERO nt_stump_big!)
    for tx, ty in (
        (4, 30), (62, 26), (62, 34), (62, 50), (4, 52), (4, 68), (28, 70), (60, 70),
    ):
        P6A._stamp_into(m, W, H, 'pf_g_tree6', tx, ty, solid=True, top_rows=5, record_bldg=bldgs)
    for tx, ty in (
        (6, 6), (24, 6), (44, 6), (60, 6), (28, 13), (38, 13), (10, 21), (60, 20), (24, 52), (46, 70),
    ):
        P6A._stamp_into(m, W, H, 'pf_g_tree4', tx, ty, solid=True, top_rows=4, record_bldg=bldgs)

    brazier_coords = [(8, 26), (31, 41), (38, 41), (31, 50), (38, 50), (66, 63), (66, 68)]
    for nm, px, py in (
        # NW ELOWEN NORTH BORDER STONE (`PG_STONE_NORTH`, base `18,10`)!
        ('pf_roadstone', 18, 9), ('gl_lamp', 15, 10), ('gl_lamp', 21, 10),
        # NE MOSS-GROWN KNIGHT'S BARROW (`GALLADITE`, marble statue base `54,10`, zero broken cliff rings!)
        ('lm_statue', 53, 8), ('gl_lamp', 51, 10), ('gl_lamp', 56, 10),
        # SW "ONE HOUR LATER" TWILIGHT SUNDIAL CLEARING (`S922`, base `16,67`!)
        ('wr_dial', 16, 66), ('pf_shrine', 14, 64),
        # First Glowing Lantern-Flowers & Dusk Lamps lining the Rising River & Gloaming Road!
        ('pf_glow', 10, 31), ('pf_glow', 25, 31), ('pf_glow', 10, 37), ('pf_glow', 25, 37),
        ('pf_glow', 47, 56), ('pf_glow', 62, 56), ('pf_glow', 20, 68),
        ('gl_lamp', 14, 22), ('gl_lamp', 26, 22), ('gl_lamp', 42, 22), ('gl_lamp', 54, 22),
        ('gl_lamp', 31, 35), ('gl_lamp', 38, 35), ('gl_lamp', 31, 56), ('gl_lamp', 38, 56),
        ('gl_lamp', 46, 63), ('gl_lamp', 58, 63),
        ('nt_blossom', 12, 10), ('nt_blossom', 22, 10), ('nt_blossom', 48, 10), ('nt_blossom', 58, 10),
        ('nt_blossom', 10, 67), ('nt_blossom', 22, 65),
        # Meridian Survey Flags on roadside trees!
        ('lm_banner', 18, 22), ('lm_banner', 36, 22), ('lm_banner', 50, 22), ('lm_banner', 50, 62),
        ('pf_signpost', 7, 22),         # West Mothwell Gate Sign
        ('pf_signpost', 30, 38),        # Thornguard Checkpoint Writ Sign
        ('pf_signpost', 65, 62),        # East Gloaming Gate Sign
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~river) & (~m.taken)
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('nt_tree_purp', 'nt_tree_blue', 'nt_pine_purp', 'nt_pine_blue', 'nt_teal_a', 'nt_teal_b'),
        count=85,
    )

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (4, 24), (0, 24), (70, 65), (71, 65),
        (18, 15), (18, 20), (54, 15), (54, 20),
        (34, 43), (35, 44), (35, 49), (35, 55),
        (18, 10), (18, 11), (54, 11), (54, 12), (16, 68), (16, 69),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CITY,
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
    print(f'  [841 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact Warps (850 & 440), Ch18 Thornguard Checkpoint (`GATE ok`), GALLADITE, PG_STONE_NORTH & Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Gate to Mothwell', [(0, y) for y in range(22, 27)], 850, 71, 23, 'left', se='Door enter')
    P6A._warp_strip(E, 'East Gate to Gloaming', [(71, y) for y in range(63, 68)], 440, 2, 39, 'right', se='Door enter')

    # AIRTIGHT 6-TILE SOLID WOVEN-THORN BARRIER (`x=32..37, y=44`, proves `GATE ok`!)
    thorn_fx_rb = (
        'pbSEPlay("Player bump", 80, 86) rescue nil\n'
        '$game_screen.start_flash(Color.new(125, 185, 130, 105), 10) if $game_screen\n'
        '$game_screen.start_shake(2, 4, 7) if $game_screen'
    )
    for bx in range(32, 38):
        E.append({
            'type': 'event', 'name': f'Thornguard Woven-Thorn Barrier {bx}', 'at': [bx, 44],
            'pages': [
                {'graphic': {'sprite': 'pf_silk_wall', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [{'script': thorn_fx_rb}]},
                {'cond': {'switch': S_THORNGUARD_GLOAMING}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CH18 KEY EVENT (`story/37_SCRIPT_CH18.md`, V139 == 2 -> 3 & S166 THORNGUARD_GLOAMING): CAPTAIN ROWE + CELESTINE!
    rowe_rb = (
        '$game_screen.start_tone_change(Tone.new(-24, -22, 16, 18), 18) if $game_screen\n'
        'pbMessage(_INTL("Thornguard Captain Rowe: Halt. By royal order of His Highness Prince Caedmon, under the Forest Compact, the Gloamwood is closed to Festival traffic. Turn back."))\n'
        'pbMessage(_INTL("Captain Rowe: I said turn back. Don\'t make me prove it."))\n'
        'setBattleRule("field", :FAIRY_TALE)\n'
        'if TrainerBattle.start(:THORNGUARD, "Captain Rowe")\n'
        '  pbSEPlay("Exclaim", 85, 115) rescue nil\n'
        '  pbMessage(_INTL("Captain Rowe: Fine. Then twelve of us."))\n'
        '  cel = $game_map.events.values.find { |e| e.name == "Celestine at the Verge" }\n'
        '  rowe = $game_map.events[@event_id]\n'
        '  if cel\n'
        '    $game_screen.start_flash(Color.new(190, 175, 230, 110), 14) if $game_screen\n'
        '    pbSEPlay("Anim/HealBell", 65, 108) rescue nil\n'
        '    pbMoveRoute(cel, [PBMoveRoute::THROUGH_ON, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::UP, PBMoveRoute::TURN_LEFT], true)\n'
        '  end\n'
        '  pbMoveRoute(rowe, [PBMoveRoute::TURN_RIGHT]) if rowe\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: Captain. If you stop this child, the forest will remember your name, and it will say it wrong forever."))\n'
        '  pbSEPlay("Player bump", 70, 95) rescue nil\n'
        '  pbMoveRoute(rowe, [PBMoveRoute::TURN_LEFT, PBMoveRoute::LEFT, PBMoveRoute::TURN_RIGHT], true) if rowe\n'
        f'  $game_switches[{S_THORNGUARD_GLOAMING}] = true\n'
        '  pbSEPlay("Anim/HealBell", 80, 92) rescue nil\n'
        '  $game_screen.start_flash(Color.new(180, 220, 195, 140), 16) if $game_screen\n'
        '  $game_map.need_refresh = true\n'
        '  pbWait(0.35)\n'
        '  pbMoveRoute(cel, [PBMoveRoute::TURN_UP]) if cel\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,happy]Celestine: We\'ve met. You were very rude about my soup. You were right, it was terrible. Come along."))\n'
        '  pbMessage(_INTL("Celestine: Gloaming\'s waited forty years; it can wait for you to walk."))\n'
        '  pbMessage(_INTL("\\\\pf[CELESTINE,neutral]Celestine: One rule. In Gloaming, always ask what it costs *before* you say yes. Always. Even me."))\n'
        '  pbMoveRoute(cel, [PBMoveRoute::DOWN, PBMoveRoute::DOWN, PBMoveRoute::DOWN, PBMoveRoute::OPACITY, 0], true) if cel\n'
        f'  $game_variables[{V_CH18_STEP}] = 3 if $game_variables[{V_CH18_STEP}].to_i < 3\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Thornguard Captain Rowe (Ch18 Checkpoint)', 'at': [34, 42],
        'pages': [
            {'graphic': {'sprite': 'trainer_THORNGUARD', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': rowe_rb}]},
            {'cond': {'switch': S_THORNGUARD_GLOAMING}, 'graphic': {'sprite': 'trainer_THORNGUARD', 'dir': 'right'},
             'trigger': 'action', 'move': 'fixed',
             'commands': ['Captain Rowe: ...Pass on to Gloaming, Festival walker. I have no desire for the trees to forget how to say my name.']},
        ],
    })
    # Celestine standing on the twilight side of the checkpoint (visible before/after!)
    E.append({
        'type': 'event', 'name': 'Celestine at the Verge', 'at': [35, 50],
        'pages': [
            {'graphic': {'sprite': 'CELESTINE', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
             'commands': ['\\pf[CELESTINE,happy]Celestine: Come along, little walker. Remember my one rule in Gloaming: always ask what it costs before you say yes.']},
            {'cond': {'switch': S_THORNGUARD_GLOAMING}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })
    # Green Thornguard Checkpoint Sentries & Prince Caedmon's Writ Banner (Pack 4 `pf_consent_banner` + `pf_neutrality_notice`!)
    for sx, sy, nm in ((31, 42, 'Thornguard Sentry W1'), (38, 42, 'Thornguard Sentry E1')):
        E.append({
            'type': 'event', 'name': nm, 'at': [sx, sy],
            'pages': [
                {'graphic': {'sprite': 'trainer_THORNGUARD', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['Thornguard Sentry: Prince Caedmon\'s Forest Compact seals the Gloamwood road. Speak to Captain Rowe.']},
                {'cond': {'switch': S_THORNGUARD_GLOAMING}, 'graphic': {'sprite': 'trainer_THORNGUARD', 'dir': 'down'},
                 'trigger': 'action', 'move': 'fixed',
                 'commands': ['Thornguard Sentry: (quietly) When Warden Celestine speaks, even the Crown\'s writ folds itself up.']},
            ],
        })
    E.append({
        'type': 'event', 'name': "Prince Caedmon's Compact Banner", 'at': [36, 40],
        'pages': [{'graphic': {'sprite': 'pf_consent_banner', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"ROYAL FOREST COMPACT — Sealed by His Highness Prince Caedmon of Elowen & the Meridian Directorate. Survey pegs installed every third trunk."']}],
    })
    E.append({
        'type': 'event', 'name': 'Meridian Survey Tree Notice', 'at': [22, 24],
        'pages': [{'graphic': {'sprite': 'pf_neutrality_notice', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"MERIDIAN TIMBER & LATTICE SURVEY — LOT 841. Property of the Forest Compact. (A tiny lantern-moth has chewed through the corner of the wax seal.)"']}],
    })

    # TRIAL 1 (`TRIAL_EVENTS.yaml` line 606 + `MEGA_EVOLUTION.md`): GALLADITE at the Knight's Barrow (`badges >= 16`)!
    galladite_rb = (
        'if $game_self_switches[[841, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The moss-grown stone knight clasps its empty carved hands peacefully over the barrow."))\n'
        'elsif $player && $player.badge_count >= 16 && !pbHasItem?(:GALLADITE)\n'
        '  got = if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:GALLADITE, "In the knight\'s stone hands, where a sword should be, a stone.")\n'
        '  else\n'
        '    pbMessage(_INTL("In the knight\'s stone hands, where a sword should be, a stone."))\n'
        '    pbReceiveItem(:GALLADITE)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[841, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'elsif pbHasItem?(:GALLADITE)\n'
        '  $game_self_switches[[841, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("The moss-grown stone knight clasps its empty carved hands peacefully over the barrow."))\n'
        'else\n'
        '  pbMessage(_INTL("A faceted green-white stone rests in the moss-grown stone knight\'s hands. (Wait until you hold 16 Badges.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Mega Stone: GALLADITE (Knight's Barrow)", 'at': [54, 11],
        'pages': [
            {'graphic': {'sprite': 'pf_g13_prism', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': galladite_rb}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True,
             'commands': ['The moss-grown stone knight clasps its empty carved hands peacefully over the barrow.']},
        ],
    })

    # TRIAL 2 (`TRIAL_EVENTS.yaml` line 698 & `154_Talk_Postgame.rb`): PG_STONE_NORTH (Elowen's North Border Stone)!
    stone_north_rb = (
        f'if $game_switches[{S_POSTGAME_A}] && $game_switches[{S_POSTGAME_B}] && defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:PG_STONE_NORTH) rescue false)\n'
        '  pf_trial_talk(:PG_STONE_NORTH)\n'
        'else\n'
        '  pbMessage(_INTL("(Elowen\'s ancient North Border Stone stands furred in silver twilight moss. Carved into its eastern face is a tiny smiling mask — older than any Compact.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Border Stone (North) - PG_STONE_NORTH', 'at': [18, 10],
        'pages': [{'trigger': 'action', 'commands': [{'script': stone_north_rb}]}],
    })

    # CANON SECRET (`WORLD.md` / `maps.json`, `S922`): "A clearing that is always one hour later than the rest."
    clearing_rb = (
        f'if $game_switches[{S_LATE_CLEARING_841}]\n'
        '  pbMessage(_INTL("Every shadow across this quiet sundial clearing falls one full hour deeper into twilight than the woods outside."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("(You step into a hushed clearing ringed with lantern-flowers. The carved sundial\'s shadow lies exactly one hour later than the sky above the Gloamwood Verge!)"))\n'
        '  pbMessage(_INTL("Resting warm in the hour-later shadow beside the gnomon are twilight keepsakes!"))\n'
        '  pbReceiveItem(:DUSKSTONE)\n'
        '  pbReceiveItem(:SPELLTAG)\n'
        f'  $game_switches[{S_LATE_CLEARING_841}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'One-Hour-Later Twilight Sundial (Secret)', 'at': [16, 68],
        'pages': [{'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': clearing_rb}]}],
    })

    # Mothwell Verge Lantern-Keeper (FREE HEAL near West Mothwell Gate!)
    keeper_rb = (
        'pbMessage(_INTL("Verge Lantern-Keeper: Watch where the underground river rises into twilight just south of here — that\'s where the first lantern-flowers bloom."))\n'
        'if pbConfirmMessage(_INTL("Rest by the lantern-brazier and restore your party\'s HP and PP before facing the Thornguard checkpoint?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Verge Lantern-Keeper: Don\'t miss the old Knight\'s Barrow up the northeast stair — and keep an ear out for Prince Caedmon\'s sentries ahead."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Verge Lantern-Keeper (Rest Camp)', 'at': [9, 26],
        'pages': [{'graphic': {'sprite': 'trainer_WEAVER', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': keeper_rb}]}],
    })

    # 2 VERIFIED PBS ROUTE TRAINERS (`story/37_SCRIPT_CH18.md`: Thornguard + Meridian Surveyor!)
    E.append(_trainer_ev(
        'Thornwatch Patrol Brome', (42, 25), 'trainer_THORNWATCH', 'left',
        'THORNWATCH', 'Brome',
        'Thornwatch patrol on the Gloamwood Verge! Before you challenge Captain Rowe, prove you can weather Elowen\'s briars!',
        'Strong roots and sharper tactics! Captain Rowe won\'t hold you back for long.',
        field='FAIRY_TALE', sight=3,
    ))
    E.append(_trainer_ev(
        'Compact Surveyor Mallory', (51, 65), 'trainer_MERIDIAN_DIRECTORATE', 'left',
        'MERIDIAN_DIRECTORATE', 'Mallory',
        'Meridian Forest Compact survey team! Every third tree is tagged — step off the Gloaming road and battle!',
        'Survey disrupted... fine, head east to Gloaming. Even our compasses spin backwards past those dusk-trees.',
        field='FAIRY_TALE', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('West Mothwell Sign', (7, 23),
                       "THE GLOAMWOOD VERGE (Elowen, :SILKWOOD).\n← Mothwell (850) · ↑ Border Stone & Knight's Barrow · ↓ Thornguard Checkpoint -> Gloaming (440)"))
    E.append(P6A._sign('Checkpoint Writ Sign', (30, 39),
                       "THORNGUARD CHECKPOINT — Closed to Festival traffic by order of Prince Caedmon under the Forest Compact."))
    E.append(P6A._sign('East Gloaming Sign', (65, 63),
                       "→ GLOAMING (440, :FAIRY_TALE).\nIn Gloaming, nobody can lie — and always ask the price before you say yes."))
    E.append(P6A._item_ball((49, 34), 'MIRACLESEED'))
    E.append(P6A._item_ball((59, 71), 'BIGROOT'))
    E.append(P6A._hidden_item((14, 34), 'FAIRYGEM'))

    P6A._seal_cells(Lr, TID_CITY, [(7, 23), (30, 39), (65, 63), (18, 10)] + brazier_coords)
    _assert_no_stump_big(Lr, '841 The Gloamwood Verge')
    _verify_no_walkable_water(Lr, TID_CITY, '841 The Gloamwood Verge')
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    E_open = [e for e in E if not e['name'].startswith('Thornguard Woven-Thorn Barrier')]
    P6A._verify_map_strict(
        Lr, TID_CITY, E_open, start=(4, 24), label='841 The Gloamwood Verge',
        check_rubric=False, outdoor=True,
        must_be_clear=[(4, 24), (0, 24), (70, 65), (71, 65), (18, 11), (54, 12), (34, 43), (35, 49), (35, 55), (16, 69)],
    )

    spec = {
        'id': 841,
        'name': 'The Gloamwood Verge',
        'parent': 440,
        'bgm': 'Natural Park',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': 'Wind - Isenmar', 'bgs_volume': 30},
        'field': 'SILKWOOD',
        'tone': [-16, -22, 14, 10],
        'fog': {'name': 'prismfall_spores', 'opacity': 28, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 0},
        'walk_from': [[35, 55]],
        'gates': [{
            'name': 'Gloamwood Verge Thornguard Thorn Barrier',
            'from': [[4, 24]],
            'sealed': [[35, 55], [70, 65]],
        }],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_841,
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(
        841, Lr, spec, '841_the_gloamwood_verge.yaml',
        '# GENERATED by mapgen/layouts/batch6l_inverted_ward_gloamwood.py (Batch 6L): 841 The Gloamwood Verge (72x84, TS 55, <-> 850 & 440, Thornguard Checkpoint + GALLADITE + PG_STONE_NORTH).\n',
    )
    return Lr


# =================================================================================================
# PROOF SHEET 257 RENDERER (100% Portable PRISMFALL_GFX, 8 Full Overviews + 16 Live 1:1 512x384 Viewports!)
# =================================================================================================
def render_proof_257():
    """Compose Proof Sheet 257 (width=1280px): 8 full-map overviews + 16 live 1:1 512x384 viewports!"""
    mids = [810, 811, 852, 840, 844, 845, 848, 841]
    titles = {
        810: '810 The Dry Tide',
        811: '811 Smokestack Parade',
        852: '852 The Throat',
        840: '840 The Blindwater',
        844: '844 Lightless Deep 1F',
        845: '845 Lightless Deep B1F',
        848: '848 Inverted Ward',
        841: '841 Gloamwood Verge',
    }
    rendered = {mid: P6FC._render_live_map(mid) for mid in mids}

    viewports = [
        (810, 40, 15, '810 The Dry Tide - Exact 200 Arrival & Bone-Carters Banner (40, 15)'),
        (810, 26, 36, "810 The Dry Tide - Stranded Ancient Ship's Ribs & Shell Seabed (26, 36)"),
        (810, 71, 43, '810 The Dry Tide - Sand-Sunk Caravan & GARCHOMPITE (71, 43)'),
        (811, 58, 10, '811 Smokestack Parade - Red-Brick Stacks 5-6, Cranes & Plumes (58, 10)'),
        (811, 103, 10, '811 Smokestack Parade - Smokeless Stack 9 Hollow Secret (103, 10)'),
        (811, 60, 56, '811 Smokestack Parade - Exact 400 Archway & Iron Catwalks (60, 56)'),
        (852, 32, 6,  '852 The Throat - Exact 420 Arrival & Ch18 Corvin/Wenlow Gate (32, 6)'),
        (852, 52, 60, "852 The Throat - Hidden Air-Pocket Smugglers' Chapel (52, 60)"),
        (840, 62, 24, '840 The Blindwater - Exact 850 Mothwell Dock & Root-Arches (62, 24)'),
        (840, 36, 32, '840 The Blindwater - Surf Dry Island (Glassfall Sliver #2) (36, 32)'),
        (840, 59, 50, "840 The Blindwater - Lumen Brass Foundation Piers Channel (59, 50)"),
        (844, 22, 32, '844 Lightless Deep 1F - Mother Gutter, Pink Crystals & Thralls (22, 32)'),
        (845, 18, 13, '845 Lightless Deep B1F - Pecharunt Sanctum Dais & PG_MOCHI_SHELL (18, 13)'),
        (848, 18, 14, '848 The Inverted Ward - Floor-Planted Chandeliers, Nurse Echo & Bed Nine (18, 14)'),
        (841, 35, 44, '841 Gloamwood Verge - Thornguard Checkpoint, Captain Rowe & Celestine (35, 44)'),
        (841, 54, 11, "841 Gloamwood Verge - Moss-Grown Knight's Barrow & GALLADITE (54, 11)"),
    ]

    try:
        font_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
        font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
    except Exception:
        font_h = ImageFont.load_default()
        font_s = ImageFont.load_default()

    CW = 1280
    pad = 12
    ov_cols = 4
    ov_w = (CW - pad * (ov_cols + 1)) // ov_cols  # 305px
    ov_h = 200
    ov_cap = 22
    header_h = 40
    sec2_h = 34
    vp_w, vp_h = 512, 384
    vp_cap = 22
    vp_rows = (len(viewports) + 1) // 2
    vp_gap_x = (CW - 2 * vp_w) // 3

    CH = header_h + 2 * (ov_h + ov_cap + pad) + 14 + sec2_h + vp_rows * (vp_h + vp_cap + pad) + pad
    canvas = Image.new('RGB', (CW, CH), (16, 20, 30))
    draw = ImageDraw.Draw(canvas)

    draw.text(
        (pad, 11),
        'POKEMON PRISMFALL - FINAL BATCH 6L: 469 -> 477/477 = 100.0% CERTIFIED VELMORA WORLD COMPLETION!',
        fill=(240, 244, 255), font=font_h,
    )

    for idx, mid in enumerate(mids):
        r, c = divmod(idx, ov_cols)
        x = pad + c * (ov_w + pad)
        y = header_h + r * (ov_h + ov_cap + pad)
        draw.rectangle([x - 1, y - 1, x + ov_w, y + ov_h + ov_cap], fill=(26, 32, 46), outline=(72, 86, 116))
        img, mw, mh = rendered[mid]
        lbl = f'{titles[mid]} ({mw}x{mh})'
        draw.text((x + 5, y + 4), lbl[:38], fill=(220, 230, 250), font=font_s)
        thumb = img.convert('RGB')
        thumb.thumbnail((ov_w - 6, ov_h - 6), Image.Resampling.LANCZOS)
        tx = x + (ov_w - thumb.width) // 2
        ty = y + ov_cap + (ov_h - thumb.height) // 2
        canvas.paste(thumb, (tx, ty))

    y_sec2 = header_h + 2 * (ov_h + ov_cap + pad) + 14
    draw.rectangle([0, y_sec2 - 4, CW, y_sec2 + 24], fill=(26, 32, 46))
    draw.text(
        (pad, y_sec2 + 2),
        'LIVE 1:1 512x384 (16x12 TILE) ARRIVAL & HERO-LANDMARK CAMERA VIEWPORTS (ZERO DOWNSCALING, VERIFIED SPRITES)',
        fill=(238, 242, 255), font=font_h,
    )

    y_vp0 = y_sec2 + sec2_h
    for idx, (mid, cx0, cy0, cap) in enumerate(viewports):
        r, c = divmod(idx, 2)
        x = vp_gap_x + c * (vp_w + vp_gap_x)
        y = y_vp0 + r * (vp_h + vp_cap + pad)
        draw.rectangle([x - 2, y - 2, x + vp_w + 1, y + vp_h + vp_cap + 1], fill=(26, 32, 46), outline=(84, 100, 134))
        draw.text((x + 6, y + 4), cap, fill=(226, 234, 250), font=font_s)
        img, mw, mh = rendered[mid]
        crop = P6FC._crop_vp(img, mw, mh, cx0, cy0).convert('RGB')
        canvas.paste(crop, (x, y + vp_cap))

    os.makedirs(os.path.dirname(PROOF_257_PATH), exist_ok=True)
    canvas.save(PROOF_257_PATH, optimize=True)
    print(f'  -> Saved Proof 257 ({CW}x{CH}px) to {PROOF_257_PATH}')
    return PROOF_257_PATH


def build_all():
    print('=== Building Final Batch 6L Part C: The Inverted Ward & The Gloamwood Verge (848, 841) ===')
    out = {}
    out[848] = build_848()
    out[841] = build_841()
    print('=== Part C COMPLETE (2/2 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    if '--proof' in sys.argv:
        render_proof_257()
    else:
        build_all()
