"""natural/recover.py - read a built map back into the things it was drawn from: which stamps stand where, what the ground is, where
you can walk, and which tiles the story needs. The redraw (route.py, cave.py, town.py) starts from this, so nothing that's in use moves."""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (HERE, os.path.join(HERE, 'layouts')):
    if p not in sys.path: sys.path.insert(0, p)
import render as R
import rmarshal as M
import rcompose as RC

DATA = os.environ.get('NATURAL_DATA') or os.path.join(os.path.dirname(HERE), 'maps_out', 'Data')
_S = None


def stamps(tid):
    """{name: resolved layers (3, h, w)} for a tileset"""
    global _S
    if _S is None:
        _S = {}
        for f in ('stamps_rj.json', 'stamps_rjc.json'):
            _S.update({k: v for k, v in json.load(open(os.path.join(HERE, 'data', f))).items() if k[0] != '_'})
    out = {}
    for k, v in _S.items():
        L = np.array(v['layers'], np.int64)
        if (L >= RC.VBASE).any(): continue
        out[k] = L
    return out


class Built:
    def __init__(self, mid):
        self.mid = mid
        self.m = M.load_file(os.path.join(DATA, 'Map%03d.rxdata' % mid))
        self.L = np.array(self.m.data.data, np.int64); self.H, self.W = self.L.shape[1:]
        self.tid = self.m.tileset_id; self.ts = R.tilesets()[self.tid]
        n = len(self.ts['passages'])
        self.P = np.array(self.ts['passages'] + [0]); self.Q = np.array(self.ts['priorities'] + [0]); self.G = np.array(self.ts['terrain_tags'] + [0])
        c = lambda z: np.minimum(self.L[z], n)
        ok = np.ones((self.H, self.W), bool); done = np.zeros_like(ok); tag = np.zeros((self.H, self.W), int)
        for z in (2, 1, 0):
            t = c(z); live = (t > 0) & ~done & ~np.isin(self.G[t], (13, 15)); bad = live & ((self.P[t] & 15) == 15)
            ok[bad] = False; done |= bad; done |= live & (self.Q[t] == 0)
        for z in (0, 1, 2):
            g = self.G[c(z)]; tag = np.where((self.L[z] > 0) & (g > 0), g, tag)
        self.ok, self.tag = ok, tag
        self.water = np.isin(tag, (5, 6, 7, 8, 9)); self.lava = np.zeros_like(ok)
        self.auto = np.full((self.H, self.W), '', object)
        for z in (0, 1, 2):
            for i, nm in enumerate(self.ts['autotile_names']):
                here = (self.L[z] // 48) == i + 1
                self.auto[here] = nm
                if 'magma' in nm.lower() or 'lava' in nm.lower(): self.lava |= here
        self.events = [e for e in self.m.events.values()]

    def find_stamps(self, min_cells=2):
        """[(name, x, y, cells)], biggest first, no two sharing a cell"""
        L, H, W = self.L, self.H, self.W
        pos = {}
        for z in (1, 2, 0):
            for y, x in np.argwhere(L[z] >= 384): pos.setdefault(int(L[z, y, x]), []).append((z, y, x))
        freq = {t: len(p) for t, p in pos.items()}
        hits = []
        for name, S in stamps(self.tid).items():
            cells = [(z, dy, dx, int(S[z, dy, dx])) for z, dy, dx in np.argwhere(S > 0)]
            if len(cells) < min_cells: continue
            slack = 0.18 if len(cells) >= 20 and name.startswith('pf_g_') else 0.0
            if sum(1 for z, dy, dx, t in cells if z and t not in freq) > slack * len(cells): continue
            key = min((c for c in cells if c[0] and c[3] in freq), key=lambda c: freq[c[3]], default=None)
            if key is None: continue
            kz, ky, kx, kt = key
            for z, y, x in pos[kt]:
                X, Y = x - kx, y - ky
                if X < 0 or Y < 0 or X + S.shape[2] > W or Y + S.shape[1] > H: continue
                miss = sum(1 for a, dy, dx, t in cells if a and t not in (L[1, Y + dy, X + dx], L[2, Y + dy, X + dx], L[0, Y + dy, X + dx]))
                if miss <= len(cells) * (0.18 if len(cells) >= 20 and name.startswith("pf_g_") else 0.12): hits.append((len(cells) - miss, name, X, Y, [(Y + dy, X + dx) for a, dy, dx, t in cells]))
        hits.sort(key=lambda h: (-h[0], h[1])); used = set(); out = []
        for n, name, X, Y, cs in hits:
            s = set(cs)
            if len(s & used) > len(s) * 0.34: continue
            used |= s; out.append((name, X, Y, s))
        return out
