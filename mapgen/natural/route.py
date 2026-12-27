"""natural/route.py - redraw a stretch of country round the things the story keeps there (design/MAP_STUDY.md).

  python3 -I natural/route.py MAP [--theme meadow] [--seed 1] [--png out.png] [--write]

The way it goes: join the ways out and everything worth walking to with bent paths; open five to a dozen tiles round them; give the
rest of the map back to wood, rock and water; keep the ground that was high high, with a cliff line that steps and turns; then tall
grass in ragged fields, one road, a few flowers. New ground is only ever taken from old ground, so nothing that was shut comes open."""
import argparse
import heapq
import math
import os
import random
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (HERE, os.path.join(HERE, 'layouts')):
    if p not in sys.path: sys.path.insert(0, p)
import rkit as K
import rcompose as RC
import passguard as PG
import render as RD
from natural import anchors, objects, recover, themes
from natural.shape import comps, dist, fbm, grow, shapes, shrink, smooth
from scipy import ndimage as ND

PAVE = re.compile(r'^(lm_(pave|low|plaza|road)|sp_|[FHNPGAZYQT]_f\d|mn_|cv_|df_slab|wr_)')
WET = re.compile(r'sea|ocean|water|pool|lake', re.I)
patch_ = lambda p: ('patch', p)
D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def dijkstra(cost, srcs, goals=None):
    """cheapest way from any source; stops at the first goal.  cost inf = shut.  -> (goal cell, path) or dist grid"""
    H, W = cost.shape; best = np.full((H, W), np.inf); prev = {}; q = []
    for y, x in srcs: best[y, x] = 0; q.append((0.0, y, x))
    heapq.heapify(q)
    while q:
        d, y, x = heapq.heappop(q)
        if d > best[y, x]: continue
        if goals is not None and goals[y, x]:
            path = [(y, x)]
            while (y, x) in prev: y, x = prev[(y, x)]; path.append((y, x))
            return path
        for dx, dy in D4:
            Y, X = y + dy, x + dx
            if 0 <= Y < H and 0 <= X < W and cost[Y, X] < np.inf:
                n = d + cost[Y, X]
                if n < best[Y, X]: best[Y, X] = n; prev[(Y, X)] = (y, x); heapq.heappush(q, (n, Y, X))
    return None if goals is not None else best


def grow_cell(m, y, x): return bool(m[max(0, y - 1):y + 2, max(0, x - 1):x + 2].any())


def st0(o, H, W):
    m = np.zeros((H, W), bool)
    for c in o.stairs: m[c] = True
    return m


DYED = {23576, 23577, 23578, 598, 607}
LANES = {'RJ DirtDark', 'RJ Dirt', 'PF Gravel Spring', 'RJ Gravel(G)', 'PF Packed Snow', 'RJ KristilineDirt', 'PF Saltmere Cobbles', 'PF Saltmere Flags'}


