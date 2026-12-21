#!/usr/bin/env python3
"""mapgen/layouts/pckit.py — Prismfall v2 Bespoke Regional Pokémon Center Architecture Kit (TS 34).

Constructs spacious, Rejuvenation V14 / BW2-scale Pokémon Centers on Tileset 34
("Prismfall Interior") with ZERO black viewport void on the 512x384 (16x12) camera,
ZERO fake mezzanine staircases, ZERO clashing yellow Poké Ball floor stickers,
ZERO white-blotch counter glitches, and ZERO awkwardly placed floating mini-marts.

Nine Distinct Bespoke Regional Floorplans & Silhouettes:
  1. 'nordic_lodge'     (25x18): Rimeholt — NW-offset mahogany desk, stepped NE chimney-breast
                                 hearth, communal oak dining/broth table, Nordic fringed rugs.
  2. 'frontier_cabin'   (21x16): Frostwick (NE-offset oak desk + west hearth cabin) & Brassfall
                                 (NW-offset mahogany desk + flush NE wall-backed real-coin pantry).
  3. 'coastal_pavilion' (25x18 / 21x16): Saltmere (airy marble sea-window promenade, Grand Piano,
                                 octagonal harbor fountain, giant tide-chart table) & Ebbmouth
                                 (NE-offset harbor oak desk, west angler hearth & Larch chart nook).
  4. 'conservatory'     (25x18): Verdance — sunlit 3-wide glasshouse walls, recessed emerald desk
                                 framed by hedges, west indoor lawn/tree grove, east lily-pad pond.
  5. 'desert_oasis'     (25x18 / 21x16): Duneholt (chamfered sandstone courtyard, octagonal limestone
                                 water cistern, Ossarian fossil displays) & Copperdune (NW-offset
                                 sandstone desk, east rail-relay freight & caravan lounge).
  6. 'volcanic_forge'   (25x18): Cindervault — crimson-obsidian masonry, recessed quarry-slate desk,
                                 glowing caldera furnace/cauldron hearth, ruby ore bins & lanterns.
  7. 'apothecary_marsh' (21x16): Mirefen — gothic stone-brick & lancet windows, NW-offset navy-silver
                                 desk, east herbalist potion-vial dispensary & SW wormwood tea stove.
  8. 'mining_guild'     (25x18): Ironreach (NW-offset mahogany guild desk, blueprint/pickaxe workshop,
                                 ore bins & lockers) & Cragholm (recessed stone apse, crystal-seam
                                 ore gallery, geologist display cases & lamp-runners' lantern hall).
  9. Grand Capitals     (25x18):
       - 'zenith_modern'   : Lumen City — blue-steel & glass atrium, recessed modern glass desk,
                             holographic Zenith News Wall, wall-backed Gale Post & digital bay,
                             WAKE (7,6) + 4 neighbors guaranteed 100% open.
       - 'skyport_lounge'  : Skyreach — panoramic sky-deck windows, royal rose-trimmed blue desk,
                             giant flight-chart table & world globe, west porter's tea stove.
       - 'antumbra_marble' : Lucent — chamfered white ashlar marble sanctuary, refined dark silver-
                             slate diamond rugs, deep navy-silver desk, hushed Athenaeum library &
                             west scholar reflection alcove (piano + Tribunal rest bench).

Public Entry Point:
    Lr, spec = build_grand_pc(
        map_id, name, theme='lucent', size='capital', layout='antumbra_marble',
        exit_to='LUC_PC', healing_spot=True, ...
    )
"""
import os
import re
import subprocess
import sys
import tempfile
from collections import deque

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import render as R
import passguard as PG
from interiorkit import TF

TID_INT = 34
VOID34 = 5437

# =============================================================================
# 1. Verified TS 34 Architectural Tiles (ALL 2x-zoom visually & flag-audited!)
# =============================================================================

# --- Translucent TS 34 Interior Cast Shadows (all pas=0x00, pri=0, tag=0, alpha=97) ---
SHAD_CORNER_DOT = 5708
SHAD_TOP_AO = 5709
SHAD_NW_L = 5710
SHAD_LEFT_SIDE = 5716
SHAD_SLIM_LEFT = 2379
SHAD_DIAG = (4947, 4948, 4949)

# --- 9-Slice Floors (ALL verified pas=0x00, pri=0) ---
FLOOR_GLASS = 501              # Luminous emerald-diamond conservatory glass tile
SUNLIT_LAWN = (7872, 7873, 7880, 7881)

CREAM_STONE = [
    [5920, 5921, 5922],
    [5928, 5929, 5930],
    [5936, 5937, 5938],
]
BLUE_STONE = [
    [5768, 5769, 5770],
    [5776, 5777, 5778],
    [5784, 5785, 5786],
]
CLEAN_WHITE_MARBLE = [
    [1107, 1108, 1109],
    [1115, 1116, 1117],
    [1123, 1124, 1125],
]
ALPINE_SLATE = [
    [1152, 1153, 1154],
    [1160, 1161, 1162],
    [1168, 1169, 1170],
]
DARK_CHARCOAL_STONE = [
    [963, 964, 965],
    [971, 972, 973],
    [979, 980, 981],
]
HOTEL_MARBLE = [               # Refined monochrome silver-slate diamond carpet/tile
    [7752, 7753, 7754],
    [7760, 7761, 7762],
    [7768, 7769, 7770],
]
SILVER_DIAMOND_CARPET = HOTEL_MARBLE
SAGE_MARBLE = [
    [1104, 1105, 1106],
    [1112, 1113, 1114],
    [1120, 1121, 1122],
]
STONE_DIAMOND_FLOOR = [        # Cohesive Gen 4/5 beveled stone diamond-grid floor (true 9-slice!)
    [616, 617, 618],
    [624, 625, 626],
    [632, 633, 634],
]
SANDSTONE_TRAVERTINE = STONE_DIAMOND_FLOOR   # Safe cohesive alias (retires broken 1048..1066 color swatches!)
WARM_TRAVERTINE_TILE = 508                   # Crisp Gen 4/5 warm sandstone checkered limestone
WARM_ASHLAR_TILE = 512                       # Crisp Gen 4/5 warm carved sandstone ashlar stone
WARM_PARQUET_TILE = 513                      # Crisp Gen 4/5 warm woven desert cedar parquet
STEEL_SLATE_FLOOR = [
    [640, 641, 642],
    [648, 649, 650],
    [656, 657, 658],
]
PEARL_GLASS_FLOOR = [
    [664, 665, 666],
    [672, 673, 674],
    [680, 681, 682],
]

# --- Harmonized Gen 4/5 Woven Rugs (ALL verified pas=0x00, pri=0; ZERO Gen-3 yellow borders/stickers!) ---
HOTEL_CRIMSON_RUG = [
    [7172, 7173, 7174],
    [7180, 7181, 7182],
    [7188, 7189, 7190],
]
BLUE_MARITIME_RUG = [
    [7496, 7497, 7498],
    [7504, 7505, 7506],
    [7512, 7513, 7514],
]
SHER_RUG = [
    [5411, 5412, 5413],
    [5419, 5420, 5421],
    [5427, 5428, 5429],
]
BROWN_WOVEN_RUG = [
    [8620, 8621, 8622],
    [8628, 8629, 8630],
    [8636, 8637, 8638],
]
TERRACOTTA_CARAVAN_RUG = [     # Rich Gen 4/5 desert rust-terracotta & crimson striped caravan carpet
    [3522, 3523, 3524],
    [3530, 3531, 3532],
    [3538, 3539, 3540],
]
EMERALD_MOSS_RUG = [           # Rich Gen 4/5 botanical emerald-moss & cedar conservatory carpet
    [789, 790, 791],
    [797, 798, 799],
    [805, 806, 807],
]
CREAM_MEDALLION_RUG = SILVER_DIAMOND_CARPET  # Safe alias retiring Gen-3 yellow-border 960..978
NORDIC_RUG_4 = [
    [1008, 1009, 1010],
    [1016, 1017, 1018],
    [1024, 1025, 1026],
    [1032, 1033, 1034],
]

# --- Spotless 2x-Zoom-Verified 0x8f Counter Families (with flush y=2 wall-join top caps!) ---
# NOTE: 5849, 5858, 5961, 5970, 7241, 7532 are BANNED (white clipboard/notch glitches!).
COUNTERS = {
    'blue': {                  # Spotless sky-blue counter with blue hydrangea corners & flush y=2 caps
        'top_l': 5832, 'top_r': 5835,
        'side_l': 5836, 'side_r': 5836,
        'ret_l': 5840, 'ret_r': 5843,
        'sw': 5848, 'mid': 5850, 'center': 5850, 'se': 5851,
        'style': 'u_desk',
    },
    'wood': {                  # Spotless warm honey-oak counter with mint potted corners & flush y=2 caps
        'top_l': 5944, 'top_r': 5947,
        'side_l': 5948, 'side_r': 5948,
        'ret_l': 5952, 'ret_r': 5955,
        'sw': 5960, 'mid': 5962, 'center': 5962, 'se': 5963,
        'style': 'u_desk',
    },
    'mahogany': {              # Spotless rich walnut-mahogany lodge/guild desk with mirror rails & flush y=2 caps
        'top_l': 3483, 'top_r': 3487,
        'side_l': 3476, 'side_r': 3478,
        'ret_l': 3491, 'ret_r': 3495,
        'sw': 3499, 'mid': 3500, 'center': 3500, 'se': 3503,
        'style': 'u_desk',
    },
    'sandstone': {             # Spotless carved desert travertine-sandstone counter with flush y=2 caps
        'top_l': 3832, 'top_r': 3833,
        'side_l': 3840, 'side_r': 3841,
        'ret_l': 3848, 'ret_r': 3849,
        'sw': 3824, 'mid': 3825, 'center': 3825, 'se': 3826,
        'style': 'u_desk',
    },
    'navy': {                  # Spotless Antumbra deep-indigo & silver marble counter with flush y=2 caps
        'top_l': 7515, 'top_r': 7518,
        'side_l': 7523, 'side_r': 7526,
        'ret_l': 7523, 'ret_r': 7526,
        'sw': 7531, 'mid': 7533, 'center': 7533, 'se': 7534,
        'style': 'u_desk',
    },
    'royal_rose': {            # Spotless royal sapphire-blue counter with crimson rose corners & flush y=2 caps
        'top_l': 5832, 'top_r': 5835,
        'side_l': 5836, 'side_r': 5836,
        'ret_l': 7232, 'ret_r': 7235,
        'sw': 7240, 'mid': 7242, 'center': 7242, 'se': 7243,
        'style': 'u_desk',
    },
    'hotel_blue': {            # Alias to royal_rose for backward compatibility
        'top_l': 5832, 'top_r': 5835,
        'side_l': 5836, 'side_r': 5836,
        'ret_l': 7232, 'ret_r': 7235,
        'sw': 7240, 'mid': 7242, 'center': 7242, 'se': 7243,
        'style': 'u_desk',
    },
    'emerald_recessed': {      # Spotless botanical emerald-and-gold conservatory bar framed by warm mahogany side rails (ZERO plant barricades!)
        'top_l': 3483, 'top_r': 3487,
        'side_l': 3476, 'side_r': 3478,
        'sw': 4309, 'mid': 4310, 'center': 4310, 'se': 4311,
        'style': 'recessed',
    },
    'slate_recessed': {        # Spotless carved quarry/volcanic stone bar with flush y=2 stone ledge caps
        'top_l': 5221, 'top_r': 5222,
        'side_l': 5229, 'side_r': 5230,
        'sw': 5224, 'mid': 5225, 'center': 5225, 'se': 5226,
        'style': 'recessed',
    },
    'modern_glass': {          # Spotless Lumen Zenith glass-front architectural bar with flush y=2 steel rail caps
        'top_l': 5832, 'top_r': 5835,
        'side_l': 5836, 'side_r': 5836,
        'sw': 2992, 'mid': 2993, 'center': 2994, 'se': 2995,
        'style': 'recessed',
    },
}

# --- Multi-Tile Fixtures (ALL 2x-zoom visually & flag-verified!) ---
HEAL_POD_3ROW = [
    [6027, 6028],   # z=2 (pri=5 dome cap)
    [6035, 6036],   # z=1 (0x0f chamber)
    [6043, 6044],   # z=1 (0x0f base)
]
PC_TERMINAL = (5847, 5855)               # (top L2 0x0f, base L1 0x8f)
GEO_MAP = [[4730, 4731], [4738, 4739]]   # 2x2 wall-mounted Regional Town Map
WALL_MONITOR_TV = [[2704, 2705], [2712, 2713]]
HOLO_WALL = [[6716, 6717, 6718], [6724, 6725, 6726]]     # 3x2 glowing Zenith cyan holo screen
DIGI_CONSOLE = [[6880, 6881, 6882, 6883, 6884], [6888, 6889, 6890, 6891, 6892]]
WIDESCREEN_TV = [[3603, 3604, 3605], [3611, 3612, 3613]]
BULLETIN_BOARD = [[5795, 5796, 5797], [5803, 5804, 5805]]

# Wall Windows, Banners, Pilasters, Art & Clocks (all 0x0f solid on wall rows y=1..2)
ARCH_WIN_BLUE = [[2086, 2087], [2094, 2095]]
MODERN_WIN_2X2 = [[2057, 2058], [2065, 2066]]
SEA_DRAPE_WIN = [[2041, 2042], [2049, 2050]]
SEA_CURT_WIN = [[2044, 2045], [2052, 2053]]
CABIN_WIN = [[5544], [5552]]
GLASS_WIN_L = [[4216, 4217, 4218], [4224, 4225, 4226]]
GLASS_WIN_R = [[4219, 4220, 4221], [4227, 4228, 4229]]
HOTEL_RED_WIN = [[7124, 7125], [7132, 7133]]
GOTHIC_WINDOW = HOTEL_RED_WIN                      # Crisp alpha-clean symmetric crimson-draped gothic window!
GOTHIC_LANCET_WIN = GOTHIC_WINDOW                  # Safe alias retiring broken 8242/8250 portrait edge!
SHER_ARCH_WIN = [[5544], [5552]]
BANNER_GOLD_L = [[5196], [5204]]                   # Identical arched-top hanging gold banners (5198 BANNED!)
BANNER_GOLD_R = [[5196], [5204]]
PILASTER_STONE_L = [[5195], [5203]]                # Identical arched-top hanging stone banners (5197 BANNED!)
PILASTER_STONE_R = [[5195], [5203]]
PILASTER_TIMBER = [[5548], [5556]]
TAPESTRY_GOLD = [[5531, 5532], [5539, 5540]]
HOTEL_PORTRAIT = [[7356, 7357], [7364, 7365]]
GOTHIC_PORTRAIT = HOTEL_PORTRAIT                   # Crisp intact 2x2 gothic framed portrait (retires clipped 8225..8234!)
SHOJI_BLOSSOM = [[8547, 8548, 8549], [8555, 8556, 8557]]
WALL_PAINTING_LAND = [[3369, 3370], [3377, 3378]]
WALL_PAINTING_WARM = [[3373, 3374], [3381, 3382]]
WALL_PAINTING_SEA = [[3398, 3399], [3406, 3407]]
APOTH_BLACKBOARD = [[3268, 3269, 3270]]
WALL_CLOCK_GOLD = 2028
WALL_CLOCK_DARK = 2029

# Lounge, Library, Apothecary, Botanical, Coastal, Mining & Zenith Furniture
SOFA_GREY = [[6024, 6025, 6026], [6032, 6033, 6034]]
SOFA_BLK = [[5581, 5582, 5583], [5589, 5590, 5591]]
WOOD_BENCH = [[7875, 7876, 7877], [7883, 7884, 7885]]
SHER_BOOKCASE = [[5358, 5359], [5366, 5367], [5374, 5375]]      # Fixed exact Sheridan bookcase rows!
MAHOGANY_BOOKCASE = [[4650, 4651, 4652], [4658, 4659, 4660], [4666, 4667, 4668]]
BOOKCASE_LOW = [[4661, 4662, 4663], [4669, 4670, 4671]]
APOTH_HUTCH = [[2396, 2397, 2398], [2404, 2405, 2406], [2412, 2413, 2414]]
TIMBER_SIDEBOARD = [[2328, 2329, 2330], [2336, 2337, 2338], [2344, 2345, 2346]]
MODERN_CREDENZA = [[2380, 2381, 2382], [2388, 2389, 2390]]
MODERN_VENDING = [[2342, 2343], [2350, 2351]]
PANTRY_SHELF_A = [[4056, 4057], [4064, 4065]]
PANTRY_BOTTLES = [[4058, 4059], [4066, 4067]]
MART_SHELF_A = [[2748, 2749], [2756, 2757], [2764, 2765]]        # Retained ONLY for Cragholm Mart 362!
MART_SHELF_B = [[2750, 2751], [2758, 2759], [2766, 2767]]        # Retained ONLY for Cragholm Mart 362!
GRANDFATHER_CLOCK = [[3632, 3633], [3640, 3641], [3648, 3649]]   # Full intact 2x3 grandfather clock!
VENDING_MACHINE = [[5116], [5124]]
FLOWER_CART = [[5446, 5447], [5454, 5455]]
BONSAI = [[8571, 8572], [8579, 8580]]
HOTEL_FLOWER_STAND = [[7375], [7383], [7391]]
COFFEE_TABLE = [[3466, 3467], [3474, 3475]]
TAVERN_TABLE = [[4440, 4441, 4442], [4448, 4449, 4450], [4456, 4457, 4458]]
CHART_TABLE = [[6993, 6994, 6995], [7001, 7002, 7003]]
GRAND_PIANO = [[7344, 7345, 7346], [7352, 7353, 7354], [7360, 7361, 7362]]
ANTIQUE_PIANO = [[8056, 8057, 8058], [8064, 8065, 8066], [8072, 8073, 8074]]
FOUNTAIN_3X3 = [[8139, 8140, 8141], [8147, 8148, 8149], [8155, 8156, 8157]]
LILY_POND_4X3 = [[6224, 6225, 6226, 6227], [6232, 6233, 6234, 6235], [6240, 6241, 6242, 6243]]
FLOWERBED_4X2 = [[6304, 6305, 6306, 6307], [6312, 6313, 6314, 6315]]
FLOWERBED_2X2 = [[6304, 6307], [6312, 6315]]
INDOOR_TREE_3X3 = [[7896, 7897, 7898], [7904, 7905, 7906], [7912, 7913, 7914]]
FOSSIL_CASE_A = [[3240, 3241], [3248, 3249]]
FOSSIL_CASE_B = [[3242, 3243], [3250, 3251]]
FOSSIL_RAPTOR = [[3153, 3154], [3161, 3162]]
FOSSIL_PLESIO = [[3156, 3157], [3164, 3165]]
ORE_GOLD = [[4170, 4171], [4178, 4179]]
ORE_RUBY = [[4172, 4173], [4180, 4181]]
ORE_QUARTZ = [[4194, 4195], [4202, 4203]]
ORE_SAPPHIRE = [[4196, 4197], [4204, 4205]]
WOOD_CRATES = [[4168, 4169], [4176, 4177]]
MINING_WORKBENCH = [[4865, 4866, 4867, 4868], [4873, 4874, 4875, 4876]]
ASSAY_WORKBENCH = [[4082, 4083, 4084], [4090, 4091, 4092]]
SCHOLAR_DESK_A = [[7384, 7385], [7392, 7393]]
SCHOLAR_DESK_B = [[7386, 7387], [7394, 7395]]
LOCKERS_3 = [[3352, 3353, 3354], [3360, 3361, 3362]]
LIFE_RING = [[4118, 4119], [4126, 4127]]

