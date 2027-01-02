"""The Count (515): the hole beside the shut lane in Gossamer Wood.
What it is: where the Greedent counts his acorns.  He does it every night, out loud, from up on his stone, and it never comes to the same number twice.  He thinks he's bad at it.
The big thing: the ranks.  Every nut he's got, set out square on the floor in front of him, like an army.  Some of the nuts are Seedot.
Who's here: the Greedent, up on the stone with his back to the one thing he ought to be looking at.  Four Seedot, still in the ranks, not moving.  Two more on their way round behind him.  One with its head already out of the hole.
Small places: the way round the back of the stone, a yard wide, which he's too fat to have ever been down; the crack at the end of it; the blanks in the ranks.
What made it: water, a long time ago, and then the one on top of the stone, who has squared it off with his tail.
0 the floor, 1 his stone."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Count"
MOVED = {(26, 14): (18, 9), (7, 11): (21, 9), (11, 9): (13, 16), (21, 7): (23, 5)}     # him, on the middle of the stone; the best ball beside him where he can see it; the candy's in the ranks, counted as a nut; the powder's on the way out, off somebody's wing
WAIVE = {(26, 13)}                                                                                              # where he used to hop back to when he lost; the square above his new place is open
W, H = 34, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
hall = M((6, 12), (13, 12), (13, 13), (24, 13), (24, 12), (28, 12), (28, 17), (26, 19), (19, 19), (19, 23), (16, 23), (16, 19), (9, 19), (6, 17))
back = M((9, 6), (11, 4), (25, 4), (25, 6), (13, 6), (12, 7), (12, 14), (9, 14))                                            # the way round behind him
stone = M((15, 8), (23, 8), (23, 13), (15, 13))
floor = hall | back
d = C()
d.area('_', (16, 13), (21, 13), (21, 15), (20, 19), (19, 19), (19, 23), (16, 23), (16, 19))                       # worn, where he comes down to check
h = Dyed(W, H, 57, rock('moss'), "0-25| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='moss', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((5, 7), (9, 7), (9, 12), (5, 12)) | M((26, 6), (29, 6), (30, 12), (26, 12)); S2 = M((20, 20), (26, 19), (26, 22), (20, 23))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2)
h.ht[8:13, 15:23] = 1; h.ht[6:8, 13:25] = 2; h.ht[8:12, 13:15] = 2; h.ht[8:12, 23:25] = 2
h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(17, 12, 4, 1, 'moss')
dark = ND.binary_erosion(~floor & ~g1 & ~g2 & ~grow(stone), np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
h.mouth(22, 3); h.knock = [(22, 3)]                                                                                # the crack they go out by
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the ranks: square, a step between each, right up to the edge of the way down the middle; and the heap he hasn't got to
T('E_rock0', (7, 14), (11, 14), (13, 14), (7, 16), (9, 16), (9, 18), (11, 18), (22, 14), (26, 14), (22, 16), (24, 16), (24, 18), (22, 18))
T('E_rock1', (27, 13), (25, 13), (26, 13), (26, 12), (27, 12), (25, 12)); T('E_rock0', (24, 12))
P(('x_boulder_moss', 15, 8)); T('nt_fern1', (22, 8), (6, 13)); T('nt_fern1', (12, 7), (9, 9), (27, 17))
L = h.life
for x, y, why in ((9, 14, "one of the nuts.  Isn't breathing"), (11, 16, 'one of the nuts.  Waiting for him to lose his place'), (24, 14, 'one of the nuts'), (26, 16, 'one of the nuts, and would like you to stop looking at it')): L('SEEDOT', x, y, face='down', why=why, turns=False)
L('SEEDOT', 10, 12, 'walks', [(10, 7)], face='up', why="out of the ranks, and losing its nerve at the corner")
L('SEEDOT', 20, 4, 'walks', [(14, 4)], face='right', why='nearly there.  Keeps going back for the other one')
L('SEEDOT', 22, 4, face='up', why='has its head out of the hole, seeing if anybody is about', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
