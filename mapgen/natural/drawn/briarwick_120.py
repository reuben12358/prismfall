"""Briarwick (120), the weavers' village.  The idea: nobody cut anything down.  The guild, the gym, the lantern house, the cutter's house are inside living trees, and the
village stands where the light gets in between them.  The oldest tree is on the shelf above, straight up the street from the south gate, so you see it from everywhere.
0 the green, the streets and the river, 1 and 2 the shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*72
// ----- the shelf
0-4| 50 .*9
5-7| 46 .*12
8-13| 40 .*13
6-13| 18 .*24
14| 34 .*8 20 ....
// ----- the village
15-18| 20 .*20
19-22| 18 .*42
23-28| 13 .*56
28| 10 .*4
29-37| 10 .*61
38-41| 11 .*4
38-44| 13 .*48
45-54| 20 .*42
55-59| 22 .*42
60-61| 23 .*8 32 .*10
62-63| 32 .*7
13-22| 58 .*8
// ----- the far bank
28-36| 3 .*5
37-56| 5 ...
// ----- the river
0-3| 9 ~~~
4-13| 10 ~~~
14-19| 9 ~~~
20-23| 8 ~~~
24-28| 7 ~~~
29-35| 7 ~~~
36-39| 8 ~~~
40-43| 9 ~*4
44-45| 9 ~*7
46-47| 8 ~*11
48-50| 8 ~*13
51-52| 9 ~*9
53-56| 9 ~*4
57-63| 9 ~~~~
// ----- streets
0-3| 52 ____
3-5| 51 ____
5-7| 49 ____
7-9| 46 _*5
9-11| 42 _*6
11-12| 34 _*11
12-13| 21 _*17
9-12| 25 ___
16-20| 35 ___
18-20| 35 _*5
19-25| 38 ___
24-28| 37 ____
15-18| 21 __
17-19| 21 _*5
19-21| 25 _*11
30-32| 11 _*60
27-30| 16 ___
28-37| 35 _*16
26-28| 46 ___
24-30| 59 ___
33-37| 51 ___
37-44| 53 ___
43-44| 53 _*13
36-63| 35 ___
44-46| 28 _*9
51-53| 41 ___
53-55| 41 ___
55-57| 27 _*10
56-58| 35 _*18
52-56| 53 ___
33-43| 18 __
42-44| 18 _*8
// ----- hedges, beds, gardens
8| 19 hh
6-7| 18 ff
10-11| 28 ff
7| 43 hhh
11| 49 hh
2| 50 h
6| 58 .
17| 27 hhh
18| 28 ff
16| 30 hh
22-23| 32 T
17| 42 hhhh
18| 45 ff
21| 27 .
23| 21 .
24| 31 hh
26-27| 31 ff
22| 53 hh
27-28| 43 hh
27| 53 hhh
28| 53 ff
34| 22 hhhh
35| 22 ffff
36| 22 hhhh
37-38| 23 .
38| 32 hh
40| 32 ff
41| 32 hh
35| 30 .
45-46| 39 hhh
47| 39 .
48-49| 47 ffff
50| 47 hhhh
46| 47 hh
48| 56 ffff
49| 64 .
51| 32 hhh
52| 32 ff
47| 22 hh
48| 30 .
51| 23 .
58| 23 hh
57| 54 hhhh
59| 41 hh
60| 40 ffff
61| 32 h
34| 63 .
36| 63 ff
24| 63 h
28| 63 .
18| 58 hh
20| 63 ff
14| 60 h
21| 47 h
38| 47 .
39| 45 ff
// trees by hand
18| 32 T
27| 14 T
35| 28 T
39| 29 T
45| 49 T
53| 49 T
58| 24 T
36| 47 .
25| 54 T
20| 56 T
31| 4 T
44| 6 T
50| 6 .
56| 60 .
// reeds
37| 12 v
44| 17 v
51| 19 v
46| 7 v
54| 14 v
23| 12 v
'''
KEY = dict(T='tr_oak2', f=[4939, 4941], v='nt_reed1')
h = Sketch(72, 64, 53, EARTH, "0-63| 0", COVER, KEY, wood=['tr_oak2'], roads=[('auto', 'DirtDark', 'rejuvenation')], steps='red')
h.coast(2, (0, 14, 11), (15, 30, 13), (31, 41, 14), (42, 51, 14), (52, 57, 12), (58, 71, 9)); h.level(3, (0, 17, 4), (60, 71, 4)); h.level(4, (0, 6, 2), (64, 71, 1)); h.settle()
h.flight(21, 13, 2, 2, 'red'); h.flight(35, 14, 3, 2, 'red')
h.planks(5, 29, 11, 32, 'pier')
h.put('pf_g_elder', 30, 1); h.house('pf_g_tree6', 17, 26); h.house('pf_g_tree4', 26, 8); h.house('pf_g_tree4', 60, 23); h.house('pf_g_tree4', 42, 50); h.house('red_care', 47, 25); h.house('blue_mart', 29, 43); h.put('sh_big', 55, 34); h.put('pf_g_tree2', 39, 27)
h.house('gl_shed', 66, 26); h.house('gl_shed', 51, 40); h.house('gl_cot', 27, 55)
h.porch(57, 43, 3, 3); h.porch(62, 43, 3, 3)
h.keep(120, (22, 22, 28, 28), (51, 51, 63, 55)); h.lay(120, 36, 36, 42, 38, skip={4852, 4853, 4854, 4838}); h.lay(120, 63, 29, 70, 33, skip={4852, 4853, 4854, 4838})
for n, x, y in (('pf_shrine', 19, 6), ('pf_signpost', 51, 3), ('pf_signpost', 21, 7), ('pf_signpost', 40, 11), ('pf_signpost', 38, 57), ('pf_morris', 38, 29), ('gw_rack', 14, 33), ('gw_spool', 15, 39), ('pf_p_vat_r', 13, 34), ('pf_p_vat_b', 14, 36), ('pf_p_vat_y', 13, 39), ('hb_rugline', 20, 26),
                ('pf_stall0', 33, 28), ('pf_stall4', 43, 38), ('pf_well', 43, 41), ('pf_g_tree2', 57, 6), ('pf_g_tree4p', 46, 50), ('pf_g_tree4', 65, 13), ('pf_g_tree2', 14, 7), ('pf_logbench', 43, 33), ('pf_logbench', 36, 33), ('pf_stonebench', 39, 20), ('sh_crates', 51, 24), ('gw_drape0', 42, 24), ('gw_drape1', 33, 24), ('hb_washline', 30, 53), ('hb_barrel2', 34, 54)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
