#!/usr/bin/env python3
"""mapgen/layouts/rimeholt_gym.py — Act 3 Batch 3I: Anja's Frozen Lake Gym 10 (310, 311, 312, 313, 315, 316).

Builds all 6 Lake Hall Gym 10 maps to First-Pass Critic Gold Standard:
  - 310 Rimeholt Gym - Entrance         ("Boathouse" — TEACH, 21x17, TS 59, :FROZEN_LAKE)
  - 311 Rimeholt Gym - Puzzle Room 1    ("Ice Hall" — TWIST, 29x25, puzzle 13x11 @(8,7), TS 59, :FROZEN_LAKE)
  - 312 Rimeholt Gym - Puzzle Room 2    ("Crackwalk" — COMBINE, 29x25, puzzle 13x11 @(8,7), TS 59, :FROZEN_LAKE)
  - 313 Rimeholt Gym - Warden Arena     (Anja Sorrel — single battle, Badge 10 + TM13, 21x17, TS 59, :FROZEN_LAKE)
  - 315 Rimeholt Gym - The Sounding     (MASTERY — 21x17, puzzle 15x13 @(3,2), TS 59, :FROZEN_LAKE)
  - 316 Rimeholt Gym - Under-Ice Grotto (Subterranean fall cavern w/ return ladder, 19x15, TS 57, :FROZEN_LAKE)

Canonical flags (Gym 10 block 350..354 — ZERO collisions repo-wide):
  - S350 (G10_HALL), S351 (G10_CRACKWALK), S352 (G10_SOUNDING), S301 (PUZZLE_SKIP)
  - V350 (G10_FALLS — hint tiers), V351 (G10_RETURN_ROOM — 316 climb-out room ID)
  - Crack x,y one-hot self switches: none=intact, A=cracked, B=broken hole, C=plugged rough ice
  - Sliding blocks: Block N (dir_fix: true, trigger: touch, PrismfallPuzzles.slide + pfp_save(:g10_<room>))

Run:
  /usr/bin/python3 -I mapgen/layouts/rimeholt_gym.py
"""
import os
import random
import subprocess
import sys
import tempfile
from collections import deque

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
from cavekit import Cave, FLOOR, TER, MASS

from rimeholt_town import (
    RIME_POS, SPEC_DIR, RAW_DIR,
    GLACIER_9, GLACIER_CENTER, SAFE_CRACKS, SAFE_FROST,
    _make_npc, _sign, _check_ruby_syntax,
)
from whalebone_keep import NordicKeep, TID_MANOR, TID_CAVE, _assert_braziers_intact

FIELD = 'FROZEN_LAKE'

# Canonical Gym 10 Flags (verified 0 collisions in design/FLAGS.md, mapgen/flags.yaml, and all specs!)
S_HALL_DONE = 350       # G10_HALL (311 cleared)
S_CRACKWALK_DONE = 351  # G10_CRACKWALK (312 cleared)
S_SOUNDING_DONE = 352   # G10_SOUNDING (315 Mastery cleared)
S_PUZZLE_SKIP = 301     # PUZZLE_SKIP password mirror
V_FALLS = 350           # G10_FALLS (total falls -> Liv hint tiers & Net-Mender reaction)
V_RETURN_ROOM = 351     # G10_RETURN_ROOM (stores 310/311/312/315 for 316 climb-out ladder)

# Verified Live Tileset 59 / 57 Tile IDs (visually audited!)
T_SLIDE_ICE = 10396          # tag==12 (:Ice), pas==0, pri==0 — gleaming cyan diagonal-sheen sliding ice!
T_SAFE_ICE = 10398           # tag==0, pas==0, pri==0 — matching luminous non-sliding arena ice!
T_SAFE_SHIMMER = 10397       # tag==0, pas==0, pri==0 — bright frozen-lake shimmer border!
T_ROCK_STOP_0 = 23771        # L_rock0: tag==0, pas==15 — dark slate glacier rock stopper (high contrast on cyan ice!)
T_ROCK_STOP_1 = 23772        # L_rock1: tag==0, pas==15 — secondary dark slate glacier rock stopper
T_ICE_BLOCK = 10380          # tag==0, pas==15 — glistening faceted sky-blue sliding ice block (unmistakably distinct from rocks!)
T_LADDER = 24275             # mn_ladder: tag==0, pas==0 — wooden climb-out ladder in 316 Under-Ice Grotto
T_DOOR_WOOD = 24366          # mn_door: tag==0, pas==15 — warm Nordic wooden double-door on north walls (y=3)
T_DOOR_MAT = 24162           # mn_rugB_c2: tag==0, pas==0 — royal-blue Nordic medallion doorway mat
T_CURB_WALL = 22717          # nr_wall_m: tag==0, pas==15 — carved Nordic granite curb framing sunken ice ponds
T_CURB_WEST = 22716          # nr_wall_w: tag==0, pas==15
T_CURB_EAST = 22718          # nr_wall_e: tag==0, pas==15
T_CURB_VERT = 22719          # nr_wall_v: tag==0, pas==15
T_RETURN_ROPE = 20298        # hb_rope:   tag==0, pas==15 — coiled return sled-rope on North Landings

# Exact canonical puzzle grids (verified by independent Python BFS below!)
GRID_310 = [
    '#####E###',   # y0: E at local (5,0) -> room (11,5)
    '#...#...#',   # y1: Rock 1 at local (4,1) -> room (10,6)
    'Pc......#',   # y2: Dry Pearl dock P(0,2) -> room (6,7), Crack c(1,2) -> room (7,7)
    '#.......#',   # y3
    '#.......#',   # y4
    '#..#....#',   # y5: Rock 2 at local (3,5) -> room (9,10)
    '####F####',   # y6: F at local (4,6) -> room (10,11)
]

GRID_311 = [
    '######E######',   # y0: E (6,0) -> room (14,7)
    '##..........#',
    '#..#.#...c.##',
    '#...#.c##...#',
    '#.....#.....#',
    '##.c........#',
    '#.....c.....#',
    '#.#......#.##',
    '#...........#',
    '#...#....c.##',
    '######F######',   # y10: F (6,10) -> room (14,17)
]

GRID_312 = [
    '##########E##',   # y0: E (10,0) -> room (18,7)
    '##.....##...#',
    '#....##.#...#',
    '#.........#.#',
    '#....B...c.c#',   # B1 (5,4) -> room (13,11)
    '#...##......#',   # (5,5)->(13,12) wall trims useless downward B1 states: 21,180 -> 4,525 (<= 16,384 budget!), exact 16-move route preserved!
    '#...........#',
    '#c..#B....#.#',   # B2 (5,7) -> room (13,14)
    '#.......#...#',
    '#c..........#',
    '######F######',   # y10: F (6,10) -> room (14,17)
]

GRID_315 = [
    '##########E####', # y0: E (10,0) -> room (13,4)
    '#.#...........#',
    '#........#....#',
    '#...#...B.....#', # B1 (8,3) -> room (11,7)
    '#.......#c...##',
    '#....c........#',
    '#.#.B..#..#...#', # B2 (4,6) -> room (7,10)
    '##.........c###',
    '#.....#c...#..#',
    '#.#.c.B...c...#', # B3 (6,9) -> room (9,13)
    '#....#...#....#',
    '#......c.....c#',
    '#######F#######', # y12: F (7,12) -> room (10,16)
]


# =================================================================================================
# Independent Python BFS Solver & Verification Suite (Runs on Every Build!)
# =================================================================================================
def _bfs_solve(lines, start_ch='F', goal_ch='E', allow_push=True, forbid_cracks=False):
    dirs = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}
    grid = [list(r) for r in lines]
    H, W = len(grid), len(grid[0])
    start = goal = None
    cracks, blocks = [], []
    for y in range(H):
        for x in range(W):
            ch = grid[y][x]
            if ch == start_ch:
                start = (x, y)
            elif ch == goal_ch:
                goal = (x, y)
            elif ch == 'c':
                cracks.append((x, y))
                grid[y][x] = '.'
            elif ch == 'B':
                blocks.append((x, y))
                grid[y][x] = '.'
    cidx = {p: i for i, p in enumerate(cracks)}
    init = (start, (0,) * len(cracks), tuple(blocks))
    q = deque([(init, [])])
    seen = {init}
    while q:
        ((px, py), cs, blks), path = q.popleft()
        if (px, py) == goal:
            return path, cs, blks
        bset = {b: i for i, b in enumerate(blks) if b is not None}
        for dn, (dx, dy) in dirs.items():
            nx, ny = px + dx, py + dy
            if not (0 <= nx < W and 0 <= ny < H) or grid[ny][nx] == '#':
                continue
            if (nx, ny) in bset:
                if not allow_push:
                    continue
                bi = bset[(nx, ny)]
                bx, by = nx, ny
                ncs = list(cs)
                cons = False
                moved = False
                while True:
                    tx, ty = bx + dx, by + dy
                    if not (0 <= tx < W and 0 <= ty < H) or grid[ty][tx] != '.':
                        break
                    if (tx, ty) in bset and bset[(tx, ty)] != bi:
                        break
                    bx, by = tx, ty
                    moved = True
                    ci = cidx.get((bx, by))
                    if ci is not None and ncs[ci] == 2:
                        ncs[ci] = 3
                        cons = True
                        break
                if moved:
                    nb = list(blks)
                    nb[bi] = None if cons else (bx, by)
                    ns = ((px, py), tuple(ncs), tuple(nb))
                    if ns not in seen:
                        seen.add(ns)
                        q.append((ns, path + [f'[{dn}]']))
                continue
            cx, cy = px, py
            ncs = list(cs)
            fell = False
            bad = False
            while True:
                tx, ty = cx + dx, cy + dy
                if not (0 <= tx < W and 0 <= ty < H) or grid[ty][tx] == '#' or (tx, ty) in bset:
                    break
                cx, cy = tx, ty
                if grid[cy][cx] in ('F', 'E', 'P'):
                    break
                ci = cidx.get((cx, cy))
                if ci is not None:
                    if forbid_cracks:
                        bad = True
                        break
                    if ncs[ci] == 0:
                        ncs[ci] = 1
                    elif ncs[ci] in (1, 2):
                        ncs[ci] = 2
                        fell = True
                        break
                    elif ncs[ci] == 3:
                        break
            if bad:
                continue
            ns = (start if fell else (cx, cy), tuple(ncs), blks)
            if ns not in seen:
                seen.add(ns)
                q.append((ns, path + [dn + ('(FALL)' if fell else '')]))
    return None, None, None


