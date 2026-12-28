"""Ferrow's Landing (100), "Elowen's Door on the Sea", the first place you set foot.  The idea: everything looks at the water.
1 the quay and the sea, 2 a planted strip, 3 the square and the lane north, 4 another strip, 5 the two shelves above it: the Center west, Larch's station east.
You come up the pier, the steps are either side of the wall, the anchor stands on the pier's line, and the road goes on straight past it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
LEVELS = """
0-3| 5:25 4:28 3:44 4:45 5
4-5| 5:27 4:29 3:44 4:45 5
6| 5:28 4:30 3:43 4:45 5
7| 5:29 4:30 3:42 4:44 5
8-15| 5:29 4:30 3:42 4:43 5
16-17| 5:29 4:30 3:42 4:49 5
18| 4:10 5:29 4:30 3:47 4:60 5
19| 4:10 5:21 4:30 3:47 4:60 5
20| 4:30 3:58 4
21| 3:9 4:21 3:60 4
22-34| 3
35| 3:29 2:44 3
36| 3:18 2:52 3
37| 3:18 2:29 1:44 2:53 3
38-42| 3:18 2:19 1:52 2:54 3
43-44| 3:18 2:19 1:53 2:55 3:62 2
45| 3:9 2:19 1:54 2
46| 3:8 2:10 1
47| 3:6 2:9 1
48| 2:8 1
49-59| 1
"""
COVER = """
0-3| 0 #*28 44 #*24
4-8| 0 #*20 28 ## 44 #*7 57 #*11
9-11| 0 #*11 15 # 29 ## 42 ## 57 #*11
12-15| 0 #*11 28 ## 42 ## 58 #*10
16-17| 0 #*9 60 #*8
18-20| 0 #*7 62 #*6
21-24| 0 #*7
25-34| 0 #*3
35-46| 0 ##
47| 0 #
5-7| 22 ####
0| 29 h. 31 _*5 36 .hf##T
1| 29 h. 31 _*5 36 .
2-3| 29 h. 31 _*5
4| 29 .. 31 _*5 
5-6| 30 .. 32 _*5
7| 30 .. 32 _*5 37 .,
8| 32 _*5 40 _*2
7| 40 _*2
9| 30 h 33 _*5 38 .__
10| 34 _*4 38 _*3
11| 35 _*4
12-16| 35 _*4
17| 32 __ 35 _*4
18| 32 _*7
19-21| 34 _*4
22| 33 _*4
23| 32 _*5
24| 31 _*7
25-26| 28 _*13
27-32| 24 _*19
33| 23 _*21
31-32| 43 _*25
30| 44 _*24
33-34| 46 _*4
35| 24 ,^^^ 47 ^^^
36| 25 ___ 46 ____
37| 25 ^^^ 47 ^^^
34| 24 _*4
31-32| 18 _*6
31| 11 _*3
33-34| 8 __
32| 8 __ 11 __
34| 8 _*12
33| 18 __
35-39| 8 __
40-42| 5 _*5
43| 5 _*10
42| 13 __
15| 12 __
16| 12 _*6 24 __ 53 __
17| 13 _*13
18| 24 ^^ 45 _*9
19| 24 __
20| 24 ^^
21-22| 24 __
23-24| 24 __ 
12-14| 53 __
15| 45 ^^ 53 __
16| 45 __
17| 45 ^^
16-17| 47 __
15-17| 47 ..
18-20| 45 __
21-22| 43 __
23-24| 40 _*4
// the quay
38-47| 19 s*33
43-47| 52 s
48| 19 ~*34
47| 9 ~*10 53 ~*15
46| 10 ~*9 53 ~*15
49-59| 0 ~*68
48| 8 ~*60
// the lane
1| 28 P
3| 28 P
6-11| 30 h
0| 36 hh.T.f.T
7| 38 ff 41 h
12| 41 h
14| 40 T
17| 40 T
19| 42 T
20| 29 hh
21| 30 .T 38 .hh
22| 28 hh
// the west shelf
0-9| 0 #*21
7-9| 21 .
10-11| 0 #*11 15 #*2 20 h
12-17| 0 #*10
12-13| 20 h
16| 10 hh 19 hhff 26 ffhh
17| 10 hhh 19 hhff 26 ffhh
20| 10 hhhffhhhhhh
19| 20 hhhf 26 fhhh
21| 22 hh
22-23| 7 #*14
24| 7 ## 19 ####
23| 21 hh
25-26| 24 __
// the lighthouse and the point
25-32| 0 #*3
33-44| 0 ##
44| 3 hh...ff 12 hh 15 hh
45| 0 ## 3 , 6 h 10 hhhffhh
46| 1 , 4 hh
42| 2 hh
34-35| 8 ___
34| 13 hhffhhh
// the square
33| 29 F*15
35| 29 hhhhffhhhhhffhh
36| 19 hhhff 28 h 50 hh
// east
0-5| 45 #*23
6-8| 45 #### 57 #*11
9-11| 58 #*10
12-16| 59 #*9
17-18| 60 #*8
10| 48 hh
11| 48 ff
12| 57 ff
13| 57 ff
14| 43 hh 56 hh
15| 55 hhhh
16| 43 hh 45 __ 47 hhff 57 hh
17| 45 ^^
18| 48 hhhffhhhhhhh
20| 60 #*8
21| 60 #*8
20-21| 48 #*10
22-23| 48 #### 59 #*9
24| 50 ## 66 ##
25-27| 66 ## 50 hh
28| 46 __ 55 __ 63 __ 
29| 46 __ 50 hhff. 55 __ 57 .ffhh. 63 __ 65 hh
33| 50 hh
34| 50 hh
35| 44 hh
// the proving ring's yard
34-37| 61 +*4
33-42| 66 ##
39| 54 h 58 hhh 65 T
41| 55 hh 59 , 61 hhh
42| 60 ,
43| 56 hhff 62 hhhh
44| 58 ,
"""
KEY = dict(T='tr_oak', P='tr_pine', F=FENCE['m'], f=[5638, 5650, 5646], g=4941, r='E_rock0', l='gl_lamp')
h = Sketch(68, 60, 51, EARTH, LEVELS, COVER, KEY, wood=['tr_oak'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Gravel Spring', 'pf'), ('auto', 'Gravel Spring', 'pf'), ('auto', 'DirtDark', 'rejuvenation')], steps='red')
h.house('red_care', 24, 14); h.house('blue_ell', 11, 30); h.house('blue_mart', 46, 28); h.put('lb_lab', 50, 6); h.house('blue_flat', 22, 44); h.house('blue_shed', 44, 43); h.house('red_flat', 56, 37)
h.put('lighthouse', 3, 25); h.house('blue_cot', 14, 41); h.house('blue_flat', 40, 5); h.house('gl_shed', 32, 16); h.put('sh_small', 11, 10); h.put('sh_small', 19, 25); h.house('blue_cot', 55, 27); h.house('turn_flat', 63, 27)
h.put('pf_anchor', 32, 29)
h.rail(60, 33, 65, 38, gaps=((60, 35), (60, 36)))
# the quay: planks along the water, the pier on the line of the anchor, the Dovetail beside it
h.planks(19, 46, 52, 47, (33, 34, 35)); h.planks(33, 48, 35, 59, 'pier'); h.raws += [(1 if z == 0 else 2, x, y, t) for x, y, z, t in K.SHIP]
for n, x, y in (('hb_tubs', 32, 41), ('pf_p_net', 30, 40), ('sh_crates', 27, 39), ('hb_fish', 37, 38), ('hb_barrels', 26, 41), ('hb_boat1', 27, 43), ('sh_crates', 50, 38), ('hb_boat3', 48, 43), ('pf_p_awning', 36, 41), ('hb_boxes', 35, 39), ('hb_banner', 47, 40), ('pf_p_net', 49, 41),
                ('hb_boat1', 23, 48), ('hb_boat3', 28, 49), ('hb_boat4', 29, 53), ('hb_bollard0', 24, 47), ('hb_bollard0', 42, 47), ('hb_barrels', 47, 43), ('pf_seastack', 10, 50), ('pf_seastack2', 62, 51), ('pf_seastack2', 23, 53),
                # the square, and what people keep by their doors
                ('pf_stall0', 25, 24), ('pf_stall1', 39, 25), ('pf_signpost', 35, 8), ('pf_signpost', 28, 33), ('pf_signpost', 27, 26), ('pf_morris', 38, 26), ('pf_roadstone', 37, 46), ('pf_signpost', 54, 37), ('pf_logbench', 29, 31), ('pf_logbench', 36, 31), ('gl_lamp', 23, 30), ('gl_lamp', 43, 30), ('gl_lamp', 33, 17), ('gl_lamp', 36, 7), ('hb_washline', 48, 21), ('hb_barrel2', 28, 13), ('pf_stonebench', 3, 45),
                ('hb_cask', 50, 27), ('hb_rugline', 15, 12), ('pf_logbench', 19, 14), ('pf_well', 38, 19)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
