#!/usr/bin/env python3
"""mapgen/layouts/batch6g_ashkaar_fen_isle.py — Act III Batch 6G (Part A):
The Weeping Fen, Lantern Isle, The Cinderglass Barrens & The Petrified Ashwood
(4 Grand v2 Maps: 648 The Weeping Fen, 658 Lantern Isle, 662 The Cinderglass Barrens, 663 The Petrified Ashwood).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 648 The Weeping Fen (74x56, TS 58 PF Rejuv Locks, Outdoor Bleed Peat-Marsh, :BLEED):
      Haunted Bleed fen south of Mirefen & Leechman's Walk where rain drifts upward out of glowing pools:
      * EXACT LIVE NORTH LANDINGS from built `220_mirefen.yaml` `(20, 2, down)` AND `640_leechmans_walk.yaml`
        `(20, 4, down)` 100% spotless on the arrival boardwalk!
      * LIVE NW Pier `(18..22, 0)` -> `220 Mirefen (21, 38, up)` & NE Causeway `(52..56, 0)` -> `640 (20, 53, up)`!
      * Half-sunk **Drowned Chapel** centerpiece (`cx=37`) hosting canon Ch7 **Brother Wick** scene
        (`V127 == 3 -> 4`, `S119 CH7_WICK_DONE`, talk-down vs `:HOLLOW_WICK` "Wick" battle, 4 Bereaved on straw)!
      * Field Notes pop-up trigger, upward-drifting mist (`sy: -2`), Secret Sunk Chapel Bell (`S807` ->
        `CLEANSETAG` + `SPELLTAG`), wild `[648]` grass, and ALL 1 verified PBS trainer (`CHANNELER Lenore`)!
  - 658 Lantern Isle (72x56, TS 56 PF Rejuv Shore, Outdoor Volcanic-Sand Island, :BEACH):
      Optional steaming island in Lake Sallow crowned by a towering 16-tile-tall unlit lighthouse:
      * EXACT LIVE NORTH LANDING from built `641_lake_sallow.yaml`: `(16, 4, down)` 100% spotless!
      * LIVE North Ferry Pier `(14..18, 0)` -> `641 Lake Sallow (43, 53, up)`!
      * Monumental 16-tile-tall `lighthouse` (5x16) on East Summit Headland (`ht=2`) + Keeper's Cottage (`sh_cot`),
        Keeper's Logbook (`S808` -> `LUMINOUSMOSS` + `BIGPEARL`), South Cove friendly **Lapras** (`Followers/LAPRAS`,
        `S809` -> `MYSTICWATER` / optional Lv 36 battle!), Surfable `RJ Ocean`/`RJ Sea deep` ring (0 walkable water!),
        wild `[658]` beach grass, and ALL 5 verified PBS trainers (`Kiki`, `Leilani`, `Noelani`, `Keoni`, `Makoa`)!
  - 662 The Cinderglass Barrens (130x90, TS 61 PF Rejuv Forge, Outdoor Volcanic Ash Desert, :ASHEN_WASTE):
      Borderland M obsidian-dune war road connecting Ashkaar (`660`) north to Glasswake (`670`) & east to `663`:
      * EXACT LIVE SOUTH LANDING from built `660_the_ashmarch.yaml`: `(65, 86, up)` 100% spotless!
      * EXACT LIVE NORTH LANDING from built `670_glasswake.yaml`: `(65, 4, down)` 100% spotless!
      * LIVE South `(63..68, 89)` -> `660 (60, 2, down)`, LIVE North `(63..68, 0)` -> `670 (37, 53, up)`,
        LIVE East Trail `(129, 42..46)` -> `663 (2, 28, right)`, AND LIVE **Secret Obsidian Lava Tube**
        (`pf_minemouth` at `(104, 21)`, doorway `(105, 23)`) -> `663 (22, 10, down)` (`S810` -> `HEATROCK` + `CHARCOAL`)!
      * Ashkaar Legion drilling bivouac (Legion Medic free heal), Ossarian bone-carts, magma fissures spanned
        by iron-grate bridges, wild `[662]` ash grass, and ALL 3 verified PBS trainers (`Varrick`, `Slag`, `Gideon`)!
  - 663 The Petrified Ashwood (78x56, TS 61 PF Rejuv Forge, Outdoor Petrified Volcanic Forest, :ASHEN_WASTE):
      Eerie ash-petrified forest of stone trunks east of the Cinderglass Barrens:
      * LIVE West Trail `(0, 26..30)` <-> `662 (126, 44, left)` (arrival `(2, 28, right)`)!
      * LIVE NW Lava Tube (`pf_minemouth` at `(21, 7)`, doorway `(22, 9)`) <-> `662 (105, 25, down)` (arrival `(22, 10, down)`)!
      * Central Petrified Heart Clearing with motionless **Sudowoodo** (`Followers/SUDOWOODO`), Secret Living-Heart
        Stone Tree (`S811` -> `HARDSTONE` + `FIRESTONE`), wild `[663]` grass, and ALL 3 verified PBS trainers
        (`Alaric`, `Petros`, `Sybil`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6g_ashkaar_fen_isle.py
"""
import os
import random
import sys

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK  # registers sdc / cvZ / lmw / qy kits
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_ashkaar_highways as P6EH
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents,
    _embed_minemouth, _seal_cutoff_rims,
)

TID_SHORE = 56   # 658 Lantern Isle (Ocean, Sea deep, Sand shore, Sea(Grass), DirtDark, Gravel Spring, Dirt)
TID_LOCKS = 58   # 648 The Weeping Fen (Sea Cave, Cave Pool, Lock Water, Waterfall)
TID_FORGE = 61   # 662 The Cinderglass Barrens, 663 The Petrified Ashwood (PF Magma, PF Cave Pool, Sea deep)

POS_648 = [0, 19, 12]
POS_658 = [0, 22, 11]
POS_662 = [0, 23, 5]
POS_663 = [0, 24, 5]

# Canonical Story Flag IDs (`design/FLAGS.md`)
V_CH7_STEP = 127
S_CH7_WICK_DONE = 119

# Local Batch 6G Part A Switches (reserved 807..811 — verified 100% free repo-wide!)
S_FEN_BELL_648 = 807        # 648 The Weeping Fen: Secret Sunk Chapel Bell / Medicine-Runner's Sack cache
S_ISLE_LOGBOOK_658 = 808    # 658 Lantern Isle: Unlit Lighthouse Keeper's Logbook & Lamp-Oil Cache
S_ISLE_LAPRAS_658 = 809     # 658 Lantern Isle: South Cove Friendly Lapras encounter/gift
S_LAVATUBE_662 = 810        # 662 The Cinderglass Barrens: Secret Obsidian Lava-Tube discovery cache
S_LIVING_TREE_663 = 811     # 663 The Petrified Ashwood: Secret Living-Heart Stone Tree cache


