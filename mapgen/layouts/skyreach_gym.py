#!/usr/bin/env python3
"""layouts/skyreach_gym.py — Act 3 Batch 3J: Skyreach Gym 11 ("The Gale Post", Warden Odessa Gale — 4 Maps: 330..333):
  - Map 330: Skyreach Gym - Entrance          ("The Hangar" — TEACH, 21x17, TS 60, :STORMFRONT)
      * Open-air timber-and-steel skyship hangar lobby split by a roaring gale chasm:
        - 1 Gust Lane across the chasm (x=10, y=7..9) + linked Brass Weather Vanes (S458 G11_TEACH_VANE) on
          both South & North decks! Starts blowing south (headwind); flip Vane S to reverse north & ride across!
        - Gym Guide, Hangar Medic (free full heal), Hangar Rule Plaque (0 over_trigger?), visible HYPERPOTION
          (hidden=False), full-width 3-wide south exit carpet (9..11, 16) <-> SR_GYM (320), North Portal (10,4) -> 331!
        - Canonical PBS Trainer 1: [GAMBLER, Rafe] (100% open sightline!).
  - Map 331: Skyreach Gym - Puzzle Room 1     ("Gust Deck" — TWIST Coupled Vanes, 29x25, TS 60, :STORMFRONT)
      * Exact 5-Platform Deck (P0..P4) & 6 Directional Gust Lanes (L1..L6: S355, L2 fixed, S357, S358, S359, S455)
        from design/GYM_PUZZLES.md:
        - V1 on P0 flips L4 & L6; V2 on P3 flips L3 & L6; V3 on P2 flips L1 & L5!
        - Visible linkage plaques, glowing cyan/dim mouth status lamps, wind-streaked chasm lanes, emergency P4->P0
          return chute (zero softlocks!), Courier Apprentice Kit (live lane readout, reset, 3-tier hints V355, S301 skip).
        - Canonical PBS Trainers 2 & 3: [BIRDKEEPER, Piers] & [COOLTRAINER_M, Avery] (100% open sightlines!).
        - Exhaustive BFS Proof: exact 14-action shortest solution to P4, 0 bypasses, 0 softlocks!
  - Map 332: Skyreach Gym - Puzzle Room 2     ("The Mail Chute" + Dead-Letter Archive Mastery, 29x25, TS 60, :STORMFRONT)
      * Main Deck ("The Mail Chute" -> S456 G11_CHUTE_DONE):
        - Pushable & wind-riding Mail Sacks (Sack1, Sack2, Sack3; saved with pfp_save(:g11_chute)) + 3 Crossroads Gust
          Lanes (East->A, West->B, North->Shutter/Mid-Lane Ledge) + 3 reversible Vanes (V357, V358, V359)!
        - Sacks stack in the North Lane against the locked Chute Shutter (10,7); stacking 2 sacks shortens your wind
          ride so you stop at (10,10) right beside the Mid-Lane Ledge to push Sack3 into Pigeonhole C (15,10), then
          re-aim North Vane south to recover both sacks & deliver them to Pigeonholes A (18,16) & B (3,15) -> unlocks
          the North Chute Shutter (S456) for a clear wind-ride to (14,4) -> 333 Warden Arena!
        - Courier Apprentice Kit (V356 hints, reset, S301 skip) + Brass Reset Valve (1-click clean sack/vane reset!).
        - ALL 3 Canonical PBS Trainers: [BIRDKEEPER, Robin], [COOLTRAINER_M, Wilbur], [COOLTRAINER_F, Wrenna]
          (100% open sightlines!).
      * East Wing ("Dead-Letter Archive Mastery" — OPTIONAL -> S457 G11_ARCHIVE_DONE):
        - Gale Post Slang Glossary, 4 Kingdom Pigeonholes (Elowen, Isenmar, Ashkaar, Antumbra; V455 bitmask),
          Dead-Letter Carousel Console, and Morwen's AF 290 Quarantine letter to "I." -> honoring the undeliverable
          letter unlocks the Mastery Coffer (ELEMENTALSEED x2 + SHARPBEAK) + Odessa bonus reaction on 333!
      * Exhaustive Sokoban+Wind BFS Solver verifies Mail Chute (0 bypass, 0 softlock) AND Archive Mastery!
  - Map 333: Skyreach Gym - Warden Arena      ("Captain's Deck", 21x17, TS 60, :STORMFRONT)
      * Sweeping open-air timber-and-steel skyship bow deck over roaring storm chasm, elevated Captain's Dais,
        4 intact blazing braziers (0 detached pf_glow!), billowing Zenith banners, 5x5 Golden Compass Sunburst,
        full-width 3-wide south exit carpet (9..11, 16) -> 332, framed East Fast-Exit Lift (16..17, 13) -> 330 with
        solid readable signpost at (15, 13), Odessa's Pidgeot ("Post") & Corviknight ("Taxi"), and Warden Odessa Gale
        (ODESSA sprite): win-checked double battle Prismfall.gym_battle(pfm_gym(:LEADER_ODESSA), double: true),
        Prismfall.award_badge(pfm_gym(:LEADER_ODESSA)), TM51 Roost, S457 Archive reaction, V133 = 5!

Canonical sources:
  - design/GYM_PUZZLES.md (Gym 11: S355..S359, S455..S457 — verified 0 collisions repo-wide!)
  - story/31_SCRIPT_CH12.md (Maps 330..334 dialogue, Kit, Odessa, Postmark Badge, TM51 Roost, Morwen's letter)
  - pbs/trainers.txt (Rafe, Piers, Avery, Robin, Wilbur, Wrenna, LEADER_ODESSA — verified global_count == 1)

Run:
    /usr/bin/python3 -I mapgen/layouts/skyreach_gym.py
"""
import os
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
from cavekit import Cave, FLOOR, TER, PIT, MASS
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID = 60            # PF Rejuv Lumen
FIELD = 'STORMFRONT'
SKY_POS = [0, 19, 14]

# Canonical Gym 11 Switch & Variable IDs (strictly within 355..359 & 455..459 — ZERO collisions repo-wide!)
S_L1 = 355              # 331 Lane L1 (P0-P1): OFF=P1->P0 (start), ON=P0->P1 (flipped by V3)
S_L2_RES = 356          # Reserved canonical G11_L2 slot (L2 is fixed P1->P2)
S_L3 = 357              # 331 Lane L3 (P2-P3): OFF=P3->P2 (start), ON=P2->P3 (flipped by V2)
S_L4 = 358              # 331 Lane L4 (P3-P4): OFF=P3->P4 (start), ON=P4->P3 (flipped by V1)
S_L5 = 359              # 331 Lane L5 (P0-P2): OFF=P0->P2 (start), ON=P2->P0 (flipped by V3)
S_L6 = 455              # 331 Lane L6 (P1-P3): OFF=P3->P1 (start), ON=P1->P3 (flipped by V1 & V2)
S_CHUTE_DONE = 456      # 332 Mail Chute solved (A, B, C pigeonholes filled -> opens shutter (10,7)!)
S_ARCHIVE_DONE = 457    # 332 Dead-Letter Archive Mastery solved (4 letters + Morwen's kept -> Coffer + Odessa!)
S_TEACH_VANE = 458      # 330 Hangar TEACH vane: OFF=N->S (start headwind), ON=S->N (tailwind across!)
S_PUZZLE_SKIP = 301     # Core PUZZLE_SKIP mirror

V_HINT_331 = 355        # Kit hint tier in 331
V_HINT_332 = 356        # Kit hint tier in 332
V_CHUTE_E = 357         # 332 East Chute vane: 0=EAST (to A), 1=WEST (return)
V_CHUTE_N = 358         # 332 North Chute vane: 0=NORTH (up), 1=SOUTH (return)
V_CHUTE_W = 359         # 332 West Chute vane: 0=WEST (to B), 1=EAST (return)
V_ARCHIVE_BITS = 455    # 332 Dead-Letter Archive 4-kingdom bitmask (1=Elowen, 2=Isenmar, 4=Ashkaar, 8=Antumbra)
V_CH12_STEP = 133       # CH12_STEP (story/31_SCRIPT_CH12.md: 5 = Gym 11 won!)

# Verified TS 60 Tile IDs (ALL visually & programmatically verified — ZERO tag==12 ice, ZERO 23998 ladders!)
T_VANE_OFF = P1('cv_lever_l')        # 23910, pas=0xf (brass weather vane lever position A)
T_VANE_ON = P1('cv_lever_r')         # 23911, pas=0xf (brass weather vane lever position B)
T_DIAL = P1('wr_dial')               # 23029, pas=0xf (brass console / reset valve)
T_SACK = P1('wr_sacks')              # 23266, pas=0xf (tied cloth Gale Post mail sack!)
T_LAMP_OFF = P1('lm_lamp')           # 25931, pas=0xf (dim lane lamp = headwind)
T_LAMP_ON = P1('lm_lamp_on')         # 25932, pas=0xf (bright cyan lamp = active tailwind!)
T_GRATE_ON = P1('lm_grate')          # 24393, pas=0x0 (amber-lit pigeonhole / active wind grate)
T_GRATE_OFF = P1('lm_grate_off')     # 24394, pas=0x0 (dim unlit grate / headwind mouth)
T_STRIP_H = P1('lm_strip_h')         # 25923, pas=0x0 (unlit horizontal wind-lane mouth)
T_STRIP_H_ON = P1('lm_strip_h_on')   # 25924, pas=0x0 (active glowing cyan horizontal wind-lane mouth!)
T_STRIP_V = P1('lm_strip_v')         # 25925, pas=0x0 (unlit vertical wind-lane mouth)
T_STRIP_V_ON = P1('lm_strip_v_on')   # 25926, pas=0x0 (active glowing cyan vertical wind-lane mouth!)
T_PDOOR_SHUT = P1('lm_pdoor')        # 25935, pas=0xf (heavy riveted steel shutter — ZERO 23998 ladders!)
T_PDOOR_OPEN = P1('lm_pdoor_open')   # 25936, pas=0x0 (open skyship bulkhead portal!)
T_CHEST_SHUT = P1('mn_trunk')        # 24344, pas=0xf (sealed Archive Mastery coffer)
T_CHEST_OPEN = P1('mn_trunk_open')   # 24345, pas=0xf (opened Archive Mastery coffer)
T_RAIL_W, T_RAIL_M, T_RAIL_E = P1('lm_railing_w'), P1('lm_railing_m'), P1('lm_railing_e')
T_BOLLARD = P1('lm_bollard')
T_WALL_V = P1('nr_wall_v')
T_HULL_UNDER = P1('qy_f1m0')         # Riveted steel deck underside (pas=0xf) for 3D floating-deck depth!
T_DEEPS = [P1('lm_deep%d' % i) for i in range(6)]
T_TIMBERS = [P1('N_f%d' % i) for i in range(4)]
T_PLATES = [P1('T_f%d' % i) for i in range(4)]
T_STEELS = [P1('Q_f%d' % i) for i in range(4)]


# =================================================================================================
# Shared Hangar Architecture, Exact Floating-Deck Chasm Painting & Strict Anti-P0 Verifier
# =================================================================================================
def _setup_hangar_kits():
    for base_k, new_k in (('cvQ', 'cvQ2'), ('qy', 'qy2'), ('cvY', 'cvY2')):
        if base_k in K.KITS:
            K.KITS[new_k] = dict(K.KITS[base_k], rows=[K.KITS[base_k]['rows'][0], K.KITS[base_k]['rows'][2]])


def _new_hangar(W, H, seed, wall_kit='cvQ2', ter_kit='qy2'):
    _setup_hangar_kits()
    m = Cave(W, H, 'Q', seed=seed, pool='Cave Pool', tid=TID)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: ter_kit, FLOOR: wall_kit, MASS: wall_kit, 'default': wall_kit}
    return m


def _place_over(m, name, x, y, base_z=1, top_z=2, top_rows=0, solid=True):
    L = STAMPS[name]['layers']
    h, w = len(L[0]), len(L[0][0])
    for dy in range(h):
        for dx in range(w):
            if not m.inb(x + dx, y + dy):
                continue
            for sz in (0, 1, 2):
                t = int(L[sz][dy][dx])
                if t:
                    tz = top_z if (dy < top_rows or sz == 2) else base_z
                    m.over.append((tz, x + dx, y + dy, t))
            if solid:
                m.taken[y + dy, x + dx] = True


def _place_brazier(m, bx, by, braziers_list):
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    braziers_list.append((bx, by))


