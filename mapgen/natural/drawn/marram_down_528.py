"""Marram Down (528), the last of the coast road.  The idea: a great dune with a beacon on it.  Everything goes down from the beacon: three steps of dune, the road, the last
bank, the beach with a wreck on it, and the sledge run straight through all of them.  The salt-carters' court shuts the road at the east end; the chalk under it runs out into
the sea, so you can't go round by the sand.  0 beach and sea, 3 the road, 4 and 5 the dunes, 6 the beacon."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-60| 0 #*110
// the beacon
6-7| 50 .*10
8-10| 47 .*15
11-15| 48 .*13
// the upper dune
12-13| 30 .*13
14-17| 28 .*16 47 .*20
16-19| 27 .*42
18| 64 .*8
// the middle dune
19-20| 18 .*12 70 .*6
21-23| 18 .*64
24-25| 12 .*70
26-27| 12 .*10 24 .*58
// the shelf with the pond
14-17| 87 .*14
18-22| 84 .*20
23-24| 82 .*12
// the road
28-30| 12 .*16 32 .*36 70 .*31
31-34| 8 .*14 28 .*36 68 .*26
35-38| 0 .*50 50 .*45
39-43| 0 .*46 50 .*45
44-46| 0 .*13 26 .*20 50 .*40
47-49| 0 .*10 28 .*8 50 .*38
50-53| 0 .*8 76 .*12
28-29| 88 .*13
30| 96 .....
// the east heath
30-34| 102 .*8
35-38| 96 .*13
39-43| 97 .*11
44-47| 96 .*9
// the beach
52-66| 0 s*91
// roads
31-33| 104 _*6
33-38| 104 ___
37-39| 97 _*9
35-36| 98 __
28-30| 97 ___
28-29| 86 _*13
28-36| 86 ___
35-37| 70 _*19
36-38| 54 _*18
35-37| 40 _*16
37-39| 24 _*18
39-41| 8 _*18
39-47| 29 ___
37-50| 80 ___
28-36| 33 __
23-26| 33 __
22-23| 33 _*9
19-21| 40 __
14-17| 40 __
27-35| 62 __
22-25| 62 __
22-23| 57 _*7
20-21| 57 __
17-18| 54 _*5
16| 54 __
23-27| 98 __
// steps
15| 54 ^^
18| 40 ^^
19| 57 ^^
27| 33 ^^
26| 62 ^^
22| 98 ^^
48-50| 29 ^^^
51-53| 80 ^^^
// bare sand in the dunes
12-14| 32 =*7
14-15| 35 =*7
23-25| 14 =*8
25-26| 17 =*7
23-24| 84 =*9
24-25| 88 =*5
39-41| 101 =*6
8-13| 50 =*9
45-46| 41 =*5
21-22| 66 =*6
// the sea
65-79| 0 ~*110
64| 12 ~*8 58 ~*14
63| 60 ~*9
65| 0 s*11 21 s*36 74 s*16
66| 24 s*30 78 s*10
67| 30 s*16
53-64| 88 ~*22
// marram, long grass, trees
28-31| 13 "*6
31-33| 11 "*8
33-34| 30 "
31-34| 37 "*7
29-30| 40 "*6
32-34| 47 "*5
29-32| 70 "*7
33-34| 74 "*6
21-22| 42 "*6
24-25| 38 "*7
24-26| 68 "*7
21| 74 "*5
17| 60 "*5
16| 61 "*5
12-14| 44 .
19-21| 86 "*5
41-43| 12 "*6
43-45| 34 "*6
41-42| 36 "*8
40-41| 86 "*5
43-46| 86 "*4
42-45| 99 "*5
33-34| 98 .
20-22| 101 """
29| 22 T
36| 13 T
34| 24 T
31| 56 T
29| 54 T
33| 68 T
40| 47 T
42| 52 T
45| 51 T
38| 91 T
25| 47 T
23| 51 T
26| 29 T
17| 31 T
14| 30 T
17| 48 T
18| 65 T
23| 78 T
18| 84 T
16| 101 T
33| 82 T
36| 107 T
44| 107 T
31| 30 hh
33| 65 hh
30| 58 hhh
39| 56 hhh
39| 27 hh
41| 32 hh
43| 26 hh
44| 28 h
46| 22 h
38| 20 ff
30| 66 ff
34| 45 ff
34| 84 ff
22| 48 ff
25| 58 ff
35| 28 ff
41| 27 ff
46| 33 ff
42-46| 0 #
47| 1 hh 5 hhh
45| 8 hh
43| 9 hh
49| 2 ff
51| 77 hh
49| 84 hhh
46| 90 hh
40| 93 .
20| 95 hh
14| 97 hh
9| 48 hh
11| 60 hh
// the sledge run
16-47| 51 .==.
36-37| 50 _*8
15| 52 ^^
20| 52 ^^
27| 52 ^^
48-50| 52 ^^
23-27| 83 .*13
26-27| 96 #
// on the sand
56| 34 g 44 g 60 g 70 g 37 g
55| 66 gg
57| 45 g 61 g
59| 4 g 36 g 72 g 84 g
61| 5 g 63 g
58| 9 gg
60| 79 g 86 g
'''
KEY = dict(T='nt_teal_a', f=[4941, 4941], g=17519)
h = Sketch(110, 80, 56, rock('bone'), "0-79| 0", COVER, KEY, wood=['nt_teal_a'], water=('auto', 'Ocean', 'rejuvenation'), roads=[('auto', 'Dirt', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation')], steps='sand', sand='Sand shore', pond=('auto', 'Sea(Grass)', 'rejuvenation'))
h.coast(3, (0, 0, 64), (1, 5, 51), (6, 12, 49), (13, 20, 47), (21, 33, 48), (34, 38, 49), (39, 47, 47), (48, 56, 48), (57, 66, 50), (67, 76, 52), (77, 85, 51), (86, 90, 54), (91, 98, 60), (99, 104, 57), (105, 109, 55))
h.level(4, (0, 9, 23), (10, 22, 25), (23, 36, 27), (37, 45, 25), (46, 57, 27), (58, 66, 26), (67, 79, 27), (80, 85, 25), (86, 103, 22), (104, 109, 26))
h.level(5, (0, 15, 17), (16, 26, 18), (27, 35, 17), (36, 45, 18), (46, 55, 20), (56, 69, 19), (70, 83, 17), (84, 103, 12), (104, 109, 19))
h.level(6, (0, 24, 5), (25, 44, 9), (45, 62, 15), (63, 80, 8), (81, 109, 6))
h.settle(); h.wet &= h.ht == 0; h.sand = (h.ht == 0) & ~h.wet; h.wild &= h.ht > 2; h.wild |= (h.ht > 2) & (h.c == '~'); h.rocky |= np.isin(h.ht, (1, 2)); spur = h.box(94, 37, 95, 58); h.raise_(4, spur); h.settle(); h.rocky |= spur; h.wild &= ~spur; h.rocky[h.ht == 4] &= spur[h.ht == 4]
pool = h.box(90, 14, 96, 17) | h.box(89, 15, 97, 16); h.green |= pool; h.wet |= pool
h.keep(528, (95, 29, 101, 35), (63, 39, 82, 48), (0, 36, 7, 41)); h.lay(528, 12, 57, 34, 63)
for n, x, y in (('pf_beacon', 54, 5), ('pf_beacon', 57, 5), ('pf_stonebench', 60, 8), ('pf_signpost', 54, 13), ('pf_signpost', 105, 28), ('pf_sledge', 50, 14), ('nt_log', 87, 20), ('pf_seastack2', 20, 70), ('pf_seaarch', 96, 66), ('ck_boulder', 70, 60), ('nt_log', 40, 58), ('hb_boat1', 56, 61), ('hb_rope', 66, 63), ('ck_boulder', 86, 57), ('hb_buoy', 48, 71)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
