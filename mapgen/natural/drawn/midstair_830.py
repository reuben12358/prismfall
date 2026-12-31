"""Midstair (830).
1. What it is: a town built round a hole, and the hole's the only reason it's here.  Everything going up to Zenith or down to Nadir goes past on a cable, and today nothing on the cables is moving.
2. The one big thing: the shaft.  Straight down the map from the top edge to the bottom, with the cages stopped in it wherever they were when the whistle went.  Nadir has the ledge on the left of it, Zenith the
   one on the right, and the Center's on the stump of rock in the middle, because that's the one bit both sides will stand on.
3. Who lives here: whoever's paid to pull, and isn't pulling; whoever's waiting; and whoever can do without a lift, who's never been so busy.
4. Small places: the wagon at the front of the queue, and what the driver's Pokemon think of it; the picket, with the fire going; the winding gear with its brake off the hook; the place on the stage where a cage came
   down last month, boarded over and roped round, with flowers; the lookout, for looking up at one city and down at the other.
Heights: 14 the two shelves the lines are wound from, 10 the street, 4 lines of rock under it, and the stage hangs in front of that on its own chains."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 64, 52
class Shut(Hung):
    """the same, and the doors nobody answers are drawn and shut (Lit in sketch.py does this too)"""
    def brush(self, L, ts):
        super().brush(L, ts)
d = Canvas(W, H, "'"); under = []; up = []; rk = np.zeros((H, W), bool)
M = lambda *p: Canvas(W, H, '.').area('#', *p)
def body(n, *pts): global rk; m = M(*pts); d.g[m & (d.g == "'")] = ':'; under.append((n, m))                         # rock that hangs: one line of it, by its outline
def ground(*pts): under.append((10, d.area('.', *pts)))
# ================ the Nadir side, which is the cliff itself: it comes in off the Hanging Stair and stops at the hole
body(6, (-1, 28), (25, 28), (25, 32), (20, 35), (15, 40), (12, 46), (7, 53), (-1, 53)); body(7, (-1, 28), (25, 28), (25, 31), (18, 32), (13, 36), (10, 42), (5, 50), (-1, 53)); body(8, (-1, 28), (25, 28), (25, 30), (18, 30), (12, 33), (8, 39), (3, 46), (-1, 48)); body(9, (-1, 28), (25, 28), (25, 29), (18, 29), (11, 31), (6, 36), (2, 42), (-1, 44))
ground((-1, 13), (10, 13), (10, 3), (13, 1), (23, 1), (24, 5), (24, 13), (25, 17), (25, 28), (17, 28), (15, 29), (-1, 29))
# ================ the stump
body(6, (28, 27), (38, 27), (38, 32), (35, 38), (33, 41), (31, 37), (28, 32)); body(7, (28, 27), (38, 27), (38, 31), (34, 35), (32, 35), (28, 31)); body(8, (28, 27), (38, 27), (38, 30), (28, 30)); body(9, (28, 27), (38, 27), (38, 29), (28, 29))
ground((28, 15), (31, 13), (36, 13), (38, 16), (38, 28), (28, 28))
# ================ the Zenith side
body(6, (42, 27), (65, 27), (65, 45), (62, 40), (60, 34), (54, 33), (42, 32)); body(7, (42, 27), (65, 27), (65, 42), (62, 36), (60, 31), (42, 31)); body(8, (42, 27), (65, 27), (65, 39), (62, 33), (60, 30), (42, 30)); body(9, (42, 27), (65, 27), (65, 36), (62, 30), (60, 29), (42, 29))
ground((33, 2), (37, 0), (49, 0), (51, 4), (50, 12), (59, 13), (63, 17), (63, 28), (42, 28), (42, 13), (36, 12), (33, 8))
# ---- what stands up out of it: the shelves the lines are wound from
for i in range(4): up.append((14 - i, M((9 - i, -1), (26, -1), (26, 6), (25, 9 + i), (9 - i, 9 + i)))); up.append((14 - i, M((32, -1), (52 + i, -1), (52 + i, 8 + i), (48, 9 + i), (32, 9 + i))))
# ================ the streets: Nadir's flagstones on one side, Zenith's setts on the other
r = lambda ch, w, *p: d.run(ch, w, *p, on='.')
r('_', 5, (-3, 25.5), (12, 25.5)); r('_', 4, (12, 26), (24, 25.5)); r('_', 4, (18, 26), (18, 8), (17, 5)); r('_', 4, (22, 26), (22, 28)); r('_', 3, (6, 22), (13, 21), (18, 21)); r('_', 3, (32.5, 23), (32.5, 25.5)); r('_', 3, (27, 25.5), (39, 25.5))
r('=', 3, (41, 25.5), (54, 25.5), (61, 25.5)); r('=', 4, (45, 26), (45, 8), (43, 6)); r('=', 4, (58, 25), (58, 28))
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (-1, 13), (3, 13), (3, 19), (1, 22), (-1, 22)); G('#', (20, 1), (24, 1), (24, 8), (21, 8)); G('#', (57, 12), (63, 16), (63, 20), (61, 17), (56, 14)); G('v', (9, 2), (13, 4), (12, 8), (9, 8)); G('v', (20, 13), (25, 14), (25, 19), (21, 18)); G('a', (47, 12), (56, 13), (55, 16), (47, 16)); G('v', (28, 14), (32, 13), (31, 16), (28, 18)); G('a', (33, 1), (37, 1), (36, 5), (33, 6)); G('a', (35, 13), (38, 15), (38, 23), (36, 23)); G('v', (1, 21), (4, 21), (4, 23), (-1, 23))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Shut(W, H, 60, rock('night'), "0-51| 0", COVER, KEY, wood=['x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'iron')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
for n, m in reversed(up): h.ht[m & (h.ht >= 10)] = n
h.settle()
P1 = K.P1; far = ND.distance_transform_cdt(np.pad(d.g != '.', 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, int((y - 30 + (max(0, 22 - x) if x < 28 else max(0, x - 58)) * .35) // 5))), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(h.rocky) if y > 27 and not (20 <= x <= 23 or 56 <= x <= 59)]          # the rock goes down into the dark
def boards(x0, y0, x1, y1, legs=True):
    """timber hung over the drop: the planks, and under the front of it the beam-ends"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): r = (7964, 7965, 7966) if y == y0 else (7980, 7981, 7982) if y == y1 else (7972, 7973, 7974); h.iron += [(0, x, y, r[0 if x == x0 else 2 if x == x1 else 1]), (1, x, y, 0), (2, x, y, 0)]
    if legs: h.iron += [(2, x, y1 + 1, P1('pr_leg%d' % (0 if x == x0 else 2 if x == x1 else 1))) for x in range(x0, x1 + 1)]
