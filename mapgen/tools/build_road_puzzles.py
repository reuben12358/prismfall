#!/usr/bin/env python3
"""mapgen/tools/build_road_puzzles.py — Build all nine main-path road puzzles (R1..R9).

Implements every proved room from design/PUZZLES_ROAD.md and mapgen/puzzles/road.py
directly across each chapter's walked road with:
  - 1:1 ASCII grid parity with mapgen/puzzles/road.py
  - Zero bypass & zero stranded existing events (verified via BFS + reach.py)
  - Biome-matched native stone/slate/marble floors, carved walls, and glacier/glass ice stoppers
  - 12 bespoke pixel-art puzzle sprites (pf_road_*.png) — zero magenta boxes, unmistakable states
  - Plaques placed cleanly outside south entrances on paved plaza aprons
  - Full Pause-Menu Reset Puzzle support in 007_PuzzleRooms.rb

  R1 The Four Lanterns     Ch 1  Map 527 Lacecliff Walk        (TS 56, 9x7  at ox=56, oy=22)
  R2 The Salt Crate        Ch 1  Map 528 Marram Down           (TS 56, 7x7  at ox=95, oy=29)
  R3 The Frost Pond        Ch 2  Map 552 The Dyers' Ford       (TS 53, 9x8  at ox=34, oy=53)
  R4 The Two Plates        Ch 3  Map 566 Spinners' Rise        (TS 53, 9x8  at ox=35, oy=76)
  R5 The Bog Steps         Ch 6  Map 633 The Gutterfall        (TS 58, 9x9  at ox=47, oy=51)
  R6 The Signal Gates      Ch 8  Map 661 The Ironway           (TS 60, 13x7 at ox=11, oy=31)
  R7 The Crown of Lanterns Ch 19 Map 893 The Coronation Road   (TS 55, 9x7  at ox=47, oy=39)
  R8 The Pilgrim Sinkholes Ch 19 Map 880 The Pilgrim Pass      (TS 55, 9x11 at ox=58, oy=24)
  R9 The Glass Pond        Ch 19 Map 880 The Pilgrim Pass      (TS 55, 11x10 at ox=89, oy=4)

Usage:
    python3 mapgen/tools/build_road_puzzles.py            # all nine
    python3 mapgen/tools/build_road_puzzles.py R5 R6      # only these rooms' maps
"""
import copy
import glob
import io
import os
import subprocess
import sys

import numpy as np
import yaml
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, 'mapgen')
LAY_DIR = os.path.join(MAPGEN, 'layouts')
SPEC_DIR = os.path.join(MAPGEN, 'specs')
RAW_DIR = os.path.join(MAPGEN, 'data', 'raw')
OUT_DIR = os.path.join(ROOT, 'maps_out', 'Data')

sys.path.insert(0, MAPGEN)
sys.path.insert(0, LAY_DIR)

import build as B
import puzzles
from puzzles import road as RP
import render as R
import rmarshal as M
import storylayer as SL
import trial_overlay

TAG = 'road_puzzles'

# Biome-matched native PF Rejuv tiles (zero grass floors, zero hedge walls, zero bushes on ice!):
#   floor    : dressed stone / charcoal-slate / warm marble paving (passage == 0)
#   wall     : carved granite curb / obsidian-glass / masonry / coronation plinth (passage == 15)
#   ice      : native Essentials sliding Ice (terrain_tag == 12, passage == 0)
#   ice_rock : glacier boulder (23771) or faceted ice pillar (10380) for interior # stoppers on ice
BIOME_TILES = {
    527: {'floor': 24367, 'wall': 22717, 'ice': 10396, 'ice_rock': 23771},   # TS 56 coastal stone plaza
    528: {'floor': 24367, 'wall': 22717, 'ice': 10396, 'ice_rock': 23771},   # TS 56 marram stone plaza
    552: {'floor': 24367, 'wall': 22717, 'ice': 10396, 'ice_rock': 23771},   # TS 53 frost-ford granite & glacier rocks
    566: {'floor': 24367, 'wall': 22717, 'ice': 10396, 'ice_rock': 23771},   # TS 53 weaver canyon stone plaza
    633: {'floor': 24375, 'wall': 25833, 'ice': 10396, 'ice_rock': 23771},   # TS 58 Lumen charcoal slate & obsidian-glass wall
    661: {'floor': 24367, 'wall': 20207, 'ice': 10396, 'ice_rock': 23771},   # TS 60 Ironway stone & dressed masonry
    880: {'floor': 24376, 'wall': 22717, 'ice': 23293, 'ice_rock': 23771},   # TS 55 highland marble, granite curb & high-contrast glacier rocks
    893: {'floor': 24378, 'wall': 24427, 'ice': 23293, 'ice_rock': 23771},   # TS 55 Coronation marble & gold temple plinth
}

