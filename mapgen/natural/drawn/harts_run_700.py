"""The Hart's Run (700).  The idea: a white hart cut into the hill, as long as the hill is, and under its feet a dead straight gallop with a rail down each side.  You see the hart from
anywhere on the run and it's looking the way you came from.  0 the river, 4 the run, 8 the hart's hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
HART = '''
...+...+........+...+.............
...+..++........++..+.............
...++++..........++++.............
.....++.........++................
......++..++++.++.................
.......++++++++++.................
....++++.++++++...................
..+++++++++++++...................
..+++++++++++++++.................
.......+++++++++++++++++++++......
........+++++++++++++++++++++..++.
........++++++++++++++++++++++++..
.........++++++++++++++++++++++...
.......++++++++..+++++++++++++++..
....+++++..................++++++.
..++++.......................++++.
..++...........................+++
................................++
'''.strip('\n').split('\n')
COVER = '''
0-69| 0 #*140
// ----- the hart's hill
4-23| 47 .*40
16-24| 34 .*18
20-24| 34 .*14
8-10| 68 .*20
// ----- the hill in the east
14-24| 92 .*22
14-18| 100 .*10
// ----- the run
29-40| 0 .*140
41| 4 .*90
42-43| 8 .*26
// ----- past the far gate
41-46| 95 .*35
47-49| 95 .*30
50-51| 113 .*12
// ----- the valley
56-61| 11 .*115
54-55| 24 .*84
60-65| 10 .*14
64-69| 11 .*12
61-65| 66 .*20
61-69| 112 .*13
// ----- wood at the edges of the run
29| 8 .
41-43| 40 #*16
29-30| 28 #*6
42-44| 66 #*20
// ----- the river's widening
52| 58 ~*6
53| 56 ~*22
54| 50 ~*28
55-56| 48 ~*30
57-59| 45 ~*34
60-61| 44 ~*30
62| 46 ~*24
63| 50 ~*10
// ----- the ride itself
33-35| 0 _*140
24-32| 43 ___
23-32| 96 ___
36-50| 116 ___
55-68| 116 ___
57-59| 14 _*31
57-59| 79 _*40
60-69| 14 _____
67-69| 115 _____
// ----- what grows
17-19| 37 v*5
17-20| 103 p*7
38-40| 14 "*10
38-40| 70 "*12
44-46| 100 "*8
55| 30 .
61-62| 28 p*9
61-63| 90 v*8
47-48| 118 .
// ----- odds and ends
29| 60 hhhh
29| 74 hhhh
39| 40 ffffff
39| 100 ffffff
56| 34 ffff
56| 92 ffff
30| 120 ffff
30| 8 ffff
60| 43 w
56| 79 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', p='tg_pink')
h = Sketch(140, 70, 53, rock('chalk'), "0-69| 0", COVER, KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation'), ('street', 'pale')], steps='chalk')
m = np.zeros((70, 140), bool)
for j, r in enumerate(HART):
    for i, c in enumerate(r): m[5 + j, 50 + i] = c == '+'
s2 = shapes(m); h.raws += [(1, int(x), int(y), themes.TINT['street_pale'][0] + int(s2[y, x])) for y, x in np.argwhere(m)]               # the chalk, every tile of it where it's drawn
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(139, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 20, 48), (21, 60, 46), (61, 100, 47), (101, 139, 51)); scarp(8, 4, (0, 33, 26), (34, 90, 25), (91, 114, 25), (115, 139, 27))
h.level(9, (0, 28, 14), (112, 139, 12)); h.level(10, (0, 27, 13), (113, 139, 11)); h.settle()
h.flight(43, 25, 3, 4, 'chalk'); h.flight(96, 25, 3, 4, 'chalk'); h.flight(116, 51, 3, 4, 'chalk')
h.planks(43, 57, 80, 59, 'pier')
for a, b in ((4, 41), (47, 94), (100, 136)):
    for x in range(a, b + 1): h.tile(RAIL['n'], (x, 31)) if x not in (64, 69, 75) and not 62 < x < 83 else None
for a, b in ((4, 50), (54, 94), (98, 113), (121, 136)):
    for x in range(a, b + 1): h.tile(RAIL['s'], (x, 37)) if x not in (63, 107) else None
h.house('sh_cot', 29, 31) if 0 else h.house('gl_cot', 26, 41) if 0 else None
for n, x, y in (('gt_tower', 48, 25), ('gt_tower', 88, 25), ('pf_signpost', 10, 31), ('pf_signpost', 132, 31), ('pf_signpost', 13, 62), ('pf_signpost', 114, 62), ('pf_chalkarch', 127, 30) if 0 else ('gt_tower', 135, 26), ('pf_shrine', 45, 28) if 0 else ('gt_tower', 1, 26), ('pf_hayrick', 22, 38), ('pf_hayrick', 88, 39), ('pf_hayrick', 108, 40), ('pf_wagon', 101, 38), ('pf_wagon', 32, 38), ('lm_statue', 93, 28), ('pf_stonebench', 58, 38), ('pf_stonebench', 80, 38), ('pf_stonebench', 66, 23), ('pf_stonebench', 60, 23) if 0 else ('hb_barrel2', 34, 38), ('hb_boat1', 60, 55), ('hb_boat2', 52, 61), ('x_boulder_grey', 40, 18), ('x_boulder_grey', 110, 19), ('x_boulder_grey', 122, 44), ('x_boulder_grey', 30, 55), ('x_boulder_grey', 83, 62), ('nt_log', 105, 48), ('nt_log', 20, 64),
                ('pf_wlamp', 13, 55), ('pf_wlamp', 41, 55), ('pf_wlamp', 82, 55), ('pf_wlamp', 114, 55), ('nr_col', 115, 50), ('nr_col', 119, 50)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
