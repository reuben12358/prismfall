"""The Briarway (693).  The idea: a straight royal drive between clipped hedges, with the wild blossom wood pushed back behind them on both sides.  The nearer Verdance, the more of
it is clipped: rough verges at the falls' end, then beds, then a parterre under the Kingsgate.  0 the foot, 3 the middle, 6 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-119| 0 #*72
// ----- the drive and its verges, south end
98-119| 27 .*18
88-99| 32 .*25
92-100| 26 .*10
// ----- the pond walk
84-97| 27 .*8
// ----- the tea-house terrace
65-87| 28 .*20
67-76| 15 .*44
74-78| 24 .*24
// ----- the crossroads
41-62| 27 .*22
41-48| 11 .*24
46-61| 9 .*16
50-60| 0 .*14
52-60| 0 .*27
42-46| 41 .*8
// ----- the beds under the gate
19-29| 9 .*52
0-19| 29 .*18
27-41| 22 .*30
30-41| 28 .*20
// ----- the drive itself
0-119| 34 _*5
54-59| 0 _*34
23-25| 39 _*8
95-97| 39 _*8
70-71| 26 _*8
70-71| 39 _*10
// ----- the pond
90-91| 15 ~*11
92-96| 15 ~*12
97-98| 17 ~*9
99| 19 ~*6
43-44| 51 ~*7
45-46| 50 ~*9
47-49| 51 ~*7
// ----- long grass where nobody clips
100-105| 28 "*4
107-111| 40 "*4
89-91| 41 "*8
93-94| 48 "*7
72-75| 50 p*7
67-69| 15 .
73-75| 17 p*6
45-48| 13 p*7
58-60| 16 .
20-22| 13 p*6
26-28| 51 p*7
// ----- the parterre: beds between clipped hedges
2-3| 30 e.e
31-32| 24 r*4
31-32| 44 r*4
35-36| 24 g*4
35-36| 44 g*4
39-40| 24 v*4
39-40| 44 v*4
44-45| 28 r*4
48-49| 28 g*4
52| 41 v*5
64| 30 ffff
64| 39 ffff
78-79| 29 .
81| 29 ffff
81| 40 ffff
85| 29 ffff
85| 40 ffff
// ----- the hedges of the drive
5-12| 32 hh
5-12| 39 hh
14-18| 32 hh
14-18| 39 hh
27-28| 32 hh
27-28| 39 hh
61| 30 .
100-114| 32 hh
100-114| 39 hh
86-90| 32 hh
86-90| 39 hh
99| 32 .
104| 32 ..
104| 39 ..
92| 25 w
96| 27 w
45| 59 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', r='tg_red', g='tg_gold', l='tg_lime', v='tg_violet', p='tg_pink', e='pf_stonebench')
h = Sketch(72, 120, 53, rock('chalk'), "0-119| 0", COVER.replace("2-3| 30 e.e\n", ""), KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(3, 3, (0, 12, 81), (13, 48, 79), (49, 71, 82)); scarp(6, 3, (0, 14, 36), (15, 52, 33), (53, 71, 30)); h.settle()
for y in (33, 79): h.flight(34, y, 5, 3, 'chalk')
h.house('sh_cot', 53, 24) if 0 else h.house('gl_cot', 57, 23); h.house('gl_cot', 20, 69)
h.put('gt_tower', 30, 0); h.put('gt_tower', 40, 0); h.put('pf_lacearch', 33, 13); h.put('pf_lacearch', 33, 63); h.put('pf_lacearch', 33, 105)
h.put('pf_fountain', 43, 54); h.put('pf_morris', 11, 22)
for n, x, y in (('pf_roadstone', 31, 12), ('pf_roadstone', 41, 41), ('pf_roadstone', 31, 74), ('pf_roadstone', 41, 102), ('pf_signpost', 31, 53), ('pf_signpost', 31, 114), ('pf_stonebench', 30, 20), ('pf_stonebench', 42, 20), ('pf_stonebench', 29, 94), ('pf_stonebench', 43, 98), ('pf_stonebench', 42, 77), ('pf_stonebench', 48, 58), ('gl_tables', 24, 72) if 0 else ('pf_logbench', 24, 72), ('pf_wlamp', 33, 18), ('pf_wlamp', 39, 18), ('pf_wlamp', 33, 36), ('pf_wlamp', 39, 36), ('pf_wlamp', 33, 50), ('pf_wlamp', 39, 50), ('pf_wlamp', 33, 82), ('pf_wlamp', 39, 82), ('pf_wlamp', 33, 97), ('pf_wlamp', 39, 113),
                ('lm_statue', 25, 22), ('lm_statue', 45, 26), ('lm_statue', 24, 46) if 0 else ('lm_statue', 26, 59), ('hb_boat1', 18, 94), ('nt_log', 45, 105), ('x_boulder_grey', 28, 109), ('x_boulder_grey', 53, 88), ('nr_col', 33, 32), ('nr_col', 39, 32), ('nr_col', 33, 78), ('nr_col', 39, 78)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
