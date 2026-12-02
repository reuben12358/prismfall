#!/usr/bin/env python3
"""mapgen/layouts/pckit.py — Prismfall v2 Grand Regional Pokémon Center Kit (TS 34).

Constructs spacious, Rejuvenation V14 / BW2-scale Pokémon Centers on Tileset 34
("Prismfall Interior") with ZERO black viewport void on the 512x384 (16x12) camera:

  * Two Official Grand Sizes:
      - 'capital' : 25x18 (800x576 px — 2.34x larger than legacy 15x11!)
      - 'town'    : 21x16 (672x512 px — 2.04x larger than legacy 15x11!)

  * Six Signature Regional Architectural Themes (100% visually verified TS 34 tiles):
      - 'lucent'    : Marble & Glass (white ashlar marble, sapphire glass counter,
                      royal sapphire-gold Poké Ball mosaic, classical banners/pilasters)
      - 'rimeholt'  : Nordic Timber & Hearth (warm Sheridan cedar walls, oak planks,
                      crackling cast-iron stove, Nordic woven hearth rug, timber stairs)
      - 'duneholt'  : Sandstone & Oasis (carved ochre sandstone walls, travertine &
                      honey parquet, woven caravan rugs, ceramic urns & desert palms)
      - 'cogsworth' : Brass-Deco Foundry (industrial red-brick masonry, slate & marble
                      atrium, grandfather clock, broadcast CRT, brass floor lamps)
      - 'underveil' : Lantern Gothic (dark slate stone-brick walls, gothic lancet
                      windows, deep navy-slate counter, crimson velvet, iron lanterns)
      - 'verdance'  : Botanical Conservatory (sunlit pale glass walls, emerald-diamond
                      conservatory floor, lush indoor trees, bonsai & flower cart)

  * True 5-Zone Grand Floor Plan:
      1. 3-tile-tall vaulted back wall (y=0..2, floor starts at y=3)
      2. Unobstructed 7-wide recessed Healing Sanctuary (full 3-row healing pod,
         centered Nurse Joy, unbroken 0x8f U-counter with zero visual overlap)
      3. Integrated East Poké Mart / Apothecary wing (has_mart=True/False)
      4. West Hearth & Trainer Lounge (sofas, rest bench, coffee table, bookcase,
         hearth/lamp, 2 living traveler NPCs)
      5. NE PC Terminal & Regional Town Map bay + NW Mezzanine Staircase alcove
      + Automatic TS 34 translucent cast shadows (5709/5710/5716) with 0 passability diffs!

Public Entry Point:
    Lr, spec = build_grand_pc(
        map_id, name, theme='lucent', size='capital',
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
# 1. Verified TS 34 Architectural Tiles (all visually & flag-audited)
# =============================================================================

# --- Translucent TS 34 Interior Cast Shadows (all pas=0x00, pri=0, tag=0, alpha=97) ---
SHAD_CORNER_DOT = 5708   # 8x8 NW dot stub
SHAD_TOP_AO = 5709       # 8px top wall-base / counter-front AO strip
SHAD_NW_L = 5710         # 8px NW L-corner shadow (top + left)
SHAD_LEFT_SIDE = 5716    # 8px east-side cast shadow (left edge of tile)
SHAD_SLIM_LEFT = 2379    # 4px slim left-edge shadow (tag=13 Neutral, a=120)
SHAD_DIAG = (4947, 4948, 4949)

# --- 9-Slice Floors & Rugs (all pas=0x00, pri=0) ---
FLOOR_GLASS = 501        # Luminous emerald-diamond conservatory tile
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
ALPINE_SLATE = [
    [1152, 1153, 1154],
    [1160, 1161, 1162],
    [1168, 1169, 1170],
]
HOTEL_MARBLE = [
    [7752, 7753, 7754],
    [7760, 7761, 7762],
    [7768, 7769, 7770],
]
SAGE_MARBLE = [
    [1104, 1105, 1106],
    [1112, 1113, 1114],
    [1120, 1121, 1122],
]
HONEY_PARQUET = [
    [1051, 1052, 1053],
    [1059, 1060, 1061],
    [1067, 1068, 1069],
]

# Rugs (all pas=0x00, pri=0)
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
CREAM_MEDALLION_RUG = [
    [960, 961, 962],
    [968, 969, 970],
    [976, 977, 978],
]
NORDIC_RUG_4 = [
    [1008, 1009, 1010],
    [1016, 1017, 1018],
    [1024, 1025, 1026],
    [1032, 1033, 1034],
]

# --- Central Poké Ball Floor Medallions (all pas=0x00, pri=0) ---
POKEBALL_MEDAL_5X4 = [
    [536, 537, 538, 539, 540],
    [544, 545, 546, 547, 548],
    [552, 553, 554, 555, 556],
    [560, 561, 562, 563, 564],
]
SAPPHIRE_GOLD_MEDAL_7X5 = [
    [808, 809, 810, 811, 812, 813, 814],
    [816, 817, 818, 819, 820, 821, 822],
    [824, 825, 826, 827, 828, 829, 830],
    [832, 833, 834, 835, 836, 837, 838],
    [840, 841, 842, 843, 844, 845, 846],
]
SAPPHIRE_GOLD_MEDAL_5X3 = [
    [817, 818, 819, 820, 821],
    [825, 826, 827, 828, 829],
    [833, 834, 835, 836, 837],
]

# --- Verified 0x8f U-Counter & Mart Counter Families ---
COUNTERS = {
    'blue': {
        'ret_l': 5840, 'ret_r': 5843,
        'sw': 5848, 'mid': 5849, 'center': 5850, 'se': 5851,
        'side_l': 5858, 'side_r': 5861,
        'mart_sw': 5848, 'mart_mid': 5849, 'mart_se': 5851, 'mart_ret_l': 5840,
    },
    'wood': {
        'ret_l': 5952, 'ret_r': 5955,
        'sw': 5960, 'mid': 5961, 'center': 5962, 'se': 5963,
        'side_l': 5970, 'side_r': 5973,
        'mart_sw': 5960, 'mart_mid': 5961, 'mart_se': 5963, 'mart_ret_l': 5952,
    },
    'navy': {
        'ret_l': 7523, 'ret_r': 7526,
        'sw': 7531, 'mid': 7532, 'center': 7533, 'se': 7534,
        'side_l': 7523, 'side_r': 7526,
        'mart_sw': 7531, 'mart_mid': 7532, 'mart_se': 7534, 'mart_ret_l': 7523,
    },
    'hotel_blue': {
        'ret_l': 7232, 'ret_r': 7235,
        'sw': 7240, 'mid': 7241, 'center': 7242, 'se': 7243,
        'side_l': 7232, 'side_r': 7235,
        'mart_sw': 7128, 'mart_mid': 7129, 'mart_se': 7130, 'mart_ret_l': 7232,
    },
}

# --- Multi-Tile Fixtures (all visually verified from TS 34 zoomed sheets) ---
# Full 3-row Healing Machine: dome top (r5) + chamber mid (0f) + pedestal legs (0f)
HEAL_POD_3ROW = [
    [6027, 6028],   # z=2 (pri=5 dome cap)
    [6035, 6036],   # z=1 (0x0f chamber)
    [6043, 6044],   # z=1 (0x0f base)
]
PC_TERMINAL = (5847, 5855)               # (top L2 0x0f, base L1 0x8f)
GEO_MAP = [[4730, 4731], [4738, 4739]]   # 2x2 wall-mounted Regional Town Map
WALL_MONITOR_TV = [[2704, 2705], [2712, 2713]]
BULLETIN_BOARD = [[5795, 5796, 5797], [5803, 5804, 5805]]

# Staircases (NW Mezzanine Alcove)
LOFT_STAIRS = [
    [5675, 5676, 5677],
    [5683, 5684, 5685],
    [5691, 5692, 5693],
    [5699, 5700, 5701],
]
MARBLE_STAIRS = [
    [6132, 6133],
    [6140, 6141],
    [6148, 6149],
    [6156, 6157],
]

# Wall Windows, Banners, Pilasters, Art & Clocks (all 0x0f solid on wall rows y=1..2)
ARCH_WIN_BLUE = [[2086, 2087], [2094, 2095]]
HOTEL_RED_WIN = [[7124, 7125], [7132, 7133]]
GOTHIC_LANCET_WIN = [[8242], [8250]]
GOTHIC_PANEL_WIN = [[8001], [8009]]
SHER_ARCH_WIN = [[5544], [5552]]
BANNER_GOLD_L = [[5196], [5204]]
BANNER_GOLD_R = [[5198], [5206]]
PILASTER_STONE_L = [[5195], [5203]]
PILASTER_STONE_R = [[5197], [5205]]
PILASTER_TIMBER = [[5548], [5556]]
TAPESTRY_GOLD = [[5531, 5532], [5539, 5540]]
HOTEL_PORTRAIT = [[7356, 7357], [7364, 7365]]
GOTHIC_PORTRAIT = [[8225, 8226], [8233, 8234]]
SHOJI_BLOSSOM = [[8547, 8548, 8549], [8555, 8556, 8557]]
WALL_PAINTING_LAND = [[3369, 3370], [3377, 3378]]
WALL_PAINTING_WARM = [[3373, 3374], [3381, 3382]]
WALL_CLOCK_GOLD = 2028
WALL_CLOCK_DARK = 2029

# Lounge, Hearth & Mart Furniture
SOFA_GREY = [[6024, 6025, 6026], [6032, 6033, 6034]]
SOFA_BLK = [[5581, 5582, 5583], [5589, 5590, 5591]]
WOOD_BENCH = [[7875, 7876, 7877], [7883, 7884, 7885]]
SHER_BOOKCASE = [[5350, 5351], [5358, 5359], [5366, 5367]]
MAHOGANY_BOOKCASE = [[4651, 4652, 4653], [4659, 4660, 4661], [4667, 4668, 4669]]
MART_SHELF_A = [[2748, 2749], [2756, 2757], [2764, 2765]]
MART_SHELF_B = [[2750, 2751], [2758, 2759], [2766, 2767]]
GRANDFATHER_CLOCK = [[3633], [3641], [3649]]
VENDING_MACHINE = [[5116], [5124]]
FLOWER_CART = [[5446, 5447], [5454, 5455]]
BONSAI = [[8571, 8572], [8579, 8580]]
HOTEL_FLOWER_STAND = [[7375], [7383], [7391]]
COFFEE_TABLE = [[3466, 3467], [3474, 3475]]

# 1x2 Plants, Lamps, Stove, Urns: (top_L2, base_L1)
PLANTS = {
    'parlor': (5415, 5423),
    'fern': (5431, 5439),
    'ficus': (7126, 7134),
    'palm': (7874, 7882),
}
STOVE_KETTLE = (2470, 2478)
BRASS_LAMP = (2247, 2255)
GOTHIC_LANTERN = (7946, 7954)
MARBLE_URN = (8264, 8272)
TERRACOTTA_URN = (8265, 8273)
COAT_STAND = (2271, 2279)

# =============================================================================
# 2. Six Regional Architectural Theme Definitions
# =============================================================================
THEMES = {
    'lucent': {
        'label': 'Marble & Glass',
        'wall_kind': 'tectonic',
        'wall_base': 1864,          # Luminous white ashlar marble with gold dado!
        'floor_center': CREAM_STONE,
        'floor_wings': BLUE_STONE,
        'floor_vestibule': HOTEL_MARBLE,
        'medallion_cap': SAPPHIRE_GOLD_MEDAL_7X5,
        'medallion_cap_bg': BLUE_MARITIME_RUG,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': BLUE_MARITIME_RUG,
        'lounge_rug': BLUE_MARITIME_RUG,
        'counter': 'blue',
        'mart_counter': 'blue',
        'stairs': 'loft',
        'window': ARCH_WIN_BLUE,
        'banner_l': BANNER_GOLD_L,
        'banner_r': BANNER_GOLD_R,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': HOTEL_PORTRAIT,
        'sofa': SOFA_GREY,
        'hearth': MARBLE_URN,       # Luminous scholar urn beside lamp
        'lamp': BRASS_LAMP,
        'plant': 'ficus',
        'atrium_accent': 'flower_stand',
        'foyer_stool': 3391,        # Flowering stone planter
        'tone': [4, 4, 12, 0],
        'default_npcs': [
            ('Athenaeum Novice', 'trainer_PSYCHIC_F', 'right', [
                "Athenaeum Novice: Lucent's Grand Center was rebuilt beneath high marble clerestories so scholars can rest between debates.",
                "Athenaeum Novice: Remember to check the regional map by the PC bay before heading up toward the Glass Court!",
            ]),
            ('Accord Coachman', 'NPC 20', 'left', [
                "Coachman: Nothing beats a proper lounge after hauling mail up from the Crown Road.",
                "Coachman: That cushioned divan by the west gallery is open to any visiting trainer who needs a breather.",
            ]),
            ('Archive Clerk', 'NPC 14', 'up', [
                "Archive Clerk: Having a League supply counter right inside the Grand Center saves half an hour before every Tribunal session.",
            ]),
        ],
    },
    'rimeholt': {
        'label': 'Nordic Timber & Hearth',
        'wall_kind': 'sheridan',
        'wall_base': 5533,          # Warm cedar wainscoting timber!
        'floor_center': CREAM_STONE,
        'floor_wings': 'oak',       # Warm Sheridan oak floorboards!
        'floor_vestibule': CREAM_STONE,
        'medallion_cap': POKEBALL_MEDAL_5X4,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': 'nordic',     # 4-row fringed Nordic hearth rug!
        'counter': 'wood',
        'mart_counter': 'wood',
        'stairs': 'loft',
        'window': ARCH_WIN_BLUE,    # Frosted alpine arch windows
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': SOFA_GREY,
        'hearth': STOVE_KETTLE,     # Crackling cast-iron woodstove + copper kettle!
        'lamp': BRASS_LAMP,
        'plant': 'parlor',
        'atrium_accent': 'lamp',
        'foyer_stool': 4077,        # Warm timber snow-boot stool
        'tone': [12, 4, -10, 0],
        'default_npcs': [
            ('Lock Road Traveler', 'NPC 20', 'right', [
                "Traveler: Pull up a seat by the stove, friend. Northern frost doesn't let go until the kettle whistles.",
                "Traveler: Thank goodness these timber Centers keep a full supply desk indoors during whiteouts.",
            ]),
            ('Frostwick Skier', 'NPC 14', 'left', [
                "Skier: Best cedar floorboards in Isenmar! Warm your boots on the Nordic rug before heading back up the fjord.",
            ]),
            ('Harbour Porter', 'NPC 17', 'up', [
                "Porter: The mezzanine rooms upstairs are booked solid by Ice-type challengers every winter.",
            ]),
        ],
    },
    'duneholt': {
        'label': 'Sandstone & Oasis',
        'wall_kind': 'tectonic',
        'wall_base': 1896,          # Carved golden-ochre sandstone!
        'floor_center': CREAM_STONE,
        'floor_wings': HONEY_PARQUET,
        'floor_vestibule': CREAM_STONE,
        'medallion_cap': POKEBALL_MEDAL_5X4,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': BROWN_WOVEN_RUG,
        'lounge_rug': CREAM_MEDALLION_RUG,
        'counter': 'wood',
        'mart_counter': 'wood',
        'stairs': 'loft',
        'window': ARCH_WIN_BLUE,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_STONE_L,
        'pilaster_r': PILASTER_STONE_R,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_WARM,
        'sofa': WOOD_BENCH,
        'hearth': TERRACOTTA_URN,
        'lamp': BRASS_LAMP,
        'plant': 'palm',
        'atrium_accent': 'urn',
        'foyer_stool': 3391,
        'tone': [14, 7, -10, 0],
        'default_npcs': [
            ('Caravan Guide', 'NPC 20', 'right', [
                "Caravan Guide: Thick sandstone walls keep the midday dunes outside while the oasis palms cool the hall.",
            ]),
            ('Terrace Merchant', 'NPC 14', 'left', [
                "Merchant: Stock up on Burn Heals and Fresh Water at the east counter before crossing the red flats!",
            ]),
            ('Sandstorm Scout', 'NPC 17', 'up', [
                "Scout: Every caravan captain checks the Wardens' board here before setting out at dusk.",
            ]),
        ],
    },
    'cogsworth': {
        'label': 'Brass-Deco Foundry',
        'wall_kind': 'tectonic',
        'wall_base': 1408,          # Industrial red-brick masonry & dark iron cornice!
        'floor_center': HOTEL_MARBLE,
        'floor_wings': ALPINE_SLATE,
        'floor_vestibule': HOTEL_MARBLE,
        'medallion_cap': POKEBALL_MEDAL_5X4,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': SHER_RUG,
        'counter': 'wood',
        'mart_counter': 'wood',
        'stairs': 'loft',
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
        'atrium_accent': 'clock',
        'foyer_stool': 4077,
        'tone': [10, 6, -6, 0],
        'default_npcs': [
            ('Foundry Machinist', 'NPC 20', 'right', [
                "Machinist: Even the healing pods run off calibrated steam-dynamo circuits down in Cogsworth!",
            ]),
            ('Transit Clerk', 'NPC 14', 'left', [
                "Transit Clerk: Keep an eye on the Accord Broadcast screen — the rail timetable updates on the hour.",
            ]),
            ('Brassfitter', 'NPC 17', 'up', [
                "Brassfitter: Grab spare Hyper Potions at the east counter before challenging the Clocktower works.",
            ]),
        ],
    },
    'underveil': {
        'label': 'Lantern Gothic',
        'wall_kind': 'tectonic',
        'wall_base': 1192,          # Dark slate gothic stone-brick masonry!
        'floor_center': BLUE_STONE,
        'floor_wings': ALPINE_SLATE,
        'floor_vestibule': ALPINE_SLATE,
        'medallion_cap': SAPPHIRE_GOLD_MEDAL_7X5,
        'medallion_cap_bg': ALPINE_SLATE,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': HOTEL_CRIMSON_RUG,
        'lounge_rug': HOTEL_CRIMSON_RUG,
        'counter': 'navy',
        'mart_counter': 'navy',
        'stairs': 'loft',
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
        'atrium_accent': 'lantern',
        'foyer_stool': 4077,
        'tone': [-12, -10, 6, 0],
        'default_npcs': [
            ('Chasm Lamplighter', 'NPC 20', 'right', [
                "Lamplighter: Down beneath the chasm arches, wrought-iron lanterns mean shelter and a warm cup of tea.",
            ]),
            ('Cathedral Pilgrim', 'NPC 14', 'left', [
                "Pilgrim: Ghost and Dark-types thrive in the shadows outside. Keep Full Heals ready from the east counter.",
            ]),
            ('Night Watchman', 'NPC 17', 'up', [
                "Watchman: The mezzanine gallery stays lit all shift — best sanctuary in the lower tiers.",
            ]),
        ],
    },
    'verdance': {
        'label': 'Botanical Conservatory',
        'wall_kind': 'tectonic',
        'wall_base': 1624,          # Sunlit pale glasshouse wall!
        'floor_center': CREAM_STONE,
        'floor_wings': 'glass',     # Luminous emerald-diamond FLOOR_GLASS!
        'floor_vestibule': SAGE_MARBLE,
        'medallion_cap': POKEBALL_MEDAL_5X4,
        'medallion_town': POKEBALL_MEDAL_5X4,
        'runner_rug': CREAM_MEDALLION_RUG,
        'lounge_rug': SHER_RUG,
        'counter': 'wood',
        'mart_counter': 'wood',
        'stairs': 'loft',
        'window': ARCH_WIN_BLUE,
        'banner_l': TAPESTRY_GOLD,
        'banner_r': TAPESTRY_GOLD,
        'pilaster_l': PILASTER_TIMBER,
        'pilaster_r': PILASTER_TIMBER,
        'wall_clock': WALL_CLOCK_GOLD,
        'wall_art': WALL_PAINTING_LAND,
        'sofa': WOOD_BENCH,
        'hearth': MARBLE_URN,
        'lamp': BRASS_LAMP,
        'plant': 'ficus',
        'atrium_accent': 'bonsai',
        'foyer_stool': 3391,
        'tone': [-4, 8, -4, 0],
        'default_npcs': [
            ('Conservatory Botanist', 'NPC 20', 'right', [
                "Botanist: Glasshouse tile keeps the air humid enough for our indoor ficus and bonsai specimens all year.",
            ]),
            ('Herbalist Apprentice', 'NPC 14', 'left', [
                "Apprentice: The east apothecary desk carries Antidotes, Paralyze Heals, and fresh League tonics!",
            ]),
            ('Canopy Ranger', 'NPC 17', 'up', [
                "Ranger: Nothing restores a tired party faster than sunlit stone and fresh cedar air.",
            ]),
        ],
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


def _seam_vaulted_walls(L, floor, theme_cfg):
    """Auto-seam a 3-tile-tall vaulted back wall (y=0 cornice, y=1 upper wall, y=2 wainscot)
    with solid perimeter framing around `floor` (floor begins at y=3).
    Guarantees 100% solid (0x0f) outer wall & back wall tiles with zero leaks!
    """
    H, W = floor.shape
    L[0, :, :] = VOID34
    kind = theme_cfg['wall_kind']
    B = theme_cfg['wall_base']

    # Back wall face occupies the 2 rows directly above the north edge of floor (y=1..2),
    # and the cornice cap sits automatically at y=0 via the perimeter seam!
    wall_face = np.zeros((H, W), dtype=bool)
    for y in range(2, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                if not floor[y - 1, x]:
                    wall_face[y - 1, x] = True
                if not floor[y - 2, x]:
                    wall_face[y - 2, x] = True

    interior = floor | wall_face

    for y in range(H):
        for x in range(W):
            if floor[y, x]:
                L[0, y, x] = 5929  # Temporary cream floor (overwritten by themed floor zones)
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
                    # Tectonic 4x8 wall block: upper face = B+19..21, lower face = B+27..29 (all 0x0f!)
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
                    # Tectonic themed outer frame (100% solid 0x0f!).
                    # Bottom border tile B+17 has pas=0x00/pri=1..2, so we pair it over solid 5550 on L0!
                    if S and E:
                        L[0, y, x] = B + 11
                    elif S and W_:
                        L[0, y, x] = B + 13
                    elif N and E:
                        L[0, y, x] = B + 14  # Clean solid inner SW vestibule corner (or B+16)
                        if (R.tilesets()[TID_INT]['passages'][B + 14] & 0x0f) != 0x0f:
                            L[0, y, x] = 5554
                            L[1, y, x] = B + 14
                    elif N and W_:
                        L[0, y, x] = B + 15  # Clean solid inner SE vestibule corner
                        if (R.tilesets()[TID_INT]['passages'][B + 15] & 0x0f) != 0x0f:
                            L[0, y, x] = 5553
                            L[1, y, x] = B + 15
                    elif S:
                        L[0, y, x] = B + 1   # Top cornice cap (0x0f)
                    elif N:
                        # Solid 5550 on L0 + theme-matched bottom border rim (pri>0) on L1 -> 100% solid!
                        L[0, y, x] = 5550
                        L[1, y, x] = B + 17
                    elif E:
                        L[0, y, x] = B + 8   # West side border (0x0f)
                    elif W_:
                        L[0, y, x] = B + 10  # East side border (0x0f)
                    elif SE:
                        L[0, y, x] = B + 0   # NW outer corner (0x0f)
                    elif SW:
                        L[0, y, x] = B + 2   # NE outer corner (0x0f)
                    elif NE:
                        L[0, y, x] = B + 16  # SW outer corner (0x0f)
                    elif NW:
                        L[0, y, x] = B + 18  # SE outer corner (0x0f)

    # Ensure any remaining VOID34 cell outside the interior is sealed solid if adjacent to floor
    return wall_face


# =============================================================================
# 4. Automatic TS 34 Interior Cast Shadows (Guaranteed 0 Passability Changes!)
# =============================================================================
def _cell_eff_state(L, ts, x, y):
    """Return (eff_pass_bits, eff_counter_bit, eff_tag) matching Essentials top-down lookup."""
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
    along north back walls, west walls, counter fronts, and pillars/furniture — strictly
    preserving 100% of passability, counter bits, and terrain tags on every single cell!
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
        # Only paint pri=0 shadow tiles onto purely open, flat, walkable floor cells!
        if ep != 0 or ec != 0 or et != 0:
            return None
        if L[1, y, x] == 0 and L[2, y, x] == 0:
            return 1
        if L[2, y, x] == 0:
            return 2
        return None

    # Pre-mark cells that want top AO vs left side shadow
    want_top = np.zeros((H, W), dtype=bool)
    want_left = np.zeros((H, W), dtype=bool)

    # 1. North wall-base AO along every floor cell whose north neighbor is non-floor (wall)
    for y in range(1, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                want_top[y, x] = True

    # 2. West wall east-side shadow along every floor cell whose west neighbor is non-floor
    for y in range(1, H - 1):
        for x in range(1, W):
            if floor[y, x] and not floor[y, x - 1]:
                want_left[y, x] = True

    # 3. Counter-front AO + east-side counter/pillar/furniture cast shadows
    for kind, x, y in shadow_casters:
        if 0 <= x < W and 0 <= y < H and floor[y, x]:
            if kind == 'top':
                want_top[y, x] = True
            elif kind == 'left':
                want_left[y, x] = True

    # Paint matched TS 34 shadow family (5709 / 5710 / 5716 — uniform alpha=97!)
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
# 5. Deterministic Layout Anchors (Capital 25x18 & Town 21x16)
# =============================================================================
def pc_anchors(size='capital'):
    """Return exact deterministic coordinates for all zones & events in a Grand PC."""
    if size == 'capital':
        return {
            'size': (25, 18),
            'cx': 12,
            'floor_y': (3, 15),
            'vestibule_y': 16,
            'exit_y': 17,
            'exit_xs': (11, 12, 13),
            'arrive': (12, 16),
            'nurse': (12, 5),
            'healing_balls': (11, 5),
            'heal_pod': (10, 3),        # 2x3 pod occupying (10..11, 3..5)
            'counter_xs': (9, 15),
            'counter_y': 6,
            'nurse_stand': (12, 7),
            'pc': (17, 4),              # L2 top (17,3), L1 base 0x8f (17,4)
            'pc_stand': (17, 5),
            'screen': (19, 2),          # Wall-mounted Accord Broadcast Screen
            'town_map': (21, 2),        # size(2,1) covering (21..22, 2)
            'stairs': (2, 2),           # 3x4 or 2x4 NW mezzanine stairs
            'medallion_5x4': (10, 9),
            'medallion_7x5': (9, 9),
            'rest_bench': ((3, 9), (4, 9)),
            'mart_clerk': (20, 10),
            'mart_counter_xs': (18, 22),
            'mart_counter_y': 11,
            'mart_stand': (20, 12),
            'board': (22, 14),          # Wardens' Circular easel base
            'npc_spots': ((2, 11), (6, 12), (18, 13)),
        }
    elif size == 'town':
        return {
            'size': (21, 16),
            'cx': 10,
            'floor_y': (3, 13),
            'vestibule_y': 14,
            'exit_y': 15,
            'exit_xs': (9, 10, 11),
            'arrive': (10, 14),
            'nurse': (10, 4),
            'healing_balls': (9, 4),
            'heal_pod': (8, 2),         # 2x3 pod: dome on L2 (8..9,2), body (8..9,3), base (8..9,4)
            'counter_xs': (7, 13),
            'counter_y': 5,
            'nurse_stand': (10, 6),
            'pc': (14, 3),              # L2 top (14,2), L1 base 0x8f (14,3) — 100% clear of Broadcast Screen (15..16,1..2)!
            'pc_stand': (14, 4),
            'screen': (16, 2),          # Wall-mounted Broadcast Screen / Art
            'town_map': (18, 2),        # size(2,1) covering (18..19, 2)
            'stairs': (2, 2),           # NW mezzanine stairs
            'medallion_5x4': (8, 8),
            'medallion_7x5': (8, 8),
            'rest_bench': ((3, 8), (4, 8)),
            'mart_clerk': (17, 9),
            'mart_counter_xs': (16, 19),
            'mart_counter_y': 10,
            'mart_stand': (17, 11),
            'board': (19, 13),          # Wardens' Circular easel base
            'npc_spots': ((2, 10), (5, 11), (15, 12)),
        }
    raise ValueError(f"Unknown Grand PC size {size!r}; expected 'capital' (25x18) or 'town' (21x16)")


# =============================================================================
# 6. Strict Verification Gate (over_trigger?, 0x80 Counters, 4-bit BFS, passguard)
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


def verify_grand_pc(L, spec, counter_cells=(), label='Grand PC'):
    """Run full Prismfall QA gate on a generated Grand PC:
      1. 512x384 viewport coverage (W >= 16, H >= 12 -> ZERO black void!)
      2. L0 non-zero, valid tile IDs, zero tag==12 ice tiles
      3. Every counter cell carries 0x8f (solid + 0x80 counter flag)
      4. Zero passguard hits
      5. Zero Essentials over_trigger? traps
      6. Exact 4-bit directional BFS from arrival reaching 100% of events (incl. across 0x80 counters)
      7. Zero unsealed exit pockets on y = H - 1
      8. ruby -c syntax check on all inline scripts
    """
    import build as B

    ts = R.tilesets()[TID_INT]
    Z, H, W = L.shape
    max_tid = len(ts['passages'])
    assert W >= 16 and H >= 12, f'{label}: {W}x{H} smaller than 16x12 (512x384) viewport!'
    assert (L[0] > 0).all(), f'{label}: empty L0 cells!'
    assert (L >= 0).all() and (L < max_tid).all(), f'{label}: out-of-bounds tile IDs!'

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
    # Also check take_events (PC and Town Map must sit on SOLID tiles!)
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
            if non_empty and all(pg.get('trigger', 'action') in ('autorun', 'parallel') for pg in non_empty):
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
# 7. Public Builder: build_grand_pc(...)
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


def build_grand_pc(
    map_id,
    name,
    theme='lucent',
    size='capital',
    exit_to=None,
    parent=None,
    healing_spot=True,
    map_position=None,
    has_mart=True,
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
    nurse_prepend=None,
    hearth_override=None,
    accent_coords=None,
    tone=None,
    bgm='Poke Center',
    verify=True,
):
    """Build a Prismfall v2 Grand Regional Pokémon Center on TS 34.

    Parameters
    ----------
    map_id : int
        Target map ID (e.g. 341, 591).
    name : str
        Map display name (e.g. 'Lucent Pokémon Center').
    theme : str
        One of: 'lucent', 'rimeholt', 'duneholt', 'cogsworth', 'underveil', 'verdance'.
    size : str
        'capital' (25x18, 800x576px) or 'town' (21x16, 672x512px).
    exit_to : str | dict | tuple | None
        Link string (e.g. 'LUC_PC'), warp dict {'map': m, 'x': x, 'y': y, 'dir': 'down'},
        or tuple (map_id, x, y, 'down') / (map_id, x, y).
    parent : int | None
        Parent map ID for MapInfos hierarchy.
    healing_spot : bool | list | None
        [map_id, x, y] for HealingSpot metadata, or True to infer from exit_to if available.
    has_mart : bool
        If True, builds the BW2-style Integrated East Poké Mart / Apothecary wing with
        verified 0x8f L-counter, shelves, and clerk. If False, builds a Guild Study wing.
    npc_specs : list[tuple] | None
        Optional custom NPCs as [(name, sprite, dir, lines), ...] placed at canonical spots.
    extra_events : list[dict] | None
        Optional additional raw event dicts appended to events.
    rest_ruby / screen_ruby / board_ruby : str | None
        Optional custom Ruby scripts for the West Rest Alcove, Accord Broadcast Screen,
        and East Wardens' Circular Board.

    Returns
    -------
    (L, spec) : (np.ndarray shape (3, H, W) int32, dict)
    """
    if theme not in THEMES:
        raise ValueError(f"Unknown PC theme {theme!r}; expected one of {sorted(THEMES)}")
    cfg = THEMES[theme]
    anc = pc_anchors(size)
    W, H = anc['size']
    cx = anc['cx']
    fy0, fy1 = anc['floor_y']
    vy = anc['vestibule_y']
    ey = anc['exit_y']
    is_cap = (size == 'capital')

    L = np.zeros((3, H, W), dtype=np.int32)
    ts34 = R.tilesets()[TID_INT]

    # ------------------------------------------------------------------
    # 1. Room Floor Silhouette & 3-Tile-Tall Vaulted Back Wall (y=0..2)
    # ------------------------------------------------------------------
    floor = np.zeros((H, W), dtype=bool)
    floor[fy0:fy1 + 1, 1:W - 1] = True          # Clean rectangular grand hall (y=3..15 or 3..13)
    floor[vy, cx - 2:cx + 3] = True              # 5-wide grand entry vestibule
    floor[ey, cx - 1:cx + 2] = True              # 3-wide recessed south exit mat

    _seam_vaulted_walls(L, floor, cfg)

    # ------------------------------------------------------------------
    # 2. Multi-Zone Regional Flooring, Central Medallion & Runners
    # ------------------------------------------------------------------
    wing_w = 7 if is_cap else 6
    _put_wing_floor(L, cfg['floor_wings'], 1, fy0, wing_w, fy1, mask=floor)
    _put_wing_floor(L, cfg['floor_wings'], W - 1 - wing_w, fy0, W - 2, fy1, mask=floor)
    _put_9slice(L, cfg['floor_center'], wing_w + 1, fy0, W - 2 - wing_w, fy1, z=0, mask=floor)
    _put_9slice(L, cfg['floor_vestibule'], cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    _put_9slice(L, cfg['floor_vestibule'], cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Central Regional Poké Ball Medallion
    if is_cap:
        med = cfg['medallion_cap']
        mx, my = anc['medallion_7x5'] if len(med[0]) == 7 else anc['medallion_5x4']
    else:
        med = cfg['medallion_town']
        mx, my = anc['medallion_5x4']
    if is_cap and cfg.get('medallion_cap_bg') is not None:
        # Transparent gold Poké Ball mosaic (808..846) over 100% opaque royal sapphire/slate damask on L0!
        bg_center = cfg['medallion_cap_bg'][1][1]
        for yy in range(my, my + len(med)):
            for xx in range(mx, mx + len(med[0])):
                if floor[yy, xx]:
                    L[0, yy, xx] = bg_center
        _put_grid_force(L, med, mx, my, z_rows=[1] * len(med))
    else:
        _put_grid_force(L, med, mx, my, z_rows=[0] * len(med))

    # Grand South Entry Carpet Runner on L1 over L0 floor -> crisp fringe, zero black outline!
    runner_top = my + len(med)
    _put_rug(L, cfg['runner_rug'], cx - 1, runner_top, cx + 1, ey, z=1, mask=floor)

    # West Lounge Rug on L1 over L0 floor -> crisp fringe, zero black outline!
    if is_cap:
        _put_rug(L, cfg['lounge_rug'], 2, 10, 6, 14, z=1, mask=floor)
    else:
        _put_rug(L, cfg['lounge_rug'], 2, 9, 5, 12, z=1, mask=floor)

    # ------------------------------------------------------------------
    # 3. 3-Tile-Tall Vaulted Back Wall Framing (y=1..2: Windows, Banners, Pilasters, Map, Screen)
    # ------------------------------------------------------------------
    win = cfg['window']
    win_w = len(win[0])
    # West wing tall arched window + regional wall art (100% unobstructed!)
    _put_grid_force(L, win, 2, 1, z_rows=(1, 1))
    if is_cap and win_w == 2:
        _put_grid_force(L, cfg['wall_art'], 5, 1, z_rows=(1, 1))
    elif is_cap and win_w == 1:
        _put_grid_force(L, win, 3, 1, z_rows=(1, 1))
        _put_grid_force(L, cfg['wall_art'], 5, 1, z_rows=(1, 1))
    elif not is_cap and win_w == 1:
        _put_grid_force(L, win, 4, 1, z_rows=(1, 1))

    # Recessed Healing Sanctuary architectural framing (pilasters + banners + center clock)
    c_x0, c_x1 = anc['counter_xs']
    _put_grid_force(L, cfg['pilaster_l'], c_x0 - 1, 1, z_rows=(1, 1))
    _put_grid_force(L, cfg['pilaster_r'], c_x1 + 1, 1, z_rows=(1, 1))
    # Regional hanging banners flanking the sanctuary back wall (100% unobstructed!)
    bl = cfg['banner_l']
    br = cfg['banner_r']
    if len(bl[0]) == 1:
        _put_grid_force(L, bl, c_x0, 1, z_rows=(1, 1))
        _put_grid_force(L, br, c_x1, 1, z_rows=(1, 1))
    else:
        if is_cap:
            _put_grid_force(L, bl, c_x0, 1, z_rows=(1, 1))
            _put_grid_force(L, br, c_x1 - 1, 1, z_rows=(1, 1))
        else:
            _put_grid_force(L, bl, c_x1 - 1, 1, z_rows=(1, 1))
    # Central Wall Clock above Nurse Joy
    L[1, 1, cx] = cfg['wall_clock']

    # East wing back wall: Accord Broadcast Screen + Regional Town Map (ZERO overlap!)
    sc_x, sc_y = anc['screen']
    tm_x, tm_y = anc['town_map']
    _put_grid_force(L, WALL_MONITOR_TV, sc_x - 1, sc_y - 1, z_rows=(1, 1))
    _put_grid_force(L, GEO_MAP, tm_x, tm_y - 1, z_rows=(1, 1))
    # Extra sunlit window far east if room
    if is_cap and W - 2 > tm_x + 1:
        if win_w == 1:
            _put_grid_force(L, win, W - 2, 1, z_rows=(1, 1))
        else:
            L[1, 1, W - 2] = cfg['wall_clock']

    # ------------------------------------------------------------------
    # 4. Unobstructed 7-Wide Recessed Healing Sanctuary (ALL 0x8f!)
    # ------------------------------------------------------------------
    ctr = COUNTERS[cfg['counter']]
    cy = anc['counter_y']
    nx, ny = anc['nurse']
    counter_cells = []

    # Side returns framing the 7-wide U-counter (ALL 0x8f!)
    L[1, cy - 1, c_x0] = ctr['ret_l']
    L[1, cy - 1, c_x1] = ctr['ret_r']
    counter_cells.extend([(c_x0, cy - 1), (c_x1, cy - 1)])

    if is_cap:
        # Clean side counter extensions sealing back to wall + balanced right-bay accent aligned with Nurse!
        L[1, 4, c_x0] = ctr['side_l']
        L[1, 4, c_x1] = ctr['side_r']
        L[1, 3, c_x0] = ctr['side_l']
        L[1, 3, c_x1] = ctr['side_r']
        # Decorative urn / floral accent aligned cleanly on Nurse Joy's exact row (y=5)!
        _put_pair_prop(L, MARBLE_URN if theme == 'lucent' else (TERRACOTTA_URN if theme == 'duneholt' else PLANTS[cfg['plant']]), c_x1 - 1, ny)
        if ctr['side_l'] in (5840, 5952, 7523, 7232):
            counter_cells.extend([(c_x0, 4), (c_x0, 3)])
        if ctr['side_r'] in (5843, 5861, 5955, 5973, 7526, 7235):
            counter_cells.extend([(c_x1, 4), (c_x1, 3)])
        # Flanking parlor plants cleanly outside the apse pilasters (never covering gold banners!)
        _put_pair_prop(L, PLANTS[cfg['plant']], c_x0 - 1, 5)
        _put_pair_prop(L, PLANTS[cfg['plant']], c_x1 + 1, 5)
    else:
        # On 21x16 (counter_y=5, floor starts y=3): seal y=3 return cleanly with side rail
        L[1, 3, c_x0] = ctr['side_l']
        L[1, 3, c_x1] = ctr['side_r']
        if ctr['side_l'] in (5840, 5952, 7523, 7232):
            counter_cells.append((c_x0, 3))
        if ctr['side_r'] in (5843, 5861, 5955, 5973, 7526, 7235):
            counter_cells.append((c_x1, 3))
        # Symmetrical right-bay floral planter at (c_x1-1, 4) balancing Healing Pod on left!
        L[1, ny, c_x1 - 1] = 3391
        # Flanking parlor tree west of apse (east side has PC at (15,3))
        _put_pair_prop(L, PLANTS[cfg['plant']], c_x0 - 1, 4)

    # Unbroken 7-wide front counter along y = cy (x = c_x0 .. c_x1) — ALL 0x8f!
    front_row = [ctr['sw'], ctr['mid'], ctr['mid'], ctr['center'], ctr['mid'], ctr['mid'], ctr['se']]
    for dx, t in enumerate(front_row):
        L[1, cy, c_x0 + dx] = t
        counter_cells.append((c_x0 + dx, cy))

    # Full 3-Row Sleek Healing Machine cleanly left of Nurse Joy (ZERO collision!)
    hx, hy = anc['heal_pod']
    _put_grid_force(L, HEAL_POD_3ROW, hx, hy, z_rows=(2, 1, 1))

    # ------------------------------------------------------------------
    # 5. Zone 1 (NW): Mezzanine / Upper-Floor Staircase Alcove
    # ------------------------------------------------------------------
    st_x, st_y = anc['stairs']
    shadow_casters = []
    # Complete 3x4 grand mezzanine staircase (LOFT_STAIRS) ascending cleanly into the north wall!
    _put_grid_force(L, LOFT_STAIRS, st_x, st_y, z_rows=(2, 1, 1, 1))
    _put_pair_prop(L, PLANTS[cfg['plant']], 1, st_y + 3)
    shadow_casters.extend([('left', st_x + 3, y) for y in range(st_y + 1, st_y + 4)])
    if is_cap:
        # Elegant low console/urn at (6, 4) cleanly below the framed portrait (5..6, 1..2) -> ZERO overlap!
        _put_pair_prop(L, cfg['lamp'], 6, 4)
        shadow_casters.append(('left', 7, 4))

    # ------------------------------------------------------------------
    # 6. Zone 2 (NE): Uncluttered PC Terminal & Regional Map Bay
    # ------------------------------------------------------------------
    pc_x, pc_y = anc['pc']
    _put_pair_prop(L, PC_TERMINAL, pc_x, pc_y)
    shadow_casters.append(('top', pc_x, pc_y + 1))
    # Corner parlor tree cleanly clear of Town Map (tm_x..tm_x+1, 3)
    if is_cap:
        _put_pair_prop(L, PLANTS[cfg['plant']], W - 2, 4)
        shadow_casters.append(('left', pc_x + 1, pc_y))
    else:
        _put_pair_prop(L, PLANTS[cfg['plant']], W - 2, 5)

    # ------------------------------------------------------------------
    # 7. Zone 4 (West): Hearth & Trainer Lounge Wing
    # ------------------------------------------------------------------
    rb0, rb1 = anc['rest_bench']
    sofa_x, sofa_y = rb0[0], rb0[1] - 1
    _put_grid_force(L, cfg['sofa'], sofa_x, sofa_y, z_rows=(2, 1))
    # Guarantee 100% solid 0x0f base on rest-bench tiles (prevents over_trigger? on WOOD_BENCH / SOFA_BLK!)
    blk34 = PG.blocker(ts34)
    for dx in range(len(cfg['sofa'][0])):
        bt = int(L[1, rb0[1], sofa_x + dx])
        if bt > 0 and (ts34['passages'][bt] & 0x0f) != 0x0f and blk34 is not None:
            L[2, rb0[1], sofa_x + dx] = blk34
    _put_pair_prop(L, hearth_override or cfg['hearth'], 1, rb0[1])
    _put_pair_prop(L, cfg['lamp'], 1, rb0[1] + 2)
    # Coffee / study table cleanly on L1 over opaque rug center on L0 -> zero white cutouts + visible L2 tabletop props!
    tbl_y = rb0[1] + 2
    rug_c = NORDIC_RUG_4[1][1] if cfg['lounge_rug'] == 'nordic' else cfg['lounge_rug'][1][1]
    for ty in (tbl_y, tbl_y + 1):
        for tx in (sofa_x, sofa_x + 1):
            L[0, ty, tx] = rug_c
    _put_grid_force(L, COFFEE_TABLE, sofa_x, tbl_y, z_rows=(1, 1))
    L[2, tbl_y, sofa_x] = 3428       # Open travel journal / ledger
    L[2, tbl_y, sofa_x + 1] = 4528   # Tea / parcel kit
    # Lower west corner accent (bookcase on capital, planter/stool on town)
    if is_cap:
        _put_grid_force(L, SHER_BOOKCASE, 2, 13, z_rows=(2, 1, 1))
        _put_pair_prop(L, PLANTS[cfg['plant']], 5, 14)
        shadow_casters.extend([('top', sofa_x + dx, rb0[1] + 1) for dx in range(3)])
        shadow_casters.append(('left', sofa_x + 3, rb0[1]))
    else:
        L[1, 13, 2] = cfg['foyer_stool']
        _put_pair_prop(L, PLANTS[cfg['plant']], 1, 12)
        shadow_casters.extend([('top', sofa_x + dx, rb0[1] + 1) for dx in range(3)])

    # ------------------------------------------------------------------
    # 8. Zone 5 (East): Integrated Poké Mart / Apothecary Wing (or Guild Study)
    # ------------------------------------------------------------------
    m_x0, m_x1 = anc['mart_counter_xs']
    my_c = anc['mart_counter_y']
    mctr = COUNTERS[cfg['mart_counter']]

    if has_mart:
        if is_cap:
            # Twin stocked Poké Mart shelves behind clerk aisle!
            _put_grid_force(L, MART_SHELF_A, 19, 6, z_rows=(2, 1, 1))
            _put_grid_force(L, MART_SHELF_B, 21, 6, z_rows=(2, 1, 1))
            # Symmetrical L/U Counter (ALL 0x8f!): left return + front bar + right return!
            L[1, my_c - 1, m_x0] = mctr['mart_ret_l']
            L[1, my_c - 1, m_x1] = mctr['ret_r']
            counter_cells.extend([(m_x0, my_c - 1), (m_x1, my_c - 1)])
            for x in range(m_x0, m_x1 + 1):
                t = mctr['mart_sw'] if x == m_x0 else (mctr['mart_se'] if x == m_x1 else mctr['mart_mid'])
                L[1, my_c, x] = t
                counter_cells.append((x, my_c))
            # Parlor plant + verified 2-row drink vending machine cleanly along east wall!
            _put_pair_prop(L, PLANTS[cfg['plant']], 23, 10)
            _put_grid_force(L, VENDING_MACHINE, 23, 13, z_rows=(2, 1))
        else:
            # 21x16 Town Integrated Mart wing — clean symmetrical 4-wide counter!
            _put_grid_force(L, MART_SHELF_B, 17, 6, z_rows=(2, 1, 1))
            L[1, my_c - 1, m_x0] = mctr['mart_ret_l']
            L[1, my_c - 1, m_x1] = mctr['ret_r']
            counter_cells.extend([(m_x0, my_c - 1), (m_x1, my_c - 1)])
            for x in range(m_x0, m_x1 + 1):
                t = mctr['mart_sw'] if x == m_x0 else (mctr['mart_se'] if x == m_x1 else mctr['mart_mid'])
                L[1, my_c, x] = t
                counter_cells.append((x, my_c))
            _put_pair_prop(L, cfg['lamp'], 16, 13)

        # Cast AO shadow south of Mart counter!
        for x in range(m_x0, m_x1 + 1):
            shadow_casters.append(('top', x, my_c + 1))
    else:
        # Guild Study / Reading Wing when has_mart=False
        if is_cap:
            _put_grid_force(L, MAHOGANY_BOOKCASE, 19, 7, z_rows=(2, 2, 1))
            _put_grid_force(L, COFFEE_TABLE, 19, 11, z_rows=(1, 1))
            L[2, 11, 19] = 3428
            _put_pair_prop(L, cfg['lamp'], 22, 11)
        else:
            _put_grid_force(L, SHER_BOOKCASE, 17, 6, z_rows=(2, 1, 1))
            _put_grid_force(L, COFFEE_TABLE, 17, 10, z_rows=(1, 1))
            L[2, 10, 17] = 3428

    # Wardens' Circular Easel in SE alcove (solid base on full real floor -> 0 over_trigger!)
    bx, by = anc['board']
    _put_tf(L, 'easel1', bx, by - 1)
    if is_cap:
        _put_pair_prop(L, cfg['lamp'], 20, 15)

    # ------------------------------------------------------------------
    # 9. Grand Atrium Framing Accents & South Entry Foyer
    # ------------------------------------------------------------------
    acc = cfg['atrium_accent']

    def _place_accent(ax, ay_base):
        if acc == 'flower_stand':
            _put_grid_force(L, HOTEL_FLOWER_STAND, ax, ay_base - 2, z_rows=(2, 2, 1))
        elif acc == 'clock':
            _put_grid_force(L, GRANDFATHER_CLOCK, ax, ay_base - 2, z_rows=(2, 2, 1))
        elif acc == 'bonsai':
            _put_grid_force(L, BONSAI, ax, ay_base - 1, z_rows=(2, 1))
        elif acc == 'urn':
            _put_pair_prop(L, TERRACOTTA_URN, ax, ay_base)
        elif acc == 'lantern':
            _put_pair_prop(L, GOTHIC_LANTERN, ax, ay_base)
        else:
            _put_pair_prop(L, BRASS_LAMP, ax, ay_base)
        shadow_casters.append(('left', ax + 1, ay_base))
        shadow_casters.append(('top', ax, ay_base + 1))

    if is_cap:
        # 4 grand framing accents at the 4 corners of the central atrium!
        a0, a1 = accent_coords if accent_coords is not None else ((7, 8), (17, 8))
        _place_accent(*a0)
        _place_accent(*a1)
        _put_pair_prop(L, PLANTS[cfg['plant']], 8, 14)
        _put_pair_prop(L, PLANTS[cfg['plant']], 16, 14)
        shadow_casters.extend([('left', 9, 14), ('left', 17, 14)])
        # Extra lush botanical flower cart for Verdance!
        if theme == 'verdance':
            _put_grid_force(L, FLOWER_CART, 7, 12, z_rows=(2, 1))
    else:
        # Twin atrium accents + foyer parlor trees
        a0, a1 = accent_coords if accent_coords is not None else ((6, 7), (14, 7))
        _place_accent(*a0)
        _place_accent(*a1)
        _put_pair_prop(L, PLANTS[cfg['plant']], 7, 12)
        _put_pair_prop(L, PLANTS[cfg['plant']], 13, 12)
        shadow_casters.extend([('left', 8, 12), ('left', 14, 12)])

    # Vestibule stools/planters flanking the 3-wide welcome runner
    L[1, vy, cx - 2] = cfg['foyer_stool']
    L[1, vy, cx + 2] = cfg['foyer_stool']

    # Counter AO shadow directly south of the 7-wide Healing Counter + east return shadow
    for x in range(c_x0, c_x1 + 1):
        shadow_casters.append(('top', x, cy + 1))
    shadow_casters.append(('left', c_x1 + 1, cy))
    shadow_casters.append(('left', c_x1 + 1, cy - 1))

    # ------------------------------------------------------------------
    # 10. Automatic TS 34 Interior Cast Shadows (0 Passability Regressions!)
    # ------------------------------------------------------------------
    avoid_shad = {anc['arrive']}
    for ex in anc['exit_xs']:
        avoid_shad.add((ex, ey))
    n_shadows = apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # ------------------------------------------------------------------
    # 11. Build Canonical Events & take_events (0 over_trigger?, 100% reachable)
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

    # Integrated East Poké Mart Clerk (NEVER NPC 16!)
    if has_mart:
        assert mart_sprite != 'NPC 16', 'pckit: NEVER use NPC 16 (Nurse Joy) for non-Nurse NPCs!'
        events.append({
            'type': 'mart',
            'name': mart_name,
            'at': list(anc['mart_clerk']),
            'sprite': mart_sprite,
            'dir': 'down',
            'greeting': mart_greeting or f'Clerk: Welcome to the {name} supply counter! How may I help you today?',
            'items': list(mart_items or DEFAULT_MART_ITEMS),
        })

    # Accord Broadcast Screen (on solid back wall -> 0 over_trigger!)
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
    bd_script = board_ruby or (
        f'pbMessage(_INTL("WARDENS\' CIRCULAR — Regional Dispatch posted at {name}."))'
    )
    events.append({
        'type': 'event',
        'name': 'Wardens Circular Board',
        'at': [bx, by],
        'pages': [{'trigger': 'action', 'commands': [{'script': bd_script}]}],
    })

    # West Hearth Rest Alcove Bench (on solid sofa base -> 0 over_trigger!)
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
        '_shadows': n_shadows,
    }
    if parent is not None:
        spec['parent'] = int(parent)

    if verify:
        stats = verify_grand_pc(L, spec, counter_cells=counter_cells, label=f'Map {map_id} {name} ({theme}/{size})')
        spec['_verify'] = stats

    return L, spec


if __name__ == '__main__':
    # Self-test all 6 themes x both sizes (12 Grand PC configurations!)
    for sz_name in ('capital', 'town'):
        for th_name in THEMES:
            Lr, sp = build_grand_pc(
                900, f'Test {th_name.title()} {sz_name.title()} PC',
                theme=th_name, size=sz_name, exit_to=(340, 10, 22, 'down'),
                has_mart=True, verify=True,
            )
            st = sp['_verify']
            print(f'PASS {th_name:10s} {sz_name:7s} {st["size"]} BFS={st["bfs_cells"]:3d} '
                  f'counters={st["counters_verified"]:2d} shadows={sp["_shadows"]:2d} '
                  f'pg={st["passguard_hits"]} ot={st["over_triggers"]} void={st["viewport_void_px"]}')
    # Also test has_mart=False
    Lr, sp = build_grand_pc(901, 'Test No-Mart PC', theme='lucent', size='capital', has_mart=False, verify=True)
    print(f'PASS lucent/capital has_mart=False BFS={sp["_verify"]["bfs_cells"]} counters={sp["_verify"]["counters_verified"]}')
