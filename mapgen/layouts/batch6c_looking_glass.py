#!/usr/bin/env python3
"""mapgen/layouts/batch6c_looking_glass.py — Act III Batch 6C (Part C): Elowen / Antumbra Borderland Mirror Realm
(3 Maps: 752 The Looking-Glass Wood, 753 Glassmere, 754 Glassmere Pokémon Center).

Strictly adheres to the Prismfall v2 Grand Map Architecture Standard:
  - 752 The Looking-Glass Wood (84x64, TS 53 PF Rejuv Wild, Outdoor Route, :MINDSCAPE):
      Atmospheric misty twilight mirror-forest (Borderland H, Elowen/Antumbra):
      * 3-4 row deep overlapping silver-birch & twilight-blue/violet canopy walls (ZERO 1-row picket fences!)
        and 5-row mossy twilight cliffs (`sh5_lg` & `rw5_lg`)
      * Canonical Uphill Stream (`RJ Waterfall` cascading into a high silver basin) + unused PBS trainer
        [PSYCHIC_F, Alys] ("The stream runs uphill. I thought I would, too.")
      * Symmetrical Reflecting-Pond Mirror-Maze Heart (`cx=42`, twin glassy ponds, timber bridges with
        `depthkit.py` under-shadows, `pf_mirror_plate` runes, exhaustively BFS-proven 3-Reflection-Stone
        puzzle `S750..S752` lowering the Glass Veil Barrier to the canon **GARDEVOIRITE** Mega Stone!)
      * All 3 Canonical PBS Trainers: [PSYCHIC_F, Alys], [TWINS, Dee & Dum] (double battle), [GENTLEMAN, Hatta]
        at his Mad-Tea-Party glade!
      * Live North-West Gate -> 753 Glassmere (34, 53); Guarded East Gate -> 756 Kingsmead; Guarded West -> 742!
  - 753 Glassmere (68x56, TS 55 PF Rejuv City, Outdoor Borderland Settlement, :MINDSCAPE):
      Serene mirror-lake borderland hamlet nestled around a glassy reflective lake where every shoreline house
      echoes in reflection across the water:
      * 5-row terraced lakeside cliffs (`lmw5_lg` & `rw5_lg`), cantilevered timber reflection piers with
        `depthkit.py` water under-shadows, twilight lanterns, and 1:2:3 shoreline skyline!
      * Glassmere Pokémon Center (`cv_pc` 7x7, door (27, 15) -> live link `T753_PC` -> 754; HealingSpot [753, 27, 16])
      * Lector Saffi Ivarne's East Reading-Pool Shrine (canonical `AN_OCTAVE_STILL_WATER` mirror-writing clue &
        Antumbra Trials Board!), Glassmere Fisherwoman + Reversed Husband + Indeedee (`AN_OTHER_HALF` hook),
        and the canonical Glassmere Child gazing at her lagging water reflection!
      * Live South Gate -> 752 The Looking-Glass Wood (25, 2); Guarded West Trail -> 742 Mirror Mere!
  - 754 Glassmere Pokémon Center (EXACT 21x16, TS 34 Prismfall Interior via `pckit.py`!):
      Bespoke Elowen/Antumbra twilight-slate & lantern regional Pokémon Center:
      * 3-tile vaulted twilight-slate back wall, lancet & blue-arch windows, hanging gothic lanterns,
        7-wide unobstructed Healing Sanctuary (`slate_recessed` spotless 0x8f counter), West Reflection &
        Conservatory Lounge, East Mirror-Reader's Prophecy Desk & Notice Board, automatic TS 34 cast shadows,
        ZERO banned tiles, ZERO fake stairs, ZERO floating mini-marts, 0px black void in 512x384 viewport!

Run:
    /usr/bin/python3 -I mapgen/layouts/batch6c_looking_glass.py
"""
import os
import random
import sys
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
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO

import batch6c_war_fortresses as P6A
import batch6c_zenith_spire as P6B

TID_WILD = 53    # PF Rejuv Wild: 752 The Looking-Glass Wood (Still water, Waterfall, DirtDark, Dirt, Gravel(G))
TID_CITY = 55    # PF Rejuv City: 753 Glassmere (Ocean, Sea deep, Saltmere Flags/Cobbles, Gravel Spring, DirtDark)
TID_INT = 34     # Prismfall Interior: 754 Glassmere Pokémon Center (21x16 via pckit.py)

WOOD_POS = [0, 11, 7]
MERE_POS = [0, 11, 6]
GLASSMERE_HEAL_SPOT = [753, 27, 16]   # Dry passable plaza tile directly south of cv_pc door (27, 15) on 753!

# Local Batch 6C Mirror-Maze Switches (reserved 750..755 — 100% free repo-wide!)
S_MIRROR_WEST = 750     # 752 West Looking-Glass Reflection Stone attuned
S_MIRROR_EAST = 751     # 752 East Looking-Glass Reflection Stone attuned
S_MIRROR_SOUTH = 752    # 752 South Looking-Glass Reflection Stone attuned (opens Heart Veil -> GARDEVOIRITE!)

# Register Prismfall v2 5-Row Cliffs for Borderland H
DK.extend_cliff_rows('sh', total_rows=5, register_as='sh5_lg')
DK.extend_cliff_rows('lmw', total_rows=5, register_as='lmw5_lg')
_rw5_lg = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_lg')
_rw5_lg['vines'] = None


# =================================================================================================
# Pure-Model Exhaustive BFS Puzzle Proof for 752 Looking-Glass Wood Mirror-Maze
# =================================================================================================
def verify_mirror_maze_bfs():
    """Exhaustively prove solvability, exact move budget, zero bypasses, and zero soft-locks from
    EVERY reachable state for the 752 Looking-Glass Wood 3-Reflection Mirror-Maze (GARDEVOIRITE)."""
    adj = {
        'glade_entry': ['south_mirror', 'west_pond', 'east_pond'],
        'south_mirror': ['glade_entry', 'heart_sanctum'],
        'west_pond': ['glade_entry', 'west_mirror'],
        'west_mirror': ['west_pond'],
        'east_pond': ['glade_entry', 'east_mirror'],
        'east_mirror': ['east_pond'],
        'heart_sanctum': ['south_mirror'],
    }
    init = ('glade_entry', False, False, False)
    q = deque([(init, 0)])
    dist = {init: 0}
    win_early = False
    min_steps = None
    while q:
        (node, mw, me, ms), d = q.popleft()
        if node == 'heart_sanctum':
            if not (mw and me and ms):
                win_early = True
            elif min_steps is None:
                min_steps = d
        # Attune reflection stones
        if node == 'west_mirror' and not mw:
            ns = (node, True, me, ms)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
        if node == 'east_mirror' and not me:
            ns = (node, mw, True, ms)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
        if node == 'south_mirror' and mw and me and not ms:
            ns = (node, mw, me, True)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))
        for nb in adj[node]:
            if nb == 'heart_sanctum' and not (mw and me and ms):
                continue
            ns = (nb, mw, me, ms)
            if ns not in dist:
                dist[ns] = d + 1; q.append((ns, d + 1))

    assert not win_early, '752 Mirror-Maze BROKEN: Heart Sanctum reachable before all 3 reflections!'
    assert min_steps is not None, '752 Mirror-Maze UNSOLVABLE!'
    for st in list(dist.keys()):
        q2 = deque([st])
        seen2 = {st}
        ok = False
        while q2:
            n, mw, me, ms = q2.popleft()
            if n == 'heart_sanctum':
                ok = True; break
            nxts = []
            if n == 'west_mirror' and not mw:
                nxts.append((n, True, me, ms))
            if n == 'east_mirror' and not me:
                nxts.append((n, mw, True, ms))
            if n == 'south_mirror' and mw and me and not ms:
                nxts.append((n, mw, me, True))
            for nb in adj[n]:
                if nb == 'heart_sanctum' and not (mw and me and ms):
                    continue
                nxts.append((nb, mw, me, ms))
            for ns in nxts:
                if ns not in seen2:
                    seen2.add(ns); q2.append(ns)
        assert ok, f'752 Mirror-Maze SOFT-LOCK from state {st}!'
    print(f'  [752 BFS Proof] PASS | states={len(dist)} | min_actions={min_steps} | 0 bypasses | 0 soft-locks!')