PLACEMENTS = {
    'R1': {'map': 527, 'ox': 56, 'oy': 22, 'seal': 'col', 'flip_ew': True,
           'npc': ('R1 Cliffside Lamplighter', 'trainer_LAMP_RUNNER',
                   "Salt wind snuffs these cliff beacons every dusk. Touch one and its neighbours flip with it — light all four and the counterweight gate lifts."),
           'plaque_text': "THE FOUR LANTERNS — Light all four beacons to raise the cliff-road gate. Each lantern flips itself and its neighbours."},
    'R2': {'map': 528, 'ox': 95, 'oy': 29, 'seal': 'col', 'flip_ew': True,
           'npc': ('R2 Salt-Cart Teamster', 'trainer_HARPOONER',
                   "Lost my axle hauling brine-salt west toward Saltmere. Shove that crate onto the brass plate and the dune gate unbars right away."),
           'plaque_text': "THE SALT CRATE — Slide the heavy salt crate onto the recessed brass plate to unbar the Marram gate."},
    'R3': {'map': 552, 'ox': 34, 'oy': 53, 'seal': 'row', 'choke_y': 58,
           'npc': ('R3 Ford Ferryman', 'trainer_ISENMAR_TRENCHER',
                   "An overnight freeze turned the Dyers' Ford basin to black ice. Bank off the three glacier boulders — once your boots hit ice, you ride till rock stops you."),
           'plaque_text': "THE FROST POND — Black river ice fills the Dyers' Ford basin. Bank off the three glacier rocks to reach the north bank."},
    'R4': {'map': 566, 'ox': 35, 'oy': 76, 'seal': 'row',
           'npc': ('R4 Canyon Freight Porter', 'trainer_FOREMAN',
                   "Both brass plates need weight before the Spinners' Rise portcullis budges. Wedge a crate wrong and the wall lever resets the bay."),
           'plaque_text': "THE TWO PLATES — Push both cargo crates onto the brass plates flanking the canyon pillar to raise the north gate."},
    'R5': {'map': 633, 'ox': 47, 'oy': 51, 'seal': 'row', 'choke_y': 55,
           'npc': ('R5 Gutterfall Sluice-Keeper', 'trainer_DIRECTORATE_RECON',
                   "Mire sinkholes swallowed the old catwalk planks. Drop the first crate into the near chasm to form a bridge, then roll the second straight over its back."),
           'plaque_text': "THE BOG STEPS — Deep mire sinkholes swallow crates to form solid bridges. Fill the near row first, then carry the second crate across."},
    'R6': {'map': 661, 'ox': 11, 'oy': 31, 'seal': 'col', 'flip_ew': True,   # the road comes west from Cinderhorn (660)
           'npc': ('R6 Ironway Signalman', 'trainer_FOREMAN',
                   "Red rails stand open first; blue rails stand shut. Every split pad flips the whole junction — pick your order before you box yourself behind blue steel."),
           'plaque_text': "THE SIGNAL GATES — Red gates stand open first; blue gates stand shut. Step on the red-blue switch pads in order to clear the Ironway."},
    'R7': {'map': 893, 'ox': 47, 'oy': 39, 'seal': 'row',
           'npc': ('R7 Coronation Torchbearer', 'trainer_LANTERN_ACOLYTE',
                   "Nine lamps of the Accord guard the Coronation Road. Each beacon flips itself and the four lamps beside it — only a full crown opens the marble portcullis."),
           'plaque_text': "THE CROWN OF LANTERNS — Nine ceremonial beacons guard the Coronation Road. Lighting one flips itself and the beacons beside it. Light all nine."},
    'R8': {'map': 880, 'ox': 58, 'oy': 24, 'seal': 'col', 'flip_ew': True,
           'npc': ('R8 Pilgrim Pass Warden', 'trainer_CANTOR',
                   "Three glacial sinkhole rows bar the Pilgrim Pass. Every crate you sink buys solid timber footing for the crates behind it — plan all three tiers before pushing."),
           'plaque_text': "THE PILGRIM SINKHOLES — Three crates, three rows of glacial sinkholes. Walk each crate across the bridge the previous crate formed."},
    'R9': {'map': 880, 'ox': 89, 'oy': 4, 'seal': 'col', 'flip_ew': True, 'y_south_max': 46,
           'npc': ('R9 Glass-Basin Scout', 'trainer_ISENMAR_HIRDMAN',
                   "Step onto the glass-frozen basin from the stone alcove beside the reset lever. Bank off the dark glacier rocks — only the north-east bank breaks the slide."),
           'plaque_text': "THE GLASS POND — Step onto the glass-frozen basin from the landing beside the lever and bank off the glacier rocks to reach the north-east bank."},
}


def spec_path_for(mid):
    matches = sorted(glob.glob(os.path.join(SPEC_DIR, f'{mid}_*.yaml')))
    if not matches:
        raise FileNotFoundError(f'No spec found for map {mid}')
    return matches[0]


def load_spec(mid):
    p = spec_path_for(mid)
    for d in yaml.load_all(open(p, encoding='utf-8'), Loader=yaml.CSafeLoader):
        if isinstance(d, dict) and d.get('id') == mid:
            return os.path.basename(p), d
    raise RuntimeError(f'Map {mid} not found in {p}')


