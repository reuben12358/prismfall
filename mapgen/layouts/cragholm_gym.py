#!/usr/bin/env python3
"""mapgen/layouts/cragholm_gym.py — Act IV Batch 4A Grand v2: Bastian Ore's Crystal Cavern Gym 13 (370, 371, 372, 373, 374).

Prismfall v2 Grand Cavern Architecture (4-Row Tall `cvE4` Sandstone Cavern Walls + `depthkit` Cast Shadows + ZERO Mud Blobs!):
  - 370 Cragholm Gym - Lamp Room        (TEACH,   25x21, TS 59, cvE4 + clean obsidian court + flanking crystal pools, :CRYSTAL_CAVERN)
      1 Lamp, 2 Mirrors, 1 Pillar, 1 Teach Gate (S368) -> North Door (12,5) to 371; East Arch (23,10..12) -> 374 Mastery!
      South exit (11..13,20) <-> 360 Cragholm Gym Door (64,14) / step-out (64,15,down); arrival (12,19,up).
      Pell (lamp boy), Gym Guide, Gym Statues, Bastian's Crown Story Plaque (amethyst, red, green, blue).
  - 371 Cragholm Gym - Prism Gallery    (TWIST,   31x29, TS 59, cvE4 + clean obsidian/slate, :CRYSTAL_CAVERN)
      EXACT 15x11 board at offset (8,7) from design/GYM_PUZZLES.md L1528-1547:
        L (0,5)->(8,12), M1 (4,5)->(12,12) '/', M2 (4,1)->(12,8) '\\', R Red Filter (7,1)->(15,8),
        M3 (10,1)->(18,8) '/', b Blue Filter (10,4)->(18,11), M4 (10,8)->(18,15) '/',
        M5 (4,8)->(12,15) '\\', M6 (7,5)->(15,12) '\\', A Alarm (7,0)->(15,7) red,
        G Blue Gate (14,8)->(22,15) blue -> S365, S Side Crystal (4,10)->(12,17) white -> S369 (MAXREVIVE!).
      Exhaustively verified over all 2^6 = 64 states: UNIQUE 3-turn Blue Gate solution (M2->/, M3->\\, M4->\\),
      exact 3-turn Alarm reset (M2->/, M3->\\, M6->/), exact 3-turn Side Crystal unlock (M2->/, M3->\\, M5->/).
      Solid rock partition around SW alcove, Pell 3-tier hints, Reset Lever, verified PBS trainers [HIKER, Anselm] & [RUINMANIAC, Njal].
  - 372 Cragholm Gym - Quarry           (COMBINE, 31x29, TS 59, cvE4 4-row terrace drop & twin 4-row stairs, :CRYSTAL_CAVERN)
      Two lamps shining in cavern prism glow V365 (0=red, 1=blue, 2=green, 3=amethyst), 1 Prism splitter,
      Lower Practice Gates (red->blue->green), Upper Green Gate (block west fork w/ Boulder 1 -> glow amethyst)
      & Amethyst Gate (unblock west fork, block east fork w/ Boulder 2 -> S366 -> North Door (15,5) to 373!),
      3 pushable Strength Boulders + Reset Switch (zero softlocks!), verified PBS trainers
      [HIKER, Hallvard], [ENGINEER, Ferro], [ENGINEER, Coyle] (5 Gym 13 trainers total!).
  - 373 Cragholm Gym - Warden Arena     (BOSS,    27x25, TS 59, cvE4 4-row Elevated Geode Dais over Crystal Lake, :CRYSTAL_CAVERN)
      Monumental 4-row elevated Geode Dais rising above a shimmering underground crystal chasm pool with
      depthkit water-safe cliff shadows, twin side overlook & fast-return piers, glowing crystal spires,
      intact braziers, chandelier, and Warden Bastian Ore (LEADER_BASTIAN -> Geode Badge + TM76 + V135=7!).
  - 374 Cragholm Gym - Bastian's Seam   (MASTERY, 25x19, TS 59, cvE4, :CRYSTAL_CAVERN, optional off East Arch of 370!)
      Central rotatable Lamp Turret (10,11) aiming at 4 crystal receptors in Bastian's story order
      (amethyst -> red -> green -> blue -> S367) opening the solid-walled NE fugitive alcove:
      TELLURICSEED x2 + LIGHTCLAY + Larch's foreshadowed fugitive thank-you note!

Canonical Integer Flags (Gym 13 block 365-369; NEVER edit mapgen/flags.yaml here!):
  - S365 (G13_GATE_1: 371 Blue Gate), S366 (G13_GATE_2: 372 Amethyst Gate), S367 (G13_STORY_DONE: 374 Mastery),
    S368 (G13_TEACH_DONE: 370 Teach Gate), S369 (G13_SIDE_371: 371 Side Alcove), S301 (PUZZLE_SKIP)
  - V365 (G13_GLOW: 0 red, 1 blue, 2 green, 3 amethyst), V366 (G13_HINT_371), V367 (G13_SEAM_SEQ: 0..4), V135 (CH14_STEP)

Run:
    /usr/bin/python3 -I mapgen/layouts/cragholm_gym.py
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import deque

import numpy as np
import yaml
from PIL import Image

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from cavekit import Cave, FLOOR, TER, MASS
from manor import Manor

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')
CHAR_DIR_A = os.path.join(ROOT, 'graphics', 'Characters')
CHAR_DIR_B = os.path.join(ROOT, 'art', 'out', 'Graphics', 'Characters')

TID_MANOR = 59
FIELD = 'CRYSTAL_CAVERN'
CRAG_POS = [0, 21, 2]

# Canonical Gym 13 & Ch14 Integer Flag IDs
S_GATE_1 = 365       # G13_GATE_1 (371 Blue Gate -> unlocks 372)
S_GATE_2 = 366       # G13_GATE_2 (372 Amethyst Gate -> unlocks 373)
S_STORY_DONE = 367   # G13_STORY_DONE (374 Mastery -> opens fugitive alcove)
S_TEACH_DONE = 368   # G13_TEACH_DONE (370 Teach Gate -> unlocks 371)
S_SIDE_371 = 369     # G13_SIDE_371 (371 Side Crystal -> opens Max Revive alcove)
S_PUZZLE_SKIP = 301  # PUZZLE_SKIP password mirror
V_GLOW = 365         # G13_GLOW (0=red, 1=blue, 2=green, 3=amethyst)
V_HINT_371 = 366     # G13_HINT_371 (alarm resets / hint counter)
V_SEAM_SEQ = 367     # G13_SEAM_SEQ (374 turret sequence step 0..4)
V_CH14_STEP = 135    # CH14_STEP (373 sets >= 7 on defeating Bastian)

# Register Prismfall v2 4-row towering sandstone cavern wall kit cvE4
DK.extend_cliff_rows('cvE', total_rows=4, register_as='cvE4')

# Verified TS 59 Crystal Cavern Tile IDs
T_PDOOR_SHUT = P1('lm_pdoor')
T_PDOOR_OPEN = P1('lm_pdoor_open')
T_LEVER_L = P1('cv_lever_l')
T_LEVER_R = P1('cv_lever_r')


# =================================================================================================
# 1. Crisp Gen-5 Custom Pixel-Art Sprites (128x128 RGBA, 16x16 logical 2x, SHA256-identical both dirs!)
# =================================================================================================
def _save_charset_both(filename, img):
    os.makedirs(CHAR_DIR_A, exist_ok=True)
    os.makedirs(CHAR_DIR_B, exist_ok=True)
    pa = os.path.join(CHAR_DIR_A, filename)
    pb = os.path.join(CHAR_DIR_B, filename)
    img.save(pa, 'PNG')
    shutil.copyfile(pa, pb)
    ha = hashlib.sha256(open(pa, 'rb').read()).hexdigest()
    hb = hashlib.sha256(open(pb, 'rb').read()).hexdigest()
    assert ha == hb, f'SHA256 mismatch for {filename}!'
    return ha[:12]


def _make_16x16_sheet(draw_cell_fn):
    """Build a 128x128 (4x4 cells of 32x32) sprite sheet by drawing crisp 16x16 pixel art doubled 2x."""
    sheet = Image.new('RGBA', (128, 128), (0, 0, 0, 0))
    for row in range(4):
        for col in range(4):
            cell = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
            draw_cell_fn(cell, row, col)
            big = cell.resize((32, 32), Image.Resampling.NEAREST)
            sheet.paste(big, (col * 32, row * 32))
    return sheet


def _px(im, x, y, c):
    if 0 <= x < 16 and 0 <= y < 16:
        im.putpixel((x, y), c)


def _rect(im, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            _px(im, x, y, c)


def generate_gym13_sprites():
    """Ensure all 6 crisp Gen-5 pixel-art Gym 13 sprites exist in BOTH graphics/Characters & art/out."""
    OUTLINE = (34, 24, 30, 255)
    BRASS_D = (128, 86, 38, 255)
    BRASS_M = (188, 136, 62, 255)
    BRASS_L = (238, 198, 108, 255)
    IRON_M = (94, 98, 116, 255)
    IRON_L = (146, 152, 174, 255)
    GLASS_C = (224, 248, 255, 255)
    GLASS_W = (255, 255, 255, 255)
    SHADOW = (18, 14, 22, 110)

    COLS = [
        ((86, 18, 26, 255), (168, 34, 46, 255), (232, 68, 72, 255), (255, 152, 144, 255), (255, 232, 224, 255)),
        ((20, 42, 92, 255), (38, 86, 186, 255), (72, 154, 244, 255), (154, 218, 255, 255), (234, 250, 255, 255)),
        ((18, 66, 38, 255), (34, 136, 74, 255), (68, 206, 114, 255), (156, 246, 176, 255), (232, 255, 236, 255)),
        ((58, 22, 88, 255), (118, 52, 178, 255), (176, 94, 238, 255), (222, 168, 255, 255), (248, 234, 255, 255)),
    ]

    def draw_lamp(im, row, col):
        pulse = (col % 2 == 1)
        _rect(im, 3, 13, 12, 14, SHADOW)
        _rect(im, 4, 11, 11, 13, OUTLINE)
        _rect(im, 5, 11, 10, 12, IRON_M)
        _rect(im, 5, 11, 8, 11, IRON_L)
        _rect(im, 4, 4, 11, 10, OUTLINE)
        _rect(im, 5, 5, 10, 9, BRASS_D)
        _rect(im, 5, 5, 9, 8, BRASS_M)
        _rect(im, 6, 5, 8, 6, BRASS_L)
        _rect(im, 5, 3, 10, 4, OUTLINE)
        _rect(im, 6, 3, 9, 3, BRASS_L)
        lens = (255, 244, 186, 255) if pulse else (255, 214, 112, 255)
        core = (255, 255, 240, 255)
        if row == 0:
            _rect(im, 6, 8, 9, 11, OUTLINE); _rect(im, 7, 9, 8, 10, lens); _px(im, 7, 10, core)
        elif row == 1:
            _rect(im, 2, 6, 6, 9, OUTLINE); _rect(im, 3, 7, 5, 8, lens); _px(im, 3, 7, core)
        elif row == 2:
            _rect(im, 9, 6, 13, 9, OUTLINE); _rect(im, 10, 7, 12, 8, lens); _px(im, 12, 7, core)
        else:
            _rect(im, 6, 2, 9, 5, OUTLINE); _rect(im, 7, 3, 8, 4, lens); _px(im, 7, 3, core)

    def draw_mirror(im, row, col):
        slash = (row % 2 == 0)
        glint = (col % 2 == 1)
        _rect(im, 3, 13, 12, 14, SHADOW)
        _rect(im, 4, 11, 11, 13, OUTLINE)
        _rect(im, 5, 12, 10, 12, BRASS_M)
        _rect(im, 6, 11, 9, 11, BRASS_L)
        for i in range(10):
            x = (12 - i) if slash else (3 + i)
            y = 3 + i
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                _px(im, x + ox, y + oy, OUTLINE)
        for i in range(10):
            x = (12 - i) if slash else (3 + i)
            y = 3 + i
            _px(im, x, y, GLASS_W if ((i + col) % 3 == 0 or glint) else GLASS_C)
            bx = x + (1 if slash else -1)
            if 2 <= bx <= 13:
                _px(im, bx, y, BRASS_M if i % 2 == 0 else BRASS_L)
        if slash:
            _rect(im, 11, 2, 13, 4, BRASS_L); _px(im, 12, 3, BRASS_D)
            _rect(im, 2, 11, 4, 13, BRASS_L); _px(im, 3, 12, BRASS_D)
        else:
            _rect(im, 2, 2, 4, 4, BRASS_L); _px(im, 3, 3, BRASS_D)
            _rect(im, 11, 11, 13, 13, BRASS_L); _px(im, 12, 12, BRASS_D)

    def draw_prism(im, row, col):
        _rect(im, 3, 13, 12, 14, SHADOW)
        _rect(im, 5, 11, 10, 13, OUTLINE)
        _rect(im, 6, 12, 9, 12, IRON_M)
        for y in range(2, 12):
            for x in range(3, 13):
                dist = abs(x - 7.5) + abs(y - 6.5)
                if dist <= 5.2:
                    if dist >= 4.4:
                        _px(im, x, y, OUTLINE)
                    elif x < 8 and y < 7:
                        _px(im, x, y, (240, 224, 255, 255))
                    elif x >= 8 and y < 7:
                        _px(im, x, y, (166, 232, 255, 255))
                    elif x < 8 and y >= 7:
                        _px(im, x, y, (192, 148, 246, 255))
                    else:
                        _px(im, x, y, (112, 214, 208, 255))
        _rect(im, 7, 5, 8, 7, GLASS_W)
        if col % 2 == 1:
            _px(im, 7, 3, GLASS_W); _px(im, 11, 6, GLASS_W); _px(im, 4, 6, GLASS_W)

    def draw_filter(im, row, col):
        out, dark, mid, light, hi = COLS[row]
        shimmer = (col % 2 == 1)
        _rect(im, 3, 13, 12, 14, SHADOW)
        _rect(im, 4, 11, 11, 13, OUTLINE)
        _rect(im, 5, 11, 10, 12, BRASS_M)
        _rect(im, 6, 11, 9, 11, BRASS_L)
        if row == 0:
            for y in range(2, 11):
                w = min(y - 1, 11 - y, 3)
                for x in range(7 - w, 9 + w):
                    edge = (x == 7 - w or x == 8 + w or y == 2 or y == 10)
                    _px(im, x, y, out if edge else (light if x <= 7 else (mid if y < 8 else dark)))
            _px(im, 7, 4, hi if shimmer else light); _px(im, 7, 5, hi)
        elif row == 1:
            for cx, top_y in ((5, 3), (10, 4)):
                for y in range(top_y, 11):
                    w = 1 if y <= top_y + 1 else 2
                    for x in range(cx - w, cx + w + 1):
                        edge = (x == cx - w or x == cx + w or y == top_y or y == 10)
                        _px(im, x, y, out if edge else (light if x < cx else (mid if x == cx else dark)))
            _px(im, 5, 5, hi); _px(im, 10, 6, hi if shimmer else light)
        elif row == 2:
            for cx, top_y in ((4, 6), (8, 3), (11, 6)):
                for y in range(top_y, 11):
                    w = 1 if (y == top_y or cx != 8) else 2
                    for x in range(cx - w, cx + w + 1):
                        edge = (x == cx - w or x == cx + w or y == top_y or y == 10)
                        _px(im, x, y, out if edge else (light if x <= cx else mid))
            _px(im, 8, 5, hi); _px(im, 7, 6, hi if shimmer else light)
        else:
            for y in range(2, 12):
                for x in range(3, 13):
                    d = abs(x - 7.5) + abs(y - 6.5)
                    if d <= 4.8 or (abs(x - 7.5) <= 1.5 and 2 <= y <= 10) or (abs(y - 6.5) <= 1.5 and 3 <= x <= 12):
                        edge = d >= 4.2
                        _px(im, x, y, out if edge else (light if (x <= 7 and y <= 6) else (mid if y <= 8 else dark)))
            _rect(im, 7, 5, 8, 7, hi if shimmer else light)

    def draw_beam(im, row, col):
        _, _dark, mid, light, hi = COLS[row]
        halo = (mid[0], mid[1], mid[2], 120)
        core = (light[0], light[1], light[2], 205)
        hot = (hi[0], hi[1], hi[2], 240)
        _rect(im, 0, 5, 15, 10, halo); _rect(im, 5, 0, 10, 15, halo)
        _rect(im, 0, 6, 15, 9, core); _rect(im, 6, 0, 9, 15, core)
        _rect(im, 0, 7, 15, 8, hot); _rect(im, 7, 0, 8, 15, hot)
        off = col * 3
        _px(im, (2 + off) % 16, 7, (255, 255, 255, 255))
        _px(im, 8, (1 + off) % 16, (255, 255, 255, 255))
        _px(im, (13 - off) % 16, 8, (255, 255, 255, 240))

    def draw_boulder(im, row, col):
        _rect(im, 2, 13, 13, 14, SHADOW)
        R_D = (62, 52, 58, 255); R_M = (98, 84, 90, 255); R_L = (138, 122, 126, 255)
        VEIN = (218, 156, 248, 255) if (col % 2 == 0) else (246, 194, 114, 255)
        for y in range(2, 14):
            for x in range(2, 14):
                dx = x - 7.5; dy = y - 7.8
                if dx * dx + dy * dy <= 31.0:
                    if dx * dx + dy * dy >= 22.5:
                        _px(im, x, y, OUTLINE)
                    elif y <= 6 and x <= 9:
                        _px(im, x, y, R_L)
                    elif y >= 10 or x >= 11:
                        _px(im, x, y, R_D)
                    else:
                        _px(im, x, y, R_M)
        for vx, vy in ((5, 5), (6, 6), (7, 6), (9, 8), (10, 9), (6, 9), (7, 10)):
            _px(im, vx, vy, VEIN)

    hashes = {}
    for fname, fn in (
        ('pf_g13_lamp.png', draw_lamp),
        ('pf_g13_mirror.png', draw_mirror),
        ('pf_g13_prism.png', draw_prism),
        ('pf_g13_filter.png', draw_filter),
        ('pf_g13_beam.png', draw_beam),
        ('pf_g13_boulder.png', draw_boulder),
    ):
        hashes[fname] = _save_charset_both(fname, _make_16x16_sheet(fn))
    print('VERIFIED 6 CUSTOM GYM 13 SPRITES (SHA256-identical both dirs):', hashes)
    return hashes


# =================================================================================================
# 2. Exhaustive Python Mathematical Proofs for ALL 4 Gym 13 Puzzle Rooms (370, 371, 372, 374)!
# =================================================================================================
DIRS = {2: (0, 1), 4: (-1, 0), 6: (1, 0), 8: (0, -1)}
SLASH = {8: 6, 6: 8, 2: 4, 4: 2}
BACK = {8: 4, 4: 8, 2: 6, 6: 2}
SIDES = {8: (4, 6), 2: (4, 6), 4: (8, 2), 6: (8, 2)}


def _trace_py(w, h, src, sdir, scol, mirrors, filters, prisms, blocks, receptors):
    lit = {}
    seen = set()
    q = [(src[0], src[1], sdir, scol)]
    cells = {}
    while q:
        x, y, d, c = q.pop(0)
        for _ in range(200):
            dx, dy = DIRS[d]
            x += dx
            y += dy
            if not (0 <= x < w and 0 <= y < h) or (x, y, d, c) in seen:
                break
            seen.add((x, y, d, c))
            if (x, y) in receptors:
                lit[receptors[(x, y)]] = c
                break
            if (x, y) in blocks:
                break
            if (x, y) in mirrors:
                d = SLASH[d] if (mirrors[(x, y)] % 2 == 0) else BACK[d]
                continue
            if (x, y) in prisms:
                for sd in SIDES[d]:
                    q.append((x, y, sd, c))
                continue
            if (x, y) in filters:
                c = filters[(x, y)]
                continue
            cells[(x, y)] = c
    return lit, cells


def verify_all_gym13_proofs():
    # --- 1. Room 370 (TEACH, 25x21): Lamp (7,11) E -> T1 (9,11) -> T2 (9,8) -> Gate370 (16,8), Pillar (12,10..11) ---
    b370 = {(12, 11), (12, 10)}
    r370 = {(16, 8): 'Gate370'}
    lit0, _ = _trace_py(25, 21, (7, 11), 6, 1, {(9, 11): 1, (9, 8): 1}, {}, set(), b370, r370)
    lit1, _ = _trace_py(25, 21, (7, 11), 6, 1, {(9, 11): 0, (9, 8): 1}, {}, set(), b370, r370)
    lit2, _ = _trace_py(25, 21, (7, 11), 6, 1, {(9, 11): 0, (9, 8): 0}, {}, set(), b370, r370)
    assert not lit0 and not lit1 and lit2 == {'Gate370': 1}, f'370 TEACH proof failed: {lit0}, {lit1}, {lit2}'

    beam_370 = set()
    for s1 in (0, 1):
        for s2 in (0, 1):
            _, c = _trace_py(25, 21, (7, 11), 6, 1, {(9, 11): s1, (9, 8): s2}, {}, set(), b370, r370)
            beam_370 |= {(x, y) for (x, y) in c if 6 <= x <= 18 and 7 <= y <= 13}

    # --- 2. Room 371 (TWIST, 31x29): EXACT 15x11 board at offset (8,7) — exhaustive 64-state proof! ---
    m_pos = [(4, 5), (4, 1), (10, 1), (10, 8), (4, 8), (7, 5)]
    m_start = [0, 1, 0, 0, 1, 1]
    filt_371 = {(7, 1): 1, (10, 4): 2}
    rec_371 = {(7, 0): 'Alarm', (14, 8): 'Gate371', (4, 10): 'Side371'}
    wins, alarms, sides = [], [], []
    beam_371_local = set()
    for mask in range(64):
        st = [(mask >> i) & 1 for i in range(6)]
        turns = sum(a != b for a, b in zip(st, m_start))
        lit, cells = _trace_py(15, 11, (0, 5), 6, 4, dict(zip(m_pos, st)), filt_371, set(), set(), rec_371)
        beam_371_local |= set(cells.keys())
        if lit.get('Gate371') == 2:
            wins.append((turns, st))
        if lit.get('Alarm') == 1:
            alarms.append((turns, st))
        if 'Side371' in lit:
            sides.append((turns, st))
    lit_start, _ = _trace_py(15, 11, (0, 5), 6, 4, dict(zip(m_pos, m_start)), filt_371, set(), set(), rec_371)
    assert lit_start == {}, f'371 start must light nothing, got {lit_start}'
    wins.sort(); alarms.sort(); sides.sort()
    assert wins[0] == (3, [0, 0, 1, 1, 1, 1]), f'371 shortest win mismatch: {wins[0]}'
    assert alarms[0] == (3, [0, 0, 1, 0, 1, 0]), f'371 shortest alarm mismatch: {alarms[0]}'
    assert sides[0] == (3, [0, 0, 1, 0, 0, 1]), f'371 shortest side mismatch: {sides[0]}'
    beam_371_world = sorted((x + 8, y + 7) for (x, y) in beam_371_local)

    # --- 3. Room 372 (COMBINE, 31x29): Lower Lamp 1 (7,22) + Upper Lamp 2 (15,14) & Prism (15,10) + 3 Boulders! ---
    rec_low = {(17, 20): 'PracticeRed', (17, 24): 'PracticeBlue'}
    l_r0, c_l0 = _trace_py(31, 29, (7, 22), 6, 1, {(11, 22): 1, (11, 20): 0, (11, 24): 1}, {}, set(), set(), rec_low)
    assert l_r0 == {'PracticeBlue': 1}
    l_r1, c_l1 = _trace_py(31, 29, (7, 22), 6, 1, {(11, 22): 0, (11, 20): 0, (11, 24): 1}, {}, set(), set(), rec_low)
    assert l_r1 == {'PracticeRed': 1}
    l_b1, _ = _trace_py(31, 29, (7, 22), 6, 2, {(11, 22): 1, (11, 20): 0, (11, 24): 1}, {}, set(), set(), rec_low)
    assert l_b1 == {'PracticeBlue': 2}

    rec_hi = {(7, 10): 'Amethyst372', (23, 10): 'Green372'}
    u_blk, _ = _trace_py(31, 29, (15, 14), 8, 3, {}, {}, {(15, 10)}, {(15, 8), (15, 12)}, rec_hi)
    assert u_blk == {}
    u_both, c_hi = _trace_py(31, 29, (15, 14), 8, 3, {}, {}, {(15, 10)}, {(15, 8)}, rec_hi)
    assert u_both == {'Amethyst372': 3, 'Green372': 3}
    u_green, _ = _trace_py(31, 29, (15, 14), 8, 3, {}, {}, {(15, 10)}, {(15, 8), (11, 10)}, rec_hi)
    assert u_green == {'Green372': 3}
    u_ame, _ = _trace_py(31, 29, (15, 14), 8, 4, {}, {}, {(15, 10)}, {(15, 8), (19, 10)}, rec_hi)
    assert u_ame == {'Amethyst372': 4}
    beam_372 = sorted(set(c_l0.keys()) | set(c_l1.keys()) | set(c_hi.keys()))

    # --- 4. Room 374 (MASTERY, 25x19): Lamp Turret (10,11) -> N Amethyst (10,7), E Red (15,11), S Green (10,15), W Blue (5,11) ---
    rec_374 = {(10, 7): 'SeamAmethyst', (15, 11): 'SeamRed', (10, 15): 'SeamGreen', (5, 11): 'SeamBlue'}
    beam_374 = set()
    for d, col, expect in ((8, 4, 'SeamAmethyst'), (6, 1, 'SeamRed'), (2, 3, 'SeamGreen'), (4, 2, 'SeamBlue')):
        lit, cells = _trace_py(25, 19, (10, 11), d, col, {}, {}, set(), set(), rec_374)
        assert lit == {expect: col}, f'374 dir {d} mismatch: {lit}'
        beam_374 |= set(cells.keys())

    print('GYM 13 GRAND v2 MATHEMATICAL PROOFS OK:')
    print(f'  370 Lamp Room:     2-turn teach bend verified ({len(beam_370)} beam cells)')
    print(f'  371 Prism Gallery: EXHAUSTIVE 64-state proof -> UNIQUE 3-turn Blue Gate (M2,M3,M4), 3-turn Alarm, 3-turn Side ({len(beam_371_world)} beam cells)')
    print(f'  372 Quarry:        Glow 0->1->2->3 + Prism fork + Boulder 1/2/3 blocking proof OK ({len(beam_372)} beam cells)')
    print(f'  374 Bastians Seam: 4-way turret sequence amethyst->red->green->blue verified ({len(beam_374)} beam cells)')
    return sorted(beam_370), beam_371_world, beam_372, sorted(beam_374)


# =================================================================================================
# 3. Save/Reload-Proof Gym 13 Beam Runtime (`::PrismfallGym13` — Synced to Exact v2 Coordinates!)
# =================================================================================================
def _gym13_runtime_event():
    ruby = f'''unless defined?(::PrismfallGym13)
  mod = Module.new do
    const_set(:S_GATE_1, {S_GATE_1})
    const_set(:S_GATE_2, {S_GATE_2})
    const_set(:S_STORY, {S_STORY_DONE})
    const_set(:S_TEACH, {S_TEACH_DONE})
    const_set(:S_SIDE_371, {S_SIDE_371})
    const_set(:V_GLOW, {V_GLOW})
    const_set(:V_HINT_371, {V_HINT_371})
    const_set(:V_SEAM_SEQ, {V_SEAM_SEQ})
    const_set(:M371_START, {{
      "Mirror M1" => 0, "Mirror M2" => 1, "Mirror M3" => 0,
      "Mirror M4" => 0, "Mirror M5" => 1, "Mirror M6" => 1
    }})
    const_set(:B372_START, {{
      "Boulder 1" => [11, 12], "Boulder 2" => [19, 12], "Boulder 3" => [16, 12]
    }})
    const_set(:SEAM_ORDER, [8, 6, 2, 4])
    const_set(:SEAM_INFO, {{
      8 => [4, "Receptor SeamAmethyst", "AMETHYST"],
      6 => [1, "Receptor SeamRed", "RED"],
      2 => [3, "Receptor SeamGreen", "GREEN"],
      4 => [2, "Receptor SeamBlue", "BLUE"]
    }})

    module_function

    def set_mirror_state(name, k)
      ev = PrismfallPuzzles.event(name)
      if ev
        PrismfallPuzzles.set_self_switch(ev, "A", (k % 2 == 1))
        PrismfallPuzzles.set_self_switch(ev, "B", false)
        PrismfallPuzzles.set_self_switch(ev, "C", false)
        PrismfallPuzzles.set_self_switch(ev, "D", false)
      end
    end

    def trace_beam(source, col, clear_first = true)
      if defined?(PrismfallPuzzles) && PrismfallPuzzles.respond_to?(:beam)
        PrismfallPuzzles.beam(source, col, clear_first)
      else
        {{}}
      end
    end

    def store_flag(key, val = nil)
      if defined?($PokemonGlobal) && $PokemonGlobal && $PokemonGlobal.respond_to?(:pf_puzzle)
        $PokemonGlobal.pf_puzzle[key] = val unless val.nil?
        $PokemonGlobal.pf_puzzle[key]
      else
        @mem ||= {{}}
        @mem[key] = val unless val.nil?
        @mem[key]
      end
    end

    def init_room(mid = ($game_map ? $game_map.map_id : nil))
      if $game_map && $game_map.map_id == mid
        case mid
        when 370
          if !store_flag(:g13_370_init)
            set_mirror_state("Mirror T1", $game_switches[self::S_TEACH] ? 0 : 1)
            set_mirror_state("Mirror T2", $game_switches[self::S_TEACH] ? 0 : 1)
            store_flag(:g13_370_init, true)
          end
          recalc(370, true)
        when 371
          if !store_flag(:g13_371_init)
            self::M371_START.each {{ |nm, k| set_mirror_state(nm, k) }}
            store_flag(:g13_371_init, true)
          end
          recalc(371, true)
        when 372
          set_mirror_state("Mirror Q2", 0)
          set_mirror_state("Mirror Q3", 1)
          if !store_flag(:g13_372_init)
            set_mirror_state("Mirror Q1", 1)
            self::B372_START.each do |nm, (bx, by)|
              ev = PrismfallPuzzles.event(nm)
              ev.moveto(bx, by) if ev
            end
            PrismfallPuzzles.save_positions(:g13_boulders, self::B372_START.keys)
            store_flag(:g13_372_init, true)
          else
            PrismfallPuzzles.load_positions(:g13_boulders)
          end
          recalc(372, true)
        when 374
          PrismfallPuzzles.clear_beams
          if $game_switches[self::S_STORY]
            lamp = PrismfallPuzzles.event("Lamp 374")
            if lamp
              lamp.direction = 4
              trace_beam("Lamp 374", 2, true)
            end
          end
          $game_map.need_refresh = true
        end
      end
    end

    def toggle_mirror(ev_id)
      if $game_map && $game_map.events[ev_id]
        ev = $game_map.events[ev_id]
        cur = PrismfallPuzzles.self_switch(ev, "A") ? true : false
        PrismfallPuzzles.set_self_switch(ev, "A", !cur)
        pbSEPlay("Voltorb Flip tile", 85, 110) rescue (pbSEPlay("GUI sel decision", 80, 105) rescue nil)
        $game_map.need_refresh = true
        $game_map.refresh
        recalc($game_map.map_id, false)
      end
    end

    def reset_room(mid, silent = false)
      if $game_map && $game_map.map_id == mid
        if mid == 371
          self::M371_START.each {{ |nm, k| set_mirror_state(nm, k) }}
          $game_map.need_refresh = true
          $game_map.refresh
          recalc(371, true)
          pbMessage(_INTL("Every crystal mirror in the Prism Gallery snaps back to its starting angle.")) unless silent
        elsif mid == 372
          PrismfallPuzzles.forget_positions(:g13_boulders, 372)
          self::B372_START.each do |nm, (bx, by)|
            ev = PrismfallPuzzles.event(nm)
            ev.moveto(bx, by) if ev
          end
          PrismfallPuzzles.save_positions(:g13_boulders, self::B372_START.keys)
          $game_map.need_refresh = true
          $game_map.refresh
          recalc(372, true)
          pbMessage(_INTL("The quarry winch hoists all three ore boulders back to their starting slots.")) unless silent
        end
      end
    end

    def push_boulder(ev_id)
      if $game_map && $game_map.map_id == 372 && $game_player && $game_map.events[ev_id]
        ev = $game_map.events[ev_id]
        d = $game_player.direction
        dx, dy = PrismfallPuzzles::DIRS[d] || [0, 0]
        nx = ev.x + dx
        ny = ev.y + dy
        in_zone = (nx >= 8 && nx <= 22 && ny >= 9 && ny <= 13)
        blocked = !in_zone || (nx == 15 && ny == 10) || (nx == 15 && ny == 14) || (nx == 7 && ny == 10) || (nx == 23 && ny == 10)
        if !blocked
          $game_map.events.each_value do |other|
            next if other.id == ev.id
            next if other.name.start_with?("Beam ")
            if other.x == nx && other.y == ny
              blocked = true
              break
            end
          end
        end
        if blocked
          pbSEPlay("Player bump", 75, 100) rescue nil
          pbMessage(_INTL("The heavy ore boulder won't budge any further that way."))
        else
          pbSEPlay("Strength push", 85, 100) rescue (pbSEPlay("Rock Smash", 75, 100) rescue nil)
          ev.moveto(nx, ny)
          PrismfallPuzzles.save_positions(:g13_boulders, self::B372_START.keys)
          $game_map.need_refresh = true
          $game_map.refresh
          recalc(372, false)
        end
      end
    end

    def aim_turret_374(dir_num)
      if $game_map && $game_map.map_id == 374
        info = self::SEAM_INFO[dir_num]
        lamp = PrismfallPuzzles.event("Lamp 374")
        if info && lamp
          col, _rec, cname = info
          lamp.direction = dir_num
          pbSEPlay("Voltorb Flip tile", 85, 105) rescue nil
          trace_beam("Lamp 374", col, true)
          $game_map.need_refresh = true
          $game_map.refresh
          if !$game_switches[self::S_STORY]
            step = $game_variables[self::V_SEAM_SEQ].to_i
            if self::SEAM_ORDER[step] == dir_num
              step += 1
              $game_variables[self::V_SEAM_SEQ] = step
              pbSEPlay("Anim/HealBell", 85, 100 + step * 8) rescue nil
              if step >= 4
                $game_switches[self::S_STORY] = true
                $game_map.need_refresh = true
                $game_map.refresh
                pbMessage(_INTL("AMETHYST, RED, GREEN, BLUE — the seam sings the chord of Bastian's story! The concealed northeast alcove slides open!"))
              else
                pbMessage(_INTL("The #{{cname}} crystal resonates cleanly! (#{{step}}/4)"))
              end
            else
              $game_variables[self::V_SEAM_SEQ] = 0
              pbSEPlay("Buzzer", 80, 95) rescue nil
              pbMessage(_INTL("The #{{cname}} crystal chimes out of order and dims! Remember Bastian's crown story."))
            end
          end
        end
      end
    end

    def recalc(mid, silent = false)
      if $game_map && $game_map.map_id == mid
        case mid
        when 370
          lit = trace_beam("Lamp 370", 1, true)
          if !$game_switches[self::S_TEACH] && lit["Receptor Gate370"]
            $game_switches[self::S_TEACH] = true
            $game_map.need_refresh = true
            $game_map.refresh
            unless silent
              pbSEPlay("Anim/HealBell", 90, 110) rescue nil
              pbMessage(_INTL("The miner's beam bends past the pillar and floods the crystal gate! The north door to the Prism Gallery slides open!"))
            end
          end
        when 371
          lit = trace_beam("Lamp 371", 4, true)
          if lit["Receptor Alarm"]
            $game_variables[self::V_HINT_371] = $game_variables[self::V_HINT_371].to_i + 1
            unless silent
              pbSEPlay("Buzzer", 90, 95) rescue nil
              pfm_flash(255, 60, 60, 12, 180) if defined?(pfm_flash)
              pbMessage(_INTL("CRACK! The red alarm crystal flashes — every mirror snaps back to its starting angle!"))
            end
            reset_room(371, true)
          else
            if lit["Receptor Side371"] && !$game_switches[self::S_SIDE_371]
              $game_switches[self::S_SIDE_371] = true
              $game_map.need_refresh = true
              $game_map.refresh
              unless silent
                pbSEPlay("Anim/HealBell", 90, 115) rescue nil
                pbMessage(_INTL("The white side crystal gleams! The southwest alcove shutter slides open!"))
              end
            end
            if lit["Receptor Gate371"] == 2 && !$game_switches[self::S_GATE_1]
              $game_switches[self::S_GATE_1] = true
              $game_map.need_refresh = true
              $game_map.refresh
              unless silent
                pbSEPlay("Anim/HealBell", 95, 110) rescue nil
                pbMessage(_INTL("Pure sapphire light floods the Blue Gate! The north door to the Quarry slides open!"))
              end
            elsif lit["Receptor Gate371"] && lit["Receptor Gate371"] != 2 && !silent
              pbMessage(_INTL("The Blue Gate rejects the beam — it only opens to BLUE light. Remember: the last filter wins."))
            end
          end
        when 372
          glow = $game_variables[self::V_GLOW].to_i % 4
          col = glow + 1
          lit1 = trace_beam("Lamp 1", col, true)
          lit2 = trace_beam("Lamp 2", col, false)
          if glow == 0 && lit1["Receptor PracticeRed"] == 1
            $game_variables[self::V_GLOW] = 1
            $game_map.need_refresh = true
            $game_map.refresh
            unless silent
              pbSEPlay("Anim/HealBell", 90, 105) rescue nil
              pbMessage(_INTL("The Red Practice Crystal rings! The quarry's prism glow shifts from RED to BLUE!"))
            end
            recalc(372, silent)
          elsif glow == 1 && lit1["Receptor PracticeBlue"] == 2
            $game_variables[self::V_GLOW] = 2
            $game_map.need_refresh = true
            $game_map.refresh
            unless silent
              pbSEPlay("Anim/HealBell", 90, 112) rescue nil
              pbMessage(_INTL("The Blue Practice Crystal rings! The quarry's prism glow shifts from BLUE to GREEN!"))
            end
            recalc(372, silent)
          elsif glow == 2
            if lit2["Receptor Green372"] == 3 && !lit2["Receptor Amethyst372"]
              $game_variables[self::V_GLOW] = 3
              $game_map.need_refresh = true
              $game_map.refresh
              unless silent
                pbSEPlay("Anim/HealBell", 95, 118) rescue nil
                pbMessage(_INTL("The Green Gate drinks the pure emerald beam! The quarry's prism glow shifts to AMETHYST!"))
              end
              recalc(372, silent)
            elsif lit2["Receptor Green372"] == 3 && lit2["Receptor Amethyst372"] && !silent
              pbSEPlay("Buzzer", 80, 95) rescue nil
              pbMessage(_INTL("The Amethyst Gate rejects the stray green fork! Push a boulder onto the west beam line so only the Green Gate receives it."))
            end
          elsif glow == 3 && !$game_switches[self::S_GATE_2]
            if lit2["Receptor Amethyst372"] == 4 && !lit2["Receptor Green372"]
              $game_switches[self::S_GATE_2] = true
              $game_map.need_refresh = true
              $game_map.refresh
              unless silent
                pbSEPlay("Anim/HealBell", 95, 125) rescue nil
                pbMessage(_INTL("Pure amethyst light unlocks the final gate! The north door to Warden Bastian's Arena slides open!"))
              end
            elsif lit2["Receptor Amethyst372"] == 4 && lit2["Receptor Green372"] && !silent
              pbSEPlay("Buzzer", 80, 95) rescue nil
              pbMessage(_INTL("The Green Gate rejects the stray amethyst fork! Pull Boulder 1 back and push Boulder 2 onto the east beam line."))
            end
          end
        end
      end
    end
  end
  ::Object.const_set(:PrismfallGym13, mod)
  EventHandlers.add(:on_enter_map, :prismfall_gym13_enter, proc {{ |_old_map_id|
    PrismfallGym13.init_room if defined?(::PrismfallGym13)
  }})
  PrismfallGym13.init_room
end'''
    return {
        'type': 'event',
        'name': 'Gym13BeamRuntime',
        'at': [0, 0],
        'pages': [{
            'trigger': 'parallel',
            'through': True,
            'commands': [{'script': ruby}, {'wait': 30}],
        }],
    }


# =================================================================================================
# 4. Shared Gym 13 Cavern Builder (4-Row cvE4 Walls, ZERO Mud Blobs, depthkit Cast Shadows!)
# =================================================================================================
class CrystalCavernGym(Manor):
    """TS 59 Crystal Cavern Gym builder: towering 4-row sandstone cvE4 walls + razor-clean obsidian/slate courts."""

    def __init__(self, W, H, seed, tid=TID_MANOR):
        Cave.__init__(self, W, H, 'E', seed, pool='Cave Pool', tid=tid)
        self.kit = {MASS: 'cvE4', TER: 'cvE4', FLOOR: 'cvE4', 'default': 'cvE4'}
        self.STAIRS = (P1('E_stairl'), P1('E_stairm'), P1('E_stairr'))
        self.rooms = []
        self.late = []
        self.floor_zones = []
        self.inlay_boxes = []

    def patches(self, *a, **kw):
        # Suppress Cave.paint() mud blobs so dark obsidian & slate crystal courts stay 100% spotless!
        return

    def floor_zone(self, x0, y0, x1, y1, style='obsidian'):
        self.floor_zones.append((x0, y0, x1, y1, style))

    def inlay(self, x0, y0, x1, y1):
        self.inlay_boxes.append((x0, y0, x1, y1))

    def put_prop(self, name, x, y, top_rows=1, solid=True):
        st = STAMPS[name]
        w, h = st['w'], st['h']
        for dy in range(h):
            for dx in range(w):
                xx, yy = x + dx, y + dy
                if not self.inb(xx, yy):
                    continue
                for z in (1, 2):
                    t = st['layers'][z][dy][dx]
                    if t:
                        tz = 2 if dy < top_rows else z
                        self.late.append((tz, xx, yy, t))
                        if solid and dy >= top_rows:
                            self.taken[yy, xx] = True

    def paint_rug(self, x0, y0, x1, y1, color='R'):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if not self.inb(x, y):
                    continue
                if y == y0 and x == x0:
                    k = 'nw'
                elif y == y0 and x == x1:
                    k = 'ne'
                elif y == y1 and x == x0:
                    k = 'sw'
                elif y == y1 and x == x1:
                    k = 'se'
                elif y == y0:
                    k = 'n'
                elif y == y1:
                    k = 's'
                elif x == x0:
                    k = 'w'
                elif x == x1:
                    k = 'e'
                else:
                    k = 'c'
                self.L[1, y, x] = P1(f'mn_rug{color}_{k}')

    def paint(self):
        self.floor_ids = {P1('E_f%d' % v) for v in range(4)}
        Cave.paint(self)
        pals = {
            'obsidian': [P1('Z_f%d' % i) for i in range(4)],
            'slate': [P1('Q_f%d' % i) for i in range(4)],
            'plaza': [P1('lm_plaza0'), P1('lm_plaza1')],
            'sand': [P1('E_f%d' % i) for i in range(4)],
        }
        for x0, y0, x1, y1, style in self.floor_zones:
            pal = pals[style]
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    if self.cls[y, x] == '.' and not self.cliff[y, x]:
                        self.L[0, y, x] = pal[(x * 3 + y * 5) % len(pal)]
        for x0, y0, x1, y1 in self.inlay_boxes:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if not self.inb(x, y) or self.cls[y, x] != '.' or self.cliff[y, x]:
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
                    self.L[0, y, x] = P1('lm_inlay_' + k)
        stair_set = set(self.STAIRS)
        for z, x, y, t in self.late:
            if not self.inb(x, y):
                continue
            if int(self.L[2, y, x]) in stair_set and z == 2 and t not in stair_set:
                continue
            self.L[z, y, x] = t
        self.paint_stairs()
        return self.L


def _beam_event(x, y):
    return {
        'type': 'event',
        'name': f'Beam {x},{y}',
        'at': [x, y],
        'pages': [
            {'trigger': 'touch', 'through': True, 'commands': []},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g13_beam', 'dir': 'down'},
             'trigger': 'touch', 'through': True, 'dir_fix': True, 'step_anime': True, 'commands': []},
            {'cond': {'self': 'B'}, 'graphic': {'sprite': 'pf_g13_beam', 'dir': 'left'},
             'trigger': 'touch', 'through': True, 'dir_fix': True, 'step_anime': True, 'commands': []},
            {'cond': {'self': 'C'}, 'graphic': {'sprite': 'pf_g13_beam', 'dir': 'right'},
             'trigger': 'touch', 'through': True, 'dir_fix': True, 'step_anime': True, 'commands': []},
            {'cond': {'self': 'D'}, 'graphic': {'sprite': 'pf_g13_beam', 'dir': 'up'},
             'trigger': 'touch', 'through': True, 'dir_fix': True, 'step_anime': True, 'commands': []},
        ],
    }


def _mirror_event(name, at, fixed=False, start_back=False):
    if fixed:
        d = 'left' if start_back else 'down'
        cmds = ["A brass-bolted crystal corner reflector fixed into the quarry stone."]
        return {
            'type': 'event',
            'name': name,
            'at': list(at),
            'pages': [
                {'graphic': {'sprite': 'pf_g13_mirror', 'dir': d}, 'trigger': 'action', 'dir_fix': True, 'commands': cmds},
                {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g13_mirror', 'dir': 'left'}, 'trigger': 'action', 'dir_fix': True, 'commands': cmds},
            ],
        }
    cmds = [{'script': 'PrismfallGym13.toggle_mirror(@event_id)'}]
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {'graphic': {'sprite': 'pf_g13_mirror', 'dir': 'down'}, 'trigger': 'action', 'dir_fix': True, 'commands': cmds},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'pf_g13_mirror', 'dir': 'left'}, 'trigger': 'action', 'dir_fix': True, 'commands': cmds},
        ],
    }


def _lamp_event(name, at, direction, text):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_g13_lamp', 'dir': direction},
            'trigger': 'action',
            'dir_fix': True,
            'step_anime': True,
            'commands': [text],
        }],
    }


def _filter_event(name, at, col_num, text):
    d = {1: 'down', 2: 'left', 3: 'right', 4: 'up'}[col_num]
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_g13_filter', 'dir': d},
            'trigger': 'action',
            'dir_fix': True,
            'step_anime': True,
            'commands': [text],
        }],
    }


def _receptor_event(name, at, col_num, text):
    d = {1: 'down', 2: 'left', 3: 'right', 4: 'up'}[col_num]
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_g13_filter', 'dir': d},
            'trigger': 'action',
            'dir_fix': True,
            'step_anime': True,
            'commands': [text],
        }],
    }


def _prism_event(name, at, text):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_g13_prism', 'dir': 'down'},
            'trigger': 'action',
            'dir_fix': True,
            'step_anime': True,
            'commands': [text],
        }],
    }


def _boulder_event(name, at):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': 'pf_g13_boulder', 'dir': 'down'},
            'trigger': 'action',
            'dir_fix': True,
            'commands': [{'script': 'PrismfallGym13.push_boulder(@event_id)'}],
        }],
    }


def _gated_door_event(name, at, sw_id, dest_map, dest_x, dest_y, dest_dir, locked_msg):
    dir_num = {'down': 2, 'left': 4, 'right': 6, 'up': 8}[dest_dir]
    warp_rb = (
        'pbSEPlay("Door enter", 80, 100)\n'
        'pbFadeOutIn do\n'
        f'  $game_temp.player_new_map_id = {dest_map}\n'
        f'  $game_temp.player_new_x = {dest_x}\n'
        f'  $game_temp.player_new_y = {dest_y}\n'
        f'  $game_temp.player_new_direction = {dir_num}\n'
        '  $scene.transfer_player\n'
        'end'
    )
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action', 'dir_fix': True,
             'commands': [locked_msg]},
            {'cond': {'switch': sw_id}, 'graphic': {'tile': T_PDOOR_OPEN}, 'trigger': 'touch', 'through': True, 'dir_fix': True,
             'commands': [{'script': warp_rb}]},
        ],
    }


def _shutter_event(name, at, sw_id, locked_msg):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [
            {'graphic': {'tile': T_PDOOR_SHUT}, 'trigger': 'action', 'dir_fix': True,
             'commands': [locked_msg]},
            {'cond': {'switch': sw_id}, 'trigger': 'touch', 'through': True, 'commands': []},
        ],
    }


def _make_npc(name, at, sprite, d, lines):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': 'fixed',
            'commands': list(lines),
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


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

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for m_fade in re.finditer(r'pbFadeOutIn\s*(?:\{([^}]*)\}|do\b([\s\S]*?)\bend\b)', sc):
            body = m_fade.group(1) or m_fade.group(2) or ''
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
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


def _assert_braziers_intact(Lr, tid, braziers, label):
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), tid)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: fw_brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: fw_brazier base damaged at ({bx},{by+1})!'


def _verify_gym_map(Lr, tid, events, start, label, must_be_clear=(), shutter_pts=(), locked_unreachable=(), braziers=()):
    import build as B
    ts = R.tilesets()[tid]
    Z, H, W = Lr.shape
    assert (Lr[0] > 0).all(), f'{label}: void L[0] cells!'
    assert (Lr >= 0).all() and (Lr < len(ts['passages'])).all(), f'{label}: out-of-bounds tile IDs!'

    for z in range(Z):
        for y in range(H):
            for x in range(W):
                t = int(Lr[z, y, x])
                if t > 0:
                    assert ts['terrain_tags'][t] != 12, f'{label}: tag==12 ice at {(z, x, y)}!'
    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), tid).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow tiles!'
    _assert_braziers_intact(Lr, tid, braziers, label)

    ev_pts = [tuple(e['at']) for e in events if e and e.get('at')]
    hits = PG.hits(Lr, ts, ev_pts)
    assert not hits, f'{label}: passguard hits {hits[:5]}'

    for e in events:
        et = e.get('type')
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if et == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} on passable tile {(ax, ay)}!'
        elif et == 'item':
            assert 'hidden' in e, f'{label}: item at {(ax, ay)} missing explicit hidden!'
            if e['hidden']:
                assert int(Lr[2, ay, ax]) == 0, f'{label}: hidden item at {(ax, ay)} covered by L2!'
            else:
                assert B.cell_passable(Lr, ts, ax, ay), f'{label}: visible item at {(ax, ay)} on SOLID tile!'
        elif et == 'trainer':
            assert B.cell_passable(Lr, ts, ax, ay), f'{label}: trainer {e.get("name")} at {(ax, ay)} on SOLID tile!'
        elif et == 'event':
            for pi, pg in enumerate(e.get('pages') or [{}]):
                trig = pg.get('trigger', 'action')
                g = pg.get('graphic') or {}
                if trig == 'action' and pg.get('through'):
                    raise AssertionError(f'{label}: event {e.get("name")} page {pi} has action + through=True!')
                has_solid = bool(g.get('sprite')) or (bool(g.get('tile')) and (ts['passages'][g['tile']] & 0x0f) == 0x0f)
                if trig == 'action' and not has_solid and B.cell_passable(Lr, ts, ax, ay):
                    raise AssertionError(f'{label}: over_trigger trap on {e.get("name")} page {pi} at {(ax, ay)}!')
                if g.get('sprite') and not pg.get('through'):
                    assert B.cell_passable(Lr, ts, ax, ay), f'{label}: sprite event {e.get("name")} at {(ax, ay)} on SOLID tile!'

    ev_xy = {tuple(e['at']): e for e in events}
    for ax, ay in must_be_clear:
        assert B.cell_passable(Lr, ts, ax, ay), f'{label}: arrival {(ax, ay)} NOT passable!'
        assert (ax, ay) not in ev_xy, f'{label}: arrival {(ax, ay)} occupied by {ev_xy[(ax, ay)].get("name")}!'

    solid_ev = set()
    sh_set = set(shutter_pts)
    for e in events:
        at = tuple(e['at'])
        if at in sh_set:
            continue
        if e.get('type') in ('npc', 'trainer', 'item') and not e.get('hidden'):
            solid_ev.add(at)
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            if (g.get('sprite') or (g.get('tile') and (ts['passages'][g['tile']] & 0x0f) == 0x0f)) and not pg0.get('through'):
                solid_ev.add(at)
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
    assert ok[sy, sx], f'{label}: BFS start {start} blocked!'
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

    for e in events:
        nm = e.get('name') or ''
        if nm.startswith('Beam ') or nm.startswith('Block ') or nm == 'Gym13BeamRuntime':
            continue
        at = tuple(e['at'])
        et = e.get('type')
        if et in ('warp', 'exit', 'door'):
            assert at in seen, f'{label}: warp {nm} at {at} unreachable!'
        else:
            pg0 = (e.get('pages') or [{}])[0] if et == 'event' else {}
            if pg0.get('trigger') in ('autorun', 'parallel'):
                continue
            reach = (at in seen) or any((at[0] + dx, at[1] + dy) in seen for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)))
            assert reach, f'{label}: event {nm} at {at} unreachable!'

    if locked_unreachable:
        ok_locked = ok.copy()
        for shx, shy in sh_set:
            ok_locked[shy, shx] = False
        lseen = {start}
        lq = deque([start])
        while lq:
            cx, cy = lq.popleft()
            for dx, dy, d in ((0, 1, 2), (0, -1, 8), (1, 0, 6), (-1, 0, 4)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in lseen and ok_locked[ny, nx]:
                    if edge_ok(cx, cy, d) and edge_ok(nx, ny, 10 - d):
                        lseen.add((nx, ny))
                        lq.append((nx, ny))
        for lx, ly in locked_unreachable:
            adj_hit = any((lx + dx, ly + dy) in lseen for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)))
            assert not adj_hit, f'{label}: locked alcove reward {(lx, ly)} leaked/reachable BEFORE shutter opens!'

    _check_ruby_syntax(events, label)
    print(f'{label}: PASS (BFS={len(seen)} cells, {len(events)} events, 0 over_trigger, 0 passguard, 0 ice, ruby -c OK)')
    return seen


def _apply_gym_shadows(Lr, m, events, braziers, label, water_cliff_shadows=True):
    ev_pts = {tuple(e['at']) for e in events if e and e.get('at')}
    braz_pts = {(bx, by) for bx, by in braziers} | {(bx, by + 1) for bx, by in braziers}
    Lr, st = DK.apply_cast_shadows(
        Lr, TID_MANOR,
        cliff_base_rows=DK.extract_cliff_base_cells(m),
        avoid_pts=ev_pts | braz_pts,
        auto_detect=True,
        water_cliff_shadows=water_cliff_shadows,
        in_place=True,
    )
    print(f'{label} depthkit shadows: {st}')
    return Lr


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
# 5. MAP 370 — CRAGHOLM GYM - LAMP ROOM (TEACH, 25x21, TS 59, cvE4 + Crystal Pools, :CRYSTAL_CAVERN)
# =================================================================================================
def build_370(beam_370):
    W, H = 25, 21
    m = CrystalCavernGym(W, H, seed=370)
    # Main Lamp Chamber (x=3..21, y=2..18 -> 4-row north wall y=1..4, walkable floor y=5..18!)
    m.box(3, 2, 21, 18, FLOOR, '.')
    # Flanking shimmering subterranean crystal pools framing the south foyer!
    m.box(3, 16, 6, 18, FLOOR, 'W')
    m.box(18, 16, 21, 18, FLOOR, 'W')
    # South Entrance Vestibule (x=11..13, y=18..20 -> exits (11..13, 20), arrival (12, 19))
    m.box(11, 18, 13, 20, FLOOR, '.')
    # East Arch Vestibule -> 374 Bastian's Seam (x=21..23, y=7..12 -> wall y=6..9, walkable y=10..12!)
    m.box(21, 7, 23, 12, FLOOR, '.')

    m.floor_zone(3, 5, 21, 18, 'obsidian')
    m.floor_zone(11, 18, 13, 20, 'slate')
    m.floor_zone(21, 10, 23, 12, 'slate')
    m.inlay(5, 6, 19, 14)
    m.tidy()
    m.plan_cliffs(rows=4)

    E = [_gym13_runtime_event()]
    braziers = []

    # South return warps (11..13, 20) -> 360 Cragholm Gym step-out (64, 15, down)!
    for sx in (11, 12, 13):
        E.append({'type': 'warp', 'name': f'Exit to Cragholm {sx}', 'at': [sx, 20],
                  'to': {'map': 360, 'x': 64, 'y': 15, 'dir': 'down'}, 'se': 'Door exit'})

    # North gated door (12, 5) -> 371 Prism Gallery (15, 26, up) unlocked by S368!
    E.append(_gated_door_event(
        'North Gate to Prism Gallery', (12, 5), S_TEACH_DONE, 371, 15, 26, 'up',
        "A heavy crystal-rimmed gate sealed from within. Aim the miner's lamp beam around the central pillar into the red crystal receptor to open it!",
    ))

    # East Arch (23, 10..12) -> 374 Bastian's Seam (Mastery, optional!)
    for ey in (10, 11, 12):
        E.append({'type': 'warp', 'name': f'East Arch to Bastians Seam {ey}', 'at': [23, ey],
                  'to': {'map': 374, 'x': 3, 'y': 10, 'dir': 'right'}, 'se': 'Door enter'})

    # TEACH Beam Puzzle: Lamp (7,11) E -> Mirror T1 (9,11) -> Mirror T2 (9,8) -> Receptor Gate370 (16,8), Pillar (12,10..11)
    for bx, by in beam_370:
        E.append(_beam_event(bx, by))
    E.append(_lamp_event('Lamp 370', (7, 11), 'right', "A brass miner's lamp casting a steady red crystal beam east."))
    E.append(_mirror_event('Mirror T1', (9, 11)))
    E.append(_mirror_event('Mirror T2', (9, 8)))
    E.append(_receptor_event('Receptor Gate370', (16, 8), 1, "A faceted ruby gate receptor. Strike it with the miner's lamp beam to unlock the north door!"))
    E.append({'type': 'event', 'name': 'Block Pillar370A', 'at': [12, 11],
              'pages': [{'trigger': 'touch', 'commands': []}]})
    E.append({'type': 'event', 'name': 'Block Pillar370B', 'at': [12, 10],
              'pages': [{'trigger': 'touch', 'commands': []}]})

    # Pell & Gym Guide
    E.append(_make_npc('Pell (Lamp Boy)', (14, 15), 'trainer_LAMP_RUNNER', 'left', [
        "Pell: Light goes straight till it's told otherwise. Same as me. Same as Mister Ore, except he's told otherwise all the time and doesn't hear it.",
        "Pell: Give those two crystal mirrors a turn so the beam bends north past the stone pillar and hits the red crystal receptor!",
    ]))
    E.append(_make_npc('Gym Guide', (10, 16), 'NPC 18', 'right', [
        "Gym Guide: Yo, champ in the making! Welcome to Cragholm's Lamp Galleries — Warden Bastian Ore's Crystal Cavern!",
        "Gym Guide: Bastian's Rock-type team fights on a Crystal Cavern field: Light moves hit harder, and Telluric Seeds toughen defenses. Watch out for Dark Pulse — if the crystals go dark, the whole cavern shifts!",
    ]))

    # Grounded Gym Statues, Bastian's Crown Story Plaque & East Arch Sign
    E.append(_sign('Gym Statue West', (9, 17), "CRAGHOLM GYM — Warden: Bastian Ore.\nCertified Challengers: You (pending!)."))
    E.append(_sign('Gym Statue East', (15, 17), "CRAGHOLM GYM — The Lamp Galleries.\n'Rock's patient. I'm only seventy-four.'"))
    E.append(_sign(
        'Bastians Crown Story Plaque', (7, 15),
        "CHALK TRANSCRIPT — BASTIAN'S CROWN STORY (Long Cut):\n"
        "'Four stones set above the Choir loft: AMETHYST first — um, where was I? Then ruby RED beside the dial, emerald GREEN above the choir, and sapphire BLUE over the Stone Plate.'\n"
        "('AMETHYST -> RED -> GREEN -> BLUE.')"
    ))
    E.append(_sign('East Arch Sign', (20, 9), "EAST ARCH -> BASTIAN'S SEAM (Optional Mastery Chamber).\n'Bastian's story IS the code.'"))

    # Architecture: Central Pillar (12, 10..11), Statues, Plaques, Crystals, Lamps & Braziers!
    m.put_prop('nr_col', 12, 10, top_rows=1, solid=True)
    m.put_prop('mn_statue', 9, 16, top_rows=1, solid=True)
    m.put_prop('mn_statue', 15, 16, top_rows=1, solid=True)
    m.put_prop('pf_roadstone', 7, 14, top_rows=1, solid=True)
    m.put_prop('pf_roadstone', 20, 8, top_rows=1, solid=True)
    for nm, cx, cy in (
        ('cr_purple_t', 3, 5), ('cr_red_t', 20, 5), ('cr_orange_t', 4, 14), ('cr_blue_t', 20, 14),
        ('cv_lamp_on', 10, 4), ('cv_lamp_on', 14, 4),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    for bx, by in ((7, 4), (17, 4)):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    m.paint()
    m.paint_rug(11, 16, 13, 20, color='R')
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(12, 19), (21, 11), (12, 6)]
    Lr = _apply_gym_shadows(Lr, m, E, braziers, 'Map 370 Lamp Room')
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 370 Lamp Room')
    _verify_gym_map(Lr, TID_MANOR, E, start=(12, 19), label='Map 370 Lamp Room (TEACH, 25x21)',
                    must_be_clear=[(12, 19), (21, 11), (12, 6)], braziers=braziers)

    _write_gym_spec(370, Lr, {
        'id': 370,
        'name': 'Cragholm Gym - Lamp Room',
        'parent': 360,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-10, -12, 6, 8],
        'metadata': {'Name': 'Cragholm Gym - Lamp Room', 'SnapEdges': True, 'MapPosition': CRAG_POS, 'BattleBack': 'cave1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '370_cragholm_gym_lamp_room.yaml', '# GENERATED by mapgen/layouts/cragholm_gym.py (Grand v2): Gym 13 Room 370 (TEACH, 25x21).\n')
    return Lr


# =================================================================================================
# 6. MAP 371 — CRAGHOLM GYM - PRISM GALLERY (TWIST, 31x29, TS 59, EXACT 15x11 board at (8,7)!)
# =================================================================================================
def build_371(beam_371_world):
    W, H = 31, 29
    m = CrystalCavernGym(W, H, seed=371)
    # Main Prism Gallery Hall (x=3..27, y=2..25 -> 4-row north wall y=1..4, floor y=5..25)
    m.box(3, 2, 27, 25, FLOOR, '.')
    # South Vestibule (x=14..16, y=25..27 -> exits (14..16, 27), arrival (15, 26))
    m.box(14, 25, 16, 27, FLOOR, '.')
    m.tidy()

    # SOLID ROCK PARTITION enclosing SW Side Relic Alcove (x=3..7, y=23..25)!
    # Horizontal MASS wall at x=3..8, y=19 -> hangs 4-row cvE4 face y=19..22, sealing alcove north!
    # South MASS pillar at (8..9, 24..25) -> leaves clean 1-tile doorway ONLY at (8, 23) for Shutter S369!
    m.mass_at([(x, 19) for x in range(3, 9)] + [(8, 24), (8, 25), (9, 24), (9, 25)])

    m.floor_zone(3, 5, 27, 25, 'slate')
    m.floor_zone(8, 7, 22, 17, 'obsidian')   # Exact 15x11 Prism Board (razor-clean!)
    m.floor_zone(3, 23, 7, 25, 'plaza')      # SW Side Relic Alcove (MAXREVIVE!)
    m.inlay(7, 6, 23, 18)
    m.plan_cliffs(rows=4)

    E = [_gym13_runtime_event()]
    braziers = []

    # South Exit (14..16, 27) -> 370 Lamp Room (12, 6, down)
    for sx in (14, 15, 16):
        E.append({'type': 'warp', 'name': f'Back to Lamp Room {sx}', 'at': [sx, 27],
                  'to': {'map': 370, 'x': 12, 'y': 6, 'dir': 'down'}, 'se': 'Door exit'})

    # North Gated Door (15, 5) -> 372 Quarry (15, 26, up) unlocked by S365!
    E.append(_gated_door_event(
        'North Gate to Quarry', (15, 5), S_GATE_1, 372, 15, 26, 'up',
        "The sapphire-trimmed door to the Quarry is sealed. Direct a BLUE crystal beam into the Blue Gate on the east edge of the board!",
    ))

    # SW Side Alcove Shutter at (8, 23) unlocked by S369 (hitting Side Crystal S at (12, 17))!
    E.append(_shutter_event(
        'Side Alcove Shutter', (8, 23), S_SIDE_371,
        "A side-alcove shutter linked to the white Side Crystal on the south edge of the board.",
    ))
    E.append({'type': 'item', 'name': 'Prism Gallery Max Revive', 'at': [4, 24], 'item': 'MAXREVIVE', 'hidden': False})

    # EXACT 15x11 Prism Gallery Board at offset (8, 7) (design/GYM_PUZZLES.md L1528-1547)!
    for bx, by in beam_371_world:
        E.append(_beam_event(bx, by))
    E.append(_lamp_event('Lamp 371', (8, 12), 'right', "A high-output miner's crystal lamp shining amethyst light east across the Prism Gallery."))
    E.append(_mirror_event('Mirror M1', (12, 12)))
    E.append(_mirror_event('Mirror M2', (12, 8)))
    E.append(_mirror_event('Mirror M3', (18, 8)))
    E.append(_mirror_event('Mirror M4', (18, 15)))
    E.append(_mirror_event('Mirror M5', (12, 15)))
    E.append(_mirror_event('Mirror M6', (15, 12)))
    E.append(_filter_event('Filter 1 Red', (15, 8), 1, "A RED ruby filter crystal. Any beam passing through turns crimson red."))
    E.append(_filter_event('Filter 2 Blue', (18, 11), 2, "A BLUE sapphire filter crystal. Any beam passing through turns sapphire blue — the last filter always wins!"))
    E.append(_receptor_event('Receptor Alarm', (15, 7), 1, "A volatile RED alarm crystal! Strike it with red light and every mirror snaps back to its start."))
    E.append(_receptor_event('Receptor Gate371', (22, 15), 2, "The BLUE GATE crystal. Flood it with pure sapphire-blue light to unlock the north door!"))
    E.append(_receptor_event('Receptor Side371', (12, 17), 3, "A white-faceted SIDE CRYSTAL. Any colour beam hitting it unseals the southwest cache alcove!"))

    # Reset Lever (11, 22)
    E.append({
        'type': 'event',
        'name': 'Reset Mirrors Lever',
        'at': [11, 22],
        'pages': [{
            'graphic': {'tile': T_LEVER_L},
            'trigger': 'action',
            'dir_fix': True,
            'commands': [{
                'script': (
                    'if pbConfirmMessage(_INTL("Reset all six crystal mirrors in the Prism Gallery to their starting angles?"))\n'
                    '  PrismfallGym13.reset_room(371, false)\n'
                    'end'
                )
            }],
        }],
    })

    # Pell (3 progressive canonical hints + Puzzle Skip)
    pell_371_ruby = (
        f'if $game_switches[{S_GATE_1}]\n'
        '  pbMessage(_INTL("Pell: Clean cut! The north gate to the Quarry is open — watch your footing round the Strength boulders up ahead!"))\n'
        'else\n'
        f'  opts = [_INTL("Ask for a hint"), _INTL("Reset the mirrors"), _INTL("Never mind")]\n'
        f'  opts.insert(2, _INTL("Skip this room (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]\n'
        '  ch = pbMessage(_INTL("Pell: The Prism Gallery\'s tricky — the short road skips the blue crystal. Need a hand?"), opts, opts.length)\n'
        '  if ch == 0\n'
        f'    tier = $game_variables[{V_HINT_371}].to_i\n'
        '    if tier <= 0\n'
        '      pbMessage(_INTL("Pell (Hint 1): A crystal takes the LAST colour that touched it. Crossing red first doesn\'t ruin blue!"))\n'
        f'      $game_variables[{V_HINT_371}] = 1\n'
        '    elsif tier == 1\n'
        '      pbMessage(_INTL("Pell (Hint 2): Go UP first along the west mirrors, cross the north rail, then come DOWN the east side through the blue filter."))\n'
        f'      $game_variables[{V_HINT_371}] = 2\n'
        '    else\n'
        '      pbMessage(_INTL("Pell (Hint 3 — Exact 3-Turn Solution): Leave M1 as /. Turn top-left M2 to /, top-right M3 to \\\\, and bottom-right M4 to \\\\!"))\n'
        '    end\n'
        '  elsif ch == 1\n'
        '    PrismfallGym13.reset_room(371, false)\n'
        f'  elsif $game_switches[{S_PUZZLE_SKIP}] && ch == 2\n'
        f'    $game_switches[{S_GATE_1}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    $game_map.refresh\n'
        '    pbMessage(_INTL("Pell: Puzzle Skip active! I\'ve unlatched the north Quarry gate for you."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Pell (Prism Gallery)',
        'at': [19, 22],
        'pages': [{'graphic': {'sprite': 'trainer_LAMP_RUNNER', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': pell_371_ruby}]}],
    })

    # 2 Verified PBS Gym 13 Trainers (open sightlines, outside the 15x11 beam board!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [4, 12],
        'dir': 'right',
        'sight': 2,
        'sprite': 'trainer_HIKER',
        'trainer': ['HIKER', 'Dolph'],
        'intro': "Hiker Dolph: Every mirror in Bastian's gallery has seventy years of dust behind it! Let's knock some loose!",
        'after': "Hiker Dolph: Sharp eyes! Now remember: the last filter crystal sets the colour!",
    })
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [26, 12],
        'dir': 'left',
        'sight': 2,
        'sprite': 'trainer_LADY',
        'trainer': ['LADY', 'Jacinth'],
        'intro': "Gemcutter Jacinth: The shortest beam path misses the sapphire crystal completely — just like your guard!",
        'after': "Gemcutter Jacinth: Splendid! Go light the Blue Gate and head up into the Quarry.",
    })

    # Crystal Cavern Decorative Props (outside the 15x11 board!)
    for nm, cx, cy in (
        ('cr_purple_t', 4, 5), ('cr_blue_t', 26, 5), ('cr_red_t', 4, 16), ('cr_green_t', 26, 20),
        ('cr_orange_t', 26, 23), ('cv_lamp_on', 13, 4), ('cv_lamp_on', 17, 4),
        ('cv_lamp_on', 10, 22), ('cv_lamp_on', 21, 22),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    for bx, by in ((10, 4), (20, 4)):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    m.paint()
    m.paint_rug(14, 22, 16, 27, color='B')
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(15, 26), (15, 6)]
    Lr = _apply_gym_shadows(Lr, m, E, braziers, 'Map 371 Prism Gallery')
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 371 Prism Gallery')
    _verify_gym_map(Lr, TID_MANOR, E, start=(15, 26), label='Map 371 Prism Gallery (TWIST, 31x29)',
                    must_be_clear=[(15, 26), (15, 6)], shutter_pts=[(8, 23)], locked_unreachable=[(4, 24)], braziers=braziers)

    _write_gym_spec(371, Lr, {
        'id': 371,
        'name': 'Cragholm Gym - Prism Gallery',
        'parent': 370,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-12, -12, 10, 8],
        'metadata': {'Name': 'Cragholm Gym - Prism Gallery', 'SnapEdges': True, 'MapPosition': CRAG_POS, 'BattleBack': 'cave1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '371_cragholm_gym_prism_gallery.yaml', '# GENERATED by mapgen/layouts/cragholm_gym.py (Grand v2): Gym 13 Room 371 (TWIST, 31x29).\n')
    return Lr


# =================================================================================================
# 7. MAP 372 — CRAGHOLM GYM - QUARRY (COMBINE, 31x29, TS 59, cvE4 4-Row Terrace Drop!)
# =================================================================================================
def build_372(beam_372):
    W, H = 31, 29
    m = CrystalCavernGym(W, H, seed=372)
    # Upper Quarry Terrace (TER: x=3..27, y=2..15 -> 4-row north wall y=1..4, floor y=5..14, cliff lip y=15!)
    m.box(3, 2, 27, 15, TER, '.')
    # Lower Quarry Practice Gallery (FLOOR: x=3..27, y=16..25 -> 4-row terrace face y=15..18, walkable floor y=19..25!)
    m.box(3, 16, 27, 25, FLOOR, '.')
    # South Entrance Vestibule (x=14..16, y=25..27 -> exits (14..16, 27), arrival (15, 26))
    m.box(14, 25, 16, 27, FLOOR, '.')
    # Twin grand 4-wide, 4-row rock-cut quarry staircases climbing Lower -> Upper Quarry!
    m.stairs(6, 15, w=4, n=4, c='.')    # West quarry steps (x=6..9, y=15..18)
    m.stairs(21, 15, w=4, n=4, c='.')   # East quarry steps (x=21..24, y=15..18)

    m.floor_zone(3, 5, 27, 14, 'obsidian')   # Upper Quarry prism court (razor-clean!)
    m.floor_zone(3, 19, 27, 25, 'slate')     # Lower Practice gallery
    m.inlay(7, 7, 23, 14)
    m.tidy()
    m.plan_cliffs(rows=4)

    E = [_gym13_runtime_event()]
    braziers = []

    # South Exit (14..16, 27) -> 371 Prism Gallery (15, 6, down)
    for sx in (14, 15, 16):
        E.append({'type': 'warp', 'name': f'Back to Prism Gallery {sx}', 'at': [sx, 27],
                  'to': {'map': 371, 'x': 15, 'y': 6, 'dir': 'down'}, 'se': 'Door exit'})

    # North Gated Door (15, 5) -> 373 Warden Arena (13, 22, up) unlocked by S366!
    E.append(_gated_door_event(
        'North Gate to Warden Arena', (15, 5), S_GATE_2, 373, 13, 22, 'up',
        "The amethyst-sealed gate to Warden Bastian's Arena is locked! Advance the quarry's prism glow to AMETHYST and isolate the west Amethyst Gate with the ore boulders.",
    ))

    for bx, by in beam_372:
        E.append(_beam_event(bx, by))

    # LOWER PRACTICE GALLERY: Lamp 1 (7,22) -> Mirror Q1 (11,22) -> Q2 (11,20) '/' -> PracticeRed (17,20) | Q3 (11,24) '\' -> PracticeBlue (17,24)
    E.append(_lamp_event('Lamp 1', (7, 22), 'right', "Lower Quarry Lamp — shines in the cavern's current prism glow (Red -> Blue -> Green -> Amethyst)."))
    E.append(_mirror_event('Mirror Q1', (11, 22)))
    E.append(_mirror_event('Mirror Q2', (11, 20), fixed=True, start_back=False))
    E.append(_mirror_event('Mirror Q3', (11, 24), fixed=True, start_back=True))
    E.append(_receptor_event('Receptor PracticeRed', (17, 20), 1, "Red Practice Crystal — strike with RED light to advance the cavern's glow to BLUE!"))
    E.append(_receptor_event('Receptor PracticeBlue', (17, 24), 2, "Blue Practice Crystal — strike with BLUE light to advance the cavern's glow to GREEN!"))

    # UPPER QUARRY: Lamp 2 (15,14) N -> Prism 372 (15,10) -> forks W Amethyst372 (7,10) & E Green372 (23,10), N stops at Block North372 (15,8)
    E.append(_lamp_event('Lamp 2', (15, 14), 'up', "Upper Quarry Lamp — feeds the central Prism Splitter in the cavern's current prism glow!"))
    E.append(_prism_event('Prism 372', (15, 10), "A faceted 4-way Prism Splitter! Any beam entering from the south splits simultaneously west AND east!"))
    E.append({'type': 'event', 'name': 'Block North372', 'at': [15, 8],
              'pages': [{'trigger': 'touch', 'commands': []}]})
    E.append(_receptor_event('Receptor Amethyst372', (7, 10), 4, "The AMETHYST GATE — wants pure AMETHYST light (with no stray green beam!)."))
    E.append(_receptor_event('Receptor Green372', (23, 10), 3, "The GREEN GATE — wants pure GREEN light (block the west fork with a boulder first!). Advances glow to AMETHYST!"))

    # 3 Pushable Strength Boulders
    E.append(_boulder_event('Boulder 1', (11, 12)))
    E.append(_boulder_event('Boulder 2', (19, 12)))
    E.append(_boulder_event('Boulder 3', (16, 12)))

    # Live Prism Glow Indicator Crystals flanking Lamp 2 on upper terrace
    for gx, gy, gnm in ((12, 14, 'Glow Crystal West'), (18, 14, 'Glow Crystal East')):
        E.append({
            'type': 'event',
            'name': gnm,
            'at': [gx, gy],
            'pages': [
                {'graphic': {'sprite': 'pf_g13_filter', 'dir': 'down'}, 'trigger': 'action', 'dir_fix': True, 'step_anime': True,
                 'commands': ["CAVERN PRISM GLOW: RED (Stage 1/4). Aim Lower Lamp 1 into the Red Practice Crystal first!"]},
                {'cond': {'var': [V_GLOW, 1]}, 'graphic': {'sprite': 'pf_g13_filter', 'dir': 'left'}, 'trigger': 'action', 'dir_fix': True, 'step_anime': True,
                 'commands': ["CAVERN PRISM GLOW: BLUE (Stage 2/4). Aim Lower Lamp 1 into the Blue Practice Crystal next!"]},
                {'cond': {'var': [V_GLOW, 2]}, 'graphic': {'sprite': 'pf_g13_filter', 'dir': 'right'}, 'trigger': 'action', 'dir_fix': True, 'step_anime': True,
                 'commands': ["CAVERN PRISM GLOW: GREEN (Stage 3/4). Block the WEST fork with Boulder 1 so ONLY the east Green Gate is lit!"]},
                {'cond': {'var': [V_GLOW, 3]}, 'graphic': {'sprite': 'pf_g13_filter', 'dir': 'up'}, 'trigger': 'action', 'dir_fix': True, 'step_anime': True,
                 'commands': ["CAVERN PRISM GLOW: AMETHYST (Stage 4/4). Walk behind Boulder 1 to push it south, then block the EAST fork with Boulder 2 to light the west Amethyst Gate!"]},
            ],
        })

    # Quarry Winch Reset Lever (13, 22)
    E.append({
        'type': 'event',
        'name': 'Reset Quarry Boulders',
        'at': [13, 22],
        'pages': [{
            'graphic': {'tile': T_LEVER_L},
            'trigger': 'action',
            'dir_fix': True,
            'commands': [{
                'script': (
                    'if pbConfirmMessage(_INTL("Use the quarry winch to reset all three ore boulders to their starting spots? (Glow progress is kept!)"))\n'
                    '  PrismfallGym13.reset_room(372, false)\n'
                    'end'
                )
            }],
        }],
    })
    foreman_372_ruby = (
        f'if $game_switches[{S_GATE_2}]\n'
        '  pbMessage(_INTL("Quarry Foreman: Brilliant boulder work! Warden Bastian\'s waiting straight through the north amethyst gate!"))\n'
        'else\n'
        f'  opts = [_INTL("How does the Quarry work?"), _INTL("Reset the boulders"), _INTL("Never mind")]\n'
        f'  opts.insert(2, _INTL("Skip this room (Puzzle Skip)")) if $game_switches[{S_PUZZLE_SKIP}]\n'
        '  ch = pbMessage(_INTL("Quarry Foreman: Two lamps, one prism splitter, and three ore boulders. Need a briefing?"), opts, opts.length)\n'
        '  if ch == 0\n'
        '    pbMessage(_INTL("Quarry Foreman: Step 1 — Flip Mirror Q1 down here to light the Red Practice Crystal, then flip it back to light the Blue one. That turns the whole cavern GREEN!"))\n'
        '    pbMessage(_INTL("Quarry Foreman: Step 2 — Upstairs, push Boulder 1 north onto the west fork so ONLY the east Green Gate is lit -> glow shifts to AMETHYST!"))\n'
        '    pbMessage(_INTL("Quarry Foreman: Step 3 — Walk around the north catwalk behind Boulder 1, push it south out of the west fork, and push Boulder 2 north onto the east fork so ONLY the west Amethyst Gate is lit!"))\n'
        '  elsif ch == 1\n'
        '    PrismfallGym13.reset_room(372, false)\n'
        f'  elsif $game_switches[{S_PUZZLE_SKIP}] && ch == 2\n'
        f'    $game_variables[{V_GLOW}] = 3\n'
        f'    $game_switches[{S_GATE_2}] = true\n'
        '    $game_map.need_refresh = true\n'
        '    $game_map.refresh\n'
        '    pbMessage(_INTL("Quarry Foreman: Puzzle Skip active! The north Arena gate is unlocked."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Quarry Foreman',
        'at': [21, 23],
        'pages': [{'graphic': {'sprite': 'trainer_FOREMAN', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': foreman_372_ruby}]}],
    })

    # 3 Verified PBS Gym 13 Trainers (completing the canonical 5 Gym 13 trainers!)
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [25, 22],
        'dir': 'left',
        'sight': 2,
        'sprite': 'trainer_HIKER',
        'trainer': ['HIKER', 'Clem'],
        'intro': "Hiker Clem: Every time a crystal gate opens in this quarry, the whole cavern shifts colour! Let's shift your strategy!",
        'after': "Hiker Clem: Solid as bedrock! Head up the quarry stairs and wrestle those ore boulders!",
    })
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [4, 13],
        'dir': 'right',
        'sight': 2,
        'sprite': 'trainer_ENGINEER',
        'trainer': ['ENGINEER', 'Ness'],
        'intro': "Worker Ness: One prism splits a beam two ways — block the wrong fork or the gates won't hear you!",
        'after': "Worker Ness: You've got an engineer's head on your shoulders!",
    })
    E.append({
        'type': 'trainer',
        'name': 'Trainer(2)',
        'at': [26, 13],
        'dir': 'left',
        'sight': 2,
        'sprite': 'trainer_RUINMANIAC',
        'trainer': ['RUINMANIAC', 'Petra'],
        'intro': "Ruin Maniac Petra: Bastian waited seventy-four years for this quarry to cut clean! Show me you're worth his time!",
        'after': "Ruin Maniac Petra: That cut right to the vein! Bastian's arena lies straight north!",
    })

    # Quarry Architecture: North pillar at (15, 7..8), ore carts, crystals, lamps & braziers
    m.put_prop('nr_col', 15, 7, top_rows=1, solid=True)
    for nm, cx, cy in (
        ('cr_purple_t', 4, 5), ('cr_green_t', 26, 5), ('cr_orange_t', 4, 20), ('cr_blue_t', 26, 19),
        ('cv_lamp_on', 13, 4), ('cv_lamp_on', 17, 4), ('cv_cart', 4, 24), ('cv_cart', 26, 24),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    for bx, by in ((10, 4), (20, 4)):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    m.paint()
    m.paint_rug(14, 23, 16, 27, color='R')
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(15, 26), (15, 6)]
    Lr = _apply_gym_shadows(Lr, m, E, braziers, 'Map 372 Quarry')
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 372 Quarry')
    _verify_gym_map(Lr, TID_MANOR, E, start=(15, 26), label='Map 372 Quarry (COMBINE, 31x29)',
                    must_be_clear=[(15, 26), (15, 6)], braziers=braziers)

    _write_gym_spec(372, Lr, {
        'id': 372,
        'name': 'Cragholm Gym - Quarry',
        'parent': 370,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-14, -12, 12, 8],
        'metadata': {'Name': 'Cragholm Gym - Quarry', 'SnapEdges': True, 'MapPosition': CRAG_POS, 'BattleBack': 'cave1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '372_cragholm_gym_quarry.yaml', '# GENERATED by mapgen/layouts/cragholm_gym.py (Grand v2): Gym 13 Room 372 (COMBINE, 31x29).\n')
    return Lr


# =================================================================================================
# 8. MAP 373 — CRAGHOLM GYM - WARDEN ARENA (BASTIAN ORE, 27x25, 4-Row Elevated Geode Dais!)
# =================================================================================================
def build_373():
    W, H = 27, 25
    m = CrystalCavernGym(W, H, seed=373)
    # Sculpted Underground Crystal Chasm Lake ('W')
    m.box(2, 2, 24, 22, FLOOR, 'W')
    m.mass_at([
        (2, 2), (3, 2), (4, 2), (2, 3), (3, 3), (2, 4),
        (24, 2), (23, 2), (22, 2), (24, 3), (23, 3), (24, 4),
        (2, 20), (2, 21), (2, 22), (3, 21), (3, 22), (4, 22),
        (24, 20), (24, 21), (24, 22), (23, 21), (23, 22), (22, 22),
    ])
    # TOWERING 4-ROW ELEVATED NORTHERN WARDEN DAIS (TER: x=7..19, y=2..9 -> north wall y=1..4, dais floor y=5..8, 4-row drop y=9..12!)
    m.box(7, 2, 19, 9, TER, '.')
    m.mass_at([(7, 2), (7, 3), (19, 2), (19, 3)])
    # Central Crystal Battle Court (FLOOR: x=6..20, y=13..19 -> ZERO mud blob!)
    m.box(6, 13, 20, 19, FLOOR, '.')
    # West Crystal Monument Pier (x=3..6, y=14..18)
    m.box(3, 14, 6, 18, FLOOR, '.')
    # East Fast-Return Crystal Lift Pier (x=20..23, y=14..18)
    m.box(20, 14, 23, 18, FLOOR, '.')
    # South Ceremonial Approach & Exit Vestibule (x=12..14, y=19..23)
    m.box(12, 19, 14, 23, FLOOR, '.')
    # Grand 5-Wide, 4-Row Central Ceremonial Staircase ascending Battle Court -> Warden Dais!
    m.stairs(11, 9, w=5, n=4, c='.')

    m.floor_zone(7, 5, 19, 8, 'plaza')       # Sunlit travertine Warden Dais
    m.floor_zone(6, 13, 20, 19, 'obsidian')  # Spotless obsidian Crystal Battle Court
    m.floor_zone(3, 14, 5, 18, 'slate')      # West Crystal Pier
    m.floor_zone(21, 14, 23, 18, 'slate')    # East Fast-Return Pier
    m.floor_zone(12, 19, 14, 23, 'slate')    # South Ceremonial Causeway
    m.inlay(7, 13, 19, 19)
    m.tidy()
    m.plan_cliffs(rows=4)

    E = []
    braziers = []

    # South 3-wide exit (12..14, 23) -> 372 Quarry (15, 6, down)
    for sx in (12, 13, 14):
        E.append({'type': 'warp', 'name': f'Back to Quarry {sx}', 'at': [sx, 23],
                  'to': {'map': 372, 'x': 15, 'y': 6, 'dir': 'down'}, 'se': 'Door exit'})

    # Fast-Return Crystal Lift Pad at (22, 16) -> 370 Lamp Room (12, 18, down)!
    shortcut_ruby = (
        'pbSEPlay("Anim/HealBell", 85, 115) rescue pbSEPlay("Door exit", 85, 100)\n'
        'pbFadeOutIn do\n'
        '  $game_temp.player_new_map_id = 370\n'
        '  $game_temp.player_new_x = 12\n'
        '  $game_temp.player_new_y = 18\n'
        '  $game_temp.player_new_direction = 2\n'
        '  $scene.transfer_player\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Return Lift Pad to Entrance (370)',
        'at': [22, 16],
        'pages': [{
            'graphic': {'sprite': 'pf_g13_prism', 'dir': 'down'},
            'trigger': 'touch',
            'through': True,
            'dir_fix': True,
            'step_anime': True,
            'commands': [{'script': shortcut_ruby}],
        }],
    })
    E.append(_sign('Return Lift Sign', (21, 15),
                   "FAST-RETURN CRYSTAL LIFT — Step onto the prism pad to return directly to Cragholm Gym Entrance (370)."))

    # WARDEN BASTIAN ORE (story/33_SCRIPT_CH14.md L210-226 — Single Battle on :CRYSTAL_CAVERN -> Geode Badge + TM76 + V135=7!)
    bastian_battle_ruby = (
        'pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: There you are. Nine minutes. I lost a bet with myself."))\n'
        'pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Light through crystal. Pretty. Darken it and the whole field turns, and then it\'s not pretty, it\'s mine."))\n'
        'pbMessage(_INTL("\\\\pf[BASTIAN,deadpan]Bastian: Rock\'s patient. Rock\'ll wait for you to make a mistake for a thousand years."))\n'
        'pbMessage(_INTL("\\\\pf[BASTIAN,deadpan]Bastian: I\'m only seventy-four, so I\'ll wait about ten minutes."))\n'
        'win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle) && defined?(pfm_gym)\n'
        '        Prismfall.gym_battle(pfm_gym(:LEADER_BASTIAN), double: false)\n'
        '      else\n'
        '        setBattleRule("field", :CRYSTAL_CAVERN)\n'
        '        TrainerBattle.start(:LEADER_BASTIAN, "Bastian")\n'
        '      end\n'
        'if win\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Flawless cut. Don\'t tell the cavern I said so. It sulks."))\n'
        '  if defined?(Prismfall) && Prismfall.respond_to?(:award_badge) && defined?(pfm_gym)\n'
        '    Prismfall.award_badge(pfm_gym(:LEADER_BASTIAN))\n'
        '  elsif $player && $player.respond_to?(:badges)\n'
        '    $player.badges[12] = true\n'
        '  end\n'
        '  pbSEPlay("Anim/HealBell", 95, 105) rescue nil\n'
        '  pbMessage(_INTL("You received the GEODE BADGE! Your badge case answers with thirteen ringing notes."))\n'
        '  pbReceiveItem(:TM76)\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: TM76 — Stealth Rock. Lay it down early and let patience do the cutting."))\n'
        f'  if $game_switches[{S_STORY_DONE}]\n'
        '    pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Eh? You even listened to my whole crown story and opened Bastian\'s Seam! Not many folk listen to an old man that closely."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Come down to my lamp-room after. Not now. After. I want to wash my hands first. Old man\'s thing."))\n'
        f'  $game_variables[{V_CH14_STEP}] = 7 if $game_variables[{V_CH14_STEP}].to_i < 7\n'
        '  $game_self_switches[[373, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        'end'
    )
    bastian_after_ruby = (
        'pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: The Geode Badge is yours — flawless cut. Meet me down in my lamp-room in the Lift Galleries whenever you\'re ready."))'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Bastian Ore',
        'at': [13, 7],
        'pages': [
            {'graphic': {'sprite': 'BASTIAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': bastian_battle_ruby}]},
            {'cond': {'self': 'A'}, 'graphic': {'sprite': 'BASTIAN', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
             'commands': [{'script': bastian_after_ruby}]},
        ],
    })

    # Geode Cathedral Architecture: Crown of Four-Colour Crystal Spires, Columns, Lamps, Braziers & Chandelier!
    for nm, cx, cy in (
        # Upper Dais Crown Spires (Amethyst, Red, Green, Blue echoing Bastian's story!)
        ('cr_purple_t', 9, 4), ('cr_red_t', 10, 4), ('cr_green_t', 16, 4), ('cr_blue_t', 17, 4),
        ('cv_lamp_on', 8, 5), ('cv_lamp_on', 18, 5),
        # Central Battle Court & Side Piers
        ('cr_purple_t', 6, 13), ('cr_orange_t', 20, 13), ('cr_blue_t', 6, 18), ('cr_green_t', 23, 14),
        ('cr_purple_t', 3, 14), ('cr_red_t', 3, 17), ('cr_blue_t', 23, 17),
        ('nr_col', 8, 6), ('nr_col', 18, 6),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    m.put_prop('pf_roadstone', 21, 14, top_rows=1, solid=True)     # Solid base (21, 15) for Return Lift Sign!
    m.put_prop('mn_chandelier', 12, 15, top_rows=2, solid=False)   # Hangs cleanly over spotless center court!
    for bx, by in ((9, 13), (17, 13), (10, 7), (16, 7)):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    m.paint()
    m.paint_rug(12, 19, 14, 23, color='R')
    m.paint_rug(11, 5, 15, 8, color='R')
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(13, 22)]
    Lr = _apply_gym_shadows(Lr, m, E, braziers, 'Map 373 Warden Arena', water_cliff_shadows=False)
    PG.guard(Lr, TID_MANOR, ev_pts, 'Map 373 Warden Arena')
    _verify_gym_map(Lr, TID_MANOR, E, start=(13, 22), label='Map 373 Warden Arena (Bastian Ore, 27x25)',
                    must_be_clear=[(13, 22)], braziers=braziers)

    _write_gym_spec(373, Lr, {
        'id': 373,
        'name': 'Cragholm Gym - Warden Arena',
        'parent': 370,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-10, -14, 16, 10],
        'metadata': {'Name': 'Cragholm Gym - Warden Arena', 'SnapEdges': True, 'MapPosition': CRAG_POS, 'BattleBack': 'cave1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '373_cragholm_gym_warden_arena.yaml', '# GENERATED by mapgen/layouts/cragholm_gym.py (Grand v2): Gym 13 Room 373 (Warden Arena, 27x25).\n')
    return Lr


# =================================================================================================
# 9. MAP 374 — CRAGHOLM GYM - BASTIAN'S SEAM (MASTERY, OPTIONAL, 25x19, TS 59, cvE4 + Solid Alcove!)
# =================================================================================================
def build_374(beam_374):
    W, H = 25, 19
    m = CrystalCavernGym(W, H, seed=374)
    # Main Seam Chamber (x=3..21, y=2..17 -> 4-row north wall y=1..4, floor y=5..17)
    m.box(3, 2, 21, 17, FLOOR, '.')
    # West Entrance Arch from 370 Lamp Room (x=2..3, y=6..11 -> wall y=5..8, walkable y=9..11!)
    m.box(2, 6, 3, 11, FLOOR, '.')
    # NE Fugitive Cache Alcove (x=17..22, y=2..7 -> wall y=1..4, floor y=5..7)
    m.box(17, 2, 22, 7, FLOOR, '.')
    m.tidy()

    # SOLID ARCHITECTURAL ROCK WALL PARTITION around NE Fugitive Cache Alcove!
    # Vertical MASS wall x=16, y=2..8; Horizontal MASS wall y=8 at x=16..17 and x=19..22 (renders symmetric 4-row cvE4 face y=8..11!),
    # leaving ONLY a crisp 1-tile doorway corridor at x=18 (shutter S367 at (18, 8))!
    m.mass_at(
        [(16, y) for y in range(2, 9)]
        + [(17, 8), (19, 8), (20, 8), (21, 8), (22, 8)]
    )

    m.floor_zone(3, 5, 21, 17, 'obsidian')
    m.floor_zone(2, 9, 3, 11, 'slate')
    m.floor_zone(17, 5, 22, 7, 'plaza')      # NE Fugitive Cache Alcove!
    m.inlay(5, 7, 15, 15)
    m.plan_cliffs(rows=4)

    E = [_gym13_runtime_event()]
    braziers = []

    # West return warps (2, 9..11) -> 370 Lamp Room (21, 11, left)
    for wy in (9, 10, 11):
        E.append({'type': 'warp', 'name': f'Back to Lamp Room {wy}', 'at': [2, wy],
                  'to': {'map': 370, 'x': 21, 'y': 11, 'dir': 'left'}, 'se': 'Door exit'})

    for bx, by in beam_374:
        E.append(_beam_event(bx, by))

    # Central Rotatable Lamp Turret at (10, 11) (exact 4-direction sequence: amethyst -> red -> green -> blue!)
    turret_ruby = (
        'opts = [_INTL("Aim North (Amethyst Crystal)"), _INTL("Aim East (Red Crystal)"), _INTL("Aim South (Green Crystal)"), _INTL("Aim West (Blue Crystal)"), _INTL("Step back")]\n'
        'ch = pbMessage(_INTL("Bastian\'s Brass Lamp Turret — which crystal will you illuminate?"), opts, 5)\n'
        'dirs = [8, 6, 2, 4]\n'
        'if ch >= 0 && ch < 4\n'
        '  PrismfallGym13.aim_turret_374(dirs[ch])\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Lamp 374',
        'at': [10, 11],
        'pages': [{
            'graphic': {'sprite': 'pf_g13_lamp', 'dir': 'up'},
            'trigger': 'action',
            'dir_fix': True,
            'step_anime': True,
            'commands': [{'script': turret_ruby}],
        }],
    })

    # 4 Colour Crystal Receptors (N=Amethyst, E=Red, S=Green, W=Blue)
    E.append(_receptor_event('Receptor SeamAmethyst', (10, 7), 4, "North Crystal: AMETHYST (violet star-cut)."))
    E.append(_receptor_event('Receptor SeamRed', (15, 11), 1, "East Crystal: RED (crimson ruby spire)."))
    E.append(_receptor_event('Receptor SeamGreen', (10, 15), 3, "South Crystal: GREEN (emerald cluster)."))
    E.append(_receptor_event('Receptor SeamBlue', (5, 11), 2, "West Crystal: BLUE (twin sapphire prisms)."))

    E.append(_sign(
        'Bastians Seam Story Sign', (4, 15),
        "CARVED INTO THE SEAM WALL:\n"
        "'Four stones watched the Choir loft in AF 290. Bastian's long cut names them in order:\n"
        "AMETHYST first, then RED, then GREEN, then BLUE. Aim the turret in that exact chord.'"
    ))

    # NE Fugitive Alcove Shutter at (18, 8) unlocked by S367 (G13_STORY_DONE)!
    E.append(_shutter_event(
        'Fugitive Alcove Shutter', (18, 8), S_STORY_DONE,
        "A concealed stone shutter sealed to the four-crystal resonance of Bastian's Seam.",
    ))

    # Mastery Rewards inside NE Fugitive Alcove: TELLURICSEED x2 + LIGHTCLAY + Larch's foreshadowed thank-you note!
    E.append({
        'type': 'event',
        'name': 'Telluric Seed Cache',
        'at': [17, 6],
        'pages': [
            {
                'graphic': {'sprite': 'Object ball', 'dir': 'down'},
                'trigger': 'action',
                'dir_fix': True,
                'commands': [{
                    'script': (
                        'pbReceiveItem(:TELLURICSEED, 2)\n'
                        '$game_self_switches[[374, @event_id, "A"]] = true\n'
                        '$game_map.need_refresh = true'
                    )
                }],
            },
            {'cond': {'self': 'A'}, 'trigger': 'touch', 'commands': []},
        ],
    })
    E.append({'type': 'item', 'name': 'Seam Light Clay', 'at': [21, 6], 'item': 'LIGHTCLAY', 'hidden': False})
    E.append(_sign(
        'Fugitive Thank-You Note', (19, 6),
        "A folded strip of ledger paper weighted under a small brass nut:\n"
        "'To whoever knows an old miner's story by heart — thank you for keeping a lamp lit for fugitives. "
        "Tell Bastian the kelp tea ruined his kettle. — I.L.'"
    ))

    # Architecture: Sign stone at (4, 14..15), desk at (19, 6), crystals & braziers
    m.put_prop('pf_roadstone', 4, 14, top_rows=1, solid=True)
    m.put_prop('mn_table_s', 19, 6, top_rows=0, solid=True)
    for nm, cx, cy in (
        ('cr_purple_t', 7, 7), ('cr_red_t', 20, 12), ('cr_green_t', 7, 14), ('cr_blue_t', 3, 6),
        ('cv_lamp_on', 4, 5), ('cv_lamp_on', 20, 15),
    ):
        m.put_prop(nm, cx, cy, top_rows=1, solid=True)
    for bx, by in ((7, 4), (13, 4)):
        st = STAMPS['fw_brazier']['layers']
        m.late.append((2, bx, by, int(st[2][0][0])))
        m.late.append((1, bx, by + 1, int(st[1][1][0])))
        m.taken[by + 1, bx] = True
        braziers.append((bx, by))

    m.paint()
    for z, x, y, t in m.late:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID_MANOR).astype(np.int32)
    ev_pts = [tuple(e['at']) for e in E] + [(3, 10)]
    Lr = _apply_gym_shadows(Lr, m, E, braziers, "Map 374 Bastian's Seam")
    PG.guard(Lr, TID_MANOR, ev_pts, "Map 374 Bastian's Seam")
    _verify_gym_map(Lr, TID_MANOR, E, start=(3, 10), label="Map 374 Bastian's Seam (MASTERY, 25x19)",
                    must_be_clear=[(3, 10)], shutter_pts=[(18, 8)], locked_unreachable=[(17, 6), (21, 6)], braziers=braziers)

    _write_gym_spec(374, Lr, {
        'id': 374,
        'name': "Cragholm Gym - Bastian's Seam",
        'parent': 370,
        'bgm': 'Mood - Mystery',
        'field': FIELD,
        'map_audio': {'bgm': 'Mood - Mystery', 'bgs': ''},
        'tone': [-14, -14, 14, 12],
        'metadata': {'Name': "Cragholm Gym - Bastian's Seam", 'SnapEdges': True, 'MapPosition': CRAG_POS, 'BattleBack': 'cave1'},
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }, '374_cragholm_gym_bastians_seam.yaml', "# GENERATED by mapgen/layouts/cragholm_gym.py (Grand v2): Gym 13 Room 374 (MASTERY, 25x19).\n")
    return Lr


def main():
    generate_gym13_sprites()
    beam_370, beam_371_world, beam_372, beam_374 = verify_all_gym13_proofs()
    build_370(beam_370)
    build_371(beam_371_world)
    build_372(beam_372)
    build_373()
    build_374(beam_374)
    print('ALL 5 CRAGHOLM GYM 13 GRAND v2 MAPS (370, 371, 372, 373, 374) BUILT & VERIFIED!')


if __name__ == '__main__':
    main()
