"""hand.py - a drawing board (Claude 2026-12-27).  Nothing here decides anything: every hill, bank, road, tree and pot is put down by the map that
uses it (natural/drawn/).  `python3 natural/drawn/NAME.py OUT.png` draws the picture; nothing is written to the game from here."""
import os, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M); sys.path.insert(0, os.path.join(_M, 'layouts'))
import numpy as np
import rkit as K
import rcompose as RC
import render as RD
from natural import themes
from natural.shape import shapes, comps, grow
from natural.show import draw
from scipy import ndimage as ND

import json as _j
K.STAMPS.update(_j.load(open(os.path.join(_M, 'data', 'house_roofs.json'))))
FENCE = dict(l=4875, m=4876, r=4877)
RAIL = dict(nw=3499, n=3489, ne=3485, w=3480, e=3487, sw=3488, s=3489, se=3495)            # the timber paddock fence


class Hand:
    def __init__(self, W, H, tid=53, kit='sh3', seed=1, cave=None, water=None):
        self.cave = cave; water = water or (('auto', 'Stream', 'pf') if tid in (62, 63) else ('auto', 'Sea(Grass)', 'rejuvenation'))
        self.W, self.H, self.tid, self.kit = W, H, tid, kit
        self.ht = np.zeros((H, W), int); self.lo = np.zeros((H, W), int); self.wet = np.zeros((H, W), bool); self.st = np.zeros((H, W), bool); self.cuts = []; self.stair = []; self.falls = []; self.decks = []
        self.roads = []; self.shades = []; self.tall = np.zeros((H, W), bool); self.items = []; self.singles = []; self.rng = np.random.RandomState(seed); self.people = []; self.lattice = set(); self.tilled = np.zeros((H, W), bool); self.taken = np.zeros((H, W), bool)
        self.green = np.zeros((H, W), bool)                                   # water off the copper (tileset 63 has both): it meets the clean water with no bank between
        self.water = RC.vauto(water[2], water[1], 0); self.ground = K.SH_GRASS; self.R = 1 if kit in ('step', 'rock') else len(K.KITS[kit]['rows'])

    WEEDS = {K.P1(n) for n in ('gr_tuft0', 'gr_tuft1', 'gr_tuft2', 'gr_clover0', 'gr_clover1', 'nt_fern1', 'nt_bush1')}
    # ---- shapes
    def poly(self, pts):
        from PIL import Image, ImageDraw
        k = 8; im = Image.new('1', (self.W * k, self.H * k)); ImageDraw.Draw(im).polygon([(x * k, y * k) for x, y in pts], fill=1)
        a = np.array(im, float).reshape(self.H, k, self.W, k).mean((1, 3)); return a >= 0.5

    def line(self, pts, w):
        """a brush drawn through the points; w is one width, or one for every point"""
        ws = w if isinstance(w, (list, tuple)) else [w] * len(pts); m = np.zeros((self.H, self.W), bool); yy, xx = np.mgrid[0:self.H, 0:self.W] + 0.5
        for (x0, y0), (x1, y1), a, b in zip(pts, pts[1:], ws, ws[1:]):
            dx, dy = x1 - x0, y1 - y0; n = dx * dx + dy * dy or 1; t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / n, 0, 1)
            m |= np.hypot(xx - x0 - t * dx, yy - y0 - t * dy) <= (a + (b - a) * t) / 2
        return m

    def two(self, m):
        """an autotile needs two cells each way"""
        p = np.pad(m, 2, mode='edge'); q = np.ones((2, 2), bool); return (ND.binary_opening(ND.binary_closing(p, q), q) | ND.binary_opening(p, q))[2:-2, 2:-2]

    # ---- the lie of the land
    def hill(self, pts, h=1): self.ht[self.poly(pts)] = h
    def lake(self, pts): self.wet |= self.poly(pts)
    def river(self, pts, w): self.wet |= self.line(pts, w)
    def dry(self, pts): self.wet &= ~self.poly(pts)

    def steps(self, x, lip, w=3, n=None, kind='timber'):
        n = n or self.R + 0; self.cuts.append((x, lip, w, n)); self.stair.append((x, lip, w, n, kind)); self.st[lip:lip + n, x:x + w] = True

    def fall(self, x, lip, w=3, n=None): self.falls.append((x, lip, w, n or self.R + 1))
    def bridge(self, x0, y0, x1, y1, way='h'): self.decks.append((x0, y0, x1, y1, way))
    def road(self, spec, m): self.roads.append((spec, self.two(m)))
    def box(self, x0, y0, x1, y1): m = np.zeros((self.H, self.W), bool); m[y0:y1 + 1, x0:x1 + 1] = True; return m
    def shade(self, pts): self.shades.append(self.poly(pts))
    def grass(self, m): self.tall |= m

    # ---- things
    def put(self, name, x, y, base=None):
        S = K.STAMPS[name]; self.items.append(((base if base is not None else y + S['h']), len(self.items), 'stamp', name, x, y))
    def tree(self, name, x, y): self.items.append((y + 2, len(self.items), 'tree', name, x, y))       # x, y: the upper of its two trunk rows
    def trees(self, name, *at):
        for x, y in at: self.tree(name, x, y)
    def wood(self, pts, names, dx=3, dy=2, at=(0, 0), lean=(0, 2, 1, 2, 0, 1), but=()):
        """deep wood: trunks on a brick lattice, as the games plant it.  The edge of it is put down tree by tree by the map"""
        m = self.poly(pts); n = 0; self.shades.append(m)
        for j, y in enumerate(range(at[1], self.H + 2, dy)):
            for x in range(at[0] - 3 + lean[j % len(lean)] % dx, self.W + 2, dx):
                cx, cy = min(max(x + 1, 0), self.W - 1), min(y + 1, self.H - 1)
                if m[cy, cx] and (x, y) not in but: self.lattice.add(len(self.items)); self.tree(names[int(self.rng.randint(len(names)))], x, y); n += 1
        return n
    def some(self, names, *at):
        for (x, y), n in zip(at, (names * len(at))): self.put(n, x, y) if isinstance(n, str) else self.tile(n, (x, y))
    def tile(self, t, *at):
        for x, y in at: self.singles.append((t if isinstance(t, int) else K.P1(t), x, y))
    def rail(self, x0, y0, x1, y1, gaps=(), sides='nsew'):
        for x in range(x0, x1 + 1):
            for y, k in ((y0, 'n'), (y1, 's')):
                if k not in sides or (x, y) in gaps: continue
                self.tile(RAIL[k + 'w'] if x == x0 and 'w' in sides else RAIL[k + 'e'] if x == x1 and 'e' in sides else RAIL[k], (x, y))
        for y in range(y0 + 1, y1):
            for x, k in ((x0, 'w'), (x1, 'e')):
                if k in sides and (x, y) not in gaps: self.tile(RAIL[k], (x, y))
    def fence(self, x0, x1, y):
        for x in range(x0, x1 + 1): self.tile(FENCE['l' if x == x0 else 'r' if x == x1 else 'm'], (x, y))
    def ledge(self, x0, x1, y):
        """a drop you can jump down and not climb"""
        for x in range(x0, x1 + 1): self.tile('lg_' + ('w' if x == x0 else 'e' if x == x1 else 'm'), (x, y))
    def who(self, sheet, x, y, d=2): self.people.append((sheet, x, y, d))

    # ---- ink
    def stack(self, L, x, y, t):
        if not (0 <= x < self.W and 0 <= y < self.H) or not t: return
        a, b = L[1, y, x], L[2, y, x]; auto = a and (a < 384 or a >= RC.VBASE)
        if not a: L[1, y, x] = t
        elif not b: L[2, y, x] = t
        elif auto and not self.full(a) and self.shadow(b): L[2, y, x] = t                                  # a thing in a house's shadow at the edge of a road: the shadow goes, not the road
        elif auto: L[0, y, x] = a if self.full(a) else L[0, y, x]; L[1, y, x], L[2, y, x] = b, t
        else: L[1, y, x], L[2, y, x] = b, t
    def full(self, v): return (v - RC.VBASE) % 48 == 0 if v >= RC.VBASE else v % 48 == 0

    def mix(self, L, wet, cl):
        """the copper stream comes into clean water: no line between them, they run together over two tiles"""
        w = wet & ~cl; v = np.full((self.H + 1, self.W + 1), 9.0)
        for y, x in np.argwhere(w):
            for a, b in ((0, 1), (1, 0)):
                Y, X = y + a, x + b
                if Y < self.H and X < self.W and w[Y, X] and self.green[Y, X] != self.green[y, x]: v[Y, X] = v[y + 1, x + 1] = 0
        if v.min() > 0: return
        q = np.round(np.clip(2 - ND.distance_transform_edt(v > 0), 0, 2)).astype(int)
        dry = np.pad(~w | (L[2] > 0) & ((L[1] - RC.VBASE) % 48 != 0), 1, constant_values=False); q[dry[:-1, :-1] | dry[1:, :-1] | dry[:-1, 1:] | dry[1:, 1:]] = 0      # not over the bank
        for y, x in np.argwhere(w):
            c = q[y, x] * 27 + q[y, x + 1] * 9 + q[y + 1, x] * 3 + q[y + 1, x + 1]
            if not c: continue
            t = K.P1('mix_%s%d' % ('b' if self.green[y, x] else 'g', c))
            if not L[2, y, x]: L[2, y, x] = t
            elif self.full(L[1, y, x]): L[0, y, x], L[1, y, x] = L[1, y, x], t                     # something hangs over it: the water goes down a layer

    def paint(self):
        H, W = self.H, self.W; L = np.zeros((3, H, W), np.int64); self.L = L
        for y in range(H):
            for x in range(W): L[0, y, x] = self.ground[y % 2][x % 2]
        if self.cave:
            r = self.rng.randint(0, 20, (H, W)); f = [K.P1('%s_f%d' % (self.cave, i)) for i in range(4)]
            for y in range(H):
                for x in range(W): L[0, y, x] = f[0 if r[y, x] < 11 else 1 if r[y, x] < 16 else 2 if r[y, x] < 19 else 3]
            hi = self.ht >= 2; dd = ND.distance_transform_cdt(np.pad(hi, 1, constant_values=True), 'chessboard')[1:-1, 1:-1]
            for y, x in np.argwhere(hi): L[0, y, x] = K.P1('%s_m%d%s' % (self.cave, min(3, max(0, dd[y, x] - 1)), 'ab'[int(r[y, x] < 9)]))
        if self.kit == 'rock':                                                                        # natural/land.py: one tile a step, all the way round
            wet = self.two(self.wet); self.pieces, fl = self.rock(L, wet); lab, k = ND.label(fl); self.falls = []
            for s in ND.find_objects(lab): self.falls.append((s[1].start, s[0].start, s[1].stop - s[1].start, s[0].stop - s[0].start + 1))
            for x, y, w, n in self.falls: wet[y:y + n, x:x + w] = False
            self.wet = wet; sh = shapes(wet | self.fallmask()); m = None
        else:
            wet = self.two(self.wet)
            for x, y, w, n in self.falls: wet[y:y + n, x:x + w] = False
            self.wet = wet; sh = shapes(wet | self.fallmask()); m = K.RMap(W, H, self.tid, 1, kit='sh3' if self.kit == 'step' else self.kit); m.ht = self.ht.copy(); m.L = L; m.cls[:] = ' '; m.stairs_at = list(self.cuts) + [(x, y, w, n) for x, y, w, n in self.falls]
            if self.kit == 'step': self.steps1(L, m)
            else:
                m.cliffs(); tall = m.pieces
                if self.lo.any(): h0, self.ht = self.ht, self.lo; self.steps1(L, m); self.ht = h0; m.pieces = {**m.pieces, **tall}
            self.pieces = m.pieces
        cl = np.zeros((H, W), bool)
        for x, y in self.pieces: cl[y, x] = True
        self.cl = cl
        if hasattr(self, 'under'): self.under(L)
        for pm in self.shades:
            pm = self.two(pm & ~wet & ~getattr(self, "rocky", np.zeros_like(pm))); s2 = shapes(pm)
            for y, x in np.argwhere(pm): L[0, y, x] = K.GRASS_PATCH[y % 2][x % 2][s2[y, x]]
        other = getattr(self, 'other', None) or RC.vauto('pf', 'Copper', 0); two = lambda y, x: other if self.green[y, x] else self.water
        for y, x in np.argwhere(wet): L[1 if not cl[y, x] else 0, y, x] = two(y, x) + sh[y, x]
        W1, W2 = (RC.vauto('pf', 'Stream Fall', 0), RC.vauto('pf', 'Stream Foot', 0)) if self.tid in (62, 63) else (RC.vauto('rejuvenation', 'Waterfall', 0), RC.vauto('rejuvenation', 'Waterfall bottom', 0))
        WG = RC.vauto('pf', 'Copper Fall', 0) if self.green.any() and not getattr(self, 'other', None) else W1
        for x, y, w, n in self.falls:
            one = np.zeros((H, W), bool); one[y:y + n - 1, x:x + w] = True; s2 = shapes(one, edge=False)
            for Y, X in np.argwhere(one): L[0, Y, X] = (WG if self.green[Y, X] else W1) + s2[Y, X]; L[1, Y, X] = 0; L[2, Y, X] = 0
            for X in range(x, x + w):
                Y = y + n - 1; L[0, Y, X] = two(Y, X); L[1, Y, X] = W2 + self.foot(X, x, w)
        done = np.zeros((H, W), bool)
        for spec, rm in self.roads:
            rm = rm & ~wet & ~cl; s2 = shapes(rm); themes_ = spec
            for y, x in np.argwhere(rm):
                if spec[0] == 'auto': v = RC.vauto(spec[2], spec[1], 0) + s2[y, x]
                elif spec[0] == 'patch': v = K.P1('%s%02d' % (spec[1], s2[y, x]))
                else:
                    first, more = themes.TINT['street_' + spec[1]]; v = first + s2[y, x]
                    if s2[y, x] == 0 and more and (y * 7 + x * 13) % 5 == 0: v = first + 48 + (y * 3 + x * 5) % more
                if done[y, x]:
                    a = L[1, y, x]
                    if self.full(a) or a < RC.VBASE: L[0, y, x] = a
                L[1, y, x] = v; done[y, x] = True
        self.done = done; self.fell = self.fallmask()
        for x0, y0, x1, y1, way in self.decks:
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    if (x, y) in getattr(self, 'gaps', ()): continue
                    if wet[y, x]: L[0, y, x] = two(y, x)
                    L[1, y, x] = K.P1({'v': 'bw_v', 'h': 'bw_h', 'jetty': 'bw_h', 'stone': 'sb_m'}[way])
                    if way == 'h' and y in (y0, y1): L[2, y, x] = RAIL['n'] if y == y0 else RAIL['s']
                    if way == 'stone' and y in (y0, y1): L[2, y, x] = K.P1('qy_rail_' + ('w' if x == x0 else 'e' if x == x1 else 'm'))
        if self.kit == 'rock': self.late(L)
        for y, x in np.argwhere(self.tall & ~wet & ~cl & ~done): L[1, y, x] = getattr(self, 'tallid', 4838)
        for x, y, w, n, kind in self.stair:
            tab = K.STAIRS_STONE if kind == 'stone' else K.STAIRS_TIMBER
            for Y in range(y, y + n):
                for i, X in enumerate(range(x, x + w)): L[2, Y, X] = tab[0 if i == 0 else 2 if i == w - 1 else 1]; L[1, Y, X] = 0
        for t, x, y in self.singles:
            if hasattr(self, 'c') and cl[y, x]: continue                                               # nothing grows on a face
            if t in self.WEEDS and (wet[y, x] or done[y, x] and t != 4853 and not self.tilled[y, x]): continue
            self.stack(L, x, y, t)
        self.thin()
        for it in sorted(self.items, key=lambda i: (i[0], i[1])):
            if it[2] == 'tree': self.ink_tree(L, *it[3:])
            else: self.ink_stamp(L, *it[3:])
        if hasattr(self, 'brush'): self.brush(L, RD.tilesets()[self.tid])
        if self.green.any() and not getattr(self, 'other', None): self.mix(L, wet, cl)
        if getattr(self, 'dyes', None): self.dye(L)
        self.out = RC.resolve(L, self.tid); return self.out

    def cells(self, it):
        if it[2] == 'stamp': S = K.STAMPS[it[3]]; rows = [[S['layers'][1][j][i] or S['layers'][2][j][i] for i in range(S['w'])] for j in range(S['h'])]; x, y = it[4:]
        else:
            name, x, y = it[3:]
            if name.startswith('sp:'): top, bot, _ = themes.CK.SPECIES[name[3:]]; rows = list(top) + list(bot)
            else: S = K.STAMPS[name]; rows = [[S['layers'][1][j][i] or S['layers'][2][j][i] for i in range(S['w'])] for j in range(S['h'])]
            y = y + 2 - len(rows)
        return [(x + i, y + j) for j, r in enumerate(rows) for i, t in enumerate(r) if t and 0 <= x + i < self.W and 0 <= y + j < self.H]
    def thin(self):
        """three sheets of tiles hold two trees deep: a tree of the deep wood makes room for the ones put down by hand"""
        n = np.zeros((self.H, self.W), int); keep = []
        for it in sorted(self.items, key=lambda i: (i[1] in self.lattice, i[1])):
            c = self.cells(it)
            if self.kit == 'rock' and it[1] in self.lattice:                       # deep wood keeps its feet off rock faces, water and road
                low = max(y for x, y in c) if c else 0
                if any(y == low and (self.cl[y, x] or self.wet[y, x] or self.done[y, x] or self.fell[y, x]) for x, y in c): continue
            if it[1] in self.lattice and any(n[y, x] >= 2 for x, y in c): continue
            for x, y in c: n[y, x] += 1
            keep.append(it)
        self.deep = [(int(x), int(y)) for y, x in np.argwhere(n > 2)]; self.items = keep
    STEP = dict(nw=6108, n=6109, ne=6110, w=6116, e=6118, sw=6136, s=(6137, 6138), se=6139, ise=6133, isw=6134, ine=6149, inw=6150)
    def steps1(self, L, m):
        """low steps in the ground, one tile high, the way Goldenleaf's hill is built: every edge sits on the high side"""
        ht = np.pad(self.ht, 1, mode='edge'); K1 = self.STEP; m.pieces = {}
        cut = {(xx, yy) for x, y, w, n in m.stairs_at for yy in range(y, y + n) for xx in range(x, x + w)}
        for y in range(self.H):
            for x in range(self.W):
                if (x, y) in cut: continue
                h = ht[y + 1, x + 1]; g = lambda dx, dy: ht[y + 1 + dy, x + 1 + dx] < h
                S, N, W, E = g(0, 1), g(0, -1), g(-1, 0), g(1, 0)
                k = ('sw' if S and W else 'se' if S and E else 's' if S else 'nw' if N and W else 'ne' if N and E else 'n' if N else 'w' if W else 'e' if E
                     else 'ise' if g(1, 1) else 'isw' if g(-1, 1) else 'ine' if g(1, -1) else 'inw' if g(-1, -1) else None)
                if k is None: continue
                t = K1[k]; t = t[x % 2] if isinstance(t, tuple) else t; L[1, y, x] = t; m.pieces[(x, y)] = (k, 0, h)
    def foot(self, X, x, w): return shapes(np.array([[True] * w]), edge=False)[0, X - x]

    def fallmask(self):
        m = np.zeros((self.H, self.W), bool)
        for x, y, w, n in self.falls: m[y:y + n, x:x + w] = True
        return m

    def ink_stamp(self, L, name, x, y):
        S = K.STAMPS[name]; soft = {tuple(q) for q in S.get('soft', ())}                                  # a real building's own shadow (real_kit.py): it lies on the ground, never on a neighbour's wall, and never twice
        for j in range(S['h']):
            for i in range(S['w']):
                if not (0 <= x + i < self.W and 0 <= y + j < self.H): continue
                if (i, j) in soft and self.stands(L, x + i, y + j): continue
                v = [S['layers'][z][j][i] for z in range(3)]
                if v[0]: L[0, y + j, x + i] = v[0]
                if v[1] and v[2]:
                    if L[1, y + j, x + i] and self.full(L[1, y + j, x + i]) and (L[1, y + j, x + i] >= RC.VBASE): L[0, y + j, x + i] = L[1, y + j, x + i]
                    L[1, y + j, x + i], L[2, y + j, x + i] = v[1], v[2]
                else:
                    for t in v[1:]: self.stack(L, x + i, y + j, t)

    def shadow(self, t):
        import render as RD
        T = RD.tilesets()[self.tid]['terrain_tags']; return 384 <= t < len(T) and T[t] == 13

    def stands(self, L, x, y):
        import render as RD
        ts = RD.tilesets()[self.tid]; P, Q, T = ts['passages'], ts['priorities'], ts['terrain_tags']
        return any(t == 505 or t >= 384 and t < len(P) and (P[t] & 15 == 15 or Q[t] > 0 or T[t] == 13) for t in (int(L[1, y, x]), int(L[2, y, x])))

    def ink_tree(self, L, name, x, y):
        if name.startswith('sp:'):
            top, bot, _ = themes.CK.SPECIES[name[3:]]; rows = [[(0, 0, v) for v in r] for r in top] + [[(0, v, 0) for v in r] for r in bot]
        else:
            S = K.STAMPS[name]['layers']; rows = [[(S[0][j][i], S[1][j][i], S[2][j][i]) for i in range(len(S[0][0]))] for j in range(len(S[0]))]
        n = len(rows)
        for j, r in enumerate(rows):
            Y = y + 2 - n + j
            for i, (v0, v1, v2) in enumerate(r):
                for t in (v1, v2): self.stack(L, x + i, Y, t)

    def picture(self, path, scale=0.5):
        from PIL import Image
        import shade; im = draw(shade.cast(self.out, self.tid), self.tid, 1).convert('RGBA')
        F = {'down': 2, 'left': 4, 'right': 6, 'up': 8}
        for s, x, y, d in sorted(self.people + [('Followers/' + l['who'], *l['at'], F[l['face']]) for l in getattr(self, 'alive', [])], key=lambda p: p[2]):
            f = RD.charframe(s, 0, d, 0)
            if f: im.alpha_composite(f, (max(0, x * 32 + 16 - f.width // 2), max(0, y * 32 + 32 - f.height)))
        im = im.convert('RGB')
        if scale != 1: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.BOX)
        im.save(path); return im.size


def walk(L, tid, start, shut=()):
    """every cell you can reach on foot from `start`, `shut` cells barred"""
    from collections import deque
    ts = RD.tilesets()[tid]; ps, pr, tg = ts['passages'], ts['priorities'], ts['terrain_tags']; H, W = L.shape[1:]
    def ok(x, y, bit):
        for z in (2, 1, 0):
            t = int(L[z, y, x])
            if t == 0: continue
            if t < len(tg) and tg[t] in (5, 6, 7, 8, 9): return False                # any water
            if t < len(tg) and tg[t] == 13: continue                                 # a shadow: the game asks the square under it
            p = ps[t]
            if p & bit or p & 0x0f == 0x0f: return False
            if pr[t] == 0: return True
        return True
    seen = {start}; q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy, b, o in ((0, 1, 1, 8), (-1, 0, 2, 4), (1, 0, 4, 2), (0, -1, 8, 1)):
            a, c = x + dx, y + dy
            if 0 <= a < W and 0 <= c < H and (a, c) not in seen and (a, c) not in shut and ok(x, y, b) and ok(a, c, o): seen.add((a, c)); q.append((a, c))
    return seen
