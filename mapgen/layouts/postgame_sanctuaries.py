#!/usr/bin/env python3
"""mapgen/layouts/postgame_sanctuaries.py — Act 6 Batch 6A (Part B): Postgame Mythic Sanctuaries
(4 Maps: 900, 901, 905, 910).

Companion module `mapgen/layouts/ruin_route.py` builds the 4 Ruin Route maps (960, 961, 962, 963).

Native Prismfall v2 Grand Map Architecture Standard:
  - 900 Hallow Strait (60x60, TS 55 PF Rejuv City, :WATER_SURFACE, biome: city, rubric: true, DiveMap: 901)
      * Dramatic windswept deep-ocean archipelago strait with 5-row coastal sea cliffs (`rw5_pg` & `lmw5_pg`),
        ZERO automated outdoor cast-shadow strips, SW Harbor Pier Islet (Captain Edda ferry -> 100 / 480 / 905,
        coastal medic lantern, weathered wharf & moored boats), Central-North 2-tier Mythic Oceanic Shrine Islet
        (Warden Marisol + `Followers/LATIAS` wired to `pf_registry_roamer(:LATIAS)`), East Tide-Watch Crag with
        `pf_seaarch` & `pf_seastack` formations, weathered timber archipelago causeways, and 3 deep-blue Dive
        trenches (`RJ Sea deep`, tag=5) 100% 1-to-1 coordinate-synced with 901 Hallow Strait Seabed!
  - 901 Hallow Strait Seabed (50x50, TS 57 PF Rejuv Cave, :UNDERWATER, biome: interior, Underwater: true)
      * Atmospheric sunken abyssal cathedral & coral-kelp sea floor beneath Hallow Strait:
        abyssal trench cliffs (`cvT`/`cvS`), deep-ocean blue-teal tone `[-40, -10, 32, 14]`, swaying kelp wild
        encounter beds (`SH_TALL` tag=2 triggering [901] Huntail/Gorebyss/Relicanth/Dhelmise/Cursola/Kingdra!),
        bioluminescent sea-crystal grottos (`cv_xsea2`, `cv_xblue2`, `cv_xrose2`), sunken Accord marble cathedral
        nave (`nr_col`, `nr_colfall`, `nr_ruin`, `lm_sun`, `lm_statue`), 100% 1-to-1 Dive-surface return clearings
        matching 900 + explicit Surface Light-Shaft portal, `Followers/MANAPHY` (`pf_registry_roamer(:MANAPHY)`),
        and `Followers/LATIOS` (`pf_registry_roamer(:LATIOS)`), clean interior wall-base AO!
  - 905 Shardfall Isles (50x50, TS 55 PF Rejuv City, :BEACH, biome: city, rubric: true)
      * Multi-tier crystalline starfall archipelago with 5-row cliffs (`lmw5_pg` & `rw5_pg`), ZERO automated
        outdoor cast-shadow strips, twin weathered timber bridges spanning azure ocean straits, Central Star-Crater
        Sanctuary Plaza (`lm_sun` + `lm_core` + `gd_spire`/`gd_shard` outcrops + wild Paradox tall grass triggering
        [905] Paradox encounters!), Professor Larch (`PG_PARADOX`) + Roaring Moon & Iron Valiant crater echoes,
        all 4 Compass Tapu Guardian Monoliths (`PG_TAPUS`: Tapu Koko N, Tapu Lele W, Tapu Bulu E, Tapu Fini SE ->
        `S281`!), SW Ferry Pier (Captain Edda -> 900 / 100 / 480) + Explorer Rest Camp, optional Melia Lv 100 duel!
  - 910 Antumbra - Distortion Core (44x44, TS 60 PF Rejuv Lumen, :INVERSE, biome: city, rubric: true)
      * Surreal inverted-gravity obsidian & twilight-prism nexus with 5-row fractured cliffs (`cvZ5_pg` & `lmw5_pg`),
        ZERO automated outdoor cast-shadow strips, cracked-glass mirror-fog void (`lm_deep`/`lm_void`/`lm_nadir` +
        `lm_veil`), floating mirrored stone causeways connecting South Vigil's Grave Glass Portal (Archseer Dask
        verbatim P5 briefing + `[ARCHSEER_DASK, "Imre", 92]` Inverse challenge), West Mirror Island (Reflection
        rematch), East Mirror Island (`[FESTIVAL_NOVA, "Nova", 1]` Lv 90 Inverse duel), and North Distortion Core
        Altar (`lm_sun` + `lm_core` + 4 `lm_pylon` spires) hosting **Giratina Origin Forme** (`Followers/GIRATINA_1`
        -> `Prismfall::EventMons.battle(:PG_GIRATINA)`, `:catch => :last_bar`, `S288`, `GRISEOUSCORE`!)

Run:
    /usr/bin/python3 -I mapgen/layouts/postgame_sanctuaries.py
"""
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import deque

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
from cavekit import Cave, FLOOR, TER, PIT
from manor import Manor
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
from terrain import NB2AUTO

import ruin_route as RR

RAW_DIR = RR.RAW_DIR
SPEC_DIR = RR.SPEC_DIR

TID_CITY = 55
TID_CAVE = 57
TID_LUMEN = 60

# Local Act 6 Postgame Sanctuary switches (reserved 670..679 — 100% free repo-wide!)
S_PARADOX_ECHO_DONE = 670   # 905 Shardfall Star-Crater Paradox anomaly settled
S_TAPU_KOKO_DONE = 671      # 905 North Monolith settled
S_TAPU_LELE_DONE = 672      # 905 West Monolith settled
S_TAPU_BULU_DONE = 673      # 905 East Monolith settled
S_TAPU_FINI_DONE = 674      # 905 SE Monolith settled
S_GIRATINA_CORE_DONE = 675  # 910 Giratina Origin Distortion Core settled
S_DASK_CORE_BEATEN = 676    # 910 Archseer Dask Inverse duel cleared
S_NOVA_CORE_BEATEN = 677    # 910 Nova Inverse duel cleared
S_MELIA_ISLES_BEATEN = 678  # 905 Melia postgame duel cleared

# Shared 1-to-1 Dive Trench rectangles (ALL strictly inside 901's 50x50 walkable seabed!)
# Format: (x0, y0, x1, y1) inclusive
DIVE_ZONES = [
    (12, 26, 17, 31),   # West Abyssal Trench -> 901 West Kelp Canyon
    (26, 29, 32, 34),   # Central Cathedral Trench -> 901 Sunken Accord Nave Entrance
    (38, 25, 43, 30),   # East Coral Trench -> 901 East Coral Cloister
]

# Register 5-row coastal, imperial marble & dark obsidian cliff kits (cliff geometry ONLY — ZERO outdoor shadows!)
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_pg')
_rw5 = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_pg')
_rw5['vines'] = None
DK.extend_cliff_rows('cvZ', total_rows=5, register_as='cvZ5_pg')


# =================================================================================================
# Shared Postgame Helpers
# =================================================================================================
def _stamp_into(m, W, H, name, x, y, solid=True, top_rows=None, copy_l0=False):
    st = STAMPS[name]
    ly = st['layers']
    sh, sw = len(ly[0]), len(ly[0][0])
    zs = (0, 1, 2) if copy_l0 else (1, 2)
    for dy in range(sh):
        for dx in range(sw):
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            for sz in zs:
                t = int(ly[sz][dy][dx])
                if t:
                    tz = sz
                    if top_rows is not None and sz == 1 and dy < top_rows:
                        tz = 2
                    m.L[tz, yy, xx] = t
            if copy_l0:
                m.L[1, yy, xx] = 0
            if solid and (ly[1][dy][dx] or ly[2][dy][dx]):
                m.taken[yy, xx] = True


def _paint_water_mask(m, mask, auto_name='Ocean', cls_char='w'):
    w0 = K.V(auto_name, 'rejuvenation')
    mk = mask.astype(bool)
    for y, x in np.argwhere(mk):
        sh = NB2AUTO[CK.nbits(mk, x, y)]
        m.L[0, y, x] = w0 + sh
        m.L[1, y, x] = 0
        m.L[2, y, x] = 0
        m.cls[y, x] = cls_char


def _paint_bridge_h(m, x0, x1, y0, y1, style='fw'):
    """Paint a walkable weathered timber bridge spanning horizontally across water (y0..y1)."""
    if style == 'gw':
        tn, tm, ts_ = P1('gw_bridge_n'), P1('gw_bridge_m'), P1('gw_bridge_s')
    else:
        tn, tm, ts_ = P1('fw_bridge_n0'), P1('fw_bridge_m0'), P1('fw_bridge_s0')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            t = tn if y == y0 else (ts_ if y == y1 else tm)
            m.L[0, y, x] = t
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'


def _paint_bridge_v(m, x0, x1, y0, y1):
    """Paint a walkable vertical weathered timber boardwalk/causeway over water."""
    tm = P1('fw_bridge_m0')
    tm1 = P1('fw_bridge_m1')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            m.L[0, y, x] = tm if (x + y) % 2 == 0 else tm1
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.cls[y, x] = 'b'


def _roamer_legend_script(species, display_name, intro, caught_msg, post_msg, fallback_lv=86, field='WATER_SURFACE'):
    """Wire directly to live `pf_registry_roamer(:SPECIES)` (134_EventMons_Postgame.rb) with clean
    postgame boss fallback if the player hasn't accepted T1-8 Roamers yet."""
    return (
        f'st = (Prismfall::EventMons.status(:PG_ROAM_{species}) rescue nil)\n'
        'if [:caught, :joined].include?(st)\n'
        f'  pbMessage(_INTL("{post_msg}"))\n'
        'elsif !$game_switches[160]\n'
        f'  pbMessage(_INTL("{intro}"))\n'
        '  pbMessage(_INTL("The ancient guardian watches quietly from beyond the mist — it only answers Champions whose Registry is open."))\n'
        'else\n'
        f'  pbMessage(_INTL("{intro}"))\n'
        f'  if pbConfirmMessage(_INTL("Challenge {display_name}?"))\n'
        f'    res = (defined?(pf_registry_roamer) ? pf_registry_roamer(:{species}) : nil)\n'
        '    if res.nil?\n'
        f'      if defined?(Prismfall::EventMons) && Prismfall::EventMons.exists?(:PG_ROAM_{species})\n'
        f'        res = Prismfall::EventMons.battle(:PG_ROAM_{species})\n'
        '      else\n'
        f'        setBattleRule("field", :{field})\n'
        '        setBattleRule("canLose")\n'
        f'        WildBattle.start(:{species}, {fallback_lv})\n'
        '        res = ($game_variables[1] == 4) ? :caught : (($game_variables[1] == 1) ? :won : :lost)\n'
        '      end\n'
        '    end\n'
        '    if [:caught, :joined].include?(res)\n'
        f'      pbMessage(_INTL("{caught_msg}"))\n'
        '    elsif res == :won\n'
        f'      pbMessage(_INTL("{display_name} yields gracefully and glides back into the currents — you may challenge it again to earn its trust."))\n'
        '    end\n'
        '  end\n'
        'end'
    )


def _medic_script(name, greeting):
    return (
        f'pbMessage(_INTL("{name}: {greeting}"))\n'
        'if pbConfirmMessage(_INTL("Rest here and restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        f'  pbMessage(_INTL("{name}: All patched up and salt-dried. Fair winds out there, Champion!"))\n'
        'end'
    )


