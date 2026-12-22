#!/usr/bin/env python3
"""mapgen/layouts/batch6i_stillwater_anchorhold.py — Act III Batch 6I (Part C):
Stillwater, Anchorhold, Anchorhold Pokémon Center & The Tetherline + Proof Sheet 247 Renderer
(4 Grand v2 Maps: 728 Stillwater, 730 Anchorhold, 731 Anchorhold PC, 732 The Tetherline).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 728 Stillwater (48x46, TS 52 PF Rejuv Snow, Serene Mirror-Lake & Stopped-Waterfall Bleed Basin, :BLEED):
      * LIVE South Gorge Entrance `(22..26, 45)` <-> `720 The Thane's Sled-Road (34, 3, down)`!
      * Sculpted 5-row glacier amphitheatre cliffs (`shs5_i6`) cradling a glassy Mirror-Lake (`Still water snow`,
        0 walkable water!) beneath the monumental **Stopped Waterfall** (`fw_fall` + shimmering blue crystal
        curtains — *"Not frozen. Stopped. Like the Fixed."*), Reflection Islet with Suspended-Moment Echo Relic
        (`S864`), quiet Nordic lakeside cottages frozen mid-moment with motionless Bleed shades, Field Notes
        plaque, silent `Followers/CRYOGONAL`, and verified PBS trainer `[CHANNELER, Runa]`!
  - 730 Anchorhold (68x60, TS 52 PF Rejuv Snow, Cliff-Moored Glacier Airship Harbor Town, :SNOWY_MOUNTAIN):
      * LIVE South Glacier Gate `(30..34, 59)` <-> `721 The Mast Glacier (36, 3, down)`!
      * LIVE `T730_PC` (`wb_pc` door `(18, 34)`, `HealingSpot: [730, 18, 35]`) <-> `731 Anchorhold PC`!
      * 5-row stepped glacier rim separating Lower Harbor-Town & Anchor-Smithy (`ht=1`) from the Elevated
        North Airship Mooring Rim (`ht=2`) lined with towering iron mooring masts (`lm_mast`), giant ice-anchors
        (`pf_anchor`), cranes (`hb_crane`), hovering & moored Gale Post airships (`lm_airship`), and perched
        `Followers/PELIPPER`!
      * Canon Ch11 Finale **"LARCH SPEAKS TONIGHT"** Boarding Cutscene (`S867`, `V132: 9 -> 10`, `V102 = 12`,
        flies player straight to `732 The Tetherline (8, 34, right)` — repeatable anytime as Airship Shuttle!).
      * Canon Trial Quest **`ZE_COURIER` ("Cut Loose")** (`S865 -> S866`): Smuggler Pilot at the Anchor-Smithy ->
        Meridian Embargo Inspectors at *Wren's Folly* East Mooring Pier -> Hide the jingling key-ring to receive
        **EventMon Klefki Lv 50 (`PRANKSTER`)** (`ZE_KLEFKI`)!
      * Live Zenith Prize Exchange & Isenmar Tally Board, Night Sled-Convoy Yard & Supply Trader!
  - 731 Anchorhold Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Maritime/Nordic Airship-Harbor Refuge, **0px void**!):
      * 3-tile vaulted cedar-and-ironstone pilaster back wall, harbor lancet windows, gold heraldry tapestries,
        warm ship-deck oak parquet West Pilot Hearth Lounge + cool `ALPINE_SLATE` East Storm-Chart & Barometer
        Wing + travertine diamond Healing Dais, 7-wide unobstructed `wood` Healing Sanctuary, roaring forge hearth
        & hot-tea kettle (free rest!), Anchorhold Embargo & Wardens' Circular Board, automatic TS 34 cast shadows,
        **0px black void** at arrival `(10, 10)`!
  - 732 The Tetherline (130x64, TS 60 PF Rejuv Lumen, Cliffside Mooring-Cable & Wind-Bridge Sky Route, :STORMFRONT):
      * EXACT LIVE NORTH LANDING from built `323_skyreach_lower_gantries.yaml`: `(60, 4, down)` spotless!
      * LIVE North Cable Lift `(58..62, 1)` -> `323 (14, 46, up)`!
      * LIVE West Gale Post Mooring Gangway `(8, 34)` <-> `730 Anchorhold (28, 16, down)` (Canon Loader beat!).
      * LIVE East Cloudstair Foot `(129, 30..34)` <-> `724 Cloudstair Lower (3, 48, right)`!
      * Sweeping suspended iron-grate cable walkways & 5–6 row sky-rock anchor pylons (`lmw5_i6`, `lmw6_i6`)
        above open Stormfront sky-chasm (`lm_deep0..5`) with hovering airships, **Canon Mega Stone `ALTARIANITE`**
        (`badges >= 10`, visible `Object ball` in a cloud-nest on a tether pylon + perched `Followers/ALTARIA`!),
        **Canon Secret "Maintenance Cradle to an Unused Mast"** (`S868`), and ALL 3 verified PBS trainers
        (`Halden`, `Brace`, `Swift`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6i_stillwater_anchorhold.py
    /usr/bin/python3 -I mapgen/layouts/batch6i_stillwater_anchorhold.py --proof
"""
import os
import random
import sys

import numpy as np
import yaml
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
import render as R
import passguard as PG
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6f_miasma_fen_caverns as P6FC
import batch6h_frostfang_snowbriar as P6HC
import batch6i_isenmar_bride_whalebone as P6IA
from batch6i_isenmar_bride_whalebone import (
    _trainer_ev, _dress_snow_clean, _assert_no_stump_big, _restore_brazier_flames,
)
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _verify_no_walkable_water,
)

TID_SNOW = 52    # 728 Stillwater, 730 Anchorhold
TID_LUMEN = 60   # 732 The Tetherline
TID_INT = 34     # 731 Anchorhold Pokémon Center

POS_728 = [0, 2, 3]
POS_730 = [0, 8, 3]
POS_732 = [0, 18, 15]
ANCHORHOLD_HEAL_SPOT = [730, 18, 35]   # Dry passable terrace tile directly south of wb_pc door (18, 34)!

# Canonical Story Flag IDs (`design/FLAGS.md`, `story/30_SCRIPT_CH11.md`, `story/31_SCRIPT_CH12.md`)
V_STORY_CHAPTER = 102
V_CH11_STEP = 132
V_CH12_STEP = 133

# Local Batch 6I Part C Switches (strictly >= 864 — verified 0 collisions repo-wide!)
S_STILLWATER_ECHO_728 = 864   # 728 Stillwater: Hanging Waterfall Suspended-Moment Echo Relic
S_CUT_LOOSE_START_730 = 865   # 730 Anchorhold: ZE_COURIER ("Cut Loose") accepted from Anchor-Smithy Pilot
S_CUT_LOOSE_DONE_730 = 866    # 730 Anchorhold: ZE_COURIER resolved (EventMon Klefki Lv 50 PRANKSTER or Meridian)
S_LARCH_BOARDED_730 = 867     # 730 Anchorhold: Ch11 Close "LARCH SPEAKS TONIGHT" boarding triggered
S_UNUSED_MAST_732 = 868       # 732 The Tetherline: Secret Unused-Mast Maintenance Cradle cache

PROOF_247_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/247_batch6i_isenmar_cloudstair_anchorhold_proof.png'
)

if 'shs4_i6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=4, register_as='shs4_i6')
if 'shs5_i6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_i6')
if 'lmw5_i6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_i6')
if 'lmw6_i6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_i6')


