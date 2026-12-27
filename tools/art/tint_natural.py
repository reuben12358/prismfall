#!/usr/bin/env python3
"""More rock and more trees out of the ones we have: the rounded cliff, a dead tree, a pine, a round tree and three hedge tiles in the
colours our deserts, ash fields and dark woods need. Same drawings, new colours, on blank cells at the very end of the PF Rejuv sheet
(28000 and up; 26077-27999 are still free). Safe to run twice.

    python3 -I tools/art/tint_natural.py

Writes both copies of the sheet, the walk/solid flags of every PF Rejuv tileset, and mapgen/data/natural_tints.json (name -> tiles)."""
import json
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for p in (os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')): sys.path.insert(0, p)
import rkit as K

FIRST = 28000
SHEETS = [os.path.join(ROOT, 'graphics', 'Tilesets', 'PF Rejuv.png'), os.path.join(ROOT, 'maps_out', 'Graphics', 'Tilesets', 'PF Rejuv.png')]
REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json')
# dark, middle, light
ROCK = {'basalt': ((26, 23, 30), (86, 80, 92), (158, 150, 158)), 'sandstone': ((92, 52, 36), (196, 138, 92), (242, 206, 152)), 'rust': ((66, 30, 34), (160, 80, 62), (224, 150, 116)),
        'violet': ((38, 28, 60), (104, 86, 146), (178, 164, 212)), 'grey': ((50, 54, 60), (122, 128, 126), (196, 200, 188)),
        'earth': ((62, 36, 22), (134, 90, 54), (194, 146, 96)), 'ice': ((30, 52, 84), (86, 128, 168), (190, 222, 238)), 'salt': ((104, 84, 110), (190, 170, 186), (244, 234, 238)),
        'slate': ((22, 30, 44), (60, 76, 98), (124, 144, 164)), 'moss': ((30, 40, 32), (78, 98, 72), (146, 166, 116))}
LEAF = {'ash': ((34, 32, 38), (104, 100, 106), (170, 164, 164)), 'char': ((18, 15, 20), (58, 48, 52), (112, 90, 84)), 'bone': ((74, 62, 62), (166, 150, 138), (232, 222, 204)),
        'dry': ((70, 52, 26), (156, 126, 62), (214, 188, 112)), 'night': ((14, 22, 40), (36, 62, 92), (84, 124, 148)), 'glass': ((14, 52, 58), (46, 134, 138), (150, 226, 214)),
        'snow': ((58, 92, 132), (164, 196, 222), (248, 251, 255)), 'rust': ((62, 26, 24), (150, 66, 40), (226, 138, 78))}


STREET = [('pale', ['lm_pave0', 'lm_pave1', 'lm_pave4', 'lm_pave6'], None), ('warm', ['lm_plaza0', 'lm_plaza1'], None), ('slate', ['lm_road0', 'lm_road1'], None),
          ('dusk', ['lm_pave0', 'lm_pave1', 'lm_pave4', 'lm_pave6'], ((92, 84, 112), (134, 126, 152), (164, 158, 180))), ('iron', ['lm_road0', 'lm_road1'], ((52, 48, 56), (86, 80, 88), (112, 106, 112)))]


def ramp(px, cols):
    """the same drawing in three colours: keeps the light and dark of every dot"""
    a = px.astype(float); lum = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11); on = a[..., 3] > 0
    return lum, on, cols


def tint(tiles, cols):
    """tint a set of 32x32 RGBA tiles together (one scale of light for the lot)"""
    st = np.stack(tiles).astype(float); lum = st[..., 0] * .3 + st[..., 1] * .59 + st[..., 2] * .11; on = st[..., 3] > 0
    lo, hi = np.percentile(lum[on], (1.5, 98.5)); t = np.clip((lum - lo) / (hi - lo), 0, 1); d, m, l = (np.array(c, float) for c in cols)
    k = t[..., None]; rgb = np.where(k < .5, d + (m - d) * k * 2, m + (l - m) * (k - .5) * 2)
    out = st.copy(); out[..., :3] = rgb; out[~on] = 0
    return out.round().astype(np.uint8)


