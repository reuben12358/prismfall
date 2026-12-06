#!/usr/bin/env python3
"""layouts/lucent_town.py — Act 3 Batch 3K: Lucent City, Athenaeum, Speculum & Palace Gate (8 Maps: 340..347):

  - 340 Lucent - Athenaeum Quarter          (46x44, TS 60 PF Rejuv Lumen, Outdoor, :MINDSCAPE, rubric: true)
      Grand white-marble scholar capital of Antumbra beneath the upside-down Speculum:
      * North-Center Elevated Grand Athenaeum Facade (lb_council -> LUC_ATHENAEUM -> 344) with marble
        steps, broken-glass Dawn Secret Articles autorun (V134 == 9 -> 10, V101=4, V102=14, SECRET_ARTICLES),
        and Seismograph Scholar reactive to S137 CH13_FAULT.
      * North-East Athenaeum Mind Hall / Lucent Gym (lb_gate) at EXACT LOCKED (35, 16) -> 350 (10, 15, up)
        with clear passable arrival at (35, 17) facing down!
      * North-West Mirror-Arch Ascent Portal (lm_core + crystal pillars) at (5..6, 10) -> 346 (22, 39, up),
        return landing (6, 11, down).
      * Central Reflecting Pool Plaza (lm_fountain + asymmetric Still water basins + lm_sun brass astrolabe),
        Lucent Pokémon Center (lb_pc -> LUC_PC -> 341, HealingSpot [340, 10, 22]), Lucent Mart (cv_mart ->
        LUC_MART -> 342), West Widdershins Walk Gate (0, 23..25 -> guarded 755), East Tribunal Avenue
        (45, 23..25 -> 343 [1, 17, right]), and SE Shattered Sky hook (S137 -> guarded 748).
  - 341 Lucent Pokémon Center               (15x11, TS 34 Prismfall Interior, :NONE — Gold Standard 301/321)
      Pure black void 5437, 7-tile verified 0x8f U-counter, Nurse + Healing balls + PC + Town Map size(2,1),
      Accord Broadcast CRT screen (dynamic V134 >= 8 / S137), Wardens' Circular easel (Ch13 Juno & Kaito note),
      Guest Rest Alcove sleep-trigger hook for V134 == 7, Antumbra scholar & coachman NPCs, 3-wide exit <-> 340.
  - 342 Lucent Mart                         (12x10, TS 34 Prismfall Interior, :NONE — Gold Standard 302/322)
      Pure black void 5437, 5-tile verified 0x8f L-counter, late-Act-3 Lucent stock (Dusk/Repeat/Timer/Quick
      Balls, Hyper/Max Potions, Full Restore, Full Heal, Revive), Antumbra shopper NPC, 2x2 doormat <-> 340.
  - 343 Lucent - Tribunal Ward              (44x34, TS 60 PF Rejuv Lumen, Outdoor, :MINDSCAPE, rubric: true)
      Formal judicial square east of 340 (0, 16..18 <-> 340 [44, 24, left]):
      * Glass Court Rotunda (lb_lab cyan glass dome flanked by Chancery & Synod wings), grand judicial steps,
        and dynamic Court Doors event.
      * Accord Mandate / Broadcast Screens (both halves interactive: Director Voss's V134 >= 8 statement &
        post-Fault S137 emergency bulletin!).
      * Full Tribunal Crowds: Pamphlet Hawker ("ROWAN: MONSTER OR MARTYR?"), Accord Guard ("Won by two"),
        Court Clerk, Kings' Observers, Meridian Lawyer, Press Reporter, Hierophant Chorister, Wardens' Coaches.
  - 344 Lucent Athenaeum - Great Reading Hall (41x27, TS 59 PF Rejuv Manor, Interior, :MINDSCAPE)
      Cathedral of books with ivory marble elevated reading dais, dark mahogany stacks with ladders & brass
      orreries, twin chandeliers, stained-glass oculus, and serene East Cloister Reflecting Alcove!
      * Provost Ilsa Marr (ILSA.png) at central reading desk: canonical "Thinking Loudly" 3-option comedy
        scene (V134 < 4 -> 4, opens Gym 12), post-Gym Mindscape seal scene (V134 == 5 -> 6, :ch13_remember,
        S135), and quiet post-Mindscape / dawn dialogue.
      * East Cloister Reflecting Alcove: Juno & Ralts "Veil" scene (V134 == 6 -> 7), Kaito's :ch13_kaito
        colonnade choice, Vesper (live pf_trial_talk(:VESPER_LUCENT) + optional Ch13 Octave double battle!).
      * NW Undercroft Archive Stair (6, 7) -> 345 Sealed Stacks (17, 27, up), guarded by Undercroft Jailer
        (accepts WICK'S LETTER if carried!).
  - 345 Lucent Athenaeum - Sealed Stacks    (35x31, TS 59 PF Rejuv Manor, Dungeon Interior, :MINDSCAPE)
      Vaulted subterranean archive crypt beneath 344 (16..18, 28 -> 344 [6, 8, down]):
      * Canonical trainer [SUPERNERD, Lorimer] (pbs/trainers.txt:24305), Concordance Original glass vitrine,
        Secret Articles stone plaque, Unread Shelf with live ALAKAZITE mega stone hook (12+ badges),
        SPELLTAG / TWISTEDSPOON / EXPCANDYL pickups, hidden STARPIECE, and floating Sinistea companion.
  - 346 The Speculum - Mirror City          (46x44, TS 60 PF Rejuv Lumen, Outdoor, :INVERSE, rubric: true)
      Surreal upside-down reflection of Lucent hanging in the mirror-sky (:INVERSE field):
      * Silver-slate & basalt sky-terraces, crystalline reflecting pools, glowing violet/blue crystals &
        dream-trees, asymmetric cracked-glass promontories (mirror < 12%), Three Panes of the Speculum,
        live Lector Saffi (pf_trial_talk(:SAFFI_SPECULUM)), Third Pane (pf_trial_talk(:THIRD_PANE)),
        Antumbra Trials Board, postgame Dask & Ilsa hook, eerie lagging reflection NPCs & six-wings lore.
      * South Mirror-Arch (21..23, 40) -> 340 (6, 11, down); North Mirror-Gate Avenue (21..23, 0) -> 347 (18, 26, up).
  - 347 Palace of Glass - Gate of Veils     (36x28, TS 60 PF Rejuv Lumen, Outdoor, :INVERSE, rubric: true)
      Monumental mirrored gatehouse plaza leading into Archseer Imre Dask's Palace of Glass:
      * EXACT LOCKED WARP: Grand Palace Gatehouse Door (lb_council) at (18, 9) -> 348 (2, 8, right),
        clear passable arrival at (18, 10, down).
      * EXACT LOCKED WARP: East Courtyard Crypt Pavilion (lb_lab) at (28, 18) -> 355 (16, 28, up),
        clear passable arrival at (28, 19, down).
      * South Gate Avenue (17..19, 27) -> 346 (22, 1, down).
      * Veiled Synod Sentries, Archseer Dask's Reflection, reflecting cloister basin, Proclamation Tablet.

Run:
    /usr/bin/python3 -I mapgen/layouts/lucent_town.py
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

import lumenkit as LK
from lumenkit import City, sz
from cavekit import Cave, FLOOR, TER, MASS
import cavekit as CK
from manor import Manor
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from terrain import NB2AUTO
from interiorkit import TF

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID_OUT = 60        # PF Rejuv Lumen: ivory marble, glass domes, reflecting pools, crystals, mirror void
TID_MANOR = 59      # PF Rejuv Manor: cathedral library, mahogany bookcases, vitrines, orreries, crypt vaults
TID_INT = 34        # Prismfall Interior: certified Gold Standard Poké Center & Mart
VOID34 = 5437

LUC_POS = [0, 28, 16]
LUC_HEAL_SPOT = [340, 10, 22]   # Walkable marble porch tile directly south of lb_pc door (10, 21) on 340!

# Canonical Story Flag IDs (design/FLAGS.md)
V_STORY_ACT = 101
V_STORY_CHAPTER = 102
V_CH13_STEP = 134
S_CH13_MINDSCAPE = 135
S_CH13_TRIBUNAL = 136
S_CH13_FAULT = 137


# =================================================================================================
# Shared Palace Interior Class (TS 59 — Ivory Marble, Walnut Parquet, Gold-Cyan Inlays, Rugs)
# =================================================================================================
class AthenaeumHall(Manor):
    """Extended Manor builder for TS 59 cathedral library & vaulted archive crypts."""

    def __init__(self, W, H, seed, tid=TID_MANOR, pool='Cave Pool'):
        Cave.__init__(self, W, H, 'F', seed, pool=pool, tid=tid)
        self.kit = {'default': 'cvF', TER: 'cvB'}
        self.STAIRS = tuple(P1('mn_stair_' + k) for k in 'lmr')
        self.rooms = []
        self.late = []
        self.floor_overrides = []
        self.inlay_boxes = []

    def marble_floor(self, x0, y0, x1, y1, style='plaza'):
        self.floor_overrides.append((x0, y0, x1, y1, style))

    def marble_inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def _apply_custom_floors(self):
        L = self.L
        plaza = [P1('lm_plaza0'), P1('lm_plaza1')]
        pave = [P1('lm_pave%d' % i) for i in range(8)]
        low = [P1('lm_low%d' % i) for i in range(4)]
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
                        L[0, y, x] = P1('H_f%d' % ((x + y) % 2))
                    elif style == 'mahogany':
                        L[0, y, x] = P1('N_f%d' % ((x + y) % 2))
                    elif style == 'slate':
                        L[0, y, x] = P1('Q_f%d' % ((x + y) % 2))
        for x0, y0, x1, y1 in self.inlay_boxes:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if not (0 <= x < self.W and 0 <= y < self.H):
                        continue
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
        return self.L


# =================================================================================================
# Shared Event, Tile, Autotile, Ruby Syntax, Rubric & Strict Reachability Helpers
# =================================================================================================
def _guarded_transfer(map_id, tx, ty, direction, blocked_text, pre_check_ruby=None, se='Door enter'):
    """Guarded transfer for cross-batch / unbuilt destinations (0 build warnings, works live when present)."""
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


def _make_npc(name, at, sprite, d, lines, move='fixed'):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': move,
            'commands': list(lines),
        }],
    }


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


def _paint_sunburst(m, sx, sy):
    sun_L = STAMPS['lm_sun']['layers'][0]
    for dy in range(5):
        for dx in range(5):
            xx, yy = sx + dx, sy + dy
            if m.inb(xx, yy) and not m.cliff[yy, xx]:
                m.L[0, yy, xx] = sun_L[dy][dx]
                m.L[1, yy, xx] = 0


def _dress_mirror_void(m, seed=1, density_l1=0.22, density_l2=0.46):
    """Dress Antumbra mirror-fog abyss ('x') with shimmering reflected sky-city lights (lm_nadir0..2)."""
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
    """Add subtle specular mirror glints across Still water basins (boosts L3 & kills bare water 3x3!)."""
    rng = random.Random(seed * 53 + 17)
    glints = [P1('hb_glint%d' % i) for i in range(4)]
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] == 'w' and int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0:
                if rng.random() < 0.34:
                    m.L[1, y, x] = glints[(x * 3 + y * 7 + seed) % len(glints)]
                elif rng.random() < 0.25:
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


def _dress_roofs_out(m, seed=1):
    rng = random.Random(m.seed * 29 + seed)
    for y in range(m.H):
        for x in range(m.W):
            if m.cls[y, x] == 'f' and m.L[1, y, x] == 0 and rng.random() < 0.10:
                m.L[1, y, x] = P1('lm_grate_off')


def _scatter_wear_out(m, n_per_100=18, on='pq', seed=0, kinds=(1,)):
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
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake (use pfm_shake)!'
        for line in sc.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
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
    assert not ice_hits, f'{label}: unintended tag==12 slippery ice tiles: {ice_hits[:5]}'

    # ZERO detached pf_glow tiles; ZERO outdoor cv_shaft tiles!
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

    # Verify all locked arrival tiles are strictly passable, tag==0, and completely free of events!
    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: locked arrival tile {(ax, ay)} is NOT passable!'
        assert (ax, ay) not in ev_by_xy, f'{label}: locked arrival tile {(ax, ay)} has event {ev_by_xy[(ax, ay)].get("name")}!'
        for z in (0, 1, 2):
            t = int(Lr[z, ay, ax])
            if t > 0:
                assert ts['terrain_tags'][t] == 0, f'{label}: locked arrival tile {(ax, ay)} has tag={ts["terrain_tags"][t]}!'

    # Hidden items MUST have L2 == 0; Visible items MUST have hidden=False and be on passable tile!
    for e in events:
        if e.get('type') == 'item':
            ax, ay = int(e['at'][0]), int(e['at'][1])
            assert 'hidden' in e, f'{label}: item at {(ax,ay)} missing explicit hidden=True/False!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax,ay)} covered by L2={Lr[2, ay, ax]}!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax,ay)} on SOLID tile!'

    # ZERO over_trigger? traps (including empty trigger=0 pages on passable tiles that eat Confirm/A!)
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
                            over_traps.append((e.get('name'), (fx, fy), f'page {pg_i} action event w/o solid gfx on passable tile'))
    assert not over_traps, f'{label}: over_trigger? traps detected: {over_traps}'

    # ZERO NPC / Trainer / Sprite event on solid tile!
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
        assert (ax, ay) in seen, f'{label}: locked arrival tile {(ax, ay)} is NOT reachable by BFS!'

    # 100% event reachability!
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
        assert not leaks, f'{label}: unguarded border leaks detected: {leaks}'
    if exit_row is not None:
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pocket(s) on y={exit_row}: {pockets}'

    if tid != TID_INT:
        total_walk = int(ok.sum())
        cut_cnt = total_walk - len(seen)
        cut_pct = (cut_cnt * 100.0 / total_walk) if total_walk else 0.0
        assert cut_pct <= 4.0, f'{label}: {cut_cnt} walkable tiles ({cut_pct:.1f}%) cut off from {start}!'

    _check_ruby_syntax(events, label)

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
    return seen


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
# 1. MAP 340 — LUCENT - ATHENAEUM QUARTER (46x44, TS 60, Outdoor, :MINDSCAPE, rubric: true)
# =================================================================================================
def build_340():
    W, H = 46, 44
    m = City(W, H, 340, base='p')
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Elevated White-Marble Scholar Plateau Over Antumbra's Mirror-Fog Void ----
    m.cls[0:5, :] = 'x'; m.ht[0:5, :] = 0
    m.cls[:, 0:3] = 'x'; m.ht[:, 0:3] = 0
    m.cls[:, 43:46] = 'x'; m.ht[:, 43:46] = 0
    m.cls[41:44, :] = 'x'; m.ht[41:44, :] = 0
    # Stepped NE Mirror-Fog Abyssal Bay behind the Mind Hall Gym (asymmetric skyline + 0 isolated back-alleys!)
    m.cls[5:11, 30:39] = 'x'; m.ht[5:11, 30:39] = 0
    m.cls[5:11, 12:15] = 'x'; m.ht[5:11, 12:15] = 0

    # North-Center Elevated Grand Athenaeum Terrace (ht=3, x=15..29, y=5..12 — tight grand plinth!)
    m.cls[5:13, 15:30] = 'q'; m.ht[5:13, 15:30] = 3
    # Grand 5-wide Marble Athenaeum Steps (x=20..24, y=12..14)
    m.stairs(20, 12, w=5, n=3, kit_rows=3, c='q')
    m.plan_cliffs(rows=3)

    # North-West Mirror-Arch Ascent Promontory (x=3..11, y=5..14, ht=2)
    m.cls[5:15, 3:12] = 'q'; m.ht[5:15, 3:12] = 2
    # West Widdershins Walk Approach Causeway (x=0..4, y=22..26 -> guarded exits at (0, 23..25))
    m.cls[22:27, 0:5] = 'q'; m.ht[22:27, 0:5] = 2
    # East Tribunal Ward Avenue (x=42..45, y=22..26 -> warps at (45, 23..25) -> 343)
    m.cls[22:27, 42:46] = 'q'; m.ht[22:27, 42:46] = 2
    # South Coachway Avenue to 772 Yesterday's Road (x=21..25, y=40..43 -> Ch14 touch strip on (22..24, 39))
    m.cls[40:44, 21:26] = 'q'; m.ht[40:44, 21:26] = 2

    # Central Reflecting Pool Plaza & Marble Promenades
    m.rect(14, 15, 18, 16, 'q')
    m.rect(4, 22, 39, 5, 'q')
    m.rect(18, 31, 10, 9, 'q')
    # Scholar Cloister Ornamental Garden Parterres flanking Central Fountain (replaces raw cut-out black water rectangle!)
    m.rect(16, 20, 3, 2, '.')     # West Ornamental Blossom Parterre (16..18, 20..21)
    m.rect(27, 20, 3, 2, '.')     # East Ornamental Blossom Parterre (27..29, 20..21) — symmetrical framing!
    # Asymmetric Scholar Cloister Garden Parterres (non-symmetric -> low mirror!)
    m.rect(3, 35, 6, 5, '.')      # SW Scholar Birch-Violet Parterre
    m.rect(13, 35, 4, 4, '.')     # South-Central Garden Bed
    m.rect(34, 19, 6, 3, '.')     # East Gym-Side Ornamental Terrace Bed
    m.rect(37, 18, 3, 4, '.')     # Extended 4-row east corner so silver-blue Antumbra tree spawns cleanly!
    m.rect(38, 34, 4, 5, '.')     # SE Observatory Garden Strip

    # ---- 2. Monumental Landmarks, Gym Entrance (LOCKED 35,16!), PC, Mart & Scholar Halls ----
    # Grand Athenaeum Facade (lb_council 12x6 at (16, 6) -> door (22, 11) -> LUC_ATHENAEUM -> 344!)
    m.put('lb_council', 16, 6, link='LUC_ATHENAEUM', dname='Lucent Athenaeum')
    # Lucent Gym — Athenaeum Mind Hall (lb_gate 8x5 at (31, 12) -> LOCKED door (35, 16) -> 350!)
    m.put('lb_gate', 31, 12)      # Custom guarded touch event at EXACT (35, 16); arrival (35, 17, down)!
    # Lucent Pokémon Center (lb_pc 10x6 at (5, 16) -> door (10, 21) -> LUC_PC -> 341!)
    m.put('lb_pc', 5, 16, link='LUC_PC', dname='Lucent Pokémon Center')
    # Lucent Mart (cv_mart 6x6 at (6, 28) -> door (7, 33) -> LUC_MART -> 342!)
    m.put('cv_mart', 6, 28, link='LUC_MART', dname='Lucent Mart')

    # Scholar Quarter & Observatory Buildings (asymmetric skyline; decorative doors sealed with PG.blocker!)
    m.put('lb_t6b', 34, 27)       # x=34..39, y=27..32 -> Scholar Residence (door (37, 32))
    m.put('lb_lab', 27, 33)       # x=27..33, y=33..38 -> Glass-Domed Antumbra Observatory (door (30, 38))
    m.put('lb_t6b', 12, 27)       # x=12..17, y=27..32 -> Archivist Dormitory (door (15, 32))
    m.put('lb_t4a', 39, 6)        # x=39..42, y=6..11  -> NE Fellows' Tower (door (41, 11))

    # NW Mirror-Arch Ascent Portal (lm_core 3x4 at (4, 6) -> glowing mirror arch right above portal (4..6, 10)!)
    _place_arch(m, 'lm_core', 4, 6)
    _place_arch(m, 'nr_col', 3, 8)
    _place_arch(m, 'nr_col', 7, 8)
    _place_arch(m, 'cr_purple_t', 3, 10)
    _place_arch(m, 'cr_blue_t', 8, 9)

    # Central Reflecting Fountain & Brass Orrery Sunburst
    _place_arch(m, 'lm_fountain', 20, 17)     # x=20..25, y=17..21 — crystalline white-and-blue mirror fountain!
    m.put('lm_sun', 20, 31, force=True)       # x=20..24, y=31..35 — brass astrolabe mosaic!

    # Monumental Pillars, Statues & Intact Braziers
    braziers_340 = []
    _place_brazier(m, 17, 11, braziers_340)   # Athenaeum steps west brazier
    _place_brazier(m, 27, 11, braziers_340)   # Athenaeum steps east brazier
    _place_brazier(m, 32, 16, braziers_340)   # Lucent Gym west brazier
    _place_brazier(m, 38, 16, braziers_340)   # Lucent Gym east brazier
    _place_arch(m, 'lm_statue', 16, 14)       # Scholar statue framing Athenaeum grand steps (west)
    _place_arch(m, 'lm_statue', 26, 14)       # Scholar statue framing Athenaeum grand steps (east)
    _place_arch(m, 'lm_pillar', 15, 9)        # Athenaeum dais west shoulder column (fills x=15 cleanly)
    _place_arch(m, 'lm_pillar', 28, 9)        # Athenaeum dais east shoulder column (fills x=28 cleanly)
    _place_arch(m, 'cr_purple_t', 29, 10)     # Crystal accent on east Athenaeum dais shoulder
    _place_arch(m, 'lm_pillar', 19, 12)       # Colonnade flanking grand steps
    _place_arch(m, 'lm_pillar', 25, 12)
    _place_arch(m, 'lm_ring', 9, 6)           # Standing mirror-ring sculpture beside Speculum Arch
    _place_arch(m, 'lm_viewer', 25, 38)       # Brass sky-telescope overlooking the inverted Speculum!

    # ---- 3. Brass-Cyan Inlays & Sealed Mirror-Fog Perimeter ----
    # Route brass-cyan promenade conduits cleanly AROUND lm_fountain (x=19..26, y=16..22) — zero off-center stab through basin!
    inlays = set()
    for x in range(1, 45):
        inlays.add((x, 24))
    for x in range(19, 27):
        inlays.add((x, 16))
        inlays.add((x, 22))
    for y in range(16, 23):
        inlays.add((19, y))
        inlays.add((26, y))
    for y in range(25, 44):
        inlays.add((23, y))
    for x in range(6, 19):
        inlays.add((x, 16))
    for x in range(27, 37):
        inlays.add((x, 16))
    for y in range(11, 16):
        inlays.add((6, y))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'pq' and not m.taken[pt[1], pt[0]]])

    # Seal North rim (y=5), West rim (x=3 except y=23..25), East rim (x=42 except y=23..25), South rim (y=40 except South Coachway x=22..24)
    for rx in range(3, 43):
        if not m.taken[5, rx] and m.cls[5, rx] != 'x' and not m.cliff[5, rx]:
            m.over.append((1, rx, 5, P1('lm_bollard' if rx % 4 == 0 else 'lm_railing_m')))
            m.taken[5, rx] = True
        if rx not in (22, 23, 24) and not m.taken[40, rx] and m.cls[40, rx] != 'x' and not m.cliff[40, rx]:
            m.over.append((1, rx, 40, P1('lm_bollard' if rx in (18, 21, 25, 33) else 'lm_railing_m')))
            m.taken[40, rx] = True
    for ry in range(5, 41):
        if ry not in (23, 24, 25):
            if not m.taken[ry, 3] and m.cls[ry, 3] != 'x' and not m.cliff[ry, 3]:
                m.over.append((1, 3, ry, P1('lm_bollard' if ry in (5, 14, 22, 26, 34, 40) else 'nr_wall_v')))
                m.taken[ry, 3] = True
            if not m.taken[ry, 42] and m.cls[ry, 42] != 'x' and not m.cliff[ry, 42]:
                m.over.append((1, 42, ry, P1('lm_bollard' if ry in (5, 14, 22, 26, 34, 40) else 'nr_wall_v')))
                m.taken[ry, 42] = True
    # Approach corridor cheek rails (West Widdershins Walk, East Tribunal Avenue, South Coachway to 772)
    for rx in (0, 1, 2):
        for ry in (22, 26):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    for rx in (43, 44, 45):
        for ry in (22, 26):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True
    for ry in (41, 42, 43):
        for rx in (21, 25):
            m.over.append((1, rx, ry, P1('nr_wall_v'))); m.taken[ry, rx] = True

    # Solid signposts & plaques directly under sign events (0 over_trigger!)
    _place_arch(m, 'pf_signpost', 18, 14)    # Base (18,15) -> Athenaeum Sign
    _place_arch(m, 'pf_signpost', 33, 17)    # Base (33,18) -> Lucent Gym Sign
    _place_arch(m, 'pf_signpost', 9, 10)     # Base (9,11)  -> Mirror-Arch Portal Sign
    _place_arch(m, 'pf_signpost', 41, 22)    # Base (41,23) -> Tribunal Ward Sign
    _place_arch(m, 'pf_signpost', 4, 22)     # Base (4,23)  -> Widdershins Walk Sign
    _place_arch(m, 'lm_news', 13, 21)        # Base (13,22) -> Lucent City Notice Stele

    # ---- 4. Events (Exact Locked Gym Warp, Speculum Portal, Tribunal Avenue, Dawn Secret Articles!) ----
    E = m.events

    # EXACT LOCKED WARP: Lucent Gym (Athenaeum Mind Hall) at (35, 16) -> 350 (10, 15, up)!
    # Arrival tile on 340 is (35, 17, down) — strictly verified clear!
    gym_pre = (
        f'if $game_variables[{V_CH13_STEP}].to_i < 4\n'
        '  pbMessage(_INTL("Athenaeum Usher: Provost Ilsa Marr asked to see every challenger at her reading desk inside the Great Reading Hall first — mind how loudly you think!"))\n'
        '  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)\n'
        'else\n'
        '__TRANSFER__\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Lucent Gym Door (350)',
        'at': [35, 16],
        'pages': [{
            'trigger': 'touch',
            'through': True,
            'commands': _guarded_transfer(
                350, 10, 15, 'up',
                "Athenaeum Usher: The Mind Hall mirrors are still settling after Provost Ilsa's morning reading. Visit the Great Reading Hall while the reflections align!",
                pre_check_ruby=gym_pre,
            ),
        }],
    })

    # NW Mirror-Arch Ascent Portal -> 346 The Speculum - Mirror City (22, 39, up)
    for px in (4, 5, 6):
        E.append({
            'type': 'warp',
            'name': f'Mirror-Arch Portal to Speculum {px}',
            'at': [px, 10],
            'to': {'map': 346, 'x': 22, 'y': 39, 'dir': 'up'},
            'se': 'Door enter',
        })

    # East Avenue -> 343 Lucent - Tribunal Ward (1, 17, right)
    for wy in (23, 24, 25):
        E.append({
            'type': 'warp',
            'name': f'To Tribunal Ward {wy}',
            'at': [45, wy],
            'to': {'map': 343, 'x': 1, 'y': 17, 'dir': 'right'},
            'se': 'Door enter',
        })

    # West Gate -> Guarded Transfer to 755 Widdershins Walk
    for wy in (23, 24, 25):
        E.append({
            'type': 'event',
            'name': f'Widdershins Walk Gate {wy}',
            'at': [0, wy],
            'pages': [{
                'trigger': 'touch',
                'commands': _guarded_transfer(
                    755, 97, 40, 'left',
                    "Gate Scholar: The shadows along Widdershins Walk are bending back toward the lamps right now. Give the glare off Mirror Mere a moment to settle before walking back west!"
                ),
            }],
        })

    # DAWN SECRET ARTICLES AUTORUN (Chapter 13 Close / END OF ACT III: V134 == 9 -> 10!)
    # Placed in impassable void corner (0, 0) with trigger='touch' empty pages + else guard -> 0 hijack, 0 softlock!
    dawn_ruby = (
        f'if $game_variables[{V_CH13_STEP}].to_i == 9\n'
        '  pbSEPlay("Mirror Crack", 75, 95)\n'
        '  pbMessage(_INTL("(Dawn. The Athenaeum steps, covered in broken glass. The upside-down city in the sky has a crack across it like a broken plate. Somewhere, a bell that isn\'t ringing for anything.)"))\n'
        '  pbMessage(_INTL("(Ilsa comes down the steps with her earmuffs round her neck and her robes torn at the hem. She holds a thick envelope sealed with the Sovereign\'s own wax.)"))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Father\'s Secret Articles."))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: The parts of the Concordance the Accord doesn\'t teach. I took them out of his desk at four this morning while he was looking at the sky."))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Don\'t read them yet. Go and find Bastian Ore first. Cragholm, in the Bone Sands. He was *there*. In AF 290. He\'ll tell you what the Articles don\'t."))\n'
        '  pfm_item(:SECRET_ARTICLES, 1, "Secret Articles (Sealed)") if defined?(pfm_item)\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: I\'m going to go and sit with my father now. Neither of us will say anything at all."))\n'
        '  pbMessage(_INTL("(She goes in. In every broken pane of glass around you, on every step, hundreds of tiny reflections of the morning — and in every one, at the edge, six black wings fold, and unfold, and fold.)"))\n'
        f'  $game_variables[{V_CH13_STEP}] = 10\n'
        f'  $game_variables[{V_STORY_ACT}] = 4\n'
        f'  $game_variables[{V_STORY_CHAPTER}] = 14\n'
        '  pf_chapter_card(14) if defined?(pf_chapter_card)\n'
        '  pfm_quest(:ch14_eighteen_roads, "Eighteen Roads", "Through the Grave Glass at Vigil, north to Cragholm in the Bone Sands. Find Bastian Ore, the oldest Warden. He was there.") if defined?(pfm_quest)\n'
        '  $game_self_switches[[340, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'else\n'
        '  $game_self_switches[[340, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Dawn Secret Articles Autorun',
        'at': [0, 0],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'var': ['CH13_STEP', 9]},
                'trigger': 'autorun',
                'through': True,
                'commands': [{'script': dawn_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Solid Signs & Architectural Plaques (ALL on solid bases!)
    E.append(_sign('Athenaeum Sign', (18, 15),
                   "LUCENT ATHENAEUM — Great Reading Hall & Sealed Stacks. Provost: ILSA MARR. 'Silence is a courtesy to people who can hear you.'"))
    E.append(_sign('Lucent Gym Sign', (33, 18),
                   "ATHENAEUM MIND HALL — LUCENT GYM. Warden: ILSA MARR (Psychic · Mindscape Field). 'Your reflection keeps you honest.'"))
    E.append(_sign('Mirror-Arch Portal Sign', (9, 11),
                   "↑ THE SPECULUM — MIRROR CITY (INVERSE FIELD). Step beneath the Arch to ascend to Lucent's reflection in the sky."))
    E.append(_sign('Tribunal Ward Sign', (41, 23),
                   "→ TRIBUNAL WARD — The Glass Court Rotunda, Accord Chancery & Wardens' Coach Concourse."))
    E.append(_sign('Widdershins Walk Sign', (4, 23),
                   "← WIDDERSHINS WALK — Antumbra's Colonnaded Road toward Mirror Mere & the Threshold."))
    E.append(_sign('Lucent Notice Stele', (13, 22),
                   "LUCENT CITY CHARTER — Keep voices low within fifty paces of the Athenaeum. Do not stare directly upward at the Speculum's streets."))
    E.append(_sign('Sky Telescope', (25, 39),
                   "Through the brass eyepiece: upside-down spires hang from silver cloud-banks, and tiny pedestrians stroll along the underside of the sky — one of them waves back."))
    E.append(_sign('Dormitory Plaque', (15, 32),
                   "FELLOWS' DORMITORY — Quiet hours: 00:00–24:00."))
    E.append(_sign('Residence Plaque', (37, 32),
                   "SYNOD CHRONICLERS' HALL — Ink made from Mirror Mere silt; dries backwards."))
    E.append(_sign('Observatory Plaque', (30, 38),
                   "ANTUMBRA SEISMOGRAPH & ASTROLABE OBSERVATORY — Eighteen harmonic needles tuned to the Plates of Velmora."))
    E.append(_sign('Fellows Tower Plaque', (41, 11),
                   "UPPER LECTORS' TOWER — Closed during the Accord Tribunal."))

    # Canonical Antumbra NPCs (including reactive Seismograph Scholar & Shattered Sky archivist!)
    E.append(_make_npc('Gate Scholar', (5, 25), 'trainer_SCIENTIST', 'right', [
        "Gate Scholar: The Speculum. The Mind Plate's half of us.",
        "Gate Scholar: Don't stare, it's rude. They can see you staring.",
    ]))
    seismo_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("Seismograph Scholar (pale, holding a snapped brass needle): Every needle in the seismograph room broke at once. All eighteen."))\n'
        '  pbMessage(_INTL("Seismograph Scholar: Like something pulled on every Plate in the world at the same moment."))\n'
        'else\n'
        '  pbMessage(_INTL("Seismograph Scholar: All eighteen needles in our observatory hum at once — one for every Plate in Velmora."))\n'
        '  pbMessage(_INTL("Seismograph Scholar: Lately the dark-stone harmonic has been twitching under Cogsworth. Provost Ilsa told us to keep recording and say nothing."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Seismograph Scholar',
        'at': [20, 15],
        'pages': [{
            'graphic': {'sprite': 'trainer_PSYCHIC_M', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': seismo_ruby}],
        }],
    })
    E.append(_make_npc('Athenaeum Reader', (26, 22), 'trainer_PSYCHIC_F', 'left', [
        "Athenaeum Reader: Provost Ilsa wears those padded earmuffs because every undisciplined thought in this plaza sounds like brass cymbals to her.",
        "Athenaeum Reader: If you're visiting the Great Reading Hall up the north steps, try thinking about something calm — definitely not kelp tea!",
    ]))
    E.append(_make_npc('Mirror-Arch Lector', (8, 12), 'NPC 18', 'down', [
        "Mirror-Arch Lector: Step beneath that violet archway and you'll emerge upside-down in The Speculum above us.",
        "Mirror-Arch Lector: Careful in battle up there — the Mirror City lies under an Inverse Field, where every type resistance flips straight into weakness!",
    ]))
    E.append(_make_npc('Widdershins Traveler', (17, 34), 'NPC 10', 'up', [
        "Traveler: Walking in along Widdershins Walk, everybody keeps left going east and right going west, and nobody can tell you why.",
        "Traveler: Whatever you do, don't turn sunwise three times on that road — my uncle swears the colonnade vanished under his boots!",
    ]))
    shatter_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("Observatory Apprentice: Look up — the Fault cracked the Speculum right across its keel! Broken colonnade fragments are hanging between earth and sky!"))\n'
        '  if pbRgssExists?("Data/Map748.rxdata")\n'
        '    if pbConfirmMessage(_INTL("Climb the fallen sky-colonnade fragments into The Shattered Sky?"))\n'
        '      pbFadeOutIn do\n'
        '        $game_temp.player_new_map_id = 748\n'
        '        $game_temp.player_new_x = 18\n'
        '        $game_temp.player_new_y = 33\n'
        '        $game_temp.player_new_direction = 8\n'
        '        $scene.transfer_player\n'
        '      end\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("Observatory Apprentice: Synod surveyors are still rigging ropes up to the floating fragments of the Shattered Sky."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Observatory Apprentice: Follow the east avenue into the Tribunal Ward if you want to see the Glass Court Rotunda — Wardens\' carriages have been rolling in all morning!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Observatory Apprentice',
        'at': [28, 39],
        'pages': [{
            'graphic': {'sprite': 'NPC 14', 'dir': 'left'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': shatter_ruby}],
        }],
    })
    E.append(_make_npc('Plaza Espeon', (15, 22), 'Followers/ESPEON', 'right', [
        "Espeon gazes serenely at the upside-down city reflected in the mirror-pool. Its forked tail twitches half a second before the breeze arrives!",
    ]))
    E.append(_make_npc('Arch Gothita', (10, 9), 'Followers/GOTHITA', 'down', [
        "Gothita stares straight up into the Mirror-Arch, nodding politely at an invisible double.",
    ]))

    # Visible Items (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((10, 7), 'LIGHTCLAY'))
    E.append(_visible_item((36, 36), 'PPUP'))
    E.append(_hidden_item((19, 28), 'STARPIECE'))

    # Keep clear around all doors, events, warps, locked arrival tiles, and avenues
    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(0, 46) for y in (23, 24, 25)}
        | {(x, y) for x in range(19, 26) for y in range(11, 39)}
        | {(x, y) for x in (9, 10, 11) for y in range(21, 24)}
        | {(x, y) for x in (6, 7, 8) for y in range(33, 35)}
        | {(x, y) for x in (34, 35, 36) for y in range(16, 19)}
        | {(x, y) for x in (4, 5, 6, 7) for y in range(10, 14)}
        | {(x, y) for x in range(18, 28) for y in (15, 16)}
    )

    # ---- 5. Scholarly Streetlamps, Benches, Planters & Violet/Blue Antumbra Trees ----
    for x, y in ((15, 18), (29, 18), (15, 28), (29, 28), (40, 22), (8, 22), (18, 37), (26, 37)):
        m.try_put('lm_bannerlamp_w', x, y, on='pq')
    for x, y in ((13, 16), (27, 16), (11, 26), (31, 22), (17, 30), (26, 31), (10, 35), (39, 16), (35, 37), (10, 13)):
        if m.free(x, y - 2, 1, 3, on='pq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for nm, x, y in (
        ('lm_bench', 16, 18), ('lm_bench', 27, 18), ('lm_bench', 17, 26), ('lm_bench', 28, 30),
        ('lm_planter', 14, 11), ('lm_planter', 29, 11), ('lm_planter', 18, 26), ('lm_planter', 26, 29),
        ('lm_topiary', 30, 15), ('lm_topiary', 40, 15), ('lm_clock', 29, 21), ('lm_shelter', 31, 29),
        ('lm_planter3', 14, 34), ('lm_kiosk', 12, 36),
    ):
        m.try_put(nm, x, y, on='pq')

    # Silver-blue & violet Antumbra trees on asymmetric garden parterres (0 isolated trapped cells!)
    for nm, x, y in (
        ('nt_tree_blue', 5, 35), ('nt_azalea1', 4, 38), ('nt_azalea0', 7, 39),
        ('nt_tree_purp', 13, 35), ('nt_azalea0', 15, 38),
        ('lm_topiary', 35, 19),
        ('nt_tree_pink', 39, 34), ('nt_azalea2', 39, 38),
    ):
        m.try_put(nm, x, y, on='.')
    m.stamp('nt_tree_blue', 37, 18)
    # Crisp low stone-and-brass curb borders along north rims of urban garden beds
    for rx in range(34, 40):
        if not m.taken[22, rx]:
            m.over.append((1, rx, 22, P1('lm_bollard' if rx in (34, 39) else 'lm_railing_m'))); m.taken[22, rx] = True
    for rx in range(13, 17):
        if not m.taken[39, rx]:
            m.over.append((1, rx, 39, P1('lm_bollard' if rx in (13, 16) else 'lm_railing_m'))); m.taken[39, rx] = True

    _scatter_wear_out(m, n_per_100=28, on='pq', seed=340, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=24, seed=340, on='.')
    _dress_roofs_out(m, seed=340)
    _dress_mirror_void(m, seed=340, density_l1=0.22, density_l2=0.58)
    _dress_water_glints(m, seed=340)
    _paint_sunburst(m, 20, 31)
    m.L[2, 28, 19] = 0   # Guarantee L2 == 0 over hidden STARPIECE!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_OUT)
    _seal_doors(Lr, TID_OUT, [(15, 32), (37, 32), (30, 38), (41, 11), (22, 40), (23, 40), (24, 40)])
    _assert_braziers_intact(Lr, TID_OUT, braziers_340, 'Map 340 Athenaeum Quarter')

    ev_pts = [tuple(e['at']) for e in E] + [(10, 22), (22, 12), (35, 17), (6, 11), (44, 24), (1, 24), (7, 34)]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 340 Athenaeum Quarter')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(10, 22), label='Map 340 Lucent - Athenaeum Quarter',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(35, 17), (22, 12), (6, 11), (44, 24), (10, 22)],
    )

    spec = {
        'id': 340,
        'name': 'Lucent - Athenaeum Quarter',
        'bgm': 'Lerucean Town',
        'field': 'MINDSCAPE',
        'map_audio': {'bgm': 'Town - Antumbra', 'bgs': ''},
        'tone': [-6, -4, 8, 6],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'HealingSpot': LUC_HEAL_SPOT,
            'MapPosition': LUC_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(340, Lr, spec, '340_lucent_athenaeum_quarter.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent - Athenaeum Quarter.\n')
    return Lr


# =================================================================================================
# Shared TS 34 Interior Helpers (Exact Certified 301 / 302 / 321 / 322 Gold Standard!)
# =================================================================================================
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
# 2. MAP 341 — LUCENT POKÉMON CENTER (15x11, TS 34 — Exact Gold Standard 301/321 Layout!)
# =================================================================================================
def build_341():
    W, H = 15, 11
    L = np.zeros((3, H, W), dtype=np.int32)
    floor = np.zeros((H, W), dtype=bool)
    floor[2:9, 1:14] = True
    floor[8, 1] = False
    floor[8, 13] = False
    floor[9, 5:10] = True
    floor[10, 6:9] = True

    _seam_timber_ts34(L, floor, wall_rows=2)
    _put_9slice34(L, SKY_SLATE, 1, 2, 3, 8, z=0, mask=floor)
    _put_9slice34(L, SKY_SLATE, 11, 2, 13, 8, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 4, 2, 10, 8, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 5, 9, 9, 9, z=0, mask=floor)
    _put_9slice34(L, CREAM_STONE, 6, 10, 8, 10, z=0, mask=floor)
    _put_grid34(L, POKEBALL_MEDAL_5X4, 5, 4, z_rows=(0, 0, 0, 0))
    _put_9slice34(L, RED_CARPET, 6, 9, 8, 10, z=1)

    # North wall: framed scholar painting, wall vent, Accord Broadcast CRT [9..10, 0..1], PC [11,2], Town Map [12..13, 1]
    _put_grid34(L, WALL_PAINTING_2, 2, 0, z_rows=(1, 1))
    L[1, 1, 4] = 2358
    _put_grid34(L, WALL_MONITOR_TV, 9, 0, z_rows=(1, 1))
    L[2, 1, 11] = 5847
    L[1, 2, 11] = 5855
    _put_grid34(L, GEO_MAP, 12, 0, z_rows=(1, 1))

    # Symmetrical 5-wide 0x8f U-counter (7 tiles verified == 0x8f!)
    L[1, 2, 5] = 5952
    L[1, 2, 9] = 5955
    for dx, t in enumerate((5960, 5961, 5962, 5961, 5963)):
        L[1, 3, 5 + dx] = t
    L[2, 1, 6] = 6035; L[2, 1, 7] = 6036
    L[1, 2, 6] = 6043; L[1, 2, 7] = 6044

    # West Wing: Warm stove, Guest Rest Alcove bench/divan (2..3, 4 -> sleep-trigger hook for V134 == 7!), study table
    L[2, 2, 1] = 2470; L[1, 3, 1] = 2478
    _put_grid34(L, [[6024, 6026], [6032, 6034]], 2, 3, z_rows=(2, 1))  # Solid rest-lounge divan base at (2..3, 4)!
    _put_grid34(L, [[3466, 3467], [3474, 3475]], 1, 6, z_rows=(1, 1))
    L[2, 6, 1] = 3428
    L[2, 6, 2] = 4528

    # East Wing: Unobstructed Town Map, standing easel for Wardens' Circular Board (12, 4..5), plant, crates, lamp
    _put_tf34(L, 'easel1', 12, 4)
    L[1, 5, 13] = 3614
    _put_tf34(L, 'crate_i', 12, 6)
    L[2, 7, 11] = 2271; L[1, 8, 11] = 2279
    L[1, 9, 5] = 3391
    L[1, 9, 9] = 3391
    L[1, 8, 2] = 7177

    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((5, 2), (9, 2), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'341 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    screen_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST: ◆ SEISMIC ALERT ◆ Tremors recorded on all eighteen Imprints. Coastal recession reported off Zenith."))\n'
        f'elsif $game_variables[{V_CH13_STEP}].to_i >= 8\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,sad]Director Voss (Screen): \'If any Meridian contractor acted outside the law, they acted alone. I am appalled. I\'ve ordered a full inquiry.\'"))\n'
        '  pbMessage(_INTL("TICKER: ◆ MERIDIAN APPROVAL +4 · \'DIRECTOR\'S CANDOUR PRAISED\' ◆"))\n'
        'else\n'
        '  pbMessage(_INTL("ACCORD BROADCAST: Lucent Athenaeum Tribunal convenes in the Glass Court (Tribunal Ward, east). Keep noise below hall threshold."))\n'
        'end'
    )
    circular_ruby = (
        'pbMessage(_INTL("WARDENS\' CIRCULAR — Lucent Athenaeum Dispatch:"))\n'
        'pbMessage(_INTL("Juno: \\"LUCENT BY THE MERE. TRIBUNAL IN FIVE DAYS. I\'VE WRITTEN THE SPEECH ELEVEN TIMES.\\""))\n'
        'pbMessage(_INTL("Margin reply (Kaito): \\"Stop at ten.\\""))\n'
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("Fresh ink below, hurried (Ilsa Marr): \\"All eighteen needles broke at once. The Speculum is cracked. God help us.\\""))\n'
        'end'
    )
    rest_ruby = (
        f'if $game_variables[{V_CH13_STEP}].to_i == 7\n'
        '  if pbConfirmMessage(_INTL("A quiet scholar\'s rest bench beside the warm hearth. The Tribunal convenes in the morning — rest until dawn?"))\n'
        '    pbFadeOutIn do\n'
        '      $player.heal_party if $player\n'
        '      pfm_set(:lucent_woke_tribunal_day) if defined?(pfm_set)\n'
        '    end\n'
        '    pbSEPlay("Mining reveal", 75, 110)\n'
        '    pbMessage(_INTL("(Morning breaks white through the high panes. Across the Tribunal Ward to the east, the Glass Court\'s bells begin to toll.)"))\n'
        '    pbMessage(_INTL("(Your Pokémon are fully rested. The Accord\'s tribunal is gathering east in the Tribunal Ward.)"))\n'
        '  end\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("A quiet cushioned alcove for visiting scholars. Take a short breather here?"))\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    pbMessage(_INTL("You and your Pokémon feel refreshed and calm."))\n'
        '  end\n'
        'end'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [6, 10], 'link': 'LUC_PC', 'arrive': [7, 10, 'up']},
        {'type': 'exit', 'name': 'Exit Center', 'at': [7, 10], 'link': 'LUC_PC', 'arrive': [7, 10, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [8, 10], 'link': 'LUC_PC', 'arrive': [7, 10, 'up']},
        {
            'type': 'event',
            'name': 'Accord Broadcast Screen',
            'at': [10, 1],
            'pages': [{'trigger': 'action', 'commands': [{'script': screen_ruby}]}],
        },
        {
            'type': 'event',
            'name': 'Wardens Circular Board',
            'at': [12, 5],
            'pages': [{'trigger': 'action', 'commands': [{'script': circular_ruby}]}],
        },
        {
            'type': 'event',
            'name': 'Scholar Rest Bench',
            'at': [2, 4],
            'pages': [{'trigger': 'action', 'commands': [{'script': rest_ruby}]}],
        },
        {
            'type': 'event',
            'name': 'Scholar Rest Bench East',
            'at': [3, 4],
            'pages': [{'trigger': 'action', 'commands': [{'script': rest_ruby}]}],
        },
        _make_npc('Athenaeum Novice', (3, 6), 'trainer_PSYCHIC_F', 'right', [
            "Athenaeum Novice: Down here in Lucent, battles unfold on a Mindscape Field — Psychic moves hit harder, and calm minds see right through tricks.",
            "Athenaeum Novice: Step through the Mirror-Arch up to The Speculum, though, and everything flips into an Inverse Field. Bring answers that normally get resisted!",
        ]),
        _make_npc('Accord Coachman', (10, 6), 'NPC 20', 'left', [
            "Coachman: Drove the Wardens' delegation straight up from the Crown Road. The Tribunal Ward east of here is packed wall-to-wall with lawyers and press.",
            "Coachman: If you need a quiet hour before tomorrow's session, that cushioned alcove by the west hearth is open to guests.",
        ]),
    ]
    take_events = [
        {'template': 'pokecenter', 'name': 'Nurse', 'at': [8, 2]},
        {'template': 'pokecenter', 'name': 'Healing balls', 'at': [7, 2]},
        {'template': 'pokecenter', 'name': 'PC', 'at': [11, 2]},
        {'template': 'pokecenter', 'name': 'Town Map, size(2,1)', 'at': [12, 1]},
    ]

    ev_pts = [(6, 10), (7, 10), (8, 10), (7, 9), (8, 4), (8, 2), (7, 2), (11, 3), (11, 2),
              (12, 2), (13, 2), (3, 6), (10, 6), (2, 4), (3, 4), (2, 5), (3, 5), (10, 2), (10, 1), (12, 5)]
    PG.guard(L, TID_INT, ev_pts, 'Map 341')
    _verify_map_strict(L, TID_INT, events, start=(7, 9), label='Map 341 Lucent Pokémon Center',
                       take_events=take_events, exit_row=10)

    os.makedirs(RAW_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, '341.npy'), L.astype(np.int16))
    spec = {
        'id': 341,
        'name': 'Lucent Pokémon Center',
        'parent': 340,
        'bgm': 'Poke Center',
        'map_audio': {'bgs': ''},
        'tone': [-4, -4, 6, 4],
        'metadata': {
            'ShowArea': False,
            'HealingSpot': LUC_HEAL_SPOT,
            'MapPosition': LUC_POS,
        },
        'biome': 'interior',
        'palette': 'interior',
        'tileset': TID_INT,
        'map': '\n'.join(['.' * W] * H) + '\n',
        'tiles': _tiles_list_34(L),
        'events': events,
        'take_events': take_events,
    }
    with open(os.path.join(SPEC_DIR, '341_lucent_pc.yaml'), 'w', encoding='utf-8') as f:
        f.write('# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent Pokémon Center.\n')
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print('Wrote specs/341_lucent_pc.yaml and data/raw/341.npy')
    return L


# =================================================================================================
# 3. MAP 342 — LUCENT MART (12x10, TS 34 — Exact Gold Standard 302/322 Layout!)
# =================================================================================================
def build_342():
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

    # Flush 5-tile 0x8f L-counter wrapping Clerk at (2, 3)!
    L[1, 2, 3] = 5971
    L[1, 3, 3] = 5971
    L[1, 4, 1] = 5962
    L[1, 4, 2] = 5961
    L[1, 4, 3] = 5963
    ts34 = R.tilesets()[TID_INT]
    for cx, cy in ((3, 2), (3, 3), (1, 4), (2, 4), (3, 4)):
        t = int(L[1, cy, cx])
        assert ts34['passages'][t] == 0x8f, f'342 counter ({cx},{cy}) tile {t} pas={hex(ts34["passages"][t])} != 0x8f!'

    _put_tf34(L, 'shelf_goods', 9, 2)
    _put_tf34(L, 'shelf_bottles', 1, 6)
    _put_tf34(L, 'crate_i', 8, 5)
    L[1, 7, 10] = 3391
    L[2, 7, 9] = 2271
    L[1, 8, 9] = 2279

    mart_items = [
        'POKEBALL', 'GREATBALL', 'ULTRABALL', 'DUSKBALL', 'REPEATBALL', 'TIMERBALL', 'QUICKBALL',
        'HYPERPOTION', 'MAXPOTION', 'FULLRESTORE', 'FULLHEAL', 'REVIVE', 'MAXREPEL', 'ESCAPEROPE',
    ]
    items_rb = ', '.join(':' + it for it in mart_items)
    clerk_ruby = (
        'pbMessage(_INTL("Mart Clerk: Welcome to Lucent Mart! Dusk, Repeat, Timer, and Quick Balls — plus Full Restores for the Athenaeum and the Speculum overhead."))\n'
        f'pbPokemonMart([{items_rb}])'
    )

    events = [
        {'type': 'exit', 'name': 'Exit West', 'at': [5, 9], 'link': 'LUC_MART', 'arrive': [5, 9, 'up']},
        {'type': 'exit', 'name': 'Exit East', 'at': [6, 9], 'link': 'LUC_MART', 'arrive': [5, 9, 'up']},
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
        _make_npc('Antumbra Shopper', (7, 6), 'trainer_LADY', 'right', [
            "Antumbra Shopper: Timer Balls are a lifesaver if Provost Ilsa stalls you under Trick Room in the Mind Hall.",
            "Antumbra Shopper: And stock up on Full Restores before climbing into The Speculum — everything hits backwards up there!",
        ]),
    ]

    ev_pts = [(5, 9), (6, 9), (5, 8), (4, 3), (2, 5), (2, 3), (7, 6)]
    PG.guard(L, TID_INT, ev_pts, 'Map 342')
    _verify_map_strict(L, TID_INT, events, start=(5, 8), label='Map 342 Lucent Mart', exit_row=9)

    _write_spec(342, L, {
        'id': 342,
        'name': 'Lucent Mart',
        'parent': 340,
        'bgm': 'Poke Mart',
        'map_audio': {'bgs': ''},
        'tone': [-4, -4, 6, 4],
        'metadata': {'MapPosition': LUC_POS},
        'biome': 'interior',
        'tileset': TID_INT,
        'events': events,
    }, '342_lucent_mart.yaml', '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent Mart.\n')
    return L


# =================================================================================================
# 4. MAP 343 — LUCENT - TRIBUNAL WARD (44x34, TS 60, Outdoor, :MINDSCAPE, rubric: true)
# =================================================================================================
def build_343():
    W, H = 44, 34
    m = City(W, H, 343, base='p')
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Formal Judicial Plaza Over Mirror-Fog Abyss ----
    m.cls[0:3, :] = 'x'; m.ht[0:3, :] = 0
    m.cls[:, 0:3] = 'x'; m.ht[:, 0:3] = 0
    m.cls[:, 41:44] = 'x'; m.ht[:, 41:44] = 0
    m.cls[31:34, :] = 'x'; m.ht[31:34, :] = 0
    m.cls[3:12, 36:41] = 'x'; m.ht[3:12, 36:41] = 0   # Sculpted NE abyssal notch behind Press Bureau!

    # West Approach Avenue from 340 Athenaeum Quarter (x=0..4, y=15..19 -> warps at (0, 16..18)!)
    m.cls[15:20, 0:5] = 'q'; m.ht[15:20, 0:5] = 2

    # North Elevated Judicial Complex Dais (ht=3, x=8..35, y=3..12 -> wide terrace walk at y=11!)
    m.cls[3:13, 8:36] = 'q'; m.ht[3:13, 8:36] = 3
    m.stairs(19, 12, w=5, n=3, kit_rows=3, c='q')
    m.plan_cliffs(rows=3)

    # Central Judicial Quadrangle & Carriage Concourse
    m.rect(10, 15, 24, 14, 'q')
    m.rect(4, 15, 36, 5, 'q')
    m.rect(5, 25, 34, 5, 'r')    # Dark basalt carriage concourse lane for Wardens' Coaches!
    # Asymmetric Reflecting Canal (SW) & Ornamental Judicial Gardens (NW/SE)
    m.rect(5, 20, 4, 4, 'w')     # SW Mirror-Canal Basin
    m.rect(34, 20, 5, 4, '.')    # East Press Garden Parterre
    m.rect(4, 5, 3, 7, '.')      # NW Chancery Birch Alcove

    # ---- 2. Glass Court Rotunda Centerpiece, Accord Wings, Coaches & Broadcast Screens ----
    # Centerpiece: THE GLASS COURT ROTUNDA (lb_lab 7x6 at (18, 4) -> soaring cyan glass dome, door (21, 9)!)
    m.put('lb_lab', 18, 4)
    # Asymmetric Judicial Wings flanking the Rotunda (destroys symmetry!)
    m.put('lb_t8a', 9, 4)        # x=9..16, y=4..10  -> Accord Chancery West Wing (door (13, 10))
    m.put('lb_t7a', 26, 4)       # x=26..32, y=4..10 -> Synod Archives East Wing (door (29, 10))
    m.put('lb_t5b', 34, 13)      # x=34..38, y=13..18 -> Press Bureau Hall (door (36, 18))

    # Wardens' Coaches / Accord Carriages (asymmetric positions along basalt carriage concourse!)
    _place_arch(m, 'lm_tram', 6, 26)
    _place_arch(m, 'lm_tram', 30, 25)
    # Pamphlet Hawker's Kiosk & Press Shelter
    _place_arch(m, 'lm_kiosk', 14, 21)       # x=14..16, y=21..22 -> Pamphlet Hawker stall!
    _place_arch(m, 'lm_shelter', 27, 21)     # x=27..29, y=21..22 -> Press Reporter pavilion!

    # Twin Accord Mandate / Broadcast Screens (lm_monitors 2x2 with solid bases on BOTH halves!)
    _place_arch(m, 'lm_monitors', 13, 14, force_z1_bot=True)   # Bases (13,15) & (14,15)
    _place_arch(m, 'lm_monitors', 28, 14, force_z1_bot=True)   # Bases (28,15) & (29,15)

    # Intact Judicial Braziers, Statues, Colonnades & Brass Judicial Seal
    braziers_343 = []
    _place_brazier(m, 17, 9, braziers_343)
    _place_brazier(m, 25, 9, braziers_343)
    _place_brazier(m, 17, 15, braziers_343)
    _place_brazier(m, 25, 15, braziers_343)
    _place_arch(m, 'lm_statue', 10, 15)
    _place_arch(m, 'lm_statue', 31, 15)
    _place_arch(m, 'lm_pillar', 18, 12)
    _place_arch(m, 'lm_pillar', 24, 12)
    _place_arch(m, 'lm_clock', 23, 21)
    m.put('lm_sun', 19, 17, force=True)

    # Brass Inlays
    inlays = set()
    for x in range(1, 34):
        inlays.add((x, 17))
    for y in range(15, 26):
        inlays.add((21, y))
    for x in range(11, 32):
        inlays.add((x, 24))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'pq' and not m.taken[pt[1], pt[0]]])

    # Sealed Perimeter Balustrades (ZERO border leaks!)
    for rx in range(3, 41):
        if not m.taken[3, rx] and m.cls[3, rx] != 'x' and not m.cliff[3, rx]:
            m.over.append((1, rx, 3, P1('lm_bollard' if rx % 4 == 0 else 'lm_railing_m')))
            m.taken[3, rx] = True
        if not m.taken[30, rx] and m.cls[30, rx] != 'x' and not m.cliff[30, rx]:
            m.over.append((1, rx, 30, P1('lm_bollard' if rx in (8, 15, 21, 28, 35) else 'lm_railing_m')))
            m.taken[30, rx] = True
    for ry in range(3, 31):
        if ry not in (16, 17, 18):
            if not m.taken[ry, 3] and m.cls[ry, 3] != 'x' and not m.cliff[ry, 3]:
                m.over.append((1, 3, ry, P1('lm_bollard' if ry in (3, 15, 19, 25, 30) else 'nr_wall_v')))
                m.taken[ry, 3] = True
        if not m.taken[ry, 40] and m.cls[ry, 40] != 'x' and not m.cliff[ry, 40]:
            m.over.append((1, 40, ry, P1('lm_bollard' if ry in (3, 12, 19, 25, 30) else 'nr_wall_v')))
            m.taken[ry, 40] = True
    for rx in (0, 1, 2):
        for ry in (15, 19):
            m.over.append((1, rx, ry, P1('lm_railing_m'))); m.taken[ry, rx] = True

    _place_arch(m, 'pf_signpost', 4, 15)     # Base (4,16) -> Athenaeum Quarter Return Sign
    _place_arch(m, 'lm_news', 26, 15)        # Base (26,16) -> Glass Court Docket Board

    # ---- 3. Events (Bidirectional Warp <-> 340, Dynamic Voss/Fault Screens, Full Tribunal Crowds!) ----
    E = m.events
    for wy in (16, 17, 18):
        E.append({
            'type': 'warp',
            'name': f'To Athenaeum Quarter {wy}',
            'at': [0, wy],
            'to': {'map': 340, 'x': 44, 'y': 24, 'dir': 'left'},
            'se': 'Door enter',
        })

    # Dynamic Glass Court Rotunda Doors (solid sealed door tile (21, 9))
    court_door_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("THE GLASS COURT ROTUNDA — The great glass dome overhead stands spider-webbed with fractures from the Fault. Accord bailiffs are clearing shattered panes from the steps."))\n'
        f'elsif $game_variables[{V_CH13_STEP}].to_i == 7\n'
        '  pbMessage(_INTL("THE GLASS COURT ROTUNDA — The gallery doors gleam beneath the clear glass dome. Within, eighteen choristers wait behind Sovereign Valen\'s white chair."))\n'
        '  pbMessage(_INTL("(Court Bailiff: \'Witnesses and Wardens are taking their seats — the tribunal docket is set for morning!\')"))\n'
        'else\n'
        '  pbMessage(_INTL("THE GLASS COURT ROTUNDA — Accord High Tribunal Chamber. Presiding: Sovereign Valen. Hosting: Provost Ilsa Marr."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Glass Court Rotunda Doors',
        'at': [21, 9],
        'pages': [{'trigger': 'action', 'commands': [{'script': court_door_ruby}]}],
    })

    # Accord Mandate / Broadcast Screens (ALL 4 screen halves reactive to V134 >= 8 & S137!)
    voss_screen_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("ACCORD BROADCAST SCREEN: ◆ SEISMIC FAULT BULLETIN ◆ — Tremor recorded across all eighteen Plates. South coast tides receding off Zenith; drowned spires visible in the Sump."))\n'
        '  pbMessage(_INTL("TICKER: ◆ ALL MERIDIAN OPERATIONS UNDER EMERGENCY REVIEW · SPECULUM FRACTURE LINE REPORTED ABOVE LUCENT ◆"))\n'
        f'elsif $game_variables[{V_CH13_STEP}].to_i >= 8\n'
        '  pbMessage(_INTL("\\\\pf[VOSS,sad]Director Voss (Screen): \'If any Meridian contractor acted outside the law, they acted alone. I am appalled. I\'ve ordered a full inquiry. The Fellowship will cooperate in every way.\'"))\n'
        '  pbMessage(_INTL("TICKER: ◆ MERIDIAN APPROVAL +4 · \'DIRECTOR\'S CANDOUR PRAISED\' ◆"))\n'
        'else\n'
        '  pbMessage(_INTL("ACCORD BROADCAST SCREEN: ◆ TRIBUNAL DOCKET ◆ — The People of Velmora & The Accord v. Rowan Ashby, Warden of the Meadow Plate."))\n'
        '  pbMessage(_INTL("TICKER: ◆ PUBLIC GALLERY OPEN · WARDENS\' ROW SEATING RESERVED ◆"))\n'
        'end'
    )
    for idx, (mx, my) in enumerate(((13, 15), (14, 15), (28, 15), (29, 15))):
        E.append({
            'type': 'event',
            'name': f'Accord Broadcast Screen {idx + 1}',
            'at': [mx, my],
            'pages': [{'trigger': 'action', 'commands': [{'script': voss_screen_ruby}]}],
        })

    E.append(_sign('Athenaeum Return Sign', (4, 16),
                   "← ATHENAEUM QUARTER — Grand Athenaeum, Lucent Pokémon Center, Mart & Mirror-Arch Ascent."))
    E.append(_sign('Glass Court Docket Board', (26, 16),
                   "GLASS COURT ORDER OF BUSINESS: 1. Swearing of Witnesses · 2. Wardens' Record · 3. Unimprinted Testimony · 4. Evening Sentencing."))
    E.append(_sign('Chancery Wing Plaque', (13, 10),
                   "ACCORD CHANCERY — Records of the Eighteen Wardens & The Sovereign's Seal."))
    E.append(_sign('Synod Archives Plaque', (29, 10),
                   "VEILED SYNOD LIAISON OFFICE — By appointment of Archseer Imre Dask."))
    E.append(_sign('Press Bureau Plaque', (36, 18),
                   "VELMORA TRIBUNAL PRESS CORPS — Broadsheets dispatched hourly by Gale Post."))

    # Canonical Tribunal Crowds (story/32_SCRIPT_CH13.md!)
    E.append(_make_npc('Pamphlet Hawker', (15, 23), 'NPC 17', 'down', [
        "Pamphlet Hawker: ROWAN: MONSTER OR MARTYR? Get 'em before the gavel falls!",
        "Pamphlet Hawker: Two covers, same pamphlet inside — twice the sales! Don't tell the Accord bailiffs!",
    ]))
    E.append(_make_npc('Accord Guard', (18, 15), 'trainer_WARDGUARD', 'down', [
        "Accord Guard: Meridian didn't want to give him up. The Sovereign made them.",
        "Accord Guard: Took a vote. Won by two.",
    ]))
    E.append(_make_npc('Court Clerk', (24, 15), 'NPC 22', 'down', [
        "Court Clerk: Keep the central marble lane clear for the Wardens' procession, please.",
        "Court Clerk: Beneath that clear glass dome you can see the upside-down city hanging right over the Sovereign's chair. Unnerving acoustics, too.",
    ]))
    E.append(_make_npc('Isenmar Observer', (9, 19), 'NPC 26', 'right', [
        "Isenmar Observer: Two thrones in the kings' gallery stand empty — ours and Ashkaar's. Junior observers at the back rail, while the armies march.",
        "Isenmar Observer: Still, if anybody on the Wardens' row speaks out of turn, Thane Eirik wants every word on his desk by sunrise.",
    ]))
    E.append(_make_npc('Ossarian Observer', (11, 19), 'trainer_GENTLEMAN', 'left', [
        "Ossarian Observer: Our seat in the gallery is full, at least. Somebody has to keep an honest ledger when the Accord puts one of its own in chains.",
    ]))
    E.append(_make_npc('Meridian Lawyer', (31, 19), 'trainer_MERIDIAN_AGENT_M', 'left', [
        "Meridian Lawyer: Purely procedural, I assure you. Whatever salvaged brass anybody drags out of Ironreach or Skyreach is wholly circumstantial!",
        "Meridian Lawyer: Director Voss values transparency above all things — provided it stays within Meridian's charter.",
    ]))
    E.append(_make_npc('Press Reporter', (26, 23), 'NPC 14', 'up', [
        "Press Reporter: Did you hear? Hierophant Ellery brought a full row of white-robed Prism Choir choristers to witness the swearing!",
        "Press Reporter: Between you and me, the Meadow Warden doesn't look like a man begging for pardon.",
    ]))
    E.append(_make_npc('Hierophant Chorister', (33, 21), 'trainer_CANTOR', 'down', [
        "Chorister: Eighteen voices under clear glass. Provost Ilsa says nobody can lie to Lucent — the glass just holds the shape of it.",
    ]))
    E.append(_make_npc('Warden Coachman', (11, 28), 'NPC 20', 'up', [
        "Coachman: Look at those carriages lined up along the basalt rail — Wardens from half Velmora parked side by side and barely speaking.",
        "Coachman: Young Warden Juno spent the whole ride muttering over her speech with a Ralts tucked inside her veil.",
    ]))

    # Visible Items (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((6, 13), 'WISEGLASSES'))
    E.append(_visible_item((38, 28), 'FULLRESTORE'))
    E.append(_hidden_item((21, 28), 'NUGGET'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in range(0, 35) for y in (16, 17, 18)}
        | {(x, y) for x in range(18, 25) for y in range(10, 29)}
        | {(x, y) for x in range(5, 38) for y in (24, 28, 29)}
    )

    # Streetlamps, Benches, Trees & Judicial Polish
    for x, y in ((12, 18), (30, 18), (12, 23), (30, 23), (17, 27), (25, 27)):
        m.try_put('lm_bannerlamp_w', x, y, on='pqr')
    for x, y in ((7, 15), (16, 15), (26, 15), (33, 15), (8, 24), (20, 24), (39, 24)):
        if m.free(x, y - 2, 1, 3, on='pq') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for nm, x, y in (
        ('lm_bench', 10, 22), ('lm_bench', 32, 22), ('lm_planter', 15, 11), ('lm_planter', 26, 11),
        ('lm_topiary', 8, 13), ('lm_topiary', 34, 11), ('lm_planter3', 18, 23),
    ):
        m.try_put(nm, x, y, on='pq')
    for nm, x, y in (
        ('nt_tree_blue', 4, 5), ('nt_azalea1', 5, 9),
        ('nt_tree_purp', 37, 5), ('nt_azalea2', 37, 9),
        ('lm_topiary', 38, 21), ('nt_azalea0', 34, 23),
    ):
        m.try_put(nm, x, y, on='.')
    m.stamp('nt_tree_purp', 35, 20)

    _scatter_wear_out(m, n_per_100=26, on='pqr', seed=343, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=22, seed=343, on='.')
    _dress_roofs_out(m, seed=343)
    _dress_mirror_void(m, seed=343, density_l1=0.22, density_l2=0.58)
    _dress_water_glints(m, seed=343)
    _paint_sunburst(m, 19, 17)
    m.L[2, 28, 21] = 0   # L2 == 0 over hidden NUGGET!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_OUT)
    _seal_doors(Lr, TID_OUT, [(21, 9), (13, 10), (29, 10), (36, 18)])
    _assert_braziers_intact(Lr, TID_OUT, braziers_343, 'Map 343 Tribunal Ward')

    ev_pts = [tuple(e['at']) for e in E] + [(1, 17), (21, 11), (21, 16)]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 343 Tribunal Ward')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(1, 17), label='Map 343 Lucent - Tribunal Ward',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(1, 17)],
    )

    spec = {
        'id': 343,
        'name': 'Lucent - Tribunal Ward',
        'parent': 340,
        'bgm': 'Ingido Plateau',
        'field': 'MINDSCAPE',
        'map_audio': {'bgm': 'Town - Antumbra', 'bgs': ''},
        'tone': [-8, -6, 10, 8],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': LUC_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(343, Lr, spec, '343_lucent_tribunal_ward.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent - Tribunal Ward.\n')
    return Lr


# =================================================================================================
# 5. MAP 344 — LUCENT ATHENAEUM - GREAT READING HALL (41x27, TS 59 PF Rejuv Manor, :MINDSCAPE)
# =================================================================================================
def build_344():
    W, H = 41, 27
    m = AthenaeumHall(W, H, seed=344, tid=TID_MANOR)
    R_ = m.room_box

    # ---- 1. Void-Sculpted Cruciform Cathedral Library + East Cloister Reflecting Alcove ----
    # North-Center Elevated Provost's Reading Dais (TER): x=13..27, y=4..11 (wall lip y=3, face 4, base 5, open y=6..10)
    R_(13, 4, 27, 11, TER, 'Y', 'H')
    # Central Grand Reading Nave (FLOOR): x=13..27, y=12..24
    R_(13, 12, 27, 24, FLOOR, 'Y', 'H')
    # West Ten-Storey Mahogany Stacks Wing (FLOOR): x=3..12, y=7..22 (wall face y=6..7, open floor y=8..22!)
    R_(3, 7, 12, 22, FLOOR, 'H', 'H')
    # NW Undercroft Archive Stair Alcove (connects cleanly at (5..7, 7) — mahogany archive wall 'H', 0 starry windows!)
    R_(5, 5, 8, 7, FLOOR, 'H', 'H')
    # East Cloister Reflecting Alcove (FLOOR): x=28..38, y=7..22 (moonlit glasshouse wall 'G'!)
    R_(28, 7, 38, 22, FLOOR, 'G', 'H')
    # Monumental Southern Entry Vestibule framing 3-wide exit carpet (19..21, 25)
    m.box(17, 24, 23, 25, FLOOR)

    # Architectural Gothic buttress chamfers (clean East Cloister glasshouse wall, ZERO south-floor windows!)
    m.mass_at([
        (13, 4), (27, 4),
        (3, 21), (3, 22), (4, 22),
        (17, 25), (18, 25), (22, 25), (23, 25),
    ])

    # Grand 5-wide Crimson-Gold Reading Gallery Staircase descending from Provost's Dais (x=18..22, y=11..13)
    m.stairs(18, 11, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # Serene Cloister Reflecting Pool (Cave Pool autotile 'w' in East Cloister Alcove: x=31..35, y=11..13!)
    m.cls[11:14, 31:36] = 'w'

    # ---- 2. Rich Multi-Zone Floor Craft (Ivory Marble + Gold-Cyan Inlays + Sapphire Rugs + Walnut Stacks) ----
    m.marble_floor(13, 6, 27, 10, 'plaza')
    m.marble_inlay(14, 6, 26, 10)
    m.marble_floor(14, 14, 26, 24, 'plaza')
    m.marble_inlay(15, 14, 25, 23)
    m.marble_floor(18, 24, 22, 25, 'plaza')
    m.marble_floor(28, 9, 38, 22, 'pave')      # Pale stone cloister walk around reflecting pool!
    m.marble_floor(5, 7, 8, 9, 'low')          # Dark threshold around Sealed Stacks stair!

    # Royal Sapphire-Silver Antumbra Reading Runners (mn_rugB_*)!
    m.rug('B', 19, 14, 21, 25, medallion=True)
    m.rug('B', 17, 6, 23, 10, medallion=True)
    m.rug('B', 5, 15, 11, 20, medallion=False)
    # Clear rug directly under west reading table (7..9, 16..19) so candelabras layer cleanly on z=2!
    t_cells = {(x, y) for x in (7, 8, 9) for y in range(16, 20)}
    m.late = [(z, x, y, t) for (z, x, y, t) in m.late if not (z == 1 and (x, y) in t_cells)]

    # ---- 3. Provost's Reading Dais, Ten-Storey Bookcases, Orreries & Cloister Garden ----
    # High Rose Oculus & Tall Cathedral Windows along North Dais Wall
    m.on('mn_oculus', 19, 4)
    for wx, wy in ((15, 4), (17, 4), (23, 4), (25, 4), (30, 7), (33, 7), (35, 7)):
        m.on('mn_window_bare', wx, wy)
    for bx, by in ((16, 4), (24, 4), (29, 7), (36, 7)):
        m.on('fw_ban_i', bx, by)

    # Provost Ilsa Marr's Central Reading Desk (19..20, 7) + Brass Orrery on clean marble (25, 8) + Flanking Stacks!
    m.on('mn_console', 19, 7)
    m.late.append((2, 25, 8, P1('mn_globe')))
    m.late.append((1, 25, 8, P1('mn_table_s')))
    m.on('mn_books2', 14, 6)
    m.on('mn_books2', 25, 6)
    m.on('mn_mirror', 17, 6)
    m.on('mn_mirror', 23, 6)
    m.on('mn_candelabra', 14, 9)
    m.on('mn_candelabra', 26, 9)
    m.on('mn_clock', 16, 6)

    # NW Sealed Stacks Descending 3-Wide Stair Arch at (5..7, 7) framed by mahogany sconces!
    m.late.append((1, 5, 6, P1('mn_sconce')))
    m.late.append((1, 7, 6, P1('mn_sconce')))
    for sx, part in ((5, 'l'), (6, 'm'), (7, 'r')):
        m.late.append((1, sx, 7, P1('mn_stair_' + part)))

    # West Ten-Storey Stacks Wing: Double-height mahogany bookcases, reading table & brass globes!
    for bx, by in ((3, 9), (9, 9), (3, 12), (9, 12), (3, 15), (4, 20), (10, 20)):
        m.on('mn_books2', bx, by)
    m.on('mn_books', 11, 9)
    m.on('mn_books', 11, 12)
    m.table(7, 16, 9, 19)
    m.late.append((2, 8, 17, P1('mn_dt_cand')))
    m.late.append((2, 8, 18, P1('mn_globe')))
    for cy in (16, 18):
        m.on('mn_chair_right', 6, cy)
        m.on('mn_chair_left', 10, cy)
    m.on('mn_candelabra', 4, 18)

    # Central Nave: Classical Marble Colonnade, Brass Globes, Reading Sofas & Braziers!
    for x in (15, 25):
        for y in (15, 18, 21):
            m.on('nr_col', x, y)
    for bx, by in ((17, 23), (23, 23)):
        m.on('fw_brazier', bx, by)
    m.on('mn_books2', 13, 15)
    m.on('mn_books2', 13, 19)
    m.on('mn_books2', 26, 15)
    m.on('mn_books2', 26, 19)
    m.on('mn_globe', 16, 15)
    m.on('mn_globe', 24, 15)
    m.on('mn_candelabra', 17, 14)
    m.on('mn_candelabra', 23, 14)

    # East Cloister Reflecting Alcove: Stone colonnades, palms, fountain, quiet benches!
    m.on('mn_palm', 29, 9)
    m.on('mn_palm', 37, 9)
    m.on('mn_palm', 29, 19)
    m.on('mn_palm', 36, 20)
    m.on('mn_bench', 31, 19)
    m.on('mn_candelabra', 29, 14)
    m.on('mn_candelabra', 37, 14)
    m.on('nr_col', 30, 16)
    m.on('nr_col', 36, 16)
    m.on('mn_statue', 37, 11)
    m.on('mn_harp', 29, 11)

    # Nave Chandeliers (clear of Provost Ilsa's dais!) & Cathedral Light Shafts (indoors ONLY — ZERO pf_glow!)
    for cx, cy in ((19, 16), (19, 21)):
        m.stamps.append(('mn_chandelier', cx, cy))
    for sx, sy in ((15, 6), (20, 6), (25, 6), (31, 9), (34, 9), (18, 17), (22, 17)):
        m.stamps.append(('cv_shaft', sx, sy))

    # ---- 4. Canonical Chapter 13 Story Events (Ilsa "Thinking Loudly", Mindscape, Juno "Veil", Kaito, Vesper!) ----
    E = m.events
    # South Exit <-> 340 Athenaeum Quarter
    for ex in (19, 20, 21):
        E.append({
            'type': 'exit',
            'name': f'Exit to Athenaeum Quarter {ex}',
            'at': [ex, 25],
            'link': 'LUC_ATHENAEUM',
            'arrive': [20, 24, 'up'],
        })
    # NW Undercroft 3-Wide Stair -> 345 Sealed Stacks (17, 27, up)
    for sx in (5, 6, 7):
        E.append({
            'type': 'warp',
            'name': f'Descend to Sealed Stacks {sx}',
            'at': [sx, 7],
            'to': {'map': 345, 'x': 17, 'y': 27, 'dir': 'up'},
            'se': 'Door enter',
        })

    # PROVOST ILSA MARR (ILSA.png) at (20, 8):
    # - V134 < 4: Canonical "Thinking Loudly" 3-option comedy scene -> sets V134 = 4 (opens Gym 12!)
    # - V134 == 4: Points to Athenaeum Mind Hall Gym
    # - V134 == 5: Post-Gym Mindscape Seal scene (white Tone wash spanning full memory, :ch13_remember -> S135 ON, V134 = 6!)
    # - V134 >= 6: Quiet "The trial's in the morning." / post-Dawn line
    ilsa_ruby = (
        f'step = $game_variables[{V_CH13_STEP}].to_i\n'
        'if step < 4\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: You\'re thinking very loudly. Please stop."))\n'
        '  ch = pbMessage(_INTL("What do you think about?"), [_INTL("(Think about nothing)"), _INTL("(Think about Larch\'s tea)"), _INTL("(Think about Kestrel buying four eels)")], 1)\n'
        '  case ch\n'
        '  when 0\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: That\'s worse. Now it\'s just a hum."))\n'
        '  when 1\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,shocked]Ilsa: Oh, that\'s vile. Who does that to kelp?"))\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,angry]Ilsa: No— stop— you\'re thinking about it *more* now—"))\n'
        '  when 2\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,happy]Ilsa: ...Heh."))\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: I didn\'t laugh. Provosts don\'t laugh. You imagined it, loudly."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Ilsa Marr. Provost. Warden of the Mind Plate, which is upstairs, upside down."))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: My gym\'s through the Mind Hall doors across the east plaza. Do it quickly. I have a trial to host, and you have something in you I\'d like to look at afterwards, if you\'ll let me."))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: (quietly, putting her earmuffs straight) Someone sealed a memory in you. A long time ago. I can hear the seal. It\'s very well made."))\n'
        f'  $game_variables[{V_CH13_STEP}] = 4\n'
        '  pbSEPlay("Mining reveal", 80, 105)\n'
        '  pbMessage(_INTL("(The Athenaeum Mind Hall — Lucent Gym — is now open!)"))\n'
        'elsif step == 4\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: The Mind Hall is across the east plaza. Win the Candour Badge, then come back to this desk so we can look at that seal."))\n'
        'elsif step == 5\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Sit. Close your eyes. I\'ll be there. You won\'t see me. You\'ll feel me, like a hand on the back of a chair."))\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: It was a Ghost-type that sealed it. I can feel the shape of the curtain. Whoever asked it to do that loved you very much and was very frightened."))\n'
        '  if pbConfirmMessage(_INTL("Close your eyes and let Ilsa open the sealed memory?"))\n'
        '    $game_screen.start_tone_change(Tone.new(235, 235, 255, 0), 20)\n'
        '    pbWait(0.5)\n'
        '    pbMessage(_INTL("(White. Bells. Lower Crownhaven, AF 290 — eighteen Festival banners, and a child of five with your face on the chapel steps, holding a Choir ribbon.)"))\n'
        '    pbMessage(_INTL("Child: Mum\'s singing. Do you want to see the light? It\'s going to hurt."))\n'
        '    mem = pbMessage(_INTL("How do you answer?"), [_INTL("\\"Show me.\\""), _INTL("\\"I\'m scared too.\\""), _INTL("\\"...Not yet.\\"")], 1)\n'
        '    if mem == 0\n'
        '      pf_choose(:ch13_remember, :show) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,neutral]You: Show me."))\n'
        '      pbMessage(_INTL("Child: Okay. Hold my hand. Not too tight."))\n'
        '    elsif mem == 1\n'
        '      pf_choose(:ch13_remember, :scared) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,sad]You: I\'m scared too."))\n'
        '      pbMessage(_INTL("Child: (taking your hand anyway) I know. That\'s why I waited for you."))\n'
        '    else\n'
        '      pf_choose(:ch13_remember, :not_yet) if defined?(pf_choose)\n'
        '      pbMessage(_INTL("\\\\pf[PLAYER,sad]You: ...Not yet."))\n'
        '      pbMessage(_INTL("Child: Okay. I\'ll keep it. It\'s heavy, though. Don\'t leave it too long."))\n'
        '    end\n'
        '    if mem != 2\n'
        '      pbSEPlay("Mirror Crack", 85, 90)\n'
        '      pbMessage(_INTL("(Inside the chapel: a Choir in white, Ines singing in the front row, a white-robed man under a blazing eighteen-colour Crown — and behind the loft, hidden brass machines stamped with gold sunbursts.)"))\n'
        '      pbMessage(_INTL("(A crack like ice on a lake. White light splits the clear stone; a splinter drives into the child\'s chest; a veiled Ghost Warden throws herself over you; a calm voice says \'Find the child\'; a Mismagius draws darkness shut like a curtain.)"))\n'
        '    end\n'
        '    $game_screen.start_tone_change(Tone.new(-6, -8, 6, 8), 20)\n'
        '    pbWait(0.5)\n'
        f'    $game_switches[{S_CH13_MINDSCAPE}] = true\n'
        f'    $game_variables[{V_CH13_STEP}] = 6\n'
        '    pbMessage(_INTL("(You wake in the Reading Hall chair. Ilsa sits on the marble beside you, her earmuffs in her hands, white as chalk.)"))\n'
        '    if mem == 2\n'
        '      pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: You said \'not yet\'. That\'s allowed. Not everybody\'s ready to be five again."))\n'
        '      pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: I\'ll keep the door. It\'ll open by itself one day, somewhere worse. I\'m sorry about that."))\n'
        '    else\n'
        '      pbMessage(_INTL("\\\\pf[ILSA,sad]Ilsa: ...The man in white was my father. I\'ve known for ten years. I never said a word."))\n'
        '    end\n'
        '    pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: (putting her earmuffs back on) The trial\'s in the morning. Juno is waiting by the cloister reflecting pool east of the nave."))\n'
        '  end\n'
        'elsif step >= 10\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: Take the Secret Articles north to Cragholm and find Bastian Ore. He was there in AF 290 — he\'ll tell you what my father wrote around."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: The trial\'s in the morning. He\'ll be sitting at the top of the court in that white coat, presiding, and neither of us will say anything at all."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Provost Ilsa Marr',
        'at': [20, 8],
        'pages': [{
            'graphic': {'sprite': 'ILSA', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': ilsa_ruby}],
        }],
    })

    # EAST CLOISTER: JUNO & RALTS "VEIL" SCENE (V134 == 6 -> 7)
    juno_ruby = (
        f'step = $game_variables[{V_CH13_STEP}].to_i\n'
        'if step == 6\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,sad]Juno: Don\'t. I know. I look like a wedding that got lost. He\'s in a cell under this building. I\'ve written this speech eleven times — it says \'uncle\' in all of them."))\n'
        '  pbMessage(_INTL("(Her blossom veil stirs. A small white Ralts with a green bowl of hair peers out, its red horn glowing faintly.)"))\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Since the Threshold, I think. Ilsa says Ralts can feel when you\'re frightened, and they come closer instead of running away. That\'s backwards. I like it."))\n'
        '  ch = pbMessage(_INTL("What do you say to Juno?"), [_INTL("It\'s picked you."), _INTL("(Say nothing.)")], 1)\n'
        '  if ch == 0\n'
        '    pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: Has it? ...Then you\'re Veil. I name things after where they hide. It\'s a system."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[JUNO,happy]Juno: You\'re right, it\'s not my decision. ...Veil? Do you want to be Veil? It\'s nodding. Or shivering. I\'m counting it."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,sad]Juno: Uncle Rowan\'s ring still won\'t talk to me. Maybe Veil can teach me how to stop being scared."))\n'
        f'  $game_variables[{V_CH13_STEP}] = 7\n'
        '  pbMessage(_INTL("(Kaito is waiting in the cloister colonnade nearby. Rest at the Lucent Pokémon Center when you\'re ready for the morning of the Tribunal.)"))\n'
        'elsif step >= 7\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,neutral]Juno: Veil hasn\'t left my shoulder since it crawled out of the blossoms. Whatever happens in that glass dome, I won\'t read the speech shaking."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[JUNO,sad]Juno: I\'m sitting by the cloister water trying to cut this speech down from eleven drafts. Go talk to Provost Ilsa up on the reading dais first — she\'s been waiting for you."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Juno',
        'at': [32, 15],
        'pages': [{
            'graphic': {'sprite': 'JUNO', 'dir': 'up'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': juno_ruby}],
        }],
    })
    E.append({
        'type': 'event',
        'name': 'Juno Ralts Veil',
        'at': [33, 15],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'var': ['CH13_STEP', 7]},
                'graphic': {'sprite': 'Followers/RALTS', 'dir': 'left'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [
                    "Ralts peeks shyly from beside Juno's ribbon, its warm crimson horn pulsing softly against the cool cloister air.",
                ],
            },
        ],
    })

    # EAST CLOISTER: KAITO COLONNADE CHOICE (:ch13_kaito -> :encourage / :spare, gated at V134 >= 6!)
    kaito_ruby = (
        f'if $game_variables[{V_CH13_STEP}].to_i < 6\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: Provost Ilsa\'s waiting on the reading dais. Talk to me tonight after you\'ve finished with the Mind Hall."))\n'
        'elsif $game_self_switches[[344, @event_id, "A"]]\n'
        '  if (pf_choice(:ch13_kaito) == :encourage rescue false)\n'
        '    pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: A fist is a promise. When the clerk asks the Wardens\' row tomorrow, I\'ll stand."))\n'
        '  else\n'
        '    pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: ...Not tomorrow. Maybe one day, when the Accord can bear hearing it."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: You. Sit. Tomorrow they\'ll ask the Wardens if anyone has anything to add. Usually nobody does."))\n'
        '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: Fifteen years ago I did something on the Sovereign\'s order. Marrowgate. My Lucario knows. I could say it in the court, with him sitting there. Should I?"))\n'
        '  ch = pbMessage(_INTL("How do you answer Kaito?"), [_INTL("Say it."), _INTL("It isn\'t yours to carry alone. Not tomorrow.")], 1)\n'
        '  if ch == 0\n'
        '    pf_choose(:ch13_kaito, :encourage) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: ...Right. A fist is a promise. Don\'t make one you won\'t keep."))\n'
        '  else\n'
        '    pf_choose(:ch13_kaito, :spare) if defined?(pf_choose)\n'
        '    pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: ...Maybe. Maybe not tomorrow."))\n'
        '  end\n'
        '  $game_self_switches[[344, @event_id, "A"]] = true\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Kaito',
        'at': [35, 18],
        'pages': [{
            'graphic': {'sprite': 'KAITO', 'dir': 'left'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': kaito_ruby}],
        }],
    })

    # EAST CLOISTER: VESPER LINDQVIST (Optional Ch13 Octave Double FIRST -> then live pf_trial_talk(:VESPER_LUCENT)!)
    vesper_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("\\\\pf[VESPER,sad]Vesper: (hands trembling) The Choir says we were born lucky. After that tremor, I don\'t feel lucky."))\n'
        'elsif !$game_self_switches[[344, @event_id, "A"]]\n'
        '  pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: Quiet cloister, loud thoughts. Espeon and Umbreon have been itching for a Mindscape sparring double before the tribunal."))\n'
        '  if pbConfirmMessage(_INTL("Spar with Vesper of the Eevee Octave (Double Battle, Mindscape Field)?"))\n'
        '    setBattleRule("double")\n'
        '    setBattleRule("field", :MINDSCAPE)\n'
        '    if TrainerBattle.start(:OCTAVE_VESPER, "Vesper", 1)\n'
        '      $game_self_switches[[344, @event_id, "A"]] = true\n'
        '      if (pf_trial_ready?(:VESPER_LUCENT) rescue false)\n'
        '        pf_trial_talk(:VESPER_LUCENT)\n'
        '      else\n'
        '        pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: Clean harmony. Remember Lento out on the frozen Mirror Mere — the Octave is almost complete."))\n'
        '      end\n'
        '    end\n'
        '  elsif (pf_trial_ready?(:VESPER_LUCENT) rescue false)\n'
        '    pf_trial_talk(:VESPER_LUCENT)\n'
        '  end\n'
        'elsif (pf_trial_ready?(:VESPER_LUCENT) rescue false)\n'
        '  pf_trial_talk(:VESPER_LUCENT)\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[VESPER,neutral]Vesper: Listen for the seventh note out on Mirror Mere. The glass remembers every verse we sing."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Vesper (Ch13)',
        'at': [32, 9],
        'pages': [{
            'graphic': {'sprite': 'VESPER', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': vesper_ruby}],
        }],
    })
    E.append(_make_npc('Vesper Espeon', (33, 9), 'Followers/ESPEON', 'down', [
        "Vesper's Espeon hums a soft crystalline pitch that ripples across the cloister reflecting pool.",
    ]))

    # NW UNDERCROFT JAILER (Accepts WICK'S LETTER if carried!)
    jailer_ruby = (
        'if (pfm_has?(:WICKS_LETTER) rescue false) && !$game_self_switches[[344, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Undercroft Jailer: Hold on — is that wax seal from the Lantern Hollow?"))\n'
        '  pbMessage(_INTL("Undercroft Jailer: From Brother Wick? ...I\'ll see Rowan gets it in his cell below. I\'ll read it first. I\'m not a monster; I\'m a jailer."))\n'
        '  pfm_take(:WICKS_LETTER) if defined?(pfm_take)\n'
        '  pfm_set(:wicks_letter_delivered) if defined?(pfm_set)\n'
        '  $game_self_switches[[344, @event_id, "A"]] = true\n'
        'else\n'
        '  pbMessage(_INTL("Undercroft Jailer: These stone stairs drop down into the Sealed Stacks — the Concordance Original is kept under glass down there, and Super Nerd Lorimer refuses to leave the shelves."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Undercroft Jailer',
        'at': [8, 9],
        'pages': [{
            'graphic': {'sprite': 'trainer_WARDGUARD', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': jailer_ruby}],
        }],
    })

    # Additional Athenaeum Scholars & Solid Book/Orrery Plaques
    E.append(_make_npc('Lucent Student', (11, 18), 'NPC 05', 'left', [
        "Lucent Student: Provost Ilsa awards higher marks if your thoughts stay tidy in the Reading Hall.",
        "Lucent Student: Naturally, the instant I sit down for an exam, all I can think about is a Slowbro wearing reading glasses...",
    ]))
    E.append(_make_npc('Senior Archivist', (16, 20), 'trainer_SCIENTIST', 'right', [
        "Senior Archivist: Ten storeys of indexed treatises above us, and the Sealed Stacks beneath that northwest stair.",
        "Senior Archivist: If you head downstairs, keep your voice down — Lorimer treats every footstep as an overdue fine.",
    ]))
    E.append(_sign('Brass Orrery Pedestal', (25, 8),
                   "BRASS ORRERY OF THE EIGHTEEN PLATES — Slowly counter-rotating; its central clear-glass ring has a hairline crack."))
    E.append(_sign('Great Reading Ledger', (9, 17),
                   "ATHENAEUM CATALOGUE — 'Section IX: Reflections That Lag · Section XII: On the Nature of the Mindscape.'"))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E] + [(20, 24), (20, 9), (6, 8), (32, 16), (32, 10), (34, 18)]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 344 Great Reading Hall')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(20, 24), label='Map 344 Lucent Athenaeum - Great Reading Hall',
        exit_row=25, must_be_clear=[(20, 24), (6, 8)],
    )

    spec = {
        'id': 344,
        'name': 'Lucent Athenaeum - Great Reading Hall',
        'parent': 340,
        'bgm': 'Natural Park',
        'field': 'MINDSCAPE',
        'map_audio': {'bgm': 'Town - Antumbra', 'bgs': ''},
        'tone': [-6, -8, 6, 8],
        'metadata': {
            'ShowArea': True,
            'MapPosition': LUC_POS,
            'SnapEdges': True,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(344, Lr, spec, '344_lucent_athenaeum_reading_hall.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent Athenaeum - Great Reading Hall.\n')
    return Lr


# =================================================================================================
# 6. MAP 345 — LUCENT ATHENAEUM - SEALED STACKS (35x31, TS 59 PF Rejuv Manor, :MINDSCAPE)
# =================================================================================================
def build_345():
    W, H = 35, 31
    m = AthenaeumHall(W, H, seed=345, tid=TID_MANOR)
    R_ = m.room_box

    # ---- 1. Symmetrical Vaulted Underground Archive Crypt + Elevated Concordance Sanctum ----
    # North Elevated Concordance Sanctum (TER): gleaming ivory marble 'Y' under stained-glass oculus!
    R_(10, 4, 24, 12, TER, 'Y', 'H')
    # Central Vaulted Crypt Nave & Twin Sealed Stack Aisles (FLOOR): subterranean mahogany archive 'H' (0 outdoor starry windows!)
    R_(4, 13, 30, 24, FLOOR, 'H', 'H')
    # NW & NE Study Alcoves (FLOOR): subterranean mahogany archive 'H' (ZERO outdoor windows or hazard stripes!)
    R_(4, 9, 9, 14, FLOOR, 'H', 'H')
    R_(25, 9, 30, 14, FLOOR, 'H', 'H')
    # South Staircase Vestibule (FLOOR): x=13..21, y=24..28 -> exit stairs (16..18, 28)
    R_(13, 24, 21, 28, FLOOR, 'H', 'H')

    # Sculpted vaulted crypt chamfers
    m.mass_at([
        (10, 4), (24, 4),
        (4, 9), (30, 9),
        (4, 23), (4, 24), (5, 24),
        (29, 24), (30, 24), (30, 23),
        (13, 28), (14, 28), (15, 28), (19, 28), (20, 28), (21, 28),
    ])

    # Grand 5-wide Stone Crypt Staircase up to the Concordance Sanctum (x=15..19, y=12..14)
    m.stairs(15, 12, w=5, n=3, c='.')
    m.plan_cliffs(rows=3)

    # ---- 2. Deep Archive Stone, Ivory Concordance Dais & Sapphire Runners ----
    m.marble_floor(10, 6, 24, 11, 'plaza')
    m.marble_inlay(12, 6, 22, 10)
    m.marble_floor(14, 15, 20, 28, 'pave')
    m.marble_floor(4, 15, 13, 23, 'low')
    m.marble_floor(21, 15, 30, 23, 'low')
    m.marble_floor(4, 11, 9, 14, 'slate')
    m.marble_floor(25, 11, 30, 14, 'slate')

    m.rug('B', 16, 15, 18, 27, medallion=True)
    m.rug('B', 14, 6, 20, 10, medallion=True)

    # Ascending stone stairs along south exit threshold (16..18, 28)
    for sx, part in ((16, 'l'), (17, 'm'), (18, 'r')):
        m.late.append((1, sx, 28, P1('mn_stair_' + part)))

    # ---- 3. Concordance Original Vitrine, Sealed Book Vaults, Braziers & Ancient Columns ----
    # North Sanctum: Glass Vitrine Display Cases (16..18, 7), Oculus, Banners, Braziers, Orreries!
    m.on('mn_oculus', 16, 4)
    for bx, by in ((12, 4), (14, 4), (20, 4), (22, 4)):
        m.on('fw_ban_i', bx, by)
    m.late.append((1, 16, 7, P1('mn_case_l')))
    m.late.append((1, 17, 7, P1('mn_case_m')))
    m.late.append((1, 18, 7, P1('mn_case_r')))
    m.on('fw_brazier', 14, 7)
    m.on('fw_brazier', 20, 7)
    m.on('mn_candelabra', 11, 8)
    m.on('mn_candelabra', 23, 8)
    m.late.append((1, 11, 6, P1('mn_table_s')))
    m.late.append((2, 11, 6, P1('mn_globe')))
    m.on('pf_shrine', 21, 6)    # Secret Articles Stone Plaque stele (clean solid base (21..22, 8), clear of (23, 8) candelabra!)
    m.on('mn_mirror', 13, 6)

    # Vaulted Lower Archive Crypt: Towering double-sided sealed mahogany bookcases & marble columns!
    for bx, by in (
        (5, 15), (7, 15), (10, 15),
        (5, 19), (7, 19), (10, 19),
        (23, 15), (26, 15), (28, 15),
        (23, 19), (26, 19), (28, 19),
    ):
        m.on('mn_books2', bx, by)
    # West Unread Shelf alcove (5..6, 11) + East Archive Relic Shelf (27..28, 11)
    m.on('mn_books2', 5, 11)
    m.on('mn_books2', 27, 11)
    m.on('mn_books', 13, 15)
    m.on('mn_books', 21, 15)

    # Vaulted Stone Columns & Glowing Lantern Pedestals framing central crypt nave
    for x in (14, 20):
        for y in (16, 20, 24):
            m.on('nr_col', x, y)
    for bx, by in ((14, 26), (20, 26), (9, 17), (25, 17)):
        m.on('fw_brazier', bx, by)
    m.on('mn_candelabra', 12, 23)
    m.on('mn_candelabra', 22, 23)
    m.on('nr_ruin', 6, 22)
    m.on('nr_ruin', 26, 22)
    m.stamps.append(('mn_chandelier', 16, 8))
    m.stamps.append(('mn_chandelier', 16, 22))

    # ---- 4. Events (Warp <-> 344, Canonical [SUPERNERD, Lorimer], Vitrine, Secret Plaque, ALAKAZITE, Items!) ----
    E = m.events
    for sx in (16, 17, 18):
        E.append({
            'type': 'warp',
            'name': f'Up to Great Reading Hall {sx}',
            'at': [sx, 28],
            'to': {'map': 344, 'x': 6, 'y': 8, 'dir': 'down'},
            'se': 'Door exit',
        })

    # CANONICAL TRAINER: [SUPERNERD, Lorimer] (pbs/trainers.txt:24305!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(3)',
        'at': [17, 19],
        'sight': 3,
        'dir': 'down',
        'sprite': 'trainer_SUPERNERD',
        'trainer': ['SUPERNERD', 'Lorimer'],
        'intro': "Lorimer: Shh! Nobody reads the Sealed Stacks without a Provost's stamp — and a Mindscape battle to prove you won't crack!",
        'after': "Lorimer: Shh. ...No, go on, I've already lost. The Concordance vitrine is straight up the north steps.",
        'rules': ['setBattleRule("field", :MINDSCAPE)'],
    })

    # Concordance Original Vitrine (solid glass cases 16..18, 7)
    for vx, sfx in ((16, ' West'), (17, ''), (18, ' East')):
        E.append(_sign(
            f'Concordance Original Vitrine{sfx}', (vx, 7),
            "THE CONCORDANCE ORIGINAL (AF 1) — Eighteen Plates bound under one clear stone, inked in silver on vellum that never yellows. Near the back, two folio leaves have been cleanly razored out."
        ))

    # Secret Articles Stone Plaque (clean solid shrine base (21, 8))
    E.append(_sign(
        'Secret Articles Plaque', (21, 8),
        "SEALED ARCHIVE TABLET — 'Article XIX (\"One in Keeping\"): Reserved strictly to the Sovereign's Desk and the Provost of Lucent. No transcript shall leave these vaults.'"
    ))

    # Unread Shelf Plaque (solid bookcase base (5..6, 12))
    E.append(_sign(
        'Unread Shelf Plaque', (6, 12),
        "THE UNREAD SHELF — 'Every volume here was catalogued backwards so no reader could ever finish the final chapter.'"
    ))

    # Live ALAKAZITE Mega Stone Hook (design/TRIAL_EVENTS.yaml:394 — 12+ Badges, bag-full safe!)
    alakazite_ruby = (
        'if $player && $player.badge_count >= 12\n'
        '  got = if defined?(pf_mega_stone)\n'
        '    pf_mega_stone(:ALAKAZITE, "Behind the last book nobody ever read, a stone that seems to read you.")\n'
        '  else\n'
        '    pbReceiveItem(:ALAKAZITE)\n'
        '  end\n'
        '  if got\n'
        '    $game_self_switches[[345, @event_id, "A"]] = true\n'
        '    $game_map.need_refresh = true\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Behind the last uncut folio pulses a faint violet Mega Stone — it resists your grasp, waiting for the bearer of Lucent\'s Candour Badge (12 Badges)."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Mega Stone: ALAKAZITE',
        'at': [8, 12],
        'pages': [
            {
                'graphic': {'sprite': 'Object ball', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': alakazite_ruby}],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })

    # Atmospheric Crypt Companion & Scholar
    E.append(_make_npc('Vault Sinistea', (28, 13), 'Followers/SINISTEA', 'left', [
        "Sinistea drifts silently above an antique silver saucer, keeping watch over centuries of sealed parchment.",
    ]))

    # Canonical Sealed Stacks Treasure Pickups (hidden=False explicit; hidden item L2 == 0!)
    E.append(_visible_item((5, 22), 'SPELLTAG'))
    E.append(_visible_item((29, 22), 'TWISTEDSPOON'))
    E.append(_visible_item((25, 12), 'EXPCANDYL'))
    E.append(_hidden_item((13, 10), 'STARPIECE'))

    m.paint()
    m.L[2, 10, 13] = 0   # Guarantee L2 == 0 over hidden STARPIECE!

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    ev_pts = [tuple(e['at']) for e in E] + [(17, 27), (17, 23), (17, 10), (8, 13), (5, 21), (29, 21)]
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 345 Sealed Stacks')
    _verify_map_strict(
        Lr, TID_MANOR, E, start=(17, 27), label='Map 345 Lucent Athenaeum - Sealed Stacks',
        exit_row=28, must_be_clear=[(17, 27)],
    )

    spec = {
        'id': 345,
        'name': 'Lucent Athenaeum - Sealed Stacks',
        'parent': 344,
        'bgm': 'Cave',
        'field': 'MINDSCAPE',
        'map_audio': {'bgm': 'Dungeon - Ruins', 'bgs': ''},
        'tone': [-22, -24, 6, 20],
        'metadata': {
            'ShowArea': True,
            'MapPosition': LUC_POS,
            'BattleBack': 'cave1',
            'SnapEdges': True,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    _write_spec(345, Lr, spec, '345_lucent_athenaeum_sealed_stacks.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Lucent Athenaeum - Sealed Stacks.\n')
    return Lr


# =================================================================================================
# 7. MAP 346 — THE SPECULUM - MIRROR CITY (46x44, TS 60, Outdoor, :INVERSE, rubric: true)
# =================================================================================================
def build_346():
    W, H = 46, 44
    m = City(W, H, 346, base='l')
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Surreal Upside-Down Mirror-Sky Terraces Over Cracked-Glass Void (Asymmetric!) ----
    m.cls[:, :] = 'x'; m.ht[:, :] = 0

    # North Mirror-Gate Avenue -> 347 Palace of Glass (x=20..24, y=0..6 -> warps at (21..23, 0)!)
    m.cls[0:7, 20:25] = 'q'; m.ht[0:7, 20:25] = 3
    # Upper North Mirror-Sky Terrace (ht=3, y=6..15, x=9..33 — asymmetric cracked edges, 0 walled-off pockets!)
    m.cls[6:16, 9:34] = 'l'; m.ht[6:16, 9:34] = 3
    m.cls[6:10, 9:13] = 'x'; m.ht[6:10, 9:13] = 0       # Cracked NW abyssal wedge!
    m.rect(16, 7, 17, 8, 'q')
    m.rect(20, 6, 5, 2, 'q')    # Seamless white-marble flow from Mirror-Gate Avenue onto Upper Terrace!

    # Central Speculum Mirror-Plaza & Staggered Wings (ht=2, y=16..35, x=5..40)
    m.cls[16:36, 5:41] = 'l'; m.ht[16:36, 5:41] = 2
    m.cls[28:36, 37:41] = 'x'; m.ht[28:36, 37:41] = 0   # Asymmetric SE cracked-glass cliff!
    m.cls[16:23, 5:9] = 'x'; m.ht[16:23, 5:9] = 0       # Clean NW mirror-cliff cut flush with west garden (0 trapped cells!)
    m.rect(14, 19, 18, 12, 'q')
    m.rect(9, 23, 28, 4, 'q')

    # South Mirror-Arch Arrival Pier (ht=2, x=17..27, y=35..41 -> warps at (21..23, 40)!)
    m.cls[35:42, 17:28] = 'q'; m.ht[35:42, 17:28] = 2

    # Staggered Twin Marble Staircases bridging Upper (ht=3) <-> Central (ht=2)
    m.stairs(16, 15, w=4, n=3, kit_rows=3, c='q')
    m.stairs(27, 15, w=3, n=3, kit_rows=3, c='q')
    m.plan_cliffs(rows=3)

    # Shimmering Crystalline Reflecting Pools (Still water 'w', staggered asymmetrically!)
    m.rect(10, 29, 5, 4, 'w')     # SW Mirror Basin (10..14, 29..32)
    m.rect(32, 20, 5, 4, 'w')     # East Mirror Basin (32..36, 20..23)
    m.rect(13, 10, 3, 3, 'w')     # NW Upper Reflecting Pool (13..15, 10..12)

    # Surreal Violet & Blue Dream-Tree Garden Parterres (100% reachable!)
    m.rect(6, 23, 3, 7, '.')
    m.rect(33, 26, 4, 5, '.')

    # ---- 2. Reflected Architecture, Great Speculum Fountain, Three Panes & Violet Crystals ----
    m.put('lb_lab', 9, 19)        # x=9..15, y=19..24 -> Reflected Glass Observatory (door (12, 24))
    m.put('lb_t4b', 16, 7)        # x=16..19, y=7..13 -> Upper Mirror Spire West (door (18, 13))
    m.put('lb_t6b', 27, 7)        # x=27..32, y=7..12 -> Upper Mirror Spire East (door (30, 12))
    m.put('lb_t6b', 27, 27)       # x=27..32, y=27..32 -> Reflected Archive Hall (door (30, 32))

    # Central Great Speculum Fountain & Inverted Astrolabe Sunburst
    _place_arch(m, 'lm_fountain', 20, 19)     # x=20..25, y=19..23 — gleaming crystalline fountain!
    m.put('lm_sun', 20, 26, force=True)       # x=20..24, y=26..30 — inverted astrolabe floor!

    # THE THREE PANES OF THE SPECULUM centered cleanly in the open 7-wide Upper Mirror Gallery (x=20..26, clear of spires & stairs!)
    _place_arch(m, 'lm_holo', 21, 12, force_z1_bot=True)   # First Pane (base (21, 14))
    _place_arch(m, 'lm_holo', 23, 12, force_z1_bot=True)   # Second Pane (base (23, 14))
    _place_arch(m, 'lm_holo', 25, 12, force_z1_bot=True)   # THIRD PANE (base (25, 14) -> live pf_trial_talk(:THIRD_PANE)!)

    # South & North Mirror-Arch Braziers, Columns & Crystalline Accents (100% grounded on solid marble / cheek walls!)
    braziers_346 = []
    _place_brazier(m, 19, 38, braziers_346)
    _place_brazier(m, 25, 38, braziers_346)
    _place_brazier(m, 20, 7, braziers_346)
    _place_brazier(m, 24, 7, braziers_346)
    for cx, cy in ((18, 39), (26, 39), (15, 25), (30, 25), (10, 12), (15, 8), (17, 19), (28, 19), (38, 17)):
        _place_arch(m, 'cr_purple_t' if (cx + cy) % 2 == 0 else 'cr_blue_t', cx, cy)
    for px, py in ((20, 2), (24, 2), (17, 35), (27, 35), (18, 25), (26, 25)):
        _place_arch(m, 'nr_col', px, py)
    _place_arch(m, 'lm_ring', 17, 29)
    _place_arch(m, 'lm_ring', 36, 17)         # Antumbra mirror-ring shrine on east crystal terrace!
    _place_arch(m, 'lm_news', 17, 22)         # Base (17, 23) -> Antumbra Trials Board!
    _place_arch(m, 'pf_signpost', 24, 36)     # Base (24, 37) -> South Speculum Sign
    _place_arch(m, 'pf_signpost', 25, 7)      # Base (25, 8)  -> Palace of Glass North Sign (solid marble, clear of parapet!)

    # Brass-Cyan Geometric Inlays
    inlays = set()
    for y in range(1, 15):
        inlays.add((22, y))
    for y in range(24, 40):
        inlays.add((22, y))
    for x in range(11, 32):
        inlays.add((x, 25))
    for x in range(16, 31):
        inlays.add((x, 32))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'lqp' and not m.taken[pt[1], pt[0]]])

    # Seal EVERY cliff-rim border cleanly (ZERO unguarded border leaks!)
    # North Mirror-Gate corridor cheek rails (x=20 & x=24, y=0..5 -> respects grounded nr_col at (20,2)&(24,2)!)
    for ry in range(0, 6):
        if not m.taken[ry, 20]:
            m.over.append((1, 20, ry, P1('nr_wall_v'))); m.taken[ry, 20] = True
        if not m.taken[ry, 24]:
            m.over.append((1, 24, ry, P1('nr_wall_v'))); m.taken[ry, 24] = True
    # South Mirror-Arch pier border (y=41 sealed; x=17 & x=27 sealed -> leaves ONLY walk-on portal (21..23, 40)!)
    for rx in range(17, 28):
        if not m.taken[41, rx]:
            m.over.append((1, rx, 41, P1('lm_bollard' if rx in (17, 20, 24, 27) else 'lm_railing_m')))
            m.taken[41, rx] = True
    for ry in range(35, 41):
        for rx in (17, 27):
            if not m.taken[ry, rx]:
                m.over.append((1, rx, ry, P1('nr_wall_v'))); m.taken[ry, rx] = True
    # Outer terrace rim balustrades
    for rx in range(13, 34):
        if rx not in (21, 22, 23) and not m.taken[6, rx] and m.cls[6, rx] != 'x' and not m.cliff[6, rx]:
            m.over.append((1, rx, 6, P1('lm_bollard' if rx % 5 == 0 else 'lm_railing_m')))
            m.taken[6, rx] = True
    for rx in range(5, 37):
        if rx not in range(18, 27) and not m.taken[35, rx] and m.cls[35, rx] != 'x' and not m.cliff[35, rx]:
            m.over.append((1, rx, 35, P1('lm_bollard' if rx % 4 == 0 else 'lm_railing_m')))
            m.taken[35, rx] = True
    for ry in range(16, 35):
        if not m.taken[ry, 5] and m.cls[ry, 5] != 'x' and not m.cliff[ry, 5]:
            m.over.append((1, 5, ry, P1('nr_wall_v'))); m.taken[ry, 5] = True
        if not m.taken[ry, 40] and m.cls[ry, 40] != 'x' and not m.cliff[ry, 40]:
            m.over.append((1, 40, ry, P1('nr_wall_v'))); m.taken[ry, 40] = True

    # ---- 3. Events (Bidirectional Warps <-> 340 & 347, Live Antumbra Trials, Eerie Reflection NPCs!) ----
    E = m.events
    # South Mirror-Arch Descent Portal -> 340 Athenaeum Quarter (6, 11, down)
    for px in (21, 22, 23):
        E.append({
            'type': 'warp',
            'name': f'Mirror-Arch Descent to Lucent {px}',
            'at': [px, 40],
            'to': {'map': 340, 'x': 6, 'y': 11, 'dir': 'down'},
            'se': 'Door exit',
        })
    # North Mirror-Gate Avenue -> 347 Palace of Glass - Gate of Veils (18, 26, up)
    for px in (21, 22, 23):
        E.append({
            'type': 'warp',
            'name': f'To Palace of Glass Gate {px}',
            'at': [px, 0],
            'to': {'map': 347, 'x': 18, 'y': 26, 'dir': 'up'},
            'se': 'Door enter',
        })

    # LIVE ANTUMBRA TRIALS HOOKS (design/TRIAL_EVENTS.yaml:397-407!)
    saffi_ruby = (
        'if (pf_trial_ready?(:SAFFI_SPECULUM) rescue false)\n'
        '  pf_trial_talk(:SAFFI_SPECULUM)\n'
        'elsif defined?(pf_trial_board)\n'
        '  pbMessage(_INTL("Lector Saffi Ivarne: Welcome to the Speculum — Lucent\'s mirrored half. Every reflection signs the Rite a beat late."))\n'
        '  pf_trial_board(:ANTUMBRA)\n'
        'else\n'
        '  pbMessage(_INTL("Lector Saffi Ivarne: In the third pane of the Speculum, every reflection smiles. Including the people who don\'t."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Lector Saffi',
        'at': [18, 24],
        'pages': [{
            'graphic': {'sprite': 'trainer_PSYCHIC_F', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': saffi_ruby}],
        }],
    })

    third_pane_ruby = (
        'if (pf_trial_ready?(:THIRD_PANE) rescue false)\n'
        '  pf_trial_talk(:THIRD_PANE)\n'
        'else\n'
        '  pbMessage(_INTL("THE THIRD PANE OF THE SPECULUM — Your reflection looks back from the silvered glass. Only one mouth — though it blinks half a second after you do."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Third pane',
        'at': [25, 14],
        'pages': [{'trigger': 'action', 'commands': [{'script': third_pane_ruby}]}],
    })
    E.append(_sign('First Pane', (21, 14),
                   "THE FIRST PANE — Shows Lucent right-side up beneath your boots, miniature figures walking across the marble plaza far below."))
    E.append(_sign('Second Pane', (23, 14),
                   "THE SECOND PANE — Shows what stood here five minutes ago. An empty reflection of your own coat is still turning the corner."))
    E.append({
        'type': 'event',
        'name': 'Antumbra Trials Board',
        'at': [17, 23],
        'pages': [{'trigger': 'action', 'commands': [
            {'script': 'if defined?(pf_trial_board); pf_trial_board(:ANTUMBRA); else; pbMessage(_INTL("ANTUMBRA RITE OF REFLECTION — Consult Lector Saffi Ivarne.")); end'}
        ]}],
    })

    # Postgame Registry Hook: Dask & Ilsa at the Speculum (invisible until S160 & S270; trigger='touch' Page 0 -> 0 Confirm/A hijack!)
    E.append({
        'type': 'event',
        'name': 'Dask and Ilsa',
        'at': [22, 10],
        'pages': [
            {'trigger': 'touch', 'commands': []},
            {
                'cond': {'switch': 160, 'switch2': 270},
                'graphic': {'sprite': 'DASK', 'dir': 'down'},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': 'pf_trial_talk(:PG_DASK_ILSA) if defined?(pf_trial_talk)'}],
            },
        ],
    })

    # Solid Signs & Reflected Building Plaques
    E.append(_sign('Speculum South Sign', (24, 37),
                   "THE SPECULUM — MIRROR CITY (INVERSE FIELD). ↓ Mirror-Arch Descent to Lucent · ↑ Palace of Glass - Gate of Veils."))
    E.append(_sign('Palace Gate Sign', (25, 8),
                   "↑ PALACE OF GLASS — GATE OF VEILS. Seat of Archseer Imre Dask & the Veiled Synod."))
    E.append(_sign('Reflected Observatory Plaque', (12, 24),
                   "YROTARESBO — The lettering reads properly only if you view it in the puddle beside the steps."))
    E.append(_sign('Reflected Spire West Plaque', (18, 13),
                   "SPIRE OF FIRST REFLECTIONS — Shadows here point straight toward the streetlamps."))
    E.append(_sign('Reflected Spire East Plaque', (30, 12),
                   "HALL OF BACKWARD ECHOES — Answers are archived three minutes before the question is asked."))
    E.append(_sign('Reflected Archive Plaque', (30, 32),
                   "THE INVERTED READING ROOM — Every book begins with its last word."))

    # Eerie Antumbra Reflection NPCs (Lag & Giratina's Six Wings!)
    E.append(_make_npc('Reflected Scholar', (19, 34), 'trainer_REFLECTION', 'right', [
        "Reflected Scholar: Don't stare straight down between the paving stones.",
        "Reflected Scholar: The people walking on the underside of the sky down in Lucent hate being watched from above.",
    ]))
    E.append(_make_npc('Lagging Double', (29, 25), 'trainer_REFLECTION', 'left', [
        "Lagging Double: You greeted me four paces ago, didn't you? Forgive me — reflections run half a beat slow whenever the Glass gets thin.",
        "Lagging Double: Wait until you reach the Palace of Glass north of here. Inside the Hall of Mirrors, some reflections lag a whole minute behind.",
    ]))
    E.append(_make_npc('Inverse Tactician', (13, 27), 'trainer_PSYCHIC_M', 'right', [
        "Inverse Tactician: Up here in The Speculum, the Mind Plate twists the air into an Inverse Field!",
        "Inverse Tactician: Every immunity breaks, every resistance turns super effective, and super-effective hits fizzle out. Rethink everything you learned below!",
    ]))
    E.append(_make_npc('Wing-Watcher', (33, 18), 'NPC 24', 'down', [
        "Wing-Watcher: Look at the edge of the mirror-pool, never the center.",
        "Wing-Watcher: Six black wings, folded like shutters behind the glass. Look straight at the water and there's nothing there at all.",
    ]))
    E.append(_make_npc('Mirror-Glass Artisan', (12, 13), 'NPC 18', 'right', [
        "Artisan: Archseer Dask says the Glass is thinner this year than when he was a boy. Something on Velmora's side is pulling — and something behind ours is pulling back.",
    ]))
    fault_watcher_ruby = (
        f'if $game_switches[{S_CH13_FAULT}]\n'
        '  pbMessage(_INTL("Sky-Lector: Did you feel the Fault? A hairline fissure split straight across the Speculum\'s underside — whole colonnades broke loose into the Shattered Sky!"))\n'
        'else\n'
        '  pbMessage(_INTL("Sky-Lector: Walk straight north through the Mirror-Gate Avenue to reach the Palace of Glass. The Veiled Synod watches every step from the Gate of Veils."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Sky-Lector',
        'at': [29, 13],
        'pages': [{
            'graphic': {'sprite': 'NPC 27', 'dir': 'left'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': fault_watcher_ruby}],
        }],
    })
    E.append(_make_npc('Mirror Umbreon', (16, 31), 'Followers/UMBREON', 'up', [
        "Umbreon's golden rings glow pale silver against the inverted sky-city tiles.",
    ]))
    E.append(_make_npc('Mirror Mismagius', (36, 24), 'Followers/MISMAGIUS', 'left', [
        "Mismagius drifts quietly above the crystal basin, humming a lullaby that sounds familiar from somewhere you can't quite place.",
    ]))

    # Visible Items (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((10, 14), 'DUSKBALL'))
    E.append(_visible_item((34, 33), 'RARECANDY'))
    E.append(_hidden_item((24, 33), 'STARPIECE'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in (21, 22, 23) for y in range(0, 15)}
        | {(x, y) for x in (21, 22, 23) for y in range(25, 41)}
        | {(x, y) for x in range(15, 21) for y in range(14, 20)}
        | {(x, y) for x in range(26, 31) for y in range(14, 20)}
        | {(x, y) for x in range(10, 32) for y in (24, 25, 26)}
        | {(x, y) for x in range(26, 36) for y in (33, 34)}
    )

    # Lamps, Benches, Planters & Surreal Violet/Blue Dream Trees
    for x, y in ((15, 33), (28, 34), (12, 26), (31, 17), (15, 13), (32, 14)):
        if m.free(x, y - 2, 1, 3, on='lqp') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for x, y in ((19, 36), (25, 36), (20, 10), (24, 10)):
        m.try_put('lm_bannerlamp_w', x, y, on='lqp')
    for nm, x, y in (
        ('lm_bench', 16, 26), ('lm_bench', 27, 26), ('lm_bench', 20, 34),
        ('lm_planter', 15, 14), ('lm_planter', 31, 14), ('lm_topiary', 16, 23), ('lm_topiary', 29, 23),
        ('lm_clock', 30, 22),
    ):
        m.try_put(nm, x, y, on='lqp')
    for nm, x, y in (
        ('nt_tree_purp', 6, 23), ('nt_azalea1', 7, 28), ('nt_azalea2', 6, 29),
        ('nt_tree_blue', 33, 26), ('nt_azalea2', 33, 30), ('nt_azalea1', 35, 30),
    ):
        m.try_put(nm, x, y, on='.')

    _scatter_wear_out(m, n_per_100=26, on='lqp', seed=346, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=20, seed=346, on='.')
    _dress_roofs_out(m, seed=346)
    _dress_mirror_void(m, seed=346, density_l1=0.25, density_l2=0.58)
    _dress_water_glints(m, seed=346)
    _paint_sunburst(m, 20, 26)
    m.L[2, 33, 24] = 0   # L2 == 0 over hidden STARPIECE!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_OUT)
    _seal_doors(Lr, TID_OUT, [(12, 24), (18, 13), (30, 12), (30, 32)])
    _assert_braziers_intact(Lr, TID_OUT, braziers_346, 'Map 346 The Speculum')

    ev_pts = [tuple(e['at']) for e in E] + [(22, 39), (22, 1), (18, 25), (25, 15)]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 346 The Speculum')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(22, 39), label='Map 346 The Speculum - Mirror City',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(22, 39), (22, 1)],
    )

    spec = {
        'id': 346,
        'name': 'The Speculum - Mirror City',
        'parent': 340,
        'bgm': 'Radio - Lullaby',
        'field': 'INVERSE',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 40},
        'tone': [-14, -18, 22, 16],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': LUC_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(346, Lr, spec, '346_speculum_mirror_city.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): The Speculum - Mirror City.\n')
    return Lr


# =================================================================================================
# 8. MAP 347 — PALACE OF GLASS - GATE OF VEILS (36x28, TS 60, Outdoor, :INVERSE, rubric: true)
# =================================================================================================
def build_347():
    W, H = 36, 28
    m = City(W, H, 347, base='l')
    m.ht[:] = 2
    m.roof_kind = 'S'

    # ---- 1. Monumental Mirrored Gatehouse Terrace Over Mirror-Fog Chasm ----
    m.cls[:, :] = 'x'; m.ht[:, :] = 0

    # North Elevated Palace Gatehouse Terrace (ht=3, x=11..24, y=4..12 — flush jewel plinth around lb_council, 0 isolated alleys!)
    m.cls[4:13, 11:25] = 'q'; m.ht[4:13, 11:25] = 3
    # Main Gate of Veils Forecourt & East Crypt Courtyard (ht=2, x=3..33, y=13..24 — asymmetric!)
    m.cls[13:25, 3:34] = 'l'; m.ht[13:25, 3:34] = 2
    m.cls[13:16, 3:7] = 'x'; m.ht[13:16, 3:7] = 0       # Asymmetric NW mirror-cliff cut!
    m.cls[21:25, 3:6] = 'x'; m.ht[21:25, 3:6] = 0       # Asymmetric SW mirror-cliff cut!
    m.cls[13:18, 32:34] = 'x'; m.ht[13:18, 32:34] = 0   # Sculpted NE cliff cut behind Crypt Pavilion (0 trapped tiles!)
    # South Mirror-Gate Avenue -> 346 The Speculum (x=16..20, y=24..27 -> warps at (17..19, 27)!)
    m.cls[24:28, 16:21] = 'q'; m.ht[24:28, 16:21] = 2

    # Grand 5-wide Marble Palace Staircase (x=16..20, y=12..14)
    m.stairs(16, 12, w=5, n=3, kit_rows=3, c='q')
    m.plan_cliffs(rows=3)

    # Central Processional Marble Forecourt, West Reflecting Basin & East Crypt Apron
    m.rect(13, 15, 11, 9, 'q')
    m.rect(24, 18, 8, 5, 'q')
    m.rect(4, 17, 7, 3, 'w')     # West Reflecting Cloister Basin (4..10, 17..19 — 100% clear of y=16 north cliff cap!)
    m.rect(7, 20, 5, 4, '.')     # SW Violet Crystal Garden Parterre (5x4 so 3x4 nt_tree_purp spawns cleanly!)

    # ---- 2. LOCKED PALACE GATEHOUSE (18, 9) & LOCKED EAST CRYPT PAVILION (28, 18)! ----
    # GRAND PALACE OF GLASS GATEHOUSE (lb_council 12x6 at (12, 4) -> door at EXACT LOCKED (18, 9)!)
    m.put('lb_council', 12, 4)
    # EAST COURTYARD CRYPT PAVILION (lb_lab 7x6 at (25, 13) -> door at EXACT LOCKED (28, 18)!)
    m.put('lb_lab', 25, 13)

    # Intact Braziers, Mirror-Glass Columns, Crystals, Sunburst & Dask's Proclamation Stele
    braziers_347 = []
    _place_brazier(m, 15, 9, braziers_347)    # Palace gatehouse west brazier
    _place_brazier(m, 21, 9, braziers_347)    # Palace gatehouse east brazier
    _place_brazier(m, 26, 18, braziers_347)   # Crypt pavilion west brazier
    _place_brazier(m, 30, 18, braziers_347)   # Crypt pavilion east brazier
    _place_arch(m, 'lm_pillar', 11, 8)        # Flush West Palace shoulder column (leaves x=12..24 open!)
    _place_arch(m, 'lm_pillar', 24, 8)        # Flush East Palace shoulder column
    _place_arch(m, 'lm_statue', 13, 15)       # Forecourt sentinel statue (west of grand stairs)
    _place_arch(m, 'lm_statue', 22, 15)       # Forecourt sentinel statue (east of grand stairs)
    _place_arch(m, 'nr_col', 15, 22)
    _place_arch(m, 'nr_col', 21, 22)
    _place_arch(m, 'nr_col', 12, 16)
    _place_arch(m, 'lm_ring', 8, 14)          # Mirror-ring shrine overlooking the West Reflecting Basin!
    _place_arch(m, 'lm_news', 14, 20)         # Base (14, 21) -> Archseer Dask's Proclamation Tablet!
    _place_arch(m, 'pf_signpost', 24, 19)     # Base (24, 20) -> Undercroft of Echoes Stele!
    _place_arch(m, 'pf_signpost', 20, 22)     # Base (20, 23) -> Gate of Veils South Sign (solid marble, clear of parapet!)
    for cx, cy in ((12, 10), (23, 10), (11, 20), (32, 21)):
        _place_arch(m, 'cr_blue_t' if (cx + cy) % 2 == 0 else 'cr_purple_t', cx, cy)
    m.put('lm_sun', 16, 17, force=True)

    # Brass-Cyan Processional Inlays
    inlays = set()
    for y in range(15, 27):
        inlays.add((18, y))
    for x in range(12, 30):
        inlays.add((x, 20))
    for x in range(14, 23):
        inlays.add((x, 11))
    m.inlay([pt for pt in sorted(inlays) if m.cls[pt[1], pt[0]] in 'lqp' and not m.taken[pt[1], pt[0]]])

    # Sealed Perimeter Balustrades & South Avenue Cheek Rails (ZERO border leaks!)
    for ry in range(25, 28):
        m.over.append((1, 16, ry, P1('nr_wall_v'))); m.taken[ry, 16] = True
        m.over.append((1, 20, ry, P1('nr_wall_v'))); m.taken[ry, 20] = True
    for rx in range(11, 26):
        if not m.taken[4, rx] and m.cls[4, rx] != 'x' and not m.cliff[4, rx]:
            m.over.append((1, rx, 4, P1('lm_bollard' if rx % 4 == 0 else 'lm_railing_m')))
            m.taken[4, rx] = True
    for rx in range(6, 34):
        if rx not in (17, 18, 19) and not m.taken[24, rx] and m.cls[24, rx] != 'x' and not m.cliff[24, rx]:
            m.over.append((1, rx, 24, P1('lm_bollard' if rx in (8, 14, 22, 28, 33) else 'lm_railing_m')))
            m.taken[24, rx] = True
    for ry in range(18, 25):
        if not m.taken[ry, 33] and m.cls[ry, 33] != 'x' and not m.cliff[ry, 33]:
            m.over.append((1, 33, ry, P1('nr_wall_v'))); m.taken[ry, 33] = True
    for ry in range(16, 21):
        if not m.taken[ry, 3] and m.cls[ry, 3] != 'x' and not m.cliff[ry, 3]:
            m.over.append((1, 3, ry, P1('nr_wall_v'))); m.taken[ry, 3] = True

    # ---- 3. Events (EXACT LOCKED WARPS TO 348 & 355, Bidirectional Warp <-> 346, Synod Sentries!) ----
    E = m.events

    # EXACT LOCKED WARP 1: Grand Palace Gatehouse Door at (18, 9) -> 348 Hall of Mirrors (2, 8, right)!
    # Arrival tile on 347 is (18, 10, down) — strictly verified clear!
    E.append({
        'type': 'event',
        'name': 'Palace of Glass Gatehouse Door (348)',
        'at': [18, 9],
        'pages': [{
            'trigger': 'touch',
            'through': True,
            'commands': _guarded_transfer(
                348, 2, 8, 'right',
                "Veiled Synod Sentry: Archseer Imre Dask's Hall of Mirrors is still aligning its panes. Step back to the Gate of Veils until the reflection settles."
            ),
        }],
    })

    # EXACT LOCKED WARP 2: East Courtyard Crypt Arch at (28, 18) -> 355 Undercroft of Echoes (16, 28, up)!
    # Arrival tile on 347 is (28, 19, down) — strictly verified clear!
    E.append({
        'type': 'event',
        'name': 'Undercroft of Echoes Crypt Arch (355)',
        'at': [28, 18],
        'pages': [{
            'trigger': 'touch',
            'through': True,
            'commands': _guarded_transfer(
                355, 16, 28, 'up',
                "Crypt Keeper: The stair down into the Undercroft of Echoes is fogged over with mirror-frost right now. Give the echoes a moment to quiet."
            ),
        }],
    })

    # South Gate Avenue -> 346 The Speculum - Mirror City (22, 1, down)
    for px in (17, 18, 19):
        E.append({
            'type': 'warp',
            'name': f'To Speculum Mirror City {px}',
            'at': [px, 27],
            'to': {'map': 346, 'x': 22, 'y': 1, 'dir': 'down'},
            'se': 'Door exit',
        })

    # Solid Proclamation Tablet & Stele Signs
    E.append(_sign(
        'Archseer Dask Proclamation Tablet', (14, 21),
        "PROCLAMATION OF ARCHSEER IMRE DASK — 'Behind, welcome. Welcome, behind. He who crosses the Glass leaves one shadow on the shore and carries two into the Hall of Mirrors.'"
    ))
    E.append(_sign(
        'Undercroft Warning Stele', (24, 20),
        "UNDERCROFT OF ECHOES — Below this glass pavilion sleep the reflections of the dead. Never answer a voice calling your name from behind."
    ))
    E.append(_sign(
        'Gate of Veils South Sign', (20, 23),
        "PALACE OF GLASS — GATE OF VEILS. ↑ Hall of Mirrors & Veiled Throne · → Undercroft of Echoes · ↓ The Speculum."
    ))

    # Veiled Synod Sentries, Archseer Dask's Reflection, Crypt Keeper & Guardian Aegislash
    E.append(_make_npc('Veiled Synod Sentry West', (15, 15), 'trainer_CANTOR', 'down', [
        "Synod Sentry: Beyond the Gatehouse doors stretches the Hall of Mirrors, where your reflection walks two beats behind your boots.",
        "Synod Sentry: Archseer Imre Dask and the ring of Synod seats await at the far end inside the Veiled Throne.",
    ]))
    E.append(_make_npc('Veiled Synod Sentry East', (21, 15), 'trainer_CANTOR', 'down', [
        "Synod Sentry: Keep your gaze forward when entering the Palace of Glass. Even our own guards count their reflections twice before changing watch.",
    ]))
    E.append(_make_npc('Crypt Keeper', (31, 21), 'NPC 23', 'left', [
        "Crypt Keeper: That domed glass pavilion opens onto the Undercroft of Echoes.",
        "Crypt Keeper: People from all seven kingdoms come here hoping to see someone they lost in the Glassfall. Mostly they find reflections that don't quite remember their names.",
    ]))
    E.append(_make_npc("Archseer Dask's Reflection", (11, 18), 'trainer_ARCHSEER_DASK', 'right', [
        "\\pf[DASK,neutral]Dask's Reflection: Behind, welcome. Welcome, behind.",
        "\\pf[DASK,neutral]Dask's Reflection: Most travellers turn when the Threshold calls their name in a voice they love. You didn't. The Synod noticed.",
    ]))
    E.append(_make_npc('Palace Aegislash', (13, 10), 'Followers/AEGISLASH', 'down', [
        "Aegislash hovers motionless beside the marble balustrade, its polished shield reflecting an inverted silver sky.",
    ]))

    # Visible Item (hidden=False EXPLICIT!) & 1 Hidden Item (L2 == 0!)
    E.append(_visible_item((13, 23), 'MAXREVIVE'))
    E.append(_hidden_item((31, 23), 'BIGPEARL'))

    for e in E:
        ex, ey = e['at']
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.keep_clear.add((ex + dx, ey + dy))
    m.keep_clear |= (
        {(x, y) for x in (17, 18, 19) for y in range(9, 28)}
        | {(x, y) for x in (27, 28, 29) for y in range(18, 22)}
        | {(x, y) for x in range(11, 30) for y in (19, 20, 21)}
        | {(x, y) for x in range(15, 22) for y in range(10, 15)}
    )

    # Silver Arc Lamps, Benches & Violet/Blue Crystal Trees
    for x, y in ((13, 18), (23, 18), (16, 23), (22, 23), (29, 23)):
        if m.free(x, y - 2, 1, 3, on='lqp') and (x, y) not in m.keep_clear:
            m.stamp('lm_arclamp', x, y - 2)
    for x, y in ((12, 12), (24, 12)):
        m.try_put('lm_bannerlamp_w', x, y, on='lqp')
    for nm, x, y in (
        ('lm_bench', 12, 22), ('lm_bench', 25, 22), ('lm_planter', 14, 16), ('lm_planter', 21, 16),
        ('lm_topiary', 11, 15), ('lm_topiary', 23, 15),
    ):
        m.try_put(nm, x, y, on='lqp')
    for nm, x, y in (
        ('nt_azalea1', 7, 22), ('nt_azalea2', 11, 22),
    ):
        m.try_put(nm, x, y, on='.')
    m.stamp('nt_tree_purp', 8, 20)

    _scatter_wear_out(m, n_per_100=22, on='lqp', seed=347, kinds=(1,))
    m.paint()
    m.scatter(n_per_100=18, seed=347, on='.')
    _dress_roofs_out(m, seed=347)
    _dress_mirror_void(m, seed=347, density_l1=0.26, density_l2=0.52)
    _dress_water_glints(m, seed=347)
    _paint_sunburst(m, 16, 17)
    m.L[2, 23, 31] = 0   # L2 == 0 over hidden BIGPEARL!

    Lr = RC.resolve(m.L, TID_OUT).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _strip_tag2_grass(Lr, TID_OUT)
    _assert_braziers_intact(Lr, TID_OUT, braziers_347, 'Map 347 Palace of Glass Gate')

    ev_pts = [tuple(e['at']) for e in E] + [(18, 10), (28, 19), (18, 26), (18, 15)]
    PG.guard(Lr, TID_OUT, ev_pts, 'Map 347 Palace of Glass Gate')
    _verify_map_strict(
        Lr, TID_OUT, E, start=(18, 26), label='Map 347 Palace of Glass - Gate of Veils',
        check_rubric=True, check_border_leaks=True, outdoor=True,
        must_be_clear=[(18, 10), (28, 19), (18, 26)],
    )

    spec = {
        'id': 347,
        'name': 'Palace of Glass - Gate of Veils',
        'parent': 346,
        'bgm': 'Radio - Lullaby',
        'field': 'INVERSE',
        'map_audio': {'bgm': 'Route - Antumbra', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45},
        'tone': [-18, -20, 26, 20],
        'metadata': {
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': LUC_POS,
            'BattleBack': 'city',
        },
        'biome': 'town',
        'tileset': TID_OUT,
        'rubric': True,
        'events': E,
    }
    _write_spec(347, Lr, spec, '347_palace_of_glass_gate.yaml',
                '# GENERATED by mapgen/layouts/lucent_town.py (Batch 3K): Palace of Glass - Gate of Veils.\n')
    return Lr


# =================================================================================================
# Internal Warp-Symmetry & Locked-Coordinate Audit Across All 8 Maps (340..347)
# =================================================================================================
def _verify_batch_warps():
    """Verify every internal bidirectional warp across 340..347 and every locked cross-batch coord."""
    files = {
        340: '340_lucent_athenaeum_quarter.yaml',
        341: '341_lucent_pc.yaml',
        342: '342_lucent_mart.yaml',
        343: '343_lucent_tribunal_ward.yaml',
        344: '344_lucent_athenaeum_reading_hall.yaml',
        345: '345_lucent_athenaeum_sealed_stacks.yaml',
        346: '346_speculum_mirror_city.yaml',
        347: '347_palace_of_glass_gate.yaml',
    }
    specs = {mid: yaml.safe_load(open(os.path.join(SPEC_DIR, fn), encoding='utf-8')) for mid, fn in files.items()}

    # 1. Verify door <-> exit links match symmetrically
    doors = {}
    exits = {}
    for mid, s in specs.items():
        for e in s.get('events') or []:
            if e.get('type') == 'door' and e.get('link'):
                doors[e['link']] = (mid, tuple(e['at']))
            elif e.get('type') == 'exit' and e.get('link'):
                exits.setdefault(e['link'], []).append((mid, tuple(e['at'])))
    assert set(doors.keys()) == {'LUC_PC', 'LUC_MART', 'LUC_ATHENAEUM'}, f'Unexpected door links: {doors}'
    assert set(exits.keys()) == set(doors.keys()), f'Door/exit link mismatch: {doors.keys()} vs {exits.keys()}'

    # 2. Verify all direct internal bidirectional warp pairs exist in both directions!
    pairs = set()
    for mid, s in specs.items():
        for e in s.get('events') or []:
            if e.get('type') == 'warp' and e.get('to'):
                pairs.add((mid, int(e['to']['map'])))
    for a, b in ((340, 343), (340, 346), (344, 345), (346, 347)):
        assert (a, b) in pairs and (b, a) in pairs, f'Missing bidirectional warp parity for ({a} <-> {b})!'

    # 3. Verify EXACT locked cross-batch warp coordinates (340->350, 347->348, 347->355)!
    def _collect_strings(obj):
        out = []
        if isinstance(obj, str):
            out.append(obj)
        elif isinstance(obj, list):
            for it in obj:
                out.extend(_collect_strings(it))
        elif isinstance(obj, dict):
            for v in obj.values():
                out.extend(_collect_strings(v))
        return out

    def _has_guarded_at(mid, xy, target_map, tx, ty, dir_num):
        for e in specs[mid]['events']:
            if tuple(e['at']) == xy:
                blob = '\n'.join(_collect_strings(e))
                if (f'Map{target_map:03d}.rxdata' in blob
                        and f'player_new_map_id = {target_map}' in blob
                        and f'player_new_x = {tx}' in blob
                        and f'player_new_y = {ty}' in blob
                        and f'player_new_direction = {dir_num}' in blob):
                    return True
        return False

    assert _has_guarded_at(340, (35, 16), 350, 10, 15, 8), 'LOCKED WARP FAIL: 340 (35,16) -> 350 (10,15,up)!'
    assert _has_guarded_at(347, (18, 9), 348, 2, 8, 6), 'LOCKED WARP FAIL: 347 (18,9) -> 348 (2,8,right)!'
    assert _has_guarded_at(347, (28, 18), 355, 16, 28, 8), 'LOCKED WARP FAIL: 347 (28,18) -> 355 (16,28,up)!'
    print('WARP SYMMETRY & LOCKED CROSS-BATCH COORDS AUDIT: 100% PASS!')


def main():
    build_340()
    build_341()
    build_342()
    build_343()
    build_344()
    build_345()
    build_346()
    build_347()
    _verify_batch_warps()
    print('Done: built & strictly verified all 8 Lucent / Speculum / Palace Gate maps (340..347)!')


if __name__ == '__main__':
    main()