# =================================================================================================
# 9. MAP 728 — STILLWATER (48x46, TS 52 PF Rejuv Snow, Serene Mirror-Lake & Stopped-Waterfall Basin)
#    LIVE WARP: South Gorge Entrance (22..26, 45) <-> 720 The Thane's Sled-Road (34, 3, down)
# =================================================================================================
def build_728():
    """Stillwater: 48x46 serene Isenmar Bleed mirror-lake amphitheatre suspended mid-moment!
    Features curved 5-row glacier cliffs (`shs5_i6`) cradling a calm reflecting lake (`Still water snow`,
    0 walkable water!) beneath the iconic Stopped Waterfall (`fw_fall` + shimmering blue crystal veil),
    Central Reflection Islet linked by twin timber bridges, quiet frozen-moment cottages & motionless
    Bleed shades, Field Notes plaque, Suspended-Moment Echo Relic (`S864`), silent `Followers/CRYOGONAL`,
    and verified PBS trainer `[CHANNELER, Runa]`!"""
    W, H = 48, 46
    rng = random.Random(72801)
    kdict = {1: 'shs4_i6', 2: 'shs5_i6', 'default': 'shs5_i6'}
    m = K.RMap(W, H, TID_SNOW, seed=72801, water='Still water snow', kit=kdict,
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('KristilineDirt', 'rejuvenation'),
        'p': ('Packed Snow', 'pf'),
    }

    # --- 1. Curved 5-Row Glacier Amphitheatre Rim (`ht=2`) Cradling the Stillwater Mirror-Lake (`ht=1`)! ---
    m.ht[:] = 1
    m.ht[0:10, :] = 2               # Tall North Stopped-Waterfall Rim (`y=0..9 -> 5-row cliff y=10..14!`)
    m.ht[0:13, 30:48] = 2           # Asymmetric jutting NE glacier promontory
    m.ht[0:18, 0:6] = 2             # Asymmetric NW Cliff Wing
    m.ht[0:22, 37:48] = 2           # Broad Elevated NE Overlook Terrace (Trainer Runa!)
    m.ht[31:42, 0:6] = 2            # SW Cliff Spur
    m.ht[29:37, 43:48] = 2          # SE Cliff Outcrop
    m.stairs(39, 21, w=4, n=5, c='p')

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Asymmetric Glassy Mirror-Lake Basin & Central Reflection Islet (`Still water snow`, 0 walkable water!) ---
    lake = np.zeros((H, W), dtype=bool)
    lake[16:33, 12:34] = True
    lake[15:23, 10:15] = True       # NW waterfall splash-cove (breaks mirror symmetry!)
    lake[27:33, 12:16] = True       # SW quiet reed cove
    lake[26:33, 31:36] = False      # Broad SE dry rocky shore bench
    # Carve Central Reflection Islet (`x=19..29, y=20..29`) suspended in the mirror basin!
    lake[20:30, 19:30] = False
    lake &= (~m.cliff) & (m.ht == 1)
    P6A._paint_auto_mask(m, lake, 'Still water snow', 'reborn', cls_char='w')
    m.ht[lake] = 0

    # --- 3. Quiet Packed-Snow Lakeside Jetty & Frozen-Moment Village Walk ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[33:46, 21:28] = True       # South Gorge Approach (`(24, 41)` & `(24, 45)` spotless!)
    road_mask[33:39, 8:39] = True        # South Lakeside Jetty Promenade
    road_mask[21:37, 7:12] = True        # West Frozen Cottage Lane
    road_mask[21:37, 34:41] = True       # East Overlook Approach Meadow-Lane
    road_mask[21:29, 20:29] = True       # Central Reflection Islet Terrace
    road_mask[14:21, 38:44] = True       # Elevated NE Overlook Terrace (Trainer Runa!)

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = pck_t
                m.L[1, y, x] = 0

    # Twin Timber Reflection Bridges linking South Jetty & West Village Lane onto the Central Reflection Islet!
    bridges = [
        P6A._paint_bridge_v(m, 23, 25, 29, 33, style='fw'),
        P6A._paint_bridge_h(m, 11, 19, 24, 26, style='fw'),
    ]

    # --- 4. Wild Bleed Snowy Tall-Grass Glades (`K.SNOW_TALL` triggering `[728] Land,25`!) ---
    grass_rects = [
        (8, 39, 19, 44), (30, 40, 40, 43),
        (35, 27, 41, 33), (8, 17, 11, 21),
    ]
    _snow_t = K.SNOW_TALL[0] if isinstance(K.SNOW_TALL, (list, tuple)) else K.SNOW_TALL
    _paint_grass_patches(m, grass_rects, tile=_snow_t)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. ICONIC SETPIECE: The Stopped Waterfall (`fw_fall`), Frozen-Moment Village & Reflection Shrine! ---
    bldgs = []
    # MONUMENTAL STOPPED WATERFALL hanging frozen in mid-fall down the north 5-row cliff (`x=19..26, y=10..14`)!
    P6A._stamp_into(m, W, H, 'fw_fall', 19, 10, solid=True, top_rows=4)
    P6A._stamp_into(m, W, H, 'fw_fall', 23, 10, solid=True, top_rows=4)
    # Quiet Nordic lakeside huts frozen mid-moment (`wb_hut`, `wb_smoke`, moored `hb_boat2` & `pf_seastack`!)
    P6A._stamp_into(m, W, H, 'wb_hut', 8, 28, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_smoke', 33, 33, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_boat2', 14, 33, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_seastack', 13, 17, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_seastack2', 30, 18, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_seastack', 13, 28, solid=True, top_rows=2)

    for nm, px, py in (
        ('pf_shrine', 23, 21),       # Central Reflection Islet Echo Shrine (`S864`, base 23,23!)
        ('cr_clear_t', 17, 13), ('cr_clear_t', 27, 13),
        ('cr_blue_t', 20, 22), ('cr_blue_t', 27, 23),
        ('cr_teal_t', 20, 28), ('cr_teal_t', 28, 27),
        ('fw_rack', 11, 35), ('fw_wood', 13, 32), ('fw_sled', 15, 36), ('hb_crates4', 32, 30),
        ('pf_lantern', 21, 34), ('pf_lantern', 27, 35),
        ('pf_lantern', 21, 28), ('pf_lantern', 27, 28),
        ('pf_signpost', 21, 38),     # Stillwater Field Notes Plaque (base 21,39!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Dense 3–4 Row Asymmetric Perimeter Pines & Frosted Boulders (ZERO `nt_stump_big`!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:8, 0:16] = True
    canopy_mask[0:9, 31:48] = True
    canopy_mask[:, 0:7] = True
    canopy_mask[:, 42:48] = True
    canopy_mask[40:46, 0:20] = True
    canopy_mask[41:46, 29:48] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[38:46, 20:29] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('kf_tree', 'nt_pine_blue', 'pf_g_tree2_ice', 'fw_stone'), count=75)

    _dress_snow_clean(m, W, H, rng, road_mask,
                      exclude_rects=[(21, 40, 27, 45), (21, 21, 27, 27)],
                      road_prob=0.78, canopy_stack_prob=0.95)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_protected(Lr, TID_SNOW, (24, 41), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [(24, 41), (24, 45), (24, 34), (24, 25), (24, 24), (40, 26), (40, 17)]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SNOW,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [728 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 720 Warp, Field Notes, Stopped Waterfall Relic (S864), Frozen Shades & Trainer Runa! ---
    E = []
    P6A._warp_strip(E, "South Gorge to The Thane's Sled-Road", [(x, 45) for x in range(22, 27)], 720, 34, 3, 'down', se='Door exit')

    # HERO SETPIECE: Suspended-Moment Echo Shrine (`S864` -> `PRISMSCALE` + `ICESTONE`)
    echo_rb = (
        f'if $game_switches[{S_STILLWATER_ECHO_728}]\n'
        '  pbMessage(_INTL("Across the mirror basin, the towering waterfall hangs utterly motionless — not ice, only water moving infinitesimally slowly inside itself."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 85, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(170, 230, 255, 170), 16)\n'
        '  pbMessage(_INTL("FIELD NOTES: \'STILLWATER — BLEED. Not frozen. Stopped. Like the Fixed. The water\'s still moving, just very, very slowly, inside itself.\'"))\n'
        '  pbMessage(_INTL("Resting atop the islet shrine in a drop of unfallen spray gleam a Prism Scale and an Ice Stone!"))\n'
        '  pbReceiveItem(:PRISMSCALE)\n'
        '  pbReceiveItem(:ICESTONE)\n'
        f'  $game_switches[{S_STILLWATER_ECHO_728}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Stopped-Waterfall Echo Shrine', 'at': [24, 23],
              'pages': [{'trigger': 'action', 'commands': [{'script': echo_rb}]}]})

    # Motionless Frozen-Moment Bleed Villagers (`opacity=175` — town frozen mid-moment!)
    E.append(P6A._npc('Stillwater Fisher (Suspended)', (17, 35), 'NPC 18', 'up', [
        '(A lakeside fisherman stands mid-step with one hand reaching toward a moored skiff. Neither his breath nor his scarf moves in the Stillwater hush.)',
    ], opacity=175))
    E.append(P6A._npc('Stillwater Weaver (Suspended)', (10, 34), 'NPC 08', 'right', [
        '(Her fingers hold a wooden shuttle halfway through a net-knot. A bead of meltwater hangs unfalling from the eaves overhead.)',
    ], opacity=175))
    E.append(P6A._follower('Suspended Cryogonal', (24, 26), 'CRYOGONAL', 'down',
                           'A luminous Cryogonal hovers unblinking above the reflection islet, refracting the stopped waterfall into pale blue rings.'))

    # CANONICAL VERIFIED PBS TRAINER (# Map 728 Stillwater): [CHANNELER, Runa]!
    E.append(_trainer_ev(
        'Bleed-Watcher Runa', (41, 18), 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Runa',
        'Listen closely to the falls. Not a splash, not a crack — just a single breath held for thirty years. Stand still and face me.',
        'Not frozen. Stopped. I wish I had.',
        field='BLEED', sight=3,
    ))

    # Field Notes Plaque & Collectibles
    E.append(P6A._sign('Stillwater Field Notes Plaque', (21, 39),
                       'STILLWATER — BLEED BASIN\n"Not frozen. Stopped. Like the Fixed. The water\'s still moving, just very, very slowly, inside itself."'))
    E.append(P6A._item_ball((10, 22), 'NEVERMELTICE'))
    E.append(P6A._hidden_item((38, 15), 'STARPIECE'))

    P6A._seal_cells(Lr, TID_SNOW, [(21, 39)])
    _assert_no_stump_big(Lr, '728 Stillwater')
    _verify_no_walkable_water(Lr, TID_SNOW, '728 Stillwater', bridges=bridges)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(24, 41), label='728 Stillwater',
        check_rubric=True, outdoor=True,
        must_be_clear=[(24, 41), (24, 45), (24, 34), (24, 25), (40, 26), (40, 18)],
    )

    spec = {
        'id': 728,
        'name': 'Stillwater',
        'parent': 720,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Wind - Isenmar', 'bgs_volume': 35},
        'field': 'BLEED',
        'tone': [-14, -4, 18, 22],
        'fog': {'name': 'prismfall_glass', 'opacity': 34, 'blend': 1, 'zoom': 185, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': False,
            'MapPosition': POS_728,
            'BattleBack': 'snow',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(728, Lr, spec, '728_stillwater.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_stillwater_anchorhold.py (Batch 6I): 728 Stillwater (48x46, TS 52, :BLEED, Stopped Waterfall & Runa).\n')
    return Lr


# =================================================================================================
# 10. MAP 730 — ANCHORHOLD (68x60, TS 52 PF Rejuv Snow, Glacier Airship Harbor Town, :SNOWY_MOUNTAIN)
#     LIVE WARPS:
#       - South Glacier Gate (30..34, 59)  <-> 721 The Mast Glacier (36, 3, down)
#       - PC Door `T730_PC`  (18, 34)      <-> 731 Anchorhold PC (10, 14, up) [`HealingSpot: [730, 18, 35]`]
#       - Gale Post Boarding Pier (28, 16) <-> 732 The Tetherline (8, 34, right) ["LARCH SPEAKS TONIGHT"!]
# =================================================================================================
def build_730():
    """Anchorhold: 68x60 cliff-moored glacier airship harbor town where Isenmar anchor-smiths meet
    Skyreach pilots! Features 5-row glacier rim cliffs separating Lower Harbor-Town & Anchor-Smithy
    from the Elevated North Airship Mooring Rim (`lm_airship`, `lm_mast`, `pf_anchor`, `hb_crane`,
    `Followers/PELIPPER`), `T730_PC` -> 731 (`21x16` PC), Canon Ch11 Close "LARCH SPEAKS TONIGHT"
    boarding cutscene & Airship Shuttle -> 732 The Tetherline, and Canon Trial `ZE_COURIER` ("Cut Loose")
    awarding EventMon **Klefki Lv 50 (`PRANKSTER`)**!"""
    W, H = 68, 60
    rng = random.Random(73001)
    kdict = {1: 'shs4_i6', 2: 'shs5_i6', 'default': 'shs5_i6'}
    m = K.RMap(W, H, TID_SNOW, seed=73001, water='Still water snow', kit=kdict,
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('KristilineDirt', 'rejuvenation'),
        'p': ('Packed Snow', 'pf'),
    }

    # --- 1. Two-Tier Glacier Airship Harbor: Elevated North Mooring Rim (`ht=2`) + Lower Town Square (`ht=1`) ---
    m.ht[:] = 1
    m.ht[0:22, :] = 2                 # Elevated North Airship Mooring Rim (`ylip=21 -> 5-row cliff y=22..26!`)
    # Carve sculpted twin Mooring Pier Promontories overlooking the Northern Glacier Fjord (`y=0..10`)!
    m.ht[18:22, 0:8] = 1
    m.ht[18:22, 60:68] = 1

    # Twin Grand 5-Row Harbor Mooring Stairs (`ht=2 -> ht=1`, `ylip=21 -> lands y=26`!)
    m.stairs(24, 21, w=6, n=5, c='p')   # West-Center Gale Post Boarding Stair (`x=24..29`)
    m.stairs(44, 21, w=6, n=5, c='p')   # East Wren's Folly & Smithy Mooring Stair (`x=44..49`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Northern Glacial Mooring Fjord & Sheltered Harbor Ice-Cove (0 walkable water!) ---
    sea_shall = np.zeros((H, W), dtype=bool)
    sea_deep = np.zeros((H, W), dtype=bool)
    # Deep open glacial sea along north rim (`y=0..8`), leaving twin projecting Airship Piers (`x=18..36` & `x=44..58`)!
    sea_shall[0:11, :] = True
    sea_deep[0:7, :] = True
    sea_shall[7:12, 18:37] = False     # Projecting Gale Post Main Mooring Pier (`"LARCH SPEAKS TONIGHT"`!)
    sea_deep[7:12, 18:37] = False
    sea_shall[7:12, 44:59] = False     # Projecting East Smugglers' Berth (`Wren's Folly` / `ZE_COURIER`!)
    sea_deep[7:12, 44:59] = False
    # Scenic SW Ice-Pond beside Town Entry (`x=7..16, y=49..55`)
    sea_shall[49:55, 7:16] = True
    sea_shall &= (~m.cliff)
    sea_deep &= (~m.cliff)
    P6A._paint_auto_mask(m, sea_shall, 'Still water snow', 'reborn', cls_char='w')
    P6A._paint_auto_mask(m, sea_deep, 'Sea deep', 'rejuvenation', cls_char='W')
    m.ht[sea_shall | sea_deep] = 0

    # --- 3. Harbor-Town Snow & Cobble Streets ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[42:60, 29:37] = True       # South Glacier Gate Approach (`(32, 55)` & `(32, 59)` spotless!)
    road_mask[51:60, 30:41] = True       # Flared South Glacier Gate Mouth matching full x=30..40 exit strip!
    road_mask[35:45, 13:55] = True       # Central Harbor Square & Anchor-Smithy Street
    road_mask[26:37, 13:55] = True       # Upper Town Terrace (PC Door `(18, 34)` + Smithy + Stairs!)
    road_mask[11:22, 14:58] = True       # Elevated North Airship Mooring Rim Promenade
    road_mask[7:14, 19:36] = True        # Main Gale Post Mooring Pier Deck (`(28, 13)`!)
    road_mask[7:14, 45:58] = True        # East Wren's Folly Mooring Pier Deck (`(52, 13)`!)

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'W'):
                continue
            if road_mask[y, x]:
                # Warm packed dirt around the roaring Anchor-Smithy Forge & Center Square!
                is_square = (25 <= x <= 43 and 36 <= y <= 43) or (42 <= x <= 53 and 34 <= y <= 39)
                m.L[0, y, x] = drt_t if is_square else pck_t
                m.L[1, y, x] = 0

    # --- 4. Hero Architecture: PC (`wb_pc`), Pilot Guild, Anchor-Smithy, Moored Airships & Iron Masts! ---
    bldgs = []
    # 1. ANCHORHOLD POKÉMON CENTER (`wb_pc` 9x6 at `(14, 29)` -> exact door `(18, 34)` `T730_PC`, `HealingSpot: [730, 18, 35]`!)
    P6A._stamp_into(m, W, H, 'wb_pc', 14, 29, solid=True, top_rows=2, record_bldg=bldgs)
    # 2. Pilots' Harbourmaster Longhouse (`wb_long2` 8x6 at `(29, 29)`)
    P6A._stamp_into(m, W, H, 'wb_long2', 29, 29, solid=True, top_rows=2, record_bldg=bldgs)
    # 3. THE ANCHOR-SMITHY (`wb_smoke` 7x6 at `(44, 29)` — `ZE_COURIER` Pilot stands right outside!)
    P6A._stamp_into(m, W, H, 'wb_smoke', 44, 29, solid=True, top_rows=2, record_bldg=bldgs)
    # 4. Anchorhold Supply & Cordage Hall (`wb_short` 6x6 at `(48, 41)`) + Storm-Forecaster Hut (`wb_hut` 5x5 at `(14, 41)`)
    P6A._stamp_into(m, W, H, 'wb_short', 48, 41, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_hut', 14, 41, solid=True, top_rows=2, record_bldg=bldgs)

    # HERO NORTH RIM LANDMARKS: Moored Skyreach Airships (`lm_airship`), Iron Mooring Masts (`lm_mast`),
    # Giant Ice-Anchors (`pf_anchor`) & Cargo Cranes (`hb_crane`)!
    P6A._stamp_into(m, W, H, 'lm_airship', 24, 5, solid=True, top_rows=1)    # Gale Post Mail-Ship ("LARCH SPEAKS TONIGHT"!)
    P6A._stamp_into(m, W, H, 'lm_airship', 49, 5, solid=True, top_rows=1)    # Airship "Wren's Folly" (ZE_COURIER!)
    P6A._stamp_into(m, W, H, 'lm_airship', 9, 4, solid=True, top_rows=1)     # West Patrol Sloop hovering over sea!
    for mx, my in ((19, 8), (34, 8), (45, 8), (56, 8), (14, 15), (57, 15)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3)
    for ax, ay in ((21, 13), (33, 13), (47, 13), (54, 13), (42, 35)):
        P6A._stamp_into(m, W, H, 'pf_anchor', ax, ay, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'hb_crane', 38, 12, solid=True, top_rows=3)
    # Dramatic sea-ice stacks in northern mooring fjord (breaks bare water & lowers mirror!)
    for nm, sx, sy in (
        ('pf_seastack', 3, 2), ('pf_seastack2', 14, 3), ('pf_seastack', 39, 3),
        ('pf_seastack2', 61, 4), ('pf_seastack', 11, 50),
    ):
        P6A._stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2)

    brazier_coords = [
        (24, 35), (43, 36), (51, 36), (29, 49), (36, 49),
        (23, 19), (31, 19), (43, 19), (51, 19), (33, 40),
    ]
    for nm, px, py in (
        ('pf_pcsign', 23, 33),       # Right beside wb_pc! (base 23,34)
        ('pf_signpost', 28, 52),     # Anchorhold Welcome Sign (base 28,53!)
        ('pf_signpost', 26, 12),     # "LARCH SPEAKS TONIGHT" Banner Post (base 26,13!)
        ('pf_signpost', 36, 36),     # Anchorhold Trials Notice Board (base 36,37!)
        ('hb_crates4', 22, 10), ('hb_boxes', 31, 10), ('hb_barrel', 20, 17), ('hb_boxes2', 52, 17),
        ('hb_crates4', 49, 11), ('fw_sled', 22, 47), ('fw_sled', 40, 46), ('fw_wood', 41, 33),
        ('fw_rack', 16, 47), ('hb_crates4', 25, 44),
        ('fw_ban_i', 29, 55), ('fw_ban_i', 41, 55),
        ('pf_lantern', 17, 36), ('pf_lantern', 32, 36),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Dense 3–4 Row Asymmetric Perimeter Spruce Canopy (clean 2x3 pines — ZERO 4x6 box clipping or cliff-face straddling!)
    cliff_buf = m.cliff.copy()
    for dy in range(-2, 3):
        for dx in range(-1, 2):
            shifted = np.zeros_like(m.cliff)
            sy0, sy1 = max(0, dy), min(H, H + dy)
            sx0, sx1 = max(0, dx), min(W, W + dx)
            shifted[sy0:sy1, sx0:sx1] = m.cliff[sy0 - dy:sy1 - dy, sx0 - dx:sx1 - dx]
            cliff_buf |= shifted
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[:, 0:9] = True
    canopy_mask[:, 59:68] = True
    canopy_mask[52:54, 0:28] = True
    canopy_mask[52:54, 42:68] = True
    canopy_mask[22:29, 0:13] = True
    canopy_mask[22:29, 55:68] = True
    canopy_mask &= (~road_mask) & (~cliff_buf) & (m.ht >= 1)
    canopy_mask[50:60, 27:42] = False
    canopy_mask[54:60, :] = False     # South rim (y=54..59) gets explicit non-overlapping pine rows below!
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('tr_pine', 'tr_pine2', 'nt_pine_blue'), step_x=2, step_y=3)

    open_mask = (m.ht >= 1) & (~cliff_buf) & (~road_mask) & (~canopy_mask) & (m.cls != 'w') & (m.cls != 'W')
    open_mask[54:60, :] = False       # Keep y=54..59 free of random scatter so south rim trees never collide
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('tr_pine', 'tr_pine2', 'nt_pine_blue', 'fw_stone'), count=95)

    _dress_snow_clean(m, W, H, rng, road_mask,
                      exclude_rects=[(29, 54, 41, 59), (16, 34, 21, 37), (26, 11, 31, 15), (50, 11, 55, 15)],
                      road_prob=0.80, canopy_stack_prob=0.95)

    # Seal Anchorhold south border (y=54..59) outside the x=30..40 South Glacier Gate strip using
    # complete, non-overlapping 2x3 spruce pines (ZERO severed tips, ZERO double-stacked runestones, 0 openedge!):
    pine_pool = ('tr_pine', 'tr_pine2', 'nt_pine_blue')
    # Back staggered pine row (y=54..56, clears Welcome Sign (28,53), West Banner (29,55) & East Banner (41,55)):
    for idx, sx in enumerate(range(1, 26, 2)):
        if not m.taken[54:57, sx:sx + 2].any() and not (m.cls[54:57, sx:sx + 2] == 'w').any():
            P6A._stamp_into(m, W, H, pine_pool[(idx + 1) % 3], sx, 54, solid=True, top_rows=2)
    for idx, sx in enumerate(range(43, 66, 2)):
        if not m.taken[54:57, sx:sx + 2].any() and not (m.cls[54:57, sx:sx + 2] == 'w').any():
            P6A._stamp_into(m, W, H, pine_pool[(idx + 2) % 3], sx, 54, solid=True, top_rows=2)
    # Front solid border pine row (y=57..59 -> impassable trunks land squarely on y=59 across x=0..29 and x=41..66!):
    for idx, sx in enumerate(range(0, 30, 2)):
        P6A._stamp_into(m, W, H, pine_pool[idx % 3], sx, 57, solid=True, top_rows=2)
    for idx, sx in enumerate(range(41, 67, 2)):
        P6A._stamp_into(m, W, H, pine_pool[(idx + 1) % 3], sx, 57, solid=True, top_rows=2)
    # Single complete 1x2 glacial runestone (y=58..59) sealing the lone rightmost column x=67 cleanly:
    P6A._stamp_into(m, W, H, 'fw_stone', 67, 58, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    _seal_cutoff_protected(Lr, TID_SNOW, (32, 55), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [
        (32, 55), (32, 59), (18, 35), (18, 34),
        (27, 26), (27, 20), (28, 14), (28, 16),
        (47, 26), (47, 20), (52, 13), (47, 36),
    ]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_SNOW,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    print(f'  [730 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 5. Events: Warps (721, 731 PC, 732 Airship), "LARCH SPEAKS TONIGHT", ZE_COURIER Klefki & Townsfolk! ---
    E = []
    # Live South Glacier Gate -> 721 The Mast Glacier (36, 3, down)
    P6A._warp_strip(E, 'South Glacier Gate to The Mast Glacier', [(x, 59) for x in range(30, 35)], 721, 36, 3, 'down', se='Door exit')
    # Live Door -> 731 Anchorhold Pokémon Center (`T730_PC`)
    E.append({'type': 'door', 'name': 'Anchorhold PC Door', 'at': [18, 34], 'link': 'T730_PC', 'arrive': [18, 35, 'down']})

    # CANON CH11 FINALE: "LARCH SPEAKS TONIGHT" & GALE POST AIRSHIP SHUTTLE -> `732 The Tetherline`!
    board_rb = (
        'pbMessage(_INTL("Overhead, a long red banner cracks violently in the glacier wind: \'LARCH SPEAKS TONIGHT.\'"))\n'
        f'if !$game_switches[{S_LARCH_BOARDED_730}]\n'
        '  pbMessage(_INTL("Gale Post Loader: All of it! Every sack! Captain wants us over Skyreach by dark!"))\n'
        '  pbMessage(_INTL("Gale Post Loader: Wait — you\'re the one with no colour! The Professor\'s lot! Captain Gale said if you turned up to put you straight aboard. She didn\'t say why. She never says why."))\n'
        'else\n'
        '  pbMessage(_INTL("Gale Post Loader: Ready for another run across the clouds to Skyreach\'s Tetherline?"))\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Board the Gale Post mail-ship bound for The Tetherline (732)?"))\n'
        f'  if !$game_switches[{S_LARCH_BOARDED_730}]\n'
        f'    $game_switches[{S_LARCH_BOARDED_730}] = true\n'
        f'    $game_variables[{V_CH11_STEP}] = 10 if $game_variables[{V_CH11_STEP}] < 10\n'
        f'    $game_variables[{V_STORY_CHAPTER}] = 12 if $game_variables[{V_STORY_CHAPTER}] < 12\n'
        '    pbSEPlay("Door exit", 85, 100) rescue nil\n'
        '    pbMessage(_INTL("The mail-ship slips its iron mooring. Anchorhold falls away, and the Mast Glacier spreads out below like a white sheet with folds in it."))\n'
        '    pbMessage(_INTL("East, Isenmar\'s host marches along its frozen road toward Skaldfast. South, over Ossaria\'s dunes and Elowen\'s forest, rises the white ring of the Crownwall."))\n'
        '    pbMessage(_INTL("Captain\'s Mate: Directorate\'s searching the upper docks — Captain Gale says we moor low on the Tetherline, and you climb the Cloudstair!"))\n'
        '  end\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 732\n'
        '    $game_temp.player_new_x = 8\n'
        '    $game_temp.player_new_y = 34\n'
        '    $game_temp.player_new_direction = 6\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Gale Post Loader (Airship to 732)', 'at': [28, 12],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': board_rb}]}],
    })
    E.append(P6A._sign('LARCH SPEAKS TONIGHT Banner', (26, 13),
                       "RED GALE POST BANNER: 'LARCH SPEAKS TONIGHT.'\nSpeak with the Gale Post Loader on the pier to board for Skyreach's Tetherline!"))

    # CANON TRIAL QUEST `ZE_COURIER` ("Cut Loose") + EVENTMON `ZE_KLEFKI` (Lv 50 `PRANKSTER`)!
    smithy_pilot_rb = (
        f'if $game_switches[{S_CUT_LOOSE_DONE_730}]\n'
        '  pbMessage(_INTL("Anchor-Smithy Pilot: The Wren\'s Folly made it clean past the storm-wall! Nothing beats a clean cut-loose."))\n'
        f'elsif $game_switches[{S_CUT_LOOSE_START_730}]\n'
        '  pbMessage(_INTL("Anchor-Smithy Pilot: Hurry up the East Mooring Stair to the Wren\'s Folly before the Meridian embargo inspectors finish boarding! Don\'t let that key-ring jingle too loud!"))\n'
        'elsif !$player || $player.badge_count < 10\n'
        '  pbMessage(_INTL("Anchor-Smithy Pilot: Meridian\'s embargo inspectors are combing every hull on the east berth. Come back once you\'ve earned Isenmar\'s tenth Warden Seal — I\'ll have a delivery job for you."))\n'
        'else\n'
        '  pbMessage(_INTL("Anchor-Smithy Pilot (lowering his goggles): Psst — you\'re the trainer with ten badges. Meridian\'s inspectors are about to board the mail-smuggler \'Wren\'s Folly\' up on the East Pier."))\n'
        '  pbMessage(_INTL("Anchor-Smithy Pilot: Carry this sealed brass key-ring up to Captain Soren on the East Pier before they lock the chains! ...Careful, it jingles by itself."))\n'
        '  pbSEPlay("Item get", 80, 100) rescue nil\n'
        f'  $game_switches[{S_CUT_LOOSE_START_730}] = true\n'
        '  pbMessage(_INTL("QUEST STARTED — CUT LOOSE (ZE_COURIER): Deliver the self-jingling sealed key-ring to the Wren\'s Folly on Anchorhold\'s East Mooring Pier!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Anchor-Smithy Pilot (ZE_COURIER)', 'at': [46, 36],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': smithy_pilot_rb}]}],
    })

    wren_inspect_rb = (
        f'if $game_switches[{S_CUT_LOOSE_DONE_730}]\n'
        '  pbMessage(_INTL("Wren\'s Folly Berth: Only a snapped iron ice-anchor chain sways over the glacier shelf — the ship slipped clean into the clouds."))\n'
        f'elsif !$game_switches[{S_CUT_LOOSE_START_730}]\n'
        '  pbMessage(_INTL("Meridian Embargo Inspector: Step back from the Wren\'s Folly berth! All cargo off the Mast Glacier is subject to Accord embargo inspection."))\n'
        'else\n'
        '  pbMessage(_INTL("Meridian Embargo Inspector: Halt! By Accord Embargo Warrant, declare every piece of sky-freight in your pack — wait. What\'s that jingling sound?"))\n'
        '  c = pbMessage(_INTL("The sealed key-ring trembles inside your coat! What do you show the inspectors?"), [_INTL("Hide the key-ring in your bag (Cut Loose!)"), _INTL("Hand the key-ring to Meridian")], 0)\n'
        f'  $game_switches[{S_CUT_LOOSE_DONE_730}] = true\n'
        '  if c == 0\n'
        '    Pokemon.play_cry(:KLEFKI, 0, 90, 100) rescue nil\n'
        '    pbMessage(_INTL("You clamp your hand over the coat pocket and flash an empty supply manifest! While the inspectors argue, the Wren\'s Folly hacks its mooring rope and rises into the gale!"))\n'
        '    pbMessage(_INTL("Out of your pocket pops the \'key-ring\' — a bright-eyed KLEFKI! With the Wren\'s Folly gone, it happily hooks its ring onto your bag instead!"))\n'
        '    pkmn = Pokemon.new(:KLEFKI, 50)\n'
        '    pkmn.ability = :PRANKSTER\n'
        '    pkmn.calc_stats\n'
        '    pbAddPokemon(pkmn)\n'
        '    pbMessage(_INTL("QUEST COMPLETE — CUT LOOSE (ZE_COURIER)! Prankster Klefki (Lv 50) joined your team!"))\n'
        '  else\n'
        '    pbMessage(_INTL("You turn over the sealed key-ring. The embargo inspectors impound the ignition keys and log a formal Meridian commendation in your name."))\n'
        '    pbReceiveItem(:NUGGET)\n'
        '    pbReceiveItem(:FULLRESTORE)\n'
        '    pbMessage(_INTL("QUEST COMPLETE — CUT LOOSE (ZE_COURIER, Meridian Embargo Branch)!"))\n'
        '  end\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Embargo Inspector (Wren\'s Folly)', 'at': [52, 12],
        'pages': [{'graphic': {'sprite': 'NPC 21', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': wren_inspect_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Jingling Klefki (ZE_COURIER Preview)', 'at': [53, 12],
        'pages': [
            {'graphic': {'sprite': 'Followers/KLEFKI', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': ['A mischievous Klefki hovers just beneath the Wren\'s Folly gangplank, chiming softly like brass ship keys!']},
            {'cond': {'switch': S_CUT_LOOSE_DONE_730}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # LIVE TRIALS NOTICE BOARD (`pf_trial_board(:ZENITH)` & `pf_trial_board(:ISENMAR)`!)
    board_rb = (
        'pbMessage(_INTL("ANCHORHOLD MOORING & TRIALS BOARD — Where Isenmar\'s Tally meets Zenith\'s Prize Exchange."))\n'
        'c = pbMessage(_INTL("Which guild ledger would you like to inspect?"), [_INTL("Zenith Prize Exchange"), _INTL("Isenmar Great Tally"), _INTL("Leave")], 3)\n'
        'if c == 0\n'
        '  (pf_trial_board(:ZENITH) rescue pbMessage(_INTL("Zenith Prize Exchange: Speak with the pilot outside the Anchor-Smithy about \'Cut Loose\'!")))\n'
        'elsif c == 1\n'
        '  (pf_trial_board(:ISENMAR) rescue pbMessage(_INTL("Isenmar Great Tally: Keep your ice-anchors forged tight before the night sled-convoys depart.")))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Anchorhold Trials Notice Board', 'at': [36, 37],
              'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]})

    # Harbor Townsfolk, Night Sled-Convoy Staging, Perched Pelipper & Signs!
    E.append(P6A._npc('Master Anchor-Smith', (42, 37), 'NPC 10', 'down', [
        'Anchor-Smith: Skyreach makes the hulls, and Isenmar forges the iron anchors that keep \'em from blowing straight into Ashkaar!',
        'Anchor-Smith: My lad by the forge chimney has a quiet job if you\'ve got ten badges and quick fingers.',
    ]))
    E.append(P6A._npc('Storm Forecaster', (17, 47), 'NPC 14', 'right', [
        'Forecaster: Barometer\'s falling three points an hour over the Mast Glacier. If you\'re crossing to Skyreach, catch the Gale Post boat before midnight!',
    ]))
    E.append(P6A._npc('Night Convoy Quartermaster', (25, 48), 'trainer_ISENMAR_SOLDIER_F', 'right', [
        'Quartermaster: Once dark falls, our sled-convoys run supply chains east over the glacier to Skaldfast while Ashkaar dragon scouts circle high above the mist.',
    ]))
    E.append(P6A._npc('Harbor Supply Peddler', (51, 47), 'NPC 08', 'left', [
        'Peddler: Cordage, frost-grease, brass pitons for the Cloudstair — Anchorhold sells whatever keeps people tied to solid rock!',
    ]))
    E.append(P6A._follower('Pier Pelipper W', (24, 10), 'PELIPPER', 'down',
                           'A Gale Post Pelipper grips the frozen rail with a wax-sealed mail pouch tucked neatly inside its bill!'))
    E.append(P6A._follower('Pier Pelipper E', (32, 10), 'PELIPPER', 'down',
                           'Another Pelipper honks loudly toward the southern clouds, eager for the signal to cast off!'))
    E.append(P6A._sign('Anchorhold Town Sign', (28, 53),
                       'ANCHORHOLD — Borderland Glacier Airship Anchorage.\n"Iron masts sunk in living ice. Mooring rights paid in coin or storm-charts."'))
    E.append(P6A._sign('Anchorhold PC Sign', (23, 34),
                       'ANCHORHOLD POKÉMON CENTER — Warmth, Healing & Storm-Forecast Barometer inside.'))
    E.append(P6A._item_ball((14, 17), 'QUICKBALL'))
    E.append(P6A._hidden_item((57, 45), 'STARDUST'))

    P6A._seal_cells(Lr, TID_SNOW, [(28, 53), (23, 34), (26, 13), (36, 37)] + brazier_coords)
    _assert_no_stump_big(Lr, '730 Anchorhold')
    _verify_no_walkable_water(Lr, TID_SNOW, '730 Anchorhold', bridges=[])
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(32, 55), label='730 Anchorhold',
        check_rubric=True, outdoor=True,
        must_be_clear=[(32, 55), (32, 59), (18, 35), (27, 26), (27, 20), (28, 13), (47, 26), (47, 20), (52, 13)],
    )

    spec = {
        'id': 730,
        'name': 'Anchorhold',
        'parent': 721,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Isenmar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-4, 0, 10, 4],
        'fog': {'name': 'prismfall_seamist', 'opacity': 20, 'blend': 1, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'HealingSpot': ANCHORHOLD_HEAL_SPOT,
            'MapPosition': POS_730,
            'BattleBack': 'snow',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(730, Lr, spec, '730_anchorhold.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_stillwater_anchorhold.py (Batch 6I): 730 Anchorhold (68x60, TS 52, T730_PC -> 731, ZE_COURIER Klefki, Airship -> 732).\n')
    return Lr


# =================================================================================================
# 11. MAP 731 — ANCHORHOLD POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Maritime/Nordic Refuge!)
# =================================================================================================
def build_731():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Maritime/Nordic Airship-Harbor Refuge (0px black void at arrival `(10, 10)`!):
      - 3-tile vaulted cedar-and-ironstone pilaster back wall (`ebbmouth`/`rimeholt` maritime-Nordic fusion!),
        lancet harbor windows, gold maritime tapestries, wall clock & brass harbor lamps!
      - Value-separated warm ship-deck oak parquet West Pilot Hearth Lounge + cool `ALPINE_SLATE` East
        Storm-Forecast & Airship-Chart Wing + pale travertine diamond Healing Dais & vestibule!
      - Plush `NORDIC_RUG_4` wing carpets + warm `BROWN_WOVEN_RUG` central runner!
      - 7-wide unobstructed `wood` Healing Sanctuary (`counter_xs: 7..13, counter_y: 5`), roaring forge hearth
        & hot-tea kettle lounge (free rest!), East Storm-Forecast Monitor, Nautical Chart Table, World Globe,
        Indoor Winter Fir, Anchorhold Embargo & Wardens' Circular Board, automatic TS 34 cast shadows, **0px void**!"""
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
    cfg['tone'] = [4, 2, -2, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Warm Ship-Deck Oak Parquet West Wing + Cool Alpine Slate Chart Wing + Travertine Dais!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 14, 6, 19, 12, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Plush Maritime/Nordic Carpets + Central Boarding Runner!
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.NORDIC_RUG_4, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.NORDIC_RUG_4, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Maritime/Nordic Back Wall
    PCK._put_grid_force(L, PCK.GLASS_WIN_L, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GLASS_WIN_R, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # 7-Wide Unobstructed Honey-Oak Healing Sanctuary
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'wood', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='parlor')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Roaring Anchor-Forge Hearth & Hot-Tea Pilots' Rest Lounge!
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.NORDIC_RUG_4[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.NORDIC_RUG_4[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Airship Mooring Chart Table, World Globe, Indoor Fir & Embargo/Wardens' Circular Board!
    PCK._put_grid_force(L, PCK.CHART_TABLE, 16, 4, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.WORLD_GLOBE, 18, 4)
    PCK._put_grid_force(L, PCK.INDOOR_TREE_3X3, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.BOOKCASE_LOW, 16, 10, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("ANCHORHOLD BAROMETER & SKYREACH AIR-LEG MONITOR:"))\n'
        'pbMessage(_INTL("\'Mast Glacier Squalls: Moderate. Gale Post Mail-Ship Departure: TONIGHT. Mandate Curfew Active on Skyreach Upper Docks — Moor Low on Tetherline.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("ANCHORHOLD HARBOR & WARDENS\' CIRCULAR:"))\n'
        'pbMessage(_INTL("GALE POST NOTICE: \'LARCH SPEAKS TONIGHT. Mail sacks load on the North-Center Mooring Pier at dusk.\'"))\n'
        'pbMessage(_INTL("EBBMOUTH DISPATCH (Marisol): \'The Ebb runs both ways again. Tell Rimeholt our anchors hold.\'"))\n'
        'pbMessage(_INTL("LOCAL TIP: Ask the pilot outside the Anchor-Smithy about a certain jingling key-ring on the East Berth!"))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Steaming kelp-ginger tea and glowing forge-coals take the glacier chill straight out of your bones. Rest by the pilot hearth?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon are completely rested and ready for the air leg to Skyreach!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T730_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T730_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T730_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Anchorhold Barometer Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': "Anchorhold Circular Board", 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Pilot Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Pilot Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Off-Duty Gale Post Pilot', anc['npc_spots'][0], 'NPC 19', 'right', [
            'Pilot: Half the pilots in here are waiting out the embargo inspectors, and the other half are warming their fingers before flying over the Crownwall.',
        ]),
        P6A._npc('Glacier Cartographer', anc['npc_spots'][1], 'NPC 14', 'left', [
            'Cartographer: Check the storm-chart monitor on the back wall — the Mandate scanner on the door is polite as ever, even out here on the ice!',
        ]),
        P6A._npc('Anchor-Smith Apprentice', anc['npc_spots'][2], 'NPC 08', 'up', [
            'Apprentice: If you board the Gale Post mail-ship up on the north pier, bring warm gear — the Tetherline under Skyreach swings a hundred feet over open clouds!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 731 Anchorhold PC')
    P6A._verify_sprites_exist(events, '731 Anchorhold Pokémon Center')
    P6A._check_ruby_syntax(events, '731 Anchorhold Pokémon Center')

    spec = {
        'id': 731,
        'name': 'Anchorhold Pokémon Center',
        'parent': 730,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': ANCHORHOLD_HEAL_SPOT, 'MapPosition': POS_730},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'ebbmouth',
        '_layout': 'anchorhold_maritime_nordic',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 731 Anchorhold Pokémon Center (21x16)')
    print(f'  [731 Anchorhold PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '731.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '731_anchorhold_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6i_stillwater_anchorhold.py (Batch 6I): 731 Anchorhold Pokémon Center (21x16, TS 34, shadows={n_shadows}, void=0px).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/731.npy')
    return L


# =================================================================================================
# 12. MAP 732 — THE TETHERLINE (130x64, TS 60 PF Rejuv Lumen, Mooring-Cable Sky Route, :STORMFRONT)
#     EXACT INBOUND WARP: 323 Skyreach Lower Gantries (13..16, 47) -> 732 (60, 4, down)
#     LIVE OUTBOUND WARPS:
#       - North Cable Lift         (58..62, 1)   -> 323 Skyreach Lower Gantries (14, 46, up)
#       - West Mooring Airship     (7, 34)       <-> 730 Anchorhold (28, 13, down)
#       - East Cloudstair Foot     (129, 30..34) <-> 724 Cloudstair Lower (3, 48, right)
# =================================================================================================
def build_732():
    """The Tetherline: 130x64 dramatic Zenith sky-gantry highway strung under Skyreach's mooring cables!
    EXACT inbound parity with 323 -> `(60, 4, down)` spotless! Features 4 towering suspended steel-and-rock
    anchor pylons sculpted with 5–6 row cliffs (`lmw5_i6`, `lmw6_i6`) over open Stormfront sky-chasm
    (`lm_deep0..5`), sweeping iron-grate cable walkways, hovering Gale Post airships, Canon Loader beat
    + return shuttle to Anchorhold (730), **Canon Mega Stone `ALTARIANITE`** (`badges >= 10`, visible
    `Object ball` in a cloud-nest on a tether pylon + `Followers/ALTARIA`!), **Canon Secret "Maintenance
    Cradle to a Mast Nobody Uses"** (`S868`), and ALL 3 verified PBS trainers (`Halden`, `Brace`, `Swift`)!"""
    W, H = 130, 64
    rng = random.Random(73201)
    kdict = {1: 'lmw5_i6', 2: 'lmw5_i6', 3: 'lmw6_i6', 'default': 'lmw5_i6'}
    m = K.RMap(W, H, TID_LUMEN, seed=73201, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Four Monumental Suspended Tether-Pylon Islands + North Skyreach Cable Lift Spur (`(60, 4)`!) ---
    m.ht[:] = 0
    # Pylon Island 1 (West Gale Post Mooring Berth, `ht=2`, `x=4..25, y=22..44` — arrival `(8, 34)`!)
    m.ht[22:45, 4:26] = 2
    m.ht[22:25, 4:8] = 0; m.ht[42:45, 4:8] = 0
    m.ht[22:25, 22:26] = 0; m.ht[42:45, 22:26] = 0

    # Pylon Island 2 (Central Main-Cable Hub & North Skyreach Cable Lift Spur!)
    # Elevated North Cable Lift Landing (`ht=3`, `x=54..66, y=1..17` — encloses EXACT `323` arrival `(60, 4)`!)
    # Central Main-Cable Gantry Plaza (`ht=2`, `x=43..78, y=18..43`)
    m.ht[18:44, 43:79] = 2
    m.ht[41:44, 43:47] = 0; m.ht[41:44, 75:79] = 0
    m.ht[1:18, 54:67] = 3
    m.ht[1:4, 54:56] = 0; m.ht[1:4, 65:67] = 0

    # Pylon Island 3 (East Cloud-Nest Pylon & Cloudstair Trailhead, `ht=2`, `x=95..129, y=20..44`)
    # Elevated NE Cloud-Nest Pylon Deck (`ht=3`, `x=101..116, y=14..26` — `ALTARIANITE`!)
    m.ht[20:45, 95:130] = 2
    m.ht[20:23, 95:99] = 0; m.ht[42:45, 95:99] = 0
    m.ht[14:27, 101:117] = 3
    m.ht[14:16, 101:104] = 0; m.ht[14:16, 114:117] = 0

    # Pylon Island 4 (South Uncharted Tether-Mast — Secret Maintenance Cradle Destination, `ht=1`, `x=52..70, y=50..60`!)
    m.ht[50:61, 52:71] = 1
    m.ht[58:61, 52:55] = 0; m.ht[58:61, 68:71] = 0

    # Monumental 6-Row Cable-Lift & Cloud-Nest Stairways!
    m.stairs(58, 17, w=5, n=6)     # North Skyreach Lift 6-Row Grand Stair (`ht=3 -> ht=2`, ylip=17 -> lands y=23!)
    m.stairs(106, 26, w=5, n=6)    # NE Cloud-Nest Pylon 6-Row Grand Stair (`ht=3 -> ht=2`, ylip=26 -> lands y=32!)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Sky-Pylon Masonry over Deep Stormfront Sky-Chasm (`lm_deep0..5`)!
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_iron = [P1('T_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deeps[(x * 5 + y * 3) % 6]
                m.L[1, y, x] = 0; m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]; m.L[1, y, x] = 0
            elif h == 2:
                # Riveted ironstone decks with bright walkway corridors
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if (29 <= y <= 36) else t_iron[(x * 5 + y * 3) % 4]
                m.L[1, y, x] = 0
            else:
                m.L[0, y, x] = t_plaza[(x + y) % 2]; m.L[1, y, x] = 0

    # --- 2. SWEEPING SUSPENDED IRON-GRATE CABLE WALKWAYS SPANNING THE STORMFRONT ABYSS! ---
    bridges = [
        # West Mooring Island -> Central Main-Cable Hub (`x=25..43, y=31..35`)
        P6A._paint_bridge_h(m, 25, 43, 31, 35, style='grate'),
        # Central Main-Cable Hub -> East Cloudstair Pylon (`x=78..95, y=31..35`)
        P6A._paint_bridge_h(m, 78, 95, 31, 35, style='grate'),
        # Aerial Maintenance Cradle Cable-Run South -> Uncharted Tether-Mast (`x=59..62, y=43..50`)!
        P6A._paint_bridge_v(m, 59, 62, 43, 50, style='grate'),
    ]

    # Parallel Heavy Mooring Cables running across the chasm north & south of the walkways (`lm_cable_h` visual!)
    cab_h = P1('lm_cable_h')
    for cy in (29, 37):
        for cx_ in list(range(26, 43)) + list(range(79, 95)):
            m.L[1, cy, cx_] = cab_h

    # --- 3. Hero Setpieces: Towering Mooring Masts, Hovering Airships, Cloud-Nest (`ALTARIANITE`) & Unused Mast! ---
    bldgs = []
    # Towering Cable Gantry Masts & Storm Pylons framing every bridgehead!
    for mx, my in ((21, 25), (45, 25), (75, 25), (97, 25), (55, 5), (64, 5), (102, 16), (114, 16), (60, 52)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3, record_bldg=bldgs)
    for px, py in ((14, 24), (50, 27), (70, 27), (120, 24), (54, 52), (66, 52)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_sun', 106, 17, solid=False, copy_l0=True)   # Cloud-Nest Pylon Crest (`ALTARIANITE`!)
    P6A._stamp_into(m, W, H, 'hb_crane', 10, 24, solid=True, top_rows=3)      # West Gale Post Mooring Crane!

    # Hovering Gale Post & Cargo Airships gliding cleanly through the Stormfront Chasm (`ht == 0`)!
    for ax, ay in ((3, 38), (31, 16), (83, 14), (32, 46), (84, 48), (118, 8)):
        P6A._stamp_into(m, W, H, 'lm_airship', ax, ay, solid=True, top_rows=1)

    brazier_coords = [(12, 36), (57, 10), (63, 10), (57, 36), (65, 36), (124, 29), (124, 36)]
    for nm, px, py in (
        ('lm_arclamp', 18, 30), ('lm_arclamp', 47, 30),
        ('lm_arclamp', 73, 30), ('lm_arclamp', 99, 30),
        ('lm_arclamp', 57, 25), ('lm_arclamp', 64, 25),
        ('lm_arclamp', 122, 31), ('lm_arclamp', 58, 56),
        ('lm_banner', 57, 2), ('lm_banner', 63, 2),
        ('hb_crates4', 10, 29), ('hb_boxes', 16, 37),
        ('lm_monitors', 66, 37),
        ('pf_signpost', 14, 35),     # Tetherline Road Sign (base 14,36!)
        ('pf_signpost', 57, 6),      # North Lower Gantries Lift Sign (base 57,7!)
        ('pf_signpost', 123, 35),    # East Cloudstair Sign (base 123,36!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Clean stonework hairline wear ONLY (ZERO autumn orange leaves lm_wear0 or black storm drains lm_wear2!)
    clean_wear = P1('lm_wear1')
    for y in range(2, H - 2):
        for x in range(4, W - 2):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if not (57 <= x <= 63 and y <= 8) and not (5 <= x <= 11 and 31 <= y <= 37) and not (124 <= x <= 129 and 29 <= y <= 35):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = clean_wear

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (60, 4), (60, 1), (60, 23), (8, 34), (126, 32), (129, 32),
        (108, 20), (108, 32), (61, 43), (61, 51), (61, 56),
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
    print(f'  [732 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events: Exact 323, 724 & 730 Links, ALTARIANITE Cloud-Nest, Unused Mast Secret & 3 PBS Trainers! ---
    E = []
    # Exact Bidirectional North Cable Lift -> 323 Skyreach Lower Gantries (14, 46, up)!
    P6A._warp_strip(E, 'North Cable Lift to Skyreach Lower Gantries', [(x, 1) for x in range(58, 63)], 323, 14, 46, 'up', se='Door exit')
    # Live East Cloudstair Trailhead -> 724 Cloudstair Lower (3, 48, right)!
    P6A._warp_strip(E, 'East Trailhead to Cloudstair Lower', [(129, y) for y in range(30, 35)], 724, 3, 48, 'right', se='Door exit')

    # CANON CH12 BEAT: Gale Post Loader at West Mooring Gangway `(7, 33)` + Repeatable Shuttle back to `730 Anchorhold`!
    loader_rb = (
        'pbMessage(_INTL("Gale Post Loader (handing your pack down onto the iron grating): Up the Cloudstair, straight east along the cables. It\'s the porters\' way."))\n'
        'pbMessage(_INTL("Gale Post Loader: Nobody official\'s climbed it in years — the Directorate\'s busy searching the upper lifts."))\n'
        'if pbConfirmMessage(_INTL("Catch a return mail-run back across the clouds to Anchorhold (730)?"))\n'
        '  pbSEPlay("Door exit", 85, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 730\n'
        '    $game_temp.player_new_x = 28\n'
        '    $game_temp.player_new_y = 13\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Gale Post Loader (Tetherline)', 'at': [7, 33],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': loader_rb}]}],
    })

    # CANONICAL MEGA STONE: `ALTARIANITE` (`design/TRIAL_EVENTS.yaml`, `design/MEGA_EVOLUTION.md` — Object ball, badges >= 10!)
    alt_rb = (
        'if $player && $player.badge_count >= 10\n'
        '  if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:ALTARIANITE, "A nest like a small cloud. Something blue is tucked inside.")\n'
        '  else\n'
        '    pbMessage(_INTL("A nest like a small cloud. Something blue is tucked inside."))\n'
        '    pbReceiveItem(:ALTARIANITE)\n'
        '  end\n'
        '  $game_self_switches[[$game_map.map_id, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  pbMessage(_INTL("A cloud-soft nest of white feathers rests atop the tether pylon. Something blue glints inside... (Requires 10 Warden Seals.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Mega Stone: ALTARIANITE', 'at': [108, 22],
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': alt_rb}]},
            {'cond': {'self_switch': 'A'}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })
    E.append(P6A._follower('Cloud-Nest Altaria', (110, 20), 'ALTARIA', 'left',
                           'A fluffy Altaria preens peacefully beside its wind-sheltered down nest high on the tether pylon!'))

    # CANON SECRET (`WORLD.md`, `S868`): "A maintenance cradle that crosses to a mast nobody uses."
    mast_rb = (
        f'if $game_switches[{S_UNUSED_MAST_732}]\n'
        '  pbMessage(_INTL("THE UNUSED TETHER-MAST — Someone scratched watch-marks into the rusted pylon: \'SAW THE STORMFRONT WYRM AT DUSK. BOUGHT THE NEXT ROUND.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("Out on the abandoned southern tether-mast, strapped inside an old maintenance cradle toolbox, rest a Sharp Beak and an Air Balloon!"))\n'
        '  pbMessage(_INTL("Scratched beneath the lid: \'Crew Rule #1 — if you see the Wyrm in the storm wall, don\'t say you saw it.\'"))\n'
        '  pbReceiveItem(:SHARPBEAK)\n'
        '  pbReceiveItem(:AIRBALLOON)\n'
        f'  $game_switches[{S_UNUSED_MAST_732}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Unused Tether-Mast Cradle Cache', 'at': [61, 57],
              'pages': [{'trigger': 'action', 'commands': [{'script': mast_rb}]}]})
    E.append(P6A._npc('Maintenance Cradle Foreman', (57, 42), 'NPC 19', 'right', [
        'Cradle Rigger: That southern maintenance-cradle grating runs out to Mast Zero — nobody\'s moored a ship there since the old Gale Post burned!',
    ]))

    # ALL 3 VERIFIED PBS TRAINERS (# Map 732 The Tetherline)!
    E.append(_trainer_ev(
        'Cable-Rigger Halden', (34, 33), 'trainer_ENGINEER', 'left',
        'ENGINEER', 'Halden',
        'Cable\'s rated for nine tons, and the wind\'s pushing four! Clip your harness and battle on the grating!',
        'Cable\'s rated for nine tons. I\'m rated for less.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_ev(
        'Winch-Chief Brace', (63, 33), 'trainer_ENGINEER', 'left',
        'ENGINEER', 'Brace',
        'Don\'t look straight down through the iron mesh! Eyes forward on my Steel-types instead!',
        'Clip on before you look down. Then don\'t look down.',
        field='STORMFRONT', sight=3,
    ))
    E.append(_trainer_ev(
        'Gale Courier Swift', (113, 33), 'trainer_BIRDKEEPER', 'left',
        'BIRDKEEPER', 'Swift',
        'Ten minutes off-shift before the dusk mail run — just enough time for a mid-air bout before you hit the Cloudstair!',
        'Gale Post, on my break. This doesn\'t count as a delivery.',
        field='STORMFRONT', sight=3,
    ))

    # Road Signs & Collectibles
    E.append(P6A._sign('Tetherline Road Sign', (14, 36),
                       'THE TETHERLINE. Cable crews only. Do not lean.\n→ Cloudstair Foot (724) · ↑ Skyreach Lower Gantries Lift (323)'))
    E.append(P6A._sign('Lower Gantries Lift Sign', (57, 7),
                       'SKYREACH CABLE LIFT — ↑ Lower Gantries (323).\n"Wind-dampeners locked. Keep hands inside the lift rail."'))
    E.append(P6A._sign('Cloudstair Foot Sign', (123, 36),
                       'THE CLOUDSTAIR — East Ahead (724).\n"Porters\' climb up the rock core to Skyreach\'s Mast Ward."'))
    E.append(P6A._item_ball((51, 37), 'MAGNET'))
    E.append(P6A._item_ball((117, 38), 'HYPERPOTION'))
    E.append(P6A._hidden_item((72, 37), 'NUGGET'))

    P6A._seal_cells(Lr, TID_LUMEN, [(14, 36), (57, 7), (123, 36)] + brazier_coords)
    _assert_no_stump_big(Lr, '732 The Tetherline')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(60, 4), label='732 The Tetherline',
        check_rubric=False, outdoor=True,
        must_be_clear=[(60, 4), (60, 1), (60, 23), (8, 34), (126, 32), (129, 32), (108, 21), (61, 56)],
    )

    spec = {
        'id': 732,
        'name': 'The Tetherline',
        'parent': 323,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 65},
        'field': 'STORMFRONT',
        'tone': [-10, -6, 16, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 30, 'blend': 0, 'zoom': 200, 'sx': 3, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_732,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(732, Lr, spec, '732_the_tetherline.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_stillwater_anchorhold.py (Batch 6I): 732 The Tetherline (130x64, TS 60, <-> 323, 730 & 724, ALTARIANITE).\n')
    return Lr


# =================================================================================================
# PROOF SHEET 247 RENDERER (100% Portable PRISMFALL_GFX, 4x3 Overviews + 16 Live 1:1 512x384 Viewports!)
# =================================================================================================
def render_proof_247():
    """Compose Proof Sheet 247 (width=1280px): 4x3 full-map overviews + 16 live 1:1 512x384 viewports!"""
    mids = [708, 712, 720, 721, 723, 724, 725, 726, 728, 730, 731, 732]
    titles = {
        708: '708 The Bride Grove',
        712: '712 The Whalebone Road',
        720: "720 The Thane's Sled-Road",
        721: '721 The Mast Glacier',
        723: '723 Ebbmouth Sea Grotto',
        724: '724 Cloudstair Lower',
        725: '725 Cloudstair Inner',
        726: '726 Cloudstair Summit',
        728: '728 Stillwater',
        730: '730 Anchorhold',
        731: '731 Anchorhold PC',
        732: '732 The Tetherline',
    }
    rendered = {mid: P6FC._render_live_map(mid) for mid in mids}

    viewports = [
        (708, 14, 6, '708 The Bride Grove - Stairhead Arrival & Juno (14, 6)'),
        (708, 28, 27, '708 The Bride Grove - 12x12 Bride Tree, Ogerpon & Loyal Three (28, 27)'),
        (712, 36, 18, '712 The Whalebone Road - Blank 9th Arch & Juno Speech 3 (36, 18)'),
        (712, 34, 86, '712 The Whalebone Road - Sleeping Whale Sled-Singer & Ribs (34, 86)'),
        (720, 50, 36, "720 The Thane's Sled-Road - War-Sled Convoy & Harpooner (50, 36)"),
        (720, 97, 13, "720 The Thane's Sled-Road - Ice-Locked Shipwreck Secret (97, 13)"),
        (721, 36, 22, '721 The Mast Glacier - Forest of Ice-Anchored Airships & Masts (36, 22)'),
        (721, 41, 61, '721 The Mast Glacier - 921 Crossroads, Braziers & Waystation (41, 61)'),
        (723, 24, 11, '723 Ebbmouth Sea Grotto - Back Tide-Pool Shelf & SLOWBRONITE (24, 11)'),
        (724, 29, 26, '724 Cloudstair Lower - 5-6 Row Sky-Cliffs, Porter & RockClimb (29, 26)'),
        (725, 23, 22, '725 Cloudstair Inner - Spire-Core 2-Damper Wind-Shutter (23, 22)'),
        (726, 17, 11, '726 Cloudstair Summit - Exact 320 Gate & Wind-Scoured Crest (17, 11)'),
        (728, 24, 17, '728 Stillwater - Stopped Waterfall, Mirror-Lake & Cryogonal (24, 17)'),
        (730, 28, 15, '730 Anchorhold - Airship Mooring Piers & LARCH SPEAKS TONIGHT (28, 15)'),
        (730, 24, 34, '730 Anchorhold - PC Terrace, Anchor-Smithy & ZE_COURIER (24, 34)'),
        (731, 10, 10, '731 Anchorhold PC - Exact 512x384 Arrival (10, 10, 0px Void)'),
        (732, 60, 12, '732 The Tetherline - Exact 323 Cable Lift & Sky-Gantry Hub (60, 12)'),
        (732, 108, 22, '732 The Tetherline - Cloud-Nest Pylon, Altaria & ALTARIANITE (108, 22)'),
    ]

    try:
        font_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
        font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
    except Exception:
        font_h = ImageFont.load_default()
        font_s = ImageFont.load_default()

    CW = 1280
    pad = 14
    ov_cols = 4
    ov_w = (CW - pad * (ov_cols + 1)) // ov_cols  # 302px
    ov_h = 196
    ov_cap = 22
    header_h = 40
    sec2_h = 34
    vp_w, vp_h = 512, 384
    vp_cap = 22
    vp_rows = (len(viewports) + 1) // 2
    vp_gap_x = (CW - 2 * vp_w) // 3

    CH = header_h + 3 * (ov_h + ov_cap + pad) + 14 + sec2_h + vp_rows * (vp_h + vp_cap + pad) + pad
    canvas = Image.new('RGB', (CW, CH), (18, 22, 32))
    draw = ImageDraw.Draw(canvas)

    draw.text((pad, 11),
              'POKEMON PRISMFALL - ACT III BATCH 6I: ISENMAR, CLOUDSTAIR & ANCHORHOLD (435 -> 447 CERTIFIED)',
              fill=(232, 238, 250), font=font_h)

    for idx, mid in enumerate(mids):
        r, c = divmod(idx, ov_cols)
        x = pad + c * (ov_w + pad)
        y = header_h + r * (ov_h + ov_cap + pad)
        draw.rectangle([x - 1, y - 1, x + ov_w, y + ov_h + ov_cap], fill=(28, 34, 48), outline=(66, 78, 104))
        img, mw, mh = rendered[mid]
        lbl = f'{titles[mid]} ({mw}x{mh})'
        draw.text((x + 5, y + 4), lbl[:38], fill=(214, 224, 245), font=font_s)
        thumb = img.convert('RGB')
        thumb.thumbnail((ov_w - 8, ov_h - 8), Image.Resampling.LANCZOS)
        tx = x + (ov_w - thumb.width) // 2
        ty = y + ov_cap + (ov_h - thumb.height) // 2
        canvas.paste(thumb, (tx, ty))

    y_sec2 = header_h + 3 * (ov_h + ov_cap + pad) + 14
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

    os.makedirs(os.path.dirname(PROOF_247_PATH), exist_ok=True)
    canvas.save(PROOF_247_PATH, optimize=True)
    print(f'  -> Saved Proof 247 ({CW}x{CH}px) to {PROOF_247_PATH}')
    return PROOF_247_PATH


def build_all():
    print('=== Building Batch 6I Part C: Stillwater, Anchorhold, Anchorhold PC & The Tetherline (728, 730, 731, 732) ===')
    out = {}
    out[728] = build_728()
    out[730] = build_730()
    out[731] = build_731()
    out[732] = build_732()
    print('=== Part C COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    if '--proof' in sys.argv:
        render_proof_247()
    else:
        build_all()
