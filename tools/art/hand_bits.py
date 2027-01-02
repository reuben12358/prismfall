#!/usr/bin/env python3
"""Retired 2027-01-02.  Reuben: "no pixel art to be made by code... no using code to do pixel art, period."  Nothing here may be run again: real drawings come in through tools/art/real_kit.py, new ones from Gemini.

Small things the hand-drawn maps needed (Claude 2026-12-27).  The bells are a stand-in until Gemini's comes: the timber gate of Sheridan without its
board, and bells hung in it.  The crystals are our own in another colour, so a lock can be the colour of its key.

    python3 -I tools/art/hand_bits.py

cw_*: the old stone wall made solid.  gd_spire_rose (2x3): the green spire in rose quartz.  vb_bell (4x3): the town's big bell, gone green.  vb_rack (5x3): three bells on one beam in the spray of the fall, one just cast, one half turned, one green.
Takes blank cells of the PF Rejuv sheet from 27000; writes both copies of the sheet, the walk flags of every PF Rejuv tileset, mapgen/data/house_roofs.json."""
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

FIRST = 27000
SHEETS = [os.path.join(ROOT, *p, 'Tilesets', 'PF Rejuv.png') for p in (('graphics',), ('maps_out', 'Graphics'))]
REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json'); OUT = os.path.join(ROOT, 'mapgen', 'data', 'house_roofs.json')
RAMP = {'new': [(255, 214, 160), (240, 158, 104), (200, 108, 70), (146, 70, 50), (84, 38, 34)], 'turn': [(206, 190, 138), (158, 150, 112), (120, 104, 78), (80, 68, 56), (42, 36, 34)],
        'old': [(196, 236, 212), (132, 200, 174), (84, 154, 136), (46, 100, 94), (20, 46, 48)]}
# half the bell's width, row by row from the crown down, in the art's own two-pixel dots
BIG = [2, 2, 1, 4, 6, 7, 8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 10, 10, 11, 11, 12, 13, 13]; SMALL = [1, 1, 3, 4, 5, 5, 5, 5, 6, 6, 6, 7, 8, 8]


def bell(rows, ramp, band):
    c = RAMP[ramp]; w = max(rows); a = np.zeros((len(rows) + 2, 2 * w, 4), np.uint8)
    for y, h in enumerate(rows):
        for x in range(-h, h):
            t = (x + 0.5) / h; edge = x in (-h, h - 1) or y == len(rows) - 1
            k = 4 if edge else 0 if -0.62 < t < -0.36 else 1 if t < 0.02 else 2 if t < 0.5 else 3
            if not edge and y in band: k = min(3, k + 1)
            a[y, w + x] = (*c[k], 255)
    for y, h in enumerate(rows[:3]):                                                                     # the loop it hangs by
        for x in range(-h, h): a[y, w + x] = (*c[4 if y < 2 else 3], 255)
    n = len(rows); a[n:n + 2, w - 1:w + 1] = (*c[4], 255); a[n, w - 2:w + 2] = (*c[4], 255); a[n, w - 1:w + 1] = (*c[1], 255)     # the clapper
    if ramp == 'old':                                                                                    # rain has run down it
        for x, y0, y1 in ((-4, 7, 12), (3, 9, 17), (6, 13, 18), (-7, 14, 18)):
            for y in range(y0, min(y1, n - 3)):
                if abs(x) < rows[y] - 1: a[y, w + x] = (*c[0 if x < 0 else 1], 255)
    return a.repeat(2, 0).repeat(2, 1)