def cable(x, y0, y1): h.iron += [(0, x, y, P1('lm_cable_v')) for y in range(y0, y1 + 1)]
def hangs(name, x, y):
    S = K.STAMPS[name]; h.iron += [(2, x + i, y + j, int(S['layers'][z][j][i])) for z in range(3) for j in range(S['h']) for i in range(S['w']) if S['layers'][z][j][i]]
# ================ the lines, and where the cages were when the whistle went
cable(25, 0, 51); cable(26, 0, 51); cable(40, 9, 51); cable(41, 9, 51); cable(14, 0, 0); cable(15, 0, 0); cable(19, 40, 51); cable(20, 40, 51); cable(54, 41, 46); cable(30, 0, 8); h.iron.append((2, 30, 9, P1('lm_wear1')))
hangs('lm_lift', 25, 5); hangs('lm_lift', 40, 15); hangs('lm_lift', 25, 44); hangs('lm_lift', 40, 46); hangs('lm_lift', 19, 37); hangs('hb_boxes', 53, 46)
for y in (15, 20): hangs('lm_washline', 25, y)
# ================ the bridges, and the stage under them, which has been added to
boards(24, 24, 28, 26); boards(37, 24, 42, 26)
boards(14, 32, 61, 34, False); boards(28, 34, 38, 40, False); boards(13, 33, 24, 36); boards(43, 33, 58, 40); boards(30, 39, 41, 43); h.iron += [(2, 28, 41, P1('pr_leg0')), (2, 29, 41, P1('pr_leg1'))]
h.flight(16, 8, 4, 4, 'night'); h.flight(43, 8, 4, 4, 'night'); h.flight(20, 27, 4, 5, 'night'); h.flight(56, 27, 4, 5, 'night')
RAILS = [(3489, x, 36) for x in (*range(13, 19), *range(22, 25))] + [(P1('lm_railing_m'), x, 43) for x in (*range(30, 33), *range(36, 42))] + [(3489, x, 40) for x in range(43, 53)]
h.iron += [(2, x, y, t) for t, x, y in RAILS]
# ================ houses
for n, x, y in (('sp_inn', 6, 21), ('th_s', 11, 19), ('cv_pc', 32, 22), ('wh_e', 52, 23), ('th_ah', 61, 22), ('th_m', 47, 6)): h.house(n, x, y)
# ================ the Nadir ledge: the queue
for n, x, y in (('lm_lift', 14, 1), ('pf_signpost', 13, 3), ('mn_trunk', 13, 6), ('mn_hatboxes', 12, 6), ('mn_trunk_open', 12, 7), ('hb_boxes', 21, 6), ('pf_lantern', 20, 2),
                ('pf_wagon', 13, 23), ('hb_boxes', 13, 16), ('mn_trunk', 12, 24), ('hb_boxes', 21, 14), ('hb_crates4', 20, 16), ('hb_barrel2', 24, 14), ('pf_stall2', 21, 18), ('hb_barrel2', 24, 18), ('pf_lantern', 15, 17), ('pf_lantern', 20, 20), ('pf_lantern', 23, 21), ('wr_sacks', 9, 20), ('hb_keg', 13, 19), ('pf_lantern', 3, 21)): h.put(n, x, y)
