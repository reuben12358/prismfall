"""The Downflame Road (790).  The idea: it's a road at night, so what there is is what's lit.  Candle-posts all the way from Gravenmoor's gate to the moor, on the outside of every bend; it goes
down off the hill, out over a black mere on planks so every flame burns twice, and up again.  The hospice is on the island hill in the middle.  0 the mere, 3 the road's ends, 6 the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(84, 56, '#'); R = lambda *p: d.area('.', *p)
# ---- in from Gravenmoor
R((11, -2), (20, -2), (25, 2), (26, 8), (24, 14), (27, 19), (22, 23), (10, 22), (4, 19), (4, 11), (10, 7))
# ---- the hospice's hill
R((34, 5), (40, 2), (52, 4), (58, 8), (56, 13), (50, 18), (38, 18), (33, 13)); R((37, 18), (48, 18), (49, 28), (36, 28))
# ---- the low road, round the mere
R((6, 28), (12, 25), (24, 26), (34, 29), (48, 28), (60, 28), (72, 34), (74, 40), (66, 43), (54, 42), (50, 50), (40, 52), (30, 51), (30, 44), (24, 41), (12, 40), (5, 36))
# ---- the moor gate
R((60, 12), (68, 9), (76, 11), (80, 18), (84, 22), (84, 32), (74, 33), (62, 32), (59, 24))
# ---- the mere: one water, and the road goes over the narrow of it
d.area('~', (19, 34), (24, 33), (28, 31), (34, 31), (38, 34), (37, 38), (34, 40), (26, 41), (20, 38)); d.area('~', (48, 33), (55, 31), (62, 33), (65, 37), (61, 41), (54, 41), (48, 39)); R((38, 26), (47, 26), (47, 44), (38, 44))
R((70, 27), (85, 27), (85, 33), (70, 33))
# ---- the road
d.run('_', 4, (14, -3), (14, 6), (17, 13), (15, 19), (13, 26), (13, 33), (18, 36), (30, 36), off='~'); d.run('_', 4, (40, 32), (42, 34), (46, 36), (60, 37), (67, 35), (69, 30), (72, 28), (86, 28), off='~'); d.run('_', 3, (42, 15), (41, 22), (42, 33), off='~'); d.run('_', 3, (42, 38), (43, 44), (42, 48), off='~'); d.run('_', 2, (16, 14), (10, 16), (9, 18), off='~'); d.run('_', 2, (72, 27), (71, 20), (72, 15), off='~')
# ---- what grows by candlelight
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (19, 0), (25, 2), (25, 8), (20, 9), (18, 4)); G('v', (5, 10), (11, 9), (13, 13), (6, 14)); G('b', (19, 14), (24, 15), (27, 19), (20, 21)); G('v', (4, 16), (7, 17), (9, 21), (5, 20))
G('v', (35, 6), (39, 3), (39, 9), (35, 12)); G('b', (50, 5), (58, 8), (55, 12), (50, 12)); G('v', (36, 20), (40, 20), (40, 27), (36, 27)); G('b', (44, 20), (48, 19), (48, 27), (44, 28))
G('b', (6, 28), (11, 27), (12, 34), (10, 38), (6, 35)); G('v', (17, 26), (28, 28), (34, 30), (24, 30), (18, 32)); G('b', (11, 38), (22, 40), (30, 43), (30, 45), (24, 41), (12, 40)); G('v', (31, 43), (39, 41), (40, 48), (34, 50), (31, 48)); G('b', (46, 42), (52, 42), (50, 49), (45, 50)); G('b', (50, 28), (62, 29), (65, 33), (56, 31), (48, 32)); G('v', (63, 39), (72, 36), (73, 40), (66, 42), (58, 42))
G('v', (60, 14), (68, 10), (69, 16), (62, 20)); G('b', (74, 13), (79, 17), (82, 22), (74, 24)); G('b', (60, 23), (69, 21), (69, 26), (63, 29)); G('v', (76, 31), (84, 31), (84, 32), (76, 32))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(84, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
for i, (a, b, c, e) in enumerate(((24, 22, 26, 32), (26, 23, 28, 33), (27, 24, 30, 34))): edge(h, 3 - i, (0, a), (9 - i, b), (30 + i, 25 + i), (56 + i, e))
mass(h, 3, 3, (29, -4), (62, -4), (62, 12), (58, 15), (55, 18), (49, 20), (36, 20), (33, 18), (30, 15), (28, 9))
mass(h, 3, 3, (-4, -4), (6, -4), (6, 3), (2, 6), (-4, 7)); mass(h, 3, 3, (70, -4), (88, -4), (88, 7), (78, 6)); mass(h, 0, 3, (58, 60), (62, 50), (74, 47), (88, 45), (88, 60)); mass(h, 0, 3, (-4, 60), (-4, 47), (10, 46), (20, 49), (24, 60))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(12, 22, 4, 3, 'night'); h.flight(40, 17, 3, 3, 'night'); h.flight(40, 25, 3, 3, 'night'); h.flight(67, 32, 4, 3, 'night'); h.planks(18, 35, 39, 37, 'pier'); h.planks(46, 35, 65, 37, 'pier')
h.house('gl_emblem', 40, 9); C = 'gl_lamp'
for x, y in ((12, 3), (20, 5), (13, 9), (19, 9), (20, 14), (12, 20), (18, 20), (10, 26), (17, 26), (10, 33), (17, 38), (24, 34), (24, 38), (30, 34), (30, 38), (36, 34), (36, 38), (47, 34), (47, 38), (53, 34), (53, 38), (59, 34), (59, 38), (66, 38), (71, 35), (65, 29), (72, 31), (76, 25), (80, 31), (80, 25), (70, 19), (38, 14), (45, 14), (38, 22), (44, 22), (38, 28), (44, 28), (41, 44), (45, 46), (39, 47)): h.put(C, x, y - 1)                    # the candles: the outside of every bend, and both sides of the planks
for n, x, y in (('pf_signpost', 18, 3), ('pf_signpost', 76, 25), ('pf_signpost', 37, 13), ('pf_shrine', 42, 47), ('pf_stonebench', 50, 14), ('pf_stonebench', 34, 13), ('mn_mirror', 54, 5), ('hb_boat1', 27, 32), ('hb_boat2', 54, 39), ('nt_log', 34, 45), ('nt_log', 70, 39), ('fw_brazier', 41, 47) if 0 else ('mn_statue', 35, 23),
                ('x_boulder_violet', 6, 12), ('x_boulder_violet', 23, 16), ('x_boulder_violet', 61, 16), ('x_boulder_violet', 78, 20), ('x_boulder_violet', 28, 29), ('x_boulder_violet', 58, 29), ('x_boulder_violet', 34, 49), ('x_boulder_violet', 7, 36), ('x_boulder_violet', 50, 45), ('L_stal', 23, 6), ('L_stal', 66, 13), ('L_stal', 52, 30), ('L_stal', 47, 23), ('L_stal', 9, 30), ('L_stal', 40, 33), ('L_stal', 63, 24)): h.put(n, x, y)
for x, y in ((21, 1), (24, 18), (5, 18), (51, 7), (36, 8), (62, 15), (76, 15), (9, 29), (33, 46), (50, 46), (69, 40), (62, 24)): h.tree('x_tree_night', x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
