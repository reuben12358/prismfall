#!/usr/bin/env python3
"""mapgen/layouts/batch6h_frostfang_snowbriar.py — Act III Batch 6H (Part C):
Frostfang Pass (1F + Exact-Symmetry 2F Summit), Snowbriar Alpine Lodge Waystation,
Bespoke 21x16 Snowbriar Pokémon Center & Proof Sheet 245
(4 Grand v2 Maps: 704 Frostfang Pass, 705 Frostfang Pass 2F, 710 Snowbriar, 711 Snowbriar Pokémon Center).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 704 Frostfang Pass (64x64, TS 57 PF Rejuv Cave, Multi-Tier Ice/Stone Mountain Pass, :SNOWY_MOUNTAIN):
      * LIVE South Pass Mouth `(30..34, 62)` <-> `701 The Hoarwood (40, 3, down)` (arrival `(32, 61, up)`)!
      * LIVE North Summit Ascent `(30..34, 8)` <-> `705 Frostfang Pass 2F (27, 45, up)` (arrival `(32, 11, down)`)!
      * Sculpted multi-tier glacial cavern pass (`cvS4_h6` frost-stone + `cvB4_h6` dark granite, 4-row cliffs!),
        `PF Sea Cave` & glowing `PF Cave Pool` glacial tarns (0 walkable water!), non-sliding `GLACIER_9`
        crystalline decks, Pass-Warden burning braziers (`fw_brazier` with `L[2]==0` guard!), Pass-Warden
        Rest Alcove (free heal!), **Secret Frozen Fang-Cleft** (`S843` -> `NEVERMELTICE` + `DRAGONFANG`),
        and ALL 2 verified PBS trainers (`HIKER Bjarne`, `BLACKBELT Styr`)!
  - 705 Frostfang Pass 2F (55x51, TS 57 PF Rejuv Cave, Exact `cx=27` Symmetrical Summit Vault, :SNOWY_MOUNTAIN):
      * EXACT `cx=27` mirrored sapphire & clear ice-fang crystal colonnade + glacial tarn channels!
      * LIVE South Descent `(26..28, 47)` <-> `704 Frostfang Pass (32, 11, down)` (arrival `(27, 45, up)`)!
      * Guarded North Exit `(26..28, 5)` -> future `712 The Whalebone Road (36, 116, up)`!
      * **Canon Ch11 Story Beat — "Those Aren't Caravans"** (`story/30_SCRIPT_CH11.md`, `V132 == 0 -> 1`,
        CHOICE `:war_warning`!): Pass-Warden Bryn & Juno at the summit Black-Stone Watch-Cairn looking NE
        across the Mast Glacier toward the hundred and sixty Ashkaar dragon-cookfires!
      * Summit Watch-Cairn Relic Cache (`S844` -> `DRAGONSCALE` + `ICESTONE`) & ALL 2 verified PBS trainers
        (`COOLTRAINER_F Dagny`, `POKEMANIAC Yngve`)!
  - 710 Snowbriar (76x60, TS 52 PF Rejuv Snow, Borderland Royal Alpine Hearth-Lodge Waystation, :SNOWY_MOUNTAIN,
    HealingSpot [710, 26, 17]):
      * LIVE East Road `(75, 28..32)` <-> `701 The Hoarwood (3, 62, right)` (arrival `(73, 30, left)`)!
      * LIVE `T710_PC` Door at `(26, 16)` <-> `711 Snowbriar Pokémon Center (10, 14, up)`!
      * Bespoke 3-tier snow-timber alpine waystation (4-row frosted snow cliffs, `1:2:3` winter skyline!):
        - Snowbriar Pokémon Center (`wb_pc` 9x6), Royal Snowbriar Hunting Lodge (`wb_inn` 12x6 + `kf_aframe2` 8x8),
          Colossal Ice-Crowned Great Bride-Briar Pine (`pf_g_elder_ice` 12x12 centerpiece!), communal Hearth-Bonfire,
          Lodge-Keeper (`IS_WHITE_STAG` giver, `S841`), Juno's Second Thane-Speech Rehearsal, Rimeholt Sledge-Driver,
          LIVE Isenmar Tally Trials Board (`pf_trial_board(:ISENMAR)`), furrier & venison stalls, Surfable alpine
          spring pond with timber footbridge & `depthkit` cast shadows!
  - 711 Snowbriar Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Nordic Alpine Hearth-Lodge, **0px void**!):
      * 3-tile vaulted cedar-and-stone pilaster back wall, alpine lancet windows, gold royal heraldry tapestries,
        warm oak parquet West Timber Hearth Lounge + cool `ALPINE_SLATE` East Sledge-Map Wing + travertine diamond
        Healing Dais, plush `NORDIC_RUG_4` + `BROWN_WOVEN_RUG` carpets, 7-wide unobstructed `wood` Healing Sanctuary,
        roaring `FURNACE_HEARTH` & `STOVE_KETTLE` (free spiced-cider hearth rest!), `INDOOR_TREE_3X3`, `CHART_TABLE`,
        `WORLD_GLOBE`, Canon **Wardens' Circular Board** (Odessa & Dorian Skyreach wind joke!), automatic TS 34
        cast shadows, **0px black void**!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6h_frostfang_snowbriar.py
    /usr/bin/python3 -I mapgen/layouts/batch6h_frostfang_snowbriar.py --proof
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
from cavekit import FLOOR, TER, MASS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import sovereigns_ascent as SA
import batch6e_cinderhorn_volcano as P6EC
import batch6f_miasma_fen_caverns as P6FC
import rimeholt_town as RT
import batch6h_elowen_royal_way as P6HA
import batch6h_meridian_hart_hoarwood as P6HB
from batch6f_ossaria_highlands import (
    _fill_canopy, _dress_ground_natural, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _seal_cutoff_protected, _clear_pads_safe, _verify_no_walkable_water,
)

TID_SNOW = 52   # 710 Snowbriar
TID_CAVE = 57   # 704 Frostfang Pass, 705 Frostfang Pass 2F
TID_INT = 34    # 711 Snowbriar Pokémon Center

POS_704 = [0, 5, 5]
POS_710 = [0, 5, 8]
SNOWBRIAR_HEAL_SPOT = [710, 26, 17]   # Dry passable terrace tile directly south of wb_pc door (26, 16)!

# Canonical Story Flag IDs (`design/FLAGS.md`, `story/30_SCRIPT_CH11.md`)
V_CH11_STEP = 132

# Local Batch 6H Part C Switches (strictly >= 841 — verified 0 collisions repo-wide!)
S_STAG_START_710 = 841    # 710 Snowbriar: IS_WHITE_STAG quest started with Lodge-Keeper
S_STAG_DONE_701 = 842     # 701 The Hoarwood: IS_WHITE_STAG resolved
S_FANG_CLEFT_704 = 843    # 704 Frostfang Pass 1F: Secret Frozen Fang-Cleft Cache
S_SUMMIT_CACHE_705 = 844  # 705 Frostfang Pass 2F: Summit Watch-Cairn Relic Cache

PROOF_245_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/245_batch6h_elowen_black_site_snowbriar_proof.png'
)

# Register 4-row glacial frost-stone (`cvS4_h6`), dark granite (`cvB4_h6`) & snow (`shs4_h6`) cliff kits!
if 'cvS4_h6' not in K.KITS and 'cvS' in K.KITS:
    DK.extend_cliff_rows('cvS', total_rows=4, register_as='cvS4_h6')
if 'cvB4_h6' not in K.KITS and 'cvB' in K.KITS:
    DK.extend_cliff_rows('cvB', total_rows=4, register_as='cvB4_h6')
if 'shs4_h6' not in K.KITS:
    DK.extend_cliff_rows('shs', total_rows=4, register_as='shs4_h6')

T_SAFE_ICE = 10398  # tag==0, pas==0 — non-sliding luminous ice tile (matching 318 Ice Vault Depths!)


def _assert_braziers_intact(Lr, coords, label):
    """Ensure every burning `fw_brazier` flame top `(x, y-1)` has `L[2] == 0` so flames never clip."""
    for bx, by in coords:
        if by - 1 >= 0:
            Lr[2, by - 1, bx] = 0
            Lr[2, by, bx] = 0


# =================================================================================================
# 1. MAP 704 — FROSTFANG PASS (64x64, TS 57 PF Rejuv Cave, Multi-Tier Ice/Stone Pass, :SNOWY_MOUNTAIN)
#    LIVE WARPS:
#      - South Pass Mouth    (30..34, 62) <-> 701 The Hoarwood (40, 3, down)
#      - North Summit Ascent (30..34, 8)  <-> 705 Frostfang Pass 2F (27, 45, up)
# =================================================================================================
def build_704():
    """Frostfang Pass 1F: Dramatic 64x64 multi-tier mountain ice/stone pass climbing out of
    The Hoarwood (701) toward the Frostfang 2F Watch-Cairn Summit (705). Features sculpted 4-row
    frost-stone terraces, glacial tarns (0 walkable water!), non-sliding glacier decks, burning
    pass-warden braziers, Secret Frozen Fang-Cleft (S843), and ALL 2 verified PBS trainers!"""
    W, H = 64, 64
    rng = random.Random(70401)
    m = P6FC.MiasmaCave(W, H, seed=70401, wall_kit='cvS4_h6', ter_kit='cvS4_h6', pool='Sea Cave', base_p='S')

    # --- 1. Sculpted 3-Tier Mountain Pass Cavern (4-Row Frost-Stone & Granite Terraces!) ---
    #   South Entry Hall (`y=48..62, x=24..40`): receives `701 -> (32, 61, up)` spotless!
    #   Lower Glacial Tarn Basin (`y=32..50, x=8..56`): sweeping twin switchback ledges framing freezing
    #       `PF Sea Cave` / `PF Cave Pool` glacial melt-pools + West Secret Frozen Fang-Cleft (`x=8..17, y=36..45`)!
    #   Elevated Mid Granite Gallery (`TER`, `y=17..32, x=15..49`): climbs via West & East 4-row pass stairs!
    #   North Summit Ascent Hall (`TER`, `y=6..18, x=25..39`): summit stairs `(30..34, 8)` -> `705 (27, 45, up)`!
    m.ht[:] = MASS
    m.cls[:] = '.'
    # Carve South Entry Corridor & Lower Switchback Hall
    m.box(24, 48, 40, 62, FLOOR, '.')
    m.box(8, 30, 56, 51, FLOOR, '.')
    # Carve Glacial Melt-Tarns at FLOOR height (0 walkable water!)
    m.box(17, 36, 26, 46, FLOOR, 'w')     # West Glacial Tarn
    m.box(38, 36, 47, 46, FLOOR, 'w')     # East Glacial Tarn
    # Carve Elevated Upper Pass Gallery (`TER`) & Summit Stairhead (`(30..34, 8)`!)
    m.box(14, 16, 50, 31, TER, '.')
    m.box(25, 3, 39, 17, TER, '.')
    # Carve Twin 4-Row Mountain Pass Ascent Stairs (West `x=16..19` & East `x=44..47`!)
    m.stairs(16, 31, w=4, n=4)
    m.stairs(44, 31, w=4, n=4)
    # Recessed glacial crystal pools flanking the Upper Pass Gallery (flush at TER height!)
    m.box(16, 18, 22, 24, TER, 's')
    m.box(42, 18, 48, 24, TER, 's')

    m.plan_cliffs(rows=4)
    m.floor_zone(24, 48, 40, 62, 'plaza')
    m.floor_zone(8, 30, 56, 51, 'slate')
    m.floor_zone(14, 16, 50, 31, 'obsidian')
    m.floor_zone(25, 6, 39, 17, 'plaza')
    m.paint()

    # Crisp Flagstone Switchback Causeway + Luminous Non-Sliding Glacier Ice Accents (`T_SAFE_ICE`, tag==0!)
    plaza = (P1('lm_plaza0'), P1('lm_plaza1'))
    pave = (P1('lm_pave0'), P1('lm_pave1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (29 <= x <= 35 and 7 <= y <= 17) or (29 <= x <= 35 and 35 <= y <= 62):
                m.L[0, y, x] = plaza[(x + y) % 2]
            elif (15 <= x <= 49 and 26 <= y <= 30) or (11 <= x <= 53 and 47 <= y <= 50):
                m.L[0, y, x] = pave[(x + y) % 2]
            elif 9 <= x <= 15 and 37 <= y <= 44:
                m.L[0, y, x] = T_SAFE_ICE

    # --- 2. Glacial Ice-Fang Crystal Colonnades, Burning Pass-Warden Braziers & Shelter Alcove ---
    brazier_coords = [(28, 56), (36, 56), (29, 38), (35, 38), (27, 26), (37, 26), (28, 12), (36, 12)]
    for nm, px, py in (
        ('cr_blue_t', 26, 51), ('cr_teal_t', 37, 51),
        ('cr_clear_t', 13, 37), ('cr_blue_t', 10, 41), ('cr_teal_t', 14, 43),
        ('cr_blue_t', 50, 37), ('cr_clear_t', 52, 42),
        ('cr_blue_t', 25, 20), ('cr_clear_t', 38, 20),
        ('cr_teal_t', 27, 15), ('cr_blue_t', 36, 15),
        ('cr_clear_t', 26, 8), ('cr_clear_t', 37, 8),
        ('gd_spire', 11, 32), ('gd_spire', 51, 32),
        ('gd_spire', 24, 24), ('gd_spire', 39, 24),
        ('fw_wood', 30, 50), ('fw_sled', 34, 50),
        ('pf_signpost', 28, 58),     # South Pass Entry Sign (base 28,59!)
        ('pf_signpost', 27, 10),     # North Summit Stair Sign (base 27,11!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Subtle Frost & Ice-Crack Cavern Floor Dressing
    for y in range(8, H - 4):
        for x in range(8, W - 8):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if not (28 <= x <= 36 and (y <= 14 or y >= 55)):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = P1(rng.choice(('wr_frost0', 'wr_frost1', 'wr_frost2')))

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _assert_braziers_intact(Lr, brazier_coords, '704 Frostfang Pass')

    avoid = [(32, 61), (32, 62), (32, 11), (32, 8), (12, 40), (31, 56)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    print(f'  [704 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Warps (701, 705), Secret Frozen Fang-Cleft (S843), Rest Brazier & 2 Verified PBS Trainers ---
    E = []
    P6A._warp_strip(E, 'South Pass Mouth to The Hoarwood', [(x, 62) for x in range(30, 35)], 701, 40, 3, 'down', se='Door exit')
    P6A._warp_strip(E, 'Ascend to Frostfang Pass 2F', [(x, 8) for x in range(30, 35)], 705, 27, 45, 'up', se='Door enter')

    # Pass-Warden Warmth Rest Brazier (free party heal before climbing to 2F!)
    E.append(SA._heal_brazier_ev(
        'Pass-Warden Rest Brazier', (28, 56),
        'A roaring driftwood-and-peat pass brazier drives back the biting Frostfang draught.',
    ))

    # Secret Frozen Fang-Cleft (`S843` -> `NEVERMELTICE` + `DRAGONFANG`)!
    cleft_rb = (
        f'if $game_switches[{S_FANG_CLEFT_704}]\n'
        '  pbMessage(_INTL("FROZEN FANG-CLEFT — Pale ice stalactites curve like giant ribs over the sheltered glacier shelf."))\n'
        'else\n'
        '  pbMessage(_INTL("Wedged inside a translucent fang of glacial blue ice gleam a pure Never-Melt Ice and an ancient Dragon Fang!"))\n'
        '  pbReceiveItem(:NEVERMELTICE)\n'
        '  pbReceiveItem(:DRAGONFANG)\n'
        f'  $game_switches[{S_FANG_CLEFT_704}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Frozen Fang-Cleft (Secret)', 'at': [10, 42],
              'pages': [{'trigger': 'action', 'commands': [{'script': cleft_rb}]}]})

    # Pass-Warden Scout NPC
    E.append(P6A._npc('Pass-Warden Scout', [35, 57], 'NPC 21', 'left', [
        'Pass-Warden Scout: Watch your footing on the upper granite switchbacks — Bryn\'s keeping watch up at the high summit cairn, and she hasn\'t slept since the smoke started east of the Mast Glacier.',
    ]))

    # ALL 2 VERIFIED PBS TRAINERS FOR MAP 704 (`pbs/trainers.txt`!)
    E.append(P6B._trainer_event(
        'Hiker Bjarne', [33, 44], 'trainer_HIKER', 'left', 'HIKER', 'Bjarne',
        'Bjarne: Thane\'s men posted a closure notice at the foot, and I climbed anyway! Think you can push past me?',
        'Bjarne: Closed by order of the Thane, they said. Should\'ve listened.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Black Belt Styr', [32, 28], 'trainer_BLACKBELT', 'down', 'BLACKBELT', 'Styr',
        'Styr: Frostfang Pass hardens the fists and freezes the weak! Test your stance against glacier iron!',
        'Styr: I break ice with my head. It\'s had a hard day.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))

    # Collectibles & Signs
    E.append(P6A._item_ball([51, 45], 'ICESTONE', 'Item 704 IceStone'))
    E.append(P6A._item_ball([16, 26], 'HYPERPOTION', 'Item 704 HyperPotion'))
    E.append(P6A._item_ball([47, 26], 'MAXREVIVE', 'Item 704 MaxRevive'))
    E.append(P6A._hidden_item([32, 22], 'BIGPEARL', 'Hidden 704 BigPearl'))
    E.append(P6A._sign('Frostfang Entry Sign', [28, 59],
                       'FROSTFANG PASS (1F) — Isenmar Spine Passage. ↓ The Hoarwood · ↑ Frostfang Summit (2F) & Watch-Cairn.'))
    E.append(P6A._sign('Summit Stair Marker', [27, 11],
                       '↑ FROSTFANG PASS 2F — High Watch-Cairn & North Descent toward The Whalebone Road.'))

    P6A._seal_cells(Lr, TID_CAVE, [(28, 59), (27, 11), (10, 42)] + brazier_coords)
    _verify_no_walkable_water(Lr, TID_CAVE, '704 Frostfang Pass')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(32, 61), label='704 Frostfang Pass',
        check_rubric=False, outdoor=False,
        must_be_clear=[(32, 61), (32, 62), (32, 11), (32, 8), (11, 42)],
    )

    spec = {
        'id': 704,
        'name': 'Frostfang Pass',
        'parent': 701,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar'},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-12, -4, 16, 10],
        'fog': {'name': 'prismfall_cave', 'opacity': 22, 'blend': 1, 'zoom': 155, 'sx': -1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_704,
            'BattleBack': 'cave2',
        },
        'biome': 'cave',
        'rubric': False,
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(704, Lr, spec, '704_frostfang_pass.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_frostfang_snowbriar.py (Batch 6H): 704 Frostfang Pass (64x64, TS 57, :SNOWY_MOUNTAIN, live <-> 701/705).\n')
    return Lr


# =================================================================================================
# 2. MAP 705 — FROSTFANG PASS 2F (55x51, TS 57 PF Rejuv Cave, Exact cx=27 Symmetry, :SNOWY_MOUNTAIN)
#    LIVE WARPS:
#      - South Descent   (26..28, 47) <-> 704 Frostfang Pass 1F (32, 11, down)
#      - Guarded North   (26..28, 5)  ->  future 712 The Whalebone Road (36, 116, up)
# =================================================================================================
def build_705():
    """Frostfang Pass 2F: Exact `cx=27` ceremonial symmetry high frozen summit chamber & watch-cairn
    overlook! Hosts Canon Ch11 Story Beat 'Those Aren't Caravans' (`V132 0 -> 1`, CHOICE `:war_warning`
    with Pass-Warden Bryn & Juno!), Summit Watch-Cairn Relic Cache (`S844`), and ALL 2 verified PBS
    trainers (`Dagny`, `Yngve`) placed symmetrically on the West & East glacier terraces!"""
    W, H = 55, 51
    cx = 27
    m = P6FC.MiasmaCave(W, H, seed=70501, wall_kit='cvS4_h6', ter_kit='cvB4_h6', pool='Sea Cave', base_p='S')

    # --- 1. EXACT `cx=27` Symmetrical High Frozen Summit Vault & Open North Watch-Cairn Dais ---
    m.ht[:] = MASS
    m.cls[:] = '.'
    # Outer Symmetrical Glacial Cavern Hall (`x=6..48, y=5..47`)
    m.box(6, 22, 48, 46, FLOOR, '.')
    m.box(23, 44, 31, 47, FLOOR, '.')       # South Descent Stairhead (`(26..28, 47)` -> `704`!)
    # Mirrored Twin Glacial Melt-Tarn Flanks (EXACT symmetry around `cx=27`, 0 walkable water!)
    m.box(9, 27, 17, 41, FLOOR, 'w')        # West Glacial Tarn
    m.box(37, 27, 45, 41, FLOOR, 'w')       # East Glacial Tarn (`27 - 17 = 10`, `37 - 27 = 10`!)
    # Mirrored Stone Bridges across the Tarns (`y=33..35`)
    m.box(8, 33, 19, 35, FLOOR, '.')
    m.box(35, 33, 46, 35, FLOOR, '.')
    # Elevated North Watch-Cairn Summit Terrace (`TER`, `x=13..41, y=5..21`, exact `cx=27`!)
    m.box(13, 8, 41, 21, TER, '.')
    m.box(24, 1, 30, 9, TER, '.')           # North Exit Notch -> `712 The Whalebone Road` (cliff at y=1..4, open y=5!)
    # Symmetrical Luminous Glacial Pools flanking the Summit Overlook (`TER` level, `0` walkable water!)
    m.box(15, 10, 20, 16, TER, 'p')         # West Summit Salt/Ice Mirror Pool
    m.box(34, 10, 39, 16, TER, 'p')         # East Summit Salt/Ice Mirror Pool (`27 - 20 = 7`, `34 - 27 = 7`!)
    # Grand Centered 4-Row Summit Staircase (`x=25..29`, centered on `cx=27`!)
    m.stairs(25, 21, w=5, n=4)

    m.plan_cliffs(rows=4)
    m.floor_zone(6, 22, 48, 47, 'slate')
    m.floor_zone(13, 5, 41, 21, 'plaza')
    m.paint()

    # Exact Mirrored Flagstone Sanctuary Causeway & Luminous Non-Sliding Glacier Ice Panels!
    plaza = (P1('lm_plaza0'), P1('lm_plaza1'))
    pave = (P1('lm_pave0'), P1('lm_pave1'))
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if 24 <= x <= 30 and 5 <= y <= 47:
                m.L[0, y, x] = plaza[(x + y) % 2]
            elif (19 <= x <= 35 and 26 <= y <= 43) or (21 <= x <= 33 and 10 <= y <= 19):
                m.L[0, y, x] = T_SAFE_ICE if (abs(x - cx) >= 5) else pave[(x + y) % 2]

    # --- 2. EXACT `cx=27` Mirrored Sapphire & Clear Ice-Fang Crystal Colonnade + Summit Watch-Cairn ---
    brazier_coords = [(23, 44), (31, 44), (22, 27), (32, 27), (23, 15), (31, 15), (24, 8), (30, 8)]
    # Centered Black-Stone Summit Watch-Cairn (`pf_shrine` / `fw_stone` at `cx=27`)!
    P6A._stamp_into(m, W, H, 'fw_stone', 27, 11, solid=True, top_rows=1)   # Black-Stone Watch-Cairn (base 27,12!)
    P6A._stamp_into(m, W, H, 'pf_signpost', 24, 45, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 30, 45, solid=True, top_rows=1)
    # Exact Symmetrical Ice-Fang Crystals & Granite Spires (`x` paired with `2*cx - x = 54 - x`!)
    for nm, dx, py in (
        ('cr_blue_t', 7, 42), ('cr_clear_t', 7, 36), ('cr_teal_t', 7, 30),
        ('cr_blue_t', 18, 24), ('cr_clear_t', 18, 43),
        ('cr_blue_t', 5, 17), ('cr_clear_t', 5, 11),
        ('gd_spire', 12, 22), ('gd_spire', 12, 42),
    ):
        sw = STAMPS[nm]['w']
        lx = cx - dx
        rx = cx + dx - (sw - 1)
        tr = max(1, STAMPS[nm]['h'] - 1)
        P6A._stamp_into(m, W, H, nm, lx, py, solid=True, top_rows=tr)
        P6A._stamp_into(m, W, H, nm, rx, py, solid=True, top_rows=tr)

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _assert_braziers_intact(Lr, brazier_coords, '705 Frostfang Pass 2F')

    avoid = [(27, 45), (27, 47), (27, 6), (27, 5), (27, 13), (27, 14), (25, 13), (29, 13)]
    _clear_pads_safe(Lr, W, H, avoid, m=m, radius=1)

    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CAVE,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=[],
        avoid_pts=avoid,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        east_shadows=False,
        building_south_ao=False,
        cliff_ao=True,
        bridge_shadows=False,
        prop_shadows=False,
        water_cliff_shadows=True,
    )
    print(f'  [705 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Descent -> 704, Guarded North -> 712, Canon Ch11 "Those Aren't Caravans", 2 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'Descend to Frostfang Pass 1F', [(x, 47) for x in (26, 27, 28)], 704, 32, 11, 'down', se='Door exit')
    P6A._warp_strip(
        E, 'North Descent to The Whalebone Road', [(x, 5) for x in (26, 27, 28)], 712, 36, 116, 'up', se='Door exit',
        blocked='Pass-Warden Bryn: Hold on — whiteout squalls have buried the whale-rib descent down to Rimeholt\'s Icewall Gate! The sled-crews are cutting a drift-lane through.',
    )

    # CANON CH11 STORY BEAT: "THOSE AREN'T CARAVANS" -> CHOICE `:war_warning` (`V132 0 -> 1`, `story/30_SCRIPT_CH11.md`!)
    bryn_rb = (
        f'if $game_variables[{V_CH11_STEP}] >= 1\n'
        '  pbMessage(_INTL("Pass-Warden Bryn (peering through her brass spyglass): Still counting cookfires north-east past the Mast Glacier. A hundred and sixty dragon-shadows turning over Kassan\'s dunes..."))\n'
        '  pbMessage(_INTL("Bryn: Tell Thane Eirik in Rimeholt what you saw with your own eyes. Nobody\'s listening to a pass-watch\'s dispatches."))\n'
        'else\n'
        '  pbMessage(_INTL("(Through the summit wind-arch, north-east past the Mast Glacier\'s white tongue, thin grey threads of cookfire smoke rise from the bone sands — twenty, fifty, too many to count. High above them turns a wheel of black dragon-specks.)"))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,neutral]Juno: Are those chimneys? There\'s no town out there... Larch\'s map says there\'s no town out there."))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,shocked]Juno: ...Those aren\'t caravans, are they."))\n'
        '  pbMessage(_INTL("Pass-Warden Bryn (lowering a long brass glass): Cookfires. Four days now. Dragons over them since yesterday. I counted a hundred and sixty in that ring before the light went."))\n'
        '  pbMessage(_INTL("Bryn: That\'s Ossarian sand, Kassan\'s land. Ashkaar\'s got no business on it unless somebody let them. I sent word down to Rimeholt and got back: \'The Thane is aware.\' He isn\'t. Nobody is."))\n'
        '  cmd = pbMessage(_INTL("What will you carry down to Rimeholt?"), [_INTL("Warn Thane Eirik face-to-face"), _INTL("Send Juno\'s seal straight to the Wardens")], 1)\n'
        '  if cmd == 0\n'
        '    pbMessage(_INTL("Bryn: Good. Take my tally-slate and lay it right on Eirik\'s mead-table. Maybe he\'ll hear it from a trainer with nine Seals."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[JUNO,neutral]Juno: I\'ll draft the Circular copy tonight in Rimeholt. Every Warden needs to know before the snow melts."))\n'
        '  end\n'
        f'  $game_variables[{V_CH11_STEP}] = 1\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Pass-Warden Bryn (War Warning Ch11)', 'at': [26, 13],
        'pages': [{'graphic': {'sprite': 'trainer_POKEMONRANGER_F', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': bryn_rb}]}],
    })
    E.append(P6A._npc('Juno (Frostfang Watch-Cairn)', [28, 13], 'JUNO', 'down', [
        '\\pf[JUNO,neutral]Juno: The air up here is so clear it hurts... Talk to Pass-Warden Bryn beside the black-stone cairn so we don\'t miss a single count.',
    ]))

    # Summit Black-Stone Watch-Cairn Relic Cache (`S844` -> `DRAGONSCALE` + `ICESTONE`)!
    cairn_rb = (
        f'if $game_switches[{S_SUMMIT_CACHE_705}]\n'
        '  pbMessage(_INTL("THE FROSTFANG WATCH-CAIRN — Black basalt stones stacked by generations of Isenmar pass-wardens against the northern gale."))\n'
        'else\n'
        '  pbMessage(_INTL("Tucked inside a frost-sealed hollow at the base of the Black-Stone Watch-Cairn rest a gleaming Dragon Scale and an Ice Stone — storm-offerings from old Isenmar scouts!"))\n'
        '  pbReceiveItem(:DRAGONSCALE)\n'
        '  pbReceiveItem(:ICESTONE)\n'
        f'  $game_switches[{S_SUMMIT_CACHE_705}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Black-Stone Watch-Cairn (Relic)', 'at': [27, 12],
              'pages': [{'trigger': 'action', 'commands': [{'script': cairn_rb}]}]})

    # Summit Warmth Rest Brazier (free party heal at the summit!)
    E.append(SA._heal_brazier_ev(
        'Summit Watch Brazier', (23, 44),
        'A sheltered summit watch-brazier glows warmly beside the Frostfang 2F stairhead.',
    ))

    # ALL 2 VERIFIED PBS TRAINERS FOR MAP 705 (`pbs/trainers.txt` — placed symmetrically on West & East glacier terraces!)
    E.append(P6B._trainer_event(
        'Ace Trainer Dagny', [21, 34], 'trainer_COOLTRAINER_F', 'right', 'COOLTRAINER_F', 'Dagny',
        'Dagny: Steady footing at the top of the Spine! Think you can keep your balance against my frost flyers?',
        'Dagny: You slid in a straight line. Nobody does that first time.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Poké Maniac Yngve', [33, 34], 'trainer_POKEMANIAC', 'left', 'POKEMANIAC', 'Yngve',
        'Yngve: Look at the dragon-fang fossils locked inside these glacier walls! My frost-dragons are older than the pass itself!',
        'Yngve: Fangs in the ice, older than the pass. Mine are newer and worse.',
        field='SNOWY_MOUNTAIN', sight=4,
    ))

    # Symmetrical Collectibles & Signs
    E.append(P6A._item_ball([8, 34], 'NEVERMELTICE', 'Item 705 NeverMeltIce'))
    E.append(P6A._item_ball([46, 34], 'FULLRESTORE', 'Item 705 FullRestore'))
    E.append(P6A._hidden_item([27, 18], 'RARECANDY', 'Hidden 705 RareCandy'))
    E.append(P6A._sign('Summit West Plaque', [24, 46],
                       'FROSTFANG PASS 2F — High Watch-Cairn of Isenmar. ↑ Black-Stone Cairn & Whalebone Road · ↓ Pass 1F.'))
    E.append(P6A._sign('Summit East Plaque', [30, 46],
                       'WATCH-WARDEN NOTICE: On clear mornings the Mast Glacier and western Ossarian dunes lie visible north-east beyond the cairn.'))

    P6A._seal_cells(Lr, TID_CAVE, [(27, 12), (24, 46), (30, 46)] + brazier_coords)
    _verify_no_walkable_water(Lr, TID_CAVE, '705 Frostfang Pass 2F')
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CAVE, E, start=(27, 45), label='705 Frostfang Pass 2F',
        check_rubric=False, outdoor=False,
        must_be_clear=[(27, 45), (27, 47), (27, 6), (27, 5), (27, 13), (27, 14)],
    )

    spec = {
        'id': 705,
        'name': 'Frostfang Pass 2F',
        'parent': 704,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Route - Isenmar', 'bgs': 'Wind - Isenmar'},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-8, -2, 20, 6],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 1, 'zoom': 170, 'sx': -2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_704,
            'BattleBack': 'snow',
        },
        'biome': 'cave',
        'rubric': False,
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(705, Lr, spec, '705_frostfang_pass_2f.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_frostfang_snowbriar.py (Batch 6H): 705 Frostfang Pass 2F (55x51, TS 57, Exact cx=27 Symmetry, War Warning Ch11).\n')
    return Lr


# =================================================================================================
# 3. MAP 710 — SNOWBRIAR (76x60, TS 52 PF Rejuv Snow, Alpine Royal Hearth-Lodge Town, :SNOWY_MOUNTAIN)
#    LIVE WARPS:
#      - East Road (75, 28..32) <-> 701 The Hoarwood (3, 62, right)
#      - PC Door   (26, 16)     <-> 711 Snowbriar Pokémon Center (`T710_PC`, HealingSpot [710, 26, 17]!)
# =================================================================================================
def build_710():
    """Snowbriar: Bespoke 76x60 3-tier royal alpine hearth-lodge waystation nestled in the frozen
    Bride-briar hedges of Borderland A2 (Elowen / Isenmar). Features Snowbriar Pokémon Center (`wb_pc`
    door (26,16) -> LIVE T710_PC -> 711!), Royal Snowbriar Hunting Lodge (`wb_inn` + `kf_aframe2`),
    Colossal Ice-Crowned Great Bride-Briar Pine (`pf_g_elder_ice`), Lodge-Keeper (`IS_WHITE_STAG` S841),
    Juno's Second Thane-Speech Rehearsal, Rimeholt Sledge-Driver, LIVE Isenmar Tally Trials Board,
    furrier/venison stalls, and Surfable alpine pond with timber bridge & depthkit cast shadows!"""
    W, H = 76, 60
    rng = random.Random(71001)
    m = RT._snowmap(W, H, 710, kit='shs4_h6')

    # --- 1. Sculpted 3-Tier Alpine Hearth-Lodge Topography (4-Row Frosted Snow Cliffs, Organic Asymmetry!) ---
    #   ht=3: Far Northern Snow-Spruce Ridge Backdrop (`y=0..4`)
    #   ht=2: Upper Hearth & Royal Lodge Terrace (`y=5..20`, PC `(26,16)` + Elder Pine + Royal Lodge `wb_inn`!)
    #   ht=1: Central Sled-Square, Hearth-Bonfire Plaza, Furrier Market, East Hoarwood Road `(73,30)` & South Pond!
    m.ht[:] = 1
    m.ht[5:20, 5:32] = 2      # West PC & Gable Lodge Terrace (`ylip=19`)
    m.ht[4:22, 32:47] = 2     # Center Elder Bride-Briar Pine Promontory (steps 2 rows south!)
    m.ht[5:19, 47:70] = 2     # East Royal Snowbriar Hunting Lodge Terrace (`ylip=18`)
    m.ht[0:5, 0:26] = 3
    m.ht[0:4, 26:50] = 3
    m.ht[0:6, 50:76] = 3
    # Asymmetric SW Trappers' Overlook Knoll (`ht=2`)
    m.ht[42:51, 8:26] = 2

    # 4-Row Frosted Snow Town Staircases
    m.stairs(24, 19, w=5, n=4, c='d')   # West PC Terrace Stair (`ylip=19 -> lands y=23`, leads straight to PC door `(26,16)`!)
    m.stairs(52, 18, w=5, n=4, c='d')   # East Royal Hunting Lodge Stair (`ylip=18 -> lands y=22`)
    m.stairs(16, 50, w=4, n=4, c='d')   # SW Trappers' Knoll Stair (`ylip=50 -> lands y=54`)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Frozen Bride-Briar Alpine Pond (`Still water snow` Surf/Fishable, 0 walkable water!) ---
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[37:46, 33:50] = True      # Central-South Alpine Spring Pond
    pond_mask[37:39, 33:37] = False
    pond_mask[44:46, 46:50] = False
    pond_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Still water snow', 'reborn', cls_char='w')
    m.ht[pond_mask] = 0

    # --- 3. Packed-Snow Sled-Avenues & Hearth-Square Promenade ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[16:19, 10:64] = True      # Upper Lodge & PC Promenade (`(26, 17)` HealingSpot spotless!)
    road_mask[19:37, 24:29] = True      # West PC Stair -> Sled Square
    road_mask[18:36, 52:57] = True      # East Royal Lodge Stair -> Market Square
    road_mask[27:33, 20:76] = True      # Main East-West Snowbriar High Street (`(73, 30)` <-> `701` spotless!)
    road_mask[25:36, 32:50] = True      # Central Hearth-Bonfire & Sled-Market Square!
    road_mask[36:49, 25:32] = True      # West Pond & Trappers' Lane
    road_mask[36:49, 51:58] = True      # East Pond & Furrier Yard Lane
    road_mask[40:43, 31:52] = True      # Timber Footbridge Crossing across Alpine Spring Pond!
    road_mask[48:55, 14:60] = True      # South Trappers' Camp Perimeter Lane

    pck_t = K.V('Packed Snow', 'pf') + NB2AUTO[255]
    drt_t = K.V('KristilineDirt', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = drt_t if (33 <= x <= 49 and 26 <= y <= 35) else pck_t
                m.L[1, y, x] = 0

    # Warm Timber Footbridge over the Frozen Bride-Briar Pond (`x=33..50, y=40..42`)!
    bridges = [
        P6A._paint_bridge_h(m, 33, 50, 40, 42, style='fw'),
    ]

    # --- 4. 1:2:3 ALPINE SKYLINE ARCHITECTURE: PC, Great Ice Pine (12x12!), Royal Hunting Lodge & Timber Cottages ---
    bldgs = []
    # Midground Civic: Snowbriar Pokémon Center (`wb_pc` 9x6 at `(22, 11)` -> EXACT DOOR `(26, 16)` -> `HealingSpot [710, 26, 17]`!)
    P6A._stamp_into(m, W, H, 'wb_pc', 22, 11, solid=True, top_rows=2, record_bldg=bldgs)
    # HERO CENTERPIECE: Colossal Ice-Crowned Great Bride-Briar Pine (`pf_g_elder_ice` 12x12 at `(34, 4)`)!
    P6A._stamp_into(m, W, H, 'pf_g_elder_ice', 34, 4, solid=True, top_rows=9)
    # Midground East: The Royal Snowbriar Hunting Lodge (`wb_inn` 12x6 at `(49, 11)`)!
    P6A._stamp_into(m, W, H, 'wb_inn', 49, 11, solid=True, top_rows=2, record_bldg=bldgs)
    # Midground West: Alpine Gable Lodge (`kf_aframe2` 8x8 at `(11, 9)`)!
    P6A._stamp_into(m, W, H, 'kf_aframe2', 11, 9, solid=True, top_rows=3, record_bldg=bldgs)
    # Foreground Timber Cottages & Smokehouse (`wb_long`, `wb_smoke`, `wb_hut`)!
    P6A._stamp_into(m, W, H, 'wb_smoke', 12, 26, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_long', 59, 36, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'wb_hut', 12, 43, solid=True, top_rows=2, record_bldg=bldgs)

    # Communal Hearth-Bonfire, Furrier & Venison Stalls, Sleds, Woodpiles, Banners & Trials Board!
    brazier_coords = [(35, 31), (46, 31)]
    for nm, px, py in (
        ('pf_pcsign', 31, 15),        # PC Sign beside wb_pc (base 31,16)
        ('sh_campfire', 38, 29),      # Communal Snowbriar Hearth-Bonfire (`x=38..42, y=29..30`!)
        ('fw_stall_e', 30, 32),       # Elowen Bridle & Furrier Stall
        ('fw_stall_i', 48, 32),       # Isenmar Venison & Sled-Gear Stall
        ('fw_sled', 59, 27), ('fw_sled', 63, 33), ('fw_sled', 20, 34),
        ('fw_wood', 46, 16), ('fw_wood', 19, 31), ('fw_wood', 59, 44),
        ('fw_ban_e', 23, 18), ('fw_ban_i', 29, 18),
        ('fw_ban_e', 51, 17), ('fw_ban_i', 57, 17),
        ('fw_ban_i', 68, 26), ('fw_ban_e', 68, 33),
        ('pf_lantern', 32, 26), ('pf_lantern', 49, 26),
        ('pf_lantern', 31, 39), ('pf_lantern', 51, 39),
        ('pf_signpost', 32, 16),      # Isenmar Tally Trials Board (base 32,17 -> stand 32,18!)
        ('pf_signpost', 66, 26),      # Snowbriar Welcome Sign (base 66,27!)
        ('pf_signpost', 36, 34),      # Hearth Square Sign (base 36,35!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))
    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Dense 4-Row Deep Overlapping Snow-Spruce Perimeter Canopy framing the alpine valley
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:6, :] = True
    canopy_mask[H - 6:H, :] = True
    canopy_mask[:, 0:10] = True
    canopy_mask[:, W - 8:W] = True
    canopy_mask[20:42, 0:12] = True
    canopy_mask[44:60, 62:76] = True
    canopy_mask &= (~road_mask) & (~m.cliff) & (m.ht >= 1)
    canopy_mask[25:35, 65:76] = False   # East Hoarwood Road clear!
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('kf_tree', 'tr_pine', 'tr_pine2', 'nt_pine_blue', 'pf_g_tree2_ice'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~canopy_mask) & (m.cls != 'w')
    open_mask[14:21, 18:64] = False
    open_mask[24:37, 29:53] = False
    _scatter_canopy_accents(
        m, W, H, rng, open_mask,
        ('kf_tree', 'tr_pine', 'nt_pine_blue', 'fw_stone'),
        count=48,
    )

    # Purely transparent snow-drift, frost & ice-crack decals (ZERO opaque white blocks, clean dirt hearth square!)
    snow_tex = [P1('fw_drift0'), P1('fw_drift1'), P1('fw_drift2'),
                P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'),
                P1('fw_crack0'), P1('fw_crack1'), P1('fw_tracks0'), P1('fw_tracks1')]
    _dress_ground_natural(m, W, H, snow_tex, rng, road_mask, prob=0.88,
                          exclude_rects=[(24, 15, 29, 19), (66, 26, 75, 34), (32, 25, 50, 36)])
    track_tex_snow = [P1('wr_frost0'), P1('wr_frost1'), P1('wr_frost2'), P1('fw_tracks0'), P1('fw_tracks1'), P1('fw_crack0')]
    track_tex_dirt = [P1('wr_frost0'), P1('wr_frost1'), P1('fw_tracks0'), P1('fw_tracks1')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w' or m.L[1, y, x] != 0:
                continue
            in_dirt_sq = (33 <= x <= 49 and 26 <= y <= 35)
            if road_mask[y, x] and m.L[2, y, x] == 0:
                if not (24 <= x <= 29 and 15 <= y <= 19) and not (x >= 70 and 27 <= y <= 33):
                    if in_dirt_sq:
                        if rng.random() < 0.28:
                            m.L[1, y, x] = rng.choice(track_tex_dirt)
                    elif rng.random() < 0.48:
                        m.L[1, y, x] = rng.choice(track_tex_snow)
            elif m.L[2, y, x] != 0 and not in_dirt_sq and rng.random() < 0.55:
                m.L[1, y, x] = rng.choice((P1('wr_frost0'), P1('wr_frost1'), P1('fw_drift0')))

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _assert_braziers_intact(Lr, brazier_coords, '710 Snowbriar')
    _seal_cutoff_protected(Lr, TID_SNOW, (73, 30), rng, rock_keys=('fw_stone',), canopy_keys=('tr_pine', 'nt_pine_blue'))

    key_pads = [(26, 16), (26, 17), (73, 30), (75, 30), (32, 18), (54, 17), (40, 32)]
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
    )
    print(f'  [710 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Live T710_PC -> 711, Live East -> 701, Lodge-Keeper (IS_WHITE_STAG), Juno #2, Tally Board! ---
    E = []
    # LIVE PC DOOR (`T710_PC` -> `711 Snowbriar Pokémon Center (10, 14, 'up')`, `HealingSpot [710, 26, 17]`!)
    E.append({'type': 'door', 'name': 'Snowbriar PC Door', 'at': [26, 16], 'link': 'T710_PC', 'arrive': [26, 17, 'down']})
    # LIVE East Hoarwood Road -> `701 The Hoarwood (3, 62, 'right')`!
    P6A._warp_strip(E, 'East Road to The Hoarwood', [(75, y) for y in range(28, 33)], 701, 3, 62, 'right', se='Door exit')

    # CANON NPC & QUEST GIVER: SNOWBRIAR LODGE-KEEPER (`IS_WHITE_STAG` `S841 -> S842`, `story/30_SCRIPT_CH11.md`!)
    keeper_rb = (
        f'if $game_switches[{S_STAG_DONE_701}]\n'
        '  pbMessage(_INTL("Lodge-Keeper: Word travels fast through the Bride-briar hedges — you met the White Stag in the Hoarwood! Have a warm mug by our hearth whenever you pass through."))\n'
        f'elsif $game_switches[{S_STAG_START_710}]\n'
        '  pbMessage(_INTL("Lodge-Keeper: Look for the White Stag in the north-west dawn glade of The Hoarwood — just past the upper frosted pines."))\n'
        '  pbMessage(_INTL("Lodge-Keeper: Elowen law says it belongs to the Crown\'s lodge. The Isenmar trappers say it\'s nobody\'s. Make your own call when you find it."))\n'
        'else\n'
        '  pbMessage(_INTL("Lodge-Keeper: Meridian\'s heaters? Not up here. We burn wood, like people. The wood doesn\'t send you a bill with a seal on it."))\n'
        '  pbMessage(_INTL("Lodge-Keeper: Say — you\'ve got nine Seals on you? A white stag has been sighted up in the north-west pine glade of The Hoarwood. Both the Crown and the trappers are watching."))\n'
        '  if pbConfirmMessage(_INTL("Take the Lodge-Keeper\'s notice and track the White Stag in The Hoarwood?"))\n'
        f'    $game_switches[{S_STAG_START_710}] = true\n'
        '    pbMessage(_INTL("Lodge-Keeper: Fair trails to you! Keep east into the Hoarwood and climb up to the north-west pine clearing."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Snowbriar Lodge-Keeper (IS_WHITE_STAG)', 'at': [54, 17],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': keeper_rb}]}],
    })

    # CANON CH11 COMEDY BEAT #2: JUNO'S SECOND THANE-SPEECH REHEARSAL AT THE LODGE FIRE!
    E.append(P6A._npc('Juno (Thane Speech Rehearsal 2)', [40, 32], 'JUNO', 'up', [
        '\\pf[JUNO,neutral]Juno (practising to your second Pokémon by the hearth-fire): "—so the bloc asks only that Isenmar\'s heat be drawn at a rate the lake can bear."',
        '\\pf[JUNO,happy]Juno: ...Oh! Your Pokémon nodded off! That\'s better, right? It\'s shorter. Shorter\'s better!',
    ]))

    # CANON NPC: RIMEHOLT SLEDGE-DRIVER (`story/30_SCRIPT_CH11.md`)!
    E.append(P6A._npc('Rimeholt Sledge-Driver', [57, 29], 'NPC 21', 'left', [
        'Sledge-Driver: Just got back over Frostfang from Rimeholt. Ice under the harbour\'s grey as a gull.',
        'Sledge-Driver: You can see the fish through it. You shouldn\'t be able to see the fish through it.',
    ]))

    # LIVE ISENMAR TALLY TRIALS BOARD (`pf_trial_board(:ISENMAR)`)!
    board_rb = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:ISENMAR)\n'
        'else\n'
        '  pbMessage(_INTL("SNOWBRIAR TALLY BOARD — Borderland A2 (Elowen / Isenmar) Trials & Hunting Notices."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Snowbriar Trials Board', 'at': [32, 17],
              'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]})

    # Additional Alpine Waystation NPCs & Followers
    E.append(P6A._npc('Hoarwood Trapper', [18, 49], 'NPC 06', 'right', [
        'Trapper: My kids have never seen the White Stag up close — Elowen wardens keep chasing everyone off the north-west glade. Hope somebody kind finds it first.',
    ]))
    E.append(P6A._npc('Bride-Briar Furrier', [34, 34], 'NPC 20', 'down', [
        'Furrier: Stop into our Snowbriar Pokémon Center on the upper terrace — they keep spiced cedar cider simmering on the hearth and post the Wardens\' Circular inside!',
    ]))
    E.append(P6A._follower('Lodge Mamoswine', [61, 29], 'MAMOSWINE', 'left',
                           'A shaggy sled-Mamoswine stamps its hooves cheerfully in the packed snow beside the timber sledges!'))
    E.append(P6A._follower('Square Frosmoth', [43, 28], 'FROSMOTH', 'down',
                           'Frosmoth hovers gently near the edge of the hearth-fire\'s glow, scales glittering like fresh frost.'))
    E.append(P6A._follower('Camp Abomasnow', [22, 48], 'ABOMASNOW', 'right',
                           'The trappers\' friendly Abomasnow guards the woodpile and shares warm berries with the children.'))

    # Collectibles & Town Signs
    E.append(P6A._item_ball([16, 46], 'NEVERMELTICE', 'Item 710 NeverMeltIce'))
    E.append(P6A._item_ball([63, 44], 'HYPERPOTION', 'Item 710 HyperPotion'))
    E.append(P6A._hidden_item([44, 17], 'BIGMUSHROOM', 'Hidden 710 BigMushroom'))
    E.append(P6A._sign('Snowbriar Welcome Sign', [66, 27],
                       'SNOWBRIAR — Royal Alpine Hearth-Lodge Waystation (Elowen / Isenmar Borderland A2). ↑ Pokémon Center & Royal Lodge · → The Hoarwood & Frostfang Pass.'))
    E.append(P6A._sign('Hearth Square Sign', [36, 35],
                       'SNOWBRIAR HEARTH SQUARE — Wood-fired hearths, furrier stalls & sled-hire. Keep the fire fed for storm-bound riders!'))

    P6A._seal_cells(Lr, TID_SNOW, [(32, 17), (66, 27), (36, 35), (31, 16)] + brazier_coords)
    _verify_no_walkable_water(Lr, TID_SNOW, '710 Snowbriar', bridges=bridges)
    PG.guard(Lr, TID_SNOW, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_SNOW, E, start=(73, 30), label='710 Snowbriar',
        check_rubric=True, outdoor=True,
        must_be_clear=[(26, 17), (73, 30), (75, 30), (32, 18), (54, 18), (40, 33)],
    )

    spec = {
        'id': 710,
        'name': 'Snowbriar',
        'parent': 701,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Isenmar', 'bgs': ''},
        'field': 'SNOWY_MOUNTAIN',
        'tone': [-4, 0, 10, 2],
        'fog': {'name': 'prismfall_seamist', 'opacity': 18, 'blend': 1, 'zoom': 200, 'sx': -1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'HealingSpot': SNOWBRIAR_HEAL_SPOT,
            'MapPosition': POS_710,
            'BattleBack': 'snow',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_SNOW,
        'events': E,
    }
    P6A._write_spec(710, Lr, spec, '710_snowbriar.yaml',
                    '# GENERATED by mapgen/layouts/batch6h_frostfang_snowbriar.py (Batch 6H): 710 Snowbriar (76x60, TS 52, live T710_PC -> 711 & <-> 701).\n')
    return Lr


# =================================================================================================
# 4. MAP 711 — SNOWBRIAR POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Nordic Alpine Hearth-Lodge!)
# =================================================================================================
def build_711():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Nordic Alpine Hearth-Lodge Interior matching 631 Charwell PC & 691 Lanternroot PC craftsmanship:
      - 3-tile vaulted cedar-timber & alpine stone pilaster back wall, lancet windows, gold royal
        heraldry tapestries & gold wall clock!
      - Value-separated warm oak parquet West Timber Hearth Lounge + cool `ALPINE_SLATE` East Sledge-Map
        & Furrier Wing + pale travertine diamond Healing Dais & vestibule!
      - Plush `NORDIC_RUG_4` patterned alpine wing carpets + warm `BROWN_WOVEN_RUG` central runner!
      - 7-wide unobstructed honey-oak `wood` Healing Sanctuary (`counter_xs: 7..13, counter_y: 5`),
        West Roaring Cedar Hearth & Spiced-Cider Kettle Lounge (free party heal!), East Alpine Sledge-Chart
        & Canon **Wardens' Circular Board** (Odessa & Dorian Skyreach wind joke!), Indoor Winter Fir
        (`INDOOR_TREE_3X3`), automatic TS 34 cast shadows, **0px black void**!"""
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
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [6, 4, -4, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Warm Oak Parquet Timber Hearth Wing + Cool Alpine Slate Sledge Wing + Travertine Dais!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 14, 6, 19, 12, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Plush Nordic Alpine Hearth Rugs + Warm Woven Central Runner!
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.NORDIC_RUG_4, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.NORDIC_RUG_4, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Alpine Cedar & Stone Pilaster Back Wall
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

    # West Wing: Roaring Timber Hearth & Spiced-Cider Rest Lounge!
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.COAT_STAND, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.NORDIC_RUG_4[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.NORDIC_RUG_4[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Alpine Sledge-Chart, Indoor Winter Fir & Canon Wardens' Circular Board!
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
        'pbMessage(_INTL("FROSTFANG PASS & HOARWOOD WEATHER MONITOR:"))\n'
        'pbMessage(_INTL("\'Summit Visibility: Clear north-east past the Mast Glacier. Wind: Strong. Keep wood-fires lit along the lower switchbacks.\'"))\n'
    )
    # CANON WARDENS' CIRCULAR BOARD (`story/30_SCRIPT_CH11.md`!)
    board_rb = (
        'pbMessage(_INTL("THE WARDENS\' CIRCULAR — Snowbriar Alpine Post:"))\n'
        'pbMessage(_INTL("WARDEN ODESSA: \'SKYREACH WEATHER: wind. FORECAST: wind. Mail\'s late because of the wind.\'"))\n'
        'pbMessage(_INTL("WARDEN DORIAN (handwritten in purple ink below): \'(Enter WIND, stage left.)\'"))\n'
        'pbMessage(_INTL("LOCAL NOTICE: Speak with the Snowbriar Lodge-Keeper outside about sightings of the White Stag in The Hoarwood!"))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Crackling birch logs and spiced alpine cider fill the timber hearth lounge with cedar warmth. Rest on the bench?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon are completely thawed, warm, and ready for Frostfang Pass!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T710_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T710_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T710_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Frostfang Weather Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': "Wardens' Circular Board", 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Cedar Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Cedar Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Snowbriar Hearth-Minder', anc['npc_spots'][0], 'NPC 08', 'right', [
            'Hearth-Minder: No Meridian Lattice steam pipes in Snowbriar! Just honest Elowen birch logs and Isenmar stone, keeping trainers warm from both sides of the Spine.',
        ]),
        P6A._npc('Pass-Courier', anc['npc_spots'][1], 'NPC 21', 'left', [
            'Pass-Courier: Read Odessa\'s note on the Wardens\' Circular over by the fir tree! Dorian couldn\'t resist pencilling a stage direction underneath.',
        ]),
        P6A._npc('Alpine Trapper', anc['npc_spots'][2], 'NPC 14', 'up', [
            'Trapper: Pack plenty of warming herbs before climbing Frostfang Pass — Bryn says the summit air is clear enough to see clear across the Mast Glacier today.',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 711 Snowbriar PC')
    P6A._verify_sprites_exist(events, '711 Snowbriar Pokémon Center')
    P6A._check_ruby_syntax(events, '711 Snowbriar Pokémon Center')

    spec = {
        'id': 711,
        'name': 'Snowbriar Pokémon Center',
        'parent': 710,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': SNOWBRIAR_HEAL_SPOT, 'MapPosition': POS_710},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'snowbriar_nordic_hearth',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 711 Snowbriar Pokémon Center (21x16)')
    print(f'  [711 Snowbriar PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '711.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '711_snowbriar_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6h_frostfang_snowbriar.py (Batch 6H): 711 Snowbriar Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/711.npy')
    return L


# =================================================================================================
# PROOF SHEET 245 RENDERER (100% Portable PRISMFALL_GFX, 4x3 Overviews + 14 Live 1:1 512x384 Viewports!)
# =================================================================================================
def render_proof_245():
    """Compose Proof Sheet 245 (width=1280px): 4x3 full-map overviews + 14 live 1:1 512x384 viewports!"""
    mids = [681, 682, 693, 698, 699, 700, 701, 703, 704, 705, 710, 711]
    titles = {
        681: '681 Prism Falls',
        682: '682 The Royal Chase',
        693: '693 The Briarway',
        698: '698 Hollow Sanctuary',
        699: '699 Meridian Black Site',
        700: "700 The Hart's Run",
        701: '701 The Hoarwood',
        703: '703 Gossamer Heartwood',
        704: '704 Frostfang Pass 1F',
        705: '705 Frostfang Pass 2F',
        710: '710 Snowbriar',
        711: '711 Snowbriar PC',
    }
    rendered = {mid: P6FC._render_live_map(mid) for mid in mids}

    viewports = [
        (681, 62, 42, '681 Prism Falls - Three Animated Cascades & Bridges (62, 42)'),
        (681, 62, 60, '681 Prism Falls - Behind-the-Falls Shelf & BLASTOISINITE (62, 60)'),
        (682, 44, 37, '682 The Royal Chase - Melia & Togekiss Fishpond Copse (44, 37)'),
        (682, 20, 17, '682 The Royal Chase - Ruined Lodge, SCEPTILITE & Gerald (20, 17)'),
        (693, 36, 12, '693 The Briarway - Kingsgate Approach & Clipped Hedges (36, 12)'),
        (698, 28, 17, '698 Hollow Sanctuary - Elder Root Dais & Brother Wick (28, 17)'),
        (699, 29, 28, '699 Meridian Black Site - BFS 3-Bus Security Hub & Laser Gate (29, 28)'),
        (699, 29, 13, '699 Meridian Black Site - Type: Null Cradle Chamber (29, 13)'),
        (700, 68, 26, "700 The Hart's Run - Carved Chalk White Hart & Juno (68, 26)"),
        (701, 56, 19, '701 The Hoarwood - Frost-Giant Pine & ABOMASITE (56, 19)'),
        (703, 38, 19, '703 Gossamer Heartwood - Great Sap Tree & Old Pincer (38, 19)'),
        (704, 32, 30, '704 Frostfang Pass 1F - Multi-Tier Glacial Switchbacks (32, 30)'),
        (705, 27, 13, '705 Frostfang Pass 2F - Exact cx=27 Summit & Bryn Ch11 (27, 13)'),
        (710, 34, 17, '710 Snowbriar - PC Terrace, Elder Pine & Royal Lodge (34, 17)'),
        (710, 41, 30, '710 Snowbriar - Hearth-Bonfire, Juno & Sled Square (41, 30)'),
        (711, 10, 10, '711 Snowbriar PC - Exact 512x384 Arrival (10, 10, 0px Void)'),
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
              'POKEMON PRISMFALL - ACT III BATCH 6H: ELOWEN ROYAL WAY, BLACK SITE, FROSTFANG & SNOWBRIAR (423 -> 435 CERTIFIED)',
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

    os.makedirs(os.path.dirname(PROOF_245_PATH), exist_ok=True)
    canvas.save(PROOF_245_PATH, optimize=True)
    print(f'  -> Saved Proof 245 ({CW}x{CH}px) to {PROOF_245_PATH}')
    return PROOF_245_PATH


def build_all():
    print('=== Building Batch 6H Part C: Frostfang Pass 1F/2F, Snowbriar & Snowbriar PC (704, 705, 710, 711) ===')
    out = {}
    out[704] = build_704()
    out[705] = build_705()
    out[710] = build_710()
    out[711] = build_711()
    print('=== Part C COMPLETE (4/4 Frostfang & Snowbriar maps built & verified!) ===')
    return out


if __name__ == '__main__':
    if '--proof' in sys.argv:
        render_proof_245()
    else:
        build_all()
