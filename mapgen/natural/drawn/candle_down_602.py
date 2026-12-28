"""Candle Down (602).  The idea: round white hills with a candle on every one.  Nobody goes over them; the Crown Road and the tracks keep to the dry valleys in between, and wherever
you stand you can see two or three lights.  0 the low valley, 4 the down, 5 to 7 the hills on it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*110
// ----- up on the down
0-14| 48 .*20
12-22| 34 .*42
12-37| 70 .*40
20-33| 46 .*14
10-32| 9 .*20
26-38| 18 .*20
34-38| 66 .*20
// ----- the low valley
44-60| 0 .*110
42-44| 26 .*12
42-44| 70 .*14
// ----- wood in the folds
0-9| 60 #*8
12-15| 34 #*12
22-28| 28 #*6
32-37| 38 #*9
33-37| 57 #*8
32-37| 81 #*9
12-15| 70 #*8
44-47| 18 #*9
44-48| 38 #*6
44-47| 100 #*10
59-60| 0 #*10
59-60| 74 #*12
// ----- the Crown Road
53-57| 0 _*110
0-4| 52 _*5
4-9| 54 ____
9-14| 56 ____
14-18| 58 ____
18-21| 60 _*12
20-23| 70 _*8
22-39| 76 ____
43-53| 75 ____
23-25| 78 _*32
// ----- tracks
29-31| 91 =*19
25-29| 96 ===
44-53| 30 ===
33-38| 30 ===
30-33| 21 =*12
20-31| 20 ===
19-20| 15 =*6
17-19| 36 =*22
19-29| 52 ===
// ----- water
31| 50 ~~~~
32-35| 49 ~*6
36-39| 49 ~*6
40-42| 49 ~*6
43| 48 ~*8
44-45| 46 ~*12
46-52| 45 ~*15
53-57| 45 ~*15
58-60| 44 ~*15
61-63| 46 ~*10
// ----- long grass: clover, barley gone wild, plain
46-49| 27 .
47-51| 1 c*6
12-15| 17 g*6
27-30| 10 c*6
20-23| 36 .
16| 50 .
25-28| 100 g*7
20-24| 66 .
33-36| 72 .
9-13| 50 c*5
33-37| 67 "*6
59| 24 c*10
59| 64 g*8
49-51| 72 .
45-47| 80 .
14-17| 100 .
32-34| 98 "*8
// ----- odds and ends
50| 22 fff
50| 27 fff
51| 60 ffff
51| 96 fff
58| 90 ffffff
58| 12 ffffff
8| 63 hh
26| 75 hh
47| 44 v
50| 60 v
59| 60 v
33| 48 v
22| 46 hh
'''
KEY = dict(T='tr_oak2', f=[4939, 4941, 5639], v='nt_reed1', c='tg_pink', g='tg_gold')
h = Sketch(110, 64, 53, rock('chalk'), "0-63| 0", COVER, KEY, wood=['nt_lime', 'tr_oak', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for i in range(4): h.level(4 - i, *[(max(0, a - i), min(109, b + i), y + i) for a, b, y in ((0, 12, 41), (13, 28, 40), (29, 34, 39), (35, 41, 37), (42, 62, 36), (63, 72, 37), (73, 80, 39), (81, 96, 38), (97, 109, 40))])
Y, X = np.mgrid[0:64, 0:110]
def hill(cx, cy, rx, ry, base, n, dx=0.0, dy=0.0):
    """one hill: every line of it inside the one below, and its top off to one side"""
    for i in range(n): h.raise_(base + 1 + i, ND.binary_opening(np.pad(((X - cx - dx * i) / (rx - i * 1.7)) ** 2 + ((Y - cy - dy * i) / (ry - i * 1.4)) ** 2 <= 1, 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4])
hill(41.5, 5, 8, 6.5, 4, 3, -.5, -.3); hill(66.5, 7, 6.5, 7, 4, 3, .4, -.4); hill(63.5, 28, 8, 6, 4, 3, .6, -.3); hill(86, 29, 7, 4.8, 4, 2, -.7, 0); hill(35, 24.5, 8, 6.2, 4, 3, -.6, -.3); hill(103, 14, 7.5, 6, 4, 3, .5, -.4); hill(28, 13, 5.5, 5.4, 4, 2, .5, -.3)
hill(12.5, 47, 8, 4.6, 0, 2, -.2, 0); hill(90, 47, 10.5, 5.4, 0, 3, .3, -.2); hill(66, 46.6, 6, 4.6, 0, 2, .5, 0); hill(28, 62.5, 9, 4, 0, 2); hill(98, 63, 10, 4.5, 0, 2)
for i in range(4): h.raise_(8 - i, h.box(0, 0, 3 + i, 34 + i)); h.raise_(8 - i, h.box(0, 0, 9 + i, 7 + i))                                                              # the Crownwall's foot
h.settle(); h.wild &= ~(h.ht > 4) | (X < 8) | (Y < 3); h.wild &= ~((h.ht > 0) & (Y > 42))
h.flight(29, 39, 5, 4, 'chalk'); h.flight(74, 39, 5, 4, 'chalk'); h.planks(43, 53, 61, 57, 'pier')
for x, y in ((40, 2), (66, 3), (64, 25), (84, 26), (33, 21), (103, 10), (28, 9), (10, 44), (91, 43), (66, 43), (27, 60), (97, 60)): h.put('pf_beacon', x, y)
h.house('wh_d', 86, 20); h.house('wh_c', 93, 20); h.house('th_m', 40, 33) if 0 else None
for n, x, y in (('fw_stone', 14, 12), ('fw_stone', 14, 18), ('pf_signpost', 57, 13), ('pf_signpost', 80, 21), ('pf_signpost', 9, 51), ('pf_signpost', 100, 51), ('pf_beacon', 24, 50), ('pf_beacon', 66, 50), ('pf_shrine', 16, 10), ('pf_wagon', 98, 21), ('pf_hayrick', 80, 17), ('hb_barrel2', 90, 19), ('hb_trough', 82, 19) if 'hb_trough' in K.STAMPS else ('pf_logbench', 82, 20), ('pf_stonebench', 17, 20), ('nr_col', 48, 52), ('pf_wlamp', 78, 19), ('pf_wlamp', 98, 19), ('hb_boat1', 50, 48),
                ('x_boulder_grey', 73, 28), ('x_boulder_grey', 45, 26), ('x_boulder_grey', 24, 28), ('pf_stonebench', 84, 58), ('pf_roadstone', 40, 51)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
