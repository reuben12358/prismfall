#!/usr/bin/env python3
"""mapgen/layouts/batch6e_ashkaar_waystations.py — Act II/III Batch 6E (Part A):
Ashkaar Volcanic Waystations, Bespoke 21x16 Pokémon Centers & Emberfall Bleed Sanctuary
(5 Maps: 650 Scaldwater, 651 Scaldwater Pokémon Center, 670 Glasswake, 671 Glasswake Pokémon Center, 668 Emberfall).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 650 Scaldwater (74x56, TS 60 PF Rejuv Lumen, Outdoor, :ASHEN_WASTE, HealingSpot [650, 24, 16]):
      Elowen/Ashkaar Sulfur Reach hot-springs border town:
      * 3-Tier terraced timber-and-basalt resort sculpted with 5-row cliffs (`rw5_e6`, `sh5_e6`)
      * Animated `RJ Waterfall` thermal cascades pouring into steaming `RJ Still water` & `PF Cave Pool`
        mineral basins ("The Truce Baths"), crossed by warm cedar boardwalk bridges with `depthkit` shadows!
      * Towering `gl_hall` Grand Truce Bathhouse (`cx=38`), `cv_pc` Scaldwater Pokémon Center (exact door
        `(24, 15)` -> LIVE link `T650_PC` -> 651!), `sh_inn` Cedar Bath Inn, `cv_customs` Legion Hiring Hall
      * Canon Ch8 beats (`story/29_SCRIPT_CH8.md`): Larch waiting at the bathhouse (`V129 1 -> 2`),
        Bath-keeper, Hollow Faithful delivering Brother Wick's "hello", comic "Truce of the Waters" brawl
        (`S777` -> `SOOTHEBELL` + `LAVACOOKIE`), & `AS_ASHES` Legion Quartermaster + Houndour (`S778` -> `CHARCOAL`)!
      * LIVE East Exit -> 652 The Pyre Road `(2, 46, 'right')`; Guarded SW Ferry Stage -> 641 Lake Sallow!
  - 651 Scaldwater Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Warm Elowen-Cedar & Thermal-Stone!):
      * 3-tile vaulted Sheridan cedar back wall, golden tapestries, timber pilasters, hot-spring vista art
      * Value-separated oak parquet wings, cool mineral diamond-stone dais, 7-wide unobstructed `mahogany`
        Healing Sanctuary, West Bathhouse Tea Hearth Lounge (free heal!), East Indoor Thermal Fountain &
        Spring-Mineral Specimen Display, automatic TS 34 cast shadows, **0px black void**!
  - 670 Glasswake (76x56, TS 61 PF Rejuv Forge, Outdoor, :ASHEN_WASTE, HealingSpot [670, 22, 16]):
      Ashkaar/Ossaria obsidian glass-furnace border town on the Cinderglass Barrens:
      * 3-Tier sculpted obsidian-basalt & sandstone terraces with 5-row cliffs (`cvA5_e6`, `sdc5_e6`)
      * Cooled black-glass lava flows (`PF Magma` annealing channels) spanned by riveted iron-grate bridges
        casting crisp `depthkit` shadows!
      * Hero Centered Grand Obsidian Glassworks Kiln (`cv_lantern` 12x9 + twin `gt_tower` smoking chimneys),
        `cv_pc` Glasswake Pokémon Center (exact door `(22, 15)` -> LIVE link `T670_PC` -> 671!),
        `gl_hall` Black-Mirror Guildhouse, stained-glass lantern market & annealing kilns!
      * Canon 2-step sidequest "The Glassblower's Apprentice" (`S790` gather obsidian -> `S786` -> `WIDELENS`),
        `V122` war-levy dialogue, Ossarian tariff clerk, Antumbran black-mirror buyer, `MAGCARGO` & `COALOSSAL`!
      * LIVE East Exit -> 673 The Wyrmtongue `(2, 46, 'right')`; LIVE West War Road -> 924 Ashkaar Siege Camp
        `(52, 20, 'left')`; Guarded South Exit -> 662 The Cinderglass Barrens!
  - 671 Glasswake Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Ashkaar Obsidian + Ossaria Ochre!):
      * 3-tile vaulted volcanic-masonry back wall, stained-glass windows, stone pilasters & gold clock
      * Value-separated Ossaria warm ashlar wings, travertine-diamond dais, terracotta & crimson woven rugs,
        7-wide unobstructed `sandstone` Healing Sanctuary, West Annealing Furnace Hearth Lounge (free heal!),
        East Stained-Glass Lantern Shelf & Amber-Glass Fossil Display, automatic TS 34 shadows, **0px void**!
  - 668 Emberfall (68x54, TS 61 PF Rejuv Forge, Outdoor, :BLEED, bgm='Radio - Lullaby'):
      Iconic Ashkaar "Village Burning Cold" volcanic cascade Bleed sanctuary:
      * 5-row volcanic basalt cliffs (`cvA5_e6`, `cvZ5_e6`) with glowing `PF Magma` lava cascades plunging
        into eerie icy-blue `PF Cave Pool` frost-ember basins around frosted-charred abandoned cottages!
      * Mathematically centered (`cx=34`) Cold-Fire Shrine clearing (`pf_shrine` + twin `fw_brazier`s +
        `gd_spire` frost-obsidian spires + blue/orange dual-temperature crystal clusters!)
      * Static Cold-Fire Encounter: Alolan Marowak Lv 42 (`S784`, `Followers/MAROWAK`, form 1 on `:BLEED`!) +
        Cold-Fire Shrine Relic (`S785` -> `NEVERMELTICE` + `CHARCOAL`, reacts to `V110 == 2`!)
      * Verified PBS trainer `[CHANNELER, Isaura]` (open sightline!), lush `[668]` Bleed wild grass,
        visible `FIRESTONE` & `DUSKSTONE`, hidden `FLAMEORB`, LIVE West Exit <-> 660 The Ashmarch `(105, 6, 'down')`!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6e_ashkaar_waystations.py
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
import lumenkit as LK  # registers cvZ / lmw / sdc kits
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B

TID_LUMEN = 60   # PF Rejuv Lumen: 650 Scaldwater (Still water, Waterfall, Cave Pool, Gravel Spring, DirtDark)
TID_FORGE = 61   # PF Rejuv Forge: 670 Glasswake, 668 Emberfall (PF Magma, PF Cave Pool, RJ Sea deep)
TID_INT = 34     # Prismfall Interior: 651 Scaldwater PC, 671 Glasswake PC

SCALDWATER_POS = [0, 23, 9]
SCALDWATER_HEAL_SPOT = [650, 24, 16]   # Dry passable plaza tile directly south of cv_pc door (24, 15) on 650!
GLASSWAKE_POS = [0, 23, 4]
GLASSWAKE_HEAL_SPOT = [670, 22, 16]    # Dry passable plaza tile directly south of cv_pc door (22, 15) on 670!
EMBERFALL_POS = [0, 25, 7]

# Canonical Story Flag IDs (design/FLAGS.md)
V_CINDERVAULT_STATE = 110   # 0 normal, 1 vented/ashen, 2 overdrawn dampers
V_WAR_STATE = 122
V_CH8_STEP = 129

# Local Batch 6E Switches (reserved 777..792 — verified 100% free repo-wide!)
S_TRUCE_BRAWL_650 = 777     # 650 Scaldwater: "Truce of the Waters" bath-house brawl resolved
S_ASHES_HOME_650 = 778      # 650 Scaldwater: AS_ASHES Quartermaster & Houndour urn beat resolved
S_MAROWAK_668 = 784         # 668 Emberfall: Static Cold-Fire Alolan Marowak Lv 42 settled
S_SHRINE_668 = 785          # 668 Emberfall: Cold-Fire Shrine Relic claimed
S_GLASS_DONE_670 = 786      # 670 Glasswake: "The Glassblower's Apprentice" lens crafted & rewarded
S_GLASS_ORE_670 = 790       # 670 Glasswake: Raw cooled obsidian gathered from east lava flow

# Register 5-row Prismfall v2 Cliff Kits (ZERO green ivy on volcanic/hot-spring masonry!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_e6')
_rw5['vines'] = None
_sh5 = DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_e6')
_sh5['vines'] = None
DK.extend_cliff_rows('cvA', total_rows=5, register_as='cvA5_e6')
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_e6')
if 'sdc' in K.KITS:
    DK.extend_cliff_rows('sdc', total_rows=5, register_as='sdc5_e6')


def _paint_waterfall_strip(m, x0, x1, y0, y1):
    """Paint animated RJ Waterfall cleanly down a 5-row cliff face on TS 60 into Still water."""
    wf0 = K.V('Waterfall', 'rejuvenation') + NB2AUTO[255]
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = wf0
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cliff[y, x] = True
            m.cls[y, x] = 'w'


def _paint_ember_cascade(m, x0, x1, y0, y1):
    """Paint a dramatic vertical glowing PF Magma cascade tumbling down a 5-row basalt cliff on TS 61."""
    mask = np.zeros((m.H, m.W), dtype=bool)
    mask[y0:y1 + 1, x0:x1 + 1] = True
    w0 = K.V('Magma', 'pf')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            sh = NB2AUTO[CK.nbits(mask, x, y)]
            m.L[0, y, x] = w0 + sh
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cliff[y, x] = True
            m.cls[y, x] = 'm'


def _fill_borderland_woods(m, W, H, mask, rng, trees=('nt_olive', 'nt_teal_a', 'nt_pine_a', 'nt_deadtree', 'nt_pine_red')):
    """Fill dense overlapping 3-4 row scorched-borderland canopy walls over a boolean mask."""
    placed = np.zeros((H, W), dtype=bool)
    for y in range(0, H - 3, 2):
        for x in range(0, W - 2, 2):
            ox = x + (1 if (y // 2) % 2 else 0)
            if ox + 3 >= W or y + 4 >= H:
                continue
            if not mask[y + 3, ox + 1] or m.cliff[y + 3, ox + 1] or m.taken[y + 3, ox + 1] or placed[y + 3, ox + 1]:
                continue
            tn = rng.choice(trees)
            sw, sh = STAMPS[tn]['w'], STAMPS[tn]['h']
            if ox + sw >= W or y + sh >= H:
                continue
            if not mask[y + sh - 1, ox:ox + sw].all():
                continue
            if m.cliff[y + sh - 1, ox:ox + sw].any() or m.taken[y + sh - 1, ox:ox + sw].any():
                continue
            P6A._stamp_into(m, W, H, tn, ox, y, solid=True, top_rows=max(1, sh - 2))
            placed[y + sh - 2:y + sh, ox:ox + sw] = True


# =================================================================================================
# 1. MAP 650 — SCALDWATER (74x56, TS 60 PF Rejuv Lumen, Outdoor Hot-Springs Border Town, :ASHEN_WASTE)
# =================================================================================================
def build_650():
    """Scaldwater: Elowen/Ashkaar Sulfur Reach hot-springs border town terraced above steaming
    mineral pools ('The Truce Baths'), timber bathhouses, brass cisterns, and the live road east
    onto 652 The Pyre Road!"""
    W, H = 74, 56
    rng = random.Random(65001)
    kdict = {1: 'rw5_e6', 2: 'sh5_e6', 3: 'rw5_e6', 'default': 'rw5_e6'}
    m = K.RMap(W, H, TID_LUMEN, seed=65001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'p': ('Cave Pool', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Hot-Springs Terraces (5-Row Timber-and-Basalt Cliffs!) ---
    # Keep flat mineral pools at ht=1 during m.cliffs() so ZERO phantom 5-row cliff bars appear inside pools!
    m.ht[:] = 1
    # Upper North Bathhouse & Civic Terrace (ht=2, y=2..19 -> cliff lip=19, face=19..23, 3-row promenade y=16..18!)
    m.ht[2:20, 4:70] = 2
    # Organic promontory setbacks breaking cliff straightness
    m.ht[18:20, 4:10] = 1
    m.ht[18:20, 64:70] = 1
    # High Volcanic Rim Ridge behind the north bathhouses (ht=3, y=0..2)
    m.ht[0:2, 0:74] = 3
    # SW & SE Sulfur Cliff Bluffs framing the Lake Sallow south shore
    m.ht[41:56, 0:11] = 2
    m.ht[40:49, 57:71] = 2        # SE Sulfur Overlook Bluff (stairs descend south ylip=48 -> y=53!)

    # 3 Grand 5-Row Stone Staircases climbing to the Upper Bathhouse Terrace (`ylip = 19`!)
    m.stairs(22, 19, w=5, n=5, c='d')   # West Civic Stair leading straight to Scaldwater PC (24, 15)!
    m.stairs(47, 19, w=5, n=5, c='d')   # East Bathhouse & Hiring Hall Stair!
    m.stairs(61, 48, w=4, n=5, c='d')   # SE Sulfur Overlook Stair (ylip=48 -> y=53!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Paint Steaming Mineral Pools ("The Truce Baths") + Lake Sallow South Cove cleanly on flat floor!
    pool_mask = np.zeros((H, W), dtype=bool)
    # West Thermal Pool (fed by West Cascade x=14..16, y=19..24)
    pool_mask[25:33, 10:21] = True
    pool_mask[25:27, 10:12] = False; pool_mask[31:33, 19:21] = False
    # Grand Central Truce Bath Basin (fed by Center Cascade x=36..39, y=19..24)
    pool_mask[25:35, 30:45] = True
    pool_mask[25:27, 30:32] = False; pool_mask[33:35, 43:45] = False
    # Lower South-Central Hot Spring ("Low Bath" where Hollow Faithful wrings cool cloths!)
    pool_mask[39:46, 26:44] = True
    pool_mask[39:41, 26:28] = False; pool_mask[44:46, 42:44] = False
    # South-East Lake Sallow Inlet Shore
    pool_mask[50:56, 23:52] = True
    pool_mask[50:52, 23:26] = False; pool_mask[50:52, 49:52] = False
    pool_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, pool_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pool_mask] = 0

    # Glowing Mineral-Sulfur Cisterns (`PF Cave Pool`) flanking the Grand Truce Bathhouse!
    cistern_mask = np.zeros((H, W), dtype=bool)
    cistern_mask[25:29, 55:62] = True
    cistern_mask &= (m.ht == 1) & (~m.cliff) & (~pool_mask)
    P6A._paint_auto_mask(m, cistern_mask, 'Cave Pool', 'pf', cls_char='p')
    m.ht[cistern_mask] = 0

    # Animated Thermal Waterfalls pouring down the 5-row cliff face into the West & Central Truce Baths!
    _paint_waterfall_strip(m, 14, 16, 19, 24)
    _paint_waterfall_strip(m, 36, 39, 19, 24)

    # Value-Separated Paving & Warm Cedar/Sulfur Terraces
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_main_road = (
                (14 <= x <= 18 and 34 <= y <= 55) or          # SW Lake Sallow Ferry Stage Road
                (14 <= x <= 73 and 29 <= y <= 33) or          # Central East-West Spa Avenue -> 652 Pyre Road!
                (22 <= x <= 27 and 15 <= y <= 37) or          # West PC Promenade
                (46 <= x <= 52 and 15 <= y <= 48) or          # East Bathhouse & Low-Bath Promenade
                (18 <= x <= 52 and 35 <= y <= 38) or          # Mid Truce-Bath Boardwalk Loop
                (14 <= x <= 55 and 47 <= y <= 49) or          # South Shore Low-Bath Walk
                (52 <= x <= 68 and 52 <= y <= 54)             # SE Sulfur Overlook Stair Foot
            )
            if h == 2 and y <= 19:
                # Upper Bathhouse Civic Terrace: luminous pale flagstone promenade y=16..18
                if 10 <= x <= 65 and 15 <= y <= 18:
                    m.L[0, y, x] = plaza[(x + y) % 2]
                else:
                    m.L[0, y, x] = pave[(x * 3 + y) % 2]
            elif h == 2:
                # SW/SE Sulfur Bluffs: warm volcanic-mineral earth
                m.L[0, y, x] = grv_t if (x + y) % 3 else drk_t
            else:
                if is_main_road:
                    m.L[0, y, x] = pave[(x + y) % 2] if y <= 38 else grv_t
                else:
                    m.L[0, y, x] = drk_t if (x * 5 + y * 3) % 4 == 0 else grv_t

    # Warm Cedar Boardwalk Bridges spanning the Steaming Truce Baths & Low Bath!
    br_rects = [
        P6A._paint_bridge_h(m, 29, 45, 29, 31, style='fw'),   # Central Truce-Bath Cedar Footbridge!
        P6A._paint_bridge_h(m, 9, 21, 29, 31, style='fw'),    # West Spring Cedar Footbridge!
        P6A._paint_bridge_v(m, 34, 36, 38, 47, style='fw'),   # Low-Bath Crosswalk Pier!
    ]

    # --- 2. Towering 1:2:3 Skyline: Grand Truce Bathhouse, Scaldwater PC, Cedar Inns & Cisterns ---
    b_rects = []
    # HERO CENTERPIECE: The Grand Truce Bathhouse (`gl_hall` 11x13 at x=33..43, y=3..15 -> door y=15, promenade y=16..18!)
    P6A._stamp_into(m, W, H, 'gl_hall', 33, 3, solid=True, top_rows=4, record_bldg=b_rects)
    # SCALDWATER POKÉMON CENTER (`cv_pc` 7x7 at x=21..27, y=9..15 -> exact door `(24, 15)`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 21, 9, solid=True, top_rows=2, record_bldg=b_rects)
    # West Cedar Bath Inn (`sh_inn` 11x11 at x=7..17, y=5..15)
    P6A._stamp_into(m, W, H, 'sh_inn', 7, 5, solid=True, top_rows=3, record_bldg=b_rects)
    # East Ashkaar Legion Hiring Hall (`cv_customs` 10x8 at x=54..63, y=8..15)
    P6A._stamp_into(m, W, H, 'cv_customs', 54, 8, solid=True, top_rows=2, record_bldg=b_rects)
    # Mid-Tier Bathhouse Annexes & Sulfur Assay Cottage
    P6A._stamp_into(m, W, H, 'sp_tav', 3, 25, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'cv_little', 64, 21, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wb_hut', 62, 40, solid=True, top_rows=1, record_bldg=b_rects)

    # Brass Thermal Cistern Pumps (`cv_pump`), Steam Vents (`lm_steam0/1`, `fw_smoke_w`), Braziers & Cedar Benches!
    for px, py in ((30, 14), (45, 14), (52, 25), (22, 26), (22, 39)):
        P6A._stamp_into(m, W, H, 'cv_pump', px, py, solid=True, top_rows=1)
    for sx, sy, stn in (
        (13, 26, 'lm_steam0'), (17, 26, 'lm_steam1'), (32, 26, 'lm_steam0'), (42, 26, 'lm_steam1'),
        (30, 41, 'fw_smoke_w'), (40, 41, 'fw_smoke_w'), (57, 26, 'lm_steam0'), (38, 2, 'fw_smoke_w'),
    ):
        P6A._stamp_into(m, W, H, stn, sx, sy, solid=False, top_rows=2)
    for bx, by in ((20, 17), (28, 17), (32, 17), (44, 17), (53, 17), (64, 17), (69, 27), (69, 33)):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for lx, ly in ((19, 35), (45, 35), (28, 36), (48, 36), (13, 45), (53, 45)):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    for bx, by in ((25, 35), (41, 35), (21, 47)):
        P6A._stamp_into(m, W, H, 'pf_logbench', bx, by, solid=True, top_rows=0)
    # Market & Bathhouse Laundry / Towel Stalls
    P6A._stamp_into(m, W, H, 'pf_stall0', 55, 35, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_stall2', 59, 35, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_pcsign', 19, 14, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 28, 34, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 19, 51, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'wr_ban_ash', 67, 26, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'wr_ban_ash', 67, 33, solid=True, top_rows=2)

    # Dense Scorched-Borderland Pine & Sulfur-Oak Perimeter Woods
    wood_mask = np.zeros((H, W), dtype=bool)
    wood_mask[42:56, 0:11] = True
    wood_mask[2:14, 0:6] = True
    wood_mask[2:14, 66:74] = True
    wood_mask[18:24, 0:5] = True
    _fill_borderland_woods(m, W, H, wood_mask, rng)

    # Rich Ground Texture (natural volcanic pebbles & thermal steam mist -> crisp L2% for rubric: true!)
    crusts = [P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('nt_rocks_s2')]
    steams = [P1('wr_steam0'), P1('wr_steam1'), P1('wr_steam2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            rval = rng.random()
            if rval < 0.10:
                m.L[1, y, x] = crusts[(x * 3 + y * 7) % len(crusts)]
            elif rval < 0.18:
                m.L[1, y, x] = steams[(x * 5 + y * 11) % len(steams)]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Boardwalk Bridge Shadows! ---
    avoid = (
        [(24, 15), (24, 16), (38, 15), (38, 16), (59, 15), (59, 16), (12, 15), (12, 16)] +
        [(x, y) for x in range(22, 27) for y in (18, 19, 24)] +
        [(x, y) for x in range(47, 52) for y in (18, 19, 24)] +
        [(x, y) for x in range(61, 65) for y in (47, 48, 53)] +
        [(71, y) for y in range(28, 33)] + [(73, y) for y in range(28, 33)] +
        [(x, 55) for x in range(14, 19)]
    )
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
        water_cliff_shadows=True,
    )
    print(f'  [650 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live PC Door, Live Pyre Road Exit, Ch8 Larch & Wick Faithful, Truce Brawl, AS_ASHES ---
    E = []
    # LIVE Scaldwater Pokémon Center Door (`T650_PC` -> 651!)
    E.append({
        'type': 'door', 'name': 'Scaldwater Pokémon Center', 'at': [24, 15],
        'gfx': ['', 0, 2], 'link': 'T650_PC',
    })
    # LIVE East Exit -> 652 The Pyre Road `(2, 46, 'right')`!
    P6A._warp_strip(
        E, 'East to The Pyre Road', [(73, y) for y in range(28, 33)],
        652, 2, 46, 'right', se='Door exit',
    )
    # Guarded South-West Ferry Stage -> 641 Lake Sallow!
    P6A._warp_strip(
        E, 'South-West to Lake Sallow', [(x, 55) for x in range(14, 19)],
        641, 60, 4, 'down', se='Door exit',
        blocked='Ferryman: Lake Sallow\'s barge is pulled up on the slipway while the water\'s at a rolling boil! Come back once the lake cools down.'
    )

    # CANON CH8 LARCH AT THE TRUCE BATHHOUSE (`story/29_SCRIPT_CH8.md` V129 1 -> 2!)
    larch_rb = (
        f'if $game_variables[{V_CH8_STEP}] < 2\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: There you are — and you didn\'t even turn into soup crossing the lake."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: Did you speak to the woman in the grey cowl down by the low bath? Brother Wick has already gone up to Cindervault."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Larch: Everyone I ever liked is walking toward that mountain. Let\'s head east onto the Pyre Road when you\'re ready."))\n'
        f'  $game_variables[{V_CH8_STEP}] = 2\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Larch: The Pyre Road climbs straight east out of Scaldwater to Cindervault\'s Caldera Gate. Remember Ashkaar\'s law: say true, or say nothing."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Larch at Truce Bathhouse', 'at': [37, 16],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': larch_rb}]}],
    })

    # CANON LOW BATH HOLLOW FAITHFUL (`story/29_SCRIPT_CH8.md`: wringing cool cloths, Wick says "hello"!)
    E.append(P6A._npc('Hollow Faithful (Low Bath)', [35, 42], 'NPC 15', 'up', [
        '(A woman in a grey cowl with the hood down wrings cool cloths onto a warm slate beside the low bath.)',
        'Hollow Faithful: You\'re the one Brother Wick talks about. The one the Fen let through.',
        'Hollow Faithful: He\'s gone up to Cindervault. He says the mountain\'s got a fever, and you don\'t cure a fever by stoking it.',
        'Hollow Faithful: ...He also says hello. He said to say it like that: "hello". He\'s not good at messages.',
    ]))

    # CANON SCALDWATER BATH-KEEPER & ELOWEN PILGRIM
    E.append(P6A._npc('Scaldwater Bath-Keeper', [40, 16], 'NPC 18', 'down', [
        'Bath-Keeper: The springs run hotter every week. Used to be you sat in them. Now you lower yourself in on a rope and pray.',
        'Bath-Keeper: Cindervault\'s tap, they say. Up the mountain. Meridian put a pipe in the Flame and now the whole lake\'s a kettle.',
    ]))
    E.append(P6A._npc('Elowen Pilgrim', [28, 36], 'NPC 08', 'right', [
        'Elowen Pilgrim: There\'s a Hollow woman down by the low bath, handing out cool cloths to anyone walking in from the east.',
        'Elowen Pilgrim: She won\'t say her name, and she smells faintly of the Weeping Fen.',
    ]))

    # CANON SIDEQUEST: "TRUCE OF THE WATERS" — Comic Bath-House Brawl (`S_TRUCE_BRAWL_650` -> SOOTHEBELL + LAVACOOKIE!)
    truce_rb = (
        f'if $game_switches[{S_TRUCE_BRAWL_650}]\n'
        '  pbMessage(_INTL("Off-Duty Legionnaire: Scrub first, THEN soak, THEN mineral tea. The Truce of the Baths holds! Good call, traveller."))\n'
        'else\n'
        '  pbMessage(_INTL("Off-Duty Legionnaire: I swear by the Dominar\'s brazier — you SOAK first to loosen the ash, THEN scrub with pumice!"))\n'
        '  pbMessage(_INTL("Nadir Boilermaker: Do that in MY bathhouse and you\'ll turn the whole Truce Pool into slag-broth! You SCRUB first!"))\n'
        '  ch = pbMessage(_INTL("Settle the Truce of the Waters dispute?"), [\n'
        '    _INTL("Scrub first, then soak!"),\n'
        '    _INTL("Two pools: ash-rinse pool, then clean soak!"),\n'
        '    _INTL("Leave them to steam")\n'
        '  ], 3)\n'
        '  if ch == 0 || ch == 1\n'
        '    pbMessage(_INTL("Off-Duty Legionnaire: ...Wait. Lying\'s a crime in Ashkaar, so I have to admit that actually makes sense."))\n'
        '    pbMessage(_INTL("Nadir Boilermaker: Hah! A proper Truce of the Waters! Here — take this Soothe Bell and a warm Lava Cookie on the house!"))\n'
        '    pbReceiveItem(:SOOTHEBELL)\n'
        '    pbReceiveItem(:LAVACOOKIE)\n'
        f'    $game_switches[{S_TRUCE_BRAWL_650}] = true\n'
        '  else\n'
        '    pbMessage(_INTL("Both bathers resume aggressively splashing mineral steam at each other."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Off-Duty Legionnaire (Truce Brawl)', 'at': [35, 30],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_M', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': truce_rb}]}],
    })
    E.append(P6A._npc('Nadir Boilermaker', [37, 30], 'trainer_ENGINEER', 'left', [
        'Nadir Boilermaker: Off-duty Ashkaar soldiers and Nadir boilermakers share these pools under the Truce of the Baths — no steel, no oaths, no brawling!',
        'Nadir Boilermaker: ...Well, except over proper bathhouse etiquette. Talk to that stubborn legionnaire if you want to play referee!',
    ]))

    # CANON TRIAL HOOK: "ASHES HOME" (`AS_ASHES` — Legion Quartermaster & Loyal Houndour at Hiring Hall!)
    ashes_rb = (
        f'if $game_switches[{S_ASHES_HOME_650}]\n'
        '  pbMessage(_INTL("Legion Quartermaster: The boy\'s mother keeps his urn by the cedar hearth now. Keep marching true — Houndour watches over travellers who remember the dead."))\n'
        'else\n'
        '  pbMessage(_INTL("Legion Quartermaster: A Nadir-born recruit fell at the caldera last winter. His Houndour still sits by the silver urn here outside the hiring hall."))\n'
        '  pbMessage(_INTL("Legion Quartermaster: His mother lives two doors west along the lower walk. Promise me you\'ll speak true to her about his service?"))\n'
        '  if pbConfirmMessage(_INTL("Offer honest condolences and light a memory-coal for the fallen recruit?"))\n'
        '    pbMessage(_INTL("Houndour lets out a low, dignified bark and nudges a warm piece of forge-Charcoal into your palm."))\n'
        '    pbReceiveItem(:CHARCOAL)\n'
        f'    $game_switches[{S_ASHES_HOME_650}] = true\n'
        '  else\n'
        '    pbMessage(_INTL("Legion Quartermaster: Ashkaar recruits Nadir youths every season. Somebody ought to remember the ones who don\'t walk back down the Pyre Road."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Legion Quartermaster (AS_ASHES)', 'at': [58, 16],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_M', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': ashes_rb}]}],
    })
    E.append(P6A._follower('Urn Houndour', [60, 16], 'HOUNDOUR', 'down',
                           'Houndour sits proudly beside the polished silver urn, ears perked toward the warm sulfur breeze.'))
    E.append(P6A._follower('Bathhouse Torkoal', [26, 27], 'TORKOAL', 'left',
                           'Torkoal exhales gentle white mineral steam that blends seamlessly with the Truce Baths!'))
    E.append(P6A._follower('Spring Numel', [49, 27], 'NUMEL', 'right',
                           'Numel lounges contentedly beside the warm sulfur cistern, humming softly.'))

    # Door Plaques, Signs & Collectibles
    E.append(P6A._sign('Grand Truce Bathhouse Plaque', [38, 15],
                       'THE TRUCE BATHS — Neutral Ground Between Elowen, Nadir & Ashkaar. Leave oaths and steel at the cedar steps.'))
    E.append(P6A._sign('Legion Hiring Hall Plaque', [59, 15],
                       'ASHKAAR BORDER HIRING HALL — "Fair pay, hard marches, honest rations. Lying to a recruiter is still a crime."'))
    E.append(P6A._sign('Scaldwater PC Sign', [19, 15],
                       'SCALDWATER POKÉMON CENTER — Elowen-Cedar & Thermal-Stone Sanctuary.'))
    E.append(P6A._sign('Scaldwater Town Sign', [28, 35],
                       'SCALDWATER — Hot Springs of the Sulfur Reach. ↑ Truce Baths & Pokémon Center (651) · → The Pyre Road & Cindervault (652) · ↙ Lake Sallow (641).'))
    E.append(P6A._sign('Ferry Suspended Sign', [19, 52],
                       'LAKE SALLOW FERRY STAGE — FERRY SUSPENDED (HOT). "Do not drink. Do not boil. It\'s already boiling."'))
    E.append(P6A._item_ball([60, 45], 'HEATROCK', 'Item 650 HeatRock'))
    E.append(P6A._item_ball([52, 42], 'REVIVALHERB', 'Item 650 RevivalHerb'))
    E.append(P6A._hidden_item([14, 16], 'LAVACOOKIE', 'Hidden 650 LavaCookie'))

    north_cap = [(x, y) for y in range(0, 2) for x in range(W)] + \
                [(x, y) for y in range(47, H) for x in range(0, 10)] + \
                [(x, y) for y in range(5, 10) for x in range(0, 4)]
    P6A._seal_cells(Lr, TID_LUMEN, [(38, 15), (59, 15), (19, 15), (28, 35), (19, 52)] + north_cap)
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(16, 52), label='650 Scaldwater',
        check_rubric=True, outdoor=True,
        must_be_clear=[(16, 52), (16, 55), (24, 15), (24, 16), (71, 30), (73, 30), (36, 30)],
    )

    spec = {
        'id': 650,
        'name': 'Scaldwater',
        'parent': 240,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Ashkaar', 'bgs': ''},
        'field': 'ASHEN_WASTE',
        'tone': [12, 4, -10, 6],
        'fog': {'name': 'prismfall_cave', 'opacity': 18, 'blend': 1, 'zoom': 140, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': SCALDWATER_HEAL_SPOT,
            'MapPosition': SCALDWATER_POS,
            'BattleBack': 'field',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(650, Lr, spec, '650_scaldwater.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_waystations.py (Batch 6E): 650 Scaldwater (74x56, TS 60, live T650_PC -> 651 & -> 652).\n')
    return Lr


# =================================================================================================
# 2. MAP 651 — SCALDWATER POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Cedar & Thermal Stone!)
# =================================================================================================
def build_651():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Warm Elowen-Cedar & Thermal-Stone Hot-Springs Sanctuary:
      - 3-tile vaulted Sheridan cedar wainscoting back wall, golden tapestries, timber pilasters,
        cabin windows & hot-spring sea/steam landscape painting!
      - Value-separated warm oak parquet wings, cool thermal-mineral `BLUE_STONE` / `STONE_DIAMOND_FLOOR`
        central Healing Sanctuary dais, `BROWN_WOVEN_RUG` & `BLUE_MARITIME_RUG` bathhouse mats!
      - 7-wide unobstructed `mahogany` Healing Sanctuary, West Bathhouse Tea Hearth Lounge (free heal!),
        East Indoor Thermal-Mineral Fountain & Quartz/Sulfur Specimen Display, TS 34 shadows, **0px void**!"""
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
    cfg = dict(PCK.THEMES['rimeholt'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['wall_art'] = PCK.WALL_PAINTING_SEA
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [12, 4, -8, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Warm Cedar Oak Parquet Wings + Cool Mineral Stone Center Dais & Thermal Pool Floor!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.BLUE_STONE, 14, 6, 19, 12, z=0, mask=floor)          # East Thermal Mineral Stone Bay
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Woven Bathhouse Runners (`BROWN_WOVEN_RUG` center + `BLUE_MARITIME_RUG` spring-side mat!)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.SHER_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.BLUE_MARITIME_RUG, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Cedar Bathhouse Back Wall
    PCK._put_grid_force(L, PCK.CABIN_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.WALL_PAINTING_SEA, 16, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # 7-Wide Unobstructed Mahogany Healing Sanctuary
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'mahogany', counter_cells, shadow_casters,
                                 pier_kind='timber', plant_key='fern')
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 6, 5)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 14, 5)

    # West Wing: Cozy Hot-Springs Tea Hearth Lounge & Cedar Rest Bench
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.WOOD_BARREL, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.SHER_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.SHER_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Indoor Spring-Mineral Basin (`FOUNTAIN_3X3`) & Sulfur/Quartz Specimen Display!
    PCK._put_grid_force(L, PCK.ORE_GOLD, 16, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.ORE_QUARTZ, 18, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.FOUNTAIN_3X3, 16, 7, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("SCALDWATER THERMAL TELEMETRY — Sulfur Reach Advisory:"))\n'
        'pbMessage(_INTL("\'...Lake Sallow temperature +14°C above seasonal baseline; Cindervault hearth bells currently at Three Bells; Truce Baths open to all banners.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("SCALDWATER WAYSTATION BOARD — Elowen / Ashkaar Border:"))\n'
        'pbMessage(_INTL("1. TRUCE OF THE WATERS: No blades, no oaths, no brawling in the mineral pools!"))\n'
        'pbMessage(_INTL("2. PYRE ROAD EAST: At the Ashkaar Oath-Gate, say true or say nothing — lying is a crime."))\n'
        'pbMessage(_INTL("3. LOW BATH: Cool cloths available for travellers arriving from Lake Sallow."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Warm cedar-infused mineral tea simmers on the bathhouse hearth. Rest by the bench?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel steamed, soothed, and ready for the Pyre Road!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T650_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T650_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T650_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Scaldwater Thermal Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Scaldwater Waystation Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Bathhouse Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Bathhouse Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Hot-Spring Mineralogist', anc['npc_spots'][0], 'NPC 14', 'right', [
            'Mineralogist: See the indoor basin over east? That water is piped straight off the coolest vein of the Sulfur Reach — rich in golden quartz!',
        ]),
        P6A._npc('Off-Duty Scout', anc['npc_spots'][1], 'trainer_ASHKAAR_SOLDIER_M', 'left', [
            'Off-Duty Scout: Honest word: Scaldwater\'s Pokémon Center has the softest cedar towels between here and Wyrmrest. Don\'t tell my captain I said so.',
        ]),
        P6A._npc('Elowen Herbalist', anc['npc_spots'][2], 'NPC 08', 'up', [
            'Herbalist: Stock up on Burn Heals and Rawst Berries before walking east up the Pyre Road — Ashkaar\'s wild Fire-types hit hard!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 651 Scaldwater PC')
    P6A._verify_sprites_exist(events, '651 Scaldwater Pokémon Center')
    P6A._check_ruby_syntax(events, '651 Scaldwater Pokémon Center')

    spec = {
        'id': 651,
        'name': 'Scaldwater Pokémon Center',
        'parent': 650,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': SCALDWATER_HEAL_SPOT, 'MapPosition': SCALDWATER_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'scaldwater_cedar_thermal',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 651 Scaldwater Pokémon Center (21x16)')
    print(f'  [651 Scaldwater PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '651.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '651_scaldwater_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6e_ashkaar_waystations.py (Batch 6E): 651 Scaldwater Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/651.npy')
    return L


# =================================================================================================
# 3. MAP 670 — GLASSWAKE (76x56, TS 61 PF Rejuv Forge, Outdoor Obsidian Glassworks Town, :ASHEN_WASTE)
# =================================================================================================
def build_670():
    """Glasswake: Ashkaar/Ossaria obsidian glass-furnace border town on the Cinderglass Barrens!
    Features cooled black-glass lava flows, glowing glassworks kilns & smoking chimneys, black-mirror
    market terrace, live T670_PC -> 671, live East -> 673 Wyrmtongue, live West -> 924 Siege Camp,
    and the 2-step 'Glassblower's Apprentice' obsidian lens sidequest!"""
    W, H = 76, 56
    rng = random.Random(67001)
    sec_kit = 'sdc5_e6' if 'sdc5_e6' in K.KITS else 'cvZ5_e6'
    kdict = {1: 'cvA5_e6', 2: sec_kit, 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=67001, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Obsidian-Dune & Furnace Terraces (5-Row Basalt + Sandstone Cliffs!) ---
    m.ht[:] = 1
    # Upper North Glassworks & Civic Terrace (ht=2, y=2..19 -> cliff lip=19, face=19..23, 3-row promenade y=16..18!)
    m.ht[2:20, 4:72] = 2
    m.ht[18:20, 4:10] = 1
    m.ht[18:20, 66:72] = 1
    # High Obsidian Dune Rim along North edge
    m.ht[0:2, 0:76] = 3
    # SW Obsidian Bluff & SE Obsidian Vein Overlook Terrace (ht=2 -> stairs down south ylip=44 -> y=49!)
    m.ht[40:56, 0:16] = 2
    m.ht[36:45, 58:72] = 2

    # 4 Grand 5-Row Furnace Terrace Staircases (`ylip = 19` and `44`!)
    m.stairs(20, 19, w=5, n=5)   # West PC Stair leading straight to Glasswake PC (22, 15)!
    m.stairs(37, 19, w=5, n=5)   # Center Grand Obsidian Glassworks Kiln Stair!
    m.stairs(54, 19, w=5, n=5)   # East Black-Mirror Guildhouse Stair!
    m.stairs(63, 44, w=4, n=5)   # SE Obsidian Vein Overlook Stair (ylip=44, descends south to ht=1 at y=49!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Cooled Black-Glass & Glowing Magma Annealing Channels inlaid cleanly on ht=1 (0 phantom cliff bars!)
    magma_mask = np.zeros((H, W), dtype=bool)
    # West-Central Lava Cooling Channel (`y=25..27, x=8..35`)
    magma_mask[25:28, 8:35] = True
    magma_mask[25:28, 20:25] = False  # clear stair foot of PC stair!
    # East Annealing Magma Channel (`y=33..36, x=42..56`)
    magma_mask[33:37, 42:56] = True
    # South-West Cooling Glass Basin
    magma_mask[33:39, 10:22] = True
    magma_mask[33:35, 10:12] = False; magma_mask[37:39, 20:22] = False
    magma_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='w')
    m.ht[magma_mask] = 0

    # Value-Separated Obsidian-Slate, Ochre Ashlar & Forged-Steel Paving!
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_road = (
                (0 <= x <= 75 and 28 <= y <= 32) or           # Main E-W Glassworks War Highway (924 <-> 673!)
                (35 <= x <= 40 and 24 <= y <= 55) or          # Central N-S Barrens & Kiln Spine!
                (20 <= x <= 25 and 14 <= y <= 32) or          # West PC Promenade
                (53 <= x <= 58 and 14 <= y <= 32) or          # East Guildhouse Promenade
                (22 <= x <= 56 and 40 <= y <= 46) or          # Black-Mirror Market Square!
                (35 <= x <= 68 and 49 <= y <= 52)             # SE Obsidian Overlook Loop
            )
            if h == 2 and y <= 19:
                m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4] if (15 <= y <= 18) else t_steel[(x + y) % 4]
            elif h == 2:
                m.L[0, y, x] = t_steel[(x * 5 + y * 3) % 4]
            else:
                m.L[0, y, x] = t_steel[(x + y * 3) % 4] if is_road else t_ash[(x * 7 + y * 5) % 4]

    # Riveted Iron-Grate Bridges spanning the Glowing Annealing Channels!
    br_rects = [
        P6A._paint_bridge_v(m, 13, 16, 24, 28, style='grate'),  # West Kiln Channel Bridge
        P6A._paint_bridge_v(m, 29, 32, 24, 28, style='grate'),  # Central-West Channel Bridge
        P6A._paint_bridge_v(m, 47, 50, 32, 37, style='grate'),  # East Annealing Channel Bridge
    ]

    # --- 2. Towering 1:2:3 Glassworks Skyline: Grand Kiln, Chimneys, PC & Black-Mirror Guild ---
    b_rects = []
    # HERO CENTERPIECE: Grand Obsidian Glassworks Kiln (`cv_lantern` 12x9 + twin smoking `gt_tower` chimneys!)
    P6A._stamp_into(m, W, H, 'cv_lantern', 33, 7, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 29, 9, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 46, 9, solid=True, top_rows=2, record_bldg=b_rects)
    # GLASSWAKE POKÉMON CENTER (`cv_pc` 7x7 at x=19..25, y=9..15 -> exact door `(22, 15)`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 19, 9, solid=True, top_rows=2, record_bldg=b_rects)
    # West Ossarian Caravan Warehouse (`wh_d` 7x9 at x=8..14, y=7..15)
    P6A._stamp_into(m, W, H, 'wh_d', 8, 7, solid=True, top_rows=3, record_bldg=b_rects)
    # East Black-Mirror Guildhouse (`gl_hall` 11x13 at x=53..63, y=3..15 -> door y=15, promenade y=16..18!)
    P6A._stamp_into(m, W, H, 'gl_hall', 53, 3, solid=True, top_rows=4, record_bldg=b_rects)
    # Mid-Tier Glassblower Workshops & Stained-Glass Market Stalls
    P6A._stamp_into(m, W, H, 'sp_pots', 24, 34, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_chand', 29, 33, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'cv_little', 2, 41, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 9, 43, solid=True, top_rows=1, record_bldg=b_rects)
    # Black-Mirror Market Stalls (`y=43..44`)
    P6A._stamp_into(m, W, H, 'pf_stall0', 25, 43, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_stall1', 30, 43, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_stall3', 44, 43, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_stall4', 49, 43, solid=True, top_rows=1)

    # Glassworks Chimney Plumes, Crucible Braziers, Obsidian-Glass Prisms & Colored Glass Crystals!
    for sx, sy, stn in (
        (30, 7, 'fw_smoke_a'), (47, 7, 'fw_smoke_a'), (38, 5, 'fw_smoke_w'),
        (39, 5, 'fw_smoke_a'), (11, 5, 'fw_smoke_w'), (58, 2, 'fw_smoke_w'),
    ):
        P6A._stamp_into(m, W, H, stn, sx, sy, solid=False, top_rows=2)
    for bx, by in (
        (17, 17), (26, 17), (34, 17), (44, 17), (52, 17), (64, 17),
        (34, 52), (41, 52), (4, 26), (4, 33), (71, 25), (71, 32),
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    # Gleaming Blown-Glass & Obsidian Spires lining the Black-Mirror Market & Kiln!
    for nm, px, py in (
        ('gd_spire', 32, 41), ('gd_spire', 42, 41), ('gd_spire', 60, 38), ('gd_spire', 68, 38),
        ('cr_teal_t', 24, 42), ('cr_orange_t', 33, 44), ('cr_clear_t', 43, 44), ('cr_purple_t', 53, 42),
        ('cr_orange_t', 64, 38), ('cr_teal_t', 66, 38),
        ('wr_ban_ash', 70, 25), ('wr_ban_ash', 70, 33), ('wr_ban_bone', 6, 25), ('wr_ban_bone', 6, 33),
        ('wr_bonecart', 14, 49), ('cv_pump', 43, 25), ('pf_pcsign', 18, 14),
        ('pf_signpost', 34, 32), ('pf_signpost', 41, 49),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if nm not in ('wr_ban_ash', 'wr_ban_bone', 'gd_spire') else 2)

    # Rich Volcanic Glass-Sand Glints & Ember Crust Texture (`rubric: true` L2% >= 10%)
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    sheens = [P1('gd_sheen0'), P1('gd_sheen1'), P1('gd_sheen2'), P1('gd_sheen3')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            rval = rng.random()
            if rval < 0.14:
                m.L[1, y, x] = sheens[(x * 3 + y * 5) % len(sheens)]
            elif rval < 0.22:
                m.L[1, y, x] = embers[(x * 7 + y * 11) % len(embers)]

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Grate Bridge Shadows ---
    avoid = (
        [(22, 15), (22, 16), (39, 15), (39, 16), (58, 15), (58, 16)] +
        [(x, y) for x in range(20, 25) for y in (18, 19, 24)] +
        [(x, y) for x in range(37, 42) for y in (18, 19, 24)] +
        [(x, y) for x in range(54, 59) for y in (18, 19, 24)] +
        [(x, y) for x in range(63, 67) for y in (43, 44, 49)] +
        [(0, y) for y in range(27, 32)] + [(75, y) for y in range(26, 31)] +
        [(x, 55) for x in range(35, 41)]
    )
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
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
        water_cliff_shadows=True,
    )
    print(f'  [670 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live PC Door, Live Wyrmtongue & Siege Camp Exits, Glassblower Sidequest & Lore ---
    E = []
    # LIVE Glasswake Pokémon Center Door (`T670_PC` -> 671!)
    E.append({
        'type': 'door', 'name': 'Glasswake Pokémon Center', 'at': [22, 15],
        'gfx': ['', 0, 2], 'link': 'T670_PC',
    })
    # LIVE East Exit -> 673 The Wyrmtongue `(2, 46, 'right')`!
    P6A._warp_strip(
        E, 'East to The Wyrmtongue', [(75, y) for y in range(26, 31)],
        673, 2, 46, 'right', se='Door exit',
    )
    # LIVE West War-Supply Road -> 924 Ashkaar Siege Camp `(52, 20, 'left')`!
    P6A._warp_strip(
        E, 'West to Ashkaar Siege Camp', [(0, y) for y in range(27, 32)],
        924, 52, 20, 'left', se='Door exit',
    )
    # Guarded South Road -> 662 The Cinderglass Barrens!
    P6A._warp_strip(
        E, 'South to Cinderglass Barrens', [(x, 55) for x in range(35, 41)],
        662, 65, 4, 'down', se='Door exit',
        blocked='Furnace-Guard: A glass-storm is scouring the Cinderglass Barrens south toward Cindervault! Wait for the grit to settle before heading down the dunes.'
    )

    # CANON SIDEQUEST: "THE GLASSBLOWER'S APPRENTICE" (`S_GLASS_ORE_670` -> `S_GLASS_DONE_670` -> `WIDELENS`!)
    apprentice_rb = (
        f'if $game_switches[{S_GLASS_DONE_670}]\n'
        '  pbMessage(_INTL("Glassblower\'s Apprentice: Look at that clarity — zero bubbles! That Wide Lens will sharpen any Pokémon\'s aim, dragon or otherwise!"))\n'
        f'elsif $game_switches[{S_GLASS_ORE_670}]\n'
        '  pbMessage(_INTL("Glassblower\'s Apprentice: You brought raw cooled black-glass from the east terrace! Stand back while I anneal it..."))\n'
        '  pbSEPlay("Anim/Fire2", 80, 110) rescue nil\n'
        '  pbMessage(_INTL("Glassblower\'s Apprentice: Done! A true Glasswake dragon-armour lens — please, take this Wide Lens for your team!"))\n'
        '  pbReceiveItem(:WIDELENS)\n'
        f'  $game_switches[{S_GLASS_DONE_670}] = true\n'
        'else\n'
        '  pbMessage(_INTL("Glassblower\'s Apprentice: Ashkaar\'s quartermasters conscripted half our master glassblowers to grind dragon-armour lenses."))\n'
        '  pbMessage(_INTL("Glassblower\'s Apprentice: If you chip a clean chunk of cooled obsidian from the glowing vein up on the South-East Terrace, I\'ll grind you a Wide Lens myself!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Glassblower Apprentice', 'at': [38, 17],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': apprentice_rb}]}],
    })
    obsidian_rb = (
        f'if $game_switches[{S_GLASS_ORE_670}]\n'
        '  pbMessage(_INTL("A glossy black vein of cooled volcanic glass glints like dark water in the dune-rock."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 80, 100) rescue nil\n'
        '  pbMessage(_INTL("You chip off a razor-clear shard of raw Glasswake Obsidian! Take it up to the Glassblower\'s Apprentice outside the Grand Kiln."))\n'
        f'  $game_switches[{S_GLASS_ORE_670}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Obsidian Glass Vein', 'at': [65, 40],
        'pages': [
            {'graphic': {'sprite': 'Object rock', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': obsidian_rb}]},
            {'cond': {'switch': S_GLASS_ORE_670}, 'trigger': 'action', 'through': True,
             'commands': ['A chipped obsidian seam catches amber furnace light from the kilns below.']},
        ],
    })

    # CANON WAR-REACTIVE GLASSWORKS MASTER (`V_WAR_STATE`) + OSSARIAN & ANTUMBRAN MERCHANTS!
    master_rb = (
        f'if $game_variables[{V_WAR_STATE}] >= 1\n'
        '  pbMessage(_INTL("Furnace-Master: The Dominar\'s levy took six of my best blowers last Tuesday — marching west through our gate to the Siege Camp."))\n'
        '  pbMessage(_INTL("Furnace-Master: Lying\'s a crime in Ashkaar, so I\'ll tell you plain: war buys a lot of lenses, and it ruins every furnace town that pours them."))\n'
        'else\n'
        '  pbMessage(_INTL("Furnace-Master: Welcome to Glasswake! Lava flows down out of the Barrens, meets Ossaria\'s white silica sand, and leaves black glass behind."))\n'
        '  pbMessage(_INTL("Furnace-Master: We pour telescopes for Zenith, sun-lenses for Duneholt, and black mirrors for Lucent — when the Elector\'s tariffs let us breathe."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Glasswake Furnace-Master', 'at': [42, 17],
        'pages': [{'graphic': {'sprite': 'trainer_HIKER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': master_rb}]}],
    })
    E.append(P6A._npc('Ossaria Tariff Collector', [28, 45], 'NPC 25', 'down', [
        'Ossaria Tariff Collector: Prince-Elector Kassan levies four copper on every cart of white quartz sand entering Glasswake\'s kilns.',
        'Ossaria Tariff Collector: Ashkaar pays in iron; Antumbra pays in amber-glass fossils; nobody gets a discount!',
    ]))
    E.append(P6A._npc('Antumbra Black-Mirror Buyer', [47, 45], 'NPC 20', 'down', [
        'Black-Mirror Buyer: Only Glasswake pours obsidian thin enough for Lucent\'s scrying frames without a single ripple.',
        'Black-Mirror Buyer: Gaze too long into a cooling mirror here and you\'ll swear you see yesterday\'s furnace fire.',
    ]))
    E.append(P6A._npc('Wyrmtongue Supply Sentry', [69, 28], 'trainer_ASHKAAR_SOLDIER_M', 'left', [
        'Supply Sentry: East across the Wyrmtongue spit lies Cinder Cape Warfort! Mind the crashing sea and the molten fissures out on the basalt prongs.',
    ]))
    E.append(P6A._npc('Siege Road Watchman', [7, 29], 'trainer_ASHKAAR_SOLDIER_M', 'right', [
        'Watchman: West road runs straight out onto Ossaria\'s dunes toward the Ashkaar Siege Camp. Supply wagons roll out at dawn!',
    ]))
    E.append(P6A._follower('Kiln Magcargo', [35, 16], 'MAGCARGO', 'down',
                           'Magcargo oozes slowly beside the kiln crucible, keeping the molten obsidian at an even amber glow!'))
    E.append(P6A._follower('Furnace Coalossal', [52, 24], 'COALOSSAL', 'left',
                           'Coalossal vents a steady furnace draft over the annealing rack — the town\'s most reliable kiln-tender!'))

    # Plaques, Signs & Collectibles
    E.append(P6A._sign('Grand Kiln Plaque', [39, 15],
                       'THE GRAND OBSIDIAN GLASSWORKS — "Sand from Ossaria, Fire from Ashkaar, Truth in Every Pane."'))
    E.append(P6A._sign('Black-Mirror Guild Plaque', [58, 15],
                       'BLACK-MIRROR GUILDHOUSE — Lenses, Amber-Glass Fossils & Antumbran Looking-Glass Trade.'))
    E.append(P6A._sign('Glasswake PC Sign', [18, 15],
                       'GLASSWAKE POKÉMON CENTER — Obsidian-Forge & Sandstone Sanctuary.'))
    E.append(P6A._sign('Glasswake Crossroads Sign', [34, 33],
                       'GLASSWAKE — Borderland Town of the Cinderglass Barrens. ↑ Grand Kiln & Pokémon Center (671) · → The Wyrmtongue (673) · ← Ashkaar Siege Camp (924) · ↓ Cinderglass Barrens (662).'))
    E.append(P6A._sign('Black-Mirror Market Sign', [41, 50],
                       'BLACK-MIRROR MARKET — Inspect every pane before buying. Obsidian Vein Terrace stairs east.'))
    E.append(P6A._item_ball([69, 41], 'SUNSTONE', 'Item 670 SunStone'))
    E.append(P6A._item_ball([14, 46], 'FIREGEM', 'Item 670 FireGem'))
    E.append(P6A._hidden_item([56, 39], 'STARPIECE', 'Hidden 670 StarPiece'))

    P6A._seal_cells(Lr, TID_FORGE, [(39, 15), (58, 15), (18, 15), (34, 33), (41, 50)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(38, 52), label='670 Glasswake',
        check_rubric=True, outdoor=True,
        must_be_clear=[(38, 52), (38, 55), (22, 15), (22, 16), (73, 28), (75, 28), (0, 29), (2, 29), (65, 41)],
    )

    spec = {
        'id': 670,
        'name': 'Glasswake',
        'parent': 240,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Ashkaar', 'bgs': ''},
        'field': 'ASHEN_WASTE',
        'tone': [16, 4, -12, 8],
        'fog': {'name': 'prismfall_cave', 'opacity': 16, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': GLASSWAKE_HEAL_SPOT,
            'MapPosition': GLASSWAKE_POS,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(670, Lr, spec, '670_glasswake.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_waystations.py (Batch 6E): 670 Glasswake (76x56, TS 61, live T670_PC -> 671 & -> 673/924).\n')
    return Lr


# =================================================================================================
# 4. MAP 671 — GLASSWAKE POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Obsidian & Ochre Glassworks!)
# =================================================================================================
def build_671():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Ashkaar Obsidian-Forge + Ossaria Ochre-Sandstone Glassworks Sanctuary:
      - 3-tile vaulted volcanic-masonry back wall (`tectonic` wall_base 1832), stained-glass windows,
        carved stone pilasters, gold clock & crimson/amber glassworks accents!
      - Value-separated Ossaria warm ashlar sandstone wings (`WARM_ASHLAR_TILE`), diamond-travertine
        central dais, terracotta caravan & crimson woven rugs!
      - 7-wide unobstructed `sandstone` Healing Sanctuary, West Annealing Furnace Hearth Lounge (free heal!),
        East Stained-Glass Lantern Shelf, Ruby/Sapphire Pigment Ores & Amber-Fossil Case, **0px void**!"""
    W, H = 21, 16
    cx = 10
    fy0, fy1 = 3, 13
    vy, ey = 14, 15
    nx, ny = 10, 4
    c_x0, c_x1 = nx - 3, nx + 3   # 7..13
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
    cfg = dict(PCK.THEMES['cindervault'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['lamp'] = PCK.CRIMSON_LAMP
    cfg['tone'] = [14, 4, -10, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Ossaria Warm Ochre Sandstone Wings + Obsidian-Steel Kiln Nook + Diamond Dais!
    for y in range(fy0, fy1 + 1):
        for x in range(1, W - 1):
            if floor[y, x]:
                L[0, y, x] = PCK.WARM_ASHLAR_TILE
    PCK._put_9slice(L, PCK.STEEL_SLATE_FLOOR, 1, fy0, 5, 7, z=0, mask=floor)       # West Obsidian Annealing Nook
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Crimson Glass-Forge Center Runner + Ossarian Terracotta Caravan Wing Rugs!
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.TERRACOTTA_CARAVAN_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.TERRACOTTA_CARAVAN_RUG, 14, 7, 19, 11, z=1, mask=floor)

    # 3-Tile Vaulted Ashkaar Obsidian Back Wall + Stained-Glass Windows & Stone Pilasters!
    PCK._put_grid_force(L, PCK.GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GLASS_WIN_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # 7-Wide Unobstructed Sandstone Travertine Healing Sanctuary
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'sandstone', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='palm')
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 6, 5)
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 14, 5)

    # West Wing: Glassworks Annealing Hearth Lounge (`FURNACE_HEARTH`, `GOTHIC_LANTERN`, `SOFA_BLK`!)
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 4, 4)
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 1, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.TERRACOTTA_CARAVAN_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_BLK, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.TERRACOTTA_CARAVAN_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 4, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Stained-Glass Lantern Shelf, Ruby/Sapphire Pigment Ores & Amber-Glass Fossil Display!
    PCK._put_grid_force(L, PCK.ORE_RUBY, 16, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.ORE_SAPPHIRE, 18, 4, z_rows=(2, 1))
    PCK._fill_rug_under(L, PCK.TERRACOTTA_CARAVAN_RUG[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.FOSSIL_CASE_A, 16, 7, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 7)
    PCK._put_grid_force(L, PCK.ASSAY_WORKBENCH, 16, 10, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 3391
    L[1, vy, cx + 2] = 3391
    shadow_casters.extend([('top', x, 9) for x in (16, 17, 18)] + [('top', x, 12) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("GLASSWAKE BARRENS TELEMETRY — Borderland M Advisory:"))\n'
        'pbMessage(_INTL("\'...Wyrmtongue coastal updrafts strong toward Cinder Cape Warfort; Ashkaar supply columns active west toward Ossaria; obsidian glass-storm clearing south.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("GLASSWAKE WAYSTATION BOARD — Ashkaar / Ossaria Border:"))\n'
        'pbMessage(_INTL("1. GRAND KILN: Speak with the Glassblower\'s Apprentice for custom dragon-armour lenses."))\n'
        'pbMessage(_INTL("2. WYRMTONGUE EAST: Basalt causeway runs straight out to Cinder Cape Warfort (927)."))\n'
        'pbMessage(_INTL("3. AMBER FOSSILS: Display case east houses Ossarian sand-fossils fused in volcanic glass."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Radiant kiln warmth drifts from the annealing hearth beside the obsidian sofa. Rest here?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel refreshed and crystal-clear for the volcanic coast ahead!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T670_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T670_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T670_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Glasswake Barrens Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Glasswake Waystation Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Glasswake Hearth Sofa W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Glasswake Hearth Sofa E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Stained-Glass Artisan', anc['npc_spots'][0], 'NPC 18', 'right', [
            'Artisan: Ruby dust from Ashkaar and sapphire mineral from Ossaria — melt them together in obsidian sand and you get lanterns that glow all night!',
        ]),
        P6A._npc('Ossaria Sand-Caravaneer', anc['npc_spots'][1], 'NPC 25', 'left', [
            'Caravaneer: Every pane in those arched windows was blown two streets over! Best trade stop between Duneholt and Cinder Cape.',
        ]),
        P6A._npc('Dragon-Mail Courier', anc['npc_spots'][2], 'trainer_ASHKAAR_SOLDIER_F', 'up', [
            'Courier: If you\'re heading east out along the Wyrmtongue to Cinder Cape Warfort, bring Water or Ground moves — the spit runs scorching hot!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 671 Glasswake PC')
    P6A._verify_sprites_exist(events, '671 Glasswake Pokémon Center')
    P6A._check_ruby_syntax(events, '671 Glasswake Pokémon Center')

    spec = {
        'id': 671,
        'name': 'Glasswake Pokémon Center',
        'parent': 670,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': GLASSWAKE_HEAL_SPOT, 'MapPosition': GLASSWAKE_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'cindervault',
        '_layout': 'glasswake_obsidian_sandstone',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 671 Glasswake Pokémon Center (21x16)')
    print(f'  [671 Glasswake PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '671.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '671_glasswake_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6e_ashkaar_waystations.py (Batch 6E): 671 Glasswake Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/671.npy')
    return L


# =================================================================================================
# 5. MAP 668 — EMBERFALL (68x54, TS 61 PF Rejuv Forge, Outdoor Volcanic Bleed Sanctuary, :BLEED)
# =================================================================================================
def build_668():
    """Emberfall: Iconic Ashkaar 'Village Burning Cold' volcanic cascade Bleed sanctuary!
    Dramatic glowing PF Magma cascades plunge down 5-row basalt cliffs into icy-blue PF Cave Pool
    frost-ember basins around abandoned frosted-charred cottages, converging on a centered (`cx=34`)
    Cold-Fire Shrine hosting Static Alolan Marowak Lv 42 (`S784`), Cold-Fire Relic (`S785`),
    and verified PBS trainer `[CHANNELER, Isaura]`!"""
    W, H = 68, 54
    cx = 34
    rng = random.Random(66801)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=66801, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Volcanic Cascade Caldera Amphitheatre (`cx=34` centered Shrine!) ---
    m.ht[:] = 1
    # North Elevated Cold-Fire Cascade Rim (`ht=2`, y=2..14 -> 5-row basalt cliffs y=14..18!)
    m.ht[2:15, 6:62] = 2
    m.ht[0:3, 0:68] = 3
    # Sculpted curved cascade promontories
    m.ht[13:15, 6:12] = 1
    m.ht[13:15, 56:62] = 1
    # South-West & South-East Abandoned Village Overlook Terraces (`ht=2`)
    m.ht[38:48, 8:22] = 2
    m.ht[38:48, 46:60] = 2

    # Odd 5-wide Symmetrical Grand Stairs ascending to the North Cascade Rim + Twin South Village Stairs!
    m.stairs(16, 14, w=4, n=5)    # NW Cascade Rim Stair
    m.stairs(48, 14, w=4, n=5)    # NE Cascade Rim Stair
    m.stairs(13, 47, w=4, n=5)    # SW Abandoned Cottage Terrace Stair (descends south ylip=47 -> y=52!)
    m.stairs(51, 47, w=4, n=5)    # SE Abandoned Cottage Terrace Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Twin Dramatic Glowing Lava/Ember Cascades tumbling down the 5-row North Basalt Cliff (`x=25..28` & `x=40..43`)!
    _paint_ember_cascade(m, 25, 28, 14, 18)
    _paint_ember_cascade(m, 40, 43, 14, 18)

    # Cold-Fire Frost-Ember Basins (`PF Cave Pool` luminous cold blue!) + Glowing `PF Magma` Rift Streams!
    # Keep them strictly on flat ht=1 floor (0 phantom cliff bars!)
    cold_pool = np.zeros((H, W), dtype=bool)
    # Central-West & Central-East Cold-Fire Plunge Pools catching the lava cascades (`y=19..27`)!
    cold_pool[19:26, 22:29] = True
    cold_pool[19:26, 40:47] = True
    # South Shrine Mirror Crescent Basin (`y=32..36, x=27..41`, bridged straight down `cx=34`!)
    cold_pool[32:37, 26:43] = True
    cold_pool[32:34, 26:28] = False; cold_pool[35:37, 41:43] = False
    cold_pool &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, cold_pool, 'Cave Pool', 'pf', cls_char='p')
    m.ht[cold_pool] = 0

    magma_stream = np.zeros((H, W), dtype=bool)
    # Upper North Lava Feeder Rivers feeding the twin cascades on ht=2 (`y=6..13`)!
    magma_stream[5:14, 25:29] = True
    magma_stream[5:14, 40:44] = True
    # Outer East Volcanic Lava Boundary
    magma_stream[18:36, 61:66] = True
    magma_stream &= (~m.cliff) & (~cold_pool)
    P6A._paint_auto_mask(m, magma_stream, 'Magma', 'pf', cls_char='w')
    m.ht[magma_stream] = 0

    # Value-Separated Ashen-Frost Volcanic Paving & Shrine Clearing (`cx=34`!)
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_shrine = (29 <= x <= 39 and 19 <= y <= 31)
            is_trail = (
                (0 <= x <= 29 and 27 <= y <= 30) or           # West Entry Trail from 660 Ashmarch!
                (39 <= x <= 58 and 27 <= y <= 30) or          # East Bleed Shrine Rim Trail
                (32 <= x <= 36 and 19 <= y <= 50) or          # Centered Axis Spine (`cx=34`)!
                (14 <= x <= 54 and 48 <= y <= 52) or          # South Village Loop
                (15 <= x <= 53 and 19 <= y <= 23)             # North Stair Connection
            )
            if is_shrine:
                m.L[0, y, x] = t_plate[(x + y) % 4]
            elif h == 2:
                m.L[0, y, x] = t_plate[(x * 3 + y) % 4] if (29 <= x <= 39) else t_steel[(x + y) % 4]
            else:
                m.L[0, y, x] = t_steel[(x + y) % 4] if is_trail else t_ash[(x * 7 + y * 5) % 4]

    # Iron-Grate Bridges crossing the Upper Feeder Rivers & Centered South Cold-Fire Crescent Basin!
    br_rects = [
        P6A._paint_bridge_h(m, 24, 29, 9, 11, style='grate'),    # NW Upper Cascade Bridge
        P6A._paint_bridge_h(m, 39, 44, 9, 11, style='grate'),    # NE Upper Cascade Bridge
        P6A._paint_bridge_v(m, 32, 36, 31, 37, style='grate'),   # Centered Shrine Crescent Bridge (`cx=34`)!
    ]

    # --- 2. Centered Cold-Fire Shrine Clearing (`cx=34`), Abandoned Cold-Burned Cottages & Dual Crystals ---
    b_rects = []
    # Abandoned Frosted-Charred Village Cottages ("Village Burning Cold")
    P6A._stamp_into(m, W, H, 'cv_little', 11, 39, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'cv_little', 51, 39, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wb_hut', 10, 6, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wb_hut', 52, 6, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'nr_ruin', 32, 7, solid=True, top_rows=1, record_bldg=b_rects)

    # HERO CENTERPIECE (`cx=34`): THE COLD-FIRE SHRINE!
    P6A._stamp_into(m, W, H, 'pf_shrine', 33, 20, solid=True, top_rows=1)   # Centered on x=33..34, y=20..22!
    for bx, by in ((30, 21), (38, 21), (30, 29), (38, 29), (31, 38), (37, 38), (6, 26), (6, 30)):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for sx, sy in ((29, 25), (38, 25), (20, 10), (46, 10), (22, 41), (44, 41)):
        P6A._stamp_into(m, W, H, 'gd_spire', sx, sy, solid=True, top_rows=2)
    # Dual-Temperature Bleed Crystals (Icy Blue + Burning Orange + Spectral Purple!)
    for nm, px, py in (
        ('cr_blue_t', 31, 19), ('cr_orange_t', 37, 19),
        ('cr_purple_t', 29, 30), ('cr_blue_t', 39, 30),
        ('cr_blue_t', 21, 22), ('cr_orange_t', 47, 22),
        ('cr_purple_t', 18, 44), ('cr_blue_t', 48, 44),
        ('cr_orange_t', 31, 11), ('cr_blue_t', 37, 11),
        ('nt_deadtree', 6, 19), ('nt_deadtree', 56, 19), ('nt_deadtree', 5, 34), ('nt_deadtree', 56, 34),
        ('pf_signpost', 8, 27),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1)

    # Wild Bleed Tall Grass Glades (`K.SH_TALL` tag=2 -> triggers [668] Lampent, Alolan Marowak, Alolan Vulpix, Galarian Darumaka!)
    for x0, y0, x1, y1 in (
        (6, 32, 17, 36), (48, 32, 58, 36), (10, 20, 14, 25), (53, 20, 58, 25), (24, 42, 30, 46), (38, 42, 44, 46),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Cold-Fire Bleed Shimmer & Frost/Ember Dual Crusts (`rubric: true` L2% >= 10%)
    frosts = [P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2')]
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    veils = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            rval = rng.random()
            if rval < 0.11:
                m.L[1, y, x] = frosts[(x * 3 + y * 5) % len(frosts)]
            elif rval < 0.18:
                m.L[1, y, x] = embers[(x * 7 + y * 3) % len(embers)]
            elif rval < 0.22:
                m.L[1, y, x] = veils[(x + y) % len(veils)]

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Bridge Shadows ---
    avoid = (
        [(0, y) for y in range(26, 31)] + [(2, y) for y in range(26, 31)] +
        [(33, 22), (34, 22), (34, 23), (34, 24)] +
        [(x, y) for x in range(16, 20) for y in (13, 14, 19)] +
        [(x, y) for x in range(48, 52) for y in (13, 14, 19)] +
        [(x, y) for x in range(13, 17) for y in (46, 47, 52)] +
        [(x, y) for x in range(51, 55) for y in (46, 47, 52)]
    )
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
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
        water_cliff_shadows=True,
    )
    print(f'  [668 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live Ashmarch Link, Static Alolan Marowak, Cold-Fire Relic & PBS Trainer Isaura ---
    E = []
    # LIVE West Exit <-> 660 The Ashmarch `(105, 6, 'down')`!
    P6A._warp_strip(
        E, 'West to The Ashmarch', [(0, y) for y in range(26, 31)],
        660, 105, 6, 'down', se='Door exit',
    )

    # STATIC COLD-FIRE BLEED ENCOUNTER: Alolan Marowak Lv 42 (`S_MAROWAK_668`, `Followers/MAROWAK`!)
    marowak_rb = (
        'Pokemon.play_cry(:MAROWAK, 1, 90, 100) rescue nil\n'
        'pbMessage(_INTL("(A ghostly Marowak twirls a bone lit with pale, freezing fire before the Emberfall Shrine!)"))\n'
        'if pbConfirmMessage(_INTL("Challenge the Cold-Fire Marowak?"))\n'
        '  setBattleRule("field", :BLEED) rescue nil\n'
        '  pkmn = Pokemon.new(:MAROWAK, 42)\n'
        '  pkmn.form = 1\n'
        '  pkmn.calc_stats\n'
        '  setBattleRule("cannotRun")\n'
        '  setBattleRule("outcomeVar", 97)\n'
        '  WildBattle.start(pkmn)\n'
        '  if [1, 4].include?($game_variables[97])\n'
        f'    $game_switches[{S_MAROWAK_668}] = true\n'
        '    pbMessage(_INTL("The cold-fire embers bow gently over the frost-glazed basalt."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Marowak resumes its slow, silent flame-dance beneath the twin magma cascades."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cold-Fire Marowak (Static Lv 42)', 'at': [34, 24],
        'pages': [
            {'graphic': {'sprite': 'Followers/MAROWAK', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': marowak_rb}]},
            {'cond': {'switch': S_MAROWAK_668}, 'trigger': 'action', 'through': True,
             'commands': ['Pale frost-embers still drift quietly where the Cold-Fire Marowak danced.']},
        ],
    })

    # CENTERED COLD-FIRE SHRINE RELIC (`(34, 22)` base of `pf_shrine`, reacts to `V_CINDERVAULT_STATE == 2`!)
    shrine_rb = (
        f'if $game_variables[{V_CINDERVAULT_STATE}] == 2\n'
        '  pbMessage(_INTL("(Since Meridian\'s dampers stayed open on Tap Seven, Emberfall\'s cold-flame burns brighter — frost rimes the very magma cascades.)"))\n'
        'else\n'
        '  pbMessage(_INTL("(The Emberfall Shrine hums with a paradox of the Fire Imprint: flame that freezes rather than burns.)"))\n'
        'end\n'
        f'if !$game_switches[{S_SHRINE_668}]\n'
        '  pbMessage(_INTL("Resting in the shrine\'s cold-flame bowl lie a shard of Never-Melt Ice and a block of Emberfall Charcoal!"))\n'
        '  pbReceiveItem(:NEVERMELTICE)\n'
        '  pbReceiveItem(:CHARCOAL)\n'
        f'  $game_switches[{S_SHRINE_668}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Emberfall Cold-Fire Shrine', 'at': [34, 22],
        'pages': [{'trigger': 'action', 'commands': [{'script': shrine_rb}]}],
    })

    # VERIFIED PBS TRAINER: `[CHANNELER, Isaura]` (pbs/trainers.txt: # Map 668 Emberfall!)
    E.append(P6B._trainer_event(
        'Channeler Isaura', [22, 28], 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Isaura',
        'Channeler Isaura: Listen to the embers crackle like ice on a pond. The fire\'s cold here — let me show you how it burns!',
        'Channeler Isaura: The fire\'s cold here. Touch it. No, don\'t. The shrine ahead holds what remains of the old village.',
        field='BLEED', sight=4,
    ))

    # Atmosphere Bleed Witnesses & Cold-Fire Followers
    E.append(P6A._npc('Ash-Frost Witness', [16, 44], 'NPC 20', 'right', [
        'Witness: People lived here once, before the Flame Plate\'s Bleed crept down from the Cinderhorn.',
        'Witness: Our hearth fires didn\'t go out — they turned blue and cold as winter glass. We left the kettles on the stoves and walked down to Scaldwater.',
    ]))
    E.append(P6A._follower('Cold-Fire Lampent', [49, 44], 'LAMPENT', 'left',
                           'Lampent drifts beside the frosted cottage door, its purple flame throwing cool blue shadows across the ash.'))
    E.append(P6A._follower('Bleed Vulpix', [34, 11], 'VULPIX', 'down',
                           'A pale frost-coated Vulpix peers down between the twin glowing lava cascades!'))

    # Sign & Volcanic Treasures (visible + hidden!)
    E.append(P6A._sign('Emberfall Bleed Marker', [8, 28],
                       'EMBERFALL — Ashkaar Fire-Imprint Bleed Zone. "The village burning cold." ← The Ashmarch (660) · → Cold-Fire Shrine.'))
    E.append(P6A._item_ball([34, 10], 'FIRESTONE', 'Item 668 FireStone'))
    E.append(P6A._item_ball([13, 10], 'DUSKSTONE', 'Item 668 DuskStone'))
    E.append(P6A._hidden_item([54, 10], 'FLAMEORB', 'Hidden 668 FlameOrb'))

    north_cap_668 = [(x, y) for y in range(0, 3) for x in range(W)]
    P6A._seal_cells(Lr, TID_FORGE, [(33, 22), (34, 22), (8, 28)] + north_cap_668)
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(2, 28), label='668 Emberfall',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 28), (2, 28), (34, 25), (34, 34), (34, 12), (16, 12), (50, 12)],
    )

    spec = {
        'id': 668,
        'name': 'Emberfall',
        'parent': 660,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': ''},
        'field': 'BLEED',
        'tone': [-12, -4, 20, 18],
        'fog': {'name': 'prismfall_spores', 'opacity': 30, 'blend': 1, 'zoom': 180, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': EMBERFALL_POS,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(668, Lr, spec, '668_emberfall.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_waystations.py (Batch 6E): 668 Emberfall (68x54, TS 61, :BLEED, static Alolan Marowak + Isaura).\n')
    return Lr


def build_all():
    print('=== Building Batch 6E Part A: Ashkaar Waystations, Bespoke PCs & Emberfall (650, 651, 670, 671, 668) ===')
    out = {}
    out[650] = build_650()
    out[651] = build_651()
    out[670] = build_670()
    out[671] = build_671()
    out[668] = build_668()
    print('=== Part A COMPLETE (5/5 Ashkaar Waystation maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
