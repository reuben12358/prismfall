"""Stand Well Back (642): the ladder by the north road, at Lake Sallow.
What it is: the big one.  Before the lake was a lake it came up through here, every hour, as high as the roof, and it built itself a hill out of what it left behind.
What's happened since: it stopped.  It's due.  It's been due for forty years, and it's never been as due as this.
The big thing: the hill, in steps, with a pool on every step and a black hole in the top as big as a cart.  And a rope, and everybody the other side of the rope with their umbrellas up.
Who's here: a Golett who sees to the rope.  A Buneary with her ears down.  A Flaaffy, who's had it explained to him about water and is stood nearest the ladder.  A Numel who came for the day, and brought lunch, and that was the spring before last.
A Salandit who thinks it's lovely here.  A Drifloon, who's found a spot with a wonderful view, straight over the hole.  And a Sandshrew, who's gone up to have a look down it.
0 the floor, 1 to 3 the hill.
Where things are: the candy's on the Numel's rug; the scale's on the first step, where it put it; the beak's in the net.  That's what the net's for."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Stand Well Back"
W, H = 38, 30; P1 = K.P1
MOVED = {(24, 7): (9, 19), (18, 7): (24, 15), (21, 10): (32, 19)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (5, 8), (8, 7), (10, 4), (28, 4), (30, 6), (33, 7), (35, 10), (35, 18), (33, 22), (28, 25), (22, 25), (22, 28), (17, 28), (17, 25), (11, 25), (5, 23), (3, 19))
one = A((11, 7), (13, 6), (26, 6), (28, 8), (29, 11), (28, 16), (25, 19), (13, 19), (10, 16), (10, 10)); two = A((13, 8), (14, 7), (26, 7), (27, 10), (26, 14), (23, 15), (15, 15), (12, 13), (12, 10)); three = A((16, 8), (24, 8), (25, 10), (24, 12), (17, 12), (15, 10))
d.g[room] = '.'; hill = (one | two | three) & room
pools = A((16, 12), (20, 12), (20, 14), (16, 14)) | A((14, 15), (20, 15), (20, 17), (19, 18), (14, 18)) | A((13, 10), (15, 10), (15, 12), (13, 12)); lip = A((17, 14), (19, 14), (19, 15), (17, 15)); d.g[pools | lip] = '~'
d.area('_', (17, 22), (22, 22), (22, 28), (17, 28), on='.')
h = Dyed(W, H, 57, rock('sand'), "0-29| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'cs_wet_')], steps='sand', shade='e', hedge='dry', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~room, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(room, one * 1 + two * 1 + three * 1, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~room | hill; h.dyed = [(hill, 'bone')]
h.flight(22, 18, 2, 1, 'bone'); h.flight(21, 14, 2, 1, 'bone'); h.flight(21, 11, 2, 1, 'bone')
h.dyes = {'y': pools, 'r': A((13, 14), (21, 14), (21, 19), (13, 19))}
h.raws += [(1, 19, 26, P1('cv_ladder_q')), (1, 19, 27, P1('cv_ladder_q'))] + [(2, x, 27, 505) for x in range(17, 22)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the hole in the top of it
RK = K.STAMPS['rk_bone']['layers']
for j in range(3):
    for i in range(3):
        t = max(int(RK[z][3 + j][i]) for z in range(3)); h.raws += [(0, 17 + i, 8 + j, P1('L_m3a') if (i, j) == (1, 1) else rock('bone')['rock']['c']), (1, 17 + i, 8 + j, t), (2, 17 + i, 8 + j, 505)]
# ---- the rope, and the far side of the rope
T('lm_bars_l', (9, 21), (22, 21)); T('lm_bars_m', *[(x, 21) for x in range(10, 16)], *[(x, 21) for x in range(23, 29)]); T('lm_bars_r', (16, 21), (29, 21))
P(('umbrella', 4, 12), ('umbrella2', 31, 11), ('pf_logbench', 11, 23), ('pf_logbench', 26, 23), ('lm_news', 23, 23), ('pf_p_net', 32, 17), ('hb_barrel2', 6, 9), ('S_stal', 8, 7), ('S_stal', 33, 8), ('wr_tripod', 9, 23)); T('mn_hatboxes', (8, 18)); T('hb_rope', (30, 20)); T('S_rubble0', (7, 11), (30, 9), (11, 20)); T('S_rubble1', (29, 18), (5, 19), (24, 20))
L('NUMEL', 6, 16, 'flies', [(6, 16)], face='right', turns=False, why="came for the day.  Brought lunch.  That was the spring before last")
L('SALANDIT', 32, 15, 'flies', [(32, 15)], face='left', turns=False, why="thinks it's lovely here, and would like to know who to write to")
L('BUNEARY', 14, 23, face='up', why="has got her ears down, for when it goes"); L('FLAAFFY', 18, 23, face='up', why="has had it explained to him about water.  Is stood by the ladder")
L('GOLETT', 20, 20, face='down', why="sees to the rope.  Hasn't looked behind him")
L('DRIFLOON', 18, 8, 'flies', [(18, 7), (18, 8)], face='down', turns=False, why="has found a spot with a wonderful view")
L('SANDSHREW', 20, 9, face='left', turns=False, why="has gone up to have a look down it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