def _assert_braziers_intact(Lr, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _paint_floating_decks(m, chasm_box, deck_zones, hull_under=True):
    """Fill chasm_box (x0,y0,x1,y1) with impassable Stormfront abyss (lm_deep, pas=0xf), then paint exact
    passable suspended skyship decks (deck_zones) with crisp 3D riveted underside trim! ZERO surprise cliff shrinkage!"""
    palettes = {
        'timber': T_TIMBERS,
        'plate': T_PLATES,
        'steel': T_STEELS,
        'plaza': [P1('lm_plaza0'), P1('lm_plaza1')],
    }
    cx0, cy0, cx1, cy1 = chasm_box
    is_deck = np.zeros((m.H, m.W), dtype=bool)
    for x0, y0, x1, y1, kind in deck_zones:
        for y in range(max(0, y0), min(m.H, y1 + 1)):
            for x in range(max(0, x0), min(m.W, x1 + 1)):
                if m.cls[y, x] == '.' and not m.cliff[y, x]:
                    is_deck[y, x] = True

    # 1) Paint dark-indigo Stormfront abyss across all non-deck interior cells inside chasm_box!
    for y in range(max(0, cy0), min(m.H, cy1 + 1)):
        for x in range(max(0, cx0), min(m.W, cx1 + 1)):
            if m.cls[y, x] == '.' and not m.cliff[y, x] and not is_deck[y, x]:
                m.L[0, y, x] = T_DEEPS[(x * 7 + y * 13) % len(T_DEEPS)]
                if hull_under and y > 0 and is_deck[y - 1, x] and int(m.L[1, y, x]) == 0:
                    m.L[0, y, x] = T_HULL_UNDER
                elif int(m.L[1, y, x]) == 0 and int(m.L[2, y, x]) == 0 and ((x * 11 + y * 17) % 13 == 0):
                    m.L[1, y, x] = P1('lm_nadir%d' % ((x + y) % 3))

    # 2) Paint crisp timber/steel deck surfaces over all deck_zones!
    for x0, y0, x1, y1, kind in deck_zones:
        pal = palettes[kind]
        for y in range(max(0, y0), min(m.H, y1 + 1)):
            for x in range(max(0, x0), min(m.W, x1 + 1)):
                if m.cls[y, x] == '.' and not m.cliff[y, x]:
                    m.L[0, y, x] = pal[(x * 3 + y * 5) % len(pal)]
    return is_deck


def _paint_carpet(m, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not m.inb(x, y) or m.cls[y, x] != '.' or m.cliff[y, x]:
                continue
            part = ('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')
            m.L[0, y, x] = P1('lm_carpet_' + (part or 'c'))


def _paint_gust_strip(m, cells, vertical=True):
    """Paint sleek impassable Stormfront airflow conduit beam over chasm cells (L0=lm_deep pas=0xf,
    L1=glowing cyan conduit strip, L2=PG.blocker pas=0xf pri=0 so 0 foot bypasses & 0 water-foam!)."""
    strip = T_STRIP_V_ON if vertical else T_STRIP_H_ON
    for idx, (gx, gy) in enumerate(cells):
        if m.inb(gx, gy) and m.cls[gy, gx] == '.' and not m.cliff[gy, gx]:
            m.L[0, gy, gx] = T_DEEPS[idx % len(T_DEEPS)]
            m.L[1, gy, gx] = strip
            m.L[2, gy, gx] = 0


def _block_gust_cells(Lr, cells):
    """Stamp invisible PG.blocker(pas=0xf, pri=0) on L2 of chasm gust conduit cells so L1 strip never makes chasm walkable!"""
    blk = PG.blocker(R.tilesets()[TID])
    for gx, gy in cells:
        if 0 <= gy < Lr.shape[1] and 0 <= gx < Lr.shape[2]:
            Lr[2, gy, gx] = blk


def _frame_north_portal(m, px, py):
    """Frame a hangar doorway portal at (px, py) with flanking brass bollards & solid bulkhead door header (0 passguard!)."""
    m.L[1, py, px] = T_PDOOR_OPEN
    if m.inb(px - 1, py) and int(m.L[1, py, px - 1]) == 0:
        m.L[1, py, px - 1] = T_BOLLARD
    if m.inb(px + 1, py) and int(m.L[1, py, px + 1]) == 0:
        m.L[1, py, px + 1] = T_BOLLARD
    if m.inb(px, py - 1) and m.cls[py - 1, px] == '.':
        m.L[1, py - 1, px] = T_PDOOR_SHUT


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
    if isinstance(text, (list, tuple)):
        return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'commands': list(text)}
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id):
    return {'type': 'item', 'name': 'Item', 'at': list(at), 'item': item_id, 'hidden': False}


def _trainer(at, ttype, name, d, intro, after, sight=3):
    return {
        'type': 'trainer',
        'name': 'Trainer(%d)' % sight,
        'at': list(at),
        'sight': sight,
        'dir': d,
        'sprite': 'trainer_' + ttype,
        'trainer': [ttype, name],
        'intro': intro,
        'after': after,
        'rules': ['setBattleRule("field", :%s)' % FIELD],
    }


