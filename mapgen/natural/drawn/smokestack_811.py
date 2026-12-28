"""The Smokestack Parade (811).  The idea: it's a street front with no street behind it.  Nine chimneys on a built terrace, a works behind each, all facing you, and a processional road under them as
straight as a ruler, with three clocks to walk past.  Everything the works throw away goes the other way: one race of slag, corner to corner behind the parade's back, that nobody drew with a
ruler, and the road out has to cross it on a grating.  The ninth chimney's off at the end by itself and there's no works there.  0 the parade, 4 the terrace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(120, 64, '#'); R = lambda *p: d.area('.', *p)
# ---- the terrace
R((7, 8), (8, 3), (13, 1), (18, 3), (20, 7), (30, 8), (46, 8), (52, 6), (53, 2), (57, 2), (59, 7), (72, 8), (90, 8), (98, 7), (102, 3), (110, 2), (117, 5), (117, 13), (113, 19), (104, 22), (76, 23), (72, 21), (47, 21), (42, 23), (8, 23), (6, 16))
# ---- the parade
R((-1, 27), (6, 25), (40, 26), (50, 24), (70, 24), (80, 26), (104, 25), (112, 24), (117, 28), (117, 34), (112, 38), (106, 41), (96, 45), (84, 47), (76, 46), (64, 44), (54, 43), (44, 46), (34, 48), (22, 46), (12, 50), (4, 48), (4, 41), (8, 36), (-1, 35))
# ---- the way out
R((48, 48), (56, 45), (66, 46), (74, 49), (76, 53), (72, 58), (71, 62), (66, 63), (66, 65), (55, 65), (54, 60), (50, 57), (46, 52))
# ---- the slag race
d.run('~', 4, (122, 40), (112, 42), (104, 46), (92, 49), (80, 47), (70, 44), (58, 45), (48, 47), (40, 51), (28, 49), (18, 52), (8, 57), (-3, 58), off='')
# ---- the roads
d.run('_', 4, (-3, 32), (116, 32), off='~'); d.run('_', 4, (20, 32), (20, 18), off='~'); d.run('_', 4, (58, 18), (58, 32), off='~'); d.run('_', 4, (96, 32), (96, 18), off='~'); d.run('_', 3, (10, 18), (104, 18), (108, 15), (108, 11), off='~'); d.run('_', 5, (60, 32), (60, 48), (60, 66), off='~')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (8, 4), (13, 2), (17, 4), (16, 8), (9, 8)); G('b', (102, 4), (110, 3), (116, 6), (116, 12), (110, 18), (111, 10), (104, 8)); G('r', (98, 8), (105, 9), (105, 14), (99, 15))
G('r', (0, 27), (8, 26), (17, 26), (17, 29), (0, 29)); G('b', (25, 26), (42, 26), (48, 25), (54, 26), (54, 29), (26, 29)); G('r', (63, 24), (72, 25), (80, 27), (91, 27), (91, 29), (63, 29)); G('b', (99, 26), (110, 25), (116, 28), (115, 30), (99, 29))
G('r', (9, 37), (22, 35), (28, 37), (24, 42), (12, 45), (5, 44)); G('b', (28, 40), (40, 37), (46, 39), (44, 44), (34, 46), (26, 44)); G('r', (68, 36), (82, 35), (88, 37), (84, 41), (72, 42), (66, 40)); G('b', (88, 40), (98, 36), (112, 35), (106, 40), (96, 43), (86, 45)); G('b', (48, 49), (54, 48), (55, 54), (50, 56), (47, 52)); G('r', (64, 49), (72, 50), (74, 53), (68, 57), (65, 57))
COVER = d.text()
KEY = dict(r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(120, 64, 61, rock('grey'), "0-63| 0", COVER, KEY, wood=['x_pine_ash', 'x_dead_char', 'x_pine_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='grey', shade='e', hedge='ash', ground=G4)
E = ((0, 23), (7, 22), (42, 22), (46, 20), (72, 20), (76, 22), (104, 22), (108, 20), (115, 18))
for i in range(4): edge(h, 4 - i, *[(x + (0 if x in (0, 7, 42, 104) else i if x in (76,) else -i if x == 46 else 0), y + i) for x, y in E])
mass(h, 4, 3, (-4, -4), (6, -4), (5, 4), (3, 12), (4, 19), (-4, 21)); mass(h, 4, 3, (100, -4), (124, -4), (124, 16), (119, 14), (120, 4), (112, 0)); mass(h, 0, 3, (-4, 68), (-4, 61), (8, 61), (20, 56), (30, 55), (38, 60), (40, 68)); mass(h, 0, 3, (84, 68), (88, 58), (98, 53), (110, 49), (124, 46), (124, 68))
h.wild &= (h.ht % 4 == 0) | (h.ht == 7) | (h.ht == 3); h.ridges = True; h.settle(); h.wet &= (h.c == '~') & (h.ht == 0)
for x, y in ((18, 22), (56, 20), (94, 22)): h.flight(x, y, 4, 4, 'grey')
grate(h, 57, 63, 42, 48)
W = ['th_ac', 'th_k', 'th_p', 'th_k', 'th_ac', 'th_k', 'th_p', 'th_k']; SM = K.STAMPS['fw_smoke_a']
for i, x in enumerate((12, 23, 34, 45, 56, 67, 78, 89, 108)):                                          # nine stacks; eight works
    if i < 8: h.put(W[i], x + 3 if i != 4 else x + 4, 16 - K.STAMPS[W[i]]['h'])
    mx, my = (x - 1 if i else 10), (11 if i < 8 else 6); h.put('lm_mast', mx, my)
    if i < 8: h.raws += [(2, mx + c, my - 3 + r, int(SM['layers'][z][r][c])) for r in range(SM['h']) for c in range(SM['w']) for z in range(3) if SM['layers'][z][r][c]]
for x in (24, 60, 93): h.put('lm_clock', x, 26)
for x in (6, 14, 30, 38, 46, 70, 78, 86, 102, 110): h.put('lm_bannerlamp', x, 27)
for x in (4, 12, 20, 28, 36, 44, 52, 68, 76, 84, 92, 100, 108): h.put('lm_arclamp', x, 33)
for n, x, y in (('pf_signpost', 8, 30), ('pf_signpost', 58, 30), ('pf_signpost', 57, 59), ('lm_news', 12, 15), ('lm_news', 55, 15), ('lm_statue', 53, 6), ('hb_barrel2', 31, 14), ('hb_boxes', 41, 13), ('hb_crates4', 71, 14), ('hb_barrel2', 82, 14), ('cv_cart', 52, 14), ('hb_boxes', 91, 14), ('cv_cart', 20, 9), ('hb_crates4', 45, 10), ('cv_cart', 88, 9), ('lm_shelter', 51, 49), ('lm_bench', 53, 52), ('hb_crates4', 26, 35), ('hb_crates4', 80, 34), ('lm_gen', 49, 27), ('lm_gen', 73, 27), ('lm_gen', 98, 26), ('hb_barrel2', 34, 28), ('cv_cart', 112, 28), ('gt_tower', 54, 56), ('gt_tower', 66, 56), ('lm_statue', 65, 38), ('lm_statue', 54, 38), ('hb_boxes', 14, 5), ('hb_crates4', 9, 8),
                ('hb_crane', 28, 36), ('cv_cart', 33, 39), ('cv_cart', 24, 44), ('hb_crane', 90, 36), ('cv_cart', 95, 39), ('lm_pylon', 10, 45), ('lm_pylon', 110, 34), ('lm_pylon', 74, 48), ('lm_pylon', 44, 42),
                ('lm_bannerlamp_w', 56, 38), ('lm_bannerlamp_w', 64, 38) if 0 else ('fw_brazier', 56, 40), ('fw_brazier', 64, 40), ('fw_brazier', 56, 48), ('fw_brazier', 64, 48), ('lm_bannerlamp_w', 56, 53), ('lm_bannerlamp_w', 64, 53), ('lm_bench', 30, 20), ('lm_bench', 84, 20), ('lm_bench', 48, 34), ('lm_bench', 70, 34),
                ('x_boulder_basalt', 50, 38), ('x_boulder_basalt', 113, 35), ('x_boulder_basalt', 3, 25), ('x_boulder_basalt', 67, 50), ('x_boulder_basalt', 101, 4), ('x_boulder_basalt', 24, 38), ('x_boulder_basalt', 14, 46), ('x_boulder_basalt', 40, 45), ('x_boulder_basalt', 86, 43), ('x_boulder_basalt', 72, 43), ('x_boulder_basalt', 101, 42), ('x_boulder_basalt', 112, 17), ('x_boulder_basalt', 43, 28), ('x_boulder_basalt', 6, 40), ('x_boulder_basalt', 49, 54)): h.put(n, x, y)
for x, y in ((16, 38), (9, 41), (36, 41), (22, 41), (70, 39), (82, 38), (98, 38), (106, 38), (112, 7), (104, 3), (100, 11), (52, 26), (69, 26), (105, 26), (9, 26), (71, 52), (50, 51), (31, 27), (41, 38), (76, 42), (115, 10)): h.tree('x_dead_char', x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
