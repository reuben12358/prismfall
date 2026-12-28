"""Kingsmead (756).  The idea: it's a field.  The biggest one in the country, fenced for horses who've been dead three hundred years, with a fair on it because it's flat.  You can see
clean across it.  The trees only start where the ground stops being good.  0 the scar's side, 3 the meadow, 6 under the Crownwall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-89| 0 #*74
// ----- the top paddock, under the wall
12-25| 12 .*42
16-24| 48 .*6
// ----- the meadow
27-34| 24 .*50
31-49| 2 .*48
36-49| 0 .*20
21-34| 60 .*14
30-40| 40 .*30
// ----- the crown road south
38-62| 56 .*16
60-76| 52 .*17
70-89| 49 .*18
// ----- the scar's hollow
53-60| 12 .*12
59-68| 16 .*26
49-53| 13 .*8
// ----- the roads
43-46| 0 _*10
33-47| 6 ____
33-36| 6 _*62
26-30| 66 _*8
26-34| 64 ____
35-73| 60 ____
70-73| 53 _*11
70-89| 53 _*5
24-34| 32 ____
// ----- the two ponds
38-39| 45 ~*5
40-42| 44 ~*8
43-46| 42 ~*8
47-49| 40 ~*8
50| 40 ~*6
// ----- the stud's grass: gold, and nobody's cut it
18-20| 38 g*8
38-41| 20 g*10
44-47| 30 g*8
28-30| 43 g*10
14-15| 34 .
39-41| 11 "*6
50-52| 14 "*5
61-64| 26 v*6
55-57| 16 v*5
44-48| 66 "*5
63-66| 53 "*5
74-77| 60 p*5
80-82| 50 .
22-24| 63 .
// ----- beds and hedges
32| 12 ffff
32| 44 ffff
37| 28 ffff
37| 46 .
52| 57 hhh
67| 65 hhh
47| 12 ffff
58| 67 fff
43| 41 w
47| 49 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', p='tg_pink', g='tg_gold')
h = Sketch(74, 90, 53, rock('sand'), "0-89| 0", COVER, KEY, wood=['tr_oak', 'tr_oak', 'nt_round_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='sand')
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(73, b + i), y + i) for a, b, y in runs])
scarp(3, 3, (0, 10, 50), (11, 38, 49), (39, 50, 53), (51, 73, 66)); scarp(6, 3, (0, 11, 28), (12, 54, 23), (55, 73, 18)); scarp(9, 3, (0, 73, 7)); h.settle(); h.wet &= h.ht % 3 == 0
h.flight(32, 23, 4, 3, 'sand'); h.flight(60, 66, 4, 3, 'sand'); h.flight(16, 49, 4, 3, 'sand')
def pad(x0, y0, x1, y1, *gaps):
    """a paddock: rails all the way round but for the gates"""
    for x in range(x0, x1 + 1):
        for y, k in ((y0, 'n'), (y1, 's')):
            if (x, y) not in gaps: h.tile(RAIL[k], (x, y))
    for y in range(y0 + 1, y1):
        for x, k in ((x0, 'w'), (x1, 'e')):
            if (x, y) not in gaps: h.tile(RAIL[k], (x, y))
G = lambda y, *xs: [(x, y) for x in xs]
pad(37, 17, 52, 22, *G(17, 41, 42, 43)); pad(19, 37, 31, 42, *G(37, 23, 24, 25), *G(42, 23, 24, 25)); pad(42, 27, 54, 31, *G(31, 47, 48, 49))
h.house('sh_cot', 17, 16) if 'sh_cot' in K.STAMPS else None; h.house('gl_shed', 29, 17) if 0 else None
h.house('gl_cot', 41, 38) if 0 else None
for n, x, y in (('pf_signpost', 66, 25), ('pf_signpost', 6, 42), ('pf_signpost', 39, 39), ('pf_signpost', 51, 83), ('nr_col', 31, 61) if 0 else ('fw_stone', 31, 61), ('pf_hayrick', 20, 21), ('pf_hayrick', 48, 25), ('pf_hayrick', 13, 45), ('pf_hayrick', 55, 38), ('pf_wagon', 12, 39), ('pf_wagon', 33, 40), ('pf_wagon', 40, 32), ('wr_tent_w', 9, 37), ('wr_tent_r', 34, 42), ('wr_tent_w', 38, 44), ('wr_tent_r', 13, 40) if 0 else ('hb_barrel2', 11, 47), ('hb_barrel2', 36, 46), ('sh_campfire', 27, 45), ('pf_logbench', 21, 44), ('pf_logbench', 30, 43), ('pf_stonebench', 58, 45), ('pf_stonebench', 58, 57), ('pf_wlamp', 59, 32), ('pf_wlamp', 65, 38), ('pf_wlamp', 59, 50), ('pf_wlamp', 65, 60), ('pf_wlamp', 11, 32) if 0 else ('pf_wlamp', 11, 41),
                ('x_boulder_sandstone', 26, 67), ('x_boulder_sandstone', 38, 61), ('x_boulder_sandstone', 18, 53), ('x_boulder_sandstone', 51, 72), ('x_boulder_sandstone', 14, 23), ('x_boulder_sandstone', 70, 24), ('cr_clear_e', 36, 64), ('cr_clear_e', 29, 60) if 0 else ('cr_blue_c', 24, 60), ('hb_boat1', 44, 43), ('nt_log', 15, 58)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