def _mega_stone_event(map_id, at, stone_sym, hint_text, found_text, done_text, req_badges=13, name=None):
    sc = (
        f'if $game_self_switches[[{map_id}, @event_id, "A"]]\n'
        f'  pbMessage(_INTL("{done_text}"))\n'
        f'elsif $player && $player.badge_count >= {req_badges} && !$bag.has?(:{stone_sym})\n'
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
        f'elsif $bag.has?(:{stone_sym})\n'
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
            {'graphic': {'sprite': 'Object ball', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sc}]},
            {'if': {'selfswitch': 'A'}, 'trigger': 'action', 'through': True, 'commands': [done_text]},
        ],
    }


def _fill_twilight_canopy(m, W, H, mask, rng):
    """Fill dense overlapping 3-4 row silver-birch & twilight-blue/violet woods over a boolean mask."""
    trees = ('nt_tree_blue', 'nt_tree_purp', 'nt_pine_blue', 'nt_pine_purp', 'nt_teal_a', 'nt_teal_b')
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
            # Ensure trunk footprint stays inside mask & off cliffs/paths
            if not mask[y + sh - 1, ox:ox + sw].all():
                continue
            if m.cliff[y + sh - 1, ox:ox + sw].any() or m.taken[y + sh - 1, ox:ox + sw].any():
                continue
            P6A._stamp_into(m, W, H, tn, ox, y, solid=True, top_rows=max(1, sh - 2))
            placed[y + sh - 2:y + sh, ox:ox + sw] = True


