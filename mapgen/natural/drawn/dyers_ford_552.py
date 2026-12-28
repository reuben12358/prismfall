"""The Dyers' Ford (552).  The idea: the river runs in three colours.  The dye-works stand on the bank above, one roof to a colour; what they rinse goes over the edge and down
the river, red, blue and yellow, side by side as far as the ford, where you wade through all three.  The three crops grow south of it.  A mill leat runs the whole way across
and the frost pond stands in it like a weir: that is the only way over.
0 the fields and the river, 1 the bank, 2 the works."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-71| 0 #*80
// ----- above the bank
0-3| 39 .*5
4-8| 34 .*24
9-11| 30 .*32
11-19| 17 .*25
11-18| 40 .*24
16-21| 28 .*30
2-10| 56 .*10
12-19| 60 .*7
19-20| 46 .*16
// ----- between the bank and the river
22-25| 29 .*40
26-28| 27 .*45
29-31| 32 .*30
32-34| 40 .*9
22-26| 70 .*6
// ----- south of the river
43-46| 8 .*14
45-50| 8 .*62
51-57| 8 .*62
44-49| 62 .*12
// ----- south of the leat
61-66| 12 .*54
67-70| 12 .*36
70-71| 37 .*7
// ----- the river
26| 0 ~*10 72 ~*8
27| 0 ~*17 72 ~*8
28| 0 ~*20 57 ~*23
29| 0 ~*22 55 ~*25
30| 0 ~*24 52 ~*28
31| 0 ~*27 50 ~*30
32| 0 ~*32 48 ~*32
33| 0 ~*39 47 ~*33
34-35| 0 ~*80
36-39| 0 ~*80
40| 4 ~*76
41| 9 ~*64
42| 13 ~*54
43| 18 ~*46
44| 24 ~*20 47 ~*14
45| 30 ~*12
33| 10 ##### 55 #*6
34-36| 10 #*8 54 #*9
37| 12 #*6 55 #*7
// the stream over the edge
0-10| 68 ~~~
11-27| 67 ~~~
// the leat, and the pond at the end of it
58-59| 0 ~*70
55| 67 ~*7
56-57| 67 ~*9
58-59| 65 ~*12
60| 67 ~*9
61| 69 ~*6
// ----- roads
0-5| 40 ___
5-8| 38 ___
9-12| 34 _*6
11-20| 32 ___
23-25| 32 ___
25-27| 33 _*8
27-30| 39 _*7
31-33| 42 _*4
46-49| 39 ____
49-52| 37 ___
61-66| 38 ___
66-71| 39 ___
11-13| 38 _*10
12-19| 47 _*9
26-27| 40 _*26
25-26| 66 .
61-63| 24 .
// ----- the ford: gravel and stones
33-34| 42 +++
35-37| 42 +++
37-39| 41 +++
39-41| 42 +++
41-43| 41 +++
43-45| 40 ++++
// ----- the three crops
50| 10 r*7
52| 10 r*7
54| 10 r*6
49| 50 b*8
51| 49 b*9
53| 49 b*9
55| 50 b*7
62| 28 y*7
64| 27 y*8
66| 27 y*8
68| 26 y*8
61| 48 b*6
62| 47 b*8
// ----- grass, hedges, trees
12-15| 18 "*7
16-17| 22 "*5
13-15| 25 "*4
29-31| 47 .
46-48| 22 "*6
47-49| 28 "*5
52-54| 26 .
53-55| 21 "*4
46-48| 52 "*7
47| 60 "*6
62-65| 13 "*7
63-65| 52 "*7
64| 43 "*4
65| 43 "*5
54| 61 .
16| 41 T
18| 38 T
15| 58 T
20| 62 T
26| 72 ..
60-61| 61 ...
24| 45 T
24| 52 T
48| 48 T
46| 63 T
52| 63 T
54| 20 T
57| 24 T
57| 30 T
53| 31 T
63| 46 T
66| 60 T
70| 36 .
68| 22 T
9| 44 hh
8| 42 h
20| 30 h
10| 62 hh
24| 37 ff
25| 48 hhh
28| 30 hh
30| 34 .
47| 17 hh
50| 30 ff
51| 41 hh
56| 48 hhh
57| 52 hhh
61| 44 hh
64| 33 .
66| 42 ff
45| 46 hh
19| 41 hh
14| 44 ff
17| 58 ff
45| 26 hh
// reeds
28| 21 v
31| 28 v
34| 40 .
44| 22 v
43| 16 v
46| 31 v
46| 43 .
33| 46 v
44| 62 v
57| 10 v
60| 20 v
57| 46 v
60| 54 v
54| 70 v
62| 72 v
'''
KEY = dict(T='tr_oak', f=[5638, 5650, 5646], v='nt_reed1', r=['dye_red0', 'dye_red1'], b=['dye_blue0', 'dye_blue1'], y=['dye_yellow0', 'dye_yellow1'])
h = Sketch(80, 72, 53, EARTH, "0-71| 0", COVER, KEY, wood=['tr_oak'], roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Gravel(G)', 'rejuvenation')], steps='red')
h.coast(2, (0, 7, 9), (8, 15, 14), (16, 27, 19), (28, 39, 21), (40, 49, 20), (50, 59, 21), (60, 64, 20), (65, 71, 17), (72, 79, 14)); h.level(3, (0, 8, 4), (9, 22, 6), (23, 30, 4), (73, 79, 6)); h.level(4, (0, 12, 2), (13, 25, 3), (76, 79, 3)); h.settle()
h.flight(32, 21, 3, 2, 'red')
h.keep(552, (34, 53, 42, 60))
# the works: a roof to a colour, a vat to a colour, and the rinsing stones
for n, x, y in (('red_shed', 45, 3), ('blue_shed', 50, 4), ('new_shed', 55, 4), ('pf_p_vat_r', 47, 10), ('pf_p_vat_b', 52, 11), ('pf_p_vat_y', 57, 11), ('hb_dyeline', 49, 10), ('hb_rugline', 42, 5), ('hb_rugline2', 60, 5), ('hb_barrels', 60, 15), ('hb_crates4', 56, 14),
                ('pf_signpost', 36, 65), ('gl_flat1', 9, 43), ('eb_wheel0', 15, 42), ('pf_shrine', 61, 24), ('pf_beacon', 64, 24), ('hb_boat1', 5, 31), ('hb_boat3', 74, 30), ('hb_dyeline', 46, 46), ('hb_rugline', 25, 48), ('hb_washline', 56, 24), ('pf_hayrick', 65, 51), ('pf_well', 28, 13)): h.put(n, x, y)
h.planks(65, 25, 71, 26, 'pier'); h.planks(70, 27, 72, 31, 'pier')
# three rinses go over the bank and down the river: red nearest the works, then blue, then yellow
f = lambda *b: sum((h.box(*x) for x in b), h.box(0, 0, 0, 0) & False) > 0
h.dyes = dict(r=f((46, 32, 50, 34), (36, 33, 48, 35), (24, 32, 41, 34), (14, 31, 27, 33), (6, 29, 17, 31), (0, 28, 8, 30)), b=f((48, 35, 53, 38), (34, 36, 50, 38), (22, 35, 40, 37), (10, 38, 24, 40), (18, 36, 26, 39), (4, 38, 12, 39)),
              y=f((45, 40, 57, 42), (34, 41, 48, 43), (22, 42, 37, 44)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
