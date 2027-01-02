"""Glide Cycles (187), Lumen.
WHOSE          A man who used to race.
THIS MORNING   Forty laps.
WHAT HE'D RATHER YOU DIDN'T SEE   The board.  He's still timing himself, and he isn't getting quicker.
THE SHAPE      Two rooms knocked through: the shop, and the workshop.  He needed the length.
THE THING      The track.  It's proper boards, with a line round it, and it goes round the shop, behind the counter, through the workshop and out of the door.
WHO ELSE       A Cyclizar, who isn't for sale.  People ask."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 19, 12
f = plan(W, H)
box(f, 's', 2, 4, 10, 9); box(f, 'w', 11, 4, 16, 9)
h = Sketch(W, H, 60, rock('chalk'), "0-11| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
papered(h, f, dict(s=('check', ['fl_oak'], 2), w=('steel', ['fl_tread'], 2)), 'wl_check')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE TRACK, and the line, and where it starts and finishes
X0, X1, Y0, Y1 = 2, 16, 4, 9
for y in range(Y0, Y1 + 1):
    for x in range(X0, X1 + 1):
        if x in (X0, X1) or y in (Y0, Y1):
            line = {(X0, Y0): 17155, (X1, Y0): 17157, (X0, Y1): 17171, (X1, Y1): 17173}.get((x, y), 17156 if y == Y0 else 17172 if y == Y1 else 17163 if x == X0 else 17165); h.raws += [(0, x, y, P1('fl_plank')), (1, x, y, line)]
h.raws += [(0, 6, 9, P1('fl_seatile')), (1, 6, 9, 0)]
# ================================ THE COUNTER.  The track goes behind him
T('lm_counter_l', (4, 6)); T('lm_counter_r', (5, 6)); T('mn_dt_cand', (3, 6))
# ================================ WHAT'S FOR SALE
def bike(x, y, t): h.raws.extend([(1, x, y, t), (1, x + 1, y, t + 1)]); solid((x, y), (x + 1, y))
bike(8, 5, 14875); bike(8, 6, 14877); bike(8, 7, 14875); bike(8, 8, 14877)
# ================================ THE WORKSHOP
P(('lm_cobbler', 12, 5),); bike(12, 7, 14877); T('cv_sluice', (14, 5), (15, 6), (15, 7), (11, 8)); T(5147, (14, 7)); T('cv_tools', (11, 5)); T('hb_rope', (15, 5)); T('mn_umbrella', (4, 8))
# ================================ THE WALL: the shirts, the board, and the clock
T('dl_cloth_r0', (3, 2), (7, 2)); T('dl_cloth_b0', (4, 2)); T('dl_cloth_y0', (5, 2)); T('dl_cloth_r1', (6, 2)); P(('wr_tally', 12, 2),); T('wr_dial', (9, 2)); T('mn_portF', (10, 2)); T('lm_vent', (16, 2))
L('CYCLIZAR', 13, 9, 'walks', [(16, 9), (16, 4), (9, 4)], face='right', why="isn't for sale.  It does the lap when he can't")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
