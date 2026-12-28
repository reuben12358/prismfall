"""Wormwood Lea (634).  The idea: a meadow that's mostly water.  The river goes down one side, three pools lie along the other, and the road runs on the dry strip between them.
Where the pools have been over the grass it's grey.  0 the lea, 3 the still-keeper's bank and the leaf-stone bank."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-53| 0 #*76
// ----- the road, north to south
0-3| 34 .*9
3-16| 32 .*12
16-34| 28 .*17
34-52| 29 .*15
50-53| 34 .*9
// ----- the still-keeper's bank
7-20| 9 .*18
// ----- the water meadow
24-30| 8 .*22
30-38| 6 .*24
38-46| 0 .*28
40-44| 0 .*17
44-51| 16 .*15
// ----- the ford, and out to the Ironway
6-15| 54 .*14
14-30| 50 .*22
18-22| 68 .*8
// ----- the leaf-stone bank
34-42| 55 .*11
45-51| 42 .*18
// ----- the river
0-4| 45 ~*5
5-7| 44 ~*8
8-10| 42 ~*11
11-16| 42 ~*12
17-22| 44 ~*8
23-26| 45 ~*7
27-31| 43 ~*8
32-37| 42 ~*9
38-46| 42 ~*10
47-53| 43 ~*9
// ----- the pools
30| 16 ~*6
31-32| 14 ~*9
33-35| 11 ~*13
36-37| 12 ~*11
44| 19 ~*7
45-48| 17 ~*10
49-50| 19 ~*8
// ----- grass, and where the pools have been
24-25| 21 .
30-33| 26 w*6
38| 13 w*10
10-13| 35 .
20-24| 32 l*5
8-11| 61 l*6
24-27| 59 l*8
45-47| 5 w*7
17-18| 11 l*8
44-47| 31 .
36-39| 58 l*5
50-51| 48 w*7
// ----- the road
0-12| 36 ____
12-20| 34 ____
19-20| 34 _*10
19-20| 52 _*24
20-41| 33 ____
38-53| 36 ____
39-42| 33 _*7
41-42| 0 _*36
14-24| 20 ____
23-26| 20 _*4
26-27| 20 _*13
// ----- reeds, flowers, hedges
30| 14 v
34| 25 v
46| 28 v
38| 23 v
15| 41 v
28| 41 v
44| 53 v
8| 43 v
6| 33 fff
15| 56 fff
28| 53 .
49| 33 .
43| 3 fff
13| 9 hhh
29| 52 hhh
'''
KEY = dict(f=[4939, 4941, 5639], v='nt_reed1', w='tg_ash', l='tg_lime')
h = Sketch(76, 54, 53, rock('chalk'), "0-53| 0", COVER, KEY, wood=['tr_oak', 'tr_oak2', 'nt_olive'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for i in range(3): h.level(3 - i, (0, 27 + i, 20 + i)); h.raise_(3 - i, h.box(54 - i, 33 - i, 75, 42 + i))
h.level(4, (0, 7, 9), (8, 27, 5)); h.settle(); h.flight(20, 20, 4, 3, 'chalk'); h.flight(56, 42, 4, 3, 'chalk')
h.planks(43, 18, 53, 21, 'pier'); h.planks(41, 47, 53, 49, 'pier')
h.house('gl_cot', 16, 12); h.house('gl_shed', 65, 16)
for n, x, y in (('cv_pump', 21, 10), ('cv_pump', 24, 10), ('hb_crates4', 23, 14), ('pf_signpost', 34, 4), ('pf_signpost', 61, 17), ('pf_signpost', 9, 44), ('pf_signpost', 34, 49), ('pf_shrine', 7, 38), ('hb_barrel2', 19, 11), ('pf_minemouth', 57, 13), ('eb_intake', 52, 46), ('wr_tripod', 36, 26), ('wr_tally', 30, 24) if 0 else ('hb_boxes', 37, 28), ('nt_log', 28, 35), ('x_boulder_grey', 13, 25), ('x_boulder_grey', 66, 24), ('x_boulder_grey', 25, 43), ('pf_stonebench', 32, 15), ('hb_boat1', 46, 33), ('nt_stump_big', 70, 24)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
