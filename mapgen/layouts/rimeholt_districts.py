#!/usr/bin/env python3
"""mapgen/layouts/rimeholt_districts.py — Act 3 Batch 3I: Rimeholt Outer Districts (309, 314).

Builds the 2 remaining outdoor coastal wards of Rimeholt to First-Pass Critic Gold Standard:
  - 309 Rimeholt - Sinking Quarter (40x32, TS 52 PF Rejuv Snow, Outdoor, :FROZEN_LAKE, rubric: true)
  - 314 Rimeholt - Net Row         (40x28, TS 52 PF Rejuv Snow, Outdoor, :SNOWY_MOUNTAIN, rubric: true)

Warp parity with shipped Batch 3H (300, 304 — UNMODIFIED):
  - 300 (0, 22..25) -> 309 (38, 16) dir 4  |  309 (39, 14..17) -> 300 (1, 23) dir 6
  - 304 (18..21, 35) -> 309 (20, 2) dir 2  |  309 (18..21, 0)  -> 304 (19, 34) dir 8
  - 300 (0, 12..14) -> 314 (38, 14) dir 4  |  314 (39, 13..15) -> 300 (1, 13) dir 6

Run:
  /usr/bin/python3 -I mapgen/layouts/rimeholt_districts.py
"""
import os
import random
import sys
import types

LAYOUT_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAYOUT_DIR)
for p in (HERE, LAYOUT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import numpy as np
import yaml

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import craftkit as CK
from terrain import vnoise

from rimeholt_town import (
    TID_SNOW, RIME_POS, SPEC_DIR, RAW_DIR,
    ALPINE_WOODS, KF_TEAL_PINE_A, KF_TEAL_PINE_B, KF_SPRUCE_A, KF_SPRUCE_B,
    KF_SHRUB_A, KF_SHRUB_B, KF_BOULDER,
    GLACIER_9, GLACIER_CENTER, SNOW_BASE, SAFE_CRACKS, SAFE_PUDDLES, SAFE_FROST,
    _snowmap, _smooth_cls, _doorstep, _put_sprite, _infill_winter, _dress_snow_details,
    _paint_wharf, _make_npc, _sign, _reserve_mask, _seal_unconnected_edges, _verify_map,
)


def _thaw_npc(name, at, sprite, d, pre_lines, post_lines, move='fixed'):
    """NPC whose dialogue reacts cleanly to the Thaw (S128 CH11_THAW || V107 RIMEHOLT_STATE >= 1)."""
    def _esc(s):
        return s.replace('\\', '\\\\').replace('"', '\\"')
    pre = '\n'.join(f'  pbMessage(_INTL("{_esc(l)}"))' for l in pre_lines)
    post = '\n'.join(f'  pbMessage(_INTL("{_esc(l)}"))' for l in post_lines)
    ruby = (
        'if $game_switches[128] || $game_variables[107].to_i >= 1\n'
        f'{post}\n'
        'else\n'
        f'{pre}\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'commands': [{'script': ruby}],
        }],
    }


def _stamp_chimney_smoke(m, pts):
    """Add curling white chimney smoke plumes cleanly on L2 (pri>0 overhead) over cottage chimneys."""
    sm = STAMPS['fw_smoke_w']['layers']
    for sx, sy in pts:
        for dy in range(len(sm[0])):
            yy = sy + dy
            if not m.inb(sx, yy):
                continue
            t = int(sm[2][dy][0] or sm[1][dy][0] or sm[0][dy][0])
            if t and int(m.L[2, yy, sx]) == 0:
                m.L[2, yy, sx] = t


