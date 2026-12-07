#!/usr/bin/env python3
"""mapgen/layouts/batch6j_zenith_verdigris.py — Act III Batch 6J (Part A):
Zenith Conductors, The Wired Wood, Mirror Mere, Verdigris & Verdigris Pokémon Center
(5 Grand v2 Maps: 740 Conductors' Causeway, 741 The Wired Wood, 742 Mirror Mere,
 750 Verdigris, 751 Verdigris Pokémon Center).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 740 Conductors' Causeway (72x84, TS 60 PF Rejuv Lumen, Elevated Brass & Rail Conductor Viaduct, :STORMFRONT):
      * EXACT INBOUND LANDING from built `324_skyreach_skybridge_ward.yaml`: `(2, 65, right)` spotless!
      * LIVE West Viaduct Gate `(0, 63..67)` -> `324 Skyreach - Skybridge Ward (46, 15, left)`!
      * LIVE North Descent `(34..38, 0)` <-> `741 The Wired Wood (38, 80, up)`!
      * LIVE East Spire Side-Pier `(71, 28..32)` -> `744 Stormwatch Spire 1F (10, 23, up)`!
      * Towering 5–6 row Zenith sky-rock viaduct piers (`lmw5_j6`, `lmw6_j6`) over Stormfront sky-chasm
        (`lm_deep0..5`), suspended iron-grate walkways with parallel conductor cables casting `depthkit`
        shadows, hovering airships, Ch12 Cliffhanger Lagging-Reflection Puddle (`S870`), Canon Secret
        Grounded-Conductor Sanctuary (`S869`, `Followers/AMPHAROS`), wild Stormfront grass pockets, and
        ALL 4 verified PBS trainers (`Coyle`, `Ferro`, `Zia`, `Emeric`)!
  - 741 The Wired Wood (80x84, TS 53 PF Rejuv Wild, Electrified Copper-Trellis Woodland, :SILKWOOD):
      * LIVE South Causeway Foot `(36..40, 83)` <-> `740 Conductors' Causeway (36, 2, down)`!
      * LIVE West Borderland Gate `(0, 16..20)` <-> `750 Verdigris (69, 28, left)`!
      * 5-row mossy borderland cliffs (`sh5_j6`, `rw5_j6`), 3–4 row deep overlapping oak/teal canopy walls
        (ZERO `nt_stump_big`!), vine-wrapped Zenith copper-trellis pylons & overhead cables weaving through
        Elowen's forest, woodland brook with timber bridges & `depthkit` shadows, Canon Secret Clockwork
        Greenhouse-Factory (`S871`, buzzing `Followers/KLANG` & `VESPIQUEN`), wild Silkwood grass clearings,
        and ALL 3 verified PBS trainers (`Ivy`, `Jasper`, `Hattie`)!
  - 742 Mirror Mere (62x56, TS 53 PF Rejuv Wild, Frozen-in-Summer Reflective Prism-Lake, :MINDSCAPE):
      * EXACT INBOUND LANDINGS from ALL THREE built neighbors:
          - `743 Antumbra Threshold` -> `(34, 4, down)` spotless!
          - `753 Glassmere`          -> `(58, 22, left)` spotless!
          - `752 Looking-Glass Wood` -> `(58, 30, left)` spotless!
      * LIVE North Gate `(32..36, 0)` -> `743 (38, 53, up)`!
      * LIVE East-North Trail `(61, 20..24)` -> `753 (2, 28, right)`!
      * LIVE East-South Trail `(61, 28..32)` -> `752 (2, 28, right)`!
      * 5-row twilight amphitheatre cliffs cradling the iconic **Frozen Mirror Mere** (walkable mirror-ice
        sheet `fw_ice0..3` surrounded by glassy `Still water` surf coves, 0 walkable water!), timber
        reflection piers, crystal prisms, Archseer Imre Dask (`DASK`), **Canon Eevee Octave 7/8 Lento**
        (`pf_trial_talk(:OCTAVE_LENTO)` + `Followers/GLACEON` + upside-down reflection under the ice!),
        **ALL 3 Canon `MERE_CRACK` events**, **Canon Postgame `PG_LAKE_UXIE` Ripple (Knowledge)**, and
        ALL 3 verified PBS trainers (`Lowell`, `Ondine`, `Odilon`)!
  - 750 Verdigris (72x58, TS 55 PF Rejuv City, Oxidized Copper & Brass Market/Workshop Town, :SILKWOOD):
      * EXACT INBOUND LANDING from built `602_candle_down.yaml`: `(2, 28, right)` spotless!
      * LIVE West Crown Road Gate `(0, 26..30)` -> `602 Candle Down (107, 24, left)`!
      * LIVE East Wired Wood Gate `(71, 26..30)` <-> `741 The Wired Wood (3, 18, right)`!
      * LIVE `T750_PC` door on `cv_pc` at `(26, 16)` <-> `751 Verdigris PC` (`HealingSpot: [750, 26, 17]`)!
      * 3-tier terraced copper-green rain town with 5-row retaining cliffs, patina canal spanned by 3 arched
        bridges casting `depthkit` shadows, staggered 1:2:3 skyline (`gl_hall`, `cv_pc`, `sp_inn`, `sp_pots`,
        `sp_cloth`, `sp_cafe`, `wh_a`, `wh_d`), Verdigris Patina-Bell Artisan Quest (`S872`), live Poké Mart,
        `Followers/BRONZONG` & `FLOETTE`, and 0 walkable water!
  - 751 Verdigris Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Oxidized Copper & Warm Brass Theme, **0px void**!):
      * 3-tile vaulted back wall, lancet/glass windows, golden tapestries, value-separated warm oak parquet
        West Rain-Kettle Hearth Lounge + cool oxidized-verdigris `SAGE_MARBLE` / `ALPINE_SLATE` East Patina
        Assay Workshop + travertine Healing Dais, 7-wide unobstructed `wood` Healing Sanctuary, automatic TS 34
        cast shadows, **0px black void** at arrival `(10, 10)`!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6j_zenith_verdigris.py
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
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _verify_no_walkable_water,
)
from batch6i_isenmar_bride_whalebone import (
    _trainer_ev, _assert_no_stump_big, _restore_brazier_flames,
)

TID_WILD = 53    # 741 The Wired Wood, 742 Mirror Mere
TID_CITY = 55    # 750 Verdigris
TID_LUMEN = 60   # 740 Conductors' Causeway
TID_INT = 34     # 751 Verdigris Pokémon Center

POS_740 = [0, 18, 13]
POS_741 = [0, 18, 12]
POS_742 = [0, 10, 6]
POS_750 = [0, 17, 11]
VERDIGRIS_HEAL_SPOT = [750, 26, 17]   # Dry passable terrace tile directly south of cv_pc door (26, 16)!

# Local Batch 6J Part A Switches (strictly >= S869 — verified 0 collisions repo-wide!)
S_GROUNDED_COND_740 = 869    # 740 Conductors' Causeway: Secret Grounded Conductor quiet cache
S_PUDDLE_REFLECT_740 = 870   # 740 Conductors' Causeway: Ch12 Cliffhanger lagging puddle reflection seen
S_GREENHOUSE_BEE_741 = 871   # 741 The Wired Wood: Secret Clockwork Greenhouse-Factory cache
S_VERDIGRIS_BELL_750 = 872   # 750 Verdigris: Oxidized Patina-Bell Artisan keepsake quest

# Register Prismfall v2 4-, 5-, and 6-row tall cliff kits for Batch 6J
if 'lmw5_j6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_j6')
if 'lmw6_j6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_j6')
if 'sh5_j6' not in K.KITS and 'sh' in K.KITS:
    DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_j6')
if 'rw5_j6' not in K.KITS and 'rw' in K.KITS:
    _rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_j6')
    _rw5['vines'] = None


# =================================================================================================
# 1. MAP 740 — CONDUCTORS' CAUSEWAY (72x84, TS 60 PF Rejuv Lumen, Elevated Conductor Viaduct, :STORMFRONT)
#    EXACT INBOUND WARP: 324 Skyreach Skybridge Ward (47, 14..16) -> 740 (2, 65, right)
#    LIVE OUTBOUND WARPS:
#      - West Viaduct Gate    (0, 63..67)  -> 324 Skyreach - Skybridge Ward (46, 15, left)
#      - North Descent        (34..38, 0)  <-> 741 The Wired Wood (38, 80, up)
#      - East Spire Side-Pier (71, 28..32) -> 744 Stormwatch Spire 1F (10, 23, up)
# =================================================================================================
def build_740():
    """Conductors' Causeway: 72x84 elevated Zenith rail & lightning-rod conductor viaduct!
    EXACT inbound parity with 324 Skybridge Ward -> `(2, 65, right)` spotless! Sculpted with 5–6 row
    Zenith sky-rock viaduct piers (`lmw5_j6`, `lmw6_j6`) over open Stormfront sky-chasm (`lm_deep0..5`),
    sweeping iron-grate bridges with parallel overhead conductor cables, towering lightning-rod pylons
    (`lm_mast`, `lm_pylon`, `lm_arclamp`), hovering airships, Ch12 Cliffhanger Lagging-Reflection Puddle
    (`S870`), Canon Secret Grounded-Conductor Sanctuary (`S869`, `Followers/AMPHAROS`), wild Stormfront
    grass pockets (`[740]`), and ALL 4 verified PBS trainers (`Coyle`, `Ferro`, `Zia`, `Emeric`)!"""
    W, H = 72, 84
    rng = random.Random(74001)
    kdict = {1: 'lmw5_j6', 2: 'lmw5_j6', 3: 'lmw6_j6', 'default': 'lmw5_j6'}
    m = K.RMap(W, H, TID_LUMEN, seed=74001, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Multi-Tier Elevated Sky-Viaduct Piers & Conductor Islands over Stormfront Sky-Chasm! ---
    m.ht[:] = 0
    # Tier 2 West Skybridge Arrival Pier (`x=0..25, y=55..76` — encloses EXACT `324` arrival `(2, 65)`!)
    m.ht[55:77, 0:26] = 2
    m.ht[55:58, 22:26] = 0; m.ht[74:77, 22:26] = 0

    # Tier 1 SW Secret Grounded-Conductor Quiet Sanctuary (`x=36..58, y=59..77`, reached across South Grate Bridge!)
    m.ht[59:78, 36:59] = 1
    m.ht[59:62, 55:59] = 0; m.ht[75:78, 55:59] = 0

    # Tier 2 Central Conductor Concourse (`x=14..52, y=26..48` — Twin Parallel Conductor Rails & Puddle Plaza!)
    m.ht[26:49, 14:53] = 2
    m.ht[26:29, 14:18] = 0; m.ht[46:49, 14:18] = 0
    m.ht[26:29, 49:53] = 0; m.ht[46:49, 49:53] = 0

    # Tier 2 East Stormwatch Spire Spur Pier (`x=58..72, y=22..40` — LIVE Exit `(71, 28..32)` -> `744`!)
    m.ht[22:41, 58:72] = 2
    m.ht[22:25, 58:61] = 0; m.ht[38:41, 58:61] = 0

    # Tier 3 North High-Voltage Ridge & Wired Wood Descent Approach (`x=22..50, y=0..18` — LIVE Exit `(34..38, 0)` -> `741`!)
    m.ht[0:19, 22:51] = 3
    m.ht[0:3, 22:25] = 0; m.ht[0:3, 48:51] = 0
    m.ht[16:19, 22:25] = 0; m.ht[16:19, 48:51] = 0

    # Connect North High-Voltage Ridge (`ht=3`, ylip=18) cleanly down a 6-row Grand Sky-Stair onto a mid-pier landing (`ht=2`, y=19..26)!
    m.ht[19:27, 27:45] = 2
    m.stairs(34, 18, w=5, n=6)   # 6-row Grand Viaduct Stair (`ht=3 -> ht=2`, ylip=18 -> lands y=24!)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Sky-Viaduct Masonry over Stormfront Chasm (`lm_deep0..5`)!
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_iron = [P1('T_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    t_grass = K.SH_GRASS
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deeps[(x * 5 + y * 3) % 6]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 1:
                # Quiet Grounded-Conductor Sanctuary: lush serene green meadow soil amidst the storm!
                m.L[0, y, x] = t_grass[y % 2][x % 2] if (40 <= x <= 55 and 62 <= y <= 74) else t_shale[(x * 3 + y * 5) % 4]
                m.L[1, y, x] = 0
            elif h == 2:
                on_walk = (
                    (0 <= x <= 25 and 62 <= y <= 68) or
                    (17 <= x <= 22 and 44 <= y <= 68) or
                    (18 <= x <= 52 and 34 <= y <= 40) or
                    (33 <= x <= 39 and 22 <= y <= 40) or
                    (58 <= x <= 71 and 28 <= y <= 34)
                )
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if on_walk else t_iron[(x * 5 + y * 3) % 4]
                m.L[1, y, x] = 0
            else:
                on_n = (33 <= x <= 39 and 0 <= y <= 18) or (27 <= x <= 45 and 8 <= y <= 13)
                m.L[0, y, x] = t_plaza[(x + y) % 2] if on_n else t_pave[(x * 3 + y * 5) % 8]
                m.L[1, y, x] = 0

    # --- 2. SWEEPING SUSPENDED IRON-GRATE VIADUCT BRIDGES & PARALLEL CONDUCTOR CABLES! ---
    bridges = [
        # West Skybridge Arrival Pier -> Central Conductor Concourse (`x=18..22, y=47..56`)
        P6A._paint_bridge_v(m, 18, 22, 47, 56, style='grate'),
        # West Arrival Pier -> SE Secret Grounded-Conductor Island (`x=24..37, y=64..67`)
        P6A._paint_bridge_h(m, 24, 37, 64, 67, style='grate'),
        # Central Conductor Concourse -> East Stormwatch Spire Spur (`x=51..59, y=30..34`)
        P6A._paint_bridge_h(m, 51, 59, 30, 34, style='grate'),
    ]

    # Parallel Heavy Overhead Conductor Cables spanning the sky-chasms (`lm_cable_h` & `lm_cable_v`)!
    cab_h = P1('lm_cable_h')
    cab_v = P1('lm_cable_v')
    for cy in (62, 69):
        for cx_ in range(26, 36):
            m.L[1, cy, cx_] = cab_h
    for cy in (28, 36):
        for cx_ in range(53, 58):
            m.L[1, cy, cx_] = cab_h
    for cx_ in (16, 24):
        for cy in range(49, 55):
            m.L[1, cy, cx_] = cab_v

    # --- 3. Wild Stormfront Sky-Turf Grass Pockets (`K.SH_TALL` triggering `[740]` Land encounters!) ---
    grass_rects = [
        (5, 57, 13, 61), (6, 70, 15, 74),
        (24, 29, 31, 33), (41, 29, 48, 33), (24, 42, 34, 46),
        (25, 3, 31, 8), (41, 3, 47, 8),
        (42, 63, 47, 72),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)

    # --- 4. Hero Setpieces: Twin Rows of Lightning Conductors, Hovering Airships & Rain-Puddle! ---
    bldgs = []
    # Rhythmic rows of monumental Zenith lightning-rod conductors (`lm_mast` & `lm_pylon`) flanking the causeway!
    for mx, my in ((14, 57), (22, 57), (16, 39), (30, 26), (42, 26), (48, 39), (62, 23), (30, 11), (42, 11)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3, record_bldg=bldgs)
    for px, py in ((4, 56), (4, 70), (26, 40), (46, 27), (66, 35), (26, 13), (46, 13), (50, 62)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=bldgs)

    # Hovering Zenith patrol & cargo airships in the open sky-chasm (`ht == 0`)!
    for ax, ay in ((3, 36), (60, 10), (62, 52), (4, 14), (27, 76)):
        P6A._stamp_into(m, W, H, 'lm_airship', ax, ay, solid=True, top_rows=1)

    # Central Causeway Reflective Rain-Puddle (Canon Ch12 Cliffhanger at `(36, 37)`) + flanking rain puddles along the causeway!
    puddle_mask = np.zeros((H, W), dtype=bool)
    puddle_mask[35:38, 35:38] = True
    puddle_mask[66:68, 13:15] = True
    puddle_mask[35:37, 27:29] = True
    puddle_mask[35:37, 42:44] = True
    puddle_mask[17:19, 39:41] = True
    P6A._paint_auto_mask(m, puddle_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[puddle_mask] = 0

    brazier_coords = [(10, 62), (10, 69), (33, 25), (39, 25), (33, 4), (39, 4), (66, 27)]
    for nm, px, py in (
        ('lm_arclamp', 16, 61), ('lm_arclamp', 23, 61),
        ('lm_arclamp', 23, 34), ('lm_arclamp', 44, 34),
        ('lm_arclamp', 32, 14), ('lm_arclamp', 40, 14),
        ('lm_arclamp', 61, 27), ('lm_arclamp', 61, 34),
        ('lm_banner', 33, 1), ('lm_banner', 39, 1),
        ('lm_monitors', 39, 42),
        ('hb_crates4', 10, 72), ('hb_boxes', 62, 36),
        ('pf_shrine', 51, 66),          # Grounded-Conductor Quiet Sanctuary Shrine (base 51,68!)
        ('tr_oak', 53, 62), ('tr_oak2', 41, 71),
        ('pf_signpost', 8, 63),         # West Skyreach Arrival Sign (base 8,64!)
        ('pf_signpost', 32, 39),        # Central Causeway Sign (base 32,40!)
        ('pf_signpost', 64, 28),        # East Stormwatch Spire Sign (base 64,29!)
        ('pf_signpost', 32, 3),         # North Wired Wood Sign (base 32,4!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (2, 65), (0, 65), (36, 0), (36, 2), (71, 30), (69, 30),
        (20, 56), (20, 47), (25, 65), (37, 65), (51, 32), (59, 32),
        (36, 24), (36, 17), (36, 38), (51, 69),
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
    print(f'  [740 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact 324/741/744 Warps, Ch12 Cliffhanger Puddle, Grounded Secret & ALL 4 PBS Trainers! ---
    E = []
    # Exact Bidirectional West Viaduct Gate -> 324 Skyreach Skybridge Ward (46, 15, left)!
    P6A._warp_strip(E, 'West Viaduct Gate to Skybridge Ward', [(0, y) for y in range(63, 68)], 324, 46, 15, 'left', se='Door exit')
    # Live North Descent -> 741 The Wired Wood (38, 80, up)!
    P6A._warp_strip(E, 'North Causeway Descent to The Wired Wood', [(x, 0) for x in range(34, 39)], 741, 38, 80, 'up', se='Door exit')
    # Live East Side-Pier -> 744 Stormwatch Spire 1F (10, 23, up)!
    P6A._warp_strip(E, 'East Pier to Stormwatch Spire', [(71, y) for y in range(28, 33)], 744, 10, 23, 'up', se='Door enter')

    # CANON CH12 CLIFFHANGER (`WALKTHROUGH.md` L2081): Lagging Reflection in the Rain-Puddle (`S870`)!
    puddle_rb = (
        'pbMessage(_INTL("Rainwater has pooled cleanly between the brass rail plates. You glance down at your reflection."))\n'
        'pbWait(0.5)\n'
        'pbMessage(_INTL("You step back — and half a second later, your reflection steps back too."))\n'
        f'if !$game_switches[{S_PUDDLE_REFLECT_740}]\n'
        '  pbMessage(_INTL("The glass road north toward Antumbra is already leaking through the rain..."))\n'
        f'  $game_switches[{S_PUDDLE_REFLECT_740}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Lagging-Reflection Rain-Puddle', 'at': [36, 38],
              'pages': [{'trigger': 'action', 'commands': [{'script': puddle_rb}]}]})

    # CANON SECRET (`ROUTES.yaml`, `S869`): "One conductor is grounded, and something lives in the quiet."
    grounded_rb = (
        f'if $game_switches[{S_GROUNDED_COND_740}]\n'
        '  pbMessage(_INTL("THE GROUNDED CONDUCTOR — Every other pylon along the Causeway hums like a wasp nest. Beneath this dead copper spire, grass grows and the air is completely still."))\n'
        'else\n'
        '  pbMessage(_INTL("Unlike every humming pylon on the Causeway, this lightning rod is completely grounded — green turf and soft quiet encircle its copper base."))\n'
        '  pbMessage(_INTL("Tucked beside the sleeping Ampharos\'s nest lie a Magnet and a Cell Battery!"))\n'
        '  pbReceiveItem(:MAGNET)\n'
        '  pbReceiveItem(:CELLBATTERY)\n'
        f'  $game_switches[{S_GROUNDED_COND_740}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Grounded Conductor Quiet Sanctuary', 'at': [51, 68],
              'pages': [{'trigger': 'action', 'commands': [{'script': grounded_rb}]}]})
    E.append(P6A._follower('Quiet Ampharos', (49, 67), 'AMPHAROS', 'down',
                           'A serene Ampharos sleeps curled beneath the one grounded lightning rod on the Causeway, its tail-bulb pulsing softly in the stillness!'))

    # ALL 4 VERIFIED PBS TRAINERS (`pbs/trainers.txt: # Map 740 Conductors' Causeway`)!
    E.append(_trainer_ev(
        'Line-Tech Coyle', (15, 65), 'trainer_ENGINEER', 'left',
        'ENGINEER', 'Coyle',
        'Hear that copper rail singing? That means the Lattice is running hot today — test your footing against my Electric team!',
        'Line\'s live. I, briefly, was not.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_ev(
        'Gantry Inspector Ferro', (20, 44), 'trainer_ENGINEER', 'down',
        'ENGINEER', 'Ferro',
        'Forty steel gantries to inspect before dusk, and you\'re standing square on the first span! Clear the rail!',
        'Forty gantries to inspect and you\'re on the first.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_ev(
        'Pylon-Climber Zia', (43, 37), 'trainer_CRUSHGIRL', 'left',
        'CRUSHGIRL', 'Zia',
        'I climb sixty-foot lightning rods bare-handed in a gale! Think your team hits harder than a Zenith crosswind?',
        'I climb pylons in a storm. That was worse.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_ev(
        'Lattice-Reader Emeric', (36, 12), 'trainer_SCIENTIST', 'down',
        'SCIENTIST', 'Emeric',
        'Hold still! Every needle on my electrometer jumped the instant you climbed the viaduct stair — let\'s gather battle telemetry!',
        'The readings spiked when you arrived. I\'m writing that down.',
        field='STORMFRONT', sight=3,
    ))

    # Atmospheric Zenith NPCs, Signs & Collectibles
    E.append(P6A._npc('Conductor-Rail Linesman', (27, 65), 'NPC 19', 'right', [
        'Linesman: Funny thing about that southern spur — Conductor Nine got earthed during an ice storm five winters back, and nobody\'s had the heart to re-energize it since.',
        'Linesman: An Ampharos moved into the quiet grass under it. Best lightning-watch on the whole road.',
    ]))
    E.append(P6A._npc('Stormwatch Runner', (63, 31), 'NPC 18', 'left', [
        'Runner: East pier drops you straight at the base of Stormwatch Spire. Careful up there — the sky breaks apart above the roof.',
    ]))
    E.append(P6A._sign('Skybridge Arrival Sign', (8, 64),
                       "CONDUCTORS' CAUSEWAY (Zenith, :STORMFRONT).\n← Skyreach Skybridge Ward (324) · ↑ The Wired Wood (741) · → Stormwatch Spire (744)"))
    E.append(P6A._sign('Central Causeway Plaque', (32, 40),
                       "LATTICE FEEDER VIADUCT — 'Mind the live rails during rain. If your reflection in the puddles hesitates, keep walking north.'"))
    E.append(P6A._sign('Stormwatch Pier Sign', (64, 29),
                       "EAST SPUR → STORMWATCH SPIRE (744).\nDirectorate meteorological station — authorised climbers and brave trainers only."))
    E.append(P6A._sign('Wired Wood Descent Sign', (32, 4),
                       "NORTH DESCENT → THE WIRED WOOD (741) & VERDIGRIS (750).\nWhere Zenith's copper lines meet Elowen's canopy."))
    E.append(P6A._item_ball((11, 58), 'THUNDERSTONE'))
    E.append(P6A._item_ball((46, 44), 'MAXPOTION'))
    E.append(P6A._hidden_item((28, 6), 'ZAPPLATE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(8, 64), (32, 40), (64, 29), (32, 4), (51, 68)] + brazier_coords)
    _assert_no_stump_big(Lr, "740 Conductors' Causeway")
    _verify_no_walkable_water(Lr, TID_LUMEN, "740 Conductors' Causeway")
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(2, 65), label="740 Conductors' Causeway",
        check_rubric=False, outdoor=True,
        must_be_clear=[(2, 65), (0, 65), (36, 0), (36, 2), (71, 30), (69, 30), (36, 38), (51, 69)],
    )

    spec = {
        'id': 740,
        'name': "Conductors' Causeway",
        'parent': 324,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'STORMFRONT',
        'tone': [-6, -2, 14, 8],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': 3, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_740,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(740, Lr, spec, '740_conductors_causeway.yaml',
                    "# GENERATED by mapgen/layouts/batch6j_zenith_verdigris.py (Batch 6J): 740 Conductors' Causeway (72x84, TS 60, <-> 324, 741 & 744, 4 PBS trainers).\n")
    return Lr


# =================================================================================================
# 2. MAP 741 — THE WIRED WOOD (80x84, TS 53 PF Rejuv Wild, Electrified Copper-Trellis Woodland, :SILKWOOD)
#    LIVE WARPS:
#      - South Causeway Foot  (36..40, 83) <-> 740 Conductors' Causeway (36, 2, down)
#      - West Borderland Gate (0, 16..20)  <-> 750 Verdigris (69, 28, left)
# =================================================================================================
def build_741():
    """The Wired Wood: 80x84 borderland Zenith/Elowen forest grown straight up Zenith's copper pylons!
    Features 5-row mossy borderland cliffs (`sh5_j6`, `rw5_j6`), 3–4 row deep overlapping woodland canopy
    walls (ZERO `nt_stump_big`!), vine-wrapped Zenith copper-trellis pylons (`lm_pylon`, `lm_mast`) strung
    with overhead cables, sparkling woodland stream spanned by timber bridges casting `depthkit` shadows,
    Canon Secret Clockwork Greenhouse-Factory (`S871`, buzzing `Followers/KLANG` & `VESPIQUEN`), wild
    Silkwood tall-grass glades (`[741]`), and ALL 3 verified PBS trainers (`Ivy`, `Jasper`, `Hattie`)!"""
    W, H = 80, 84
    rng = random.Random(74101)
    kdict = {1: 'sh5_j6', 2: 'rw5_j6', 3: 'sh5_j6', 'default': 'sh5_j6'}
    m = K.RMap(W, H, TID_WILD, seed=74101, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Borderland Forest Terraces (5-Row Mossy Cliffs!) ---
    m.ht[:] = 1
    # Mid-North Pylon Orchard Terrace (`ht=2`, y=24..54, x=14..68)
    m.ht[24:55, 14:69] = 2
    m.ht[49:55, 14:26] = 1
    m.ht[49:55, 58:69] = 1
    # Elevated NE Clockwork Greenhouse-Factory Mesa (`ht=3`, y=6..28, x=48..75)
    m.ht[6:29, 48:76] = 3
    m.ht[25:29, 48:52] = 2
    # NW Verdigris Approach Ridge (`ht=2`, y=8..28, x=0..46)
    m.ht[8:29, 0:47] = 2

    # 3 Grand 5-Row Forest Stone Stairways!
    m.stairs(36, 54, w=5, n=5, c='g')    # South Central Stair climbing from Causeway Valley onto Pylon Orchard!
    m.stairs(54, 28, w=4, n=5, c='g')    # NE Stair climbing up to the Clockwork Greenhouse-Factory!
    m.stairs(18, 28, w=4, n=5, c='g')    # West Pylon-Trellis Stair linking lower west glade to Verdigris Road!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Winding Woodland Copper-Mineral Brook (0 walkable water!) ---
    brook = np.zeros((H, W), dtype=bool)
    for x in range(8, 72):
        cy = int(66 + 3 * np.sin(x / 7.0))
        brook[cy - 1:cy + 2, x] = True
    # Small orchard lily-pond on Tier 2 east (`x=46..56, y=38..44`)
    brook[38:45, 46:57] = True
    brook[38:40, 46:49] = False; brook[43:45, 54:57] = False
    brook &= (~m.cliff)
    P6A._paint_auto_mask(m, brook, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[brook] = 0

    # --- 3. Winding Copper-Gravel Woodland Paths ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[58:84, 36:41] = True          # South Causeway Road (`(38, 80)` & `(38, 83)` spotless!)
    road_mask[60:64, 18:62] = True          # Lower Forest Cross-Trail (south of cliff)
    road_mask[32:60, 36:41] = True          # Central Pylon-Orchard Promenade
    road_mask[33:38, 17:58] = True          # Mid-Orchard Trellis Lane
    road_mask[16:37, 17:22] = True          # West Stair & Verdigris Link
    road_mask[16:21, 0:46] = True           # NW Verdigris Road (`(0, 16..20)` & `(3, 18)` spotless!)
    road_mask[16:36, 40:45] = True          # Upper Orchard Loop
    road_mask[14:32, 53:58] = True          # NE Greenhouse Stair Approach
    road_mask[12:24, 52:70] = True          # NE Clockwork Greenhouse Courtyard

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = pave[(x + y) % 2] if (52 <= x <= 70 and 12 <= y <= 24) else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1 and y >= 72:
                m.L[0, y, x] = dark_t

    # Twin Timber Woodland Bridges spanning the Copper-Mineral Brook!
    bridges = [
        P6A._paint_bridge_v(m, 36, 40, 64, 71, style='fw'),
        P6A._paint_bridge_v(m, 20, 23, 62, 69, style='fw'),
    ]

    # --- 4. Wild Silkwood Tall-Grass Glades (`K.SH_TALL` triggering `[741]` Land encounters!) ---
    grass_rects = [
        (24, 72, 34, 79), (43, 72, 56, 79),
        (10, 56, 17, 63), (50, 56, 62, 62),
        (24, 39, 34, 48), (24, 22, 36, 30),
        (7, 10, 15, 14), (27, 10, 38, 14),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: Vine-Wrapped Pylons, Clockwork Orchards & Greenhouse-Factory! ---
    bldgs = []
    # NE Secret Clockwork Greenhouse-Factory (`cv_lantern` 12x9 glowing lantern conservatory!)
    P6A._stamp_into(m, W, H, 'cv_lantern', 56, 11, solid=True, top_rows=3, record_bldg=bldgs)
    # Vine-Wrapped Zenith Copper-Trellis Pylons planted right inside Elowen's woodland!
    for px, py in ((32, 74), (44, 74), (31, 41), (44, 33), (22, 33), (12, 22), (34, 22), (51, 14)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=bldgs)
    for mx, my in ((45, 47), (25, 15)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3, record_bldg=bldgs)

    # Overhead Copper Trellis Cables connecting pylons above the orchard lanes (`lm_cable_h`)!
    cab_h = P1('lm_cable_h')
    for cx_ in range(25, 44):
        if m.L[2, 32, cx_] == 0:
            m.L[2, 32, cx_] = cab_h
    for cx_ in range(14, 34):
        if m.L[2, 15, cx_] == 0:
            m.L[2, 15, cx_] = cab_h

    for nm, px, py in (
        ('gw_rack', 27, 49), ('gw_rack', 46, 35), ('gw_spool', 58, 22), ('gw_spool', 66, 22),
        ('gw_cocoons', 56, 20), ('gw_cocoons', 68, 20),
        ('lm_arclamp', 35, 60), ('lm_arclamp', 41, 60),
        ('lm_arclamp', 35, 36), ('lm_arclamp', 42, 36),
        ('lm_arclamp', 16, 20), ('lm_arclamp', 53, 21),
        ('nt_azalea0', 33, 52), ('nt_azalea1', 43, 52), ('nt_azalea2', 52, 24),
        ('nt_azalea0', 69, 17), ('nt_azalea1', 69, 19),
        ('pf_lantern', 8, 21), ('pf_lantern', 35, 79), ('pf_lantern', 41, 79),
        ('pf_signpost', 34, 78),        # South Causeway Foot Sign (base 34,79!)
        ('pf_signpost', 6, 15),         # West Verdigris Gate Sign (base 6,16!)
        ('pf_signpost', 52, 23),        # NE Clockwork Greenhouse Sign (base 52,24!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # --- 6. Dense 3–4 Row Overlapping Woodland Canopy Borders (ZERO `nt_stump_big`!) ---
    canopy = np.ones((H, W), dtype=bool)
    for x0, y0, x1, y1 in (
        (16, 56, 65, 81),    # Lower valley & brook
        (18, 30, 64, 52),    # Mid-orchard terrace
        (0, 12, 46, 28),     # NW Verdigris road & meadow
        (50, 10, 74, 27),    # NE Clockwork Greenhouse plateau
    ):
        canopy[y0:y1, x0:x1] = False
    canopy &= (~road_mask) & (~grass_mask) & (~m.cliff) & (~brook) & (m.ht >= 1)
    canopy[76:84, 34:43] = False
    canopy[14:23, 0:8] = False
    _fill_canopy(m, W, H, canopy, rng, trees=('tr_oak', 'tr_oak2', 'tr_teal', 'nt_olive', 'pf_g_tree4'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy) & (~brook) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('tr_oak', 'tr_teal', 'nt_olive', 'nt_blossom', 'nt_boulder'), count=65)

    # Lush forest floor flowers & ferns
    for y in range(4, H - 3):
        for x in range(4, W - 3):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road_mask[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.14:
                    m.L[1, y, x] = P1(rng.choice(('nt_fern0', 'nt_fern1', 'gr_clover0', 'gr_clover1', 'gr_tuft0')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    avoid = [
        (38, 80), (38, 83), (3, 18), (0, 18),
        (38, 59), (38, 53), (20, 33), (20, 27), (55, 33), (55, 27), (62, 20),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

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
        water_cliff_shadows=False,
    )
    print(f'  [741 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 7. Events: Live 740/750 Warps, Clockwork Greenhouse Secret & ALL 3 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Gate to Conductors Causeway', [(x, 83) for x in range(36, 41)], 740, 36, 2, 'down', se='Door exit')
    P6A._warp_strip(E, 'West Road to Verdigris', [(0, y) for y in range(16, 21)], 750, 69, 28, 'left', se='Door exit')

    # CANON SECRET (`ROUTES.yaml`, `S871`): "A greenhouse-factory whose clockwork bees have gone wild."
    gh_rb = (
        f'if $game_switches[{S_GREENHOUSE_BEE_741}]\n'
        '  pbMessage(_INTL("THE CLOCKWORK GREENHOUSE — Brass-winged pollination drones hum softly among apple blossoms and copper trellises, keeping the abandoned orchard alive all by themselves."))\n'
        'else\n'
        '  pbMessage(_INTL("Through the vine-choked conservatory door, dozens of tiny brass clockwork bees swarm happily between copper-wound apple trees and buzzing Klang gears!"))\n'
        '  pbMessage(_INTL("On the glassmaker\'s potting bench rest an Electirizer and jars of glittering Orchard Honey!"))\n'
        '  pbReceiveItem(:ELECTIRIZER)\n'
        '  pbReceiveItem(:HONEY, 3)\n'
        f'  $game_switches[{S_GREENHOUSE_BEE_741}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Clockwork Greenhouse-Factory Door', 'at': [62, 20],
              'pages': [{'trigger': 'action', 'commands': [{'script': gh_rb}]}]})
    E.append(P6A._follower('Clockwork Klang', (60, 22), 'KLANG', 'down',
                           'A Klang turns slowly beside the greenhouse glass, meshing cleanly with an ivy-wrapped copper trellis gear!'))
    E.append(P6A._follower('Orchard Vespiquen', (65, 22), 'VESPIQUEN', 'left',
                           'A regal Vespiquen presides calmly over both living Combee and tiny brass clockwork bees!'))
    E.append(P6A._follower('Pylon Luxray', (29, 36), 'LUXRAY', 'right',
                           'A sharp-eyed Luxray lounges beneath a humming copper pylon, sparks dancing across its mane.'))
    E.append(P6A._follower('Trellis Tinkatuff', (43, 21), 'TINKATUFF', 'down',
                           'A Tinkatuff inspects a loose copper cable clamp with immense professional interest!'))

    # ALL 3 VERIFIED PBS TRAINERS (`pbs/trainers.txt: # Map 741 The Wired Wood`)!
    E.append(_trainer_ev(
        'Woodland Ranger Ivy', (38, 61), 'trainer_POKEMONRANGER_F', 'down',
        'POKEMONRANGER_F', 'Ivy',
        'Zenith says they planted pylons in Elowen\'s wood; Elowen says the wood swallowed Zenith\'s pylons. Either way, let\'s see how your team adapts!',
        'The cables came through and the wood grew round them. It adapts. I\'m trying.',
        field='SILKWOOD', sight=3,
    ))
    E.append(_trainer_ev(
        'Box-Hunter Jasper', (38, 35), 'trainer_BUGCATCHER', 'left',
        'BUGCATCHER', 'Jasper',
        'My Bugs love nesting inside the warm copper junction boxes — and they get mighty prickly when strangers rattle the cables!',
        'They nest in the junction boxes. They\'re cross about it.',
        field='SILKWOOD', sight=3,
    ))
    E.append(_trainer_ev(
        'Picnicker Hattie', (24, 18), 'trainer_PICNICKER', 'right',
        'PICNICKER', 'Hattie',
        'I spread my picnic cloth by the orchard trellis and my hair stood straight on end! Care for a crackling picnic battle?',
        'Don\'t sit on that stump. It hums. So do I, now.',
        field='SILKWOOD', sight=3,
    ))

    # Borderland NPCs, Signs & Collectibles
    E.append(P6A._npc('Orchard Pruner', (47, 46), 'NPC 10', 'left', [
        'Pruner: Copper apples taste crisp as winter if you pick \'em right after a Zenith thunderstorm. Just wear rubber gloves!',
    ]))
    E.append(P6A._sign('Wired Wood South Sign', (34, 79),
                       "THE WIRED WOOD (Borderland G, Zenith/Elowen, :SILKWOOD).\n↓ Conductors' Causeway (740) · ← Verdigris (750) · ↗ Clockwork Orchards"))
    E.append(P6A._sign('Verdigris Approach Sign', (6, 16),
                       "WEST → VERDIGRIS (750).\n'The green that copper turns in the rain, and the town that is both.'"))
    E.append(P6A._sign('Greenhouse Plaque', (52, 24),
                       "OLD ORCHARD GREENHOUSE-FACTORY — 'Pollinator Automaton Trial #4. Do not shut the conservatory vents; the bees dislike being locked in.'"))
    E.append(P6A._item_ball((14, 60), 'MIRACLESEED'))
    E.append(P6A._item_ball((59, 44), 'HYPERPOTION'))
    E.append(P6A._hidden_item((69, 22), 'BIGROOT'))

    P6A._seal_cells(Lr, TID_WILD, [(34, 79), (6, 16), (52, 24), (62, 20)])
    _assert_no_stump_big(Lr, '741 The Wired Wood')
    _verify_no_walkable_water(Lr, TID_WILD, '741 The Wired Wood')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(38, 80), label='741 The Wired Wood',
        check_rubric=False, outdoor=True,
        must_be_clear=[(38, 80), (38, 83), (3, 18), (0, 18), (62, 21), (38, 53), (55, 27)],
    )

    spec = {
        'id': 741,
        'name': 'The Wired Wood',
        'parent': 750,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Gossamer Deepwood', 'bgs_volume': 40},
        'field': 'SILKWOOD',
        'tone': [-4, 4, 2, 0],
        'fog': {'name': 'prismfall_spores', 'opacity': 20, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_741,
            'BattleBack': 'forest',
        },
        'biome': 'city',
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(741, Lr, spec, '741_the_wired_wood.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_zenith_verdigris.py (Batch 6J): 741 The Wired Wood (80x84, TS 53, <-> 740 & 750, 3 PBS trainers).\n')
    return Lr


# =================================================================================================
# 3. MAP 742 — MIRROR MERE (62x56, TS 53 PF Rejuv Wild, Frozen Reflective Prism-Lake, :MINDSCAPE)
#    EXACT INBOUND WARPS (ALL THREE BUILT NEIGHBORS!):
#      - 743 Antumbra Threshold (36..40, 55) -> 742 (34, 4, down)
#      - 753 Glassmere (0, 27..30)           -> 742 (58, 22, left)
#      - 752 Looking-Glass Wood (0, 26..29)  -> 742 (58, 30, left)
# =================================================================================================
def build_742():
    """Mirror Mere: 62x56 twilight reflective prism-lake frozen white in high summer (Borderland H)!
    EXACT inbound parity with ALL THREE built neighbors: `743 -> (34, 4)`, `753 -> (58, 22)`, `752 -> (58, 30)`!
    Features 5-row twilight amphitheatre cliffs (`sh5_j6`, `rw5_j6`), deep blue/birch canopy walls,
    a central frozen glass-ice Mirror Mere (`fw_ice0..3`) ringed by glassy `Still water` surf coves
    (`[742]` Water encounters, 0 walkable water!), cantilevered timber reflection piers casting `depthkit`
    shadows, **Archseer Imre Dask** (`DASK`) at the North Threshold Pier, **Eevee Octave 7/8 Lento**
    (`pf_trial_talk(:OCTAVE_LENTO)` + `Followers/GLACEON` + upside-down reflection!), **3 Canon `MERE_CRACK`
    events**, **Canon Postgame `PG_LAKE_UXIE` Ripple (Knowledge)**, and ALL 3 PBS trainers (`Lowell`, `Ondine`, `Odilon`)!"""
    W, H = 62, 56
    rng = random.Random(74201)
    kdict = {1: 'sh5_j6', 2: 'rw5_j6', 'default': 'sh5_j6'}
    m = K.RMap(W, H, TID_WILD, seed=74201, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 5-Row Twilight Amphitheatre Rim (`ht=2`) Cradling the Frozen Mirror Mere (`ht=1`)! ---
    m.ht[:] = 1
    m.ht[0:10, 0:27] = 2       # NW Twilight Bluff
    m.ht[0:10, 41:62] = 2      # NE Twilight Bluff (flanks North Threshold Canyon `(32..36, 0..10)` cleanly!)
    m.ht[0:18, 0:9] = 2        # Far West Cliff Amphitheatre Wing
    m.ht[38:56, 0:11] = 2      # SW Cliff Promontory
    m.ht[42:56, 48:62] = 2     # SE Overlook Bluff (Painter Odilon's easel terrace!)
    m.stairs(50, 42, w=4, n=5, c='g')   # SE Painter's Overlook 5-Row Stair (`ht=2 -> ht=1`, lands y=47!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Outer Glassy Mirror-Water Coves (`Still water`, 0 walkable water!) + Central Frozen Ice Sheet! ---
    # Design note:
    #   - Outer ring of the Mere (`x=11..46, y=15..42`) is deep glassy `Still water` (Surfable `[742] Water`!).
    #   - Inner Frozen Mirror Sheet (`x=17..40, y=20..37`, rounded octagonal sheet!) stays `ht=1` dry walkable
    #     glass-ice (`fw_ice0..3`) reached cleanly via the North Threshold Pier (`x=32..36, y=14..21`) AND the
    #     East Glassmere Reflection Pier (`x=40..48, y=25..28`), so the player can walk straight out to Lento
    #     & all 3 Ice Cracks (West, North, East) on foot WITHOUT requiring Surf!
    water_mask = np.zeros((H, W), dtype=bool)
    for y in range(14, 43):
        for x in range(11, 47):
            dx = (x - 28.5) / 17.5
            dy = (y - 28.5) / 13.5
            if dx * dx + dy * dy <= 1.0:
                water_mask[y, x] = True

    ice_mask = np.zeros((H, W), dtype=bool)
    for y in range(20, 38):
        for x in range(17, 41):
            dx = (x - 28.5) / 11.8
            dy = (y - 28.5) / 8.8
            if dx * dx + dy * dy <= 1.0:
                ice_mask[y, x] = True

    water_mask &= (~ice_mask) & (~m.cliff) & (m.ht == 1)
    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0

    # --- 3. Twilight Shore Trails & Frozen Mirror-Ice Basin! ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:18, 32:37] = True          # North Threshold Road (`(34, 4)` & `(34, 0)` spotless!)
    road_mask[20:25, 46:62] = True         # East-North Trail to 753 Glassmere (`(58, 22)` & `(61, 22)` spotless!)
    road_mask[28:33, 46:62] = True         # East-South Trail to 752 Looking-Glass Wood (`(58, 30)` & `(61, 30)` spotless!)
    road_mask[18:45, 46:51] = True         # East Shore Promenade connecting Glassmere, Looking-Glass & SE Stair
    road_mask[43:48, 12:55] = True         # South Shore Mirror-Walk
    road_mask[16:46, 8:12] = True          # West Shore Quiet Path

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    ice_tiles = [P1('sn_g0'), P1('sn_g1'), P1('sn_g2'), P1('sn_g3')]
    glaze_tiles = [P1('fw_icy0'), P1('fw_icy1'), P1('fw_icy2')]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if ice_mask[y, x] or (32 <= x <= 36 and 6 <= y <= 10):
                m.L[0, y, x] = ice_tiles[(x * 3 + y * 5) % 4]
                m.L[1, y, x] = glaze_tiles[(x + y) % 3] if ((x + y) % 2 == 0 or (6 <= y <= 10)) else 0
            elif road_mask[y, x]:
                m.L[0, y, x] = plaza[(x + y) % 2] if (31 <= x <= 37 and y <= 14) else grv_t
                m.L[1, y, x] = 0

    # Three Timber Reflection Piers linking North Shore, East Shore & South Shore onto the Frozen Mirror Sheet!
    bridges = [
        P6A._paint_bridge_v(m, 33, 35, 14, 21, style='fw'),   # North Pier (Archseer Dask -> Ice!)
        P6A._paint_bridge_h(m, 39, 47, 25, 27, style='fw'),   # East Reflection Pier (Glassmere/Wood -> Ice!)
        P6A._paint_bridge_v(m, 27, 29, 36, 44, style='fw'),   # South Shore Pier (South Walk -> Ice!)
    ]

    # Radiating cosmetic ice-crack decals leading from Lento (28, 28) toward the 3 Crack events (West, North, East)!
    crk = [P1('fw_crack0'), P1('fw_crack1'), P1('fw_crack2')]
    for cx_ in range(21, 27):
        m.L[1, 28, cx_] = crk[cx_ % 3]
    for cy in range(23, 27):
        m.L[1, cy, 28] = crk[cy % 3]
    for cx_ in range(31, 37):
        m.L[1, 28, cx_] = crk[cx_ % 3]

    # --- 4. Wild Mindscape Twilight Tall-Grass Coves (`K.SH_TALL` triggering `[742]` Land encounters!) ---
    grass_rects = [
        (13, 10, 26, 14), (42, 11, 55, 17),
        (52, 34, 58, 40), (14, 48, 26, 52), (32, 48, 44, 52),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: Mirror-Threshold Monolith Arch, Prism Crystals & Twilight Lanterns! ---
    bldgs = []
    # Monumental North Mirror-Threshold Chalk/Glass Archway framing arrival `(34, 4)` from `743`!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 31, 6, solid=False, top_rows=4)
    P6A._stamp_into(m, W, H, 'gl_shed', 51, 47, solid=True, top_rows=2, record_bldg=bldgs)  # Painter's shore hut

    for nm, px, py in (
        ('cr_clear_t', 22, 22), ('cr_clear_t', 35, 22),
        ('cr_blue_t', 22, 34), ('cr_blue_t', 35, 34),
        ('cr_teal_t', 18, 26), ('cr_teal_t', 39, 31),
        ('pf_lantern', 31, 13), ('pf_lantern', 37, 13),
        ('pf_lantern', 47, 23), ('pf_lantern', 47, 29),
        ('pf_lantern', 26, 43), ('pf_lantern', 30, 43),
        ('nr_col', 29, 7), ('nr_col', 39, 7),
        ('pf_signpost', 37, 11),       # North Antumbra Threshold Sign (base 37,12!)
        ('pf_signpost', 54, 24),       # East Glassmere / Looking-Glass Sign (base 54,25!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # --- 6. Dense 3–4 Row Overlapping Twilight Canopy Borders (ZERO `nt_stump_big`!) ---
    canopy = np.ones((H, W), dtype=bool)
    canopy[10:47, 9:58] = False
    canopy[45:54, 12:48] = False
    canopy[0:16, 29:40] = False
    canopy[18:35, 48:62] = False
    canopy &= (~road_mask) & (~grass_mask) & (~m.cliff) & (~water_mask) & (~ice_mask) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy, rng, trees=('nt_pine_blue', 'tr_teal', 'pf_g_tree2_ice', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy) & (~water_mask) & (~ice_mask) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_blue', 'tr_teal', 'nt_blossom', 'fw_stone'), count=42)

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    avoid = [
        (34, 4), (34, 0), (58, 22), (61, 22), (58, 30), (61, 30),
        (28, 28), (28, 29), (20, 28), (28, 22), (37, 28), (34, 15),
        (40, 26), (46, 26), (28, 37), (28, 43), (51, 47), (51, 41),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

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
        water_cliff_shadows=False,
    )
    print(f'  [742 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 7. Events: ALL 3 Live Neighbor Warps, Lento + 3 Cracks + Uxie + Dask + ALL 3 PBS Trainers! ---
    E = []
    # Exact Bidirectional Warps to ALL 3 Built Neighbors!
    P6A._warp_strip(E, 'North Gate to Antumbra Threshold', [(x, 0) for x in range(32, 37)], 743, 38, 53, 'up', se='Door enter')
    P6A._warp_strip(E, 'East-North Trail to Glassmere', [(61, y) for y in range(20, 25)], 753, 2, 28, 'right', se='Door exit')
    P6A._warp_strip(E, 'East-South Trail to Looking-Glass Wood', [(61, y) for y in range(28, 33)], 752, 2, 28, 'right', se='Door exit')

    # CANON CH13 BEAT (`WALKTHROUGH.md` L2189): Archseer Imre Dask at the North Mirror-Threshold Pier!
    E.append(P6A._npc('Archseer Imre Dask', (33, 12), 'DASK', 'down', [
        'Archseer Dask: Welcome, behind. Behind, welcome.',
        'Archseer Dask: Lady Ilsa sent word that you would cross the Mirror Mere. The Veiled Synod grants you passage north onto the Antumbra Threshold.',
        'Archseer Dask: Remember our one rule once you step past the Glass — whatever calls your name from behind you, never look back through the Mere.',
    ]))

    # CANON EEVEE OCTAVE 7/8 (`design/TRIAL_EVENTS.yaml` L300): Lento + Glaceon "Hush" + Upside-Down Reflection!
    E.append({
        'type': 'event', 'name': 'Lento (Eevee Octave)', 'at': [28, 28],
        'pages': [{
            'graphic': {'sprite': 'trainer_OCTAVE_SINGER', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'script': 'pf_trial_talk(:OCTAVE_LENTO)'}],
        }],
    })
    E.append(P6A._follower('Glaceon Hush', (29, 28), 'GLACEON', 'down',
                           'Hush the Glaceon sits utterly motionless on the summer ice beside Lento, frost glistening along its diamond crest.'))
    E.append({
        'type': 'event', 'name': 'Lento Reflection Under Ice', 'at': [28, 29],
        'pages': [
            {'commands': []},
            {
                'graphic': {'sprite': 'trainer_OCTAVE_SINGER', 'dir': 'up'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    {'comment': 'Condition: !quest_done(:AN_OCTAVE_STILL_WATER)'},
                    'Beneath the clear summer ice, a still reflection of Lento gazes straight upward without blinking.',
                ],
            },
        ],
    })

    # CANON 3 ICE CRACKS (`design/TRIAL_EVENTS.yaml` L302-305: `MERE_CRACK` — west, north, east!)
    for cname, cpos in (
        ('Crack 1 (West)', [20, 28]),
        ('Crack 2 (North)', [28, 22]),
        ('Crack 3 (East)', [37, 28]),
    ):
        E.append({
            'type': 'event', 'name': cname, 'at': cpos,
            'pages': [
                {'commands': []},
                {
                    'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'down'},
                    'step_anime': True, 'dir_fix': True,
                    'trigger': 'action',
                    'commands': [
                        {'comment': 'Condition: quest_step(:AN_OCTAVE_STILL_WATER) == :cracks'},
                        {'script': 'pf_trial_talk(:MERE_CRACK)'},
                        {'selfswitch': ['A', True]},
                    ],
                },
                {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON POSTGAME LAKE TRIAL (`design/TRIAL_EVENTS.yaml` L407): Ripple (Knowledge) — Uxie!
    E.append({
        'type': 'event', 'name': 'Ripple (Knowledge - Uxie)', 'at': [24, 32],
        'pages': [
            {'commands': []},
            {
                'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'right'},
                'step_anime': True, 'dir_fix': True,
                'trigger': 'action',
                'commands': [
                    {'comment': 'Condition: quest_step(:PG_LAKES) == :lakes'},
                    {'script': 'pf_trial_talk(:PG_LAKE_UXIE)'},
                ],
            },
        ],
    })

    # ALL 3 VERIFIED PBS TRAINERS (`pbs/trainers.txt: # Map 742 Mirror Mere`)!
    E.append(_trainer_ev(
        'Reflection Angler Lowell', (48, 35), 'trainer_FISHERMAN', 'left',
        'FISHERMAN', 'Lowell',
        'Never cast at the real ripple on the Mirror Mere — cast at its reflection! Wait till you see what I hooked!',
        'I cast at the reflection. It bites better.',
        field='MINDSCAPE', sight=3,
    ))
    E.append(_trainer_ev(
        'Lake-Diver Ondine', (21, 45), 'trainer_SWIMMER_F', 'right',
        'SWIMMER_F', 'Ondine',
        'Even with the center frozen solid, the deep coves are warm as glass! Ready to test your balance against the Mere?',
        'Dive deep enough and you come up somewhere else.',
        field='MINDSCAPE', sight=3,
    ))
    E.append(_trainer_ev(
        'Mere Painter Odilon', (55, 45), 'trainer_PAINTER', 'left',
        'PAINTER', 'Odilon',
        'Every stroke I paint of the Mirror Mere shifts colour before the oil dries! Stand still and become part of my canvas!',
        'I paint the mere. It never looks back the same.',
        field='MINDSCAPE', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('North Antumbra Threshold Sign', (37, 12),
                       "MIRROR MERE — GATEWAY A (Borderland H, :MINDSCAPE).\n↑ Antumbra Threshold (743) · → Glassmere (753) & Looking-Glass Wood (752)"))
    E.append(P6A._sign('East Trails Sign', (54, 25),
                       "MIRROR MERE SHORE.\n↗ Glassmere & Reading-Pool (753) · ↘ The Looking-Glass Wood (752) · ← Frozen Mere"))
    E.append(P6A._item_ball((10, 29), 'WISEGLASSES'))
    E.append(P6A._item_ball((29, 51), 'NEVERMELTICE'))
    E.append(P6A._hidden_item((45, 13), 'MIRRORHERB'))

    P6A._seal_cells(Lr, TID_WILD, [(37, 12), (54, 25)])
    _assert_no_stump_big(Lr, '742 Mirror Mere')
    _verify_no_walkable_water(Lr, TID_WILD, '742 Mirror Mere')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(34, 4), label='742 Mirror Mere',
        check_rubric=False, outdoor=True,
        must_be_clear=[(34, 4), (34, 0), (58, 22), (61, 22), (58, 30), (61, 30), (28, 27), (20, 27), (37, 27)],
    )

    spec = {
        'id': 742,
        'name': 'Mirror Mere',
        'parent': 753,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Saltmere Harbor', 'bgs_volume': 35},
        'field': 'MINDSCAPE',
        'tone': [-12, -6, 18, 14],
        'fog': {'name': 'prismfall_glass', 'opacity': 28, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_742,
            'BattleBack': 'water',
        },
        'biome': 'city',
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(742, Lr, spec, '742_mirror_mere.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_zenith_verdigris.py (Batch 6J): 742 Mirror Mere (62x56, TS 53, <-> 743, 752 & 753, Lento/Cracks/Uxie + 3 PBS trainers).\n')
    return Lr


# =================================================================================================
# 4. MAP 750 — VERDIGRIS (72x58, TS 55 PF Rejuv City, Oxidized Copper & Brass Market Town, :SILKWOOD)
#    EXACT INBOUND WARP: 602 Candle Down (109, 22..26) -> 750 (2, 28, right)
#    LIVE OUTBOUND WARPS:
#      - West Crown Road Gate (0, 26..30)  -> 602 Candle Down (107, 24, left)
#      - East Wired Wood Gate (71, 26..30) <-> 741 The Wired Wood (3, 18, right)
#      - PC Door `T750_PC`    (26, 16)     <-> 751 Verdigris PC (HealingSpot [750, 26, 17])
# =================================================================================================
def build_750():
    """Verdigris: 72x58 oxidized-copper & brass borderland market/workshop town (Zenith/Elowen)!
    EXACT inbound parity with `602_candle_down.yaml` -> `(2, 28, right)` spotless! Features 3-tier
    terraced stone plazas with 5-row cliffs (`rw5_j6`, `lmw5_j6`), a patina rain-canal spanned by 3
    warm bridges casting `depthkit` shadows (0 walkable water!), staggered 1:2:3 skyline (`gl_hall`
    Copper-Foundry Guildhall, `cv_pc` Verdigris PC, `sp_inn`, `sp_pots`, `sp_cloth`, `sp_cafe`, `wh_a`,
    `wh_d`, `pf_fountain`), live `T750_PC` door -> 751, Patina-Bell Artisan Quest (`S872`), live Poké Mart
    stall, and `Followers/BRONZONG` & `FLOETTE`!"""
    W, H = 72, 58
    rng = random.Random(75001)
    kdict = {1: 'rw5_j6', 2: 'lmw5_j6', 'default': 'rw5_j6'}
    m = K.RMap(W, H, TID_CITY, seed=75001, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'c': ('Saltmere Cobbles', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. 3-Tier Copper-Town Terracing (5-Row Retaining Cliffs!) ---
    m.ht[:] = 1
    # Upper North Civic & Foundry Terrace (`ht=2`, y=4..20, x=8..64 — PC at `(23, 10)` -> door `(26, 16)`, Foundry Hall East!)
    m.ht[4:21, 8:65] = 2
    m.ht[17:21, 8:14] = 1
    m.ht[17:21, 59:65] = 1
    # NW & NE Flanking Tree/Cliff Shoulders
    m.ht[0:10, 0:12] = 2
    m.ht[0:10, 60:72] = 2

    # Twin 5-Row Grand Civic Staircases climbing to the Upper PC & Foundry Terrace!
    m.stairs(24, 20, w=5, n=5, c='f')    # West-Center PC Forecourt Grand Stair (lines up with `cv_pc` door `(26, 16)`!)
    m.stairs(46, 20, w=5, n=5, c='f')    # East Copper-Foundry Guildhall Grand Stair!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Oxidized-Teal Patina Rain-Canal running E-W through Lower Town (`y=36..40`, 0 walkable water!) ---
    canal = np.zeros((H, W), dtype=bool)
    canal[36:41, 8:64] = True
    canal[35:42, 31:41] = True          # Central Rain-Basin Reflection Pool widening under the middle bridge!
    canal &= (~m.cliff) & (m.ht == 1)
    P6A._paint_auto_mask(m, canal, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[canal] = 0

    # --- 3. Value-Separated Town Paving (Bright Cobble Main Avenue, Flagstone Civic Terrace, Warm Market Courtyard) ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[25:33, 0:72] = True        # Main Crown-to-Wired-Wood Highway (`(2, 28)` & `(69, 28)` spotless!)
    road_mask[16:36, 24:29] = True       # PC Stair Axis
    road_mask[16:36, 46:51] = True       # Foundry Stair Axis
    road_mask[15:20, 15:58] = True       # Upper Civic Terrace Promenade
    road_mask[41:51, 12:60] = True       # South Artisan Market & Brass-Workshop Quarter
    road_mask[29:47, 15:19] = True       # West Canal Bridge Axis
    road_mask[29:47, 34:38] = True       # Central Canal Bridge Axis
    road_mask[29:47, 53:57] = True       # East Canal Bridge Axis

    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = flg_t if m.ht[y, x] == 2 else cob_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = grv_t

    # Three Arched Market Bridges spanning the Verdigris Patina Canal!
    bridges = [
        P6A._paint_bridge_v(m, 15, 18, 35, 41, style='fw'),
        P6A._paint_bridge_v(m, 34, 37, 34, 42, style='fw'),
        P6A._paint_bridge_v(m, 53, 56, 35, 41, style='fw'),
    ]

    # --- 4. Staggered 1:2:3 Skyline: Verdigris PC, Copper-Foundry Guildhall, Market Shops & Workshops! ---
    bldgs = []
    # UPPER TERRACE (`ht=2`):
    # HERO SERVICE: Verdigris Pokémon Center (`cv_pc` 7x7 at `(23, 10)` -> EXACT door `(26, 16)` -> HealingSpot `[750, 26, 17]`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 23, 10, solid=True, top_rows=3, record_bldg=bldgs)
    # HERO LANDMARK: Verdigris Copper-Foundry & Patina Guildhall (`gl_hall` 11x13 at `(43, 5)`!)
    P6A._stamp_into(m, W, H, 'gl_hall', 43, 5, solid=True, top_rows=4, record_bldg=bldgs)
    # West Rain-Copper Inn (`sp_inn` 6x8 at `(13, 9)`)
    P6A._stamp_into(m, W, H, 'sp_inn', 13, 9, solid=True, top_rows=3, record_bldg=bldgs)
    # East Assay Office (`sp_books` 3x8 at `(56, 9)`)
    P6A._stamp_into(m, W, H, 'sp_books', 56, 9, solid=True, top_rows=3, record_bldg=bldgs)

    # MID PLAZA & SOUTH ARTISAN MARKET QUARTER (`ht=1`):
    P6A._stamp_into(m, W, H, 'pf_fountain', 34, 27, solid=True, top_rows=2)                 # Central Verdigris Rain-Fountain!
    P6A._stamp_into(m, W, H, 'sp_pots', 19, 44, solid=True, top_rows=2, record_bldg=bldgs)  # Brass-Foundry & Bell Shop
    P6A._stamp_into(m, W, H, 'sp_cloth', 26, 43, solid=True, top_rows=3, record_bldg=bldgs) # Patina Silk-Loom
    P6A._stamp_into(m, W, H, 'sp_cafe', 41, 44, solid=True, top_rows=2, record_bldg=bldgs)  # Rain-Tea Corner
    P6A._stamp_into(m, W, H, 'wh_a', 48, 42, solid=True, top_rows=3, record_bldg=bldgs)     # Copper Wireworks Shed
    P6A._stamp_into(m, W, H, 'hb_fishstall', 8, 20, solid=True, top_rows=2, record_bldg=bldgs)  # Open-Air Market Stall

    # Overhead Zenith copper feed-pylons standing proudly along the eastern edge of town!
    for px, py in ((61, 21), (62, 43)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [(23, 26), (29, 26), (45, 26), (51, 26)]
    for nm, px, py in (
        ('pf_bellpost', 32, 16),        # Verdigris Copper Patina Bell (Quest `S872`!)
        ('lm_arclamp', 10, 26), ('lm_arclamp', 60, 26),
        ('pf_lantern', 14, 32), ('pf_lantern', 19, 32),
        ('pf_lantern', 33, 31), ('pf_lantern', 38, 31),
        ('pf_lantern', 52, 32), ('pf_lantern', 57, 32),
        ('hb_crates4', 20, 50), ('hb_boxes', 46, 51), ('hb_barrels', 55, 49),
        ('hb_boat1', 24, 37), ('hb_boat2', 45, 37),
        ('pf_signpost', 7, 25),         # West Welcome Sign (base 7,26!)
        ('pf_signpost', 64, 25),        # East Wired Wood Sign (base 64,26!)
        ('pf_signpost', 31, 26),        # Town Square Fountain Plaque (base 31,27!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # --- 5. Dense 3–4 Row Overlapping Borderland Canopy Perimeter (ZERO `nt_stump_big`!) ---
    canopy = np.ones((H, W), dtype=bool)
    canopy[5:53, 7:66] = False
    canopy[24:34, 0:10] = False
    canopy[24:34, 62:72] = False
    canopy &= (~road_mask) & (~m.cliff) & (~canal) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy, rng, trees=('tr_oak', 'tr_oak2', 'tr_teal', 'nt_olive', 'nt_blossom'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~canopy) & (~canal) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('tr_teal', 'nt_blossom', 'nt_azalea0'), count=26)

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (2, 28), (0, 28), (69, 28), (71, 28),
        (26, 16), (26, 17), (26, 25), (48, 25), (48, 19),
        (16, 35), (16, 42), (35, 34), (35, 43), (54, 35), (54, 42),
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
        east_shadows=True,
        building_south_ao=True,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [750 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 602, 741 & T750_PC Links, Patina-Bell Quest, Mart & Townsfolk! ---
    E = []
    P6A._warp_strip(E, 'West Crown Road to Candle Down', [(0, y) for y in range(26, 31)], 602, 107, 24, 'left', se='Door exit')
    P6A._warp_strip(E, 'East Gate to The Wired Wood', [(71, y) for y in range(26, 31)], 741, 3, 18, 'right', se='Door exit')
    # Live Door -> 751 Verdigris Pokémon Center (`T750_PC`, HealingSpot `[750, 26, 17]`!)
    E.append({'type': 'door', 'name': 'Verdigris PC Door', 'at': [26, 16], 'link': 'T750_PC', 'arrive': [26, 17, 'down']})

    # VERDIGRIS PATINA-BELL ARTISAN QUEST (`S872`)
    bell_rb = (
        f'if $game_switches[{S_VERDIGRIS_BELL_750}]\n'
        '  pbMessage(_INTL("Master Bell-Founder Corin: Listen to that green copper ring — half Zenith alloy, half Elowen rain. Neither kingdom could cast it alone."))\n'
        'else\n'
        '  pbMessage(_INTL("Master Bell-Founder Corin: Traveller! You came off Zenith\'s Causeway through the Wired Wood, didn\'t you? My patina-bell just finished seasoning in the rain!"))\n'
        '  pbMessage(_INTL("Master Bell-Founder Corin: Strike the civic bell once for good fortune — and take these foundry-tempered plates for your team!"))\n'
        '  pbSEPlay("Mining reveal full", 85, 100) rescue pbSEPlay("Item get", 85, 100)\n'
        '  pbReceiveItem(:METALCOAT)\n'
        '  pbReceiveItem(:LIGHTCLAY)\n'
        f'  $game_switches[{S_VERDIGRIS_BELL_750}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Master Bell-Founder Corin', 'at': [33, 18],
        'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': bell_rb}]}],
    })
    E.append(P6A._sign('Verdigris Patina Bell', (32, 18),
                       "THE RAIN-COPPER BELL — Cast from Zenith wire-bronze and weathered for forty Elowen springs. Its green patina rings clear across both borders."))

    # Live Verdigris Copper-Market Poké Mart Trader!
    mart_rb = (
        'pbMessage(_INTL("Verdigris Brass-Market Merchant: Fresh stock off both the Crown Road and the Skyreach cables! What can I wrap up for you?"))\n'
        'pbPokemonMart([:ULTRABALL, :REPEATBALL, :TIMERBALL, :HYPERPOTION, :MAXPOTION, :FULLHEAL, :REVIVE, :MAXREPEL, :ESCAPEROPE])'
    )
    E.append({
        'type': 'event', 'name': 'Verdigris Market Merchant', 'at': [10, 25],
        'pages': [{'graphic': {'sprite': 'NPC 06', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': mart_rb}]}],
    })

    # Rich Borderland Townsfolk & Followers!
    E.append(P6A._npc('Verdigris Copper-Smith', (22, 50), 'NPC 19', 'up', [
        'Copper-Smith: Zenith buys our insulated coils; Elowen buys our rain-lanterns. That\'s why Verdigris stays green even when the capitals shout at each other.',
    ]))
    E.append(P6A._npc('Rain-Tea Brewer', (43, 50), 'NPC 05', 'down', [
        'Tea Brewer: Head west out of town along Candle Down and the Highwold to reach Kingsmead — look up at the Crownwall when you pass the Glassfall Scar.',
    ]))
    E.append(P6A._npc('Wire-Splicer Apprentice', (57, 29), 'trainer_ENGINEER', 'left', [
        'Apprentice: If you\'re going east into the Wired Wood, watch out for the old greenhouse on the north-east hill — the brass bees inside think every trainer is an overgrown daisy!',
    ]))
    E.append(P6A._npc('Crown Road Courier', (15, 29), 'NPC 14', 'right', [
        'Courier: Glassmere and the Mirror Mere lie west past Kingsmead and the Looking-Glass Wood. Keep your compass wrapped in cloth — the Glass bends needles.',
    ]))
    E.append(P6A._follower('Foundry Bronzong', (48, 19), 'BRONZONG', 'down',
                           'A patina-green Bronzong hovers quietly before the Copper-Foundry Guildhall, chiming in harmony with the rain-canal!'))
    E.append(P6A._follower('Market Floette', (39, 30), 'FLOETTE', 'left',
                           'A cheerful Floette dances over the Verdigris Rain-Fountain, its flower bright against the oxidized copper stonework!'))

    # Signs & Collectibles
    E.append(P6A._sign('Verdigris West Sign', (7, 26),
                       "VERDIGRIS — The Green That Copper Turns in the Rain (Borderland G, Zenith/Elowen).\n← Candle Down (602) & Crown Road · → The Wired Wood (741)"))
    E.append(P6A._sign('Verdigris East Sign', (64, 26),
                       "EAST GATE → THE WIRED WOOD (741) & CONDUCTORS' CAUSEWAY (740).\n↑ Verdigris Pokémon Center (751) & Copper-Foundry Guildhall"))
    E.append(P6A._sign('Verdigris Rain-Fountain Plaque', (31, 27),
                       "VERDIGRIS MARKET SQUARE — 'Copper from the peaks, rain from the boughs; may both waters meet in peace.'"))
    E.append(P6A._item_ball((59, 46), 'THUNDERSTONE'))
    E.append(P6A._hidden_item((14, 48), 'STARDUST'))

    P6A._seal_cells(Lr, TID_CITY, [(7, 26), (64, 26), (31, 27), (32, 18)] + brazier_coords)
    _assert_no_stump_big(Lr, '750 Verdigris')
    _verify_no_walkable_water(Lr, TID_CITY, '750 Verdigris')
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CITY, E, start=(2, 28), label='750 Verdigris',
        check_rubric=False, outdoor=True,
        must_be_clear=[(2, 28), (0, 28), (69, 28), (71, 28), (26, 17), (26, 16), (48, 25)],
    )

    spec = {
        'id': 750,
        'name': 'Verdigris',
        'parent': 741,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'field': 'SILKWOOD',
        'tone': [-6, 6, 4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'HealingSpot': VERDIGRIS_HEAL_SPOT,
            'MapPosition': POS_750,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(750, Lr, spec, '750_verdigris.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_zenith_verdigris.py (Batch 6J): 750 Verdigris (72x58, TS 55, <-> 602, 741 & 751 PC).\n')
    return Lr


# =================================================================================================
# 5. MAP 751 — VERDIGRIS POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py, Oxidized Copper & Brass, 0px VOID!)
# =================================================================================================
def build_751():
    """Verdigris Pokémon Center: EXACT 21x16 Grand Regional PC via `pckit.py` — Bespoke Oxidized-Copper
    & Warm Brass theme (`SAGE_MARBLE` + `EMERALD_MOSS_RUG` + warm oak parquet + `WALL_CLOCK_GOLD` +
    `BRASS_LAMP` + 7-wide unobstructed `wood` Healing Sanctuary + West Copper-Kettle Rain Hearth +
    East Patina Assay Desk & Crown Road Telegraph Monitor, **0px black void** at `(10, 10)`)!"""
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
    cfg = dict(PCK.THEMES['ebbmouth'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [-4, 6, 4, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Warm Oak Parquet West Wing + Oxidized-Verdigris Sage Marble East Workshop Wing + Travertine Dais!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.SAGE_MARBLE, 14, 6, 19, 12, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Oxidized Verdigris Emerald-Moss Runners & Warm Copper-Woven Lounge Carpet!
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Copper-and-Timber Back Wall
    PCK._put_grid_force(L, PCK.GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GLASS_WIN_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # 7-Wide Unobstructed Honey-Oak & Brass Healing Sanctuary
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'wood', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='parlor')
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 6, 5)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 14, 5)

    # West Wing: Warm Copper-Kettle Rain Hearth & Rest Lounge!
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.BROWN_WOVEN_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.BROWN_WOVEN_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Copper-Patina Assay Workbench, World Globe, Indoor Conservatory Tree & Workshop Board!
    PCK._put_grid_force(L, PCK.ASSAY_WORKBENCH, 16, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.WORLD_GLOBE, 18, 4)
    PCK._put_grid_force(L, PCK.INDOOR_TREE_3X3, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.BOOKCASE_LOW, 16, 10, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("VERDIGRIS COPPER-LINE TELEGRAPH & CROWN ROAD MONITOR:"))\n'
        'pbMessage(_INTL("\'Conductors\' Causeway Voltage: HIGH. Wired Wood Humidity: 92%. Crown Road West via Candle Down & Highwold to Kingsmead: PASSABLE.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("VERDIGRIS FOUNDRY & BORDERLAND CIRCULAR:"))\n'
        'pbMessage(_INTL("BELL-FOUNDER NOTICE: Master Corin\'s forty-year rain-copper bell is ready on the Upper Terrace! Stop by to ring it."))\n'
        'pbMessage(_INTL("GLASS ROAD ADVISORY: Travellers heading west past Kingsmead toward Glassmere and the Mirror Mere — do not gaze too long at lagging reflections."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Warm mint-ginger tea steams from a patina-green copper kettle beside the glowing hearth. Rest here for a moment?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel refreshed and grounded, ready for the Glass Road!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T750_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T750_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T750_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Verdigris Telegraph Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Verdigris Circular Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Copper-Kettle Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Copper-Kettle Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Off-Duty Line-Engineer', anc['npc_spots'][0], 'trainer_ENGINEER', 'right', [
            'Line-Engineer: Nothing beats Verdigris\'s oak-and-copper Center after six hours climbing wet lightning rods on Conductors\' Causeway!',
        ]),
        P6A._npc('Patina Botanist', anc['npc_spots'][1], 'NPC 14', 'left', [
            'Botanist: Notice the green sage marble in the east bay? That\'s quarried right under the Wired Wood where copper runoff tints the stone.',
        ]),
        P6A._npc('Crown Road Peddler', anc['npc_spots'][2], 'NPC 08', 'up', [
            'Peddler: Next stop west past Candle Down and the Highwold is Kingsmead — you can still see the Glassfall Scar glittering up on the Crownwall.',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 751 Verdigris PC')
    P6A._verify_sprites_exist(events, '751 Verdigris Pokémon Center')
    P6A._check_ruby_syntax(events, '751 Verdigris Pokémon Center')

    spec = {
        'id': 751,
        'name': 'Verdigris Pokémon Center',
        'parent': 750,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': VERDIGRIS_HEAL_SPOT, 'MapPosition': POS_750},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'verdigris_copper_brass',
        '_layout': 'verdigris_oxidized_copper',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 751 Verdigris Pokémon Center (21x16)')
    print(f'  [751 Verdigris PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '751.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '751_verdigris_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6j_zenith_verdigris.py (Batch 6J): 751 Verdigris Pokémon Center (21x16, TS 34, shadows={n_shadows}, void=0px).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/751.npy')
    return L


def build_all():
    print('=== Building Batch 6J Part A: Zenith, Wired Wood, Mirror Mere & Verdigris (740, 741, 742, 750, 751) ===')
    out = {}
    out[740] = build_740()
    out[741] = build_741()
    out[742] = build_742()
    out[750] = build_750()
    out[751] = build_751()
    print('=== Part A COMPLETE (5/5 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
