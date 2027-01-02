"""Company (856): the hole at the top of the east shore, at the bottom of the Lightless Deep.
What it is: whatever's on the rock out there only ever wanted company.  It's got ten of them standing round the water now.  This is what it did before it had people.
What made it: the water, a long time ago, going round and round.  It left a passage and a room, and no way on.
What's happened since: ten chairs, in a ring.  There's a stone sitting on every one of them.  They've all got a plate.  Somebody's chosen the stones: there's a fat one, and a tall one, and two that go together.
The big thing: the ring, and then that there's an eleventh chair, just inside, on its own.  It's got a plate.  It hasn't got a stone.  It's turned towards the door.
Who's here: a Sableye in one of the ten, being a stone.  You get a plate.  The stone it pushed off is on the floor behind it.  A Mightyena who's decided one of them's hers, and has brought it a bone.  Her pup, in the corner, with
one of the stones that didn't work out.
0 all of it.
Where things are: the candy's where the fat one's plate should be; the revive's in the corner with the ones that didn't work out; the tag's under the eleventh chair's nose, where you'd look down and see it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Company"
W, H = 38, 26; P1 = K.P1
MOVED = {(5, 12): (10, 12), (10, 13): (3, 7), (14, 8): (20, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
way = A((18, 18), (21, 18), (21, 24), (18, 24)) | S(4, (20, 19.4), (28, 18.6)) | S(4, (28, 17.6), (31, 15), (30.6, 11)) | S(3, (30.6, 11), (28, 8.6), (22, 9))
room = A((6, 6), (12, 5), (18, 5), (22, 7), (22, 13), (19, 14), (16, 16), (11, 16), (9, 15), (6, 14)) | A((2, 5), (7, 5), (7, 9), (2, 9))
floor = way | room; d.g[floor] = '.'
d.area('_', (10, 8), (17, 8), (18, 10), (18, 13), (16, 14), (10, 14), (9, 12), on='.')
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the ten, and who's in them.  A plate each, on the floor in front
for x, y, chair, who, plate in ((11, 7, 'down', 'E_rock0', (11, 8)), (13, 7, 'down', 'L_stal', (13, 8)), (16, 7, 'down', 'S_rock1', (16, 8)), (18, 9, 'left', 'E_rock1', (17, 9)), (18, 12, 'left', 'E_rock1', (17, 12)),
                                (16, 14, 'up', 'S_rock0', (16, 13)), (13, 14, 'up', 'L_rock1', (13, 13)), (11, 14, 'up', None, (11, 13)), (9, 12, 'right', 'cv_barn', None), (9, 9, 'right', 'L_rock0', (10, 9))):
    h.raws += [(1, x, y, P1('mn_dch_' + chair))] + ([(2, x, y, P1(who))] if who and who != 'L_stal' else [])
    if plate: T('mn_dt_plate', plate)
LS = K.STAMPS['L_stal']['layers']; h.raws += [(2, 13, 6 + j, int(max(LS[z][j][0] for z in range(3)))) for j in (0, 1)]                   # the tall one
T('S_rock1', (10, 15))                                                                          # the one that had that chair
# ---- what they're having
P(('cr_pink_t', 14, 10),); T('cr_pink_c', (15, 11))
# ---- and the eleventh
h.raws.append((1, 21, 9, P1('mn_dch_right'))); T('mn_dt_plate', (22, 9))
# ---- the ones that didn't work out
T('nt_rocks_s2', (2, 6)); T('nt_rocks_s0', (4, 6), (3, 8)); T('L_rock1', (5, 5)); T('S_rubble0', (6, 7)); T('E_rock1', (2, 8), (3, 5))
# ---- the way in, and how dark it is
P(('L_stal', 32, 11), ('cr_purple_e', 27, 16), ('L_stal', 20, 5), ('cr_purple_e', 7, 11)); T('cr_purple_c', (30, 18), (19, 13)); T('L_rubble0', (24, 19), (30, 13), (8, 13)); T('L_rubble1', (19, 20), (28, 10), (19, 6), (7, 14)); T('L_rock0', (29, 18), (25, 8))
L('SABLEYE', 11, 14, 'flies', [(11, 14)], face='up', turns=False, why="being a stone.  It's very good at it.  You get a plate")
L('MIGHTYENA', 15, 15, 'sleeps', face='up', why="has decided the one in that chair's hers.  She's brought it a bone, and she's waiting for it to say something"); T('wr_bones0', (14, 15))
L('POOCHYENA', 4, 8, face='left', why="hers.  Has got one of the stones that didn't work out, and it's working out fine")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