def main():
    sheet = np.array(Image.open(SHEETS[0]).convert('RGBA')); reg = json.load(open(REG)); sets = [t for t in reg if t['tileset_name'] == 'PF Rejuv']
    cell = lambda t: ((t - 384) // 8 * 32, (t - 384) % 8 * 32)
    S = K.STAMPS['sh_gate']; g = np.zeros((96, 128, 4), np.uint8)
    for L in S['layers']:
        for r in range(3):
            for c in range(4):
                if L[r][c] >= 384: y, x = cell(L[r][c]); q = sheet[y:y + 32, x:x + 32]; m = q[..., 3] > 0; g[r * 32:r * 32 + 32, c * 32:c * 32 + 32][m] = q[m]
    beam = g[8:32, 34:42].copy(); g[:, 48:80] = 0; g[8:32, 48:80] = np.tile(beam, (1, 4, 1))              # the board and its cords come down
    def frame(w):
        o = np.zeros((96, w * 32, 4), np.uint8); o[:, :48] = g[:, :48]; o[:, -48:] = g[:, -48:]; o[8:32, 48:-48] = np.tile(beam, (1, w * 4 - 12, 1)); return o
    def hang(o, b, cx, y):
        x = cx - b.shape[1] // 2; q = o[y:y + b.shape[0], x:x + b.shape[1]]; m = b[..., 3] > 0; q[m] = b[m]
    one = frame(4); hang(one, bell(BIG, 'old', (5, 6, 17)), 64, 30)
    three = frame(5); [hang(three, bell(SMALL, r, (4, 10)), x, 30) for r, x in (('new', 122), ('turn', 80), ('old', 38))]
    S = K.STAMPS['gd_spire']; rose = np.zeros((96, 64, 4), np.uint8)
    for L in S['layers']:
        for r in range(3):
            for c in range(2):
                if L[r][c] >= 384: y, x = cell(L[r][c]); q = sheet[y:y + 32, x:x + 32]; m = q[..., 3] > 0; rose[r * 32:r * 32 + 32, c * 32:c * 32 + 32][m] = q[m]
    R, G, Bl = (rose[..., i].astype(int) for i in range(3)); lum = np.clip(G * 0.75 + Bl * 0.25, 0, 255); t = (lum / 255)[..., None]; tint = (G > R + 14)
    ramp = np.where(t < 0.5, np.array([120, 16, 124]) + (np.array([232, 64, 232]) - np.array([120, 16, 124])) * (t * 2), np.array([232, 64, 232]) + (np.array([255, 228, 255]) - np.array([232, 64, 232])) * (t * 2 - 1))
    rose[..., :3] = np.where(tint[..., None], (ramp // 8 * 8).clip(0, 255), rose[..., :3])
    stamps = json.load(open(OUT)); n = FIRST
    for name, a in (('vb_bell', one), ('vb_rack', three), ('gd_spire_rose', rose)):
        h, w = a.shape[0] // 32, a.shape[1] // 32; L = [[[0] * w for _ in range(h)] for _ in range(3)]
        for r in range(h):
            for c in range(w):
                q = a[r * 32:r * 32 + 32, c * 32:c * 32 + 32]
                if not q[..., 3].any(): continue
                y, x = cell(n); sheet[y:y + 32, x:x + 32] = q; solid = r == h - 1 or r == 1 and name != 'gd_spire_rose'
                for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = (15 if solid else 0), (0 if r == h - 1 else 1), 0
                L[1][r][c] = n; n += 1
        stamps[name] = dict(w=w, h=h, layers=L, door=None, src=['rejuvenation', 71, 'bells'])
    # Goldenleaf's old stone wall, as a wall nobody walks through (the originals are open ground on the sheet)
    for name, src in (('cw_top', 4220), ('cw_face', 4226), ('cw_base', 4242), ('cw_w', 4201), ('cw_e', 4205)):
        y, x = cell(src); q = sheet[y:y + 32, x:x + 32].copy(); y, x = cell(n); sheet[y:y + 32, x:x + 32] = q
        for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = 15, 0, 0
        stamps[name] = dict(w=1, h=1, layers=[[[0]], [[n]], [[0]]], door=None, src=['rejuvenation', 82, 'old wall']); n += 1
    # the beam and the legs of the timber bridge, which nobody walks on; and the red steps in the violet rock's own colours
    for name, src in [('pr_beam%d' % i, 4272 + i) for i in range(3)] + [('pr_leg%d' % i, 4296 + i) for i in range(3)] + [('st_dark%d' % i, 13952 + i) for i in range(3)]:
        y, x = cell(src); q = sheet[y:y + 32, x:x + 32].copy(); y, x = cell(n)
        if name.startswith('st_'):
            t = q[..., :3].astype(float).mean(2, keepdims=True) / 255; a, b, c = (np.array(v, float) for v in ((40, 38, 58), (134, 132, 164), (206, 208, 232)))
            q[..., :3] = np.where(t < 0.5, a + (b - a) * t * 2, b + (c - b) * (t * 2 - 1)).clip(0, 255) // 8 * 8
        sheet[y:y + 32, x:x + 32] = q
        for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = (0 if name.startswith('st_') else 15), 0, 0
        stamps[name] = dict(w=1, h=1, layers=[[[0]], [[n]], [[0]]], door=None, src=['rejuvenation', 82, 'bridge and steps']); n += 1
    # where the copper stream runs into clean water the two mix: see-through tints, one for every way the mix can fall across a tile (0, 1 or 2 at each corner)
    mid = [np.array(Image.open(os.path.join(os.path.dirname(SHEETS[0]), '../Autotiles/PF %s.png' % a)).convert('RGBA'))[72:88, 40:56, :3].reshape(-1, 3).mean(0) for a in ('Copper', 'Stream')]
    u = (np.arange(32) + 0.5) / 32; X, Y = np.meshgrid(u, u)
    for k, rgb in zip('gb', mid):
        for c in range(1, 81):
            a, b, d, e = c // 27, c // 9 % 3, c // 3 % 3, c % 3                                    # nw ne sw se
            q = np.zeros((32, 32, 4), np.uint8); q[..., :3] = rgb.round(); q[..., 3] = (((a * (1 - X) + b * X) * (1 - Y) + (d * (1 - X) + e * X) * Y) * 0.25 * 255).round()
            y, x = cell(n); sheet[y:y + 32, x:x + 32] = q
            for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = 15, 0, 7
            stamps['mix_%s%d' % (k, c)] = dict(w=1, h=1, layers=[[[0]], [[n]], [[0]]], door=None, src=['own', 0, 'two waters']); n += 1
    # the floor of deep wood: the ground in the shade of the crowns, soft at its edges.  One set to a ground: grass, snow, dry earth, night slate
    sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
    from natural.shape import shapes
    code = {}
    for b in range(256):
        a = np.ones((3, 3), bool); a[[0, 0, 0, 1, 1, 2, 2, 2], [0, 1, 2, 0, 2, 0, 1, 2]] = [bool(b >> i & 1) for i in range(8)]; code.setdefault(int(shapes(a)[1, 1]), a)
    yy, xx = np.mgrid[0:32, 0:32] + 0.5; rs = np.random.RandomState(5); grain = rs.rand(8, 8).repeat(4, 0).repeat(4, 1) * 5
    for g, base, shade in (('g', 5095, (0.42, 0.55, 0.52)), ('s', 10395, (0.62, 0.72, 0.84)), ('e', None, (0.5, 0.5, 0.56)), ('n', None, (0.5, 0.5, 0.6))):
        if base is None: base = K.P1('E_f0' if g == 'e' else 'L_f0')
        y, x = cell(base); src = sheet[y:y + 32, x:x + 32, :3].astype(float)
        for c, a in sorted(code.items()):
            d = np.full((32, 32), 99.0)
            for j in range(3):
                for i in range(3):
                    if not a[j, i]: d = np.minimum(d, np.hypot(np.maximum(np.maximum((i - 1) * 32 - xx, xx - (i - 1) * 32 - 32), 0), np.maximum(np.maximum((j - 1) * 32 - yy, yy - (j - 1) * 32 - 32), 0)))
            k = np.clip((d + grain - 7) / 9, 0, 1)[..., None]; k = np.round(k * 3) / 3
            y, x = cell(n); sheet[y:y + 32, x:x + 32, :3] = (src * (1 - k + k * np.array(shade))).round().clip(0, 255); sheet[y:y + 32, x:x + 32, 3] = 255
            for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = 0, 0, 0
            stamps['wf_%s%02d' % (g, c)] = dict(w=1, h=1, layers=[[[n]], [[0]], [[0]]], door=None, src=['own', 0, 'wood floor']); n += 1
    # the one-tile cliff (natural/land.py) in the rock of every country: block 10448, 8 by 6, in other colours.  Its tops are see-through, so it lies on any ground
    ROCK = dict(ice=[(24, 44, 84), (58, 104, 160), (124, 186, 224), (196, 232, 246), (246, 252, 255)], basalt=[(22, 20, 26), (52, 48, 58), (88, 82, 92), (128, 120, 128), (176, 168, 172)], sand=[(96, 60, 40), (160, 108, 64), (212, 164, 100), (238, 206, 148), (252, 236, 196)],
                rust=[(70, 24, 24), (130, 48, 36), (186, 84, 52), (222, 134, 86), (244, 190, 142)], slate=[(30, 36, 54), (62, 74, 100), (104, 120, 148), (156, 172, 194), (208, 220, 232)], moss=[(30, 40, 34), (62, 80, 58), (104, 124, 88), (150, 166, 124), (200, 208, 172)],
                bone=[(110, 98, 92), (164, 150, 138), (208, 196, 180), (234, 226, 212), (252, 248, 240)], night=[(18, 14, 36), (46, 36, 78), (84, 66, 128), (128, 106, 170), (184, 166, 210)], brown=[(58, 34, 26), (110, 70, 46), (164, 112, 72), (200, 152, 102), (230, 196, 148)],
                grey=[(44, 46, 52), (88, 92, 98), (134, 138, 142), (178, 182, 184), (220, 222, 222)], chalk=[(112, 118, 132), (166, 172, 180), (210, 214, 214), (236, 238, 234), (255, 255, 252)])
    blk = np.stack([sheet[cell(10448 + i)[0]:cell(10448 + i)[0] + 32, cell(10448 + i)[1]:cell(10448 + i)[1] + 32] for i in range(48)]).copy(); lum = blk[..., :3].astype(float) @ (0.299, 0.587, 0.114); on = blk[..., 3] > 0; lo, hi = np.percentile(lum[on], (1, 99))
    k = np.clip((lum - lo) / (hi - lo), 0, 1) * 4
    for name, ramp in ROCK.items():
        r = np.array(ramp, float); i = np.minimum(k.astype(int), 3); f = (k - i)[..., None]; q = blk.copy(); q[..., :3] = np.minimum(np.round((r[i] * (1 - f) + r[i + 1] * f) / 4) * 4, 252); first = n
        for j in range(48):
            y, x = cell(n); sheet[y:y + 32, x:x + 32] = q[j]
            for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = t['passages'][10448 + j], t['priorities'][10448 + j], t['terrain_tags'][10448 + j]
            n += 1
        stamps['rk_' + name] = dict(w=8, h=6, layers=[[[0] * 8] * 6, [[first + b * 8 + a for a in range(8)] for b in range(6)], [[0] * 8] * 6], door=None, src=['own', 10448, 'rock recoloured'])
    for name, ramp in ROCK.items():                                                                       # and the steps that go with it
        r = np.array(ramp, float)
        for i in range(3):
            y, x = cell(13952 + i); q = sheet[y:y + 32, x:x + 32].copy(); u = np.clip(q[..., :3].astype(float).mean(2) / 255 * 1.15, 0, 1) * 4; j = np.minimum(u.astype(int), 3); f = (u - j)[..., None]
            q[..., :3] = np.minimum(np.round((r[j] * (1 - f) + r[j + 1] * f) / 4) * 4, 252); y, x = cell(n); sheet[y:y + 32, x:x + 32] = q
            for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = 0, 0, 0
            stamps['st_%s%d' % (name, i)] = dict(w=1, h=1, layers=[[[0]], [[n]], [[0]]], door=None, src=['own', 0, 'steps']); n += 1
    assert n <= 28000, n
    m = 26542                                                                                               # what the dye-works rinse into the river: see-through, soft where a colour stops.  One for every way it can cover a tile (its four corners)
    for k, rgb, al in (('r', (206, 40, 58), 0.56), ('b', (54, 34, 190), 0.56), ('y', (250, 206, 40), 0.66)):
        for c in range(1, 16):
            a, b, d, e = c >> 3 & 1, c >> 2 & 1, c >> 1 & 1, c & 1; q = np.zeros((32, 32, 4), np.uint8); q[..., :3] = rgb
            v = (a * (1 - X) + b * X) * (1 - Y) + (d * (1 - X) + e * X) * Y; q[..., 3] = (np.clip(v * 1.5 - 0.25, 0, 1) * al * 255).round(); y, x = cell(m); sheet[y:y + 32, x:x + 32] = q
            for t in sets: t['passages'][m], t['priorities'][m], t['terrain_tags'][m] = 15, 0, 7
            stamps['dy_%s%d' % (k, c)] = dict(w=1, h=1, layers=[[[0]], [[m]], [[0]]], door=None, src=['own', 0, 'dye in the water']); m += 1
    for old, new in (('pf_seastack', 'bs_stack'), ('pf_seastack2', 'bs_stack2'), ('pf_seaarch', 'bs_arch')):  # the sea stacks of the north: black rock with snow on it
        S = K.STAMPS[old]; made = {0: 0}; r, w = np.array(ROCK['basalt'], float), np.array([(104, 132, 172), (150, 178, 210), (198, 218, 236), (232, 242, 250), (252, 252, 252)], float)
        for t0 in sorted({v for l in S['layers'] for row in l for v in row} - {0}):
            y, x = cell(t0); q = sheet[y:y + 32, x:x + 32].copy(); c = q[..., :3].astype(float); green = (c[..., 1] > c[..., 0] * 1.08) & (c[..., 1] > c[..., 2] * 1.08); u = c @ (0.299, 0.587, 0.114) / 255
            for ramp, on, k0 in ((r, ~green, np.clip((u - 0.25) / 0.6, 0, 1)), (w, green, np.clip((u - 0.15) / 0.4, 0, 1))):
                j = np.minimum((k0 * 4).astype(int), 3); f = (k0 * 4 - j)[..., None]; c[on] = (ramp[j] * (1 - f) + ramp[j + 1] * f)[on]
            q[..., :3] = np.minimum(np.round(c / 4) * 4, 252); y, x = cell(m); sheet[y:y + 32, x:x + 32] = q; made[t0] = m
            for t in sets: t['passages'][m], t['priorities'][m], t['terrain_tags'][m] = t['passages'][t0], t['priorities'][t0], t['terrain_tags'][t0]
            m += 1
        stamps[new] = dict(w=S['w'], h=S['h'], layers=[[[made[v] for v in row] for row in l] for l in S['layers']], door=None, src=['own', 0, old + ' in black rock and snow'])
    y, x = cell(4838); q0 = sheet[y:y + 32, x:x + 32].copy(); u = q0[..., :3].astype(float) @ (0.299, 0.587, 0.114); on = q0[..., 3] > 0; lo, hi = np.percentile(u[on], (2, 98)); k = np.clip((u - lo) / (hi - lo), 0, 1) * 4; j = np.minimum(k.astype(int), 3); f = (k - j)[..., None]
    for name, ramp in dict(gold=[(116, 78, 24), (176, 126, 40), (222, 176, 66), (246, 214, 110), (255, 242, 176)], rust=[(92, 34, 22), (148, 60, 32), (198, 96, 48), (228, 140, 78), (246, 190, 130)], violet=[(52, 34, 96), (92, 64, 150), (136, 102, 196), (182, 150, 224), (224, 204, 246)],
                           lime=[(56, 92, 24), (96, 140, 36), (142, 186, 58), (188, 220, 98), (226, 244, 160)], ash=[(48, 46, 52), (84, 82, 90), (126, 124, 130), (170, 168, 172), (212, 210, 212)], red=[(98, 18, 30), (158, 30, 42), (208, 54, 58), (234, 106, 92), (250, 176, 150)],
                           pink=[(120, 38, 80), (180, 70, 122), (222, 114, 160), (244, 164, 196), (255, 216, 230)], straw=[(120, 104, 66), (166, 148, 96), (206, 190, 134), (232, 220, 174), (250, 244, 214)]).items():      # long grass in the colours of what grows there: barley, bracken, lavender, flax, burnt, poppies, clover, dead grass
        r = np.array(ramp, float); q = q0.copy(); q[..., :3] = np.minimum(np.round((r[j] * (1 - f) + r[j + 1] * f) / 4) * 4, 252); y, x = cell(m); sheet[y:y + 32, x:x + 32] = q
        for t in sets: t['passages'][m], t['priorities'][m], t['terrain_tags'][m] = t['passages'][4838], t['priorities'][4838], t['terrain_tags'][4838]
        stamps['tg_' + name] = dict(w=1, h=1, layers=[[[0]], [[m]], [[0]]], door=None, src=['own', 4838, 'long grass recoloured']); m += 1
    assert m < 27000, m; print('small bits end at', m)
    for t in sets: t['passages'][26107] = 0                                                               # the door of the recoloured sheds (house_roofs.py): it stood shut
    im = Image.fromarray(sheet)
    for s in SHEETS: im.save(s)
    json.dump(reg, open(REG, 'w')); json.dump(stamps, open(OUT, 'w'), separators=(',', ':')); print('hand_bits: %d tiles from %d' % (n - FIRST, FIRST))


if __name__ == '__main__': main()
