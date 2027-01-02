"""The Back Door (676): the hole by the black stump on the second floor of the Cinderhorn.
What it is: a Durant nest.  They dug it with their mouths: a room for the eggs, a room for the iron, a room for her, and a run from each to the hall.
What's happened since: a Heatmor found the front door.  It widened it, as far as its shoulders, and it's had its tongue down the front run since this morning.
The big thing: both ends at once.  At the bottom there's a Heatmor who thinks it's only a matter of time.  At the top there's the back door, and all of them going out of it, in order, with everything they own.
Who's here: the Heatmor.  One Durant who's stayed where the tongue stops, and is letting it nearly reach.  Three on the run with the last of it, and the one at the door, counting.
0 all of it.
Where things are: one in each room, where somebody put it down to carry something that mattered more."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Back Door"
W, H = 30, 34; P1 = K.P1
MOVED = {(5, 11): (5, 16), (10, 10): (7, 6), (15, 11): (24, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
front = A((9, 21), (18, 21), (18, 22), (23, 23), (23, 26), (20, 28), (17, 28), (17, 31), (14, 31), (14, 28), (10, 27), (7, 25), (7, 23))
hall = A((12, 10), (17, 10), (18, 12), (17, 14), (13, 14), (11, 12))
iron = A((2, 15), (6, 14), (7, 16), (7, 19), (4, 20), (2, 18)); eggs = A((3, 5), (7, 4), (10, 6), (9, 9), (5, 10), (3, 8)); hers = A((22, 5), (25, 4), (28, 6), (27, 9), (23, 9), (22, 8))
runs = S(2, (13, 22), (13, 19), (13, 16), (14, 13)) | S(3, (20, 23), (22.6, 20)) | S(2, (23, 20), (23, 17), (20, 15), (20, 13), (17, 12)) | S(2, (12, 12), (9, 14), (9, 16), (7, 17)) | S(2, (12, 11), (11, 9), (9, 8)) | S(2, (17, 11), (20, 10), (20, 8), (22, 7)) | S(2, (15, 11), (16, 8), (14, 6), (14, 4)) | A((13, 3), (17, 3), (17, 5), (13, 6))
d.g[front | hall | iron | eggs | hers | runs] = '.'; floor = d.g == '.'
h = Dyed(W, H, 61, rock('brown'), "0-33| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.mouth(15, 2); h.knock = [(15, 2)]                                             # the back door.  You wouldn't fit
G = rock('brown')
# ---- what came out when it widened the front
for a, b in ((9, 24), (20, 25)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (11, 26), (8, 23), (19, 27)); T(G['heap'][1], (11, 24), (21, 24), (18, 22)); T('E_rubble0', (14, 22), (10, 23), (16, 26)); T('E_rubble1', (12, 22), (18, 25), (15, 28)); T('E_rock1', (15, 21), (22, 23))
# ---- the iron room, nearly empty
T('cr_grey_c', (3, 15), (3, 18)); T('lm_junk2', (4, 18), (6, 17)); P(('cr_grey_e', 2, 15), ('cr_grey_t', 5, 13)); T('cv_cart', (4, 15))
# ---- the eggs' room: the beds, and nobody in them
T('cv_nest', (4, 6), (6, 5), (4, 8), (8, 5), (5, 9)); T('cr_orange_c', (3, 7), (8, 8))
# ---- hers
P(('cr_orange_t', 22, 4), ('cr_orange_t', 26, 4), ('cr_orange_e', 27, 6)); T('cr_orange_c', (23, 5), (26, 8))
# ---- dropped on the way
T('cr_grey_c', (17, 8)); T('lm_junk2', (14, 9), (18, 12)); T('E_rubble1', (16, 5), (13, 10), (21, 16)); T('E_rubble0', (22, 19), (19, 11)); T('E_rock0', (24, 18))
L('HEATMOR', 13, 20, face='up', turns=False, why="in as far as its shoulders, with its tongue down the run.  Reckons it's only a matter of time")
L('HEATMOR', 13, 25, 'sleeps', face='right', why="came along with it for the dinner.  Said wake me up")
L('DURANT', 13, 13, face='down', turns=False, why="stands one step further back than the tongue goes, and every so often lets it touch")
L('DURANT', 22, 7, 'walks', path=[(18, 11), (15, 9), (14, 5)], face='left', why="has the last of her things"); L('DURANT', 16, 11, 'walks', path=[(14, 5)], face='up', why="has somebody's egg, held very high")
L('DURANT', 6, 16, 'walks', path=[(9, 15), (12, 12), (15, 9), (14, 5)], face='right', why="is going back for the iron.  Was told to leave it")
L('DURANT', 13, 4, face='right', turns=False, why="at the back door, counting them out.  It's one short, and it knows which one")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