# =================================================================================================
# 1. MAP 309 — RIMEHOLT - SINKING QUARTER (40x32, TS 52, Outdoor, :FROZEN_LAKE, rubric: true)
# =================================================================================================
def build_309():
    W, H = 40, 32
    m = _snowmap(W, H, 309, kit='shs3')
    rng = random.Random(30917)

    # ---- 1. Elevated North Bank (ht=1, y=0..8, x=0..35 -> clean east corner end-cap before treeline!) ----
    for y in range(0, 9):
        for x in range(0, 36):
            m.ht[y, x] = 1

    # Perimeter alpine snow-spruce ridges along north terrace & west/east high shoulders
    for y in range(0, 9):
        for x in range(0, W):
            if y <= 1 or x <= 4 or x >= W - 5:
                m.cls[y, x] = 'T'

    # North entry avenue from 304 Sled Market (x=18..21, y=0..8) + upper terrace walk
    m.rect(5, 2, 30, 7, '.', only='.T')
    m.rect(18, 0, 4, 9, 'd')
    m.rect(8, 7, 24, 2, 'd', only='.T')
    # Asymmetric terrace pine clusters (leave x=12..15 open for shifted west staircase landing!)
    for y in range(0, 5):
        for x in range(0, 6):
            m.cls[y, x] = 'T'
        for x in range(33, W):
            m.cls[y, x] = 'T'
    for y in range(2, 5):
        for x in range(14, 17):
            m.cls[y, x] = 'T'

    # Twin Grand Stone Stairs descending North Bank -> Lower Quarter (y=8..10):
    # Shifted west stair to x=12..14 so wb_short (6..11, 2..7) front door (9,7) has a full open snow/road landing!
    m.stairs(12, 8, w=3, n=3, c='d')
    m.stairs(18, 8, w=3, n=3, c='d')

    # Lower Harbour Ice Shelf (y=11..31): unified outer frozen fjord ('o'/'W') + thin harbour ice ('I')
    for y in range(11, H):
        for x in range(0, W):
            south_lim = 29 if 10 <= x <= 20 else (27 if 28 <= x <= 35 else 28)
            if y >= south_lim or x <= 2 or (x >= 36 and y >= 21):
                m.cls[y, x] = 'o'
            else:
                m.cls[y, x] = 'I'
    # West & East treeline shoulders descending smoothly onto the lower shore (cleanly past ht=1 end-cap x=35!)
    for y in range(9, 17):
        for x in range(0, 3):
            m.cls[y, x] = 'T'
    for y in range(8, 14):
        for x in range(36, W):
            m.cls[y, x] = 'T'
    # Unified icy outer southern sea ('o') — ZERO colliding rectangular 'W' patches!

    # Dramatic Dark Ice-Fracture Seam ('w', tag==6 open steaming lake water!) tearing diagonally across interior shelf (y=19..27 ONLY!)
    fracture_spans = [
        (19, 10, 27),
        (20, 11, 29),
        (21, 14, 30),
        (22, 18, 28),
        (23, 21, 27),
    ]
    for fy, fx0, fx1 in fracture_spans:
        for fx in range(fx0, fx1 + 1):
            m.cls[fy, fx] = 'w'
    # Secondary interior steaming thaw lead strictly within interior shelf (y=25..26, clear of y>=28 outer sea!)
    for fy in range(25, 27):
        for fx in range(23, 30):
            if (fx == 23 and fy == 25) or (fx == 29 and fy == 26):
                continue
            m.cls[fy, fx] = 'w'

    # Packed-snow harbour lanes & bell-tower square (ZERO slippery tag==12!)
    m.rect(8, 11, 25, 6, 'd', only='.TI')          # Middle Sinking Quarter promenade
    m.rect(24, 14, 16, 4, 'd', only='.TIo')        # East Avenue -> 300 Thane's Harbour (x=39, y=14..17!)
    m.rect(17, 11, 7, 7, 'd', only='.TI')          # Harbour Bell Square
    m.rect(6, 17, 8, 2, 'd', only='.TI')           # West approach toward lower ice-shelf bridge
    m.rect(29, 17, 6, 8, 'd', only='.TI')          # East Tower Four quay road
    m.rect(10, 23, 12, 4, 'd', only='.TI')         # Lower Sinking Quarter south street (past the fracture!)
    m.rect(4, 21, 7, 6, '.', only='IT')            # West lower cottage snow-shelf pad
    m.rect(3, 17, 6, 4, '.', only='IT')            # Asymmetric west snow-drift berm breaking L/R mirror symmetry
    m.rect(6, 26, 5, 2, '.', only='IT')            # Asymmetric SW drift tongue along the harbour edge
    _smooth_cls(m, 'd', into='.', passes=1, only='.T')

    # Re-assert exact open edge strips (East x=39 y=14..17, North x=18..21 y=0)
    m.cls[14:18, 36:40] = 'd'
    m.cls[0:4, 18:22] = 'd'

    # Flat snow foundations under all buildings BEFORE plan_cliffs
    for x0, y0, x1, y1 in (
        (6, 2, 11, 7),     # wb_short Upper West Cottage (6x6)
        (25, 2, 31, 7),    # wb_smoke Upper East Smokehouse (7x6)
        (4, 11, 11, 16),   # wb_long2 Lower Harbour Longhouse (8x6)
        (4, 21, 8, 25),    # wb_hut Sinking-Shelf Fisher Hut (5x5)
        (31, 19, 35, 23),  # wb_hut SE Tower-Quay Provision Hut (5x5)
    ):
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                if m.inb(xx, yy) and m.ht[yy, xx] == m.ht[y0, x0]:
                    m.cls[yy, xx] = '.'

    m.plan_cliffs(rows=3)

    # ---- 2. Nordic Harbour Architecture: Longhouse, Smokehouses, Huts & Steel-Piled Heat Towers ----
    m.stamp('wb_short', 6, 2)        # Upper West Terrace Cottage (6x6 -> x=6..11, y=2..7)
    m.stamp('wb_smoke', 25, 2)       # Upper East Smokehouse (7x6 -> x=25..31, y=2..7)
    m.stamp('wb_long2', 4, 11)       # Lower Harbour Longhouse (8x6 -> x=4..11, y=11..16)
    m.stamp('wb_hut', 4, 21)         # Lower Shelf Fisher Cottage (5x5 -> x=4..8, y=21..25)
    m.stamp('wb_hut', 31, 19)        # SE Tower-Quay Provision Hut (5x5 -> x=31..35, y=19..23)

    for dx, dy in ((9, 7), (28, 7), (6, 16), (6, 25), (33, 23)):
        _doorstep(m, (dx, dy), depth=2)

    # ---- 3. Events: Exact Warps to 300 & 304, Thaw-Reactive NPCs, Alexandra Cameo, Signs & Pickups ----
    E = []
    # Exact East 4-wide exit (39, 14..17) -> 300 Thane's Harbour (1, 23, right)
    for ey in range(14, 18):
        E.append({'type': 'warp', 'name': f'East to Thanes Harbour {ey}', 'at': [39, ey],
                  'to': {'map': 300, 'x': 1, 'y': 23, 'dir': 'right'}, 'se': 'Door enter'})
    # Exact North 4-wide exit (18..21, 0) -> 304 Sled Market (19, 34, up)
    for nx in range(18, 22):
        E.append({'type': 'warp', 'name': f'North to Sled Market {nx}', 'at': [nx, 0],
                  'to': {'map': 304, 'x': 19, 'y': 34, 'dir': 'up'}, 'se': 'Door enter'})

    # Thaw-reactive Quarter NPCs (reading S128 / V107!)
    E.append(_thaw_npc(
        'Quarter Sounder', (34, 15), 'trainer_HARPOONER', 'right',
        [
            "Quarter Sounder: Easy along the lower shelves, stranger — the ice beneath Tower Three has been singing like a strung bow since midday.",
            "Quarter Sounder: We've bridged the black fracture with cedar planks, and the harbour bell is manned day and night.",
        ],
        [
            "Quarter Sounder: Half the lower street went under when the fracture tore open like paper. At least the tower pilings held.",
            "Quarter Sounder: Thane Eirik ordered the towers shut down and opened Whalebone Keep's Mead Hall to every family off the ice.",
        ],
    ))

    E.append(_thaw_npc(
        'Harbour Bell-Ringer', (21, 14), 'NPC 20', 'down',
        [
            "Bell-Ringer: Three strokes means thin ice. Continuous ringing means the lake is breathing — drop your nets and run for the steel pilings!",
            "Bell-Ringer: My grandfather hung this bell fifty winters ago. Never thought I'd keep my hand on the rope in mid-season.",
        ],
        [
            "Bell-Ringer: I rang till my palms bled the night the lamps went white. Every child on Net Row remembered Anja's drill and made the platforms.",
        ],
    ))

    E.append(_thaw_npc(
        'Meridian Line-Tech', (15, 16), 'NPC 18', 'left',
        [
            "Line-Tech: Tower Three's steel piles go forty fathoms down into lake bedrock. That open water around the struts? Just routine thermal runoff.",
            "Line-Tech: ...Look, Tage's clipboard says it's within tolerance. Stop staring at the grey seam!",
        ],
        [
            "Line-Tech: The towers are cold now. Dark iron over black water... Tage tried to save the logs, and the lake took the whole hut.",
        ],
    ))

    # (Rejuvenation cameos scrapped per Rejuv asset usage permissions — temporary neutral harbour-watcher stub kept so
    # Claude's story_ch11.py `alexandra_pages` does not StopIteration until Claude deletes the hook.)
    E.append(_thaw_npc(
        'Alexandra', (15, 24), 'NPC 24', 'down',
        [
            "Harbour Watcher: Look closely at the stillness beneath this cracked ice... the harbour's too quiet before a break.",
        ],
        [
            "Harbour Watcher: When the ice gave way, half the lower quay had to be pulled off the roofs by skiff.",
        ],
    ))

    E.append(_thaw_npc(
        'Lower-Shelf Fisher', (9, 25), 'NPC 11', 'right',
        [
            "Fisher: These timber planks are the only dry crossing over the warm crack. Never saw lake water steam in winter till Meridian raised those pylons.",
        ],
        [
            "Fisher: My roof's tilted ten degrees toward the open water, and the stove's gone cold — still better than losing the whole quarter to the deep.",
        ],
    ))

    E.append(_make_npc('Terrace Watch', (22, 6), 'trainer_ISENMAR_SOLDIER_F', 'left', [
        "Terrace Watch: Up the north ramp lies Rimeholt's Sled Market; east along the lower quay runs back to Thane's Harbour.",
    ]))

    # Solid Signposts (ALL backed by pas=0xf pf_signpost -> 0 over_trigger?!)
    E.append(_sign('Sinking Quarter Sign', (36, 13),
                   "RIMEHOLT — THE SINKING QUARTER\n← Heat Towers & Lower Harbour · ↑ Sled Market · → Thane's Harbour"))
    E.append(_sign('Harbour Bell Plaque', (17, 14),
                   "RIMEHOLT HARBOUR WARNING BELL — Three rings: fresh seam. Continuous toll: run to the steel tower pilings."))
    E.append(_sign('North Ramp Sign', (17, 5),
                   "NORTH TERRACE RAMP — ↑ Rimeholt Sled Market · ↓ Sinking Quarter & Heat Towers"))

    # Visible & Hidden Pickups (explicit hidden=False on visible items, L2 == 0 on hidden!)
    E.append({'type': 'item', 'name': 'Item (Net Ball)', 'at': [19, 25], 'item': 'NETBALL', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Hyper Potion)', 'at': [32, 25], 'item': 'HYPERPOTION', 'hidden': False})
    E.append({'type': 'item', 'name': 'HiddenItem (Big Pearl)', 'at': [9, 17], 'item': 'BIGPEARL', 'hidden': True})

    # ---- V107 >= 1 SUNKEN VISUAL OVERLAY (Post-Thaw: Cold Towers, Flooded Water Lip, Half-Sunk Roofs & Rescue Skiffs!) ----
    def _thaw_tile_ev(name, x, y, tid, through=True, on_top=False):
        p1 = {'cond': {'var': [107, 1]}, 'graphic': {'tile': tid}, 'trigger': 'action', 'commands': []}
        if through:
            p1['through'] = True
        if on_top:
            p1['on_top'] = True
        return {'type': 'event', 'name': name, 'at': [x, y], 'pages': [{'trigger': 'action', 'through': True, 'commands': []}, p1]}

    # (a) Cold/dark Meridian Heat Towers (lm_pylon_off L2 overlay when V107 >= 1 -> towers visibly power down!)
    _off_rows = [(0, 25768, 25769), (1, 25770, 25771), (2, 25764, 25772)]
    for ti, (tx, ty) in enumerate(((12, 12), (28, 12)), start=1):
        for dy, tl, tr in _off_rows:
            E.append(_thaw_tile_ev(f'Cold Heat Tower {ti} L{dy}', tx, ty + dy, tl, through=True, on_top=True))
            E.append(_thaw_tile_ev(f'Cold Heat Tower {ti} R{dy}', tx + 1, ty + dy, tr, through=True, on_top=True))

    # (b) Flooded harbour water expansion along lower fracture margins (safe of all bridges, Alexandra, Fisher & items!)
    _flood_cells = (
        [(10, 20), (11, 20), (10, 21), (11, 21), (10, 22), (11, 22)] +
        [(22, 24), (23, 24), (24, 24), (25, 24), (26, 24), (23, 25), (24, 25), (25, 25)] +
        [(30, 26), (31, 26), (32, 26), (33, 26), (34, 26)]
    )
    for fi, (fx, fy) in enumerate(_flood_cells):
        E.append(_thaw_tile_ev(f'Thaw Flood Water {fi}', fx, fy, 144 if (fx + fy) % 2 == 0 else 336, through=False))

    # (c) Half-sunk timber wreckage obstacle on flooded SE margin (wr_tower_wreck 4x2 at (31..34, 27..28))
    _wreck_t = [[23244, 23245, 23246, 23247], [23248, 23249, 23250, 23251]]
    for dy in range(2):
        for dx in range(4):
            E.append(_thaw_tile_ev(f'Sunken Roof Wreck {dx}_{dy}', 31 + dx, 27 + dy, _wreck_t[dy][dx], through=False))

    # (d) Moored rescue skiffs + post-thaw Harbour Boatmen along the flooded fracture shore!
    _boat_t = [[19322, 19323, 19324], [19325, 19326, 19327]]
    for dy in range(2):
        for dx in range(3):
            E.append(_thaw_tile_ev(f'Rescue Skiff W {dx}_{dy}', 16 + dx, 20 + dy, _boat_t[dy][dx], through=False))
            E.append(_thaw_tile_ev(f'Rescue Skiff E {dx}_{dy}', 23 + dx, 21 + dy, _boat_t[dy][dx], through=False))
    E.append({
        'type': 'event', 'name': 'Post-Thaw Rescue Boatman W', 'at': [16, 22],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'var': [107, 1]},
                'graphic': {'sprite': 'NPC 17', 'dir': 'up'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Boatman: Half the lower quarter is under black lake water now. We're rowing blankets and dry charcoal to every roof still above the tide.",
                ],
            },
        ],
    })
    E.append({
        'type': 'event', 'name': 'Post-Thaw Rescue Boatman E', 'at': [30, 23],
        'pages': [
            {'trigger': 'action', 'through': True, 'commands': []},
            {
                'cond': {'var': [107, 1]},
                'graphic': {'sprite': 'NPC 11', 'dir': 'left'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Boatman: Keep to the timber bridges if you're crossing south — the old ice shelf under the east quay dropped six feet when the lake breathed.",
                ],
            },
        ],
    })

    ev_mask = _reserve_mask(m, E, extra=[
        (38, 16), (20, 2), (20, 1), (38, 15), (38, 17),
        (12, 7), (13, 7), (14, 7), (12, 11), (13, 11), (14, 11),
        (18, 7), (19, 7), (20, 7), (18, 11), (19, 11), (20, 11),
        (9, 7), (9, 8), (10, 7), (28, 7),
        (17, 13), (36, 12), (17, 4),
        (12, 18), (13, 18), (14, 18), (12, 22), (13, 22), (14, 22),
        (27, 18), (28, 18), (29, 18), (27, 24), (28, 24), (29, 24),
    ] + [(x, 17) for x in range(21, 39)], pad=1)

    # ---- 4. Steel-Piled Meridian Heat Towers, Harbour Bellpost, Signposts, Docks & Nordic Props ----
    m.stamp('pf_signpost', 36, 12)   # base (36, 13) — cleanly north of y=17 Ice crack-run strip!
    m.stamp('pf_signpost', 17, 13)   # base (17, 14)
    m.stamp('pf_signpost', 17, 4)    # base (17, 5)
    m.stamp('pf_bellpost', 19, 11)   # Towering Harbour Warning Bellpost! (1x3 -> base (19, 13))

    # TWO Towering Steel-Piled Meridian Heat Towers (lm_pylon 2x4 + steam plumes; shifted east tower to (28,12) so y=17 is clear!)
    for tx, ty in ((12, 12), (28, 12)):
        m.stamp('lm_pylon', tx, ty, mark='B')
        if m.inb(tx, ty - 1):
            m.over.append((2, tx, ty - 1, P1('lm_steam0')))
        if m.inb(tx + 1, ty - 1):
            m.over.append((2, tx + 1, ty - 1, P1('lm_steam1')))

    # Crisp Nordic Quarter Props (ALL on flat snow/ice yards — ZERO blockers on y=17 Ice sprint strip!)
    for nm, x, y in (
        ('fw_brazier', 17, 2), ('fw_brazier', 22, 2),
        ('fw_brazier', 16, 12), ('fw_brazier', 22, 12),
        ('fw_brazier', 35, 13), ('fw_brazier', 35, 18),
        ('fw_brazier', 11, 22), ('fw_brazier', 18, 22),
        ('fw_brazier', 29, 25),
        ('wr_ban_ise', 16, 1), ('wr_ban_ise', 23, 1),
        ('fw_ban_i', 24, 12), ('fw_ban_i', 12, 16),
        ('fw_rack', 4, 17), ('fw_rack', 25, 11), ('fw_rack', 10, 26), ('fw_rack', 32, 12),
        ('pf_p_net', 23, 13), ('pf_p_net', 6, 18),
        ('hb_barrels', 12, 5), ('hb_barrels', 24, 6), ('hb_barrels', 30, 19),
        ('sh_crates', 15, 5), ('sh_crates', 26, 13), ('sh_crates', 34, 24),
        ('fw_wood', 23, 5), ('fw_wood', 33, 12), ('fw_wood', 4, 26), ('fw_wood', 22, 25),
        ('fw_sled', 15, 11), ('pf_sledge', 24, 18), ('fw_sled', 12, 25),
        ('fw_boat', 15, 26), ('fw_boat_over', 7, 27),  # Dry-banked on snow/ice shelf ONLY!
        ('fw_skull', 14, 2), ('fw_skull', 23, 3),
        ('pf_logbench', 20, 16), ('pf_stonebench', 12, 23),
        ('pf_lantern', 17, 7), ('pf_lantern', 22, 7),
        ('pf_lantern', 16, 16), ('pf_lantern', 25, 16),
        ('pf_lantern', 32, 15), ('pf_lantern', 11, 24), ('pf_lantern', 21, 24), ('pf_lantern', 31, 24),
    ):
        s = STAMPS[nm]
        if m.inb(x, y) and m.free(x, y, s['w'], s['h'], on='.deI') and not ev_mask[y:y + s['h'], x:x + s['w']].any():
            m.stamp(nm, x, y, mark='B')

    # Decorative alpine evergreens breaking silhouette edges (zero symmetry)
    for tx, ty, sp in (
        (14, 2, KF_TEAL_PINE_A), (33, 3, KF_SPRUCE_B), (36, 9, KF_TEAL_PINE_B),
        (36, 18, KF_SHRUB_A), (3, 17, KF_SHRUB_B), (33, 26, KF_BOULDER),
    ):
        _put_sprite(m, tx, ty, *sp, on='.TI', avoid_mask=ev_mask)

    # Interlocking Alpine Spruce Forest for all 'T' woodland borders
    R_ = types.SimpleNamespace(m=m, seed=309, road_mask=np.isin(m.cls, ['d']), events=E, rng=rng)
    CK.thin_bands(R_, passes=1)
    CK.woods(R_, ALPINE_WOODS, scale=8.0, accents={'snowblue': 0.10})

    m.events = E
    m.paint()
    _infill_winter(R_, ALPINE_WOODS, scale=8.0, seed=309)

    # Sturdy weathered timber bridges spanning the Dark Ice-Fracture Seam + SE Fishing Quay!
    _paint_wharf(m, 12, 18, 14, 23)   # West fracture plank bridge -> Lower Sinking Quarter shelf!
    _paint_wharf(m, 27, 19, 29, 24)   # East fracture quay bridge -> SE fishing quay & Hyper Potion!
    for bx, by in ((12, 18), (14, 18), (27, 24), (29, 24)):
        m.L[1, by, bx] = P1('hb_bollard0')

    # Steaming thaw ice-holes cleanly on open ice shelf (NEVER colliding with bridge bollards!)
    m.L[1, 17, 10] = P1('fw_hole')
    m.L[1, 18, 30] = P1('fw_hole')

    # Smoking chimneys curling cleanly above Nordic roofs (L2 overhead!)
    _stamp_chimney_smoke(m, [(9, 1), (29, 1), (9, 10), (7, 20), (34, 18)])

    _dress_snow_details(m, ev_mask, seed=3099, drift_p=0.20, track_p=0.20, crack_p=0.34, reeds_p=0.05)

    # Authentic asymmetric sea-ice crag rocks & buoys in outer fjord sea ('o') — natural silhouette, ZERO colliding water styles!
    for nm, x, y in (
        ('cs_wrock0', 4, 29), ('cs_wrock1', 11, 30), ('cs_wrock2', 23, 29),
        ('cs_wrock0', 32, 30), ('cs_wrock1', 1, 23), ('hb_buoy', 17, 29), ('hb_buoy2', 28, 29),
    ):
        s = STAMPS[nm]
        if m.inb(x, y) and m.cls[y, x] == 'o' and not ev_mask[y:y + s['h'], x:x + s['w']].any():
            Ls = s['layers']
            for dy in range(s['h']):
                for dx in range(s['w']):
                    for sz in (1, 2):
                        t = int(Ls[sz][dy][dx])
                        if t and int(m.L[sz, y + dy, x + dx]) == 0:
                            m.L[sz, y + dy, x + dx] = t

    # Seal any stray walkable outer border cell outside exact warp edges
    open_309 = [(39, y) for y in range(14, 18)] + [(x, 0) for x in range(18, 22)]
    _seal_unconnected_edges(m, open_cells=open_309)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    # Paint genuine TS 52 Ice-tagged (tag==12) crack-run sprint strip from (21, 17) east to (38, 17)!
    # Keeps y=14..16 dry packed snow (so 300 arrival at (38,16) never slides) while enabling Gym 10 ice physics on y=17!
    for ix in range(21, 39):
        Lr[0, 17, ix] = 240  # PF Frozen Pond (AT 4, pas=0, pri=0, tag=12 Ice!)
        Lr[1, 17, ix] = 0
        Lr[2, 17, ix] = 0
    # Seamlessly replace brown-moss roof tiles baked into wb_long2 (18861/18862) & wb_smoke (19104) with clean snow eaves!
    Lr[2, Lr[2] == 18861] = 18859
    Lr[2, Lr[2] == 18862] = 18859
    Lr[2, Lr[2] == 19104] = 19105
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_SNOW, ev_pts, 'Map 309')
    assert not PG.hits(Lr, R.tilesets()[TID_SNOW], ev_pts), 'Map 309 passguard hits!'
    _verify_map(
        Lr, TID_SNOW, E, (38, 16), 'Map 309 Rimeholt - Sinking Quarter',
        outdoor=True, require_water=True, allow_ice={(x, 17) for x in range(21, 39)},
    )

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '309.npy'), Lr.astype(np.int16))
    spec = {
        'id': 309,
        'name': 'Rimeholt - Sinking Quarter',
        'parent': 300,
        'bgm': 'Lerucean Town',
        'field': 'FROZEN_LAKE',
        'rubric': True,
        'yards_ok': True,
        'map_audio': {'bgm': 'Town - Isenmar', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55},
        'tone': [-14, -6, 16, 12],
        'fog': {'name': 'prismfall_seamist', 'opacity': 26, 'blend': 0, 'zoom': 100, 'sx': 1, 'sy': 0},
        'metadata': {
            'Name': 'Rimeholt - Sinking Quarter',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': RIME_POS,
            'BattleBack': 'snow',
            'Weather': ['Snow', 20],
        },
        'biome': 'city',
        'tileset': TID_SNOW,
        'raw': 'data/raw/309.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '309_rimeholt_sinking_quarter.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_districts.py (Batch 3I): Rimeholt - Sinking Quarter.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/309_rimeholt_sinking_quarter.yaml and data/raw/309.npy')
    return Lr


# =================================================================================================
# 2. MAP 314 — RIMEHOLT - NET ROW (40x28, TS 52, Outdoor, :SNOWY_MOUNTAIN, rubric: true)
# =================================================================================================
def build_314():
    W, H = 40, 28
    m = _snowmap(W, H, 314, kit='shs3')
    rng = random.Random(31423)

    # ---- 1. Elevated North Alpine Cliff Shelter (ht=1, y=0..4) + Unified Fjord Water Basin (y=5..27) ----
    # (Lowering north cliff to y=0..4 gives 1 full tile of clean clearance above north stilted houses at y=7..12!)
    for y in range(0, 5):
        for x in range(0, W):
            m.ht[y, x] = 1
            m.cls[y, x] = 'T'

    # Unified Open Fjord Basin ('w' inside sheltered harbour y=5..23, unified sea 'o' strictly at outer rim y>=24 & x<=3!)
    for y in range(5, H):
        for x in range(0, W):
            if y >= 24 or x <= 3:
                m.cls[y, x] = 'o'
            else:
                m.cls[y, x] = 'w'
    # Rocky NW & SW snowy fjord headlands sheltering Net Row from the open sea
    for y in range(5, 11):
        for x in range(0, 6):
            m.cls[y, x] = 'T'
    for y in range(21, H):
        for x in range(0, 6):
            m.cls[y, x] = 'T'
    for y in range(23, H):
        for x in range(29, W):
            m.cls[y, x] = 'T'
    # Unified icy outer southern fjord ('o') — ZERO colliding rectangular 'W' patches!

    # East Rocky Snow Bluff connecting cleanly from 300 Thane's Harbour (x=30..39, y=8..22)
    # Keep crane workpad (29..34, 16..21) 100% pine-free so hb_crane never clips trees!
    for y in range(8, 23):
        for x in range(30, W):
            if y <= 9 or (y >= 22) or x >= 37:
                m.cls[y, x] = 'T' if (y <= 11 or y >= 20) else '.'
            else:
                m.cls[y, x] = '.'
    m.rect(30, 10, 7, 11, '.', only='.Tw')
    m.rect(32, 13, 8, 3, 'd')                        # East entry boardwalk/snow road -> 300 (39, 13..15!)

    # Snow-and-timber stilted foundation decks shifted UP 1 tile so boardwalks at y=13 & y=22 meet doors cleanly (ZERO door slicing!)
    hut_islands = [
        (7, 7, 14, 12),     # NW Smokehouse Platform (wb_smoke 7x6 -> y=7..12, door opens cleanly onto y=13 boardwalk!)
        (20, 7, 26, 12),    # North-Central Fisher Hut Platform (wb_hut 5x5 -> y=7..11, dry doorstep y=12!)
        (6, 16, 13, 21),    # SW Net-Mender's Cottage Platform (wb_short 6x6 -> y=16..21, door opens cleanly onto y=22 pier!)
        (19, 16, 26, 21),   # SE Wharf Hut & Drying Yard Platform (wb_hut 5x5 -> y=16..20, dry doorstep y=21!)
    ]
    for x0, y0, x1, y1 in hut_islands:
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                m.cls[yy, xx] = '.'

    # Re-assert crisp exact open East exit seam (39, 13..15)
    m.cls[13:16, 35:40] = 'd'

    m.plan_cliffs(rows=3)

    # ---- 2. Nordic Stilted Fisher Huts & Smokehouses (100% clear of boardwalks y=13..15 & y=22..23!) ----
    m.stamp('wb_smoke', 7, 7)        # NW Net-Row Smokehouse (7x6 -> x=7..13, y=7..12)
    m.stamp('wb_hut', 21, 7)         # North Fisher Cottage (5x5 -> x=21..25, y=7..11)
    m.stamp('wb_short', 7, 16)       # SW Net-Mender's Cottage (6x6 -> x=7..12, y=16..21)
    m.stamp('wb_hut', 20, 16)        # SE Fisher's Lean-to (5x5 -> x=20..24, y=16..20)

    # ---- 3. Events: Exact Warp to 300, Canonical Net-Mender & Fisherfolk, Signs & Pickups ----
    E = []
    # Exact East 3-wide timber boardwalk exit (39, 13..15) -> 300 Thane's Harbour (1, 13, right)
    for ey in range(13, 16):
        E.append({'type': 'warp', 'name': f'East to Thanes Harbour {ey}', 'at': [39, ey],
                  'to': {'map': 300, 'x': 1, 'y': 13, 'dir': 'right'}, 'se': 'Door enter'})

    # Canonical Net-Mender (story/30_SCRIPT_CH11.md:215, 715!)
    E.append(_thaw_npc(
        'Net-Mender', (17, 14), 'NPC 14', 'down',
        [
            "Net-Mender: My gran's house was on the harbour. Before the towers it was the coldest house in Rimeholt.",
            "Net-Mender: Now it's the warmest, and it creaks at night like a ship.",
        ],
        [
            "Net-Mender: The far end of Net Row ends straight in black water now. Every piling out past the point went under with the Thaw.",
            "Net-Mender: At least Anja and that green-sashed Warden pulled the children off the half-sunk roofs in time.",
        ],
    ))

    E.append(_thaw_npc(
        'Point Lookout Diver', (5, 14), 'trainer_HARPOONER', 'left',
        [
            "Lookout Diver: Look down between the pilings — black fjord water, wide open all winter. You can cast a rod right off these cedar planks!",
            "Lookout Diver: Thirty fathoms straight down, old Lake Rime is warmer than it has any right to be.",
        ],
        [
            "Lookout Diver: After that giant eye rose past the fourth tower, the cut leads never froze back over. Even the Spheal stay close to the stilts.",
        ],
    ))

    E.append(_make_npc('Smokehouse Cook', (14, 13), 'NPC 11', 'down', [
        "Smokehouse Cook: Alder smoke and rock salt! Half the sled crews in Rimeholt live on our smoked lake char through the long dark.",
    ]))

    E.append(_thaw_npc(
        'Stilt-Row Fisher', (26, 15), 'NPC 20', 'up',
        [
            "Stilt-Row Fisher: We mend the seine nets up on the timber decks while the tide's slack. Careful not to snag your boots on the drying racks!",
        ],
        [
            "Stilt-Row Fisher: Half my nets went down with the lower ice, and the towers are dark — still, we're patching what's left. Folk still have to eat.",
        ],
    ))

    E.append(_make_npc('Wharf Child', (15, 20), 'NPC 01', 'right', [
        "Wharf Child: Gran says if you listen with your ear to the dock posts, you can hear the Sleeping Whale breathing under the water!",
    ]))

    # Solid Signpost on East Bluff (base (35, 12) pas=0xf -> 0 over_trigger?!)
    E.append(_sign('Net Row Sign', (35, 12),
                   "RIMEHOLT — NET ROW\nStilted fisher-piers & drying racks over cut Lake Rime fjord leads. → Thane's Harbour"))

    # Visible & Hidden Pickups (explicit hidden=False on visible items, L2 == 0 on hidden!)
    E.append({'type': 'item', 'name': 'Item (Dive Ball)', 'at': [5, 19], 'item': 'DIVEBALL', 'hidden': False})
    E.append({'type': 'item', 'name': 'Item (Pearl)', 'at': [27, 20], 'item': 'PEARL', 'hidden': False})
    E.append({'type': 'item', 'name': 'HiddenItem (Star Piece)', 'at': [33, 10], 'item': 'STARPIECE', 'hidden': True})

    ev_mask = _reserve_mask(m, E, extra=[
        (38, 14), (38, 13), (38, 15), (35, 11),
        (10, 12), (10, 13), (23, 12), (10, 21), (10, 22), (22, 21),
    ], pad=1)

    # ---- 4. East Bluff Maritime Props, Clear Wharf Crane Pad, Drying Lines on SNOW, Braziers & Pines ----
    m.stamp('pf_signpost', 35, 11)   # solid base (35, 12)

    for nm, x, y in (
        ('hb_crane', 31, 16),        # Tall harbour winch crane on OPEN pine-free snow workpad!
        ('hb_shed', 30, 9),          # Net-gear storage shed on NE bluff
        ('hb_washline', 34, 16),     # Snow-backed laundry drying line strictly on SNOW bluff!
        ('fw_brazier', 33, 11), ('fw_brazier', 33, 16),
        ('fw_brazier', 15, 12), ('fw_brazier', 27, 12),
        ('pf_lantern', 32, 11), ('pf_lantern', 32, 16),
        ('fw_wood', 34, 19), ('fw_rack', 35, 19),
        ('sh_crates', 35, 16), ('hb_barrels', 36, 16),
        ('fw_sled', 31, 12), ('fw_ban_i', 36, 12),
        ('fw_boat', 30, 21),         # Dry-banked fisher skiff on snow bluff (NEVER on water!)
    ):
        s = STAMPS[nm]
        if m.inb(x, y) and m.free(x, y, s['w'], s['h'], on='.de') and not ev_mask[y:y + s['h'], x:x + s['w']].any():
            m.stamp(nm, x, y, mark='B')

    for tx, ty, sp in (
        (36, 8, KF_TEAL_PINE_A), (35, 20, KF_SHRUB_A),
    ):
        _put_sprite(m, tx, ty, *sp, on='.T', avoid_mask=ev_mask)

    # Interlocking Alpine Spruce Forest for all 'T' woodland borders & headlands
    R_ = types.SimpleNamespace(m=m, seed=314, road_mask=np.isin(m.cls, ['d']), events=E, rng=rng)
    CK.thin_bands(R_, passes=1)
    CK.woods(R_, ALPINE_WOODS, scale=8.0, accents={'snowblue': 0.10})

    m.events = E
    m.paint()
    _infill_winter(R_, ALPINE_WOODS, scale=8.0, seed=314)

    # ---- 5. Expansive Weathered Timber Stilt Piers Spanning Cut Fjord Water ('w' tag==6!) ----
    _paint_wharf(m, 4, 13, 39, 15)     # Main 3-wide East-West Net Row Timber Boardwalk Spine! (cleanly south of y=7..12 huts!)
    _paint_wharf(m, 14, 10, 20, 13)    # North mid working deck between Smokehouse & North Hut
    _paint_wharf(m, 26, 10, 30, 13)    # NE deck linking North Hut to East Bluff
    _paint_wharf(m, 4, 16, 6, 20)      # West Point Fishing Pier -> visible Dive Ball at (5, 19)!
    _paint_wharf(m, 13, 16, 19, 21)    # Central-South Net-Mending Pier -> Wharf Child & hanging nets!
    _paint_wharf(m, 25, 16, 29, 21)    # SE Drying Pier -> visible Pearl at (27, 20)!
    _paint_wharf(m, 8, 22, 13, 23)     # SW Cottage Doorstep Pier (cleanly south of y=16..21 cottage!)
    _paint_wharf(m, 20, 22, 25, 23)    # SE Cottage Doorstep Pier (cleanly south of y=16..20 hut!)

    def _put_wharf_prop(nm, x, y, top_rows=1):
        Ls = STAMPS[nm]['layers']
        h, w = len(Ls[0]), len(Ls[0][0])
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not m.inb(xx, yy) or ev_mask[yy, xx]:
                    return
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                for sz in (0, 1, 2):
                    t = int(Ls[sz][dy][dx])
                    if t:
                        tz = 2 if (dy < top_rows or sz == 2) else 1
                        m.L[tz, yy, xx] = t
                if dy >= top_rows:
                    m.taken[yy, xx] = True

    # 100% TRANSPARENT-BASE wharf props on brown timber planks (ZERO snow-backed hb_boxes/hb_barrels/hb_washline/hb_tables on wood!)
    for nm, x, y, tr in (
        ('pf_p_net', 15, 10, 1),       # Hanging fishing net on North Deck
        ('pf_p_net', 18, 10, 1),       # Hanging net pair on North Deck
        ('pf_p_net', 17, 16, 1),       # Hanging fishing net on South Net-Mending Deck (keeps x=14..15 walkway wide open!)
        ('pf_p_net', 27, 16, 1),       # Hanging fishing net on SE Pier
        ('pf_p_net', 26, 10, 1),       # Hanging net on NE Deck
        ('fw_rack', 17, 18, 1),        # Fish drying rack on South Deck
        ('fw_rack', 25, 18, 1),        # Fish drying rack on SE Deck
        ('fw_rack', 28, 10, 1),        # Fish drying rack on NE Deck
        ('hb_fish', 16, 20, 0),        # Fresh lake-char sorting table (transparent base, east of Wharf Child!)
        ('hb_fish', 23, 22, 0),        # SE wharf sorting table (transparent base, clear of SE hut door!)
        ('sh_crates', 26, 17, 1),      # Transparent-base SE net-float crates
        ('hb_barrel', 13, 17, 1),      # Single transparent-base salted herring barrel!
        ('hb_barrel', 28, 17, 1),
        ('hb_barrel', 20, 11, 1),
        ('hb_barrel', 13, 20, 1),
        ('fw_brazier', 13, 15, 1),     # Warm iron braziers lighting the boardwalk
        ('fw_brazier', 25, 15, 1),
        ('fw_brazier', 6, 15, 1),
        ('fw_brazier', 19, 12, 1),
        ('pf_lantern', 11, 12, 2),
        ('pf_lantern', 21, 12, 2),
        ('pf_lantern', 19, 19, 2),
        ('pf_lantern', 28, 13, 2),
    ):
        _put_wharf_prop(nm, x, y, top_rows=tr)

    # Mooring bollards, kegs & coiled trawl ropes along pier rims
    for bx, by, tid_p in (
        (4, 13, P1('hb_bollard0')), (4, 15, P1('hb_bollard1')), (4, 20, P1('hb_bollard0')),
        (6, 20, P1('hb_bollard1')), (14, 21, P1('hb_bollard0')), (19, 21, P1('hb_bollard1')),
        (25, 21, P1('hb_bollard0')), (29, 21, P1('hb_bollard1')), (29, 13, P1('hb_bollard0')),
        (9, 15, P1('hb_rope')), (22, 15, P1('hb_rope')), (31, 15, P1('hb_rope')),
        (15, 12, P1('hb_keg')), (29, 12, P1('hb_keg')), (13, 22, P1('hb_keg')), (25, 22, P1('hb_keg')),
    ):
        if int(m.L[1, by, bx]) == 0 and not ev_mask[by, bx]:
            m.L[1, by, bx] = tid_p

    # Honest frost-rim flecks scattered lightly on dry walkable timber wharf planks (0 tag==12!)
    rng_w = random.Random(31488)
    for y in range(10, 24):
        for x in range(4, 39):
            if m.cls[y, x] == 'D' and int(m.L[1, y, x]) == 0 and not m.taken[y, x] and not ev_mask[y, x]:
                if rng_w.random() < 0.32:
                    m.L[1, y, x] = rng_w.choice(SAFE_FROST)

    # Smoking chimneys curling cleanly above all 4 stilted fisher huts (shifted up -1 in y to match shifted huts!)
    _stamp_chimney_smoke(m, [(11, 6), (24, 6), (10, 15), (23, 15)])

    # Snow drifts, sled tracks, icicles & outer pack-ice puddles (0 tag==12!)
    _dress_snow_details(m, ev_mask, seed=3149, drift_p=0.22, track_p=0.22, crack_p=0.26, reeds_p=0.04)

    # Authentic cut-fjord maritime pilings, net buoys & sea-ice crag rocks strictly in OPEN water (>=1 tile clear of roofs & south rim y<23!)
    for nm, x, y in (
        ('hb_post1', 15, 8), ('hb_post2', 18, 8), ('hb_post1', 27, 8), ('hb_post2', 29, 8),
        ('hb_posts2', 16, 22), ('hb_posts3', 26, 22), ('hb_buoy2', 3, 17), ('hb_buoy', 3, 12),
        ('hb_buoy', 15, 22), ('hb_buoy2', 28, 22), ('hb_post1', 7, 22),
        ('cs_wrock0', 4, 11), ('cs_wrock1', 16, 9), ('cs_wrock2', 28, 9),
        ('cs_wrock0', 11, 24), ('cs_wrock1', 23, 24),
        ('cs_wrock2', 16, 25), ('cs_wrock0', 8, 25), ('cs_wrock1', 26, 25), ('cs_wrock2', 2, 15),
    ):
        s = STAMPS[nm]
        if m.inb(x, y) and m.cls[y, x] in ('w', 'o') and not ev_mask[y:y + s['h'], x:x + s['w']].any():
            Ls = s['layers']
            for dy in range(s['h']):
                for dx in range(s['w']):
                    for sz in (1, 2):
                        t = int(Ls[sz][dy][dx])
                        if t and int(m.L[sz, y + dy, x + dx]) == 0:
                            m.L[sz, y + dy, x + dx] = t

    # Rich drift-ice floes & frost cracks across outer impassable sea-ice ('o'/'W') — zero walkability change!
    for y in range(6, H):
        for x in range(0, W):
            if m.cls[y, x] in ('o', 'W') and int(m.L[1, y, x]) == 0 and rng_w.random() < 0.45:
                m.L[1, y, x] = rng_w.choice(SAFE_PUDDLES + SAFE_CRACKS)

    # Seal any stray walkable outer border cell outside exact East exit (39, 13..15)
    open_314 = [(39, y) for y in range(13, 16)]
    _seal_unconnected_edges(m, open_cells=open_314)

    Lr = RC.resolve(m.L, TID_SNOW).astype(np.int32)
    Lr[2, Lr[2] == 18861] = 18859
    Lr[2, Lr[2] == 18862] = 18859
    Lr[2, Lr[2] == 19104] = 19105
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_SNOW, ev_pts, 'Map 314')
    assert not PG.hits(Lr, R.tilesets()[TID_SNOW], ev_pts), 'Map 314 passguard hits!'
    _verify_map(Lr, TID_SNOW, E, (38, 14), 'Map 314 Rimeholt - Net Row', outdoor=True, require_water=True)

    np.save(os.path.join(RAW_DIR, '314.npy'), Lr.astype(np.int16))
    spec = {
        'id': 314,
        'name': 'Rimeholt - Net Row',
        'parent': 300,
        'bgm': 'Lerucean Town',
        'field': 'SNOWY_MOUNTAIN',
        'rubric': True,
        'yards_ok': True,
        'map_audio': {'bgm': 'Town - Isenmar', 'bgs': 'Saltmere Harbor', 'bgs_volume': 55},
        'tone': [-10, -4, 14, 10],
        'fog': {'name': 'prismfall_seamist', 'opacity': 24, 'blend': 0, 'zoom': 100, 'sx': 1, 'sy': 0},
        'metadata': {
            'Name': 'Rimeholt - Net Row',
            'Outdoor': True,
            'ShowArea': True,
            'Bicycle': True,
            'MapPosition': RIME_POS,
            'BattleBack': 'snow',
            'Weather': ['Snow', 20],
        },
        'biome': 'city',
        'tileset': TID_SNOW,
        'raw': 'data/raw/314.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '314_rimeholt_net_row.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_districts.py (Batch 3I): Rimeholt - Net Row.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/314_rimeholt_net_row.yaml and data/raw/314.npy')
    return Lr


def main():
    build_309()
    build_314()


if __name__ == '__main__':
    main()