def _ev(name, at, pages):
    return {'type': 'event', 'name': name, 'at': [int(at[0]), int(at[1])], 'pages': pages}


def _plaque_ev(name, at, text):
    return _ev(name, at, [{
        'graphic': {'sprite': 'pf_box_plaque', 'dir': 'down'},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': f'pbMessage(_INTL("{text.replace(chr(34), chr(39))}"))'}],
    }])


def _npc_ev(name, sprite, at, text, face='down'):
    return _ev(name, at, [{
        'graphic': {'sprite': sprite, 'dir': face},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': f'pbMessage(_INTL("{text.replace(chr(34), chr(39))}"))'}],
    }])


def _reset_ev(rid, at):
    rkey = rid.lower()
    return _ev(f'{rid} Reset Lever', at, [{
        'graphic': {'sprite': 'pf_box_lever', 'dir': 'down'},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': f'pfp_reset(:{rkey})'}],
    }])


def _gate_ev(name, at, start_open=False, closed_sprite='pf_road_gate_stone', open_sprite=None,
             closed_msg='The stone gate stays shut.'):
    """Gate event with zero-autorun polarity and visible recessed open rails where requested."""
    closed_page = {
        'graphic': {'sprite': closed_sprite, 'dir': 'down'},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': f'pbMessage(_INTL("{closed_msg}"))'}],
    }
    open_page = {
        'trigger': 'touch',
        'through': True,
        'move': 'fixed',
        'commands': [],
    }
    if open_sprite:
        open_page['graphic'] = {'sprite': open_sprite, 'dir': 'down'}
    if start_open:
        p1 = dict(open_page)
        p2 = dict(closed_page, cond={'self': 'A'})
    else:
        p1 = dict(closed_page)
        p2 = dict(open_page, cond={'self': 'A'})
    return _ev(name, at, [p1, p2])


def _lantern_ev(rid, mid, idx, at, nr, nc, start_bits):
    """Lantern event with zero-autorun polarity & matched lit/unlit lantern pedestal sprites."""
    lit_page = {
        'graphic': {'sprite': 'pf_road_lantern_lit', 'dir': 'down'},
        'trigger': 'action',
        'move': 'fixed',
        'step_anime': True,
        'commands': [{'script': f'PrismfallPuzzles.road_lantern(:{rid.lower()}, {mid}, {idx}, {nr}, {nc}, {list(start_bits)})'}],
    }
    dark_page = {
        'graphic': {'sprite': 'pf_road_lantern_off', 'dir': 'down'},
        'trigger': 'action',
        'move': 'fixed',
        'commands': [{'script': f'PrismfallPuzzles.road_lantern(:{rid.lower()}, {mid}, {idx}, {nr}, {nc}, {list(start_bits)})'}],
    }
    if start_bits[idx]:
        p1 = dict(lit_page)
        p2 = dict(dark_page, cond={'self': 'A'})
    else:
        p1 = dict(dark_page)
        p2 = dict(lit_page, cond={'self': 'A'})
    return _ev(f'{rid} Lantern {idx}', at, [p1, p2])


def _paint_cell(arr, x, y, floor_tid, wall_tid=0):
    arr[0, y, x] = floor_tid
    arr[1, y, x] = wall_tid
    arr[2, y, x] = 0


def _clear_approach(arr, x, y, floor_tid):
    H, W = arr.shape[1], arr.shape[2]
    if 0 <= x < W and 0 <= y < H:
        arr[0, y, x] = floor_tid
        arr[1, y, x] = 0
        arr[2, y, x] = 0


def _paint_door_apron(arr, door_x, door_y, dy_out, floor_tid, evs, box):
    """Paint a clean 3-tile-wide x 2-tile-deep paved apron outside door_n or door_s
    so the approach path flows visibly straight into the open 1-tile doorway."""
    H, W = arr.shape[1], arr.shape[2]
    ox, oy, wb, hb = box
    _clear_approach(arr, door_x, door_y, floor_tid)
    for step in (1, 2):
        yy = door_y + dy_out * step
        if not (0 <= yy < H):
            continue
        for dx in (-1, 0, 1):
            xx = door_x + dx
            if 0 <= xx < W and not (ox <= xx < ox + wb and oy <= yy < oy + hb):
                if (xx, yy) not in evs:
                    _clear_approach(arr, xx, yy, floor_tid)


