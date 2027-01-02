"""The Soot Cellar (643): the drain in the north chamber of the Miasma Caverns, past the gas.
What it is: the sump-men's lamp store.  They cut it square, the way people do, and kept the lamps and the oil in it; and then the gas came down the stair, and nothing with a flame has burned in here since.
The big thing: the two walls.  Down the west one, the lamps, in a row, every one of them out.  Down the east one, what they grew when the lamps were no use: glow-caps, in beds, like onions.  And at the
               top, under the flue, where the soot comes down from the stacks, they've come up as big as your head.
Who's here: a Litwick, at the end of the row of lamps.  It's the only one that's lit, and it isn't a lamp.  Two Morelull in the beds, who have not been noticed.  A Salandit asleep on the oil.
Small places: the shelf of ledgers by the door, and the stool; the bench, and what was left on it; the flue.
0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Soot Cellar"
MOVED = {(16, 6): (20, 25), (20, 9): (15, 9), (23, 13): (22, 19)}                       # the candy on the end of the bench; the scale that came down the flue with the soot; and the stone at the end of the middle bed, where they all lean
W, H = 30, 34
d = Canvas(W, H, '#')
d.g[13:26, 8:23] = '.'; d.g[8:13, 14:17] = '.'; d.g[26:31, 14:17] = '.'; d.g[27:29, 12:14] = '.'                                                   # the store, the flue, the way in, and where the ledger's kept
floor = d.g != '#'
d.g[18:26, 14:17] = '_'; d.g[8:15, 14:17] = '+'; d.g[13:15, 13:18] = '+'; d.g[15, 14:17] = '+'                                                    # the flags down the middle; soot
for y in (15, 19, 23): d.g[y:y + 2, 18:22] = '='                                                                                                 # three beds
COVER = d.text()
DARK = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('night'), "0-33| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'wf_e'), ('patch', 'wf_n')], steps='night', ground=DARK, ease=False)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)):
        if far[y, x] > 4 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 4) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 31, (K.P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)] + [(1, 14 + i, 30, STEPS['wood'][i]) for i in range(3)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the west wall: lamps, and the oil for them
P(('cv_lamp_off', 8, 14), ('cv_lamp_off', 8, 16), ('cv_lamp_off', 8, 18), ('cv_lamp_off', 8, 20), ('cv_lamp_off', 8, 22), ('hb_keg', 9, 13), ('hb_keg', 10, 13), ('hb_barrel', 11, 12), ('hb_keg', 12, 13), ('cv_shelf', 19, 13), ('cv_shelf', 20, 13), ('cv_tools', 21, 13))
# ---- the east wall: the beds
one('cv_fung1', (18, 15), (19, 15), (21, 15), (18, 19), (20, 19), (21, 19), (19, 23), (20, 23), (21, 23)); one('cv_fung0', (19, 16), (20, 16), (21, 16), (18, 20), (19, 20), (18, 24), (20, 24), (21, 24))
# ---- under the flue
one('cv_fung1', (14, 11), (16, 11), (14, 12), (16, 12), (13, 13), (17, 13), (14, 14), (16, 14)); one('pf_glow', (14, 10), (16, 10), (15, 12), (13, 14), (17, 14))
# ---- by the door
P(('mn_books', 13, 27), ('mn_table_s', 12, 28), ('mn_bench', 18, 25), ('nt_rocks_s0', 22, 13)); one('L_rubble0', (10, 17), (12, 23), (17, 21)); one('L_rubble1', (11, 20), (22, 25), (9, 25))
L = h.life
L('LITWICK', 8, 25, 'stands', face='right', why='at the end of the row of lamps.  It is the only one alight, and it is not a lamp; a flame like that does not need air')
L('MORELULL', 20, 15, 'stands', face='down', turns=False, why='in the top bed, fourth along.  Nobody has picked it yet'); L('MORELULL', 19, 19, 'stands', face='down', turns=False, why='in the middle bed, second along')
L('SALANDIT', 10, 14, 'sleeps', why='on the warm side of the oil.  Nobody should strike a light')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
