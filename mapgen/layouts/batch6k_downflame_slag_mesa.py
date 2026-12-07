#!/usr/bin/env python3
"""mapgen/layouts/batch6k_downflame_slag_mesa.py — Act IV Batch 6K (Part C):
Downflame Road, The Noonless Road & The Slag Mesa + Proof Sheet 255 Renderer
(3 Grand v2 Maps: 790 Downflame Road, 800 The Noonless Road, 801 The Slag Mesa).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 790 Downflame Road (84x56, TS 60 PF Rejuv Lumen, Downhill-Both-Ways Inverse Causeway, :INVERSE):
      * EXACT INBOUND LANDING from 380 Gravenmoor: `(14, 1, down)` spotless!
      * LIVE North-West Gate `(13..15, 0)` -> `380 Gravenmoor (42, 65, up)`!
      * LIVE East Moor Gate `(83, 26..30)` <-> `781 Hindmoor (4, 30, right)`!
      * Iconic downhill-both-ways Inverse road sculpted across 5-row Antumbra obsidian cliffs (`lmw5_k6`,
        `rw5_k6`) descending from BOTH ends into a central sunken mirror-candle basin!
      * Downward-burning candle-posts (`pf_g14_candle` + `pf_lantern` + `fw_brazier`), Hilltop Lantern
        Hospice Rest Shrine (free heal!), Canon Secret **Blown-Out Candle Dark Doorway** (`S902`),
        2 verified PBS trainers (`Hatta`, `Orla`), wild Inverse grass, & Candle/Ghost Followers!
  - 800 The Noonless Road (88x56, TS 60 PF Rejuv Lumen, Twilight Barrow-Moor Sundial Highway, :INVERSE):
      * EXACT INBOUND LANDING from 380 Gravenmoor: `(1, 12, right)` spotless!
      * EXACT INBOUND LANDING from 804 Barrow of the Wardens: `(36, 4, down)` spotless!
      * LIVE West Gate `(0, 11..13)` -> `380 Gravenmoor (81, 24, left)`!
      * LIVE North Barrow Portal `(35..37, 2)` -> `804 Barrow of the Wardens (24, 40, up)`!
      * LIVE East Slag Gate `(87, 26..30)` <-> `801 The Slag Mesa (4, 28, right)`!
      * 5-6 row Antumbra slate barrow cliffs (`lmw5_k6`, `lmw6_k6`), standing mirror-ponds bridged by
        stone spans casting `depthkit` shadows, **Sundials with No Shortest Mark**, Canon **`"NOON, 1 MILE"`
        Milestone + Ch15 Glassfall Sliver #4** (`S904`), Canon Secret **One-Minute Working Sundial** (`S903`),
        2 verified PBS trainers (`Ione`, `Drusilla`), wild `[800]` Land grass, & Twilight Followers!
  - 801 The Slag Mesa (84x56, TS 61 PF Rejuv Forge, Industrial Slag-Falls & Slagglass Mesa, :WASTELAND):
      * EXACT INBOUND LANDING from 808 The Hush: `(34, 52, up)` spotless!
      * LIVE South Hush Trail `(32..36, 55)` -> `808 The Hush (34, 2, down)`!
      * LIVE West Antumbra Gate `(0, 26..30)` <-> `800 The Noonless Road (84, 28, left)`!
      * GUARDED East Smokestack Road `(83, 24..28)` -> `811 The Smokestack Parade` (`pbRgssExists?`)!
      * Towering 5-6 row industrial basalt slag cliffs (`cvA5_k6`, `cvA6_k6`, `qy5_k6`), glowing `PF Magma`
        slag-falls still warm + cooled black-mirror **Slagglass** pour (`Sea deep` / `Cave Pool`, 0 walkable
        water!), iron-grate gantries casting `depthkit` shadows, rusted Meridian Remediation signs!
      * Canon Hidden Mega Stone **`ABSOLITE`** (`TRIAL_EVENTS.yaml`, `badges >= 14`, under warning-cairn!),
        **The Slagglass** (Ch16 Glassfall Sliver #1 `S905` + **Static Heatmor "Torch"** Lv 67 `S906` at Durant
        mound!), Canon Secret **Cooled Slag Flow Shaped Round Something Large** (`S907`), Nadir Third-Shift
        Scrap-Picker NPC, 4 verified PBS trainers (`Ferro`, `Kade`, `Mallory`, `Lucasta`), & wild `[801]` grass!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6k_downflame_slag_mesa.py
    /usr/bin/python3 -I mapgen/layouts/batch6k_downflame_slag_mesa.py --proof
"""
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK
import rcompose as RC
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6c_looking_glass as P6CL
import batch6f_miasma_fen_caverns as P6FC
from batch6f_ossaria_highlands import _paint_grass_patches
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev
from batch6j_widdershins_kingsmead_barrows import _scatter_canopy_accents

TID_LUMEN = 60   # 790 Downflame Road, 800 The Noonless Road
TID_FORGE = 61   # 801 The Slag Mesa

POS_790 = [0, 26, 18]
POS_800 = [0, 28, 18]
POS_801 = [0, 21, 14]

# Local Batch 6K Part C Switches (strictly >= S902 — verified 0 collisions repo-wide!)
S_DARK_DOOR_790 = 902      # 790 Downflame Road: Canon Secret Blown-Out Candle Dark Doorway
S_SUNDIAL_800 = 903        # 800 The Noonless Road: Canon Secret One-Minute Working Sundial
S_SLIVER_800 = 904         # 800 The Noonless Road: Ch15 Glassfall Sliver #4 behind NOON 1 MILE milestone
S_SLIVER_801 = 905         # 801 The Slag Mesa: Ch16 Glassfall Sliver #1 inside Slagglass bubble
S_HEATMOR_801 = 906        # 801 The Slag Mesa: Static EventMon Heatmor "Torch" (Lv 67, Flash Fire)
S_SLAG_SHAPE_801 = 907     # 801 The Slag Mesa: Canon Secret Cooled Slag Flow Shaped Round Something Large

PROOF_255_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/255_batch6k_ch14_hindmoor_undersands_slag_proof.png'
)

# Register Prismfall v2 5- and 6-row tall cliff kits for Batch 6K Part C
for base, rows, name in (
    ('lmw', 5, 'lmw5_k6'),
    ('lmw', 6, 'lmw6_k6'),
    ('rw', 5, 'rw5_k6'),
    ('cvA', 5, 'cvA5_k6'),
    ('cvA', 6, 'cvA6_k6'),
    ('qy', 5, 'qy5_k6'),
):
    if name not in K.KITS and base in K.KITS:
        DK.extend_cliff_rows(base, total_rows=rows, register_as=name)


