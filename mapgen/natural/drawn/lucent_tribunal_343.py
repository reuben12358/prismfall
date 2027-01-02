"""Lucent, the Tribunal Ward (343).
ONE SENTENCE   Everybody here is waiting for one door to open.  Pokemon aren't let into the court, so they have the best seats: they sit on the steps outside, and they all face the same way.
THE BIG THING  The half-round: two rings of white steps sunk in the square in front of the court, open to the coach yard, with one white stone in the middle of its floor.  You come off the avenue at the top of it or out of
               the coaches at the bottom, and either way you walk through the middle of everybody who's waiting.
BUILT OF       The Athenaeum's pale stone, but here it was all built in one go, by people who wanted to be looked at.  The Glass Court came down from Gravenmoor in numbered pieces when it was a church, and had its
               dome put on here.  The Accord and the Synod each asked for a house beside it with a bigger front than the other's; they got the same one, one on each side, to the inch.  That's the only straight
               line in the ward: the lodging house, the press and the tea stall went wherever there was room.
ITS OWN        The blue glass dome (dp66, Lucent's by the brief, though 495 and a draft of 748 have put it up as well), and the white stone in the floor in front of it that the prisoner stands on.
WHO            Whoever came with somebody.  Nobody's wild; nobody's playing.
SMALL PLACES   1. the steps   2. the coach yard, with the Wardens' beasts backed against the basalt rail and not speaking; one bay is empty, and it has started to grow   3. the Gale Post's mooring behind the press
               house: a ship in the sky, sacks, and birds   4. the witnesses' garden, where it's quiet
0 the sky; 6 the coach yard and the floor of the half-round, 7 the seats, 8 the square and the avenue, 11 the court's terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 34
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
        super().late(L); lo = self.F['rock']['nw']; hi = K.STAMPS['rk_chalk']['layers'][1][0][0]                     # what's cut and built is white; what it hangs from is violet
        for z in (0, 1): m = (L[z] >= lo) & (L[z] < lo + 48) & ~self.rocky; L[z][m] += hi - lo
        from natural.show import tiles                                                                                  # whole paving lies on the ground itself, so that a house's shadow and a thing can both lie on top of it
        for y, x in np.argwhere((L[1] >= 28400) & (L[1] < 28649)):
            if tiles(self.tid).tile(int(L[1, y, x])).getextrema()[3][0] == 255: L[0, y, x], L[1, y, x] = L[1, y, x], 0
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for y, x in np.argwhere(self.rocky & (L[2] == 0)): L[2, y, x] = 505                                         # nobody climbs down
d = Canvas(W, H, "'")
# ---- the stone it hangs from
d.area(':', (0, 13), (2, 3), (6, 1), (13, 0), (36, 0), (38, 6), (44, 6), (44, 28), (42, 32), (38, 34), (5, 34), (2, 31), (1, 26), (0, 25))
# ---- the ward on top of it
d.area('.', (2, 6), (4, 4), (7, 4), (7, 2), (15, 2), (15, 1), (35, 1), (36, 3), (38, 8), (42, 8), (43, 10), (43, 25), (42, 29), (39, 31), (7, 31), (4, 30), (2, 27), (2, 20), (0, 20), (0, 15), (2, 15))
R = lambda ch, *p: d.area(ch, *p, off="':")
# ---- the avenue ends here; the square; the half-round; the court's terrace; the yard
R('_', (0, 16), (2, 16), (2, 15), (43, 15), (43, 19), (0, 19)); R('_', (11, 19), (32, 19), (32, 25), (11, 25)); R('_', (10, 10), (35, 10), (35, 12), (10, 12)); R('_', (19, 12), (24, 12), (24, 15), (19, 15))
R('=', (32, 19), (43, 19), (43, 23), (32, 23)); R('=', (37, 23), (40, 23), (40, 25), (37, 25)); R('=', (2, 25), (43, 25), (43, 28), (40, 30), (6, 30), (3, 28)); R('=', (38, 11), (42, 11), (42, 15), (38, 15)); R('=', (4, 6), (6, 6), (6, 15), (4, 15))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Hung(W, H, 60, rock('night'), "0-33| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale'), ('street', 'dusk')], steps='chalk', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; top = ~h.sky & ~h.rocky
h.ht[:] = 6; h.ht[:25] = 8; h.ht[:15, 7:38] = 11
def sink(n, *rows):
    """rows (y, x0, x1): that much of the square goes down to n"""
    for y, x0, x1 in rows: h.ht[y, x0:x1 + 1] = n
sink(7, (18, 17, 25), (19, 15, 27), (20, 14, 28), (21, 13, 29), (22, 12, 30), (23, 12, 30), (24, 12, 30))      # the seats
sink(6, (20, 18, 24), (21, 16, 26), (22, 15, 27), (23, 15, 27), (24, 15, 27))                                              # the floor
iy, ix = ND.distance_transform_edt(~top, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~top, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(top, h.ht, np.where(h.sky, 0, np.maximum(1, h.ht[iy, ix] - far)))
h.settle()
h.flight(19, 12, 5, 3, 'chalk'); h.flight(19, 17, 5, 1, 'chalk'); h.flight(19, 19, 5, 1, 'chalk'); h.flight(37, 23, 3, 2, 'chalk')
for j in range(5):                                                                                                        # the stone the prisoner stands on, in a brick floor with a gold line round it
    for i in range(5): t = 5363 + 8 * (j - 1) + i - 1 if 0 < i < 4 and 0 < j < 4 else 5507 + (0 if j == 0 else 16 if j == 4 else 8) + (0 if i == 0 else 2 if i == 4 else 1); h.raws += [(0, 19 + i, 20 + j, t), (1, 19 + i, 20 + j, 0)]
# ---- the court, with the Accord's house on its right hand and the Synod's on its left, to the inch; and a house one door wide that lets rooms to clerks
for n, x, y in (('dp66', 21, 9), ('mz2', 13, 8), ('mz2', 29, 8), ('mz5', 34, 9)): h.house(n, x, y)
# ---- the press: the widest window in the ward, with its back to the post
h.house('mz8', 37, 17)
SIGNS = {'Chancery Wing Plaque': (15, 10), 'Synod Archives Plaque': (27, 10), 'Press Bureau Plaque': (35, 18)}
h.put('lm_airship', 38, 3)
F = [4939, 4941, 5639]
def hedge(*cells):
    for x, y in cells: h.tile(h.hedge[1], (x, y))
# ---- what has to be where it is
for n, x, y in (('lm_monitors', 13, 14), ('lm_monitors', 28, 14), ('lm_news', 26, 15), ('pf_signpost', 4, 15)): h.put(n, x, y)
h.tile(5464, (15, 10), (27, 10), (35, 18)); h.knock = list(getattr(h, 'knock', ())) + [(15, 10), (27, 10), (35, 18)]
# ---- the terrace: two fires by the doors, and clipped green where the houses don't meet
for n, x, y in (('fw_brazier', 17, 8), ('fw_brazier', 25, 8)): h.put(n, x, y)
hedge((8, 9), (9, 9), (17, 7)); h.trees('x_pine_night', (7, 4), (8, 7))
# ---- the half-round: a column at each end of it
h.raws += [(2, x, 21 + j, t) for x in (11, 31) for j, t in enumerate((5492, 5542, 5526))]
# ---- the square, west: a tea stall, because it's been three days
for n, x, y in (('pf_stall4', 3, 20), ('hb_tables', 7, 21), ('lm_clock', 10, 20)): h.put(n, x, y)
# ---- the witnesses' garden: three lamps, and the lamplighter's done two
for n, x, y in (('pf_wlamp', 3, 7), ('pf_wlamp', 6, 9), ('pf_stonebench', 3, 13)): h.put(n, x, y)
hedge((3, 5), (4, 5), (3, 11), (6, 8), (6, 7)); h.tile(F[0], (3, 10), (6, 12)); h.tile(F[2], (3, 12), (6, 14)); h.tile(F[1], (3, 6))
# ---- the Gale Post: the mast the ship ties up to, sacks, the wire, and the way through to the press
for n, x, y in (('lm_mast', 38, 7), ('wr_telegraph', 42, 9), ('wr_sacks', 41, 10), ('wr_telegraph', 42, 16), ('lm_cam', 34, 19), ('lm_arclamp', 42, 19), ('pf_stonebench', 34, 22)): h.put(n, x, y)
# ---- the coach yard: four carriages with their backs to the rail, and a bay with nobody in it
for x in range(6, 39): k = 0 if x == 6 else 2 if x == 38 else 1; h.tile(16037 + k, (x, 29)); h.raws.append((2, x, 30, 16045 + k))
for n, x, y in (('wr_supply', 7, 27), ('pf_wagon', 13, 27), ('wr_bonecart', 17, 27), ('fw_sled', 25, 28), ('hb_barrel2', 34, 27), ('wr_sacks', 35, 28), ('hb_barrel2', 33, 27)): h.put(n, x, y)
h.tile(F[0], (20, 28)); h.tile(F[2], (22, 28)); h.tile(F[1], (22, 27))
# ---- the seats.  They all face the doors
L = h.life
L('AUDINO', 16, 19, face='up', why='can hear through the wall, and is not telling'); L('FURFROU', 14, 20, face='up', why='belongs to a judge, and sits like one')
L('LILLIPUP', 13, 22, face='up', why='was told five minutes'); L('BRELOOM', 26, 19, face='up', why='came up from the Meadow on foot with somebody who could not get a seat')
L('PERSIAN', 28, 20, 'sleeps', face='up', why='a lawyer\'s; has been to forty of these'); L('PANCHAM', 29, 22, face='up', why='keeps standing up to see, and there is nobody in front of it')
L('STOUTLAND', 19, 10, 'sleeps', face='right', why='by the doors, where it was left.  It has been let stay because nobody could shift it')
L('SPEAROW', 18, 3, 'flies', [(24, 3), (24, 5), (18, 5)], why='nests in the glass; the ushers have given up')
# ---- the beasts, each looking at something that isn't another beast
L('BOUFFALANT', 9, 28, face='left', why='brought a Warden from the plains; has the end bay and will not back up'); L('RAPIDASH', 12, 27, face='up', why='brought one from the coast; is looking at the sky')
L('CAMERUPT', 19, 28, face='down', why='brought the Ossarian seat, four days without a drink, and has mentioned it'); L('PILOSWINE', 27, 28, face='right', why='brought the two from Isenmar, and is too hot')
# ---- the post, the tea and the lamps
L('PELIPPER', 40, 7, 'flies', [(40, 11), (42, 13), (40, 11)], why='the hourly broadsheets, from the press\'s back window to the ship'); L('MACHOKE', 41, 12, face='up', why='throws up the sacks it can\'t manage')
L('POLTEAGEIST', 6, 20, 'grazes', why='works at the tea stall, in the pot'); L('LITWICK', 5, 6, face='right', why='carries the light for the lamplighter')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
