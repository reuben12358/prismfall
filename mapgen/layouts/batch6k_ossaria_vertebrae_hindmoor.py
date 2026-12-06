#!/usr/bin/env python3
"""mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py — Act IV Batch 6K (Part A):
The Vertebrae, The Jawbone Ridge, Hindmoor & Duneholt Undersands
(4 Grand v2 Maps: 773 The Vertebrae, 780 The Jawbone Ridge, 781 Hindmoor, 783 Duneholt Undersands).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 773 The Vertebrae (64x120, TS 60 PF Rejuv Lumen, Ossarian Bone-Drum Switchback Ascent, :MOUNTAIN):
      * EXACT INBOUND LANDING from 360 Cragholm: `(32, 2, down)` spotless!
      * EXACT INBOUND LANDING from 761 Spinefall Gorge: `(32, 114, up)` spotless!
      * LIVE North Cragholm Gate `(30..34, 0)` -> `360 Cragholm (44, 72, up)`!
      * LIVE South Spinefall Rim `(30..34, 119)` -> `761 Spinefall Gorge (36, 2, down)`!
      * LIVE West Jawbone Spur `(0, 56..60)` <-> `780 The Jawbone Ridge (92, 28, left)`!
      * 4-tier switchback ascent carved through 5-6 row sandstone cliffs (`sdc5_k6`, `sdc6_k6`), 3 dramatic
        drum-causeway bridges over canyon headwaters & animated waterfalls (0 walkable water!), Canon Trial
        **Third Vertebra** (`THIRD_VERTEBRA`, `OS_TYRANT_HEART`), Canon **Meridian Survey Post** (Drill Nine,
        sunburst banner, tent, lineman `S888`, free heal!), Canon Secret **Hollow Stone Drum** (`S887`),
        wild Ossaria mountain grass, 2 verified PBS trainers (`Brace`, `Anselm`), & fossil Followers!
  - 780 The Jawbone Ridge (96x58, TS 60 PF Rejuv Lumen, Monumental Bleached-Ridge Pass, :MOUNTAIN):
      * EXACT INBOUND LANDING from 770 Vigil: `(4, 28, right)` spotless!
      * LIVE West Vigil Gate `(0, 26..30)` -> `770 Vigil (73, 34, left)`!
      * LIVE East Vertebrae Ridge `(95, 26..30)` -> `773 The Vertebrae (4, 58, right)`!
      * LIVE North Darkglass Mine Headframe `(47..49, 14)` <-> `784 Darkglass Mine 1F (22, 44, up)`!
      * LIVE South-East Fossil Trail `(76..80, 57)` <-> `788 Stonesleep (30, 4, down)`!
      * 3-tier toothed sandstone ridge (`sdc5_k6`, `sdc6_k6` 5-6 row cliffs + giant white bone-teeth spires!),
        boarded Darkglass Mine Headframe with Directorate notice & Lantern Hollow lantern, Canon Hidden
        Z-Crystal **`BUGINIUMZ`** (`TRIAL_EVENTS.yaml`, `badges >= 13`, in dead tree resin!), Ch15 Glassfall
        Sliver #1 at Highest-Tooth Cairn (`S890`), Canon Secret **Cave in the Largest Tooth** (`S889`),
        Telescope Hiker watching the Skaldfast war-smoke, 3 verified PBS trainers (`Njal`, `Wilbur`, `Vela`),
        & wild `[780]` Land grass!
  - 781 Hindmoor (70x64, TS 60 PF Rejuv Lumen, Ch14 Twilight Mirror-Pool Moor & Cliffhanger, :INVERSE):
      * EXACT INBOUND LANDING from 770 Vigil: `(66, 28, left)` spotless!
      * LIVE East Vigil Gate `(69, 26..30)` -> `770 Vigil (2, 34, right)`!
      * LIVE West Downflame Gate `(0, 28..32)` <-> `790 Downflame Road (80, 28, left)`!
      * 5-6 row Antumbra slate cliffs (`lmw5_k6`, `lmw6_k6`), eerie Standing Mirror-Pools (`Still water`,
        Surfable & Fishable `[781]`, 0 walkable water!), **BESPOKE CH14 CLIFFHANGER MERIDIAN SPONSOR AIRSHIP
        FLYOVER CUTSCENE** (`S891`, wired cleanly to `Pictures/pf_meridian_airship.png` +
        `Pictures/pf_meridian_airship_shadow.png`, Pip's "Who'd sponsor a graveyard?", sets `V135=13`, `V102=15`!),
        Canon Hidden Z-Crystal **`PSYCHIUMZ`** (`TRIAL_EVENTS.yaml`, `badges >= 13`, humming standing stone!),
        Hindmoor Staithe with Captain **Edda** & *Dovetail*, Ch15 Glassfall Sliver #2 in shallow pool (`S893`),
        Canon Secret **Walk-Backwards Cottage** (`S892`), Deep Mirror-Pool night-ferry vision, unused PBS
        **Mirror Reflection** duel (`[REFLECTION, ???]`), & 3 verified PBS trainers (`Morgane`, `Baz`, `Gloam`)!
  - 783 Duneholt Undersands (56x54, TS 61 PF Rejuv Forge, Primal Magma-and-Sand Cavern, :DESERT):
      * LIVE South Well-Ascent Shaft `(26..28, 49)` -> `204 Duneholt - Aquifer Quarter (11, 20, down)`!
      * LIVE East Collapse Fossil Tunnel `(52, 24..28)` <-> `788 Stonesleep (4, 25, right)`!
      * Glowing `PF Magma` rivers & fissures (0 walkable magma!), 4-5 row volcanic & sandstone cliffs (`cvL4`,
        `cvH4`), riveted iron-grate escort catwalks casting `depthkit` shadows, Sahar's Dig Foreman Rest Camp,
        EXHAUSTIVE BFS-PROVEN 2-SEAL UNOWN MAGMA-GATE PUZZLE (`S894` West Obelisk -> opens solid sprite Gate A;
        `S895` East Aquifer Obelisk -> opens solid sprite Gate B to Inner Glyph Chamber; honors `S301`, proves
        `GATE ok` + `walk_from` + `0 warnings`!), **Unown Glyph Chamber** (`S896` Ch14 Glassfall Sliver #5,
        Sahar reading "The Year of Two Weathers"), **GROUDON `:GROUDON_UNDERSANDS` MULTI-BAR BOSS CHAMBER**
        (sets `S140`, `V109=2`, `V135=12`), & 2 verified PBS trainers (`Lorimer`, `Halden`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py
"""
import os
import random
import sys
from collections import deque

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import lumenkit as LK
from cavekit import FLOOR, TER
import rcompose as RC
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6d_waystations as P6D
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import _paint_grass_patches
from batch6h_elowen_royal_way import _clear_pads_safe, _verify_no_walkable_water
from batch6i_isenmar_bride_whalebone import _assert_no_stump_big, _restore_brazier_flames
from batch6j_zenith_verdigris import _trainer_ev
from batch6j_widdershins_kingsmead_barrows import _scatter_canopy_accents
import wyrmrest_gym as WG
import sovereigns_ascent as SA

TID_LUMEN = 60   # 773 The Vertebrae, 780 The Jawbone Ridge, 781 Hindmoor
TID_FORGE = 61   # 783 Duneholt Undersands

POS_773 = [0, 21, 3]
POS_780 = [0, 20, 2]
POS_781 = [0, 25, 17]
POS_783 = [0, 17, 2]

# Canonical Story Flags (`design/FLAGS.md`)
S_CH14_GROUDON_DONE = 140
S_PUZZLE_SKIP = 301
V_STORY_CHAPTER = 102
V_DUNEHOLT_WELL = 109
V_CH14_STEP = 135
V_CH15_STEP = 136

# Local Batch 6K Part A Switches (strictly >= S887 — verified 0 collisions repo-wide!)
S_HOLLOW_DRUM_773 = 887     # 773 The Vertebrae: Canon Secret Hollow 4th Stone Drum
S_DRILL_NINE_773 = 888      # 773 The Vertebrae: Meridian Survey Post Drill Nine report
S_TOOTH_CAVE_780 = 889      # 780 The Jawbone Ridge: Canon Secret Cave in the Largest Tooth
S_SLIVER_780 = 890          # 780 The Jawbone Ridge: Ch15 Glassfall Sliver #1 at Highest-Tooth Cairn
S_AIRSHIP_781 = 891         # 781 Hindmoor: Ch14 Cliffhanger Meridian Sponsor Airship Flyover Cutscene
S_BACK_COTTAGE_781 = 892    # 781 Hindmoor: Canon Secret Walk-Backwards Moor Cottage
S_SLIVER_781 = 893          # 781 Hindmoor: Ch15 Glassfall Sliver #2 in shallow standing pool
S_SEAL_A_783 = 894          # 783 Duneholt Undersands: West Telluric Unown Seal Obelisk A
S_SEAL_B_783 = 895          # 783 Duneholt Undersands: East Aquifer Valve Seal Obelisk B
S_SLIVER_783 = 896          # 783 Duneholt Undersands: Ch14 Glassfall Sliver #5 in Unown Glyph Chamber

# Register Prismfall v2 5- and 6-row tall cliff kits for Batch 6K
for base, rows, name in (
    ('sdc', 5, 'sdc5_k6'),
    ('sdc', 6, 'sdc6_k6'),
    ('lmw', 5, 'lmw5_k6'),
    ('lmw', 6, 'lmw6_k6'),
    ('rw', 5, 'rw5_k6'),
    ('rw', 6, 'rw6_k6'),
):
    if name not in K.KITS and base in K.KITS:
        DK.extend_cliff_rows(base, total_rows=rows, register_as=name)


# =================================================================================================
# PURE-MODEL EXHAUSTIVE BFS PUZZLE & REACHABILITY PROOF FOR 783 DUNEHOLT UNDERSANDS
# =================================================================================================
def verify_undersands_783_bfs():
    """Exhaustively prove 783 Duneholt Undersands 2-Seal Magma-Gate Puzzle: 0 bypasses, 0 soft-locks!"""
    # Zones:
    #   0 = South Well-Ascent & West Telluric Gallery (Seal Obelisk A -> opens solid Gate A on East Bridge)
    #   1 = East Aquifer & Collapse-Tunnel Gallery (Seal Obelisk B -> opens solid Gate B to Glyph Chamber)
    #   2 = North Unown Glyph Chamber & Groudon Multi-Bar Boss Arena!
    init = (0, 0, 0)  # (zone, seal_a, seal_b)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None
    while q:
        (z, sa, sb), d = q.popleft()
        if z == 1 and not sa:
            bypass = True
        if z == 2:
            if not (sa and sb):
                bypass = True
            elif min_win is None:
                min_win = d
        nxts = []
        if z == 0:
            if not sa:
                nxts.append((0, 1, sb))
            if sa:
                nxts.append((1, sa, sb))
        elif z == 1:
            if sa:
                nxts.append((0, sa, sb))
            if not sb:
                nxts.append((1, sa, 1))
            if sb:
                nxts.append((2, sa, sb))
        elif z == 2:
            if sb:
                nxts.append((1, sa, sb))
        for ns in nxts:
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))
    assert not bypass, '783 Duneholt Undersands PUZZLE BYPASS!'
    assert min_win is not None, '783 Duneholt Undersands UNSOLVABLE!'
    for st in dist:
        q2 = deque([st])
        seen = {st}
        while q2:
            z, sa, sb = q2.popleft()
            nxts = []
            if z == 0:
                if not sa:
                    nxts.append((0, 1, sb))
                if sa:
                    nxts.append((1, sa, sb))
            elif z == 1:
                if sa:
                    nxts.append((0, sa, sb))
                if not sb:
                    nxts.append((1, sa, 1))
                if sb:
                    nxts.append((2, sa, sb))
            elif z == 2:
                if sb:
                    nxts.append((1, sa, sb))
            for ns in nxts:
                if ns not in seen:
                    seen.add(ns)
                    q2.append(ns)
        assert any(s[0] == 2 for s in seen) and any(s[0] == 0 for s in seen), f'783 SOFT-LOCK from {st}!'
    print(f'  [783 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} | 0 bypasses | 0 soft-locks!')
    return len(dist), min_win


