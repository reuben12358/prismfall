#!/usr/bin/env python3
"""mapgen/layouts/batch6g_rootdeep_lanternroot.py — Act III Batch 6G (Part C):
The Rootdeep, Lanternroot Waystation, Bespoke 21x16 Lanternroot Pokémon Center & Proof Sheet 241
(3 Grand v2 Maps: 680 The Rootdeep, 690 Lanternroot, 691 Lanternroot Pokémon Center).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`):
  - 680 The Rootdeep (72x130, TS 57 PF Rejuv Cave, Subterranean Glowing Root-Cathedral Route, :CAVE):
      Borderland F subterranean root-cathedral where Elowen's Gossamer roots pierce Nadir's ore shafts:
      * EXACT LIVE NORTH LANDING from built `850_mothwell.yaml`: `(34, 4, down)` spotless!
      * LIVE North Trail `(32..36, 0)` -> `850 Mothwell (37, 53, up)`!
      * LIVE East Tunnel `(71, 96..100)` <-> `692 The Tailings (2, 24, right)` (arrival `(69, 98, left)`)!
      * LIVE Great Freight-Lift Cage `(34..38, 16..17)` <-> `690 Lanternroot (37, 48, up)` (arrival `(36, 20, down)`)!
      * Towering Gossamer Root-Cathedrals (`pf_g_elder`, `pf_g_tree6`, `pf_g_tree4`), glowing fungus lamps,
        overgrown ore-cart rails, Surfable Underground Root-River holding **Canon Hidden Z-Crystal `GRASSIUMZ`**
        (`design/TRIAL_EVENTS.yaml`, `badges >= 8`, root-wrapped Surf island `(14, 57)`!), **Canon Secret
        "The Root That Bleeds"** (`S813`, hooking into Lanternroot's Miner's Wife quest!), **Canon Ch10 Lift
        Road Branch (`V131 0 -> 1`)** (Meridian Calla `S172` / Hollow Runner `S171` / Refugees!), Lift-hand NPC,
        and ALL 3 verified PBS trainers (`Corm`, `Bracken`, `Emmet`)!
  - 690 Lanternroot (76x58, TS 55 PF Rejuv City, Outdoor Glowing-Root Borderland Waystation, :CAVE,
    HealingSpot [690, 22, 16]):
      Terraced lamp-moss & mushroom-farm waystation perched atop the Rootdeep Freight-Lift cliff:
      * 3-Tier sculpted terraces (5-row cliffs!), 1:2:3 skyline: Lanternroot PC (`cv_pc` door `(22, 15)` ->
        LIVE `T690_PC` -> 691!), colossal **Great Lantern-Root Elder Tree** (`pf_g_elder` 12x12!), Ore-Weighing
        Guildhall (`gl_hall` 11x13), Mushroom-Ale Inn (`sp_inn`), tiered glowing mushroom farms (`cv_fung0/1`,
        `Followers/SHIINOTIC`, `MORELULL`, `BRELOOM`), live Nadir/Elowen Trials Board (`pf_trial_board(:NADIR)`),
        Canon Ch10 **"The Envelope"** Kestrel bench beat (`V131 1 -> 2`), Fungus-Grower & Miner's Wife 2-step
        **"The Root That Bleeds"** quest (`S813 -> S822 -> BIGROOT + LUMINOUSMOSS + FULLHEAL`)!
      * LIVE South Freight-Lift Top Station `(35..39, 50..52)` <-> `680 The Rootdeep (36, 20, down)`!
  - 691 Lanternroot Pokémon Center (EXACT 21x16, TS 34 via `pckit.py` — Glowing-Root Timber & Nadir Stone!):
      * 3-tile vaulted cedar-and-stone back wall, stone pilasters, emerald-lit lancet windows & gold clock
      * Value-separated warm oak parquet Botanical Hearth Wing + dark Nadir slate Mineral Assay Wing +
        travertine diamond Healing Dais, lush `EMERALD_MOSS_RUG` glowing-root carpets, 7-wide unobstructed
        `wood` Healing Sanctuary, West Mushroom-Tea Hearth Lounge (free heal!), East Mineral Assay & Glowing
        Spring Basin (`FOUNTAIN_3X3`), automatic TS 34 cast shadows, **0px black void**!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6g_rootdeep_lanternroot.py
    /usr/bin/python3 -I mapgen/layouts/batch6g_rootdeep_lanternroot.py --proof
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
from cavekit import FLOOR, TER, MASS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import act4_drowned_descent as P6B
import sovereigns_ascent as SA
import batch6e_ashkaar_highways as P6EH
import batch6e_cinderhorn_volcano as P6EC
import batch6f_ossaria_highlands as P6FA
import batch6f_miasma_fen_caverns as P6FC
from batch6f_ossaria_highlands import (
    _fill_canopy, _paint_grass_patches, _dress_ground_natural, _scatter_canopy_accents,
    _seal_cutoff_rims,
)

TID_CITY = 55    # 690 Lanternroot (matches 850 Mothwell!)
TID_CAVE = 57    # 680 The Rootdeep (PF Cave Pool, PF Sea Cave, PF Salt Lake, glowing root-cathedral!)
TID_INT = 34     # 691 Lanternroot Pokémon Center

POS_680 = [0, 14, 13]
LANTERNROOT_POS = [0, 12, 12]
LANTERNROOT_HEAL_SPOT = [690, 22, 16]   # Dry passable plaza tile directly south of cv_pc door (22, 15) on 690!

# Canonical Story Flag IDs (`design/FLAGS.md`)
V_CH10_STEP = 131
S_HOLLOW_SANC_OPEN = 171
S_BLACK_SITE_OPEN = 172

# Local Batch 6G Part C Switches (reserved 813, 822 — verified 100% free repo-wide!)
S_BLEEDING_ROOT_680 = 813   # 680 The Rootdeep: Secret "The Root That Bleeds" cut root inspected
S_BLEEDING_DONE_690 = 822   # 690 Lanternroot: Miner's Wife "The Root That Bleeds" sidequest completed

PROOF_241_PATH = (
    '/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/'
    '35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/241_batch6g_nadir_quarry_lanternroot_proof.png'
)


# =================================================================================================
# 1. MAP 680 — THE ROOTDEEP (72x130, TS 57 PF Rejuv Cave, Subterranean Root-Cathedral Route, :CAVE)
#    CRITICAL LIVE INCOMING WARPS:
#      - 850_mothwell.yaml -> 680 (34, 4, down)
#      - 692_the_tailings.yaml -> 680 (69, 98, left)
#      - 690_lanternroot.yaml -> 680 (36, 20, down)
# =================================================================================================
def build_680():
    """The Rootdeep: Colossal 72x130 subterranean Gossamer root-cathedral & ore-shaft route linking
    The Tailings (692), Mothwell (850), and Lanternroot (690) via the Great Freight-Lift! Hosts
    Surf-reached Hidden Z-Crystal GRASSIUMZ, 'The Root That Bleeds' (`S813`), Ch10 Lift Road Branch
    (`V131 0->1`), and ALL 3 verified PBS trainers (`Corm`, `Bracken`, `Emmet`)."""
    W, H = 72, 130
    rng = random.Random(68001)
    m = P6FC.MiasmaCave(W, H, seed=68001, wall_kit='cvG4_f6', ter_kit='cvP4_f6', pool='Cave Pool', base_p='G')

    # --- 1. Sculpted 4-Section Subterranean Root-Cathedral Cavern (Floor-Level Surfable Underground River!) ---
    #   North Passage (y=0..15, x=29..41): Root-Trail arrival from `850 Mothwell` (`(34, 4)` spotless!)
    #   Great Freight-Lift Vault (y=13..36, x=14..58): Towering 4-chain ore lift cage (`(36, 17)` -> `690`),
    #       Lift Road Ch10 branch (`y=24`), Lift-hand NPC!
    #   Underground Root-River Cavern (y=44..67, x=7..65): Flowing Surfable subterranean river (`w` = PF Cave Pool / `s` = PF Sea Cave)
    #       with flush stone shorelines + **West Root-Wrapped Surf Island (`x=10..19, y=52..62`)** holding `GRASSIUMZ`!
    #   Lower Root-Cathedral & Overgrown Mine Shafts (y=67..120, x=10..63): Massive Gossamer roots piercing
    #       Nadir ore rails, Secret Bleeding Root Grotto (`x=50..62, y=72..82`), East Tunnel -> `692 The Tailings` (`(69, 98)`)!
    m.ht[:] = MASS
    m.cls[:] = '.'
    # Carve North Mothwell Trail Corridor (`x=29..41, y=0..15`)!
    m.box(29, 0, 41, 15, FLOOR, '.')
    # Carve Great Freight-Lift Vault (`x=14..58, y=13..36`)
    m.box(14, 13, 58, 36, FLOOR, '.')
    # Carve Twin Root-Cathedral Connecting Aisles (`x=24..48, y=35..44`)
    m.box(24, 35, 48, 44, FLOOR, '.')
    # Carve Surfable Underground Root-River Basin AT FLOOR HEIGHT (`s` = Sea Cave, `w` = glowing Cave Pool — flush shores!)
    m.box(7, 44, 65, 67, FLOOR, 's')
    m.box(20, 47, 31, 63, FLOOR, 'w')       # Glowing central current between causeway and GRASSIUMZ Surf Island!
    # East-Center Walkable Root-River Causeway (`x=32..44, y=44..68`) + East Overlook Bank (`x=53..63, y=46..66`)!
    m.box(32, 44, 44, 68, FLOOR, '.')
    m.box(53, 46, 63, 66, FLOOR, '.')
    m.box(44, 53, 53, 58, FLOOR, '.')       # East Bank grate-bridge connector across river!
    # West Root-Wrapped Surf Island (`x=10..19, y=52..62` — genuinely surrounded by flush Surfable underground river!)
    m.box(10, 52, 19, 62, FLOOR, '.')
    # Carve Lower Root-Cathedral Hall & Bleeding Root Grotto (`x=10..63, y=67..119`)
    m.box(10, 67, 63, 119, FLOOR, '.')
    # Luminous subterranean mineral pools inside lower cathedral (flush at FLOOR height!)
    m.box(14, 80, 25, 90, FLOOR, 'w')
    m.box(14, 104, 29, 113, FLOOR, 'w')
    m.box(44, 104, 57, 113, FLOOR, 'w')
    # Carve East Tailings Tunnel Exit (`x=60..71, y=93..103` -> `(69, 98)` & `(71, 98)` spotless!)
    m.box(60, 93, 71, 103, FLOOR, '.')

    m.plan_cliffs(rows=4)

    # Value-Separated Subterranean Stone Floor Zones
    m.floor_zone(29, 0, 41, 15, 'slate')
    m.floor_zone(14, 13, 58, 36, 'plaza')       # Great Freight-Lift Vault
    m.floor_zone(32, 44, 44, 68, 'obsidian')    # Underground River Causeway
    m.floor_zone(10, 52, 19, 62, 'plaza')       # GRASSIUMZ Root-Wrapped Surf Island!
    m.floor_zone(10, 67, 63, 119, 'slate')      # Lower Root-Cathedral
    m.floor_zone(60, 93, 71, 103, 'obsidian')   # East Tailings Mine-Tunnel

    m.paint()

    # Crisp Flagstone Central Processional & East Bank Iron Grate
    plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
    pave = [P1('lm_pave0'), P1('lm_pave1')]
    grate = P1('lm_grate')
    for y in range(0, H):
        for x in range(0, W):
            if m.cliff[y, x] or m.ht[y, x] < FLOOR or m.cls[y, x] != '.':
                continue
            if (31 <= x <= 39 and 0 <= y <= 44) or (34 <= x <= 42 and 44 <= y <= 104) or (34 <= x <= 71 and 95 <= y <= 101):
                m.L[0, y, x] = plaza[(x + y) % 2] if (14 <= y <= 32) else pave[(x + y) % 2]
            elif 44 <= x <= 53 and 54 <= y <= 57:
                m.L[0, y, x] = grate
            elif 12 <= x <= 17 and 54 <= y <= 60:
                m.L[0, y, x] = plaza[(x + y) % 2]

    # Overgrown Nadir Ore-Cart Rails leading from The Tailings (`x=71, y=98`) up toward the Freight-Lift!
    P6EH._paint_rail_line(m, [(40, 99), (68, 99)])
    P6EH._paint_rail_line(m, [(40, 74), (40, 99)])
    P6EH._paint_rail_line(m, [(20, 26), (32, 26)])
    P6EH._paint_rail_line(m, [(41, 26), (54, 26)])

    # --- 2. HERO ARCHITECTURE: Great Freight-Lift, Towering Gossamer Root-Cathedrals & Glowing Fungus ---
    # Great Freight-Lift Cage Headframe (`y=14..18`, centered on `x=36`, warp strip at `(34..38, 17)`!)
    P6A._stamp_into(m, W, H, 'gt_tower', 30, 13, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'gt_tower', 40, 13, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'hb_crane', 25, 16, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'hb_crane', 45, 16, solid=True, top_rows=2)
    P6A._stamp_into(m, W, H, 'lm_lift', 35, 14, solid=True, top_rows=2)
    # Towering Gossamer Root-Cathedral Columns (`pf_g_tree6` 8x8, `pf_g_tree4` 6x7) descending through the cavern roof!
    for tn, tx, ty in (
        ('pf_g_tree6', 16, 17), ('pf_g_tree6', 49, 17),
        ('pf_g_tree4', 18, 69), ('pf_g_tree6', 46, 82),
        ('pf_g_tree4', 12, 92), ('pf_g_tree4', 32, 108),
        ('pf_g_tree2', 11, 51),  # Root-wrapped tree directly framing the GRASSIUMZ Surf Island (clear of (14,57)!)
        ('pf_g_tree2', 56, 70),  # The Bleeding Root tree in the quiet east side grotto (`S813`)!
    ):
        P6A._stamp_into(m, W, H, tn, tx, ty, solid=True, top_rows=max(2, STAMPS[tn]['h'] - 2))

    # Glowing Fungus Lamps, Bioluminescent Crystals, Overgrown Ore Carts & Campfire Rest Brazier
    for nm, px, py in (
        ('pf_glow', 32, 22), ('pf_glow', 40, 22),
        ('pf_glow', 33, 46), ('pf_glow', 42, 46),
        ('pf_glow', 33, 66), ('pf_glow', 42, 66),
        ('pf_glow', 54, 76), ('pf_glow', 15, 57),
        ('cv_lamp_on', 32, 8), ('cv_lamp_on', 39, 8),
        ('cv_lamp_on', 33, 35), ('cv_lamp_on', 41, 35),
        ('cv_lamp_on', 34, 84), ('cv_lamp_on', 42, 84),
        ('cv_lamp_on', 62, 95), ('cv_lamp_on', 62, 101),
        ('cr_green_t', 27, 29), ('cr_teal_t', 45, 29),
        ('cr_green_t', 56, 48), ('cr_teal_t', 56, 62),
        ('cr_purple_t', 28, 76), ('cr_green_t', 28, 96),
        ('cr_teal_t', 48, 100), ('cr_purple_t', 17, 54),
        ('cv_cart', 22, 26), ('cv_cart', 52, 26), ('cv_cart', 44, 99),
        ('fw_brazier', 31, 94),          # South Entry Rest Brazier (base `(31, 95)`)!
        ('pf_signpost', 64, 94),         # East Rootdeep Road Sign (base `(64, 95)`)!
        ('pf_signpost', 32, 19),         # Lift Road Sign (base `(32, 20)`)!
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Scatter glowing subterranean fungi (`cv_fung0/1`) along mossy cavern margins (keep paved lift deck & GRASSIUMZ flagstones clean!)
    for y in range(4, H - 4):
        for x in range(8, W - 8):
            if m.ht[y, x] >= FLOOR and m.cls[y, x] == '.' and not m.cliff[y, x] and not m.taken[y, x] and m.L[1, y, x] == 0:
                if (14 <= y <= 36) or (10 <= x <= 19 and 52 <= y <= 62):
                    continue
                if not (32 <= x <= 40 and (y <= 34 or 44 <= y <= 104)) and not (x >= 58 and 95 <= y <= 102):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = P1(rng.choice(('cv_fung0', 'cv_fung1')))

    # Ensure Freight-Lift cage platform `(34..38, 17..21)` & Mothwell landing `(34, 4)` are spotless
    for lx in range(34, 39):
        for ly in (17, 18, 19, 20, 21):
            m.L[0, ly, lx] = plaza[(lx + ly) % 2]
            m.L[1, ly, lx] = 0
            m.taken[ly, lx] = False

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)

    # Clear key arrival / interaction pads cleanly
    for x, y in [(34, 4), (34, 0), (36, 20), (36, 17), (69, 98), (71, 98), (14, 57), (56, 77)]:
        for dx, dy in ((0, 0), (-1, 0), (1, 0)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < W and 0 <= yy < H and m.ht[yy, xx] >= FLOOR and m.cls[yy, xx] == '.':
                Lr[1, yy, xx] = 0

    avoid = [(34, 0), (34, 4), (36, 17), (36, 20), (69, 98), (71, 98), (14, 57), (56, 77)]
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
    print(f'  [680 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]})')

    # --- 3. Events: Live Warps (850, 692, 690 Freight-Lift), Ch10 Branch, GRASSIUMZ, Bleeding Root & 3 PBS Trainers ---
    E = []
    # LIVE North Trail -> `850 Mothwell (37, 53, 'up')` (850 transfers to 680 `(34, 4, down)`)!
    P6A._warp_strip(E, 'North Trail to Mothwell', [(x, 0) for x in range(32, 37)], 850, 37, 53, 'up', se='Door exit')
    # LIVE East Mine-Tunnel -> `692 The Tailings (2, 24, 'right')`!
    P6A._warp_strip(E, 'East Tunnel to The Tailings', [(71, y) for y in range(96, 101)], 692, 2, 24, 'right', se='Door exit')
    # LIVE GREAT FREIGHT-LIFT -> `690 Lanternroot (37, 48, 'up')`!
    P6A._warp_strip(E, 'Freight-Lift up to Lanternroot', [(x, 17) for x in range(34, 39)], 690, 37, 48, 'up', se='Door enter')

    # CANON CH10 LIFT ROAD BRANCH (`story/28_SCRIPT_CH10.md` L84-176, `V131 == 0 -> 1`!)
    branch_rb = (
        f'if $game_variables[{V_CH10_STEP}] == 0\n'
        '  m_high = (defined?(pf_cond) && pf_cond("standing(:MERIDIAN) >= 4")) rescue false\n'
        '  h_high = (defined?(pf_cond) && pf_cond("standing(:HOLLOW) >= 4")) rescue false\n'
        '  if m_high\n'
        '    pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: \\\\PN. Calla Wren, from the Chairman\'s office. We met at the Landing — nobody remembers the person holding the scanner."))\n'
        '    pbMessage(_INTL("Calla: The Chairman asked me to offer you a tour of our research station just off the Lift Road. It\'s a Fellowship privilege. ...You can say no."))\n'
        '    if pbConfirmMessage(_INTL("Note the maintenance door to the Meridian Black Site?"))\n'
        f'      $game_switches[{S_BLACK_SITE_OPEN}] = true\n'
        '      pbMessage(_INTL("Calla: The steel maintenance seal beside the lift-wall is unlocked for you. Project NULL awaits inside... I\'m sorry. It isn\'t a zoo. I don\'t know what it is."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[CALLA,neutral]Calla: Of course. (She writes something down. She seems relieved.)"))\n'
        '    end\n'
        '  elsif h_high\n'
        '    pbMessage(_INTL("(A boy in a grey cowl too big for him steps out from behind an overgrown ore cart, cradling an Alolan Grimer.)"))\n'
        '    pbMessage(_INTL("Hollow Runner: You\'re the one who walks in. Brother Wick wants you — not for anything bad! He said to say \'not for anything bad\' twice. Not for anything bad."))\n'
        '    pbMessage(_INTL("Hollow Runner: Behind the hanging root curtain at the deep floor of Grudgestone Quarry, the Hollow Sanctuary is open for you now."))\n'
        f'    $game_switches[{S_HOLLOW_SANC_OPEN}] = true\n'
        '  else\n'
        '    pbMessage(_INTL("(The great freight-lift cage groans down empty and rises full — a Nadir family with lashed furniture, an old man holding a Pidove cage, a woman carrying a pit-fighter\'s belt.)"))\n'
        '    pbMessage(_INTL("Refugee Woman: They put the scanners on the cage-foot the morning after the Conclave. My husband\'s tint came up \'Hollow-adjacent\'. He sells noodles."))\n'
        '    pbMessage(_INTL("Old Man with a Pidove: Sixty years in Nadir. Never been up. Is it true the sky\'s blue? My granddaughter says it\'s blue. I think she\'s having me on."))\n'
        '  end\n'
        f'  $game_variables[{V_CH10_STEP}] = 1\n'
        'end'
    )
    for idx, bx in enumerate((34, 35, 36, 37, 38), 1):
        E.append({
            'type': 'event', 'name': f'Lift Road Branch Trigger {idx}', 'at': [bx, 24],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': branch_rb}]}],
        })

    # Lift-Hand NPC & Atmospheric Refugee/Runner NPCs near the Freight-Lift!
    E.append(P6A._npc('Rootdeep Lift-Hand', [39, 19], 'NPC 21', 'left', [
        'Lift-Hand: Up\'s free today. Up\'s been free all week.',
        'Lift-Hand: Everybody wants to go up to Lanternroot. Nobody wants to come down.',
    ]))
    E.append(P6A._npc('Old Man with Pidove', [31, 27], 'NPC 19', 'right', [
        'Old Man: Sixty years in Nadir, never been topside. Is it really blue up past the roots?',
    ]))
    E.append(P6A._follower('Lift Pidove', [32, 27], 'PIDOVE', 'up',
                           'Pidove coos softly inside its wicker travel-cage, ruffling its feathers at the cool draft from above.'))

    # CANON HIDDEN Z-CRYSTAL: GRASSIUMZ (`design/TRIAL_EVENTS.yaml` L488-492, Surf island `(14, 57)`!)
    grassz_rb = (
        'if $game_self_switches[[680, @event_id, "A"]]\n'
        '  pbMessage(_INTL("The damp pale root curls peacefully around an empty hollow where Grassium Z once shone."))\n'
        'elsif $player && $player.badge_count >= 8 && !$bag.has?(:GRASSIUMZ)\n'
        '  got = if defined?(pf_z_crystal)\n'
        '    pf_z_crystal(:GRASSIUMZ, "A root has grown right round a sliver of green glass, as if to keep it.")\n'
        '  else\n'
        '    pbMessage(_INTL("A root has grown right round a sliver of green glass, as if to keep it."))\n'
        '    pbReceiveItem(:GRASSIUMZ)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[680, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'elsif $bag.has?(:GRASSIUMZ)\n'
        '  $game_self_switches[[680, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        '  pbMessage(_INTL("The damp pale root curls peacefully around an empty hollow where Grassium Z once shone."))\n'
        'else\n'
        '  pbMessage(_INTL("(A pale Gossamer root curls protectively around a faintly ringing sliver of green glass — return once you hold 8 Warden Seals.)"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Z-Crystal: GRASSIUMZ', 'at': [14, 57],
        'pages': [
            {'trigger': 'action', 'commands': [{'script': grassz_rb}]},
            {'cond': {'self': 'A'}, 'trigger': 'action', 'through': True,
             'commands': ['The damp pale root curls peacefully around an empty hollow where Grassium Z once shone.']},
        ],
    })

    # CANON SECRET: "THE ROOT THAT BLEEDS" (`S813` -> hooks into Lanternroot `690` Miner's Wife quest!)
    bleed_rb = (
        f'if $game_switches[{S_BLEEDING_ROOT_680}]\n'
        '  pbMessage(_INTL("THE BLEEDING ROOT — Fresh axe-marks weep thick crimson sap down the ancient Gossamer bark. The Miner\'s Wife up in Lanternroot needs to hear about this."))\n'
        'else\n'
        '  pbSEPlay("Anim/Poison", 75, 90) rescue nil\n'
        '  pbMessage(_INTL("(Deep in the east grotto, a pale Gossamer root the width of a mill-pillar bears a fresh axe-notch — weeping warm crimson sap like real blood!)"))\n'
        '  pbMessage(_INTL("(You collect a drop of the glowing crimson resin on a moss leaf. Someone in Lanternroot above will know what this means!)"))\n'
        f'  $game_switches[{S_BLEEDING_ROOT_680}] = true\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'The Root That Bleeds (Secret Hook)', 'at': [57, 76],
              'pages': [{'trigger': 'action', 'commands': [{'script': bleed_rb}]}]})

    # Entry Healing Brazier + Road Signs
    E.append(SA._heal_brazier_ev(
        'Rootdeep Rest Brazier', (31, 95),
        'A warm fungus-oil brazier glows gently beneath the towering Gossamer roots.',
    ))
    E.append(P6A._sign('Rootdeep Road Sign', [64, 95],
                       'THE ROOTDEEP — where Elowen\'s roots come through Nadir\'s roof. → the Tailings · ↑ the Great Freight-Lift (to Lanternroot & Mothwell).'))
    E.append(P6A._sign('Freight-Lift Notice', [32, 20],
                       'ROOTDEEP FREIGHT-LIFT — Step onto the iron cage deck north to ascend to Lanternroot (Elowen Downs). Continue north past the shaft for Mothwell.'))

    # ALL 3 VERIFIED PBS TRAINERS FOR MAP 680 (`pbs/trainers.txt: # Map 680 The Rootdeep`)!
    E.append(P6B._trainer_event(
        'Hiker Corm', [37, 88], 'trainer_HIKER', 'left',
        'HIKER', 'Corm',
        'Hiker Corm: Roots overhead, glowing spores underfoot — I lost the ore-road an hour ago! Battle me to clear my head!',
        'Hiker Corm: Roots above, spores below. I got lost between.',
        field='CAVE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Pokémon Ranger Bracken', [37, 56], 'trainer_POKEMONRANGER_F', 'right',
        'POKEMONRANGER_F', 'Bracken',
        'Pokémon Ranger Bracken: The underground river feeds every root above our heads! Show me you\'ve earned daylight topside!',
        'Pokémon Ranger Bracken: The lift goes up to the pastures. You\'ve earned daylight.',
        field='CAVE', sight=4,
    ))
    E.append(P6B._trainer_event(
        'Bug Catcher Emmet', [36, 36], 'trainer_BUGCATCHER', 'down',
        'BUGCATCHER', 'Emmet',
        'Bug Catcher Emmet: Every spore-bug down in the Rootdeep glows emerald in the dark! Watch my team light you up!',
        'Bug Catcher Emmet: They glow in the dark. Didn\'t help.',
        field='CAVE', sight=4,
    ))

    # Collectibles
    E.append(P6A._item_ball([59, 54], 'LEAFSTONE', 'Item 680 LeafStone'))
    E.append(P6A._item_ball([17, 74], 'BIGROOT', 'Item 680 BigRoot'))
    E.append(P6A._item_ball([52, 92], 'MAXPOTION', 'Item 680 MaxPotion'))
    E.append(P6A._item_ball([15, 59], 'GRASSGEM', 'Item 680 GrassGem'))  # Bonus gem on the GRASSIUMZ Surf Island!
    E.append(P6A._hidden_item([36, 70], 'BALMMUSHROOM', 'Hidden 680 BalmMushroom'))

    P6A._seal_cells(Lr, TID_CAVE, [(31, 95), (64, 95), (32, 20), (57, 76)])
    P6EC._verify_cinderhorn_map(
        Lr, TID_CAVE, E, starts=[(34, 4), (14, 57)], label='680 The Rootdeep',
        must_be_clear=[(34, 0), (34, 4), (36, 17), (36, 20), (69, 98), (71, 98), (14, 58), (57, 77)],
        outdoor=False, check_rubric=False,
    )

    spec = {
        'id': 680,
        'name': 'The Rootdeep',
        'parent': 690,
        'bgm': 'Cave',
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 55},
        'field': 'CAVE',
        'tone': [-14, 4, -8, 12],
        'fog': {'name': 'prismfall_spores', 'opacity': 26, 'blend': 1, 'zoom': 180, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': False,
            'Bicycle': True,
            'MapPosition': POS_680,
            'BattleBack': 'cave1',
        },
        'biome': 'cave',
        'rubric': False,
        'walk_from': [[14, 57]],
        'tileset': TID_CAVE,
        'events': E,
    }
    P6A._write_spec(680, Lr, spec, '680_the_rootdeep.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_rootdeep_lanternroot.py (Batch 6G): 680 The Rootdeep (72x130, TS 57, live <-> 850/692/690 + GRASSIUMZ + Bleeding Root).\n')
    return Lr


# =================================================================================================
# 2. MAP 690 — LANTERNROOT (76x58, TS 55 PF Rejuv City, Terraced Glowing-Root Town, :CAVE, HealingSpot)
# =================================================================================================
def build_690():
    """Lanternroot: Terraced Nadir/Elowen glowing-root & mushroom-farm waystation perched atop the
    Rootdeep Freight-Lift cliff! Features 1:2:3 skyline (Lanternroot PC `T690_PC` -> 691, Great Lantern-Root
    Elder Tree `pf_g_elder` 12x12, Ore-Weighing Guildhall `gl_hall` 11x13, Mushroom-Ale Inn), live Trials
    Board (`pf_trial_board(:NADIR)`), Canon Ch10 Kestrel 'The Envelope' bench beat (`V131 1->2`), and the
    2-step 'The Root That Bleeds' sidequest (`S813 -> S822`)!"""
    W, H = 76, 58
    rng = random.Random(69001)
    kdict = {1: 'sh5_f6', 2: 'rw5_f6', 3: 'sh5_f6', 'default': 'sh5_f6'}
    m = K.RMap(W, H, TID_CITY, seed=69001, water='Ocean', kit=kdict)
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'd': ('Gravel Spring', 'pf'),
        'm': ('DirtDark', 'rejuvenation'),
        'c': ('Saltmere Cobbles', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Glowing-Root Waystation Terraces (5-Row Stone & Root-Draped Cliffs!) ---
    #   Tier 2 (`ht=2`, y=4..20): Upper Civic Terrace — Lanternroot PC (`cv_pc` door `(22,15)` -> `T690_PC`!),
    #       colossal Great Lantern-Root Elder Tree (`pf_g_elder` 12x12!), Ore-Weighing Guildhall (`gl_hall`!), Mushroom-Ale Inn!
    #   Tier 1 (`ht=1`, y=21..54): Terraced Lamp-Moss & Mushroom Farms, Glowing Root-Spring Canal,
    #       Miners' Weighing Yard, South Freight-Lift Top Station (`(35..39, 50..52)` -> `680`!) & Kestrel's Bench!
    #   Tier 3 (`ht=3`, y=0..4): Elowen forested ridge backdrop framing the glowing elder canopy!
    m.ht[:] = 1
    # Organically stepped 3-promontory Upper Civic Terrace (`ht=2`) — breaks straight horizontal mirror symmetry!
    m.ht[4:20, 0:31] = 2                  # West Inn, Verdance Root-Arch `(4, 18)` & PC Terrace (`ylip=19`)!
    m.ht[4:22, 31:48] = 2                 # Central Elder-Tree Overlook Promontory (projects 2 rows south!)
    m.ht[5:19, 48:71] = 2                 # East Guildhall Terrace (`ylip=18`)
    m.ht[16:19, 64:71] = 1
    # Asymmetric Elowen forested northern ridge (`ht=3`)
    m.ht[0:5, 0:25] = 3
    m.ht[0:3, 25:51] = 3
    m.ht[0:6, 51:76] = 3
    # Asymmetric SW & SE Mushroom-Farm Overlook Bluffs (`ht=2`) framing the Freight-Lift Top Station organically!
    m.ht[39:49, 4:24] = 2
    m.ht[43:51, 55:72] = 2
    m.ht[43:46, 55:60] = 1

    # Grand 5-Row Town Staircases (organically asymmetric spacing!)
    m.stairs(20, 19, w=5, n=5, c='d')     # West Civic Stair leading directly up to Lanternroot PC `(22, 15)`!
    m.stairs(52, 18, w=5, n=5, c='d')     # East Guildhall & Elder-Tree Stair (`ylip=18 -> lands y=23`)!
    m.stairs(12, 48, w=4, n=5, c='d')     # SW Mushroom-Farm Terrace Stair (`ylip=48 -> lands y=53`)!
    m.stairs(61, 50, w=4, n=5, c='d')     # SE Mushroom-Farm Terrace Stair (`ylip=50 -> lands y=55`)!

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Clear Glowing Root-Spring Town Ponds (`RJ Ocean`, 0 walkable water!) spanned by a warm timber footbridge!
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[28:35, 27:43] = True        # Central-West Lamp-Moss Spring Pond (shifted west, asymmetric!)
    pond_mask[28:30, 27:30] = False; pond_mask[33:35, 41:43] = False
    pond_mask[32:38, 60:69] = True        # East Irrigation Pond (shifted SE!)
    pond_mask &= (m.ht == 1) & (~m.cliff)
    P6A._paint_auto_mask(m, pond_mask, 'Ocean', 'rejuvenation', cls_char='w')
    m.ht[pond_mask] = 0

    # Value-Separated Cobblestone Promenades, Curving Downs Highway & Lift Station Deck!
    road_mask = np.zeros((H, W), dtype=bool)
    road_mask[15:19, 0:63] = True         # Upper Civic Promenade: Verdance Root-Arch `(0,17)` & `(4,18)` -> Inn -> PC `(22,16)` -> Elder Tree -> Guildhall!
    road_mask[19:38, 20:25] = True        # West PC Stair -> Market Avenue
    road_mask[18:40, 52:57] = True        # East Guild Stair -> Mushroom Farms
    road_mask[24:28, 0:28] = True         # West Elowen Downs Highway (`(0,26)` spotless!)
    road_mask[28:33, 24:54] = True        # Central Pond-Bridge Crossing Curve!
    road_mask[27:31, 50:76] = True        # East Prism Falls Highway (offset 3 rows south of west highway!)
    road_mask[34:38, 14:40] = True        # West Mushroom-Market Avenue!
    road_mask[36:40, 35:60] = True        # East Weighing-Yard Avenue (staggered 2 rows south!)
    road_mask[35:54, 34:42] = True        # South Freight-Lift Processional -> Lift Top Station (`(37, 48)` spotless!)
    road_mask[44:53, 30:46] = True        # Freight-Lift Top Station & Kestrel's Bench Plaza!
    road_mask[41:55, 11:18] = True        # SW Mushroom Terrace Stair & Walk
    road_mask[45:57, 59:66] = True        # SE Mushroom Terrace Stair & Walk

    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    grass_t = int(m.L[0, 38, 8]) if m.ht[38, 8] >= 1 else grv_t
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            h = int(m.ht[y, x])
            if road_mask[y, x]:
                m.L[0, y, x] = flg_t if (h >= 2 or (30 <= x <= 46 and 44 <= y <= 52)) else cob_t
                m.L[1, y, x] = 0
            elif h >= 2:
                m.L[0, y, x] = grass_t
            else:
                m.L[0, y, x] = drk_t if ((28 <= y <= 39 and 7 <= x <= 19) or (35 <= y <= 43 and 57 <= x <= 68)) else grass_t

    # Warm Timber Footbridge crossing the Central Lamp-Moss Spring Pond (`y=29..32, x=27..44`)!
    bridges = [
        P6A._paint_bridge_h(m, 27, 44, 29, 32, style='fw'),
    ]

    # --- 2. 1:2:3 SKYLINE ARCHITECTURE: PC, Great Elder Tree (12x12!), Guildhall, Inn & Lift Headhouse ---
    bldgs = []
    # Midground Civic: Lanternroot Pokémon Center (`cv_pc` 7x7 at `(19, 9)` -> EXACT DOOR `(22, 15)` -> `HealingSpot [690, 22, 16]`!)
    P6A._stamp_into(m, W, H, 'cv_pc', 19, 9, solid=True, top_rows=2, record_bldg=bldgs)
    # HERO CENTERPIECE: Colossal Great Lantern-Root Elder Tree (`pf_g_elder` 12x12 at `(32, 3)`) towering over the town!
    P6A._stamp_into(m, W, H, 'pf_g_elder', 32, 3, solid=True, top_rows=9, record_bldg=bldgs)
    # Midground East: Ore-Weighing & Lamp-Moss Guildhall (`gl_hall` 11x13 at `(54, 5)`)!
    P6A._stamp_into(m, W, H, 'gl_hall', 54, 5, solid=True, top_rows=4, record_bldg=bldgs)
    # Foreground West: Mushroom-Ale Inn (`sp_inn` 6x8 at `(10, 8)`) & Fungus-Grower Cottage (`sh_cot` 8x7 at `(7, 29)`)!
    P6A._stamp_into(m, W, H, 'sp_inn', 10, 8, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'sh_cot', 7, 29, solid=True, top_rows=2, record_bldg=bldgs)
    # Miners' Weighing Station (`cv_little` 6x7 at `(58, 32)`) & South Freight-Lift Headhouse!
    P6A._stamp_into(m, W, H, 'cv_little', 58, 32, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_crane', 31, 49, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'hb_wheelhouse', 42, 50, solid=True, top_rows=2, record_bldg=bldgs)
    P6A._stamp_into(m, W, H, 'lm_lift', 36, 51, solid=True, top_rows=1, record_bldg=bldgs)

    # Ore-Weighing Cart Rail leading from the Lift Top Station to the Miners' Weighing House!
    P6EH._paint_rail_line(m, [(44, 48), (52, 48)])
    P6EH._paint_rail_line(m, [(52, 39), (52, 48)])

    # Glowing Lamp-Moss Clusters, Mushroom Farm Beds, Market Stalls, Kestrel's Station Bench & Trials Board!
    for nm, px, py in (
        ('pf_pcsign', 26, 15),
        ('pf_glow', 30, 14), ('pf_glow', 45, 15),
        ('pf_glow', 32, 36), ('pf_glow', 43, 37),
        ('pf_glow', 9, 43), ('pf_glow', 63, 45),
        ('pf_lantern', 18, 16), ('pf_lantern', 49, 16),
        ('pf_lantern', 26, 35), ('pf_lantern', 47, 36),
        ('pf_lantern', 33, 47), ('pf_lantern', 41, 47),
        ('pf_stonebench', 42, 46),        # Kestrel's Lift-Station Bench ("The Envelope")!
        ('pf_stall0', 27, 38), ('pf_stall1', 45, 40),
        ('pf_planter0', 14, 43), ('pf_planter1', 17, 43),
        ('pf_planter2', 57, 44), ('pf_planter3', 65, 44),
        ('pf_signpost', 32, 44),          # Lift Station Notice (base at 32, 45)!
        ('pf_signpost', 28, 16),          # Lanternroot Trials Board (base at 28, 17 -> stand 28, 18)!
        ('pf_signpost', 7, 22),           # West Crown Road Sign (base at 7, 23)
        ('pf_signpost', 68, 25),          # East Prism Falls Sign (base at 68, 26)
        ('cv_cart', 50, 48), ('hb_barrels', 65, 39),
        ('fw_brazier', 31, 41), ('fw_brazier', 44, 41),
    ):
        P6A._stamp_into(m, W, H, nm, px, py, solid=True, top_rows=max(1, STAMPS[nm]['h'] - 1))

    # Tiered Mushroom Farm Soil Plots (`cv_fung0/1` thriving on dark rich root-loam!)
    for fx, fy in (
        (10, 45), (12, 45), (15, 45), (18, 45), (10, 46), (14, 46), (17, 46),
        (57, 46), (59, 46), (62, 46), (64, 46), (58, 47), (61, 47), (64, 47),
        (10, 37), (12, 37), (14, 37), (64, 40), (66, 40), (68, 40),
    ):
        if m.ht[fy, fx] >= 1 and not m.cliff[fy, fx] and not m.taken[fy, fx]:
            m.L[1, fy, fx] = P1(rng.choice(('cv_fung0', 'cv_fung1')))

    # Lush Elowen-Nadir Borderland Canopy framing the perimeter (deep overlapping 3-4 row forest!)
    canopy_mask = np.zeros((H, W), dtype=bool)
    canopy_mask[0:9, 0:31] = True
    canopy_mask[0:9, 44:76] = True
    canopy_mask[4:15, 0:7] = True
    canopy_mask[4:25, 68:76] = True
    canopy_mask[29:58, 0:6] = True
    canopy_mask[32:58, 69:76] = True
    canopy_mask[53:58, 0:32] = True
    canopy_mask[53:58, 44:76] = True
    canopy_mask &= (~road_mask) & (~pond_mask) & (~m.cliff) & (~m.taken) & (m.ht >= 1)
    _fill_canopy(m, W, H, canopy_mask, rng,
                 trees=('nt_olive', 'nt_lime', 'nt_teal_a', 'nt_pine_a', 'tr_oak', 'tr_oak2'),
                 step_x=2, step_y=2)

    _dress_ground_natural(m, W, H, [
        P1('cv_fung0'), P1('cv_fung1'), P1('gr_clover0'), P1('gr_clover1'),
        P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_fern0'), P1('pf_stepstone0'),
    ], rng, road_mask, prob=0.90, exclude_rects=[(0, 15, 64, 19), (33, 46, 42, 53), (0, 23, 6, 28), (70, 26, 76, 31)])

    # Water-safe pond lilies & gentle mist over the glowing Root-Spring Pond (keep cobblestone promenades crisp!)
    w_rocks = [P1('cs_wrock0'), P1('cs_wrock1')]
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if pond_mask[y, x] and m.cls[y, x] == 'w' and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if (x + y) % 2 == 0:
                    r = rng.random()
                    if r < 0.35 and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                        P6A._stamp_into(m, W, H, 'nt_lily', x, y - 1, solid=True, top_rows=1)
                    elif r < 0.65 and y - 1 >= 2 and m.L[2, y - 1, x] == 0:
                        P6A._stamp_into(m, W, H, rng.choice(('lm_steam0', 'lm_steam1')), x, y - 1, solid=False, top_rows=1)
                    else:
                        m.L[1, y, x] = rng.choice(w_rocks)
            elif road_mask[y, x] and not m.cliff[y, x] and m.ht[y, x] >= 1 and m.cls[y, x] not in ('w', 'b') and m.L[1, y, x] == 0:
                if not (0 <= x <= 64 and 14 <= y <= 19) and not (34 <= x <= 42 and 45 <= y <= 53):
                    if rng.random() < 0.14:
                        m.L[1, y, x] = rng.choice((P1('gr_clover0'), P1('gr_tuft0')))

    acc_mask = (m.ht >= 1) & (~road_mask) & (~pond_mask) & (~m.cliff) & (~m.taken)
    _scatter_canopy_accents(m, W, H, rng, acc_mask, ('nt_azalea0', 'nt_azalea1', 'nt_fern0', 'nt_shrub0', 'nt_olive', 'tr_oak'), count=85)

    # Guarantee Freight-Lift landing & warp tiles `(35..39, 48..51)` and PC door `(22, 15..16)` are spotless!
    for lx in range(35, 40):
        for ly in (48, 49, 50):
            m.L[0, ly, lx] = flg_t
            m.L[1, ly, lx] = 0
            m.taken[ly, lx] = False
    for lx in (21, 22, 23):
        m.L[0, 16, lx] = flg_t
        m.L[1, 16, lx] = 0
        m.taken[16, lx] = False

    Lr = RC.resolve(m.L, TID_CITY).astype(np.int32)
    P6A._fix_autotiles_single_layer(Lr)
    _seal_cutoff_rims(Lr, TID_CITY, start=(22, 16), rng=rng,
                      canopy_keys=('nt_olive', 'nt_lime', 'tr_oak'))

    avoid_pts = [(22, 15), (22, 16), (37, 48), (37, 50), (0, 17), (4, 18), (0, 26), (75, 29)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_CITY,
        building_rects=bldgs,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        bridge_rects=bridges,
        avoid_pts=avoid_pts,
        auto_detect=False,
        ao_tile=DK.SHAD_AO_SOFT,
        wall_ao_tile=DK.SHAD_AO_DEEP,
        bridge_shadows=True,
        prop_shadows=False,
    )
    print(f'  [690 depthkit] shadows={sh_stats["total"]} (cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 3. Events: Live T690_PC -> 691, Live Freight-Lift -> 680, Live Root-Arch -> 296, Kestrel Ch10 Beat, Trials Board & Bleeding Root Quest ---
    E = []
    # LIVE PC Door (`T690_PC` -> `691 Lanternroot Pokémon Center (10, 14, 'up')`, `HealingSpot [690, 22, 16]`!)
    E.append({'type': 'door', 'name': 'Lanternroot PC Door', 'at': [22, 15], 'link': 'T690_PC', 'arrive': [22, 16, 'down']})
    # LIVE South Freight-Lift Top Station -> `680 The Rootdeep (36, 20, 'down')`!
    P6A._warp_strip(E, 'Descend Freight-Lift to The Rootdeep', [(x, 50) for x in range(35, 40)], 680, 36, 20, 'down', se='Door enter')
    # LIVE West Upper Root-Arch -> `296 Verdance Rootward (40, 23, 'left')` (296 transfers to 690 `(4, 18, right)`)!
    P6A._warp_strip(E, 'West Root-Arch to Verdance Rootward', [(0, y) for y in range(15, 19)], 296, 40, 23, 'left', se='Door exit')
    # Guarded East Downs Trail -> future `681 Prism Falls`
    P6A._warp_strip(
        E, 'East Trail to Prism Falls', [(75, y) for y in range(27, 31)], 681, 2, 40, 'right', se='Door exit',
        blocked='Elowen Wayfarer: I always sleep at Lanternroot when rainbow mist rolls off Prism Falls. Lost a whole wool-cart in it once — Verdance isn\'t going anywhere.',
    )
    # Guarded West Crown Road Trail -> Elowen western ridge
    P6A._warp_strip(
        E, 'West Trail to Crown Road', [(0, y) for y in range(24, 28)], 594, 4, 40, 'left', se='Door exit',
        blocked='Road Warden: Briar-root heaved three flagstones clean out of the Crown Road ridge overnight. Give my saws an hour before you break an ankle.',
    )

    # CANON CH10 BEAT "THE ENVELOPE" (`story/28_SCRIPT_CH10.md` L178-188, `V131 == 1 -> 2`!)
    kestrel_rb = (
        f'if $game_variables[{V_CH10_STEP}] >= 2\n'
        '  pbMessage(_INTL("The stone station-bench sits empty in the cool downs breeze. A faint fleck of gold sealing-wax glints between the flagstones."))\n'
        'else\n'
        '  pbMessage(_INTL("(On the station bench sits Kestrel in his oversized black coat, turning a thick envelope with a gold sunburst wax seal over and over. He sees you and tucks it inside his coat.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: Don\'t. It\'s post. People get post."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: I said don\'t."))\n'
        '  pbMessage(_INTL("(Kestrel stands up sharply and walks away east along the windy edge of the downs, taking the long way round toward Zenith.)"))\n'
        f'  $game_variables[{V_CH10_STEP}] = 2\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Kestrel (The Envelope Ch10)', 'at': [43, 47],
        'pages': [
            {'graphic': {'sprite': 'KESTREL', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': kestrel_rb}]},
            {'cond': {'var': [V_CH10_STEP, 2]}, 'trigger': 'action', 'through': True,
             'commands': ['The station bench sits quiet in the wind off Elowen\'s downs.']},
        ],
    })

    # LIVE NADIR / BORDERLAND F TRIALS BOARD (`pf_trial_board(:NADIR)`)!
    board_rb = (
        'if defined?(pf_trial_board)\n'
        '  pf_trial_board(:NADIR)\n'
        'else\n'
        '  pbMessage(_INTL("LANTERNROOT WAYSTATION BOARD — Nadir / Elowen Borderland F Notices & Trials."))\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Lanternroot Trials Board', 'at': [28, 17],
              'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]})

    # CANON NPC: FUNGUS-GROWER (`story/28_SCRIPT_CH10.md` L194-195)!
    E.append(P6A._npc('Lanternroot Fungus-Grower', [17, 36], 'NPC 14', 'right', [
        'Fungus-Grower: We grow on the roots. The miners dig past the roots.',
        'Fungus-Grower: Every year we argue about it. Every year the roots win, because the roots don\'t come to the meeting.',
    ]))

    # CANON NPC & 2-STEP SIDEQUEST: MINER'S WIFE — "THE ROOT THAT BLEEDS" (`S813 -> S822`)!
    wife_rb = (
        f'if $game_switches[{S_BLEEDING_DONE_690}]\n'
        '  pbMessage(_INTL("Miner\'s Wife: Thank you for showing me that crimson resin, traveller. The elder growers have sealed the eastern grotto with lamp-moss poultices so the root heals."))\n'
        f'elsif $game_switches[{S_BLEEDING_ROOT_680}]\n'
        '  pbMessage(_INTL("Miner\'s Wife: You found the bleeding root down in the Rootdeep?! Let me see that crimson resin... Oh, mercy — that\'s a fresh Directorate survey axe-mark!"))\n'
        '  pbMessage(_INTL("Miner\'s Wife: Take this Big Root, Luminous Moss, and Full Heal for bringing word before they cut any deeper! The growers will tend the wound tonight."))\n'
        '  pbReceiveItem(:BIGROOT)\n'
        '  pbReceiveItem(:LUMINOUSMOSS)\n'
        '  pbReceiveItem(:FULLHEAL)\n'
        f'  $game_switches[{S_BLEEDING_DONE_690}] = true\n'
        'else\n'
        '  pbMessage(_INTL("Miner\'s Wife: There\'s a root in the low field down in the Rootdeep that bleeds when you cut it. Red. Real blood, near as anyone can tell."))\n'
        '  pbMessage(_INTL("Miner\'s Wife: Nobody\'s cut it in thirty years. Somebody cut it last week. If you find it down in the east grotto, bring me word!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': "Miner's Wife (Bleeding Root Quest)", 'at': [54, 37],
        'pages': [{'graphic': {'sprite': 'NPC 08', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': wife_rb}]}],
    })

    # Additional Town NPCs & Luminous Mushroom/Root Followers (`SHIINOTIC`, `MORELULL`, `BRELOOM`)!
    E.append(P6A._npc('Ore-Weighing Clerk', [58, 39], 'NPC 21', 'down', [
        'Weighing Clerk: Ore comes up from Nadir, lamp-moss and mushroom ale go down. Honest scales — nobody argues with the Freight-Lift!',
    ]))
    E.append(P6A._npc('Mushroom-Ale Brewer', [14, 17], 'NPC 20', 'down', [
        'Brewer: Drop into our Pokémon Center next door if the Rootdeep damp got into your boots — they brew hot lamp-moss tea on the hearth!',
    ]))
    E.append(P6A._follower('Farm Shiinotic', [16, 45], 'SHIINOTIC', 'down',
                           'Shiinotic sheds a warm, sleepy emerald glow over the tiered mushroom beds!'))
    E.append(P6A._follower('Lantern Morelull', [38, 17], 'MORELULL', 'down',
                           'A tiny Morelull bobs happily beneath the towering Great Lantern-Root Elder Tree!'))
    E.append(P6A._follower('Orchard Breloom', [61, 46], 'BRELOOM', 'left',
                           'Breloom hops briskly along the glowing farm terrace, guarding the ripe balm-mushrooms from stray Skwovet.'))

    # Collectibles & Signs
    E.append(P6A._item_ball([11, 42], 'TINYMUSHROOM', 'Item 690 TinyMushroom'))
    E.append(P6A._item_ball([64, 44], 'LUMINOUSMOSS', 'Item 690 LuminousMoss'))
    E.append(P6A._hidden_item([38, 37], 'BIGMUSHROOM', 'Hidden 690 BigMushroom'))
    E.append(P6A._sign('Lanternroot Welcome Sign', [32, 45],
                       'LANTERNROOT — Borderland F (Nadir / Elowen). ↓ Great Freight-Lift (to The Rootdeep) · ↑ Lanternroot Pokémon Center & Elder Tree · → Prism Falls.'))
    E.append(P6A._sign('West Ridge Sign', [7, 23],
                       '← Crown Road Ridge (Closed for root-pruning) · → Lanternroot Square.'))
    E.append(P6A._sign('East Prism Falls Sign', [68, 26],
                       '→ Prism Falls & Elowen Downs (Verdance) · ← Lanternroot Waystation.'))

    P6A._seal_cells(Lr, TID_CITY, [(28, 17), (32, 45), (7, 23), (68, 26), (26, 16)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CITY, E, start=(37, 48), label='690 Lanternroot',
        check_rubric=True, outdoor=True,
        must_be_clear=[(22, 16), (37, 48), (37, 50), (0, 17), (4, 18), (0, 26), (75, 29), (28, 18)],
    )

    spec = {
        'id': 690,
        'name': 'Lanternroot',
        'parent': 680,
        'bgm': 'Lerucean Town',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'field': 'CAVE',
        'tone': [8, 8, -8, 4],
        'fog': {'name': 'prismfall_spores', 'opacity': 24, 'blend': 1, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'Bicycle': True,
            'HealingSpot': LANTERNROOT_HEAL_SPOT,
            'MapPosition': LANTERNROOT_POS,
            'BattleBack': 'forest',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(690, Lr, spec, '690_lanternroot.yaml',
                    '# GENERATED by mapgen/layouts/batch6g_rootdeep_lanternroot.py (Batch 6G): 690 Lanternroot (76x58, TS 55, live T690_PC -> 691 & Freight-Lift <-> 680).\n')
    return Lr


# =================================================================================================
# 3. MAP 691 — LANTERNROOT POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Glowing-Root Timber & Stone!)
# =================================================================================================
def build_691():
    """Bespoke 21x16 Town Regional Pokémon Center via `pckit.py`:
    Glowing-Root Elowen-Timber & Nadir-Stone Borderland Sanctuary:
      - 3-tile vaulted Sheridan cedar & Nadir stone pilaster back wall, stained glass lancet windows,
        golden tapestries & gold wall clock!
      - Value-separated warm oak parquet West Botanical Hearth Wing + dark Nadir slate East Mineral Assay
        Wing (`STEEL_SLATE_FLOOR`) + luminous travertine diamond Healing Dais & vestibule!
      - Lush botanical `EMERALD_MOSS_RUG` glowing-root sanctuary rugs + warm `BROWN_WOVEN_RUG` central runner!
      - 7-wide unobstructed honey-oak `wood` Healing Sanctuary (`counter_xs: 7..13, counter_y: 5`),
        West Lamp-Moss & Mushroom-Tea Hearth Lounge (free heal!), East Rootdeep Mineral Assay & Glowing
        Spring Basin (`FOUNTAIN_3X3`), automatic TS 34 cast shadows, **0px black void**!"""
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
    cfg['tone'] = [8, 8, -8, 0]

    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Elowen Warm Oak Parquet West Wing + Nadir Dark Slate East Ore-Assay Wing + Travertine Dais!
    PCK._put_oak_floor(L, 1, fy0, 19, fy1, mask=floor)
    PCK._put_9slice(L, PCK.STEEL_SLATE_FLOOR, 14, 6, 19, 12, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.STONE_DIAMOND_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Lush Glowing-Root Botanical Emerald-Moss Wing Rugs + Warm Woven Central Runner!
    PCK._put_rug(L, PCK.BROWN_WOVEN_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.EMERALD_MOSS_RUG, 14, 10, 19, 12, z=1, mask=floor)

    # 3-Tile Vaulted Cedar & Nadir Stone Pilaster Back Wall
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

    # West Wing: Glowing-Root Botanical & Mushroom-Ale Hearth Lounge
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_grid_force(L, PCK.FLOWER_CART, 4, 4, z_rows=(2, 1))
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.EMERALD_MOSS_RUG[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.WOOD_BENCH, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.EMERALD_MOSS_RUG[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Nadir Mineral Assay Bay & Indoor Glowing Root-Spring Basin (`FOUNTAIN_3X3`)!
    PCK._put_grid_force(L, PCK.ORE_SAPPHIRE, 16, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.ORE_GOLD, 18, 4, z_rows=(2, 1))
    PCK._put_grid_force(L, PCK.FOUNTAIN_3X3, 16, 7, z_rows=(2, 1, 1))
    PCK._put_grid_force(L, PCK.MINING_WORKBENCH, 16, 10, z_rows=(2, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    screen_rb = (
        'pbMessage(_INTL("LANTERNROOT LIFT & ROOTDEEP MONITOR — Borderland F Telemetry:"))\n'
        'pbMessage(_INTL("\'...Rootdeep Freight-Lift cage running free northbound; lamp-moss harvest 92%; underground river clarity high near the western root-ledge.\'"))\n'
    )
    board_rb = (
        'pbMessage(_INTL("LANTERNROOT WAYSTATION BOARD — Nadir / Elowen Borderland F:"))\n'
        'pbMessage(_INTL("1. THE ROOT THAT BLEEDS: Speak with the Miner\'s Wife by the market farms about the cut root down in the Rootdeep."))\n'
        'pbMessage(_INTL("2. UNDERGROUND RIVER: Experienced trainers with Surf report a glowing emerald crystal tucked on a root-wrapped river ledge."))\n'
        'pbMessage(_INTL("3. FREE HEARTH REST: Warm lamp-moss & mushroom tea simmering at the West Timber Hearth!"))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Warm lamp-moss tea and toasted mushroom-bread perfume the cedar hearth. Rest on the bench?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon feel bright, warm, and rested after climbing out of the Rootdeep!"))\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T690_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T690_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T690_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Lanternroot Lift Monitor', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Lanternroot Waystation Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Lamp-Moss Hearth Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Lamp-Moss Hearth Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Rootdeep Botanist', anc['npc_spots'][0], 'NPC 14', 'right', [
            'Botanist: Our center\'s west side is Elowen cedar and lamp-moss, and the east side is Nadir slate from Ironreach. Both halves keep each other dry!',
        ]),
        P6A._npc('Nadir Ore-Assayer', anc['npc_spots'][1], 'NPC 21', 'left', [
            'Ore-Assayer: Came up on the morning freight-lift with four tons of Grudgestone ore — first thing I did was grab a mug of warm root-tea!',
        ]),
        P6A._npc('Elowen Pilgrim', anc['npc_spots'][2], 'NPC 08', 'up', [
            'Pilgrim: My knees still ache from walking east across the downs to Prism Falls. Worth it, though — stood right under the rainbow and watched it cast a solid shadow on my boots.',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    PG.guard(L, TID_INT, [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events], 'Map 691 Lanternroot PC')
    P6A._verify_sprites_exist(events, '691 Lanternroot Pokémon Center')
    P6A._check_ruby_syntax(events, '691 Lanternroot Pokémon Center')

    spec = {
        'id': 691,
        'name': 'Lanternroot Pokémon Center',
        'parent': 690,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {'ShowArea': False, 'HealingSpot': LANTERNROOT_HEAL_SPOT, 'MapPosition': LANTERNROOT_POS},
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'rimeholt',
        '_layout': 'lanternroot_glowing_root',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells, label='Map 691 Lanternroot Pokémon Center (21x16)')
    print(f'  [691 Lanternroot PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '691.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '691_lanternroot_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6g_rootdeep_lanternroot.py (Batch 6G): 691 Lanternroot Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/691.npy')
    return L


# =================================================================================================
# PROOF SHEET 241 RENDERER (<= 1280px wide, 4x3 Full-Map Overviews + 14 Live 1:1 512x384 Viewports!)
# =================================================================================================
def render_proof_241():
    """Compose Proof Sheet 241 (width=1280px): 4x3 full-map overview + 14 live 1:1 512x384 viewports!"""
    mids = [648, 658, 662, 663, 672, 680, 684, 685, 688, 690, 691, 692]
    titles = {
        648: '648 The Weeping Fen',
        658: '658 Lantern Isle',
        662: '662 Cinderglass Barrens',
        663: '663 Petrified Ashwood',
        672: '672 The Long Drop',
        680: '680 The Rootdeep',
        684: '684 Grudgestone Quarry',
        685: '685 Grudgestone B1F',
        688: '688 Echo Coliseum',
        690: '690 Lanternroot',
        691: '691 Lanternroot PC',
        692: '692 The Tailings',
    }
    rendered = {mid: P6FC._render_live_map(mid) for mid in mids}

    viewports = [
        (648, 37, 33, '648 The Weeping Fen - Drowned Chapel & Brother Wick (37, 33)'),
        (658, 49, 20, '658 Lantern Isle - 16-Tile Unlit Lighthouse & Cottage (49, 20)'),
        (658, 20, 44, '658 Lantern Isle - Sheltered Cove & Friendly Lapras (20, 44)'),
        (662, 65, 44, '662 Cinderglass Barrens - War Road, Towers & Magma (65, 44)'),
        (663, 58, 25, '663 Petrified Ashwood - Living-Heart Tree & Sudowoodo (58, 25)'),
        (672, 32, 18, '672 The Long Drop - Winding-Tower & Ch9 Checkpoint (32, 18)'),
        (680, 36, 21, '680 The Rootdeep - Great Freight-Lift & Root-Cathedral (36, 21)'),
        (680, 15, 57, '680 The Rootdeep - Root-Wrapped GRASSIUMZ Surf Island (15, 57)'),
        (684, 27, 27, '684 Grudgestone 1F - BFS Counterweight & Derrick Hub (27, 27)'),
        (685, 27, 18, '685 Grudgestone B1F - Symmetrical Sableye & TM60 Vault (27, 18)'),
        (688, 37, 34, '688 Echo Coliseum - Concentric Bleed Pit, Echo & Timburr (37, 34)'),
        (690, 34, 15, '690 Lanternroot - PC Terrace, Elder Tree & Guildhall (34, 15)'),
        (691, 10, 10, '691 Lanternroot PC - Exact 512x384 Arrival (10, 10, 0px Void)'),
        (692, 53, 32, '692 The Tailings - Sledging Boy, Ramp & Slag Cones (53, 32)'),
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
              'POKEMON PRISMFALL - ACT III BATCH 6G: ASHKAAR/NADIR BORDERLANDS, QUARRY & LANTERNROOT (411 -> 423 CERTIFIED)',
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

    os.makedirs(os.path.dirname(PROOF_241_PATH), exist_ok=True)
    canvas.save(PROOF_241_PATH, optimize=True)
    print(f'  -> Saved Proof 241 ({CW}x{CH}px) to {PROOF_241_PATH}')
    return PROOF_241_PATH


def build_all():
    print('=== Building Batch 6G Part C: Rootdeep, Lanternroot & Lanternroot PC (680, 690, 691) ===')
    out = {}
    out[680] = build_680()
    out[690] = build_690()
    out[691] = build_691()
    print('=== Part C COMPLETE (3/3 Rootdeep & Lanternroot maps built & verified!) ===')
    return out


if __name__ == '__main__':
    if '--proof' in sys.argv:
        render_proof_241()
    else:
        build_all()
