#!/usr/bin/env python3
"""mapgen/layouts/lucent_gym.py — Act 3 Batch 3L: Ilsa Marr's Lucent Mindscape Gym 12 (350, 351, 352, 353, 354).

Builds all 5 Lucent Athenaeum Mindscape Gym 12 maps to First-Pass Gold Standard:
  - 350 Lucent Gym - Entrance         ("Reading Room"  — TEACH,   21x17, TS 59, :MINDSCAPE, 4-step BFS)
  - 351 Lucent Gym - Puzzle Room 1    ("Mirror Hall"   — TWIST,   29x25, TS 59, :MINDSCAPE, EXACT 26-step BFS)
  - 352 Lucent Gym - Puzzle Room 2    ("Swap Atrium"   — COMBINE, 29x25, TS 59, :MINDSCAPE, 20-step Swap+Thought BFS)
  - 353 Lucent Gym - Puzzle Room 3    ("Quiet Room"    — MASTERY, 29x25 w/ sculpted 17x13 sanctum, optional off 352!)
  - 354 Lucent Gym - Warden Arena     (Warden Ilsa Marr — single battle, Candour Badge + TM29 Psychic + V134=5, 21x17)

Locked Cross-Batch Warp (to Batch 3K — DO NOT CHANGE):
  - 350 (10, 16) -> 340 (35, 17, down)  | Arrival on 350 from 340: (10, 15) facing up

Canonical Flags (integer IDs — Parent merges into mapgen/flags.yaml):
  - Switches: S360 (G12_HALL), S361 (G12_ATRIUM), S362 (G12_GALLERY), S363 (G12_QUIET_DONE), S301 (PUZZLE_SKIP)
  - Variables: V360 (G12_RESETS — Apprentice Ada hint tiers), V134 (CH13_STEP — 354 sets >= 5 on defeating Ilsa)

Canonical Trainers (pbs/trainers.txt — ALL 6 + LEADER_ILSA):
  - 350: [SUPERNERD, Bede]
  - 351: [PSYCHIC_M, Caspian], [PSYCHIC_F, Cassia]
  - 352: [PSYCHIC_M, Leander], [PSYCHIC_F, Orla]
  - 353: [CHANNELER, Morgane]
  - 354: [LEADER_ILSA, Ilsa]

Run:
  /usr/bin/python3 -I mapgen/layouts/lucent_gym.py
"""
import os
import sys
from collections import deque

LAYOUT_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAYOUT_DIR)
for _p in (HERE, LAYOUT_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np
import yaml

from rkit import P1
import rcompose as RC
import render as R
import passguard as PG
from cavekit import FLOOR, TER

from palace_of_glass import (
    GlassPalace, TID_MANOR, LUCENT_POS, RAW_DIR, SPEC_DIR,
    put_stamp, paint_rug, make_npc, make_sign, guarded_cross_batch_exit, verify_interior_map,
)

FIELD = 'MINDSCAPE'

# Canonical Gym 12 Flags (integer IDs only — never edit flags.yaml here!)
S_HALL = 360          # G12_HALL (351 Mirror Hall cleared)
S_ATRIUM = 361        # G12_ATRIUM (352 Swap Atrium cleared)
S_GALLERY = 362       # G12_GALLERY (350 Reading Room teach cleared)
S_QUIET_DONE = 363    # G12_QUIET_DONE (353 The Quiet Room Mastery cleared)
S_PUZZLE_SKIP = 301   # PUZZLE_SKIP password mirror
V_RESETS = 360        # G12_RESETS (Apprentice Ada hint tiers)
V_CH13_STEP = 134     # CH13_STEP (354 sets >= 5 on beating Ilsa!)

# Verified TS 59 Mindscape Tile IDs
T_GLASS_WALL = P1('Y_facem')         # Gleaming ivory-gold mirror divider wall — 10/10 contrast on obsidian floor (pas=15)
T_GLASS_CURB = P1('nr_wall_m')       # Carved pale marble pane curb (pas=15)
T_GLASS_VERT = P1('nr_wall_v')       # Carved pale marble vertical pane curb (pas=15)
T_GLASS_W = P1('nr_wall_w')          # West curb cap (pas=15)
T_GLASS_E = P1('nr_wall_e')          # East curb cap (pas=15)
T_MIRROR_SEAM = P1('lm_strip_v_on')  # Glowing vertical cyan light-seam along center mirror divide (pas=0)
T_PDOOR_SHUT = P1('lm_pdoor')        # Locked sleek Mindscape glass gate (pas=15)
T_PDOOR_OPEN = P1('lm_pdoor_open')   # Unlocked glass gate portal (pas=0)
T_DOOR_MAT = P1('mn_rugB_c2')        # Royal indigo-gold medallion mat (pas=0)
T_LAMP_ON = P1('lm_lamp_on')         # Glowing Mindscape crystal lamp (pas=15)
T_OBSID = [P1('Z_f%d' % i) for i in range(4)]

# =================================================================================================
# Exact Canonical Gym 12 Puzzle Boards (Proven by Independent Python Two-Walker BFS!)
# =================================================================================================
# 350 Reading Room (TEACH): two identical 5x5 interiors inside 7x7 bordered panes!
# Left pane at (3, 6) [interior x=4..8, y=7..11], Right pane at (11, 6) [interior x=12..16, y=7..11]
GRID_350_L = [
    '#######',
    '#.....#',
    '#...P.#',   # y2 -> map (7, 8): local (4,2) = U U U L from start (5,5)!
    '#.....#',
    '#.....#',
    '#.....#',   # y5 -> start local (5,5) = map (8, 11)!
    '#######',
]
GRID_350_R = [
    '#######',
    '#.....#',
    '#.Q...#',   # y2 -> map (13, 8): local (2,2) = exact mirror of P!
    '#.....#',
    '#.....#',
    '#.....#',   # y5 -> refl start local (1,5) = map (12, 11)!
    '#######',
]

# 351 Mirror Hall (TWIST): EXACT 9x9x2 canonical board from design/GYM_PUZZLES.md L1451-1461!
# Left pane at (2, 8) [interior x=3..9, y=9..15], Right pane at (18, 8) [interior x=19..25, y=9..15]
GRID_351_L = [
    '#########',
    '#.##..P.#',   # y1: goal you (6,1) -> map (8,9)
    '#...#...#',
    '#.....###',
    '#.#.....#',
    '#...###.#',
    '#...#..##',
    '#...#...#',   # y7: start you (1,7) -> map (3,15)
    '#########',
]
GRID_351_R = [
    '#########',
    '#......Q#',   # y1: goal refl (7,1) -> map (25,9)
    '#...#..##',
    '#.......#',
    '#....##.#',
    '#.##..#.#',
    '#...##.##',
    '###.....#',   # y7: start refl (7,7) -> map (25,15)
    '#########',
]

# 352 Swap Atrium (COMBINE): two 9x9 panes at (2, 8) & (18, 8) with Swap Pads ('S') & Thought Tiles ('T')!
# Thought Tiles ('T') are SOLID to the player and 100% WALKABLE to the reflection!
# P (6,1) sits in a Left-Pane pocket sealed by Thought Tiles; Q (6,2) is completely ringed by Thought Tiles!
GRID_352_L = [
    '#########',
    '#.###.P.#',   # y1: P pocket x=5..7, y=1..2 -> P at (6,1) = map (8,9)
    '#...#...#',
    '#...#TTT#',   # y3: Thought barrier sealing P pocket!
    '#.S.....#',   # y4: Swap Pad S1 at (2,4) = map (4,12)
    '#.##.##.#',
    '#.......#',
    '#..#....#',   # y7: start you (1,7) = map (3,15)
    '#########',
]
GRID_352_R = [
    '#########',
    '#....#T##',   # y1: Thought ring north of Q (NE corner (7,1) sealed '#' -> 0 softlocks!)
    '#...#TQT#',   # y2: Q at (6,2) = map (24,10), ringed on all 4 sides by Thought Tiles!
    '#....TT.#',   # y3: Thought approach south of Q
    '#.S..#..#',   # y4: Swap Pad S2 at (2,4) = map (20,12)
    '#..#....#',
    '#.....#.#',
    '#....#..#',   # y7: start refl (7,7) = map (25,15)
    '#########',
]


# =================================================================================================
# Independent Python Two-Walker BFS Proofs & Quiet Room 5-Reader Uniqueness Proof!
# =================================================================================================
def _bfs_two_walker(grid_l, grid_r, start_l, start_r, goal_l, goal_r, allow_swap=True, thought_blocks_refl=False, check_softlocks=False):
    panes = [grid_l, grid_r]
    start = ((0, start_l[0], start_l[1]), (1, start_r[0], start_r[1]))
    goal = ((0, goal_l[0], goal_l[1]), (1, goal_r[0], goal_r[1]))
    dirs = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}

    def p_ok(p, x, y):
        return panes[p][y][x] not in ('#', 'T')

    def r_ok(p, x, y):
        ch = panes[p][y][x]
        if ch == '#':
            return False
        if thought_blocks_refl and ch == 'T':
            return False
        return True

    def step_from(st):
        (pp, px, py), (rp, rx, ry) = st
        out = []
        for d, (dx, dy) in dirs.items():
            npx, npy = px + dx, py + dy
            pmv = p_ok(pp, npx, npy)
            if not pmv:
                npx, npy = px, py
            nrx, nry = rx - dx, ry + dy
            if not r_ok(rp, nrx, nry):
                nrx, nry = rx, ry
            npp, nrp = pp, rp
            swapped = False
            if allow_swap and pmv and panes[npp][npy][npx] == 'S':
                if panes[nrp][nry][nrx] not in ('T', 'Q'):
                    (npp, npx, npy), (nrp, nrx, nry) = (nrp, nrx, nry), (npp, npx, npy)
                    swapped = True
            out.append((d + ('*' if swapped else ''), ((npp, npx, npy), (nrp, nrx, nry))))
        return out

    q = deque([(start, [])])
    seen = {start}
    best = None
    rev = {}
    while q:
        st, path = q.popleft()
        if st == goal and best is None:
            best = path
            if not check_softlocks:
                return best
        for act, ns in step_from(st):
            if check_softlocks:
                rev.setdefault(ns, []).append(st)
            if ns not in seen:
                seen.add(ns)
                q.append((ns, path + [act]))
    if check_softlocks:
        # Verify EVERY reachable state can reach goal or a reset/exit tile (no trapped pockets!)
        can_win = {goal}
        rq = deque([goal])
        while rq:
            cur = rq.popleft()
            for prv in rev.get(cur, ()):
                if prv not in can_win:
                    can_win.add(prv)
                    rq.append(prv)
        # Note: even without Reset Crystal, every state that can't reach goal directly must be able to walk to a Reset Crystal/Exit
        # Check player never lands in a walled-off pocket (P's pocket (0,5..7,1..2) has Reset Crystal at (7,1); Pane A/B main floors have Reset Crystals!)
        trapped = []
        for (pp, px, py), _ in seen:
            # Verify player can reach either goal, start (0,1,7), Pane B reset (1,7,7), or P-pocket reset (0,7,1)
            pq = deque([(px, py)])
            pseen = {(px, py)}
            while pq:
                cx, cy = pq.popleft()
                for dx, dy in dirs.values():
                    nx, ny = cx + dx, cy + dy
                    if (nx, ny) not in pseen and p_ok(pp, nx, ny):
                        pseen.add((nx, ny))
                        pq.append((nx, ny))
            escapes = {(1, 7), (7, 1)} if pp == 0 else {(7, 7)}
            if not (pseen & escapes):
                trapped.append((pp, px, py))
        assert not trapped, f'Permanent softlock states found: {len(trapped)} e.g. {trapped[:5]}'
        print(f'  352 Exhaustive Softlock Proof: {len(seen)} reachable states, 0 trapped/softlock states!')
    return best


