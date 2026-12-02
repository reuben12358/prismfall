#!/usr/bin/env python3
"""mapgen/layouts/palace_of_glass.py — Act 3 Batch 3L: Palace of Glass Inner Complex (348, 349, 355).

Builds the 3 royal Antumbra Palace of Glass interior & crypt maps to First-Pass Gold Standard:
  - 348 Palace of Glass - Hall of Mirrors       (41x17, TS 59 PF Rejuv Manor, :INVERSE)
  - 349 Palace of Glass - Veiled Throne         (27x27, TS 59 PF Rejuv Manor, :INVERSE)
  - 355 Palace of Glass - Undercroft of Echoes  (33x31, TS 57 PF Rejuv Cave,  :INVERSE)

Locked Cross-Batch Warps (to Batch 3K — DO NOT CHANGE):
  - 348 (1, 8)  -> 347 (18, 10, down)   | Arrival on 348 from 347: (2, 8) facing right
  - 355 (16,29) -> 347 (28, 19, down)   | Arrival on 355 from 347: (16,28) facing up

Canonical sources: design/maps.json, story/32_SCRIPT_CH13.md, story/06_ACT_III.md, pbs/trainers.txt.

Run:
  /usr/bin/python3 -I mapgen/layouts/palace_of_glass.py
"""
import os
import re
import subprocess
import sys
import tempfile
from collections import deque

LAYOUT_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAYOUT_DIR)
for _p in (HERE, LAYOUT_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np
import yaml

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from cavekit import Cave, FLOOR, TER, MASS
from manor import Manor

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_MANOR = 59
TID_CAVE = 57
LUCENT_POS = [0, 28, 16]
FIELD_INVERSE = 'INVERSE'


# =================================================================================================
# Shared Antumbra Glass-Palace Builder & Strict Verification Helpers (also reused by lucent_gym.py)
# =================================================================================================
class GlassPalace(Manor):
    """Ivory-marble, obsidian-glass, and gold-inlaid Antumbra palace & gym builder on TS 59."""

    def __init__(self, W, H, seed, wall_pal='Y', floor_pal='Y', wall_rows=2, tid=TID_MANOR, pool='Cave Pool'):
        if wall_rows == 2:
            for base_k, new_k in (('cvF', 'cvF2'), ('cvB', 'cvB2')):
                K.KITS[new_k] = dict(K.KITS[base_k], rows=[K.KITS[base_k]['rows'][0], K.KITS[base_k]['rows'][2]])
            kit = {'default': 'cvF2', TER: 'cvF2'}
        else:
            kit = {'default': 'cvF', TER: 'cvF'}
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = kit
        self.STAIRS = tuple(P1('lm_stair_' + k) for k in 'lmr')
        self.rooms = [(0, 0, W - 1, H - 1, wall_pal, floor_pal)]
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []

    def floor_zone(self, x0, y0, x1, y1, style='plaza'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def marble_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def _apply_custom_floors(self):
        L = self.L
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        obsidian = [P1('Z_f%d' % i) for i in range(4)]
        slate = [P1('T_f%d' % i) for i in range(4)]
        checker = [P1('F_f%d' % i) for i in range(4)]
        teal = [P1('Y_f%d' % i) for i in range(4)]
        walnut = [P1('H_f%d' % i) for i in range(4)]
        for x0, y0, x1, y1, style in self.floor_overrides:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
                    elif style == 'obsidian':
                        L[0, y, x] = obsidian[(x * 3 + y * 5) % 4]
                    elif style == 'slate':
                        L[0, y, x] = slate[(x * 3 + y * 5) % 4]
                    elif style == 'checker':
                        L[0, y, x] = checker[(x + y) % 4]
                    elif style == 'teal':
                        L[0, y, x] = teal[(x + y) % 4]
                    elif style == 'walnut':
                        L[0, y, x] = walnut[(x + y) % 4]
        for x0, y0, x1, y1 in self.inlay_boxes:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    on_t, on_b = (y == y0), (y == y1)
                    on_l, on_r = (x == x0), (x == x1)
                    if not (on_t or on_b or on_l or on_r):
                        continue
                    if on_t and on_l:
                        k = 'se'
                    elif on_t and on_r:
                        k = 'sw'
                    elif on_b and on_l:
                        k = 'ne'
                    elif on_b and on_r:
                        k = 'nw'
                    elif on_t or on_b:
                        k = 'h'
                    else:
                        k = 'v'
                    L[0, y, x] = P1('lm_inlay_' + k)

    def paint(self):
        self.floor_ids = {P1('F_f%d' % v) for v in range(4)}
        Cave.paint(self)
        self.reskin()
        self._apply_custom_floors()

        carpets = {P1('mn_rug%s_%s' % (k, p)) for k in 'RBG' for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se', 'c2')}
        carpets |= {P1('lm_carpet_' + p) for p in ('nw', 'n', 'ne', 'w', 'c', 'e', 'sw', 's', 'se')}
        stair_set = set(self.STAIRS)
        for z, x, y, t in self.late:
            if not (0 <= x < self.W and 0 <= y < self.H):
                continue
            if int(self.L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            if z == 1 and int(self.L[1, y, x]) in carpets and t not in carpets and not int(self.L[2, y, x]):
                z = 2
            self.L[z, y, x] = t

        self.paint_stairs()
        ts = self.ts()
        VB = RC.VBASE
        for y in range(self.H):
            for x in range(self.W):
                t1, t2 = int(self.L[1, y, x]), int(self.L[2, y, x])
                if t1 and t1 < VB and t2 and t2 < VB and ts['passages'][t1] & 15 == 15 and ts['passages'][t2] & 15 == 0 and ts['priorities'][t2] == 0:
                    self.L[2, y, x] = 0
        return self.L


def put_stamp(m, name, x, y, top_rows=1, solid=True, target_list=None):
    Ls = STAMPS[name]['layers']
    h, w = len(Ls[0]), len(Ls[0][0])
    dest = m.late if target_list is None else target_list
    for dy in range(h):
        for dx in range(w):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for sz in (0, 1, 2):
                t = int(Ls[sz][dy][dx])
                if t:
                    tz = 2 if (dy < top_rows or sz == 2) else 1
                    dest.append((tz, xx, yy, t))
            if solid and dy >= top_rows:
                m.taken[yy, xx] = True


def paint_rug(m, x0, y0, x1, y1, color='B', medallion=False):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y):
                continue
            t = (y == y0)
            b = (y == y1)
            l = (x == x0)
            r = (x == x1)
            if t and l:
                k = 'nw'
            elif t and r:
                k = 'ne'
            elif b and l:
                k = 'sw'
            elif b and r:
                k = 'se'
            elif t:
                k = 'n'
            elif b:
                k = 's'
            elif l:
                k = 'w'
            elif r:
                k = 'e'
            else:
                k = 'c'
            m.L[1, y, x] = P1(f'mn_rug{color}_{k}')
    if medallion and (x1 - x0) >= 2 and (y1 - y0) >= 2:
        m.L[1, (y0 + y1) // 2, (x0 + x1) // 2] = P1(f'mn_rug{color}_c2')


def make_npc(name, at, sprite, facing, lines, move='fixed'):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': facing},
            'trigger': 'action',
            'move': move,
            'commands': [{'text': line} for line in lines],
        }],
    }


def make_sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'text': text}


