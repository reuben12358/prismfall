"""The Arc-Lamp Mile (593).  The idea: the one dead-straight thing in the Crownlands.  A hundred lamps run in a line out of Lumen and stop, and on both sides of them it is still
orchards, in rows, each fruit its own colour, with the clockwork pickers standing among them.  0 the orchards and the boulevard, 2 the depot's bank and the pylon's."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*110
// ----- the way in from the Crown Road
14-24| 0 .*20
22-30| 6 .*16
26-38| 11 .*12
// ----- the clockwork orchard
12-14| 16 .*20
19-34| 14 .*78
7-13| 18 .*14
// ----- the depot's bank, the pylon's bank
7-17| 40 .*22
9-16| 72 .*16
// ----- south of the lamps
44-47| 8 .*86
47-54| 6 .*12
48-58| 42 .*36
54-58| 18 .*24
// ----- wood left in between
20-23| 31 #*6
19-22| 64 #*6
25-31| 84 #*8
56-58| 30 #*6
55-58| 60 #*12
// ----- the Crown Road
18-21| 0 _*15
20-24| 11 _*6
23-28| 13 _*6
27-33| 15 _*6
32-37| 17 _*4
38-41| 18 __
18-34| 43 ___
18-34| 58 ___
17-31| 78 ___
31| 77 _*5
// ----- farm tracks
16-17| 15 =*8
16-18| 21 ===
18| 23 =*6
44-51| 24 ==
50-51| 12 =*14
44-46| 48 ==
46-47| 48 =*8
47-48| 55 =*20
44-48| 74 ==
// ----- the long water
47| 28 ~*6
48-49| 26 ~*14
50-52| 24 ~*20
53-54| 27 ~*15
55| 31 ~*7
48| 81 ~*7
49-50| 80 ~*9
51-54| 79 ~*11
55-56| 81 ~*8
57| 83 ~*5
// ----- long grass
12-13| 24 "*6
26-28| 47 .
10-12| 74 "*4
45-46| 12 "*6
56-57| 44 "*8
// ----- verges
22| 8 ffff
34| 24 ffffff
34| 48 ffffff
34| 64 ffffff
45| 56 ffffff
45| 30 ffffff
52| 20 hh
24| 21 hh
33| 88 hhh
49| 45 v
53| 23 v
54| 78 v
56| 48 .
52| 45 v
'''
KEY = dict(T='tr_oak', f=[4939, 4941, 5639], v='nt_reed1')
h = Sketch(110, 64, 60, rock('chalk'), "0-63| 0", COVER, KEY, wood=['tr_oak2', 'tr_oak', 'tr_oak2'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
for i in range(2): h.level(2 - i, (39 - i, 62 + i, 18 + i), (71 - i, 88 + i, 17 + i), (0, 14 + i, 9 + i))
h.level(3, (0, 13, 5), (42, 60, 3), (73, 86, 4)); h.settle()
h.flight(43, 18, 3, 2, 'chalk'); h.flight(58, 18, 3, 2, 'chalk'); h.flight(78, 17, 3, 2, 'chalk')
h.keep(593, (40, 8, 61, 16), (20, 35, 91, 43), (92, 0, 109, 43), (95, 44, 109, 63), (71, 32, 82, 35))
LAMPS = ['lm_arclamp', 'lm_arclamp_num', 'lm_arclamp_off']
h.lay(593, 0, 12, 20, 35, only=LAMPS); h.lay(593, 72, 5, 90, 16, only=['lm_pylon', 'lm_pylon_off', 'lm_gen', 'lm_rack', 'lm_arclamp']); h.lay(593, 24, 19, 40, 23, only=['lm_junction_on', 'lm_gearbox']); h.lay(593, 82, 44, 90, 46, only=['lm_monitors']); h.lay(593, 40, 44, 90, 47, only=LAMPS); h.lay(593, 20, 32, 71, 35, only=['lm_monitors'])
def rows(tree, xs, ys, but=()):
    for y in ys:
        for x in xs:
            if (x, y) not in but: h.tree(tree, x, y)
rows('nt_tree_red', (19, 23, 32, 36, 40), (22, 26, 30), but=((32, 22), (36, 22), (19, 26), (19, 30), (19, 22), (40, 18)))
rows('nt_lime', (47, 51, 55), (21, 25, 29)); rows('nt_blossom', (62, 66, 70, 74), (24, 28)); rows('nt_olive', (82,), (20, 24, 28))
rows('nt_tree_purp', (48, 52, 56, 60, 64), (50, 54), but=((64, 54), (60, 46))); rows('nt_blossom', (68, 72), (50,))
h.planks(33, 46, 35, 55, 'pier'); h.house('gl_shed', 12, 50); h.house('sh_cot', 20, 12)
for n, x, y in (('hb_barrel2', 15, 49), ('pf_wagon', 25, 15), ('pf_hayrick', 28, 9), ('pf_wagon', 16, 53), ('pf_stonebench', 38, 46), ('pf_stonebench', 53, 45), ('hb_boat1', 39, 52), ('hb_boxes', 40, 32), ('hb_boxes', 51, 33), ('hb_boxes', 73, 28) if 0 else ('hb_boxes', 57, 52), ('nt_log', 9, 28)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