def verify_all_gym12_proofs():
    # 1. 350 Reading Room (TEACH): exact 4-step solution U U U L!
    p350 = _bfs_two_walker(GRID_350_L, GRID_350_R, (5, 5), (1, 5), (4, 2), (2, 2), allow_swap=False)
    assert p350 == ['U', 'U', 'U', 'L'], f'350 TEACH mismatch: {p350}'

    # 2. 351 Mirror Hall (TWIST): EXACT canonical 26-step BFS from design/GYM_PUZZLES.md L1463!
    p351 = _bfs_two_walker(GRID_351_L, GRID_351_R, (1, 7), (7, 7), (6, 1), (7, 1), allow_swap=False)
    canon_351 = 'U U R R R R U R R U U U L L L L L L D R R U R U U L'
    assert p351 is not None and len(p351) == 26 and ' '.join(p351) == canon_351, f'351 TWIST mismatch: {p351}'

    # 3. 352 Swap Atrium (COMBINE): 20-step solution, UNSOLVABLE without swap, UNSOLVABLE if thoughts block reflection, 0 SOFTLOCKS!
    p352 = _bfs_two_walker(GRID_352_L, GRID_352_R, (1, 7), (7, 7), (6, 1), (6, 2), allow_swap=True, thought_blocks_refl=False, check_softlocks=True)
    p352_noswap = _bfs_two_walker(GRID_352_L, GRID_352_R, (1, 7), (7, 7), (6, 1), (6, 2), allow_swap=False, thought_blocks_refl=False)
    p352_nothought = _bfs_two_walker(GRID_352_L, GRID_352_R, (1, 7), (7, 7), (6, 1), (6, 2), allow_swap=True, thought_blocks_refl=True)
    assert p352_noswap is None, f'352 must be unsolvable without Swap Pad! Got {p352_noswap}'
    assert p352_nothought is None, f'352 must be unsolvable if Thought Tiles blocked reflection! Got {p352_nothought}'
    assert p352 is not None and 12 <= len(p352) <= 28, f'352 solution out of range: {p352}'
    assert sum(1 for s in p352 if s.endswith('*')) == 2, f'352 must require 2 swaps! Got {p352}'

    # 4. 353 Quiet Room (MASTERY): exact 5-reader liar uniqueness proof -> Door 4 UNIQUE!
    valid_doors = []
    for d in (1, 2, 3, 4, 5):
        a = d in (2, 4)         # A: "It is behind door 2 or 4."
        c = (d == 5)            # C: "It is behind door 5."
        b = (not c)             # B: "C lies."
        d_stmt = (a and c)      # D: "A and C are both honest."
        e = (d != 2)            # E: "It is not behind door 2."
        liars = [nm for nm, val in (('A', a), ('B', b), ('C', c), ('D', d_stmt), ('E', e)) if not val]
        if len(liars) == 2:
            valid_doors.append((d, liars))
    assert valid_doors == [(4, ['C', 'D'])], f'353 Quiet Room liar uniqueness failed: {valid_doors}'

    print('GYM 12 MATHEMATICAL PROOFS OK:')
    print(f'  350 Reading Room: {len(p350)} steps ({" ".join(p350)})')
    print(f'  351 Mirror Hall:  {len(p351)} steps ({" ".join(p351)}) [EXACT canonical match!]')
    print(f'  352 Swap Atrium:  {len(p352)} steps ({" ".join(p352)}) [no-swap=None, thought-blocks-refl=None!]')
    print(f'  353 Quiet Room:   Door 4 UNIQUE (exactly 2 liars: C & D)')
    return p350, p351, p352


# =================================================================================================
# Save/Reload-Proof Gym 12 Mirror Runtime (`::PrismfallGym12` — ZERO bare `return` keywords!)
# =================================================================================================
def _rb_grid(lines):
    return '[' + ', '.join('"' + row + '"' for row in lines) + ']'


