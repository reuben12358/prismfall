#!/usr/bin/env python3
"""mapgen/layouts/batch6f_nadir_charwell.py — Act II Batch 6F (Part B):
Charwell Frontier Town, Bespoke 21x16 Pokémon Center, The Gutterfall & Wormwood Lea
(4 Grand v2 Maps: 630 Charwell, 631 Charwell Pokémon Center, 633 The Gutterfall, 634 Wormwood Lea).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 630 Charwell (74x56, TS 60 PF Rejuv Lumen, Outdoor, :WASTELAND, HealingSpot [630, 22, 16]):
      Ossaria/Nadir sulfur-well & bone-char frontier town:
      * 3-Tier terraced ochre-sandstone & slate stone cisterns (`sdc5_f6`, `rw5_f6` 5-row cliffs!)
      * Raw blue-glowing runoff basin (`PF Cave Pool`) pouring via animated `RJ Waterfall` cascades
        through bone-char filter weirs into a sparkling clean lower cistern (`RJ Still water`)!
      * 1:2:3 Skyline: Foreground sulfur-brick kiln houses (`cv_little`, `cv_mart`, `sh_cot`),
        Midground Charwell Pokémon Center (`cv_pc`, exact door `(22, 15)` -> LIVE `T630_PC` -> 631!)
        & Filter-Weir Guildhouse (`gl_hall`), Hero Grand Bone-Char Kiln (`cv_lantern` + twin `gt_tower`s)!
      * Live Charwell Chalk Wall (`pf_trial_board(:NADIR)`), 2-step canon `"Clean Water"` sidequest
        (`S795` -> `S796` -> `EXPERTBELT` + `FULLHEAL`), canon Ch7 Sump-folk Woman & Char-Burners!
      * LIVE North <-> `621 The Leach Canyons (58, 53, 'up')` & LIVE South <-> `634 Wormwood Lea (38, 2, 'down')`!
  - 631 Charwell Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Ochre-Sandstone & Wrought-Iron!):
      * 3-tile vaulted Ossaria ochre-sandstone back wall, stained glass, stone pilasters & gold clock
      * Value-separated warm ashlar wings, dark Nadir slate apothecary bay, diamond travertine dais
      * 7-wide unobstructed `sandstone` Healing Sanctuary, West Kiln Hearth Lounge (free heal!),
        East Frontier Apothecary & Filtered-Water Basin (`FOUNTAIN_3X3`), automatic TS 34 shadows, **0px void**!
  - 633 The Gutterfall (74x96, TS 58 PF Rejuv Locks, Outdoor, :CORROSIVE_MIRE):
      Nadir's towering 4-tier industrial runoff waterfall canyon & clinging ladder-town descending off
      the Crownland lip straight down into `220 Mirefen`!
      * EXACT LIVE SOUTH LANDING from built `220_mirefen.yaml` Gutterfall Lift: `(40, 90, 'up')` spotless!
      * LIVE South Lift Landing `(38..42, 92..94)` -> `220 Mirefen (15, 6, 'down')` + canon Ch7 `"Down"`
        Lift-Keeper beat (`V127 0 -> 1`)!
      * LIVE North Rim Exit <-> `634 Wormwood Lea (38, 51, 'up')`!
      * Colossal 4-tier animated blue `RJ Waterfall` plunging into `PF Cave Pool` & `PF Sea Cave` basins,
        3 timber/iron-grate sluice bridges, clinging ladder-town, Secret Behind-the-Falls Memorial Ledge
        (`S797` -> `DUSKSTONE` + `CLEANSETAG`), and ALL 3 verified PBS trainers (`Rudge`, `Knox`, `Tad`)!
  - 634 Wormwood Lea (76x54, TS 53 PF Rejuv Wild, Outdoor, :MEADOW):
      Bitter-herb Elowen water-meadows along the clean River Leach with sunken reed pools, willow groves,
      timber causeways, steaming copper wormwood stills, and the Ironway Ford!
      * EXACT LIVE EAST LANDING from built `661_the_ironway.yaml`: `(58, 20, 'left')` spotless!
      * LIVE East Ironway Ford Exit `(75, 18..22)` -> `661 The Ironway (2, 40, 'right')`!
      * LIVE North <-> `630 Charwell (37, 53, 'up')` & LIVE South <-> `633 The Gutterfall (37, 2, 'down')`!
      * Secret Warm Blue Outfall Pipe (`S798` -> `BIGROOT` + `MIRACLESEED`), ALL 4 verified PBS trainers
        (`Melisande`, `Kit`, `Aylmer`, and double battle `TWINS Tilly & Milly`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6f_nadir_charwell.py
"""
import os
import random
import sys

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_ashkaar_highways as P6EH
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents, _seal_cutoff_rims,
)

TID_WILD = 53    # 634 Wormwood Lea
TID_LOCKS = 58   # 633 The Gutterfall (matches built 220 Mirefen!)
TID_LUMEN = 60   # 630 Charwell
TID_INT = 34     # 631 Charwell Pokémon Center

CHARWELL_POS = [0, 19, 6]
CHARWELL_HEAL_SPOT = [630, 22, 16]   # Dry passable plaza tile directly south of cv_pc door (22, 15) on 630!
POS_633 = [0, 20, 12]
POS_634 = [0, 20, 8]

# Canonical Story Flag IDs (`design/FLAGS.md`)
V_CH7_STEP = 127

# Local Batch 6F Part B Switches (reserved 795..798 — verified 100% free repo-wide!)
S_CHARWELL_CHAR = 795   # 630 Charwell: "Clean Water" Step 1 — raw bone-char & Grandmother's story discovered
S_CHARWELL_WEIR = 796   # 630 Charwell: "Clean Water" Step 2 — failing filter weir packed & rewarded
S_GUTTER_SHRINE = 797   # 633 The Gutterfall: Secret ledge behind the blue waterfall memorial lantern
S_WORMWOOD_PIPE = 798   # 634 Wormwood Lea: Secret warm blue outfall pipe discovered


