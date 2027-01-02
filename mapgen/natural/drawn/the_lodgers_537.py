"""The Lodgers (537): the hole at the foot of the great oak on Thistledown Lea.
What it is: under the tree.  The trunk comes down through the roof at the back, and it's as big as a house.  Between every two roots there's a gap, and every gap's let.
The big thing: you're standing in a hall, with a tree for a back wall, and front doors all the way round it, and an upstairs.
Who's here, clockwise from the door: a Bidoof with a lot of wood.  A Skwovet and everything it's ever been given.  Upstairs, a Spearow, who's loud; and a Hoothoot next door to it, who's written to somebody about it.  The other side of
the stairs, a Kricketot with an instrument; and a room to let, since the Kricketot got the instrument.  Downstairs again, a Sentret with a chair at the window.  And a Doduo that has two of everything.  A Sunkern does the door.
What made it: the oak.  It wasn't asked.  0 downstairs, 1 upstairs."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Lodgers"
MOVED = {(14, 6): (33, 7), (4, 20): (5, 15), (24, 11): (11, 20)}                 # the best ball in the room to let, left behind; the candy in the Skwovet's; the herb in with the wood
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
box = lambda x0, y0, x1, y1: M((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
up = box(4, 8, 14, 11) | box(23, 8, 33, 11) | box(4, 5, 7, 8) | box(11, 5, 14, 8) | box(23, 5, 26, 8) | box(30, 6, 33, 8) | box(14, 9, 23, 11)
hall = M((11, 12), (27, 12), (27, 17), (25, 20), (25, 24), (21, 24), (21, 27), (18, 27), (18, 23), (14, 23), (11, 20))
rooms = box(3, 14, 12, 16) | box(6, 19, 13, 21) | box(26, 13, 35, 16) | box(23, 20, 31, 23)
floor = up | hall | rooms
d = C(); d.area('_', (11, 12), (13, 12), (14, 14), (22, 14), (23, 12), (25, 12), (25, 14), (21, 19), (21, 27), (18, 27), (18, 19), (14, 17), (12, 14))
h = Dyed(W, H, 57, rock('brown'), "0-29| 4", d.text(), {}, roads=[], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.zeros((H, W), int); low[up] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(11, 11, 2, 1, 'brown'); h.flight(23, 11, 2, 1, 'brown'); h.road(('patch', 'S_floorpatch_'), d.g == '_')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces and not (16 < x < 21 and y > 1): L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the tree: what of it comes down here
part(h, 'pf_g_tree6', 15, 6, [5, 6, 7])
for c in (3, 4): h.raws.append((2, 15 + c, 5, next(int(K.STAMPS['pf_g_tree6']['layers'][z][4][c]) for z in (2, 1, 0) if K.STAMPS['pf_g_tree6']['layers'][z][4][c])))
# ---- upstairs: the Spearow's, the Hoothoot's, the Kricketot's, and the one to let
T('cv_nest', (5, 5), (6, 6)); T('hb_rope', (4, 7)); P(('mn_books', 11, 4), ('mn_books', 12, 4), ('mn_clock', 14, 4)); P(('mn_harp', 23, 4), ('mn_harp', 26, 4)); T('mn_gramophone', (24, 5)); T('mn_trunk', (30, 6)); T('mn_hatboxes', (31, 6))
# ---- downstairs: the Skwovet's, the Bidoof's, the Sentret's, the Doduo's
T('hb_keg', (3, 14), (4, 14)); T('wr_sacks', (5, 14), (3, 16)); T('E_rock0', (6, 14), (4, 16), (5, 16)); T('E_rock1', (7, 14), (3, 15), (6, 16)); P(('hb_barrel', 8, 13))
P(('fw_wood', 6, 19), ('fw_wood', 6, 20), ('nt_log', 8, 19), ('nt_log', 7, 21), ('fw_wood', 9, 21))
P(('mn_window', 33, 11)); T('mn_dch_up', (33, 14)); T('mn_tea', (31, 13)); T('mn_globe', (35, 13))
T('mn_dch_down', (27, 20), (29, 20)); T('mn_soil', (31, 20), (31, 22)); P(('mn_coat', 25, 20), ('mn_coat', 26, 20)); T('hb_keg', (30, 23), (31, 23))
P(('mn_mat', 18, 25)); T('nt_fern1', (15, 21), (4, 10)); T('mn_orchid', (21, 23)); T('hb_rope', (26, 9)); P(('cv_lamp_on', 16, 12), ('cv_lamp_on', 21, 12))
L = h.life
L('SPEAROW', 6, 8, face='right', why='number five.  Is loud'); L('HOOTHOOT', 13, 7, 'sleeps', face='down', why="number six.  Works nights.  Has written to somebody about number five")
L('KRICKETOT', 25, 7, face='down', why='number seven.  Is learning'); L('SKWOVET', 8, 15, face='right', why="number three.  Has never thrown anything away")
L('BIDOOF', 10, 20, 'walks', [(13, 20)], face='right', why='number one.  Is putting up a shelf'); L('SENTRET', 33, 15, face='up', why='number two.  Sits at the window all day and knows what time you came in', turns=False)
L('DODUO', 28, 22, face='down', why='number four.  Has two of everything'); L('SUNKERN', 17, 22, face='right', why="does the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
