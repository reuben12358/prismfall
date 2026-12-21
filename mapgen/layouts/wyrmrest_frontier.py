#!/usr/bin/env python3
"""mapgen/layouts/wyrmrest_frontier.py — Act V Batch 5E (Part B): Wyrmspine, Wyrmscar Rift,
Wyrmscar Depths (Reshiram Arc) & The Rainbow Scar (4 Maps: 872, 864, 865, 868).

Companion module `mapgen/layouts/gloamwood_frontier.py` builds the 4 Gloamwood-to-Thornwatch maps
(860, 861, 870, 871).

Native Prismfall v2 Grand Architecture Standard (ZERO automated outdoor depthkit.py cast-shadow strips!):
  - 872 The Wyrmspine (108x60, TS 55 PF Rejuv City, :DRAGONS_DEN, biome: city, rubric: true)
      * Iconic **"vertebral crags and dragon roost-poles"** marching along a soaring volcanic basalt
        ridge toward 460 Wyrmrest's Last Gate! Tall 5-row mountain cliffs (`rw5_wf` & `shs5_wf`),
        10 towering Dragon Roost-Poles (`pf_beacon`), roaring `fw_brazier` braziers, `fw_skull` bone
        cairns, `wr_ban_bone` standards, volcanic hot-spring cove hosting **Static Turtonator "Ember"
        (Lv 80, Shell Armor, S706)** & **Glassfall Sliver #3 (S707)**, secret **SE Rib-Cave Mother's
        Roost** (`Followers/SALAMENCE` + `DRAGONSCALE` + `LIFEORB`), Roost-Keeper Campfire Healer, and
        4 verified Act V Dragon/Ace Gauntlet Trainers!
      * CRITICAL WARP LANDING: `(75, 4)` is 100% unobstructed spotless walkable road directly inside
        the North Gate (matching `460_wyrmrest.yaml` South Gate!). Return North Gate -> `460 (41, 65)` up!
      * West Exit `(0, 45..49)` <-> 870 Thornwatch `(44, 21)` left!
  - 864 Wyrmscar Rift (44x40, TS 61 PF Rejuv Forge, :CAVE, biome: interior)
      * High-altitude volcanic fissure cavern east of 460 Wyrmrest with REAL animated `PF Magma` lava
        rivers & vents, 4-row obsidian/crimson walls (`cvL4`/`cvH4`), glowing prism crystal veins,
        elevated basalt & iron-grate bridges, Rift-Mouth Healing Brazier, **Sigrun's Halfway Confession
        (S709)**, North Dragon Hoard Terrace (**Glassfall Sliver #4** S708 + canonical **Hidden
        `STEELIXITE`** Mega Stone!), and Sigrun's two testing riders (`[COOLCOUPLE, Hjal & Ama]` &
        `[ASHKAAR_SOLDIER_M, Soldier, 2]`)!
      * CRITICAL WARP LANDING: `(3, 18)` is 100% unobstructed walkable cavern floor (matching
        `460_wyrmrest.yaml` East Gate!). Return West Exit -> `460 (80, 15)` left!
      * East/South Descent `(38..40, 34)` <-> 865 Wyrmscar Depths `(19, 32)` up!
  - 865 Wyrmscar Depths (39x37, TS 61 PF Rejuv Forge, :DRAGONS_DEN, biome: interior)
      * Cathedral-scale **White-Fire Volcanic Sanctum** (STRICT odd-center symmetry `W=39`, center `cx=19`!):
        symmetrical animated `PF Magma` caldera moat, twin lava-side treasure alcoves spanned by iron-grate
        bridges, grand odd 5-wide ceremonial stair (`x=17..21`, center `19`) ascending to the Elevated
        White-Flame Dais (`TER`) holding the **Draco Brazier `(19, 12)`** & **Reshiram (`Followers/RESHIRAM`
        `(19, 8)`)**!
      * Full Canonical Reshiram Arc:
          1. **Sigrun's Trial & The Oath (`!S153`)**: all 5 canon choices (`:return` / `:keep` / `:open` /
             `:ruin` / `"Whatever you want to hear."` -> `Prismfall.game_over(:GO_LIARS_PYRE)`), sets `S153=ON`,
             `V140=3`!
          2. **Reshiram Trial Boss (`S153 && !S154`)**: safely invokes `Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)`
             (fallback `WildBattle.start(:RESHIRAM, 85)`), plays Reshiram's bow to Sigrun, sets `S154=ON`,
             `V140=10`, awards `DRACOPLATE`!
          3. **Rift-Shrine Keeper (`AS_LIGHT_STONE_HOME`, S710)** + **Sigrun Flight Helper** back to Wyrmrest/Glass Dunes!
      * South Return Stair `(18..20, 34)` <-> 864 Wyrmscar Rift `(39, 32)` up!
  - 868 The Rainbow Scar (44x38, TS 55 PF Rejuv City, :RAINBOW, biome: city, rubric: true)
      * Radiant **Gloaming Fairy Imprint Bleed Canyon** north of 460 Wyrmrest where all 18 Imprints
        bleed together into prismatic light: centered on `x=22` (odd 5-wide Grand Marble Stair `x=20..24`
        aligned dead under 5x5 `lm_sun` Prism Heart `x=20..24, y=17..21`!), soaring **Frozen Crystal Wave
        (`gd_wave` 6x5)**, 6 shimmering **Crystal Spires (`gd_spire` 2x3)**, ALL 8 rainbow crystal colors,
        rainbow-bloom clearings & rare wild grass (`SH_TALL` tag=2 -> [868]!), 18-colour screen-flash
        **Heart of Eighteen Colours (Glassfall Sliver #5, S711, V140=12)**!
      * CRITICAL DUAL WARP LANDINGS:
          - South Exit `(20..24, 37)` <-> 460 Wyrmrest NW Arch `(15, 2)` down — **`(22, 34)` 100% spotless!**
          - West Exit `(0, 13..17)` -> guarded (`pbRgssExists?("Data/Map892.rxdata")`) 892 Dominar's Toll
            `(93, 49)` left — **`(2, 15)` 100% spotless** (exact landing of `892_dominars_toll.yaml` East Exit)!

Run:
    /usr/bin/python3 -I mapgen/layouts/wyrmrest_frontier.py
"""
import math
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
import lumenkit as LK  # registers lmw / cvZ / cvY / cvQ kits
from cavekit import FLOOR, TER
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK

# Read-only reuse of certified helpers (NEVER edit existing layouts!)
import crownhaven_capital as CC
import pilgrim_approach as PA
import sovereigns_ascent as SA
import wyrmrest_gym as WG
import gloamwood_frontier as GF

TID_CITY = 55
TID_FORGE = 61   # PF Rejuv Forge: animated PF Magma (slot 1), PF Cave Pool (slot 2), 4-row volcanic walls!

# Town map coordinates (design/maps.json)
POS_872 = [0, 24, 14]
POS_864 = [0, 25, 14]
POS_865 = [0, 25, 14]
POS_868 = [0, 22, 18]

# Free Batch 5E Switch Allocations (706..719 — 100% collision-free repo-wide!)
S_872_TURTONATOR = 706        # 872 Wyrmspine Hot-Spring Static Turtonator "Ember" battled
S_872_SLIVER = 707            # 872 Wyrmspine Hot-Spring Ledge Glassfall Sliver #3 claimed
S_864_SLIVER = 708            # 864 Wyrmscar Rift Dragon Hoard Glassfall Sliver #4 claimed
S_864_SIGRUN_CONFESS = 709    # 864 Sigrun's halfway confession seen
S_865_LIGHTSTONE_HOME = 710   # 865 AS_LIGHT_STONE_HOME Rift-Shrine Keeper quest completed
S_868_SLIVER = 711            # 868 Rainbow Scar Heart Glassfall Sliver #5 claimed

# Canonical Chapter 19 Flags (read/written cleanly without editing flags.yaml!)
V_CH19_STEP = 140
S_CH19_OATH = 153
S_CH19_RESHIRAM = 154

# Register 5-row Volcanic Basalt, Alpine & Prismatic Marble Cliff Kits (GEOMETRY ONLY — ZERO outdoor shadows!)
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_wf')
_rw5['vines'] = None
_shs5 = DK.extend_cliff_rows('shs', total_rows=5, register_as='shs5_wf')
_shs5['vines'] = None
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_wf')


