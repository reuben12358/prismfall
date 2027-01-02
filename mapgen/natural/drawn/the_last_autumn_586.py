"""The Last Autumn (586): the hole in the white wood on Rimewood Path, where the two Buneary stand and look down it.
What it is: the year the Rimewood went white, every leaf that came down that autumn blew in here.  It's been too cold ever since for them to rot.
What made it: the wind.  It comes in at the top left, over the ledge, and drops whatever it's carrying at the far end, and it scooped the place out round like that doing it.
The big thing: the leaves.  Gold at the edge, red further in, up the back wall higher than your head.  There isn't another red thing between here and Ebbmouth.
Who's here: Buneary, who've found out about the ledge.  Two Deerling who came down here in their brown winter coats, lay down in it, and have gone back to being orange.  A Sewaddle, who hasn't seen a leaf since October and is sewing as
fast as it can.  And a pair of antlers, a long way in.
0 the hollow, 2 the ledge.
Where things are: the candy's up on the ledge; the ether's in the leaves, so you have to wade about; the seed's right at the back against the wall, with everything else that was going to be a tree."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Last Autumn"
W, H = 34, 30; P1 = K.P1
MOVED = {(7, 13): (7, 8), (10, 10): (18, 16), (22, 9): (28, 10)}
d = Canvas(W, H, '#'); R = lambda ch, *p, **k: d.area(ch, *p, **k); A = lambda *p: Canvas(W, H, '.').area('#', *p)
ledge = A((4, 5), (10, 5), (10, 6), (13, 6), (14, 8), (14, 10), (12, 13), (3, 13), (3, 9), (2, 9), (2, 7), (4, 7))
low = A((3, 13), (12, 13), (14, 11), (14, 9), (18, 9), (18, 8), (28, 8), (31, 11), (31, 17), (28, 20), (20, 21), (19, 23), (19, 27), (16, 27), (16, 22), (7, 21), (3, 18))
d.g[ledge | low] = '.'; floor = d.g == '.'
h = Dyed(W, H, 57, rock('chalk'), "0-29| 0", d.text(), {}, steps='chalk', shade='e', hedge='snow', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; base = np.where(ledge, 2, 0)
h.ht = np.where(floor, base, np.minimum(base[iy, ix] + far, 4)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(5, 11, 2, 2, 'chalk')
h.raws += [(1, 16 + i, 26, P1('st_chalk%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
h.raws += [(0, int(x), int(y), 10395) for y, x in np.argwhere(ledge | ~floor & (base[iy, ix] == 2) & (far < 2))]
h.mouth(6, 4); h.mouth(7, 4)                                                                          # where the wind comes in, and the leaves did
# ---- the leaves: where the wind drops them, deepest against the far wall and up it
gold = A((12, 16), (15, 12), (18, 9), (18, 8), (31, 8), (31, 17), (28, 20), (21, 20), (17, 19)); rust = A((17, 15), (19, 12), (22, 8), (31, 8), (31, 17), (28, 19), (22, 18.4)); red = A((21, 14.6), (22, 11), (25, 8), (31, 8), (31, 16), (27, 17.4))
for y, x in np.argwhere(gold & low): T_ = 'tg_red' if red[y, x] else 'tg_rust' if rust[y, x] else 'tg_gold'; h.tile(T_, (int(x), int(y)))
up = [(x, 7, 'tg_red') for x in range(23, 29)] + [(22, 7, 'tg_rust'), (21, 7, 'tg_gold')] + [(x, 6, 'tg_red') for x in (25, 26, 27, 28)] + [(24, 6, 'tg_rust'), (31, 11, 'tg_red'), (31, 12, 'tg_red'), (31, 13, 'tg_rust'), (31, 14, 'tg_rust')]
h.raws += [q for x, y, t in up for q in ((1, x, y, P1(t)), (2, x, y, 505))]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
T('tg_gold', (9, 17), (10, 18), (7, 15), (14, 21), (8, 12 + 2), (17, 23), (5, 18)); T('tg_rust', (11, 15), (20, 20))          # the ones that didn't make it to the far end
P(('hb_salt0', 6, 5), ('nt_log', 24, 18), ('x_boulder_grey', 4, 15)); T('fw_drift0', (8, 7), (4, 9)); T('fw_drift1', (5, 7), (11, 7)); T('fw_drift2', (9, 9), (3, 11))
T('fw_tracks1', (9, 10), (6, 10), (10, 8)); T('E_rock1', (8, 20), (15, 10)); T('E_rubble0', (12, 20), (6, 17)); T('E_rubble1', (16, 24), (10, 14))
L('BUNEARY', 12, 8, 'flies', [(16, 12), (17, 15), (13, 18), (7, 16), (6, 12), (6, 9), (10, 8)], face='right', why="off the ledge, into the gold, round by the steps and off the ledge again.  It's been at it since breakfast")
L('BUNEARY', 11, 9, face='right', why="next.  Is thinking about it")
L('BUNEARY', 20, 13, 'bolts', face='up', shy=2, why="in up to the ears, and thinks that nobody can see it")
L('SAWSBUCK_2', 26, 13, 'sleeps', face='left', why="all you can see from the door is the antlers.  It came down here to shed them and didn't get round to it")
L('DEERLING_2', 18, 17, 'sleeps', face='left', why="came down brown, like every Deerling on the Path, lay down in it, and went orange"); L('DEERLING_2', 20, 18, 'grazes', face='left', why="the same.  It keeps turning round to look at itself")
L('DEERLING_3', 12, 20, face='right', why="still brown.  It's only just got here, and it's wondering what they did")
L('SEWADDLE', 23, 16, face='up', why="hasn't seen a leaf since October, and is sewing as fast as it can go")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