# 1x2 Plants, Lamps, Stove, Planters, Globes, Busts: (top_L2, base_L1)
# NOTE: 8264/8272 & 8265/8273 (blown-out white-orange glowing vases) are BANNED & PURGED!
PLANTS = {
    'parlor': (5415, 5423),
    'fern': (5431, 5439),
    'ficus': (7126, 7134),
    'palm': (7874, 7882),
    'modern_a': (6677, 6685),
    'modern_b': (6678, 6686),
    'terra_ficus': (4299, 4307),
}
TERRA_FICUS = (4299, 4307)               # Crisp terracotta-potted conservatory/oasis ficus (00p2, 0fp0)
STOVE_KETTLE = (2470, 2478)
FURNACE_HEARTH = (2464, 2472)
BRASS_LAMP = (2247, 2255)
CRIMSON_LAMP = (2244, 2252)              # Ornate silver floor lamp with crimson/ruby glow (00p1, 0fp0)
SILVER_CHALICE_LAMP = (2245, 2253)       # Classical silver-stone pedestal chalice lamp (00p1, 0fp0)
GOTHIC_LANTERN = (7946, 7954)
COAT_STAND = (2271, 2279)
FISHING_RODS = (4060, 4068)
WORLD_GLOBE = (3151, 3159)
MARBLE_BUST = (3376, 3384)
WOOD_BARREL = (4822, 4830)
BLUE_BARREL = (4823, 4831)

# =============================================================================
# 2. Regional Architectural Theme Definitions (100% Solid Audited Walls!)
# =============================================================================
THEMES = {
    'lucent': {
        'label': 'Antumbra Marble & Athenaeum',
        'wall_kind': 'tectonic',
        'wall_base': 1864,          # Luminous white ashlar marble with gold dado
        'floor_center': CLEAN_WHITE_MARBLE,
        'floor_wings': BLUE_STONE,
        'floor_vestibule': CLEAN_WHITE_MARBLE,
        'runner_rug': SILVER_DIAMOND_CARPET,
        'lounge_rug': SILVER_DIAMOND_CARPET,
        'counter': 'navy',
        'window': ARCH_WIN_BLUE,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': HOTEL_PORTRAIT,
        'sofa': SOFA_GREY,
        'hearth': SILVER_CHALICE_LAMP,
        'lamp': BRASS_LAMP,
        'plant': 'ficus',
        'foyer_stool': 3391,
        'tone': [4, 4, 12, 0],
        'default_npcs': [
            ('Athenaeum Novice', 'trainer_PSYCHIC_F', 'right', [
                "Athenaeum Novice: Lucent's Grand Center sits beneath high marble clerestories so scholars can rest between debates.",
            ]),
            ('Accord Coachman', 'NPC 20', 'left', [
                "Coachman: Nothing beats a quiet reflection alcove after hauling mail up from the Crown Road.",
            ]),
            ('Archive Clerk', 'NPC 14', 'up', [
                "Archive Clerk: Every manuscript in our east gallery is open to visiting trainers.",
            ]),
        ],
    },
    'saltmere': {
        'label': 'Coastal Maritime Pavilion',
        'wall_kind': 'tectonic',
        'wall_base': 1768,          # Crisp coastal cream & sky-blue trim wall
        'floor_center': CLEAN_WHITE_MARBLE,
        'floor_wings': BLUE_STONE,
        'floor_vestibule': CLEAN_WHITE_MARBLE,
        'runner_rug': BLUE_MARITIME_RUG,
        'lounge_rug': BLUE_MARITIME_RUG,
        'counter': 'blue',
        'window': SEA_DRAPE_WIN,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_SEA,
        'sofa': SOFA_GREY,
        'hearth': SILVER_CHALICE_LAMP,
        'lamp': BRASS_LAMP,
        'plant': 'palm',
        'foyer_stool': 3391,
        'tone': [6, 4, 6, 0],
        'default_npcs': [],
    },
    'ebbmouth': {
        'label': 'Tidelock Harbor-House',
        'wall_kind': 'tectonic',
        'wall_base': 1472,          # Pale blue-grey paneled harbor wall
        'floor_center': 'oak',
        'floor_wings': BLUE_STONE,
        'floor_vestibule': BLUE_STONE,
        'runner_rug': BLUE_MARITIME_RUG,
        'lounge_rug': BLUE_MARITIME_RUG,
        'counter': 'wood',
        'window': SEA_CURT_WIN,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_SEA,
        'sofa': WOOD_BENCH,
        'hearth': STOVE_KETTLE,
        'lamp': BRASS_LAMP,
        'plant': 'parlor',
        'foyer_stool': 4077,
        'tone': [4, 2, -2, 0],
        'default_npcs': [],
    },
    'zenith': {
        'label': 'Modern Zenith Glass Atrium',
        'wall_kind': 'tectonic',
        'wall_base': 1472,          # Crisp blue-steel modern paneled wall
        'floor_center': PEARL_GLASS_FLOOR,
        'floor_wings': STEEL_SLATE_FLOOR,
        'floor_vestibule': PEARL_GLASS_FLOOR,
        'runner_rug': SILVER_DIAMOND_CARPET,
        'lounge_rug': SILVER_DIAMOND_CARPET,
        'counter': 'modern_glass',
        'window': GLASS_WIN_L,
        'banner_l': PILASTER_STONE_L,
        'banner_r': PILASTER_STONE_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_DARK,
        'wall_art': HOTEL_PORTRAIT,
        'sofa': SOFA_GREY,
        'hearth': SILVER_CHALICE_LAMP,
        'lamp': BRASS_LAMP,
        'plant': 'modern_a',
        'foyer_stool': 3391,
        'tone': [2, 4, 8, 0],
        'default_npcs': [],
    },
    'skyreach': {
        'label': 'High-Altitude Sky-Port Lounge',
        'wall_kind': 'tectonic',
        'wall_base': 1800,          # Classical cream & gold sky-panel wall
        'floor_center': PEARL_GLASS_FLOOR,
        'floor_wings': BLUE_STONE,
        'floor_vestibule': CLEAN_WHITE_MARBLE,
        'runner_rug': BLUE_MARITIME_RUG,
        'lounge_rug': BLUE_MARITIME_RUG,
        'counter': 'royal_rose',
        'window': ARCH_WIN_BLUE,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': SOFA_GREY,
        'hearth': STOVE_KETTLE,
        'lamp': BRASS_LAMP,
        'plant': 'ficus',
        'foyer_stool': 3391,
        'tone': [2, 2, 10, 0],
        'default_npcs': [],
    },
    'rimeholt': {
        'label': 'Nordic Cedar Timber Lodge',
        'wall_kind': 'sheridan',
        'wall_base': 5533,          # Warm Sheridan cedar wainscoting
        'floor_center': 'oak',
        'floor_wings': 'oak',
        'floor_vestibule': STONE_DIAMOND_FLOOR,
        'runner_rug': SHER_RUG,
        'lounge_rug': 'nordic',
        'counter': 'mahogany',
        'window': ARCH_WIN_BLUE,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': SOFA_GREY,
        'hearth': STOVE_KETTLE,
        'lamp': BRASS_LAMP,
        'plant': 'parlor',
        'foyer_stool': 4077,
        'tone': [12, 4, -10, 0],
        'default_npcs': [],
    },
    'frontier': {
        'label': 'Frontier Timber-Log Cabin',
        'wall_kind': 'tectonic',
        'wall_base': 1440,          # Deep warm rustic timber-log cabin wall
        'floor_center': 'oak',
        'floor_wings': 'oak',
        'floor_vestibule': STONE_DIAMOND_FLOOR,
        'runner_rug': SHER_RUG,
        'lounge_rug': 'nordic',
        'counter': 'wood',
        'window': CABIN_WIN,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': WOOD_BENCH,
        'hearth': STOVE_KETTLE,
        'lamp': BRASS_LAMP,
        'plant': 'parlor',
        'foyer_stool': 4077,
        'tone': [10, 4, -8, 0],
        'default_npcs': [],
    },
    'duneholt': {
        'label': 'Sandstone Oasis Caravanserai',
        'wall_kind': 'tectonic',
        'wall_base': 1896,          # Carved golden-ochre sandstone
        'floor_center': CLEAN_WHITE_MARBLE,
        'floor_wings': WARM_ASHLAR_TILE,
        'floor_vestibule': CLEAN_WHITE_MARBLE,
        'runner_rug': TERRACOTTA_CARAVAN_RUG,
        'lounge_rug': BROWN_WOVEN_RUG,
        'counter': 'sandstone',
        'window': ARCH_WIN_BLUE,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_WARM,
        'sofa': WOOD_BENCH,
        'hearth': TERRA_FICUS,
        'lamp': BRASS_LAMP,
        'plant': 'palm',
        'foyer_stool': 3391,
        'tone': [12, 6, -8, 0],
        'default_npcs': [],
    },
    'cindervault': {
        'label': 'Volcanic Forge Masonry Hall',
        'wall_kind': 'tectonic',
        'wall_base': 1832,          # Rich crimson & obsidian volcanic masonry
        'floor_center': STONE_DIAMOND_FLOOR,
        'floor_wings': DARK_CHARCOAL_STONE,
        'floor_vestibule': DARK_CHARCOAL_STONE,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': 'nordic',
        'counter': 'slate_recessed',
        'window': HOTEL_RED_WIN,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': HOTEL_PORTRAIT,
        'sofa': SOFA_BLK,
        'hearth': STOVE_KETTLE,
        'lamp': GOTHIC_LANTERN,
        'plant': 'fern',
        'foyer_stool': 4077,
        'tone': [12, 4, -8, 0],
        'default_npcs': [],
    },
    'cogsworth': {
        'label': 'Mining Guild Red-Brick Hall',
        'wall_kind': 'tectonic',
        'wall_base': 1408,          # Industrial red-brick masonry & iron cornice
        'floor_center': ALPINE_SLATE,
        'floor_wings': 'oak',
        'floor_vestibule': ALPINE_SLATE,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': SHER_RUG,
        'counter': 'mahogany',
        'window': HOTEL_RED_WIN,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': HOTEL_PORTRAIT,
        'sofa': SOFA_BLK,
        'hearth': STOVE_KETTLE,
        'lamp': BRASS_LAMP,
        'plant': 'parlor',
        'foyer_stool': 4077,
        'tone': [4, 2, -2, 4],
        'default_npcs': [],
    },
    'underveil': {
        'label': 'Apothecary Gothic Marsh Infirmary',
        'wall_kind': 'tectonic',
        'wall_base': 1192,          # Dark slate gothic stone-brick masonry
        'floor_center': ALPINE_SLATE,
        'floor_wings': DARK_CHARCOAL_STONE,
        'floor_vestibule': DARK_CHARCOAL_STONE,
        'runner_rug': SHER_RUG,
        'lounge_rug': BROWN_WOVEN_RUG,
        'counter': 'navy',
        'window': GOTHIC_LANCET_WIN,
        'banner_l': PILASTER_STONE_L,
        'banner_r': PILASTER_STONE_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_DARK,
        'wall_art': GOTHIC_PORTRAIT,
        'sofa': SOFA_BLK,
        'hearth': STOVE_KETTLE,
        'lamp': GOTHIC_LANTERN,
        'plant': 'fern',
        'foyer_stool': 4077,
        'tone': [-10, -8, 4, 2],
        'default_npcs': [],
    },
    'gravenmoor': {
        'label': 'Gothic Candlelit Sanctuary',
        'wall_kind': 'tectonic',
        'wall_base': 1192,          # Dark gothic slate-granite stone-brick masonry
        'floor_center': ALPINE_SLATE,
        'floor_wings': DARK_CHARCOAL_STONE,
        'floor_vestibule': DARK_CHARCOAL_STONE,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': SILVER_DIAMOND_CARPET,
        'counter': 'navy',
        'window': GOTHIC_LANCET_WIN,
        'banner_l': PILASTER_STONE_L,
        'banner_r': PILASTER_STONE_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_DARK,
        'wall_art': GOTHIC_PORTRAIT,
        'sofa': SOFA_BLK,
        'hearth': STOVE_KETTLE,
        'lamp': GOTHIC_LANTERN,
        'plant': 'fern',
        'foyer_stool': 4077,
        'tone': [-10, -12, 8, 12],
        'default_npcs': [],
    },
    'verdance': {
        'label': 'Botanical Glasshouse Conservatory',
        'wall_kind': 'tectonic',
        'wall_base': 1624,          # Sunlit pale glasshouse wall
        'floor_center': SAGE_MARBLE,
        'floor_wings': 'glass',
        'floor_vestibule': SAGE_MARBLE,
        'runner_rug': EMERALD_MOSS_RUG,
        'lounge_rug': EMERALD_MOSS_RUG,
        'counter': 'emerald_recessed',
        'window': GLASS_WIN_L,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': WOOD_BENCH,
        'hearth': TERRA_FICUS,
        'lamp': BRASS_LAMP,
        'plant': 'ficus',
        'foyer_stool': 3391,
        'tone': [-2, 8, -4, 0],
        'default_npcs': [],
    },
}

DEFAULT_MART_ITEMS = [
    'POKEBALL', 'GREATBALL', 'ULTRABALL',
    'POTION', 'SUPERPOTION', 'HYPERPOTION',
    'ANTIDOTE', 'PARALYZEHEAL', 'AWAKENING', 'BURNHEAL', 'ICEHEAL',
    'SUPERREPEL', 'ESCAPEROPE',
]

# =============================================================================
# 3. Low-Level TS 34 Painting & Wall-Seaming Primitives
# =============================================================================
def _put_grid(L, grid, x, y, z_rows=None):
    H, W = L.shape[1:]
    for dy, row in enumerate(grid):
        z_def = z_rows[dy] if z_rows is not None else 1
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = z_def
            if z == 1 and L[1, yy, xx] != 0 and L[2, yy, xx] == 0:
                z = 2
            L[z, yy, xx] = t


def _put_grid_force(L, grid, x, y, z_rows=None):
    """Explicit layer placement without auto-promoting L1 -> L2."""
    H, W = L.shape[1:]
    for dy, row in enumerate(grid):
        z_def = z_rows[dy] if z_rows is not None else 1
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H:
                L[z_def, yy, xx] = t


def _ensure_solid_cells(L, ts, coords):
    """Guarantee every (x, y) in coords has 0x0f solid collision using invisible blocker on L2 if needed."""
    blk = PG.blocker(ts)
    if blk is None:
        return
    import build as B
    H, W = L.shape[1:]
    for x, y in coords:
        if 0 <= x < W and 0 <= y < H and B.cell_passable(L, ts, x, y):
            if int(L[2, y, x]) == 0:
                L[2, y, x] = blk
            elif int(L[1, y, x]) == 0:
                L[1, y, x] = blk


def _put_9slice(L, tiles9, x0, y0, x1, y1, z=0, mask=None):
    H, W = L.shape[1:]
    for y in range(max(0, y0), min(H, y1 + 1)):
        ry = 0 if y == y0 else (2 if y == y1 else 1)
        for x in range(max(0, x0), min(W, x1 + 1)):
            if mask is not None and not mask[y, x]:
                continue
            rx = 0 if x == x0 else (2 if x == x1 else 1)
            L[z, y, x] = tiles9[ry][rx]


def _put_nordic_rug(L, x0, y0, x1, y1, z=1, mask=None):
    H, W = L.shape[1:]
    for y in range(max(0, y0), min(H, y1 + 1)):
        ry = 0 if y == y0 else (3 if y == y1 else (1 if (y - y0) % 2 == 1 else 2))
        for x in range(max(0, x0), min(W, x1 + 1)):
            if mask is not None and not mask[y, x]:
                continue
            rx = 0 if x == x0 else (2 if x == x1 else 1)
            L[z, y, x] = NORDIC_RUG_4[ry][rx]


def _put_rug(L, rug_spec, x0, y0, x1, y1, z=1, mask=None):
    if rug_spec == 'nordic':
        _put_nordic_rug(L, x0, y0, x1, y1, z=z, mask=mask)
    else:
        _put_9slice(L, rug_spec, x0, y0, x1, y1, z=z, mask=mask)


def _put_oak_floor(L, x0, y0, x1, y1, mask=None):
    H, W = L.shape[1:]
    for y in range(max(0, y0), min(H, y1 + 1)):
        top_row = (y == y0)
        for x in range(max(0, x0), min(W, x1 + 1)):
            if mask is not None and not mask[y, x]:
                continue
            left_edge = (x == x0)
            if top_row:
                L[0, y, x] = 5352 if left_edge else 5353 + (x - x0) % 3
            else:
                L[0, y, x] = 5360 if left_edge else 5361 + (x - x0) % 3


def _put_wing_floor(L, wing_spec, x0, y0, x1, y1, mask=None):
    H, W = L.shape[1:]
    if wing_spec == 'oak':
        _put_oak_floor(L, x0, y0, x1, y1, mask=mask)
    elif wing_spec == 'glass':
        _put_9slice(L, SAGE_MARBLE, x0, y0, x1, y1, z=0, mask=mask)
        for y in range(max(0, y0 + 1), min(H, y1)):
            for x in range(max(0, x0 + 1), min(W, x1)):
                if mask is None or mask[y, x]:
                    L[0, y, x] = FLOOR_GLASS
    elif isinstance(wing_spec, int):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if mask is None or mask[y, x]:
                    L[0, y, x] = wing_spec
    else:
        _put_9slice(L, wing_spec, x0, y0, x1, y1, z=0, mask=mask)


def _put_pair_prop(L, pair, x, y_base):
    """Place a 1x2 tall vertical prop (top on L2 at y_base-1, solid base on L1 at y_base)."""
    top_t, bot_t = pair
    H, W = L.shape[1:]
    if 0 <= y_base - 1 < H and 0 <= x < W:
        L[2, y_base - 1, x] = top_t
    if 0 <= y_base < H and 0 <= x < W:
        L[1, y_base, x] = bot_t


def _put_tf(L, name, x, y):
    rows, top = TF[name]
    H, W = L.shape[1:]
    for dy, row in enumerate(rows):
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = 2 if dy < top else 1
            if z == 1 and L[1, yy, xx] != 0 and L[2, yy, xx] == 0:
                z = 2
            L[z, yy, xx] = t


def _put_sofa_solid(L, ts, sofa_grid, x, y_base):
    """Place a 3x2 sofa/bench with top at y_base-1 (L2) and guaranteed 0x0f solid base at y_base (L1)."""
    _put_grid_force(L, sofa_grid, x, y_base - 1, z_rows=(2, 1))
    _ensure_solid_cells(L, ts, [(x + dx, y_base) for dx in range(len(sofa_grid[0]))])


def _put_coffee_table(L, x, y, rug_fill_tile=None, props=()):
    """Place a 2x2 coffee table cleanly on L1 (optionally setting opaque L0 rug center) + L2 props."""
    if rug_fill_tile:
        for dy in (0, 1):
            for dx in (0, 1):
                L[0, y + dy, x + dx] = rug_fill_tile
    _put_grid_force(L, COFFEE_TABLE, x, y, z_rows=(1, 1))
    for dx, dy, t in props:
        L[2, y + dy, x + dx] = t