def verify_all_gym10_solvers():
    p310_fe, cs310, _ = _bfs_solve(GRID_310, 'F', 'E', allow_push=False, forbid_cracks=True)
    p310_ef, _, _ = _bfs_solve(GRID_310, 'E', 'F', allow_push=False, forbid_cracks=True)
    p310_fp, cs310_p, _ = _bfs_solve(GRID_310, 'F', 'P', allow_push=False, forbid_cracks=False)
    assert p310_fe == ['U', 'R', 'U', 'L', 'U'], f'310 F->E mismatch: {p310_fe}'
    assert p310_ef == ['D', 'L', 'D'], f'310 E->F mismatch: {p310_ef}'
    assert p310_fp == ['U', 'L'] and cs310_p == (1,), f'310 F->P mismatch: {p310_fp}, {cs310_p}'

    p311, _, _ = _bfs_solve(GRID_311, allow_push=False)
    assert len(p311) == 17 and ' '.join(p311) == 'U R U L U L D L D R U L D R U R U', f'311 mismatch: {p311}'
    p311_nc, _, _ = _bfs_solve([r.replace('c', '.') for r in GRID_311], allow_push=False)
    assert len(p311_nc) == 13, f'311 ignoring cracks should be 13, got {len(p311_nc)}'

    p312_np, _, _ = _bfs_solve(GRID_312, allow_push=False)
    assert p312_np is None, '312 must be unsolvable without pushing!'
    p312, _, _ = _bfs_solve(GRID_312, allow_push=True)
    assert len(p312) == 16 and ' '.join(p312) == 'U L U R D [R] L D R U [U] U L U R U', f'312 mismatch: {p312}'

    p315_np, _, _ = _bfs_solve(GRID_315, allow_push=False)
    assert p315_np is None, '315 must be unsolvable without pushing!'
    p315, _, _ = _bfs_solve(GRID_315, allow_push=True)
    pushes_315 = sum(1 for a in p315 if a.startswith('['))
    assert len(p315) == 33 and pushes_315 == 6, f'315 mismatch: {len(p315)} ({pushes_315} pushes) {p315}'
    assert ' '.join(p315) == 'U R U R D L [L] D L [L] L U [U] L D R U [U] [L] U L D R U R [R] D R D R U L U'

    print('BFS PROOFS OK:')
    print(f'  310 Boathouse: F->E={len(p310_fe)} ({" ".join(p310_fe)}), E->F={len(p310_ef)} ({" ".join(p310_ef)}), F->Pearl={len(p310_fp)} ({" ".join(p310_fp)}, crack=1)')
    print(f'  311 Ice Hall:  {len(p311)} slides ({" ".join(p311)}) [ignoring cracks={len(p311_nc)}]')
    print(f'  312 Crackwalk: {len(p312)} actions ({" ".join(p312)}) [no-push=None]')
    print(f'  315 Sounding:  {len(p315)} actions / {pushes_315} pushes ({" ".join(p315)}) [no-push=None]')


# =================================================================================================
# Shared Lake Hall Architecture, Runtime Bootstrap, Crack/Block Factories & Strict Validators
# =================================================================================================
def _new_lake_hall(W, H, seed):
    for base_k, new_k in (('cvF', 'cvF2'), ('cvB', 'cvB2')):
        K.KITS[new_k] = dict(K.KITS[base_k], rows=[K.KITS[base_k]['rows'][0], K.KITS[base_k]['rows'][2]])
    m = NordicKeep(W, H, seed=seed, tid=TID_MANOR)
    m.kit = {'default': 'cvF2', TER: 'cvB2'}
    m.rooms.append((0, 0, W - 1, H - 1, 'T', 'T'))
    return m


def _put_stamp(m, name, x, y, top_rows=1, solid=True):
    Ls = STAMPS[name]['layers']
    h, w = len(Ls[0]), len(Ls[0][0])
    for dy in range(h):
        for dx in range(w):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for sz in (0, 1, 2):
                t = int(Ls[sz][dy][dx])
                if t:
                    tz = 2 if (dy < top_rows or sz == 2) else 1
                    m.late.append((tz, xx, yy, t))
            if solid and dy >= top_rows:
                m.taken[yy, xx] = True


