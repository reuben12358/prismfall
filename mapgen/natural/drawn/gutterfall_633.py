"""The Gutterfall (633).  The idea: you go down with the water, and it's worse on every level.  Clear under oaks at the top, then dull under olives, then black under dead trees
where it goes over the edge into Nadir.  12 the rim, 8 the ladder town, 4 the sluices, 0 the sump."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-20| 0 #*74
19-47| 0 &*74
45-70| 0 @*74
68-95| 0 $*74
// ----- the rim
0-3| 33 .*9
2-10| 17 .*28
9-17| 16 .*13
4-11| 42 .*21
12| 53 .*9
// ----- ladder town
22-24| 16 .*9
25-34| 8 .*21
30-36| 20 .*10
35-42| 23 .*7
25-30| 42 .*9
31-41| 40 .*18
// ----- the sluices
47-50| 41 .*24
51-54| 56 .*10
51-52| 42 .*5
56-59| 42 .*5
47-50| 28 .*5
47-55| 23 .*7
56-63| 15 .*16
64-66| 16 .*9
64-65| 26 .*4
60-63| 41 .*18
// ----- the sump
71-77| 9 .*18
78-81| 9 .*44
75-79| 44 .*17
82-94| 34 .*17
82-85| 43 .*11
// ----- the water, clear
4-5| 33 ~*7
6-16| 30 ~*11
17-21| 33 ~*6
// ----- dull
22-24| 33 ~*6
25-30| 29 ~*14
31-34| 29 ~*14
35-41| 30 ~*11
42-46| 33 ~*6
// ----- black
47-49| 32 %*8
50-65| 30 %*12
66-70| 33 ~*6
71| 33 ~*6
72-73| 28 %*14
74-77| 26 %*20
78-81| 25 %*22
82-84| 26 %*18
85| 29 %*12
86-94| 7 %*15
84-85| 7 %*7
84-94| 54 %*15
// ----- the way down
0-4| 35 _*5
3-6| 20 _*17
6-18| 18 _*4
22-31| 18 _*4
31-33| 18 _*12
32-34| 43 _*8
34-43| 50 _*5
47-49| 50 _*5
58-61| 16 _*14
60-67| 17 _*5
60-61| 43 _*9
71-79| 17 _*5
79-80| 17 _*9
80-90| 47 _*4
88-92| 38 _*12
// ----- what grows
6-9| 45 l*6
12-15| 22 l*6
26-29| 10 "*8
36-40| 48 "*7
52-54| 24 w*4
62-63| 44 w*6
73-76| 10 w*7
82-85| 44 .
76-78| 50 w*7
88-91| 34 w*3
// ----- reeds, bushes
31| 28 .
24| 40 v
41| 41 v
47| 41 v
4| 22 fff
9| 28 v
'''
KEY = dict(f=[4939, 4941, 5639], v='nt_reed1', w='tg_ash', l='tg_lime')
h = Sketch(74, 96, 60, rock('moss'), "0-95| 0", COVER, KEY, wood=['tr_oak', 'tr_oak2', 'nt_lime'], wood2={'&': ['nt_olive', 'tr_oak2', 'nt_olive'], '@': ['nt_pine_a', 'nt_olive', 'nt_pine_a'], '$': ['nt_pine_a', 'x_dead_char', 'nt_pine_a', 'x_tree_ash']}, water=('auto', 'Still water', 'rejuvenation'), pond=('auto', 'Cave Pool', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='moss')
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(73, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 13, 64), (14, 45, 67), (46, 73, 69)); scarp(8, 4, (0, 19, 45), (20, 60, 43), (61, 73, 41)); scarp(12, 4, (0, 14, 15), (15, 48, 18), (49, 73, 20))
h.level(13, (0, 12, 6), (58, 73, 5)); h.settle()
h.flight(18, 18, 4, 4, 'moss'); h.flight(50, 43, 5, 4, 'moss'); h.flight(17, 67, 5, 4, 'moss')
h.planks(28, 31, 44, 33, 'pier'); h.planks(28, 56, 42, 58, 'pier'); h.planks(24, 78, 48, 80, 'pier')
h.keep(633, (47, 51, 55, 59))
h.house('gl_flat1', 11, 29); h.house('gl_shed', 57, 30); h.house('cv_little', 11, 55) if 0 else h.put('gl_shed', 24, 47); h.house('gl_flat1', 60, 54)
for n, x, y in (('cv_pump', 27, 10), ('cv_pump', 43, 10), ('hb_crane', 45, 24), ('hb_crane', 24, 60) if 0 else ('hb_crane', 17, 73) if 0 else ('hb_crane', 45, 85), ('pf_signpost', 41, 3), ('pf_signpost', 36, 86), ('pf_shrine', 43, 49), ('fw_brazier', 42, 53) if 0 else ('pf_wlamp', 45, 30), ('hb_crates4', 13, 33), ('hb_wheelhouse', 34, 82) if 0 else ('hb_barrels', 34, 90), ('cv_pump', 34, 92), ('cv_pump', 46, 92), ('pf_wlamp', 36, 88) if 0 else ('pf_wlamp', 45, 88), ('hb_boxes', 25, 30),
                ('lm_grate', 44, 63), ('x_boulder_moss', 25, 5), ('x_boulder_moss', 56, 11), ('x_boulder_moss', 22, 38), ('x_boulder_moss', 55, 48), ('x_boulder_moss', 17, 74), ('x_boulder_moss', 45, 83), ('nt_log', 27, 62), ('nt_stump_big', 60, 60), ('x_dead_char', 14, 78), ('x_dead_char', 52, 76)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