def _fill_petrified_forest(m, W, H, mask, rng, stamps=('nt_deadtree', 'gd_spire', 'ak_boulder', 'ak_rock2'),
                           step_x=3, step_y=3):
    """Fill dense overlapping petrified stone-trunk & volcanic crag perimeter walls cleanly."""
    placed = np.zeros((H, W), dtype=bool)
    for y in range(-1, H - 2, step_y):
        for x in range(0, W - 2, step_x):
            ox = x + (1 if ((y + 1) // max(1, step_y)) % 2 else 0)
            sn = rng.choice(stamps)
            sw, sh = STAMPS[sn]['w'], STAMPS[sn]['h']
            by = y + sh - 1
            if ox + sw > W or by < 0 or by >= H:
                continue
            if not mask[by, ox:ox + sw].all():
                continue
            if m.cliff[by, ox:ox + sw].any() or m.taken[by, ox:ox + sw].any():
                continue
            if placed[by, ox:ox + sw].any():
                continue
            P6A._stamp_into(m, W, H, sn, ox, y, solid=True, top_rows=max(1, sh - 2))
            placed[max(0, by - 1):min(H, by + 1), ox:ox + sw] = True


# =================================================================================================
# 1. MAP 648 — THE WEEPING FEN (74x56, TS 58 PF Rejuv Locks, Outdoor Bleed Peat-Marsh, :BLEED)
#    CRITICAL LIVE INCOMING WARPS:
#      - 220_mirefen.yaml -> 648 (20, 2, down)
#      - 640_leechmans_walk.yaml -> 648 (20, 4, down)
# =================================================================================================
def build_648():
    """The Weeping Fen: Haunted Nadir Bleed peat-marsh where rain rises upward from weeping blue pools,
    centering on the half-sunk Drowned Chapel where Brother Wick tends four Bereaved on straw (Ch7)."""
    W, H = 74, 56
    cx = 37
    rng = random.Random(64801)
    z_kit = 'cvZ5_f6' if 'cvZ5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'rw5_f6', 2: z_kit, 3: 'rw5_f6', 'default': 'rw5_f6'}
    m = K.RMap(W, H, TID_LOCKS, seed=64801, water='Sea Cave', kit=kdict)
    m.auto = {
        'w': ('Sea Cave', 'pf'),
        'p': ('Cave Pool', 'pf'),
        'l': ('Lock Water', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 5-Row Marsh Bluffs & Vast Weeping Bleed Lagoon ---
    # Keep water basins flat at ht=1 during m.cliffs() so zero phantom cliff-foot bars appear in water!
    m.ht[:] = 1
    # West Twilight Rim Bluff (`ht=2`, y=15..33, x=0..13) & East Weeping Rim Bluff (`ht=2`, y=18..35, x=61..74)
    m.ht[15:33, 0:13] = 2
    m.ht[18:35, 61:74] = 2
    # South Chapel Reliquary Bluff (`ht=2`, y=46..56, x=22..52) framing the Drowned Chapel backdrop!
    m.ht[46:56, 22:52] = 2
    m.ht[46:50, 22:26] = 1
    m.ht[46:50, 48:52] = 1
    # Stairs climbing the West Bluff (`x=6..8, ylip=32 -> lands y=37`) & East Overlook Bluff (`x=65..67, ylip=34 -> lands y=39`)
    m.stairs(6, 32, w=3, n=5, c='.')
    m.stairs(65, 34, w=3, n=5, c='.')

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Vast Dark Peat-Marsh Water (`PF Sea Cave`, Surfable, tag=7, impassable on foot) with Dry Peat-Islets!
    # End marsh cleanly at y=49 so southern rim pine canopy (y=50..55) never spills over water tiles!
    marsh_mask = np.zeros((H, W), dtype=bool)
    marsh_mask[6:50, 4:70] = True
    dry_islets = [
        (12, 0, 28, 15),      # NW Mirefen/Leechman Arrival Wharf (`(20,2)` & `(20,4)` 100% spotless!)
        (47, 0, 62, 14),      # NE Leechman's Walk Boardwalk Arrival!
        (13, 17, 23, 28),     # Mid-West Marsh Grass & Lenore's Vigil Islet!
        (51, 16, 61, 28),     # Mid-East Weeping Reed Islet!
        (25, 22, 50, 44),     # GRAND CENTRAL DROWNED CHAPEL ISLAND (`cx=37`, Wick + 4 Bereaved!)
        (4, 32, 20, 49),      # SW Sunk Bell, West Bluff Stair & Secret Medicine-Runner's Alcove Islet!
        (55, 34, 71, 49),     # SE Bleed Marsh Grass & East Bluff Stair Islet!
    ]
    for x0, y0, x1, y1 in dry_islets:
        marsh_mask[y0:y1, x0:x1] = False
    marsh_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, marsh_mask, 'Sea Cave', 'pf', cls_char='w')
    m.ht[marsh_mask] = 0

    # Glowing Cyan-Blue Weeping Pools (`PF Cave Pool`) pulsing inside the dark fen & framing the Drowned Chapel!
    weep_mask = np.zeros((H, W), dtype=bool)
    weep_mask[10:19, 30:44] = True      # North Weeping Mirror Pool between Arrival & Chapel!
    weep_mask[27:36, 19:25] = True      # West Chapel Moat Pool
    weep_mask[27:36, 50:56] = True      # East Chapel Moat Pool
    weep_mask[41:48, 17:24] = True      # SW Weeping Pool
    weep_mask[41:48, 51:58] = True      # SE Weeping Pool
    weep_mask &= marsh_mask
    P6A._paint_auto_mask(m, weep_mask, 'Cave Pool', 'pf', cls_char='p')

    # Value-Separated Damp Flagstone Chapel Floor & Timber Causeway Roads
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:14, 18:23] = True       # NW Arrival Pier (`(20, 2)` & `(20, 4)` spotless!)
    road_mask[0:14, 52:57] = True       # NE Return Causeway to 640 Leechman's Walk!
    road_mask[8:13, 18:57] = True       # North Marsh Transverse Boardwalk!
    road_mask[12:24, 15:20] = True      # West Route down to Lenore's Islet
    road_mask[12:24, 54:59] = True      # East Route down to Reed Islet
    road_mask[24:29, 15:60] = True      # Mid-Fen Chapel Approach Avenue!
    road_mask[24:43, 30:45] = True      # Central Drowned Chapel Nave (`cx=37`)!
    road_mask[37:42, 6:31] = True       # SW Sunk Bell & West Bluff Trail
    road_mask[20:38, 6:10] = True       # West Bluff Overlook Trail!
    road_mask[38:43, 44:68] = True      # SE Trail & East Bluff Stair Approach
    road_mask[23:40, 65:69] = True      # East Bluff Overlook Trail!

    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    low_f = [P1('lm_low0'), P1('lm_low1'), P1('lm_road0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            if 29 <= x <= 45 and 26 <= y <= 41:
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0
            elif road_mask[y, x]:
                m.L[0, y, x] = pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif m.ht[y, x] >= 2:
                m.L[0, y, x] = low_f[(x + y) % 3]

    # Elevated Weathered Timber Stilt-Bridges over the Weeping Fen (depthkit casts crisp under-bridge shadows!)
    bridges = [
        P6A._paint_bridge_h(m, 26, 49, 9, 12, style='fw'),    # North Pier <-> NE Causeway Grand Boardwalk!
        P6A._paint_bridge_v(m, 16, 19, 13, 19, style='fw'),   # NW Pier -> West Vigil Islet
        P6A._paint_bridge_v(m, 54, 57, 12, 18, style='fw'),   # NE Pier -> East Reed Islet
        P6A._paint_bridge_h(m, 21, 27, 24, 27, style='fw'),   # West Vigil Islet -> Drowned Chapel West Entry!
        P6A._paint_bridge_h(m, 48, 53, 24, 27, style='fw'),   # Drowned Chapel East Entry -> East Reed Islet!
        P6A._paint_bridge_h(m, 18, 27, 38, 41, style='fw'),   # Drowned Chapel -> SW Sunk Bell Alcove!
        P6A._paint_bridge_h(m, 48, 57, 39, 42, style='fw'),   # Drowned Chapel -> SE Bleed Grass Islet!
    ]

    # --- 2. HERO CENTERPIECE: THE DROWNED CHAPEL (`cx=37`) + Bleed Fen Architecture ---
    bldgs = []
    # Half-sunk Chapel Apse / Ruined Nave Framing (`nr_ruin`, `nr_col`, `gd_spire`, `sh_arch`!)
    P6A._stamp_into(m, W, H, 'sh_arch', 34, 24, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'nr_ruin', 27, 27, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'nr_ruin', 44, 27, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_shrine', 36, 29, solid=True, top_rows=1, record_bldg=bldgs)  # Drowned Chapel Altar!
    P6A._stamp_into(m, W, H, 'gl_shed', 13, 3, solid=True, top_rows=2, record_bldg=bldgs)    # Mirefen Wharf Toll-Shed!
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 57, 3, solid=True, top_rows=2, record_bldg=bldgs)

    # Sunken Chapel Colonnade Pillars, Glass Bleed Spires, Straw Pallets & Lantern Poles
    for sx, sy in ((28, 32), (45, 32), (28, 37), (45, 37), (32, 41), (41, 41), (31, 48), (42, 48)):
        P6A._stamp_into(m, W, H, 'nr_col', sx, sy, solid=True, top_rows=1)
    for gx, gy in ((26, 23), (47, 23), (10, 40), (61, 40), (35, 48), (39, 48)):
        P6A._stamp_into(m, W, H, 'gd_spire', gx, gy, solid=True, top_rows=2)
    # Straw bedding for the four Bereaved inside the Drowned Chapel (`pf_hayrick` flanking the nave!)
    for hx, hy in ((31, 33), (42, 33), (31, 37), (42, 37)):
        P6A._stamp_into(m, W, H, 'pf_hayrick', hx, hy, solid=True, top_rows=1)
    # Sunk Chapel Bell-Post in the SW Alcove (`S807`) + Ghostly Blue/Iron Fen Lanterns
    for nm, px, py in (
        ('pf_bellpost', 11, 41),
        ('pf_lantern', 17, 7), ('pf_lantern', 23, 7),
        ('pf_lantern', 51, 7), ('pf_lantern', 57, 7),
        ('pf_lantern', 33, 29), ('pf_lantern', 41, 29),
        ('pf_lantern', 14, 23), ('pf_lantern', 58, 22),
        ('fw_brazier', 33, 35), ('fw_brazier', 41, 35),
        ('hb_boat1', 25, 4), ('hb_posts2', 13, 9), ('hb_posts2', 60, 9),
        ('sh_campfire', 56, 20),
        ('nt_deadtree', 12, 18), ('nt_deadtree', 59, 17),
        ('nt_deadtree', 7, 43), ('nt_deadtree', 64, 43),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Reeds & Bleed Shards around marsh pools
    for rx, ry in ((14, 13), (26, 13), (48, 12), (59, 12), (24, 34), (50, 34), (15, 46), (59, 46)):
        P6A._stamp_into(m, W, H, rng.choice(('fw_reeds0', 'fw_reeds1', 'nt_reed0', 'nt_reed1')), rx, ry, solid=False)

    # Dense Overlapping Deadwood & Dark Pine Rim Walls on Bluffs & Corners
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:15, 0:13] = True
    canopy_mask[0:15, 61:74] = True
    canopy_mask[45:56, 0:74] = True
    canopy_mask[15:32, 0:5] = True
    canopy_mask[18:34, 69:74] = True
    canopy_mask[17:24, 13:16] = True
    canopy_mask[40:48, 25:31] = True
    canopy_mask &= (~road_mask) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_pine_a', 'nt_pine_blue', 'nt_pine_purp', 'nt_deadtree', 'tr_pine'),
                 step_x=2, step_y=2)

    # Wild `[648]` Weeping Fen Tall Grass Patches (Galarian Corsola, Koffing, Mareanie, Shiinotic, Gloom, Weezing_1!)
    _paint_grass_patches(m, [
        (11, 20, 15, 26),
        (52, 18, 56, 23),
        (59, 41, 66, 46),
        (8, 37, 14, 40),
        (26, 39, 29, 43),
        (46, 39, 49, 43),
        (56, 24, 60, 27),
        (14, 24, 19, 27),
    ])

    # Crisp Natural Ground Dressings (Bleed shards, weeping puddles, mossy pebbles — ZERO pebbles on bridges!)
    _dress_ground_natural(m, W, H, [
        P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2'),
        P1('cv_mud0'), P1('cv_mud1'), P1('cv_fung0'), P1('cv_fung1'),
        P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_rocks_s0'),
    ], rng, road_mask, prob=0.88, exclude_rects=[(17, 0, 24, 14), (29, 26, 45, 41), (51, 0, 58, 14), (9, 40, 14, 46)])

    # 100% WATER-SAFE Bleed Fen Water Accents: lush upward-drifting marsh mist (`lm_steam0/1` pr=2, Surfable!),
    # marsh lilies (`nt_lily`), sunken pilings (`hb_post1/2`), and organic shoal stones (`cs_wrock*`)!
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2'), P1('cs_wrockb0')]
    for y in range(6, 50):
        for x in range(4, 70):
            if marsh_mask[y, x] and m.cls[y, x] in ('w', 'p') and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                in_mirror = (31 <= x <= 43 and 11 <= y <= 18)
                ok_top = (y - 1 >= 6 and marsh_mask[y - 1, x] and m.cls[y - 1, x] in ('w', 'p') and m.L[2, y - 1, x] == 0)
                r = rng.random()
                if in_mirror:
                    if r < 0.28 and ok_top:
                        P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                    elif r < 0.42 and ok_top:
                        P6A._stamp_into(m, W, H, 'nt_lily', x, y - 1, solid=True, top_rows=1)
                else:
                    if r < 0.36 and ok_top:
                        P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                    elif r < 0.56 and ok_top:
                        P6A._stamp_into(m, W, H, 'nt_lily', x, y - 1, solid=True, top_rows=1)
                    elif r < 0.66 and ok_top:
                        P6A._stamp_into(m, W, H, rng.choice(('hb_post1', 'hb_post2')), x, y - 1, solid=True, top_rows=1)
                    elif r < 0.84:
                        m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'p', 'b') and m.L[1, y, x] == 0:
                if not (18 <= x <= 23 and y <= 8) and not (52 <= x <= 57 and y <= 8) and not (29 <= x <= 45 and 26 <= y <= 41):
                    if rng.random() < 0.26:
                        m.L[1, y, x] = rng.choice((P1('lm_bleed0'), P1('lm_bleed1')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~m.cliff) & (~m.taken)
    acc_mask[40:46, 9:15] = False
    acc_mask[25:42, 29:46] = False
    acc_mask[21:42, 61:71] = False
    acc_mask[18:40, 4:12] = False
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_deadtree', 'nt_pine_blue', 'nt_pine_purp', 'nt_bush0', 'nt_fern0', 'gd_shard0'), count=145)

    Lr = RC.resolve(m.L, TID_LOCKS).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_LOCKS, start=(20, 4), rng=rng,
                      canopy_keys=('nt_pine_a', 'nt_pine_blue', 'nt_deadtree'))

    # Apply Prismfall v2 Directional Cast Shadows + Under-Bridge Shadows + Cliff-Base AO
    avoid_pts = [(20, 2), (20, 4), (54, 2), (37, 33), (37, 36), (11, 44)]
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
    print(f'  [648 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (220, 640), Canon Ch7 Brother Wick Scene, Field Notes, Secret S807 & Lenore ---
    E = []
    # LIVE NW Pier -> `220 Mirefen (21, 38, 'up')` (220 transfers to 648 `(20, 2, down)`)!
    P6A._warp_strip(E, 'North-West Pier to Mirefen', [(x, 0) for x in range(18, 23)], 220, 21, 38, 'up', se='Door exit')
    # LIVE NE Causeway -> `640 Leechman's Walk (20, 53, 'up')` (640 transfers to 648 `(20, 4, down)`)!
    P6A._warp_strip(E, "North-East Walk to Leechman's Walk", [(x, 0) for x in range(52, 57)], 640, 20, 53, 'up', se='Door exit')

    # Canon Ch7 Field Notes Pop-up (`through: True`, fires once when stepping onto the fen boardwalk!)
    fn_rb = (
        'pbSEPlay("GUI sel decision", 75, 100) rescue nil\n'
        'pbMessage(_INTL("FIELD NOTES — THE WEEPING FEN (BLEED):\\nRain falls upward here. The pools cry. I don\'t know why the pools cry.\\n(Larch, in the margin: \'Nobody knows why pools cry. Come out of the pools.\')"))\n'
        '$game_self_switches[[648, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    for idx, fx in enumerate((18, 19, 20, 21, 22), 1):
        E.append({
            'type': 'event', 'name': f'Weeping Fen Field Notes {idx}', 'at': [fx, 7],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': fn_rb}]},
                {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON CH7 SCENE: BROTHER WICK IN THE DROWNED CHAPEL (`V127 == 3 -> 4`, `S119 CH7_WICK_DONE`)!
    wick_rb = (
        f'if $game_switches[{S_CH7_WICK_DONE}]\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Wick: The pools remember every hymn the Choir cut out of the book. Go softly back to Doctor Corvin, child."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[WICK,neutral]Wick: Ah. The one who walks in. I hoped I\'d meet you. I\'m told I mustn\'t."))\n'
        '  pbMessage(_INTL("Wick: Brother Wick. I was a priest of the Prism Choir until I read the wrong book. Now I\'m the Hollow\'s, which is a smaller choir with worse hymns."))\n'
        '  pbMessage(_INTL("Wick: These four were in the Lowlight. Not inside the glass — at the edge. The edge is slower. I\'m blessing them. They asked."))\n'
        '  friendly = (defined?(pf_cond) && pf_cond("standing(:HOLLOW) >= 4 || choice(:ch5_lowlight_testimony) == :someone_else")) rescue false\n'
        '  if friendly\n'
        '    pbMessage(_INTL("\\\\pf[WICK,neutral]Wick: You told the Directorate somebody else was in the vault — or you\'ve been kind to us, which is rarer."))\n'
        '    pbMessage(_INTL("Wick: Either way, I don\'t have to fight you. Sit."))\n'
        '    won = true\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[WICK,sad]Wick: I won\'t let you take them up into the Mandate\'s hands. Not tonight. Forgive me. I\'m very bad at this."))\n'
        '    setBattleRule("field", :BLEED) rescue nil\n'
        '    won = TrainerBattle.start(:HOLLOW_WICK, "Wick")\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[WICK,neutral]Wick: There. You\'ve beaten an old man in a chapel. Now sit, please, my knees are worse than my Pokémon."))\n'
        '    end\n'
        '  end\n'
        '  if won\n'
        '    pbMessage(_INTL("\\\\pf[WICK,neutral]Wick: The Choir teaches that the Plates were a gift. Child, nobody bleeds for three hundred years from a gift."))\n'
        '    pbMessage(_INTL("Wick: A gift doesn\'t need eighteen Wardens to guard it, or a Festival every ten years to keep it quiet. A wound does."))\n'
        '    pbMessage(_INTL("\\\\pf[WICK,sad]Wick: And the woman who broke the Zap Plate wasn\'t one of ours. The Mourner came back from Lumen with his hand burned — he doesn\'t want to break them any more. He wants to carry them home."))\n'
        '    pbMessage(_INTL("(He looks not at your face, but at your chest, where the scar sits beneath your shirt.)"))\n'
        '    pbMessage(_INTL("Wick: But you can\'t carry what you can\'t hold. And nobody can hold them. Nobody I\'ve ever met."))\n'
        f'    $game_switches[{S_CH7_WICK_DONE}] = true\n'
        f'    $game_variables[{V_CH7_STEP}] = 4 if $game_variables[{V_CH7_STEP}] < 4\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Brother Wick (Drowned Chapel)', 'at': [37, 33],
        'pages': [{'graphic': {'sprite': 'WICK', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': wick_rb}]}],
    })

    # The 4 Bereaved on straw inside the Drowned Chapel (`pf_bereaved_lying` sprites!) + Campfire Hollow Medic (free heal!)
    E.append(P6A._npc('Bereaved Pilgrim 1', [33, 33], 'pf_bereaved_lying', 'down', [
        'Bereaved: When the rain rises out of the pools here, my chest stops aching for an hour. Brother Wick says we\'re allowed to stay until dawn.',
    ]))
    E.append(P6A._npc('Bereaved Pilgrim 2', [41, 33], 'pf_bereaved_lying', 'left', [
        'Bereaved: We were at the Lowlight\'s outer gate when the Zap Plate went. Not close enough to turn to glass — just close enough to feel it.',
    ]))
    E.append(P6A._npc('Bereaved Pilgrim 3', [33, 37], 'pf_bereaved_lying', 'right', [
        'Bereaved: Corvin\'s medicine-runner dropped off clean gauze and wormwood tea before the fog thickened.',
    ]))
    E.append(P6A._npc('Hollow Medicine-Runner', [41, 37], 'trainer_HOLLOW_GRUNT_F', 'left', [
        'Medicine-Runner: Tell Doctor Corvin his sack of bandages arrived dry — well, mostly dry, considering the rain falls up!',
    ]))
    E.append(P6A._medic_npc(
        'Fen Hearth Tender', [58, 22], 'trainer_HOLLOW_GRUNT_M', 'down',
        'Hearth Tender: The Bleed damp creeps straight into your Poké Balls out here. Warm them by our peat-fire?',
        'Hearth Tender: All warmed and mended. Step lightly across the chapel planks.',
    ))
    E.append(P6A._follower('Chapel Corsola', [37, 39], 'CORSOLA_1', 'up',
                           'A pale Galarian Corsola rests quietly in the rising drizzle, its ghostly branches glowing faint violet.'))

    # Secret Sunk Chapel Bell / Medicine-Runner's Stash (`S807` -> `CLEANSETAG` + `SPELLTAG`)
    bell_rb = (
        f'if $game_switches[{S_FEN_BELL_648}]\n'
        '  pbMessage(_INTL("THE SUNK CHAPEL BELL — Its bronze clapper rings softly upward in the rising rain."))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 60, 115) rescue nil\n'
        '  pbMessage(_INTL("Beneath the half-submerged bell-post lies an oilcloth bundle left by the Choir\'s exiled verger!"))\n'
        '  pbMessage(_INTL("Inside rest a silver Cleanse Tag and a glowing Spell Tag!"))\n'
        '  pbReceiveItem(:CLEANSETAG)\n'
        '  pbReceiveItem(:SPELLTAG)\n'
        f'  $game_switches[{S_FEN_BELL_648}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Sunk Chapel Bell Secret', 'at': [11, 43],
              'pages': [{'trigger': 'action', 'commands': [{'script': bell_rb}]}]})

    # ALL 1 VERIFIED PBS TRAINER FOR MAP 648 (`pbs/trainers.txt: # Map 648 The Weeping Fen`)!
    E.append(P6B._trainer_event(
        'Channeler Lenore', [16, 25], 'trainer_CHANNELER', 'right',
        'CHANNELER', 'Lenore',
        'Channeler Lenore: Listen closely to the pools... They cry for every soul the Glassfall left behind. Show me your spirit!',
        'Channeler Lenore: The fen weeps for them. I only listen.',
        field='BLEED', sight=4,
    ))

    # Collectibles & Road Signs
    E.append(P6A._item_ball([67, 25], 'DUSKSTONE', 'Item 648 DuskStone'))
    E.append(P6A._item_ball([7, 22], 'REVIVE', 'Item 648 Revive'))
    E.append(P6A._item_ball([62, 45], 'ANTIDOTE', 'Item 648 Antidote'))
    E.append(P6A._hidden_item([37, 42], 'BIGMUSHROOM', 'Hidden 648 BigMushroom'))
    E.append(P6A._sign('Weeping Fen Pier Sign', [23, 5],
                       "THE WEEPING FEN — BLEED ZONE. ↑ Mirefen Pier · → Leechman's Walk · ↓ The Drowned Chapel. Keep to the timber walkways."))

    P6A._seal_cells(Lr, TID_LOCKS, [(23, 5), (11, 43)])
    PG.guard(Lr, TID_LOCKS, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LOCKS, E, start=(20, 4), label='648 The Weeping Fen',
        check_rubric=True, outdoor=True,
        must_be_clear=[(20, 0), (20, 2), (20, 4), (54, 0), (54, 2), (37, 34), (11, 44)],
    )

    spec = {
        'id': 648,
        'name': 'The Weeping Fen',
        'parent': 220,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'BLEED',
        'tone': [-18, -6, 18, 16],
        'fog': {'name': 'prismfall_weeping_rain', 'opacity': 48, 'blend': 0, 'zoom': 100, 'sx': 0, 'sy': -3},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': False,
            'MapPosition': POS_648,
            'BattleBack': 'marsh',
        },
        'biome': 'marsh',
        'rubric': True,
        'tileset': TID_LOCKS,
        'events': E,
    }
    P6A._write_spec(648, Lr, spec, '648_the_weeping_fen.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ashkaar_fen_isle.py (Batch 6G): 648 The Weeping Fen (74x56, TS 58, Wick Ch7 + live <-> 220/640).\n')
    return Lr


# =================================================================================================
# 2. MAP 658 — LANTERN ISLE (72x56, TS 56 PF Rejuv Shore, Outdoor Island & Unlit Lighthouse, :BEACH)
#    CRITICAL LIVE INCOMING WARP:
#      - 641_lake_sallow.yaml South Pier -> 658 (16, 4, down)
# =================================================================================================
def build_658():
    """Lantern Isle: Steaming optional volcanic-sand island in Lake Sallow crowned by a towering
    16-tile-tall unlit lighthouse (`lighthouse` 5x16), Keeper's Logbook (`S808`), friendly Cove Lapras
    (`S809`), and ALL 5 verified PBS trainers (`Kiki`, `Leilani`, `Noelani`, `Keoni`, `Makoa`)."""
    W, H = 72, 56
    rng = random.Random(65801)
    s_kit = 'sdc5_f6' if 'sdc5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'sh5_f6', 2: s_kit, 3: s_kit, 'default': 'sh5_f6'}
    m = K.RMap(W, H, TID_SHORE, seed=65801, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'D': ('Sea deep', 'rejuvenation'),
        's': ('Sand shore', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted Steaming Island & Towering Eastern Lighthouse Headland (5-Row Cliffs!) ---
    m.ht[:] = 1
    # East Lighthouse Headland (`ht=2`, x=36..62, y=12..29) rising above the golden beaches!
    m.ht[12:29, 36:63] = 2
    m.ht[25:29, 36:41] = 1
    m.ht[26:29, 57:63] = 1
    # West Palm Overlook Bluff (`ht=2`, x=8..24, y=20..30)
    m.ht[20:30, 8:24] = 2
    m.ht[27:30, 8:13] = 1
    # Grand 5-Row Headland Stairs!
    m.stairs(44, 28, w=4, n=5, c='g')    # Main Lighthouse Headland Stair (`ylip=28 -> lands y=33`)!
    m.stairs(16, 29, w=3, n=5, c='g')    # West Palm Overlook Stair (`ylip=29 -> lands y=34`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Surrounding Lake Sallow Volcanic Sea (`RJ Ocean` + `RJ Sea deep` rim, 100% Surfable, 0 walkable water!)
    sea_mask = np.ones((H, W), dtype=bool)
    # Organic curved island landmass centered around `(36, 28)`
    yy, xx = np.ogrid[:H, :W]
    # Primary volcanic oval + NW arrival peninsula + SW Lapras cove indentation
    island = (((xx - 36) / 29.0) ** 2 + ((yy - 28) / 21.0) ** 2) <= 1.0
    # Keep arrival causeway dry from north edge `x=13..20, y=0..16`!
    island[0:18, 12:22] = True
    # Carve dramatic SW Sheltered Lapras Cove (`x=14..26, y=42..55`)!
    cove = (((xx - 20) / 8.0) ** 2 + ((yy - 48) / 7.0) ** 2) <= 1.0
    island &= (~cove)
    # Keep dry fishing jetty into the Lapras Cove (`x=18..22, y=38..44`)!
    island[38:44, 18:23] = True
    # Keep east sea-stack shoal dry for Swimmer Leilani's Sandbar (`x=57..66, y=34..42`)!
    island[34:43, 56:66] = True
    sea_mask = (~island) & (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, sea_mask, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[sea_mask] = 0

    # Deep Thermal Lake Rim (`RJ Sea deep`) near the outer edges of the map for dramatic depth contrast!
    deep_mask = sea_mask & ((xx <= 3) | (xx >= W - 4) | (yy >= H - 4) | ((yy <= 3) & (xx >= 26)))
    P6A._paint_auto_mask(m, deep_mask, 'Sea deep', 'rejuvenation', cls_char='D')

    # Golden Beach Ring (`RJ Sand shore`), Emerald Island Turf & Lighthouse Flagstone Walkways
    sand_t = K.V('Sand shore', 'rejuvenation') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    grass_t = int(m.L[0, 22, 30]) if m.ht[22, 30] >= 1 else sand_t

    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:18, 14:19] = True         # North Pier Arrival (`(16, 4)` spotless!)
    road_mask[13:18, 15:36] = True        # North Beach Trail -> Central Island Plaza!
    road_mask[15:39, 26:33] = True        # Central Palm Spine -> South Beach & Cove!
    road_mask[33:38, 14:61] = True        # South Shoreline Beach Boulevard!
    road_mask[36:44, 19:22] = True        # SW Lapras Cove Fishing Jetty Approach!
    road_mask[24:36, 44:48] = True        # Lighthouse Stair Promenade!
    road_mask[18:26, 39:57] = True        # Upper Lighthouse Headland Courtyard!
    road_mask[24:36, 16:19] = True        # West Bluff Stair Trail!

    # Compute coastal beach band (within 5 tiles of water) using pure numpy dilation
    dil = sea_mask.copy()
    for _ in range(5):
        n = dil.copy()
        n[1:, :] |= dil[:-1, :]
        n[:-1, :] |= dil[1:, :]
        n[:, 1:] |= dil[:, :-1]
        n[:, :-1] |= dil[:, 1:]
        dil = n
    beach_band = dil & (~sea_mask) & (m.ht == 1)

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if 40 <= x <= 57 and 18 <= y <= 26 and h == 2:
                m.L[0, y, x] = plaza[(x + y) % 2]
                m.L[1, y, x] = 0
            elif road_mask[y, x]:
                m.L[0, y, x] = pave[(x + y) % 2] if h == 2 else grv_t
                m.L[1, y, x] = 0
            elif beach_band[y, x] and h == 1:
                m.L[0, y, x] = sand_t
            elif h == 2:
                m.L[0, y, x] = grass_t
            else:
                m.L[0, y, x] = grass_t

    # Timber Ferry Pier (North `x=14..18, y=0..6`) & South Lapras Cove Jetty (`x=19..21, y=40..44`)!
    bridges = [
        P6A._paint_bridge_v(m, 14, 18, 0, 5, style='fw'),
        P6A._paint_bridge_v(m, 19, 21, 41, 45, style='fw'),
    ]

    # --- 2. HERO CENTERPIECE: 16-TILE-TALL UNLIT LIGHTHOUSE (`lighthouse` 5x16) & Island Landmarks ---
    bldgs = []
    # Towering Unlit Lighthouse (`5x16` at `(50, 7)` -> base rows at y=21..22 on East Headland `ht=2`!)
    P6A._stamp_into(m, W, H, 'lighthouse', 50, 7, solid=True, top_rows=13, record_bldg=bldgs)
    # Keeper's Stone Cottage (`sh_cot` 8x7 at `(39, 13)`) directly beside the lighthouse!
    P6A._stamp_into(m, W, H, 'sh_cot', 39, 13, solid=True, top_rows=2, record_bldg=bldgs)
    # Island Fisher's Shed & Campfire Hearth on the Central Beach Plaza
    P6A._stamp_into(m, W, H, 'hb_shed', 22, 12, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_campfire', 31, 22, solid=True, top_rows=1)

    # Unlit Lantern Poles, Moored Boats, Sea-Stacks, Steaming Lake Vents & Island Props
    for nm, px, py in (
        ('pf_lantern', 13, 8), ('pf_lantern', 19, 8),
        ('pf_lantern', 43, 25), ('pf_lantern', 49, 25),
        ('pf_lantern', 25, 34), ('pf_lantern', 34, 34),
        ('fw_brazier', 48, 22), ('fw_brazier', 55, 22),
        ('pf_shrine', 12, 22),                            # West Palm Bluff Island Cairn!
        ('hb_boat1', 23, 41), ('hb_boat2', 11, 39),
        ('hb_buoy', 24, 47), ('hb_buoy', 15, 48),
        ('pf_seastack', 5, 12), ('pf_seastack2', 64, 16),
        ('pf_seastack', 63, 46), ('pf_seastack2', 6, 46),
        ('hb_barrel', 48, 19), ('hb_boxes', 37, 21),
        ('pf_bamboo', 33, 14), ('pf_bamboo', 56, 20),
        ('lm_steam0', 9, 44), ('lm_steam1', 54, 46),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Lush Tropical Island Groves (dense overlapping canopy on non-road highland & beach interiors!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[8:23, 22:36] = True
    canopy_mask[19:29, 7:15] = True
    canopy_mask[37:48, 30:56] = True
    canopy_mask[11:20, 56:64] = True
    canopy_mask[24:34, 54:62] = True
    canopy_mask[12:19, 36:49] = True
    canopy_mask[37:44, 48:53] = False   # Clear cove-side beach clearing to Item 658 ShellBell (50, 41)!
    canopy_mask[22:29, 11:20] = False   # Clear West Palm Bluff for SunStone (12, 24) & Passimian (13, 25)!
    canopy_mask &= (~road_mask) & (~sea_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_olive', 'nt_lime', 'nt_teal_a', 'tr_oak', 'tr_oak2'),
                 step_x=2, step_y=2)

    # Wild `[658]` Lantern Isle Tropical Grass (Komala, Turtonator, Drampa, Passimian, Oranguru, Alolan Exeggutor!)
    _paint_grass_patches(m, [
        (25, 16, 33, 21),
        (10, 24, 15, 28),
        (34, 38, 45, 44),
        (48, 37, 56, 43),
        (26, 27, 34, 32),
        (56, 29, 62, 33),
        (9, 31, 15, 37),
        (34, 28, 42, 32),
        (29, 43, 44, 47),
        (22, 20, 25, 28),
    ])

    _dress_ground_natural(m, W, H, [
        P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'),
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('pf_stepstone0'), P1('nt_fern0'),
    ], rng, road_mask, prob=0.95, exclude_rects=[(13, 0, 20, 12), (39, 17, 58, 27), (18, 39, 23, 46)])

    # 100% WATER-SAFE Steaming Lake Sallow Reef Accents around Lantern Isle: dramatic outer volcanic sea-stack ring,
    # rising thermal steam clouds (`lm_steam0/1` pr=2!), and crystal-clear blue Sheltered Cove waters around Lapras!
    for sx, sy in (
        (2, 4), (6, 8), (2, 16), (4, 24), (2, 32), (4, 42), (3, 49), (9, 50),
        (26, 2), (34, 2), (44, 2), (54, 2), (63, 3), (66, 10), (67, 19), (66, 27),
        (67, 36), (65, 44), (61, 49), (52, 50), (42, 50), (33, 50),
    ):
        if sea_mask[min(H - 1, sy + 3), min(W - 1, sx + 1)]:
            P6A._stamp_into(m, W, H, rng.choice(('pf_seastack', 'pf_seastack2')), sx, sy, solid=True, top_rows=2)
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2'), P1('cs_wrockb0'), P1('cs_wrockb1')]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if sea_mask[y, x] and m.cls[y, x] in ('w', 'D') and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                # Keep the Sheltered Lapras Cove (`13..28, 39..52`) & North Ferry Pier (`11..22, 0..10`) crystal clear!
                if 13 <= x <= 28 and 39 <= y <= 52:
                    continue
                if 11 <= x <= 22 and 0 <= y <= 10:
                    continue
                ok_top = (y - 1 >= 1 and sea_mask[y - 1, x] and m.cls[y - 1, x] in ('w', 'D') and m.L[2, y - 1, x] == 0)
                r = rng.random()
                if r < 0.48 and ok_top:
                    P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                elif r < 0.54 and ok_top:
                    P6A._stamp_into(m, W, H, rng.choice(('hb_buoy2', 'hb_post1')), x, y - 1, solid=True, top_rows=1)
                elif r < 0.94 or (not ok_top and r < 0.72):
                    m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'D', 'b') and m.L[1, y, x] == 0:
                if not (13 <= x <= 20 and y <= 10) and not (39 <= x <= 58 and 17 <= y <= 27) and not (18 <= x <= 23 and 38 <= y <= 46):
                    if rng.random() < 0.30:
                        m.L[1, y, x] = rng.choice((P1('gr_tuft0'), P1('gr_clover0')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~sea_mask) & (~m.cliff) & (~m.taken)
    acc_mask[38:44, 48:53] = False
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_azalea0', 'nt_azalea1', 'nt_fern0', 'nt_shrub0', 'pf_bamboo', 'nt_olive'), count=185)

    Lr = RC.resolve(m.L, TID_SHORE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_SHORE, start=(16, 4), rng=rng,
                      canopy_keys=('nt_olive', 'nt_lime', 'tr_oak'))

    avoid_pts = [(16, 0), (16, 4), (46, 22), (20, 44), (46, 33)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SHORE,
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
    print(f'  [658 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Pier -> 641, Unlit Lighthouse Logbook (`S808`), Cove Lapras (`S809`) & ALL 5 PBS Trainers! ---
    E = []
    # LIVE North Ferry Pier -> `641 Lake Sallow (43, 53, 'up')` (641 transfers to 658 `(16, 4, down)`)!
    P6A._warp_strip(E, 'North Pier to Lake Sallow', [(x, 0) for x in range(14, 19)], 641, 43, 53, 'up', se='Door exit')

    # CANON KEEPER'S LOGBOOK & UNLIT LIGHTHOUSE (`S808` -> `LUMINOUSMOSS` + `BIGPEARL`)!
    log_rb = (
        f'if $game_switches[{S_ISLE_LOGBOOK_658}]\n'
        '  pbMessage(_INTL("KEEPER\'S LOGBOOK — Last entry: \'Lake warm. Lamp oil sweating. Will light tomorrow.\'\\nThe brass lighthouse lantern overhead stands cool and dark above the steaming cove."))\n'
        'else\n'
        '  pbMessage(_INTL("A salt-stiffened logbook rests beside the unlit lighthouse door. Its last ink entry reads:\\n\'Lake warm. Lamp oil sweating. Will light tomorrow.\'"))\n'
        '  pbSEPlay("Mining ping", 65, 130) rescue nil\n'
        '  pbMessage(_INTL("Tucked inside the dry oil-box beside the threshold are Luminous Moss and a shimmering Big Pearl!"))\n'
        '  pbReceiveItem(:LUMINOUSMOSS)\n'
        '  pbReceiveItem(:BIGPEARL)\n'
        f'  $game_switches[{S_ISLE_LOGBOOK_658}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': "Lighthouse Keeper's Logbook", 'at': [52, 23],
              'pages': [{'trigger': 'action', 'commands': [{'script': log_rb}]}]})

    # CANON SOUTH COVE FRIENDLY LAPRAS (`Followers/LAPRAS`, `S809`) — followed the boat across Lake Sallow!
    lapras_rb = (
        'Pokemon.play_cry(:LAPRAS, 0, 90, 100) rescue nil\n'
        f'if $game_switches[{S_ISLE_LAPRAS_658}]\n'
        '  pbMessage(_INTL("Lapras hums a low, gentle chord in the warm cove shallows, bobbing happily beside your moored skiff."))\n'
        'else\n'
        '  pbMessage(_INTL("The gentle Lapras that followed your boat across Lake Sallow sings softly by the jetty! It nudges a gleaming Mystic Water onto the planks."))\n'
        '  pbReceiveItem(:MYSTICWATER)\n'
        '  if pbConfirmMessage(_INTL("Challenge this friendly Cove Lapras (Lv 36) to a playful battle?"))\n'
        '    setBattleRule("field", :BEACH) rescue nil\n'
        '    WildBattle.start(:LAPRAS, 36)\n'
        '  else\n'
        '    pbMessage(_INTL("Lapras splashes warm cove water playfully and settles beside the pier, ready to escort your boat home."))\n'
        '  end\n'
        f'  $game_switches[{S_ISLE_LAPRAS_658}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Friendly Cove Lapras', 'at': [20, 46],
        'pages': [{'graphic': {'sprite': 'Followers/LAPRAS', 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': lapras_rb}]}],
    })

    # Island Rest Campfire Healer + Island Followers (Komala & Passimian atmosphere!)
    E.append(P6A._medic_npc(
        'Island Boatman', [34, 24], 'NPC 20', 'left',
        'Boatman: Lake Sallow\'s steam gets hotter every month — even the lighthouse oil started sweating. Rest by our driftwood fire?',
        'Boatman: Good as new! Watch out for Turtonator napping near the warm southern sand.',
    ))
    E.append(P6A._follower('Napping Komala', [37, 21], 'KOMALA', 'down',
                           'Komala hugs its driftwood log tightly under the cottage eaves, snoring right through the sea breeze.'))
    E.append(P6A._follower('Beach Passimian', [13, 25], 'PASSIMIAN', 'right',
                           'A Passimian tosses a sun-baked berry high into the air and catches it cleanly behind its back!'))

    # ALL 5 VERIFIED PBS TRAINERS FOR MAP 658 (`pbs/trainers.txt: # Map 658 Lantern Isle`)!
    E.append(P6B._trainer_event(
        'Tuber Kiki', [22, 16], 'trainer_TUBER_F', 'down',
        'TUBER_F', 'Kiki',
        'Tuber Kiki: Yay, another visitor! Let\'s battle before the paper lanterns float out over the water!',
        'Tuber Kiki: The lanterns float out at night! I floated out just now.',
        field='BEACH', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Swimmer Leilani', [60, 36], 'trainer_SWIMMER_F', 'left',
        'SWIMMER_F', 'Leilani',
        'Swimmer Leilani: This hot-spring sandbar is the best spot in Lake Sallow — ready to make a splash?',
        'Swimmer Leilani: Warm water makes me slow. That\'s my excuse.',
        field='BEACH', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Beauty Noelani', [45, 25], 'trainer_BEAUTY', 'down',
        'BEAUTY', 'Noelani',
        'Beauty Noelani: Only trainers with true grace climb up to the unlit lighthouse! Show me yours!',
        'Beauty Noelani: Island flowers, island pride. Both wilted.',
        field='BEACH', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Bird Keeper Keoni', [29, 34], 'trainer_BIRDKEEPER', 'right',
        'BIRDKEEPER', 'Keoni',
        'Bird Keeper Keoni: The warm updrafts off Lantern Isle lift my flock straight past the lighthouse spire!',
        'Bird Keeper Keoni: They\'ll sulk in the palms till sundown.',
        field='BEACH', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Fisherman Makoa', [44, 35], 'trainer_FISHERMAN', 'up',
        'FISHERMAN', 'Makoa',
        'Fisherman Makoa: Cast a Good Rod off these southern shoals and you\'ll pull up Wishiwashi by the school! Battle me first!',
        'Fisherman Makoa: Best fishing in Velmora and I still came up empty.',
        field='BEACH', sight=4,
    ))

    # Collectibles & Signs
    E.append(P6A._item_ball([12, 24], 'SUNSTONE', 'Item 658 SunStone'))
    E.append(P6A._item_ball([58, 22], 'NETBALL', 'Item 658 NetBall'))
    E.append(P6A._item_ball([50, 41], 'SHELLBELL', 'Item 658 ShellBell'))
    E.append(P6A._hidden_item([28, 41], 'HEARTNAME' if False else 'PEARLSTRING', 'Hidden 658 PearlString'))
    E.append(P6A._sign('Lantern Isle Pier Sign', [19, 6],
                       'LANTERN ISLE — Lake Sallow. ↑ Ferry Pier back to Lake Sallow · ↗ Unlit Lighthouse Headland · ↓ Sheltered Cove.'))

    P6A._seal_cells(Lr, TID_SHORE, [(19, 6), (52, 23)])
    PG.guard(Lr, TID_SHORE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SHORE, E, start=(16, 4), label='658 Lantern Isle',
        check_rubric=True, outdoor=True,
        must_be_clear=[(16, 0), (16, 4), (52, 24), (20, 45), (46, 33), (58, 36)],
    )

    spec = {
        'id': 658,
        'name': 'Lantern Isle',
        'parent': 641,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': 'Saltmere Harbor', 'bgs_volume': 45},
        'field': 'BEACH',
        'tone': [18, 12, -4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_658,
            'BattleBack': 'beach',
        },
        'biome': 'shore',
        'rubric': True,
        'tileset': TID_SHORE,
        'events': E,
    }
    P6A._write_spec(658, Lr, spec, '658_lantern_isle.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ashkaar_fen_isle.py (Batch 6G): 658 Lantern Isle (72x56, TS 56, 5x16 Lighthouse + Lapras + live <-> 641).\n')
    return Lr


# =================================================================================================
# 3. MAP 662 — THE CINDERGLASS BARRENS (130x90, TS 61 PF Rejuv Forge, Outdoor Ash Desert, :ASHEN_WASTE)
#    CRITICAL LIVE INCOMING WARPS:
#      - 660_the_ashmarch.yaml -> 662 (65, 86, up)
#      - 670_glasswake.yaml    -> 662 (65, 4, down)
# =================================================================================================
def build_662():
    """The Cinderglass Barrens: Sweeping 130x90 obsidian-dune volcanic ash desert (Borderland M,
    Ashkaar/Ossaria) with Ashkaar war-road drilling camps, Ossarian bone-carts, glowing magma fissures,
    east pass + secret lava tube straight into 663 The Petrified Ashwood, and ALL 3 PBS trainers!"""
    W, H = 130, 90
    rng = random.Random(66201)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=66201, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Obsidian-Dune Mesas & Central War Highway (5-Row Volcanic Cliffs!) ---
    # Tier 1 (`ht=1`, central & southern war highway, east Ashwood corridor, `(65,86)` & `(65,4)` spotless!)
    # Tier 2 (`ht=2`, West Legion Drilling Mesa, North-East Obsidian Lava-Tube Mesa, South-West Bone-Dune Shelf)
    # Tier 3 (`ht=3`, jagged outer caldera rim crags framing the east/west horizon)
    m.ht[:] = 1
    # West Legion Drilling Mesa (`ht=2`, x=12..54, y=24..54)
    m.ht[24:54, 12:54] = 2
    m.ht[49:54, 12:20] = 1
    m.ht[49:54, 46:54] = 1
    # NE Obsidian Lava-Tube Mesa (`ht=2`, x=78..118, y=14..36) — hosts `pf_minemouth` secret lava tube to 663!
    m.ht[14:36, 78:118] = 2
    m.ht[31:36, 78:86] = 1
    m.ht[31:36, 110:118] = 1
    # SE Glass-Storm Dune Mesa (`ht=2`, x=82..118, y=56..78)
    m.ht[56:78, 82:118] = 2
    m.ht[74:78, 82:90] = 1
    # SW Ossarian Bone-Dune Shelf (`ht=2`, x=14..48, y=62..80)
    m.ht[62:80, 14:48] = 2
    m.ht[76:80, 40:48] = 1
    # High Rim Framing Buttresses (`ht=3`) safely away from North `(65,4)`, South `(65,86)`, East `(129,44)`!
    m.ht[0:10, 0:46] = 3
    m.ht[0:10, 84:130] = 3
    m.ht[80:90, 0:44] = 3
    m.ht[80:90, 86:130] = 3
    m.ht[10:36, 0:6] = 3
    m.ht[54:80, 0:6] = 3

    # Grand 5-Row Obsidian Mesa Stairs!
    m.stairs(30, 53, w=5, n=5)     # West Legion Mesa South Stair (`ylip=53 -> lands y=58`)!
    m.stairs(94, 35, w=5, n=5)     # NE Lava-Tube Mesa South Stair (`ylip=35 -> lands y=40`)!
    m.stairs(96, 77, w=4, n=5)     # SE Glass-Storm Dune Stair (`ylip=77 -> lands y=82`)!
    m.stairs(28, 79, w=4, n=5)     # SW Bone-Dune Stair (`ylip=79 -> lands y=84`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Glowing Volcanic Magma Fissure Channels (`PF Magma`, tag=7, impassable on foot, spanned by iron-grate bridges!)
    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[16:22, 56:75] = True     # North War-Road Magma Chasm (bridged along `x=63..68`)!
    magma_mask[62:68, 56:75] = True     # South War-Road Magma Chasm (bridged along `x=63..68`)!
    magma_mask[38:51, 74:82] = True     # East Ashwood Approach Magma Fissure (bridged along `y=42..46`)!
    magma_mask[44:52, 114:122] = True   # Far-East Obsidian Fissure Pocket (north of east trail)
    magma_mask[44:52, 114:122] = False  # Keep east trail clear; place volcanic crater north & south instead:
    magma_mask[28:35, 119:126] = True
    magma_mask[54:62, 120:127] = True
    magma_mask[28:36, 18:27] = True     # West Mesa Crater Pool
    magma_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='w')
    m.ht[magma_mask] = 0

    # Value-Separated Volcanic Paving: Obsidian War Highway, Steel-Slate Dunes & Dark Ash Flats!
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:90, 62:70] = True        # GRAND CENTRAL ASHKAAR WAR HIGHWAY (`(65,4)` <-> `(65,86)` spotless!)
    road_mask[41:48, 62:130] = True      # EAST OBSIDIAN TRAIL -> `663 The Petrified Ashwood` (`(129,44)`)!
    road_mask[56:61, 26:66] = True       # West Legion Mesa Approach Road!
    road_mask[38:57, 29:36] = True       # West Legion Stair -> Drilling Square!
    road_mask[36:49, 24:46] = True       # West Legion Drilling Square (`ht=2`)!
    road_mask[35:45, 92:99] = True       # NE Lava-Tube Stair Approach!
    road_mask[22:36, 92:110] = True      # NE Obsidian Lava-Tube Forecourt (`(105, 25)` spotless!)
    road_mask[77:86, 26:68] = True       # SW Bone-Dune Approach
    road_mask[67:79, 26:34] = True       # SW Bone-Dune Overlook
    road_mask[77:86, 65:102] = True      # SE Glass-Storm Dune Approach
    road_mask[62:78, 94:102] = True      # SE Glass-Storm Overlook

    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = t_plate[(x + y) % 4]
            elif h >= 2:
                m.L[0, y, x] = t_steel[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = t_ash[(x * 5 + y * 3) % 4]

    # Riveted Iron-Grate War Bridges crossing ALL 3 Magma Chasms (`depthkit` casts crisp shadows!)
    bridges = [
        P6A._paint_bridge_v(m, 63, 68, 15, 22, style='grate'),  # North War Highway Magma Bridge!
        P6A._paint_bridge_v(m, 63, 68, 61, 68, style='grate'),  # South War Highway Magma Bridge!
        P6A._paint_bridge_h(m, 73, 83, 42, 46, style='grate'),  # East Ashwood Approach Magma Bridge!
    ]

    # --- 2. HERO LANDMARKS: Secret Lava Tube, Legion Drilling Camp, Mile-Towers & Obsidian Spires ---
    bldgs = []
    # Secret Obsidian Lava Tube Mouth (`pf_minemouth` at `(104, 21)` -> doorway `(105, 23)` -> `663 The Petrified Ashwood`!)
    _embed_minemouth(m, W, H, 104, 21)
    # Ashkaar War-Road Mile Watchtowers flanking North (`(65, 4)`), Center Crossroads, and South (`(65, 86)`)!
    for tx, ty in ((57, 4), (71, 4), (57, 79), (71, 79), (58, 38), (71, 38)):
        P6A._stamp_into(m, W, H, 'gt_tower', tx, ty, solid=True, top_rows=2, record_bldg=bldgs)
    # West Mesa Ashkaar Legion Drilling Encampment (`wr_wartent`, `wr_tent_r`, `wr_supply`, `sh_campfire`)!
    P6A._stamp_into(m, W, H, 'wr_wartent', 33, 28, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_tent_r', 27, 30, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_tent_r', 41, 30, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_campfire', 36, 39, solid=True, top_rows=1)
    # SE Glass-Storm Survey Camp (`wr_tent_bone`, `wr_bonecart`) & SW Ossarian Bone Caravan Wreck!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 102, 62, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wr_bonecart', 20, 68, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'wr_bonecart', 106, 67, solid=True, top_rows=1)

    # Eternal War-Road Braziers, Ashkaar Crimson Banners, Obsidian Spires & Volcanic Crags
    for bx, by in (
        (61, 10), (70, 10), (61, 26), (70, 26), (61, 40), (70, 40),
        (61, 56), (70, 56), (61, 74), (70, 74), (61, 84), (70, 84),
        (86, 41), (102, 41), (118, 41), (102, 24), (108, 24),
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for px, py in ((60, 13), (71, 13), (60, 52), (71, 52), (32, 34), (44, 34), (121, 40), (121, 47)):
        P6A._stamp_into(m, W, H, 'wr_ban_ash', px, py, solid=True, top_rows=2)
    for gx, gy in (
        (51, 18), (79, 20), (49, 68), (82, 66), (110, 48), (114, 18),
        (16, 44), (48, 36), (86, 22), (88, 60), (112, 70), (22, 74),
    ):
        P6A._stamp_into(m, W, H, 'gd_spire', gx, gy, solid=True, top_rows=2)
    for sx, sy in ((40, 46), (25, 42), (90, 28), (100, 68)):
        P6A._stamp_into(m, W, H, 'wr_rack', sx, sy, solid=True, top_rows=1)

    # Dense Obsidian Crag & Scorched Deadwood Rim Framing
    crag_mask = np.zeros((H, W), dtype=bool)
    crag_mask[0:12, 0:54] = True
    crag_mask[0:12, 76:130] = True
    crag_mask[78:90, 0:54] = True
    crag_mask[78:90, 76:130] = True
    crag_mask[12:78, 0:12] = True
    crag_mask[12:38, 120:130] = True
    crag_mask[50:78, 120:130] = True
    crag_mask &= (~road_mask) & (~magma_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_petrified_forest(m, W, H, crag_mask, rng,
                           stamps=('nt_deadtree', 'ak_boulder', 'ak_rock2', 'gd_spire'),
                           step_x=3, step_y=3)

    # Wild `[662]` Cinderglass Ash-Grass Patches (Numel, Carkol, Krokorok, Torkoal, Vibrava, Turtonator, Larvesta!)
    _paint_grass_patches(m, [
        (50, 26, 58, 35),
        (73, 24, 80, 32),
        (48, 52, 57, 60),
        (74, 52, 81, 60),
        (86, 48, 98, 54),
        (106, 48, 117, 54),
        (16, 65, 24, 73),
        (86, 62, 93, 72),
    ])

    # Crisp Volcanic Glass Shards, Ash-Embers, Bones & Steam Accents (cleanly off paved war-road!)
    _dress_ground_natural(m, W, H, [
        P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2'),
        P1('wr_bones0'), P1('wr_bones1'), P1('gd_crack0'), P1('gd_crack1'),
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('wr_steam0'),
    ], rng, road_mask, prob=0.86, exclude_rects=[(61, 0, 71, 90), (72, 40, 130, 49), (102, 20, 109, 28)])

    # Rising volcanic heat plumes (`lm_steam0/1` pr=2, 100% lava-safe!) over magma fissures; keep paved War Highway spotless!
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if magma_mask[y, x] and m.cls[y, x] == 'w' and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if (x + y) % 2 == 0 and rng.random() < 0.55 and y - 1 >= 1 and m.L[2, y - 1, x] == 0:
                    P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)

    acc_mask = (m.ht >= 1) & (~road_mask) & (~magma_mask) & (~m.cliff) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_deadtree', 'gd_spire', 'ak_rock2', 'nt_pine_a', 'ak_boulder'), count=280)

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_FORGE, start=(65, 86), rng=rng,
                      canopy_keys=('nt_deadtree', 'gd_spire', 'ak_rock2'))

    avoid_pts = [(65, 86), (65, 89), (65, 4), (65, 0), (126, 44), (129, 44), (105, 23), (105, 25)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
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
    print(f'  [662 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps (660, 670, 663 East + Secret Lava Tube!), Legion Camp, S810 & ALL 3 PBS Trainers ---
    E = []
    # LIVE South War Road -> `660 The Ashmarch (60, 2, 'down')` (660 transfers to 662 `(65, 86, up)`)!
    P6A._warp_strip(E, 'South War Road to Ashmarch', [(x, 89) for x in range(63, 69)], 660, 60, 2, 'down', se='Door exit')
    # LIVE North War Road -> `670 Glasswake (37, 53, 'up')` (670 transfers to 662 `(65, 4, down)`)!
    P6A._warp_strip(E, 'North War Road to Glasswake', [(x, 0) for x in range(63, 69)], 670, 37, 53, 'up', se='Door exit')
    # LIVE East Obsidian Trail -> `663 The Petrified Ashwood (2, 28, 'right')`!
    P6A._warp_strip(E, 'East Trail to Petrified Ashwood', [(129, y) for y in range(42, 47)], 663, 2, 28, 'right', se='Door enter')
    # LIVE SECRET LAVA TUBE -> `663 The Petrified Ashwood (22, 10, 'down')`!
    P6A._warp_strip(E, 'Secret Lava Tube to Petrified Ashwood', [(105, 23)], 663, 22, 10, 'down', se='Door enter')

    # Secret Obsidian Lava-Tube Cache (`S810` -> `HEATROCK` + `CHARCOAL`) directly outside the tube mouth!
    tube_rb = (
        f'if $game_switches[{S_LAVATUBE_662}]\n'
        '  pbMessage(_INTL("OBSIDIAN LAVA TUBE — A cooled glass conduit running directly east beneath the dunes into the Petrified Ashwood!"))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 75, 120) rescue nil\n'
        '  pfm_flash(255, 175, 110, 10, 130)\n'
        '  pbMessage(_INTL("Glittering inside a cooled obsidian pocket beside the lava tube mouth rest a Heat Rock and pure Charcoal!"))\n'
        '  pbReceiveItem(:HEATROCK)\n'
        '  pbReceiveItem(:CHARCOAL)\n'
        f'  $game_switches[{S_LAVATUBE_662}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Obsidian Lava Tube Cache', 'at': [102, 26],
              'pages': [{'trigger': 'action', 'commands': [{'script': tube_rb}]}]})

    # Ashkaar Legion Drilling Camp NPCs & Free Heal Medic!
    E.append(P6A._medic_npc(
        'Legion Field Medic', [39, 41], 'trainer_ASHKAAR_OFFICER', 'down',
        'Legion Medic: Glass-storms chew through boots and scales alike on the Cinderglass Barrens. Let me patch your Pokémon up?',
        'Legion Medic: Steel-sharp and cinder-ready! Stay on the iron grates over the fissures.',
    ))
    E.append(P6A._npc('Ashkaar Drill Captain', [34, 35], 'trainer_ASHKAAR_OFFICER', 'down', [
        'Drill Captain: South is Cindervault, north is Glasswake\'s furnace chimneys, and east through the dunes lies the Petrified Ashwood.',
        'Drill Captain: Word from the scouts says a cooled lava tube on the north-east mesa cuts straight into the Ashwood\'s heart!',
    ]))
    E.append(P6A._npc('Ossarian Glass-Scout', [24, 70], 'NPC 25', 'right', [
        'Glass-Scout: Where Ossaria\'s bone sands meet Ashkaar\'s fire, the sand fuses straight into black mirror-glass. Glasswake buys every shard we haul.',
    ]))
    E.append(P6A._follower('Camp Torkoal', [33, 41], 'TORKOAL', 'right',
                           'A legion Torkoal puffs calm grey rings into the desert air, keeping the drill-camp\'s kettle piping hot.'))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 662 (`pbs/trainers.txt: # Map 662 The Cinderglass Barrens`)!
    E.append(P6B._trainer_event(
        'Ruin Maniac Varrick', [63, 30], 'trainer_RUINMANIAC', 'right',
        'RUINMANIAC', 'Varrick',
        'Ruin Maniac Varrick: Out here the glass-storms scour bone and basalt clean! Let\'s see what\'s left of your team!',
        'Ruin Maniac Varrick: A glass-storm scours you clean. So do you.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Biker Slag', [68, 54], 'trainer_BIKER', 'left',
        'BIKER', 'Slag',
        'Biker Slag: Obsidian dunes shredded both my tyres a mile out of Glasswake — now I\'m taking my temper out on you!',
        'Biker Slag: Obsidian shreds a tyre in a mile. I walked the rest.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Poké Maniac Gideon', [96, 44], 'trainer_POKEMANIAC', 'down',
        'POKEMANIAC', 'Gideon',
        'Poké Maniac Gideon: Listen to the black dunes vibrate — Dragon-types sleep under this volcanic glass! Show me yours!',
        'Poké Maniac Gideon: Something big sleeps under the black dunes. Not me. I\'m wide awake now.',
        field='ASHEN_WASTE', sight=4,
    ))

    # Collectibles & Road Signs
    E.append(P6A._item_ball([22, 65], 'FIRESTONE', 'Item 662 FireStone'))
    E.append(P6A._item_ball([104, 65], 'GROUNDGEM', 'Item 662 GroundGem'))
    E.append(P6A._item_ball([53, 32], 'HYPERPOTION', 'Item 662 HyperPotion'))
    E.append(P6A._item_ball([112, 26], 'DUSKBALL', 'Item 662 DuskBall'))
    E.append(P6A._hidden_item([74, 38], 'STARDUST', 'Hidden 662 Stardust'))
    E.append(P6A._sign('Cinderglass South Sign', [61, 83],
                       'THE CINDERGLASS BARRENS — Borderland M (Ashkaar / Ossaria). ↓ The Ashmarch · ↑ Glasswake · → The Petrified Ashwood.'))
    E.append(P6A._sign('Cinderglass Crossroads Sign', [61, 46],
                       'WAR ROAD JUNCTION: ↑ Glasswake Furnace Town · → The Petrified Ashwood · ← Legion Drilling Mesa · ↓ The Ashmarch.'))

    P6A._seal_cells(Lr, TID_FORGE, [(61, 83), (61, 46), (102, 26)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(65, 86), label='662 The Cinderglass Barrens',
        check_rubric=True, outdoor=True,
        must_be_clear=[(65, 86), (65, 89), (65, 4), (65, 0), (126, 44), (129, 44), (105, 23), (105, 25)],
    )

    spec = {
        'id': 662,
        'name': 'The Cinderglass Barrens',
        'parent': 670,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 50},
        'field': 'ASHEN_WASTE',
        'tone': [22, 4, -14, 10],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_662,
            'BattleBack': 'volcanic',
        },
        'biome': 'desert',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(662, Lr, spec, '662_the_cinderglass_barrens.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ashkaar_fen_isle.py (Batch 6G): 662 The Cinderglass Barrens (130x90, TS 61, live <-> 660/670/663 + Lava Tube).\n')
    return Lr


# =================================================================================================
# 4. MAP 663 — THE PETRIFIED ASHWOOD (78x56, TS 61 PF Rejuv Forge, Petrified Forest, :ASHEN_WASTE)
# =================================================================================================
def build_663():
    """The Petrified Ashwood: Eerie ash-petrified stone forest east of the Cinderglass Barrens,
    reachable via both the West Ashwood Trail and the Secret Obsidian Lava Tube from 662! Features
    the Petrified Heart Clearing, motionless Sudowoodo, Living-Heart Stone Tree (`S811`), and ALL 3 PBS trainers."""
    W, H = 78, 56
    rng = random.Random(66301)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=66301, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Petrified Forest Terraces (5-Row Volcanic Ash Bluffs!) ---
    m.ht[:] = 1
    # North-West Lava-Tube Terrace (`ht=2`, x=12..34, y=6..18) — hosts `pf_minemouth` exit back to `662`!
    m.ht[6:18, 12:34] = 2
    m.ht[15:18, 12:17] = 1
    # East Petrified Crown Sanctuary (`ht=2`, x=48..70, y=12..40) — elevated ancient stone-tree heart!
    m.ht[12:40, 48:70] = 2
    m.ht[36:40, 48:53] = 1
    m.ht[12:16, 48:53] = 1
    # Outer Ash-Ridge Perimeter Buttresses (`ht=3`)
    m.ht[0:6, 0:78] = 3
    m.ht[49:56, 0:78] = 3
    m.ht[6:22, 0:6] = 3
    m.ht[34:49, 0:6] = 3
    m.ht[6:49, 72:78] = 3

    # Grand 5-Row Petrified Forest Stairs!
    m.stairs(20, 17, w=4, n=5)     # NW Lava-Tube Terrace Stair (`ylip=17 -> lands y=22`)!
    m.stairs(56, 39, w=5, n=5)     # East Petrified Crown South Stair (`ylip=39 -> lands y=44`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Smoldering Root-Magma Veins (`PF Magma`) winding between the stone trunks (spanned by iron grates!)
    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[24:33, 29:37] = True     # Central Smoldering Root-Hollow (bridged E-W along `y=27..30`)!
    magma_mask[35:41, 14:24] = True     # SW Magma Pocket
    magma_mask[16:22, 38:45] = True     # North Fissure Pool
    magma_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='w')
    m.ht[magma_mask] = 0

    # Value-Separated Volcanic Ash Paths & Central Stone-Forest Clearing
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[26:31, 0:46] = True       # West Entry `(2, 28)` -> Central Ashwood Spine!
    road_mask[10:28, 19:25] = True      # NW Lava-Tube Stair & Mouth Approach (`(22, 10)` spotless!)
    road_mask[26:46, 41:47] = True      # South-Central Approach -> East Petrified Crown Stair!
    road_mask[43:48, 41:62] = True      # South Stair Forecourt!
    road_mask[20:40, 52:66] = True      # East Petrified Crown Sanctuary Clearing (`ht=2`)!
    road_mask[31:45, 25:31] = True      # SW Ashwood Loop!

    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = t_plate[(x + y) % 4]
            elif h >= 2:
                m.L[0, y, x] = t_steel[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = t_ash[(x * 5 + y * 3) % 4]

    # Iron-Grate Bridge crossing the Central Smoldering Root-Hollow (`x=28..38, y=27..30`)!
    bridges = [
        P6A._paint_bridge_h(m, 28, 38, 27, 30, style='grate'),
    ]

    # --- 2. HERO CENTERPIECE: PETRIFIED HEART GROVE, LIVING-HEART STONE TREE & LAVA TUBE ---
    bldgs = []
    # NW Lava-Tube Cave Mouth (`pf_minemouth` at `(21, 7)` -> doorway `(22, 9)` -> `662`!)
    _embed_minemouth(m, W, H, 21, 7)

    # Ring of Monumental Petrified Stone Trees (`nt_deadtree` 3x3) around East Heart Clearing!
    for tx, ty in ((52, 16), (62, 16), (51, 28), (64, 28), (38, 22), (10, 21), (10, 32)):
        P6A._stamp_into(m, W, H, 'nt_deadtree', tx, ty, solid=True, top_rows=1, record_bldg=bldgs)
    # HERO FOCAL TREE: Ancient Living-Heart Petrified Tree (`nt_deadtree` 3x3 at `(57, 20)` flanked by `gd_spire` -> `S811`!)
    P6A._stamp_into(m, W, H, 'nt_deadtree', 57, 20, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gd_spire', 55, 20, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'gd_spire', 60, 20, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'sh_campfire', 12, 26, solid=True, top_rows=1)

    for nm, px, py in (
        ('fw_brazier', 55, 23), ('fw_brazier', 61, 23),
        ('fw_brazier', 19, 11), ('fw_brazier', 25, 11),
        ('gd_spire', 50, 22), ('gd_spire', 65, 22),
        ('ak_boulder', 36, 36), ('ak_rock2', 8, 41),
        ('pf_lantern', 40, 32), ('pf_lantern', 40, 42),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense Overlapping Petrified Ashwood Rim Canopy (`nt_deadtree`, `ak_boulder`, `gd_spire`)
    forest_mask = np.zeros((H, W), dtype=bool)
    forest_mask[0:8, 0:78] = True
    forest_mask[48:56, 0:78] = True
    forest_mask[6:25, 0:11] = True
    forest_mask[32:48, 0:11] = True
    forest_mask[6:48, 69:78] = True
    forest_mask[8:16, 34:52] = True
    forest_mask &= (~road_mask) & (~magma_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_petrified_forest(m, W, H, forest_mask, rng,
                           stamps=('nt_deadtree', 'ak_boulder', 'gd_spire', 'ak_rock2'),
                           step_x=3, step_y=3)

    # Wild `[663]` Petrified Ashwood Grass (Sudowoodo, Carkol, Coalossal, Torkoal, Onix, Charcadet, Golett, Druddigon!)
    _paint_grass_patches(m, [
        (13, 21, 18, 25),
        (25, 36, 33, 44),
        (37, 25, 40, 34),
        (51, 32, 55, 38),
        (61, 32, 66, 38),
        (27, 11, 32, 15),
    ])

    _dress_ground_natural(m, W, H, [
        P1('wr_ember0'), P1('wr_ember1'), P1('gd_crack0'), P1('gd_crack1'),
        P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('wr_bones0'), P1('wr_steam0'),
    ], rng, road_mask, prob=0.52, exclude_rects=[(0, 25, 14, 32), (19, 7, 26, 15), (53, 18, 64, 31)])

    acc_mask = (m.ht >= 1) & (~road_mask) & (~magma_mask) & (~m.cliff) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_deadtree', 'gd_spire', 'ak_rock2', 'nt_boulder'), count=46)

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_FORGE, start=(2, 28), rng=rng,
                      canopy_keys=('nt_deadtree', 'gd_spire', 'ak_rock2'))

    avoid_pts = [(0, 28), (2, 28), (22, 9), (22, 10), (58, 24), (58, 44)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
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
    print(f'  [663 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live Warps <-> 662 (West + NW Lava Tube), Sudowoodo Gag, Secret S811 & ALL 3 PBS Trainers ---
    E = []
    # LIVE West Trail -> `662 The Cinderglass Barrens (126, 44, 'left')`!
    P6A._warp_strip(E, 'West Trail to Cinderglass Barrens', [(0, y) for y in range(26, 31)], 662, 126, 44, 'left', se='Door exit')
    # LIVE NW Secret Lava Tube -> `662 The Cinderglass Barrens (105, 25, 'down')`!
    P6A._warp_strip(E, 'Lava Tube to Cinderglass Barrens', [(22, 9)], 662, 105, 25, 'down', se='Door exit')

    # Secret Living-Heart Stone Tree (`S811` -> `HARDSTONE` + `FIRESTONE`) at the Giant Petrified Trunk!
    tree_rb = (
        f'if $game_switches[{S_LIVING_TREE_663}]\n'
        '  pbMessage(_INTL("THE LIVING-HEART STONE TREE — Deep inside its petrified bark, a faint ember-green pulse still remembers Elowen\'s old forest."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 75, 110) rescue nil\n'
        '  pfm_flash(255, 195, 110, 12, 140)\n'
        '  pbMessage(_INTL("You press your palm to the warm amber hollow of the great petrified trunk. A Hard Stone and a glowing Fire Stone tumble free!"))\n'
        '  pbReceiveItem(:HARDSTONE)\n'
        '  pbReceiveItem(:FIRESTONE)\n'
        f'  $game_switches[{S_LIVING_TREE_663}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Living-Heart Stone Tree Secret', 'at': [58, 23],
              'pages': [{'trigger': 'action', 'commands': [{'script': tree_rb}]}]})

    # Interactive Motionless Sudowoodo Gag (matches Hiker Petros: "I leaned on a trunk and it walked off.")!
    sudo_rb = (
        'Pokemon.play_cry(:SUDOWOODO, 0, 90, 100) rescue nil\n'
        'pbMessage(_INTL("This stone tree trunk wobbles slightly... It\'s a wild Sudowoodo trying its very best to look petrified!"))\n'
        'if pbConfirmMessage(_INTL("Poke the suspiciously jittery stone trunk?"))\n'
        '  setBattleRule("field", :DESERT) rescue nil\n'
        '  WildBattle.start(:SUDOWOODO, 40)\n'
        'else\n'
        '  pbMessage(_INTL("Sudowoodo freezes again with extreme dignity."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Petrified Sudowoodo', 'at': [62, 26],
        'pages': [{'graphic': {'sprite': 'Followers/SUDOWOODO', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sudo_rb}]}],
    })

    # Ashwood Explorer Campfire Medic
    E.append(P6A._medic_npc(
        'Ashwood Botanist', [15, 29], 'NPC 14', 'left',
        'Botanist: Three centuries ago these stone trunks were Elowen oaks — turned to mineral in a single volcanic breath. Rest your team by the fire?',
        "Botanist: All healed! Mind the eastern grove — at least one of those 'trunks' has feet.",
    ))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 663 (`pbs/trainers.txt: # Map 663 The Petrified Ashwood`)!
    E.append(P6B._trainer_event(
        'Pokémon Ranger Alaric', [22, 28], 'trainer_POKEMONRANGER_M', 'down',
        'POKEMONRANGER_M', 'Alaric',
        'Pokémon Ranger Alaric: Careful where you step in the Ashwood — half these trees are stone, and one of them isn\'t a tree!',
        'Pokémon Ranger Alaric: Half these trees are stone. One of them isn\'t a tree.',
        field='DESERT', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Hiker Petros', [43, 36], 'trainer_HIKER', 'left',
        'HIKER', 'Petros',
        'Hiker Petros: I sat down for lunch against an ash-trunk and the whole tree got up and wandered off! Ready for a rock-solid bout?',
        'Hiker Petros: I leaned on a trunk and it walked off.',
        field='DESERT', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Psychic Sybil', [55, 29], 'trainer_PSYCHIC_F', 'right',
        'PSYCHIC_F', 'Sybil',
        'Psychic Sybil: Close your eyes and these stone boughs still whisper green leaves... Let our minds clash!',
        'Psychic Sybil: The forest remembers being green. I remember winning.',
        field='DESERT', sight=4,
    ))

    # Collectibles & Signs
    E.append(P6A._item_ball([29, 13], 'ROCKGEM', 'Item 663 RockGem'))
    E.append(P6A._item_ball([32, 41], 'REVIVE', 'Item 663 Revive'))
    E.append(P6A._item_ball([65, 20], 'ULTRABALL', 'Item 663 UltraBall'))
    E.append(P6A._hidden_item([53, 35], 'FOSSIL' if False else 'RAREBONE', 'Hidden 663 RareBone'))
    E.append(P6A._sign('Petrified Ashwood Sign', [8, 26],
                       'THE PETRIFIED ASHWOOD — Borderland M. ← The Cinderglass Barrens · ↑ NW Obsidian Lava Tube · → Petrified Heart Clearing.'))

    P6A._seal_cells(Lr, TID_FORGE, [(8, 26), (58, 23)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(2, 28), label='663 The Petrified Ashwood',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 28), (2, 28), (22, 9), (22, 10), (58, 24), (58, 44)],
    )

    spec = {
        'id': 663,
        'name': 'The Petrified Ashwood',
        'parent': 662,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'DESERT',
        'tone': [16, 2, -10, 12],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_663,
            'BattleBack': 'volcanic',
        },
        'biome': 'desert',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(663, Lr, spec, '663_the_petrified_ashwood.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_ashkaar_fen_isle.py (Batch 6G): 663 The Petrified Ashwood (78x56, TS 61, live <-> 662 + Lava Tube).\n')
    return Lr


def build_all():
    print('=== Building Batch 6G Part A: Weeping Fen, Lantern Isle, Cinderglass Barrens & Petrified Ashwood (648, 658, 662, 663) ===')
    out = {}
    out[648] = build_648()
    out[658] = build_658()
    out[662] = build_662()
    out[663] = build_663()
    print('=== Part A COMPLETE (4/4 Ashkaar/Fen/Isle maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