# =================================================================================================
# 5. MAP 872 — THE WYRMSPINE (108x60, TS 55 PF Rejuv City, :DRAGONS_DEN, ZERO outdoor shadows!)
#    CRITICAL: `(75, 4)` is 100% unobstructed spotless road for 460 Wyrmrest's South Gate!
# =================================================================================================
def build_872():
    W, H = 108, 60
    r, m = PA._new_mountain_map(872, W, H, kit_map={
        1: 'rw5_wf', 2: 'shs5_wf', 3: 'rw5_wf', 4: 'rw5_wf', 'default': 'rw5_wf'
    })

    # ---- 1. Sculpt 3 Towering Volcanic-Spine Dragon Ridge Tiers (5-Row Basalt Cliffs!) ----
    m.ht[:, :] = 4  # Jagged volcanic basalt rim crags

    # Tier 3 — Upper Spine Crest & Last-Gate Highway -> 460 Wyrmrest (ht=3, y=4..18, x=4..103)
    # North Gate Road open straight through x=71..79, y=0..18 (centered on x=75 -> `(75, 4)` 100% spotless!)
    m.ht[4:19, 4:104] = 3
    m.ht[0:19, 71:80] = 3

    # Tier 2 — Mid Vertebral Dragon Roost-Pole Causeway (ht=2, y=19..38, x=4..103)
    # 3->2 cliff runs y=18..22, walkable Tier 2 runs y=23..37!
    m.ht[19:39, 4:104] = 2

    # Tier 1 — Lower Foothill Approach <- 870 Thornwatch, Hot-Spring Cove & Rib-Cave Roost (ht=1, y=39..56, x=4..103)
    # 2->1 cliff runs y=38..42, walkable Tier 1 runs y=43..55!
    m.ht[39:57, 4:104] = 1
    # West Gate Corridor from 870 Thornwatch: open x=0..8, y=40..53 -> cliff y=39..43, walkable y=44..52! (`(3, 47)` clear!)
    m.ht[40:54, 0:9] = 1

    # Organic stepped volcanic-spine promontories breaking horizontal cliff straightness (clear of all stairs & hot spring!)
    m.ht[18:21, 8:28] = 3      # NW Spine Crag Promontory jutting south over Tier 2!
    m.ht[18:21, 84:101] = 3    # NE Dragon Roost Promontory jutting south over Tier 2!
    m.ht[37:39, 44:56] = 1     # Hot-Spring Caldera Bay recessing slightly north into Tier 2 cliff!

    # Grand Odd 5-Wide Volcanic Ridge Staircases linking all 3 tiers!
    m.stairs(73, 18, w=5, n=5, c='u')   # North Last-Gate Crest Stair (x=73..77, center 75, y=18..22!)
    m.stairs(36, 18, w=5, n=5, c='u')   # West Vertebral Ridge Stair (x=36..40, y=18..22!)
    m.stairs(24, 38, w=5, n=5, c='u')   # SW Spine Ascent Stair (x=24..28, y=38..42!)
    m.stairs(64, 38, w=5, n=5, c='u')   # SE Hot-Spring Ridge Stair (x=64..68, y=38..42!)

    m.plan_cliffs(rows=5)

    # Steaming Volcanic Hot-Spring Cove on Tier 1 Center-East (x=42..58, y=46..54) — home of Turtonator "Ember"!
    spring_mask = np.zeros((H, W), dtype=bool)
    for y in range(46, 55):
        for x in range(42, 59):
            dx = (x - 50.0) / 8.0
            dy = (y - 50.0) / 4.0
            if dx * dx + dy * dy <= 1.0:
                spring_mask[y, x] = True

    E = []
    sign_bases = []
    solid_bases = []

    # ---- 2. Iconic Dragon Roost-Poles (`pf_beacon`), Last-Gate Pylons, Braziers & Rib-Cave ----
    # Twin Last-Gate Bastion Watchtowers (`gt_tower` 3x6) framing the approach to 460 Wyrmrest (`x=73..77`)!
    CC._place_prop(r, 'gt_tower', 68, 2, solid=True)
    CC._place_prop(r, 'gt_tower', 80, 2, solid=True)

    # 12 ICONIC DRAGON ROOST-POLES (`pf_beacon` 2x3) marching along the vertebral ridge!
    for rx, ry in (
        (16, 26), (30, 25), (46, 25), (60, 25), (78, 25), (92, 26),
        (22, 10), (52, 10), (88, 10), (96, 10), (14, 44), (74, 44),
    ):
        CC._place_prop(r, 'pf_beacon', rx, ry, solid=True)

    # Roaring Volcanic Braziers (`fw_brazier`), Dragon Skulls (`fw_skull`) & Ashkaar Bone Standards!
    for bx, by in (
        (71, 8), (79, 8), (72, 15), (78, 15), (35, 15), (41, 15),
        (23, 35), (29, 35), (63, 35), (69, 35),
        (23, 44), (29, 44), (63, 44), (69, 44), (40, 48), (60, 48),
    ):
        CC._place_prop(r, 'fw_brazier', bx, by, solid=True)

    for bx, by in ((71, 11), (79, 11), (20, 29), (54, 29), (86, 29), (80, 48), (94, 48)):
        CC._place_prop(r, 'wr_ban_bone', bx, by, solid=True)

    for sx, sy in ((14, 14), (46, 14), (84, 34), (92, 52), (34, 52), (10, 30), (98, 27)):
        CC._place_prop(r, 'fw_skull', sx, sy, solid=True)

    # Roost-Keeper Campfire Rest Station (Tier 2 Center: `sh_campfire` 5x2 at (52, 31))
    CC._place_prop(r, 'sh_campfire', 52, 31, solid=True)
    for bx, by in ((49, 32), (58, 32)):
        CC._place_prop(r, 'pf_logbench', bx, by, solid=True)

    # Decorative Rib-Cave Alcove Mouth on SE Cliff Face (`pf_minemouth` 3x3 at (88, 40) -> Mother Dragon's Roost!)
    CC._place_prop(r, 'pf_minemouth', 88, 40, solid=True)
    # Hot-Spring Cove Steaming Vent Marker (`pf_shrine` on North Ledge of Spring at (49, 43) -> Glassfall Sliver #3!)
    CC._place_prop(r, 'pf_shrine', 49, 43, solid=True)
    solid_bases.append((49, 45))
    solid_bases.append((50, 45))

    # Jagged Volcanic Boulders, Ruined Pillars & Charred Ridge Pines
    for nm, px, py in (
        ('nt_boulder', 11, 45), ('nt_deadtree', 16, 51), ('nt_boulder', 35, 45),
        ('nt_deadtree', 77, 44), ('nt_boulder', 98, 46), ('nt_boulder', 10, 27),
        ('nt_deadtree', 42, 32), ('nt_boulder', 72, 33), ('nt_deadtree', 96, 32),
        ('nt_boulder', 10, 10), ('nt_deadtree', 30, 10), ('nt_boulder', 60, 10), ('nt_deadtree', 98, 12),
        ('nr_ruin', 6, 33), ('nr_ruin', 99, 15), ('nt_boulder', 82, 52), ('nt_boulder', 28, 14),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Ridge Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Wyrmspine West Sign', 9, 46,
        "THE WYRMSPINE — Ashkaar's Dragon Ridge Highway (:DRAGONS_DEN).\n"
        "West: Thornwatch (870)  |  North Spine Crest: Wyrmrest's Last Gate (460).",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Hot Spring Ledge Sign', 41, 45,
        "WYRMSPINE THERMAL SPRINGS — Volcanic vents warm this pool year-round. Do not startle sleeping shell-dragons!",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Wyrmrest Last Gate Sign', 71, 6,
        "NORTH: WYRMREST (460) — The Last Gate of Ashkaar. Warden Sigrun Ashfall awaits.\n"
        "'Say true or say nothing.'",
    )

    open_872 = (
        [(x, y) for x in range(70, 81) for y in range(0, 8)]
        + [(x, y) for x in range(0, 9) for y in range(42, 53)]
    )
    GF._seal_forest_perimeter(r, open_872, ['nt_deadtree', 'nt_boulder', 'nt_pine_a'], min_ht=4)

    # ---- 3. Paint Value-Separated Volcanic Basalt Ridges, Spine Highway, Hot Spring & Wild Grass ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('S_m2a'), P1('S_m3a')], seed=72)
    CC._paint_tier_ground(r, 3, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=73)
    CC._paint_tier_ground(r, 2, [P1('E_f0'), P1('E_f1'), P1('E_f2'), P1('E_f3')], seed=74)
    CC._paint_tier_ground(r, 1, [P1('S_f0'), P1('S_f1'), P1('S_f2'), P1('S_f3')], seed=75)

    # Carved Vertebral Stone Causeway running West Gate -> Spine Stairs -> Dragon Roost-Poles -> `(75, 4)` -> 460!
    spine_pal = [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')]
    crest_pal = [P1('lm_plaza0'), P1('lm_plaza1')]
    CC._paint_tile_rect(r, 0, 45, 38, 49, spine_pal, seed=8721, under_props=True)
    CC._paint_tile_rect(r, 24, 43, 28, 48, spine_pal, seed=8722, under_props=True)
    CC._paint_tile_rect(r, 60, 44, 92, 48, spine_pal, seed=8723, under_props=True)
    CC._paint_tile_rect(r, 24, 28, 80, 31, spine_pal, seed=8724, under_props=True)
    CC._paint_tile_rect(r, 36, 23, 40, 31, spine_pal, seed=8725, under_props=True)
    CC._paint_tile_rect(r, 73, 23, 77, 31, spine_pal, seed=8726, under_props=True)
    CC._paint_tile_rect(r, 36, 13, 77, 17, crest_pal, seed=8727, under_props=True)
    CC._paint_tile_rect(r, 73, 0, 77, 17, crest_pal, seed=8728, under_props=True)

    # Paint Volcanic Hot-Spring Cove + Timber Crossing Pier onto the Spring Edge!
    CC._paint_water_mask(r, spring_mask, auto_name='Ocean', cls_char='w')
    PA._paint_timber_bridge_h(r, 42, 58, 50, 51)

    # Glowing volcanic ember fissures (`wr_ember0..2`) along the vertebral crags
    ember_t = [P1('wr_ember0'), P1('wr_ember1'), P1('wr_ember2')]
    for idx, (ex, ey) in enumerate([
        (19, 27), (33, 27), (49, 27), (63, 27), (81, 27), (95, 27),
        (45, 45), (55, 45), (25, 13), (55, 13), (90, 13),
    ]):
        if not m.cliff[ey, ex] and not m.taken[ey, ex] and m.cls[ey, ex] not in ('w', 'W', 'b'):
            m.L[1, ey, ex] = ember_t[idx % 3]

    # 6 Volcanic Ridge Wild-Grass Pockets (high-altitude dragon ridge brush)
    for gi, box in enumerate([
        (10, 50, 22, 54),   # SW Foothill Grass
        (30, 50, 39, 54),   # West-Spring Brush
        (68, 50, 78, 54),   # East-Spring Ridge Grass
        (10, 32, 21, 36),   # West Mid-Spine Grass
        (82, 31, 95, 35),   # East Roost-Pole Grass
        (12, 13, 24, 17),   # NW Crest Grass
    ]):
        PA._paint_grass_patch(r, *box, seed=872 + gi)

    # ---- 4. Events: Warps, Turtonator "Ember", Sliver #3, Rib-Cave Mother, Healer & Dragon Gauntlet ----
    # North Gate -> 460 Wyrmrest `(41, 65)` facing up!
    for idx, ex in enumerate(range(73, 78)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmrest {idx + 1}', 'at': [ex, 0],
            'to': {'map': 460, 'x': 41, 'y': 65, 'dir': 'up'}, 'se': 'Door exit',
        })

    # West Gate -> 870 Thornwatch `(44, 21)` facing left!
    for idx, ey in enumerate(range(45, 50)):
        E.append({
            'type': 'warp', 'name': f'To Thornwatch {idx + 1}', 'at': [0, ey],
            'to': {'map': 870, 'x': 44, 'y': 21, 'dir': 'left'}, 'se': 'Door exit',
        })

    # CANON CH19 STATIC EVENTMON: Turtonator "Ember" (Lv 80, Shell Armor) sleeping on the hot-spring bridge!
    turtonator_rb = (
        f'if $game_switches[{S_872_TURTONATOR}]\n'
        '  pbMessage(_INTL("Warm volcanic steam curls gently from the empty basking plank."))\n'
        'else\n'
        '  Pokemon.play_cry(:TURTONATOR, 0, 90, 100) rescue nil\n'
        '  pbMessage(_INTL("A massive Turtonator sleeps half-submerged in the steaming hot spring, tendrils of pale steam curling off its armoured shell!"))\n'
        '  if pbConfirmMessage(_INTL("Challenge Turtonator \\"Ember\\" (Lv. 80) on :DRAGONS_DEN?"))\n'
        '    setBattleRule("field", :DRAGONS_DEN)\n'
        '    WildBattle.start(:TURTONATOR, 80)\n'
        f'    $game_switches[{S_872_TURTONATOR}] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Hot-Spring Turtonator Ember', 'at': [50, 50],
        'pages': [
            {'graphic': {'sprite': 'Followers/TURTONATOR', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': turtonator_rb}]},
            {'cond': {'switch': S_872_TURTONATOR}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # CANON CH19 GLASSFALL SLIVER #3: Hot-Spring Ledge Shrine `(49, 45)`!
    E.append({
        'type': 'event',
        'name': 'Hot-Spring Ledge Shrine (Sliver 3)',
        'at': [49, 45],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': GF._sliver_script(
                    S_872_SLIVER,
                    "A warm thermal stone cairn overlooks the steaming hot spring where dragons soak their wings.",
                    "Resting in the warm mineral basin gleams a bright white-hot shard — Wyrmrest Glassfall Sliver (3/5)!",
                    "Volcanic steam drifts peacefully across the hot-spring cairn.",
                    bonus_item='HEATROCK',
                )
            }],
        }],
    })

    # CANON SECRET (`design/ROUTES.yaml`): "A rib-cave with a clutch of eggs and a very calm mother."
    mother_rb = (
        'Pokemon.play_cry(:SALAMENCE, 0, 85, 95) rescue nil\n'
        'if $game_self_switches[[@map_id, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The ancient Salamence mother watches peacefully over her warm clutch of dragon eggs inside the rib-cave alcove."))\n'
        'else\n'
        '  Pokemon.play_cry(:SALAMENCE, 0, 75, 95) rescue nil\n'
        '  pbMessage(_INTL("Beside the sheltered rib-cave mouth rests a warm nest of speckled dragon eggs — watched over by an extraordinarily calm Salamence mother."))\n'
        '  pbMessage(_INTL("She studies your badge case, blinks slowly, and nudges a shed iridescent scale toward your boots."))\n'
        '  pbReceiveItem(:DRAGONSCALE)\n'
        '  $game_self_switches[[@map_id, @event_id, "A"]] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Rib-Cave Calm Mother Dragon', 'at': [89, 44],
        'pages': [{'graphic': {'sprite': 'Followers/SALAMENCE', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': mother_rb}]}],
    })

    # Mid-Spine Roost-Keeper Campfire Healer (`(54, 33)`)
    E.append(PA._healer_npc(
        'Roost-Keeper Campfire Medic', (54, 33), 'trainer_WYRM_RIDER', 'up',
        "Roost-Keeper: The Wyrmspine's updrafts wear down even seasoned teams. Warm your Pokémon beside the roost-fire?",
        "Roost-Keeper: Ready to soar! Wyrmrest's Last Gate stands straight north up the crest stair.",
    ))

    # 4 Verified Act V Dragon/Ace Gauntlet Trainers (Lv 82-84 on :DRAGONS_DEN!)
    E.append(PA._trainer_event(
        (26, 47), 'ASHKAAR_EMBER_RIDER', 'Vharn', 'left',
        "Dragon Tamer Vharn: Stepping onto The Wyrmspine? Ashkaar's vertebral ridge wakes the Dragon's Den itself — let's test your mettle!",
        "Dragon Tamer Vharn: Blazing form! Climb the ridge stairs to the roost-poles.",
        sight=3, field='DRAGONS_DEN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))
    E.append(PA._trainer_event(
        (44, 29), 'ASHKAAR_EMBER_RIDER', 'Ashild', 'down',
        "Dragon Tamer Ashild: Every roost-pole along this spine has launched a hundred sky-riders! Show me you can weather Wyrmfire!",
        "Dragon Tamer Ashild: Unshaken! Rest by the roost-fire ahead before tackling the upper crest.",
        sight=3, field='DRAGONS_DEN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))
    E.append(PA._trainer_event(
        (68, 29), 'ASHKAAR_EMBER_RIDER', 'Kessa', 'left',
        "Dragon Tamer Kessa: The air gets thin and the dragons get fierce near Wyrmrest! Ready for a high-altitude duel?",
        "Dragon Tamer Kessa: Clean sweep! The Last Gate stair is just east.",
        sight=3, field='DRAGONS_DEN', sprite='trainer_ASHKAAR_EMBER_RIDER',
    ))
    E.append(PA._trainer_event(
        (64, 15), 'ASHKAAR_OFFICER', 'Captain', 'right',
        "Vanguard Captain: Before you walk beneath Wyrmrest's portcullis, prove your team can stand against Ashkaar's crest vanguard!",
        "Vanguard Captain: Magnificent! Walk north — Wyrmrest's Last Gate awaits you.",
        sight=3, field='DRAGONS_DEN', sprite='trainer_ASHKAAR_OFFICER',
    ))

    # Spine Collectibles
    E.append(CC._visible_item((94, 46), 'CLEARAMULET', 'Item Clear Amulet'))        # Rib-Cave Alcove!
    E.append(CC._visible_item((16, 15), 'DRAGONFANG', 'Item Dragon Fang'))           # NW Spine Crest!
    E.append(CC._visible_item((95, 29), 'MAXREVIVE', 'Item Max Revive'))             # East Roost-Pole Overlook!
    E.append(CC._hidden_item((34, 46), 'ELEMENTALSEED', 'Hidden Elemental Seed'))    # West of Hot Spring!
    E.append(CC._hidden_item((88, 15), 'STARPIECE', 'Hidden Star Piece'))            # NE Spine Crest!

    # ---- 5. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_872 = [tuple(e['at']) for e in E] + [
        (75, 4), (75, 3), (75, 5), (74, 4), (76, 4), (75, 0),
        (3, 47), (2, 47), (4, 47), (0, 47),
        (49, 45), (50, 45), (50, 46), (50, 50), (89, 44),
    ]
    PA._dress_mountain_rubric(r, seed=872, hidden_pts=[(34, 46), (88, 15)], exclude_pts=keep_872, max_ht=4)

    # Guarantee CRITICAL `(75, 4)` (460 South Gate landing!) and `(3, 47)` (870 East Gate landing!) are spotless!
    for cx, cy in ((75, 4), (75, 3), (75, 5), (74, 4), (76, 4)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0
    for cx, cy in ((3, 47), (2, 47), (4, 47)):
        m.L[0, cy, cx] = P1('lm_pave0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    north_lip_872 = [(x, 3) for x in range(4, 71)] + [(x, 3) for x in range(80, 104)]
    rim_872 = [(x, y) for y in range(H) for x in range(W) if m.ht[y, x] >= 4]
    CC._seal_cells(Lr, TID_CITY, sign_bases + solid_bases + r.seal_doors + north_lip_872 + rim_872)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(75, 4), (3, 47)], 'Map 872 The Wyrmspine')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(75, 4), label='872 The Wyrmspine (108x60 Volcanic Dragon Ridge)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(75, 4), (75, 0), (3, 47), (0, 47), (75, 20), (26, 40), (66, 40), (49, 50)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 872,
        'name': 'The Wyrmspine',
        'bgm': 'Route 3',
        'field': 'DRAGONS_DEN',
        'map_audio': {'bgm': 'Route - Ashkaar', 'bgs': ''},
        'tone': [12, -2, -10, 4],   # Warm ember-red volcanic dragon-ridge sunlight!
        'metadata': {
            'Name': 'The Wyrmspine',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_872,
            'BattleBack': 'mountain',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(872, Lr, spec, '872_the_wyrmspine.yaml',
                   '# GENERATED by mapgen/layouts/wyrmrest_frontier.py (Act V Batch 5E): 872 The Wyrmspine (108x60, TS 55, :DRAGONS_DEN).\n')
    return Lr


# =================================================================================================
# 6. MAP 864 — WYRMSCAR RIFT (44x40, TS 61 PF Rejuv Forge, :CAVE, biome: interior)
#    CRITICAL: `(3, 18)` is 100% unobstructed walkable basalt floor for 460 Wyrmrest's East Gate!
# =================================================================================================
def build_864():
    W, H = 44, 40
    m = WG.DragonDenHall(W, H, seed=864, wall_kit='cvL4', ter_kit='cvH4')

    # ---- 1. Sculpt High-Altitude Volcanic Fissure Cavern with Real Animated PF Magma Channels ----
    # Broad central volcanic lava rift bed (`w` = animated PF Magma!)
    m.box(5, 13, 39, 34, FLOOR, 'w')

    # West Entry Cavern Gallery from 460 Wyrmrest East Gate (FLOOR): x=1..12, y=13..24 -> `(3, 18)` wide open!
    m.box(1, 14, 12, 24, FLOOR, '.')

    # Central Basalt Bridge Island ("Sigrun's Overlook", FLOOR): x=17..27, y=14..24
    m.box(17, 14, 27, 24, FLOOR, '.')

    # North Elevated Dragon Hoard Terrace (TER): x=10..34, y=3..12 -> walkable y=7..11!
    # Reached by centered odd 3-wide volcanic stone stair (`x=21..23, y=12..15`) from Sigrun's Overlook!
    m.box(10, 3, 34, 12, TER, '.')

    # South-West & South-Central Lava Bridge Galleries (FLOOR): x=6..36, y=26..33
    m.box(6, 27, 15, 33, FLOOR, '.')
    m.box(20, 27, 31, 33, FLOOR, '.')

    # East-South Descent Chamber -> 865 Wyrmscar Depths (FLOOR): x=35..42, y=25..36 (`(38..40, 34)` descent!)
    m.box(34, 24, 42, 36, FLOOR, '.')

    # Odd 3-Wide Stone Staircase ascending to the North Dragon Hoard Terrace (`x=21..23, y=12..15`)!
    m.stairs(21, 12, w=3, kit_rows=4)
    m.plan_cliffs(rows=4)

    # Dressed obsidian & volcanic ash stone floors
    m.floor_zone(1, 16, 12, 24, 'obsidian')
    m.floor_zone(17, 16, 27, 24, 'obsidian')
    m.floor_zone(10, 7, 34, 12, 'ash')
    m.floor_zone(6, 27, 15, 33, 'slate')
    m.floor_zone(20, 27, 31, 33, 'slate')
    m.floor_zone(34, 26, 42, 36, 'obsidian')

    # Craggy volcanic basalt outcrops inside the glowing PF Magma rift
    m.put_lava_crags([
        (14, 15), (15, 22), (29, 15), (31, 18), (35, 16), (37, 21),
        (17, 27), (18, 32), (32, 26), (33, 32), (9, 25), (25, 25),
    ])

    # Glowing Prism & Volcanic Crystal Seams, Dragon Bones & Roaring Braziers!
    braziers = []
    for bx, by in (
        (6, 16),          # Rift-Mouth Healing Brazier (base (6, 17))!
        (10, 16), (18, 16), (26, 16),
        (19, 8), (25, 8), # Hoard Terrace Braziers
        (36, 27), (41, 27), (36, 33), (41, 33),
    ):
        m.put_brazier(bx, by, braziers)

    for nm, px, py in (
        ('cr_red_t', 4, 22), ('cr_orange_t', 11, 22), ('cr_clear_t', 13, 8), ('cr_yellow_t', 31, 8),
        ('cr_purple_t', 8, 31), ('cr_orange_t', 29, 31), ('cr_red_t', 39, 26),
        ('fw_skull', 21, 8), ('wr_bones0', 16, 9), ('wr_bones1', 28, 9),   # Dragon's Hoard Nest!
        ('wr_ban_bone', 18, 21), ('wr_ban_bone', 26, 21), ('mn_statue', 35, 30),
    ):
        m.put_prop(nm, px, py, top_rows=1 if nm != 'wr_ban_bone' else 2, solid=True)

    m.paint()

    # Elevated Iron-Grate Volcanic Bridges spanning the glowing PF Magma channels!
    # 1. West Entry -> Central Sigrun Overlook (`x=11..18, y=18..20`)
    SA._cave_bridge_h(m, 11, 18, 18, 20, style='grate')
    # 2. West Entry South -> SW Bridge Gallery (`x=8..10, y=23..28`)
    SA._cave_bridge_v(m, 8, 10, 23, 28, style='grate')
    # 3. SW Gallery -> South-Central Gallery (`x=14..21, y=29..31`)
    SA._cave_bridge_h(m, 14, 21, 29, 31, style='grate')
    # 4. Central Overlook -> South-Central Gallery (`x=21..23, y=23..28`)
    SA._cave_bridge_v(m, 21, 23, 23, 28, style='grate')
    # 5. South-Central Gallery -> East Descent Chamber (`x=30..35, y=29..31`)
    SA._cave_bridge_h(m, 30, 35, 29, 31, style='grate')

    # Subtle cut-basalt threshold marker at West Exit `(1, 17..19)` & East Descent `(38..40, 34)`
    slate_thr = [P1('lm_pave0'), P1('lm_pave1')]
    for y in (17, 18, 19):
        for x in (1, 2, 3, 4):
            m.L[0, y, x] = slate_thr[(x + y) % 2]
            m.L[1, y, x] = 0
    for y in (32, 33, 34):
        for x in (38, 39, 40):
            m.L[0, y, x] = slate_thr[(x + y) % 2]
            m.L[1, y, x] = 0

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)

    # ---- 2. Events: Warps, Healing Brazier, Sigrun Confession, Hoard Sliver #4, Hidden STEELIXITE & Riders ----
    E = []
    # West Exit -> 460 Wyrmrest East Gate `(80, 15)` facing left!
    for idx, wy in enumerate((17, 18, 19)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmrest {idx + 1}', 'at': [1, wy],
            'to': {'map': 460, 'x': 80, 'y': 15, 'dir': 'left'}, 'se': 'Door exit',
        })

    # East/South Descent -> 865 Wyrmscar Depths `(19, 32)` facing up!
    for idx, dx in enumerate((38, 39, 40)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmscar Depths {idx + 1}', 'at': [dx, 34],
            'to': {'map': 865, 'x': 19, 'y': 32, 'dir': 'up'}, 'se': 'Door enter',
        })

    # Rift-Mouth Healing Brazier (`(6, 17)` solid base of brazier at (6, 16..17)!)
    E.append(SA._heal_brazier_ev(
        'Wyrmscar Rift Healing Brazier', (6, 17),
        "A white-hot Wyrmrest brazier wards off the fissure chill beside the cavern mouth.",
    ))

    # CANON CH19 SIGRUN HALFWAY CONFESSION (`S_864_SIGRUN_CONFESS`) on the Central Basalt Overlook!
    sigrun_864_rb = (
        f'if $game_switches[{S_864_SIGRUN_CONFESS}]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: The Draco Brazier waits straight down in the Wyrmscar Depths east of here. Speak only what you mean."))\n'
        'else\n'
        '  pbSEPlay("Anim/Wind1", 55, 90) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Halfway across the glowing Rift, by an old dragon roost, Sigrun pauses without turning round."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: He trained me to be his successor. Valen. Did you know that? I was going to wear it."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,sad]Sigrun: Then he told me I\'d never survive the Crown. And I was relieved. Do you understand? *Relieved.*"))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,sad]Sigrun: And then he went looking for you. For two years I knew, and I let it happen, because it meant it wasn\'t me."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: I wanted you to know that before you swear anything in front of the white fire down in the Depths."))\n'
        f'  $game_switches[{S_864_SIGRUN_CONFESS}] = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sigrun at Rift Overlook', 'at': [20, 18],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sigrun_864_rb}]}],
    })

    # CANON CH19 GLASSFALL SLIVER #4: The Dragon's Hoard Nest on North Terrace (`(21, 8)` solid skull base!)
    E.append({
        'type': 'event',
        'name': 'Dragon Hoard Nest (Sliver 4)',
        'at': [21, 8],
        'pages': [{
            'trigger': 'action',
            'commands': [{
                'script': GF._sliver_script(
                    S_864_SLIVER,
                    "A dragon's hoard of ancient gold coins and shed fangs glitters beneath the basalt roof.",
                    "\"Take it. Dragons don't count glass.\" Nestled among the gold shines Wyrmrest Glassfall Sliver (4/5)!",
                    "Gold coins and shed dragon fangs rest quietly in the ancient roost hoard.",
                )
            }],
        }],
    })

    # CANON CH19 SIGRUN'S TWO TESTING RIDERS (`story/38_SCRIPT_CH19.md` line 488!)
    E.append(PA._trainer_event(
        (25, 30), 'COOLCOUPLE', 'Hjal & Ama', 'left',
        "Riders Hjal & Ama: Lady Sigrun asked us to weigh every challenger walking down into the Wyrmscar! Ready for our dragons?",
        "Riders Hjal & Ama: True mettle! Descend east into the Wyrmscar Depths — the white fire waits.",
        sight=3, field='CAVE', sprite='trainer_WYRM_RIDER',
    ))
    E.append(PA._trainer_event(
        (11, 30), 'ASHKAAR_SOLDIER_M', 'Soldier', 'right',
        "Rift-Guard Dragon Tamer: The heat down here separates boasts from iron! Show me your stance on cavern basalt!",
        "Rift-Guard Dragon Tamer: Unflinching! Cross the south grate toward the Depths.",
        sight=3, field='CAVE', version=2, sprite='trainer_ASHKAAR_SOLDIER_M',
    ))

    # CANON MEGA STONE (`plugins/Prismfall Mega/001_Mega_Config.rb:112`): Hidden STEELIXITE in Wyrmscar Rift wall!
    E.append(CC._hidden_item((13, 10), 'STEELIXITE', 'Hidden Steelixite (Shed Iron-Snake Skin)'))
    E.append(CC._visible_item((31, 10), 'DRAGONFANG', 'Item Dragon Fang'))
    E.append(CC._visible_item((37, 29), 'FULLRESTORE', 'Item Full Restore'))
    E.append(CC._hidden_item((27, 22), 'MAXREVIVE', 'Hidden Max Revive'))

    # Interior wall-base & magma shadows via certified TS 61 WG helper (0 passability regressions!)
    Lr = WG._apply_den_shadows(Lr, m, E, braziers, 'Map 864 Wyrmscar Rift')
    CC._seal_cells(Lr, TID_FORGE, [(6, 17), (21, 8), (22, 8)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(3, 18), (39, 32)], 'Map 864 Wyrmscar Rift')

    vis = SA._cave_dir_bfs(Lr, TID_FORGE, E, start=(3, 18))
    for pt in [(3, 18), (1, 18), (22, 18), (22, 10), (13, 10), (31, 10), (11, 29), (25, 29), (39, 32), (39, 34)]:
        assert pt in vis, f'864 Wyrmscar Rift required point {pt} UNREACHABLE in BFS!'
    CC._check_ruby_syntax(E, '864 Wyrmscar Rift')
    print(f'  [STRICT OK] 864 Wyrmscar Rift (44x40, TS 61 :CAVE): vis={len(vis)}, 0 passguard, 0 ruby errors')

    spec = {
        'id': 864,
        'name': 'Wyrmscar Rift',
        'bgm': 'Cave',
        'field': 'CAVE',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': ''},
        'tone': [8, -8, -12, 6],
        'fog': {'name': 'prismfall_cave', 'opacity': 36, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'Name': 'Wyrmscar Rift',
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_864,
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_FORGE,
        'events': E,
    }
    CC._write_spec(864, Lr, spec, '864_wyrmscar_rift.yaml',
                   '# GENERATED by mapgen/layouts/wyrmrest_frontier.py (Act V Batch 5E): 864 Wyrmscar Rift (44x40, TS 61, :CAVE).\n')
    return Lr


# =================================================================================================
# 7. MAP 865 — WYRMSCAR DEPTHS (39x37, TS 61 PF Rejuv Forge, :DRAGONS_DEN — RESHIRAM ARC SANCTUM!)
#    STRICT ODD-CENTER SYMMETRY (`W=39`, dead center `cx=19`):
#    South Return `(18..20, 34)` -> Grand Nave -> Odd 5-Wide Ceremonial Stair `(17..21, 15..18)` ->
#    Elevated White-Flame Dais `(TER)` -> Draco Brazier `(19, 12)` & Reshiram `(19, 8)`!
# =================================================================================================
def build_865():
    W, H = 39, 37
    cx = 19
    m = WG.DragonDenHall(W, H, seed=865, wall_kit='cvL4', ter_kit='cvH4')

    # ---- 1. Sculpt Cathedral-Scale White-Fire Volcanic Sanctum (Dead-Centered on x=19!) ----
    # Full caldera moat of glowing animated PF Magma (`w`)
    m.box(3, 3, 35, 33, FLOOR, 'w')

    # Elevated North White-Flame Altar Dais (TER, x=9..29, y=3..15 -> cliff y=15..18, walkable y=7..14!)
    m.box(9, 3, 29, 15, TER, '.')

    # Central Cathedral Obsidian Nave (FLOOR, x=11..27, y=19..33)
    m.box(11, 19, 27, 33, FLOOR, '.')
    # South 3-Wide Return Causeway (`x=18..20, y=32..35`) -> 864 Wyrmscar Rift `(39, 32)`!
    m.box(17, 31, 21, 35, FLOOR, '.')

    # Symmetrical West & East Magma-Side Relic Alcoves (FLOOR, x=3..7 & x=31..35, y=21..28!)
    m.box(3, 21, 7, 28, FLOOR, '.')
    m.box(31, 21, 35, 28, FLOOR, '.')

    # Grand Odd 5-Wide Ceremonial Staircase centered dead on x=19 (`x=17..21, y=15..18`)!
    m.stairs(17, 15, w=5, kit_rows=4)
    m.plan_cliffs(rows=4)

    # Dressed Cathedral Stone Floors, Gold Inlay Borders & Ceremonial White-Flame Crimson Carpet!
    m.floor_zone(9, 7, 29, 15, 'ash')         # Radiant pale-ash White-Flame Sanctuary Dais
    m.floor_zone(11, 19, 27, 33, 'obsidian')  # Dark Obsidian Cathedral Nave
    m.floor_zone(17, 31, 21, 35, 'plaza')     # Crisp South Entry Threshold
    m.floor_zone(3, 21, 7, 28, 'slate')       # West Alcove
    m.floor_zone(31, 21, 35, 28, 'slate')     # East Alcove
    m.inlay_box(12, 20, 26, 31)
    m.inlay_box(10, 7, 28, 14)
    # Odd 5-wide ceremonial crimson carpet dead-centered on x=19 (`x=17..21`), framing the pale-stone White-Flame Altar!
    m.floor_zone(17, 8, 21, 12, 'plaza')      # Radiant pale-marble altar stone under Draco Brazier & Reshiram!
    m.add_rug('R', 17, 13, 21, 14, medallion=False)
    m.add_rug('R', 17, 20, 21, 33, medallion=True)

    # Sculpted volcanic basalt crags in the caldera moat
    m.put_lava_crags([
        (5, 8), (6, 13), (5, 18), (6, 31),
        (33, 8), (32, 13), (33, 18), (32, 31),
        (9, 20), (29, 20), (9, 30), (29, 30),
    ])

    # Monumental Cathedral Colonnade: Dragon Guardian Statues, Clear White-Flame Crystal Spires & Braziers!
    braziers = []
    for bx, by in (
        (16, 31), (22, 31),          # South Nave Entry Braziers (West brazier is interactive Healing Brazier!)
        (14, 23), (24, 23),          # Nave Mid-Flank Braziers
        (15, 19), (23, 19),          # Stairfoot Braziers
        (13, 11), (25, 11),          # Dais Wing Braziers
        (16, 8), (22, 8),            # Flanking Reshiram's Pedestal!
        (19, 11),                    # THE WHITE-FLAME DRACO BRAZIER (dead center x=19, base (19, 12)!)
    ):
        m.put_brazier(bx, by, braziers)

    for nm, px, py in (
        ('mn_statue', 12, 8), ('mn_statue', 26, 8),
        ('mn_statue', 13, 27), ('mn_statue', 25, 27),
        ('wr_ban_bone', 11, 21), ('wr_ban_bone', 27, 21),
        ('gd_spire', 10, 10), ('gd_spire', 27, 10),     # Twin Radiant White-Crystal Altar Spires!
        ('cr_clear_t', 14, 7), ('cr_clear_t', 24, 7),
        ('cr_clear_t', 4, 22), ('cr_clear_t', 34, 22),
        ('cr_yellow_t', 4, 26), ('cr_yellow_t', 34, 26),
    ):
        m.put_prop(nm, px, py, top_rows=1 if nm != 'wr_ban_bone' else 2, solid=True)

    m.paint()

    # Twin Symmetrical Horizontal Iron-Grate Bridges linking Cathedral Nave <-> West & East Magma Alcoves!
    SA._cave_bridge_h(m, 6, 12, 24, 26, style='grate')
    SA._cave_bridge_h(m, 26, 32, 24, 26, style='grate')

    Lr = RC.resolve(m.L, TID_FORGE).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)

    # ---- 2. Events: Canon Draco Brazier Oath, Reshiram Boss Trial, Sigrun, Rift-Shrine Keeper & Warps ----
    E = []
    # South Return Stair -> 864 Wyrmscar Rift `(39, 32)` facing up!
    for idx, sx in enumerate((18, 19, 20)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmscar Rift {idx + 1}', 'at': [sx, 34],
            'to': {'map': 864, 'x': 39, 'y': 32, 'dir': 'up'}, 'se': 'Door exit',
        })

    # Entry Healing Brazier (`(16, 32)` solid base of brazier at (16, 31..32)!)
    E.append(SA._heal_brazier_ev(
        'White-Flame Sanctum Rest Brazier', (16, 32),
        "A pale sanctuary brazier glows gently at the cathedral entrance.",
    ))

    # CANON CH19 WHITE-FLAME DRACO BRAZIER & RESHIRAM TRIAL (`(19, 12)` dead center!)
    oath_and_reshiram_rb = (
        f'if !$game_switches[{S_CH19_OATH}]\n'
        '  pbSEPlay("Anim/Fire2", 75, 115) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 250, 240, 160), 14) rescue nil\n'
        '  pbMessage(_INTL("The Draco Brazier burns pure, blinding white over the ancient niche of the Draco Plate."))\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Here. Say what you intend to do at Crownhaven\'s Festival. The fire hears. In Ashkaar, the fire is the court."))\n'
        '  opts = [\n'
        '    _INTL("I\'m going to give them back."),\n'
        '    _INTL("I\'m going to keep them safe. Whatever it costs me."),\n'
        '    _INTL("I don\'t know yet. I\'m going to find out with my eyes open."),\n'
        '    _INTL("Whatever you want to hear.")\n'
        '  ]\n'
        '  low_res = defined?(pf_resonance) && pf_resonance <= -2\n'
        '  opts.insert(3, _INTL("I\'m going to end it. All of it.")) if low_res\n'
        '  ch = pbMessage(_INTL("(The white fire leans forward, waiting for your oath.)"), opts, opts.length)\n'
        '  liar_idx = low_res ? 4 : 3\n'
        '  if ch == liar_idx\n'
        '    pbSEPlay("Anim/Fire4", 95, 85) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 255, 255, 230), 20) rescue nil\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:game_over)\n'
        '      Prismfall.game_over(:GO_LIARS_PYRE)\n'
        '    else\n'
        '      pbMessage(_INTL("Ashkaar burns liars. It is the oldest law, and the dragons remember it even when men forget."))\n'
        '    end\n'
        '  else\n'
        '    if ch == 0\n'
        '      pf_choose(:ch19_oath, :return) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,neutral]I\'m going to give them back."))\n'
        '    elsif ch == 1\n'
        '      pf_choose(:ch19_oath, :keep) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,neutral]I\'m going to keep them safe. Whatever it costs me."))\n'
        '    elsif ch == 2\n'
        '      pf_choose(:ch19_oath, :open) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,neutral]I don\'t know yet. I\'m going to find out with my eyes open."))\n'
        '    else\n'
        '      pf_choose(:ch19_oath, :ruin) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,angry]I\'m going to end it. All of it."))\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,shocked]Sigrun: ...The fire didn\'t burn you. You meant it. God help us both."))\n'
        '    end\n'
        '    pbSEPlay("Anim/Fire2", 90, 110) rescue nil\n'
        '    $game_screen.start_flash(Color.new(255, 250, 240, 200), 18) rescue nil\n'
        '    $game_screen.start_shake(4, 7, 14) rescue nil\n'
        '    Pokemon.play_cry(:RESHIRAM, 0, 70, 95) rescue nil\n'
        '    pbMessage(_INTL("The white fire leans toward you, and then flares straight up toward the Rift roof. Deep within the sanctum, something vast answers it!"))\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: ...It heard. Good. Speak to the White Flame — or to Reshiram itself — when you are ready to be weighed."))\n'
        f'    $game_switches[{S_CH19_OATH}] = true\n'
        f'    $game_variables[{V_CH19_STEP}] = 3 if $game_variables[{V_CH19_STEP}].to_i < 3\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        f'elsif !$game_switches[{S_CH19_RESHIRAM}]\n'
        '  pbSEPlay("Anim/Fire2", 85, 105) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 252, 245, 180), 16) rescue nil\n'
        '  pbMessage(_INTL("Pure white fire surges around the altar — Reshiram unfolds its radiant wings above the Draco Brazier, weighing the truth of your oath!"))\n'
        '  if pbConfirmMessage(_INTL("Face Reshiram\'s White-Flame Trial on :DRAGONS_DEN?"))\n'
        '    Pokemon.play_cry(:RESHIRAM, 0, 100, 100) rescue nil\n'
        '    $game_screen.start_shake(6, 6, 18) rescue nil\n'
        '    pf_won = if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:wild_battle)\n'
        '      Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)\n'
        '    else\n'
        '      setBattleRule("field", :DRAGONS_DEN)\n'
        '      WildBattle.start(:RESHIRAM, 85)\n'
        '    end\n'
        '    if pf_won\n'
        '    $game_screen.start_flash(Color.new(255, 255, 255, 180), 20) rescue nil\n'
        '    pbMessage(_INTL("White flame settles like snow across the caldera. Reshiram lands calmly before Sigrun and lowers its great white brow to touch her dragonhide shoulder."))\n'
        '    pbSEPlay("Anim/Wind1", 90, 80) rescue nil\n'
        '    $game_screen.start_shake(4, 8, 16) rescue nil\n'
        '    pbMessage(_INTL("Then, with a single thunderous wingbeat, the Vast White Dragon rises out of the Rift and turns north toward Crownhaven."))\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,shocked]Sigrun: ...It chose the one who finally said it out loud. Not me. You. I\'ve been saying nothing for two years."))\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Come to the Weighing Hall in Wyrmrest. Let\'s see if you can beat me for the eighteenth Seal."))\n'
        '    pbReceiveItem(:DRACOPLATE)\n'
        f'    $game_switches[{S_CH19_RESHIRAM}] = true\n'
        f'    $game_variables[{V_CH19_STEP}] = 10 if $game_variables[{V_CH19_STEP}].to_i < 10\n'
        '    $game_map.need_refresh = true\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("The White-Flame Draco Brazier hums quietly with the truth of your oath. Restore your Pokémon in its warmth?"))\n'
        '    pbSEPlay("Heal party", 80, 100)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("White truth-fire restores your team completely!"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'White-Flame Draco Brazier', 'at': [cx, 12],
        'pages': [{'trigger': 'action', 'commands': [{'script': oath_and_reshiram_rb}]}],
    })

    # RESHIRAM (`Followers/RESHIRAM`, dead center `(19, 8)`, vanishes cleanly after `S_CH19_RESHIRAM`!)
    E.append({
        'type': 'event', 'name': 'Reshiram of the White Flame', 'at': [cx, 8],
        'pages': [
            {
                'graphic': {'sprite': 'Followers/RESHIRAM', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': oath_and_reshiram_rb}],
            },
            {
                'cond': {'switch': S_CH19_RESHIRAM},
                'trigger': 'touch',
                'commands': [],
            },
        ],
    })

    # SIGRUN AT THE ALTAR (`(15, 12)`) — Guides Oath/Reshiram Trial & Offers Quick Flight back to Wyrmrest!
    sigrun_865_rb = (
        f'if !$game_switches[{S_CH19_OATH}]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Step up to the White-Flame Draco Brazier between us and speak your oath aloud. Say true or say nothing."))\n'
        f'elsif !$game_switches[{S_CH19_RESHIRAM}]\n'
        '  opts = [_INTL("Ask about Reshiram"), _INTL("Fly back to Wyrmrest (460)")]\n'
        '  has_930 = pbRgssExists?("Data/Map930.rxdata")\n'
        '  opts.push(_INTL("Fly to the Bone-Carters\' Camp (930)")) if has_930\n'
        '  opts.push(_INTL("Stay in the Depths"))\n'
        '  c = pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Your oath woke the Light Stone\'s flame. Speak to the brazier — or ride Dreamwing back up when you\'re ready."), opts, opts.length)\n'
        '  if c == 0\n'
        '    pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Reshiram only weighs those who have spoken truth into the brazier. Bring Fairy, Ground, Rock, or Dragon answers — :DRAGONS_DEN fuels its white fire!"))\n'
        '  elsif c == 1\n'
        '    Pokemon.play_cry(:SALAMENCE, 0, 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 460\n'
        '      $game_temp.player_new_x = 80\n'
        '      $game_temp.player_new_y = 15\n'
        '      $game_temp.player_new_direction = 4\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  elsif has_930 && c == 2\n'
        '    Pokemon.play_cry(:SALAMENCE, 0, 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 930\n'
        '      $game_temp.player_new_x = 21\n'
        '      $game_temp.player_new_y = 22\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,happy]Sigrun: Reshiram already flew north for Crownhaven. Meet me inside Wyrmrest\'s Weighing Hall for your eighteenth Seal!"))\n'
        '  if pbConfirmMessage(_INTL("Ride Dreamwing straight back to Wyrmrest (460)?"))\n'
        '    Pokemon.play_cry(:SALAMENCE, 0, 85, 100) rescue nil\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 460\n'
        '      $game_temp.player_new_x = 44\n'
        '      $game_temp.player_new_y = 16\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Sigrun (White-Flame Altar)', 'at': [15, 12],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': sigrun_865_rb}]}],
    })

    # CANON SIDEQUEST: RIFT-SHRINE KEEPER (`AS_LIGHT_STONE_HOME`, S710) — Three Honest Questions -> DRAGONSCALE!
    keeper_rb = (
        f'if $game_switches[{S_865_LIGHTSTONE_HOME}]\n'
        '  pbMessage(_INTL("Rift-Shrine Keeper: The Light Stone\'s cradle rests cleanly in our shrine once more. Walk in honest fire, walker."))\n'
        'else\n'
        '  pbMessage(_INTL("Rift-Shrine Keeper: I tend the empty cradle-cloth of the Light Stone here in the Wyrmscar Depths."))\n'
        '  if pbConfirmMessage(_INTL("Rift-Shrine Keeper: Answer three honest questions before the shrine to receive its ancient blessing?"))\n'
        '    pbMessage(_INTL("Keeper — Question I: Did you walk all eighteen roads alone, or were you carried by those who walked beside you?"), [\n'
        '      _INTL("Carried by every partner and friend"),\n'
        '      _INTL("Every step mattered — both mine and theirs")\n'
        '    ], 1)\n'
        '    pbMessage(_INTL("Keeper — Question II: What weighs heavier in Ashkaar — a crown of iron or a word kept true?"), [\n'
        '      _INTL("A word kept true"),\n'
        '      _INTL("The truth behind the crown")\n'
        '    ], 1)\n'
        '    pbMessage(_INTL("Keeper — Question III: When the white flame asks who you are at Crownhaven, will you flinch?"), [\n'
        '      _INTL("No. I\'ll stand with my eyes open."),\n'
        '      _INTL("Even if I\'m afraid, I won\'t lie.")\n'
        '    ], 1)\n'
        '    pbSEPlay("Anim/HealBell", 85, 105) rescue nil\n'
        '    pbMessage(_INTL("Rift-Shrine Keeper: Three straight answers, and not a flicker of smoke in the brazier. Accept the Rift-Shrine\'s Dragon Scale and Elemental Seed!"))\n'
        '    pbReceiveItem(:DRAGONSCALE)\n'
        '    pbReceiveItem(:ELEMENTALSEED)\n'
        f'    $game_switches[{S_865_LIGHTSTONE_HOME}] = true\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Rift-Shrine Keeper (AS_LIGHT_STONE_HOME)', 'at': [23, 12],
        'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': keeper_rb}]}],
    })

    # Flanking Magma-Alcove Relics (Symmetrical West & East!)
    E.append(CC._visible_item((5, 25), 'CHOICESPECS', 'Item Choice Specs'))
    E.append(CC._visible_item((33, 25), 'MAXREVIVE', 'Item Max Revive'))
    E.append(CC._hidden_item((19, 25), 'ABILITYCAPSULE', 'Hidden Ability Capsule'))

    # Apply certified TS 61 interior shadows & strict verification!
    Lr = WG._apply_den_shadows(Lr, m, E, braziers, 'Map 865 Wyrmscar Depths')
    CC._seal_cells(Lr, TID_FORGE, [(16, 32), (cx, 12)])
    PG.guard(Lr, TID_FORGE, [tuple(e['at']) for e in E] + [(cx, 32), (cx, 13)], 'Map 865 Wyrmscar Depths')

    vis = SA._cave_dir_bfs(Lr, TID_FORGE, E, start=(cx, 32))
    for pt in [(cx, 32), (cx, 34), (cx, 17), (cx, 13), (15, 13), (23, 13), (5, 25), (33, 25), (cx, 9)]:
        assert pt in vis, f'865 Wyrmscar Depths required point {pt} UNREACHABLE in BFS!'
    CC._check_ruby_syntax(E, '865 Wyrmscar Depths')
    print(f'  [STRICT OK] 865 Wyrmscar Depths (39x37, TS 61 :DRAGONS_DEN): vis={len(vis)}, 0 passguard, 0 ruby errors')

    spec = {
        'id': 865,
        'name': 'Wyrmscar Depths',
        'bgm': 'Cave',
        'field': 'DRAGONS_DEN',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': ''},
        'tone': [14, 4, -6, 2],   # Luminous white-gold & ember cathedral glow!
        'fog': {'name': 'prismfall_cave', 'opacity': 28, 'blend': 1, 'zoom': 200, 'sx': 0, 'sy': -1},
        'metadata': {
            'Name': 'Wyrmscar Depths',
            'ShowArea': True,
            'Bicycle': False,
            'MapPosition': POS_865,
            'BattleBack': 'cave1',
        },
        'biome': 'interior',
        'tileset': TID_FORGE,
        'events': E,
    }
    CC._write_spec(865, Lr, spec, '865_wyrmscar_depths.yaml',
                   '# GENERATED by mapgen/layouts/wyrmrest_frontier.py (Act V Batch 5E): 865 Wyrmscar Depths (39x37, TS 61, :DRAGONS_DEN Reshiram Sanctum).\n')
    return Lr