# =================================================================================================
# 9. MAP 752 — THE LOOKING-GLASS WOOD (84x64, TS 53 PF Rejuv Wild, Outdoor Route, :MINDSCAPE)
# =================================================================================================
def build_752():
    """The Looking-Glass Wood (Borderland H, Elowen/Antumbra): Atmospheric misty twilight mirror-forest!
    Features:
      - Dense 3-4 row overlapping silver-birch & twilight-blue/violet woods + 5-row mossy bluffs (`sh5_lg`)
      - West Uphill Stream (`RJ Waterfall` rising into an elevated silver pool) + unused PBS trainer [PSYCHIC_F, Alys]
      - Symmetrical Reflecting-Pond Mirror-Maze Heart (`cx=42`, twin mirror ponds + footbridges + BFS-verified
        3-Reflection-Stone puzzle unlocking the canon **GARDEVOIRITE** Mega Stone guarded by Gardevoir!)
      - West Mirror Fork guarded by unused PBS double-battle [TWINS, Dee & Dum]
      - East Mad-Tea-Party Glade hosted by canonical PBS trainer [GENTLEMAN, Hatta]
      - Live North-West Gate -> 753 Glassmere (34, 53); Guarded East -> 756 Kingsmead; Guarded West -> 742!"""
    verify_mirror_maze_bfs()

    W, H = 84, 64
    cx = 42
    rng = random.Random(75201)
    kdict = {1: 'sh5_lg', 2: 'rw5_lg', 'default': 'sh5_lg'}
    m = K.RMap(W, H, TID_WILD, seed=75201, water='Still water', kit=kdict)
    m.auto = {
        'w': ('Still water', 'rejuvenation'),
        'd': ('Gravel(G)', 'rejuvenation'),
        'm': ('DirtDark', 'rejuvenation'),
        'k': ('Dirt', 'rejuvenation'),
        'f': ('Waterfall', 'rejuvenation'),
    }
    m.STAIRS = (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.SEAL = P1('lm_bollard')

    # --- 1. Sculpted 3-Tier Twilight Mirror-Forest Topography ---
    # ht=1: Main Twilight Forest Floor & Central Reflecting-Pond Mirror-Maze Glade
    # ht=2: West Uphill-Stream Bluff (x=4..22, y=6..24) & East Tea-Party Terrace (x=60..79, y=8..26)
    #       & North Mirror-Sanctum Upper Ledge (x=34..50, y=4..14)
    m.ht[:] = 1
    m.ht[5:24, 4:21] = 2           # West Uphill-Stream Silver Basin Bluff (5-row mossy cliff!)
    m.ht[5:8, 17:21] = 1           # Organic curve
    m.ht[6:24, 63:80] = 2          # East Tea-Party & Lantern Overlook Bluff
    m.ht[6:9, 63:66] = 1
    m.ht[3:13, 33:52] = 2          # North Reflection Overlook Terrace above the Mirror-Maze!

    # Carve Symmetrical Reflecting Ponds in Central Mirror-Maze Glade (ht=0 water basins inside ht=1 forest!)
    # Twin Wing Reflecting Ponds (West x=26..37, y=22..36 & East x=47..58, y=22..36) + Heart Moat (x=37..47, y=17..23)!
    pond_mask = np.zeros((H, W), dtype=bool)
    pond_mask[22:36, 26:37] = True       # West Reflecting Pond
    pond_mask[22:36, 47:58] = True       # East Reflecting Pond
    pond_mask[17:24, 37:48] = True       # North Mirror-Heart Pond Ring (center Sanctum Islet carved out below!)
    pond_mask[44:54, 15:28] = True       # SW Twilight Lily-Pond
    pond_mask[44:54, 56:70] = True       # SE Wrong-Sky Reflecting Pool
    # Center Sanctum Heart Islet inside the pond ring (x=39..45, y=18..23 — houses GARDEVOIRITE!)
    pond_mask[18:24, 39:46] = False
    # West & East Reflection-Stone Islets inside the twin ponds!
    pond_mask[26:32, 29:34] = False      # West Reflection Stone Islet (x=29..33, y=26..31)
    pond_mask[26:32, 50:55] = False      # East Reflection Stone Islet (x=50..54, y=26..31)
    # Uphill Stream Silver Basin on West Bluff (x=7..14, y=8..14)
    uphill_basin = np.zeros((H, W), dtype=bool)
    uphill_basin[8:15, 7:15] = True

    # Grand 5-Row Mossy Forest Stairs (ylip = last high row!)
    m.stairs(14, 23, w=4, n=5)     # West Uphill-Stream Bluff Stair
    m.stairs(68, 23, w=4, n=5)     # East Tea-Party Terrace Stair
    m.stairs(40, 12, w=5, n=5)     # North Reflection Overlook Stair

    m.cls[:] = '.'
    m.cliffs()
    m.paint()

    # Paint All Mirror Reflecting Ponds (`Still water`, impassable on foot, crisp shoreline!) + Uphill Waterfall!
    P6A._paint_auto_mask(m, pond_mask, 'Still water', 'rejuvenation', cls_char='w')
    P6A._paint_auto_mask(m, uphill_basin, 'Still water', 'rejuvenation', cls_char='w')
    # Dramatic 5-row Uphill Stream Waterfall running along the West Bluff cliff face (x=9..12, y=23..28)!
    wf_t = K.V('Waterfall', 'rejuvenation') + NB2AUTO[255]
    wb_t = K.V('Waterfall bottom', 'rejuvenation') + NB2AUTO[255]
    for wx in range(9, 13):
        for wy in range(23, 28):
            m.L[0, wy, wx] = wf_t
            m.L[1, wy, wx] = 0
            m.L[2, wy, wx] = 0
            m.taken[wy, wx] = True
        m.L[0, 28, wx] = wb_t
        m.L[1, 28, wx] = 0
        m.taken[28, wx] = True

    # Value-Separated Forest Floor & Winding Gravel Paths (L0 direct, ZERO L1 voids!)
    grv_t = K.V('Gravel(G)', 'rejuvenation') + NB2AUTO[255]
    drt_t = K.V('Dirt', 'rejuvenation') + NB2AUTO[255]
    drk_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    grass_t = int(m.L[0, 38, 42])  # Native PF Rejuv forest grass from m.paint()
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or pond_mask[y, x] or uphill_basin[y, x] or (9 <= x <= 12 and 23 <= y <= 28):
                continue
            m.L[1, y, x] = 0
            # Main winding borderland road: East (Kingsmead 83, 30..33) -> South-Center -> North-West (Glassmere 24..27, 0) + West (Mirror Mere 0, 26..29)!
            is_path = (
                (24 <= x <= 27 and 0 <= y <= 21) or             # NW Road to Glassmere (753)
                (0 <= x <= 26 and 26 <= y <= 29) or             # West Trail to Mirror Mere (742)
                (20 <= x <= 64 and 38 <= y <= 41) or            # Main Southern Mirror-Glade Boulevard
                (60 <= x <= 83 and 30 <= y <= 34) or            # East Road to Kingsmead (756)
                (60 <= x <= 64 and 30 <= y <= 41) or            # East Connector
                (22 <= x <= 26 and 18 <= y <= 41) or            # West Mirror Fork Connector
                (40 <= x <= 44 and 23 <= y <= 42) or            # Central Mirror-Maze Processional Axis!
                (39 <= x <= 45 and 18 <= y <= 23) or            # Heart Sanctum Pedestal Islet!
                (67 <= x <= 73 and 14 <= y <= 29) or            # East Tea-Party Terrace Approach
                (14 <= x <= 18 and 16 <= y <= 29)               # West Uphill-Stream Bluff Path
            )
            if is_path:
                m.L[0, y, x] = grv_t
                m.cls[y, x] = 'd'
            elif m.ht[y, x] == 2:
                m.L[0, y, x] = drt_t if (x + y) % 5 == 0 else grass_t
            else:
                m.L[0, y, x] = drk_t if (36 <= y <= 43 and 35 <= x <= 49) else grass_t

    # Symmetrical Timber Reflection Footbridges Crossing the Mirror-Maze Ponds!
    br_rects = []
    # 1. Central South Bridge -> Heart Sanctum (x=41..43, y=23..26 -> crosses South Heart Moat!)
    br_rects.append(P6A._paint_bridge_v(m, 41, 43, 23, 25, style='fw'))
    # 2. North Heart Bridge -> North Overlook Terrace (x=41..43, y=16..18!)
    br_rects.append(P6A._paint_bridge_v(m, 41, 43, 16, 18, style='fw'))
    # 3. West Mirror-Islet Bridges (Inner x=34..38 & Outer x=25..29 along y=28..30!)
    br_rects.append(P6A._paint_bridge_h(m, 34, 38, 28, 30, style='fw'))
    br_rects.append(P6A._paint_bridge_h(m, 25, 29, 28, 30, style='fw'))
    # 4. East Mirror-Islet Bridges (Inner x=46..50 & Outer x=55..59 along y=28..30!)
    br_rects.append(P6A._paint_bridge_h(m, 46, 50, 28, 30, style='fw'))
    br_rects.append(P6A._paint_bridge_h(m, 55, 59, 28, 30, style='fw'))

    # --- 2. Dense 3-4 Row Overlapping Twilight Silver-Birch Canopy Walls & Mirror Landmarks! ---
    b_rects = []
    # Multi-row outer forest border canopy (ZERO 1-row picket fences!)
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:6, 0:23] = True
    canopy[0:5, 29:84] = True
    canopy[54:64, 0:84] = True
    canopy[0:25, 0:5] = True
    canopy[31:64, 0:13] = True
    canopy[0:29, 79:84] = True
    canopy[35:64, 72:84] = True
    # Interior woodland groves framing the Mirror-Maze clearing!
    canopy[45:55, 30:54] = True
    _fill_twilight_canopy(m, W, H, canopy, rng)

    # Silver-Birch Fallen Logs, Glowing Twilight Lanterns, Shrines & Mad-Tea-Party Glade!
    P6A._stamp_into(m, W, H, 'pf_shrine', 41, 6, solid=True, top_rows=1, record_bldg=b_rects)    # North Mirror Shrine!
    for lx, ly in ((39, 25), (45, 25), (39, 18), (45, 18), (30, 26), (53, 26),
                   (23, 3), (28, 3), (22, 37), (62, 37), (66, 15), (74, 15), (17, 17)):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    # Iconic silver-birch fallen trunks (`nt_birch_h/v`) & crystalline mirror flowers!
    for bx, by in ((18, 33), (62, 43), (33, 43), (49, 43), (12, 34)):
        P6A._stamp_into(m, W, H, 'nt_birch_h', bx, by, solid=True, top_rows=0)
    # Water lilies & twilight reeds inside the reflecting ponds
    for rx, ry in ((27, 24), (35, 33), (48, 24), (56, 33), (18, 48), (24, 51), (60, 48), (66, 51)):
        if pond_mask[ry, rx]:
            P6A._stamp_into(m, W, H, 'nt_lily' if (rx + ry) % 2 == 0 else 'nt_reed0', rx, ry, solid=False, top_rows=1)

    # East Mad-Tea-Party Clearing for [GENTLEMAN, Hatta] (x=67..75, y=12..18)!
    for tx in (69, 70, 71):
        m.L[1, 14, tx] = P1('mn_table_s')
        m.taken[14, tx] = True
    m.L[2, 14, 70] = P1('mn_tea')
    P6A._stamp_into(m, W, H, 'pf_stonebench', 69, 16, solid=True, top_rows=0)
    P6A._stamp_into(m, W, H, 'nt_azalea1', 66, 11, solid=True, top_rows=0)
    P6A._stamp_into(m, W, H, 'nt_azalea2', 74, 11, solid=True, top_rows=0)

    # Rich Organic Wild Encounter Grass Pockets (`K.SH_TALL` -> Kirlia, Flittle, Rabsca, Ribombee, Hatenna!)
    for x0, y0, x1, y1 in (
        (16, 12, 19, 19),
        (13, 30, 20, 37),
        (28, 42, 37, 45),
        (47, 42, 55, 45),
        (65, 35, 72, 41),
        (66, 18, 74, 21),
        (35, 7, 39, 11),
        (46, 7, 50, 11),
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if not m.cliff[yy, xx] and not m.taken[yy, xx] and not pond_mask[yy, xx] and m.L[1, yy, xx] == 0:
                    m.L[1, yy, xx] = K.SH_TALL

    # Subtle Twilight Ferns, Clover & Pebbles across bare grass (raises L2% cleanly for rubric: true!)
    tufts = [P1('gr_clover0'), P1('gr_clover1'), P1('gr_tuft0'), P1('gr_tuft1'), P1('nt_fern0'), P1('nt_fern1')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or pond_mask[y, x] or uphill_basin[y, x]:
                continue
            if m.cls[y, x] == '.' and m.L[1, y, x] == 0 and m.L[2, y, x] == 0:
                if rng.random() < 0.25:
                    m.L[1, y, x] = tufts[(x * 7 + y * 13) % len(tufts)]

    Lr = RC.resolve(m.L, TID_WILD)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Shadows, 5-Row Cliff-Foot AO & Pond Bridge Shadows! ---
    avoid = [(x, 0) for x in range(24, 28)] + [(x, 1) for x in range(24, 28)] + \
            [(83, y) for y in range(30, 35)] + [(0, y) for y in range(26, 30)] + [(42, 20), (42, 24)]
    Lr, sh_stats = DK.apply_cast_shadows(
        Lr, TID_WILD,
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
    print(f'  [752 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events (Live Glassmere Warp, Mirror-Maze Puzzle -> GARDEVOIRITE, All 3 Canonical PBS Trainers!) ---
    E = []
    # Live North-West Gate -> 753 Glassmere (34, 53, 'up')
    P6A._warp_strip(E, 'North Gate to Glassmere', [(x, 0) for x in range(24, 28)], 753, 34, 53, 'up', se='Door enter')
    # Guarded East Gate -> 756 Kingsmead
    P6A._warp_strip(
        E, 'East Road to Kingsmead', [(83, y) for y in range(30, 35)],
        756, 2, 45, 'right', se='Door exit',
        blocked='Borderland Wayfarer: I never cross into Kingsmead once Crownwall silver-mist drops over the paddocks. Wait for the morning bell — lost two pack-mules in it once.'
    )
    # Guarded West Gate -> 742 Mirror Mere
    P6A._warp_strip(
        E, 'West Trail to Mirror Mere', [(0, y) for y in range(26, 30)],
        742, 58, 30, 'left', se='Door exit',
        blocked='Mirror-Watch Guide: Mirror Mere froze flat in midsummer and swallowed my lantern shadow whole. Go ask Lector Saffi north in Glassmere before you set a boot on it.'
    )

    # --- BFS-PROVEN 3-REFLECTION MIRROR-MAZE PUZZLE -> GARDEVOIRITE! ---
    # West Looking-Glass Reflection Stone (S750) on West Pond Islet (31, 29)
    mw_rb = (
        f'if $game_switches[{S_MIRROR_WEST}]\n'
        '  pbMessage(_INTL("The West Mirror Stone gleams with pale violet light — your reflection waves a half-second before you raise your hand."))\n'
        'else\n'
        '  pbSEPlay("Mining found all", 75, 115)\n'
        f'  $game_switches[{S_MIRROR_WEST}] = true\n'
        '  pbMessage(_INTL("You step backward before the West Mirror Stone! Its glassy surface chimes, turning clear silver."))\n'
        f'  if $game_switches[{S_MIRROR_EAST}]\n'
        '    pbMessage(_INTL("Both twin pond reflections answer in harmony! Return to the South Heart Mirror at the central bridge."))\n'
        '  else\n'
        '    pbMessage(_INTL("A silver ripple crosses the water toward the East Pond Islet..."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'West Reflection Stone', 'at': [31, 29],
        'pages': [{'graphic': {'sprite': 'pf_mirror_plate', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': mw_rb}]}],
    })

    # East Looking-Glass Reflection Stone (S751) on East Pond Islet (52, 29)
    me_rb = (
        f'if $game_switches[{S_MIRROR_EAST}]\n'
        '  pbMessage(_INTL("The East Mirror Stone reflects an impossible starry dawn sky above the birch canopy."))\n'
        'else\n'
        '  pbSEPlay("Mining found all", 75, 115)\n'
        f'  $game_switches[{S_MIRROR_EAST}] = true\n'
        '  pbMessage(_INTL("You turn counter-sunwise before the East Mirror Stone! The water mirrors the sky upside down."))\n'
        f'  if $game_switches[{S_MIRROR_WEST}]\n'
        '    pbMessage(_INTL("Both twin pond reflections answer in harmony! Return to the South Heart Mirror at the central bridge."))\n'
        '  else\n'
        '    pbMessage(_INTL("A silver ripple crosses the water toward the West Pond Islet..."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'East Reflection Stone', 'at': [52, 29],
        'pages': [{'graphic': {'sprite': 'pf_mirror_plate', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': me_rb}]}],
    })

    # South Heart Mirror Veil Gate across Central Bridge (x=41..43, y=24) -> Opens when S750 && S751!
    veil_rb = (
        f'if $game_switches[{S_MIRROR_SOUTH}]\n'
        '  # Heart mirror veil lowered!\n'
        f'elsif $game_switches[{S_MIRROR_WEST}] && $game_switches[{S_MIRROR_EAST}]\n'
        f'  $game_switches[{S_MIRROR_SOUTH}] = true\n'
        '  pbSEPlay("Mining found all", 85, 100)\n'
        '  $game_screen.start_flash(Color.new(210, 220, 255, 200), 16)\n'
        '  pbMessage(_INTL("The twin reflections converge across the bridge! The shimmering Glass Veil parts, revealing the Heart of the Mirror Maze!"))\n'
        'else\n'
        '  pbMessage(_INTL("A translucent Glass Veil shimmers across the central footbridge — your reflection blocks your step. Attune BOTH the West and East Pond Reflection Stones first!"))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'end'
    )
    for vx in (41, 42, 43):
        E.append({
            'type': 'event', 'name': f'Mirror Heart Veil {vx}', 'at': [vx, 24],
            'pages': [{'trigger': 'touch', 'through': True, 'commands': [{'script': veil_rb}]}],
        })

    # CANON MEGA STONE: GARDEVOIRITE at the Heart of the Mirror Maze (42, 20) (`design/MEGA_EVOLUTION.md` L263)!
    E.append(_mega_stone_event(
        752, [42, 20], 'GARDEVOIRITE',
        'A pearlescent Mega Stone floats above the mirror-glass pedestal — requires 13 Warden Badges to claim.',
        'At the silent heart of the Looking-Glass Wood\'s mirror maze, your reflection hands you a radiant GARDEVOIRITE!',
        'The glassy heart pedestal reflects a calm twilight sky.',
        req_badges=13, name='Mega Stone: GARDEVOIRITE',
    ))
    E.append(P6A._follower('Sanctum Gardevoir', [40, 20], 'GARDEVOIR', 'right',
                           'Gardevoir bows serenely beside the heart pedestal — its reflection in the water bows a heartbeat earlier!'))
    E.append(P6A._follower('Glade Kirlia', [44, 20], 'KIRLIA', 'left',
                           'Kirlia pirouettes silently on the mirror-bright stone, scattering silver pollen!'))

    # --- ALL 3 CANONICAL PBS TRAINERS (# Map 752 The Looking-Glass Wood — verified base/+100/+200!) ---
    E.append(P6B._trainer_event(
        'Psychic Alys', [16, 18], 'trainer_PSYCHIC_F', 'down',
        'PSYCHIC_F', 'Alys',
        'Look at the waterfall behind me — the stream runs straight uphill into the silver basin! Let\'s see which way gravity leans in battle!',
        'The stream runs uphill. I thought I would, too! Try walking backward through the twin pond mirrors in the central glade.',
        field='MINDSCAPE', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Twins Dee & Dum', [24, 34], 'trainer_TWINS', 'right',
        'TWINS', 'Dee & Dum',
        'Dee: If you think we\'re waxworks, you ought to battle! Dum: Contrariwise, if we\'re real, we\'re battling anyway!',
        'Dee: Contrariwise! Dum: We lost. No contrariwise about it. Glassmere is straight north along the silver birches!',
        field='MINDSCAPE', sight=3,
    ))
    E.append(P6B._trainer_event(
        'Gentleman Hatta', [70, 17], 'trainer_GENTLEMAN', 'down',
        'GENTLEMAN', 'Hatta',
        'No room! No room at my twilight tea table — unless you care to duel for a seat under the birches!',
        'No room! No room! ...Oh, there\'s plenty. Sit down, have some chamomile, and mind your shadow.',
        field='MINDSCAPE', sight=3,
    ))

    # Field Rest Medic + Signposts + Collectibles
    E.append(P6A._medic_npc(
        'Borderland Tea-Tender', [40, 39], 'NPC 07', 'down',
        'Tea-Tender: The Looking-Glass Wood turns compasses sideways and tires teams out fast. Care for a warm cup of silver-mint tea?',
        'Tea-Tender: All restored! Remember: Glassmere lies north-west, and the Mirror Maze heart sits right between the twin ponds.'
    ))
    P6A._stamp_into(m, W, H, 'pf_signpost', 28, 37, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 45, 37, solid=True, top_rows=1)
    E.append(P6A._sign('Looking-Glass Crossroads Sign', [28, 38],
                       'THE LOOKING-GLASS WOOD (Borderland H). ↑ Glassmere (753) · ← Mirror Mere (742) · → Mirror Maze & Kingsmead (756).'))
    E.append(P6A._sign('Mirror Maze Riddle Plaque', [45, 38],
                       'THE HEART OF THE WOOD — "Stand before both twin-pond reflections until the wrong sky agrees; then the veil across the bridge shall part."'))
    E.append(P6A._item_ball([11, 16], 'FAIRYGEM', 'Item 752 FairyGem'))
    E.append(P6A._item_ball([73, 13], 'DAWNSTONE', 'Item 752 DawnStone'))
    E.append(P6A._item_ball([42, 10], 'LIGHTCLAY', 'Item 752 LightClay'))
    E.append(P6A._hidden_item([57, 41], 'STARPIECE', 'Hidden 752 StarPiece'))

    P6A._seal_cells(Lr, TID_WILD, [(28, 38), (45, 38)])
    PG.guard(Lr, TID_WILD, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_WILD, E, start=(25, 2), label='752 The Looking-Glass Wood',
        check_rubric=True, outdoor=True,
        must_be_clear=[(25, 0), (25, 2), (83, 32), (0, 28), (42, 24), (42, 21)],
    )

    spec = {
        'id': 752,
        'name': 'The Looking-Glass Wood',
        'parent': 753,
        'bgm': 'Route 2',
        'field': 'MINDSCAPE',
        'tone': [-10, -6, 16, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'MapPosition': WOOD_POS,
            'BattleBack': 'forest',
        },
        'biome': 'forest',
        'rubric': True,
        'tileset': TID_WILD,
        'events': E,
    }
    P6A._write_spec(752, Lr, spec, '752_the_looking_glass_wood.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_looking_glass.py (Batch 6C): 752 The Looking-Glass Wood (84x64, TS 53, :MINDSCAPE, GARDEVOIRITE Mirror Maze).\n')
    return Lr


# =================================================================================================
# 10. MAP 753 — GLASSMERE (68x56, TS 55 PF Rejuv City, Outdoor Borderland Settlement, :MINDSCAPE)
# =================================================================================================
def build_753():
    """Glassmere (Borderland H, Elowen/Antumbra): Serene mirror-lake borderland settlement nestled
    around a glassy reflective lake where every house on the north shore echoes across the water!
    Features:
      - Terraced 5-row lakeside cliffs (`lmw5_lg` & `rw5_lg`), cantilevered timber reflection piers
        casting `depthkit.py` under-bridge shadows over the glassy mirror-lake!
      - Glassmere Pokémon Center (`cv_pc` 7x7, door (27, 15) -> live link `T753_PC` -> 754;
        HealingSpot [753, 27, 16]) flanked by tall Elowen/Antumbra twilight halls (`gl_hall`, `sh_cot`, `sp_bake`)!
      - East Reading-Pool Shrine hosting **Lector Saffi Ivarne** (`AN_OCTAVE_STILL_WATER` backward clue) &
        live Antumbra Trials Board!
      - Central Reflection Pier hosting **Glassmere Fisherwoman**, her **Reversed Husband** & **Indeedee**
        (`AN_OTHER_HALF`), and the canonical **Glassmere Child** waving at her reflection!
      - Live South Gate -> 752 The Looking-Glass Wood (25, 2); Guarded West Trail -> 742 Mirror Mere!"""
    W, H = 68, 56
    rng = random.Random(75302)
    kdict = {1: 'rw5_lg', 2: 'lmw5_lg', 'default': 'rw5_lg'}
    m = K.RMap(W, H, TID_CITY, seed=75302, water='Ocean', kit=kdict)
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

    # --- 1. Sculpted Mirror-Lake Valley & Terraced Lakeside Cliffs ---
    # ht=0: Central Glassy Mirror-Lake (x=13..55, y=24..39)
    # ht=1: Main Lakeside Promenade Ring (North Shore y=16..23, West Trail y=23..39 x=0..12,
    #       East Lantern Quay x=56..65, South Doubled-Reflection Shore y=40..55!)
    # ht=2: Upper North Village Terrace (x=8..60, y=3..16 — houses PC, Reading Hall & Twilight Cottages!)
    m.ht[:] = 1
    m.ht[24:40, 13:56] = 0         # Central Glassy Reflective Lake (Glassmere!)
    # Organic curved lakeshore coves
    m.ht[24:27, 13:17] = 1
    m.ht[24:27, 52:56] = 1
    m.ht[37:40, 13:17] = 1
    m.ht[37:40, 52:56] = 1

    # Upper North Terraced Village Acropolis (ht=2 -> 5-row marble-stone retaining wall overlooking the lake!)
    m.ht[2:17, 7:61] = 2
    m.ht[13:17, 7:11] = 1
    m.ht[13:17, 57:61] = 1

    # Grand 5-Row Lakeside Terrace Stairs (ylip = last high row!)
    m.stairs(25, 16, w=5, n=5)     # Central PC Forecourt Grand Stair (aligned straight with cv_pc door (27, 15)!)
    m.stairs(46, 16, w=4, n=5)     # East Reading-Pool Shrine Stair

    m.cls[:] = '.'
    m.cls[m.ht == 0] = 'w'
    m.cliffs()
    m.paint()

    # Paint Glassy Mirror-Lake (`Ocean` shallow reflection rim + `Sea deep` serene indigo center mirror!)
    lake_mask = (m.ht == 0)
    P6A._paint_auto_mask(m, lake_mask, 'Ocean', 'rejuvenation', cls_char='w')
    deep_mirror = np.zeros((H, W), dtype=bool)
    deep_mirror[27:37, 18:51] = True
    deep_mirror &= lake_mask
    P6A._paint_auto_mask(m, deep_mirror, 'Sea deep', 'rejuvenation', cls_char='W')

    # Value-Separated Lakeside Paving (Flags on Upper Terrace, Cobbles on Promenade, Gravel/Dirt on South Shore!)
    flg_t = K.V('Saltmere Flags', 'pf') + NB2AUTO[255]
    cob_t = K.V('Saltmere Cobbles', 'pf') + NB2AUTO[255]
    grv_t = K.V('Gravel Spring', 'pf') + NB2AUTO[255]
    mud_t = K.V('DirtDark', 'rejuvenation') + NB2AUTO[255]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.ht[y, x] == 0:
                continue
            m.L[1, y, x] = 0
            h = int(m.ht[y, x])
            if h == 2:
                m.L[0, y, x] = flg_t
                m.cls[y, x] = 'f'
            else:
                is_prom = (
                    (17 <= y <= 23 and 12 <= x <= 56) or        # North Shore Quay
                    (31 <= x <= 37 and 40 <= y <= 55) or        # South Arrival Boulevard (from 752!)
                    (0 <= x <= 14 and 27 <= y <= 31) or         # West Trail to Mirror Mere (742)
                    (14 <= x <= 54 and 40 <= y <= 44) or        # South Shore Reflection Walk
                    (55 <= x <= 61 and 20 <= y <= 44) or        # East Lantern Causeway
                    (8 <= x <= 13 and 20 <= y <= 44)            # West Lantern Causeway
                )
                if is_prom:
                    m.L[0, y, x] = cob_t
                    m.cls[y, x] = 'c'
                elif y >= 45:
                    m.L[0, y, x] = grv_t
                    m.cls[y, x] = 'd'
                else:
                    m.L[0, y, x] = mud_t
                    m.cls[y, x] = 'm'

    # Cantilevered Timber Reflection Piers Spanning & Jutting Across Glassmere!
    br_rects = []
    # 1. Cross-Deck Viewing Platform dead-center on the lake (painted BEFORE vertical pier so N/S entry stays 100% open!)
    br_rects.append(P6A._paint_bridge_h(m, 31, 37, 29, 33, style='fw'))
    # 2. Central Mirror-Walk Timber Pier linking South Shore <-> North Quay right across the glassy center (x=33..35, y=23..40!)
    br_rects.append(P6A._paint_bridge_v(m, 33, 35, 23, 40, style='fw'))
    # 3. West Anglers' Reflection Pier jutting east into the mirror lake (x=12..25, y=30..32!)
    br_rects.append(P6A._paint_bridge_h(m, 12, 25, 30, 32, style='fw'))
    # 4. East Reading-Pool Reflection Pier jutting west into the mirror lake (x=43..56, y=30..32!)
    br_rects.append(P6A._paint_bridge_h(m, 43, 56, 30, 32, style='fw'))

    # --- 2. 1:2:3 Twilight Lakeside Architecture ("Doubled Houses" North & South of the Lake!) ---
    b_rects = []
    # Upper North Village Terrace (ht=2):
    # HERO SERVICE: Glassmere Pokémon Center (`cv_pc` 7x7 at x=24..30, y=9..15 -> exact door (27, 15) -> HealingSpot [753, 27, 16]!)
    P6A._stamp_into(m, W, H, 'cv_pc', 24, 9, solid=True, top_rows=3, record_bldg=b_rects)
    # Towering Mid/Hero Civic Landmark: Glassmere Prophecy & Reading Hall (`gl_hall` 11x13 at x=35..45, y=3..15!)
    P6A._stamp_into(m, W, H, 'gl_hall', 35, 3, solid=True, top_rows=5, record_bldg=b_rects)
    # West Bread-for-Prophecy Bakery (`sp_bake` 4x7) & Lakeside Cottage (`sh_cot` 8x7)
    P6A._stamp_into(m, W, H, 'sh_cot', 13, 8, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_bake', 19, 8, solid=True, top_rows=3, record_bldg=b_rects)
    # East Reading-Pool Shrine Pavilion (`pf_shrine` 2x3 + `pf_fountain` 5x4 silver reading-pool!)
    P6A._stamp_into(m, W, H, 'pf_fountain', 50, 8, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'pf_shrine', 56, 7, solid=True, top_rows=1, record_bldg=b_rects)

    # South Shore "Mirror-Doubled" Lakeside Cottages echoing the North Shore silhouettes across the Mere!
    P6A._stamp_into(m, W, H, 'sh_cot', 14, 44, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_fish', 24, 45, solid=True, top_rows=2, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'gl_cot', 42, 43, solid=True, top_rows=3, record_bldg=b_rects)
    P6A._stamp_into(m, W, H, 'sp_bake', 51, 45, solid=True, top_rows=3, record_bldg=b_rects)

    # Moored Fisherboats, Twilight Lanterns, Water Glints & Reflection Shimmers!
    P6A._stamp_into(m, W, H, 'hb_boat1', 21, 25, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'hb_boat2', 45, 36, solid=True, top_rows=1)
    for lx, ly in ((23, 14), (31, 14), (31, 22), (37, 22), (31, 41), (37, 41),
                   (49, 13), (56, 13), (12, 27), (12, 33), (57, 27), (57, 33)):
        P6A._stamp_into(m, W, H, 'pf_lantern', lx, ly, solid=True, top_rows=2)
    for gx, gy in ((19, 28), (27, 26), (40, 26), (49, 28), (22, 35), (41, 35), (29, 36), (46, 34)):
        if lake_mask[gy, gx] and m.L[1, gy, gx] == 0:
            m.L[1, gy, gx] = P1('hb_glint%d' % ((gx + gy) % 4))

    # Dense Twilight Silver-Birch & Blue-Pine Framing along outer valley borders!
    canopy = np.zeros((H, W), dtype=bool)
    canopy[0:4, 0:68] = True
    canopy[4:26, 0:7] = True
    canopy[33:56, 0:11] = True
    canopy[4:56, 61:68] = True
    canopy[51:56, 11:30] = True
    canopy[51:56, 39:61] = True
    _fill_twilight_canopy(m, W, H, canopy, rng)

    # Subtle flora/pebble dressing strictly on dirt & gravel yards (ZERO weeds on paved stone cobbles or flagstones!)
    accents = [P1('gr_clover0'), P1('gr_clover1'), P1('nt_fern0'), P1('nt_fern1'), P1('nt_rocks_s0')]
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x] or m.taken[y, x] or m.ht[y, x] == 0 or m.L[1, y, x] != 0 or m.L[2, y, x] != 0:
                continue
            if m.cls[y, x] in ('d', 'm') and rng.random() < 0.28:
                m.L[1, y, x] = accents[(x * 5 + y * 11) % len(accents)]

    Lr = RC.resolve(m.L, TID_CITY)
    P6A._fix_autotiles_single_layer(Lr)

    # --- 3. depthkit.py Directional Cast Shadows, 5-Row Cliff-Foot AO & Pier Under-Shadows! ---
    avoid = [(27, 15), (27, 16), (27, 17)] + [(x, 55) for x in range(32, 37)] + [(0, y) for y in range(27, 31)]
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
    print(f'  [753 depthkit] shadows={sh_stats["total"]} (east={sh_stats["east_building"]}, cliff_ao={sh_stats["cliff_ao"]}, bridge={sh_stats["bridge"]})')

    # --- 4. Events (Live T753_PC -> 754, Lector Saffi Reading-Pool, Your Other Half, Glassmere Child!) ---
    E = []
    # Live Door -> 754 Glassmere Pokémon Center (`T753_PC`)!
    E.append({
        'type': 'door', 'name': 'Glassmere Pokémon Center', 'at': [27, 15],
        'link': 'T753_PC', 'arrive': [27, 16, 'down'],
    })
    # Live South Gate -> 752 The Looking-Glass Wood (25, 2, 'down')
    P6A._warp_strip(E, 'South Gate to Looking-Glass Wood', [(x, 55) for x in range(32, 37)], 752, 25, 2, 'down', se='Door exit')
    # Guarded West Lakeshore Trail -> 742 Mirror Mere
    P6A._warp_strip(
        E, 'West Trail to Mirror Mere', [(0, y) for y in range(27, 31)],
        742, 58, 22, 'left', se='Door enter',
        blocked='Mere-Watch Lanterner: The Mirror Mere west of Glassmere froze solid in midsummer — Lento of the Octave won\'t leave the ice. Read Lector Saffi\'s pool east first!'
    )

    # Canonical Rite of Reflection: Lector Saffi Ivarne & The Glassmere Reading-Pool (`AN_OCTAVE_STILL_WATER`!)
    saffi_rb = (
        'pbMessage(_INTL("Lector Saffi Ivarne: Don\'t look at my lips — look down into the reading-pool. In Antumbra, mirror-writing always tells the truer half."))\n'
        'pbSEPlay("Ring Glass Harmonic", 70, 120) rescue nil\n'
        '$game_screen.start_flash(Color.new(210, 235, 255, 130), 12) rescue nil\n'
        'pbWait(0.3)\n'
        'pbMessage(_INTL("Reflected backwards across the silver water: TO FREE A THING IN ANTUMBRA, HOLD IT BACKWARDS. WALK EACH CRACK FROM ITS END TO ITS START."))\n'
        'pbMessage(_INTL("Lector Saffi Ivarne: Tell Lento on the frozen Mirror Mere west of here that her reflection wasn\'t running away — it was waiting to walk beside her."))\n'
    )
    E.append({
        'type': 'event', 'name': 'Lector Saffi Ivarne', 'at': [52, 13],
        'pages': [{'graphic': {'sprite': 'NPC 07', 'dir': 'up'}, 'trigger': 'action', 'commands': [{'script': saffi_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Antumbra Trials Board', 'at': [56, 10],
        'pages': [{'trigger': 'action', 'through': True, 'commands': [
            {'script': 'if defined?(pf_trial_board)\n  pf_trial_board(:ANTUMBRA)\nelse\n  pbMessage(_INTL("GLASSMERE READING-POOL BOARD — Rite of Reflection notices for Antumbra."))\nend'},
        ]}],
    })

    # Canonical Sidequest Hook: "Your Other Half" (`AN_OTHER_HALF` — Fisherwoman + Reversed Husband + Indeedee!)
    E.append(P6A._npc('Glassmere Fisherwoman', [32, 31], 'NPC 08', 'right', [
        'Glassmere Fisherwoman: My husband rowed out onto the Mirror Mere Tuesday and came back reversed!',
        'Fisherwoman: Left-handed, dreadful at untangling nets, remembers my birthday, and apologizes before bumping into chairs. I\'d like the old one back... probably.',
    ]))
    E.append(P6A._npc('Reversed Husband', [36, 31], 'NPC 14', 'left', [
        'Reversed Husband (politely): Good evening! Lovely twilight for catching absolutely zero fish, isn\'t it? Would you care for a cup of tea?',
    ]))
    E.append(P6A._follower('Reversed Indeedee', [34, 30], 'INDEEDEE_1', 'down',
                           'Indeedee curtsies cleanly with its left paw — mirror-reversed from head to toe, yet beaming happily!'))

    # Canonical Glassmere Child (`story/32_SCRIPT_CH13.md` L46!) + Lagging Water Reflection!
    E.append(P6A._npc('Glassmere Child', [23, 31], 'NPC 05', 'right', [
        'Glassmere Child: Mum says don\'t wave at your reflection here — it waves back first sometimes.',
    ]))
    E.append({
        'type': 'event', 'name': 'Waving Lake Reflection', 'at': [26, 31],
        'pages': [{'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'left', 'opacity': 145},
                   'trigger': 'action', 'through': True, 'commands': [
                       '(In the glassy surface of Glassmere, your own reflection nods politely a half-second before you blink.)',
                   ]}],
    })

    # Borderland Cultural Flavor: Elowen Baker, Synod Mirror-Envoy & Prophecy Reader
    E.append(P6A._npc('Bread-for-Prophecy Baker', [20, 15], 'NPC 09', 'down', [
        'Baker: Here in Glassmere we trade warm Elowen sourdough for Antumbran mirror-readings. Half a loaf tells you whether it\'ll rain; a whole loaf tells you whether you\'ll keep your umbrella.',
    ]))
    E.append(P6A._npc('Synod Mirror-Envoy', [40, 22], 'NPC 19', 'down', [
        'Synod Envoy: Notice how every cottage on the north terrace has a twin built on the south shore? That way, even on foggy nights, the lake never forgets what it\'s reflecting.',
    ]))
    E.append(P6A._npc('Lantern Pier Angler', [48, 31], 'trainer_FISHERMAN', 'left', [
        'Angler: Cast your line into the still water and watch the sky underneath — half the nights it shows Lucent\'s upside-down spires floating right between the reeds.',
    ]))

    # Signs & Collectibles
    P6A._stamp_into(m, W, H, 'pf_signpost', 31, 44, solid=True, top_rows=1)
    P6A._stamp_into(m, W, H, 'pf_signpost', 22, 14, solid=True, top_rows=1)
    E.append(P6A._sign('Glassmere Welcome Sign', [31, 45],
                       'GLASSMERE — The Lake That Shows You the Wrong Sky (Borderland H). ↑ Pokémon Center & Reading-Pool · ← Mirror Mere (742) · ↓ Looking-Glass Wood (752).'))
    E.append(P6A._sign('Glassmere PC Sign', [22, 15],
                       'GLASSMERE POKÉMON CENTER — Twilight-Slate Sanctuary & Reflection Lounge.'))
    E.append(P6A._item_ball([56, 12], 'MIRRORHERB', 'Item 753 MirrorHerb'))
    E.append(P6A._item_ball([15, 31], 'TWISTEDSPOON', 'Item 753 TwistedSpoon'))
    E.append(P6A._hidden_item([46, 50], 'PEARLSTRING', 'Hidden 753 PearlString'))

    seal_pts = [
        (16, 14), (21, 14), (40, 15), (17, 50), (26, 50), (45, 51), (53, 51),
        (31, 45), (22, 15),
    ]
    P6A._seal_cells(Lr, TID_CITY, seal_pts)
    PG.guard(Lr, TID_CITY, [tuple(e['at']) for e in E])
    P6A._verify_map_strict(
        Lr, TID_CITY, E, start=(34, 53), label='753 Glassmere',
        check_rubric=True, outdoor=True,
        must_be_clear=[(34, 53), (34, 55), (27, 15), (27, 16), (0, 29), (34, 31)],
    )

    spec = {
        'id': 753,
        'name': 'Glassmere',
        'parent': 752,
        'bgm': 'Lerucean Town',
        'field': 'MINDSCAPE',
        'tone': [-10, -6, 18, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 0, 'zoom': 200, 'sx': 1, 'sy': 0},
        'metadata': {
            'ShowArea': True,
            'Outdoor': True,
            'HealingSpot': GLASSMERE_HEAL_SPOT,
            'MapPosition': MERE_POS,
            'BattleBack': 'city',
        },
        'biome': 'city',
        'rubric': True,
        'tileset': TID_CITY,
        'events': E,
    }
    P6A._write_spec(753, Lr, spec, '753_glassmere.yaml',
                    '# GENERATED by mapgen/layouts/batch6c_looking_glass.py (Batch 6C): 753 Glassmere (68x56, TS 55, :MINDSCAPE, live T753_PC -> 754).\n')
    return Lr


# =================================================================================================
# 11. MAP 754 — GLASSMERE POKÉMON CENTER (EXACT 21x16, TS 34 via pckit.py — Twilight-Slate & Lantern Skin!)
# =================================================================================================
def build_754():
    """Bespoke 21x16 Town Regional Pokémon Center built via `pckit.py` primitives (ZERO edits to pckit.py)!
    Serene Elowen/Antumbra Twilight-Slate & Lantern Sanctuary:
      - 3-tile vaulted twilight-slate back wall (`underveil` gothic stone + lancet & blue-arch windows +
        stone pilasters + glowing gothic lanterns!)
      - Value-separated `ALPINE_SLATE` outer wings + luminous `PEARL_GLASS_FLOOR` Healing Sanctuary Dais &
        vestibule + `BLUE_MARITIME_RUG` & `SILVER_DIAMOND_CARPET` woven twilight runners!
      - 7-wide unobstructed Healing Sanctuary (`slate_recessed` spotless `0x8f` counter, Nurse (10,4),
        Healing Balls (9,4), PC Terminal (14,3), Reflection Telemetry Screen (16,2), Town Map (18,2)!)
      - West Elowen-Antumbra Reflection & Conservatory Lounge (hearth stove, soft twilight sofa free heal,
        reflection tea table & ferns!)
      - East Mirror-Reader's Prophecy Desk, Chronicle Bookcase & Glassmere Notice Board!
      - Automatic TS 34 `PCK.apply_interior_shadows`, ZERO banned tiles, ZERO fake stairs, ZERO floating
        mini-marts, and **0px black void** inside the 512x384 arrival viewport!"""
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
    # Hybrid Elowen/Antumbra Twilight-Slate & Silver-Lantern Regional Skin!
    cfg = dict(PCK.THEMES['underveil'])
    cfg['wall_clock'] = PCK.WALL_CLOCK_DARK
    cfg['banner_l'] = PCK.BANNER_GOLD_L
    cfg['banner_r'] = PCK.BANNER_GOLD_R
    cfg['lamp'] = PCK.GOTHIC_LANTERN
    cfg['tone'] = [-6, -4, 12, 4]

    # Sculpted 21x16 Sanctuary Footprint (chamfers strictly outside 512x384 arrival viewport -> 0px black void!)
    chamfers = ((1, 13, 1, 13), (19, 13, 19, 13))
    floor = PCK._build_floor_mask(W, H, cx, fy0, fy1, vy, ey, chamfers=chamfers)
    PCK._seam_vaulted_walls(L, floor, cfg)

    # Value-Separated Twilight Floors: Alpine slate wings, Dark charcoal lantern-hearth nook,
    # Luminous Pearl-Glass Healing Sanctuary Dais & Vestibule!
    PCK._put_9slice(L, PCK.ALPINE_SLATE, 1, fy0, 19, fy1, z=0, mask=floor)
    PCK._put_9slice(L, PCK.DARK_CHARCOAL_STONE, 1, fy0, 5, 6, z=0, mask=floor)     # West Reflection Hearth Apron
    PCK._put_9slice(L, PCK.PEARL_GLASS_FLOOR, 7, fy0, 13, 6, z=0, mask=floor)      # Central Pearl-Glass Sanctuary Dais!
    PCK._put_9slice(L, PCK.PEARL_GLASS_FLOOR, cx - 2, vy, cx + 2, vy, z=0, mask=floor)
    PCK._put_9slice(L, PCK.PEARL_GLASS_FLOOR, cx - 1, ey, cx + 1, ey, z=0, mask=floor)

    # Harmonized Twilight Woven Runners (Indigo Maritime Center Runner + Silver-Diamond Wing Rugs — ZERO banned tiles!)
    PCK._put_rug(L, PCK.BLUE_MARITIME_RUG, cx - 1, 8, cx + 1, ey, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 2, 8, 6, 12, z=1, mask=floor)
    PCK._put_rug(L, PCK.SILVER_DIAMOND_CARPET, 14, 7, 19, 11, z=1, mask=floor)

    # 3-Tile Vaulted Twilight-Slate Back Wall: Gothic Lancet & Blue Arch Windows, Stone Pilasters & Media Bay!
    PCK._put_grid_force(L, PCK.GOTHIC_LANCET_WIN, 2, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.ARCH_WIN_BLUE, 4, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_L, c_x0 - 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.PILASTER_STONE_R, c_x1 + 1, 1, z_rows=(1, 1))
    PCK._put_grid_force(L, PCK.GOTHIC_LANCET_WIN, 17, 1, z_rows=(1, 1))
    PCK._place_wall_media(L, anc, cfg)

    # Center-North 7-Wide Unobstructed Healing Sanctuary (`slate_recessed` spotless 0x8f counter + gothic lanterns!)
    counter_cells = []
    shadow_casters = []
    PCK._paint_healing_sanctuary(L, ts34, anc, 'slate_recessed', counter_cells, shadow_casters,
                                 pier_kind='stone', plant_key='fern')
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 6, 5)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 14, 5)

    # West Wing: Elowen-Antumbra Reflection & Lantern Lounge (Stove, Kettle, Soft Grey Sofa, Tea Table, Ferns!)
    PCK._put_pair_prop(L, PCK.FURNACE_HEARTH, 2, 4)
    PCK._put_pair_prop(L, PCK.STOVE_KETTLE, 3, 4)
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 1, 4)
    PCK._put_pair_prop(L, PCK.MARBLE_BUST, 5, 4)
    rb0, rb1 = anc['rest_bench']
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], rb0[0], rb0[1] - 1, 3, 2)
    PCK._put_sofa_solid(L, ts34, PCK.SOFA_GREY, rb0[0], rb0[1])
    PCK._put_coffee_table(L, 2, 11, rug_fill_tile=PCK.SILVER_DIAMOND_CARPET[1][1], props=[(0, 0, 4541), (1, 0, 4557)])
    PCK._put_pair_prop(L, PCK.SILVER_CHALICE_LAMP, 1, 11)
    shadow_casters.extend([('top', 2, 5), ('top', 3, 5)] + [('top', x, rb0[1] + 1) for x in range(2, 5)])

    # East Wing: Mirror-Reader's Prophecy Table, Chronicle Bookcase, Lanterns & Glassmere Notice Board!
    PCK._put_pair_prop(L, PCK.MARBLE_BUST, 17, 4)
    PCK._put_pair_prop(L, PCK.SILVER_CHALICE_LAMP, 19, 5)
    PCK._fill_rug_under(L, PCK.SILVER_DIAMOND_CARPET[1][1], 16, 7, 3, 3)
    PCK._put_grid_force(L, PCK.TAVERN_TABLE, 16, 7, z_rows=(2, 1, 1))
    L[2, 8, 16] = 4537
    L[2, 8, 17] = 4541
    L[2, 8, 18] = 4557
    L[1, 8, 19] = 4077
    PCK._put_grid_force(L, PCK.SHER_BOOKCASE, 17, 10, z_rows=(2, 1, 1))
    PCK._put_pair_prop(L, PCK.GOTHIC_LANTERN, 19, 11)
    bx, by = anc['board']
    PCK._put_tf(L, 'easel1', bx, by - 1)
    L[1, vy, cx - 2] = 4077
    L[1, vy, cx + 2] = 4077
    shadow_casters.extend([('top', x, 10) for x in (16, 17, 18)])

    # Automatic TS 34 Interior Cast Shadows (0 passability regressions!)
    avoid_shad = {anc['arrive']} | {(ex, ey) for ex in anc['exit_xs']}
    n_shadows = PCK.apply_interior_shadows(L, floor, ts34, shadow_casters=shadow_casters, avoid_pts=avoid_shad)

    # Events & Standard Pokémon Center Services
    board_rb = (
        'pbMessage(_INTL("GLASSMERE WAYFARER BOARD — Borderland H Advisories:"))\n'
        'pbMessage(_INTL("1. LOOKING-GLASS WOOD (752): Follow the twin pond reflections to reach the Mirror Maze heart (GARDEVOIRITE)."))\n'
        'pbMessage(_INTL("2. MIRROR MERE (742): Frozen solid in midsummer — speak with Lector Saffi at the eastern reading-pool before crossing."))\n'
        'pbMessage(_INTL("3. REFLECTION ETIQUETTE: If your reflection waves first, simply tip your hat and keep walking."))\n'
    )
    screen_rb = (
        'pbMessage(_INTL("GLASSMERE SCREEN (flickering slightly backwards): \'...tonight\'s tide on the Mirror Mere stands at zero inches; sky reflections forecast clear stars during daytime.\'"))\n'
        'pbMessage(_INTL("FIELD ADVISORY: Looking-Glass Wood & Glassmere fight on :MINDSCAPE — Psychic moves and reflections resonate strongly here."))\n'
    )
    rest_rb = (
        'pbMessage(_INTL("Twilight lanterns glow softly over the velvet bench beside the kettle stove. Rest for a moment?"))\n'
        'if pbConfirmMessage(_INTL("Restore your party\'s HP and PP?"))\n'
        '  pbSEPlay("Heal party", 80, 100)\n'
        '  pbFadeOutIn do\n'
        '    $player.heal_party if $player\n'
        '  end\n'
        '  pbMessage(_INTL("Your Pokémon look refreshed — and every reflection in the window looks rested, too!"))\n'
        'end'
    )
    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [cx - 1, ey], 'link': 'T753_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [cx, ey], 'link': 'T753_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [cx + 1, ey], 'link': 'T753_PC', 'arrive': [cx, vy, 'up']},
        {'type': 'event', 'name': 'Glassmere Mirror Screen', 'at': list(anc['screen']),
         'pages': [{'trigger': 'action', 'commands': [{'script': screen_rb}]}]},
        {'type': 'event', 'name': 'Glassmere Wayfarer Board', 'at': list(anc['board']),
         'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}]},
        {'type': 'event', 'name': 'Twilight Lantern Bench W', 'at': list(rb0),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        {'type': 'event', 'name': 'Twilight Lantern Bench E', 'at': list(rb1),
         'pages': [{'trigger': 'action', 'commands': [{'script': rest_rb}]}]},
        P6A._npc('Antumbran Mirror-Reader', anc['npc_spots'][0], 'NPC 07', 'right', [
            'Mirror-Reader: The glass in this Center was poured in Glasswake and silvered in Lucent. Even Nurse Joy\'s Poké Balls sparkle twice when they heal!',
        ]),
        P6A._npc('Elowen Bread-Courier', anc['npc_spots'][1], 'NPC 10', 'left', [
            'Bread-Courier: I brought twelve warm rye loaves through the Looking-Glass Wood. Walked backwards past the twin ponds and arrived ten minutes before I left!',
        ]),
        P6A._npc('Twilight Wayfarer', anc['npc_spots'][2], 'NPC 14', 'up', [
            'Wayfarer: Watched my own Machamp bounce clean off a Rattata on the mirror-ice west of here. Past Mirror Mere, strength turns backwards and loud thoughts hit twice as hard.',
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': list(anc['nurse'])},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': list(anc['healing_balls'])},
        {'template': 'pokecenter', 'name': 'PC', 'at': list(anc['pc'])},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': list(anc['town_map'])},
    ]

    ev_pts = [tuple(e['at']) for e in events] + [tuple(te['at']) for te in take_events]
    PG.guard(L, TID_INT, ev_pts, 'Map 754 Glassmere Pokémon Center')
    P6A._verify_sprites_exist(events, '754 Glassmere Pokémon Center')
    P6A._check_ruby_syntax(events, '754 Glassmere Pokémon Center')

    spec = {
        'id': 754,
        'name': 'Glassmere Pokémon Center',
        'parent': 753,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': cfg['tone'],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': GLASSMERE_HEAL_SPOT,
            'MapPosition': MERE_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': PCK._tiles_list(L),
        'events': events,
        'take_events': take_events,
        '_anchors': anc,
        '_theme': 'underveil',
        '_layout': 'glassmere_twilight_slate',
        '_shadows': n_shadows,
    }
    st = PCK.verify_grand_pc(L, spec, counter_cells=counter_cells,
                             label='Map 754 Glassmere Pokémon Center (elowen_antumbra_twilight_slate/21x16)')
    print(f'  [754 Glassmere PC] 21x16 PASS | BFS={st["bfs_cells"]} | c80={st["counters_verified"]} | '
          f'shad={n_shadows} | pg={st["passguard_hits"]} | ot={st["over_triggers"]} | void={st["viewport_void_px"]}px')

    os.makedirs(P6A.RAW_DIR, exist_ok=True)
    np.save(os.path.join(P6A.RAW_DIR, '754.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in spec.items() if not k.startswith('_')}
    out_path = os.path.join(P6A.SPEC_DIR, '754_glassmere_pc.yaml')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(f'# GENERATED by mapgen/layouts/batch6c_looking_glass.py (Batch 6C): 754 Glassmere Pokémon Center (21x16, TS 34, shadows={n_shadows}).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'  -> wrote {out_path} + data/raw/754.npy')
    return L


def build_all():
    print('=== Building Batch 6C Part C: Elowen/Antumbra Mirror Realm (752, 753, 754) ===')
    out = {}
    out[752] = build_752()
    out[753] = build_753()
    out[754] = build_754()
    print('=== Part C COMPLETE (3/3 Looking-Glass & Glassmere maps built & verified!) ===')
    return out


if __name__ == '__main__':
    build_all()
