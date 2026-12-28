"""The Obsidian Barrows (760).  The idea: a street of the dead.  Black mounds in ranks, every one with its door to the south and a mirror where the door was, and the road goes up the
middle like a procession.  Over on its own rock there's one more mirror with no mound behind it.  0 is the dark, 3 the ground, 5 a barrow's back."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-57| 0 '*88
// ----- the procession
31-46| 21 .*33
47-57| 20 .*32
23-37| 26 .*36
// ----- the rim road east
23-30| 60 .*28
23-34| 74 .*14
20-22| 60 .*7
31-33| 72 .*10
// ----- the ridge
6-15| 36 .*20
5| 39 .*10
// ----- the mirror's own rock
18-28| 4 .*12
17| 7 .*6
// ----- the roads
30-57| 32 _*5
27-30| 32 _*56
7-15| 45 _*5
23-27| 45 _*5
// ----- what grows on graves
24-26| 27 b*5
32-34| 58 .
31-33| 52 v*6
48-51| 22 v*6
53-55| 42 b*6
37-39| 45 .
9-12| 37 b*5
11-13| 51 v*4
27-28| 5 v*5
32-33| 77 v*6
24-25| 81 b*5
'''
KEY = dict(v='tg_violet', b='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(88, 58, 60, rock('night'), "0-57| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'dusk')], steps='night', shade='n', ground=G4)
isles(h); grate(h, 45, 49, 15, 24); grate(h, 14, 27, 26, 29)
def barrow(x, y, w=7, d=4):
    """a mound and its mirror"""
    h.raise_(4, h.box(x, y, x + w - 1, y + d - 1)); h.raise_(5, h.box(x + 1, y + 1, x + w - 2, y + d - 2)); h.put('mn_mirror', x + w // 2, y + d - 1)
for x, y in ((24, 37), (40, 36), (24, 42), (40, 42), (24, 32), (52, 23)): barrow(x, y) if (x, y) not in ((40, 36),) else barrow(42, 37, 6)
def grave(x, y, k=0):
    S = K.STAMPS['gl_graves']; c, r = ((3, 4), (5, 4), (3, 6), (5, 6))[k % 4]
    for j in (0, 1): h.raws.append((1, x, y + j, max(int(S['layers'][z][r + j][c]) for z in range(3)))) if max(int(S['layers'][z][r + j][c]) for z in range(3)) else None
for k, (x, y) in enumerate([(x, y) for y in (32, 38, 44, 50) for x in (50, 52)] + [(x, 52) for x in (41, 43, 45)] + [(22, 35), (22, 40), (22, 45), (56, 24), (59, 24)] + [(x, 31) for x in (41, 43, 45, 47)]): h.ht[y:y + 2, x].min() == 3 and h.ht[y:y + 2, x].max() == 3 and grave(x, y, k)
h.put('gt_tower', 39, 7); h.put('gt_tower', 51, 4) if 0 else None
T, P = 'x_tree_night', 'x_pine_night'
for n, x, y in ((T, 37, 5) if 0 else (P, 42, 5), (P, 53, 7), (T, 13, 17) if 0 else (P, 13, 18), (P, 5, 19), (T, 64, 20), (T, 83, 29) if 0 else (P, 72, 31), (P, 85, 31), (T, 47, 49), (P, 21, 53), (T, 27, 52), (P, 40, 48)): h.put(n, x, y)
for n, x, y in (('pf_signpost', 80, 26), ('pf_signpost', 38, 51), ('pf_roadstone', 43, 28), ('fw_brazier', 30, 47), ('fw_brazier', 38, 45), ('fw_brazier', 30, 40), ('fw_brazier', 38, 40), ('fw_brazier', 30, 34), ('fw_brazier', 38, 34), ('fw_brazier', 76, 23), ('mn_mirror', 11, 20), ('nr_ruin', 26, 46) if 0 else ('nr_colfall', 28, 50), ('nr_col', 9, 22), ('nr_col', 13, 22), ('nr_col', 30, 52), ('nr_col', 38, 53) if 0 else ('nr_col', 44, 13), ('nr_col', 50, 13), ('L_stal', 60, 21), ('L_stal', 5, 23), ('x_boulder_violet', 57, 34), ('x_boulder_violet', 41, 13), ('x_boulder_violet', 78, 31), ('wr_bones1', 38, 11), ('wr_bones1', 24, 47)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
