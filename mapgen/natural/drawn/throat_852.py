"""The Throat (852).  The idea: it swallows.  The river comes in with you at the mouth, and the cave's made in rings, wide and then tight and then wide again, all the way down; and it's
the river that has the straight run of it and you that have to keep getting out of its way.  0 the floor, 3 the dark."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-91| 0 #*64
// ----- the mouth: first ring
0-7| 25 .*19
8-9| 27 .*15
// ----- second
10-17| 24 .*20
18-21| 20 .*25
// ----- third, with a pocket each side
22-34| 13 .*42
31-37| 6 .*12
26-29| 13 .*42
35-41| 28 .*24
33-38| 42 .*10
// ----- the tight place
42-44| 21 .*19
45-52| 19 .*22
53-55| 21 .*19
// ----- fourth
56-75| 11 .*32
56-59| 13 .*28
// ----- the smugglers' chapel, out of the air pocket
57-70| 48 .*12
62-68| 42 .*8
// ----- the last rings
76-78| 22 .*18
79-85| 20 .*20
86-91| 24 .*16
// ----- the river, all the way
0-16| 37 ~*5
17-18| 36 ~~~~
22-25| 18 ~*24
19-21| 36 ~~~~
26-34| 18 ~*9
35-44| 22 ~*6
45-52| 21 ~*6
53-55| 22 ~*6
56-59| 16 ~*12
60-66| 15 ~*13
67-70| 18 ~*10
71-78| 23 ~*5
79-85| 22 ~*6
86-91| 25 ~~~~
// ----- the road
0-91| 30 _*5
27-29| 14 _*40
61-63| 12 _*19
62-64| 34 _*17
// ----- what grows where there's no light
11-13| 26 l*4
31-33| 40 l*6
33-35| 7 l*4
47-50| 36 l*4
71-73| 36 l*5
65-67| 50 l*6
73-74| 15 l*6
81-83| 36 .
// ----- fungus where it drips
9| 28 b
20| 22 g
30| 14 b
36| 30 g
51| 28 b
58| 14 g
68| 15 b
80| 28 g
88| 37 b
60| 57 g
33| 48 g
'''
KEY = dict(l='tg_lime', g='cv_fung0', b='cv_fung1')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(64, 92, 57, rock('slate'), "0-91| 0", COVER, KEY, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk')], steps='slate', shade='n', ground=G4)
g = h.c != '#'; valley(h, 3, g); h.ridges = True; h.settle(); h.wet &= h.ht == 0; h.wild[:] = False
h.raws += [(0, int(x), int(y), K.P1('L_m3a' if (x + y) % 2 else 'L_m3b')) for y, x in np.argwhere(h.ht >= 3)]
h.planks(28, 21, 36, 26, 'pier'); h.planks(15, 27, 28, 29, 'pier'); h.planks(13, 61, 29, 63, 'pier')
for n, x, y in (('pf_signpost', 28, 5), ('pf_signpost', 28, 86), ('cv_cart', 28, 13), ('hb_barrel2', 27, 11), ('sh_campfire', 25, 14) if 0 else ('fw_brazier', 28, 10), ('hb_boat1', 44, 33) if 0 else ('hb_boat1', 38, 5), ('hb_boat2', 21, 33), ('hb_boat2', 19, 58), ('hb_boat1', 23, 82), ('pf_shrine', 51, 53) if 0 else ('mn_oculus', 52, 60) if 'mn_oculus' in K.STAMPS and 0 else ('hb_crates4', 54, 63), ('hb_barrel2', 49, 60), ('hb_barrel2', 57, 60), ('fw_stone', 10, 31), ('nr_colfall', 39, 38), ('pf_shrine', 52, 55),
                ('cv_lamp_on', 29, 3), ('cv_lamp_on', 35, 3), ('cv_lamp_on', 29, 16), ('cv_lamp_on', 35, 19), ('cv_lamp_on', 36, 26), ('cv_lamp_on', 28, 38), ('cv_lamp_on', 36, 44), ('cv_lamp_on', 29, 52), ('cv_lamp_on', 36, 59), ('cv_lamp_on', 12, 59), ('cv_lamp_on', 29, 68), ('cv_lamp_on', 36, 76), ('cv_lamp_on', 28, 84), ('cv_lamp_on', 45, 61), ('cv_lamp_on', 51, 27) if 0 else ('cv_lamp_on', 50, 30),
                ('E_stal', 26, 3) if 0 else ('L_stal', 26, 3), ('L_stal', 22, 18), ('L_stal', 43, 18), ('L_stal', 45, 32), ('L_stal', 8, 36), ('L_stal', 37, 48), ('L_stal', 19, 46), ('L_stal', 40, 57), ('L_stal', 12, 67), ('L_stal', 58, 68), ('L_stal', 38, 73), ('L_stal', 37, 80), ('L_stal', 20, 83), ('x_boulder_slate', 41, 24), ('x_boulder_slate', 52, 32), ('x_boulder_slate', 37, 39), ('x_boulder_slate', 38, 67), ('x_boulder_slate', 18, 73), ('x_boulder_slate', 36, 86), ('x_boulder_slate', 14, 33), ('cv_xsea2', 14, 30), ('cv_xsea2', 49, 36), ('cv_xsea2', 40, 70), ('cv_xsea2', 48, 58), ('cv_xsea2', 59, 58), ('cv_xsea2', 20, 49)): h.put(n, x, y) if n in K.STAMPS else print('no', n)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
