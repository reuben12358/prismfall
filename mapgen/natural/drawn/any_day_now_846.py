"""Any Day Now (846): the other ladder by the way in, at the bottom of the Reverse Depths.
What it is: a chimney.  It goes straight up, and if you went up it for long enough you'd come out in the floor of the swimming bath.
What's happened since: a Bronzong jumped in, up there, on Tuesday.
The big thing: the blanket.  It's the best they could do, it's off the good bed, and there's one of them on each corner, holding it tight, and looking up.  And a long, long way over them, among the stars, and not getting any smaller: him.
Who's here: a Gothitelle, a Dusknoir, a Hypno and a Reuniclus, on the corners.  A Claydol, who worked out where he'd come down, and then worked it out again.  A Banette who's brought a flask.  A Houndstone, asleep, just where the last sum comes
out, and nobody's liked to tell him.  A Gengar, who's just thought what a Bronzong weighs, and is stood over by the wall.
0 all of it.
Where things are: the candy's on the table, for when he's down; the elixir's where the Claydol thought it would be the first time; the charcoal's what he drew it with."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Any Day Now"
W, H = 34, 26; P1 = K.P1
MOVED = {(27, 9): (27, 15), (22, 10): (6, 14), (15, 11): (25, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 12), (6, 10), (28, 10), (31, 12), (31, 17), (28, 20), (20, 21), (20, 24), (15, 24), (15, 21), (6, 20), (3, 17))
shaft = A((12, -1), (23, -1), (24, 3), (23, 7), (24, 10), (10, 10), (11, 6), (10, 3)); d.g[room | shaft] = '.'
h = Hung(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, steps='slate', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
open_ = room | shaft; far = ND.distance_transform_cdt(np.pad(~open_, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
beyond = ~open_ & (far > 2); h.sky = shaft & ~room; h.ht = np.where(open_, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~open_
STARS = {(13, 1): 2, (20, 0): 1, (15, 3): 4, (21, 4): 5, (12, 5): 2, (18, 6): 1, (22, 8): 4, (14, 8): 5, (17, 0): 2, (11, 8): 1, (19, 8): 2, (2, 2): 4, (5, 5): 2, (7, 1): 5, (1, 8): 1, (27, 2): 2, (30, 5): 4, (32, 1): 5, (28, 6): 1, (33, 9): 2, (1, 21): 2, (4, 24): 5, (10, 24): 1, (24, 24): 4, (29, 23): 2, (32, 21): 5, (0, 14): 4, (33, 15): 1}
def late(L, was=h.late):
    was(L); D = lambda x, y: P1('lm_deep%d' % STARS.get((int(x), int(y)), 0))
    for y, x in np.argwhere(h.sky): L[0, y, x], L[1, y, x], L[2, y, x] = D(x, y), 0, 505
    for y, x in np.argwhere(beyond): L[0, y, x], L[1, y, x], L[2, y, x] = D(x, y), 0, 505
    for y, x in np.argwhere(~h.sky & ND.binary_dilation(h.sky, np.ones((3, 3))) & (L[0] == 0)): L[0, y, x] = P1('lm_deep0')
h.late = late
h.raws += [(1, 17, 22, P1('cv_ladder_q')), (1, 17, 23, P1('cv_ladder_q'))] + [(2, x, 23, 505) for x in range(15, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the good blanket
h.raws += [(1, x, y, P1('mn_rugR_' + (('n' if y == 13 else 's' if y == 17 else '') + ('w' if x == 13 else 'e' if x == 20 else '') or 'c'))) for y in range(13, 18) for x in range(13, 21)]
# ---- where he might come down: a mark for each time it's been worked out
T('lm_junk2', (7, 14), (10, 18), (24, 16)); P(('wr_tally', 26, 11), ('lm_viewer', 22, 11)); T('cv_tools', (25, 13))
# ---- and what you need for a wait
P(('wr_tent_b', 4, 11), ('hb_boxes', 8, 11), ('mn_console', 27, 16), ('pf_stonebench', 13, 19), ('pf_stonebench', 19, 19), ('cr_blue_t', 3, 13), ('cr_clear_e', 4, 15), ('hb_barrel2', 29, 11)); T('hb_keg', (26, 17)); T('mn_orchid', (29, 17)); T('mn_trunk', (5, 17)); T('cr_blue_c', (30, 18), (12, 11)); T('cr_clear_c', (24, 19), (21, 21)); T('L_rubble0', (11, 15), (22, 18), (16, 11)); T('L_rubble1', (8, 19), (28, 18), (19, 11))
L('BRONZONG', 17, 2, 'flies', [(17, 2)], face='down', turns=False, why="it was quite a big splash.  He's starting to think it's a long way")
L('GOTHITELLE', 12, 13, face='right', turns=False, why="north west corner.  Knew he'd jump.  Did say"); L('DUSKNOIR', 21, 13, face='left', turns=False, why="north east corner.  Has caught people before, but not like this")
L('HYPNO', 12, 17, face='right', turns=False, why="south west corner.  Mustn't swing anything"); L('REUNICLUS', 21, 17, face='left', turns=False, why="south east corner.  Stronger than he looks")
L('CLAYDOL', 25, 15, 'flies', [(25, 15)], face='up', turns=False, why="has worked out where he'll come down.  Has worked it out again")
L('BANETTE', 15, 19 - 1, face='up', turns=False, why="has brought a flask"); L('HOUNDSTONE', 9, 16, 'sleeps', face='right', why="asleep.  It's where the last sum says")
L('GENGAR', 30, 14, face='left', turns=False, why="has just thought what a Bronzong weighs")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