# =================================================================================================
# 8. MAP 868 — THE RAINBOW SCAR (44x38, TS 55 PF Rejuv City, :RAINBOW, ZERO outdoor shadows!)
#    CRITICAL DUAL WARP LANDINGS:
#      - `(22, 34)` spotless walkable prismatic stone (exact landing of `460_wyrmrest.yaml` NW Arch!)
#      - `(2, 15)` spotless walkable prismatic stone (exact landing of `892_dominars_toll.yaml` East Exit!)
#    STRICT ODD-CENTER SYMMETRY: South Exit `20..24`, Stair `20..24`, 5x5 `lm_sun` `20..24, 17..21`!
# =================================================================================================
def build_868():
    W, H = 44, 38
    r, m = PA._new_mountain_map(868, W, H, kit_map={
        1: 'shs5_wf', 2: 'lmw5_wf', 3: 'lmw5_wf', 4: 'shs5_wf', 'default': 'lmw5_wf'
    })

    # ---- 1. Sculpt Radiant 3-Tier Prismatic Bleed Canyon (5-Row Marble & Crystal Cliffs!) ----
    m.ht[:, :] = 4  # Outer prismatic canyon walls (solid S_m2a/S_m3a!)

    # Tier 3 — North Rainbow Overlook & Frozen Crystal Wave Crest (ht=3, y=2..10, x=9..39)
    # Starting cleanly at x=9 eliminates any NW cliff corner overlap with the West Canyon Exit Corridor!
    m.ht[2:11, 9:40] = 3

    # Tier 2 — Central Prismatic Heart Amphitheater & West Canyon Passage -> 892 Dominar's Toll (ht=2, y=11..25, x=4..39)
    m.ht[11:26, 4:40] = 2
    # West Canyon Exit Corridor -> 892 Dominar's Toll: open x=0..8, y=9..21 -> cliff y=8..12, walkable y=13..20! (`(2, 15)` spotless!)
    m.ht[9:22, 0:9] = 2

    # Tier 1 — South Entry Basin from 460 Wyrmrest NW Arch (ht=1, y=26..35, x=4..39)
    m.ht[26:36, 4:40] = 1
    # South Exit Corridor centered on x=22 (`x=19..25, y=33..37` -> warp `x=20..24, y=37`, landing `(22, 34)` spotless!)
    m.ht[33:38, 19:26] = 1

    # Grand Odd 5-Wide Prismatic Marble Staircases (centered dead on x=22 for the Prism Heart!)
    m.stairs(20, 25, w=5, n=5, c='u')   # Central Prism Heart Grand Stair (x=20..24, center 22, y=25..29!)
    m.stairs(31, 10, w=5, n=5, c='u')   # East Rainbow Overlook Stair (x=31..35, y=10..14!)

    m.plan_cliffs(rows=5)

    E = []
    sign_bases = []
    solid_bases = []

    # ---- 2. Frozen Crystal Wave (`gd_wave`), Crystal Spires (`gd_spire`) & 8-Colour Rainbow Crystals! ----
    # FROZEN CRYSTAL WAVE (`gd_wave` 6x5) soaring dramatically on the North Prismatic Overlook!
    CC._place_prop(r, 'gd_wave', 13, 5, solid=True)

    # 6 SHIMMERING CRYSTAL SPIRES (`gd_spire` 2x3) framing the Prism Heart & Canyon Rim!
    for sx, sy in ((8, 18), (34, 16), (16, 15), (27, 15), (9, 30), (33, 30)):
        CC._place_prop(r, 'gd_spire', sx, sy, solid=True)

    # ALL EIGHT RAINBOW CRYSTAL COLOURS encircling the Prism Heart (`x=20..24, y=17..21`)!
    for nm, cx, cy in (
        ('cr_red_t', 18, 17), ('cr_orange_t', 26, 17),
        ('cr_yellow_t', 17, 20), ('cr_green_t', 27, 20),
        ('cr_teal_t', 18, 22), ('cr_blue_t', 26, 22),
        ('cr_purple_t', 21, 6), ('cr_pink_t', 26, 6),
        ('gd_shard0', 5, 13), ('gd_shard1', 5, 18),
        ('gd_shard0', 18, 32), ('gd_shard1', 26, 32),
    ):
        CC._place_prop(r, nm, cx, cy, solid=True)

    # Rainbow-Bloom Crystal Blossom Groves (`nt_tree_pink`, `nt_tree_blue`, `nt_tree_purp`, `nt_blossom`)
    for nm, px, py in (
        ('nt_tree_blue', 36, 6),
        ('nt_tree_purp', 5, 30), ('nt_tree_pink', 36, 30),
        ('nt_blossom', 14, 30), ('nt_tree_blue', 28, 30),
    ):
        CC._place_prop(r, nm, px, py, solid=True)

    # Solid Canyon Signposts
    CC._place_signpost(
        r, E, sign_bases, 'Rainbow Scar South Sign', 25, 33,
        "THE RAINBOW SCAR — Gloaming Fairy Imprint Bleed Zone (:RAINBOW).\n"
        "South: Wyrmrest NW Arch (460)  |  West Canyon: Dominar's Toll (892) & Pilgrim Road to Crownhaven.",
    )
    CC._place_signpost(
        r, E, sign_bases, 'Pilgrim Road West Sign', 6, 14,
        "WEST: DOMINAR'S TOLL (892) — Ashkaar's border toll-gate on Road 19: The Pilgrim Road to Crownhaven.",
    )

    open_868 = (
        [(x, y) for x in range(18, 27) for y in range(32, 38)]
        + [(x, y) for x in range(0, 9) for y in range(11, 21)]
    )
    GF._seal_forest_perimeter(r, open_868, ['nt_tree_pink', 'nt_tree_blue', 'nt_tree_purp', 'nt_blossom'], min_ht=4)

    # ---- 3. Paint Value-Separated Prismatic Marble Terraces, 5x5 Prism Sunburst, Veils & Wild Grass ----
    m.paint()
    CC._paint_tier_ground(r, 4, [P1('S_m2a'), P1('S_m3a')], seed=68)
    CC._paint_tier_ground(r, 3, [P1('lm_plaza0'), P1('lm_plaza1')], seed=69)
    CC._paint_tier_ground(r, 2, [P1('lm_pave0'), P1('lm_pave1'), P1('lm_pave2'), P1('lm_pave3')], seed=70)
    CC._paint_tier_ground(r, 1, [P1('T_f0'), P1('T_f1'), P1('T_f2'), P1('T_f3')], seed=71)

    # ODD 5x5 PRISM SUNBURST MOSAIC (`lm_sun`) dead-centered at `(22, 19)` (`x=20..24, y=17..21`), aligned over Stair `x=20..24`!
    CC._place_sun_mosaic(r, 20, 17)
    # Sleek Prismatic Marble Path linking South Entry `(22, 34)` -> Stair -> Prism Heart -> West Gate `(2, 15)`!
    CC._paint_tile_rect(r, 20, 30, 24, 37, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8681, under_props=True)
    CC._paint_tile_rect(r, 0, 15, 15, 17, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8682, under_props=True)
    CC._paint_tile_rect(r, 13, 18, 19, 20, [P1('lm_plaza0'), P1('lm_plaza1')], seed=8683, under_props=True)

    # Shimmering 18-Imprint Rainbow Veil & Bleed Motes (`lm_veil0..2`, `lm_bleed0..2`) across the canyon!
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    for idx, (vx, vy) in enumerate([
        (22, 19), (20, 19), (24, 19), (22, 17), (22, 21),
        (22, 31), (11, 16), (30, 18), (24, 8), (15, 23), (29, 23),
    ]):
        if not m.cliff[vy, vx] and not m.taken[vy, vx]:
            m.L[2, vy, vx] = veil_t[idx % 3]
            if int(m.L[1, vy, vx]) == 0 and (vx, vy) != (22, 19):
                m.L[1, vy, vx] = bleed_t[idx % 3]

    # 5 Radiant Rainbow-Bloom Wild-Encounter Grass Clearings (`SH_TALL` tag=2 -> triggers [868] Lv 79-83 Rare Fairies!)
    for gi, box in enumerate([
        (6, 21, 14, 24),    # West Canyon Rainbow Grass
        (29, 20, 37, 24),   # East Spire Rainbow Grass
        (8, 33, 16, 35),    # SW Entry Clearing Grass
        (28, 33, 36, 35),   # SE Entry Clearing Grass
        (20, 6, 29, 9),     # North Overlook Rainbow Meadow
    ]):
        PA._paint_grass_patch(r, *box, seed=868 + gi)

    # ---- 4. Events: South Exit <-> 460, Guarded West Exit -> 892, Sliver #5, 18-Colour Tint & Relics ----
    # South Exit -> 460 Wyrmrest NW Arch `(15, 2)` facing down!
    for idx, ex in enumerate(range(20, 25)):
        E.append({
            'type': 'warp', 'name': f'To Wyrmrest {idx + 1}', 'at': [ex, H - 1],
            'to': {'map': 460, 'x': 15, 'y': 2, 'dir': 'down'}, 'se': 'Door exit',
        })

    # Guarded West Exit (`pbRgssExists?("Data/Map892.rxdata")`) -> 892 Dominar's Toll `(93, 49)` facing left!
    for idx, wy in enumerate(range(13, 18)):
        E.append({
            'type': 'event', 'name': f'To Dominars Toll {idx + 1}', 'at': [0, wy],
            'pages': [{
                'trigger': 'touch',
                'through': True,
                'commands': CC._guarded_transfer(
                    892, 93, 49, 'left',
                    "PILGRIM ROAD THRESHOLD — Beyond the Rainbow Scar lies Dominar's Toll (892) and the Pilgrim Road to Crownhaven.",
                    se='Door exit',
                ),
            }],
        })

    # CANON CH19 HEART OF EIGHTEEN COLOURS AT `(22, 19)` -> GLASSFALL SLIVER #5 (`S_868_SLIVER`) + 18-Colour Flash!
    heart_rb = (
        f'if $game_switches[{S_868_SLIVER}]\n'
        '  pbSEPlay("Ring Glass Harmonic", 75, 110) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 220, 255, 120), 12) rescue nil\n'
        'else\n'
        '  pbSEPlay("Ring Glass Harmonic", 95, 115) rescue nil\n'
        '  $game_screen.start_flash(Color.new(255, 150, 120, 175), 8) rescue nil\n'
        '  pbWait(0.2)\n'
        '  $game_screen.start_flash(Color.new(120, 240, 200, 175), 8) rescue nil\n'
        '  pbWait(0.2)\n'
        '  $game_screen.start_flash(Color.new(220, 180, 255, 210), 14) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Suspended in the brightest prism ray gleams the fifth and final shard of this road — Wyrmrest Glassfall Sliver (5/5)!"))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pfm_add(:glassfall_slivers, 1) if defined?(pfm_add)\n'
        '  pbReceiveItem(:FAIRYFEATHER)\n'
        f'  $game_switches[{S_868_SLIVER}] = true\n'
        f'  $game_variables[{V_CH19_STEP}] = 12 if $game_variables[{V_CH19_STEP}].to_i == 11\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Heart of Eighteen Colours (Sliver 5)',
        'at': [22, 19],
        'pages': [
            {'trigger': 'touch', 'through': True, 'commands': [{'script': heart_rb}]},
            {'cond': {'switch': S_868_SLIVER}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # CANON 18-COLOUR BLEED SHIMMER THRESHOLD (`(22, 31)`) — Real Prismatic Ripple!
    echo_rb = (
        'pbSEPlay("Ring Glass Harmonic", 75, 108) rescue nil\n'
        '$game_screen.start_flash(Color.new(255, 180, 130, 120), 8) rescue nil\n'
        'pbWait(0.2)\n'
        '$game_screen.start_flash(Color.new(130, 235, 210, 120), 8) rescue nil\n'
        'pbWait(0.2)\n'
        '$game_screen.start_flash(Color.new(210, 185, 255, 145), 12) rescue nil\n'
        '$game_self_switches[[@map_id, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event',
        'name': 'Rainbow Scar 18-Colour Echo',
        'at': [22, 31],
        'pages': [
            {'trigger': 'touch', 'through': True, 'commands': [{'script': echo_rb}]},
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    })

    # Prism Scholar & Wayfarer Healer on the Rainbow Overlook (`(28, 8)`)
    E.append(PA._healer_npc(
        'Prism-Bleed Scholar', (28, 8), 'NPC 14', 'down',
        "Prism Scholar: Gloaming's Fairy Imprint spilled north right over Wyrmrest's rim and fractured into all eighteen colours! Care to steady your team in the prism light?",
        "Prism Scholar: Radiant and restored! Walk west through the crystal gap to reach Dominar's Toll (892) and Crownhaven's Pilgrim Road.",
    ))
    E.append(CC._make_npc('Sylveon Watcher', (14, 18), 'trainer_AROMALADY', 'right', [
        "Prism Watcher: Rare Sylveon, Togekiss, Florges, and Alcremie dance through the rainbow-bloom clearings here — they love the :RAINBOW field!",
    ]))
    E.append({
        'type': 'event', 'name': 'Scar Sylveon', 'at': [15, 18],
        'pages': [{'graphic': {'sprite': 'Followers/SYLVEON', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'se': 'Cries/SYLVEON'}, 'Sylveon waves its ribbons through a drifting band of eighteen-colour light!']}],
    })

    # Prismatic Relics
    E.append(CC._visible_item((10, 8), 'RARECANDY', 'Item Rare Candy'))
    E.append(CC._visible_item((36, 18), 'EXPERTBELT', 'Item Expert Belt'))
    E.append(CC._hidden_item((35, 8), 'SHINYSTONE', 'Hidden Shiny Stone'))
    E.append(CC._hidden_item((10, 23), 'MAGICALSEED', 'Hidden Magical Seed'))

    # ---- 5. Rubric Dressing (ZERO outdoor shadows!) & Strict Verification ----
    keep_868 = [tuple(e['at']) for e in E] + [
        (22, 34), (22, 35), (22, 33), (21, 34), (23, 34),
        (2, 15), (1, 15), (3, 15), (0, 15),
        (22, 19), (22, 27), (33, 12),
    ]
    PA._dress_mountain_rubric(r, seed=868, hidden_pts=[(35, 8), (10, 23)], exclude_pts=keep_868, max_ht=4)

    # Guarantee BOTH CRITICAL LANDINGS `(22, 34)` (from 460 NW Arch!) & `(2, 15)` (from 892 East Exit!) spotless!
    for cx, cy in ((22, 34), (22, 33), (22, 35), (2, 15), (1, 15), (3, 15)):
        m.L[0, cy, cx] = P1('lm_plaza0')
        m.L[1, cy, cx] = 0
        m.L[2, cy, cx] = 0

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    CC._fix_autotiles_single_layer(Lr)
    north_lip_868 = [(x, 1) for x in range(9, 40)] + [(x, 8) for x in range(0, 9)]
    rim_868 = [(x, y) for y in range(H) for x in range(W) if m.ht[y, x] >= 4]
    CC._seal_cells(Lr, TID_CITY, sign_bases + solid_bases + r.seal_doors + north_lip_868 + rim_868)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E] + [(22, 34), (2, 15)], 'Map 868 The Rainbow Scar')

    CC._verify_map_strict(
        Lr, TID_CITY, E, start=(22, 34), label='868 The Rainbow Scar (44x38 Prismatic Bleed Canyon)',
        check_rubric=True, outdoor=True,
        must_be_clear=[(22, 34), (22, 37), (2, 15), (0, 15), (22, 27), (33, 12), (22, 19)],
        signpost_bases=sign_bases,
    )

    spec = {
        'id': 868,
        'name': 'The Rainbow Scar',
        'bgm': 'Radio - Lullaby',
        'field': 'RAINBOW',
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': ''},
        'tone': [10, 6, 16, 4],   # Luminous prismatic pastel-violet Bleed twilight!
        'fog': {'name': 'prismfall_glass', 'opacity': 42, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': -1},
        'metadata': {
            'Name': 'The Rainbow Scar',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': POS_868,
            'BattleBack': 'distorted',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    CC._write_spec(868, Lr, spec, '868_the_rainbow_scar.yaml',
                   '# GENERATED by mapgen/layouts/wyrmrest_frontier.py (Act V Batch 5E): 868 The Rainbow Scar (44x38, TS 55, :RAINBOW).\n')
    return Lr


def main():
    build_872()
    build_864()
    build_865()
    build_868()


if __name__ == '__main__':
    main()
