"""inside34.py: a drawing board for the small rooms, on the sheet they're already on (tileset 34, Prismfall Interior).  (Aspen 2027-01-02)

Why it's here: sketch.py and indoors.py only know the big sheet (PF Rejuv, tilesets 50 to 66).  The beds, stoves, sinks, tables and shelves are on the other one, and so are the walls and floors the wl_ and fl_ pieces came from.
On this sheet 505 is a brown floor, not the see-through stop, so anything that lays 505 draws a floor tile over the wall.  1176 is the stop here.

It decides nothing.  The map's file says what goes on every square; this puts the floor down, stands the wall up behind it, runs the top of the wall round the outside, and lays one thing over another in the order they're written.

    from natural.inside34 import *
    f = plan(20, 16); box(f, 'k', 3, 5, 9, 9)                       # a letter for every kind of floor; ' ' is the dark
    h = Inside(20, 16); h.room(f, dict(k=(BEIGE, 512)), BEIGE)      # letter: (which wall, which floor); then the wall whose top edge runs round the whole plan
    h.lay(4054, 2, 3, 3, 4)                                         # a block of the sheet: first number, how wide, how high, and the square its top left corner goes on
    h.at(3672, (4, 8), (5, 8))                                      # one tile, on each of these squares
    h.rug(5411, 6, 6, 8, 8)                                         # a rug of nine pieces, its first number and its two corners
    h.life('YAMPER', 5, 7, 'sleeps', why='...')
Everything a map needs to be proved is on h, as it is with sketch.py."""
import os, sys
import numpy as np
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if _p not in sys.path: sys.path.insert(0, _p)
from natural.sketch import Sketch, RD
TID, STOP = 34, 1176
# the walls, by the first number of their set.  They're all laid out the same way: a ring of edges, then the face and the foot of the wall itself, left, middle and right
SLATE, MAUVEBRICK, REDBRICK, BOARDS, BLUESTEEL, TENTRED, BEIGE, TIMBER, MINT, TEAL, BLUEPANEL, STEEL, WHITEPANEL, GOTHIC, REDBAND, WHITEBRICK, AMBER, TENTBLUE, BROWNBRICK, DRIFT = (
    1192, 1368, 1408, 1440, 1472, 1504, 1544, 1576, 1624, 1672, 1704, 1736, 1768, 1800, 1832, 1864, 1896, 1928, 5160, 5232)
# which square of the ring goes where, by the sides the room is on: north, south, west, east
EDGE = {(1, 0, 0, 0): 17, (0, 1, 0, 0): 1, (0, 0, 1, 0): 10, (0, 0, 0, 1): 8, (1, 0, 1, 0): 3, (1, 0, 0, 1): 5, (0, 1, 1, 0): 11, (0, 1, 0, 1): 13, (0, 0, 1, 1): 14, (1, 0, 1, 1): 6, (0, 1, 1, 1): 15, (1, 1, 0, 0): 17, (1, 1, 1, 0): 3, (1, 1, 0, 1): 5, (1, 1, 1, 1): 6}
CORNER = {(1, 0, 0, 0): 0, (0, 1, 0, 0): 2, (0, 0, 1, 0): 16, (0, 0, 0, 1): 18, (1, 1, 0, 0): 7, (0, 0, 1, 1): 22}                 # only a corner touches: south-east, south-west, north-east, north-west