def guarded_cross_batch_exit(name, at, map_id, tx, ty, direction, blocked_text, se='Door exit'):
    """Cross-batch transfer to Batch 3K (340/347): seamlessly transfers when target rxdata exists,
    steps cleanly backward with immersive lore text if playtested standalone before Batch 3K merge!
    """
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    ruby = (
        f'pbSEPlay("{se}", 80, 100)\n'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'trigger': 'touch',
            'through': True,
            'commands': [{
                'if': 'pbRgssExists?("Data/Map%03d.rxdata")' % map_id,
                'then': [{'script': ruby}],
                'else': [
                    {'text': blocked_text},
                    {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
                ],
            }],
        }],
    }


def _iter_scripts(cmds):
    for cmd in cmds or []:
        if isinstance(cmd, dict):
            if 'script' in cmd:
                yield cmd['script']
            if 'then' in cmd:
                yield from _iter_scripts(cmd['then'])
            if 'else' in cmd:
                yield from _iter_scripts(cmd['else'])


def check_ruby_syntax(events, label):
    """Validate every embedded Ruby script with `/usr/bin/ruby -c` AND assert ZERO bare `return` keywords."""
    scripts = []
    for ev in events:
        for p_idx, pg in enumerate(ev.get('pages') or []):
            if pg.get('trigger', 'action') == 'action' and pg.get('through') is True:
                raise AssertionError(f'{label}: event {ev["name"]} p{p_idx} has trigger=action + through=True!')
            for src in _iter_scripts(pg.get('commands')):
                stripped = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '""', src)
                if re.search(r'\breturn\b', stripped):
                    raise AssertionError(f'{label}: bare `return` found in script of {ev["name"]} p{p_idx}!')
                scripts.append((f'{ev["name"]}_p{p_idx}', src))
    for sname, src in scripts:
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False, encoding='utf-8') as tf:
            tf.write(src + '\n')
            tf_path = tf.name
        try:
            res = subprocess.run(['/usr/bin/ruby', '-c', tf_path], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} Ruby syntax error in {sname}:\n{res.stderr}\n{src}'
        finally:
            os.unlink(tf_path)


