#!/usr/bin/env python3
"""mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py — Act III/IV Batch 6J (Part B):
Widdershins Walk, Kingsmead, The Obsidian Barrows & Spinefall Gorge
(4 Grand v2 Maps: 755 Widdershins Walk, 756 Kingsmead, 760 The Obsidian Barrows, 761 Spinefall Gorge).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 755 Widdershins Walk (100x56, TS 60 PF Rejuv Lumen, Counter-Clockwise Antumbra Colonnade, :INVERSE):
      * EXACT INBOUND LANDINGS from BOTH built neighbors:
          - `743 Antumbra Threshold`          -> `(34, 52, up)` spotless!
          - `340 Lucent - Athenaeum Quarter`  -> `(97, 40, left)` spotless!
      * LIVE South Gate `(32..36, 55)` -> `743 (38, 2, down)`!
      * LIVE East Gate `(99, 38..42)`  -> `340 (2, 24, right)`!
      * Towering 5–6 row Antumbra marble-and-obsidian sky-cliffs (`lmw5_j6`, `lmw6_j6`) over deep twilight
        mirror-void (`lm_deep0..5`), reversed-shadow `nr_col` colonnade promenade, suspended skybridges
        casting `depthkit` shadows, Canon Secret Widdershins Sundial Court (`S873`: "Turn sunwise three times
        and the road is not there"), `Followers/CHANDELURE` & `MALAMAR`, and ALL 3 verified PBS trainers
        (`Umbra`, `Gloam`, `Lucasta`)!
  - 756 Kingsmead (74x90, TS 53 PF Rejuv Wild, Royal Elowen Meadowland Under the Glassfall Scar, :MEADOW):
      * EXACT INBOUND LANDINGS from ALL THREE built neighbors:
          - `594 Wallshadow Row`        -> `(55, 86, up)` spotless!
          - `603 The Highwold`          -> `(70, 28, left)` spotless!
          - `752 The Looking-Glass Wood`-> `(2, 45, right)` spotless!
      * LIVE South Gate `(53..57, 89)` -> `594 (43, 3, down)`!
      * LIVE East Gate `(73, 26..30)`  -> `603 (2, 40, right)`!
      * LIVE West Gate `(0, 43..47)`   -> `752 (81, 32, left)`!
      * 5-row Crownwall cliff face studded with the glittering **Glassfall Scar** (`cr_clear_t`, `cr_blue_t`,
        `cr_pink_t`), ruined royal stud stables & stone paddocks (`Followers/RAPIDASH` & `PONYTA`), Horse-Fair
        Paddock Racing Errand (`S875`), Canon Secret Eternal Farrier's Forge (`S874`), meadow brook with timber
        bridges casting `depthkit` shadows, 3–4 row overlapping canopy walls (ZERO `nt_stump_big`!), and
        ALL 4 verified PBS trainers (`Hugh`, `Jeb`, `Arabella`, `Merrin`)!
  - 760 The Obsidian Barrows (88x58, TS 60 PF Rejuv Lumen, Volcanic-Glass Necropolis Ridge, :INVERSE):
      * EXACT INBOUND LANDING from built `770_vigil.yaml`: `(34, 52, up)` spotless!
      * LIVE South Grave-Glass Portal `(32..36, 57)` -> `770 Vigil (37, 13, down)`!
      * LIVE East Gorge Trailhead `(87, 26..30)` <-> `761 Spinefall Gorge (3, 76, right)`!
      * 5–6 row jagged obsidian basalt cliffs (`lmw5_j6`, `lmw6_j6`) overlooking an inverted sky-desert chasm
        (`lm_deep0..5` + floating inverted desert plinths!), monumental Obsidian Tomb-Mirror Cairns (`gt_gate4`,
        `gt_tower`, `gl_graves`, `nr_col`, `cr_purple_t`, `fw_brazier`), Canon Sidequest `AN_SHADOWS_UP`
        ("Shadows Fall Upward", `S877`, `ELEMENTALSEED` x2!), Canon Secret Mirror-With-No-Tomb (`S876`), wild
        Inverse grass (`[760]`), and `Followers/GOLURK`, `HOUNDSTONE`, `RUNERIGUS`, `ABSOL`!
  - 761 Spinefall Gorge (72x90, TS 60 PF Rejuv Lumen, Sheer 5–6 Row Ossarian Canyon & Fossil Waterfall, :DESERT):
      * LIVE West Barrows Descent `(0, 74..78)` <-> `760 The Obsidian Barrows (84, 28, left)`!
      * LIVE East Crystal Cave Mouth `(58..60, 40)` <-> `764 Geode Hollow 1F (24, 44, up)`!
      * Guarded North Vertebrae Ascent `(34..38, 0)` -> `773 The Vertebrae (32, 114, up)` (live when built!)
      * Dramatic **5–6 row sheer canyon cliffs (`sdc6_j6`, `rw5_j6`)** plunging to a deep canyon river spanned
        by **3 dramatic suspension & stone bridges** casting `depthkit` water shadows (0 walkable water!),
        monumental **Spinefall Fossil-Vertebrae Waterfall** (`RJ Waterfall` + `fw_fall` + pale rib-arches),
        Canon Secret Dry Cave Behind the Fall (`S878`, `Followers/TYRUNT` & `ARCHEN` -> `OLDAMBER` + `HARDSTONE`!),
        crystal-framed Geode Hollow portal, Surveyor's free-heal camp, and wild canyon grass (`[761]`)!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py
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
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6f_ossaria_highlands as P6FA
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _scatter_canopy_accents,
)
from batch6h_elowen_royal_way import (
    _clear_pads_safe, _verify_no_walkable_water,
)
from batch6i_isenmar_bride_whalebone import (
    _trainer_ev, _assert_no_stump_big, _restore_brazier_flames,
)

TID_WILD = 53    # 756 Kingsmead
TID_LUMEN = 60   # 755 Widdershins Walk, 760 The Obsidian Barrows, 761 Spinefall Gorge

POS_755 = [0, 26, 16]
POS_756 = [0, 12, 7]
POS_760 = [0, 20, 4]
POS_761 = [0, 22, 4]

# Local Batch 6J Part B Switches (strictly >= S873 — verified 0 collisions repo-wide!)
S_SUNWISE_SECRET_755 = 873    # 755 Widdershins Walk: Turn sunwise three times sundial secret cache
S_FARRIER_FORGE_756 = 874     # 756 Kingsmead: Untended eternal farrier's forge secret
S_HORSE_FAIR_756 = 875        # 756 Kingsmead: Horse-fair paddock racing errand completed
S_EMPTY_MIRROR_760 = 876      # 760 The Obsidian Barrows: Secret mirror with no tomb behind it
S_SHADOWS_UP_760 = 877        # 760 The Obsidian Barrows: AN_SHADOWS_UP ("Shadows Fall Upward") sidequest
S_BEHIND_FALL_761 = 878       # 761 Spinefall Gorge: Secret dry cave behind the fossil waterfall

# Register Prismfall v2 5- and 6-row tall cliff kits for Batch 6J Part B
if 'lmw5_j6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_j6')
if 'lmw6_j6' not in K.KITS and 'lmw' in K.KITS:
    DK.extend_cliff_rows('lmw', total_rows=6, register_as='lmw6_j6')
if 'sh5_j6' not in K.KITS and 'sh' in K.KITS:
    DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_j6')
if 'rw5_j6' not in K.KITS and 'rw' in K.KITS:
    _rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_j6')
    _rw5['vines'] = None
if 'sdc5_j6' not in K.KITS and 'sdc' in K.KITS:
    DK.extend_cliff_rows('sdc', total_rows=5, register_as='sdc5_j6')
if 'sdc6_j6' not in K.KITS and 'sdc' in K.KITS:
    DK.extend_cliff_rows('sdc', total_rows=6, register_as='sdc6_j6')


# =================================================================================================
# 6. MAP 755 — WIDDERSHINS WALK (100x56, TS 60 PF Rejuv Lumen, Counter-Clockwise Colonnade, :INVERSE)
#    EXACT INBOUND WARPS:
#      - 743 Antumbra Threshold (36..40, 0)         -> 755 (34, 52, up)
#      - 340 Lucent - Athenaeum Quarter (0, 23..25) -> 755 (97, 40, left)
# =================================================================================================
def build_755():
    """Widdershins Walk: 100x56 dramatic counter-clockwise Antumbra sky-colonnade!
    EXACT inbound parity with BOTH `743 -> (34, 52, up)` AND `340 -> (97, 40, left)` spotless!
    Sculpted with 5–6 row Antumbra marble-and-obsidian cliffs (`lmw5_j6`, `lmw6_j6`) suspended over
    deep twilight mirror-void (`lm_deep0..5`), sweeping colonnades of `nr_col` pillars whose shadows
    fall toward the light, iron-and-marble skybridges casting `depthkit` shadows, Canon Secret
    Widdershins Sundial Court (`S873`), eerie `Followers/CHANDELURE` & `MALAMAR`, and ALL 3 verified
    PBS trainers (`Umbra`, `Gloam`, `Lucasta`)!"""
    W, H = 100, 56
    rng = random.Random(75501)
    kdict = {1: 'lmw5_j6', 2: 'lmw5_j6', 3: 'lmw6_j6', 'default': 'lmw5_j6'}
    m = K.RMap(W, H, TID_LUMEN, seed=75501, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Counter-Clockwise (Widdershins!) 4-Terrace Colonnade Arc Over Mirror-Void! ---
    # Player enters South from `743` at `(34, 52)` -> sweeps EAST -> NORTH -> WEST -> SOUTH -> EAST
    # (or directly across the grand upper colonnade loop!) toward East Lucent Gate at `(97, 40)`!
    m.ht[:] = 0
    # Terrace A (South Threshold Arrival Pier, `ht=2`, x=20..48, y=38..56 — encloses `(34, 52)`!)
    m.ht[38:56, 20:49] = 2
    m.ht[38:41, 20:24] = 0; m.ht[38:41, 45:49] = 0

    # Terrace B (NW Widdershins Sundial Sanctuary, `ht=2`, x=6..36, y=10..30 — Secret `S873`!)
    m.ht[10:31, 6:37] = 2
    m.ht[10:13, 6:10] = 0; m.ht[28:31, 6:10] = 0
    m.ht[10:13, 33:37] = 0; m.ht[28:31, 33:37] = 0

    # Terrace C (North-Central High Reversed-Shadow Colonnade, `ht=3`, x=42..80, y=5..24!)
    m.ht[5:25, 42:81] = 3
    m.ht[5:8, 42:46] = 0; m.ht[5:8, 77:81] = 0
    m.ht[22:25, 42:46] = 0; m.ht[22:25, 77:81] = 0

    # Mid-East Landing Platform (`ht=2`, x=54..80, y=25..34) receiving the 6-row Grand Colonnade Stair!
    m.ht[25:35, 54:81] = 2
    # Terrace D (East Lucent Approach Promenade, `ht=2`, x=66..100, y=31..50 — encloses `(97, 40)`!)
    m.ht[31:51, 66:100] = 2
    m.ht[48:51, 66:70] = 0

    # Monumental 6-Row Grand Colonnade Stair descending from North Colonnade (`ht=3`, ylip=24 -> lands y=30!)
    m.stairs(60, 24, w=5, n=6)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Antumbra Obsidian & Silver-Marble Paving over Mirror-Void (`lm_deep0..5`)!
    deeps = [P1('lm_deep%d' % i) for i in range(6)]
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
            elif h == 3:
                on_c = (12 <= y <= 18) or (59 <= x <= 65 and y >= 14)
                m.L[0, y, x] = t_plaza[(x + y) % 2] if on_c else t_pave[(x * 3 + y * 5) % 8]
                m.L[1, y, x] = 0
            else:
                on_walk = (
                    (31 <= x <= 37 and 38 <= y <= 55) or
                    (24 <= x <= 48 and 42 <= y <= 47) or
                    (16 <= x <= 36 and 16 <= y <= 23) or
                    (58 <= x <= 74 and 29 <= y <= 44) or
                    (66 <= x <= 99 and 37 <= y <= 43)
                )
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if on_walk else t_iron[(x * 5 + y * 3) % 4]
                m.L[1, y, x] = 0

    # --- 2. Three Sweeping Suspended Antumbra Skybridges! ---
    bridges = [
        # South Arrival Terrace -> NW Sundial Sanctuary (`x=25..29, y=29..39`)
        P6A._paint_bridge_v(m, 25, 29, 29, 39, style='grate'),
        # NW Sundial Sanctuary -> North-Central High Colonnade? Wait: Terrace B is ht=2, Terrace C is ht=3 —
        # Keep Terrace B connected to Mid-East Landing (`ht=2`) AND directly connect South Arrival -> East Lucent!
        # Let's bridge South Arrival (`ht=2`) <-> East Lucent (`ht=2`) via `(47..67, 42..46)` AND
        # bridge NW Sundial (`ht=2`, y=18..22) <-> North-Central stair landing? Wait: bridge same-height `ht=2` -> `ht=2`!
        # Even better: add a 5-row grand stair from NW Sundial (`ht=2`) up to North Colonnade (`ht=3`) OR link Terrace B -> Mid-East (`ht=2`)!
        P6A._paint_bridge_h(m, 47, 67, 42, 46, style='grate'),
        # Mid-West-to-East Upper Mirror Bridge (`x=35..55, y=26..29` linking NW Sundial -> Mid-East Landing!)
        P6A._paint_bridge_h(m, 35, 55, 26, 29, style='grate'),
    ]

    # --- 3. Wild Inverse Twilight Grass Pockets (`K.SH_TALL`!) ---
    grass_rects = [
        (21, 48, 29, 53), (39, 48, 46, 53),
        (9, 13, 15, 25), (46, 8, 56, 12), (66, 8, 76, 12),
        (74, 44, 86, 48),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)

    # --- 4. Hero Setpieces: Reversed-Shadow Colonnade Pillars, Sundial Court & Mirror Arches! ---
    bldgs = []
    # Monumental South & East Antumbra Gateways (`gt_gate4` / `pf_chalkarch`)
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 31, 47, solid=False, top_rows=4)
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 87, 36, solid=False, top_rows=4)
    # Central Sundial Crest & Reversed-Shadow Shrine (`lm_sun` + `pf_shrine` on NW Terrace!)
    P6A._stamp_into(m, W, H, 'lm_sun', 19, 17, solid=False, copy_l0=True)
    # Grand Colonnade of `nr_col` Pillars lining the North High Promenade & East Approach!
    for cx_ in (46, 51, 56, 68, 73, 78):
        P6A._stamp_into(m, W, H, 'nr_col', cx_, 11, solid=True, top_rows=1)
        P6A._stamp_into(m, W, H, 'nr_col', cx_, 19, solid=True, top_rows=1)
    for cx_ in (74, 80, 86, 92):
        P6A._stamp_into(m, W, H, 'nr_col', cx_, 35, solid=True, top_rows=1)
        P6A._stamp_into(m, W, H, 'nr_col', cx_, 43, solid=True, top_rows=1)

    # Floating Distant Mirror-Towers suspended in the void (`ht == 0`) for Antumbra skyline depth!
    for px, py in ((10, 42), (52, 50), (88, 12), (42, 33)):
        P6A._stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2, record_bldg=bldgs)

    brazier_coords = [(31, 51), (37, 51), (59, 31), (65, 31), (94, 37), (94, 43)]
    for nm, px, py in (
        ('pf_roadstone', 21, 18),       # Widdershins Sundial Obelisk (Secret `S873`, base 21,19!)
        ('cr_purple_t', 18, 15), ('cr_purple_t', 24, 15),
        ('cr_clear_t', 47, 15), ('cr_clear_t', 76, 15),
        ('lm_arclamp', 30, 42), ('lm_arclamp', 40, 42),
        ('lm_arclamp', 62, 13), ('lm_arclamp', 71, 37),
        ('pf_lantern', 24, 38), ('pf_lantern', 30, 38),
        ('pf_lantern', 46, 41), ('pf_lantern', 68, 41),
        ('pf_signpost', 38, 50),        # South Threshold Arrival Sign (base 38,51!)
        ('pf_signpost', 24, 21),        # Sundial Court Sign (base 24,22!)
        ('pf_signpost', 92, 37),        # East Lucent Colonnade Sign (base 92,38!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (34, 52), (34, 55), (97, 40), (99, 40),
        (27, 39), (27, 29), (47, 44), (67, 44), (35, 27), (55, 27),
        (62, 30), (62, 23), (21, 20),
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
    print(f'  [755 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact 743 & 340 Warps, Sunwise Secret & ALL 3 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Gate to Antumbra Threshold', [(x, 55) for x in range(32, 37)], 743, 38, 2, 'down', se='Door enter')
    P6A._warp_strip(E, 'East Colonnade Gate to Lucent', [(99, y) for y in range(38, 43)], 340, 2, 24, 'right', se='Door enter')

    # CANON SECRET (`ROUTES.yaml`, `S873`): "Turn sunwise three times and the road is not there."
    dial_rb = (
        f'if $game_switches[{S_SUNWISE_SECRET_755}]\n'
        '  pbMessage(_INTL("THE WIDDERSHINS SUNDIAL — Its gnomon casts a pale shadow straight toward the lantern-sun. You already claimed what waited beneath the vanished step."))\n'
        'else\n'
        '  pbMessage(_INTL("Carved around the marble sundial in backwards script: \'WALK AGAINST THE SUN. TURN SUNWISE THREE TIMES AND THE ROAD IS NOT THERE.\'"))\n'
        '  if pbConfirmMessage(_INTL("Step slowly around the dial sunwise — once, twice, three times?"))\n'
        '    pbSEPlay("Teleport", 85, 100) rescue pbSEPlay("Item get", 85, 100)\n'
        '    pbMessage(_INTL("On the third turn, the colonnade vanishes for a heartbeat — leaving a velvet Spell Tag and Dusk Stone floating in the reversed shadow!"))\n'
        '    pbReceiveItem(:SPELLTAG)\n'
        '    pbReceiveItem(:DUSKSTONE)\n'
        f'    $game_switches[{S_SUNWISE_SECRET_755}] = true\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Widdershins Sundial Obelisk', 'at': [21, 19],
              'pages': [{'trigger': 'action', 'commands': [{'script': dial_rb}]}]})

    # ALL 3 VERIFIED PBS TRAINERS (`pbs/trainers.txt: # Map 755 Widdershins Walk`)!
    E.append(_trainer_ev(
        'Shadow-Channeler Umbra', (42, 44), 'trainer_CHANNELER', 'left',
        'CHANNELER', 'Umbra',
        'Look at your feet — your shadow points straight into the streetlamp! Under Inverse light, weakness flips into strength!',
        'The shadows fall toward the light here. Mine fell on its face.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Twilight Burglar Gloam', (62, 16), 'trainer_BURGLAR', 'down',
        'BURGLAR', 'Gloam',
        'Best hiding spot in Antumbra is right in front of a lamp, where the dark pools on the wrong side! Hand over a battle!',
        'Easy to hide where the dark\'s on the wrong side. Hard to win.',
        field='INVERSE', sight=3,
    ))
    E.append(_trainer_ev(
        'Colonnade Ace Lucasta', (83, 40), 'trainer_COOLTRAINER_F', 'left',
        'COOLTRAINER_F', 'Lucasta',
        'Lucent\'s glass towers glow straight ahead! Before you step under its lamps, prove you can fight with every type turned upside-down!',
        'Lucent\'s lamps are ahead. Don\'t look at your reflection twice.',
        field='INVERSE', sight=3,
    ))

    # Antumbra NPCs, Followers, Signs & Collectibles
    E.append(P6A._npc('Veiled Synod Wayfarer', (30, 44), 'trainer_CANTOR', 'right', [
        'Wayfarer: Walk widdershins — counter-clockwise — and the road carries you softly into Lucent. Here behind the Glass, even the sun agrees.',
    ]))
    E.append(P6A._follower('Colonnade Chandelure', (53, 15), 'CHANDELURE', 'down',
                           'A silent Chandelure drifts between the marble columns, its violet flame casting an upward-pointing shadow!'))
    E.append(P6A._follower('Sundial Malamar', (18, 22), 'MALAMAR', 'right',
                           'A floating Malamar watches the reversed gnomon with calm amusement.'))
    E.append(P6A._sign('Widdershins South Sign', (38, 51),
                       "WIDDERSHINS WALK (Antumbra, :INVERSE).\n↓ Antumbra Threshold (743) · → Lucent Athenaeum Quarter (340) · ↖ Sundial Court"))
    E.append(P6A._sign('Sundial Court Plaque', (24, 22),
                       "THE REVERSED COLONNADE — 'Every shadow falls toward the lamp that casts it. Do not trust the direction you came from.'"))
    E.append(P6A._sign('Lucent East Gate Sign', (92, 38),
                       "EAST → LUCENT, ATHENAEUM QUARTER (340).\n'Welcome to the City Behind the Glass. Keep your reflection in sight.'"))
    E.append(P6A._item_ball((72, 15), 'SHADOWMAIL' if False else 'CLEANSETAG'))
    E.append(P6A._item_ball((14, 24), 'MAXREVIVE'))
    E.append(P6A._hidden_item((62, 34), 'TWISTEDSPOON'))

    P6A._seal_cells(Lr, TID_LUMEN, [(38, 51), (24, 22), (92, 38), (21, 19)] + brazier_coords)
    _assert_no_stump_big(Lr, '755 Widdershins Walk')
    _verify_no_walkable_water(Lr, TID_LUMEN, '755 Widdershins Walk')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(34, 52), label='755 Widdershins Walk',
        check_rubric=False, outdoor=True,
        must_be_clear=[(34, 52), (34, 55), (97, 40), (99, 40), (21, 20), (62, 30), (62, 23)],
    )

    spec = {
        'id': 755,
        'name': 'Widdershins Walk',
        'parent': 340,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'field': 'INVERSE',
        'tone': [-22, -16, 18, 24],
        'fog': {'name': 'prismfall_glass', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': -2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_755,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(755, Lr, spec, '755_widdershins_walk.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py (Batch 6J): 755 Widdershins Walk (100x56, TS 60, <-> 743 & 340, 3 PBS trainers).\n')
    return Lr


# =================================================================================================
# 7. MAP 756 — KINGSMEAD (74x90, TS 53 PF Rejuv Wild, Royal Elowen Meadowland, :MEADOW)
#    EXACT INBOUND WARPS (ALL THREE BUILT NEIGHBORS!):
#      - 594 Wallshadow Row (42..45, 1)      -> 756 (55, 86, up)
#      - 603 The Highwold (0, 38..42)        -> 756 (70, 28, left)
#      - 752 Looking-Glass Wood (83, 30..34) -> 756 (2, 45, right)
# =================================================================================================
def build_756():
    """Kingsmead: 74x90 royal Elowen meadowland beneath the Crownwall's north-west face!
    EXACT inbound parity with ALL THREE built neighbors: `594 -> (55, 86)`, `603 -> (70, 28)`, `752 -> (2, 45)`!
    Features a monumental 5-row Crownwall cliff buttress glittering with the **Glassfall Scar** (`cr_clear_t`,
    `cr_blue_t`, `cr_pink_t`), the royal stud's ruined stables & stone paddocks (`Followers/RAPIDASH` & `PONYTA`),
    the Horse-Fair Paddock Ground & Racing Errand (`S875`), Canon Secret Eternal Farrier's Forge (`S874`),
    meadow brook spanned by timber bridges casting `depthkit` shadows, 3–4 row deep overlapping woodland borders
    (ZERO `nt_stump_big`!), and ALL 4 verified PBS trainers (`Hugh`, `Jeb`, `Arabella`, `Merrin`)!"""
    W, H = 74, 90
    rng = random.Random(75601)
    kdict = {1: 'sh5_j6', 2: 'rw5_j6', 3: 'sh5_j6', 'default': 'sh5_j6'}
    m = K.RMap(W, H, TID_WILD, seed=75601, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Dirt', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'g': ('Gravel(G)', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Royal Meadowland & Crownwall Glassfall Scar Buttress (5-Row Cliffs!) ---
    m.ht[:] = 1
    # High Crownwall SE/South-Central Glassfall Scar Ridge (`ht=2`, y=56..74, x=14..47 — overlooks the royal paddocks!)
    # Keeps South Wallshadow Road (`x=51..60, y=50..89`) cleanly on `ht=1` for seamless `(55, 86)` arrival!
    m.ht[56:74, 14:48] = 2
    m.ht[70:74, 14:20] = 1
    m.ht[70:74, 42:48] = 1
    # Elevated North Royal Stud & Stable Terrace (`ht=2`, y=8..25, x=12..56)
    m.ht[8:26, 12:57] = 2
    m.ht[22:26, 12:18] = 1
    m.ht[22:26, 51:57] = 1
    # Far North Crownwall Face (`ht=3`, y=0..9, x=0..64 — directly north of Paddock Keeper (38, 31) for Ch13 pan!)
    m.ht[0:10, 0:64] = 3

    # Twin 5-Row Grand Meadow Stone Staircases!
    m.stairs(31, 25, w=5, n=5, c='g')    # North Stud-Terrace Stair (`ht=2 -> ht=1`, lands y=30!)
    m.stairs(29, 73, w=5, n=5, c='g')    # South Glassfall Scar Overlook Stair (`ht=2 -> ht=1`, lands y=78!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Clear Royal Meadow Brook (`Still water`, 0 walkable water!) ---
    brook = np.zeros((H, W), dtype=bool)
    for y in range(36, 56):
        cx = int(46 + 2 * np.sin(y / 4.0))
        brook[y, cx - 1:cx + 2] = True
    # Horse-watering pond in the east paddock (`x=50..59, y=38..45`)
    brook[38:46, 50:60] = True
    brook[38:40, 50:52] = False; brook[44:46, 58:60] = False
    brook &= (~m.cliff) & (m.ht == 1)
    P6A._paint_auto_mask(m, brook, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[brook] = 0

    # --- 3. Crown Road, Horse-Fair Oval Track & Royal Stud Lanes ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[43:90, 53:58] = True          # South Wallshadow Crown Road (`(55, 86)` & `(55, 89)` spotless!)
    road_mask[26:31, 31:74] = True          # East Highwold Crown Road (`(70, 28)` & `(73, 28)` spotless!)
    road_mask[26:48, 53:58] = True          # East-South Crown Road Connector (bypassing pond west/east!)
    road_mask[26:52, 62:67] = True          # East Paddock Bypass Lane around Watering Pond!
    road_mask[43:48, 0:46] = True           # West Looking-Glass Crown Road (`(2, 45)` & `(0, 45)` spotless!)
    road_mask[47:52, 42:67] = True          # Cross-Brook Bridge Road linking West & South Crown Roads!
    # Horse-Fair Oval Racing Circuit (`x=14..38, y=31..49`)!
    road_mask[31:35, 14:38] = True
    road_mask[45:49, 14:38] = True
    road_mask[31:49, 14:18] = True
    road_mask[31:49, 34:38] = True
    # North Stud Terrace Courtyard (`x=18..50, y=15..25`) & Stair
    road_mask[15:32, 31:36] = True
    road_mask[15:21, 18:50] = True
    # South Glassfall Scar Overlook Terrace & Stair
    road_mask[60:84, 29:34] = True
    road_mask[79:84, 29:58] = True
    road_mask[60:68, 20:43] = True

    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    dirt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                if 14 <= x <= 38 and 31 <= y <= 49:
                    m.L[0, y, x] = dirt_t    # Packed clay-dirt Horse-Fair racing track!
                elif 20 <= x <= 43 and 60 <= y <= 68:
                    m.L[0, y, x] = plaza[(x + y) % 2]   # Glassfall Scar Memorial Overlook
                else:
                    m.L[0, y, x] = grv_t
                m.L[1, y, x] = 0

    # Timber Bridge spanning the Royal Meadow Brook (`x=43..50, y=47..50`)!
    bridges = [
        P6A._paint_bridge_h(m, 43, 50, 47, 50, style='fw'),
    ]

    # --- 4. Lush Elowen Meadow Tall-Grass Paddocks (`K.SH_TALL`!) ---
    grass_rects = [
        (19, 36, 32, 43),          # Inside the Horse-Fair oval infield!
        (6, 51, 16, 62), (6, 30, 12, 41),
        (59, 54, 68, 68), (59, 71, 68, 82),
        (14, 79, 27, 85), (38, 79, 49, 85),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    # --- 5. Hero Setpieces: Glassfall Scar, Royal Stud Stables, Eternal Farrier's Forge & Horse-Fair! ---
    bldgs = []
    # North Terrace: Royal Stud's Ruined Stables (`wb_long` + `sh_cot` + `nr_ruin`!)
    P6A._stamp_into(m, W, H, 'wb_long', 20, 10, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_cot', 40, 10, solid=True, top_rows=2, record_bldg=bldgs)
    # Horse-Fair Pavilion Tent beside the oval paddock
    P6A._stamp_into(m, W, H, 'gl_shed', 39, 32, solid=True, top_rows=2, record_bldg=bldgs)

    # THE GLASSFALL SCAR — glittering crystal glass veins slashing across BOTH the South overlook (`ht=2`) AND the North Crownwall face (`ht=3`, directly north of Paddock Keeper (38, 31)!)
    plaza_w = [P1('lm_plaza0'), P1('lm_plaza1')]
    for cy in range(2, 9):
        for cx in range(26, 52):
            if not m.cliff[cy, cx]:
                m.L[0, cy, cx] = plaza_w[(cx + cy) % 2]
    for gx, gy, gnm in (
        (20, 58, 'cr_clear_t'), (23, 57, 'cr_blue_t'), (26, 59, 'cr_pink_t'),
        (31, 57, 'cr_clear_t'), (35, 58, 'cr_blue_t'), (39, 57, 'cr_pink_t'),
        (42, 59, 'cr_clear_t'), (22, 65, 'cr_clear_e'), (40, 65, 'cr_blue_e'),
        # North Crownwall Face Glittering Glassfall Scar Patch (directly framed by Ch13 north camera pan!)
        (32, 4, 'cr_clear_t'), (35, 3, 'cr_blue_t'), (38, 4, 'cr_clear_t'),
        (41, 3, 'cr_pink_t'), (44, 4, 'cr_clear_t'), (36, 6, 'cr_clear_e'), (40, 6, 'cr_blue_e'),
    ):
        P6A._stamp_into(m, W, H, gnm, gx, gy, solid=True, top_rows=1)

    # Eternal Farrier's Forge (Canon Secret `S874` tucked behind the ruined stables at `(16, 17)`!)
    brazier_coords = [(16, 17), (18, 17), (28, 64), (34, 64)]
    for nm, px, py in (
        ('nr_ruin', 15, 13), ('nr_ruin', 32, 11),
        ('pf_hayrick', 28, 18), ('pf_hayrick', 49, 17), ('pf_hayrick', 22, 40),
        ('fw_ban_e', 16, 30), ('fw_ban_e', 25, 30), ('fw_ban_e', 35, 30),
        ('fw_ban_e', 16, 49), ('fw_ban_e', 25, 49), ('fw_ban_e', 35, 49),
        ('pf_roadstone', 31, 61),       # Glassfall Scar Memorial Stele (base 31,62!)
        ('pf_lantern', 52, 84), ('pf_lantern', 58, 84),
        ('pf_lantern', 67, 26), ('pf_lantern', 67, 31),
        ('pf_lantern', 5, 43), ('pf_lantern', 5, 48),
        ('pf_signpost', 51, 83),        # South Wallshadow Sign (base 51,84!)
        ('pf_signpost', 66, 25),        # East Highwold Sign (base 66,26!)
        ('pf_signpost', 6, 42),         # West Looking-Glass Sign (base 6,43!)
        ('pf_signpost', 39, 39),        # Horse-Fair Ground Sign (base 39,40!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # --- 6. Dense 3–4 Row Overlapping Elowen Oak & Blossom Canopy Perimeter (ZERO `nt_stump_big`!) ---
    canopy = np.ones((H, W), dtype=bool)
    for x0, y0, x1, y1 in (
        (25, 0, 53, 12),      # Clear North Crownwall White Wall & Glittering Glassfall Scar Vista!
        (10, 12, 58, 25),     # North Royal Stud Terrace
        (6, 27, 68, 54),      # Central Horse-Fair Meadow & Brook
        (18, 58, 46, 72),     # Glassfall Scar Overlook
        (12, 75, 68, 87),     # South Crown Road & Meadow
    ):
        canopy[y0:y1, x0:x1] = False
    canopy[82:90, 51:60] = False
    canopy[24:33, 66:74] = False
    canopy[41:50, 0:10] = False
    canopy &= (~road_mask) & (~grass_mask) & (~m.cliff) & (~brook) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy, rng, trees=('tr_oak', 'tr_oak2', 'nt_olive', 'nt_blossom', 'pf_g_tree4'), step_x=2, step_y=2)

    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~canopy) & (~brook) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('tr_oak', 'nt_blossom', 'nt_azalea0', 'nt_azalea1'), count=55)

    for y in range(6, H - 3):
        for x in range(4, W - 3):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road_mask[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.16:
                    m.L[1, y, x] = P1(rng.choice(('gr_clover0', 'gr_clover1', 'gr_tuft0', 'gr_tuft1', 'nt_fern0')))

    Lr = RC.resolve(m.L, TID_WILD).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (55, 86), (55, 89), (70, 28), (73, 28), (2, 45), (0, 45),
        (33, 30), (33, 24), (31, 78), (31, 72), (43, 48), (50, 48),
        (17, 18), (31, 63),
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
    print(f'  [756 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 7. Events: ALL 3 Exact Neighbor Warps, Glassfall Scar, Forge Secret, Horse-Fair & ALL 4 PBS Trainers! ---
    E = []
    P6A._warp_strip(E, 'South Crown Road to Wallshadow Row', [(x, 89) for x in range(53, 58)], 594, 43, 3, 'down', se='Door exit')
    P6A._warp_strip(E, 'East Crown Road to The Highwold', [(73, y) for y in range(26, 31)], 603, 2, 40, 'right', se='Door exit')
    P6A._warp_strip(E, 'West Road to Looking-Glass Wood', [(0, y) for y in range(43, 48)], 752, 81, 32, 'left', se='Door exit')

    # CANON SECRET (`ROUTES.yaml`, `S874`): "The farrier's forge still has a fire in it; nobody tends it."
    forge_rb = (
        f'if $game_switches[{S_FARRIER_FORGE_756}]\n'
        '  pbMessage(_INTL("THE ETERNAL FARRIER\'S FORGE — White-hot coals crackle steadily inside the ruined stone hearth, though no farrier has swung a hammer at Kingsmead in twenty years."))\n'
        'else\n'
        '  pbMessage(_INTL("Behind the collapsed royal stable wall, the old farrier\'s forge burns clean and bright with nobody tending the bellows."))\n'
        '  pbMessage(_INTL("Hanging cool to the touch beside the glowing tongs are a Flame Orb and an Iron Ball forged with Elowen\'s old crown-mark!"))\n'
        '  pbReceiveItem(:FLAMEORB)\n'
        '  pbReceiveItem(:IRONBALL)\n'
        f'  $game_switches[{S_FARRIER_FORGE_756}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': "Eternal Farrier's Forge", 'at': [17, 17],
              'pages': [{'trigger': 'action', 'commands': [{'script': forge_rb}]}]})

    # CANON HORSE-FAIR RACING ERRAND (`ROUTES.yaml`, `S875`)
    fair_rb = (
        f'if $game_switches[{S_HORSE_FAIR_756}]\n'
        '  pbMessage(_INTL("Fair Steward: Finest lap Kingsmead has seen since the royal stud was open! Wear that Silk Scarf with pride."))\n'
        'else\n'
        '  pbMessage(_INTL("Fair Steward: Welcome to Kingsmead Horse-Fair! Every autumn the paddocks still host the Meadow Sprint — care to pace your lead Pokémon around our pennant ring?"))\n'
        '  if pbConfirmMessage(_INTL("Run the Kingsmead Paddock Exhibition Lap?"))\n'
        '    pbSEPlay("Item get", 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      pbWait(0.6)\n'
        '    end\n'
        '    pbMessage(_INTL("The crowd along the stone wall cheers as you and your lead Pokémon tear cleanly round the clay oval under the banners!"))\n'
        '    pbMessage(_INTL("Fair Steward: Record pace! Take the Meadow Winner\'s Silk Scarf and a bit of Royal Stud Charcoal!"))\n'
        '    pbReceiveItem(:SILKSCARF)\n'
        '    pbReceiveItem(:CHARCOAL)\n'
        f'    $game_switches[{S_HORSE_FAIR_756}] = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Kingsmead Horse-Fair Steward', 'at': [37, 37],
        'pages': [{'graphic': {'sprite': 'NPC 18', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': fair_rb}]}],
    })

    # THE GLASSFALL SCAR MEMORIAL STELE (`WALKTHROUGH.md` L2188)
    E.append(P6A._sign('Glassfall Scar Memorial Stele', (31, 62),
                       "THE GLASSFALL SCAR (AF 290) — High along the Crownwall's face, prisms of fixed light glitter where forty souls froze in a single breath.\n(Your scar aches softly as you gaze up at the crystal seam.)"))

    # ALL 4 VERIFIED PBS TRAINERS (`pbs/trainers.txt: # Map 756 Kingsmead`)!
    E.append(_trainer_ev(
        'Royal Stud Tamer Hugh', (34, 18), 'trainer_TAMER', 'down',
        'TAMER', 'Hugh',
        'The roof fell in on Elowen\'s royal stables years ago, kid — but the champion bloodlines still gallop these paddocks! Show me your pace!',
        'The royal stud\'s gone to ruin. The bloodlines haven\'t.',
        field='MEADOW', sight=3,
    ))
    E.append(_trainer_ev(
        'Fairground Gambler Jeb', (25, 47), 'trainer_GAMBLER', 'up',
        'GAMBLER', 'Jeb',
        'Step right up! Three to one says my hand beats any trainer walking in off the Highwold! Care to make it interesting?',
        'Three to one on me. You\'d have cleaned up.',
        field='MEADOW', sight=3,
    ))
    E.append(_trainer_ev(
        'Fairgoer Lady Arabella', (16, 39), 'trainer_LADY', 'right',
        'LADY', 'Arabella',
        'One attends Kingsmead Fair to showcase breeding and poise, darling — certainly not to be outshone by a dusty traveller!',
        'One comes to the fair to be seen. Not like this.',
        field='MEADOW', sight=3,
    ))
    E.append(_trainer_ev(
        'Meadow Breeder Merrin', (55, 63), 'trainer_POKEMONBREEDER', 'left',
        'POKEMONBREEDER', 'Merrin',
        'Every Pokémon in my team was raised in the Queen\'s old pasture colours! Let\'s see if yours can match royal pedigree!',
        'Bred for the Queen\'s colours, every one. The Queen needn\'t hear of this.',
        field='MEADOW', sight=3,
    ))

    # Grazing Royal Stud Followers, Signs & Collectibles
    E.append(P6A._follower('Royal Rapidash', (25, 20), 'RAPIDASH', 'right',
                           'A proud Rapidash trots along the ancient paddock wall, its fiery mane streaming like a royal banner!'))
    E.append(P6A._follower('Paddock Ponyta', (45, 20), 'PONYTA', 'left',
                           'A lively Ponyta kicks up clover tufts beside the old hayricks!'))
    E.append(P6A._sign('Wallshadow South Sign', (51, 84),
                       "KINGSMEAD (Elowen, :MEADOW).\n↓ Wallshadow Row (594) · ↑ Horse-Fair & Royal Stud · → The Highwold (603) · ← Looking-Glass Wood (752)"))
    E.append(P6A._sign('Highwold East Sign', (66, 26),
                       "EAST CROWN ROAD → THE HIGHWOLD (603) & VERDIGRIS (750)."))
    E.append(P6A._sign('Looking-Glass West Sign', (6, 43),
                       "WEST → THE LOOKING-GLASS WOOD (752) & GLASSMERE (753).\nBorderland H ahead — do not chase reflections that walk uphill."))
    E.append(P6A._sign('Horse-Fair Sign', (39, 40),
                       "KINGSMEAD HORSE-FAIR GROUND — Speak with the Steward beside the pavilion to run the Exhibition Lap!"))
    E.append(P6A._item_ball((63, 76), 'SUNSTONE'))
    E.append(P6A._item_ball((23, 66), 'HYPERPOTION'))
    E.append(P6A._hidden_item((46, 17), 'EXPERTBELT'))

    P6A._seal_cells(Lr, TID_WILD, [(51, 84), (66, 26), (6, 43), (39, 40), (31, 62)] + brazier_coords)
    _assert_no_stump_big(Lr, '756 Kingsmead')
    _verify_no_walkable_water(Lr, TID_WILD, '756 Kingsmead')
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(55, 86), label='756 Kingsmead',
        check_rubric=False, outdoor=True,
        must_be_clear=[(55, 86), (55, 89), (70, 28), (73, 28), (2, 45), (0, 45), (33, 30), (31, 78), (17, 18)],
    )

    spec = {
        'id': 756,
        'name': 'Kingsmead',
        'parent': 594,
        'bgm': 'Route 2',
        'map_audio': {'bgm': 'Route - Elowen', 'bgs': ''},
        'field': 'MEADOW',
        'tone': [8, 6, -4, 0],
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_756,
            'BattleBack': 'field',
        },
        'biome': 'city',
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(756, Lr, spec, '756_kingsmead.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py (Batch 6J): 756 Kingsmead (74x90, TS 53, <-> 594, 603 & 752, 4 PBS trainers).\n')
    return Lr


# =================================================================================================
# 8. MAP 760 — THE OBSIDIAN BARROWS (88x58, TS 60 PF Rejuv Lumen, Volcanic Glass Cairn Ridge, :INVERSE)
#    EXACT INBOUND WARP: 770 Vigil (36..39, 11) -> 760 (34, 52, up)
#    LIVE OUTBOUND WARPS:
#      - South Grave-Glass Portal (32..36, 57) -> 770 Vigil (37, 13, down)
#      - East Gorge Trailhead     (87, 26..30) <-> 761 Spinefall Gorge (3, 76, right)
# =================================================================================================
def build_760():
    """The Obsidian Barrows: 88x58 volcanic-glass necropolis ridge of obsidian tomb-mirrors!
    EXACT inbound parity with `770_vigil.yaml` -> `(34, 52, up)` spotless! Features 5–6 row jagged
    obsidian basalt cliffs (`lmw5_j6`, `lmw6_j6`) overlooking an inverted desert sky-chasm (`lm_deep0..5`
    + suspended inverted sandstone plinths!), monumental Obsidian Tomb-Mirror Cairns (`gt_gate4`, `gt_tower`,
    `gl_graves`, `nr_col`, `cr_purple_t`, `fw_brazier`), Canon Sidequest `AN_SHADOWS_UP` ("Shadows Fall
    Upward", `S877`, `ELEMENTALSEED` x2!), Canon Secret Mirror-With-No-Tomb (`S876`), wild Inverse grass
    (`[760]`), and `Followers/GOLURK`, `HOUNDSTONE`, `RUNERIGUS`, `ABSOL`!"""
    W, H = 88, 58
    rng = random.Random(76001)
    kdict = {1: 'lmw5_j6', 2: 'lmw5_j6', 3: 'lmw6_j6', 'default': 'lmw5_j6'}
    m = K.RMap(W, H, TID_LUMEN, seed=76001, water='Still water', kit=kdict)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Multi-Tier Obsidian Cairn Ridge Overlooking the Inverted Desert Sky-Chasm! ---
    m.ht[:] = 0
    # South Grave-Glass Landing & Barrow Forecourt (`ht=2`, x=16..56, y=38..58 — encloses `(34, 52)`!)
    m.ht[38:58, 16:57] = 2
    m.ht[38:41, 16:20] = 0; m.ht[38:41, 53:57] = 0

    # Central Obsidian Tomb-Mirror Necropolis Plateau (`ht=2`, x=24..68, y=17..37)
    m.ht[17:38, 24:69] = 2
    m.ht[17:20, 24:28] = 0; m.ht[17:20, 65:69] = 0

    # NW Freestanding Mirror-With-No-Tomb Promontory (`ht=2`, x=4..18, y=14..34 — Secret `S876`!)
    m.ht[14:35, 4:19] = 2
    m.ht[14:17, 4:7] = 0; m.ht[32:35, 4:7] = 0

    # North Elevated Inverted-Desert Sky-Overlook (`ht=3`, x=34..62, y=3..17 — `AN_SHADOWS_UP` stuck shadow!)
    m.ht[3:18, 34:63] = 3
    m.ht[3:6, 34:38] = 0; m.ht[3:6, 59:63] = 0

    # East Spinefall Gorge Canyon Rim Spur (`ht=2`, x=72..88, y=19..38 — LIVE Exit `(87, 26..30)` -> `761`!)
    m.ht[19:39, 72:88] = 2
    m.ht[19:22, 72:75] = 0; m.ht[36:39, 72:75] = 0

    # Grand 6-Row Obsidian Cairn Staircase climbing to the North Sky-Desert Overlook (`ht=3`, ylip=17 -> lands y=23!)
    m.stairs(46, 17, w=5, n=6)

    m.cls[:] = 'x'
    m.cls[m.ht >= 1] = '.'
    m.cliffs()
    m.paint()

    # Value-Separated Volcanic Glass / Dark Basalt Paving over Deep Chasm (`lm_deep0..5`)!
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
            elif h == 3:
                m.L[0, y, x] = t_plaza[(x + y) % 2] if (42 <= x <= 54 and 7 <= y <= 16) else t_shale[(x * 3 + y * 5) % 4]
                m.L[1, y, x] = 0
            else:
                on_walk = (
                    (31 <= x <= 37 and 36 <= y <= 57) or
                    (28 <= x <= 68 and 26 <= y <= 32) or
                    (45 <= x <= 51 and 22 <= y <= 46) or
                    (72 <= x <= 87 and 26 <= y <= 31) or
                    (8 <= x <= 18 and 22 <= y <= 28)
                )
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if on_walk else t_iron[(x * 5 + y * 3) % 4]
                m.L[1, y, x] = 0

    # --- 2. Obsidian Basalt Bridges Spanning the Inverted-Desert Chasms! ---
    bridges = [
        # NW Mirror-With-No-Tomb Promontory <-> Central Barrow Plateau (`x=17..25, y=24..27`)
        P6A._paint_bridge_h(m, 17, 25, 24, 27, style='grate'),
        # Central Barrow Plateau <-> East Spinefall Gorge Spur (`x=67..73, y=26..30`)
        P6A._paint_bridge_h(m, 67, 73, 26, 30, style='grate'),
    ]

    # --- 3. Wild Inverse Barrow Grass (`K.SH_TALL` triggering `[760]` Land encounters!) ---
    grass_rects = [
        (19, 43, 29, 51), (41, 43, 53, 51),
        (26, 20, 38, 25), (55, 20, 66, 25),
        (36, 7, 42, 13), (54, 7, 60, 13),
        (74, 32, 84, 36),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)

    # --- 4. Hero Setpieces: Obsidian Tomb-Mirrors, Inverted Sky-Desert Plinths & Barrow Cairns! ---
    bldgs = []
    # Central Tomb-Mirror Necropolis Sanctuary & Barrow Graves (`gt_gate4`, `gt_tower`, `gl_graves`)!
    P6A._stamp_into(m, W, H, 'gt_gate4', 29, 39, solid=False, top_rows=4)           # South Grave-Glass Arch!
    P6A._stamp_into(m, W, H, 'gl_graves', 27, 30, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gl_graves', 56, 30, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 41, 9, solid=True, top_rows=3, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'gt_tower', 52, 9, solid=True, top_rows=3, record_bldg=bldgs)
    # Secret NW Freestanding Mirror With No Tomb (`pf_chalkarch` standing alone at the void's lip!)
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 8, 17, solid=False, top_rows=4)

    # Inverted Desert Ruins & Hanging Cairns floating out in the Chasm (`ht == 0`) — "a desert hanging in the sky"!
    for rx, ry, nm in (
        (6, 46, 'nr_ruin'), (72, 46, 'nr_ruin'), (18, 5, 'nr_ruin'), (73, 7, 'nr_ruin'),
        (10, 40, 'sk_rock_big'), (78, 44, 'sk_rock_big'), (23, 6, 'lm_pylon'), (70, 9, 'lm_pylon'),
    ):
        P6A._stamp_into(m, W, H, nm, rx, ry, solid=True, top_rows=1)

    brazier_coords = [(31, 51), (37, 51), (45, 25), (51, 25), (45, 13), (51, 13), (82, 25), (82, 32)]
    for nm, px, py in (
        ('pf_roadstone', 11, 20),       # Freestanding Mirror-With-No-Tomb Altar (Secret `S876`, base 11,21!)
        ('pf_shrine', 47, 7),           # North Sky-Desert Upward-Shadow Monolith (`AN_SHADOWS_UP` `S877`, base 47,9!)
        ('cr_purple_t', 8, 22), ('cr_purple_t', 14, 22),
        ('cr_purple_t', 44, 10), ('cr_purple_t', 52, 10),
        ('cr_grey_t', 32, 33), ('cr_grey_t', 53, 33),
        ('nr_col', 26, 44), ('nr_col', 42, 44),
        ('nr_col', 75, 24), ('nr_col', 75, 31),
        ('pf_lantern', 17, 23), ('pf_lantern', 25, 23),
        ('pf_lantern', 67, 25), ('pf_lantern', 73, 25),
        ('pf_signpost', 38, 51),        # South Vigil Arrival Sign (base 38,52!)
        ('pf_signpost', 43, 28),        # Central Barrow Necropolis Plaque (base 43,29!)
        ('pf_signpost', 80, 26),        # East Spinefall Gorge Sign (base 80,27!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (34, 52), (34, 57), (84, 28), (87, 28),
        (17, 25), (25, 25), (67, 28), (73, 28),
        (48, 23), (48, 16), (47, 10), (11, 22),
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
    print(f'  [760 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 5. Events: Exact 770 & 761 Warps, AN_SHADOWS_UP, Empty Mirror Secret & Necropolis Lore! ---
    E = []
    P6A._warp_strip(E, 'South Grave-Glass Portal to Vigil', [(x, 57) for x in range(32, 37)], 770, 37, 13, 'down', se='Door enter')
    P6A._warp_strip(E, 'East Rim Trail to Spinefall Gorge', [(87, y) for y in range(26, 31)], 761, 3, 76, 'right', se='Door exit')

    # CANON SIDEQUEST `AN_SHADOWS_UP` ("Shadows Fall Upward", `WALKTHROUGH.md` L2260, `S877`):
    med_rb = (
        f'if $game_switches[{S_SHADOWS_UP_760}]\n'
        '  pbMessage(_INTL("Vigil Medium: The stone-carver\'s shadow drifted gently back down from the sky-desert and snapped right to his boots. Thank you, traveller."))\n'
        'else\n'
        '  pbMessage(_INTL("Vigil Medium: Look up across the Obsidian Barrows — here, shadows fall UPWARD toward the inverted desert hanging in the sky."))\n'
        '  pbMessage(_INTL("Vigil Medium: A poor stone-carver from Vigil lost his shadow this morning; it fell all the way up to the North Sky-Rim Monolith and got snagged!"))\n'
        '  pbMessage(_INTL("Vigil Medium: Climb the northern cairn stair and tap the obsidian monolith to shake it loose — I\'ll reward you with Elemental Seeds!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Vigil Medium (AN_SHADOWS_UP)', 'at': [44, 30],
        'pages': [{'graphic': {'sprite': 'trainer_CHANNELER', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': med_rb}]}],
    })

    shadow_rb = (
        f'if $game_switches[{S_SHADOWS_UP_760}]\n'
        '  pbMessage(_INTL("NORTH SKY-DESERT MONOLITH — Inverted dunes shimmer upside-down above the black basalt rim. The loose shadow is safely back with its owner in Vigil."))\n'
        'else\n'
        '  pbMessage(_INTL("Clinging upside-down to the crown of the obsidian monolith is a restless human shadow, tugging softly toward the inverted desert in the sky!"))\n'
        '  pbMessage(_INTL("You chime the vigil brass beside the stone. With a soft sigh, the shadow peels free and glides south toward Vigil — leaving two Elemental Seeds in the ash!"))\n'
        '  pbSEPlay("Item get", 85, 100) rescue nil\n'
        '  pbReceiveItem(:ELEMENTALSEED, 2)\n'
        f'  $game_switches[{S_SHADOWS_UP_760}] = true\n'
        '  pbMessage(_INTL("QUEST COMPLETE — SHADOWS FALL UPWARD (AN_SHADOWS_UP)!"))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Upward-Falling Shadow Monolith', 'at': [47, 9],
              'pages': [{'trigger': 'action', 'commands': [{'script': shadow_rb}]}]})

    # CANON SECRET (`ROUTES.yaml`, `S876`): "A mirror with no tomb behind it."
    nomir_rb = (
        f'if $game_switches[{S_EMPTY_MIRROR_760}]\n'
        '  pbMessage(_INTL("THE MIRROR WITH NO TOMB — Pure volcanic glass framed against empty air. Nothing sleeps behind it, yet it reflects a bright desert sky."))\n'
        'else\n'
        '  pbMessage(_INTL("Out on the western basalt spur stands an obsidian tomb-mirror with no cairn and no grave behind it — only sheer sky."))\n'
        '  pbMessage(_INTL("Resting cleanly on its narrow sill are a Reaper Cloth and a Dusk Stone!"))\n'
        '  pbReceiveItem(:REAPERCLOTH)\n'
        '  pbReceiveItem(:DUSKSTONE)\n'
        f'  $game_switches[{S_EMPTY_MIRROR_760}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Mirror With No Tomb Behind It', 'at': [11, 21],
              'pages': [{'trigger': 'action', 'commands': [{'script': nomir_rb}]}]})

    # Necropolis Lore NPCs & Atmospheric Barrow Followers
    E.append(P6A._npc('Obsidian Barrow Embalmer', (31, 47), 'trainer_EMBALMER', 'right', [
        'Embalmer: Every tomb-mirror in the Barrows was cut from volcanic glass cooled in the Prismfall. Half of them turned into gates.',
        'Embalmer: Keep east along the ridge to drop down into Spinefall Gorge — Ossaria\'s bone-waterfall begins where the black glass ends.',
    ]))
    E.append(P6A._npc('Grave Road Scout', (78, 29), 'NPC 19', 'left', [
        'Scout: Spinefall Gorge lies just east off this spur! Bring Water or Rock climbers if you mean to explore behind the fossil falls — and watch for Geode Hollow in the east wall!',
    ]))
    E.append(P6A._follower('Barrow Golurk', (39, 36), 'GOLURK', 'down',
                           'An ancient Golurk stands immovable vigil beside the obsidian cairns, seals glowing violet under the Inverse sky.'))
    E.append(P6A._follower('Tomb Houndstone', (54, 36), 'HOUNDSTONE', 'left',
                           'A watchful Houndstone lifts its headstone-candle peacefully among the barrow graves.'))
    E.append(P6A._follower('Mirror Runerigus', (14, 26), 'RUNERIGUS', 'right',
                           'A Runerigus drifts quietly before the lone mirror with no tomb behind it.'))
    E.append(P6A._follower('Ridge Absol', (55, 13), 'ABSOL', 'down',
                           'A silver-maned Absol gazes up toward the inverted desert hanging in the sky.'))

    # Signs & Collectibles
    E.append(P6A._sign('Obsidian Barrows South Sign', (38, 52),
                       "THE OBSIDIAN BARROWS (Borderland I, Antumbra/Ossaria, :INVERSE).\n↓ Vigil & The Grave Glass (770) · → Spinefall Gorge (761) · ↑ Sky-Desert Rim"))
    E.append(P6A._sign('Barrow Necropolis Plaque', (43, 29),
                       "NECROPOLIS OF TOMB-MIRRORS — 'Here Ossaria buried its elders facing glass, and Antumbra answered back.'"))
    E.append(P6A._sign('Spinefall East Sign', (80, 27),
                       "EAST DESCENT → SPINEFALL GORGE (761) & CRAGHOLM.\n'Where the river comes down over the backbone of something a mile long.'"))
    E.append(P6A._item_ball((23, 46), 'SPELLTAG'))
    E.append(P6A._item_ball((63, 23), 'FULLRESTORE'))
    E.append(P6A._hidden_item((37, 11), 'RAREBONE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(38, 52), (43, 29), (80, 27), (11, 21), (47, 9)] + brazier_coords)
    _assert_no_stump_big(Lr, '760 The Obsidian Barrows')
    _verify_no_walkable_water(Lr, TID_LUMEN, '760 The Obsidian Barrows')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(34, 52), label='760 The Obsidian Barrows',
        check_rubric=False, outdoor=True,
        must_be_clear=[(34, 52), (34, 57), (84, 28), (87, 28), (11, 22), (47, 10), (48, 23)],
    )

    spec = {
        'id': 760,
        'name': 'The Obsidian Barrows',
        'parent': 770,
        'bgm': 'Radio - Lullaby',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'field': 'INVERSE',
        'tone': [-20, -14, 12, 26],
        'fog': {'name': 'prismfall_glass', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_760,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(760, Lr, spec, '760_the_obsidian_barrows.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py (Batch 6J): 760 The Obsidian Barrows (88x58, TS 60, <-> 770 & 761, AN_SHADOWS_UP).\n')
    return Lr


# =================================================================================================
# 9. MAP 761 — SPINEFALL GORGE (72x90, TS 60 PF Rejuv Lumen, 5–6 Row Sheer Canyon Ravine, :DESERT)
#    LIVE WARPS:
#      - West Barrows Descent  (0, 74..78)  <-> 760 The Obsidian Barrows (84, 28, left)
#      - East Geode Cave Mouth (59, 40)     <-> 764 Geode Hollow 1F (24, 44, up)
#      - North Vertebrae Rim   (34..38, 0)  ->  773 The Vertebrae (guarded live/pending!)
# =================================================================================================
def build_761():
    """Spinefall Gorge: 72x90 dramatic Ossarian canyon ravine with 5–6 row sheer cliffs & fossil waterfalls!
    Features towering 5–6 row sandstone/rock canyon walls (`sdc6_j6`, `rw5_j6`) plunging into a roaring
    central river gorge spanned by 3 dramatic suspension & stone bridges casting deep `depthkit` shadows
    (0 walkable water!), the monumental **Spinefall Fossil-Vertebrae Waterfall** (`RJ Waterfall` + `fw_fall`
    + giant pale rib-arches!), Canon Secret Dry Cave Behind the Fall (`S878`, `Followers/TYRUNT` & `ARCHEN`),
    crystal-framed portal into live **764 Geode Hollow 1F**, resting Fossil-Surveyor campfire (free heal!),
    and wild canyon grass (`[761]`)!"""
    W, H = 72, 90
    rng = random.Random(76101)
    kdict = {1: 'sdc5_j6', 2: 'sdc6_j6', 3: 'sdc6_j6', 'default': 'sdc6_j6'}
    m = K.RMap(W, H, TID_LUMEN, seed=76101, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'g': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Dramatic 3-Tier Sheer Canyon Ravine (5–6 Row Sandstone Cliffs!) ---
    # Tier 1 (`ht=1`, low canyon floor & river gorge, y=56..90 + central ravine channel x=23..48)
    # Tier 2 (`ht=2`, mid-gorge East Geode Terrace x=48..72, West Terrace x=0..23 & Behind-the-Fall Gallery y=18..29!)
    # Tier 3 (`ht=3`, high North Spinefall Headwaters Rim & Vertebrae Approach x=0..72, y=0..17!)
    m.ht[:] = 1
    m.ht[18:30, 0:72] = 2        # Continuous Mid-Gorge Behind-the-Fall Fossil Gallery (`y=24..29` dry ledge, cliff y=30..35!)
    m.ht[0:18, 0:72] = 3         # High North Canyon Rim (`y=0..17` -> 6-row sheer cliff y=18..23!)
    m.ht[30:60, 0:23] = 2        # West Sheer Canyon Wall Terrace (`ht=2`, 6-row cliff facing south!)
    m.ht[30:60, 48:72] = 2       # East Geode Hollow Cliff Terrace (`ht=2`, crystal cave mouth at `(59, 40)`!)
    m.ht[78:90, 44:72] = 2       # SE Canyon Buttress framing the south ravine!
    m.ht[80:90, 0:14] = 2        # SW Buttress south of West Barrows Gate `(0, 74..78)`!

    # Four Monumental 6-Row Canyon Stairways climbing tier by tier up Spinefall Gorge!
    m.stairs(12, 59, w=4, n=6, c='g')    # SW Canyon Stair (`ht=2 -> ht=1`, lands y=65!)
    m.stairs(54, 59, w=4, n=6, c='g')    # SE Geode Terrace Stair (`ht=2 -> ht=1`, lands y=65!)
    m.stairs(12, 17, w=4, n=6, c='g')    # NW High-Rim Stair (`ht=3 -> ht=2`, lands y=23 -> West Terrace!)
    m.stairs(54, 17, w=4, n=6, c='g')    # NE High-Rim Stair (`ht=3 -> ht=2`, lands y=23 -> East Terrace!)

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # --- 2. Roaring Central Canyon River Gorge (`Still water`, Surfable `[761]` Water, 0 walkable water!) ---
    river = np.zeros((H, W), dtype=bool)
    for y in range(35, 86):
        cx = int(35 + 3 * np.sin(y / 8.0))
        hw = 7 if (y < 46 or y > 68) else 6
        river[y, cx - hw:cx + hw + 1] = True
    # Upper Canyon Headwaters River feeding the Spinefall Waterfall (`y=8..14, x=30..41`)
    river[8:15, 30:42] = True
    river &= (~m.cliff)
    P6A._paint_auto_mask(m, river, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[river] = 0

    # --- 3. Ossarian Sandstone Canyon Trails & Value-Separated Canyon Floors ---
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[73:79, 0:26] = True         # West Barrows Road (`(3, 76)` & `(0, 76)` spotless!)
    road_mask[64:79, 11:17] = True        # SW Stair Approach
    road_mask[68:74, 14:58] = True        # South Gorge Lower Bridge Axis
    road_mask[64:74, 53:59] = True        # SE Stair Approach
    road_mask[24:61, 11:17] = True        # West Mid-Gorge Shelf Trail
    road_mask[24:61, 53:62] = True        # East Geode Terrace Trail (`(59, 40)` Cave Mouth!)
    road_mask[44:49, 13:58] = True        # Central Gorge High Suspension Bridge Axis!
    road_mask[9:26, 11:17] = True         # NW High-Rim Trail
    road_mask[9:26, 53:59] = True         # NE High-Rim Trail
    road_mask[4:10, 12:59] = True         # North Vertebrae High Rim Highway!
    road_mask[0:9, 34:39] = True          # North Gate to 773 The Vertebrae!
    # Behind-the-Fall Fossil Gallery Ledge (`y=25..28, x=14..56`)!
    road_mask[25:29, 14:57] = True

    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    dark_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    t_shale = [P1('Q_f%d' % i) for i in range(4)]
    t_pave = [P1('lm_pave%d' % i) for i in range(8)]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0 or m.cls[y, x] == 'w':
                continue
            if road_mask[y, x]:
                m.L[0, y, x] = t_pave[(x * 3 + y * 5) % 8] if m.ht[y, x] == 3 else grv_t
                m.L[1, y, x] = 0
            elif m.ht[y, x] == 1:
                m.L[0, y, x] = dark_t     # Deeper shadowed canyon ravine floor (value separation!)
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = t_shale[(x * 3 + y * 5) % 4]
            else:
                m.L[0, y, x] = grv_t if ((x + y) % 3 != 0) else t_shale[(x + y) % 4]

    # --- 4. THREE DRAMATIC SUSPENSION & ARCHED STONE BRIDGES SPANNING THE CANYON RIVER! ---
    bridges = [
        # Lower Canyon Timber & Rope Suspension Bridge (`x=25..46, y=69..72`)
        P6A._paint_bridge_h(m, 25, 46, 69, 72, style='fw'),
        # Mid-Gorge High Iron-Grate Suspension Bridge (`x=21..50, y=45..48` — soaring OVER the roaring ravine!)
        P6A._paint_bridge_h(m, 21, 50, 45, 48, style='grate'),
        # Upper Headwaters Stone-Arched Spine Bridge (`x=28..44, y=9..12` — directly above the Spinefall Cascade!)
        P6A._paint_bridge_h(m, 28, 44, 9, 12, style='fw'),
    ]

    # --- 5. THE SPINEFALL FOSSIL-VERTEBRAE WATERFALL & CANYON LANDMARKS! ---
    # Colossal twin-tier animated waterfalls plunging seamlessly into the central canyon river (`y=30..35`)!
    P6FA._paint_waterfall(m, 29, 32, 30, 35, bottom_row=True)
    P6FA._paint_waterfall(m, 37, 40, 30, 35, bottom_row=True)
    P6FA._paint_waterfall(m, 29, 32, 18, 23, bottom_row=True)
    P6FA._paint_waterfall(m, 37, 40, 18, 23, bottom_row=True)

    # Wild Ossaria Canyon Desert Grass (`K.SH_TALL` triggering `[761]` Land encounters!)
    grass_rects = [
        (4, 65, 9, 72), (18, 76, 24, 83),
        (5, 36, 10, 52), (61, 47, 68, 56),
        (17, 1, 28, 4), (44, 1, 58, 4),
    ]
    _paint_grass_patches(m, grass_rects, tile=K.SH_TALL)
    grass_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in grass_rects:
        grass_mask[y0:y1 + 1, x0:x1 + 1] = True

    bldgs = []
    # Giant Fossil Backbone Arches & Rib-Drums straddling the canyon waterfall!
    P6A._stamp_into(m, W, H, 'pf_chalkarch', 31, 22, solid=False, top_rows=4)   # Colossal Fossil Rib-Arch!
    P6A._stamp_into(m, W, H, 'pf_minemouth', 58, 38, solid=True, top_rows=2, record_bldg=bldgs)  # GEODE HOLLOW 1F PORTAL!
    P6A._stamp_into(m, W, H, 'wr_tent_bone', 49, 64, solid=True, top_rows=1, record_bldg=bldgs)  # Fossil-Surveyor Rest Camp!
    P6A._stamp_into(m, W, H, 'wr_bonecart', 46, 67, solid=True, top_rows=1)

    brazier_coords = [(48, 69), (56, 42), (62, 42), (33, 4), (39, 4)]
    for nm, px, py in (
        # Crystal clusters bursting out around the East Geode Hollow Cave Mouth (`58..60, 38..40`)!
        ('cr_purple_t', 56, 38), ('cr_purple_t', 62, 38),
        ('cr_blue_t', 55, 40), ('cr_teal_t', 63, 40),
        ('cr_pink_c', 57, 42), ('cr_clear_c', 61, 42),
        # Pale Fossil Vertebrae & Giant Bones embedded along the canyon walls!
        ('nr_colfall', 23, 25), ('nr_colfall', 43, 25),
        ('nr_colfall', 22, 66), ('nr_colfall', 46, 75),
        ('sk_rock_big', 20, 35), ('sk_rock_big', 48, 34),
        ('sk_rock_big', 20, 56), ('sk_rock_big', 46, 55),
        ('pf_shrine', 34, 24),          # Secret Behind-the-Fall Revived-Nest Alcove (`S878`, base 34,26!)
        ('wr_ban_bone', 33, 2), ('wr_ban_bone', 39, 2),
        ('pf_signpost', 6, 73),         # West Obsidian Barrows Sign (base 6,74!)
        ('pf_signpost', 56, 44),        # East Geode Hollow Entrance Sign (base 56,45!)
        ('pf_signpost', 32, 5),         # North Vertebrae Rim Sign (base 32,6!)
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    for bx, by in brazier_coords:
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by - 1, solid=True, top_rows=1)

    # Sparse dry canyon desert-pine & rock rim accents (ZERO `nt_stump_big`!)
    open_mask = (m.ht >= 1) & (~m.cliff) & (~road_mask) & (~grass_mask) & (~river) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, open_mask, ('nt_pine_red', 'nt_olive', 'sk_boulder', 'fw_stone'), count=60)

    # Fossil bone scatter on dry sandstone benches
    for y in range(6, H - 3):
        for x in range(4, W - 4):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not road_mask[y, x] and not grass_mask[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if rng.random() < 0.06:
                    m.L[1, y, x] = P1(rng.choice(('wr_bones0', 'wr_bones1')))

    Lr = RC.resolve(m.L, TID_LUMEN).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _restore_brazier_flames(Lr, brazier_coords)

    avoid = [
        (3, 76), (0, 76), (36, 0), (36, 2), (59, 40), (59, 41), (59, 42),
        (13, 65), (13, 58), (55, 65), (55, 58), (13, 23), (13, 16), (55, 23), (55, 16),
        (25, 70), (46, 70), (21, 46), (50, 46), (28, 10), (44, 10), (34, 26), (34, 27),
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
    print(f'  [761 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 6. Events: Live 760 & 764 Warps, Guarded 773 Ascent, Behind-the-Fall Secret & Surveyor Camp! ---
    E = []
    # Live West Descent -> 760 The Obsidian Barrows (84, 28, left)!
    P6A._warp_strip(E, 'West Trail to The Obsidian Barrows', [(0, y) for y in range(74, 79)], 760, 84, 28, 'left', se='Door exit')
    # Live East Crystal Cave Mouth -> 764 Geode Hollow 1F (24, 44, up)!
    P6A._warp_strip(E, 'Geode Hollow Cave Portal', [(58, 40), (59, 40), (60, 40)], 764, 24, 44, 'up', se='Door enter')

    # Guarded North Ascent -> 773 The Vertebrae (live once Map 773 is poured!)
    for nx in range(34, 39):
        E.append({
            'type': 'event', 'name': f'North Ascent to The Vertebrae {nx}', 'at': [nx, 0],
            'pages': [{
                'trigger': 'touch',
                'commands': [{
                    'if': 'pbRgssExists?("Data/Map773.rxdata")',
                    'then': [{'script': (
                        'pbSEPlay("Door exit", 80, 100)\n'
                        'pbFadeOutIn do\n'
                        '  $game_temp.player_new_map_id = 773\n'
                        '  $game_temp.player_new_x = 32\n'
                        '  $game_temp.player_new_y = 114\n'
                        '  $game_temp.player_new_direction = 8\n'
                        '  $scene.transfer_player\n'
                        'end'
                    )}],
                    'else': [
                        'Ossaria Drum-Warden: Above Spinefall Gorge rises The Vertebrae — a stone drum-stair climbing straight to Cragholm\'s lift towers. Rockslide crews are clearing the upper switchback!',
                        {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
                    ],
                }],
            }],
        })

    # CANON SECRET (`ROUTES.yaml`, `S878`): "A dry cave behind the fall with a nest of something revived."
    nest_rb = (
        f'if $game_switches[{S_BEHIND_FALL_761}]\n'
        '  pbMessage(_INTL("DRY CAVE BEHIND THE SPINEFALL — Warm sandstone shelves shelter a tidy nest of ancient down and shed claws right behind the roaring curtain of water."))\n'
        'else\n'
        '  pbMessage(_INTL("Behind the thundering curtain of the fossil-spine waterfall hides a completely dry sandstone pocket — lined with warm moss and a nest of revived Tyrunt & Archen!"))\n'
        '  pbMessage(_INTL("Gleaming inside the fossil nest rest an Old Amber and a smooth Hard Stone!"))\n'
        '  pbReceiveItem(:OLDAMBER)\n'
        '  pbReceiveItem(:HARDSTONE)\n'
        f'  $game_switches[{S_BEHIND_FALL_761}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Dry Cave Behind the Waterfall', 'at': [34, 26],
              'pages': [{'trigger': 'action', 'commands': [{'script': nest_rb}]}]})
    E.append(P6A._follower('Revived Tyrunt', (32, 26), 'TYRUNT', 'right',
                           'A spirited little Tyrunt stomps happily inside the warm dry cave tucked behind the waterfall!'))
    E.append(P6A._follower('Revived Archen', (36, 26), 'ARCHEN', 'left',
                           'A bright-feathered Archen hops from fossil rib to fossil rib behind the roaring cascade!'))

    # Resting Ossaria Fossil-Surveyor Camp (FREE FULL HEAL before entering Geode Hollow!)
    heal_rb = (
        'pbMessage(_INTL("Fossil-Surveyor Maren: Heading up the east stair into Geode Hollow? The crystal cavern inside shifts colour every turn — rest your team by our campfire first!"))\n'
        'if pbConfirmMessage(_INTL("Rest at the Spinefall Surveyor Camp to restore HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Maren: Good as new! Mind the resonance prisms inside Geode Hollow — tune both in the upper hall to open the deep amethyst core!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Fossil-Surveyor Maren (Rest Camp)', 'at': [50, 68],
        'pages': [{'graphic': {'sprite': 'trainer_RUINMANIAC', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': heal_rb}]}],
    })
    E.append(P6A._npc('Gorge Suspension-Bridge Engineer', (20, 47), 'trainer_HIKER', 'right', [
        'Hiker: Six-story sheer drop straight to the river! Look north from the middle of this suspension bridge — those pale arches under the waterfall aren\'t carved rock. That\'s a backbone a mile long.',
    ]))
    E.append(P6A._follower('Canyon Flygon', (16, 40), 'FLYGON', 'down',
                           'A graceful Flygon rides the canyon updrafts above the sandstone shelf, humming softly!'))
    E.append(P6A._follower('Geode Garganacl', (55, 42), 'GARGANACL', 'down',
                           'A sturdy Garganacl stands beside the amethyst crystals guarding the mouth of Geode Hollow!'))

    # Signs & Collectibles
    E.append(P6A._sign('Obsidian Barrows West Sign', (6, 74),
                       "SPINEFALL GORGE (Ossaria, :DESERT).\n← The Obsidian Barrows (760) · ↑ Suspension Bridges & Vertebrae Rim · ↗ Geode Hollow (764)"))
    E.append(P6A._sign('Geode Hollow Portal Sign', (56, 45),
                       "GEODE HOLLOW 1F (764, :CRYSTAL_CAVERN).\n'Tune the quartz & tourmaline resonance prisms to descend to the Amethyst Core.'"))
    E.append(P6A._sign('Vertebrae North Sign', (32, 6),
                       "NORTH RIM → THE VERTEBRAE (773) & CRAGHOLM (360).\n'Every drum of the stair was once a bone.'"))
    E.append(P6A._item_ball((7, 45), 'SOFTSAND'))
    E.append(P6A._item_ball((64, 51), 'ULTRABALL'))
    E.append(P6A._hidden_item((24, 3), 'RAREBONE'))

    P6A._seal_cells(Lr, TID_LUMEN, [(6, 74), (56, 45), (32, 6), (34, 26)] + brazier_coords)
    _assert_no_stump_big(Lr, '761 Spinefall Gorge')
    _verify_no_walkable_water(Lr, TID_LUMEN, '761 Spinefall Gorge')
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(3, 76), label='761 Spinefall Gorge',
        check_rubric=False, outdoor=True,
        must_be_clear=[(3, 76), (0, 76), (36, 0), (59, 40), (59, 42), (34, 27), (13, 65), (55, 65), (13, 23), (55, 23)],
    )

    spec = {
        'id': 761,
        'name': 'Spinefall Gorge',
        'parent': 360,
        'bgm': 'Route 3',
        'map_audio': {'bgm': 'Route - Ossaria', 'bgs': 'Saltmere Harbor', 'bgs_volume': 55},
        'field': 'DESERT',
        'tone': [16, 4, -10, 4],
        'fog': {'name': 'prismfall_seamist', 'opacity': 20, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'MapPosition': POS_761,
            'BattleBack': 'rocky',
        },
        'biome': 'city',
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(761, Lr, spec, '761_spinefall_gorge.yaml',
                    '# GENERATED by mapgen/layouts/batch6j_widdershins_kingsmead_barrows.py (Batch 6J): 761 Spinefall Gorge (72x90, TS 60, <-> 760, 764 & 773).\n')
    return Lr


def build_all():
    print('=== Building Batch 6J Part B: Widdershins, Kingsmead, Obsidian Barrows & Spinefall Gorge (755, 756, 760, 761) ===')
    out = {}
    out[755] = build_755()
    out[756] = build_756()
    out[760] = build_760()
    out[761] = build_761()
    print('=== Part B COMPLETE (4/4 maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
