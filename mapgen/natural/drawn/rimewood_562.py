"""The Rimewood (562).  The idea: the oldest trees in the world froze standing, and one of them fell across the river.  The giants hold the map up like pillars, everything
smaller fills in between, and the one way over is along the trunk that came down.  0 the low wood, 2 the river's banks and the lodge, 4 behind the Loom."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 #*48
// ----- the north bank
0-6| 11 .*8
0| 11 # 16 ###
5-10| 12 .*15
7-10| 24 .*8
8-11| 30 .*12
6-8| 36 .*6
11-13| 40 .*7
11-12| 17 .*9
// ----- the south bank
20-26| 24 .*21
20-24| 8 .*18
20-22| 1 .*8
20-24| 45 .
23-26| 45 ..
24| 47 .
26| 47 .
25-31| 9 .*24
25-29| 1 .*8
27| 46 .
47| 36 .*9
23-25| 13 #*6
25-28| 29 #*6
30-37| 32 .*7
35-37| 38 .*9
40-46| 36 .*10
37-40| 44 ...
37-39| 15 .*20
// ----- the lodge
41-44| 1 .*16
31-33| 2 .*8
33-40| 8 .*7
// ----- the low wood
45-50| 12 .*21
47-49| 26 .*8
50-55| 24 .*9
// ----- the river
13| 26 ~*13
14| 16 ~*25
15| 1 ~*46
16-18| 0 ~*47
12-18| 47 .
19| 0 ~*30 43 ~~~
20| 6 ~*9 26 ~~~
// ----- the frozen pond, with the island in it
30| 18 %*10
31-32| 17 %*13
33-34| 18 %*14
35| 20 %*12
36| 22 %*8
32-33| 26 ..
34| 26 .
// ----- roads
0-4| 13 ___
4-7| 14 ___
6-8| 16 _*7
8-10| 21 _*5
9-10| 26 _*7
9-11| 24 __
21-24| 24 ____
23-24| 28 _*14
25-28| 21 _*6
27-28| 10 _*13
28-41| 10 ___
41-42| 4 _*8
41-47| 12 ___
46-48| 14 _*7
48-49| 20 _*7
49-52| 25 ____
51-55| 26 ___
// ----- long grass
24-26| 36 "*6
41-43| 37 "*3
47-49| 28 "*4
35-37| 40 "*5
22-23| 12 "*7
38-39| 27 .
// ----- hedges
2| 17 .
9| 13 hh
20| 33 .
21| 10 .
29| 24 hhh
38| 16 hhh
45| 24 hhh
50| 19 hhh
31| 3 hh
// ----- by hand
26| 17 T
23| 33 P
34| 34 P
43| 43 P
37| 22 P
50| 15 P
10| 17 P
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(48, 56, 52, rock('ice'), "0-55| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Frozen Pond', 'pf'))
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(47, b + i), y + i) for a, b, y in runs])
scarp(2, 2, (0, 9, 46), (10, 22, 43), (23, 34, 40), (35, 47, 48)); h.level(3, (0, 8, 9), (19, 47, 5)); h.level(4, (0, 7, 8), (20, 47, 4)); h.settle()
h.flight(12, 43, 3, 2, 'ice'); h.keep(562, (24, 11, 25, 21), (40, 19, 42, 19))
h.house('ch_chalet_b', 4, 40)
for n, x, y in (('pf_g_elder_ice', 25, -3), ('pf_g_tree6_ice', 2, 2), ('pf_g_tree4_ice', 41, 1), ('pf_g_tree6_ice', 39, 27), ('pf_g_tree4_ice', 1, 46), ('pf_g_tree4_ice', 40, 49), ('pf_g_tree2_ice', 17, 38), ('pf_g_tree4_ice', 14, 50),
                ('pf_wlamp', 16, 2), ('pf_wlamp', 29, 51), ('pf_wlamp', 42, 9), ('fw_wood', 26, 25), ('fw_brazier', 15, 27), ('fw_wood', 9, 41), ('fw_sled', 10, 45), ('fw_rack', 2, 42), ('pf_p_loom', 33, 9), ('nt_log', 37, 11), ('pf_p_strand_w', 31, 9), ('pf_p_strand_w', 35, 10), ('ck_boulder', 30, 30), ('x_boulder_ice', 38, 21), ('fw_floe0', 8, 17), ('fw_floe1', 13, 16), ('fw_floe0', 30, 15), ('fw_floe1', 36, 17), ('fw_floe0', 19, 18), ('fw_stone', 15, 40)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