# ================ the stump: a lamp from each side
for n, x, y in (('pf_signpost', 29, 23), ('pf_lantern', 28, 20), ('lm_arclamp', 37, 20), ('pf_stonebench', 34, 24), ('hb_barrel2', 28, 17)): h.put(n, x, y)
# ================ the Zenith ledge: the picket
for n, x, y in (('pf_signpost', 44, 23), ('lm_arclamp', 47, 13), ('lm_arclamp', 42, 13), ('lm_arclamp', 57, 21), ('lm_arclamp', 42, 21), ('fw_brazier', 46, 22), ('lm_poster2', 48, 22), ('wr_tally', 46, 20), ('hb_boxes', 60, 18), ('lm_news', 48, 17)): h.put(n, x, y)
# ================ the winding gear
for n, x, y in (('cv_pump', 40, 7), ('cv_pump', 36, 6), ('lm_gearbox', 38, 7), ('cv_lever_l', 42, 7), ('lm_gen', 34, 6), ('cv_tools', 44, 3), ('lm_arclamp', 42, 1), ('hb_barrel2', 46, 5), ('hb_rope', 35, 3), ('hb_rope', 36, 2)): h.put(n, x, y)
# ================ the stage
for n, x, y in (('hb_wheelhouse', 14, 33), ('pf_lantern', 23, 33), ('hb_posts2', 29, 35), ('hb_posts2', 32, 35), ('hb_posts2', 29, 38), ('hb_posts2', 32, 38), ('lm_viewer', 34, 42), ('lm_bench', 36, 41), ('lm_bench', 31, 41), ('lm_arclamp', 38, 40), ('hb_boxes', 40, 40),
                ('hb_crane', 50, 34), ('hb_crates4', 44, 38), ('hb_boxes', 48, 38), ('hb_barrel2', 56, 37), ('hb_barrel2', 57, 37), ('wr_supply', 54, 38), ('hb_bollard0', 53, 40), ('lm_arclamp', 61, 31), ('hb_crates4', 44, 35)): h.put(n, x, y)
h.iron += [(1, x, y, P1('bw_h')) for x in range(30, 33) for y in range(36, 39)] + [(2, x, y, v) for x, y, v in ((30, 38, 4941), (31, 38, 5639), (32, 38, 4941), (31, 36, 4939))]                                    # new boards, the size of a cage
L = h.life
# ---- not pulling
L('CONKELDURR', 47, 25, face='down', why='has put the pillars down, and that means nobody is picking anything up'); L('GURDURR', 50, 26, face='left', why='next in line to put something down'); L('TIMBURR', 45, 26, face='right', why="hasn't been on strike before and keeps forgetting not to carry the plank")
L('KLANG', 38, 5, face='down', why='runs the winding gear, and has stopped at a quarter past'); L('KLINK', 40, 4, face='down', why='the small wheel; stopped when the big one did'); L('MAGNETON', 25, 9, 'flies', [(27, 7), (24, 4), (27, 4)], why="is holding the top cage up, since the brake won't")
L('ARIADOS', 27, 33, face='left', why="the splicer: every cable in the shaft has been through its legs, and it hasn't been let near the new one")
# ---- waiting
L('MUDSDALE', 17, 24, 'sleeps', why='front of the queue since Tuesday, asleep on its feet'); L('MUDBRAY', 10, 25, 'grazes', why='behind it'); L('MUNCHLAX', 21, 21, face='up', why="the only one doing well out of it: nothing on the stall will keep"); L('PERSIAN', 11, 7, 'sleeps', why="asleep on somebody's good luggage"); L('LILLIPUP', 17, 7, face='up', why='looks up the shaft for whoever went up on Monday')
L('MEOWTH', 13, 21, face='left', why="the toll-keeper's; there's nothing to count and it is counting it")
# ---- never been so busy
L('DRIFLOON', 23, 48, 'flies', [(27, 38), (29, 22), (28, 10), (31, 2), (27, 12), (24, 30)], why='takes the post up, now the lifts are off'); L('DRIFLOON', 38, 50, 'flies', [(39, 44), (38, 30), (39, 20), (31, 11), (38, 21), (43, 44)], why="takes the post up on the other side; they don't share a bag"); L('DRIFBLIM', 27, 41, 'flies', [(26, 30), (28, 20), (27, 11), (29, 4), (27, 20)], why='takes parcels, and one small passenger who swore not to look down')
L('MACHOKE', 21, 34, 'walks', [(21, 29), (19, 25), (17, 20), (17, 7)], why='carries it all up by the stairs, and is not in the union'); L('SPINARAK', 55, 33, 'grazes', why='goes round the stage tying things down')
L('MURKROW', 42, 14, 'flies', [(43, 17), (40, 14), (39, 18)], why="the stuck cage has somebody's lunch in it"); L('MURKROW', 39, 17, 'flies', [(41, 14), (43, 16), (40, 19)], why='the same lunch')
# ---- the place where it came down
L('COMFEY', 35, 36, face='left', why='sees to the flowers'); L('GROWLITHE', 36, 38, 'sleeps', why="its person worked that cage; it's all right, he's in the Center, but this is where it last saw him")
L('WOOBAT', 36, 46, 'flies', [(30, 48), (24, 50), (32, 46)], why='lives under the stage and has had a quiet week')
h.knock = ((6, 21), (11, 19), (61, 22), (47, 6))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
