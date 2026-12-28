"""The Thornwar Marches (861).  The idea: every step in the hill is a line somebody held.  Stakes along the lip of each one, pointing down at whoever was coming up, and behind the third
there's a garrison that nobody's told.  The trees caught fire that year and they're still burning.  0 the foot of it, 4 the rain camp, 8 the garrison, 12 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-91| 0 #*72
// ----- the top
0-8| 32 .*10
8-13| 22 .*32
12-20| 11 .*36
12-20| 46 .*16
// ----- the garrison
28-41| 14 .*48
34-44| 12 .*24
27-36| 50 .*16
// ----- the rain camp
51-63| 9 .*22
53-63| 23 .*32
56-64| 45 .*11
64-65| 22 .*10
// ----- the foot of it
70-80| 0 .*62
70-86| 56 .*8
// ----- the puddle that got big
54-56| 52 ~*8
57-59| 51 ~*11
60-61| 52 ~*9
// ----- the road
0-11| 34 _*5
9-11| 22 _*16
9-21| 22 _*5
26-46| 22 _*5
44-46| 14 _*12
44-49| 14 _*5
54-56| 14 _*16
51-56| 14 _*5
58-60| 26 _*24
54-60| 26 ____
60-65| 50 _*5
70-76| 50 _*5
74-78| 0 _*55
// ----- what's grown over it
10-12| 42 r*9
13-15| 30 r*7
17-18| 12 r*8
14-16| 53 r*7
30-32| 30 .
38-40| 32 r*9
29-31| 52 r*7
36-38| 14 r*6
56-58| 34 .
61-62| 28 r*8
52-54| 30 .
72-73| 6 r*9
72-73| 28 r*9
78-79| 40 r*9
82-84| 57 r*5
// ----- mud
54| 24 .
// ----- the burnt middle of nowhere
41-42| 46 ####
31-33| 44 .
'''
KEY = dict(r='tg_red')
WAIVE = {(26, 65)}
h = Sketch(72, 92, 53, rock('brown'), "0-91| 0", COVER, KEY, wood=['nt_tree_red', 'nt_tree_red', 'nt_tree_red', 'nt_tree_red', 'nt_tree_red', 'x_dead_char'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='brown')
LINES = {4: ((0, 45, 66), (46, 71, 66)), 8: ((0, 27, 47), (28, 71, 49)), 12: ((0, 18, 24), (19, 45, 22), (46, 71, 24))}
for top, runs in LINES.items():
    for i in range(4): h.level(top - i, *[(max(0, a - i), min(71, b + i), y + i) for a, b, y in runs])
h.settle(); h.wet &= h.ht % 4 == 0; h.cleared |= False
FL = ((22, 22, 5), (14, 47, 5), (50, 66, 5))
for x, y, w in FL: h.flight(x, y, w, 4, 'brown')
PAL = '=====-====.===-=======.==--=====.====-===.======-==.-====.=======-==='                                   # whole, broken, gone
def line(top):
    """the line itself: a palisade along the lip, broken where it was broken, and sandbags where the steps come up"""
    for a, b, y in LINES[top]:
        for x in range(a, b + 1):
            if any(fx - 2 <= x <= fx + w + 1 and abs(y - fy) < 3 for fx, fy, w in FL): continue
            if h.c[y - 1, x] == '_' or h.ht[y - 1, x] != top: continue
            k = PAL[(x + top * 5) % len(PAL)]
            if k != '.': h.cleared[y - 1, x] = True; h.wild[y - 1, x] = False; h.put('wr_pal_h' if k == '=' else 'wr_pal_hb', x, y - 1)
            elif x % 2: h.put('wr_stakes', x, y - 1)
for t in LINES: line(t)
for x, y, w in FL:
    for k in (x - 2, x - 1, x + w, x + w + 1): h.put('wr_sandbags', k, y - 1)
h.put('gt_tower', 29, 26); h.put('gt_tower', 12, 7) if 0 else None; h.put('wr_wartent', 37, 28)
for n, x, y in (('pf_signpost', 33, 6), ('pf_signpost', 9, 76), ('pf_signpost', 34, 37), ('wr_ban_ash_t', 28, 30), ('wr_ban_ash_t', 32, 30), ('wr_ban_ash_t', 42, 29), ('wr_ban_ise_t', 24, 72), ('wr_ban_ash_t', 21, 17), ('wr_ban_ash_t', 28, 17), ('wr_tent_r', 45, 28), ('wr_tent_r', 49, 28), ('wr_tent_b', 28, 55) if 0 else ('wr_tent_b', 31, 52), ('wr_tent_w', 36, 52), ('wr_supply', 41, 53), ('sh_campfire', 34, 61) if 0 else ('wr_firering', 40, 56), ('wr_firering', 38, 34), ('wr_rack', 34, 30), ('wr_rack', 35, 30), ('wr_sacks', 53, 31), ('wr_sacks', 54, 31), ('wr_well', 46, 35) if 0 else ('wr_well', 56, 28), ('wr_trebuchet', 15, 28), ('wr_treb_broken', 43, 14), ('wr_treb_broken', 34, 71), ('wr_tower_wreck', 17, 71), ('wr_tower_wreck', 15, 35) if 0 else ('wr_bonecart', 16, 57), ('wr_telegraph', 21, 9), ('wr_telegraph', 28, 21) if 0 else ('wr_telegraph', 21, 38), ('wr_telegraph', 21, 31), ('nr_ruin', 13, 13), ('nr_ruin', 57, 14), ('nr_ruin', 57, 73), ('hb_barrel2', 44, 57),
                ('x_boulder_rust', 50, 11), ('x_boulder_rust', 16, 18), ('x_boulder_rust', 60, 27), ('x_boulder_rust', 20, 62), ('x_boulder_rust', 46, 62), ('x_boulder_rust', 5, 78), ('x_boulder_rust', 44, 71), ('x_boulder_rust', 60, 78), ('nt_log', 32, 19) if 0 else ('nt_log', 39, 18), ('nt_log', 17, 40), ('nt_log', 26, 78)): h.put(n, x, y)
for x, y in ((33, 10), (44, 18), (30, 39), (44, 36), (12, 58), (20, 53), (36, 62), (15, 79), (47, 72), (57, 80), (58, 18), (20, 36)): h.put('wr_ember%d' % (x % 3), x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
