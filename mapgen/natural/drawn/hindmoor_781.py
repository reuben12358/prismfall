"""Hindmoor (781).  The idea: it's bald.  Everywhere else in Antumbra there's a tree or a wall to stand behind; here it's a mile of ash-coloured grass, black pools lying about in it like
dropped plates, and by every pool one upright stone, so that from any of them you can see two more behind you.  0 the staithe, 3 the moor, 6 the cottage's shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(70, 64, '#'); R = lambda *p: d.area('.', *p)
R((-1, -1), (22, -1), (25, 5), (24, 12), (12, 14), (-1, 12)); R((-1, 16), (10, 17), (24, 15), (28, 6), (35, 3), (46, 5), (52, 3), (62, 3), (71, 9), (71, 34), (60, 35), (46, 34), (30, 35), (14, 34), (-1, 34))
R((26, 35), (38, 35), (50, 38), (52, 48), (54, 56), (46, 64), (36, 64), (34, 58), (20, 59), (14, 54), (22, 50), (8, 51), (-1, 50), (-1, 42), (14, 41), (22, 42)); 
# ---- the pools: plates, some of them chipped
P = lambda *p: d.area('~', *p)
P((49, 7), (54, 4), (58, 7), (59, 11), (56, 15), (52, 16), (48, 14), (47, 10)); P((52, 15), (57, 15), (57, 19), (53, 19)); P((41, 6), (45, 6), (45, 9), (41, 9)); P((24, 37), (31, 36), (38, 38), (42, 41), (40, 46), (32, 47), (25, 46), (22, 42)); P((43, 36), (47, 36), (48, 39), (45, 41), (43, 39))
P((-1, 53), (8, 51), (14, 54), (22, 56), (22, 60), (12, 63), (-1, 60)); P((18, 25), (24, 24), (28, 27), (26, 31), (20, 30)); P((4, 18), (8, 18), (9, 21), (5, 22)); P((60, 21), (65, 20), (66, 24), (61, 25)) ; P((30, 8), (33, 8), (33, 11), (30, 11))
# ---- the ways
d.run('_', 3, (-3, 30), (8, 30), (15, 27), (16, 21), (24, 19), (32, 20), (42, 19), (47, 23), (54, 28), (73, 28), off='~'); d.run('_', 2, (15, 21), (13, 14), (12, 9), off='~'); d.run('_', 2, (40, 20), (38, 26), (35, 32), (36, 38), (35, 44), (37, 50), (40, 56), (40, 67), off='~'); d.run('_', 2, (36, 47), (24, 47), (12, 47), (3, 46), off='~'); d.run('_', 2, (38, 52), (30, 54), (21, 54), off='~'); d.run('_', 2, (44, 20), (44, 14), off='~')
# ---- the grass, great sheets of it
G = lambda *p: d.area('b', *p, on='.')
G((0, 16), (10, 17), (14, 18), (12, 25), (0, 27)); G((18, 21), (30, 22), (36, 22), (34, 28), (28, 30), (28, 25), (18, 23)); G((25, 13), (30, 6), (40, 5), (40, 12), (42, 16), (30, 18), (18, 18)); G((46, 14), (50, 17), (58, 20), (60, 26), (52, 25), (46, 20)); G((60, 6), (71, 9), (71, 20), (62, 19), (60, 14))
G((0, 32), (12, 32), (22, 32), (33, 33), (33, 35), (14, 34), (0, 34)); G((40, 24), (48, 27), (54, 31), (71, 31), (71, 34), (60, 35), (46, 34), (38, 33), (38, 28)); G((0, 42), (14, 41), (22, 43), (22, 45), (0, 45)); G((0, 48), (22, 49), (34, 49), (35, 52), (24, 52), (8, 51), (0, 50)); G((42, 42), (51, 41), (52, 48), (54, 56), (46, 61), (43, 55), (39, 49)); G((22, 56), (37, 55), (38, 63), (34, 58)); G((0, 0), (10, 0), (10, 6), (6, 12), (0, 12)); G((15, 0), (22, 0), (24, 7), (18, 11), (16, 6))
COVER = d.text()
KEY = dict(b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(70, 64, 60, rock('night'), "0-63| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
edge(h, 3, (0, 34), (12, 33), (27, 33), (46, 33), (60, 34)); edge(h, 2, (0, 35), (11, 34), (28, 34), (47, 34), (61, 35)); edge(h, 1, (0, 37), (10, 36), (29, 35), (48, 35), (62, 37))
for i in range(3): h.level(6 - i, (0, 19 + i, 12 + i), (20 + i, 25 + i, 11 + i))
h.ridges = True; h.settle(); h.wet &= h.ht % 3 == 0
h.flight(12, 12, 3, 3, 'night'); h.flight(34, 33, 3, 3, 'night'); h.planks(34, 37, 37, 47, 'pier'); h.planks(18, 53, 23, 56, 'pier')
h.house('sh_cot', 11, 8); h.house('gl_shed', 28, 53)
for x, y in ((46, 9), (60, 9), (28, 28), (17, 26), (43, 44), (12, 49), (24, 59), (39, 8), (55, 21), (28, 12), (10, 20), (40, 23), (59, 24), (49, 39), (4, 46), (42, 58), (23, 42)): h.put('pf_roadstone', x, y)                            # a stone to a pool
for n, x, y in (('pf_signpost', 62, 25), ('pf_signpost', 6, 27), ('pf_signpost', 24, 51), ('fw_stone', 53, 24), ('fw_stone', 54, 32), ('fw_brazier', 56, 24), ('fw_brazier', 56, 31), ('pf_shrine', 45, 15), ('hb_boat1', 12, 57), ('hb_boat2', 28, 41), ('hb_crates4', 16, 52), ('hb_barrel2', 32, 52), ('nr_colfall', 5, 32), ('nt_log', 20, 19), ('L_stal', 38, 19), ('L_stal', 62, 32), ('L_stal', 9, 25), ('L_stal', 32, 12), ('L_stal', 48, 45),
                ('x_boulder_slate', 2, 8), ('x_boulder_slate', 39, 16), ('x_boulder_slate', 65, 12), ('x_boulder_slate', 21, 23), ('x_boulder_slate', 46, 50), ('x_boulder_slate', 2, 44), ('x_boulder_slate', 38, 30), ('x_boulder_slate', 58, 16), ('x_boulder_slate', 31, 47), ('fw_brazier', 26, 55), ('fw_brazier', 32, 46), ('fw_brazier', 39, 46), ('fw_brazier', 33, 32), ('fw_brazier', 38, 32), ('fw_brazier', 11, 12), ('fw_brazier', 16, 11)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
