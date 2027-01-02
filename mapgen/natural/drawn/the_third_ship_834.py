"""The Third Ship (834): down the ladder on the quay, in the Barrow of the Wardens.
What it is: they bury Wardens in ships, nine to a side, and there are two ships up there and they're full.  So this is the yard.
What made it: the ones who built the first two.  It's cut down to the same black water, and there's a slip for her to go down when she's ready.
What's happened since: they've got as far as the ribs.  They aren't in any hurry.  You can't be; nobody likes to ask who it's for.
The big thing: half a ship.  The back half's got a deck on, with benches.  The front half's just ribs and a keel, and you can walk through it.
Who's here: a Golurk, carrying boards.  He did the other two.  A Dusclops lying on the deck, being measured against, because it's about the right size.  A Haunter in the ribs with a hammer, who goes through the wood instead of round it.
A Lampent, so they can see.  A Sableye, who has the nails.  And a Mimikyu who isn't a Warden and isn't dead, and has picked its seat.
0 all of it.
Where things are: the candy's on the quay by the water; the elixir's up at the bow with the carpenter's things; the herb's on a bench, where somebody's left some flowers early."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Third Ship"
W, H = 38, 26; P1 = K.P1
MOVED = {(6, 7): (8, 15), (30, 6): (32, 7), (13, 8): (16, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 5), (8, 5), (9, 4), (29, 4), (34, 6), (35, 10), (34, 15), (31, 18), (25, 18), (22, 20), (22, 24), (17, 24), (17, 20), (14, 18), (6, 18), (3, 16))
out = A((-1, 8), (4, 8), (4, 12), (-1, 12)); room |= out; d.g[room] = '.'; d.area('~', (3, 5), (8, 5), (8, 15), (7, 16), (3, 16)); d.g[out] = '~'; floor = room                # the slip, and the way out to the black water
d.area('_', (17, 20), (22, 20), (22, 23), (17, 23), on='.')
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='slate', ground=[[P1('T_f0'), P1('T_f1')], [P1('T_f2'), P1('T_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[17:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
# ---- the ladder's foot, in what light comes down with it
h.raws += [(1, 19, 22, P1('cv_ladder_q')), (1, 19, 23, P1('cv_ladder_q'))] + [(2, x, 23, 505) for x in range(17, 22)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; side = lambda x, y: h.raws.append((1, x, y, int(max(K.STAMPS['wo_saddle']['layers'][z][0][1] for z in range(3)))))
# ---- the back half: boards on, board by board, square at the stern; and her side under them
DECK = ((6, 11, 19), (7, 10, 18), (8, 9, 19), (9, 9, 20), (10, 9, 18), (11, 9, 19), (12, 10, 18), (13, 11, 17))
h.raws += [(0, x, y, P1('fl_oak')) for y, a, b in DECK for x in range(a, b + 1)]
for x in range(11, 18): side(x, 14)
for x, y in ((9, 12), (10, 13), (18, 13)): side(x, y)
# ---- the front half: the keel, and five ribs, shorter and shorter
for x in range(19, 32): side(x, 10)
for x, a, b in ((21, 6, 13), (23, 6, 13), (25, 7, 12), (27, 8, 12), (29, 9, 11)): h.raws += [(1, x, y, P1('cv_raft_t' if y == a else 'cv_raft_m')) for y in range(a, b + 1)]
P(('cv_post', 31, 8), ('cv_post', 21, 14), ('cv_post', 25, 13), ('cv_post', 13, 15), ('cv_post', 17, 15))
# ---- the benches
P(('pf_logbench', 12, 7), ('pf_logbench', 15, 7), ('pf_logbench', 12, 12), ('pf_logbench', 15, 12)); T('mn_orchid', (17, 8))
# ---- what she's made of, and with
P(('nt_birch_h', 29, 14), ('nt_birch_h2', 30, 15), ('nt_birch_h', 29, 16), ('hb_plank', 24, 16), ('hb_plank', 25, 17), ('hb_barrel', 32, 11), ('hb_barrel', 33, 10), ('fw_brazier', 28, 5), ('fw_brazier', 12, 4), ('hb_boxes', 30, 5)); T('cv_tools', (31, 6), (27, 15)); T('hb_rope', (9, 14), (33, 12)); T('hb_bollard1', (8, 7), (8, 13)); T('lm_junk0', (32, 6)); T('wr_sacks', (23, 16))
# ---- the yard
T('cv_fung0', (10, 17), (33, 14)); T('nt_rocks_s0', (20, 5), (13, 17)); T('nt_rocks_s1', (34, 9), (23, 18)); T('S_rubble0', (19, 16), (24, 5)); T('S_rubble1', (15, 17), (28, 13), (21, 18)); P(('cr_grey_e', 10, 4), ('cr_grey_t', 33, 6), ('cr_blue_e', 7, 16)); T('cr_grey_c', (18, 4), (32, 16))
L('GOLURK', 20, 15, 'walks', [(23, 15)], face='right', why="carries the boards across.  He did the other two, and he doesn't say anything about who they were for")
L('DUSCLOPS', 13, 10, 'sleeps', face='right', why="is being measured against.  It's about the right size, and it doesn't mind")
L('HAUNTER', 24, 8, 'flies', [(28, 9), (22, 11), (26, 7)], why="does the nails.  Goes through the wood, instead of round it")
L('LAMPENT', 19, 7, 'flies', [(26, 6), (16, 6)], why="holds itself up, so that they can see")
L('SABLEYE', 31, 12, face='left', why="has the nails.  It's being asked for them back")
L('MIMIKYU', 15, 12, 'flies', [(15, 12)], face='up', why="isn't a Warden, and isn't dead.  It's picked its seat all the same")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
