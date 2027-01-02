"""The Footprint (627): the hole beside the tent, in the bottom of the dig on the Marrow Road.
What it is: this was mud once, and something walked across it, and this is where it put its foot.  Then the mud turned to stone.
The big thing: the shape of it.  You come in at the heel.  There are three toes.  You only see what you're standing in when you've been all the way round and come back.
What's happened since: it rained, and the heel holds water.  And the toes have been let.
Who's here: a family to a toe.  Three Diglett in the first, who came in by the floor.  Cacnea in the middle one, where there's a bit of a crack and the sun comes in.  A Trapinch in the third, at the very end, where it was deepest, and nobody's been to
ask it about the rent.  And a Sandshrew standing in the middle, looking from one to the next, who's just worked it out.
0 all of it.
Where things are: one in each toe, as far in as you can get."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Footprint"
W, H = 38, 26; P1 = K.P1
MOVED = {(5, 9): (6, 6), (9, 11): (19, 2), (14, 9): (32, 6)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
# ---- three toes, fat at the end and nipped where they join, the middle one longest; and a claw mark on the tip of each
toe1 = A((2, 4), (5, 3.4), (8, 4), (11, 6), (14, 10), (15, 13), (12, 13), (7, 10), (4, 8), (3, 6)); toe2 = A((16, 2), (18, 1), (21, 1), (23, 2), (23, 6), (22, 11), (17, 11), (16, 6)); toe3 = A((28, 6), (31, 4), (34, 3.4), (36, 4), (36, 6), (35, 8), (32, 10), (27, 13), (24, 13), (25, 10))
pad = A((13, 12), (17, 10), (22, 10), (26, 12), (26, 15), (23, 17), (16, 17), (13, 15)); heel = A((15, 16), (24, 16), (25, 18), (24, 21), (21, 22), (21, 23), (18, 23), (18, 22), (15, 21), (14, 18))
d.g[toe1 | toe2 | toe3 | pad | heel] = '.'; floor = d.g == '.'
# ---- where the weight went: the ball of each toe, and the pad, pressed harder and dried paler
for p in (((4, 5), (8, 5), (11, 8), (10, 9), (7, 8), (4, 7)), ((18, 3), (21, 3), (22, 5), (21, 8), (18, 8), (17, 5)), ((31, 5), (34, 5), (34, 7), (31, 9), (28, 10), (28, 8)), ((15, 12), (19, 11), (24, 12), (25, 14), (22, 16), (17, 16), (14, 14))): d.area('=', *p, on='.')
d.area('~', (21, 18), (24, 18), (24, 20), (22, 20.6), (21, 20), on='.')
h = Dyed(W, H, 57, rock('sand'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'E_floorpatch_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_sand%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the first toe: dug up, by people with a lot of hair
G = rock('sand'); T(G['heap'][0], (9, 9), (5, 8)); T(G['heap'][1], (4, 4)); T('nt_stone_gl', (12, 10)); P(('dk_boulder', 7, 4),)
# ---- the second: where the crack is.  It's the only thing in the dig that's green
T('tg_straw', (17, 2), (18, 2), (17, 3), (22, 3), (22, 4)); T('nt_fern1', (20, 2), (17, 7)); P(('nt_sapling', 21, 1), ('E_stal', 22, 7)); T(5638, (18, 3)); T('gr_tuft1', (19, 4), (21, 6))
# ---- the third: dug over.  Don't
T('E_rubble0', (30, 7), (33, 8), (28, 11)); T('E_rubble1', (32, 5), (29, 9), (26, 11)); T('wr_bones1', (34, 5)); T('wr_bones0', (30, 5), (34, 7)); T(G['heap'][0], (32, 9)); T(G['heap'][1], (35, 6))
# ---- the middle, and the heel, which holds water after the rain
T('E_rock1', (15, 11), (24, 15)); T('E_rubble1', (16, 15), (20, 13)); T('E_rubble0', (23, 12), (17, 19)); P(('cv_post', 18, 15), ('cv_post', 21, 9), ('wr_tripod', 16, 18)); T('hb_rope', (17, 21)); T('cv_tools', (16, 21)); T('gr_tuft0', (20, 18), (24, 20), (21, 21)); T('nt_fern1', (23, 21))
L('DIGLETT_1', 7, 7, face='down', why="first toe.  Came in through the floor, which they'll tell you isn't the same as not paying"); L('DIGLETT_1', 9, 8, face='left', why="the same")
L('DIGLETT_1', 6, 5, face='right', why="the same.  They've had their hair done")
L('CACNEA', 19, 5, face='up', why="there's half an hour of sun in the middle toe, and it's stood in it"); L('CACNEA', 20, 7, face='up', why="behind it, and there's twenty minutes left")
L('TRAPINCH', 32, 7, face='left', turns=False, why="has the third toe to itself.  It was let to four of them")
L('SANDSHREW', 20, 14, face='up', why="has been up all three, come back to the middle, and is looking at its own foot")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