def b_auto(b):
    """the road autotile of every cell, if it has one"""
    out = np.full((b.H, b.W), '', object); names = b.ts['autotile_names']
    for z in (0, 1):
        for i, nm in enumerate(names):
            if nm in LANES: out[(b.L[z] // 48) == i + 1] = nm
    return out


def VOID(o): return [t for t, n in o.nm.items() if n.startswith('lm_void')]


class Route:
    def __init__(self, mid, theme='meadow', seed=1, keep=(), drop=(), **cfg):
        if theme == 'isle' and recover.Built(mid).tid == 56: cfg = dict(dict(ground=('auto', 'Sand shore', 'rejuvenation')), **cfg)
        self.mid = mid; self.b = b = recover.Built(mid); self.a = a = anchors.Anchors(mid); self.o = objects.Objects(b, a, keep, drop)
        self.H, self.W = H, W = b.H, b.W; self.seed = mid * 131 + seed; self.rng = random.Random(self.seed)
        self.t = dict(themes.THEMES[theme], **cfg); self.log = []
        have = RC.TILESETS[b.tid][1]
        if self.t['water'][2:0:-1] not in have and theme != 'isle':
            for w in (('rejuvenation', 'Still water'), ('rejuvenation', 'Sea(Grass)'), ('pf', 'Cave Pool')):
                if w in have: self.t['water'] = ('auto', w[1], w[0]); break
        need = {(v[2], v[1]) for k, v in self.t.items() if k in ('ground', 'lane', 'water', 'lava') and v and v[0] == 'auto' and (k not in ('water', 'lava') or (b.lava.any() if k == 'lava' else a.water.any()))}
        for nm in set(b.auto.reshape(-1).tolist()):
            if 'aterfall' in nm: need.add(('rejuvenation', nm[3:]))
        self.tid = b.tid
        for tid in (cfg.get('tid'), b.tid, 53, 60, 56, 52, 50, 51, 57, 61):   # the same sheet, with the running water and the roads this country needs
            if tid and need <= set(RC.TILESETS.get(tid, ('', []))[1]): self.tid = tid; break
        else: raise SystemExit('%d: no tileset has all of %s' % (mid, need))
        self.ts = RD.tilesets()[self.tid]; olds = b.ts['autotile_names']; news = self.ts['autotile_names']
        self.slot = {i: (news.index(n) if n in news else 0) for i, n in enumerate(olds)}
        self.n = lambda scale, k=0, o=2: fbm(H, W, self.seed + 977 * k, scale, o)

    # ---------------------------------------------------------------- what there is
    @staticmethod
    def top_auto(b):
        out = np.full((b.H, b.W), '', object); names = b.ts['autotile_names']
        for z in (0, 1):
            for i, nm in enumerate(names): out[(b.L[z] // 48) == i + 1] = nm
        return out

    def was(self, z, y, x):
        """a tile of the old map, in the new map's numbers"""
        t = int(self.b.L[z, y, x])
        return t if t >= 384 or t < 48 else (self.slot[t // 48 - 1] + 1) * 48 + t % 48

    def read(self):
        a, b, o = self.a, self.b, self.o; H, W = self.H, self.W
        kept = np.zeros((H, W), bool)
        for n, cs in o.keep:
            for c in cs: kept[c] = True
        self.fall = np.vectorize(lambda n: 'aterfall' in n)(b.auto)
        self.sky = ((b.L[0] == 0) & np.isin(b.L[1], (0, 505)) & (b.L[2] == 0) | np.isin(b.L[0], VOID(o)) | np.isin(b.L[1], VOID(o))) & ~a.land       # open air
        if self.t['fill'] == 'void':
            o.keep = [(n, cs) for n, cs in o.keep if 'airship' in n or not all(self.sky_near(y, x) for y, x in cs)]; kept[:] = False
            for n, cs in o.keep:
                for c in cs: kept[c] = True
        self.kept = kept; self.ks = kept & ~a.land                      # what stands and can't be walked through
        self.deck = o.deck & a.land
        # what stands in the sea stays in the sea, and a rock we drop from the middle of it leaves water
        sea = a.water | self.deck; self.awash = np.zeros((H, W), bool)
        for n, cs in o.keep:
            one = np.zeros((H, W), bool)
            for c in cs: one[c] = True
            ring = grow(one, 1) & ~one
            if (a.water & ring).sum() > 0.55 * max(1, ring.sum()): self.awash |= ND.binary_fill_holes(one) & ~a.land
        for c in comps(~a.land & ~a.water & ~self.deck, 8):
            if len(c) <= 24:
                one = np.zeros((H, W), bool); one[c[:, 0], c[:, 1]] = True; ring = grow(one, 1) & ~one
                if (sea & ring).sum() >= 0.85 * ring.sum() and not kept[c[:, 0], c[:, 1]].all(): self.awash |= one
        # foam, weed and stones drawn on the sea are sea
        wetname = np.vectorize(lambda n: bool(WET.search(n)))(b.auto) & ~a.land & ~kept & ~self.deck
        for y, x in np.argwhere(wetname & ~a.water):
            top = [int(b.L[z, y, x]) for z in (2, 1) if b.L[z, y, x] >= 384]
            if all(t in o.scenery and not objects.CLIFFY.match(o.nm.get(t, '')) and t not in o.rock or objects.NATURAL.match(o.nm.get(t, '')) for t in top): self.awash[y, x] = True
        self.ks &= ~self.awash
        # steps drawn over water are still steps
        self.wetsteps = st0(o, H, W) & a.water; a.water &= ~self.wetsteps; a.land |= self.wetsteps; a.reached |= self.wetsteps
        old = a.land & a.reached
        # little closed specks inside open ground (rocks, posts we don't keep) may open: nothing leads through them
        can = old.copy()
        wall = np.isin(b.L[1], list(o.rock)) | np.isin(b.L[2], list(o.rock)) | np.vectorize(lambda t: bool(objects.CLIFFY.match(o.nm.get(int(t), '')) and not objects.FLOOR.search(o.nm.get(int(t), ''))))(b.L[1])
        for c in comps(~old & ~a.water & ~b.lava, 8):
            if len(c) <= 14 and not wall[c[:, 0], c[:, 1]].any() and c[:, 0].min() > 0 and c[:, 1].min() > 0 and c[:, 0].max() < H - 1 and c[:, 1].max() < W - 1: can[c[:, 0], c[:, 1]] = True
        can &= ~self.ks
        can &= ~(a.partial & ~st0(o, H, W) & ~self.deck & ~a.must)
        for x0, y0, x1, y1 in self.t.get('join', ()):                    # ground we've decided to open: a pocket the old map had shut off by mistake
            can[y0:y1 + 1, x0:x1 + 1] |= ~self.ks[y0:y1 + 1, x0:x1 + 1] & ~a.water[y0:y1 + 1, x0:x1 + 1]; a.reached[y0:y1 + 1, x0:x1 + 1] = True; a.partial[y0:y1 + 1, x0:x1 + 1] = False
        # sand by the sea, and ice you can walk on, stay where they are
        self.keepauto = np.vectorize(lambda n: n in ('RJ Sand shore', 'RJ Sand shore_2', 'PF Frozen Pond'))(self.top_auto(b)) & can & ~self.deck & (self.t['fill'] != 'mesa')
        self.pit = np.zeros((H, W), bool)
        if self.t['fill'] == 'cave':                                     # a hole in the floor stays a hole
            p = np.vectorize(lambda t: o.nm.get(int(t), '').startswith('cv_pit'))(b.L[0]) & ~a.land & ~kept
            for c in comps(p, 8):
                y0, x0 = c.min(0); y1, x1 = c.max(0)
                if len(c) >= 4 and y0 > 0 and x0 > 0 and y1 < H - 1 and x1 < W - 1: self.pit[c[:, 0], c[:, 1]] = True
            for y, x in np.argwhere(self.pit):                           # the old face hung over its first rows
                for k in (1, 2):
                    if y - k >= 0 and not a.land[y - k, x] and not a.water[y - k, x] and not kept[y - k, x] and not self.pit[y - k, x] and any(b.L[z, y - k, x] in o.rock for z in (1, 2)) and k < 3 and a.land[max(0, y - 4):y, x].any(): self.pit[y - k, x] = True
        can &= ~self.pit
        # the edge of the map is open where there's a way out on it, or another map beside it, and nowhere else
        way = np.zeros((H, W), bool); brim = np.zeros((H, W), bool)
        for e in a.m.events.values():
            if a.kind[e.id] in ('warp', 'trigger', 'other'): way[e.y, e.x] = True
        for x, y in a.seeds: way[y, x] = True
        for d, s_ in (('N', (0, slice(None))), ('S', (H - 1, slice(None))), ('W', (slice(None), 0)), ('E', (slice(None), W - 1))):
            if d not in a.sides: brim[s_] |= can[s_] & ~way[s_]
        self.brim = brim
        self.old, self.can = old, can
        self.must = a.must & can
        for x0, y0, x1, y1 in self.t.get('walk', ()): self.must[y0:y1 + 1, x0:x1 + 1] |= can[y0:y1 + 1, x0:x1 + 1]       # ground that has to stay open
        st = np.zeros((H, W), bool)
        for c in o.stairs: st[c] = True
        self.st_old = st & can
        self.rim = a.partial & old & ~can                                # edges you can cross one way only
        # rooms with a proof, and anything we've been told not to touch, stay exactly as they are
        self.ice = np.zeros((H, W), bool)
        for x, y in anchors.reach().puzzle_cells().get(self.mid, ()):
            if 0 <= x < W and 0 <= y < H: self.ice[y, x] = True
        rooms = np.zeros((H, W), bool)
        for x0, y0, x1, y1 in anchors.road_rooms().get(self.mid, ()): rooms[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True
        if self.ice.any(): self.ice = grow(self.ice & ~rooms, 1)
        self.ice |= rooms
        for x0, y0, x1, y1 in self.t.get('freeze', ()): self.ice[y0:y1 + 1, x0:x1 + 1] = True
        self.icy = self.ice & a.land & a.reached; self.can |= self.icy & ~self.ks; self.must |= self.icy & ~self.ks & ~st
        # the paving in front of a building belongs to it
        nm = objects.names(b.tid)[0]; self.court = np.zeros((H, W), bool); big = np.zeros((H, W), bool)
        for n, cs in o.keep:
            if n in K.STAMPS and len(cs) >= 24 and 'door' in K.STAMPS[n]:
                for c in cs: big[c] = True
        if big.any():
            pave = (b.L[0] >= 384) & ~np.isin(b.L[0], [t for r in K.SH_GRASS for t in r]) & np.vectorize(lambda t: bool(PAVE.match(nm.get(int(t), ''))))(b.L[0])
            for c in comps(pave, 4):
                one = np.zeros((H, W), bool); one[c[:, 0], c[:, 1]] = True
                if len(c) <= self.t.get('court', 420) and (grow(one, 1) & big).any(): self.court |= one
            self.court &= can
        if self.t.get('turf'): pass
        elif self.t.get('follow') or self.t.get('beach'): self.court |= self.keepauto
        else: self.court |= self.keepauto & (self.top_auto(b) == 'PF Frozen Pond')
        sun = np.vectorize(lambda t: nm.get(int(t), '').startswith(('lm_sun', 'lm_inlay')))(b.L[0]); self.court |= sun & can
        for x0, y0, x1, y1 in self.t.get('plaza', ()):                    # and so does a drawing on the ground
            q = np.zeros((H, W), bool); q[y0:y1 + 1, x0:x1 + 1] = True; self.court |= q & can & (b.L[0] >= 384) & ~np.isin(b.L[0], [t for r in K.SH_GRASS for t in r]) & ((b.L[1] == 0) | (b.L[1] >= 384))

    def sky_near(self, y, x):
        n = self.sky[max(0, y - 2):y + 3, max(0, x - 2):x + 3]; return n.mean() > 0.45

    def heights(self):
        """what was up a flight of steps stays up it"""
        H, W = self.H, self.W
        for c in comps(self.st_old):                                      # a flight is a block, whatever its corners are drawn with
            y0, x0 = c.min(0); y1, x1 = c.max(0)
            if (y1 - y0 + 1) * (x1 - x0 + 1) <= len(c) * 1.7: self.st_old[y0:y1 + 1, x0:x1 + 1] |= self.can[y0:y1 + 1, x0:x1 + 1]
        gs = []; self.st_old &= ~self.ice
        for fall, src in ((0, self.st_old), (1, self.fall & ~self.ice)):
            for c in comps(src):
                y0, x0 = (int(v) for v in c.min(0)); y1, x1 = (int(v) for v in c.max(0)); gs.append([x0, y0, x1, y1, 0, 0, fall])
        everything = len(gs); wet = self.a.water | self.b.lava; lonely = []
        while True:                                                      # a flight that joins level ground, or tells a different story from the others, isn't one
            busy = np.zeros((H, W), bool)
            for g in gs: busy[g[1]:g[3] + 1, g[0]:g[2] + 1] = True
            on = self.st_old & busy | self.fall & busy
            lab, n = ND.label(((self.can & ~on) | (wet & ~on)) & ~self.ice); hts = {}; nb = {}; out = None
            for g in gs:
                x0, y0, x1, y1 = g[:4]; xm = (x0 + x1) // 2; far = 4 if g[6] else 1
                g[4] = int(next((lab[y0 - k, xm] for k in range(1, far + 1) if y0 - k >= 0 and lab[y0 - k, xm]), 0)); g[5] = int(next((lab[y1 + k, xm] for k in range(1, far + 1) if y1 + k < H and lab[y1 + k, xm]), 0))
            keep_ = [g for g in gs if g[4] and g[5] and g[4] != g[5]]
            if len(keep_) < len(gs): lonely += [g for g in gs if g[6] and g not in keep_]; gs = keep_; continue
            for g in gs: nb.setdefault(g[4], []).append((g[5], -1, g)); nb.setdefault(g[5], []).append((g[4], 1, g))
            for r in nb:
                if r in hts: continue
                hts[r] = 0; q = [r]
                while q and out is None:
                    k = q.pop(0)
                    for j, s_, g in nb[k]:
                        if j not in hts: hts[j] = hts[k] + s_; q.append(j)
                        elif hts[j] != hts[k] + s_: out = g; break
                if out is not None: break
            if out is None: break
            gs.remove(out)
            if out[6]: lonely.append(out)
        find = lambda i: i
        real = gs
        if hts:
            lo = min(hts.values()); hts = {k: v - lo for k, v in hts.items()}
        self.h_open = np.full((H, W), -1)
        for y, x in np.argwhere(lab > 0): self.h_open[y, x] = hts.get(int(lab[y, x]), 0)
        if self.ice.any() and (self.h_open >= 0).any():                  # untouched ground takes the level of what's round it
            _d, (iy, ix) = ND.distance_transform_edt(self.h_open < 0, return_indices=True); q = self.ice & (self.h_open < 0); self.h_open[q] = self.h_open[iy, ix][q]
        self.steps = [(g[0], g[1], g[2] - g[0] + 1, g[3] - g[1] + 1, hts[g[4]], hts[g[5]]) for g in real if not g[6]]
        self.falls = [(g[0], g[1], g[2] - g[0] + 1, g[3] - g[1] + 1, hts[g[4]], hts[g[5]]) for g in real if g[6]]
        # a fall whose top and foot turn out to be on one level comes out of a bluff of its own
        self.bluff = np.zeros((H, W), bool); self.crags = []
        for x0, y0, x1, y1, u, d, _f in lonely:
            a0, a1, b0 = max(0, x0 - 3), min(W - 1, x1 + 3), max(0, y0 - 5)
            foot = next((hts.get(int(lab[y1 + k, (x0 + x1) // 2]), 0) for k in range(1, 5) if y1 + k < H and lab[y1 + k, (x0 + x1) // 2]), 0)
            if self.must[b0:y1 + 1, a0:a1 + 1].any() or self.ks[b0:y1 + 1, a0:a1 + 1].any() or y0 < 2: continue
            self.crags.append((x0, y0, x1 - x0 + 1, y1 - y0 + 1, foot + 1, foot)); self.bluff[b0:y1 + 1, a0:a1 + 1] = True
        self.fl = np.zeros((H, W), bool); self.falls += self.crags
        for x, y, w, n_, hu, hd in self.falls: self.fl[y:y + n_, x:x + w] = True
        self.can &= ~self.bluff
        self.st = np.zeros((H, W), bool)
        for x, y, w, n_, hu, hd in self.steps:
            self.st[y:y + n_, x:x + w] = True
        self.st &= self.st_old
        for y, x in np.argwhere(self.st_old & ~self.st):                 # steps that led nowhere in particular: level ground
            near = [self.h_open[Y, X] for Y in range(max(0, y - 4), min(H, y + 5)) for X in range(max(0, x - 1), min(W, x + 2)) if self.h_open[Y, X] >= 0 and not self.st_old[Y, X]]
            self.h_open[y, x] = near[0] if near else 0
        R = len(K.KITS[self.t['kit']]['rows'])                            # a short flight still needs the whole face beside it
        self.cuts = [(x, y, w, n_, hu, hd) if n_ >= R else (x, y + n_ - R, w, R, hu, hd) for x, y, w, n_, hu, hd in self.steps] + self.falls
        self.log.append('steps %d and falls %d kept, %d levelled; heights %s' % (len(self.steps), len(self.falls), everything - len(real), sorted(set(hts.values()))))

    # ---------------------------------------------------------------- where you walk
    def network(self):
        a = self.a; H, W = self.H, self.W
        n = self.n(9, 1); near = ND.distance_transform_edt(np.pad(self.can, 1))[1:-1, 1:-1]
        cost = np.where(self.can, 1 + 3.2 * n + np.where(near < 3, (3 - near) * 0.9, 0), np.inf)
        self.oldlane = np.vectorize(lambda n: n in LANES)(b_auto(self.b)) & self.can
        if self.t.get('follow'): cost = np.where(self.oldlane & self.can, 0.5, cost)
        if self.pit.any(): cost = np.where(grow(self.pit, 1) & self.can, cost + 14, cost)
        cost[self.st] = 0.6; cost[self.deck & self.can] = 0.6
        cost[self.brim] += 60
        surf = a.water & a.reached; cost[surf & ~self.can] = 900.0                # you only swim where there is no dry way
        self.cost = cost
        term = []
        for x, y in a.exits:
            c = self.snap(x, y)
            if c is not None and c not in term: term.append(c)
        if not term and a.start: term = [self.snap(*a.start[0])]
        net = np.zeros((H, W), bool); main, side = [], []
        if not term: raise SystemExit('%d: nowhere to start' % self.mid)
        net[term[0]] = True; todo = np.zeros((H, W), bool)
        for c in term[1:]: todo[c] = True
        c2 = cost.copy()
        while todo.any():
            p = dijkstra(c2, np.argwhere(net), todo)
            if p is None:                                                # over a rim or down a ledge, then
                self.net = net; p = self.over_rim(np.argwhere(net), todo, net, (c2, cost))
            if p is None:                                                # a part you only get to through a building or a cave
                c = tuple(int(v) for v in np.argwhere(todo)[0]); net[c] = True; todo[c] = False; main.append([c]); self.log.append('its own piece from %d,%d' % c[::-1]); continue
            for q in p: net[q] = True; c2[q] = min(c2[q], 0.12)
            main.append(p[::-1]); todo[p[0]] = False
        self.main = main
        # then everything else that's worth walking to, nearest first
        todo = np.zeros((H, W), bool)
        for x, y, w in a.nodes:
            c = self.snap(x, y)
            if c is not None and not net[c]: todo[c] = True
        for e in a.m.events.values():                                    # and what's out on the water
            if a.water[e.y, e.x] and a.reached[e.y, e.x] and not self.can[e.y, e.x]: todo[e.y, e.x] = True
        while todo.any():
            p = dijkstra(c2, np.argwhere(net), todo)
            if p is None: break
            for q in p: net[q] = True; c2[q] = min(c2[q], 0.12)
            side.append(p[::-1]); todo[p[0]] = False
        lost = self.must & ~net                                          # and any cell a scene needs
        c3 = c2.copy(); c3[self.must] = np.minimum(c3[self.must], 0.2)
        while True:
            reach_ = self.flood(net | self.must, np.argwhere(net)); lost = self.must & ~reach_ & a.reached
            for (x, y), nb in a.beside:                                  # and somewhere to stand by everything you can use
                if not any(reach_[Y, X] for X, Y in nb):
                    for X, Y in nb: lost[Y, X] |= self.can[Y, X] | self.rim[Y, X]
            if not lost.any(): break
            p = dijkstra(c3, np.argwhere(reach_), lost)
            if p is None: p = self.over_rim(np.argwhere(reach_), lost, net, (c3, c2, cost), reach_)     # that stretch stays as it was
            if p is None:                                                # a piece of its own, reached by a door or a warp
                y, x = np.argwhere(lost)[0]; p = [(int(y), int(x))]; self.log.append('a separate piece at %d,%d' % (x, y))
            for q in p: net[q] = True
            side.append(p[::-1])
        for c in comps(self.can & ~self.st & ~self.ice):                  # one stretch of ground, one level
            v = self.h_open[c[:, 0], c[:, 1]]; v = v[v >= 0]
            if len(v) and (v != v[0]).any(): self.h_open[c[:, 0], c[:, 1]] = np.bincount(v).argmax()
        self.side = side; self.net = net; shut = self.brim & ~net; self.can &= ~shut; self.must &= ~shut
        for c in comps(self.pit, 8):                                     # a hole there's no room to walk round
            one = np.zeros((H, W), bool); one[c[:, 0], c[:, 1]] = True
            if (grow(one, 1) & (net | self.must)).any(): self.pit[one] = False
        for (x, y), nb in a.beside:                                      # room beside things, where it's all one level
            for X, Y in nb:
                if self.can[Y, X] and any(self.net[Y2, X2] and self.h_open[Y2, X2] == self.h_open[Y, X] for X2, Y2 in nb): self.must[Y, X] = True

    def unrim(self, c, net):
        """open an edge cell from its own side only"""
        y, x = c; V = self.a.V; self.can[y, x] = True
        for (dx, dy), bit in (((0, 1), 1), ((-1, 0), 2), ((1, 0), 4), ((0, -1), 8)):
            Y, X = y + dy, x + dx
            if not (0 <= Y < self.H and 0 <= X < self.W): continue
            if V.layers_ok(x, y, bit):
                if self.h_open[Y, X] >= 0 and self.h_open[y, x] < 0: self.h_open[y, x] = self.h_open[Y, X]
                elif self.can[Y, X] and self.h_open[Y, X] >= 0 and self.h_open[Y, X] != self.h_open[y, x]:
                    if net[Y, X] or self.must[Y, X]: self.ice[y, x] = True
                    else: self.can[Y, X] = False
            elif self.can[Y, X]:
                if net[Y, X] or self.must[Y, X]: self.ice[y, x] = True
                else: self.can[Y, X] = False
        if self.h_open[y, x] < 0: self.h_open[y, x] = 0

    def over_rim(self, srcs, goals, net, costs, home=None):
        """a way there (and back, if there is one) across edges you can only cross one way, which stay as they were"""
        p = self.legal_way(srcs, goals)
        if not p:                                                        # or only from there to here
            home_ = np.zeros_like(net); home_[tuple(np.array(srcs).T)] = True; p = (self.legal_way(np.argwhere(goals), home_) or [])[::-1]
        if not p: return None
        self.log.append('kept a rim or a ledge for %s' % str((int(p[0][1]), int(p[0][0]))))
        if home is None: home = np.zeros_like(net); home[tuple(np.array(srcs).T)] = True
        back = self.legal_way([p[0]], home) or []; lev = self.h_open[p[-1]]; far = self.flood(self.can, [p[0]])
        if not far[p[-1]] and lev >= 0 and not (far & self.st).any(): self.h_open[far] = lev
        for way in (p, back):
            for u, v in zip(way, way[1:] + way[-1:]):
                m = ((u[0] + v[0]) // 2, (u[1] + v[1]) // 2)
                if abs(u[0] - v[0]) + abs(u[1] - v[1]) == 2: self.ice[m] = True
                if self.rim[u] and not self.can[u]: self.unrim(u, net)
                elif not self.can[u]: self.ice[u] = True; continue
                for k in costs: k[u] = 1
        return p + back

    def legal_way(self, srcs, goals):
        """a way on foot by the old map's own rules, over its rims if need be"""
        from collections import deque
        lift = self.a.reached & ~self.a.land & ~self.a.water & ~self.ks   # a bridge that an event lets down
        V = self.a.V; prev = {}; q = deque((int(x), int(y)) for y, x in srcs); seen = set(q)
        while q:
            c = q.popleft()
            if goals[c[1], c[0]]:
                out = [(c[1], c[0])]
                while c in prev: c = prev[c]; out.append((c[1], c[0]))
                return out
            for n in V.steps(*c):
                if n not in seen and (self.can[n[1], n[0]] or self.rim[n[1], n[0]] or lift[n[1], n[0]]): seen.add(n); prev[n] = c; q.append(n)

    def flood(self, m, srcs):
        lab, n = ND.label(m); out = np.zeros_like(m); ids = {int(lab[y, x]) for y, x in srcs} - {0}
        return np.isin(lab, list(ids)) if ids else out

    def snap(self, x, y, r=3):
        for d in range(r + 1):
            c = [(abs(X - x) + abs(Y - y), Y, X) for Y in range(y - d, y + d + 1) for X in range(x - d, x + d + 1) if 0 <= Y < self.H and 0 <= X < self.W and self.can[Y, X] and max(abs(X - x), abs(Y - y)) == d]
            if c: return min(c)[1:]
        return None

    def open_up(self):
        H, W = self.H, self.W; t = self.t; rng = self.rng; k = t['open']
        n = self.n(6, 2); O = np.zeros((H, W), bool); land = self.can & ~(self.liquid & ~self.deck)
        mm = np.zeros((H, W), bool); sm = np.zeros((H, W), bool)
        for p in self.main:
            for c in p: mm[c] = True
        for p in self.side:
            for c in p: sm[c] = True
        dm, ds = dist(mm), dist(sm)
        O |= dm <= (2.2 + 2.6 * n) * k
        O |= ds <= (1.3 + 1.9 * n) * k
        nd = np.zeros((H, W), bool)
        for x, y, w in self.a.nodes: nd[y, x] = True
        O |= dist(nd) <= (1.5 + 1.6 * self.n(4, 3)) * k
        for x0, y0, x1, y1 in self.t.get('clear', ()): O[y0:y1 + 1, x0:x1 + 1] = True
        self.brink = grow(self.pit, 1) & ~self.pit & ~self.must & ~self.net; O &= ~self.brink
        O |= self.must | self.court
        front = grow(self.ks & ~self.sky, 1) & self.can; rail = np.zeros((H, W), bool)
        for n_, cs in self.o.keep:
            if n_ == 'clump' and len(cs) >= 12:
                for c in cs: rail[c] = True
        front |= grow(rail & self.a.land, 1) & self.can; O |= front                  # room to walk round what's kept
        # pockets off the path for the grass to stand in
        self.pockets = np.zeros((H, W), bool); path = [c for p in self.main + self.side for c in p]
        want = int((self.b.tag == 2).sum() * 0.75 * t['grass']); got = 0; tries = 0
        while got < want and tries < 260 and path:
            tries += 1; y, x = rng.choice(path); ang = rng.uniform(0, 6.283); r = rng.uniform(3, 6.5); cy, cx = y + math.sin(ang) * r, x + math.cos(ang) * r * 1.2
            rx, ry = rng.uniform(3.2, 6.2), rng.uniform(2.2, 4.2)
            yy, xx = np.mgrid[0:H, 0:W]; e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 + 1.1 * (self.n(3.5, 4 + tries % 5) - 0.5)
            m = (e < 1) & land & ~self.st & (self.h_open == self.h_open[y, x])
            if m.sum() < 14: continue
            add = m & ~self.pockets; got += add.sum(); self.pockets |= m; O |= m
        O &= land
        # shut the slivers, open the specks
        O = smooth(O, 2, keep=self.must | self.net | front, allow=land)
        shut = ~O
        for c in comps(shut & land, 4):
            if len(c) < 10 and not (~O & ~land)[max(0, c[:, 0].min() - 1):c[:, 0].max() + 2, max(0, c[:, 1].min() - 1):c[:, 1].max() + 2].any(): O[c[:, 0], c[:, 1]] = True
        O = self.flood(O & ~self.brink, np.argwhere(self.net))
        self.O = O

    # ---------------------------------------------------------------- water, and high ground
    def waters(self):
        """ponds and rivers where they were, with a bank that wanders; a river stays whole and its bridges stay over it"""
        a, b = self.a, self.b; H, W = self.H, self.W
        nd = np.zeros((H, W), bool)
        for x, y, w in a.nodes: nd[y, x] = True
        foot = self.net & self.can & ~self.deck
        dry = self.must | grow(foot, 1) | grow(nd, 1) | self.ks | grow(self.st, 1)
        spill = ND.binary_dilation(self.fl, np.ones((7, 1), bool)) & ~self.must; self.spill = spill; out = []
        self.gap = np.zeros((H, W), bool)                                # the lake runs right up to the drop, and the pool right up to its foot
        for x, y, w, n_, hu, hd in self.falls:
            for rng_ in (range(y - 1, max(-1, y - 5), -1), range(y + n_, min(H, y + n_ + 4))):
                run = []
                for Y in rng_:
                    if a.water[Y, x + w // 2]: self.gap[run, x:x + w] = True if run else False; break
                    run.append(Y)
        self.gap &= ~a.water & ~self.must & ~self.ks
        for src, k in (((a.water | self.awash) & ~b.lava, 5), (b.lava, 6)):
            m = np.zeros((H, W), bool)
            for c in comps(src | (self.deck & grow(src, 2)), 8):
                if len(c) < 6: continue
                one = np.zeros((H, W), bool); one[c[:, 0], c[:, 1]] = True
                ins = ND.distance_transform_edt(np.pad(one, 1, mode='edge'))[1:-1, 1:-1]; fat = ins.max()
                span = max(np.ptp(c[:, 0]), np.ptp(c[:, 1])) + 1; river = span > 6 * fat
                sig = max(0.8, min(3.0, fat * 0.45)) if not river else 0.8       # a blurred copy: square corners go first
                sd = np.where(one | (dist(one) < 7), (0.5 - ND.gaussian_filter(one.astype(float), sig, mode='nearest')) * 2.5 * sig, 9.0)
                amp = (1.5 if river else min(3.4, 1.0 + fat * 0.42)) * self.t.get('bank', 1.0)
                new = sd + (self.n(6 if fat > 3 else 4.5, k) - 0.46) * 2 * amp < 0
                core = one & (ins >= (max(1.0, min(fat * 0.55, 2.0)) if river else max(1.4, fat * 0.55)))
                may = (self.can & ~dry) | (one & ~self.ks); hold = one & (self.deck | (self.net & src) | core | spill | self.awash)
                if self.t.get('follow'): one &= ND.binary_opening(np.pad(one, 2, mode='edge'), np.ones((2, 2), bool))[2:-2, 2:-2] | self.deck | grow(self.fl, 1); m |= (one & ~self.ks & ~(self.must & a.land)) | (one & self.deck); continue
                new = smooth((new & may) | hold, 2, keep=hold, allow=may)
                new = (ND.binary_opening(new, np.ones((3, 3) if fat > 3 else (2, 2), bool)) | hold)
                if len(c) <= 90 and not river and not (one & (self.deck | (self.net & src) | self.awash)).any() and not self.t.get('follow'):       # a small pool: an egg with a wobble in it, not a box
                    y0, x0 = c.min(0); y1, x1 = c.max(0); ry, rx = (y1 - y0 + 1) / 2 + 0.75, (x1 - x0 + 1) / 2 + 0.75; yy, xx = np.mgrid[0:H, 0:W]
                    e = ((yy - (y0 + y1) / 2) / ry) ** 2 + ((xx - (x0 + x1) / 2) / rx) ** 2 + 0.9 * (self.n(3, k + 40) - 0.5)
                    egg = ND.binary_opening((e < 1.0) & (may | hold & ~core), np.ones((2, 2), bool)) | (one & spill)
                    lab, n_ = ND.label(egg)
                    if n_ > 1: egg = lab == 1 + np.argmax([(lab == i + 1).sum() for i in range(n_)])
                    if egg.sum() >= max(6, 0.5 * len(c)): new = egg
                if new.sum() < max(9, 0.45 * len(c)) and len(c) >= 9: new = one & ~self.ks & ~(self.must & a.land)
                m |= new
            m |= (self.deck & grow(src, 2)) | (self.gap if k == 5 else False)
            for c in comps(m, 4):
                if len(c) < 9 and not (self.deck | (self.net & src))[c[:, 0], c[:, 1]].any(): m[c[:, 0], c[:, 1]] = False
            out.append(m)
        for x, y, w, n_, hu, hd in self.crags:                           # a spring at the top of a bluff
            b0, a0, a1 = max(0, y - 5), max(0, x - 3), min(W, x + w + 3); out[0][b0:y + n_, a0:x] = False; out[0][b0:y + n_, x + w:a1] = False; out[0][b0:max(0, y - 2), a0:a1] = False
            out[0][max(0, y - 2):y, x:x + w] = True; self.gap[max(0, y - 2):y, x:x + w] = True; self.h_open[max(0, y - 2):y, x:x + w] = hu
        self.wet, self.hot = out[0], out[1] & ~out[0]; self.liquid = self.wet | self.hot
        # a bridge is as long as its river: planks on dry land become road
        q = (self.liquid & ~self.deck) | self.sky | (self.top_auto(b) == 'PF Frozen Pond')
        for c in comps(self.deck, 4):
            ys, xs = c[:, 0], c[:, 1]; one = np.zeros((H, W), bool); one[ys, xs] = True
            side = grow(one, 1, 4) & q
            if not side.any(): self.deck[ys, xs] = False; self.wet[ys, xs] = False; self.hot[ys, xs] = False; continue
            sy, sx = np.argwhere(side).T; upright = np.ptp(ys) >= np.ptp(xs)
            if upright: far = one & ((np.mgrid[0:H, 0:W][0] < sy.min() - 1) | (np.mgrid[0:H, 0:W][0] > sy.max() + 1))
            else: far = one & ((np.mgrid[0:H, 0:W][1] < sx.min() - 1) | (np.mgrid[0:H, 0:W][1] > sx.max() + 1))
            self.deck &= ~far; self.wet &= ~far; self.hot &= ~far
        self.liquid = self.wet | self.hot

    def shore(self):
        """a bank you can see the water from"""
        q = self.liquid & ~self.deck
        self.O |= self.can & ~q & (dist(q) <= 1.6) & (dist(self.O) <= 2.3); self.O &= ~q
        B = ~self.O & self.can & ~q & ~self.ks                            # no wood thinner than two trees where there's room to do without
        fat = ND.binary_opening(np.pad(~self.O, 2, constant_values=True), np.ones((4, 4), bool))[2:-2, 2:-2]
        self.O |= B & ~fat
        for c in comps(~self.O & ~self.liquid & ~self.ks & ~self.deck & ~self.sky, 8):
            if len(c) <= 12:
                one = np.zeros_like(self.O); one[c[:, 0], c[:, 1]] = True; ring = grow(one, 1) & ~one
                if (self.wet | self.deck)[ring].mean() > 0.9: self.wet |= one; self.awash |= one
        self.liquid = self.wet | self.hot
        if self.t['fill'] == 'cave':                                     # a pool shut up in the rock where nobody would ever see it
            for c in comps(self.liquid & ~self.deck, 8):
                one = np.zeros_like(self.O); one[c[:, 0], c[:, 1]] = True
                if not (grow(one, 2) & (self.O | self.deck | self.net)).any(): self.wet &= ~one; self.hot &= ~one; self.liquid &= ~one
        for c in comps(~self.O & ~q & ~self.ks, 8):
            if len(c) < 20 and self.can[c[:, 0], c[:, 1]].all(): self.O[c[:, 0], c[:, 1]] = True

    def ledges(self, L):
        """a ledge you hop down stays wherever there's still ground above it and below it"""
        for y, x in np.argwhere(self.a.ledge):
            if 0 < y < self.H - 1 and self.O[y - 1, x] and self.O[y + 1, x] and not self.O[y, x]:
                for z in (1, 2): L[z, y, x] = self.b.L[z, y, x]
                self.hop[y, x] = True

    def island(self):
        """a map in the open air: each piece of ground gets a ragged rim, and everything past it is sky"""
        H, W = self.H, self.W; self.isle = np.ones((H, W), bool)
        if self.t['fill'] != 'void': return
        near = dist(self.O | self.liquid); hang = self.ks & np.isin(np.arange(H * W).reshape(H, W), [y * W + x for n, cs in self.o.keep if 'airship' in n for y, x in cs]); self.hang = hang
        K_ = (self.can | self.liquid | self.st) & (near < 1.5 + 4.0 * self.n(6, 71)) | self.O | self.st | self.ks & ~self.sky & ~hang
        up = np.zeros((H, W), bool); dn = np.zeros((H, W), bool)           # the wall between two terraces is part of the hill
        for k in range(1, 7): up[k:] |= self.O[:-k]; dn[:-k] |= self.O[k:]
        K_ |= up & dn & ~self.sky & ~self.deck & ~hang
        K_ = smooth(K_, 2, keep=self.O | self.st | self.liquid, allow=self.can); K_ &= ~self.deck
        for c in comps(K_ & ~self.O):                                     # a sliver by the rim is just ground
            if len(c) < 12: 
                one = c[self.can[c[:, 0], c[:, 1]]]; self.O[one[:, 0], one[:, 1]] = True
        side = grow(self.deck, 1) & ~K_ & ~self.can
        self.isle = ((grow(K_, 1) & ~side & ~self.deck) | K_) & ~hang

    def part_levels(self):
        """between high ground you walk on and low ground you walk on there has to be room for the rock face"""
        H, W = self.H, self.W; R = len(K.KITS[self.t['kit']]['rows']); O = self.O; h = self.h_open
        hold = self.must | self.net | self.st | self.court; bad = set()
        inst = np.zeros((H, W), bool)
        for x, y, w, n_, hu, hd in self.cuts: inst[max(0, y - 1):y + n_ + 1, x:x + w] = True
        for y, x in np.argwhere(O & (h > (h[O].min() if O.any() else 0))):
            for dy in range(-1, R + 1):
                for dx in (-1, 0, 1):
                    Y, X = y + dy, x + dx
                    if not (0 <= Y < H and 0 <= X < W) or self.st_old[y, x] or not O[Y, X] or self.st_old[Y, X] or h[Y, X] >= h[y, x] or (inst[y, x] and inst[Y, X]): continue
                    if not hold[y, x]: O[y, x] = False
                    elif not hold[Y, X]: O[Y, X] = False
                    else: bad.add((int(x), int(y), int(X), int(Y)))
                    if not O[y, x]: break
                if not O[y, x]: break
        if bad: self.log.append('no room for the face: %s' % sorted(bad)[:4])

    def terraces(self):
        """a height for every cell; the line between two levels wanders through the ground nobody walks on"""
        H, W = self.H, self.W; O = self.O; R = len(K.KITS[self.t['kit']]['rows']); self.R = R
        liquid = self.wet | self.hot
        # water lies level with the bank it lay beside
        old = self.h_open.copy(); known = (self.a.water | self.b.lava | self.gap) & ~self.fall & (old >= 0)
        if known.any():
            _d, (iy, ix) = ND.distance_transform_edt(~known, return_indices=True); q = liquid & ~self.deck & ~known; self.h_open[q] = old[iy, ix][q]
        O = (O | (liquid & ~self.fl)) & ~self.ice; ho = np.where(O | self.st, self.h_open, -1)
        lv = sorted(set(ho[O].tolist())) or [0]
        n = self.n(7, 7); ds = []
        for h in lv:
            m = O & (self.h_open == h); ds.append(dist(m) + (self.n(7, 8 + h) - 0.5) * 3.5)
        ht = np.array(lv)[np.argmin(np.stack(ds), 0)] if len(lv) > 1 else np.full((H, W), lv[0])
        for x, y, w, n_, hu, hd in self.crags: ht[max(0, y - 5):y + 1, max(0, x - 3):min(W, x + w + 3)] = hu
        ht[O] = self.h_open[O]; free = ~O & ~self.st & ~self.fl
        # beside a flight of steps the edge sits where the steps begin
        pin = np.zeros((H, W), bool)
        for x, y, w, n_, hu, hd in self.cuts:
            for X in range(max(0, x - 2), min(W, x + w + 2)):
                for Y in range(max(0, y - 2), min(H, y + max(n_, R) + 1)):
                    v = hu if Y <= y else hd
                    if x <= X < x + w or free[Y, X]: ht[Y, X] = v; pin[Y, X] = True
        ht = self.legal(ht, free, pin)
        # high ground out in the wood: rock shelves with trees on top
        deep = ND.distance_transform_edt(free & ~liquid & ~self.kept & ~grow(self.st, 4))
        nm = self.n(13, 21, 1); base = ht.copy(); top = max(lv)
        shelf = (deep > 2.6 + 2.2 * self.n(5, 22)) & (nm > 1 - self.t['massif'])
        shelf = self.block(shelf & (dist(ht != ND.uniform_filter(ht.astype(float), 3)) > 3), 6); two = self.block((nm > 1.1 - self.t['massif']) & shrink(shelf, 5), 6)
        for m in (shelf, two):
            for c in comps(m):
                if len(c) < (60 if c[:, 0].min() == 0 or c[:, 1].min() == 0 or c[:, 0].max() == H - 1 or c[:, 1].max() == W - 1 else 120): m[c[:, 0], c[:, 1]] = False
        if self.t['fill'] == 'cave':
            top = top + 1; self.top = top; q = free & ~liquid & ~self.kept & ~self.gap & ~self.pit & ~self.brink; m = self.block(q, 3, True) & q
            for c in comps(m):
                if len(c) < 12 and c[:, 0].min() > 0 and c[:, 1].min() > 0 and c[:, 0].max() < H - 1 and c[:, 1].max() < W - 1: m[c[:, 0], c[:, 1]] = False
            hole = lambda g: np.where(self.pit, g.min() - 1, g) if self.pit.any() else g
            ht = hole(self.legal(np.where(m, top, base), free & ~self.pit, (pin & ~m) | self.brink)); self.ht = ht
            for _ in range(2):                                           # what's too thin to be wall is floor, or a stone
                c = self.cliff_cells(); rest = free & ~c & ~liquid & (ht < top) & ~self.kept & ~self.pit
                self.O |= rest & self.can & ~self.ks
            return
        if self.t['fill'] == 'mesa': shelf, two = self.mesa(free, base, pin)
        if self.t['fill'] == 'void':
            air = ~self.isle & ~self.deck; low = grow(self.deck, 1) & ~self.isle & ~self.deck
            self.ht = np.where(air, -1, self.legal(np.where(air, 0, base + 2), free | air, pin)); self.ht = np.where(self.deck, np.where(True, base + 2, 0), self.ht); return
        ht = self.legal(base + shelf + two, free, pin)
        for up in (True, False):                                         # no lumps and no dents of a few tiles
            for h in range(int(ht.min()) + 1, int(ht.max()) + 1):
                for c in comps((ht >= h) if up else (ht < h), 4):
                    if len(c) < 12 and free[c[:, 0], c[:, 1]].all() and not pin[c[:, 0], c[:, 1]].any() and c.min() > 0 and c[:, 0].max() < H - 1 and c[:, 1].max() < W - 1: ht[c[:, 0], c[:, 1]] = h - 1 if up else h
        self.ht = ht
        if self.t['fill'] == 'mesa':                                     # odd corners too thin for rock go back to being ground
            c = self.cliff_cells(); rest = free & ~c & ~liquid & (ht == base)
            self.O |= rest & self.can & ~self.ks

    def mesa(self, free, base, pin):
        """dry country: everything nobody walks on is rock, stepping up the further back it goes"""
        q = free & ~self.liquid & ~self.kept & ~self.gap; H, W = self.H, self.W
        down = lambda m, k: np.vstack([m[k:], np.repeat(m[-1:], k, 0)])
        one = q.copy()
        for k in range(1, self.R): one &= down(q, k) & (down(base, k) == base)
        one &= ~pin | (one & grow(one & ~pin, 2)); one = self.block(one, 5, True) & q
        two = self.block(shrink(one, 4) & down(one, 3) & (self.n(9, 24) > 0.25), 6, True); three = self.block(shrink(two, 4) & down(two, 3) & (self.n(9, 25) > 0.3), 6, True)
        for m, least in ((one, 14), (two, 30), (three, 30)):
            for c in comps(m):
                if len(c) < least: m[c[:, 0], c[:, 1]] = False
        two &= one; three &= two
        return one.astype(int), two.astype(int) + three.astype(int)

    def block(self, m, k, square=False):
        """nothing narrower than k either way, no notch narrower than k"""
        if self.t['fill'] == 'cave':                                     # rock may be thin the tall way, never the wide way
            q = np.ones((1, 3), bool); p = np.pad(m, 3, mode='edge'); return ND.binary_opening(ND.binary_closing(p, q), q)[3:-3, 3:-3]
        yy, xx = np.mgrid[0:k, 0:k] - (k - 1) / 2.0; q = np.abs(yy) + np.abs(xx) <= (k - 1) * (0.78 if k > 4 and not square else 1.0) + 0.01; p = np.pad(m, k, mode='edge')
        return ND.binary_opening(ND.binary_closing(p, q), q)[k:-k, k:-k]

    def legal(self, ht, free, pin):
        """every drop needs its lip on high ground nobody walks on and room below for the face"""
        H, W = self.H, self.W; R = self.R; O = ~free; ht = ht.copy()
        for it in range(40):
            ch = 0
            # round the corners off
            if it < 4:
                new = np.full_like(ht, ht.min())
                for h in range(int(ht.min()) + 1, int(ht.max()) + 1): new[self.block(ht >= h, 3)] = h
                m = free & ~pin; ch += int((new != ht)[m].sum()); ht = np.where(m, new, ht)
            # an open cell's neighbours above, beside and right below it are level with it (its lip and rims are off the path)
            for y, x in np.argwhere(O & ~self.st & ~self.fl):
                h = ht[y, x]
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                    Y, X = y + dy, x + dx
                    if 0 <= Y < H and 0 <= X < W and free[Y, X] and ht[Y, X] < h: ht[Y, X] = h; ch += 1
            for x in range(W):
                col = ht[:, x]
                for y in range(H - 1):
                    if col[y] > col[y + 1]:
                        lo = col[y + 1]
                        for k in range(1, R):
                            if y + k >= H: break
                            if O[y + k, x] and not ((self.st | self.fl)[y + k, x] or (self.st | self.fl)[y, x]):
                                # no room: bring the edge up a row
                                for j in range(y, max(-1, y - (R - k)) , -1):
                                    if j >= 0 and free[j, x] and not pin[j, x] and col[j] > lo: col[j] = lo; ch += 1
                                    else: break
                                break
                            if col[y + k] > lo and free[y + k, x] and not pin[y + k, x]: col[y + k] = lo; ch += 1
            if not ch: break
        return ht

    # ---------------------------------------------------------------- the road, and the tall grass
    def ways(self):
        H, W = self.H, self.W; O = self.O; t = self.t
        lvl = O | self.st; m = np.zeros((H, W), bool)
        for p in self.main:
            for c in p: m[c] = True
        w = 0.7 + 1.0 * self.n(8, 31)
        lane = (dist(m) <= w) & lvl if m.any() else m
        s = np.zeros((H, W), bool); door = {(e.y, e.x) for e in self.a.m.events.values() if self.a.kind[e.id] == 'warp'}
        for p in self.side:
            if any((c[0] + dy, c[1] + dx) in door for c in p[-2:] for dx, dy in D4 + ((0, 0),)) or any(self.st[c] for c in p):
                for c in p: s[c] = True
        self.edge_lane = self.a.edge & self.can
        lane |= (dist(s) <= 0.75) & lvl if s.any() else s
        lane |= self.st; lane &= ~self.court
        if self.t.get('follow'): lane = lane & (dist(m) <= 0.8) | (self.oldlane & lvl & (dist(m | s | self.net) <= 3.2) & ~self.court)
        lane = smooth(lane, 2, keep=m | s | self.st, allow=lvl)
        # an autotile needs two cells each way to turn in: fatten the one-wide joints
        for c in comps(lane):                                             # odd bits of road that go nowhere
            if not (m | s)[c[:, 0], c[:, 1]].any(): lane[c[:, 0], c[:, 1]] = False
        self.lane = lane & ~self.wet & ~self.hot
        room = O & ~self.lane & ~self.must & ~grow(self.st, 1) & ~self.kept & ~self.cl & ~self.deck & ~self.court
        nz = self.n(5, 32); tall = room & ((self.pockets & (nz > 0.2)) | (nz > 0.78 - 0.1 * t['grass'])) & (dist(self.lane) > 1.0 + 0.9 * self.n(3, 33))
        tall = smooth(tall, 2, allow=room)
        for c in comps(tall):
            if len(c) < 7: tall[c[:, 0], c[:, 1]] = False
        if self.t.get('follow'):                                         # its own meadows, tidied
            old_t = (self.b.tag == 2) & room; tall = smooth(old_t | (tall & (old_t.sum() < 60)), 2, allow=room)
        if (self.b.tag == 2).any() and tall.sum() < 30 and t['grass']:   # something lives here, so there has to be grass for it to live in
            gap = dist(~room); c = [tuple(v) for v in np.argwhere(gap >= 1.5)]; self.rng.shuffle(c)
            for y, x in c:
                if tall.sum() >= 45: break
                if tall[max(0, y - 3):y + 4, max(0, x - 4):x + 5].any(): continue
                q = np.zeros((H, W), bool); q[max(0, y - 1):y + 2, max(0, x - 2):x + 2] = True; q[max(0, y - 2):y + 1, max(0, x - 1):x + 3] = True; tall |= q & room
        if t['fill'] == 'cave': tall = tall & (self.b.tag == 2).any()
        self.tallm = tall if self.b.tag.max() >= 2 and (self.b.tag == 2).any() else np.zeros((H, W), bool)

    # ---------------------------------------------------------------- paint
    def tile_auto(self, spec, mask, L, z, under=None):
        kind = spec[0]; sh = shapes(mask)
        for y, x in np.argwhere(mask):
            if kind == 'auto': v = RC.vauto(spec[2], spec[1], 0) + sh[y, x]
            elif kind == 'street':
                first, more = themes.TINT['street_' + spec[1]]; v = first + sh[y, x]
                if sh[y, x] == 0 and more and (y * 7 + x * 13) % 5 == 0: v = first + 48 + (y * 3 + x * 5) % more
                if L[z, y, x] != 0: L[0, y, x] = first; continue
            else: v = K.P1('%s%02d' % (spec[1], sh[y, x]))
            if L[z, y, x] == 0: L[z, y, x] = v
            elif kind == 'auto' and z: L[0, y, x] = RC.vauto(spec[2], spec[1], 0) + shapes(np.ones((1, 1), bool))[0, 0]

    def ground(self, L):
        g = self.t['ground']; H, W = self.H, self.W
        if g[0] == 'tiles':
            for y in range(H):
                for x in range(W): L[0, y, x] = g[1][y % 2][x % 2]
        elif g[0] == 'auto':
            L[0] = RC.vauto(g[2], g[1], 0) + shapes(np.ones((1, 1), bool))[0, 0]
        else:
            n = self.n(3, 41, 1); r = np.random.RandomState(self.seed).randint(0, 11, (H, W)); v = np.where(n < 0.35, 0, np.where(n < 0.62, 1, np.where(r < 4, 2, 3)))
            L[0] = np.array(g[1])[v]

    def rock(self, L):
        """the solid rock round a cave, darker the further in"""
        hi = self.ht >= self.top; d = ND.distance_transform_cdt(np.pad(hi, 1, constant_values=True), 'chessboard')[1:-1, 1:-1]; n = self.n(2.0, 42, 1); p = self.t['mass']; self.hi = hi
        for y, x in np.argwhere(hi): L[0, y, x] = K.P1('%s_m%d%s' % (p, min(3, max(0, d[y, x] - 1)), 'a' if n[y, x] > 0.5 else 'b'))

        for y, x in np.argwhere(self.pit): L[0, y, x] = K.P1('cv_pit0')

    def furnish(self, L):
        """stones and spikes at the foot of the walls, a lamp on them where somebody keeps one lit"""
        t = self.t; rng = self.rng; H, W = self.H, self.W
        low = self.F & ~self.hi & (L[1] == 0) & (L[2] == 0)
        for y, x in np.argwhere(low):                                    # a gap the walls don't fit: one big stone if it will take one
            if low[y:y + 2, x:x + 2].sum() == 4 and y + 1 < H and x + 1 < W and not self.kept[y:y + 2, x:x + 2].any():
                S = np.array(K.STAMPS[t['boulder'][0]]['layers']); low[y:y + 2, x:x + 2] = False
                for z in (1, 2): L[z, y:y + 2, x:x + 2] = np.where(S[z] > 0, S[z], L[z, y:y + 2, x:x + 2])
        for y, x in np.argwhere(self.F & ~self.hi):
            if L[1, y, x] == 0: L[1, y, x] = self.stone() if low[y, x] else themes.SEAL
        ev = np.zeros((H, W), bool)
        for e in self.a.m.events.values(): ev[e.y, e.x] = True
        bare = self.O & ~self.must & ~self.net & ~grow(ev, 1) & ~self.kept & ~self.court & ~self.deck & ~grow(self.st, 1) & (L[1] == 0) & (L[2] == 0); wallish = ND.uniform_filter((~self.O).astype(float), 3)
        c = [tuple(v) for v in np.argwhere(bare & (wallish > 0.3) & (wallish < 0.72))]; rng.shuffle(c); put = []; want = max(3, int(self.O.sum() / 34))
        for y, x in c:
            if len(put) >= want: break
            if any(max(abs(y - a), abs(x - q)) < 2 for a, q in put) or (put and rng.random() < 0.55 and min(max(abs(y - a), abs(x - q)) for a, q in put) > 5): continue
            nm = rng.choice(t['spikes'])
            if K.STAMPS[nm]['h'] == 2:
                if y < 1 or L[2, y - 1, x] or not (self.O[y - 1, x] or self.cl[y - 1, x]) or ev[y - 1, x]: continue
                S = K.STAMPS[nm]['layers']; L[2, y - 1, x] = S[2][0][0] or S[1][0][0]; L[1, y, x] = S[1][1][0] or S[2][1][0]
            else: L[1, y, x] = K.P1(nm)
            self.O[y, x] = False; put.append((y, x))
        if t.get('sconce'):
            face = sorted((x, y) for (x, y), (k, r, h) in self.pieces.items() if k == 'row' and r == 1 and h >= self.top and L[2, y, x] == 0 and not self.kept[y, x]); done = []
            rng.shuffle(face)
            for x, y in face:
                if any(abs(x - a) + 2 * abs(y - b) < 11 for a, b in done) or (x - 1, y) not in self.pieces or (x + 1, y) not in self.pieces: continue
                if self.pieces[(x - 1, y)][:2] != ('row', 1) or self.pieces[(x + 1, y)][:2] != ('row', 1): continue
                L[2, y, x] = K.P1(t['sconce']); done.append((x, y))

    def paint(self):
        H, W = self.H, self.W; t = self.t; L = np.zeros((3, H, W), np.int64); b = self.b
        self.ground(L)
        liquid = self.wet | self.hot
        m = K.RMap(W, H, self.tid, self.seed, kit=t['kit']); m.ht = self.ht.copy(); m.L = L
        m.stairs_at = [(x, y, w, max(n, 1)) for x, y, w, n, hu, hd in self.cuts]
        m.cls[:] = ' '
        for mask, spec in ((self.wet, t['water']), (self.hot, t['lava'] or ('auto', 'Magma', 'pf'))):
            if not mask.any(): continue
            sh = shapes(mask); base = RC.vauto(spec[2], spec[1], 0)
            for y, x in np.argwhere(mask): L[1 if not (self.cl[y, x] or self.kept[y, x]) else 0, y, x] = base + sh[y, x]
        if t['fill'] == 'cave': self.rock(L)
        m.cliffs(); self.pieces = m.pieces
        for (x, y) in m.pieces: self.O[y, x] = False
        for y, x in np.argwhere(self.fl):
            for z in (0, 1, 2): L[z, y, x] = self.was(z, y, x) if b.L[z, y, x] not in objects.LOOSE else 0
        self.hop = np.zeros((H, W), bool)
        # what's kept
        nm = objects.names(b.tid)[0]
        for name, cs in self.o.keep:
            S = K.STAMPS.get(name)
            for y, x in cs:
                for z in (1, 2):
                    v = int(b.L[z, y, x])
                    if v >= 384 and (S or self.o.copy(v)): L[z, y, x] = v
                v0 = int(b.L[0, y, x])
                if S and v0 >= 384 and any(v0 in r for part in S['layers'] for r in part): L[0, y, x] = v0      # a wall can sit on the ground layer behind a lit door
        for y, x in np.argwhere(self.deck):
            for z in (0, 1, 2):
                v = int(b.L[z, y, x])
                if v >= 384 and v not in objects.LOOSE:
                    if z == 0: L[0, y, x] = v; L[1, y, x] = 0
                    else: L[z, y, x] = v
        lane = self.lane & ~self.cl & ~self.deck
        if t['lane']: self.tile_auto(t['lane'], lane, L, 1)
        if t.get('turf'): self.turf(L)
        for y, x in np.argwhere(self.court & ~self.cl):
            v = self.was(0, y, x); w1 = self.was(1, y, x)
            if v >= 384 or self.keepauto[y, x]: L[0, y, x] = v
            if self.keepauto[y, x] and 48 <= w1 < 384 and L[1, y, x] == 0: L[1, y, x] = w1
        if self.court.any():                                             # what stands on a paved floor stands on the paving
            for y, x in np.argwhere(self.kept & ~self.court & ~self.cl & (ND.uniform_filter(self.court.astype(float), 3) > 0.3)):
                if b.L[0, y, x] >= 384 and L[0, y, x] != b.L[0, y, x]: L[0, y, x] = b.L[0, y, x]
        if t['shade'] and K.GRASS_PATCH: self.shade(L)
        if t.get('patch'):
            pm = (self.n(9, 52) > 0.66) & (self.O if t['fill'] == 'cave' else True) & ~grow(self.lane, 2) & ~self.kept & ~self.cl & ~self.court & ~self.deck & ~self.liquid & (L[1] == 0)
            pm = smooth(pm, 2, allow=pm)
            for c in comps(pm):
                if len(c) < 9: pm[c[:, 0], c[:, 1]] = False
            pm = ND.binary_opening(pm, np.ones((2, 2), bool)); self.soft = pm
            self.tile_auto(patch_(t['patch']), pm, L, 1)
        for y, x in np.argwhere(self.tallm & (L[1] == 0) & (L[2] == 0)): L[1, y, x] = t['tall'][(x * 7 + y * 3) % len(t['tall'])] if not (t.get('follow') and b.tag[y, x] == 2 and b.L[1, y, x] in DYED) else b.L[1, y, x]
        for sx, sy, sw, sn, hu, hd in self.steps:
            tab = t.get('stairs') or (K.STAIRS_STONE if b.tid == 55 else K.STAIRS_TIMBER)
            for y in range(sy, sy + sn):
                for i, x in enumerate(range(sx, sx + sw)): L[2, y, x] = tab[0 if i == 0 else 2 if i == sw - 1 else 1]
        self.L = L
        if t['fill'] == 'void':
            air = ~self.isle & ~self.deck & ~self.kept; faces = np.zeros((H, W), bool)
            for (x, y), (k, r, h) in m.pieces.items(): faces[y, x] = True
            for z in (0, 1, 2): L[z][air & ~faces] = 0
            L[0][air | self.hang] = 0; L[1][air & ~faces] = themes.SEAL
        if t['fill'] == 'cave':
            self.F = ~self.O & ~self.st & ~self.cl & ~self.wet & ~self.hot & ~self.kept & ~self.deck & ~self.pit; self.ledges(L); self.furnish(L)
        else: self.trees(L); self.ledges(L); self.dress(L)
        for y, x in np.argwhere(self.ice): L[:, y, x] = [self.was(z, y, x) for z in range(3)]
        self.foam(L); self.seal(L)
        out = RC.resolve(L, self.tid)
        self.out = out; return out

    def turf(self, L):
        """sand with its foam along the water, and grass growing over it further in"""
        H, W = self.H, self.W; g = self.t['ground']; sea = self.wet | self.deck; land = ~sea
        w0 = self.t['water']; base = RC.vauto(w0[2], w0[1], 0); sh = shapes(land); b2 = RC.vauto(g[2], g[1], 0); full = shapes(np.ones((1, 1), bool))[0, 0]
        for y, x in np.argwhere(land):
            if sh[y, x] == full or self.cl[y, x]: L[0, y, x] = b2 + sh[y, x] if not self.cl[y, x] else b2 + full
            else:                                                        # the sea shows through the foam
                L[0, y, x] = base + full
                if L[1, y, x] == 0: L[1, y, x] = b2 + sh[y, x]
                else: L[0, y, x] = b2 + sh[y, x]
        gr = land & (dist(self.wet) > 2.2 + 2.2 * self.n(5, 81)) & ~self.deck & ~self.court
        gr = smooth(gr, 2, allow=land & (dist(sea) > 1.5)); gr = ND.binary_opening(gr, np.ones((3, 3), bool)); sh = shapes(gr); self.green = gr
        for y, x in np.argwhere(gr):
            t = K.GRASS_PATCH[y % 2][x % 2][sh[y, x]]
            if sh[y, x] == full: L[0, y, x] = t
            elif L[1, y, x] == 0 and not self.kept[y, x]: L[1, y, x] = t

    def shade(self, L):
        """darker turf drifting through the lawn, thickest under the trees"""
        O = self.O; F = ~O & ~self.cl & ~self.wet & ~self.hot
        ok = (O | F) & ~self.lane & ~self.kept & ~self.deck & ~self.court
        pm = ok & (self.n(6, 51) + 0.28 * np.exp(-dist(F) / 1.6) > 0.74)
        pm = smooth(pm, 2, allow=ok); sh = shapes(pm)
        for y, x in np.argwhere(pm): L[0, y, x] = K.GRASS_PATCH[y % 2][x % 2][sh[y, x]]

    def plant(self, L, name, x, y, h=None):
        """a tree with its two trunk rows at y, y+1 (its crown hangs over what's above)"""
        if name.startswith('sp:'):
            top, bot, _ = themes.CK.SPECIES[name[3:]]
            rows = [[(0, 0, v) for v in r] for r in top] + [[(0, v, 0) for v in r] for r in bot]
        else:
            S = K.STAMPS[name]['layers']; hh, ww = len(S[0]), len(S[0][0]); rows = [[(S[0][j][i], S[1][j][i], S[2][j][i]) for i in range(ww)] for j in range(hh)]
        n = len(rows)
        for j, r in enumerate(rows):
            Y = y + 2 - n + j
            for i, (v0, v1, v2) in enumerate(r):
                X = x + i
                if not (0 <= Y < self.H and 0 <= X < self.W): continue
                foot = j >= n - 2
                if not foot and self.kept[Y, X] and (L[2, Y, X] or not self.O[Y, X]): continue
                if foot: L[1, Y, X] = v1 or v2; L[2, Y, X] = v2 if v1 else 0     # both trunk rows below, so the crown in front lies over them
                elif v2 or v1:
                    if not self.st[Y, X]: L[2, Y, X] = v2 or v1

    def trees(self, L):
        H, W = self.H, self.W; t = self.t; rng = self.rng
        F = ~self.O & ~self.st & ~self.cl & ~self.wet & ~self.hot & ~self.kept & ~self.deck & self.isle
        self.F = F
        if t['fill'] == 'mesa':
            low = F & (self.n(5, 63) > 1); grove = F & (self.n(6, 64) > 1 - t['cover'] * 2.2); F = grove
        ev = np.zeros((H, W), bool)
        for e in self.a.m.events.values():
            if self.a.kind[e.id] in ('thing', 'person', 'trainer', 'spot'): ev[e.y, e.x] = True
        big = t.get('big', 0.5); zone = self.n(11, 61, 1); ph = self.seed % 2; odd = 0
        left = F.copy(); self.trunk = np.zeros((H, W), bool)
        for y in range(-1 if ph else 0, H, 2):
            r0, r1 = max(0, y), min(H - 1, y + 1)
            okc = F[r0] & F[r1] & (self.ht[r0] == self.ht[r1])
            if y > 0: okc &= ~ev[y - 1]                                 # nothing worth finding is hidden behind a crown
            x = 0
            while x < W:
                if not okc[x]: x += 1; continue
                x1 = x
                while x1 < W and okc[x1] and self.ht[r0, x1] == self.ht[r0, x]: x1 += 1
                self.row(L, x, x1, y, zone, big, left); x = x1
        # what's left over: hedges, and a stone here and there
        hz = self.n(5, 62)
        if t['fill'] == 'mesa':
            left = self.F & ~self.trunk & self.can & grow(self.O, 1) & ~self.can
            for y, x in np.argwhere(self.F & ~self.trunk):
                if rng.random() < 0.05 and L[1, y, x] == 0: L[1, y, x] = self.stone() if rng.random() < 0.6 else rng.choice(t['hedge'])
                elif grow_cell(self.O, y, x) and L[1, y, x] == 0: L[1, y, x] = self.stone() if hz[y, x] < (0.5 if not t.get('town') else 0.3) else rng.choice(t['hedge'])
        for y in range(H):
            for x in range(W):
                if not left[y, x]: continue
                L[1, y, x] = rng.choice(t['hedge']) if hz[y, x] < 0.93 or not t['rocks'] else self.stone()
                left[y, x] = False

    def row(self, L, x0, x1, y, zone, big, left):
        """fill a run with trunks: twos and threes, lined up from row to row"""
        t = self.t; rng = self.rng; W = self.W; n = x1 - x0; xs = []
        lo = x0 - 1 if x0 == 0 else x0; hi = x1 + 1 if x1 == W else x1
        yy = min(max(y, 0), self.H - 1); oak = zone[yy, min(W - 1, (x0 + x1) // 2)] < big
        if n < 2 and not (x0 == 0 or x1 == W): return
        x = lo; seq = []
        if oak:
            off = (y // 2 * 2) % 3; L_ = hi - lo
            k3 = L_ // 3; rem = L_ - 3 * k3
            twos = 0
            if rem == 1: k3 -= 1; twos = 2
            elif rem == 2: twos = 1
            if k3 < 0: return
            seq = [3] * k3 + [2] * twos
            if twos:                                                    # the twos go where the rows fall out of step
                cut = (off * 5 + y) % (k3 + 1); seq = [3] * cut + [2] * twos + [3] * (k3 - cut)
        else:
            if (lo + self.seed) % 2 and hi - lo >= 3: seq = [3]
            rest = hi - lo - sum(seq)
            if rest % 2 and rest >= 3: seq = seq + [2] * ((rest - 3) // 2) + [3]
            elif rest % 2 and seq: seq = [2] * ((hi - lo) // 2)
            else: seq = seq + [2] * (rest // 2)
        for w in seq:
            if w == 3 and t['accent'] and zone[yy, min(W - 1, max(0, x))] > 0.8: nm = rng.choice(t['accent'])
            else: nm = rng.choice(t['three'] if w == 3 else t['two'])
            self.plant(L, nm, x, y)
            for j in (y, y + 1):
                for i in range(x, x + w):
                    if 0 <= j < self.H and 0 <= i < W: left[j, i] = False; self.trunk[j, i] = True
            x += w

    def dress(self, L):
        """a few tidy things: flowers in small beds, stones at the foot of a rock face"""
        t = self.t; rng = self.rng; H, W = self.H, self.W
        ev = np.zeros((H, W), bool)
        for e in self.a.m.events.values(): ev[e.y, e.x] = True
        bare = self.O & ~self.deck & ~self.court & ~self.lane & ~self.tallm & ~self.must & ~grow(ev, 1) & ~self.kept & (L[1] == 0) & (L[2] == 0) & ~self.net
        cells = [tuple(c) for c in np.argwhere(bare & (dist(self.lane) < 3.2))]; rng.shuffle(cells); beds = []
        for y, x in cells:
            if len(beds) >= max(3, H * W // 700): break
            if any(abs(y - a) + abs(x - c) < 11 for a, c in beds): continue
            w, h = rng.choice(((2, 2), (3, 2), (2, 2), (2, 1), (3, 1)))
            if y + h > H or x + w > W or not bare[y:y + h, x:x + w].all(): continue
            f = rng.choice(t['flowers'])
            for j in range(h):
                for i in range(w):
                    L[1, y + j, x + i] = f; bare[y + j, x + i] = False
                    if self.b.P[f] & 15 == 15: self.O[y + j, x + i] = False
            beds.append((y, x))
        self.beds = beds
        if t['lamp']:
            S = np.array(K.STAMPS[t['lamp']]['layers']); lh, lw = S.shape[1:]; put = []
            side = [tuple(c) for c in np.argwhere(bare & (dist(self.lane) <= 1.1))]; rng.shuffle(side)
            for y, x in side:
                if any(max(abs(y - a), abs(x - c)) < 8 for a, c in put) or y - lh + 1 < 0 or x + lw > W or not bare[y, x:x + lw].all(): continue
                if (L[1:, y - lh + 1:y + 1, x:x + lw] > 0).any() or self.kept[y - lh + 1:y + 1, x:x + lw].any(): continue
                for z in (1, 2): L[z, y - lh + 1:y + 1, x:x + lw] = np.where(S[z] > 0, S[z], L[z, y - lh + 1:y + 1, x:x + lw])
                bare[y, x:x + lw] = False; self.O[y, x:x + lw] = False; put.append((y, x))
        # stones: under a face, beside water, never in the way
        foot = np.zeros((H, W), bool); P = self.pieces
        for (x, y), (k, r, h) in P.items():
            if k == 'row' and r == self.R - 1 and y + 1 < H: foot[y + 1, x] = True
        wide = shrink(self.O, 1)
        cand = [tuple(c) for c in np.argwhere(bare & (foot | (dist(self.wet) <= 1.1)) & ~wide)]; rng.shuffle(cand); put = []
        for y, x in cand:
            if len(put) >= max(4, H * W // 450) or not t['rocks']: break
            if any(max(abs(y - a), abs(x - c)) < 3 for a, c in put): continue
            nb = self.O[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
            if nb.sum() < 5: continue
            L[1, y, x] = self.stone(); self.O[y, x] = False; put.append((y, x))
        self.stones = put

    def stone(self):
        r = self.rng.choice(self.t['rocks']); return K.P1(r) if isinstance(r, str) else r

    def foam(self, L):
        """surf breaks where the sand meets the sea, and nowhere else"""
        names = self.ts['autotile_names']; slots = [(i + 1) * 48 for i, n in enumerate(names) if n in ('RJ Sand shore', 'RJ Sand shore_2')]; sea = self.wet | self.deck; sh = shapes(~sea)
        for s in slots:
            for z in (0, 1):
                for y, x in np.argwhere((L[z] >= s) & (L[z] < s + 48) & ~sea & ~self.ice):
                    if L[z, y, x] != s + sh[y, x]: L[z, y, x] = s + sh[y, x]

    def seal(self, L):
        """anything that was drawn shut is shut"""
        ts = self.ts; L2 = RC.resolve(L, self.tid); P, Q, G = (np.array(ts[k] + [0]) for k in ('passages', 'priorities', 'terrain_tags'))
        ok = np.ones((self.H, self.W), bool); done = np.zeros_like(ok)
        for z in (2, 1, 0):
            v = L2[z]; live = (v > 0) & ~done & ~np.isin(G[v], (13, 15)); bad = live & ((P[v] & 15) == 15); ok[bad] = False; done |= bad; done |= live & (Q[v] == 0)
        want = self.ice | self.hop | (self.keepopen if hasattr(self, 'keepopen') else False) | self.O | self.st | self.deck | (self.kept & self.a.land)
        hole = (ok & ~want & ~self.liquid & self.isle) | (self.gap & ~self.O); n = 0
        for y, x in np.argwhere(hole):
            z = 2 if L[2, y, x] == 0 else 1 if L[1, y, x] == 0 else None
            if z: L[z, y, x] = themes.SEAL; n += 1
            elif grow(want, 1)[y, x]: L[1, y, x] = self.stone() if self.t['rocks'] else self.t['hedge'][0]
        self.log.append('sealed %d' % n)
        shut = want & ~ok & ~self.kept & self.can
        if shut.any(): self.log.append('shut that should be open: %s' % [(int(x), int(y)) for y, x in np.argwhere(shut)[:8]])

    # ---------------------------------------------------------------- all of it
    def run(self):
        self.read(); self.heights(); self.network(); self.waters(); self.open_up(); self.shore(); self.island(); self.part_levels()
        self.terraces(); self.cl = self.cliff_cells(); self.ways(); return self.paint()

    def cliff_cells(self):
        m = K.RMap(self.W, self.H, self.tid, 1, kit=self.t['kit']); m.ht = self.ht.copy(); m.cls[:] = ' '
        m.stairs_at = [(x, y, w, n) for x, y, w, n, hu, hd in self.cuts]; m.cliffs(); c = np.zeros((self.H, self.W), bool)
        for (x, y) in m.pieces: c[y, x] = True
        over = c & (self.must | self.net) & ~self.st
        if over.any(): self.log.append('cliff over a path: %s' % [(int(x), int(y)) for y, x in np.argwhere(over)[:8]])
        return c

    def check(self):
        """the finished map against the old one, with the game's own rules; a rim you could sneak along gets a stone on it"""
        for _ in range(4):
            bad, new = self.compare(); fix = [c for c in new if not self.O[c[1], c[0]] and not self.st[c[1], c[0]] and not self.liquid[c[1], c[0]]]
            if not fix: break
            for x, y in fix: self.out[1, y, x] = self.stone() if self.t['rocks'] else self.t['hedge'][0]
        return bad, new

    def on_foot(self, V, starts):
        """every dry cell you can walk to from here, hopping down ledges but not up them"""
        dry = lambda c: not V.water(*c) or V.layers_ok(c[0], c[1], 0); seen = {c for c in starts if dry(c) and V.layers_ok(c[0], c[1], 0)}; todo = list(seen)
        while todo:
            for n in V.steps(*todo.pop()):
                if n not in seen and dry(n): seen.add(n); todo.append(n)
        return seen

    def compare(self):
        import copy
        import reach as RE
        R = anchors.reach(); V0 = self.a.V; m = V0.m; keepd = m.data.data
        try:
            V = RE.MapView.__new__(RE.MapView); V.__dict__.update(V0.__dict__); V.L = self.out; V._ok = {}; V.ts = self.ts; V.tt, V.pas, V.pri = self.ts['terrain_tags'], self.ts['passages'], self.ts['priorities']
            class _R(RE.Reach):
                pass
            R2 = _R.__new__(_R); R2.__dict__.update(R.__dict__); R2.views = dict(R.views); R2.views[self.mid] = V; R2.done = {}
            s1, a1 = R2.solve(self.mid)
            s0, a0 = R.solve(self.mid); lab, k = ND.label(np.array([[(x, y) in a0 for x in range(self.W)] for y in range(self.H)], bool)); ways = [[(int(x), int(y)) for y, x in np.argwhere(lab == i + 1)] for i in range(k)]
            f1 = [self.on_foot(V, w) for w in ways]
        finally: m.data.data = keepd
        f0 = [self.on_foot(V0, w) for w in ways]; bad = []; self.wetfeet = []
        for e in m.events.values():                                      # what you could walk to from a way in, you still can, without a swim or a climb
            if all(p.trigger in (3, 4) for p in e.pages) or e.x == 0 and e.y == 0: continue
            nb = {(e.x + dx, e.y + dy) for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))}
            for w, g0, g1 in zip(ways, f0, f1):
                if nb & g0 and not nb & g1 and g1: self.wetfeet.append('%s (%d,%d) from %d,%d' % ((e.name, e.x, e.y) + w[0])); break
        for e in m.events.values():
            if all(p.trigger in (3, 4) for p in e.pages): continue
            if e.x == 0 and e.y == 0: continue                           # parked off stage
            if RE.reached(V0, e, s0) and not RE.reached(V, e, s1): bad.append('%s (%d,%d)' % (e.name, e.x, e.y))
        self.wetfeet = [w for w in self.wetfeet if not any(w.startswith(k) for k in self.t.get('leaks', ()))]      # a way the old map only had by mistake
        flight = {(X, Y) for x, y, w, n_, hu, hd in self.steps for X in range(x, x + w) for Y in range(y, y + n_)}
        new = {c for c in s1 if c not in s0 and c not in flight and not self.can[c[1], c[0]] and not self.a.water[c[1], c[0]] and not self.awash[c[1], c[0]] and not self.wetsteps[c[1], c[0]] and not self.hop[c[1], c[0]]}
        self.s1 = s1
        return bad, new


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='+', type=int); ap.add_argument('--theme', default='meadow'); ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--out', default='/tmp/nat'); ap.add_argument('--scale', type=float, default=0.5); ap.add_argument('--base'); ap.add_argument('--lamp'); ap.add_argument('--follow', action='store_true'); ap.add_argument('--open', type=float)
    o = ap.parse_args(); os.makedirs(o.out, exist_ok=True)
    if o.base: recover.DATA = os.path.join(o.base, 'Data'); anchors.reach(o.base)
    from natural.show import draw
    for i in o.ids:
        r = Route(i, o.theme, o.seed, **dict(({'lamp': o.lamp} if o.lamp else {}), **({'follow': True} if o.follow else {}), **({'open': o.open} if o.open else {}))); r.run(); bad, new = r.check()
        print(i, 'open %d of %d' % (r.O.sum(), r.old.sum()), '; '.join(r.log)); print('   lost:', bad[:8], 'new ground:', len(new), sorted(new)[:6])
        draw(r.out, r.tid, o.scale, mid=i, events=list(r.b.m.events.values())).save('%s/%d.png' % (o.out, i))