# =================================================================================================
# 8. MAP 790 — DOWNFLAME ROAD (84x56, TS 60 PF Rejuv Lumen, Downhill-Both-Ways Causeway, :INVERSE)
#    EXACT INBOUND FROM 380 GRAVENMOOR:  (14, 1, down)
#    LIVE NW GATE:   (13..15, 0)  -> 380 Gravenmoor (42, 65, up)
#    LIVE EAST GATE: (83, 26..30) -> 781 Hindmoor (4, 30, right)
# =================================================================================================
def build_790():
    """Downflame Road: 84x56 Antumbra downhill-both-ways Inverse road lit by downward-hanging candle flames!"""
    W, H = 84, 56
    rng = random.Random(79001)
    kdict = {1: 'lmw5_k6', 2: 'lmw5_k6', 3: 'rw5_k6', 'default': 'lmw5_k6'}
    m = K.RMap(W, H, TID_LUMEN, seed=79001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Iconic Downhill-Both-Ways Inverse Terraces & Hilltop Lantern Hospice (5-Row Slate Cliffs!) ---
    # Tier 1 (`ht=1`, Sunken Central Downflame Candle-Basin & South Dark-Door Overlook, y=20..56)
    # Tier 2 (`ht=2`, NW Gravenmoor Arrival Terrace x=0..24 y=0..24, NE Hindmoor Arrival Shelf x=60..84 y=0..34,
    #        and framing SW/SE cliff spurs!)
    # Tier 3 (`ht=3`, Central-North Hilltop Lantern Hospice Overlook x=28..56 y=0..15 -> 5-row cliff y=15..19!)
    m.ht[:] = 1
    m.ht[0:24, 0:26] = 2          # NW Gravenmoor Arrival Shelf (`(14, 1)` & `(13..15, 0)` spotless! cliff y=24..28!)
    m.ht[0:34, 60:84] = 2         # East Hindmoor Arrival Shelf (`(80, 28)` & `(83, 26..30)` spotless! cliff y=34..38!)
    m.ht[0:15, 28:56] = 3         # Hilltop Lantern Hospice Overlook (`ht=3`, cliff y=15..19 -> grand stair!)
    m.ht[46:56, 0:22] = 2         # SW Framing Slate Buttress
    m.ht[46:56, 62:84] = 2        # SE Framing Slate Buttress

    # Three Grand 5-Row Downhill-Both-Ways Stairways!
    m.stairs(13, 23, w=4, n=5, c='g')     # West Downhill Stair (`ht=2 -> ht=1`, lands y=28!)
    m.stairs(67, 33, w=4, n=5, c='g')     # East Downhill Stair (`ht=2 -> ht=1`, lands y=38!)
    m.stairs(40, 14, w=4, n=5, c='g')     # Central Hospice Hill Stair (`ht=3 -> ht=1`? Wait: keep step ht=2 bridge!)
    # Ensure step diff is strictly 1 across Central Hospice Stair by placing ht=2 apron at y=15..22, x=26..60!
    m.ht[15:23, 26:60] = 2
    m.stairs(40, 14, w=4, n=5, c='g')     # Upper Hospice Stair (`ht=3 -> ht=2`, lands y=19!)
    m.stairs(40, 22, w=4, n=5, c='g')     # Lower Hospice Stair (`ht=2 -> ht=1`, lands y=27!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Sunken Inverse Mirror-Pools reflecting Downward Candle Flames (0 Walkable Water!) ---
    pools = np.zeros((H, W), dtype=bool)
    pools[32:43, 23:36] = True            # West Sunken Mirror-Pool
    pools[32:43, 48:60] = True            # East Sunken Mirror-Pool
    pools &= (~m.cliff)
    P6A._paint_auto_mask(m, pools, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pools] = 0

    # --- 3. Sculpt Continuous Downflame Highway, Central Candle Plaza & Hilltop Hospice Approach! ---
    road = np.zeros((H, W), dtype=bool)
    road[0:25, 12:18] = True              # NW Gravenmoor Gate Approach (`(14, 1)` & `(14, 0)` spotless!)
    road[26:33, 66:84] = True             # East Hindmoor Arrival Road (`(80, 28)` & `(83, 28)` spotless!)
    road[27:39, 12:22] = True             # West Downhill Landing
    road[27:43, 65:73] = True             # East Downhill Landing
    road[35:40, 14:72] = True             # Sunken Central Candle-Causeway (bridged across twin mirror-pools!)
    road[27:49, 38:46] = True             # Central North-South Candle Promenade (Hospice to South Secret!)
    road[19:23, 36:48] = True             # Mid Hospice Terrace Apron
    road[7:15, 34:50] = True              # Hilltop Lantern Hospice Courtyard!

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] >= 2 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else t_shale[(x + y) % 4]

    # Twin Arched Candle-Basin Bridges over the Mirror-Pools!
    bridges = [
        P6A._paint_bridge_h(m, 22, 37, 36, 38, style='fw'),
        P6A._paint_bridge_h(m, 47, 61, 36, 38, style='fw'),
    ]

    # Wild Downflame Inverse Grass (`K.SH_TALL`)
    grass_rects = [
        (4, 6, 10, 18), (19, 6, 24, 18),
        (64, 6, 78, 18), (74, 19, 81, 25),
        (24, 45, 36, 52), (48, 45, 60, 52),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. Landmarks: Hilltop Lantern Hospice Chapel, Downward Candle-Posts & Dark Doorway Secret! ---
    bldgs = []
    # Hilltop Lantern Hospice Outpost on `ht=3` (`sp_chand` + warm `sh_small`, zero snow!)
    P6A._stamp_into(m, W, H, 'sp_chand', 38, 3, solid=True, top_rows=4, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_small', 46, 5, solid=True, top_rows=3, record_bldg=bldgs)

    brazier_coords = [(12, 5), (17, 5), (38, 11), (46, 11), (38, 35), (46, 35), (78, 26), (78, 31)]
    for nm, px, py in (
        ('pf_shrine', 42, 47),          # Secret Blown-Out Candle Shrine (`S902`, base 42,49!)
        ('pf_lantern', 11, 14), ('pf_lantern', 18, 14),
        ('pf_lantern', 36, 20), ('pf_lantern', 47, 20),
        ('pf_lantern', 64, 29), ('pf_lantern', 73, 29),
        ('pf_roadstone', 22, 34), ('pf_roadstone', 61, 34),
        ('pf_signpost', 18, 3),         # NW Gravenmoor Gate Sign (base 18,4 — clear of brazier 17,5!)
        ('pf_signpost', 37, 13),        # Hilltop Lantern Hospice Sign (base 37,14!)
        ('pf_signpost', 76, 25),        # East Hindmoor Gate Sign (base 76,26!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~pools) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_purp', 'nt_tree_purp', 'nt_deadtree', 'sk_boulder'), count=65)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (14, 0), (14, 1), (80, 28), (83, 28), (14, 23), (14, 28), (68, 33), (68, 38),
        (41, 14), (41, 19), (41, 22), (41, 27), (42, 49), (42, 50), (42, 11), (42, 37),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [790 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Live 380/781 Warps, Downward-Flame Candles, Dark-Door Secret, Hospice Heal & 2 Trainers! ---
    E = []
    P6A._warp_strip(E, 'North-West Gate to Gravenmoor', [(13, 0), (14, 0), (15, 0)], 380, 42, 65, 'up', se='Door enter')
    P6A._warp_strip(E, 'East Gate to Hindmoor', [(83, y) for y in range(26, 31)], 781, 4, 30, 'right', se='Door enter')

    # Iconic Downward-Burning Candle-Posts (`pf_g14_candle` sprites flanking the causeway!)
    for idx, (cx, cy) in enumerate(((12, 11), (17, 19), (38, 31), (45, 31), (38, 43), (45, 43), (66, 27), (74, 31)), 1):
        E.append({
            'type': 'event', 'name': f'Downflame Candle-Post {idx}', 'at': [cx, cy],
            'pages': [{'graphic': {'sprite': 'pf_g14_candle', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                       'commands': ['A wrought-iron Gravenmoor candle-post. Its violet-gold flame hangs calmly downward beneath the wick, shedding cool Inverse light.']}],
        })

    # CANON SECRET (`ROUTES.yaml`, `S902`): "Blow one candle out and a door-shaped piece of dark stays lit."
    dark_door_rb = (
        f'if $game_switches[{S_DARK_DOOR_790}]\n'
        '  pbMessage(_INTL("The snuffed candle-shrine still frames a tall rectangle of luminous darkness — humming softly like an open threshold."))\n'
        'else\n'
        '  pbSEPlay("Wind", 75, 110) rescue nil\n'
        '  $game_screen.start_flash(Color.new(130, 100, 210, 150), 14)\n'
        '  pbMessage(_INTL("You blow out the downward-hanging candle at the shrine\'s heart... and a tall, door-shaped piece of darkness stays glowing right behind it! Reaching in, you find a folded Reaper Cloth!"))\n'
        '  pbReceiveItem(:REAPERCLOTH)\n'
        f'  $game_switches[{S_DARK_DOOR_790}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Blown-Out Downflame Candle Shrine', 'at': [42, 49],
        'pages': [{'trigger': 'action', 'commands': [{'script': dark_door_rb}]}],
    })

    # HILLTOP LANTERN HOSPICE KEEPER (FREE FULL HEAL!)
    hospice_rb = (
        'pbMessage(_INTL("Lantern-Priest: Downflame Road runs downhill from Gravenmoor and downhill from Hindmoor alike — Antumbra\'s little jest! Rest beside our hospice candles?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP at the Hilltop Lantern Hospice?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Lantern-Priest: Walk gently. Warden Ysolde waits up the hill in Gravenmoor."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hilltop Lantern-Priest (Rest Hospice)', 'at': [42, 11],
        'pages': [{'graphic': {'sprite': 'trainer_CANTOR', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': hospice_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:INVERSE`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Downflame Gentleman Hatta', (20, 37), 'trainer_GENTLEMAN', 'right',
        'GENTLEMAN', 'Hatta',
        'A most curious thoroughfare — downhill whichever way one turns! Care for a civilised Inverse duel beneath the hanging flames?',
        'Splendid composure! Even the candles bowed toward your team.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Candle-Road Psychic Orla', (63, 37), 'trainer_PSYCHIC_F', 'left',
        'PSYCHIC_F', 'Orla',
        'The Hospice candles burn downward because memory sinks before it rises! Let my Psychic-and-Ghost chorus test your balance!',
        'Quiet thoughts, sharp focus — Gravenmoor\'s echoes will remember you.',
        field='INVERSE', sight=3,
    ))

    # Atmospheric Candle/Ghost Followers, Signs & Collectibles
    E.append(P6A._follower('Candle Litwick', (15, 17), 'LITWICK', 'down',
                           'A cheerful Litwick tries to hang upside down beside the Gravenmoor candle-post!'))
    E.append(P6A._follower('Hospice Lampent', (44, 13), 'LAMPENT', 'left',
                           'A serene Lampent drifts beneath the eaves of the Hilltop Lantern Hospice.'))
    E.append(P6A._follower('Basin Chandelure', (42, 34), 'CHANDELURE', 'down',
                           'A grand Chandelure hovers above the central crossroad, its flames mirroring the downward wicks!'))
    E.append(P6A._follower('Moor Drifblim', (70, 27), 'DRIFBLIM', 'left',
                           'A buoyant Drifblim tugs gently against the cool wind blowing off Hindmoor.'))
    E.append(P6A._sign('NW Gravenmoor Gate Sign', (18, 4),
                       "↑ GRAVENMOOR (380, Antumbra).\nDOWNFLAME ROAD (790, :INVERSE) — 'Downhill both ways; mind the hanging flames.'"))
    E.append(P6A._sign('Hilltop Lantern Hospice Sign', (37, 14),
                       "HILLTOP LANTERN HOSPICE OUTPOST — Free lantern warmth and rest for travellers of the Moor Road."))
    E.append(P6A._sign('East Hindmoor Gate Sign', (76, 26),
                       "→ HINDMOOR (781) & VIGIL (770).\nFog thickens east; do not stare straight at the standing pools."))
    E.append(P6A._item_ball((8, 15), 'SPELLTAG'))
    E.append(P6A._item_ball((72, 13), 'FULLRESTORE'))
    E.append(P6A._hidden_item((32, 49), 'DUSKSTONE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(18, 4), (37, 14), (76, 26), (42, 49)] + brazier_coords)
    _assert_no_stump_big(Lr, '790 Downflame Road')
    _verify_no_walkable_water(Lr, TID_LUMEN, '790 Downflame Road')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(14, 1), label='790 Downflame Road',
        check_rubric=False, outdoor=True,
        must_be_clear=[(14, 0), (14, 1), (80, 28), (83, 28), (42, 12), (42, 37), (42, 50)],
    )

    spec = {
        'id': 790,
        'name': 'Downflame Road',
        'parent': 380,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'INVERSE',
        'tone': [-18, -16, 18, 22],
        'fog': {'name': 'prismfall_glass', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_790,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(790, Lr, spec, '790_downflame_road.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_downflame_slag_mesa.py (Batch 6K): 790 Downflame Road (84x56, TS 60, <-> 380 & 781, Downhill-Both-Ways Candles + Dark Door Secret).\n')
    return Lr


# =================================================================================================
# 9. MAP 800 — THE NOONLESS ROAD (88x56, TS 60 PF Rejuv Lumen, Barrow-Moor Sundial Highway, :INVERSE)
#    EXACT INBOUND FROM 380 GRAVENMOOR:          (1, 12, right)
#    EXACT INBOUND FROM 804 BARROW OF WARDENS:   (36, 4, down)
#    LIVE WEST GATE:       (0, 11..13)  -> 380 Gravenmoor (81, 24, left)
#    LIVE NORTH BARROW:    (35..37, 2)  -> 804 Barrow of the Wardens (24, 40, up)
#    LIVE EAST SLAG GATE:  (87, 26..30) -> 801 The Slag Mesa (4, 28, right)
# =================================================================================================
def build_800():
    """The Noonless Road: 88x56 twilight Antumbra barrow-moor sundial promenade toward Barrow & Slag Mesa!"""
    W, H = 88, 56
    rng = random.Random(80001)
    kdict = {1: 'lmw5_k6', 2: 'lmw6_k6', 3: 'lmw6_k6', 'default': 'lmw6_k6'}
    m = K.RMap(W, H, TID_LUMEN, seed=80001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Three-Tier Eternal Quarter-to-Noon Barrow-Moor (5-6 Row Antumbra Slate Cliffs!) ---
    # Tier 2 (`ht=2`, North Gravenmoor & Barrow-Portal Rim y=0..20 — holds BOTH `(1, 12)` AND `(36, 4)` cleanly!)
    # Tier 1 (`ht=1`, Lower Sundial Avenue, Mirror-Pools & NOON 1 MILE Crossroads y=20..56!)
    # Tier 2 (`ht=2`, East Slag-Mesa Approach Terrace x=68..88 y=20..36 & SE Working-Sundial Overlook x=60..84 y=40..54!)
    m.ht[:] = 1
    m.ht[0:21, 0:88] = 2          # Continuous North Barrow-Portal & Gravenmoor Terrace (cliff y=21..26!)
    m.ht[20:36, 68:88] = 2        # East Slag-Road Departure Terrace (`(84, 28)` & `(87, 26..30)` spotless!)
    m.ht[41:55, 62:84] = 2        # SE Working-Sundial Sanctuary Overlook (`S903`, cliff y=41..46? No, faces North!)
    m.ht[44:56, 0:18] = 2         # SW Framing Barrow Buttress

    # Three Grand 6-Row Barrow-Moor Stairways!
    m.stairs(16, 20, w=4, n=6, c='g')     # West Sundial Descent Stair (`ht=2 -> ht=1`, lands y=26!)
    m.stairs(54, 20, w=4, n=6, c='g')     # East Barrow Descent Stair (`ht=2 -> ht=1`, lands y=26!)
    m.stairs(72, 35, w=4, n=6, c='g')     # East Slag-Terrace Link Stair (`ht=2 -> ht=1`, lands y=41!)

    # Connect SE Working-Sundial Sanctuary `(62..84, 41..55)` cleanly at `ht=1` (elevated framing ridge behind it!)
    m.ht[41:55, 62:84] = 1
    m.ht[49:56, 60:88] = 2                # South-East Framing Barrow Rim behind the Working Sundial!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Standing Quarter-to-Noon Mirror-Pools (`Still water`, 0 Walkable Water!) ---
    pools = np.zeros((H, W), dtype=bool)
    pools[30:41, 24:36] = True            # West Barrow Mirror-Pool
    pools[30:41, 46:58] = True            # East Barrow Mirror-Pool
    pools[6:14, 52:64] = True             # NE Upper Moor Mirror-Tarn
    pools &= (~m.cliff)
    P6A._paint_auto_mask(m, pools, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pools] = 0

    # --- 3. Sculpt Continuous Noonless Highway, Barrow Avenue & Sundial Promenade! ---
    road = np.zeros((H, W), dtype=bool)
    road[10:15, 0:46] = True              # West Gravenmoor Arrival (`(1, 12)` & `(0, 12)` spotless!)
    road[2:16, 33:40] = True              # North Barrow of the Wardens Portal Avenue (`(36, 4)` & `(36, 2)` spotless!)
    road[14:22, 15:60] = True             # Upper Barrow-Moor Terrace Promenade!
    road[26:38, 15:22] = True             # West Stair Landing
    road[26:38, 53:60] = True             # East Stair Landing
    road[33:38, 15:68] = True             # Lower Sundial Avenue (crossed by twin mirror-pool bridges!)
    road[25:33, 68:88] = True             # East Slag-Mesa Highway (`(84, 28)` & `(87, 28)` spotless!)
    road[35:46, 65:77] = True             # SE Working-Sundial Court & East Stair Link (`(72..75, 35..41)`)!
    road[15:29, 68:76] = True             # NE Connecting Rim Road (links Upper Terrace to East Slag Highway!)

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] == 2 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            else:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]

    # Twin Arched Barrow Mirror-Pool Bridges!
    bridges = [
        P6A._paint_bridge_h(m, 23, 37, 34, 36, style='fw'),
        P6A._paint_bridge_h(m, 45, 59, 34, 36, style='fw'),
    ]

    # Wild Noonless Road Grass (`[800]` Land encounters, `K.SH_TALL`)
    grass_rects = [
        (6, 3, 18, 9), (20, 3, 30, 9), (42, 3, 50, 9), (66, 4, 82, 13),
        (5, 29, 13, 41), (22, 43, 38, 51), (44, 43, 58, 51),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. Landmarks: Barrow of the Wardens Portal Arch, Sundials, NOON 1 MILE Milestone & Secret Sundial! ---
    bldgs = []
    # BARROW OF THE WARDENS NORTH MOUND PORTAL (`pf_minemouth` at `(35, 0)` -> open portal `(35..37, 2)`!)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 35, 0, solid=True, top_rows=2, record_bldg=bldgs)
    # Ancient Barrow Rest Shelter (`sh_small` at `(45, 13)`)
    P6A._stamp_into(m, W, H, 'sh_small', 45, 13, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [(33, 5), (39, 5), (38, 33), (44, 33), (82, 26), (82, 31)]
    for nm, px, py in (
        # CANON "NOON, 1 MILE" MILESTONE & GLASSFALL SLIVER #4 (`S904`, base 41,34!)
        ('pf_roadstone', 41, 33),
        # CANON SECRET WORKING SUNDIAL (`S903`, base 70,45!)
        ('pf_shrine', 70, 43),
        # Sundials With No Shortest Mark (`wr_dial`) lining the Noonless Avenue!
        ('wr_dial', 20, 17), ('wr_dial', 31, 17), ('wr_dial', 50, 17),
        ('wr_dial', 20, 32), ('wr_dial', 60, 32),
        ('nr_col', 32, 3), ('nr_col', 40, 3),
        ('pf_lantern', 8, 10), ('pf_lantern', 8, 15),
        ('pf_signpost', 6, 10),         # West Gravenmoor Sign (base 6,11!)
        ('pf_signpost', 32, 6),         # Barrow of the Wardens Portal Sign (base 32,7!)
        ('pf_signpost', 80, 25),        # East Slag Mesa Sign (base 80,26!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~pools) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_purp', 'nt_tree_purp', 'nt_deadtree', 'sk_boulder'), count=65)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (0, 12), (1, 12), (36, 2), (36, 3), (36, 4), (84, 28), (87, 28),
        (17, 20), (17, 26), (55, 20), (55, 26), (73, 35), (73, 41),
        (41, 35), (70, 46), (46, 17),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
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
    print(f'  [800 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Live 380/804/801 Warps, NOON 1 MILE + Sliver #4, Working Sundial Secret & 2 Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Gate to Gravenmoor', [(0, 11), (0, 12), (0, 13)], 380, 81, 24, 'left', se='Door enter')
    P6A._warp_strip(E, 'North Barrow Portal to Barrow of the Wardens', [(35, 2), (36, 2), (37, 2)], 804, 24, 40, 'up', se='Door enter')
    P6A._warp_strip(E, 'East Gate to The Slag Mesa', [(87, y) for y in range(26, 31)], 801, 4, 28, 'right', se='Door enter')

    # CANON "NOON, 1 MILE" MILESTONE + CH15 GLASSFALL SLIVER #4 (`story/34_SCRIPT_CH15.md` L406, `S904`)!
    noon_rb = (
        f'if $game_switches[{S_SLIVER_800}]\n'
        '  pbMessage(_INTL("MILESTONE: \'NOON, 1 MILE.\' Your shadow stretches long and grey across the stone, never growing an inch shorter."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("MILESTONE: \'NOON, 1 MILE.\' — Tucked right behind the weathered slate pillar, untouched by the quarter-to-noon light, gleams a Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_800}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'NOON 1 MILE Milestone (Ossaria Sliver 4/5)', 'at': [41, 34],
        'pages': [{'trigger': 'action', 'commands': [{'script': noon_rb}]}],
    })

    # CANON SECRET (`ROUTES.yaml`, `S903`): "A sundial that does work, for one minute."
    dial_rb = (
        f'if $game_switches[{S_SUNDIAL_800}]\n'
        '  pbMessage(_INTL("The brass gnomon\'s shadow has stretched back to a quarter to noon — but for one bright minute it moved true."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_flash(Color.new(255, 240, 170, 150), 14)\n'
        '  pbMessage(_INTL("As you step beside this secluded brass sundial, its shadow suddenly shrinks straight north to true noon — and for sixty clear seconds a hidden compartment clicks open!"))\n'
        '  pbReceiveItem(:WISEGLASSES)\n'
        f'  $game_switches[{S_SUNDIAL_800}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The One-Minute Working Sundial Secret', 'at': [70, 45],
        'pages': [{'trigger': 'action', 'commands': [{'script': dial_rb}]}],
    })

    # BARROW WATCH-KEEPER REST SHELTER (FREE FULL HEAL!)
    watch_rb = (
        'pbMessage(_INTL("Barrow Watch-Keeper: Antumbra has no noon — every sundial on this road stops at a quarter to twelve. Rest beneath our lantern awning before entering the Barrow of the Wardens?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP at the Barrow Shelter?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Watch-Keeper: Generations of Wardens sleep north of here with replica Plates on their breasts. Walk softly."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Barrow Watch-Keeper (Rest Shelter)', 'at': [46, 17],
        'pages': [{'graphic': {'sprite': 'trainer_EMBALMER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': watch_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:INVERSE`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Barrow Medium Ione', (22, 16), 'trainer_CHANNELER', 'down',
        'CHANNELER', 'Ione',
        'Every shadow on the Noonless Road points the same way as the dead Wardens\' tombs! Show me if your team can weather Inverse battle!',
        'The echoes remember every fight. This one will take a while to fade.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Noonless Hex Maniac Drusilla', (61, 35), 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Drusilla',
        'Quarter to noon, forever and ever! Turn back to Gravenmoor or break through my spectral guard toward the Slag Mesa!',
        'Behind the glass, everyone\'s expected. Even you. Walk east to the Slag Mesa.',
        field='INVERSE', sight=3,
    ))

    # Atmospheric Twilight Followers, Signs & Collectibles
    E.append(P6A._follower('Sundial Absol', (28, 35), 'ABSOL', 'right',
                           'A silent Absol watches its own long shadow stretching unchanged across the twilight flagstones.'))
    E.append(P6A._follower('Barrow Mimikyu', (40, 8), 'MIMIKYU', 'left',
                           'A shy Mimikyu hovers beside the entrance arch of the Barrow of the Wardens.'))
    E.append(P6A._follower('Moor Trevenant', (53, 45), 'TREVENANT', 'left',
                           'An ancient Trevenant stands like a grey spire overlooking the southern barrow grass.'))
    E.append(P6A._follower('Roadside Houndstone', (76, 28), 'HOUNDSTONE', 'left',
                           'A loyal Houndstone guards the eastern approach where twilight meets Cogsworth\'s slag haze.'))
    E.append(P6A._sign('West Gravenmoor Sign', (6, 11),
                       "THE NOONLESS ROAD (Antumbra, :INVERSE).\n← Gravenmoor (380) · ↑ Barrow of the Wardens (804) · → The Slag Mesa & Cogsworth (801)"))
    E.append(P6A._sign('Barrow Portal Sign', (32, 7),
                       "↑ BARROW OF THE WARDENS (804).\nEighteen alcoves on each side. Tread gently among the replica Plates."))
    E.append(P6A._sign('East Slag Mesa Sign', (80, 26),
                       "→ THE SLAG MESA (801, :WASTELAND) -> COGSWORTH.\nWhere Antumbra's twilight meets Zenith's cooled black slag."))
    E.append(P6A._item_ball((11, 35), 'MAXELIXIR'))
    E.append(P6A._item_ball((74, 9), 'DUSKBALL'))
    E.append(P6A._hidden_item((31, 46), 'SPELLTAG'))

    P6A._seal_cells(Lr, TID_LUMEN, [(6, 11), (32, 7), (80, 26), (41, 34), (70, 45)] + brazier_coords)
    _assert_no_stump_big(Lr, '800 The Noonless Road')
    _verify_no_walkable_water(Lr, TID_LUMEN, '800 The Noonless Road')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(1, 12), label='800 The Noonless Road',
        check_rubric=False, outdoor=True,
        must_be_clear=[(0, 12), (1, 12), (36, 2), (36, 4), (84, 28), (87, 28), (41, 35), (70, 46)],
    )

    spec = {
        'id': 800,
        'name': 'The Noonless Road',
        'parent': 380,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 50},
        'field': 'INVERSE',
        'tone': [-16, -18, 22, 24],
        'fog': {'name': 'prismfall_glass', 'opacity': 28, 'blend': 0, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_800,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(800, Lr, spec, '800_the_noonless_road.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_downflame_slag_mesa.py (Batch 6K): 800 The Noonless Road (88x56, TS 60, <-> 380, 804 & 801, NOON 1 MILE + Working Sundial).\n')
    return Lr


# =================================================================================================
# 10. MAP 801 — THE SLAG MESA (84x56, TS 61 PF Rejuv Forge, Industrial Slag-Falls & Slagglass, :WASTELAND)
#     EXACT INBOUND FROM 808 THE HUSH:        (34, 52, up)
#     LIVE SOUTH HUSH TRAIL:   (32..36, 55) -> 808 The Hush (34, 2, down)
#     LIVE WEST ANTUMBRA GATE: (0, 26..30)  -> 800 The Noonless Road (84, 28, left)
#     GUARDED EAST ROAD:       (83, 24..28) -> 811 The Smokestack Parade (`pbRgssExists?`)
#     CANON: `ABSOLITE` Mega Stone, Slagglass Sliver #1, Static Heatmor "Torch" Lv 67, Cooled-Slag Secret!
# =================================================================================================
def build_801():
    """The Slag Mesa: 84x56 towering industrial slag terraces, glowing slag-falls, Slagglass, ABSOLITE & Heatmor!"""
    W, H = 84, 56
    rng = random.Random(80101)
    kdict = {1: 'cvA5_k6', 2: 'cvA6_k6', 3: 'qy5_k6', 'default': 'cvA5_k6'}
    m = K.RMap(W, H, TID_FORGE, seed=80101, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'W': ('Sea deep', 'rejuvenation'),
        'c': ('Cave Pool', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Towering 3-Tier Industrial Slag Terraces (5-6 Row Volcanic-Basalt & Quarry Cliffs!) ---
    # Tier 1 (`ht=1`, South Hush Arrival Promenade `(34, 52)`, Lower Slag-Basin & Central Magma Chasm, y=36..56)
    # Tier 2 (`ht=2`, Mid-Mesa Industrial Highway linking West Noonless Gate `(4, 28)` -> East Smokestack Gate `(83, 26)`,
    #        plus Warning-Cairn Mesa Lip (`ABSOLITE`!), y=18..36 -> 5-row sheer slag cliff y=36..40!)
    # Tier 3 (`ht=3`, High Northern Mesa Crest — NW Cooled-Slag Secret Terrace & NE Slagglass Sanctuary, y=0..18 -> 5-row cliff y=18..22!)
    m.ht[:] = 1
    m.ht[18:36, 0:84] = 2         # Continuous Mid-Mesa Industrial Slag Highway (`(4, 28)` & `(80, 26)` spotless!)
    m.ht[0:18, 6:78] = 3          # High Northern Mesa Rim (NW Cooled Slag & NE Slagglass Pour!)
    # Carve central molten slag-fall notch (`x=34..50, y=24..46`) bridged by riveted iron-grate gantries!
    m.ht[24:46, 34:50] = 1
    # Framing south-west & south-east slag-heap buttresses (keeps South Hush Trail `x=30..39` wide open!)
    m.ht[45:56, 0:24] = 2
    m.ht[45:56, 54:84] = 2

    # Four Towering 5-6 Row Industrial Slag Stairways!
    m.stairs(24, 35, w=4, n=6, c='.')     # SW Mesa Ascent Stair (`ht=2 -> ht=1`, 6-row cvA6_k6, lands y=41!)
    m.stairs(54, 35, w=4, n=6, c='.')     # SE Mesa Ascent Stair (`ht=2 -> ht=1`, 6-row cvA6_k6, lands y=41!)
    m.stairs(18, 17, w=4, n=5, c='.')     # NW Cooled-Slag Terrace Stair (`ht=3 -> ht=2`, 5-row qy5_k6, lands y=22!)
    m.stairs(60, 17, w=4, n=5, c='.')     # NE Slagglass Sanctuary Stair (`ht=3 -> ht=2`, 5-row qy5_k6, lands y=22!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Glowing Warm PF Magma Slag-Falls & Cooled Black-Mirror Slagglass Pour (0 Walkable Water/Magma!) ---
    magma = np.zeros((H, W), dtype=bool)
    magma[31:45, 36:48] = True            # Central Warm Molten Slag-Fall Chasm (spanned by Industrial Gantry!)
    magma[4:12, 34:48] = True             # Upper Foundry Slag Discharge Pool!
    magma &= (~m.cliff)
    P6A._paint_auto_mask(m, magma, 'Magma', 'pf', cls_char='w')
    m.ht[magma] = 0

    slagglass = np.zeros((H, W), dtype=bool)
    slagglass[4:13, 52:60] = True         # THE SLAGGLASS — Cooled black mirror pour reflecting Antumbra Gate C!
    slagglass[46:53, 12:22] = True        # SW Quench Cooling Basin (well clear of SW stair landing!)
    slagglass &= (~m.cliff) & (~magma)
    P6A._paint_auto_mask(m, slagglass, 'Sea deep', 'rejuvenation', cls_char='W')
    m.ht[slagglass] = 0

    # --- 3. Sculpt Industrial Slag Highway, Iron-Grate Gantries & Value-Separated Wasteland Tiers! ---
    road = np.zeros((H, W), dtype=bool)
    road[45:56, 31:38] = True             # South Hush Arrival Road (`(34, 52)` & `(34, 55)` spotless!)
    road[40:47, 23:59] = True             # Lower Mesa Approach connecting SW & SE Stairs!
    road[25:32, 0:36] = True              # West Noonless Arrival Highway (`(4, 28)` & `(0, 28)` spotless!)
    road[24:31, 48:84] = True             # East Smokestack Departure Highway (`(80, 26)` & `(83, 26)` spotless!)
    road[25:30, 33:51] = True             # Central High Slag-Fall Iron Gantry (`x=34..50`!)
    road[21:36, 23:29] = True             # West Stair Link
    road[21:36, 53:59] = True             # East Stair Link
    road[11:23, 17:23] = True             # NW Stair & Cooled-Slag Secret Link
    road[11:23, 59:65] = True             # NE Stair & Slagglass Sanctuary Link
    road[10:16, 10:33] = True             # NW Cooled-Slag Terrace Promenade!
    road[8:16, 59:76] = True              # NE Slagglass Sanctuary Promenade (Heatmor "Torch" & Sliver #1)!

    t_road = [P1('lm_road0'), P1('lm_road1')]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'W'):
                continue
            if road[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] >= 2 else t_road[(x + y) % 2]
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = t_low[(x * 3 + y * 5) % 4]
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = t_shale[(x + y) % 4] if ((x + y) % 3 != 0) else t_low[(x + y) % 4]

    # Riveted Iron-Grate Industrial Slag-Fall Bridges casting crisp depthkit shadows!
    bridges = [
        P6A._paint_bridge_h(m, 34, 50, 26, 29, style='grate'),   # High Molten Slag-Fall Gantry!
        P6A._paint_bridge_h(m, 35, 49, 41, 44, style='grate'),   # Lower Quench-Basin Iron Span!
    ]

    # Wild Slag Mesa Wasteland Grass (`[801]` Land encounters, `K.SH_TALL`)!
    grass_rects = [
        (5, 19, 15, 24), (5, 32, 20, 34),
        (65, 19, 79, 23), (62, 32, 79, 34),
        (10, 4, 28, 9), (64, 4, 75, 8),
        (40, 48, 52, 53),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. Landmarks: Warning-Cairn (ABSOLITE), Slagglass Bubble, Durant Mound, Smokestack Derricks & Signs! ---
    bldgs = []
    # Industrial Smokestack Derricks & Foundry Relay Sheds overlooking Cogsworth!
    P6A._stamp_into(m, W, H, 'lm_mast', 31, 12, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_mast', 72, 19, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_small', 25, 45, solid=True, top_rows=2, record_bldg=bldgs)   # Nadir Scrap-Picker Shelter (clear of road!)

    brazier_coords = [(31, 52), (38, 52), (33, 25), (50, 25), (78, 24), (78, 30)]
    for nm, px, py in (
        # CANON MEGA STONE ABSOLITE WARNING-CAIRN ON THE MESA'S LIP (`base 29,31`)!
        ('pf_roadstone', 29, 30),
        # CANON SLAGGLASS BUBBLE (Ch16 Glassfall Sliver #1 `S905`, base 61,10!)
        ('cr_purple_t', 61, 8),
        # CANON COOLED SLAG FLOW SHAPED ROUND SOMETHING LARGE (`S907`, base 12,13!)
        ('pf_shrine', 12, 11),
        # Industrial Meridian Remediation Pylons, Generators & Rusted Banners!
        ('lm_pylon', 8, 24), ('lm_pylon', 76, 22),
        ('lm_gen', 53, 23), ('lm_gen', 14, 15),
        ('lm_banner', 30, 48), ('lm_banner', 68, 24),
        ('sk_rock_big', 71, 11),        # Durant Mound beside Heatmor "Torch"!
        ('pf_signpost', 30, 53),        # South Hush Trailhead Sign (base 30,54 — clear of brazier 31,52!)
        ('pf_signpost', 6, 25),         # West Noonless Gate Sign (base 6,26!)
        ('pf_signpost', 58, 25),        # Meridian Remediation Zone Sign (base 58,26!)
        ('pf_signpost', 79, 24),        # East Smokestack Parade Sign (base 79,25!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Industrial slag tracks & waste-iron scatter
    for x in range(10, 32):
        if m.ht[28, x] == 2 and not m.cliff[28, x] and not m.taken[28, x]:
            m.L[1, 28, x] = P1('lm_track_h')
    for x in range(52, 76):
        if m.ht[27, x] == 2 and not m.cliff[27, x] and not m.taken[27, x]:
            m.L[1, 27, x] = P1('lm_track_h')

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~magma) & (~slagglass) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('sk_boulder', 'fw_stone', 'nt_deadtree', 'sk_rock_big'), count=50)

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (34, 52), (34, 55), (0, 28), (4, 28), (80, 26), (83, 26),
        (25, 35), (25, 40), (55, 35), (55, 40), (19, 17), (19, 22), (61, 17), (61, 22),
        (29, 31), (29, 32), (12, 13), (12, 14), (61, 11), (68, 12), (30, 50),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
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
    print(f'  [801 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Live 808/800 & Guarded 811 Warps, ABSOLITE, Slagglass Sliver #1, Heatmor "Torch" & 4 Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Trail to The Hush', [(x, 55) for x in range(32, 37)], 808, 34, 2, 'down', se='Door enter')
    P6A._warp_strip(E, 'West Gate to The Noonless Road', [(0, y) for y in range(26, 31)], 800, 84, 28, 'left', se='Door enter')
    # Guarded East Exit -> 811 The Smokestack Parade (auto-activates when Batch 6L pours Map 811!)
    for ey in range(24, 29):
        E.append({
            'type': 'event', 'name': f'East Road to Smokestack Parade {ey}', 'at': [83, ey],
            'pages': [{
                'trigger': 'touch', 'through': True,
                'commands': [{
                    'if': 'pbRgssExists?("Data/Map811.rxdata")',
                    'then': [{'script': (
                        'pbSEPlay("Door enter", 80, 100)\n'
                        'pbFadeOutIn do\n'
                        '  $game_temp.player_new_map_id = 811\n'
                        '  $game_temp.player_new_x = 4\n'
                        '  $game_temp.player_new_y = 32\n'
                        '  $game_temp.player_new_direction = 6\n'
                        '  $scene.transfer_player\n'
                        'end'
                    )}],
                    'else': [
                        'Foundry Flagman: The Smokestack Parade into Cogsworth lies just ahead — chimney maintenance crews are clearing the soot vents along the causeway!',
                        {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
                    ],
                }],
            }],
        })

    # CANON HIDDEN MEGA STONE (`TRIAL_EVENTS.yaml` & `MEGA_EVOLUTION.md`): ABSOLITE (`badges >= 14`, warning-cairn!)
    # Graphic-less action event on the warning-cairn tile `(29, 31)` -> STANDON = 0!
    E.append(P6CL._mega_stone_event(
        801, (29, 31), 'ABSOLITE',
        hint_text='A black stone with a pale white streak glints beneath the mesa\'s warning-cairn. (Wait until you hold 14 Badges.)',
        found_text='Under the cairn, a black stone with a white streak, like a horn.',
        done_text='The mesa\'s warning-cairn stands quietly over the slag lip.',
        req_badges=14,
        name='Mega Stone: ABSOLITE',
    ))

    # CANON CH16 GLASSFALL SLIVER #1 (`story/35_SCRIPT_CH16.md` L46, `S905`): Slagglass Bubble!
    sliv_801_rb = (
        f'if $game_switches[{S_SLIVER_801}]\n'
        '  pbMessage(_INTL("The cooled Slagglass bubble hums softly, reflecting Antumbra\'s grey sky like black mirror-glass."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Suspended inside a humming bubble of black Slagglass glitters a flawless Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_801}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Slagglass Bubble (Ossaria Sliver 1/5)', 'at': [61, 10],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_801_rb}]}],
    })

    # CANON STATIC EVENTMON (`story/35_SCRIPT_CH16.md` L46, `S906`): HEATMOR "Torch" Lv 67 at Durant Mound!
    heatmor_rb = (
        f'if $game_switches[{S_HEATMOR_801}]\n'
        '  pbMessage(_INTL("The Durant mound rattles indignantly in peace now that Torch the Heatmor has moved on."))\n'
        'else\n'
        '  Pokemon.play_cry(:DURANT)\n'
        '  pbMessage(_INTL("(Angry metallic Durant cries rattle from inside the slag mound! Standing politely beside the entrance is a soot-glossy Heatmor, dining one ant at a time!)"))\n'
        '  Pokemon.play_cry(:HEATMOR)\n'
        '  if pbConfirmMessage(_INTL("Challenge the Slagglass Heatmor \'Torch\' (Lv 67, :WASTELAND)?"))\n'
        '    setBattleRule("field", :WASTELAND)\n'
        '    WildBattle.start(:HEATMOR, 67)\n'
        f'    $game_switches[{S_HEATMOR_801}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Heatmor "Torch" (Slagglass Static)', 'at': [68, 12],
        'pages': [
            {'graphic': {'sprite': 'Followers/HEATMOR', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': heatmor_rb}]},
            {'cond': {'switch': S_HEATMOR_801}, 'trigger': 'action', 'through': True,
             'commands': ['(Faint Durant chittering echoes safely inside the cooled slag mound.)']},
        ],
    })

    # CANON SECRET (`ROUTES.yaml`, `S907`): "A cooled slag flow shaped round something large."
    slag_shape_rb = (
        f'if $game_switches[{S_SLAG_SHAPE_801}]\n'
        '  pbMessage(_INTL("The cooled black slag forms a hollow mould the size of a sleeping colossus — whatever lay beneath walked away years ago."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  pbMessage(_INTL("This cooled iron-slag flow hardened cleanly around the silhouette of something enormous! Inside the hollow impression glints foundry-forged steel!"))\n'
        '  pbReceiveItem(:METALCOAT)\n'
        '  pbReceiveItem(:IRONBALL)\n'
        f'  $game_switches[{S_SLAG_SHAPE_801}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cooled Slag Silhouette Secret', 'at': [12, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': slag_shape_rb}]}],
    })

    # CANON NADIR THIRD-SHIFT SCRAP-PICKER NPC (`story/35_SCRIPT_CH16.md` L47) + FREE HEAL STOVE!
    scrap_rb = (
        'pbMessage(_INTL("Nadir Scrap-Picker: Day shift\'s Zenith folk. Night shift\'s ours. Third shift\'s anyone who\'ll take it. I\'m all three. You learn to sleep standing up. Like a horse. Like a sad horse."))\n'
        'if pbConfirmMessage(_INTL("Warm your hands and restore your party\'s HP and PP at the Scrap-Picker\'s brazier?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Scrap-Picker: Watch the Slagglass northeast — it hums like Antumbra, and there\'s a Heatmor camping right on top of the Durant colony."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Nadir Third-Shift Scrap-Picker (Rest Camp)', 'at': [28, 51],
        'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': scrap_rb}]}],
    })

    # 4 VERIFIED PBS TRAINERS (`:WASTELAND`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Meridian Surveyor Ferro', (16, 28), 'trainer_ENGINEER', 'right',
        'ENGINEER', 'Ferro',
        'Meridian Remediation Zone survey! Poison and Steel thrive in the Wasteland — let us log your combat telemetry!',
        'Telemetry noted! You handle Wasteland slag better than our bulldozers.',
        field='WASTELAND', sight=3,
    ))
    E.append(_trainer_ev(
        'Slag-Ridge Ace Lucasta', (31, 42), 'trainer_COOLTRAINER_F', 'right',
        'COOLTRAINER_F', 'Lucasta',
        'Just stepped out of The Hush and straight into Cogsworth\'s hammers? Wake your ears up with a real fight!',
        'Sharp instincts! The Smokestack Parade ahead is going to love you.',
        field='WASTELAND', sight=3,
    ))
    E.append(_trainer_ev(
        'Directorate Officer Kade', (55, 28), 'trainer_MERIDIAN_DIRECTORATE', 'left',
        'MERIDIAN_DIRECTORATE', 'Kade',
        'Papers! Nobody crosses the Slag Mesa gantries into Cogsworth without Directorate clearance!',
        'Stand down... the Director said you\'d show up on the eastern road.',
        field='WASTELAND', sight=3,
    ))
    E.append(_trainer_ev(
        'Directorate Officer Mallory', (72, 27), 'trainer_MERIDIAN_DIRECTORATE', 'left',
        'MERIDIAN_DIRECTORATE', 'Mallory',
        'Unity through industry! Step off the Smokestack approach before I call the Strade Works patrol!',
        'Fine — pass on to the Smokestack Parade. Magnus and Voss are waiting in Cogsworth.',
        field='WASTELAND', sight=3,
    ))

    # Atmospheric Wasteland/Steel Followers, Remediation Signs & Collectibles
    E.append(P6A._follower('Slag Excadrill', (18, 13), 'EXCADRILL', 'right',
                           'An iron-clawed Excadrill tunnels effortlessly through a cooled basalt slag-crust!'))
    E.append(P6A._follower('Foundry Orthworm', (44, 42), 'ORTHWORM', 'left',
                           'A cheerful Orthworm munches happily on scrap iron bolts beside the lower quench-bridge.'))
    E.append(P6A._follower('Mesa Copperajah', (65, 31), 'COPPERAJAH', 'left',
                           'A weathered Copperajah trumpets softly toward Cogsworth\'s smoking skyline.'))
    E.append(P6A._follower('Gantry Revavroom', (65, 14), 'REVAVROOM', 'down',
                           'A rattling Revavroom revs its exhaust near the edge of the humming Slagglass!'))
    E.append(P6A._sign('South Hush Trailhead Sign', (30, 54),
                       "THE SLAG MESA (Borderland Elowen/Zenith, :WASTELAND).\n↓ The Hush (808) · ← The Noonless Road (800) · → Smokestack Parade & Cogsworth (811)"))
    E.append(P6A._sign('West Noonless Gate Sign', (6, 26),
                       "← THE NOONLESS ROAD (800, Antumbra).\nWhere the sun freezes at a quarter to twelve."))
    E.append(P6A._sign('Meridian Remediation Sign', (58, 26),
                       "REMEDIATION ZONE — UNITY THROUGH INDUSTRY. (The iron signboard is flaking away in rust.)"))
    E.append(P6A._sign('East Smokestack Parade Sign', (79, 25),
                       "→ THE SMOKESTACK PARADE (811) -> COGSWORTH FOUNDRY DISTRICT (400)."))
    E.append(P6A._item_ball((14, 21), 'BLACKSLUDGE'))
    E.append(P6A._item_ball((74, 33), 'MAXPOTION'))
    E.append(P6A._hidden_item((46, 51), 'ASSAULTVEST' if False else 'NUGGET'))

    P6A._seal_cells(Lr, TID_FORGE, [(30, 54), (6, 26), (58, 26), (79, 25), (29, 31), (61, 10), (12, 13)] + brazier_coords)
    _assert_no_stump_big(Lr, '801 The Slag Mesa')
    _verify_no_walkable_water(Lr, TID_FORGE, '801 The Slag Mesa')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(34, 52), label='801 The Slag Mesa',
        check_rubric=False, outdoor=True,
        must_be_clear=[(34, 52), (34, 55), (0, 28), (4, 28), (80, 26), (83, 26), (29, 32), (61, 11), (67, 12)],
    )

    spec = {
        'id': 801,
        'name': 'The Slag Mesa',
        'parent': 400,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'WASTELAND',
        'tone': [16, -6, -14, 18],
        'fog': {'name': 'smoke', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_801,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(801, Lr, spec, '801_the_slag_mesa.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_downflame_slag_mesa.py (Batch 6K): 801 The Slag Mesa (84x56, TS 61, <-> 808, 800 & 811, ABSOLITE + Slagglass + Heatmor).\n')
    return Lr


# =================================================================================================
# PROOF SHEET 255 RENDERER (100% Portable PRISMFALL_GFX, 10 Overviews + 18 Live 1:1 512x384 Viewports!)
# =================================================================================================
def render_proof_255():
    """Compose Proof Sheet 255 (width=1280px): 10 full-map overviews + 18 live 1:1 512x384 viewports!"""
    mids = [773, 780, 781, 783, 784, 785, 788, 790, 800, 801]
    titles = {
        773: '773 The Vertebrae',
        780: '780 The Jawbone Ridge',
        781: '781 Hindmoor',
        783: '783 Duneholt Undersands',
        784: '784 Darkglass Mine 1F',
        785: '785 Darkglass Mine B1F',
        788: '788 Stonesleep',
        790: '790 Downflame Road',
        800: '800 The Noonless Road',
        801: '801 The Slag Mesa',
    }
    rendered = {mid: P6FC._render_live_map(mid) for mid in mids}

    viewports = [
        (773, 32, 114, '773 The Vertebrae - Exact 761 Arrival & Drum 1 Arch (32, 114)'),
        (773, 32, 54, '773 The Vertebrae - Third Vertebra Trial & Bridge (32, 54)'),
        (773, 41, 85, '773 The Vertebrae - Meridian Drill Nine Survey Post (41, 85)'),
        (780, 4, 28, '780 The Jawbone Ridge - Exact 770 Arrival & Resin Tree (4, 28)'),
        (780, 48, 14, '780 The Jawbone Ridge - Darkglass Headframe & Bone-Teeth (48, 14)'),
        (781, 55, 28, '781 Hindmoor - Border Stones, Pip & Airship Trigger (55, 28)'),
        (781, 35, 39, '781 Hindmoor - Standing Mirror-Pool & PSYCHIUMZ Ridge (35, 39)'),
        (781, 20, 54, "781 Hindmoor - Edda's Staithe & Dovetail Mooring (20, 54)"),
        (783, 27, 46, '783 Duneholt Undersands - Dry-Well Landing & Dig Camp (27, 46)'),
        (783, 27, 12, '783 Duneholt Undersands - GROUDON Boss & Sahar Glyph Hall (27, 12)'),
        (784, 22, 37, '784 Darkglass Mine 1F - Exact 363 Arrival & Blast Door A (22, 37)'),
        (785, 27, 12, '785 Darkglass Mine B1F - Marchetti Raid, Larch & FAIRIUMZ (27, 12)'),
        (788, 30, 24, '788 Stonesleep - Sahar Braille Monolith & Fossil Basin (30, 24)'),
        (788, 14, 10, '788 Stonesleep - West Rock Chamber (PG_REGI_ROCK) (14, 10)'),
        (790, 14, 4, '790 Downflame Road - Exact 380 Arrival & Downward Candles (14, 4)'),
        (790, 42, 12, '790 Downflame Road - Hilltop Lantern Hospice & Stairs (42, 12)'),
        (800, 36, 6, '800 The Noonless Road - Exact 804 Barrow Portal & Sundials (36, 6)'),
        (801, 34, 50, '801 The Slag Mesa - Exact 808 Arrival, ABSOLITE & Gantry (34, 50)'),
        (801, 64, 11, '801 The Slag Mesa - Slagglass Pour, Sliver #1 & Heatmor (64, 11)'),
        (801, 42, 28, '801 The Slag Mesa - Molten Slag-Fall Iron Gantry (42, 28)'),
    ]

    try:
        font_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
        font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
    except Exception:
        font_h = ImageFont.load_default()
        font_s = ImageFont.load_default()

    CW = 1280
    pad = 12
    ov_cols = 5
    ov_w = (CW - pad * (ov_cols + 1)) // ov_cols  # 241px
    ov_h = 186
    ov_cap = 22
    header_h = 40
    sec2_h = 34
    vp_w, vp_h = 512, 384
    vp_cap = 22
    vp_rows = (len(viewports) + 1) // 2
    vp_gap_x = (CW - 2 * vp_w) // 3

    CH = header_h + 2 * (ov_h + ov_cap + pad) + 14 + sec2_h + vp_rows * (vp_h + vp_cap + pad) + pad
    canvas = Image.new('RGB', (CW, CH), (18, 22, 32))
    draw = ImageDraw.Draw(canvas)

    draw.text((pad, 11),
              'POKEMON PRISMFALL - ACT IV BATCH 6K: VERTEBRAE, JAWBONE, HINDMOOR, UNDERSANDS, DARKGLASS & SLAG MESA (459 -> 469)',
              fill=(232, 238, 250), font=font_h)

    for idx, mid in enumerate(mids):
        r, c = divmod(idx, ov_cols)
        x = pad + c * (ov_w + pad)
        y = header_h + r * (ov_h + ov_cap + pad)
        draw.rectangle([x - 1, y - 1, x + ov_w, y + ov_h + ov_cap], fill=(28, 34, 48), outline=(66, 78, 104))
        img, mw, mh = rendered[mid]
        lbl = f'{titles[mid]} ({mw}x{mh})'
        draw.text((x + 4, y + 4), lbl[:31], fill=(214, 224, 245), font=font_s)
        thumb = img.convert('RGB')
        thumb.thumbnail((ov_w - 6, ov_h - 6), Image.Resampling.LANCZOS)
        tx = x + (ov_w - thumb.width) // 2
        ty = y + ov_cap + (ov_h - thumb.height) // 2
        canvas.paste(thumb, (tx, ty))

    y_sec2 = header_h + 2 * (ov_h + ov_cap + pad) + 14
    draw.rectangle([0, y_sec2 - 4, CW, y_sec2 + 24], fill=(26, 32, 46))
    draw.text((pad, y_sec2 + 2),
              'LIVE 1:1 512x384 (16x12 TILE) ARRIVAL & HERO-LANDMARK CAMERA VIEWPORTS (ZERO DOWNSCALING, LIVE SPRITES)',
              fill=(235, 240, 252), font=font_h)

    y_vp0 = y_sec2 + sec2_h
    for idx, (mid, cx0, cy0, cap) in enumerate(viewports):
        r, c = divmod(idx, 2)
        x = vp_gap_x + c * (vp_w + vp_gap_x)
        y = y_vp0 + r * (vp_h + vp_cap + pad)
        draw.rectangle([x - 2, y - 2, x + vp_w + 1, y + vp_h + vp_cap + 1], fill=(28, 34, 48), outline=(78, 92, 122))
        draw.text((x + 6, y + 4), cap, fill=(224, 232, 248), font=font_s)
        img, mw, mh = rendered[mid]
        crop = P6FC._crop_vp(img, mw, mh, cx0, cy0).convert('RGB')
        canvas.paste(crop, (x, y + vp_cap))

    os.makedirs(os.path.dirname(PROOF_255_PATH), exist_ok=True)
    canvas.save(PROOF_255_PATH, optimize=True)
    print(f'  -> Saved Proof 255 ({CW}x{CH}px) to {PROOF_255_PATH}')
    return PROOF_255_PATH


def build_all():
    print('=== Building Batch 6K Part C: Downflame Road, Noonless Road & Slag Mesa (790, 800, 801) ===')
    out = {}
    out[790] = build_790()
    out[800] = build_800()
    out[801] = build_801()
    print('=== Part C COMPLETE (3/3 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    if '--proof' in sys.argv:
        render_proof_255()
    else:
        build_all()