# =================================================================================================
# 1. MAP 773 — THE VERTEBRAE (64x120, TS 60 PF Rejuv Lumen, Ossaria Bone-Drum Ascent, :MOUNTAIN)
#    EXACT INBOUND FROM 360 CRAGHOLM:       (32, 2, down)
#    EXACT INBOUND FROM 761 SPINEFALL:      (32, 114, up)
#    LIVE NORTH EXIT:  (30..34, 0)   -> 360 Cragholm (44, 72, up)
#    LIVE SOUTH EXIT:  (30..34, 119) -> 761 Spinefall Gorge (36, 2, down)
#    LIVE WEST SPUR:   (0, 56..60)   -> 780 The Jawbone Ridge (92, 28, left)
# =================================================================================================
def build_773():
    """The Vertebrae: 64x120 monumental Ossarian stone-drum switchback causeway ascending to Cragholm!"""
    W, H = 64, 120
    rng = random.Random(77301)
    kdict = {1: 'sdc5_k6', 2: 'sdc6_k6', 3: 'sdc6_k6', 4: 'sdc6_k6', 'default': 'sdc6_k6'}
    m = K.RMap(W, H, TID_LUMEN, seed=77301, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Four-Tier Ossarian Drum-Stair Ascent (5-6 Row Sheer Sandstone Cliffs!) ---
    # Tier 1 (`ht=1`, South Spinefall Arrival Shelf, y=94..120)
    # Tier 2 (`ht=2`, Lower Drum Switchback & Meridian Survey Post, y=62..93 -> 6-row cliff y=94..99)
    # Tier 3 (`ht=3`, Mid-Ridge Third Vertebra Drum, Hollow Drum Overlook & West Jawbone Spur, y=30..61 -> 6-row cliff y=62..67)
    # Tier 4 (`ht=4`, High Cragholm Lift-Tower Rim & Upper Causeway, y=0..29 -> 6-row cliff y=30..35)
    m.ht[:] = 1
    m.ht[62:94, 0:64] = 2
    m.ht[30:62, 0:64] = 3
    m.ht[0:30, 0:64] = 4

    # Carve dramatic flanking chasms on lower/mid tiers to frame the central stone-drum causeway!
    m.ht[102:120, 0:18] = 2      # SW Framing Canyon Buttress
    m.ht[102:120, 46:64] = 2     # SE Framing Canyon Buttress
    m.ht[70:86, 0:10] = 3        # West Lower Buttress
    m.ht[70:86, 54:64] = 3       # East Lower Buttress
    m.ht[36:52, 54:64] = 4       # East High Buttress framing the Hollow Drum overlook!

    # Three Grand 6-Row Drum-Stair Flights alternating switchback left-right-center up the spine!
    m.stairs(16, 93, w=4, n=6, c='g')    # Flight 1 (West Switchback, ht=2 -> ht=1, lands y=99!)
    m.stairs(44, 61, w=4, n=6, c='g')    # Flight 2 (East Switchback, ht=3 -> ht=2, lands y=67!)
    m.stairs(29, 29, w=6, n=6, c='g')    # Flight 3 (Grand Central Vertebra Stair, ht=4 -> ht=3, lands y=35!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Deep Canyon Chasm Water Channels & Animated Waterfalls (0 Walkable Water!) ---
    chasm = np.zeros((H, W), dtype=bool)
    # South-tier ravine streams flanking the First Drum Causeway (`y=101..111`)
    chasm[102:111, 20:28] = True
    chasm[102:111, 36:44] = True
    # Mid-tier gorge river crossing beneath the Survey Post Bridge (`y=72..82`)
    chasm[73:82, 12:52] = True
    # Upper-tier gorge chasm crossing beneath the Third Vertebra Causeway (`y=40..49`)
    chasm[41:49, 14:50] = True
    # High-rim twin canyon pools flanking Cragholm's lift approach (`y=12..21`)
    chasm[12:22, 6:22] = True
    chasm[12:22, 42:58] = True
    chasm &= (~m.cliff)
    P6A._paint_auto_mask(m, chasm, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[chasm] = 0

    # --- 3. Sculpt Round Stone-Drum Switchback Highway & Value-Separated Sandstone Tiers ---
    road = np.zeros((H, W), dtype=bool)
    road[111:120, 29:36] = True          # South Spinefall Arrival (`(32, 114)` & `(32, 119)` spotless!)
    road[98:113, 28:37] = True           # Drum 1 Causeway!
    road[98:104, 15:36] = True           # Approach to Flight 1 (x=16..19)
    road[83:94, 15:23] = True            # Tier 2 West Landing
    road[82:88, 15:48] = True            # Tier 2 Meridian Survey Post Promenade!
    road[67:86, 29:36] = True            # Central Bridge over Mid-Gorge River (`y=72..83`)!
    road[67:73, 29:49] = True            # Approach to Flight 2 (x=44..47)
    road[55:62, 41:52] = True            # Tier 3 East Landing & Hollow Drum Spur!
    road[55:61, 0:51] = True             # West Jawbone Ridge Spur (`(0, 56..60)` & `(4, 58)` spotless!)
    road[49:57, 27:37] = True            # Third Vertebra Drum Plaza!
    road[35:52, 29:36] = True            # Drum 3 Causeway Bridge across Upper Chasm (`y=40..50`)!
    road[35:41, 26:39] = True            # Foot of Grand Central Flight 3 (x=29..34)
    road[22:30, 26:39] = True            # Tier 4 High Rim Landing
    road[0:25, 29:36] = True             # North Cragholm Approach (`(32, 2)` & `(32, 0)` spotless!)
    road[6:12, 16:48] = True             # High Lift-Tower Overlook Promenade!

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                # Round stone-drum stepping paving along the main spine!
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if (28 <= x <= 36 or m.ht[y, x] >= 3) else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else t_shale[(x + y) % 4]

    # --- 4. THREE DRAMATIC DRUM-CAUSEWAY BRIDGES & CASCADE WATERFALLS! ---
    bridges = [
        P6A._paint_bridge_v(m, 30, 34, 72, 83, style='fw'),     # Mid-Gorge Timber & Bone Bridge
        P6A._paint_bridge_v(m, 30, 34, 40, 50, style='grate'),  # Upper Chasm Meridian Grate Span
        P6A._paint_bridge_h(m, 16, 26, 76, 79, style='fw'),     # West Survey Post Side-Bridge
    ]
    P6FA._paint_waterfall(m, 16, 18, 62, 67, bottom_row=True)
    P6FA._paint_waterfall(m, 46, 48, 30, 35, bottom_row=True)

    # Wild Ossaria Mountain Grass shelves (`K.SH_TALL`)
    grass_rects = [
        (20, 112, 26, 117), (38, 112, 44, 117),
        (24, 88, 35, 92), (40, 88, 50, 92),
        (5, 50, 14, 54), (16, 51, 24, 54),
        (8, 23, 21, 28), (43, 23, 56, 28),
        (8, 2, 22, 6), (42, 2, 56, 6),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Landmarks: Fossil Vertebra Arches, Meridian Drill-Nine Survey Post & Cragholm Lift-Towers! ---
    bldgs = []
    # Meridian Survey Post on Tier 2 (`x=36..49, y=82..86`)!
    P6A._stamp_into(m, W, H, 'wr_tent_w', 38, 82, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_mast', 45, 81, solid=True, top_rows=3, record_bldg=bldgs)     # Humming Drill-Mast!
    P6A._stamp_into(m, W, H, 'lm_gen', 43, 84, solid=True, top_rows=1)
    # Colossal Fossil Vertebra Arches spanning the central drum causeway!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 29, 104, solid=False, top_rows=4)   # Drum 1 Arch!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 29, 50, solid=False, top_rows=4)    # THIRD VERTEBRA ARCH!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 29, 14, solid=False, top_rows=4)    # High Cragholm Approach Arch!

    brazier_coords = [(28, 114), (36, 114), (36, 86), (27, 54), (37, 54), (28, 8), (36, 8)]
    for nm, px, py in (
        ('pf_roadstone', 32, 52),       # Warm Rock under the Third Vertebra (`THIRD_VERTEBRA`, base 32,53!)
        ('pf_shrine', 50, 56),          # Hollow 4th Stone Drum (`S887`, base 50,58!)
        ('lm_banner', 37, 83), ('lm_banner', 48, 83),   # Meridian Sunburst Survey Banners!
        ('lm_pylon', 26, 5), ('lm_pylon', 38, 5),       # Cragholm Lift-Tower Framing Pylons!
        ('pf_whalebone', 10, 86), ('pf_whalebone', 50, 10),
        ('nr_colfall', 22, 100), ('nr_colfall', 42, 68),
        ('sk_rock_big', 20, 36), ('sk_rock_big', 42, 36),
        ('pf_signpost', 28, 116),       # South Vertebrae Trailhead Sign (base 28,117!)
        ('pf_signpost', 6, 55),         # West Jawbone Ridge Spur Sign (base 6,56!)
        ('pf_signpost', 28, 4),         # North Cragholm Rim Sign (base 28,5!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~chasm) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_red', 'nt_olive', 'sk_boulder', 'fw_stone'), count=75)
    for y in range(6, H - 3):
        for x in range(3, W - 3):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.05:
                    m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1')))

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (32, 0), (32, 2), (32, 114), (32, 119), (0, 58), (4, 58),
        (17, 93), (17, 99), (45, 61), (45, 67), (31, 29), (31, 35),
        (32, 54), (32, 55), (50, 59), (41, 86), (32, 77), (32, 45),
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
    print(f'  [773 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 360/761/780 Warps, THIRD_VERTEBRA Trial, Drill Nine Post, Hollow Drum & Trainers! ---
    E = []
    P6A._warp_strip(E, 'North Gate to Cragholm', [(x, 0) for x in range(30, 35)], 360, 44, 72, 'up', se='Door enter')
    P6A._warp_strip(E, 'South Rim to Spinefall Gorge', [(x, 119) for x in range(30, 35)], 761, 36, 2, 'down', se='Door exit')
    P6A._warp_strip(E, 'West Spur to The Jawbone Ridge', [(0, y) for y in range(56, 61)], 780, 92, 28, 'left', se='Door enter')

    # CANON TRIAL EVENT (`TRIAL_EVENTS.yaml` & `152_Talk_Megas.rb`): THIRD_VERTEBRA (`OS_TYRANT_HEART`)!
    # Graphic-less action event on the warm fossil vertebra rock at (32, 53) -> STANDON = 0!
    third_vert_rb = (
        'if defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:THIRD_VERTEBRA) rescue false)\n'
        '  pf_trial_talk(:THIRD_VERTEBRA)\n'
        'else\n'
        '  pbMessage(_INTL("A vertebra the size of a house. The rock under it is warm."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Third Vertebra (OS_TYRANT_HEART)', 'at': [32, 53],
        'pages': [{'trigger': 'action', 'commands': [{'script': third_vert_rb}]}],
    })

    # CANON MERIDIAN SURVEY POST (`story/33_SCRIPT_CH14.md` L67, `S888`): Drill Nine Lineman & Rest Camp!
    drill_rb = (
        f'if $game_switches[{S_DRILL_NINE_773}]\n'
        '  pbMessage(_INTL("Meridian Lineman: Lattice-drill Nine keeps humming deeper into the Bone Sands. Nobody told the mountain Kassan signed a hundred-year lease."))\n'
        '  if pbConfirmMessage(_INTL("Rest your team by the Survey Post brazier?"))\n'
        '    pbSEPlay("Heal party", 80, 100)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("Lineman: All patched up. Watch your step on the third switchback drum."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Meridian Lineman: Lattice-drill Nine. Kassan\'s lease. Everything under this mountain\'s Meridian\'s for a hundred years. ...Nobody told the mountain, mind."))\n'
        '  pbMessage(_INTL("Lineman: Here — spare Protective Pads from our drill crate. You\'ll want them if the sandstone kicks up."))\n'
        '  pbSEPlay("Item get", 85, 100) rescue nil\n'
        '  pbReceiveItem(:PROTECTIVEPADS)\n'
        f'  $game_switches[{S_DRILL_NINE_773}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Meridian Survey Lineman (Drill Nine)', 'at': [41, 85],
        'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': drill_rb}]}],
    })

    # CANON SECRET (`ROUTES.yaml`, `S887`): "One drum is hollow."
    hollow_rb = (
        f'if $game_switches[{S_HOLLOW_DRUM_773}]\n'
        '  pbMessage(_INTL("You tap the fourth stone drum. A deep, resonant boom rolls across the canyon — the hollow chamber inside is empty now."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  pbMessage(_INTL("You knock against the weathered stone drum — and it answers with a hollow drumbeat! Reaching inside the marrow-cavity, you draw out a fossil-sealed cache!"))\n'
        '  pbReceiveItem(:HARDSTONE)\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_HOLLOW_DRUM_773}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hollow Stone Drum Secret', 'at': [50, 58],
        'pages': [{'trigger': 'action', 'commands': [{'script': hollow_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:MOUNTAIN`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Deep Works Fitter Brace', (22, 85), 'trainer_ENGINEER', 'right',
        'ENGINEER', 'Brace',
        'Meridian Deep Works survey crew! Nobody passes Drill Nine without checking their footing against my steel team!',
        'Kassan leased the mountain, not the road. Fair enough — climb on up to Cragholm.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Vertebrae Climber Anselm', (34, 24), 'trainer_HIKER', 'left',
        'HIKER', 'Anselm',
        'Every stone drum on this stair was once a bone! Let us see if your team has the wind for Cragholm\'s lift towers!',
        'Rope, piton, prayer — and you made it up the Vertebrae without breaking a sweat!',
        field='MOUNTAIN', sight=3,
    ))

    # Atmospheric Ossaria Mountain Followers, Signs & Collectibles
    E.append(P6A._follower('Ridge Rhydon', (28, 106), 'RHYDON', 'right',
                           'A heavy Rhydon braces its horn against the first fossil drum, unbothered by the mountain gale.'))
    E.append(P6A._follower('Canyon Gliscor', (18, 57), 'GLISCOR', 'down',
                           'A sleek Gliscor rides the canyon updraft along the West Spur toward Jawbone Ridge!'))
    E.append(P6A._follower('Drum-Stair Lairon', (40, 26), 'LAIRON', 'left',
                           'An iron-plated Lairon scrapes sparks along the sandstone kerb beneath Cragholm\'s rim.'))
    E.append(P6A._follower('Crag Archeops', (22, 9), 'ARCHEOPS', 'right',
                           'A plumed Archeops perches proudly on the high rim, peering down across the Vertebrae!'))
    E.append(P6A._sign('South Vertebrae Trailhead Sign', (28, 117),
                       "THE VERTEBRAE (Ossaria, :MOUNTAIN).\n↑ Cragholm Lift Towers (360) · ← The Jawbone Ridge (780) · ↓ Spinefall Gorge (761)\n'Each drum a step, each step a bone.'"))
    E.append(P6A._sign('West Jawbone Spur Sign', (6, 56),
                       "← WEST RIDGE SPUR: THE JAWBONE RIDGE (780) & VIGIL (770).\nMind the toothed cliffs and western smoke."))
    E.append(P6A._sign('North Cragholm Rim Sign', (28, 5),
                       "↑ CRAGHOLM CANYON CAPITAL (360).\nMeridian Deep Works notice: Authorised personnel — MIND YOUR HEADS."))
    E.append(P6A._item_ball((14, 89), 'HYPERPOTION'))
    E.append(P6A._item_ball((47, 70), 'DUSKBALL'))
    E.append(P6A._hidden_item((48, 8), 'ROCKGEM'))

    P6A._seal_cells(Lr, TID_LUMEN, [(28, 117), (6, 56), (28, 5), (32, 53), (50, 58)] + brazier_coords)
    _assert_no_stump_big(Lr, '773 The Vertebrae')
    _verify_no_walkable_water(Lr, TID_LUMEN, '773 The Vertebrae')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(32, 114), label='773 The Vertebrae',
        check_rubric=False, outdoor=True,
        must_be_clear=[(32, 2), (32, 0), (32, 114), (32, 119), (0, 58), (4, 58), (32, 54), (41, 86)],
    )

    spec = {
        'id': 773,
        'name': 'The Vertebrae',
        'parent': 360,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Wind - Isenmar', 'bgs_volume': 50},
        'field': 'MOUNTAIN',
        'tone': [12, 4, -10, 6],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_773,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(773, Lr, spec, '773_the_vertebrae.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py (Batch 6K): 773 The Vertebrae (64x120, TS 60, <-> 360, 761 & 780, THIRD_VERTEBRA + Drill Nine).\n')
    return Lr


# =================================================================================================
# 2. MAP 780 — THE JAWBONE RIDGE (96x58, TS 60 PF Rejuv Lumen, Monumental Bleached-Ridge Pass, :MOUNTAIN)
#    EXACT INBOUND FROM 770 VIGIL:         (4, 28, right)
#    LIVE WEST EXIT:        (0, 26..30)  -> 770 Vigil (73, 34, left)
#    LIVE EAST EXIT:        (95, 26..30) -> 773 The Vertebrae (4, 58, right)
#    LIVE NORTH HEADFRAME:  (47..49, 14) -> 784 Darkglass Mine 1F (22, 44, up)
#    LIVE SOUTH-EAST RIM:   (76..80, 57) -> 788 Stonesleep (30, 4, down)
# =================================================================================================
def build_780():
    """The Jawbone Ridge: 96x58 monumental bleached-sandstone toothed skyline pass!"""
    W, H = 96, 58
    rng = random.Random(78001)
    kdict = {1: 'sdc5_k6', 2: 'sdc6_k6', 3: 'sdc6_k6', 'default': 'sdc6_k6'}
    m = K.RMap(W, H, TID_LUMEN, seed=78001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Three-Tier Toothed Jawbone Skyline (5-6 Row Bleached Sandstone Cliffs!) ---
    # Tier 1 (`ht=1`, West Vigil Arrival, Central Canyon Gorge, South-East Stonesleep Basin, y=34..58)
    # Tier 2 (`ht=2`, Mid-Jawbone Ridge Promenade, Dead-Tree Resin Shelf & West Overlook, y=18..35)
    # Tier 3 (`ht=3`, High Crest — Darkglass Mine Headframe, Highest-Tooth Cairn & Largest-Tooth Cave, y=0..18)
    m.ht[:] = 1
    m.ht[0:36, 0:96] = 2         # Continuous Mid-Jawbone Ridge Terrace (cliff y=36..41!)
    m.ht[0:18, 12:88] = 3        # High Serrated Jawbone Crest (cliff y=18..23!)
    # Carve central lower gorge notch (`x=34..62, y=30..52`) for dramatic twin ridge bridges!
    m.ht[30:56, 34:62] = 1
    # Framing south-west & south-east rim buttresses (keep SE Stonesleep trail x=74..83 open!)
    m.ht[46:58, 0:24] = 2
    m.ht[46:58, 86:96] = 2

    # Four 6-Row Canyon Stairways linking West Vigil, Lower Gorge, Mid-Ridge & High Darkglass Crest!
    m.stairs(18, 35, w=4, n=6, c='g')    # West Gorge Descent Stair (`ht=2 -> ht=1`, lands y=41!)
    m.stairs(68, 35, w=4, n=6, c='g')    # East Stonesleep Descent Stair (`ht=2 -> ht=1`, lands y=41!)
    m.stairs(24, 17, w=4, n=6, c='g')    # NW Crest Stair to Highest-Tooth Cairn (`ht=3 -> ht=2`, lands y=23!)
    m.stairs(64, 17, w=4, n=6, c='g')    # NE Crest Stair to Darkglass Headframe & Tooth Cave (`ht=3 -> ht=2`, lands y=23!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Deep Shadowed Gorge River & Dry-Tide Ravine Pools (0 Walkable Water!) ---
    gorge = np.zeros((H, W), dtype=bool)
    gorge[37:54, 38:58] = True           # Central Canyon Gorge Basin spanned by Mid-Ridge & Lower Bridges!
    gorge[5:13, 15:23] = True            # NW Mirage Tarn
    gorge[43:52, 26:33] = True           # SW Gorge Pool
    gorge &= (~m.cliff)
    P6A._paint_auto_mask(m, gorge, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[gorge] = 0

    # --- 3. Sculpt Continuous Jawbone Ridge Highway, Darkglass Spur & Stonesleep Descent ---
    road = np.zeros((H, W), dtype=bool)
    road[25:32, 0:34] = True             # West Vigil Arrival Road (`(4, 28)` & `(0, 28)` spotless!)
    road[25:32, 62:96] = True            # East Vertebrae Ridge Road (`(92, 28)` & `(95, 28)` spotless!)
    road[26:31, 31:65] = True            # Central High-Jawbone Bridge Axis (`x=34..62`!)
    road[22:36, 17:23] = True            # West Stair Link
    road[22:36, 67:73] = True            # East Stair Link
    road[41:46, 17:74] = True            # Lower Canyon Gorge Trail (crossed by Lower Bridge `x=36..60`!)
    road[41:58, 75:82] = True            # SE Descent to 788 Stonesleep (`(78, 54)` & `(78, 57)` spotless!)
    road[12:24, 23:29] = True            # NW Crest Stair Approach
    road[12:24, 63:69] = True            # NE Crest Stair Approach
    road[11:17, 23:82] = True            # High Jawbone Crest Promenade (Darkglass Headframe `(48, 14)` & Tooth Cave!)

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] == 3 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else t_shale[(x + y) % 4]

    # --- 4. Twin Gorge Bridges spanning the Jawbone Ravine! ---
    bridges = [
        P6A._paint_bridge_h(m, 34, 62, 26, 29, style='grate'),  # High Jawbone Iron-Grate Span!
        P6A._paint_bridge_h(m, 36, 60, 42, 45, style='fw'),     # Lower Canyon Timber Span!
    ]

    # Wild Jawbone Ridge Grass (`[780]` Land encounters, `K.SH_TALL`)
    grass_rects = [
        (6, 20, 14, 24), (76, 19, 90, 24),
        (5, 32, 15, 34), (75, 32, 88, 34),
        (28, 5, 42, 10), (54, 5, 68, 10),
        (26, 48, 35, 54), (60, 48, 72, 54),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Landmarks: Bleached Bone-Teeth Spires, Darkglass Headframe, Dead Resin Tree & Tooth Cave! ---
    bldgs = []
    # DARKGLASS MINE HEADFRAME (`x=47..49, y=12..14` -> portal at `(47..49, 14)`!)
    P6A._stamp_into(m, W, H, 'pf_minemouth', 47, 12, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_mast', 51, 10, solid=True, top_rows=3, record_bldg=bldgs)       # Headframe Derrick!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 82, 20, solid=True, top_rows=2, record_bldg=bldgs)  # Ridge Rest Camp!
    # Monumental Bleached Bone-Teeth Skyline along the northern crest!
    for tx, ty in ((20, 3), (34, 2), (44, 3), (54, 2), (66, 3), (78, 3)):
        P6A._stamp_into(m, W, H, 'pf_seastack', tx, ty, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 45, 25, solid=False, top_rows=4)   # Jawbone Center Arch!

    brazier_coords = [(8, 25), (88, 25), (45, 15), (51, 15), (81, 24), (74, 53)]
    for nm, px, py in (
        ('nt_deadtree', 13, 30),        # Resin Dead Tree (`BUGINIUMZ` Z-Crystal, base 13,32!)
        ('pf_roadstone', 28, 12),       # Highest-Tooth Cairn (Ch15 Sliver #1 `S890`, base 28,13!)
        ('pf_shrine', 79, 11),          # Cave in the Largest Tooth Secret (`S889`, base 79,13!)
        ('pf_lantern', 46, 14),         # Lantern Hollow lantern hung on the Directorate notice!
        ('lm_banner', 50, 13),          # Meridian Directorate quarantine notice banner!
        ('pf_whalebone', 10, 40), ('pf_whalebone', 60, 36),
        ('nr_colfall', 32, 33), ('nr_colfall', 64, 33),
        ('pf_signpost', 6, 25),         # West Vigil Gate Sign (base 6,26!)
        ('pf_signpost', 44, 15),        # Darkglass Headframe Sign (base 44,16!)
        ('pf_signpost', 74, 52),        # SE Stonesleep Descent Sign (base 74,53!)
        ('pf_signpost', 90, 25),        # East Vertebrae Sign (base 90,26!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~gorge) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_red', 'nt_olive', 'sk_boulder', 'fw_stone'), count=70)
    for y in range(5, H - 3):
        for x in range(3, W - 3):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.05:
                    m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1')))

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (0, 28), (4, 28), (92, 28), (95, 28), (48, 14), (48, 15), (48, 16),
        (78, 54), (78, 57), (19, 35), (19, 41), (69, 35), (69, 41),
        (25, 17), (25, 23), (65, 17), (65, 23), (28, 14), (79, 14), (13, 33),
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
    print(f'  [780 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 770/773/784/788 Warps, BUGINIUMZ Z-Crystal, Sliver #1, Tooth Cave & 3 Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Gate to Vigil', [(0, y) for y in range(26, 31)], 770, 73, 34, 'left', se='Door enter')
    P6A._warp_strip(E, 'East Ridge to The Vertebrae', [(95, y) for y in range(26, 31)], 773, 4, 58, 'right', se='Door enter')
    P6A._warp_strip(E, 'Darkglass Mine Headframe Portal', [(47, 14), (48, 14), (49, 14)], 784, 22, 44, 'up', se='Door enter')
    # Gate 780 -> 788 Stonesleep descent on S140 (CH14_GROUDON_DONE collapse) to prevent pre-collapse sequence breaks!
    for _sx in range(76, 81):
        E.append({
            'type': 'event',
            'name': f'South-East Trail to Stonesleep {_sx}',
            'at': [_sx, 57],
            'pages': [
                {
                    'trigger': 'touch', 'through': True,
                    'commands': [
                        'Loose red shale and deep sandstone fissures choke the rim trail down to Stonesleep. There is no safe footing until the rock gives way.',
                        {'script': 'pbMoveRoute($game_player, [PBMoveRoute::UP], true)'},
                    ],
                },
                {
                    'cond': {'switch': 140},
                    'trigger': 'touch', 'through': True,
                    'commands': [
                        {'se': 'Door enter'},
                        {'transfer': {'map': 788, 'x': 30, 'y': 4, 'dir': 'down'}},
                    ],
                },
            ],
        })

    # CANON HIDDEN Z-CRYSTAL (`TRIAL_EVENTS.yaml` & `Z_MOVES.md`): BUGINIUMZ (`badges >= 13`, dead tree resin!)
    E.append(P6D._z_crystal_event(
        780, (13, 32), 'BUGINIUMZ',
        hint_text='Amber resin pools in the split bark of this dead ridge-pine, glimmering faintly lime-green. (Wait until you hold 13 Badges and your ring.)',
        found_text='Set deep in the golden resin of the dead tree: a bright emerald-lime Z-Crystal!',
        done_text='Only dry amber sap remains in the split bark of the dead ridge-pine.',
        req_badges=13,
        name='Z-Crystal: BUGINIUMZ',
    ))

    # CANON CH15 GLASSFALL SLIVER #1 (`story/34_SCRIPT_CH15.md` L115, `S890`): Highest-Tooth Cairn!
    sliv_780_rb = (
        f'if $game_switches[{S_SLIVER_780}]\n'
        '  pbMessage(_INTL("The cairn on the highest white tooth stands quietly against the mountain wind."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Tucked beneath the wind-scoured capstone of the highest jaw-tooth gleams a shard of colourless glass — a Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_780}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Highest-Tooth Cairn (Glassfall Sliver)', 'at': [28, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_780_rb}]}],
    })

    # CANON SECRET (`ROUTES.yaml`, `S889`): "A cave in the largest tooth."
    tooth_rb = (
        f'if $game_switches[{S_TOOTH_CAVE_780}]\n'
        '  pbMessage(_INTL("Inside the hollowed crest of the largest stone tooth, the wind whistles like an ancient flute."))\n'
        'else\n'
        '  pbSEPlay("Mining reveal", 90, 100) rescue pbSEPlay("Item get", 90, 100)\n'
        '  pbMessage(_INTL("A narrow cleft opens right inside the largest white tooth of the ridge! Within lies an old prospector\'s stash!"))\n'
        '  pbReceiveItem(:ROCKGEM)\n'
        '  pbReceiveItem(:DUSKBALL)\n'
        f'  $game_switches[{S_TOOTH_CAVE_780}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Cave in the Largest Tooth Secret', 'at': [79, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': tooth_rb}]}],
    })

    # CANON TELESCOPE HIKER (`story/34_SCRIPT_CH15.md` L116) & RIDGE REST CAMP
    E.append(P6A._npc('Telescope Hiker (War-Smoke Watch)', (21, 14), 'trainer_HIKER', 'left', [
        'Hiker: That brown wall on the western sky is Skaldfast under smoke. Through my glass you can see the dragons go round it, very small, like flies round a lamp.',
        'Hiker: I cannot stop watching. I have tried.',
    ]))
    rest_780_rb = (
        'pbMessage(_INTL("Ridge Scout: Cragholm says these white teeth were cut by ancient masons; Vigil swears they grew out of the sand. Rest by our camp fire?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP at the Ridge Camp?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Ridge Scout: Darkglass Mine\'s headframe sits straight north on the crest — and Stonesleep\'s fossil basin lies down the southeast rim."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Jawbone Ridge Scout (Rest Camp)', 'at': [83, 25],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': rest_780_rb}]}],
    })

    # 3 VERIFIED PBS TRAINERS (`:MOUNTAIN`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Ridge Hiker Njal', (29, 28), 'trainer_RUINMANIAC', 'down',
        'RUINMANIAC', 'Njal',
        'The teeth of Jawbone Ridge sharpen every trainer who walks between Vigil and Cragholm! Show me your grit!',
        'Steady footing! The mountain wind did not slow you down one step.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Jawbone Ace Wilbur', (62, 28), 'trainer_COOLTRAINER_M', 'left',
        'COOLTRAINER_M', 'Wilbur',
        'High ridge, open sky, zero shelter! My alloy team thrives on the Jawbone\'s sheer cliffs!',
        'Well fought! You handle high-altitude battles like a seasoned Warden.',
        field='MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Ashkaar Deserter Vela', (52, 43), 'trainer_COOLTRAINER_F', 'up',
        'COOLTRAINER_F', 'Vela',
        'Don\'t stare at the burn marks on my coat. I\'m not deserting Skaldfast — I\'m going home the long way. Stand aside!',
        '...Good dragons don\'t ask who signed the lease. Go on — east to Cragholm, or south to the fossil beds.',
        field='MOUNTAIN', sight=3,
    ))

    # Atmospheric Followers, Signs & Collectibles
    E.append(P6A._follower('Jawbone Tyranitar', (38, 13), 'TYRANITAR', 'down',
                           'A towering Tyranitar basks beside the bleached jaw-crest, rumbling like distant thunder!'))
    E.append(P6A._follower('Ridge Lycanroc', (72, 28), 'LYCANROC', 'left',
                           'A sharp-eyed Lycanroc watches the canyon rim from the sunlit sandstone shelf.'))
    E.append(P6A._follower('Crest Skarmory', (57, 13), 'SKARMORY', 'down',
                           'A steel-feathered Skarmory preens atop the wind-swept rock near the Darkglass derrick.'))
    E.append(P6A._follower('Basin Garganacl', (75, 48), 'GARGANACL', 'right',
                           'A salt-crusted Garganacl stands guard above the trail descending into Stonesleep.'))
    E.append(P6A._sign('West Vigil Gate Sign', (6, 26),
                       "THE JAWBONE RIDGE (Ossaria, :MOUNTAIN).\n← Vigil & The Grave Glass (770) · ↑ Darkglass Mine (784) · → The Vertebrae (773) · ↘ Stonesleep (788)"))
    E.append(P6A._sign('Darkglass Headframe Notice', (44, 16),
                       "DARKGLASS MINE HEADFRAME (784).\nDirectorate seal: CLOSED BY MANDATE. (A warm Lantern Hollow lantern hangs defiantly on the nail.)"))
    E.append(P6A._sign('SE Stonesleep Rim Sign', (74, 53),
                       "↓ STONESLEEP (788, :BLEED).\nPetrified fossil beds opened by the Duneholt collapse. 'Don't touch anything that looks back.'"))
    E.append(P6A._sign('East Vertebrae Sign', (90, 26),
                       "→ THE VERTEBRAE (773) & CRAGHOLM LIFT TOWERS (360)."))
    E.append(P6A._item_ball((10, 23), 'FULLRESTORE'))
    E.append(P6A._item_ball((32, 51), 'MAXREVIVE'))
    E.append(P6A._hidden_item((69, 13), 'FOSSILIZEDDINO' if False else 'HARDSTONE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(6, 26), (44, 16), (74, 53), (90, 26), (13, 32), (28, 13), (79, 13)] + brazier_coords)
    _assert_no_stump_big(Lr, '780 The Jawbone Ridge')
    _verify_no_walkable_water(Lr, TID_LUMEN, '780 The Jawbone Ridge')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(4, 28), label='780 The Jawbone Ridge',
        check_rubric=False, outdoor=True,
        must_be_clear=[(0, 28), (4, 28), (92, 28), (95, 28), (48, 14), (48, 16), (78, 54), (78, 57)],
    )

    spec = {
        'id': 780,
        'name': 'The Jawbone Ridge',
        'parent': 360,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'MOUNTAIN',
        'tone': [10, 4, -8, 10],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_780,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(780, Lr, spec, '780_the_jawbone_ridge.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py (Batch 6K): 780 The Jawbone Ridge (96x58, TS 60, <-> 770, 773, 784 & 788, BUGINIUMZ + Sliver #1).\n')
    return Lr


# =================================================================================================
# 3. MAP 781 — HINDMOOR (70x64, TS 60 PF Rejuv Lumen, Ch14 Twilight Moor & Airship Cliffhanger, :INVERSE)
#    EXACT INBOUND FROM 770 VIGIL:     (66, 28, left)
#    LIVE EAST EXIT:  (69, 26..30)  -> 770 Vigil (2, 34, right)
#    LIVE WEST EXIT:  (0, 28..32)   -> 790 Downflame Road (80, 28, left)
#    BESPOKE AIRSHIP CUTSCENE: Pictures/pf_meridian_airship.png + Pictures/pf_meridian_airship_shadow.png!
# =================================================================================================
def build_781():
    """Hindmoor: 70x64 eerie twilight Antumbra moor with mirror-pools, PSYCHIUMZ, Edda's staithe & Meridian Airship Flyover!"""
    W, H = 70, 64
    rng = random.Random(78101)
    kdict = {1: 'lmw5_k6', 2: 'lmw6_k6', 3: 'lmw6_k6', 'default': 'lmw6_k6'}
    m = K.RMap(W, H, TID_LUMEN, seed=78101, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Three-Tier Twilight Antumbra Moor & Sea-Loch Staithe (5-6 Row Slate Cliffs!) ---
    # Tier 1 (`ht=1`, Central Standing Mirror-Pools & SW Hindmoor Staithe sea-loch basin, y=24..64)
    # Tier 2 (`ht=2`, East Border-Stones Arrival Terrace x=44..70, West Moorway Shelf x=0..22 & North Standing-Stone Ridge y=0..23)
    # Tier 3 (`ht=3`, NW Fog-Cottage Sanctuary x=4..24, y=0..14!)
    m.ht[:] = 1
    m.ht[0:24, 0:70] = 2         # North Standing-Stone Moor Ridge (cliff y=24..29!)
    m.ht[0:14, 4:24] = 3         # NW Walk-Backwards Cottage Promontory (cliff y=14..19!)
    m.ht[22:37, 46:70] = 2       # East Antumbra Border-Stones Arrival Shelf (`(66, 28)` spotless!)
    m.ht[24:38, 0:18] = 2        # West Downflame Road Departure Shelf (`(4, 30)` spotless!)
    m.ht[50:64, 46:70] = 2       # SE Heather Overlook Buttress!

    # Four 5-6 Row Moorland Slate Stairways!
    m.stairs(49, 36, w=4, n=5, c='g')    # East Border-Stones Descent Stair (`ht=2 -> ht=1`, lands y=41!)
    m.stairs(10, 37, w=4, n=5, c='g')    # West Moorway Stair (`ht=2 -> ht=1`, lands y=42!)
    m.stairs(34, 23, w=4, n=6, c='g')    # Central North Ridge Stair (`ht=2 -> ht=1`, lands y=29!)
    m.stairs(14, 13, w=4, n=6, c='g')    # NW Walk-Backwards Cottage Stair (`ht=3 -> ht=2`, lands y=19!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Eerie Standing Mirror-Pools & SW Sea-Loch (`Still water`, Surfable & Fishable `[781]`, 0 Walkable Water!) ---
    pools = np.zeros((H, W), dtype=bool)
    # Deep Night-Ferry Mirror-Pool (`x=22..40, y=34..45`) — crossed by wooden pier-causeway!
    pools[34:46, 22:41] = True
    # Shallow Glassfall-Sliver Mirror-Pool (`x=46..58, y=10..17`) on North Ridge!
    pools[10:18, 46:59] = True
    # SW Hindmoor Sea-Loch at Edda's Staithe (`x=4..24, y=50..61`)!
    pools[50:62, 4:25] = True
    pools &= (~m.cliff)
    P6A._paint_auto_mask(m, pools, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[pools] = 0

    # --- 3. Sculpt Twilight Moor Causeway, Border Stones Avenue & Edda's Staithe! ---
    road = np.zeros((H, W), dtype=bool)
    road[26:32, 46:70] = True            # East Vigil Arrival & Border Stones Cutscene Corridor (`(66, 28)` spotless!)
    road[28:34, 0:18] = True             # West Downflame Road Exit (`(0, 30)` & `(4, 30)` spotless!)
    road[30:48, 48:54] = True            # East Descent Spur
    road[32:48, 9:15] = True             # West Descent Spur
    road[45:50, 9:54] = True             # Southern Mirror-Moor Highway!
    road[48:64, 38:43] = True            # South Track to 810 The Dry Tide (`(38..42, 63)` Ch14 transit seam!)
    road[30:47, 32:41] = True            # Central Mirror-Pool Causeway & North Stair Link (`x=34..37`)!
    road[17:24, 13:52] = True            # North Standing-Stone Moor Promenade!
    road[7:19, 13:19] = True             # NW Walk-Backwards Cottage Approach!
    road[47:56, 23:32] = True            # SW Hindmoor Staithe Quay Approach!

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] >= 2 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else t_shale[(x + y) % 4]

    # --- 4. Mirror-Pool Causeway Bridge & Edda's Timber Staithe Pier! ---
    bridges = [
        P6A._paint_bridge_v(m, 34, 37, 33, 46, style='fw'),     # Central Standing Mirror-Pool Bridge!
        P6A._paint_bridge_h(m, 16, 26, 53, 55, style='fw'),     # Hindmoor Staithe Timber Jetty (*Dovetail* berth!)
    ]

    # Wild Hindmoor Dark/Ghost Grass (`[781]` Land, `K.SH_TALL`) — parted cleanly around South Track `x=38..42`!
    grass_rects = [
        (57, 22, 64, 25), (55, 32, 64, 35),
        (26, 6, 40, 14), (60, 6, 66, 18),
        (16, 36, 20, 44), (42, 36, 46, 44),
        (31, 52, 36, 59), (44, 52, 64, 58),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Landmarks: Antumbra Border Stones, Humming Standing Stone (PSYCHIUMZ), Cottage & Edda's Staithe! ---
    bldgs = []
    # NW Walk-Backwards Moor Cottage (`S892`, `sh_small` at `(9, 5)` — zero snow!)
    P6A._stamp_into(m, W, H, 'sh_small', 9, 5, solid=True, top_rows=3, record_bldg=bldgs)
    # Moor Lantern Shelter at SW Staithe (`sh_small` at `(26, 48)`)!
    P6A._stamp_into(m, W, H, 'sh_small', 26, 48, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [(54, 26), (54, 31), (33, 21), (38, 21), (25, 52), (8, 33)]
    for nm, px, py in (
        # Antumbra Border Stones framing the Meridian Airship Flyover Cutscene (`x=51..53`)!
        ('pf_roadstone', 52, 24), ('pf_roadstone', 52, 32),
        # South Track to 810 The Dry Tide framing roadstones (`(38..42, 63)`!)
        ('pf_roadstone', 36, 60), ('pf_roadstone', 44, 60),
        # Humming Standing Stone Ring (`PSYCHIUMZ` Z-Crystal at `(42, 19)`!)
        ('pf_shrine', 42, 17),          # Central Humming Standing Stone (base 42,19!)
        ('nt_stonering', 39, 18), ('nt_stonering', 45, 18),
        # Shallow Mirror-Pool Glassfall Sliver Marker (`S893`, base 46,18!)
        ('pf_roadstone', 45, 16),
        # Edda's *Dovetail* Mooring Anchor & Pier Lantern at Hindmoor Staithe!
        ('pf_anchor', 15, 52), ('pf_lantern', 18, 52),
        ('pf_lantern', 48, 26), ('pf_lantern', 48, 32),
        ('pf_signpost', 62, 25),        # East Vigil Gate Sign (base 62,26!)
        ('pf_signpost', 24, 51),        # Hindmoor Staithe Sign (base 24,52!)
        ('pf_signpost', 6, 27),         # West Downflame Road Sign (base 6,28!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road) & (~grass_mask) & (~pools) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_purp', 'nt_tree_purp', 'nt_deadtree', 'sk_boulder'), count=65)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (40, 61), (40, 62), (40, 63), (38, 63), (42, 63),
        (69, 28), (66, 28), (0, 30), (4, 30), (50, 36), (50, 41), (11, 37), (11, 42),
        (35, 23), (35, 29), (15, 13), (15, 19), (53, 28), (52, 28), (42, 20), (19, 54), (11, 10),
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
    print(f'  [781 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 770/790 Warps, BESPOKE AIRSHIP CUTSCENE, PSYCHIUMZ, Edda, Reflection & Trainers! ---
    E = []
    P6A._warp_strip(E, 'East Gate to Vigil', [(69, y) for y in range(26, 31)], 770, 2, 34, 'right', se='Door enter')
    P6A._warp_strip(E, 'West Gate to Downflame Road', [(0, y) for y in range(28, 33)], 790, 80, 28, 'left', se='Door enter')

    # BESPOKE CH14 CLIFFHANGER CUTSCENE (`story/33_SCRIPT_CH14.md` L482-493, `S891`):
    # WIRES OUR BESPOKE `Pictures/pf_meridian_airship.png` (512x256) + `Pictures/pf_meridian_airship_shadow.png` (512x192)!
    airship_flyover_rb = (
        'pbMessage(_INTL("Pip: Grandad said see you to the edge. This is the edge. I checked."))\n'
        'pbMessage(_INTL("(Hindmoor stretches west: grey heather, standing stones, and Gravenmoor\'s fog. Then a low, heavy drone rolls out of the clouds.)"))\n'
        'pbSEPlay("Wind", 90, 75) rescue nil\n'
        'if $game_screen && $game_screen.pictures\n'
        '  $game_screen.pictures[1].show("pf_meridian_airship_shadow", 1, -260, 272, 100, 100, 165, 0)\n'
        '  $game_screen.pictures[2].show("pf_meridian_airship", 1, -260, 114, 100, 100, 255, 0)\n'
        '  $game_screen.pictures[1].move(85, 1, 780, 272, 100, 100, 165, 0)\n'
        '  $game_screen.pictures[2].move(85, 1, 780, 114, 100, 100, 255, 0)\n'
        '  pbWait(2.2)\n'
        '  $game_screen.pictures[1].erase\n'
        '  $game_screen.pictures[2].erase\n'
        'end\n'
        'pbMessage(_INTL("(A massive shadow sweeps across the heather. Overhead glides a Meridian airship blazoned with a golden sunburst — and letters a storey high: FELLOWSHIP CHAMPION SERIES — PROUDLY SPONSORING KESTREL VANE.)"))\n'
        'pbMessage(_INTL("Pip: ...That\'s a sponsor ship. Heading straight into Gravenmoor\'s fog."))\n'
        'pbMessage(_INTL("Pip: Who\'d sponsor a graveyard?"))\n'
        'pbMessage(_INTL("(The fog closes behind the airship\'s propellers. Chapter 14 closes — ahead lies Gravenmoor and the Hollow Cathedral.)"))\n'
        f'$game_switches[{S_AIRSHIP_781}] = true\n'
        f'$game_variables[{V_CH14_STEP}] = 13 if $game_variables[{V_CH14_STEP}].to_i < 13\n'
        f'$game_variables[{V_STORY_CHAPTER}] = 15 if $game_variables[{V_STORY_CHAPTER}].to_i < 15\n'
        '$game_map.need_refresh = true'
    )
    # Touch trigger strip across the Antumbra Border Stones (`x=53, y=26..31`) — fires automatically once!
    for ty in range(26, 32):
        E.append({
            'type': 'event', 'name': f'Hindmoor Airship Cliffhanger Trigger {ty}', 'at': [53, ty],
            'pages': [
                {'trigger': 'touch', 'through': True, 'commands': [{'script': airship_flyover_rb}]},
                {'cond': {'switch': S_AIRSHIP_781}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })
    # Pip standing beside the Border Stones `(55, 25)` — lets player chat or re-watch the Meridian Airship Flyover!
    pip_781_rb = (
        f'if $game_switches[{S_AIRSHIP_781}]\n'
        '  pbMessage(_INTL("Pip: Still gives me the creeps — a gold-sunburst Meridian sponsor ship cruising straight into a graveyard. Want to watch the sky again or rest up?"))\n'
        '  ch = pbMessage(_INTL("What would you like to do?"), [_INTL("Rest team"), _INTL("Replay Airship Flyover"), _INTL("Leave")], 3)\n'
        '  if ch == 0\n'
        '    pbSEPlay("Heal party", 80, 100)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("Pip: Good as new! Mind the standing pools on Hindmoor — they show what\'s behind you."))\n'
        '  elsif ch == 1 && $game_screen && $game_screen.pictures\n'
        '    $game_screen.pictures[1].show("pf_meridian_airship_shadow", 1, -260, 272, 100, 100, 165, 0)\n'
        '    $game_screen.pictures[2].show("pf_meridian_airship", 1, -260, 114, 100, 100, 255, 0)\n'
        '    $game_screen.pictures[1].move(85, 1, 780, 272, 100, 100, 165, 0)\n'
        '    $game_screen.pictures[2].move(85, 1, 780, 114, 100, 100, 255, 0)\n'
        '    pbWait(2.2)\n'
        '    $game_screen.pictures[1].erase\n'
        '    $game_screen.pictures[2].erase\n'
        '  end\n'
        'else\n'
        f'  {airship_flyover_rb}\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pip (Hindmoor Border Stones)', 'at': [55, 25],
        'pages': [{'graphic': {'sprite': 'PIP', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': pip_781_rb}]}],
    })

    # CANON HIDDEN Z-CRYSTAL (`TRIAL_EVENTS.yaml` & `Z_MOVES.md`): PSYCHIUMZ (`badges >= 13`, humming standing stone!)
    E.append(P6D._z_crystal_event(
        781, (42, 19), 'PSYCHIUMZ',
        hint_text='This standing stone hums with a low violet note you can feel in your teeth. (Wait until you hold 13 Badges and your ring.)',
        found_text='Wedged in a crack of the standing stone: a sliver of violet glass. The humming stops when you take it.',
        done_text='The standing stone is silent now, cool twilight slate beneath your hand.',
        req_badges=13,
        name='Z-Crystal: PSYCHIUMZ',
    ))

    # CANON CH15 GLASSFALL SLIVER #2 (`story/34_SCRIPT_CH15.md` L137, `S893`): Shallow Standing Mirror-Pool!
    sliv_781_rb = (
        f'if $game_switches[{S_SLIVER_781}]\n'
        '  pbMessage(_INTL("The shallow standing pool reflects the heather behind your shoulder — only ankle-deep, though it looks bottomless."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Though the pool looks bottomless, your hand touches smooth gravel at ankle depth — and closes round a shimmering Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_781}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Shallow Mirror-Pool (Glassfall Sliver)', 'at': [45, 17],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_781_rb}]}],
    })

    # CANON DEEP MIRROR-POOL NIGHT-FERRY VISION (`story/34_SCRIPT_CH15.md` L136)!
    E.append({
        'type': 'event', 'name': 'Deep Mirror-Pool Vision', 'at': [35, 39],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            '(You look down into the black standing pool from the bridge. It does not show the sky — it shows the road behind you, and beneath that, a ferry at night.)',
            '(A ferry, small and far off, going out over black water. Somebody at the rail is holding a child. For a breath you cannot look away. Then it is only a pool.)',
        ]}],
    })

    # CANON HANGOUT: CAPTAIN EDDA AT HINDMOOR STAITHE (`story/34_SCRIPT_CH15.md` L138 & L403)!
    edda_rb = (
        f'if $game_variables[{V_CH15_STEP}].to_i >= 8\n'
        '  pbMessage(_INTL("Captain Edda: The Dovetail\'s hold is dry and the quarantine patrols are blind in this fog. Medicine for the Hospice, letters from Isenmar — and Deep Sea gear if you need it, sprog."))\n'
        '  pbPokemonMart([:DEEPSEATOOTH, :DEEPSEASCALE, :CLEANSETAG, :DUSKBALL, :FULLRESTORE])\n'
        'else\n'
        '  pbMessage(_INTL("Captain Edda: Keep your voice down, sprog. The Dovetail\'s moored here at the Hindmoor staithe running mail and medicine past the quarantine."))\n'
        '  pbMessage(_INTL("Edda: Once you\'ve walked the barrows beneath Gravenmoor\'s Hospice, come back to the quay. I\'ll open the hold for you."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Captain Edda (Hindmoor Staithe)', 'at': [20, 54],
        'pages': [{'graphic': {'sprite': 'EDDA', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': edda_rb}]}],
    })

    # CANON SECRET (`ROUTES.yaml`, `S892`): "Walk it backwards and you find the cottage."
    cottage_rb = (
        f'if $game_switches[{S_BACK_COTTAGE_781}]\n'
        '  pbMessage(_INTL("The fog-shrouded moor cottage only seems visible out of the corner of your eye. Its hearthstone still radiates gentle warmth."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Approaching the ridge while glancing over your shoulder, a weathered stone cottage slips into focus! On the doorstep sits a bundle tied in mourning-silk!"))\n'
        '  pbReceiveItem(:CLEANSETAG)\n'
        '  pbReceiveItem(:SPELLTAG)\n'
        f'  $game_switches[{S_BACK_COTTAGE_781}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Walk-Backwards Moor Cottage Door', 'at': [11, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': cottage_rb}]}],
    })

    # UNUSED VERIFIED PBS TRAINER: SECRET MIRROR-POOL REFLECTION DUEL (`[REFLECTION, ???]`, Lv 66 Ditto x3!)
    E.append(_trainer_ev(
        'Hindmoor Mirror-Reflection', (31, 20), 'trainer_REFLECTION', 'down',
        'REFLECTION', '???',
        '(Your reflection steps right off the surface of the standing pool, facing you over its shoulder without a sound...)',
        '(The silent reflection bows once and dissolves back into silver moor-mist.)',
        field='INVERSE', sight=2,
    ))

    # 3 VERIFIED PBS TRAINERS (`:INVERSE`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Moor Hex Maniac Morgane', (46, 47), 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Morgane',
        'Look over your shoulder, traveller — Hindmoor only shows its true paths backwards! Let my spirits test your footing!',
        'Someone you have forgotten says well done. Walk on into the Downflame.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Pilgrim Black Belt Baz', (23, 47), 'trainer_BLACKBELT', 'right',
        'BLACKBELT', 'Baz',
        'In Antumbra\'s Inverse mist, strength flips on its head! Only balance keeps a pilgrim standing!',
        'Rock-solid centre! You did not even flinch when the types inverted.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Twilight Punk Gloam', (11, 30), 'trainer_BURGLAR', 'right',
        'BURGLAR', 'Gloam',
        'Big fancy airship overhead, creepy mirror pools underfoot — perfect weather for an Inverse ambush!',
        'Ugh, fine! Head west onto Downflame Road — mind the upside-down candles!',
        field='INVERSE', sight=3,
    ))

    # Atmospheric Antumbra Moor Followers, Signs & Collectibles
    E.append(P6A._follower('Moor Houndstone', (58, 29), 'HOUNDSTONE', 'left',
                           'A gentle Houndstone rests beside the twilight heather, its candle-horn glowing softly.'))
    E.append(P6A._follower('Poolside Absol', (42, 39), 'ABSOL', 'left',
                           'A pale Absol gazes into the mirror-pool, sensing the shadow of the Meridian airship.'))
    E.append(P6A._follower('Heather Mimikyu', (20, 19), 'MIMIKYU', 'right',
                           'A shy Mimikyu peeks from behind the standing stones on the northern moor ridge.'))
    E.append(P6A._follower('Loch Dreepy', (28, 54), 'DREEPY', 'left',
                           'A translucent Dreepy darts playfully above the misty waters of Hindmoor Staithe!'))
    E.append(P6A._sign('East Vigil Gate Sign', (62, 26),
                       "HINDMOOR (Antumbra, :INVERSE).\n→ Vigil (770) · ← Downflame Road & Gravenmoor (790) · ↙ Hindmoor Staithe\n'Only seen properly over your shoulder.'"))
    E.append(P6A._sign('Hindmoor Staithe Sign', (24, 52),
                       "HINDMOOR STAITHE — Old Sea-Loch Mooring.\nQuarantine slip closed by Synod decree. (A lantern still burns at the jetty's end.)"))
    E.append(P6A._sign('West Downflame Sign', (6, 28),
                       "← DOWNFLAME ROAD (790) -> GRAVENMOOR (380).\nWatch the candles whose flames hang below the wick."))
    E.append(P6A._item_ball((59, 13), 'DUSKBALL'))
    E.append(P6A._item_ball((42, 55), 'MAXELIXIR'))
    E.append(P6A._hidden_item((17, 11), 'NUGGET'))

    P6A._seal_cells(Lr, TID_LUMEN, [(62, 26), (24, 52), (6, 28), (42, 19), (45, 17), (11, 9)] + brazier_coords)
    _assert_no_stump_big(Lr, '781 Hindmoor')
    _verify_no_walkable_water(Lr, TID_LUMEN, '781 Hindmoor')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(66, 28), label='781 Hindmoor',
        check_rubric=False, outdoor=True,
        must_be_clear=[(69, 28), (66, 28), (0, 30), (4, 30), (53, 28), (35, 39), (42, 20), (21, 54)],
    )

    spec = {
        'id': 781,
        'name': 'Hindmoor',
        'parent': 770,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'INVERSE',
        'tone': [-22, -16, 18, 28],
        'fog': {'name': 'prismfall_glass', 'opacity': 30, 'blend': 0, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_781,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(781, Lr, spec, '781_hindmoor.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py (Batch 6K): 781 Hindmoor (70x64, TS 60, <-> 770 & 790, Bespoke Meridian Airship Flyover + PSYCHIUMZ).\n')
    return Lr


# =================================================================================================
# 4. MAP 783 — DUNEHOLT UNDERSANDS (56x54, TS 61 PF Rejuv Forge, Primal Magma-and-Sand Cavern, :DESERT)
#    LIVE SOUTH WELL-ASCENT:  (26..28, 49) -> 204 Duneholt - Aquifer Quarter (11, 20, down)
#    LIVE EAST COLLAPSE:      (52, 24..28) -> 788 Stonesleep (4, 25, right)
#    HERO BOSS: GROUDON `:GROUDON_UNDERSANDS` MULTI-BAR CHAMBER + BFS-PROVEN 2-SEAL MAGMA GATES (`GATE ok`!)
# =================================================================================================
def build_783():
    """Duneholt Undersands: 56x54 subterranean primal magma-and-sand Ossuary cavern + GROUDON Boss Chamber!"""
    verify_undersands_783_bfs()

    W, H = 56, 54
    rng = random.Random(78301)
    m = WG.DragonDenHall(W, H, seed=78301, wall_kit='cvL4', ter_kit='cvH4')

    # --- 1. Strictly Partitioned 3-Zone Subterranean Magma-and-Sand Cavern (ZERO BYPASS!) ---
    #   Zone 0 (South Well-Ascent & West Telluric Gallery): `x=6..29, y=28..50` -> Seal Obelisk A at `(11, 31)`!
    #   Zone 1 (East Aquifer & Collapse-Tunnel Gallery): `x=35..52, y=21..46` (reached ONLY across East Magma Bridge
    #       `x=28..36, y=34..36` gated at `x=32` by solid sprite Gate A `S894`!) -> Seal Obelisk B at `(46, 38)`!
    #       Connects via North Stair Foot Corridor (`x=24..46, y=21..25`) to the North Glyph Stair (`x=25..29, y=18..22`)!
    #   Zone 2 (Elevated North Unown Glyph Chamber & Groudon Caldera Sanctum, `TER`): `x=13..43, y=5..18`,
    #       gated across `(25..29, 22)` by solid sprite Ancient Seal Gate B `S895`!
    m.box(3, 3, 52, 50, FLOOR, 'w')      # Vast glowing subterranean PF Magma reservoir!

    # Carve Zone 0: South Dry-Well Shaft Landing (`(27, 47)` & `(26..28, 49)`) + West Telluric Escort Gallery!
    m.box(20, 41, 32, 50, FLOOR, '.')
    m.box(6, 28, 28, 44, FLOOR, '.')
    # Carve Zone 1: East Aquifer Sluice Gallery + East Collapse Tunnel to 788 Stonesleep (`(52, 24..28)`)!
    m.box(35, 21, 50, 46, FLOOR, '.')
    m.box(48, 23, 52, 29, FLOOR, '.')    # East Collapse Tunnel Mouth to 788 Stonesleep!
    m.box(24, 21, 36, 25, FLOOR, '.')    # North Glyph Stair Foot Landing (ONLY connected from Zone 1 East!)
    # Carve Zone 2: Elevated North Unown Glyph Chamber & Groudon Boss Sanctum (`TER`, `x=13..43, y=5..18`)!
    m.box(13, 5, 43, 18, TER, '.')

    # Grand 4-Row Red-Stone Staircase climbing into the Unown Glyph Chamber (`x=25..29, ylip=18 -> lands y=22`!)
    m.stairs(25, 18, w=5, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(20, 41, 32, 50, 'sand')
    m.floor_zone(6, 28, 28, 44, 'slate')
    m.floor_zone(35, 21, 52, 46, 'sand')
    m.floor_zone(24, 21, 36, 25, 'slate')
    m.floor_zone(13, 5, 43, 18, 'plaza')    # Red-stone Unown Glyph Hall!
    m.paint()

    # Reinforce glowing PF Magma moat separating Zone 0, Zone 1, and Zone 2 strictly (ZERO bypass possible!)
    magma = np.zeros((H, W), dtype=bool)
    magma[25:34, 24:35] = True              # North-Central magma trench between Zone 0 & Stair Foot!
    magma[37:50, 30:35] = True              # South-Central magma channel between Zone 0 & Zone 1!
    magma[24:28, 6:24] = True               # Magma barrier north of Zone 0 West!
    magma[5:19, 4:13] = True                # West Caldera Magma Lake flanking Groudon's Hall!
    magma[5:19, 44:52] = True               # East Caldera Magma Lake flanking Groudon's Hall!
    magma &= (~m.cliff)
    P6A._paint_auto_mask(m, magma, 'Magma', 'pf', cls_char='w')
    m.ht[magma] = 0

    # Riveted Iron-Grate Escort Catwalk spanning Magma Channel (Zone 0 -> Zone 1, `x=28..36, y=34..36`)!
    SA._cave_bridge_h(m, 28, 36, 34, 36, style='grate')
    bridges = [(28, 34, 36, 36)]

    # --- 2. Unown Glyph Chamber Monoliths, Dry-Well Shaft Rim, Meridian Drill-Nine Wreckage & Braziers! ---
    brazier_coords = [(25, 46), (29, 46), (22, 16), (32, 16), (20, 10), (34, 10), (49, 23), (49, 29)]
    for nm, px, py in (
        # Unown Glyph Chamber Ceremonial Pillars & Sliver Glyph (`cx=27, cy=11`)!
        ('nr_col', 17, 9), ('nr_col', 37, 9),
        ('nr_col', 17, 14), ('nr_col', 37, 14),
        ('nr_col', 24, 7), ('nr_col', 30, 7),
        ('pf_roadstone', 27, 8),        # Primal Red-Stone Monolith Altar directly behind Groudon!
        ('pf_roadstone', 15, 11),       # Unown Sliver-Shaped Glyph (`S896` Ch14 Sliver #5, base 15,12!)
        ('pf_roadstone', 39, 11),       # Unown Lore Stele ("The Year of Two Weathers")!
        # Meridian Deep Works Drill-Nine Bore-Rig & Escort Crates in Zone 0 / Zone 1!
        ('lm_gen', 17, 36), ('lm_mast', 15, 34),
        ('pf_whalebone', 8, 40), ('pf_whalebone', 45, 29),
        ('nr_colfall', 38, 42), ('sk_rock_big', 13, 39),
        ('pf_signpost', 24, 48),        # Dry-Well Ascent Sign (base 24,49!)
        ('pf_signpost', 47, 25),        # East Stonesleep Collapse Sign (base 47,26!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    for y in range(7, H - 3):
        for x in range(6, W - 4):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (24 <= x <= 30 and (y >= 44 or 10 <= y <= 25)) and not (27 <= x <= 37 and 33 <= y <= 37):
                    if rng.random() < 0.06:
                        m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1', 'sk_pebbles')))

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    # Recessed North Dry-Well Rope Shaft Alcove (`x=19..21, y=3..5`) so Map 204's
    # "Down the Dry Well (Ch14)" lands cleanly on walkable red-stone floor at `(20, 4)`!
    plaza_floor_t = int(Lr[0, 7, 20])
    slate_floor_t = int(Lr[0, 30, 10])
    for ry in (3, 4, 5):
        for rx in (19, 20, 21):
            Lr[0, ry, rx] = slate_floor_t if ry == 3 else plaza_floor_t
            Lr[1, ry, rx] = 0
            Lr[2, ry, rx] = 0

    avoid = [
        (20, 3), (20, 4), (20, 5),
        (27, 47), (27, 49), (50, 26), (52, 26), (11, 31), (11, 32), (46, 38), (46, 39),
        (32, 35), (27, 22), (27, 18), (27, 11), (27, 12), (24, 12), (15, 13), (42, 34), (27, 15),
    ]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_FORGE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=False,
    )
    for rx in (19, 20, 21):
        Lr[1, 3, rx] = DK.SHAD_AO_DEEP
        Lr[1, 4, rx] = DK.SHAD_AO_SOFT
    print(f'  [783 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live 204/788 Warps, BFS-Proven Solid Sprite Gates, GROUDON Boss & Sahar! ---
    E = []
    P6A._warp_strip(E, 'North Dry-Well Rope Ascent to Duneholt', [(19, 3), (20, 3), (21, 3)], 204, 11, 20, 'down', se='Door exit')
    P6A._warp_strip(E, 'Dry-Well Rope Ascent to Duneholt', [(26, 49), (27, 49), (28, 49)], 204, 11, 20, 'down', se='Door exit')
    # Gate 783 -> 788 Stonesleep Collapse Tunnel on S140 (CH14_GROUDON_DONE) so Stonesleep opens ONLY with the collapse!
    for _sy in range(24, 29):
        E.append({
            'type': 'event',
            'name': f'East Collapse Tunnel to Stonesleep {_sy}',
            'at': [52, _sy],
            'pages': [
                {
                    'trigger': 'touch', 'through': True,
                    'commands': [
                        'Collapsed volcanic slabs seal the eastern fissure tight. The tunnel will not budge until the deeper chamber shifts.',
                        {'script': 'pbMoveRoute($game_player, [PBMoveRoute::LEFT], true)'},
                    ],
                },
                {
                    'cond': {'switch': 140},
                    'trigger': 'touch', 'through': True,
                    'commands': [
                        {'se': 'Door enter'},
                        {'transfer': {'map': 788, 'x': 4, 'y': 25, 'dir': 'right'}},
                    ],
                },
            ],
        })

    ob_off = int(RC.resolve(np.array([[[P1('cr_grey_c')]]], dtype=np.int32), TID_FORGE)[0, 0, 0])
    ob_on = int(RC.resolve(np.array([[[P1('cr_red_c') if 'cr_red_c' in STAMPS else P1('cr_yellow_c')]]], dtype=np.int32), TID_FORGE)[0, 0, 0]) if 'cr_red_c' in STAMPS else int(RC.resolve(np.array([[[P1('cr_yellow_c')]]], dtype=np.int32), TID_FORGE)[0, 0, 0])

    # SEAL OBELISK A (Zone 0 West `(11, 31)` -> sets `S894`, clears solid sprite Magma-Boulder Gate A!)
    seal_a_rb = (
        f'if $game_switches[{S_SEAL_A_783}]\n'
        '  pbMessage(_INTL("WEST TELLURIC UNOWN OBELISK — Glowing warm ochre! The collapsed magma boulders blocking the east catwalk have shifted clear."))\n'
        'else\n'
        '  pbSEPlay("Earthquake", 85, 100) rescue pbSEPlay("Mining reveal", 90, 100)\n'
        '  $game_screen.start_shake(4, 5, 18)\n'
        f'  $game_switches[{S_SEAL_A_783}] = true\n'
        '  pbMessage(_INTL("You trace the recessed Unown glyph on the West Telluric Obelisk! A deep tremor rolls beneath the sand, dropping the magma-boulder seal blocking the East Catwalk!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Telluric Unown Obelisk A', 'at': [11, 31],
        'pages': [
            {'graphic': {'tile': ob_off}, 'trigger': 'action', 'commands': [{'script': seal_a_rb}]},
            {'cond': {'switch': S_SEAL_A_783}, 'graphic': {'tile': ob_on}, 'trigger': 'action', 'commands': [{'script': seal_a_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE GATE A across East Catwalk `(32, 34..36)` -> proves `GATE ok`!
    for gy in (34, 35, 36):
        E.append({
            'type': 'event', 'name': f'Magma Seal Boulder Gate A {gy}', 'at': [32, gy],
            'pages': [
                {'graphic': {'sprite': 'pf_cave_boulder_S', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['Fused magma-sandstone boulders choke the iron catwalk! Attune the West Telluric Unown Obelisk in the western gallery to drop the seal.']},
                {'cond': {'switch': S_SEAL_A_783}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # SEAL OBELISK B (Zone 1 East `(46, 38)` -> sets `S895`, opens solid sprite Ancient Seal Gate B to Groudon!)
    seal_b_rb = (
        f'if $game_switches[{S_SEAL_B_783}]\n'
        '  pbMessage(_INTL("EAST AQUIFER SEAL OBELISK — Humming like dry thunder! The ancient glyph gate climbing into Groudon\'s Chamber stands open."))\n'
        'else\n'
        '  pbSEPlay("Earthquake", 90, 95) rescue pbSEPlay("Mining reveal full", 90, 100)\n'
        '  $game_screen.start_shake(5, 6, 22)\n'
        f'  $game_switches[{S_SEAL_B_783}] = true\n'
        '  pbMessage(_INTL("You align the East Aquifer Seal Obelisk! Golden dust cascades from the vaulted roof as the Ancient Glyph Gate at the North Stair slides apart!"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'East Aquifer Seal Obelisk B', 'at': [46, 38],
        'pages': [
            {'graphic': {'tile': ob_off}, 'trigger': 'action', 'commands': [{'script': seal_b_rb}]},
            {'cond': {'switch': S_SEAL_B_783}, 'graphic': {'tile': ob_on}, 'trigger': 'action', 'commands': [{'script': seal_b_rb}]},
        ],
    })

    # SOLID NON-THROUGH SPRITE GATE B across North Glyph Stair `(25..29, 22)` -> proves `GATE ok`!
    for gx in (25, 26, 27, 28, 29):
        E.append({
            'type': 'event', 'name': f'Ancient Glyph Seal Gate B {gx}', 'at': [gx, 22],
            'pages': [
                {'graphic': {'sprite': 'pf_meridian_mandate_arch', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': ['An ancient Unown-carved stone seal bars the ascent into the Glyph Chamber! Align the East Aquifer Seal Obelisk in the eastern gallery to unseal it.']},
                {'cond': {'switch': S_SEAL_B_783}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_CH14_GROUDON_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # HERO MULTI-BAR BOSS CHAMBER: GROUDON (`:GROUDON_UNDERSANDS`, `107_Boss_Groudon.rb` & `story/33_SCRIPT_CH14.md` L446-464)!
    groudon_rb = (
        f'if $game_switches[{S_CH14_GROUDON_DONE}]\n'
        '  pbMessage(_INTL("(Where the red rock breathed beneath the dry well, the floor is cool and quiet now. Far below, you hear the gentle trickle of Duneholt\'s refilling aquifer.)"))\n'
        'else\n'
        '  Pokemon.play_cry(:GROUDON)\n'
        '  $game_screen.start_shake(6, 6, 24)\n'
        '  pbMessage(_INTL("(The red rock opens one eye — the size of a door, and the colour of the inside of a forge.)"))\n'
        '  pbMessage(_INTL("Sahar: \'The Year of Two Weathers.\' It\'s here. It\'s all here. It\'s been here the whole time, under the well, and I dug everywhere else."))\n'
        '  pbMessage(_INTL("(The Undersands shake! Sand pours from the ceiling as Groudon stands up, filling the Glyph Chamber!)"))\n'
        '  if pbConfirmMessage(_INTL("Confront Groudon in the Unown Glyph Chamber (:DESERT, 3-bar Primal Boss)?"))\n'
        '    res = nil\n'
        '    if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:wild_battle)\n'
        '      res = Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)\n'
        '    else\n'
        '      setBattleRule("field", :DESERT)\n'
        '      setBattleRule("canLose")\n'
        '      WildBattle.start(:GROUDON, 66)\n'
        '      res = [1, 4].include?($game_variables[1]) ? :defeated : :lost\n'
        '    end\n'
        '    if res && res != :lost && res != 2\n'
        '      pbMessage(_INTL("(Groudon sags. The furnace heat drains from the chamber like a held breath. It gives you a long, quiet look — then sinks slowly back into the floor of the Undersands.)"))\n'
        '      pbMessage(_INTL("(Silence. Then, very far down in the dark: a trickle of water running the right way. Duneholt\'s aquifer is refilling!)"))\n'
        '      pbMessage(_INTL("Sahar: The collapse opened the old fossil beds east of here — Stonesleep. Bring me anything with teeth."))\n'
        f'      $game_switches[{S_CH14_GROUDON_DONE}] = true\n'
        f'      $game_variables[{V_DUNEHOLT_WELL}] = 2\n'
        f'      $game_variables[{V_CH14_STEP}] = 12 if $game_variables[{V_CH14_STEP}].to_i < 12\n'
        '      $game_map.need_refresh = true\n'
        '    else\n'
        '      pbMessage(_INTL("(The furnace-heat pushes you back down the stair! Rest at the Foreman\'s camp and return when ready.)"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Groudon Undersands Boss', 'at': [27, 11],
        'pages': [
            {'graphic': {'sprite': 'Followers/GROUDON', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': groudon_rb}]},
            {'cond': {'switch': S_CH14_GROUDON_DONE}, 'trigger': 'action', 'through': True,
             'commands': ['(Cool red stone marks where Groudon sank back into the earth; far below, clear water trickles into Duneholt\'s aquifer.)']},
        ],
    })

    # PROFESSOR SAHAR INSIDE THE UNOWN GLYPH CHAMBER `(23, 12)`!
    sahar_783_rb = (
        f'if $game_switches[{S_CH14_GROUDON_DONE}]\n'
        '  pbMessage(_INTL("Sahar: The King woke the red one and the blue one. Somebody\'s going to bring the blue one here again, you know. The sand remembers the sea — and doesn\'t want it back."))\n'
        '  pbMessage(_INTL("Sahar: The collapse opened Stonesleep east through the tunnel. Go look at the fossils — and take care on Hindmoor."))\n'
        'else\n'
        '  pbMessage(_INTL("Sahar: Every inch of this round hall is cut with Unown glyphs recording King Aurelius\'s \'Year of Two Weathers\'. Meridian\'s Drill Nine woke what sleeps under Duneholt\'s dry well."))\n'
        '  pbMessage(_INTL("Sahar: Stand steady when you wake it — I\'ll read the glyphs aloud while you fight."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Sahar (Glyph Chamber)', 'at': [23, 12],
        'pages': [{'graphic': {'sprite': 'SAHAR', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sahar_783_rb}]}],
    })

    # CANON CH14 GLASSFALL SLIVER #5 (`story/33_SCRIPT_CH14.md` L444, `S896`): Sliver-Shaped Unown Glyph!
    sliv_783_rb = (
        f'if $game_switches[{S_SLIVER_783}]\n'
        '  pbMessage(_INTL("The sliver-shaped Unown recess in the red stone wall now stands bare."))\n'
        'else\n'
        '  pbSEPlay("Item get", 90, 100) rescue nil\n'
        '  pbMessage(_INTL("Set cleanly inside an Unown glyph shaped exactly like a shard sits a warm Glassfall Sliver!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_SLIVER_783}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Unown Glyph (Ossaria Sliver 5/5)', 'at': [15, 12],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliv_783_rb}]}],
    })

    # SAHAR'S DIG FOREMAN REST CAMP (FREE FULL HEAL BEFORE GROUDON!)
    foreman_783_rb = (
        'pbMessage(_INTL("Sahar\'s Foreman: Six hundred years there was water at the bottom of Duneholt\'s well, until Meridian put Drill Nine through the floor! Need a breather before the Glyph Chamber?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP at the Dig Crew Camp?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Foreman: Attune the West Telluric Obelisk to clear the catwalk, then the East Aquifer Obelisk to unseal the North Stair!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Sahar's Dig Foreman (Rest Camp)", 'at': [28, 44],
        'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': foreman_783_rb}]}],
    })

    # 2 VERIFIED PBS TRAINERS (`:DESERT`, Hard/Casual verified in `pbs/trainers.txt`!)
    E.append(_trainer_ev(
        'Undersands Scholar Lorimer', (18, 32), 'trainer_SUPERNERD', 'down',
        'SUPERNERD', 'Lorimer',
        'Shh! Listen to the Unown humming off the red rock! Stay back until I finish my rubbings — or prove your team can hold the sand!',
        'Go on — the glyph walls ahead tell the whole Year of Two Weathers.',
        field='DESERT', sight=3,
    ))
    E.append(_trainer_ev(
        'Deep Works Engineer Halden', (42, 30), 'trainer_ENGINEER', 'left',
        'ENGINEER', 'Halden',
        'Meridian told us it was just warm rock under Duneholt! Warm rock doesn\'t have a pulse! Let me test your clearance!',
        'Forget Kassan\'s lease — whatever woke up north of here is beyond any drill rig!',
        field='DESERT', sight=3,
    ))

    # Atmospheric Subterranean Followers, Signs & Collectibles
    E.append(P6A._follower('Glyph Unown', (20, 14), 'UNOWN', 'right',
                           'A silent Unown hovers beside the ancient wall-carvings, rotating slowly in the desert heat.'))
    E.append(P6A._follower('Ossuary Cofagrigus', (10, 38), 'COFAGRIGUS', 'right',
                           'A gilded Cofagrigus guards a collapsed alcove where Duneholt\'s oldest well-stones fell.'))
    E.append(P6A._follower('Aquifer Golurk', (40, 42), 'GOLURK', 'up',
                           'An ancient Golurk stands sentinel beside the dry sluice channels, waiting for water to return.'))
    E.append(P6A._follower('Undersands Flygon', (44, 24), 'FLYGON', 'left',
                           'A poised Flygon beats its wings gently near the collapse-tunnel leading east into Stonesleep!'))
    E.append(P6A._sign('Dry-Well Ascent Sign', (24, 49),
                       "DUNEHOLT UNDERSANDS (Ossaria, :DESERT).\n↓ Rope Ascent to Duneholt Aquifer Quarter (204) · ↑ Unown Glyph Chamber · → Stonesleep Collapse Tunnel (788)"))
    E.append(P6A._sign('East Collapse Tunnel Sign', (47, 26),
                       "→ COLLAPSE TUNNEL TO STONESLEEP (788, :BLEED).\nFresh tremor fissures open straight into the petrified fossil beds."))
    E.append(P6A._item_ball((9, 41), 'SOFTSAND'))
    E.append(P6A._item_ball((46, 43), 'MAXPOTION'))
    E.append(P6A._hidden_item((39, 12), 'FIREORB' if False else 'FLAMEORB'))

    P6A._seal_cells(Lr, TID_FORGE, [(24, 49), (47, 26), (15, 12)] + brazier_coords)
    _assert_no_stump_big(Lr, '783 Duneholt Undersands')
    _verify_no_walkable_water(Lr, TID_FORGE, '783 Duneholt Undersands')
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E])
    P6A._verify_sprites_exist(E, '783 Duneholt Undersands')
    P6A._check_ruby_syntax(E, '783 Duneholt Undersands')
    E_open = [ev for ev in E if not ev.get('name', '').startswith(('Magma Seal Boulder Gate', 'Ancient Glyph Seal Gate'))]
    P6A._verify_map_strict(
        Lr, TID_FORGE, E_open, start=(27, 47), label='783 Duneholt Undersands',
        check_rubric=False, outdoor=False,
        must_be_clear=[(20, 3), (20, 4), (27, 47), (27, 49), (50, 26), (52, 26), (32, 35), (27, 22), (27, 15), (27, 12)],
    )

    spec = {
        'id': 783,
        'name': 'Duneholt Undersands',
        'parent': 204,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': 'Lava - Ashkaar', 'bgs_volume': 55},
        'field': 'DESERT',
        'tone': [26, -8, -24, 10],
        'fog': {'name': 'prismfall_cave', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': False,
            'MapPosition': POS_783,
            'BattleBack': 'cave1',
        },
        'walk_from': [[42, 34], [27, 15]],
        'gates': [
            {
                'name': 'Undersands Dual Magma & Glyph Seal',
                'from': [[27, 47]],
                'sealed': [[42, 34], [50, 26], [27, 15], [27, 12]],
            },
        ],
        'biome': 'city',
        'tileset': TID_FORGE,
        'events': E,
    }
    P6A._write_spec(783, Lr, spec, '783_duneholt_undersands.yaml',
                    '# GENERATED by mapgen/layouts/batch6k_ossaria_vertebrae_hindmoor.py (Batch 6K): 783 Duneholt Undersands (56x54, TS 61, <-> 204 & 788, GROUDON Boss + BFS 2-Seal Gates).\n')
    return Lr


def build_all():
    print('=== Building Batch 6K Part A: Vertebrae, Jawbone Ridge, Hindmoor & Undersands (773, 780, 781, 783) ===')
    out = {}
    out[773] = build_773()
    out[780] = build_780()
    out[781] = build_781()
    out[783] = build_783()
    print('=== Part A COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
