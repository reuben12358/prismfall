#!/usr/bin/env python3
"""mapgen/layouts/gloamwood_frontier.py — Act V Batch 5E (Part A): Gloamwood to Thornwatch Frontier
(4 Maps: 860, 861, 870, 871).

Companion module `mapgen/layouts/wyrmrest_frontier.py` builds the 4 Wyrmspine, Wyrmscar & Rainbow Scar
maps (872, 864, 865, 868).

Native Prismfall v2 Grand Architecture Standard (ZERO automated outdoor depthkit.py cast-shadow strips!):
  - 860 The Gloamwood (108x64, TS 55 PF Rejuv City, :FAIRY_TALE, biome: city, rubric: true)
      * Permanent-dusk fairytale woodland stretching south-east from 440 Gloaming's South Gate toward
        861 The Thornwar Marches: 5-row mossy woodland cliffs (`ak5_gf` & `rw5_gf`), towering grown
        trees (`pf_g_elder` on the skyline, `pf_g_tree6/4/4p/2`), three glowing fairy rings (`nt_stonering`
        + blossom petals), Moon-Moth Pond & cedar boardwalk, stone lantern shrines (`pf_shrine`,
        `pf_p_lantern`), wild twilight grass (`SH_TALL` tag=2 -> [860]), hidden Pixie-Bloom secret glade,
        Last Gloaming Lantern (**Glassfall Sliver #1**, S700), Wayfarer Campfire Healer, and verified
        Act V trainers!
      * CRITICAL WARP LANDING: `(70, 3)` is 100% unobstructed spotless cobble/flagstone road directly
        inside the North Gate (matching `440_gloaming.yaml` South Gate!). Return North Gate -> `440 (41, 65)` up!
      * East Exit `(107, 46..50)` <-> 861 The Thornwar Marches `(3, 76)` right!
  - 861 The Thornwar Marches (72x92, TS 55 PF Rejuv City, :MOUNTAIN, biome: city, rubric: true)
      * Dramatic 4-tier rocky highland borderland where Elowen's fire-scarred thorn-oaks (`nt_tree_red`,
        `nt_deadtree`) meet Ashkaar's rugged dragon peaks: steep 5-row cliff switchbacks (`rw5_gf` &
        `shs5_gf`), Deserters' Rain-Camp gifting **Goomy "Puddle" (Lv 50, Hydration, S701)**, secret
        **Ruined Thornwar Fort** whose stubborn garrison never got the order to stand down (S702 ->
        `ASSAULTVEST`), dragon-highland wild grass (`SH_TALL` tag=2 -> [861]), and 4 verified Act V trainers!
      * West Exit `(0, 74..78)` <-> 860 The Gloamwood `(104, 48)` left; North Exit `(34..38, 0)` <-> 870 Thornwatch `(23, 37)` up!
  - 870 Thornwatch (48x40, TS 55 PF Rejuv City, field: null, biome: city, rubric: true)
      * Old Thornwar border fort turned vibrant 3-tier frontier market town where Elowen charcoal-burners
        & herbalists trade with Ashkaar smiths & dragon-riders!
      * Strict axial odd-symmetry: Upper Truce-Bell Citadel centered on `x=23` (`pf_bellpost`, `lm_sun`
        5x5 mosaic `x=21..25`, odd 5-wide Grand Stair `x=21..25`, Watch-Captain Brome `[THORNWATCH, Brome]`
        optional spar S704, **Glassfall Sliver #2** S703 behind the bell!), Mid Garrison Terrace (`wb_pc`
        door `(12, 23)` -> `T870_PC` -> 871, `HealingSpot [870, 12, 24]`, Border Garrison Hall, Foundry Shop
        hosting **"The Truce Bell"** recasting sidequest S705), Lower Frontier Market Square (`pf_stall0..4`,
        live Herb/Charcoal & Forged-Tools vendors, twin `gt_tower` South Gate bastions)!
      * South Exit `(21..25, 39)` <-> 861 `(36, 3)` down; East Exit `(47, 19..23)` <-> 872 `(3, 47)` right!
  - 871 Thornwatch Pokémon Center (21x16, TS 34 Prismfall Interior — Bespoke Frontier Timber-Forge Garrison PC)
      * Built cleanly via verified `pckit.py` TS 34 primitives & certified by `PCK.verify_grand_pc`:
        warm cedar timber & dark charcoal forge-stone garrison infirmary, roaring hearth & kettle bay,
        recessed slate `0x8f` Nurse Joy Healing Sanctuary, PC terminal, Town Map, Dragon-Rider Scout &
        Elowen Herbalist NPCs — **ZERO fake staircases, ZERO yellow waffle Pokéball floor stickers,
        ZERO floating mini-marts, ZERO black void!**

Run:
    /usr/bin/python3 -I mapgen/layouts/gloamwood_frontier.py
"""
import math
import os
import random
import sys
import types

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import C, P1, STAMPS
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
import pckit as PCK

# Read-only reuse of certified helpers (NEVER edit crownhaven_capital.py or pilgrim_approach.py!)
import crownhaven_capital as CC
import pilgrim_approach as PA

RAW_DIR = CC.RAW_DIR
SPEC_DIR = CC.SPEC_DIR

TID_CITY = 55   # PF Rejuv City
TID_INT = 34    # Prismfall Interior

# Town map coordinates (design/maps.json)
POS_860 = [0, 23, 17]
POS_861 = [0, 23, 16]
POS_870 = [0, 23, 15]
HEAL_SPOT_870 = [870, 12, 24]   # Walkable spotless Tier 2 stone directly south of wb_pc door (12, 23)!

# Free Batch 5E Switch Allocations (700..719 — 100% collision-free repo-wide!)
S_860_SLIVER = 700        # 860 Last Gloaming Lantern Glassfall Sliver #1 claimed
S_861_GOOMY = 701         # 861 Rain-Camp Goomy "Puddle" gift claimed
S_861_GARRISON = 702      # 861 Secret Thornwar Fort stand-down reward claimed
S_870_SLIVER = 703        # 870 Thornwatch Truce Bell Glassfall Sliver #2 claimed
S_870_BROME_DUEL = 704    # 870 Watch-Captain Brome optional duel won
S_870_BELL_RECAST = 705   # 870 "The Truce Bell" recasting sidequest completed

# Register 5-row Woodland, Fortress & Alpine Basalt Cliff Kits (GEOMETRY ONLY — ZERO outdoor shadows!)
DK.extend_cliff_rows('ak', total_rows=5, register_as='ak5_gf')
DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_moss_gf')
_rw5_dry = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_gf')
_rw5_dry['vines'] = None
_shs5 = DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_gf')
_shs5['vines'] = None

# Verified Cedar Boardwalk Planks on TS 55 (same verified cedar planks as Gloaming 440!)
CEDAR_BRIDGE = [C('ak', 1524), C('ak', 1525), C('ak', 1526)]


# =================================================================================================
# Shared Frontier Dressing & Terrain Helpers (ZERO Outdoor Cast-Shadow Strips!)
# =================================================================================================
def _paint_cedar_bridge_h(r, x0, x1, y0, y1):
    """Walkable cedar woodland boardwalk spanning horizontally over twilight water."""
    m = r.m
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = CEDAR_BRIDGE[0] if y == y0 else (CEDAR_BRIDGE[2] if y == y1 else CEDAR_BRIDGE[1])
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'


def _paint_cedar_bridge_v(r, x0, x1, y0, y1):
    """Walkable cedar woodland boardwalk spanning vertically over twilight water."""
    m = r.m
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = CEDAR_BRIDGE[1]
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'


def _seal_forest_perimeter(r, open_cells, tree_choices, min_ht=4):
    """Frame unreachable outer plateau rims (`ht >= min_ht`) along ALL 4 edges with dense overlapping canopy."""
    m = r.m
    rng = random.Random(r.mid * 71 + 19)
    open_set = set(open_cells)

    def _try_put(x, y, prob=0.78):
        if x < 0 or y < 0 or x + 3 > r.W or y + 4 > r.H:
            return
        if m.ht[y + 1, x + 1] < min_ht or m.cliff[y + 1, x + 1]:
            return
        if any((xx, yy) in open_set for yy in range(max(0, y - 1), min(r.H, y + 5))
               for xx in range(max(0, x - 1), min(r.W, x + 4))):
            return
        if not m.taken[y:y + 4, x:x + 3].any() and (m.ht[y:y + 4, x:x + 3] >= min_ht).all():
            if rng.random() < prob:
                CC._place_prop(r, rng.choice(tree_choices), x, y, solid=True)

    # Explicit perimeter pass ensuring Left (x=0), Right (x=W-3), Top (y=0), Bottom (y=H-4) are all densely framed!
    for y in range(0, r.H - 3, 3):
        _try_put(0, y, prob=0.88)
        _try_put(r.W - 3, y, prob=0.88)
    for x in range(0, r.W - 2, 3):
        _try_put(x, 0, prob=0.88)
        _try_put(x, r.H - 4, prob=0.88)
    # Interior outer-rim fill for thicker rims
    for y in range(0, r.H - 3, 3):
        for x in range(0, r.W - 2, 3):
            _try_put(x, y, prob=0.72)


