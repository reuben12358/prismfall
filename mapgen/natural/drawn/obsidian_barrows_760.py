"""The Obsidian Barrows (760).
1. What it is: a street of the dead.  Ranks of black mounds, every one with its door to the south, and where the door should be there's a mirror, and in the mirror there's the sky.
2. The one big thing: the ranks.  They go up the slope a terrace at a time and right across the map, and they don't stop where you have to: they go on below the east road where nobody's buried any more, and on the
   far side of the glass, and under it.  The glass ran down from the north the day the Prism fell, and set.  It's black and flat and the stars are in it, and it's over the west end of every rank.
3. Who lives here: what keeps watch, and what came a long way to see somebody.  Nothing here is wild so much as waiting.
4. Small places: the one that's being made ready, with its mirror still in a sheet; the one that's been broken, from the inside; the one with candles; the long one with six in it; the old ones who walked here from the
   bone sands to stand in front of one of theirs; and out on its own rock the mirror with nothing behind it, where it's noon.
Heights: 1 the lowest rank and the old field, then 2, 3, and 4 the street along the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 88, 58; P1 = K.P1


class Glass(Sketch):
    """Ground with a sheet of black glass let into it: where the two meet there's one line of rock and no more, and the sky the game puts behind the map is what you see in the glass."""
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            n, s, w, e = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if s and w else 'se' if s and e else 's' if s else 'nw' if n and w else 'ne' if n and e else 'n' if n else 'w' if w else 'e' if e
                 else 'ise' if low[1, 1] else 'isw' if low[-1, 1] else 'ine' if low[1, -1] else 'inw' if low[-1, -1] else None)
            if k: R[(int(x), int(y))] = k
        return R
    def settle(self):
        S = self.sky
        while True:
            p = np.pad(np.where(S, 99, self.ht), 1, constant_values=99); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
            if (self.ht <= m)[~S].all(): return
            self.ht = np.where(S, self.ht, np.minimum(self.ht, m))
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); near = ND.binary_dilation(self.sky, np.ones((3, 3))); F = self.F['rock']
        for (x, y), k in R.items():
            if near[y, x] and k in ('nw', 'ne', 'sw', 'se'): L[0, y, x], L[1, y, x] = 0, F[k]
        return R, fl
    def meet(self, x, y, w, n, reach=1): super().meet(x, y, w, n, 1)                                  # the terraces are too narrow here for the street to run straight for longer
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.over:
            if 0 <= x < self.W and 0 <= y < self.H: L[z, y, x] = t