def _paint_blue_runner(m, x0, y0, x1, y1, medallion=False):
    """Paint royal-blue Isenmar Nordic woven runner on L1 (pas=0x0) cleanly across exit carpets & aisles."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y):
                continue
            t = (y == y0)
            b = (y == y1)
            l = (x == x0)
            r = (x == x1)
            if t and l: k = 'nw'
            elif t and r: k = 'ne'
            elif b and l: k = 'sw'
            elif b and r: k = 'se'
            elif t: k = 'n'
            elif b: k = 's'
            elif l: k = 'w'
            elif r: k = 'e'
            else: k = 'c'
            m.L[1, y, x] = P1('mn_rugB_' + k)
    if medallion and (x1 - x0) >= 2 and (y1 - y0) >= 2:
        m.L[1, (y0 + y1) // 2, (x0 + x1) // 2] = P1('mn_rugB_c2')


def _gym10_runtime_event():
    """Save/reload-proof parallel bootstrap defining ::PrismfallGym10 & official step hooks (ZERO bare return!).
    Solves Essentials v21.1 P0-1 (mid-slide crack step hook), P0-2 (ice-safe block passability),
    P1-1 (movedEvents cleanup), and P0-P2-1 (:on_player_step_taken_can_transfer + pure visual Crack pages so
    Confirm/A never self-shatters A or swallows adjacent Block pushes from plugged C!).
    Zero conflict if Claude later promotes 019_Gym10Ice.rb into mapgen/ruby/ (guarded by unless defined?(::PrismfallGym10)).
    """
    runtime_ruby = (
        'unless defined?(::PrismfallGym10)\n'
        '  mod = Module.new do\n'
        '    module_function\n'
        '    def queue_fall(mid, ev_id, shattered)\n'
        '      @pending_fall = [mid, ev_id, shattered]\n'
        '    end\n'
        '    def consume_fall\n'
        '      f = @pending_fall\n'
        '      @pending_fall = nil\n'
        '      f\n'
        '    end\n'
        '    def tile_passable_ice?(x, y, d)\n'
        '      if !$game_map || !$game_map.valid?(x, y)\n'
        '        false\n'
        '      else\n'
        '        bit = (1 << ((d / 2) - 1)) & 0x0f\n'
        '        res = nil\n'
        '        [2, 1, 0].each do |i|\n'
        '          next if !res.nil?\n'
        '          tid = $game_map.data[x, y, i]\n'
        '          next if tid == 0\n'
        '          pas = $game_map.passages[tid]\n'
        '          if (pas & bit) != 0 || (pas & 0x0f) == 0x0f\n'
        '            res = false\n'
        '          elsif $game_map.priorities[tid] == 0\n'
        '            res = true\n'
        '          end\n'
        '        end\n'
        '        res.nil? ? true : res\n'
        '      end\n'
        '    end\n'
        '    def can_slide_ice_block?(ev, dir)\n'
        '      dx, dy = PrismfallPuzzles::DIRS[dir] || [0, 0]\n'
        '      if !ev || (dx == 0 && dy == 0)\n'
        '        false\n'
        '      else\n'
        '        nx = ev.x + dx\n'
        '        ny = ev.y + dy\n'
        '        $game_map.valid?(nx, ny) &&\n'
        '          $game_map.terrain_tag(nx, ny).ice &&\n'
        '          !($game_player.x == nx && $game_player.y == ny) &&\n'
        '          tile_passable_ice?(ev.x, ev.y, dir) &&\n'
        '          tile_passable_ice?(nx, ny, 10 - dir) &&\n'
        '          !PrismfallPuzzles.blocked_by_event?(nx, ny, [ev])\n'
        '      end\n'
        '    end\n'
        '    def push_block(ev, save_key, block_names)\n'
        '      if !ev || ($PokemonGlobal && $PokemonGlobal.ice_sliding)\n'
        '        0\n'
        '      else\n'
        '        dir = $game_player.direction\n'
        '        if !can_slide_ice_block?(ev, dir)\n'
        '          0\n'
        '        else\n'
        '          pbSEPlay("Strength push", 80, 115)\n'
        '          n = 0\n'
        '          while n < 64 && can_slide_ice_block?(ev, dir)\n'
        '            PrismfallPuzzles.shift(ev, dir)\n'
        '            PrismfallPuzzles.wait_while { ev.moving? }\n'
        '            n += 1\n'
        '            cr = PrismfallPuzzles.event_at(ev.x, ev.y, "Crack")\n'
        '            if cr && PrismfallPuzzles.self_switch(cr, "B") && !PrismfallPuzzles.self_switch(cr, "C")\n'
        '              PrismfallPuzzles.set_self_switch(cr, "A", false)\n'
        '              PrismfallPuzzles.set_self_switch(cr, "B", false)\n'
        '              PrismfallPuzzles.set_self_switch(cr, "C", true)\n'
        '              PrismfallPuzzles.set_self_switch(ev, "A", true)\n'
        '              pbSEPlay("Battle damage weak", 90, 95)\n'
        '              $game_map.need_refresh = true\n'
        '              $game_map.refresh\n'
        '              break\n'
        '            end\n'
        '          end\n'
        '          pfp_save(save_key, block_names) if n > 0\n'
        '          n\n'
        '        end\n'
        '      end\n'
        '    end\n'
        '    def reset_room(fx, fy, save_key = nil, block_homes = [])\n'
        '      @pending_fall = nil\n'
        '      pbFadeOutIn do\n'
        '        $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '        $game_player.walk_anime = true if $game_player\n'
        '        PrismfallPuzzles.events("Crack").each do |ce|\n'
        '          ["A", "B", "C"].each { |k| PrismfallPuzzles.set_self_switch(ce, k, false) }\n'
        '        end\n'
        '        pfp_forget(save_key) if save_key\n'
        '        mid = $game_map.map_id\n'
        '        block_homes.each do |bname, bx, by|\n'
        '          be = PrismfallPuzzles.event(bname)\n'
        '          if be\n'
        '            PrismfallPuzzles.set_self_switch(be, "A", false)\n'
        '            if defined?($PokemonMap) && $PokemonMap\n'
        '              $PokemonMap.movedEvents.delete([mid, be.id]) if $PokemonMap.respond_to?(:movedEvents) && $PokemonMap.movedEvents\n'
        '              $PokemonMap.erasedEvents.delete([mid, be.id]) if $PokemonMap.respond_to?(:erasedEvents) && $PokemonMap.erasedEvents\n'
        '            end\n'
        '            be.moveto(bx, by)\n'
        '          end\n'
        '        end\n'
        '        $game_player.moveto(fx, fy)\n'
        '        $game_player.direction = 8\n'
        '        $game_player.straighten\n'
        '        $game_map.need_refresh = true\n'
        '        $game_map.refresh\n'
        '      end\n'
        '    end\n'
        '  end\n'
        '  ::Object.const_set(:PrismfallGym10, mod)\n'
        '  EventHandlers.add(:on_step_taken, :prismfall_gym10_cracks, proc { |event|\n'
        '    next if !$scene.is_a?(Scene_Map) || event != $game_player || !$game_map\n'
        '    mid = $game_map.map_id\n'
        '    next if ![310, 311, 312, 315].include?(mid)\n'
        '    cr = PrismfallPuzzles.event_at($game_player.x, $game_player.y, "Crack")\n'
        '    next if !cr\n'
        '    a = PrismfallPuzzles.self_switch(cr, "A")\n'
        '    b = PrismfallPuzzles.self_switch(cr, "B")\n'
        '    c = PrismfallPuzzles.self_switch(cr, "C")\n'
        '    if c\n'
        '      if $PokemonGlobal && $PokemonGlobal.ice_sliding\n'
        '        $PokemonGlobal.ice_sliding = false\n'
        '        $game_player.walk_anime = true\n'
        '        $game_player.straighten\n'
        '        pbSEPlay("Player bump", 65, 110)\n'
        '      end\n'
        '    elsif a || b\n'
        '      if $PokemonGlobal\n'
        '        $PokemonGlobal.ice_sliding = false\n'
        '        $game_player.walk_anime = true\n'
        '        $game_player.straighten\n'
        '      end\n'
        '      PrismfallGym10.queue_fall(mid, cr.id, a && !b)\n'
        '    else\n'
        '      PrismfallPuzzles.set_self_switch(cr, "A", true)\n'
        '      pbSEPlay("Mirror Crack", 75, 115)\n'
        '      cr.refresh\n'
        '    end\n'
        '  })\n'
        '  EventHandlers.add(:on_player_step_taken_can_transfer, :prismfall_gym10_fall, proc { |handled|\n'
        '    next if handled[0]\n'
        '    fall = PrismfallGym10.consume_fall\n'
        '    next if !fall\n'
        '    mid, ev_id, shattered = fall\n'
        '    handled[0] = true\n'
        '    if shattered\n'
        '      $game_self_switches[[mid, ev_id, "A"]] = false\n'
        '      $game_self_switches[[mid, ev_id, "B"]] = true\n'
        '      pbSEPlay("Field Shatter", 85, 105)\n'
        '      $game_map.need_refresh = true\n'
        '      $game_map.refresh\n'
        '      msg = _INTL("The ice gives way!")\n'
        '    else\n'
        '      pbSEPlay("Anim/Water2", 85, 100)\n'
        '      msg = _INTL("You drop through the broken ice hole!")\n'
        '    end\n'
        f'    $game_variables[{V_FALLS}] = $game_variables[{V_FALLS}].to_i + 1\n'
        f'    $game_variables[{V_RETURN_ROOM}] = mid\n'
        '    $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '    $game_player.walk_anime = true if $game_player\n'
        '    pbMessage(msg)\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id    = 316\n'
        '      $game_temp.player_new_x         = 9\n'
        '      $game_temp.player_new_y         = 8\n'
        '      $game_temp.player_new_direction = 2\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  })\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Gym10IceRuntime',
        'at': [0, 0],
        'pages': [{
            'trigger': 'parallel',
            'through': True,
            'commands': [{'script': runtime_ruby}, {'wait': 30}],
        }],
    }


def _crack_event(x, y, map_id):
    """4-state one-hot Crack x,y pure-visual sprite event using custom high-contrast pf_ice_crack.png:
      down  (none) = crisp steel-blue hairline star-crack (unmistakable on cyan ice!)
      left  (A)    = bold dark-indigo spiderweb crack (1 pass left -> next step queues fall!)
      right (B)    = obsidian jagged water hole (next step queues drop to 316!)
      up    (C)    = frosted rough-ice rubble plug (stops slides cleanly!)
    All 4 pages use trigger='touch', through=True, dir_fix=True, commands=[] so:
      1) Confirm/A (check_event_trigger_here([0])) NEVER matches Crack (no self-shatter on A, no swallowed Block pushes from C!),
      2) Touch triggers are harmless no-ops (ZERO Visit-1 double-triggers),
      3) :prismfall_gym10_cracks + :prismfall_gym10_fall own all crack transitions and 316 drops atomically!
    """
    _ = map_id
    return {
        'type': 'event',
        'name': f'Crack {x},{y}',
        'at': [x, y],
        'pages': [
            {
                'graphic': {'sprite': 'pf_ice_crack', 'dir': 'down'},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'commands': [],
            },
            {
                'cond': {'self': 'A'},
                'graphic': {'sprite': 'pf_ice_crack', 'dir': 'left'},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'commands': [],
            },
            {
                'cond': {'self': 'B'},
                'graphic': {'sprite': 'pf_ice_crack', 'dir': 'right'},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'commands': [],
            },
            {
                'cond': {'self': 'C'},
                'graphic': {'sprite': 'pf_ice_crack', 'dir': 'up'},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'commands': [],
            },
        ],
    }


def _block_event(idx, x, y, save_key, all_block_names):
    """Pushable sliding ice block using PrismfallGym10.push_block (action trigger = ZERO accidental push on slide impact!)."""
    names_rb = '[' + ', '.join(f'"{n}"' for n in all_block_names) + ']'
    ruby = f'PrismfallGym10.push_block(get_self, :{save_key}, {names_rb}) if defined?(::PrismfallGym10)'
    return {
        'type': 'event',
        'name': f'Block {idx}',
        'at': [x, y],
        'pages': [
            {
                'graphic': {'tile': T_ICE_BLOCK},
                'trigger': 'action',
                'through': False,
                'dir_fix': True,
                'commands': [{'script': ruby}],
            },
            {
                'cond': {'self': 'A'},
                'trigger': 'touch',
                'through': True,
                'commands': [],
            },
        ],
    }


def _liv_apprentice_event(at, map_id, room_title, f_pos, e_landing, clear_sw, hints, save_key=None, block_homes=(), facing='left'):
    """Apprentice Liv (Anja's granddaughter): 3-tier hints (V350), full room reset via PrismfallGym10.reset_room, cleared/skip shortcut."""
    def _esc(s):
        return s.replace('\\', '\\\\').replace('"', '\\"')

    save_arg = f':{save_key}' if save_key else 'nil'
    homes_rb = '[' + ', '.join(f'["{bn}", {bx}, {by}]' for bn, bx, by in block_homes) + ']'
    def _hblock(h):
        items = list(h) if isinstance(h, (list, tuple)) else [h]
        return ''.join(f'    pbMessage(_INTL("Liv: {_esc(it)}"))\n' for it in items)

    b0, b1, b2 = (_hblock(h) for h in hints)
    fx, fy = f_pos
    ex, ey = e_landing
    ruby = (
        f'falls = $game_variables[{V_FALLS}].to_i\n'
        f'cleared = $game_switches[{clear_sw}]\n'
        f'can_skip = $game_switches[{S_PUZZLE_SKIP}] || (defined?(PrismfallPuzzles) && PrismfallPuzzles.skip?)\n'
        f'pbMessage(_INTL("Liv: Welcome to {room_title}! I\'m Liv, Gran Anja\'s granddaughter."))\n'
        f'pbMessage(_INTL("Liv: Ice remembers every crack, so call me if you need a fresh freeze or a hint."))\n'
        'cmds = [_INTL("Reset the ice"), _INTL("Ask for a hint")]\n'
        'cmds.push(_INTL("Slide to cleared exit")) if cleared\n'
        'cmds.push(_INTL("Skip this room")) if !cleared && can_skip\n'
        'cmds.push(_INTL("Never mind"))\n'
        'ch = pbMessage(_INTL("What\'ll it be?"), cmds, cmds.length)\n'
        'picked = cmds[ch]\n'
        'if picked == _INTL("Reset the ice")\n'
        f'  PrismfallGym10.reset_room({fx}, {fy}, {save_arg}, {homes_rb}) if defined?(::PrismfallGym10)\n'
        '  pbSEPlay("Anim/HealBell", 80, 110)\n'
        '  pbMessage(_INTL("Liv: Fresh coat laid! Every crack is sealed and every block is back on its mark."))\n'
        'elsif picked == _INTL("Ask for a hint")\n'
        '  if falls >= 2\n'
        + b0 + b1 + b2 +
        '  elsif falls >= 1\n'
        + b0 + b1 +
        '    pbMessage(_INTL("Hint 2 of 3: Liv shares the full slide sequence after one more fall."))\n'
        '  else\n'
        + b0 +
        '    pbMessage(_INTL("Hint 1 of 3: deeper hints unlock if you drop through a crack."))\n'
        '  end\n'
        'elsif picked == _INTL("Slide to cleared exit") || picked == _INTL("Skip this room")\n'
        f'  $game_switches[{clear_sw}] = true\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '    $game_player.walk_anime = true if $game_player\n'
        f'    $game_player.moveto({ex}, {ey})\n'
        '    $game_player.direction = 8\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Anim/HealBell", 85, 105)\n'
        '  pbMessage(_INTL("Liv: Straight across the cleared line. Go show Gran what you\'re made of!"))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Apprentice Liv',
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'NPC 09', 'dir': facing},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': ruby}],
        }],
    }


def _return_rope_event(at, target_pos, label_text):
    """Coiled return sled-rope on North Landings so backtracking from E -> South Foyer is always 100% softlock-free."""
    tx, ty = target_pos
    ruby = (
        f'if pbConfirmMessage(_INTL("{label_text}"))\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '    $game_player.walk_anime = true if $game_player\n'
        f'    $game_player.moveto({tx}, {ty})\n'
        '    $game_player.direction = 2\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Door slide", 80, 110)\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Return Sled-Rope',
        'at': list(at),
        'pages': [{
            'graphic': {'tile': T_RETURN_ROPE},
            'trigger': 'action',
            'through': False,
            'dir_fix': True,
            'commands': [{'script': ruby}],
        }],
    }


def _paint_puzzle_pond(m, grid, ox, oy):
    """Paint exact puzzle grid at offset (ox, oy) onto m.L AFTER m.paint() so ONLY '.'/'c'/'B' get tag==12!
    Returns (expected_ice_cells, cracks, blocks, f_pos, e_pos, p_pos).
    """
    H_g, W_g = len(grid), len(grid[0])
    slate = [P1('T_f%d' % i) for i in range(4)]
    expected_ice = set()
    cracks = []
    blocks = []
    f_pos = e_pos = p_pos = None

    for ly in range(H_g):
        for lx in range(W_g):
            ch = grid[ly][lx]
            rx, ry = ox + lx, oy + ly
            if ch in ('.', 'c', 'B'):
                m.L[0, ry, rx] = T_SLIDE_ICE
                m.L[1, ry, rx] = 0
                m.L[2, ry, rx] = 0
                expected_ice.add((rx, ry))
                if ch == 'c':
                    cracks.append((rx, ry))
                elif ch == 'B':
                    blocks.append((rx, ry))
            elif ch in ('F', 'E', 'P'):
                # Crisp dry non-ice Nordic stone floor (ZERO tag==12!)
                m.L[0, ry, rx] = slate[(rx * 3 + ry * 5) % 4]
                m.L[1, ry, rx] = 0
                m.L[2, ry, rx] = 0
                if ch == 'F':
                    f_pos = (rx, ry)
                elif ch == 'E':
                    e_pos = (rx, ry)
                elif ch == 'P':
                    p_pos = (rx, ry)
            elif ch == '#':
                is_border = (lx == 0 or lx == W_g - 1 or ly == 0 or ly == H_g - 1)
                if is_border:
                    # Carved granite pond curb wall (tag==0, pas==15!)
                    m.L[0, ry, rx] = slate[(rx + ry) % 4]
                    if ly in (0, H_g - 1):
                        if lx == 0:
                            m.L[1, ry, rx] = T_CURB_WEST
                        elif lx == W_g - 1:
                            m.L[1, ry, rx] = T_CURB_EAST
                        else:
                            m.L[1, ry, rx] = T_CURB_WALL
                    else:
                        m.L[1, ry, rx] = T_CURB_VERT
                    m.L[2, ry, rx] = 0
                else:
                    # Interior glacier rock stopper on SAFE T_SAFE_ICE 10398 (tag==0, visually seamless with 10396!)
                    m.L[0, ry, rx] = T_SAFE_ICE
                    m.L[1, ry, rx] = T_ROCK_STOP_0 if (lx + ly) % 2 == 0 else T_ROCK_STOP_1
                    m.L[2, ry, rx] = 0
    return expected_ice, cracks, blocks, f_pos, e_pos, p_pos