def build_lantern_compound(rid, arr, ox, oy, tiles, plaque_text, existing_evs, npc_cfg=None):
    """Build R1 (1x4) or R7 (3x3) walled lantern courtyard directly on the road."""
    info = RP.ROAD[rid]
    mid = PLACEMENTS[rid]['map']
    nr, nc, start_bits, _moves = info['lanterns']
    fl, wl = tiles['floor'], tiles['wall']
    W_box = 9
    H_box = 8 if (nr, nc) == (3, 3) else 7

    for dy in range(H_box):
        for dx in range(W_box):
            x, y = ox + dx, oy + dy
            is_border = (dx == 0 or dx == W_box - 1 or dy == 0 or dy == H_box - 1)
            is_gate_row = (dy == 1 and dx != 4)
            is_door = (dx == 4 and dy in (0, 1, H_box - 1))
            if (is_border or is_gate_row) and not is_door:
                _paint_cell(arr, x, y, fl, wl)
            else:
                _paint_cell(arr, x, y, fl, 0)

    box = (ox, oy, W_box, H_box)
    door_n = (ox + 4, oy)
    door_s = (ox + 4, oy + H_box - 1)
    _paint_door_apron(arr, door_n[0], door_n[1], -1, fl, existing_evs, box)
    _paint_door_apron(arr, door_s[0], door_s[1], +1, fl, existing_evs, box)

    plaque_at = (door_s[0] - 2, oy + H_box)
    _clear_approach(arr, plaque_at[0], plaque_at[1], fl)

    evs = [
        _gate_ev(f'{rid} Gate', (ox + 4, oy + 1), start_open=False,
                 closed_sprite='pf_road_gate_stone',
                 closed_msg='The stone gate stays sealed until every lantern burns bright.'),
        _plaque_ev(f'{rid} Plaque', plaque_at, plaque_text),
    ]
    if npc_cfg:
        npc_at = (door_s[0] + 2, oy + H_box)
        if npc_at not in existing_evs:
            _clear_approach(arr, npc_at[0], npc_at[1], fl)
            evs.append(_npc_ev(npc_cfg[0], npc_cfg[1], npc_at, npc_cfg[2]))
    if (nr, nc) == (1, 4):
        coords = [(ox + 2, oy + 3), (ox + 3, oy + 3), (ox + 5, oy + 3), (ox + 6, oy + 3)]
    else:  # 3x3: leave dy=2 open walkway right in front of Gate (ox+4, oy+1)!
        coords = [(ox + 2 + c * 2, oy + 3 + r) for r in range(3) for c in range(3)]
    for idx, pos in enumerate(coords):
        evs.append(_lantern_ev(rid, mid, idx, pos, nr, nc, start_bits))

    return {
        'events': evs,
        'box': box,
        'start': [ox + 4, oy + H_box - 2, 8],
        'door_n': door_n,
        'door_s': door_s,
    }


