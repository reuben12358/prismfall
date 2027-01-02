"""The Last Word (533): the hole in the bank where the road bends, on Lacecliff Walk.
What it is: the next place the sea's going to come through.  It's already under the road and nobody up there knows.  It's hollowed out a dome, and left a pulpit of chalk standing in the middle, and whatever you say from the
pulpit comes back off the wall a second later in the same voice.
The big thing: the pulpit, and the bird on it.  It came in two years ago to shout at the dark, and something shouted back.  It isn't going to be the one who stops.
Who's here: the Squawkabilly.  Five Krabby who live here and have heard it all, two a side and one in front that's started turning up on purpose.  A Hoothoot by the way in, waiting for a gap to sleep in.
Small places: the ledge across the water where the other voice comes from, with what it's started leaving there for it, a shell, a nut, a bit of weed; the slot the tide uses.
0 the beach, 1 and 2 the pulpit."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Last Word"
MOVED = {(9, 18): (19, 13), (5, 10): (8, 10), (10, 11): (23, 20), (13, 8): (29, 18)}       # it, on the pulpit; the best ball up the long bank on the left; the potion by the way in; the fang where the tide turns round
WAIVE = {(9, 17)}                                                                          # where it used to hop back to; the square above its new place is open
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
dome = M((7, 10), (11, 6), (16, 4), (23, 4), (28, 6), (32, 10), (32, 18), (30, 21), (21, 21), (21, 27), (18, 27), (18, 21), (9, 21), (6, 19), (6, 12))
slot = M((29, 10), (40, 10), (40, 14), (29, 14))
floor = dome | slot
islet = M((14, 10), (17, 9), (23, 9), (26, 12), (26, 15), (24, 17), (24, 20), (14, 20), (14, 16), (13, 14), (13, 12))
d = C()
d.area('~', (10, 9), (14, 6), (17, 6), (18, 7), (22, 7), (23, 6), (28, 8), (29, 10), (40, 10), (40, 14), (31, 14), (30, 16), (28, 19), (24, 19), (24, 17), (15, 17), (15, 18), (11, 18), (9, 15)); d.g[islet] = '.'
d.area('_', (7, 17), (10, 18), (15, 19), (16, 17.4), (23, 17.4), (25, 19.4), (29, 18), (31, 16), (31, 19), (29, 20), (21, 21), (18, 21), (10, 20.4), on='.')
d.area('_', (18, 20), (21, 20), (21, 25), (18, 25), on='.')
h = Dyed(W, H, 57, rock('chalk'), "0-29| 4", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'cs_wet_')], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((2, 15), (7, 15), (9, 20), (9, 23), (2, 20)); S2 = M((20, 20), (31, 21), (31, 24), (20, 24)) | M((9, 2), (16, 3), (15, 6), (9, 8))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.ht[M((15, 11), (17, 10), (23, 10), (25, 12), (25, 14), (23, 15), (23, 17), (15, 17))] = 1; h.ht[M((16, 12), (18, 11), (22, 11), (23, 12), (23, 14), (22, 15), (16, 15))] = 2
h.settle(); h.ridges = True; h.rocky = ~floor | (h.ht > 0); h.wild[:] = False
h.flight(18, 16, 3, 1, 'chalk'); h.flight(17, 14, 3, 1, 'chalk')
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- what it's left on the ledge across the water
T('cs_shell0', (18, 5)); T('E_rock1', (20, 5)); T('cs_wrack1', (19, 5)); T('cs_shell1', (21, 5))
# ---- and what the tide has
T('cs_wrock0', (11, 12), (27, 9), (33, 12)); T('cs_wrock1', (27, 15), (12, 16)); T('cs_wrock2', (36, 11), (14, 7)); T('cs_wrack0', (28, 20), (9, 19)); T('cs_wrack2', (31, 17)); T('cs_kelp0', (12, 9)); T('cs_kelp1', (28, 12))
P(('x_boulder_grey', 30, 15), ('x_boulder_grey', 11, 19), ('nt_pebbles', 6, 14)); T('nt_rocks_s1', (8, 9), (26, 20))
L = h.life
L('KRABBY', 8, 14, face='right', why='lives here.  Has heard it', turns=False); L('KRABBY', 8, 17, face='right', why='has started joining in, quietly, at the end of each line', turns=False)
L('KRABBY', 29, 17, face='left', why='has heard it', turns=False); L('KRABBY', 28, 19, face='left', why='is with that one', turns=False)
L('KRABBY', 21, 19, face='left', why='comes specially', turns=False)
L('HOOTHOOT', 14, 19, face='down', why="waiting for a gap long enough to get to sleep in")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
