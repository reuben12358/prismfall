#!/usr/bin/env python3
"""How a map is shaped, in five numbers, next to the games we'd like it to stand beside (design/MAP_STUDY.md).

  straight   the average length of a straight run along the edge between where you can walk and where you can't. A drawn coast turns every
             couple of tiles; a rectangle doesn't.
  open       of the tiles you can walk on, how many have nothing within three tiles of them. Long empty floors.
  mirror     how much of the map is its own mirror image, left to right.
  boxes      of the ponds, lava pools and grass patches of a dozen tiles or more, how many are plain rectangles.
  confetti   single loose decorations for every hundred tiles you can walk on.

    python3 -I tools/audit/map_shape.py [ids...]          one line a map
    python3 -I tools/audit/map_shape.py --worst 40        the worst first
    python3 -I tools/audit/map_shape.py --check           exit 1 if a map on the redrawn list (mapgen/natural/done.txt) has slipped back
"""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))


def walkable(layers, ts):
    H, W = layers.shape[1:]
    P = np.array(ts['passages'] + [0], np.int64); Q = np.array(ts['priorities'] + [0], np.int64); G = np.array(ts['terrain_tags'] + [0], np.int64)
    n = len(P) - 1
    ok = np.ones((H, W), bool); done = np.zeros((H, W), bool)
    for z in (2, 1, 0):
        t = np.minimum(layers[z].astype(np.int64), n); live = (t > 0) & ~done & ~np.isin(G[t], (13, 15))
        bad = live & ((P[t] & 15) == 15); ok[bad] = False; done |= bad
        done |= live & (Q[t] == 0)
    tag = np.zeros((H, W), int)
    for z in (0, 1, 2):
        t = np.minimum(layers[z].astype(np.int64), n); g = G[t]; tag = np.where((t > 0) & (g > 0), g, tag)
    return ok, tag


def runs(m):
    """the straight runs of the edge between True and False, inside the map"""
    out = []
    for a in (m, m.T):
        d = a[:-1].astype(int) - a[1:]                    # horizontal edges between rows
        for row in d:
            n, last = 0, 0
            for v in row:
                if v and v == last: n += 1
                else:
                    if last: out.append(n)
                    n, last = (1, v) if v else (0, 0)
            if last: out.append(n)
    return out


def comps(m):
    H, W = m.shape; seen = np.zeros_like(m); out = []
    for y, x in np.argwhere(m):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = True; c = []
        while st:
            a, b = st.pop(); c.append((a, b))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                Y, X = a + dy, b + dx
                if 0 <= Y < H and 0 <= X < W and m[Y, X] and not seen[Y, X]: seen[Y, X] = True; st.append((Y, X))
        out.append(np.array(c))
    return out


def measure(ok, patches, deco=None):
    H, W = ok.shape
    r = [n for n in runs(ok)]
    pad = np.pad(ok, 3).astype(int); c = pad.cumsum(0).cumsum(1); c = np.pad(c, ((1, 0), (1, 0)))
    win = c[7:, 7:] - c[:-7, 7:] - c[7:, :-7] + c[:-7, :-7]
    walk = max(1, ok.sum())
    box = [0, 0]
    for m in patches:
        for k in comps(m):
            if len(k) < 12: continue
            h, w = np.ptp(k[:, 0]) + 1, np.ptp(k[:, 1]) + 1
            box[1] += 1; box[0] += len(k) >= 0.93 * h * w
    return dict(straight=float(np.average(r, weights=r)) if r else 0.0, open=100.0 * ((win == 49) & ok).sum() / walk,
                mirror=100.0 * (ok == ok[:, ::-1]).mean(), boxes=100.0 * box[0] / box[1] if box[1] else 0.0, nbox=box[1],
                confetti=100.0 * (deco & ok).sum() / walk if deco is not None else 0.0, walk=int(walk), size=(W, H))


def ours(mid, data=None):
    import render as R
    import rmarshal as M
    m = M.load_file(os.path.join(data or os.path.join(ROOT, 'maps_out', 'Data'), 'Map%03d.rxdata' % mid)); L = m.data.data
    ts = R.tilesets()[m.tileset_id]; ok, tag = walkable(L, ts)
    water = np.isin(tag, (5, 6, 7, 8, 9)); lava = np.zeros_like(water)
    for i, n in enumerate(ts['autotile_names']):
        if 'magma' in n.lower() or 'lava' in n.lower():
            lava |= ((L[0] // 48) == i + 1) | ((L[1] // 48) == i + 1)
    auto = L[1] < 384
    pad = np.pad((L[1] > 0) & ~auto, 1); alone = sum(pad[1 + dy:pad.shape[0] - 1 + dy, 1 + dx:pad.shape[1] - 1 + dx] for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))) == 0
    deco = (L[1] >= 384) & alone & (L[2] == 0) & (tag != 2)
    return measure(ok, [water, lava, tag == 2], deco), m.tileset_id


def score(d):
    """higher is squarer"""
    return max(0, d['straight'] - 5) * 6 + max(0, d['open'] - 12) * 1.2 + max(0, d['mirror'] - 70) * 1.0 + d['boxes'] * 0.35 + max(0, d['confetti'] - 5) * 1.5


if __name__ == '__main__':
    a = sys.argv[1:]
    N = {l.split('\t')[0]: l.rstrip('\n').split('\t')[2] for l in open(os.path.join(ROOT, 'maps_out', 'Data', 'mapinfos_prismfall.txt'), encoding='utf-8') if '\t' in l and l[0] != '#'}
    ids = [int(x) for x in a if x.isdigit()] if '--worst' not in a else []
    if '--check' in a:
        p = os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'); bad = 0; n = 0
        for l in open(p) if os.path.exists(p) else []:
            if not l.strip() or l[0] == '#': continue
            mid, lim = l.split()[:2]; d, _ = ours(int(mid)); n += 1
            if score(d) > float(lim) + 6: bad += 1; print('  %s %s: %.0f, was %s' % (mid, N.get(mid, ''), score(d), lim))
        print('map_shape: %s (%d redrawn maps%s)' % ('FAIL' if bad else 'ok', n, ', %d SLIPPED BACK' % bad if bad else '')); sys.exit(1 if bad else 0)
    ids = ids or [int(os.path.basename(f)[3:6]) for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map*.rxdata')))]
    rows = [(i,) + ours(i) for i in ids]
    if '--worst' in a: rows = sorted(rows, key=lambda r: -score(r[1]))[:int(a[a.index('--worst') + 1])]
    if '--json' in a: json.dump({r[0]: dict(r[1], score=score(r[1]), ts=r[2], name=N.get(str(r[0]))) for r in rows}, open(a[a.index('--json') + 1], 'w')); sys.exit()
    for i, d, t in rows:
        print('%4d %-44s %3dx%-3d ts%d  score %4.0f  straight %4.1f open %3.0f%% mirror %3.0f%% boxes %3.0f%% of %2d confetti %4.1f' % ((i, N.get(str(i), '')[:44]) + d['size'] + (t, score(d), d['straight'], d['open'], d['mirror'], d['boxes'], d['nbox'], d['confetti'])))
