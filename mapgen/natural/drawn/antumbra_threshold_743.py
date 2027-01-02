"""Antumbra Threshold (743).
What it is: you come up out of the bottom of the lake.  The city you saw hanging in the Mere is here, on its quay, the right way up; and under it in the water is the city again.  There's one more tower down
there than there is up here.
The big thing: the lake between the two countries, green on this side of it and slate on that, and one narrow way over.  The river that feeds it runs the wrong way, up the quay and off through the streets.
Who lives here: things that know the rule.  Every Pokemon on this map has its back to you.  They look north, all of them, and not one looks round, but for the Xatu, which has an eye for each way, and a Mr.
Mime with its hands flat on something at the top of the steps.  There's a deer in the lake.  There's no deer on the bank.
The small places: the lantern-keeper's islet beside the glass street; the crossing, with a paving-stone square and the sign you have to read in the puddle; the umbrella man's garden, with umbrellas stood open
the wrong way up to keep the rain in; the quay; the shrine at the end of the west garden.  0 the near side, 2 the far side.
WHAT IT'S BUILT OF.  Lucent's own pale stone, and blue glass in every window, and hardly two windows alike, because whoever built it was copying something they'd only seen upside down.  The houses stand one behind another up the
hill, backs to nothing.  The gateway's a flat white arch over the whole road with a row of posts either side that holds nothing up.  The tower on the east, three drums and a finger, is the same make as Lucent's own (so it isn't
only this map's; what's only this map's is what's under it): it's the one thing on the quay the water doesn't agree with, because down there there are two."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 56
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
d = Canvas(W, H, '#')
d.area('&', (-2, -2), (78, -2), (78, 19), (-2, 19))
F = lambda *p: d.area('.', *p); G = lambda *p: d.area('`', *p)
# ---- the far side: the city's edge, the west garden, the umbrella man's, the way to the grotto
F((21, -2), (47, -2), (52, 5), (62, 4), (63, 18), (17, 18), (17, 9), (21, 5))
F((5, 5), (10, 5), (12, 10), (17, 11), (17, 14), (16, 18), (10, 18), (8, 14), (6, 11)); F((62, 8), (70, 7), (71, 12), (76, 11), (76, 18), (63, 18))
# ---- the near side: west shore, south shore, east shore
G((9, 18), (18, 18), (22, 25), (22, 33), (24, 34), (34, 35), (43, 35), (54, 35), (58, 40), (56, 44), (47, 44), (45, 46), (31, 46), (28, 44), (16, 43), (13, 38), (9, 33), (8, 28), (11, 24))
G((71, 18), (76, 18), (76, 37), (66, 38), (59, 36), (57, 32), (58, 28), (64, 28), (70, 26))
# ---- the lake, and the arm of it you come in by
d.area('~', (16, 19), (64, 19), (63, 24), (60, 29), (60, 34), (56, 37), (47, 38), (43, 36), (33, 36), (29, 37), (22, 36), (19, 32), (20, 26)); d.area('~', (30, 45), (47, 45), (49, 50), (48, 58), (28, 58), (27, 50))
G((34, 26), (41, 26), (41, 23), (43, 23), (44, 28), (44, 34), (42, 37), (41, 39), (35, 39), (34, 37), (32, 34), (32, 28)); G((31, 43), (35, 43), (35, 50), (33, 51), (31, 50))
# ---- the stream that climbs out of the lake and goes on up through the city
d.run('~', 3, (44, 20), (44, 12), (46, 7), (51, 4), (53, -3), off='')
# ---- streets
d.area('=', (35, -2), (42, -2), (42, 18), (35, 18), on='.'); d.area('=', (17, 15), (42, 15), (42, 18), (17, 18), on='.'); d.area('=', (46, 15), (63, 15), (63, 18), (46, 18), on='.'); d.area('=', (24, 7), (35, 7), (35, 9), (24, 9), on='.')
d.run('_', 3, (38, 35), (38, 45), on='`'); d.run('_', 3, (78, 31), (66, 32), (57, 31), on='`'); d.run('_', 2, (37, 40), (28, 40), (18, 39), (13, 31), (13, 18), on='`'); d.run('_', 2, (73, 30), (73, 18), on='`'); d.run('_', 2, (12, 31), (20, 31), on='`')
d.area('=', (35, 27), (41, 27), (43, 29), (43, 34), (41, 36), (35, 36), (33, 34), (33, 29), on='`_')
g = lambda k, on, *p: d.area(k, *p, on=on)
g('"', '`', (10, 34), (12, 33), (16, 39), (21, 42), (16, 43), (12, 38)); g('"', '`', (15, 19), (17, 20), (18, 26), (18, 30), (15, 29)); g('"', '`', (42, 41), (49, 41), (49, 44), (42, 45)); g('"', '`', (54, 38), (58, 40), (56, 44), (53, 43)); g('"', '`', (60, 33), (68, 34), (76, 34), (76, 37), (66, 38), (60, 36)); g('"', '`', (69, 26), (71, 23), (72, 29), (65, 29))
g('v', '.', (22, 1), (34, 0), (34, 2), (24, 6), (21, 5)); g('v', '.', (23, 10), (26, 10), (26, 14), (23, 14)); g('v', '.', (47, 9), (53, 9), (53, 11), (47, 11)); g('v', '.', (6, 6), (10, 5), (9, 9), (7, 9)); g('v', '.', (11, 11), (16, 12), (16, 15), (12, 14)); g('v', '.', (63, 8), (70, 7), (70, 9), (63, 9)); g('v', '.', (47, 0), (50, 0), (50, 3), (47, 5))
for y, x0, x1 in ((34, 31, 45), (35, 31, 45), (36, 33, 43)): d.g[y, x0:x1] = np.where(np.isin(d.g[y, x0:x1], ['#', '.']), '`', d.g[y, x0:x1])
COVER = d.text(); KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 60, rock('basalt'), "0-55| 0", COVER, KEY, wood=['nt_pine_blue'], pitch=(2, 2), wood2={'&': ['x_tree_night', 'x_pine_night', 'x_tree_night']}, water=('auto', 'Cave Pool', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'pale')], steps='basalt', shade='n', hedge='night', ground=G4)
h.ridges = True
edge(h, 2, (0, 13), (4, 14), (8, 16), (10, 17), (75, 16)); edge(h, 1, (0, 14), (3, 16), (7, 17), (10, 18), (76, 17)); h.settle()
h.wild |= (h.c == '&') & (h.ht == 0); h.others = [(m & (h.ht > 0), v) for m, v in h.others]
h.flight(36, 17, 5, 2, 'basalt'); h.flight(12, 17, 3, 2, 'basalt'); h.flight(72, 17, 3, 2, 'basalt')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the city
P(('mz2', 22, 0), ('mz5', 29, 2), ('stw_tower_step', 57, 0), ('mz3', 17, 10), ('mz1', 27, 10), ('stw_tower_round', 53, 9), ('mz0', 56, 10))
h.doorways = [(25, 6), (31, 6), (19, 14), (30, 14), (59, 14)]                                                        # nobody's in, or nobody who'd open
stone = lambda n, q, x, y, *cs: h.raws.extend((2, x + i, y, max(K.STAMPS['stw_' + n]['layers'][z][q][c] for z in range(3))) for i, c in enumerate(cs))      # squares of one real piece, by hand
stone('bridge_land', 0, 34, 4, *[0] * 9)
for q in (0, 1): stone('arch_flat', q, 34, 5 + q, 0, 1, 2, 2, 2, 2, 2, 3, 4)
for y in (0, 8, 12): P(('stw_post_round', 33, y), ('stw_post_round', 42, y))
P(('pf_wlamp', 24, 13), ('pf_wlamp', 47, 13), ('lm_statue', 24, 9), ('pf_stonebench', 25, 16), ('hb_boat3', 43, 21), ('mn_mirror', 35, 15), ('mn_mirror', 41, 15))
# ---- and the city: under each of them, itself; and one that isn't
r = shape((17, 18), (22, 18), (22, 24), (21, 25), (18, 25), (17, 24)) | shape((27, 18), (33, 18), (33, 24), (32, 25), (28, 25), (27, 24)) | shape((53, 18), (55, 18), (55, 25), (53, 25)) | shape((56, 18), (62, 18), (62, 25), (61, 27), (60, 29), (58, 29), (58, 27), (57, 25), (56, 24)) | shape((47, 18), (52, 18), (52, 25), (51, 26), (51, 30), (50, 31), (50, 35), (48, 35), (48, 31), (47, 30))
h.dyes = {'b': r & (h.c == '~') & (np.arange(H)[:, None] > 18)}
for x, y in ((48, 21), (50, 21), (48, 24), (50, 24), (49, 27)): h.raws.append((2, x, y, K.P1('cv_walllamp')))                    # and that's the one with the lights on
def pane(m):
    s = shapes(m); h.raws.extend((z, int(x), int(y), K.P1('wf_s%02d' % int(s[y, x])) if z == 0 else 0) for y, x in np.argwhere(m) for z in (0, 1, 2))
pane(shape((36, 19), (41, 19), (41, 26), (36, 26))); pane(shape((36, 45), (41, 45), (41, 58), (36, 58)))
h.planks(19, 30, 31, 32, 'pier'); h.planks(44, 30, 60, 32, 'pier')
# ---- it runs up: the foam's at the top
foam = RC.vauto('rejuvenation', 'Waterfall bottom', 0); pool = RC.vauto('pf', 'Cave Pool', 0)
for i, x in enumerate((43, 44, 45)): h.raws += [(0, x, 19, pool), (1, x, 19, 0), (0, x, 16, pool), (1, x, 16, foam + h.foot(x, 43, 3))]
# ---- the den and the grotto, each in its own bank
h.raise_(3, shape((47, 12), (52, 12), (52, 15), (47, 15))); h.raise_(3, shape((71, 8), (78, 7), (78, 13), (71, 13))); h.raise_(4, shape((73, 6), (78, 6), (78, 11), (73, 11))); h.ht[14, 50] = h.ht[12, 73] = 2; h.settle(); h.wild[14, 50] = h.wild[12, 73] = False
# ---- the crossing
P(('pf_signpost', 41, 23), ('cs_pool_b', 42, 25), ('pf_wlamp', 33, 33), ('pf_wlamp', 43, 33), ('pf_signpost', 35, 41), ('pf_stonebench', 34, 35))
# ---- the lantern-keeper
P(('fw_brazier', 32, 46), ('pf_lantern', 32, 48), ('pf_logbench', 33, 44), ('hb_boat1', 29, 48), ('pf_wlamp', 35, 43), ('pf_wlamp', 41, 43))
# ---- the umbrella man
h.house('mz8', 65, 13); P(('mn_umbrella', 69, 15), ('mn_umbrella', 70, 16), ('mn_umbrella', 63, 16), ('mn_umbrella', 70, 11), ('hb_barrel2', 62, 12), ('pf_logbench', 67, 15))
# ---- the end of the west garden
P(('pf_shrine', 7, 9), ('stw_post_round', 10, 8), ('stw_rubble', 12, 12))
# ---- shores
P(('x_boulder_basalt', 21, 36), ('x_boulder_basalt', 47, 37), ('x_boulder_basalt', 61, 28), ('x_boulder_basalt', 45, 47), ('x_boulder_basalt', 17, 27), ('hb_posts2', 59, 33), ('hb_posts2', 20, 33), ('pf_wlamp', 62, 29), ('pf_wlamp', 17, 28), ('hb_boat4', 49, 38))
T('nt_pine_blue', (56, 39), (45, 42), (30, 42), (20, 41), (10, 29), (16, 21), (64, 35), (71, 33), (10, 36)); T('x_tree_night', (14, 11), (47, 5), (55, 7)); T('x_pine_night', (52, 7), (64, 7), (9, 15))
L = h.life
L('XATU', 42, 30, 'stands', face='left', why='one eye on what was and one on what will be; the only one here who can look both ways')
L('MRMIME', 40, 16, 'stands', face='down', why='at the head of the steps with its hands flat on something you can not see')
L('SAWSBUCK', 25, 34, 'swims', [(25, 34), (26, 34)], face='up', why='the deer in the lake; there is no deer on the bank')
L('INKAY', 23, 29, 'flies', [(23, 29), (30, 28), (28, 34), (22, 33)], why='hangs over the lake whichever way up it likes'); L('INKAY', 56, 27, 'flies', [(56, 27), (47, 28), (52, 35), (57, 34)], why='hangs over the lake whichever way up it likes')
L('ESPURR', 34, 46, 'stands', face='up', turns=False, why="the keeper's: looks at the city, and has not blinked"); L('SLOWPOKE', 45, 39, 'stands', face='up', turns=False, why='knows the rule; could not look round in time to break it')
L('STANTLER', 63, 34, 'stands', face='up', turns=False, why='the herd: all of them looking the one way'); L('STANTLER', 66, 35, 'stands', face='up', turns=False, why='the herd: all of them looking the one way'); L('STANTLER', 69, 35, 'stands', face='up', turns=False, why='the herd: all of them looking the one way')
L('WOBBUFFET', 27, 42, 'stands', face='up', turns=False, why='with its back to you, which for a Wobbuffet is saying something'); L('WYNAUT', 25, 42, 'stands', face='up', turns=False, why='copying')
L('PHANTUMP', 14, 25, 'bolts', face='up', why='looked round once'); L('HONEDGE', 9, 12, 'stands', face='up', turns=False, why="somebody's sword, left at the shrine; it breathes")
L('CHANDELURE', 27, 8, 'flies', [(27, 8), (32, 8)], why='where a street lamp should be, and moving up and down the street'); L('MEOWSTIC', 59, 15, 'stands', face='up', turns=False, why='waiting at the door to be let in')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
