"""The Paintbox (629): the hole on the far bank of the blue brook, on the watchman's ledge in the Leach Canyons.
What it is: three seams weep into this, a red, a yellow and a blue, and they've each worn a basin; and where the basins meet, in the middle, there's every colour there is.
What's happened since: a Shroodle found it.  A Shroodle paints with its tongue, and makes its own colour, and only the one.  It's never been the same since.
The big thing: the pool.  Nobody's ever been able to say what colour the middle is.
Who's here: the Shroodle, on the rock in the middle, mixing.  A Flaaffy who used to be white.  Three Trubbish it's done, one of each.  And a Golett stood very still in the corner, because it's having its portrait painted, and it's been told not to move.
0 all of it.
Where things are: one on the rock in the middle, for whoever gets that far; one with the rags; one behind the Golett."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Paintbox"
W, H = 34, 34; P1 = K.P1
MOVED = {(9, 15): (17, 14), (5, 24): (7, 25), (9, 22): (28, 20)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
d.g[A((4, 9), (9, 7), (14, 7), (14, 6), (21, 6), (26, 7), (30, 10), (30, 22), (27, 25), (22, 27), (19, 27), (19, 31), (16, 31), (16, 28), (8, 28), (5, 26), (5, 21), (3, 17))] = '.'; floor = d.g == '.'
red = S(3, (6.5, 7), (7, 10)) | A((6, 10), (11, 9), (16, 12), (16, 15), (13.4, 15.6), (14.6, 18.4), (13, 21), (8, 18.4), (5, 14)); blue = S(3, (26.5, 6), (26, 9)) | A((28, 10), (23, 9), (18, 12), (18, 15), (20.6, 15.6), (19.4, 18.4), (21, 21), (26, 18.4), (29, 14)); yellow = A((13, 14), (21, 14), (22.6, 17), (25, 19), (24, 21), (22, 24), (12, 24), (10, 21), (9, 19), (11.4, 17))
rock_ = A((15, 13), (19, 13), (19, 16), (15, 16)); way = S(2, (17, 7), (17, 14))
wet = (red | blue | yellow) & ~rock_ & ~way; wet[:, :] &= (floor | (np.arange(H)[:, None] < 10)); d.g[wet] = '~'
h = Dyed(W, H, 57, rock('rust'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='rust', shade='e', hedge='rust', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
hole = floor | wet; far = ND.distance_transform_cdt(np.pad(~hole, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(hole, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~hole
h.raws += [(1, 16 + i, 30, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
h.dyes = {'r': red, 'b': blue, 'y': yellow}
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.planks(4, 8, 8, 9)
# ---- what it's done to the wall
def splash(k, x, y, w=2):
    """a lick of colour on the rock, w wide and two high"""
    for i in range(w):
        for j, c in enumerate(((1, 2) if w == 2 else (1, 3, 2), (4, 8) if w == 2 else (4, 12, 8))): h.raws.append((2, x + i, y + j, P1('dy_%s%d' % (k, c[i]))))
splash('r', 15, 3, 3); splash('y', 18, 4, 3); splash('b', 21, 2, 3); splash('b', 10, 4); splash('y', 12, 3, 3); splash('r', 9, 5)
# ---- its things
T('pf_p_vat_r', (14, 7)); T('pf_p_vat_b', (20, 7)); T('pf_p_vat_y', (19, 7)); P(('hb_dyeline', 7, 24), ('hb_boxes', 22, 7)); T('wr_sacks', (6, 26)); T('hb_rope', (21, 8))
P(('fw_rack', 24, 21), ('E_stal', 29, 19), ('E_stal', 4, 20), ('cv_lamp_on', 15, 24))
T('E_rubble0', (5, 22), (20, 24), (28, 23)); T('E_rubble1', (12, 26), (26, 24), (18, 28)); T('E_rock1', (9, 26), (29, 12)); T('E_rock0', (4, 15), (22, 25))
L('SHROODLE', 16, 14, face='down', turns=False, why="on the end of the rock, where it can reach all three.  Has nearly got the one it's after")
L('FLAAFFY', 11, 23, face='up', why="used to be white.  Fell in the yellow getting away from the red")
L('TRUBBISH', 13, 25, face='up', why="has been done in yellow"); L('TRUBBISH', 21, 26, face='left', why="has been done in blue, and prefers it"); L('TRUBBISH', 8, 21, face='right', why="was done in red, and is waiting to be done again, in something quieter")
L('GOLETT', 27, 21, face='left', turns=False, why="having its portrait done.  Was told not to move.  That was before the Shroodle went to look for the right blue")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
