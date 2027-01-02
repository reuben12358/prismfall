"""The Coil (653): the drain under the wagon at Leechman's Walk.
What it is: a Seviper made this, by going round.  It's the shape she is when she's asleep, and she's asleep in the middle of it.
The big thing: the turn.  One tunnel, as wide as she is, that goes all the way round the outside and comes in again, and ends in a round room she's pressed smooth.
Who's here: her.  Two Ekans that have each found a place to practise in.  And at the mouth, in a scrape of its own, a Zangoose that has been sitting there since before the wagon stopped.
Small places: the pack somebody dropped at the first bend, and the lamp; the place at the top corner where the wall's come in and something shines; her bed.
0 all of it.
Art to ask for: a shed snake's skin, 3 by 1, to lie along the tunnel wall; claw marks for a rock face, 1 by 1."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Coil"
MOVED = {(9, 15): (8, 17), (23, 10): (34, 3), (25, 14): (15, 12)}                       # the candy in the pack that got dropped; the scale she lost going round the corner; the sand where she's ground the rock to it, under her chin
W, H = 38, 26
d = Canvas(W, H, '#'); T = lambda *p: d.run('.', 2, *p)
d.g[20:23, 18:21] = '.'; T((20, 21), (20, 19), (9, 19), (7, 17), (7, 7), (9, 5), (29, 5), (31, 7), (31, 12), (29, 14), (26, 14))                                       # in, and once round
d.area('.', (14, 9), (18, 8), (24, 8), (27, 10), (28, 12), (27, 15), (21, 15), (15, 15), (13, 13), (13, 11))                                                                    # her room
d.g[18:20, 21:25] = '.'; d.g[17, 22:24] = '.'; d.g[3:6, 31:36] = '.'; d.g[2, 33:35] = '.'; d.g[10:13, 8:10] = '.'; d.g[9:12, 32:35] = '.'   # the scrape; where the wall came in; two places to practise
floor = d.g != '#'
Q = lambda k, *p: d.area(k, *p, on='.')
Q('_', (15, 10), (18, 9), (24, 9), (26, 11), (26, 13), (22, 14), (16, 14), (14, 12)); d.run('=', 2, (20, 19), (9, 19), (7, 17), (7, 7), (9, 5), (29, 5), (31, 7), (31, 12), (29, 14), (27, 14), on='.')
COVER = d.text()
PEAT = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 57, rock('moss'), "0-25| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'wf_e')], steps='moss', ground=PEAT, ease=False)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)):
        if far[y, x] > 4 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('S_m%d%s' % (min(3, (int(far[y, x]) - 4) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 23, (K.P1('S_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
P(('wr_sacks', 6, 17), ('nt_boulder', 32, 4), ('S_stal', 35, 3), ('nt_fern1', 18, 20), ('nt_fern1', 24, 19), ('S_stal', 14, 9), ('S_stal', 27, 11))
one('wr_bones0', (24, 10), (17, 13)); one('wr_bones1', (22, 13)); one('nt_rocks_s0', (31, 5), (34, 5)); one('nt_rocks_s2', (33, 3)); one('E_rubble0', (12, 19), (7, 9), (20, 4), (30, 10)); one('E_rubble1', (16, 18), (26, 5), (6, 13)); one('cv_fung0', (8, 12), (34, 11), (21, 19))
L = h.life
L('SEVIPER', 20, 11, 'sleeps', face='left', why='it is her house, and the shape of it is the shape she sleeps in')
L('ZANGOOSE', 23, 17, 'stands', face='left', turns=False, why='waiting for her to come out.  It has been waiting since before the wagon stopped; it does not look at you')
L('EKANS', 9, 11, 'sleeps', why='practising the shape, in a place it has worn for itself'); L('EKANS', 33, 10, 'sleeps', why='practising, on the other side; its own is coming on')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
