"""Nobody's Wheat (516): the hole in the ferns on the top lane of Gossamer Wood.
What it is: a field.  Nobody sowed it, and there's never been any sun down here.  But wheat grows well where a Dachsbun sleeps, every farmer knows that, and one's been sleeping here for years.
The big thing: the wheat.  It fills the whole bank from wall to wall, ripe, and as gold as anything up top; and the rest of the cave's wet and green and dark.
Who's here: the Dachsbun, in the round place he's worn in the middle of it.  Two of his pups asleep in the corn, and one awake, learning to guard.  A Skwovet at the bottom of the steps with its cheeks already full.  Nobody's
going to cut it.  But somebody's thought about it: there's one sheaf stood up at the edge.
What made the hole: the spring.  It comes down the back wall, fills the low end, and goes off under the ferns.
0 the wet end, 1 the field.  You can walk to all of it: the old one kept him behind water."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Nobody's Wheat"
MOVED = {(9, 14): (11, 9), (31, 16): (7, 13), (25, 16): (30, 17), (13, 17): (24, 11)}     # him, in his own bed; the best ball's in the far corner of the corn; the candy and the leaf stone are down the wet end, in the ferns
WAIVE = {(9, 13)}                                                                         # where he used to hop back to; the square above his new place is open
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
low = M((8, 16), (21, 16), (21, 11), (24, 8), (30, 8), (33, 11), (33, 17), (30, 20), (21, 20), (21, 27), (18, 27), (18, 21), (10, 21), (8, 19))
field = M((4, 9), (7, 9), (7, 6), (10, 5), (20, 5), (22, 7), (22, 10), (20, 12), (20, 17), (8, 17), (8, 16), (6, 16), (4, 14))
floor = low | field
d = C()
d.area('"', (4, 9), (7, 9), (7, 6), (10, 5), (20, 5), (22, 7), (22, 10), (20, 12), (20, 16), (6, 16), (4, 14))     # the corn
d.area('_', (9, 7), (14, 7), (15, 8), (15, 11), (17, 13), (17, 17), (14, 17), (14, 14), (12, 12), (9, 12), (8, 11), (8, 8))          # his bed, and the one way in to it
d.area('~', (25, 10), (29, 10), (31, 12), (31, 15), (28, 16), (26, 15), (24, 13)); d.g[4:12, 26:28] = '~'
h = Dyed(W, H, 57, rock('moss'), "0-29| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='moss', shade='e', hedge='dry', tall=P1('tg_gold'), ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((21, 7), (23, 7), (23, 9), (22, 11), (21, 11)) | M((32, 9), (36, 11), (36, 16), (32, 16)); S2 = M((3, 15), (9, 18), (9, 22), (17, 22), (17, 25), (6, 25), (3, 20))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.ht[field & ~(low & (np.arange(H)[:, None] > 16))] = 1
h.ht[~floor & grow(field) & (h.ht < 2) & (np.arange(H)[:, None] < 15)] = 2
h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(14, 16, 3, 1, 'moss')
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x] and not h.fell[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the wet end
T('nt_fern1', (22, 13), (23, 15), (22, 17), (32, 13), (31, 17), (27, 17), (29, 18), (24, 18), (25, 9), (30, 10), (18, 18)); P(('nt_reed1', 31, 15), ('nt_reed1', 24, 14), ('nt_reed1', 29, 8), ('nt_pebbles', 23, 11), ('x_boulder_moss', 28, 18), ('nt_boulder', 8, 17))
T('cv_fung0', (11, 20), (32, 15)); T('cv_fung1', (12, 20), (22, 19)); T('cv_shelf', (10, 20))
# ---- and one sheaf
P(('pf_hayrick', 11, 17))
L = h.life
L('FIDOUGH', 18, 10, 'sleeps', face='left', why="one of his, asleep in the corn"); L('FIDOUGH', 19, 11, 'sleeps', face='right', why='and another')
L('FIDOUGH', 15, 14, face='down', why='the third, learning to guard.  Has the face nearly right')
L('SKWOVET', 14, 19, face='up', why='with its cheeks already full, working out how to ask')
L('SEWADDLE', 23, 17, 'grazes', why="eating its way through the ferns, and not interested in bread")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
