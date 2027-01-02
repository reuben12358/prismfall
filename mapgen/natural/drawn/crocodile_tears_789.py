"""Crocodile Tears (789): the mouth in the back wall of the gallery, at the bottom of the Darkglass Mine.
What it is: it was a dry hole.  It's the hottest floor in the mine and there isn't a drop of water on it.
What's happened since: a Krookodile sat down in here one day and had a cry, and somebody passing gave him a bun.  So he had another.
The big thing: him, on a stage of rock with a lake of his own tears round it, with everything anybody's ever brought him stacked up behind him where he thinks you can't see.  He's fine.
Who's here: him.  Three Sandile, learning how it's done: the first's got a puddle, the second's got a smaller one, and the third's trying to think of something sad.  A Garganacl who really is upset.  A Rhydon with another present.
A Bisharp who's seen it before.  A Deino who's joined in because everybody else was.
0 all of it.  It's salt.  Look at the edges.
Where things are: two of them are presents; the mystic water isn't water, it's a tear, and it's the one he's proudest of."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Crocodile Tears"
W, H = 38, 30; P1 = K.P1
MOVED = {(5, 8): (16, 9), (8, 11): (22, 8), (11, 8): (19, 12)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 13), (5, 11), (5, 9), (9, 8), (11, 6), (13, 4), (22, 4), (24, 7), (27, 9), (34, 9), (36, 11), (36, 17), (33, 19), (28, 20), (25, 22), (21, 23), (21, 27), (18, 27), (18, 23), (12, 22), (9, 21), (5, 21), (2, 18))
d.g[room] = '.'; floor = d.g == '.'
d.area('~', (6, 11), (9, 8), (13, 8), (13, 13), (15, 15), (21, 15), (23, 13), (23, 8), (26, 10), (28, 14), (26, 18), (22, 20), (14, 20), (9, 19), (7, 17), (5, 14)); d.g[~floor] = '#'
d.g[12:14, 30:32] = '~'; d.g[16:18, 32:34] = '~'
h = Sketch(W, H, 57, rock('basalt'), "0-29| 0", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), steps='basalt', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 18 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the way over, which they put in themselves, to save wading
h.planks(17, 14, 18, 20, 'pier')
# ---- what he's been given, and where he thinks you can't see it
P(('hb_boxes', 14, 5), ('hb_boxes2', 16, 5), ('hb_crates4', 18, 5), ('hb_barrel2', 14, 7), ('hb_barrel', 21, 7)); T('mn_hatboxes', (16, 7), (17, 6), (21, 9)); T('mn_trunk', (19, 7), (18, 6)); T('mn_orchid', (14, 11), (21, 12)); T('mn_trunk_open', (15, 9)); T('mn_chairR_down', (18, 9)); T(5630, (14, 12), (20, 14)); T('wr_sacks', (20, 8)); T('hb_keg', (15, 8), (22, 10)); T('mn_dt_plate', (17, 9)); T('hb_buoy', (20, 10))
# ---- the shore
P(('L_stal', 6, 9), ('L_stal', 35, 12), ('L_stal', 3, 16), ('x_boulder_basalt', 3, 13), ('x_boulder_salt', 27, 18), ('x_boulder_salt', 7, 18), ('pf_logbench', 29, 19)); T('L_rubble0', (29, 10), (25, 21), (11, 21), (4, 18)); T('L_rubble1', (28, 11), (34, 14), (19, 24), (15, 21)); T('cv_xsalt', (5, 17), (28, 16)); cr('clear', ('c', 5, 19), ('e', 26, 20), ('c', 28, 12)); cr('grey', ('t', 32, 10), ('e', 10, 20), ('c', 31, 19))
L('KROOKODILE', 18, 12, face='down', turns=False, why="hasn't a care in the world")
L('SANDILE', 30, 14, face='left', why="top of the class.  Thinks about a dropped bun"); L('SANDILE', 31, 17, face='right', why="nearly has it.  Keeps laughing"); L('SANDILE', 33, 14, face='left', why="is trying to think of something sad")
L('GARGANACL', 13, 21, face='right', why="really is upset.  It's losing a bit of its foot over it"); L('RHYDON', 17, 21, face='up', why="has brought him another one.  It's a hat")
L('BISHARP', 23, 21, face='left', why="has seen it before, and has its arms folded"); L('DEINO', 21, 22, face='up', why="doesn't know what it's about.  Everybody else was doing it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
