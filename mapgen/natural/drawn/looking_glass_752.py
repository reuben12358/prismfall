"""The Looking-Glass Wood (752).  The idea: the west half and the east half are the same wood.  Two pools, two stones, two more pools under them, the same trees at the same steps, with
the seam down the middle where the veil hangs; and what's wrong with it is colour: violet on this side is blue on that.  0 the pools, 4 the banks behind."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*84
// ----- up to Glassmere
0-8| 23 .*7
7-19| 22 .*12
// ----- the hermit's clearing, and its twin
11-20| 9 .*14
11-22| 66 .*11
// ----- the veil's glade
3-14| 40 .*7
15-22| 35 .*15
23-25| 41 ...
// ----- the road
26-35| 0 .*84
20-26| 15 .*11
20-26| 60 .*16
31-38| 14 .*18
31-43| 53 .*17
36-41| 29 .*27
42-45| 53 .*7
46-50| 54 ....
// ----- the two pools, and the two under them
22-28| 28 ~*12
23-27| 26 ~*15
22-28| 46 ~*12
23-27| 45 ~*15
31-36| 27 ~*12
32-35| 26 ~*14
31-36| 47 ~*12
32-35| 47 ~*14
// ----- the banks the stones stand on
26-28| 31 .*6
26-28| 50 .*6
31| 31 .*5
31| 50 .*5
// ----- the stream that runs uphill, and its reflection
7-13| 7 ~*10
14-15| 6 ~*8
9-13| 5 ~*13
23-26| 9 ~~~~
45-50| 18 ~*10
46-49| 16 ~*13
45-50| 60 ~*10
46-49| 59 ~*13
// ----- the road itself
0-28| 24 ____
28-31| 0 _*31
28-31| 36 _*14
28-31| 55 _*29
28-31| 31 _*5
28-31| 50 _*5
17-22| 41 ___
25-28| 41 ___
38-47| 55 ___
// ----- what grows: violet here, blue there
12-14| 16 v*6
12-14| 68 .
17-19| 67 .
20-22| 17 .
33-36| 16 v*7
33-36| 61 z*7
38-40| 31 v*6
38-40| 47 z*6
17-19| 36 .
23-25| 63 z*7
23-25| 18 v*5
18-20| 72 z*4
7-9| 41 .
// ----- beds
26| 2 ffff
33| 2 ffff
33| 75 ffff
26| 78 ffff
37| 36 fff
37| 45 fff
27| 30 w
27| 53 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', z='tg_ash')
h = Sketch(84, 64, 53, rock('slate'), "0-63| 0", COVER, KEY, wood=['nt_tree_purp'] * 6 + ['nt_tree_blue'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:64, 0:84]; east = h.wild & (X >= 42); h.wild &= ~east; h.others = [(east, ['nt_tree_blue'] * 6 + ['nt_tree_purp'])]
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(83, b + i), y + i) for a, b, y in runs])
h.level(1, (0, 20, 5), (62, 83, 5)); h.level(2, (0, 19, 4), (63, 83, 4)); h.level(3, (0, 18, 3), (64, 83, 3)); h.settle()
h.house('gl_cot', 13, 14) if 0 else None
for n, x, y in (('pf_signpost', 28, 37), ('pf_roadstone', 45, 37), ('nr_col', 38, 21), ('nr_col', 46, 21), ('nr_col', 38, 17), ('nr_col', 46, 17), ('pf_stonebench', 37, 15), ('pf_stonebench', 46, 15), ('pf_wlamp', 22, 22), ('pf_wlamp', 28, 18), ('pf_wlamp', 58, 25), ('pf_wlamp', 58, 38), ('pf_wlamp', 24, 38), ('nt_stump_big', 10, 17), ('nt_stump_big', 74, 17), ('nt_log', 18, 19), ('nt_log', 66, 21), ('hb_boat1', 28, 25), ('hb_boat1', 54, 24), ('x_boulder_slate', 15, 27), ('x_boulder_slate', 68, 27), ('x_boulder_slate', 22, 33), ('x_boulder_slate', 60, 33), ('x_boulder_violet', 41, 34), ('x_boulder_violet', 18, 15), ('x_boulder_violet', 66, 15), ('hb_barrel2', 53, 45)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
