"""Up There (867): the hole in the back wall of the Lightless Deep, between the crystals.
What it is: a nice day.  A Zoroark's got two young down here who've never seen the outside, and they will keep asking.
What made the hole: the crack the crystal came up in.  It's black rock and it's cold, and you can see that perfectly well, down both sides and round the back.
What's happened since: she makes it for them every morning.  Grass, a house, a tree, washing, a duck pond.  She's good; it's as real as you are.  The trouble is that she's never been up there either.  She's going by what people have told her.
The big thing: half a cave of sunshine with a straight edge to it, and the more you look at it the less it's right.  The tree's blue.  There's a boat in the garden.  There's snow on the flowers.  She wasn't told where the sky goes, so there's a square of it
on the lawn, with the sun in it.  Somebody told her there were lamps, and she's put one in the pond.
Who's here: her, outside the edge, with her eyes shut, holding it up.  One Zorua being a duck, because there ought to be one.  The other's asleep on the sun.  A Morpeko who's eaten one of the flowers, and it tasted of cave.
A Dusclops who comes every day to sit on the bench.  And a Pupitar at the edge, looking in, that hasn't made up its mind.
0 all of it.
Where things are: the candy's on the step of the house, like milk; the revive's in the boat's shadow; the beak's in the pond's edge, where the duck ought to be."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Up There"
W, H = 30, 30; P1 = K.P1
MOVED = {(9, 10): (14, 11), (19, 9): (8, 12), (13, 12): (8, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (6, 7), (10, 7), (10, 5), (20, 5), (20, 6), (26, 6), (27, 9), (27, 18), (25, 21), (18, 22), (17, 24), (17, 27), (14, 27), (14, 24), (10, 22), (5, 21), (3, 18))
d.g[room] = '.'; floor = room
day = A((6, 9), (11, 9), (11, 6), (19, 6), (19, 7), (25, 7), (25, 19), (6, 19)); d.g[day & room] = '`'
d.area('~', (7, 13), (11, 13), (12, 14), (12, 17), (8, 17), (7, 16))
d.area('_', (13, 11), (16, 11), (16, 20), (13, 20), on='`')
h = Sketch(W, H, 57, rock('basalt'), "0-29| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale')], steps='basalt', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[21:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- a house.  It hasn't got an inside yet, so the door doesn't open
h.house('dp44', 15, 10)
# ---- a bit of sky, with the sun in it
S_ = K.STAMPS['lm_sun']['layers']
h.raws += [(z, 18 + i, 13 + j, int(next((S_[k][j][i] for k in (2, 1, 0) if S_[k][j][i]), 0)) if z == 0 else 0) for j in range(5) for i in range(5) for z in (0, 1, 2)]
# ---- what you'd have round a house
P(('nt_tree_blue', 21, 6), ('hb_boat1', 7, 10), ('lm_arclamp', 9, 13), ('hb_washline', 11, 7), ('hb_salt0', 23, 11), ('mn_palm_big', 23, 15), ('lm_bench', 11, 18), ('wr_well', 16, 17))
h.rail(6, 18, 9, 18, sides='s'); T(5638, (12, 10), (13, 11), (17, 11), (24, 13)); T(5639, (12, 11), (18, 11), (12, 17)); T(4941, (19, 11), (16, 11), (12, 16), (23, 13)); T(5658, (17, 12), (22, 10), (21, 11), (6, 12)); T('mn_orchid', (17, 10), (13, 10)); T('cs_shell1', (17, 15)); T('tg_gold', (20, 7), (20, 8), (20, 9)); T('gr_tuft1', (12, 14), (16, 14), (10, 11)); T('gr_clover0', (17, 16), (23, 18))
# ---- and what it's really like
P(('cr_pink_t', 4, 12), ('cr_pink_e', 26, 8), ('cr_grey_e', 4, 18), ('L_stal', 25, 19), ('cr_pink_t', 8, 7)); T('cr_pink_c', (3, 14), (26, 17), (12, 21), (26, 10), (7, 8)); T('cr_grey_c', (20, 20), (5, 20)); T('L_rock0', (4, 16), (23, 20)); T('L_rock1', (26, 14), (10, 20)); T('L_rubble0', (14, 21), (21, 21), (4, 15)); T('L_rubble1', (16, 23), (7, 20), (26, 11))
L('ZOROARK', 18, 20, face='up', turns=False, why="holding it up.  Her eyes are shut.  If you've ever carried a full tray across a room you know the face")
L('ZORUA', 9, 16, 'swims', [(11, 16), (11, 14), (10, 13), (10, 16)], why="is being a duck.  There ought to be one, and it isn't sure how big they are")
L('ZORUA', 20, 15, 'sleeps', face='left', why="asleep on the sun")
L('MORPEKO', 13, 16, face='left', why="ate one of the flowers.  It tasted of cave")
L('DUSCLOPS', 11, 18, 'flies', [(11, 18)], face='up', why="comes every day, sits on the bench, and goes home at six.  It knows.  It doesn't matter")
L('PUPITAR', 26, 13, face='left', why="right up against the edge.  It'd like to go in, and it's heard what the sun does to you")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
