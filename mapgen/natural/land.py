"""land.py - high ground the way the games build it (Claude 2026-12-28).  Read out of Emerald, Rejuvenation's Goldenleaf and Tectonic, piece by piece.

One step up is ONE tile of rock, drawn on the high side of the line, all the way round: a lit wall on the west, a dark one on the east, a face to the
south, a thin rim to the north.  A tall cliff is several of those lines side by side.  A line never just stops: it goes round, runs off the map or into
more rock.  Where a stream crosses a line there's a fall exactly that many rows tall; where a path crosses, that many rows of steps.

You give the heights (Land.level: for every level, the last row it reaches south, column by column); nothing here decides them."""
from natural.hand import *

N9 = 'nw n ne w c e sw s se'.split()
def fam(b):
    """the rock sets that lie on the sheet as 8 by 6 blocks"""
    o = lambda *a: [b + i for i in a]
    return dict(rock=dict(zip(N9, o(0, 1, 2, 8, 9, 10, 16, 17, 18)), ise=b + 3, isw=b + 4, ine=b + 23, inw=b + 22),
                grass=dict(zip(N9, [*o(24, 25, 26, 32), 0, *o(34, 40, 41, 42)]), ise=b + 6, isw=b + 7, ine=b + 14, inw=b + 15), door=b + 5, heap=(b + 30, b + 31), big=(b + 35, b + 36, b + 43, b + 44))
PALE, DARK = fam(10448), fam(10520)
def rock(name): return fam(K.STAMPS['rk_' + name]['layers'][1][0][0])                               # ice basalt sand rust slate moss bone night brown grey chalk (tools/art/hand_bits.py)
SNOW = dict(rock=dict(zip(N9, (8352, 8353, 8354, 8360, 8361, 8362, 8368, 8369, 8370)), ise=8355, isw=8356, ine=8363, inw=8364), grass=dict(zip(N9, (8376, 8377, 8378, 8384, 0, 8386, 8392, 8393, 8394)), ise=8371, isw=8372, ine=8379, inw=8380))
RED = dict(rock=dict(zip(N9, (5109, 5110, 5111, 5117, 5118, 5119, 5125, 5126, 5127)), ise=5134, isw=5135, ine=5136, inw=5138), grass=dict(zip(N9, (5069, 5070, 5071, 5077, 0, 5079, 5085, 5086, 5087)), ise=5053, isw=5054, ine=5061, inw=5062))
EARTH = dict(grass=dict(zip(N9, (6108, 6109, 6110, 6116, 0, 6118, 6124, 6125, 6126)), ise=6133, isw=6134, ine=6149, inw=6150))
STEPS = dict(stone=tuple(K.P1('st_dark%d' % i) for i in range(3)), white=(563, 564), red=(13952, 13953, 13954), wood=(5099, 5100, 5101))              # one tile tall, any width: left, middle, right
PIER = (tuple(K.P1('pr_beam%d' % i) for i in range(3)), (4280, 4281, 4282), (4288, 4289, 4290), tuple(K.P1('pr_leg%d' % i) for i in range(3)))        # a timber bridge: beam, deck, deck, legs in the water
LEDGE = dict(w=12929, e=12931, sw=12937, s=12938, se=12939, endw=12920, ende=12924)


