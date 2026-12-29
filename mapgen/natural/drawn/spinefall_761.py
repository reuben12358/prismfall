"""Spinefall Gorge (761).  The idea: the river comes down a backbone, and a backbone's got a curve in it.  The joints break the water every few paces all the way round the bend, the ribs
stand up either side, and where it goes over a step it drops.  The nest's on the dry stone between the two arms of the first fall.  0 the bottom, 4 the middle, 8 the top.
Everything that lives here is after what the river brings or what the ground gives up: fish going the wrong way, bones, warm stone.
Small places: the pool under the second fall, where the Basculin go up and an Ursaring waits for the ones that don't; Maren's dig, with the bones laid out in the order they came up in and one short;
the shelf two big ones are arguing over; the sand by the west road that a Flygon came out of, and more will."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 90, '#')
# ---- the top: the ledge the road comes in on, and the far bank
d.area('.', (31, 0), (42, 0), (43, 5), (38, 10), (34, 17), (24, 17), (18, 20), (10, 20), (11, 14), (18, 9), (21, 2), (28, 1))
d.area('.', (41, 17), (45, 12), (53, 7), (59, 9), (60, 21), (50, 21))
# ---- the middle, west shelf and east, and the way between
d.area('.', (9, 20), (20, 20), (26, 23), (27, 30), (24, 37), (23, 49), (14, 50), (8, 49), (4, 47), (4, 40), (8, 36), (5, 32), (7, 24))
d.area('.', (28, 21), (44, 21), (45, 30), (42, 35), (36, 38), (27, 29)); d.area('.', (42, 21), (60, 20), (61, 29), (66, 35), (68, 46), (66, 53), (56, 51), (48, 50), (38, 49), (30, 49), (28, 44), (36, 38), (43, 33), (44, 27))
# ---- the bottom
d.area('.', (20, 49), (30, 49), (33, 55), (34, 62), (38, 68), (38, 74), (42, 80), (45, 90), (20, 90), (16, 83), (8, 80), (0, 80), (0, 72), (11, 72), (19, 69), (21, 60))
d.area('.', (46, 62), (52, 62), (54, 68), (56, 74), (52, 78), (48, 73))
# ---- the river
d.run('~', 5, (64, -3), (56, 4), (47, 9), (40, 15), (36, 18), off='')
d.area('~', (26, 16), (43, 16), (43, 25), (40, 29), (36, 31), (30, 30), (26, 27)); d.area('.', (31, 21), (37, 21), (39, 24), (38, 27), (35, 28), (32, 28), (30, 26), (30, 23))      # it parts round the nest
d.run('~', 6, (34, 30), (32, 35), (27, 40), (26, 45), (31, 50), (37, 54), (41, 60), (42, 66), (44, 72), (50, 80), (56, 86), (58, 95))
d.area('~', (38, 57), (46, 58), (47, 66), (43, 72), (38, 66))
# ---- the road
d.run('_', 3, (36, -3), (36, 4), (31, 8), (24, 11), (18, 14), (15, 17), (15, 25), (17, 33), (17, 41), (20, 45), (22, 46), (36, 46), (46, 46), (52, 44), (59, 44), (59, 42), off='~')
d.run('_', 3, (22, 46), (22, 52), (24, 55), (25, 60), (24, 68), (18, 74), (8, 76), (-3, 76), off='~'); d.run('_', 2, (38, 6), (42, 9), (53, 9), (56, 12), (56, 28), (52, 36), (49, 44), off='~'); d.run('_', 2, (26, 68), (34, 70), (50, 70), off='~')
# ---- what lives on a cliff
d.area('a', (8, 23), (12, 22), (13, 25), (13, 28), (11, 31), (9, 33), (6, 33), (6, 28), on='.'); d.area('a', (20, 24), (26, 25), (26, 31), (23, 35), (21, 36), (21, 30), (19, 27), on='.'); d.area('a', (9, 37), (13, 37), (15, 41), (14, 45), (10, 47), (8, 44), on='.')
d.area('a', (47, 24), (51, 22), (54, 23), (54, 27), (51, 32), (47, 36), (42, 40), (38, 43), (35, 43), (40, 37), (45, 31), on='.'); d.area('a', (60, 32), (64, 34), (67, 41), (66, 46), (64, 45), (63, 39), on='.'); d.area('a', (57, 48), (64, 46), (67, 48), (65, 53), (60, 51), on='.')
d.area('a', (18, 11), (24, 3), (28, 3), (28, 5), (22, 9), on='.'); d.area('a', (26, 15), (30, 11), (34, 10), (34, 14), (32, 17), (26, 17), on='.'); d.area('a', (49, 12), (54, 10), (54, 13), (50, 16), (47, 15), on='.'); d.area('a', (59, 20), (61, 20), (62, 29), (59, 29), (58, 25), on='.')
d.area('a', (28, 57), (31, 57), (34, 62), (37, 67), (33, 67), (29, 62), on='.'); d.area('a', (29, 77), (35, 73), (41, 79), (43, 88), (36, 88), (34, 83), (28, 81), on='.'); d.area('a', (10, 79), (14, 79), (22, 80), (25, 84), (21, 88), (15, 83), on='.')
d.area('_', (21, 45), (24, 45), (24, 49), (21, 49))
COVER = d.text()
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(72, 90, 60, rock('bone'), "0-89| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
land = ND.binary_closing(np.pad(h.c != '#', 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]
for k, (a, b, c, e, f) in enumerate(((16, 17, 17, 16, 13), (17, 18, 18, 17, 14), (20, 19, 19, 18, 17), (21, 20, 20, 19, 18))): edge(h, 8 - k, (0, a), (9 - k, b - 0), (26, c), (45 + k, e), (59 + k, f))
for k, (a, b, c, e, f) in enumerate(((46, 48, 48, 51, 53), (48, 49, 49, 52, 54), (51, 50, 50, 54, 57), (52, 51, 51, 55, 58))): edge(h, 4 - k, (0, a), (11 - k, b), (43 + k, e), (57 + k, f))
h.settle(); far = ND.distance_transform_cdt(~np.pad(land, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(far, 5); h.ridges = True; h.settle(); h.wild = (far >= 5)
h.flight(14, 17, 3, 4, 'bone'); h.flight(55, 16, 2, 4, 'bone'); h.flight(21, 48, 3, 4, 'bone')
h.planks(43, 8, 52, 9, 'pier'); h.planks(24, 45, 33, 47, 'pier'); h.planks(37, 69, 48, 71, 'pier'); h.planks(24, 25, 30, 26, 'pier')
for b, n, pts in ((4, 2, ((43, 38), (46, 37), (48, 39), (46, 43), (42, 42))), (0, 2, ((14, 78), (18, 77), (21, 79), (19, 81), (15, 81))), (4, 2, ((9, 33), (12, 31), (15, 33), (14, 36), (10, 36))), (0, 2, ((27, 71), (32, 72), (33, 75), (28, 76), (26, 74)))):
    q = mass(h, b, n, *pts); h.cleared |= q
m = mass(h, 4, 3, (55, 34), (64, 34), (64, 40), (55, 40)); h.wild &= ~m; h.settle()
h.put('pf_minemouth', 58, 37); h.raws += [(1, 59, 39, 22778), (2, 59, 39, 0)]
# the backbone, joint by joint, and a pair of ribs to each
for x, y in ((50, 4), (47, 6), (45, 10), (41, 13), (34, 31), (32, 34), (30, 37), (28, 40), (26, 43), (33, 53), (36, 55), (39, 58), (41, 61), (42, 64), (42, 67), (44, 73), (46, 76), (48, 79), (50, 82), (52, 85)): h.put('x_boulder_salt', x, y)
for x, y in ((47, 3), (54, 5), (43, 10), (49, 11), (38, 13), (45, 14), (30, 31), (38, 32), (28, 34), (36, 35), (26, 37), (34, 39), (24, 40), (32, 42), (36, 58), (43, 57), (38, 61), (45, 60), (38, 65), (46, 63), (42, 76), (48, 74), (44, 80), (51, 77), (46, 83), (53, 81), (48, 87), (56, 84)): h.put('pf_whalebone', x, y)
# ---- the nest: what they've lined it with, and what they've eaten
for x, y in ((31, 23), (31, 24), (32, 24), (36, 24), (37, 24), (37, 23)): h.tile('tg_straw', (x, y))
h.tile('cv_nest', (33, 24), (35, 24)); h.tile('wr_bones0', (34, 23)); h.tile('wr_bones1', (32, 23))
# ---- Maren's dig: the tent, the tripod over the hole, and a skeleton laid out in rows on the ground
for n, x, y in (('wr_tent_bone', 51, 63), ('wr_tripod', 50, 71), ('hb_boxes', 54, 69), ('hb_barrel2', 50, 65), ('wr_firering', 48, 66)): h.put(n, x, y)
for t, x, y in (('wr_bones1', 51, 73), ('wr_bones0', 52, 73), ('wr_bones0', 53, 73), ('wr_bones0', 54, 73), ('wr_bones0', 52, 75), ('wr_bones0', 53, 75), ('wr_bones0', 55, 75)): h.tile(t, (x, y))
# ---- the engineer's end of the bridge
for n, x, y in (('hb_crates4', 11, 46), ('hb_barrel', 14, 44)): h.put(n, x, y)
h.tile('hb_rope', (19, 46), (18, 46))
# ---- the mouth of the Hollow, and what's grown out of it
for n, x, y in (('fw_brazier', 56, 38), ('fw_brazier', 62, 38), ('cr_purple_t', 63, 40), ('cr_purple_e', 64, 39), ('cr_blue_c', 63, 42), ('cr_purple_c', 54, 40)): h.put(n, x, y)
# ---- a light at the head of each stair, for whoever comes up late
for n, x, y in (('fw_brazier', 18, 15), ('fw_brazier', 54, 14), ('fw_brazier', 26, 53), ('pf_signpost', 32, 5), ('pf_signpost', 56, 44), ('pf_signpost', 6, 73)): h.put(n, x, y)
# ---- dead wood, in the corners the river's thrown it into
for x, y in ((9, 20), (22, 20), (24, 21), (44, 20), (60, 30), (12, 42), (63, 48), (28, 0), (11, 14), (20, 81), (22, 83), (36, 81)): h.put('x_dead_bone', x, y)
for n, x, y in (('x_boulder_salt', 44, 16), ('x_boulder_salt', 4, 43), ('x_boulder_salt', 65, 44), ('x_boulder_salt', 19, 57), ('x_boulder_salt', 18, 51)): h.put(n, x, y)
h.tile('wr_bones1', (26, 6)); h.tile('wr_bones0', (62, 50), (31, 79))
# ---- who lives here
h.life('URSARING', 29, 54, 'stands', face='right', why='waits under the fall for the ones that miss')
h.life('TEDDIURSA', 27, 55, 'stands', face='right', why='being shown how; has caught nothing')
h.life('BASCULIN', 35, 57, 'swims', path=[(35, 53)], face='up', why='trying to get up the fall')
h.life('BASCULIN', 31, 54, 'swims', path=[(31, 53), (32, 53)], face='up', why='trying again')
h.life('BASCULIN', 38, 55, 'swims', path=[(38, 53), (36, 53)], face='up', why='looking for a way round')
h.life('SANDSLASH', 51, 71, 'stands', face='left', why='does the digging for Maren, and is better at it than the students were')
h.life('CUBONE', 54, 75, 'bolts', face='left', why='takes one bone every night; Maren leaves out one it can have')
h.life('MAROWAK', 34, 71, 'stands', face='right', why='waits at the near end of the bridge for the little one to come back')
h.life('VIBRAVA', 13, 40, 'stands', face='right', why="stays close to the big one on the road, which was this small last spring")
h.life('TRAPINCH', 11, 36, 'sleeps', why='at the bottom of its own pit')
h.life('RHYDON', 48, 22, 'stands', face='right', why='has slept on this shelf for years, and is saying so')
h.life('DONPHAN', 53, 22, 'stands', face='left', why='has slept on it since Tuesday')
h.life('KLAWF', 18, 22, 'walks', path=[(21, 22)], face='left', why='goes sideways along the foot of the cliff, waiting for something to look the other way')
h.life('CARBINK', 63, 43, 'sleeps', why='came out with the crystals and thinks it is one')
h.life('GURDURR', 17, 45, 'stands', face='right', why="holds the engineer's beam until he's made up his mind")
h.life('HIPPOWDON', 24, 78, 'sleeps', face='left', why='across the warm ground by the west road; it was here before the road')
h.life('HIPPOPOTAS', 25, 80, 'sleeps', face='left', why='asleep because the big one is')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
