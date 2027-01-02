"""Feeling Sleepy (827): the ladder by the way in, in the Reverse Depths.
What it is: it was a round room with a plain floor, and then the five best there are met in here to find out who was best.
What's happened since: they all started at once.  That was eighty years ago.  They all won.
The big thing: the floor.  It's what they were all looking at, and it's what happens to a floor.  It goes round, and it goes round, and you come in on the end of it, and if you keep to the white you'll get to the middle, and you will keep to the white.
Who's here: a Hypno, in the middle, with his watch on the ground.  A Gothitelle, a Malamar, a Beheeyem and a Reuniclus, one to a side.  They're waiting for somebody to click his fingers, and none of them can lift one.  A Sigilyph, who only
put his head round the door, going round.  A Houndstone who lay down.  And a Gengar who came in to laugh, and thinks he's a Torchic.
0 all of it.
Where things are: the candy's on the black, where you've got to step off to get it; the elixir's behind the Malamar; the seed's in the middle."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Feeling Sleepy"
W, H = 34, 26; P1 = K.P1
MOVED = {(25, 8): (20, 18), (14, 6): (3, 15), (8, 13): (20, 12)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 9), (5, 4), (10, 2), (26, 2), (30, 4), (32, 9), (32, 15), (30, 19), (26, 22), (20, 22), (20, 24), (15, 24), (15, 21), (10, 20), (5, 18), (2, 14))
d.g[room] = '.'; floor = d.g == '.'
# ---- in off the ladder, and round, and round
d.run('_', 2, (18, 24), (18, 20), (25, 20), (28, 18.5), (30, 15), (30, 9), (28, 5.5), (25, 4), (10, 4), (7, 5.5), (5, 9), (5, 12), (6.5, 14.5), (9, 16), (21, 16), (24, 14.5), (25, 12), (24, 9.5), (21, 8), (13, 8), (10.5, 9.5), (11, 12), (19, 12), on='.')
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('street', 'pale')], steps='slate', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
STARS = {(1, 1): 2, (3, 3): 1, (1, 6): 4, (31, 1): 5, (33, 4): 2, (29, 1): 1, (1, 16): 5, (2, 20): 2, (5, 22): 1, (8, 24): 4, (11, 23): 2, (27, 24): 5, (30, 21): 2, (32, 23): 4, (24, 25): 1, (33, 18): 1, (3, 24): 1, (12, 25): 5, (22, 25): 4, (6, 1): 4}
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 2)): L[0, y, x], L[1, y, x], L[2, y, x] = P1('lm_deep%d' % STARS.get((int(x), int(y)), 0)), 0, 505                          # past the rock there's only sky
    was(L)
h.late = late
h.raws += [(1, 17, 22, P1('cv_ladder_q')), (1, 17, 23, P1('cv_ladder_q'))] + [(2, x, 23, 505) for x in range(15, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- his watch, and what the rest of them have put down
h.raws += [(2, 17, 11, P1('wr_dial'))]; T('mn_trunk', (12, 18)); P(('cr_blue_t', 3, 7), ('cr_blue_e', 31, 7), ('cr_clear_e', 29, 18), ('cr_clear_t', 6, 16)); T('cr_blue_c', (4, 16), (30, 18), (22, 21)); T('cr_clear_c', (8, 2), (27, 3), (14, 20)); T('L_rubble0', (15, 6), (8, 18), (27, 14)); T('L_rubble1', (20, 10), (7, 9), (13, 14))
L('HYPNO', 18, 11, face='down', turns=False, why="says you're feeling sleepy.  Has been saying it since he was")
L('GOTHITELLE', 7, 11, face='right', turns=False, why="stars, hundreds of them"); L('MALAMAR', 17, 6, face='down', turns=False, why="lights, all down the front.  They've never gone out")
L('BEHEEYEM', 27, 12, face='left', turns=False, why="three colours, over and over"); L('REUNICLUS', 15, 18, face='up', turns=False, why="only meant to watch")
L('SIGILYPH', 12, 4, 'flies', [(25, 4), (29, 8), (30, 14), (25, 20), (18, 20), (25, 20), (30, 14), (29, 8), (25, 4)], face='right', turns=False, why="only put his head round the door")
L('HOUNDSTONE', 11, 14, 'sleeps', face='right', why="lay down"); L('GENGAR', 24, 18, face='down', turns=False, why="came in to laugh.  Thinks he's a Torchic")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