def _verify_gym_map(Lr, tid, events, expected_ice, start_pts, label, exit_row=None, targets=None):
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1:]
    _check_ruby_syntax(events, label)

    # 1. STRICT tag==12 (:Ice) SEPARATION CHECK — 100% exact set equality!
    tt = ts['terrain_tags']
    actual_ice = set()
    for y in range(H):
        for x in range(W):
            for z in (2, 1, 0):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(tt) and tt[t] != 0:
                    if tt[t] == 12:
                        actual_ice.add((x, y))
                    break
    assert actual_ice == expected_ice, (
        f'{label}: tag==12 MISMATCH! extra={sorted(actual_ice - expected_ice)[:6]}, '
        f'missing={sorted(expected_ice - actual_ice)[:6]}'
    )

    # 2. Check ZERO exit pockets on south exit row
    if exit_row is not None:
        warps = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit')}
        pockets = [x for x in range(W) if B.cell_passable(Lr, ts, x, exit_row) and (x, exit_row) not in warps]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    # 3. Check over_trigger?, solid spawns, visible/hidden items, and trainer open sightlines
    for e in events:
        t = e.get('type')
        x, y = e['at']
        if t == 'sign':
            assert not B.cell_passable(Lr, ts, x, y), f'{label}: over_trigger? Sign {e["name"]} at ({x},{y})!'
        elif t == 'trainer':
            assert B.cell_passable(Lr, ts, x, y), f'{label}: Trainer {e["name"]} on SOLID tile ({x},{y})!'
            assert (x, y) not in actual_ice, f'{label}: Trainer {e["name"]} standing on tag==12 ice!'
            dmap = {'down': (0, 1), 'up': (0, -1), 'left': (-1, 0), 'right': (1, 0)}
            dx, dy = dmap[e.get('dir', 'down')]
            for step in range(1, e.get('sight', 3) + 1):
                sx, sy = x + dx * step, y + dy * step
                assert B.cell_passable(Lr, ts, sx, sy) and (sx, sy) not in actual_ice, (
                    f'{label}: Trainer {e["name"]} sight blocked or hits ice at ({sx},{sy})!'
                )
        elif t == 'item' and not e.get('hidden'):
            assert B.cell_passable(Lr, ts, x, y), f'{label}: Item {e["name"]} on SOLID tile ({x},{y})!'
        elif t == 'item' and e.get('hidden'):
            assert int(Lr[2, y, x]) == 0, f'{label}: HiddenItem {e["name"]} obscured by L2={int(Lr[2, y, x])}!'
        elif t == 'event':
            for idx, pg in enumerate(e.get('pages') or []):
                g = pg.get('graphic') or {}
                if g.get('sprite') and not pg.get('through'):
                    assert B.cell_passable(Lr, ts, x, y), f'{label}: NPC {e["name"]} p{idx} on SOLID ({x},{y})!'
                    assert (x, y) not in actual_ice, f'{label}: NPC {e["name"]} on tag==12 ice!'

    # 4. Check passability of all start_pts and dry-foot reachability of targets
    for sp in start_pts:
        assert B.cell_passable(Lr, ts, sp[0], sp[1]), f'{label}: arrival/start {sp} is SOLID!'

    if targets:
        by_cell = {}
        for e in events:
            by_cell.setdefault(tuple(e['at']), []).append(e)

        def dry_ok(x, y):
            if not B.cell_passable(Lr, ts, x, y) or (x, y) in actual_ice:
                return False
            for e in by_cell.get((x, y), []):
                if e.get('type') in ('trainer', 'npc'):
                    return False
                if e.get('type') == 'event':
                    pg0 = (e.get('pages') or [{}])[0]
                    if not pg0.get('through') and not pg0.get('cond'):
                        g = pg0.get('graphic') or {}
                        if g.get('sprite') or g.get('tile'):
                            return False
            return True

        seen = set()
        q = deque()
        for sp in start_pts:
            if dry_ok(*sp):
                seen.add(sp)
                q.append(sp)
        while q:
            cx, cy = q.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and dry_ok(nx, ny):
                    seen.add((nx, ny))
                    q.append((nx, ny))
        for nm, (tx, ty), adj in targets:
            ok = ((tx, ty) in seen or any((tx + dx, ty + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))) if adj else ((tx, ty) in seen)
            assert ok, f'{label}: target {nm} at ({tx},{ty}) unreachable on dry floor!'

    print(f'{label}: VERIFIED (ice={len(actual_ice)}, events={len(events)}, 0 leaks, 0 tag12 violations)')


# =================================================================================================
# 1. MAP 310 — RIMEHOLT GYM - ENTRANCE ("Boathouse" — TEACH, 21x17, TS 59)
# =================================================================================================
def build_310():
    W, H = 21, 17
    m = _new_lake_hall(W, H, seed=310)
    # Main boathouse chamber (x=3..17, y=2..15 -> wall y=2..3, dry floor y=4..15) + 3-wide south exit vestibule (9..11, 16)
    m.box(3, 2, 17, 15, FLOOR, '.')
    m.box(9, 14, 11, 16, FLOOR, '.')
    # Deep glacial lake water ('W' = RJ Sea deep, ZERO brown mud!) framing left/right of the pond — Pearl dock on (5..6, 7)!
    m.box(3, 5, 4, 11, FLOOR, 'W')
    m.box(16, 5, 17, 11, FLOOR, 'W')
    m.box(5, 5, 5, 6, FLOOR, 'W')
    m.box(5, 8, 5, 11, FLOOR, 'W')
    m.box(15, 5, 15, 11, FLOOR, 'W')
    # Dry Pearl jetty at (5..6, 7) -> ONLY reachable across crack (7, 7) from the ice pond!
    m.box(5, 7, 6, 7, FLOOR, '.')
    m.hall_floor(3, 4, 17, 15, 'planks')
    m.hall_floor(9, 12, 11, 16, 'slate')
    m.hall_floor(9, 4, 13, 5, 'slate')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym10_runtime_event())

    # Full 3-wide South Exit Carpet (9..11, 16) -> 300 Thane's Harbour (37, 11, down)
    for sx in (9, 10, 11):
        E.append({'type': 'warp', 'name': f'Exit to Thanes Harbour {sx}', 'at': [sx, 16],
                  'to': {'map': 300, 'x': 37, 'y': 11, 'dir': 'down'}, 'se': 'Door exit'})

    # North Portal (11, 4) directly above E(11, 5) -> 311 Ice Hall South Entry Foyer (14, 23, up)!
    E.append({'type': 'warp', 'name': 'North to Ice Hall (311)', 'at': [11, 4],
              'to': {'map': 311, 'x': 14, 'y': 23, 'dir': 'up'}, 'se': 'Door enter'})

    # Single optional Crack at (7, 7) guarding the visible Pearl at (5, 7)!
    E.append(_crack_event(7, 7, 310))

    # Visible PEARL on dry west jetty (5, 7) — explicit hidden=False!
    E.append({'type': 'item', 'name': 'Item (Pearl)', 'at': [5, 7], 'item': 'PEARL', 'hidden': False})

    # Gym Guide (South Foyer west, dry planks)
    E.append(_make_npc('Lake Hall Gym Guide', (7, 14), 'NPC 20', 'right', [
        "Gym Guide: Yo, Champ in the making! Welcome to Rimeholt Lake Hall, Anja's Frozen Lake Gym!",
        "Gym Guide: Step onto the cyan lake ice and you'll slide until a rock, wall, or plank stops you.",
        "Gym Guide: Watch for frost cracks: they hold ONCE, and drop you on the second pass!",
        "Gym Guide: Anja fights with Ice-types on the Frozen Lake field.",
        "Gym Guide: Fire, Fighting, Rock, and Steel moves crack her defenses wide open!",
    ]))

    # Anja's Net-Mender (South Foyer east, dry planks — canonical line after any fall + boathouse crack refreeze!)
    nm_ruby = (
        'cr = PrismfallPuzzles.event("Crack 7,7")\n'
        'broken = cr && (PrismfallPuzzles.self_switch(cr, "A") || PrismfallPuzzles.self_switch(cr, "B"))\n'
        f'if $game_variables[{V_FALLS}].to_i >= 1\n'
        '  pbMessage(_INTL("Net-Mender: Told you. It remembers."))\n'
        '  pbMessage(_INTL("Net-Mender: Every crack in Anja\'s hall stays broken until Liv lays a fresh freeze."))\n'
        '  pbMessage(_INTL("Net-Mender: Remember that in the rooms ahead."))\n'
        'else\n'
        '  pbMessage(_INTL("Net-Mender: See that dark hairline crack on the west edge of the boathouse pond?"))\n'
        '  pbMessage(_INTL("Net-Mender: Slide over it once for that Pearl if you like. Just know the lake counts your steps."))\n'
        'end\n'
        'if broken\n'
        '  if pbConfirmMessage(_INTL("Net-Mender: Want me to ladle cold lake-water over the boathouse crack and refreeze it?"))\n'
        '    ["A", "B", "C"].each { |k| PrismfallPuzzles.set_self_switch(cr, k, false) }\n'
        '    cr.refresh\n'
        '    pbSEPlay("Anim/HealBell", 80, 110)\n'
        '    pbMessage(_INTL("Net-Mender: Fresh skim laid! That west crack is sealed tight again."))\n'
        '  end\n'
        'end'
    )
    E.append({'type': 'event', 'name': 'Anjas Net-Mender', 'at': [12, 13],
              'pages': [{'graphic': {'sprite': 'NPC 14', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                         'commands': [{'script': nm_ruby}]}]})

    # Canonical PBS Trainer [HIKER, Torkel] on dry SE foyer floor (100% off all slide lines, open sightline!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [15, 14],
        'dir': 'left',
        'sight': 2,
        'sprite': 'trainer_HIKER',
        'trainer': ['HIKER', 'Torkel'],
        'intro': "Torkel: Steady boots won't save you on Lake Rime, kid! Let's test your footing before you hit the ice!",
        'after': "Torkel: The lake's a floor today. Tomorrow, who knows. Slide north past the rocks when you're ready!",
    })

    # Lake Hall Sign on solid pf_roadstone at (7, 13) (cleanly off south pond curb, 0 over_trigger?!)
    E.append(_sign('Lake Hall Plaque', (7, 13),
                   "RIMEHOLT LAKE HALL · GYM 10\nWarden: ANJA SORREL · 'Ice remembers.'"))

    # Symmetric Nordic Boathouse architecture around door x=11: columns (7/15), braziers (8/14), intact banners (9/13)!
    _put_stamp(m, 'pf_roadstone', 7, 12, top_rows=1, solid=True)      # solid base (7, 13)
    _put_stamp(m, 'wr_ban_ise', 9, 2, top_rows=1, solid=True)
    _put_stamp(m, 'wr_ban_ise', 13, 2, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 7, 3, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 15, 3, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 4, 12, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xsea2', 16, 12, top_rows=1, solid=True)
    braziers = [(8, 3), (14, 3), (5, 13), (14, 12)]
    for bx, by in braziers:
        _put_stamp(m, 'fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()
    _paint_blue_runner(m, 9, 13, 11, 16, medallion=False)
    m.L[1, 3, 11] = T_DOOR_WOOD     # Warm Nordic wooden double-door flush on north wall (y=3)!
    m.L[1, 4, 11] = T_DOOR_MAT      # Crisp royal-blue medallion doorway mat on warp tile (11, 4)!

    # Paint exact 7x5 Boathouse TEACH ice pond at offset (6, 5) -> ice x=7..13, y=6..10!
    expected_ice, _, _, f_pos, e_pos, p_pos = _paint_puzzle_pond(m, GRID_310, 6, 5)
    assert f_pos == (10, 11) and e_pos == (11, 5) and p_pos == (6, 7)

    # Keep dry jetty (5, 7) clean slate for visible PEARL pickup!
    m.L[0, 7, 5] = P1('T_f0')
    m.L[1, 7, 5] = 0
    m.L[2, 7, 5] = 0

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 310')
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym10IceRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 310')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 310 passguard hits!'
    _verify_gym_map(
        Lr, TID_MANOR, E, expected_ice, [(10, 15), (10, 12), (11, 5)], 'Map 310 Boathouse', exit_row=16,
        targets=[('Gym Guide', (7, 14), True), ('Net-Mender', (12, 13), True), ('Torkel', (15, 14), True),
                 ('Sign', (7, 13), True), ('South Exit', (10, 16), False), ('North Portal', (11, 4), False)],
    )

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '310.npy'), Lr.astype(np.int16))
    spec = {
        'id': 310,
        'name': 'Rimeholt Gym - Entrance',
        'parent': 300,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 25, 'rain': False},
        'tone': [-10, -2, 16, 8],
        'gates': [
            {'name': 'Boathouse Pond 310 (F->E)', 'from': [[10, 11]], 'sealed': [[11, 5], [5, 7]], 'ice_solid': True},
        ],
        'metadata': {'Name': 'Rimeholt Lake Hall', 'SnapEdges': True, 'MapPosition': RIME_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/310.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '310_rimeholt_gym_entrance.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - Entrance (Boathouse).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/310_rimeholt_gym_entrance.yaml and data/raw/310.npy')
    return Lr


