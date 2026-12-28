"""The Tetherline (732).  The idea: four rocks in the sky, and the only straight things are the iron walks somebody strung between them.  The masts stand along the edges because that's
what the ships tie up to; the middle of each rock is a garden because that's all the ground there is.  0 is nothing at all, 3 the ground, 5 the nest and the lift."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 '*130
// ----- the west rock
24-25| 8 .*18
26-28| 4 .*25
29-37| 2 .*28
38-40| 5 .*22
41| 10 .*14
// ----- the middle rock
21-23| 50 .*18
24-27| 44 .*32
28-37| 40 .*39
38-40| 43 .*34
41-42| 50 .*20
// ----- the lift's rock
0-14| 53 .*14
15-20| 55 .*12
// ----- the east rock
14-22| 102 .*18
23-28| 98 .*32
29-38| 94 .*36
39-41| 97 .*33
42| 104 .*22
// ----- the lost one
49-57| 53 .*16
58-59| 56 .*11
// ----- the roads
32-34| 5 _*24
32-34| 43 _*34
0-31| 58 _*5
32-34| 96 _*34
30-31| 122 _*8
23-31| 109 ____
37-41| 59 ___
51-57| 60 ___
// ----- gardens
25-27| 14 l*8
38-39| 12 v*7
28-30| 46 p*7
25-26| 66 v*6
36-38| 45 g*6
36-38| 64 l*7
26-28| 101 p*5
36-39| 103 g*7
26-28| 118 l*6
38-39| 114 v*6
52-54| 65 .
11-13| 55 .
// ----- trees, where there's room
27| 8 T
30| 5 T
39| 20 T
39| 8 T
24| 24 .
25| 48 T
23| 53 T
30| 75 T
39| 49 T
40| 56 T
39| 74 T
25| 73 .
28| 97 T
40| 101 T
41| 112 T
40| 124 T
26| 127 T
17| 104 .
// ----- hedges and beds
31| 45 ffff
35| 52 ffff
31| 66 ffff
35| 100 ffff
35| 112 ffff
31| 16 ffff
6| 54 hh
10| 64 h
58| 56 hhh
'''
KEY = dict(f=[4939, 4941, 5639], T='tr_oak', v='tg_violet', p='tg_pink', g='tg_gold', l='tg_lime')
h = Sketch(130, 64, 60, rock('chalk'), "0-63| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
g = h.c != "'"
def isle(n, base):
    """rock hangs out of the sky under every piece of ground: n lines of it, each a tile further out and a step lower"""
    d = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; return np.clip(n + 1 - d, 0, n)
h.ht = isle(3, 0); h.ridges = True
for b in (h.box(53, 0, 66, 14), h.box(102, 14, 119, 22)):                                               # the lift and the nest stand one step higher
    u = g & b; d = ND.distance_transform_cdt(np.pad(~u, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.maximum(h.ht, np.where(g & ~u, 0, np.clip(5 - d, 0, 4))); h.ht[u] = 4
sky = h.ht == 0
h.flight(58, 14, 5, 1, 'chalk'); h.flight(107, 22, 6, 1, 'chalk')
h.raws += [(z, int(x), int(y), 505 if z == 1 else 0) for y, x in np.argwhere(sky) for z in (0, 1, 2)]
edge = ~sky & ND.binary_dilation(sky, np.ones((3, 3))); h.raws += [(0, int(x), int(y), 0) for y, x in np.argwhere(edge)]
def walk_(x0, x1, y0, y1):
    """an iron walk with nothing under it"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws.append((0, x, y, 0)); h.raws.append((1, x, y, K.P1('lm_grate'))); h.raws.append((2, x, y, 0))
    for x in range(x0 + 3, x1 - 2):
        for y in ((y0 - 1, y1 + 1) if x1 - x0 > 8 else ()): h.raws.append((2, x, y, K.P1('lm_railing_m')))
walk_(27, 42, 31, 35); walk_(78, 97, 31, 35); walk_(59, 63, 42, 49)
def fly(name, x, y):
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = [int(S['layers'][z][j][i]) for z in range(3)]; t = [v for v in t if v]
            if t: h.raws.append((2, x + i, y + j, t[-1])); len(t) > 1 and h.raws.append((1, x + i, y + j, t[-2]))
for x, y in ((14, 14), (31, 17), (43, 10), (32, 47), (84, 13), (118, 5), (84, 47), (95, 50), (12, 54), (74, 4)): fly('lm_airship', x, y)
for x, y in ((5, 24), (23, 23), (26, 26), (4, 33), (47, 22), (72, 23), (43, 27), (55, 1), (64, 1), (55, 8), (65, 8), (103, 15), (117, 15), (99, 23), (127, 24), (56, 49), (66, 48)): h.put('lm_mast', x, y)
for n, x, y in (('pf_signpost', 14, 35), ('pf_signpost', 57, 6), ('pf_signpost', 123, 35), ('hb_crane', 9, 22), ('hb_crates4', 12, 29), ('hb_boxes', 18, 37), ('lm_monitors', 65, 37), ('lm_monitors', 30, 29) if 0 else ('hb_boxes', 71, 29), ('lm_pylon', 51, 37), ('lm_pylon', 69, 23), ('lm_pylon', 122, 23), ('lm_pylon', 54, 53), ('pf_stonebench', 107, 16), ('pf_stonebench', 113, 16), ('pf_wlamp', 57, 28), ('pf_wlamp', 63, 28), ('pf_wlamp', 24, 28), ('pf_wlamp', 97, 28), ('pf_wlamp', 57, 17), ('pf_wlamp', 63, 17)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
