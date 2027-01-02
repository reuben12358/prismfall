"""The Lumen Spire, the Dark Stone Core (199).
WHO BUILT IT   Nobody.  It was here.  The Aurelians put a sun tower on top of it, and the Directorate put a tower on top of that.
WHAT IT'S FOR  Nobody'll say.  It's a laboratory, nine to five.
THE BIG THING  Everything in the room's moving towards it, about a foot a night.  They used to push it all back in the mornings.  Then they bolted the desks down.  What they haven't bolted is up against it: the chairs, the filing, the tea
               trolley, and all of it's facing in.  Even the lamps have bent.  You can see where everything used to stand, because the floor's cleaner.
THE PLAN       A hall with a crack across it, widest at the wall, and it stops under the Stone.  So you can only get to it from one side.
WHAT'S DOWN THE CRACK   The old tower's wall, going down a good way further than anybody's been.
WHAT STAYED    The Stone (12,12), a console on each of three walls, and the technician at the door (9,21), who's got his coat on.
The same house as 185, 186, 198, 983, 940, 951 and 952."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 25, 25
f = plan(W, H)
box(f, 'e', 5, 6, 20, 19); box(f, 'e', 3, 10, 4, 13); box(f, 'e', 21, 11, 22, 14); box(f, 'e', 8, 20, 16, 22); box(f, 'e', 11, 23, 13, 24)
box(f, 's', 3, 18, 7, 21); f[18:20, 5:8] = 'e'; box(f, 's', 17, 20, 21, 21)                                  # where they hang their coats; where they have their lunch
h = Sketch(W, H, 60, rock('chalk'), "0-24| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_tread')); h.wild[:] = False
papered(h, f, dict(e=('engine', ['fl_tread'], 3), s=('steel', ['fl_taupe'], 2)), 'wl_engine')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE CRACK, a row at a time
CRACK = {6: (15, 20), 7: (14, 20), 8: (14, 20), 9: (14, 19), 10: (12, 18), 11: (12, 16), 12: (14, 15)}
hole = {(x, y) for y, (a, b) in CRACK.items() for x in range(a, b + 1)}
for x, y in hole:
    up = (x, y - 1) in hole; up2 = (x, y - 2) in hole; t = 22460 if not up else 22463 if not up2 else 0          # the floor's three inches of steel, and then it's the old stone, and then it's the dark
    near, w, e = (x, y + 1) not in hole, (x - 1, y) not in hole, (x + 1, y) not in hole; rail = 0
    if near: rail = 4508 if w else 4510 if e else 4509
    elif (x, y + 2) not in hole: rail = 4500 if w else 4502 if e else 4501
    elif w: rail = 4516
    elif e: rail = 4517
    h.raws += [(0, x, y, t or 7465), (1, x, y, rail), (2, x, y, 505)]
# ================================ THE STONE
h.raws += [(0, x, y, P1('lm_grate')) for x in (12, 13) for y in (11, 12)] + [(z, x, y, 0) for x in (12, 13) for y in (11, 12) for z in (1, 2)]
P(('x_boulder_slate', 12, 11)); T('mn_newel', (11, 10), (11, 13), (14, 13))
# ---- the lamps.  They were straight when they went in
P(('lamp_r', 8, 7), ('lamp_r', 6, 12), ('lamp_l', 16, 11), ('lamp_l', 18, 14))
# ================================ WHERE EVERYTHING USED TO BE: two desks to a row, and the floor's clean under them.  Three are left, and they're bolted
h.raws += [(0, x + i, y, P1('fl_grey')) for x, y in ((6, 9), (6, 16), (9, 16), (15, 16), (18, 16), (6, 18), (9, 18), (15, 18), (18, 18), (17, 14)) for i in (0, 1)]
P(('lm_desk', 6, 16), ('lm_desk', 18, 18), ('lm_desk', 9, 18))
# ================================ WHERE IT ALL IS NOW
T('mn_chairR_right', (11, 11), (10, 13)); T('mn_chair_right', (11, 12), (10, 11), (9, 12), (8, 13)); T('mn_chair_up', (11, 14), (13, 14), (10, 15)); T('mn_chairR_up', (14, 14)); T('mn_chair_left', (15, 13), (16, 14)); T('mn_chairR_left', (17, 13))
P(('lm_rack', 10, 9), ('lm_rack', 9, 13), ('lm_bar', 13, 15), ('hb_boxes', 9, 10)); T('mn_umbrella', (11, 15)); T('mn_hatboxes', (15, 14)); T('lm_junk0', (10, 12), (14, 16)); T('mn_sideboard', (11, 9)); T('mn_orchid', (16, 13))
# ================================ THE CONSOLES, and what they're reading
P(('lm_monitors', 12, 4), ('lm_monitors', 3, 11), ('lm_monitors', 20, 11), ('lm_gen', 5, 5), ('lm_gen', 8, 5)); T('lm_vent', (10, 4)); T('lm_alarm_on', (11, 4))
T('lm_cable_h', *[(x, 12) for x in (5, 6, 7, 8)], *[(x, 12) for x in (17, 18, 19)])
# ================================ THE COATS, AND THE LUNCH.  The chairs in here are tied to the table
P(('mn_coat', 3, 17), ('mn_coat', 4, 17)); T('mn_trunk', (3, 21)); T('hb_bollard0', (7, 20)); block = lambda t, w, n, x, y: [T(t + j * 8 + i, (x + i, y + j)) for j in range(n) for i in range(w)]
block(4435, 2, 2, 4, 20); solid((4, 21), (5, 21)); T(3358, (19, 20)); T(3359, (20, 20)); T(3374, (19, 21)); T(3375, (20, 21)); T('mn_dt_plate', (19, 20)); T('hb_rope', (21, 20)); T('mn_dch_right', (18, 20)); T('mn_dch_left', (21, 21))
# ================================ who's here
L('NOSEPASS', 7, 11, face='right', turns=False, why="points north.  That's what they've got it for.  It's pointed at the Stone since the day it was carried in, and that's east")
L('MAGNEMITE', 11, 8, 'flies', [(11, 8)], face='down', why="hangs there nose first, all day.  It doesn't seem to mind")
L('MAGNEMITE', 17, 12, 'flies', [(17, 12)], face='left', why="the same, from the other side")
L('BRONZOR', 12, 9, 'flies', [(12, 9)], face='down', why="was in a cupboard.  It came through the door of the cupboard")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
