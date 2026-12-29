"""Widdershins Walk (755).
1. What it is: you go round it the wrong way.  Four courts hang round one light, and going against the clock every one of them is a flight of steps lower than the last, all the way round, and then you're
   back where you began.  Nobody can say what's wrong with it.
2. The one big thing: the ring itself, and the light in the middle that you can see from everywhere and never get to.  Every shadow on the map points at it.
3. Who lives here: things that turn, things that stare, and things that should be in the sea.  Bronzor go round the light; Natu look at it, as they look at any sun; the fish swim by because nobody's told them.
4. Small places: the dial; the tea table on the terrace, still laid; the mirrors at the Lucent end that show you walking the other way; the same grandfather clock at the foot of each of the four stairs.
Heights: 10 the courts, 13 the side of each that you come in on; the stone under them has its own lines and comes down in points."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 100, 56
class Hung(Sketch):
    """Rock with nothing under it.  Where a stone meets the sky it has one line, however high it is, so a stone can be thin at the back and deep at the front and come to a point."""
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            N, Z, A, E = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if Z and A else 'se' if Z and E else 's' if Z else 'nw' if N and A else 'ne' if N and E else 'n' if N else 'w' if A else 'e' if E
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
            if near[y, x] and (self.rocky[y, x] or k not in ('n', 's', 'ise', 'isw', 'ine', 'inw')): L[0, y, x], L[1, y, x] = 0, F[k]          # the sky shows round a corner, not grass
        return R, fl
    def brush(self, L, ts):
        super().brush(L, ts)
        span = {(x, y) for z, x, y, v in self.iron if z == 1}
        for y, x in np.argwhere(self.rocky & (L[2] == 0)):
            if (x, y) not in span: L[2, y, x] = 505                              # nobody steps off a span onto the underside of a stone
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'"); under = []; up = []
def hang(top, *lines):
    """a stone in the sky: the ground on top, then its lines from the lowest to the highest, every one an outline of its own"""
    for n, pts in enumerate(lines): under.append((10 - len(lines) + n, Canvas(W, H, '.').area('#', *pts))); d.area(':', *pts)
    under.append((10, d.area('.', *top)))
def rise(*lines): up.extend((13 - n, Canvas(W, H, '.').area('#', *pts)) for n, pts in enumerate(lines))                     # the high side of a court: 13, and its two lines further out
# ---- six o'clock: the court you come in by
hang([(16, 40), (20, 37), (25, 35), (34, 35), (39, 37), (45, 39), (50, 42), (51, 47), (47, 50), (42, 52), (41, 57), (27, 57), (25, 53), (18, 51), (13, 48), (13, 42)],
     [(13, 47), (24, 52), (40, 52), (50, 47), (50, 50), (48, 57), (43, 57), (22, 57), (17, 55), (13, 51)], [(13, 47), (24, 52), (40, 52), (50, 47), (50, 49), (47, 53), (43, 56), (24, 56), (18, 53), (13, 49)])
rise([(11, 32), (35, 32), (38, 36), (34, 39), (32, 41), (11, 41)], [(11, 32), (36, 32), (39, 37), (35, 40), (33, 42), (11, 42)], [(11, 32), (37, 32), (40, 38), (36, 41), (34, 43), (11, 43)])
# ---- three o'clock: the gate to Lucent
hang([(58, 40), (59, 36), (62, 33), (68, 32), (80, 32), (86, 29), (93, 28), (101, 31), (101, 45), (95, 48), (88, 50), (80, 49), (74, 52), (64, 52), (58, 49)],
     [(58, 47), (101, 43), (101, 51), (97, 57), (94, 52), (88, 53), (84, 57), (80, 53), (74, 57), (68, 58), (62, 55), (58, 51)], [(58, 47), (101, 43), (101, 49), (96, 53), (92, 51), (87, 52), (83, 55), (79, 51), (73, 55), (66, 55), (60, 53)], [(58, 47), (101, 43), (101, 47), (95, 50), (87, 51), (80, 50), (73, 54), (64, 54), (58, 50)])
rise([(58, 30), (80, 28), (81, 35), (79, 36), (69, 36), (67, 39), (67, 45), (64, 48), (58, 48)], [(58, 30), (81, 28), (82, 36), (80, 37), (70, 37), (68, 40), (68, 46), (65, 49), (58, 49)], [(58, 30), (82, 28), (83, 37), (81, 38), (71, 38), (69, 41), (69, 47), (66, 50), (58, 50)])
# ---- twelve: the colonnade
hang([(46, 16), (49, 12), (57, 10), (66, 11), (72, 7), (82, 5), (91, 6), (97, 10), (97, 18), (91, 22), (84, 21), (78, 21), (71, 23), (63, 25), (54, 24), (47, 21)],
     [(46, 19), (97, 16), (96, 23), (93, 27), (89, 26), (83, 25), (77, 25), (73, 28), (69, 27), (62, 28), (53, 27), (47, 24)], [(46, 19), (97, 16), (96, 21), (92, 25), (86, 24), (77, 23), (73, 27), (67, 26), (61, 27), (52, 26), (47, 23)], [(46, 19), (97, 16), (96, 20), (91, 24), (84, 23), (77, 22), (71, 25), (62, 27), (54, 25), (47, 22)])
rise([(70, 3), (99, 3), (99, 18), (86, 18), (85, 13), (70, 13)], [(69, 3), (99, 3), (99, 19), (85, 19), (84, 14), (69, 14)], [(68, 3), (99, 3), (99, 20), (84, 20), (83, 15), (68, 15)])
# ---- nine: the dial
hang([(7, 18), (11, 12), (19, 8), (29, 7), (36, 10), (41, 15), (41, 22), (37, 26), (29, 28), (20, 28), (13, 27), (7, 24)],
     [(7, 21), (42, 20), (41, 26), (37, 30), (25, 30), (19, 31), (14, 39), (12, 39), (9, 32), (7, 28)], [(7, 21), (42, 20), (41, 25), (37, 29), (25, 29), (18, 30), (14, 35), (10, 31), (7, 27)], [(7, 21), (42, 20), (41, 24), (37, 28), (22, 29), (14, 30), (9, 28), (7, 26)])
rise([(18, 5), (31, 5), (44, 10), (44, 21), (34, 21), (33, 14), (18, 14)], [(17, 5), (31, 5), (44, 10), (44, 22), (33, 22), (32, 15), (17, 15)], [(16, 5), (31, 5), (44, 10), (44, 23), (32, 23), (31, 16), (16, 16)])
# ---- and the light
hang([(48, 30), (56, 30), (58, 33), (57, 35), (53, 36), (48, 35), (46, 33)], [(48, 35), (57, 35), (56, 38), (54, 41), (52, 41), (49, 38)], [(48, 35), (57, 35), (55, 38), (53, 39), (50, 37)])
# ---- the walk: always to the left, always down
r = lambda w, *p: d.run('_', w, *p, on='.')
r(4, (28, 33), (28, 44)); r(5, (34, 58), (34, 46)); r(4, (28, 43), (31, 45), (53, 45)); r(4, (57, 45), (61, 44), (63, 40), (67, 35), (71, 34), (75, 34), (75, 40)); r(4, (74, 40), (84, 41), (103, 41)); r(5, (94, 40), (103, 40)); r(4, (90, 40), (90, 27))
r(4, (90, 22), (90, 13), (86, 10), (78, 10), (78, 17), (72, 19), (62, 19), (44, 19)); r(4, (45, 19), (38, 18), (35, 13), (32, 10), (28, 10), (28, 18), (28, 30))
d.area('_', (17, 16), (26, 16), (29, 19), (29, 23), (26, 26), (18, 26), (14, 23), (14, 19), on='.'); d.g[17:22, 19:24] = '.'                                # and in the middle of it the dial
# ---- the wood at the outer rim; what grows inside it
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (6, 19), (11, 11), (17, 8), (17, 12), (12, 15), (10, 20)); G('#', (6, 23), (10, 24), (16, 27), (13, 28), (6, 26)); G('#', (30, 25), (37, 22), (41, 22), (38, 27), (30, 28)); G('#', (55, 9), (67, 10), (67, 13), (61, 13), (55, 12)); G('#', (70, 6), (85, 4), (92, 5), (98, 10), (98, 18), (94, 19), (94, 12), (90, 9), (82, 8), (70, 10))
G('#', (83, 30), (88, 28), (88, 33), (83, 34)); G('#', (93, 27), (101, 30), (101, 35), (96, 34)); G('#', (77, 47), (82, 45), (88, 46), (94, 45), (101, 43), (101, 47), (90, 51), (78, 51)); G('#', (63, 51), (71, 46), (75, 48), (74, 53), (63, 53)); G('#', (12, 43), (18, 44), (21, 48), (26, 51), (27, 57), (18, 54), (12, 49)); G('#', (43, 48), (52, 46), (50, 51), (41, 53)); G('#', (58, 40), (58, 36), (61, 36), (60, 40))
G('v', (7, 20), (13, 19), (13, 23), (18, 27), (8, 25)); G('b', (18, 7), (26, 7), (25, 13), (18, 13)); G('v', (49, 12), (56, 12), (58, 14), (50, 14)); G('b', (48, 21), (60, 21), (60, 25), (50, 25)); G('b', (69, 15), (76, 15), (76, 17), (66, 17), (66, 14)); G('v', (64, 21), (76, 20), (78, 22), (66, 25))
G('b', (80, 13), (83, 15), (84, 20), (80, 20)); G('v', (70, 40), (75, 43), (76, 46), (70, 46)); G('v', (78, 31), (88, 30), (88, 39), (80, 39)); G('b', (92, 30), (97, 34), (101, 35), (101, 38), (93, 37)); G('v', (80, 43), (101, 43), (101, 45), (80, 46)); G('v', (40, 38), (50, 42), (50, 43), (38, 43), (36, 41)); G('b', (18, 43), (26, 44), (31, 48), (31, 56), (27, 56), (26, 51), (20, 47)); G('b', (37, 47), (47, 47), (42, 51), (41, 57), (39, 57), (37, 52))
# ---- the columns, and which way the light is from each of them.  They're down here because nothing grows in a shadow
N, S, E_, W_ = (0, -1), (0, 1), (1, 0), (-1, 0)
COLS = ((38, 42, N, 2), (42, 42, N, 3), (46, 42, N, 2), (31, 49, N, 2), (31, 53, N, 2), (38, 49, N, 2), (39, 54, N, 3),                                          # the gate court: the light's behind you
                     (50, 14, S, 2), (56, 14, S, 2), (59, 14, S, 2), (65, 14, S, 2), (52, 21, S, 1), (57, 21, S, 1), (62, 21, S, 1), (67, 21, S, 1),              # the colonnade
                     (80, 38, W_, 2), (85, 38, W_, 2), (96, 38, W_, 2), (78, 44, W_, 2), (83, 44, W_, 3), (88, 44, W_, 2), (93, 44, W_, 3), (98, 44, W_, 2),                                       # Lucent's end
                     (12, 18, E_, 2), (11, 22, E_, 2), (15, 26, E_, 2), (31, 25, E_, 2))
for x, y, (dx, dy), n in COLS:
    for k in range(n + 1):
        if d.g[y + dy * k, x + dx * k] in 'vb#': d.g[y + dy * k, x + dx * k] = '.'
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Hung(W, H, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night', 'x_pine_night'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
for n, m in reversed(up): h.ht[m & (d.g != "'") & (d.g != ':')] = n
h.settle()
def span(x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.iron += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
span(26, 29, 25, 35); span(49, 59, 43, 46); span(88, 91, 17, 30); span(39, 47, 17, 20)
h.flight(26, 40, 4, 3, 'night'); h.flight(73, 35, 4, 3, 'night'); h.flight(76, 12, 4, 3, 'night'); h.flight(26, 13, 4, 3, 'night')
def casts(x, y, way, n):
    """a column with its foot at x, y, and the shadow it throws, which goes toward the light"""
    dx, dy = way
    h.put('nr_col', x, y - 1)
    h.raws += [(1, x + dx * k, y + dy * k, K.P1('cv_mud0')) for k in range(2 if dy < 0 else 1, n + 1)]
for x, y, way, n in COLS: casts(x, y, way, n)
h.put('lm_sun', 19, 17)
h.put('pf_beacon', 51, 30)
for x, y in ((48, 33), (56, 33), (50, 34), (54, 34)): h.put('nr_col', x, y - 1)
for n, x, y in (('pf_signpost', 38, 50), ('pf_signpost', 92, 37),
                ('mn_clock', 31, 42), ('mn_clock', 78, 37), ('mn_clock', 81, 15), ('mn_clock', 24, 16),                                      # the same clock at the foot of every stair
                ('mn_dt_nw', 21, 38), ('mn_dt_n', 22, 38), ('mn_dt_ne', 23, 38), ('mn_dt_sw', 21, 39), ('mn_dt_s', 22, 39), ('mn_dt_se', 23, 39), ('mn_dt_plate', 21, 38), ('mn_dt_plate', 23, 39), ('mn_dt_cand', 22, 38), ('mn_dch_right', 20, 39), ('mn_dch_left', 24, 38), ('mn_dch_down', 22, 37), ('L_rock0', 62, 34),
                ('mn_mirror', 93, 34), ('mn_mirror', 95, 33), ('mn_mirror', 97, 34), ('mn_statue', 14, 17), ('mn_statue', 87, 32), ('mn_statue', 87, 36), ('mn_statue', 92, 32), ('nr_colfall', 71, 44), ('nr_colfall', 41, 47), ('x_boulder_violet', 60, 34), ('x_boulder_violet', 36, 24), ('x_boulder_violet', 74, 47)): h.put(n, x, y)
for x, y in ((16, 9), (67, 10), (81, 32), (79, 47), (85, 47), (89, 46), (95, 44), (98, 43), (97, 32), (10, 15), (13, 13), (33, 25), (93, 8), (19, 49), (15, 49), (22, 51), (47, 48), (86, 6)): h.tree('x_pine_night', x, y)
L = h.life
for k, (x, y, way) in enumerate(((52, 28, [(46, 30), (45, 36), (52, 42), (59, 37), (59, 30)]), (45, 36, [(52, 42), (59, 37), (59, 30), (52, 28), (46, 30)]), (59, 37, [(59, 30), (52, 28), (46, 30), (45, 36), (52, 42)]))): L('BRONZOR', x, y, 'flies', way, why='one of three that go round the light, against the clock')
L('SIGILYPH', 89, 28, 'flies', [(89, 20), (74, 19), (44, 18), (27, 24), (27, 38), (54, 46), (76, 42), (89, 41)], why='has walked the whole ring for four thousand years and only ever gone down')
L('XATU', 60, 22, face='down', why='stands at the edge all day and looks at the light, the way they look at any sun'); L('NATU', 59, 23, face='down', why='the same'); L('NATU', 61, 23, face='down', why='the same, with one eye on the others')
L('POLTEAGEIST', 25, 37, face='left', why='host'); L('SINISTEA', 24, 39, face='left', why='sits where a guest would'); L('SINISTEA', 23, 37, face='down', why='another guest')
L('GOTHITA', 95, 36, face='up', why='the one in the mirror is walking away'); L('ESPURR', 31, 22, face='left', why="hasn't blinked yet"); L('ESPURR', 30, 20, face='left', why='nor has this one')
L('DUSKULL', 40, 50, 'grazes', why='goes from column to column and stays out of the shadows, because they point the wrong way'); L('HONEDGE', 92, 35, face='left', why='stuck in the ground like a gatepost, for something to do')
L('VELUZA', 66, 29, 'flies', [(74, 30), (80, 27), (72, 28)], why="swims here because nobody's told it"); L('VELUZA', 68, 30, 'flies', [(76, 29), (82, 27), (74, 29)], why='follows the first one')
L('LANTURN', 21, 33, 'flies', [(12, 41), (6, 46), (9, 52), (5, 40)], why='a light under the dial court, going down and down'); L('BRUXISH', 44, 26, 'flies', [(40, 30), (34, 32), (40, 27)], why='round and round between two spans'); L('DHELMISE', 8, 48, 'flies', [(8, 50), (9, 48)], why='hangs there like an anchor somebody let go of')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
