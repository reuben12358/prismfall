"""Cinderhorn Slag Grotto (667): the hole in the wall on the second floor, over the Directorate's tap.  It keeps its name: the post by the door says it.
What it is: the forgemasters' cooling floor.  They cut five beds in it, side by side, and tipped what was left in the crucible into the first, and raked it along a bed a day till it was cold enough to break up and throw out.
What's happened since: they stopped pouring.  The vein under the first bed never did.  So there are still five beds, and they still go from one end to the other, like the handles on a bath.
The big thing: the row of them, from red to cold, all across the cave.
Who's here: everybody's found the one that suits them.  A Magcargo in the first, up to the neck.  Two Slugma in the second.  A Turtonator in the third, who's booked it.  A Druddigon in the fourth, asleep.  And the fifth's got rain in it,
off the other side of the mountain, and a Magby has been dared.
0 all of it.
Where things are: the candy's on the rail where the crucible ran; the elixir's in the fourth bed, under the Druddigon's nose; the stone's with the rakes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Cinderhorn Slag Grotto"
W, H = 30, 30; P1 = K.P1
MOVED = {(13, 6): (20, 8), (18, 11): (17, 14), (6, 12): (5, 20)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
d.g[A((2, 9), (5, 9), (5, 8), (14, 8), (14, 7), (22, 7), (22, 8), (27, 8), (27, 18), (24, 19), (23, 21), (17, 21), (17, 27), (14, 27), (14, 23), (9, 23), (8, 22), (3, 22), (3, 19), (2, 18))] = '.'
d.g[23:25, 13] = '.'; floor = d.g != '#'
# ---- the paving, and five holes in it
box('_', 2, 9, 26, 17)
for x in (7, 12, 17): box('.', x, 11, x + 2, 15)
d.g[11:16, 0:5] = '~'; d.g[11:16, 22:25] = '%'
h = Dyed(W, H, 61, rock('basalt'), "0-29| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), pond=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron')], steps='basalt', shade='n', hedge='char', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
hole = floor | (h.c == '~'); far = ND.distance_transform_cdt(np.pad(~hole, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(hole, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~hole
h.raws += [(1, 14 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
# ---- what's in the three in the middle: one still cracked with red, one with a skin on it, one you could walk on in your socks
fill = lambda x0, k: h.raws.extend((0, x, y, P1(k + '0132'[(x + y * 2) % 4])) for y in range(11, 16) for x in range(x0, x0 + 3))
fill(7, 'L_f'); fill(12, 'L_f'); fill(17, 'S_f')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
T('gd_crack0', (7, 11), (8, 13), (7, 15), (9, 12), (13, 12)); T('gd_crack1', (8, 11), (9, 13), (8, 15), (7, 14), (9, 14), (14, 14)); T('cr_red_c', (9, 11)); T('cr_orange_c', (8, 14), (12, 11)); T('L_rubble0', (12, 14), (14, 11)); T('L_rock1', (14, 15)); T('S_rubble0', (17, 11), (19, 14)); T('S_rubble1', (18, 15))
T('cr_grey_c', (19, 11)); T('S_rock1', (17, 15))
# ---- the rail the crucible ran on, and the crucible
T('cv_rail_h', *[(x, 8) for x in range(5, 27)]); P(('hb_crane', 4, 3),)
# ---- what broke out of it cold, in a heap by colour, and the rakes
P(('cr_orange_e', 24, 17), ('cr_teal_e', 21, 18), ('cr_yellow_e', 22, 18)); T('cr_teal_c', (22, 20), (20, 20)); T('cr_orange_c', (23, 19)); T('cr_yellow_c', (21, 20))
P(('wr_rack', 4, 18), ('hb_barrel2', 8, 20), ('hb_boxes', 5, 20), ('pf_signpost', 13, 23), ('fw_brazier', 18, 19), ('E_stal', 26, 6)); T('cv_tools', (7, 21)); T('hb_rope', (4, 21)); T('cv_cart', (17, 8)); T('lm_junk2', (9, 19))
T('E_rubble0', (11, 20), (16, 22), (20, 18)); T('E_rubble1', (14, 19), (15, 24), (12, 22)); T('E_rock1', (10, 21), (24, 7)); T('E_rock0', (3, 19))
L('MAGCARGO', 2, 13, 'flies', [(3, 12), (2, 14)], face='right', why="the first bed.  Up to the neck, and thinks it could do with a drop more hot")
L('SLUGMA', 8, 12, 'sleeps', face='right', why="the second bed"); L('SLUGMA', 9, 15, 'sleeps', face='left', why="the second bed, the other end")
L('TURTONATOR', 13, 13, 'sleeps', face='down', why="the third.  Has it every day at this time, and everybody knows")
L('DRUDDIGON', 18, 13, 'sleeps', face='left', why="the fourth.  Came up from the quarry with stiff wings, and was told to lie down")
L('MAGBY', 25, 13, face='left', why="the fifth's got water in it.  It's been dared, and it's got one toe as far as the edge")
L('GRAVELER', 16, 19, face='up', why="can't feel it, hot or cold.  Comes for the company")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
