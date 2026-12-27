"""natural/tidy.py - for ground that was laid out well and dressed badly: every road, wall, house and pond stays where it is; the mixed
trees become one wood in rows, gaps a hand wide between trunks close up, and the loose stones, stumps and flowers strewn over the grass go
(a few proper beds come back)."""
import re

import numpy as np

from . import objects, route
from .route import RC, RD, K, comps, dist, grow, ND, smooth
from .shape import shapes

TREE = re.compile(r'^(nt_(pine|teal|tree|round_sh|dark_sh|dpine|conifer|blossom|lime|olive|deadtree|sapling)|tr_|pine|kf_tree)')
STREWN = re.compile(r'^(nt_(bush|fern|pebbles|boulder|rock|stump|log|birch|shrub|azalea|stone)|gr_(tuft|clover)|mn_(petals|dust|shards)|lm_wear|[SLETB]_(rock|rubble|fd)|bl_|cr_|cv_(xblue|xsea|fung|chalkx)|fw_drift|pf_shrub|ck_|dk_|sk_|ak_)')


class Tidy(route.Route):
    def run(self):
        self.read(); exact = self.t.get('exact', False)
        if exact: self.ice[:] = False                                    # a puzzle room: what's shut stays shut and what's open stays open, only the trees change
        self.heights(); self.network(); b = self.b; a = self.a; o = self.o; H, W = self.H, self.W; t = self.t
        L = np.array([[[self.was(z, y, x) for x in range(W)] for y in range(H)] for z in range(3)], np.int64)
        nm = o.nm; tree = objects.names(b.tid)[2] | objects._SP | set(range(5608, 5624)) | set(range(9824, 9896)) | set(range(23490, 23560)); decor = objects.names(b.tid)[5]
        held = np.zeros((H, W), bool)                                     # things an event is about stay as they are
        for n, cs in o.keep:
            if n not in ('clump', 'rail'):
                for c in cs: held[c] = True
        for e in b.events: held[e.y, e.x] = True
        if t.get('giants', True): pass
        gone = np.zeros((H, W), bool); shut0 = ~(a.land & a.reached)
        for z in (1, 2):
            for y, x in np.argwhere(L[z] >= 384):
                v = int(L[z, y, x]); n = nm.get(v, '')
                if self.ice[y, x] or (a.under[y, x] and not (v in tree or TREE.match(n))) or (self.a.water[y, x]): continue
                if v in tree or TREE.match(n): L[z, y, x] = 0; gone[y, x] = True
                elif not held[y, x] and not (exact and shut0[y, x]) and (v in decor or STREWN.match(n)) and b.tag[y, x] != 2: L[z, y, x] = 0; gone[y, x] = True
        ok = self.open_now(L); shut = ~(a.land & a.reached)
        F = shut & ok & ~a.water & ~self.sky & ~self.ice & ~self.deck
        hold = self.must | grow(self.net, 1) | self.st | self.lanes(b) | self.court | self.deck | held | self.ice
        wall = shut & ~F                                                  # houses, cliffs, water: they shut gaps too
        gap = ND.binary_closing(np.pad(F, 4, mode='edge'), np.ones((3, 3), bool))[4:-4, 4:-4] & ~F & self.can & ~hold & (b.tag != 2)
        if not exact: F |= gap
        for c in comps(F, 8) if not exact else ():                                             # a lone stone or bush in the grass
            if len(c) <= 4 and not self.edge_near(c): F[c[:, 0], c[:, 1]] = False
        # stretches nobody can get to belong to the wood
        lab = self.flood((self.can & ~F) | self.st | self.deck | (a.water & a.reached), np.argwhere(self.net))
        lost = self.can & ~F & ~lab & ~hold
        if not exact: F |= lost & ok
        self.O = self.can & ~F; self.F0 = F; self.wet = a.water.copy(); self.hot = b.lava.copy(); self.liquid = self.wet | self.hot
        self.cl = np.zeros((H, W), bool); self.isle = np.ones((H, W), bool); self.ht = np.zeros((H, W), int); self.pieces = {}; self.R = 3
        self.lane = self.lanes(b); self.tallm = b.tag == 2; self.hop = a.ledge.copy(); self.gap = np.zeros((H, W), bool); self.fl = np.zeros((H, W), bool)
        for y, x in np.argwhere(F):
            for z in (1, 2):
                if L[z, y, x] and L[z, y, x] < 384 and z == 1: L[z, y, x] = 0
        soil = ((L[0] >= 48) & (L[0] < 384) | (L[1] >= 48) & (L[1] < 384)) & ~a.water & ~b.lava & ~self.ice      # a path or a patch of sand nobody can get to is wood now
        if t['ground'][0] == 'tiles' and not exact:
            for c in comps(soil, 8):
                if F[c[:, 0], c[:, 1]].mean() > 0.85 and not self.O[c[:, 0], c[:, 1]].any():
                    for y, x in c:
                        L[0, y, x] = t['ground'][1][y % 2][x % 2]
                        if L[1, y, x] < 384: L[1, y, x] = 0
        self.L = L; self.trees(L); self.dress(L); self.foam(L); self.seal(L)
        self.out = RC.resolve(L, self.tid); return self.out

    def trees(self, L):
        if self.t['fill'] == 'cave':                                     # what still has to be shut gets a stone of the same rock
            free = self.F0 & (L[1] == 0) & (L[2] == 0)
            for y, x in np.argwhere(free): L[1, y, x] = self.t['rocks'][int((y * 7 + x * 3) % len(self.t['rocks']))]
            return
        keep = self.kept; self.kept = ~self.F0 | (self.kept & self.ks)
        busy = (L[1] >= 384) | (L[2] >= 384); self.kept = self.kept | busy
        try: super().trees(L)
        finally: self.kept = keep

    def lanes(self, b): return route.b_auto(b) != ''

    def edge_near(self, c):
        y0, x0 = c.min(0); y1, x1 = c.max(0); return y0 <= 0 or x0 <= 0 or y1 >= self.H - 1 or x1 >= self.W - 1

    def open_now(self, L):
        ts = self.ts; L2 = RC.resolve(L, self.tid); P, Q, G = (np.array(ts[k] + [0]) for k in ('passages', 'priorities', 'terrain_tags'))
        ok = np.ones((self.H, self.W), bool); done = np.zeros_like(ok)
        for z in (2, 1, 0):
            v = L2[z]; live = (v > 0) & ~done & ~np.isin(G[v], (13, 15)); bad = live & ((P[v] & 15) == 15); ok[bad] = False; done |= bad; done |= live & (Q[v] == 0)
        return ok
