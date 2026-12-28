"""Wallshadow Row (594).  The idea: one white wall and one white road, and everybody's fields packed in strips between them and beyond: barley, flax, lavender, poppies, each
behind its own hedge.  The wall has a single gap, where the road to Kingsmead goes in between two towers.
0 the farms, 2 the shelves at the wall's foot, 8 the top of the Crownwall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-79| 0 #*150
// ----- the gap in the wall
0-20| 40 .*8
// ----- under the wall
18-25| 0 .*25
16-25| 12 .*12
27-37| 4 .*24
17-35| 26 .*36
17-35| 62 .*28
17-22| 65 .*18
18-35| 90 .*34
16| 70 .*9
15-22| 101 .*20
20-37| 124 .*26
14-19| 134 .*12
// ----- along the road
36-46| 0 .*150
// ----- south of it
47-57| 5 .*56
58-67| 16 .*14
47-69| 58 .*20
47-66| 76 .*36
47-58| 104 .*24
47-60| 118 .*22
59-68| 110 .*18
67-71| 72 .*8
// ----- wood left between the farms
17-21| 27 #*9
22-24| 30 #*6
17-20| 57 #*6
30-33| 27 #*6
16-19| 88 #*9
28-33| 6 #*6
24-26| 122 #*6
14-17| 122 #*9
58-61| 34 #*24
50-54| 134 #*8
61-64| 98 #*9
45-46| 60 .
// ----- the Crown Road
0-40| 42 _*5
40-43| 0 _*34
38-41| 30 _*36
37-40| 62 _*44
38-41| 102 _*20
39-42| 118 _*32
42-66| 115 ____
57-59| 104 _*12
66-68| 117 _*8
// ----- the road to Prism Falls, the road to Candle Down
21-24| 0 _*22
21-39| 21 ____
21-24| 138 _*12
24-28| 135 _*5
28-32| 131 _*6
32-39| 128 _*5
// ----- farm tracks
33-35| 47 =*9
35-37| 53 ==
22-37| 73 ===
34-37| 85 ===
23-37| 110 ===
18-20| 111 =*7
16-18| 116 ===
44-56| 25 ===
56-65| 22 ====
44-49| 71 ===
49-58| 66 ===
58-59| 55 =*24
59-70| 75 ===
40-58| 50 ===
39| 13 ==
// ----- the brook, and its two pools
47-50| 63 ~~
51| 60 ~*6
52-55| 58 ~*9
56| 59 ~*7
57-60| 61 ~*4
61| 59 ~*8
62-66| 57 ~*12
67-68| 59 ~*9
69-72| 62 ~*4
73-79| 63 ~*4
// ----- odds and ends
47| 82 .
36| 6 ffff
45| 36 ffffff
37| 112 ffff
20| 8 ff
26| 137 .
46| 90 ffffff
35| 60 hh
55| 57 v
54| 67 v
61| 56 v
66| 69 v
50| 62 v
64| 56 v
'''
KEY = dict(T='tr_oak', f=[4939, 4941, 5639], v='nt_reed1')
h = Sketch(150, 80, 60, rock('chalk'), "0-79| 0", COVER, KEY, wood=['tr_oak', 'tr_oak', 'nt_lime', 'tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for i in range(2): h.level(2 - i, (0, 24 + i, 25 + i), (64 - i, 84 + i, 21 + i), (100 - i, 121 + i, 22 + i))
for i in range(6):
    h.level(8 - i, *[(max(0, a - (i if a else 0)), min(149, b + (i if b < 149 else 0)), y + i) for a, b, y in ((0, 14, 8), (15, 33, 7), (54, 66, 9), (67, 84, 10), (85, 100, 7), (101, 122, 9), (123, 149, 6))])
for i in range(6): h.level(2 - i, (54 - i, 149, 8 + i)) if i < 2 else None
h.settle()
h.flight(21, 25, 4, 2, 'chalk'); h.flight(73, 21, 3, 2, 'chalk'); h.flight(110, 22, 3, 2, 'chalk')
h.keep(594, (116, 67, 129, 71), (110, 72, 136, 79))
HG = (4852, 4853, 4854)
def field(what, x0, y0, x1, y1, *gaps):
    """a strip of somebody's crop, hedged; gaps are where you get in"""
    t = K.P1(what) if isinstance(what, str) else what
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) in gaps: continue
            if y in (y0, y1): h.tile(HG[0 if x == x0 else 2 if x == x1 else 1], (x, y))
            elif x in (x0, x1): h.tile(HG[1], (x, y))
            else: h.tile(t, (x, y))
