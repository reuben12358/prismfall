"""Many Happy Returns (833): the hole in the lump of rock you have to go round on the way in to the Barrow Sanctum.
What it is: a tomb, white, and round, and in tiers.  Whoever's in it is three hundred years dead today.
What made it: money.  It's the only one on the hill that isn't a hole or a boat.
What's happened since: they've done it up as a cake.  It was the Lampent's idea.  It already looked like one.  Litwick do for the candles, and there's one for every thirty years, and somebody's going to have to blow.
The big thing: a cake as high as a house, lit, in the dark.
Who's here: ten Litwick, holding still.  The Lampent, who's organised it and is worried about everything.  A Golurk who's brought a stone, because he always brings a stone.  A Dusclops with a present.  A Mimikyu who thinks it's for
her.  A Banette under the table with the biscuits already.  Two Drifloon, for balloons.  And the chair at the top with nobody in it.  They've knocked.
0 all of it.
Where things are: the candy's on the presents; the elixir's with the drinks; the spoon's by the cake, ready."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Many Happy Returns"
W, H = 30, 30; P1 = K.P1
MOVED = {(6, 6): (23, 15), (12, 7): (7, 11), (16, 10): (18, 15)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 12), (5, 9), (9, 8), (10, 5), (20, 5), (21, 7), (26, 8), (27, 11), (27, 16), (24, 18), (22, 21), (17, 23), (17, 27), (14, 27), (14, 23), (9, 21), (7, 19), (3, 18))
d.g[room] = '.'; floor = room
d.area('_', (10, 11), (20, 11), (21, 13), (21, 17), (19, 19), (17, 20), (17, 25), (14, 25), (14, 20), (11, 19), (9, 17), (9, 13), on='.')
h = Sketch(W, H, 57, rock('basalt'), "0-29| 0", d.text(), {}, roads=[('street', 'slate')], steps='basalt', shade='n', ground=[[P1('T_f0'), P1('T_f1')], [P1('T_f2'), P1('T_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 4); n[13:] = 3; n[21:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
P(('stw_tower_step', 13, 5),)
# ---- the table, and the top chair
for x, k in ((4, 'w'), (5, ''), (6, ''), (7, 'e')): T('mn_dt_n' + k, (x, 13)); T('mn_dt_' + (k or 'c'), (x, 14), (x, 15)); T('mn_dt_s' + k, (x, 16))
T('mn_dt_plate', (4, 14), (7, 14), (4, 16), (7, 16), (5, 13)); T('mn_dt_cand', (6, 15)); T('mn_orchid', (5, 15)); T('mn_dch_right', (3, 14), (3, 16)); T('mn_dch_left', (8, 14), (8, 16)); T('mn_dch_down', (6, 12))
# ---- presents, and what's to drink
P(('hb_boxes', 24, 12), ('hb_boxes2', 24, 14), ('hb_cask', 4, 10), ('x_boulder_grey', 21, 17)); T('mn_hatboxes', (23, 13), (26, 14)); T('mn_trunk', (23, 14), (26, 12)); T('hb_keg', (5, 11), (6, 10)); T('lm_junk0', (25, 16))
# ---- lamps, flowers, and the cave
P(('fw_brazier', 10, 9), ('fw_brazier', 20, 9), ('lm_topiary', 12, 20), ('lm_topiary', 19, 20), ('cr_grey_t', 11, 5), ('cr_purple_e', 19, 5), ('cr_purple_e', 26, 9), ('cr_grey_e', 8, 18)); T('cr_grey_c', (4, 18), (22, 8), (12, 6)); T('cr_purple_c', (18, 7), (23, 17)); T('mn_orchid', (12, 15), (18, 14)); T('S_rubble0', (24, 10), (10, 21), (15, 24)); T('S_rubble1', (8, 10), (21, 20), (20, 7))
# ---- the candles
for x, y, w in ((15, 5, "on the top.  Drew the long straw, and is frightened of heights"), (14, 7, "one"), (16, 7, "two"), (13, 9, "three"), (17, 9, "four, and has got the hiccups"), (13, 12, "five"), (14, 12, "six"), (15, 12, "seven"), (16, 12, "eight"), (17, 12, "nine, and thinks somebody's miscounted")):
    L('LITWICK', x, y, 'flies', [(x, y)], face='down', why=w)
L('LAMPENT', 11, 14, 'flies', [(11, 10), (19, 10), (19, 16), (12, 17)], why="it was its idea.  Goes round and round, seeing to things that were all right")
L('GOLURK', 20, 16, face='left', why="has brought a stone.  He always brings a stone"); L('DUSCLOPS', 22, 15, face='left', why="has brought something wrapped.  It's moving")
L('MIMIKYU', 14, 17, face='up', why="thinks it's for her, and nobody's liked to say")
L('BANETTE', 8, 15, face='left', why="has started on the biscuits")
L('DRIFLOON', 10, 13, 'flies', [(10, 13)], face='down', why="a balloon"); L('DRIFLOON', 20, 13, 'flies', [(20, 13)], face='down', why="the other balloon")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
