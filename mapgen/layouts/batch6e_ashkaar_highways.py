#!/usr/bin/env python3
"""mapgen/layouts/batch6e_ashkaar_highways.py — Act II/III Batch 6E (Part B):
Ashkaar Military Highways, Ore-Rail Pass & Volcanic Coastal Spit
(4 Maps: 652 The Pyre Road, 660 The Ashmarch, 661 The Ironway, 673 The Wyrmtongue).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 652 The Pyre Road (80x56, TS 61 PF Rejuv Forge, Outdoor, :ASHEN_WASTE):
      Ashkaar's monumental oath-pyre military highway climbing from 650 Scaldwater to 243 Cindervault Caldera Gate!
      * EXACT LIVE NORTH LANDING from built `243_caldera_gate.yaml`: `(65, 6, down)` spotless basalt avenue!
        Return North Exit `(63..67, 0)` -> LIVE warp `243 (19, 21, 'up')`!
      * LIVE South-West Exit `(0, 44..48)` <-> `650 Scaldwater (71, 30, 'left')`!
      * 3-Tier sculpted 5-row volcanic basalt embankments (`cvA5_e6`), 16 grand eternal bronze oath-pyres
        (`fw_brazier` & `pf_beacon`), monumental `gt_gate6` Oath-Gate Archway hosting canon Ch8 "Say True"
        scene (`V129 2 -> 3`, bronze-hand plinth, Larch's deadpan hug line!), Recruit Tamm + `Followers/TRAPINCH`,
        Road Stone VII (`pf_roadstone`), secret NW Cold Oath-Pyre (`S779` -> `SPELLTAG` + `FIREGEM`),
        and ALL 4 verified PBS trainers (`Kael`, `Scorch`, `Varro`, `Asha`)!
  - 660 The Ashmarch (120x58, TS 61 PF Rejuv Forge, Outdoor, :ASHEN_WASTE):
      Ashkaar legions' sweeping 120-wide volcanic marching highway west from Cindervault!
      * EXACT LIVE EAST LANDING from built `240_cindervault_forge.yaml` & `243_caldera_gate.yaml`:
        `(118, 36, left)` spotless ash-swept highway! Return East Exit `(119, 34..38)` -> `243 (2, 14, 'right')`!
      * LIVE West Exit `(0, 34..38)` <-> `661 The Ironway (77, 30, 'left')`!
      * LIVE SE Volcano Portal `(92..94, 50)` <-> `664 The Cinderhorn 1F (27, 46, 'up')`!
      * LIVE NE Bleed Trail `(104..107, 4)` <-> `668 Emberfall (2, 28, 'right')`!
      * Guarded North War Fork `(58..63, 0)` -> `662 The Cinderglass Barrens`!
      * Two Ashkaar Mile-Forts (`gt_tower`, `wr_wartent`, Legion Medic free heal), glowing magma chasms spanned
        by iron-grate bridges, secret Sweepers' Under-Road Tunnel (`S787` -> `SAFETYGOGGLES`), `V110`/`V122`
        reactive Ash-Sweepers, `[660]` wild grass, and ALL 3 verified PBS trainers (`Tuff`, `Embry`, `Vesna`)!
  - 661 The Ironway (80x56, TS 60 PF Rejuv Lumen, Outdoor, :MOUNTAIN):
      Elowen/Ashkaar iron ore-rail mountain pass laid by Nadir and paid for by Ashkaar!
      * LIVE East Exit `(79, 28..32)` <-> `660 The Ashmarch (2, 36, 'right')` (`(77, 30)` spotless!)
      * Guarded West Exit `(0, 38..42)` -> `634 Wormwood Lea` (Leach Ford toward Candle Down & Ironreach)!
      * Authentic Nadir ore-rail track network (`cv_rail_*`, `cv_cart`, `cv_points`), two timber ore-viaduct
        bridges over the rushing Leach gorge (`RJ Still water` + animated `RJ Waterfall`!), 5-row quarry-canyon
        cliffs (`qy5_e6`, `rw5_e6`), Central Switching Yard & Miner Shelters (Campfire Healer), secret Runaway
        Ore-Cart Closed Spur (`S788` -> `METALCOAT` + `IRONBALL`), `[661]` wild grass, and ALL 3 verified PBS
        trainers (`Bruna`, `Jory`, `Kerra`)!
  - 673 The Wyrmtongue (76x56, TS 61 PF Rejuv Forge, Outdoor, :VOLCANIC):
      Dramatic forked black-lava coastal spit jutting into the Ember Sea toward built `927 Cinder Cape Warfort`!
      * EXACT LIVE NORTH LANDING from built `927_cinder_cape_warfort.yaml`: `(32, 2, down)` spotless basalt
        causeway! Return North Exit `(30..35, 0)` -> LIVE warp `927 (25, 57, 'up')`!
      * LIVE South-West Exit `(0, 44..48)` <-> `670 Glasswake (73, 28, 'left')` (`(2, 46)` spotless!)
      * Twin basalt lava-prongs forked like a dragon's tongue over dark `RJ Sea deep` Ember Sea & volcanic
        sea-stacks (`pf_seastack`), glowing `PF Magma` fissure channels bridged by iron grates, East Prong
        Warfort Signal Beacon Tower (`gt_tower` + `pf_beacon`), secret West-Fork Sea-Cave Lookout (`S789` ->
        `DRAGONFANG`), and ALL 3 verified PBS trainers (`Marek`, `Ostap`, `Ilka`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6e_ashkaar_highways.py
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
import lumenkit as LK
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import batch6e_ashkaar_waystations as P6E

TID_LUMEN = 60   # 661 The Ironway (Still water, Waterfall, Gravel Spring, DirtDark, Quarry & Rail kits!)
TID_FORGE = 61   # 652 Pyre Road, 660 Ashmarch, 673 Wyrmtongue (PF Magma, PF Cave Pool, RJ Sea deep)

POS_652 = [0, 24, 9]
POS_660 = [0, 23, 7]
POS_661 = [0, 21, 7]
POS_673 = [0, 24, 3]

V_CINDERVAULT_STATE = 110
V_WAR_STATE = 122
V_CH8_STEP = 129

# Local Batch 6E Switches (reserved 777..792 — 100% free repo-wide!)
S_COLD_PYRE_652 = 779      # 652 The Pyre Road: Secret NW Cold Oath-Pyre relit
S_SWEEPER_TUNNEL_660 = 787 # 660 The Ashmarch: Secret Sweepers' Under-Road Tunnel cache claimed
S_RUNAWAY_CART_661 = 788   # 661 The Ironway: Secret Runaway Ore-Cart Closed Spur tested
S_SEACAVE_673 = 789        # 673 The Wyrmtongue: Secret Left-Fork Sea-Cave Lookout visited

# Register 5-Row Quarry Canyon Cliff Kit for 661 The Ironway
if 'qy' in K.KITS:
    DK.extend_cliff_rows('qy', total_rows=5, register_as='qy5_e6')


def _paint_rail_line(m, pts):
    """Paint orthogonal authentic Nadir ore-cart rails (`cv_rail_*`) cleanly on L1 along waypoints."""
    conn = {}
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx = (x1 > x0) - (x1 < x0)
        dy = (y1 > y0) - (y1 < y0)
        assert dx == 0 or dy == 0, f'Rail segment must be orthogonal: {(x0, y0)} -> {(x1, y1)}'
        x, y = x0, y0
        while (x, y) != (x1, y1):
            d = 'R' if dx > 0 else 'L' if dx < 0 else 'D' if dy > 0 else 'U'
            conn.setdefault((x, y), set()).add(d)
            x, y = x + dx, y + dy
            conn.setdefault((x, y), set()).add({'R': 'L', 'L': 'R', 'D': 'U', 'U': 'D'}[d])
    for (x, y), dirs in conn.items():
        if not (0 <= x < m.W and 0 <= y < m.H):
            continue
        if m.cliff[y, x]:
            continue
        if dirs == {'L', 'R'} or dirs == {'L'} or dirs == {'R'}:
            t = P1('cv_rail_h')
        elif dirs == {'U', 'D'} or dirs == {'U'} or dirs == {'D'}:
            t = P1('cv_rail_v')
        elif 'R' in dirs and 'D' in dirs:
            t = P1('cv_rail_se')
        elif 'L' in dirs and 'D' in dirs:
            t = P1('cv_rail_sw')
        elif 'R' in dirs and 'U' in dirs:
            t = P1('cv_rail_ne')
        elif 'L' in dirs and 'U' in dirs:
            t = P1('cv_rail_nw')
        else:
            t = P1('cv_rail_h')
        m.L[1, y, x] = t


# =================================================================================================
# 1. MAP 652 — THE PYRE ROAD (80x56, TS 61 PF Rejuv Forge, Outdoor Oath-Pyre Highway, :ASHEN_WASTE)
#    CRITICAL: `243_caldera_gate.yaml` transfers to `652 (65, 6, down)` -> `(65, 6)` 100% SPOTLESS!
# =================================================================================================
def build_652():
    """The Pyre Road: Ashkaar's oath-pyre military highway climbing from 650 Scaldwater (SW)
    through the monumental Oath-Gate Checkpoint up to 243 Cindervault Caldera Gate (NE, x=65, y=6)!"""
    W, H = 80, 56
    rng = random.Random(65201)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=65201, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Ascending Volcanic Highway (5-Row Basalt Embankments!) ---
    # Tier 1 (`ht=1`, y=36..55): South-West arrival from 650 Scaldwater (`(2, 46)`), lower oath-pyres & switchback!
    # Tier 2 (`ht=2`, y=19..35): Mid Oath-Gate Plateau (`gt_gate6` archway, bronze-hand plinth, legion camp)!
    # Tier 3 (`ht=3`, y=0..15): Upper NE Caldera Gate Approach (`(65, 6)` spotless!) & NW Cold Oath-Pyre Overlook!
    m.ht[:] = 1
    m.ht[0:36, 4:76] = 2
    m.ht[0:16, 4:76] = 3
    # Sculpted curved cliff setbacks & volcanic flanks
    m.ht[0:40, 0:4] = 3
    m.ht[0:56, 76:80] = 3
    m.ht[33:36, 4:10] = 1
    m.ht[13:16, 42:48] = 2
    m.ht[13:16, 70:76] = 2
    # Clear North Caldera Gate Avenue straight off the top edge (`x=61..69, y=0..15` -> `(65, 6)` wide open!)
    m.ht[0:16, 61:70] = 3

    # Grand 5-Row Volcanic Highway Stairs (`ylip = 35` for Tier 2->1, `ylip = 15` for Tier 3->2!)
    m.stairs(18, 35, w=5, n=5)   # SW Ascent Stair (from Scaldwater border up to Mid Oath-Gate Plateau!)
    m.stairs(54, 35, w=5, n=5)   # SE Switchback Training Stair!
    m.stairs(63, 15, w=5, n=5)   # NE Caldera Gate Grand Stair (aligned straight under `(65, 6)`!)
    m.stairs(16, 15, w=4, n=5)   # NW Secret Cold Oath-Pyre Overlook Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Glowing Volcanic Magma Fissure Channels inlaid cleanly on flat tiers (0 phantom cliff bars!)
    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[42:52, 34:44] = True     # Lower Pyre Fissure Gorge (spanned by iron-grate bridge!)
    magma_mask[42:44, 34:36] = False; magma_mask[50:52, 42:44] = False
    magma_mask[24:31, 5:12] = True      # West Mid-Tier Magma Crater
    magma_mask[4:12, 32:44] = True      # Upper Caldera Lava Pit separating NW Cold-Pyre Overlook from NE Highway!
    magma_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='w')
    m.ht[magma_mask] = 0

    # Value-Separated Volcanic Paving: Tier 3 luminous ashlar, Tier 2 steel-slate, Tier 1 dark volcanic ash!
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
                (0 <= x <= 60 and 44 <= y <= 48) or           # SW Scaldwater Road -> SE Switchback!
                (17 <= x <= 23 and 27 <= y <= 48) or          # SW Stair Promenade
                (53 <= x <= 59 and 27 <= y <= 48) or          # SE Stair Promenade
                (17 <= x <= 68 and 27 <= y <= 31) or          # Central Oath-Gate Military Highway!
                (62 <= x <= 68 and 0 <= y <= 31) or           # NE Caldera Gate Processional Avenue (`(65, 6)`)!
                (15 <= x <= 21 and 8 <= y <= 27)              # NW Cold-Pyre Overlook Spur!
            )
            if h == 3:
                m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4] if is_road else t_steel[(x + y) % 4]
            elif h == 2:
                m.L[0, y, x] = t_plate[(x + y) % 4] if is_road else t_steel[(x * 5 + y * 3) % 4]
            else:
                m.L[0, y, x] = t_steel[(x + y * 3) % 4] if is_road else t_ash[(x * 7 + y * 5) % 4]

    # Riveted Iron-Grate Road Bridge spanning the Lower Pyre Magma Fissure (`y=44..48, x=33..44`)!
    br_rects = [
        P6A._paint_bridge_h(m, 33, 44, 45, 48, style='grate'),
    ]

    # --- 2. Monumental Oath-Gate Archway, 16 Eternal Bronze Oath-Pyres & Legion Watchposts ---
    b_rects = []
    # HERO CENTERPIECE: The Ashkaar Oath-Gate (`gt_gate6` 12x8 at x=34..45, y=22..29 -> open arch walk x=37..42, y=29!)
    # Wait: gt_gate6 is a N-S archway (road passes N-S through x=37..42)! Let's place gt_gate6 cleanly on the
    # NE Caldera Gate Grand Avenue (`x=59..70, y=5..12` — wait `(65, 6)` is INSIDE y=5..12, so let's place
    # `gt_gate6` spanning the grand NE Processional Spine at `x=59..70, y=7..14`? Wait: check `gt_gate6` walkable arch!
    # Let's check exact passable rows of `gt_gate6`: in `927`, `gt_gate6` at `(19, 47)` had arch open at `(22..27, 54)` (bottom row only, top rows solid!).
    # So instead of blocking N-S passage through y=7..14, let's place `gt_gate6` as the monumental **Oath-Gate Checkpoint Bastion**
    # directly flanking the road at `(34, 20)` (y=20..27, with open E-W military highway flowing cleanly along y=28..31 right past its front arch & bronze hand plinth!)
    P6A._stamp_into(m, W, H, 'gt_gate6', 34, 20, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 30, 21, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 47, 21, solid=True, top_rows=2, record_bldg=b_rects)
    # Twin Caldera Approach Watchtowers framing the NE Avenue (`x=63..67`, keeping `(65, 6)` 100% open!)
    P6A._stamp_into(m, W, H, 'gt_tower', 58, 3, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 70, 3, solid=True, top_rows=2, record_bldg=b_rects)
    # Legion Guard Post & Bivouac on Mid-West & SE Terraces
    P6A._stamp_into(m, W, H, 'wr_wartent', 23, 21, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wr_tent_r', 64, 42, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sh_campfire', 24, 32, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'wr_rack', 51, 24, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'wr_supply', 68, 43, solid=True, top_rows=1)

    # 16 GRAND ETERNAL BRONZE OATH-PYRES (`fw_brazier` & `pf_beacon` on stone plinths!) lining the entire highway!
    for bx, by in (
        (6, 43), (6, 49), (14, 43), (14, 49),
        (29, 43), (47, 43), (52, 43), (60, 43),
        (33, 26), (46, 26), (22, 26), (52, 26),
        (61, 13), (69, 13), (61, 8), (69, 8),
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    # Towering Eternal Oath-Beacons (`pf_beacon` 2x3 — "as tall as a door"!) + Ashkaar Crimson Standards (`wr_ban_ash`)!
    # REFINE_QUEUE L584: Twin door-tall oath-gate braziers flanking the archway at (36,26) & (43,26)
    # + Stone Plinth with Bronze Hand (`lm_cradle_plate` 1x2 at (40,27), solid base (40,28)) between the two guards (39,28) & (41,28)!
    for px, py in ((10, 41), (48, 41), (59, 24), (20, 10), (36, 26), (43, 26)):
        P6A._stamp_into(m, W, H, 'pf_beacon', px, py, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_cradle_plate', 40, 27, solid=True, top_rows=1)
    for bx, by in ((33, 23), (46, 23), (61, 4), (69, 4), (4, 42), (4, 49)):
        P6A._stamp_into(m, W, H, 'wr_ban_ash', bx, by, solid=True, top_rows=2)
    # Secret NW Cold Oath-Pyre Shrine Plinth (`pf_shrine` at (12, 7)!) + Road Stone VII (`pf_roadstone`) + Signs!
    P6A._stamp_into(m, W, H, 'pf_shrine', 12, 7, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_roadstone', 11, 49, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 7, 47, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 61, 10, solid=True, top_rows=1)
    for rx, ry, stn in (
        (26, 51, 'nt_boulder'), (49, 51, 'nt_boulder'), (71, 31, 'nt_deadtree'),
        (8, 11, 'nt_deadtree'), (25, 8, 'nt_boulder'), (51, 8, 'nt_boulder'),
    ):
        P6A._stamp_into(m, W, H, stn, rx, ry, solid=True, top_rows=1)

    # Volcanic Scrub Wild Tall Grass Clearings (`K.SH_TALL` tag=2)
    for x0, y0, x1, y1 in (
        (10, 50, 22, 53), (47, 49, 58, 53), (64, 48, 72, 52),
        (13, 22, 16, 26), (69, 22, 73, 27), (22, 6, 28, 11),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Ash & Glowing Ember Floor Texture (`rubric: true` L2%)
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if rng.random() < 0.20:
                m.L[1, y, x] = embers[(x * 7 + y * 5) % len(embers)]

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Bridge Shadows ---
    avoid = (
        [(65, 6), (65, 5), (65, 7)] + [(x, 0) for x in range(63, 68)] +
        [(0, y) for y in range(44, 49)] + [(2, y) for y in range(44, 49)] +
        [(x, y) for x in range(18, 23) for y in (34, 35, 40)] +
        [(x, y) for x in range(54, 59) for y in (34, 35, 40)] +
        [(x, y) for x in range(63, 68) for y in (14, 15, 20)] +
        [(x, y) for x in range(16, 20) for y in (14, 15, 20)]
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
    print(f'  [652 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live Transfers (243 & 650), Ch8 Oath-Gate Scene, Recruit Tamm, Cold Pyre & 4 PBS Trainers ---
    E = []
    # LIVE North Exit -> built `243 Cindervault - Caldera Gate (19, 21, 'up')`!
    P6A._warp_strip(
        E, 'North to Cindervault Caldera Gate', [(x, 0) for x in range(63, 68)],
        243, 19, 21, 'up', se='Door exit',
    )
    # LIVE South-West Exit -> `650 Scaldwater (71, 30, 'left')`!
    P6A._warp_strip(
        E, 'West to Scaldwater', [(0, y) for y in range(44, 49)],
        650, 71, 30, 'left', se='Door exit',
    )

    # CANON CH8 OATH-GATE SCENE ("Say True", `story/29_SCRIPT_CH8.md` V129 2 -> 3!)
    oath_rb = (
        f'if $game_variables[{V_CH8_STEP}] >= 3\n'
        '  pbMessage(_INTL("Oath-Guard: Your word was weighed at the bronze hand. Walk straight up the Pyre Road to Cindervault\'s Caldera Gate."))\n'
        'else\n'
        '  pbMessage(_INTL("Oath-Guard: Hand on the bronze. Say true or say nothing."))\n'
        '  ch = pbMessage(_INTL("Oath-Guard: Are you here to do harm in the Dominion?"), [\n'
        '    _INTL("(Hand on the bronze.) No."),\n'
        '    _INTL("(Say nothing.)")\n'
        '  ], 2)\n'
        '  if ch == 0\n'
        '    pbMessage(_INTL("(The bronze is warm. The eternal brazier burns steady. The guard nods.)"))\n'
        '    pbMessage(_INTL("Oath-Guard: True. Walk on."))\n'
        '  else\n'
        '    pbMessage(_INTL("Oath-Guard: Nothing is allowed. Nothing is also noticed. Walk on, and be watched."))\n'
        '    pfm_set(:ashkaar_watched) if defined?(pfm_set)\n'
        '  end\n'
        '  pbMessage(_INTL("Oath-Guard: And you, Elowen woman. Are you here to do harm?"))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,deadpan]Larch: I\'m here to be hugged against my will. Does that count?"))\n'
        '  pbMessage(_INTL("Oath-Guard: ...True. Walk on."))\n'
        f'  $game_variables[{V_CH8_STEP}] = 3\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ashkaar Oath-Gate Guard', 'at': [39, 28],
        'pages': [{'graphic': {'sprite': 'trainer_ASHKAAR_SOLDIER_M', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': oath_rb}]}],
    })
    E.append(P6A._npc('Oath-Gate Guard II', [41, 28], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Oath-Guard: Every legionary lights an oath-pyre along this road before first posting. Not one of them is ever let go out.',
    ]))

    # CANON CH8 COMEDY NPC: Legion Recruit Tamm holding Trapinch (`story/29_SCRIPT_CH8.md`!)
    E.append(P6A._npc('Legion Recruit Tamm', [49, 31], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Legion Recruit: I\'m a dragon-rider. They gave me a Trapinch until I\'m ready.',
        'Legion Recruit: I\'m afraid of heights. They don\'t know. Don\'t tell them.',
        'Legion Recruit: ...I just told you. I can\'t lie. It\'s the law. It\'s awful.',
    ]))
    E.append(P6A._follower('Tamm\'s Trapinch', [50, 31], 'TRAPINCH', 'down',
                           'Trapinch snaps cheerfully from Recruit Tamm\'s arms, entirely unbothered by altitude.'))
    E.append(P6A._npc('Pilgrim Smith', [61, 24], 'NPC 25', 'left', [
        'Pilgrim Smith: Cindervault\'s bells used to ring the hours. Now they ring the heat.',
        'Pilgrim Smith: Three bells, you take your Pokémon off the forges. Four, you take yourself.',
    ]))

    # Legion Post Field Medic (Free Heal!)
    E.append(P6A._medic_npc(
        'Pyre Road Legion Medic', [26, 30], 'NPC 06', 'down',
        'Legion Medic: Long climb up from Scaldwater\'s steam! Warm your feet by the watch-fire while I tend your Pokémon.',
        'Legion Medic: Ready for the Caldera Gate! Mind the oath-braziers on the upper stair.'
    ))

    # CANON ROUTE SECRET: THE COLD OATH-PYRE (`S_COLD_PYRE_652` -> `SPELLTAG` + `FIREGEM`!)
    cold_pyre_rb = (
        f'if $game_switches[{S_COLD_PYRE_652}]\n'
        '  pbMessage(_INTL("The relit oath-pyre burns a clear, steady amber against the dark basalt overlook."))\n'
        'else\n'
        '  pbMessage(_INTL("Unlike every other brazier along the Pyre Road, this lonely stone pyre stands stone-cold and dusted with ash."))\n'
        '  if pbConfirmMessage(_INTL("Strike a spark and relight the cold oath-pyre?"))\n'
        '    pbSEPlay("Anim/Fire2", 85, 100) rescue nil\n'
        '    pfm_flash(255, 215, 120, 14, 180)\n'
        '    pbMessage(_INTL("Golden flame leaps up! For a heartbeat, a translucent figure in old Dominion lacquer salutes silently from the ridge..."))\n'
        '    pbMessage(_INTL("At the base of the warm plinth rest a Spell Tag and a glowing Fire Gem!"))\n'
        '    pbReceiveItem(:SPELLTAG)\n'
        '    pbReceiveItem(:FIREGEM)\n'
        f'    $game_switches[{S_COLD_PYRE_652}] = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Cold Oath-Pyre (Secret)', 'at': [13, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': cold_pyre_rb}]}],
    })

    # ALL 4 VERIFIED PBS TRAINERS FOR MAP 652 (`pbs/trainers.txt: # Map 652 The Pyre Road`)!
    E.append(P6B._trainer_event(
        'Tamer Kael', [22, 46], 'trainer_TAMER', 'down',
        'TAMER', 'Kael',
        'Tamer Kael: Every oath-pyre on this highway stands for a house\'s dead! Let\'s see if your Pokémon carry true fire!',
        'Tamer Kael: Every pyre\'s a house\'s dead. Mine\'ll hear about this.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Burglar Scorch', [46, 46], 'trainer_BURGLAR', 'up',
        'BURGLAR', 'Scorch',
        'Burglar Scorch: Ash hides footprints on the lower switchback, kid — let\'s test what it can\'t hide!',
        'Burglar Scorch: Ash hides footprints. Doesn\'t hide a loss.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Lass Asha', [30, 29], 'trainer_LASS', 'down',
        'LASS', 'Asha',
        'Lass Asha: I walked all the way up from Scaldwater to light a pyre for Gran — care to honor her with a real battle?',
        'Lass Asha: I came to light a pyre for Gran. She\'d have laughed at this.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Cooltrainer Varro', [65, 22], 'trainer_COOLTRAINER_M', 'down',
        'COOLTRAINER_M', 'Varro',
        'Cooltrainer Varro: One more stair to Cindervault\'s Caldera Gate! Prove you\'re tempered for Brann\'s Foundry!',
        'Cooltrainer Varro: The Caldera Gate\'s ahead. Brann\'s no gentler than I was.',
        field='ASHEN_WASTE', sight=4,
    ))

    # Road Stone VII, Signs & Collectibles
    E.append(P6A._sign('Road Stone VII', [11, 50],
                       'ROAD STONE VII — THE SULFUR ROAD. "From Mirefen\'s peat-stilts through Scaldwater\'s steam up the Pyre Road to Cindervault."'))
    E.append(P6A._sign('Pyre Road Border Sign', [7, 48],
                       'THE PYRE ROAD — Ashkaar, the Dragonfire Dominion. ← Scaldwater (650) · ↑ Oath-Gate & Cindervault (243). "At the gate, say true or say nothing."'))
    E.append(P6A._sign('Caldera Gate Approach Sign', [61, 11],
                       'NORTH TO CINDERVAULT — CALDERA GATE (243). Keep hands clear of eternal braziers.'))
    E.append(P6A._item_ball([58, 46], 'CHARCOAL', 'Item 652 Charcoal'))
    E.append(P6A._item_ball([24, 12], 'HEATROCK', 'Item 652 HeatRock'))
    E.append(P6A._hidden_item([71, 28], 'HYPERPOTION', 'Hidden 652 HyperPotion'))

    P6A._seal_cells(Lr, TID_FORGE, [(12, 9), (13, 9), (11, 50), (7, 48), (61, 11)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(2, 46), label='652 The Pyre Road',
        check_rubric=True, outdoor=True,
        must_be_clear=(
            [(0, 46), (2, 46), (65, 6), (65, 0), (39, 29), (40, 29), (37, 31), (13, 10)]
            + [(x, 37) for x in list(range(18, 23)) + list(range(54, 59)) + list(range(77, 80))]
        ),
    )

    spec = {
        'id': 652,
        'name': 'The Pyre Road',
        'parent': 243,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'field': 'ASHEN_WASTE',
        'tone': [18, 2, -14, 8],
        'fog': {'name': 'prismfall_cave', 'opacity': 18, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_652,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(652, Lr, spec, '652_the_pyre_road.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_highways.py (Batch 6E): 652 The Pyre Road (80x56, TS 61, live <-> 243 (65,6) & 650).\n')
    return Lr


# =================================================================================================
# 2. MAP 660 — THE ASHMARCH (120x58, TS 61 PF Rejuv Forge, Outdoor Legion Highway, :ASHEN_WASTE)
#    CRITICAL: `240` & `243` transfer to `660 (118, 36, left)` -> 120x58 keeps `(118, 36)` 100% LIVE!
# =================================================================================================
def build_660():
    """The Ashmarch: Ashkaar legions' sweeping 120-wide volcanic marching highway running west from
    Cindervault (118, 36) to 661 The Ironway (0, 36), with LIVE side branches to 664 The Cinderhorn 1F
    (SE volcano mouth) and 668 Emberfall (NE cold-ember ridge)!"""
    W, H = 120, 58
    rng = random.Random(66001)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=66001, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
        's': ('Sea deep', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Volcanic Legion Highway (5-Row Flanking Basalt Ridges!) ---
    # Tier 1 (`ht=1`, y=24..57): Main E-W Ash-Swept Marching Highway (`y=33..39`), Mile-Forts, SE Volcano Mouth (`664`)!
    # Tier 2 (`ht=2`, y=3..18): Northern Basalt Overlook Ridge, North War Fork (`662`), NE Emberfall Trail (`668`)!
    m.ht[:] = 1
    m.ht[0:19, 4:116] = 2
    m.ht[0:3, 0:57] = 3
    m.ht[0:3, 64:102] = 3
    m.ht[0:3, 110:120] = 3
    # Curved ridge promontories breaking straight horizon
    m.ht[17:19, 4:14] = 1
    m.ht[17:19, 108:116] = 1
    # South Volcanic Escarpment Bluffs framing Cinderhorn Volcano Flank (SE)
    m.ht[46:58, 4:34] = 2
    m.ht[46:58, 102:120] = 2
    # Clear North-Center War Fork (`x=57..64, y=0..18`) & NE Emberfall Bleed Gap (`x=103..109, y=0..18`)!
    m.ht[0:19, 57:64] = 2
    m.ht[0:19, 103:110] = 2

    # 3 Grand 5-Row Basalt Ridge Staircases (`ylip = 18` -> descends to `y=23`!)
    m.stairs(24, 18, w=5, n=5)    # West Ridge Stair
    m.stairs(58, 18, w=5, n=5)    # Center War-Road Fork Stair (-> 662 Cinderglass Barrens!)
    m.stairs(96, 18, w=5, n=5)    # East Ridge Stair (-> 668 Emberfall NE Bleed Gap!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Glowing Magma Chasms inlaid cleanly on flat floor (`ht=1`) spanned by riveted iron-grate road bridges!
    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[29:44, 42:47] = True      # West-Central Lava Fissure Chasm (bridged along y=34..38!)
    magma_mask[29:44, 72:77] = True      # East-Central Lava Fissure Chasm (bridged along y=34..38!)
    magma_mask[44:54, 52:70] = True      # South Magma Caldera Pool
    magma_mask[44:46, 52:55] = False; magma_mask[52:54, 67:70] = False
    magma_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='w')
    m.ht[magma_mask] = 0

    # Value-Separated Ash-Swept Legion Paving Blocks!
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_highway = (
                (0 <= x <= 119 and 34 <= y <= 38) or          # Grand 120-wide E-W Marching Highway (`(118,36)`!)
                (58 <= x <= 63 and 0 <= y <= 38) or           # North War Road Fork -> 662!
                (90 <= x <= 97 and 34 <= y <= 53) or          # SE Volcano Ascent Trail -> 664 Cinderhorn 1F!
                (96 <= x <= 108 and 4 <= y <= 16) or          # NE Emberfall Ridge Trail -> 668!
                (22 <= x <= 30 and 12 <= y <= 38) or          # West Mile-Fort Approach
                (95 <= x <= 101 and 12 <= y <= 38)            # East Mile-Fort Approach
            )
            if h == 2 and y <= 18:
                m.L[0, y, x] = t_plate[(x * 3 + y) % 4] if is_highway else t_steel[(x + y) % 4]
            elif h == 2:
                m.L[0, y, x] = t_ash[(x * 5 + y * 3) % 4]
            else:
                m.L[0, y, x] = t_plate[(x + y) % 4] if is_highway else (t_steel[(x + y) % 4] if (y in (33, 39)) else t_ash[(x * 7 + y * 5) % 4])

    # Riveted Iron-Grate Highway Bridges spanning Both Volcanic Lava Chasms!
    br_rects = [
        P6A._paint_bridge_h(m, 41, 47, 34, 38, style='grate'),  # West Magma Chasm Highway Bridge!
        P6A._paint_bridge_h(m, 71, 77, 34, 38, style='grate'),  # East Magma Chasm Highway Bridge!
    ]

    # --- 2. Two Ashkaar Mile-Forts, SE Volcano Mouth (`664`), Sweepers' Tunnel & Legion Standards ---
    b_rects = []
    # WEST MILE-FORT (x=28..38, y=24..31)
    P6A._stamp_into(m, W, H, 'gt_tower', 36, 25, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wr_wartent', 29, 26, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wr_tent_r', 17, 26, solid=True, top_rows=1, record_bldg=b_rects)
    # EAST MILE-FORT (x=80..92, y=24..31)
    P6A._stamp_into(m, W, H, 'gt_tower', 80, 25, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wr_wartent', 85, 26, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sh_campfire', 82, 31, solid=True, top_rows=1)
    # North War-Road Watchtowers flanking Fork to 662 Cinderglass Barrens
    P6A._stamp_into(m, W, H, 'gt_tower', 53, 5, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 65, 5, solid=True, top_rows=2, record_bldg=b_rects)

    # SE VOLCANO PORTAL TO 664 THE CINDERHORN 1F (`pf_minemouth` 3x3 at (92, 47) -> warp strip (92..94, 50)!)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 92, 47, solid=True, top_rows=1)
    # SECRET SWEEPERS' UNDER-ROAD TUNNEL (`pf_minemouth` at (49, 21) tucked against cliff base!)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 49, 21, solid=True, top_rows=1)

    # Legion Banners, Braziers, Supply Crates, Milestones & Emberfall Frost-Ember Markers!
    for bx, by in (
        (6, 33), (6, 39), (40, 33), (40, 39), (48, 33), (48, 39),
        (70, 33), (70, 39), (78, 33), (78, 39), (112, 33), (112, 39),
        (90, 49), (96, 49), (57, 13), (64, 13), (103, 7), (108, 7),
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for nm, px, py in (
        ('wr_ban_ash', 22, 32), ('wr_ban_ash', 56, 32), ('wr_ban_ash', 92, 32), ('wr_ban_ash', 110, 32),
        ('wr_supply', 33, 31), ('wr_rack', 91, 29), ('pf_roadstone', 105, 39),
        ('pf_signpost', 110, 39), ('pf_signpost', 64, 32), ('pf_signpost', 89, 50), ('pf_signpost', 102, 10),
        ('cr_blue_t', 102, 5), ('cr_purple_t', 109, 5),   # Eerie Cold-Fire Bleed warning crystals near 668 Emberfall!
        ('cr_orange_t', 90, 46), ('cr_red_t', 96, 46),    # Cinderhorn volcano mouth crystals!
        ('nt_deadtree', 12, 26), ('nt_boulder', 38, 46), ('nt_boulder', 78, 48), ('nt_deadtree', 16, 8),
        ('nt_boulder', 39, 9), ('nt_deadtree', 78, 9), ('nt_boulder', 88, 9),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if nm != 'wr_ban_ash' else 2)

    # Soot-Ash Wild Tall Grass Clearings (`K.SH_TALL` tag=2 -> triggers [660] Slugma/Numel/Torkoal/Skarmory/Charcadet!)
    for x0, y0, x1, y1 in (
        (8, 40, 24, 44), (30, 40, 39, 44), (50, 26, 56, 31), (64, 25, 70, 31),
        (78, 40, 88, 45), (102, 40, 114, 44), (10, 8, 20, 14), (32, 7, 46, 13), (72, 7, 86, 13),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Ash-Fall & Glowing Ember Crust Texture (`rubric: true` L2%)
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if rng.random() < 0.19:
                m.L[1, y, x] = embers[(x * 5 + y * 7) % len(embers)]

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Bridge Shadows ---
    avoid = (
        [(118, 36), (119, 36), (0, 36), (2, 36), (93, 50), (93, 52), (105, 4), (105, 6)] +
        [(119, y) for y in range(34, 39)] + [(0, y) for y in range(34, 39)] +
        [(x, 0) for x in range(58, 64)] + [(x, 4) for x in range(104, 108)] +
        [(x, 50) for x in range(92, 95)] +
        [(x, y) for x in range(24, 29) for y in (17, 18, 23)] +
        [(x, y) for x in range(58, 63) for y in (17, 18, 23)] +
        [(x, y) for x in range(96, 101) for y in (17, 18, 23)]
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
    print(f'  [660 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live Warps (243, 661, 664, 668), Guarded 662, Sweepers' Tunnel, 3 PBS Trainers ---
    E = []
    # LIVE East Exit -> built `243 Cindervault - Caldera Gate (2, 14, 'right')`!
    P6A._warp_strip(
        E, 'East to Cindervault Caldera Gate', [(119, y) for y in range(34, 39)],
        243, 2, 14, 'right', se='Door exit',
    )
    # LIVE West Exit -> `661 The Ironway (77, 30, 'left')`!
    P6A._warp_strip(
        E, 'West to The Ironway', [(0, y) for y in range(34, 39)],
        661, 77, 30, 'left', se='Door exit',
    )
    # LIVE SE Volcano Mouth -> `664 The Cinderhorn 1F (27, 46, 'up')`!
    P6A._warp_strip(
        E, 'Enter The Cinderhorn 1F', [(x, 50) for x in (92, 93, 94)],
        664, 27, 46, 'up', se='Door enter',
    )
    # LIVE NE Bleed Ridge Trail -> `668 Emberfall (2, 28, 'right')`!
    P6A._warp_strip(
        E, 'North-East to Emberfall', [(x, 4) for x in range(104, 108)],
        668, 2, 28, 'right', se='Door exit',
    )
    # Guarded North-Center War Fork -> `662 The Cinderglass Barrens`!
    P6A._warp_strip(
        E, 'North to Cinderglass Barrens', [(x, 0) for x in range(58, 64)],
        662, 65, 86, 'up', se='Door exit',
        blocked='Legion Provost: Ashkaar supply wagons are shifting across the Cinderglass Barrens north toward Glasswake. Wait until the convoy clears!'
    )

    # Mile-Fort Field Medic (Free Heal!)
    E.append(P6A._medic_npc(
        'Mile-Fort Field Medic', [86, 32], 'NPC 06', 'down',
        'Legion Medic: Ash gets in every joint along the Ashmarch — especially if you\'re climbing into the Cinderhorn! Let me brush your team off.',
        'Legion Medic: Restored and steady! Keep a water flask handy if you venture south into Mt. Cinder.'
    ))

    # CANON V110 & V122 REACTIVE ASH-SWEEPER & LEGION QUARTERMASTER!
    sweeper_rb = (
        f'if $game_variables[{V_CINDERVAULT_STATE}] == 1\n'
        '  pbMessage(_INTL("Ash-Sweeper: Ever since Brann vented Tap Seven, ash falls ankle-deep every afternoon! We sweep the Ashmarch twice a shift now."))\n'
        'else\n'
        '  pbMessage(_INTL("Ash-Sweeper: The legions\' marching road — ash falls on it every day from the Cinderhorn and gets swept clean every night."))\n'
        'end\n'
        f'if $game_variables[{V_WAR_STATE}] >= 1\n'
        '  pbMessage(_INTL("Ash-Sweeper: Conscript columns are already turning north at the fork toward the Cinderglass Barrens and Glasswake."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Night Ash-Sweeper', 'at': [66, 35],
        'pages': [{'graphic': {'sprite': 'NPC 25', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sweeper_rb}]}],
    })
    E.append(P6A._npc('West Mile-Fort Sentry', [31, 31], 'trainer_ASHKAAR_SOLDIER_M', 'down', [
        'Mile-Fort Sentry: West lies the Ironway — Nadir\'s ore-rail pass down toward the Leach ford. East lies Cindervault\'s Caldera Gate.',
    ]))
    E.append(P6A._npc('Cinderhorn Scout', [96, 51], 'trainer_ASHKAAR_SOLDIER_M', 'left', [
        'Cinderhorn Scout: That lava-tube mouth climbs straight up through the Cinderhorn to the open summit caldera!',
        'Cinderhorn Scout: Mind the magma pressure vents inside — drain too many pools without bleeding the pressure and the whole mountain refills!',
    ]))

    # CANON ROUTE SECRET: THE SWEEPERS' UNDER-ROAD TUNNEL (`S_SWEEPER_TUNNEL_660` -> `SAFETYGOGGLES`!)
    tunnel_rb = (
        f'if $game_switches[{S_SWEEPER_TUNNEL_660}]\n'
        '  pbMessage(_INTL("The low iron crawl-arch opens onto the legion\'s hidden ash-sweepers\' underpass — empty save for broom racks and soot."))\n'
        'else\n'
        '  pbSEPlay("Door slide", 75, 85) rescue nil\n'
        '  pbMessage(_INTL("Tucked beneath the mile-fort embankment is a narrow sweepers\' tunnel the legion uses to march unseen under the Ashmarch!"))\n'
        '  pbMessage(_INTL("Hanging beside a lantern hook inside the arch is a sturdy pair of Safety Goggles!"))\n'
        '  pbReceiveItem(:SAFETYGOGGLES)\n'
        f'  $game_switches[{S_SWEEPER_TUNNEL_660}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sweepers Under-Road Tunnel (Secret)', 'at': [50, 23],
        'pages': [{'trigger': 'action', 'commands': [{'script': tunnel_rb}]}],
    })

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 660 (`pbs/trainers.txt: # Map 660 The Ashmarch`)!
    E.append(P6B._trainer_event(
        'Hiker Tuff', [100, 35], 'trainer_HIKER', 'down',
        'HIKER', 'Tuff',
        'Hiker Tuff: Ash to the ankles and the Cinderhorn smoking overhead! Nothing beats a hike down the Ashmarch — fight me!',
        'Hiker Tuff: Ash to the ankles. Now up to the neck.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Camper Embry', [55, 35], 'trainer_CAMPER', 'down',
        'CAMPER', 'Embry',
        'Camper Embry: Watch your boots in that soot-grass! My Fire-types love training right beside the mile-forts!',
        'Camper Embry: Soot-grass burns if you look at it wrong. I looked wrong.',
        field='ASHEN_WASTE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Bird Keeper Vesna', [18, 35], 'trainer_BIRDKEEPER', 'down',
        'BIRDKEEPER', 'Vesna',
        'Bird Keeper Vesna: My flock rides the hot thermals off the basalt ridges — let\'s see if you can keep pace!',
        'Bird Keeper Vesna: They ride the thermals. I ride the consequences.',
        field='ASHEN_WASTE', sight=4,
    ))

    # Road Stone VIII, Signs & Collectibles
    E.append(P6A._sign('Road Stone VIII', [105, 40],
                       'ROAD STONE VIII — THE IRON ROAD. "West from Cindervault across the Ashmarch and down the Ironway rails toward Ironreach."'))
    E.append(P6A._sign('Ashmarch East Sign', [110, 40],
                       'THE ASHMARCH — Ashkaar Legion Highway. → Cindervault Caldera Gate (243) · ← The Ironway (661) · ↘ The Cinderhorn (664) · ↗ Emberfall (668).'))
    E.append(P6A._sign('War Fork Sign', [64, 33],
                       '↑ NORTH FORK: The Cinderglass Barrens (662) & Glasswake · ← WEST: The Ironway (661) · → EAST: Cindervault (243).'))
    E.append(P6A._sign('Cinderhorn Mouth Sign', [89, 51],
                       'THE CINDERHORN (MT. CINDER) — Active Volcanic Lava Tubes (664–666). Watch the caldera pressure gauge!'))
    E.append(P6A._sign('Emberfall Ridge Sign', [102, 11],
                       '↑ EMBERFALL (668) — Ashkaar Fire-Imprint Bleed Zone. Caution: cold-flame anomalies ahead.'))
    E.append(P6A._item_ball([38, 12], 'FIREGEM', 'Item 660 FireGem'))
    E.append(P6A._item_ball([76, 12], 'ULTRABALL', 'Item 660 UltraBall'))
    E.append(P6A._hidden_item([14, 12], 'MAXPOTION', 'Hidden 660 MaxPotion'))

    P6A._seal_cells(Lr, TID_FORGE, [(50, 23), (105, 40), (110, 40), (64, 33), (89, 51), (102, 11)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(118, 36), label='660 The Ashmarch',
        check_rubric=True, outdoor=True,
        must_be_clear=[(118, 36), (119, 36), (0, 36), (2, 36), (93, 50), (93, 52), (105, 4), (105, 6), (60, 0)],
    )

    spec = {
        'id': 660,
        'name': 'The Ashmarch',
        'parent': 243,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'field': 'ASHEN_WASTE',
        'tone': [16, 2, -12, 8],
        'fog': {'name': 'prismfall_cave', 'opacity': 20, 'blend': 1, 'zoom': 160, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_660,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(660, Lr, spec, '660_the_ashmarch.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_highways.py (Batch 6E): 660 The Ashmarch (120x58, TS 61, live <-> 243 (118,36), 661, 664, 668).\n')
    return Lr


# =================================================================================================
# 3. MAP 661 — THE IRONWAY (80x56, TS 60 PF Rejuv Lumen, Outdoor Ore-Rail Canyon Pass, :MOUNTAIN)
# =================================================================================================
def build_661():
    """The Ironway: Elowen/Ashkaar iron ore-rail mountain pass laid by Nadir and paid for by Ashkaar!
    Features continuous Nadir ore-cart rail tracks, two timber ore-viaduct bridges over the rushing
    Leach gorge (RJ Still water + RJ Waterfall), Central Switching Yard & Miner Shelters carved into
    5-row canyon cliffs, Runaway Ore-Cart Closed Spur secret (`S788`), and 3 verified PBS trainers!"""
    W, H = 80, 56
    rng = random.Random(66101)
    qkit = 'qy5_e6' if 'qy5_e6' in K.KITS else 'rw5_e6'
    kdict = {1: 'rw5_e6', 2: qkit, 3: 'rw5_e6', 'default': qkit}
    m = K.RMap(W, H, TID_LUMEN, seed=66101, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'p': ('Cave Pool', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Ore-Rail Mountain Canyon (5-Row Quarry-Canyon Cliffs!) ---
    m.ht[:] = 1
    # Upper North Quarry & Runaway Spur Shelf (`ht=2`, y=3..17 -> 5-row cliff y=17..21)
    m.ht[3:18, 6:74] = 2
    m.ht[0:3, 0:80] = 3
    m.ht[16:18, 6:12] = 1
    m.ht[16:18, 68:74] = 1
    # South Canyon Rim Bluffs framing the lower Leach ford trail
    m.ht[46:56, 8:32] = 2
    m.ht[45:56, 48:76] = 2

    # 3 Grand 5-Row Canyon Staircases (`ylip = 17`!)
    m.stairs(18, 17, w=4, n=5, c='d')   # West Canyon Overlook Stair
    m.stairs(44, 17, w=5, n=5, c='d')   # Central Switching Yard -> Upper Runaway Spur Stair!
    m.stairs(64, 17, w=4, n=5, c='d')   # East Ore-Head Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Mountain Gorge Leach Stream (`RJ Still water`) fed by Twin Animated `RJ Waterfall` Cascades (`x=28..30` & `x=53..55`)!
    river_mask = np.zeros((H, W), dtype=bool)
    river_mask[22:45, 27:32] = True       # West Mountain Gorge Stream (spanned by Timber Ore-Viaduct 1!)
    river_mask[22:44, 52:57] = True       # East Mountain Gorge Stream (spanned by Timber Ore-Viaduct 2!)
    river_mask[44:56, 33:47] = True       # Lower South Gorge Catch-Basin
    river_mask[44:46, 33:35] = False; river_mask[44:46, 45:47] = False
    river_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, river_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[river_mask] = 0

    # Animated Waterfalls plunging down the 5-row canyon cliffs into BOTH gorge streams!
    P6E._paint_waterfall_strip(m, 28, 30, 17, 21)
    P6E._paint_waterfall_strip(m, 53, 55, 17, 21)

    # Value-Separated Mountain Gravel, Dark Quarry Rock & Rail-Bed Paving
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_track_bed = (
                (0 <= x <= 79 and 28 <= y <= 32) or           # Main Ore-Rail Pass Corridor (`(77,30)` east!)
                (0 <= x <= 26 and 38 <= y <= 42) or           # West Leach Ford Approach (`(0,40)` west!)
                (14 <= x <= 20 and 29 <= y <= 42) or          # West Switchback Connector
                (33 <= x <= 51 and 24 <= y <= 42) or          # Central Switching Yard Apron!
                (16 <= x <= 68 and 10 <= y <= 16)             # Upper Quarry & Runaway Spur Shelf
            )
            if h == 2 and y <= 17:
                m.L[0, y, x] = pave[(x + y) % 2] if (12 <= y <= 15) else grv_t
            else:
                m.L[0, y, x] = pave[(x + y) % 2] if is_track_bed else (drk_t if (x * 3 + y * 5) % 4 == 0 else grv_t)

    # TWO ICONIC TIMBER ORE-VIADUCT BRIDGES spanning the Rushing Canyon Gorge Streams!
    br_rects = [
        P6A._paint_bridge_h(m, 26, 32, 28, 32, style='fw'),   # West Timber Ore-Viaduct Bridge!
        P6A._paint_bridge_h(m, 51, 57, 28, 32, style='fw'),   # East Timber Ore-Viaduct Bridge!
        P6A._paint_bridge_h(m, 26, 32, 39, 42, style='fw'),   # Lower Footbridge toward Leach Ford!
    ]

    # --- 2. Authentic Nadir Ore-Rail Network (`cv_rail_*`), Switching Yard & Miner Shelters ---
    # Mainline Ore-Rail descending from East Ore-Head (78, 29) -> across East Viaduct -> Switching Yard -> West Viaduct -> South Curve to Ford!
    _paint_rail_line(m, [(78, 29), (16, 29), (16, 39), (2, 39)])
    # Switching Yard Loading Siding (`x=36..49, y=36`)
    _paint_rail_line(m, [(36, 29), (36, 36), (48, 36)])
    # Upper North Closed Runaway Ore-Cart Spur (`y=12, x=22..42`)!
    _paint_rail_line(m, [(22, 12), (42, 12)])
    # Rail Buffer Ends & Loaded Ore Carts (`cv_cart`, `cv_points`!)
    m.L[1, 36, 48] = P1('cv_rail_end')
    m.L[1, 12, 22] = P1('cv_rail_end')
    m.L[1, 29, 36] = P1('cv_points')
    for cx_, cy_ in ((43, 36), (62, 29), (25, 12)):
        m.L[1, cy_, cx_] = P1('cv_cart')
        m.taken[cy_, cx_] = True

    b_rects = []
    # Central Switching Yard Miner Shelters & Ore-Head Hoist House!
    P6A._stamp_into(m, W, H, 'cv_little', 37, 22, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wb_hut', 64, 22, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'wb_hut', 9, 23, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'hb_crane', 47, 23, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 60, 7, solid=True, top_rows=1)    # East Upper Mine Adit
    P6A._stamp_into(m, W, H, 'pf_minemouth', 39, 7, solid=True, top_rows=1)    # Runaway Spur Adit
    P6A._stamp_into(m, W, H, 'sh_campfire', 39, 39, solid=True, top_rows=1)    # Miner Rest Campfire (free heal!)
    P6A._stamp_into(m, W, H, 'cv_pump', 34, 38, solid=True, top_rows=1)

    # Truce Posts, Rail Lanterns, Crates, Canyon Boulders & Scorched Borderland Pines!
    for lx, ly in ((6, 37), (6, 42), (24, 27), (34, 27), (50, 27), (59, 27), (73, 27), (73, 33)):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    for nm, px, py in (
        ('fw_ban_e', 4, 37), ('wr_ban_ash', 74, 26), ('wr_ban_ash', 74, 33),
        ('pf_signpost', 71, 33), ('pf_signpost', 8, 43), ('pf_signpost', 43, 14),
        ('cv_lever_l', 34, 12),   # Rusty Brake Lever on the Runaway Ore-Cart Closed Spur!
        ('wr_supply', 61, 35), ('wr_supply', 12, 33),
        ('nt_deadtree', 20, 23), ('nt_deadtree', 59, 36), ('nt_boulder', 70, 38),
        ('nt_deadtree', 12, 8), ('nt_boulder', 54, 10),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if nm != 'wr_ban_ash' else 2)

    # Dense Scorched-Borderland Pine Woods on South Canyon Bluffs
    wood_mask = np.zeros((H, W), dtype=bool)
    wood_mask[47:56, 8:32] = True
    wood_mask[46:56, 48:76] = True
    P6E._fill_borderland_woods(m, W, H, wood_mask, rng)

    # Wild Mountain Pass Tall Grass Clearings (`K.SH_TALL` tag=2 -> triggers [661]!)
    for x0, y0, x1, y1 in (
        (6, 33, 13, 37), (18, 33, 24, 37), (60, 34, 68, 40), (68, 22, 74, 26),
        (10, 10, 16, 15), (49, 10, 58, 15),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Canyon Pebble & Mountain Scrub Floor Detail (`rubric: true` L2%)
    crusts = [P1('nt_rocks_s0'), P1('nt_rocks_s1'), P1('nt_rocks_s2'), P1('gr_tuft0'), P1('gr_tuft1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if rng.random() < 0.14:
                m.L[1, y, x] = crusts[(x * 3 + y * 7) % len(crusts)]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Viaduct Under-Shadows ---
    avoid = (
        [(77, 30), (79, 30), (0, 40), (2, 40)] +
        [(79, y) for y in range(28, 33)] + [(0, y) for y in range(38, 43)] +
        [(x, y) for x in range(18, 22) for y in (16, 17, 22)] +
        [(x, y) for x in range(44, 49) for y in (16, 17, 22)] +
        [(x, y) for x in range(64, 68) for y in (16, 17, 22)]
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
    print(f'  [661 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Live Ashmarch Link, Guarded Leach Ford, Runaway Cart Secret & 3 PBS Trainers ---
    E = []
    # LIVE East Exit <-> `660 The Ashmarch (2, 36, 'right')`!
    P6A._warp_strip(
        E, 'East to The Ashmarch', [(79, y) for y in range(28, 33)],
        660, 2, 36, 'right', se='Door exit',
    )
    # Guarded West Exit -> `634 Wormwood Lea` (Leach Ford toward Candle Down & Ironreach!)
    P6A._warp_strip(
        E, 'West to Leach Ford (Wormwood Lea)', [(0, y) for y in range(38, 43)],
        634, 58, 20, 'left', se='Door exit',
        blocked='Truce Post Warden: The timber ford across the Leach into Wormwood Lea is being re-bolted after high spring runoff. Wait for the engineers to clear the planks!'
    )

    # Miner Campfire Rest Healer (Free Heal!)
    E.append(P6A._medic_npc(
        'Ironway Track-Foreman (Healer)', [41, 38], 'NPC 06', 'down',
        'Track-Foreman: Nadir laid every spike of this rail line, and Ashkaar paid for it in quenched steel! Rest your Pokémon by our yard stove.',
        'Track-Foreman: Good as new iron! Watch the viaduct crosswinds when you cross the gorge.'
    ))

    # CANON ROUTE SECRET: RUNAWAY ORE-CART CLOSED SPUR (`S_RUNAWAY_CART_661` -> `METALCOAT` + `IRONBALL`!)
    spur_rb = (
        f'if $game_switches[{S_RUNAWAY_CART_661}]\n'
        '  pbMessage(_INTL("The rusted spur brake stands open — the old Nadir ore cart rests snug against the west buffer stop."))\n'
        'else\n'
        '  pbMessage(_INTL("A rusted iron brake lever locks an old Nadir ore cart on the closed upper spur."))\n'
        '  if pbConfirmMessage(_INTL("Throw the brake lever and send the runaway cart rattling down the closed spur?"))\n'
        '    pbSEPlay("Switch", 90, 90) rescue nil\n'
        '    pbMessage(_INTL("CLANG-RATTLE-CRASH! The ore cart rockets down the closed rail and smashes a rotted bulkhead at the buffer stop!"))\n'
        '    pbMessage(_INTL("Spilling out of the old Nadir smuggling cache are a gleaming Metal Coat and a heavy Iron Ball!"))\n'
        '    pbReceiveItem(:METALCOAT)\n'
        '    pbReceiveItem(:IRONBALL)\n'
        f'    $game_switches[{S_RUNAWAY_CART_661}] = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Closed Spur Brake Lever (Secret)', 'at': [34, 12],
        'pages': [{'trigger': 'action', 'commands': [{'script': spur_rb}]}],
    })

    # Lore NPCs (Borderland Truce & Ore-Rail History)
    E.append(P6A._npc('Nadir Rail-Spiker', [40, 28], 'NPC 25', 'down', [
        'Rail-Spiker: Three hundred yards of incline from Ashkaar\'s iron seams down to Elowen\'s Leach ford.',
        'Rail-Spiker: When the war drums start in Cindervault, Ashkaar posts checkpoint guards right here by the switching yard.',
    ]))
    E.append(P6A._npc('Truce Post Guard', [8, 39], 'trainer_ASHKAAR_SOLDIER_M', 'right', [
        'Truce Post Guard: Elowen banners west of the stream, Dominion iron east of it. Keep your cargo tally honest!',
    ]))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 661 (`pbs/trainers.txt: # Map 661 The Ironway`)!
    E.append(P6B._trainer_event(
        'Hiker Bruna', [67, 31], 'trainer_HIKER', 'up',
        'HIKER', 'Bruna',
        'Hiker Bruna: Ore goes down on the carts and hikers climb up on foot! Show me your footing on the Ironway!',
        'Hiker Bruna: Ore goes down, miners go up. I\'m going home.',
        field='MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Engineer Jory', [44, 31], 'trainer_ENGINEER', 'up',
        'ENGINEER', 'Jory',
        'Engineer Jory: Just finished oiling the viaduct winding gear — care to test your team\'s torque in the switching yard?',
        'Engineer Jory: Winding gear\'s sound. My nerve, less so.',
        field='MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Crush Girl Kerra', [20, 40], 'trainer_CRUSHGIRL', 'up',
        'CRUSHGIRL', 'Kerra',
        'Crush Girl Kerra: On my way west down the Long Drop to Ironreach\'s Iron Pit! Warm up my fists before I hit the ring!',
        'Crush Girl Kerra: The Pit\'s that way. They hit harder than me. Barely.',
        field='MOUNTAIN', sight=4,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Ironway East Sign', [71, 34],
                       'THE IRONWAY — Elowen / Ashkaar Ore-Rail Pass. → The Ashmarch & Cindervault (660) · ← Leach Ford & Ironreach.'))
    E.append(P6A._sign('Leach Ford Truce Sign', [8, 44],
                       'THE TRUCE POSTS — West to Wormwood Lea & Candle Down (Crown Road). Mind the timber ore-viaducts.'))
    E.append(P6A._sign('Closed Spur Warning', [43, 15],
                       'CLOSED SPUR NO. 4 — "DO NOT RELEASE BRAKE LEVER ON LOADED ORE CARTS." (The paint is twenty years old.)'))
    E.append(P6A._item_ball([12, 13], 'PROTECTIVEPADS', 'Item 661 ProtectivePads'))
    E.append(P6A._item_ball([55, 13], 'HYPERPOTION', 'Item 661 HyperPotion'))
    E.append(P6A._hidden_item([48, 34], 'NUGGET', 'Hidden 661 Nugget'))

    north_cap_661 = [(x, y) for y in range(0, 3) for x in range(W)]
    P6A._seal_cells(Lr, TID_LUMEN, [(34, 12), (71, 34), (8, 44), (43, 15)] + north_cap_661)
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(77, 30), label='661 The Ironway',
        check_rubric=True, outdoor=True,
        must_be_clear=[(77, 30), (79, 30), (0, 40), (2, 40), (35, 13), (45, 30)],
    )

    spec = {
        'id': 661,
        'name': 'The Ironway',
        'parent': 660,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'field': 'MOUNTAIN',
        'tone': [8, 2, -6, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_661,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(661, Lr, spec, '661_the_ironway.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_highways.py (Batch 6E): 661 The Ironway (80x56, TS 60, live <-> 660, Nadir ore-rails).\n')
    return Lr


# =================================================================================================
# 4. MAP 673 — THE WYRMTONGUE (76x56, TS 61 PF Rejuv Forge, Forked Coastal Lava Spit, :VOLCANIC)
#    CRITICAL: `927_cinder_cape_warfort.yaml` transfers to `673 (32, 2, down)` -> `(32, 2)` SPOTLESS!
# =================================================================================================
def build_673():
    """The Wyrmtongue: Dramatic forked black-lava coastal spit jutting into the dark Ember Sea
    toward built `927 Cinder Cape Warfort`!
    Twin basalt lava-prongs forked like a dragon's tongue over crashing volcanic ocean, sea-stacks,
    glowing magma fissures, East Prong Warfort Signal Beacon, secret West-Fork Sea-Cave Lookout,
    LIVE North <-> `927`, LIVE SW <-> `670 Glasswake`, and ALL 3 verified PBS trainers!"""
    W, H = 76, 56
    rng = random.Random(67301)
    kdict = {1: 'cvA5_e6', 2: 'cvA5_e6', 3: 'cvA5_e6', 'default': 'cvA5_e6'}
    m = K.RMap(W, H, TID_FORGE, seed=67301, water='Sea deep', kit=kdict)
    m.auto = {
        'w': ('Sea deep', 'rejuvenation'),
        'm': ('Magma', 'pf'),
        'p': ('Cave Pool', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted Forked Black-Lava Coastal Spit jutting into the Dark Ember Sea! ---
    # ht=0: Dark Ember Sea (`RJ Sea deep`) surrounding the forked spit + boiling central fork cleft (`x=38..47`)!
    # ht=1: Mainland Volcanic Root (SW `x=0..46, y=38..53`), West-Fork Sea-Cave Spit (`x=10..24, y=14..29`),
    #       East-Fork Lava Approach (`x=46..67, y=26..42`), & North Warfort Causeway Landing (`x=26..38, y=0..16`)!
    # ht=2: Elevated Basalt Ridge Spine (`x=20..38, y=18..36`) + East Beacon Prong Summit (`x=50..66, y=10..24`)!
    m.ht[:] = 0
    # SW Mainland Volcanic Root (`670 Glasswake` enters at `(0, 44..48)` -> `(2, 46)` spotless!)
    m.ht[38:54, 0:46] = 1
    m.ht[38:42, 0:8] = 0
    m.ht[51:54, 38:46] = 0

    # WEST / NORTH PRONG — Dragon's Left Tongue carrying the Warfort Causeway up to `(32, 2)` -> `927`!
    m.ht[0:20, 26:39] = 1          # North Causeway Spit -> `927 Cinder Cape Warfort` (`x=30..35, y=0`, `(32, 2)` open!)
    m.ht[18:38, 20:39] = 2         # Elevated Mid-Spit Basalt Spine (`ylip=37` -> 5-row cliff down to mainland!)
    # Wait: if ht[18:38] is 2 and ht[0:20] is 1, then y=19 is on the NORTH edge of ht=2 (m.stairs only descends south!).
    # So make the North Warfort Causeway stay at `ht=2` (`y=0..35`), descending south to `ht=1` mainland at `ylip=35`!
    # That looks EVEN MORE dramatic (a towering 5-row basalt coastal causeway soaring above the crashing Ember Sea straight into Warfort 927)!
    m.ht[0:36, 24:39] = 2
    m.ht[0:3, 24:28] = 0           # sculpt NW sea inlet
    # West-Tip Sea-Cave Fork (`x=8..24, y=16..28` at `ht=2` -> juts west out over the ocean like the left fork!)
    m.ht[16:28, 9:25] = 2
    m.ht[16:19, 9:12] = 0; m.ht[25:28, 9:12] = 0

    # EAST PRONG — Dragon's Right Tongue jutting NE out into the Ember Sea to the Warfort Signal Beacon!
    m.ht[25:43, 47:66] = 1         # East Lava-Prong Lower Approach (linked across cleft by Iron-Grate Sea-Bridge!)
    m.ht[38:43, 62:66] = 0
    m.ht[10:25, 50:66] = 2         # East Signal Beacon Promontory Summit (5-row basalt cliff descending south at `ylip=24`!)
    m.ht[10:13, 50:53] = 0; m.ht[10:13, 63:66] = 0

    # 2 Grand 5-Row Coastal Basalt Stairs (`ylip = 35` & `ylip = 24`!)
    m.stairs(29, 35, w=5, n=5)     # Mainland Root -> North Warfort Causeway Prong Stair!
    m.stairs(55, 24, w=5, n=5)     # East Prong -> Warfort Signal Beacon Summit Stair!

    m.cls[:] = 'w'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Paint Dark Ember Sea (`RJ Sea deep`) across all `ht==0`, then Glowing `PF Magma` Fissures!
    sea_mask = (m.ht == 0)
    P6A._paint_auto_mask(m, sea_mask, 'Sea deep', 'rejuvenation', cls_char='w')

    magma_mask = np.zeros((H, W), dtype=bool)
    magma_mask[12:15, 25:38] = True       # North Causeway Glowing Lava Fissure (flat ht=2 channel, zero cliff clip!)
    magma_mask[42:50, 15:23] = True       # Mainland Lava Crater (re-carve cleanly on ht=1!)
    magma_mask[31:37, 40:46] = True       # Boiling Volcanic Cleft between the Two Prongs!
    magma_mask &= (~m.cliff)
    P6A._paint_auto_mask(m, magma_mask, 'Magma', 'pf', cls_char='m')
    m.ht[magma_mask] = 0

    # Value-Separated Black-Lava Basalt & Forged Causeway Paving!
    t_ash = [P1('A_f%d' % i) for i in range(4)]
    t_steel = [P1('Q_f%d' % i) for i in range(4)]
    t_plate = [P1('T_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            is_causeway = (
                (0 <= x <= 34 and 44 <= y <= 48) or           # SW Mainland Approach from 670 Glasswake!
                (29 <= x <= 35 and 0 <= y <= 48) or           # North Warfort Basalt Causeway (`(32, 2)`!)
                (12 <= x <= 31 and 20 <= y <= 24) or          # West-Fork Sea-Cave Spur!
                (34 <= x <= 60 and 33 <= y <= 38) or          # East-Fork Lava-Cleft Crossing!
                (55 <= x <= 60 and 14 <= y <= 38)             # East Signal Beacon Promontory Path!
            )
            if h == 2:
                m.L[0, y, x] = t_plate[(x * 3 + y * 5) % 4] if is_causeway else t_steel[(x + y) % 4]
            else:
                m.L[0, y, x] = t_steel[(x + y * 3) % 4] if is_causeway else t_ash[(x * 7 + y * 5) % 4]

    # Riveted Iron-Grate Bridges crossing the North Causeway Magma Fissure & the Twin-Prong Volcanic Cleft!
    br_rects = [
        P6A._paint_bridge_v(m, 30, 34, 10, 15, style='grate'),  # North Warfort Lava-Fissure Bridge!
        P6A._paint_bridge_h(m, 37, 48, 34, 37, style='grate'),  # Fork-Cleft Bridge connecting West & East Prongs!
        P6A._paint_bridge_h(m, 14, 24, 45, 48, style='grate'),  # Mainland Lava-Crater Bridge!
    ]

    # --- 2. Warfort Signal Beacon Tower, Sea-Cave Lookout, Volcanic Sea-Stacks & Drilling Banners ---
    b_rects = []
    # EAST PRONG HERO LANDMARK: THE WARFORT SIGNAL BEACON TOWER (`gt_tower` + roaring `pf_beacon`!)
    P6A._stamp_into(m, W, H, 'gt_tower', 56, 12, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'pf_beacon', 61, 14, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_beacon', 52, 14, solid=True, top_rows=2)
    # WEST FORK TIP SECRET SEA-CAVE (`pf_minemouth` at (12, 18) overlooking the western ocean war smoke!)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 12, 18, solid=True, top_rows=1)
    # North Warfort Causeway Twin Sentry Pylons framing arrival `(32, 2)`
    P6A._stamp_into(m, W, H, 'wr_tent_r', 5, 40, solid=True, top_rows=1, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sh_campfire', 27, 41, solid=True, top_rows=1)

    # Volcanic Sea-Stacks rising dramatically out of the Dark Ember Sea around BOTH forked prongs!
    for sx, sy, stn in (
        (6, 7, 'pf_seastack'), (15, 5, 'pf_seastack2'), (43, 6, 'pf_seastack'),
        (41, 16, 'pf_seastack2'), (70, 8, 'pf_seastack'), (69, 25, 'pf_seastack2'),
        (69, 41, 'pf_seastack'), (52, 48, 'pf_seastack2'), (6, 31, 'pf_seastack'), (44, 23, 'pf_seastack2'),
    ):
        P6A._stamp_into(m, W, H, stn, sx, sy, solid=True, top_rows=2)

    # Landing Braziers, Crimson War Standards & Coastal Rocks!
    for bx, by in (
        (28, 4), (36, 4), (28, 17), (36, 17), (28, 33), (35, 33),
        (54, 19), (61, 19), (51, 31), (62, 31), (5, 44), (5, 49),
    ):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for nm, px, py in (
        ('wr_ban_ash', 28, 7), ('wr_ban_ash', 36, 7), ('wr_ban_ash', 54, 15), ('wr_ban_ash', 62, 15),
        ('pf_signpost', 8, 48), ('pf_signpost', 36, 26), ('pf_signpost', 52, 37),
        ('cr_orange_t', 16, 20), ('cr_red_t', 63, 21), ('nt_boulder', 25, 29), ('nt_boulder', 62, 35),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=1 if nm != 'wr_ban_ash' else 2)

    # Coastal Volcanic Wild Grass Clearings (`K.SH_TALL` tag=2)
    for x0, y0, x1, y1 in (
        (6, 49, 14, 52), (25, 49, 36, 52), (49, 30, 56, 33), (58, 38, 63, 41), (18, 24, 24, 27),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Glowing Ember Crust Texture (`rubric: true` L2%)
    embers = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if rng.random() < 0.21:
                m.L[1, y, x] = embers[(x * 7 + y * 5) % len(embers)]

    Lr = RC.resolve(m.L, TID_FORGE)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Cast Shadows, Cliff-Foot AO & Bridge Shadows ---
    avoid = (
        [(32, 2), (32, 1), (32, 3)] + [(x, 0) for x in range(30, 36)] +
        [(0, y) for y in range(44, 49)] + [(2, y) for y in range(44, 49)] +
        [(x, y) for x in range(29, 34) for y in (34, 35, 40)] +
        [(x, y) for x in range(55, 60) for y in (23, 24, 29)]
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
    print(f'  [673 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: LIVE Warfort 927 & Glasswake 670, Sea-Cave Lookout Secret & ALL 3 PBS Trainers ---
    E = []
    # LIVE North Exit <-> built `927 Cinder Cape Warfort (25, 57, 'up')`!
    P6A._warp_strip(
        E, 'North to Cinder Cape Warfort', [(x, 0) for x in range(30, 36)],
        927, 25, 57, 'up', se='Door exit',
    )
    # LIVE South-West Exit <-> `670 Glasswake (73, 28, 'left')`!
    P6A._warp_strip(
        E, 'West to Glasswake', [(0, y) for y in range(44, 49)],
        670, 73, 28, 'left', se='Door exit',
    )

    # CANON ROUTE SECRET: LEFT-FORK SEA-CAVE LOOKOUT (`S_SEACAVE_673` -> `DRAGONFANG`!)
    seacave_rb = (
        'pbSEPlay("Anim/Wind1", 60, 95) rescue nil\n'
        'pbMessage(_INTL("From the mouth of the basalt sea cave on the Wyrmtongue\'s left tip, you peer far west along the dark volcanic coastline..."))\n'
        'pbMessage(_INTL("Across the haze over Ossaria\'s bone sands, thin grey plumes rise where Ashkaar and Isenmar watch each other across the Steamline."))\n'
        f'if !$game_switches[{S_SEACAVE_673}]\n'
        '  pbMessage(_INTL("Wedged in a cooled lava shelf inside the sea cave gleams a shed Dragon Fang!"))\n'
        '  pbReceiveItem(:DRAGONFANG)\n'
        f'  $game_switches[{S_SEACAVE_673}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Wyrmtongue Sea-Cave Lookout (Secret)', 'at': [13, 20],
        'pages': [{'trigger': 'action', 'commands': [{'script': seacave_rb}]}],
    })

    # Coastal Supply Medic (Free Heal!) & Perched Beacon Salamence!
    E.append(P6A._medic_npc(
        'Cape Causeway Medic', [25, 42], 'NPC 06', 'right',
        'Causeway Medic: Salt spray and magma heat wear a team down twice as fast out on the Wyrmtongue! Let me patch your Pokémon up.',
        'Causeway Medic: Ready for the Warfort! Take the north grate bridge straight up to Cinder Cape.'
    ))
    E.append(P6A._follower('Beacon Salamence', [57, 19], 'SALAMENCE', 'left',
                           'Salamence spreads its crimson wings beside the Signal Beacon Tower, riding the hot sea-breeze!'))
    E.append(P6A._npc('Beacon Keeper', [59, 20], 'trainer_ASHKAAR_SOLDIER_F', 'down', [
        'Beacon Keeper: This fire guides Cinder Cape Warfort\'s dragon-flights home through fog and ash! Never let it blink.',
    ]))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 673 (`pbs/trainers.txt: # Map 673 The Wyrmtongue`)!
    E.append(P6B._trainer_event(
        'Sailor Marek', [34, 28], 'trainer_SAILOR', 'left',
        'SAILOR', 'Marek',
        'Sailor Marek: The Warfort\'s beacon shines all the way across the Ember Sea! Test your sea legs on black basalt!',
        'Sailor Marek: Beacon\'s lit for the Warfort, not for me.',
        field='VOLCANIC', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Fisherman Ostap', [52, 35], 'trainer_FISHERMAN', 'right',
        'FISHERMAN', 'Ostap',
        'Fisherman Ostap: Cast a line off the volcanic spit and the sea boils right beneath your float! Fancy a coastal duel?',
        'Fisherman Ostap: The sea\'s warm off the spit. The fish come pre-cooked.',
        field='VOLCANIC', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Cooltrainer Ilka', [31, 20], 'trainer_COOLTRAINER_F', 'down',
        'COOLTRAINER_F', 'Ilka',
        'Cooltrainer Ilka: The Ashkaar legions drill along these forked lava prongs at dawn — show me if you can hold the causeway!',
        'Cooltrainer Ilka: The legions drill here at dawn. I thought I was ready for them.',
        field='VOLCANIC', sight=4,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('Wyrmtongue Root Sign', [8, 49],
                       'THE WYRMTONGUE — Forked Black-Lava Spit of Ashkaar. ← Glasswake (670) · ↑ Cinder Cape Warfort (927) · → Warfort Signal Beacon.'))
    E.append(P6A._sign('Fork Junction Sign', [36, 27],
                       'WYRMTONGUE FORK — ↑ North Prong: Cinder Cape Warfort (927) · ← Left Tip: Sea-Cave Lookout · → East Prong: Signal Beacon.'))
    E.append(P6A._sign('Beacon Prong Sign', [52, 38],
                       'EAST PRONG — WARFORT SIGNAL BEACON. Mind the molten fork cleft and sea-stack updrafts.'))
    E.append(P6A._item_ball([60, 17], 'HEATROCK', 'Item 673 HeatRock'))
    E.append(P6A._item_ball([10, 22], 'ULTRABALL', 'Item 673 UltraBall'))
    E.append(P6A._hidden_item([56, 39], 'STARPIECE', 'Hidden 673 StarPiece'))

    P6A._seal_cells(Lr, TID_FORGE, [(13, 20), (8, 49), (36, 27), (52, 38)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(2, 46), label='673 The Wyrmtongue',
        check_rubric=True, outdoor=True,
        must_be_clear=[(0, 46), (2, 46), (32, 2), (32, 0), (57, 21), (13, 21)],
    )

    spec = {
        'id': 673,
        'name': 'The Wyrmtongue',
        'parent': 670,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'field': 'VOLCANIC',
        'tone': [16, 0, -14, 8],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_673,
            'BattleBack': 'volcano',
        },
        'biome': 'volcanic',
        'rubric': True,
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(673, Lr, spec, '673_the_wyrmtongue.yaml',
                    '# GENERATED by mapgen/layouts/batch6e_ashkaar_highways.py (Batch 6E): 673 The Wyrmtongue (76x56, TS 61, live <-> 927 (32,2) & 670).\n')
    return Lr


def build_all():
    print('=== Building Batch 6E Part B: Ashkaar Highways & Coastal Spit (652, 660, 661, 673) ===')
    out = {}
    out[652] = build_652()
    out[660] = build_660()
    out[661] = build_661()
    out[673] = build_673()
    print('=== Part B COMPLETE (4/4 Ashkaar Highway maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