field('tg_gold', 49, 16, 56, 22, (52, 22), (53, 22)); field('tg_lime', 28, 25, 40, 29, (40, 27), (40, 26))
field('tg_gold', 65, 25, 71, 31, (71, 28), (71, 29)); field('tg_violet', 77, 24, 82, 31, (77, 27), (77, 28))
field('tg_gold', 99, 25, 108, 34, (108, 30), (108, 31)); field('tg_red', 114, 26, 121, 34, (114, 29), (114, 30))
field('tg_straw', 124, 28, 129, 31) if 0 else field('tg_gold', 135, 32, 147, 36, (135, 34), (135, 35))
field('tg_gold', 6, 47, 22, 55, (22, 51), (22, 52)); field('tg_lime', 33, 47, 47, 51, (47, 49), (47, 50)); field('tg_red', 33, 53, 47, 57, (47, 55), (47, 54))
field('tg_violet', 78, 49, 90, 54, (78, 51), (78, 52)); field('tg_gold', 78, 57, 95, 64, (78, 60), (78, 61)); field('tg_gold', 120, 47, 131, 53, (120, 50), (120, 51)); field('tg_lime', 120, 55, 129, 59, (120, 57), (120, 56))
h.house('wh_d', 53, 32); h.house('gl_shed', 59, 32); h.house('wh_b', 86, 33); h.house('wh_c', 93, 33); h.house('wh_e', 108, 55); h.house('th_y', 72, 48); h.house('th_w', 98, 53)
h.house('wh_f', 13, 38); h.house('th_x', 18, 38) if 0 else h.house('th_c', 18, 38)
h.planks(59, 58, 66, 59, 'pier')
for n, x, y in (('pf_minemouth', 73, 14), ('gt_tower', 38, 12), ('gt_tower', 47, 12), ('pf_shrine', 102, 53), ('pf_shrine', 113, 53), ('pf_signpost', 142, 36), ('pf_signpost', 26, 44), ('pf_roadstone', 45, 41), ('pf_roadstone', 108, 40), ('pf_wlamp', 47, 18), ('pf_wlamp', 103, 57), ('pf_wlamp', 113, 58), ('pf_wlamp', 38, 34), ('pf_wlamp', 12, 43) if 0 else ('pf_wlamp', 20, 36),
                ('pf_wagon', 48, 31), ('pf_wagon', 98, 36), ('pf_wagon', 141, 26), ('pf_hayrick', 62, 33), ('pf_hayrick', 98, 22), ('pf_hayrick', 116, 45), ('pf_hayrick', 80, 46), ('pf_hayrick', 8, 58) if 0 else ('pf_hayrick', 28, 48), ('pf_hayrick', 125, 36), ('pf_well', 77, 46), ('pf_well', 26, 33), ('sh_crates', 90, 33), ('hb_barrel2', 57, 31), ('pf_stonebench', 104, 60), ('pf_stonebench', 111, 60), ('hb_washline', 66, 46),
                ('hb_barrels', 16, 37), ('pf_logbench', 20, 39) if 0 else ('hb_barrel2', 21, 37), ('nt_log', 25, 67), ('nt_boulder', 104, 18), ('pf_barricade', 40, 9), ('pf_barricade', 45, 9), ('pf_stall2', 29, 34), ('pf_stall3', 33, 34)): h.put(n, x, y)
h.raws += [(2, 74, 16, K.P1('nr_wall_m'))]
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