# =================================================================================================
# 1. MAP 630 — CHARWELL (74x56, TS 60 PF Rejuv Lumen, Outdoor Frontier Cistern Town, :WASTELAND)
# =================================================================================================
def build_630():
    """Charwell: Ossaria/Nadir sulfur-well & bone-char frontier town built around terraced stone
    filter cisterns, sulfur-brick kiln houses, lantern square, live T630_PC -> 631, live Chalk Wall
    Trials board, and the 2-step 'Clean Water' sidequest!"""
    W, H = 74, 56
    rng = random.Random(63001)
    s_kit = 'sdc5_f6' if 'sdc5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: s_kit, 2: 'rw5_f6', 3: s_kit, 'default': s_kit}
    m = K.RMap(W, H, TID_LUMEN, seed=63001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'p': ('Cave Pool', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Ochre-Sandstone Cistern & Kiln Town (5-Row Cliffs!) ---
    # Tier 1 (`ht=1`, lower south lantern square & clean cistern terrace y=25..55): South exit -> 634 Wormwood Lea!
    # Tier 2 (`ht=2`, upper civic terrace y=4..20): Charwell PC (`cv_pc`), Grand Bone-Char Kiln (`cv_lantern` + twin `gt_tower`s),
    #                Filter-Weir Guildhouse (`gl_hall`) & raw blue runoff intake basin!
    # Tier 3 (`ht=3`, north sandstone canyon crown y=0..4 flanking the North Leach Canyons pass `x=35..39`)!
    m.ht[:] = 1
    m.ht[4:20, 4:70] = 2
    # Organic curved cliff setbacks breaking ruler-straight lines
    m.ht[17:20, 4:10] = 1
    m.ht[18:20, 62:70] = 1
    # High North Rim Framing (`ht=3`) flanking North Canyon Entry `(35..39, 0)`
    m.ht[0:4, 0:32] = 3
    m.ht[0:4, 43:74] = 3
    # Lower SW & SE Sandstone Overlook Terraces (`ht=2`) framing the southern town square
    m.ht[42:52, 4:17] = 2
    m.ht[41:51, 57:70] = 2

    # 3 Grand 5-Row Stone Staircases climbing Charwell's Terraces!
    m.stairs(20, 19, w=5, n=5, c='d')    # West Civic Stair leading straight up to Charwell PC `(22, 15)`!
    m.stairs(46, 19, w=5, n=5, c='d')    # East Kiln & Guildhouse Stair!
    m.stairs(35, 3, w=5, n=5, c='d')     # North Pass Stair? Wait: North entry (35..39, 0) enters at ht=2!
    # Keep North entry (34..40, 0..10) flat at ht=2 so arriving from 621 lands smoothly on Upper Civic Terrace!
    m.ht[0:5, 32:43] = 2
    # Replace stair #3 with SW Overlook Stair down from SW Kiln Terrace (`ylip=51`? No, place east facing south at ylip=50!)
    m.stairs(61, 50, w=4, n=5, c='d')    # SE Sulfur-Kiln Overlook Stair (lands at y=55? Use ylip=49 -> lands y=54!)
    # Redraw clean heights and stairs without stray stair at (35,3)!
    m.ht[:] = 1
    m.ht[3:20, 4:70] = 2
    m.ht[0:4, 32:43] = 2                 # Clean North Pass Corridor from `621 The Leach Canyons`!
    m.ht[17:20, 4:11] = 1
    m.ht[18:20, 63:70] = 1
    m.ht[0:3, 0:32] = 3
    m.ht[0:3, 43:74] = 3
    m.ht[41:49, 57:69] = 2               # SE Cistern Overlook Bluff (`ylip=48` -> lands y=53!)
    m.ht[42:49, 4:15] = 2                # SW Kiln Bluff (`ylip=48` -> lands y=53!)
    m.stairs(20, 19, w=5, n=5, c='d')    # West Civic Stair directly to Charwell PC (`22, 15`)!
    m.stairs(47, 19, w=5, n=5, c='d')    # East Kiln & Guild Stair!
    m.stairs(61, 48, w=4, n=5, c='d')    # SE Cistern Overlook Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- Terraced Bone-Char Filter Cisterns ---
    # 1. Raw Blue Foundry Runoff Cistern (`PF Cave Pool`) on Mid-West Basin (`x=9..18, y=25..31`)
    raw_mask = np.zeros((H, W), dtype=bool)
    raw_mask[25:32, 9:18] = True
    raw_mask[25:27, 9:11] = False; raw_mask[30:32, 16:18] = False
    # 2. Central Filter-Weir Settling Basin (`PF Cave Pool` upper half -> filtered!)
    raw_mask[25:31, 31:43] = True
    raw_mask[25:27, 31:33] = False; raw_mask[25:27, 41:43] = False
    raw_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, raw_mask, 'Cave Pool', 'pf', cls_char='p')
    m.ht[raw_mask] = 0

    # 3. Clean Bone-Char Filtered Lower Cistern (`RJ Still water`) on Lower East Basin (`x=47..56, y=34..40`)
    clean_mask = np.zeros((H, W), dtype=bool)
    clean_mask[35:41, 46:55] = True
    clean_mask[35:37, 46:48] = False; clean_mask[39:41, 53:55] = False
    # South-West Clean Runoff Basin (`x=18..28, y=42..47`)
    clean_mask[43:48, 19:29] = True
    clean_mask[43:45, 19:21] = False; clean_mask[46:48, 27:29] = False
    clean_mask &= (m.ht == 1) & (~m.cliff) & (~raw_mask)
    P6A._paint_auto_mask(m, clean_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[clean_mask] = 0

    # Twin Animated Waterfalls pouring down the 5-row sandstone cliff face into the West & Central Filter Cisterns!
    P6FA._paint_waterfall(m, 12, 14, 19, 24, bottom_row=True)
    P6FA._paint_waterfall(m, 35, 38, 19, 24, bottom_row=True)

    # Value-Separated Sandstone Promenade, Lantern Square & Filter-Cart Roads
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:19, 35:40] = True        # North Leach Canyons Entry Avenue!
    road_mask[15:19, 14:60] = True       # Upper Civic Promenade (PC -> Grand Kiln -> Guildhouse!)
    road_mask[19:35, 20:25] = True       # West PC Stair -> Lantern Square
    road_mask[19:35, 47:52] = True       # East Guild Stair -> Filter Yards
    road_mask[31:35, 14:64] = True       # Central East-West Lantern Avenue!
    road_mask[31:56, 35:40] = True       # South Lantern Square -> 634 Wormwood Lea!
    road_mask[35:45, 29:45] = True       # Grand Central Lantern Square!
    road_mask[48:55, 58:66] = True       # SE Overlook Stair approach
    road_mask[41:48, 59:67] = True       # SE Overlook Deck

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if (h >= 2 or (29 <= x <= 45 and 35 <= y <= 45)) else pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif h >= 2:
                m.L[0, y, x] = grv_t
            else:
                m.L[0, y, x] = drk_t if (x >= 38 or y >= 44) else grv_t

    # Iron-Grate Weir Bridges crossing the Central Filter Cistern & Clean Basin
    bridges = [
        P6A._paint_bridge_h(m, 30, 44, 31, 33, style='grate'),
    ]

    # --- 2. 1:2:3 Skyline Architecture: Charwell PC, Grand Bone-Char Kiln & Sulfur-Brick Houses ---
    bldgs = []
    # Midground Civic: Charwell Pokémon Center (`cv_pc` 7x7 at (19, 9) -> EXACT DOOR `(22, 15)` -> `HealingSpot [630, 22, 16]`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 19, 9, solid=True, top_rows=2, record_bldg=bldgs)
    # Hero Focal Centerpiece: Grand Bone-Char Kiln & Lantern Foundry (`cv_lantern` 12x9 at (44, 7) + twin `gt_tower` chimneys!)
    P6A._stamp_into(m, W, H, 'gt_tower', 41, 9, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'cv_lantern', 44, 7, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 56, 9, solid=True, top_rows=2, record_bldg=bldgs)
    # Midground East: Filter-Weir Guildhouse (`gl_hall` 11x13 at (58, 22))
    P6A._stamp_into(m, W, H, 'gl_hall', 58, 22, solid=True, top_rows=3, record_bldg=bldgs)
    # Foreground Sulfur-Brick Kiln Cottages & Traders (`cv_little` 6x7, `cv_mart` 6x6, `sh_cot` 8x7)
    P6A._stamp_into(m, W, H, 'cv_little', 7, 34, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'cv_mart', 14, 34, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_cot', 44, 43, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'cv_little', 26, 7, solid=True, top_rows=2, record_bldg=bldgs)

    # Filter-Cart Ore Rails running from East Kiln Yards across Lantern Square!
    P6EH._paint_rail_line(m, [(52, 34), (66, 34)])
    P6EH._paint_rail_line(m, [(6, 33), (18, 33)])

    # Lantern Square, Well, Filter Carts, Market Stalls, Chalk Wall & Warm Braziers
    for nm, px, py in (
        ('pf_pcsign', 26, 15),
        ('pf_well', 36, 38),             # The Char-Well itself in Lantern Square (`cx=36..37`)!
        ('fw_brazier', 33, 39), ('fw_brazier', 41, 39),
        ('pf_lantern', 29, 36), ('pf_lantern', 44, 36),
        ('pf_lantern', 18, 16), ('pf_lantern', 57, 16),
        ('lm_stall_a', 29, 41), ('lm_stall_b', 41, 41),
        ('cv_pump', 30, 29), ('cv_pump', 43, 29),
        ('cv_cart', 60, 34),             # Skimmed East Bone-Char Filter Cart (`S795`, directly on y=34 rail!)
        ('cv_cart', 12, 33),             # West Bone-Char Filter Cart (directly on y=33 rail!)
        ('pf_signpost', 33, 4),          # North Leach Canyons Sign
        ('pf_signpost', 33, 51),         # South Wormwood Lea Sign
        ('pf_signpost', 32, 36),         # Charwell Chalk Wall (`pf_trial_board(:NADIR)`)!
        ('pf_stonebench', 30, 38), ('pf_stonebench', 42, 38),
        ('hb_barrels', 55, 36), ('wr_sacks', 62, 36),
        ('wr_ban_bone', 34, 15), ('wr_ban_bone', 40, 15),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Dense Canyon-Border Shrubs & Dry Borderland Groves around Outer Town Flanks
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    for x0, y0, x1, y1 in (
        (6, 6, 68, 51),     # Keep all town plazas, cisterns, kilns & stairs open!
    ):
        canopy_mask[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('nt_olive', 'nt_pine_red', 'nt_teal_a', 'nt_pine_a'))

    # Rising bone-char filter steam plumes (`lm_steam0/1` pr=2 -> 100% water-safe!) over raw blue basins
    for nm, sx, sy in (('lm_steam0', 11, 27), ('lm_steam1', 15, 29), ('lm_steam0', 34, 27), ('lm_steam1', 40, 28)):
        P6A._stamp_into(m, W, H, nm, sx, sy, solid=False, top_rows=1)

    town_tex = [P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('lm_wear0'), P1('lm_wear2'), P1('gr_tuft0'), P1('wr_rut0')]
    _dress_ground_natural(m, W, H, town_tex, rng, road_mask, prob=0.70,
                          exclude_rects=[(19, 14, 26, 18), (34, 0, 41, 4), (34, 51, 41, 55), (30, 35, 44, 44)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[34:46, 28:46] = False  # Keep Lantern Square spotless!
    open_mask[13:19, 17:32] = False  # Keep PC & Guild promenade spotless!
    open_mask[32:37, 52:67] = False  # Keep East filter rail yard clear!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('nt_olive', 'nt_pine_red', 'nt_pine_a', 'ck_boulder', 'nt_bush0'),
                            count=95)

    # Guarantee PC door `(22, 15)`, HealSpot `(22, 16)`, and North/South roads 100% spotless!
    for x, y in [(22, 15), (22, 16), (37, 2), (37, 53), (60, 35)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    if (xx, yy) not in ((22, 15),):
                        m.taken[yy, xx] = False
                    if (xx, yy) in ((22, 16), (37, 2), (37, 53)):
                        m.L[1, yy, xx] = 0

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Bridge Under-Shadows ---
    avoid = [(22, 15), (22, 16), (37, 2), (37, 53), (49, 16), (63, 35), (10, 41), (17, 40)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LUMEN,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_LUMEN, (37, 2), rng, canopy_keys=('nt_olive', 'nt_pine_red', 'nt_pine_a'))
    print(f'  [630 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live T630_PC -> 631, North/South Exits, Chalk Wall, 'Clean Water' Sidequest & Canon NPCs ---
    E = []
    # LIVE Door Link -> `631 Charwell Pokémon Center` (`T630_PC`! Arrive at `(22, 16)` facing down!)
    E.append({'type': 'door', 'name': 'Charwell Pokémon Center Door', 'at': [22, 15], 'link': 'T630_PC', 'arrive': [22, 16, 'down']})
    # LIVE North Exit -> `621 The Leach Canyons (58, 53, 'up')`!
    P6A._warp_strip(E, 'North to The Leach Canyons', [(x, 0) for x in range(35, 40)], 621, 58, 53, 'up', se='Door exit')
    # LIVE South Exit -> `634 Wormwood Lea (38, 2, 'down')`!
    P6A._warp_strip(E, 'South to Wormwood Lea', [(x, 55) for x in range(35, 40)], 634, 38, 2, 'down', se='Door exit')

    # LIVE TRIALS BOARD: Charwell Char-Burners' Chalk Wall (`001_Trials_Config.rb` Hall 630 -> `:NADIR`!)
    board_rb = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:NADIR)\n'
        'else\n'
        '  pbMessage(_INTL("CHARWELL CHALK WALL — Nadir & Leach Borderland Contracts:\\n• CLEAN WATER: Investigate skimmed bone-char filter carts & pack the failing central weir."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Charwell Chalk Wall (Trials Board)', 'at': [32, 37],
              'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]})

    # CANON 2-STEP SIDEQUEST "CLEAN WATER" (`NA_CLEAN_WATER`: `S_CHARWELL_CHAR` -> `S_CHARWELL_WEIR`!)
    char_master_rb = (
        f'if $game_switches[{S_CHARWELL_WEIR}]\n'
        '  pbMessage(_INTL("Master Char-Burner: The central filter weir\'s running clear again — and with the new split chute, even the lower sump families get clean cistern water. Thank you!"))\n'
        f'elsif $game_switches[{S_CHARWELL_CHAR}]\n'
        '  pbMessage(_INTL("Master Char-Burner: Wait — it was Granny Mara skimming the bone-char carts? For families the Meridian schedule skipped?!"))\n'
        '  ch = pbMessage(_INTL("Master Char-Burner: What do we do with the fresh bone-char sack you brought?"), [\n'
        '    _INTL("Reroute the weir sluice to share clean water with both!"),\n'
        '    _INTL("Pack the main town weir and report the leak.")\n'
        '  ], 1)\n'
        '  if ch == 0\n'
        '    pbMessage(_INTL("Master Char-Burner: ...Hah! Splitting the weir chute so nobody\'s skipped. Corvin Mott himself would applaud that!"))\n'
        '  else\n'
        '    pbMessage(_INTL("Master Char-Burner: Fair enough — main weir\'s packed tight, and I\'ll see Mara\'s household gets an official barrel ration every week."))\n'
        '  end\n'
        '  pbSEPlay("Mining reveal", 80, 100) rescue nil\n'
        '  pbMessage(_INTL("Master Char-Burner: Take this Expert Belt and Full Heal for keeping Charwell\'s well clean!"))\n'
        '  pbReceiveItem(:EXPERTBELT)\n'
        '  pbReceiveItem(:FULLHEAL)\n'
        f'  $game_switches[{S_CHARWELL_WEIR}] = true\n'
        'else\n'
        '  pbMessage(_INTL("Master Char-Burner: Ossarian bone-char keeps the River Leach drinkable before it drops toward Elowen and Nadir."))\n'
        '  pbMessage(_INTL("Master Char-Burner: Problem is, someone\'s been skimming our bone-char filter carts over on the east rails! Check the east cart and bring back a spare sack if you can."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Master Char-Burner (Clean Water)', 'at': [39, 34],
              'pages': [{'graphic': {'sprite': 'NPC 25', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': char_master_rb}]}]})

    cart_rb = (
        f'if $game_switches[{S_CHARWELL_CHAR}]\n'
        '  pbMessage(_INTL("The east filter cart still smells sharply of kiln-baked bone-char and clean sulfur ash."))\n'
        'else\n'
        '  pbMessage(_INTL("You inspect the skimmed east rail cart — fresh charcoal dust leads right to a quiet sump-folk grandmother filling canvas filter bags!"))\n'
        '  pbMessage(_INTL("Granny Mara: Don\'t tell the Meridian water-clerk, dearie... The main cart skips six sump families down by the lower sluice. Here — take a full spare sack of bone-char back to the Master Char-Burner!"))\n'
        '  pbSEPlay("Item get", 80, 100) rescue nil\n'
        '  pbMessage(_INTL("Obtained a fresh sack of Ossarian Bone-Char! Bring it to the Master Char-Burner by the central weir!"))\n'
        f'  $game_switches[{S_CHARWELL_CHAR}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'East Bone-Char Filter Cart', 'at': [60, 34],
              'pages': [{'trigger': 'action', 'commands': [{'script': cart_rb}]}]})

    # Canon Ch7 Town NPCs (`story/26_SCRIPT_CH7.md` & `design/maps.json`)
    E.append(P6A._npc('Sump-Folk Woman', [33, 40], 'NPC 08', 'right', [
        'Sump-Folk Woman: Up top they say Nadir\'s dirty.',
        'Sump-Folk Woman: Up top\'s where the dirt comes FROM, love. We just live under the tap.',
    ]))
    E.append(P6A._npc('Sump-Folk Grandmother (Mara)', [62, 35], 'NPC 17', 'left', [
        'Granny Mara: Clean water shouldn\'t belong only to whoever holds a Zenith tariff stamp. Good bone-char belongs to everyone along the Leach.',
    ]))
    E.append(P6A._npc('Meridian Water Inspector', [52, 17], 'trainer_SCIENTIST', 'down', [
        'Water Inspector: Effluent trace readings from Lumen\'s foundry line are up twelve percent this quarter. Charwell\'s kilns will need double bone-char batches.',
    ]))
    E.append(P6A._npc('Kiln Apprentice', [49, 17], 'NPC 21', 'down', [
        'Kiln Apprentice: That towering sulfur-brick hall behind me is the Grand Bone-Char Kiln! You can smell the charred fossils from half a league up the canyon.',
    ]))
    E.append(P6A._npc('River-Folk Merchant', [30, 43], 'NPC 14', 'up', [
        'River Merchant: Trade\'s simple in Charwell: Ossaria sends bone-char, Nadir sends scrap iron, and Elowen sends wormwood bitters up from the south meadows!',
    ]))
    E.append(P6A._follower('Kiln Trapinch', [47, 17], 'TRAPINCH', 'down',
                           'Trapinch crunches happily on a cool clinker beside the Grand Bone-Char Kiln.'))
    E.append(P6A._follower('Filter-Basin Grimer', [29, 32], 'GRIMER_1', 'right',
                           'Alolan Grimer happily laps iridescent sludge off the intake grate before it hits the char-bed!'))
    E.append(P6A._follower('Market Skiddo', [42, 43], 'SKIDDO', 'left',
                           'Skiddo watches travellers cross Lantern Square toward the Pokémon Center.'))

    # Signs & Collectibles
    E.append(P6A._sign('Charwell North Sign', [33, 5],
                       'CHARWELL — The Bone-Char Filter Town. ↑ The Leach Canyons (621) · ↓ Lantern Square & Wormwood Lea (634).'))
    E.append(P6A._sign('Charwell South Sign', [33, 52],
                       'SOUTH TO WORMWOOD LEA (634) — Elowen\'s bitter water-meadows & the road to the Gutterfall.'))
    E.append(P6A._sign('Charwell PC Sign', [26, 16],
                       'CHARWELL POKÉMON CENTER — Heal your team & warm up by the Frontier Kiln Hearth!'))
    E.append(P6A._sign('The Char-Well Plaque', [36, 40],
                       'THE CHAR-WELL — "Bone-char keeps the well clean, and clean water keeps the border at peace."'))
    E.append(P6A._item_ball([63, 45], 'CHARCOAL', 'Item 630 Charcoal'))
    E.append(P6A._item_ball([10, 44], 'BLACKSLUDGE', 'Item 630 BlackSludge'))
    E.append(P6A._item_ball([12, 13], 'REVIVE', 'Item 630 Revive'))
    E.append(P6A._hidden_item([56, 37], 'RAREBONE', 'Hidden 630 RareBone'))

    P6A._seal_cells(Lr, TID_LUMEN, [(32, 37), (60, 34), (33, 5), (33, 52), (26, 16), (36, 40), (37, 40)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(37, 2), label='630 Charwell',
        check_rubric=True, outdoor=True,
        must_be_clear=[(22, 16), (37, 0), (37, 2), (37, 53), (37, 55), (60, 35), (32, 38)],
    )

    spec = {
        'id': 630,
        'name': 'Charwell',
        'parent': 621,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Ossaria', 'bgs': ''},
        'field': 'WASTELAND',
        'tone': [14, 4, -10, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'HealingSpot': CHARWELL_HEAL_SPOT,
            'MapPosition': CHARWELL_POS,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(630, Lr, spec, '630_charwell.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_nadir_charwell.py (Batch 6F): 630 Charwell (74x56, TS 60, live T630_PC -> 631 & <-> 621/634).\n')
    return Lr


# =================================================================================================
# 2. MAP 631 — CHARWELL POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Ochre Sandstone + Wrought Iron!)
# =================================================================================================
def build_631():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Ossaria Ochre-Sandstone + Nadir Wrought-Iron Frontier Sanctuary:
      - 3-tile vaulted Duneholt sandstone masonry back wall, stained glass, stone pilasters,
        gold wall clock & warm wrought-iron brass lamps!
      - Value-separated warm sandstone ashlar wings, dark slate-stone apothecary bay (`BLUE_STONE`),
        travertine-diamond Healing Dais, terracotta & charcoal woven rugs!
      - 7-wide unobstructed `sandstone` Healing Sanctuary (`counter_xs: 7..13, counter_y: 5`),
        West Bone-Char Kiln Hearth Lounge (free heal!), East Frontier Apothecary & Filtered-Water
        Basin (`FOUNTAIN_3X3`), automatic TS 34 cast shadows, **0px black void**!"""
    W, H = 21, 16
    cx = 10
    fy0, fy1 = 3, 13
    vy, ey = 14, 15
    nx, ny = 10, 4
    c_x0, c_x1 = nx - 3, nx + 3   # 7..13 (7-wide unobstructed Healing Sanctuary!)
    cy = ny + 1                   # 5

    anc = {
        'size': (W, H), 'cx': cx, 'floor_y': (fy0, fy1),
        'vestibule_y': vy, 'exit_y': ey, 'exit_xs': (cx - 1, cx, cx + 1),
        'arrive': (cx, vy),
        'nurse': (nx, ny), 'healing_balls': (nx - 1, ny), 'heal_pod': (nx - 2, ny - 2),
        'counter_xs': (c_x0, c_x1), 'counter_y': cy, 'nurse_stand': (nx, ny + 2),
        'pc': (14, 3), 'pc_stand': (14, 4),
        'screen': (16, 2), 'town_map': (18, 2),
        'rest_bench': ((2, 9), (3, 9)), 'board': (15, 12),
        'npc_spots': ((6, 10), (14, 10), (7, 12)),
    }

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]
    cfg = dict(PCK.THEMES['duneholt'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['wall_art'] = PCK.WALL_PAINTING_SEA
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [14, 4, -10, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Ossaria Warm Sandstone Wings + Dark Nadir Wrought-Iron Slate Apothecary Bay + Travertine Dais!
    for y in range(fy0, fy1 + 1):
        for x in range(1, W - 1):
            if floor[y, x]:
                L[0, y, x] = PCK.WARM_ASHLAR_TILE
    PCK._put_9slice(L, PCK.STEEL_SLATE_FLOOR, 14, 6, 19, 12, z=0, mask=floor)   # East Nadir Wrought-Iron Apothecary Bay
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Woven Frontier Runners (`BROWN_WOVEN_RUG` center + `TERRACOTTA_CARAVAN_RUG` hearth lounge + `BLUE_MARITIME_RUG` filter bay!)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.TERRACOTTA_CARAVAN_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.BLUE_MARITIME_RUG, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Ossaria Ochre-Sandstone & Nadir Wrought-Iron Back Wall
    PCK._put_grid_force(L, PCK.GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GLASS_WIN_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # 7-Wide Unobstructed Sandstone Healing Sanctuary
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'sandstone', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='palm')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Sulfur-Brick Kiln Hearth Lounge & Timber Rest Bench
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.WOOD_BARREL, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.TERRACOTTA_CARAVAN_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.TERRACOTTA_CARAVAN_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Frontier Apothecary Assay Workbench & Indoor Bone-Char Filtered Spring Basin (`FOUNTAIN_3X3`)!
    PCK._put_grid_force(L, PCK.ORE_GOLD, 16, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.ORE_QUARTZ, 18, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.FOUNTAIN_3X3, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.ASSAY_WORKBENCH, 16, 10, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("CHARWELL WATER-FILTER MONITOR — Leach Basin Telemetry:"))\n'
        'pbMessage(_INTL("\'...Bone-char weir efficiency 84%; Leach Canyons intake turbidity rising; Mirefen Infirmary requesting wormwood bitters shipment.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("CHARWELL FRONTIER BOARD — Ossaria / Nadir Borderland:"))\n'
        'pbMessage(_INTL("1. CLEAN WATER: Help the Master Char-Burner inspect the skimmed east rail cart."))\n'
        'pbMessage(_INTL("2. SOUTH ROAD: Wormwood Lea\'s bitter herbs keep the marsh leeches away — stock Antidotes before the Gutterfall!"))\n'
        'pbMessage(_INTL("3. FREE HEARTH REST: Filtered spring tea available at the West Kiln Hearth."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Bone-char filtered spring water simmers with Elowen wormwood tea over the kiln hearth. Rest on the bench?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel refreshed, scrubbed clean of canyon dust, and ready for the Leach Road!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T630_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T630_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T630_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Charwell Filter Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Charwell Frontier Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Kiln Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Kiln Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Frontier Apothecary', anc['npc_spots'][0], 'NPC 14', 'right', [
            'Apothecary: Our east basin runs straight through triple-packed Ossarian bone-char! Cleanest glass of water between Duneholt and Mirefen.',
        ]),
        P6A._npc('Nadir Sump-Runner', anc['npc_spots'][1], 'NPC 21', 'left', [
            'Sump-Runner: Heading down the Gutterfall into Mirefen? Buy a proper rebreather at the bottom — don\'t let anyone sell you a paper mask.',
        ]),
        P6A._npc('Ossarian Char-Drover', anc['npc_spots'][2], 'NPC 25', 'up', [
            'Char-Drover: Half the town\'s Ossarian sandstone, half\'s Nadir wrought-iron. Somehow both halves hold each other up!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 631 Charwell PC')
    P6A._verify_sprites_exist(events, '631 Charwell Pokémon Center')
    P6A._check_ruby_syntax(events, '631 Charwell Pokémon Center')

    spec = {
        'id': 631,
        'name': 'Charwell Pokémon Center',
        'parent': 630,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': CHARWELL_HEAL_SPOT, 'MapPosition': CHARWELL_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'duneholt',
        '_layout': 'charwell_sandstone_iron',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 631 Charwell Pokémon Center (21x16)')
    print(f'  [631 Charwell PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '631.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '631_charwell_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6f_nadir_charwell.py (Batch 6F): 631 Charwell Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/631.npy')
    return L


# =================================================================================================
# 3. MAP 633 — THE GUTTERFALL (74x96, TS 58 PF Rejuv Locks, Outdoor 4-Tier Waterfall Ravine, :CORROSIVE_MIRE)
#    CRITICAL:
#      - 220_mirefen.yaml Gutterfall Lift warps to 633 (40, 90, 'up') -> SPOTLESS!
# =================================================================================================
def build_633():
    """The Gutterfall: Towering 4-tier Nadir industrial canal & runoff waterfall road dropping off
    the Crownland escarpment into Mirefen's marsh! Features a colossal multi-tier animated blue
    waterfall, 3 timber/iron-grate sluice bridges, clinging ladder-town shacks & cranes, canon Ch7
    'Down' Lift-Keeper scene (V127 0->1), Secret Behind-the-Falls Memorial Ledge (`S797`),
    exact live landing `(40, 90)` from `220 Mirefen`, and ALL 3 verified PBS trainers!"""
    W, H = 74, 96
    rng = random.Random(63301)
    z_kit = 'cvZ5_f6' if 'cvZ5_f6' in K.KITS else 'rw5_f6'
    kdict = {1: 'rw5_f6', 2: z_kit, 3: 'rw5_f6', 4: z_kit, 'default': 'rw5_f6'}
    m = K.RMap(W, H, TID_LOCKS, seed=63301, water='Sea Cave', kit=kdict)
    m.auto = {
        'w': ('Sea Cave', 'pf'),
        'p': ('Cave Pool', 'pf'),
        'l': ('Lock Water', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Monumental 4-Tier Descending Waterfall Ravine (74x96, 5-Row Cliffs!) ---
    # Tier 4 (`ht=4`, y=0..18): Crownland Rim Arrival from `634 Wormwood Lea` `(35..39, 0)` & Zenith Outfall Pipe Lip!
    # Tier 3 (`ht=3`, y=24..42): Upper Ladder-Town Terrace & Sluice Bridge #1!
    # Tier 2 (`ht=2`, y=48..67): Mid Mist Terrace, Behind-the-Falls Secret Ledge (`S797`) & Sluice Bridge #2!
    # Tier 1 (`ht=1`, y=73..95): Lower Nadir Sump Floor, Plunge Basin, Mirefen Lift Stage (`(40, 90)` spotless!) & Sluice Bridge #3!
    m.ht[:] = 1
    m.ht[0:68, 4:70] = 2
    m.ht[0:43, 5:69] = 3
    m.ht[0:19, 4:70] = 4
    # Sculpted curved cliff setbacks breaking ruler-straight horizontal ledges
    m.ht[64:68, 4:14] = 1; m.ht[65:68, 59:70] = 1
    m.ht[39:43, 5:15] = 2; m.ht[40:43, 58:69] = 2
    m.ht[16:19, 4:16] = 3; m.ht[15:19, 57:70] = 3

    # 3 Grand 5-Row Switchback Staircases descending the Ravine Walls (alternating West -> East -> West!)
    m.stairs(18, 18, w=5, n=5, c='.')    # Tier 4 -> Tier 3 West Switchback Stair (`y=18..22`, lands `y=23`!)
    m.stairs(51, 42, w=5, n=5, c='.')    # Tier 3 -> Tier 2 East Switchback Stair (`y=42..46`, lands `y=47`!)
    m.stairs(17, 67, w=5, n=5, c='.')    # Tier 2 -> Tier 1 West Lower Descent Stair (`y=67..71`, lands `y=72`!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- Colossal Multi-Tier Blue Runoff Waterfall & Glowing Plunge Basins (`PF Cave Pool` + `PF Sea Cave`) ---
    # Each tier has a glowing blue-green plunge pool receiving the roaring cascade from above!
    pool_t4 = np.zeros((H, W), dtype=bool)
    pool_t4[6:18, 31:41] = True          # Upper Crownland Outfall Channel (Tier 4 -> feeds Waterfall 1!)
    pool_t4[6:8, 31:33] = False; pool_t4[6:8, 39:41] = False
    pool_t4 &= (m.ht == 4) & (~m.cliff)
    P6A._paint_auto_mask(m, pool_t4, 'Cave Pool', 'pf', cls_char='p')
    m.ht[pool_t4] = 0

    pool_t3 = np.zeros((H, W), dtype=bool)
    pool_t3[24:42, 30:42] = True         # Tier 3 Mid-Upper Cascade Channel!
    pool_t3[24:26, 30:32] = False; pool_t3[24:26, 40:42] = False
    pool_t3 &= (m.ht == 3) & (~m.cliff)
    P6A._paint_auto_mask(m, pool_t3, 'Cave Pool', 'pf', cls_char='p')
    m.ht[pool_t3] = 0

    pool_t2 = np.zeros((H, W), dtype=bool)
    pool_t2[48:67, 30:42] = True         # Tier 2 Mid-Lower Mist Channel!
    pool_t2[48:50, 30:32] = False; pool_t2[48:50, 40:42] = False
    pool_t2 &= (m.ht == 2) & (~m.cliff)
    P6A._paint_auto_mask(m, pool_t2, 'Cave Pool', 'pf', cls_char='p')
    m.ht[pool_t2] = 0

    # Lower Tier 1 Mire Sump & Plunge Pool (`PF Sea Cave` tag=7 dark Nadir mire + `PF Cave Pool` glow!)
    mire_t1 = np.zeros((H, W), dtype=bool)
    mire_t1[73:86, 26:46] = True         # Grand Plunge Basin directly under Waterfall 3!
    mire_t1[73:75, 26:29] = False; mire_t1[73:75, 43:46] = False
    mire_t1[83:95, 6:22] = True          # West Sump Fen Marsh
    mire_t1[83:95, 52:68] = True         # East Sump Fen Marsh
    mire_t1 &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, mire_t1, 'Sea Cave', 'pf', cls_char='w')
    m.ht[mire_t1] = 0

    # 3 Colossal Animated Blue Waterfall Drops plunging down EVERY 5-row cliff face (`x=33..38`)!
    P6FA._paint_waterfall(m, 33, 38, 18, 24, bottom_row=True)
    P6FA._paint_waterfall(m, 33, 38, 42, 48, bottom_row=True)
    P6FA._paint_waterfall(m, 33, 38, 67, 73, bottom_row=True)

    # Winding Ravine Service Road, Ladder-Town Walkways & Mirefen Lift Stage (`(40, 90)` spotless!)
    road_mask = np.zeros((H, W), dtype=bool)
    # Tier 4: North Entry `(35..39, 0)` -> west along rim `(18..42, 2..6)` -> down Stair 1 `(18..22, 6..23)`!
    road_mask[0:7, 35:40] = True
    road_mask[2:6, 18:42] = True
    road_mask[5:24, 18:23] = True
    # Tier 3: West landing `(18..23, 23..35)` -> Sluice Bridge #1 `(y=31..34)` -> East Stair 2 `(51..55, 31..47)`!
    road_mask[23:36, 16:24] = True
    road_mask[31:35, 16:56] = True
    road_mask[31:48, 51:56] = True
    # Tier 2: East landing `(51..56, 47..59)` -> Sluice Bridge #2 `(y=56..59)` -> West Stair 3 `(17..21, 56..72)`!
    road_mask[47:61, 49:58] = True
    road_mask[56:60, 17:58] = True
    road_mask[56:73, 17:22] = True
    # Secret Behind-the-Falls Ledge Trail (Tier 2 north-east behind the mist `x=42..52, y=49..56`)!
    road_mask[49:56, 43:51] = True
    # Tier 1: West landing `(17..22, 72..81)` -> Sluice Bridge #3 `(y=78..81)` -> South Mirefen Lift Stage `(36..44, 86..94)`!
    road_mask[72:82, 16:26] = True
    road_mask[78:82, 18:54] = True
    road_mask[78:92, 46:51] = True
    road_mask[86:95, 34:50] = True       # Broad Mirefen Lift Landing (`(40, 90)` dead center!)

    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    low_f = [P1('lm_low0'), P1('lm_low1'), P1('lm_road0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if h >= 3 else pave[(x + y) % 2]
                m.L[1, y, x] = 0
            elif h == 4:
                m.L[0, y, x] = pave[(x + y) % 2] if x < 36 else low_f[(x + y) % 3]
            elif h == 3:
                m.L[0, y, x] = low_f[(x + y) % 3] if x < 42 else pave[(x + y) % 2]
            else:
                # Keep dark wet mire turf on Tier 1/2 off-road while tinting west slate pads
                if x < 28 and h == 2:
                    m.L[0, y, x] = low_f[(x + y) % 3]

    # 3 Dramatic Timber & Iron-Grate Sluice Bridges crossing the Blue Waterfall Channels!
    bridges = [
        P6A._paint_bridge_h(m, 29, 43, 31, 34, style='fw'),      # Upper Ladder-Town Timber Sluice Bridge!
        P6A._paint_bridge_h(m, 29, 43, 56, 59, style='grate'),   # Mid Mist Iron-Grate Sluice Bridge!
        P6A._paint_bridge_h(m, 25, 47, 78, 81, style='fw'),      # Lower Plunge-Basin Timber Causeway!
    ]

    # --- 2. Clinging Ladder-Town Shacks, Cranes, Lift Cage & Lanterns ---
    bldgs = []
    # Tier 3 Upper Ladder-Town Shacks (`gl_flat1` 6x6, `gl_shed` 4x6, `hb_crane` 3x5)
    P6A._stamp_into(m, W, H, 'gl_flat1', 9, 25, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gl_shed', 57, 26, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_crane', 45, 25, solid=True, top_rows=2, record_bldg=bldgs)
    # Tier 2 Mid Mist Ladder-Town Shacks (`cv_little` 6x7, `gl_flat2` 7x6)
    P6A._stamp_into(m, W, H, 'cv_little', 9, 49, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gl_flat2', 58, 50, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_crane', 24, 49, solid=True, top_rows=2, record_bldg=bldgs)
    # Tier 1 Lower Lift-Station Crane & Winch Shed (`hb_wheelhouse` 3x3 + `gl_shed` 4x6 beside Mirefen Lift!)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 32, 87, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_crane', 45, 86, solid=True, top_rows=2, record_bldg=bldgs)

    # Iron-Grate Lift Cage Floor Platform (`(38..42, 92..94)` -> LIVE warp to `220 Mirefen (15, 6, 'down')`!)
    for ly in range(92, 95):
        for lx in range(38, 43):
            m.L[0, ly, lx] = P1('lm_grate')
            m.L[1, ly, lx] = 0

    for nm, px, py in (
        ('pf_shrine', 43, 49),           # Secret Behind-the-Falls Memorial Lantern Niche (`S797`)!
        ('fw_brazier', 42, 50), ('fw_brazier', 45, 50),
        ('cv_pump', 27, 11), ('cv_pump', 43, 11),  # Zenith Outfall Sluice Pipes at the Crownland Lip!
        ('cv_pump', 34, 91), ('cv_pump', 46, 91),  # Lower Lift-Stage Slag-Drip Outfall Pipes flanking the cage!
        ('cv_ladder', 25, 28), ('cv_ladder', 48, 35), ('cv_ladder', 26, 61), ('cv_ladder', 56, 57),
        ('pf_lantern', 28, 30), ('pf_lantern', 44, 30),
        ('pf_lantern', 28, 55), ('pf_lantern', 44, 55),
        ('pf_lantern', 36, 89), ('pf_lantern', 44, 89),
        ('pf_signpost', 41, 3),          # North Wormwood Lea Rim Sign
        ('pf_signpost', 36, 86),         # Mirefen Lift Cage Sign ("Down's a copper. Up's a silver.")
        ('hb_barrels', 55, 36), ('hb_crates4', 12, 34), ('hb_barrels', 49, 89),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Wet Mire-Rim Twisted Trees & Dark Pines along Ravine Flanks
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    for x0, y0, x1, y1 in (
        (10, 3, 64, 17),     # Tier 4 rim (lush 4-tile wet forest framing both outer cliffs!)
        (10, 24, 63, 40),    # Tier 3 ladder-town
        (10, 48, 63, 65),    # Tier 2 mist terrace
        (9, 73, 64, 93),     # Tier 1 plunge basin, side grass clearings & lift stage
        (33, 86, 51, 96),    # Mirefen Lift Cage landing pad spotless down to y=95!
    ):
        canopy_mask[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('nt_teal_a', 'nt_pine_a', 'nt_pine_red', 'nt_olive'))

    # Rising Waterfall Mist Plumes (`lm_steam0/1`, pr=2 -> 100% water-safe!) & Submerged Plunge Boulders (`cs_wrock0/1`, 0xf)
    all_water = pool_t4 | pool_t3 | pool_t2 | mire_t1
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1'), P1('cs_wrock2')]
    for y in range(6, 94, 3):
        for x in range(7, 67, 3):
            if all_water[y, x] and m.cls[y, x] in ('w', 'p') and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                r = rng.random()
                if r < 0.34 and y - 1 >= 0 and m.L[2, y - 1, x] == 0:
                    P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                elif r < 0.56:
                    m.L[1, y, x] = rng.choice(w_rocks)

    # Mire Wild Grass Patches (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (46, 5, 63, 15), (9, 5, 17, 15),
        (16, 25, 28, 30), (48, 25, 56, 30), (57, 34, 64, 40),
        (15, 50, 23, 55), (50, 61, 63, 65), (10, 60, 16, 66),
        (9, 74, 16, 82), (53, 74, 63, 82), (24, 87, 31, 93), (52, 87, 63, 92),
    ])

    mire_tex = [P1('lm_wear0'), P1('lm_wear2'), P1('lm_wear4'), P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('gr_tuft0')]
    _dress_ground_natural(m, W, H, mire_tex, rng, road_mask, prob=0.82,
                          exclude_rects=[(34, 0, 41, 4), (36, 87, 45, 95)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[85:95, 33:50] = False  # keep Mirefen Lift landing spotless!
    open_mask[48:55, 42:51] = False  # keep Behind-the-Falls memorial clear!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('nt_teal_a', 'nt_pine_a', 'nt_pine_red', 'ck_boulder', 'nt_bush0', 'nt_reed0'),
                            count=185)

    # Guarantee exact Mirefen arrival `(40, 90)` & North arrival `(37, 2)` 100% spotless!
    for x, y in [(40, 90), (40, 92), (37, 2)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_LOCKS)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & 3 Sluice-Bridge Shadows ---
    avoid = [(40, 90), (40, 92), (37, 2), (43, 52)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_LOCKS,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_LOCKS, (40, 90), rng, canopy_keys=('nt_teal_a', 'nt_pine_a', 'nt_olive'))
    print(f'  [633 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Exits (634 & 220 Mirefen!), Ch7 'Down' Lift-Keeper, Secret Ledge & ALL 3 PBS Trainers ---
    E = []
    # LIVE North Rim Exit -> `634 Wormwood Lea (38, 51, 'up')`!
    P6A._warp_strip(E, 'North to Wormwood Lea', [(x, 0) for x in range(35, 40)], 634, 38, 51, 'up', se='Door exit')
    # LIVE South Mirefen Lift Cage -> built `220 Mirefen (15, 6, 'down')` (exact return from `(40, 90)`!)
    P6A._warp_strip(
        E, 'Gutterfall Lift Down to Mirefen',
        [(x, 93) for x in range(38, 43)] + [(x, 94) for x in range(38, 43)],
        220, 15, 6, 'down', se='Door enter',
    )

    # CANON CH7 "DOWN" LIFT-KEEPER BEAT (`story/26_SCRIPT_CH7.md`, advances `V127 0 -> 1`!)
    lift_rb = (
        f'if $game_variables[{V_CH7_STEP}] >= 1\n'
        '  pbMessage(_INTL("Lift-Keeper: Step right onto the iron grate cage whenever you\'re heading down to Mirefen. Mind the drips!"))\n'
        'else\n'
        '  pbMessage(_INTL("Lift-Keeper: Down\'s a copper. Up\'s a silver. Don\'t ask why. Everybody asks why."))\n'
        '  pbMessage(_INTL("(Far overhead, Zenith\'s outfall steams into the blue waterfall — down here, the sky gives way to iron girders and dripping slag.)"))\n'
        '  pbMessage(_INTL("Lift-Keeper: Welcome to Nadir. Mind the drips. Rebreathers at the bottom, two bones. Don\'t buy the cheap ones — the cheap ones are just masks."))\n'
        f'  $game_variables[{V_CH7_STEP}] = 1\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Gutterfall Lift-Keeper (Ch7 Down)', 'at': [43, 90],
              'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': lift_rb}]}]})
    E.append(P6A._npc('Rebreather Peddler', [36, 90], 'NPC 21', 'right', [
        'Peddler: Charcoal-lined rebreathers! Two bones! Ignore the lift-keeper, mine filter out at least half the penny taste!',
    ]))
    E.append(P6A._medic_npc(
        'Ladder-Town Medic', [22, 33], 'NPC 06', 'down',
        'Ladder-Town Medic: Mist off the blue falls stings if your Pokémon aren\'t used to Nadir\'s air! Sit by the braziers and let me heal your team.',
        'Ladder-Town Medic: All cleared up! Mind your footing on the lower sluice grates.',
    ))
    E.append(P6A._follower('Mire Croagunk', [47, 82], 'CROAGUNK', 'left',
                           'Croagunk puffs its cheeks happily in the cool blue mist rolling off the plunge basin.'))

    # Secret Behind-the-Falls Memorial Ledge (`S_GUTTER_SHRINE` -> `DUSKSTONE` + `CLEANSETAG`!)
    shrine_rb = (
        f'if $game_switches[{S_GUTTER_SHRINE}]\n'
        '  pbMessage(_INTL("Dozens of small oil lanterns burn softly behind the curtain of blue water, left by sump-folk for those Nadir lost."))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 60, 120) rescue nil\n'
        '  pfm_flash(190, 215, 255, 10, 120)\n'
        '  pbMessage(_INTL("Tucked on a dry stone shelf right beside the roaring blue cascade sits a quiet row of sump-folk memorial lanterns."))\n'
        '  pbMessage(_INTL("Beside an unlit brass lantern rest a Dusk Stone and a Cleanse Tag — a quiet blessing for travellers descending into Nadir!"))\n'
        '  pbReceiveItem(:DUSKSTONE)\n'
        '  pbReceiveItem(:CLEANSETAG)\n'
        f'  $game_switches[{S_GUTTER_SHRINE}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Behind-the-Falls Lantern Shrine (Secret)', 'at': [43, 51],
              'pages': [{'trigger': 'action', 'commands': [{'script': shrine_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 633 (`pbs/trainers.txt: # Map 633 The Gutterfall`)!
    E.append(P6B._trainer_event(
        'Biker Rudge', [20, 12], 'trainer_BIKER', 'right',
        'BIKER', 'Rudge',
        'Biker Rudge: First time seeing Zenith\'s outfall turn the River Leach glowing blue? Don\'t ask questions — battle!',
        'Biker Rudge: The falls run blue. Nobody asks why. Don\'t you start.',
        field='CORROSIVE_MIRE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Cue Ball Knox', [53, 35], 'trainer_CUEBALL', 'left',
        'CUEBALL', 'Knox',
        'Cue Ball Knox: Ladder-town rules on the mid bridge: winner takes the lift, loser climbs the wet rungs!',
        'Cue Ball Knox: Ladder-town rules: loser climbs down. Long way down.',
        field='CORROSIVE_MIRE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Youngster Tad', [24, 58], 'trainer_YOUNGSTER', 'right',
        'YOUNGSTER', 'Tad',
        'Youngster Tad: Bet I can hold my breath from the top ladder all the way to Mirefen — right after we battle!',
        'Youngster Tad: I can hold my breath the whole ladder. Watch. ...Later.',
        field='CORROSIVE_MIRE', sight=4,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Gutterfall North Rim Sign', [41, 4],
                       'THE GUTTERFALL — Crownland Escarpment Drop into NADIR. ↑ Wormwood Lea (634) · ↓ Ladder-Town & Mirefen Lift (220).'))
    E.append(P6A._sign('Gutterfall Lift Notice', [36, 87],
                       'GUTTERFALL LIFT CAGE → MIREFEN (220). "Down\'s a copper. Up\'s a silver. Stand clear of the counterweight!"'))
    E.append(P6A._item_ball([59, 10], 'POISONBARB', 'Item 633 PoisonBarb'))
    E.append(P6A._item_ball([55, 62], 'DUSKBALL', 'Item 633 DuskBall'))
    E.append(P6A._item_ball([11, 77], 'HYPERPOTION', 'Item 633 HyperPotion'))
    E.append(P6A._hidden_item([58, 77], 'BALMMUSHROOM', 'Hidden 633 BalmMushroom'))

    P6A._seal_cells(Lr, TID_LOCKS, [(43, 51), (44, 51), (41, 4), (36, 87)])
    PG.guard(Lr, TID_LOCKS, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LOCKS, E, start=(40, 90), label='633 The Gutterfall',
        check_rubric=True, outdoor=True,
        must_be_clear=[(40, 90), (40, 93), (37, 0), (37, 2), (43, 52)],
    )

    spec = {
        'id': 633,
        'name': 'The Gutterfall',
        'parent': 220,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Nadir', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CORROSIVE_MIRE',
        'tone': [-12, -4, 10, 12],
        'fog': {'name': 'prismfall_gutterfall_pipes', 'opacity': 34, 'blend': 0, 'zoom': 100, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_633,
            'BattleBack': 'cave1',
        },
        'biome': 'marsh',
        'rubric': True,
        'tileset': TID_LOCKS,
        'events': E,
    }
    P6A._write_spec(633, Lr, spec, '633_the_gutterfall.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_nadir_charwell.py (Batch 6F): 633 The Gutterfall (74x96, TS 58, live <-> 634 & 220 (40,90)).\n')
    return Lr


# =================================================================================================
# 4. MAP 634 — WORMWOOD LEA (76x54, TS 53 PF Rejuv Wild, Outdoor Bitter-Herb River Meadows, :MEADOW)
#    CRITICAL:
#      - 661_the_ironway.yaml West Exit warps to 634 (58, 20, 'left') -> SPOTLESS!
# =================================================================================================
def build_634():
    """Wormwood Lea: Bitter-herb Elowen water-meadows along the still-clean River Leach!
    Features sunken reed pools, dense willow/oak groves, timber causeways, steaming copper wormwood
    stills, the Ironway Ford (`(58, 20)` spotless arrival from `661 The Ironway`), Secret Warm Blue
    Outfall Pipe (`S798`), and ALL 4 verified PBS trainers (incl. double battle `TWINS Tilly & Milly`)!"""
    W, H = 76, 54
    rng = random.Random(63401)
    kdict = {1: 'sh5_f6', 2: 'sh5_f6', 3: 'rw5_f6', 'default': 'sh5_f6'}
    m = K.RMap(W, H, TID_WILD, seed=63401, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 2-Tier River-Meadow Strips & Sunken Reed Pools (5-Row Mossy Banks!) ---
    # Tier 1 (`ht=1`, broad water-meadow valley & River Leach channels):
    #   North exit `630 Charwell` `(36..40, 0)`, South exit `633 Gutterfall` `(36..40, 53)`,
    #   East Ironway Ford `(75, 18..22)` with `(58, 20)` right on the clean Ironway Ford timber causeway!
    # Tier 2 (`ht=2`, NW Wormwood Still-House Terrace & SE Herbalist Bluff)
    m.ht[:] = 1
    m.ht[4:22, 6:28] = 2                 # NW Wormwood Still-House Terrace (`ylip=21` -> stair lands `y=26`!)
    m.ht[18:22, 6:12] = 1                # Organic curved setback
    m.ht[31:45, 53:70] = 2               # SE Bitter-Herb Overlook Bluff (`ylip=44` -> stair lands `y=49`!)
    m.ht[41:45, 64:70] = 1

    # 2 Grand 5-Row Mossy Stone Staircases
    m.stairs(16, 21, w=4, n=5, c='g')    # NW Still-House Terrace Stair!
    m.stairs(57, 44, w=4, n=5, c='g')    # SE Bitter-Herb Overlook Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Meandering Clean River Leach & Sunken Reed Pools (`RJ Still water`)!
    water_mask = np.zeros((H, W), dtype=bool)
    # Main North-South River Leach running east of the central highway (`x=45..52`)
    water_mask[4:17, 44:52] = True
    water_mask[15:30, 46:54] = True      # Crossed by the Ironway Ford Timber Bridge (`y=18..22`, `(58,20)` spotless!)
    water_mask[28:42, 42:50] = True
    water_mask[40:51, 44:52] = True
    # Sunken West Reed-Marsh Pools (`x=10..24, y=31..39` and `x=16..27, y=45..51`)
    water_mask[31:39, 10:24] = True
    water_mask[31:33, 10:13] = False; water_mask[37:39, 21:24] = False
    water_mask[45:51, 17:28] = True
    water_mask[45:47, 17:19] = False; water_mask[49:51, 26:28] = False
    water_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0

    # Meadow Causeways, North-South Leach Road & East Ironway Ford Road (`(58, 20)` spotless!)
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:54, 36:41] = True        # Main N-S Leach Road (`630 Charwell` <-> `633 Gutterfall`)!
    road_mask[18:23, 36:76] = True       # East Ironway Ford Highway (`(58, 20)` right on the clean ford road!)
    road_mask[25:30, 15:39] = True       # NW Still-House Stair Approach
    road_mask[13:21, 13:25] = True       # NW Still-House Courtyard
    road_mask[40:45, 0:41] = True        # SW Pilgrim Bridge Road -> `880 Pilgrim Pass`!
    road_mask[48:52, 39:63] = True       # South Bank Trail to SE Overlook & Secret Warm Outfall Pipe!
    road_mask[35:44, 55:66] = True       # SE Overlook Clearing

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    dirt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if (56 <= x <= 74 and 18 <= y <= 22) else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = dirt_t if x < 30 else grv_t
            elif y >= 42 and x >= 40:
                m.L[0, y, x] = dark_t

    # Timber Causeways spanning the River Leach (Ironway Ford + South Outfall Footbridge + SW Reed Bridge!)
    bridges = [
        P6A._paint_bridge_h(m, 45, 55, 18, 22, style='fw'),   # The Famous Ironway Ford Timber Bridge!
        P6A._paint_bridge_h(m, 43, 53, 48, 50, style='fw'),   # South River Leach Footbridge!
        P6A._paint_bridge_h(m, 16, 29, 41, 43, style='fw'),   # SW Pilgrim Causeway!
    ]

    # --- 2. Copper Wormwood Stills, Willow/Oak Groves & Pilgrim Shrine ---
    bldgs = []
    # NW Still-House (`sh_cot` 8x7 at (11, 6)) + Twin Copper Wormwood Boilers (`cv_pump`)
    P6A._stamp_into(m, W, H, 'sh_cot', 11, 6, solid=True, top_rows=2, record_bldg=bldgs)
    # East Ironway Ford Truce Toll-Hut (`gl_shed` 4x6 at (64, 12))
    P6A._stamp_into(m, W, H, 'gl_shed', 64, 12, solid=True, top_rows=2, record_bldg=bldgs)

    for nm, px, py in (
        ('cv_pump', 21, 9), ('cv_pump', 24, 9),          # Steaming Copper Wormwood Stills!
        ('hb_barrels', 21, 13), ('hb_crates4', 24, 13),
        ('pf_shrine', 7, 38),                            # First Pilgrim Shrine at the South-West Bridge!
        ('cv_pump', 52, 46),                             # Secret Warm Blue Outfall Pipe (`S798`)!
        ('pf_signpost', 34, 4),                          # North Charwell Sign
        ('pf_signpost', 34, 49),                         # South Gutterfall Sign
        ('pf_signpost', 61, 17),                         # Ironway Ford Sign
        ('pf_signpost', 9, 44),                          # SW Pilgrim Pass Sign
        ('pf_lantern', 44, 17), ('pf_lantern', 56, 17),
        ('fw_reeds0', 25, 34), ('fw_reeds1', 26, 36), ('nt_reed0', 43, 25), ('nt_reed1', 54, 26),
        ('fw_reeds0', 41, 35), ('fw_reeds1', 42, 37), ('nt_reed0', 29, 47), ('nt_reed1', 30, 48),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if STAMPS[nm]['h'] >= 2 else None)

    # Dense 3-4 Row Willow & Oak Groves framing Wormwood Lea!
    canopy_mask = np.ones((H, W), dtype=bool)
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    for x0, y0, x1, y1 in (
        (10, 6, 27, 21),     # NW Still-House terrace
        (8, 25, 25, 30),     # West bank clearing -> Antidote (11, 27)!
        (28, 3, 44, 51),     # Central meadow strips
        (55, 6, 71, 29),     # NE meadow clearing -> NetBall (61, 8) & Ironway Ford!
        (55, 34, 67, 48),    # SE Herbalist Overlook
        (0, 38, 38, 46),     # SW Pilgrim Bridge road (portal x=0, y=40..44 clear!)
    ):
        canopy_mask[y0:y1, x0:x1] = False
    _fill_canopy(m, W, H, canopy_mask, rng, trees=('tr_oak', 'tr_oak2', 'nt_teal_a', 'nt_olive', 'nt_pine_a'))

    # Water-Safe River Leach Lily-Pads (`nt_lily`: pr1/0xf) & Shoal Stones (`cs_wrock0/1`: 0xf)
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1')]
    for y in range(5, 51, 2):
        for x in range(10, 54, 2):
            if water_mask[y, x] and m.cls[y, x] == 'w' and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                r = rng.random()
                if r < 0.24 and y - 1 >= 0 and m.L[2, y - 1, x] == 0:
                    P6A._stamp_into(m, W, H, 'nt_lily', x, y - 1, solid=True, top_rows=1)
                elif r < 0.44:
                    m.L[1, y, x] = rng.choice(w_rocks)

    # Lush Water-Meadow Wild Grass Strips (`K.SH_TALL`, tag=2)
    _paint_grass_patches(m, [
        (28, 5, 35, 17), (28, 28, 35, 39), (41, 4, 44, 17),
        (55, 6, 69, 11), (55, 24, 70, 30), (55, 34, 66, 40),
        (8, 25, 15, 30), (28, 44, 35, 51), (11, 16, 15, 20), (41, 24, 45, 39),
    ])

    lea_tex = [P1('gr_tuft0'), P1('gr_tuft1'), P1('gr_tuft2'), P1('nt_fern0'), P1('nt_fern1'), P1('nt_rocks_s0')]
    _dress_ground_natural(m, W, H, lea_tex, rng, road_mask, prob=0.94,
                          exclude_rects=[(35, 0, 41, 4), (35, 50, 41, 53), (56, 18, 60, 22), (71, 18, 75, 22)])
    open_mask = (~road_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1) & (m.L[1] == 0)
    open_mask[5:16, 10:27] = False   # keep Still-House courtyard clean!
    open_mask[11:21, 61:70] = False  # keep Ironway Ford toll-hut clean!
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('tr_oak', 'nt_teal_a', 'nt_olive', 'nt_pine_a', 'ck_boulder', 'nt_bush0', 'nt_bush1'),
                            count=145)

    # Guarantee exact `661` landing `(58, 20)` & North/South/East portals 100% spotless!
    for x, y in [(58, 20), (73, 20), (38, 2), (38, 51)]:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and not m.cliff[yy, xx]:
                    m.L[1, yy, xx] = 0
                    m.taken[yy, xx] = False

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Timber Ford Bridge Shadows ---
    avoid = [(58, 20), (38, 2), (38, 51), (15, 13), (66, 18)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    n_sealed = _seal_cutoff_rims(Lr, TID_WILD, (38, 2), rng)
    print(f'  [634 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]}, sealed_rim={n_sealed})')

    # --- 4. Events: Live Transfers (630, 633, 661!), Still-Keeper, Warm Pipe & ALL 4 PBS Trainers ---
    E = []
    # LIVE North Exit -> `630 Charwell (37, 53, 'up')`!
    P6A._warp_strip(E, 'North to Charwell', [(x, 0) for x in range(36, 41)], 630, 37, 53, 'up', se='Door exit')
    # LIVE South Exit -> `633 The Gutterfall (37, 2, 'down')`!
    P6A._warp_strip(E, 'South to The Gutterfall', [(x, 53) for x in range(36, 41)], 633, 37, 2, 'down', se='Door exit')
    # LIVE East Ironway Ford Exit -> built `661 The Ironway (2, 40, 'right')` (exact return from `(58, 20)`!)
    P6A._warp_strip(E, 'East to The Ironway', [(75, y) for y in range(18, 23)], 661, 2, 40, 'right', se='Door exit')
    # Guarded SW Bridge -> `880 The Pilgrim Pass`
    P6A._warp_strip(
        E, 'South-West to Pilgrim Pass', [(0, y) for y in range(40, 45)], 880, 108, 32, 'left', se='Door exit',
        blocked='Pilgrim Bridge Warden: The southern bridge toward the Pilgrim Pass is reserved for sovereign delegations until the Festival bell rings.',
    )

    # Canon Ch7 Wormwood Still-Keeper (`story/26_SCRIPT_CH7.md`, Free Tonic Heal!)
    E.append(P6A._medic_npc(
        'Wormwood Still-Keeper', [18, 14], 'NPC 14', 'down',
        'Still-Keeper: Mirefen\'s doctor buys half our wormwood. The other half goes in drinks that make you forget Mirefen. Same plant. That\'s medicine! Care for a restorative tonic for your Pokémon?',
        'Still-Keeper: Bitter going down, bright going out! Your team\'s ready for the Gutterfall.',
    ))
    E.append(P6A._npc('Ironway Ford Warden', [65, 19], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Ford Warden: East across the timber ford climbs onto the Ironway ore-rails toward Ashkaar. Keep clear of rolling ore-carts!',
    ]))
    E.append(P6A._follower('Meadow Deerling', [22, 16], 'DEERLING', 'right',
                           'Deerling nibbles pale silver-green wormwood leaves beside the steaming copper stills.'))

    # Secret Warm Blue Outfall Pipe (`S_WORMWOOD_PIPE` -> `BIGROOT` + `MIRACLESEED`!)
    pipe_rb = (
        f'if $game_switches[{S_WORMWOOD_PIPE}]\n'
        '  pbMessage(_INTL("The warm iron outfall pipe hums faintly in the bank, tinting the clean River Leach with its very first blue ribbon."))\n'
        'else\n'
        '  pbSEPlay("Mining ping", 65, 125) rescue nil\n'
        '  pbMessage(_INTL("Where the clear River Leach first turns faintly blue, a hidden iron pipe pokes out of the mossy bank — it\'s strangely warm to the touch."))\n'
        '  pbMessage(_INTL("Tangled around the warm pipe\'s moss-grown roots rest a Big Root and a Miracle Seed!"))\n'
        '  pbReceiveItem(:BIGROOT)\n'
        '  pbReceiveItem(:MIRACLESEED)\n'
        f'  $game_switches[{S_WORMWOOD_PIPE}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Warm Blue Outfall Pipe (Secret)', 'at': [52, 47],
              'pages': [{'trigger': 'action', 'commands': [{'script': pipe_rb}]}]})

    # ALL 4 VERIFIED PBS TRAINERS FOR MAP 634 (`pbs/trainers.txt: # Map 634 Wormwood Lea`)!
    E.append(P6B._trainer_event(
        'Aroma Lady Melisande', [36, 12], 'trainer_AROMALADY', 'right',
        'AROMALADY', 'Melisande',
        'Aroma Lady Melisande: Breathe deep — wild wormwood keeps the marsh leeches away, and sharpens my Grass-types!',
        'Aroma Lady Melisande: Wormwood\'s bitter. So is this, a little.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Bug Catcher Kit', [36, 33], 'trainer_BUGCATCHER', 'right',
        'BUGCATCHER', 'Kit',
        'Bug Catcher Kit: Hear that humming over the water-meadows? That\'s my Bug team warming up for a battle!',
        'Bug Catcher Kit: The water-meadows hum at dusk. That\'s mostly my team.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Fisherman Aylmer', [57, 22], 'trainer_FISHERMAN', 'up',
        'FISHERMAN', 'Aylmer',
        'Fisherman Aylmer: Right here\'s where the Ironway fords the Leach! Pay the angler\'s toll with a battle!',
        'Fisherman Aylmer: The Ironway fords here. So did you, right over me.',
        field='MEADOW', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Twins Tilly & Milly', [38, 43], 'trainer_TWINS', 'up',
        'TWINS', 'Tilly & Milly',
        'Tilly: Double battle in the bitters meadow! Milly: Double the wormwood, double the sting!',
        'Tilly: Bitters! Milly: She means she\'s bitter.',
        field='MEADOW', sight=4,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Wormwood Lea North Sign', [34, 5],
                       'WORMWOOD LEA — ↑ Charwell (630) · ↓ The Gutterfall (633, NADIR) · → The Ironway Ford (661). "Bitters, tonics, and Mirefen\'s medicine."'))
    E.append(P6A._sign('Wormwood Lea South Sign', [34, 50],
                       'SOUTH TO THE GUTTERFALL (633) — Steep escarpment drop into Nadir & Mirefen.'))
    E.append(P6A._sign('Ironway Ford Sign', [61, 18],
                       'THE IRONWAY FORD — → East across the Leach to 661 The Ironway (Ashkaar ore-rail pass).'))
    E.append(P6A._sign('Pilgrim Bridge Shrine', [7, 40],
                       'THE SOUTH BRIDGE SHRINE — First wayside shrine of the Pilgrim Pass. "Clean water before the mountain climb."'))
    E.append(P6A._sign('Pilgrim Bridge Sign', [9, 45],
                       'WEST TO THE PILGRIM PASS (880) — Crownland Sovereign Bridge.'))
    E.append(P6A._item_ball([60, 38], 'LEAFSTONE', 'Item 634 LeafStone'))
    E.append(P6A._item_ball([61, 8], 'NETBALL', 'Item 634 NetBall'))
    E.append(P6A._item_ball([11, 27], 'ANTIDOTE', 'Item 634 Antidote'))
    E.append(P6A._hidden_item([31, 47], 'TINYMUSHROOM', 'Hidden 634 TinyMushroom'))

    P6A._seal_cells(Lr, TID_WILD, [(52, 47), (53, 47), (34, 5), (34, 50), (61, 18), (7, 40), (8, 40), (9, 45)])
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(38, 2), label='634 Wormwood Lea',
        check_rubric=True, outdoor=True,
        must_be_clear=[(38, 0), (38, 2), (38, 51), (38, 53), (58, 20), (75, 20), (52, 48)],
    )

    spec = {
        'id': 634,
        'name': 'Wormwood Lea',
        'parent': 630,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [4, 8, -4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_634,
            'BattleBack': 'field',
        },
        'biome': 'meadow',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(634, Lr, spec, '634_wormwood_lea.yaml',
                    '# GENERATED by mapgen/layouts/batch6f_nadir_charwell.py (Batch 6F): 634 Wormwood Lea (76x54, TS 53, live <-> 630, 633, 661 (58,20)).\n')
    return Lr


def build_all():
    print('=== Building Batch 6F Part B: Charwell, PC, Gutterfall & Wormwood Lea (630, 631, 633, 634) ===')
    out = {}
    out[630] = build_630()
    out[631] = build_631()
    out[633] = build_633()
    out[634] = build_634()
    print('=== Part B COMPLETE (4/4 Nadir/Charwell maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
