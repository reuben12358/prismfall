"""Made Up (683): the hole on the ledge over the water, in Grudgestone Quarry.
What it is: when two people fall out in Ironreach each of them cuts a stone with the other one's name on it and leaves it up there, and everybody'll tell you that nobody's ever been back for one.  They have.  They'd rather it wasn't known.
They come at night, and carry the two of them down here, round the corner where you can't see a light from the door, and stand them together.
The big thing: the pairs.  Two and two and two.
What's happened since: nobody's ever seen anybody else here.  They've all noticed how many there are.
Who's here: two Granbull, who hate everybody, asleep back to back.  A Liepard who knows who they all are, and could make a fortune.  And by the one that's standing by itself a Hariyama, who's brought his, and lit the candle, and is waiting.
0 all of it.
(They were going to be Mabosstiff, who are wild up there: there's no walking picture of one.)
Where things are: left by the stones, by people who didn't know how to put it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Made Up"
W, H = 30, 26; P1 = K.P1
MOVED = {(7, 9): (13, 8), (19, 15): (21, 6), (19, 7): (23, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
d.g[A((14, 16), (17, 16), (17, 23), (14, 23)) | A((3, 15), (25, 15), (25, 19), (17, 19), (9, 19), (9, 18), (3, 18)) | A((3, 8), (7, 8), (7, 18), (3, 18)) | A((3, 6), (8, 6), (8, 4), (23, 4), (26, 6), (26, 11), (22, 12), (8, 12), (3, 12))] = '.'; floor = d.g == '.'
d.area('_', (9, 6), (22, 6), (24, 7), (24, 10), (21, 11), (9, 11), on='.')
h = Dyed(W, H, 57, rock('grey'), "0-25| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='grey', shade='n', hedge='ash', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 22, P1('st_grey%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def two(x, y, n='pf_roadstone'):
    """his and hers, or his and his, or the two brothers'"""
    h.put(n, x, y - 1); h.put(n, x + 1, y - 1)
# ---- the pairs, where there was room.  The old ones are at the back
two(10, 5); two(14, 5); two(18, 5); two(22, 6); two(11, 8); two(19, 8); two(23, 9); two(16, 11); two(8, 11)
# ---- the oldest: theirs are bigger, because they were angrier
two(15, 8, 'fw_stone')
T('mn_dt_cand', (14, 9), (17, 9), (20, 9), (10, 6), (19, 6)); T(4941, (15, 9), (16, 9), (11, 9)); T(5658, (18, 6), (23, 7)); T(5639, (23, 10), (14, 6)); T('mn_orchid', (24, 10))
# ---- and one by itself
P(('pf_roadstone', 5, 7),); T('mn_dt_cand', (4, 9))
# ---- how you get two stones round a corner on your own in the dark
P(('fw_sled', 11, 16), ('pf_logbench', 20, 16), ('cv_lamp_off', 8, 15)); T('hb_rope', (13, 16), (7, 17)); T('cv_tools', (23, 16))
T('S_rubble0', (4, 16), (18, 18), (21, 12), (6, 14)); T('S_rubble1', (21, 18), (15, 19), (20, 11), (4, 11)); T('S_rock1', (3, 17), (24, 18), (25, 11)); T('S_rock0', (12, 17)); P(('S_stal', 3, 10), ('S_stal', 25, 6), ('S_stal', 9, 17))
L('GRANBULL', 13, 10, 'sleeps', face='left', turns=False, why="hates everybody.  Sleeps here because of the other one"); L('GRANBULL', 14, 10, 'sleeps', face='right', turns=False, why="hates everybody.  The same")
L('LIEPARD', 21, 10, face='left', turns=False, why="knows who all of them are.  Hasn't said a word, which is the nicest thing it's ever done")
L('HARIYAMA', 5, 11, face='down', turns=False, why="has brought his down, and lit the candle, and is listening for somebody on the step")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
