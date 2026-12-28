"""Frostflat Causeway (560).  The idea: a road built up out of the sea.  It stands two steps above everything, water on the north of it and flats on the south, and the border
fence comes across it halfway: frost and ice pools on Isenmar's side, pink salt pans on Elowen's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-29| 0 #*64
0-4| 8 ~*56
5-16| 0 .*64
0-16| 1 .*7
0-10| 0 #
14-15| 0 #
// ----- the frost flat
17-24| 4 .*30
19-22| 3 .
24-29| 28 .*6
25| 5 .*22
// ----- the salt flat
17-23| 37 .*22
24| 40 .*16
20-22| 59 .
// ----- the sea on the south
25| 0 ~*4
26| 0 ~*12 20 ~*7
27-29| 0 ~*27
26| 13 .*7
24| 34 ~*6
25| 35 ~*29
24| 56 ~*8
26-29| 34 ~*30
// ----- the road
0-13| 2 ___
11-13| 2 _*62
15-19| 11 ___
18-20| 11 _*5
15-29| 29 ___
15-18| 49 ___
// ----- ice, for whoever has a sledge
7-8| 24 %*5
19-20| 17 %*5
21-23| 16 %*8
24| 18 %*5
17-18| 6 %%%
19| 5 %%%
// ----- long grass
7-9| 37 "*7
22-24| 5 "*4
17-19| 52 "*6
9| 21 "*4
// ----- hedges
9| 7 hhhh
14| 20 .
10| 52 hhh
14| 40 hhhh
14| 23 hhhh
23| 24 hhh
// ----- by hand
8| 60 P
9| 16 P
20| 20 .
22| 31 T
24| 9 P
18| 24 T
22| 57 P
18| 38 T
'''
KEY = dict(T='x_tree_snow', P='x_pine_snow')
h = Sketch(64, 30, 52, rock('grey'), "0-29| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='grey', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Frozen Pond', 'pf'))
for n, y0, y1, x in ((2, 5, 15, 6), (1, 4, 16, 7)): h.raise_(n, h.box(0, y0, 63, y1)); h.raise_(n, h.box(0, 0, x, y1))
h.settle(); h.wet &= h.ht == 0
for x in (11, 29, 49): h.flight(x, 15, 3, 2, 'grey')
for y in range(6, 11): h.tile('fw_pal_v', (34, y))
h.raws += [(2, 34, y, K.P1('fw_pal_v')) for y in (4, 5)]
for x0, x1, y in ((8, 12, 9), (40, 45, 10), (54, 58, 8)):
    for x in range(x0, x1 + 1): h.tile('fw_pal_h', (x, y))
for x0, y0, x1, y1 in ((40, 21, 43, 23), (47, 20, 51, 22)):                          # the pans, raked into squares
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile('gs_crust%d' % ((x * 3 + y * 5) % 4), (x, y))
for n, x, y in (('fw_ban_i', 33, 7), ('fw_ban_e', 35, 7), ('fw_stone', 28, 8), ('fw_stone', 30, 8), ('fw_brazier', 31, 9), ('sh_crates', 22, 6), ('pf_barricade', 17, 7), ('pf_sigpole', 19, 7), ('pf_signpost', 60, 10), ('pf_wagon', 52, 8), ('hb_salt0', 45, 19), ('hb_salt1', 53, 21), ('hb_salt2', 44, 17), ('fw_sled', 23, 17), ('fw_boat', 12, 2), ('fw_boat', 44, 26), ('bs_stack', 25, 0), ('bs_stack2', 50, 0), ('bs_arch', 38, -1),
                ('pf_signpost', 32, 24), ('fw_skull', 18, 25), ('fw_wood', 14, 17), ('pf_wlamp', 28, 24), ('pf_wlamp', 33, 26), ('x_boulder_grey', 42, 7), ('x_boulder_grey', 55, 22), ('fw_floe0', 16, 28), ('fw_floe1', 48, 27), ('fw_floe0', 20, 2), ('fw_rack', 24, 23)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
