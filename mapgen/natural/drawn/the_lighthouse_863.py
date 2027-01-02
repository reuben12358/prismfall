"""The Lighthouse (863): the hole in the slate over the lime grass, at the south-west end of the Blindwater.
What it is: the boat people asked for a lighthouse.  It was voted for, it was paid for, and it was built, in the one dry place anybody could find big enough to stand it up in.  That's in here.  It's round the back of a wall from the lake.
What made the hole: the lake, when it was higher.  It's left a pool behind.
What's happened since: it gets lit every night.  Nobody's ever liked to be the one to stop.
The big thing: a lighthouse.  All of it, orange and white, four storeys and a balcony, in a cave.
Who's here: a Lanturn, in the pool, who's been talking to it for years and hasn't had an answer.  Golbat and Zubat going round and round the lamp.  A Thievul who has the oil, a bit at a time.  A Morelull by the door, which
somebody's taught to say good evening.  And a Deino, who can't see it, and is the only one who's ever found it useful: it's warm.
0 all of it.
Where things are: the candy's on the step, where the keeper's dinner used to be left; the revive's by the boat's mooring, where he'd have put his bag down; the belt's by the oil."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Lighthouse"
W, H = 38, 26; P1 = K.P1
MOVED = {(18, 7): (23, 19), (10, 7): (12, 17), (14, 9): (30, 14)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((4, 11), (8, 9), (13, 9), (15, 6), (19, 5), (19, 3), (26, 3), (26, 5), (31, 7), (34, 11), (34, 16), (30, 19), (26, 21), (21, 21), (21, 24), (18, 24), (18, 20), (13, 20), (8, 19), (4, 17))
d.g[room] = '.'
d.area('~', (5, 12), (9, 11), (15, 11), (17, 13), (16, 16), (11, 16.6), (6, 16)); floor = room
d.area('_', (20, 17), (26, 17), (28, 19), (25, 21), (21, 21), (20, 22), (18, 22), (18, 19), on='.')
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='slate', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
P(('ap_light', 20, 2),); h.doorways = [(22, 17)]
# ---- the keeper's: a boat he'd have needed, the oil, a bench to watch the sea from
P(('hb_boat3', 10, 14), ('hb_cask', 27, 15), ('hb_barrel', 29, 12), ('hb_barrel2', 30, 11), ('hb_boxes', 31, 12), ('pf_logbench', 14, 18)); T('hb_bollard1', (13, 17)); T('hb_rope', (14, 17), (28, 17))
# ---- what the lake left
T('nt_fern1', (8, 18), (18, 8), (33, 12), (25, 20)); T('tg_lime', (4, 11), (5, 11), (6, 10), (7, 10), (8, 10), (8, 9), (9, 9), (9, 10), (10, 9), (31, 16), (32, 16), (30, 17), (31, 17), (32, 15), (33, 15)); T('cv_shelf', (11, 10), (28, 6), (33, 10)); T('cv_fung0', (16, 9), (29, 18), (7, 17)); T('cv_fung1', (27, 9), (18, 19), (12, 9)); T('L_rubble0', (17, 17), (28, 8), (22, 21)); T('L_rubble1', (18, 11), (31, 9)); P(('nt_reed1', 16, 14), ('nt_reed1', 4, 15), ('L_stal', 17, 6), ('L_stal', 29, 7)); T('cs_wrock0', (7, 14)); T('L_rock0', (19, 18), (10, 18))
L('LANTURN', 9, 13, 'swims', [(13, 13), (14, 12), (8, 12)], why="has been talking to it for years.  It hasn't had an answer, but it's very good company")
L('GOLBAT', 18, 5, 'flies', [(22, 2), (27, 5), (22, 8)], why="round and round the lamp"); L('ZUBAT', 26, 3, 'flies', [(22, 7), (18, 4), (22, 1)], why="round and round the lamp, the other way"); L('ZUBAT', 19, 7, 'flies', [(25, 7), (26, 2), (20, 1)], why="just round")
L('THIEVUL', 30, 15, face='up', why="has the oil.  Not all of it.  It isn't greedy")
L('MORELULL', 24, 19, face='down', why="at the door.  Somebody taught it to say good evening")
L('DEINO', 19, 15, 'sleeps', face='right', why="can't see it, and is the only one it's ever been any use to.  It's warm")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
