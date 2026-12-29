"""The Throat (852).
1. What it is: a cave that swallows, and you go down it the way everything else has: teeth, tongue, gullet, belly.  The river that comes in with you at the mouth has the straight run of it; you keep having
   to get out of its way.
2. The one big thing: the river.  In at the top right, over the first drop, across you under a bridge, down the left of the gullet, into the lake in the belly, across you again, out at the bottom right.
3. Who lives here: whatever hears well or smells bad.  The bats sleep in the teeth and listen on the ledge; the poison ones came for the Sweetrot, which grows up the river from below, thicker as you go down.
4. Small places: the row of teeth with the miner's fire behind it; the Clodsire and her young in the wet passage under the echo ledge; the broker's toll at the narrowest place; the smugglers' chapel, with a
   boat on the altar and pews for the people who waited.
Heights: 9 the mouth, 6 the hall, 2 the belly, 0 the stair's foot; the rock is three lines up from wherever you stand, more where it bulges, less where it has a shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 64, 92
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
# ---- the mouth
R((21, -1), (50, -1), (52, 3), (49, 8), (49, 17), (28, 17), (26, 12), (22, 9), (19, 4))
# ---- the hall, with the wet passage going off west and a pocket east
R((27, 14), (49, 14), (54, 20), (54, 25), (50, 28), (54, 31), (55, 35), (50, 39), (45, 38), (42, 36), (39, 38), (38, 42), (37, 48), (21, 48), (21, 36), (17, 32), (17, 24), (24, 22), (22, 18))
R((16, 17), (26, 15), (26, 23), (17, 25), (17, 32), (22, 34), (22, 44), (18, 41), (12, 39), (6, 37), (3, 33), (5, 28), (11, 25), (13, 20)); X((16, 26), (19, 24), (22, 25), (23, 29), (21, 33), (17, 33)); X((56, 26), (50, 26), (46, 29), (49, 31), (56, 32))
# ---- the gullet
R((21, 42), (36, 42), (35, 48), (35, 54), (20, 55), (22, 50))
# ---- the belly
R((20, 52), (35, 52), (37, 55), (41, 59), (43, 63), (42, 71), (45, 80), (27, 80), (25, 76), (17, 77), (10, 75), (6, 70), (7, 62), (12, 56))
# ---- the foot of the stair
R((27, 78), (45, 78), (44, 85), (45, 92), (27, 92), (25, 87), (28, 83))
# ---- the chapel, and the squeeze that gets you to it
R((41, 66), (46, 66), (47, 55), (50, 52), (55, 52), (59, 56), (59, 62), (61, 66), (58, 70), (50, 70), (46, 69), (41, 70))
# ---- the river
d.run('~', 5, (41, -3), (42, 3), (45, 9), (45, 19)); d.area('~', (42, 17), (49, 17), (51, 21), (48, 25), (43, 26), (41, 22)); d.run('~', 4, (45, 24), (37, 26), (29, 29), (25, 34), (25, 52))
d.area('~', (22, 51), (27, 51), (29, 56), (29, 65), (25, 70), (18, 70), (13, 67), (12, 62), (15, 57)); d.run('~', 5, (25, 67), (31, 71), (37, 73), (40, 77), (40, 84), (38, 87), (38, 94))
d.area('~', (12, 21), (16, 20), (18, 21), (17, 24), (13, 24))                                                # where the wall weeps
# ---- the way down
# It swings with the cave.  Right, to get round the teeth; all the way left past the Clodsire, because the river has the middle; back over the river to the toll; out into the belly, and in again at the lake's end
d.run('_', 5, (32, -3), (32, 2)); d.run('_', 4, (32, 2), (33, 6), (37, 10), (38, 13), (38, 18), (34, 20), (26, 21), (21, 23), (16, 26), (15, 30), (17, 34), (24, 35), (30, 35), (33, 39), (33, 48), (34, 52), (38, 57), (38, 61), (34, 65), (33, 68), off='~'); d.run('_', 4, (33, 74), (33, 81), (30, 84), (30, 87)); d.run('_', 5, (31, 87), (32, 90), (32, 94))
d.run('_', 3, (38, 62), (42, 67), (52, 68))
# ---- what grows here: ash-weed where the air's good, the pink where the river's brought the rot up
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (19, 1), (28, 1), (28, 5), (25, 8), (21, 8)); G('a', (47, -1), (52, -1), (52, 5), (49, 9), (47, 6)); G('a', (37, 27), (46, 26), (47, 30), (42, 33), (37, 31)); G('a', (3, 35), (8, 35), (10, 37), (19, 38), (22, 37), (22, 43), (15, 42), (6, 40)); G('a', (13, 17), (18, 17), (19, 19), (12, 21)); G('a', (50, 15), (55, 19), (55, 27), (47, 28), (50, 24)); G('a', (22, 15), (30, 17), (24, 18), (18, 18))
G('p', (28, 37), (30, 37), (31, 41), (28, 41)); G('p', (49, 31), (55, 31), (56, 36), (50, 39), (49, 35)); G('p', (37, 53), (43, 60), (44, 65), (40, 63), (40, 57)); G('p', (7, 62), (12, 57), (12, 66), (8, 70)); G('p', (6, 69), (11, 69), (13, 73), (21, 74), (21, 78), (9, 77)); G('p', (35, 75), (37, 76), (37, 78), (35, 78))
G('p', (33, 80), (38, 80), (37, 85), (33, 86), (32, 83)); G('p', (24, 85), (28, 84), (29, 89), (29, 93), (25, 93)); G('p', (27, 79), (30, 79), (29, 82), (27, 83)); G('p', (40, 80), (46, 79), (45, 85), (46, 93), (39, 93), (39, 85)); G('p', (53, 66), (61, 64), (60, 69), (54, 70)); G('p', (35, 68), (42, 69), (42, 73), (39, 72))
COVER = d.text()
KEY = dict(p='tg_pink', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('basalt'), "0-91| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', ground=G4)
g = h.c != '#'
for i in range(3): edge(h, 9 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 7, 0), (7, 9, 0), (14, 12, 0), (22, 14, 0), (50, 16, 1), (57, 19, 1))])
for i in range(4): edge(h, 6 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 47, 0), (7, 45, 0), (18, 43, 0), (39, 45, -1), (46, 46, -1), (57, 43, 0))])
for i in range(2): edge(h, 2 - i, *[(max(0, x + s * i), y + i) for x, y, s in ((0, 84, 0), (9, 82, 0), (17, 80, 0), (24, 78, 0), (47, 80, 1), (56, 83, 1))])
up = Canvas(W, H, '.'); up.area('c', (47, 46), (64, 46), (64, 64), (46, 64), (46, 54)); up.area('e', (-1, 24), (9, 25), (13, 28), (13, 32), (11, 35), (-1, 35))
h.ht[(up.g == 'c') & (h.ht == 2)] = 4; h.ht[(up.g == 'e') & (h.ht == 6)] = 7                               # the chapel stands two steps up out of the wet, and the ledge that answers you one
s = Canvas(W, H, '3'); S = lambda k, *p: s.area(k, *p)                                                 # how many lines the rock goes up behind you, where it isn't three
S('1', (9, 17), (17, 14), (24, 13), (18, 18), (13, 20), (9, 24)); S('2', (4, 16), (16, 11), (24, 11), (12, 20), (6, 27), (1, 28)); S('1', (52, 16), (59, 20), (59, 27), (52, 29)); S('2', (50, 13), (62, 19), (62, 33), (54, 30))
S('1', (38, 38), (50, 38), (48, 42), (39, 44)); S('2', (9, 38), (22, 39), (21, 43), (12, 42)); S('1', (2, 58), (12, 51), (17, 50), (9, 59), (5, 67), (2, 68)); S('1', (17, 76), (27, 76), (27, 80), (19, 81)); S('2', (43, 70), (56, 70), (52, 75), (44, 79))
S('5', (-1, -1), (15, -1), (13, 5), (-1, 7)); S('5', (55, -1), (65, -1), (65, 14), (58, 11)); S('5', (-1, 85), (12, 85), (19, 93), (-1, 93)); S('5', (51, 79), (65, 75), (65, 93), (54, 93)); S('4', (-1, 38), (6, 41), (12, 47), (4, 52), (-1, 53)); S('4', (50, 41), (59, 38), (65, 40), (65, 50), (54, 49))
far = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht += np.minimum(far, s.g.astype(int)); h.rocky |= ~g
h.settle(); h.ridges = True; h.wild[:] = False
h.flight(36, 14, 4, 3, 'basalt'); h.flight(31, 43, 4, 4, 'basalt'); h.flight(31, 78, 4, 2, 'basalt'); h.flight(51, 62, 3, 2, 'basalt'); h.flight(8, 34, 2, 1, 'basalt')
h.planks(21, 33, 28, 36, 'pier'); h.planks(31, 68, 34, 75, 'pier'); h.planks(11, 61, 30, 63, 'pier')
for n, x, y in (('pf_signpost', 28, 5), ('S_stal', 20, 5), ('S_stal', 21, 6), ('S_stal', 22, 7), ('S_stal', 23, 8), ('S_stal', 26, 9), ('S_stal', 27, 9), ('S_stal', 28, 9), ('S_stal', 29, 9), ('S_stal', 31, 10), ('S_stal', 32, 10), ('S_stal', 39, 8), ('S_stal', 40, 8), ('S_stal', 41, 7), ('S_stal', 48, 8), ('S_stal', 49, 7), ('S_stal', 50, 5),                     # the teeth
                ('wr_firering', 28, 12), ('pf_logbench', 27, 11), ('wr_sacks', 26, 12),                                                                                        # the miner's fire
                ('hb_boat2', 43, 20), ('hb_bollard1', 41, 21), ('cv_lamp_on', 35, 12), ('cv_lamp_on', 41, 18), ('cv_lamp_on', 20, 31), ('cv_lamp_on', 29, 32),
                ('cr_purple_t', 10, 32), ('cr_purple_c', 11, 33), ('cr_purple_e', 5, 30), ('cr_purple_c', 6, 32),
                ('hb_posts3', 23, 40), ('hb_posts3', 25, 40), ('hb_boat1', 23, 38), ('hb_boxes', 28, 40), ('hb_crates4', 35, 39), ('hb_barrel2', 27, 40), ('cv_lamp_on', 35, 41), ('cv_lamp_on', 30, 41),          # the toll
                ('cv_drift', 13, 65), ('cv_drift', 15, 67), ('hb_barrel2', 14, 59), ('cv_lamp_on', 11, 59), ('cv_lamp_on', 30, 59), ('wr_tripod', 23, 71), ('wr_sacks', 21, 74), ('pf_signpost', 28, 86), ('cv_lamp_on', 35, 66), ('cv_lamp_on', 30, 76), ('cv_lamp_on', 35, 76),
                ('hb_boat3', 51, 54), ('mn_dt_nw', 51, 56), ('mn_dt_n', 52, 56), ('mn_dt_ne', 53, 56), ('mn_dt_sw', 51, 57), ('mn_dt_s', 52, 57), ('mn_dt_se', 53, 57), ('mn_dt_cand', 52, 56), ('pf_logbench', 49, 59), ('pf_logbench', 54, 59), ('pf_logbench', 49, 61), ('pf_logbench', 54, 61), ('cv_lamp_on', 47, 65),
                ('x_boulder_basalt', 33, 17), ('x_boulder_basalt', 27, 48), ('x_boulder_basalt', 51, 17), ('x_boulder_basalt', 44, 34), ('cv_walllamp', 50, 51), ('cv_walllamp', 54, 51), ('cv_banner', 52, 50), ('cv_shelf', 40, 15), ('cv_shelf', 48, 16), ('cv_shelf', 21, 44), ('cv_shelf', 28, 45), ('cv_shelf', 29, 44), ('cv_shelf', 44, 78), ('cv_shelf', 13, 19), ('cv_shelf', 18, 20), ('x_boulder_basalt', 22, 65), ('x_boulder_basalt', 57, 67), ('x_boulder_basalt', 39, 88)): h.put(n, x, y)
L = h.life
L('GOLBAT', 38, 4, 'flies', [(44, 6), (47, 11), (44, 18), (37, 13), (33, 5)], why="out over the river and back through the teeth, after whatever the lamps bring in")
L('ZUBAT', 24, 9, 'sleeps', why='hung up for the day between two teeth'); L('ZUBAT', 33, 11, 'sleeps', why='the same, on the other side of the road')
L('WOOPER_1', 14, 22, 'swims', [(15, 22), (15, 21), (14, 22)], why="one of the Clodsire's young, in the pool its mother won't fit in"); L('WOOPER_1', 15, 30, 'grazes', why="the other one, which won't sit still"); 
L('NOIBAT', 8, 31, face='right', why='listening to the crystal: it says everything twice'); L('NOIBAT', 9, 28, face='down', why='waiting for its own squeak to come back')
L('TOXICROAK', 28, 39, face='left', why="the broker's other half: nobody lifts the rope till it nods"); L('CROAGUNK', 30, 36, 'walks', [(30, 37), (30, 38), (31, 38), (32, 37), (32, 36), (31, 36)], why='up and down in front of the crates, being a guard')
L('WHISCASH', 24, 58, 'swims', [(20, 57), (17, 60), (19, 58), (25, 56)], why='the biggest thing in the lake, going round it'); L('BARBOACH', 21, 66, 'swims', [(24, 67), (26, 65), (23, 65)], why="keeping under the pier, out of the Whiscash's way")
L('GRIMER', 10, 70, 'grazes', why='came up the river after the sweet smell and is eating it'); L('GRIMER', 12, 74, face='left', why='the same smell, a better patch')
L('GREAVARD', 51, 61, 'sleeps', why='still waiting for a boat'); L('LITWICK', 56, 58, face='left', why='sitting in with the candles')
L('STUNKY', 28, 82, 'bolts', why='down here nobody notices it'); L('STUNKY', 29, 84, 'bolts', why='with the first one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