def _seam_vaulted_walls(L, floor, theme_cfg):
    """Auto-seam a 3-tile-tall vaulted back wall (y=0 cornice, y=1 upper wall, y=2 wainscot)
    with solid perimeter framing around ANY sculpted boolean `floor` silhouette!
    Guarantees 100% solid (0x0f) outer wall & back wall tiles with zero leaks!
    """
    H, W = floor.shape
    L[0, :, :] = VOID34
    kind = theme_cfg['wall_kind']
    B = theme_cfg['wall_base']
    ts34 = R.tilesets()[TID_INT]

    wall_face = np.zeros((H, W), dtype=bool)
    for y in range(2, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                wall_face[y - 1, x] = True
                if not floor[y - 2, x]:
                    wall_face[y - 2, x] = True

    interior = floor | wall_face

    for y in range(H):
        for x in range(W):
            if floor[y, x]:
                L[0, y, x] = 5929
            elif wall_face[y, x]:
                is_lower = (y + 1 < H and floor[y + 1, x])
                left_end = (x == 0) or (not wall_face[y, x - 1])
                right_end = (x + 1 >= W) or (not wall_face[y, x + 1])
                if kind == 'sheridan':
                    if left_end:
                        L[0, y, x] = 5571 if is_lower else 5563
                    elif right_end:
                        L[0, y, x] = 5572 if is_lower else 5564
                    else:
                        L[0, y, x] = 5555 if is_lower else 5547
                else:
                    row_off = 27 if is_lower else 19
                    if left_end:
                        L[0, y, x] = B + row_off
                    elif right_end:
                        L[0, y, x] = B + row_off + 2
                    else:
                        L[0, y, x] = B + row_off + 1
            else:
                N = y > 0 and interior[y - 1, x]
                S = y + 1 < H and interior[y + 1, x]
                W_ = x > 0 and interior[y, x - 1]
                E = x + 1 < W and interior[y, x + 1]
                NW = y > 0 and x > 0 and interior[y - 1, x - 1]
                NE = y > 0 and x + 1 < W and interior[y - 1, x + 1]
                SW = y + 1 < H and x > 0 and interior[y + 1, x - 1]
                SE = y + 1 < H and x + 1 < W and interior[y + 1, x + 1]

                if kind == 'sheridan':
                    if S and E:
                        L[0, y, x] = 5562
                    elif S and W_:
                        L[0, y, x] = 5561
                    elif N and E:
                        L[0, y, x] = 5554
                    elif N and W_:
                        L[0, y, x] = 5553
                    elif S:
                        L[0, y, x] = 5534
                    elif N:
                        L[0, y, x] = 5550
                    elif E:
                        L[0, y, x] = 5541
                    elif W_:
                        L[0, y, x] = 5543
                    elif SE:
                        L[0, y, x] = 5533
                    elif SW:
                        L[0, y, x] = 5535
                    elif NE:
                        L[0, y, x] = 5549
                    elif NW:
                        L[0, y, x] = 5551
                else:
                    if S and E:
                        L[0, y, x] = B + 11
                    elif S and W_:
                        L[0, y, x] = B + 13
                    elif N and E:
                        L[0, y, x] = B + 14
                        if (ts34['passages'][B + 14] & 0x0f) != 0x0f:
                            L[0, y, x] = 5554
                            L[1, y, x] = B + 14
                    elif N and W_:
                        L[0, y, x] = B + 15
                        if (ts34['passages'][B + 15] & 0x0f) != 0x0f:
                            L[0, y, x] = 5553
                            L[1, y, x] = B + 15
                    elif S:
                        L[0, y, x] = B + 1
                    elif N:
                        L[0, y, x] = 5550
                        L[1, y, x] = B + 17
                    elif E:
                        L[0, y, x] = B + 8
                    elif W_:
                        L[0, y, x] = B + 10
                    elif SE:
                        L[0, y, x] = B + 0
                    elif SW:
                        L[0, y, x] = B + 2
                    elif NE:
                        L[0, y, x] = B + 16
                    elif NW:
                        L[0, y, x] = B + 18

    return wall_face


# =============================================================================
# 4. Automatic TS 34 Interior Cast Shadows (Guaranteed 0 Passability Changes!)
# =============================================================================
def _cell_eff_state(L, ts, x, y):
    pas = ts['passages']
    pri = ts['priorities']
    tag = ts['terrain_tags']
    eff_pass = 0
    eff_cnt = 0
    eff_tag = 0
    found_pass = False
    for z in (2, 1, 0):
        t = int(L[z, y, x])
        if t <= 0 or t >= len(pas):
            continue
        tg = tag[t] if t < len(tag) else 0
        if eff_tag == 0 and tg != 0:
            eff_tag = tg
        if tg in (13, 15):
            continue
        if pas[t] & 0x80:
            eff_cnt = 0x80
        if not found_pass:
            p4 = pas[t] & 0x0f
            if p4 == 0x0f:
                eff_pass = 0x0f
                found_pass = True
            elif pri[t] == 0:
                eff_pass = p4
                found_pass = True
    return eff_pass, eff_cnt, eff_tag


def _passability_grid(L, ts):
    _, H, W = L.shape
    out = np.zeros((H, W, 3), dtype=np.int32)
    for y in range(H):
        for x in range(W):
            out[y, x] = _cell_eff_state(L, ts, x, y)
    return out


def apply_interior_shadows(L, floor, ts, shadow_casters=(), avoid_pts=()):
    """Paint TS 34 translucent cast shadows (5709 top AO, 5710 NW L-corner, 5716 side shadow)
    strictly preserving 100% of passability, counter bits, and terrain tags!
    """
    _, H, W = L.shape
    avoid = set(avoid_pts)
    before = _passability_grid(L, ts)
    placed = 0

    def _can_place(x, y):
        if not (0 <= x < W and 0 <= y < H):
            return None
        if not floor[y, x] or (x, y) in avoid:
            return None
        ep, ec, et = before[y, x]
        if ep != 0 or ec != 0 or et != 0:
            return None
        if L[1, y, x] == 0 and L[2, y, x] == 0:
            return 1
        if L[2, y, x] == 0:
            return 2
        return None

    want_top = np.zeros((H, W), dtype=bool)
    want_left = np.zeros((H, W), dtype=bool)

    for y in range(1, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                want_top[y, x] = True

    for y in range(1, H - 1):
        for x in range(1, W):
            if floor[y, x] and not floor[y, x - 1]:
                want_left[y, x] = True

    for kind, x, y in shadow_casters:
        if 0 <= x < W and 0 <= y < H and floor[y, x]:
            if kind == 'top':
                want_top[y, x] = True
            elif kind == 'left':
                want_left[y, x] = True

    for y in range(H):
        for x in range(W):
            if not (want_top[y, x] or want_left[y, x]):
                continue
            z = _can_place(x, y)
            if z is None:
                continue
            if want_top[y, x] and want_left[y, x]:
                L[z, y, x] = SHAD_NW_L
            elif want_top[y, x]:
                L[z, y, x] = SHAD_TOP_AO
            else:
                L[z, y, x] = SHAD_LEFT_SIDE
            placed += 1

    after = _passability_grid(L, ts)
    assert np.array_equal(before, after), 'pckit: interior shadow pass altered passability!'
    return placed


# =============================================================================
# 5. Deterministic Layout Anchors for ALL 9 Distinct Regional Archetypes
# =============================================================================
def pc_anchors(size='capital', layout='antumbra_marble', variant=None):
    """Return exact deterministic coordinates for all zones & events in any regional archetype."""
    if size == 'capital':
        base = {
            'size': (25, 18), 'cx': 12, 'floor_y': (3, 15),
            'vestibule_y': 16, 'exit_y': 17, 'exit_xs': (11, 12, 13), 'arrive': (12, 16),
        }
    elif size == 'town':
        base = {
            'size': (21, 16), 'cx': 10, 'floor_y': (3, 13),
            'vestibule_y': 14, 'exit_y': 15, 'exit_xs': (9, 10, 11), 'arrive': (10, 14),
        }
    else:
        raise ValueError(f"Unknown Grand PC size {size!r}")

    def _with_nurse(nx, ny, pc, screen, town_map, rest_bench, board, npc_spots, mart_clerk=None):
        d = dict(base)
        d.update({
            'nurse': (nx, ny),
            'healing_balls': (nx - 1, ny),
            'heal_pod': (nx - 2, ny - 2),
            'counter_xs': (nx - 3, nx + 3),
            'counter_y': ny + 1,
            'nurse_stand': (nx, ny + 2),
            'pc': pc,
            'pc_stand': (pc[0], pc[1] + 1),
            'screen': screen,
            'town_map': town_map,
            'rest_bench': rest_bench,
            'board': board,
            'npc_spots': npc_spots,
        })
        if mart_clerk is not None:
            d['mart_clerk'] = mart_clerk
        return d

    # --- 1. Nordic Timber Hearth Lodge (301 Rimeholt, Capital 25x18) ---
    if layout == 'nordic_lodge':
        return _with_nurse(
            nx=7, ny=5, pc=(12, 4), screen=(19, 2), town_map=(21, 2),
            rest_bench=((3, 11), (4, 11)), board=(15, 14),
            npc_spots=((15, 5), (18, 12), (7, 13)),
        )

    # --- 2. Frontier Log-Cabin Hearth Lodge (571 Frostwick & 591 Brassfall, Town 21x16) ---
    if layout == 'frontier_cabin':
        if variant == 'west_pantry':   # 591 Brassfall: NW Nurse + flush NE wall-backed real-coin pantry!
            return _with_nurse(
                nx=6, ny=4, pc=(11, 3), screen=(13, 2), town_map=(15, 2),
                rest_bench=((3, 10), (4, 10)), board=(14, 12),
                npc_spots=((2, 11), (7, 11), (16, 8)),
                mart_clerk=(18, 5),
            )
        # 571 Frostwick: NE-offset Nurse + cozy West Timber Hearth & Bookshelves!
        return _with_nurse(
            nx=14, ny=4, pc=(9, 3), screen=(6, 2), town_map=(2, 2),
            rest_bench=((3, 9), (4, 9)), board=(18, 12),
            npc_spots=((2, 7), (7, 10), (15, 11)),
        )

    # --- 3. Coastal Maritime Pavilion (141 Saltmere 25x18 & 161 Ebbmouth 21x16) ---
    if layout == 'coastal_pavilion':
        if size == 'capital':          # 141 Saltmere: Center-north sky-blue desk, West Piano+Fountain, East Chart Table
            return _with_nurse(
                nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
                rest_bench=((3, 13), (4, 13)), board=(22, 14),
                npc_spots=((6, 7), (4, 10), (18, 11)),
            )
        # 161 Ebbmouth: NE-offset warm-oak desk + West Tide-Chart & Angler's Hearth!
        return _with_nurse(
            nx=15, ny=4, pc=(10, 3), screen=(8, 2), town_map=(4, 2),
            rest_bench=((2, 10), (3, 10)), board=(18, 12),
            npc_spots=((2, 6), (7, 9), (15, 11)),
        )

    # --- 4. Botanical Glasshouse Conservatory (281 Verdance, Capital 25x18) ---
    if layout == 'conservatory':
        return _with_nurse(
            nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
            rest_bench=((3, 10), (4, 10)), board=(22, 14),
            npc_spots=((6, 12), (17, 12), (19, 6)),
        )

    # --- 5. Desert Oasis Caravanserai (201 Duneholt 25x18 & 611 Copperdune 21x16) ---
    if layout == 'desert_oasis':
        if size == 'capital':          # 201 Duneholt: Center sandstone desk, West Limestone Cistern, East Fossil Study
            return _with_nurse(
                nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
                rest_bench=((3, 12), (4, 12)), board=(21, 14),
                npc_spots=((17, 12), (20, 9), (7, 9)),
            )
        # 611 Copperdune: Asymmetric NW-offset sandstone desk + East Rail-Relay & Caravan Lounge!
        return _with_nurse(
            nx=5, ny=4, pc=(10, 3), screen=(12, 2), town_map=(15, 2),
            rest_bench=((14, 10), (15, 10)), board=(4, 12),
            npc_spots=((12, 7), (17, 8), (8, 11)),
        )

    # --- 6. Volcanic Forge Masonry Hall (241 Cindervault, Capital 25x18) ---
    if layout == 'volcanic_forge':
        return _with_nurse(
            nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
            rest_bench=((3, 10), (4, 10)), board=(21, 14),
            npc_spots=((2, 7), (18, 12), (20, 8)),
        )

    # --- 7. Apothecary Marsh Infirmary (221 Mirefen, Town 21x16) ---
    if layout == 'apothecary_marsh':
        return _with_nurse(
            nx=5, ny=4, pc=(10, 3), screen=(12, 2), town_map=(15, 2),
            rest_bench=((3, 11), (4, 11)), board=(14, 12),
            npc_spots=((2, 9), (15, 9), (12, 6)),
        )

    # --- 7B. Gothic Candlelit Sanctuary (381 Gravenmoor, Town 21x16) ---
    if layout == 'gothic_sanctuary':
        return _with_nurse(
            nx=10, ny=4, pc=(15, 3), screen=(17, 2), town_map=(18, 2),
            rest_bench=((2, 9), (3, 9)), board=(15, 12),
            npc_spots=((5, 10), (15, 9), (7, 11)),
        )

    # --- 8. Mining Guild Sanctuary (261 Ironreach & 361 Cragholm, Capital 25x18) ---
    if layout == 'mining_guild':
        if variant == 'cragholm':      # 361 Cragholm: Center recessed quarry apse, East Crystal Gallery, West Stove Lounge
            return _with_nurse(
                nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
                rest_bench=((3, 10), (4, 10)), board=(22, 14),
                npc_spots=((19, 11), (7, 12), (2, 8)),
            )
        # 261 Ironreach: Asymmetric NW-offset mahogany desk + East Blueprint/Ore Workshop + SW Kettle Lounge!
        return _with_nurse(
            nx=7, ny=5, pc=(12, 4), screen=(14, 2), town_map=(17, 2),
            rest_bench=((3, 12), (4, 12)), board=(15, 14),
            npc_spots=((2, 10), (14, 9), (19, 11)),
        )

    # --- 9A. Lumen City — Modern Zenith Glass Atrium (182, Capital 25x18; WAKE (7,6) + 4 nbrs 100% OPEN!) ---
    if layout == 'zenith_modern':
        return _with_nurse(
            nx=12, ny=5, pc=(17, 4), screen=(20, 2), town_map=(3, 2),
            rest_bench=((3, 11), (4, 11)), board=(16, 14),
            npc_spots=((20, 10), (6, 12), (18, 7)),
        )

    # --- 9B. Skyreach — High-Altitude Sky-Port Lounge (321, Capital 25x18) ---
    if layout == 'skyport_lounge':
        return _with_nurse(
            nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
            rest_bench=((3, 11), (4, 11)), board=(22, 14),
            npc_spots=((2, 9), (18, 10), (20, 13)),
        )

    # --- 10. Clockwork Brass Foundry (401 Cogsworth, Capital 25x18 — NE-offset counter!) ---
    if layout == 'clockwork_foundry':
        return _with_nurse(
            nx=17, ny=5, pc=(12, 4), screen=(9, 2), town_map=(6, 2),
            rest_bench=((18, 12), (19, 12)), board=(10, 14),
            npc_spots=((7, 10), (15, 9), (21, 11)),
        )

    # --- 11. Noir Velvet Vault (421 Underveil, Capital 25x18 — NW-offset counter!) ---
    if layout == 'noir_velvet_vault':
        return _with_nurse(
            nx=7, ny=5, pc=(12, 4), screen=(15, 2), town_map=(18, 2),
            rest_bench=((18, 11), (19, 11)), board=(15, 14),
            npc_spots=((14, 8), (6, 11), (21, 9)),
        )

    # --- 12. Dragon Citadel Sanctuary (461 Wyrmrest, Capital 25x18 — Flagship Gym 18!) ---
    if layout == 'dragon_citadel':
        return _with_nurse(
            nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
            rest_bench=((3, 12), (4, 12)), board=(16, 14),
            npc_spots=((7, 10), (18, 11), (21, 8)),
        )

    # --- 13. Seaside Hearth Lodge (101 Ferrow's Landing & 731 Anchorhold, Town 21x16 — NW-offset!) ---
    if layout == 'seaside_hearth':
        return _with_nurse(
            nx=6, ny=4, pc=(11, 3), screen=(14, 2), town_map=(17, 2),
            rest_bench=((14, 10), (15, 10)), board=(4, 12),
            npc_spots=((12, 8), (17, 8), (7, 11)),
        )

    # --- 14. Weavers' Conservatory Lodge (121 Briarwick, 691 Lanternroot, 851 Mothwell, Town 21x16 — NE-offset!) ---
    if layout == 'weavers_conservatory':
        return _with_nurse(
            nx=14, ny=4, pc=(9, 3), screen=(6, 2), town_map=(2, 2),
            rest_bench=((3, 10), (4, 10)), board=(17, 12),
            npc_spots=((6, 8), (13, 10), (16, 9)),
        )

    # --- 15. Onsen & Glass Pavilion (651 Scaldwater, 671 Glasswake, 754 Glassmere, Town 21x16) ---
    if layout == 'onsen_pavilion':
        if variant == 'glassmere':
            # Center-north sunroom with panoramic east/west bays
            return _with_nurse(
                nx=10, ny=4, pc=(15, 3), screen=(17, 2), town_map=(2, 2),
                rest_bench=((2, 10), (3, 10)), board=(15, 12),
                npc_spots=((6, 9), (14, 9), (17, 11)),
            )
        return _with_nurse(
            nx=6, ny=4, pc=(11, 3), screen=(14, 2), town_map=(17, 2),
            rest_bench=((3, 10), (4, 10)), board=(12, 12),
            npc_spots=((7, 10), (13, 8), (15, 11)),
        )

    # --- 16. Outpost Regional Hall (631, 711, 751, 771, 831, 871, 891, Town 21x16 — 3 distinct alignments!) ---
    if layout == 'outpost_hall':
        if variant in ('charwell', 'verdigris'):
            # NE-offset desk (x=11..17) + West Hero Zone (Hearth Tavern / Patina Lab)
            return _with_nurse(
                nx=14, ny=4, pc=(9, 3), screen=(6, 2), town_map=(2, 2),
                rest_bench=((3, 10), (4, 10)), board=(18, 12),
                npc_spots=((7, 8), (13, 10), (16, 10)),
            )
        if variant in ('snowbriar', 'vigil', 'thornwatch'):
            # NW-offset desk (x=3..9) + East Hero Zone (Double-Hearth Chalet / Watch Garrison / Ranger Cabin)
            return _with_nurse(
                nx=6, ny=4, pc=(11, 3), screen=(14, 2), town_map=(17, 2),
                rest_bench=((14, 10), (15, 10)), board=(4, 12),
                npc_spots=((12, 8), (17, 9), (7, 11)),
            )
        # midstair / pilgrims_rest: Center-north stepped shrine/inn apse (x=7..13)
        return _with_nurse(
            nx=10, ny=4, pc=(15, 3), screen=(17, 2), town_map=(2, 2),
            rest_bench=((2, 10), (3, 10)), board=(15, 12),
            npc_spots=((6, 9), (14, 9), (17, 11)),
        )

    # --- 9C. Lucent — Serene Antumbra Marble Athenaeum (341, Capital 25x18) ---
    return _with_nurse(
        nx=12, ny=5, pc=(17, 4), screen=(19, 2), town_map=(21, 2),
        rest_bench=((3, 11), (4, 11)), board=(16, 14),
        npc_spots=((18, 10), (6, 12), (20, 13)),
    )


# =============================================================================
# 6. Helper: Paint Spotless Healing Sanctuary (U-Desk OR Recessed Pier Niche!)
# =============================================================================
def _paint_healing_sanctuary(L, ts, anc, counter_key, counter_cells, shadow_casters, pier_kind='stone', plant_key='ficus'):
    """Paint the 7-wide unobstructed Healing Sanctuary with 100% verified 0x8f counter tiles,
    flush y=fy0-1 wall-join top caps (anchored cleanly into the back wall wainscoting),
    ZERO plant barricades, ZERO white cutout blotches, and ZERO blown-out glowing urns!
    """
    ctr = COUNTERS[counter_key]
    c_x0, c_x1 = anc['counter_xs']
    cy = anc['counter_y']
    nx, ny = anc['nurse']
    hx, hy = anc['heal_pod']
    fy0 = anc['floor_y'][0]

    # Front bar along y = cy (ALL 0x8f, ZERO white blotches!)
    w_bar = c_x1 - c_x0 + 1
    for dx in range(w_bar):
        if dx == 0:
            t = ctr['sw']
        elif dx == w_bar - 1:
            t = ctr['se']
        elif dx == w_bar // 2:
            t = ctr['center']
        else:
            t = ctr['mid']
        L[1, cy, c_x0 + dx] = t
        counter_cells.append((c_x0 + dx, cy))

    # Anchor left & right counter returns 1 tile up into the back wall wainscoting (y = fy0 - 1 = 2)!
    if fy0 - 1 >= 0 and 'top_l' in ctr and 'top_r' in ctr:
        L[1, fy0 - 1, c_x0] = ctr['top_l']
        L[1, fy0 - 1, c_x1] = ctr['top_r']

    if ctr['style'] == 'u_desk':
        # Clean side returns sealing smoothly back to wall y=fy0..cy-1 (ALL 0x8f!)
        L[1, cy - 1, c_x0] = ctr['ret_l']
        L[1, cy - 1, c_x1] = ctr['ret_r']
        counter_cells.extend([(c_x0, cy - 1), (c_x1, cy - 1)])
        for y in range(fy0, cy - 1):
            L[1, y, c_x0] = ctr['side_l']
            L[1, y, c_x1] = ctr['side_r']
            counter_cells.extend([(c_x0, y), (c_x1, y)])
    else:
        # Recessed architectural bar: clean 0x8f vertical side walls (mahogany timber for emerald_recessed,
        # blue-steel rails for modern_glass, carved stone piers for slate_recessed — ZERO plant barricades!)
        for y in range(fy0, cy):
            L[1, y, c_x0] = ctr['side_l']
            L[1, y, c_x1] = ctr['side_r']
            counter_cells.extend([(c_x0, y), (c_x1, y)])

    # Full 3-row sleek Healing Machine directly left of Nurse Joy (ZERO overlap!)
    _put_grid_force(L, HEAL_POD_3ROW, hx, hy, z_rows=(2, 1, 1))

    # Balanced right-bay botanical accent inside the sanctuary on Nurse Joy's exact row (ZERO blown-out urns!)
    rx = c_x1 - 1
    if rx > nx:
        if counter_key == 'emerald_recessed':
            L[1, ny, rx] = 3391
        elif counter_key == 'sandstone':
            _put_pair_prop(L, TERRA_FICUS, rx, ny)
        elif cy - fy0 >= 3:
            _put_pair_prop(L, PLANTS[plant_key], rx, ny)
        else:
            L[1, ny, rx] = 3391

    # Cast AO shadow south & east of the Healing Counter
    for x in range(c_x0, c_x1 + 1):
        shadow_casters.append(('top', x, cy + 1))
    for y in range(fy0, cy + 1):
        shadow_casters.append(('left', c_x1 + 1, y))


def _place_wall_media(L, anc, cfg, use_holo=False):
    """Place PC Terminal, Broadcast/Holo Screen, Regional Town Map, and Clock cleanly with ZERO overlap."""
    pc_x, pc_y = anc['pc']
    sc_x, sc_y = anc['screen']
    tm_x, tm_y = anc['town_map']
    nx = anc['nurse'][0]

    _put_pair_prop(L, PC_TERMINAL, pc_x, pc_y)
    if use_holo:
        _put_grid_force(L, HOLO_WALL, sc_x - 1, sc_y - 1, z_rows=(1, 1))
    else:
        _put_grid_force(L, WALL_MONITOR_TV, sc_x - 1, sc_y - 1, z_rows=(1, 1))
    _put_grid_force(L, GEO_MAP, tm_x, tm_y - 1, z_rows=(1, 1))
    L[1, 1, nx] = cfg['wall_clock']


# =============================================================================
# 7. The 9 Bespoke Regional Floorplan Builders
# =============================================================================
def _build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=(), extra_cutouts=()):
    floor = np.zeros((H, W), dtype=bool)
    floor[fy0:fy1 + 1, 1:W - 1] = True
    floor[vy, cx - 2:cx + 3] = True
    floor[ey, cx - 1:cx + 2] = True
    for x0, y0, x1, y1 in chamfers:
        floor[y0:y1 + 1, x0:x1 + 1] = False
    for x0, y0, x1, y1 in extra_cutouts:
        floor[y0:y1 + 1, x0:x1 + 1] = False
    return floor


def _fill_rug_under(L, rug_center_tile, x0, y0, w, h):
    """Put opaque rug center on L0 under furniture so L1 furniture never punches white/floor cutouts into rugs!"""
    for dy in range(h):
        for dx in range(w):
            L[0, y0 + dy, x0 + dx] = rug_center_tile


def _decorate_nordic_lodge(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """301 Rimeholt — Grand Nordic Cedar Timber Hearth Lodge (25x18).
    Asymmetric NW-offset mahogany desk + North-Central Dark-Slate Chimney Hearth + East Communal Oak Dining Hall!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    # Warm Sheridan oak floorboards + dark slate fireplace hearthstone + harmonized Nordic & burgundy rugs!
    _put_oak_floor(L, 1, fy0, 23, fy1, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, 14, fy0, 17, 6, z=0, mask=floor)
    _put_9slice(L, SANDSTONE_TRAVERTINE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, SANDSTONE_TRAVERTINE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, SHER_RUG, cx - 1, 12, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, 'nordic', 2, 9, 9, 14, z=1, mask=floor)        # Broad cozy SW Nordic hearth rug
    _put_rug(L, BROWN_WOVEN_RUG, 17, 7, 23, 13, z=1, mask=floor)

    # Vaulted cedar back wall: alpine frosted windows, pilasters, tapestry over chimney hearth!
    _put_grid_force(L, ARCH_WIN_BLUE, 1, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    _put_grid_force(L, TAPESTRY_GOLD, 15, 1, z_rows=(1, 1))    # Hearth chimney tapestry!
    _put_grid_force(L, ARCH_WIN_BLUE, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, WALL_PAINTING_LAND, 8, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # NW-Offset Spotless Mahogany Nurse Desk (x=4..10, y=6)
    _paint_healing_sanctuary(L, ts, anc, cfg['counter'], counter_cells, shadow_casters, plant_key=cfg['plant'])
    _put_pair_prop(L, PLANTS['parlor'], 2, 5)
    _put_pair_prop(L, COAT_STAND, 1, 7)

    # North-Central Slate Chimney Hearth Alcove (x=14..17, y=3..4): crackling stove + glowing furnace!
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 15, 4)
    _put_pair_prop(L, FURNACE_HEARTH, 16, 4)
    _put_pair_prop(L, BRASS_LAMP, 14, 4)
    shadow_casters.extend([('top', 15, 5), ('top', 16, 5)])

    # East Communal Timber Broth & Reading Hall (NO mini-mart!)
    _put_grid_force(L, MAHOGANY_BOOKCASE, 20, 4, z_rows=(2, 2, 1))
    _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 18, 8, 5, 3)
    _put_grid_force(L, TAVERN_TABLE, 19, 8, z_rows=(2, 1, 1))
    L[2, 9, 19] = 4537   # Warm stew plate (0f p0 solid!)
    L[2, 9, 20] = 4541   # Steaming mug
    L[2, 9, 21] = 4557   # Basket / tea pot
    L[1, 9, 18] = 4077   # Timber stool west of dining table
    L[1, 9, 22] = 4077   # Timber stool east of dining table
    L[1, 10, 22] = 4077
    _put_pair_prop(L, BRASS_LAMP, 23, 6)
    _put_pair_prop(L, PLANTS['parlor'], 23, 14)
    shadow_casters.extend([('top', x, 11) for x in (19, 20, 21)])

    # SW Warm Traveler's Divan & Tea Table on the Nordic Rug
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, NORDIC_RUG_4[1][1], 3, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 13, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, BRASS_LAMP, 1, 11)
    _fill_rug_under(L, NORDIC_RUG_4[1][1], 7, 10, 2, 2)
    _put_grid_force(L, SHER_BOOKCASE, 7, 9, z_rows=(2, 1, 1))
    shadow_casters.extend([('top', x, rb0[1] + 1) for x in range(3, 6)])

    # Wardens' Circular easel + foyer snow-boot stools
    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_frontier_cabin(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant=None, hearth_override=None):
    """571 Frostwick (NE-offset oak desk + West Hearth) & 591 Brassfall (NW-offset mahogany desk + NE Wall-Backed Pantry)."""
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']

    _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    _put_9slice(L, SANDSTONE_TRAVERTINE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, SANDSTONE_TRAVERTINE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    if variant == 'west_pantry':
        # 591 Brassfall: NW Mahogany Desk + Built-In Flush NE Wall-Backed Timber Provision Pantry + SW Stove Lounge!
        _put_rug(L, BROWN_WOVEN_RUG, cx - 1, 11, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic', 2, 8, 7, 12, z=1, mask=floor)
        _put_9slice(L, SANDSTONE_TRAVERTINE, 15, fy0, 19, 7, z=0, mask=floor)

        _put_grid_force(L, CABIN_WIN, 1, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 7, 1, z_rows=(1, 1))
        _put_grid_force(L, CABIN_WIN, 18, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # NW-Offset Spotless Mahogany Nurse Desk (x=3..9, y=5)
        _paint_healing_sanctuary(L, ts, anc, 'mahogany', counter_cells, shadow_casters, plant_key='parlor')
        _put_pair_prop(L, COAT_STAND, 1, 5)

        # Flush Built-In NE Wall-Backed Provision Pantry (NO floating shelves, NO awkward U-counter!)
        _put_grid_force(L, PANTRY_SHELF_A, 17, 3, z_rows=(2, 1))
        _put_grid_force(L, PANTRY_BOTTLES, 15, 4, z_rows=(2, 1))
        _put_grid_force(L, WOOD_CRATES, 18, 7, z_rows=(2, 1))
        _put_pair_prop(L, WOOD_BARREL, 19, 5)
        _put_pair_prop(L, BRASS_LAMP, 14, 4)
        shadow_casters.extend([('top', 17, 5), ('top', 18, 5)])

        # SW Lock-Traveler's Stove & Hearth Lounge
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, NORDIC_RUG_4[1][1], 3, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 9)
        _put_pair_prop(L, BRASS_LAMP, 1, 11)
        _put_coffee_table(L, 3, 12, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_grid_force(L, SHER_BOOKCASE, 17, 10, z_rows=(2, 1, 1))
        shadow_casters.extend([('top', x, rb0[1] + 1) for x in range(3, 6)])
    else:
        # 571 Frostwick: NE-Offset Warm Oak Desk + West Cozy Timber Hearth (dark slate hearthstone!) & Bookshelves!
        _put_rug(L, SHER_RUG, cx - 1, 11, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic', 2, 7, 7, 12, z=1, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 4, 6, z=0, mask=floor)

        _put_grid_force(L, CABIN_WIN, 4, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 7, 1, z_rows=(1, 1))
        _put_grid_force(L, WALL_PAINTING_LAND, 15, 1, z_rows=(1, 1))
        _put_grid_force(L, CABIN_WIN, 19, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # NE-Offset Spotless Warm Oak Desk (x=11..17, y=5)
        _paint_healing_sanctuary(L, ts, anc, 'wood', counter_cells, shadow_casters, plant_key='parlor')
        _put_pair_prop(L, PLANTS['parlor'], 19, 5)
        _put_pair_prop(L, COAT_STAND, 19, 7)

        # West Cozy Slate Hearth & Stove Corner
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 2, 5)
        _put_pair_prop(L, FURNACE_HEARTH, 3, 5)
        _put_pair_prop(L, BRASS_LAMP, 1, 5)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, NORDIC_RUG_4[1][1], 3, 8, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_coffee_table(L, 3, 11, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_grid_force(L, SHER_BOOKCASE, 7, 4, z_rows=(2, 1, 1))
        # SE Travelers' Timber Sideboard
        _put_grid_force(L, TIMBER_SIDEBOARD, 14, 8, z_rows=(2, 1, 1))
        _put_pair_prop(L, BRASS_LAMP, 13, 10)
        shadow_casters.extend([('top', x, rb0[1] + 1) for x in range(3, 6)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_coastal_pavilion(L, floor, ts, anc, cfg, counter_cells, shadow_casters, size='capital', hearth_override=None):
    """141 Saltmere (Grand Coastal Pavilion: Full Draped Sea Windows, Grand Piano, Octagonal Fountain, Tide-Chart Table)
    & 161 Ebbmouth (NE Harbor Oak Desk, West Angler's Stove, Fishing Rods & Larch Tide-Study)!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    if size == 'capital':
        # 141 Saltmere: Bright white marble promenade + sea-blue stone wings + maritime blue & silver rugs!
        _put_9slice(L, BLUE_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE, 17, fy0, 23, fy1, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, 8, fy0, 16, fy1, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        _put_rug(L, BLUE_MARITIME_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BLUE_MARITIME_RUG, 2, 11, 7, 14, z=1, mask=floor)
        _put_rug(L, SILVER_DIAMOND_CARPET, 18, 7, 22, 13, z=1, mask=floor)

        # Complete panoramic draped ocean windows & matched hanging gold banners flanking the counter!
        _put_grid_force(L, SEA_DRAPE_WIN, 2, 1, z_rows=(1, 1))
        _put_grid_force(L, SEA_CURT_WIN, 5, 1, z_rows=(1, 1))
        _put_grid_force(L, BANNER_GOLD_L, c_x0 - 1, 1, z_rows=(1, 1))
        _put_grid_force(L, ARCH_WIN_BLUE, 10, 1, z_rows=(1, 1))
        _put_grid_force(L, WALL_PAINTING_SEA, 13, 1, z_rows=(1, 1))
        _put_grid_force(L, BANNER_GOLD_R, c_x1 + 1, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # Spotless Sky-Blue Coastal Counter (x=9..15, y=6) anchored cleanly into y=2!
        _paint_healing_sanctuary(L, ts, anc, 'blue', counter_cells, shadow_casters, plant_key='palm')
        _put_pair_prop(L, PLANTS['palm'], 8, 5)
        _put_pair_prop(L, PLANTS['palm'], 16, 5)

        # West Wing: Saltmere Pageant & Harbor Court (Octagonal Stone Fountain + Grand Piano + Rest Bench!)
        _put_grid_force(L, FOUNTAIN_3X3, 2, 4, z_rows=(1, 1, 1))
        _put_grid_force(L, GRAND_PIANO, 1, 8, z_rows=(2, 1, 1))
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BLUE_MARITIME_RUG[1][1], 3, 12, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_pair_prop(L, BRASS_LAMP, 1, 13)
        _put_pair_prop(L, SILVER_CHALICE_LAMP, 6, 5)
        shadow_casters.extend([('top', x, 7) for x in (2, 3, 4)])

        # East Wing: Harbor Navigation Salon (Giant Tide-Chart Table cleanly on carpet + Life Ring + Study Desk!)
        _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 8, 3, 2)
        _put_grid_force(L, CHART_TABLE, 19, 8, z_rows=(1, 1))
        _put_grid_force(L, LIFE_RING, 22, 4, z_rows=(1, 1))
        _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 12, 2, 2)
        _put_grid_force(L, SCHOLAR_DESK_A, 19, 12, z_rows=(1, 1))
        _ensure_solid_cells(L, ts, [(19, 13), (20, 13)])
        _put_pair_prop(L, PLANTS['palm'], 23, 10)
        _put_pair_prop(L, BRASS_LAMP, 23, 7)
        shadow_casters.extend([('top', x, 10) for x in (19, 20, 21)])

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 3391
        L[1, vy, cx + 2] = 3391
    else:
        # 161 Ebbmouth (21x16): Pale harbor walls, dock planks, NE Warm-Oak Desk + West Tide-Study & Angler's Stove!
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, BLUE_STONE, 1, fy0, 8, 7, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        _put_rug(L, BLUE_MARITIME_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BLUE_MARITIME_RUG, 2, 8, 7, 12, z=1, mask=floor)

        _put_grid_force(L, SEA_CURT_WIN, 1, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_TIMBER, 11, 1, z_rows=(1, 1))
        _put_grid_force(L, WALL_PAINTING_SEA, 16, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_TIMBER, 19, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # NE-Offset Spotless Warm Oak Harbor Counter (x=12..18, y=5)
        _paint_healing_sanctuary(L, ts, anc, 'wood', counter_cells, shadow_casters, plant_key='parlor')
        _put_pair_prop(L, PLANTS['parlor'], 19, 5)
        _put_pair_prop(L, FISHING_RODS, 19, 8)
        _put_grid_force(L, LIFE_RING, 17, 8, z_rows=(1, 1))

        # West Angler's Hearth & Professor Larch's Tide-Chart Study!
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 5)
        _put_pair_prop(L, FISHING_RODS, 3, 4)
        _put_grid_force(L, CHART_TABLE, 5, 6, z_rows=(1, 1))
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BLUE_MARITIME_RUG[1][1], 2, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_coffee_table(L, 2, 12, rug_fill_tile=BLUE_MARITIME_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_pair_prop(L, BRASS_LAMP, 1, 10)
        shadow_casters.extend([('top', x, 8) for x in (5, 6, 7)])

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 4077
        L[1, vy, cx + 2] = 4077


def _decorate_conservatory(L, floor, ts, anc, cfg, counter_cells, shadow_casters):
    """281 Verdance — Sunlit Botanical Glasshouse Conservatory (25x18).
    3-Wide Panoramic Glass Walls, Recessed Emerald-and-Gold Counter with clean walnut-mahogany
    architectural side rails (ZERO plant barricades!), West Smooth Sunlit Lawn & Indoor Tree Grove,
    East Indoor Lily-Pad Pond & Herbarium!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    # Emerald-diamond glass wings + sage-marble central garden walkway + smooth sunlit lawn!
    _put_wing_floor(L, 'glass', 1, fy0, 7, fy1, mask=floor)
    _put_wing_floor(L, 'glass', 17, fy0, 23, fy1, mask=floor)
    _put_9slice(L, SAGE_MARBLE, 8, fy0, 16, fy1, z=0, mask=floor)
    _put_9slice(L, SAGE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, SAGE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Smooth sunlit indoor lawn turf bed in the West Garden Courtyard (ZERO stripes, all 00p0 walkable!)
    for yy in range(4, 14):
        for xx in range(2, 7):
            if floor[yy, xx]:
                L[0, yy, xx] = SUNLIT_LAWN[(yy % 2) * 2 + (xx % 2)]

    # Harmonized Gen 4/5 botanical emerald-moss & cedar runner!
    _put_rug(L, EMERALD_MOSS_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)

    # Panoramic Sunlit Glass Conservatory North Facade (cleanly framing the walnut-mahogany counter rails!)
    _put_grid_force(L, GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, GLASS_WIN_R, 5, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, MODERN_WIN_2X2, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, MODERN_WIN_2X2, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Recessed Emerald-and-Gold Conservatory Nurse Counter with clean mahogany side rails (ZERO plant barricades!)
    _paint_healing_sanctuary(L, ts, anc, 'emerald_recessed', counter_cells, shadow_casters, pier_kind='timber', plant_key='ficus')

    # West Garden Grove: Full 3x3 Indoor Tree + Framed Blooming Purple Flowerbed + Wooden Garden Rest Bench + Tea Table!
    _put_grid_force(L, INDOOR_TREE_3X3, 2, 4, z_rows=(2, 1, 1))
    _put_grid_force(L, FLOWERBED_2X2, 5, 5, z_rows=(1, 1))
    rb0 = anc['rest_bench'][0]
    _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 12, props=[(0, 0, 4557), (1, 0, 4541)])
    _put_pair_prop(L, PLANTS['fern'], 1, 10)
    _put_pair_prop(L, PLANTS['parlor'], 1, 13)
    _put_pair_prop(L, TERRA_FICUS, 7, 13)
    shadow_casters.extend([('top', x, 7) for x in (2, 3, 4)])

    # East Reflection Pond & Herbarium: Indoor Lily-Pad Pond + Bonsai + Flower Cart + Apothecary Herb Shelf!
    _put_grid_force(L, LILY_POND_4X3, 18, 8, z_rows=(1, 1, 1))
    _ensure_solid_cells(L, ts, [(x, y) for y in range(8, 11) for x in range(18, 22)])
    _put_grid_force(L, FLOWERBED_4X2, 18, 13, z_rows=(1, 1))
    _put_grid_force(L, BONSAI, 21, 4, z_rows=(2, 1))
    _put_grid_force(L, FLOWER_CART, 17, 13, z_rows=(2, 1))
    _put_grid_force(L, PANTRY_BOTTLES, 22, 6, z_rows=(2, 1))
    _put_pair_prop(L, PLANTS['ficus'], 23, 10)
    _put_pair_prop(L, TERRA_FICUS, 23, 5)
    _put_pair_prop(L, BRASS_LAMP, 16, 13)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_desert_oasis(L, floor, ts, anc, cfg, counter_cells, shadow_casters, size='capital'):
    """201 Duneholt (Sandstone Courtyard, Limestone Water Cistern, Fossil Study Alcove)
    & 611 Copperdune (Asymmetric NW-Offset Sandstone Desk, East Rail-Relay & Caravan Lounge)!
    Cohesive Gen 4/5 warm sandstone ashlar, desert cedar parquet, ivory marble & terracotta caravan rugs!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    if size == 'capital':
        # 201 Duneholt (25x18): Warm Gen 4/5 sandstone ashlar wings + cream marble oasis plaza!
        _put_wing_floor(L, WARM_ASHLAR_TILE, 1, fy0, 7, fy1, mask=floor)
        _put_wing_floor(L, WARM_ASHLAR_TILE, 17, fy0, 23, fy1, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, 8, fy0, 16, fy1, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        # Harmonized Gen 4/5 terracotta caravan runner & warm woven oasis rugs (ZERO Gen-3 mustard tiles!)
        _put_rug(L, TERRACOTTA_CARAVAN_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, 2, 10, 7, 14, z=1, mask=floor)
        _put_rug(L, TERRACOTTA_CARAVAN_RUG, 17, 10, 22, 13, z=1, mask=floor)

        _put_grid_force(L, ARCH_WIN_BLUE, 2, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 5, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 10, 1, z_rows=(1, 1))
        _put_grid_force(L, WALL_PAINTING_WARM, 13, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # Spotless Carved Sandstone Counter (x=9..15, y=6) anchored flush into y=2!
        _paint_healing_sanctuary(L, ts, anc, 'sandstone', counter_cells, shadow_casters, plant_key='palm')
        _put_pair_prop(L, PLANTS['palm'], 8, 5)
        _put_pair_prop(L, PLANTS['palm'], 16, 5)

        # West Oasis Courtyard: Octagonal Limestone Water Cistern + Palms + Terracotta Planters + Shade Bench!
        _put_grid_force(L, FOUNTAIN_3X3, 3, 5, z_rows=(1, 1, 1))
        _put_pair_prop(L, PLANTS['palm'], 2, 5)
        _put_pair_prop(L, TERRA_FICUS, 6, 5)
        _put_pair_prop(L, BRASS_LAMP, 2, 9)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 3, 11, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_coffee_table(L, 3, 14, rug_fill_tile=BROWN_WOVEN_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
        _put_pair_prop(L, BRASS_LAMP, 1, 12)
        shadow_casters.extend([('top', x, 8) for x in (3, 4, 5)])

        # East Ossarian Dig & Fossil Study Alcove (honoring Sahar's Dig Lab!)
        _put_grid_force(L, FOSSIL_CASE_A, 18, 6, z_rows=(2, 1))
        _put_grid_force(L, FOSSIL_CASE_B, 21, 6, z_rows=(2, 1))
        _fill_rug_under(L, TERRACOTTA_CARAVAN_RUG[1][1], 21, 10, 2, 2)
        _put_grid_force(L, FOSSIL_RAPTOR, 21, 10, z_rows=(2, 1))
        _put_coffee_table(L, 18, 10, rug_fill_tile=TERRACOTTA_CARAVAN_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_pair_prop(L, PLANTS['palm'], 23, 5)
        _put_pair_prop(L, TERRA_FICUS, 23, 12)

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 3391
        L[1, vy, cx + 2] = 3391
    else:
        # 611 Copperdune (21x16): Warm Gen 4/5 desert cedar parquet + ivory marble desk bay + terracotta caravan rugs!
        _put_wing_floor(L, WARM_PARQUET_TILE, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, 1, fy0, 9, 7, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        _put_rug(L, TERRACOTTA_CARAVAN_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, 13, 8, 18, 12, z=1, mask=floor)

        _put_grid_force(L, WALL_PAINTING_WARM, 6, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 13, 1, z_rows=(1, 1))
        _put_grid_force(L, ARCH_WIN_BLUE, 17, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # NW-Offset Spotless Sandstone Counter (x=2..8, y=5) anchored flush into y=2!
        _paint_healing_sanctuary(L, ts, anc, 'sandstone', counter_cells, shadow_casters, plant_key='palm')
        _put_pair_prop(L, TERRA_FICUS, 1, 5)
        _put_pair_prop(L, PLANTS['palm'], 1, 9)
        _put_pair_prop(L, BRASS_LAMP, 2, 12)

        # East Sand-Runner & Rail-Relay Lounge (crates flush against east wall, caravan bench, palms!)
        _put_grid_force(L, WOOD_CRATES, 18, 4, z_rows=(2, 1))
        _put_grid_force(L, ORE_GOLD, 18, 6, z_rows=(2, 1))
        _put_pair_prop(L, PLANTS['palm'], 19, 10)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 14, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_coffee_table(L, 14, 12, rug_fill_tile=BROWN_WOVEN_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_pair_prop(L, BRASS_LAMP, 12, 10)
        _put_grid_force(L, SHER_BOOKCASE, 14, 4, z_rows=(2, 1, 1))

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 3391
        L[1, vy, cx + 2] = 3391


def _decorate_volcanic_forge(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """241 Cindervault — Volcanic Forge Masonry Sanctuary (25x18).
    Crimson-obsidian walls, basalt & travertine colonnade, recessed quarry-slate desk flanked by
    wrought-iron lanterns, glowing caldera hearth & sideboard, ruby mineral bins!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, 17, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, STONE_DIAMOND_FLOOR, 8, fy0, 16, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Rich crimson & Nordic velvet carpets (harmonizing with crimson-obsidian masonry, ZERO yellow sticker!)
    _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, 'nordic', 2, 9, 7, 14, z=1, mask=floor)
    _put_rug(L, SHER_RUG, 17, 9, 22, 13, z=1, mask=floor)

    # Vaulted crimson-obsidian masonry back wall: red windows, matched stone banners, warm tapestries!
    _put_grid_force(L, HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_PORTRAIT, 5, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    _put_grid_force(L, TAPESTRY_GOLD, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_RED_WIN, 13, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Recessed Spotless Quarry-Slate Desk flanked cleanly by Wrought-Iron Lanterns!
    _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='fern')
    _put_pair_prop(L, GOTHIC_LANTERN, 8, 6)
    _put_pair_prop(L, GOTHIC_LANTERN, 16, 6)

    # West Caldera Hearth Alcove: glowing furnace + kettle stove + crimson lamp + dark leather sofa!
    _put_pair_prop(L, FURNACE_HEARTH, 2, 5)
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 3, 5)
    _put_pair_prop(L, GOTHIC_LANTERN, 5, 5)
    _put_pair_prop(L, CRIMSON_LAMP, 6, 5)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, NORDIC_RUG_4[1][1], 3, 9, 3, 2)
    _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 12, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
    _put_pair_prop(L, GOTHIC_LANTERN, 1, 10)
    _put_pair_prop(L, PLANTS['fern'], 7, 13)

    # East Hearthguild Mineral & Lantern Hall: ruby ore bins + bookcase + forge study table + sconces!
    _put_grid_force(L, ORE_RUBY, 19, 6, z_rows=(2, 1))
    _put_grid_force(L, ORE_GOLD, 21, 6, z_rows=(2, 1))
    _fill_rug_under(L, SHER_RUG[1][1], 21, 9, 2, 3)
    _put_grid_force(L, MAHOGANY_BOOKCASE, 21, 9, z_rows=(2, 2, 1))
    _put_coffee_table(L, 18, 10, rug_fill_tile=SHER_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, GOTHIC_LANTERN, 23, 5)
    _put_pair_prop(L, GOTHIC_LANTERN, 17, 13)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_apothecary_marsh(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """221 Mirefen — Quiet Candlelit Herbalist & Apothecary Infirmary (21x16).
    Dark gothic stone-brick, alpha-clean gothic windows & portrait, real Apothecary Blackboard,
    NW-offset Antumbra desk, East Herbalist Potion-Vial Dispensary & SW Wormwood Tea Hearth!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']

    _put_9slice(L, ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, 12, fy0, 19, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, SHER_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, BROWN_WOVEN_RUG, 2, 9, 7, 12, z=1, mask=floor)

    # Alpha-Clean Gothic Casement Window, Framed Portrait, Matched Stone Banners & Apothecary Blackboard!
    _put_grid_force(L, PILASTER_STONE_L, 1, 1, z_rows=(1, 1))
    _put_grid_force(L, GOTHIC_WINDOW, 6, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_R, 9, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_PORTRAIT, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, APOTH_BLACKBOARD, 17, 2, z_rows=(1,))
    _place_wall_media(L, anc, cfg)

    # NW-Offset Spotless Antumbra Navy-Silver Apothecary Desk (x=2..8, y=5)
    _paint_healing_sanctuary(L, ts, anc, 'navy', counter_cells, shadow_casters, plant_key='fern')
    _put_pair_prop(L, GOTHIC_LANTERN, 1, 5)

    # East Herbalist Dispensary: dark apothecary tincture hutch + herb bottle shelves + reagent vial table!
    _put_grid_force(L, APOTH_HUTCH, 17, 4, z_rows=(2, 1, 1))
    _put_grid_force(L, PANTRY_BOTTLES, 14, 4, z_rows=(2, 1))
    _put_coffee_table(L, 16, 9, props=[(0, 0, 3166), (1, 0, 3175)])   # Test-tube rack + glowing purple potion flask!
    _put_pair_prop(L, GOTHIC_LANTERN, 19, 8)
    _put_pair_prop(L, PLANTS['fern'], 19, 11)
    _put_pair_prop(L, GOTHIC_LANTERN, 13, 12)
    shadow_casters.extend([('top', x, 7) for x in (17, 18, 19)])

    # SW Wormwood Tea Hearth & Quiet Infirmary Bench
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 8)
    _put_pair_prop(L, PLANTS['fern'], 1, 11)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 3, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    _put_pair_prop(L, GOTHIC_LANTERN, 6, 11)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_gothic_sanctuary(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """381 Gravenmoor — Bespoke Gothic Candlelit Sanctuary (21x16).
    Dark slate-granite vaulted walls, tall gothic lancet windows & portraits, center-north
    Antumbra deep-navy & silver sanctuary desk flanked by gothic lanterns, West Mourner's Hearth,
    Grandfather Clock & dark-leather rest alcove, East Candlelit Vigil Library & Wardens' Circular!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    # Cool alpine-slate central nave + dark charcoal side wings & vestibule
    _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 6, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, 14, fy0, 19, fy1, z=0, mask=floor)
    _put_9slice(L, ALPINE_SLATE, 7, fy0, 13, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized crimson velvet center runner + Antumbra silver-slate diamond wing rugs (ZERO yellow stickers!)
    _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 2, 8, 6, 12, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 15, 9, 18, 12, z=1, mask=floor)

    # Vaulted gothic stone-brick back wall: alpha-clean gothic windows, portrait, matched banners & media!
    _put_grid_force(L, GOTHIC_WINDOW, 1, 1, z_rows=(1, 1))
    _put_grid_force(L, GOTHIC_PORTRAIT, 3, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, GOTHIC_WINDOW, 11, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Center-North Spotless Antumbra Navy-Silver Healing Sanctuary (x=7..13, y=5) flanked by Gothic Lanterns!
    _paint_healing_sanctuary(L, ts, anc, 'navy', counter_cells, shadow_casters, plant_key='fern')
    _put_pair_prop(L, GOTHIC_LANTERN, 6, 5)
    _put_pair_prop(L, GOTHIC_LANTERN, 14, 5)

    # West Wing: Warm Mourner's Hearth Stove, Tall Grandfather Clock, Dark-Leather Rest Sofa & Candle Tea Table!
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 5)
    _put_grid_force(L, GRANDFATHER_CLOCK, 4, 3, z_rows=(2, 2, 1))
    _put_pair_prop(L, PLANTS['fern'], 1, 7)
    _put_pair_prop(L, GOTHIC_LANTERN, 1, 10)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 2, 8, 3, 2)
    _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    _put_coffee_table(L, 2, 11, rug_fill_tile=SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    shadow_casters.extend([('top', x, rb0[1] + 1) for x in (2, 3, 4)])

    # East Wing: Candlelit Vigil Archive (Mahogany Bookcase, Scholar Desk, Lanterns, Wardens' Circular Easel!)
    _put_grid_force(L, MAHOGANY_BOOKCASE, 17, 6, z_rows=(2, 2, 1))
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 17, 10, 2, 2)
    _put_grid_force(L, SCHOLAR_DESK_A, 17, 10, z_rows=(1, 1))
    _ensure_solid_cells(L, ts, [(17, 11), (18, 11)])
    _put_pair_prop(L, GOTHIC_LANTERN, 19, 10)
    _put_pair_prop(L, PLANTS['fern'], 19, 12)
    _put_pair_prop(L, GOTHIC_LANTERN, 14, 12)
    shadow_casters.extend([('top', x, 9) for x in (17, 18, 19)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_mining_guild(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant='ironreach', hearth_override=None):
    """261 Ironreach (NW Mahogany Guild Desk, Steel Lockers, Assay Workbench & Ore Bins)
    & 361 Cragholm (Center Recessed Quarry-Slate Apse, Crystal-Seam Ore Gallery & Lamp-Runners' Lanterns)!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    if variant == 'cragholm':
        # 361 Cragholm: Cohesive quarry diamond-stone atrium + dark charcoal wings + terracotta/brown woven rugs!
        _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 17, fy0, 23, fy1, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, 8, fy0, 16, fy1, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        _put_rug(L, BROWN_WOVEN_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic', 2, 9, 7, 14, z=1, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, 17, 9, 22, 13, z=1, mask=floor)

        _put_grid_force(L, HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 5, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 10, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_RED_WIN, 13, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # Center-North Recessed Quarry-Slate Desk flanked cleanly by Wrought-Iron Lanterns!
        _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='parlor')
        _put_pair_prop(L, GOTHIC_LANTERN, 8, 6)
        _put_pair_prop(L, GOTHIC_LANTERN, 16, 6)

        # West Miners' Stove & Ginger-Tea Lounge (matches Caravaneer & Rest Bench dialogue!)
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 7)
        _put_grid_force(L, GRANDFATHER_CLOCK, 5, 4, z_rows=(2, 2, 1))
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, NORDIC_RUG_4[1][1], 3, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_coffee_table(L, 3, 12, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
        _put_grid_force(L, SHER_BOOKCASE, 2, 4, z_rows=(2, 1, 1))
        _put_pair_prop(L, BRASS_LAMP, 1, 10)

        # East Crystal Seam & Lamp-Keepers' Gallery (ruby & sapphire crystal ore bins + geologist cases + assay workbench!)
        _put_grid_force(L, ORE_RUBY, 19, 6, z_rows=(2, 1))
        _put_grid_force(L, ORE_SAPPHIRE, 21, 6, z_rows=(2, 1))
        _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 18, 9, 5, 3)
        _put_grid_force(L, FOSSIL_CASE_A, 18, 9, z_rows=(2, 1))
        _put_grid_force(L, ASSAY_WORKBENCH, 21, 10, z_rows=(2, 1))
        _put_pair_prop(L, GOTHIC_LANTERN, 23, 5)
        _put_pair_prop(L, GOTHIC_LANTERN, 17, 13)

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 4077
        L[1, vy, cx + 2] = 4077
    else:
        # 261 Ironreach: Asymmetric NW-Offset Mahogany Guild Desk + East Miners' Steel Lockers, Workbench & Ore Bins!
        _put_9slice(L, ALPINE_SLATE, 1, fy0, 23, fy1, z=0, mask=floor)
        _put_oak_floor(L, 1, 9, 9, fy1, mask=floor)
        _put_9slice(L, ALPINE_SLATE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, ALPINE_SLATE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

        _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, SHER_RUG, 2, 10, 7, 14, z=1, mask=floor)

        _put_grid_force(L, HOTEL_RED_WIN, 1, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_PORTRAIT, 19, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_RED_WIN, 21, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)

        # NW-Offset Spotless Mahogany Guild Desk (x=4..10, y=6) anchored flush into y=2!
        _paint_healing_sanctuary(L, ts, anc, 'mahogany', counter_cells, shadow_casters, plant_key='parlor')
        _put_grid_force(L, GRANDFATHER_CLOCK, 1, 4, z_rows=(2, 2, 1))

        # SW Off-Duty Miners' Kettle Stove & Leather Sofa Lounge!
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 9)
        _put_pair_prop(L, BRASS_LAMP, 1, 12)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, SHER_RUG[1][1], 3, 11, 3, 2)
        _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
        _put_coffee_table(L, 3, 14, rug_fill_tile=SHER_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
        _put_pair_prop(L, PLANTS['parlor'], 8, 13)

        # East Miners' Assay & Tool Bay: Real Steel Shift Lockers + Timber Assay Workbench + Iron & Quartz Ore Bins!
        _put_grid_force(L, LOCKERS_3, 20, 4, z_rows=(2, 1))
        _put_grid_force(L, ASSAY_WORKBENCH, 19, 8, z_rows=(2, 1))
        _put_grid_force(L, ORE_GOLD, 19, 12, z_rows=(2, 1))
        _put_grid_force(L, ORE_QUARTZ, 21, 12, z_rows=(2, 1))
        _put_pair_prop(L, BRASS_LAMP, 17, 6)
        _put_pair_prop(L, PLANTS['parlor'], 23, 9)

        bx, by = anc['board']
        _put_tf(L, 'easel1', bx, by - 1)
        L[1, vy, cx - 2] = 4077
        L[1, vy, cx + 2] = 4077


def _decorate_zenith_modern(L, floor, ts, anc, cfg, counter_cells, shadow_casters):
    """182 Lumen City — Sleek Modern High-Tech Zenith Atrium (25x18).
    Blue-steel & wide glass panes, symmetric modern glass counter (2992..2995) with steel rails,
    Holographic News Wall, wall-backed East Gale Post & Digital Transit Bay (NO floating mini-mart!),
    AND Interlude I WAKE (7,6) + all 4 neighbors 100% open & unobstructed!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    # Sleek Steel-Slate Grid wings + Luminous Pearl-Glass Concourse + Silver-Slate Diamond Carpets!
    _put_9slice(L, STEEL_SLATE_FLOOR, 1, fy0, 7, fy1, z=0, mask=floor)
    _put_9slice(L, STEEL_SLATE_FLOOR, 17, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, PEARL_GLASS_FLOOR, 8, fy0, 16, fy1, z=0, mask=floor)
    _put_9slice(L, PEARL_GLASS_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, PEARL_GLASS_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, SILVER_DIAMOND_CARPET, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 2, 9, 7, 14, z=1, mask=floor)

    # Wide Modern Glass Panes + Glowing Zenith Holographic News Wall (sc_x=20 -> 19..21, 1..2)!
    _put_grid_force(L, GLASS_WIN_L, 5, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, MODERN_WIN_2X2, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, MODERN_WIN_2X2, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg, use_holo=True)

    # Center-North Symmetric Spotless Modern Glass Counter (2992..2995) + Blue-Steel Vertical Rails!
    _paint_healing_sanctuary(L, ts, anc, 'modern_glass', counter_cells, shadow_casters, pier_kind='glass', plant_key='modern_a')
    _put_pair_prop(L, PLANTS['modern_a'], 8, 5)
    _put_pair_prop(L, PLANTS['modern_b'], 16, 5)

    # West Modern Concourse Lounge — KEEP (7,6) + (7,5),(7,7),(6,6),(8,6) 100% OPEN FOR INTERLUDE I WAKE!
    _put_pair_prop(L, PLANTS['modern_a'], 1, 4)
    _put_grid_force(L, MODERN_CREDENZA, 2, 4, z_rows=(2, 1))
    _put_pair_prop(L, PLANTS['modern_b'], 1, 7)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 3, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 13, rug_fill_tile=SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, BRASS_LAMP, 1, 11)
    _put_pair_prop(L, PLANTS['modern_b'], 8, 13)

    # East Wall-Backed Zenith Digital Transit & Gale Post Service Bay (flush to walls — ZERO floating mini-mart!)
    _put_grid_force(L, DIGI_CONSOLE, 19, 4, z_rows=(1, 1))
    _put_grid_force(L, MODERN_CREDENZA, 21, 9, z_rows=(2, 1))
    _put_grid_force(L, MODERN_VENDING, 22, 12, z_rows=(2, 1))
    _put_pair_prop(L, PLANTS['modern_a'], 18, 13)
    _put_pair_prop(L, BRASS_LAMP, 19, 13)
    shadow_casters.extend([('top', x, 6) for x in range(19, 24)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_skyport_lounge(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """321 Skyreach — High-Altitude Sky-Port Lounge (25x18).
    Panoramic sky-glass & arched windows, royal sapphire-rose desk, Giant Flight-Chart Table,
    Brass World Globe, and Grounded Porter's warm stove & library nook!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    _put_9slice(L, BLUE_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
    _put_9slice(L, BLUE_STONE, 17, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, PEARL_GLASS_FLOOR, 8, fy0, 16, fy1, z=0, mask=floor)
    _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, BLUE_MARITIME_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, BLUE_MARITIME_RUG, 2, 9, 7, 14, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 18, 7, 22, 13, z=1, mask=floor)

    # Wide Panoramic Sky-Deck Glass & Arched Windows + Identical Flanking Gold Banners!
    _put_grid_force(L, GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, ARCH_WIN_BLUE, 6, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, ARCH_WIN_BLUE, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, WALL_PAINTING_LAND, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_R, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Center-North Spotless Royal Rose-Trimmed Blue Desk (x=9..15, y=6) anchored flush into y=2!
    _paint_healing_sanctuary(L, ts, anc, 'royal_rose', counter_cells, shadow_casters, plant_key='ficus')
    _put_pair_prop(L, PLANTS['ficus'], 8, 5)
    _put_pair_prop(L, PLANTS['ficus'], 16, 5)

    # West Grounded Porter's Hearth & Sky-View Lounge (matches Porter's warm tea stove dialogue!)
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 2, 6)
    _put_pair_prop(L, BRASS_LAMP, 1, 6)
    _put_grid_force(L, SHER_BOOKCASE, 4, 4, z_rows=(2, 1, 1))
    _put_pair_prop(L, BRASS_LAMP, 7, 6)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, BLUE_MARITIME_RUG[1][1], 3, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 13, rug_fill_tile=BLUE_MARITIME_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
    _put_pair_prop(L, COAT_STAND, 6, 13)

    # East Airship Navigation & Gale Post Salon: Giant Flight-Chart Table cleanly inside carpet + World Globe!
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 8, 3, 2)
    _put_grid_force(L, CHART_TABLE, 19, 8, z_rows=(1, 1))
    _put_pair_prop(L, WORLD_GLOBE, 23, 7)
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 11, 2, 2)
    _put_grid_force(L, SCHOLAR_DESK_B, 19, 11, z_rows=(1, 1))
    _ensure_solid_cells(L, ts, [(19, 12), (20, 12)])
    _put_pair_prop(L, BRASS_LAMP, 17, 11)
    _put_pair_prop(L, PLANTS['ficus'], 23, 11)
    shadow_casters.extend([('top', x, 10) for x in (19, 20, 21)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_antumbra_marble(L, floor, ts, anc, cfg, counter_cells, shadow_casters):
    """341 Lucent — Serene Antumbra Marble Athenaeum Sanctuary (25x18).
    Chamfered classical marble sanctuary, tall arched clerestory windows, refined dark silver-slate
    diamond carpets (ZERO yellow sticker, ZERO toy-blue medallion!), deep navy-silver counter,
    East Hushed Athenaeum Library, and West Scholar Reflection Alcove (Antique Piano + Rest Bench)!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    # Pure luminous white marble floor throughout + refined silver-slate diamond carpets!
    _put_9slice(L, CLEAN_WHITE_MARBLE, 1, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Refined monochrome Antumbra silver-slate carpets (ZERO bright yellow/blue clashing decals!)
    _put_rug(L, SILVER_DIAMOND_CARPET, cx - 2, 9, cx + 2, 13, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, cx - 1, 14, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 2, 9, 7, 14, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 17, 7, 22, 13, z=1, mask=floor)

    # Classical arched clerestory windows, portraits & identical matched gold banners flanking the counter!
    _put_grid_force(L, ARCH_WIN_BLUE, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_PORTRAIT, 5, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, ARCH_WIN_BLUE, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, ARCH_WIN_BLUE, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_R, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Center-North Spotless Antumbra Deep-Navy & Silver Counter (x=9..15, y=6) anchored flush into y=2!
    _paint_healing_sanctuary(L, ts, anc, 'navy', counter_cells, shadow_casters, plant_key='ficus')
    _put_pair_prop(L, SILVER_CHALICE_LAMP, 8, 5)
    _put_pair_prop(L, SILVER_CHALICE_LAMP, 16, 5)

    # West Scholar Reflection & Tribunal Rest Alcove (Antique Mahogany Piano + Scholar Rest Bench + Marble Bust!)
    _put_grid_force(L, ANTIQUE_PIANO, 2, 5, z_rows=(2, 1, 1))
    _put_pair_prop(L, MARBLE_BUST, 6, 5)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 3, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 13, rug_fill_tile=SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, BRASS_LAMP, 1, 11)
    _put_pair_prop(L, PLANTS['ficus'], 8, 13)

    # East Hushed Athenaeum Library Wing (Towering Mahogany Bookcases + Twin Scholar Desks cleanly over carpet!)
    _put_grid_force(L, MAHOGANY_BOOKCASE, 20, 4, z_rows=(2, 2, 1))
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 8, 2, 2)
    _put_grid_force(L, SCHOLAR_DESK_A, 19, 8, z_rows=(1, 1))
    _ensure_solid_cells(L, ts, [(19, 9), (20, 9)])
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 19, 11, 2, 2)
    _put_grid_force(L, SCHOLAR_DESK_B, 19, 11, z_rows=(1, 1))
    _ensure_solid_cells(L, ts, [(19, 12), (20, 12)])
    _put_pair_prop(L, PLANTS['ficus'], 23, 6)
    _put_pair_prop(L, MARBLE_BUST, 23, 10)
    _put_pair_prop(L, BRASS_LAMP, 17, 14)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_clockwork_foundry(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """401 Cogsworth — Bespoke Clockwork Brass & Drafting Guild PC (25x18).
    NE-offset quarry-slate desk (opposite of 261 Ironreach's NW mahogany desk!), West Brass Drafting
    & Steam-Meter Workshop (Workbench, Steel Lockers, World Globe, Chart Table, Grandfather Clock),
    SE Warm Kettle Lounge & Dark-Leather Sofa!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    _put_9slice(L, STEEL_SLATE_FLOOR, 1, fy0, 12, fy1, z=0, mask=floor)
    _put_oak_floor(L, 13, fy0, 23, fy1, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, BROWN_WOVEN_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, HOTEL_CRIMSON_RUG, 17, 10, 22, 14, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 2, 8, 7, 13, z=1, mask=floor)

    _put_grid_force(L, HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_PORTRAIT, 15, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_R, c_x1 + 1, 1, z_rows=(1, 1))
    _put_grid_force(L, HOTEL_RED_WIN, 22, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # NE-Offset Recessed Quarry-Slate Foundry Desk (x=14..20, y=6)
    _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='parlor')
    _put_pair_prop(L, BRASS_LAMP, 22, 5)
    _put_pair_prop(L, COAT_STAND, 23, 7)

    # West Clockwork Drafting & Meter Bay (Lockers, Mining Workbench, Grandfather Clock, Chart Table, World Globe!)
    _put_grid_force(L, LOCKERS_3, 1, 4, z_rows=(2, 1))
    _put_grid_force(L, GRANDFATHER_CLOCK, 5, 3, z_rows=(2, 2, 1))
    _put_grid_force(L, MINING_WORKBENCH, 1, 7, z_rows=(2, 1))
    _put_pair_prop(L, WORLD_GLOBE, 5, 8)
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 3, 10, 3, 2)
    _put_grid_force(L, CHART_TABLE, 3, 10, z_rows=(1, 1))
    _put_grid_force(L, ORE_GOLD, 1, 12, z_rows=(2, 1))
    _put_pair_prop(L, BRASS_LAMP, 7, 13)
    shadow_casters.extend([('top', x, 12) for x in (3, 4, 5)])

    # SE Shift-Engineers' Kettle Stove & Leather Sofa Alcove
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 23, 11)
    _put_pair_prop(L, BRASS_LAMP, 23, 14)
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, HOTEL_CRIMSON_RUG[1][1], 18, 11, 3, 2)
    _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    _put_coffee_table(L, 18, 14, rug_fill_tile=HOTEL_CRIMSON_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, PLANTS['parlor'], 16, 13)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_noir_velvet_vault(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """421 Underveil — Moody Noir Subterranean Velvet Lounge PC (25x18).
    NW-offset Antumbra navy-silver desk (breaking 100% clone with 241 Cindervault!), SW Whisper-Courier
    Archive & Grandfather Clock, East Crimson-Velvet Salon with Antique Piano & Gothic Lantern Pools!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 11, fy1, z=0, mask=floor)
    _put_9slice(L, ALPINE_SLATE, 12, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 10, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, SILVER_DIAMOND_CARPET, 2, 9, 8, 14, z=1, mask=floor)
    _put_rug(L, HOTEL_CRIMSON_RUG, 17, 8, 22, 14, z=1, mask=floor)

    _put_grid_force(L, GOTHIC_WINDOW, 1, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    _put_grid_force(L, GOTHIC_PORTRAIT, 16, 1, z_rows=(1, 1))
    _put_grid_force(L, GOTHIC_WINDOW, 21, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # NW-Offset Spotless Antumbra Navy-Silver Desk (x=4..10, y=6)
    _paint_healing_sanctuary(L, ts, anc, 'navy', counter_cells, shadow_casters, plant_key='fern')
    _put_pair_prop(L, GOTHIC_LANTERN, 2, 5)
    _put_pair_prop(L, GOTHIC_LANTERN, 11, 6)

    # SW Whisper-Courier Study & Hearth (Bookcase, Scholar Desk, Grandfather Clock, Kettle Stove!)
    _put_grid_force(L, GRANDFATHER_CLOCK, 1, 8, z_rows=(2, 2, 1))
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 12)
    _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 3, 10, 2, 2)
    _put_grid_force(L, SCHOLAR_DESK_A, 3, 10, z_rows=(1, 1))
    _ensure_solid_cells(L, ts, [(3, 11), (4, 11)])
    _put_grid_force(L, MAHOGANY_BOOKCASE, 3, 13, z_rows=(2, 2, 1))
    _put_pair_prop(L, GOTHIC_LANTERN, 8, 13)

    # East Crimson-Velvet Noir Salon (Antique Piano, Apothecary Hutch, Dark-Leather Booth & Lanterns!)
    _put_grid_force(L, ANTIQUE_PIANO, 20, 4, z_rows=(2, 1, 1))
    _put_grid_force(L, APOTH_HUTCH, 17, 4, z_rows=(2, 1, 1))
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, HOTEL_CRIMSON_RUG[1][1], 18, 10, 3, 2)
    _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    _put_coffee_table(L, 18, 13, rug_fill_tile=HOTEL_CRIMSON_RUG[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
    _put_pair_prop(L, GOTHIC_LANTERN, 23, 10)
    _put_pair_prop(L, PLANTS['fern'], 23, 13)
    shadow_casters.extend([('top', x, rb0[1] + 1) for x in range(18, 21)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_dragon_citadel(L, floor, ts, anc, cfg, counter_cells, shadow_casters, hearth_override=None):
    """461 Wyrmrest — Flagship Gym 18 Dragon-Citadel Sanctuary PC (25x18).
    Promoted from minor-town 21x16 clone to grand 25x18 obsidian-and-crimson summit hall:
    recessed quarry-slate altar desk flanked by tall gold banners & crimson lanterns,
    West Dragon-Rider Double Hearth & Strategy Chart Table, East Wyrm-Fossil Reliquary & Archive!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    c_x0, c_x1 = anc['counter_xs']

    _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, 17, fy0, 23, fy1, z=0, mask=floor)
    _put_9slice(L, STONE_DIAMOND_FLOOR, 8, fy0, 16, fy1, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, HOTEL_CRIMSON_RUG, cx - 2, 9, cx + 2, 13, z=1, mask=floor)
    _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 14, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, TERRACOTTA_CARAVAN_RUG, 2, 9, 7, 13, z=1, mask=floor)
    _put_rug(L, TERRACOTTA_CARAVAN_RUG, 17, 9, 22, 13, z=1, mask=floor)

    _put_grid_force(L, HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    _put_grid_force(L, TAPESTRY_GOLD, 5, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_L, c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, TAPESTRY_GOLD, 10, 1, z_rows=(1, 1))
    _put_grid_force(L, TAPESTRY_GOLD, 13, 1, z_rows=(1, 1))
    _put_grid_force(L, BANNER_GOLD_R, c_x1 + 1, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    # Center-North Recessed Obsidian Quarry-Slate Sanctuary flanked by Crimson & Gothic Lanterns
    _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='fern')
    _put_pair_prop(L, CRIMSON_LAMP, 8, 6)
    _put_pair_prop(L, CRIMSON_LAMP, 16, 6)

    # West Dragon-Rider Hearth & Flight-Strategy Wing
    _put_pair_prop(L, FURNACE_HEARTH, 2, 5)
    _put_pair_prop(L, hearth_override or STOVE_KETTLE, 3, 5)
    _put_pair_prop(L, WORLD_GLOBE, 5, 5)
    _put_grid_force(L, CHART_TABLE, 2, 7, z_rows=(1, 1))
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, TERRACOTTA_CARAVAN_RUG[1][1], 3, 11, 3, 2)
    _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
    _put_pair_prop(L, GOTHIC_LANTERN, 1, 11)
    _put_pair_prop(L, GOTHIC_LANTERN, 7, 13)
    shadow_casters.extend([('top', x, 9) for x in (2, 3, 4)])

    # East Wyrm-Lore Reliquary & Trophy Gallery (Fossils, Ruby Ore, Tall Mahogany Archive!)
    _put_grid_force(L, FOSSIL_RAPTOR, 19, 5, z_rows=(2, 1))
    _put_grid_force(L, FOSSIL_PLESIO, 21, 5, z_rows=(2, 1))
    _put_grid_force(L, ORE_RUBY, 17, 6, z_rows=(2, 1))
    _fill_rug_under(L, TERRACOTTA_CARAVAN_RUG[1][1], 19, 9, 3, 3)
    _put_grid_force(L, MAHOGANY_BOOKCASE, 19, 9, z_rows=(2, 2, 1))
    _put_pair_prop(L, CRIMSON_LAMP, 23, 9)
    _put_pair_prop(L, GOTHIC_LANTERN, 18, 13)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_seaside_hearth(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant=None, hearth_override=None):
    """101 Ferrow's Landing & 731 Anchorhold — Full-Bleed 21x16 Seaside Hearth & Dockhouse PC!
    Zero black void, NW-offset harbor desk, NE Maritime Chart & Tackle Nook, SW Hearth Stove!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']
    is_anchor = (variant == 'anchorhold')

    if is_anchor:
        _put_9slice(L, ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
        _put_oak_floor(L, 12, 8, 19, fy1, mask=floor)
    else:
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, BLUE_STONE, 12, fy0, 19, 7, z=0, mask=floor)
    _put_9slice(L, BLUE_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, BLUE_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, HOTEL_CRIMSON_RUG if not is_anchor else BLUE_MARITIME_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, BLUE_MARITIME_RUG if not is_anchor else 'nordic', 13, 9, 18, 12, z=1, mask=floor)

    _put_grid_force(L, SEA_DRAPE_WIN, 1, 1, z_rows=(1, 1))
    _put_grid_force(L, WALL_PAINTING_SEA, 7, 1, z_rows=(1, 1))
    _put_grid_force(L, SEA_CURT_WIN, 15, 1, z_rows=(1, 1))
    _put_grid_force(L, PILASTER_TIMBER, 19, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    _paint_healing_sanctuary(
        L, ts, anc, 'mahogany' if is_anchor else 'wood',
        counter_cells, shadow_casters, plant_key='parlor',
    )
    _put_pair_prop(L, COAT_STAND, 1, 5)
    _put_pair_prop(L, FISHING_RODS, 2, 5)

    # NE Maritime Chart & Tackle Bay
    _put_grid_force(L, CHART_TABLE, 14, 5, z_rows=(1, 1))
    _put_grid_force(L, LIFE_RING, 18, 4, z_rows=(1, 1))
    if is_anchor:
        _put_pair_prop(L, WORLD_GLOBE, 19, 6)
        _put_grid_force(L, ASSAY_WORKBENCH, 1, 8, z_rows=(2, 1))
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 11)
        _put_pair_prop(L, BLUE_BARREL, 6, 12)
    else:
        _put_pair_prop(L, FISHING_RODS, 19, 6)
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 8)
        _put_grid_force(L, SHER_BOOKCASE, 2, 8, z_rows=(2, 1, 1))
        _put_pair_prop(L, WOOD_BARREL, 1, 11)
        _put_pair_prop(L, PLANTS['fern'], 6, 12)

    # SE Cozy Sea-Traveler Bench & Tea Table
    rb0 = anc['rest_bench'][0]
    _fill_rug_under(L, (BLUE_MARITIME_RUG if not is_anchor else NORDIC_RUG_4)[1][1], 14, 9, 3, 2)
    _put_sofa_solid(L, ts, WOOD_BENCH if not is_anchor else SOFA_GREY, rb0[0], rb0[1])
    _put_coffee_table(L, 14, 12, rug_fill_tile=(BLUE_MARITIME_RUG if not is_anchor else NORDIC_RUG_4)[1][1],
                      props=[(0, 0, 3428), (1, 0, 4528)])
    _put_pair_prop(L, BRASS_LAMP, 19, 10)
    _put_pair_prop(L, PLANTS['parlor'], 18, 12)
    shadow_casters.extend([('top', x, 7) for x in (14, 15, 16)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


def _decorate_weavers_conservatory(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant=None, hearth_override=None):
    """121 Briarwick, 691 Lanternroot & 851 Mothwell — Full-Bleed 21x16 Woodland/Botanical Lodge PC!
    NE-offset desk, Shoji Blossom & Bonsai, West Garden/Lantern Lounge!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']

    if variant == 'lanternroot':
        _put_9slice(L, ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
        _put_wing_floor(L, 'glass', 1, fy0, 7, 8, mask=floor)
    elif variant == 'mothwell':
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 7, fy1, z=0, mask=floor)
    else:
        # 121 Briarwick: warm cedar oak + emerald glass conservatory bay
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_wing_floor(L, 'glass', 1, fy0, 6, fy1, mask=floor)

    _put_9slice(L, SAGE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, SAGE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    _put_rug(L, EMERALD_MOSS_RUG if variant != 'mothwell' else SHER_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
    _put_rug(L, SHER_RUG if variant != 'lanternroot' else BROWN_WOVEN_RUG, 2, 9, 7, 12, z=1, mask=floor)

    _put_grid_force(L, SHOJI_BLOSSOM, 11, 1, z_rows=(1, 1))
    _put_grid_force(L, GLASS_WIN_L, 16, 1, z_rows=(1, 1))
    _put_grid_force(L, CABIN_WIN, 4, 1, z_rows=(1, 1))
    _place_wall_media(L, anc, cfg)

    ctr_key = 'emerald_recessed' if variant == 'lanternroot' else 'mahogany'
    _paint_healing_sanctuary(L, ts, anc, ctr_key, counter_cells, shadow_casters, plant_key='parlor')
    _put_grid_force(L, BONSAI, 18, 4, z_rows=(2, 1))
    _put_pair_prop(L, PLANTS['fern'], 19, 7)

    # West Hero Zone (distinct per town!)
    if variant == 'briarwick':
        # Dedicated Gale Post Writing Desk at (5..6, 5..6) so Gale Post desk event sits cleanly on (5,6)!
        _put_grid_force(L, FLOWER_CART, 1, 4, z_rows=(2, 1))
        _put_grid_force(L, SCHOLAR_DESK_A, 5, 5, z_rows=(1, 1))
        _ensure_solid_cells(L, ts, [(5, 6), (6, 6)])
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 7)
        _put_grid_force(L, FLOWERBED_2X2, 13, 12, z_rows=(1, 1))
    elif variant == 'lanternroot':
        _put_grid_force(L, INDOOR_TREE_3X3, 1, 4, z_rows=(2, 1, 1))
        _put_pair_prop(L, GOTHIC_LANTERN, 5, 5)
        _put_pair_prop(L, GOTHIC_LANTERN, 7, 11)
        _put_grid_force(L, FLOWERBED_2X2, 13, 12, z_rows=(1, 1))
        _put_pair_prop(L, GOTHIC_LANTERN, 19, 10)
    else:
        # Mothwell: Naturalist Specimen Cases & Apothecary Hutch + Warm Lanterns
        _put_grid_force(L, FOSSIL_CASE_A, 1, 4, z_rows=(2, 1))
        _put_grid_force(L, FOSSIL_CASE_B, 4, 4, z_rows=(2, 1))
        _put_grid_force(L, APOTH_HUTCH, 17, 7, z_rows=(2, 1, 1))
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 7)

    rb0 = anc['rest_bench'][0]
    rug_c = (SHER_RUG if variant != 'lanternroot' else BROWN_WOVEN_RUG)[1][1]
    _fill_rug_under(L, rug_c, 3, 9, 3, 2)
    _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
    _put_coffee_table(L, 3, 12, rug_fill_tile=rug_c, props=[(0, 0, 3428), (1, 0, 4541)])
    _put_pair_prop(L, BRASS_LAMP, 1, 10)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_onsen_pavilion(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant='scaldwater', hearth_override=None):
    """651 Scaldwater (Thermal Onsen Bath-Lodge), 671 Glasswake (Harbor Glassworks),
    & 754 Glassmere (Lakeside Glass Sunroom) — 21x16!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']

    if variant == 'glassmere':
        # Center-north panoramic lake sunroom
        _put_9slice(L, PEARL_GLASS_FLOOR, 7, fy0, 13, fy1, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE, 1, fy0, 6, fy1, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE, 14, fy0, 19, fy1, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, BLUE_MARITIME_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, SILVER_DIAMOND_CARPET, 1, 9, 5, 12, z=1, mask=floor)
        _put_grid_force(L, GLASS_WIN_L, 4, 1, z_rows=(1, 1))
        _put_grid_force(L, GLASS_WIN_R, 11, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'blue', counter_cells, shadow_casters, plant_key='ficus')
        _put_grid_force(L, ANTIQUE_PIANO, 1, 4, z_rows=(2, 1, 1))
        _put_pair_prop(L, MARBLE_BUST, 5, 5)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 2, 9, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_grid_force(L, FOUNTAIN_3X3, 16, 5, z_rows=(1, 1, 1))
        _put_pair_prop(L, SILVER_CHALICE_LAMP, 19, 9)
        _put_pair_prop(L, PLANTS['ficus'], 19, 12)
        shadow_casters.extend([('top', x, 8) for x in (16, 17, 18)])
    else:
        # 651 Scaldwater & 671 Glasswake: NW-offset desk + East Sunken Water/Onsen Basin!
        is_glass = (variant == 'glasswake')
        _put_9slice(L, CLEAN_WHITE_MARBLE if not is_glass else PEARL_GLASS_FLOOR, 13, fy0, 19, fy1, z=0, mask=floor)
        _put_oak_floor(L, 1, fy0, 12, fy1, mask=floor)
        _put_9slice(L, BLUE_STONE if is_glass else STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, BLUE_STONE if is_glass else STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, BLUE_MARITIME_RUG if is_glass else SHER_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic' if not is_glass else SILVER_DIAMOND_CARPET, 2, 9, 6, 12, z=1, mask=floor)

        _put_grid_force(L, GLASS_WIN_L if is_glass else ARCH_WIN_BLUE, 1, 1, z_rows=(1, 1))
        if is_glass:
            _put_grid_force(L, GLASS_WIN_R, 14, 1, z_rows=(1, 1))
        else:
            _put_grid_force(L, TAPESTRY_GOLD, 15, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(
            L, ts, anc, 'modern_glass' if is_glass else 'slate_recessed',
            counter_cells, shadow_casters, pier_kind='glass' if is_glass else 'stone', plant_key='palm',
        )
        # SW Tea Hearth & Rest Bench
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 7)
        rb0 = anc['rest_bench'][0]
        rug_c = (NORDIC_RUG_4 if not is_glass else SILVER_DIAMOND_CARPET)[1][1]
        _fill_rug_under(L, rug_c, 3, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH if not is_glass else SOFA_GREY, rb0[0], rb0[1])
        _put_pair_prop(L, BRASS_LAMP, 1, 11)
        if is_glass:
            # 671 Glasswake: Blown-Glass Display Cases + Indoor Reflection Lily Basin!
            _put_grid_force(L, LILY_POND_4X3, 15, 5, z_rows=(1, 1, 1))
            _ensure_solid_cells(L, ts, [(x, y) for y in range(5, 8) for x in range(15, 19)])
            _put_grid_force(L, FOSSIL_CASE_A, 16, 10, z_rows=(2, 1))
            _put_grid_force(L, FOSSIL_CASE_B, 18, 10, z_rows=(2, 1))
            _put_pair_prop(L, PLANTS['palm'], 19, 5)
        else:
            # 651 Scaldwater: Thermal Soaking Bath-Pool + Apothecary Mineral Shelves!
            _put_grid_force(L, FOUNTAIN_3X3, 16, 5, z_rows=(1, 1, 1))
            _put_grid_force(L, PANTRY_BOTTLES, 17, 9, z_rows=(2, 1))
            _put_pair_prop(L, PLANTS['palm'], 19, 5)
            _put_pair_prop(L, BRASS_LAMP, 19, 11)
            shadow_casters.extend([('top', x, 8) for x in (16, 17, 18)])

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391


def _decorate_outpost_hall(L, floor, ts, anc, cfg, counter_cells, shadow_casters, variant='charwell', hearth_override=None):
    """Distinct 21x16 Regional Outpost Halls (631 Charwell, 711 Snowbriar, 751 Verdigris,
    771 Vigil, 831 Midstair, 871 Thornwatch, 891 Pilgrim's Rest) — ZERO shared template clones!
    """
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy, ey = anc['vestibule_y'], anc['exit_y']

    if variant == 'charwell':
        # NE-offset slate desk + West Charred-Timber Hearth Tavern & Stew Table
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 1, fy0, 7, 7, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, TERRACOTTA_CARAVAN_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, 2, 9, 7, 12, z=1, mask=floor)
        _put_grid_force(L, CABIN_WIN, 4, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 12, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_RED_WIN, 18, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='parlor')
        _put_pair_prop(L, FURNACE_HEARTH, 1, 5)
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 2, 5)
        _put_grid_force(L, TAVERN_TABLE, 4, 4, z_rows=(2, 1, 1))
        L[2, 5, 4] = 4537; L[2, 5, 5] = 4541
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 3, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_grid_force(L, PANTRY_SHELF_A, 18, 7, z_rows=(2, 1))
        _put_pair_prop(L, BRASS_LAMP, 1, 10)
    elif variant == 'verdigris':
        # NE-offset emerald conservatory desk + West Copper-Patina Botanist Assay Bench
        _put_9slice(L, SAGE_MARBLE, 1, fy0, 19, fy1, z=0, mask=floor)
        _put_9slice(L, ALPINE_SLATE, 1, fy0, 8, fy1, z=0, mask=floor)
        _put_9slice(L, SAGE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, SAGE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, EMERALD_MOSS_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, SILVER_DIAMOND_CARPET, 2, 9, 7, 12, z=1, mask=floor)
        _put_grid_force(L, GLASS_WIN_L, 12, 1, z_rows=(1, 1))
        _put_grid_force(L, ARCH_WIN_BLUE, 4, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'emerald_recessed', counter_cells, shadow_casters, pier_kind='timber', plant_key='ficus')
        _put_grid_force(L, ASSAY_WORKBENCH, 1, 5, z_rows=(2, 1))
        _put_grid_force(L, ORE_SAPPHIRE, 5, 5, z_rows=(2, 1))
        _put_pair_prop(L, TERRA_FICUS, 19, 5)
        _put_pair_prop(L, TERRA_FICUS, 1, 8)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 3, 9, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_grid_force(L, FLOWER_CART, 18, 8, z_rows=(2, 1))
    elif variant == 'snowbriar':
        # NW-offset mahogany lodge desk + East Roaring Double-Hearth Fireplace & Nordic Rugs (ZERO summer tree!)
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 14, fy0, 19, 6, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, SHER_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic', 13, 8, 18, 12, z=1, mask=floor)
        _put_grid_force(L, ARCH_WIN_BLUE, 1, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 15, 1, z_rows=(1, 1))
        _put_grid_force(L, CABIN_WIN, 19, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'mahogany', counter_cells, shadow_casters, plant_key='parlor')
        _put_pair_prop(L, COAT_STAND, 1, 5)
        _put_grid_force(L, TIMBER_SIDEBOARD, 1, 8, z_rows=(2, 1, 1))
        _put_pair_prop(L, FURNACE_HEARTH, 14, 5)
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 15, 5)
        _put_pair_prop(L, BRASS_LAMP, 19, 5)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, NORDIC_RUG_4[1][1], 14, 9, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_coffee_table(L, 14, 12, rug_fill_tile=NORDIC_RUG_4[1][1], props=[(0, 0, 3428), (1, 0, 4541)])
    elif variant == 'vigil':
        # NW-offset quarry-slate garrison desk + East Watchtower Tactical Map, Lockers & Banners
        _put_9slice(L, ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, 12, fy0, 19, fy1, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, DARK_CHARCOAL_STONE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, HOTEL_CRIMSON_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, HOTEL_CRIMSON_RUG, 13, 9, 18, 12, z=1, mask=floor)
        _put_grid_force(L, BANNER_GOLD_L, 2, 1, z_rows=(1, 1))
        _put_grid_force(L, BANNER_GOLD_R, 10, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_RED_WIN, 15, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'slate_recessed', counter_cells, shadow_casters, pier_kind='stone', plant_key='fern')
        _put_grid_force(L, LOCKERS_3, 17, 4, z_rows=(2, 1))
        _put_grid_force(L, CHART_TABLE, 13, 5, z_rows=(1, 1))
        _put_pair_prop(L, WORLD_GLOBE, 19, 7)
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 8)
        _put_pair_prop(L, GOTHIC_LANTERN, 1, 11)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, HOTEL_CRIMSON_RUG[1][1], 14, 9, 3, 2)
        _put_sofa_solid(L, ts, SOFA_BLK, rb0[0], rb0[1])
    elif variant == 'thornwatch':
        # NW-offset warm wood ranger-cabin desk + East Gear Crates, Workbench & Ranger Stove
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, 13, fy0, 19, 8, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, cx - 1, 9, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, 'nordic', 13, 9, 18, 12, z=1, mask=floor)
        _put_grid_force(L, CABIN_WIN, 1, 1, z_rows=(1, 1))
        _put_grid_force(L, WALL_PAINTING_LAND, 15, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'wood', counter_cells, shadow_casters, plant_key='parlor')
        _put_grid_force(L, MINING_WORKBENCH, 15, 4, z_rows=(2, 1))
        _put_grid_force(L, WOOD_CRATES, 18, 6, z_rows=(2, 1))
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 1, 8)
        _put_grid_force(L, SHER_BOOKCASE, 1, 10, z_rows=(2, 1, 1))
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, NORDIC_RUG_4[1][1], 14, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_pair_prop(L, BRASS_LAMP, 19, 11)
    elif variant == 'midstair':
        # Center-north stepped stone terrace dais + West Grandfather Clock & Tea Alcove + East Tavern Hall
        _put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
        _put_9slice(L, STONE_DIAMOND_FLOOR, 6, fy0, 14, 6, z=0, mask=floor)
        _put_9slice(L, ALPINE_SLATE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, ALPINE_SLATE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, TERRACOTTA_CARAVAN_RUG, cx - 1, 7, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, BROWN_WOVEN_RUG, 1, 9, 5, 12, z=1, mask=floor)
        _put_grid_force(L, PILASTER_STONE_L, 6, 1, z_rows=(1, 1))
        _put_grid_force(L, PILASTER_STONE_R, 14, 1, z_rows=(1, 1))
        _put_grid_force(L, ARCH_WIN_BLUE, 4, 1, z_rows=(1, 1))
        _put_grid_force(L, HOTEL_PORTRAIT, 11, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'mahogany', counter_cells, shadow_casters, plant_key='parlor')
        _put_grid_force(L, GRANDFATHER_CLOCK, 1, 4, z_rows=(2, 2, 1))
        _put_pair_prop(L, hearth_override or STOVE_KETTLE, 4, 5)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, BROWN_WOVEN_RUG[1][1], 2, 9, 3, 2)
        _put_sofa_solid(L, ts, WOOD_BENCH, rb0[0], rb0[1])
        _put_grid_force(L, TAVERN_TABLE, 16, 5, z_rows=(2, 1, 1))
        L[2, 6, 16] = 4537; L[2, 6, 17] = 4528
        _put_pair_prop(L, BRASS_LAMP, 19, 8)
    else:
        # 891 Pilgrim's Rest: Candlelit Marble Wayfarer Tea-Chapel (ZERO clone of 871 Thornwatch!)
        _put_9slice(L, CLEAN_WHITE_MARBLE, 1, fy0, 19, fy1, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
        _put_9slice(L, CLEAN_WHITE_MARBLE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)
        _put_rug(L, SILVER_DIAMOND_CARPET, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
        _put_rug(L, SILVER_DIAMOND_CARPET, 1, 9, 5, 12, z=1, mask=floor)
        _put_rug(L, BLUE_MARITIME_RUG, 15, 7, 19, 11, z=1, mask=floor)
        _put_grid_force(L, BANNER_GOLD_L, 6, 1, z_rows=(1, 1))
        _put_grid_force(L, BANNER_GOLD_R, 14, 1, z_rows=(1, 1))
        _put_grid_force(L, ARCH_WIN_BLUE, 4, 1, z_rows=(1, 1))
        _put_grid_force(L, TAPESTRY_GOLD, 11, 1, z_rows=(1, 1))
        _place_wall_media(L, anc, cfg)
        _paint_healing_sanctuary(L, ts, anc, 'navy', counter_cells, shadow_casters, plant_key='ficus')
        _put_pair_prop(L, SILVER_CHALICE_LAMP, 6, 5)
        _put_pair_prop(L, SILVER_CHALICE_LAMP, 14, 5)
        _put_grid_force(L, ANTIQUE_PIANO, 1, 4, z_rows=(2, 1, 1))
        _put_pair_prop(L, MARBLE_BUST, 5, 5)
        rb0 = anc['rest_bench'][0]
        _fill_rug_under(L, SILVER_DIAMOND_CARPET[1][1], 2, 9, 3, 2)
        _put_sofa_solid(L, ts, SOFA_GREY, rb0[0], rb0[1])
        _put_grid_force(L, MAHOGANY_BOOKCASE, 17, 4, z_rows=(2, 2, 1))
        _put_coffee_table(L, 16, 8, rug_fill_tile=BLUE_MARITIME_RUG[1][1], props=[(0, 0, 4557), (1, 0, 4541)])
        _put_pair_prop(L, SILVER_CHALICE_LAMP, 19, 10)

    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077


# =============================================================================
# 8. Strict Verification Gate (over_trigger?, 0x80 Counters, 4-bit BFS, passguard)
# =============================================================================
def _event_footprint(e):
    ax, ay = int(e['at'][0]), int(e['at'][1])
    nm = e.get('name') or ''
    m = re.search(r'size\((\d+),(\d+)\)', nm, re.I)
    if not m:
        return [(ax, ay)]
    w, h = int(m.group(1)), int(m.group(2))
    return [(ax + dx, ay - dy) for dx in range(w) for dy in range(h)]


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
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for line in sc.splitlines():
            assert not re.match(r'^\s*return\b', line), f'{label} script #{idx} has bare return!'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


BANNED_TILES = {
    # Fake stairs (LOFT_STAIRS & MARBLE_STAIRS)
    5675, 5676, 5677, 5683, 5684, 5685, 5691, 5692, 5693, 5699, 5700, 5701,
    6132, 6133, 6140, 6141, 6148, 6149, 6156, 6157,
    # Clashing yellow Poké Ball floor decal
    536, 537, 538, 539, 540, 544, 545, 546, 547, 548, 552, 553, 554, 555, 556, 560, 561, 562, 563, 564,
    # Glitched white-blotch / notched counter tiles
    5849, 5858, 5961, 5970, 7241, 7532,
    # Image 21: Opaque-white-backed clipped window panels & broken portrait-frame slivers
    8000, 8001, 8008, 8009, 8242, 8250,
    # Image 23: Flat-top mismatched right banner / stone-pilaster tiles (missing hanging arch top!)
    5197, 5198,
    # Images 24 & 25: Blown-out unreadable white-and-orange glowing vase/urn tiles
    8264, 8272, 8265, 8273,
    # Image 26: Flat Gen-3 mustard floor, Gen-3 yellow-border rug, & mismatched color-swatch tiles
    1051, 1052, 1053, 1059, 1060, 1061, 1067, 1068, 1069,
    960, 961, 962, 968, 969, 970, 976, 977, 978,
    1057, 1058, 1064, 1065, 1066,
}


def verify_grand_pc(L, spec, counter_cells=(), label='Grand PC'):
    """Run full Prismfall QA gate on a generated bespoke Grand PC."""
    import build as B

    ts = R.tilesets()[TID_INT]
    Z, H, W = L.shape
    max_tid = len(ts['passages'])
    assert W >= 16 and H >= 12, f'{label}: {W}x{H} smaller than 16x12 (512x384) viewport!'
    assert (L[0] > 0).all(), f'{label}: empty L0 cells!'
    assert (L >= 0).all() and (L < max_tid).all(), f'{label}: out-of-bounds tile IDs!'

    # Assert ZERO banned tiles (no fake stairs, no yellow Poké Ball stickers, no white-blotch counters!)
    found_banned = BANNED_TILES.intersection(int(v) for v in np.unique(L))
    assert not found_banned, f'{label}: BANNED tiles detected: {sorted(found_banned)}'

    # Check tag==12 ice
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(L[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: slippery ice tile {t} at {(z,x,y)}'

    # Verify EVERY counter tile carries 0x80 counter bit and 0x0f solid bits!
    for cx, cy in counter_cells:
        has_c80 = False
        for z in (1, 2):
            t = int(L[z, cy, cx])
            if t > 0 and (ts['passages'][t] & 0x8f) == 0x8f:
                has_c80 = True
                break
        assert has_c80, f'{label}: counter cell {(cx,cy)} tiles={[int(L[z,cy,cx]) for z in range(3)]} missing 0x8f!'

    events = spec.get('events', [])
    take_events = spec.get('take_events', [])
    ev_pts = [tuple(e['at']) for e in events if e.get('at')]
    ev_pts += [tuple(te['at']) for te in take_events if te.get('at')]

    hits = PG.hits(L, ts, ev_pts)
    assert not hits, f'{label}: passguard hits: {hits[:5]}'

    # over_trigger? check
    over_traps = []
    for e in events:
        et = e.get('type')
        fp = _event_footprint(e)
        if et == 'sign':
            for fx, fy in fp:
                if B.cell_passable(L, ts, fx, fy):
                    over_traps.append((e.get('name'), (fx, fy), 'sign on passable tile'))
        elif et == 'event':
            for pi, pg in enumerate(e.get('pages') or [{}]):
                if not pg.get('commands'):
                    continue
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                has_solid = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid:
                    for fx, fy in fp:
                        if B.cell_passable(L, ts, fx, fy):
                            over_traps.append((e.get('name'), (fx, fy), f'page {pi} action event w/o solid gfx on passable tile'))
    for te in take_events:
        nm = te.get('name', '')
        fp = _event_footprint(te)
        if nm.startswith('Town Map') or nm == 'PC':
            for fx, fy in fp:
                if B.cell_passable(L, ts, fx, fy):
                    over_traps.append((nm, (fx, fy), 'take_event w/o sprite on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps: {over_traps}'

    # Sprite NPCs & Marts must stand on walkable cells
    solid_ev = set()
    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et in ('npc', 'mart', 'trainer'):
            assert B.cell_passable(L, ts, ax, ay), f'{label}: {et} {e.get("name")} at {(ax,ay)} on SOLID tile!'
            solid_ev.add((ax, ay))
        elif et == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                assert B.cell_passable(L, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax,ay)} on SOLID tile!'
                solid_ev.add((ax, ay))
    for te in take_events:
        if te.get('name') in ('Nurse', 'Healing balls', 'PC'):
            solid_ev.add(tuple(te['at']))

    # Exact 4-bit directional BFS from arrival
    anc = spec['_anchors']
    start = tuple(anc['arrive'])
    ok = np.array([[B.cell_passable(L, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)])

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(L[z, y, x])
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

    assert ok[start[1], start[0]], f'{label}: arrival {start} is NOT walkable!'
    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(x, y, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    # Check reachability of all events + take_events (including 0x80 counter interactions!)
    all_check = list(events) + [
        {'type': 'event', 'name': te['name'], 'at': te['at'], 'pages': [{'trigger': 'action', 'commands': ['check']}]}
        for te in take_events if te.get('name') != 'Healing balls'
    ]
    missing = []
    for e in all_check:
        if e.get('type') == 'event':
            non_empty = [pg for pg in (e.get('pages') or []) if pg.get('commands')]
            if not non_empty or all(pg.get('trigger', 'action') in ('autorun', 'parallel') for pg in non_empty):
                continue
        at = tuple(e['at'])
        fp = _event_footprint(e)
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if is_touch:
            assert B.cell_passable(L, ts, at[0], at[1]), f'{label}: exit/warp {e.get("name")} at {at} is SOLID!'
            reach = at in seen
        else:
            reach = any(
                (fx, fy) in seen or any((fx + dx, fy + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
                for fx, fy in fp
            )
            if not reach:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    mx, my = at[0] + dx, at[1] + dy
                    px, py = at[0] + 2 * dx, at[1] + 2 * dy
                    if 0 <= mx < W and 0 <= my < H and (px, py) in seen:
                        if any(int(L[z, my, mx]) > 0 and (ts['passages'][int(L[z, my, mx])] & 0x80) for z in (0, 1, 2)):
                            reach = True
                            break
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    # Zero unsealed exit pockets on exit row (y = H - 1)
    exit_y = anc['exit_y']
    touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('exit', 'warp', 'door')}
    pockets = [x for x in range(W) if (x, exit_y) in seen and (x, exit_y) not in touch_pts]
    assert not pockets, f'{label}: unsealed exit pockets on y={exit_y}: {pockets}'

    _check_ruby_syntax(events, label)

    return {
        'size': (W, H),
        'bfs_cells': len(seen),
        'counters_verified': len(counter_cells),
        'passguard_hits': 0,
        'over_triggers': 0,
        'exit_pockets': 0,
        'viewport_void_px': 0,
    }


# =============================================================================
# 9. Public Builder: build_grand_pc(...)
# =============================================================================
def _tiles_list(L):
    _, H, W = L.shape
    out = []
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = int(L[z, y, x])
                if z == 0 or t != 0:
                    out.append({'tile': t, 'at': [x, y], 'layer': z})
    return out


def _make_npc(name, at, sprite, direction, lines, move='fixed'):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': direction},
            'trigger': 'action',
            'move': move,
            'commands': list(lines),
        }],
    }


DEFAULT_LAYOUT_FOR_THEME = {
    'lucent': 'antumbra_marble',
    'saltmere': 'coastal_pavilion',
    'ebbmouth': 'coastal_pavilion',
    'zenith': 'zenith_modern',
    'skyreach': 'skyport_lounge',
    'rimeholt': 'nordic_lodge',
    'frontier': 'frontier_cabin',
    'duneholt': 'desert_oasis',
    'cindervault': 'volcanic_forge',
    'cogsworth': 'mining_guild',
    'underveil': 'apothecary_marsh',
    'gravenmoor': 'gothic_sanctuary',
    'verdance': 'conservatory',
}


def build_grand_pc(
    map_id,
    name,
    theme='lucent',
    size='capital',
    layout=None,
    variant=None,
    exit_to=None,
    parent=None,
    healing_spot=True,
    map_position=None,
    has_mart=False,
    mart_items=None,
    mart_greeting=None,
    mart_sprite='NPC 19',
    mart_name='Center Supply Clerk',
    npc_specs=None,
    extra_events=None,
    rest_ruby=None,
    rest_names=('Guest Rest Bench', 'Guest Rest Bench East'),
    screen_ruby=None,
    screen_name='Accord Broadcast Screen',
    screen_event=None,
    board_ruby=None,
    board_name='Wardens Circular Board',
    nurse_prepend=None,
    nurse_replace_text=None,
    hearth_override=None,
    accent_coords=None,
    tone=None,
    bgm='Poke Center',
    verify=True,
):
    """Build a bespoke Prismfall v2 Regional Pokémon Center on TS 34."""
    if theme not in THEMES:
        raise ValueError(f"Unknown PC theme {theme!r}; expected one of {sorted(THEMES)}")
    cfg = THEMES[theme]
    if layout is None:
        layout = DEFAULT_LAYOUT_FOR_THEME.get(theme, 'antumbra_marble')
    anc = pc_anchors(size, layout=layout, variant=variant)
    W, H = anc['size']
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy = anc['vestibule_y']
    ey = anc['exit_y']

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]

    # ------------------------------------------------------------------
    # 1. Bespoke Sculpted Room Silhouette per Architectural Archetype!
    # ------------------------------------------------------------------
    # Architectural corner chamfers are placed outside the 512x384 arrival viewport
    # so arrival framing has 0px unintended edge void while every layout has a unique footprint!
    chamfers = ()
    if layout == 'nordic_lodge':
        chamfers = ((1, 15, 2, 15), (22, 15, 23, 15))
    elif layout == 'antumbra_marble':
        chamfers = ((1, 15, 2, 15), (22, 15, 23, 15))
    elif layout == 'desert_oasis' and size == 'capital':
        chamfers = ((1, 15, 2, 15), (22, 15, 23, 15))
    elif layout == 'desert_oasis' and size == 'town':
        chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    elif layout == 'volcanic_forge':
        chamfers = ((1, 15, 3, 15), (21, 15, 23, 15))
    elif layout == 'apothecary_marsh':
        chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    elif layout == 'gothic_sanctuary':
        chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    elif layout == 'mining_guild' and variant == 'ironreach':
        chamfers = ((22, 15, 23, 15),)
    elif layout == 'conservatory':
        chamfers = ((1, 15, 1, 15), (23, 15, 23, 15))
    elif layout == 'clockwork_foundry':
        chamfers = ((1, 15, 2, 15),)
    elif layout == 'noir_velvet_vault':
        chamfers = ((22, 15, 23, 15),)
    elif layout == 'dragon_citadel':
        chamfers = ((1, 15, 2, 15), (22, 15, 23, 15), (1, 14, 1, 14), (23, 14, 23, 14))
    elif layout in ('seaside_hearth', 'weavers_conservatory', 'onsen_pavilion', 'outpost_hall'):
        if variant in ('briarwick', 'glassmere', 'midstair', 'pilgrims_rest'):
            chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
        elif variant in ('charwell', 'verdigris', 'lanternroot', 'mothwell'):
            chamfers = ((19, 13, 19, 13),)
        else:
            chamfers = ((1, 13, 1, 13),)

    floor = _build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    _seam_vaulted_walls(L, floor, cfg)

    # ------------------------------------------------------------------
    # 2. Dispatch to Bespoke Regional Architectural Decorator
    # ------------------------------------------------------------------
    counter_cells = []
    shadow_casters = []

    if layout == 'nordic_lodge':
        _decorate_nordic_lodge(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'frontier_cabin':
        _decorate_frontier_cabin(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant, hearth_override=hearth_override)
    elif layout == 'coastal_pavilion':
        _decorate_coastal_pavilion(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, size=size, hearth_override=hearth_override)
    elif layout == 'conservatory':
        _decorate_conservatory(L, floor, ts34, anc, cfg, counter_cells, shadow_casters)
    elif layout == 'desert_oasis':
        _decorate_desert_oasis(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, size=size)
    elif layout == 'volcanic_forge':
        _decorate_volcanic_forge(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'apothecary_marsh':
        _decorate_apothecary_marsh(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'gothic_sanctuary':
        _decorate_gothic_sanctuary(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'mining_guild':
        _decorate_mining_guild(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant or 'ironreach', hearth_override=hearth_override)
    elif layout == 'zenith_modern':
        _decorate_zenith_modern(L, floor, ts34, anc, cfg, counter_cells, shadow_casters)
    elif layout == 'skyport_lounge':
        _decorate_skyport_lounge(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'clockwork_foundry':
        _decorate_clockwork_foundry(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'noir_velvet_vault':
        _decorate_noir_velvet_vault(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'dragon_citadel':
        _decorate_dragon_citadel(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, hearth_override=hearth_override)
    elif layout == 'seaside_hearth':
        _decorate_seaside_hearth(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant, hearth_override=hearth_override)
    elif layout == 'weavers_conservatory':
        _decorate_weavers_conservatory(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant, hearth_override=hearth_override)
    elif layout == 'onsen_pavilion':
        _decorate_onsen_pavilion(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant or 'scaldwater', hearth_override=hearth_override)
    elif layout == 'outpost_hall':
        _decorate_outpost_hall(L, floor, ts34, anc, cfg, counter_cells, shadow_casters, variant=variant or 'charwell', hearth_override=hearth_override)
    else:
        _decorate_antumbra_marble(L, floor, ts34, anc, cfg, counter_cells, shadow_casters)

    # ------------------------------------------------------------------
    # 3. Automatic TS 34 Interior Cast Shadows (0 Passability Regressions!)
    # ------------------------------------------------------------------
    avoid_shad = {anc['arrive']}
    for ex in anc['exit_xs']:
        avoid_shad.add((ex, ey))
    if map_id == 182:
        # Keep Interlude I WAKE (7, 6) completely clean of L1/L2 tiles!
        avoid_shad.add((7, 6))
    n_shadows = apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # ------------------------------------------------------------------
    # 4. Build Canonical Events & take_events (0 over_trigger?, 100% reachable)
    # ------------------------------------------------------------------
    events = []

    # 3-wide South Exit Warps
    for idx, ex in enumerate(anc['exit_xs']):
        lbl = ('Exit West', 'Exit Center', 'Exit East')[idx]
        if isinstance(exit_to, str):
            events.append({
                'type': 'exit', 'name': lbl, 'at': [ex, ey],
                'link': exit_to, 'arrive': [cx, vy, 'up'],
            })
        elif isinstance(exit_to, dict):
            events.append({
                'type': 'warp', 'name': lbl, 'at': [ex, ey],
                'to': dict(exit_to), 'se': 'Door exit',
            })
        elif isinstance(exit_to, (tuple, list)) and len(exit_to) >= 3:
            events.append({
                'type': 'warp', 'name': lbl, 'at': [ex, ey],
                'to': {
                    'map': int(exit_to[0]), 'x': int(exit_to[1]), 'y': int(exit_to[2]),
                    'dir': exit_to[3] if len(exit_to) > 3 else 'down',
                },
                'se': 'Door exit',
            })
        else:
            events.append({
                'type': 'exit', 'name': lbl, 'at': [ex, ey],
                'link': f'PC_{map_id}', 'arrive': [cx, vy, 'up'],
            })

    # Optional Wall-Backed Coin Pantry Clerk (ONLY for canon Brassfall 591 — ZERO floating mini-marts!)
    if has_mart and 'mart_clerk' in anc:
        assert mart_sprite != 'NPC 16', 'pckit: NEVER use NPC 16 (Nurse Joy) for non-Nurse NPCs!'
        events.append({
            'type': 'mart',
            'name': mart_name,
            'at': list(anc['mart_clerk']),
            'sprite': mart_sprite,
            'dir': 'left',
            'greeting': mart_greeting or f'Clerk: Welcome to the {name} provision pantry! How may I help you today?',
            'items': list(mart_items or DEFAULT_MART_ITEMS),
        })

    # Accord Broadcast / News / Mandate Arch Screen (on solid back wall -> 0 over_trigger!)
    sc_x, sc_y = anc['screen']
    if screen_event is not None:
        ev_sc = dict(screen_event)
        ev_sc['at'] = [sc_x, sc_y]
        events.append(ev_sc)
    else:
        sc_script = screen_ruby or (
            f'pbMessage(_INTL("ACCORD BROADCAST — {name}: All regional travel lanes are open. '
            f'Remember to heal your Pokémon before heading out!"))'
        )
        events.append({
            'type': 'event',
            'name': screen_name,
            'at': [sc_x, sc_y],
            'pages': [{'trigger': 'action', 'commands': [{'script': sc_script}]}],
        })

    # Wardens' Circular Board (on solid easel base -> 0 over_trigger!)
    bx, by = anc['board']
    bd_script = board_ruby or (
        f'pbMessage(_INTL("WARDENS\' CIRCULAR — Regional Dispatch posted at {name}."))'
    )
    events.append({
        'type': 'event',
        'name': board_name,
        'at': [bx, by],
        'pages': [{'trigger': 'action', 'commands': [{'script': bd_script}]}],
    })

    # Lounge Rest Bench (on guaranteed 0x0f solid sofa/bench base -> 0 over_trigger!)
    rb0, rb1 = anc['rest_bench']
    rs_script = rest_ruby or (
        'if pbConfirmMessage(_INTL("A quiet cushioned alcove beside the lounge. Take a short breather here?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("You and your Pokémon feel refreshed and calm."))\n'
        'end'
    )
    events.append({
        'type': 'event', 'name': rest_names[0],
        'at': list(rb0), 'pages': [{'trigger': 'action', 'commands': [{'script': rs_script}]}],
    })
    events.append({
        'type': 'event', 'name': rest_names[1],
        'at': list(rb1), 'pages': [{'trigger': 'action', 'commands': [{'script': rs_script}]}],
    })

    # Living Regional Trainer / Traveler NPCs (NEVER NPC 16!)
    npc_list = npc_specs if npc_specs is not None else cfg['default_npcs']
    spots = anc['npc_spots']
    for idx, npc_def in enumerate(npc_list[:len(spots)]):
        n_name, n_sprite, n_dir, n_lines = npc_def
        assert n_sprite != 'NPC 16', f'pckit: NPC {n_name!r} cannot use Nurse Joy sprite NPC 16!'
        events.append(_make_npc(n_name, spots[idx], n_sprite, n_dir, n_lines))

    if extra_events:
        events.extend(extra_events)

    nurse_te = {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])}
    if nurse_replace_text:
        nurse_te['replace_text'] = dict(nurse_replace_text)
    if nurse_prepend:
        nurse_te['prepend'] = list(nurse_prepend)
    take_events = [
        nurse_te,
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    # Run passguard (should be 0 fixes!)
    ev_pts = [tuple(e['at']) for e in events if e.get('at')] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, f'Map {map_id} {name}')

    # Metadata
    meta = {'ShowArea': False}
    if isinstance(healing_spot, (list, tuple)) and len(healing_spot) == 3:
        meta['HealingSpot'] = [int(healing_spot[0]), int(healing_spot[1]), int(healing_spot[2])]
    elif healing_spot is True:
        if isinstance(exit_to, dict) and all(k in exit_to for k in ('map', 'x', 'y')):
            meta['HealingSpot'] = [int(exit_to['map']), int(exit_to['x']), int(exit_to['y'])]
        elif isinstance(exit_to, (tuple, list)) and len(exit_to) >= 3:
            meta['HealingSpot'] = [int(exit_to[0]), int(exit_to[1]), int(exit_to[2])]
    if map_position:
        meta['MapPosition'] = list(map_position)

    spec = {
        'id': int(map_id),
        'name': name,
        'bgm': bgm,
        'map_audio': {'bgs': ''},
        'tone': list(tone) if tone is not None else list(cfg['tone']),
        'metadata': meta,
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': _tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': theme,
        '_layout': layout,
        '_shadows': n_shadows,
    }
    if parent is not None:
        spec['parent'] = int(parent)

    if verify:
        stats = verify_grand_pc(L, spec, counter_cells=counter_cells, label=f'Map {map_id} {name} ({layout}/{size})')
        spec['_verify'] = stats

    return L, spec


if __name__ == '__main__':
    test_cases = [
        ('rimeholt', 'capital', 'nordic_lodge', None, False),
        ('frontier', 'town', 'frontier_cabin', None, False),
        ('frontier', 'town', 'frontier_cabin', 'west_pantry', True),
        ('saltmere', 'capital', 'coastal_pavilion', None, False),
        ('ebbmouth', 'town', 'coastal_pavilion', None, False),
        ('verdance', 'capital', 'conservatory', None, False),
        ('duneholt', 'capital', 'desert_oasis', None, False),
        ('duneholt', 'town', 'desert_oasis', None, False),
        ('cindervault', 'capital', 'volcanic_forge', None, False),
        ('underveil', 'town', 'apothecary_marsh', None, False),
        ('gravenmoor', 'town', 'gothic_sanctuary', None, False),
        ('cogsworth', 'capital', 'mining_guild', 'ironreach', False),
        ('cogsworth', 'capital', 'mining_guild', 'cragholm', False),
        ('zenith', 'capital', 'zenith_modern', None, False),
        ('skyreach', 'capital', 'skyport_lounge', None, False),
        ('lucent', 'capital', 'antumbra_marble', None, False),
    ]
    for idx, (th, sz, lay, var, hm) in enumerate(test_cases, 1):
        Lr, sp = build_grand_pc(
            900 + idx, f'Test {lay} {var or sz}',
            theme=th, size=sz, layout=lay, variant=var,
            exit_to=(340, 10, 22, 'down'), has_mart=hm, verify=True,
        )
        st = sp['_verify']
        print(f'PASS [{idx:2d}/15] {lay:17s} ({var or sz:11s}) {st["size"]} BFS={st["bfs_cells"]:3d} '
              f'c80={st["counters_verified"]:2d} shad={sp["_shadows"]:2d} pg={st["passguard_hits"]} ot={st["over_triggers"]}')