def plan(W, H): return np.full((H, W), ' ')
def box(f, k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k


class Inside(Sketch):
    def __init__(self, W, H, tid=TID, stop=STOP):
        self.W, self.H, self.tid, self.stop = W, H, tid, stop; self.ops = []; self.alive = []; self.people = []; self.items = []; self.doorways = []; self.bad = []; self.deep = []; self.ridges = False; self.open = np.zeros((H, W), bool); self.base = np.zeros((3, H, W), np.int64); self.shutout = set()

    # ---- the room itself
    def room(self, f, ROOM, trim, high=2):
        """trim can be a dictionary instead, square of the ring -> number, for a sheet that lays its edges out some other way (the theatre's, tileset 54, whose stop is 1920).
        ROOM: letter -> (wall, floor) or (wall, floor, how high).  The floor is a number, a list to take in turn, a function (x, y) -> number, or nine() for one with a border"""
        W, H = self.W, self.H; L = self.base; wall = {}; self.f = f; self.open = f != ' '
        for y, x in np.argwhere(self.open):
            k = ROOM[f[y, x]]
            for j in range(k[2] if len(k) > 2 else high):
                if y - 1 - j < 0 or self.open[y - 1 - j, x]: break
                wall.setdefault((int(x), int(y) - 1 - j), (f[y, x], j, k[2] if len(k) > 2 else high))
        self.wall = wall; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(self.open[y, x] or (x, y) in wall)
        floor = lambda x, y: self.floorof(ROOM[f[y, x]][1], f, x, y)
        for y in range(H):
            for x in range(W):
                if self.open[y, x]: L[0, y, x] = floor(x, y); continue
                if (x, y) in wall:
                    k, j, n = wall[x, y]; b = ROOM[k][0]; same = lambda c: (c, y) in wall and ROOM[wall[c, y][0]][0] == b and (wall[c, y][1] == 0) == (j == 0)
                    if callable(b): L[0, y, x] = b(x, y, j, n); continue
                    a = 23 if not same(x - 1) and not same(x + 1) else 19 if not same(x - 1) else 21 if not same(x + 1) else 20; L[0, y, x] = b + a + (8 if j == 0 else 0); continue
                side = tuple(int(ins(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
                if any(side): t = EDGE[side]
                else: t = CORNER.get(tuple(int(ins(*q)) for q in ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))), 9)
                if isinstance(trim, dict): L[0, y, x] = trim[t]; continue
                if t in (3, 5, 6, 17):                                                                 # the floor runs on under the near wall's edge
                    g = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y)) if 0 <= q[0] < W and q[1] >= 0 and self.open[q[1], q[0]]), None)
                    L[0, y, x], L[1, y, x] = (floor(*g) if g else trim + 9), trim + t
                else: L[0, y, x] = trim + t

    @staticmethod
    def floorof(F, f, x, y):
        if callable(F): return F(x, y)
        if isinstance(F, int): return F
        return F[(x * 7 + y * 3) % len(F)]

    # ---- what's in it, in the order it's put down
    def at(self, t, *where):
        for x, y in where: self.ops.append((x, y, t))
    def lay(self, t, w, n, x, y, skip=()):
        """a block of the sheet, w wide and n high, from number t.  skip: squares of it to leave out, (column, row)"""
        for j in range(n):
            for i in range(w):
                if (i, j) not in skip: self.ops.append((x + i, y + j, t + j * 8 + i))
    def rows(self, x, y, *rows):
        """a thing whose squares don't lie together on the sheet: its numbers row by row, 0 for nothing"""
        for j, r in enumerate(rows):
            for i, t in enumerate(r):
                if t: self.ops.append((x + i, y + j, t))
    def rug(self, t, x0, y0, x1, y1):
        """nine pieces: corners, sides, middle"""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.ops.append((x, y, t + 8 * (0 if y == y0 else 2 if y == y1 else 1) + (0 if x == x0 else 2 if x == x1 else 1)))
    def floor(self, t, *where):
        for x, y in where: self.base[0, y, x] = t
    def shut(self, *where): self.shutout |= set(where)

    _cov = {}
    def solid_ink(self, t):
        """nothing shows through it"""
        if t not in self._cov:
            if not self._cov.get('sheet') is not None or self._cov.get('tid') != self.tid:
                from PIL import Image
                Image.MAX_IMAGE_PIXELS = None; self._cov.clear(); self._cov['tid'] = self.tid; self._cov['sheet'] = np.array(Image.open(RD.gfx('Tilesets', RD.tilesets()[self.tid]['tileset_name'])).convert('RGBA'))[:, :, 3]
            a = self._cov['sheet']; i = t - 384; self._cov[t] = t >= 384 and bool((a[i // 8 * 32:i // 8 * 32 + 32, i % 8 * 32:i % 8 * 32 + 32] > 250).all())
        return self._cov[t]

    def paint(self):
        L = self.base.copy(); self.deep = []; ts = RD.tilesets()[self.tid]; P, Q, T = ts['passages'], ts['priorities'], ts['terrain_tags']
        for x, y, t in self.ops:
            if not (0 <= x < self.W and 0 <= y < self.H): continue
            if not L[1, y, x]: L[1, y, x] = t
            elif not L[2, y, x]: L[2, y, x] = t
            elif self.solid_ink(int(L[1, y, x])): L[0, y, x], L[1, y, x], L[2, y, x] = L[1, y, x], L[2, y, x], t
            else: self.deep.append((x, y))
        beside = lambda x, y: any(0 <= a < self.W and 0 <= b < self.H and self.open[b, a] and (a, b) not in self.shutout for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        def walks(x, y):
            for z in (2, 1, 0):
                t = int(L[z, y, x])
                if not t or T[t] == 13: continue
                if T[t] in (5, 6, 7, 8, 9): return beside(x, y)                                         # water's shut already, but not to somebody who can swim: where you could step off into it, there's a stop
                if P[t] & 15 == 15: return False
                if Q[t] == 0: return True
            return True
        for y in range(self.H):
            for x in range(self.W):
                if (not self.open[y, x] or (x, y) in self.shutout) and walks(x, y):                     # what isn't floor is shut
                    if not L[2, y, x]: L[2, y, x] = self.stop
                    elif not L[1, y, x]: L[1, y, x] = self.stop
                    elif self.solid_ink(int(L[1, y, x])): L[0, y, x], L[1, y, x] = L[1, y, x], self.stop
                    else: self.deep.append((x, y))
        self.L = self.out = L; self.cl = np.zeros((self.H, self.W), bool); return L


def nine(t, x0, y0, x1, y1):
    """a floor with its own border, laid from corner to corner of a room"""
    return lambda x, y: t + 8 * (0 if y <= y0 else 2 if y >= y1 else 1) + (0 if x <= x0 else 2 if x >= x1 else 1)


def done(h):
    """python3 NAME_ID.py OUT.png 1"""
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
