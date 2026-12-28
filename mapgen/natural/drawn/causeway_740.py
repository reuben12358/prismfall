"""The Conductors' Causeway (740).  The idea: rods first, road second.  Every rock up here was chosen because lightning likes it, so the conductors stand in ranks down both sides and the
road goes between them like something walking between dogs.  One rock has a single rod that doesn't hum.  0 is nothing at all, 3 the ground, 4 the high end."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-83| 0 '*72
// ----- the high rock, where the wood comes up
0-10| 25 .*18
11-15| 27 .*14
// ----- the great rock
16-19| 24 .*18
20-26| 18 .*30
27-41| 15 .*36
42-45| 17 .*31
46-47| 22 .*18
// ----- the pier's rock
20-22| 60 .*10
23-37| 57 .*15
38| 60 .*12
// ----- the gate's rock
53-55| 8 .*14
56-60| 3 .*20
61-72| 0 .*24
73-75| 3 .*18
// ----- the quiet rock
58-60| 42 .*13
61-70| 37 .*20
71-73| 41 .*14
// ----- the roads
0-31| 34 _*5
28-31| 34 _*16
30-33| 21 _*17
33-44| 21 ____
58-65| 21 ____
63-66| 0 _*24
28-31| 59 _*13
// ----- gardens under the rods
24-26| 20 l*6
36-38| 38 v*7
40-42| 28 g*8
36-38| 27 p*6
57-59| 4 l*6
68-70| 5 v*8
34-36| 61 g*8
66-69| 47 l*7
4-6| 29 .
12-13| 29 p*4
12-13| 40 .
// ----- trees, where there's room
22| 19 T
24| 44 T
44| 18 T
44| 42 T
46| 26 T
26| 58 T
36| 68 T
72| 4 T
71| 16 T
60| 43 T
71| 50 T
64| 38 T
9| 26 T
3| 40 T
35| 16 T
// ----- beds
27| 26 fff
34| 30 ffff
27| 40 ffff
62| 5 ffff
62| 43 ffff
26| 62 .
'''
KEY = dict(f=[4939, 4941, 5639], T='tr_oak', v='tg_violet', p='tg_pink', g='tg_gold', l='tg_lime')
h = Sketch(72, 84, 60, rock('chalk'), "0-83| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
WAIVE = {(0, 0)}
g = h.c != "'"; d = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.clip(4 - d, 0, 3); h.ridges = True
u = g & h.box(25, 0, 42, 13); d = ND.distance_transform_cdt(np.pad(~u, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.maximum(h.ht, np.where(g & ~u, 0, np.clip(5 - d, 0, 4))); h.ht[u] = 4
sky = h.ht == 0
h.flight(34, 13, 5, 1, 'chalk')
h.raws += [(z, int(x), int(y), 505 if z == 1 else 0) for y, x in np.argwhere(sky) for z in (0, 1, 2)]
edge = ~sky & ND.binary_dilation(sky, np.ones((3, 3))); h.raws += [(0, int(x), int(y), 0) for y, x in np.argwhere(edge)]
def walk_(x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
    if x1 - x0 > y1 - y0:
        for x in range(x0 + 3, x1 - 2):
            for y in (y0 - 1, y1 + 1): h.raws.append((2, x, y, K.P1('lm_railing_m')))
walk_(50, 58, 28, 32); walk_(20, 25, 45, 57); walk_(23, 37, 63, 67)
def fly(name, x, y):
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1])); len(t) > 1 and h.raws.append((1, x + i, y + j, t[-2]))
for x, y in ((4, 14), (9, 28), (3, 40), (56, 8), (61, 44), (50, 50), (28, 78), (8, 3)): fly('lm_airship', x, y)
for x, y in ((31, 5), (40, 5), (31, 11), (40, 11), (19, 29), (19, 35), (19, 40), (30, 25), (40, 25), (47, 24), (47, 34), (47, 40), (11, 60), (18, 60) if 0 else (4, 57), (11, 69), (20, 69), (68, 24)): h.put('lm_pylon', x, y)
for x, y in ((27, 1), (27, 7), (25, 21), (36, 42), (3, 64), (61, 23), (68, 33)): h.put('lm_mast', x, y)
h.put('lm_pylon_off', 52, 64)
for n, x, y in (('pf_signpost', 32, 3), ('pf_signpost', 64, 28), ('pf_signpost', 8, 63), ('pf_roadstone', 32, 39), ('lm_monitors', 40, 42), ('lm_gen', 32, 43), ('hb_boxes', 16, 71), ('hb_crates4', 9, 72), ('pf_stonebench', 36, 34), ('pf_stonebench', 29, 34) if 0 else ('hb_barrel2', 45, 28), ('pf_wlamp', 33, 18), ('pf_wlamp', 39, 18), ('pf_wlamp', 25, 38), ('pf_wlamp', 18, 59), ('pf_wlamp', 59, 25)): h.put(n, x, y) if n in K.STAMPS else print('no', n)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
