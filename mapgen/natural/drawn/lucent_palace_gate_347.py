"""The Palace of Glass, the Gate of Veils (347).
ONE SENTENCE   You can see straight through it and out the other side, and nobody's ever seen who's in there.
THE BIG THING  The palace.  It has pillars, a roof and a door, and no walls: there's only sky between the pillars, and it moves as you walk.  Curtains hang in four of the windows, and those are the only part you can't
               see through.
WHO            Things that are guarding, and things that are waiting for somebody who went downstairs.
SMALL PLACES   1. the veils across the avenue, that you come in through   2. the crypt, on a stone of its own across a neck of rock; you read the warning after you've crossed   3. the pool Dask's reflection has got out of
0 the sky; 8 the square and both courts, 11 the palace.  The same stone as the Speculum: dark, hung from white."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 28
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
d = Canvas(W, H, "'")
# ---- the white stone it hangs from
d.area(':', (6, 9), (30, 9), (30, 15), (32, 18), (35, 18), (36, 20), (35, 25), (31, 28), (25, 27), (23, 25), (22, 28), (14, 28), (11, 27), (6, 26), (2, 24), (0, 20), (1, 15), (4, 12))
# ---- the palace's stone, the square with the west court, and the avenue
d.area('.', (7, 9), (28, 9), (28, 15), (23, 16), (23, 24), (21, 25), (21, 28), (16, 28), (16, 25), (11, 25), (7, 24), (4, 22), (2, 19), (3, 16), (7, 14))
# ---- the crypt's, and the neck across to it
d.area('.', (24, 18), (32, 18), (34, 20), (33, 24), (30, 26), (26, 24), (25, 22)); d.area('.', (22, 20), (26, 20), (26, 23), (22, 23))
d.area(':', (23, 16), (25, 16), (25, 19), (23, 20)); d.area("'", (23, 24), (25, 24), (25, 28), (23, 28))
R = lambda ch, *p: d.area(ch, *p, off="':")
R('_', (8, 10), (28, 10), (28, 12), (8, 12)); R('_', (16, 12), (21, 12), (21, 28), (16, 28))
R('=', (7, 15), (16, 15), (16, 17), (7, 17)); R('=', (21, 20), (32, 20), (32, 23), (26, 23), (26, 22), (21, 22)); R('=', (26, 19), (31, 19), (31, 20), (26, 20)); R('=', (10, 20), (16, 20), (16, 22), (10, 22))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Brink(W, H, 60, rock('night'), "0-27| 0", COVER, KEY, wood=['x_pine_glass'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'pale')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; top = ~h.sky & ~h.rocky
h.ht[:] = 8; h.ht[:15, 6:29] = 11
iy, ix = ND.distance_transform_edt(~top, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~top, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(top, h.ht, np.where(h.sky, 0, np.maximum(1, h.ht[iy, ix] - far)))
for y, v in ((9, 10), (10, 10), (11, 10), (12, 10), (13, 10), (14, 9), (15, 8), (16, 8)): h.ht[y, 22:] = np.where(h.rocky[y, 22:], np.maximum(h.ht[y, 22:], v), h.ht[y, 22:])        # the rock on the east holds the palace up
h.settle()
h.flight(16, 12, 5, 3, 'night')
# ---- the palace, cut from the glass roof of the Lumen arcade: its vault repeats every three squares, so it can be any length
AR = K.STAMPS['lb_arcade']['layers']; HOLE = 505
def glass(x0, y0, cols, rows):
    """those rows of the arcade, column by column"""
    h.raws += [(z, x0 + i, y0 + j, AR[z][r][c] or (HOLE if z == 0 else 0)) for j, r in enumerate(rows) for i, c in enumerate(cols) for z in (0, 1, 2)]
def window(x0, y0, x1, y1): h.raws += [(z, x, y, HOLE if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
def stand(name, x, y):
    S = K.STAMPS[name]; h.raws += [(2, x + i, y + j, t) for l in S['layers'] for j, row in enumerate(l) for i, t in enumerate(row) if t]
BACK = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]; FRONT = [0, 1, 2, 3, 4, 2, 3, 4, 5, 6, 7, 8, 9, 10, 8, 9, 10, 11]
glass(12, 1, BACK, (0, 1)); glass(12, 3, [0, 1, 3, 3, 3, 3, 3, 3, 3, 3, 10, 11], (2,))
glass(9, 4, FRONT, (0, 1)); glass(9, 6, [0, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 10, 11], (2,))
window(9, 7, 26, 9)
for x in (9, 12, 15, 21, 24, 26): stand('lm_pillar', x, 7)
for n, x in (('gw_drape0', 10), ('gw_drape1', 13), ('gw_drape0', 22), ('gw_drape1', 24)): stand(n, x, 7)
glass(17, 7, [5, 6, 7], (2, 3, 4))
# ---- the crypt: a little one of the same, for the stair down
glass(25, 14, [0, 1, 5, 6, 7, 11], (0, 1)); glass(25, 16, [0, 1, 3, 3, 3, 11], (2,)); window(25, 17, 30, 18); stand('nr_col', 25, 17); stand('nr_col', 30, 17); glass(27, 17, [5, 6, 7], (3, 4))
# ---- the veils you come in through
stand('gw_drape1', 17, 23); h.raws += [(2, 19, 23 + j, t) for j, t in enumerate(row[0] for row in next(l for l in K.STAMPS['gw_drape0']['layers'] if any(map(any, l)))) if t]
for x in (16, 20): stand('lm_pillar', x, 23)
# ---- the rail along the top step
h.put('rw_rail_w', 9, 11); [h.put('rw_rail_m', x, 11) for x in (10, 11, 12, 13, 14)]; h.put('rw_rail_e', 15, 11); h.put('rw_rail_w', 21, 11); [h.put('rw_rail_m', x, 11) for x in (22, 23, 24)]; h.put('rw_rail_e', 25, 11)
F = [4939, 4941, 5639]
def hedge(*cells):
    for x, y in cells: h.tile(h.hedge[1], (x, y))
# ---- what has to be where it is
h.put('hb_banner', 14, 19); h.put('hb_banner', 24, 18); h.put('pf_signpost', 20, 22)
# ---- the west court: the pool Dask's reflection got out of.  There isn't anything in it now
def pool(x0, y0, x1, y1): h.raws += [(z, x, y, HOLE if z == 1 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
pool(6, 18, 9, 20)
h.put('mn_chair_right', 5, 19); h.tree('x_tree_glass', 5, 17); h.tree('x_pine_glass', 8, 22); h.put('cr_clear_t', 4, 19); h.put('cr_clear_c', 10, 22); h.put('cr_clear_e', 11, 23)
hedge((12, 17), (13, 17), (14, 17), (12, 19), (13, 19), (15, 23), (7, 21), (8, 21)); h.tile(F[0], (10, 17), (15, 19)); h.tile(F[2], (5, 21), (15, 17))
# ---- the crypt's: candles, and what people have left
for n, x, y in (('mn_candelabra', 26, 19), ('mn_candelabra', 31, 19), ('cr_blue_e', 32, 20)): h.put(n, x, y)
h.tile(F[2], (29, 23), (30, 24), (32, 22)); h.tile(F[0], (28, 23), (31, 24)); h.tile(F[1], (30, 23))
hedge((22, 16), (22, 17), (22, 18), (22, 23), (21, 23))
# ---- the ones on guard
L = h.life
L('HONEDGE', 26, 11, face='down', why='the other side of the door from the Aegislash, and some way off being one'); L('KLEFKI', 16, 11, face='right', why='has a key to a building with no walls')
L('MIMIKYU', 13, 22, face='down', why='behind the veil, it thinks')
# ---- the ones who are waiting
L('GREAVARD', 29, 19, 'sleeps', face='up', why='somebody went down the stair and said to stay')
L('LITWICK', 29, 22, face='up', why='lit for somebody'); L('LITWICK', 30, 22, face='up', why='lit for somebody else'); L('CHANDELURE', 26, 17, 'flies', [(26, 16), (26, 17)], why='hangs in the crypt window; lit so long ago that it stayed')
L('DUSKULL', 24, 25, 'flies', [(24, 27), (22, 25), (24, 25)], why='under the neck of rock, saying names')
# ---- the west court
L('FROSMOTH', 7, 18, 'flies', [(9, 20), (6, 20), (7, 18)], why='over the pool; it has no reflection either'); L('CARBINK', 11, 22, face='up', why='in with the crystals, where it does not think it shows')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