# =================================================================================================
# 2. MAP 311 — RIMEHOLT GYM - PUZZLE ROOM 1 ("Ice Hall" — TWIST, 29x25, puzzle 13x11 @(8,7), TS 59)
# =================================================================================================
def build_311():
    W, H = 29, 25
    m = _new_lake_hall(W, H, seed=311)
    # Main Ice Hall chamber (x=4..24, y=2..23 -> north wall y=2..3, floor y=4..23) + 3-wide south exit (13..15, 24)
    m.box(4, 2, 24, 23, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    # Deep glacial sea moats ('W' = RJ Sea deep, ZERO brown mud!) flanking West & East -> ZERO foot bypass!
    m.box(4, 4, 7, 17, FLOOR, 'W')
    m.box(21, 4, 24, 17, FLOOR, 'W')
    # Dry North Landing (x=8..20, y=4..6) — reachable ONLY via E(14, 7) from the ice pond!
    m.box(8, 4, 20, 6, FLOOR, '.')
    # Dry South Entry Foyer (x=4..24, y=18..23) — houses Annika, Apprentice Liv at (22, 22), plaques & exit!
    m.hall_floor(4, 18, 24, 23, 'planks')
    m.hall_floor(12, 18, 16, 24, 'slate')
    m.hall_floor(8, 4, 20, 6, 'slate')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym10_runtime_event())

    # South 3-wide exit carpet (13..15, 24) -> 310 Boathouse north landing (11, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Boathouse {sx}', 'at': [sx, 24],
                  'to': {'map': 310, 'x': 11, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Portal (14, 4) -> 312 Crackwalk South Entry Foyer (14, 23, up)!
    E.append({'type': 'warp', 'name': 'North to Crackwalk (312)', 'at': [14, 4],
              'to': {'map': 312, 'x': 14, 'y': 23, 'dir': 'up'}, 'se': 'Door enter'})

    # Clear flag touch trigger on E (14, 7) -> sets S350 (G10_HALL) cleanly!
    E.append({
        'type': 'event', 'name': 'Ice Hall Cleared Trigger', 'at': [14, 7],
        'pages': [
            {
                'trigger': 'touch', 'through': True,
                'commands': [{'script': f'$game_switches[{S_HALL_DONE}] = true\npbSEPlay("Anim/HealBell", 80, 110)'}],
            },
            {'cond': {'switch': S_HALL_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # Return Sled-Rope on North Landing (18, 5) -> returns safely to South Entry Foyer (14, 19)
    E.append(_return_rope_event((18, 5), (14, 19), 'Ride the return rope back to the Ice Hall entrance?'))

    # Apprentice Liv at EXACT canonical coordinate (22, 22)!
    E.append(_liv_apprentice_event(
        (22, 22), 311, 'the Ice Hall', (14, 17), (14, 5), S_HALL_DONE,
        hints=[
            "Gran says you get one go over each crack. Plan where you've already been.",
            [
                "The straight way up crosses the middle crack twice.",
                "Gran also says when the lake breathes, you run. She says that about my birthday.",
            ],
            [
                "17-slide line from start: Up, Right, Up, Left, Up, Left, Down, Left, Down.",
                "Then Right, Up, Left, Down, Right, Up, Right, Up!",
            ],
        ],
    ))

    # Canonical PBS Trainers (dry floor, 100% off all slide lines, open sightlines!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(3)', 'at': [10, 20], 'dir': 'right', 'sight': 3,
        'sprite': 'trainer_COOLTRAINER_F', 'trainer': ['COOLTRAINER_F', 'Annika'],
        'intro': "Annika: One crack holds, two cracks drop! Let's see if your team keeps its edge better than mine!",
        'after': "Annika: Lean into the turn. I leaned out. Good luck across the Ice Hall!",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [11, 5], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_SWIMMER_M', 'trainer': ['SWIMMER_M', 'Rurik'],
        'intro': "Rurik: Made it across without dropping into my cold-water beat? Then warm up with a battle!",
        'after': "Rurik: I dive under the ice for a living. That was colder. Crackwalk is straight north!",
    })

    # Room plaque on solid stone at (8, 19) (cleanly off south pond curb, 0 over_trigger?!)
    E.append(_sign('Ice Hall Plaque', (8, 19),
                   "ICE HALL: 'Every crack holds once. Cross it twice and Lake Rime claims your footing.'"))

    # Add all 5 Crack x,y events from exact GRID_311 @(8, 7)
    for ly, row in enumerate(GRID_311):
        for lx, ch in enumerate(row):
            if ch == 'c':
                E.append(_crack_event(8 + lx, 7 + ly, 311))

    # Architecture: banners, pillars, intact braziers, glowing frost crystals
    _put_stamp(m, 'pf_roadstone', 8, 18, top_rows=1, solid=True)     # solid base (8, 19)
    _put_stamp(m, 'wr_ban_ise', 12, 2, top_rows=1, solid=True)
    _put_stamp(m, 'wr_ban_ise', 16, 2, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 9, 3, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 19, 3, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 5, 18, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xsea2', 23, 18, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 5, 21, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xsea2', 23, 21, top_rows=1, solid=True)
    braziers = [(10, 4), (17, 4), (11, 18), (17, 18), (7, 21), (20, 21)]
    for bx, by in braziers:
        _put_stamp(m, 'fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()
    _paint_blue_runner(m, 13, 19, 15, 24, medallion=False)
    m.L[1, 3, 14] = T_DOOR_WOOD     # Warm Nordic wooden double-door flush on north wall (y=3)!
    m.L[1, 4, 14] = T_DOOR_MAT      # Crisp royal-blue medallion doorway mat on warp tile (14, 4)!

    expected_ice, cracks, _, f_pos, e_pos, _ = _paint_puzzle_pond(m, GRID_311, 8, 7)
    assert f_pos == (14, 17) and e_pos == (14, 7) and len(cracks) == 5

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 311')
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym10IceRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 311')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 311 passguard hits!'
    _verify_gym_map(
        Lr, TID_MANOR, E, expected_ice, [(14, 23), (14, 17), (14, 5)], 'Map 311 Ice Hall', exit_row=24,
        targets=[('Annika', (10, 20), True), ('Rurik', (11, 5), True), ('Liv', (22, 22), True),
                 ('Return Rope', (18, 5), True), ('North Portal', (14, 4), False), ('South Exit', (14, 24), False)],
    )

    np.save(os.path.join(RAW_DIR, '311.npy'), Lr.astype(np.int16))
    spec = {
        'id': 311,
        'name': 'Rimeholt Gym - Puzzle Room 1',
        'parent': 310,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 25, 'rain': False},
        'tone': [-12, -2, 18, 8],
        'gates': [
            {'name': 'Ice Hall 311 (F->E)', 'from': [[14, 17]], 'sealed': [[14, 7], [14, 4]], 'ice_solid': True},
        ],
        'metadata': {'Name': 'Rimeholt Lake Hall', 'SnapEdges': True, 'MapPosition': RIME_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/311.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '311_rimeholt_gym_ice_hall.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - Puzzle Room 1 (Ice Hall).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/311_rimeholt_gym_ice_hall.yaml and data/raw/311.npy')
    return Lr


# =================================================================================================
# 3. MAP 312 — RIMEHOLT GYM - PUZZLE ROOM 2 ("Crackwalk" — COMBINE, 29x25, puzzle 13x11 @(8,7), TS 59)
# =================================================================================================
def build_312():
    W, H = 29, 25
    m = _new_lake_hall(W, H, seed=312)
    m.box(4, 2, 24, 23, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    # Clean framed 1-tile East Side-Door Recess in SE dry foyer -> 315 The Sounding (x=25, y=19 — ZERO wood stub at y=20!)
    m.box(24, 18, 25, 19, FLOOR, '.')
    # Deep glacial sea moats ('W' = RJ Sea deep, ZERO brown mud!) flanking West & East -> ZERO bypass!
    m.box(4, 4, 7, 17, FLOOR, 'W')
    m.box(21, 4, 24, 17, FLOOR, 'W')
    m.box(8, 4, 20, 6, FLOOR, '.')
    m.hall_floor(4, 18, 25, 23, 'planks')
    m.hall_floor(12, 18, 16, 24, 'slate')
    m.hall_floor(23, 18, 25, 20, 'slate')
    m.hall_floor(8, 4, 20, 6, 'slate')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym10_runtime_event())

    # South 3-wide exit carpet (13..15, 24) -> 311 Ice Hall North Landing (14, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Ice Hall {sx}', 'at': [sx, 24],
                  'to': {'map': 311, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Portal (18, 4) directly above E(18, 7) -> 313 Warden Arena (10, 15, up)
    E.append({'type': 'warp', 'name': 'North to Warden Arena (313)', 'at': [18, 4],
              'to': {'map': 313, 'x': 10, 'y': 15, 'dir': 'up'}, 'se': 'Door enter'})

    # East Side Door (25, 19) off dry SE foyer -> 315 The Sounding (Mastery room 21x19, south foyer 10, 17, up)!
    E.append({'type': 'warp', 'name': 'East to The Sounding (315)', 'at': [25, 19],
              'to': {'map': 315, 'x': 10, 'y': 17, 'dir': 'up'}, 'se': 'Door enter'})

    # Clear flag touch trigger on E (18, 7) -> sets S351 (G10_CRACKWALK)
    E.append({
        'type': 'event', 'name': 'Crackwalk Cleared Trigger', 'at': [18, 7],
        'pages': [
            {
                'trigger': 'touch', 'through': True,
                'commands': [{'script': f'$game_switches[{S_CRACKWALK_DONE}] = true\npbSEPlay("Anim/HealBell", 80, 110)'}],
            },
            {'cond': {'switch': S_CRACKWALK_DONE}, 'trigger': 'action', 'through': True, 'commands': []},
        ],
    })

    # Return Sled-Rope on North Landing (11, 5) -> returns cleanly to South Foyer (14, 19)
    E.append(_return_rope_event((11, 5), (14, 19), 'Ride the return rope back to the Crackwalk entrance?'))

    # Collect cracks & blocks from exact GRID_312 @(8, 7)
    block_homes = []
    block_names = []
    b_idx = 0
    for ly, row in enumerate(GRID_312):
        for lx, ch in enumerate(row):
            if ch == 'c':
                E.append(_crack_event(8 + lx, 7 + ly, 312))
            elif ch == 'B':
                b_idx += 1
                bname = f'Block {b_idx}'
                block_names.append(bname)
                block_homes.append((bname, 8 + lx, 7 + ly))
    for i, (bname, bx, by) in enumerate(block_homes, 1):
        E.append(_block_event(i, bx, by, 'g10_312', block_names))

    # Apprentice Liv at (22, 22) — full reset clears cracks, restores Block 1 & Block 2 & purges movedEvents!
    E.append(_liv_apprentice_event(
        (22, 22), 312, 'the Crackwalk', (14, 17), (18, 5), S_CRACKWALK_DONE,
        hints=[
            [
                "A block's just a rock you can move.",
                "Face a cut ice block from a standing tile and press Confirm to shove it across the rink!",
            ],
            [
                "Broke a crack? Shove an ice block right into the broken hole.",
                "It freezes in as rough ice and stops your slide!",
            ],
            [
                "16-action line: Up, Left, Up, Right, Down, [Push Right], Left, Down.",
                "Then Right, Up, [Push Up], Up, Left, Up, Right, Up!",
            ],
        ],
        save_key='g10_312',
        block_homes=block_homes,
    ))

    # Canonical PBS Trainers (dry non-ice floor, off all slide lines, open sightlines!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(3)', 'at': [10, 20], 'dir': 'right', 'sight': 3,
        'sprite': 'trainer_COOLTRAINER_F', 'trainer': ['COOLTRAINER_F', 'Saga'],
        'intro': "Saga: Moving blocks on live ice takes a steadier head than brute strength. Show me yours!",
        'after': "Saga: Anja skates this hall blindfolded. I can't do it sighted. Go earn her Sounding Badge!",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [15, 5], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_COOLTRAINER_M', 'trainer': ['COOLTRAINER_M', 'Jokull'],
        'intro': "Jokull: You slid the blocks right into place! Hold your line: one last match before Anja!",
        'after': "Jokull: Caught an edge. Happens to the best. And to me. Warden Anja awaits straight north!",
    })

    # Solid Plaques (cleanly off curb & moat rim, 0 over_trigger?!)
    E.append(_sign('Crackwalk Plaque', (8, 19),
                   "CRACKWALK: Face a cut ice block and press Confirm to make a stopper or plug a broken hole."))
    E.append(_sign('Sounding Door Plaque', (23, 19),
                   "EAST DOOR: THE SOUNDING (MASTERY). Anja's optional 3-block deep-ice trial & sounding-line."))

    # Architecture
    _put_stamp(m, 'pf_roadstone', 8, 18, top_rows=1, solid=True)     # base (8, 19)
    _put_stamp(m, 'pf_roadstone', 23, 18, top_rows=1, solid=True)    # base (23, 19)
    _put_stamp(m, 'wr_ban_ise', 16, 2, top_rows=1, solid=True)
    _put_stamp(m, 'wr_ban_ise', 20, 2, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 9, 3, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 13, 3, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 5, 18, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xsea2', 5, 21, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 24, 21, top_rows=1, solid=True)
    braziers = [(14, 4), (19, 4), (11, 18), (17, 18), (7, 21), (20, 21)]
    for bx, by in braziers:
        _put_stamp(m, 'fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()
    _paint_blue_runner(m, 13, 19, 15, 24, medallion=False)
    m.L[1, 3, 18] = T_DOOR_WOOD           # Warm Nordic wooden double-door flush on north wall (y=3)!
    m.L[1, 4, 18] = T_DOOR_MAT            # Crisp royal-blue medallion doorway mat on warp tile (18, 4)!
    m.L[1, 19, 24] = P1('mn_rugB_w')      # Woven Nordic runner stepping cleanly into East Sounding Door!
    m.L[1, 19, 25] = T_DOOR_MAT           # Royal-blue medallion mat on recessed East Door (25, 19)!

    expected_ice, cracks, blocks, f_pos, e_pos, _ = _paint_puzzle_pond(m, GRID_312, 8, 7)
    assert f_pos == (14, 17) and e_pos == (18, 7) and len(cracks) == 4 and blocks == [(13, 11), (13, 14)]

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 312')
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym10IceRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 312')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 312 passguard hits!'
    _verify_gym_map(
        Lr, TID_MANOR, E, expected_ice, [(14, 23), (14, 17), (18, 5)], 'Map 312 Crackwalk', exit_row=24,
        targets=[('Saga', (10, 20), True), ('Jokull', (15, 5), True), ('Liv', (22, 22), True),
                 ('Return Rope', (11, 5), True), ('Sounding Door', (25, 19), False),
                 ('North Portal', (18, 4), False), ('South Exit', (14, 24), False)],
    )

    np.save(os.path.join(RAW_DIR, '312.npy'), Lr.astype(np.int16))
    spec = {
        'id': 312,
        'name': 'Rimeholt Gym - Puzzle Room 2',
        'parent': 310,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 25, 'rain': False},
        'tone': [-14, -2, 20, 8],
        'gates': [
            {'name': 'Crackwalk 312 (F->E)', 'from': [[14, 17]], 'sealed': [[18, 7], [18, 4]], 'ice_solid': True},
        ],
        'metadata': {'Name': 'Rimeholt Lake Hall', 'SnapEdges': True, 'MapPosition': RIME_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/312.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '312_rimeholt_gym_crackwalk.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - Puzzle Room 2 (Crackwalk).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/312_rimeholt_gym_crackwalk.yaml and data/raw/312.npy')
    return Lr


# =================================================================================================
# 4. MAP 315 — RIMEHOLT GYM - THE SOUNDING (MASTERY — 21x19, puzzle 15x13 @(3,4), TS 59)
# =================================================================================================
def build_315():
    W, H = 21, 19
    m = _new_lake_hall(W, H, seed=315)
    # Main Mastery hall (x=3..17, y=2..17 -> matching dark Nordic timber wall y=2..3, pond y=4..16, dry foyer y=17) + 3-wide exit (9..11, 18)!
    m.box(3, 2, 17, 17, FLOOR, '.')
    m.box(9, 17, 11, 18, FLOOR, '.')
    m.hall_floor(3, 17, 17, 17, 'planks')
    m.hall_floor(9, 16, 11, 18, 'slate')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym10_runtime_event())

    # South 3-wide exit carpet (9..11, 18) -> 312 Crackwalk SE foyer (24, 19, left)
    for sx in (9, 10, 11):
        E.append({'type': 'warp', 'name': f'Back to Crackwalk {sx}', 'at': [sx, 18],
                  'to': {'map': 312, 'x': 24, 'y': 19, 'dir': 'left'}, 'se': 'Door exit'})

    # Collect cracks & 3 blocks from exact GRID_315 @(3, 4)
    block_homes = []
    block_names = []
    b_idx = 0
    for ly, row in enumerate(GRID_315):
        for lx, ch in enumerate(row):
            if ch == 'c':
                E.append(_crack_event(3 + lx, 4 + ly, 315))
            elif ch == 'B':
                b_idx += 1
                bname = f'Block {b_idx}'
                block_names.append(bname)
                block_homes.append((bname, 3 + lx, 4 + ly))
    for i, (bname, bx, by) in enumerate(block_homes, 1):
        E.append(_block_event(i, bx, by, 'g10_315', block_names))

    # The Sounding Hole & Anja's Family Sounding-Line Reward on solid North Wall Shrine (13, 3), interacted from E (13, 4)!
    sounding_claim_ruby = (
        f'$game_switches[{S_SOUNDING_DONE}] = true\n'
        'pbSEPlay("Anim/HealBell", 95, 100)\n'
        'pbMessage(_INTL("Beside the deep sounding hole coils Anja\'s family sounding-line."))\n'
        'pbMessage(_INTL("A hundred fathoms of braided hemp knotted with carved whalebone tags."))\n'
        'pbMessage(_INTL("Carved on the oak reel: \'Every name the lake has learned since AF 90.\'"))\n'
        'pbMessage(_INTL("Yours is the newest."))\n'
        'pbReceiveItem(:ELEMENTALSEED, 2)\n'
        'pbReceiveItem(:NEVERMELTICE)\n'
        '$game_self_switches[[315, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true\n'
        'if pbConfirmMessage(_INTL("Haul the sounding-line to slide smoothly back to the entrance?"))\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '    $game_player.walk_anime = true if $game_player\n'
        '    $game_player.moveto(10, 16)\n'
        '    $game_player.direction = 2\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Door slide", 80, 110)\n'
        'end'
    )
    sounding_again_ruby = (
        'pbMessage(_INTL("Anja\'s sounding-line: \'Every name the lake has learned since AF 90.\' Yours is newest."))\n'
        'if pbConfirmMessage(_INTL("Haul the sounding-line back to the entrance?"))\n'
        '  pbFadeOutIn do\n'
        '    $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '    $game_player.walk_anime = true if $game_player\n'
        '    $game_player.moveto(10, 16)\n'
        '    $game_player.direction = 2\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Door slide", 80, 110)\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'The Sounding Hole', 'at': [13, 3],
        'pages': [
            {'graphic': {'tile': P1('mn_trunk')}, 'trigger': 'action', 'commands': [{'script': sounding_claim_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'tile': P1('mn_trunk_open')}, 'trigger': 'action', 'commands': [{'script': sounding_again_ruby}]},
        ],
    })

    # Apprentice Liv in South Dry Foyer (7, 17) facing RIGHT toward the entrance (10, 17)!
    E.append(_liv_apprentice_event(
        (7, 17), 315, 'The Sounding', (10, 16), (13, 4), S_SOUNDING_DONE,
        hints=[
            [
                "Three ice blocks, eight cracks. Gran built The Sounding to need six deliberate pushes.",
                "Face a block and press Confirm to build your line to her family's sounding-line!",
            ],
            [
                "Work the middle and lower blocks west first so you can swing up past column 4.",
                "Then push the top block up and left to align the final run.",
            ],
            [
                "33-action Mastery line (part 1): U R U R D L [L] D L [L] L U [U] L D R U.",
                "Part 2: [U] [L] U L D R U R [R] D R D R U L U!",
            ],
        ],
        save_key='g10_315',
        block_homes=block_homes,
        facing='right',
    ))

    # Sounding Plaque on real carved Nordic stone obelisk pf_roadstone at (14, 17) (0 over_trigger?!)
    E.append(_sign('Sounding Plaque', (14, 17),
                   "THE SOUNDING: 'Every name the lake has learned since AF 90.' Reach the north coffer."))

    # Nordic whale banners cleanly on y=2..3 matching 310..313 (ZERO green parlor wallpaper!)
    _put_stamp(m, 'wr_ban_ise', 11, 2, top_rows=1, solid=True)
    _put_stamp(m, 'wr_ban_ise', 15, 2, top_rows=1, solid=True)
    braziers = [(4, 16), (16, 16)]                                  # Flame y=16 (L2), iron tripod y=17 (L1)!

    m.paint()
    _paint_blue_runner(m, 9, 17, 11, 18, medallion=False)

    expected_ice, cracks, blocks, f_pos, e_pos, _ = _paint_puzzle_pond(m, GRID_315, 3, 4)
    assert f_pos == (10, 16) and e_pos == (13, 4) and len(cracks) == 8 and blocks == [(11, 7), (7, 10), (9, 13)]

    # Stamp real carved Nordic roadstone plaque obelisk cleanly at (14, 16..17) (cap L2 @(14,16), solid base L1 @(14,17)!)
    rs_L = STAMPS['pf_roadstone']['layers']
    m.L[2, 16, 14] = int(rs_L[2][0][0] or rs_L[1][0][0])
    m.L[1, 17, 14] = int(rs_L[1][1][0] or rs_L[0][1][0])

    # Paint ONE crisp intact brazier per south foyer corner: flame L2 @(bx, 16), tripod base L1 @(bx, 17)!
    br_L = STAMPS['fw_brazier']['layers']
    for bx, by in braziers:
        m.L[2, by, bx] = int(br_L[2][0][0] or br_L[1][0][0])
        m.L[1, by + 1, bx] = int(br_L[1][1][0] or br_L[0][1][0])

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 315')
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym10IceRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 315')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 315 passguard hits!'
    _verify_gym_map(
        Lr, TID_MANOR, E, expected_ice, [(10, 17), (10, 16), (13, 4)], 'Map 315 The Sounding', exit_row=18,
        targets=[('Liv', (7, 17), True), ('Sounding Plaque', (14, 17), True),
                 ('The Sounding Hole', (13, 3), True), ('South Exit', (10, 18), False)],
    )

    np.save(os.path.join(RAW_DIR, '315.npy'), Lr.astype(np.int16))
    spec = {
        'id': 315,
        'name': 'Rimeholt Gym - The Sounding',
        'parent': 310,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Drip - Nadir', 'bgs_volume': 35, 'rain': False},
        'tone': [-18, -4, 22, 10],
        'gates': [
            {'name': 'The Sounding 315 (F->E)', 'from': [[10, 16]], 'sealed': [[13, 4]], 'ice_solid': True},
        ],
        'metadata': {'Name': 'Rimeholt Lake Hall', 'SnapEdges': True, 'MapPosition': RIME_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/315.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '315_rimeholt_gym_the_sounding.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - The Sounding (Mastery).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/315_rimeholt_gym_the_sounding.yaml and data/raw/315.npy')
    return Lr


# =================================================================================================
# 5. MAP 313 — RIMEHOLT GYM - WARDEN ARENA (Anja Sorrel, Badge 10 + TM13, 21x17, TS 59)
# =================================================================================================
def build_313():
    W, H = 21, 17
    m = _new_lake_hall(W, H, seed=313)
    # Grand round-cut Frozen-Lake timber-and-glacier Warden Hall over deep glacial sea ('W' = RJ Sea deep, 2-tile south moat y=14..15!)
    m.box(2, 2, 18, 15, FLOOR, 'W')
    # Elevated North Warden Dais (TER, x=6..14, y=2..6 -> floor y=4..6, stairs y=6..7)
    m.box(6, 2, 14, 6, TER, '.')
    # Luminous Central Frozen-Lake Battle Court (FLOOR, x=5..15, y=8..13 -> ZERO tag==12!)
    m.box(5, 8, 15, 13, FLOOR, '.')
    # East Framed Post-Victory Boathouse Shortcut Pier (x=15..17, y=11..14)
    m.box(15, 11, 17, 14, FLOOR, '.')
    # South Approach & Full-Width 3-wide Exit Vestibule (x=9..11, y=13..16)
    m.box(9, 13, 11, 16, FLOOR, '.')
    # Grand 3-wide stone steps climbing Battle Court -> Anja's Dais (x=9..11, y=6..7)
    m.stairs(9, 6, w=3, n=2, c='.')
    m.hall_floor(6, 4, 14, 6, 'slate')
    m.hall_floor(15, 11, 17, 14, 'planks')
    m.hall_floor(9, 13, 11, 16, 'slate')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Full-width South Exit Carpet (9..11, 16) -> 312 Crackwalk North Landing (18, 5, down)
    for sx in (9, 10, 11):
        E.append({'type': 'warp', 'name': f'Back to Crackwalk {sx}', 'at': [sx, 16],
                  'to': {'map': 312, 'x': 18, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # Animated Glowing Nordic Frost-Rune Shortcut Warp Pad (pf_ice_warp_pad.png) at (16, 13) -> 310 Boathouse entrance (10, 15, down)!
    shortcut_ruby = (
        'pbSEPlay("Door slide", 85, 110)\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 310\n'
        '  $game_temp.player_new_x = 10\n'
        '  $game_temp.player_new_y = 15\n'
        '  $game_temp.player_new_direction = 2\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Boathouse Shortcut to Entrance (310)',
        'at': [16, 13],
        'pages': [{
            'graphic': {'sprite': 'pf_ice_warp_pad', 'dir': 'down'},
            'trigger': 'touch',
            'through': True,
            'dir_fix': True,
            'step_anime': True,
            'commands': [{'script': shortcut_ruby}],
        }],
    })
    E.append(_sign('Boathouse Shortcut Sign', (15, 12),
                   "BOATHOUSE SHORTCUT: Step onto the frost-rune pad to the right to return to the Entrance."))

    # WARDEN ANJA SORREL (story/30_SCRIPT_CH11.md:240-263 — Single Battle on :FROZEN_LAKE, Badge 10 + TM13!)
    anja_battle_ruby = (
        'pbMessage(_INTL("Anja: Ice remembers. Every crack. Every weight."))\n'
        'pbMessage(_INTL("Anja: You walk on my lake, it knows your name by spring."))\n'
        'pbMessage(_INTL("Anja: Southerners think the ice is the enemy. It isn\'t. Ice is why we\'re standing up."))\n'
        'pbMessage(_INTL("Anja: The water\'s the enemy. Always was. Show me how heavy you are."))\n'
        'if Prismfall.gym_battle(pfm_gym(:LEADER_ANJA), double: false)\n'
        '  pbMessage(_INTL("Anja: The ice held for you. It doesn\'t hold for many."))\n'
        '  pbMessage(_INTL("Anja: Here. The SOUNDING BADGE."))\n'
        '  Prismfall.award_badge(pfm_gym(:LEADER_ANJA))\n'
        '  pbSEPlay("Anim/HealBell", 95, 100)\n'
        '  pbMessage(_INTL("Ten notes ring out across the frozen court."))\n'
        '  pbMessage(_INTL("Your badge case hums with a clear, deep resonance like wind over sea-ice."))\n'
        '  pbMessage(_INTL("Anja: My family\'s line is a hundred fathoms of rope, knotted for every name the lake knows."))\n'
        '  pbMessage(_INTL("Anja: You\'re the newest knot."))\n'
        '  pbReceiveItem(:TM72)\n'
        '  pbMessage(_INTL("Anja: TM72, Avalanche. Wait out the blow, then bring the whole shelf down."))\n'
        '  pbMessage(_INTL("Anja: With the Sounding Badge, Pokémon up to level 68 will heed your call."))\n'
        f'  if $game_switches[{S_SOUNDING_DONE}]\n'
        '    pbMessage(_INTL("Anja: Liv told me you solved The Sounding and tied your name onto my grandfather\'s line."))\n'
        '    pbMessage(_INTL("Anja: Not one challenger in ten finds that room, let alone crosses it."))\n'
        '  end\n'
        '  pbMessage(_INTL("Anja: One more thing, and I\'ll say it to you like I say it to the children."))\n'
        '  pbMessage(_INTL("Anja: When the lake breathes, you run. You don\'t look. You don\'t help."))\n'
        '  pbMessage(_INTL("Anja: Run to the towers, and help from there. They\'re all that has legs in bedrock."))\n'
        '  $game_variables[132] = 4 if $game_variables[132].to_i < 4\n'
        '  $game_self_switches[[313, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    anja_after_ruby = (
        f'if $game_switches[{S_SOUNDING_DONE}]\n'
        '  pbMessage(_INTL("Anja: You crossed The Sounding and held your footing on my lake."))\n'
        '  pbMessage(_INTL("Anja: Use the east pier shortcut whenever you\'re ready to head back to Thane\'s Harbour."))\n'
        'else\n'
        '  pbMessage(_INTL("Anja: The Sounding Badge is yours. Take the east pier shortcut back to the Boathouse."))\n'
        '  pbMessage(_INTL("Anja: And remember what I told you about the towers."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Anja Sorrel', 'at': [10, 5],
        'pages': [
            {'graphic': {'sprite': 'ANJA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': anja_battle_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'ANJA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': anja_after_ruby}]},
        ],
    })

    # Dramatic Nordic Glacier-and-Timber Arena Architecture (0 exterior sky windows, 0 indoor fw_skull!)
    _put_stamp(m, 'wr_ban_ise', 8, 2, top_rows=1, solid=True)
    _put_stamp(m, 'wr_ban_ise', 12, 2, top_rows=1, solid=True)
    _put_stamp(m, 'pf_whalebone', 7, 3, top_rows=1, solid=True)
    _put_stamp(m, 'pf_whalebone', 13, 3, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 6, 4, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xblue2', 14, 4, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 6, 8, top_rows=1, solid=True)
    _put_stamp(m, 'nr_col', 14, 8, top_rows=1, solid=True)
    _put_stamp(m, 'cv_xsea2', 5, 11, top_rows=1, solid=True)
    _put_stamp(m, 'pf_roadstone', 15, 11, top_rows=1, solid=True)    # solid base (15, 12) for Shortcut Sign!
    _put_stamp(m, 'cv_xblue2', 17, 11, top_rows=1, solid=True)
    braziers = [(7, 8), (13, 8), (7, 12), (13, 12)]                  # ALL 4 iron bases squarely on solid floor!
    for bx, by in braziers:
        _put_stamp(m, 'fw_brazier', bx, by, top_rows=1, solid=True)
    _put_stamp(m, 'mn_chandelier', 9, 9, top_rows=2, solid=False)

    m.paint()
    # Luminous non-sliding Frozen-Lake Battle Court center (GLACIER_9 rim + SAFE_ICE 10398 center — ZERO tag==12!)
    for y in range(8, 14):
        for x in range(6, 15):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 7 <= x <= 13 and 9 <= y <= 12:
                    m.L[0, y, x] = T_SAFE_ICE
                else:
                    ry = 0 if y == 8 else (2 if y == 13 else 1)
                    rx = 0 if x == 6 else (2 if x == 14 else 1)
                    m.L[0, y, x] = GLACIER_9[ry][rx]
    # Crisp non-sliding frost-crack ambiance on battle court margins (tag==0, pas==0!)
    for cx, cy, ct in ((7, 10, SAFE_CRACKS[0]), (13, 10, SAFE_CRACKS[1]), (8, 12, SAFE_FROST[0]), (12, 12, SAFE_FROST[1])):
        if int(m.L[1, cy, cx]) == 0 and not m.taken[cy, cx]:
            m.L[1, cy, cx] = ct
    _paint_blue_runner(m, 9, 13, 11, 16, medallion=False)
    _paint_blue_runner(m, 9, 4, 11, 6, medallion=False)

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _assert_braziers_intact(Lr, TID_MANOR, braziers, 'Map 313')
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 313')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 313 passguard hits!'
    _verify_gym_map(
        Lr, TID_MANOR, E, set(), [(10, 15)], 'Map 313 Warden Arena', exit_row=16,
        targets=[('Warden Anja', (10, 5), True), ('Boathouse Shortcut', (16, 13), False),
                 ('Shortcut Sign', (15, 12), True), ('South Return', (10, 16), False)],
    )

    np.save(os.path.join(RAW_DIR, '313.npy'), Lr.astype(np.int16))
    spec = {
        'id': 313,
        'name': 'Rimeholt Gym - Warden Arena',
        'parent': 310,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 30, 'rain': False},
        'tone': [-14, -4, 20, 8],
        'metadata': {'Name': 'Rimeholt Lake Hall', 'SnapEdges': True, 'MapPosition': RIME_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/313.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '313_rimeholt_gym_warden_arena.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - Warden Arena (Anja Sorrel).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/313_rimeholt_gym_warden_arena.yaml and data/raw/313.npy')
    return Lr


# =================================================================================================
# 6. MAP 316 — RIMEHOLT GYM - UNDER-ICE GROTTO (19x15, TS 57 PF Rejuv Cave — 0 tag==12!)
# =================================================================================================
def build_316():
    W, H = 19, 15
    K.KITS['cvL2'] = dict(K.KITS['cvL'], rows=[K.KITS['cvL']['rows'][0], K.KITS['cvL']['rows'][2]])
    m = Cave(W, H, 'L', seed=316, pool='Sea Cave', tid=TID_CAVE)
    m.STAIRS = tuple(P1('st_stair_' + k) for k in 'lmr')
    m.kit = {MASS: 'cvL2', TER: 'cvL2', FLOOR: 'cvL2', 'default': 'cvL2'}

    # Atmospheric subterranean blue-glacier cavern beneath Lake Rime:
    # Recessed North Climb-Out Ladder Alcove (x=8..10, y=1..5 -> cliff y=1..2, ladder base flush at (9, 3) climbing wall y=2!)
    m.box(8, 2, 10, 5, FLOOR, '.')
    # Central Dry Glacier Landing Chamber (x=4..14, y=5..11 -> arrival (9, 8)!)
    m.box(4, 5, 14, 11, FLOOR, '.')
    # East Crystal Treasure Shelf (x=13..15, y=7..10 -> visible ICESTONE at (14, 9)!)
    m.box(13, 7, 15, 10, FLOOR, '.')
    # Organic asymmetric subterranean Sea-Cave glacial water pools (ZERO muddy bathtub boxes!)
    m.box(4, 11, 6, 12, FLOOR, 'w')
    m.cls[10, 4] = 'w'
    m.box(13, 11, 14, 12, FLOOR, 'w')
    m.cls[12, 12] = 'w'
    m.mass_at([(4, 5), (14, 5)])
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Wooden Climb-Out Ladder anchored FLUSH against north cliff wall at (9, 3) (rising up y=2 wall!)
    ladder_ruby = (
        'pbSEPlay("Door exit", 85, 105)\n'
        f'rm = $game_variables[{V_RETURN_ROOM}].to_i\n'
        'dest = case rm\n'
        'when 311 then [311, 14, 17, 8]\n'
        'when 312 then [312, 14, 17, 8]\n'
        'when 315 then [315, 10, 16, 8]\n'
        'else [310, 10, 12, 2]\n'
        'end\n'
        'pbFadeOutIn do\n'
        '  $PokemonGlobal.ice_sliding = false if $PokemonGlobal\n'
        '  $game_player.walk_anime = true if $game_player\n'
        '  $game_temp.player_new_map_id = dest[0]\n'
        '  $game_temp.player_new_x = dest[1]\n'
        '  $game_temp.player_new_y = dest[2]\n'
        '  $game_temp.player_new_direction = dest[3]\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Climb-Out Ladder', 'at': [9, 3],
        'pages': [{
            'graphic': {'tile': T_LADDER},
            'trigger': 'touch',
            'through': True,
            'commands': [{'script': ladder_ruby}],
        }],
    })

    # Under-Ice Guide NPC beside warm cavern brazier
    E.append(_make_npc('Under-Ice Diver', (6, 7), 'NPC 18', 'right', [
        "Under-Ice Diver: Dropped through a double-crossed crack, eh?",
        "Under-Ice Diver: Everyone takes the plunge at least once on Lake Rime!",
        "Under-Ice Diver: Climb the north timber ladder to get right back to your room's start tile.",
        "Under-Ice Diver: Remember: the cracks stay broken up top until Liv lays a fresh coat!",
    ]))

    # Optional Treasure (explicit hidden=False!) + open-sightline Hidden Pearl (L2 == 0!)
    E.append({'type': 'item', 'name': 'Item (Ice Stone)', 'at': [14, 9], 'item': 'ICESTONE', 'hidden': False})
    E.append({'type': 'item', 'name': 'HiddenItem (Pearl)', 'at': [7, 10], 'item': 'PEARL', 'hidden': True})

    for p in ((9, 3), (9, 4), (9, 5), (9, 6), (9, 7), (9, 8), (6, 7), (14, 9), (7, 10)):
        m.keep_clear.add(p)

    def put_over(nm, x, y, top_rows=1, solid=True):
        Ls = STAMPS[nm]['layers']
        h, w = len(Ls[0]), len(Ls[0][0])
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not m.inb(xx, yy):
                    continue
                for sz in (0, 1, 2):
                    t = int(Ls[sz][dy][dx])
                    if t:
                        tz = 2 if (dy < top_rows or sz == 2) else 1
                        m.over.append((tz, xx, yy, t))
                if solid:
                    m.taken[yy, xx] = True

    # Glowing blue & sea-green glacier crystals framing the grotto ledges + intact warm braziers!
    for cx, cy, nm in (
        (5, 5, 'cv_xblue2'), (13, 5, 'cv_xblue2'),
        (4, 8, 'cv_xsea2'), (15, 7, 'cv_xblue'),
        (11, 10, 'cv_xsea'), (8, 11, 'cv_xblue'),
    ):
        put_over(nm, cx, cy, top_rows=1 if nm.endswith('2') else 0, solid=True)
    braziers = [(8, 5), (10, 5), (5, 9), (12, 8)]
    for bx, by in braziers:
        put_over('fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()
    # Anchor ladder visibly ascending the north cliff face y=2 directly above floor (9, 3)!
    m.L[2, 2, 9] = T_LADDER

    # Cohesive Under-Ice Grotto Floor: GLACIER_9 dry frost-mosaic central basin + L_f slate perimeter (ZERO tag==12!)
    slate = [P1('L_f%d' % i) for i in range(4)]
    floorpatch_ids = {P1(k) for k in STAMPS if k.startswith(('L_floorpatch_', 'L_fd'))}
    rng = random.Random(3167)
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            if int(m.L[1, y, x]) in floorpatch_ids:
                m.L[1, y, x] = 0
            if 7 <= x <= 11 and 5 <= y <= 10:
                ry = 0 if y == 5 else (2 if y == 10 else 1)
                rx = 0 if x == 7 else (2 if x == 11 else 1)
                m.L[0, y, x] = GLACIER_9[ry][rx]
                if int(m.L[1, y, x]) == 0 and not m.taken[y, x] and (x, y) not in ((9, 8), (7, 10)):
                    if rng.random() < 0.25:
                        m.L[1, y, x] = rng.choice(SAFE_FROST + SAFE_CRACKS)
            else:
                m.L[0, y, x] = slate[(x * 5 + y * 7) % 4]

    # Bioluminescent cyan frost-fungi strictly clear of GLACIER_9 vertical borders (shifted (11,7) -> (10,7)!)
    for fx, fy in ((5, 7), (13, 8), (8, 9), (10, 7)):
        if m.cls[fy, fx] == '.' and int(m.L[1, fy, fx]) == 0 and not m.taken[fy, fx]:
            m.L[1, fy, fx] = P1('cv_fung0')

    # Crisp hanging icicles on north cave wall face (y=3..4)
    icys = [P1('fw_icy%d' % i) for i in range(3)]
    for ix in (5, 6, 7, 11, 12, 13):
        if m.cliff[5, ix] or m.cliff[4, ix]:
            m.L[2, 4, ix] = icys[ix % 3]

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    _assert_braziers_intact(Lr, TID_CAVE, braziers, 'Map 316')
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_CAVE, ev_pts, 'Map 316')
    assert not PG.hits(Lr, R.tilesets()[TID_CAVE], ev_pts), 'Map 316 passguard hits!'
    _verify_gym_map(
        Lr, TID_CAVE, E, set(), [(9, 8)], 'Map 316 Under-Ice Grotto',
        targets=[('Climb-Out Ladder', (9, 3), False), ('Under-Ice Diver', (6, 7), True),
                 ('Ice Stone', (14, 9), True), ('Hidden Pearl', (7, 10), True)],
    )

    np.save(os.path.join(RAW_DIR, '316.npy'), Lr.astype(np.int16))
    spec = {
        'id': 316,
        'name': 'Rimeholt Gym - Under-Ice Grotto',
        'parent': 310,
        'bgm': 'Cave',
        'field': FIELD,
        'map_audio': {'bgm': 'Dungeon - Cave', 'bgs': 'Drip - Nadir', 'bgs_volume': 50, 'rain': False},
        'tone': [-24, -8, 22, 14],
        'fog': {'name': 'prismfall_cave', 'opacity': 24, 'blend': 1, 'zoom': 100, 'sx': 1, 'sy': 0},
        'metadata': {'Name': 'Under-Ice Grotto', 'Outdoor': False, 'ShowArea': True, 'BattleBack': 'cave1', 'MapPosition': RIME_POS},
        'biome': 'interior',
        'tileset': TID_CAVE,
        'raw': 'data/raw/316.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '316_rimeholt_gym_under_ice_grotto.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/rimeholt_gym.py (Batch 3I): Rimeholt Gym - Under-Ice Grotto.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/316_rimeholt_gym_under_ice_grotto.yaml and data/raw/316.npy')
    return Lr


def main():
    verify_all_gym10_solvers()
    build_310()
    build_311()
    build_312()
    build_313()
    build_315()
    build_316()


if __name__ == '__main__':
    main()
