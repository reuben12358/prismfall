#!/usr/bin/env python3
"""mapgen/layouts/batch6l_dry_tide_smokestack.py — Final Batch 6L (Part A):
The Dry Tide & The Smokestack Parade
(2 Grand v2 Maps: 810 The Dry Tide, 811 The Smokestack Parade).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 810 The Dry Tide (96x60, TS 60 PF Rejuv Lumen, Ossaria Ancient Seabed Side Road, :DESERT):
      * EXACT INBOUND LANDING from 200 Duneholt Terrace Bazaar: `(40, 15, left)` spotless!
      * LIVE East Duneholt Gate `(95, 13..17)` -> `200 Duneholt - Terrace Bazaar (2, 21, right)`!
      * LIVE West Bone-Carters Gate `(0, 28..32)` -> `930 The Bone-Carters' Camp (42, 17, left)`!
      * 5-6 row wind-carved sandstone mesa cliffs (`sdc5_l6`, `sdc6_l6`) with continuous wall-base AO,
        rippled ancient shell pavements (`wr_ripple0/1/2`, `cs_shell0/1`), **Stranded Ancient Ship's Ribs**
        half-buried in white salt-sand (`pf_whalebone` x5 + wrecked hulls + anchor), **Sand-Sunk Merchant
        Caravan** with Canon Hidden Mega Stone **`GARCHOMPITE`** (`TRIAL_EVENTS.yaml`, `badges >= 15`),
        Bone-Carters' white-banner cairns & war-state cart-runners (`V122`/`V140`), Canon Secret
        **"At night you can hear the tide"** listening cove (`pf_hush_ripple`, `S908`), Caravan Waystation
        Rest Brazier (free heal!), & 3 verified PBS trainers (`Nasim`, `Thessaly`, `ASHKAAR_SOLDIER_F`)!
  - 811 The Smokestack Parade (120x64, TS 61 PF Rejuv Forge, Zenith Ceremonial Foundry Avenue, :FACTORY):
      * EXACT INBOUND LANDING from 801 The Slag Mesa: `(4, 32, right)` spotless!
      * EXACT INBOUND LANDING from 400 Cogsworth: `(60, 62, up)` spotless!
      * LIVE West Slag Mesa Gate `(0, 30..34)` -> `801 The Slag Mesa (81, 26, left)`!
      * LIVE South Grand Archway Gate `(58..62, 63)` -> `400 Cogsworth (11, 2, down)`!
      * 5-6 row industrial brick/slag retaining cliffs (`cvA5_l6`, `cvA6_l6`, `qy5_l6`), molten & soot
        quench-trenches (`PF Magma` & `Cave Pool`, 0 walkable hazards!) bridged by riveted iron-grate
        catwalks casting `depthkit` shadows!
      * 1:2:3 Monumental Skylines: **9 Numbered Foundry Smokestacks (Stacks 1-9)** with founding-patent
        plaques (Stacks 1-8 billowing smoke; **Stack 9 smokeless!**), **3 Tall Shift-Clock Towers**
        (`lm_clock` + `pf_meridian_mandate_arch`), Canon Secret **"Stack 9 has no furnace under it"**
        hollow alcove (`S909`), Canon Hidden Z-Crystal **`POISONIUMZ`** (`TRIAL_EVENTS.yaml`,
        `badges >= 14`, at a soot-black vent!), Shift-Foreman Rest Brazier, & 3 verified PBS trainers
        (`Dunmore`, `Terrace Warden`, `Kade`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6l_dry_tide_smokestack.py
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
import rcompose as RC
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
from batch6f_ossaria_highlands import _paint_grass_patches
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev
from batch6j_widdershins_kingsmead_barrows import _scatter_canopy_accents

TID_LUMEN = 60   # 810 The Dry Tide (proven Ossaria sandstone cliff & desert pipeline matching 773 & 780!)
TID_FORGE = 61   # 811 The Smokestack Parade (matches 801 The Slag Mesa!)

POS_810 = [0, 15, 3]
POS_811 = [0, 20, 14]

# Canonical Story Variables (`design/FLAGS.md`)
V_WAR_STATE = 122
V_CH19_STEP = 140

# Local Batch 6L Part A Switches (strictly >= S908 — verified 0 collisions repo-wide!)
S_NIGHT_TIDE_810 = 908     # 810 The Dry Tide: Canon Secret "At night you can hear the tide. Follow it."
S_STACK9_HOLLOW_811 = 909  # 811 The Smokestack Parade: Canon Secret "Stack 9 has no furnace under it."

# Register Prismfall v2 5- and 6-row tall cliff kits for Batch 6L Part A
for _base, _rows, _name in (
    ('sdc', 5, 'sdc5_l6'),
    ('sdc', 6, 'sdc6_l6'),
    ('cvA', 5, 'cvA5_l6'),
    ('cvA', 6, 'cvA6_l6'),
    ('qy', 5, 'qy5_l6'),
):
    if _name not in K.KITS and _base in K.KITS:
        DK.extend_cliff_rows(_base, total_rows=_rows, register_as=_name)


def _hidden_mega_stone_event(map_id, at, stone_sym, hint_text, found_text, done_text, req_badges=15, name=None):
    """Graphic-less hidden Mega Stone event (zero STANDON, matches TRIAL_EVENTS.yaml hidden items!)."""
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !pbHasItem?(:{stone_sym})\n'
        '  got = if defined?(pf_mega_stone)\n'
        f'    pf_mega_stone(:{stone_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{stone_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif pbHasItem?(:{stone_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name or f'Mega Stone: {stone_sym}', 'at': list(at),
        'pages': [
            {'trigger': 'action', 'commands': [{'script': sc}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _hidden_z_crystal_event(map_id, at, crystal_sym, hint_text, found_text, done_text, req_badges=14, name=None):
    """Graphic-less hidden Z-Crystal event (zero STANDON, matches TRIAL_EVENTS.yaml hidden items!)."""
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !pbHasItem?(:{crystal_sym})\n'
        '  got = if defined?(pf_z_crystal)\n'
        f'    pf_z_crystal(:{crystal_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{crystal_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif pbHasItem?(:{crystal_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name or f'Z-Crystal: {crystal_sym}', 'at': list(at),
        'pages': [
            {'trigger': 'action', 'commands': [{'script': sc}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


# =================================================================================================
# 1. MAP 810 — THE DRY TIDE (96x60, TS 60 PF Rejuv Lumen, Ossaria Ancient Seabed Side Road, :DESERT)
#    EXACT INBOUND FROM 200 DUNEHOLT:     (40, 15, left)
#    LIVE EAST GATE:  (95, 13..17) -> 200 Duneholt - Terrace Bazaar (2, 21, right)
#    LIVE WEST GATE:  (0, 28..32)  -> 930 The Bone-Carters' Camp (42, 17, left)
# =================================================================================================
def build_810():
    """The Dry Tide: 96x60 wind-carved Ossarian dry seabed with stranded ship's ribs, shell pavements,
    sand-sunk caravan (GARCHOMPITE), bone-carters' signal cairns, and Night-Tide listening cove!"""
    W, H = 96, 60
    rng = random.Random(81001)
    kdict = {1: 'sdc5_l6', 2: 'sdc5_l6', 3: 'sdc6_l6', 'default': 'sdc5_l6'}
    m = K.RMap(W, H, TID_LUMEN, seed=81001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Ancient Dry Seabed & Wind-Carved Sandstone Mesas (5-6 Row Cliffs!) ---
    m.ht[:] = 1
    m.ht[0:22, 24:96] = 2          # Northern Duneholt Caravan Waystation & East Approach (`(40, 15)` & `(95, 15)` on ht=2!)
    m.ht[0:19, 0:24] = 2           # NW Sandstone Mesa Overlook (keeps West Bone-Carters Gate `y=28..32` on open ht=1 seabed!)
    m.ht[0:9, 0:18] = 3            # NW High Sandstone Mesa Crown (6-row sandstone cliff silhouette!)
    m.ht[0:8, 52:72] = 3           # North-Central High Sandstone Mesa Bluff (frames Waystation skyline!)
    m.ht[51:60, 0:96] = 2          # Southern Sandstone Rim Wall
    m.ht[41:51, 82:96] = 2         # SE Framing Sandstone Spur

    # Three Grand 5-Row Sandstone Stairways linking the Waystation & East Canyon down onto the Dry Seabed!
    m.stairs(36, 21, w=5, n=5, c='d')     # West-Central Waystation Stair (`ht=2 -> ht=1`, lands y=26 right before Ship's Ribs!)
    m.stairs(66, 21, w=4, n=5, c='d')     # East Caravan Basin Stair (`ht=2 -> ht=1`, lands y=26 toward Sand-Sunk Caravan!)
    m.stairs(16, 18, w=4, n=5, c='d')     # NW Lookout Overlook Stair (`ht=2 -> ht=1`, lands y=23!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Residual Brine Mirage Pools in Deep Seabed Scours (0 Walkable Water!) ---
    brine = np.zeros((H, W), dtype=bool)
    brine[31:41, 41:53] = True     # Central Salt-Brine Scour Pool (bridged east-west between Ship's Ribs & Caravan!)
    brine[42:49, 13:25] = True     # SW Shallow Shell-Mirage Pool
    brine &= (~m.cliff)
    P6A._paint_auto_mask(m, brine, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[brine] = 0

    # --- 3. Sculpt Continuous Caravan Highway, Rippled Shell Pavements & Value-Separated Ossaria Tiers! ---
    road = np.zeros((H, W), dtype=bool)
    road[0:14, 34:39] = True       # North Track to Hindmoor's Edge (`(34..38, 0)` Ch14 transit seam!)
    road[12:19, 34:96] = True      # Upper Caravan Waystation -> East Duneholt Gate (`(40, 15)` & `(95, 15)` spotless!)
    road[9:15, 76:86] = True       # NE Night-Tide Listening Cove Spur (`(82, 9)` secret!)
    road[17:27, 35:42] = True      # Waystation Descent Stair Corridor
    road[17:27, 65:71] = True      # East Caravan Descent Stair Corridor
    road[27:34, 0:42] = True       # West Seabed Bone-Carters' Avenue (`(0, 28..32)` -> Stranded Ship's Ribs!)
    road[34:39, 34:68] = True      # Central Brine-Bridge Causeway linking Ship's Ribs to Sand-Sunk Caravan!
    road[27:47, 63:77] = True      # SE Sand-Sunk Merchant Caravan Clearing (`(71, 43)` GARCHOMPITE!)
    road[27:43, 18:36] = True      # Stranded Ship's Ribs Shell-Pavement Plaza!
    road[12:24, 15:21] = True      # NW Overlook Terrace Loop

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_earth = [P1('E_f%d' % i) for i in range(4)]       # Rich warm Ossaria desert sandstone earth (ZERO blue-grey blocks!)
    t_slab = [P1('A_f%d' % i) for i in range(4)]        # Warm weathered sandstone flagstones for elevated caravan road

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = t_slab[(x * 3 + y * 5) % 4] if m.ht[y, x] >= 2 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                # Continuous warm golden-tan Ossaria dry seabed sand (zero stripes, zero cyan rims!)
                m.L[0, y, x] = dark_t
            else:
                # Warm rocky brown Ossaria sandstone mesas (`ht=2, 3`) contrasting cleanly against the pale dry seabed!
                m.L[0, y, x] = t_earth[(x * 3 + y * 5) % 4]

    # Timber Salt-Caravan Bridge spanning the Central Brine Scour Pool!
    bridges = [
        P6A._paint_bridge_h(m, 40, 54, 35, 37, style='fw'),
    ]

    # Desert Seabed Encounter Grass (`K.SH_TALL` desert scrub patches for wild encounters / atmosphere)
    grass_rects = [
        (4, 36, 11, 48), (27, 44, 38, 49),
        (54, 28, 62, 34), (55, 41, 63, 49),
        (45, 9, 51, 12), (86, 6, 92, 11),
        (78, 28, 88, 38),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. HERO LANDMARKS: Stranded Ship's Ribs, Sand-Sunk Caravan, Bone-Carters' Cairns & Tide Cove! ---
    bldgs = []
    # Bone-Carters' White-Banner Waystation Tent overlooking the West Gate!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 6, 23, solid=True, top_rows=2, record_bldg=bldgs)
    # Duneholt Caravan Waystation Shade Tent framing `(40, 15)` arrival!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 44, 8, solid=True, top_rows=2, record_bldg=bldgs)
    # Half-Buried Merchant Caravan Camp beside GARCHOMPITE!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 74, 42, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [(37, 17), (12, 28), (12, 33), (90, 12), (90, 18), (69, 46)]
    for nm, px, py in (
        # STRANDED ANCIENT SHIP'S RIBS — curved bleached rib-arcade + wrecked timber hulls + 3x4 rusted anchor!
        ('pf_whalebone', 20, 34), ('pf_whalebone', 23, 33), ('pf_whalebone', 29, 33),
        ('pf_whalebone', 32, 34), ('pf_whalebone', 22, 39), ('pf_whalebone', 30, 39),
        ('hb_boat1', 18, 37), ('hb_boat2', 31, 37),
        ('pf_anchor', 25, 34),          # 3x4 anchor: base at (25..27, 37), walkable front at (26, 38)!
        # SAND-SUNK MERCHANT CARAVAN (SE Basin — GARCHOMPITE hidden right beside `(71, 43)`!)
        ('wr_bonecart', 67, 41), ('wr_bonecart', 71, 39),
        ('hb_crates4', 69, 43), ('hb_barrel', 73, 44),
        # BONE-CARTERS' WHITE BANNERS & SIGNAL CAIRNS across the dry seabed!
        ('wr_ban_bone', 4, 27), ('wr_ban_bone', 4, 33),
        ('wr_ban_bone', 34, 13), ('wr_ban_bone', 48, 13),
        ('wr_bonecart', 13, 25),
        ('pf_roadstone', 32, 2),        # North Hindmoor Track West Cairn
        ('pf_roadstone', 40, 2),        # North Hindmoor Track East Cairn
        ('pf_roadstone', 17, 13),       # NW Signal Cairn Overlook
        ('pf_roadstone', 58, 12),       # Mid-Canyon Milestone Cairn
        ('pf_shrine', 82, 7),           # NE Night-Tide Listening Cove Shell-Hollow (`S908`, base 82,9!)
        ('pf_signpost', 43, 17),        # Arrival Waystation Sign (clear of `(40, 15)`!)
        ('pf_signpost', 5, 32),         # West Bone-Carters Gate Sign
        ('pf_signpost', 89, 13),        # East Duneholt Gate Sign
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Rippled Ancient Shell Pavements & Bleached Bones scattered across the dry seabed floor!
    for y in range(25, 50):
        for x in range(4, 80):
            if m.ht[y, x] == 1 and not m.cliff[y, x] and not grass_mask[y, x] and not brine[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                rv = rng.random()
                if rv < 0.09:
                    m.L[1, y, x] = P1(rng.choice(('wr_ripple0', 'wr_ripple1', 'wr_ripple2')))
                elif rv < 0.145:
                    m.L[1, y, x] = P1(rng.choice(('cs_shell0', 'cs_shell1')))
                elif rv < 0.165 and not road[y, x]:
                    m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1')))

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~brine) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('sk_boulder', 'fw_stone', 'nt_deadtree'), count=42)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    # Re-autotile ONLY water slots (Still water=1, Sea deep=2); keep Gravel Spring (3) and DirtDark (4)
    # strictly on their clean interior (+0) tile so ZERO mint/cyan grass-rim autotile edges appear on desert sand!
    for z in range(Lr.shape[0]):
        layer = Lr[z]
        for slot in (1, 2):
            wm = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            if not wm.any():
                continue
            pad = np.pad(wm, 1, constant_values=True)
            for y, x in np.argwhere(wm):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])
        for slot in (3, 4):
            lm = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            if lm.any():
                Lr[z, lm] = slot * 48
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (36, 0), (36, 1), (36, 2), (34, 0), (38, 0),
        (40, 15), (95, 15), (93, 15), (0, 30), (3, 30),
        (38, 21), (38, 26), (68, 21), (68, 26), (18, 18), (18, 23),
        (71, 43), (71, 44), (82, 9), (82, 10), (26, 38), (37, 17),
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
    print(f'  [810 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact Warps (200 & 930), GARCHOMPITE, Night-Tide Secret, War NPCs & 3 Trainers! ---
    E = []
    P6A._warp_strip(E, 'East Gate to Duneholt', [(95, y) for y in range(13, 18)], 200, 2, 21, 'right', se='Door enter')
    P6A._warp_strip(E, 'West Gate to Bone-Carters Camp', [(0, y) for y in range(28, 33)], 930, 42, 17, 'left', se='Door enter')

    # CANON HIDDEN MEGA STONE (`TRIAL_EVENTS.yaml`): GARCHOMPITE (`badges >= 15`, sand-sunk caravan!)
    E.append(_hidden_mega_stone_event(
        810, (71, 43), 'GARCHOMPITE',
        hint_text="Half-buried beneath the sand-sunk caravan's cracked axle glints a fin-ridged stone. (Wait until you hold 15 Badges.)",
        found_text="Under the sand-sunk caravan's wheel-hub, a sharp crimson-and-blue stone warms against your palm.",
        done_text="Only dry salt-sand and bleached wagon timbers remain beneath the sunken caravan.",
        req_badges=15,
        name='Mega Stone: GARCHOMPITE',
    ))

    # CANON SECRET (`WORLD.md` / `maps.json`, `S908`): "At night you can hear the tide. Follow it."
    tide_rb = (
        f'if $game_switches[{S_NIGHT_TIDE_810}]\n'
        '  pbMessage(_INTL("Pressing your ear to the white shell-hollow, you hear the ghostly hush of surf rolling across dry salt — the sea that left one evening and never came back."))\n'
        'else\n'
        '  pbSEPlay("Water drop", 85, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  $game_screen.start_flash(Color.new(190, 228, 255, 110), 18) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("From the wind-carved chalk spiral rises the unmistakable hush of surf — a ghostly tide sighing miles from any coast."))\n'
        '  pbMessage(_INTL("Tucked inside the echoing spiral of giant fossil shells lies a luminous tide-relic!"))\n'
        '  pbReceiveItem(:PEARLSTRING)\n'
        '  pbReceiveItem(:SOFTSAND)\n'
        f'  $game_switches[{S_NIGHT_TIDE_810}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Night-Tide Listening Cove (Secret)', 'at': [82, 10],
        'pages': [{'graphic': {'sprite': 'pf_hush_ripple', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': tide_rb}]}],
    })

    # Bone-Carters' White Banner Prop & Waystation War-State Cart-Runner (FREE HEAL!)
    E.append({
        'type': 'event', 'name': 'Bone-Carters White Signal Banner', 'at': [35, 15],
        'pages': [{'graphic': {'sprite': 'pfw_banner_carters', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['(A bleached white bone-banner snaps in the dry wind: Ossaria\'s burial guild standard. Both Ashkaar and Isenmar hold fire beneath it.)']}],
    })
    carter_way_rb = (
        f'if $game_variables[{V_CH19_STEP}].to_i >= 5\n'
        '  pbMessage(_INTL("Bone-Carter Runner: Warden Sigrun\'s white dragon touched down west at Elder Ossa\'s camp before dawn. The whole seabed shook when the sky lit over the Glass Dunes."))\n'
        f'elsif $game_variables[{V_WAR_STATE}].to_i >= 2\n'
        '  pbMessage(_INTL("Bone-Carter Runner: Duneholt\'s west gate funnels relief convoys straight down the Dry Tide to our camp. Keep to the shell pavements — the salt-silt eats wheels."))\n'
        'else\n'
        '  pbMessage(_INTL("Bone-Carter Runner: You\'re standing on the Dry Tide — an old seabed the sea abandoned in a single evening. Follow the white cairns west for our camp, or east back to Duneholt."))\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Share fresh aquifer water from the waystation cask and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Bone-Carter Runner: Listen east near the chalk cove after dusk. Folks swear you can still hear the tide coming in."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bone-Carter Waystation Runner (Rest Camp)', 'at': [38, 17],
        'pages': [{'graphic': {'sprite': 'pfw_bone_carter', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': carter_way_rb}]}],
    })

    # West Outpost Cart-Runner (Ch14-16 convoy / Ch19 Sigrun landing dialogue!)
    west_carter_rb = (
        f'if $game_variables[{V_CH19_STEP}].to_i >= 5\n'
        '  pbMessage(_INTL("Bone-Carter Scout: Just past this west ridge lies our camp — and beyond it, the Glass Dunes where the two armies met. Elder Ossa is keeping the tally-wall."))\n'
        'else\n'
        '  pbMessage(_INTL("Bone-Carter Scout: White banner, white cloth, white bones. Marisol\'s sledges and Kassan\'s lease-wagons roll past here every morning toward the front."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Outpost Bone-Carter', 'at': [9, 28],
        'pages': [{'graphic': {'sprite': 'trainer_SIDE_CARTER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': west_carter_rb}]}],
    })

    # Stranded Ancient Ship's Ribs Lore Plaque (graphic-less on anchor base `(26, 37)`!)
    E.append({
        'type': 'event', 'name': "Stranded Ship's Ribs", 'at': [26, 37],
        'pages': [{'trigger': 'action', 'commands': [
            "(Colossal sun-bleached ship ribs curve out of the rippled shell pavement, cradling a rusted iron anchor. Barnacles still cling to the timber two hundred years after the sea vanished.)",
        ]}],
    })

    # 3 VERIFIED PBS TRAINERS (`:DESERT`, Hard/Casual verified in `pbs/trainers.txt`, sprites in BOTH dirs!)
    E.append(_trainer_ev(
        'Dry-Bed Well-Keeper Nasim', (58, 15), 'trainer_WELL_KEEPER', 'left',
        'WELL_KEEPER', 'Nasim',
        'Every caravan out of Duneholt pays respect to the dry wells. Let us see if your team endures Ossaria\'s sand!',
        'Steady footing! You read the seabed better than half the guild carters.',
        field='DESERT', sight=3,
    ))
    E.append(_trainer_ev(
        'Seabed Embalmer Thessaly', (28, 30), 'trainer_EMBALMER', 'up',
        'EMBALMER', 'Thessaly',
        'Salt preserves shell, rib, and memory alike. Walk through the stranded keel and show me your resolve!',
        'Salt, resin, and a steady hand — you carry yourself like a true walker.',
        field='DESERT', sight=3,
    ))
    E.append(_trainer_ev(
        'Ashkaar Front Scout', (16, 30), 'trainer_ASHKAAR_SOLDIER_F', 'right',
        'ASHKAAR_SOLDIER_F', 'Soldier',
        'Halt! The western dunes belong to the war-lease! Only white banners or strong trainers pass toward the front!',
        'Stand down... pass on to the Bone-Carters\' Camp. Keep your head down if the horns sound.',
        field='DESERT', sight=3,
    ))

    # Neutrality Notice & Signs & Collectibles
    E.append({
        'type': 'event', 'name': 'Ossaria War-Lease Notice', 'at': [84, 16],
        'pages': [{'graphic': {'sprite': 'pf_neutrality_notice', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"ELECTOR\'S LEASE NOTICE: The Dry Tide remains Ossarian neutral ground under the White Banner of the Bone-Carters. Fighting within cairn sight is forfeit."']}],
    })
    E.append(P6A._sign('Waystation Sign', (43, 18),
                       "THE DRY TIDE (Ossaria, :DESERT).\n← Stranded Ship's Ribs & Bone-Carters' Camp (930) · → Duneholt West Gate (200)"))
    E.append(P6A._sign('West Camp Sign', (5, 33),
                       "← THE BONE-CARTERS' CAMP (930) & THE GLASS DUNES WAR FRONT.\nUnder the White Banner, all dead are carried home."))
    E.append(P6A._sign('East Duneholt Sign', (89, 14),
                       "→ DUNEHOLT - TERRACE BAZAAR (200).\nFollow the sandstone canyon east to the Elector's city."))
    E.append(P6A._item_ball((17, 15), 'SMOOTHROCK'))
    E.append(P6A._item_ball((78, 39), 'MAXREVIVE'))
    E.append(P6A._hidden_item((32, 46), 'STARDUST'))

    P6A._seal_cells(Lr, TID_LUMEN, [(43, 18), (5, 33), (89, 14), (71, 43), (26, 37)] + brazier_coords)
    _assert_no_stump_big(Lr, '810 The Dry Tide')
    _verify_no_walkable_water(Lr, TID_LUMEN, '810 The Dry Tide')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(40, 15), label='810 The Dry Tide',
        check_rubric=False, outdoor=True,
        must_be_clear=[(40, 15), (95, 15), (93, 15), (0, 30), (3, 30), (71, 44), (82, 11), (26, 38)],
    )

    spec = {
        'id': 810,
        'name': 'The Dry Tide',
        'parent': 200,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'DESERT',
        'tone': [16, 8, -4, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_810,
            'BattleBack': 'sand',
        },
        'biome': 'desert',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(
        810, Lr, spec, '810_the_dry_tide.yaml',
        '# GENERATED by mapgen/layouts/batch6l_dry_tide_smokestack.py (Batch 6L): 810 The Dry Tide (96x60, TS 60, <-> 200 & 930, GARCHOMPITE + Night-Tide Secret + Ship Ribs).\n',
    )
    return Lr


# =================================================================================================
# 2. MAP 811 — THE SMOKESTACK PARADE (120x64, TS 61 PF Rejuv Forge, Zenith Foundry Boulevard, :FACTORY)
#    EXACT INBOUND FROM 801 SLAG MESA:  (4, 32, right)
#    EXACT INBOUND FROM 400 COGSWORTH:  (60, 62, up)
#    LIVE WEST GATE:  (0, 30..34)   -> 801 The Slag Mesa (81, 26, left)
#    LIVE SOUTH GATE: (58..62, 63)  -> 400 Cogsworth (11, 2, down)
# =================================================================================================
def build_811():
    """The Smokestack Parade: 120x64 monumental Cogsworth ceremonial foundry boulevard with 9 numbered
    industrial smokestacks (Stack 9 hollow & smokeless!), 3 shift-clock towers, iron catwalks & POISONIUMZ!"""
    W, H = 120, 64
    rng = random.Random(81101)
    kdict = {1: 'cvA5_l6', 2: 'cvA6_l6', 3: 'qy5_l6', 'default': 'cvA5_l6'}
    m = K.RMap(W, H, TID_FORGE, seed=81101, water='Magma', kit=kdict)
    m.auto = {
        'w': ('Magma', 'pf'),
        'W': ('Sea deep', 'rejuvenation'),
        'c': ('Cave Pool', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Monumental 4-Tier Industrial Foundry Boulevard (5-6 Row Brick/Slag Retaining Cliffs + Tallest Stack 5 Chimney Crown!) ---
    m.ht[:] = 1
    m.ht[22:44, 0:120] = 2        # Continuous Ceremonial Foundry Boulevard (`(4, 32)` & `(0, 32)` spotless on ht=2!)
    m.ht[0:22, 4:116] = 3         # Northern Founding-Patent Terrace (Stacks 1-9 marching across 112 tiles!)
    m.ht[1:9, 49:59] = 4          # STACK 5: Tallest Walkable Chimney Crown (`ht=4`, Galarian Weezing "Clear Air" & Sliver #2!)
    # Carve dramatic twin molten/soot quench-channel notches under the boulevard spanned by iron-grate catwalks!
    m.ht[27:44, 30:40] = 1        # West Quench-Trench Chasm (spanned by Iron Catwalk 1!)
    m.ht[27:44, 80:90] = 1        # East Quench-Trench Chasm (spanned by Iron Catwalk 2!)
    # Flanking SW & SE foundry buttresses framing the South Cogsworth Grand Archway (`x=52..68` wide open!)
    m.ht[53:64, 0:34] = 2
    m.ht[53:64, 86:120] = 2

    # Six Towering 5-6 Row Industrial Foundry Stairways + Stack 5 Industrial Service Ladder!
    m.stairs(46, 43, w=5, n=6, c='.')     # SW Boulevard Grand Stair (`ht=2 -> ht=1`, lands y=49!)
    m.stairs(69, 43, w=5, n=6, c='.')     # SE Boulevard Grand Stair (`ht=2 -> ht=1`, lands y=49!)
    m.stairs(18, 21, w=4, n=5, c='.')     # West Patent Terrace Stair (`ht=3 -> ht=2`, lands y=26 -> Stacks 1-3!)
    m.stairs(58, 21, w=4, n=5, c='.')     # Central Patent Terrace Stair (`ht=3 -> ht=2`, lands y=26 -> Stacks 4-6!)
    m.stairs(96, 21, w=4, n=5, c='.')     # East Patent Terrace Stair (`ht=3 -> ht=2`, lands y=26 -> Stacks 7-9!)
    m.stairs(53, 8,  w=2, n=6, c='.')     # Stack 5 Industrial Service Ladder (`ht=4 -> ht=3`, lands y=14..15 by Stack 5 Plaque!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Molten Foundry Runnels (`PF Magma`) & Soot-Quench Canals (`Cave Pool`, 0 Walkable!) ---
    magma = np.zeros((H, W), dtype=bool)
    magma[31:43, 32:38] = True            # West Molten Slag-Runnel (crossed by Iron Catwalk 1!)
    magma[31:43, 82:88] = True            # East Molten Slag-Runnel (crossed by Iron Catwalk 2!)
    magma[51:59, 38:51] = True            # SW Lower Quench Furnace Trench
    magma[51:59, 69:82] = True            # SE Lower Quench Furnace Trench
    magma &= (~m.cliff)
    P6A._paint_auto_mask(m, magma, 'Magma', 'pf', cls_char='w')
    m.ht[magma] = 0

    soot = np.zeros((H, W), dtype=bool)
    soot[49:52, 38:45] = True
    soot[49:52, 75:82] = True
    soot &= (~m.cliff) & (~magma)
    P6A._paint_auto_mask(m, soot, 'Cave Pool', 'pf', cls_char='c')
    m.ht[soot] = 0

    # --- 3. Sculpt Ceremonial Parade Avenue, Foundry Inspection Walkways & Value-Separated Tiers! ---
    road = np.zeros((H, W), dtype=bool)
    road[29:37, 0:114] = True             # Grand East-West Smokestack Parade Boulevard (`(4, 32)` spotless!)
    road[48:64, 56:65] = True             # South Cogsworth Grand Archway Avenue (`(60, 62)` & `(60, 63)` spotless!)
    road[48:53, 45:76] = True             # Lower Archway Plaza linking SW & SE Grand Stairs!
    road[35:45, 45:52] = True             # SW Grand Stair Apron
    road[35:45, 68:75] = True             # SE Grand Stair Apron
    road[15:28, 17:23] = True             # West Patent Stair Apron
    road[15:28, 57:63] = True             # Central Patent Stair Apron
    road[15:28, 95:101] = True            # East Patent Stair Apron
    road[14:20, 8:112] = True             # Upper Founding-Patent Inspection Promenade (in front of Stacks 1-9 & Stack 5 Ladder!)
    road[2:8, 50:58] = True               # Stack 5 Tallest Chimney Crown Inspection Deck (`ht=4`!)
    road[9:16, 106:114] = True            # Secret Hollow Chamber Walkway behind Smokeless Stack 9!

    t_road = [P1('lm_road0'), P1('lm_road1')]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_low = [P1('lm_low%d' % i) for i in range(4)]

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'c'):
                continue
            if road[y, x]:
                if m.ht[y, x] >= 3:
                    m.L[0, y, x] = t_road[(x + y) % 2]
                elif m.ht[y, x] == 2:
                    m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8]
                else:
                    m.L[0, y, x] = t_road[(x + y) % 2]
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = t_low[(x * 3 + y * 5) % 4]
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = t_low[(x * 3 + y * 5) % 4]

    # Twin Riveted Iron-Grate Industrial Catwalks spanning the Molten Quench-Trenches!
    bridges = [
        P6A._paint_bridge_h(m, 30, 40, 31, 35, style='grate'),
        P6A._paint_bridge_h(m, 80, 90, 31, 35, style='grate'),
    ]

    # Soot-Scrub Industrial Encounter Patches (`K.SH_TALL`)
    grass_rects = [
        (8, 37, 25, 42), (94, 37, 114, 42),
        (52, 37, 67, 42), (76, 25, 79, 28),
        (41, 25, 55, 28), (94, 24, 113, 28),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 4. 1:2:3 MONUMENTAL INDUSTRIAL FOUNDRY ARCHITECTURE: Stacks 1-9 (Stack 5 = Walkable Tallest Chimney Crown!) ---
    bldgs = []
    # 9 Monumental Numbered Industrial Foundry Smokestacks across Tier 3 (`y=4..14`):
    # Pure red-brick industrial foundries (`wh_a` 6x9, `wh_e` 8x8) paired with towering steel/stone
    # chimney stacks (`lm_mast` 2x5, `gt_tower` 3x6, `lm_pylon` 2x4, `lm_gen` 2x2 furnace banks, `hb_crane` 3x5)!
    # Stack 5 (`x=49..58`) rises as a walkable ht=4 Chimney Crown with Service Ladder; STACK 9 stands COLD & SMOKELESS!
    stack_specs = [
        (1, 9,   'wh_a',     'lm_mast', True),
        (2, 20,  'gt_tower', 'lm_mast', True),
        (3, 30,  'wh_e',     'lm_mast', True),
        (4, 41,  'gt_tower', 'lm_mast', True),
        (6, 64,  'gt_tower', 'lm_mast', True),
        (7, 74,  'wh_e',     'lm_mast', True),
        (8, 87,  'gt_tower', 'lm_mast', True),
        (9, 99,  'wh_a',     'gt_tower', False),  # STACK 9: COLD, SMOKELESS & HOLLOW! Alcove east at x=106..113!
    ]
    for num, sx, base_st, stack_st, has_smoke in stack_specs:
        if base_st in ('wh_a', 'wh_e'):
            P6A._stamp_into(m, W, H, base_st, sx, 6, solid=True, top_rows=4, record_bldg=bldgs)
            P6A._stamp_into(m, W, H, stack_st, sx + 2, 4, solid=True, top_rows=3, record_bldg=bldgs)
            if has_smoke:
                P6A._stamp_into(m, W, H, 'fw_smoke_a' if num % 2 == 1 else 'fw_smoke_w', sx + 2, 2, solid=False, top_rows=2)
                P6A._stamp_into(m, W, H, 'fw_smoke_w' if num % 2 == 1 else 'fw_smoke_a', sx + 3, 2, solid=False, top_rows=2)
        else:
            P6A._stamp_into(m, W, H, base_st, sx, 8, solid=True, top_rows=3, record_bldg=bldgs)
            P6A._stamp_into(m, W, H, stack_st, sx + 3, 7, solid=True, top_rows=3, record_bldg=bldgs)
            P6A._stamp_into(m, W, H, 'lm_gen', sx, 13, solid=True, top_rows=1)
            P6A._stamp_into(m, W, H, 'lm_pylon', sx + 5, 9, solid=True, top_rows=2)
            if has_smoke:
                P6A._stamp_into(m, W, H, 'fw_smoke_a' if num % 2 == 1 else 'fw_smoke_w', sx + 1, 6, solid=False, top_rows=2)
                P6A._stamp_into(m, W, H, 'fw_smoke_w' if num % 2 == 1 else 'fw_smoke_a', sx + 3, 5, solid=False, top_rows=2)
    # Stack 5 Tallest Chimney Crown Dressing: clean white "Clear Air" steam wisps on outer rim + corner lamps!
    P6A._stamp_into(m, W, H, 'fw_smoke_w', 50, 0, solid=False, top_rows=2)
    P6A._stamp_into(m, W, H, 'fw_smoke_w', 56, 0, solid=False, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 50, 5, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_arclamp', 57, 5, solid=True, top_rows=2)
    # Industrial gantry cranes & red-brick Cogsworth South Archway foundry halls (`wh_a` & `wh_e`, ZERO cottages!)
    P6A._stamp_into(m, W, H, 'hb_crane', 15, 9, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'hb_crane', 60, 9, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'hb_crane', 93, 9, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'wh_a', 10, 53, solid=True, top_rows=4, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wh_e', 100, 53, solid=True, top_rows=4, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_pylon', 17, 55, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_pylon', 97, 55, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'fw_smoke_a', 12, 51, solid=False, top_rows=2)
    P6A._stamp_into(m, W, H, 'fw_smoke_w', 104, 51, solid=False, top_rows=2)

    brazier_coords = [(6, 29), (6, 36), (55, 58), (65, 58), (55, 48), (65, 48), (44, 30), (76, 30)]
    for nm, px, py in (
        # THREE TALL SHIFT-CLOCK TOWERS along the Ceremonial Parade Boulevard!
        ('lm_clock', 24, 26), ('lm_arclamp_num', 26, 26),     # Shift-Clock I (Morning Bell)
        ('lm_clock', 60, 26), ('lm_arclamp_num', 62, 26),     # Shift-Clock II (Noon Whistle)
        ('lm_clock', 94, 26), ('lm_arclamp_num', 96, 26),     # Shift-Clock III (Third-Shift Bell)
        # Soot-Black Vent Housing for POISONIUMZ (`(46, 36)`!)
        ('lm_gen', 45, 34),
        # Foundry Generators, Arc-Lamps, Banners & Patent Plaques!
        ('lm_arclamp', 14, 26), ('lm_arclamp', 42, 26), ('lm_arclamp', 78, 26), ('lm_arclamp', 106, 26),
        ('lm_arclamp', 55, 53), ('lm_arclamp', 65, 53),
        ('lm_bannerlamp', 54, 60), ('lm_bannerlamp', 66, 60),
        ('lm_gen', 14, 38), ('lm_gen', 104, 38),
        ('pf_signpost', 8, 30),         # West Slag Mesa Gate Sign
        ('pf_signpost', 57, 59),        # South Cogsworth Archway Sign
        ('pf_signpost', 58, 30),        # Central Parade Patent Sign
        ('pf_roadstone', 109, 10),      # Hollow Base of Smokeless Stack 9 (`S909`, base 109,11!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Ceremonial Foundry Freight Rails running parallel down the Smokestack Parade!
    for x in range(8, 29):
        if m.ht[33, x] == 2 and not m.cliff[33, x] and not m.taken[33, x]:
            m.L[1, 33, x] = P1('lm_track_h')
    for x in range(42, 79):
        if m.ht[33, x] == 2 and not m.cliff[33, x] and not m.taken[33, x]:
            m.L[1, 33, x] = P1('lm_track_h')
    for x in range(91, 112):
        if m.ht[33, x] == 2 and not m.cliff[33, x] and not m.taken[33, x]:
            m.L[1, 33, x] = P1('lm_track_h')

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~magma) & (~soot) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('sk_boulder', 'fw_stone', 'nt_deadtree'), count=40)

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (4, 32), (0, 32), (60, 62), (60, 63),
        (48, 43), (48, 49), (71, 43), (71, 49),
        (20, 21), (20, 26), (60, 21), (60, 26), (98, 21), (98, 26),
        # Stack 5 Tallest Chimney Crown & Service Ladder landing pads (Ch16 Clear Air + Sliver #2 + Worker!)
        (53, 8), (54, 8), (53, 14), (54, 14), (52, 15), (55, 15),
        (53, 7), (54, 7), (54, 4), (54, 5), (56, 3),
        (46, 36), (46, 37), (109, 11), (109, 12), (56, 50),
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
    print(f'  [811 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact Warps (801 & 400), POISONIUMZ, Stack 9 Secret, Shift Clocks & 3 Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Gate to The Slag Mesa', [(0, y) for y in range(30, 35)], 801, 81, 26, 'left', se='Door enter')
    P6A._warp_strip(E, 'South Grand Archway to Cogsworth', [(x, 63) for x in range(58, 63)], 400, 11, 2, 'down', se='Door enter')

    # CANON HIDDEN Z-CRYSTAL (`TRIAL_EVENTS.yaml` & `Z_MOVES.md`): POISONIUMZ (`badges >= 14`, soot-black vent!)
    E.append(_hidden_z_crystal_event(
        811, (46, 36), 'POISONIUMZ',
        hint_text="A violet-black sliver glints inside the soot-choked foundry exhaust vent. (Wait until you hold 14 Badges.)",
        found_text="Wedged inside the soot-black vent on the Smokestack Parade: a sharp violet sliver of glass pulsing with acrid heat.",
        done_text="The soot-black foundry vent hisses faintly into the boulevard air.",
        req_badges=14,
        name='Z-Crystal: POISONIUMZ',
    ))

    # CANON SECRET (`WORLD.md` / `maps.json`, `S909`): "Stack 9 has no furnace under it."
    stack9_rb = (
        f'if $game_switches[{S_STACK9_HOLLOW_811}]\n'
        '  pbMessage(_INTL("Stack 9\'s base is stone-cold and completely hollow — no hearth, no slag-chute, only clean draft rising from the Nadir vents beneath Cogsworth."))\n'
        'else\n'
        '  pbSEPlay("Wind", 80, 115) rescue nil\n'
        '  $game_screen.start_flash(Color.new(175, 220, 245, 110), 16) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Cold, sootless draft rises from behind Stack 9 — the ninth founding patent chimney has no furnace under it at all."))\n'
        '  pbMessage(_INTL("Stamped on the hollow iron hatch inside: \'PATENT IX — RESERVED FOR THE UNFILED ENGINE. DO NOT LIGHT.\' Tucked inside the dry alcove are forged foundry supplies!"))\n'
        '  pbReceiveItem(:METALCOAT)\n'
        '  pbReceiveItem(:MAXELIXIR)\n'
        f'  $game_switches[{S_STACK9_HOLLOW_811}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Stack 9 Hollow Base (Secret)', 'at': [109, 11],
        'pages': [{'trigger': 'action', 'commands': [{'script': stack9_rb}]}],
    })

    # Three Meridian Mandate Arch / Shift-Clock Plaques (Pack 4 `pf_meridian_mandate_arch` verified in BOTH!)
    E.append({
        'type': 'event', 'name': 'Shift-Clock I Mandate Arch', 'at': [24, 29],
        'pages': [{'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"SHIFT-CLOCK I — FIRST BELL (06:00). Foundry Patents I-III: Bessemer Smelting, Piston Casting, and Lattice Copper-Draw."']}],
    })
    E.append({
        'type': 'event', 'name': 'Shift-Clock II Mandate Arch', 'at': [60, 29],
        'pages': [{'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"SHIFT-CLOCK II — NOON WHISTLE (12:00). Foundry Patents IV-VI: Cogsworth Steam-Drop, Turbine Press, and Directorate Plate-Alloy."']}],
    })
    E.append({
        'type': 'event', 'name': 'Shift-Clock III Mandate Arch', 'at': [94, 29],
        'pages': [{'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': ['"SHIFT-CLOCK III — THIRD BELL (22:00). Foundry Patents VII-IX: Arc-Conduit, Bathysphere Hull, and [REDACTED BY ORDER OF MERIDIAN]."']}],
    })

    # Founding Patent Stack Plaques (Stacks 1, 5 & 9 inspection flavor!)
    E.append(P6A._sign('Stack 1 Founding Plaque', (12, 16),
                       "STACK 1 — PATENT I (AF 42): The First Bessemer Hearth of Cogsworth. Still burning 250 years without banking."))
    E.append(P6A._sign('Stack 5 Founding Plaque', (56, 16),
                       "STACK 5 — PATENT V (AF 148): Tallest Crown on the Parade — Service Ladder to the Upper Vent Mouth. Listen close and you can feel the strokes in your boots."))

    # Cogsworth Union Canteen Steward (FREE HEAL near South Grand Archway!)
    steward_rb = (
        'pbMessage(_INTL("Union Tea-Steward: Nine chimneys for nine founding patents — though between you and me, nobody\'s ever shoveled a single barrow of coal into Stack 9 on the far east end."))\n'
        'if pbConfirmMessage(_INTL("Grab a hot foundry kettle brew and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Union Tea-Steward: Straight south through the Grand Archway puts you on Cogsworth\'s main avenue. Keep your chin up!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Union Tea-Steward (Rest Camp)', 'at': [55, 50],
        'pages': [{'graphic': {'sprite': 'trainer_STREAMER', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': steward_rb}]}],
    })

    # 3 VERIFIED PBS TRAINERS (`:FACTORY`, Hard/Casual verified in `pbs/trainers.txt`, sprites in BOTH dirs!)
    E.append(_trainer_ev(
        'Foundry Foreman Dunmore', (19, 31), 'trainer_FOREMAN', 'left',
        'FOREMAN', 'Dunmore',
        'Shift-whistle\'s blowing! Nobody walks the Smokestack Parade past Stacks 1 to 3 without testing their steel!',
        'Clean welds and solid torque — Cogsworth\'s casting floor is going to respect you.',
        field='FACTORY', sight=3,
    ))
    E.append(_trainer_ev(
        'Patent Automaton Warden', (68, 31), 'trainer_GILDER_AUTOMATON', 'left',
        'GILDER_AUTOMATON', 'Terrace Warden',
        '[AUTOMATON CHIME] PATENT AVENUE SECURITY PROTOCOL ACTIVE. PRESENT COMPETITIVE CREDENTIALS.',
        '[CHIME] CREDENTIALS VERIFIED. PROCEED TO COGSWORTH GRAND ARCHWAY.',
        field='FACTORY', sight=3,
    ))
    E.append(_trainer_ev(
        'Directorate Inspector Kade', (96, 31), 'trainer_MERIDIAN_DIRECTORATE', 'left',
        'MERIDIAN_DIRECTORATE', 'Kade',
        'Hold it! Unauthorized inspection near Stack 9 is strictly prohibited under Meridian Ordinance 14!',
        'Tch... fine, inspect the eastern terrace if you insist. There\'s nothing burning up there anyway.',
        field='FACTORY', sight=3,
    ))

    # Signs & Collectibles
    E.append(P6A._sign('West Slag Mesa Sign', (8, 31),
                       "THE SMOKESTACK PARADE (Zenith, :FACTORY).\n← The Slag Mesa (801) · ↓ Cogsworth Grand Archway (400) · ↑ Founding Patents Stacks 1-9"))
    E.append(P6A._sign('South Cogsworth Archway Sign', (57, 60),
                       "↓ COGSWORTH FOUNDRY DISTRICT (400).\nMind the third-shift steam bells."))
    E.append(P6A._sign('Central Parade Sign', (58, 31),
                       "COGSWORTH CEREMONIAL PARADE — One chimney per Founding Patent. Three Shift-Clocks mark the day."))
    E.append(P6A._item_ball((14, 17), 'IRONBALL'))
    E.append(P6A._item_ball((111, 31), 'ASSAULTVEST'))
    E.append(P6A._hidden_item((60, 39), 'NUGGET'))

    P6A._seal_cells(Lr, TID_FORGE, [(8, 31), (57, 60), (58, 31), (12, 16), (56, 16), (46, 36), (109, 11)] + brazier_coords)
    _assert_no_stump_big(Lr, '811 The Smokestack Parade')
    _verify_no_walkable_water(Lr, TID_FORGE, '811 The Smokestack Parade')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_FORGE, E, start=(4, 32), label='811 The Smokestack Parade',
        check_rubric=False, outdoor=True,
        must_be_clear=[
            (4, 32), (0, 32), (60, 62), (60, 63), (46, 37), (109, 12), (55, 51),
            # Stack 5 Tallest Chimney Crown perches (Worker at ladder foot, Weezing Clear Air, Sliver #2!)
            (52, 15), (55, 15), (53, 7), (54, 7), (54, 4), (54, 5), (56, 3),
        ],
    )

    spec = {
        'id': 811,
        'name': 'The Smokestack Parade',
        'parent': 400,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Zenith', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'FACTORY',
        'tone': [8, 2, -8, 10],
        'fog': {'name': 'prismfall_cave', 'opacity': 20, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_811,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(
        811, Lr, spec, '811_the_smokestack_parade.yaml',
        '# GENERATED by mapgen/layouts/batch6l_dry_tide_smokestack.py (Batch 6L): 811 The Smokestack Parade (120x64, TS 61, <-> 801 & 400, 9 Stacks + Stack 9 Secret + POISONIUMZ).\n',
    )
    return Lr


def build_all():
    print('=== Building Final Batch 6L Part A: The Dry Tide & The Smokestack Parade (810, 811) ===')
    out = {}
    out[810] = build_810()
    out[811] = build_811()
    print('=== Part A COMPLETE (2/2 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
