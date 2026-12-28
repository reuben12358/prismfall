"""The Ironway (661).  The idea: you walk from green to burnt.  The pass runs due east along the old ore line, and the woods either side of it go over from Elowen's green through red
to Ashkaar's black in one map's width.  0 the pass, 4 and up the ground they cut it through."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*80
// ----- Elowen's end
11-16| 2 .*13
16-27| 1 .*9
23-44| 0 .*11
28-30| 0 .*22
44-46| 6 .*5
38-42| 0 .*11
// ----- below the signals
38-43| 12 .*24
// ----- the pass
28-43| 25 .*55
22-28| 33 .*11
22-28| 44 .*8
22-28| 57 .*11
// ----- the closed spur, up over the pass
10-16| 23 .*42
7-12| 62 .*9
16-22| 63 .*5
12-16| 60 .*8
// ----- Ashkaar's end
43-53| 70 .*10
// ----- the two streams
17-27| 27 ~~~
28-32| 28 ~~~
33-38| 28 ~*6
39-43| 27 ~*5
44-55| 26 ~*7
17-28| 53 ~~~
29-38| 52 ~~~~
39-43| 50 ~*6
44-55| 48 ~*9
// ----- the road
29-31| 0 _*22
29-31| 30 _*50
39-41| 0 _*10
39-41| 12 _*14
32-39| 32 ___
23-28| 60 ___
13-16| 64 ___
17-22| 64 ___
// ----- what grows
24-26| 2 l*7
35-37| 2 l*6
12-14| 4 l*6
35-38| 38 r*8
23-26| 45 r*6
33-36| 58 r*7
34-37| 70 a*7
46-48| 73 a*5
12-14| 27 r*6
// ----- wood in the pass
41-43| 34 #*9
34-36| 64 ###
11-12| 46 #*6
42-43| 62 #*6
41-43| 2 .
22-24| 39 ###
'''
KEY = dict(l='tg_lime', r='tg_rust', a='tg_ash')
h = Sketch(80, 56, 60, rock('brown'), "0-55| 0", COVER, KEY, wood=['tr_oak', 'tr_oak2', 'nt_lime'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'Gravel Spring', 'pf')], steps='brown')
g = (h.c != '#'); g[31:38, 11:24] = False; valley(h, 4, g); h.ht[31:38, 11:24] = np.minimum(h.ht[31:38, 11:24], 1); h.ridges = True; h.settle()
w = (h.c == '#') & ((h.ht >= 4)); X = np.arange(80)[None] + (np.arange(56)[:, None] % 5)
h.others = [(w & (X >= 26) & (X < 50), ['nt_tree_red', 'nt_pine_red', 'nt_tree_red']), (w & (X >= 50), ['x_dead_char', 'x_tree_char', 'x_pine_char'])]; h.wild = w & (X < 26); h.wet &= h.ht == 0
h.keep(661, (11, 31, 23, 37))
h.planks(26, 29, 31, 31, 'pier'); h.planks(51, 29, 56, 31, 'pier'); h.planks(26, 40, 32, 42, 'pier'); h.planks(49, 40, 56, 42, 'pier')
for x in [*range(33, 50), *range(58, 79)]: h.raws.append((2, x, 32, K.P1('cv_rail_h')))
for x in range(26, 58): h.raws.append((2, x, 16, K.P1('cv_rail_h')))
for n, x, y in (('pf_signpost', 43, 14), ('pf_signpost', 71, 33), ('pf_signpost', 8, 43), ('cv_lever_l', 34, 12), ('cv_cart', 30, 15), ('cv_cart', 48, 33), ('hb_wheelhouse', 40, 24), ('wr_tent_b', 4, 33), ('wr_tent_bone', 73, 25) if 0 else ('hb_boxes', 60, 25), ('nr_col', 9, 28), ('nr_col', 9, 38), ('nr_col', 74, 28), ('wr_bonecart', 45, 34), ('hb_crates4', 35, 26), ('x_boulder_earth', 6, 20), ('x_boulder_earth', 47, 41), ('x_boulder_earth', 64, 26), ('x_boulder_earth', 24, 13), ('x_boulder_earth', 78, 46), ('nt_log', 14, 42), ('x_dead_char', 61, 38), ('pf_wlamp', 32, 26), ('pf_wlamp', 57, 26), ('lm_pylon_off', 70, 17) if 0 else ('hb_barrel2', 42, 24)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
