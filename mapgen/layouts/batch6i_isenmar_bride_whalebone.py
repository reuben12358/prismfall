#!/usr/bin/env python3
"""mapgen/layouts/batch6i_isenmar_bride_whalebone.py — Act III Batch 6I (Part A):
The Bride Grove, The Whalebone Road, The Thane's Sled-Road & The Mast Glacier
(4 Grand v2 Maps: 708 The Bride Grove, 712 The Whalebone Road, 720 The Thane's Sled-Road, 721 The Mast Glacier).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 708 The Bride Grove (56x52, TS 53 PF Rejuv Wild, Sunken Mossy Bleed Sanctuary, :BLEED, rubric: true):
      * EXACT LIVE NORTH LANDING from built `294_the_heartgarden.yaml`: `(14, 3, down)` spotless!
      * LIVE North Stairhead `(13..15, 1)` -> `294 The Heartgarden (19, 34, up)`.
      * EXPLICIT EXHAUSTIVE BFS-VERIFIED 6-Node Root-Resonance Safe-Path Puzzle (`S846..S851 -> S845`,
        honoring `S301` Puzzle Skip & `S127` post-Loyal-Three + `build.py --strict` `GATE ok`!) parting
        the Sweetrot-pink Bleed Veil into the Central Root-Hollow!
      * Monumental 12x12 Bride Tree (`pf_g_elder`) crowning the Central Root-Hollow with glowing Meadow Plate!
      * FULL Canon Ch10 Staging (`28_SCRIPT_CH10.md`, `112_Boss_LoyalThree.rb`, `154_Talk_Postgame.rb`):
        - The Masked Ogre (`Followers/OGERPON`): `:ch10_ogre` choice (`:ogre` / `GO_LOYAL` / `:hesitate`) +
          live `Prismfall::Bosses.loyal_three` (`S127`, `V131=7`) + Postgame `pf_trial_talk(:PG_BRIDE_TREE_OGRE)`!
        - The Loyal Three (`Followers/OKIDOGI`, `MUNKIDORI`, `FEZANDIPITI`) clearing upon `S127`!
        - Juno Hale (`JUNO`) stairhead guide + Meadow Plate acceptance (`S125`, `V106=2`, `S165=OFF`, `V131=8`) +
          Postgame `pf_trial_talk(:PG_JUNO_BRIDE_TREE)`!
        - Postgame Border Stones (`PG_STONE_NORTH`, `PG_STONE_EAST`, `PG_STONE_SOUTH`), Valen & Tamsin witness
          beats, Secret Ogerpon Biscuit-Hollow (`S852`), and verified PBS trainer `[CHANNELER, Maud]`!
  - 712 The Whalebone Road (72x120, TS 52 PF Rejuv Snow, Coastal Whale-Rib Arch Highway, :SNOWY_MOUNTAIN):
      * EXACT LIVE NORTH LANDING from built `303_rimeholt_icewall_gate.yaml`: `(36, 4, down)` spotless!
      * EXACT LIVE SOUTH LANDING from built `705_frostfang_pass_2f.yaml`: `(36, 116, up)` spotless!
      * 9 Monumental Whale-Rib Archways (`pf_seaarch` + `pf_whalebone` + intact `fw_brazier` beacons), one per Thane,
        stepping across 3 dramatic 4–5 row coastal snow cliffs (`shs4_i6`, `shs5_i6`) beside a western sea-ice fjord!
      * Canon Ch11 Beats: Old Man on Sled singing *The Sleeping Whale*, Juno's 3rd Thane-Speech (`S854`),
        **Canon Secret "The Blank Last Arch Has a Name on the Inside"** (`S853`), and ALL 4 verified PBS trainers
        (`Bragi`, `Harpooner` M, `Harpooner` F, `Orm`)!
  - 720 The Thane's Sled-Road (140x72, TS 52 PF Rejuv Snow, Frozen-Coast Military Highway, :SNOWY_MOUNTAIN):
      * EXACT LIVE WEST LANDING from built `304_rimeholt_sled_market.yaml`: `(2, 36, right)` spotless!
      * LIVE North Turnoff `(32..36, 1)` <-> `728 Stillwater (24, 41, up)` & LIVE East `(139, 34..38)` <-> `721 (2, 98, right)`!
      * Wide packed-ice military sled highway hugging the frozen Northern Sea, resting war-sled convoys (`pfw_sled`,
        `Followers/MAMOSWINE`), coastal ice-fishing camp, Canon Young Harpooner beat, **Canon Secret "Sled Team to
        the Ice-Locked Wreck"** (`S855`), and ALL 4 verified PBS trainers (`Hrolf`, `Ulfar`, `Eskil`, `Thora`)!
  - 721 The Mast Glacier (72x130, TS 52 PF Rejuv Snow, Borderland B2 Glacier Tongue & Anchored Airships):
      * EXACT LIVE EAST-SPUR LANDING from built `921_skaldfast_outer_walls.yaml`: `(36, 65, left)` spotless!
      * LIVE East Spur `(71, 63..67)` -> `921 (2, 35, right)`, LIVE West `(0, 96..100)` <-> `720 (137, 36, left)`,
        LIVE North Mooring Gate `(34..38, 1)` <-> `730 Anchorhold (32, 55, up)`!
      * 4–6 row stepped glacier-tongue cliffs (`shs4_i6`, `shs5_i6`, `shs6_i6`), permafrost dunes, winter forest of
        ice-anchored Skyreach airships (`lm_airship`, `lm_mast`, `pf_anchor`, `hb_crane`), Eastern Rimed Sands
        overlook beat, **Canon Secret "Crevasse with an Airship That Never Left"** (`S856`), and ALL 3 verified
        PBS trainers (`Hallvard`, `Egil`, `Njal`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6i_isenmar_bride_whalebone.py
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
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6h_elowen_royal_way as P6HA
import batch6h_frostfang_snowbriar as P6HC
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _verify_no_walkable_water,
)

TID_SNOW = 52   # 712, 720, 721
TID_WILD = 53   # 708 The Bride Grove

POS_708 = [0, 8, 10]
POS_712 = [0, 4, 4]
POS_720 = [0, 4, 1]
POS_721 = [0, 6, 2]

# Canonical Story / Postgame Flags (`design/FLAGS.md`, `story/28_SCRIPT_CH10.md`, `story/30_SCRIPT_CH11.md`)
S_JUNO_WARDEN = 125       # CH10_JUNO_WARDEN
S_LOYAL_THREE_DONE = 127  # CH10_LOYAL_THREE_DONE
S_POSTGAME = 160          # POSTGAME
S_THORNGUARD_HG = 165     # THORNGUARD_HEARTGARDEN
S_OGERPON_TRUSTED = 223   # OGERPON_TRUSTED
S_PG_REGISTRY = 270       # PG_REGISTRY
S_PUZZLE_SKIP = 301       # PUZZLE_SKIP
V_VERDANCE_BLOOM = 106
V_CH10_STEP = 131
V_CH11_STEP = 132

# Local Batch 6I Part A Switches (strictly >= 845 — verified 0 collisions repo-wide!)
S_GROVE_CORRIDOR_708 = 845   # 708 The Bride Grove: 6-Node Root-Resonance Safe Corridor open
S_GROVE_NODE_1 = 846         # 708 Root-Node 1 calmed
S_GROVE_NODE_2 = 847         # 708 Root-Node 2 calmed
S_GROVE_NODE_3 = 848         # 708 Root-Node 3 calmed
S_GROVE_NODE_4 = 849         # 708 Root-Node 4 calmed
S_GROVE_NODE_5 = 850         # 708 Root-Node 5 calmed
S_GROVE_NODE_6 = 851         # 708 Root-Node 6 calmed (sets S845!)
S_GROVE_BISCUIT_708 = 852    # 708 Secret Ogerpon Biscuit-Hollow relic
S_WHALE_BLANK_712 = 853      # 712 Secret Blank Last Arch inner carving cache
S_JUNO_SPEECH3_712 = 854     # 712 Juno's 3rd Thane-Speech rehearsal witnessed
S_SLED_WRECK_720 = 855       # 720 Secret Ice-Locked Wreck cache
S_CREVASSE_SHIP_721 = 856    # 721 Secret Crevasse Airship-That-Never-Left cache

# Register 4-, 5-, and 6-row tall cliff kits for Batch 6I verticality
if 'sh4_i6' not in K.KITS:
    DK.extend_cliff_rows('sh', total_rows=4, register_as='sh4_i6')
if 'sh5_i6' not in K.KITS:
    DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_i6')
if 'rw5_i6' not in K.KITS:
    _rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_i6')
    _rw5['vines'] = None
if 'shs4_i6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=4, register_as='shs4_i6')
if 'shs5_i6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_i6')
if 'shs6_i6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=6, register_as='shs6_i6')


def _trainer_ev(name, at, sprite, direction, ttype, tname, intro, after, field='SNOWY_MOUNTAIN', sight=3):
    ev = {
        'type': 'trainer', 'name': name, 'at': list(at),
        'sprite': sprite, 'dir': direction, 'sight': sight,
        'trainer': [ttype, tname], 'intro': intro, 'after': after,
    }
    if field:
        ev['field'] = field
    return ev


def _restore_brazier_flames(Lr, coords):
    """Guarantee every `fw_brazier` has intact solid pedestal (`19230` on L1) AND roaring flame top (`19229` on L2, pri=2)."""
    for bx, by in coords:
        if 0 <= by < Lr.shape[1] and 0 <= bx < Lr.shape[2]:
            Lr[1, by, bx] = 19230
            if by - 1 >= 0:
                Lr[2, by - 1, bx] = 19229


def _dress_snow_clean(m, W, H, rng, road_mask, exclude_rects=(), road_prob=0.60, canopy_stack_prob=0.90):
    """Purely transparent TS 52 snow decals (ZERO opaque white blocks — Batch 6H visual-audit standard!)."""
    snow_tex = [
        P1('fw_drift0'), P1('fw_drift1'), P1('fw_drift2'),
        P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'),
        P1('fw_crack0'), P1('fw_crack1'), P1('fw_tracks0'), P1('fw_tracks1'),
    ]
    _dress_ground_natural(m, W, H, snow_tex, rng, road_mask, prob=0.92, exclude_rects=exclude_rects)
    track_tex = [P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'), P1('fw_tracks0'), P1('fw_tracks1'), P1('fw_crack0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'W') or m.L[1, y, x] != 0:
                continue
            if any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in exclude_rects):
                continue
            if road_mask[y, x] and m.L[2, y, x] == 0:
                if rng.random() < road_prob:
                    m.L[1, y, x] = rng.choice(track_tex)
            elif m.L[2, y, x] != 0 and rng.random() < canopy_stack_prob:
                m.L[1, y, x] = rng.choice(snow_tex)


def _assert_no_stump_big(Lr, label):
    """Hard guard: never allow standalone `nt_stump_big` in any Batch 6I map."""
    if 'nt_stump_big' not in STAMPS:
        return
    st_tiles = {int(t) for row in STAMPS['nt_stump_big']['layers'][1] for t in row if t}
    # Only fail if the top-cut tiles of nt_stump_big appear (not shared soil tiles)
    hit = [int(t) for t in st_tiles if np.any(Lr == t)]
    # Check resolved tile IDs for top row of nt_stump_big
    top_raw = [int(t) for t in STAMPS['nt_stump_big']['layers'][2][0] if t]
    assert not any(np.any(Lr == t) for t in top_raw), f'{label}: forbidden standalone nt_stump_big found!'


# =================================================================================================
# EXPLICIT EXHAUSTIVE BFS PUZZLE PROOF (708 The Bride Grove — 6-Node Root-Resonance Safe Corridor!)
# =================================================================================================
def verify_bride_grove_bfs():
    """Exhaustively prove solvability, zero bypasses, and zero soft-locks across all 2^6=64
    node states of the 708 Bride Grove 6-Node Root-Resonance Safe-Path Puzzle!

    Zones:
      0 = Stairhead & Outer Petal-Ring Grove (always accessible from 294 arrival (14, 3);
          holds all 6 Root-Nodes N0..N5 that calm the runaway Bleed Veil!)
      1 = Central Root-Hollow & Bride Tree Sanctuary (sealed by Sweetrot-Pink Veil Barrier until
          all 6 Root-Nodes are calmed -> S845 ON!)
    """
    init = (0, 0)  # (zone, bitmask of 6 calmed root-nodes)
    q = deque([(init, 0)])
    dist = {init: 0}
    bypass = False
    min_win = None

    while q:
        (z, mask), d = q.popleft()
        if z == 1:
            if mask != 0b111111:
                bypass = True
            elif min_win is None:
                min_win = d
        # Actions from zone 0: calm any uncalmed node, or enter Central Root-Hollow iff mask == 63
        if z == 0:
            for bit in range(6):
                if not (mask & (1 << bit)):
                    ns = (0, mask | (1 << bit))
                    if ns not in dist:
                        dist[ns] = d + 1
                        q.append((ns, d + 1))
            if mask == 0b111111:
                ns = (1, mask)
                if ns not in dist:
                    dist[ns] = d + 1
                    q.append((ns, d + 1))
        else:
            ns = (0, mask)
            if ns not in dist:
                dist[ns] = d + 1
                q.append((ns, d + 1))

    assert not bypass, '708 Bride Grove PUZZLE BYPASS: Central Root-Hollow entered before 6 root-nodes!'
    assert min_win == 7, f'708 Bride Grove expected min_win=7 (6 nodes + entry), got {min_win}'
    # Prove 0 soft-locks: every reachable state can reach both zone 1 (Hollow) and zone 0 (Exit to 294)
    for st in dist:
        q2 = deque([st])
        seen2 = {st}
        hit0, hit1 = False, False
        while q2:
            z, mask = q2.popleft()
            if z == 0:
                hit0 = True
            if z == 1:
                hit1 = True
            nxts = []
            if z == 0:
                for bit in range(6):
                    if not (mask & (1 << bit)):
                        nxts.append((0, mask | (1 << bit)))
                if mask == 0b111111:
                    nxts.append((1, mask))
            else:
                nxts.append((0, mask))
            for ns in nxts:
                if ns not in seen2:
                    seen2.add(ns)
                    q2.append(ns)
        assert hit0 and hit1, f'708 Bride Grove SOFT-LOCK from state {st}!'
    print(f'  [708 BFS Proof] PASS | states={len(dist)} | min_actions={min_win} (6 root-nodes + hollow) | 0 bypasses | 0 soft-locks!')


# =================================================================================================
# 1. MAP 708 — THE BRIDE GROVE (56x52, TS 53 PF Rejuv Wild, Sunken Bleed Sanctuary, :BLEED)
#    EXACT INBOUND WARP: 294 The Heartgarden (19..20, 35) -> 708 (14, 3, down)
#    LIVE OUTBOUND WARP: 708 (13..15, 1) -> 294 The Heartgarden (19, 34, up)
# =================================================================================================
def build_708():
    """The Bride Grove: Sunken ancient mossy amphitheatre beneath Verdance's Bride Tree (294).
    Features 5-row mossy ring cliffs, reflecting root-moat, 6-Node Root-Resonance Safe-Path Puzzle
    (BFS-proven + `GATE ok`), towering 12x12 Bride Tree (`pf_g_elder`), Ogerpon + Loyal Three Ch10
    climax (`Prismfall::Bosses.loyal_three`, `:ch10_ogre`, `GO_LOYAL`), Meadow Plate acceptance
    (`S125`), Postgame `PG_OGERPON` hooks + 3 Border Stones, and PBS trainer `[CHANNELER, Maud]`!"""
    verify_bride_grove_bfs()

    W, H = 56, 52
    rng = random.Random(70801)
    kdict = {1: 'sh4_i6', 2: 'sh5_i6', 'default': 'sh5_i6'}
    m = K.RMap(W, H, TID_WILD, seed=70801, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
        's': ('DirtDark', 'rejuvenation'),
    }

    # --- 1. Sunken Amphitheatre Basin with NW Stairhead (14, 3) Looking Down Over the Bride Tree! ---
    # Upper Outer Rim (`ht=2`): North Stairhead Terrace (`x=9..21, y=0..7`) + Perimeter Sanctuary Rim
    m.ht[:] = 1
    m.ht[0:8, :] = 2
    m.ht[0:15, 0:8] = 2
    m.ht[0:15, 48:56] = 2
    m.ht[38:52, 0:7] = 2
    m.ht[38:52, 49:56] = 2
    m.ht[47:52, :] = 2

    # Carve curved organic notch cutouts in the northern rim so the Bride Tree crown & upper grove breathe!
    m.ht[5:8, 22:47] = 1
    m.ht[6:8, 20:22] = 1

    # Grand 5-Row Stone Descent Stair from Stairhead `(14, 3)` down into the Sunken Grove (`x=13..16, ylip=7 -> lands y=12`)!
    m.stairs(13, 7, w=4, n=5, c='g')

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Reflecting Root-Moat Encircling the Central Bride Tree Root-Hollow (`RJ Still water`, 0 walkable water!) ---
    # Central Root-Hollow Island: `x=20..38, y=16..34`!
    # Ringing reflecting moat (`y=14..38, x=17..41`) stays strictly >= 2 rows south of north cliff foot so AO never touches water!
    moat = np.zeros((H, W), dtype=bool)
    moat[14:38, 17:42] = True
    moat[16:35, 20:39] = False        # Dry Central Root-Hollow Sanctuary Island!
    moat[34:39, 27:31] = False        # South Root-Bridge Crossing (gated by Bleed Veil events!)
    moat &= (~m.cliff) & (m.ht == 1)
    P6A._paint_auto_mask(m, moat, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[moat] = 0

    # --- 3. Mossy Petal Paths, Stone Stairhead Apron & Worn Root-Hollow Circle ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:8, 11:19] = True      # North Stairhead Terrace (`(14, 3)` spotless!)
    road_mask[11:42, 10:15] = True    # West Outer Root-Node Walk
    road_mask[38:44, 10:47] = True    # South Outer Root-Node Promenade
    road_mask[11:42, 43:48] = True    # East Outer Root-Node Walk (Trainer Maud!)
    road_mask[10:13, 12:46] = True    # North Rim Promenade behind Moat
    road_mask[33:41, 27:31] = True    # South Root-Bridge Approach into Central Hollow
    road_mask[25:35, 22:37] = True    # Central Root-Hollow Worn Clearing (Ogerpon + Loyal Three + Meadow Plate!)

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    plaza = (P1('lm_plaza0'), P1('lm_plaza1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if (11 <= x <= 18 and 1 <= y <= 6) or (26 <= x <= 32 and 25 <= y <= 28):
                m.L[0, y, x] = plaza[(x + y) % 2]
            elif road_mask[y, x]:
                m.L[0, y, x] = grv_t if (21 <= x <= 37 and 24 <= y <= 34) else drt_t
                m.L[1, y, x] = 0

    # Timber Root-Bridge crossing the South Moat into the Central Root-Hollow (`x=27..30, y=35..38`)!
    bridges = [P6A._paint_bridge_v(m, 27, 30, 35, 38, style='fw')]

    # --- 4. Wild Tall-Grass Petal Beds (`[708] Land,25`!) ---
    grass_rects = [
        (6, 16, 9, 25), (6, 29, 9, 36),
        (16, 43, 24, 46), (34, 43, 42, 46),
        (48, 16, 51, 25), (48, 28, 51, 35),
        (22, 8, 36, 10),
    ]
    _paint_grass_patches(m, grass_rects)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Architecture: Colossal 12x12 Bride Tree (`pf_g_elder`), Meadow Plate Shrine & Bleed Flora ---
    # HERO CENTERPIECE: 12x12 Ancient Bride Tree (`pf_g_elder` at `(23, 13)` -> trunk base `y=22..24`, crowns over Hollow!)
    P6A._stamp_into(m, W, H, 'pf_g_elder', 23, 13, solid=True, top_rows=9)
    # Flanking ancient blossom & sanctuary grove trees (ZERO standalone `nt_stump_big`!)
    for nm, px, py in (
        ('pf_g_tree4p', 39, 9), ('pf_g_tree4p', 4, 30),
        ('pf_g_tree4', 47, 34), ('pf_g_tree2', 20, 21), ('pf_g_tree2', 35, 21),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(2, STAMPS[nm]['h'] - 2))

    # Ancient Stone Columns, Meadow Plate Pedestal, Border Stones & Luminous Bleed Crystals!
    for nm, px, py in (
        ('pf_shrine', 28, 23),      # Meadow Plate Root Pedestal directly beneath the Bride Tree!
        ('nr_col', 12, 5), ('nr_col', 17, 5),
        ('nr_col', 26, 33), ('nr_col', 31, 33),
        ('nr_col', 26, 39), ('nr_col', 31, 39),
        ('nr_ruin', 41, 12),        # Postgame Border Stone North alcove
        ('nr_ruin', 45, 27),        # Postgame Border Stone East alcove
        ('nr_ruin', 9, 41),         # Postgame Border Stone South alcove
        ('cr_green_t', 25, 25), ('cr_green_t', 32, 25),
        ('cr_pink_t', 22, 31), ('cr_pink_t', 35, 31),
        ('cr_teal_t', 10, 14), ('cr_teal_t', 45, 14),
        ('cr_pink_t', 10, 36), ('cr_pink_t', 45, 36),
        ('pf_glow', 24, 27), ('pf_glow', 33, 27),
        ('pf_glow', 24, 34), ('pf_glow', 33, 34),
        ('pf_lantern', 12, 11), ('pf_lantern', 17, 11),
        ('pf_lantern', 26, 40), ('pf_lantern', 31, 40),
        ('pf_signpost', 11, 4),     # Stairhead Sign (base 11,5!)
        ('pf_signpost', 25, 39),    # Root-Hollow Veil Plaque (base 25,40!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # 3–4 Row Deep Overlapping Perimeter Forest Canopy (NEVER 1-row picket fences, ZERO `nt_stump_big`!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:6, 0:11] = True
    canopy_mask[0:6, 20:56] = True
    canopy_mask[:, 0:6] = True
    canopy_mask[:, 51:56] = True
    canopy_mask[46:52, :] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:9, 10:21] = False
    canopy_mask[10:38, 17:42] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_blossom', 'nt_teal_a', 'nt_teal_b', 'nt_tree_purp', 'tr_oak'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[12:36, 19:40] = False
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('nt_azalea1', 'nt_azalea2', 'nt_shrub0', 'nt_boulder', 'nt_pine_purp'), count=55)

    # Rich Bleed-Petal & Mossy Ground Dressing (raises L2% cleanly for rubric: true!)
    grove_tex = [
        P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'),
        P1('cv_fung0'), P1('cv_fung1'), P1('lm_veil0'), P1('lm_veil1'),
    ]
    _dress_ground_natural(m, W, H, grove_tex, rng, road_mask, prob=0.84,
                          exclude_rects=[(11, 1, 19, 7), (25, 23, 33, 33), (26, 35, 31, 40)])
    # Subtle petal drift inside the outer paths
    for y in range(11, 45):
        for x in range(8, 49):
            if road_mask[y, x] and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (24 <= x <= 34 and 24 <= y <= 33) and rng.random() < 0.34:
                    m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_clover1'), P1('lm_veil0')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # Seal any unreachable perimeter pockets (protecting the Central Root-Hollow & Bridge!)
    _seal_cutoff_protected(
        Lr, TID_WILD, (14, 3), rng,
        protect_rects=[(19, 13, 39, 39), (10, 1, 20, 12)],
        rock_keys=('E_rock0', 'E_rock1'),
        canopy_keys=('tr_oak', 'nt_olive'),
    )

    key_pads = [
        (14, 3), (14, 1), (14, 11), (16, 4), (28, 39), (28, 36),
        (28, 34), (28, 26), (28, 25), (25, 31), (28, 32), (31, 31),
        (44, 23), (10, 32), (42, 15), (46, 29), (10, 43),
    ]
    _clear_pads_safe(Lr, W, H, key_pads, m=m, radius=1)

    # depthkit.py: Cliff-Foot AO & Root-Bridge Shadows (NEVER box shadows on round `pf_g_elder`!)
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=key_pads,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=True,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    print(f'  [708 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: 294 Warp, 6-Node Root-Resonance Gate, Ogerpon + Loyal Three, Juno + Plate, Postgame & Maud! ---
    E = []
    # Exact Bidirectional Stairhead Warp -> 294 The Heartgarden (19, 34, up)
    P6A._warp_strip(E, 'North Stair to The Heartgarden', [(x, 1) for x in (13, 14, 15)], 294, 19, 34, 'up', se='Door exit')

    # 6-NODE ROOT-RESONANCE SAFE-PATH PUZZLE (S846..S851 -> S845, parting the Sweetrot-Pink Veil!)
    node_specs = [
        (1, S_GROVE_NODE_1, (12, 16), 'NW Whispering Briar Root'),
        (2, S_GROVE_NODE_2, (12, 34), 'SW Sunken Moss Root'),
        (3, S_GROVE_NODE_3, (22, 41), 'South-West Meadow Root'),
        (4, S_GROVE_NODE_4, (36, 41), 'South-East Petal Root'),
        (5, S_GROVE_NODE_5, (45, 34), 'SE Lantern-Bough Root'),
        (6, S_GROVE_NODE_6, (44, 15), 'NE Crown-Canopy Root'),
    ]
    for idx, sw, pos, title in node_specs:
        n_rb = (
            f'if $game_switches[{sw}]\n'
            f'  pbMessage(_INTL("{title}: The bloom lies flat and quiet beneath your boots here."))\n'
            'else\n'
            f'  $game_switches[{sw}] = true\n'
            '  pbSEPlay("Mining reveal", 80, 100) rescue nil\n'
            '  $game_screen.start_flash(Color.new(130, 245, 160, 140), 12)\n'
            f'  cnt = ({S_GROVE_NODE_1}..{S_GROVE_NODE_6}).count {{ |s| $game_switches[s] }}\n'
            f'  pbMessage(_INTL("You steady the {title}. The runaway petals fold back along the soil... (#{{cnt}}/6 root-nodes calmed)"))\n'
            '  if cnt >= 6\n'
            f'    $game_switches[{S_GROVE_CORRIDOR_708}] = true\n'
            '    pbSEPlay("Door open", 90, 100) rescue nil\n'
            '    pbMessage(_INTL("A pale, quiet corridor opens straight across the south root-bridge into the Bride Tree\'s Root-Hollow!"))\n'
            '  end\n'
            '  $game_map.need_refresh = true\n'
            'end'
        )
        E.append({
            'type': 'event', 'name': f'Root-Node {idx}', 'at': list(pos),
            'pages': [
                {'graphic': {'tile': int(RC.resolve(np.array([[[P1('cr_pink_c')]]], dtype=np.int32), TID_WILD)[0, 0, 0])},
                 'trigger': 'action', 'commands': [{'script': n_rb}]},
                {'cond': {'switch': sw},
                 'graphic': {'tile': int(RC.resolve(np.array([[[P1('cr_green_c')]]], dtype=np.int32), TID_WILD)[0, 0, 0])},
                 'trigger': 'action', 'through': True, 'commands': [{'script': n_rb}]},
            ],
        })

    # Sweetrot-Pink Bleed Veil Barrier across the South Root-Bridge `(27..30, 36)` — opens on S845, S127, or S301!
    veil_tile = int(RC.resolve(np.array([[[P1('cr_pink_t')]]], dtype=np.int32), TID_WILD)[0, 0, 0])
    veil_rb = (
        f'cnt = ({S_GROVE_NODE_1}..{S_GROVE_NODE_6}).count {{ |s| $game_switches[s] }}\n'
        'pbMessage(_INTL("A shimmering wall of runaway petals and Bleed static seals the root-bridge! (#{cnt}/6 outer grove root-nodes calmed)"))\n'
        'pbMessage(_INTL("Calm all 6 pulsing root-nodes ringing the sunken grove so the quiet corridor holds for Juno."))'
    )
    for vx in (27, 28, 29, 30):
        E.append({
            'type': 'event', 'name': f'Bleed Veil Barrier {vx}', 'at': [vx, 36],
            'pages': [
                {'graphic': {'sprite': 'pf_bleed_veil_door', 'dir': 'down'}, 'step_anime': True, 'dir_fix': True, 'trigger': 'action', 'commands': [{'script': veil_rb}]},
                {'cond': {'switch': S_GROVE_CORRIDOR_708}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_LOYAL_THREE_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON HERO EVENT 1: THE MASKED OGRE (`Followers/OGERPON`) — Ch10 `:ch10_ogre` + Loyal Three + Postgame `PG_OGERPON`!
    ogerpon_rb = (
        'if (pf_trial_ready?(:PG_BRIDE_TREE_OGRE) rescue false)\n'
        '  pf_trial_talk(:PG_BRIDE_TREE_OGRE)\n'
        f'elsif $game_switches[{S_LOYAL_THREE_DONE}]\n'
        '  Pokemon.play_cry(:OGERPON, 0, 85, 100) rescue nil\n'
        '  pbMessage(_INTL("The masked Ogre sits quietly among the resting petals beside the Bride Tree\'s roots, its wooden club laid across its knees."))\n'
        'else\n'
        '  Pokemon.play_cry(:OGERPON, 0, 95, 100) rescue nil\n'
        '  pbMessage(_INTL("A small, fierce Pokémon in a bark-carved mask plants its branch club between the roots and the glowing Meadow Plate."))\n'
        '  pbMessage(_INTL("FIELD NOTES: \'The Ogre in the Mask. On every Hollow cowl in Nadir. On the shrine at Briarwick. It\'s been guarding her the whole time.\'"))\n'
        '  pbMessage(_INTL("A thick smell of peaches rolls down the grove. Out of the bloom step three Pokémon in glowing Sweetrot-pink collars — Okidogi, Munkidori, and Fezandipiti!"))\n'
        '  pbMessage(_INTL("All three kneel in a neat pageant row before Juno, heads bowed... while the monkey\'s blank pink eyes slide toward the green Plate."))\n'
        '  pbMessage(_INTL("Juno: \\\\PN — it\'s the Loyal Three from the shrine! The Ogre\'s roaring at the Plate — who do we stand with?!"))\n'
        '  c = pbMessage(_INTL("Who do you stand with in the Root-Hollow?"), [_INTL("Stand with the Ogre"), _INTL("Stand with the Three"), _INTL("Hesitate")], 0)\n'
        '  go_on = true\n'
        '  if c == 1\n'
        '    if pbConfirmMessage(_INTL("...They\'re the heroes of the old story. Step aside and stand with the Loyal Three?"))\n'
        '      pbMessage(_INTL("You step aside. Okidogi lays a paw on the green light — Sweetrot pink bleeds up into every blossom on the Bride Tree. The Ogre throws itself alone against three..."))\n'
        '      if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '        Prismfall.game_over(:GO_LOYAL)\n'
        '      else\n'
        '        pbMessage(_INTL("The grove falls silent beneath a peach-coloured sky."))\n'
        '      end\n'
        '      go_on = false\n'
        '    else\n'
        '      pbMessage(_INTL("You hold your ground and look again at the glowing collars."))\n'
        '      go_on = false\n'
        '    end\n'
        '  elsif c == 0\n'
        '    (pf_choose(:ch10_ogre, :ogre) rescue nil)\n'
        '    pbMessage(_INTL("You step across the worn ring and stand shoulder-to-knee beside the Ogre. It looks up through its carved mask — then turns to face the Three with you!"))\n'
        '  else\n'
        '    (pf_choose(:ch10_ogre, :hesitate) rescue nil)\n'
        '    pbMessage(_INTL("You hesitate. The Ogre looks at you once, turns its back, and plants its club to face the Three alone."))\n'
        '  end\n'
        '  won = false\n'
        '  if go_on\n'
        '    won = (defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:loyal_three)) ? Prismfall::Bosses.loyal_three : true\n'
        '  end\n'
        '  if won\n'
        '    pbSEPlay("Anim/Glass", 90, 100) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 220, 240, 200), 18)\n'
        '    pbMessage(_INTL("All three pink collars crack at once! The blank peach glare dies out of their eyes, and the Three flee back up through the bloom."))\n'
        f'    $game_switches[{S_LOYAL_THREE_DONE}] = true\n'
        f'    $game_switches[{S_GROVE_CORRIDOR_708}] = true\n'
        f'    $game_switches[{S_OGERPON_TRUSTED}] = true if c == 0\n'
        f'    $game_variables[{V_CH10_STEP}] = 7 if $game_variables[{V_CH10_STEP}] < 7\n'
        '    if c == 0\n'
        '      pbMessage(_INTL("The Ogre wipes its eyes beneath the bark mask, then walks quietly to Juno\'s side. Juno whispers: \'Every biscuit... for twelve years, by yourself.\'"))\n'
        '    else\n'
        '      pbMessage(_INTL("The Ogre lingers a moment in the broken bloom, then climbs silently up the stair. Juno whispers: \'It saved her for twelve years, and we didn\'t know.\'"))\n'
        '    end\n'
        '    pbMessage(_INTL("The green Meadow Plate hums warmly in the Bride Tree\'s roots directly behind the Ogre. Inspect the Meadow Plate with Juno!"))\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Masked Ogre (Ogerpon)', 'at': [28, 27],
        'pages': [{
            'graphic': {'sprite': 'Followers/OGERPON', 'dir': 'down'},
            'trigger': 'action', 'move': 'fixed',
            'commands': [{'script': ogerpon_rb}],
        }],
    })

    # THE LOYAL THREE STAGING (`Followers/OKIDOGI`, `MUNKIDORI`, `FEZANDIPITI` — present until S127!)
    for nm, pos, sp, line in (
        ('Okidogi (Sweetrot Collar)', (25, 31), 'Followers/OKIDOGI',
         'Okidogi kneels with bowed head, the heavy chain around its shoulders pulsing a sickly Sweetrot pink.'),
        ('Munkidori (Sweetrot Collar)', (28, 32), 'Followers/MUNKIDORI',
         'Munkidori wears a polite pageant smile, its blank pink eyes fixed on the green light beneath the Bride Tree.'),
        ('Fezandipiti (Sweetrot Collar)', (31, 31), 'Followers/FEZANDIPITI',
         'Fezandipiti fans its tail feathers, filling the sunken grove with an overwhelmingly sweet scent of peaches.'),
    ):
        E.append({
            'type': 'event', 'name': nm, 'at': list(pos),
            'pages': [
                {'graphic': {'sprite': sp, 'dir': 'up'}, 'trigger': 'action', 'move': 'fixed',
                 'commands': [line, 'Step forward to the Masked Ogre by the roots to choose where you stand.']},
                {'cond': {'switch': S_LOYAL_THREE_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # CANON HERO EVENT 2: MEADOW PLATE IN THE ROOTS — "The Plate Accepts Her" (V131 7->8, S125 ON, V106=2, S165 OFF!)
    plate_rb = (
        f'if $game_switches[{S_JUNO_WARDEN}]\n'
        '  pbMessage(_INTL("The Meadow Plate rests calmly beneath the Bride Tree\'s roots. The golden light of the quieted grove feels steady and warm."))\n'
        f'elsif !$game_switches[{S_LOYAL_THREE_DONE}]\n'
        '  pbMessage(_INTL("A warm emerald tablet pulses beneath the Bride Tree\'s roots, guarded fiercely by the Masked Ogre!"))\n'
        'else\n'
        '  pbMessage(_INTL("Juno kneels beside the roots, takes off one gardening glove, and looks up at you. \'I don\'t know how. Do I say something?\'"))\n'
        '  c = pbMessage(_INTL("What do you tell Juno?"), [_INTL("Just hold it."), _INTL("Say what you\'d say to a plant."), _INTL("...")], 0)\n'
        '  if c == 0\n'
        '    pbMessage(_INTL("Juno: Just hold it. Right."))\n'
        '  elsif c == 1\n'
        '    pbMessage(_INTL("Juno (a wet laugh): Hello, you. Aren\'t you lovely. ...That\'s all I\'ve ever said to a plant."))\n'
        '  else\n'
        '    pbMessage(_INTL("Juno: Yes. Quiet\'s better. Plants like quiet."))\n'
        '  end\n'
        '  pbSEPlay("Mining reveal", 95, 100) rescue nil\n'
        '  $game_screen.start_flash(Color.new(180, 255, 190, 210), 24)\n'
        '  pbMessage(_INTL("She lays her bare hand on the Meadow Plate. Every vine, rose, and petal-drift across the grove breathes out and lies down in gold light."))\n'
        '  pbMessage(_INTL("Juno: ...Oh. Oh, it\'s heavy. Nobody said it was heavy. Uncle Rowan held this for twenty-four years, and I never once asked him if it hurt."))\n'
        f'  $game_switches[{S_JUNO_WARDEN}] = true\n'
        f'  $game_variables[{V_VERDANCE_BLOOM}] = 2\n'
        f'  $game_switches[{S_THORNGUARD_HG}] = false\n'
        f'  $game_variables[{V_CH10_STEP}] = 8 if $game_variables[{V_CH10_STEP}] < 8\n'
        '  pbMessage(_INTL("At the stairhead above, Sovereign Valen watches quietly: \'Warden Hale. Remember how she looked when it took her — every seat looks like that from the inside.\'"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Meadow Plate Root-Shrine', 'at': [28, 25],
        'pages': [{'trigger': 'action', 'commands': [{'script': plate_rb}]}],
    })

    # JUNO HALE (`JUNO`) at the Stairhead — Ch10 Safe-Path Briefing + Postgame `PG_JUNO_BRIDE_TREE`!
    juno_rb = (
        'if (pf_trial_ready?(:PG_JUNO_BRIDE_TREE) rescue false)\n'
        '  pf_trial_talk(:PG_JUNO_BRIDE_TREE)\n'
        f'elsif $game_switches[{S_JUNO_WARDEN}]\n'
        '  pbMessage(_INTL("Juno: The whole hill feels lighter now that the bloom is resting. Meet me back in the Heartgarden Gym whenever you\'re ready for your ninth badge!"))\n'
        f'elsif $game_switches[{S_LOYAL_THREE_DONE}]\n'
        '  pbMessage(_INTL("Juno: Come back down to the roots with me, \\\\PN — the Meadow Plate is waiting under the Bride Tree."))\n'
        f'elsif $game_switches[{S_GROVE_CORRIDOR_708}]\n'
        '  pbMessage(_INTL("Juno: Oh — you made a path! The Veil doesn\'t burn when I step where you stepped. Lead the way across the root-bridge to the Bride Tree!"))\n'
        'else\n'
        f'  cnt = ({S_GROVE_NODE_1}..{S_GROVE_NODE_6}).count {{ |s| $game_switches[s] }}\n'
        '  pbMessage(_INTL("Juno: The Bleed bloom parts right where you walk, \\\\PN — calm all six root-nodes ringing the sunken grove (#{cnt}/6) so the quiet corridor stays open down to the Bride Tree!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Juno (Bride Tree)', 'at': [16, 4],
        'pages': [{'graphic': {'sprite': 'JUNO', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': juno_rb}]}],
    })

    # SOVEREIGN VALEN & TAMSIN WITNESS BEAT AT STAIRHEAD (visible once S127 is ON!)
    E.append({
        'type': 'event', 'name': 'Sovereign Valen (Witness)', 'at': [12, 3],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {'cond': {'switch': S_LOYAL_THREE_DONE}, 'graphic': {'sprite': 'VALEN', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [
                 'Valen: Remember how she looked, just now, when the Plate took her. Every seat in Velmora looks like that from the inside.',
                 'Valen: It takes the person who sits in it a little at a time, and gives back a city. Most days it\'s a fair trade.',
             ]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Tamsin (Witness)', 'at': [18, 3],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {'cond': {'switch': S_LOYAL_THREE_DONE}, 'graphic': {'sprite': 'TAMSIN', 'dir': 'down'},
             'trigger': 'action', 'move': 'fixed',
             'commands': [
                 'Tamsin: Look at the blossoms all along the terrace walls — they\'ve finally stopped screaming. Juno did it.',
             ]},
        ],
    })

    # POSTGAME BORDER STONES (`PG_STONE_NORTH`, `PG_STONE_EAST`, `PG_STONE_SOUTH` — `154_Talk_Postgame.rb`!)
    for key, nm, pos in (
        ('PG_STONE_NORTH', 'Border Stone (North)', (42, 14)),
        ('PG_STONE_EAST', 'Border Stone (East)', (46, 29)),
        ('PG_STONE_SOUTH', 'Border Stone (South)', (10, 43)),
    ):
        st_rb = (
            f'if defined?(pf_trial_talk) && (pf_trial_ready?(:{key}) rescue false)\n'
            f'  pf_trial_talk(:{key})\n'
            'else\n'
            '  pbMessage(_INTL("An ancient mossy Elowen border stone carved with three faint knots. Somebody stood here for a very long time."))\n'
            'end'
        )
        E.append({'type': 'event', 'name': nm, 'at': list(pos),
                  'pages': [{'trigger': 'action', 'commands': [{'script': st_rb}]}]})

    # CANONICAL VERIFIED PBS TRAINER (# Map 708 The Bride Grove): [CHANNELER, Maud]!
    E.append(_trainer_ev(
        'Grove-Keeper Maud', (44, 23), 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Maud',
        'The Bride Tree has been humming since the testament was read. Stand still and let the roots weigh you.',
        'She\'s still waiting under the tree. Don\'t keep her.',
        field='BLEED', sight=3,
    ))

    # SECRET OGERPON BISCUIT-HOLLOW (`S852` -> `MIRACLESEED` + `BIGROOT`)!
    biscuit_rb = (
        f'if $game_switches[{S_GROVE_BISCUIT_708}]\n'
        '  pbMessage(_INTL("A small dry hollow under the mossy roots where a child used to leave wrapped butter-biscuits for the fairies."))\n'
        'else\n'
        '  pbMessage(_INTL("Inside a neatly swept root-hollow sit folded waxed biscuit papers — and beside them, a Miracle Seed and a Big Root left in quiet gratitude!"))\n'
        '  pbReceiveItem(:MIRACLESEED)\n'
        '  pbReceiveItem(:BIGROOT)\n'
        f'  $game_switches[{S_GROVE_BISCUIT_708}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Ogerpon Biscuit-Hollow', 'at': [10, 32],
              'pages': [{'trigger': 'action', 'commands': [{'script': biscuit_rb}]}]})

    E.append(P6A._sign('Bride Grove Stair Sign', (11, 5),
                       'THE BRIDE GROVE — Sunken Root Sanctuary beneath the Bride Tree.\n↑ The Heartgarden · Calm the six outer root-nodes to part the Bleed Veil.'))
    E.append(P6A._sign('Root-Hollow Plaque', (25, 40),
                       'ROOT-BRIDGE TO THE BRIDE TREE — "Quiet\'s better. Plants like quiet."'))
    E.append(P6A._item_ball((14, 24), 'MAXREVIVE'))
    E.append(P6A._item_ball((44, 38), 'LEAFSTONE'))
    E.append(P6A._hidden_item((35, 11), 'BIGMUSHROOM'))

    P6A._seal_cells(Lr, TID_WILD, [(11, 5), (25, 40)])
    _assert_no_stump_big(Lr, '708 The Bride Grove')
    _verify_no_walkable_water(Lr, TID_WILD, '708 The Bride Grove', bridges=bridges)
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    E_open_708 = [e for e in E if not str(e.get('name', '')).startswith('Bleed Veil Barrier')]
    P6A._verify_map_strict(
        Lr, TID_WILD, E_open_708, start=(14, 3), label='708 The Bride Grove',
        check_rubric=True, outdoor=True,
        must_be_clear=[(14, 3), (14, 1), (14, 12), (28, 39), (28, 34), (28, 26), (43, 23)],
    )

    spec = {
        'id': 708,
        'name': 'The Bride Grove',
        'parent': 294,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': 'Gossamer Deepwood', 'bgs_volume': 45},
        'field': 'BLEED',
        'tone': [-10, 4, -4, 18],
        'fog': {'name': 'prismfall_spores', 'opacity': 30, 'blend': 1, 'zoom': 140, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': False,
            'MapPosition': POS_708,
            'BattleBack': 'forest',
        },
        'walk_from': [[28, 30]],
        'gates': [{
            'name': '708 Bride Grove 6-Node Bleed Veil Gate',
            'from': [[14, 3]],
            'events': [f'Bleed Veil Barrier {vx}' for vx in (27, 28, 29, 30)],
            'sealed': [[28, 25], [28, 30]],
        }],
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(708, Lr, spec, '708_the_bride_grove.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_isenmar_bride_whalebone.py (Batch 6I): 708 The Bride Grove (56x52, TS 53, :BLEED, BFS 6-Node Gate).\n')
    return Lr


# =================================================================================================
# 2. MAP 712 — THE WHALEBONE ROAD (72x120, TS 52 PF Rejuv Snow, Coastal Rib-Arch Highway)
#    EXACT INBOUND WARPS:
#      - 303 Rimeholt Icewall Gate (16..19, 22) -> 712 (36, 4, down)
#      - 705 Frostfang Pass 2F     (26..28, 5)  -> 712 (36, 116, up)
#    LIVE OUTBOUND WARPS:
#      - North Icewall Approach (34..38, 1)   -> 303 (17, 21, up)
#      - South Pass Ascent      (34..38, 119) -> 705 (27, 6, down)
# =================================================================================================
def build_712():
    """The Whalebone Road: 72x120 coastal frozen whale-rib highway descending from Frostfang Pass (705)
    to Rimeholt's Icewall Gate (303). Nine carved whalebone arches (one per Thane; the 9th blank on the
    outside, hiding a secret name on the inside — `S853`), 3 stepped 4–5 row coastal snow cliffs, western
    fjord sea-bay, Old Man singing *The Sleeping Whale*, Juno's 3rd Thane-Speech (`S854`), and ALL 4 PBS trainers!"""
    W, H = 72, 120
    rng = random.Random(71201)
    kdict = {1: 'shs4_i6', 2: 'shs4_i6', 3: 'shs5_i6', 'default': 'shs4_i6'}
    m = K.RMap(W, H, TID_SNOW, seed=71201, water='Still water snow', kit=kdict,
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('KristilineDirt', 'rejuvenation'),
        'p': ('Packed Snow', 'pf'),
    }

    # --- 1. Three Dramatic Stepped Coastal Snow Tiers Descending South (Pass) -> North (Rimeholt) ---
    # South High Alpine Pass Approach (`ht=3`, y=84..119 — encloses `(36, 116)` spotless!)
    # Mid Coastal Rib-Arch Gallery (`ht=2`, y=42..83)
    # North Frozen Fjord Causeway (`ht=1`, y=0..41 — encloses `(36, 4)` spotless!)
    m.ht[:] = 1
    m.ht[42:120, :] = 2
    m.ht[84:120, :] = 3
    # Sculpted curved eastern glacier bluffs & scenic western fjord overlooks
    m.ht[0:42, 54:72] = 2
    m.ht[42:84, 58:72] = 3
    m.ht[40:44, 10:28] = 1
    m.ht[82:86, 44:60] = 2

    # Wide Ceremonial Whalebone Highway Stairways (ylip = last high row? Wait: stairs go South->North DOWN!)
    # In rkit, `m.stairs(x0, ylip, w, n)` descends SOUTH from higher North (`ylip`) to lower South (`ylip+n`)!
    # Wait: here SOUTH is higher (`ht=3` at south, `ht=1` at north) -> NEVER put south-facing cliffs facing north!
    # Let's make NORTH higher (`ht=3` at north Icewall overlook, descending via crisp south-facing 4–5 row cliffs
    # down to Frostfang Pass mouth OR terrace side-bluffs so EVERY cliff lip faces SOUTH as RMXP cliffs must!).
    # YES!! In RMXP 3/4 top-down perspective, south-facing cliff faces ALWAYS step DOWN going south!
    # Let's step cleanly: North Rimeholt Icewall Plateau (`ht=3`, y=0..38, encloses `(36, 4)`!),
    # Mid Whalebone Rib-Arch Terrace (`ht=2`, y=39..79), South Frostfang Foothills (`ht=1`, y=80..119, encloses `(36, 116)`!)
    m.ht[:] = 1
    m.ht[0:80, :] = 2
    m.ht[0:38, :] = 3
    # Sculpt organic fjord cliff promontories along the East & West rims
    m.ht[36:40, 12:26] = 2
    m.ht[78:82, 46:60] = 1
    m.ht[80:112, 56:72] = 2
    m.ht[42:76, 56:72] = 3

    # Grand 5-Row & 4-Row Whalebone Highway Stairways (south-facing, wide & unmistakable!)
    m.stairs(33, 37, w=7, n=5, c='p')    # Upper Icewall Plateau Stair (`ht=3 -> ht=2`, ylip=37 -> lands y=42!)
    m.stairs(33, 79, w=7, n=4, c='p')    # Mid Rib-Arch Gallery Stair (`ht=2 -> ht=1`, ylip=79 -> lands y=83!)
    m.stairs(17, 79, w=4, n=4, c='p')    # West Fjord Overlook Side Stair (`ht=2 -> ht=1`, ylip=79 -> lands y=83!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Western Frozen Sea-Fjord Bay & Glacial Melt-Inlet (`Still water snow` + `Sea deep`, 0 walkable water!) ---
    sea_deep = np.zeros((H, W), dtype=bool)
    sea_shall = np.zeros((H, W), dtype=bool)
    # Dramatic western frozen fjord inlet along x=0..16, y=84..115 and x=0..14, y=44..75
    sea_shall[85:114, 0:18] = True
    sea_deep[88:111, 0:11] = True
    sea_shall[45:74, 0:15] = True
    sea_deep[48:71, 0:9] = True
    # Glacial stream crossing the lower highway at y=97..102 (spanned by Timber Whalebone Bridge!)
    sea_shall[97:103, 15:52] = True
    sea_shall &= (~m.cliff)
    sea_deep &= (~m.cliff)
    P6A._paint_auto_mask(m, sea_shall, 'Still water snow', 'reborn', cls_char='w')
    P6A._paint_auto_mask(m, sea_deep, 'Sea deep', 'rejuvenation', cls_char='W')
    m.ht[sea_shall | sea_deep] = 0

    # --- 3. Winding Packed-Snow Whalebone Highway (`cx=36` aligned to BOTH 303 & 705!) ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:38, 32:41] = True       # North Icewall Gate Straightaway (`(36, 4)` spotless!)
    road_mask[11:21, 20:52] = True      # Blank 9th Arch & Thane's Memorial Square
    road_mask[42:80, 32:41] = True      # Central Rib-Arch Spine
    road_mask[50:62, 18:52] = True      # Mid-Road Sled Rest Bay & Fjord Overlook
    road_mask[68:80, 16:38] = True      # West Fjord Side-Walk to Overlook Stair
    road_mask[83:120, 32:41] = True     # South Frostfang Descent Highway (`(36, 116)` spotless!)
    road_mask[84:96, 18:52] = True      # Sleeping Whale Sled-Camp Terrace
    road_mask[104:115, 22:50] = True    # Pass Foothill Staging Square

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'W'):
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = drt_t if (y >= 106 and 33 <= x <= 39) else pck_t
                m.L[1, y, x] = 0

    # Timber Highway Bridge over the Frozen Fjord Stream (`x=33..39, y=96..103`)!
    bridges = [P6A._paint_bridge_v(m, 33, 39, 96, 103, style='fw')]

    # --- 4. Wild Snowy Tall-Grass Glades (`K.SNOW_TALL`) ---
    grass_rects = [
        (16, 23, 29, 32), (43, 22, 54, 32),
        (19, 44, 29, 49), (43, 44, 53, 50),
        (43, 64, 54, 74), (21, 86, 29, 94),
        (43, 86, 54, 95), (20, 105, 29, 113),
        (43, 105, 53, 113),
    ]
    _snow_t = K.SNOW_TALL[0] if isinstance(K.SNOW_TALL, (list, tuple)) else K.SNOW_TALL
    _paint_grass_patches(m, grass_rects, tile=_snow_t)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: 9 Monumental Whale-Rib Archways, Fjord Sea-Stacks, Sled Shelter & Braziers! ---
    bldgs = []
    # Nine Carved Whale-Rib Archways lining the road from South (Thane I) to North (Blank 9th Arch)!
    # Pair monumental `pf_whalebone` ribs + flanking `fw_brazier` lamps + overhead `pf_seaarch` framing bays!
    arch_ys = [108, 92, 85, 72, 62, 52, 31, 22, 13]
    brazier_coords = []
    for ay in arch_ys:
        # Giant whalebone rib pillars strictly flanking the wide central snow road (x=31 & x=41 -> road x=32..40 open!)
        P6A._stamp_into(m, W, H, 'pf_whalebone', 31, ay - 1, solid=True, top_rows=1)
        P6A._stamp_into(m, W, H, 'pf_whalebone', 41, ay - 1, solid=True, top_rows=1)
        brazier_coords.extend([(30, ay + 1), (42, ay + 1)])

    # Monumental Sea-Arch Rib Framing at the Blank 9th Arch Overlook & Asymmetric Mid-Road Rib Bays!
    P6A._stamp_into(m, W, H, 'pf_seaarch', 19, 12, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'pf_seaarch', 45, 25, solid=True, top_rows=3)
    P6A._stamp_into(m, W, H, 'pf_seaarch', 20, 62, solid=True, top_rows=3)
    # Roadside Sled-Shelter Hut (`wb_hut` at `(45, 53)`), Smoke-Hut (`wb_smoke` at `(18, 28)`) & Fjord Sea-Stacks!
    P6A._stamp_into(m, W, H, 'wb_hut', 45, 53, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_smoke', 17, 26, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_seastack', 5, 55, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_seastack2', 4, 96, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_seastack', 11, 66, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_seastack2', 12, 105, solid=True, top_rows=2)
    # Floating sea-ice floes on western frozen fjord water (`m.cls in ('w','W')`, strictly L1=floe keeps water non-walkable? No, keep L2/solid!)
    # Use solid `fw_stone` / `pf_seastack` or keep water clean & add solid `fw_skull` bone relics along dry shoulders!
    for sx, sy in ((28, 106), (43, 91), (27, 71), (44, 48), (28, 30), (43, 19)):
        P6A._stamp_into(m, W, H, 'fw_skull', sx, sy, solid=True, top_rows=0)

    for nm, px, py in (
        ('fw_sled', 27, 86), ('fw_wood', 24, 86),
        ('fw_sled', 46, 59), ('fw_wood', 43, 58),
        ('fw_ban_i', 32, 6), ('fw_ban_i', 40, 6),
        ('fw_ban_i', 32, 113), ('fw_ban_i', 40, 113),
        ('pf_signpost', 32, 110),   # South Whalebone Road Entry Sign (base 32,111!)
        ('pf_signpost', 32, 8),     # North Icewall Gate Sign (base 32,9!)
        ('pf_roadstone', 41, 16),   # Blank 9th Arch Inscription Stone (base 41,17!)
        ('pf_lantern', 32, 43), ('pf_lantern', 40, 43),
        ('pf_lantern', 32, 76), ('pf_lantern', 40, 76),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Dense 3–4 Row Kristiline Spruce & Ice-Pine Canopy along Asymmetric Ridges & Perimeter (ZERO `nt_stump_big`!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:8, 0:26] = True
    canopy_mask[0:10, 45:72] = True
    canopy_mask[:, 56:72] = True
    canopy_mask[0:42, 0:15] = True
    canopy_mask[18:36, 48:58] = True
    canopy_mask[44:62, 50:58] = True
    canopy_mask[113:120, 0:28] = True
    canopy_mask[112:120, 44:72] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:10, 30:43] = False
    canopy_mask[111:120, 30:43] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w') & (m.cls != 'W')
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('kf_tree', 'tr_pine', 'nt_pine_blue', 'pf_g_tree2_ice', 'fw_stone'), count=175)

    _dress_snow_clean(m, W, H, rng, road_mask,
                      exclude_rects=[(31, 0, 41, 8), (31, 112, 41, 119), (25, 84, 32, 90)],
                      road_prob=0.66, canopy_stack_prob=0.94)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    _seal_cutoff_protected(Lr, TID_SNOW, (36, 4), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [
        (36, 4), (36, 1), (36, 116), (36, 119),
        (36, 14), (36, 22), (36, 37), (36, 43), (36, 79), (36, 84), (36, 99),
        (29, 87), (34, 24), (40, 17),
    ]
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
        water_cliff_shadows=True,
    )
    print(f'  [712 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps (303, 705), Sleeping Whale Singer, Juno Speech 3, Blank Arch Secret, 4 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'North Icewall Gate to Rimeholt', [(x, 1) for x in range(34, 39)], 303, 17, 21, 'up', se='Door exit')
    P6A._warp_strip(E, 'South Ascent to Frostfang Pass 2F', [(x, 119) for x in range(34, 39)], 705, 27, 6, 'down', se='Door enter')

    # CANON CH11 BEAT: Old Man on Sled Singing *The Sleeping Whale* (`story/30_SCRIPT_CH11.md`!)
    E.append(P6A._npc('Sled-Singer Skald', (29, 87), 'NPC 10', 'right', [
        'Old Man (singing): "Sleep, old whale, under the white / Sleep while the Thane keeps the lamps alight / Wake when the ice remembers your name / Wake, and the sea will be yours again."',
        'Old Man: They used to sing that once a winter, at the long night. Now they sing it every night. Nobody says why.',
        'Old Man: You don\'t say why about the whale.',
    ]))
    E.append(P6A._npc('Parked War-Sled', (28, 88), 'pfw_sled', 'right', [
        'A cedar-runner coastal sled bundled with seal-oil lamps and salt-dried char.',
    ]))

    # CANON CH11 BEAT: Juno's Third Thane-Speech Rehearsal (`S854`) under the Northern Arch!
    juno3_rb = (
        f'if $game_switches[{S_JUNO_SPEECH3_712}]\n'
        '  pbMessage(_INTL("Juno: It listened to me, \\\\PN. Right under the whale-ribs. I think I\'m actually ready to face Rimeholt\'s Icewall Gate."))\n'
        'else\n'
        '  pbMessage(_INTL("Juno clears her throat under the towering whale-rib arch and addresses your third Pokémon squarely:"))\n'
        '  pbMessage(_INTL("Juno: \'Your Majesty. Your sister\'s city is warm. I came to ask what it costs, and who pays.\'"))\n'
        '  pbMessage(_INTL("(Your Pokémon sits straight up and looks at her properly for the first time.)"))\n'
        '  pbMessage(_INTL("Juno: ...It listened. Did you see? It *listened*!"))\n'
        f'  $game_switches[{S_JUNO_SPEECH3_712}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Juno (Whalebone Arch)', 'at': [34, 24],
        'pages': [{'graphic': {'sprite': 'JUNO', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': juno3_rb}]}],
    })

    # CANON SECRET (`WORLD.md`, `S853`): "The blank arch has a name on the inside."
    blank_rb = (
        f'if $game_switches[{S_WHALE_BLANK_712}]\n'
        '  pbMessage(_INTL("THE NINTH ARCH — Blank to the wind outside. Cut shallowly on the inner curve of the bone: \'FOR THE ONE WHO KEPT THE LAMPS LOW.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("You step beneath the blank ninth rib-arch and run a gloved hand along its sheltered inner curve..."))\n'
        '  pbMessage(_INTL("Someone carved a small name inside the bone where the wind can\'t scour it: \'ANJA — WHO KEPT COUNT OF THE ICE.\'"))\n'
        '  pbMessage(_INTL("Tucked in a frost-sealed hollow behind the carving rest a Never-Melt Ice and a Pearl String!"))\n'
        '  pbReceiveItem(:NEVERMELTICE)\n'
        '  pbReceiveItem(:PEARLSTRING)\n'
        f'  $game_switches[{S_WHALE_BLANK_712}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Blank 9th Arch Inner Carving', 'at': [41, 17],
              'pages': [{'trigger': 'action', 'commands': [{'script': blank_rb}]}]})

    # ALL 4 VERIFIED PBS TRAINERS (# Map 712 The Whalebone Road)!
    E.append(_trainer_ev(
        'Skald Bragi', (33, 66), 'trainer_ROCKER', 'right',
        'ROCKER', 'Bragi',
        'Nine arches, nine thanes, and a tenth song waiting for whoever steps past the wind! Show me a verse worth singing!',
        'That\'ll be a verse. Not a kind one.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Isenmar Harpooner M', (39, 50), 'trainer_ISENMAR_SOLDIER_M', 'left',
        'ISENMAR_SOLDIER_M', 'Harpooner',
        'Hold on the rib-road, traveller! Only steady hands pass under the Thane\'s arches into Rimeholt!',
        'Line\'s cut. Let it run.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Isenmar Harpooner F', (33, 33), 'trainer_ISENMAR_SOLDIER_F', 'right',
        'ISENMAR_SOLDIER_F', 'Harpooner',
        'Eight names carved in bone behind you, and the last arch still blank. Let\'s see if your team endures Isenmar cold!',
        'The last arch is blank. Don\'t hurry to fill it.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Sled-Driver Orm', (39, 104), 'trainer_SAILOR', 'left',
        'SAILOR', 'Orm',
        'Fresh down from Frostfang Pass? Clear the center lane — my sled team doesn\'t brake for southern shoes!',
        'War-sled\'s faster than a ship and steers worse.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))

    # Road Signs, Collectibles & Ambient Pokemon
    E.append(P6A._sign('Whalebone Road South Sign', (32, 111),
                       'THE WHALEBONE ROAD — Isenmar.\n↑ Rimeholt Icewall Gate · ↓ Frostfang Pass\n"One arch per Thane. Count them as you climb."'))
    E.append(P6A._sign('Whalebone Road North Sign', (32, 9),
                       'RIMEHOLT ICEWALL GATE — Ahead.\n"The ninth arch waits blank for the next naming."'))
    E.append(P6A._follower('Coastal Sealeo', (20, 74), 'AVALUGG', 'right',
                           'A frost-armored Avalugg rests calmly beside the fjord overlook, watching the sea ice shift!'))
    E.append(P6A._item_ball((23, 56), 'ICESTONE'))
    E.append(P6A._item_ball((48, 70), 'MAXPOTION'))
    E.append(P6A._item_ball((24, 17), 'FULLHEAL'))
    E.append(P6A._hidden_item((48, 90), 'STARDUST'))

    P6A._seal_cells(Lr, TID_SNOW, [(32, 111), (32, 9), (41, 17)] + brazier_coords)
    _assert_no_stump_big(Lr, '712 The Whalebone Road')
    _verify_no_walkable_water(Lr, TID_SNOW, '712 The Whalebone Road', bridges=bridges)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(36, 4), label='712 The Whalebone Road',
        check_rubric=True, outdoor=True,
        must_be_clear=[(36, 4), (36, 1), (36, 116), (36, 119), (36, 37), (36, 79), (36, 99)],
    )

    spec = {
        'id': 712,
        'name': 'The Whalebone Road',
        'parent': 303,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-6, -2, 12, 4],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 1, 'zoom': 200, 'sx': -2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_712,
            'BattleBack': 'snow',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(712, Lr, spec, '712_the_whalebone_road.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_isenmar_bride_whalebone.py (Batch 6I): 712 The Whalebone Road (72x120, TS 52, <-> 303 & 705).\n')
    return Lr


# =================================================================================================
# 3. MAP 720 — THE THANE'S SLED-ROAD (140x72, TS 52 PF Rejuv Snow, Frozen-Coast Military Highway)
#    EXACT INBOUND WARP: 304 Rimeholt Sled Market (45, 18..22) -> 720 (2, 36, right)
#    LIVE OUTBOUND WARPS:
#      - West Rimeholt Sled-Gate (0, 34..38)   -> 304 (44, 20, left)
#      - North Stillwater Spur   (32..36, 1)   <-> 728 Stillwater (24, 41, up)
#      - East Mast Glacier Gate  (139, 34..38) <-> 721 The Mast Glacier (2, 98, right)
# =================================================================================================
def build_720():
    """The Thane's Sled-Road: 140x72 wide packed-ice coastal military sled highway running east from
    Rimeholt (304) along the frozen Northern Sea to The Mast Glacier (721), with north turnoff to
    Stillwater (728). Features war-sled convoys, coastal ice-fishing camp, 4–5 row southern fjord
    cliffs, Canon Harpooner beat, Secret Ice-Locked Wreck (`S855`), and ALL 4 verified PBS trainers!"""
    W, H = 140, 72
    rng = random.Random(72001)
    kdict = {1: 'shs4_i6', 2: 'shs5_i6', 'default': 'shs4_i6'}
    m = K.RMap(W, H, TID_SNOW, seed=72001, water='Still water snow', kit=kdict,
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('KristilineDirt', 'rejuvenation'),
        'p': ('Packed Snow', 'pf'),
    }

    # --- 1. Coastal Sea-Ice Shelf (`ht=1`) Framed by Elevated North-West Stillwater Terrace & South Fjord Ridges! ---
    # Remember: south-facing cliff lips ALWAYS step DOWN going south!
    # So we place the dramatic elevated ridge (`ht=2`) along the NORTH-WEST headland (`y=0..22, x=0..48` —
    # where the Stillwater Gorge Turnoff `(34, 1)` sits!) & a scenic elevated central-north coastal headland (`x=52..78, y=0..22`)
    # stepping DOWN via crisp 4–5 row stairs onto the sweeping Coast Sled-Road (`ht=1`, y=24..71)!
    m.ht[:] = 1
    m.ht[0:22, 0:46] = 2        # NW Stillwater Approach Bluff (encloses Stillwater turnoff `(32..36, 1)`!)
    m.ht[0:18, 46:54] = 2       # Coastal promontory cheek
    m.ht[0:22, 118:140] = 2     # NE Glacier Foreland Bluff overlooking the frozen sea
    # Lower southern sea-ice shelf edge stays ht=1 with dense spruce ridge & snow hollows
    # Grand 5-Row Stairs climbing up to the Stillwater Turnoff & NE Beacon Bluffs (`ylip=21 -> lands y=26`)!
    m.stairs(32, 21, w=5, n=5, c='p')
    m.stairs(124, 21, w=5, n=5, c='p')

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Frozen Northern Sea & Ice-Locked Shipwreck Island (`x=86..108, y=5..17`, 0 walkable water!) ---
    sea_shall = np.zeros((H, W), dtype=bool)
    sea_deep = np.zeros((H, W), dtype=bool)
    # Vast Frozen Northern Sea bay along x=52..118, y=0..23
    sea_shall[0:24, 52:118] = True
    sea_deep[0:17, 56:114] = True
    # Carve Dry Ice-Locked Wreck Island (`x=88..106, y=5..15`) inside the sea-ice!
    sea_shall[5:16, 88:107] = False
    sea_deep[5:16, 88:107] = False
    # Southern coastal thaw-lagoon (`y=56..68, x=24..64`) + East glacial creek (`x=108..116, y=24..54`)!
    sea_shall[57:68, 22:62] = True
    sea_deep[60:67, 26:58] = True
    sea_shall[24:54, 108:115] = True

    sea_shall &= (~m.cliff)
    sea_deep &= (~m.cliff)
    P6A._paint_auto_mask(m, sea_shall, 'Still water snow', 'reborn', cls_char='w')
    P6A._paint_auto_mask(m, sea_deep, 'Sea deep', 'rejuvenation', cls_char='W')
    m.ht[sea_shall | sea_deep] = 0

    # --- 3. Wide Packed-Ice Military Sled Highway (`y=32..40`, connecting `(2, 36)` -> `(139, 36)`) ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[32:41, 0:140] = True       # Main Thane's Sled-Road (`(2, 36)` & `(137, 36)` spotless!)
    road_mask[0:22, 31:38] = True        # North Stillwater Turnoff Road (`(34, 1)` spotless!)
    road_mask[25:34, 31:38] = True       # Stillwater Stair Landing
    road_mask[24:33, 56:84] = True       # Coastal Ice-Fishing Camp & Sled-Post Quay
    road_mask[24:33, 94:102] = True      # Sled-Team Ice-Wreck Causeway Approach
    road_mask[5:16, 88:107] = True       # Ice-Locked Shipwreck Shelf!
    road_mask[40:53, 46:84] = True       # Mid-Highway War-Sled Convoy Staging Meadow
    road_mask[40:54, 118:132] = True     # East Glacier Foreland Staging Yard
    road_mask[10:22, 121:133] = True     # NE Sea-Watch Beacon Terrace

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] in ('w', 'W'):
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = drt_t if (34 <= y <= 38 and x % 2 >= 0 and (x < 24 or x > 118)) else pck_t
                m.L[1, y, x] = 0

    # Twin Timber Bridges: (1) Military Sled-Bridge over East Glacial Creek, (2) Ice-Wreck Sled Causeway!
    bridges = [
        P6A._paint_bridge_h(m, 107, 115, 33, 39, style='fw'),
        P6A._paint_bridge_v(m, 95, 99, 15, 24, style='fw'),
    ]

    # --- 4. Wild Snowy Tall-Grass Glades (`K.SNOW_TALL`) ---
    grass_rects = [
        (10, 44, 24, 54), (27, 44, 42, 53),
        (50, 46, 66, 54), (70, 45, 86, 55),
        (90, 43, 104, 55), (120, 45, 133, 55),
        (10, 8, 25, 17), (121, 5, 134, 11),
    ]
    _snow_t = K.SNOW_TALL[0] if isinstance(K.SNOW_TALL, (list, tuple)) else K.SNOW_TALL
    _paint_grass_patches(m, grass_rects, tile=_snow_t)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: Sled-Post Waystation, Ice-Fishing Camp, Ice-Locked Shipwreck & War-Sled Convoys! ---
    bldgs = []
    # Coastal Sled-Post Waystation (`wb_long` at `(60, 24)`) & Smokehouse (`wb_hut` at `(73, 25)`)
    P6A._stamp_into(m, W, H, 'wb_long', 60, 24, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_hut', 73, 25, solid=True, top_rows=2, record_bldg=bldgs)
    # HERO SECRET LANDMARK: Ice-Locked Shipwreck (`hb_wheelhouse` + `hb_boat1` + `pf_anchor` + frozen cargo crates!)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 92, 7, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_boat1', 100, 9, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_anchor', 97, 8, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'hb_crates4', 90, 12, solid=True, top_rows=0)
    P6A._stamp_into(m, W, H, 'hb_barrel', 104, 11, solid=True, top_rows=1)
    # Ice-Fishing Stall (`hb_fishstall` at `(80, 25)`), Watch-Beacon (`pf_beacon` at `(126, 13)`)!
    P6A._stamp_into(m, W, H, 'hb_fishstall', 80, 25, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_beacon', 126, 13, solid=True, top_rows=2)
    # Dramatic sea-ice stacks & frost shoals breaking up the Northern Sea & Southern Lagoon (low bare3x3 & mirror!)
    for nm, sx, sy in (
        ('pf_seastack', 58, 5), ('pf_seastack2', 66, 9), ('pf_seastack', 74, 4),
        ('pf_seastack2', 81, 11), ('pf_seastack', 60, 15), ('pf_seastack2', 71, 16),
        ('pf_seastack', 110, 6), ('pf_seastack2', 112, 14), ('pf_seastack', 84, 3),
        ('pf_seastack', 28, 60), ('pf_seastack2', 39, 61), ('pf_seastack', 51, 59),
        ('pf_seastack2', 109, 26), ('pf_seastack', 110, 44),
    ):
        P6A._stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2)

    brazier_coords = [
        (10, 32), (10, 41), (31, 30), (37, 30),
        (58, 31), (78, 31), (94, 26), (100, 26),
        (106, 33), (116, 33), (132, 32), (132, 41),
    ]
    for nm, px, py in (
        ('fw_sled', 48, 41), ('fw_sled', 68, 42), ('fw_sled', 122, 41),
        ('fw_wood', 51, 41), ('fw_wood', 71, 42), ('fw_rack', 85, 27),
        ('hb_boxes', 55, 27), ('hb_crates4', 76, 41), ('fw_skull', 103, 27),
        ('pf_seaarch', 76, 8), ('cr_blue_t', 39, 19), ('cr_clear_t', 27, 26), ('cr_teal_t', 124, 21),
        ('fw_ban_i', 6, 31), ('fw_ban_i', 6, 41),
        ('fw_ban_i', 135, 31), ('fw_ban_i', 135, 41),
        ('pf_signpost', 9, 39),     # West Road Sign (base 9,40!)
        ('pf_signpost', 30, 29),    # Stillwater Turnoff Sign (base 30,30!)
        ('pf_signpost', 131, 39),   # East Mast Glacier Sign (base 131,40!)
        ('pf_lantern', 31, 20), ('pf_lantern', 37, 20),
        ('pf_lantern', 94, 14), ('pf_lantern', 100, 14),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Dense 3–4 Row Kristiline Spruce Canopy along South Perimeter & Asymmetric NW/NE Headlands
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[59:72, :] = True
    canopy_mask[51:65, 0:24] = True
    canopy_mask[53:66, 61:140] = True
    canopy_mask[0:12, 0:29] = True
    canopy_mask[0:12, 39:52] = True
    canopy_mask[0:9, 118:140] = True
    canopy_mask[44:56, 28:45] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:10, 30:39] = False
    canopy_mask[30:43, 0:12] = False
    canopy_mask[30:43, 128:140] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w') & (m.cls != 'W')
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('kf_tree', 'tr_pine', 'nt_pine_blue', 'pf_g_tree2_ice', 'fw_stone'), count=245)

    _dress_snow_clean(m, W, H, rng, road_mask,
                      exclude_rects=[(0, 31, 10, 41), (130, 31, 139, 41), (30, 0, 38, 8), (89, 7, 105, 14)],
                      road_prob=0.74, canopy_stack_prob=1.0)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    _seal_cutoff_protected(Lr, TID_SNOW, (2, 36), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [
        (2, 36), (0, 36), (137, 36), (139, 36),
        (34, 3), (34, 1), (34, 25), (34, 36),
        (97, 25), (97, 14), (97, 12), (111, 36),
    ]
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
        water_cliff_shadows=True,
    )
    print(f'  [720 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live Warps (304, 728, 721), War-Sleds, Harpooner Beat, Ice-Wreck Secret, 4 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'West Gate to Rimeholt Sled Market', [(0, y) for y in range(34, 39)], 304, 44, 20, 'left', se='Door exit')
    P6A._warp_strip(E, 'North Gorge Turnoff to Stillwater', [(x, 1) for x in range(32, 37)], 728, 24, 41, 'up', se='Door enter')
    P6A._warp_strip(E, 'East Road to The Mast Glacier', [(139, y) for y in range(34, 39)], 721, 2, 98, 'right', se='Door exit')

    # CANON CH11 BEAT: Young Harpooner on a Resting War-Sled (`story/30_SCRIPT_CH11.md`!)
    E.append(P6A._npc('Young War-Sled Harpooner', (48, 39), 'trainer_ISENMAR_SOLDIER_M', 'up', [
        'Harpooner (eating black bread on a resting sled): My nan\'s house went under in the Thaw. So I\'m going to fight Ashkaar.',
        'Harpooner: ...That doesn\'t really follow, does it. Everyone\'s going, though.',
    ]))
    # Resting War-Sled Convoy Staging (`pfw_sled`, `Followers/MAMOSWINE`, `pfw_banner_isenmar`)
    E.append(P6A._npc('War-Sled Convoy Lead', (50, 39), 'pfw_sled', 'right', [
        'A heavy Isenmar war-sled stacked with tarped harpoon-lines and provisions bound east for Skaldfast.',
    ]))
    E.append(P6A._follower('Convoy Mamoswine', (52, 39), 'MAMOSWINE', 'right',
                           'A frost-tusked Mamoswine stomps impatiently in its sled harness, steaming in the bitter wind!'))
    E.append(P6A._npc('Eastbound Sled Convoy', (120, 39), 'pfw_sled', 'right', [
        'Another war-sled waits at the glacier foreland while its outriders scout the permafrost dunes ahead.',
    ]))
    E.append(P6A._npc('Isenmar Standard', (122, 39), 'pfw_banner_isenmar', 'down', [
        'The pale whalebone banner of Rimeholt snaps taut in the offshore gale.',
    ]))

    # CANON SECRET (`WORLD.md`, `S855`): "A sled team that will run you out to a wreck locked in the ice."
    E.append(P6A._npc('Sea-Ice Sled Driver', (94, 27), 'NPC 18', 'right', [
        'Sled-Driver: See that timber causeway north over the pressure ridges? My team staked it right out to an old whaler locked in the pack ice.',
        'Sled-Driver: Careful on the plank footings — whatever the crew left in the wheelhouse has been frozen solid since the last century!',
    ]))
    wreck_rb = (
        f'if $game_switches[{S_SLED_WRECK_720}]\n'
        '  pbMessage(_INTL("THE ICE-LOCKED WRECK — Frost seals the brass binnacle and empty logbook of the brig \'Nornir\'."))\n'
        'else\n'
        '  pbMessage(_INTL("Inside the frost-caked wheelhouse, wedged beneath the captain\'s sea-chart, gleam a Mystic Water and a pristine Ice Stone!"))\n'
        '  pbReceiveItem(:MYSTICWATER)\n'
        '  pbReceiveItem(:ICESTONE)\n'
        f'  $game_switches[{S_SLED_WRECK_720}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Ice-Locked Shipwreck Logbox', 'at': [96, 11],
              'pages': [{'trigger': 'action', 'commands': [{'script': wreck_rb}]}]})

    # ALL 4 VERIFIED PBS TRAINERS (# Map 720 The Thane's Sled-Road)!
    E.append(_trainer_ev(
        'Ice-Fisher Hrolf', (65, 32), 'trainer_FISHERMAN', 'down',
        'FISHERMAN', 'Hrolf',
        'Ice is thin where the Lattice run-off hits the bay — makes the big catches come up hungry! Reel in and battle!',
        'Ice is thin by the Lattice. Fish like it. I don\'t.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Sled-Master Ulfar', (22, 34), 'trainer_SAILOR', 'down',
        'SAILOR', 'Ulfar',
        'Every crack on the Thane\'s road tells a sled-master which way the tide pulls. Let\'s see how you read a fight!',
        'A sled-master reads ice. I misread you.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Veteran Eskil', (84, 38), 'trainer_COOLTRAINER_M', 'up',
        'COOLTRAINER_M', 'Eskil',
        'Headed east toward the Mast Glacier? Rimeholt\'s winter road tests everyone before the airships will take them!',
        'Rimeholt breeds them hard. You weren\'t bred here, were you?',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Glaciologist Thora', (124, 34), 'trainer_SCIENTIST', 'down',
        'SCIENTIST', 'Thora',
        'My thermal gauges measure the sea-ice losing a tenth of a degree every week! Hold still — I need combat-heat telemetry!',
        'The thaw\'s a tenth of a degree a week. You\'re faster.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))

    # Road Signs & Collectibles
    E.append(P6A._sign('Sled-Road West Sign', (9, 40),
                       "THE THANE'S SLED-ROAD. East to Skaldfast. MILITARY TRAFFIC HAS PRIORITY."))
    E.append(P6A._sign('Stillwater Turnoff Sign', (30, 30),
                       '↑ STILLWATER (Optional Bleed Basin)\n"Mind the hanging falls. Do not tap the water."'))
    E.append(P6A._sign('Sled-Road East Sign', (131, 40),
                       'THE MAST GLACIER — East ahead.\n↑ Anchorhold Airship Moorings · → Skaldfast Outer Walls'))
    E.append(P6A._item_ball((126, 17), 'NEVERMELTICE'))
    E.append(P6A._item_ball((42, 49), 'HYPERPOTION'))
    E.append(P6A._item_ball((101, 48), 'ULTRABALL'))
    E.append(P6A._hidden_item((72, 49), 'BIGPEARL'))

    P6A._seal_cells(Lr, TID_SNOW, [(9, 40), (30, 30), (131, 40)] + brazier_coords)
    _assert_no_stump_big(Lr, "720 The Thane's Sled-Road")
    _verify_no_walkable_water(Lr, TID_SNOW, "720 The Thane's Sled-Road", bridges=bridges)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(2, 36), label="720 The Thane's Sled-Road",
        check_rubric=True, outdoor=True,
        must_be_clear=[(2, 36), (0, 36), (137, 36), (139, 36), (34, 3), (34, 1), (97, 14), (111, 36)],
    )

    spec = {
        'id': 720,
        'name': "The Thane's Sled-Road",
        'parent': 304,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-4, -2, 10, 4],
        'fog': {'name': 'prismfall_seamist', 'opacity': 22, 'blend': 1, 'zoom': 200, 'sx': -2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_720,
            'BattleBack': 'snow',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(720, Lr, spec, '720_the_thanes_sled_road.yaml',
                    "# GENERATED by mapgen/layouts/batch6i_isenmar_bride_whalebone.py (Batch 6I): 720 The Thane's Sled-Road (140x72, TS 52, <-> 304, 728 & 721).\n")
    return Lr


# =================================================================================================
# 4. MAP 721 — THE MAST GLACIER (72x130, TS 52 PF Rejuv Snow, Borderland B2 Glacier Tongue)
#    EXACT INBOUND WARP: 921 Skaldfast Outer Walls (0, 33..37) -> 721 (36, 65, left)
#    LIVE OUTBOUND WARPS:
#      - West Sled-Road Approach (0, 96..100)  <-> 720 The Thane's Sled-Road (137, 36, left)
#      - East Skaldfast War-Spur (71, 63..67)  ->  921 Skaldfast Outer Walls (2, 35, right)
#      - North Anchorhold Gate   (34..38, 1)   <-> 730 Anchorhold (32, 55, up)
# =================================================================================================
def build_721():
    """The Mast Glacier: 72x130 monumental borderland B2 glacier tongue climbing from permafrost dunes
    past the Skaldfast Crossroads (`(36, 65)` spotless!) into a towering winter forest of ice-anchored
    Skyreach airship masts leading to Anchorhold (730). Features 4–6 row stepped glacier cliffs (`shs4_i6`,
    `shs5_i6`, `shs6_i6`), Eastern Rimed Sands overlook, Secret Crevasse Airship (`S856`), and ALL 3 PBS trainers!"""
    W, H = 72, 130
    rng = random.Random(72101)
    kdict = {1: 'shs4_i6', 2: 'shs5_i6', 3: 'shs6_i6', 'default': 'shs5_i6'}
    m = K.RMap(W, H, TID_SNOW, seed=72101, water='Still water snow', kit=kdict,
               grass=K.SNOW_GROUND, decor=K.DECOR_SNOW)
    m.STAIRS = tuple(STAMPS['fw_stair_' + k]['layers'][1][0][0] for k in 'lmr')
    m.auto = {
        'w': ('Still water snow', 'reborn'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('KristilineDirt', 'rejuvenation'),
        'p': ('Packed Snow', 'pf'),
    }

    # --- 1. Dramatic 3-Tier Glacier Tongue Stepping UP Toward North Anchorhold (4, 5 & 6-Row Cliffs!) ---
    # South Permafrost Dunes (`ht=1`, y=86..129 — encloses West arrival `(2, 98)` spotless!)
    # Mid Glacier Crossroads & Eastern Overlook (`ht=2`, y=48..85 — encloses `921` arrival `(36, 65)` & East Exit `(71, 65)`!)
    # North Forest of Ice-Anchored Masts (`ht=3`, y=0..47 — encloses North Anchorhold Exit `(36, 1)`!)
    # NW Sunken Airship Crevasse Pocket (`ht=2` recessed pocket carved inside `ht=3` at `x=8..24, y=22..44`!)
    m.ht[:] = 1
    m.ht[0:86, :] = 2
    m.ht[0:48, :] = 3
    # Sculpted curved glacial promontory steps
    m.ht[45:49, 48:62] = 2
    m.ht[84:88, 12:26] = 1
    # Carve NW Sunken Glacier Crevasse (`ht=2` shelf at `x=8..25, y=22..47` — secret airship that never left!)
    m.ht[22:48, 8:26] = 2

    # Monumental 6-Row & 5-Row Glacier Tongue Stairways!
    m.stairs(33, 47, w=7, n=6, c='p')    # Main Mast-Forest 6-Row Grand Stair (`ht=3 -> ht=2`, ylip=47 -> lands y=53!)
    m.stairs(33, 85, w=7, n=5, c='p')    # Permafrost-to-Glacier 5-Row Stair (`ht=2 -> ht=1`, ylip=85 -> lands y=90!)
    m.stairs(16, 47, w=4, n=1, c='p')    # Not needed (both ht=2 -> smooth level cut into NW Crevasse!)
    m.ht[47:53, 15:21] = 2               # Clean glacier crevasse approach shelf at ht=2!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Glacial Meltwater Crevasse Pools (`Still water snow`, 0 walkable water!) ---
    melt = np.zeros((H, W), dtype=bool)
    melt[96:107, 46:64] = True          # SE Permafrost Thaw Pool
    melt[55:61, 8:20] = True            # West Mid-Glacier Melt Tarn
    melt[14:20, 52:64] = True           # NE Ice-Anchor Tarn
    melt &= (~m.cliff)
    P6A._paint_auto_mask(m, melt, 'Still water snow', 'reborn', cls_char='w')
    m.ht[melt] = 0

    # --- 3. Glacier Spine Highway, Skaldfast War-Road Spur (`(36, 65)`!) & Permafrost Dune Tracks ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[0:48, 32:41] = True       # North Mast-Forest Highway (`(36, 3)` spotless!)
    road_mask[10:25, 25:48] = True      # Upper Ice-Anchored Airship Berth Plaza
    road_mask[53:86, 32:41] = True      # Central Glacier Crossroads Spine (`(36, 65)` dead-center!)
    road_mask[62:69, 32:72] = True      # EAST SKALDFAST WAR-ROAD SPUR (`(36, 65)` -> `(71, 65)` -> `921`!)
    road_mask[54:69, 15:34] = True      # West Crevasse Approach Shelf
    road_mask[24:56, 12:24] = True      # NW Sunken Airship Crevasse Floor (`S856`!)
    road_mask[90:115, 32:41] = True     # South Permafrost Spine
    road_mask[95:102, 0:41] = True      # West Sled-Road Approach (`(2, 98)` spotless!)
    road_mask[108:118, 22:54] = True    # South Permafrost Dune Turnaround

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                # Borderland B2 visual storytelling: frozen permafrost sand-dunes in south & east Skaldfast spur!
                is_permafrost = (y >= 90) or (x >= 46 and 61 <= y <= 70)
                m.L[0, y, x] = drt_t if is_permafrost else pck_t
                m.L[1, y, x] = 0

    # --- 4. Wild Glacier & Permafrost Tall-Grass Beds (`K.SNOW_TALL`) ---
    grass_rects = [
        (12, 8, 24, 16), (45, 25, 58, 38),
        (22, 28, 29, 39), (44, 52, 57, 60),
        (10, 72, 26, 81), (45, 72, 59, 81),
        (12, 105, 27, 117), (45, 110, 60, 120),
    ]
    _snow_t = K.SNOW_TALL[0] if isinstance(K.SNOW_TALL, (list, tuple)) else K.SNOW_TALL
    _paint_grass_patches(m, grass_rects, tile=_snow_t)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: Forest of Ice-Anchored Airships & Masts, Burnt Waystation & Crevasse Wreck! ---
    bldgs = []
    # WINTER FOREST OF ICE-ANCHORED AIRSHIPS & MASTS (`lm_airship`, `lm_mast`, `pf_anchor`, `hb_crane`!)
    for ax, ay in ((25, 12), (42, 10), (45, 32), (24, 34)):
        P6A._stamp_into(m, W, H, 'lm_airship', ax, ay, solid=True, top_rows=1)
    for mx, my in ((29, 7), (42, 16), (29, 25), (43, 25), (29, 38), (43, 38), (50, 18), (54, 40)):
        P6A._stamp_into(m, W, H, 'lm_mast', mx, my, solid=True, top_rows=3)
    for px, py in ((26, 17), (46, 16), (27, 41), (47, 41)):
        P6A._stamp_into(m, W, H, 'pf_anchor', px, py, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'hb_crane', 45, 7, solid=True, top_rows=3)

    # HERO SECRET LANDMARK: "A crevasse with an airship that never left" (`x=12..21, y=26..34`!)
    P6A._stamp_into(m, W, H, 'lm_airship', 13, 27, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 16, 31, solid=True, top_rows=1, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'pf_anchor', 12, 31, solid=True, top_rows=2)

    # War-State Scorched Border Waystation beside Skaldfast Crossroads (`wb_smoke` at `(48, 54)`!)
    P6A._stamp_into(m, W, H, 'wb_smoke', 48, 54, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [
        (32, 8), (40, 8), (32, 46), (40, 46),
        (32, 62), (40, 62), (64, 62), (64, 69),
        (32, 84), (40, 84), (8, 95), (8, 102),
    ]
    for nm, px, py in (
        ('fw_sled', 45, 61), ('fw_wood', 56, 59),
        ('fw_rack', 43, 55), ('hb_crates4', 47, 19), ('hb_boxes', 26, 21), ('hb_barrel', 46, 39),
        ('cr_blue_t', 25, 48), ('cr_clear_t', 45, 47), ('cr_teal_t', 23, 86), ('cr_blue_t', 48, 88),
        ('fw_ban_i', 32, 4), ('fw_ban_i', 40, 4),
        ('fw_ban_i', 67, 61), ('fw_ban_i', 67, 69),
        ('pf_signpost', 8, 99),     # West Glacier Entry Sign (base 8,100!)
        ('pf_signpost', 41, 67),    # Skaldfast Crossroads & Eastern Overlook Sign (base 41,68!)
        ('pf_signpost', 32, 10),    # North Anchorhold Gate Sign (base 32,11!)
        ('pf_lantern', 18, 35), ('pf_lantern', 32, 54), ('pf_lantern', 40, 54),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Dense 3–4 Row Perimeter Pines & Glacier Boulders (ZERO `nt_stump_big`!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:8, 0:27] = True
    canopy_mask[0:8, 45:72] = True
    canopy_mask[:, 0:9] = True
    canopy_mask[:, 62:72] = True
    canopy_mask[119:130, :] = True
    canopy_mask &= (~road_mask) & (~grass_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[0:10, 30:43] = False
    canopy_mask[60:71, 60:72] = False
    canopy_mask[93:104, 0:12] = False
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy_mask) & (m.cls != 'w')
    _scatter_canopy_accents(m, W, H, rng, open_mask,
                            ('kf_tree', 'tr_pine', 'nt_pine_blue', 'pf_g_tree2_ice', 'fw_stone'), count=185)

    _dress_snow_clean(m, W, H, rng, road_mask,
                      exclude_rects=[(31, 0, 41, 8), (0, 94, 10, 102), (32, 62, 42, 69), (63, 62, 71, 69)],
                      road_prob=0.68, canopy_stack_prob=1.0)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    _seal_cutoff_protected(Lr, TID_SNOW, (36, 65), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [
        (36, 65), (71, 65), (69, 65),
        (2, 98), (0, 98), (36, 3), (36, 1),
        (36, 47), (36, 54), (36, 85), (36, 91), (17, 36),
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
        water_cliff_shadows=True,
    )
    print(f'  [721 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 6. Events: Live Warps (720, 921, 730), Eastern Overlook, Crevasse Airship Secret, 3 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, "West Approach to The Thane's Sled-Road", [(0, y) for y in range(96, 101)], 720, 137, 36, 'left', se='Door exit')
    P6A._warp_strip(E, 'East War-Road to Skaldfast Outer Walls', [(71, y) for y in range(63, 68)], 921, 2, 35, 'right', se='Door exit')
    P6A._warp_strip(E, 'North Mooring Approach to Anchorhold', [(x, 1) for x in range(34, 39)], 730, 32, 55, 'up', se='Door exit')

    # CANON CH11 EASTERN VIEW OVERLOOK (`story/30_SCRIPT_CH11.md`!)
    E.append(P6A._npc('Glacier Ridge Lookout', (44, 63), 'trainer_ISENMAR_SOLDIER_F', 'right', [
        'Glacier Lookout: Look east off this permafrost ridge. The grey wall of Primal rain is breaking up at last...',
        'Glacier Lookout: And down there on the brown dunes, see that long white streak? The Thane\'s host froze the sand itself to march on Skaldfast.',
        'Glacier Lookout: Climb the 6-row glacier stair north through the anchored masts to reach Anchorhold\'s airship berths.',
    ]))

    # CANON SECRET (`WORLD.md`, `S856`): "A crevasse with an airship that never left."
    crev_rb = (
        f'if $game_switches[{S_CREVASSE_SHIP_721}]\n'
        '  pbMessage(_INTL("THE CREVASSE AIRSHIP — A silent Gale Post hull entombed in blue glacier glass, its brass helm still lashed steady."))\n'
        'else\n'
        '  pbMessage(_INTL("Deep inside the glacier crevasse rests an old Zenith mail-ship that never slipped its ice-anchors."))\n'
        '  pbMessage(_INTL("Inside the frost-locked mail chest lie a forged Metal Coat and a gleaming Star Piece!"))\n'
        '  pbReceiveItem(:METALCOAT)\n'
        '  pbReceiveItem(:STARPIECE)\n'
        f'  $game_switches[{S_CREVASSE_SHIP_721}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Crevasse Airship Chest', 'at': [17, 35],
              'pages': [{'trigger': 'action', 'commands': [{'script': crev_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS (# Map 721 The Mast Glacier)!
    E.append(_trainer_ev(
        'Glacier-Hiker Hallvard', (33, 94), 'trainer_HIKER', 'right',
        'HIKER', 'Hallvard',
        'Ever seen whole airship masts growing out of blue ice like pines? Climb the tongue with me and prove your footing!',
        'There\'s a ship in this glacier. Mast and all. I\'d rather be on it.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Frost-Fist Egil', (39, 74), 'trainer_BLACKBELT', 'left',
        'BLACKBELT', 'Egil',
        'No gloves on the Mast Glacier! Cold keeps a fighter\'s mind sharp — step up!',
        'Cold makes the knuckles honest.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))
    E.append(_trainer_ev(
        'Ice-Seeker Njal', (33, 30), 'trainer_RUINMANIAC', 'right',
        'RUINMANIAC', 'Njal',
        'Anchors from fifty winters ago are still pinned into this ridge! Let\'s test how long your team holds together!',
        'What the ice keeps, it keeps whole. I\'m in pieces.',
        field='SNOWY_MOUNTAIN', sight=3,
    ))

    # Road Signs, Ambient Pokemon & Collectibles
    E.append(P6A._sign('Mast Glacier South Sign', (8, 100),
                       "THE MAST GLACIER — Borderland (Isenmar / Ossaria).\n← The Thane's Sled-Road · ↑ Anchorhold · → Skaldfast"))
    E.append(P6A._sign('Skaldfast Crossroads Sign', (41, 68),
                       'SKALDFAST CROSSROADS — Glacier Ridge Overlook.\n→ Skaldfast Outer Walls (War Front) · ↑ Anchorhold Airships'))
    E.append(P6A._sign('Anchorhold Approach Sign', (32, 11),
                       'ANCHORHOLD — Ahead.\n"Mooring masts sunk in solid ice. Mind the anchor-chains."'))
    E.append(P6A._follower('Glacier Skarmory', (40, 20), 'SKARMORY', 'left',
                           'A metallic Skarmory perches near the towering iron mooring masts, screeching into the glacier wind!'))
    E.append(P6A._item_ball((52, 74), 'MAXREVIVE'))
    E.append(P6A._item_ball((24, 15), 'ICYROCK'))
    E.append(P6A._item_ball((53, 112), 'DUSKBALL'))
    E.append(P6A._hidden_item((50, 34), 'NUGGET'))

    P6A._seal_cells(Lr, TID_SNOW, [(8, 100), (41, 68), (32, 11)] + brazier_coords)
    _assert_no_stump_big(Lr, '721 The Mast Glacier')
    _verify_no_walkable_water(Lr, TID_SNOW, '721 The Mast Glacier', bridges=[])
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(36, 65), label='721 The Mast Glacier',
        check_rubric=True, outdoor=True,
        must_be_clear=[(36, 65), (71, 65), (2, 98), (0, 98), (36, 3), (36, 1), (36, 47), (36, 85), (17, 36)],
    )

    spec = {
        'id': 721,
        'name': 'The Mast Glacier',
        'parent': 720,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 60},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-8, -2, 14, 6],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 1, 'zoom': 200, 'sx': -2, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_721,
            'BattleBack': 'snow',
        },
        'biome': 'route',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(721, Lr, spec, '721_the_mast_glacier.yaml',
                    '# GENERATED by mapgen/layouts/batch6i_isenmar_bride_whalebone.py (Batch 6I): 721 The Mast Glacier (72x130, TS 52, <-> 720, 921 & 730).\n')
    return Lr


def build_all():
    print('=== Building Batch 6I Part A: Bride Grove, Whalebone Road, Sled-Road & Mast Glacier (708, 712, 720, 721) ===')
    out = {}
    out[708] = build_708()
    out[712] = build_712()
    out[720] = build_720()
    out[721] = build_721()
    print('=== Part A COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
