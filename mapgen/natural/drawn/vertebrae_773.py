"""The Vertebrae (773).  The idea: it's a stair, and every step of it is a bone.  Round stone drums as wide as a village, one on top of another, each a bit off the last one's middle,
and you go up over the edge of one and across it to the edge of the next.  0 the trailhead, 4 to 12 the drums, 12 Cragholm's rim."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-119| 0 .*64
// ----- the road, drum to drum
0-29| 30 _*5
29-49| 30 _*5
49-60| 30 _*5
56-60| 0 _*50
59-73| 44 ____
70-72| 30 _*15
70-87| 30 _*5
84-87| 14 _*18
86-101| 16 ____
99-102| 16 _*18
101-119| 30 _*5
// ----- tarns standing on the bones
12-14| 7 ~*12
15-19| 9 ~*13
20-22| 12 ~*9
12-19| 43 ~*13
39-47| 16 ~*13
39-47| 36 ~*13
73-80| 14 ~*13
74-80| 36 ~*13
107-110| 19 ~*8
107-110| 39 ~*8
// ----- what holds on up here
6-8| 23 a*5
8-10| 40 a*6
24-26| 24 a*4
52-54| 20 a*7
53-55| 37 a*6
58-59| 52 a*4
85-88| 13 .
88-89| 24 a*5
83-85| 48 a*5
100-102| 38 a*6
113-115| 22 a*5
114-116| 37 a*5
68-69| 32 a*6
'''
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(64, 120, 60, rock('bone'), "0-119| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='n', hedge='char', ground=G4)
Y, X = np.mgrid[0:120, 0:64]
def drum(cx, cy, rx, ry, top, n=4):
    """one bone: a round flat top, n lines down to the one it stands on"""
    for i in range(n): h.raise_(top - i, ND.binary_opening(np.pad(((X - cx) / (rx + i)) ** 2 + ((Y - cy) / (ry + i)) ** 2 <= 1, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6] if n else None)
def edge(top, *runs):
    for i in range(4): h.level(top - i, *[(max(0, a - i), min(63, b + i), y + i) for a, b, y in runs])
edge(4, (0, 5, 89), (6, 12, 91), (13, 24, 93), (25, 40, 94), (41, 52, 93), (53, 58, 91), (59, 63, 89))
edge(8, (0, 4, 61), (5, 12, 63), (13, 22, 65), (23, 41, 66), (42, 52, 65), (53, 59, 63), (60, 63, 61))
edge(12, (0, 5, 25), (6, 11, 27), (12, 18, 29), (19, 44, 30), (45, 52, 29), (53, 58, 27), (59, 63, 25)); h.settle()
for cx, cy, rx, ry, top in ((9, 2, 11, 5, 16), (55, 2, 10, 4, 16), (5, 37, 7, 5, 12), (58, 36, 7, 5, 12), (7, 73, 5, 6, 8), (57, 76, 6, 6, 8), (2, 104, 4, 7, 4), (59, 106, 6, 7, 4), (47, 87, 4, 3, 8) if 0 else (59, 88, 4, 3, 8) if 0 else (60, 53, 0, 0, 0)):
    if rx: drum(cx, cy, rx, ry, top)
h.ridges = True; h.settle(); h.wet &= h.ht % 4 == 0
h.flight(30, 30, 5, 4, 'bone'); h.flight(44, 65, 4, 4, 'bone'); h.flight(16, 93, 4, 4, 'bone')
h.planks(29, 38, 35, 48, 'pier'); h.planks(29, 73, 35, 81, 'pier')
for x, y in ((28, 8), (36, 8), (28, 18), (36, 18), (28, 26), (36, 26), (28, 51), (36, 51), (28, 58), (36, 58), (28, 70), (36, 69), (28, 84), (36, 84), (28, 104), (36, 104), (28, 113), (36, 113)): h.put('pf_whalebone', x, y)
for n, x, y in (('pf_signpost', 28, 4), ('pf_signpost', 6, 55), ('pf_signpost', 28, 116), ('lm_statue', 23, 21), ('lm_statue', 39, 21) if 0 else ('lm_pylon', 38, 4), ('lm_pylon', 25, 4), ('lm_gen', 39, 86), ('lm_pylon', 44, 83), ('wr_tent_bone', 37, 87), ('hb_crates4', 10, 84), ('hb_crane', 7, 83), ('fw_brazier', 48, 58) if 0 else ('nr_colfall', 49, 60), ('fw_brazier', 30, 63) if 0 else ('fw_brazier', 14, 91), ('fw_brazier', 20, 91), ('fw_brazier', 43, 63), ('fw_brazier', 48, 63), ('fw_brazier', 29, 28), ('fw_brazier', 35, 28),
                ('x_boulder_salt', 20, 11), ('x_boulder_salt', 50, 10), ('x_boulder_salt', 14, 24), ('x_boulder_salt', 53, 23), ('x_boulder_salt', 14, 42), ('x_boulder_salt', 50, 42), ('x_boulder_salt', 24, 57), ('x_boulder_salt', 8, 51), ('x_boulder_salt', 40, 51), ('x_boulder_salt', 24, 69), ('x_boulder_salt', 50, 79), ('x_boulder_salt', 27, 90), ('x_boulder_salt', 44, 99), ('x_boulder_salt', 14, 112), ('x_boulder_salt', 48, 112),
                ('x_dead_bone', 18, 23), ('x_dead_bone', 45, 22), ('x_dead_bone', 11, 49), ('x_dead_bone', 55, 56), ('x_dead_bone', 9, 79), ('x_dead_bone', 50, 67), ('x_dead_bone', 41, 100), ('x_dead_bone', 50, 98), ('x_dead_bone', 11, 115), ('x_dead_bone', 50, 115), ('x_dead_bone', 19, 5) if 0 else ('x_dead_bone', 44, 11) if 0 else ('x_dead_bone', 39, 12), ('wr_bones0', 26, 10), ('wr_bones1', 41, 55), ('wr_bones0', 25, 87)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