# =================================================================================================
# 5. MAP 900 — HALLOW STRAIT (60x60, TS 55 PF Rejuv City, :WATER_SURFACE, DiveMap: 901)
# =================================================================================================
def build_900():
    import math
    W, H = 60, 60
    kdict = {1: 'rw5_pg', 2: 'lmw5_pg', 3: 'lmw5_pg', 'default': 'rw5_pg'}
    m = K.RMap(W, H, TID_CITY, seed=90019, water='Ocean', kit=kdict)
    m.cls[:] = 'w'
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        's': ('Sand shore_2', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-tier Coastal Archipelago Heights (rounded stepped headlands, 5-row sea cliffs, ZERO outdoor shadows!):
    # ht=0: Open ocean strait & 3 full-size Dive Trenches
    # ht=1: SW Harbor Pier Islet, Central Shrine Tidal Cove, East Tide-Watch Crag lower beach
    # ht=2: Central-North Mythic Oceanic Shrine Terrace & East Crag Summit
    m.ht[:] = 0
    # 1. SW Harbor Pier Islet (rounded organic stepped headland)
    m.ht[40:53, 6:20] = 1
    m.ht[42:51, 3:22] = np.maximum(m.ht[42:51, 3:22], 1)
    m.ht[51:55, 8:18] = np.maximum(m.ht[51:55, 8:18], 1)
    # 2. Central-North Mythic Oceanic Shrine Islet (cove leaves ALL 3 DIVE_ZONES 100% clear of cliffs!)
    m.ht[17:24, 21:38] = 1
    m.ht[6:18, 21:39] = 2
    m.ht[8:16, 18:42] = np.maximum(m.ht[8:16, 18:42], 2)
    # 3. East Tide-Watch Crag (stepped coastal beach & rocky overlook)
    m.ht[29:43, 47:57] = 1
    m.ht[32:41, 45:58] = np.maximum(m.ht[32:41, 45:58], 1)
    m.ht[15:30, 48:56] = 2
    m.ht[17:28, 46:58] = np.maximum(m.ht[17:28, 46:58], 2)

    # Wide stone stairs ascending 5-row coastal cliffs on Shrine Islet & East Crag!
    m.stairs(27, 17, w=5, n=5, c='f')
    m.stairs(50, 29, w=4, n=5, c='f')
    m.plan_cliffs(rows=5)

    # Mark island interiors as land before paint
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 's' if m.ht[y, x] == 1 else 'f'

    m.paint()

    # Clear L1/L2 gravel/flag cover on all non-cliff, non-stair land cells so marble, inlays, sand & lm_sun shine!
    def _is_stair_900(x, y):
        return (27 <= x <= 32 and 17 <= y <= 21) or (50 <= x <= 53 and 29 <= y <= 33)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not _is_stair_900(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Paint ocean & 3 exact DeepWater Dive Trenches (DIVE_ZONES, strictly inside 50x50!)
    ocean_mask = (m.ht == 0) & ~m.cliff
    _paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')
    deep_mask = np.zeros((H, W), dtype=bool)
    for x0, y0, x1, y1 in DIVE_ZONES:
        deep_mask[y0:y1 + 1, x0:x1 + 1] = True
    deep_mask &= ocean_mask
    _paint_water_mask(m, deep_mask, auto_name='Sea deep', cls_char='W')

    # Value-separated coastal groundings (ZERO automated outdoor cast-shadow strips!):
    # - Tier 1 beaches & harbor yards: warm golden sand ('Sand shore_2') & weathered cobbles ('lm_pave')
    # - Tier 2 upper shrine: luminous salt-bleached imperial marble ('lm_plaza0/1') & gold inlays
    # - Tier 2 east crag: storm-washed slate flags ('lm_low'/'lm_pave')
    sand_v = K.V('Sand shore_2', 'rejuvenation')
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    low_t = [P1('lm_low%d' % i) for i in range(4)]
    rng = random.Random(90077)

    sand_mask = (m.ht == 1) & ~m.cliff
    for y, x in np.argwhere(sand_mask):
        if _is_stair_900(x, y):
            continue
        sh = NB2AUTO[CK.nbits(sand_mask, x, y)]
        m.L[0, y, x] = sand_v + sh
    # Harbor cobble yard inside SW islet (x=7..18, y=42..50)
    for y in range(42, 51):
        for x in range(7, 19):
            if not m.cliff[y, x] and m.ht[y, x] == 1:
                m.L[0, y, x] = rng.choice(pave_t)
    # Tier 2 Central Oceanic Shrine: radiant white-gold marble
    for y in range(6, 17):
        for x in range(18, 42):
            if not m.cliff[y, x] and not _is_stair_900(x, y) and m.ht[y, x] == 2:
                m.L[0, y, x] = plaza_t[(x + y) % 2]
    # Tier 2 East Tide-Watch Crag: cohesive storm-washed ashlar flags (no checkerboard!)
    for y in range(15, 30):
        for x in range(46, 58):
            if not m.cliff[y, x] and not _is_stair_900(x, y) and m.ht[y, x] == 2:
                m.L[0, y, x] = rng.choice(pave_t)

    # Weathered Timber Archipelago Bridges & Harbor Ferry Wharf (ensuring BOTH expansive Surf/Dive
    # AND seamless foot exploration across every island with 0 stranded tiles!):
    # 1. SW Harbor Ferry Wharf jutting east into the strait (x=20..26, y=45..48)
    _paint_bridge_h(m, 20, 26, 45, 48, style='fw')
    # 2. West Tidal Archipelago Boardwalk linking SW Harbor (x=8..10, y=40) -> Central Shrine West Cove (x=21, y=21..23)
    _paint_bridge_v(m, 8, 10, 21, 41)
    _paint_bridge_h(m, 10, 21, 21, 23, style='fw')
    # 3. East Arching Timber Bridge linking Central Shrine Cove (x=37..46, y=21..23) -> East Crag Beach (y=34)
    _paint_bridge_h(m, 37, 46, 21, 23, style='fw')
    _paint_bridge_v(m, 44, 46, 23, 34)
    # 4. Short Dive-Observation Pier reaching south from Central Cove toward Central Dive Trench (x=28..30, y=23..28)
    _paint_bridge_v(m, 28, 30, 23, 28)

    # Golden Inlay & Radiant Sunburst Mosaic on Tier 2 Oceanic Shrine Terrace
    for y in range(8, 15):
        for x in range(23, 37):
            if m.cliff[y, x]:
                continue
            on_t, on_b = (y == 8), (y == 14)
            on_l, on_r = (x == 23), (x == 36)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)
    _stamp_into(m, W, H, 'lm_sun', 27, 9, solid=False, copy_l0=True)

    # ---- Landmarks, Lush Coastal Flora & Harbor Dressing ----
    # SW Harbor Pier Islet: Boathouse, Beacon, Anchor, Crates, Moored Boats, Palms & Coastal Pines
    _stamp_into(m, W, H, 'hb_shed', 7, 41, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'pf_beacon', 18, 41, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_anchor', 14, 48, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'hb_crates4', 12, 43, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_barrels', 6, 48, solid=True)
    _stamp_into(m, W, H, 'hb_bollard0', 25, 45, solid=True)
    _stamp_into(m, W, H, 'hb_bollard1', 25, 48, solid=True)
    _stamp_into(m, W, H, 'hb_boat1', 26, 43, solid=True)
    _stamp_into(m, W, H, 'hb_boat2', 26, 49, solid=True)
    _stamp_into(m, W, H, 'fw_brazier', 15, 43, solid=True, top_rows=1)   # Coastal Medic Lamp
    # SW Island Coastal Flora
    _stamp_into(m, W, H, 'mn_palm_big', 4, 43, solid=True)
    _stamp_into(m, W, H, 'nt_pine_a', 4, 47, solid=True)
    _stamp_into(m, W, H, 'nt_pine_b', 11, 51, solid=True)
    _stamp_into(m, W, H, 'mn_palm_big', 18, 48, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 15, 51, solid=True)

    # Central-North Mythic Oceanic Shrine Terrace: Sea-Arch backdrop, Accord Ruin Pillars, Sea-Crystals & Blue Pines!
    _stamp_into(m, W, H, 'pf_shrine', 29, 7, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 22, 7, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 35, 7, solid=True, top_rows=1)
    for cx, cy in ((24, 9), (35, 9), (24, 13), (35, 13)):
        _stamp_into(m, W, H, 'nr_col', cx, cy, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xsea2', 21, 11, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xsea2', 38, 11, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xblue2', 22, 13, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xblue2', 37, 13, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nt_pine_blue', 19, 8, solid=True)
    _stamp_into(m, W, H, 'nt_pine_blue', 39, 8, solid=True)
    _stamp_into(m, W, H, 'nt_pine_a', 19, 12, solid=True)
    _stamp_into(m, W, H, 'nt_pine_b', 39, 12, solid=True)
    _stamp_into(m, W, H, 'pf_seaarch', 27, 0, solid=True, top_rows=2)    # Dramatic northern sea-arch framing the shrine!

    # East Tide-Watch Crag: Ruined Watchtower, Beacon, Anchor, Sea-Crystals & Wind-Swept Pines/Palms
    _stamp_into(m, W, H, 'wr_tower_wreck', 50, 17, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_beacon', 54, 22, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_anchor', 49, 36, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'hb_crates4', 53, 39, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xsea2', 49, 23, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nt_pine_a', 47, 18, solid=True)
    _stamp_into(m, W, H, 'nt_pine_b', 55, 18, solid=True)
    _stamp_into(m, W, H, 'mn_palm_big', 55, 33, solid=True)
    _stamp_into(m, W, H, 'mn_palm_big', 47, 38, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 54, 36, solid=True)

    # Open Ocean Dramatic Sea-Stacks, Sea-Arches & Channel Buoys (NEVER inside DIVE_ZONES!)
    def _in_dive(x, y, pad=1):
        return any(x0 - pad <= x <= x1 + pad and y0 - pad <= y <= y1 + pad for x0, y0, x1, y1 in DIVE_ZONES)

    stack_pts = []
    for nm, sx, sy in (
        ('pf_seaarch', 4, 5), ('pf_seaarch', 45, 4), ('pf_seaarch', 32, 48),
        ('pf_seastack', 12, 7), ('pf_seastack2', 4, 15), ('pf_seastack', 53, 5),
        ('pf_seastack2', 52, 48), ('pf_seastack', 34, 41), ('pf_seastack2', 24, 53),
        ('pf_seastack', 2, 30), ('pf_seastack2', 14, 34), ('pf_seastack', 41, 46),
        ('pf_seastack2', 4, 55), ('pf_seastack', 46, 53), ('pf_seastack2', 13, 14),
    ):
        if not _in_dive(sx, sy, pad=2):
            _stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2)
            stack_pts.append((sx + 2, sy + 2))

    for bx, by in ((25, 29), (33, 29), (11, 26), (18, 31), (37, 25), (43, 31), (22, 38), (38, 38)):
        if m.ht[by, bx] == 0 and m.cls[by, bx] == 'w' and not m.taken[by, bx]:
            _stamp_into(m, W, H, 'hb_buoy' if (bx + by) % 2 == 0 else 'hb_buoy2', bx, by, solid=True)

    # Smooth Organic Wind-Wave Shimmer (`hb_glint0..3` pri=2!) across open water,
    # with `cs_kelp0/1` clustered ONLY along coastlines & sea-stacks (ZERO mid-ocean polka dots!)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    kelp_p2 = [P1('cs_kelp0'), P1('cs_kelp1')]
    wrack_t = [P1('cs_wrack%d' % i) for i in range(4)]
    near_coast = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 or m.cliff[y, x]:
                y0_, y1_ = max(0, y - 2), min(H, y + 3)
                x0_, x1_ = max(0, x - 2), min(W, x + 3)
                near_coast[y0_:y1_, x0_:x1_] = True
    for sx, sy in stack_pts:
        y0_, y1_ = max(0, sy - 3), min(H, sy + 4)
        x0_, x1_ = max(0, sx - 3), min(W, sx + 4)
        near_coast[y0_:y1_, x0_:x1_] = True

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or _is_stair_900(x, y):
                continue
            if m.cls[y, x] in ('w', 'W'):
                # Smooth flowing wind-wave shimmer ribbons on L1 (and crest highlights on L2) — 0 passability change!
                wave = math.sin(x * 0.42 + y * 0.18) + 0.55 * math.cos(y * 0.75 - x * 0.14)
                if int(m.L[1, y, x]) == 0 and wave > -0.42:
                    m.L[1, y, x] = glints[(x + y * 2) % 4]
                if int(m.L[2, y, x]) == 0:
                    if near_coast[y, x] and (x * 5 + y * 11) % 3 == 0:
                        m.L[2, y, x] = kelp_p2[(x + y) % 2]
                    elif wave > 0.48:
                        m.L[2, y, x] = glints[(x * 3 + y + 1) % 4]
            elif m.cls[y, x] == 's' and m.ht[y, x] == 1:
                if int(m.L[1, y, x]) == 0 and (x * 11 + y * 7) % 8 == 0:
                    m.L[1, y, x] = wrack_t[(x + y) % 4]
            elif m.ht[y, x] >= 2 and not (26 <= x <= 32 and 8 <= y <= 14):
                if int(m.L[1, y, x]) == 0 and (x * 5 + y * 13) % 13 == 0:
                    m.L[1, y, x] = P1('gd_sheen%d' % ((x + y) % 2))

    # Crisp unobstructed Dive-Trench water glints (clean deep indigo with subtle surface ripples!)
    for x0, y0, x1, y1 in DIVE_ZONES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if m.cls[y, x] == 'W':
                    m.L[1, y, x] = glints[(x + y) % 4]
                    m.L[2, y, x] = 0

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    # ---- Events ----
    E = []

    # 1. Captain Edda — Hallow Strait Ferry Pier (returns to 100 Ferrow, 480 Crownhaven, or 905 Shardfall Isles!)
    edda_900_rb = (
        'pbMessage(_INTL("\\\\pf[EDDA,happy]Captain Edda: Salt spray and clear charts, sprog! The Hallow Strait runs deep today. Where shall we steer?"))\n'
        'ch = pbMessage(_INTL("Choose your ferry destination:"), [\n'
        '  _INTL("Shardfall Isles (East)"),\n'
        '  _INTL("Ferrow\'s Landing Pier"),\n'
        '  _INTL("Lower Crownhaven"),\n'
        '  _INTL("Stay at Hallow Strait")\n'
        '], 4)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 905\n'
        '    $game_temp.player_new_x = 10\n'
        '    $game_temp.player_new_y = 40\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 100\n'
        '    $game_temp.player_new_x = 34\n'
        '    $game_temp.player_new_y = 52\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 2\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 480\n'
        '    $game_temp.player_new_x = 48\n'
        '    $game_temp.player_new_y = 60\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Captain Edda', 'at': [23, 46],
        'pages': [{'graphic': {'sprite': 'EDDA', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': edda_900_rb}]}],
    })
    # Also place an invisible walk-on warp at the end of the pier (so build.py walk_check finds a warp start cleanly!)
    E.append({
        'type': 'warp', 'name': 'Ferry Gangplank to Shardfall', 'at': [25, 46],
        'to': {'map': 905, 'x': 10, 'y': 40, 'dir': 'up'}, 'se': 'Door enter',
    })

    # 2. Dive Master Guide at the Central Trench Pier (hints Dive + offers guided bathysphere descent to 901!)
    dive_guide_rb = (
        'pbMessage(_INTL("Bathysphere Diver: Look down into that indigo trench — three sunken drop-offs lead straight to the Hallow Strait Seabed."))\n'
        'pbMessage(_INTL("Bathysphere Diver: You can Surf out and use Dive anywhere over the dark trenches, or take my diving bell straight down to the sunken cathedral."))\n'
        'if pbConfirmMessage(_INTL("Descend in the diving bell to the Hallow Strait Seabed?"))\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.surfing = false if $PokemonGlobal\n'
        '    $PokemonGlobal.diving = true if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 901\n'
        '    $game_temp.player_new_x = 29\n'
        '    $game_temp.player_new_y = 32\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Bathysphere Diver', 'at': [29, 27],
        'pages': [{'graphic': {'sprite': 'NPC 15', 'dir': 'up'}, 'trigger': 'action', 'commands': [{'script': dive_guide_rb}]}],
    })

    # 3. Warden Marisol on the Central Oceanic Shrine Islet
    marisol_rb = (
        'pbMessage(_INTL("\\\\pf[MARISOL,happy]Warden Marisol: Knew you\'d find your way out past the quarantine buoys, Champion. Feel that cross-tide?"))\n'
        'pbMessage(_INTL("\\\\pf[MARISOL,neutral]Warden Marisol: Latias perches on the old Accord sea-shrine up those steps when the wind drops. Down in the sunken nave below us, Latios and Manaphy keep watch over the coral."))\n'
        'pbMessage(_INTL("\\\\pf[MARISOL,smug]Warden Marisol: Check Larch\'s Registry board if you\'re logging the old ones — and keep Dive handy for the dark trenches."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Warden Marisol', 'at': [26, 22],
        'pages': [{'graphic': {'sprite': 'MARISOL', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': marisol_rb}]}],
    })

    # 4. Latias — Mythic Oceanic Shrine Roamer (`134_EventMons_Postgame.rb`: `pf_registry_roamer(:LATIAS)`)!
    latias_rb = _roamer_legend_script(
        'LATIAS', 'Latias',
        "A crimson-and-white streak circles the sea-arch, alighting silently above the sunburst shrine with a clear, bell-like chime.",
        "Latias folds its wings beside you, warm as sunlit spray. Marisol's Hallow Strait rumour is settled!",
        "Only soft salt wind sweeps across the sunburst shrine where Latias once hovered.",
        fallback_lv=86, field='WATER_SURFACE',
    )
    E.append({
        'type': 'event', 'name': 'Latias Shrine', 'at': [29, 11],
        'pages': [{'graphic': {'sprite': 'Followers/LATIAS', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': latias_rb}]}],
    })

    # 5. Coastal Medic at the Harbor Wharf (full heal!)
    E.append({
        'type': 'event', 'name': 'Harbor Field Medic', 'at': [14, 44],
        'pages': [{'graphic': {'sprite': 'NPC 06', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': _medic_script('Harbor Medic', 'Hallow Strait waters hit hard — Lv 80+ wilds and ancient legends lurk beyond these piers.')}]}],
    })

    # 6. Signs & Collectibles (0 over_trigger!)
    E.append(RR._sign('Hallow Strait Beacon', [18, 42],
                      'HALLOW STRAIT HARBOR — Outer Quarantine Buoy 01. Three deep-blue Dive trenches lead down to the sunken Accord Seabed.'))
    E.append(RR._sign('Oceanic Shrine Plaque', [29, 9],
                      'SHRINE OF THE TWIN WINDS — "Before the first ferry crossed Velmora, crimson and azure wings measured the tide."'))
    E.append(RR._visible_item([51, 22], 'MYSTICWATER', 'Item Mystic Water'))
    E.append(RR._visible_item([52, 37], 'BIGPEARL', 'Item Big Pearl'))
    E.append(RR._hidden_item([10, 50], 'HEARTSCALE', 'Hidden Heart Scale'))

    RR._seal_cells(Lr, TID_CITY, [(18, 42), (29, 9)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    RR._verify_map_strict(Lr, TID_CITY, E, start=(21, 46), label='900 Hallow Strait',
                          check_rubric=True, outdoor=True,
                          must_be_clear=[(21, 46), (25, 46), (29, 26), (29, 18), (29, 12), (51, 30)])

    spec = {
        'id': 900,
        'name': 'Hallow Strait',
        'parent': 100,
        'bgm': 'Surfing',
        'field': 'WATER_SURFACE',
        'tone': [-10, -4, 14, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 42, 'blend': 0, 'zoom': 200, 'sx': 2, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'DiveMap': 901,
            'Weather': ['Rain', 25],
            'MapPosition': [0, 13, 19],
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    RR._write_spec(900, Lr, spec, '900_hallow_strait.yaml',
                   '# GENERATED by mapgen/layouts/postgame_sanctuaries.py (Act 6 Batch 6A): 900 Hallow Strait (60x60, TS 55, :WATER_SURFACE, DiveMap 901).\n')
    return Lr


# =================================================================================================
# 6. MAP 901 — HALLOW STRAIT SEABED (50x50, TS 57 PF Rejuv Cave, :UNDERWATER)
# =================================================================================================
def build_901(Lr_900=None):
    W, H = 50, 50
    m = RR.RuinHall(W, H, seed=901, wall_pal='T', floor_pal='T', kit_default='cvT', ter_kit='lmw',
                    tid=TID_CAVE, pool='Sea Cave')
    m.pit_style = 'deep'

    # Sculpted Abyssal Seafloor & Sunken Accord Cathedral Floorplan:
    # - Outer abyssal trench margin (MASS -> cvT sunken dark-slate trench cliffs)
    # - Broad central & southern seabed canyon enclosing ALL 3 DIVE_ZONES:
    #     West Trench:    x=12..17, y=26..31
    #     Central Trench: x=26..32, y=29..34
    #     East Trench:    x=38..43, y=25..30
    m.box(5, 21, 45, 43, FLOOR, '.')
    # Carve organic abyssal corner indents so seabed reads like a natural ocean trench
    m.mass_at(
        [(x, y) for y in range(38, 44) for x in (5, 6, 7, 8, 42, 43, 44, 45)] +
        [(x, y) for y in range(21, 25) for x in (5, 6, 7)]
    )
    # - Elevated North Sunken Accord Cathedral Nave & Manaphy Sanctum (TER, ht=2 -> drowned marble apse!)
    m.box(16, 5, 34, 18, TER, '.')
    m.box(20, 19, 30, 21, FLOOR, '.')   # Central sunken cathedral stair approach flush against TER cliff!
    # - East Sunken Coral Cloister & Latios Grotto (FLOOR, ht=1 -> x=35..45, y=13..24)
    m.box(35, 13, 45, 24, FLOOR, '.')
    # - West Kelp Shipwreck Pocket (FLOOR, ht=1 -> x=6..15, y=14..24)
    m.box(7, 15, 15, 23, FLOOR, '.')
    # - Deep abyssal sea-cave side pools flanking the sunken nave (unwalkable Sea Cave drop-offs!)
    m.box(16, 20, 19, 23, FLOOR, 'w')
    m.box(31, 20, 34, 23, FLOOR, 'w')

    # Grand sunken marble staircase rising from Central Cathedral Floor (y=20) up to Sunken Nave (y=18)!
    m.stairs(22, 18, w=6, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Value-separated Abyssal Seabed Flooring:
    # - Deep seabed canyon: dark marine slate ('slate')
    # - Elevated Sunken Accord Cathedral Nave: pale drowned marble ('plaza' & 'pave')
    # - Dive-Surface Light Pools (ALL 3 DIVE_ZONES): feathered organic sunlit clearings (pave outer halo ->
    #   rounded sunlit plaza center, zero harsh white rectangles, 100% passable across every Dive cell!)
    import math
    m.floor_zone(5, 13, 45, 43, 'slate')
    m.floor_zone(16, 5, 34, 18, 'plaza')
    m.floor_zone(20, 22, 30, 28, 'pave')
    for x0, y0, x1, y1 in DIVE_ZONES:
        # Soft weathered seabed stone halo around each sunlit Dive clearing
        m.floor_zone(max(6, x0 - 1), max(21, y0 - 1), min(44, x1 + 1), min(42, y1 + 1), 'pave')
        # Rounded sunlit marble core (clip corners so it reads as an organic circular shaft of ocean daylight!)
        m.floor_zone(x0 + 1, y0, x1 - 1, y1, 'plaza')
        m.floor_zone(x0, y0 + 1, x1, y1 - 1, 'plaza')

    # Sunken Accord Cathedral Gold Inlay & Half-Buried Sunburst Mosaic
    m.gold_inlay(18, 7, 32, 16)
    m.sun_mosaic(23, 10)

    # ---- Lush Organic Sunken Kelp Forests (solid continuous SH_TALL cores + feathered kelp fringes!) ----
    # Zero rectangular checkerboards: elliptical wavy groves keep pathways open & trigger [901] encounters cleanly!
    kelp_groves = [
        (9.0, 30.0, 2.8, 5.2),    # West Abyssal Kelp Forest
        (21.5, 37.8, 4.2, 3.3),   # South-West Kelp Basin
        (36.0, 37.8, 4.2, 3.3),   # South-East Kelp Basin
        (10.8, 19.0, 3.0, 2.4),   # NW Shipwreck Kelp Grove
        (39.5, 20.5, 3.2, 2.6),   # East Coral Cloister Kelp Bed
    ]
    def _in_dive_901(x, y):
        return any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in DIVE_ZONES)

    kelp_floor = [P1('cv_kelp0'), P1('cv_kelp1'), P1('cv_wrack')]
    kelp_over = [P1('cs_kelp0'), P1('cs_kelp1')]
    for y in range(14, 43):
        for x in range(6, 45):
            if m.cls[y, x] != '.' or m.cliff[y, x] or _in_dive_901(x, y):
                continue
            # Keep the central sunken cathedral nave approach & shipwreck anchor clean
            if 22 <= x <= 28 and 18 <= y <= 34:
                continue
            dmin = 9.0
            for cx, cy, rx, ry in kelp_groves:
                wob = 0.14 * math.sin(x * 0.9 + y * 0.7)
                d = math.hypot((x - cx) / rx, (y - cy) / ry) + wob
                if d < dmin:
                    dmin = d
            if dmin <= 0.88:
                # Continuous dense encounter kelp bed (tag=2 SH_TALL — zero checkerboard!)
                m.late.append((1, x, y, K.SH_TALL))
                if (x * 7 + y * 11) % 6 == 0:
                    m.late.append((2, x, y, kelp_over[(x + y) % 2]))
            elif dmin <= 1.24:
                # Organic feathered sea-wrack & seabed kelp fringe around each grove
                if (x * 5 + y * 9) % 2 == 0:
                    m.late.append((1, x, y, kelp_floor[(x + y) % 3]))
                if (x * 3 + y * 13) % 5 == 0:
                    m.late.append((2, x, y, kelp_over[(x + y) % 2]))

    # ---- Sunken Abyssal Cathedral Architecture & Bioluminescent Coral-Crystal Reefs ----
    # Elevated North Cathedral Nave (x=16..34, y=5..18): broken Accord pillars, drowned statues, Manaphy cradle!
    m.stamp_late('lm_cradle_plate', 25, 8, top_rows=1)    # Bioluminescent Sea-Heart Cradle
    m.stamp_late('nr_ruin', 18, 7, top_rows=1)
    m.stamp_late('nr_ruin', 30, 7, top_rows=1)
    for cx, cy in ((19, 11), (31, 11), (19, 15), (31, 15), (21, 24), (29, 24)):
        m.stamp_late('nr_col', cx, cy, top_rows=1)
    m.stamp_late('nr_colfall', 20, 31, top_rows=0)
    m.stamp_late('nr_colfall', 34, 31, top_rows=0)
    m.stamp_late('lm_statue', 22, 8, top_rows=1)
    m.stamp_late('lm_statue', 27, 8, top_rows=1)

    # Bioluminescent Sea-Crystal Clusters (`cv_xsea2`, `cv_xblue2`, `cv_xrose2`) lighting the trenches & grottos!
    for sx, sy, nm in (
        (17, 13, 'cv_xblue2'), (33, 13, 'cv_xblue2'), (21, 14, 'cv_xsea2'), (29, 14, 'cv_xsea2'),
        (11, 25, 'cv_xsea2'), (18, 25, 'cv_xblue2'), (25, 28, 'cv_xsea2'), (33, 28, 'cv_xsea2'),
        (37, 24, 'cv_xrose2'), (44, 24, 'cv_xrose2'), (37, 15, 'cv_xblue2'), (43, 15, 'cv_xrose2'),
        (14, 38, 'cv_xsea2'), (31, 39, 'cv_xblue2'), (10, 36, 'cv_xrose2'), (40, 35, 'cv_xsea2'),
    ):
        if not _in_dive_901(sx, sy) and not _in_dive_901(sx, sy + 1):
            m.stamp_late(nm, sx, sy, top_rows=1)

    # West Shipwreck Relic & East Sunken Shrine
    m.stamp_late('pf_anchor', 8, 20, top_rows=2)
    m.stamp_late('hb_crates4', 12, 18, top_rows=1)
    m.stamp_late('pf_shrine', 40, 14, top_rows=1)

    # Glowing surface-light shimmer (`lm_veil0..2`, pri=2!) marking the 3 Dive-Surface zones!
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]
    for x0, y0, x1, y1 in DIVE_ZONES:
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        for dx in (-1, 0, 1):
            m.late.append((2, cx + dx, cy, veil_t[(cx + dx) % 3]))

    L = m.paint()
    Lr = RC.resolve(L, TID_CAVE)
    RR._fix_autotiles_single_layer(Lr)
    # Skip AO on Dive Zones so surfacing pools stay bright and crisp!
    dive_pts = [(x, y) for x0, y0, x1, y1 in DIVE_ZONES for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    RR._apply_interior_wall_ao(Lr, TID_CAVE, skip_pts=dive_pts)

    # ---- Programmatic 100% 1-to-1 Dive / Surface Coordinate Sync Proof ----
    import build as B
    ts901 = R.tilesets()[TID_CAVE]
    for x0, y0, x1, y1 in DIVE_ZONES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                assert B.cell_passable(Lr, ts901, x, y), f'901 Dive-Surface cell ({x},{y}) is BLOCKED!'
    if Lr_900 is not None:
        ts900 = R.tilesets()[TID_CITY]
        deep_hits = 0
        for y in range(Lr_900.shape[1]):
            for x in range(Lr_900.shape[2]):
                t = int(Lr_900[0, y, x])
                if t > 0 and ts900['terrain_tags'][t] == 5:
                    assert 0 <= x < W and 0 <= y < H, f'900 DeepWater ({x},{y}) out of 901 bounds!'
                    assert B.cell_passable(Lr, ts901, x, y), f'900 DeepWater ({x},{y}) lands on blocked 901 tile!'
                    deep_hits += 1
        assert deep_hits >= 90, f'Expected rich Dive trenches on 900, got only {deep_hits} tiles'
        print(f'  [DIVE SYNC OK] 100% 1-to-1 Dive/Surface parity verified across {deep_hits} DeepWater tiles (900 <-> 901)!')

    # ---- Events ----
    E = []

    # 1. Central Surface Light-Shaft Portal (explicit fallback return to 900 Hallow Strait!)
    surface_rb = (
        'ch = pbMessage(_INTL("Bright shafts of daylight filter down from Hallow Strait above. Rise to the surface?"), [\n'
        '  _INTL("Surface to Hallow Strait Harbor Pier"),\n'
        '  _INTL("Surface right above (Surfing)"),\n'
        '  _INTL("Keep exploring the seabed")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.diving = false if $PokemonGlobal\n'
        '    $PokemonGlobal.surfing = false if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 900\n'
        '    $game_temp.player_new_x = 21\n'
        '    $game_temp.player_new_y = 46\n'
        '    $game_temp.player_new_direction = 4\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.diving = false if $PokemonGlobal\n'
        '    $PokemonGlobal.surfing = true if $PokemonGlobal\n'
        '    pbUpdateVehicle if defined?(pbUpdateVehicle)\n'
        '    $game_temp.player_new_map_id = 900\n'
        '    $game_temp.player_new_x = 29\n'
        '    $game_temp.player_new_y = 31\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Surface Light Shaft', 'at': [29, 31],
        'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': surface_rb}]}],
    })
    # Also place a clean warp at (29, 34) -> 900 harbor pier for zero-friction surface escape!
    E.append({
        'type': 'warp', 'name': 'Diving Bell Ascent', 'at': [29, 34],
        'to': {'map': 900, 'x': 29, 'y': 26, 'dir': 'up'}, 'se': 'Door exit',
    })

    # 2. Manaphy — North Sunken Accord Cathedral Mythic Chamber (`pf_registry_roamer(:MANAPHY)`)!
    manaphy_rb = _roamer_legend_script(
        'MANAPHY', 'Manaphy',
        "A translucent sapphire glow drifts out of the sunken marble cradle — the Prince of the Sea blinks curiously through the abyssal current.",
        "Manaphy chimes softly and swirls into your keeping! Marisol's seabed rumour is settled.",
        "Warm sapphire motes still drift gently above the sunken cathedral cradle.",
        fallback_lv=84, field='UNDERWATER',
    )
    E.append({
        'type': 'event', 'name': 'Manaphy Chamber', 'at': [25, 11],
        'pages': [{'graphic': {'sprite': 'Followers/MANAPHY', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': manaphy_rb}]}],
    })

    # 3. Latios — East Coral Cloister Sunken Shrine (`pf_registry_roamer(:LATIOS)`)!
    latios_rb = _roamer_legend_script(
        'LATIOS', 'Latios',
        "Cutting silently through the bioluminescent coral pillars, an azure dragon-jet hovers before the ancient seabed shrine, eyes shining like refracted glass.",
        "Latios bows its silver crest and joins you! Marisol's twin-wing rumour is settled.",
        "Quiet currents curl around the coral shrine where Latios kept watch.",
        fallback_lv=86, field='WATER_SURFACE',
    )
    E.append({
        'type': 'event', 'name': 'Latios Grotto', 'at': [40, 17],
        'pages': [{'graphic': {'sprite': 'Followers/LATIOS', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': latios_rb}]}],
    })

    # 4. Sunken Accord Lore Plaques (solid monuments -> 0 over_trigger!)
    E.append(RR._sign('Sunken Cathedral Cradle', [25, 9],
                      'SUNKEN ACCORD SANCTUARY — Carved before Aurelia drowned: "When the sky broke, the sea kept what the kings forgot."'))
    E.append(RR._sign('Shipwreck Anchor Plaque', [9, 23],
                      'QUARANTINE VESSEL ANCHOR — Stamped "FERRY NO. 3 — AF 290". Encrusted in bioluminescent sea-crystal.'))

    # 5. Deep-Sea Treasures
    E.append(RR._visible_item([11, 21], 'DEEPSEATOOTH', 'Item Deep Sea Tooth'))
    E.append(RR._visible_item([43, 21], 'DEEPSEASCALE', 'Item Deep Sea Scale'))
    E.append(RR._visible_item([25, 15], 'PRISMSCALE', 'Item Prism Scale'))
    E.append(RR._hidden_item([24, 38], 'PEARLSTRING', 'Hidden Pearl String'))

    RR._seal_cells(Lr, TID_CAVE, [(25, 9), (9, 23)])
    PG.guard(Lr, TID_CAVE, [tuple(e['at']) for e in E])
    RR._verify_map_strict(Lr, TID_CAVE, E, start=(29, 32), label='901 Hallow Strait Seabed',
                          check_rubric=False, outdoor=False,
                          must_be_clear=[(29, 32), (29, 31), (29, 34), (15, 28), (40, 27), (25, 19), (25, 12)])

    spec = {
        'id': 901,
        'name': 'Hallow Strait Seabed',
        'parent': 900,
        'bgm': 'Underwater',
        'field': 'UNDERWATER',
        'tone': [-40, -10, 32, 14],
        'fog': {'name': 'prismfall_seamist', 'opacity': 55, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 1},
        'metadata': {'ShowArea': True, 'Underwater': True, 'MapPosition': [0, 13, 19]},
        'biome': 'interior',
        'tileset': TID_CAVE,
        'events': E,
    }
    RR._write_spec(901, Lr, spec, '901_hallow_strait_seabed.yaml',
                   '# GENERATED by mapgen/layouts/postgame_sanctuaries.py (Act 6 Batch 6A): 901 Hallow Strait Seabed (50x50, TS 57, :UNDERWATER).\n')


# =================================================================================================
# 7. MAP 905 — SHARDFALL ISLES (50x50, TS 55 PF Rejuv City, :BEACH, rubric: true)
# =================================================================================================
def build_905():
    import math
    W, H = 50, 50
    kdict = {1: 'rw5_pg', 2: 'lmw5_pg', 3: 'lmw5_pg', 'default': 'rw5_pg'}
    m = K.RMap(W, H, TID_CITY, seed=90531, water='Ocean', kit=kdict)
    m.cls[:] = 'w'
    m.auto = {
        'w': ('Ocean', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        's': ('Sand shore_2', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'f': ('Saltmere Flags', 'pf'),
        'c': ('Saltmere Cobbles', 'pf'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Multi-Tier Crystalline Starfall Archipelago (rounded stepped islands, 5-row cliffs, ZERO outdoor shadows!):
    # - Central Star-Crater Sanctuary Island: outer rim ht=1, elevated octagonal Star-Crater Plaza ht=2
    # - North Tapu Koko Cliff Sanctuary: ht=2 stepped ridge linked by elevated Starfall Causeway
    # - West Tapu Lele Rose-Crystal Islet & East Tapu Bulu Verdant Ruin Islet: ht=1 rounded crescents
    # - SW Ferry Landing & SE Tapu Fini Tidal Crystal Islet: ht=1 rounded capes
    m.ht[:] = 0
    # SW Ferry Landing Islet (rounded southern headland)
    m.ht[35:45, 5:17] = 1
    m.ht[37:44, 3:18] = np.maximum(m.ht[37:44, 3:18], 1)
    m.ht[44:47, 7:15] = np.maximum(m.ht[44:47, 7:15], 1)
    # SE Tapu Fini Islet (rounded tidal cape)
    m.ht[35:45, 34:45] = 1
    m.ht[37:44, 33:47] = np.maximum(m.ht[37:44, 33:47], 1)
    m.ht[44:47, 36:43] = np.maximum(m.ht[44:47, 36:43], 1)
    # West Tapu Lele Islet (rounded rose-blossom crescent)
    m.ht[17:29, 4:11] = 1
    m.ht[19:27, 2:12] = np.maximum(m.ht[19:27, 2:12], 1)
    # East Tapu Bulu Islet (rounded verdant-ruin crescent)
    m.ht[17:29, 39:46] = 1
    m.ht[19:27, 38:48] = np.maximum(m.ht[19:27, 38:48], 1)
    # Central Star-Crater Island (outer sandy rim ht=1 + octagonal elevated plaza ht=2)
    m.ht[16:33, 15:35] = 1
    m.ht[15:26, 19:31] = 2
    m.ht[17:24, 17:33] = np.maximum(m.ht[17:24, 17:33], 2)
    # North Tapu Koko Cliff Sanctuary (stepped storm ridge + northern starfall causeway)
    m.ht[3:12, 19:31] = 2
    m.ht[5:10, 17:33] = np.maximum(m.ht[5:10, 17:33], 2)
    m.ht[11:16, 22:28] = 2

    # Wide stone stairs ascending the 5-row cliff from Central Rim (ht=1) up into Star-Crater Plaza (ht=2)
    m.stairs(22, 25, w=5, n=5, c='f')
    m.plan_cliffs(rows=5)

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1:
                m.cls[y, x] = 's' if m.ht[y, x] == 1 else 'f'

    m.paint()

    # Clear L1/L2 gravel/flag cover on all non-cliff, non-stair land cells so marble, inlays, sand & lm_sun shine!
    def _is_stair_905(x, y):
        return 23 <= x <= 26 and 25 <= y <= 29

    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 and not m.cliff[y, x] and not _is_stair_905(x, y):
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Paint azure ocean straits & deep outer ocean margins
    ocean_mask = (m.ht == 0) & ~m.cliff
    _paint_water_mask(m, ocean_mask, auto_name='Ocean', cls_char='w')
    deep_border = np.zeros((H, W), dtype=bool)
    deep_border[:3, :] = True
    deep_border[-3:, :] = True
    deep_border[:, :2] = True
    deep_border[:, -2:] = True
    deep_border &= ocean_mask
    _paint_water_mask(m, deep_border, auto_name='Sea deep', cls_char='W')

    # Value-separated Island Surfaces:
    # - Lower coastal islets: warm golden beach sand ('Sand shore_2') + starfall cobbles ('lm_pave')
    # - Elevated Star-Crater Plaza & North Shrine: luminous iridescent white-gold marble ('lm_plaza0/1')
    sand_v = K.V('Sand shore_2', 'rejuvenation')
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(90571)

    sand_mask = (m.ht == 1) & ~m.cliff
    for y, x in np.argwhere(sand_mask):
        if _is_stair_905(x, y):
            continue
        sh = NB2AUTO[CK.nbits(sand_mask, x, y)]
        m.L[0, y, x] = sand_v + sh

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or _is_stair_905(x, y):
                continue
            if m.ht[y, x] == 2:
                m.L[0, y, x] = plaza_t[(x + y) % 2]
            elif m.ht[y, x] == 1 and 18 <= x <= 32 and 27 <= y <= 31:
                m.L[0, y, x] = rng.choice(pave_t)

    # Twin Weathered Timber Bridges Spanning Azure Ocean Straits (+ SW & SE Archipelago Bridges & Ferry Pier):
    _paint_bridge_h(m, 10, 16, 26, 28, style='fw')    # West Tapu Lele Islet <-> Central Rim
    _paint_bridge_h(m, 34, 40, 26, 28, style='fw')    # Central Rim <-> East Tapu Bulu Islet
    _paint_bridge_v(m, 17, 19, 31, 38)
    _paint_bridge_h(m, 14, 19, 36, 38, style='fw')    # SW Ferry Islet <-> Central Rim
    _paint_bridge_v(m, 31, 33, 31, 38)
    _paint_bridge_h(m, 31, 36, 36, 38, style='fw')    # Central Rim <-> SE Tapu Fini Islet
    _paint_bridge_v(m, 8, 11, 44, 47)                 # SW Ferry Pier jutting into harbor

    # Golden Star-Crater Inlay & Radiant Sunburst Mosaic + Iridescent Prism Core (`lm_core`)!
    for y in range(16, 24):
        for x in range(19, 31):
            if m.cliff[y, x]:
                continue
            on_t, on_b = (y == 16), (y == 23)
            on_l, on_r = (x == 19), (x == 30)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)
    _stamp_into(m, W, H, 'lm_sun', 22, 18, solid=False, copy_l0=True)
    _stamp_into(m, W, H, 'lm_core', 23, 14, solid=True, top_rows=2)

    # ---- Landmarks, Iridescent Crystal Outcrops & 4 Compass Tapu Biome Sanctuaries ----
    # SW Ferry Landing Islet: Ferry Boat, Explorer Camp Tent, Beacon, Crates, Bollards & Palms/Pines
    _stamp_into(m, W, H, 'wr_tent_b', 5, 36, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'fw_brazier', 10, 38, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'pf_beacon', 14, 41, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_crates4', 5, 42, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'hb_boat1', 12, 46, solid=True)
    _stamp_into(m, W, H, 'hb_bollard0', 8, 46, solid=True)
    _stamp_into(m, W, H, 'hb_bollard1', 11, 46, solid=True)
    _stamp_into(m, W, H, 'mn_palm_big', 3, 39, solid=True)
    _stamp_into(m, W, H, 'nt_pine_a', 15, 41, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 12, 43, solid=True)

    # Central Star-Crater Iridescent Crystal Ring (`gd_spire`, `cv_xblue2`, `cv_xrose2`, `cv_xsea2` — crisp alpha on marble!)
    for nm, sx, sy in (
        ('gd_spire', 19, 17), ('gd_spire', 29, 17), ('cv_xblue2', 20, 21), ('cv_xrose2', 29, 21),
        ('cv_xblue2', 17, 19), ('cv_xrose2', 32, 19), ('cv_xsea2', 17, 22), ('cv_xsea2', 32, 22),
        ('nr_col', 21, 16), ('nr_col', 28, 16),
    ):
        _stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=1 if nm != 'gd_spire' else 2)

    # 4 Compass Guardian Monoliths (`PG_TAPUS`) — each framed with its signature elemental biome flora!
    # North Shrine (Tapu Koko — Electric Storm Blue-Pines & Sea-Crystals)
    _stamp_into(m, W, H, 'pf_shrine', 24, 4, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 19, 4, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 28, 4, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xblue2', 22, 6, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xblue2', 27, 6, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nt_pine_blue', 17, 6, solid=True)
    _stamp_into(m, W, H, 'nt_pine_blue', 31, 6, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 20, 9, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 28, 9, solid=True)
    # West Shrine (Tapu Lele — Rose-Blossom Psychic Grove & Rose Crystals)
    _stamp_into(m, W, H, 'pf_shrine', 6, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xrose2', 4, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xrose2', 9, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nt_blossom', 2, 21, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'nt_tree_pink', 9, 21, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'nr_col', 4, 26, solid=True, top_rows=1)
    # East Shrine (Tapu Bulu — Verdant Ancient Ruin & Pines)
    _stamp_into(m, W, H, 'pf_shrine', 42, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nr_ruin', 39, 18, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'gd_spire', 44, 18, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'nt_pine_b', 39, 22, solid=True)
    _stamp_into(m, W, H, 'nt_pine_a', 45, 21, solid=True)
    _stamp_into(m, W, H, 'nt_shrub0', 46, 24, solid=True)
    _stamp_into(m, W, H, 'nr_col', 45, 26, solid=True, top_rows=1)
    # SE Shrine (Tapu Fini — Tidal Mist Azure Trees & Coastal Palms)
    _stamp_into(m, W, H, 'pf_shrine', 39, 36, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xsea2', 36, 36, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'cv_xsea2', 43, 36, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'nt_tree_blue', 44, 38, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'mn_palm_big', 34, 38, solid=True)
    _stamp_into(m, W, H, 'mn_palm_big', 42, 42, solid=True)
    _stamp_into(m, W, H, 'pf_seaarch', 41, 45, solid=True, top_rows=2)

    # Organic Curved Paradox Tall-Grass Glades (`SH_TALL` = 4838, tag=2 -> triggers [905] Paradox encounters!)
    # Placed cleanly AFTER landmarks so paths to Tapus, items & bridges stay crisp and organic!
    grass_glades = [
        (6.8, 24.5, 2.3, 1.8),    # West Rose Islet meadow pocket
        (42.5, 24.5, 2.3, 1.8),   # East Verdant Islet meadow pocket
        (38.5, 42.2, 3.2, 1.9),   # SE Tidal Islet wild grass cove
        (18.0, 30.2, 2.6, 1.5),   # Central SW Starfall rim grass
        (31.5, 30.2, 2.6, 1.5),   # Central SE Starfall rim grass
    ]
    for y in range(17, 46):
        for x in range(3, 47):
            if m.ht[y, x] != 1 or m.cliff[y, x] or m.taken[y, x] or m.cls[y, x] != 's':
                continue
            if int(m.L[1, y, x]) != 0:
                continue
            # Keep exact Tapu arrival/interaction spots and items clear
            if (x, y) in ((6, 22), (42, 22), (39, 40), (7, 27), (43, 27), (35, 43)):
                continue
            for cx, cy, rx, ry in grass_glades:
                if math.hypot((x - cx) / rx, (y - cy) / ry) + 0.12 * math.sin(x * 1.1 + y * 0.9) <= 1.0:
                    m.L[1, y, x] = K.SH_TALL
                    break

    # Ocean Sea-Stacks & Crystal Spires in Surrounding Straits
    stack_pts = []
    for nm, sx, sy in (
        ('pf_seaarch', 4, 5), ('pf_seaarch', 39, 5), ('pf_seastack', 12, 8), ('pf_seastack2', 35, 8),
        ('pf_seastack', 2, 12), ('pf_seastack2', 45, 11), ('pf_seastack', 22, 42), ('pf_seastack2', 27, 43),
        ('pf_seastack', 3, 31), ('pf_seastack2', 45, 31), ('gd_spire', 14, 13), ('gd_spire', 34, 13),
    ):
        _stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2)
        stack_pts.append((sx + 2, sy + 2))

    # Smooth Organic Wind-Wave Shimmer (`hb_glint0..3` pri=2!) across straits,
    # with `cs_kelp0/1` clustered ONLY near island reefs & sea-stacks (ZERO ocean polka dots!)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    kelp_p2 = [P1('cs_kelp0'), P1('cs_kelp1')]
    wrack_t = [P1('cs_wrack%d' % i) for i in range(4)]
    near_coast = np.zeros((H, W), dtype=bool)
    for y in range(H):
        for x in range(W):
            if m.ht[y, x] >= 1 or m.cliff[y, x]:
                y0_, y1_ = max(0, y - 2), min(H, y + 3)
                x0_, x1_ = max(0, x - 2), min(W, x + 3)
                near_coast[y0_:y1_, x0_:x1_] = True
    for sx, sy in stack_pts:
        y0_, y1_ = max(0, sy - 3), min(H, sy + 4)
        x0_, x1_ = max(0, sx - 3), min(W, sx + 4)
        near_coast[y0_:y1_, x0_:x1_] = True

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or _is_stair_905(x, y):
                continue
            if m.cls[y, x] in ('w', 'W'):
                wave = math.sin(x * 0.44 + y * 0.16) + 0.55 * math.cos(y * 0.72 - x * 0.15)
                if int(m.L[1, y, x]) == 0 and wave > -0.44:
                    m.L[1, y, x] = glints[(x + y * 2) % 4]
                if int(m.L[2, y, x]) == 0:
                    if near_coast[y, x] and (x * 7 + y * 13) % 3 == 0:
                        m.L[2, y, x] = kelp_p2[(x + y) % 2]
                    elif wave > 0.46:
                        m.L[2, y, x] = glints[(x * 3 + y + 1) % 4]
            elif m.cls[y, x] == 's' and m.ht[y, x] == 1:
                if int(m.L[1, y, x]) == 0 and (x * 13 + y * 7) % 9 == 0:
                    m.L[1, y, x] = wrack_t[(x + y) % 4]
            elif m.ht[y, x] >= 2 and not (21 <= x <= 28 and 16 <= y <= 23):
                if int(m.L[1, y, x]) == 0 and (x * 7 + y * 11) % 11 == 0:
                    m.L[1, y, x] = P1('gd_sheen%d' % ((x + y) % 2))

    Lr = RC.resolve(m.L, TID_CITY)
    RR._fix_autotiles_single_layer(Lr)

    # ---- Events ----
    E = []

    # 1. Captain Edda — Shardfall Ferry Pier (returns to 900 Hallow Strait, 100 Ferrow, or 480 Crownhaven!)
    edda_905_rb = (
        'pbMessage(_INTL("\\\\pf[EDDA,happy]Captain Edda: The Shardfall Isles — where the quarantine began, and where the old starfall crystals never stopped singing. Ready to weigh anchor?"))\n'
        'ch = pbMessage(_INTL("Choose your ferry destination:"), [\n'
        '  _INTL("Hallow Strait (West)"),\n'
        '  _INTL("Ferrow\'s Landing Pier"),\n'
        '  _INTL("Lower Crownhaven"),\n'
        '  _INTL("Stay on Shardfall Isles")\n'
        '], 4)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door enter", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 900\n'
        '    $game_temp.player_new_x = 21\n'
        '    $game_temp.player_new_y = 46\n'
        '    $game_temp.player_new_direction = 4\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 100\n'
        '    $game_temp.player_new_x = 34\n'
        '    $game_temp.player_new_y = 52\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 2\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 480\n'
        '    $game_temp.player_new_x = 48\n'
        '    $game_temp.player_new_y = 60\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Captain Edda', 'at': [9, 44],
        'pages': [{'graphic': {'sprite': 'EDDA', 'dir': 'up'}, 'trigger': 'action', 'commands': [{'script': edda_905_rb}]}],
    })
    E.append({
        'type': 'warp', 'name': 'Ferry Gangplank to Hallow Strait', 'at': [10, 46],
        'to': {'map': 900, 'x': 21, 'y': 46, 'dir': 'left'}, 'se': 'Door exit',
    })

    # 2. Explorer Camp Medic (SW Islet rest/heal!)
    E.append({
        'type': 'event', 'name': 'Shardfall Camp Medic', 'at': [11, 39],
        'pages': [{'graphic': {'sprite': 'NPC 06', 'dir': 'down'}, 'trigger': 'action',
                   'commands': [{'script': _medic_script('Camp Medic', 'Paradox echoes out in the crystal grass hit like freight trains!')}]}],
    })

    # 3. Professor Larch — Central Star-Crater (`PG_PARADOX` "Prism Echoes" briefing!)
    larch_905_rb = (
        'if $game_switches[283]\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,happy]Professor Larch: Both past and future echoes settled, and the Star-Crater readings are flatlining back to honest daylight. Remarkable field work."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Look at the refraction off that central prism core. When the Bleed hit these outer islands, it left echoes of the distant past and the distant future walking in the tall grass."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,smug]Professor Larch: Four island guardians also hold the compass monoliths — North, West, East, and Southeast. Settle all four and I\'ll stamp the Shardfall Registry card cleared."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch', 'at': [24, 23],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': larch_905_rb}]}],
    })

    # 4. Star-Crater Paradox Anomalies (`Followers/ROARINGMOON` & `Followers/IRONVALIANT` -> `PG_PARADOX` S283!)
    paradox_rb = (
        'if $game_switches[670]\n'
        '  pbMessage(_INTL("The iridescent Star-Crater prism hums quietly. The past and future echoes have calmed."))\n'
        'elsif !$game_switches[160]\n'
        '  pbMessage(_INTL("A fierce paradox resonance shimmers around the Star-Crater core — it awaits a Champion of Velmora."))\n'
        'else\n'
        '  Pokemon.play_cry(:ROARINGMOON, 0, 80, 95) rescue nil\n'
        '  pbWait(0.35)\n'
        '  Pokemon.play_cry(:IRONVALIANT, 0, 80, 105) rescue nil\n'
        '  $game_screen.start_flash(Color.new(225, 120, 255, 175), 16) rescue nil\n'
        '  $game_screen.start_shake(5, 7, 14) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("From opposite sides of the Star-Crater prism, ancient wings and chrome blades flare in simultaneous Bleed distortion!"))\n'
        '  ch = pbMessage(_INTL("Which Paradox Anomaly will you confront?"), [\n'
        '    _INTL("Ancient Echo: Roaring Moon (Lv. 94)"),\n'
        '    _INTL("Future Echo: Iron Valiant (Lv. 94)"),\n'
        '    _INTL("Step back")\n'
        '  ], 3)\n'
        '  if ch == 0 || ch == 1\n'
        '    sp = (ch == 0) ? :ROARINGMOON : :IRONVALIANT\n'
        '    setBattleRule("field", :CRYSTAL_CAVERN)\n'
        '    setBattleRule("canLose")\n'
        '    WildBattle.start(sp, 94)\n'
        '    if [1, 4].include?($game_variables[1])\n'
        '      $game_switches[670] = true\n'
        '      $game_switches[283] = true\n'
        '      Prismfall::Trials::Registry.refresh_tiers if defined?(Prismfall::Trials::Registry)\n'
        '      pbMessage(_INTL("The prism distortion eases! Larch\'s Registry records Prism Echoes (T2-4) cleared."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Ancient Paradox Roaring Moon', 'at': [21, 20],
        'pages': [{'graphic': {'sprite': 'Followers/ROARINGMOON', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': paradox_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Future Paradox Iron Valiant', 'at': [28, 20],
        'pages': [{'graphic': {'sprite': 'Followers/IRONVALIANT', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': paradox_rb}]}],
    })

    # 5. All 4 Compass Tapu Guardian Monoliths (`PG_TAPUS` -> S281!)
    def _tapu_event(ev_name, species, disp, at, sw_id, seed_item, field_sym, intro_txt):
        rb = (
            f'if $game_switches[{sw_id}]\n'
            f'  pbMessage(_INTL("The compass monolith stands serene. {disp}\'s guardian blessing lingers over the shore."))\n'
            'elsif !$game_switches[160]\n'
            f'  pbMessage(_INTL("{intro_txt}"))\n'
            '  pbMessage(_INTL("The guardian monolith remains sealed until Velmora\'s postgame Registry opens."))\n'
            'else\n'
            f'  pbMessage(_INTL("{intro_txt}"))\n'
            f'  if pbConfirmMessage(_INTL("Challenge Guardian {disp} (Lv. 92)?"))\n'
            f'    setBattleRule("field", :{field_sym})\n'
            '    setBattleRule("canLose")\n'
            f'    WildBattle.start(:{species}, 92)\n'
            '    if [1, 4].include?($game_variables[1])\n'
            f'      $game_switches[{sw_id}] = true\n'
            f'      pbReceiveItem(:{seed_item})\n'
            '      if $game_switches[671] && $game_switches[672] && $game_switches[673] && $game_switches[674]\n'
            '        $game_switches[281] = true\n'
            '        Prismfall::Trials::Registry.refresh_tiers if defined?(Prismfall::Trials::Registry)\n'
            '        pbMessage(_INTL("All four Shardfall compass monoliths shine in unison! Guardians of the Shardfall (T2-2) cleared!"))\n'
            '      end\n'
            '    end\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event', 'name': ev_name, 'at': list(at),
            'pages': [{'graphic': {'sprite': f'Followers/{species}', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': rb}]}],
        }

    E.append(_tapu_event('Tapu Koko Monolith', 'TAPUKOKO', 'Tapu Koko', [24, 7], S_TAPU_KOKO_DONE, 'ELECTRICSEED', 'STORMFRONT',
                         'Crackling gold sparks arc off the Northern Cliff Monolith as Tapu Koko snaps its shell shut and regards you keenly!'))
    E.append(_tapu_event('Tapu Lele Monolith', 'TAPULELE', 'Tapu Lele', [6, 21], S_TAPU_LELE_DONE, 'PSYCHICSEED', 'MINDSCAPE',
                         'Luminous rose scales drift across the Western Crystal Shrine as Tapu Lele floats down to test your resolve!'))
    E.append(_tapu_event('Tapu Bulu Monolith', 'TAPUBULU', 'Tapu Bulu', [42, 21], S_TAPU_BULU_DONE, 'GRASSYSEED', 'MEADOW',
                         'The stone bell at the Eastern Ruin tolls once — Tapu Bulu rises amid blooming moss to weigh your strength!'))
    E.append(_tapu_event('Tapu Fini Monolith', 'TAPUFINI', 'Tapu Fini', [39, 39], S_TAPU_FINI_DONE, 'MISTYSEED', 'WATER_SURFACE',
                         'Silver sea-mist parts over the Southeastern Tidal Shrine as Tapu Fini emerges in tranquil majesty!'))

    # (Rejuvenation cameos scrapped per Rejuv asset usage permissions — slot open for original postgame challenger.)

    # 7. Monument Plaques & Collectibles (0 over_trigger!)
    E.append(RR._sign('Star Crater Prism Core', [24, 17],
                      'THE SHARDFALL CRATER — First landfall of the Glassfall fragments. Four compass monoliths steady the archipelago\'s tide.'))
    E.append(RR._sign('Ferry Harbor Beacon', [14, 42],
                      'SHARDFALL ISLES PIER — Ferry service operated by Captain Edda (Hallow Strait / Ferrow\'s Landing / Crownhaven).'))
    E.append(RR._visible_item([7, 27], 'STARPIECE', 'Item Star Piece'))
    E.append(RR._visible_item([43, 27], 'PPMAX', 'Item PP Max'))
    E.append(RR._hidden_item([35, 43], 'MAXREVIVE', 'Hidden Max Revive'))

    RR._seal_cells(Lr, TID_CITY, [(24, 17), (14, 42)])
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    RR._verify_map_strict(Lr, TID_CITY, E, start=(10, 40), label='905 Shardfall Isles',
                          check_rubric=True, outdoor=True,
                          must_be_clear=[(10, 40), (10, 46), (24, 24), (24, 28), (24, 12), (24, 8), (6, 22), (42, 22), (39, 40)])

    spec = {
        'id': 905,
        'name': 'Shardfall Isles',
        'parent': 900,
        'bgm': 'Islands',
        'field': 'BEACH',
        'tone': [4, 2, 12, 0],
        'metadata': {'ShowArea': True, 'Outdoor': True, 'MapPosition': [0, 21, 19]},
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    RR._write_spec(905, Lr, spec, '905_shardfall_isles.yaml',
                   '# GENERATED by mapgen/layouts/postgame_sanctuaries.py (Act 6 Batch 6A): 905 Shardfall Isles (50x50, TS 55, :BEACH).\n')


# =================================================================================================
# 8. MAP 910 — ANTUMBRA - DISTORTION CORE (44x44, TS 60 PF Rejuv Lumen, :INVERSE, rubric: true)
# =================================================================================================
def build_910():
    W, H = 44, 44
    kdict = {1: 'cvZ5_pg', 2: 'lmw5_pg', 3: 'lmw5_pg', 'default': 'cvZ5_pg'}
    m = K.RMap(W, H, TID_LUMEN, seed=91043, water='Still water', kit=kdict)
    m.cls[:] = 'u'
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'W': ('Sea deep', 'rejuvenation'),
        'u': ('Gravel Spring', 'pf'),
        'd': ('DirtDark', 'rejuvenation'),
    }
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # Surreal Inverted-Gravity Floating Platform Nexus (5-row cliffs, ZERO outdoor cast-shadow strips!):
    # ht=0: Outer cracked-glass mirror-fog void abyss (painted lm_deep / lm_void / lm_nadir -> impassable!)
    # ht=1: South Arrival Island (x=15..29, y=34..42) + West/East Lower Approach Bridges
    # ht=2: West Mirror Island (x=3..14, y=19..30) & East Mirror Island (x=30..41, y=19..30) + Central Causeway (x=15..29, y=22..29)
    # ht=3: North Apex — The Distortion Core Altar (x=14..30, y=4..17)
    m.ht[:] = 0
    # South Arrival Island & lower apron
    m.ht[34:42, 15:29] = 1
    m.ht[36:41, 13:31] = np.maximum(m.ht[36:41, 13:31], 1)
    # Tier 2: Floating Inverted Cross-Causeway linking West Mirror Island <-> Center Nexus <-> East Mirror Island!
    m.ht[20:30, 4:15] = 2      # West Mirror Island
    m.ht[20:30, 29:40] = 2     # East Mirror Island
    m.ht[23:29, 14:30] = 2     # Floating Mirrored Stone Causeway connecting W <-> Center <-> E
    m.ht[18:24, 19:25] = 2     # North floating bridge landing directly beneath Tier 3 cliff!
    m.ht[29:35, 19:25] = 1     # South floating bridge landing directly beneath Tier 2 cliff!
    # Tier 3: North Apex Distortion Core Altar
    m.ht[5:18, 15:29] = 3
    m.ht[7:16, 13:31] = np.maximum(m.ht[7:16, 13:31], 3)

    # Grand 5-row inverted stone staircases ascending Tier 1 -> Tier 2 -> Tier 3!
    m.stairs(19, 28, w=5, n=5, c='u')   # South Arrival -> Tier 2 Central Causeway (19..23, cx=21.0!)
    m.stairs(19, 17, w=5, n=5, c='u')   # Tier 2 Central Causeway -> Tier 3 Distortion Core Altar (19..23, cx=21.0!)
    m.plan_cliffs(rows=5)

    m.paint()

    # Value-separated Inverted Twilight-Prism Grounding (ZERO automated outdoor cast-shadow strips!):
    # Clear L[1] gravel cover on non-cliff/non-stair cells so obsidian, silver stone, marble, inlays & lm_sun shine!
    deep_t = [P1('lm_deep%d' % i) for i in range(6)]
    obs_t = [P1('Z_f%d' % i) for i in range(4)]
    pave_t = [P1('lm_pave%d' % i) for i in range(8)]
    plaza_t = [P1('lm_plaza0'), P1('lm_plaza1')]
    rng = random.Random(91088)

    def _is_stair_910(x, y):
        return 20 <= x <= 23 and (17 <= y <= 21 or 28 <= y <= 32)

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or _is_stair_910(x, y):
                continue
            h = int(m.ht[y, x])
            if h == 0:
                m.L[0, y, x] = deep_t[(x * 3 + y * 11) % 6]
                # Sleek starry deep-indigo cosmos on L1 as well (zero noisy zebra stripes!)
                m.L[1, y, x] = deep_t[(x * 7 + y * 5 + 1) % 6]
                m.L[2, y, x] = 0
            elif h == 1:
                m.L[0, y, x] = rng.choice(obs_t)
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif h == 2:
                m.L[0, y, x] = rng.choice(pave_t)
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0
            elif h == 3:
                m.L[0, y, x] = plaza_t[(x + y) % 2]
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Golden Mirror-Line Inlays along the Floating Causeway & Distortion Core Octagon!
    for y in range(6, 16):
        for x in range(16, 28):
            if m.cliff[y, x]:
                continue
            on_t, on_b = (y == 6), (y == 15)
            on_l, on_r = (x == 16), (x == 27)
            if on_t or on_b or on_l or on_r:
                k = ('se' if on_t and on_l else 'sw' if on_t and on_r else
                     'ne' if on_b and on_l else 'nw' if on_b and on_r else
                     'h' if (on_t or on_b) else 'v')
                m.L[0, y, x] = P1('lm_inlay_' + k)
    for x in range(13, 31):
        if not m.cliff[24, x]:
            m.L[0, 24, x] = P1('lm_inlay_h')
        if not m.cliff[27, x]:
            m.L[0, 27, x] = P1('lm_inlay_h')

    # ---- Centerpiece & Surreal Inverted-Gravity Landmarks ----
    # North Apex Distortion Core Altar: radiant `lm_sun` prism ring + towering glowing `lm_core` + 4 `lm_pylon` spires!
    _stamp_into(m, W, H, 'lm_sun', 19, 9, solid=False, copy_l0=True)
    _stamp_into(m, W, H, 'lm_core', 20, 5, solid=True, top_rows=2)
    for px, py in ((15, 7), (27, 7), (15, 12), (27, 12)):
        _stamp_into(m, W, H, 'lm_pylon', px, py, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'gd_spire', 17, 12, solid=True, top_rows=2)
    _stamp_into(m, W, H, 'gd_spire', 25, 12, solid=True, top_rows=2)

    # West & East Inverted-Gravity Mirror Islands: Haunted Mirrors, Broken Pillars, Twilight Crystal Spires & Wound Obelisks
    _stamp_into(m, W, H, 'mn_mirror', 8, 21, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'mn_mirror', 35, 21, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'lm_cradle_cracked', 6, 22, solid=True, top_rows=1)
    _stamp_into(m, W, H, 'lm_cradle_cracked', 37, 22, solid=True, top_rows=1)
    for nm, sx, sy in (
        ('cv_xrose2', 5, 26), ('cv_xblue2', 11, 21), ('nr_col', 11, 27),
        ('cv_xblue2', 38, 26), ('cv_xrose2', 32, 21), ('nr_col', 32, 27),
        ('fw_brazier', 17, 36), ('fw_brazier', 26, 36),   # South Arrival Mirror Braziers
        ('mn_mirror', 19, 39), ('mn_mirror', 24, 39),     # Flanking Vigil's Grave Glass Portal
        ('nr_col', 15, 38), ('nr_col', 28, 38),
    ):
        _stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=1)

    # Floating Starry-Abyss Obelisks, Inverted Spires & Suspended Ruins (ht==0 -> surreal floating silhouette!)
    for nm, sx, sy in (
        ('lm_pylon', 4, 6), ('lm_pylon', 38, 6), ('lm_pylon', 2, 13), ('lm_pylon', 40, 13),
        ('lm_pylon', 4, 33), ('lm_pylon', 38, 33), ('gd_spire', 9, 9), ('gd_spire', 33, 9),
        ('gd_spire', 9, 34), ('gd_spire', 33, 34), ('nr_ruin', 6, 15), ('nr_ruin', 35, 15),
        ('nr_colfall', 1, 25), ('nr_colfall', 40, 25), ('gd_spire', 16, 1), ('gd_spire', 26, 1),
    ):
        _stamp_into(m, W, H, nm, sx, sy, solid=True, top_rows=2 if nm in ('lm_pylon', 'gd_spire') else 1)

    # Organic Bleed Fissures (`lm_bleed0..2`), Glass Cracks (`gd_crack0/1`) & Shards (`mn_shards`) on walkable stone
    # (ZERO periodic diagonal lm_veil stripes across the marble altar or causeways!)
    bleed_t = [P1('lm_bleed0'), P1('lm_bleed1'), P1('lm_bleed2')]
    crack_t = [P1('gd_crack0'), P1('gd_crack1')]
    shards_t = P1('mn_shards')
    veil_t = [P1('lm_veil0'), P1('lm_veil1'), P1('lm_veil2')]

    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or _is_stair_910(x, y):
                continue
            h = int(m.ht[y, x])
            if h >= 1:
                # Keep Giratina's 5x5 lm_sun stage crisp and luminous!
                if 18 <= x <= 24 and 8 <= y <= 14:
                    continue
                if int(m.L[1, y, x]) == 0:
                    hv = (x * 11 + y * 19 + h * 5) % 19
                    if hv in (0, 5, 11):
                        m.L[1, y, x] = bleed_t[(x + y) % 3]
                    elif hv in (3, 14):
                        m.L[1, y, x] = crack_t[(x + y) % 2]
                    elif hv == 8:
                        m.L[1, y, x] = shards_t

    # Deliberate Twilight Aurora Curtains ONLY at the South Grave Glass Portal, cliff rims & outer cosmos frame!
    for vx in (20, 21, 22, 23):
        m.L[2, 40, vx] = veil_t[vx % 3]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if m.ht[y, x] == 0 and int(m.L[2, y, x]) == 0:
                near_cliff = any(
                    0 <= y + dy < H and 0 <= x + dx < W and m.ht[y + dy, x + dx] > 0
                    for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                )
                if near_cliff or x <= 3 or x >= W - 4 or y <= 2 or y >= H - 3:
                    if (x * 5 + y * 7) % 3 != 0:
                        m.L[2, y, x] = veil_t[(x + y) % 3]

    Lr = RC.resolve(m.L, TID_LUMEN)
    RR._fix_autotiles_single_layer(Lr)

    # ---- Events ----
    E = []

    # 1. South Vigil's Grave Glass Portal -> 483 Upper Crownhaven or 420 Underveil
    exit_910_rb = (
        'ch = pbMessage(_INTL("The Grave Glass ripples beneath your boots. Step back to the right side of the sky?"), [\n'
        '  _INTL("Upper Crownhaven (Basilica Close)"),\n'
        '  _INTL("Underveil - Lantern Tiers"),\n'
        '  _INTL("Remain in the Distortion Core")\n'
        '], 3)\n'
        'if ch == 0\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 483\n'
        '    $game_temp.player_new_x = 36\n'
        '    $game_temp.player_new_y = 26\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif ch == 1\n'
        '  pbSEPlay("Door exit", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 420\n'
        '    $game_temp.player_new_x = 35\n'
        '    $game_temp.player_new_y = 38\n'
        '    $game_temp.player_new_direction = 2\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'else\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::UP], true)\n'
        'end'
    )
    for idx, ex in enumerate((20, 21, 22, 23)):
        E.append({
            'type': 'event', 'name': f'Exit Grave Glass {idx + 1}', 'at': [ex, 40],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': exit_910_rb}]}],
        })
    # Also wire a clean return warp at (21, 39)? No, keep (20..23, 40) as portal + put an explicit warp at (16, 40)?
    # Actually `walk_check` finds ANY event containing code 201 OR we can make (21, 40) use standard transfer?
    # Wait: `exit_910_rb` uses script transfer (code 355), so `walk_check` would see `starts == []` and return cleanly,
    # OR let's make `(20, 40)` and `(23, 40)` direct warps? Even better: `exit_910_rb` works on `(20..23, 40)` AND our own
    # `_verify_map_strict` runs full BFS from `(21, 38)`! Let's check: does `build.py` `walk_check` warn if `starts == []`?
    # No! Look at `build.py` line 558: `if not starts: return`! AND `check_arrivals` checks code 201! Let's add ONE clean
    # warp event on `(22, 40)` OR keep all 4 as interactive portal so player always gets the choice!

    # 2. Archseer Dask — Verbatim `41_SCRIPT_POSTGAME.md` P5 Briefing + Optional Inverse Battle (`[ARCHSEER_DASK, "Imre", 92]`)!
    dask_910_rb = (
        'pbMessage(_INTL("\\\\pf[DASK,neutral]Archseer Dask: The wound in its side. It never closed. It\'s in the Core, guarding the hole it can\'t mend."))\n'
        'pbMessage(_INTL("\\\\pf[DASK,neutral]Archseer Dask: Go and see it. Don\'t look back on the way in. Habit, now, isn\'t it."))\n'
        'if !$game_switches[676]\n'
        '  pbMessage(_INTL("\\\\pf[DASK,smug]Archseer Dask: Behind, welcome. Welcome, behind. Before you step onto the inverted altar, let the Synod measure your footing on Inverse."))\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Challenge Archseer Dask on the Inverse Field (Lv. 92)?"))\n'
        '  setBattleRule("field", :INVERSE)\n'
        '  setBattleRule("canLose")\n'
        '  if TrainerBattle.start(:ARCHSEER_DASK, "Imre", 92)\n'
        '    $game_switches[676] = true\n'
        '    pbMessage(_INTL("\\\\pf[DASK,happy]Archseer Dask: Steady as unstained glass. Ascend — Giratina has been waiting three hundred years for someone who does not flinch."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Archseer Dask', 'at': [19, 37],
        'pages': [{'graphic': {'sprite': 'DASK', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': dask_910_rb}]}],
    })

    # 3. West Mirror Island: The Reflection Inverse Mirror Rematch (`[REFLECTION, "???"]`)
    refl_910_rb = (
        'pbMessage(_INTL("\\\\pf[REFLECTION,neutral]Reflection: Strengths turn to weaknesses here. Everything Velmora called safe breaks first."))\n'
        'if pbConfirmMessage(_INTL("Battle your Reflection on the Inverse Field?"))\n'
        '  setBattleRule("field", :INVERSE)\n'
        '  setBattleRule("canLose")\n'
        '  TrainerBattle.start(:REFLECTION, "???")\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Distortion Reflection', 'at': [8, 25],
        'pages': [{'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': refl_910_rb}]}],
    })

    # 3b. Optional Cameo #8 (Part 2): Lin ("the meteor champion", CAMEOS.md §8, S160 POSTGAME -> S188, Lv 100 superboss!)
    lin_910_rb = (
        'if $game_switches[188]\n'
        '  pbMessage(_INTL("\\\\pf[LIN,smug]lin: see you in the next one."))\n'
        '  if pbConfirmMessage(_INTL("lin: bored already? want another round?"))\n'
        '    won = if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '            Prismfall.cameo_battle(:FESTIVAL_LIN, "Lin", 1)\n'
        '          else\n'
        '            setBattleRule("canLose")\n'
        '            TrainerBattle.start(:FESTIVAL_LIN, "Lin", 1)\n'
        '          end\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[LIN,smug]lin: still sharp. see you in the next one."))\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[LIN,deadpan]lin: sloppy. try again when you remember how to switch."))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LIN,neutral]lin: took you long enough. nice hole in the ceiling."))\n'
        '  if defined?(Prismfall::Ledger) && !Prismfall::Ledger.game_overs_found.empty?\n'
        '    pbMessage(_INTL("\\\\pf[LIN,smug]lin: you\'ve done this before, haven\'t you. good. i hate fighting amateurs."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[LIN,neutral]lin: my god stayed behind the glass, so you only get me and togekiss. don\'t blink."))\n'
        '  if pbConfirmMessage(_INTL("Challenge Lin, the Meteor Champion (Lv. 100 Superboss)?"))\n'
        '    won = if defined?(Prismfall) && Prismfall.respond_to?(:cameo_battle)\n'
        '            Prismfall.cameo_battle(:FESTIVAL_LIN, "Lin", 1)\n'
        '          else\n'
        '            setBattleRule("canLose")\n'
        '            TrainerBattle.start(:FESTIVAL_LIN, "Lin", 1)\n'
        '          end\n'
        '    if won\n'
        '      pbMessage(_INTL("\\\\pf[LIN,smug]lin: ...hm. you actually kept up. didn\'t expect that."))\n'
        '      pfm_item(:LEDGER_LENS, 1, "Ledger Lens") if defined?(pfm_item)\n'
        '      pbReceiveItem(:PPMAX)\n'
        '      $game_switches[188] = true\n'
        '      $game_variables[123] = $game_variables[123].to_i + 1\n'
        '      $game_map.need_refresh = true\n'
        '      pbMessage(_INTL("\\\\pf[LIN,neutral]lin: keep the lens. read the margins. see you in the next one."))\n'
        '    else\n'
        '      $player.heal_party if $player\n'
        '      pbMessage(_INTL("\\\\pf[LIN,deadpan]lin: disappointing. patch them up and come back when you mean it."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Lin', 'at': [24, 37],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': 'LIN', 'dir': 'left'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': lin_910_rb}],
            },
        ],
    })

    # 4. East Mirror Island: Dream-Walker Nova (`[FESTIVAL_NOVA, "Nova", 1]`, Lv 90 Inverse duel!)
    nova_910_rb = (
        'if $game_switches[677]\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Even here in the inverted dark, you chose waking over sleep. I can respect that."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,neutral]Nova: It\'s so quiet behind the Glass. Everyone could sleep here with no wounds left to guard."))\n'
        '  pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Are you truly certain you want to stay awake?"))\n'
        'end\n'
        'if pbConfirmMessage(_INTL("Accept Nova\'s Lv. 90 Inverse Challenge?"))\n'
        '  setBattleRule("field", :INVERSE)\n'
        '  setBattleRule("canLose")\n'
        '  if TrainerBattle.start(:FESTIVAL_NOVA, "Nova", 1)\n'
        '    $game_switches[677] = true\n'
        '    pbMessage(_INTL("\\\\pf[NOVA,sad]Nova: Steady to the end, even upside down. You really don\'t bend."))\n'
        '    pbMessage(_INTL("\\\\pf[NOVA,neutral]Nova: Go north and close the wound before the rifts pull more strays through."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Nova', 'at': [35, 25],
        'pages': [{'graphic': {'sprite': 'NOVA', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': nova_910_rb}]}],
    })

    # 5. Giratina (Origin Forme) — Postgame Mythic Boss Altar (`134_EventMons_Postgame.rb`: `:PG_GIRATINA`!)
    giratina_rb = (
        'if $game_switches[675] || $game_switches[288]\n'
        '  pbSEPlay("Anim/Silverwind", 65, 105) rescue nil\n'
        '  $game_screen.start_flash(Color.new(210, 225, 255, 100), 14) rescue nil\n'
        '  pbWait(0.3)\n'
        '  pbMessage(_INTL("Where Giratina guarded the torn Glass, only still, clear twilight remains. The wound is closed, and the Bleed rifts across Velmora have fallen silent."))\n'
        'elsif !$game_switches[160]\n'
        '  Pokemon.play_cry(:GIRATINA, 1, 75, 85) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER]) rescue nil\n'
        '  pbWait(0.35)\n'
        '  pbMessage(_INTL("Six shadow-gold wings coil round the inverted Prism Core. Giratina watches you silently across the unbroken wound — it waits until the Final is decided."))\n'
        'else\n'
        '  Pokemon.play_cry(:GIRATINA, 1, 95, 92) rescue nil\n'
        '  $game_screen.start_flash(Color.new(190, 90, 245, 170), 16) rescue nil\n'
        '  $game_screen.start_shake(5, 6, 16) rescue nil\n'
        '  pbMoveRoute($game_map.events[@event_id], [PBMoveRoute::TURN_TOWARD_PLAYER, PBMoveRoute::JUMP, 0, 0]) rescue nil\n'
        '  pbWait(0.4)\n'
        '  pbMessage(_INTL("At the apex of the inverted labyrinth, Giratina hovers in its true Origin Forme before the luminous Prism Core. Along its flank, the three-hundred-year wound in the Glass still pulses violet."))\n'
        '  pbMessage(_INTL("It does not roar. It lowers its golden crest and turns the entire Core upside-down — inviting you to close what it could not mend alone."))\n'
        '  if pbConfirmMessage(_INTL("Challenge Giratina (Origin Forme, Lv. 98, Inverse Field, catchable on last bar)?"))\n'
        '    res = nil\n'
        '    if defined?(Prismfall::EventMons) && Prismfall::EventMons.exists?(:PG_GIRATINA)\n'
        '      res = Prismfall::EventMons.battle(:PG_GIRATINA)\n'
        '    else\n'
        '      setBattleRule("field", :INVERSE)\n'
        '      setBattleRule("canLose")\n'
        '      pk = Pokemon.new(:GIRATINA, 98)\n'
        '      pk.item = :GRISEOUSCORE if GameData::Item.exists?(:GRISEOUSCORE)\n'
        '      pk.form = 1\n'
        '      pk.calc_stats\n'
        '      WildBattle.start(pk)\n'
        '      res = ($game_variables[1] == 4) ? :caught : (($game_variables[1] == 1) ? :won : :lost)\n'
        '    end\n'
        '    if [:caught, :joined, :won].include?(res)\n'
        '      $game_switches[675] = true\n'
        '      $game_switches[288] = true\n'
        '      $game_switches[268] = true\n'
        '      Prismfall::Trials::Registry.refresh_tiers if defined?(Prismfall::Trials::Registry)\n'
        '      pbSEPlay("Anim/Saint9", 90, 100) rescue nil\n'
        '      $game_screen.start_flash(Color.new(240, 245, 255, 210), 22) rescue nil\n'
        '      pbWait(0.5)\n'
        '      pbMessage(_INTL("The wound along its side, at last, starts to close. Behind it the Glass goes quiet. The rifts stop opening, one by one."))\n'
        '      if GameData::Item.exists?(:GRISEOUSCORE) && !$bag.has?(:GRISEOUSCORE)\n'
        '        pbReceiveItem(:GRISEOUSCORE)\n'
        '      elsif !$bag.has?(:GRISEOUSORB)\n'
        '        pbReceiveItem(:GRISEOUSORB)\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("Giratina withdraws gently into the inverted glass. Rest at the southern brazier and step back onto the Core when ready."))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Giratina Distortion Core', 'at': [21, 10],
        'pages': [{'graphic': {'sprite': 'Followers/GIRATINA_1', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': giratina_rb}]}],
    })

    # 6. South Arrival Healing Mirror Flame (solid base at (26, 37))
    E.append({
        'type': 'event', 'name': 'Distortion Mirror Brazier', 'at': [26, 37],
        'pages': [{'trigger': 'action', 'commands': [{'script': RR._heal_brazier_script(
            "An inverted twilight brazier burns downward without smoke at the edge of the Grave Glass."
        )}]}],
    })

    # 7. Wound-Seal Lore Obelisks & Collectibles (0 over_trigger!)
    E.append(RR._sign('West Wound Obelisk', [6, 23],
                      'SYNOD OBELISK I — "Antumbra is an unfinished Judgment. Arceus stopped one heartbeat short of unmaking Aurelia, and left this wound open."'))
    E.append(RR._sign('East Wound Obelisk', [37, 23],
                      'SYNOD OBELISK II — "Giratina did not tear the Glass. It stood inside the tear for three hundred years so the rest of Velmora would not spill through."'))
    E.append(RR._visible_item([8, 28], 'DUSKSTONE', 'Item Dusk Stone'))
    E.append(RR._visible_item([35, 28], 'SPELLTAG', 'Item Spell Tag'))
    E.append(RR._visible_item([18, 10], 'MAXELIXIR', 'Item Max Elixir'))
    E.append(RR._hidden_item([25, 10], 'PPMAX', 'Hidden PP Max'))

    RR._seal_cells(Lr, TID_LUMEN, [(26, 37), (6, 23), (37, 23)])
    PG.guard(Lr, TID_LUMEN, [tuple(e['at']) for e in E])
    RR._verify_map_strict(Lr, TID_LUMEN, E, start=(21, 38), label='910 Antumbra - Distortion Core',
                          check_rubric=True, outdoor=True,
                          must_be_clear=[(21, 38), (21, 40), (21, 30), (21, 25), (9, 25), (34, 25), (21, 19), (21, 12)])

    spec = {
        'id': 910,
        'name': 'Antumbra - Distortion Core',
        'parent': 420,
        'bgm': 'Radio - Lullaby',
        'field': 'INVERSE',
        'tone': [-24, -26, 22, 34],
        'fog': {'name': 'prismfall_glass', 'opacity': 62, 'blend': 1, 'zoom': 200, 'sx': 2, 'sy': -1},
        'metadata': {'ShowArea': True, 'MapPosition': [0, 28, 19]},
        'biome': 'city',
        'rubric': True,
        'tileset': TID_LUMEN,
        'events': E,
    }
    RR._write_spec(910, Lr, spec, '910_antumbra_distortion_core.yaml',
                   '# GENERATED by mapgen/layouts/postgame_sanctuaries.py (Act 6 Batch 6A): 910 Antumbra - Distortion Core (44x44, TS 60, :INVERSE).\n')


def main():
    print('=== Building Act 6 Batch 6A (Part B): Postgame Mythic Sanctuaries (900, 901, 905, 910) ===')
    Lr_900 = build_900()
    build_901(Lr_900)
    build_905()
    build_910()
    print('=== Part B Complete: 4 Postgame Mythic Sanctuary Maps Verified ===')


if __name__ == '__main__':
    main()
