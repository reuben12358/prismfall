"""Leechman's Walk (640).  The idea: there is no road here, there's a plank.  It goes from one lump of peat to the next across black water, and every lump has somebody's hut on it.
0 the mire, 3 the bank the caverns open in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 ~*78
// ----- the dry edges
0-6| 0 #*78
7-10| 0 #*46 64 #*14
11-15| 0 #*30 33 #*9 66 #*12
16-19| 0 #*11 62 #*16
20-23| 0 #*5
9-15| 46 .*16
16-19| 0 #*11
45-50| 0 #*4
47-51| 0 #*7 74 #*4
52-55| 0 #*12 27 #*51
51| 40 #*20
44-51| 73 #*5
// ----- the landing from Mirefen
31-39| 0 .*8
33-38| 0 .*13
40-41| 0 ..
// ----- the first lump
19-28| 13 .*9
20-27| 12 .*11
// ----- the leech-gatherers'
32-39| 26 .*15
33-38| 16 .*8
39| 17 .*6
40| 20 .*5
30-31| 28 .*7
// ----- the cavern bank
10-13| 46 .*14
14-17| 46 ....
18-30| 42 .*19
22-26| 40 ..
19-30| 60 .*5
// ----- the apothecary's
35-41| 43 .*15
42-43| 45 .*11
// ----- the east landing
22-33| 63 .*14
26-30| 76 ..
34| 66 .*10
// ----- the fen pier
51-54| 14 .*11
50-51| 16 .*8
55| 18 .*5
// ----- wood on the lumps
19-21| 18 #*5
32-33| 35 #*6
37-38| 26 ###
24-26| 57 ####
41-42| 52 ####
22-23| 73 ####
31-32| 1 ####
11| 57 ###
// ----- what grows
23-25| 42 w*2
20-23| 47 "*6
25-27| 14 "*4
27-29| 65 w*4
36-38| 6 .
38-39| 32 "*6
52-53| 20 "*4
37-39| 50 w*4
31-32| 68 "*6
// ----- reeds
32| 12 v
31| 9 v
28| 21 v
22| 11 v
39| 25 v
31| 40 v
36| 58 v
40| 58 v
33| 62 v
24| 62 v
30| 44 v
50| 24 v
49| 15 v
'''
KEY = dict(v='nt_reed1', w='tg_ash')
h = Sketch(78, 56, 60, rock('moss'), "0-55| 0", COVER, KEY, wood=['nt_pine_a', 'nt_olive', 'nt_pine_a'], water=('auto', 'Cave Pool', 'pf'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='moss')
for i in range(3): h.raise_(3 - i, h.box(45 - i, 0, 64 + i, 14 + i)); h.raise_(3 - i, h.box(0, 0, 42 + i, 11 + i))
h.settle(); h.wet &= h.ht == 0; h.flight(46, 14, 3, 3, 'moss')
for b in ((12, 34, 17, 36), (23, 34, 27, 36), (39, 35, 44, 37), (46, 30, 48, 35), (16, 28, 18, 33), (18, 39, 21, 50), (59, 38, 66, 39), (64, 34, 66, 38), (62, 27, 64, 29)): h.planks(*b, 'pier')
h.put('pf_minemouth', 55, 15); h.raws += [(1, 56, 17, 22778), (2, 56, 17, 0)]
h.house('gl_shed', 35, 35); h.house('gl_flat1', 50, 40); h.house('gl_shed', 21, 24)
for n, x, y in (('pf_signpost', 53, 19), ('pf_signpost', 69, 25), ('pf_signpost', 7, 34), ('pf_signpost', 16, 51), ('hb_crates4', 49, 24), ('pf_p_net', 29, 32), ('hb_barrel2', 48, 38), ('pf_wlamp', 22, 32), ('pf_wlamp', 58, 26) if 0 else ('pf_wlamp', 56, 37), ('hb_boat1', 6, 40), ('hb_boat2', 33, 41), ('hb_boat3', 61, 42), ('hb_boat1', 24, 30), ('hb_boxes', 54, 39), ('nt_stump_big', 71, 30), ('x_dead_char', 9, 32), ('x_dead_char', 38, 28), ('x_dead_char', 63, 46), ('x_dead_char', 30, 46), ('x_dead_char', 8, 47),
                ('x_boulder_moss', 60, 20), ('x_boulder_moss', 22, 52), ('hb_posts2', 26, 42), ('hb_post1', 47, 45), ('hb_posts3', 68, 42), ('hb_post2', 12, 43), ('pf_shrine', 60, 9) if 0 else ('nt_log', 58, 12)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
