"""Hindmoor (781).  The idea: it's bald.  Everywhere else in Antumbra there's a tree or a wall to stand behind; here it's a mile of ash-coloured grass, black pools lying about in it like
dropped plates, and by every pool one upright stone, so that from any of them you can see two more behind you.  0 the staithe, 3 the moor, 6 the cottage's shelf.

Who lives here: the dead, the ones who look after them, and a flock.  You only see this moor properly over your shoulder, so everybody on it stands with their back to what they're watching.
The small places: the burying ground, with a Dusclops that counts it and a child's grave that a Banette keeps; the fold, where the shepherd's Wooloo have learnt not to ask about the dog; the
cottage you find by walking backwards, with the cat on the step; and the staithe, shut by decree, where a Lapras still comes in for its passengers."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(70, 64, '#'); R = lambda *p: d.area('.', *p)
R((-1, -1), (22, -1), (25, 5), (24, 12), (12, 14), (-1, 12)); R((-1, 16), (10, 17), (24, 15), (28, 6), (35, 3), (46, 5), (52, 3), (62, 3), (71, 6), (71, 34), (60, 35), (46, 34), (30, 35), (14, 34), (-1, 34))
R((26, 35), (38, 35), (50, 38), (52, 48), (54, 56), (46, 64), (36, 64), (34, 58), (20, 59), (14, 54), (22, 50), (8, 51), (-1, 50), (-1, 42), (14, 41), (22, 42)); 
# ---- the pools: plates, some of them chipped
P = lambda *p: d.area('~', *p)
P((49, 7), (54, 4), (58, 7), (59, 11), (56, 15), (52, 16), (48, 14), (47, 10)); P((52, 15), (57, 15), (56, 18), (53, 19)); P((40, 8), (41, 6), (44, 5), (46, 7), (45, 9), (42, 10)); P((24, 37), (31, 36), (38, 38), (42, 41), (40, 46), (32, 47), (25, 46), (22, 42)); P((45, 38), (49, 38), (51, 40), (49, 42), (46, 42), (44, 40))
P((-1, 53), (8, 51), (14, 54), (22, 56), (22, 60), (12, 63), (-1, 60)); P((18, 25), (24, 24), (28, 27), (26, 31), (20, 30)); P((4, 18), (8, 18), (10, 20), (8, 22), (5, 22), (3, 20)); P((60, 21), (65, 20), (67, 22), (65, 25), (61, 25), (59, 23)); P((29, 9), (31, 7), (33, 8), (33, 11), (30, 12)); P((45, 16), (47, 16), (47, 18), (45, 18))
# ---- the ways: the road over, the way up to the cottage, the way down to the staithe, and one along to the burying ground
d.run('_', 3, (-3, 30), (8, 30), (15, 27), (16, 21), (24, 19), (32, 20), (42, 19), (47, 23), (54, 28), (73, 28), off='~'); d.run('_', 2, (15, 21), (13, 14), (13, 10), off='~'); d.run('_', 2, (40, 20), (38, 26), (35, 32), (36, 38), (35, 44), (37, 50), (40, 56), (40, 67), off='~'); d.run('_', 2, (36, 47), (24, 47), (12, 47), (3, 46), off='~'); d.run('_', 2, (38, 52), (30, 54), (21, 54), off='~'); d.run('_', 2, (44, 20), (44, 17), off='~')
d.run('_', 2, (58, 27), (58, 22), (61, 18), (64, 17), (64, 7), off='~')
# ---- the grass, great sheets of it, and heather where the ground's higher
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (17, 14), (24, 14), (26, 17), (19, 18), (16, 17)); G('v', (55, 30), (62, 30), (66, 33), (58, 34), (54, 33)); G('v', (36, 12), (41, 11), (43, 15), (38, 17)); G('v', (0, 21), (3, 22), (6, 25), (0, 27)); G('v', (15, 0), (22, 0), (24, 6), (20, 8), (17, 5)); G('v', (45, 44), (51, 42), (52, 48), (48, 50))
G('b', (0, 16), (10, 17), (14, 18), (13, 24), (8, 26), (0, 27)); G('b', (18, 21), (30, 22), (37, 21), (36, 26), (33, 30), (28, 31), (29, 26), (24, 23), (17, 24)); G('b', (26, 12), (28, 6), (35, 5), (40, 5), (39, 11), (42, 16), (30, 18), (26, 18)); G('b', (46, 15), (50, 17), (57, 20), (57, 26), (52, 25), (47, 20)); G('b', (67, 7), (71, 8), (71, 18), (67, 19)); G('b', (67, 20), (71, 20), (71, 26), (66, 26))
G('b', (0, 32), (12, 32), (22, 32), (33, 33), (33, 35), (14, 34), (0, 34)); G('b', (40, 24), (47, 27), (51, 30), (41, 28), (38, 28)); G('b', (0, 42), (14, 41), (22, 43), (22, 45), (0, 45)); G('b', (0, 48), (22, 49), (34, 49), (35, 52), (24, 52), (8, 51), (0, 50)); G('b', (42, 43), (51, 41), (52, 48), (54, 56), (46, 61), (43, 55), (39, 49)); G('b', (24, 57), (37, 55), (38, 63), (34, 58)); G('b', (0, 0), (8, 0), (8, 5), (5, 11), (0, 11))
COVER = d.text()
KEY = dict(b='tg_ash', v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(70, 64, 60, rock('night'), "0-63| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
edge(h, 3, (0, 34), (12, 33), (42, 34), (57, 33), (63, 34)); edge(h, 2, (0, 35), (11, 34), (41, 35), (58, 34), (64, 35)); edge(h, 1, (0, 37), (10, 36), (29, 35), (40, 36), (59, 35), (65, 37))
for i in range(3): h.level(6 - i, (0, 6 + i, 11 + i), (7 + i, 18 + i, 12 + i), (19 + i, 25 + i, 11 + i))
h.ridges = True; h.settle(); h.wet &= h.ht % 3 == 0
h.flight(12, 12, 3, 3, 'night'); h.flight(34, 33, 3, 3, 'night'); h.planks(34, 37, 37, 47, 'pier'); h.planks(18, 53, 23, 56, 'pier')
# ---- a stone to a pool, and only one
for x, y in ((46, 9), (39, 7), (28, 10), (10, 21), (17, 27), (67, 22), (48, 43), (21, 40)): h.put('pf_roadstone', x, y)
# the border's a line of them, and there's a gap in it for the road
for y in (18, 21, 23, 31): h.put('pf_roadstone', 54, y)
for x, y in ((18, 17), (20, 17), (22, 17)): h.put('pf_roadstone', x, y)                                 # three in the heather, close enough for something small to look out between
for n, x, y in (('pf_signpost', 62, 25), ('pf_signpost', 6, 27), ('pf_signpost', 24, 51), ('fw_brazier', 33, 32), ('fw_brazier', 37, 32), ('fw_brazier', 11, 11), ('fw_brazier', 15, 11), ('pf_roadstone', 42, 17)): h.put(n, x, y)
# ---- the burying ground: three to a side of the walk, a wall to keep the moor out, and a load just up from the Dry Tide waiting at the gate
def grave(x, y, heart=False): h.tile(673 if heart else 672, (x, y)); h.tile(681 if heart else 680, (x, y + 1))
for x, y, q in ((61, 8, 0), (61, 11, 1), (66, 7, 0), (68, 7, 0), (66, 10, 1), (68, 10, 0), (66, 13, 0)): grave(x, y, q)
for n, x0, x1, y in (('nr_wall_m', 60, 62, 16), ('nr_wall_m', 65, 69, 16)): h.tile(n, *[(x, y) for x in range(x0, x1 + 1)])
h.tile('nr_wall_v', *[(69, y) for y in range(6, 16)]); h.put('nr_col', 62, 14); h.put('nr_col', 65, 14)
h.put('nr_ruin', 62, 4); h.put('wr_bonecart', 65, 18); h.tile('mn_soil', (62, 12)); h.tile('cv_tools', (60, 9))
grave(68, 13, True); h.tile('mn_rocking', (67, 14)); h.tile(4941, (68, 15), (67, 15)); h.tile('mn_petals', (66, 15))      # the small one, and what was left at it
h.tile(4941, (57, 31), (59, 32))
# ---- the fold: walled on three sides, and the cliff's the fourth
h.tile('nr_wall_m', *[(x, 29) for x in range(42, 50)]); h.tile('nr_wall_v', *[(42, 30), (50, 29), (50, 30), (50, 31), (50, 32), (50, 33)])
h.put('hb_barrel2', 48, 30); h.put('pf_hayrick', 48, 32)
# ---- the cottage: a well, a garden with a rail round it, washing, wood
h.house('sh_cot', 11, 8); h.rail(1, 2, 6, 8, gaps=[(6, 7)])
for x, y in ((2, 4), (4, 4), (2, 6), (4, 6)): h.put('mn_trough_l', x, y); h.put('mn_trough_r', x + 1, y)
for n, x, y in (('pf_well', 18, 6), ('hb_washline', 16, 3), ('nt_log', 16, 8), ('hb_barrel2', 16, 5)): h.put(n, x, y)
# ---- the staithe
h.house('gl_shed', 28, 53)
for n, x, y in (('pf_lantern', 18, 52), ('pf_barricade', 20, 56), ('hb_boat1', 15, 56), ('pf_p_net', 31, 55), ('hb_barrel2', 31, 51), ('hb_crates4', 24, 56)): h.put(n, x, y)
for n, x, y in (('fw_brazier', 33, 47), ('fw_brazier', 38, 47), ('x_boulder_slate', 41, 45), ('x_boulder_slate', 22, 29), ('x_boulder_slate', 58, 4), ('x_boulder_slate', 24, 47), ('x_boulder_slate', 51, 35)): h.put(n, x, y)
# ---- who's here, with their backs to it
h.life('DUSCLOPS', 64, 14, 'walks', [(64, 7), (63, 7), (63, 14)], why='counts the graves up one side and down the other, and it never comes out the same')
h.life('BANETTE', 67, 13, 'stands', face='up', why='was that child\'s doll'); h.life('HONCHKROW', 61, 15, 'stands', face='up', why='comes to the funerals')
h.life('SNEASEL', 60, 10, 'bolts', face='up', why='after what people leave on the graves')
F_ = 'one of the flock'
h.life('WOOLOO', 45, 31, 'grazes', why=F_); h.life('WOOLOO', 47, 31, 'stands', face='up', why=F_); h.life('WOOLOO', 44, 32, 'sleeps', why=F_); h.life('WOOLOO', 46, 27, 'grazes', why='the one that\'s always on the wrong side of the wall')
h.life('MIGHTYENA', 40, 30, 'stands', face='up', why='the shepherd\'s dog. It has never touched one. They have never asked')
h.life('LIEPARD', 13, 9, 'sleeps', why='on the step, where the warm comes out under the door')
h.life('LAPRAS', 12, 55, 'swims', [(5, 57), (9, 59)], why='comes in for its passengers at the usual time; nobody has told it the slip is shut')
h.life('LINOONE_1', 9, 46, 'walks', [(20, 46)], why='has found the only straight half-mile on the moor')
h.life('MISDREAVUS', 49, 5, 'flies', [(57, 8), (53, 17), (47, 12)], why='looking at itself in the big pool, which shows it from behind'); h.life('MISDREAVUS', 27, 31, 'flies', [(20, 28), (24, 23), (30, 26)], why='the same, at the next one')
h.life('GOURGEIST', 31, 28, 'stands', face='up', why='in the long grass, humming')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
