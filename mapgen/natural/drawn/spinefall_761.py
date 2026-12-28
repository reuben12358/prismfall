"""Spinefall Gorge (761).  The idea: the river comes down a backbone.  The bones lie under the water the whole length of the gorge and break the surface every few paces, dead straight,
and wherever there's a joint there's a fall.  Everything else on the map is the two sides of the hole it's cut.  0 the bottom water, 3 the middle, 7 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-89| 0 #*72
// ----- the top
0-17| 24 .*24
1-6| 20 .*8
12-17| 46 .*14
// ----- west shelf
17-22| 11 .*7
23-36| 5 .*23
37-48| 10 .*9
43-47| 3 .*22
// ----- the dry cave behind the fall
23-28| 28 .*13
// ----- east shelf
18-30| 52 .*9
29-45| 48 .*19
45-52| 50 .*16
42-48| 36 .*18
// ----- across the middle
45-48| 14 .*34
// ----- the lower banks
48-72| 21 .*9
64-73| 36 .*14
68-72| 20 .*32
72-83| 13 .*14
73-80| 0 .*20
82-88| 16 .*30
// ----- the river, top to bottom
7-15| 30 ~*13
12-14| 27 ~*18
16-22| 30 ~*12
29-34| 29 ~*13
35-41| 27 ~*16
42-44| 25 ~*17
49-52| 27 ~*16
53-63| 30 ~*13
64-68| 29 ~*15
73-84| 25 ~*17
// ----- the road
0-11| 34 _*5
9-11| 38 _*20
9-31| 55 ____
31-34| 50 _*10
34-46| 48 ____
45-47| 14 _*36
45-72| 22 ____
69-71| 25 _*26
72-78| 21 _____
74-78| 0 _*22
85-88| 36 ____
9-11| 14 .
17-31| 14 ___
31-46| 14 ___
// ----- what lives on a cliff
26-28| 6 a*6
31-34| 8 a*5
40-42| 10 a*4
38-41| 52 a*5
50-51| 53 a*7
13-15| 47 a*6
3-5| 42 a*5
56-59| 26 a*4
66-67| 40 a*6
79-81| 17 a*6
86-87| 21 a*7
'''
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(72, 90, 60, rock('bone'), "0-89| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
Y, X = np.mgrid[0:90, 0:72]; g = h.c != '#'; h.wild[:] = False
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
scarp(3, 3, (0, 45, 49), (46, 71, 53)); scarp(7, 4, (0, 71, 17))
d = ND.distance_transform_cdt(~np.pad(g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = h.ht + np.minimum(d, 4); h.ridges = True; h.settle(); h.wild = ~g & (d >= 4)
h.flight(14, 17, 3, 4, 'bone'); h.flight(55, 17, 4, 4, 'bone'); h.flight(22, 49, 4, 3, 'bone')
h.planks(28, 9, 44, 11, 'pier'); h.planks(23, 45, 43, 47, 'pier'); h.planks(28, 69, 44, 71, 'pier')
for y in (7, 13, 21, 30, 34, 38, 42, 53, 57, 61, 65, 74, 78, 82): h.put('x_boulder_salt', 34, y)       # the bones of it, joint by joint
for y in (31, 35, 39, 54, 58, 62, 75, 79): h.put('pf_whalebone', 32, y); h.put('pf_whalebone', 37, y)
h.put('pf_minemouth', 58, 37); h.raws += [(1, 59, 39, 22778), (2, 59, 39, 0)]
for n, x, y in (('x_dead_bone', 7, 23), ('x_dead_bone', 20, 24), ('x_dead_bone', 9, 37), ('x_dead_bone', 62, 34), ('x_dead_bone', 53, 24), ('x_dead_bone', 48, 12), ('x_dead_bone', 25, 12), ('x_dead_bone', 17, 73), ('x_dead_bone', 41, 82), ('x_dead_bone', 63, 48), ('x_dead_bone', 26, 61), ('x_dead_bone', 3, 42), ('x_dead_bone', 44, 63)): h.put(n, x, y)
for n, x, y in (('pf_signpost', 32, 5), ('pf_signpost', 56, 44), ('pf_signpost', 6, 73), ('wr_tent_bone', 47, 65), ('sh_campfire', 46, 69) if 0 else ('fw_brazier', 46, 67), ('hb_crates4', 48, 71), ('hb_barrel2', 49, 66), ('fw_brazier', 30, 24), ('fw_brazier', 38, 24), ('fw_brazier', 56, 38), ('fw_brazier', 62, 38), ('wr_bones1', 26, 5), ('wr_bones1', 60, 50), ('wr_bones0', 9, 30), ('nr_colfall', 53, 28), ('nr_colfall', 24, 66), ('x_boulder_salt', 22, 4), ('x_boulder_salt', 44, 6), ('x_boulder_salt', 25, 33), ('x_boulder_salt', 10, 44), ('x_boulder_salt', 46, 43), ('x_boulder_salt', 63, 38), ('x_boulder_salt', 40, 66), ('x_boulder_salt', 12, 78), ('x_boulder_salt', 27, 87), ('x_boulder_salt', 58, 30)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
