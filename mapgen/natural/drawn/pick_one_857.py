"""Pick One (857): the hole in the slate by the net mender's, at the north end of the Blindwater.
What it is: a ring of Poke Balls, a dozen of them, lying on the floor of a cave as if somebody'd set them out.  Three of them are Poke Balls.
What made the hole: damp.  It gets in off the lake and the rock goes soft, and things grow.
What's happened since: an Amoonguss rolled in, and sat down in the middle, and the rest came up round it in a ring, the way they do.  It turns out that if you look like something people want, they come and pick you up, and carry you
about, and put you down in a lot of interesting places.
The big thing: the ring.  You know perfectly well.  You're going to try one anyway.
Who's here: the Amoonguss, and nine Foongus, keeping very still and trying not to laugh.  A Sableye who's tried eight of them.  A Breloom who's the same sort of thing itself and thinks it's gone far enough.  And by the door, what
other people were carrying when they got to it: a net, a rope, somebody's luggage.
0 all of it.
Where things are: they're in the ring.  All three."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Pick One"
W, H = 30, 34; P1 = K.P1
MOVED = {(20, 6): (16, 9), (8, 7): (7, 17), (11, 10): (5, 12)}
A = lambda *p: Canvas(W, H, '.').area('', *p); d = Canvas(W, H, '')
room = A((3, 7), (7, 5), (9, 3), (16, 3), (19, 5), (21, 8), (21, 13), (25, 14), (28, 16), (28, 23), (25, 25), (19, 26), (17, 27), (17, 31), (14, 31), (14, 25), (11, 22), (6, 21), (3, 18), (2, 13))
d.g[room] = '.'; floor = room; d.area('_', (9, 10), (14, 10), (15, 12), (14, 15), (9, 15), (7, 13), on='.')
d.area('~', (22, 17), (30, 17), (30, 22), (27, 23), (22, 22), (20.6, 20)); floor = floor | (d.g == '~') & (np.arange(W) < 28)
h = Sketch(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='slate', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
dry = d.g == ''; far = ND.distance_transform_cdt(np.pad(dry, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[22:] = 2
h.ht = np.where(dry, np.minimum(far, n), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = dry
h.raws += [(1, 14 + i, 30, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- what's grown: thick in the corners, where it's wettest
T('tg_lime', (3, 7), (4, 7), (5, 7), (3, 8), (4, 8), (2, 10), (3, 9), (3, 10), (2, 11), (9, 3), (10, 3), (11, 3), (9, 4), (8, 4), (26, 16), (27, 16), (25, 15), (26, 15), (24, 24), (25, 24), (26, 24), (26, 23), (23, 24)); T('tg_pink', (3, 16), (4, 17), (3, 17), (4, 18), (4, 19), (5, 19), (5, 20), (6, 20), (7, 20), (17, 4), (18, 5), (18, 4), (19, 6), (19, 7), (20, 8), (18, 6))
T('cv_shelf', (12, 4), (20, 12), (22, 15), (9, 20), (5, 8)); T('cv_fung0', (6, 6), (19, 10), (23, 15), (13, 23), (18, 25)); T('cv_fung1', (14, 4), (3, 14), (20, 15), (18, 19), (11, 21)); T('nt_fern1', (7, 6), (16, 5), (19, 23), (16, 28), (21, 24)); T('L_rubble0', (8, 11), (18, 14), (15, 22)); T('L_rubble1', (13, 9), (9, 16), (16, 25)); P(('L_stal', 15, 3), ('L_stal', 20, 9), ('nt_reed1', 21, 17), ('nt_lily', 23, 22), ('nt_reed1', 27, 21)); T('cs_wrock0', (25, 19))
# ---- what people were carrying
P(('pf_p_net', 17, 22),); T('mn_trunk', (14, 26)); T('wr_sacks', (20, 25)); T('hb_rope', (16, 21)); T('fw_peg', (14, 27))
# ---- the ring.  (16,9), (7,17) and (5,12) are the real ones
L('AMOONGUSS', 11, 12, face='down', turns=False, why="in the middle, with its hands over its mouth")
for x, y, f, w in ((11, 7, 'left', "the one at the top.  Has practised the button"), (8, 8, 'right', "is a very good one"), (6, 10, 'left', "got its hat on a bit crooked, and knows it"), (5, 15, 'right', "was carried as far as Underveil once"),
                   (10, 18, 'right', "right in front of you, which is the last place you'd think"), (13, 18, 'left', "is holding its breath"), (16, 16, 'right', "is the one everybody tries first"), (17, 12, 'left', "has been told off for giggling"), (14, 7, 'right', "fell asleep like that")):
    L('FOONGUS', x, y, 'sleeps' if (x, y) == (14, 7) else 'stands', face=f, turns=False, why=w)
L('SABLEYE', 4, 11, face='right', why="has tried eight.  Is keeping a list"); L('BRELOOM', 17, 19, face='left', why="is the same sort of thing itself, and thinks it's gone far enough")
L('MORELULL', 19, 20, 'grazes', why="isn't pretending to be anything")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
