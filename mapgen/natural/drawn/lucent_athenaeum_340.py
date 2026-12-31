"""Lucent, the Athenaeum Quarter (340).
ONE SENTENCE   It gets quieter as you go up.  The coaches and the shop are at the bottom, the colleges are in the middle, and by the top step people have stopped moving their lips.
THE BIG THING  The hill of the library: white terraces on a stone that hangs in the sky, one stair straight up the middle of it, and at the foot of the stair a sheet of water so still that the city
               overhead is in it.  You steer by the dome.
WHO            Everybody here thinks, or is thought about.  Loud things work at the bottom, by the coaches; the ones who hum, stare or dream live in the middle; Hatterene has the top step and is why.
SMALL PLACES   1. the mirror, and who's looking in it   2. the ink yard behind the Chroniclers' Hall, where pages dry on racks and dry backwards   3. the tuppenny shelves by the coach road, and the yard the
               coaches turn in   4. the backs: the Center's blankets, the dormitory's washing, and a Drowzee under the dormitory window
0 the sky; 6 the lower town, 8 the avenue and the pool, 9 the court of the Arch, 10 the Mind Hall's terrace, 11 the Athenaeum's; and the rock they stand on goes down from there and comes to points."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 46, 44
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
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for y, x in np.argwhere(self.rocky & (L[2] == 0)): L[2, y, x] = 505                                         # nobody climbs down
d = Canvas(W, H, "'")
# ---- the stone it hangs from
d.area(':', (0, 6), (3, 2), (12, 2), (14, 4), (17, 1), (29, 1), (32, 3), (38, 4), (39, 0), (45, 0), (46, 5), (46, 30), (45, 33), (44, 39), (41, 42), (38, 44), (35, 42), (31, 44), (21, 45), (10, 45), (8, 43), (4, 42), (1, 37), (0, 30), (0, 21))
# ---- the city on top of it
d.area('.', (2, 6), (5, 4), (11, 4), (13, 7), (15, 4), (18, 2), (28, 2), (31, 5), (38, 6), (40, 1), (44, 1), (45, 5), (45, 22), (46, 22), (46, 27), (45, 27), (45, 33), (44, 38), (41, 41), (21, 43), (13, 43), (10, 41), (7, 41), (4, 38), (2, 34), (2, 27), (0, 27), (0, 22), (2, 22))
d.area('.', (21, 39), (26, 39), (26, 45), (21, 45))                                                                          # the coachway goes off the edge and keeps going
# ---- what's left of the wood it was cleared from, along the north
d.area('#', (15, 3), (18, 2), (28, 2), (31, 5), (31, 7), (28, 7), (28, 5), (16, 5), (16, 9), (14, 9), (14, 5))
# ---- the one street that goes anywhere, and the stair that goes up from it
R = lambda ch, *p: d.area(ch, *p, off="':")
R('_', (0, 23), (46, 23), (46, 26), (0, 26)); R('=', (0, 23), (3, 23), (3, 26), (0, 26)); R('_', (15, 15), (31, 15), (31, 23), (15, 23)); R('_', (20, 12), (25, 12), (25, 15), (20, 15)); R('_', (21, 26), (26, 26), (26, 44), (21, 44))
# ---- the smaller ones
R('=', (3, 11), (13, 11), (13, 14), (3, 14)); R('=', (3, 14), (7, 14), (7, 15), (5, 15), (5, 23), (3, 23)); R('=', (32, 17), (44, 17), (44, 20), (32, 20)); R('=', (39, 11), (44, 11), (44, 17), (39, 17)); R('=', (33, 20), (37, 20), (37, 23), (33, 23)); R('=', (3, 34), (21, 34), (21, 36), (3, 36)); R('=', (12, 32), (18, 32), (18, 34), (12, 34)); R('=', (26, 38), (39, 38), (39, 40), (26, 40)); R('=', (13, 38), (21, 38), (21, 41), (13, 41)); R('=', (26, 28), (34, 28), (34, 30), (26, 30)); R('=', (31, 30), (34, 30), (34, 38), (31, 38)); R('=', (34, 32), (44, 32), (44, 34), (34, 34)); R('=', (40, 30), (43, 30), (43, 32), (40, 32))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Hung(W, H, 60, rock('night'), "0-43| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale'), ('street', 'dusk')], steps='chalk', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; top = ~h.sky & ~h.rocky; Y, X = np.mgrid[0:H, 0:W]
h.ht[:] = 6
def terrace(n, *runs):
    """runs (x0, x1, y0, y1): that much of the city stands n high"""
    for x0, x1, y0, y1 in runs: h.ht[y0:y1 + 1, x0:x1 + 1] = np.maximum(h.ht[y0:y1 + 1, x0:x1 + 1], n)
terrace(7, (0, 45, 0, 27)); terrace(8, (0, 45, 0, 26))                                                    # the avenue
terrace(9, (0, 12, 0, 13), (13, 30, 0, 14), (31, 45, 0, 21)); terrace(10, (13, 30, 0, 13), (31, 45, 0, 20)); terrace(11, (14, 30, 0, 12))
iy, ix = ND.distance_transform_edt(~top, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~top, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(top, h.ht, np.where(h.sky, 0, np.maximum(1, h.ht[iy, ix] - far)))
for y in (27, 28, 29, 30): h.ht[y, [0, 1, 45]] = np.where(h.sky[y, [0, 1, 45]], 0, 34 - y)                 # the two gates have as much rock under them as the avenue needs
h.settle()
h.flight(20, 12, 5, 3, 'chalk'); h.flight(21, 26, 5, 2, 'chalk'); h.flight(33, 20, 4, 2, 'chalk'); h.flight(4, 13, 3, 1, 'chalk')
# ---- the mirror: nothing's painted in it, so the sky is in it, and the city that hangs there
def pool(x0, y0, x1, y1): h.raws += [(z, x, y, 505 if z == 1 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
pool(17, 17, 26, 20)
# ---- the top: the Athenaeum, its back to the last of the wood
h.house('lb_council', 22, 11)
# ---- the court of the Arch: you come out of it the other way up, so there's something to hold on to
h.put('lm_core', 4, 6)
# ---- the Mind Hall's terrace; two houses behind it that you only ever see the roofs of; and the Lectors' Tower, that's shut
h.house('th_r', 32, 11); h.house('th_n', 38, 11); h.house('lb_gate', 35, 16); h.house('th_am', 42, 10)
# ---- the avenue: the Center, and the bookshop between the two hills
h.house('lb_pc', 10, 21); h.house('sp_books', 30, 21)
# ---- the lower town: everything on the west side has its back in the terrace
h.house('th_ag', 5, 33); h.house('cv_mart', 7, 33); h.house('lb_t6a', 15, 31); h.house('lb_t5b', 37, 31); h.house('th_ad', 28, 37)
F = [4939, 4941, 5639]
for n, x, y in (('pf_signpost', 18, 14), ('pf_signpost', 33, 17), ('pf_signpost', 9, 10), ('pf_signpost', 41, 22), ('pf_signpost', 4, 22), ('lm_news', 13, 21), ('wr_tripod', 25, 38)): h.put(n, x, y)
h.tile('mn_plinth', (15, 32), (37, 32), (30, 38), (41, 11))                                                # the plaques, each on its own block by its own door
def hedge(*cells):
    for x, y in cells: h.tile(h.hedge[1], (x, y))
# ---- the court of the Arch: mirrors, set so you can get used to it a bit at a time
for n, x, y in (('nr_col', 3, 8), ('nr_col', 7, 8), ('mn_mirror', 8, 5), ('mn_mirror', 11, 7), ('cr_purple_t', 7, 5)): h.put(n, x, y)
hedge((4, 5), (5, 5), (12, 9), (12, 11)); h.tile(F[0], (9, 5), (10, 5), (11, 6)); h.tile(F[1], (9, 6))
# ---- the hill: a clipped hedge along the front of the library, because somebody once fell off it reading
hedge((15, 10), (15, 11), (29, 10), (29, 11), (14, 11))
# ---- the plaza: two benches with their backs to the avenue
for n, x, y in (('pf_stonebench', 18, 21), ('pf_stonebench', 24, 21), ('lm_arclamp', 27, 20)): h.put(n, x, y)
# ---- the lane down from the Arch, along the edge and past the back of the Center, where the blankets are
for n, x, y in (('hb_washline', 8, 14), ('hb_washline', 11, 14)): h.put(n, x, y)
hedge((14, 15), (14, 14))
# ---- the Mind Hall: nothing in front of it at all, so there's nothing to think about; and the garden under the Lectors' windows
for n, x, y in (('lm_arclamp', 39, 15), ('mn_fountain', 42, 14)): h.put(n, x, y)
hedge((39, 11), (39, 12), (43, 12), (44, 12), (44, 13), (44, 16), (44, 17)); h.tile(F[0], (41, 16), (42, 16), (43, 16)); h.tile(F[2], (41, 13), (44, 14), (44, 15)); h.tile(F[1], (41, 14), (41, 15))
hedge((37, 22), (38, 22), (39, 22), (40, 22), (42, 22), (43, 22), (31, 22), (32, 22)); h.tile(F[0], (44, 22))
# ---- the backs of the lower town: the dormitory's washing, and the way through to it
for n, x, y in (('hb_washline', 18, 30), ('hb_barrel', 18, 32), ('pf_lantern', 12, 32)): h.put(n, x, y)
h.tile(F[2], (18, 28))
# ---- the quad: you may look at the grass
hedge((6, 36), (10, 36), (11, 36), (10, 38), (10, 39)); h.tree('nt_tree_blue', 7, 37)
for n, x, y in (('mn_globe', 13, 37),): h.put(n, x, y)
# ---- the tuppenny shelves, and the yard the coaches turn in
for n, x, y in (('mn_books2', 15, 36), ('mn_books2', 17, 36), ('mn_books', 19, 36), ('pf_wagon', 17, 39), ('hb_boxes', 15, 39), ('hb_barrel', 14, 38)): h.put(n, x, y)
# ---- the ink yard: silt in the vats, pages on the racks
h.tile('pf_p_vat_b', (27, 30), (28, 30), (29, 30)); h.put('gw_rack', 27, 28); h.put('hb_barrel', 34, 29); h.tile('hb_keg', (34, 31))
# ---- the observatory: one more eyepiece, for the other thing that's coming; and two lamps at the stair foot
for n, x, y in (('wr_tripod', 32, 38), ('lm_arclamp', 26, 27), ('lm_arclamp', 20, 27)): h.put(n, x, y)
# ---- the Fellows' garden, on the edge
for n, x, y in (('pf_stonebench', 37, 37),): h.put(n, x, y)
hedge((34, 35), (35, 35), (39, 35), (40, 35), (43, 35), (34, 37), (34, 36)); h.tile(F[0], (38, 36), (43, 36)); h.tile(F[2], (39, 36), (43, 37)); h.tile(F[1], (35, 37))
h.tree('nt_tree_purp', 41, 37)
hedge((41, 28), (42, 28), (43, 28), (40, 28))
# ---- the bottom: anybody can shout
L = h.life
L('LOUDRED', 24, 36, face='left', why='calls the coaches; hired because you can hear it from Gravenmoor'); L('MUDSDALE', 20, 40, face='left', why='brought four hundredweight of books up from the Grave Road and is waiting for them to be somebody else\'s problem')
L('KADABRA', 24, 31, 'walks', [(24, 24), (28, 24)], face='up', why='takes the crates from the coach to the bookshop, one at a time, without touching them')
L('PURRLOIN', 20, 36, 'bolts', face='left', why='sleeps on the tuppenny shelves, on the poetry, because nobody moves the poetry')
# ---- the backs
L('INKAY', 26, 30, face='right', why='works in the ink yard; keeps falling in'); L('SMEARGLE', 31, 30, face='left', why='copies a page a day with its own tail, and reads it back in a mirror to check')
L('DROWZEE', 18, 29, face='left', why='under the dormitory window, for when the first of them nods off')
L('CHANSEY', 7, 15, face='left', why='taking the Center\'s blankets in; there is always one more blanket')
# ---- the quad and the garden
L('MEDITITE', 9, 39, face='down', why='under the tree, thinking about being a stone')
L('SLOWKING', 39, 37, 'sleeps', face='left', why='Emeritus')
L('WHISMUR', 23, 28, face='up', why='practising.  It got as far as the second step last time'); L('WHISMUR', 22, 29, face='up', why='practising with it')
# ---- the mirror
L('ESPURR', 16, 19, face='right', why='staring at the one in the water; neither has blinked'); L('PSYDUCK', 23, 16, face='down', why='it had a headache already')
# ---- the Mind Hall's side: they all face the same way
L('NATU', 40, 19, face='right', why='first of three on the terrace, watching for a thing that is due on Thursday'); L('NATU', 41, 19, face='right', why='second'); L('XATU', 42, 19, face='right', why='third, and it says Friday')
L('BALTOY', 40, 16, 'grazes', why='turns outside the Mind Hall all day; the students time their examinations by it'); L('SIGILYPH', 39, 9, 'flies', [(44, 9), (44, 4), (39, 4)], why='round the Lectors\' Tower, looking in at the one lit window')
# ---- the Arch
L('WOBBUFFET', 9, 8, face='right', why='saluting the mirror'); L('WYNAUT', 8, 9, face='right', why='saluting the back of the big one')
# ---- and the top step
L('HATTERENE', 28, 11, face='left', why='on the top step, by the corner of the library.  Everybody lowers their voice a yard before they know why')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