class Land(Hand):
    def __init__(self, W, H, tid, rock, seed=1, water=None):
        super().__init__(W, H, tid, 'rock', seed, None, water); self.F = rock; self.rocky = np.zeros((H, W), bool); self.floor = None; self.flights = []; self.piers = []; self.mouths = [];

    # ---- heights: level(n, (x0, x1, y), ...): columns x0..x1 are at least n high down to row y
    def level(self, n, *runs):
        for x0, x1, y in runs: self.ht[:y + 1, x0:x1 + 1] = np.maximum(self.ht[:y + 1, x0:x1 + 1], n)
    def raise_(self, n, m): self.ht[m] = np.maximum(self.ht[m], n)
    def flight(self, x, y, w=2, n=1, kind='red'): self.flights.append((x, y, w, n, kind))
    def pier(self, x0, x1, y):
        """a bridge from bank to bank with its deck on rows y and y+1: the beam lies on the row above, the legs stand in the row below"""
        self.piers.append((x0, x1, y))
    def mouth(self, x, y): self.mouths.append((x, y))                                                 # a way into the rock, in the face itself
    def ledge(self, *cells):
        """cells: (x, y, piece); you jump the way the drop faces"""
        for x, y, k in cells: self.tile(LEDGE[k], (x, y))

    def settle(self):
        """no two neighbours more than one apart: what is too high comes down to meet the low ground"""
        while True:
            p = np.pad(self.ht, 1, constant_values=99); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
            if (self.ht <= m).all(): return
            self.ht = np.minimum(self.ht, m)

    def roles(self):
        H, W = self.ht.shape; p = np.pad(self.ht, 1, mode='edge'); R = {}; self.bad = []
        for y in range(H):
            for x in range(W):
                h = self.ht[y, x]; q = p[y:y + 3, x:x + 3]
                if h - q.min() > 1: self.bad.append((x, y, int(h - q.min())))
                N, S, A, E = q[0, 1] < h, q[2, 1] < h, q[1, 0] < h, q[1, 2] < h
                if N and S or A and E: self.bad.append((x, y, 'thin'))
                k = ('sw' if S and A else 'se' if S and E else 's' if S else 'nw' if N and A else 'ne' if N and E else 'n' if N else 'w' if A else 'e' if E
                     else 'ise' if q[2, 2] < h else 'isw' if q[2, 0] < h else 'ine' if q[0, 2] < h else 'inw' if q[0, 0] < h else None)
                if k: R[(x, y)] = k
        return R

    def rock(self, L, wet):
        """ink the lines; hand back the cells they take and the falls"""
        R = self.roles(); fl = np.zeros((self.H, self.W), bool); n = self.rng.randint(0, 20, (self.H, self.W))
        if self.floor is not None:                                                                    # indoors the ground is a cave floor
            for y, x in np.argwhere(self.ht == 0): L[0, y, x] = self.floor[0 if n[y, x] < 12 else 1 + n[y, x] % (len(self.floor) - 1)]
        for y in range(self.H):
            for x in range(self.W):
                r = R.get((x, y)); top = 'rock' if self.rocky[y, x] else 'grass'
                if self.rocky[y, x] and not r: L[0, y, x] = self.F['rock']['c']
                if not r: continue
                if wet[y, x]:
                    if r == 's': fl[y, x] = True
                    else: self.bad.append((x, y, 'water on a ' + r))
                    continue
                dx = {'e': 1, 'w': -1}.get(r[-1], 0) if r not in ('n', 's') else 0; dy = 1 if 's' in r else -1 if 'n' in r else 0; a, b = min(max(x + dx, 0), self.W - 1), min(max(y + dy, 0), self.H - 1)
                if self.rocky[b, a]: L[0, y, x] = self.F['rock']['c']
                elif self.floor is not None and self.ht[b, a] == 0: L[0, y, x] = self.floor[0]
                L[1, y, x] = self.F[top][r]
        for x, y, w, n, kind in self.flights:
            t = STEPS.get(kind) or tuple(K.P1('st_%s%d' % (kind, i)) for i in range(3))
            for j in range(n):
                for i in range(w): R.pop((x + i, y + j), None); L[1, y + j, x + i] = 0; L[2, y + j, x + i] = t[0 if i == 0 else -1 if i == w - 1 else 1]
        for x, y in self.mouths: L[1, y, x] = self.F['door']
        return R, fl

    def late(self, L):
        for x0, x1, y in self.piers:
            for j, r in enumerate(PIER):
                for x in range(x0, x1 + 1): L[2, y - 1 + j, x] = r[0 if x == x0 else 2 if x == x1 else 1]
