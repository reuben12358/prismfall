"""natural/town.py - a town: the houses, stalls and statues stand where they stood, and what's between them is laid out like a place people
live in. Straight streets two or three wide from every way in to every door, a square round whatever the town is proud of, lamps at even
steps along the kerb, flowers under the windows, a few trees on the greens and the wood closing in all round (design/MAP_STUDY.md)."""
import heapq
import re

import numpy as np

from . import objects, route, themes
from .route import D4, K, ND, comps, dist, grow, smooth

PRIDE = re.compile(r'fountain|statue|lm_sun|_well|campfire|emblem|pf_shrine|lm_core|pf_hounds|topiary')
STALL = re.compile(r'stall|wr_tent|kiosk')


class Town(route.Route):
    def read(self):
        if self.t.get('woods'):                                          # what was a black nothing round the town becomes its wood
            b = self.b; v = np.isin(b.L[0], route.VOID(self.o)) | np.isin(b.L[1], route.VOID(self.o)); self.o.keep = [(n, cs) for n, cs in self.o.keep if n != 'clump' or not np.mean([v[c] for c in cs]) > 0.2]
        super().read(); b = self.b; nm = objects.names(b.tid)[0]
        if self.t.get('woods'): self.sky[:] = False
        self.t['massif'] = self.t.get('hills', self.t['massif'] if self.t['fill'] == 'mesa' else 0.0)
        for x0, y0, x1, y1 in self.t.get('shut', ()):
            for m in (self.can, self.must, self.st_old): m[y0:y1 + 1, x0:x1 + 1] = False
        # a strip outside the walls that only the next map's edge touches, with nothing on it, is just outside
        ev = np.zeros_like(self.can)
        for e in self.a.m.events.values(): ev[e.y, e.x] = True
        parts = comps(self.can | self.a.water & self.a.reached, 4); big = max(map(len, parts))
        for c in parts:
            if len(c) < big and not grow(ev, 1)[c[:, 0], c[:, 1]].any():
                self.can[c[:, 0], c[:, 1]] = False; self.must[c[:, 0], c[:, 1]] = False; self.st_old[c[:, 0], c[:, 1]] = False; self.log.append('outside the walls: %d cells by %d,%d' % (len(c), c[0][1], c[0][0]))
        self.a.exits = [(x, y) for x, y in self.a.exits if self.can[max(0, y - 2):y + 3, max(0, x - 2):x + 3].any()]
        q = np.zeros_like(self.can)
        for x0, y0, x1, y1 in self.t.get('plaza', ()): q[y0:y1 + 1, x0:x1 + 1] = True
        sun = np.vectorize(lambda t: nm.get(int(t), '').startswith('lm_sun'))(b.L[0])
        self.court &= q | sun | (self.top_auto(b) == 'PF Frozen Pond')
        self.houses = []                                                 # (name, x, y, w, h, door x, door y)
        names = [n for n, _ in self.o.keep]
        for n, x, y, cs in self.o.stamps:
            st = K.STAMPS[n]
            if n not in names or st['w'] < 3 or st['h'] < 3 or 'door' not in st: continue
            d = st['door']; d = d[0] if isinstance(d[0], (list, tuple)) else d
            self.houses.append((n, x, y, st['w'], st['h'], x + d[0], y + d[1]))

    # ---------------------------------------------------------------- streets
    def network(self):
        super().network(); a = self.a; H, W = self.H, self.W; t = self.t
        ok = self.can & ~self.ice | self.deck & self.can
        wall = grow(self.ks, 1) & ~self.st; edge = dist(~self.can) <= 1.0
        base = np.where(ok, 1.0, np.inf); base[wall & ok] += 1.6; base[edge & ok] += 0.8
        base[self.st & ok] = 0.7; base[self.deck & ok] = 0.7
        self.squares(ok); base[self.square & ok] = 0.45
        exits = []; gate = np.zeros((H, W), bool)                         # a row of warps side by side is a way out, not a door
        for ev in a.m.events.values():
            if a.kind[ev.id] == 'warp': gate[ev.y, ev.x] = True
        for c in comps(gate):
            if len(c) < 3: gate[c[:, 0], c[:, 1]] = False
        rim_ = lambda x, y: min(x, y) <= 3 or x >= W - 4 or y >= H - 4 or gate[y, x]
        for x, y in a.exits:
            if rim_(x, y):
                c = self.snap(x, y)
                if c and all(abs(c[0] - q[0]) + abs(c[1] - q[1]) > 4 for q in exits): exits.append(c)
        doors = []
        for ev in a.m.events.values():
            if a.kind[ev.id] == 'warp' and not rim_(ev.x, ev.y): doors.append((ev.y, ev.x))
        doors += [(h[6], h[5]) for h in self.houses]
        want = []
        for y, x in doors:
            for k in range(0, 5):
                if y + k < H and ok[y + k, x] and not self.ks[y + k, x]:
                    if (y + k, x) not in want: want.append((y + k, x))
                    break
        for c in self.centres:
            q = self.snap(c[1], c[0], 6)
            if q: want.insert(0, q)
        for x, y, w_, n_, hu, hd in self.steps:                           # both ends of every flight of steps
            for c in ((y - 1, x + w_ // 2), (y + n_, x + w_ // 2)):
                if 0 <= c[0] < H and ok[c]: want.append(c)
        net = np.zeros((H, W), bool); first = exits or want[:1] or [tuple(np.argwhere(self.net)[0])]; net[first[0]] = True
        main = np.zeros((H, W), bool); side = np.zeros((H, W), bool); cost = base.copy()
        for stage, goals in ((main, list(first[1:])), (side, want)):
            goals = [g for g in goals if np.isfinite(cost[g])]
            while goals:
                p = straight(cost, net, set(goals))
                if p is None:                                            # another part of town, reached some other way
                    g = goals.pop(0); net[g] = True; continue
                for c in p: net[c] = True; stage[c] = True; cost[c] = 0.12
                line = np.zeros((H, W), bool)
                for c in p: line[c] = True
                cost = np.where(grow(line, 2) & ~net & ok, np.maximum(cost, base + 0.9), cost)
                goals = [g for g in goals if not net[g]]
        self.main_s, self.side_s = main, side; w = t.get('width', 2); self.log.append('streets %d + %d' % (main.sum(), side.sum()))
        fat = np.zeros((H, W), bool)
        def wide(m, k):
            out = m.copy(); lo = -((k - 1) // 2) if k % 2 else 0; hi = (k - 1) // 2 if k % 2 else k - 1
            for dy in range(lo, hi + 1):
                for dx in range(lo, hi + 1):
                    q = np.zeros_like(m); sy, sx = np.argwhere(m).T if m.any() else ((), ()); Y, X = np.array(sy) + dy, np.array(sx) + dx
                    g = (Y >= 0) & (Y < H) & (X >= 0) & (X < W); q[Y[g].astype(int), X[g].astype(int)] = True; out |= q
            return out
        fat = wide(main, w) | wide(side, 2)
        mouth = np.zeros((H, W), bool)                                   # the whole width of a way in
        for c in comps(a.edge & self.can, 8): mouth[c[:, 0], c[:, 1]] = True
        near = np.zeros((H, W), bool)
        for y, x in exits: near[max(0, y - 3):y + 4, max(0, x - 3):x + 4] = True
        fat |= mouth & near
        lev = self.h_open; ref = np.full((H, W), -9)                     # a street doesn't widen on to the terrace above
        pts = main | side
        if pts.any():
            _, (iy, ix) = ND.distance_transform_edt(~pts, return_indices=True); same = (lev == lev[iy, ix]) | (lev < 0) | self.st
        else: same = np.ones((H, W), bool)
        self.street = (fat & ok & same & ~self.ks | pts) | (self.square & ok)
        self.net |= pts; hold = self.st | self.square | ~same
        for g in want + exits: hold[g] = True
        may = ok & same & ~self.ks
        for _ in range(3): self.street = neat(self.street, may, hold)
        self.street &= ok

    def squares(self, ok):
        """an open square round the fountain or the well, and one for the market"""
        H, W = self.H, self.W; box = []
        for kind, pad in ((PRIDE, 2), (STALL, 1)):
            bs = []
            for n, cs in self.o.keep:
                if n in ('clump', 'rail') or not kind.search(n) or STALL.search(n) and kind is PRIDE: continue
                ys = [c[0] for c in cs]; xs = [c[1] for c in cs]; bs.append([min(xs), min(ys), max(xs), max(ys)])
            joined = True
            while joined and kind is STALL:
                joined = False
                for i in range(len(bs)):
                    for j in range(i + 1, len(bs)):
                        p, q = bs[i], bs[j]
                        if max(p[0], q[0]) - min(p[2], q[2]) <= 5 and max(p[1], q[1]) - min(p[3], q[3]) <= 4:
                            u = [min(p[0], q[0]), min(p[1], q[1]), max(p[2], q[2]), max(p[3], q[3])]
                            if u[2] - u[0] > 22 or u[3] - u[1] > 12: continue
                            bs[i] = u; bs.pop(j); joined = True; break
                    if joined: break
            for x0, y0, x1, y1 in bs:
                if kind is STALL and (x1 - x0) * (y1 - y0) < 4: continue
                box.append((x0 - pad, y0 - pad + 1, x1 + pad, y1 + pad + 1))
        for x0, y0, x1, y1 in self.t.get('squares', ()): box.append((x0, y0, x1, y1))
        self.square = np.zeros((H, W), bool); self.centres = []
        for x0, y0, x1, y1 in box:
            q = np.zeros((H, W), bool); q[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True
            for y in (y0, y1):
                for x in (x0, x1):
                    if 0 <= y < H and 0 <= x < W: q[y, x] = False
            lv = self.h_open[q & ok]; lv = lv[lv >= 0]
            if not len(lv): continue
            lv = np.bincount(lv).argmax(); q &= (self.h_open == lv) | self.ks
            if (q & ok).sum() < 8: continue
            self.square |= q; self.centres.append((min(H - 1, y1), (x0 + x1) // 2))

    def open_up(self):
        super().open_up(); land = self.can & ~(self.liquid & ~self.deck); self.street &= land; self.O |= self.street
        if self.t['fill'] == 'mesa': self.O |= land & ~self.brink          # bare country has nothing to close it in with
        k = self.t.get('green', 1.6); near = dist(self.street) <= k; self.O |= near & land & ~self.brink & (self.h_open == self.level_of(self.street))
        self.O = smooth(self.O, 2, keep=self.must | self.net | self.street, allow=land); self.O = self.flood(self.O, np.argwhere(self.net))

    def level_of(self, m):
        _, (iy, ix) = ND.distance_transform_edt(~m, return_indices=True); return self.h_open[iy, ix]

    def ways(self):
        super().ways(); lvl = self.O | self.st
        lane = self.street & lvl & ~self.wet & ~self.hot & ~self.court
        solid = lane | self.kept & grow(lane, 1)                          # the paving runs under what stands on it
        body = ND.binary_opening(np.pad(solid | self.st, 1, constant_values=True), np.ones((2, 2), bool))[1:-1, 1:-1]
        lane = lane & (body | self.main_s | self.side_s) | (self.square & self.kept & ~self.ks)
        for y, x in np.argwhere(self.st):                                # the foot and the head of a flight
            for k in (1, -1):
                Y = y + k
                if 0 <= Y < self.H and self.O[Y, x] and not self.st[Y, x]: lane[Y, x] = True
        under = self.kept & self.square & ~lane & (self.b.L[1] >= 0)       # under the fountain itself
        self.lane = lane | self.st | under & ~self.wet
        self.tallm &= ~self.lane

    # ---------------------------------------------------------------- what people put out
    def dress(self, L):
        t = self.t; rng = self.rng; H, W = self.H, self.W
        ev = np.zeros((H, W), bool)
        for e in self.a.m.events.values(): ev[e.y, e.x] = True
        self.bare = self.O & ~self.deck & ~self.court & ~self.lane & ~self.tallm & ~self.must & ~grow(ev, 1) & ~self.kept & (L[1] == 0) & (L[2] == 0) & ~self.net
        self.gardens(L); self.lamps(L, ev); self.green_trees(L, ev)
        lamp, t['lamp'] = t['lamp'], None
        try: super().dress(L)
        finally: t['lamp'] = lamp

    def furnish(self, L):
        """a town down in the rock: lamps and glowing beds along its streets, no trees"""
        self.trunk = np.zeros((self.H, self.W), bool); super().furnish(L); self.dress(L)

    def put(self, L, y, x, v):
        L[1, y, x] = v; self.bare[y, x] = False
        if self.ts['passages'][v] & 15 == 15: self.O[y, x] = False

    def gardens(self, L):
        t = self.t; rng = self.rng; bare = self.bare; H, W = self.H, self.W; fence = [4875, 4876, 4877]
        for n, x, y, w, h, dx, dy in self.houses:
            f = rng.choice(t['flowers']); front = None
            for r in range(y + h - 1, min(H, y + h + 2)):                 # the first row of open ground under its windows
                if bare[r, max(0, x):x + w].sum() >= 2: front = r; break
            style = rng.random(); hedge = rng.choice(t['hedge']) if t['hedge'] else None
            if front is not None and front <= dy + 2:
                for side in (range(dx - 2, x - 1, -1), range(dx + 2, x + w)):
                    run = []
                    for X in side:
                        if not (0 <= X < W and bare[front, X] and (self.kept[front - 1, X])): break
                        run.append(X)
                    for i, X in enumerate(run[:4]): self.put(L, front, X, f if style < 0.7 or not hedge else hedge)
            # a yard on whichever side there's room for one
            for x0 in ((x + w, x + w + 1), (x - 4, x - 5)):
                x0 = x0[0]; y0 = y + h - 3
                if rng.random() > t.get('yards', 0.55) or x0 < 0 or x0 + 4 > W or y0 < 0 or y0 + 3 > H or not bare[y0:y0 + 3, x0:x0 + 4].all(): continue
                if self.lane[y0:y0 + 4, x0:x0 + 4].any(): continue
                g = rng.choice(t['flowers'])
                for X in range(x0, x0 + 4):
                    self.put(L, y0, X, g); self.put(L, y0 + 1, X, f if t.get('fence', True) else g)
                    if t.get('fence', True): self.put(L, y0 + 2, X, fence[0 if X == x0 else 2 if X == x0 + 3 else 1])
                break

    def lamps(self, L, ev):
        """a light every eight steps, on the outside of the kerb"""
        t = self.t; nm = t.get('light') or t['lamp']
        if not nm: return
        S = np.array(K.STAMPS[nm]['layers']); lh, lw = S.shape[1:]; H, W = self.H, self.W; put = [(y + h - 1, x + w // 2) for n, x, y, cs in self.o.stamps for w, h in [(K.STAMPS[n]['w'], K.STAMPS[n]['h'])] if 'lamp' in n or 'lantern' in n]
        put = [c for c in put if 0 <= c[0] < H and 0 <= c[1] < W and self.kept[c]]
        rim = self.bare & ND.binary_dilation(self.lane, ND.generate_binary_structure(2, 1))
        for y, x in np.argwhere(rim):
            if any(abs(y - a) + abs(x - c) < t.get('step', 9) for a, c in put) or y - lh + 1 < 0 or x + lw > W or not self.bare[y, x:x + lw].all(): continue
            top = slice(y - lh + 1, y + 1); left = slice(x, x + lw)
            if (L[2, top, left] > 0).any() or (L[1, top, left] >= 384).any() or self.kept[top, left].any() or ev[top, left].any() or self.trunk[top, left].any(): continue
            for z in (1, 2): L[z, top, left] = np.where(S[z] > 0, S[z], L[z, top, left])
            self.bare[y, x:x + lw] = False; self.O[y, x:x + lw] = False; put.append((y, x))

    def green_trees(self, L, ev):
        """a few trees out on the greens, in ones and twos"""
        t = self.t; rng = self.rng; H, W = self.H, self.W; three = t['three']
        if not three: return
        want = int(t.get('shadeTrees', 1.0) * self.O.sum() / 130); put = []; wide = dist(~self.bare)
        c = [tuple(v) for v in np.argwhere(self.bare)]; rng.shuffle(c); door = {(h[6], h[5]) for h in self.houses}
        for y, x in c:
            if len(put) >= want: break
            if y < 4 or y + 2 > H or x + 3 > W or not self.bare[y:y + 2, x:x + 3].all(): continue
            if any(abs(y - a) + abs(x - b) < 7 for a, b in put): continue
            if (L[1:, y - 3:y, x:x + 3] >= 384).any() or self.kept[y - 3:y, x:x + 3].any() or ev[y - 3:y + 2, x:x + 3].any() or self.lane[y - 2:y, x:x + 3].any(): continue
            if len(set(self.ht[y - 3:y + 2, x:x + 3].reshape(-1))) > 1: continue
            self.plant(L, rng.choice(three), x, y); self.bare[y - 1:y + 2, x:x + 3] = False; self.O[y:y + 2, x:x + 3] = False; put.append((y, x))


def neat(s, may, hold):
    """take the bumps off a street's edges and fill the nicks in them"""
    for k in range(4):
        S = np.rot90(s, k).copy(); M = np.rot90(may, k); Q = np.rot90(hold, k); h, w = S.shape
        for y in range(1, h - 1):
            for want in (True, False):                                   # a bump standing on the row below, a nick cut into it
                x = 1
                while x < w - 1:
                    if S[y, x] != want: x += 1; continue
                    x1 = x
                    while x1 < w and S[y, x1] == want: x1 += 1
                    if x1 - x <= 4 and x1 < w and (S[y - 1, x:x1] != want).all():
                        if want and S[y + 1, x - 1:x1 + 1].all() and not Q[y, x:x1].any(): S[y, x:x1] = False
                        if not want and not S[y + 1, x - 1:x1 + 1].any() and M[y, x:x1].all(): S[y, x:x1] = True
                    x = x1
        s = np.rot90(S, -k)
    return s.copy()


def straight(cost, net, goals):
    """the cheapest way from the streets there are to the nearest goal that turns as little as it can"""
    H, W = cost.shape; D = ((0, 1), (1, 0), (0, -1), (-1, 0)); seen = {}; q = [(0.0, int(y), int(x), -1, None) for y, x in np.argwhere(net)]; heapq.heapify(q)
    while q:
        d, y, x, k, prev = heapq.heappop(q); key = (y, x, k)
        if key in seen: continue
        seen[key] = prev
        if (y, x) in goals and not net[y, x]:
            out = []; cur = key
            while cur is not None: out.append(cur[:2]); cur = seen[cur]
            return out
        for j, (dx, dy) in enumerate(D):
            if k >= 0 and (j + 2) % 4 == k: continue
            Y, X = y + dy, x + dx
            if not (0 <= Y < H and 0 <= X < W) or not np.isfinite(cost[Y, X]) or net[Y, X] and k < 0 or (Y, X, j) in seen: continue
            heapq.heappush(q, (d + cost[Y, X] + (4.0 if k >= 0 and j != k else 0), Y, X, j, key))
    return None
