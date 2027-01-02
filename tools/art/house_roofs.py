#!/usr/bin/env python3
"""Retired 2027-01-02.  Reuben: "no pixel art to be made by code... no using code to do pixel art, period."  Nothing here may be run again: real drawings come in through tools/art/real_kit.py, new ones from Gemini.

Goldenleaf's log houses with new roofs (Claude 2026-12-27): the real drawings, whole again where a tree used to hide a corner of the roof, and
the roof boards recoloured: copper gone green for Verdigris, red for a Pokemon Center, blue for a shop.  Walls, doors and windows are untouched.
Safe to run twice.

    python3 -I tools/art/house_roofs.py

Takes blank cells of the PF Rejuv sheet from 26077, writes both copies of the sheet, the walk/solid flags of every PF Rejuv tileset, and
mapgen/data/house_roofs.json (name -> stamp)."""
import sys
if __name__ == '__main__': sys.exit('retired: no pixel art by code (see the top of this file)')

import json
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for p in (os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')): sys.path.insert(0, p)
import rkit as K

FIRST, LAST = 26077, 27999
SHEETS = [os.path.join(ROOT, 'graphics', 'Tilesets', 'PF Rejuv.png'), os.path.join(ROOT, 'maps_out', 'Graphics', 'Tilesets', 'PF Rejuv.png')]
REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json'); OUT = os.path.join(ROOT, 'mapgen', 'data', 'house_roofs.json')
BOARD = [(135, 91, 60), (109, 74, 48), (103, 69, 46), (78, 54, 36), (77, 53, 35), (55, 38, 26), (50, 35, 24)]         # the roof boards, light to dark
ROOF = {'cu': [(112, 178, 156), (76, 142, 126), (66, 128, 114), (44, 94, 88), (42, 90, 84), (26, 58, 58), (22, 48, 50)],
        'red': [(206, 84, 70), (172, 56, 54), (158, 50, 52), (116, 36, 44), (112, 34, 42), (72, 24, 34), (62, 22, 32)],
        'blue': [(96, 140, 198), (66, 104, 166), (58, 94, 154), (42, 68, 118), (40, 64, 112), (26, 40, 76), (22, 34, 66)]}
# how old a copper roof is: bright when it goes up, brown after a few winters, green (cu) when nobody remembers it going up.  Small houses only
AGE = {'new': [(240, 158, 104), (214, 122, 78), (200, 108, 70), (152, 74, 52), (146, 70, 50), (98, 44, 38), (84, 38, 34)],
       'turn': [(158, 150, 112), (126, 116, 88), (114, 106, 82), (84, 76, 62), (80, 72, 58), (50, 46, 42), (42, 40, 38)]}


def main():
    sheet = np.array(Image.open(SHEETS[0]).convert('RGBA')); reg = json.load(open(REG)); sets = [t for t in reg if t['tileset_name'] == 'PF Rejuv']; P, Q, G = (sets[0][k] for k in ('passages', 'priorities', 'terrain_tags'))
    cell = lambda t: ((t - 384) // 8 * 32, (t - 384) % 8 * 32)

    def picture(n, r0=0, r1=None, c0=0, c1=None):
        """a stamp as one picture, with the flags of the tile on top in each cell"""
        S = K.STAMPS[n]; r1 = r1 or S['h']; c1 = c1 or S['w']; a = np.zeros(((r1 - r0) * 32, (c1 - c0) * 32, 4), np.uint8); f = {}
        for L in S['layers']:
            for r in range(r0, r1):
                for c in range(c0, c1):
                    t = L[r][c]
                    if not t or t < 384: continue
                    y, x = cell(t); q = sheet[y:y + 32, x:x + 32]; m = q[..., 3] > 0; a[(r - r0) * 32:(r - r0) * 32 + 32, (c - c0) * 32:(c - c0) * 32 + 32][m] = q[m]
                    o = f.get((r - r0, c - c0), (0, 0, 0)); f[(r - r0, c - c0)] = (15 if 15 in (o[0] & 15, P[t] & 15) else 0, Q[t], 0)
        return a, f

    def boards(a):
        m = np.zeros(a.shape[:2], bool)
        for c in BOARD: m |= (a[..., :3] == c).all(2)
        return m & (a[..., 3] > 0)

    def mend(a, f, apex, left):
        """the left slope is the right slope in a mirror (a tree hid it): the boards step down one tile for every tile out"""
        b = a.copy(); board = boards(a)
        for y in range(160):
            for x in range(left, apex):
                out = apex - 1 - x
                if y < out or y >= 96 + out - 7 or board[y, x]: continue                         # above the slope, below the front gable, or whole
                k = out // 32; s = b[max(0, y - k * 32), apex + out % 32]
                if s[3]: a[y, x] = s; f.setdefault((y // 32, x // 32), (0, 1, 0))
        return a, f

    def wipe(a, x0, y0, x1, y1, dx, dy=0):
        """something hung on the wall comes down: the wall beside it, copied across"""
        a[y0:y1, x0:x1] = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]; return a

    def roof(a, ramp, only):
        m = boards(a) & only
        for s, d in zip(BOARD, {**ROOF, **AGE}[ramp]): a[(a[..., :3] == s).all(2) & m] = (*d, 255)
        return a
    done = {}; nxt = [FIRST]; put = []

    def keep(name, a, f, door):
        h, w = a.shape[0] // 32, a.shape[1] // 32; L = [[[0] * w for _ in range(h)] for _ in range(3)]
        for r in range(h):
            for c in range(w):
                q = a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]
                if not q[..., 3].any(): continue
                fl = f.get((r, c), (0, 1, 0)); k = (q.tobytes(), fl)
                if k not in done: done[k] = nxt[0]; put.append((nxt[0], q.copy(), *fl)); nxt[0] += 1
                L[1][r][c] = done[k]
        stamps[name] = dict(w=w, h=h, layers=L, door=door, src=['rejuvenation', 82, 'new roof'])
    stamps = {}
    for ramp in (*ROOF, *AGE):
        for n, src, box, door in (('flat', 'gl_flat1', (0, 6, 0, 6), (3, 4)), ('shed', 'gl_shed', (0, 6, 0, 4), (1, 4)), ('mart', 'gl_mart', (0, 6, 0, 6), (2, 4)), ('cot', 'gl_cot', (1, 9, 0, 7), (3, 6)), ('ell', 'gl_ell', (0, 10, 0, 10), (2, 6))):
            if ramp in AGE and n not in ('flat', 'shed', 'cot'): continue
            r0, r1, c0, c1 = box; a, f = picture(src, r0, min(r1, K.STAMPS[src]['h']), c0, c1); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            if n == 'mart': a[:96] = picture('gl_flat1', 0, 3, 0, 6)[0]                             # a crow's feet were left on this one
            if n == 'cot': only = ((yy < 150) | (yy < 192) & ((xx < 24) | (xx > 200))) & (np.hypot(xx - 107, yy - 149) > 24)
            elif n == 'ell': only = (xx > 24) & (xx < 254) & ((yy < 146) | (xx > 144) & (yy < 172)) & (np.hypot(xx - 80, yy - 134) > 24)
            else: only = yy < 96
            keep('%s_%s' % (ramp, n), roof(a, ramp, only), f, door)
        if ramp in AGE: continue
        # the tall house with a room on its roof, as a Center; and the hall with its wing, as a workshop with nothing hung over the door
        for n, src, box, door in (('pc', 'gl_pc', (0, 11, 3, 9), (3, 10)), ('hall', 'gl_hall', (0, 13, 0, 11), (5, 11))):
            r0, r1, c0, c1 = box; a, f = picture(src, r0, r1, c0, c1); a, f = mend(a, f, 96, 0); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            only = (xx < 192) & (yy < 96 + np.abs(xx - 96) + 6) & ~((yy > 160) & ((xx < 14) | (xx > 178)))
            if n == 'pc':
                wipe(a, 36, 214, 64, 236, 0, -22)
                for x in range(80, 144): a[272:308, x] = a[272:308, 146 + x % 16]
            else: only |= (xx >= 256) & (yy >= 192) & ((yy < 272) | (xx >= 320) & (yy < 286)); wipe(a, 136, 284, 218, 336, -90)
            keep('%s_%s' % (ramp, n), roof(a, ramp, only), f, door)
    # a low Center: the red cottage with a ball where its round window was, so all of it is on the screen from its own door
    a, f = picture('gl_cot', 1, 9, 0, 7); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; a = roof(a, 'red', ((yy < 150) | (yy < 192) & ((xx < 24) | (xx > 200))) & (np.hypot(xx - 107, yy - 149) > 24))
    for y in range(20):
        for x in range(20):
            r = np.hypot(x - 9.5, y - 9.5); m = np.hypot(x - 9.5, y - 9.5)
            if r > 10.2: continue
            c = (54, 34, 26) if r > 8.7 else (40, 30, 34) if 2.6 < m <= 3.9 or abs(y - 9.5) < 1.1 and m > 2.6 else (250, 250, 246) if m <= 2.6 else (((236, 96, 84) if x + y < 13 else (206, 62, 58) if x < 14 else (164, 40, 48)) if y < 9.5 else ((246, 244, 238) if x < 13 else (206, 204, 210)))
            a[130 + 2 * y:132 + 2 * y, 90 + 2 * x:92 + 2 * x] = (*c, 255)
    keep('red_care', a, f, (3, 6))
    for n, a, ps, pr, tg in put:
        assert n <= LAST; y, x = cell(n); sheet[y:y + 32, x:x + 32] = a
        for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = ps, pr, tg
    im = Image.fromarray(sheet)
    for s in SHEETS: im.save(s)
    json.dump(reg, open(REG, 'w')); json.dump(stamps, open(OUT, 'w'), separators=(',', ':')); print('house_roofs: %d tiles, %d-%d, %d houses' % (len(put), FIRST, nxt[0] - 1, len(stamps)))


if __name__ == '__main__': main()
