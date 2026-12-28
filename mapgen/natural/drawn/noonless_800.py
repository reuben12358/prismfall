"""The Noonless Road (800).  The idea: everything's got the same shadow.  It's always late here, so every column, stone and post on the road lies six paces long across the ground, all pointing
the same way and all the same length; the water's the only thing that doesn't cast one.  There's one sundial that works.  0 the low road, 4 the down with the barrow in it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 56, '#'); R = lambda *p: d.area('.', *p)
# ---- the down
R((-1, 6), (8, 4), (18, 3), (28, 5), (33, 1), (39, 1), (42, 5), (52, 4), (62, 2), (72, 1), (80, 4), (82, 12), (78, 18), (84, 21), (88, 21), (88, 34), (74, 36), (64, 35), (62, 26), (60, 21), (48, 21), (36, 20), (24, 21), (18, 18), (8, 18), (-1, 17))
# ---- the low road
R((26, 23), (38, 24), (50, 23), (59, 24), (62, 32), (64, 38), (76, 38), (82, 42), (82, 49), (70, 50), (56, 50), (50, 46), (42, 44), (40, 49), (30, 50), (26, 44), (16, 41), (9, 39), (9, 32), (20, 30), (26, 28))
R((62, 23), (67, 23), (67, 36), (62, 36)); R((66, 36), (84, 36), (84, 42), (66, 42))
# ---- the water: a tarn up on the down, one fall, and away
d.area('~', (52, 8), (57, 6), (63, 8), (63, 13), (59, 16), (54, 15), (51, 12)); d.run('~', 3, (58, 14), (59, 20), (58, 27), (54, 32), (52, 38), (45, 41), (36, 40), (26, 41), (18, 45), (8, 48), (-3, 50), off='')
d.area('~', (30, 38), (38, 37), (45, 39), (44, 43), (34, 43), (29, 42))
# ---- the road
d.run('_', 4, (-3, 13), (10, 13), (20, 11), (32, 12), (42, 13), (48, 16), (53, 18), (54, 24), (48, 30), (42, 34), (30, 34), (20, 35), (13, 35), off='~'); d.run('_', 3, (36, 0), (36, 12), off='~'); d.run('_', 4, (49, 35), (60, 35), (66, 37), (70, 34), (72, 29), (80, 28), (91, 28), off='~') if False else None
d.run('_', 4, (46, 31), (54, 33), (62, 37), (73, 39), (73, 31), (77, 28), (91, 28), off='~'); d.run('_', 2, (72, 39), (72, 44), (76, 46), off='~'); d.run('_', 2, (66, 40), (58, 43), (54, 46), off='~'); d.run('_', 2, (62, 18), (68, 14), (72, 9), (72, 4), off='~') if False else None
# ---- what grows at that hour
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (0, 6), (9, 4), (12, 7), (6, 9), (0, 9)); G('b', (17, 4), (27, 5), (29, 8), (18, 8)); G('b', (0, 15), (10, 15), (17, 15), (22, 18), (18, 18), (8, 18), (0, 17)); G('v', (24, 15), (32, 15), (33, 19), (24, 20)); G('v', (40, 5), (50, 5), (50, 11), (44, 11), (39, 9)); G('b', (36, 16), (44, 16), (48, 20), (36, 20)) 
G('b', (64, 3), (72, 1), (79, 4), (80, 9), (74, 8), (66, 9)); G('v', (65, 12), (74, 12), (81, 13), (78, 18), (80, 22), (68, 24), (64, 18)); G('b', (76, 31), (88, 31), (88, 34), (75, 36)); G('v', (81, 22), (88, 22), (88, 25), (80, 25))
G('b', (27, 24), (38, 24), (46, 25), (46, 28), (36, 30), (28, 28)); G('v', (10, 32), (20, 31), (26, 31), (18, 33), (10, 34)); G('b', (9, 37), (24, 37), (28, 39), (26, 43), (16, 41), (9, 39)); G('v', (31, 45), (39, 44), (40, 49), (31, 50)); G('v', (57, 38), (65, 39), (60, 42), (54, 42)); G('b', (57, 45), (68, 44), (68, 49), (57, 50)); G('v', (74, 38), (80, 41), (82, 45), (76, 43)); G('b', (43, 42), (52, 42), (52, 46), (44, 45))
COVER = d.text()
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
WAIVE = {(36, 1)}                                                                                     # inside the barrow's mouth
h = Sketch(88, 56, 60, rock('night'), "0-55| 0", COVER, KEY, wood=['x_tree_night', 'x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=G4)
for i in range(4): edge(h, 4 - i, *[(max(0, x + (0 if x in (24, 40) else i if x > 60 else -i)), y + i) for x, y in ((0, 22), (10, 21), (24, 20), (40, 20), (66, 33))])
mass(h, 4, 3, (74, -4), (92, -4), (92, 17), (86, 16), (84, 8), (82, 2)); mass(h, 0, 3, (-4, 60), (-4, 53), (12, 52), (24, 54), (28, 60)); mass(h, 0, 3, (84, 60), (85, 48), (84, 42), (92, 40), (92, 60))
h.ridges = True; h.settle(); h.wet &= h.c == '~'
h.flight(52, 20, 4, 4, 'night'); h.flight(71, 33, 4, 4, 'night'); h.planks(50, 31, 57, 34, 'pier')
h.house('gl_shed', 47, 16) if 0 else None
M = K.STAMPS['pf_minemouth']; h.raws += [(1, 35 + i, j - 1, max(int(M['layers'][z][j][i]) for z in range(3))) for j in (1, 2) for i in range(3)]; h.raws += [(1, 36, 1, 22778)]
SHADE = K.P1('L_shadow')
def cast(n, x, y, long=6):
    """stand it up and lay its shadow down: six paces, always the same way"""
    h.put(n, x, y); S = K.STAMPS[n]
    for k in range(long):
        X_, Y_ = x + S['w'] + k, y + S['h'] - 1
        if X_ < 88 and h.ht[Y_, X_] % 4 == 0 and h.c[Y_, X_] in '._vb' and h.ht[Y_, X_] == h.ht[Y_, x]: h.raws.append((2, X_, Y_, SHADE))
for x, y in ((3, 9), (12, 8), (20, 8), (28, 8), (42, 9), (6, 14), (18, 13), (27, 14), (44, 18), (56, 25), (44, 24), (36, 30), (26, 31), (16, 31), (18, 36), (32, 35), (46, 34), (58, 32), (60, 40), (77, 40), (70, 45), (70, 25), (79, 24), (80, 31), (64, 13), (76, 9)): cast('nr_col', x, y)
for n, x, y in (('pf_signpost', 6, 10), ('pf_signpost', 32, 6), ('pf_signpost', 80, 25), ('pf_roadstone', 41, 33)): cast(n, x, y)
for n, x, y in (('fw_brazier', 34, 3), ('fw_brazier', 38, 3), ('fw_brazier', 50, 19), ('fw_brazier', 57, 24) if 0 else ('fw_brazier', 50, 23), ('fw_brazier', 70, 32), ('fw_brazier', 76, 32), ('pf_stonebench', 48, 13), ('mn_mirror', 70, 7), ('mn_mirror', 49, 6), ('hb_boat1', 36, 40), ('hb_boat2', 55, 10), ('nr_colfall', 26, 18), ('nr_colfall', 33, 47), ('nr_colfall', 72, 15), ('wr_bones1', 40, 27),
                ('x_boulder_violet', 66, 6), ('x_boulder_violet', 15, 5), ('x_boulder_violet', 48, 10), ('x_boulder_violet', 78, 16), ('x_boulder_violet', 28, 44), ('x_boulder_violet', 56, 46), ('x_boulder_violet', 80, 47), ('x_boulder_violet', 63, 30), ('x_boulder_violet', 23, 32), ('L_stal', 60, 26), ('L_stal', 45, 26), ('L_stal', 13, 37)): h.put(n, x, y)
for x, y in ((24, 6), (43, 7), (68, 18), (76, 5), (40, 26), (13, 39), (35, 46), (62, 47), (84, 32), (7, 7), (38, 18)): h.tree('x_tree_night', x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
