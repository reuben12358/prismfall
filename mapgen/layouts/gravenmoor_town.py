#!/usr/bin/env python3
"""mapgen/layouts/gravenmoor_town.py — Act IV Batch 4B: Gravenmoor, Vane Hall & Lantern Hospice (5 Maps: 380..384).

Builds all 5 Gravenmoor town & story interior maps to Map v2 Grand Standard:
  - 380 Gravenmoor                   (84x68, TS 60 PF Rejuv Lumen, Outdoor, :HOLLOW_CATHEDRAL, rubric: true)
      Mournful Antumbra cathedral moorland of dark granite, mossy slate, 5-row ashlar cliffs (`rw5_grav`),
      candlelit lantern-posts, ancient stone barrows, and looming gothic spires over cracked mirror-fog cliffs:
      * North-Central Elevated Hollow Cathedral (18-wide gt_tower + cv_lantern + gt_tower -> door (43, 15) ->
        Gym 14 Map 390 [12, 19, up]; gated until V136 >= 4 after Vane Hall; step-out clear at (43, 16, down)).
      * North-West Hill Terrace: Vane Hall (cv_customs -> door (15, 15) -> GRAV_VANE -> 383).
      * West Civic Plaza: Gravenmoor Pokémon Center (cv_pc -> door (16, 36) -> GRAV_PC -> 381; HealingSpot
        [380, 16, 37]) & Gravenmoor Mart (cv_mart -> door (14, 46) -> GRAV_MART -> 382) + Reflecting Tarn.
      * East Terrace: Lantern Hospice (lb_t7a -> door (65, 36) -> GRAV_HOSPICE -> 384) & Lower Barrows (`ht=1`)
        below with Morwen's Grave (A.G. headstone + kneeling Edda at V136 == 7 -> 8 awarding MORWEN'S RING).
      * South-East Cliff Pier: Odessa's Gale Post Skiff Mooring (lm_airship over abyss; War 3 :war_prisoner
        dispatch at V136 == 8 -> 9 + Mail Call hangout).
      * South Gate -> guarded transfer to 790 Downflame Road; NE Gate -> guarded transfer to 800 Noonless Road.
      * Town Gate Autorun ("Louder", V136 == 2 -> 3: Archseer Dask + Ysolde Ashgrave), Post-K6 Moor's-Edge
        Autorun (V136 == 7), Translucent Echo NPCs (Sweeping Woman, 3-move Children, Aldous waving at blank wall),
        Ch15 Comedy Scene "The Dead Are Bad at This" (Ysolde by Aldous, V136 3..5) + AN_ALDOUS_DOOR completion,
        AN_GIMMIGHOUL_COINS Synod Lantern-Priest, 2 visible items (REAPERCLOTH, DUSKSTONE) + 1 hidden (SPELLTAG).
  - 381 Gravenmoor Pokémon Center    (21x16, TS 34 Prismfall Interior — Bespoke Regional Gothic Candlelit Sanctuary)
      Built via pckit.py (`theme='gravenmoor'`, `layout='gothic_sanctuary'`): 0 fake stairs, 0 waffle floor stickers,
      0 floating mini-marts, 0px black void inside arrival viewport, HealingSpot [380, 16, 37].
  - 382 Gravenmoor Mart              (12x10, TS 34 Prismfall Interior — Exact Certified Gold Standard 302/322/342)
      Pure black void 5437, 5-tile verified 0x8f L-counter, Badge-14 stock + SPELLTAG, REAPERCLOTH, CLEANSETAG.
  - 383 Vane Hall                    (33x27, TS 59 PF Rejuv Manor, SnapEdges: True, :HOLLOW_CATHEDRAL)
      Kestrel's dust-sheeted haunted family manor with hall grandfather clock stopped at 11:40:
      * 5 chronological AF 290 Echo Rooms (11:00 Parlour -> 11:10 Nursery + Glassfall Sliver #3 behind model ferry
        -> 11:25 Study -> 11:35 Servants' Stair -> 11:40 Hall Finale setting V136 = 4 & S178 VANE_HALL_DONE!).
      * Music Room off Parlour: warm teacup -> static Sinistea (Antique form, Lv 64, "V.H. AF 211") + Old Oak
        Cellar Door for AN_ALDOUS_DOOR.
      * Morwen Vane's Trophy Case in Long Gallery: live SCIZORITE Mega Stone hook (badges >= 13, bag-full-safe).
  - 384 Lantern Hospice              (25x17, TS 59 PF Rejuv Manor, SnapEdges: True, :HOLLOW_CATHEDRAL)
      Candlelit ward where Antumbra sends the dying to be near the Glass:
      * Rows of hospice cots, warm hearth, Hospice Archive (AF 211 town plan for AN_ALDOUS_DOOR),
        Ysolde Ashgrave hangout (reads to sleeping patients), Lantern-Priests referencing Morwen's grave below.
      * Live MIMIKIUMZ Z-Crystal hook beside Pikachu-shaped rag doll on empty cot (badges >= 13, bag-full-safe).

Run:
    /usr/bin/python3 -I mapgen/layouts/gravenmoor_town.py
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

from lumenkit import City
from cavekit import Cave, FLOOR, TER
from manor import Manor
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
import pckit as PCK
from terrain import NB2AUTO
from interiorkit import TF

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 60        # PF Rejuv Lumen: dark granite/slate gothic buildings, lanterns, barrows, mirror-fog void
TID_MANOR = 59      # PF Rejuv Manor: haunted dust-sheeted manor, hearth, trophy cases, gothic windows
TID_INT = 34        # Prismfall Interior: Bespoke Regional Gothic Candlelit Sanctuary PC & Mart
VOID34 = 5437

# Register 5-row weathered gothic ashlar stone retaining wall (ZERO vines; NO outdoor shadow strips!)
_rw5_grav = DK.extend_cliff_rows('rw', total_rows=5, register_as='rw5_grav')
_rw5_grav['vines'] = None

GRAV_POS = [0, 27, 18]
GRAV_HEAL_SPOT = [380, 16, 37]   # Dry, passable, tag==0, event-free tile directly south of cv_pc door (16, 36)!

# Canonical Chapter 15 Integer Flag IDs (NEVER edit mapgen/flags.yaml here!)
V_CH15_STEP = 136       # CH15_STEP: 2=Vigil -> 3=Gravenmoor -> 4=Vane Hall -> 5=Gym14 -> 6=Echo -> 7=K6 -> 8=Ring -> 9=Prisoner
S_CH15_ECHO = 141       # CH15_ECHO_DONE
S_CH15_K6 = 142         # CH15_K6_DONE
S_CH15_GIRATINA = 143   # CH15_GIRATINA_DONE
S_VANE_DONE = 178       # VANE_HALL_DONE

# Certified TS 34 Interior Palettes (Exact 301/321/341 Gold Standard)
SKY_SLATE = [[1152, 1153, 1154], [1160, 1161, 1162], [1168, 1169, 1170]]
CREAM_STONE = [[5920, 5921, 5922], [5928, 5929, 5930], [5936, 5937, 5938]]
DARK_WOOD = [[5352, 5353, 5354], [5360, 5361, 5362], [5360, 5361, 5362]]
RED_CARPET = [[7172, 7173, 7174], [7180, 7181, 7182], [7188, 7189, 7190]]
BROWN_WOVEN_RUG = [[8620, 8621, 8622], [8628, 8629, 8630], [8636, 8637, 8638]]
POKEBALL_MEDAL_5X4 = [
    [536, 537, 538, 539, 540],
    [544, 545, 546, 547, 548],
    [552, 553, 554, 555, 556],
    [560, 561, 562, 563, 564],
]
WALL_PAINTING_2 = [[3373, 3374], [3381, 3382]]
WALL_PAINTING_3 = [[3398, 3399], [3406, 3407]]
WALL_MONITOR_TV = [[2704, 2705], [2712, 2713]]
WALL_WOOD_SHELF = [[3456, 3457], [3464, 3465]]
GEO_MAP = [[4730, 4731], [4738, 4739]]


# =================================================================================================
# Shared TS 59 Gothic Manor / Hospice Builder (Zero Inverted Inlays, Clean Furniture Layering!)
# =================================================================================================
class GothicManor(Manor):
    """Extended TS 59 Manor builder for Vane Hall (383) & Lantern Hospice (384)."""

    def __init__(self, W, H, seed, tid=TID_MANOR, pool='Cave Pool'):
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = {'default': 'cvF', TER: 'cvB'}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.rooms = []
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []

    def floor_zone(self, x0, y0, x1, y1, style='walnut'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def marble_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def _apply_custom_floors(self):
        L = self.L
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        for x0, y0, x1, y1, style in self.floor_overrides:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] != '.' or self.cliff[y, x]:
                        continue
                    if style == 'plaza':
                        L[0, y, x] = plaza[(x + y) % 2]
                    elif style == 'pave':
                        L[0, y, x] = pave[(x * 7 + y * 11) % len(pave)]
                    elif style == 'low':
                        L[0, y, x] = low[(x * 5 + y * 3) % len(low)]
                    elif style == 'walnut':
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 4))
                    elif style == 'mahogany':
                        L[0, y, x] = P1('N_f%d' % ((x + y) % 4))
                    elif style == 'slate':
                        L[0, y, x] = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'obsidian':
                        L[0, y, x] = P1('Z_f%d' % ((x * 3 + y * 5) % 4))
                    elif style == 'parlour':
                        L[0, y, x] = P1('P_f%d' % ((x + y) % 4))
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


# =================================================================================================
# Shared Event, Tile, Autotile, Ruby Syntax, Rubric & Strict Reachability Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    """Guarded transfer for cross-batch / unbuilt destinations (0 build warnings, live when present)."""
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[direction]
    se_line = f'pbSEPlay("{se}", 80, 100)\n' if se else ''
    transfer_rb = (
        f'{se_line}'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {map_id}\n'
        f'  $game_temp.player_new_x = {tx}\n'
        f'  $game_temp.player_new_y = {ty}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    if pre_check_ruby:
        then_body = [{'script': pre_check_ruby.replace('__TRANSFER__', transfer_rb)}]
    else:
        then_body = [{'script': transfer_rb}]
    return [{
        'if': f'pbRgssExists?("Data/Map{map_id:03d}.rxdata")',
        'then': then_body,
        'else': [
            blocked_text,
            {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'},
        ],
    }]


def _make_npc(name, at, sprite, d, lines, move='fixed', opacity=255, route=None):
    pg = {
        'graphic': {'sprite': sprite, 'dir': d, 'opacity': opacity},
        'trigger': 'action',
        'move': 'custom' if route else move,
        'commands': list(lines),
    }
    if route:
        pg['route'] = list(route)
        pg['repeat'] = True
    return {'type': 'event', 'name': name, 'at': list(at), 'pages': [pg]}


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id):
    return {'type': 'item', 'name': 'Item', 'at': list(at), 'item': item_id, 'hidden': False}


def _hidden_item(at, item_id):
    return {'type': 'item', 'name': 'HiddenItem', 'at': list(at), 'item': item_id, 'hidden': True}


def _fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        slots = np.unique(layer[auto_mask] // 48)
        for slot in slots:
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _place_arch(m, name, x, y, mark_base=True, force_z1_bot=False):
    st = STAMPS[name]
    h, w = st['h'], st['w']
    for dy in range(h):
        for dx in range(w):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for z in (1, 2):
                t = st['layers'][z][dy][dx]
                if t:
                    tz = 1 if (force_z1_bot and dy == h - 1 and z == 2) else z
                    m.over.append((tz, xx, yy, t))
                    m.keep_clear.add((xx, yy))
                    if mark_base and (z == 1 or dy == h - 1):
                        m.taken[yy, xx] = True


def _place_brazier(m, bx, by, braziers_list):
    """Place intact 1x2 fw_brazier (flame on L2 at (bx,by), solid base on L1 at (bx,by+1))."""
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    m.keep_clear.add((bx, by))
    m.keep_clear.add((bx, by + 1))
    braziers_list.append((bx, by))


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _dress_mirror_void(m, seed=1, density_l1=0.22, density_l2=0.52):
    rng = random.Random(seed * 43 + 11)
    nadirs = [P1('lm_nadir%d' % i) for i in range(3)]
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] != 'x' or m.cliff[y, x]:
                continue
            if int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                r = rng.random()
                if r < density_l1:
                    m.L[1, y, x] = nadirs[(x * 5 + y * 3 + seed) % len(nadirs)]
                elif r < density_l2:
                    m.L[2, y, x] = nadirs[(x * 7 + y * 5 + seed) % len(nadirs)]


def _dress_water_glints(m, seed=1):
    rng = random.Random(seed * 53 + 17)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] == 'w' and int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                if rng.random() < 0.36:
                    m.L[1, y, x] = glints[(x * 3 + y * 7 + seed) % len(glints)]
                elif rng.random() < 0.28:
                    m.L[2, y, x] = glints[(x * 11 + y * 5 + seed) % len(glints)]


def _seal_doors(Lr, tid, door_pts):
    blk = PG.blocker(R.tilesets()[tid])
    for dx, dy in door_pts:
        if 0 <= dy < Lr.shape[1] and 0 <= dx < Lr.shape[2]:
            Lr[2, dy, dx] = blk


def _strip_tag2_grass(Lr, tid):
    tags = R.tilesets()[tid]['terrain_tags']
    _, H, W = Lr.shape
    for y in range(H):
        for x in range(W):
            for z in (1, 2):
                t = int(Lr[z, y, x])
                if t > 0 and t < len(tags) and tags[t] == 2:
                    Lr[z, y, x] = 0


def _scatter_wear_out(m, n_per_100=24, on='pql', seed=0, kinds=(0, 1)):
    rng = random.Random(m.seed * 13 + seed)
    for y in range(m.H):
        for x in range(m.W):
            if (m.cls[y, x] in on and not m.taken[y, x] and not m.cliff[y, x]
                    and (x, y) not in m.keep_clear and rng.random() * 100 < n_per_100):
                m.over.append((2, x, y, P1('lm_wear%d' % rng.choice(kinds))))


def _event_footprint(e):
    ax, ay = int(e['at'][0]), int(e['at'][1])
    nm = e.get('name') or ''
    m = re.search(r'size\((\d+),(\d+)\)', nm, re.I)
    if not m:
        return [(ax, ay)]
    w, h = int(m.group(1)), int(m.group(2))
    return [(ax + dx, ay - dy) for dx in range(w) for dy in range(h)]


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                if 'then' in c:
                    _walk(c['then'])
                if 'else' in c:
                    _walk(c['else'])
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))
                for br in c.get('branches', []) or []:
                    _walk(br)

    for e in events:
        if e.get('type') == 'event':
            for pg_i, pg in enumerate(e.get('pages') or []):
                if pg.get('trigger', 'action') == 'action' and pg.get('through') is True:
                    raise AssertionError(f'{label}: event {e["name"]} p{pg_i} has trigger=action + through=True!')
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for blk in re.findall(r'pbFadeOutIn\s*(?:do([\s\S]*?)end|\{([^}]*)\})', sc):
            body = blk[0] or blk[1]
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        stripped = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '""', sc)
        for line in stripped.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['/usr/bin/ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _verify_map_strict(Lr, tid, events, start, label, check_rubric=False, take_events=None,
                       check_border_leaks=False, exit_row=None, outdoor=False, must_be_clear=()):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells found!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: out-of-bounds tile IDs found (max={max_tid})!'

    # ZERO unintended tag==12 slippery ice tiles!
    ice_hits = []
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0 and ts['terrain_tags'][t] == 12:
                    ice_hits.append((z, x, y, t))
    assert not ice_hits, f'{label}: unintended tag==12 ice tiles: {ice_hits[:5]}'

    # ZERO pf_glow tiles; ZERO outdoor cv_shaft tiles!
    if tid in (TID_OUT, TID_MANOR):
        glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
        assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles detected!'
        if outdoor:
            shaft_tids = {int(t) for t in RC.resolve(np.array(STAMPS['cv_shaft']['layers'], dtype=np.int32), tid).flatten() if t > 0}
            assert not np.isin(Lr, list(shaft_tids)).any(), f'{label}: forbidden outdoor cv_shaft tile detected!'

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    if take_events:
        ev_pts += [tuple(te['at']) for te in take_events if te.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    solid_ev = set()
    ev_by_xy = {}
    for e in events:
        at = tuple(e['at'])
        ev_by_xy[at] = e
        if e.get('type') in ('npc', 'trainer', 'mart', 'item'):
            if not e.get('hidden'):
                solid_ev.add(at)
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_ev.add(at)
    if take_events:
        for te in take_events:
            if te.get('name') in ('Nurse', 'Healing balls', 'PC'):
                solid_ev.add(tuple(te['at']))

    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival tile {(ax, ay)} is NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: arrival tile {(ax, ay)} has event {ev_by_xy[(ax, ay)].get("name")}!'
        for z in (0, 1, 2):
            t = int(Lr[z, ay, ax])
            if t > 0:
                assert ts['terrain_tags'][t] == 0, f'{label}: arrival tile {(ax, ay)} has tag={ts["terrain_tags"][t]}!'

    for e in events:
        if e.get('type') == 'item':
            ax, ay = int(e['at'][0]), int(e['at'][1])
            assert 'hidden' in e, f'{label}: item at {(ax,ay)} missing explicit hidden=True/False!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax,ay)} covered by L2={Lr[2, ay, ax]}!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax,ay)} on SOLID tile!'

    # ZERO over_trigger? traps (ALL empty pages MUST have trigger='touch', NEVER 'action'!)
    over_traps = []
    for e in events:
        et = e.get('type')
        fp = _event_footprint(e)
        if et == 'sign':
            for fx, fy in fp:
                if B.cell_passable(Lr, ts, fx, fy):
                    over_traps.append((e.get('name'), (fx, fy), 'sign on passable tile'))
        elif et == 'event':
            for pg_i, pg in enumerate(e.get('pages') or [{}]):
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                has_solid_gfx = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid_gfx:
                    for fx, fy in fp:
                        if B.cell_passable(Lr, ts, fx, fy):
                            over_traps.append((e.get('name'), (fx, fy), f'page {pg_i} action w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps detected: {over_traps}'

    # ZERO NPC/sprite event on solid tile!
    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et in ('trainer', 'npc'):
            assert B.cell_passable(Lr, ts, ax, ay), f'{label}: {et} {e.get("name")} at {(ax,ay)} on SOLID tile!'
        elif et == 'event':
            for pg in e.get('pages') or []:
                if (pg.get('graphic') or {}).get('sprite') and not pg.get('through'):
                    assert B.cell_passable(Lr, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax,ay)} on SOLID tile!'

    # Exact 4-bit directional BFS
    ok = np.array([[B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)])

    def edge_ok(x, y, d):
        bit = 1 << (d // 2 - 1)
        for z in (2, 1, 0):
            t = int(Lr[z, y, x])
            if t == 0:
                continue
            tag = ts['terrain_tags'][t] if t < len(ts['terrain_tags']) else 0
            if tag in (13, 15):
                continue
            if ts['passages'][t] & bit:
                return False
            if ts['priorities'][t] == 0:
                return True
        return True

    sx, sy = start
    assert ok[sy, sx], f'{label}: BFS start {start} is NOT walkable!'
    seen = {start}
    q = deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                if edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                    seen.add((nx, ny))
                    q.append((nx, ny))

    for ax, ay in must_be_clear:
        assert (ax, ay) in seen, f'{label}: arrival tile {(ax, ay)} NOT reachable by BFS!'

    missing = []
    for e in events:
        at = tuple(e['at'])
        fp = _event_footprint(e)
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if et == 'event':
            pages = e.get('pages') or [{}]
            pg0 = pages[0]
            if pg0.get('trigger') in ('autorun', 'parallel'):
                continue
            if not pg0.get('commands') and len(pages) > 1 and any(p.get('trigger') in ('autorun', 'parallel') for p in pages[1:]):
                continue
            if pg0.get('trigger') == 'touch' and pg0.get('commands'):
                is_touch = True
        if is_touch:
            assert B.cell_passable(Lr, ts, at[0], at[1]), f'{label}: touch/warp/door {e.get("name")} at {at} is SOLID!'
            reach = at in seen
        else:
            reach = any(
                (fx, fy) in seen or any((fx + dx, fy + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
                for fx, fy in fp
            )
            if not reach:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    mx, my = at[0] + dx, at[1] + dy
                    px, py = at[0] + 2 * dx, at[1] + 2 * dy
                    if 0 <= mx < W and 0 <= my < H and (px, py) in seen:
                        if any((int(Lr[z, my, mx]) > 0 and (ts['passages'][int(Lr[z, my, mx])] & 0x80)) for z in (0, 1, 2)):
                            reach = True
                            break
        if not reach:
            missing.append((e.get('name') or et, at))
    assert not missing, f'{label}: unreachable events: {missing}'

    touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door') or (
        e.get('type') == 'event' and (e.get('pages') or [{}])[0].get('trigger') == 'touch' and (e.get('pages') or [{}])[0].get('commands')
    )}
    if check_border_leaks:
        leaks = []
        for x in range(W):
            for y in (0, H - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        for y in range(H):
            for x in (0, W - 1):
                if (x, y) in seen and (x, y) not in touch_pts:
                    leaks.append((x, y))
        assert not leaks, f'{label}: border leaks detected: {leaks}'
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    if tid != TID_INT:
        total_walk = int(ok.sum())
        cut_cnt = total_walk - len(seen)
        cut_pct = (cut_cnt * 100.0 / total_walk) if total_walk else 0.0
        assert cut_pct <= 4.0, f'{label}: {cut_cnt} walkable tiles ({cut_pct:.1f}%) cut off from {start}!'

    _check_ruby_syntax(events, label)

    rub = None
    if check_rubric:
        rub = B.rubric(Lr)
        print(f'{label} RUBRIC:', {k: round(v, 1) for k, v in rub.items()})
        assert rub['layer2'] >= 55.0, f'{label}: rubric layer2 {rub["layer2"]:.1f} < 55'
        assert rub['layer3'] >= 20.0, f'{label}: rubric layer3 {rub["layer3"]:.1f} < 20'
        assert rub['bare'] <= 35.0, f'{label}: rubric bare {rub["bare"]:.1f} > 35'
        assert rub['bare3x3'] <= 13.0, f'{label}: rubric bare3x3 {rub["bare3x3"]:.1f} > 13'
        assert rub['stacks'] >= 10.0, f'{label}: rubric stacks {rub["stacks"]:.1f} < 10'
        assert rub['mirror'] <= 15.0, f'{label}: rubric mirror {rub["mirror"]:.1f} > 15'

    print(f'{label}: PASS (BFS={len(seen)} cells, {len(events)} events, 0 over_trigger, 0 passguard, 0 ice, ruby -c OK)')
    return seen, rub


def _write_spec(mid, Lr, spec, fn, comment):
    os.makedirs(RAW_DIR, exist_ok=True)
    rel = f'data/raw/{mid:03d}.npy'
    np.save(os.path.join(HERE, rel), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = rel
    with open(os.path.join(SPEC_DIR, fn), 'w', encoding='utf-8') as f:
        f.write(comment)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{fn} and {rel}')


# =================================================================================================
# TS 34 Certified Gold-Standard Interior Helpers (Exact 301/321/341 Architecture)
# =================================================================================================
def _put_tf34(L, name, x, y):
    rows, top = TF[name]
    H, W = L.shape[1:]
    for dy, row in enumerate(rows):
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = 2 if dy < top else 1
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_grid34(L, grid, x, y, z_rows=None):
    H, W = L.shape[1:]
    for dy, row in enumerate(grid):
        z_def = z_rows[dy] if z_rows is not None else 1
        for dx, t in enumerate(row):
            if not t:
                continue
            xx, yy = x + dx, y + dy
            if not (0 <= xx < W and 0 <= yy < H):
                continue
            z = z_def
            if z == 1 and L[1, yy, xx]:
                z = 2
            L[z, yy, xx] = t


def _put_9slice34(L, tiles9, x0, y0, x1, y1, z=0, mask=None):
    for y in range(y0, y1 + 1):
        ry = 0 if y == y0 else (2 if y == y1 else 1)
        for x in range(x0, x1 + 1):
            if mask is not None and not mask[y, x]:
                continue
            rx = 0 if x == x0 else (2 if x == x1 else 1)
            L[z, y, x] = tiles9[ry][rx]


def _seam_timber_ts34(L, floor, wall_rows=2):
    H, W = floor.shape
    L[0, :, :] = VOID34
    wall_face = np.zeros((H, W), dtype=bool)
    for y in range(wall_rows, H):
        for x in range(1, W - 1):
            if floor[y, x] and not floor[y - 1, x]:
                for k in range(1, wall_rows + 1):
                    if y - k >= 0:
                        wall_face[y - k, x] = True
    interior = floor | wall_face
    for y in range(H):
        for x in range(W):
            if floor[y, x]:
                L[0, y, x] = 1161
            elif wall_face[y, x]:
                is_lower = (y + 1 < H and floor[y + 1, x])
                left_end = (x == 0) or not wall_face[y, x - 1]
                right_end = (x + 1 >= W) or not wall_face[y, x + 1]
                if left_end:
                    L[0, y, x] = 5571 if is_lower else 5563
                elif right_end:
                    L[0, y, x] = 5572 if is_lower else 5564
                else:
                    L[0, y, x] = 5555 if is_lower else 5547
            else:
                N = y > 0 and interior[y - 1, x]
                S = y + 1 < H and interior[y + 1, x]
                W_ = x > 0 and interior[y, x - 1]
                E = x + 1 < W and interior[y, x + 1]
                NW = y > 0 and x > 0 and interior[y - 1, x - 1]
                NE = y > 0 and x + 1 < W and interior[y - 1, x + 1]
                SW = y + 1 < H and x > 0 and interior[y + 1, x - 1]
                SE = y + 1 < H and x + 1 < W and interior[y + 1, x + 1]
                if S and E:
                    L[0, y, x] = 5562
                elif S and W_:
                    L[0, y, x] = 5561
                elif N and E:
                    L[0, y, x] = 5554
                elif N and W_:
                    L[0, y, x] = 5553
                elif S:
                    L[0, y, x] = 5534
                elif N:
                    L[0, y, x] = 5550
                elif E:
                    L[0, y, x] = 5541
                elif W_:
                    L[0, y, x] = 5543
                elif SE:
                    L[0, y, x] = 5533
                elif SW:
                    L[0, y, x] = 5535
                elif NE:
                    L[0, y, x] = 5549
                elif NW:
                    L[0, y, x] = 5551


def _tiles_list_34(L):
    _, H, W = L.shape
    out = []
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = int(L[z, y, x])
                if z == 0 or t != 0:
                    out.append({'tile': t, 'at': [x, y], 'layer': z})
    return out


# =================================================================================================
# 1. MAP 380 — GRAVENMOOR GRAND v2 (84x68, TS 60, Outdoor, :HOLLOW_CATHEDRAL, rubric: true)
#    * 5-row weathered gothic ashlar stone cliffs (rw5_grav) — ZERO automated outdoor shadow strips!
#    * 3-Tier Value-Separated Elevation:
#        - Tier 3 (ht=3): Hollow Cathedral Acropolis (18-wide gt_tower + cv_lantern + gt_tower) &
#                         NW Vane Hall Hill Terrace (cv_customs -> 383)
#        - Tier 2 (ht=2): West Civic Plaza (381 PC + 382 Mart + Reflecting Moor Tarn),
#                         Central Funeral Way & Echo Square, Aldous's Ruined Wall,
#                         NE Synod Vestry & Noonless Road Gate (-> 800), East Lantern Hospice (-> 384),
#                         South Twin-Towered Funeral Gate (-> 790)
#        - Tier 1 (ht=1): Lower Barrows below Lantern Hospice (Morwen's Grave + Edda) &
#                         SE Cliff Skiff Pier (Odessa's Gale Post Skiff floating over mirror-fog abyss!)
# =================================================================================================
def build_380():
    W, H = 84, 68
    m = City(W, H, 380, base='l')
    m.kit = 'rw5_grav'
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Sculpted Mirror-Fog Abyss Rim & Asymmetric Cracked-Glass Cliff Bays (ht=0) ----
    m.cls[:, :] = 'l'
    m.cls[0:4, :] = 'x'; m.ht[0:4, :] = 0
    m.cls[:, 0:5] = 'x'; m.ht[:, 0:5] = 0
    m.cls[:, 79:84] = 'x'; m.ht[:, 79:84] = 0
    m.cls[60:68, :] = 'x'; m.ht[60:68, :] = 0

    # Organic northern cliff notches framing Vane Hall Hill, Cathedral Acropolis & Synod Vestry
    m.cls[4:17, 25:30] = 'x'; m.ht[4:17, 25:30] = 0   # Deep mist cleft between Vane Hall & Cathedral
    m.cls[4:14, 57:62] = 'x'; m.ht[4:14, 57:62] = 0   # East Cathedral mist ravine
    m.cls[4:14, 62:79] = 'x'; m.ht[4:14, 62:79] = 0   # NE abyss north of Synod Vestry
    m.cls[4:24, 5:6] = 'x'; m.ht[4:24, 5:6] = 0       # Sculpted NW rim
    # SW Asymmetric Mirror-Fog Cliff Bay (breaks rectangle, low mirror score!)
    m.cls[53:60, 5:16] = 'x'; m.ht[53:60, 5:16] = 0
    m.cls[56:60, 16:25] = 'x'; m.ht[56:60, 16:25] = 0
    # Deep SE Mirror-Fog Bay beneath Odessa's Skiff Mooring & Lower Barrows
    m.cls[56:68, 52:84] = 'x'; m.ht[56:68, 52:84] = 0

    # ---- 2. Multi-Tier Elevation Architecture (ht=3 Acropolis & Hill, ht=2 Town, ht=1 Lower Barrows) ----
    # Tier 3A: North-West Vane Hall Hill Terrace (ht=3, x=6..24, y=5..19 -> 5-row cliff y=19..23, porch y=16..18!)
    m.cls[5:20, 6:25] = 'p'; m.ht[5:20, 6:25] = 3
    m.stairs(13, 19, w=4, n=5, kit_rows=5, c='p')

    # Tier 3B: North-Central Hollow Cathedral Acropolis (ht=3, x=30..56, y=4..19 -> 5-row cliff y=19..23!)
    m.cls[4:20, 30:57] = 'q'; m.ht[4:20, 30:57] = 3
    m.stairs(40, 19, w=7, n=5, kit_rows=5, c='q')

    # Tier 1: East Lower Barrows below Lantern Hospice (ht=1, x=53..78, y=41..55 -> 5-row drop from Hospice!)
    # Plus SE Gale Post Skiff Mooring Pier jutting south over the mirror-fog bay (x=64..74, y=55..59, ht=1!)
    m.cls[41:56, 53:79] = '.'; m.ht[41:56, 53:79] = 1
    m.cls[55:60, 64:75] = 'q'; m.ht[55:60, 64:75] = 1
    # 4-Wide Grand Barrow Stair descending from Lantern Hospice Terrace (y=40, ht=2) -> Lower Barrows (y=46, ht=1)!
    m.stairs(64, 41, w=4, n=5, kit_rows=5, c='p')

    # South Gate Causeway -> 790 Downflame Road (ht=2, x=40..44, y=58..67 -> exits (41..43, 67))
    m.cls[58:68, 40:45] = 'p'; m.ht[58:68, 40:45] = 2
    # NE Gate Causeway -> 800 Noonless Road (ht=2, x=78..84, y=22..27 -> exits (83, 23..25))
    m.cls[22:27, 78:84] = 'p'; m.ht[22:27, 78:84] = 2

    m.plan_cliffs(rows=5)

    # ---- 3. Value-Separated Pavements, Plazas, Reflecting Moor Tarn & Barrow Turf ----
    # Upper Cathedral & Vane Hall Promenade (y=24..28)
    m.rect(7, 25, 72, 3, 'p')
    # Central North-South Funeral Way (x=40..46, y=25..61)
    m.rect(40, 25, 7, 36, 'p')
    # Central Echo Square (x=37..49, y=34..42 — bright granite court for translucent echoes!)
    m.rect(37, 34, 13, 9, 'q')
    # West Town Civic Plaza & Lantern Lane connecting PC (16,36), Mart (14,46), and Echo Square
    m.rect(8, 37, 30, 3, 'p')
    m.rect(11, 47, 30, 3, 'p')
    m.rect(11, 30, 10, 19, 'p')
    # East Hospice Promenade (y=37..39, x=48..75)
    m.rect(48, 37, 27, 3, 'p')
    # NE Vestry Forecourt (x=61..78, y=21..26)
    m.rect(61, 21, 17, 6, 'p')
    # Lower Barrows winding stone path from Hospice Stair (64..67, 46) -> Morwen's Grave -> SE Skiff Pier
    m.rect(63, 46, 6, 10, 'l')
    m.rect(56, 50, 18, 2, 'l')
    m.rect(65, 55, 9, 4, 'q')

    # Sculpted Organic Moorland Turf Parterres & West Reflecting Tarn (asymmetric -> low mirror!)
    m.rect(23, 31, 6, 5, 'w')       # Organic West Mournful Reflecting Moor Tarn (sculpted corners!)
    m.rect(22, 32, 8, 3, 'w')
    m.rect(24, 30, 4, 1, 'w')
    m.rect(24, 36, 4, 1, 'l')       # Stone quay lip south of tarn
    m.rect(7, 5, 3, 12, '.')        # NW Vane Hall west lawn
    m.rect(31, 6, 3, 11, '.')       # West Cathedral churchyard lawn
    m.rect(52, 6, 4, 11, '.')       # East Cathedral churchyard lawn
    m.rect(17, 50, 10, 6, '.')      # SW Peat-Heather Moor Park
    m.rect(28, 52, 10, 7, '.')      # South Moor Grass & Barrow Stones
    m.rect(6, 41, 5, 11, '.')       # Far-West Misty Heath
    m.rect(53, 29, 7, 7, '.')       # Hospice West Garden
    m.rect(70, 29, 7, 7, '.')       # Hospice East Cypress Lawn

    # ---- 4. Towering Staggered Gothic Skyline (1:2:3 Height Ratio!) ----
    # HOLLOW CATHEDRAL WEST FRONT (18-wide focal sanctuary on ht=3 Acropolis!)
    # Central Cathedral cv_lantern (12x9 at (37,7) -> door (43,15) -> Gym 14 Map 390!)
    m.put('cv_lantern', 37, 7)
    # Flanking Twin Gothic Conical Stone Bell-Towers (gt_tower 3x6 at (34,10) & (49,10)!)
    _place_arch(m, 'gt_tower', 34, 10)
    _place_arch(m, 'gt_tower', 49, 10)

    # VANE HALL on NW Hill Terrace (cv_customs 10x8 at (10,8) -> door (15,15) -> GRAV_VANE -> 383!)
    m.put('cv_customs', 10, 8, link='GRAV_VANE', dname='Vane Hall')

    # WEST CIVIC PLAZA: Gravenmoor PC (cv_pc 7x7 -> door (16,36) -> 381) & Mart (cv_mart 6x6 -> door (14,46) -> 382)
    m.put('cv_pc', 13, 30, link='GRAV_PC', dname='Gravenmoor Pokémon Center')
    m.put('cv_mart', 13, 41, link='GRAV_MART', dname='Gravenmoor Mart')

    # EAST HOSPICE TERRACE: Lantern Hospice (lb_t7a 7x7 -> door (65,36) -> GRAV_HOSPICE -> 384!)
    m.put('lb_t7a', 62, 30, link='GRAV_HOSPICE', dname='Lantern Hospice')

    # Supporting Gothic Townhouses, Synod Vestry Spire & South Funeral Gate Towers (decorative doors sealed!)
    m.put('th_aa', 62, 14)          # 4x10 Tall Synod Belfry Spire (x=62..65, y=14..23, door (64,23) sealed)
    m.put('lb_l4a', 67, 15)         # 4x6  Synod Lantern-Keepers' Vestry (x=67..70, y=15..20, door (69,20) sealed)
    m.put('lb_l6a', 6, 30)          # 6x6  Old Parish House (x=6..11, y=30..35, door (9,35) sealed)
    m.put('lb_l3a', 31, 30)         # 3x6  Bell-Founder's Cottage (x=31..33, y=30..35, door (32,35) sealed)
    m.put('lb_l5b', 22, 40)         # 5x7  Moor Undertaker's House (x=22..26, y=40..46, door (24,46) sealed)
    m.put('lb_l6b', 31, 41)         # 6x7  Lantern-Wrights' Row (x=31..36, y=41..47, door (34,47) sealed)
    m.put('lb_l4a', 29, 51)         # 4x6  Sexton's South Lodge (x=29..32, y=51..56, door (31,56) sealed)
    # Twin South Funeral Gate Watchtowers framing the entrance from Downflame Road!
    _place_arch(m, 'gt_tower', 36, 53)
    _place_arch(m, 'gt_tower', 47, 53)

    # Odessa's Gale Post Skiff hovering cleanly over the open SE Mirror-Fog Abyss Bay (y=64..66)!
    _place_arch(m, 'lm_airship', 66, 64, mark_base=False)

    # Aldous's Blank Ruined Wall (nr_ruin 3x2 at (47,44) -> Aldous waves right at the blank stone face!)
    _place_arch(m, 'nr_ruin', 47, 44)

    # ---- 5. Architectural Accents, Intact Braziers, Shrines & The Barrows ----
    braziers_380 = []
    _place_brazier(m, 38, 16, braziers_380)     # Hollow Cathedral Porch West Brazier (base (38,17), clear of facade!)
    _place_brazier(m, 48, 16, braziers_380)     # Hollow Cathedral Porch East Brazier (base (48,17), clear of facade!)
    _place_brazier(m, 9, 15, braziers_380)      # Vane Hall Porch West Brazier (base (9,16))
    _place_brazier(m, 20, 15, braziers_380)     # Vane Hall Porch East Brazier (base (20,16))
    _place_brazier(m, 39, 58, braziers_380)     # South Gate West Brazier (base (39,59))
    _place_brazier(m, 47, 58, braziers_380)     # South Gate East Brazier (base (47,59))

    _place_arch(m, 'nr_col', 39, 17)            # Framing Cathedral Grand Steps Top West
    _place_arch(m, 'nr_col', 47, 17)            # Framing Cathedral Grand Steps Top East
    _place_arch(m, 'nr_col', 39, 24)            # Framing Cathedral Grand Steps Foot West
    _place_arch(m, 'nr_col', 47, 24)            # Framing Cathedral Grand Steps Foot East
    _place_arch(m, 'pf_fleececross', 53, 13)    # Gothic stone memorial cross east of Cathedral
    _place_arch(m, 'pf_fleececross', 31, 13)    # Gothic stone memorial cross west of Cathedral
    _place_arch(m, 'pf_shrine', 73, 17)         # Synod Collection Plate Shrine (AN_GIMMIGHOUL_COINS!)
    _place_arch(m, 'pf_bellpost', 37, 35)       # Town Bell-Post on Echo Square
    _place_arch(m, 'pf_bellpost', 65, 55)       # Skiff Mooring Bell-Post

    # The Lower Barrows below Lantern Hospice: rows of weathered graves & Morwen's plain A.G. headstone!
    for gx, gy in (
        (55, 47), (58, 47), (61, 47), (70, 47), (73, 47),
        (55, 52), (58, 52), (61, 52), (70, 52), (73, 52),
    ):
        _place_arch(m, 'mn_grave_l', gx, gy)
        _place_arch(m, 'mn_grave_r', gx + 1, gy)
    _place_arch(m, 'pf_roadstone', 65, 48)      # Morwen's Grave solid headstone base at (65, 49) ("A.G.")!
    _place_arch(m, 'pf_roadstone', 76, 49)      # East Barrow Marker
    _place_arch(m, 'pf_roadstone', 54, 49)      # West Barrow Marker
    _place_arch(m, 'pf_roadstone', 22, 53)      # SW Moor Barrow Stone

    # Ceremonial Brass/Stone Inlays guiding the eye from South Gate -> Echo Square -> Cathedral & Hospice!
    inlays = set()
    for y in range(25, 65):
        inlays.add((43, y))
    for x in range(15, 78):
        inlays.add((x, 26))
    for x in range(16, 66):
        inlays.add((x, 38))
    for x in range(14, 44):
        inlays.add((x, 48))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'pq' and not m.taken[pt[1], pt[0]]])

    # ---- 6. Sealed Mirror-Fog Rim Balustrades (ZERO border leaks!) ----
    # Seal EVERY walkable border edge adjacent to abyss ('x') or cliff drops!
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if m.cls[y, x] == 'x' or m.cliff[y, x] or m.taken[y, x]:
                continue
            # Keep South Gate (41..43, 60..67) & NE Gate (78..83, 23..25) open!
            if y >= 59 and x in (41, 42, 43):
                continue
            if x >= 77 and y in (23, 24, 25):
                continue
            adj_n = m.cls[y - 1, x] == 'x'
            adj_s = m.cls[y + 1, x] == 'x'
            adj_w = m.cls[y, x - 1] == 'x'
            adj_e = m.cls[y, x + 1] == 'x'
            if adj_n or adj_s:
                m.over.append((1, x, y, P1('lm_bollard' if x % 5 == 0 else 'lm_railing_m')))
                m.taken[y, x] = True
            elif adj_w or adj_e:
                m.over.append((1, x, y, P1('lm_bollard' if y % 5 == 0 else 'nr_wall_v')))
                m.taken[y, x] = True
    # Gate cheek railings (South 790 & NE 800)
    for ry in range(59, 68):
        for rx in (39, 40, 44, 45, 46):
            if rx in (40, 44):
                m.over.append((1, rx, ry, P1('nr_wall_v'))); m.taken[ry, rx] = True
    for rx in range(78, 84):
        for ry in (22, 26):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True

    # Solid Signposts directly under sign events (0 over_trigger!)
    _place_arch(m, 'pf_signpost', 40, 24)       # Base (40, 25) -> Hollow Cathedral Sign
    _place_arch(m, 'pf_signpost', 17, 24)       # Base (17, 25) -> Vane Hall Hill Sign
    _place_arch(m, 'pf_signpost', 60, 36)       # Base (60, 37) -> Lantern Hospice & Barrows Sign
    _place_arch(m, 'pf_signpost', 40, 61)       # Base (40, 62) -> South Gate (Downflame Road) Sign
    _place_arch(m, 'pf_signpost', 77, 21)       # Base (77, 22) -> NE Gate (Noonless Road) Sign
    _place_arch(m, 'lm_news', 38, 40)           # Base (38, 41) -> Gravenmoor Town Stele

    # ---- 7. ALL Canonical Events (100% Preserved from Original gravenmoor_town.py!) ----
    E = m.events

    # HOLLOW CATHEDRAL — GRAVENMOOR GYM 14 DOOR at (43, 15) -> 390 (12, 19, up)!
    # Gated on V136 < 4 (Kestrel went up to Vane Hall first; opens at V136 >= 4!)
    cathedral_pre = (
        f'if $game_variables[{V_CH15_STEP}].to_i < 4 && !(defined?(pfm_gym_won?) && pfm_gym_won?(:LEADER_YSOLDE))\n'
        '  pbMessage(_INTL("(The heavy oak cathedral doors are latched against the moor fog. Candles flicker behind the lead glass.)"))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde (voice from the porch): Wait, ferry child. Kestrel went up the north-west hill to Vane Hall first — walk that house with him before you step into Morwen\'s nave."))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'else\n'
        '__TRANSFER__\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Hollow Cathedral Gym 14 Door (390)',
        'at': [43, 15],
        'pages': [{
            'trigger': 'touch',
            'through': True,
            'commands': _guarded_transfer(
                390, 12, 19, 'up',
                "The Hollow Cathedral doors stand sealed behind iron chains.",
                pre_check_ruby=cathedral_pre,
            ),
        }],
    })

    # SOUTH GATE -> Guarded transfer to 790 Downflame Road
    for wx in (41, 42, 43):
        E.append({
            'type': 'event',
            'name': f'South Gate Downflame Road {wx}',
            'at': [wx, 67],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    790, 14, 1, 'down',
                    "The Downflame Road runs downhill in both directions through Antumbra's fog. The lantern flames burn downward until the road clears."
                ),
            }],
        })

    # NE GATE -> Guarded transfer to 800 Noonless Road
    for wy in (23, 24, 25):
        E.append({
            'type': 'event',
            'name': f'NE Gate Noonless Road {wy}',
            'at': [83, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    800, 1, 12, 'right',
                    "A pale milestone looms in the mist ahead: 'NOON, 1 MILE.' The Noonless Road waits for the fog to thin."
                ),
            }],
        })

    # TOWN GATE AUTORUN CONTROLLER ("Louder", V136 == 2 -> 3)
    louder_ruby = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 2\n'
        '  pbSEPlay("Anim/HealBell", 65, 75) rescue nil\n'
        '  pbMessage(_INTL("(Gravenmoor. Grey slate, candle-lanterns, and barrows knee-deep in fog. Faint grey echoes repeat quiet gestures along every lane.)"))\n'
        '  pbMessage(_INTL("(At the gate stands an old man veiled in chips of mirror-glass: Archseer Dask.)"))\n'
        '  pbMessage(_INTL("\\\\pf[DASK,neutral]Dask: You came by the road. Good. Roads are honest. Mirrors are not."))\n'
        '  pbMessage(_INTL("\\\\pf[DASK,sad]Dask: The echoes are louder. Louder, the echoes. Since the Fault, since the boy came with his brass glove. Something behind the Glass is listening back."))\n'
        '  pbMessage(_INTL("\\\\pf[DASK,neutral]Dask: You still haven\'t looked back. Good. Keep not doing it. One day you\'ll have to decide whether that\'s a rule or a habit."))\n'
        '  pbMessage(_INTL("(He walks off into the fog, and the fog doesn\'t seem to notice him go.)"))\n'
        '  pbMessage(_INTL("(Further in, under a lit lantern on a pole, waits a pale woman in layered black lace: Warden Ysolde Ashgrave.)"))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: You\'re the ferry child. I\'ve been waiting for you. And for him. He\'s come in on the white ship. He went straight up the hill."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: Vane Hall. His home. Nobody\'s lived there since AF 290 except the dust and the... well. You\'ll see."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: The dead aren\'t gone here. They\'re just very bad at conversation."))\n'
        f'  $game_variables[{V_CH15_STEP}] = 3\n'
        '  pfm_quest(:ch15_vane_hall, "Vane Hall", "Follow Kestrel up the north-west hill to Vane Hall before challenging Ysolde in the Hollow Cathedral.") if defined?(pfm_quest)\n'
        '  $game_self_switches[[380, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  $game_self_switches[[380, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Gravenmoor Gate Autorun (Louder)',
        'at': [0, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'var': [V_CH15_STEP, 2]},
                'trigger': 'autorun',
                'through': True,
                'commands': [{'script': louder_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # POST-K6 MOOR'S-EDGE AUTORUN CONTROLLER (V136 == 7 -> plays once on stepping out of Hollow Cathedral!)
    moors_ruby = (
        f'if $game_variables[{V_CH15_STEP}].to_i == 7 && !(defined?(pfm?) && pfm?(:ch15_moors_edge))\n'
        '  pbMessage(_INTL("(From the Cathedral steps, down at the edge of the moor in the fog: Kestrel walking fast. Ysolde catching him up with her lantern. You can\'t hear them. You can see them.)"))\n'
        '  pbMessage(_INTL("(She holds out a Poké Ball. He looks at it. He takes it. Inside, for a second, a shape in a witch\'s hat.)"))\n'
        '  pbMessage(_INTL("(She holds out a sealed letter. He looks at it for a long time. He doesn\'t take it. He walks on into the fog.)"))\n'
        '  pbMessage(_INTL("(Ysolde stands there with the letter. Then she puts it inside her coat, very carefully, like something that could still break.)"))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde (later, on the Cathedral steps): She made me swear. \'When he\'s ready.\' I don\'t think anyone is ever ready. I\'m sorry I waited."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: I\'ll keep it. I\'m good at keeping things. It\'s the only thing I\'m good at."))\n'
        '  pbMessage(_INTL("(Down in the barrows below the Lantern Hospice, someone is kneeling beside a plain headstone.)"))\n'
        '  pfm_set(:ch15_moors_edge) if defined?(pfm_set)\n'
        '  $game_self_switches[[380, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  $game_self_switches[[380, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Moors Edge Post-K6 Autorun',
        'at': [1, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'var': [V_CH15_STEP, 7]},
                'trigger': 'autorun',
                'through': True,
                'commands': [{'script': moors_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # TRANSLUCENT ECHO NPCS (pf_reflection_shade, opacity 160, looping canonical motions!)
    E.append(_make_npc(
        'Echo: Sweeping Woman', (40, 36), 'pf_reflection_shade', 'down',
        [
            "(A faint grey echo of an old woman sweeps patiently across a stone step that isn't there anymore.)",
            "(Her broom passes cleanly through the mist without moving a single fallen leaf.)",
        ],
        opacity=160,
        route=['turn_left', 'wait 16', 'turn_down', 'wait 14', 'turn_right', 'wait 16', 'turn_down', 'wait 14'],
    ))
    E.append(_make_npc(
        'Echo: Child A', (45, 36), 'pf_reflection_shade', 'right',
        [
            "(Two grey child echoes play a silent hopscotch game — the exact same three moves, over and over, for two hundred years.)",
        ],
        opacity=155,
        route=['right', 'wait 12', 'down', 'wait 12', 'left', 'up', 'wait 18'],
    ))
    E.append(_make_npc(
        'Echo: Child B', (46, 39), 'pf_reflection_shade', 'up',
        [
            "(The second child echo laughs without a sound and steps back to its chalk mark, waiting for the same turn to begin again.)",
        ],
        opacity=155,
        route=['up', 'wait 14', 'left', 'wait 12', 'right', 'down', 'wait 18'],
    ))

    # ECHO: ALDOUS WAVING AT THE BLANK WALL + AN_ALDOUS_DOOR RESOLUTION!
    aldous_ruby = (
        'if (defined?(pfm?) && pfm?(:an_aldous_done))\n'
        '  pbMessage(_INTL("(Only a warm draft remains beside the weathered oak door leaning against the barrow wall. Aldous finally walked home.)"))\n'
        'elsif (defined?(pfm?) && pfm?(:an_aldous_door_item) && pfm?(:an_aldous_plan))\n'
        '  if pbConfirmMessage(_INTL("Lean the old AF 211 oak door from Vane Hall against the exact spot marked on the Hospice plan?"))\n'
        '    pbSEPlay("Door enter", 85, 95) rescue nil\n'
        '    pbMessage(_INTL("(You set the old oak door flush against the granite wall. Somewhere over Gravenmoor, a clock strikes six.)"))\n'
        '    pbMessage(_INTL("(Aldous raises his translucent hand and waves at the door. Slowly, with a quiet creak of brass hinges, the door opens inward onto warm lamplight.)"))\n'
        '    pbMessage(_INTL("(Aldous tips his hat to you — and steps through. The door closes behind him. He is the only echo in Gravenmoor that has ever left.)"))\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde (softly): Oh. Oh, he\'s gone. That\'s — I\'ll miss him. Isn\'t that ridiculous. Nobody\'s ever left before."))\n'
        '    pfm_set(:an_aldous_done) if defined?(pfm_set)\n'
        '    pfm_take(:ALDOUS_OLD_DOOR) if defined?(pfm_take)\n'
        '    pfm_quest_done(:an_aldous_door) if defined?(pfm_quest_done)\n'
        '    pbReceiveItem(:REAPERCLOTH)\n'
        '    pbReceiveItem(:CLEANSETAG, 2)\n'
        '    $game_self_switches[[380, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("(An echo of a cheerful bearded man in an old coat waves warmly at a completely blank granite wall.)"))\n'
        '  if (defined?(pfm?) && pfm?(:an_aldous_started))\n'
        '    pbMessage(_INTL("(Ysolde\'s hint: Check the AF 211 town plan in the Lantern Hospice archive, and look for an old spare oak door in Vane Hall\'s music room cellar nook.)"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Echo: Aldous',
        'at': [48, 46],
        'pages': [
            {
                'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'up', 'opacity': 165},
                'trigger': 'action',
                'move': 'custom',
                'route': ['turn_up', 'wait 20', 'step_anime_on', 'wait 16', 'step_anime_off', 'wait 20'],
                'repeat': True,
                'commands': [{'script': aldous_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # CH15 COMEDY SCENE "THE DEAD ARE BAD AT THIS" (YSOLDE BY ALDOUS, active V136 3..5; NO jokes at V136 >= 6!)
    ysolde_comedy_ruby = (
        f'step = $game_variables[{V_CH15_STEP}].to_i\n'
        'if (defined?(pfm?) && pfm?(:an_aldous_done))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: The wall looks terribly empty at six o\'clock now. Thank you for giving him his door back."))\n'
        'elsif !(defined?(pfm?) && pfm?(:an_aldous_started))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: This is Aldous. He died in AF 211. He\'d like to say hello."))\n'
        '  pbMessage(_INTL("(The grey echo waves earnestly at the blank granite wall.)"))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: He\'s waving at where the door used to be. They do that."))\n'
        '  pbMessage(_INTL("Say hello to Aldous?"), [_INTL("Hello, Aldous.")], 1)\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,happy]Ysolde: Oh, he\'s delighted. He\'ll talk about that for decades."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,deadpan]Ysolde: He will, literally, say \'someone said hello\' every evening at six until the moor wears away. I do apologize in advance to my successors."))\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: If you ever feel like doing a kindness for a ghost, the AF 211 town plan is in the Lantern Hospice archive, and Vane Hall still has an old spare cellar door from that lane..."))\n'
        '  pfm_set(:an_aldous_started) if defined?(pfm_set)\n'
        '  pfm_quest(:an_aldous_door, "Aldous\'s Door", "Check the AF 211 town plan in Lantern Hospice (384) and find the old oak door in Vane Hall (383), then return it to Aldous.") if defined?(pfm_quest)\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Check the AF 211 town plan in the Lantern Hospice archive and Vane Hall\'s old cellar door if you want to give Aldous his doorway back."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Ysolde by Aldous (Ch15 Comedy)',
        'at': [47, 47],
        'pages': [
            {
                'graphic': {'sprite': 'YSOLDE', 'dir': 'right'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': ysolde_comedy_ruby}],
            },
            {'cond': {'var': [V_CH15_STEP, 6]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # AN_GIMMIGHOUL_COINS — SYNOD LANTERN-PRIEST AT THE COLLECTION PLATE SHRINE
    gimmighoul_ruby = (
        'if (defined?(pf_trial_ready?) && (pf_trial_ready?(:AN_GIMMIGHOUL_COINS) rescue false))\n'
        '  pf_trial_talk(:AN_GIMMIGHOUL_COINS)\n'
        'else\n'
        '  pbMessage(_INTL("Lantern-Priest: Forgive my staring, traveler — every dusk since the Fault, old bronze Gimmighoul coins have been turning up in Gravenmoor\'s collection plates."))\n'
        '  pbMessage(_INTL("Lantern-Priest: Nine hundred and ninety-nine of them, stacked neat as tithes! Somewhere out in Antumbra, a chest Gimmighoul has decided to become a parishioner."))\n'
        '  pbMessage(_INTL("Lantern-Priest: Bring word to the Antumbra Trials board if you follow the coin trail — the parish keeps a bar of Relic Gold waiting for whoever settles its accounts."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Synod Lantern-Priest (AN_GIMMIGHOUL_COINS)',
        'at': [72, 20],
        'pages': [{
            'graphic': {'sprite': 'trainer_CHANNELER', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': gimmighoul_ruby}],
        }],
    })

    # MORWEN'S GRAVE — KNEELING EDDA (V136 == 7 -> 8, awards MORWEN'S RING!)
    edda_ruby = (
        f'step = $game_variables[{V_CH15_STEP}].to_i\n'
        'if step == 7\n'
        '  pbMessage(_INTL("(A squat old woman in a salt-stained sea-coat kneels at the plain A.G. stone, laying wet green kelp-flowers across the granite.)"))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Sprog."))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: I took you out on the night ferry. Brought you back on the last one. Tide\'s got a sense of humour."))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: She paid me in her Warden\'s ring. Hers. Off her own hand. I never sold it. Twenty different times I nearly did. Couldn\'t."))\n'
        '  pbMessage(_INTL("(She holds it out: a heavy ring of black glass and silver. In the black glass, very faint, the same colourless chip as yours.)"))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,sad]Edda: Her boy should have it. I\'m a coward about boys. You give it to him. When you think he\'ll not throw it in the sea."))\n'
        '  pfm_item(:MORWENS_RING, 1, "Morwen\'s Ring") if defined?(pfm_item)\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda (getting up, knees cracking): The Dovetail\'s at the Hindmoor staithe. Smuggling, these days, since they took my licence. Mail, medicine, the odd Warden. Come and see me."))\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Don\'t tell anyone. Tell everyone."))\n'
        f'  $game_variables[{V_CH15_STEP}] = 8\n'
        '  pfm_quest(:ch15_the_taken, "The Taken", "Meet Odessa at her Gale Post skiff mooring on Gravenmoor\'s south-east cliff pier.") if defined?(pfm_quest)\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[EDDA,neutral]Edda: Keep that ring safe until the lad\'s ready to hear it, sprog. And go see Odessa down at the south-east cliff mooring — she\'s got a skiff waiting."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Captain Edda at Morwens Grave',
        'at': [66, 49],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'var': [V_CH15_STEP, 7]},
                'graphic': {'sprite': 'EDDA', 'dir': 'left'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': edda_ruby}],
            },
        ],
    })

    # ODESSA AT GALE POST SKIFF MOORING — WAR 3: THE TAKEN (:war_prisoner, V136 == 8 -> 9) + MAIL CALL HANGOUT!
    odessa_ruby = (
        f'step = $game_variables[{V_CH15_STEP}].to_i\n'
        'if step == 8\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Told you. Somebody worth fetching. Get in."))\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Warden Anja Sorrel is held in the Ashkaar Siege Camp past the Glass Dunes. We\'ll fly over the lines; from the drop it\'s a short walk across the sands."))\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: I don\'t land in camps. Camps shoot at things that land."))\n'
        '  if pbRgssExists?("Data/Map926.rxdata")\n'
        '    ch = pbMessage(_INTL("Board Odessa\'s skiff for War 3: The Taken?"), [_INTL("Fly to the Glass Dunes (Map 926)"), _INTL("Resolve War 3 briefing here"), _INTL("Not yet")], 3)\n'
        '    if ch == 0\n'
        '      pbSEPlay("Door enter", 85, 110) rescue nil\n'
        '      pbFadeOutIn do\n'
        '        $game_temp.player_new_map_id = 926\n'
        '        $game_temp.player_new_x = 51\n'
        '        $game_temp.player_new_y = 3\n'
        '        $game_temp.player_new_direction = 8\n'
        '        $scene.transfer_player\n'
        '      end\n'
        '    elsif ch == 1\n'
        '      wc = pbMessage(_INTL("Dominar Hrothgar holds Warden Anja in the Command Pavilion. What is your call?"), [_INTL("Free her by night"), _INTL("Broker a prisoner exchange"), _INTL("Leave it")], 3)\n'
        '      if wc == 0\n'
        '        pf_choose(:war_prisoner, :free) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("\\\\pf[ANJA,neutral]Anja: Every time someone saves me, I owe them a count I can\'t pay. I\'ll start a new ledger. Yours is the first line."))\n'
        '      elsif wc == 1\n'
        '        pf_choose(:war_prisoner, :exchange) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("\\\\pf[ANJA,neutral]Anja: That\'s the first time those two crowns have agreed on anything since AF 290. Write that down too."))\n'
        '      else\n'
        '        pf_choose(:war_prisoner, :leave) if defined?(pf_choose)\n'
        '        pbMessage(_INTL("\\\\pf[ANJA,sad]Anja: ...Count it. Somebody should."))\n'
        '      end\n'
        f'      $game_variables[{V_CH15_STEP}] = 9\n'
        '      pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Mail\'s mail. People are mail too, if you squint. Next road\'s north-east — the Noonless Road and the Barrow of the Wardens."))\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: Sand-squall\'s thick over the Glass Dunes right now — I\'ll drop you as soon as the line clears, or tell me your call for Anja now."))\n'
        f'    $game_variables[{V_CH15_STEP}] = 9\n'
        '  end\n'
        'else\n'
        '  v = (defined?(pfm_add) ? pfm_add(:odessa_mail_call, 1) : 1)\n'
        '  pbMessage(_INTL("\\\\pf[ODESSA,happy]Odessa: Mail Call! I fly both sides\' postbags over the front. Read nothing, know everything."))\n'
        '  case v % 3\n'
        '  when 1\n'
        '    pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: An Isenmar sled-runner wrote his mother in Ebbmouth asking for dry wool socks and a jar of Larch\'s kelp tea — purely to thaw boot-laces with."))\n'
        '  when 2\n'
        '    pbMessage(_INTL("\\\\pf[ODESSA,neutral]Odessa: An Ashkaar dragon-rider sent three charcoal sketches of a Trapinch back to Cindervault. Signed it \'still grounded, don\'t tell Dad.\'"))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[ODESSA,sad]Odessa: Both bags weigh the same, sprog. Half the letters are asking when the trains run again."))\n'
        '  end\n'
        '  if pbRgssExists?("Data/Map920.rxdata") && pbConfirmMessage(_INTL("Need a quick skiff hop back to the Rimed Sands?"))\n'
        '    pbFadeOutIn do\n'
        '      $game_temp.player_new_map_id = 920\n'
        '      $game_temp.player_new_x = 8\n'
        '      $game_temp.player_new_y = 34\n'
        '      $game_temp.player_new_direction = 8\n'
        '      $scene.transfer_player\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Odessa at Gale Post Skiff',
        'at': [69, 57],
        'pages': [{
            'graphic': {'sprite': 'ODESSA', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': odessa_ruby}],
        }],
    })

    # Atmospheric Gravenmoor Townsfolk & Synod Priests
    E.append(_make_npc('Lantern-Priest Maren', (41, 29), 'NPC 18', 'down', [
        "Lantern-Priest: Since the Fault they've started *noticing* us. A child echo asked me the time yesterday.",
        "Lantern-Priest: I told her. She said 'thank you'. In two hundred years she's never said thank you.",
    ]))
    E.append(_make_npc('Graveyard Sexton', (62, 50), 'NPC 22', 'right', [
        "Sexton: Every stone in these barrows belongs to Antumbra's quiet dead. Keep your lantern low when you pass the A.G. stone.",
        "Sexton: Warden Ysolde trims the wicks in the Hospice up the steps every evening before ringing Vespers.",
    ]))
    E.append(_make_npc('Moor Pilgrim', (20, 38), 'NPC 10', 'left', [
        "Moor Pilgrim: Up on the north-west hill stands Vane Hall. Nobody's lit a fire in its grate since the Festival of AF 290.",
        "Moor Pilgrim: Folks swear a boy in a white Meridian coat walked straight up those steps an hour ago with a brass gauntlet humming on his arm.",
    ]))
    E.append(_make_npc('Hospice Duskull', (63, 38), 'Followers/DUSKULL', 'down', [
        "Duskull hovers silently beneath the Hospice eaves, its single crimson eye swaying in time with the distant cathedral bell.",
    ]))
    E.append(_make_npc('Cathedral Bell-Ringer', (52, 26), 'NPC 20', 'left', [
        "Bell-Ringer: Listen up toward the Cathedral belfries — the high bronze bell only rings twice a night, once for the living and once for the dead.",
        "Bell-Ringer: They say Althea Greaves had those twin bell-towers raised the autumn before AF 290.",
    ]))

    # Solid Signs & Architectural Plaques (ALL strictly on solid bases -> 0 over_trigger!)
    E.append(_sign('Hollow Cathedral Sign', (40, 25),
                   "THE HOLLOW CATHEDRAL — GRAVENMOOR GYM. Warden: YSOLDE ASHGRAVE (Ghost · Hollow Cathedral Field · Double Battle). 'Whatever you move among the living, the dead must walk around.'"))
    E.append(_sign('Vane Hall Hill Sign', (17, 25),
                   "↑ VANE HALL — Estate of the late Warden Althea Greaves. Uninhabited since AF 290."))
    E.append(_sign('Lantern Hospice Sign', (60, 37),
                   "LANTERN HOSPICE & THE BARROWS — Quiet hours observed at all bells. Hospice Archive open to visiting Wardens; descend the south steps to the Barrows."))
    E.append(_sign('Morwens Grave Stone', (65, 49),
                   "A plain, small granite headstone cut with two letters: A.G. — Fresh salt-water drips from a bunch of green kelp-flowers laid across its foot."))
    E.append(_sign('Downflame Road Sign', (40, 62),
                   "↓ DOWNFLAME ROAD — Inverse Moorway toward Hindmoor & Vigil. Mind the downward-burning lamps."))
    E.append(_sign('Noonless Road Sign', (77, 22),
                   "→ THE NOONLESS ROAD — Toward the Barrow of the Wardens & Cogsworth. 'NOON, 1 MILE.'"))
    E.append(_sign('Gravenmoor Town Stele', (38, 41),
                   "GRAVENMOOR — 'Keep your voice gentle and your lantern trimmed. The echoes remember more kindly than stone.'"))
    E.append(_sign('Parish House Plaque', (9, 35),
                   "OLD PARISH ROW — Shut since the fog rose over the lower lane."))
    E.append(_sign('Lantern Vestry Plaque', (69, 20),
                   "SYNOD LANTERN-KEEPERS' VESTRY — Tallow, wicks, and silver hand-bells."))
    E.append(_sign('Bell Founder Plaque', (32, 35),
                   "BELL-FOUNDER'S COTTAGE — 'Cast in bronze so the dead can hear it too.'"))

    # Items: 2 Visible (hidden=False) + 1 Hidden (L2 == 0!)
    E.append(_visible_item((8, 16), 'REAPERCLOTH'))
    E.append(_visible_item((74, 48), 'DUSKSTONE'))
    E.append(_hidden_item((56, 54), 'SPELLTAG'))

    # Keep clear around ALL doors, events, warps, HealingSpot, echo paths, and avenues!
    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(39, 48) for y in range(15, 68)}
        | {(x, y) for x in range(11, 84) for y in (24, 25, 26, 27)}
        | {(x, y) for x in range(11, 75) for y in (36, 37, 38, 39)}
        | {(x, y) for x in range(12, 47) for y in (46, 47, 48, 49)}
        | {(x, y) for x in range(12, 18) for y in range(15, 27)}
        | {(x, y) for x in range(62, 70) for y in range(36, 59)}
        | {(x, y) for x in range(55, 75) for y in (49, 50, 51)}
        | {(x, y) for x in range(39, 49) for y in range(34, 42)}
    )

    # ---- 8. Candlelit Lantern-Posts, Gothic Banner-Lamps, Dead & Purple Moor Trees & Dressing ----
    for x, y in (
        (36, 25), (50, 25), (26, 25), (58, 25), (72, 24),
        (12, 37), (21, 37), (35, 37), (51, 37), (58, 37), (70, 37),
        (20, 47), (37, 47), (39, 53), (47, 53), (39, 63), (46, 63),
        (62, 46), (69, 46), (64, 56), (72, 56), (12, 17), (18, 17),
    ):
        if m.free(x, y - 2, 1, 3, on='pql.') and (x, y) not in m.keep_clear:
            m.stamp('pf_lantern', x, y - 2)
    for x, y in ((34, 17), (52, 17), (38, 33), (48, 33), (60, 22), (75, 22), (38, 49), (51, 39)):
        m.try_put('lm_bannerlamp_w', x, y, on='pql')
    for nm, x, y in (
        ('pf_stonebench', 37, 39), ('pf_stonebench', 48, 39), ('pf_stonebench', 25, 38),
        ('pf_stonebench', 57, 36), ('pf_stonebench', 71, 38), ('pf_stonebench', 21, 51),
        ('lm_planter', 36, 16), ('lm_planter', 50, 16), ('lm_planter', 12, 36),
        ('pf_planter0', 20, 36), ('pf_planter1', 61, 36), ('pf_planter0', 69, 36),
    ):
        m.try_put(nm, x, y, on='pql.')

    # Dense Mournful Dead Moor Trees & Dark Purple/Blue Pines across Asymmetric Moor Parterres!
    for nm, x, y in (
        # NW Vane Hall Hill woods
        ('nt_deadtree', 7, 9), ('nt_pine_purp', 7, 13), ('nt_deadtree', 21, 9), ('nt_pine_purp', 22, 13),
        # Cathedral Acropolis churchyard conifers
        ('nt_pine_purp', 31, 7), ('nt_deadtree', 31, 10), ('nt_pine_purp', 53, 7), ('nt_deadtree', 53, 10),
        # West Moor Heath & Reflecting Tarn banks
        ('nt_deadtree', 6, 42), ('nt_pine_purp', 8, 45), ('nt_tree_purp', 7, 48),
        ('nt_deadtree', 20, 28), ('nt_pine_purp', 28, 28), ('nt_pine_blue', 22, 28),
        # SW Peat-Heather Moor Park (deep overlapping 3-row silhouette!)
        ('nt_tree_purp', 17, 50), ('nt_deadtree', 20, 50), ('nt_pine_purp', 24, 50),
        ('nt_pine_purp', 18, 53), ('nt_pine_blue', 25, 53), ('nt_tree_purp', 34, 52),
        ('nt_deadtree', 28, 56), ('nt_pine_purp', 33, 55), ('nt_pine_purp', 36, 56),
        # East Hospice Gardens & Synod Vestry ridge
        ('nt_deadtree', 54, 30), ('nt_pine_purp', 57, 30), ('nt_pine_purp', 54, 33),
        ('nt_tree_purp', 71, 29), ('nt_deadtree', 74, 30), ('nt_pine_purp', 72, 33), ('nt_pine_blue', 75, 33),
        ('nt_pine_purp', 75, 16), ('nt_deadtree', 76, 19),
        # Lower Barrows mourning grove
        ('nt_deadtree', 53, 46), ('nt_pine_purp', 76, 46), ('nt_deadtree', 75, 51),
        ('nt_pine_purp', 53, 52), ('nt_pine_blue', 59, 53), ('nt_pine_purp', 72, 53),
    ):
        m.try_put(nm, x, y, on='.lp')

    _scatter_wear_out(m, n_per_100=30, on='pql', seed=380, kinds=(0, 1))
    m.paint()
    # Pass 2 Gothic Moorland Reskin: replace bright spring-meadow lime-green '.' ground with moody
    # Antumbra mossy-slate moorland (L_f0..3), dark graveyard peat earth (E_f0..3) in the Lower Barrows,
    # and dark gothic slate flagstones (T_f0..3) along Lower Barrows walks -> true 3-tier value separation!
    _lm_low_set = {P1(f'lm_low{i}') for i in range(4)}
    for y in range(H):
        for x in range(W):
            if m.cliff[y, x]:
                continue
            c = m.cls[y, x]
            u = m.under[y, x]
            if c == '.' or (c == 'B' and u == '.'):
                if m.ht[y, x] == 1 and 54 <= x <= 76 and 46 <= y <= 55:
                    # Lower Barrows graveyard peat & mossy slate blend
                    is_peat = ((x * 5 + y * 7) % 5 == 0) or (47 <= y <= 53 and (x <= 63 or x >= 69))
                    m.L[0, y, x] = P1(('E_f%d' if is_peat else 'L_f%d') % ((x * 3 + y * 5) % 4))
                else:
                    m.L[0, y, x] = P1('L_f%d' % ((x * 3 + y * 5) % 4))
            elif m.ht[y, x] == 1 and c == 'l':
                t_sl = P1('T_f%d' % ((x * 3 + y * 5) % 4))
                m.L[0, y, x] = t_sl
                if m.L[1, y, x] in _lm_low_set:
                    m.L[1, y, x] = t_sl
    for e in E:
        ex, ey = e['at']
        if 0 <= ex < W and 0 <= ey < H:
            m.taken[ey, ex] = True
    m.scatter(n_per_100=28, seed=380, on='.')
    _dress_mirror_void(m, seed=380, density_l1=0.22, density_l2=0.56)
    _dress_water_glints(m, seed=380)
    m.L[2, 54, 56] = 0   # Guarantee L2 == 0 over hidden SPELLTAG!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_OUT)
    # Seal all decorative doors on town houses!
    _seal_doors(Lr, TID_OUT, [(64, 23), (69, 20), (9, 35), (32, 35), (24, 46), (34, 47), (31, 56)])
    # Seal inaccessible behind-roof overhang strip (dy=0 of cv_customs & cv_lantern) invisibly on L1!
    blk60 = PG.blocker(R.tilesets()[TID_OUT])
    for rx in range(10, 20):
        Lr[1, 8, rx] = blk60
    for rx in range(37, 49):
        Lr[1, 7, rx] = blk60
    # NOTE: ZERO outdoor depthkit.py cast-shadow strips (explicit Reuben directive)!
    _assert_braziers_intact(Lr, TID_OUT, braziers_380, 'Map 380 Gravenmoor Grand v2')

    ev_pts = [tuple(e['at']) for e in E] + [
        (16, 37), (14, 47), (15, 16), (43, 16), (65, 37), (42, 65), (82, 24),
    ]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 380 Gravenmoor Grand v2')
    _, rub = _verify_map_strict(
        Lr, TID_OUT, E, start=(16, 37), label='Map 380 Gravenmoor Grand v2 (84x68)',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(16, 37), (14, 47), (15, 16), (43, 16), (65, 37), (42, 65), (82, 24)],
    )

    spec = {
        'id': 380,
        'name': 'Gravenmoor',
        'bgm': 'Radio - Lullaby',
        'field': 'HOLLOW_CATHEDRAL',
        'map_audio': {'bgm': 'Town - Antumbra', 'bgs': 'Glassfall Bleed', 'bgs_volume': 35},
        'tone': [-20, -24, 14, 24],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': GRAV_HEAL_SPOT,
            'MapPosition': GRAV_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(380, Lr, spec, '380_gravenmoor.yaml',
                '# GENERATED by mapgen/layouts/gravenmoor_town.py (Batch 4B Grand v2): Gravenmoor (84x68).\n')
    return Lr, rub


# =================================================================================================
# 2. MAP 381 — GRAVENMOOR POKÉMON CENTER (21x16, TS 34 — Bespoke Gothic Candlelit Sanctuary via pckit.py!)
# =================================================================================================
def build_381():
    anc = PCK.pc_anchors('town', 'gothic_sanctuary')
    s0, s1, _s2 = anc['npc_spots']

    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Gravenmoor Posting:"))\n'
        'pbMessage(_INTL("Sahar: \\"Duneholt\'s well is at four feet and rising. I\'m not crying, it\'s the dust.\\""))\n'
        'pbMessage(_INTL("Kaito: \\"Congratulations.\\""))\n'
        'pbMessage(_INTL("Sahar: \\"I said it\'s the dust.\\""))\n'
    )
    tv_ruby = (
        'pbMessage(_INTL("GALE POST DISPATCH BOARD: Siege lines hold along the Rimed Sands; Ashkaar dragons patrol the Glass Dunes."))\n'
        'pbMessage(_INTL("ANTUMBRA NOTICE: Keep lanterns trimmed after dusk. Echoes along Gravenmoor lane have grown louder since the Fault."))\n'
    )
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A warm hearthside bench out of the moor fog. Take a quiet moment to rest?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("The damp moor chill fades. You and your Pokémon feel restored."))\n'
        'end'
    )

    L, sp = PCK.build_grand_pc(
        381, 'Gravenmoor Pokémon Center',
        theme='gravenmoor', size='town', layout='gothic_sanctuary',
        exit_to='GRAV_PC', parent=380,
        healing_spot=GRAV_HEAL_SPOT, map_position=GRAV_POS,
        has_mart=False,
        npc_specs=[],
        screen_ruby=tv_ruby,
        screen_name='Dispatch Monitor',
        board_ruby=circular_ruby,
        rest_ruby=rest_ruby,
        rest_names=('Hearth Rest Bench W', 'Hearth Rest Bench E'),
        extra_events=[
            _make_npc('Lantern Acolyte', s0, 'trainer_CHANNELER', 'right', [
                "Lantern Acolyte: Warden Ysolde never fights one-on-one in the Cathedral — she says grief doesn't come alone, and neither should a challenger.",
                "Lantern Acolyte: Ghost moves ring loud off those vaulted stones, and folks swear Magical Seeds turn your partner half-spectral inside. Watch your flank.",
            ]),
            _make_npc('Moor Wayfarer', s1, 'NPC 14', 'left', [
                "Wayfarer: Bells here sound two centuries behind the clock. Gives me the shivers every time I stop to tie my laces.",
                "Wayfarer: Saw the Vane boy climbing the north-west stairs to his old house earlier. Ysolde won't unbar the Cathedral until he's done walking those rooms.",
            ]),
        ],
        tone=[-10, -12, 8, 12],
        verify=True,
    )
    st = sp['_verify']
    print(f"Map 381 Gravenmoor Pokémon Center (gothic_sanctuary 21x16): PASS "
          f"(BFS={st['bfs_cells']}, c80={st['counters_verified']}, shad={sp['_shadows']}, "
          f"pg={st['passguard_hits']}, ot={st['over_triggers']}, void={st['viewport_void_px']}px)")

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '381.npy'), L.astype(np.int16))
    clean_sp = {k: v for k, v in sp.items() if not k.startswith('_')}
    with open(os.path.join(SPEC_DIR, '381_gravenmoor_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/gravenmoor_town.py (Batch 4B Grand v2): Gravenmoor Pokémon Center (21x16 Bespoke Gothic Sanctuary).\n')
        f.write(yaml.safe_dump(clean_sp, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/381_gravenmoor_pc.yaml and data/raw/381.npy')
    return L


# =================================================================================================
# 3. MAP 382 — GRAVENMOOR MART (12x10, TS 34 — Spotless 0x8f Counter Gold Standard!)
# =================================================================================================
def build_382():
    W, H = 12, 10
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:11] = True
    floor[8, 1] = False
    floor[8, 10] = False
    floor[9, 5:7] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, SKY_SLATE, 1, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, SKY_SLATE, 5, 9, 6, 9, z=0, mask=floor)
    _put_9slice34(L, DARK_WOOD, 4, 2, 9, 7, z=0, mask=floor)
    _put_9slice34(L, BROWN_WOVEN_RUG, 5, 4, 7, 6, z=1, mask=floor)
    L[1, 8, 5] = 7172; L[1, 8, 6] = 7174
    L[1, 9, 5] = 7188; L[1, 9, 6] = 7190

    _put_grid34(L, WALL_PAINTING_3, 1, 0, z_rows=(1, 1))
    _put_grid34(L, WALL_WOOD_SHELF, 4, 0, z_rows=(1, 1))
    _put_grid34(L, GEO_MAP, 7, 0, z_rows=(1, 1))

    # Flush 5-tile verified spotless 0x8f L-counter wrapping Clerk at (2, 3)!
    L[1, 2, 3] = 5971
    L[1, 3, 3] = 5971
    L[1, 4, 1] = 5962
    L[1, 4, 2] = 5962
    L[1, 4, 3] = 5963
    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((3, 2), (3, 3), (1, 4), (2, 4), (3, 4)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'382 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    _put_tf34(L, 'shelf_goods', 9, 2)
    _put_tf34(L, 'shelf_bottles', 1, 6)
    _put_tf34(L, 'crate_i', 8, 5)
    L[1, 7, 10] = 3391
    L[2, 7, 9] = 2271
    L[1, 8, 9] = 2279

    # Canonical Ch15 Badge-14 Stock (ALL verified Essentials IDs!)
    mart_items = [
        'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'TIMERBALL', 'QUICKBALL', 'REPEATBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
        'SPELLTAG', 'REAPERCLOTH', 'CLEANSETAG',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Quiet evening in Gravenmoor. We carry Dusk Balls, Full Restores, plus Spell Tags, Reaper Cloths, and Cleanse Tags for the moors."))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [5, 9], 'link': 'GRAV_MART', 'arrive': [5, 9, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [6, 9], 'link': 'GRAV_MART', 'arrive': [5, 9, 'up']},
        {
            'type': 'event',
            'name': 'Mart Clerk',
            'at': [2, 3],
            'pages': [{
                'graphic': {'sprite': 'NPC 19', 'dir': 'right'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': clerk_ruby}],
            }],
        },
        _make_npc('Gravenmoor Shopper', (7, 6), 'trainer_LADY', 'right', [
            "Shopper: A Reaper Cloth right on the counter — my Dusclops has been staring at it since we walked in off the Downflame Road.",
            "Shopper: Grab a Cleanse Tag too if the echoes out on the Noonless Road start getting under your skin.",
        ]),
    ]

    ev_pts = [(5, 9), (6, 9), (5, 8), (4, 3), (2, 5), (2, 3), (7, 6)]
    PG.guard(L, TID_INT, ev_pts, 'Map 382')
    _verify_map_strict(L, TID_INT, events, start=(5, 8), label='Map 382 Gravenmoor Mart', exit_row=9)

    _write_spec(382, L, {
        'id': 382,
        'name': 'Gravenmoor Mart',
        'parent': 380,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [-10, -12, 8, 10],
        'metadata': {'MapPosition': GRAV_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '382_gravenmoor_mart.yaml', '# GENERATED by mapgen/layouts/gravenmoor_town.py (Batch 4B): Gravenmoor Mart.\n')
    return L


# =================================================================================================
# 4. MAP 383 — VANE HALL (33x27, TS 59 PF Rejuv Manor, SnapEdges: True, :HOLLOW_CATHEDRAL)
# =================================================================================================
def build_383():
    W, H = 33, 27
    m = GothicManor(W, H, seed=383, tid=TID_MANOR)
    R_ = m.room_box

    # ---- 1. Sculpted 6-Room Haunted Manor (Central Hall + 4 Echo Rooms + Music Room) ----
    # Central Entrance Hall (11:40 Grandfather Clock + Foyer): x=11..21, y=12..24 (meets Nursery TER at y=11!)
    R_(11, 12, 21, 24, FLOOR, 'F', 'H')
    # South 3-wide Front Door Vestibule: x=14..18, y=24..25 -> exits (15..17, 25)
    m.box(14, 24, 18, 25, FLOOR)
    # West Parlour (11:00 — Grandmother laughing at cards): x=2..9, y=15..23
    R_(2, 15, 9, 23, FLOOR, 'P', 'H')
    m.box(9, 19, 11, 21, FLOOR)         # Arch Hall <-> Parlour
    # NW Music Room (off Parlour — Sinistea Antique Lv 64 + Old Oak Cellar Door): x=2..9, y=4..12
    R_(2, 4, 9, 12, FLOOR, 'N', 'N')
    m.box(7, 11, 8, 17, FLOOR)          # Unobstructed Arch Parlour <-> Music Room (x=7..8!)
    # North-Center Nursery (11:10 — Morwen reading ferryman story + Model Ferry Sliver #3): x=11..21, y=4..11
    R_(11, 4, 21, 11, TER, 'H', 'H')
    m.stairs(15, 11, w=3, n=3, c='.')   # Grand Manor Staircase Hall -> Nursery!
    # North-East Study (11:25 — Morwen sealing "Kestrel, when he's ready"): x=23..30, y=4..11
    R_(23, 4, 30, 11, TER, 'H', 'N')
    m.box(21, 7, 23, 9, TER)            # Arch Nursery <-> Study
    # East Servants' Stair & Long Trophy Gallery (11:35 + Morwen's Trophy Case SCIZORITE!): x=23..30, y=12..23
    R_(23, 12, 30, 23, FLOOR, 'F', 'T')
    m.box(21, 19, 23, 21, FLOOR)        # Arch Hall <-> Servants' Gallery
    m.stairs(26, 11, w=2, n=3, c='.')   # Servants' Back Stair connecting Study (TER) <-> Servants' Gallery (FLOOR)!

    # Architectural Gothic Chamfers
    m.mass_at([
        (14, 25), (18, 25),
        (2, 23), (30, 23),
        (2, 4), (30, 4),
    ])
    m.plan_cliffs(rows=3)

    # ---- 2. Multi-Zone Floors, Worn Manor Rugs & Dust-Sheeted Haunted Furnishings ----
    m.floor_zone(11, 14, 21, 24, 'walnut')
    m.floor_zone(2, 17, 9, 23, 'parlour')
    m.floor_zone(2, 6, 9, 12, 'mahogany')
    m.floor_zone(11, 6, 21, 10, 'walnut')
    m.floor_zone(23, 6, 30, 10, 'mahogany')
    m.floor_zone(23, 14, 30, 23, 'slate')

    m.rug('R', 14, 17, 18, 24, medallion=True)      # Worn crimson hall runner
    m.rug('B', 4, 18, 8, 21, medallion=False)       # Parlour fireside carpet
    m.rug('G', 13, 7, 19, 9, medallion=False)       # Nursery childhood rug
    m.rug('B', 25, 7, 29, 9, medallion=False)       # Study carpet

    # Windows on outer north walls, Cobwebs & Unlit Sconces!
    for wx, wy in ((3, 15), (4, 4), (13, 4), (19, 4), (25, 4), (28, 4)):
        m.on('mn_window', wx, wy)
    for cx, cy, wn in ((11, 13, 'mn_web_l'), (21, 13, 'mn_web_r'), (2, 15, 'mn_web_l'), (9, 15, 'mn_web_r'),
                       (2, 4, 'mn_web_l'), (9, 4, 'mn_web_r'), (23, 13, 'mn_web_l'), (30, 13, 'mn_web_r')):
        m.late.append((2, cx, cy, P1(wn)))
    for sx, sy in ((13, 13), (19, 13), (5, 16), (9, 16), (12, 5), (20, 5), (24, 5), (29, 5), (24, 13), (29, 13)):
        m.late.append((2, sx, sy, P1('mn_sconce_off')))

    # Central Entrance Hall (11:40): GRANDFATHER CLOCK at (18, 14..15), dust-sheeted furniture, tall mirrors!
    m.on('mn_clock', 18, 14)                        # Grandfather clock stopped at 11:40 (solid base (18, 15))!
    m.on('mn_sheet_sofa', 12, 17)
    m.on('mn_sheet_chair', 20, 17)
    m.on('mn_sheet_tall', 12, 21)
    m.on('mn_sheet_tall', 20, 21)
    m.on('mn_candelabra', 14, 16)
    m.on('mn_candelabra', 19, 16)
    m.stamps.append(('mn_chandelier', 15, 19))

    # West Parlour (11:00): Cold fireplace on west wall (2..4, 16..17), Parlour Clock at (6, 16..17), clear of x=7..8 arch!
    m.on('mn_fire', 2, 16)                          # Cold ash fireplace (2..4, 16..17)
    m.on('mn_clock', 6, 16)                         # Parlour Clock 11:00 (solid base (6, 17))!
    m.on('mn_sheet_table', 4, 19)                   # Dust-sheeted card table (4..5, 19..20)
    m.on('mn_sheet_chair', 3, 19)
    m.on('mn_sheet_sofa', 7, 22)

    # NW Music Room: Dust-sheeted grand piano + WARM TEACUP (Sinistea Antique!) + Old Cellar Door!
    m.on('mn_sheet_piano', 3, 6)                    # Dust-sheeted piano (3..5, 6..7)
    m.late.append((1, 7, 7, P1('mn_tea')))          # Warm teacup on side-table at (7, 7) (solid pas=15)!
    m.on('mn_harp', 8, 6)
    m.on('mn_books', 2, 10)
    m.late.append((1, 3, 10, P1('mn_door')))        # Old spare AF 211 oak cellar door leaning at (3, 10)!

    # North-Center Nursery (11:10): Rocking chair, windowsill model ferry (Sliver #3), Nursery clock!
    m.on('mn_clock', 12, 5)                         # Nursery Clock 11:10 (solid base (12, 6))!
    m.late.append((1, 15, 7, P1('mn_rocking')))     # Morwen's rocking chair (15, 7)
    m.late.append((1, 18, 6, P1('mn_table_s')))     # Windowsill shelf holding the Model Ferry at (18, 6)!
    m.on('mn_sheet_chair', 12, 9)
    m.on('mn_candelabra', 20, 8)

    # North-East Study (11:25): Mahogany bookcases, Morwen's writing desk, Study clock!
    m.on('mn_clock', 24, 5)                         # Study Clock 11:25 (solid base (24, 6))!
    m.on('mn_books2', 26, 5)
    m.on('mn_books2', 28, 5)
    m.on('mn_console', 26, 8)                       # Morwen's sealed-letter desk (26..27, 8)!
    m.late.append((1, 25, 8, P1('mn_chair_right')))

    # East Servants' Stair & Long Trophy Gallery (11:35): Trophy Case (SCIZORITE!) + Servants' Clock!
    m.on('mn_clock', 24, 15)                        # Servants' Clock 11:35 (solid base (24, 16))!
    m.late.append((1, 26, 17, P1('mn_case_l')))     # Morwen Vane's Glass Trophy Case (26..28, 17)!
    m.late.append((1, 27, 17, P1('mn_case_m')))
    m.late.append((1, 28, 17, P1('mn_case_r')))
    m.on('mn_sheet_table', 24, 21)
    m.on('mn_candelabra', 29, 20)

    # ---- 3. Events (Chronological Clock-Hand AF 290 Sequence, Kestrel, Sinistea Antique, Sliver #3, SCIZORITE!) ----
    E = m.events
    for ex in (15, 16, 17):
        E.append({'type': 'exit', 'name': f'Exit to Gravenmoor {ex}', 'at': [ex, 25],
                  'link': 'GRAV_VANE', 'arrive': [16, 24, 'up']})

    # KESTREL AT ENTRANCE FOYER (Intro + Chronological Guide + 11:40 Hall Finale -> V136 = 4, S178 = true!)
    kestrel_ruby = (
        f'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        f'if $game_variables[{V_CH15_STEP}].to_i >= 4\n'
        '  pbMessage(_INTL("(Only dust hangs in the entrance hall now. Kestrel is already waiting at the Cathedral altar.)"))\n'
        'elsif vstep == 0\n'
        '  pbMessage(_INTL("(Kestrel stands in the entrance hall in his sponsor jacket, the brass Gauntlet on his left arm, staring up the stairs. He doesn\'t turn round.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: Go away."))\n'
        '  pbMessage(_INTL("(He doesn\'t move. Neither do you.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: Fine. Don\'t touch anything."))\n'
        '  pbMessage(_INTL("(The hall grandfather clock is stopped at 11:40. Faint clock-chimes whisper through the house — beginning in the West Parlour at 11:00.)"))\n'
        'elsif vstep == 1\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: ...Upstairs next. The Nursery clock stopped at 11:10."))\n'
        'elsif vstep == 2\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: East through the upstairs arch. Mother\'s Study — 11:25."))\n'
        'elsif vstep == 3\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: Down the servants\' back stair to the east gallery. 11:35."))\n'
        'else\n'
        '  # 5. HALL 11:40 FINALE!\n'
        '  pbSEPlay("Battle damage super", 90, 75) rescue nil\n'
        '  pfm_shake(5, 10, 14) if defined?(pfm_shake)\n'
        '  pbMessage(_INTL("(11:40. The front door bangs violently open. Cold moor fog rolls across the parquet. Nobody comes through it. The grandfather clock pendulum shudders — and stops dead.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel (very quietly): She never came back. They said she was at the Festival. They said she did a terrible thing. Then they sold the horses."))\n'
        '  pbMessage(_INTL("(Kestrel walks to the front door without looking at you.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,neutral]Kestrel: Voss says it\'s all in the Cathedral. The whole night. Recorded. And I\'ve got a glove that can play it back."))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel: Go and get your badge. I\'ll be waiting at the altar. You\'re going to watch it with me."))\n'
        f'  $game_variables[{V_CH15_STEP}] = 4 if $game_variables[{V_CH15_STEP}].to_i < 4\n'
        f'  $game_switches[{S_VANE_DONE}] = true\n'
        '  pfm_quest_done(:ch15_vane_hall) if defined?(pfm_quest_done)\n'
        '  pbMessage(_INTL("(The Hollow Cathedral — Gravenmoor Gym 14 — is now open!)"))\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Kestrel in Vane Hall',
        'at': [16, 20],
        'pages': [
            {
                'graphic': {'sprite': 'KESTREL', 'dir': 'up'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': kestrel_ruby}],
            },
            {'cond': {'var': [V_CH15_STEP, 4]}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # 1. PARLOUR ECHO (11:00) — Grandmother laughing at cards
    parlour_ruby = (
        'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        'pbSEPlay("Anim/HealBell", 70, 95) rescue nil\n'
        'pbMessage(_INTL("(11:00 — THE PARLOUR. A grey echo of a younger woman laughs warmly over a spread of playing cards beside the cold grate.)"))\n'
        'pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel (from the archway): ...She laughed. I forgot she did that."))\n'
        'if vstep < 1\n'
        '  pfm_set(:vane_step, 1) if defined?(pfm_set)\n'
        '  pbMessage(_INTL("(Up the central staircase, a clock hand clicks forward to 11:10 in the Nursery.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Echo 1: Parlour (11:00)',
        'at': [6, 19],
        'pages': [{
            'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'left', 'opacity': 165},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': parlour_ruby}],
        }],
    })

    # 2. NURSERY ECHO (11:10) — Morwen reading ferryman story to 6-year-old Kestrel
    nursery_ruby = (
        'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        'if vstep < 1\n'
        '  pbMessage(_INTL("(The nursery clock hands stand still at 11:10, waiting for the earlier echo in the West Parlour at 11:00.)"))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 70, 100) rescue nil\n'
        '  pbMessage(_INTL("(11:10 — THE NURSERY. Morwen Vane sits in the rocking chair, reading aloud to a six-year-old boy in a nightshirt: a story about a gentle ferryman carrying lanterns across black water.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,panic]Kestrel (stopping dead in the doorway): That\'s my room. That\'s — don\'t touch that."))\n'
        '  if vstep < 2\n'
        '    pfm_set(:vane_step, 2) if defined?(pfm_set)\n'
        '    pbMessage(_INTL("(Through the east archway, a pen scratches softly in the Study — 11:25.)"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Echo 2: Nursery Morwen (11:10)',
        'at': [16, 7],
        'pages': [{
            'graphic': {'sprite': 'MORWEN', 'dir': 'left', 'opacity': 165},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': nursery_ruby}],
        }],
    })

    # MODEL FERRY ON NURSERY WINDOWSILL -> GLASSFALL SLIVER #3 (takeable ONLY after Kestrel leaves the room!)
    sliver_ruby = (
        f'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        f'if $game_variables[{V_CH15_STEP}].to_i < 4 && vstep < 3\n'
        '  pbMessage(_INTL("(A hand-carved wooden model ferry sits on the windowsill. Something pale and glass-sharp glints behind its little tin lamp.)"))\n'
        '  pbMessage(_INTL("\\\\pf[KESTREL,angry]Kestrel (sharply): I said don\'t touch that."))\n'
        'elsif !$game_self_switches[[383, @event_id, "A"]]\n'
        '  pbMessage(_INTL("(Kestrel has left the nursery. Behind the little carved model ferry on the windowsill rests a pale splinter of colourless glass.)"))\n'
        '  pfm_item(:GLASSFALL_SLIVER, 1, "Glassfall Sliver") if defined?(pfm_item)\n'
        '  pfm_add(:glassfall_slivers, 1) if defined?(pfm_add)\n'
        '  $game_self_switches[[383, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  pbMessage(_INTL("(The little carved model ferry rests peacefully on the windowsill, its mast tilted toward the mist.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Nursery Model Ferry (Sliver #3)',
        'at': [18, 6],
        'pages': [{
            'trigger': 'action',
            'commands': [{'script': sliver_ruby}],
        }],
    })

    # 3. STUDY ECHO (11:25) — Morwen sealing "Kestrel, when he's ready"
    study_ruby = (
        'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        'if vstep < 2\n'
        '  pbMessage(_INTL("(The study clock holds at 11:25. Walk the Parlour (11:00) and Nursery (11:10) first so the night unfolds in order.)"))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 70, 105) rescue nil\n'
        '  pbMessage(_INTL("(11:25 — THE STUDY. Morwen sits at the mahogany desk, writing a letter, crying without making a sound. She presses wax over the fold and writes on the front: \'Kestrel, when he\'s ready.\')"))\n'
        '  pbMessage(_INTL("(Kestrel takes one quick step toward the desk — and the echo vanishes into dust.)"))\n'
        '  if vstep < 3\n'
        '    pfm_set(:vane_step, 3) if defined?(pfm_set)\n'
        '    pbMessage(_INTL("(Down the servants\' back stair to the south, hurried footsteps echo — 11:35.)"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Echo 3: Study Morwen (11:25)',
        'at': [26, 9],
        'pages': [{
            'graphic': {'sprite': 'MORWEN', 'dir': 'up', 'opacity': 165},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': study_ruby}],
        }],
    })

    # 4. SERVANTS' STAIR ECHO (11:35) — Maid at window + "Then lock the doors."
    servants_ruby = (
        'vstep = (defined?(pfm_get) ? pfm_get(:vane_step).to_i : 0)\n'
        'if vstep < 3\n'
        '  pbMessage(_INTL("(The gallery clock points to 11:35. Complete the earlier echoes in order: 11:00 Parlour -> 11:10 Nursery -> 11:25 Study.)"))\n'
        'else\n'
        '  pbSEPlay("Anim/HealBell", 70, 90) rescue nil\n'
        '  pbMessage(_INTL("(11:35 — THE SERVANTS\' STAIR. A maid\'s echo presses her palms against the tall pane: \'The Warden\'s not back yet. Ma\'am, the Warden\'s not back yet.\')"))\n'
        '  pbMessage(_INTL("(From the darkened landing above, an old woman\'s sharp voice answers: \'Then lock the doors.\')"))\n'
        '  if vstep < 4\n'
        '    pfm_set(:vane_step, 4) if defined?(pfm_set)\n'
        '    pbMessage(_INTL("(In the central Entrance Hall, the great grandfather clock groans toward 11:40. Return to Kestrel in the hall.)"))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Echo 4: Servants Stair Maid (11:35)',
        'at': [29, 16],
        'pages': [{
            'graphic': {'sprite': 'pf_reflection_shade', 'dir': 'up', 'opacity': 165},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': servants_ruby}],
        }],
    })

    # MUSIC ROOM: WARM TEACUP -> STATIC SINISTEA (ANTIQUE FORM) LV 64 ("V.H. AF 211")!
    sinistea_ruby = (
        'if !$game_self_switches[[383, @event_id, "A"]]\n'
        '  pbMessage(_INTL("(A silver tea service rests beside the dust-sheeted grand piano. One porcelain cup is still warm. Stamped beneath the saucer rim: \'V.H. AF 211.\')"))\n'
        '  if pbConfirmMessage(_INTL("Lift the warm Antique teacup?"))\n'
        '    Pokemon.play_cry(:SINISTEA, 1, 90, 100) rescue nil\n'
        '    pbMessage(_INTL("A swirl of violet tea rises out of the Antique cup — a wild Sinistea attacks!"))\n'
        '    EventHandlers.add(:on_wild_pokemon_created, :pf_vane_sinistea_antique, proc { |pkmn|\n'
        '      if $game_temp && $game_temp.instance_variable_get(:@pf_vane_antique) && pkmn.isSpecies?(:SINISTEA)\n'
        '        pkmn.form = 1\n'
        '        pkmn.calc_stats\n'
        '        $game_temp.instance_variable_set(:@pf_vane_antique, false)\n'
        '      end\n'
        '    })\n'
        '    $game_temp.instance_variable_set(:@pf_vane_antique, true) if $game_temp\n'
        '    setBattleRule("field", :HOLLOW_CATHEDRAL)\n'
        '    WildBattle.start(:SINISTEA, 64)\n'
        '    $game_temp.instance_variable_set(:@pf_vane_antique, false) if $game_temp\n'
        '    $game_self_switches[[383, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("(The silver saucer bearing the \'V.H. AF 211\' authenticity mark now sits cool and quiet beside the piano.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warm Teacup (Sinistea Antique)',
        'at': [7, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': sinistea_ruby}]}],
    })

    # MUSIC ROOM CELLAR NOOK: OLD OAK DOOR FOR AN_ALDOUS_DOOR
    old_door_ruby = (
        'if (defined?(pfm?) && pfm?(:an_aldous_done))\n'
        '  pbMessage(_INTL("(An empty patch of floor where the old oak cottage door used to lean.)"))\n'
        'elsif (defined?(pfm?) && pfm?(:an_aldous_door_item))\n'
        '  pbMessage(_INTL("(You already took the old AF 211 oak door for Aldous.)"))\n'
        'elsif (defined?(pfm?) && pfm?(:an_aldous_started))\n'
        '  pbMessage(_INTL("(Leaning behind the music room bookshelves is a weathered AF 211 oak cottage door with brass hinges — matching the lane where Aldous still waves!)"))\n'
        '  pfm_item(:ALDOUS_OLD_DOOR, 1, "Old Oak Door") if defined?(pfm_item)\n'
        '  pfm_set(:an_aldous_door_item) if defined?(pfm_set)\n'
        'else\n'
        '  pbMessage(_INTL("(An unhung weathered oak cottage door from AF 211 leans quietly against the wainscot.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Old Oak Cellar Door (AN_ALDOUS_DOOR)',
        'at': [3, 10],
        'pages': [{'trigger': 'action', 'commands': [{'script': old_door_ruby}]}],
    })

    # MORWEN VANE'S TROPHY CASE -> LIVE SCIZORITE MEGA STONE HOOK (design/TRIAL_EVENTS.yaml:424)!
    scizorite_ruby = (
        'if $player && $player.badge_count >= 13\n'
        '  got = if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:SCIZORITE, "A red stone on a velvet stand. The card under it is in steady charcoal: FOR YSOLDE, WHEN THE CANDLES HOLD. - A.G.")\n'
        '  else\n'
        '    pbMessage(_INTL("A red stone on a velvet stand. The card under it is in steady charcoal: FOR YSOLDE, WHEN THE CANDLES HOLD. - A.G."))\n'
        '    pbReceiveItem(:SCIZORITE)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[383, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Althea Greaves\'s velvet trophy stand holds a gleaming crimson Mega Stone. The card reads: \'FOR YSOLDE, WHEN THE CANDLES HOLD. - A.G.\' (Requires 13 Badges.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Mega Stone: SCIZORITE',
        'at': [27, 18],
        'pages': [
            {
                'graphic': {'sprite': 'Object ball', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': scizorite_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Solid Clocks & Trophy Case Signs (ALL on solid bases -> 0 over_trigger!)
    E.append(_sign('Hall Grandfather Clock (11:40)', (18, 15),
                   "VANE HALL GRANDFATHER CLOCK — Stopped dead at 11:40 on the night of the AF 290 Festival."))
    E.append(_sign('Parlour Clock (11:00)', (6, 17),
                   "PARLOUR CLOCK — Its brass hands point to 11:00."))
    E.append(_sign('Nursery Clock (11:10)', (12, 6),
                   "NURSERY CLOCK — Its painted wooden hands point to 11:10."))
    E.append(_sign('Study Clock (11:25)', (24, 6),
                   "STUDY CLOCK — Its pendulum hangs frozen at 11:25."))
    E.append(_sign('Servants Gallery Clock (11:35)', (24, 16),
                   "SERVANTS' GALLERY CLOCK — Stopped at 11:35."))
    E.append(_sign('Morwen Vane Trophy Case', (26, 17),
                   "ALTHEA GREAVES'S TROPHY CASE — Ribboned medals from the Crownhaven Festival and a velvet stand etched with Ysolde's first candle-mark."))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E] + [(16, 24), (16, 10), (26, 10), (6, 14), (22, 20)]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 383 Vane Hall')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(16, 24), label='Map 383 Vane Hall',
        exit_row=25, must_be_clear=[(16, 24)],
    )

    spec = {
        'id': 383,
        'name': 'Vane Hall',
        'parent': 380,
        'bgm': 'Radio - Lullaby',
        'field': 'HOLLOW_CATHEDRAL',
        'map_audio': {'bgm': 'Dungeon - Manor', 'bgs': ''},
        'tone': [-24, -26, 12, 28],
        'metadata': {
            'ShowArea': True,
            'MapPosition': GRAV_POS,
            'SnapEdges': True,
            'BattleBack': 'indoor1',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(383, Lr, spec, '383_vane_hall.yaml',
                '# GENERATED by mapgen/layouts/gravenmoor_town.py (Batch 4B): Vane Hall.\n')
    return Lr


# =================================================================================================
# 5. MAP 384 — LANTERN HOSPICE (25x17, TS 59 PF Rejuv Manor, SnapEdges: True, :HOLLOW_CATHEDRAL)
# =================================================================================================
def build_384():
    W, H = 25, 17
    m = GothicManor(W, H, seed=384, tid=TID_MANOR)
    R_ = m.room_box

    # ---- 1. Quiet Candlelit Ward + East Hospice Archive Wing ----
    # Main Candlelit Hospice Ward (x=3..16, y=3..14)
    R_(3, 3, 16, 14, FLOOR, 'F', 'H')
    # East Hospice Archive & Ysolde's Reading Corner (x=17..22, y=5..13)
    R_(17, 5, 22, 13, FLOOR, 'H', 'N')
    # South 3-wide Entry Vestibule (x=10..14, y=14..15 -> exits (11..13, 15))
    m.box(10, 14, 14, 15, FLOOR)
    m.mass_at([(10, 15), (14, 15), (3, 14), (22, 13)])
    m.plan_cliffs(rows=3)

    # ---- 2. Warm Slate/Walnut Floors, Hospice Cots, Lit Hearth & Archive Bookcases ----
    m.floor_zone(3, 5, 16, 14, 'walnut')
    m.floor_zone(17, 7, 22, 13, 'mahogany')
    m.rug('B', 11, 8, 13, 15, medallion=False)
    m.rug('G', 18, 9, 21, 12, medallion=False)

    # Warm Lit Hearth & Stained Windows along North Wall
    m.on('mn_fire_lit', 8, 4)                       # Warm crackling hearth (8..10, 4..5)
    for wx, wy in ((5, 3), (13, 3), (19, 5), (21, 5)):
        m.on('mn_window', wx, wy)
    for sx, sy in ((4, 4), (7, 4), (11, 4), (15, 4), (18, 6), (22, 6)):
        m.late.append((2, sx, sy, P1('mn_sconce')))

    # Rows of Quiet Hospice Cots (west ward: sofas/divans + bedside candle tables!)
    for cy in (7, 10):
        m.on('mn_sofaG', 4, cy)                     # Cot 1 & 2 (x=4..5)
        m.late.append((1, 6, cy, P1('mn_table_s')))
        m.late.append((2, 6, cy, P1('mn_dt_cand')))
    m.on('mn_sofa', 4, 13)                          # Empty cot at (4..5, 13) beside Pikachu-shaped rag doll (MIMIKIUMZ)!
    m.on('mn_sofaG', 13, 7)                         # North-East ward cot (13..14, 7)
    m.late.append((1, 15, 7, P1('mn_table_s')))
    m.late.append((2, 15, 7, P1('mn_dt_cand')))

    # Candlelight & Hospice Archive Wing
    m.on('mn_candelabra', 7, 6)
    m.on('mn_candelabra', 12, 6)
    m.on('mn_candelabra', 17, 12)
    m.on('mn_books2', 18, 7)
    m.on('mn_books2', 20, 7)
    m.on('mn_console', 19, 10)                      # Hospice Archive Desk (AF 211 Town Plan!) at (19..20, 10)
    m.late.append((1, 18, 10, P1('mn_chair_right')))
    m.stamps.append(('mn_chandelier', 9, 9))
    m.stamps.append(('cv_shaft', 5, 5))
    m.stamps.append(('cv_shaft', 13, 5))

    # ---- 3. Events (Ysolde Hangout, Archive AF 211 Plan, Live MIMIKIUMZ Hook, Lantern-Priests!) ----
    E = m.events
    for ex in (11, 12, 13):
        E.append({'type': 'exit', 'name': f'Exit to Gravenmoor {ex}', 'at': [ex, 15],
                  'link': 'GRAV_HOSPICE', 'arrive': [12, 14, 'up']})

    # YSOLDE HANGOUT AT LANTERN HOSPICE (V136 >= 3, quiet readings to sleeping patients!)
    ysolde_hospice_ruby = (
        f'step = $game_variables[{V_CH15_STEP}].to_i\n'
        'if step == 5 || step == 6\n'
        '  pbMessage(_INTL("(Ysolde\'s lantern chair stands empty — she hurried back into the Hollow Cathedral\'s Living Nave.)"))\n'
        'else\n'
        '  v = (defined?(pfm_add) ? pfm_add(:ysolde_hospice_visit, 1) : 1)\n'
        '  pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Quietly, please. I read to them every afternoon. Most can\'t hear me while the sun\'s up — late at night they become echoes for an hour, and then they can."))\n'
        '  case v % 3\n'
        '  when 1\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,sad]Ysolde: Morwen spent her last winter in that corner bed. She refused to let anyone close the shutters. She said she wanted to see the ferry lamp if the fog ever broke."))\n'
        '  when 2\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,neutral]Ysolde: Tonight\'s chapter is an old Ebbmouth harbour chronicle. The patients from the coast always rest easier when a book mentions salt water."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[YSOLDE,happy]Ysolde: Sit a moment if you like. Even Wardens need a room where nobody is asking them to hold up a Plate."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Ysolde at Lantern Hospice',
        'at': [15, 11],
        'pages': [{
            'graphic': {'sprite': 'YSOLDE', 'dir': 'left'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': ysolde_hospice_ruby}],
        }],
    })

    # HOSPICE ARCHIVE DESK — AF 211 TOWN PLAN (AN_ALDOUS_DOOR!)
    archive_ruby = (
        'pbMessage(_INTL("HOSPICE PARISH ARCHIVE — \'Gravenmoor Town Plan, AF 211.\'"))\n'
        'pbMessage(_INTL("Marked in careful iron-gall ink along the central lane: \'Aldous\'s cottage porch — flush against the eastern granite wall, three paces north of the barrow turn.\'"))\n'
        'if (defined?(pfm?) && pfm?(:an_aldous_started) && !pfm?(:an_aldous_plan))\n'
        '  pfm_set(:an_aldous_plan) if defined?(pfm_set)\n'
        '  pbSEPlay("Mining reveal", 75, 105) rescue nil\n'
        '  pbMessage(_INTL("(You note the exact position of Aldous\'s old doorway! Now check Vane Hall\'s music room for the spare AF 211 oak door.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Hospice Archive Desk (AF 211 Plan)',
        'at': [19, 10],
        'pages': [{'trigger': 'action', 'commands': [{'script': archive_ruby}]}],
    })
    E.append({
        'type': 'event',
        'name': 'Hospice Archive Desk East',
        'at': [20, 10],
        'pages': [{'trigger': 'action', 'commands': [{'script': archive_ruby}]}],
    })

    # LIVE MIMIKIUMZ Z-CRYSTAL HOOK (design/TRIAL_EVENTS.yaml:429 — badges >= 13, bag-full-safe!)
    mimikiumz_ruby = (
        'if $player && $player.badge_count >= 13\n'
        '  got = if defined?(pf_z_crystal)\n'
        '    pf_z_crystal(:MIMIKIUMZ, "Sewn into the belly of the rag doll, where its heart would be: a sliver of glass.")\n'
        '  else\n'
        '    pbMessage(_INTL("Sewn into the belly of the rag doll, where its heart would be: a sliver of glass."))\n'
        '    pbReceiveItem(:MIMIKIUMZ)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[384, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("A worn Pikachu-shaped rag doll rests beside an empty cot. Something warm and crystalline glints inside its stitching. (Requires 13 Badges.)"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Z-Crystal: MIMIKIUMZ',
        'at': [6, 13],
        'pages': [
            {
                'graphic': {'sprite': 'Object ball', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': mimikiumz_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Hospice Caregivers & Patient Lore (referencing Morwen's Grave in the Barrows below!)
    E.append(_make_npc('Hospice Lantern-Sister', (8, 8), 'trainer_CHANNELER', 'down', [
        "Lantern-Sister: Antumbra sends its dying here so they can be close to the Glass when the final bell rings.",
        "Lantern-Sister: Just below our south wall lie the Hospice barrows — Warden Althea Greaves's plain stone rests down there among the kelp-flowers.",
    ]))
    E.append(_make_npc('Hospice Archivist', (21, 11), 'NPC 18', 'left', [
        "Archivist: We keep parish rolls back to AF 102 on this desk, including the AF 211 Gravenmoor town plan.",
        "Archivist: Whenever an echo forgets where its doorway stood, the old maps remember.",
    ]))
    E.append(_make_npc('Hospice Litwick', (10, 6), 'Followers/LITWICK', 'down', [
        "Litwick sits respectfully beside the hospice hearth, keeping its pale violet flame tucked low so the ward stays warm.",
    ]))

    E.append(_sign('Hospice Hearth Plaque', (9, 5),
                   "LANTERN HOSPICE — 'Keep the lamp trimmed until morning. No one crosses the moor alone.'"))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E] + [(12, 14), (7, 13), (18, 11)]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 384 Lantern Hospice')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 14), label='Map 384 Lantern Hospice',
        exit_row=15, must_be_clear=[(12, 14)],
    )

    spec = {
        'id': 384,
        'name': 'Lantern Hospice',
        'parent': 380,
        'bgm': 'Radio - Lullaby',
        'field': 'HOLLOW_CATHEDRAL',
        'map_audio': {'bgm': 'Mood - Farewell', 'bgs': ''},
        'tone': [-14, -18, 10, 14],
        'metadata': {
            'ShowArea': True,
            'MapPosition': GRAV_POS,
            'SnapEdges': True,
            'BattleBack': 'indoor1',
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(384, Lr, spec, '384_lantern_hospice.yaml',
                '# GENERATED by mapgen/layouts/gravenmoor_town.py (Batch 4B): Lantern Hospice.\n')
    return Lr


def main():
    build_380()
    build_381()
    build_382()
    build_383()
    build_384()
    print('ALL 5 GRAVENMOOR TOWN & INTERIOR MAPS (380, 381, 382, 383, 384) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
