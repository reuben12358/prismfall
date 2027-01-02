"""The Shattered Sky (748).
ONE SENTENCE   It's a plate somebody dropped, and nobody's swept it up.
THE BIG THING  The break.  The piece of the mirror city that came off in the Fault was round, with one road round it.  It's in five big bits and some crumbs, and every edge still matches the one across from it: the kerb stops
               and starts again, half a fountain faces the other half, and half a house has the rest of its windows on the next stone.  Somebody's laid iron grates where the road is cut.
WHO            Things that were in pairs, with a gap between them now, and things that have moved in because there's nobody to mind.
SMALL PLACES   1. the glass court's reflection, and its benches   2. the fountain in halves   3. the observatory that floated off by itself   4. the astrolabe at the top
BUILT OF       The same pale stone as Lucent, because it is Lucent: what the Speculum showed when it cracked.  The Glass Court under its blue dome; the houses with the arched windows; one round tower of the old
               wall, with nothing round it to be a wall of.  Nobody built any of it, so nobody's mended it.
ITS OWN        The house that's in two, with half a front door on each side of the crack.
0 the sky; 8 the plate, 14 the pinnacle.  Drawn whole first, and broken afterwards."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 68, 54
class Hung(Sketch):
    """rock with nothing under it (Fern's, from Widdershins Walk): where a stone meets the sky it has one line, however high it is"""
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
            if near[y, x] and self.rocky[y, x]: L[0, y, x], L[1, y, x] = 0, F[k]                       # the sky shows round a corner
        return R, fl
    def late(self, L):
        super().late(L); lo = self.F['rock']['nw']; hi = K.STAMPS['rk_chalk']['layers'][1][0][0]                     # Lucent the other way out: what's built is dark, what it hangs from is white
        for z in (0, 1): m = (L[z] >= lo) & (L[z] < lo + 48) & self.rocky; L[z][m] += hi - lo
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for y, x in np.argwhere(self.rocky & (L[2] == 0)): L[2, y, x] = 505                                         # nobody climbs down
class Brink(Hung):
    """and what's built out over the edge of it stays there"""
    def late(self, L):
        super().late(L)
        for z, x, y, t in self.raws: L[z, y, x] = t
d = Canvas(W, H, "'"); A = d.area; yy, xx = np.mgrid[0:H, 0:W]
# ================================ the plate, whole
A(':', (17, 1), (34, 0), (51, 1), (62, 7), (67, 16), (67, 34), (62, 43), (52, 50), (36, 53), (20, 51), (8, 45), (2, 36), (1, 18), (7, 7))
A('.', (18, 3), (34, 2), (50, 3), (60, 8), (65, 17), (65, 32), (60, 41), (50, 46), (36, 49), (22, 46), (10, 41), (4, 34), (3, 19), (9, 8))
ring = ((xx - 34) / 17.6) ** 2 + ((yy - 26) / 12.0) ** 2; d.g[(ring < 1) & (((xx - 34) / 14.4) ** 2 + ((yy - 26) / 8.6) ** 2 > 1) & (d.g == '.')] = '='
R = lambda ch, *p: d.area(ch, *p, off="':=")
R('_', (17, 34), (20, 34), (20, 46), (17, 46)); R('_', (12, 13), (24, 13), (24, 17), (12, 17)); R('_', (17, 17), (20, 17), (20, 22), (17, 22)); R('_', (47, 17), (52, 17), (52, 22), (47, 22)); R('_', (46, 6), (53, 6), (53, 12), (46, 12))
# ================================ and dropped.  It landed on one side of the middle, and it broke from there
CRACKS = [((32, 24), (27, 20), (22, 21), (14, 20), (8, 22), (-1, 20), (-1, 27), (7, 26), (13, 25), (22, 26), (27, 26)),                    # the west one: the court from the road in
          ((32, 23), (34, 29), (33, 34), (35, 41), (34, 47), (36, 55), (27, 55), (29, 47), (28, 41), (30, 35), (29, 29)),                  # the south one, through the fountain
          ((31, 25), (36, 21), (44, 20), (52, 21), (58, 19), (69, 18), (69, 26), (60, 26), (52, 26), (45, 25), (37, 27)),                  # the east one
          ((30, 25), (29, 17), (27, 11), (28, 5), (26, -1), (31, -1), (31, 5), (30, 11), (32, 18), (33, 25)),                              # two to the north, and a sliver of the road between them
          ((32, 25), (36, 18), (38, 11), (37, 5), (39, -1), (45, -1), (42, 6), (43, 12), (41, 19), (35, 26)),
          ((50, 25), (52.5, 30), (50.5, 35), (53, 40), (56, 50), (62, 47), (57, 41), (53.5, 36), (54.6, 31), (55, 25))]                              # the observatory, that's still going
for c in CRACKS: A("'", *c)
# ---- the crumbs
for p in (((22, 23), (25, 22.6), (26, 24), (23, 25)), ((38, 22.8), (42, 22), (43, 24), (39, 25)), ((30, 38), (32, 38), (33, 41), (31, 43)), ((63, 21), (66, 21), (66, 24), (63, 23.6)), ((5, 22.4), (9, 23), (7, 25), (4, 24.6))): A('.', *p)
# ---- what hangs under each: two deep where it broke, more where it's thick
land = d.g != "'"; low = np.zeros_like(land)
for k in (1, 2): low[k:] |= land[:-k]
d.g[low & ~land] = ':'
COVER = d.text().replace(":*", "'*")
A('v', (21, 28), (26, 28), (27, 31), (23, 32), (20, 31)); A('v', (6, 33), (12, 34), (15, 38), (12, 40), (7, 37)); A('v', (40, 40), (43, 39), (45, 41), (42, 43), (43, 45), (39, 46), (39, 43)); A('v', (46, 39), (50, 38), (52, 42), (47, 44)); COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Brink(W, H, 60, rock('night'), "0-53| 0", COVER, KEY, wood=['x_pine_glass'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'pale')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; top = ~h.sky & ~h.rocky
h.ht[:] = 8; h.ht[(yy < 18) & (xx > 40)] = 14
iy, ix = ND.distance_transform_edt(~top, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~top, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(top, h.ht, np.where(h.sky, 0, np.maximum(1, h.ht[iy, ix] - far)))
h.settle()
h.flight(47, 12, 5, 6, 'night'); h.flight(17, 40, 3, 3, 'night')
# ---- the grates
IRON = K.P1('lm_grate')
def grate(x0, y0, x1, y1): h.raws += [(z, x, y, IRON if z == 1 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
grate(17, 19, 19, 26); grate(28, 35, 35, 37); grate(49, 19, 51, 26); grate(50, 34, 54, 35)
def part(name, x, y, c0, c1):
    """columns c0 to c1 of it: the rest is on another stone"""
    h.raws += [(z, x + c - c0, y + j, l[j][c]) for z, l in enumerate(K.STAMPS[name]['layers']) for j in range(K.STAMPS[name]['h']) for c in range(c0, c1 + 1) if l[j][c]]
F = [4939, 4941, 5639]
def hedge(*cells):
    for x, y in cells: h.tile(h.hedge[1], (x, y))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
sun = K.STAMPS['lm_sun']['layers'][0]
def medal(x0, y0): h.raws += [(z, x0 + x, y0 + y, t if z == 0 else 0) for y, row in enumerate(sun) for x, t in enumerate(row) for z in (0, 1)]
# ================================ the glass court, and the benches that are still full
h.house('dp66', 18, 12); P(('mn_bench', 12, 15), ('mn_bench', 21, 15), ('mn_bench', 12, 13), ('lm_arclamp', 11, 12), ('lm_arclamp_off', 24, 13), ('mn_shards', 14, 13), ('mn_shards', 21, 17), ('mn_shards', 14, 16))
h.tree('x_tree_glass', 9, 12); h.tree('x_pine_glass', 6, 17); h.tree('x_pine_glass', 21, 5); h.tree('x_tree_glass', 16, 5); hedge((12, 10), (13, 9), (13, 11), (23, 11), (24, 10), (10, 17), (11, 18), (25, 12), (7, 14))
# ================================ half a house, and the other half
part('mz2', 24, 4, 0, 3); part('mz2', 31, 4, 3, 6)
P(('lm_arclamp', 34, 13), ('nr_colfall', 33, 12), ('mn_shards', 32, 11), ('mn_shards', 25, 11))
# ================================ the way in: what's left of the colonnade
for x, y in ((16, 34), (20, 33), (20, 36)): h.put('lm_pillar', x, y)
P(('nr_colfall', 21, 39), ('nr_colfall', 12, 41), ('hb_banner', 16, 30), ('nr_col', 24, 43), ('mn_shards', 21, 41), ('mn_shards', 15, 37), ('lm_arclamp', 21, 25), ('lm_arclamp_off', 15, 25))
h.house('mz0', 9, 31)
h.tree('x_tree_glass', 24, 40); h.tree('x_pine_glass', 5, 30); h.tree('x_pine_glass', 25, 28); hedge((6, 28), (6, 29), (14, 30), (14, 31), (15, 40), (13, 35), (27, 40)); h.tile(F[2], (14, 28), (21, 33)); h.tile(F[0], (13, 32), (7, 32))
# ================================ half a fountain, and the other half
part('lm_fountain', 26, 40, 0, 2); part('lm_fountain', 35, 40, 3, 5)
# ================================ the street on the far side: nobody's in
h.house('mz3', 40, 32); h.wall(43, 44, 30, ends=(False, False)); h.put('stw_tower_round', 45, 28); h.put('stw_rubble', 47, 27)
P(('lm_arclamp', 36, 32), ('lm_arclamp_off', 47, 33), ('pf_stonebench', 42, 37), ('nr_colfall', 46, 44), ('mn_shards', 38, 34), ('mn_shards', 48, 31)); h.tree('x_tree_glass', 37, 29); h.tree('x_pine_glass', 45, 42); h.tree('x_tree_glass', 51, 43); hedge((36, 38), (39, 38), (47, 36), (48, 35), (50, 32), (43, 45), (38, 46), (40, 27), (41, 28)); h.tile(F[2], (47, 37), (44, 34)); h.tile(F[0], (39, 34), (38, 41))
# ================================ the observatory that floated off
medal(55, 30); P(('mn_globe', 60, 30), ('lm_viewer', 61, 32), ('nr_col', 59, 27), ('nr_col', 63, 29), ('nr_colfall', 57, 28), ('wr_tripod', 59, 35), ('cr_purple_c', 60, 37)); h.tree('x_pine_glass', 62, 34)
# ================================ the pinnacle: the sky's own clock, and it's stopped
medal(47, 7); P(('lm_pillar', 45, 7), ('lm_pillar', 53, 7), ('cr_blue_t', 45, 4), ('cr_purple_t', 52, 4), ('cr_clear_c', 55, 11), ('cr_blue_c', 46, 11), ('mn_oculus', 48, 3), ('lm_arclamp', 46, 17), ('lm_arclamp_off', 53, 17), ('cr_clear_e', 57, 10)); h.tree('x_pine_glass', 56, 8)
# ================================ the pairs, with the gap between them
L = h.life
L('MRMIME', 26, 33, face='right', why='showing the one across the gap what to do'); L('MRMIME', 37, 34, face='left', why='doing it, a beat late, and it used to be on the same street')
L('MINCCINO', 27, 35, 'walks', [(23, 35), (27, 35)], why='sweeps the ring road as far as it goes, and turns round'); L('MINCCINO', 42, 36, 'walks', [(36, 36), (42, 36)], why='sweeps the rest of it')
L('LUNATONE', 7, 15, face='right', why='on the west edge; there is one like it on the east that it used to rise after'); L('SOLROCK', 55, 18, face='left', why='on the east edge, still going first')
L('STOUTLAND', 20, 13, 'sleeps', face='left', why='by the doors.  There is one by the real doors, too, downstairs')
# ================================ and who's moved in
L('BRAVIARY', 62, 10, 'flies', [(66, 24), (60, 24), (62, 10)], why='hunts the updraught between the stones'); L('RUFFLET', 55, 6, face='down', why='is not allowed off the pinnacle yet, and stands at the edge of it')
L('SOLOSIS', 29, 13, 'flies', [(29, 7), (29, 13)], why='drifting up the crack'); L('SOLOSIS', 40, 9, 'flies', [(41, 16), (40, 9)], why='drifting down the other'); L('REUNICLUS', 33, 14, face='down', why='on the sliver, thinking; it has all of the street to itself')
L('ELGYEM', 60, 32, face='up', why='does not need the telescope'); L('BEHEEYEM', 57, 34, face='up', why='does not need Elgyem')
L('DRIFLOON', 32, 31, 'flies', [(32, 45), (32, 31)], why='up and down the south crack on whatever wind there is'); L('SWABLU', 22, 23, 'flies', [(8, 24), (25, 24)], why='along the west crack, where it is out of the wind')
L('ESPURR', 41, 34, face='down', why='on the step of the tower.  Somebody shut the door from the inside'); L('PATRAT', 45, 38, face='left', why='watching the grate for whoever laid it')
L('YAMASK', 24, 9, 'flies', [(30, 9), (24, 9)], why='flies from the front half of the house to the back half, looking for the stairs')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