d = Canvas(W, H, "'"); R = lambda *p: d.area('.', *p)
# ---- the slope; the rock with the lone mirror and the neck of land out to it; the rock with the standing stone, and the way over; the far shore
R((25, 21), (33, 18), (43, 19), (51, 18), (60, 17), (66, 16), (76, 16), (83, 17), (89, 15), (89, 59), (11, 59), (12, 54), (14, 49), (15, 44), (18, 40), (20, 35), (23, 31), (24, 27))
R((4, 22), (7, 18), (10, 17), (15, 17), (17, 18), (18, 23), (20, 25), (26, 25), (26, 31), (19, 31), (16, 32), (14, 33), (10, 33), (7, 32), (4, 28))
R((35, 7), (39, 4), (44, 2), (52, 2), (57, 5), (60, 9), (59, 14), (54, 16), (52, 16), (52, 21), (43, 21), (43, 16), (39, 15), (34, 12))
R((67, -1), (67, 3), (70, 6), (78, 8), (84, 6), (89, 7), (89, -1)); R((-1, -1), (18, -1), (17, 4), (12, 7), (5, 7), (3, 10), (-1, 11))
# ---- wood, where the low end of the ranks runs out
d.area('#', (57, 47), (62, 48), (64, 52), (63, 59), (51, 59), (55, 56), (57, 54), on='.')
# ---- Antumbra's street comes up from the south and Ossaria's from the east, each in its own stone, and they meet at the top.  The sand came with nobody
r = lambda w, *p: d.run('_', w, *p, on='.')
r(5, (34, 60), (34, 53), (36, 51), (36, 46), (38, 45), (42, 41), (42, 37), (44, 33), (44, 28)); r(5, (44, 29), (47, 25), (47, 13)); d.area('_', (43, 10), (52, 10), (52, 13), (50, 15), (45, 15), (43, 13), on='.'); r(4, (45, 29), (52, 29))
r(3, (44, 28), (36, 28), (30, 27)); r(2, (31, 27), (27, 28)); d.run('=', 4, (92, 28), (81, 28), (76, 27), (66, 28), (57, 29), (53, 29), on='.'); d.area('=', (65, 25), (78, 25), (79, 28), (66, 29), on='.')
d.area('+', (36, 25), (41, 25), (42, 26), (41, 27), (36, 27), on='.'); d.area('+', (6, 26), (10, 26), (12, 28), (10, 30), (6, 29), on='.'); d.area('+', (62, 21), (64, 20), (64, 26), (60, 26), (60, 24), on='.'); d.area('+', (80, 25), (84, 25), (84, 26), (80, 26), on='.')
# ---- what grows on graves
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (13, 54), (16, 56), (16, 59), (11, 59)); G('b', (24, 55), (30, 56), (30, 59), (22, 59)); G('b', (41, 56), (50, 56), (51, 59), (40, 59)); G('b', (17, 46), (20, 45), (20, 48), (16, 49)); G('b', (46, 46), (54, 46), (54, 47), (47, 47)); G('b', (26, 21), (29, 19), (35, 19), (34, 21), (27, 22)); G('b', (59, 18), (64, 17), (64, 21), (61, 20)); G('b', (78, 18), (83, 18), (82, 24), (79, 22))
G('v', (31, 49), (33, 49), (33, 53), (31, 53)); G('v', (46, 32), (48, 32), (48, 35), (46, 35)); G('v', (36, 6), (43, 4), (43, 7), (39, 9), (36, 11)); G('v', (53, 5), (57, 6), (59, 9), (55, 10)); G('v', (13, 18), (17, 19), (17, 24), (14, 23)); G('v', (12, 30), (17, 29), (18, 31), (13, 33)); G('v', (29, 32), (30, 32), (30, 37), (28, 37))
G('b', (66, 35), (74, 34), (84, 34), (89, 35), (89, 37), (76, 37), (70, 38), (64, 40)); G('v', (64, 42), (71, 43), (72, 46), (66, 48), (63, 46)); G('b', (80, 43), (89, 44), (89, 46), (81, 47)); G('b', (65, 50), (76, 51), (78, 53), (66, 53)); G('v', (82, 51), (89, 50), (89, 54), (83, 54)); G('b', (64, 56), (89, 56), (89, 59), (64, 59))
G('b', (69, -1), (89, -1), (89, 2), (72, 2)); G('b', (-1, 2), (4, 2), (3, 7), (-1, 8))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Glass(W, H, 60, rock('basalt'), "0-57| 1", COVER, KEY, wood=['x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'warm'), ('patch', 'cs_wet_')], steps='basalt', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.ridges = True; h.over = []
edge(h, 4, (0, 31), (39, 30), (48, 31), (55, 31), (64, 31), (71, 30), (79, 31)); edge(h, 3, (0, 38), (30, 39), (47, 39), (63, 32), (72, 31), (79, 32)); edge(h, 2, (0, 47), (26, 48), (45, 48), (53, 47), (62, 40), (64, 33), (72, 32), (79, 33))
h.level(4, (0, 19, 36))
h.settle()
h.flight(42, 30, 5, 1, 'basalt'); h.flight(40, 39, 5, 1, 'basalt'); h.flight(34, 48, 5, 1, 'basalt')
BL = rock('basalt'); SHEEN = [P1('gd_sheen%d' % i) for i in range(4)]; DARK = P1('L_m3a')
def mound(x, y, w, top, face, holes=(), bare=True):
    """a barrow, cut out of the one rock: a back `top` rows deep and a front `face` rows high, with holes (x, y, w, h) left in the front of it.  bare=False: so old the ground's grown over it"""
    F = BL['rock' if bare else 'grass']; n = top + face; g = [[0] * w for _ in range(n)]
    for j in range(n):
        for i in range(w):
            s = 'w' if i == 0 else 'e' if i == w - 1 else ''; k = ('n' if j == 0 else 's' if j == n - 1 else '') + s; g[j][i] = F['s' if j >= top and not s else k or 'c'] or 0
    for a, b, c, e in holes:
        for j in range(b, b + e):
            for i in range(a, a + c): g[j - y][i - x] = 0
    name = 'ok_mound_%d_%d' % (x, y); K.STAMPS[name] = dict(w=w, h=n, layers=[[[0] * w for _ in range(n)], g, [[0] * w for _ in range(n)]]); h.put(name, x, y)
def mirror(x, y, w=2, n=2, lit=(0, 3)):
    """the sky, let into the front of a barrow, and what light there is on it"""
    for j in range(n):
        for i in range(w): k = j * w + i; h.over += [(0, x + i, y + j, 0), (1, x + i, y + j, SHEEN[k % 4] if k in lit else 0), (2, x + i, y + j, 505)]
    return x, y, w, n
def dark(x, y, w, n): h.over += [(z, x + i, y + j, t) for j in range(n) for i in range(w) for z, t in ((0, DARK), (1, 0), (2, 505))]; return x, y, w, n
def drowned(x, y, w, top, face):
    """as much of one as the glass left out"""
    n = top + face; F = BL['rock']; h.over += [(z, x + i, y + j, t) for j in range(n) for i in range(w) for z, t in ((0, 0), (1, 505), (2, F[('s' if j >= top else 'n' if j == 0 else '') + ('w' if i == 0 else 'e' if i == w - 1 else '') or 'c']))]
def post(*at): [h.put('nr_col', x, y) for x, y in at]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the top rank, along the street.  The second of them has no mirror: it's open, and the sand's running out of it.  The fourth is one family, six of them, in one long house
mound(27, 21, 7, 2, 3, [mirror(29, 24, 3)]); post((28, 24), (32, 24))
mound(35, 20, 7, 2, 3, [(38, 24, 1, 1)]); post((37, 23), (39, 23))
mound(52, 20, 8, 2, 3, [mirror(54, 23, 4, 2, (0, 5, 3))]); post((53, 23), (58, 23))
mound(64, 19, 15, 3, 3, [mirror(66, 23, 1, 2, (0,)), mirror(68, 23, 1, 2, (1,)), mirror(70, 23, 1, 2, (0,)), mirror(72, 23, 1, 2, ()), mirror(74, 23, 1, 2, (0,)), mirror(76, 23, 1, 2, (1,))]); post((65, 23), (67, 23), (69, 23), (71, 23), (73, 23), (75, 23), (77, 23))
mound(82, 20, 8, 2, 3, [mirror(84, 23, 3)]); post((83, 23), (87, 23))
# ---- the third.  Somebody still comes to the one with candles
mound(21, 32, 7, 2, 3, [mirror(23, 35, 3, 2, (3, 2))]); post((22, 35))
mound(30, 32, 8, 2, 3, [mirror(32, 35, 4, 2, (0, 5, 7))]); post((31, 35), (36, 35))
mound(48, 32, 6, 2, 3, [mirror(50, 35, 2)]); P(('mn_candelabra', 49, 35), ('mn_candelabra', 52, 35)); h.tile('mn_petals', (50, 37), (51, 37), (49, 37)); P(('pf_stonebench', 50, 38))
mound(55, 32, 7, 2, 3, [mirror(57, 35, 3, 2, (1, 3))]); post((56, 35), (60, 35))
# ---- the second.  One being got ready, its mirror not in yet; and one broken, and all the glass is on the outside
mound(16, 40, 7, 2, 3, [mirror(18, 43, 3, 2, (0, 4))]); post((17, 43), (21, 43))
mound(26, 40, 8, 2, 3, [dark(28, 43, 4, 2)]); post((27, 43), (32, 43)); P(('mn_sheet_tall', 33, 45), ('mn_sheet_table', 28, 45), ('hb_cask', 26, 44), ('hb_keg', 27, 45), ('gw_rack', 23, 43), ('cv_lamp_on', 30, 44))
mound(46, 40, 7, 2, 3, [mirror(48, 43, 3, 2, (0, 5))]); post((47, 43), (51, 43))
mound(54, 40, 7, 2, 3, [dark(56, 43, 3, 2)]); post((55, 43)); h.tile('cr_grey_c', (56, 45), (59, 46)); P(('cr_grey_e', 58, 44), ('cr_grey_e', 55, 45)); h.tile('mn_shards', (57, 45), (57, 46), (58, 46), (54, 46), (55, 47), (59, 45), (53, 46)); P(('nr_colfall', 51, 47))
# ---- the first.  Bone either side of one of them.  And at the end there's one missing
mound(15, 49, 7, 2, 3, [mirror(17, 52, 3, 2, (0, 5))]); P(('pf_whalebone', 14, 52), ('pf_whalebone', 22, 52))
mound(24, 49, 7, 2, 3, [mirror(26, 52, 3, 2, (2, 3))]); post((25, 52), (29, 52))
mound(40, 49, 8, 2, 3, [mirror(42, 52, 4, 2, (0, 5, 3))]); post((41, 52), (46, 52))
P(('nr_col', 49, 52), ('nr_col', 54, 52), ('nr_ruin', 51, 49)); h.tile('nt_rocks_s0', (50, 51), (54, 50)); h.tile('nt_rocks_s2', (53, 51))
# ---- the old field.  There's no way down to it and nobody asks for one
mound(66, 37, 8, 2, 2, [mirror(69, 39, 2, 2, (0,))], False); mound(76, 36, 8, 2, 3, [mirror(79, 39, 2, 2, (3,))], False); mound(85, 38, 8, 2, 2, [], False)
mound(64, 45, 6, 2, 2, [], False); mound(73, 44, 8, 2, 3, [dark(76, 47, 2, 2)], False); mound(83, 45, 7, 2, 2, [mirror(86, 47, 2, 2, (0,))], False)
mound(67, 52, 8, 2, 3, [mirror(70, 55, 2, 2, (3,))], False); mound(78, 52, 7, 2, 2, [], False)
T('x_dead_ash', (79, 35), (68, 44), (74, 43), (71, 51), (87, 51), (66, 34), (85, 43), (81, 56), (64, 54))
P(('nr_colfall', 80, 49), ('pf_roadstone', 74, 41), ('pf_roadstone', 65, 41), ('pf_roadstone', 77, 55))
# ---- under the glass, and over on the far side of it
drowned(9, 38, 7, 2, 1); drowned(5, 45, 7, 2, 1); drowned(-3, 40, 7, 2, 1); drowned(4, 51, 6, 1, 1); drowned(-2, 53, 4, 2, 1)
mound(71, -1, 8, 2, 3, [mirror(73, 2, 4, 2, (0, 5))]); mound(81, -2, 7, 2, 3, [mirror(83, 1, 3, 2, (3,))]); mound(5, -2, 8, 2, 3, [mirror(7, 1, 4, 2, (0, 6))]); mound(-3, 1, 7, 2, 3, [mirror(-1, 4, 3, 2, (2,))]); T('x_dead_ash', (14, 1), (69, 1), (80, 4))
# ---- the standing stone.  One mirror and no grave: it's for everybody
mound(45, 3, 5, 2, 5, [mirror(46, 6, 3, 4, (0, 4, 8, 11, 7))]); post((43, 8), (51, 8), (41, 11)); P(('nr_colfall', 53, 11), ('fw_brazier', 44, 9), ('fw_brazier', 50, 9)); post((44, 16), (50, 16), (44, 19), (50, 19))
P(('wr_bones1', 37, 12), ('x_boulder_basalt', 36, 9), ('x_boulder_basalt', 56, 9))
# ---- the mirror with no tomb behind it, where it's noon; and a hole in the sand
NOON = P1('gd_ice_00'), rock('sand')['rock']['c']
h.over += [(z, 10 + i, 20 + j, t) for i in range(3) for j in (0, 1) for z, t in ((0, NOON[j]), (1, SHEEN[3] if (i, j) == (2, 0) else 0), (2, 505))]; post((9, 20), (13, 20))
mound(5, 23, 7, 1, 2, [(8, 25, 1, 1)])
h.tile('pf_stepstone0', (24, 28), (20, 28)); h.tile('pf_stepstone1', (22, 27), (18, 27))
# ---- a light at every stair, and the signs
P(('fw_brazier', 33, 49), ('fw_brazier', 39, 49), ('fw_brazier', 39, 40), ('fw_brazier', 45, 40), ('fw_brazier', 41, 31), ('fw_brazier', 47, 31), ('pf_signpost', 38, 51), ('pf_roadstone', 43, 28), ('pf_signpost', 80, 26), ('pf_roadstone', 26, 26))
# ---- the light on the glass.  It lies in long streaks, all one way, and that's how you can tell it isn't the sky
def streak(*at): h.over += [t for x, y, n in at for k in range(n) for t in ((2, x + 2 * k + 1, y - 2 * k, SHEEN[0]), (2, x + 2 * k, y - 2 * k + 1, SHEEN[1]))]
streak((25, 15, 3), (28, 15, 2), (22, 9, 2), (61, 12, 2), (63, 13, 3), (72, 13, 2), (3, 36, 1), (12, 48, 1), (1, 49, 2), (4, 49, 1), (6, 14, 1), (30, 6, 1), (82, 12, 1))
h.over += [(2, x, y, SHEEN[2]) for x, y in ((33, 14), (20, 14), (78, 11), (2, 27), (13, 43), (8, 56), (62, 4))]
# ---- who keeps watch, and who came
L = h.life
L('GOLETT', 32, 37, face='down', why="one either side of the door, that's how it was left")
L('GOLETT', 35, 37, face='up', why="the other one.  Has turned round to look in the mirror, and it's been a while")
L('GREAVARD', 53, 37, 'sleeps', face='left', why="the big one's.  Comes for the candles")
L('GREAVARD', 57, 38, face='up', why="hasn't seen itself before")
L('MIMIKYU', 48, 37, face='right', why="stands well back from the candles, and from everybody")
L('DONPHAN', 17, 55, face='up', why="walked from the far side of Ossaria.  There's one of theirs in that one")
L('DONPHAN', 20, 55, face='up', why="walked from the far side of Ossaria")
L('PHANPY', 18, 56, face='right', why="wants to know how long")
L('DUSCLOPS', 26, 55, 'walks', [(30, 55), (42, 55), (46, 55), (42, 55), (30, 55)], face='right', why="counts the doors.  Goes back and counts them again")
L('DUSKULL', 25, 54, 'walks', [(29, 54), (41, 54), (45, 54), (41, 54), (29, 54)], face='right', why="counts after it")
L('COFAGRIGUS', 51, 53, face='down', why="there's one missing in this rank.  It's standing in for it")
L('YAMASK', 43, 54, face='up', why="looking for the one that goes with the mask")
L('SABLEYE', 60, 46, face='up', why="eats glass") ; L('SABLEYE', 54, 45, 'bolts', face='right', why="eats glass, but not if you're watching")
L('LIEPARD', 39, 43, 'sleeps', face='left', why="the brazier's warm")
L('GARDEVOIR', 56, 25, face='up', why="comes every night.  In the mirror there are two of them")
L('XATU', 56, 21, face='down', why="stands on the roof of it with one eye on what was and one on what's coming")
L('BALTOY', 69, 25, face='down', why="spins in front of the second mirror"); L('BALTOY', 73, 25, face='down', why="spins in front of the fourth.  The other way")
L('SIGILYPH', 82, 18, 'flies', [(60, 28), (48, 24), (66, 27)], face='left', why="flies the street end to end, as it was told to, by a city that isn't there")
L('SANDYGAST', 40, 26, face='down', why="came out with the sand")
L('PALOSSAND', 7, 28, face='down', why="It's built itself on the only beach there is")
L('GOTHITELLE', 40, 8, face='up', why="reads the stars in the glass, because up there they move")
L('INKAY', 26, 13, 'flies', [(22, 16), (30, 14), (31, 9), (24, 9)], face='left', why="two of the stars are these"); L('INKAY', 64, 11, 'flies', [(72, 12), (79, 13), (70, 11)], face='right', why="two of the stars are these")
L('MISDREAVUS', 9, 42, 'flies', [(2, 46), (8, 50), (13, 43)], face='left', why="over the ones under the glass.  You can hear it from the third rank")
L('MUSHARNA', 18, 41, 'sleeps', face='right', why="whoever's in there still has dreams")
L('MIGHTYENA', 76, 50, face='up', why="has her den in the broken one"); L('POOCHYENA', 74, 49, 'sleeps', face='right', why="hers"); L('POOCHYENA', 79, 50, 'grazes', face='left', why="hers")
L('MANDIBUZZ', 84, 42, 'flies', [(72, 41), (66, 49), (80, 54), (87, 47)], face='left', why="goes round and round the old field.  Nothing's died here for three hundred years, and it hasn't lost hope"); L('VULLABY', 87, 39, face='left', why="hers, waiting"); h.tile('cv_nest', (87, 40))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