def main():
    sheet = np.array(Image.open(SHEETS[0]).convert('RGBA')); reg = json.load(open(REG)); sets = [t for t in reg if t['tileset_name'] == 'PF Rejuv']
    P, Q, G = sets[0]['passages'], sets[0]['priorities'], sets[0]['terrain_tags']; old = {}
    p = os.path.join(ROOT, 'mapgen', 'data', 'natural_tints.json')
    cell = lambda t: ((t - 384) // 8 * 32, (t - 384) % 8 * 32)

    def get(t): y, x = cell(t); return sheet[y:y + 32, x:x + 32].copy()
    names = {'kits': {}, 'stamps': {}, 'tiles': {}}; nxt = [FIRST]; put = []

    def add(src, cols, solid=None):
        ts = tint([get(t) for t in src], cols); m = {}
        for i, (t, a) in enumerate(zip(src, ts)):
            n = nxt[0]; nxt[0] += 1; m[t] = n
            put.append((n, a, P[t] if solid is None else solid[i][0], Q[t] if solid is None else solid[i][1], G[t]))
        return m

    k = K.KITS['sh']; ids = sorted({t for r in k['rows'] for t in r} | set(k['N']) | {k['W'], k['E']} | set(k['inW']) | set(k['inE']))
    for nm, cols in ROCK.items():
        m = add(ids, cols); names['kits'][nm] = dict(N=[m[t] for t in k['N']], W=m[k['W']], E=m[k['E']], rows=[[m[t] for t in r] for r in k['rows']], inW=[m[t] for t in k['inW']], inE=[m[t] for t in k['inE']])
    S = K.STAMPS
    for stamp, tag, cols in (('nt_deadtree', 'dead', ('bone', 'char', 'ash')), ('nt_pine_a', 'pine', ('ash', 'char', 'night', 'glass', 'dry', 'snow', 'rust')), ('nt_teal_a', 'tree', ('ash', 'char', 'night', 'glass', 'dry', 'snow', 'rust'))):
        L = S[stamp]['layers']; h, w = len(L[0]), len(L[0][0]); cells = [(z, y, x, L[z][y][x]) for z in range(3) for y in range(h) for x in range(w) if L[z][y][x]]
        src = [c[3] for c in cells]; flag = [((15, 0) if y >= h - 2 else (0, 1)) for z, y, x, t in cells]
        for c in cols:
            uniq = list(dict.fromkeys(src)); m = add(uniq, LEAF[c], [flag[src.index(t)] for t in uniq]); out = [[[0] * w for _ in range(h)] for _ in range(3)]
            for z, y, x, t in cells: out[1 if y == h - 1 else 2][y][x] = m[t]
            names['stamps']['x_%s_%s' % (tag, c)] = dict(w=w, h=h, layers=out)
    L = S['nt_boulder']['layers']; cells = [(z, y, x, L[z][y][x]) for z in range(3) for y in range(2) for x in range(2) if L[z][y][x]]; src = [c[3] for c in cells]
    for c in ROCK:
        m = add(src, ROCK[c]); out = [[[0, 0], [0, 0]] for _ in range(3)]
        for z, y, x, t in cells: out[z][y][x] = m[t]
        names['stamps']['x_boulder_' + c] = dict(w=2, h=2, layers=out)
    for c in ('ash', 'char', 'dry', 'night', 'glass', 'snow', 'rust'): names['tiles']['hedge_' + c] = list(add([4852, 4853, 4854], LEAF[c], [(15, 0)] * 3).values())
    for c in ROCK: names['tiles']['rock_' + c] = list(add([K.P1('E_rock0'), K.P1('E_rock1')], ROCK[c], [(15, 0)] * 2).values())
    # paved streets with a kerb, one drawing for each way a street can end or turn (the same 48 an autotile has)
    from natural.shape import shapes
    look = {}
    for bits in range(256):
        m = np.ones((3, 3), bool)
        for i, c in enumerate(((0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1), (2, 2))): m[c] = bits >> i & 1
        look.setdefault(int(shapes(m, edge=False)[1, 1]), m)
    kern = {s: get(K.P1('lm_kerb' + s)) for s in 'NSWE'}
    for nm, base, cols in STREET:
        fill = [get(K.P1(b)) for b in base]
        if cols: fill = tint(fill, cols)
        kb = {s: a.copy() for s, a in kern.items()}
        first = nxt[0]
        for s in range(48):
            m = look.get(s, np.zeros((3, 3), bool)); a = fill[0].copy()
            n_, s_, w_, e_ = not m[0, 1], not m[2, 1], not m[1, 0], not m[1, 2]
            if w_: a[:, :6] = kb['W'][:, :6]
            if e_: a[:, -6:] = kb['E'][:, -6:]
            if n_: a[:8] = kb['N'][:8]
            if s_: a[-8:] = kb['S'][-8:]
            if n_ and w_: a[:, :2] = kb['W'][:, :2]; a[2:8, 2:4] = kb['W'][2:8, 2:4]
            if n_ and e_: a[2:, -2:] = kb['E'][2:, -2:]; a[4:8, -4:-2] = kb['E'][4:8, -4:-2]
            if s_ and w_: a[-8:-2, :2] = kb['W'][-8:-2, :2]
            if s_ and e_: a[-8:, -2:] = kb['E'][-8:, -2:]
            if not n_ and not w_ and not m[0, 0]: a[:6, :6] = kb['N'][:6, :6]; a[:6, :2] = kb['N'][:6, :2]; a[4:8, :6] = kb['N'][4:8, :6]
            if not n_ and not e_ and not m[0, 2]: a[:8, -6:] = kb['N'][:8, -6:]
            if not s_ and not w_ and not m[2, 0]: a[-8:, :6] = kb['S'][-8:, :6]
            if not s_ and not e_ and not m[2, 2]: a[-8:, -6:] = kb['S'][-8:, -6:]
            put.append((nxt[0], a, 0, 0, 0)); nxt[0] += 1
        for a in fill[1:]: put.append((nxt[0], a, 0, 0, 0)); nxt[0] += 1
        names['tiles']['street_' + nm] = [first, len(fill) - 1]
    prev = json.load(open(p)) if os.path.exists(p) else None
    lim = 384 + sheet.shape[0] // 32 * 8; assert nxt[0] <= lim, 'sheet is full'
    for n, a, ps, pr, tg in put:
        y, x = cell(n)
        assert prev or not sheet[y:y + 32, x:x + 32, 3].any(), 'tile %d is not blank' % n
        sheet[y:y + 32, x:x + 32] = a
        for t in sets: t['passages'][n], t['priorities'][n], t['terrain_tags'][n] = ps, pr, tg
    im = Image.fromarray(sheet)
    for s in SHEETS: im.save(s)
    json.dump(reg, open(REG, 'w')); json.dump(names, open(p, 'w'), separators=(',', ':'))
    print('tint_natural: %d tiles, %d-%d' % (len(put), FIRST, nxt[0] - 1))


if __name__ == '__main__': main()