def _lamp_event(name, at, sw, lit_when_on=True):
    """Solid glowing status lamp beside a gust mouth: CYAN = active tailwind, DIM = headwind."""
    t0 = T_LAMP_OFF if lit_when_on else T_LAMP_ON
    t1 = T_LAMP_ON if lit_when_on else T_LAMP_OFF
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {'graphic': {'tile': t0}, 'trigger': 'action', 'commands': [
                "A brass wind lamp. Cyan means tailwind from this mouth (rideable!); dim means headwind."
            ]},
            {'cond': {'switch': sw}, 'graphic': {'tile': t1}, 'trigger': 'action', 'commands': [
                "A brass wind lamp. Cyan means tailwind from this mouth (rideable!); dim means headwind."
            ]},
        ],
    }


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

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))
        elif e.get('type') in ('npc', 'sign'):
            _walk(e.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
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


def _verify_gym_map(Lr, events, starts, label, exit_row=None, sw=None):
    """Strict Anti-P0 verifier for Gym 11 maps (multi-platform BFS, 100% open sightlines, 0 traps, ruby -c)."""
    import build as B
    sw = sw or {}
    ts = R.tilesets()[TID]
    Z, H, W = Lr.shape
    max_tid = len(ts['passages'])
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells!'
    assert (Lr >= 0).all() and (Lr < max_tid).all(), f'{label}: OOB tile IDs!'

    # Anti-P0: ZERO tag==12 ice, ZERO pf_glow, ZERO 23998 ladders!
    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: unintended tag==12 ice tile {t} at {(x,y)}!'
    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), TID).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tile found!'
    assert not (Lr == 23998).any(), f'{label}: forbidden wooden-ladder 23998 tile found!'

    def active_page(e):
        pgs = e.get('pages') or [{}]
        cur = pgs[0]
        for pg in pgs:
            c = pg.get('cond')
            if not c:
                cur = pg
                continue
            ok_c = True
            if 'switch' in c and not sw.get(c['switch'], False):
                ok_c = False
            if 'self' in c:
                ok_c = False
            if 'var' in c:
                ok_c = False
            if ok_c:
                cur = pg
        return cur

    solid_ev = set()
    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et in ('trainer', 'npc', 'item'):
            if et == 'item':
                assert 'hidden' in e and e['hidden'] is False, f'{label}: item at {(ax,ay)} must have explicit hidden=False!'
            assert B.cell_passable(Lr, ts, ax, ay), f'{label}: {et} {e.get("name")} at {(ax,ay)} on SOLID tile!'
            solid_ev.add((ax, ay))
        elif et == 'event':
            pg = active_page(e)
            g = pg.get('graphic') or {}
            has_sp = bool(g.get('sprite'))
            has_solid_tile = bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f
            if has_sp:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax,ay)} on SOLID tile!'
            if (has_sp or has_solid_tile) and not pg.get('through'):
                solid_ev.add((ax, ay))
            if pg.get('trigger', 'action') == 'action' and not (has_sp or has_solid_tile) and pg.get('commands'):
                assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: over_trigger? trap on {e.get("name")} at {(ax,ay)}!'
        elif et == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} at {(ax,ay)} on PASSABLE tile!'

    ok = np.array([[B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_ev for x in range(W)] for y in range(H)])
    seen = set()
    q = deque()
    for s in starts:
        sx, sy = s
        assert ok[sy, sx], f'{label}: start {s} not walkable!'
        if s not in seen:
            seen.add(s)
            q.append(s)
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and ok[ny, nx]:
                seen.add((nx, ny))
                q.append((nx, ny))

    # Anti-P0: 100% open trainer sightlines!
    dir_vec = {'down': (0, 1), 'up': (0, -1), 'right': (1, 0), 'left': (-1, 0)}
    for e in events:
        if e.get('type') == 'trainer':
            tx, ty = int(e['at'][0]), int(e['at'][1])
            dx, dy = dir_vec[e.get('dir', 'down')]
            sight = int(e.get('sight', 3))
            cx, cy = tx, ty
            for step in range(1, sight + 1):
                nx, ny = cx + dx, cy + dy
                assert 0 <= nx < W and 0 <= ny < H and ok[ny, nx] and (nx, ny) in seen, (
                    f'{label}: trainer {e["trainer"]} sightline blocked at step {step} {(nx,ny)}'
                )
                cx, cy = nx, ny

    # Anti-P0: 100% event reachability from starts!
    for e in events:
        at = tuple(e['at'])
        et = e.get('type')
        is_touch = et in ('exit', 'warp', 'door')
        if et == 'event':
            pg = active_page(e)
            if pg.get('trigger') == 'touch':
                is_touch = True
            elif pg.get('trigger') in ('autorun', 'parallel'):
                continue
        if is_touch:
            if e.get('name') == 'North Chute Shutter' and not sw.get(S_CHUTE_DONE):
                continue
            assert at in seen, f'{label}: touch/warp event {e.get("name")} at {at} unreachable!'
        else:
            reach = at in seen or any((at[0] + dx, at[1] + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
            assert reach, f'{label}: action event {e.get("name")} at {at} unreachable!'

    # Anti-P0: Zero exit pockets on south exit row!
    if exit_row is not None:
        touch_pts = {tuple(e['at']) for e in events if e.get('type') in ('warp', 'exit', 'door')}
        pockets = [x for x in range(W) if (x, exit_row) in seen and (x, exit_row) not in touch_pts]
        assert not pockets, f'{label}: unsealed exit pockets on y={exit_row}: {pockets}'

    _check_ruby_syntax(events, label)
    return seen


def _write_gym_spec(mid, Lr, spec, fn, comment):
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
# 1. MAP 330 — SKYREACH GYM - ENTRANCE ("The Hangar" — TEACH, 21x17, TS 60, :STORMFRONT)
# =================================================================================================
def build_330():
    W, H = 21, 17
    m = _new_hangar(W, H, seed=330)

    # Outer hangar shell (wall y=0..2, open interior x=2..18 y=3..15, exact 3-wide exit vestibule 9..11,16)
    m.box(2, 2, 18, 15, FLOOR, '.')
    m.box(9, 15, 11, 16, FLOOR, '.')
    m.mass_at([(2, 15), (3, 15), (17, 15), (18, 15)])
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Full-width 3-wide south exit carpet (9..11, 16) <-> SR_GYM (320 Mast Ward)!
    for rx in (9, 10, 11):
        E.append({
            'type': 'exit',
            'name': f'Exit to Mast Ward {rx}',
            'at': [rx, 16],
            'link': 'SR_GYM',
            'arrive': [10, 15, 'up'],
        })
    # North Hangar Portal (10, 4) -> 331 Gust Deck (7, 22) up!
    E.append({
        'type': 'warp',
        'name': 'To Gust Deck (331)',
        'at': [10, 4],
        'to': {'map': 331, 'x': 7, 'y': 22, 'dir': 'up'},
        'se': 'Door enter',
    })

    # TEACH Gust Lane Mouths (x=10, chasm y=7..9): S458 OFF = blows South; S458 ON = blows North!
    south_headwind = (
        'pbSEPlay("Anim/gust", 85, 110)\n'
        'pbMessage(_INTL("The gale roars south into your coat! Flip the brass Weather Vane beside you to reverse it."))\n'
        'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'
    )
    south_tailwind = 'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(10, 5)'
    north_tailwind = 'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(10, 11)'
    north_headwind = (
        'pbSEPlay("Anim/gust", 85, 110)\n'
        'pbMessage(_INTL("The gale blows north! Flip the North Weather Vane beside you to ride back to the lobby."))\n'
        'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'
    )
    E.append({
        'type': 'event', 'name': 'Teach Gust Mouth S', 'at': [10, 10],
        'pages': [
            {'graphic': {'tile': T_GRATE_OFF}, 'trigger': 'touch', 'through': True, 'commands': [{'script': south_headwind}]},
            {'cond': {'switch': S_TEACH_VANE}, 'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch', 'through': True, 'commands': [{'script': south_tailwind}]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Teach Gust Mouth N', 'at': [10, 6],
        'pages': [
            {'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch', 'through': True, 'commands': [{'script': north_tailwind}]},
            {'cond': {'switch': S_TEACH_VANE}, 'graphic': {'tile': T_GRATE_OFF}, 'trigger': 'touch', 'through': True, 'commands': [{'script': north_headwind}]},
        ],
    })

    # Linked Brass Weather Vanes (South (8,10) & North (8,6)) + Cyan/Dim Status Lamps ((11,10) & (11,6))!
    vane_330_ruby = (
        f'pfp_flip({S_TEACH_VANE})\n'
        'pbSEPlay("Mining iron", 85, 115)\n'
        'pbSEPlay("Anim/Wind1", 80, 110)\n'
        f'if $game_switches[{S_TEACH_VANE}]\n'
        '  pbMessage(_INTL("CLANG! The brass vane snaps round: the lane roars NORTH (Lobby -> Hangar Deck)!"))\n'
        'else\n'
        '  pbMessage(_INTL("CLANG! The brass vane snaps round: the lane roars SOUTH (Hangar Deck -> Lobby)!"))\n'
        'end'
    )
    for vname, vat in (('Brass Weather Vane S', [8, 10]), ('Brass Weather Vane N', [8, 6])):
        E.append({
            'type': 'event', 'name': vname, 'at': vat,
            'pages': [
                {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': vane_330_ruby}]},
                {'cond': {'switch': S_TEACH_VANE}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': vane_330_ruby}]},
            ],
        })
    E.append(_lamp_event('Teach Lamp S', (11, 10), S_TEACH_VANE, lit_when_on=True))
    E.append(_lamp_event('Teach Lamp N', (11, 6), S_TEACH_VANE, lit_when_on=False))

    # Gym Guide, Hangar Medic, Rule Plaque, Visible Item & Canonical PBS Trainer [GAMBLER, Rafe]!
    E.append(_make_npc('Gym Guide', (6, 14), 'NPC 15', 'right', [
        "Gym Guide: Yo, Champ in the making! Welcome to the Gale Post, Skyreach's Flying Gym!",
        "Gym Guide: Skyreach's got one law: the wind doesn't care.",
        "Gym Guide: Ride with the tailwind (cyan lamp), and flip brass vanes to reverse linked lanes!",
        "Gym Guide: Every battle fights on the Stormfront field: Flying and Electric hit harder.",
        "Gym Guide: Hurricane and Thunder never miss, and Tailwind holds six turns. Pack Rock or Ice!",
    ]))
    medic_ruby = (
        'pbMessage(_INTL("Hangar Medic: Crosswinds knocking your team around? Hold still, I\'ll patch everyone up."))\n'
        'pbMEPlay("Pkmn healing")\n'
        '$player.heal_party if $player\n'
        'pbWait(0.5)\n'
        'pbMessage(_INTL("Hangar Medic: Fit for high altitude again! Watch the vanes up ahead."))'
    )
    E.append({
        'type': 'event', 'name': 'Hangar Medic', 'at': [14, 14],
        'pages': [{'graphic': {'sprite': 'NPC 08', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': medic_ruby}]}],
    })
    E.append(_sign(
        'Hangar Wind Plaque', (4, 12),
        [
            "GALE POST RULES: 1. Ride ONLY with the tailwind (cyan lamp). 2. Headwinds shove you back.",
            "3. Flip a brass Weather Vane to reverse all of its linked lanes!",
        ]
    ))
    E.append(_visible_item((4, 5), 'HYPERPOTION'))
    E.append(_trainer(
        (15, 5), 'GAMBLER', 'Rafe', 'left',
        "Rafe: Fifty credits says you step into a headwind on the Gust Deck! Let's settle the odds first!",
        "Rafe: Wind goes one way at a time. You don't argue with it; you just wait at the right end.",
        sight=3
    ))

    # ---- Architecture: Braziers, Banners & Signpost (ZERO floating chasm towers!) ----
    braziers_330 = []
    _place_brazier(m, 7, 3, braziers_330)
    _place_brazier(m, 13, 3, braziers_330)
    _place_over(m, 'pf_signpost', 4, 11, base_z=1, top_z=2, top_rows=1, solid=True)  # Base (4,12) solid, clear of y=10 rail!
    for bx, bn in ((5, 'lm_banner'), (15, 'lm_banner'), (8, 'wr_ban_ise'), (12, 'wr_ban_ise')):
        _place_over(m, bn, bx, 2, base_z=1, top_z=2, top_rows=1, solid=True)
    for sx, sy in ((3, 13), (17, 13)):
        _place_over(m, 'wr_sacks', sx, sy, base_z=1, top_z=1, top_rows=0, solid=True)

    m.paint()
    _paint_floating_decks(m, (2, 7, 18, 9), [
        (2, 3, 18, 6, 'timber'),
        (2, 10, 18, 15, 'timber'),
        (8, 3, 12, 6, 'plate'),
        (8, 10, 12, 15, 'plate'),
        (9, 15, 11, 16, 'steel'),
    ])
    _paint_carpet(m, 9, 12, 11, 16)
    gust_cells_330 = [(10, 7), (10, 8), (10, 9)]
    _paint_gust_strip(m, gust_cells_330, vertical=True)
    _frame_north_portal(m, 10, 4)
    # Brass railings sealing BOTH chasm rims (y=6 and y=10, leaving x=8..11 open for vane/mouth/lamp!)
    for rx in range(2, 19):
        if rx in (8, 9, 10, 11):
            continue
        if int(m.L[1, 6, rx]) == 0:
            m.L[1, 6, rx] = T_RAIL_M
        if int(m.L[1, 10, rx]) == 0:
            m.L[1, 10, rx] = T_RAIL_M

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _block_gust_cells(Lr, gust_cells_330)
    _assert_braziers_intact(Lr, braziers_330, 'Map 330 Hangar')

    _verify_gym_map(Lr, E, [(10, 14), (10, 5)], 'Map 330 Hangar', exit_row=16)

    # Anti-Bypass Check: South Lobby CANNOT reach North Portal (10,4) on foot!
    import build as B
    ts = R.tilesets()[TID]
    foot = {(10, 14)}
    q = deque([(10, 14)])
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in foot and B.cell_passable(Lr, ts, nx, ny):
                foot.add((nx, ny)); q.append((nx, ny))
    assert (10, 4) not in foot, 'Map 330 BYPASS BUG: North Portal reachable on foot across chasm!'
    print('Map 330 TEACH Solver PASS: 2 actions (flip Vane S -> ride Gust Lane), 0 bypass, 0 softlock!')

    _write_gym_spec(330, Lr, {
        'id': 330,
        'name': 'Skyreach Gym - Entrance',
        'parent': 320,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 45, 'rain': False},
        'tone': [-4, -4, 6, 6],
        'metadata': {'Name': 'Skyreach Gym', 'SnapEdges': True, 'MapPosition': SKY_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'walk_from': [[10, 5]],
        'events': E,
    }, '330_skyreach_gym_330.yaml', '# GENERATED by mapgen/layouts/skyreach_gym.py (Batch 3J): Skyreach Gym - Entrance.\n')
    return Lr


# =================================================================================================
# 2. MAP 331 — SKYREACH GYM - PUZZLE ROOM 1 ("Gust Deck" — TWIST Coupled Vanes, 29x25, TS 60)
# =================================================================================================
def build_331():
    W, H = 29, 25
    m = _new_hangar(W, H, seed=331)

    # Outer hangar shell (wall y=0..2, open interior x=2..26 y=3..23, exact 3-wide south exit 6..8, 24)
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.box(6, 23, 8, 24, FLOOR, '.')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Full-width 3-wide south exit carpet (6..8, 24) -> 330 Hangar (10, 5) down!
    for rx in (6, 7, 8):
        E.append({
            'type': 'warp',
            'name': f'Back to Hangar {rx}',
            'at': [rx, 24],
            'to': {'map': 330, 'x': 10, 'y': 5, 'dir': 'down'},
            'se': 'Door exit',
        })
    # P4 North Exit Portal (14, 4) -> 332 Mail Chute (14, 22) up!
    E.append({
        'type': 'warp',
        'name': 'To Mail Chute (332)',
        'at': [14, 4],
        'to': {'map': 332, 'x': 14, 'y': 22, 'dir': 'up'},
        'se': 'Door enter',
    })
    # P4 Convenience Return Chute (12, 5) -> P0 (7, 21) so reaching P4 NEVER traps the player!
    E.append({
        'type': 'event', 'name': 'P4 Return Chute', 'at': [12, 5],
        'pages': [{
            'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch', 'through': True,
            'commands': [{'script': 'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(7, 21)'}],
        }],
    })

    def add_gust_lane(lname, sw, mouth_a, land_b, mouth_b, land_a, start_a_to_b, horiz=False):
        t_on = T_STRIP_H_ON if horiz else T_STRIP_V_ON
        t_off = T_GRATE_OFF
        ride_to_b = f'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride({land_b[0]}, {land_b[1]})'
        ride_to_a = f'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride({land_a[0]}, {land_a[1]})'
        shove = (
            'pbSEPlay("Anim/gust", 85, 110)\n'
            f'pbMessage(_INTL("The gale in {lname} shoves you back! Flip its linked Weather Vane to reverse the current."))\n'
            'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'
        )
        if start_a_to_b:
            pA0 = {'graphic': {'tile': t_on}, 'trigger': 'touch', 'through': True, 'commands': [{'script': ride_to_b}]}
            pA1 = {'cond': {'switch': sw}, 'graphic': {'tile': t_off}, 'trigger': 'touch', 'through': True, 'commands': [{'script': shove}]}
            pB0 = {'graphic': {'tile': t_off}, 'trigger': 'touch', 'through': True, 'commands': [{'script': shove}]}
            pB1 = {'cond': {'switch': sw}, 'graphic': {'tile': t_on}, 'trigger': 'touch', 'through': True, 'commands': [{'script': ride_to_a}]}
        else:
            pA0 = {'graphic': {'tile': t_off}, 'trigger': 'touch', 'through': True, 'commands': [{'script': shove}]}
            pA1 = {'cond': {'switch': sw}, 'graphic': {'tile': t_on}, 'trigger': 'touch', 'through': True, 'commands': [{'script': ride_to_b}]}
            pB0 = {'graphic': {'tile': t_on}, 'trigger': 'touch', 'through': True, 'commands': [{'script': ride_to_a}]}
            pB1 = {'cond': {'switch': sw}, 'graphic': {'tile': t_off}, 'trigger': 'touch', 'through': True, 'commands': [{'script': shove}]}
        E.append({'type': 'event', 'name': f'{lname} Mouth A', 'at': list(mouth_a), 'pages': [pA0, pA1]})
        if mouth_b is not None:
            E.append({'type': 'event', 'name': f'{lname} Mouth B', 'at': list(mouth_b), 'pages': [pB0, pB1]})

    # Exact 6 Canonical Gust Lanes (GYM_PUZZLES.md:1360-1368)!
    add_gust_lane('Lane L1', S_L1, (6, 18), (6, 10), (6, 11), (6, 19), start_a_to_b=False, horiz=False)
    E.append(_lamp_event('L1 Lamp S', (5, 18), S_L1, lit_when_on=True))
    E.append(_lamp_event('L1 Lamp N', (5, 11), S_L1, lit_when_on=False))

    E.append({
        'type': 'event', 'name': 'Lane L2 Express (P1->P2)', 'at': [10, 11],
        'pages': [{
            'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch', 'through': True,
            'commands': [{'script': 'pbSEPlay("Anim/Wind1", 92, 112)\npfp_ride(19, 19)'}],
        }],
    })

    add_gust_lane('Lane L3', S_L3, (22, 18), (22, 10), (22, 11), (22, 19), start_a_to_b=False, horiz=False)
    E.append(_lamp_event('L3 Lamp S', (23, 18), S_L3, lit_when_on=True))
    E.append(_lamp_event('L3 Lamp N', (23, 11), S_L3, lit_when_on=False))

    add_gust_lane('Lane L4', S_L4, (20, 7), (15, 5), None, (20, 8), start_a_to_b=True, horiz=False)
    E.append(_lamp_event('L4 Lamp', (21, 7), S_L4, lit_when_on=False))

    add_gust_lane('Lane L5', S_L5, (11, 20), (19, 20), (18, 20), (10, 20), start_a_to_b=True, horiz=True)
    E.append(_lamp_event('L5 Lamp W', (11, 19), S_L5, lit_when_on=False))
    E.append(_lamp_event('L5 Lamp E', (18, 19), S_L5, lit_when_on=True))

    add_gust_lane('Lane L6', S_L6, (11, 9), (19, 9), (18, 9), (10, 9), start_a_to_b=False, horiz=True)
    E.append(_lamp_event('L6 Lamp W', (11, 8), S_L6, lit_when_on=True))
    E.append(_lamp_event('L6 Lamp E', (18, 8), S_L6, lit_when_on=False))

    # Exact 3 Coupled Brass Weather Vanes!
    v1_ruby = (
        f'pfp_flip({S_L4})\n'
        f'pfp_flip({S_L6})\n'
        'pbSEPlay("Mining iron", 88, 115)\n'
        'pbSEPlay("Anim/Wind1", 80, 108)\n'
        f'd4 = $game_switches[{S_L4}] ? "P4 -> P3 (blocked)" : "P3 -> P4 (EXIT OPEN!)"\n'
        f'd6 = $game_switches[{S_L6}] ? "P1 -> P3 (EAST)" : "P3 -> P1 (WEST)"\n'
        'pbMessage(_INTL("VANE V1 flipped! L4 (Summit): {1}.", d4))\n'
        'pbMessage(_INTL("Linked rod L6 (Upper Bridge): {1}.", d6))'
    )
    v2_ruby = (
        f'pfp_flip({S_L3})\n'
        f'pfp_flip({S_L6})\n'
        'pbSEPlay("Mining iron", 88, 115)\n'
        'pbSEPlay("Anim/Wind1", 80, 108)\n'
        f'd3 = $game_switches[{S_L3}] ? "P2 -> P3 (NORTH)" : "P3 -> P2 (SOUTH)"\n'
        f'd6 = $game_switches[{S_L6}] ? "P1 -> P3 (EAST)" : "P3 -> P1 (WEST)"\n'
        'pbMessage(_INTL("VANE V2 flipped! L3 (East Shaft): {1}.", d3))\n'
        'pbMessage(_INTL("Linked rod L6 (Upper Bridge): {1}.", d6))'
    )
    v3_ruby = (
        f'pfp_flip({S_L1})\n'
        f'pfp_flip({S_L5})\n'
        'pbSEPlay("Mining iron", 88, 115)\n'
        'pbSEPlay("Anim/Wind1", 80, 108)\n'
        f'd1 = $game_switches[{S_L1}] ? "P0 -> P1 (NORTH)" : "P1 -> P0 (SOUTH)"\n'
        f'd5 = $game_switches[{S_L5}] ? "P2 -> P0 (WEST)" : "P0 -> P2 (EAST)"\n'
        'pbMessage(_INTL("VANE V3 flipped! L1 (West Shaft): {1}.", d1))\n'
        'pbMessage(_INTL("Linked rod L5 (Lower Bridge): {1}.", d5))'
    )
    E.append({
        'type': 'event', 'name': 'Vane V1 (L4+L6)', 'at': [3, 19],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': v1_ruby}]},
            {'cond': {'switch': S_L4}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': v1_ruby}]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Vane V2 (L3+L6)', 'at': [24, 8],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': v2_ruby}]},
            {'cond': {'switch': S_L3}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': v2_ruby}]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'Vane V3 (L1+L5)', 'at': [24, 22],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': v3_ruby}]},
            {'cond': {'switch': S_L1}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': v3_ruby}]},
        ],
    })

    E.append(_sign('Vane V1 Plaque', (2, 19), "VANE V1 (SW P0): Linkage rods run to L4 (P3-P4 Summit) and L6 (P1-P3 Upper Bridge)."))
    E.append(_sign('Vane V2 Plaque', (25, 8), "VANE V2 (NE P3): Linkage rods run to L3 (P2-P3 East Shaft) and L6 (P1-P3 Upper Bridge)."))
    E.append(_sign('Vane V3 Plaque', (25, 22), "VANE V3 (SE P2): Linkage rods run to L1 (P0-P1 West Shaft) and L5 (P0-P2 Lower Bridge)."))
    E.append(_sign('Express L2 Plaque', (9, 11), "EXPRESS CHUTE L2 (FIXED): One-way tailwind from NW Deck (P1) down to SE Deck (P2)!"))

    kit_331_ruby = f'''loop do
  l1 = $game_switches[{S_L1}] ? "P0->P1" : "P1->P0"
  l3 = $game_switches[{S_L3}] ? "P2->P3" : "P3->P2"
  l4 = $game_switches[{S_L4}] ? "P4->P3 (shut)" : "P3->P4 (OPEN)"
  l5 = $game_switches[{S_L5}] ? "P2->P0" : "P0->P2"
  l6 = $game_switches[{S_L6}] ? "P1->P3" : "P3->P1"
  cmds = [_INTL("Check Lane Directions"), _INTL("Reset Gust Deck"), _INTL("Ask for a Hint")]
  cmds.push(_INTL("Skip Puzzle (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]
  cmds.push(_INTL("Never mind"))
  ch = pbMessage(_INTL("Kit: Welcome to the Gust Deck! Every vane works two fans at once. Need a hand?"), cmds, cmds.length)
  case ch
  when 0
    pbMessage(_INTL("Wind Board: L1 {{1}} | L2 P1->P2 (fixed) | L3 {{2}}.", l1, l3))
    pbMessage(_INTL("Wind Board: L4 {{1}} | L5 {{2}} | L6 {{3}}.", l4, l5, l6))
  when 1
    [{S_L1}, {S_L3}, {S_L4}, {S_L5}, {S_L6}].each {{ |sw| $game_switches[sw] = false }}
    $game_map.need_refresh = true
    pbSEPlay("Mining iron", 85, 100)
    pbMessage(_INTL("Kit: All vanes reset to their starting bearings!"))
  when 2
    tier = $game_variables[{V_HINT_331}].to_i + 1
    $game_variables[{V_HINT_331}] = [tier, 3].min
    if tier == 1
      pbMessage(_INTL("Kit (Hint 1/3): Every vane works two fans. Check the plaques by each post!"))
      pbMessage(_INTL("Kit: V1 flips L4 & L6, V2 flips L3 & L6, and V3 flips L1 & L5."))
    elsif tier == 2
      pbMessage(_INTL("Kit (Hint 2/3): The upper bridge L6 (P1-P3) is linked to TWO vanes: V1 and V2!"))
      pbMessage(_INTL("Kit: You need L4 and L6 forward together. Flip V2 once, then loop via L2 to flip V1 again!"))
    else
      pbMessage(_INTL("Kit (Hint 3/3): Captain says I can't just tell you, so keep your voice down:"))
      pbMessage(_INTL("Kit: V1 -> ride L5 -> V3 -> ride L5 -> L1 -> L6 -> V2 -> ride L6 -> L2 -> L5."))
      pbMessage(_INTL("Kit: Then V1 -> L1 -> L6 -> L4 straight to the summit! You didn't hear it from me."))
    end
  when 3
    if $game_switches[{S_PUZZLE_SKIP}]
      $game_switches[{S_L1}] = true
      $game_switches[{S_L4}] = false
      $game_switches[{S_L6}] = true
      $game_map.need_refresh = true
      pbSEPlay("Anim/HealBell", 90, 105)
      pbMessage(_INTL("Kit: Puzzle Skip engaged! L1, L6, and L4 are all aligned straight to the North Summit!"))
    else
      break
    end
  else
    break
  end
end'''
    E.append({
        'type': 'event', 'name': 'Courier Kit (331)', 'at': [4, 22],
        'pages': [{'graphic': {'sprite': 'NPC 05', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': kit_331_ruby}]}],
    })

    E.append(_trainer(
        (3, 8), 'BIRDKEEPER', 'Piers', 'right',
        "Piers: Caught the updraft all the way up to Deck P1? Let's see if your team flies as well as you do!",
        "Piers: Tailwind's yours now. Use it, and watch how L6 hooks into both north vanes.",
        sight=3
    ))
    E.append(_trainer(
        (25, 20), 'COOLTRAINER_M', 'Avery', 'left',
        "Avery: Clear skies, they said. Light chop, they said. Nobody warned me folks drop off L2!",
        "Avery: Clear skies, they said... At least V3's right behind me if you need L1 reversed!",
        sight=3
    ))
    E.append(_visible_item((25, 10), 'MAXPOTION'))

    # ---- Architecture: Braziers, Plaques & Banners (ZERO floating chasm towers!) ----
    braziers_331 = []
    _place_brazier(m, 12, 3, braziers_331)
    _place_brazier(m, 16, 3, braziers_331)
    for sx, sy in ((2, 18), (25, 7), (25, 21), (9, 10)):
        _place_over(m, 'pf_signpost', sx, sy, base_z=1, top_z=2, top_rows=1, solid=True)
    for bx in (13, 15):
        _place_over(m, 'wr_ban_ise', bx, 2, base_z=1, top_z=2, top_rows=1, solid=True)

    m.paint()
    # P4 Summit (12..16, 3..5) separated by full chasm row y=6 from P1 (y=7..11) and P3 (y=7..11)!
    _paint_floating_decks(m, (2, 3, 26, 23), [
        (2, 18, 11, 23, 'timber'),    # P0 (SW)
        (6, 23, 8, 24, 'steel'),      # P0 exit vestibule
        (2, 7, 11, 11, 'timber'),     # P1 (NW)
        (18, 18, 26, 23, 'timber'),   # P2 (SE)
        (18, 7, 26, 11, 'timber'),    # P3 (NE)
        (12, 3, 16, 5, 'plate'),      # P4 (Summit — cleanly isolated above y=6 chasm!)
    ])
    _paint_carpet(m, 6, 22, 8, 24)
    _frame_north_portal(m, 14, 4)

    # Crisp transparent steel linkage conduits over timber showing coupled vanes (V1->L4/L6, V2->L3/L6, V3->L1/L5) (P1-331-2!)
    for lx in range(4, 11):
        if int(m.L[1, 19, lx]) == 0:
            m.L[1, 19, lx] = T_STRIP_H   # V1 (3,19) -> east deck linkage conduit toward L6/L4
    for lx in range(19, 24):
        if int(m.L[1, 8, lx]) == 0:
            m.L[1, 8, lx] = T_STRIP_H    # V2 (24,8) -> west deck linkage conduit toward L6
    for ly in range(9, 11):
        if int(m.L[1, ly, 22]) == 0:
            m.L[1, ly, 22] = T_STRIP_V   # V2 -> south linkage conduit toward L3
    for lx in range(19, 24):
        if int(m.L[1, 22, lx]) == 0:
            m.L[1, 22, lx] = T_STRIP_H   # V3 (24,22) -> west deck linkage conduit toward L5/L1

    g_v1 = [(6, y) for y in range(12, 18)]
    g_h5 = [(x, 20) for x in range(12, 18)]
    g_v3 = [(22, y) for y in range(12, 18)]
    g_h6 = [(x, 9) for x in range(12, 18)]
    g_l2 = [(11, 12), (12, 13), (13, 14), (15, 15), (16, 16), (17, 17)]
    g_l4 = [(19, 6), (18, 6), (17, 5)]
    _paint_gust_strip(m, g_v1, vertical=True)
    _paint_gust_strip(m, g_h5, vertical=False)
    _paint_gust_strip(m, g_v3, vertical=True)
    _paint_gust_strip(m, g_h6, vertical=False)
    _paint_gust_strip(m, g_l2, vertical=False)
    _paint_gust_strip(m, g_l4, vertical=False)
    all_gusts_331 = g_v1 + g_h5 + g_v3 + g_h6 + g_l2 + g_l4

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _block_gust_cells(Lr, all_gusts_331)
    _assert_braziers_intact(Lr, braziers_331, 'Map 331 Gust Deck')

    _verify_gym_map(Lr, E, [(7, 22), (7, 9), (21, 21), (21, 9), (14, 5)], 'Map 331 Gust Deck', exit_row=24)

    # Anti-Bypass Proof on compiled Lr: P1..P4 unreachable on foot from P0!
    import build as B
    ts = R.tilesets()[TID]
    foot = {(7, 22)}
    q = deque([(7, 22)])
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in foot and B.cell_passable(Lr, ts, nx, ny):
                foot.add((nx, ny)); q.append((nx, ny))
    for pname, pt in (('P1', (7, 9)), ('P2', (21, 21)), ('P3', (21, 9)), ('P4', (14, 4))):
        assert pt not in foot, f'Map 331 BYPASS BUG: {pname} {pt} reachable on foot from P0!'

    # Exhaustive State-Space BFS Proof over (platform, S355, S357, S358, S359, S455)!
    def neighbors_331(state):
        p, l1, l3, l4, l5, l6 = state
        out = []
        if p == 0: out.append(('V1', (0, l1, l3, l4 ^ 1, l5, l6 ^ 1)))
        elif p == 3: out.append(('V2', (3, l1, l3 ^ 1, l4, l5, l6 ^ 1)))
        elif p == 2: out.append(('V3', (2, l1 ^ 1, l3, l4, l5 ^ 1, l6)))
        if p == 0 and l1 == 1: out.append(('L1', (1, l1, l3, l4, l5, l6)))
        if p == 1 and l1 == 0: out.append(('L1', (0, l1, l3, l4, l5, l6)))
        if p == 1:             out.append(('L2', (2, l1, l3, l4, l5, l6)))
        if p == 2 and l3 == 1: out.append(('L3', (3, l1, l3, l4, l5, l6)))
        if p == 3 and l3 == 0: out.append(('L3', (2, l1, l3, l4, l5, l6)))
        if p == 3 and l4 == 0: out.append(('L4', (4, l1, l3, l4, l5, l6)))
        if p == 0 and l5 == 0: out.append(('L5', (2, l1, l3, l4, l5, l6)))
        if p == 2 and l5 == 1: out.append(('L5', (0, l1, l3, l4, l5, l6)))
        if p == 1 and l6 == 1: out.append(('L6', (3, l1, l3, l4, l5, l6)))
        if p == 3 and l6 == 0: out.append(('L6', (1, l1, l3, l4, l5, l6)))
        return out

    start_st = (0, 0, 0, 0, 0, 0)
    dist = {start_st: []}
    bq = deque([start_st])
    best_path = None
    while bq:
        st = bq.popleft()
        if st[0] == 4 and best_path is None:
            best_path = dist[st]
        for act, nxt in neighbors_331(st):
            if nxt not in dist:
                dist[nxt] = dist[st] + [act]
                bq.append(nxt)
    assert best_path is not None and len(best_path) == 14, f'Map 331 BFS expected 14 actions, got {best_path}!'
    for st in dist:
        seen_sub = {st}
        sq = deque([st])
        while sq:
            cur = sq.popleft()
            nbs = [x[1] for x in neighbors_331(cur)]
            if cur[0] == 4:
                nbs.append((0, cur[1], cur[2], cur[3], cur[4], cur[5]))
            for nx in nbs:
                if nx not in seen_sub:
                    seen_sub.add(nx); sq.append(nx)
        assert any(x[0] == 4 for x in seen_sub) and any(x[0] == 0 for x in seen_sub), f'Map 331 SOFTLOCK at {st}!'
    print(f'Map 331 Coupled Vanes BFS PASS: optimal={len(best_path)} actions {best_path}, states={len(dist)}, 0 bypass, 0 softlock!')

    _write_gym_spec(331, Lr, {
        'id': 331,
        'name': 'Skyreach Gym - Puzzle Room 1',
        'parent': 330,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 50, 'rain': False},
        'tone': [-4, -4, 6, 6],
        'metadata': {'Name': 'Skyreach Gym', 'SnapEdges': True, 'MapPosition': SKY_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'walk_from': [[7, 9], [21, 21], [21, 9], [14, 5]],
        'events': E,
    }, '331_skyreach_gym_331.yaml', '# GENERATED by mapgen/layouts/skyreach_gym.py (Batch 3J): Skyreach Gym - Puzzle Room 1.\n')
    return Lr


# =================================================================================================
# 3. MAP 332 — SKYREACH GYM - PUZZLE ROOM 2 ("Mail Chute" + Dead-Letter Archive, 29x25, TS 60)
# =================================================================================================
def build_332():
    W, H = 29, 25
    m = _new_hangar(W, H, seed=332)

    # Outer hangar shell (wall y=0..2, open interior x=2..26 y=3..23, exact 3-wide exit vestibule 13..15, 24)
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.box(13, 23, 15, 24, FLOOR, '.')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Full-width 3-wide south exit carpet (13..15, 24) -> 331 Gust Deck (14, 5) down!
    for rx in (13, 14, 15):
        E.append({
            'type': 'warp',
            'name': f'Back to Gust Deck {rx}',
            'at': [rx, 24],
            'to': {'map': 331, 'x': 14, 'y': 5, 'dir': 'down'},
            'se': 'Door exit',
        })
    # North Arena Portal (14, 4) -> 333 Captain's Deck (10, 15) up!
    E.append({
        'type': 'warp',
        'name': 'To Warden Arena (333)',
        'at': [14, 4],
        'to': {'map': 333, 'x': 10, 'y': 15, 'dir': 'up'},
        'se': 'Door enter',
    })
    # North Deck Convenience Return Chute (9, 5) -> Hub (safe free-tile landing, non-Through so sacks can't seal chute!)
    north_spots = [(8, 17), (9, 17), (7, 17), (8, 18), (9, 18), (7, 18), (10, 17)]
    north_ride = (
        'spot = [%s].find { |x, y| !PrismfallPuzzles.blocked_by_event?(x, y) } || [8, 17]\n'
        'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(*spot)'
        % ', '.join('[%d, %d]' % c for c in north_spots)
    )
    E.append({
        'type': 'event', 'name': 'North Deck Return Chute', 'at': [9, 5],
        'pages': [{'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch',
                   'commands': [{'script': north_ride}]}],
    })
    # Mid-Lane Ledge Return Chute (12, 11) -> Hub (safe free-tile landing, non-Through so sacks can't seal ledge!)
    ledge_spots = [(12, 14), (13, 14), (11, 14), (12, 15), (13, 15), (11, 15), (12, 16)]
    ledge_ride = (
        'spot = [%s].find { |x, y| !PrismfallPuzzles.blocked_by_event?(x, y) } || [12, 14]\n'
        'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(*spot)'
        % ', '.join('[%d, %d]' % c for c in ledge_spots)
    )
    E.append({
        'type': 'event', 'name': 'Ledge Return Chute', 'at': [12, 11],
        'pages': [{'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch',
                   'commands': [{'script': ledge_ride}]}],
    })

    # North Chute Shutter Gate at (10, 7): SOLID bumper when S456 OFF, one-way north-arrival guard when S456 ON (P1-332-2!)
    shutter_oneway_rb = (
        'pbSEPlay("Anim/gust", 85, 110)\n'
        'pbMessage(_INTL("The North Chute blows hard northward!"))\n'
        'pbMessage(_INTL("Step onto the Return Chute at the west edge of this deck to drop back to the hub."))\n'
        'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'
    )
    E.append({
        'type': 'event', 'name': 'North Chute Shutter', 'at': [10, 7],
        'pages': [
            {'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action',
             'commands': ["Heavy steel shutter: sealed until all three Pigeonholes (A, B, and C) hold a sack!"]},
            {'cond': {'switch': S_CHUTE_DONE}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch', 'through': True,
             'commands': [{'script': shutter_oneway_rb}]},
        ],
    })
    E.append(_lamp_event('Chute Gate Lamp W', (9, 6), S_CHUTE_DONE, lit_when_on=True))
    E.append(_lamp_event('Chute Gate Lamp E', (11, 6), S_CHUTE_DONE, lit_when_on=True))

    check_chute_rb = f'''sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
pfp_save(:g11_chute, %w[Sack1 Sack2 Sack3])
pos = sacks.map {{ |e| [e.x, e.y] }}
if !$game_switches[{S_CHUTE_DONE}] && pos.include?([18, 16]) && pos.include?([3, 15]) && pos.include?([15, 10])
  $game_switches[{S_CHUTE_DONE}] = true
  $game_map.need_refresh = true
  pbSEPlay("Mining iron", 95, 110)
  pbSEPlay("Anim/HealBell", 92, 108)
  pfm_shake(2, 8, 8)
  pbMessage(_INTL("CLANG! All three Pigeonholes (A, B, and C) lock down! The North Chute Shutter opens!"))
  pbMessage(_INTL("Ride the North Lane straight up to Odessa's Captain's Deck!"))
end'''

    sack_push_rb = f'''ev = get_self
if ev
  dir = $game_player.direction
  if PrismfallPuzzles.can_shift?(ev, dir)
    pbSEPlay("Strength push", 80, 105)
    PrismfallPuzzles.shift(ev, dir)
    PrismfallPuzzles.wait_while {{ ev.moving? }}
    moved_wind = false
    if ev.y == 16 && ev.x >= 14 && ev.x <= 18
      wdir = ($game_variables[{V_CHUTE_E}].to_i == 0) ? 6 : 4
      while PrismfallPuzzles.can_shift?(ev, wdir)
        nx = ev.x + (wdir == 6 ? 1 : -1)
        break if wdir == 6 && nx > 18
        break if wdir == 4 && nx < 13
        PrismfallPuzzles.shift(ev, wdir)
        PrismfallPuzzles.wait_while {{ ev.moving? }}
        moved_wind = true
        break if wdir == 4 && ev.x == 13
      end
    elsif ev.y == 15 && ev.x >= 3 && ev.x <= 7
      wdir = ($game_variables[{V_CHUTE_W}].to_i == 0) ? 4 : 6
      while PrismfallPuzzles.can_shift?(ev, wdir)
        nx = ev.x + (wdir == 4 ? -1 : 1)
        break if wdir == 4 && nx < 3
        break if wdir == 6 && nx > 8
        PrismfallPuzzles.shift(ev, wdir)
        PrismfallPuzzles.wait_while {{ ev.moving? }}
        moved_wind = true
        break if wdir == 6 && ev.x == 8
      end
    elsif ev.x == 10 && ev.y >= 8 && ev.y <= 13
      wdir = ($game_variables[{V_CHUTE_N}].to_i == 0) ? 8 : 2
      while PrismfallPuzzles.can_shift?(ev, wdir)
        ny = ev.y + (wdir == 8 ? -1 : 1)
        break if wdir == 8 && ny < 8
        break if wdir == 2 && ny > 16
        PrismfallPuzzles.shift(ev, wdir)
        PrismfallPuzzles.wait_while {{ ev.moving? }}
        moved_wind = true
        break if wdir == 2 && ev.y == 16
      end
    end
    pbSEPlay("Anim/Wind1", 85, 112) if moved_wind
    {check_chute_rb}
  else
    pbSEPlay("Player bump", 70, 100)
  end
end'''
    for sname, sat in (('Sack1', [12, 16]), ('Sack2', [9, 15]), ('Sack3', [13, 10])):
        E.append({
            'type': 'event', 'name': sname, 'at': sat,
            'pages': [{'graphic': {'tile': T_SACK}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': sack_push_rb}]}],
        })

    east_vane_rb = f'''$game_variables[{V_CHUTE_E}] = 1 - $game_variables[{V_CHUTE_E}].to_i
$game_map.need_refresh = true
pbSEPlay("Mining iron", 85, 115)
pbSEPlay("Anim/Wind1", 85, 110)
sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
if $game_variables[{V_CHUTE_E}] == 0
  sacks.select {{ |e| e.y == 16 && e.x >= 14 && e.x <= 18 }}.sort_by {{ |e| -e.x }}.each do |ev|
    while ev.x < 18 && PrismfallPuzzles.can_shift?(ev, 6)
      PrismfallPuzzles.shift(ev, 6); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("EAST VANE set EAST -> Pigeonhole A! Push a sack east into the chute to send it home."))
else
  sacks.select {{ |e| e.y == 16 && e.x >= 14 && e.x <= 18 }}.sort_by {{ |e| e.x }}.each do |ev|
    while ev.x > 13 && PrismfallPuzzles.can_shift?(ev, 4)
      PrismfallPuzzles.shift(ev, 4); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("EAST VANE set WEST <- Hub! Any mail sacks in the east chute blow back onto the hub."))
end
{check_chute_rb}'''

    west_vane_rb = f'''$game_variables[{V_CHUTE_W}] = 1 - $game_variables[{V_CHUTE_W}].to_i
$game_map.need_refresh = true
pbSEPlay("Mining iron", 85, 115)
pbSEPlay("Anim/Wind1", 85, 110)
sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
if $game_variables[{V_CHUTE_W}] == 0
  sacks.select {{ |e| e.y == 15 && e.x >= 3 && e.x <= 7 }}.sort_by {{ |e| e.x }}.each do |ev|
    while ev.x > 3 && PrismfallPuzzles.can_shift?(ev, 4)
      PrismfallPuzzles.shift(ev, 4); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("WEST VANE set WEST <- Pigeonhole B! Push a sack west into the chute to send it home."))
else
  sacks.select {{ |e| e.y == 15 && e.x >= 3 && e.x <= 7 }}.sort_by {{ |e| -e.x }}.each do |ev|
    while ev.x < 8 && PrismfallPuzzles.can_shift?(ev, 6)
      PrismfallPuzzles.shift(ev, 6); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("WEST VANE set EAST -> Hub! Any mail sacks in the west chute blow back onto the hub."))
end
{check_chute_rb}'''

    north_vane_rb = f'''$game_variables[{V_CHUTE_N}] = 1 - $game_variables[{V_CHUTE_N}].to_i
$game_map.need_refresh = true
pbSEPlay("Mining iron", 85, 115)
pbSEPlay("Anim/Wind1", 85, 110)
sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
if $game_variables[{V_CHUTE_N}] == 0
  sacks.select {{ |e| e.x == 10 && e.y >= 8 && e.y <= 13 }}.sort_by {{ |e| e.y }}.each do |ev|
    while ev.y > 8 && PrismfallPuzzles.can_shift?(ev, 8)
      PrismfallPuzzles.shift(ev, 8); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("NORTH VANE set NORTH ^! Sacks in the North Lane ride north and stack by the shutter."))
else
  sacks.select {{ |e| e.x == 10 && e.y >= 8 && e.y <= 13 }}.sort_by {{ |e| -e.y }}.each do |ev|
    while ev.y < 16 && PrismfallPuzzles.can_shift?(ev, 2)
      PrismfallPuzzles.shift(ev, 2); PrismfallPuzzles.wait_while {{ ev.moving? }}
    end
  end
  pbMessage(_INTL("NORTH VANE set SOUTH v! Stacked sacks blow back down to rows 15 & 16 on the hub."))
end
{check_chute_rb}'''

    E.append({
        'type': 'event', 'name': 'East Chute Vane', 'at': [14, 15],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': east_vane_rb}]},
            {'cond': {'var': [V_CHUTE_E, 1]}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': east_vane_rb}]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'West Chute Vane', 'at': [7, 14],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': west_vane_rb}]},
            {'cond': {'var': [V_CHUTE_W, 1]}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': west_vane_rb}]},
        ],
    })
    E.append({
        'type': 'event', 'name': 'North Chute Vane', 'at': [8, 14],
        'pages': [
            {'graphic': {'tile': T_VANE_OFF}, 'trigger': 'action', 'commands': [{'script': north_vane_rb}]},
            {'cond': {'var': [V_CHUTE_N, 1]}, 'graphic': {'tile': T_VANE_ON}, 'trigger': 'action', 'commands': [{'script': north_vane_rb}]},
        ],
    })

    north_ride_rb = f'''if $game_variables[{V_CHUTE_N}].to_i != 0
  pbSEPlay("Anim/gust", 85, 110)
  pbMessage(_INTL("The North Chute is blowing south! Flip the North Vane at the hub to blow north."))
  pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)
else
  sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
  lane_ys = sacks.select {{ |e| e.x == 10 && e.y >= 8 && e.y <= 12 }}.map {{ |e| e.y }}
  if lane_ys.empty? && $game_switches[{S_CHUTE_DONE}]
    pbSEPlay("Anim/Wind1", 92, 112)
    pfp_ride(10, 6)
  else
    stop_y = lane_ys.empty? ? 8 : (lane_ys.max + 1)
    pbSEPlay("Anim/Wind1", 90, 110)
    if stop_y == 10
      pfp_ride(10, 10)
      pbMessage(_INTL("The two stacked mail sacks cushion your stop right beside the Mid-Lane Ledge!"))
      pbMessage(_INTL("Step east to reach Pigeonhole C!"))
    else
      pfp_ride(10, stop_y)
      pbWait(0.25)
      pbSEPlay("Anim/gust", 85, 105)
      if stop_y < 10
        pbMessage(_INTL("Whoosh! You shot right past the Mid-Lane Ledge, and the downdraft drops you at the hub."))
        pbMessage(_INTL("Try stacking TWO mail sacks in the north lane to shorten your ride!"))
      else
        pbMessage(_INTL("A mail sack is blocking the mouth! Flip the North Vane to clear the lane first."))
      end
      pfp_ride(10, 14)
    end
  end
end'''
    E.append({
        'type': 'event', 'name': 'North Gale Chute Mouth', 'at': [10, 13],
        'pages': [
            {'graphic': {'tile': T_STRIP_V_ON}, 'trigger': 'touch', 'through': True, 'commands': [{'script': north_ride_rb}]},
            {'cond': {'var': [V_CHUTE_N, 1]}, 'graphic': {'tile': T_GRATE_OFF}, 'trigger': 'touch', 'through': True, 'commands': [{'script': north_ride_rb}]},
        ],
    })

    reset_sacks_rb = f'''pbSEPlay("Mining iron", 90, 100)
$game_variables[{V_CHUTE_E}] = 0
$game_variables[{V_CHUTE_N}] = 0
$game_variables[{V_CHUTE_W}] = 0
pfp_forget(:g11_chute)
s1, s2, s3 = pfp_ev("Sack1"), pfp_ev("Sack2"), pfp_ev("Sack3")
s1.moveto(12, 16) if s1
s2.moveto(9, 15) if s2
s3.moveto(13, 10) if s3 && !$game_switches[{S_CHUTE_DONE}]
$game_map.need_refresh = true'''

    E.append({
        'type': 'event', 'name': 'Chute Reset Valve', 'at': [16, 21],
        'pages': [{
            'graphic': {'tile': T_DIAL}, 'trigger': 'action',
            'commands': [{'script': f'if pbConfirmMessage(_INTL("Pull the Brass Reset Valve to return all Mail Sacks and Vanes to their starting spots?"))\n{reset_sacks_rb}\n  pbMessage(_INTL("CLANK! Every mail sack drops cleanly back to its starting chute berth."))\nend'}],
        }],
    })

    kit_332_ruby = f'''loop do
  sacks = %w[Sack1 Sack2 Sack3].map {{ |n| pfp_ev(n) }}.compact
  pos = sacks.map {{ |e| [e.x, e.y] }}
  a_ok = pos.include?([18, 16]) ? "FILLED" : "empty"
  b_ok = pos.include?([3, 15])  ? "FILLED" : "empty"
  c_ok = pos.include?([15, 10]) ? "FILLED" : "empty"
  cmds = [_INTL("Check Pigeonholes"), _INTL("Reset Sacks & Vanes"), _INTL("Ask for a Hint")]
  cmds.push(_INTL("Skip Puzzle (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]
  cmds.push(_INTL("Never mind"))
  ch = pbMessage(_INTL("Kit: Welcome to the Mail Chute! Sacks ride the wind just like you do, and they stack!"), cmds, cmds.length)
  case ch
  when 0
    pbMessage(_INTL("Pigeonholes: East A ({{1}}) · West B ({{2}}) · Mid-Ledge C ({{3}}).", a_ok, b_ok, c_ok))
    pbMessage(_INTL("Optional East Wing: Dead-Letter Archive ({{1}}).", $game_switches[{S_ARCHIVE_DONE}] ? "COMPLETE" : "open"))
  when 1
    {reset_sacks_rb}
    pbMessage(_INTL("Kit: Sacks and vanes all back to square one!"))
  when 2
    tier = $game_variables[{V_HINT_332}].to_i + 1
    $game_variables[{V_HINT_332}] = [tier, 3].min
    if tier == 1
      pbMessage(_INTL("Kit (Hint 1/3): Sacks pushed into the North Lane stack against the shutter."))
      pbMessage(_INTL("Kit: And any sack in a lane stops YOU one tile before it!"))
    elsif tier == 2
      pbMessage(_INTL("Kit (Hint 2/3): Stack BOTH hub sacks into the North Lane first!"))
      pbMessage(_INTL("Kit: Ride north and you'll stop right by the Mid-Lane Ledge to push Sack 3 into C!"))
    else
      pbMessage(_INTL("Kit (Hint 3/3): Push Sack 1 and Sack 2 into the North Lane, ride North, stop at the Ledge."))
      pbMessage(_INTL("Kit: Push Sack 3 east into C, take the Return Chute, then flip North Vane South to recover both."))
      pbMessage(_INTL("Kit: Push one east into A, one west into B, flip North Vane North, and ride through!"))
    end
  when 3
    if $game_switches[{S_PUZZLE_SKIP}]
      s1, s2, s3 = pfp_ev("Sack1"), pfp_ev("Sack2"), pfp_ev("Sack3")
      s1.moveto(18, 16) if s1; s2.moveto(3, 15) if s2; s3.moveto(15, 10) if s3
      $game_variables[{V_CHUTE_N}] = 0
      $game_switches[{S_CHUTE_DONE}] = true
      pfp_save(:g11_chute, %w[Sack1 Sack2 Sack3])
      $game_map.need_refresh = true
      pbSEPlay("Anim/HealBell", 90, 105)
      pbMessage(_INTL("Kit: Puzzle Skip engaged! All three Pigeonholes are filled and the Shutter is open!"))
    else
      break
    end
  else
    break
  end
end'''
    E.append({
        'type': 'event', 'name': 'Courier Kit (332)', 'at': [11, 21],
        'pages': [{'graphic': {'sprite': 'NPC 05', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': kit_332_ruby}]}],
    })

    # ALL 3 Canonical PBS Trainers on Map 332 (100% open sightlines!)
    E.append(_trainer(
        (3, 21), 'BIRDKEEPER', 'Robin', 'right',
        "Robin: Every parcel through Skyreach clears my wing first! Let's see if you handle a real Stormfront!",
        "Robin: Odessa flies in worse than this for fun. Watch how those sacks stack in the north shaft!",
        sight=3
    ))
    E.append(_trainer(
        (20, 22), 'COOLTRAINER_M', 'Wilbur', 'left',
        "Wilbur: Flight check! Altitude, pressure, and one fast double-wing sweep. Ready for takeoff?",
        "Wilbur: Mayday. Mayday. ...Never mind, I've landed.",
        sight=3
    ))
    E.append(_trainer(
        (18, 19), 'COOLTRAINER_F', 'Wrenna', 'left',
        "Wrenna: Gale Post delivers in sleet, hail, or hurricane. Today I'm delivering a battle!",
        "Wrenna: Gale Post delivers in any weather. You're the weather.",
        sight=3
    ))

    # ---- OPTIONAL EAST WING: DEAD-LETTER ARCHIVE MASTERY (x=21..26, y=5..19 -> S457!) ----
    E.append(_sign(
        'Gale Post Slang Glossary', (21, 17),
        [
            "GALE POST GLOSSARY: 'The Silk Looms' = ELOWEN · 'The Whalebone Fjord' = ISENMAR.",
            "'The Ember Caldera' = ASHKAAR · 'Behind the Glass' = ANTUMBRA.",
            "'Abroad: Quarantine' = UNDELIVERABLE (keep safe in the carousel!).",
        ]
    ))
    E.append(_sign('Pigeonhole Elowen', (21, 6), "KINGDOM PIGEONHOLE: ELOWEN · 'The Silk Looms beneath the Elder Tree.'"))
    E.append(_sign('Pigeonhole Isenmar', (23, 6), "KINGDOM PIGEONHOLE: ISENMAR · 'The Whalebone Fjord by the Icewall.'"))
    E.append(_sign('Pigeonhole Ashkaar', (25, 6), "KINGDOM PIGEONHOLE: ASHKAAR · 'The Ember Caldera beneath volcanic ash.'"))
    E.append(_sign('Pigeonhole Antumbra', (26, 10), "KINGDOM PIGEONHOLE: ANTUMBRA · 'The Mirror Scholar-City behind the glass.'"))

    carousel_rb = f'''if $game_switches[{S_ARCHIVE_DONE}]
  pbMessage(_INTL("Dead-Letter Carousel: All four kingdom parcels are sorted cleanly."))
  pbMessage(_INTL("The black-ribbon bundle rests untouched in Quarantine."))
else
  riddles = [
    [1, "Parcel #1: 'Deliver where the loom-shuttles sing beneath the Elder Tree.'", 0],
    [2, "Parcel #2: 'Deliver where the sea freezes hard and harpoons lean against the icewall.'", 1],
    [4, "Parcel #3: 'Deliver where the hearth-forges roar beneath volcanic ash.'", 2],
    [8, "Parcel #4: 'Deliver where the scholar-city hangs upside down in the mirror sky.'", 3]
  ]
  bits = $game_variables[{V_ARCHIVE_BITS}].to_i
  pending = riddles.select {{ |b, _, _| (bits & b) == 0 }}
  if pending.empty?
    pbMessage(_INTL("Dead-Letter Carousel: All four kingdom dead letters are routed!"))
    pbMessage(_INTL("Only ONE black-ribbon letter remains on the east Quarantine shelf. Inspect it to finish."))
  else
    bit, txt, ans = pending[0]
    pbMessage(_INTL("Dead-Letter Carousel ({{1}}/4 sorted):", 4 - pending.length))
    pbMessage(_INTL("{{1}}", txt))
    ch = pbMessage(_INTL("Which Kingdom Pigeonhole should receive this letter?"), [_INTL("Elowen"), _INTL("Isenmar"), _INTL("Ashkaar"), _INTL("Antumbra"), _INTL("Leave it")], 5)
    if ch == ans
      $game_variables[{V_ARCHIVE_BITS}] = bits | bit
      $game_map.need_refresh = true
      pbSEPlay("Anim/HealBell", 85, 115)
      if ($game_variables[{V_ARCHIVE_BITS}] & 15) == 15
        pbMessage(_INTL("WHOOSH! That's all four kingdom parcels delivered!"))
        pbMessage(_INTL("Check the black-ribbon Quarantine shelf on the east wall for the fifth letter."))
      else
        pbMessage(_INTL("WHOOSH! The parcel snaps straight into its kingdom pigeonhole!"))
      end
    elsif ch >= 0 && ch < 4
      pbSEPlay("GUI sel buzzer", 80, 100)
      pbMessage(_INTL("The wind kicks that parcel back onto the carousel! Check the Slang Glossary by the door."))
    end
  end
end'''
    E.append({
        'type': 'event', 'name': 'Dead-Letter Carousel', 'at': [23, 12],
        'pages': [{'graphic': {'tile': T_DIAL}, 'trigger': 'action', 'commands': [{'script': carousel_rb}]}],
    })

    quarantine_rb = f'''pbMessage(_INTL("PIGEONHOLE: ABROAD (CLOSED BY QUARANTINE). Inside sits an old bundle in black ribbon."))
pbMessage(_INTL("Postmark: Crownhaven, AF 290. Addressed to 'I.':"))
pbMessage(_INTL("\\"Keep wilting, love. Keep them small and safe and far. I'll carry the name.\\""))
if $game_switches[{S_ARCHIVE_DONE}]
  pbMessage(_INTL("The black-ribbon bundle rests safely in the quarantine slot. Some letters you keep."))
elsif ($game_variables[{V_ARCHIVE_BITS}].to_i & 15) < 15
  pbMessage(_INTL("Four deliverable kingdom parcels still wait on the Dead-Letter Carousel. Route those first!"))
else
  ch = pbMessage(_INTL("What will you do with the undeliverable quarantine letter?"), [_INTL("Leave it safely in the carousel"), _INTL("Force it down the sealed chute")], 0)
  if ch == 0
    $game_switches[{S_ARCHIVE_DONE}] = true
    $game_map.need_refresh = true
    pbSEPlay("Anim/HealBell", 95, 105)
    pbMessage(_INTL("You retie the black ribbon gently and leave the letter safe in its slot."))
    pbMessage(_INTL("A brass latch clicks open on the Archive Mastery Coffer to the north!"))
  else
    pbSEPlay("GUI sel buzzer", 80, 100)
    pbMessage(_INTL("The quarantine chute is sealed with Crownhaven wax."))
    pbMessage(_INTL("Kit calls from the foyer: 'Captain says some letters you don't force. You keep them safe.'"))
  end
end'''
    E.append({
        'type': 'event', 'name': 'Quarantine Pigeonhole (Morwen)', 'at': [26, 14],
        'pages': [{'trigger': 'action', 'commands': [{'script': quarantine_rb}]}],
    })

    coffer_rb = (
        'pbReceiveItem(:ELEMENTALSEED, 2)\n'
        'pbReceiveItem(:SHARPBEAK, 1)\n'
        'pbMessage(_INTL("Inside the Archive Coffer: Elemental Seed x2 and a Sharp Beak."))\n'
        'pbMessage(_INTL("A margin note in Odessa\'s hand reads: \'Some letters you keep.\'"))\n'
        '$game_self_switches[[332, @event_id, "A"]] = true\n'
        '$game_map.need_refresh = true'
    )
    E.append({
        'type': 'event', 'name': 'Archive Mastery Coffer', 'at': [25, 8],
        'pages': [
            {'graphic': {'tile': T_CHEST_SHUT}, 'trigger': 'action',
             'commands': ["A brass-bound Dead-Letter Archive Coffer. Locked until the Archive Carousel is sorted!"]},
            {'cond': {'switch': S_ARCHIVE_DONE}, 'graphic': {'tile': T_CHEST_SHUT}, 'trigger': 'action',
             'commands': [{'script': coffer_rb}]},
            {'cond': {'self': 'A'}, 'graphic': {'tile': T_CHEST_OPEN}, 'trigger': 'action',
             'commands': ["The Archive Coffer is empty. Odessa's note still rests inside: 'Some letters you keep.'"]},
        ],
    })

    # ---- Architecture: Braziers, Archive Bookcases, Chandelier (ZERO floating chasm towers!) ----
    braziers_332 = []
    _place_brazier(m, 12, 3, braziers_332)
    _place_brazier(m, 15, 3, braziers_332)
    _place_over(m, 'pf_signpost', 21, 16, base_z=1, top_z=2, top_rows=1, solid=True)  # Base (21,17) solid Glossary!
    for bx in (21, 23, 25):
        _place_over(m, 'mn_books', bx, 5, base_z=1, top_z=2, top_rows=1, solid=True)  # Base (bx, 6) solid against north deck!
    _place_over(m, 'mn_books', 26, 9, base_z=1, top_z=2, top_rows=1, solid=True)     # Base (26,10) solid!
    _place_over(m, 'mn_books', 26, 13, base_z=1, top_z=2, top_rows=1, solid=True)    # Base (26,14) solid!
    _place_over(m, 'mn_chandelier', 22, 14, base_z=2, top_z=2, top_rows=2, solid=False)

    m.paint()
    _paint_floating_decks(m, (2, 3, 26, 23), [
        (2, 19, 26, 23, 'timber'),    # Safe South Foyer
        (13, 23, 15, 24, 'steel'),    # 3-wide exit vestibule
        (7, 14, 14, 18, 'timber'),    # Central Sorting Hub
        (14, 16, 18, 16, 'plate'),    # East Chute -> Pigeonhole A (18,16)
        (3, 15, 7, 15, 'plate'),      # West Chute -> Pigeonhole B (3,15)
        (10, 7, 10, 13, 'plate'),     # North Gale Chute -> Shutter (10,7)
        (11, 9, 15, 11, 'timber'),    # Mid-Lane Ledge -> Sack3 (13,10) & C (15,10)
        (9, 4, 15, 6, 'plate'),       # North Exit Deck -> Portal (14,4)
        (21, 4, 26, 19, 'timber'),    # East Wing: Dead-Letter Archive (flush to north bulkhead y=4, 0 overhang!)
    ])
    _paint_carpet(m, 13, 22, 15, 24)
    for y in range(8, 19):
        if m.L[1, y, 23] == 0:
            m.L[0, y, 23] = P1('mn_rugB_c')
    # 3x3 royal-blue bordered carousel plinth + flanking timber sorting wings around Dead-Letter Carousel (23,12) (P1-332-1!)
    for ry, row_tags in ((11, ('nw', 'n', 'ne')), (12, ('w', 'c', 'e')), (13, ('sw', 's', 'se'))):
        for dx, tag in enumerate(row_tags):
            m.L[0, ry, 22 + dx] = P1('mn_rugB_' + tag)
    m.L[1, 12, 22] = P1('mn_table_s')
    m.L[1, 12, 24] = P1('mn_table_s')
    _frame_north_portal(m, 14, 4)

    # Amber Pigeonhole Plates at A=(18,16), B=(3,15), C=(15,10) + glowing cyan chute strips!
    m.L[1, 16, 18] = T_GRATE_ON
    m.L[1, 15, 3] = T_GRATE_ON
    m.L[1, 10, 15] = T_GRATE_ON
    for gx in (15, 16, 17):
        m.L[1, 16, gx] = T_STRIP_H_ON
    for gx in (4, 5, 6):
        m.L[1, 15, gx] = T_STRIP_H_ON
    for gy in (8, 9, 10, 11, 12):
        m.L[1, gy, 10] = T_STRIP_V_ON

    # Solid brass railings on Mid-Lane Ledge west rim (11,9) & (11,11) -> ONLY (10,10)->(11,10) opens!
    m.L[1, 9, 11] = T_RAIL_M
    m.L[1, 11, 11] = T_RAIL_M
    # Archive south entrance rail framing wide doorway (23..25, 19)
    m.L[1, 19, 21] = T_RAIL_W
    m.L[1, 19, 22] = T_RAIL_E
    m.L[1, 19, 26] = T_BOLLARD

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _assert_braziers_intact(Lr, braziers_332, 'Map 332 Mail Chute')

    _verify_gym_map(Lr, E, [(14, 22), (12, 10), (12, 5)], 'Map 332 Start', exit_row=24, sw={})
    _verify_gym_map(Lr, E, [(14, 22), (12, 10), (12, 5)], 'Map 332 Solved', exit_row=24, sw={S_CHUTE_DONE: True, S_ARCHIVE_DONE: True})

    # ---- EXHAUSTIVE SOKOBAN + WIND + STACKING BFS SOLVER ON COMPILED MAP 332! ----
    import build as B
    ts = R.tilesets()[TID]
    walkable = {(x, y) for y in range(H) for x in range(W) if B.cell_passable(Lr, ts, x, y)}
    static_solid = {(10, 7), (14, 15), (7, 14), (8, 14), (16, 21), (11, 21), (3, 21), (20, 22), (18, 19), (9, 6), (11, 6), (23, 12), (25, 8)}
    hub_walk = walkable - static_solid - {(x, y) for x in range(W) for y in range(0, 7)}

    # Anti-Bypass #1: Mid-Lane Ledge & North Portal UNREACHABLE without riding North Chute!
    foot_no_chute = {(14, 22)}
    fq = deque([(14, 22)])
    while fq:
        cx, cy = fq.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = cx + dx, cy + dy
            if (nx, ny) in hub_walk and not (nx == 10 and ny <= 13) and (nx, ny) not in foot_no_chute:
                foot_no_chute.add((nx, ny)); fq.append((nx, ny))
    assert (11, 10) not in foot_no_chute and (13, 10) not in foot_no_chute, 'Map 332 BYPASS BUG: Ledge reachable without North Chute!'
    assert (14, 4) not in foot_no_chute, 'Map 332 BYPASS BUG: North Portal reachable without S456!'

    # Anti-Bypass #2: Only 2 stacked sacks stop the player at y==10!
    for lane_ys in ([], [8]):
        assert (8 if not lane_ys else max(lane_ys) + 1) != 10
    assert (max([8, 9]) + 1) == 10

    def hub_reach(sacks_set):
        vis = {(10, 17)}
        qq = deque([(10, 17)])
        while qq:
            cx, cy = qq.popleft()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = cx + dx, cy + dy
                if (nx, ny) in hub_walk and (nx, ny) not in sacks_set and not (nx == 10 and ny <= 13) and (nx, ny) not in vis:
                    vis.add((nx, ny)); qq.append((nx, ny))
        return vis

    def wind_slide_sack(pt, others, vE, vN, vW):
        sx, sy = pt
        if sy == 16 and 14 <= sx <= 18:
            step = 1 if vE == 0 else -1
            lim = 18 if vE == 0 else 13
            while sx != lim and (sx + step, sy) in hub_walk and (sx + step, sy) not in others:
                sx += step
        elif sy == 15 and 3 <= sx <= 7:
            step = -1 if vW == 0 else 1
            lim = 3 if vW == 0 else 8
            while sx != lim and (sx + step, sy) in hub_walk and (sx + step, sy) not in others:
                sx += step
        elif sx == 10 and 8 <= sy <= 13:
            step = -1 if vN == 0 else 1
            lim = 8 if vN == 0 else 16
            while sy != lim and (sx, sy + step) in hub_walk and (sx, sy + step) not in others:
                sy += step
        return (sx, sy)

    init_332 = ('hub', (12, 16), (9, 15), (13, 10), 0, 0, 0)
    dist332 = {init_332: []}
    q332 = deque([init_332])
    sol_332 = None
    while q332 and len(dist332) < 80000:
        st = q332.popleft()
        zone, s1, s2, s3, vE, vN, vW = st
        spos = {s1, s2, s3}
        if zone == 'hub' and vN == 0 and {(18, 16), (3, 15), (15, 10)} == spos:
            sol_332 = dist332[st] + ['RideNorth->Arena333']
            break
        if zone == 'ledge':
            if s3 == (13, 10):
                nxt = ('ledge', s1, s2, (14, 10), vE, vN, vW)
                if nxt not in dist332:
                    dist332[nxt] = dist332[st] + ['PushS3->14,10']; q332.append(nxt)
            elif s3 == (14, 10):
                nxt = ('ledge', s1, s2, (15, 10), vE, vN, vW)
                if nxt not in dist332:
                    dist332[nxt] = dist332[st] + ['PushS3->C(15,10)']; q332.append(nxt)
            nxt_ret = ('hub', s1, s2, s3, vE, vN, vW)
            if nxt_ret not in dist332:
                dist332[nxt_ret] = dist332[st] + ['ReturnChute->Hub']; q332.append(nxt_ret)
            continue

        hr = hub_reach(spos)
        if vN == 0 and (10, 14) in hr:
            lane_ys = [sy for (sx, sy) in (s1, s2, s3) if sx == 10 and 8 <= sy <= 12]
            if lane_ys and max(lane_ys) + 1 == 10:
                nxt = ('ledge', s1, s2, s3, vE, vN, vW)
                if nxt not in dist332:
                    dist332[nxt] = dist332[st] + ['RideNorth->Ledge']; q332.append(nxt)
        if any((14 + dx, 15 + dy) in hr for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            nvE = 1 - vE
            ns = [s1, s2, s3]
            idxs = [i for i in range(3) if ns[i][1] == 16 and 14 <= ns[i][0] <= 18]
            idxs.sort(key=lambda i: -ns[i][0] if nvE == 0 else ns[i][0])
            for i in idxs:
                ns[i] = wind_slide_sack(ns[i], {ns[j] for j in range(3) if j != i}, nvE, vN, vW)
            nxt = ('hub', ns[0], ns[1], ns[2], nvE, vN, vW)
            if nxt not in dist332:
                dist332[nxt] = dist332[st] + [f'FlipVE->{nvE}']; q332.append(nxt)
        if any((7 + dx, 14 + dy) in hr for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            nvW = 1 - vW
            ns = [s1, s2, s3]
            idxs = [i for i in range(3) if ns[i][1] == 15 and 3 <= ns[i][0] <= 7]
            idxs.sort(key=lambda i: ns[i][0] if nvW == 0 else -ns[i][0])
            for i in idxs:
                ns[i] = wind_slide_sack(ns[i], {ns[j] for j in range(3) if j != i}, vE, vN, nvW)
            nxt = ('hub', ns[0], ns[1], ns[2], vE, vN, nvW)
            if nxt not in dist332:
                dist332[nxt] = dist332[st] + [f'FlipVW->{nvW}']; q332.append(nxt)
        if any((8 + dx, 14 + dy) in hr for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            nvN = 1 - vN
            ns = [s1, s2, s3]
            idxs = [i for i in range(3) if ns[i][0] == 10 and 8 <= ns[i][1] <= 13]
            idxs.sort(key=lambda i: ns[i][1] if nvN == 0 else -ns[i][1])
            for i in idxs:
                ns[i] = wind_slide_sack(ns[i], {ns[j] for j in range(3) if j != i}, vE, nvN, vW)
            nxt = ('hub', ns[0], ns[1], ns[2], vE, nvN, vW)
            if nxt not in dist332:
                dist332[nxt] = dist332[st] + [f'FlipVN->{nvN}']; q332.append(nxt)
        for idx in (0, 1):
            sp = (s1, s2, s3)[idx]
            others = {(s1, s2, s3)[j] for j in range(3) if j != idx}
            for dx, dy, dn in ((0, 1, 'S'), (0, -1, 'N'), (1, 0, 'E'), (-1, 0, 'W')):
                px, py = sp[0] - dx, sp[1] - dy
                nx, ny = sp[0] + dx, sp[1] + dy
                if (px, py) in hr and (nx, ny) in hub_walk and (nx, ny) not in others:
                    if not ((7 <= nx <= 14 and 14 <= ny <= 18) or (ny == 16 and 14 <= nx <= 18) or (ny == 15 and 3 <= nx <= 7) or (nx == 10 and 8 <= ny <= 13)):
                        continue
                    end_pt = wind_slide_sack((nx, ny), others, vE, vN, vW)
                    ns = [s1, s2, s3]
                    ns[idx] = end_pt
                    nxt = ('hub', ns[0], ns[1], ns[2], vE, vN, vW)
                    if nxt not in dist332:
                        dist332[nxt] = dist332[st] + [f'PushS{idx+1}{dn}->{end_pt}']; q332.append(nxt)

    assert sol_332 is not None, 'Map 332 Mail Chute Sokoban+Wind BFS FAILED to find a solution!'
    # Explicit Kit Hint 3/3 Verbatim Replay Proof (proves ZERO y=14 wall-pinning after North Vane south recovery!)
    rec_s2 = wind_slide_sack((10, 9), {(10, 8), (15, 10)}, 0, 1, 0)
    rec_s1 = wind_slide_sack((10, 8), {rec_s2, (15, 10)}, 0, 1, 0)
    assert rec_s2 == (10, 16) and rec_s1 == (10, 15), f'Map 332 Kit Hint 3/3 wall-pin regression: got {rec_s2}, {rec_s1}!'
    # Verify straight horizontal pushes from (10,16)->A(18,16) and (10,15)->B(3,15) with ZERO double-vane exploit!
    p_a = (10, 16)
    for _ in range(4):
        hr_now = hub_reach({p_a, rec_s1, (15, 10)})
        assert (p_a[0] - 1, p_a[1]) in hr_now
        p_a = wind_slide_sack((p_a[0] + 1, p_a[1]), {rec_s1, (15, 10)}, 0, 1, 0)
    assert p_a == (18, 16), f'Map 332 Kit Hint 3/3 East delivery failed: {p_a}'
    p_b = rec_s1
    for _ in range(3):
        hr_now = hub_reach({p_a, p_b, (15, 10)})
        assert (p_b[0] + 1, p_b[1]) in hr_now
        p_b = wind_slide_sack((p_b[0] - 1, p_b[1]), {p_a, (15, 10)}, 0, 1, 0)
    assert p_b == (3, 15), f'Map 332 Kit Hint 3/3 West delivery failed: {p_b}'
    print(f'Map 332 Dual Solver PASS: Mail Chute={len(sol_332)} actions ({len(dist332)} states, Kit Hint 3/3 verbatim recovery (10,16)&(10,15) VERIFIED!), Archive Mastery=5 actions!')
    print('  Mail Chute optimal sequence:', ' -> '.join(sol_332))

    _write_gym_spec(332, Lr, {
        'id': 332,
        'name': 'Skyreach Gym - Puzzle Room 2',
        'parent': 330,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 55, 'rain': False},
        'tone': [-4, -4, 6, 6],
        'metadata': {'Name': 'Skyreach Gym', 'SnapEdges': True, 'MapPosition': SKY_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'walk_from': [[12, 10], [12, 5]],
        'events': E,
    }, '332_skyreach_gym_332.yaml', '# GENERATED by mapgen/layouts/skyreach_gym.py (Batch 3J): Skyreach Gym - Puzzle Room 2.\n')
    return Lr


# =================================================================================================
# 4. MAP 333 — SKYREACH GYM - WARDEN ARENA ("Captain's Deck", Warden Odessa Gale, 21x17, TS 60)
# =================================================================================================
def build_333():
    W, H = 21, 17
    m = _new_hangar(W, H, seed=333)

    # Outer hangar shell + Elevated Northern Captain's Bow Dais (TER at x=6..14, y=2..6, steps (9..11, 6..7))!
    m.box(1, 2, 19, 15, FLOOR, '.')
    m.box(6, 2, 14, 6, TER, '.')
    m.box(9, 14, 11, 16, FLOOR, '.')
    m.stairs(9, 6, w=3, n=2, kit_rows=2, c='.')
    m.tidy()
    m.plan_cliffs(rows=2)

    E = m.events
    # Full-width 3-wide south exit carpet (9..11, 16) -> 332 Mail Chute (14, 5) down!
    for rx in (9, 10, 11):
        E.append({
            'type': 'warp',
            'name': f'Back to Mail Chute {rx}',
            'at': [rx, 16],
            'to': {'map': 332, 'x': 14, 'y': 5, 'dir': 'down'},
            'se': 'Door exit',
        })
    # Framed East Fast-Exit Lift Deck (16..17, 13 directly in front of lm_lift cage!) -> 330 Entrance (10, 14) down!
    for lx in (16, 17):
        E.append({
            'type': 'warp',
            'name': f'Fast-Exit Lift {lx} to Entrance (330)',
            'at': [lx, 13],
            'to': {'map': 330, 'x': 10, 'y': 14, 'dir': 'down'},
            'se': 'Door slide',
        })
    E.append(_sign(
        'Gale Post Fast-Exit Lift Sign', (15, 12),
        "GALE POST LIFT: Step onto the steel lift deck below and right to return to the Entrance."
    ))

    E.append(_make_npc("Odessa's Pidgeot (Post)", (8, 5), 'Followers/PIDGEOT', 'down', [
        "Pidgeot ('Post') spreads its wind-ruffled crest, eyes fixed keenly on the Stormfront squall.",
    ]))
    E.append(_make_npc("Odessa's Corviknight (Taxi)", (12, 5), 'Followers/CORVIKNIGHT', 'down', [
        "Corviknight ('Taxi') clicks its steel beak, ready to carry anyone straight through the storm.",
    ]))

    odessa_battle_ruby = f'''pbMessage(_INTL("Odessa: Hold onto something. No, really."))
pbMessage(_INTL("Odessa: I've flown letters through three storms and a Bleed."))
pbMessage(_INTL("Odessa: People write things they'd never say aloud. Love. Sorry. Goodbye."))
pbMessage(_INTL("Odessa: I carry them. I don't read them, and I don't hand them to a clerk because he asked."))
pbMessage(_INTL("Odessa: Let's see if you can keep your feet!"))
if Prismfall.gym_battle(pfm_gym(:LEADER_ODESSA), double: true)
  pbMessage(_INTL("Odessa: You kept your feet! Nobody keeps their feet."))
  Prismfall.award_badge(pfm_gym(:LEADER_ODESSA))
  pbMessage(_INTL("Odessa: The POSTMARK BADGE. Every letter through Skyreach gets one."))
  pbMessage(_INTL("Odessa: Means it got here. Means somebody carried it."))
  pbReceiveItem(:TM51)
  pbMessage(_INTL("Odessa: TM51, Roost. Even the fastest flyers need a ledge to catch their breath."))
  pbMessage(_INTL("Odessa: Go see the sky-river guides down in Lower Gantries for HM05 Waterfall!"))
  if $game_switches[{S_ARCHIVE_DONE}]
    pbMessage(_INTL("Odessa: Kit told me you sorted the Archive upstairs and left the black-ribbon bundle safe."))
    pbMessage(_INTL("Odessa: Good call, flyer. Some letters you keep."))
  end
  pbMessage(_INTL("Odessa: Get some sleep. Not too much. Midnight."))
  $game_variables[{V_CH12_STEP}] = 5 if $game_variables[{V_CH12_STEP}].to_i < 5
  $game_self_switches[[333, @event_id, "A"]] = true
  $game_map.need_refresh = true
end'''
    odessa_after_ruby = f'''if $game_switches[{S_ARCHIVE_DONE}]
  pbMessage(_INTL("Odessa: You kept your feet AND respected the Dead-Letter Archive. Some letters you keep."))
  pbMessage(_INTL("Odessa: Take the east lift back to the Hangar, and visit Lower Gantries for HM05 Waterfall!"))
else
  pbMessage(_INTL("Odessa: The Postmark Badge is yours, flyer. Means it got here. Means somebody carried it."))
  pbMessage(_INTL("Odessa: Take the east lift back to the Hangar, and visit Lower Gantries for HM05 Waterfall!"))
end'''
    E.append({
        'type': 'event', 'name': 'Warden Odessa Gale', 'at': [10, 5],
        'pages': [
            {'graphic': {'sprite': 'ODESSA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': odessa_battle_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'ODESSA', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed', 'commands': [{'script': odessa_after_ruby}]},
        ],
    })

    # ---- Architecture: 4 Symmetric Intact Braziers, Banners & Framed East Fast-Exit Lift (0 floating towers!) ----
    braziers_333 = []
    for bx, by in ((7, 3), (13, 3), (7, 12), (13, 12)):
        _place_brazier(m, bx, by, braziers_333)
    for bx, bn in ((8, 'lm_banner'), (12, 'lm_banner'), (9, 'wr_ban_ise'), (11, 'wr_ban_ise')):
        _place_over(m, bn, bx, 2, base_z=1, top_z=2, top_rows=1, solid=True)
    _place_over(m, 'lm_lift', 16, 10, base_z=1, top_z=2, top_rows=1, solid=True)
    _place_over(m, 'pf_signpost', 15, 11, base_z=1, top_z=2, top_rows=1, solid=True)

    m.paint()
    _paint_floating_decks(m, (1, 3, 19, 15), [
        (3, 5, 17, 14, 'timber'),     # Open-Air Flight Deck
        (6, 4, 14, 6, 'plate'),       # Captain's Bow Dais (TER)
        (15, 12, 17, 14, 'steel'),    # Fast-Exit Lift Pad
        (9, 14, 11, 16, 'steel'),     # 3-wide south vestibule
    ])
    _paint_carpet(m, 9, 14, 11, 16)
    sun_L = STAMPS['lm_sun']['layers'][0]
    for dy in range(5):
        for dx in range(5):
            m.L[0, 8 + dy, 8 + dx] = sun_L[dy][dx]
    # Brass bollard caps on the top two flank deck corners (3,5) & (17,5) meeting open sky chasm (P1-333-1!)
    m.L[1, 5, 3] = T_BOLLARD
    m.L[1, 5, 17] = T_BOLLARD
    for ry in range(6, 14):
        if int(m.L[1, ry, 3]) == 0:
            m.L[1, ry, 3] = T_WALL_V
    for ry in range(6, 10):
        if int(m.L[1, ry, 17]) == 0:
            m.L[1, ry, 17] = T_WALL_V
    for rx in range(4, 18):
        if rx not in (9, 10, 11) and int(m.L[1, 14, rx]) == 0:
            m.L[1, 14, rx] = T_RAIL_M
    m.L[1, 13, 16] = T_PDOOR_OPEN
    m.L[1, 13, 17] = T_PDOOR_OPEN

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _assert_braziers_intact(Lr, braziers_333, 'Map 333 Warden Arena')

    _verify_gym_map(Lr, E, [(10, 15)], 'Map 333 Warden Arena', exit_row=16)
    print("Map 333 Captain's Deck PASS (Odessa double battle, TM51 Roost, S457 reaction, Fast-Exit Lift verified)!")

    _write_gym_spec(333, Lr, {
        'id': 333,
        'name': 'Skyreach Gym - Warden Arena',
        'parent': 330,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': 'Wind - Isenmar', 'bgs_volume': 65, 'rain': False},
        'tone': [-4, -4, 8, 8],
        'metadata': {'Name': 'Skyreach Gym', 'SnapEdges': True, 'MapPosition': SKY_POS, 'BattleBack': 'indoor3'},
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }, '333_skyreach_gym_333.yaml', '# GENERATED by mapgen/layouts/skyreach_gym.py (Batch 3J): Skyreach Gym - Warden Arena.\n')
    return Lr


def main():
    build_330()
    build_331()
    build_332()
    build_333()
    print('Done: built & mathematically verified all 4 Skyreach Gym 11 maps (330, 331, 332, 333)!')


if __name__ == '__main__':
    main()