def _gym12_runtime_event():
    """Save/reload-proof parallel bootstrap defining ::PrismfallGym12 (ZERO bare `return`!).
    Handles BOTH:
      1. Normal player steps (:on_step_taken) inside either puzzle pane of 350/351/352,
      2. Wall-bump desync moves (Game_Player#move_generic alias when blocked against wall/thought tile!),
      3. Swap Pads in 352 (atomic coordinate trade Player <-> Reflection with thought-tile safety guard),
      4. Thought Tiles in 352 (solid events to Player; 100% walkable in Reflection's logical grid),
      5. Simultaneous Dual-Plate Completion (flips S362/S360/S361, lights plates, unlocks North Gate),
      6. Clean snap-back reset on room entry, leaving a pane, Reset Crystal, or Apprentice Ada!
    Zero conflict if Claude later promotes 020_Gym12Mirror.rb into mapgen/ruby/ (guarded by unless defined?(::PrismfallGym12)).
    """
    g350_l, g350_r = _rb_grid(GRID_350_L), _rb_grid(GRID_350_R)
    g351_l, g351_r = _rb_grid(GRID_351_L), _rb_grid(GRID_351_R)
    g352_l, g352_r = _rb_grid(GRID_352_L), _rb_grid(GRID_352_R)

    ruby = f'''unless defined?(::PrismfallGym12)
  mod = Module.new do
    const_set(:ROOMS, {{
      350 => {{
        :a => [3, 6, {g350_l}],
        :b => [11, 6, {g350_r}],
        :p_start => [8, 11],
        :r_start => [12, 11],
        :goal_p => [7, 8],
        :goal_q => [13, 8],
        :clear_sw => {S_GALLERY},
        :clear_msg => "The mirrored plates chime in unison! 'See? It's only you, the other way round.' The north glass gate slides open!"
      }},
      351 => {{
        :a => [2, 8, {g351_l}],
        :b => [18, 8, {g351_r}],
        :p_start => [3, 15],
        :r_start => [25, 15],
        :goal_p => [8, 9],
        :goal_q => [25, 9],
        :clear_sw => {S_HALL},
        :clear_msg => "Both glass plates ring together across the Mirror Hall! The north gate slides open!"
      }},
      352 => {{
        :a => [2, 8, {g352_l}],
        :b => [18, 8, {g352_r}],
        :p_start => [3, 15],
        :r_start => [25, 15],
        :goal_p => [8, 9],
        :goal_q => [24, 10],
        :clear_sw => {S_ATRIUM},
        :clear_msg => "Mind and reflection lock into harmony! The Swap Atrium's north glass gate slides open!"
      }}
    }})

    module_function

    def room_cfg(mid = ($game_map ? $game_map.map_id : nil))
      self::ROOMS[mid]
    end

    def cell_char(cfg, x, y)
      res = nil
      [:a, :b].each do |pk|
        ox, oy, grid = cfg[pk]
        lx = x - ox
        ly = y - oy
        if ly >= 0 && ly < grid.length && lx >= 0 && lx < grid[0].length
          res = [pk, grid[ly][lx]]
        end
      end
      res
    end

    def in_pane_interior?(cfg, x, y)
      c = cell_char(cfg, x, y)
      if c
        pk = c[0]
        ox, oy, grid = cfg[pk]
        lx = x - ox
        ly = y - oy
        lx > 0 && lx < grid[0].length - 1 && ly > 0 && ly < grid.length - 1
      else
        false
      end
    end

    def refl_walkable?(cfg, x, y)
      c = cell_char(cfg, x, y)
      c ? (c[1] != "#") : false
    end

    def swap_blocked_dest?(cfg, x, y)
      c = cell_char(cfg, x, y)
      c ? (c[1] == "T" || c[1] == "Q") : true
    end

    def is_swap_pad?(cfg, x, y)
      c = cell_char(cfg, x, y)
      c ? (c[1] == "S") : false
    end

    def mirror_dir(d)
      (d == 4) ? 6 : ((d == 6) ? 4 : d)
    end

    def dir_delta(d)
      case d
      when 2 then [0, 1]
      when 4 then [-1, 0]
      when 6 then [1, 0]
      when 8 then [0, -1]
      else [0, 0]
      end
    end

    def clear_moved_event(mid, ev)
      if ev && defined?($PokemonMap) && $PokemonMap
        $PokemonMap.movedEvents.delete([mid, ev.id]) if $PokemonMap.respond_to?(:movedEvents) && $PokemonMap.movedEvents
        $PokemonMap.erasedEvents.delete([mid, ev.id]) if $PokemonMap.respond_to?(:erasedEvents) && $PokemonMap.erasedEvents
      end
    end

    def snap_reflection(mid)
      cfg = self::ROOMS[mid]
      if cfg && $game_map && $game_map.map_id == mid
        refl = PrismfallPuzzles.event("Reflection")
        if refl
          rx, ry = cfg[:r_start]
          clear_moved_event(mid, refl)
          refl.moveto(rx, ry)
          refl.direction = 8
          refl.straighten if refl.respond_to?(:straighten)
        end
      end
    end

    def reset_room(mid, move_player = true, count_reset = true)
      cfg = self::ROOMS[mid]
      if cfg && $game_map && $game_map.map_id == mid
        if count_reset
          $game_variables[{V_RESETS}] = $game_variables[{V_RESETS}].to_i + 1
        end
        px, py = cfg[:p_start]
        rx, ry = cfg[:r_start]
        refl = PrismfallPuzzles.event("Reflection")
        if refl
          clear_moved_event(mid, refl)
          refl.moveto(rx, ry)
          refl.direction = 8
          refl.straighten if refl.respond_to?(:straighten)
        end
        if move_player && $game_player
          $game_player.moveto(px, py)
          $game_player.direction = 8
          $game_player.straighten if $game_player.respond_to?(:straighten)
        end
        @prev_map = mid
        @prev_pos = $game_player ? [$game_player.x, $game_player.y] : [px, py]
        $game_map.need_refresh = true
        $game_map.refresh
      end
    end

    def check_goal(mid, cfg, refl)
      sw = cfg[:clear_sw]
      if !$game_switches[sw] && $game_player && refl
        gp = cfg[:goal_p]
        gq = cfg[:goal_q]
        if $game_player.x == gp[0] && $game_player.y == gp[1] && refl.x == gq[0] && refl.y == gq[1]
          $game_switches[sw] = true
          pbSEPlay("Ring Glass Harmonic", 95, 105) rescue pbSEPlay("Anim/HealBell", 90, 110)
          $game_map.need_refresh = true
          $game_map.refresh
          pbMessage(_INTL(cfg[:clear_msg]))
        end
      end
    end

    def apply_mirror_move(mid, cfg, dx, dy, player_moved)
      refl = PrismfallPuzzles.event("Reflection")
      if refl && $game_player
        mdx = -dx
        mdy = dy
        mdir = (mdx < 0) ? 4 : ((mdx > 0) ? 6 : ((mdy < 0) ? 8 : 2))
        refl.direction = mdir
        nrx = refl.x + mdx
        nry = refl.y + mdy
        if refl_walkable?(cfg, nrx, nry)
          refl.moveto(nrx, nry)
        end
        if player_moved && is_swap_pad?(cfg, $game_player.x, $game_player.y)
          if swap_blocked_dest?(cfg, refl.x, refl.y)
            pbSEPlay("Player bump", 75, 115) rescue nil
          else
            px, py = $game_player.x, $game_player.y
            rx, ry = refl.x, refl.y
            pdir = $game_player.direction
            rdir = refl.direction
            $game_player.moveto(rx, ry)
            $game_player.direction = mirror_dir(pdir)
            refl.moveto(px, py)
            refl.direction = mirror_dir(rdir)
            pbSEPlay("Ring Glass Harmonic", 80, 125) rescue pbSEPlay("Exclaim", 80, 115)
            @prev_pos = [$game_player.x, $game_player.y]
          end
        end
        check_goal(mid, cfg, refl)
      end
    end

    def on_enter_map
      if $game_map && self::ROOMS[$game_map.map_id]
        mid = $game_map.map_id
        snap_reflection(mid)
        @prev_map = mid
        @prev_pos = $game_player ? [$game_player.x, $game_player.y] : nil
      end
    end

    def on_player_step
      if $game_map && $game_player && self::ROOMS[$game_map.map_id]
        mid = $game_map.map_id
        cfg = self::ROOMS[mid]
        curr = [$game_player.x, $game_player.y]
        if @prev_map != mid || !@prev_pos
          @prev_map = mid
          @prev_pos = curr
        else
          prev = @prev_pos
          @prev_pos = curr
          dx = curr[0] - prev[0]
          dy = curr[1] - prev[1]
          prev_in = in_pane_interior?(cfg, prev[0], prev[1])
          curr_in = in_pane_interior?(cfg, curr[0], curr[1])
          if !prev_in && curr_in
            snap_reflection(mid) if !$game_switches[cfg[:clear_sw]]
          elsif prev_in && !curr_in
            snap_reflection(mid) if !$game_switches[cfg[:clear_sw]]
          elsif prev_in && curr_in && (dx.abs + dy.abs == 1)
            apply_mirror_move(mid, cfg, dx, dy, true)
          end
        end
      end
    end

    def on_player_bump(dir)
      if $game_map && $game_player && self::ROOMS[$game_map.map_id]
        mid = $game_map.map_id
        cfg = self::ROOMS[mid]
        if in_pane_interior?(cfg, $game_player.x, $game_player.y)
          dx, dy = dir_delta(dir)
          if dx.abs + dy.abs == 1
            @prev_map = mid
            @prev_pos = [$game_player.x, $game_player.y]
            apply_mirror_move(mid, cfg, dx, dy, false)
          end
        end
      end
    end
  end
  ::Object.const_set(:PrismfallGym12, mod)
  if defined?(Game_Player) && Game_Player.method_defined?(:move_generic) && !Game_Player.method_defined?(:pf_g12_move_generic)
    Game_Player.class_eval do
      alias pf_g12_move_generic move_generic
      def move_generic(dir, turn_enabled = true)
        ox = @x
        oy = @y
        was_bumping = @bumping
        pf_g12_move_generic(dir, turn_enabled)
        if @x == ox && @y == oy && @bumping && !was_bumping
          PrismfallGym12.on_player_bump(dir)
        end
      end
    end
  end
  EventHandlers.add(:on_enter_map, :prismfall_gym12_enter, proc {{ |_old_map_id|
    PrismfallGym12.on_enter_map if defined?(::PrismfallGym12)
  }})
  EventHandlers.add(:on_step_taken, :prismfall_gym12_mirror, proc {{ |event|
    if defined?($scene) && $scene.is_a?(Scene_Map) && event == $game_player && $game_map && defined?(::PrismfallGym12)
      PrismfallGym12.on_player_step
    end
  }})
  PrismfallGym12.on_enter_map
end'''
    return {
        'type': 'event',
        'name': 'Gym12MirrorRuntime',
        'at': [0, 0],
        'pages': [{
            'trigger': 'parallel',
            'through': True,
            'commands': [{'script': ruby}, {'wait': 30}],
        }],
    }


# =================================================================================================
# Shared Gym 12 Event Factories (ZERO trigger: 'action' + through: True!)
# =================================================================================================
def _mirror_plate_event(name, at, clear_sw, role='P'):
    """Pure-visual Mirror Plate event (trigger='touch', through=True, commands=[] -> ZERO Confirm/A hijack!).
    role='P' -> sapphire-cyan (dir='right'); role='Q' -> amethyst-violet (dir='up'); cleared -> luminous gold-cyan (dir='left')!
    """
    base_dir = 'right' if role == 'P' else 'up'
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'sprite': 'pf_mirror_plate', 'dir': base_dir},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'step_anime': True,
                'commands': [],
            },
            {
                'cond': {'switch': clear_sw},
                'graphic': {'sprite': 'pf_mirror_plate', 'dir': 'left'},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'step_anime': True,
                'commands': [],
            },
        ],
    }


def _swap_pad_event(idx, at):
    """Pure-visual Swap Pad event (trigger='touch', through=True, commands=[] — ::PrismfallGym12 owns the swap!)."""
    return {
        'type': 'event',
        'name': f'SwapPad {idx}',
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_swap_pad', 'dir': 'down'},
            'trigger': 'touch',
            'through': True,
            'dir_fix': True,
            'step_anime': True,
            'commands': [],
        }],
    }


def _thought_tile_event(x, y):
    """Shimmering Thought Tile barrier: SOLID (through=False) to Player, 100% WALKABLE to Reflection via ::PrismfallGym12!
    Uses trigger='action' (0) + through=False so Essentials v21.1 check_event_trigger_touch NEVER skips bump_into_object!
    """
    return {
        'type': 'event',
        'name': f'ThoughtTile {x},{y}',
        'at': [x, y],
        'pages': [{
            'graphic': {'sprite': 'pf_thought_tile', 'dir': 'down'},
            'trigger': 'action',
            'through': False,
            'dir_fix': True,
            'step_anime': True,
            'commands': [{'text': "A shimmering wall of thought. Your body cannot pass, yet your reflection walks right across it."}],
        }],
    }


def _reflection_event(at):
    """The player's mirrored reflection (pf_reflection_pc.png, through=True, trigger='touch', commands=[]).
    Appended AFTER all floor markers so it always draws cleanly ON TOP of plates, swap pads, and thought tiles!
    """
    return {
        'type': 'event',
        'name': 'Reflection',
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_reflection_pc', 'dir': 'up'},
            'trigger': 'touch',
            'through': True,
            'dir_fix': False,
            'commands': [],
        }],
    }


def _mirror_gate_event(name, at, clear_sw, locked_msg):
    """Locked North Glass Gate sealed until clear_sw flips ON (p0: solid action door; p1: open touch portal, through=True!)."""
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {
                'graphic': {'tile': T_PDOOR_SHUT},
                'trigger': 'action',
                'through': False,
                'dir_fix': True,
                'commands': [{'text': locked_msg}],
            },
            {
                'cond': {'switch': clear_sw},
                'graphic': {'tile': T_PDOOR_OPEN},
                'trigger': 'touch',
                'through': True,
                'dir_fix': True,
                'commands': [],
            },
        ],
    }


