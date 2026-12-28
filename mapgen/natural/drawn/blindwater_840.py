"""The Blindwater (840).  The idea: it's one black lake under a ceiling of roots, and nobody's ever seen the far side from the near one.  You go round it by the lamps.  The roots come down
the north wall and stand in the water like the legs of something, and the only dry ground out in the middle is where one of them broke.  0 the shore, 3 the dark."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*72
// ----- under the roots, and the way down to the Deep
10-18| 5 .*61
5-9| 31 .*12
// ----- the Throat's landing
18-31| 0 .*20
// ----- the west shore
32-47| 5 .*13
46-59| 6 .*20
// ----- Mothwell's dock
17-32| 52 .*20
// ----- under Lumen
46-56| 53 .*14
// ----- the lake
16-17| 24 ~*25
18-19| 17 ~*37
20-26| 15 ~*41
27-30| 16 ~*40
31-33| 16 ~*44
34-38| 15 ~*52
39-44| 15 ~*52
45-46| 17 ~*48
47-49| 24 ~*29
50-56| 25 ~*28
57-58| 28 ~*22
// ----- the broken root's island
26| 34 ....
27-28| 33 .*6
29-34| 32 .*8
35| 34 ....
// ----- two pools the lake forgot
12-16| 5 ~~~~
12-15| 62 ~~~~
52-55| 62 ~~~~
// ----- the way round
22-26| 0 _*13
14-26| 11 ____
13-15| 11 _*50
15-24| 58 ___
22-31| 62 _*10
6-14| 34 ____
26-47| 9 ____
51-53| 9 _*14
53-56| 15 _____
// ----- lamp-moss
11-12| 40 l*6
28-30| 1 l*6
19-20| 6 l*5
18-20| 63 l*5
36-38| 13 .
33-35| 6 l*3
57-58| 8 l*7
51-53| 56 l*4
30-32| 34 l*4
// ----- fungus at the edge
17| 19 g
21| 14 b
27| 13 g
38| 14 b
45| 15 g
50| 22 b
58| 24 g
17| 52 b
25| 57 g
48| 54 b
11| 24 g
11| 55 b
'''
KEY = dict(l='tg_lime', g='cv_fung0', b='cv_fung1')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(72, 64, 57, rock('slate'), "0-63| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='slate', shade='n', ground=G4)
g = h.c != '#'; valley(h, 3, g); h.ridges = True; h.settle(); h.wet &= h.ht == 0; h.wild[:] = False
h.raws += [(1, 59, 49, 22778), (2, 59, 49, 0)]
h.raws += [(0, int(x), int(y), K.P1('L_m3a' if (x + y) % 2 else 'L_m3b')) for y, x in np.argwhere(h.ht >= 3)]
def root(name, x, y, rows, cols=None):
    S = K.STAMPS[name]; cols = cols or (0, S['w'] - 1)
    for j in range(S['h'] - rows, S['h']):
        for i in range(cols[0], cols[1] + 1):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]; X, Y = x + i - cols[0], y + j - (S['h'] - rows)
            if t and 0 <= X < 72 and 0 <= Y < 64: h.raws.append((2, X, Y, t[-1]))
root('pf_g_elder', 45, 8, 4, (2, 9)); root('pf_g_elder', 16, 8, 4, (2, 9)); root('pf_g_tree4p', 6, 8, 3); root('pf_g_tree2', 56, 8, 3)                               # the wall's
root('pf_g_elder', 23, 18, 4, (2, 9)); root('pf_g_tree6', 43, 19, 3, (1, 6)); root('pf_g_tree4p', 21, 31, 3); root('pf_g_tree4p', 48, 34, 3); root('pf_g_tree2', 27, 42, 3); root('pf_g_tree6', 38, 43, 3, (1, 6)); root('pf_g_tree2', 30, 53, 3); root('pf_g_tree2', 57, 36, 3)       # and the ones that stand in it
root('pf_g_tree2', 33, 24, 3)
for n, x, y in (('pf_signpost', 8, 22), ('pf_signpost', 65, 22), ('pf_signpost', 31, 13), ('pf_signpost', 19, 53), ('hb_boat1', 15, 28), ('hb_boat2', 56, 27), ('hb_boat3', 36, 39), ('hb_boat1', 24, 49), ('hb_boat4', 50, 25), ('hb_washline', 25, 11), ('hb_crates4', 66, 20), ('hb_barrel2', 63, 25), ('fw_brazier', 60, 25), ('hb_boxes', 2, 20), ('hb_crane', 14, 32) if 0 else ('hb_boxes', 8, 37), ('mn_mirror', 20, 56) if 0 else ('mn_mirror', 20, 57), ('gt_tower', 53, 44) if 0 else ('pf_minemouth', 58, 47), ('nr_col', 56, 48), ('nr_col', 62, 48), ('nr_col', 56, 54), ('nr_colfall', 60, 55), ('hb_wheelhouse', 67, 26),
                ('cv_lamp_on', 9, 12), ('cv_lamp_on', 20, 12), ('cv_lamp_on', 32, 12), ('cv_lamp_on', 39, 12), ('cv_lamp_on', 51, 12), ('cv_lamp_on', 57, 15) if 0 else ('cv_lamp_on', 61, 17), ('cv_lamp_on', 15, 20) if 0 else ('cv_lamp_on', 10, 19), ('cv_lamp_on', 13, 31), ('cv_lamp_on', 8, 42), ('cv_lamp_on', 14, 47) if 0 else ('cv_lamp_on', 13, 45), ('cv_lamp_on', 14, 50), ('cv_lamp_on', 23, 53), ('cv_lamp_on', 33, 7), ('cv_lamp_on', 38, 7), ('cv_lamp_on', 57, 22), ('cv_lamp_on', 64, 31),
                ('L_stal', 16, 11), ('L_stal', 47, 12) if 0 else ('L_stal', 44, 11), ('L_stal', 63, 10) if 0 else ('L_stal', 7, 44), ('L_stal', 24, 56), ('L_stal', 11, 57), ('L_stal', 53, 50), ('L_stal', 54, 30), ('x_boulder_slate', 16, 17), ('x_boulder_slate', 6, 40), ('x_boulder_slate', 21, 55) if 0 else ('x_boulder_slate', 6, 55), ('x_boulder_slate', 60, 46), ('x_boulder_slate', 37, 30), ('cv_xsea2', 33, 31), ('cv_xsea2', 65, 52) if 0 else ('cv_xsea2', 60, 53), ('cv_xsea2', 57, 11), ('cv_xsea2', 9, 56)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