def verify_interior_map(Lr, tid, events, start_pts, label, exit_cells=None, targets=None, braziers=()):
    import build as B
    ts = R.tilesets()[tid]
    H, W = Lr.shape[1:]
    check_ruby_syntax(events, label)

    if braziers:
        br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
        flame_tid = int(br_ref[2, 0, 0])
        for bx, by in braziers:
            assert int(Lr[2, by, bx]) == flame_tid, f'{label}: brazier flame damaged at ({bx},{by})!'

    # Check warp edge cells have zero unsealed pockets on exit borders
    if exit_cells:
        warps = set()
        for e in events:
            if e.get('type') in ('warp', 'exit'):
                warps.add(tuple(e['at']))
            elif e.get('type') == 'event':
                p0 = (e.get('pages') or [{}])[0]
                if p0.get('trigger') == 'touch' and p0.get('commands'):
                    warps.add(tuple(e['at']))
        for cx, cy in exit_cells:
            if B.cell_passable(Lr, ts, cx, cy):
                assert (cx, cy) in warps, f'{label}: unsealed exit pocket at ({cx},{cy})!'

    # Check signs (over_trigger?), trainers (passable + open sightlines), items, NPCs
    for e in events:
        t = e.get('type')
        x, y = e['at']
        if t == 'sign':
            assert not B.cell_passable(Lr, ts, x, y), f'{label}: over_trigger? Sign {e["name"]} at ({x},{y})!'
        elif t == 'trainer':
            assert B.cell_passable(Lr, ts, x, y), f'{label}: Trainer {e["name"]} on SOLID tile ({x},{y})!'
            dmap = {'down': (0, 1), 'up': (0, -1), 'left': (-1, 0), 'right': (1, 0)}
            dx, dy = dmap[e.get('dir', 'down')]
            for step in range(1, e.get('sight', 3) + 1):
                sx, sy = x + dx * step, y + dy * step
                assert B.cell_passable(Lr, ts, sx, sy), f'{label}: Trainer {e["name"]} sight blocked at ({sx},{sy})!'
        elif t == 'item' and not e.get('hidden'):
            assert B.cell_passable(Lr, ts, x, y), f'{label}: visible Item {e["name"]} on SOLID ({x},{y})!'
        elif t == 'item' and e.get('hidden'):
            assert int(Lr[2, y, x]) == 0, f'{label}: HiddenItem {e["name"]} obscured by L2={int(Lr[2, y, x])}!'
        elif t == 'event':
            for p_idx, pg in enumerate(e.get('pages') or []):
                g = pg.get('graphic') or {}
                if g.get('sprite') and not pg.get('through') and not pg.get('cond'):
                    assert B.cell_passable(Lr, ts, x, y), f'{label}: NPC {e["name"]} p{p_idx} on SOLID ({x},{y})!'

    for sp in start_pts:
        assert B.cell_passable(Lr, ts, sp[0], sp[1]), f'{label}: start/arrival {sp} is SOLID!'

    if targets:
        by_cell = {}
        for e in events:
            by_cell.setdefault(tuple(e['at']), []).append(e)

        def walk_ok(x, y):
            if not B.cell_passable(Lr, ts, x, y):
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
            if walk_ok(*sp):
                seen.add(sp)
                q.append(sp)
        while q:
            cx, cy = q.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and walk_ok(nx, ny):
                    seen.add((nx, ny))
                    q.append((nx, ny))
        for nm, (tx, ty), adj in targets:
            ok = (
                (tx, ty) in seen
                or any((tx + dx, ty + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
            ) if adj else ((tx, ty) in seen)
            assert ok, f'{label}: target {nm} at ({tx},{ty}) unreachable!'

    print(f'{label}: VERIFIED ({W}x{H}, events={len(events)}, 0 leaks, 0 over_trigger, 0 bad scripts)')


# =================================================================================================
# 1. MAP 348 — PALACE OF GLASS - HALL OF MIRRORS (41x17, TS 59, :INVERSE)
# =================================================================================================
def _hall_of_mirrors_runtime_event():
    """Lightweight save/reload-proof parallel bootstrap for 348's eerie lagging alcove reflections (ZERO bare return!)."""
    ruby = (
        'unless defined?(::PrismfallHallMirrors)\n'
        '  mod = Module.new do\n'
        '    const_set(:BAYS, [\n'
        '      ["Lagging Reflection 1", 7, 10],\n'
        '      ["Lagging Reflection 2", 14, 17],\n'
        '      ["Lagging Reflection 3", 23, 26],\n'
        '      ["Lagging Reflection 4", 30, 33]\n'
        '    ])\n'
        '    module_function\n'
        '    def on_step\n'
        '      if $game_map && $game_map.map_id == 348 && $game_player\n'
        '        px = $game_player.x\n'
        '        @trail ||= []\n'
        '        @trail.push(px)\n'
        '        @trail.shift while @trail.length > 4\n'
        '        lag_x = (@trail.length >= 3) ? @trail[-3] : @trail[0]\n'
        '        self::BAYS.each do |bname, x0, x1|\n'
        '          ev = PrismfallPuzzles.event(bname)\n'
        '          next if !ev\n'
        '          if px >= x0 - 2 && px <= x1 + 2\n'
        '            tx = [[lag_x, x0].max, x1].min\n'
        '            if ev.x != tx && !($game_player.x == tx && $game_player.y == ev.y)\n'
        '              ev.moveto(tx, ev.y)\n'
        '            end\n'
        '            ev.direction = ($game_player.direction == 8) ? 2 : (($game_player.direction == 2) ? 8 : $game_player.direction)\n'
        '          end\n'
        '        end\n'
        '      end\n'
        '    end\n'
        '    def reset_trail\n'
        '      @trail = []\n'
        '    end\n'
        '  end\n'
        '  ::Object.const_set(:PrismfallHallMirrors, mod)\n'
        '  EventHandlers.add(:on_step_taken, :prismfall_hall_mirrors_lag, proc { |ev|\n'
        '    if defined?($scene) && $scene.is_a?(Scene_Map) && ev == $game_player && $game_map && $game_map.map_id == 348\n'
        '      PrismfallHallMirrors.on_step\n'
        '    end\n'
        '  })\n'
        '  EventHandlers.add(:on_enter_map, :prismfall_hall_mirrors_enter, proc { |_old|\n'
        '    PrismfallHallMirrors.reset_trail if $game_map && $game_map.map_id == 348\n'
        '  })\n'
        'end'
    )
    return {
        'type': 'event',
        'name': 'HallOfMirrorsRuntime',
        'at': [0, 0],
        'pages': [{
            'trigger': 'parallel',
            'through': True,
            'commands': [{'script': ruby}, {'wait': 60}],
        }],
    }


def build_348():
    W, H = 41, 17
    m = GlassPalace(W, H, seed=348, wall_pal='Y', floor_pal='Y', wall_rows=2, tid=TID_MANOR)
    # Main east-west symmetrical mirror gallery (x=3..37, y=2..14 -> north wall y=2..3, floor y=4..14)
    m.box(3, 2, 37, 14, FLOOR, '.')
    # Carved symmetrical West Archway (x=1..3, y=6..9 -> wall y=6, passable doorway y=7..9!) & East Archway (x=37..39, y=6..9)
    m.box(1, 6, 3, 9, FLOOR, '.')
    m.box(37, 6, 39, 9, FLOOR, '.')
    # Sculpt subtle outer corner chamfers into void (non-boxy royal silhouette)
    m.mass_at([(3, 2), (3, 3), (3, 14), (37, 2), (37, 3), (37, 14)])
    # Recessed decorative mirror-water pools in deep south corners ('W' = RJ Sea deep, zero mud!)
    m.box(4, 13, 5, 14, FLOOR, 'W')
    m.box(35, 13, 36, 14, FLOOR, 'W')
    m.floor_zone(1, 6, 39, 10, 'plaza')
    m.floor_zone(6, 4, 34, 5, 'obsidian')
    m.floor_zone(6, 11, 34, 14, 'teal')
    m.marble_inlay(4, 6, 36, 10)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    E.append(_hall_of_mirrors_runtime_event())

    # LOCKED West Exit (1, 7..9) centered at (1, 8) -> 347 Gate of Veils (18, 10, down)
    for wy in (7, 8, 9):
        E.append(guarded_cross_batch_exit(
            f'West to Gate of Veils {wy}', (1, wy), 347, 18, 10, 'down',
            "Synod Attendant: The mist beyond the Gate of Veils is shifting — give the mirror-curtain a moment before stepping back outside.",
        ))

    # East Portal (39, 7..9) centered at (39, 8) -> 349 Veiled Throne (13, 25, up)
    for ey in (7, 8, 9):
        E.append({'type': 'warp', 'name': f'East to Veiled Throne {ey}', 'at': [39, ey],
                  'to': {'map': 349, 'x': 13, 'y': 25, 'dir': 'up'}, 'se': 'Door enter'})

    # 4 Eerie Lagging Reflection Shades in North Mirror Alcoves (y=4, x=9, 16, 25, 32)
    lag_lines = [
        [
            "Your reflection stands half a breath behind where you stopped.",
            "When you raise your hand, it waits a full heartbeat before answering.",
        ],
        [
            "Inside the tall silver glass, your double tilts its head the wrong way.",
            "At the far left corner of the silvering, six dark wings fold cleanly out of sight.",
        ],
        [
            "The reflection mouths a silent word — the same word the Mirror Mere carried across the water.",
            "You blink. It does not blink until you have already looked away.",
        ],
        [
            "Your reflection stares steadily east toward the Veiled Throne.",
            "Its eyes are clear, bright, and entirely calm — as though it already knows what the Archseer will say.",
        ],
    ]
    for idx, (rx, lines) in enumerate(zip((9, 16, 25, 32), lag_lines), 1):
        E.append(make_npc(f'Lagging Reflection {idx}', (rx, 4), 'pf_reflection_shade', 'down', lines))

    # Synod Attendants & Palace Lore NPCs (all on clean walkable floor, off y=8 spine and clear of nr_col shafts!)
    E.append(make_npc('Synod Attendant Maren', (8, 11), 'NPC 14', 'up', [
        "Attendant Maren: Welcome to the Hall of Mirrors — the breath between Antumbra's gate and the Veiled Throne.",
        "Attendant Maren: Do not be alarmed if your reflection walks two paces behind you in the north alcoves. Inside the Palace, light takes its time remembering who passed.",
    ]))
    E.append(make_npc('Synod Glass-Keeper', (20, 12), 'NPC 21', 'up', [
        "Glass-Keeper: Every mirror in this gallery was cast from Mirror Mere sand before the Glassfall.",
        "Glass-Keeper: Lately the silvering clouds whenever a strong mind walks past. Archseer Dask says the Glass hasn't been this thin since AF 290.",
    ]))
    E.append(make_npc('Synod Novice Orin', (33, 11), 'NPC 09', 'up', [
        "Novice Orin: Archseer Imre Dask and the Veiled Synod hold court straight through the east arch.",
        "Novice Orin: ...Tell me honestly — did you see wings at the edge of the second alcove? Nobody else admits to seeing them.",
    ]))

    # Solid Hall of Mirrors Plaque (pf_roadstone base at (4, 6), 0 over_trigger!)
    E.append(make_sign('Hall of Mirrors Plaque', (4, 6),
                       "PALACE OF GLASS — HALL OF MIRRORS\n← Gate of Veils · → The Veiled Throne of Archseer Imre Dask"))

    # Hidden STARPIECE tucked in the south-east mirror bay (34, 13) (L2 == 0!)
    E.append({'type': 'item', 'name': 'HiddenItem (Star Piece)', 'at': [34, 13], 'item': 'STARPIECE', 'hidden': True})

    # Symmetrical Grand Gallery Architecture: fluted pillars, tall mirrors, candelabra, crystals, chandeliers
    for px in (6, 12, 19, 21, 28, 34):
        put_stamp(m, 'nr_col', px, 4, top_rows=1, solid=True)      # North colonnade (base y=5)
        put_stamp(m, 'nr_col', px, 11, top_rows=1, solid=True)     # South colonnade (base y=12)
    for mx in (8, 10, 15, 17, 24, 26, 31, 33):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)   # Tall framed north-wall mirrors (y=2..3)
    for cx in (11, 22, 29):
        put_stamp(m, 'mn_candelabra', cx, 12, top_rows=1, solid=True)
    for bx in (5, 13, 27, 35):
        put_stamp(m, 'cv_xblue2' if bx in (5, 35) else 'cv_xrose2', bx, 3, top_rows=1, solid=True)
    for sx in (7, 14, 20, 27, 34):
        m.late.append((1, sx, 2, P1('mn_sconce')))
    put_stamp(m, 'pf_roadstone', 4, 5, top_rows=1, solid=True)     # Solid plaque base (4, 6)
    for chx in (8, 19, 30):
        put_stamp(m, 'mn_chandelier', chx, 7, top_rows=2, solid=False)

    m.paint()
    paint_rug(m, 1, 7, 39, 9, color='B', medallion=True)
    # Keep arrival tiles & west/east mats crisp
    m.L[1, 8, 1] = P1('mn_rugB_c2')
    m.L[1, 8, 39] = P1('mn_rugB_c2')

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E if e['name'] != 'HallOfMirrorsRuntime']
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 348')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 348 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(2, 8), (38, 8)], 'Map 348 Hall of Mirrors',
        exit_cells=[(1, y) for y in range(H)] + [(39, y) for y in range(H)],
        targets=[
            ('West Exit', (1, 8), False), ('East Portal', (39, 8), False),
            ('Reflection 1', (9, 4), True), ('Reflection 2', (16, 4), True),
            ('Reflection 3', (25, 4), True), ('Reflection 4', (32, 4), True),
            ('Maren', (8, 11), True), ('Glass-Keeper', (20, 12), True),
            ('Orin', (33, 11), True), ('Plaque', (4, 6), True), ('Star Piece', (34, 13), False),
        ],
    )

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '348.npy'), Lr.astype(np.int16))
    spec = {
        'id': 348,
        'name': 'Palace of Glass - Hall of Mirrors',
        'parent': 347,
        'bgm': 'Dungeon - Manor',
        'field': FIELD_INVERSE,
        'map_audio': {'bgm': 'Dungeon - Manor', 'bgs': 'Glassfall Bleed', 'bgs_volume': 25, 'rain': False},
        'tone': [-8, -6, 14, 12],
        'metadata': {'Name': 'Palace of Glass - Hall of Mirrors', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/348.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '348_palace_hall_of_mirrors.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/palace_of_glass.py (Batch 3L): Palace of Glass - Hall of Mirrors.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/348_palace_hall_of_mirrors.yaml and data/raw/348.npy')
    return Lr


# =================================================================================================
# 2. MAP 349 — PALACE OF GLASS - VEILED THRONE (27x27, TS 59, :INVERSE)
# =================================================================================================
def build_349():
    W, H = 27, 27
    m = GlassPalace(W, H, seed=349, wall_pal='Y', floor_pal='Y', wall_rows=2, tid=TID_MANOR)
    # Grand octagonal Antumbra Royal Court (x=3..23, y=2..24) + South Grand Arch (x=12..14, y=24..26)
    m.box(3, 2, 23, 24, FLOOR, '.')
    m.box(12, 23, 14, 26, FLOOR, '.')
    # Bold octagonal corner chamfers into void (true circular/octagonal Antumbra court silhouette!)
    chamfers = []
    for dy in range(5):
        for dx in range(5 - dy):
            chamfers.append((3 + dx, 2 + dy))
            chamfers.append((23 - dx, 2 + dy))
    for dy in range(4):
        for dx in range(4 - dy):
            chamfers.append((3 + dx, 24 - dy))
            chamfers.append((23 - dx, 24 - dy))
    m.mass_at(chamfers)

    # Elevated Northern Mirrored Throne Dais (TER: x=8..18, y=2..9 -> floor y=4..9, grand stair y=9..10!)
    m.box(8, 2, 18, 9, TER, '.')
    m.mass_at([(8, 2), (8, 3), (18, 2), (18, 3)])
    # Grand 5-wide white marble staircase climbing Court -> Archseer's Dais (x=11..15, y=9..10)
    m.stairs(11, 9, w=5, n=2, c='.')

    # Recessed decorative mirror-water reflection basins framing outer walls ('W' = RJ Sea deep, zero mud!)
    m.box(4, 8, 5, 10, FLOOR, 'W')
    m.box(21, 8, 22, 10, FLOOR, 'W')
    m.box(6, 21, 7, 22, FLOOR, 'W')
    m.box(19, 21, 20, 22, FLOOR, 'W')

    # Multi-zone royal marble craft: ivory plaza court + obsidian dais trim + cyan geometric inlay
    m.floor_zone(8, 4, 18, 9, 'plaza')
    m.floor_zone(7, 11, 19, 22, 'plaza')
    m.floor_zone(12, 23, 14, 26, 'plaza')
    m.marble_inlay(8, 12, 18, 20)
    m.marble_inlay(10, 14, 16, 18)
    m.marble_inlay(9, 4, 17, 8)
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events

    # South Grand Arch (12..14, 26) centered at (13, 26) -> 348 Hall of Mirrors (38, 8, left)
    for sx in (12, 13, 14):
        E.append({'type': 'warp', 'name': f'South to Hall of Mirrors {sx}', 'at': [sx, 26],
                  'to': {'map': 348, 'x': 38, 'y': 8, 'dir': 'left'}, 'se': 'Door exit'})

    # ARCHSEER IMRE DASK on the Veiled Throne Dais at (13, 6) facing down!
    dask_ruby = (
        'pbMessage(_INTL("Archseer Dask: Welcome, behind. Behind, welcome."))\n'
        'pbMessage(_INTL("Archseer Dask: You stand within the Veiled Throne — the glass court where Antumbra weighs its truths and names who carries our colours to Crownhaven\'s Festival."))\n'
        'won_ilsa = ($game_variables[134].to_i >= 5) || (defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_ILSA))\n'
        'if won_ilsa\n'
        '  pbMessage(_INTL("Archseer Dask: The Candour Badge rings bright against your collar. Ilsa Marr does not surrender quiet lightly — you answered her loud and true."))\n'
        '  pbMessage(_INTL("Archseer Dask: When the tribunal settles and the court\'s mirror clears, the Veiled Synod will remember whose reflection stood steady."))\n'
        'else\n'
        '  pbMessage(_INTL("Archseer Dask: Provost Ilsa Marr awaits you at Lucent\'s Athenaeum. Walk her glass halls without flinching from your own shadow."))\n'
        'end\n'
        'pbMessage(_INTL("Archseer Dask: The Glass was thick when I was a boy. Since AF 290 it hums like a bell nobody admits to striking."))\n'
        'pbMessage(_INTL("Archseer Dask: Keep your reflection in front of you, child. Once you\'re behind, you\'re behind."))\n'
    )
    E.append({
        'type': 'event',
        'name': 'Archseer Imre Dask',
        'at': [13, 6],
        'pages': [{
            'graphic': {'sprite': 'DASK', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': dask_ruby}],
        }],
    })

    # Formal Ring of 6 Veiled Synod Elders flanking the central octagonal marble court!
    synod_ring = [
        ('Synod Elder Vael', (7, 13), 'NPC 18', 'right', [
            "Synod Elder Vael: Six seats ring the Veiled Throne — three facing east, three facing west, so no motion passes without seeing its own opposite.",
            "Synod Elder Vael: Before the Festival, this court names Antumbra's delegation. This year the glass trembles whenever Crownhaven is mentioned.",
        ]),
        ('Synod Elder Soren', (6, 16), 'NPC 25', 'right', [
            "Synod Elder Soren: The Speculum hangs upside-down above Lucent because the Mind Plate remembers symmetry better than stone does.",
            "Synod Elder Soren: Walk gently in this city. Every street has a twin watching from the clouds.",
        ]),
        ('Synod Elder Mirea', (7, 19), 'NPC 15', 'right', [
            "Synod Elder Mirea: Provost Ilsa hosts the Accord's tribunal in the Athenaeum, yet she sits here with us in silence whenever the moons align.",
            "Synod Elder Mirea: She hears what delegates think before they speak. That is why she wears the padded muffs.",
        ]),
        ('Synod Elder Talia', (19, 13), 'NPC 19', 'left', [
            "Synod Elder Talia: Beneath the Gate of Veils lies the Undercroft of Echoes, where Antumbra keeps the reflections of scholars who never returned.",
            "Synod Elder Talia: Only the bold — or the grieving — descend those stairs.",
        ]),
        ('Synod Elder Cassian', (20, 16), 'NPC 27', 'left', [
            "Synod Elder Cassian: In Antumbra, types turn inside out on the Inverse field. Strengths become frailties; old habits shatter on contact.",
            "Synod Elder Cassian: The Synod prizes champions who can think backwards without losing their footing.",
        ]),
        ('Synod Elder Halda', (19, 19), 'NPC 16', 'left', [
            "Synod Elder Halda: Archseer Dask speaks in mirrored phrases so we never forget that every sentence has a shadow behind it.",
            "Synod Elder Halda: Listen twice when he gives a rule. He always says it twice.",
        ]),
    ]
    for nm, pos, spr, dr, lines in synod_ring:
        E.append(make_npc(nm, pos, spr, dr, lines))

    # Court Herald on south approach (16, 22)
    E.append(make_npc('Court Herald', (16, 22), 'NPC 14', 'left', [
        "Court Herald: You enter the Veiled Throne of Antumbra. Speak plainly before Archseer Imre Dask and the six Elders of the Synod.",
    ]))

    # Solid Synod Charter Plaque on pf_roadstone at (10, 22) (0 over_trigger!)
    E.append(make_sign('Synod Charter Plaque', (10, 22),
                       "THE VEILED THRONE — ROYAL COURT OF ANTUMBRA\n'Six seats in mirror balance; one Archseer behind the Glass.'"))

    # Architecture: Veiled Throne chair, 6 formal ring chairs, mirrors, pillars, candelabra, banners, chandeliers
    m.late.append((1, 13, 5, P1('mn_chairR_down')))          # The Veiled Throne directly behind Archseer Dask!
    # 6 Formal Ring Synod Seats directly behind each of the 6 Elders!
    for cx, cy in ((6, 13), (5, 16), (6, 19)):
        m.late.append((1, cx, cy, P1('mn_chairR_right')))
    for cx, cy in ((20, 13), (21, 16), (20, 19)):
        m.late.append((1, cx, cy, P1('mn_chairR_left')))

    # Dais framing: 3 tall mirrors, white fluted columns, royal banners, golden candelabra & sapphire crystals
    for mx in (11, 13, 15):
        put_stamp(m, 'mn_mirror', mx, 2, top_rows=1, solid=True)
    for bx in (10, 16):
        put_stamp(m, 'lm_banner', bx, 2, top_rows=1, solid=True)
    for px, py in ((9, 4), (17, 4), (9, 7), (17, 7), (8, 11), (18, 11), (8, 20), (18, 20)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for cx, cy in ((10, 5), (16, 5), (10, 12), (16, 12), (10, 20), (16, 20)):
        put_stamp(m, 'mn_candelabra', cx, cy, top_rows=1, solid=True)
    for gx, gy in ((6, 7), (20, 7), (5, 11), (21, 11), (8, 22), (18, 22)):
        put_stamp(m, 'cv_xblue2' if gx < 13 else 'cv_xrose2', gx, gy, top_rows=1, solid=True)
    put_stamp(m, 'pf_roadstone', 10, 21, top_rows=1, solid=True)    # Solid plaque base (10, 22)
    put_stamp(m, 'mn_chandelier', 12, 15, top_rows=2, solid=False)

    m.paint()
    m.L[1, 3, 17] = 0   # Keep (9, 3) and (17, 3) on Archseer Dask's dais 100% symmetrical!
    paint_rug(m, 12, 11, 14, 26, color='B', medallion=True)
    paint_rug(m, 12, 6, 14, 8, color='B', medallion=False)
    m.L[1, 26, 13] = P1('mn_rugB_c2')

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 349')
    assert not PG.hits(Lr, R.tilesets()[TID_MANOR], ev_pts), 'Map 349 passguard hits!'
    verify_interior_map(
        Lr, TID_MANOR, E, [(13, 25)], 'Map 349 Veiled Throne',
        exit_cells=[(x, 26) for x in range(W)],
        targets=[
            ('South Arch', (13, 26), False), ('Archseer Dask', (13, 6), True),
            ('Elder Vael', (7, 13), True), ('Elder Soren', (6, 16), True), ('Elder Mirea', (7, 19), True),
            ('Elder Talia', (19, 13), True), ('Elder Cassian', (20, 16), True), ('Elder Halda', (19, 19), True),
            ('Herald', (16, 22), True), ('Charter Plaque', (10, 22), True),
        ],
    )

    np.save(os.path.join(RAW_DIR, '349.npy'), Lr.astype(np.int16))
    spec = {
        'id': 349,
        'name': 'Palace of Glass - Veiled Throne',
        'parent': 348,
        'bgm': 'Theme - Accord',
        'field': FIELD_INVERSE,
        'map_audio': {'bgm': 'Theme - Accord', 'bgs': 'Glassfall Bleed', 'bgs_volume': 20, 'rain': False},
        'tone': [-6, -4, 12, 10],
        'metadata': {'Name': 'Palace of Glass - Veiled Throne', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'indoor1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'raw': 'data/raw/349.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '349_palace_veiled_throne.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/palace_of_glass.py (Batch 3L): Palace of Glass - Veiled Throne.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/349_palace_veiled_throne.yaml and data/raw/349.npy')
    return Lr


# =================================================================================================
# 3. MAP 355 — PALACE OF GLASS - UNDERCROFT OF ECHOES (33x31, TS 57 PF Rejuv Cave, :INVERSE)
# =================================================================================================
def build_355():
    W, H = 33, 31
    for base_k, new_k in (('cvL', 'cvL2'), ('cvS', 'cvS2')):
        K.KITS[new_k] = dict(K.KITS[base_k], rows=[K.KITS[base_k]['rows'][0], K.KITS[base_k]['rows'][2]])
    m = Cave(W, H, 'L', seed=355, pool='Sea Cave', tid=TID_CAVE)
    m.kit = {'default': 'cvL2', TER: 'cvS2'}
    m.STAIRS = tuple(P1('st_stair_' + k) for k in 'lmr')
    m.late = []

    # 1. South Stair Vestibule (x=13..19, y=24..28) + framed 3-wide exit stair alcove (x=15..17, y=28..29; row 30 solid MASS!)
    m.box(13, 23, 19, 28, FLOOR, '.')
    m.box(15, 28, 17, 29, FLOOR, '.')
    # 2. Central Mirror-Water Catacomb Nave (x=10..22, y=11..23) filled with dark PF Sea Cave mirror pools!
    m.box(10, 11, 22, 23, FLOOR, 'w')
    # Dry slate central causeway (x=15..17, y=10..25) + cross-gallery stone bridges (y=17..18)!
    m.box(15, 10, 17, 25, FLOOR, '.')
    m.box(9, 17, 23, 18, FLOOR, '.')
    # Small dry side memorial islands flanking central bridge (y=13..15 & y=20..22)
    m.box(13, 12, 19, 14, FLOOR, '.')
    m.box(13, 21, 19, 23, FLOOR, '.')
    # 3. West Ossuary Alcove (x=4..9, y=12..21) — Trainer Ione + visible SPELLTAG!
    m.box(4, 12, 9, 21, FLOOR, '.')
    m.box(4, 19, 6, 21, FLOOR, 'w')   # Dark west reflection pool
    m.mass_at([(4, 12), (4, 13), (9, 12), (9, 21)])
    # 4. East Flooded Memorial Gallery (x=23..28, y=12..21) — Echoing Shade + Hidden DUSKSTONE!
    m.box(23, 12, 28, 21, FLOOR, '.')
    m.box(26, 19, 28, 21, FLOOR, 'w')  # Dark east reflection pool
    m.mass_at([(28, 12), (28, 13), (23, 12), (23, 21)])
    # 5. North Sanctum of the Unreturned (TER elevated dais: x=11..21, y=3..9 -> floor y=5..9, stairs y=9..10!)
    m.box(11, 3, 21, 9, TER, '.')
    m.mass_at([(11, 3), (11, 4), (21, 3), (21, 4)])
    m.stairs(15, 9, w=3, n=2, c='.')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events

    # LOCKED South Exit Stair (15..17, 29) centered at (16, 29) -> 347 Gate of Veils (28, 19, down)
    for sx in (15, 16, 17):
        E.append(guarded_cross_batch_exit(
            f'Stairs to Gate of Veils {sx}', (sx, 29), 347, 28, 19, 'down',
            "A cool veil of silver fog clings to the upper landing of the Gate of Veils — wait a heartbeat before climbing back out.",
        ))

    # Canonical PBS Trainer [CHANNELER, Ione] in West Ossuary (8, 18) facing right (sight 2 -> (9,18),(10,18) clear!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [8, 18],
        'dir': 'right',
        'sight': 2,
        'sprite': 'trainer_CHANNELER',
        'trainer': ['CHANNELER', 'Ione'],
        'intro': "Ione: Hush... the dead still watch their faces in the black water. Let's see how long your reflection holds its nerve!",
        'after': "Ione: The echoes remember every fight. This one will take a while to fade.",
    })

    # Echoing Reflection Shades of Fallen Antumbra Scholars (pf_reflection_shade.png)
    E.append(make_npc('Echo of the First Archseer', (16, 6), 'pf_reflection_shade', 'down', [
        "First Archseer's Echo: ...Walked in, walked not out. Out not walked, in walked...",
        "First Archseer's Echo: Beneath the Palace of Glass, every scholar who looked back across the Mere left their image in the stone.",
        "First Archseer's Echo: Beware the six-winged shadow sleeping in the silvering. When the Crown splits a second time, it will look through the glass from the other side.",
    ]))
    E.append(make_npc('Fallen Scholar Echo (West)', (5, 17), 'pf_reflection_shade', 'right', [
        "Scholar's Echo: ...I heard my sister's voice on the Threshold. Only turned my chin an inch...",
        "Scholar's Echo: ...Still here. Still waiting for the step I never finished...",
    ]))
    E.append(make_npc('Fallen Scholar Echo (East)', (25, 17), 'pf_reflection_shade', 'left', [
        "Scholar's Echo: ...AF 290... the lamps below the Palace flared white at noon, and every basin froze to solid glass for three seconds...",
        "Scholar's Echo: ...Something fell off the northern face of the Crownwall and never hit the ground...",
    ]))

    # Canonical Pickups: visible SPELLTAG in West Ossuary (5, 15) + Hidden DUSKSTONE in East Gallery (27, 15) (L2 == 0!)
    E.append({'type': 'item', 'name': 'Item (Spell Tag)', 'at': [5, 15], 'item': 'SPELLTAG', 'hidden': False})
    E.append({'type': 'item', 'name': 'HiddenItem (Dusk Stone)', 'at': [27, 15], 'item': 'DUSKSTONE', 'hidden': True})

    # Solid Undercroft Memorial Stele on pf_roadstone at (14, 26) (0 over_trigger!)
    E.append(make_sign('Undercroft Stele', (14, 26),
                       "UNDERCROFT OF ECHOES — 'Here rest the reflections of Antumbra's unreturned. Do not answer when the water calls your name.'"))

    # Crypt Architecture: Memorial Steles, Broken Columns, Haunted Mirror, Statues, Glowing Crystals, Intact Braziers!
    put_stamp(m, 'pf_roadstone', 14, 25, top_rows=1, solid=True)     # Solid base (14, 26)
    put_stamp(m, 'mn_mirror', 16, 3, top_rows=1, solid=True)         # Haunted North Altar Mirror
    put_stamp(m, 'mn_statue', 13, 4, top_rows=1, solid=True)         # Twin Sanctum Guardian Statues
    put_stamp(m, 'mn_statue', 19, 4, top_rows=1, solid=True)
    # Crisp symmetrical grave pairs in the west & east ossuaries (explicit left+right pairs, zero orphaned half-graves!)
    m.late.append((1, 6, 14, P1('mn_grave_l')))
    m.late.append((1, 7, 14, P1('mn_grave_r')))
    m.late.append((1, 25, 14, P1('mn_grave_l')))
    m.late.append((1, 26, 14, P1('mn_grave_r')))
    for px, py in ((12, 6), (20, 6), (13, 21), (19, 21)):
        put_stamp(m, 'nr_col', px, py, top_rows=1, solid=True)
    for cx, cy, st in ((13, 24, 'cv_xblue2'), (19, 24, 'cv_xrose2'), (5, 13, 'cv_xsea2'),
                       (27, 13, 'cv_xrose2'), (12, 4, 'cv_xblue2'), (20, 4, 'cv_xblue2')):
        put_stamp(m, st, cx, cy, top_rows=1, solid=True)
    braziers = [(14, 7), (18, 7), (14, 22), (18, 22), (14, 27), (18, 27)]
    for bx, by in braziers:
        put_stamp(m, 'fw_brazier', bx, by, top_rows=1, solid=True)

    m.paint()
    # Reskin dry floor cells to dark reflective crypt obsidian/slate & clear Cave gravel on the North Sanctum dais!
    slate = [P1('T_f%d' % i) for i in range(4)]
    obsid = [P1('Z_f%d' % i) for i in range(4)]
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 11 <= x <= 21 and 4 <= y <= 9:
                    m.L[0, y, x] = obsid[(x * 3 + y * 5) % 4]
                    m.L[1, y, x] = 0
                else:
                    m.L[0, y, x] = slate[(x * 3 + y * 5) % 4]

    # Apply late stamps cleanly
    stair_set = set(m.STAIRS)
    for z, x, y, t in m.late:
        if 0 <= x < W and 0 <= y < H:
            if int(m.L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            m.L[z, y, x] = t
    m.paint_stairs()
    # South Exit Stone Stair visual at (15..17, 29) leading up to 347 Gate of Veils!
    m.L[1, 29, 15] = P1('st_stair_l')
    m.L[1, 29, 16] = P1('st_stair_m')
    m.L[1, 29, 17] = P1('st_stair_r')
    # Ensure HiddenItem DUSKSTONE at (27, 15) has clean L2 == 0 and subtle floor shard clue on L1!
    m.L[2, 15, 27] = 0
    m.L[1, 15, 27] = P1('mn_shards')

    Lr = RC.resolve(m.L, TID_CAVE).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E]
    PG.guard(Lr, TID_CAVE, ev_pts, 'Map 355')
    assert not PG.hits(Lr, R.tilesets()[TID_CAVE], ev_pts), 'Map 355 passguard hits!'
    verify_interior_map(
        Lr, TID_CAVE, E, [(16, 28)], 'Map 355 Undercroft of Echoes',
        exit_cells=[(x, 29) for x in range(W)],
        targets=[
            ('South Stair', (16, 29), False), ('Channeler Ione', (8, 18), True),
            ('Spell Tag', (5, 15), False), ('Dusk Stone', (27, 15), False),
            ('First Archseer Echo', (16, 6), True), ('West Echo', (5, 17), True),
            ('East Echo', (25, 17), True), ('Stele', (14, 26), True),
        ],
        braziers=braziers,
    )

    np.save(os.path.join(RAW_DIR, '355.npy'), Lr.astype(np.int16))
    spec = {
        'id': 355,
        'name': 'Palace of Glass - Undercroft of Echoes',
        'parent': 347,
        'bgm': 'Dungeon - Ruins',
        'field': FIELD_INVERSE,
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': 'Drip - Nadir', 'bgs_volume': 55, 'rain': False},
        'tone': [-24, -18, 16, 20],
        'metadata': {'Name': 'Palace of Glass - Undercroft of Echoes', 'SnapEdges': True, 'MapPosition': LUCENT_POS, 'BattleBack': 'cave1'},
        'biome': 'dungeon',
        'tileset': TID_CAVE,
        'raw': 'data/raw/355.npy',
        'events': E,
    }
    with open(os.path.join(SPEC_DIR, '355_palace_undercroft_of_echoes.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/palace_of_glass.py (Batch 3L): Palace of Glass - Undercroft of Echoes.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/355_palace_undercroft_of_echoes.yaml and data/raw/355.npy')
    return Lr


def main():
    build_348()
    build_349()
    build_355()
    print('ALL 3 PALACE OF GLASS MAPS (348, 349, 355) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