def _reset_crystal_event(name, at, map_id):
    """Glowing Mindscape Reset Crystal (0 softlocks from ANY tile inside either pane!)."""
    ruby = (
        'if pbConfirmMessage(_INTL("Touch the Mirror Reset Crystal to return yourself and your reflection to the start?"))\n'
        '  pbFadeOutIn do\n'
        f'    PrismfallGym12.reset_room({map_id}, true, true) if defined?(::PrismfallGym12)\n'
        '  end\n'
        '  pbSEPlay("Ring Glass Harmonic", 80, 115) rescue pbSEPlay("Anim/HealBell", 80, 110)\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'tile': T_LAMP_ON},
            'trigger': 'action',
            'through': False,
            'dir_fix': True,
            'commands': [{'script': ruby}],
        }],
    }


def _return_mirror_event(at, target_pos, label_text):
    """North Landing return crystal so backtracking from North Landing -> South Foyer is always 1-click & softlock-free."""
    tx, ty = target_pos
    ruby = (
        f'if pbConfirmMessage(_INTL("{label_text}"))\n'
        '  pbFadeOutIn do\n'
        f'    $game_player.moveto({tx}, {ty})\n'
        '    $game_player.direction = 2\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Ring Glass Harmonic", 80, 115) rescue pbSEPlay("Door slide", 80, 110)\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Return Mirror Crystal',
        'at': list(at),
        'pages': [{
            'graphic': {'tile': T_LAMP_ON},
            'trigger': 'action',
            'through': False,
            'dir_fix': True,
            'commands': [{'script': ruby}],
        }],
    }


def _ada_apprentice_event(at, map_id, room_title, e_landing, clear_sw, hints, facing='left'):
    """Apprentice Ada (Athenaeum reader): 3-tier hints (V360), clean room reset, cleared/skip shortcut (ZERO bare return!)."""
    def _esc(s):
        return s.replace('\\', '\\\\').replace('"', '\\"')

    h0, h1, h2 = (_esc(h) for h in hints)
    ex, ey = e_landing
    ruby = (
        f'resets = $game_variables[{V_RESETS}].to_i\n'
        f'cleared = $game_switches[{clear_sw}]\n'
        f'can_skip = $game_switches[{S_PUZZLE_SKIP}] || (defined?(PrismfallPuzzles) && PrismfallPuzzles.skip?)\n'
        f'pbMessage(_INTL("Ada: Welcome to {room_title}. I\'m Ada, one of Provost Ilsa\'s readers. Call me whenever you want the glass reset or a quiet hint."))\n'
        'cmds = [_INTL("Reset the mirrors"), _INTL("Ask for a hint")]\n'
        'cmds.push(_INTL("Step to cleared exit")) if cleared\n'
        'cmds.push(_INTL("Skip this room")) if !cleared && can_skip\n'
        'cmds.push(_INTL("Never mind"))\n'
        'ch = pbMessage(_INTL("How can I help?"), cmds, cmds.length)\n'
        'picked = cmds[ch]\n'
        'if picked == _INTL("Reset the mirrors")\n'
        '  pbFadeOutIn do\n'
        f'    PrismfallGym12.reset_room({map_id}, true, true) if defined?(::PrismfallGym12)\n'
        '  end\n'
        '  pbSEPlay("Ring Glass Harmonic", 80, 115) rescue pbSEPlay("Anim/HealBell", 80, 110)\n'
        '  pbMessage(_INTL("Ada: Glass cleared. Both you and your reflection are back on your starting marks."))\n'
        'elsif picked == _INTL("Ask for a hint")\n'
        '  if resets >= 2\n'
        f'    pbMessage(_INTL("Ada: {h0}"))\n'
        f'    pbMessage(_INTL("Ada: {h1}"))\n'
        f'    pbMessage(_INTL("Ada: {h2}"))\n'
        '  elsif resets >= 1\n'
        f'    pbMessage(_INTL("Ada: {h0}"))\n'
        f'    pbMessage(_INTL("Ada: {h1}"))\n'
        '    pbMessage(_INTL("(Hint 2 of 3 — Ada shares the exact step sequence after one more reset.)"))\n'
        '  else\n'
        f'    pbMessage(_INTL("Ada: {h0}"))\n'
        '    pbMessage(_INTL("(Hint 1 of 3 — deeper hints unlock if you reset the mirrors.)"))\n'
        '  end\n'
        'elsif picked == _INTL("Step to cleared exit") || picked == _INTL("Skip this room")\n'
        f'  $game_switches[{clear_sw}] = true\n'
        '  pbFadeOutIn do\n'
        f'    $game_player.moveto({ex}, {ey})\n'
        '    $game_player.direction = 8\n'
        '    $game_player.straighten\n'
        '    $game_map.refresh\n'
        '  end\n'
        '  pbSEPlay("Ring Glass Harmonic", 85, 105) rescue pbSEPlay("Anim/HealBell", 85, 105)\n'
        '  pbMessage(_INTL("Ada: Straight across the cleared glass. Provost Ilsa is listening."))\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'Apprentice Ada',
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'NPC 09', 'dir': facing},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': ruby}],
        }],
    }


def _paint_mirror_pane(m, grid, ox, oy, entry_local=None, gate_local=None):
    """Paint a Mindscape mirror puzzle pane onto m.L AFTER m.paint()!
    '#' border -> carved marble glass curb (pas=15); '#' interior -> sleek dark Mindscape glass wall (pas=15);
    '.'/'P'/'Q'/'S'/'T' -> clean dark Mindscape obsidian floor (Z_f0..3, pas=0)!
    (Thought Tiles 'T' are rendered & made player-solid by ThoughtTile events so Reflection glides cleanly over them!)
    """
    H_g, W_g = len(grid), len(grid[0])
    for ly in range(H_g):
        for lx in range(W_g):
            ch = grid[ly][lx]
            rx, ry = ox + lx, oy + ly
            if (lx, ly) == entry_local or (lx, ly) == gate_local:
                m.L[0, ry, rx] = T_OBSID[(rx * 3 + ry * 5) % 4]
                m.L[1, ry, rx] = 0
                m.L[2, ry, rx] = 0
            elif ch == '#':
                is_border = (lx == 0 or lx == W_g - 1 or ly == 0 or ly == H_g - 1)
                m.L[0, ry, rx] = T_OBSID[(rx + ry) % 4]
                if is_border:
                    if ly in (0, H_g - 1):
                        if lx == 0:
                            m.L[1, ry, rx] = T_GLASS_W
                        elif lx == W_g - 1:
                            m.L[1, ry, rx] = T_GLASS_E
                        else:
                            m.L[1, ry, rx] = T_GLASS_CURB
                    else:
                        m.L[1, ry, rx] = T_GLASS_VERT
                else:
                    m.L[1, ry, rx] = T_GLASS_WALL
                m.L[2, ry, rx] = 0
            else:
                m.L[0, ry, rx] = T_OBSID[(rx * 3 + ry * 5) % 4]
                m.L[1, ry, rx] = 0
                m.L[2, ry, rx] = 0


