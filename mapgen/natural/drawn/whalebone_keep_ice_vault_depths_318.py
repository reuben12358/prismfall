"""Whalebone Keep, the Ice Vault Depths (318).
WHO BUILT IT   Nobody.  The sea made these rooms, before there was anybody to put a house on top of them.  The first Thanes came down with a lamp, and cut lines in the floor, from each of the big crystals to the door, so that
               they could sing to it from a safe distance.
WHAT IT'S FOR  Singing.
THE BIG THING  The lines.  There are four of them, they cross, they go round whatever was in the way, and they all end up at one door.  Behind it there's no more floor to speak of: two
               horns of rock, a spit as wide as three people, black water all round, and it's at the end of the spit.
THE PLAN       The puzzle's as it was, square for square where it matters: five rooms, four walls of ice one square wide, and the door.  The rock round it was never straight, so it isn't now.
SMALL PLACES   The foot of the stair, where somebody from the house has always left a lamp.  The bone pillar, which is the only one of the four a person put up, and what they left in front of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 33, 33; P1 = K.P1
d = Canvas(W, H, '#'); A = lambda k, *p, **o: d.area(k, *p, **o)
# ---- the foot of the stair, and the way on
A('.', (12, 4), (15, 3), (18, 3), (21, 4), (22, 6), (21, 8), (18, 8), (18, 10), (15, 10), (15, 8), (12, 8), (11, 6)); d.g[2:4, 15:18] = '.'
# ---- the crossing
A('.', (11, 11), (14, 10), (20, 10), (23, 11), (23, 15), (22, 18), (23, 20), (22, 22), (17, 22), (11, 22), (10, 20), (11, 17), (10, 14))
# ---- the two galleries and the two cloisters, each its own shape
A('.', (5, 10), (7, 10), (8, 12), (8, 14), (7, 15), (8, 16), (6, 17), (3, 17), (3, 14), (4, 12)); A('.', (26, 10), (28, 10), (29, 12), (30, 14), (30, 16), (27, 17), (25, 15), (25, 11))
A('.', (5, 20), (8, 20), (8, 23), (7, 25), (7, 27), (4, 27), (4, 22)); A('.', (25, 20), (28, 20), (30, 23), (30, 25), (28, 27), (26, 26), (25, 23))
for y in (12, 21): d.g[y, 8:10] = '.'; d.g[y, 23:25] = '.'                                                        # one square wide, and an ice wall in each
# ---- the door, and where it sleeps
d.g[22:25, 16] = '.'
A('~', (8, 28), (10, 26), (12, 25.5), (14, 25), (19, 25), (22, 26), (24, 28), (27, 29), (28, 34), (4, 34), (5, 30))
A('.', (14, 24), (19, 24), (20, 25), (22, 27), (22, 31), (20, 32), (13, 32), (11, 31), (11, 27), (13, 25)); d.g[32, 6:27] = '~'
d.g[28:33, 13:15] = '~'; d.g[28:33, 18:20] = '~'; d.g[31:33, 10:23] = '~'; d.g[27:32, 15:18] = '.'; d.g[30, 20:23] = '~'; d.g[24:26, 20:22] = '.'
# ---- two pools in the crossing.  The left one's deeper
d.g[14:16, 11:13] = '~'; d.g[16:18, 11:14] = '~'; d.g[18, 12:14] = '~'; d.g[15, 20:22] = '~'; d.g[16:18, 19:22] = '~'
wall = d.g == '#'
h = Sketch(W, H, 57, rock('ice'), "0-32| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='ice', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(wall, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(wall, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = wall
def late(L, was=h.late):
    for y, x in np.argwhere(wall & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
# ================================ THE LINES.  Written out a square at a time, the way they were cut
LOW = [(12, 7), (13, 7), (14, 7), (15, 7), (15, 8), (15, 9), (15, 10), (15, 11), (14, 11), (13, 11), (12, 11), (12, 12), (11, 12), (10, 12)]
MID = [(6, 13), (6, 12), (7, 12), (8, 12), (9, 12), (16, 11), (17, 11), (18, 11), (19, 11), (20, 11), (20, 12), (21, 12), (22, 12), (23, 12), (24, 12)]
HIGH = [(26, 13), (26, 12), (25, 12), (18, 12), (18, 13), (18, 14), (17, 14), (17, 15), (17, 16), (17, 17), (17, 18), (16, 18), (15, 18), (15, 19), (15, 20), (14, 20), (13, 20), (12, 20), (12, 21), (11, 21), (10, 21), (9, 21), (8, 21), (7, 21)]
WHALE = [(5, 24), (6, 24), (6, 23), (6, 22), (6, 21), (15, 21), (16, 21), (17, 21), (17, 20), (18, 20), (19, 20), (19, 21), (20, 21), (21, 21), (22, 21), (23, 21), (24, 21), (25, 21), (16, 22), (16, 23), (16, 24)]
line = np.zeros((H, W), bool)
for x, y in LOW + MID + HIGH + WHALE: line[y, x] = True
sh = shapes(line); h.raws += [(1, int(x), int(y), P1('wf_s%02d' % sh[y, x])) for y, x in np.argwhere(line)]
h.raws += [(1, x, y, P1('st_ice%d' % i)) for i, x in enumerate((15, 16, 17)) for y in (2, 3)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ================================ the four: the low one's blue, the middle one's two, the high one's pink, and the last's a bone, and somebody put it there
P(('cr_blue_t', 12, 5), ('cr_blue_e', 11, 5), ('cr_teal_t', 5, 12), ('cr_teal_e', 4, 12), ('cr_pink_t', 27, 12), ('cr_pink_e', 28, 11), ('pf_whalebone', 5, 22))
T(2233, (4, 23), (4, 24)); T('wr_bones0', (5, 20))
P(('fw_stone', 20, 5), ('fw_stone', 27, 22), ('fw_stone', 16, 26))
# ================================ the foot of the stair, and what else is down here
P(('cv_lamp_on', 18, 3), ('pf_stonebench', 18, 7), ('L_stal', 13, 3), ('x_boulder_ice', 21, 19), ('cr_clear_t', 10, 14), ('cr_clear_e', 22, 13), ('L_stal', 29, 13), ('cr_teal_t', 29, 22), ('L_stal', 25, 24), ('cr_clear_e', 7, 15), ('cr_blue_e', 13, 23), ('cr_clear_t', 20, 24)); T('fw_drift0', (12, 4), (28, 21)); T('fw_drift1', (7, 25), (26, 15)); T('fw_drift2', (10, 19), (13, 10)); T('cr_pink_c', (26, 14), (29, 16)); T('cr_blue_c', (20, 7)); T('cr_teal_c', (6, 15)); T('L_rock0', (18, 21), (29, 25)); T('L_rubble0', (21, 9), (15, 25)); T('L_rubble1', (4, 16), (14, 13))
# ================================ who's here.  Nobody makes a noise but one
L('LAPRAS', 12, 16, 'swims', [(12, 17)], face='right', why="knows the low note, and gives it back when you strike the blue one")
L('CARBINK', 28, 14, 'flies', [(28, 14)], face='left', why="has been standing with the pink ones so long it thinks it's one of the four.  If you hit it, it says ow")
L('LANTURN', 8, 30, 'swims', [(9, 31), (7, 29)], face='right', why="comes up to see who's brought a lamp"); L('CHINCHOU', 7, 31, 'swims', [(8, 32), (6, 31)], face='right', why="comes up behind it, to see who it's looking at")
L('FRILLISH', 24, 30, 'swims', [(24, 31), (25, 29)], face='left', why="drifts round the whale with the other one.  Neither of them has ever touched it"); L('FRILLISH', 25, 32, 'swims', [(23, 32), (26, 31)], face='left', why="is the other one")
L('SNORUNT', 6, 26, face='up', why="brings the candles.  It doesn't know who the bone was, and thinks it ought to have some")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
