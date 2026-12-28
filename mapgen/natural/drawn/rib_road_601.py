"""The Rib Road (601).  The idea: you are walking down the inside of it.  The valley is as long as the animal was, its ribs come out of the walls in pairs and stop short of the
road, and at the Rib Gate the two biggest nearly meet.  Everything the wind has left standing is the colour of bone.  0 the floor, 3 the shelf in the north-east, up to 6 the walls."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-119| 0 #*72
// ----- the head of it
0-5| 33 .*6
6-14| 26 .*15
15-19| 25 .*20
20-27| 22 .*22
// ----- the terrace in the west
15-18| 10 .*10
18-27| 18 .*8
// ----- the throat
27-31| 15 .*21
32-36| 14 .*16
36-47| 13 .*13
// ----- out to the Highwold
46-52| 3 .*26
48-51| 0 .*30
52-56| 20 .*18
// ----- the big hollow
56-60| 25 .*26
58-73| 27 .*41
56-61| 44 .*26
70-78| 46 .*24
76-79| 60 .*12
// ----- the bench
55-58| 10 .*8
58-69| 11 .*7
69-75| 12 .*18
74-78| 18 .*20
// ----- the long straight
74-116| 32 .*9
88-99| 26 .*18
100-109| 31 .*13
117-119| 33 .*6
110-116| 28 .*12
// ----- the drift, and the lookout
89-93| 13 .*7
93-99| 14 .*14
103-109| 40 .*14
92-104| 47 .*11
// ----- the shelf in the north-east, up its own steps
21-34| 48 .*21
34-42| 46 .*9
46-57| 45 .*5
// ----- what grows
9-11| 28 a*5
22-25| 36 a*6
31-34| 17 a*5
53-55| 27 a*6
62-65| 60 a*7
71-72| 30 a*7
83-87| 33 a*3
94-97| 37 a*6
105-107| 43 a*8
25-27| 60 a*6
22-23| 50 a*6
95-97| 48 a*4
'''
KEY = dict(a='tg_straw')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(72, 120, 56, rock('bone'), "0-119| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='bone', shade='e', hedge='dry', ground=DIRT)
g = h.c != '#'; up = g & h.box(44, 20, 70, 42); h.wild[:] = False; valley(h, 6, g & ~up); h.ht[up] = 3; h.ridges = True
Y, X = np.mgrid[0:120, 0:72]
def rib(pts, w=3.0, top=2):
    """one rib: a bent line of bone, thick at the root and thin at the end; pts from root to tip"""
    P = np.array(pts, float); n = 40; t = np.linspace(0, len(P) - 1, n * (len(P) - 1)); q = np.stack([np.interp(t, range(len(P)), P[:, i]) for i in (0, 1)], 1)
    for k in range(top):
        m = np.zeros((120, 72), bool)
        for i, (x, y) in enumerate(q):
            r = w * (1 - .45 * i / len(q)) / 2 + .45 - k * 1.05
            if r > 0.4: m |= (X + .5 - x) ** 2 + (Y + .5 - y) ** 2 <= r * r
        h.raise_(1 + k, ND.binary_closing(m, np.ones((2, 2))) & ~up)
rib([(25, 7), (29, 8), (31, 11)]); rib([(42, 8), (39, 9), (38.5, 12)])
rib([(25, 28.5), (29, 28), (32, 30)], 3.0); rib([(46, 17), (42, 17.5), (39, 20)], 3.4)
rib([(13, 30), (17, 29.5), (20, 31)]); rib([(12, 39), (16, 39), (18, 41.5)]); rib([(27, 40), (24, 40.5), (23, 43)])
rib([(20, 58), (27, 55.5), (31, 57), (32, 58)], 4.2) if 0 else None
rib([(26, 63), (31, 61.5), (35, 62.5), (37, 64)], 4.4, 3); rib([(58, 57) if 0 else (52, 54.5), (47, 56.5) if 0 else (51, 57), (47.5, 60) if 0 else (50, 58)], 2.6, 1)
rib([(70, 67), (63, 68), (57.5, 71)], 4.0, 3)
rib([(31, 81), (34, 82)], 2.6); rib([(42, 80), (39.5, 81)], 2.6)
rib([(25, 90), (30, 89), (33, 91)], 3.4) if 0 else rib([(30, 104), (33.5, 103.5), (35, 106)], 3.0)
rib([(44, 90), (41, 89.5), (39, 92)], 3.2); rib([(28, 112), (31, 111.5), (33, 113)], 2.8); rib([(41, 112), (39, 112), (38, 114)], 2.4)
rib([(49, 25), (53, 24)], 2.6, 0)
h.settle(); h.flight(46, 43, 3, 3, 'bone')
rip = (h.ht >= 6) & ((X + 2 * Y) % 7 < 3) & (Y % 2 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))
h.lay(601, 36, 52, 70, 70, only=['wr_wartent', 'sh_campfire', 'wr_tent_bone', 'wr_tent_w', 'wr_tent_r', 'pf_lantern', 'fw_brazier', 'wr_supply', 'wr_bonecart', 'pf_logbench', 'wr_well'])
h.lay(601, 48, 20, 70, 34, only=['wr_tent_bone', 'wr_supply', 'wr_bonecart'])
for n, x, y in (('pf_signpost', 32, 58), ('pf_signpost', 31, 115), ('pf_roadstone', 55, 34), ('nr_ruin', 57, 31), ('nr_ruin', 11, 15), ('nr_ruin', 51, 93), ('fw_brazier', 30, 59), ('x_dead_bone', 28, 27), ('x_dead_bone', 8, 47), ('x_dead_bone', 62, 72), ('x_dead_bone', 48, 104), ('x_dead_bone', 23, 73), ('x_dead_bone', 34, 97), ('x_boulder_salt', 21, 34), ('x_boulder_salt', 27, 48), ('x_boulder_salt', 44, 70), ('x_boulder_salt', 14, 70), ('x_boulder_salt', 24, 95), ('x_boulder_salt', 53, 100),
                ('wr_bones0', 30, 18), ('wr_bones1', 20, 46), ('wr_bones0', 47, 73), ('wr_bones1', 34, 88), ('wr_bones0', 36, 109)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
