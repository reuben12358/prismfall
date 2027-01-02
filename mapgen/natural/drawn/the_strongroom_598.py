"""The Strongroom (598): the hole in the floor of the Sluiceworks Turbine Hall.
What it is: the company's strongroom.  When they shut the works in 291 nobody could find the key, so they left it.
What made the hole: two things.  The company cut the front, square, for the door and the desk.  The rest's an Orthworm, who smelt that much iron through half a mile of rock and came for it, and went all the way round looking for the way in.
The big thing: the room itself.  You can walk right round the outside of it.  It hasn't got a mark on it, but one.
Who's here: the Mawile that made the mark, sitting down for a minute.  The Orthworm, round the back, with a headache.  A Cufant at the side, who's been leaning on it since the spring and thinks it felt something.  And a Phantump, who's
been in.  It won't say.
0 all of it.
Where things are: the ball's with the clerk's things; the candy's round the back, where you'd only go if you were trying the walls; and the ice is in the blind end where the Orthworm gave up, where it's coldest."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Strongroom"
W, H = 34, 26; P1 = K.P1
MOVED = {(5, 11): (13, 19), (16, 8): (20, 5), (4, 16): (4, 19)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
# ---- the way the worm went: in at the bottom right, up that side, along the back, down the other, and off to the west for a think
worm = Canvas(W, H, '.').run('#', 4, (24, 19), (28, 18), (29, 13), (26, 9)) | Canvas(W, H, '.').run('#', 3, (26, 9), (24.4, 7), (21, 5.5), (18, 6.5), (14, 6.5), (11, 4.6), (7.6, 7), (7, 10), (10, 12), (10, 13.6), (7, 15), (6, 18)) | A((3, 17), (7, 16), (9, 18), (9, 21), (6, 22), (3, 21))
d.g[worm] = '.'; box('_', 11, 17, 23, 20); box('_', 16, 21, 18, 22)                                    # the company's floor
box('.', 12, 15, 22, 16); box('=', 12, 8, 22, 14)                                                                                # and the top of it
floor = d.g != '#'
h = Dyed(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('street', 'iron'), ('street', 'pale')], steps='basalt', shade='n', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(2, x, y, 505) for x in range(12, 23) for y in range(8, 14)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
h.wall(12, 22, 14, 'w')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
P(('lm_vault', 16, 14),)
# ---- what the company left: the clerk's desk, his clock, and the rope you queue behind
P(('lm_desk', 20, 17), ('lm_clock', 23, 16), ('mn_console', 11, 17), ('gl_lamp', 14, 17), ('lm_rack', 13, 17)); T('mn_dch_up', (21, 18)); T('lm_bars_l', (14, 20)); T('lm_bars_m', (13, 20)); T('lm_poster2', (20, 15)); T('hb_keg', (11, 18))
# ---- what people have tried since
P(('x_boulder_slate', 25, 16), ('hb_barrels', 28, 15)); T('cv_tools', (24, 18)); T('hb_rope', (27, 20)); T('nt_rocks_s2', (26, 18))
# ---- what it left behind it, going round
T('E_rock0', (30, 15), (8, 9), (19, 7)); T('E_rock1', (28, 11), (12, 5), (4, 18)); T('E_rubble0', (25, 8), (15, 6), (9, 13), (29, 17)); T('E_rubble1', (22, 5), (7, 8), (5, 20), (27, 13)); P(('E_stal', 7, 5), ('cr_clear_e', 3, 17), ('cr_clear_e', 7, 20)); T('cr_clear_c', (4, 17), (5, 16), (8, 19))
L('MAWILE', 17, 18, face='up', why="the one mark's hers.  She's having five minutes, and then she's going to have another go at it")
L('ORTHWORM', 17, 7, 'sleeps', face='down', why="came half a mile through rock for the smell of it, went all the way round, and came back to where it had started.  Has a headache")
L('CUFANT', 11, 12, face='right', why="leaning.  It's been leaning since the spring.  It thinks it felt something")
L('PHANTUMP', 21, 19, face='left', turns=False, why="has been in.  It won't say")
L('TADBULB', 28, 18, face='left', why="does the light, for whoever's trying next")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
