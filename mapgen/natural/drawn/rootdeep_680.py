"""The Rootdeep (680).  The idea: the wood is on the other side of the ceiling.  You never see a tree down here, only what holds it up: roots as wide as houses that come down the
walls out of the dark and stand in the old workings.  Each hall is one tree's.  0 the floor, 3 the dark."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-129| 0 #*72
// ----- the tunnel to Mothwell
0-10| 29 .*12
11-17| 28 .*14
// ----- the lift hall
18-26| 16 .*42
27-30| 28 .*28
31-33| 27 .*28
// ----- the old man's gallery
31-42| 18 .*34
43-46| 24 .*28
// ----- the hall of two lakes
47-52| 17 .*38
53-58| 9 .*52
59-64| 7 .*52
65-66| 24 .*20
// ----- the mushroom shelf
67-77| 12 .*29
78-79| 14 .*7
// ----- the rail gallery
74-79| 33 .*14
78-91| 33 .*30
74-77| 54 .*8
// ----- the brazier hall
84-90| 15 .*20
91-97| 26 .*13
// ----- out to the Tailings
90-95| 40 .*22
92-97| 44 .*24
96-101| 40 .*32
// ----- rock they left standing
36-40| 43 #*7
68-72| 22 #*8
83-87| 45 #*8
87-88| 47 #*6
29-31| 28 .*4
55-57| 53 .*4
// ----- water
46-48| 21 ~*10
49-51| 17 ~*15
52-54| 20 ~*12
55-61| 19 ~*13
62-63| 9 ~*23
64| 9 ~*18
44-46| 47 ~*5
47-51| 45 ~*10
59-60| 45 ~*9
61-64| 46 ~*8
85-88| 16 ~*8
89| 17 ~*6
47-52| 53 .
// ----- lamp-moss
34-36| 44 l*5
27-29| 46 l*6
68-71| 14 l*6
54-56| 53 l*5
80-83| 54 l*6
93-95| 28 l*5
38-41| 20 l*5
96-98| 52 l*7
// ----- fungus, wherever it's wet
49| 32 g
53| 33 b
61| 33 g
65| 28 b
52| 44 g
58| 46 b
90| 23 g
84| 24 b
33| 19 g
72| 30 b
25| 17 g
20| 56 b
88| 60 g
79| 44 b
'''
KEY = dict(l='tg_lime', g='cv_fung0', b='cv_fung1')
G4 = [[23799, 23800], [23801, 23802]]
h = Sketch(72, 130, 57, rock('moss'), "0-129| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), steps='moss', shade='e', ground=G4)
g = h.c != '#'; valley(h, 3, g); h.ridges = True; h.settle(); h.wet &= h.ht == 0; h.wild[:] = False
for y, x in np.argwhere(h.ht >= 3): h.raws.append((0, x, y, K.P1('E_m3a' if (x + y) % 2 else 'E_m3b')))
def root(name, x, y, rows, cols=None):
    """the foot of a tree whose head is a hundred feet up: only its last rows, coming down the rock"""
    S = K.STAMPS[name]; cols = cols or (0, S['w'] - 1)
    for j in range(S['h'] - rows, S['h']):
        for i in range(cols[0], cols[1] + 1):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]; X, Y = x + i - cols[0], y + j - (S['h'] - rows)
            if t and 0 <= X < 72 and 0 <= Y < 130: h.raws.append((2, X, Y, t[-1])); len(t) > 1 and h.raws.append((1, X, Y, t[-2]))
root('pf_g_elder', 18, 16, 4, (2, 9)); root('pf_g_elder', 47, 16, 4, (2, 9))                              # the lift hall's pair
root('pf_g_tree4p', 20, 29, 3); root('pf_g_tree2', 47, 29, 3)
root('pf_g_tree6', 9, 51, 3, (1, 6)); root('pf_g_elder', 37, 44, 0) if 0 else None
root('pf_g_tree4p', 55, 51, 3); root('pf_g_tree2', 12, 65, 3); root('pf_g_elder', 47, 76, 4, (2, 9)) if 0 else root('pf_g_elder', 47, 76, 4, (2, 9))
root('pf_g_tree4p', 55, 73, 3); root('pf_g_tree2', 28, 82, 3); root('pf_g_tree4', 29, 89, 3) if 0 else None; root('pf_g_tree2', 44, 39, 3); root('pf_g_tree2', 24, 71, 3); root('pf_g_tree2', 48, 87, 3); root('pf_g_tree2', 20, 82, 3)
for x in [*range(20, 32), *range(42, 56)]: h.raws.append((2, x, 26, K.P1('cv_rail_h')))
for y in range(75, 99): h.raws.append((2, 41, y, K.P1('cv_rail_v')))
for x in range(43, 70): h.raws.append((2, x, 100, K.P1('cv_rail_h')))
h.put('gt_tower', 30, 13); h.put('gt_tower', 40, 13); h.lay(680, 30, 12, 46, 26, only=['lm_lift', 'pf_minemouth', 'pf_signpost'])
for n, x, y in (('hb_crane', 26, 19), ('hb_crane', 45, 20), ('fw_brazier', 14, 51), ('fw_brazier', 58, 73), ('fw_brazier', 31, 94), ('pf_signpost', 64, 94), ('cv_cart', 24, 25), ('cv_cart', 52, 25), ('cv_cart', 47, 99), ('cv_frame', 33, 28) if 0 else ('cv_lamp_on', 33, 29), ('cv_lamp_on', 42, 40), ('cv_lamp_on', 33, 46), ('cv_lamp_on', 42, 56), ('cv_lamp_on', 34, 66), ('cv_lamp_on', 39, 78), ('cv_lamp_on', 50, 95), ('cv_lamp_on', 66, 98), ('hb_boat1', 22, 58), ('nr_col', 33, 9), ('nr_col', 38, 9),
                ('x_boulder_moss', 29, 53) if 0 else ('x_boulder_moss', 52, 57), ('x_boulder_moss', 36, 83), ('x_boulder_moss', 60, 86), ('cv_xsea2', 57, 82), ('cv_xsea2', 13, 73), ('cv_xsea2', 16, 91), ('E_stal', 24, 34), ('E_stal', 41, 34), ('E_stal', 16, 58), ('E_stal', 34, 72), ('E_stal', 60, 80), ('E_stal', 44, 92), ('cv_xsea2', 46, 73)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
