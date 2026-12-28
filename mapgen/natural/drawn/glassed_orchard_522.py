"""The Glassed Orchard (522).  The idea: Pruett's orchard, still in its rows, every tree of it glass.  You step out of green grass between two posts and into it.
1 the low rows and the pond, 2 and 4 the banks, 3 the middle rows, 5 the house.  It gets worse toward the house: the crystals stand thickest where it began."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
LEVELS = """
0-3| 1:14 2:16 3:23 4:25 5
4-12| 1:14 2:15 3:24 4:25 5
13-14| 1:14 2:15 3:24 4:25 5:38 4
15| 1:14 2:15 3:24 4
16| 1:14 2:15 3:24 4:39 3
17-24| 1:14 2:15 3
25-28| 1:13 2:15 3
29| 1:13 2:15 3:27 2:36 3
30| 1:14 2
31| 1:15 2:28 1:35 2
32-39| 1
"""
COVER = '''
0-1| 0 #*44
0-14| 41 ###
15-29| 42 ##
30-39| 41 ###
37-39| 6 #*35
2| 0 #*3
12-15| 0 #
24-29| 0 ##
36| 14 ###
38-39| 22 .*16
37| 22 .*8
0-1| 27 .*13
2| 36 .
// green ground, up to the posts
30-39| 0 `*4
31-33| 4 `
30-31| 4 .
// the way through
35-37| 5 _*8
33-35| 8 _*13
32-34| 17 ____
31| 18 ___
30| 18 ___
28| 18 ___
25-28| 18 ___
22-26| 19 ___
19-22| 20 _*8
18-20| 25 _*11
17| 33 ___
15| 33 ___
10-13| 32 ____
9-10| 30 ____
11-13| 34 _
22-24| 26 _*13
// the way down the west rows
26-34| 5 ..
14-27| 2 ___
11-14| 3 _*5
12-14| 7 _*6
// steps
29| 18 ^^^
31| 18 ^^^
14| 33 ^^^
16| 33 ^^^
// the rows
4| 5 t..t..t
9| 5 t..t
18| 8 t..t
30| 8 t..t
5| 18 t..t
10| 18 t..t
15| 18 t
26| 24 t
21| 40 t
26| 28 t..t
27| 39 t
4| 26 p
6| 40 .
34| 27 t..t..t..t
35| 24 .
// what grew between
6| 4 "*8
30| 1 H.
32-33| 0 H
39| 1 H
12| 1 h
15| 6 hh
16| 11 ""
28| 7 "*5
31| 9 hh
7| 17 "*5
12| 17 "*4
13| 17 hh
24| 16 "
27-28| 22 "*3
18| 38 "*3
19| 38 "*3
20| 22 h
28| 27 hh
27| 33 "*4
28| 33 "*4
33| 30 hh
36| 31 "*5
// the pond
20| 6 ~*5
21-23| 5 ~*8
24| 6 ~*6
25| 7 ~*4
// where it began
2| 37 e.e
3| 36 c...c
5| 36 c...e
8| 40 e
12| 26 c
7| 25 e
9| 26 b
11| 39 b
'''
WAIVE = {(0, 0)}                                                                                      # the one that sets the weather: nobody goes there
KEY = dict(H=4852, t='x_tree_glass', p='x_pine_glass', T='tr_oak2', e='cr_clear_e', c='cr_blue_c', b='cr_blue_e')
h = Sketch(44, 40, 52, rock('ice'), LEVELS, COVER, KEY, wood=['x_tree_glass'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='glass', ground=10395)
for n, x, y in (('kf_aframe', 28, 2), ('nr_col', 4, 32), ('nr_col', 4, 38), ('hb_barrel2', 26, 7), ('pf_stonebench', 36, 9), ('pf_wlamp', 36, 11), ('nt_birch_h', 8, 19), ('cr_blue_e', 14, 31), ('cr_clear_e', 22, 32)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
