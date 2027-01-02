"""The Understudies (534): the hole in the bank next to the pageant field on Marram Down.
What it is: it was the players' store.  The wild ones have listened to sixty summers of the Ogre and the Loyal Three through that door, and when the store was cleared out they moved in and put it on themselves.
The big thing: the stage.  Proper boards, a velvet curtain that must have been somebody's best, footlights, and a full house.
Who's here: a Meowth, giving his Ogre.  The Loyal Three: a Lillipup, a Fidough, and a Smoliv, because they were one short.  In the seats: two Kricketot who are the band, a Gossifleur in the front row who cries at it
every night, a Spinarak that's come for the curtain, and a Hoothoot at the back who saw the original and says so.
Small places: the side of the stage, with the trunk, the glass and the coat on its stand, where they wait to go on; the good seats, which are logs; the back wall, where you stand if you're late.
Sand, like the rest of the hill.  0 the floor, 1 the stage."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Understudies"
MOVED = {(22, 6): (5, 8), (6, 10): (23, 16), (16, 8): (19, 9)}                  # the best ball in the corner where they get changed; the potion dropped at the end of a row; the fire stone's a prop
W, H = 30, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
stage = M((9, 7), (22, 7), (22, 12), (9, 12))
side = M((4, 7), (10, 7), (10, 12), (4, 12))
house = M((5, 11), (9, 12), (23, 12), (25, 14), (25, 17), (22, 19), (17, 19), (17, 23), (14, 23), (14, 19), (7, 19), (4, 16), (4, 11))
floor = stage | side | house
d = C(); d.area('_', (14, 12), (17, 12), (17, 23), (14, 23))
h = Dyed(W, H, 57, rock('sand'), "0-25| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.zeros((H, W), int); low[:12, 9:22] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
S = M((21, 7), (26, 8), (27, 13), (22, 13)) | M((3, 17), (8, 19), (10, 22), (5, 22)); far[S & ~floor] = np.minimum(far[S & ~floor], 1)
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(20, 11, 2, 1, 'sand')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
    for x in range(10, 22):                                                                # the boards, and the curtain behind them
        for y in range(7, 11): L[:, y, x] = P1('N_f%d' % (y % 2 * 2 + x % 2)), 0, 0
        for r in (0, 1): L[:, 5 + r, x] = L[0, 5 + r, x], CURTAIN[r][(x - 10) % 4], 505
CURTAIN = [[max(int(K.STAMPS['wl_velvet']['layers'][z][3 + r][c]) for z in range(3)) for c in range(1, 5)] for r in (0, 1)]
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- on the stage
P(('mn_flats', 11, 7), ('mn_flats', 13, 7), ('nt_sapling', 20, 7), ('nt_sapling', 19, 6))
# ---- footlights
T('mn_footlight', *[(x, 12) for x in (10, 11, 12, 13, 17, 18, 19)])
# ---- where they wait to go on
T('mn_trunk_open', (4, 7)); P(('mn_mirror', 6, 6), ('mn_coat', 7, 6), ('mn_dummy', 8, 6)); T('mn_hatboxes', (4, 9))
# ---- the seats
P(('nt_log', 7, 15), ('pf_logbench', 10, 15), ('pf_logbench', 18, 15), ('nt_log', 21, 15), ('pf_logbench', 8, 17), ('nt_log', 11, 17), ('pf_logbench', 19, 17)); P(('gl_lamp', 24, 13), ('gl_lamp', 5, 12))
L = h.life
L('MEOWTH', 15, 9, face='down', why="is the Ogre.  Does the voice"); L('LILLIPUP', 12, 10, face='right', why='Hound Number One'); L('FIDOUGH', 13, 9, face='right', why='Hound Number Two'); L('SMOLIV', 17, 10, face='left', why="Hound Number Three.  They were one short", turns=False)
L('KRICKETOT', 9, 13, face='right', why='is the band'); L('KRICKETOT', 19, 13, face='left', why='is the rest of the band')
L('GOSSIFLEUR', 11, 14, face='up', why='front row.  Cries at it every night', turns=False); L('SPINARAK', 21, 14, face='up', why="only came for the curtain", turns=False)
L('HOOTHOOT', 6, 17, face='up', why='saw the original, and says so', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
