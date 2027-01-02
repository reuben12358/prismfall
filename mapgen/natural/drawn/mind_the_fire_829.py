"""Mind the Fire (829): the mouth under the lower step, on the Slag Mesa.
What it is: a hole that a Hippowdon fell asleep in, on his front, with his mouth open.  There's a fire in him.  There always has been, and it doesn't seem to hurt.
What's happened since: it's the warmest place on the Mesa, and word got round.  Somebody brought a chair.  Somebody brought a rug.  Somebody said it wanted a surround.
The big thing: the fireplace.  White stone, with a shelf on it and a clock on the shelf, and him in it.
Who's here: the Cinder-Maw, asleep.  He talks a bit.  A Meowth in the good chair with his toes out.  A Garbodor in the other, who nobody sits next to, and a Sandaconda along the rug.  An Excadrill who puts a log on, every hour, at arm's length.
Three Durant, toasting something.  And a Copperajah, by the door with her tail in her trunk, who's only come to ask if he could move, because that's the way to her house, and can't find the right moment.
0 all of it.
Where things are: the candy's on the sideboard; the elixir's in the log pile; the magnet's holding the poker up."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Mind the Fire"
W, H = 34, 26; P1 = K.P1
MOVED = {(6, 6): (27, 10), (27, 8): (20, 8), (25, 13): (14, 7), (7, 14): (17, 6)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = A((4, 10), (6, 8), (12, 8), (13, 7), (22, 7), (23, 8), (29, 8), (31, 11), (31, 15), (28, 17), (26, 19), (21, 19), (19, 21), (19, 23), (16, 23), (16, 21), (12, 19), (7, 19), (4, 16))
d.g[room] = '.'; floor = d.g == '.'; boards = R(9, 8, 25, 17) & room
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, steps='night', shade='n', hedge='ash', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
crag = A((13, 2), (15, 0), (19, 0), (21, 1), (23, 3), (23, 5), (12, 5), (12, 3))
RUG = [(x, y, P1('mn_rugR_' + (('n' if y == 10 else 's' if y == 15 else '') + ('w' if x == 12 else 'e' if x == 22 else '') or 'c'))) for y in range(10, 16) for x in range(12, 23)]
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3) & ~crag): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    for y, x in np.argwhere(boards): L[0, y, x] = P1('fl_oak')
    for x, y, t in RUG: L[0, y, x] = t
    was(L)
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the surround, what's on the shelf, and the fire either side of him
AR = K.STAMPS['stw_arch_wide']['layers']; FIRE = int(max(K.STAMPS['mn_fire_lit']['layers'][z][1][1] for z in range(3)))
P(('stw_arch_wide', 15, 4)); h.raws += [(z, 15 + i, 4 + j, (P1('L_m3a'), int(AR[1][j][i]), 0)[z]) for i in (1, 2, 3) for j in (1, 2) for z in (0, 1, 2)]
h.raws += [(2, 16, 6, FIRE), (2, 18, 6, FIRE)] + [(2, x, 3, P1('mn_rafter')) for x in range(15, 20)] + [(2, 15, 2, P1('mn_plinth')), (2, 19, 2, P1('mn_plinth')), (2, 17, 2, P1('wr_dial')), (2, 16, 2, P1('mn_dt_cand')), (2, 18, 2, P1('mn_orchid'))]
# ---- everybody's furniture
P(('mn_books2', 9, 7), ('mn_china', 24, 7), ('gl_lamp', 12, 7), ('gl_lamp', 22, 7), ('fw_wood', 20, 7), ('mn_piano', 9, 13), ('mn_palm', 25, 15), ('hb_washline', 22, 13), ('mn_palm', 8, 9), ('mn_sideboard2', 26, 9), ('pf_logbench', 16, 14)); T('mn_chairR_right', (13, 11)); T('mn_chairR_left', (21, 11)); T('mn_table_s', (12, 12)); T('mn_dch_up', (10, 15))
P(('hb_barrel2', 29, 9), ('L_stal', 5, 9), ('L_stal', 30, 14), ('hb_boxes', 5, 14)); B = rock('basalt'); T(B['heap'][0], (28, 12), (6, 12)); T(B['heap'][1], (29, 13)); T('L_rubble0', (7, 17), (27, 15), (14, 19)); T('L_rubble1', (6, 10), (28, 16), (20, 20)); T('L_rock0', (24, 18))
L('MEOWTH_2', 13, 11, 'flies', [(13, 11)], face='right', turns=False, why="has the good chair.  Has his toes out"); L('GARBODOR', 21, 11, 'flies', [(21, 11)], face='left', turns=False, why="has the other one.  It's always free")
L('SANDACONDA', 16, 12, 'sleeps', face='right', why="all along the rug.  Thinks everybody's been very quiet about it, and they have been, they're behind her")
L('EXCADRILL', 19, 8, face='left', why="puts a log on, once an hour, at arm's length")
L('DURANT', 14, 9, face='right', why="has a crust on a stick"); L('DURANT', 15, 9, face='up', why="has a crust on a stick"); L('DURANT', 14, 13, face='up', why="has just got the stick")
L('COPPERAJAH', 18, 18, face='up', why="it's the way to her house.  Has only come to ask if he could move, and can't find the right moment")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
