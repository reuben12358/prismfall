"""Skaldfast, the Great Hall (923).
WHO BUILT IT   Nobody.  They hollowed out the glacier and put a front on it.
WHAT IT'S FOR  It was for singing.  It's for talking about the war, and nobody sings.
THE BIG THING  They couldn't agree how warm the room should be.  So the Thane's half's been left as it is, which is ice; and the other half's got boards down and braziers in, for the Dominar's people, and it's melting.
               The table goes across the middle, one plank, with frost on his end.  Kassan's put himself at the join, where it's just right.
WHAT'S COMING OUT OF THE WALL   A Mamoswine.  It's been in there since before there were thanes.  Another fortnight of talks and it'll have its back legs.
THE PLAN       A cave cut roughly square.  You've got to go round one end of the table or the other to get to the Thane, and everybody sees which.  The ward's through the ice on the left, with a fire of its own, and the map's through the ice on
               the right, with the front set out on it: the glacier, the sand, the railway, and them.
WHERE THEY STAND  The Thane 18,6; the table's read from 17,16; Kassan 20,18; the banners 14,19; Sister Astrid 7,15; the clerk 28,19."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 37, 29; P1 = K.P1
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
d = Canvas(W, H, '#')
# ================================ THE HOLLOW: the hall, the ward, the map room, and the ways through
d.area('.', (14, 5), (23, 5), (25, 7), (25, 9), (26, 10), (26, 14), (25, 16), (25, 24), (22, 26), (15, 26), (12, 24), (11, 20), (11, 13), (12, 9), (12, 6))
d.area('.', (4, 13), (8, 13), (9, 15), (9, 22), (7, 24), (4, 24), (3, 22), (3, 14)); d.area('.', (29, 14), (33, 14), (34, 16), (34, 22), (32, 24), (29, 24), (28, 22), (28, 15))
d.area('.', (9, 18), (12, 18), (12, 21), (9, 21)); d.area('.', (25, 18), (29, 18), (29, 21), (25, 21)); d.area('.', (16, 25), (21, 25), (21, 29), (16, 29))
h = Sketch(W, H, 59, rock('ice'), "0-28| 0", d.text(), {}, steps='ice', ground=P1('fl_plank'), ease=False)
rock_ = d.g == '#'; far = ND.distance_transform_cdt(np.pad(rock_, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht[:] = np.minimum(far, 2); h.wild[:] = False; h.ridges = True
# ================================ THE TWO HALVES.  Where the ice has got to, a row at a time
ICE = {5: 17, 6: 17, 7: 17, 8: 16, 9: 16, 10: 15, 11: 15, 12: 16, 13: 16, 14: 17, 15: 17, 16: 17, 17: 17, 18: 17, 19: 16, 20: 15, 21: 15, 22: 16, 23: 16, 24: 17, 25: 17, 26: 17, 27: 17, 28: 17}
for y in range(H):
    for x in range(W):
        if not rock_[y, x]: h.raws.append((0, x, y, P1('wf_s00') if 10 < x <= ICE.get(y, 0) else P1('fl_oak') if 10 < x < 27 else P1('fl_plank')))
        elif far[y, x] <= 2: h.raws.append((0, x, y, P1('wf_s00')))
        else: h.raws += [(0, x, y, NIGHT), (1, x, y, 0), (2, x, y, 505)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(x, y, *rows): [T(t, (x + i, y + j)) for j, r in enumerate(rows) for i, t in enumerate(r) if t]
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
STOOL, PAGE = 5147, 2869
# ================================ THE TABLE.  One plank
for x in range(13, 24): h.raws += [(0, x, 14, 14320 + x % 3), (0, x, 15, 14320 + x % 3), (1, x, 16, 14330)]; solid((x, 14), (x, 15), (x, 16))
T('fw_drift0', (13, 14)); T('fw_drift1', (14, 15)); T('mn_dt_plate', (15, 14), (20, 14), (22, 14)); h.raws += [(0, 15, 15, P1('fl_navy')), (0, 22, 15, P1('fl_carpet'))]; T('mn_dt_cand', (21, 15)); T('mn_orchid', (18, 14)); T(PAGE, (17, 15), (19, 15))
T(STOOL, (14, 13), (16, 13), (15, 17)); T('mn_chairR_down', (20, 13), (22, 13)); T('mn_chair_up', (18, 17))
# ================================ HIS HALF.  There's a fire laid.  He isn't going to light it
T('mn_chairR_down', (18, 5)); P(('wr_ban_ise', 15, 4), ('wr_ban_ise', 12, 9), ('wr_ban_ise', 13, 21), ('fw_sled', 12, 18), ('fw_wood', 12, 11))
T('wr_firering', (14, 11)); T('fw_drift0', (13, 8), (12, 20)); T('fw_drift1', (16, 10), (14, 24)); T('fw_drift2', (11, 15), (15, 20)); P(('mn_bench', 13, 25),)
# ================================ THEIRS.  Braziers, and something under every drip
P(('fw_brazier', 20, 10), ('fw_brazier', 24, 16), ('fw_brazier', 22, 20), ('pf_beacon', 21, 6), ('wr_ban_ash', 23, 9), ('wr_ban_ash', 24, 21), ('hb_barrel2', 24, 12), ('mn_coat', 22, 24)); T('hb_keg', (19, 11), (20, 22), (23, 18)); T('fw_hole', (22, 12), (19, 19), (21, 24), (24, 19), (20, 8), (18, 22), (22, 17))
# ================================ WHAT'S COMING OUT OF THE WALL
P(('x_boulder_ice', 25, 8), ('x_boulder_ice', 26, 11))
# ================================ THE WARD
P(('mn_fire_lit', 4, 12), ('gw_rack', 5, 22), ('hb_barrel2', 3, 14)); solid((3, 17), (4, 17), (3, 18), (4, 18), (3, 19), (4, 19)); block(3, 16, (2878, 2879), (2886, 2887), (2894, 2895), (2902, 2903)); P(('mn_sofa', 7, 16),); T('mn_sideboard', (8, 21)); T('mn_dt_cand', (8, 21)); T('mn_orchid', (5, 18))
# ================================ THE FRONT, on a table.  The glacier, the sand, the sea along the top; the line up the middle; and them
MAP = (('wf_s00', 'wf_s00', 12409, 12409, 12409, 'fl_carpet'), ('wf_s00', 'fl_yellow', 'fl_yellow', 'fl_yellow', 'fl_yellow', 'fl_carpet'), ('wf_s00', 'wf_s00', 'fl_yellow', 'fl_yellow', 'fl_yellow', 'fl_brick'))
for j, r in enumerate(MAP):
    for i, t in enumerate(r): h.raws.append((0, 28 + i, 15 + j, t if isinstance(t, int) else P1(t))); solid((28 + i, 15 + j))
for x in range(28, 34): h.raws.append((1, x, 18, 14330)); solid((x, 18))
T('cv_rail_v', (31, 16), (31, 17)); T(2233, (33, 16)); T('fw_drift0', (28, 16)); P(('mn_books', 32, 13), ('wr_rack', 29, 13), ('cv_lamp_on', 33, 20), ('hb_boxes', 28, 22)); T(STOOL, (31, 19))
# ================================ who's here
L('MAMOSWINE', 25, 11, 'flies', [(25, 11)], face='left', why="has been asleep for eleven thousand years, and it's too hot")
L('VANILLITE', 16, 12, face='right', why="has been told where the line is, and is looking at the other side of it")
L('HOUNDOUR', 23, 21, 'sleeps', face='left', why="came with the Dominar's people, and has found the one good thing about the place")
L('MUNCHLAX', 18, 13, face='down', why="is neutral.  It's had the dates, and then it had the dates that were under those")
L('AUDINO', 7, 19, 'flies', [(7, 19)], face='left', why="listens to people's chests, and can tell which of them says he's fine")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
