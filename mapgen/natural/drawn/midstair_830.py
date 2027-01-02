"""Midstair (830).
1. What it is: a town built round a hole, and the hole's the only reason it's here.  Everything going up to Zenith or down to Nadir goes past on a cable, and today nothing on the cables is moving.
2. The one big thing: the shaft.  Straight down the map from the top edge to the bottom, with the cages stopped in it wherever they were when the whistle went.  Nadir has the ledge on the left of it, Zenith the
   one on the right, and the Center's on the stump of rock in the middle, because that's the one bit both sides will stand on.
3. What it's built of, and why: two countries met here to build a stage, and neither would build in the other's style.  Nadir's ledge is red tile, timber and window boxes: an inn for whoever's stuck, and the toll in a
   brick box in front of it, as near the stairs as it could be got.  Zenith's is orange sheet, blue slate and copper street lamps.  The stage itself, which both of them paid for, is mulberry wood off the same cliff as
   the rock, on a beam as deep as a door, with a trestle under it wherever there was something to stand one on.
   Only here: the shaft, and the stage hung across the bottom of it.  The building you know it by is the union hall, with a badge over the door as big as a cartwheel: the one front you can read from the other side of the hole.
   The drawing (dp68) is a plain one that Lower Crownhaven has too.
4. Who lives here: whoever's paid to pull, and isn't pulling; whoever's waiting; and whoever can do without a lift, who's never been so busy.
5. Small places: the wagon at the front of the queue, and what the driver's Pokemon think of it; the picket, with the fire going; the winding gear with its brake off the hook; the place on the stage where a cage came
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
BOARDS = [(14, 32, 61, 34), (28, 34, 38, 40), (13, 33, 24, 36), (43, 33, 58, 40), (30, 39, 41, 43)]        # the stage, and how it's been added to
def stage():
    """mulberry boards hung over the drop, one floor however many times it was added to; a nailed edge where it stops, and the beam under the front of it"""
    on = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in BOARDS: on[y0:y1 + 1, x0:x1 + 1] = True
    for y, x in np.argwhere(on):
        c = 0 if not on[y, x - 1] else 2 if x + 1 == W or not on[y, x + 1] else 1; top = not on[y - 1, x] and not (20 <= x <= 23 or 56 <= x <= 59)        # and open at the foot of the two stairs
        h.iron += [(0, x, y, (9243 if top else 9251 if on[y + 1, x] else 9259) + c), (1, x, y, 0), (2, x, y, 0)]
        if not on[y + 1, x] and not 28 <= x <= 29 or y + 1 == 41 and 28 <= x <= 29: h.iron += [(1, x, y + 1, 8776 + c), (2, x, y + 1, 505)]
def trestle(x, y, n=1):
    """what it stands on, where it stands on anything: three squares wide, braced, n lots of it one on top of another"""
    for k in range(n): h.iron += [q for j, r in enumerate((8765, 8773) if k < n - 1 else (8765, 8773, 8781, 8789)) for i in range(3) for q in ((1, x + i, y + 2 * k + j, r + i), (2, x + i, y + 2 * k + j, 505)) if y + 2 * k + j < H and h.sky[y + 2 * k + j, x + i]]
def span(x0, x1, y):
    """a bridge: a rail along the back, boards, and the same beam"""
    for x in range(x0, x1 + 1):
        e = 0 if x == x0 else 2 if x == x1 else 1; h.iron += [(0, x, y, 8760 + e), (1, x, y, 0), (2, x, y, 0), (0, x, y + 1, 8768 + e), (1, x, y + 1, 0), (2, x, y + 1, 0), (0, x, y + 2, 8768 + e), (1, x, y + 2, 0), (2, x, y + 2, 0), (1, x, y + 3, 8776 + e), (2, x, y + 3, 505)]
def cable(x, y0, y1, side): h.iron += [(0, x, y, 11868 if side == 'l' else 11867) for y in range(y0, y1 + 1)]        # steel guides, one each side of a cage
def hangs(name, x, y):
    S = K.STAMPS[name]; h.iron += [(2, x + i, y + j, int(S['layers'][z][j][i])) for z in range(3) for j in range(S['h']) for i in range(S['w']) if S['layers'][z][j][i]]
# ================ the lines, and where the cages were when the whistle went
cable(25, 0, 51, 'l'); cable(26, 0, 51, 'r'); cable(40, 9, 51, 'l'); cable(41, 9, 51, 'r'); cable(14, 0, 0, 'l'); cable(15, 0, 0, 'r'); cable(19, 40, 51, 'l'); cable(20, 40, 51, 'r')
h.iron += [(1, 53, y, P1('cv_chain')) for y in range(42, 46)] + [(0, 30, y, P1('cv_chain')) for y in range(0, 9)]          # the crane's own, with a load on it that isn't going anywhere; and the one that broke
hangs('lm_lift', 25, 5); hangs('lm_lift', 40, 15); hangs('lm_lift', 25, 44); hangs('lm_lift', 40, 46); hangs('lm_lift', 19, 37); h.iron += [(2, 53, y, t) for y, t in ((45, 4866), (46, 4874), (47, 4882))]
for y in (15, 20): hangs('pf_p_laundry', 25, y)
# ================ the bridges, and the stage under them, which has been added to
span(24, 28, 24); span(37, 42, 24)
stage()
trestle(43, 42, 2); trestle(56, 42); trestle(30, 45, 2); trestle(37, 45)
h.flight(16, 8, 4, 4, 'night'); h.flight(43, 8, 4, 4, 'night'); h.flight(20, 27, 4, 5, 'night'); h.flight(56, 27, 4, 5, 'night')
RAILS = [(3489, x, 36) for x in (*range(13, 19), *range(22, 25))] + [(3489, x, 43) for x in (*range(30, 33), *range(36, 42))] + [(3489, x, 40) for x in range(43, 53)]
h.iron += [(2, x, y, t) for t, x, y in RAILS]
# ================ houses
for n, x, y in (('mo18', 6, 21), ('gl_cottage', 13, 19), ('ap_pcred', 32, 22), ('dp68', 52, 23), ('ap_row', 59, 22), ('gl_cottage', 47, 6)): h.house(n, x, y)
DOORS = {(52, 23): (52, 23)}
def crates(*at):
    """a stack of crates with its foot on (x, y)"""
    for x, y in at:
        for j, t in enumerate((4866, 4874, 4882)): h.tile(t, (x, y - 2 + j))
def street(x, y, way='r'):
    """a Zenith street lamp, copper, with its foot on (x, y), leaning over the street to the right or the left"""
    for j, t in enumerate((14835, 14843, 14851) if way == 'r' else (14838, 14846, 14854)): h.tile(t, (x, y - 2 + j))
    h.knock.append((x, y - 1))
h.knock = []
# ================ the Nadir ledge: the queue
for n, x, y in (('lm_lift', 14, 1), ('pf_signpost', 13, 3), ('mn_trunk', 13, 6), ('mn_hatboxes', 12, 6), ('mn_trunk_open', 12, 7), ('pf_lantern', 20, 2),
                ('pf_wagon', 13, 23), ('mn_trunk', 12, 24), ('hb_crates4', 20, 16), ('hb_barrel2', 24, 14), ('pf_stall2', 21, 18), ('hb_barrel2', 24, 18), ('pf_lantern', 17, 17), ('pf_lantern', 20, 20), ('pf_lantern', 23, 21), ('wr_sacks', 12, 21), ('hb_keg', 15, 20), ('pf_lantern', 3, 21), ('pf_logbench', 8, 23)): h.put(n, x, y)
crates((22, 7), (21, 15), (16, 16))
# ---- behind the inn, which is full: whoever came on Tuesday and didn't get a bed
for n, x, y in (('wr_tent_w', 4, 13), ('sh_campfire', 7, 15), ('hb_washline', 12, 13), ('hb_barrel2', 4, 17)): h.put(n, x, y)
# ================ the stump: the one house both sides will walk into, and its tables, because the tea's free
for n, x, y in (('pf_signpost', 29, 23), ('pf_lantern', 28, 20), ('hb_barrel2', 29, 18)): h.put(n, x, y)
[h.bit('gl_tables', c, r, (x + c, y + r)) for x, y in ((35, 20), (30, 14)) for c in (0, 1) for r in (0, 1)]; street(37, 19, 'l')
# ================ the Zenith ledge: the picket, and the board for what's been agreed, which is blank
for n, x, y in (('pf_signpost', 44, 23), ('fw_brazier', 46, 22), ('lm_poster2', 48, 22), ('lm_news', 50, 17), ('nt_birch_h', 51, 14), ('nt_birch_h2', 52, 15), ('hb_keg', 57, 21)): h.put(n, x, y)
for j, r in enumerate((11915, 11923, 11931, 11939)):
    for i in range(3):
        if (j, i) != (3, 1): h.tile(r + i, (45 + i, 17 + j))
h.knock += [(45, 20), (47, 20)]
for t, i, j in ((16384, 0, 0), (16385, 1, 0), (16392, 0, 1), (16393, 1, 1)): h.tile(t, (53 + i, 16 + j))        # props for the next length of stage, and the truck they came on
street(47, 15); street(42, 15); street(61, 25, 'l'); street(42, 23); crates((56, 18))
# ================ the winding gear
for n, x, y in (('cv_pump', 40, 7), ('cv_pump', 36, 6), ('lm_gearbox', 38, 7), ('cv_lever_l', 42, 7), ('lm_gen', 34, 6), ('cv_tools', 45, 3), ('hb_barrel2', 51, 5), ('hb_rope', 35, 3), ('hb_rope', 36, 2)): h.put(n, x, y)
street(42, 2)
# ================ the stage
for n, x, y in (('hb_wheelhouse', 14, 33), ('pf_lantern', 23, 33), ('hb_posts2', 29, 35), ('hb_posts2', 32, 35), ('hb_posts2', 29, 38), ('hb_posts2', 32, 38), ('lm_viewer', 34, 42), ('pf_logbench', 36, 41), ('pf_logbench', 31, 41),
                ('hb_crane', 50, 34), ('hb_crates4', 44, 38), ('hb_barrel2', 56, 37), ('hb_barrel2', 57, 37), ('wr_supply', 54, 38), ('hb_bollard0', 53, 40), ('hb_crates4', 44, 35)): h.put(n, x, y)
street(38, 42, 'l'); street(61, 33, 'l'); crates((40, 41), (48, 39))
h.iron += [(1, x, y, 16068 + (x - 30) + (8 if y > 36 else 0)) for x in range(30, 33) for y in range(36, 39)] + [(2, x, y, v) for x, y, v in ((30, 38, 4941), (31, 38, 5639), (32, 38, 4941), (31, 36, 4939))]                                    # new boards, the size of a cage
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
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
