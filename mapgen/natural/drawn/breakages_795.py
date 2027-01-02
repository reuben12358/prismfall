"""Breakages (795): the mouth in the lump of rock at the corner of the gallery, at the bottom of the Darkglass Mine.
What it is: the showroom.  When there was a company, buyers came down in the lift, and were given a drink, and shown what you could make out of black glass if you were careful.  Plates, mostly.  Vases.  Nothing in here was ever meant to be
touched.
What's happened since: it's hot out there, and it's cool in here.  A Rhydon backed in to get out of it, without looking.
The big thing: shelf after shelf of the thinnest glass there is, wall to wall, and a Rhydon in the middle with one foot up.  It hasn't breathed since Monday.  It's got a tail.
Who's here: him.  A Mawile, whose shop it is, with her hands over her eyes.  A Sableye with its arms out, ready, on one side of him.  An Excadrill trying to talk him out a foot at a time.  A Dugtrio who's come up in the middle of the floor and
wishes it hadn't.  A Deino, asleep out at the back, which is where they said it had better wait.
0 all of it.
Where things are: the candy's by the till; the ether's out at the back, with the packing; the herb's by the bar."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Breakages"
W, H = 30, 26; P1 = K.P1
MOVED = {(23, 7): (18, 16), (5, 10): (26, 9), (17, 7): (8, 15)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
shop = box(5, 6, 22, 16); back = A((22, 6), (26, 6), (27, 8), (27, 12), (25, 13), (22, 13)); way = box(14, 17, 16, 22)
d.g[shop | back | way] = '.'; floor = d.g == '.'
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, steps='basalt', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(0, int(x), int(y), P1('fl_diamond')) for y, x in np.argwhere(shop | box(14, 17, 16, 21))]                  # the company's own floor
h.raws += [(1, 14 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the carpet, up the middle, as far as he's got
for x, k in ((14, 'w'), (15, ''), (16, 'e')):
    for y in range(10, 20): h.raws.append((1, x, y, P1('mn_rugB_' + (('n' if y == 10 else 's' if y == 19 else '') + k or 'c'))))
# ---- the cabinets, all along the back
P(*[('mn_china', x, 6) for x in (5, 7, 9, 11, 17, 19, 21)])
# ---- the cases, down each side
for y in (10, 13): T('mn_case_l', (6, y), (18, y)); T('mn_case_m', (7, y), (8, y), (9, y), (10, y), (19, y), (20, y), (21, y)); T('mn_case_r', (11, y), (22, y))
# ---- and the vases.  They're all round him, and there's a light over him, and that's glass as well
T('mn_plinth', (14, 10), (16, 10), (13, 11), (17, 11), (13, 13), (17, 13), (12, 8), (18, 8), (5, 12), (5, 9)); P(('mn_chandelier', 14, 8), ('mn_palm', 13, 15), ('mn_palm', 17, 15), ('mn_bust', 13, 5), ('mn_bust', 16, 5))
T('cr_grey_c', (13, 14))                                                                                       # one.  Only the one, so far
# ---- where they gave you a drink, and where you paid
P(('lm_bar', 6, 16),); T('lm_counter_l', (19, 15)); T('lm_counter_m', (20, 15)); T('lm_counter_r', (21, 15)); T('mn_table_s', (10, 16)); T('mn_chair_left', (11, 16))
# ---- and out at the back, where it's packed
P(('hb_boxes', 25, 6), ('hb_boxes2', 23, 6), ('hb_crates4', 23, 11), ('cv_lamp_on', 27, 9)); T('wr_sacks', (26, 10)); T('L_rubble0', (25, 9)); T('L_rubble1', (24, 12)); P(('cr_grey_t', 27, 7),)
L('RHYDON', 15, 12, face='down', turns=False, why="hasn't breathed since Monday.  It's all right as long as it doesn't think about its tail")
L('MAWILE', 20, 16, face='down', turns=False, why="it's her shop.  She's got her hands over her eyes.  She's going to look when somebody tells her")
L('EXCADRILL', 15, 15, face='up', turns=False, why="talking him out of it.  Left foot.  No.  Your other left")
L('SABLEYE', 16, 14, face='up', turns=False, why="has got its arms out, ready.  It can't think which one he'll get first, and it's only got the two arms")
L('DUGTRIO', 11, 12, face='right', turns=False, why="came up in the middle of the floor, had a look round, and wishes it hadn't")
L('DEINO', 24, 10, 'sleeps', face='left', why="was told to wait out at the back.  It's for the best")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
