"""Gullcry Cliffs (561).  The idea: the road is up here and the sea is down there.  Black rock, four steps of it, runs the whole length of the map with the water at its foot, and
you are never far from the edge.  A slide has taken the road in the middle, so the only way on is in at one cave and out at the other.
0 the fishers' beach, 2 the nesting shelf, 4 the road, 6 the tor."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-129| 0 #*64
0-101| 40 ~*24
102-129| 50 ~*14
// ----- the tor and the way out to Ebbmouth
0-5| 6 .*13
5-12| 8 .*14
7-12| 20 .*34
4-6| 33 .*7 44 .*9
13-16| 27 .*27
2-3| 46 .*6
// ----- the road
15-20| 9 .*16
20-35| 13 .*12
30-37| 15 .*20
36-49| 14 .*11
35-43| 28 .*26
38-41| 24 .*6
50-53| 4 .*21
// ----- the hollow under the tor
19-34| 36 .*14
// ----- the nesting shelf
46-56| 30 .*26
57-62| 43 .*13
// ----- south of the slide
76-79| 4 .*18
73-80| 14 .*8
80-86| 6 .*15
86-92| 10 .*13
90-99| 12 .*13
93-99| 22 .*18
78-90| 30 .*18
86-99| 37 .*14
74-80| 40 .*11
// ----- the way in from the wood
100-108| 13 .*11
106-117| 9 .*15
116-129| 5 .*13
// ----- the beach
98-103| 38 .*5
103-117| 30 .*22
113-119| 38 .*13
107-109| 50 .*4
112-113| 51 ..
// ----- roads
0-6| 11 ___
6-9| 12 ____
9-14| 14 ___
10-11| 16 _*34
10-17| 50 ___
15-35| 14 ___
33-37| 16 ___
37-49| 18 ___
50-51| 6 _*15
36-37| 18 _*30
37-44| 45 ___
44-49| 45 ___
48-49| 36 _*10
76-78| 6 _*8
74-78| 15 ___
78-86| 11 ___
86-91| 13 ___
91-100| 16 ___
97-98| 19 _*20
95-100| 39 ___
103-107| 39 ___
106-107| 34 _*14
99-109| 17 ___
109-116| 13 _*4
114-120| 10 ____
120-129| 10 ___
// ----- long grass
22-26| 18 "*5
17-19| 18 "*6
5-7| 24 .
8-9| 27 "*8
14-15| 32 "*8
26-30| 39 "*4
40-43| 32 "*8
52-55| 40 "*8
83-87| 31 "*6
95-99| 30 "*6
110-114| 18 "*4
122-125| 14 "*3
// ----- the pools among the rocks
22-24| 38 %*5
53-54| 33 .
115-116| 45 %*4
// ----- hedges
7| 34 hhh
12| 38 hhh
35| 36 hh
33| 26 hhh
43| 40 hhh
46| 31 hhh
56| 34 hhhh
87| 16 .
79| 32 hhh
90| 42 hh
103| 31 hhhh
119| 42 hhh
126| 8 .
// ----- trees by hand: what the wind has left
4| 8 P
11| 22 T
16| 42 P
32| 31 P
41| 28 T
48| 32 P
61| 46 P
84| 15 P
88| 44 P
93| 26 T
105| 15 P
118| 14 T
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(64, 130, 52, rock('basalt'), "0-129| 0", COVER, KEY, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Frozen Pond', 'pf'))
def east(top, *runs):
    """high ground with the sea to the east of it: runs (first row, last row, last column on top), one line a tile further out for every step down"""
    for i in range(top):
        for a, b, x in runs: h.raise_(top - i, h.box(0, max(0, a - i), min(63, x + i), min(129, b + i)))
for n, *r in ((6, (0, 13, 24), (0, 5, 53), (4, 16, 54), (0, 2, 50)), (4, (0, 27, 49), (24, 32, 48), (30, 36, 50), (35, 44, 53), (0, 54, 24)), (2, (44, 56, 56), (50, 63, 55)), (4, (65, 72, 47), (70, 82, 51), (80, 90, 50), (88, 99, 51), (65, 129, 23))): east(n, *r)
for x1, y0, y1, n in ((12, 58, 74, 6), (13, 57, 75, 5), (29, 58, 70, 6), (30, 57, 71, 5), (9, 36, 48, 6), (10, 35, 49, 5), (4, 88, 112, 6), (5, 87, 113, 5), (38, 61, 68, 6), (39, 60, 69, 5)): h.raise_(n, h.box(0, y0, x1, y1))
h.raise_(7, h.box(0, 0, 4, 11)); h.raise_(7, h.box(20, 0, 31, 5)); h.raise_(8, h.box(21, 0, 30, 4))
h.settle(); h.wet &= h.ht == 0; h.wild |= (h.ht >= 2) & (h.c == '~') & (np.arange(64)[None] < 57)
h.flight(14, 13, 3, 2, 'basalt'); h.flight(50, 16, 3, 2, 'basalt'); h.flight(45, 44, 3, 2, 'basalt'); h.flight(39, 99, 3, 4, 'basalt'); h.mouth(6, 75); h.mouth(6, 49)
h.house('wb_hut', 34, 105); h.house('kf_flat', 46, 106); h.house('wb_smoke', 40, 117)
h.planks(50, 108, 55, 108, 'pier'); h.planks(51, 112, 57, 112, 'pier')
for n, x, y in (('fw_boat', 56, 107), ('fw_boat', 58, 113), ('fw_boat_over', 48, 114), ('fw_rack', 33, 110), ('fw_rack', 41, 109), ('fw_rack', 36, 114), ('fw_rack', 49, 104), ('fw_smoke_w', 41, 111), ('hb_fish', 47, 110), ('hb_barrel2', 37, 105), ('fw_wood', 36, 117), ('bs_stack', 59, 20), ('bs_stack2', 57, 32), ('bs_stack', 60, 70), ('bs_arch', 57, 88), ('bs_stack2', 59, 96), ('bs_stack', 58, 122), ('bs_arch', 57, 47),
                ('pf_whalebone', 13, 4), ('pf_whalebone', 17, 20), ('pf_whalebone', 21, 39), ('pf_whalebone', 15, 111), ('pf_whalebone', 48, 12), ('pf_whalebone', 15, 88), ('pf_beacon', 50, 36), ('fw_skull', 23, 52), ('pf_signpost', 16, 73), ('pf_signpost', 14, 123), ('x_boulder_basalt', 18, 71), ('x_boulder_basalt', 14, 70), ('x_boulder_basalt', 17, 70), ('x_boulder_basalt', 20, 74), ('x_boulder_basalt', 21, 72), ('fw_drift2', 18, 74), ('x_boulder_basalt', 14, 73), ('x_boulder_basalt', 19, 77), ('fw_drift2', 16, 77),
                ('x_boulder_basalt', 15, 53), ('x_boulder_basalt', 17, 52), ('x_boulder_basalt', 20, 53), ('x_boulder_basalt', 27, 37), ('x_boulder_basalt', 48, 27), ('x_boulder_basalt', 35, 88), ('x_boulder_basalt', 48, 60), ('pf_stonebench', 46, 76), ('fw_floe0', 40, 23), ('nt_deadtree', 24, 98), ('nt_deadtree', 47, 83)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
