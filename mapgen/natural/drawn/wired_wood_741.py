"""The Wired Wood (741).  The idea: a wood with lanes in it that nobody walks.  They were cut for the wires: straight, one tree-length wide, a pylon every nine paces down the middle,
and the road only follows them when it suits.  Up on the bank somebody planted an orchard the same way, for bees made of brass.  0 the stream's side, 4 the orchard."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-83| 0 #*80
// ----- in from Verdigris
11-21| 0 .*23
12-14| 4 .*20
15-22| 0 .*28
22-27| 0 .*9
// ----- the first lane: north to south under the wires
17-27| 17 .*21
27-51| 22 .*17
20-24| 36 .*11
// ----- the second lane: west to east
37-50| 14 .*48
40-50| 66 .*12
43-49| 60 .*8
// ----- the orchard on the bank
9-26| 50 .*22
27-36| 55 .*8
// ----- the hollow in the west
44-63| 8 .*16
// ----- south, over the stream
50-64| 33 .*15
60-65| 38 .*23
63-72| 19 .*14
70-83| 25 .*20
70-73| 33 .*12
62-70| 36 .*7
// ----- the pond
37| 47 ~*6
38-39| 44 ~*11
40-42| 43 ~*13
43-44| 44 ~*12
45| 47 ~*7
// ----- the stream
65-66| 9 ~*11
66-68| 8 ~*24
67-69| 28 ~*20
66-69| 44 ~*24
64-65| 63 ~*7
// ----- the road
16-20| 0 _*26
18-22| 22 _*5
22-46| 26 ____
44-47| 20 _*10
46-62| 20 ____
60-62| 20 _*9
60-72| 25 ____
70-73| 25 _*14
72-83| 36 _*5
27-36| 57 ____
36-47| 58 ___
46-47| 30 _*30
// ----- the orchard's crop, and the wild stuff
23-25| 62 g*6
12-14| 4 "*6
23-26| 1 l*6
30-34| 32 "*5
48-50| 48 "*9
52-55| 10 v*7
47-49| 68 l*7
52-54| 36 l*7
62-63| 50 "*8
75-78| 28 "*6
41-43| 24 .
// ----- odds and ends
21| 6 hhh
15| 12 ffff
45| 32 ffff
59| 9 hhhh
72| 40 ffff
26| 30 hh
36| 24 .
38| 42 w
44| 43 w
65| 20 w
70| 49 w
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', g='tg_gold', l='tg_lime')
h = Sketch(80, 84, 53, rock('slate'), "0-83| 0", COVER, KEY, wood=['nt_teal_a', 'nt_conifer' if 0 else 'nt_teal_b', 'nt_teal_a'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
for i in range(4): h.raise_(4 - i, h.box(48 - i, 0, 79, 27 + i)); h.raise_(4 - i, h.box(74 - i, 0, 79, 33 + i))
h.level(5, (0, 13, 5), (62, 79, 5)); h.settle(); h.flight(57, 28, 4, 3, 'slate') if 0 else h.flight(57, 27, 4, 4, 'slate')
h.lay(741, 54, 8, 72, 20, only=['cv_lantern']); h.wild &= ~h.box(54, 8, 72, 21); h.cleared |= h.box(56, 9, 69, 20)
for x, y in ((52, 16), (52, 20), (70, 14), (70, 18)): h.tree('nt_blossom', x, y)
h.planks(24, 63, 29, 70, 'pier') if 0 else h.planks(24, 65, 29, 69, 'pier'); h.planks(36, 65, 42, 70, 'pier')
def wire(cells):
    for x, y, k in cells: h.raws.append((2, x, y, K.P1('lm_cable_' + k)))
for y in (18, 27, 36, 45, 54): h.put('lm_pylon', 33, y)
for x in (17, 45, 54, 63, 72): h.put('lm_pylon', x, 45 if x > 20 else 44)
for y in (77,): h.put('lm_pylon', 31, 70); h.put('lm_pylon', 43, 74)
for n, x, y in (('pf_signpost', 6, 15), ('pf_signpost', 34, 78), ('pf_signpost', 52, 23), ('hb_barrel2', 55, 21), ('lm_gen', 66, 20), ('pf_stonebench', 60, 23), ('pf_stonebench', 58, 65) if 0 else ('hb_boxes', 41, 38), ('fw_wood', 71, 44), ('nt_log', 15, 50), ('nt_log', 66, 46), ('nt_stump_big', 12, 47), ('x_boulder_slate', 24, 32), ('x_boulder_slate', 41, 51), ('x_boulder_slate', 20, 57), ('x_boulder_slate', 27, 76), ('x_boulder_slate', 60, 34), ('x_boulder_slate', 8, 13), ('pf_wlamp', 24, 15), ('pf_wlamp', 25, 42) if 0 else ('pf_wlamp', 31, 43), ('pf_wlamp', 23, 63), ('pf_wlamp', 35, 63), ('pf_wlamp', 35, 74), ('hb_boat1', 48, 40)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