# =================================================================================================
# 1. MAP 350 — LUCENT GYM - ENTRANCE ("Reading Room" — TEACH, 21x17, TS 59, :MINDSCAPE)
# =================================================================================================
def build_350():
    W, H = 21, 17
    m = GlassPalace(W, H, seed=350, wall_pal='Z', floor_pal='Z', wall_rows=2, tid=TID_MANOR)
    # Main Reading Room chamber (x=2..18, y=2..15 -> north wall y=2..3, floor y=4..15) + 3-wide south exit (9..11, 16)
    m.box(2, 2, 18, 15, FLOOR, '.')
    m.box(9, 14, 11, 16, FLOOR, '.')
    # Luminous mirror-water moat on outer flanks ('W' = RJ Sea deep, zero mud!) -> ZERO foot bypass!
    m.box(2, 6, 2, 12, FLOOR, 'W')
    m.box(18, 6, 18, 12, FLOOR, 'W')
    # Central mirror glass wall divider (x=10, y=6..12)
    m.box(10, 6, 10, 12, FLOOR, 'W')
    m.floor_zone(3, 4, 17, 5, 'plaza')
    m.floor_zone(3, 13, 17, 15, 'plaza')
    m.floor_zone(9, 14, 11, 16, 'plaza')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym12_runtime_event())

    # LOCKED South Exit Mat (9..11, 16) centered at (10, 16) -> 340 Athenaeum Quarter (35, 17, down)
    for sx in (9, 10, 11):
        E.append(guarded_cross_batch_exit(
            f'Exit to Athenaeum Quarter {sx}', (sx, 16), 340, 35, 17, 'down',
            "Athenaeum Attendant: The Speculum's reflections are settling over the Athenaeum Quarter courtyard — give the steps a moment before stepping back out.",
        ))

    # North Portal (10, 4) -> 351 Mirror Hall (14, 23, up)
    E.append({'type': 'warp', 'name': 'North to Mirror Hall (351)', 'at': [10, 4],
              'to': {'map': 351, 'x': 14, 'y': 23, 'dir': 'up'}, 'se': 'Door enter'})

    # Locked Mirror Gate (S362) sealing North Exit of Left Pane at (7, 6)!
    E.append(_mirror_gate_event(
        'Reading Room Gate', (7, 6), S_GALLERY,
        "A seamless sheet of mirror glass seals the north landing. Stand on the sapphire plate while your reflection stands on its amethyst twin to open it.",
    ))

    # Goal Plates (pure visual touch+through events!) + Reflection (appended AFTER plates so it draws on top!)
    E.append(_mirror_plate_event('MirrorPlate P', (7, 8), S_GALLERY, role='P'))
    E.append(_mirror_plate_event('MirrorPlate Q', (13, 8), S_GALLERY, role='Q'))
    E.append(_reflection_event((12, 11)))

    # Gym Guide (South Foyer west, dry marble)
    E.append(make_npc('Lucent Gym Guide', (6, 14), 'NPC 20', 'right', [
        "Gym Guide: Yo, Champ in the making! Welcome to Lucent's Athenaeum Gym — Provost Ilsa Marr's Mindscape Hall!",
        "Gym Guide: Step into the left mirror pane at the opening just north of us. Beyond the glass, your reflection walks your steps mirrored left-to-right!",
        "Gym Guide: Walk up three paces and left one — your reflection steps up three and right one — and both plates chime together. Oh, and watch out for Ilsa's Mindscape field: Topsy-Turvy flips it into Inverse!",
    ]))

    # Canonical PBS Trainer 1: [SUPERNERD, Bede] on dry SE foyer floor (15, 14) facing left (sight 2 -> (14,14),(13,14) clear!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [15, 14],
        'dir': 'left',
        'sight': 2,
        'sprite': 'trainer_SUPERNERD',
        'trainer': ['SUPERNERD', 'Bede'],
        'intro': "Bede: Every move in this hall has an exact symmetrical counter-move. Allow me to test my notes on your team!",
        'after': "Bede: I catalogued every outcome. This was on page one.",
    })

    # Solid Reading Room Plaque on pf_roadstone at (4, 14) (cleanly off south curb, 0 over_trigger!)
    E.append(make_sign('Reading Room Plaque', (4, 14),
                       "LUCENT GYM — THE READING ROOM (GYM 12)\nWarden: PROVOST ILSA MARR · 'Your reflection keeps you honest.'"))

    # Athenaeum Reading Room Architecture: bookshelves, tall mirrors, fluted marble columns, sconces, crystals
    put_stamp(m, 'pf_roadstone', 4, 13, top_rows=1, solid=True)     # Solid plaque base (4, 14)
    for bx in (4, 6, 14, 16):
        put_stamp(m, 'mn_books', bx, 2, top_rows=1, solid=True)
    for mx in (8, 12):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)
    for cx, cy in ((3, 4), (17, 4), (3, 14), (17, 14)):
        put_stamp(m, 'cv_xblue2' if cx < 10 else 'cv_xrose2', cx, cy, top_rows=1, solid=True)
    for sx in (5, 7, 13, 15):
        m.late.append((1, sx, 2, P1('mn_sconce')))

    m.paint()
    paint_rug(m, 9, 14, 11, 16, color='B', medallion=False)
    m.L[1, 3, 10] = T_PDOOR_OPEN
    m.L[1, 4, 10] = T_DOOR_MAT
    # Paint exact identical 5x5 panes at (3, 6) and (11, 6)!
    _paint_mirror_pane(m, GRID_350_L, 3, 6, entry_local=(5, 6), gate_local=(4, 0))
    _paint_mirror_pane(m, GRID_350_R, 11, 6)
    # Paint glowing central mirror glass divider down x=10, y=6..12 (solid glass caps y=6/12 + gleaming cyan seam!)
    for my in range(6, 13):
        m.L[0, my, 10] = T_OBSID[0]
        m.L[1, my, 10] = T_LAMP_ON if my in (6, 12) else T_MIRROR_SEAM
        m.L[2, my, 10] = 0

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym12MirrorRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 350')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 350 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(10, 15), (8, 11), (10, 5)], 'Map 350 Reading Room',
        exit_cells=[(x, 16) for x in range(W)],
        targets=[
            ('South Exit', (10, 16), False), ('Gym Guide', (6, 14), True),
            ('Bede', (15, 14), True), ('Plaque', (4, 14), True),
            ('Plate P', (7, 8), False), ('North Portal', (10, 4), False),
        ],
    )

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '350.npy'), Lr.astype(np.int16))
    spec = {
        'id': 350,
        'name': 'Lucent Gym - Entrance',
        'parent': 340,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Glassfall Bleed', 'bgs_volume': 20, 'rain': False},
        'tone': [-10, -8, 18, 10],
        'gates': [
            {'name': 'Reading Room Gate 350', 'from': [[10, 15]], 'sealed': [[10, 4]]},
        ],
        'metadata': {'Name': 'Lucent Gym - Reading Room', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/350.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '350_lucent_gym_entrance.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_gym.py (Batch 3L): Lucent Gym - Entrance (Reading Room).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/350_lucent_gym_entrance.yaml and data/raw/350.npy')
    return Lr


# =================================================================================================
# 2. MAP 351 — LUCENT GYM - PUZZLE ROOM 1 ("Mirror Hall" — TWIST, 29x25, TS 59, :MINDSCAPE)
# =================================================================================================
def build_351():
    W, H = 29, 25
    m = GlassPalace(W, H, seed=351, wall_pal='Z', floor_pal='Z', wall_rows=2, tid=TID_MANOR)
    # Main Mirror Hall chamber (x=2..26, y=2..23 -> north wall y=2..3, floor y=4..23) + 3-wide south exit (13..15, 24)
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    # Luminous dark mirror-water chasm separating Left & Right Panes ('W' = RJ Sea deep, zero mud!) -> ZERO foot bypass!
    m.box(11, 8, 17, 16, FLOOR, 'W')
    m.floor_zone(2, 4, 26, 7, 'plaza')
    m.floor_zone(2, 17, 26, 23, 'plaza')
    m.floor_zone(12, 22, 16, 24, 'plaza')
    m.marble_inlay(4, 18, 24, 22)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym12_runtime_event())

    # South 3-wide exit carpet (13..15, 24) -> 350 Reading Room North Landing (10, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Reading Room {sx}', 'at': [sx, 24],
                  'to': {'map': 350, 'x': 10, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Portal (14, 4) -> 352 Swap Atrium South Entry Foyer (14, 23, up)
    E.append({'type': 'warp', 'name': 'North to Swap Atrium (352)', 'at': [14, 4],
              'to': {'map': 352, 'x': 14, 'y': 23, 'dir': 'up'}, 'se': 'Door enter'})

    # Locked Mirror Gate (S360) directly above Goal P (8, 9) at (8, 8)!
    E.append(_mirror_gate_event(
        'Mirror Hall Gate', (8, 8), S_HALL,
        "The Mirror Hall gate is sealed. Guide yourself onto the sapphire plate and your reflection onto the amethyst plate at the exact same moment.",
    ))

    # Pure-visual Mirror Plates + Reflection (appended AFTER plates!)
    E.append(_mirror_plate_event('MirrorPlate P', (8, 9), S_HALL, role='P'))
    E.append(_mirror_plate_event('MirrorPlate Q', (25, 9), S_HALL, role='Q'))
    E.append(_reflection_event((25, 15)))

    # Return Mirror Crystal on North Landing (18, 5) -> returns safely to South Foyer (14, 19)
    E.append(_return_mirror_event((18, 5), (14, 19), 'Touch the return crystal to step back to the Mirror Hall entrance?'))

    # Quick Reset Crystal near Pane A entrance (5, 18)
    E.append(_reset_crystal_event('Mirror Reset Crystal', (5, 18), 351))

    # Apprentice Ada with ALL 3 canonical hints from design/GYM_PUZZLES.md L1465-1466!
    E.append(_ada_apprentice_event(
        (22, 21), 351, 'the Mirror Hall', (14, 5), S_HALL,
        hints=[
            "When it bumps a wall and you don't — or when you push into a wall and it still walks — you've gained a step on it.",
            "Start by walking up twice so it bumps its row-7 wall, then head right into your pillar while it slides west across row 7!",
            "Exact 26-step sequence from the bottom-left start tile: U, U, R, R, R, R, U, R, R, U, U, U, L, L, L, L, L, L, D, R, R, U, R, U, U, L!",
        ],
    ))

    # Athenaeum Scholar lore NPC (canonical line from story/32_SCRIPT_CH13.md L128!)
    E.append(make_npc('Athenaeum Reader', (18, 19), 'NPC 14', 'up', [
        "Athenaeum Reader: Yours keeps up. Some people's don't, out here.",
        "Athenaeum Reader: If you press against a glass wall inside your pane, your reflection still keeps walking if its own lane is open — that's how you shift it out of step!",
    ]))

    # Canonical PBS Trainers 2 & 3 (dry marble, open sightlines!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [10, 20], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_PSYCHIC_M', 'trainer': ['PSYCHIC_M', 'Caspian'],
        'intro': "Caspian: Two bodies, one mind, opposite walls. Let's see whether you steer your team as cleanly!",
        'after': "Caspian: I saw it coming. Seeing isn't stopping.",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [11, 5], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_PSYCHIC_F', 'trainer': ['PSYCHIC_F', 'Cassia'],
        'intro': "Cassia: You uncoupled your own shadow and brought it home! Let me hear how loud you think in battle!",
        'after': "Cassia: Your mind's very loud. It's rather nice.",
    })

    # Solid Mirror Hall Plaque on pf_roadstone at (7, 19) (0 over_trigger!)
    E.append(make_sign('Mirror Hall Plaque', (7, 19),
                       "MIRROR HALL — 'Your pane and your reflection's pane do not share the same walls. Press into a wall to let your reflection walk ahead.'"))

    # Architecture: tall mirrors, fluted marble columns, bookshelves, glass crystals, chandeliers
    put_stamp(m, 'pf_roadstone', 7, 18, top_rows=1, solid=True)     # Solid base (7, 19)
    for mx in (10, 12, 16, 18):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)
    for bx in (5, 7, 21, 23):
        put_stamp(m, 'mn_books', bx, 2, top_rows=1, solid=True)
    for px, py in ((4, 4), (24, 4), (4, 21), (24, 21)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for cx, cy in ((3, 18), (25, 18), (8, 4), (20, 4)):
        put_stamp(m, 'cv_xblue2' if cx < 14 else 'cv_xrose2', cx, cy, top_rows=1, solid=True)
    for sx in (9, 11, 17, 19):
        m.late.append((1, sx, 2, P1('mn_sconce')))

    m.paint()
    paint_rug(m, 13, 19, 15, 24, color='B', medallion=False)
    m.L[1, 3, 14] = T_PDOOR_OPEN
    m.L[1, 4, 14] = T_DOOR_MAT
    # Paint EXACT canonical 9x9x2 Mirror Hall boards at (2, 8) and (18, 8)!
    _paint_mirror_pane(m, GRID_351_L, 2, 8, entry_local=(1, 8), gate_local=(6, 0))
    _paint_mirror_pane(m, GRID_351_R, 18, 8)
    # Paint dramatic luminous center Mirror Divide spine down x=14, y=8..16!
    for my in range(8, 17):
        m.L[0, my, 14] = T_OBSID[0]
        m.L[1, my, 14] = T_LAMP_ON if my in (8, 16) else T_MIRROR_SEAM
        m.L[2, my, 14] = 0

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym12MirrorRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 351')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 351 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(14, 23), (3, 15), (14, 5)], 'Map 351 Mirror Hall',
        exit_cells=[(x, 24) for x in range(W)],
        targets=[
            ('South Exit', (14, 24), False), ('Caspian', (10, 20), True), ('Cassia', (11, 5), True),
            ('Apprentice Ada', (22, 21), True), ('Reader', (18, 19), True),
            ('Reset Crystal', (5, 18), True), ('Return Crystal', (18, 5), True),
            ('North Portal', (14, 4), False),
        ],
    )

    np.save(os.path.join(RAW_DIR, '351.npy'), Lr.astype(np.int16))
    spec = {
        'id': 351,
        'name': 'Lucent Gym - Puzzle Room 1',
        'parent': 350,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Glassfall Bleed', 'bgs_volume': 25, 'rain': False},
        'tone': [-12, -10, 20, 12],
        'gates': [
            {'name': 'Mirror Hall Gate 351', 'from': [[14, 23]], 'sealed': [[14, 4]]},
        ],
        'metadata': {'Name': 'Lucent Gym - Mirror Hall', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/351.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '351_lucent_gym_mirror_hall.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_gym.py (Batch 3L): Lucent Gym - Puzzle Room 1 (Mirror Hall).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/351_lucent_gym_mirror_hall.yaml and data/raw/351.npy')
    return Lr


# =================================================================================================
# 3. MAP 352 — LUCENT GYM - PUZZLE ROOM 2 ("Swap Atrium" — COMBINE, 29x25, TS 59, :MINDSCAPE)
# =================================================================================================
def build_352():
    W, H = 29, 25
    m = GlassPalace(W, H, seed=352, wall_pal='Z', floor_pal='Z', wall_rows=2, tid=TID_MANOR)
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.box(13, 22, 15, 24, FLOOR, '.')
    # Framed 1-tile East Side-Door Recess off dry SE foyer -> 353 The Quiet Room (27, 20)!
    m.box(26, 19, 27, 20, FLOOR, '.')
    # Dark mirror-water chasm separating Left & Right Panes ('W' = RJ Sea deep, zero mud!) -> ZERO bypass!
    m.box(11, 8, 17, 16, FLOOR, 'W')
    m.floor_zone(2, 4, 26, 7, 'plaza')
    m.floor_zone(2, 17, 26, 23, 'plaza')
    m.floor_zone(25, 19, 27, 20, 'plaza')
    m.floor_zone(12, 22, 16, 24, 'plaza')
    m.marble_inlay(4, 18, 23, 22)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_gym12_runtime_event())

    # South 3-wide exit carpet (13..15, 24) -> 351 Mirror Hall North Landing (14, 5, down)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Mirror Hall {sx}', 'at': [sx, 24],
                  'to': {'map': 351, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # North Portal (14, 4) -> 354 Warden Arena (10, 15, up)
    E.append({'type': 'warp', 'name': 'North to Warden Arena (354)', 'at': [14, 4],
              'to': {'map': 354, 'x': 10, 'y': 15, 'dir': 'up'}, 'se': 'Door enter'})

    # East Optional Mastery Side Door (27, 20) -> 353 The Quiet Room (14, 22, up)!
    E.append({'type': 'warp', 'name': 'East to The Quiet Room (353)', 'at': [27, 20],
              'to': {'map': 353, 'x': 14, 'y': 22, 'dir': 'up'}, 'se': 'Door enter'})

    # Locked Swap Atrium Gate (S361) directly above Goal P (8, 9) at (8, 8)!
    E.append(_mirror_gate_event(
        'Swap Atrium Gate', (8, 8), S_ATRIUM,
        "The Swap Atrium gate is sealed. Stand on the sapphire plate P inside this pocket while your reflection stands on amethyst plate Q!",
    ))

    # Pure-visual Mirror Plates, Swap Pads, and Thought Tiles (ALL appended BEFORE Reflection so Reflection draws on top!)
    E.append(_mirror_plate_event('MirrorPlate P', (8, 9), S_ATRIUM, role='P'))
    E.append(_mirror_plate_event('MirrorPlate Q', (24, 10), S_ATRIUM, role='Q'))
    E.append(_swap_pad_event(1, (4, 12)))   # Pane A (2, 4) -> map (4, 12)
    E.append(_swap_pad_event(2, (20, 12)))  # Pane B (2, 4) -> map (20, 12)
    for ox, oy, grid in ((2, 8, GRID_352_L), (18, 8, GRID_352_R)):
        for ly, row in enumerate(grid):
            for lx, ch in enumerate(row):
                if ch == 'T':
                    E.append(_thought_tile_event(ox + lx, oy + ly))
    E.append(_reflection_event((25, 15)))

    # Return Mirror Crystal on North Landing (18, 5) -> returns cleanly to South Foyer (14, 19)
    E.append(_return_mirror_event((18, 5), (14, 19), 'Touch the return crystal to step back to the Swap Atrium entrance?'))

    # Reset Crystals: South Foyer (5, 18), P-Pocket border (9, 8), AND Pane B border (19, 16) -> 100% ZERO SOFTLOCKS!
    E.append(_reset_crystal_event('Atrium Reset Crystal', (5, 18), 352))
    E.append(_reset_crystal_event('Pocket Reset Crystal', (9, 8), 352))
    E.append(_reset_crystal_event('Pane B Reset Crystal', (19, 16), 352))

    # Apprentice Ada at (21, 22) with exact 3-tier Swap Atrium hints!
    E.append(_ada_apprentice_event(
        (21, 22), 352, 'the Swap Atrium', (14, 5), S_ATRIUM,
        hints=[
            "Step on a shimmering Swap Pad to trade places with your reflection! Violet Thought Tiles block your body, but your reflection walks right over them.",
            "Swap into the right pane first, guide your reflection across the thought barrier into plate P's north pocket, then step on the right Swap Pad to trade back into P's pocket!",
            "Exact 20-step line from the start tile: U, U, U, R (swap!), D, L, D, L, L, L, U, U (swap into P's pocket!), U, L, L, L, U, L, L, R!",
        ],
    ))

    # Canonical PBS Trainers 4 & 5 (dry marble, open sightlines!)
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [10, 20], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_PSYCHIC_M', 'trainer': ['PSYCHIC_M', 'Leander'],
        'intro': "Leander: Thoughts wall off flesh, yet reflections step right through them. Can your team adapt just as swiftly?",
        'after': "Leander: The Athenaeum has a shelf for losses. I'm on it.",
    })
    E.append({
        'type': 'trainer', 'name': 'Trainer(2)', 'at': [11, 5], 'dir': 'right', 'sight': 2,
        'sprite': 'trainer_PSYCHIC_F', 'trainer': ['PSYCHIC_F', 'Orla'],
        'intro': "Orla: You traded places with your own reflection and emerged on the far side! One final match before Provost Ilsa!",
        'after': "Orla: Ilsa says a memory's only a battle you lost to time.",
    })

    # Solid Plaques (0 over_trigger!)
    E.append(make_sign('Swap Atrium Plaque', (7, 19),
                       "SWAP ATRIUM — 'Swap Pads trade you and your reflection. Violet Thought Tiles halt your body, yet open cleanly to your reflection.'"))
    E.append(make_sign('Quiet Room Door Plaque', (24, 19),
                       "EAST DOOR: THE QUIET ROOM (MASTERY) — Optional chamber of five Athenaeum readers and the truth Ilsa kept sheathed."))

    # Architecture
    put_stamp(m, 'pf_roadstone', 7, 18, top_rows=1, solid=True)     # Solid base (7, 19)
    put_stamp(m, 'pf_roadstone', 24, 18, top_rows=1, solid=True)    # Solid base (24, 19)
    for mx in (10, 12, 16, 18):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)
    for bx in (5, 7, 21, 23):
        put_stamp(m, 'mn_books', bx, 2, top_rows=1, solid=True)
    for px, py in ((4, 4), (24, 4), (4, 21), (24, 21)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for cx, cy in ((3, 18), (8, 4), (20, 4), (25, 22)):
        put_stamp(m, 'cv_xblue2' if cx < 14 else 'cv_xrose2', cx, cy, top_rows=1, solid=True)
    for sx in (9, 11, 17, 19):
        m.late.append((1, sx, 2, P1('mn_sconce')))

    m.paint()
    paint_rug(m, 13, 19, 15, 24, color='B', medallion=False)
    m.L[1, 3, 14] = T_PDOOR_OPEN
    m.L[1, 4, 14] = T_DOOR_MAT
    m.L[1, 20, 26] = P1('mn_rugB_w')
    m.L[1, 20, 27] = T_DOOR_MAT
    # Paint Swap Atrium panes at (2, 8) and (18, 8)!
    _paint_mirror_pane(m, GRID_352_L, 2, 8, entry_local=(1, 8), gate_local=(6, 0))
    _paint_mirror_pane(m, GRID_352_R, 18, 8)
    for my in range(8, 17):
        m.L[0, my, 14] = T_OBSID[0]
        m.L[1, my, 14] = T_LAMP_ON if my in (8, 16) else T_MIRROR_SEAM
        m.L[2, my, 14] = 0

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'Gym12MirrorRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 352')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 352 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(14, 23), (3, 15), (14, 5)], 'Map 352 Swap Atrium',
        exit_cells=[(x, 24) for x in range(W)],
        targets=[
            ('South Exit', (14, 24), False), ('Leander', (10, 20), True), ('Orla', (11, 5), True),
            ('Apprentice Ada', (21, 22), True), ('Quiet Room Door', (27, 20), False),
            ('Swap Pad 1', (4, 12), False), ('Return Crystal', (18, 5), True),
            ('North Portal', (14, 4), False),
        ],
    )

    np.save(os.path.join(RAW_DIR, '352.npy'), Lr.astype(np.int16))
    spec = {
        'id': 352,
        'name': 'Lucent Gym - Puzzle Room 2',
        'parent': 350,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Glassfall Bleed', 'bgs_volume': 30, 'rain': False},
        'tone': [-14, -10, 22, 12],
        'gates': [
            {'name': 'Swap Atrium Gate 352 (North + P Pocket)', 'from': [[14, 23]], 'sealed': [[8, 9], [14, 4]]},
        ],
        'metadata': {'Name': 'Lucent Gym - Swap Atrium', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'walk_from': [[20, 12]],
        'reach_ignore': ['^ThoughtTile'],
        'raw': 'data/raw/352.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '352_lucent_gym_swap_atrium.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_gym.py (Batch 3L): Lucent Gym - Puzzle Room 2 (Swap Atrium).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/352_lucent_gym_swap_atrium.yaml and data/raw/352.npy')
    return Lr


# =================================================================================================
# 4. MAP 353 — LUCENT GYM - PUZZLE ROOM 3 ("The Quiet Room" — MASTERY, optional off 352!, 29x25)
# =================================================================================================
def _quiet_door_event(door_num, x, y):
    """Sealed Quiet Room Door 1..5. Doors 1/2/3/5 sigh & reset to entrance (14,22); Door 4 opens Truth Coffer!"""
    if door_num == 4:
        open_ruby = (
            f'if $game_switches[{S_QUIET_DONE}]\n'
            '  pbMessage(_INTL("The fourth door stands gently ajar. Inside rests Ilsa\'s unsent audit letter to the High Council, folded eleven times and sealed without wax."))\n'
            'else\n'
            '  if pbConfirmMessage(_INTL("Door 4 — silent glass veined with silver. Open this door?"))\n'
            f'    $game_switches[{S_QUIET_DONE}] = true\n'
            '    $game_self_switches[[353, @event_id, "A"]] = true\n'
            '    $game_map.need_refresh = true\n'
            '    $game_map.refresh\n'
            '    pbSEPlay("Ring Glass Harmonic", 95, 100) rescue pbSEPlay("Anim/HealBell", 95, 100)\n'
            '    pbMessage(_INTL("All five readers bow their heads in quiet unison. The latch turns without a sound."))\n'
            '    pbMessage(_INTL("Inside the niche rests a narrow coffer and a single unsent letter addressed in Ilsa Marr\'s neat hand: \'To the High Council.\'"))\n'
            '    pbMessage(_INTL("\'I heard it behind the archive vaults in the winter after the Fault. The Directorate\'s brass conduits humming beneath the glass floor. Light that never came from the Plates.\'"))\n'
            '    pbMessage(_INTL("\'I folded this page eleven times and never broke the wax. Truth is a weapon, and I kept it sheathed until the right challenger walked through the door. — I.\'"))\n'
            '    pbReceiveItem(:MAGICALSEED, 2)\n'
            '    pbReceiveItem(:TWISTEDSPOON)\n'
            '    pbMessage(_INTL("You gently return the letter to the quiet shelf. Somewhere above, the Mindscape stills for a single heartbeat."))\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event',
            'name': 'Quiet Door 4',
            'at': [x, y],
            'pages': [
                {
                    'graphic': {'tile': T_PDOOR_SHUT},
                    'trigger': 'action',
                    'through': False,
                    'dir_fix': True,
                    'commands': [{'script': open_ruby}],
                },
                {
                    'cond': {'self': 'A'},
                    'graphic': {'tile': T_LAMP_ON},
                    'trigger': 'action',
                    'through': False,
                    'dir_fix': True,
                    'commands': [{'script': open_ruby}],
                },
            ],
        }
    else:
        wrong_ruby = (
            f'if pbConfirmMessage(_INTL("Door {door_num} — sealed tall glass. Open this door?"))\n'
            '  pbSEPlay("Player bump", 75, 90) rescue nil\n'
            '  pbMessage(_INTL("A reader sighs. \'That\'s what you wanted to be true.\'"))\n'
            '  pbFadeOutIn do\n'
            '    $game_player.moveto(14, 22)\n'
            '    $game_player.direction = 8\n'
            '    $game_player.straighten\n'
            '    $game_map.refresh\n'
            '  end\n'
            'end'
        )
        return {
            'type': 'event',
            'name': f'Quiet Door {door_num}',
            'at': [x, y],
            'pages': [{
                'graphic': {'tile': T_PDOOR_SHUT},
                'trigger': 'action',
                'through': False,
                'dir_fix': True,
                'commands': [{'script': wrong_ruby}],
            }],
        }


def build_353():
    W, H = 29, 25
    m = GlassPalace(W, H, seed=353, wall_pal='Z', floor_pal='Z', wall_rows=2, tid=TID_MANOR)
    # Sculpted 17x13 Inner Quiet Sanctum centered cleanly inside 29x25 void frame (x=6..22, y=4..16)!
    # North wall y=4..5, quiet sanctum floor y=6..16!
    m.box(6, 4, 22, 16, FLOOR, '.')
    # Serene South Antechamber (x=10..18, y=16..22) + framed 3-wide exit vestibule (x=13..15, y=22..23)!
    m.box(10, 16, 18, 22, FLOOR, '.')
    m.box(13, 21, 15, 23, FLOOR, '.')
    # Sculpt subtle corner chamfers on Inner Sanctum (non-boxy quiet chapel!)
    m.mass_at([(6, 16), (22, 16)])
    m.floor_zone(6, 6, 22, 15, 'plaza')
    m.floor_zone(10, 16, 18, 22, 'obsidian')
    m.floor_zone(13, 21, 15, 23, 'obsidian')
    m.marble_inlay(7, 7, 21, 14)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events

    # South 3-wide exit (13..15, 23) -> 352 Swap Atrium SE Foyer (26, 20, left)
    for sx in (13, 14, 15):
        E.append({'type': 'warp', 'name': f'Back to Swap Atrium {sx}', 'at': [sx, 23],
                  'to': {'map': 352, 'x': 26, 'y': 20, 'dir': 'left'}, 'se': 'Door exit'})

    # 5 Sealed Doors evenly spaced across North Sanctum Wall (y=5, x=8, 11, 14, 17, 20)!
    door_xs = [8, 11, 14, 17, 20]
    for idx, dx in enumerate(door_xs, 1):
        E.append(_quiet_door_event(idx, dx, 5))

    # 5 Athenaeum Readers (A-E) standing before Doors 1..5 at y=10 with EXACT canonical statements!
    readers = [
        ('Reader A', (8, 10), 'NPC 14', "Reader A: \"It is behind door 2 or 4.\""),
        ('Reader B', (11, 10), 'NPC 15', "Reader B: \"C lies.\""),
        ('Reader C', (14, 10), 'NPC 18', "Reader C: \"It is behind door 5.\""),
        ('Reader D', (17, 10), 'NPC 19', "Reader D: \"A and C are both honest.\""),
        ('Reader E', (20, 10), 'NPC 25', "Reader E: \"It is not behind door 2.\""),
    ]
    for rname, rpos, rspr, stmt in readers:
        E.append(make_npc(rname, rpos, rspr, 'down', [stmt]))

    # Canonical PBS Trainer 6: [CHANNELER, Morgane] in Outer Antechamber (11, 19) facing right (sight 2 -> (12,19),(13,19) clear!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [11, 19],
        'dir': 'right',
        'sight': 2,
        'sprite': 'trainer_CHANNELER',
        'trainer': ['CHANNELER', 'Morgane'],
        'intro': "Morgane: Only those who can tell truth from comfort step into the Quiet Room. Show me your poise first.",
        'after': "Morgane: Someone you've forgotten says well done.",
    })

    # Solid Rule Plaques (0 over_trigger!): Outer Antechamber + Center Sanctum Pedestal!
    E.append(make_sign('Quiet Room Wall Rule', (17, 19),
                       "THE QUIET ROOM — 'Exactly two readers lie. Open the door that holds the truth Ilsa kept sheathed for eleven years.'"))
    E.append(make_sign('Sanctum Rule Pedestal', (14, 13),
                       "RULE OF THE FIVE READERS: 'Exactly two readers lie.'\nA: Door 2 or 4 · B: C lies · C: Door 5 · D: A & C honest · E: Not door 2."))

    # Quiet Athenaeum Sanctum Architecture: 100% bilaterally symmetric around x=14!
    put_stamp(m, 'pf_roadstone', 17, 18, top_rows=1, solid=True)    # Solid base (17, 19)
    put_stamp(m, 'pf_roadstone', 14, 12, top_rows=1, solid=True)    # Solid base (14, 13)
    for bx in (6, 9, 12, 16, 19, 22):
        put_stamp(m, 'mn_books', bx, 4, top_rows=1, solid=True)
    for cx, cy in ((7, 14), (21, 14), (11, 21), (17, 21)):
        put_stamp(m, 'mn_candelabra', cx, cy, top_rows=1, solid=True)
    for px, py in ((7, 7), (21, 7), (10, 16), (18, 16)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for sx in (7, 10, 13, 15, 18, 21):
        m.late.append((1, sx, 4, P1('mn_sconce')))
    put_stamp(m, 'mn_chandelier', 13, 8, top_rows=2, solid=False)

    m.paint()
    paint_rug(m, 13, 15, 15, 23, color='B', medallion=False)
    for dx in door_xs:
        m.L[1, 6, dx] = T_DOOR_MAT

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 353')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 353 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(14, 22)], 'Map 353 The Quiet Room',
        exit_cells=[(x, 23) for x in range(W)],
        targets=[
            ('South Exit', (14, 23), False), ('Morgane', (11, 19), True),
            ('Outer Rule', (17, 19), True), ('Inner Rule', (14, 13), True),
            ('Door 1', (8, 5), True), ('Door 2', (11, 5), True), ('Door 3', (14, 5), True),
            ('Door 4', (17, 5), True), ('Door 5', (20, 5), True),
            ('Reader A', (8, 10), True), ('Reader B', (11, 10), True), ('Reader C', (14, 10), True),
            ('Reader D', (17, 10), True), ('Reader E', (20, 10), True),
        ],
    )

    np.save(os.path.join(RAW_DIR, '353.npy'), Lr.astype(np.int16))
    spec = {
        'id': 353,
        'name': 'Lucent Gym - Puzzle Room 3',
        'parent': 350,
        'bgm': 'Mood - Mystery',
        'field': FIELD,
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': '', 'rain': False},
        'tone': [-18, -14, 16, 18],
        'metadata': {'Name': 'Lucent Gym - The Quiet Room', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/353.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '353_lucent_gym_quiet_room.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_gym.py (Batch 3L): Lucent Gym - Puzzle Room 3 (The Quiet Room Mastery).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/353_lucent_gym_quiet_room.yaml and data/raw/353.npy')
    return Lr


# =================================================================================================
# 5. MAP 354 — LUCENT GYM - WARDEN ARENA (Ilsa Marr, Candour Badge + TM29 Psychic + V134=5, 21x17)
# =================================================================================================
def build_354():
    W, H = 21, 17
    m = GlassPalace(W, H, seed=354, wall_pal='Z', floor_pal='Z', wall_rows=2, tid=TID_MANOR)
    # Round/Octagonal Hall of Mirrors Warden Chamber (zero corners!) over deep mirror-water ring ('W' = zero mud!)
    m.box(2, 2, 18, 15, FLOOR, 'W')
    # Sculpt outer octagonal void chamfers
    m.mass_at([
        (2, 2), (3, 2), (2, 3), (18, 2), (17, 2), (18, 3),
        (2, 14), (2, 15), (3, 15), (18, 14), (18, 15), (17, 15),
    ])
    # Elevated Northern Mirrored Dais (TER: x=6..14, y=2..6 -> floor y=4..6, marble stair y=6..7!)
    m.box(6, 2, 14, 6, TER, '.')
    m.mass_at([(6, 2), (6, 3), (14, 2), (14, 3)])
    # Crisp Symmetric Central Mirrored Battle Court (x=5..15, y=8..13 — ZERO jagged x=4 strip or stray (16,9)!)
    m.box(5, 8, 15, 13, FLOOR, '.')
    # East Shortcut Mirror Pier (x=15..17, y=10..13)
    m.box(15, 10, 17, 13, FLOOR, '.')
    # South Approach & 3-wide Exit Vestibule (x=9..11, y=13..16)
    m.box(9, 13, 11, 16, FLOOR, '.')
    # Grand 3-wide white marble steps climbing Battle Court -> Ilsa's Dais (x=9..11, y=6..7)
    m.stairs(9, 6, w=3, n=2, c='.')

    # Cohesive ivory marble floor throughout battle court, dais, shortcut pier & vestibule, framed by fixed cyan inlay!
    m.floor_zone(6, 4, 14, 6, 'plaza')
    m.floor_zone(5, 8, 15, 13, 'plaza')
    m.floor_zone(15, 10, 17, 13, 'plaza')
    m.floor_zone(9, 13, 11, 16, 'plaza')
    m.marble_inlay(6, 8, 14, 13)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events

    # South 3-wide Exit Carpet (9..11, 16) -> 352 Swap Atrium North Landing (14, 5, down)
    for sx in (9, 10, 11):
        E.append({'type': 'warp', 'name': f'Back to Swap Atrium {sx}', 'at': [sx, 16],
                  'to': {'map': 352, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit'})

    # Animated Glowing Mindscape Return Shortcut Pad at (16, 12) -> 350 Reading Room Entrance (10, 15, down)!
    shortcut_ruby = (
        'pbSEPlay("Ring Glass Harmonic", 85, 115) rescue pbSEPlay("Door slide", 85, 110)\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 350\n'
        '  $game_temp.player_new_x = 10\n'
        '  $game_temp.player_new_y = 15\n'
        '  $game_temp.player_new_direction = 2\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Return Mirror Pad to Entrance (350)',
        'at': [16, 12],
        'pages': [{
            'graphic': {'sprite': 'pf_swap_pad', 'dir': 'left'},
            'trigger': 'touch',
            'through': True,
            'dir_fix': True,
            'step_anime': True,
            'commands': [{'script': shortcut_ruby}],
        }],
    })
    E.append(make_sign('Return Mirror Pad Sign', (15, 11),
                       "ENTRANCE MIRROR SHORTCUT — Step onto the golden-cyan mirror pad to return directly to Lucent Gym Entrance (350)."))

    # WARDEN ILSA MARR (story/32_SCRIPT_CH13.md L130-149 — Single Battle on :MINDSCAPE, Candour Badge + TM29 + V134=5!)
    ilsa_battle_ruby = (
        'pbMessage(_INTL("Ilsa: The arena reshapes itself to what you remember."))\n'
        'pbMessage(_INTL("Ilsa: I don\'t choose what it shows. You do."))\n'
        'pbMessage(_INTL("Ilsa: The truth is a weapon. I\'ve kept it sheathed for ten years."))\n'
        'pbMessage(_INTL("Ilsa: Don\'t mistake that for mercy. Shall we?"))\n'
        'if Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false)\n'
        '  pbMessage(_INTL("Ilsa: ...Quiet, for once."))\n'
        '  pbMessage(_INTL("Ilsa: Your thoughts were very loud. I liked them."))\n'
        '  pbMessage(_INTL("Ilsa: The CANDOUR BADGE. It means you can\'t lie to Lucent."))\n'
        '  pbMessage(_INTL("Ilsa: Nobody can; the badge just admits it."))\n'
        '  Prismfall.award_badge(pfm_gym(:LEADER_ILSA))\n'
        '  pbSEPlay("Ring Glass Harmonic", 95, 100) rescue pbSEPlay("Anim/HealBell", 95, 100)\n'
        '  pbMessage(_INTL("Twelve clear notes chime through the mirrored hall. Your badge case hums with a bright, unguarded chord."))\n'
        '  pbReceiveItem(:TM29)\n'
        '  pbMessage(_INTL("Ilsa: TM29 — Psychic. Direct, clear, and impossible to mishear. With the Candour Badge, Pokémon up to level 59 will heed you."))\n'
        f'  if $game_switches[{S_QUIET_DONE}]\n'
        '    pbMessage(_INTL("Ilsa: ...Wait. Your thoughts just showed me the Quiet Room. Door four. You read the letter I never sent my father."))\n'
        '    pbMessage(_INTL("Ilsa: ...Keep it quiet until tomorrow\'s court, please."))\n'
        '  end\n'
        '  pbMessage(_INTL("Ilsa: Now. The seal."))\n'
        '  pbMessage(_INTL("Ilsa: Come to the Great Reading Hall when you\'re ready. I won\'t enjoy it."))\n'
        f'  $game_variables[{V_CH13_STEP}] = 5 if $game_variables[{V_CH13_STEP}].to_i < 5\n'
        '  $game_self_switches[[354, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    ilsa_after_ruby = (
        f'if $game_switches[{S_QUIET_DONE}]\n'
        '  pbMessage(_INTL("Ilsa: The Candour Badge is yours — and so is what you found behind door four. Meet me in the Great Reading Hall when you are ready for the seal."))\n'
        'else\n'
        '  pbMessage(_INTL("Ilsa: The Candour Badge is yours. Step onto the east mirror pad to return to the Reading Room, then meet me in the Great Reading Hall when you are ready."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Ilsa Marr',
        'at': [10, 5],
        'pages': [
            {'graphic': {'sprite': 'ILSA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': ilsa_battle_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'ILSA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': ilsa_after_ruby}]},
        ],
    })

    # Circular/Octagonal Hall of Mirrors Architecture: tall mirrors, fluted marble pillars, silver sconces, crystals, chandelier
    for mx in (8, 10, 12):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)
    for sx in (7, 9, 11, 13):
        m.late.append((1, sx, 2, P1('mn_sconce')))
    for px, py in ((6, 4), (14, 4), (5, 8), (15, 8), (5, 11), (14, 12)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for cx, cy in ((7, 4), (13, 4), (6, 12), (17, 10)):
        put_stamp(m, 'cv_xblue2' if cx < 10 else 'cv_xrose2', cx, cy, top_rows=1, solid=True)
    put_stamp(m, 'pf_roadstone', 15, 10, top_rows=1, solid=True)    # Solid base (15, 11) for Shortcut Sign!
    put_stamp(m, 'mn_chandelier', 9, 9, top_rows=2, solid=False)

    m.paint()
    paint_rug(m, 9, 13, 11, 16, color='B', medallion=False)
    paint_rug(m, 9, 4, 11, 6, color='B', medallion=False)

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 354')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 354 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(10, 15)], 'Map 354 Warden Arena',
        exit_cells=[(x, 16) for x in range(W)],
        targets=[
            ('Warden Ilsa', (10, 5), True), ('Return Mirror Pad', (16, 12), False),
            ('Shortcut Sign', (15, 11), True), ('South Return', (10, 16), False),
        ],
    )

    np.save(os.path.join(RAW_DIR, '354.npy'), Lr.astype(np.int16))
    spec = {
        'id': 354,
        'name': 'Lucent Gym - Warden Arena',
        'parent': 350,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Glassfall Bleed', 'bgs_volume': 30, 'rain': False},
        'tone': [-14, -12, 22, 12],
        'metadata': {'Name': 'Lucent Gym - Warden Arena', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/354.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '354_lucent_gym_warden_arena.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_gym.py (Batch 3L): Lucent Gym - Warden Arena (Ilsa Marr).\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/354_lucent_gym_warden_arena.yaml and data/raw/354.npy')
    return Lr


def main():
    verify_all_gym12_proofs()
    build_350()
    build_351()
    build_352()
    build_353()
    build_354()
    print('ALL 5 LUCENT GYM 12 MAPS (350, 351, 352, 353, 354) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
