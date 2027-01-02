"""The Lumen Spire, the Plate Vault (952).
WHO BUILT IT   The people who built the sun tower.  This is the bottom of it: round, because the light used to come down it at noon.
WHAT IT'S FOR  A safe with one thing in it.
THE BIG THING  The other door.  Every cable in the room comes in to the cradle, and that's what you look at.  Then they all go on, round the back of it, and out under a door that's a good deal bigger than the one you came in by, and it's shut.
               The Plate's not what's being kept down here.  It's what's being fed to it.
THE PLAN       Round.  The cradle's up two steps with the door behind it.  On the left there's a hole in the wall where a stair used to be, and the night shift's moved into it, because it's the one warm room in the building.
WHAT STAYED    The cradle (12,7); the steps and the middle of the floor, which is where they fight over it; row 16 as far as the service door (18,17).
The same house as 185, 186, 198, 983, 940, 951 and 199.  951's the stair down to it, and what's behind the big door is 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 25, 19
f = plan(W, H)
for y, a, b in ((6, 9, 15), (7, 7, 17), (8, 6, 18), (9, 5, 19), (10, 5, 19), (11, 5, 19), (12, 5, 19), (13, 5, 19), (14, 6, 18), (15, 7, 18), (16, 8, 18), (17, 11, 13), (18, 11, 13)): box(f, 'r', a, y, b, y)
box(f, 'r', 17, 17, 18, 17); box(f, 'n', 1, 12, 3, 14); box(f, 'n', 4, 13, 4, 13)                                                        # the service door; the old stair
h = Sketch(W, H, 60, rock('chalk'), "0-18| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_flag')); h.wild[:] = False
stone(h, f, dict(r=(['fl_flag'], 3), n=(['fl_flag'], 3)), 'tan')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE DAIS: steel, and two steps
h.raws += [(0, x, y, P1('fl_tread')) for x in range(10, 15) for y in range(6, 11)] + [(1, x, 11, P1('lm_stair_' + ('l' if x == 10 else 'r' if x == 14 else 'm'))) for x in range(10, 15)]
h.raws += [(0, x, y, 22460) for x, y in ((5, 6), (6, 5), (19, 6), (18, 5), (11, 3), (11, 4), (11, 5))]                # stone behind the corners of the steps, and behind the door
P(('lm_vault', 11, 3))
# ================================ THE CABLES.  In from the walls, up each side, a branch to the cradle, and the rest of it round the back and under the door
def run(k, *at): h.raws.extend((1, x, y, P1('lm_strip_%s_on' % k)) for x, y in at)
def node(k, *at): h.raws.extend(q for x, y in at for q in ((1, x, y, P1('lm_node' + k)), (2, x, y, 505)))
run('h', (5, 9), (6, 9), (7, 9), (8, 9), (5, 12), (6, 12), (7, 12), (8, 12)); run('v', (9, 10), (9, 11), (9, 8)); node('T2', (9, 9)); node('L3', (9, 12)); node('T0', (9, 7)); node('L1', (9, 6))
run('h', (16, 8), (17, 8), (18, 8), (16, 11), (17, 11), (18, 11), (19, 11)); run('v', (15, 9), (15, 10)); node('T0', (15, 8)); node('L0', (15, 11)); node('T2', (15, 7)); node('L2', (15, 6))
run('h', (10, 7), (11, 7), (13, 7), (14, 7), (10, 6), (11, 6), (13, 6), (14, 6)); node('T3', (12, 6))
# ================================ WHAT MINDS IT
P(('lm_monitors', 17, 5), ('lm_rack', 7, 5), ('lm_gen', 18, 12), ('stt_post_round', 7, 13)); P(('stt_rubble', 16, 13)); T('lm_alarm_on', (16, 4))
# ================================ THE NIGHT SHIFT.  There were stairs here once.  Now there's a table, and somebody's washing, and the kettle sits on the cable
T(3358, (1, 12)); T(3359, (2, 12)); T(3374, (1, 13)); T(3375, (2, 13)); T('mn_dt_plate', (1, 12)); T('mn_dt_cand', (2, 13)); T(5147, (3, 12), (2, 14)); P(('hb_washline', 5, 10),); T(4846, (8, 10)); T('mn_trunk', (1, 14))
P(('hb_boxes', 14, 13),); T('hb_rope', (18, 15))
# ================================ who's here
L('YAMPER', 6, 14, 'sleeps', face='right', why="is supposed to be guarding it.  The floor's warm there")
L('HELIOPTILE', 18, 9, face='down', turns=False, why="thinks the cable's the sun")
L('JOLTIK', 17, 10, face='down', why="having its dinner"); L('JOLTIK', 19, 10, face='down', why="having its dinner too")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