def build_grid_compound(rid, arr, ox, oy, tiles, plaque_text, existing_evs, npc_cfg=None):
    """Build exact 1:1 ASCII grid room (R2, R3, R4, R5, R6, R8, R9) from road.py."""
    info = RP.ROAD[rid]
    mid = PLACEMENTS[rid]['map']
    rows = info['rows']
    H_box, W_box = len(rows), len(rows[0])
    fl, wl, ic, irock = tiles['floor'], tiles['wall'], tiles['ice'], tiles['ice_rock']
    is_ice_room = any('I' in row for row in rows)
    ice_rows = {r for r, row in enumerate(rows) if 'I' in row}

    start_xy = None
    exit_xy = None
    reset_rc = None
    reset_xy = None
    crates = []
    plates = []
    holes = []
    gates_d = []
    gates_r = []
    gates_b = []
    switches = []
    valid_cells = []

    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            x, y = ox + c, oy + r
            if ch == '#':
                # Inside ice ponds (R3 & R9), ONLY '#' tiles strictly inside rows that contain 'I'
                # (the actual ice basin, NOT the top/bottom granite bank walls!) become dark glacier boulders on ice!
                is_basin_rock = (is_ice_room and r in ice_rows and 1 <= c <= W_box - 2)
                if is_basin_rock:
                    _paint_cell(arr, x, y, ic, irock)
                else:
                    _paint_cell(arr, x, y, fl, wl)
            elif ch == 'I':
                _paint_cell(arr, x, y, ic, 0)
                valid_cells.append([x, y])
            else:
                _paint_cell(arr, x, y, fl, 0)
                valid_cells.append([x, y])
                if ch == 'S':
                    start_xy = (x, y)
                elif ch == 'E':
                    exit_xy = (x, y)
                elif ch == 'R':
                    reset_rc = (r, c)
                    reset_xy = (x, y)
                elif ch == 'C':
                    crates.append((x, y))
                elif ch == 'P':
                    plates.append((x, y))
                elif ch == 'H':
                    holes.append((x, y))
                elif ch == 'D':
                    gates_d.append((x, y))
                elif ch == 'r':
                    gates_r.append((x, y))
                elif ch == 'b':
                    gates_b.append((x, y))
                elif ch == 'x':
                    switches.append((x, y))

    box = (ox, oy, W_box, H_box)
    ex, ey = exit_xy
    sx, sy = start_xy

    # door_s is the start's door and door_n the exit's. Where the road comes down from the north (R5) the start sits
    # on the top row and the exit on the bottom one, and the two doors open the other way.
    turned = sy < ey
    s_out, n_out = (-1, +1) if turned else (+1, -1)
    if turned:
        door_n = (ex, oy + H_box - 1) if ey == oy + H_box - 2 else (ex, ey)
        door_s = (sx, oy) if sy == oy + 1 else (sx, sy)
    else:
        door_n = (ex, oy) if ey == oy + 1 else (ex, ey)
        door_s = (sx, oy + H_box - 1) if sy == oy + H_box - 2 else (sx, sy)
    _paint_door_apron(arr, door_n[0], door_n[1], n_out, fl, existing_evs, box)
    _paint_door_apron(arr, door_s[0], door_s[1], s_out, fl, existing_evs, box)

    # Plaque cleanly OUTSIDE the start's door (2 tiles west of door_s on paved apron!)
    px = door_s[0] - 2 if door_s[0] - 2 >= ox else door_s[0] + 2
    py = oy - 1 if turned else oy + H_box
    plaque_at = (px, py)
    _clear_approach(arr, px, py, fl)

    # Forbidden crate target cells: R, S, E, doors, plaque
    forbidden = []
    for pt in (start_xy, exit_xy, reset_xy, door_n, door_s, plaque_at):
        if pt and list(pt) not in forbidden:
            forbidden.append([int(pt[0]), int(pt[1])])
    valid_for_crates = [pt for pt in valid_cells if pt not in forbidden and tuple(pt) not in gates_d]

    evs = [_plaque_ev(f'{rid} Plaque', plaque_at, plaque_text)]
    if npc_cfg:
        nx = door_s[0] + 2 if door_s[0] + 2 < ox + W_box - 1 else door_s[0] + 1
        ny = py
        if (nx, ny) not in existing_evs and (nx, ny) != plaque_at:
            _clear_approach(arr, nx, ny, fl)
            evs.append(_npc_ev(npc_cfg[0], npc_cfg[1], (nx, ny), npc_cfg[2], 'up' if turned else 'down'))

    # Mount the solid Reset Lever on an adjacent '#' wall tile right beside R so that the R
    # floor cell itself stays 100% WALKABLE (matching road.py's proof on R2, R6, R9!).
    if reset_rc is not None:
        rr, rc = reset_rc
        lever_xy = None
        for dr, dc in ((1, 0), (-1, 0), (0, -1), (0, 1)):
            nr, nc = rr + dr, rc + dc
            if 0 <= nr < H_box and 0 <= nc < W_box and rows[nr][nc] == '#':
                cand = (ox + nc, oy + nr)
                if cand != door_s and cand != door_n:
                    lever_xy = cand
                    break
        assert lever_xy is not None, f'{rid}: no adjacent wall tile for Reset Lever next to R={reset_xy}'
        evs.append(_reset_ev(rid, lever_xy))

    for i, pp in enumerate(plates):
        evs.append(_ev(f'{rid} Plate {i}', pp, [{
            'graphic': {'sprite': 'pf_road_plate', 'dir': 'down'},
            'trigger': 'touch',
            'through': True,
            'move': 'fixed',
            'commands': [],
        }]))

    for i, gp in enumerate(gates_d):
        evs.append(_gate_ev(f'{rid} Gate {i}', gp, start_open=False,
                            closed_sprite='pf_road_gate_stone',
                            closed_msg='The gate holds until every pressure plate bears a crate.'))

    for i, gp in enumerate(gates_r):
        evs.append(_gate_ev(f'{rid} Red Gate {i}', gp, start_open=True,
                            closed_sprite='pf_road_gate_red_shut',
                            open_sprite='pf_road_gate_red_open',
                            closed_msg='The red signal gate is shut. Step on a colour switch to flip the line.'))

    for i, gp in enumerate(gates_b):
        evs.append(_gate_ev(f'{rid} Blue Gate {i}', gp, start_open=False,
                            closed_sprite='pf_road_gate_blue_shut',
                            open_sprite='pf_road_gate_blue_open',
                            closed_msg='The blue signal gate is shut. Step on a colour switch to flip the line.'))

    for i, sp in enumerate(switches):
        evs.append(_ev(f'{rid} Switch {i}', sp, [{
            'graphic': {'sprite': 'pf_road_switch', 'dir': 'down'},
            'trigger': 'touch',
            'through': True,
            'move': 'fixed',
            'commands': [{'script': f'PrismfallPuzzles.road_flip_color(:{rid.lower()}, {mid}, "{rid}")'}],
        }]))

    for i, hp in enumerate(holes):
        evs.append(_ev(f'{rid} Hole {i}', hp, [
            {
                'graphic': {'sprite': 'pf_road_pit', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pbMessage(_INTL("A deep sinkhole bars the step. Push a crate into it to bridge the gap."))'}],
            },
            {
                'cond': {'self': 'A'},
                'graphic': {'sprite': 'pf_road_pit_filled', 'dir': 'down'},
                'trigger': 'touch',
                'through': True,
                'move': 'fixed',
                'commands': [],
            },
        ]))

    if crates:
        plates_rb = '[' + ','.join(f'[{p[0]},{p[1]}]' for p in plates) + ']'
        valid_rb = '[' + ','.join(f'[{p[0]},{p[1]}]' for p in valid_for_crates) + ']'
        for i, cp in enumerate(crates):
            push_rb = (
                f'PrismfallPuzzles.road_push(:{rid.lower()}, {mid}, @event_id, "{rid}", '
                f'{valid_rb}, {plates_rb}) # moveto'
            )
            evs.append(_ev(f'{rid} Crate {i}', cp, [
                {
                    'graphic': {'sprite': 'pf_road_crate', 'dir': 'down'},
                    'trigger': 'action',
                    'move': 'fixed',
                    'commands': [{'script': push_rb}],
                },
                {
                    'cond': {'self': 'A'},
                    'trigger': 'touch',
                    'through': True,
                    'move': 'fixed',
                    'commands': [],
                },
            ]))

    return {
        'events': evs,
        'box': box,
        'start': [int(sx), int(sy), 2 if turned else 8],
        'door_n': door_n,
        'door_s': door_s,
    }


def seal_choke_wing(arr, spec, box, door_n, door_s, axis, tiles, pas, tt, mid,
                    choke_y=None, flip_ew=False, y_south_max=None):
    """Seal open walkable ground along the single choke line flanking `box` with biome-matched
    stone/obsidian parapet walls so the player cannot skirt around the puzzle, while NEVER
    touching water, buildings, or existing events (using leak-proof C-detours around ev_halo)."""
    ox, oy, wb, hb = box
    H, W = arr.shape[1], arr.shape[2]
    fl, wl = tiles['floor'], tiles['wall']
    evs = {tuple(e['at']) for e in (spec.get('events') or []) if e.get('at')
           and not str(e.get('name', '')).startswith(('R1 ', 'R2 ', 'R3 ', 'R4 ', 'R5 ', 'R6 ', 'R7 ', 'R8 ', 'R9 '))}
    ev_halo = set()
    for ex, ey in evs:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                ev_halo.add((ex + dx, ey + dy))

    def is_walkable_land(x, y):
        if not (0 <= x < W and 0 <= y < H):
            return False
        for z in (2, 1, 0):
            t = int(arr[z, y, x])
            if t == 0:
                continue
            p = int(pas[t]) if t < len(pas) else 0x0f
            tg = int(tt[t]) if t < len(tt) else 0
            if (p & 0x0f) == 0x0f or tg in (5, 6, 7):
                return False
            if (p & 0x0f) == 0:
                return True
        return False

    def seal_tile(x, y):
        if 0 <= x < W and 0 <= y < H and (x, y) not in evs and is_walkable_land(x, y):
            if not (ox <= x < ox + wb and oy <= y < oy + hb):
                arr[1, y, x] = wl
                arr[2, y, x] = 0

    if axis == 'row':
        y_mid = choke_y if choke_y is not None else (oy + hb // 2)
        x = 0
        while x < W:
            if ox <= x < ox + wb:
                x += 1
                continue
            if not is_walkable_land(x, y_mid):
                x += 1
                continue
            if (x, y_mid) not in ev_halo:
                seal_tile(x, y_mid)
                x += 1
            else:
                # Contiguous ev_halo gap [x0..x1] on y_mid -> wrap cleanly around it!
                x0 = x
                while x < W and not (ox <= x < ox + wb) and is_walkable_land(x, y_mid) and (x, y_mid) in ev_halo:
                    x += 1
                x1 = x - 1
                y_det = None
                for dy_try in (-2, 2, -3, 3):
                    yt = y_mid + dy_try
                    if 0 <= yt < H and all((xx, yt) not in ev_halo for xx in range(max(0, x0 - 1), min(W, x1 + 2))):
                        y_det = yt
                        break
                if y_det is not None:
                    for xx in range(max(0, x0 - 1), min(W, x1 + 2)):
                        seal_tile(xx, y_det)
                    step = 1 if y_det > y_mid else -1
                    for yy in range(y_mid, y_det + step, step):
                        seal_tile(x0 - 1, yy)
                        seal_tile(x1 + 1, yy)
    else:
        if flip_ew:
            # Player arrives from EAST (door_s opens EAST) and exits WEST (door_n opens WEST).
            x_north = ox + wb - 1
            x_south = ox
            assert door_n[0] < x_north and door_s[0] > x_south, f'{mid}: flipped doors {door_n}/{door_s} vs wings {x_north}/{x_south}'
            north_step, south_step = +1, -1
        else:
            # Player arrives from WEST (door_s opens WEST) and exits EAST (door_n opens EAST).
            x_north = ox
            x_south = ox + wb - 1
            assert door_n[0] > x_north and door_s[0] < x_south, f'{mid}: doors {door_n}/{door_s} vs wings {x_north}/{x_south}'
            north_step, south_step = -1, +1

        def seal_vertical_wing(col, y_start, y_end, detour_step):
            y = y_start
            while y < y_end:
                if not is_walkable_land(col, y):
                    y += 1
                    continue
                if (col, y) not in ev_halo:
                    seal_tile(col, y)
                    y += 1
                else:
                    y0 = y
                    while y < y_end and is_walkable_land(col, y) and (col, y) in ev_halo:
                        y += 1
                    y1 = y - 1
                    col_det = None
                    for k in (1, 2, 3, -1, -2, -3):
                        ct = col + k * detour_step
                        if 0 <= ct < W and all((ct, yy) not in ev_halo for yy in range(max(y_start, y0 - 1), min(y_end, y1 + 2))):
                            col_det = ct
                            break
                    if col_det is not None:
                        for yy in range(max(y_start, y0 - 1), min(y_end, y1 + 2)):
                            seal_tile(col_det, yy)
                        xs, xe = (col, col_det) if col <= col_det else (col_det, col)
                        for xx in range(xs, xe + 1):
                            if y0 - 1 >= y_start:
                                seal_tile(xx, y0 - 1)
                            if y1 + 1 < y_end:
                                seal_tile(xx, y1 + 1)

        y_lim = min(H, y_south_max) if y_south_max is not None else H
        if mid == 661 and flip_ew:
            # Stop the masonry wall cleanly at the red-tree treeline (y=46) so it never slices through trees!
            y_lim = min(y_lim, 46)
        seal_vertical_wing(x_north, 0, oy, north_step)
        seal_vertical_wing(x_south, oy + hb, y_lim, south_step)

        if mid == 661 and flip_ew:
            # Tuck wall end under the red pine canopy at (11,46) without wiping L2, seal the y=49 bush gap
            # under nt_teal_a's crown without wiping L2, keep y=47..48 & 50..53 trunks 100% intact, and
            # seal the south grass border y=54..55 with solid pas=15 woodland bushes (nt_bush0/nt_bush1)
            # instead of nt_boulder (whose top row 7149/7150 is pas=0 walkable!).
            if (x_south, 46) not in evs:
                arr[1, 46, x_south] = wl
            if (x_south, 49) not in evs:
                arr[1, 49, x_south] = 6880  # nt_bush0 (pas=15, pri=0) tucked behind nt_teal_a canopy
            for bx, by, tid in ((x_south, 54, 6880), (x_south, 55, 6881), (x_south + 1, 55, 6880)):
                if 0 <= bx < W and 0 <= by < H and (bx, by) not in evs:
                    arr[1, by, bx] = tid
                    arr[2, by, bx] = 0

        if flip_ew:
            # Exit north opens WEST; Start south opens EAST
            for dx in range(max(1, ox - 2), door_n[0] + 1):
                if oy - 1 >= 0 and (dx, oy - 1) not in evs:
                    _clear_approach(arr, dx, oy - 1, fl)
            for dx in range(door_s[0], min(W - 1, ox + wb + 2)):
                if oy + hb < H and (dx, oy + hb) not in evs:
                    _clear_approach(arr, dx, oy + hb, fl)
        else:
            # Exit north opens EAST; Start south opens WEST
            for dx in range(door_n[0], min(W - 1, ox + wb + 2)):
                if oy - 1 >= 0 and (dx, oy - 1) not in evs:
                    _clear_approach(arr, dx, oy - 1, fl)
            for dx in range(max(1, ox - 2), door_s[0] + 1):
                if oy + hb < H and (dx, oy + hb) not in evs:
                    _clear_approach(arr, dx, oy + hb, fl)

        if mid == 661 and not flip_ew:
            for yy in range(27, 31):
                arr[1, yy, 11] = wl
                arr[2, yy, 11] = 0
            for yy in (29, 30):
                for xx in range(12, 25):
                    if (xx, yy) not in evs:
                        _clear_approach(arr, xx, yy, fl)
            for xx in (12, 13):
                if arr[1, 28, xx] == 24033:
                    arr[1, 28, xx] = 0
                arr[0, 28, xx] = fl
            for xx in range(9, 19):
                if (xx, 38) not in evs:
                    _clear_approach(arr, xx, 38, fl)


BASE_RAW_COMMIT = '4ff6303'


def main():
    """all nine rooms, or only the maps of the rooms named on the command line (build_road_puzzles.py R5 R6)"""
    tsets = R.tilesets()
    named = {a.upper() for a in sys.argv[1:]}
    assert named <= set(PLACEMENTS), 'no such room: %s' % sorted(named - set(PLACEMENTS))
    maps = {PLACEMENTS[r]['map'] for r in (named or PLACEMENTS)}
    by_map = {}
    for rid, cfg in PLACEMENTS.items():
        if cfg['map'] in maps:
            by_map.setdefault(cfg['map'], []).append(rid)

    results = {}
    for mid, rids in sorted(by_map.items()):
        spec_fname, spec = load_spec(mid)
        tid = spec['tileset']
        pas, tt = tsets[tid]['passages'], tsets[tid]['terrain_tags']
        raw_path = os.path.join(RAW_DIR, f'{mid}.npy')
        # Always restore clean pre-road-puzzle base raw terrain before stamping R1..R9!
        base = subprocess.run(['git', 'show', f'{BASE_RAW_COMMIT}:mapgen/data/raw/{mid}.npy'], cwd=ROOT, check=True,
                              capture_output=True).stdout
        arr = np.load(io.BytesIO(base)).astype(np.int32)
        tiles = BIOME_TILES[mid]
        existing_evs = {tuple(e['at']) for e in (spec.get('events') or []) if e.get('at')
                        and not str(e.get('name', '')).startswith(('R1 ', 'R2 ', 'R3 ', 'R4 ', 'R5 ', 'R6 ', 'R7 ', 'R8 ', 'R9 '))}

        map_events = []
        for rid in rids:
            cfg = PLACEMENTS[rid]
            info = RP.ROAD[rid]
            if 'lanterns' in info:
                res = build_lantern_compound(rid, arr, cfg['ox'], cfg['oy'], tiles, cfg['plaque_text'], existing_evs, cfg.get('npc'))
            else:
                res = build_grid_compound(rid, arr, cfg['ox'], cfg['oy'], tiles, cfg['plaque_text'], existing_evs, cfg.get('npc'))
            seal_choke_wing(arr, spec, res['box'], res['door_n'], res['door_s'], cfg['seal'],
                            tiles, pas, tt, mid, choke_y=cfg.get('choke_y'),
                            flip_ew=cfg.get('flip_ew', False), y_south_max=cfg.get('y_south_max'))
            map_events.extend(res['events'])
            results[rid] = (mid, res)
            print(f'Placed {rid} ({info["name"]}) on Map {mid} at {res["box"]} | start={res["start"]} | events={len(res["events"])}')

        np.save(raw_path, arr)
        SL.patch(spec_fname, mid, map_events, tag=TAG)

    print('Building %d road-puzzle map(s)...' % len(by_map))
    targets = set(by_map.keys())
    specs = []
    for f in sorted(glob.glob(os.path.join(SPEC_DIR, '*.yaml'))):
        for s in yaml.load_all(open(f, encoding='utf-8'), Loader=yaml.CSafeLoader):
            if s:
                s['_file'] = os.path.basename(f)
                specs.append(s)
    for mod in puzzles.modules():
        for mid, evs in getattr(mod, 'EVENTS', {}).items():
            for s in specs:
                if s['id'] == mid:
                    s.setdefault('events', [])
                    s['events'] = list(s['events']) + copy.deepcopy(evs)
    trial_overlay.apply(specs, B.cell_passable, tsets)
    ctx = B.Ctx()
    for s in specs:
        B.prepare(s, ctx)
    for s in specs:
        if s['id'] not in targets:
            continue
        m = B.build_map(s, ctx)
        out = os.path.join(OUT_DIR, 'Map%03d.rxdata' % s['id'])
        M.dump_file(m, out)
        m2 = M.load_file(out)
        assert m2.width == m.width and len(m2.events) == len(m.events)
        print(f'built {s["id"]:3d} {s["name"]:<30} {m.width}x{m.height} ts={m.tileset_id} events={len(m.events)}')

    # Emit updated 007_PuzzleRooms.rb directly
    rb_out = os.path.join(ROOT, 'maps_out', 'Plugins', 'Prismfall Maps', '007_PuzzleRooms.rb')
    with open(rb_out, 'w', encoding='utf-8') as f:
        f.write(puzzles.ruby_registry())
    print(f'Wrote {rb_out}')

    # Render 3x3 Visual QA JPEG sheet (512x384 viewport centered on each of R1..R9!)
    sheet = Image.new('RGB', (512 * 3, 384 * 3), (20, 20, 26))
    draw = ImageDraw.Draw(sheet)
    rendered_cache = {}
    for idx, rid in enumerate(r for r in ('R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9') if r in results):
        mid, res = results[rid]
        if mid not in rendered_cache:
            m2 = M.load_file(os.path.join(OUT_DIR, 'Map%03d.rxdata' % mid))
            rendered_cache[mid] = R.render(m2).convert('RGB')
        img = rendered_cache[mid]
        ox, oy, wb, hb = res['box']
        cx, cy = ox + wb // 2, oy + hb // 2
        mw, mh = img.size[0] // 32, img.size[1] // 32
        x0 = max(0, min(mw - 16, cx - 8))
        y0 = max(0, min(mh - 12, cy - 6))
        crop = img.crop((x0 * 32, y0 * 32, (x0 + 16) * 32, (y0 + 12) * 32))
        col, row = idx % 3, idx // 3
        sheet.paste(crop, (col * 512, row * 384))
        draw.rectangle([col * 512 + 4, row * 384 + 4, col * 512 + 245, row * 384 + 24], fill=(0, 0, 0))
        draw.text((col * 512 + 10, row * 384 + 8), f'{rid} (Map {mid}) {RP.ROAD[rid]["name"]}', fill=(255, 240, 140))
    qa_path = '/tmp/qa_road_puzzles_r1_r9_v5.jpg'
    sheet.save(qa_path, quality=88)
    print(f'Saved Visual QA sheet {qa_path} ({os.path.getsize(qa_path)} bytes)')


if __name__ == '__main__':
    main()
