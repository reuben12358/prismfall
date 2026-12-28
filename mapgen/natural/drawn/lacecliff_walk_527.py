"""Lacecliff Walk (527).  The idea: white cliffs, three steps down to the sea, worn into arches.  The road keeps to the top; the two coves are where the cliff has come down
far enough for stairs.  In the middle an old court of four lanterns stands across the way, a wood on one side of it and a chalk spur on the other, so there is no way round.
0 the sea and the coves, 1 and 2 bare chalk, 3 the heath, 4 the high down with the dew pond."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-50| 0 #*140
// the west heath
6-8| 9 .*18 31 .*10
9-12| 1 .*42
6-12| 42 .*13
13-15| 1 .*52
16-17| 1 .*24 34 .*18
18| 0 .*24 34 .*18
19-22| 0 .*56
23-24| 0 .*56
25-27| 4 .*52
28-29| 8 .*22 32 .*24
30-31| 14 .*12 28 .*12 44 .*12
32-35| 28 .*13 46 .*10
36-41| 29 .*12
33-41| 57 .*7
42-47| 57 .*7
30-32| 57 .*8
29| 57 .*12
// the middle
17-24| 65 .*20
25-28| 65 ...... 74 .*13
29-32| 65 .*24
33-36| 65 .*42
37-41| 66 .*16 86 .*18
12-16| 72 .*9
// east: the arches, the heath, the lamp
11-15| 90 .*48
16-18| 88 .*51
19-24| 98 .*42
25-28| 96 .*42
29-32| 94 .*36
33-37| 98 .*30
38-41| 106 .*22
42-52| 111 .*14
22-26| 136 .*4
// the high down
6-10| 90 .*46
// roads
22-24| 126 _*14
20-22| 110 _*18
19-21| 106 _*8
19-30| 103 ___
30-34| 103 ___
33-35| 80 _*24
24-35| 78 ___
20-25| 76 ___
18-20| 66 _*12
20-30| 66 ___
29-31| 58 _*10
31-41| 58 ___
20-21| 50 _*12
21-23| 42 _*10
19-21| 34 _*10
21-23| 24 _*12
23-25| 12 _*14
21-23| 6 _*8
19-21| 0 _*8
23-38| 31 ___
35-37| 91 ___
22-47| 118 ___
10| 95 __ 124 __
11-19| 95 __ 124 __
18-19| 95 _*10
// steps
10| 95 ^^ 124 ^^
38-40| 31 ^^^
37-39| 91 ^^^
// the sea and the coves
51-63| 0 ~*140
41-50| 0 ~*140
41-49| 21 s*23
43-50| 66 s*14
40-50| 80 s*22
50| 27 s*12
51| 30 s*6
50| 80 ~~ 98 ~*4
51| 86 s*10
49-50| 67 ~~~~
50| 71 ~*8
47-50| 76 ~*7
49| 82 ~~
// trees by hand, long grass, thrift
6-8| 10 ##
8| 38 T
12| 8 T
14| 38 T
10-13| 23 "*6
6-7| 31 hhh
11| 5 hhh
15| 19 hh
8| 51 T
12| 44 hhh
13| 28 T
29| 38 T
31| 40 ,
20| 26 hh
25| 26 h
19| 12 hhhh
28| 24 T
30| 30 hh
36| 34 T
37| 36 hh
33| 59 .
35-37| 62 "
22-23| 72 "*3
27-29| 90 "*4
30| 89 hhh
24-26| 86 "*5
23| 84 T
29| 84 T
36| 68 T
38| 80 T
37| 101 hh
12| 98 T
15| 121 T
18| 109 T
14| 129 "*5
15| 129 "*5
16| 130 "*3
13| 118 hhhh
25| 118 .
25| 113 T
31| 108 hhhh
28| 115 hhh
33| 107 hh
36| 128 T
31| 116 ,
39| 124 hh
26| 107 hhh
42| 114 hhh
51| 114 hh 120 hh
8| 94 T
7| 104 hhh
8| 122 T
13-15| 2 "*7
14-16| 3 "*7
10-11| 14 "*6
14-15| 14 "*5
24-26| 40 "*8
27-28| 42 "*6
30-32| 32 .
31-34| 35 "*5
27| 17 "*6
28| 16 "*6
20-22| 80 "*4
38-40| 70 "*6
36| 72 "*6
26-28| 82 "*4
12-14| 104 "*7
13-15| 112 "*6
26-29| 122 "*7
30-31| 121 "*6
24-26| 109 """
35-37| 122 "*5
8-9| 99 """
7| 114 "*6
18| 12 T
17| 28 #
12| 24 T
26| 28 T
29| 25 T
32| 48 #
23| 73 T
31| 74 T
38| 88 T
16| 101 T
26| 100 T
27| 130 T
34| 112 T
17| 132 T
8| 20 tt
9| 21 ttt
12-13| 36 ff
18-19| 46 tt
24| 20 hh
25| 8 hhh
17| 14 hhh
16| 40 hhh
26| 34 hh
25| 28 hh
36| 34 tt
37| 30 t
21| 70 tt
22| 70 tt
32| 82 hhh
36| 95 hh
32| 98 tt
23| 106 hh
24| 114 tt
25| 114 tt
18| 117 hh
25| 128 hh
40| 114 hh
44| 113 tt
46| 121 tt
47| 121 tt
9| 118 tt
8| 130 hh
14| 92 hh
17| 108 hhh
'''
KEY = dict(T='nt_teal_a', P='nt_pine_a', t=[5639, 5651], f=[4941, 4941], r='S_rock0')
h = Sketch(140, 64, 56, rock('chalk'), "0-63| 0", COVER, KEY, wood=['nt_teal_a'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Dirt', 'rejuvenation')], steps='chalk', sand='Sand shore', rocky=(), pond=('auto', 'Sea(Grass)', 'rejuvenation'))
h.coast(3, (0, 5, 43), (6, 13, 45), (14, 18, 42), (19, 26, 39), (27, 37, 38), (38, 43, 39), (44, 49, 42), (50, 55, 44), (56, 63, 48), (64, 69, 41), (70, 77, 40), (78, 80, 43), (81, 87, 38), (88, 97, 37), (98, 102, 39), (103, 109, 43), (110, 112, 48), (113, 123, 51), (124, 128, 46), (129, 133, 42), (134, 139, 36))
h.level(4, (0, 6, 3), (7, 27, 4), (28, 33, 5), (34, 41, 4), (42, 60, 3), (61, 74, 5), (75, 86, 9), (87, 99, 10), (100, 112, 9), (113, 122, 11), (123, 131, 10), (132, 139, 8)); h.level(5, (0, 70, 1), (71, 84, 5), (85, 104, 3), (105, 139, 2))
spur = h.box(53, 28, 56, 45); h.raise_(4, spur); h.settle(); h.rocky |= np.isin(h.ht, (1, 2)) | spur; h.wild &= ~spur      # the chalk spur from the court down to the cliff
h.wet &= h.ht == 0; h.sand &= h.ht == 0; h.wild &= h.ht > 2
h.green |= h.box(110, 4, 118, 7); h.wet |= h.box(111, 4, 117, 7) | h.box(110, 5, 118, 6)
h.keep(527, (56, 22, 64, 28))
h.tile('nt_rocks_s1', (75, 48))
for n, x, y in (('pf_lacearch', 101, 25), ('pf_seaarch', 17, 53), ('pf_lacearch', 46, 52), ('pf_seastack', 63, 55), ('pf_seastack2', 84, 56), ('pf_lacearch', 104, 53), ('pf_seastack', 133, 50), ('pf_seastack2', 6, 56), ('ck_boulder', 60, 58), ('hb_boat2', 37, 52),
                ('pf_signpost', 136, 20), ('pf_roadstone', 129, 26), ('pf_shrine', 0, 0), ('pf_stonebench', 57, 40), ('gl_shed', 111, 40), ('pf_sigpole', 104, 6), ('pf_beacon', 117, 46), ('sh_campfire', 32, 43), ('hb_shed', 39, 42), ('hb_boxes', 88, 43), ('hb_barrel', 98, 44),
                ('hb_rope', 44, 45), ('hb_barrels', 41, 44), ('pf_stonebench', 115, 48), ('nr_col', 49, 6), ('nr_col', 47, 11), ('nr_col', 41, 11), ('nr_col', 49, 8), ('ck_boulder', 40, 15), ('hb_boxes', 66, 47), ('hb_barrel2', 70, 45), ('ck_boulder', 100, 41), ('ck_boulder', 84, 42), ('nt_log', 94, 45), ('ck_boulder', 25, 47), ('hb_rope', 86, 47)):
    if (x, y) != (0, 0): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