def _dress_woodland_rubric(r, seed, hidden_pts=(), exclude_pts=(), max_ht=5, petal_bias=0.65):
    """Rich twilight woodland petals, mossy dust, clover & stone patina passing all outdoor rubric
    gates (L2>=55%, L3>=20%, bare<=35%, bare3x3<=13%, stacks>=10%, mirror<15%) with ZERO outdoor shadows!"""
    m = r.m
    H, W = r.H, r.W
    gs_v0 = K.V('Gravel Spring', 'pf')
    for y in range(H):
        for x in range(W):
            if gs_v0 <= int(m.L[0, y, x]) < gs_v0 + 48:
                m.L[0, y, x] = K.SH_GRASS[y & 1][x & 1]
            if gs_v0 <= int(m.L[1, y, x]) < gs_v0 + 48:
                m.L[1, y, x] = 0

    rng = random.Random(seed * 97 + 409)
    Petals = [P1('mn_petals'), P1('mn_dust0'), P1('mn_dust1'), P1('lm_wear4')]
    MossDust = [P1('mn_dust0'), P1('mn_dust1'), P1('mn_dust2'), P1('lm_wear4')]
    hid = set(hidden_pts)
    exc = set(exclude_pts) | hid

    def _ok(x, y):
        return (not m.cliff[y, x] and not m.taken[y, x] and m.ht[y, x] < max_ht
                and m.cls[y, x] not in ('w', 'W', 'b') and (x, y) not in exc)

    # Layer 1 woodland petals & mossy patina
    for y in range(H):
        for x in range(W):
            if not _ok(x, y):
                continue
            if int(m.L[1, y, x]) == 0 and rng.random() < 0.56:
                m.L[1, y, x] = rng.choice(Petals if rng.random() < petal_bias else MossDust)

    # Break horizontal mirror symmetry cleanly
    for y in range(H):
        for x in range(W // 2):
            mx = W - 1 - x
            if (int(m.L[0, y, x]), int(m.L[1, y, x]), int(m.L[2, y, x])) == (
                int(m.L[0, y, mx]), int(m.L[1, y, mx]), int(m.L[2, y, mx])
            ):
                for tx in (x, mx):
                    if not _ok(tx, y):
                        continue
                    if int(m.L[1, y, tx]) == 0:
                        m.L[1, y, tx] = rng.choice(Petals)
                        break
                    elif int(m.L[2, y, tx]) == 0 and (tx, y) not in hid:
                        m.L[2, y, tx] = P1('mn_petals')
                        break

    # Ensure layer2 >= 62%
    if (m.L[1] > 0).mean() * 100.0 < 62.0:
        cands = [(x, y) for y in range(H) for x in range(W) if int(m.L[1, y, x]) == 0 and _ok(x, y)]
        rng.shuffle(cands)
        need = int((0.66 - (m.L[1] > 0).mean()) * H * W)
        for x, y in cands[:max(0, need)]:
            m.L[1, y, x] = rng.choice(Petals)

    # Break any remaining 3x3 bare pockets
    bare = (m.L[1] == 0) & (m.L[2] == 0)
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if bare[y - 1:y + 2, x - 1:x + 2].all() and _ok(x, y):
                m.L[1, y, x] = rng.choice(MossDust)
                bare[y, x] = False

    # Ensure layer3 >= 24% using crisp non-blocking twilight petals & lantern motes on L2
    if (m.L[2] > 0).mean() * 100.0 < 24.0:
        l3_cands = [
            (x, y) for y in range(H) for x in range(W)
            if int(m.L[2, y, x]) == 0 and (x, y) not in exc
            and m.ht[y, x] < max_ht
            and m.cls[y, x] not in ('w', 'W', 'b') and not m.cliff[y, x]
        ]
        rng.shuffle(l3_cands)
        need3 = int((0.26 - (m.L[2] > 0).mean()) * H * W)
        l3_tiles = [P1('mn_petals'), P1('mn_dust0'), P1('mn_dust1'), P1('lm_wear4')]
        for x, y in l3_cands[:max(0, need3)]:
            m.L[2, y, x] = rng.choice(l3_tiles)


def _sliver_script(sw_id, title_msg, found_msg, after_msg, bonus_item=None):
    bonus_rb = f'  pbReceiveItem(:{bonus_item})\n' if bonus_item else ''
    return (
        f'if $game_switches[{sw_id}]\n'
        f'  pbMessage(_INTL({after_msg!r}))\n'
        'else\n'
        '  pbSEPlay("Ring Glass Harmonic", 85, 110)\n'
        f'  pbMessage(_INTL({title_msg!r}))\n'
        f'  pbMessage(_INTL({found_msg!r}))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pfm_add(:glassfall_slivers, 1) if defined?(pfm_add)\n'
        f'{bonus_rb}'
        f'  $game_switches[{sw_id}] = true\n'
        'end'
    )


# =================================================================================================
# 1. MAP 860 — THE GLOAMWOOD (108x64, TS 55 PF Rejuv City, :FAIRY_TALE, ZERO outdoor shadows!)
#    CRITICAL: `(70, 3)` is 100% spotless unobstructed walkable Truce Road for 440 South Gate!
# =================================================================================================
def build_860():
    W, H = 108, 64
    r, m = PA._new_mountain_map(860, W, H, kit_map={
        1: 'ak5_gf', 2: 'ak5_gf', 3: 'rw5_moss_gf', 4: 'ak5_gf', 'default': 'ak5_gf'
    })

    # ---- 1. Sculpt 3-Tier Permanent-Dusk Woodland Terraces (5-Row Mossy Cliffs!) ----
    m.ht[:, :] = 4  # Deep oldwood outer canopy ridge

    # Tier 3 — North Truce Road Terrace & West Fairy-Ring Overlook (ht=3, y=4..20, x=4..103)
    # North Gate Road open straight through x=66..74, y=0..20 (centered on x=70 -> `(70, 3)` 100% clear!)
    m.ht[4:21, 4:104] = 3
    m.ht[0:21, 66:75] = 3

    # Tier 2 — Central Twilight Glade, Moon-Moth Pond & Fairy-Ring Hollow (ht=2, y=21..41, x=4..103)
    m.ht[21:42, 4:104] = 2

    # Tier 1 — South-East Dusk-Thinning Edge, Last Gloaming Lantern & East Truce Road -> 861 (ht=1, y=42..60, x=4..103)
    m.ht[42:61, 4:104] = 1
    # East Gate Corridor to 861 The Thornwar Marches: open x=99..107, y=41..55 -> cliff y=40..44, walkable y=45..54!
    m.ht[41:56, 99:108] = 1

    # Organic stepped woodland promontories breaking horizontal cliff straightness (safely clear of all stairs & events!)
    m.ht[20:23, 6:26] = 3      # NW Great Tree Overlook Promontory jutting south over Tier 2!
    m.ht[18:21, 82:102] = 2    # NE Moss Cove recessing north into Tier 3!
    m.ht[41:44, 42:66] = 2     # Central Moon-Moth Pond Overlook Promontory jutting south over Tier 1!
    m.ht[39:42, 8:22] = 1      # SW Twilight Clearing Cove!

    # Grand Odd 5-Wide Stone Staircases linking all 3 woodland tiers!
    m.stairs(68, 20, w=5, n=5, c='u')   # North Truce Road Main Stair (x=68..72, center 70, y=20..24!)
    m.stairs(32, 20, w=5, n=5, c='u')   # West Fairy-Ring Descent Stair (x=32..36, y=20..24!)
    m.stairs(28, 41, w=5, n=5, c='u')   # SW Woodland Glade Stair (x=28..32, y=41..45!)
    m.stairs(74, 41, w=5, n=5, c='u')   # SE Last-Lantern Road Stair (x=74..78, y=41..45!)

    m.plan_cliffs(rows=5)

    # ---- 2. Carve Central Moon-Moth Pond & Twilight Brook (Tier 2: x=44..64, y=27..38) ----
    water_mask = np.zeros((H, W), dtype=bool)
    deep_mask = np.zeros((H, W), dtype=bool)
    for y in range(28, 38):
        for x in range(44, 65):
            dx = (x - 54.0) / 10.2
            dy = (y - 33.0 + 0.7 * math.sin(x / 4.5)) / 4.2
            if dx * dx + dy * dy <= 1.0:
                water_mask[y, x] = True
    for y in range(29, 37):
        for x in range(46, 63):
            if water_mask[y, x] and not (51 <= x <= 57):
                if water_mask[y - 1, x] and water_mask[y + 1, x] and water_mask[y, x - 1] and water_mask[y, x + 1]:
                    deep_mask[y, x] = True

    E = []
    sign_bases = []
    solid_bases = []

    # ---- 3. Skyline Great Tree Silhouette, Grown Tree-Houses, Fairy Rings & Lantern Shrines ----
    # NW Horizon Great Tree Landmark (`pf_g_elder` 12x12 on outer NW crest + grown boughs!)
    CC._place_prop(r, 'pf_g_elder', 8, 6, solid=True)
    for nm, gx, gy in (
        ('pf_g_tree6', 84, 7), ('pf_g_tree4p', 22, 8), ('pf_g_tree2', 61, 6), ('pf_g_tree2', 76, 6),
        ('pf_g_tree4p', 7, 29), ('pf_g_tree6', 92, 26), ('pf_g_tree4p', 8, 47), ('pf_g_tree2', 83, 46),
        ('pf_g_tree4p', 37, 51), ('pf_g_tree2', 58, 51),
        ('wb_gate', 68, 8),   # Twilight Floral Archway spanning North Truce Road (walkable center x=69..71!)
    ):
        if nm == 'wb_gate':
            CC._place_bldg(r, 'wb_gate', 68, 8, arch_clear=[(x, y) for x in range(69, 72) for y in range(8, 13)])
        else:
            CC._place_prop(r, nm, gx, gy, solid=True)

    # Three Glowing Fairy Rings (`nt_stonering` 2x2) + Stone Lantern Shrines (`pf_shrine` 2x3)!
    for fx, fy in ((40, 12), (24, 31), (82, 32)):
        CC._place_prop(r, 'nt_stonering', fx, fy, solid=True)
    for sx, sy in ((55, 11), (16, 30), (96, 47)):
        CC._place_prop(r, 'pf_shrine', sx, sy, solid=True)

    # THE LAST GLOAMING LANTERN at the dusk-thinning eastern wood's edge (`pf_p_lantern` 3x3 at (92, 51)!)
    CC._place_prop(r, 'pf_p_lantern', 92, 51, solid=True)
    solid_bases.append((93, 53))

    # Wayfarer Twilight Campfire Clearing (Tier 1 SW-Central: `sh_campfire` 5x2 at (48, 52))
    CC._place_prop(r, 'sh_campfire', 48, 52, solid=True)
    for bx, by in ((45, 53), (54, 53)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)

    # Twilight Moth-Lanterns lining the Truce Road & Fairy Rings
    for lx, ly in (
        (65, 3), (75, 3), (65, 15), (75, 15), (30, 16), (38, 16),
        (42, 31), (66, 31), (72, 37), (80, 37),
        (34, 48), (62, 48), (82, 48), (99, 45), (99, 51),
    ):
        CC._place_prop(r, 'pf_lantern', lx, ly, solid=True)

    # Dense Overlapping Fairytale Blossom Canopy Groves framing trails, clearings & pond!
    for nm, px, py in (
        ('nt_tree_pink', 33, 9), ('nt_tree_purp', 46, 9), ('nt_tree_blue', 50, 13),
        ('nt_tree_pink', 29, 9), ('nt_blossom', 58, 9), ('nt_tree_purp', 5, 13),
        ('nt_blossom', 78, 13), ('nt_tree_pink', 94, 10), ('nt_tree_purp', 98, 12),
        ('nt_tree_blue', 19, 28), ('nt_blossom', 38, 27), ('nt_tree_pink', 74, 27),
        ('nt_tree_purp', 87, 27), ('nt_tree_blue', 16, 36), ('nt_blossom', 88, 36),
        ('nt_tree_pink', 26, 26), ('nt_tree_purp', 42, 26), ('nt_tree_blue', 65, 26),
        ('nt_blossom', 98, 34), ('nt_tree_pink', 82, 26), ('nt_tree_purp', 99, 27),
        ('nt_tree_pink', 18, 49), ('nt_tree_purp', 34, 53), ('nt_blossom', 64, 53),
        ('nt_tree_blue', 70, 53), ('nt_tree_pink', 84, 54), ('nt_blossom', 96, 54),
        ('nt_tree_purp', 5, 54), ('nt_tree_blue', 24, 55), ('nt_tree_pink', 44, 56),
        ('nt_blossom', 77, 54), ('nt_tree_purp', 99, 55),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Road Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Gloamwood North Sign', 66, 6,
        "THE GLOAMWOOD — Road 18: The Truce Road (:FAIRY_TALE).\n"
        "North: Gloaming (440)  |  South-East: The Thornwar Marches (861) & Thornwatch (870).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Moon-Moth Pond Sign', 41, 33,
        "MOON-MOTH POND & FAIRY RINGS — 'Keep to the lantern-stones; paths in the Gloamwood wander when nobody looks at them.'",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Last Lantern Marker', 90, 50,
        "THE LAST LANTERN OF GLOAMING — Beyond this hawthorn shrine, the permanent dusk thins toward Ashkaar's sky.",
    )

    open_860 = (
        [(x, y) for x in range(65, 76) for y in range(0, 8)]
        + [(x, y) for x in range(100, 108) for y in range(44, 55)]
    )
    _seal_forest_perimeter(r, open_860, ['nt_tree_purp', 'nt_tree_pink', 'nt_tree_blue', 'nt_blossom', 'nt_pine_a'])

    # ---- 4. Paint Twilight Woodland Grass, Cobble Truce Road, Pond, Boardwalk & Wild Grass ----
    m.paint()
    # Value-separated woodland grass/moss terraces
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.cls[y, x] in ('w', 'W'):
                continue
            if m.ht[y, x] >= 4:
                m.L[0, y, x] = P1('S_m2a') if (x + y) % 2 == 0 else P1('S_m3a')
            else:
                m.L[0, y, x] = K.SH_GRASS[y & 1][x & 1]

    # Paint Cobble & Flagstone Truce Road + Fairy-Ring Clearing Walkways!
    road_pal = [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')]
    plaza_pal = [P1('lm_plaza0'), P1('lm_plaza1')]
    # North Truce Road straight from y=0 past `(70, 3)` down to North Main Stair (68..72, 20)!
    CC._paint_tile_rect(r, 68, 0, 72, 19, plaza_pal, seed=8601, under_props=True)
    # West Fairy-Ring Promenade (Tier 3)
    CC._paint_tile_rect(r, 32, 16, 68, 18, road_pal, seed=8602, under_props=True)
    # Central Tier 2 Boulevard + Moon-Moth Pond Approaches
    CC._paint_tile_rect(r, 32, 25, 78, 27, road_pal, seed=8603, under_props=True)
    CC._paint_tile_rect(r, 28, 31, 44, 34, road_pal, seed=8604, under_props=True)
    CC._paint_tile_rect(r, 64, 31, 80, 34, road_pal, seed=8605, under_props=True)
    CC._paint_tile_rect(r, 28, 34, 32, 40, road_pal, seed=8606, under_props=True)
    CC._paint_tile_rect(r, 74, 34, 78, 40, road_pal, seed=8607, under_props=True)
    # Tier 1 South-East Truce Road straight out East Gate `(107, 46..50)`!
    CC._paint_tile_rect(r, 28, 46, 107, 50, road_pal, seed=8608, under_props=True)

    # Paint Moon-Moth Pond & Cedar Boardwalk Bridge (`x=44..64, y=31..34`!)
    CC._paint_water_mask(r, water_mask, auto_name='Ocean', cls_char='w')
    CC._paint_water_mask(r, deep_mask, auto_name='Sea deep', cls_char='W')
    _paint_cedar_bridge_h(r, 43, 65, 31, 34)

    # 7 Lush Twilight Wild-Encounter Grass Meadows (`SH_TALL` tag=2 -> triggers [860] Lv 76-80 Fairy/Psychic!)
    for gi, box in enumerate([
        (23, 14, 30, 19),   # NW Pixie-Bloom Glade
        (78, 15, 88, 19),   # NE Lantern Grove Grass
        (12, 34, 22, 39),   # West Hollow Twilight Meadow
        (36, 36, 44, 40),   # South-Pond Reed Grass
        (66, 36, 73, 40),   # East-Pond Fairy Grass
        (82, 35, 92, 39),   # East Fairy-Ring Grass
        (14, 52, 26, 57),   # SW Dusk-Edge Grass
        (60, 52, 74, 57),   # SE Woodland Glade Grass
    ]):
        PA._paint_grass_patch(r, *box, seed=860 + gi)

    # ---- 5. Events: Bidirectional Warps, Last Lantern Sliver #1, Healer, Verified Trainers & Items ----
    # North Gate -> 440 Gloaming `(41, 65)` facing up!
    for idx, ex in enumerate(range(68, 73)):
        E.append({
            'type': 'warp', 'name': f'To Gloaming {idx + 1}', 'at': [ex, 0],
            'to': {'map': 440, 'x': 41, 'y': 65, 'dir': 'up'}, 'se': 'Door exit',
        })

    # East Gate -> 861 The Thornwar Marches `(3, 76)` facing right!
    for idx, ey in enumerate(range(46, 51)):
        E.append({
            'type': 'warp', 'name': f'To Thornwar Marches {idx + 1}', 'at': [W - 1, ey],
            'to': {'map': 861, 'x': 3, 'y': 76, 'dir': 'right'}, 'se': 'Door exit',
        })

    # CANON CH19 GLASSFALL SLIVER #1: Behind the Last Gloaming Lantern `(93, 53)`!
    E.append({
        'type': 'event',
        'name': 'Last Gloaming Lantern (Sliver 1)',
        'at': [93, 53],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': _sliver_script(
                    S_860_SLIVER,
                    "The last lantern of Gloaming swings gently on its hawthorn post, right where dusk thins into mountain daylight.",
                    "Tucked behind the glass pane shines a singing shard of AF 290 light — Wyrmrest Glassfall Sliver (1/5)!",
                    "The last Gloaming lantern burns steadily at the edge of the trees, lighting travellers toward the Thornwar Marches.",
                    bonus_item='MAGICALSEED',
                )
            }],
        }],
    })

    # Wayfarer Lantern-Keeper Healer beside the SW-Central Campfire (`(51, 54)`)
    E.append(PA._healer_npc(
        'Twilight Lantern-Keeper', (51, 54), 'NPC 11', 'up',
        "Lantern-Keeper: The Gloamwood's twilight plays tricks on weary feet. Warm your Pokémon beside my moth-oil hearth?",
        "Lantern-Keeper: Rested and bright! Follow the road east to reach the Thornwar Marches and Thornwatch.",
    ))

    # Lore NPCs: Secret Moving-Path Watcher & Fairy-Ring Listener
    E.append(CC._make_npc('Dusk Botanist', (42, 14), 'NPC 08', 'left', [
        "Dusk Botanist: Look at this fairy ring — wild Florges, Togekiss, and Hatterene gather here every dusk, which in Gloamwood is always!",
        "Dusk Botanist: Rumour says a hidden moss path behind the western lantern-shrine leads to a Pixie Plate, if you don't stare directly at it.",
    ]))
    E.append(CC._make_npc('Truce-Road Courier', (80, 46), 'NPC 14', 'down', [
        "Truce-Road Courier: Once you cross east past that last hawthorn lantern, Elowen's twilight ends and the Thornwar Marches climb straight into Ashkaar's crags.",
    ]))

    # 3 Verified Act V PBS Trainers (Lv 75-81 on :FAIRY_TALE!)
    E.append(PA._trainer_event(
        (56, 17), 'THORNGUARD', 'Captain Rowe', 'down',
        "Thornguard Captain Rowe: Elowen's Truce Road is no stroll for tourists! Let's see if your team respects the Fairy Tale wood!",
        "Thornguard Captain Rowe: Clean footwork under permanent dusk. Walk safe toward Thornwatch!",
        sight=3, field='FAIRY_TALE', sprite='trainer_THORNGUARD',
    ))
    E.append(PA._trainer_event(
        (54, 32), 'COOLTRAINER_F', 'Isolde', 'left',
        "Ace Trainer Isolde: Halfway across Moon-Moth Pond! On a Fairy Tale field, Dragon moves meet their match — ready to test that?",
        "Ace Trainer Isolde: Brilliant! You didn't flinch once at the twilight breeze.",
        sight=3, field='FAIRY_TALE', sprite='trainer_COOLTRAINER_F',
    ))
    E.append(PA._trainer_event(
        (68, 48), 'ISENMAR_SOLDIER_F', 'Soldier', 'left',
        "Wayward Scout: Took a wrong turn off the Truce Road three hours ago — every lantern looks the same! Battle me to clear my head!",
        "Wayward Scout: Whew! East is the Thornwar Marches, right? Thanks, traveller!",
        sight=3, field='FAIRY_TALE', sprite='trainer_ISENMAR_SOLDIER_F',
    ))

    # Collectibles (including Secret NW Pixie-Bloom Glade!)
    E.append(CC._visible_item((15, 19), 'PIXIEPLATE', 'Item Pixie Plate'))         # Secret NW Pixie-Bloom Glade!
    E.append(CC._visible_item((85, 32), 'FAIRYFEATHER', 'Item Fairy Feather'))     # East Fairy Ring!
    E.append(CC._visible_item((16, 48), 'MAXREVIVE', 'Item Max Revive'))           # SW Dusk-Edge Clearing!
    E.append(CC._hidden_item((24, 33), 'SHINYSTONE', 'Hidden Shiny Stone'))        # By West Fairy Ring!
    E.append(CC._hidden_item((97, 18), 'MAGICALSEED', 'Hidden Magical Seed'))      # NE High Canopy!

    # ---- 6. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_860 = [tuple(e['at']) for e in E] + [
        (70, 3), (70, 2), (70, 4), (69, 3), (71, 3),
        (104, 48), (105, 48), (106, 48), (107, 48),
        (54, 32), (93, 53), (93, 54),
    ]
    _dress_woodland_rubric(r, seed=860, hidden_pts=[(24, 33), (97, 18)], exclude_pts=keep_860, max_ht=4)

    # Guarantee CRITICAL `(70, 3)` (440 South Gate landing!) and `(104, 48)` (861 West Gate landing!) are spotless!
    for cx, cy in ((70, 3), (70, 2), (70, 4), (69, 3), (71, 3)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0
    for cx, cy in ((104, 48), (105, 48)):
        m.L[0, cy, cx] = P1('lm_pave0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + solid_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(70, 3), (104, 48)], 'Map 860 The Gloamwood')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(70, 3), label='860 The Gloamwood (108x64 Permanent-Dusk Woodland)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(70, 3), (70, 0), (104, 48), (107, 48), (54, 33), (93, 54)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 860,
        'name': 'The Gloamwood',
        'bgm': 'Natural Park',
        'field': 'FAIRY_TALE',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [-16, -24, 14, 10],   # Permanent fairytale twilight dusk matching 440 Gloaming!
        'metadata': {
            'Name': 'The Gloamwood',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_860,
            'BattleBack': 'forest',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(860, Lr, spec, '860_the_gloamwood.yaml',
                   '# GENERATED by mapgen/layouts/gloamwood_frontier.py (Act V Batch 5E): 860 The Gloamwood (108x64, TS 55, :FAIRY_TALE).\n')
    return Lr


# =================================================================================================
# 2. MAP 861 — THE THORNWAR MARCHES (72x92, TS 55 PF Rejuv City, :MOUNTAIN, ZERO outdoor shadows!)
#    4-Tier Highland Borderland Switchbacks, Ember-Oaks, Ruined Thornwar Fort & Goomy "Puddle"!
# =================================================================================================
def build_861():
    W, H = 72, 92
    r, m = PA._new_mountain_map(861, W, H, kit_map={
        1: 'rw5_gf', 2: 'shs5_gf', 3: 'rw5_gf', 4: 'shs5_gf', 5: 'rw5_gf', 'default': 'rw5_gf'
    })

    # ---- 1. Sculpt 4 Climbing Highland Switchback Tiers (5-Row Mountain Cliffs!) ----
    m.ht[:, :] = 5  # Jagged outer Ashkaar/Elowen border ridge

    # Tier 4 — North Highland Crest & Approach to 870 Thornwatch (ht=4, y=4..22, x=4..67)
    # Open North Gate Corridor centered on x=36 (`x=32..40, y=0..22` -> warp `x=34..38, y=0`, landing `(36, 3)`!)
    m.ht[4:23, 4:68] = 4
    m.ht[0:23, 32:41] = 4

    # Tier 3 — Mid-Ridge Ruined Thornwar Fort & Dragon Switchback (ht=3, y=23..45, x=4..67)
    # 4->3 cliff runs y=22..26, walkable Tier 3 runs y=27..44!
    m.ht[23:46, 4:68] = 3

    # Tier 2 — Lower Switchback & Deserters' Rain-Camp (ht=2, y=46..66, x=4..67)
    # 3->2 cliff runs y=45..49, walkable Tier 2 runs y=50..65!
    m.ht[46:67, 4:68] = 2

    # Tier 1 — South-West Ember-Oak Entry Basin <- 860 The Gloamwood (ht=1, y=67..87, x=4..67)
    # 2->1 cliff runs y=66..70, walkable Tier 1 runs y=71..86!
    m.ht[67:88, 4:68] = 1
    # West Gate Corridor from 860: open x=0..8, y=68..83 -> cliff y=67..71, walkable y=72..82! (`(3, 76)` spotless!)
    m.ht[68:84, 0:9] = 1

    # Organic stepped highland cliff promontories breaking straight horizontal bands (clear of stairs & fort!)
    m.ht[66:69, 10:28] = 2     # SW Cliff Spur jutting over Tier 1
    m.ht[45:48, 30:48] = 3     # Fort Emberthorn Southern Bastion Spur jutting over Rain-Camp!
    m.ht[22:25, 4:15] = 4      # NW Crag Spur!
    m.ht[22:25, 56:68] = 4     # NE Crag Spur!

    # Steep Highland Switchback 5-Wide Stone Staircases (climbing East -> West -> East -> North!)
    m.stairs(50, 66, w=5, n=5, c='u')   # Tier 1 -> Tier 2 East Switchback Stair (x=50..54, y=66..70)
    m.stairs(14, 45, w=5, n=5, c='u')   # Tier 2 -> Tier 3 West Switchback Stair (x=14..18, y=45..49)
    m.stairs(46, 22, w=5, n=5, c='u')   # Tier 3 -> Tier 4 East Crest Stair (x=46..50, y=22..26)
    m.stairs(20, 22, w=5, n=5, c='u')   # Tier 3 -> Tier 4 West Bastion Stair (x=20..24, y=22..26)

    m.plan_cliffs(rows=5)

    # Small Highland Rain-Pool beside the Deserters' Rain-Camp (Tier 2 East: x=52..62, y=54..61)
    rain_pool = np.zeros((H, W), dtype=bool)
    for y in range(54, 62):
        for x in range(52, 63):
            if ((x - 57.0) / 5.2) ** 2 + ((y - 57.5) / 3.4) ** 2 <= 1.0:
                rain_pool[y, x] = True

    E = []
    sign_bases = []

    # ---- 2. Ruined Thornwar Fort, Deserters' Rain-Camp, Ember-Oaks & Warworks ----
    # Tier 3 Center-West: SECRET RUINED THORNWAR FORT (`gt_tower`, `wr_tower_wreck`, `wr_wartent`, palisades!)
    CC._place_prop(r, 'gt_tower', 26, 28, solid=True)
    CC._place_prop(r, 'wr_tower_wreck', 32, 30, solid=True)
    CC._place_prop(r, 'wr_tower_wreck', 54, 30, solid=True)
    ev_fort, _ = CC._place_bldg(
        r, 'wr_wartent', 37, 29,
        door_name='Old Garrison Command Tent',
        plaque="OLD THORNWAR GARRISON — Three hundred years of weathered dispatch ledgers stacked in neat columns.",
    )
    if ev_fort:
        E.append(ev_fort)
    PA._place_palisade_h(r, 24, 31, 35)
    PA._place_palisade_h(r, 40, 47, 35)
    for bx, by in ((32, 34), (39, 34), (32, 4), (40, 4), (49, 71), (55, 71), (13, 50), (19, 50)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)
    for bx, by in ((30, 35), (42, 35), (30, 12), (42, 12)):
        CC._place_prop(r, 'wr_ban_bone', bx, by, solid=True)

    # Tier 2 Central-East: THE DESERTERS' RAIN-CAMP (`wr_tent_b`, `wr_tent_w`, `sh_campfire`, log benches!)
    CC._place_prop(r, 'wr_tent_b', 31, 53, solid=True)
    CC._place_prop(r, 'wr_tent_w', 38, 53, solid=True)
    CC._place_prop(r, 'sh_campfire', 34, 57, solid=True)
    for bx, by in ((31, 58), (40, 58)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)
    CC._place_prop(r, 'wr_bonecart', 44, 54, solid=True)

    # Dense Fire-Scarred Ember-Oaks (`nt_tree_red`), Charred Snags (`nt_deadtree`), Ruined Columns & Boulders!
    for nm, px, py in (
        # Tier 1: Ember-Oak Verge meeting Gloamwood
        ('nt_tree_red', 10, 72), ('nt_tree_red', 24, 72), ('nt_deadtree', 18, 79),
        ('nt_tree_red', 38, 73), ('nt_deadtree', 44, 80), ('nt_tree_red', 60, 73), ('nt_boulder', 31, 79),
        ('nt_tree_red', 5, 81), ('nt_boulder', 49, 82), ('nt_deadtree', 64, 81),
        # Tier 2: Rain-Camp Highland Slope
        ('nt_tree_red', 7, 52), ('nt_deadtree', 24, 53), ('nt_tree_red', 22, 60),
        ('nt_boulder', 48, 52), ('nt_deadtree', 64, 52), ('nt_tree_red', 62, 61),
        ('nr_colfall', 27, 57), ('nt_boulder', 5, 62),
        # Tier 3: Ruined Fort Ridge
        ('nt_tree_red', 8, 29), ('nt_deadtree', 18, 37), ('nt_tree_red', 58, 36), ('nt_boulder', 50, 38),
        ('nr_ruin', 14, 30), ('nr_colfall', 52, 34), ('nt_tree_red', 63, 29),
        # Tier 4: North Highland Crest
        ('nt_tree_red', 10, 10), ('nt_deadtree', 16, 15), ('nt_tree_red', 56, 10),
        ('nt_boulder', 52, 16), ('nt_pine_a', 26, 9), ('nt_pine_b', 45, 9),
        ('nr_ruin', 28, 13), ('nr_ruin', 42, 13), ('nt_tree_red', 62, 14),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Highland Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Thornwar Marches West Sign', 9, 76,
        "THE THORNWAR MARCHES — Elowen / Ashkaar Borderland (:MOUNTAIN).\n"
        "West: The Gloamwood (860)  |  North Ridge Switchbacks: Thornwatch (870).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Ruined Fort Marker', 34, 37,
        "FORT EMBERTHORN (RUINED) — Built in the Thornwar three centuries ago. Smoke still rises from its watch-tent.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Thornwatch Approach Sign', 33, 6,
        "NORTH: THORNWATCH (870) — Old Thornwar Border Fort & Frontier Market Town.\n"
        "'Three hundred years of border bells; charcoal and steel keep the peace.'",
    )

    open_861 = (
        [(x, y) for x in range(31, 42) for y in range(0, 8)]
        + [(x, y) for x in range(0, 9) for y in range(70, 82)]
    )
    _seal_forest_perimeter(r, open_861, ['nt_tree_red', 'nt_deadtree', 'nt_pine_a', 'nt_boulder'], min_ht=5)

    # ---- 3. Paint Value-Separated Mountain Stone, Ember-Ash Switchback Roads & Dragon Wild Grass ----
    m.paint()
    CC._paint_tier_ground(r, 5, [P1('S_m2a'), P1('S_m3a')], seed=10)
    CC._paint_tier_ground(r, 4, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=11)
    CC._paint_tier_ground(r, 3, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=12)
    CC._paint_tier_ground(r, 2, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=13)
    CC._paint_tier_ground(r, 1, [P1('S_f0'), P1('S_f1'), P1('S_f2'), P1('S_f3')], seed=14)

    # Switchback Dirt/Flagstone Highway connecting West Gate -> East Stair -> Rain-Camp -> West Stair -> Fort -> North Gate!
    road_pal = [P1('lm_plaza0'), P1('lm_plaza1')]
    CC._paint_tile_rect(r, 0, 74, 54, 78, road_pal, seed=8611, under_props=True)
    CC._paint_tile_rect(r, 50, 71, 54, 77, road_pal, seed=8612, under_props=True)
    CC._paint_tile_rect(r, 14, 61, 54, 64, road_pal, seed=8613, under_props=True)
    CC._paint_tile_rect(r, 14, 50, 18, 63, road_pal, seed=8614, under_props=True)
    CC._paint_tile_rect(r, 14, 39, 52, 42, road_pal, seed=8615, under_props=True)
    CC._paint_tile_rect(r, 20, 27, 24, 41, road_pal, seed=8616, under_props=True)
    CC._paint_tile_rect(r, 46, 27, 50, 41, road_pal, seed=8617, under_props=True)
    CC._paint_tile_rect(r, 20, 17, 50, 20, road_pal, seed=8618, under_props=True)
    CC._paint_tile_rect(r, 34, 0, 38, 19, road_pal, seed=8619, under_props=True)

    # Paint Highland Rain-Pool
    CC._paint_water_mask(r, rain_pool, auto_name='Ocean', cls_char='w')

    # Scatter glowing Thornwar ember-ash patches (`wr_ember0..2`) near charred oaks!
    ember_t = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for idx, (ex, ey) in enumerate([
        (13, 73), (27, 73), (41, 74), (61, 78), (27, 54), (48, 56), (12, 34), (54, 35), (14, 13), (58, 13)
    ]):
        if not m.cliff[ey, ex] and not m.taken[ey, ex]:
            m.L[1, ey, ex] = ember_t[idx % 3]

    # 7 Dragon-Highland Wild-Encounter Grass Patches (`SH_TALL` tag=2 -> triggers [861] Lv 77-82 Dragons/Fire!)
    for gi, box in enumerate([
        (10, 80, 23, 85),   # SW Ember-Oak Grass
        (33, 80, 46, 85),   # SE Foothill Dragon Grass
        (56, 76, 65, 83),   # East Base Switchback Grass
        (7, 56, 13, 63),    # West Slope Highland Grass
        (6, 33, 15, 39),    # West Fort Approach Grass
        (54, 39, 64, 43),   # East Fort Crag Grass
        (7, 11, 17, 17),    # NW Highland Crest Grass
        (54, 12, 64, 18),   # NE Highland Crest Grass
    ]):
        PA._paint_grass_patch(r, *box, seed=861 + gi)

    # ---- 4. Events: Warps, Goomy "Puddle" Gift, Secret Garrison Stand-Down, Healer & Trainers ----
    # West Gate -> 860 The Gloamwood `(104, 48)` facing left!
    for idx, ey in enumerate(range(74, 79)):
        E.append({
            'type': 'warp', 'name': f'To Gloamwood {idx + 1}', 'at': [0, ey],
            'to': {'map': 860, 'x': 104, 'y': 48, 'dir': 'left'}, 'se': 'Door exit',
        })

    # North Gate -> 870 Thornwatch `(23, 37)` facing up!
    for idx, ex in enumerate(range(34, 39)):
        E.append({
            'type': 'warp', 'name': f'To Thornwatch {idx + 1}', 'at': [ex, 0],
            'to': {'map': 870, 'x': 23, 'y': 37, 'dir': 'up'}, 'se': 'Door exit',
        })

    # CANON CH19 EVENTMON GIFT: Goomy "Puddle" (Lv 50, Hydration) at Deserters' Rain-Camp!
    goomy_rb = (
        f'if $game_switches[{S_861_GOOMY}]\n'
        '  pbMessage(_INTL("Isenmar Boy: Puddle looks happy travelling with you! Tell it the rain-camp says hullo."))\n'
        'else\n'
        '  pbMessage(_INTL("Isenmar Boy: This little Goomy followed me all the way from the Ossaria trenches. It likes the rain."))\n'
        '  pbMessage(_INTL("Isenmar Boy: Everybody in this camp hates the rain. It\'s nice to have one of us who doesn\'t — but it deserves a real trainer."))\n'
        '  if pbConfirmMessage(_INTL("Welcome Goomy \\"Puddle\\" (Lv. 50, Hydration) onto your team?"))\n'
        '    pkmn = Pokemon.new(:GOOMY, 50)\n'
        '    pkmn.name = "Puddle"\n'
        '    pkmn.ability_index = 1\n'
        '    if pbAddPokemon(pkmn)\n'
        f'      $game_switches[{S_861_GOOMY}] = true\n'
        '      pbMessage(_INTL("Isenmar Boy: Take good care of Puddle! Maybe one day it\'ll out-soak a dragon."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Isenmar Boy (Goomy Puddle Gift)', 'at': [48, 59],
        'pages': [{'graphic': {'sprite': 'trainer_ISENMAR_SOLDIER_M', 'dir': 'right'}, 'trigger': 'action',
                   'commands': [{'script': goomy_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Rain-Camp Goomy Puddle', 'at': [50, 59],
        'pages': [
            {'graphic': {'sprite': 'Followers/GOOMY', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'se': 'Cries/GOOMY'}, 'Puddle the Goomy squelches contentedly in a rainwater puddle and blinks happily up at you!']},
            {'cond': {'switch': S_861_GOOMY}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Rain-Camp Deserter Medic Healer (`(36, 59)`)
    E.append(PA._healer_npc(
        'Rain-Camp Deserter Medic', (36, 59), 'trainer_ASHKAAR_SOLDIER_F', 'up',
        "Ashkaar Deserter: Isenmar and Ashkaar share the same stew-pot in this rain-camp. Want to rest your Pokémon by our fire?",
        "Ashkaar Deserter: All patched up. Watch the upper ridge — the old fort's sergeant still thinks the Thornwar's on.",
    ))

    # CANON SECRET: Ruined Thornwar Fort Garrison that never got the order to stand down (`S_861_GARRISON`)!
    garrison_rb = (
        f'if $game_switches[{S_861_GARRISON}]\n'
        '  pbMessage(_INTL("Old Thornwar Sergeant: Three hundred years on watch, relieved at last. Might walk up to Thornwatch for a bowl of hot broth."))\n'
        'else\n'
        '  pbMessage(_INTL("Old Thornwar Sergeant: Halt! Identify your banner — Elowen Crown or Ashkaar Dominion! Fort Emberthorn holds the ridge!"))\n'
        '  pbSEPlay("GUI sel decision", 75, 120) rescue nil\n'
        '  pbMessage(_INTL("You hold up your Accord Badge Case — seventeen Warden Seals of every kingdom chiming softly together."))\n'
        '  pbMessage(_INTL("Old Thornwar Sergeant: ...Wait. Elowen AND Ashkaar sealed the Accord? Nobody ever sent a runner up this cliff to tell us to stand down!"))\n'
        '  pbMessage(_INTL("Old Thornwar Sergeant: Ha... three generations of my family kept this watch-fire lit for nothing. Take our garrison\'s iron vest — you\'ll need it more than we do."))\n'
        '  pbReceiveItem(:ASSAULTVEST)\n'
        f'  $game_switches[{S_861_GARRISON}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Old Thornwar Garrison Sergeant', 'at': [36, 34],
        'pages': [{'graphic': {'sprite': 'trainer_THORNWATCH', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': garrison_rb}]}],
    })

    # 4 Verified Act V PBS Trainers (Lv 80-83 on :MOUNTAIN!)
    E.append(PA._trainer_event(
        (28, 76), 'ASHKAAR_SOLDIER_M', 'Soldier', 'down',
        "Ex-Rider Scout: Left the war-camp for the high air of the Marches — still remember how to fight on mountain rock!",
        "Ex-Rider Scout: Solid footing! Keep climbing east to the switchback stair.",
        sight=3, field='MOUNTAIN', version=1, sprite='trainer_ASHKAAR_SOLDIER_M',
    ))
    E.append(PA._trainer_event(
        (26, 62), 'ISENMAR_SOLDIER_M', 'Soldier', 'down',
        "Highland Outrider: Rain-slick cliffs and burning oaks — let's see if your team keeps its balance!",
        "Highland Outrider: Strong as glacial granite! The west stair climbs to the ruined fort.",
        sight=3, field='MOUNTAIN', version=1, sprite='trainer_ISENMAR_SOLDIER_M',
    ))
    E.append(PA._trainer_event(
        (46, 39), 'ASHKAAR_SOLDIER_F', 'Soldier', 'left',
        "Thornwar Patrol: The ridge above Fort Emberthorn belongs to Dragons and Steel! Ready for a mountain clash?",
        "Thornwar Patrol: Impressive! Thornwatch's bell-tower lies just over the north crest.",
        sight=3, field='MOUNTAIN', version=1, sprite='trainer_ASHKAAR_SOLDIER_F',
    ))
    E.append(PA._trainer_event(
        (36, 17), 'ASHKAAR_SOLDIER', 'Garrok', 'down',
        "Highland Veteran Garrok: One last highland bout before Thornwatch's gates! Show me the weight of seventeen badges!",
        "Highland Veteran Garrok: Worth every Seal! Step north into Thornwatch.",
        sight=3, field='MOUNTAIN', sprite='trainer_ASHKAAR_SOLDIER_M',
    ))

    # Highland Collectibles
    E.append(CC._visible_item((60, 84), 'CHARCOAL', 'Item Charcoal'))
    E.append(CC._visible_item((10, 52), 'DRAGONFANG', 'Item Dragon Fang'))
    E.append(CC._visible_item((60, 32), 'FULLRESTORE', 'Item Full Restore'))
    E.append(CC._hidden_item((14, 15), 'HEATROCK', 'Hidden Heat Rock'))
    E.append(CC._hidden_item((60, 15), 'PPUP', 'Hidden PP Up'))

    # ---- 5. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_861 = [tuple(e['at']) for e in E] + [
        (3, 76), (2, 76), (4, 76), (36, 3), (36, 2), (36, 4), (36, 0),
    ]
    PA._dress_mountain_rubric(r, seed=861, hidden_pts=[(14, 15), (60, 15)], exclude_pts=keep_861, max_ht=5)

    for cx, cy in ((3, 76), (2, 76), (36, 3), (36, 2)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    CC._seal_cells(Lr, TID_CITY, sign_bases + r.seal_doors)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(3, 76), (36, 3)], 'Map 861 The Thornwar Marches')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(3, 76), label='861 The Thornwar Marches (72x92 Highland Switchbacks)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(3, 76), (0, 76), (36, 3), (36, 0), (52, 68), (16, 47), (48, 24)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 861,
        'name': 'The Thornwar Marches',
        'bgm': 'Route 3',
        'field': 'MOUNTAIN',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'tone': [6, -4, -10, 4],    # Smoky amber-slate highland borderland atmosphere!
        'metadata': {
            'Name': 'The Thornwar Marches',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_861,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(861, Lr, spec, '861_the_thornwar_marches.yaml',
                   '# GENERATED by mapgen/layouts/gloamwood_frontier.py (Act V Batch 5E): 861 The Thornwar Marches (72x92, TS 55, :MOUNTAIN).\n')
    return Lr


# =================================================================================================
# 3. MAP 870 — THORNWATCH (48x40, TS 55 PF Rejuv City, Old Border Fort Market Town, ZERO shadows!)
#    STRICT AXIAL SYMMETRY: Center x=23 (`pf_bellpost`, 5x5 `lm_sun` x=21..25, odd 5-wide stair
#    x=21..25, Garrison Hall door x=23, South Gate x=21..25, landing `(23, 37)`)!
# =================================================================================================
def build_870():
    W, H = 48, 40
    r, m = PA._new_mountain_map(870, W, H, kit_map={
        1: 'rw5_gf', 2: 'shs5_gf', 3: 'rw5_gf', 4: 'rw5_gf', 'default': 'rw5_gf'
    })

    # ---- 1. Sculpt 3-Tier Fortified Border Market Town (5-Row Cut-Stone Cliffs!) ----
    m.ht[:, :] = 4  # Fortified outer crag ramparts

    # Tier 3 — Upper Hawthorn Truce-Bell Bastion (ht=3, y=2..12, x=5..42)
    # 4->3 cliff runs y=1..5, walkable Upper Bastion runs y=6..11!
    m.ht[2:13, 5:43] = 3

    # Tier 2 — Mid Fortified Garrison Terrace & East Road to 872 The Wyrmspine (ht=2, y=13..26, x=4..43)
    # 3->2 cliff runs y=12..16, walkable Tier 2 runs y=17..25!
    m.ht[13:27, 4:44] = 2
    # East Gate Corridor -> 872 The Wyrmspine: open x=42..47, y=13..26 -> cliff y=12..16, walkable y=17..25!
    m.ht[13:27, 42:48] = 2

    # Tier 1 — Lower Frontier Charcoal & Herb Market Square + South Fortified Gatehouse (ht=1, y=27..37, x=4..43)
    # 2->1 cliff runs y=26..30, walkable Tier 1 runs y=31..37!
    m.ht[27:38, 4:44] = 1
    # South Gate Corridor centered on x=23 (`x=20..26, y=35..39` -> warp `x=21..25, y=39`, landing `(23, 37)`!)
    m.ht[35:40, 20:27] = 1

    # Odd 5-Wide Grand Stone Staircases (100% axially aligned with landmarks!)
    m.stairs(21, 12, w=5, n=5, c='u')   # Central Truce-Bell Citadel Stair (x=21..25, center 23, y=12..16!)
    m.stairs(10, 26, w=5, n=5, c='u')   # West PC Civic Stair (x=10..14, center 12 under wb_pc door!, y=26..30!)
    m.stairs(32, 26, w=5, n=5, c='u')   # East Foundry Market Stair (x=32..36, center 34, y=26..30!)

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []
    solid_bases = []

    # ---- 2. Tier 3: Hawthorn Truce-Bell Citadel (Centered on x=23!) ----
    # Twin Bastion Watchtowers (`gt_tower` 3x6) symmetrically framing x=23!
    CC._place_prop(r, 'gt_tower', 13, 5, solid=True)
    CC._place_prop(r, 'gt_tower', 31, 5, solid=True)
    # THE THORNWATCH TRUCE BELL (`pf_bellpost` 1x3 at (23, 5..7) -> base (23, 7) centered dead on x=23!)
    CC._place_prop(r, 'pf_bellpost', 23, 5, solid=True)
    solid_bases.append((23, 7))
    # Flanking Roaring Garrison Braziers & Hawthorn Trees (symmetrical around x=23!)
    for bx, by in ((18, 7), (28, 7), (19, 10), (27, 10)):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)
    for nm, px, py in (('nt_tree_red', 7, 6), ('nt_blossom', 37, 6)):
        CC._place_prop(r, nm, px, py, solid=True)
    CC._place_rail_row(r, 7, 20, 12)
    CC._place_rail_row(r, 26, 40, 12)

    # ---- 3. Tier 2: Thornwatch PC, Garrison Hall & Bell-Foundry Lodge ----
    # West: THORNWATCH POKÉMON CENTER (`wb_pc` 9x6 at (8, 18) -> door (12, 23) -> link T870_PC -> 871!)
    ev_pc, _ = CC._place_bldg(r, 'wb_pc', 8, 18, door_link='T870_PC', door_name='Thornwatch PC Door')
    if ev_pc:
        E.append(ev_pc)
    # Center: Border Garrison Longhouse (`wb_long` 9x6 at (19, 17) -> door (23, 22) dead on x=23!)
    ev_hall, _ = CC._place_bldg(
        r, 'wb_long', 19, 17,
        door_name='Thornwatch Garrison Hall Door',
        plaque="THORNWATCH GARRISON HALL — 'Elowen's oak and Ashkaar's iron share one roof since the Accord.'",
    )
    if ev_hall:
        E.append(ev_hall)
    # East: Ashkaar Smith & Bell-Foundry Lodge (`wb_long2` 8x6 at (31, 18) -> door (33, 23), cohesive Nordic timber fort!)
    ev_forge, _ = CC._place_bldg(
        r, 'wb_long2', 31, 18,
        door_name='Thornwatch Bell-Foundry Door',
        plaque="THORNWATCH SMITHY & BELL-FOUNDRY — Charcoal from Elowen's burners, dragonsmith steel from Ashkaar.",
    )
    if ev_forge:
        E.append(ev_forge)

    CC._place_rail_row(r, 15, 31, 26)
    for lx, ly in ((6, 20), (17, 21), (29, 21), (41, 18), (41, 23)):
        CC._place_prop(r, 'pf_lantern', lx, ly, solid=True)

    # ---- 4. Tier 1: Frontier Charcoal & Dragon-Herb Market Square + Fortified South Gate ----
    # Twin South Gatehouse Watchtowers framing South Exit (`x=21..25`)!
    CC._place_prop(r, 'gt_tower', 16, 32, solid=True)
    CC._place_prop(r, 'gt_tower', 28, 32, solid=True)
    # Frontier Market Stalls (`pf_stall0..4`) flanking the communal square!
    for nm, sx, sy in (
        ('pf_stall0', 6, 31),    # Elowen Charcoal & Forest Herbs Stall
        ('pf_stall2', 11, 31),   # Dragon-Rider Salves & Berries Stall
        ('pf_stall3', 32, 31),   # Ashkaar Forged Tools & Battle Gear Stall
        ('pf_stall4', 38, 31),   # Border Curios & Evolution Stones Stall
    ):
        CC._place_prop(r, nm, sx, sy, solid=True)
    # Central Market Hearth (`sh_campfire` 5x2 at (21, 32) centered dead on x=23!)
    CC._place_prop(r, 'sh_campfire', 21, 32, solid=True)
    CC._place_prop(r, 'wr_bonecart', 6, 35, solid=True)
    CC._place_prop(r, 'hb_barrels', 40, 35, solid=True)

    # Solid Town Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Thornwatch Welcome Sign', 19, 36,
        "THORNWATCH — Old Thornwar Border Fort & Market Town.\n"
        "East: The Wyrmspine (872) -> Wyrmrest  |  South: The Thornwar Marches (861)  |  Upper Bastion: Truce Bell.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Truce Bell Plaque', 20, 8,
        "THE THORNWATCH TRUCE BELL — Cast from Elowen bronze and Ashkaar iron. Rung whenever a border army crossed — silent since the Accord.",
    )

    open_870 = (
        [(x, y) for x in range(19, 28) for y in range(35, 40)]
        + [(x, y) for x in range(42, 48) for y in range(17, 26)]
    )
    _seal_forest_perimeter(r, open_870, ['nt_tree_red', 'nt_pine_a', 'nt_pine_b', 'nt_boulder'], min_ht=4)

    # ---- 5. Paint Value-Separated Cut-Stone Bastion Terraces & Symmetrical Sunburst Mosaic ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('S_m2a'), P1('S_m3a')], seed=70)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=71)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=72)
    CC._paint_tier_ground(r, 1, [P1('lm_low0'), P1('lm_low1'), P1('lm_low2'), P1('lm_low3')], seed=73)

    # Odd 5x5 Sunburst Mosaic (`lm_sun`) centered at x=23 (`x=21..25, y=7..11`), aligned dead over Stair `x=21..25`!
    CC._place_sun_mosaic(r, 21, 7)
    # Bright flagstone civic avenue on Tier 2 linking PC (12, 24) <-> Garrison Hall (23, 24) <-> Foundry (33, 24) <-> East Gate!
    CC._paint_tile_rect(r, 8, 23, 47, 25, [P1('lm_plaza0'), P1('lm_plaza1')], seed=74, under_props=True)
    # South Gate flagstone approach centered on x=21..25!
    CC._paint_tile_rect(r, 21, 34, 25, 39, [P1('lm_plaza0'), P1('lm_plaza1')], seed=75, under_props=True)

    # ---- 6. Events: Warps, Watch-Captain Brome Duel, Truce Bell Sliver & Sidequest, Live Vendors ----
    # South Gate -> 861 The Thornwar Marches `(36, 3)` facing down!
    for idx, ex in enumerate(range(21, 26)):
        E.append({
            'type': 'warp', 'name': f'To Thornwar Marches {idx + 1}', 'at': [ex, H - 1],
            'to': {'map': 861, 'x': 36, 'y': 3, 'dir': 'down'}, 'se': 'Door exit',
        })

    # East Gate -> 872 The Wyrmspine `(3, 47)` facing right!
    for idx, ey in enumerate(range(19, 24)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmspine {idx + 1}', 'at': [W - 1, ey],
            'to': {'map': 872, 'x': 3, 'y': 47, 'dir': 'right'}, 'se': 'Door exit',
        })

    # CANON CH19 GLASSFALL SLIVER #2: Behind the Thornwatch Truce Bell `(23, 7)`!
    E.append({
        'type': 'event',
        'name': 'Thornwatch Truce Bell (Sliver 2)',
        'at': [23, 7],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': _sliver_script(
                    S_870_SLIVER,
                    "You peer behind the cracked bronze rim of the Thornwatch Truce Bell in its hawthorn tower.",
                    "Wedged in the bell-frame vibrates a clear musical shard — Wyrmrest Glassfall Sliver (2/5)!",
                    "The Thornwatch Truce Bell hangs quiet above the border fort, humming softly in the mountain wind.",
                )
            }],
        }],
    })

    # CANON CH19 WATCH-CAPTAIN BROME OPTIONAL DUEL (`[THORNWATCH, Brome]`, Lv 80-82!)
    brome_rb = (
        f'if $game_switches[{S_870_BROME_DUEL}]\n'
        '  pbMessage(_INTL("Watch-Captain Brome: That bout rang louder than my bell! Carry that strength up the Wyrmspine to Lady Sigrun."))\n'
        'else\n'
        '  pbMessage(_INTL("Watch-Captain Brome: Elowen\'s on one side of this hedge and Ashkaar\'s on the other. For three hundred years we\'ve rung the bell when one side crossed."))\n'
        '  pbMessage(_INTL("Watch-Captain Brome: We\'ve not rung it since the Accord. We nearly rang it last week — a great white dragon flew over. It was going *away*."))\n'
        '  if pbConfirmMessage(_INTL("Watch-Captain Brome: Care for an honest border-watch spar before you climb the Wyrmspine?"))\n'
        '    if TrainerBattle.start(:THORNWATCH, "Brome")\n'
        '      pbMessage(_INTL("Watch-Captain Brome: Ha! Clean steel and steady nerves! Take this Dragon Scale — Sigrun\'s riders will know you passed Thornwatch."))\n'
        '      pbReceiveItem(:DRAGONSCALE)\n'
        f'      $game_switches[{S_870_BROME_DUEL}] = true\n'
        '    else\n'
        '      pbMessage(_INTL("Watch-Captain Brome: Rest inside our timber Pokémon Center below and try again anytime."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Watch-Captain Brome', 'at': [26, 9],
        'pages': [{'graphic': {'sprite': 'trainer_THORNWATCH', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': brome_rb}]}],
    })

    # CANON SIDEQUEST: "THE TRUCE BELL" — Recast the cracked truce bell (Ashkaar Smith & Elowen Charcoal-Burner!)
    foundry_rb = (
        f'if $game_switches[{S_870_BELL_RECAST}]\n'
        '  pbMessage(_INTL("Master Bell-Smith: Listen to that resonance! Elowen oak-charcoal and Ashkaar iron — the recast Truce Bell will ring clear for another three hundred years!"))\n'
        'else\n'
        '  pbMessage(_INTL("Master Bell-Smith: That crack in Thornwatch\'s Truce Bell has bothered our forge for twenty winters. My Ashkaar iron needs Elowen\'s hot charcoal to braze it true."))\n'
        '  pbMessage(_INTL("Master Bell-Smith: Help me choose the right brazing alloy for a border bell that belongs to both kingdoms!"))\n'
        '  c = pbMessage(_INTL("Which blend should seal the Truce Bell\'s crack?"), [\n'
        '    _INTL("Equal Elowen oak-charcoal & Ashkaar sky-iron"),\n'
        '    _INTL("Pure Ashkaar iron only"),\n'
        '    _INTL("Leave it cracked for now")\n'
        '  ], 3)\n'
        '  if c == 0\n'
        '    pbSEPlay("Anim/HealBell", 90, 100)\n'
        '    pbMessage(_INTL("CLANG — HMMMMM! The recast bronze-and-iron seam rings out across all three terraces of Thornwatch!"))\n'
        '    pbMessage(_INTL("Master Bell-Smith: Pure harmony! Even the dragon-riders in the market cheered! Take this Soothe Bell and Charcoal from our foundry."))\n'
        '    pbReceiveItem(:SOOTHEBELL)\n'
        '    pbReceiveItem(:CHARCOAL)\n'
        f'    $game_switches[{S_870_BELL_RECAST}] = true\n'
        '  elsif c == 1\n'
        '    pbMessage(_INTL("Master Bell-Smith: Too brittle without Elowen charcoal to temper the heat! Think on what keeps Thornwatch together and ask again."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Master Bell-Smith (The Truce Bell)', 'at': [35, 24],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': foundry_rb}]}],
    })

    # Optional Bell-Ringer Friendly Bout (`[ASHKAAR_SOLDIER_M, Soldier]` Lv 79-80!)
    peal_rb = (
        'if $game_self_switches[[@map_id, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Bell-Ringer Peal: What a ring! My Bronzong hasn\'t echoed like that in years!"))\n'
        'else\n'
        '  pbMessage(_INTL("Bell-Ringer Peal: I\'m the bell-ringer of Thornwatch — thirty years of brass and sound! Care for a quick acoustic exhibition?"))\n'
        '  if pbConfirmMessage(_INTL("Spar with Bell-Ringer Peal?"))\n'
        '    if TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Soldier")\n'
        '      pbMessage(_INTL("Bell-Ringer Peal: Clear as a silver chime! Here\'s a fresh Full Restore for the Wyrmspine."))\n'
        '      pbReceiveItem(:FULLRESTORE)\n'
        '      $game_self_switches[[@map_id, @event_id, "A"]] = true\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bell-Ringer Peal', 'at': [18, 9],
        'pages': [{'graphic': {'sprite': 'trainer_GENTLEMAN', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': peal_rb}]}],
    })

    # Live Frontier Trade Vendors (Charcoal & Forest Herbs <-> Forged Tools & Battle Gear!)
    E.append(PA._vendor_event(
        'Elowen Charcoal & Herb Vendor', (7, 33), 'NPC 18', 'down',
        "Charcoal & Herb Vendor: Fresh Gloamwood herbs, kiln-baked oak charcoal, and dragon-soothing remedies — favourite stop of every Ashkaar rider!",
        ['CHARCOAL', 'MAGICALSEED', 'ELEMENTALSEED', 'FULLRESTORE', 'HYPERPOTION', 'FULLHEAL', 'REVIVE', 'ULTRABALL', 'DUSKBALL'],
    ))
    E.append(PA._vendor_event(
        'Ashkaar Forged-Tools & Gear Vendor', (33, 33), 'trainer_ASHKAAR_SOLDIER_M', 'down',
        "Forged-Tools Vendor: Ashkaar tempered shears, pitons, Dragon Fangs, and high-altitude Poké Balls for the Wyrmspine climb!",
        ['DRAGONFANG', 'HEATROCK', 'FIRESTONE', 'SHINYSTONE', 'EXPERTBELT', 'FOCUSSASH', 'TIMERBALL', 'QUICKBALL', 'MAXREVIVE'],
    ))

    # Culture-Mix Townspeople (Elowen Charcoal-Burners + Ashkaar Dragon-Riders!)
    E.append(CC._make_npc('Elowen Charcoal-Burner', (12, 34), 'NPC 06', 'right', [
        "Charcoal-Burner: Funny how peace works — our great-grandfathers shot arrows over this wall, and today I trade oak charcoal to Ashkaar smiths for steel axes.",
    ]))
    E.append(CC._make_npc('Dragon-Rider Herb Buyer', (14, 34), 'trainer_WYRM_RIDER', 'left', [
        "Dragon-Rider: Nothing calms a Flygon's dry scales after high-altitude patrol like Elowen dusk-herb salve. Don't tell the Dominar I buy it here!",
    ]))
    E.append(CC._make_npc('Wyrmspine Gate Lookout', (43, 22), 'trainer_ASHKAAR_EMBER_RIDER', 'left', [
        "Wyrmspine Lookout: East lies The Wyrmspine (872) — vertebral crags, dragon roost-poles, and hot springs all the way up to Wyrmrest's Last Gate!",
    ]))
    E.append({
        'type': 'event', 'name': 'Market Flygon', 'at': [38, 34],
        'pages': [{'graphic': {'sprite': 'Followers/FLYGON', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'se': 'Cries/FLYGON'}, 'Flygon sniffs a bundle of dried Gloamwood herbs and chirps contentedly.']}],
    })

    # Town Collectibles
    E.append(CC._visible_item((11, 10), 'DRAGONFANG', 'Item Dragon Fang'))
    E.append(CC._hidden_item((36, 10), 'BIGNUGGET', 'Hidden Big Nugget'))

    # ---- 7. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_870 = [tuple(e['at']) for e in E] + [
        (12, 24), (12, 23), (23, 37), (23, 38), (23, 39), (44, 21), (47, 21), (23, 7), (23, 8),
    ]
    PA._dress_mountain_rubric(r, seed=870, hidden_pts=[(36, 10)], exclude_pts=keep_870, max_ht=4)

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    # Guarantee HealingSpot `(12, 24)` & arrival tiles spotless!
    for cx, cy in ((12, 24), (23, 37), (44, 21)):
        Lr[1, cy, cx] = 0
        Lr[2, cy, cx] = 0

    CC._seal_cells(Lr, TID_CITY, sign_bases + solid_bases + r.seal_doors + [(x, 1) for x in range(5, 43)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(12, 24), (23, 37), (44, 21)], 'Map 870 Thornwatch')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(12, 24), label='870 Thornwatch (48x40 Frontier Border Market Town)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(12, 24), (23, 37), (23, 39), (44, 21), (47, 21), (23, 14), (12, 28), (34, 28)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 870,
        'name': 'Thornwatch',
        'bgm': 'Lerucean Town',
        'field': None,
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'tone': [8, 2, -6, 0],
        'metadata': {
            'Name': 'Thornwatch',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'HealingSpot': HEAL_SPOT_870,
            'MapPosition': POS_870,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(870, Lr, spec, '870_thornwatch.yaml',
                   '# GENERATED by mapgen/layouts/gloamwood_frontier.py (Act V Batch 5E): 870 Thornwatch (48x40, TS 55, Frontier Border Town).\n')
    return Lr


# =================================================================================================
# 4. MAP 871 — THORNWATCH POKÉMON CENTER (21x16, TS 34 — Bespoke Frontier Timber-Forge Garrison PC!)
#    Built cleanly via verified `pckit.py` primitives & certified by `PCK.verify_grand_pc`:
#    ZERO fake staircases, ZERO yellow waffle floor stickers, ZERO floating mini-marts, 0px void!
# =================================================================================================
def build_871():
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
    cfg = PCK.THEMES['rimeholt']   # Warm Frontier Cedar-Timber & Dark Stone Garrison Back Wall!

    # Sculpted 21x16 Garrison Infirmary Footprint (0px black void in 512x384 arrival viewport!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Frontier Timber Floorboards + Dark Charcoal Forge-Stone Hearth & Infirmary Aprons + Travertine Dais!
    PCK._put_wing_floor(L, 'oak', 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 5, 6, z=0, mask=floor)      # West Forge-Hearth Bay
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 15, fy0, 19, 6, z=0, mask=floor)    # East Garrison Medic Bay
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, 7, fy0, 13, 6, z=0, mask=floor)    # Central Healing Dais
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.SANDSTONE_TRAVERTINE, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized Frontier Woven Garrison Runners & Crimson Hearth Rugs (ZERO yellow waffle floor stickers!)
    PCK._put_rug(L, PCK.HOTEL_CRIMSON_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, 'nordic', 14, 7, 19, 11, z=1, mask=floor)

    # Vaulted Timber-Forge Back Wall: Matched Gold Garrison Banners, Warm Windows, Timber Pilasters & Media Wall!
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North Recessed Slate Nurse Joy Healing Sanctuary (x=7..13, y=5, verified 0x8f!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'slate_recessed', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='fern')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Frontier Forge-Hearth & Charcoal-Kettle Rest Bay (ZERO fake stairs!)
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.BROWN_WOVEN_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_BLK, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.BROWN_WOVEN_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Garrison Medic & Herbal Poultice Bench + Dragon-Rider Ledger Bookcase (ZERO floating mini-marts!)
    PCK._put_grid_force(L, PCK.ORE_RUBY, 17, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.NORDIC_RUG_4[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537   # Herbal poultice bowl
    L[2, 8, 17] = 4541   # Charcoal tea mug
    L[2, 8, 18] = 4557   # Garrison medic teapot
    L[1, 8, 19] = 4077   # Timber stool
    PCK._put_grid_force(L, PCK.SHER_BOOKCASE, 17, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Events & Standard Poké Center Services
    board_rb = (
        'pbMessage(_INTL("THORNWATCH GARRISON INFIRMARY BOARD — Frontier Advisories:"))\n'
        'pbMessage(_INTL("1. THE WYRMSPINE (872): East ridge fights on :DRAGONS_DEN! Dragon & Fire attacks surge; watch for a steaming Turtonator sleeping in the hot-spring cove."))\n'
        'pbMessage(_INTL("2. TRUCE BELL: Watch-Captain Brome stands guard on the upper bastion, and the foundry smith east of the hall is seeking help recasting the bell."))\n'
        'pbMessage(_INTL("3. RAIN-CAMP: Travellers heading back west into The Thornwar Marches (861) report a friendly Goomy lingering by the deserters\' campfire."))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("BORDER WATCH DISPATCH — Road 18 (The Truce Road): Clear passage reported from Gloaming through Thornwatch up to Wyrmrest\'s Last Gate."))\n'
        'pbMessage(_INTL("WEATHER ADVISORY: Volcanic updrafts strengthen along The Wyrmspine (872); keep Ice, Fairy, and Dragon counters sharp!"))\n'
    )
    rest_rb = (
        'if pbConfirmMessage(_INTL("A warm leather garrison divan beside the roaring charcoal-forge hearth. Rest with your Pokémon?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Cedar smoke and hot herbal steam restore your team\'s vigour completely!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T870_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T870_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T870_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Garrison Dispatch Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Garrison Infirmary Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Forge-Hearth Divan W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Forge-Hearth Divan E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        CC._make_npc('Dragon-Rider Info Scout', anc['npc_spots'][0], 'trainer_WYRM_RIDER', 'right', [
            "Dragon-Rider Scout: Climbing The Wyrmspine (872) east of town? Those volcanic roost-poles wake a full :DRAGONS_DEN field!",
            "Dragon-Rider Scout: Look for the steaming hot-spring cove on the lower flank — a huge Turtonator naps right in the vents, and an old dragon mother guards a clutch in the rib-cave nearby.",
        ]),
        CC._make_npc('Elowen Garrison Herbalist', anc['npc_spots'][1], 'NPC 08', 'left', [
            "Garrison Herbalist: This fort used to mend war wounds; now Nurse Joy and I brew Gloamwood chamomile for riders and hikers alike.",
            "Garrison Herbalist: If you haven't climbed to the upper bastion yet, say hullo to Watch-Captain Brome — and peek behind the Truce Bell!",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 871 Thornwatch Pokémon Center')
    CC._check_ruby_syntax(events, '871 Thornwatch PC')

    spec = {
        'id': 871,
        'name': 'Thornwatch Pokémon Center',
        'parent': 870,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [12, 4, -8, 0],   # Warm frontier timber-forge hearthlight!
        'metadata': {
            'ShowArea': False,
            'HealingSpot': HEAL_SPOT_870,
            'MapPosition': POS_870,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'thornwatch_garrison_pc',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 871 Thornwatch Pokémon Center (timber_forge_garrison/21x16)')
    print(f"Map 871 Thornwatch PC (Frontier Timber-Forge Garrison 21x16): PASS "
          f"(BFS={st['bfs_cells']}, c80={st['counters_verified']}, shad={n_shadows}, "
          f"pg={st['passguard_hits']}, ot={st['over_triggers']}, void={st['viewport_void_px']}px)")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '871.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '871_thornwatch_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/gloamwood_frontier.py (Act V Batch 5E): 871 Thornwatch Pokémon Center (21x16 Bespoke Frontier Timber-Forge Garrison).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/871_thornwatch_pc.yaml and data/raw/871.npy')
    return L


def main():
    build_860()
    build_861()
    build_870()
    build_871()


if __name__ == '__main__':
    main()
