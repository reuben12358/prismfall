"""The Marrow Road (620).  The idea: the diggers have cut this valley, not the river.  The rock is the brown of a split bone, the road goes along the bottom of it past one hole after
another, and the biggest hole is a doorway.  0 the pit, 2 the road, up to 8 the walls."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-69| 0 #*130
// ----- in from the west
26-33| 4 .*38
33-36| 0 .*12
34-42| 24 .*31
29-33| 44 .*10
// ----- the gap everybody has to go through
34-41| 55 .*6
// ----- before the skull
35-38| 61 .*9
39-46| 57 .*34
36-41| 70 .*18
// ----- the east
31-41| 86 .*17
25-33| 88 .*34
22-36| 100 .*18
33-37| 96 .*34
// ----- the road to Sinkfield
0-5| 105 .*6
6-22| 102 .*12
6-10| 112 .*12
// ----- the first terrace, the ridge
13-20| 22 .*8
19-26| 27 .*4
13-17| 86 .*7
17-26| 88 .*4
// ----- the south-west
43-59| 43 .*9
57-62| 36 .*13
60-64| 24 .*18
47-56| 28 .*9
55-62| 26 .*5
// ----- the south-east
42-62| 80 .*5
60-65| 58 .*26
// ----- the bluff and the mesa
36-48| 119 .*6
47-60| 118 .*6
58-64| 103 .*20
51-60| 102 .*6
// ----- what grows
28-31| 8 r*8
37-40| 34 r*6
50-55| 45 r*6
40-43| 76 r*8
27-30| 104 r*8
12-15| 103 .
61-63| 32 r*7
62-64| 68 r*7
7-9| 113 r*5
61-63| 108 r*7
'''
KEY = dict(r='tg_rust')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 70, 56, rock('brown'), "0-69| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), steps='brown', shade='e', hedge='dry', ground=DIRT)
g = h.c != '#'; h.wild[:] = False; valley(h, 6, g, 2); h.ridges = True
pit = h.box(60, 48, 73, 57); h.ht[pit] = 0; h.settle(); h.flight(66, 46, 3, 2, 'brown')
Y, X = np.mgrid[0:70, 0:130]; rip = (h.ht >= 8) & ((X + 2 * Y) % 7 < 3) & (Y % 2 == 0)
for y, x in np.argwhere(rip): h.tile('wr_ripple%d' % ((x + y) % 3), (x, y))
for y in range(35, 39): h.tile('nr_wall_v', (61, y)); h.tile('nr_wall_v', (69, y))
h.lay(620, 44, 24, 56, 40, only=['wr_wartent', 'wr_tally', 'wr_tripod', 'wr_sacks']); h.lay(620, 58, 28, 76, 42, only=['pf_minemouth', 'wr_ban_bone', 'wr_bonecart'])
h.raws += [(1, 65, 34, 22778), (2, 65, 34, 0)] if False else []
for n, x, y in (('fw_brazier', 60, 38), ('fw_brazier', 70, 38), ('pf_signpost', 8, 32), ('pf_signpost', 104, 13), ('pf_roadstone', 67, 53), ('nr_ruin', 61, 49), ('wr_tent_w', 16, 28), ('wr_tent_bone', 31, 36), ('wr_tent_bone', 80, 37), ('wr_bonecart', 20, 31), ('wr_bonecart', 34, 28), ('wr_bonecart', 114, 34), ('hb_salt0', 57, 43), ('hb_salt1', 72, 37), ('wr_supply', 82, 41), ('x_dead_bone', 48, 44), ('x_dead_bone', 90, 27), ('x_dead_bone', 122, 52), ('x_dead_bone', 30, 58), ('x_dead_bone', 78, 61), ('x_dead_bone', 106, 18),
                ('x_boulder_rust', 14, 34), ('x_boulder_rust', 30, 41), ('x_boulder_rust', 96, 38), ('x_boulder_rust', 116, 24), ('x_boulder_rust', 81, 52), ('x_boulder_rust', 44, 61), ('x_boulder_rust', 24, 18), ('wr_trench0', 62, 52), ('wr_trench1', 63, 52), ('wr_trench0', 64, 52), ('wr_trench1', 70, 51), ('wr_trench0', 71, 51), ('cv_tools', 60, 55), ('cv_tools', 72, 53), ('wr_bones0', 62, 56), ('wr_bones1', 71, 56), ('cv_cart', 73, 55)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
