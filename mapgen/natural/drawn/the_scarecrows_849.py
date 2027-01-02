"""The Scarecrows (849): the hole in the foot of the wall at the south-west corner of the black water, at the bottom of the Lightless Deep.
What it is: one pod came down the gutter from upstairs, and it took.  There's a whole bed of it now, and nobody planted it.
What made the hole: the gutter.  It comes in at the back and runs down into the bed, which is why the bed's there.
What's happened since: the Cacturne came.  A Cacturne can stand still longer than anybody, and it knows what its job is.  You'd think they were keeping the birds off the crop because of the crop.  It's because of the birds.
The big thing: a ring of scarecrows with their backs to it and their arms out, and every bird in the place sat round the edge waiting for one of them to blink.
Who's here: seven Cacturne and a Cacnea who's learning.  Honchkrow, Mandibuzz and Murkrow up on the ledges.  One's got as far as sitting on a hat.  And one got through, on Tuesday: it's in the middle, asleep, smiling, and it
won't wake up.  That's why.
0 the floor, 1 the two ledges.
Where things are: the candy's up in the Mandibuzz's nest; the revive's on the other ledge; the seed's in the gutter where the pod came down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Scarecrows"
W, H = 38, 26; P1 = K.P1
MOVED = {(8, 8): (6, 8), (30, 11): (32, 10), (6, 15): (20, 8)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
left = A((4, 7), (11, 7), (12, 9), (9, 12), (4, 12)); right = A((26, 6), (33, 7), (35, 9), (35, 13), (31, 13), (26, 9))
low = A((12, 9), (13, 7), (26, 7), (26, 9), (31, 13), (35, 13), (34, 17), (28, 20), (21, 20), (21, 23), (18, 23), (18, 20), (13, 19), (7, 19), (3, 16), (4, 12), (9, 12))
d.g[left | right | low] = '.'; floor = d.g == '.'
d.area('_', (13, 11), (17, 10), (23, 10), (26, 12), (25, 15), (22, 17), (16, 17), (12, 15), on='.')
d.g[0:11, 18:20] = '~'
h = Dyed(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='night', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
ledges = left | right; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; base = np.where(ledges, 1, 0)
n = np.full((H, W), 4); n[18:] = 2
h.ht = np.where(floor, base, np.minimum(base[iy, ix] + far, n)); h.ht[:7, 18:20] = np.array([4, 4, 4, 4, 3, 2, 1])[:, None]; h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(6, 11, 2, 1, 'night'); h.flight(32, 12, 2, 1, 'night')
h.raws += [(1, 18 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
pod = lambda *q: [h.put('cr_pink_e', x, y - 1) for x, y in q]
# ---- the crop, thick in the middle where the water comes, and thin at the edges
T('tg_pink', (16, 11), (17, 12), (18, 12), (20, 12), (21, 11), (22, 12), (15, 13), (16, 13), (21, 13), (23, 13), (24, 13), (14, 14), (16, 15), (17, 15), (19, 15), (21, 15), (22, 14), (23, 15), (18, 16), (20, 14)); pod((17, 11), (21, 12), (16, 12), (22, 13), (23, 12), (17, 14), (15, 14), (20, 15), (18, 15), (22, 15), (24, 14), (19, 11), (14, 13))
# ---- posts, for somebody to have been sat on
for x, y in ((8, 15), (30, 15), (28, 10), (14, 7)): h.put('cv_post', x, y)
# ---- the nest, and the rest of it
P(('nt_log', 4, 9), ('cr_pink_t', 11, 7), ('cr_purple_e', 34, 8), ('L_stal', 4, 15), ('L_stal', 29, 17), ('cr_pink_e', 22, 7)); T('wr_bones0', (7, 9), (5, 7)); T('wr_bones1', (8, 8)); T('cv_nest', (5, 8)); T('cr_pink_c', (33, 16), (9, 17), (16, 8)); T('cr_purple_c', (28, 7), (5, 14)); T('L_rock0', (27, 18), (12, 11)); T('L_rock1', (11, 18), (34, 11)); T('L_rubble0', (22, 19), (33, 9), (8, 13)); T('L_rubble1', (15, 18), (25, 9), (31, 16))
L('CACTURNE', 19, 18, face='down', turns=False, why="this one's yours.  It won't move, it won't look round, and it'd rather you went round the side")
L('CACTURNE', 14, 17, face='down', turns=False, why="hasn't blinked since October"); L('CACTURNE', 25, 17, face='down', turns=False, why="the one the birds have got their money on")
L('CACTURNE', 11, 14, face='left', turns=False, why="faces the nest.  Hates it"); L('CACTURNE', 27, 13, face='right', turns=False, why="faces the other ledge")
L('CACTURNE', 14, 10, face='up', turns=False, why="does the back, left of the water"); L('CACTURNE', 24, 10, face='up', turns=False, why="does the back, right of the water, and has got a bird on its hat")
L('CACNEA', 21, 18, face='down', turns=False, why="learning.  It's got the arms right.  It did blink, but nobody saw")
L('MURKROW', 24, 9, 'flies', [(24, 9)], face='down', why="has got as far as the hat.  It isn't sure what happens now")
L('MURKROW', 19, 13, 'sleeps', face='down', why="got through, on Tuesday.  It had one bite.  It's asleep, and it's smiling, and it won't wake up")
L('HONCHKROW', 30, 9, face='left', why="in charge of the birds.  Isn't worried.  Everybody blinks"); L('MURKROW', 30, 15, 'flies', [(30, 15)], face='left', why="is staring at the one in front of it.  Its eyes are watering")
L('MANDIBUZZ', 7, 8, face='right', why="on the nest, with her dinner in mind"); L('MURKROW', 8, 15, 'flies', [(8, 15)], face='right', why="keeps saying it saw one move")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
