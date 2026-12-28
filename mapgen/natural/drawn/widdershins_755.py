"""Widdershins Walk (755).  The idea: you go round it the wrong way.  Four courts hang in the dark and every walk between them turns left; the first one's a sundial, and the only thing
standing in the middle of any of them is something that throws a shadow.  0 is the dark, 3 the courts."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-55| 0 '*100
// ----- the sundial court
15-17| 14 .*16
18-26| 9 .*26
27-29| 13 .*19
// ----- the south court
42-45| 18 .*30
46-55| 14 .*36
// ----- the colonnade court
11-13| 52 .*28
14-22| 49 .*34
23-25| 55 .*22
// ----- the gate court
30-33| 60 .*20
32-36| 90 .*10
34-37| 58 .*26
36-41| 58 .*42
42-48| 60 .*40
49| 64 .*28
50-51| 88 .*12
// ----- what's growing
19-20| 29 v*5
26-27| 14 b*7
47-49| 16 v*7
51-53| 40 b*7
12-13| 54 v*6
19-21| 76 b*6
36-38| 60 v*5
45-47| 68 b*7
32-33| 72 v*5
46-47| 88 v*7
// ----- the floors: slate laid in rings
22-26| 25 _*5
15-22| 62 _*5
44-46| 28 _*19
40-42| 64 _*36
34-42| 62 _*5
45-55| 32 _*5
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(100, 56, 60, rock('night'), "0-55| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='night', shade='n', ground=G4)
g = h.c != "'"; d = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.clip(4 - d, 0, 3); h.ridges = True
sky = h.ht == 0
h.raws += [(z, int(x), int(y), 505 if z == 1 else 0) for y, x in np.argwhere(sky) for z in (0, 1, 2)]
edge = ~sky & ND.binary_dilation(sky, np.ones((3, 3))); h.raws += [(0, int(x), int(y), 0) for y, x in np.argwhere(edge)]
def walk_(x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.raws += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
walk_(25, 29, 27, 45); walk_(47, 62, 42, 46); walk_(62, 66, 23, 33)
h.put('lm_sun', 19, 17)
T, P = 'x_tree_night', 'x_pine_night'                                                                   # one tree to a corner; the courts are kept swept
for n, x, y in ((T, 11, 21), (T, 29, 20) if 0 else (P, 30, 22), (T, 14, 14), (P, 25, 14), (T, 18, 43), (P, 40, 48), (T, 15, 49), (T, 44, 48), (P, 18, 51), (T, 53, 12) if 0 else (P, 51, 17), (T, 77, 12), (P, 79, 17), (T, 67, 33), (T, 81, 36), (P, 96, 32), (T, 63, 44), (P, 94, 45), (P, 76, 32)): h.put(n, x, y)
def col(x, y):
    """a column, and its shadow on the side the light's on"""
    h.put('nr_col', x, y); [h.raws.append((1, x - k, y + 1 - k, K.P1('L_floorpatch_%02d' % (18 + k)))) for k in (1, 2)]
for x in range(68, 97, 5): col(x, 37); col(x, 43)
for x in range(56, 77, 5): col(x, 13)
for y in (47, 51): col(30, y); col(38, y)
for n, x, y in (('pf_signpost', 24, 21), ('pf_signpost', 92, 37), ('pf_signpost', 38, 50) if 0 else ('mn_statue', 53, 17), ('mn_statue', 74, 17), ('mn_statue', 14, 22), ('mn_statue', 27, 22) if 0 else ('mn_statue', 31, 26), ('gl_lamp', 61, 34) if 0 else ('fw_brazier', 58, 45), ('fw_brazier', 66, 35), ('fw_brazier', 78, 35), ('fw_brazier', 24, 45), ('fw_brazier', 45, 47), ('pf_signpost', 38, 50), ('L_rock0', 63, 35), ('nr_colfall', 85, 47), ('nr_colfall', 20, 53), ('mn_oculus', 72, 22), ('x_boulder_violet', 90, 34), ('x_boulder_violet', 13, 26), ('x_boulder_violet', 41, 51), ('L_stal', 57, 24), ('L_stal', 97, 40) if 0 else ('L_stal', 16, 29) if 0 else ('L_stal', 60, 46)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
