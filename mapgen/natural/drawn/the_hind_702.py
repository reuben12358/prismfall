"""The Hind (702): the hole in the grass below the white hart's feet, on the Hart's Run.
What it is: the other half of the picture.  Everybody knows the hart on the hill.  Whoever cut him cut her first, down here where nobody'd see, lying down with her head up, looking the way he'd come.
The big thing: her.  She's as big as the cave.  The cave's only the room she needed.
Since: the Crown has him whitened every spring, with a clerk.  She gets done by whoever's passing.
Who's here: a Leavanny going along her back with a handful of leaves, sweeping.  An Audino on the front hoof, with a lump of chalk, being careful at the edge.  A Sawsbuck asleep with his chin next to hers.  A Bramblin that keeps
rolling over her, and gets looked at.
Small places: her eye, which is the same black stone as his; the chalk, in a heap by the door, for anybody who's got a minute; the flowers.
0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Hind"
MOVED = {(17, 7): (24, 6), (6, 9): (5, 21), (8, 13): (25, 19)}                   # the candy past the end of her nose; the ether behind her; the barb under the rock by the wall, where it can't get in a foot
W, H = 30, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
# ---- her, a square at a time
HIND = """
............##....##...
.............##..##....
.............######....
..............#####....
..............#o####...
..............########.
..............########.
.............######....
............######.....
............#####......
......###########......
#..##############......
#################......
.################......
.################......
.################......
..###############......
..#####..######........
..######...##########..
...#######..##########.
"""
X0, Y0 = 4, 4
her = {(X0 + x, Y0 + y) for y, r in enumerate(HIND.strip('\n').split('\n')) for x, c in enumerate(r) if c == '#'}
room = M((3, 12), (9, 12), (9, 11), (14, 11), (14, 3), (26, 3), (28, 6), (28, 13), (24, 15), (24, 19), (28, 20), (28, 24), (25, 25), (18, 25), (17, 27), (17, 31), (14, 31), (14, 26), (9, 25), (4, 25), (2, 22), (2, 14))
floor = room
d = C()
h = Dyed(W, H, 57, rock('chalk'), "0-33| 4", d.text(), {}, roads=[], steps='chalk', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((9, 8), (14, 7), (14, 11), (9, 11)); S2 = M((18, 25), (26, 25), (24, 29), (18, 29))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
on = np.zeros((H, W), bool)
for x, y in her: on[y, x] = True
s2 = shapes(on); h.raws += [(1, int(x), int(y), themes.TINT['street_pale'][0] + int(s2[y, x])) for y, x in np.argwhere(on)]
T('L_rock0', (X0 + 15, Y0 + 4))                                                                                   # her eye
# ---- the chalk, by the door, for anybody who's got a minute; and what's been left for her
P(('hb_salt1', 11, 24), ('x_boulder_grey', 5, 23), ('x_boulder_grey', 22, 17)); T('cv_tools', (13, 25)); T('cv_barn', (19, 25), (8, 13)); T('nt_rocks_s1', (4, 14)); T('nt_rocks_s2', (26, 23))
P(('nt_lily', 26, 8), ('nt_lily', 25, 11), ('nt_lily', 27, 10)); T('nt_fern1', (21, 3), (4, 24), (27, 21), (15, 9))
L = h.life
L('LEAVANNY', 12, 13, 'walks', [(18, 13)], face='right', why="going along her back with a handful of leaves, sweeping")
L('AUDINO', 24, 24, face='up', why='doing the front hoof, and being careful at the edge', turns=False)
L('SAWSBUCK', 24, 12, 'sleeps', face='left', why="asleep with his chin by hers.  He's here most nights")
L('BRAMBLIN', 6, 20, 'walks', [(6, 15), (14, 17)], face='right', why='rolls straight over her, and gets looked at')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
