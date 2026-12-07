#!/usr/bin/env python3
"""mapgen/layouts/batch6d_waystations.py — Act IV/V Batch 6D (Part B): The Hush & Borderland Waystation Towns + Bespoke PCs
(5 Maps: 808 The Hush, 770 Vigil, 771 Vigil Pokémon Center, 850 Mothwell, 851 Mothwell Pokémon Center).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 808 The Hush (68x54, TS 53 PF Rejuv Wild, Outdoor Silent Bleed Glade, :BLEED, bgm='', rubric: true):
      Eerie silent misty clearing where sound ceases to exist (`bgm: ''`, `map_audio: {bgm: '', bgs: ''}`):
      * 5-row dark twilight cliffs (`sh5_d6` & dry `rw5_d6`) + 3-4 row deep overlapping dark pine canopy walls
      * Central silent glass-pond clearing (`cx=34`) ringed by monolithic dusk stones & permanent water ripples
      * Canon Glassfall Sliver (Ch15 #5 in "a ripple that doesn't fade"), Hidden West Exploration Alcove (`SPELLTAG`,
        hidden `DUSKSTONE`, silent echo), lush Bleed tall grass (`[808]` Gengar/Dusknoir/Aegislash/Dragapult!)
      * Far North-East Chapter 15 Close trigger (`V136 11 -> 12, V102 = 16`, distant Cogsworth hammers return!)
      * Live South Rift -> 806 Giratina's Reverse Depths `(36, 11, 'left')`; Guarded North -> 801 The Slag Mesa!
  - 770 Vigil (76x58, TS 60 PF Rejuv Lumen, Outdoor Borderland Antumbra/Ossaria Watch-Town, HealingSpot [770, 22, 16]):
      Solemn watch-town of Ossarian embalmers & Antumbran mediums keeping watch at the Grave Glass:
      * 3-tier terraced watch-town with 5-row cliffs (`rw5_d6` & `lmw5_d6`), 1:2:3 skyline, `depthkit.py` cast shadows!
      * Centered (`cx=38`) Hero Landmark: THE GRAVE GLASS (`gt_gate6` + twin `gt_tower` watchtowers + obsidian mirrors
        + bone standards + vigil fires) hosting canon Ch14 Embalmer beat (`V135 0 -> 1`)!
      * West Civic Terrace: Vigil Pokémon Center (`cv_pc`, exact door `(22, 15)` -> LIVE link `T770_PC` -> 771!),
        Ch15 Siege News Board (`V136 1 -> 2` Gale Post Courier!), Watchman's Inn (`sp_inn`) & Embalmer's Shop (`sh_cot`)
      * East Terrace: Vigil's House of Echoes (`gl_hall` 11x13) + Barrow Memorial Garden (`gl_graves`) hosting canon
        Trial Quest Hook `OS_UNQUIET_ELECTOR` (Embalmer + translucent Elector + `Followers/YAMASK_1`)!
      * SE Cliff Pier: Odessa's Gale Post Skiff Mooring (`lm_airship` + `ODESSA.png` Mail Call hangout!)
  - 771 Vigil Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Antumbra-Slate / Ossaria-Ochre Vigil-Lantern Skin!):
      * 3-tile vaulted dark-slate back wall, crimson gothic lancet windows, gold banners & gothic lanterns
      * Value-separated dark charcoal flanks, warm Ossarian sandstone hearth lounge & diamond-stone central dais
      * 7-wide unobstructed `sandstone` travertine Healing Sanctuary, canonical Ch14/Ch15 Wardens' Circular Screen,
        automatic TS 34 cast shadows, **0px black void** in 512x384 arrival viewport!
  - 850 Mothwell (74x56, TS 55 PF Rejuv City, Outdoor Borderland Nadir/Elowen Canal Town, HealingSpot [850, 26, 16]):
      Charming amber-lantern-lit borderland canal hamlet famed for hand-sized luminous moths:
      * Central Root-River Canal spanned by 3 warm timber bridges casting crisp `depthkit.py` under-bridge shadows,
        moored Nadir skiffs, fluttering `Followers/FROSMOTH`, `VOLCARONA`, `MOTHIM` around glowing streetlamps!
      * Upper North Terrace (5-row cliffs): Mothwell Pokémon Center (`cv_pc`, exact door `(26, 15)` -> LIVE link
        `T850_PC` -> 851!), towering `gl_hall` Moth-Silk Guildhall, `sp_inn` Amber Inn, `sp_cloth` Silk Shop & `sp_bake`!
      * SW Hay Barn Yard: stacked `pf_hayrick` bales with Snorlax-sized dent -> exact visible Z-Crystal **`SNORLIUMZ`**!
      * SE Lantern-Pool Spring: canon static **`Morelull "Lamp"`** (Lv 74, Effect Spore) + **Glassfall Sliver (Ch18 #4)**!
      * Interactive "Lantern Moths" 3-Canal-Lantern relighting sidequest (`S769..S771` -> `SILVERPOWDER`), canon Lantern-boy
        Fen & Posy, plus 2 verified PBS trainers (`[BUGCATCHER, Jasper]` & `[PICNICKER, Hattie]`)!
  - 851 Mothwell Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Warm Nadir-Amber / Elowen-Timber Lantern-Moth Skin!):
      * 3-tile vaulted warm Sheridan cedar back wall, golden tapestries, timber pilasters, warm cabin/amber windows
      * Value-separated warm oak parquet wings, emerald-moss & amber woven runners, 7-wide unobstructed `wood` counter,
        West Lantern-Moth Tea Hearth, East Moth-Silk & River Chart Desk, automatic TS 34 cast shadows, **0px black void**!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6d_waystations.py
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
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6c_looking_glass as P6C
import act4_drowned_descent as P6B
import batch6d_antumbra_crypts as P6D

TID_WILD = 53    # PF Rejuv Wild: 808 The Hush
TID_CITY = 55    # PF Rejuv City: 850 Mothwell
TID_LUMEN = 60   # PF Rejuv Lumen: 770 Vigil
TID_INT = 34     # Prismfall Interior: 771 Vigil PC, 851 Mothwell PC

VIGIL_POS = [0, 20, 3]
VIGIL_HEAL_SPOT = [770, 22, 16]      # Dry passable plaza tile directly south of cv_pc door (22, 15) on 770!
MOTHWELL_POS = [0, 21, 18]
MOTHWELL_HEAL_SPOT = [850, 26, 16]   # Dry passable plaza tile directly south of cv_pc door (26, 15) on 850!

# Canonical Story Flag IDs (design/FLAGS.md)
V_STORY_CH = 102
V_CH14_STEP = 135
V_CH15_STEP = 136
S_CH14_GROUDON = 140

# Local Batch 6D Switches (reserved 766..779 — 100% free repo-wide!)
S_SLIVER_808 = 766       # 808 Glassfall Sliver (Ch15 #5 in silent ripple)
S_MORELULL_850 = 767     # 850 Static Morelull "Lamp" Lv 74
S_SLIVER_850 = 768       # 850 Glassfall Sliver (Ch18 #4 under Lantern-Pool)
S_MOTH_LAMP_1 = 769      # 850 Canal Lantern 1 relit
S_MOTH_LAMP_2 = 770      # 850 Canal Lantern 2 relit
S_MOTH_LAMP_3 = 771      # 850 Canal Lantern 3 relit
S_MOTH_LAMP_REWARD = 775 # 850 Lantern Moths sidequest reward claimed
S_ELECTOR_770 = 776      # 770 OS_UNQUIET_ELECTOR fallback completed


def _z_crystal_event(map_id, at, z_sym, hint_text, found_text, done_text, req_badges=16, name=None):
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{z_sym})\n'
        '  got = if defined?(pf_z_crystal)\n'
        f'    pf_z_crystal(:{z_sym}, "{found_text}")\n'
        '  else\n'
        f'    pbMessage(_INTL("{found_text}"))\n'
        f'    pbReceiveItem(:{z_sym})\n'
        '  end\n'
        '  if got\n'
        f'    $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif $bag.has?(:{z_sym})\n'
        f'  $game_self_switches[[{map_id}, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        'else\n'
        f'  pbMessage(_INTL("{hint_text}"))\n'
        'end'
    )
    return {
        'type': 'event', 'name': name or f'Z-Crystal: {z_sym}', 'at': list(at),
        'pages': [
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _fill_warm_canopy(m, W, H, mask, rng):
    """Fill dense overlapping 3-4 row Elowen-Nadir twilight-emerald & amber-edge pines/oaks over a mask."""
    trees = ('nt_olive', 'nt_lime', 'nt_teal_a', 'nt_teal_b', 'nt_pine_a', 'nt_pine_blue', 'nt_pine_purp')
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
            if not mask[y + sh - 1, ox:ox + sw].all():
                continue
            if m.cliff[y + sh - 1, ox:ox + sw].any() or m.taken[y + sh - 1, ox:ox + sw].any():
                continue
            P6A._stamp_into(m, W, H, tn, ox, y, solid=True, top_rows=max(1, sh - 2))
            placed[y + sh - 2:y + sh, ox:ox + sw] = True


# =================================================================================================
# 6. MAP 808 — THE HUSH (68x54, TS 53 PF Rejuv Wild, Outdoor Silent Bleed Glade, :BLEED, bgm='')
# =================================================================================================
def build_808():
    """The Hush (Antumbra Bleed Zone): Eerie silent misty clearing where sound ceases to exist,
    surrounded by ancient dark pines, monolithic dusk stones, and a hidden western exploration alcove!"""
    W, H = 68, 54
    cx = 34
    rng = random.Random(80801)
    kdict = {1: 'sh5_d6', 2: 'rw5_d6', 'default': 'sh5_d6'}
    m = K.RMap(W, H, TID_WILD, seed=80801, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel(G)', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'k': ('Dirt', 'rejuvenation'),
        'f': ('Waterfall', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted Silent Misty Clearing & Hidden Western Alcove (5-Row Dark Cliffs on Bluffs!) ---
    # Keep flat mirror ponds at ht=1 during m.cliffs() so ZERO phantom 5-row cliff-foot bars float inside flat water!
    # Separate water_mask paints crisp Still water shorelines after m.paint().
    m.ht[:] = 1
    water_mask = np.zeros((H, W), dtype=bool)
    water_mask[22:34, 27:42] = True        # Central Silent Mirror Pond (glass-still!)
    water_mask[22:25, 27:30] = False; water_mask[31:34, 27:30] = False
    water_mask[22:25, 39:42] = False; water_mask[31:34, 39:42] = False
    water_mask[25:34, 52:60] = True        # East Whisper-Mist Pond
    water_mask[25:27, 52:54] = False; water_mask[32:34, 58:60] = False

    # 5-Row Stepped Dusk Bluffs framing the silent glade
    m.ht[5:15, 6:24] = 2          # NW Ancient Stone Bluff (overlooks Hidden West Exploration Alcove!)
    m.ht[6:15, 45:62] = 2         # NE Overlook Bluff (facing Cogsworth's distant hammers!)
    m.ht[36:46, 6:22] = 2         # SW Dark Pine Ridge

    # 5-Row Bluff Stairs (`ylip` = last high row!)
    m.stairs(14, 14, w=3, n=5, c='d')   # NW Monolith Bluff Stair (reached from Hidden West Alcove!)
    m.stairs(50, 14, w=3, n=5, c='d')   # NE Overlook Bluff Stair
    m.stairs(16, 45, w=3, n=5, c='d')   # SW Pine Ridge Stair

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Paint glass-still silent water ponds cleanly on flat clearing floor (0 phantom cliff bars!)
    P6A._paint_auto_mask(m, water_mask, 'Still water', 'rejuvenation', cls_char='w')
    m.ht[water_mask] = 0

    # Value-separated hushed mossy-earth trails & misty grass
    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    grass_t = int(m.L[0, 44, 30])
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            is_trail = (
                (cx - 2 <= x <= cx + 2 and (0 <= y <= 21 or 34 <= y <= 53)) or   # Central N/S Silent Path
                (22 <= x <= 46 and (19 <= y <= 21 or 34 <= y <= 36)) or          # Pond Ring Clearing
                (22 <= x <= 26 and 20 <= y <= 36) or                             # West Pond Rim
                (42 <= x <= 47 and 20 <= y <= 36) or                             # East Pond Rim
                (9 <= x <= 24 and 27 <= y <= 30) or                              # Secret Mossy Path -> Hidden West Alcove!
                (10 <= x <= 18 and 21 <= y <= 29) or                             # Hidden West Exploration Alcove Glade!
                (46 <= x <= 53 and 19 <= y <= 23)                                # NE Bluff Trail
            )
            if is_trail:
                m.L[0, y, x] = grv_t if (cx - 2 <= x <= cx + 2) else drk_t
                m.cls[y, x] = 'd'
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = drk_t if (x + y) % 5 == 0 else grass_t
            else:
                m.L[0, y, x] = grass_t

    # Quiet timber boardwalk pier jutting into the center of the Silent Mirror Pond (`x=33..35, y=29..34`!)
    br_rects = [
        P6A._paint_bridge_v(m, 33, 35, 29, 34, style='fw'),
    ]

    # --- 2. Monolithic Dusk Standing Stones, Silent Stone Ring & Dense Ancient Dark Pine Walls ---
    # Ring of towering dusk monoliths encircling the central silent clearing (`gd_spire`, `nr_col`, `pf_shrine`)
    for sx, sy in ((25, 21), (42, 21), (25, 33), (42, 33), (30, 17), (37, 17), (12, 8), (54, 9), (12, 39)):
        P6A._stamp_into(m, W, H, 'gd_spire', sx, sy, solid=True, top_rows=2)
    for col_x, col_y in ((31, 47), (37, 47), (31, 6), (37, 6), (11, 22), (17, 22)):
        P6A._stamp_into(m, W, H, 'nr_col', col_x, col_y, solid=True, top_rows=1)
    # Hidden West Exploration Alcove Ancient Silent Altar (`pf_shrine` at (13, 21)!)
    P6A._stamp_into(m, W, H, 'pf_shrine', 13, 21, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'nr_ruin', 49, 9, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'nt_deadtree', 21, 23, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'nt_deadtree', 46, 28, solid=True, top_rows=1)
    # Unlit silent iron lanterns along the clearing (pale glow, zero sound!)
    for lx, ly in ((31, 37), (37, 37), (31, 18), (37, 18), (22, 27), (46, 22)):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)

    # Dense 3-4 Row Deep Overlapping Ancient Dark Pine Walls (`nt_pine_blue`, `nt_pine_purp`, `nt_conifer`, `nt_dark_sh`)
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:54, 0:6] = True
    canopy[0:54, 62:68] = True
    canopy[0:5, 6:30] = True
    canopy[0:5, 39:62] = True
    canopy[48:54, 6:30] = True
    canopy[48:54, 39:62] = True
    # Natural pine-screen hiding the Western Exploration Alcove (leaving a clean 3-tile mossy tunnel at y=27..29!)
    canopy[15:26, 20:23] = True
    canopy[31:36, 18:24] = True
    canopy[36:48, 46:62] = True
    P6C._fill_twilight_canopy(m, W, H, canopy, rng)

    # Wild High-Level Bleed Tall Grass Glades (`K.SH_TALL` -> [808] Gengar/Dusknoir/Chandelure/Aegislash/Dragapult!)
    for x0, y0, x1, y1 in (
        (24, 39, 30, 46), (38, 39, 45, 46), (24, 8, 30, 15), (38, 8, 44, 15),
        (8, 30, 15, 34), (48, 22, 51, 25), (8, 9, 11, 13), (56, 9, 60, 13),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and m.ht[yy, xx] >= 1 and m.cls[yy, xx] == '.':
                    if m.L[1, yy, xx] == 0 and m.L[2, yy, xx] == 0:
                        m.L[1, yy, xx] = K.SH_TALL

    # Silent Standing-Water Ripples (`wr_ripple0..2`) & moss ferns
    ripples = [P1('wr_ripple0'), P1('wr_ripple1'), P1('wr_ripple2')]
    flora = [P1('nt_fern0'), P1('nt_fern1'), P1('gr_clover0'), P1('nt_rocks_s0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if m.ht[y, x] == 0 and (x * 7 + y * 13) % 13 == 0:
                m.L[1, y, x] = ripples[(x + y) % 3]
            elif m.ht[y, x] >= 1 and m.cls[y, x] == '.' and rng.random() < 0.22:
                m.L[1, y, x] = flora[(x * 5 + y * 11) % len(flora)]

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # depthkit.py 5-Row Cliff-Foot AO & Pier Under-Shadows (0 passability regressions!)
    avoid = [(x, 53) for x in range(32, 37)] + [(x, 0) for x in range(32, 37)] + [(34, 29), (34, 30)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
        building_rects=[],
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=br_rects,
        avoid_pts=avoid,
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
    print(f'  [808 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Canonical Ch15 Close Events (Silence, Sliver #5, Hidden West Alcove, Warps!) ---
    E = []
    # Live South Rift -> 806 Giratina's Reverse Depths `(36, 11, 'left')`
    P6A._warp_strip(E, 'South Rift to Reverse Depths', [(x, 53) for x in range(32, 37)], 806, 36, 11, 'left', se='')
    # Guarded North-East Trail -> 801 The Slag Mesa (Cogsworth approach!)
    P6A._warp_strip(
        E, 'North Trail to Slag Mesa', [(x, 0) for x in range(32, 37)],
        801, 34, 52, 'up', se='Door enter',
        blocked='Beyond the treeline, wind and distant iron hammers rise from the Slag Mesa toward Cogsworth.'
    )

    # CANON CHAPTER 15 CLOSE TRIGGER at Far North Edge (`V136 == 11 -> 12`, `V102 = 16`, `story/34_SCRIPT_CH15.md` L458-461!)
    ch15_close_rb = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 11\n'
        '  pbMessage(_INTL("(At the far edge of the Hush, where the sound starts again, you stop and listen to it come back: wind, then a bird, then far off, something industrial: hammers. A lot of hammers. Cogsworth.)"))\n'
        '  pbMessage(_INTL("(In your pocket, Morwen\'s Ring is cold. Under your collar, the scar is warm.)"))\n'
        f'  $game_variables[{V_CH15_STEP}] = 12\n'
        f'  $game_variables[{V_STORY_CH}] = 16 if $game_variables[{V_STORY_CH}].to_i < 16\n'
        'end'
    )
    for tx in range(32, 37):
        E.append({
            'type': 'event', 'name': f'Hush Sound Return Trigger {tx}', 'at': [tx, 5],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': ch15_close_rb}]}],
        })

    # CANON GLASSFALL SLIVER (Ch15 #5): seated in "a ripple that doesn't fade" at the tip of the silent pond pier!
    E.append(P6D._sliver_event(
        S_SLIVER_808, 5, [34, 29],
        'At the edge of the silent pier, one silver ripple in the still water never fades. Reaching beneath it without a splash, your fingers close around a Glassfall Sliver.',
        'The silent ripple smooths into glass as you lift the Glassfall Sliver.',
        'The silent mirror pond reflects only dark pine crowns overhead.',
        name='Silent Ripple Sliver',
    ))

    # Hidden West Exploration Alcove: Silent Translucent Echo + Rare Relic Altar (`SPELLTAG` + hidden `DUSKSTONE`!)
    E.append(P6A._npc('Silent Glade Echo', [15, 25], 'pf_reflection_shade', 'left', [
        {'script': 'pbSEPlay("Anim/HealBell", 45, 130) rescue nil'},
        'A translucent figure kneels beside the mossy stone altar, lips moving gently without a single sound. It points toward the hidden dusk-stone glinting beside the northern monolith.',
    ], opacity=135))
    E.append(P6A._item_ball([14, 24], 'SPELLTAG', 'Item 808 SpellTag'))
    E.append(P6A._hidden_item([14, 10], 'DUSKSTONE', 'Hidden 808 DuskStone'))
    E.append(P6A._item_ball([55, 11], 'CLEANSETAG', 'Item 808 CleanseTag'))

    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(34, 51), label='808 The Hush',
        check_rubric=True, outdoor=True,
        must_be_clear=[(34, 53), (34, 51), (34, 34), (34, 30), (34, 18), (34, 5), (34, 0), (14, 26), (14, 11), (53, 11)],
    )

    spec = {
        'id': 808,
        'name': 'The Hush',
        'parent': 806,
        'bgm': '',
        'map_audio': {'bgm': '', 'bgs': ''},
        'field': 'BLEED',
        'tone': [-18, -16, 12, 24],
        'fog': {'name': 'prismfall_seamist', 'opacity': 44, 'blend': 0, 'zoom': 200, 'sx': 0, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': [0, 26, 19],
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(808, Lr, spec, '808_the_hush.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_waystations.py (Batch 6D): 808 The Hush (68x54, TS 53, :BLEED, silent audio).\n')
    return Lr


# =================================================================================================
# 7. MAP 770 — VIGIL (76x58, TS 60 PF Rejuv Lumen, Outdoor Antumbra/Ossaria Watch-Town)
# =================================================================================================
def build_770():
    """Vigil (Borderland I, Antumbra/Ossaria): Solemn watch-town on the border between Ossaria's
    bone desert and Antumbra's twilight barrows!
    Features:
      - 3-tier watch-town sculpted with 5-row stone cliffs (`rw5_d6` & `lmw5_d6`), 1:2:3 tall skyline,
        and `depthkit.py` NW-key-light directional cast shadows + continuous wall-base AO!
      - Hero North Landmark (`cx=38`): THE GRAVE GLASS (`gt_gate6` + twin `gt_tower` watchtowers +
        obsidian mirrors + Ossarian bone standards) with canon Ch14 Embalmer beat (`V135 0 -> 1`)!
      - West Civic Terrace: Vigil Pokémon Center (`cv_pc`, exact door `(22, 15)` -> LIVE link `T770_PC` -> 771!
        `HealingSpot: [770, 22, 16]`), Ch15 Siege News Board (`V136 1 -> 2`), Watchman's Inn (`sp_inn`) & Shop (`sh_cot`)
      - East Terrace: Vigil's House of Echoes (`gl_hall` 11x13) + Barrow Memorial Garden (`gl_graves`) hosting canon
        Trial Quest Hook `OS_UNQUIET_ELECTOR` (Embalmer + Unquiet Elector + `Followers/YAMASK_1`)!
      - Central Lantern Promenade with warm inns (`sp_tav`, `sp_bake`), Ossarian bone-carts, and twin South Watchtowers!
      - SE Cliff Mooring Pier: Odessa's Gale Post Skiff (`lm_airship` + `ODESSA.png` Mail Call hangout)!"""
    W, H = 76, 58
    cx = 38
    rng = random.Random(77001)
    kdict = {1: 'rw5_d6', 2: 'lmw5_d6', 'default': 'rw5_d6'}
    m = K.RMap(W, H, TID_LUMEN, seed=77001, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Borderland Watch-Town Topography (5-Row Retaining Cliffs!) ---
    # ht=0: South-East Mirror-Fog Chasm under Odessa's Gale Post Mooring (`x=59..74, y=42..56`)
    #       + West Vigil Reflecting Tarn (`x=5..15, y=41..51`)
    # ht=1: Main Lantern Promenade, South Watchtower Plaza, West Moor Road & East Ridge Road (`y=21..57`)
    # ht=2: Grand Upper North Watch Terrace (`x=7..69, y=3..19`): houses the Grave Glass (`cx=38`),
    #       Vigil Pokémon Center (`(22, 15)` West), and Vigil's House of Echoes (`(56, 14)` East)!
    m.ht[:] = 1
    m.ht[3:20, 7:69] = 2          # Upper North Watch Terrace (5-row stone retaining wall overlooking town!)
    m.ht[16:20, 7:11] = 1         # Sculpted SW stepped shoulder
    m.ht[16:20, 65:69] = 1        # Sculpted SE stepped shoulder

    m.ht[42:56, 60:74] = 0        # SE Twilight Fog Chasm (Odessa's Gale Post Skiff Mooring!)
    m.ht[42:51, 5:15] = 0         # SW Vigil Reflecting Tarn
    m.ht[42:44, 5:7] = 1; m.ht[49:51, 5:7] = 1

    # Three Grand 5-Row Town Staircases ascending to the Upper Watch Terrace (`ylip = 19`!)
    m.stairs(cx - 2, 19, w=5, n=5, c='d')   # Central Ceremonial Grave-Glass Stair (36..40, cx=38!)
    m.stairs(20, 19, w=5, n=5, c='d')       # West PC Forecourt Grand Stair (aligned straight with cv_pc door 22, 15!)
    m.stairs(54, 19, w=4, n=5, c='d')       # East House-of-Echoes Stair

    m.cls[:] = '.'
    m.cls[m.ht == 0] = 'w'
    m.cliffs()
    m.paint()

    # Paint SW Vigil Reflecting Tarn (`Still water`) & SE Twilight Mirror-Fog Abyss (`lm_deep0..5`)!
    tarn_mask = np.zeros((H, W), dtype=bool)
    tarn_mask[42:51, 5:15] = (m.ht[42:51, 5:15] == 0)
    P6A._paint_auto_mask(m, tarn_mask, 'Still water', 'rejuvenation', cls_char='w')

    deep_t = [P1('lm_deep%d' % i) for i in range(6)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    low_t = [P1('lm_low%d' % i) for i in range(4)]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            h = int(m.ht[y, x])
            if h == 0:
                if x >= 59:
                    m.L[0, y, x] = deep_t[(x * 3 + y * 11) % 6]
                    m.L[1, y, x] = deep_t[(x * 7 + y * 5 + 1) % 6]
                    m.L[2, y, x] = 0
                continue
            m.L[1, y, x] = 0
            if h == 2:
                # Upper Watch Terrace: luminous pale stone on Grave Glass & PC forecourt, weathered pave on wings
                if 17 <= x <= 28 or 33 <= x <= 43:
                    m.L[0, y, x] = plaza_t[(x + y) % 2]
                else:
                    m.L[0, y, x] = pave_t[(x * 5 + y * 7) % 8]
            else:
                is_ave = (
                    (cx - 3 <= x <= cx + 3 and 24 <= y <= 57) or        # Central Lantern Promenade (N <-> S)
                    (0 <= x <= 75 and 32 <= y <= 36) or                 # Grand East-West Watch Road (Hindmoor <-> Jawbone!)
                    (15 <= x <= 61 and 24 <= y <= 27) or                # Upper Promenade Quay
                    (46 <= x <= 60 and 44 <= y <= 48)                   # Approach to Odessa's SE Pier
                )
                if is_ave:
                    m.L[0, y, x] = pave_t[(x * 3 + y * 5) % 8]
                elif 18 <= x <= 57 and 38 <= y <= 49:
                    m.L[0, y, x] = low_t[(x * 3 + y * 7) % 4]
                else:
                    m.L[0, y, x] = grv_t if (x + y) % 3 else drk_t

    # Gold Inlay Borders framing the Grave Glass Plaza & Central Lantern Promenade Square!
    for y in range(12, 19):
        for x in range(34, 43):
            if m.cliff[y, x]:
                continue
            on_t, on_b, on_l, on_r = (y == 12), (y == 18), (x == 34), (x == 42)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)

    # Cantilevered Timber Mooring Pier over SE Fog Chasm for Odessa's Gale Post Skiff!
    br_rects = [
        P6A._paint_bridge_h(m, 59, 64, 45, 47, style='fw'),
    ]

    # --- 2. 1:2:3 Watch-Town Skyline (Grave Glass, PC Exterior, House of Echoes, Warm Inns & Watchtowers!) ---
    b_rects = []
    # HERO NORTH FOCAL LANDMARK (`cx=38`): THE GRAVE GLASS — obsidian & bone standing gatehouse + twin watchtowers!
    P6A._stamp_into(m, W, H, 'gt_gate6', 32, 3, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 29, 5, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 44, 5, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'mn_mirror', 35, 10, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'mn_mirror', 40, 10, solid=True, top_rows=1)

    # WEST CIVIC TERRACE (`ht=2`):
    # HERO SERVICE: Vigil Pokémon Center (`cv_pc` 7x7 at (19, 9) -> EXACT door `(22, 15)` -> HealingSpot `[770, 22, 16]`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 19, 9, solid=True, top_rows=3, record_bldg=b_rects)
    # Embalmer's Apothecary & Watchman's Cottage beside PC
    P6A._stamp_into(m, W, H, 'sh_cot', 9, 9, solid=True, top_rows=3, record_bldg=b_rects)

    # EAST TERRACE (`ht=2`):
    # HERO CIVIC BUILDING: Vigil's House of Echoes (`gl_hall` 11x13 at (50, 3) -> 1:2:3 tall skyline!)
    P6A._stamp_into(m, W, H, 'gl_hall', 50, 3, solid=True, top_rows=5, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_books', 63, 8, solid=True, top_rows=3, record_bldg=b_rects)

    # LOWER LANTERN PROMENADE (`ht=1`): Warm Inns, Mirror-Polishers, Barrow Memorial Garden & Twin South Watchtowers!
    P6A._stamp_into(m, W, H, 'sp_inn', 22, 38, solid=True, top_rows=3, record_bldg=b_rects)     # Warm Lantern-Watch Inn
    P6A._stamp_into(m, W, H, 'sp_tav', 15, 38, solid=True, top_rows=3, record_bldg=b_rects)     # Embalmers' Hearth Tavern
    P6A._stamp_into(m, W, H, 'sp_bake', 29, 39, solid=True, top_rows=3, record_bldg=b_rects)    # Pilgrim Bread-House
    P6A._stamp_into(m, W, H, 'gl_graves', 45, 38, solid=True, top_rows=1)                       # Vigil Barrow Memorial Garden!
    P6A._stamp_into(m, W, H, 'cv_customs', 56, 23, solid=True, top_rows=3, record_bldg=b_rects) # Mirror-Polishers' Guild!
    P6A._stamp_into(m, W, H, 'sp_cloth', 8, 24, solid=True, top_rows=3, record_bldg=b_rects)    # Shroud & Cloak Weaver
    # Twin South Watchtowers flanking the Yesterday's Road Gate!
    P6A._stamp_into(m, W, H, 'gt_tower', 31, 48, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gt_tower', 42, 48, solid=True, top_rows=3, record_bldg=b_rects)
    # Odessa's Moored Gale Post Skiff hovering off the SE Pier!
    P6A._stamp_into(m, W, H, 'lm_airship', 65, 45, solid=True, top_rows=1)

    # Vigil Lantern Promenade, Bone Standards, Bone-Carter Carts & Braziers!
    for lx, ly in (
        (34, 15), (42, 15), (18, 15), (26, 15), (48, 15), (62, 15),
        (34, 25), (42, 25), (34, 37), (42, 37), (34, 46), (42, 46),
        (14, 31), (25, 31), (51, 31), (62, 31), (58, 44), (58, 48),
    ):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    for bx, by in ((33, 12), (43, 12), (33, 52), (43, 52)):
        P6A._stamp_into(m, W, H, 'fw_brazier', bx, by, solid=True, top_rows=1)
    for bnx, bny in ((31, 12), (45, 12), (30, 50), (46, 50)):
        P6A._stamp_into(m, W, H, 'wr_ban_bone', bnx, bny, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'wr_bonecart', 26, 48, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 34, 42, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 17, 15, solid=True, top_rows=1)

    # Outer Twilight Pine Border framing Vigil's canyon walls
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:4, 0:76] = True
    canopy[4:31, 0:6] = True
    canopy[38:58, 0:5] = True
    canopy[4:31, 70:76] = True
    canopy[38:42, 70:76] = True
    canopy[53:58, 5:31] = True
    canopy[53:58, 45:59] = True
    P6C._fill_twilight_canopy(m, W, H, canopy, rng)

    # Subtle twilight aurora veil ONLY along the SE abyss chasm!
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for y in range(42, 56):
        for x in range(60, 74):
            if m.ht[y, x] == 0 and m.L[2, y, x] == 0 and (x * 5 + y * 7) % 3 == 0:
                m.L[2, y, x] = veil_t[(x + y) % 3]

    Lr = RC.resolve(m.L, TID_LUMEN)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py NW-Key-Light Directional Cast Shadows, Cliff-Foot AO & Pier Shadows! ---
    avoid = (
        [(22, 15), (22, 16), (22, 17)]
        + [(x, 57) for x in range(36, 41)]
        + [(0, y) for y in range(32, 37)]
        + [(75, y) for y in range(32, 37)]
        + [(x, 11) for x in range(36, 40)]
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
    print(f'  [770 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Canonical Ch14/Ch15 Events (Live T770_PC -> 771, Grave Glass, Siege News, Unquiet Elector, Odessa!) ---
    E = []
    # LIVE DOOR -> 771 Vigil Pokémon Center (`T770_PC`, HealingSpot `[770, 22, 16]`!)
    E.append({
        'type': 'door', 'name': 'Vigil Pokémon Center', 'at': [22, 15],
        'link': 'T770_PC', 'arrive': [22, 16, 'down'],
    })
    # Guarded North Gate (The Grave Glass) -> 760 The Obsidian Barrows
    P6A._warp_strip(
        E, 'Grave Glass North Portal', [(x, 11) for x in range(36, 40)],
        760, 34, 52, 'up', se='Door enter',
        blocked='Grave Glass Watcher: Beyond the bone-framed Grave Glass lie the Obsidian Barrows under an upside-down desert sky.'
    )
    # Guarded South Gate -> 772 Yesterday's Road
    P6A._warp_strip(
        E, 'South Gate to Yesterdays Road', [(x, 57) for x in range(36, 41)],
        772, 34, 4, 'down', se='Door enter',
        blocked='South Gate Watchman: Yesterday\'s Road south counts down to zero and back up again toward Lucent.'
    )
    # Guarded West Moor Gate -> 781 Hindmoor
    P6A._warp_strip(
        E, 'West Gate to Hindmoor', [(0, y) for y in range(32, 37)],
        781, 66, 28, 'left', se='Door enter',
        blocked='Moor-Watchman: Hindmoor\'s fog and standing pools lie west on the road to Gravenmoor.'
    )
    # Guarded East Ridge Gate -> 780 The Jawbone Ridge
    P6A._warp_strip(
        E, 'East Gate to Jawbone Ridge', [(75, y) for y in range(32, 37)],
        780, 4, 28, 'right', se='Door enter',
        blocked='Ridge-Watchman: The white teeth of Jawbone Ridge climb east toward the war-smoke over Skaldfast.'
    )

    # CANON CH14 BEAT: Embalmer at the Grave Glass (`V135 == 0 -> 1`, `story/33_SCRIPT_CH14.md` L43-49!)
    grave_embalmer_rb = (
        f'if $game_variables[{V_CH14_STEP}].to_i == 0\n'
        '  pbMessage(_INTL("Vigil Embalmer: North? Through the Grave Glass? Living folk go through now and then. Mind you come out the far side the same shape."))\n'
        '  pbMessage(_INTL("Vigil Embalmer (squinting at you): ...Huh. You don\'t show up right in it. Not wrong. Just thin. Like you\'ve been through before."))\n'
        '  pbMessage(_INTL("(Under your collar, the scar is cool. For once, it\'s the glass that\'s warm.)"))\n'
        f'  $game_variables[{V_CH14_STEP}] = 1\n'
        'else\n'
        '  pbMessage(_INTL("Vigil Embalmer: The Grave Glass remembers every face that crosses between Ossaria\'s sand and Antumbra\'s twilight. Yours still gleams warm in the frame."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Grave Glass Embalmer', 'at': [38, 13],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': grave_embalmer_rb}]}],
    })

    # CANON CH15 BEAT: Gale Post Courier & Siege of Skaldfast Notice Board (`V136 == 1 -> 2`, `story/34_SCRIPT_CH15.md` L119-131!)
    siege_courier_rb = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 1\n'
        '  pbMessage(_INTL("Gale Post Courier (white with road dust, pinning a notice): THE SIEGE OF SKALDFAST!"))\n'
        '  pbMessage(_INTL("Courier: Ashkaar\'s dragons have ringed the fortress and burned the sled-road on the Mast Glacier. A sortie on the Rimed Sands was repulsed. Taken by Ashkaar..."))\n'
        '  pbMessage(_INTL("Courier (quietly): ...Warden Anja Sorrel of Rimeholt. Gale Post says you knew her. I\'m sorry. She went west from the seams with a list."))\n'
        f'  $game_variables[{V_CH15_STEP}] = 2\n'
        'else\n'
        '  pbMessage(_INTL("Gale Post Courier: Every dispatch from the front passes through Vigil\'s board before heading into Antumbra. Odessa\'s skiff is moored down at the south-east cliff pier."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Gale Post Siege Courier', 'at': [18, 16],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': siege_courier_rb}]}],
    })

    # CANON TRIAL QUEST HOOK: `OS_UNQUIET_ELECTOR` + `OS_YAMASK` (Galarian Yamask) at House of Echoes Courtyard!
    elector_rb = (
        'if defined?(pf_trial_talk) && (Prismfall::Trials::Talk.exists?(:OS_UNQUIET_ELECTOR) rescue false)\n'
        '  pf_trial_talk(:OS_UNQUIET_ELECTOR)\n'
        f'elsif $game_switches[{S_ELECTOR_770}]\n'
        '  pbMessage(_INTL("Vigil Embalmer: One clean ballot in the urn, and the old Elector finally tipped his hat and returned behind the mirror. Tomb-law wins the day over the Synod!"))\n'
        'else\n'
        '  pbMessage(_INTL("Vigil Embalmer: A dead Ossarian Elector keeps walking out of his tomb-mirror to vote! The Veiled Synod claims his reflection, but Vigil says our dead are Vigil\'s."))\n'
        '  if pbConfirmMessage(_INTL("Witness the Unquiet Elector\'s final ballot right here in the House of Echoes courtyard?"))\n'
        '    pbSEPlay("Mining ping", 70, 120) rescue nil\n'
        '    pfm_flash(255, 225, 130, 12, 160)\n'
        '    pbMessage(_INTL("The translucent Elector drops a dry clay shard into the bronze urn, nods gravely to you, and dissolves in gold dust — leaving his Galarian Yamask happily rattling beside the rail!"))\n'
        '    Pokemon.play_cry(:YAMASK)\n'
        '    pbReceiveItem(:SPELLTAG)\n'
        f'    $game_switches[{S_ELECTOR_770}] = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'House of Echoes Embalmer', 'at': [53, 17],
        'pages': [{'graphic': {'sprite': 'NPC 07', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': elector_rb}]}],
    })
    E.append(P6A._npc('Unquiet Elector Echo', [56, 17], 'NPC 14', 'left', [
        'A translucent Ossarian nobleman holds a cracked slate ballot in both hands.',
        'Unquiet Elector: "I never got to cast the vote that would have stopped Kassan\'s grandfather. One ballot, traveller — then I\'ll sleep."',
    ], opacity=150))
    E.append(P6A._follower('Elector Galarian Yamask', [58, 17], 'YAMASK_1', 'left',
                           'Yamask proudly carries a rune-carved Ossarian tomb-shard along the House of Echoes balustrade!'))

    # CANON HANGOUT: ODESSA AT THE GALE POST SKIFF MOORING (`story/34_SCRIPT_CH15.md` L111!)
    odessa_rb = (
        'pbMessage(_INTL("\\\\pf[ODESSA,happy]Odessa: Mail\'s mail! I fly both sides\' letters out of Vigil\'s cliff pier now — same sack, read nothing, know everything."))\n'
        'ch = pbMessage(_INTL("Want a Gale Post skiff hop, or just here for Mail Call?"), [_INTL("Fly to Gravenmoor (380)"), _INTL("Fly to Cragholm (360)"), _INTL("Just catching up")], 3)\n'
        'if ch == 0 && pbRgssExists?("Data/Map380.rxdata")\n'
        + '  ' + P6A._transfer_rb(380, 16, 37, 'down', se='Door enter').replace('\n', '\n  ') + '\n'
        'elsif ch == 1 && pbRgssExists?("Data/Map360.rxdata")\n'
        + '  ' + P6A._transfer_rb(360, 44, 34, 'down', se='Door enter').replace('\n', '\n  ') + '\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Keep your boots dry in the Barrows, kid. You\'d be amazed what a war says in its letters home."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Odessa Gale Post Mooring', 'at': [62, 46],
        'pages': [{'graphic': {'sprite': 'ODESSA', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': odessa_rb}]}],
    })

    # Borderland Cultural Residents, Signs & Collectibles
    E.append(P6A._npc('Mirror-Polisher Artisan', [58, 32], 'NPC 09', 'down', [
        'Mirror-Polisher: Ossaria brings us raw obsidian from the Cinderglass; Antumbra teaches us how to silver the backs so echoes speak clear.',
    ]))
    E.append(P6A._npc('Watchman Innkeeper', [25, 47], 'NPC 08', 'up', [
        'Innkeeper: Warm date-tea and salted lamb for every living traveller! The dead don\'t tip, though they do keep the drafts down.',
    ]))
    E.append(P6A._npc('Synod Medium', [43, 41], 'trainer_CHANNELER', 'left', [
        'Synod Medium: Stand on Vigil\'s promenade at dusk and look straight up — when the Glass is thin, Ossaria\'s dunes hang upside down across the clouds.',
    ]))
    E.append(P6A._sign('Vigil Welcome Sign', [34, 43],
                       'VIGIL — The Watch Kept Over the Dead (Borderland I, Antumbra/Ossaria). ↑ The Grave Glass (760) · NW Pokémon Center (771) · NE House of Echoes · SE Gale Post Pier.'))
    E.append(P6A._sign('Vigil Center Board', [17, 16],
                       'VIGIL POKÉMON CENTER & GALE POST BOARD — Antumbra-Slate / Ossaria-Ochre Waystation.'))
    E.append(P6A._item_ball([11, 34], 'SOFT_SAND' if False else 'SOFTSAND', 'Item 770 SoftSand'))
    E.append(P6A._item_ball([64, 17], 'DUSKSTONE', 'Item 770 DuskStone'))
    E.append(P6A._hidden_item([51, 47], 'REAPERCLOTH', 'Hidden 770 ReaperCloth'))

    P6A._seal_cells(Lr, TID_LUMEN, [(34, 43), (17, 16)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_LUMEN, E, start=(38, 54), label='770 Vigil',
        check_rubric=True, outdoor=True,
        must_be_clear=[(38, 54), (38, 57), (22, 15), (22, 16), (38, 11), (0, 34), (75, 34), (61, 46)],
    )

    spec = {
        'id': 770,
        'name': 'Vigil',
        'parent': 360,
        'bgm': 'Lerucean Town',
        'field': None,
        'tone': [-8, -8, 10, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': VIGIL_HEAL_SPOT,
            'MapPosition': VIGIL_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    P6A._write_spec(770, Lr, spec, '770_vigil.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_waystations.py (Batch 6D): 770 Vigil (76x58, TS 60, live T770_PC -> 771).\n')
    return Lr


# =================================================================================================
# 8. MAP 771 — VIGIL POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Antumbra-Slate / Ossaria-Ochre!)
# =================================================================================================
def build_771():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py` (ZERO edits to pckit.py!):
    Antumbra-Slate / Ossaria-Ochre Vigil-Lantern Sanctuary:
      - 3-tile vaulted dark Antumbra-slate stone-brick back wall, crimson gothic lancet windows,
        golden Ossarian banners, stone pilasters & glowing gothic vigil lanterns!
      - Value-separated `DARK_CHARCOAL_STONE` flanks, warm Ossarian `WARM_ASHLAR_TILE` West Hearth Apron,
        luminous `STONE_DIAMOND_FLOOR` central Healing Sanctuary dais & vestibule!
      - Ossarian `TERRACOTTA_CARAVAN_RUG` central runner + Antumbran `SILVER_DIAMOND_CARPET` wing rugs!
      - 7-wide unobstructed `sandstone` travertine Healing Sanctuary (`0x8f` spotless counter!),
        canonical Ch14/Ch15 Wardens' Circular Screen, West Embalmer Tea Hearth & Fossil Case, East
        Synod Mirror-Archive Desk & Notice Board, automatic TS 34 cast shadows, **0px black void**!"""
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
    # Hybrid Antumbra-Slate / Ossaria-Ochre Vigil-Lantern Regional Skin!
    cfg = dict(PCK.THEMES['gravenmoor'])
    cfg['banner_l'] = PCK.BANNER_GOLD_L
    cfg['banner_r'] = PCK.BANNER_GOLD_R
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['lamp'] = PCK.GOTHIC_LANTERN
    cfg['tone'] = [4, -2, -4, 4]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Antumbra-Slate & Ossaria-Ochre Floors!
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 19, fy1, z=0, mask=floor)
    for y in range(fy0, 8):
        for x in range(1, 6):
            if floor[y, x]:
                L[0, y, x] = PCK.WARM_ASHLAR_TILE       # Warm Ossarian Ochre Hearth Apron!
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Ossarian Terracotta Center Runner + Antumbra Silver-Diamond Wing Rugs!
    PCK._put_rug(L, PCK.TERRACOTTA_CARAVAN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 14, 7, 19, 11, z=1, mask=floor)

    # 3-Tile Vaulted Antumbra-Slate Back Wall + Crimson Gothic Windows + Gold Banners!
    PCK._put_grid_force(L, PCK.GOTHIC_LANCET_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.BANNER_GOLD_L, 5, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GOTHIC_LANCET_WIN, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North 7-Wide Unobstructed Ossarian Sandstone Healing Sanctuary!
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'sandstone', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='terra_ficus')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Ossarian Embalmer's Warm Tea Hearth, Fossil Reliquary & Velvet Bench!
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_grid_force(L, PCK.FOSSIL_CASE_A, 4, 4, z_rows=(2, 1))
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_BLK, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Vigil Watch-Table, Synod Tomb-Law Bookcase & Notice Board!
    PCK._put_pair_prop(L, PCK.MARBLE_BUST, 17, 4)
    PCK._put_pair_prop(L, PCK.CRIMSON_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537; L[2, 8, 17] = 4541; L[2, 8, 18] = 4557
    L[1, 8, 19] = 4077
    PCK._put_grid_force(L, PCK.MAHOGANY_BOOKCASE, 16, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Canonical Wardens' Circular Screen (`story/33_SCRIPT_CH14.md` L52 + `story/34_SCRIPT_CH15.md` L133!)
    circular_rb = (
        f'if $game_switches[{S_CH14_GROUDON}] || $game_variables[{V_CH15_STEP}].to_i >= 1\n'
        '  pbMessage(_INTL("WARDENS\' CIRCULAR — Vigil Feed (Act IV):"))\n'
        '  pbMessage(_INTL("Sahar: \'Duneholt\'s well is at four feet and rising. I\'m not crying, it\'s the dust.\'"))\n'
        '  pbMessage(_INTL("Kaito: \'Congratulations.\'  /  Sahar: \'I said it\'s the dust.\'"))\n'
        'else\n'
        '  pbMessage(_INTL("WARDENS\' CIRCULAR — Vigil Feed (Act IV):"))\n'
        '  pbMessage(_INTL("Juno: \'IS ANYONE ELSE\'S MIRROR DOING THE WINGS THING.\'"))\n'
        '  pbMessage(_INTL("Kaito: \'Yes. Ignore it.\'  /  Celestine: \'Do NOT ignore it.\'"))\n'
        'end'
    )
    board_rb = (
        'pbMessage(_INTL("VIGIL WAYSTATION BOARD — Antumbra/Ossaria Borderland I:"))\n'
        'pbMessage(_INTL("1. THE GRAVE GLASS (North Gate): Crossing into the Obsidian Barrows flips the sky — watch your reflection."))\n'
        'pbMessage(_INTL("2. HOUSE OF ECHOES (East Terrace): Seek the Vigil Embalmer regarding the Unquiet Elector."))\n'
        'pbMessage(_INTL("3. GALE POST PIER (SE Cliff): Odessa\'s mail skiff operates direct hops to Cragholm and Gravenmoor."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("A spiced Ossarian kettle steams gently beside the velvet vigil bench. Rest for a spell?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Warmth returns to your boots — your whole team looks steady for the Barrows!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T770_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T770_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T770_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Vigil Wardens Circular', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': circular_rb}]}]},
        {'type': 'event', 'name': 'Vigil Waystation Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Vigil Tea Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Vigil Tea Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Ossarian Caravan-Scribe', anc['npc_spots'][0], 'NPC 14', 'right', [
            'Caravan-Scribe: Sandstone counter from Duneholt, dark slate walls from Antumbra — Vigil\'s Center is built half for the living and half for keeping the chill off.',
        ]),
        P6A._npc('Synod Lantern-Acolyte', anc['npc_spots'][1], 'NPC 07', 'left', [
            'Acolyte: Check the Wardens\' Circular screen on the back wall whenever you pass through Vigil — even the Wardens are seeing six wings in their mirrors now.',
        ]),
        P6A._npc('Bone-Road Scout', anc['npc_spots'][2], 'NPC 20', 'up', [
            'Scout: If you\'re bound for the Obsidian Barrows or Hindmoor, keep a Ghost-resist or Dark counter handy for :INVERSE fields!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 771 Vigil PC')
    P6A._verify_sprites_exist(events, '771 Vigil Pokémon Center')
    P6A._check_ruby_syntax(events, '771 Vigil Pokémon Center')

    spec = {
        'id': 771,
        'name': 'Vigil Pokémon Center',
        'parent': 770,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': VIGIL_HEAL_SPOT, 'MapPosition': VIGIL_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'gravenmoor',
        '_layout': 'vigil_slate_ochre',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 771 Vigil Pokémon Center (21x16)')
    print(f'  [771 Vigil PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '771.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '771_vigil_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6d_waystations.py (Batch 6D): 771 Vigil Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/771.npy')
    return L


# =================================================================================================
# 9. MAP 850 — MOTHWELL (74x56, TS 55 PF Rejuv City, Outdoor Nadir/Elowen Lantern-Moth Canal Town)
# =================================================================================================
def build_850():
    """Mothwell (Borderland F, Nadir/Elowen — The Rootdeep): Charming amber-lantern-lit border town
    famed for hand-sized luminous moths drawn to its warm streetlamps & underground root-river canal!
    Features:
      - Central Root-River Canal (`y=26..34`) crossed by 3 warm timber bridges with `depthkit.py` shadows,
        moored Nadir skiffs, lamp glints, and fluttering `Followers/FROSMOTH`, `VOLCARONA`, `MOTHIM`!
      - Upper North Village Terrace (5-row cliffs `rw5_d6` & `lmw5_d6`): Mothwell Pokémon Center (`cv_pc`,
        exact door `(26, 15)` -> LIVE link `T850_PC` -> 851! `HealingSpot: [850, 26, 16]`), Moth-Silk Guildhall
        (`gl_hall` 11x13), Amber Canal Inn (`sp_inn`), Silk Shop (`sp_cloth`) & Honey-Lantern Bakery (`sp_bake`)!
      - SW Hay Barn Yard: stacked `pf_hayrick` bales with Snorlax-sized dent -> exact visible **`SNORLIUMZ`**!
      - SE Lantern-Pool Spring: glowing Morelull spring -> static **`Morelull "Lamp"` (Lv 74)** + **Glassfall Sliver #4**!
      - Interactive "Lantern Moths" 3-River-Lantern relighting sidequest (`S769..S771` -> `SILVERPOWDER`), canon
        Lantern-boy Fen & Posy, plus 2 verified PBS trainers (`[BUGCATCHER, Jasper]` & `[PICNICKER, Hattie]`)!"""
    W, H = 74, 56
    cx = 37
    rng = random.Random(85001)
    kdict = {1: 'rw5_d6', 2: 'lmw5_d6', 'default': 'rw5_d6'}
    m = K.RMap(W, H, TID_CITY, seed=85001, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted Root-River Canal & Upper Amber-Lantern Village Terrace (5-Row Cliffs!) ---
    # ht=0: Luminous Underground Root-River Canal flowing east-west across Mothwell (`y=26..34`)
    # ht=1: North & South Canal Quays, SW Hay Barn Yard (`x=8..25, y=36..51`), SE Lantern-Pool Spring (`x=50..66, y=36..51`),
    #       West Blindwater Trail (`x=0..10, y=19..25`), East Gloamwood Verge Trail (`x=64..73, y=19..25`)!
    # ht=2: Upper North Lantern Terrace (`x=8..66, y=3..17` — houses PC `(26, 15)`, Moth-Silk Guildhall, Inns!)
    m.ht[:] = 1
    m.ht[26:35, 0:74] = 0         # Flowing Root-River Canal bisecting Mothwell!
    # Organic riverbank coves & lantern-pool spring alcove!
    m.ht[26:28, 8:12] = 1; m.ht[33:35, 28:32] = 1
    m.ht[26:28, 60:64] = 1; m.ht[33:35, 42:46] = 1

    # Upper North Lantern Terrace (5-row stone retaining wall overlooking the canal!)
    m.ht[3:18, 8:66] = 2
    m.ht[14:18, 8:12] = 1
    m.ht[14:18, 62:66] = 1

    # Two Grand 5-Row Canal-Terrace Staircases (`ylip = 17`!)
    m.stairs(24, 17, w=5, n=5, c='d')   # West PC Forecourt Grand Stair (aligned straight with cv_pc door 26, 15!)
    m.stairs(46, 17, w=5, n=5, c='d')   # East Guildhall & Lantern-Pool Stair

    m.cls[:] = '.'
    m.cls[m.ht == 0] = 'w'
    m.cliffs()
    m.paint()

    # Paint Root-River Canal (`Ocean` shallow banks + `Sea deep` glowing dark center stream!)
    canal_mask = (m.ht == 0)
    P6A._paint_auto_mask(m, canal_mask, 'Ocean', 'rejuvenation', cls_char='w')
    deep_canal = np.zeros((H, W), dtype=bool)
    deep_canal[28:33, 0:74] = True
    deep_canal &= canal_mask
    P6A._paint_auto_mask(m, deep_canal, 'Sea deep', 'rejuvenation', cls_char='W')

    # Value-separated warm canal flagstones (Tier 2), cobbled quays (Tier 1), and earthy barn/spring yards!
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            if m.ht[y, x] == 2:
                m.L[0, y, x] = flg_t
                m.cls[y, x] = 'f'
            else:
                is_quay = (
                    (0 <= x <= 73 and 21 <= y <= 25) or                  # North Canal Lantern Quay (West <-> East Gates!)
                    (8 <= x <= 66 and 35 <= y <= 38) or                  # South Canal Promenade
                    (cx - 2 <= x <= cx + 2 and 35 <= y <= 55) or         # South Rootdeep Boulevard!
                    (12 <= x <= 26 and 38 <= y <= 41) or                 # SW Hay Barn Approach
                    (48 <= x <= 62 and 38 <= y <= 41)                    # SE Lantern-Pool Approach
                )
                if is_quay:
                    m.L[0, y, x] = cob_t
                    m.cls[y, x] = 'c'
                elif x <= 27 and y >= 39:
                    m.L[0, y, x] = grv_t
                    m.cls[y, x] = 'd'
                else:
                    m.L[0, y, x] = drk_t
                    m.cls[y, x] = 'm'

    # 3 Warm Timber Canal Bridges spanning the Root-River (`depthkit.py` under-bridge shadows!)
    br_rects = [
        P6A._paint_bridge_v(m, 14, 16, 25, 35, style='fw'),   # West Boatmen's Canal Bridge
        P6A._paint_bridge_v(m, 35, 39, 25, 35, style='fw'),   # Central Grand Amber-Lantern Canal Bridge (`cx=37`!)
        P6A._paint_bridge_v(m, 57, 59, 25, 35, style='fw'),   # East Lantern-Pool Bridge
    ]

    # --- 2. 1:2:3 Amber-Lantern Town Skyline, Hay Barn Yard & Glowing Morelull Lantern-Pool! ---
    b_rects = []
    # Upper North Terrace (`ht=2`):
    # HERO SERVICE: Mothwell Pokémon Center (`cv_pc` 7x7 at (23, 9) -> EXACT door `(26, 15)` -> HealingSpot `[850, 26, 16]`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 23, 9, solid=True, top_rows=3, record_bldg=b_rects)
    # HERO CIVIC BUILDING: Moth-Silk Guildhall (`gl_hall` 11x13 at (42, 3) -> 1:2:3 skyline!)
    P6A._stamp_into(m, W, H, 'gl_hall', 42, 3, solid=True, top_rows=5, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_inn', 13, 8, solid=True, top_rows=3, record_bldg=b_rects)    # Warm Amber Canal Inn
    P6A._stamp_into(m, W, H, 'sp_bake', 32, 9, solid=True, top_rows=3, record_bldg=b_rects)   # Dusk-Honey Bakery
    P6A._stamp_into(m, W, H, 'sp_cloth', 55, 8, solid=True, top_rows=3, record_bldg=b_rects)  # Moth-Silk Weaver's Shop

    # South-West Hay Barn Yard (`SNORLIUMZ` hay-dent landmark!)
    P6A._stamp_into(m, W, H, 'sh_cot', 10, 41, solid=True, top_rows=3, record_bldg=b_rects)   # Mothwell Timber Hay Barn
    for hx, hy in ((19, 43), (22, 43), (19, 47), (22, 47), (12, 49)):
        P6A._stamp_into(m, W, H, 'pf_hayrick', hx, hy, solid=True, top_rows=1)

    # South-East Glowing Lantern-Pool Spring (`Morelull "Lamp"` + Glassfall Sliver #4!)
    P6A._stamp_into(m, W, H, 'pf_fountain', 54, 42, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'pf_shrine', 61, 41, solid=True, top_rows=1)
    # South Canal Cottages
    P6A._stamp_into(m, W, H, 'sp_fish', 28, 42, solid=True, top_rows=2, record_bldg=b_rects)  # River-Boatman's Smokehouse
    P6A._stamp_into(m, W, H, 'gl_cot', 42, 41, solid=True, top_rows=3, record_bldg=b_rects)   # Moth-Keeper's Cottage

    # Moored Root-River Skiffs, Warm Amber Streetlamps & Water Lamp Reflections!
    P6A._stamp_into(m, W, H, 'hb_boat1', 21, 27, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'hb_boat2', 47, 31, solid=True, top_rows=1)
    for lx, ly in (
        (22, 15), (30, 15), (41, 15), (53, 15),
        (13, 23), (17, 23), (34, 23), (40, 23), (56, 23), (60, 23),
        (13, 35), (17, 35), (34, 35), (40, 35), (56, 35), (60, 35),
        (52, 44), (60, 44), (56, 47), (34, 49), (40, 49),
    ):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'pf_signpost', 33, 39, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 21, 15, solid=True, top_rows=1)

    # Dense Elowen-Nadir Overlapping Forest Canopy around Mothwell's perimeter!
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:4, 0:74] = True
    canopy[4:20, 0:8] = True
    canopy[36:56, 0:8] = True
    canopy[4:20, 66:74] = True
    canopy[36:56, 66:74] = True
    canopy[51:56, 8:34] = True
    canopy[51:56, 41:66] = True
    _fill_warm_canopy(m, W, H, canopy, rng)

    # Warm lamp glints on canal & mossy yard flora (ZERO weeds on paved flags/cobbles!)
    accents = [P1('gr_clover0'), P1('gr_clover1'), P1('nt_fern0'), P1('nt_fern1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if m.ht[y, x] == 0 and (x * 11 + y * 7) % 15 == 0:
                m.L[1, y, x] = P1('hb_glint%d' % ((x + y) % 4))
            elif m.ht[y, x] >= 1 and m.cls[y, x] in ('d', 'm') and rng.random() < 0.24:
                m.L[1, y, x] = accents[(x * 5 + y * 11) % len(accents)]

    Lr = RC.resolve(m.L, TID_CITY)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, Cliff-Foot AO & Canal Bridge Under-Shadows! ---
    avoid = (
        [(26, 15), (26, 16), (26, 17)]
        + [(0, y) for y in range(21, 26)]
        + [(73, y) for y in range(21, 26)]
        + [(x, 55) for x in range(35, 40)]
    )
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CITY,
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
    print(f'  [850 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Canonical Ch18 Events (Live T850_PC -> 851, SNORLIUMZ, Morelull "Lamp", Sliver #4, Lantern Moths, 2 Trainers!) ---
    E = []
    # LIVE DOOR -> 851 Mothwell Pokémon Center (`T850_PC`, HealingSpot `[850, 26, 16]`!)
    E.append({
        'type': 'door', 'name': 'Mothwell Pokémon Center', 'at': [26, 15],
        'link': 'T850_PC', 'arrive': [26, 16, 'down'],
    })
    # Guarded West Underground River Gate -> 840 The Blindwater
    P6A._warp_strip(
        E, 'West Gate to Blindwater', [(0, y) for y in range(21, 26)],
        840, 64, 24, 'left', se='Door enter',
        blocked='Root-Boatman: The Blindwater cavern west leads back down toward Underveil and the Lightless Deep.'
    )
    # Guarded East Gloamwood Trail -> 841 The Gloamwood Verge
    P6A._warp_strip(
        E, 'East Gate to Gloamwood Verge', [(73, y) for y in range(21, 26)],
        841, 4, 24, 'right', se='Door enter',
        blocked='Moth-Keeper: East lies the Gloamwood Verge — the dusk has crept all the way down from Gloaming, and Prince Caedmon\'s Thornguard have posted a barrier.'
    )
    # Guarded South Trail -> 680 The Rootdeep
    P6A._warp_strip(
        E, 'South Trail to Rootdeep', [(x, 55) for x in range(35, 40)],
        680, 34, 4, 'down', se='Door enter',
        blocked='Root-Courier: The root-mine stairs south descend toward Lanternroot and the Rootdeep.'
    )

    # CANON VISIBLE Z-CRYSTAL: `SNORLIUMZ` in the Hay Barn's Snorlax-sized dent (`TRIAL_EVENTS.yaml` L614!)
    E.append(_z_crystal_event(
        850, [21, 45], 'SNORLIUMZ',
        'A warm crystal sliver gleams inside a huge Snorlax-sized dent in the hay bales — requires 16 Warden Badges to claim.',
        'In the dent in the hay, warm, as if something huge had just got up: a sliver of glass.',
        'Only a warm, Snorlax-sized hollow in the golden hay bales remains.',
        req_badges=16, name='Z-Crystal: SNORLIUMZ',
    ))

    # CANON STATIC EVENTMON: `Morelull "Lamp"` (Lv 74, Effect Spore) at the SE Lantern-Pool Spring (`story/37_SCRIPT_CH18.md` L149!)
    E.append(P6D._static_wild_event(
        'Morelull Lamp', [56, 46], 'MORELULL', 74, S_MORELULL_850,
        [
            'The Lantern-Pool spring glows from beneath with warm amber-gold spores!',
            'Hovering brightest of all above the water\'s edge is Morelull \\"Lamp\\", pulsing like a harbour beacon!',
        ],
        'Morelull \\"Lamp\\" twirls softly, scattering warm golden spores across Mothwell\'s lantern-pool!',
        'The Lantern-Pool spring shimmers softly with gentle amber light.',
        'CAVE', direction='down', ability='EFFECTSPORE', nickname='Lamp',
    ))

    # CANON GLASSFALL SLIVER (Ch18 #4): under the brightest light beside the SE Lantern-Pool!
    E.append(P6D._sliver_event(
        S_SLIVER_850, 4, [59, 44],
        'Directly beneath the brightest glow of the Lantern-Pool spring rests a luminous Glassfall Sliver!',
        'You lift the Glassfall Sliver from the warm amber light — the moths around the pool flutter in approval.',
        'Warm lantern-pool ripples shimmer over the smooth stones.',
        name='Lantern-Pool Sliver',
    ))

    # INTERACTIVE SIDEQUEST: "Lantern Moths" — Relight the 3 River Canal Lanterns (`S769..S771` -> `SILVERPOWDER`!)
    lamplighter_rb = (
        f'if $game_switches[{S_MOTH_LAMP_REWARD}]\n'
        '  pbMessage(_INTL("Canal Lamplighter: Look at those river lanterns glow! Every moth from the Gloamwood is dancing over the canal tonight."))\n'
        f'elsif $game_switches[{S_MOTH_LAMP_1}] && $game_switches[{S_MOTH_LAMP_2}] && $game_switches[{S_MOTH_LAMP_3}]\n'
        '  pbMessage(_INTL("Canal Lamplighter: You relit all three river lanterns along the canal! The Nadir boatmen can see the piers again — please take this bright Silver Powder!"))\n'
        '  pbReceiveItem(:SILVERPOWDER)\n'
        f'  $game_switches[{S_MOTH_LAMP_REWARD}] = true\n'
        'else\n'
        '  cnt = [769, 770, 771].count { |s| $game_switches[s] }\n'
        '  pbMessage(_INTL("Canal Lamplighter: The spreading dusk snuffed out three of our amber canal lanterns — one by the West Bridge, one by the Central Bridge, and one by the East Bridge ({1}/3 lit). Relight them for the boatmen!", cnt))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Canal Lamplighter', 'at': [34, 37],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'up'}, 'trigger': 'action', 'commands': [{'script': lamplighter_rb}]}],
    })

    def _river_lamp_ev(ev_name, at, sw_id, pos_lbl):
        rb = (
            f'if $game_switches[{sw_id}]\n'
            f'  pbMessage(_INTL("The {pos_lbl} canal lantern burns warm amber, drawing luminous hand-sized moths into gentle spirals."))\n'
            'else\n'
            f'  $game_switches[{sw_id}] = true\n'
            '  pbSEPlay("Switch", 80, 110)\n'
            f'  pbMessage(_INTL("You strike a spark and relight the {pos_lbl} canal lantern! Warm amber light spills across the dark root-river water."))\n'
            'end'
        )
        return {'type': 'event', 'name': ev_name, 'at': list(at), 'pages': [{'trigger': 'action', 'commands': [{'script': rb}]}]}

    E.append(_river_lamp_ev('West Canal Lantern', [13, 25], S_MOTH_LAMP_1, 'West Bridge'))
    E.append(_river_lamp_ev('Central Canal Lantern', [34, 25], S_MOTH_LAMP_2, 'Central Bridge'))
    E.append(_river_lamp_ev('East Canal Lantern', [56, 25], S_MOTH_LAMP_3, 'East Bridge'))

    # Fluttering Hand-Sized Luminous Moths drawn to Mothwell's Warm Amber Streetlamps!
    E.append(P6A._follower('Lantern Volcarona', [36, 23], 'VOLCARONA', 'down',
                           'Volcarona hovers lazily beside the warm canal bridge lamp, dusting the water with amber embers!'))
    E.append(P6A._follower('Lantern Frosmoth', [41, 23], 'FROSMOTH', 'left',
                           'Frosmoth fans cool silver-white scales beneath the amber glow of Mothwell\'s streetlamp.'))
    E.append(P6A._follower('Lantern Mothim', [18, 24], 'MOTHIM', 'right',
                           'Mothim circles the western bridge lantern — hand-sized and completely unafraid of travellers!'))

    # Canon Mothwell Residents (Lantern-boy Fen & Posy) + 2 Verified PBS Trainers (`BUGCATCHER, Jasper` & `PICNICKER, Hattie`)!
    E.append(P6A._npc('Lantern-boy Fen', [39, 37], 'NPC 05', 'left', [
        'Lantern-boy Fen: Look at the size of the moths by the central bridge! Biggest ones come out whenever Gloaming\'s dusk drifts south over the root river.',
    ]))
    E.append(P6A._npc('Mothwell Posy', [49, 17], 'NPC 08', 'down', [
        'Posy: We weave moth-silk right here in the Guildhall and trade it with Nadir\'s boatmen for root-river fish. Nobody sleeps hungry in Mothwell!',
    ]))
    E.append(P6B._trainer_event(
        'Bug Catcher Jasper', [15, 38], 'trainer_BUGCATCHER', 'right',
        'BUGCATCHER', 'Jasper',
        'Bug Catcher Jasper: I trekked all the way down the Rootdeep to sketch Mothwell\'s giant lantern moths! Care for a quick spar by the canal?',
        'Bug Catcher Jasper: What a luminous team! Check out the old hay barn south of here — folks say a Snorlax napped right in the bales.',
        sight=3,
    ))
    E.append(P6B._trainer_event(
        'Picnicker Hattie', [52, 37], 'trainer_PICNICKER', 'left',
        'PICNICKER', 'Hattie',
        'Picnicker Hattie: Warm amber lamps, cool canal breeze, and giant glowing moths — perfect weather for a friendly battle before Gloaming!',
        'Picnicker Hattie: Splendid battle! Don\'t miss the glowing Lantern-Pool spring just south-east of here!',
        sight=3,
    ))

    # Signage & Collectibles
    E.append(P6A._sign('Mothwell Welcome Sign', [33, 40],
                       'MOTHWELL — Where the Root River Meets the Lantern Moths (Borderland F, Nadir/Elowen). ↑ Pokémon Center (851) & Silk Guild · ← Blindwater (840) · → Gloamwood Verge (841).'))
    E.append(P6A._sign('Mothwell PC Sign', [21, 16],
                       'MOTHWELL POKÉMON CENTER — Warm Timber & Amber-Lantern Waystation.'))
    E.append(P6A._item_ball([60, 16], 'LUMINOUSMOSS', 'Item 850 LuminousMoss'))
    E.append(P6A._hidden_item([12, 48], 'HONEY', 'Hidden 850 Honey'))

    P6A._seal_cells(Lr, TID_CITY, [(33, 40), (21, 16), (13, 25), (34, 25), (56, 25)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CITY, E, start=(37, 52), label='850 Mothwell',
        check_rubric=True, outdoor=True,
        must_be_clear=[(37, 52), (37, 55), (26, 15), (26, 16), (0, 23), (73, 23), (21, 46), (56, 47)],
    )

    spec = {
        'id': 850,
        'name': 'Mothwell',
        'parent': 440,
        'bgm': 'Lerucean Town',
        'field': None,
        'tone': [10, 4, -8, 4],
        'fog': {'name': 'prismfall_spores', 'opacity': 26, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': MOTHWELL_HEAL_SPOT,
            'MapPosition': MOTHWELL_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(850, Lr, spec, '850_mothwell.yaml',
                    '# GENERATED by mapgen/layouts/batch6d_waystations.py (Batch 6D): 850 Mothwell (74x56, TS 55, live T850_PC -> 851, SNORLIUMZ + Morelull).\n')
    return Lr


# =================================================================================================
# 10. MAP 851 — MOTHWELL POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Warm Amber / Elowen Timber!)
# =================================================================================================
def build_851():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py` (ZERO edits to pckit.py!):
    Warm Nadir-Amber / Elowen-Timber Lantern-Moth Sanctuary:
      - 3-tile vaulted warm Sheridan cedar wainscoting back wall, golden tapestries, timber pilasters,
        warm cabin & amber-crimson windows, and glowing brass & gothic moth lanterns!
      - Value-separated warm oak parquet wings, rich `WARM_PARQUET_TILE` hearth nook & luminous
        `STONE_DIAMOND_FLOOR` central Healing Sanctuary dais & vestibule!
      - Warm amber `SHER_RUG` central runner + Elowen botanical `EMERALD_MOSS_RUG` flanking wing rugs!
      - 7-wide unobstructed honey-oak `wood` Healing Sanctuary (`0x8f` spotless counter!), West Lantern-Moth
        Tea Hearth & Flower Cart, East Moth-Silk & River Chart Desk, automatic TS 34 cast shadows, **0px black void**!"""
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
    # Hybrid Warm Nadir-Amber / Elowen-Timber Lantern-Moth Regional Skin!
    cfg = dict(PCK.THEMES['rimeholt'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_GOLD
    cfg['lamp'] = PCK.BRASS_LAMP
    cfg['tone'] = [14, 6, -10, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Warm Elowen-Timber & Nadir-Amber Floors!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    for y in range(fy0, 8):
        for x in range(1, 6):
            if floor[y, x]:
                L[0, y, x] = PCK.WARM_PARQUET_TILE       # Warm Amber Hearth Parquet!
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Warm Amber Center Runner + Elowen Botanical Emerald-Moss Wing Rugs!
    PCK._put_rug(L, PCK.SHER_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, 14, 7, 19, 11, z=1, mask=floor)

    # 3-Tile Vaulted Warm Sheridan Cedar Back Wall + Golden Tapestries + Timber Pilasters!
    PCK._put_grid_force(L, PCK.CABIN_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.TAPESTRY_GOLD, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_TIMBER, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.HOTEL_RED_WIN, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North 7-Wide Unobstructed Honey-Oak Healing Sanctuary!
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'wood', counter_cells, shadow_casters,
                                 pier_kind='timber', plant_key='parlor')
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 6, 5)
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 14, 5)

    # West Wing: Warm Nadir-Amber Lantern-Moth Tea Hearth, Flower Cart & Cedar Rest Bench!
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_grid_force(L, PCK.FLOWER_CART, 4, 4, z_rows=(2, 1))
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.EMERALD_MOSS_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.EMERALD_MOSS_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Moth-Silk & Root-River Chart Table, Timber Sideboard, Fishing Rods & Notice Board!
    PCK._put_pair_prop(L, PCK.FISHING_RODS, 17, 4)
    PCK._put_pair_prop(L, PCK.WOOD_BARREL, 19, 5)
    PCK._fill_rug_under(L, PCK.EMERALD_MOSS_RUG[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.CHART_TABLE, 16, 7, z_rows=(2, 1))
    L[1, 8, 19] = 4077
    PCK._put_grid_force(L, PCK.TIMBER_SIDEBOARD, 16, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.BRASS_LAMP, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("MOTHWELL CANAL TELEMETRY — Borderland F Advisory:"))\n'
        'pbMessage(_INTL("\'...root-river current steady from the Blindwater; dusk-front advancing slowly west from Gloaming; lantern-moth migration at peak luminance.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("MOTHWELL WAYSTATION BOARD — Nadir / Elowen Borderland F:"))\n'
        'pbMessage(_INTL("1. LANTERN-POOL SPRING (South-East): Home to the brightest Morelull in the Rootdeep."))\n'
        'pbMessage(_INTL("2. OLD HAY BARN (South-West): Mind the Snorlax-sized hollow in the bales!"))\n'
        'pbMessage(_INTL("3. CANAL LAMPS: Speak with the Lamplighter by the central bridge if any river lamps go dark."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Warm dusk-honey tea simmers on the cedar hearth beside the lantern bench. Rest here?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel cozy and bright-eyed — ready for the Gloamwood ahead!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T850_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T850_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T850_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Mothwell Canal Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Mothwell Waystation Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Mothwell Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Mothwell Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Nadir Root-Boatman', anc['npc_spots'][0], 'NPC 20', 'right', [
            'Boatman: Nothing like Mothwell\'s warm amber lamps after rowing twelve miles up the dark Blindwater from Underveil!',
        ]),
        P6A._npc('Gloamwood Silk-Spinner', anc['npc_spots'][1], 'NPC 08', 'left', [
            'Silk-Spinner: Our cedar walls are stained with real dusk-honey resin so the lantern moths tap gently on the panes all night.',
        ]),
        P6A._npc('Rootdeep Traveller', anc['npc_spots'][2], 'NPC 14', 'up', [
            'Traveller: East of Mothwell lies the Gloamwood Verge and Celestine\'s permanent dusk — make sure your team is healed up before facing the Thornguard!',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 851 Mothwell PC')
    P6A._verify_sprites_exist(events, '851 Mothwell Pokémon Center')
    P6A._check_ruby_syntax(events, '851 Mothwell Pokémon Center')

    spec = {
        'id': 851,
        'name': 'Mothwell Pokémon Center',
        'parent': 850,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': MOTHWELL_HEAL_SPOT, 'MapPosition': MOTHWELL_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'mothwell_amber_timber',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 851 Mothwell Pokémon Center (21x16)')
    print(f'  [851 Mothwell PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '851.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '851_mothwell_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6d_waystations.py (Batch 6D): 851 Mothwell Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/851.npy')
    return L


def build_all():
    print('=== Building Batch 6D Part B: The Hush & Waystation Towns + Bespoke PCs (808, 770, 771, 850, 851) ===')
    out = {}
    out[808] = build_808()
    out[770] = build_770()
    out[771] = build_771()
    out[850] = build_850()
    out[851] = build_851()
    print('=== Part B COMPLETE (5/5 Hush, Vigil & Mothwell maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
