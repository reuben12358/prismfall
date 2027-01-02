"""The Lumen Spire, the Lobby (185).
WHO BUILT IT   An architect, for the Directorate.  He wanted you to walk round something.
WHAT IT'S FOR  Being impressed on the way to the lift.  Now four hundred people come through it every morning, and they're all late.
THE BIG THING  The short cut.  There's a garden in the middle of the lobby: real turf, a real tree, and a street lamp to make it grow.  You were meant to go round.  Nobody has.  There's a path worn straight through the flowers
               from the door to the lifts, with a fork off it to Approvals.
THE PLAN       One tall hall with the garden in it, and a low room let into each side.  On the left, the clerks, who've been sat facing the wall because it looked tidier.  On the right, Compliance, and where the marble stops and the steel starts.
TWO FLOORS     Marble's for visitors.  Where the marble stops, that's where people work.
The same house as 186, 198, 983, 940, 951, 952 and 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 25, 17
f = plan(W, H)
box(f, 'm', 8, 6, 17, 15); box(f, 'm', 1, 10, 7, 12); box(f, 'm', 18, 10, 20, 13); box(f, 'm', 11, 16, 13, 16)                          # the hall, the two sides of it, the door
box(f, 'o', 1, 7, 7, 9); box(f, 'o', 18, 7, 19, 9); box(f, 's', 20, 8, 22, 9); box(f, 's', 21, 10, 22, 11)                                 # the clerks; Compliance; the back of the building
h = Sketch(W, H, 60, rock('chalk'), "0-16| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_cream')); h.wild[:] = False
CREAM, GREY = P1('fl_cream'), P1('fl_grey')
papered(h, f, dict(m=('cream', [CREAM], 4), o=('cream', ['fl_taupe'], 3), s=('steel', ['fl_tread'], 3)), 'wl_cream')
h.raws += [(0, x, y, GREY) for y in range(6, 17) for x in range(W) if f[y, x] == 'm' and (x + y) % 2]    # the marble: light and dark, a square each
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(t, w, n, x, y): [T(t + j * 8 + i, (x + i, y + j)) for j in range(n) for i in range(w)]

WAIVE = ((11, 5), (13, 5), (15, 5))                                                                           # the wall each side of the lifts.  It was carpet; there's nothing on it and nothing goes there
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)                                                  # some of the nameless pieces are only pictures to the game: these squares are shut
# ================================ THE GARDEN.  Turf, a yard thick, brought in on a lorry and put down on the marble
def turf(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws.append((1, x, y, 6888 + 8 * (0 if y == y0 else 2 if y == y1 else 1) + (0 if x == x0 else 2 if x == x1 else 1)))
turf(9, 11, 11, 13); turf(13, 9, 14, 13); turf(7, 8, 10, 9)
# ---- the way through it: what's left of the flower bed between the door and the lifts, and what it's done to the marble
way = np.zeros((H, W), bool)
for x0, y0, x1, y1 in ((12, 10, 12, 14), (11, 8, 12, 10), (7, 10, 11, 10), (6, 8, 6, 10), (11, 7, 14, 7), (14, 6, 14, 6), (12, 6, 12, 6), (11, 14, 13, 14)): way[y0:y1 + 1, x0:x1 + 1] = True
sh = shapes(way); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(way)]
# ---- what was planted: a tree, and the lamp that's the sun; a row of pink on this side, and a row of blue on that, with a gap in it where somebody fell in
P(('nt_lime', 9, 9), ('lm_arclamp', 14, 10)); T(11649, (7, 8), (8, 8), (9, 8), (10, 8)); T(11648, (13, 9), (13, 10), (13, 12)); T(6863, (9, 13), (14, 13)); T(6893, (12, 12)); T(6862, (12, 11), (11, 8))
# ================================ THE LIFTS.  A dial over each
h.raws += [(0, 12, 5, bit('wo_cream', 12 % 5, 0)), (2, 12, 5, 0), (0, 14, 5, bit('wo_cream', 14 % 5, 0))]
T('wr_dial', (12, 4), (14, 4)); T('mn_sconce', (11, 4), (13, 4), (15, 4)); P(('lm_news', 9, 4)); P(('lm_banner', 10, 2), ('lm_banner', 16, 2))
# ================================ THE CLERKS.  Their backs to you.  There are three chairs, if you'd like to wait
P(('mn_books2', 2, 5), ('mn_books', 5, 5), ('mn_books', 7, 5)); T('mn_sideboard', (4, 6), (6, 6)); T('mn_chair_up', (3, 9), (4, 9), (5, 9)); T('mn_hatboxes', (1, 7)); T('mn_trunk', (1, 10)); P(('mn_coat', 7, 6), ('hb_boxes2', 1, 8))
# ================================ COMPLIANCE.  Two windows.  One's shut
T('cv_window', (19, 5)); T('lm_pdoor', (18, 5)); P(('mn_sideboard2', 18, 6))
# ================================ WHERE THE MARBLE STOPS
P(('lm_sdoor', 20, 6), ('hb_boxes', 21, 10), ('lm_rack', 22, 7)); T('lm_vent', (22, 6)); T('lm_gearbox', (21, 6)); T('mn_umbrella', (17, 15))
# ================================ RECEPTION
h.raws += [(1, 15, 8, 15705), (1, 16, 8, 15717), (1, 17, 7, 15708), (1, 17, 8, 15716), (1, 15, 9, 15713), (1, 16, 9, 15723), (1, 17, 9, 15724)]
# ================================ WHAT YOU'RE MEANT TO BE LOOKING AT
P(('lm_case', 4, 10), ('fw_stone', 19, 10)); block(4435, 2, 2, 2, 11); block(4435, 2, 2, 18, 12)           # the model in its case; one of the buried stones, or a cast of it; and a bench for each
solid((2, 12), (3, 12), (18, 13), (19, 13), (17, 7), (17, 8))
# ================================ who's here
L('PIDOVE', 8, 9, 'flies', [(8, 9)], face='down', why="came in with the turf.  There's a form for having it taken out, and it's with Approvals")
L('MINCCINO', 9, 15, 'walks', [(15, 15)], face='right', why="cleans the mud off the marble, as far as it can get before the next person comes in")
L('LECHONK', 11, 9, face='down', why="has found something in the path, and it isn't moving until it's got it up")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
