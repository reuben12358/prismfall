"""Ready or Not (842): the hole at the corner of the quay, by the landing, in the Barrow of the Wardens.
What it is: the ships' store.  Everything that was going to go aboard and didn't: lamps, statues, sacks, china, a great many candles.
What made it: the ones who loaded the ships.  They cut it a bay at a time, as they ran out of room.
What's happened since: you couldn't make a better place for it.  It's a good game for ghosts, and it's a bad one.  Nobody's allowed through the walls.  Everybody cheats.
The big thing: a Dusclops at the far end with its face to the wall, counting.  It looks as if there's nobody else here at all.
Who's here: a Lampent, in the row of lamps.  A Litwick, in the candles.  A Golurk, in the statues, breathing in.  A Sinistea, in the cups.  A Sableye, in the jewels; you can see its eyes.  A Mimikyu, in the sacks.  A Banette behind
the barrels, as it thinks.  A Haunter, half in the wall, which is cheating.  A Phantump flat on its back in the ship's boat.  And a Misdreavus right behind the Dusclops, where nobody ever looks.
0 all of it.
Where things are: the candy's in the jewels; the elixir's in with the china; the nugget's among the candles, where it nearly passes for one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Ready or Not"
W, H = 34, 26; P1 = K.P1
MOVED = {(5, 9): (6, 14), (23, 10): (28, 15), (12, 10): (24, 6)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
# ---- the middle, and the bays off it, each cut when the last one was full
room = A((9, 7), (25, 7), (25, 17), (21, 19), (19, 20), (19, 23), (16, 23), (16, 19), (9, 18)) | A((6, 4), (14, 4), (14, 8), (6, 8)) | A((20, 3), (30, 3), (30, 8), (20, 8)) | A((3, 10), (10, 10), (10, 16), (3, 16)) | A((24, 11), (31, 11), (31, 17), (24, 17))
d.g[room] = '.'; floor = room
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, steps='slate', ground=[[P1('T_f0'), P1('T_f1')], [P1('T_f2'), P1('T_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[18:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the statues' bay
P(*[('mn_statue', x, 4) for x in (6, 8, 12)], ('mn_bust', 13, 6), ('mn_bust', 6, 6))
# ---- the lamps and the candles'
P(*[('gl_lamp', x, 3) for x in (20, 22, 26, 28)], ('gl_lamp', 29, 5)); T('mn_dt_cand', (21, 6), (22, 6), (23, 6), (26, 6), (27, 6), (22, 7), (23, 7), (27, 7)); T('hb_keg', (20, 6))
# ---- the jewels
P(('cr_purple_t', 3, 10), ('cr_purple_e', 5, 10), ('cr_blue_e', 7, 10), ('cr_purple_e', 4, 13), ('cr_blue_t', 8, 13), ('cr_teal_e', 3, 14)); T('cr_purple_c', (4, 12), (8, 11), (7, 15)); T('cr_blue_c', (7, 14), (3, 13), (5, 15)); T('mn_trunk_open', (5, 13))
# ---- the china
P(('mn_china', 25, 11), ('mn_china', 29, 11)); T('mn_dt_nw', (26, 14)); T('mn_dt_n', (27, 14), (28, 14)); T('mn_dt_ne', (29, 14)); 
T('mn_dt_plate', (26, 14), (27, 14), (29, 14)); T('mn_plinth', (30, 16), (25, 16)); T('mn_tea', (27, 16))
# ---- sacks, barrels, boxes, in the middle
T('wr_sacks', (11, 16), (12, 16), (10, 17), (12, 17)); P(('hb_barrel', 22, 16), ('hb_barrel', 23, 15), ('hb_barrel', 24, 16), ('hb_boxes', 10, 8), ('sh_crates', 20, 12), ('hb_boat3', 13, 11), ('nt_birch_h', 14, 15), ('nt_birch_h2', 15, 16), ('hb_plank', 14, 9), ('hb_boxes2', 23, 9), ('hb_cask', 11, 14)); T('hb_rope', (13, 8), (20, 18)); T('mn_trunk', (20, 9)); T('mn_hatboxes', (21, 10)); T('hb_bollard1', (12, 13)); T('lm_junk0', (19, 14))
T('S_rubble0', (16, 20), (9, 15), (21, 9)); T('S_rubble1', (18, 11), (24, 13)); T('nt_rocks_s1', (14, 18), (30, 7))
L('DUSCLOPS', 17, 7, face='up', turns=False, why="it.  Has its face to the wall and its hand over its eye, and has got to sixty, and lost count, and started again")
L('PHANTUMP', 14, 12, 'flies', [(14, 12)], face='down', turns=False, why="flat on its back in the ship's boat.  Has gone to sleep")
L('MISDREAVUS', 17, 8, face='up', turns=False, why="right behind it.  Nobody ever looks")
L('LAMPENT', 24, 4, 'flies', [(24, 4)], face='down', turns=False, why="in the lamps.  It's the one that's swinging")
L('LITWICK', 25, 6, face='down', turns=False, why="in the candles.  Trying not to flicker")
L('GOLURK', 10, 5, face='down', turns=False, why="in the statues, breathing in")
L('SINISTEA', 28, 14, 'flies', [(28, 14)], face='down', turns=False, why="in the cups")
L('SABLEYE', 6, 11, 'flies', [(6, 11)], face='down', turns=False, why="in the jewels, with its eyes open.  It's always with its eyes open")
L('MIMIKYU', 11, 17, face='down', turns=False, why="in the sacks.  It's got a cloth over its head already, so it was ahead of everybody")
L('BANETTE', 23, 14, face='down', turns=False, why="behind the barrels.  It's the wrong side of them.  Nobody's told it")
L('HAUNTER', 8, 8, 'flies', [(8, 8)], face='right', turns=False, why="half in the wall.  That's cheating, and it knows it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
