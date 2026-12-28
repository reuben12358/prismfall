"""Windfall Row (521), Hale's orchard.  The idea: the one place where the trees stand in rows because somebody planted them.  Six fruits, six colours, each with its board:
cherry pink, apple red, pear lime, medlar olive, plum purple (twelve rows, and the thirteenth), quince yellow.  Around them the wild wood, a ridge to the north, the old mill on
its hill.  At the end of the north lane the trees go to glass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
LEVELS = """
0-3| 3:20 4:92 3:94 2:102 3:104 4
4-5| 3:22 4:60 3:64 4:91 3:93 2:103 3:105 4
6-7| 2:24 3:28 4:56 3:68 4:88 3:92 2:104 3:107 4
8-9| 2:28 3:34 4:50 3:72 4:84 3:90 2:105 3:109 4
10| 2:32 3:38 4:46 3:76 4:81 3:87 2:107 3:111 4
11| 2:33 3:76 2:77 2:107 3:111 4
12-14| 2:65 3:74 2:109 3:112 4
15-18| 2:110 3:113 4
19-26| 2:112 3:115 4
27-30| 2:117 3
31-32| 2:95 3:108 2:117 3
33-42| 2:94 3:96 4:107 3:109 2:117 3
43-45| 2:95 3:107 2:117 3
46-61| 2:117 3
62| 3:46 2:117 3
63-65| 4:43 3:48 2:114 3
66| 4:48 3:52 2
67| 4:51 3:54 2:69 3
68-69| 4:52 3:54 2:67 3:71 4
"""
COVER = '''
0-69| 0 #*120
// the road to the forest
8| 13 .*9
9-11| 0 .*22
12-13| 5 .*21
14-16| 7 .*20
17| 7 .*5 17 .*13
18-20| 18 .*15
21-23| 20 .*18
24-26| 24 .*16
27-29| 27 .*20
30-32| 28 .*24
33-36| 28 .*26
37-41| 31 .*10
// cherry
12-15| 40 .*15
16-19| 38 .*18
20-24| 39 .*22
25-29| 40 .*22
30-36| 44 .*24
// the lane to the glass
21-24| 54 .*8
// the farm
37-43| 43 .*24
44-52| 42 .*20
53-57| 53 .*14
58-69| 54 .*11
// apple, pear
12-13| 76 .*10
14-17| 76 .*20
18-21| 66 .*34
22-26| 66 .*18 88 .*11
27-29| 66 .*15 84 .*13
30-33| 67 .*12 83 .*14
34-35| 69 .*8 82 .*10
36-42| 82 .*7
// the box of dials, and the way round behind
6-9| 95 .*5
10-14| 92 .*12
15-20| 90 .*17
21-24| 97 .*15
25-27| 104 .*10
28-31| 109 .*7
32-49| 112 .*5
50-53| 100 .*17
// the mill
38-39| 97 .. 103 .*4
40-41| 97 .*10
42| 97 .*9
43-44| 97 .*9
45| 98 .*7
46-47| 97 .*8
// the east road, plums
43-45| 62 .*28
46-49| 62 .*42
50-52| 62 .*38
53-56| 62 .*21 86 .*24
57-61| 62 .*20 84 .*24
62-66| 62 .*20 86 .*24
// medlar
33-34| 13 .*15
35-38| 12 .*17
39-41| 14 .*14
42-43| 16 .*9
44-47| 19 .*8 36 .*8
// the pool and the cricket's glade
48-55| 18 .*8
56-59| 7 .*18
55| 9 ....
60| 10 .*8
46-53| 38 .*4
// the road
0-1| 0 #
9-11| 0 _*14
11-13| 12 _*8
13-15| 17 _*6
15-17| 20 ____
17-20| 23 ___
20-22| 25 ____
22-24| 27 ____
24-26| 29 ____
26-28| 31 ____
28-30| 33 _*5
30-32| 36 _*6
32-34| 40 _*6
34-36| 44 _*6
36-38| 48 _*10
38-46| 57 ___
29-37| 57 ___
26-29| 56 ___
24-26| 57 ___
22-24| 58 ____
47-52| 57 ___
53-59| 58 ___
60-69| 59 ___
44-46| 57 _*27
46-48| 82 _*12
48-50| 92 _*12
45-46| 49 ___
46-47| 50 _*8
47-49| 100 __
46| 100 __
// steps
45| 100 ^^
42| 100 ^^
43-44| 100 __
// ------------- the rows.  c cherry, a apple, p pear, m medlar, u plum, q quince
15| 42 c..c..c..c
20| 44 c..c..c
28| 49 c..c
28| 38 c
33| 49 c..c..c
29| 42 .
20| 69 a..a..a
25| 67 a..a..a..a..a
33| 72 a..a..a
21| 86 p..p 96 p..p
26| 86 p..p 96 p..p
30| 86 p..p 95 p..p
36| 18 m..m 27 m
41| 17 m..m
46| 21 m
53| 64 u..u..u..u..u..u
55| 64 u..u..u..u..u..u
57| 64 u..u..u..u..u..u
62| 64 u..u..u..u..u..u
64| 64 u..u..u..u..u..u
66| 64 u..u..u..u..u..u
59| 90 q...q..q..q..q..q
64| 95 q..q..q..q
// long grass
12-14| 8 "*5
15-16| 9 "*4
18-19| 28 "*4
20-21| 30 "*6
22-23| 32 "*5
31-32| 29 "*5
33-35| 31 "*7
36| 32 "*6
29-31| 46 .
16-18| 82 "*6
17-19| 99 "*5
33-34| 84 "*5
39-41| 86 """
38-44| 113 "*3
48-53| 19 "*4
56-58| 11 "*6
59| 12 "*5
60-61| 100 "*6
// hedges and beds
8| 14 ff.ff
12| 26 #
17| 30 hh
24| 22 hh
28| 24 .
25| 50 hh
30| 53 hh
30-31| 52 ff
38-39| 62 hhh
41-42| 62 ff
47| 53 hhh
48-49| 44 fff
50| 44 hhh
38| 44 hh
52| 53 hh
58| 62 h
47| 68 hhhh 76 hhh
43| 66 hhhff.hhh
52| 100 hh
24| 112 #
29| 67 hh
34| 78 hh
23| 98 hh
20| 105 hh
42| 97 h
43| 105 h
41| 106 h
60| 86 hh
66| 88 hh 98 hh
54| 21 #
45| 38 ff
// the pool
47| 27 ~*7
48| 25 ~*11
49-50| 24 ~*13
51| 25 ~*12
52| 26 ~*9
53| 28 ~*5
// the last of the wood by the south road
58-60| 55 hh
63| 62 ##
64-66| 55 .
65-69| 63 ##
61-63| 63 #
'''
KEY = dict(c='nt_blossom', a='nt_tree_red', p='nt_lime', m='nt_olive', u='nt_pine_purp', q='x_tree_dry', g='x_tree_glass', T='tr_oak', f=[5638, 5650, 5646])
h = Sketch(120, 70, 53, EARTH, LEVELS, COVER, KEY, wood=['tr_oak'], roads=[('auto', 'DirtDark', 'rejuvenation')], steps='red')
h.house('red_cot', 50, 44); h.rail(89, 54, 116, 68, gaps=[(x, 54) for x in range(95, 108)], sides='nw')
for n, x, y in (('pf_shrine', 25, 20), ('pf_signpost', 48, 21), ('pf_signpost', 71, 27), ('pf_signpost', 92, 30), ('pf_signpost', 20, 42), ('pf_signpost', 63, 50), ('pf_signpost', 88, 54), ('pf_signpost', 56, 63),
                ('gt_tower', 100, 34), ('hb_barrels', 101, 53), ('hb_tubs', 94, 51), ('hb_shed', 104, 53), ('hb_crates4', 96, 57), ('pf_well', 44, 42), ('hb_washline', 44, 46), ('pf_stall2', 64, 47), ('pf_hayrick', 90, 51), ('pf_hayrick', 109, 51),
                ('pf_lantern', 57, 19), ('cr_clear_e', 63, 27), ('cr_blue_e', 62, 25), ('pf_wagon', 61, 41), ('hb_boxes', 54, 43)): h.put(n, x, y)
h.trees('x_tree_glass', (60, 18), (62, 19), (61, 25), (64, 21), (64, 23))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
