"""The Salt Bough (554): the hole by the lake steps at the bottom of Brinecut Mine.
What it is: if you leave a bough in strong brine for a year it comes up covered in crystal, like a tree made of glass.  A miner who was courting found that out.  After him they all did it, and every one of them married on it.
The big thing: the wood.  White trees standing in the brine, one for everybody who never came back down for theirs; and a few brown ones that haven't been in
long enough.
Who's here: a Phantump, in it up to the chin, hoping.  It's been four months.  Another on the bank, telling it that it's starting to show.  A Mawile looking at herself in the water.  A Woobat on the one that's nearly done.
Small places: the bench, where you sat while you told her; this year's, by the edge, still green; the one somebody did come back for, and had to leave, because it was too heavy.
What made it: brine coming down the back wall for as long as there's been a hill, and a hollow for it to stand in.
0 the bank, 1 where it comes from."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Salt Bough"
MOVED = {(8, 8): (7, 17), (25, 6): (30, 18), (12, 10): (22, 21)}                 # the best ball by this year's; the candy at the far end of the bank; the seed by the bench
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((5, 11), (10, 11), (10, 7), (13, 5), (29, 5), (30, 9), (33, 10), (33, 19), (29, 22), (21, 22), (21, 27), (18, 27), (18, 22), (9, 21), (5, 18))
floor = room
d = C()
d.area('~', (11, 7), (13, 5), (28, 5), (29, 10), (31, 11), (31, 14), (29, 16), (26, 17), (23, 19), (15, 19), (11, 17), (8, 15), (8, 12), (11, 11)); d.g[1:8, 22:25] = '~'
d.area('_', (10, 19), (15, 20), (23, 20), (29, 18), (31, 19), (28, 22), (21, 22), (21, 27), (18, 27), (18, 22), (11, 21), on='.')
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-29| 4", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((2, 13), (5, 13), (5, 18), (8, 21), (4, 21), (2, 18)); S2 = M((21, 22), (30, 22), (28, 25), (21, 25))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- everybody's
P(('kf_tree', 13, 5), ('kf_tree', 25, 6), ('kf_tree', 18, 8), ('kf_tree', 11, 11), ('kf_tree', 23, 11), ('nt_deadtree', 17, 6), ('nt_deadtree', 16, 12), ('nt_deadtree', 28, 11))
P(('cr_clear_e', 20, 16), ('cr_clear_t', 9, 12), ('cr_pink_e', 22, 15))
# ---- this year's
P(('nt_sapling', 9, 15), ('nt_sapling', 7, 14))
T('cr_pink_c', (32, 11), (6, 13), (12, 20)); T('cr_clear_c', (32, 17), (6, 12), (25, 20)); P(('hb_salt1', 27, 20), ('pf_logbench', 22, 20), ('cv_lamp_on', 16, 20), ('cr_clear_t', 32, 14))
L = h.life
L('PHANTUMP', 16, 17, 'swims', [(17, 17)], face='down', why="in it up to the chin, hoping.  It's been four months")
L('PHANTUMP', 14, 20, face='right', why="telling it that it's starting to show.  It isn't", turns=False)
L('MAWILE', 26, 18, face='up', why="looking at herself in the water.  Both of her", turns=False)
L('WOOBAT', 24, 10, 'flies', [(20, 9), (26, 9)], face='left', why='lives in the one in the middle')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
