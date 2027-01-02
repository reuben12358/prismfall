"""Until the Curtain Call (543): the hole in the conservatory floor, at Thistledown Manor.
What it is: the grave trap.  The conservatory's the graveyard scene, and when anybody's buried in it they come down through the floor; and then they've got to wait somewhere till the bows.  If you go in the second act it's a long wait.
The big thing: the row of chairs, along the wall under the trap, in the order they died.
Who's here: a Phantump in the first chair, who's been dead since scene two.  Another, dead since the duel, who can't stop talking about it.  A Mawile at the table, playing patience with a pack that hasn't got a queen.  A Kricketot by
the steps, who's the call-boy, and has never yet had to call anybody.  A Hoothoot up on the ladder rail, keeping an ear out for the applause.
Small places: the steps up to the trap, with the spade; the table, with the tea gone cold; the tombs that haven't been wanted yet; the wardrobe for changing out of your shroud.
What made it: stage carpenters.  It's square, and it's in the earth under the house.  0 the floor, 1 the landing under the trap."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Until the Curtain Call"
MOVED = {(6, 6): (26, 15), (11, 9): (16, 15), (15, 7): (9, 8)}                   # the best ball in with the spare tombs; the candy by the lamp, where somebody was looking for it; the seed on the landing, out of somebody's grave flowers
W, H = 34, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
box = lambda x0, y0, x1, y1: M((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
land = box(6, 6, 11, 9); room = box(6, 9, 22, 17); yard = box(21, 11, 28, 17); way = box(16, 17, 18, 22)
floor = land | room | yard | way
d = C()
h = Dyed(W, H, 57, rock('brown'), "0-25| 4", d.text(), {}, roads=[], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.zeros((H, W), int); low[6:10, 6:12] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(8, 9, 2, 1, 'brown')
for y, x in np.argwhere(box(7, 11, 21, 16)): h.raws.append((0, int(x), int(y), P1('N_f%d' % (y % 2 * 2 + x % 2))))                                  # boards
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
def stone(c, r, x, y):
    """one of the real headstones, two squares of the graveyard piece, column c, rows r and r + 1"""
    for j in (0, 1): h.bit('gl_graves', c, r + j, (x, y + j))
# ---- the trap, and the way down from it
P(('cv_ladder', 8, 5))
T('hb_rope', (11, 7)); T('mn_soil', (6, 8)); T('E_rubble0', (7, 8), (10, 8)); T('E_rubble1', (9, 6))
# ---- the chairs, in the order they died, and by each of them what did it
T('mn_dch_down', (14, 9), (16, 9), (19, 9), (21, 9)); T('mn_chairR_down', (17, 9)); T('mn_chair_down', (20, 9)); T('wr_bones1', (16, 10)); T('mn_umbrella', (19, 10)); T('mn_dt_plate', (21, 10))
# ---- the table, with the cards on it
for x in range(11, 16):
    for y, r in ((13, 'n'), (14, 's')): T('mn_dt_' + r + ('w' if x == 11 else 'e' if x == 15 else ''), (x, y))
T('mn_dt_cand', (13, 13)); T('mn_dt_plate', (11, 13), (15, 13)); T('mn_dch_right', (10, 14)); T('mn_dch_left', (16, 13)); T('mn_dch_up', (14, 15))
# ---- the ones that haven't been wanted yet
stone(3, 4, 23, 11); stone(5, 4, 25, 11); stone(3, 6, 27, 11); stone(5, 6, 24, 14); P(('mn_statue', 28, 13)); h.bit('gl_graves', 4, 5, (22, 12))
# ---- changing
P(('mn_coat', 6, 11), ('mn_dummy', 6, 13)); T('mn_hatboxes', (6, 16)); T('mn_trunk', (7, 16)); P(('cv_lamp_on', 20, 15), ('mn_clock', 13, 8))
L = h.life
L('PHANTUMP', 15, 9, face='down', why='in the first chair.  Dead since scene two', turns=False)
L('PHANTUMP', 18, 9, face='left', why="dead since the duel, and can't stop talking about it")
L('MAWILE', 12, 15, face='up', why="playing patience, with a pack that hasn't got a queen", turns=False)
L('KRICKETOT', 10, 10, face='up', why="the call-boy.  Has never had to call anybody yet", turns=False)
L('HOOTHOOT', 10, 7, face='down', why='keeping an ear out for the applause')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
