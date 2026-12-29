"""Yesterday's Road (772).
1. What it is: the same place twice.  Fold it along the middle and the halves lie on top of each other: the south is then, the north is now, and walking up it takes you about sixty years.
2. The one big thing: the fold.  Everything south of row 32 has the colour still in it; the same thing the same distance north of it hasn't.
3. Who lives here: everybody twice.  Whoever was standing there then is standing there now, only it's what they turned into.
4. Small places, each of them in both halves: the toll-house, and the tree that grew up through it; the pond, and the boat on the bottom of it; the table for two, and the two graves; the lamps.
The halves are drawn one after the other, row y going to row 64 - y.  What isn't the same is what time's done, and that's only ever on the north side.  10 the ground, then the stone's own lines."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 64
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
        a, b = F['nw'], rock('basalt')['rock']['nw']
        for y, x in np.argwhere(self.old):                                                               # the violet goes out of the stone in time
            for z in (0, 1):
                if a <= L[z, y, x] < a + 48: L[z, y, x] += b - a
        return R, fl
    def brush(self, L, ts):
        super().brush(L, ts); fresh, dry = (list(themes.TINT['hedge_' + k]) for k in ('night', 'ash')); m = self.old & np.isin(L, fresh)
        for z, y, x in np.argwhere(m): L[z, y, x] = dry[fresh.index(L[z, y, x])]                             # and out of the hedges
        span = {(x, y) for z, x, y, v in self.iron if z == 1}
        for y, x in np.argwhere(self.rocky & (L[2] == 0)):
            if (x, y) not in span: L[2, y, x] = 505                              # nobody steps off a span onto the underside of a stone
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'"); under = []
def hang(top, *lines):
    """a stone in the sky: the ground on top, then its lines from the lowest to the highest, every one an outline of its own"""
    for n, pts in enumerate(lines): under.append((10 - len(lines) + n, Canvas(W, H, '.').area('#', *pts))); d.area(':', *pts)
    under.append((10, d.area('.', *top)))
A = lambda k, *p: d.area(k, *p, on='.')
r = lambda ch, w, *p: d.run(ch, w, *p, on='.')
# ================ then: the south, row by row down from the fold
hang([(13, 31), (13, 33), (15, 36), (20, 38), (27, 39), (28, 42), (26, 46), (21, 48), (17, 51), (14, 56), (15, 62), (16, 66), (54, 66), (57, 60), (58, 54), (56, 50), (50, 48), (43, 47), (41, 44), (43, 41), (52, 40), (62, 38), (73, 37), (73, 31)],
     [(13, 34), (27, 38), (43, 39), (62, 37), (73, 35), (73, 44), (66, 42), (60, 46), (56, 43), (47, 43), (42, 45), (28, 43), (19, 43), (14, 38)], [(13, 34), (27, 38), (43, 39), (62, 37), (73, 35), (73, 41), (65, 41), (60, 44), (55, 42), (43, 43), (28, 41), (19, 41), (14, 37)])
r('_', 5, (34, 66), (34, 58)); r('_', 4, (34, 58), (33, 53), (33, 48), (37, 44), (37, 41), (33, 37), (33, 32)); r('_', 3, (33, 33.5), (75, 33.5)); r('_', 2, (35, 57), (44, 57)); r('_', 2, (32, 34), (18, 34))
d.area('~', (18, 53), (20, 51), (23, 52), (23, 55), (22, 58), (19, 59), (17, 57), on='.')
A('#', (20, 48), (27, 46), (28, 48), (23, 50), (19, 51), (16, 53), (15, 57), (16, 61), (17, 66), (12, 66), (12, 54), (15, 50)); A('#', (49, 47), (57, 49), (60, 54), (58, 61), (55, 66), (51, 66), (53, 60), (54, 54), (52, 50)); A('#', (12, 33), (16, 34), (21, 37), (21, 39), (13, 37))
A('v', (24, 50), (30, 48), (31, 53), (26, 54), (24, 53)); A('p', (23, 57), (30, 55), (31, 62), (26, 65), (22, 64)); A('v', (37, 48), (44, 47), (48, 49), (45, 52), (38, 52)); A('p', (38, 60), (44, 59), (46, 62), (44, 65), (38, 65)); A('v', (22, 36), (31, 36), (33, 39), (30, 42), (27, 38)); A('p', (50, 35), (73, 35), (73, 38), (54, 39)); A('v', (52, 51), (55, 54), (54, 59), (51, 57)); A('p', (39, 41), (43, 40), (42, 43), (39, 44)); A('v', (43, 38), (53, 38), (52, 41), (43, 41)); A('v', (35, 35), (39, 35), (41, 39), (38, 40))
# ================ now: the north, the same rows counted up from the fold (64 - y)
hang([(13, 33), (13, 31), (15, 28), (20, 26), (27, 25), (28, 22), (26, 18), (21, 16), (17, 13), (14, 8), (15, 2), (16, -2), (54, -2), (57, 4), (58, 10), (56, 14), (50, 16), (43, 17), (41, 20), (43, 23), (52, 24), (62, 26), (73, 27), (73, 33)],
     [(14, 9), (21, 14), (26, 16), (43, 15), (50, 14), (58, 9), (57, 16), (52, 20), (48, 19), (42, 22), (26, 21), (22, 20), (17, 18)], [(14, 9), (21, 14), (26, 16), (43, 15), (50, 14), (58, 9), (57, 14), (51, 18), (42, 20), (26, 19), (20, 17), (15, 13)])
r('=', 5, (34, -2), (34, 6)); r('=', 4, (34, 6), (33, 11), (33, 16), (37, 20), (37, 23), (33, 27), (33, 32)); r('=', 3, (33, 30.5), (75, 30.5)); r('=', 2, (35, 8), (40, 8)); r('=', 2, (26, 31), (18, 31))
d.area('+', (18, 11), (20, 13), (23, 12), (23, 9), (22, 6), (19, 5), (17, 7), on='.')                      # it dried up
A('&', (20, 16), (27, 18), (28, 16), (23, 14), (19, 13), (16, 11), (15, 7), (16, 3), (17, -2), (12, -2), (12, 10), (15, 14)); A('&', (49, 17), (57, 15), (60, 10), (58, 3), (55, -2), (51, -2), (53, 4), (54, 10), (52, 14)); A('&', (12, 31), (16, 30), (21, 27), (21, 25), (13, 27))
A('b', (24, 14), (30, 16), (31, 11), (26, 10), (24, 11)); A('t', (23, 7), (30, 9), (31, 2), (26, -1), (22, 0)); A('b', (37, 16), (44, 17), (48, 15), (45, 12), (38, 12)); A('t', (38, 4), (44, 5), (46, 2), (44, -1), (38, -1)); A('b', (22, 28), (31, 28), (33, 25), (30, 22), (27, 26)); A('t', (50, 29), (73, 29), (73, 26), (54, 25)); A('b', (52, 13), (55, 10), (54, 5), (51, 7)); A('t', (39, 23), (43, 24), (42, 21), (39, 20)); A('b', (43, 26), (53, 26), (52, 23), (43, 23)); A('b', (35, 29), (39, 29), (41, 25), (38, 24))
# ================ and what time's done to it: corners gone, and still hanging about; the neck of the road fallen through; grass in the paving
gone = lambda *p: d.area("'", *p)
gone((52, -2), (60, -2), (60, 6), (56, 5), (54, 2)); gone((12, 2), (17, 2), (17, 6), (15, 9), (12, 9)); gone((34, 19), (43, 18), (43, 22), (34, 22)); gone((66, 24), (73, 24), (73, 27), (68, 28))
hang([(61, -1), (68, -1), (69, 4), (66, 6), (61, 5)], [(62, 5), (69, 4), (67, 9), (65, 11), (63, 9)], [(62, 5), (69, 4), (66, 9), (63, 8)]); hang([(5, 3), (10, 2), (12, 5), (11, 9), (6, 9), (4, 7)], [(4, 7), (12, 7), (11, 13), (8, 16), (5, 12)], [(4, 7), (12, 7), (10, 12), (5, 11)]); hang([(61, 13), (68, 13), (69, 16), (67, 18), (62, 18), (60, 16)], [(62, 18), (67, 18), (66, 22), (64, 23), (62, 21)], [(62, 18), (67, 18), (65, 21), (62, 20)])
for x, y, ch in ((31, 8, 'b'), (35, 3, 't'), (32, 13, 'b'), (32, 26, 'b'), (44, 29, '.'), (53, 30, 't'), (62, 29, 't'), (32, 18, '.')): d.g[y:y + 2, x:x + 2] = ch
A('b', (45, 13), (50, 12), (50, 9), (47, 8)); A('b', (40, 10), (47, 9), (49, 5), (46, 4), (42, 4))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet', p='tg_pink', b='tg_ash', t='tg_straw')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Hung(W, H, 60, rock('night'), "0-63| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night'], wood2={'&': ['x_dead_ash', 'x_pine_ash']}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'iron'), ('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0; h.old = np.zeros((H, W), bool); h.old[:32] = True
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
h.settle()
for y in range(18, 23):
    for x in range(35, 39): h.iron += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
P_ = h.put
def stone(x, y): h.tile(672, (x, y - 1)); h.tile(680, (x, y))
# ---- what the people who set it up keep up: the milestones count down to nought and up again, and they're the same on both sides because the Synod pays for them
for y in (8, 15, 25, 31, 37, 49, 56): P_('pf_roadstone', 30, y - 1)
for x, y in ((38, 11), (38, 59), (58, 28)): P_('pf_signpost', x, y - 1)
# ================ then (x, and the row its foot is on)
for n, x, y in (('gl_shed', 42, 56), ('lm_topiary', 46, 57), ('pf_well', 50, 57), ('hb_washline', 40, 62), ('pf_planter0', 40, 54), ('hb_barrel2', 46, 55), ('hb_boat1', 18, 55), ('mn_statue', 27, 51), ('lm_bench', 24, 56), ('lm_bench', 25, 36),
                ('mn_table_s', 48, 62), ('mn_dch_right', 47, 62), ('mn_dch_left', 49, 62),
                ('nr_col', 30, 53), ('nr_col', 30, 60), ('nr_col', 36, 49), ('nr_col', 36, 53), ('nr_col', 38, 55), ('nr_col', 38, 62), ('lm_arclamp', 32, 44), ('lm_arclamp', 40, 41), ('lm_arclamp', 30, 63), ('lm_arclamp', 51, 36), ('lm_arclamp', 57, 36), ('lm_arclamp', 67, 36)): P_(n, x, y - K.STAMPS[n]['h'] + 1)
# ================ now (the same x, 64 less the row)
for n, x, y in (('nr_ruin', 42, 8), ('nr_wall_e', 45, 8), ('nr_wall_v', 45, 7), ('nr_wall_v', 42, 6), ('nr_wall_v', 42, 5), ('mn_shards', 41, 9), ('lm_arclamp_off', 65, 16), ('nr_col', 9, 7), ('hb_boat1', 18, 9), ('mn_plinth', 27, 13), ('nr_col', 30, 12), ('nr_colfall', 27, 4), ('nr_col', 36, 15), ('L_rubble0', 36, 11), ('L_rubble1', 38, 9), ('nr_col', 38, 2),
                ('lm_arclamp_off', 32, 20), ('lm_arclamp_off', 40, 25), ('lm_arclamp_off', 30, 3), ('lm_arclamp_off', 51, 28), ('lm_arclamp_off', 56, 28), ('L_rubble0', 41, 5), ('L_rubble1', 45, 9)): P_(n, x, y - K.STAMPS[n]['h'] + 1)
for j in (1, 2):                                                                                          # the well's lost its roof
    for i in (0, 1): [h.tile(int(v), (50 + i, 5 + j)) for z in (1, 2) for v in [K.STAMPS['pf_well']['layers'][z][j][i]] if v and j == 2]
stone(47, 2); stone(49, 2)
# ---- the wood: the same trees
for n, was, x, y in (('x_pine_night', 'x_dead_ash', 24, 48), ('x_tree_night', 'x_dead_ash', 19, 51), ('x_pine_night', 'x_pine_ash', 15, 55), ('x_pine_night', None, 15, 59), ('x_tree_night', None, 16, 62), ('x_pine_night', None, 17, 65), ('x_pine_night', 'x_pine_ash', 51, 49), ('x_tree_night', 'x_dead_ash', 53, 51),
                     ('x_pine_night', 'x_pine_ash', 55, 53), ('x_pine_night', 'x_dead_ash', 54, 55), ('x_tree_night', 'x_dead_ash', 53, 59), ('x_pine_night', None, 55, 61), ('x_pine_night', None, 52, 63), ('x_pine_night', 'x_dead_ash', 14, 36), ('x_pine_night', 'x_pine_ash', 17, 37), ('x_pine_night', 'x_dead_ash', 21, 38)):
    h.tree(n, x, y - 1); was and h.tree(was, x, 63 - y)
h.tree('x_tree_ash', 45, 5); h.tree('x_dead_ash', 63, 2); h.tree('x_pine_ash', 5, 5)                                                 # the thing in the pot by the toll-house door; and one that went off with its corner
L = h.life
L('LILLIPUP', 50, 61, face='left', why='under the table for two, hoping'); L('HOUNDSTONE', 51, 3, 'sleeps', why='has been lying by the two graves since')
L('MISDREAVUS', 26, 50, face='right', why='the Mismagius on the other side of the fold, before'); L('ZORUA', 24, 10, face='right', why="the Zoroark's great-grandchild, in its place, doing its face")
L('LITWICK', 64, 36, face='down', why='waiting for the lamp to be lit'); L('CHANDELURE', 64, 28, face='down', why="the lamp's been out for years and it's still here")
L('PHANTUMP', 25, 61, 'grazes', why='lost, and near the trees it got lost in'); L('TREVENANT', 25, 3, face='down', why='not lost any more')
L('SOLOSIS', 45, 50, 'grazes', why='one cell, no worries'); L('REUNICLUS', 45, 14, face='down', why='the same one, with a good many')
L('MAGNEMITE', 41, 45, 'flies', [(44, 44), (46, 45), (43, 46)], why='one of three that go about together'); L('MAGNEMITE', 45, 44, 'flies', [(43, 46), (41, 45), (44, 44)], why='two of three'); L('MAGNETON', 41, 19, 'flies', [(44, 20), (46, 19), (43, 18)], why='three of three')
L('DUCKLETT', 20, 53, 'swims', [(21, 53), (21, 57), (19, 57)], why='on the pond while there is one'); L('BRAMBLIN', 20, 11, 'walks', [(21, 10), (22, 9), (22, 8), (21, 7)], why='blows about on the bottom of it')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
