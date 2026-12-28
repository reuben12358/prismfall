"""Gossamer Wood (524).  The idea: the wood is so thick with silk that the paths are the only sky.  You walk narrow lanes between trees that touch; where one opens there's
always something in it: the shrine, the moss-stone, the nest, the racks, the sap tree.  A stream comes over the bank in the north and cuts the whole wood corner to corner;
three bridges cross it.  0 the lower wood, 1 and 2 the upper."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-109| 0 #*90
// ----- the upper wood
0-6| 43 .*7
7-8| 41 .*17
9-10| 36 .*26
11-12| 32 .*17 56 .*8
13| 32 .*12
14-16| 30 .*13
17-19| 29 .*13
20-22| 28 .*9
23-27| 28 .*9
5-8| 8 .*8
9-14| 11 .*12
6-8| 12 .*6
15-17| 16 .*14
18-19| 20 .*12
8-10| 36 .*6
// the moss-stone
9-10| 67 .*7
11-16| 67 .*15
12-14| 80 .*6
// ----- the nest below the steps
28-35| 27 .*10
36-41| 26 .*10
// ----- the west road and the east road
47-50| 14 .*18
50-53| 0 .*28
54| 11 .*6
42-46| 23 .*28
45-49| 40 .*49
47-52| 57 .*14
41-44| 45 .*6
48-55| 72 .*9
50-56| 61 .*12
53-58| 70 .*12
// ----- south to the cordon
54-61| 20 .*7
62-66| 12 .*17
67-70| 9 .*8 23 .*7
71-73| 9 .*6 26 .*11
74-77| 9 .*8 29 .*15
76-78| 6 .*12 33 .*11
79-82| 6 .*14 36 .*7
83-86| 7 .*21 36 .*8
87-89| 10 .*16 37 .*9
90-94| 38 .*8
95-99| 36 .*8
100-109| 38 .*7
// ----- the hidden way to the sap tree
59-64| 73 .*7
65-70| 71 .*8
71-76| 71 .*8
77-81| 71 .*9
82-88| 70 .*12
// ----- roads
0-6| 44 ___
6-8| 42 ____
8-10| 39 _*5
10-12| 36 _*5
12-14| 34 _*5
14-17| 32 ____
17-28| 30 ___
7-9| 45 _*12
9-11| 54 _*8
10-11| 66 _*5
30-37| 30 ___
37-41| 28 ____
41-43| 27 ____
42-44| 30 _*12
43-45| 40 _*8
45-47| 46 _*36
47-49| 80 _*10
43-49| 24 ____
49-52| 0 _*27
52-62| 21 ___
61-64| 22 ___
63-66| 14 _*8
65-68| 11 _*5
67-82| 9 ___
64-67| 23 ___
67-70| 25 ___
70-73| 27 ____
73-75| 30 _*6
75-77| 34 _*7
77-85| 39 ___
85-92| 40 ___
92-97| 38 ___
97-109| 39 ___
49-52| 70 __
53| 69 __
// ----- the stream
0-7| 64 ~~~
8-17| 63 ~~~
18-24| 62 ~~~
25-30| 62 ~~~
30-33| 60 ~~~~
33-37| 58 ~~~~
37-41| 57 ~~~
41-46| 55 ~~~
46-51| 54 ~~~
51-55| 52 ~~~~
55-59| 49 ~*5
59-63| 47 ~~~~
63-68| 45 ~~~~
68-73| 43 ~~~
73-77| 42 ~~~
77-79| 39 ~*5
79-82| 34 ~*7
82-85| 30 ~*6
85-88| 27 ~*5
88-92| 23 ~*5
92-96| 21 ~~~~
96-99| 18 ~*5
99-102| 15 ~*5
102-105| 12 ~*5
105-109| 8 ~*6
35-38| 14 ~*5
// ----- moss, ferns, long grass
12| 13 hh
13-14| 16 "*4
14-15| 74 "*7
34-35| 34 "" 
39-40| 34 .
38-41| 33 ""
47-48| 18 "*5
47| 34 "*8
48| 36 "*5
52-55| 74 "*5
50-52| 61 "*5
60-63| 76 "*3
67-69| 73 "*5
80-81| 15 "*4
83-85| 16 "*5
78-79| 34 .
88-89| 38 "
90-93| 42 "*3
98-99| 42 ""
24-26| 34 ""
18-19| 36 "*3
20| 22 "
8| 50 ff
12| 57 ff
44| 52 .
43| 38 ff
46| 34 ff
49| 62 .
51| 17 ff
63| 25 ff
76| 30 ff
86| 43 ff
46| 84 ff
12| 78 ff
55| 27 .
57| 25 ff
32| 34 .
'''
KEY = dict(T='sp:silk0', f=[4941, 5639], v='nt_reed1')
h = Sketch(90, 110, 53, rock('moss'), "0-109| 0", COVER.replace('34-35| 34 "" \n', ''), KEY, wood=['sp:silk0', 'sp:silk1'], roads=[('auto', 'DirtDark', 'rejuvenation')], steps='moss')
h.coast(2, (0, 10, 24), (11, 26, 26), (27, 37, 28), (38, 49, 27), (50, 57, 22), (58, 68, 24), (69, 79, 27), (80, 89, 30)); h.level(3, (0, 9, 15), (10, 25, 3), (48, 61, 4), (70, 89, 6), (84, 89, 20)); h.level(4, (0, 7, 8), (72, 89, 3))
h.level(1, (0, 6, 34), (66, 89, 36)); h.settle(); h.flight(30, 28, 3, 2, 'moss')
h.planks(61, 10, 67, 11, 'pier'); h.planks(52, 45, 59, 47, 'pier'); h.planks(39, 76, 41, 84, 'pier')
h.house('gl_shed', 70, 51)
for n, x, y in (('pf_shrine', 9, 4), ('pf_wlamp', 17, 8), ('pf_g_tree6', 20, 1), ('pf_g_tree4', 48, 12), ('pf_g_tree4p', 75, 3), ('pf_g_tree6', 34, 50), ('pf_g_tree4', 3, 39), ('pf_g_tree4p', 61, 60), ('pf_g_tree6', 15, 88), ('pf_g_tree4', 82, 60), ('pf_g_tree4p', 1, 72), ('pf_g_tree4', 47, 84), ('pf_g_tree2', 81, 38),
                ('pf_p_web', 35, 30), ('pf_p_web1', 28, 28), ('gw_cocoons', 27, 33), ('gw_cocoons', 35, 38), ('gw_rack', 12, 74), ('gw_rack', 7, 80), ('gw_spool', 64, 53), ('pf_p_web', 17, 79), ('gw_cocoons', 9, 74), ('gw_cocoons', 14, 78), ('gw_drape0', 47, 1), ('gw_drape1', 42, 1), ('gw_drape0', 33, 19), ('gw_drape1', 26, 44), ('gw_drape0', 60, 42), ('gw_drape1', 23, 54), ('gw_drape0', 42, 94),
                ('pf_p_strand_w', 13, 65), ('pf_p_strand_w', 25, 60), ('pf_p_strand_w', 44, 88), ('nt_log', 41, 77), ('nt_stump_big', 79, 80), ('pf_signpost', 43, 102), ('nt_boulder', 60, 7), ('nt_log', 73, 72), ('pf_p_web', 77, 83)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
