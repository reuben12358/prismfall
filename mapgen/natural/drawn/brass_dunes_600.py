"""The Brass Dunes (600).  The idea: the railway ran into the sand and stopped.  Every dune lies the way the wind built it, its long back to the north-west and its horns to the
south-east, and the only level ground is the hollow between them, where the line, the road and the oasis all ended up.  0 the hollows, up to 5 the sand round them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-71| 0 #*130
// ----- the road, west to east
34-38| 0 .*34
30-33| 7 .*27
39| 6 .*24
22-31| 18 .*17
21| 22 .*5
26-29| 58 .*27
39| 45 .*8
31-36| 30 .*40
28-32| 40 .*14
28-37| 58 .*16
30-38| 66 .*36
27-38| 92 .*32
33-38| 118 .*12
25-28| 95 .*20
39| 70 .*18
// ----- the north road
0-5| 50 .*7
6-30| 49 .*9
// ----- the end of the line
17-26| 58 .*15
26-29| 72 .*13
// ----- down to the oasis
36-45| 52 .*8
40-47| 46 .*22
45-59| 36 .*30
50-57| 60 .*8
58-63| 30 .*22
52-62| 19 .*13
60-66| 22 .*14
// ----- round the fossil ridge
36-60| 83 .*7
57-65| 84 .*20
50-60| 98 .*8
61-63| 96 .*10
// ----- water
49| 48 ~~~~
50| 47 ~*6
51| 46 ~*8
52-54| 45 ~*10
55| 46 ~*8
56| 48 ~*5
// ----- what grows
47-48| 44 l*9
49-51| 55 l*5
53-56| 38 l*5
57| 44 .
17-19| 60 a*8
22-25| 27 a*6
35-37| 104 a*8
27-29| 112 a*6
40-42| 53 a*4
60-63| 23 a*6
58-60| 88 a*7
33| 40 aaaaa
// ----- odds and ends
58| 42 v
50| 45 v
54| 56 v
'''
KEY = dict(a='tg_straw', l='tg_lime', v='nt_reed1')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 72, 56, rock('sand'), "0-71| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='sand', shade='e', hedge='dry', ground=DIRT)
open_ = h.c != '#'; h.wild[:] = False; valley(h, 5, open_)
top = h.box(91, 12, 104, 20); h.ht[top] = 4                                                            # the survey mesa, up its own steps
for cx, cy, r, b in ((9, 9, 9, 5), (30, 7, 10, 5), (72, 7, 10, 5), (112, 6, 11, 5), (120, 18, 8, 5), (8, 22, 6, 5), (36, 18, 7, 5), (8, 52, 9, 5), (10, 65, 9, 5), (45, 68, 8, 5), (70, 63, 11, 5), (75, 47, 7, 5), (116, 48, 11, 5), (112, 64, 9, 5), (124, 60, 7, 5), (30, 44, 8, 5), (88, 14, 5, 5),
                     (46, 32, 5.5, 0), (79, 27, 0, 0) if 0 else (109, 31, 6, 0), (60, 58, 0, 0) if 0 else (12, 36, 0, 0) if 0 else (62, 49, 4.6, 0), (40, 61, 5, 0)):
    if r: dune(h, cx, cy, r, b, 3 if b else 2)
h.ridges = True; h.settle(); h.flight(98, 21, 3, 4, 'sand')
Y, X = np.mgrid[0:72, 0:130]; rip = (h.ht >= 5) & ((X + 2 * Y) % 7 < 3) & (Y % 2 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))                          # wind rows on the high sand
h.put('pf_minemouth', 23, 18); h.raws += [(1, 24, 20, 22778), (2, 24, 20, 0)]
h.lay(600, 56, 14, 92, 36, only=['lm_tram', 'cv_rail_h', 'wr_tower_wreck', 'wr_treb_broken']); h.lay(600, 32, 44, 66, 62, only=['wr_wartent', 'sh_campfire', 'wr_tent_bone', 'wr_tent_w', 'pf_lantern', 'fw_brazier', 'wr_supply', 'wr_bonecart', 'pf_logbench'])
for n, x, y in (('pf_signpost', 10, 33), ('pf_signpost', 120, 33), ('lm_pylon_off', 19, 26), ('lm_pylon', 45, 24) if 0 else ('lm_pylon', 32, 23), ('lm_pylon', 101, 12), ('lm_pylon_off', 93, 13), ('wr_tent_r', 27, 54), ('nr_ruin', 20, 53), ('nr_ruin', 86, 61), ('nr_col', 99, 50), ('nr_col', 104, 52), ('nr_colfall', 99, 58), ('x_dead_bone', 26, 28), ('x_dead_bone', 71, 38), ('x_dead_bone', 100, 28), ('x_dead_bone', 84, 40), ('x_dead_bone', 34, 60), ('x_dead_bone', 122, 34),
                ('x_boulder_sandstone', 14, 30), ('x_boulder_sandstone', 38, 35), ('x_boulder_sandstone', 88, 50), ('x_boulder_sandstone', 102, 64), ('x_boulder_sandstone', 50, 14), ('x_boulder_sandstone', 56, 26), ('x_boulder_sandstone', 114, 36), ('pf_sigpole', 58, 29), ('wr_bones0', 101, 55), ('wr_bones1', 102, 51)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
