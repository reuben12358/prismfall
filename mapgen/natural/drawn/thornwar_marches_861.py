"""The Thornwar Marches (861).  The idea: every step in the hill is a line somebody held.  A palisade along the lip of each, broken where it was broken, and behind the third there's a garrison
that nobody's told.  The stream they fought over still comes down through all three.  0 the foot of it, 4 the rain camp, 8 the garrison, 12 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 92, '#')
# ---- the top
d.area('.', (31, -2), (43, -2), (43, 7), (52, 8), (62, 12), (63, 19), (50, 22), (34, 21), (20, 22), (11, 20), (10, 14), (18, 11), (25, 8), (31, 6))
# ---- the garrison
d.area('.', (13, 27), (22, 25), (40, 25), (56, 27), (67, 29), (67, 37), (58, 41), (46, 42), (36, 41), (31, 46), (12, 46), (11, 38), (15, 33))
# ---- the rain camp
d.area('.', (8, 51), (22, 50), (34, 53), (50, 53), (60, 55), (62, 62), (55, 66), (40, 65), (28, 66), (18, 62), (9, 60))
# ---- the foot
d.area('.', (0, 71), (14, 70), (30, 71), (46, 70), (58, 69), (66, 72), (66, 80), (64, 88), (56, 88), (54, 82), (40, 81), (24, 82), (10, 81), (0, 80))
# ---- the stream
d.run('~', 4, (60, -3), (57, 6), (59, 14), (57, 22), (55, 30), (51, 37), (49, 44), (50, 51), (55, 57), (57, 64), (61, 70), (66, 78), (69, 86), (76, 92), off='')
d.area('~', (52, 53), (58, 53), (62, 57), (60, 61), (54, 60), (51, 57))                                       # the puddle that got big
# ---- the road
d.run('_', 4, (36, -3), (36, 7), (31, 11), (24, 13), (24, 28), (22, 36), (17, 42), (16, 51), (20, 55), (29, 58), (40, 60), (49, 62), (52, 66), (52, 72), (46, 76), (30, 76), (14, 75), (-3, 76), off='~')
# ---- what's grown over it
d.area('r', (40, 9), (52, 9), (54, 13), (46, 16), (40, 14), on='.'); d.area('r', (62, 13), (63, 19), (60, 21), (60, 15), on='.'); d.area('r', (11, 15), (20, 13), (22, 16), (20, 21), (11, 20), on='.'); d.area('r', (28, 16), (36, 17), (36, 21), (28, 21), on='.')
d.area('r', (13, 28), (21, 27), (20, 34), (15, 39), (11, 39), on='.'); d.area('r', (26, 36), (36, 36), (42, 39), (36, 41), (31, 45), (24, 44), on='.'); d.area('r', (58, 29), (67, 29), (67, 37), (58, 40), (55, 36), on='.'); d.area('r', (44, 33), (48, 31), (47, 36), (44, 39), (40, 37), on='.')
d.area('r', (8, 52), (13, 52), (15, 57), (18, 61), (9, 60), on='.'); d.area('r', (28, 61), (40, 63), (48, 66), (40, 65), (28, 66), on='.'); d.area('r', (30, 53), (40, 54), (40, 56), (32, 56), on='.')
d.area('r', (0, 70), (14, 70), (26, 71), (26, 73), (12, 72), (0, 73), on='.'); d.area('r', (18, 79), (34, 79), (46, 78), (53, 80), (52, 82), (40, 81), (24, 82), on='.'); d.area('r', (56, 80), (64, 82), (64, 88), (56, 88), on='.'); d.area('r', (32, 71), (46, 70), (48, 72), (36, 73), on='.')
d.area('#', (28, 27), (34, 26), (34, 28), (29, 29)) if 0 else None; d.area('#', (30, 45), (44, 43), (46, 46), (30, 47)); d.area('#', (43, 16), (52, 17), (52, 20), (44, 20)); d.area('#', (24, 28), (28, 28), (28, 31), (25, 31)); d.area('r', (36, 28), (44, 27), (50, 28), (46, 31), (40, 31), on='.') if 0 else None
d.area('"', (28, 9), (33, 7), (33, 9), (28, 13), on='.'); d.area('"', (26, 13), (38, 14), (36, 16), (27, 16), on='.'); d.area('"', (20, 61), (27, 60), (27, 64), (22, 64), on='.'); d.area('"', (56, 71), (62, 70), (64, 78), (57, 78), on='.'); d.area('"', (18, 51), (28, 53), (30, 56), (22, 54), on='.')
COVER = d.text()
KEY = dict(r='tg_red')
WAIVE = {(26, 65)}
h = Sketch(72, 92, 53, rock('brown'), "0-91| 0", COVER, KEY, wood=['nt_tree_red'] * 5 + ['x_dead_char'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='brown')
LIP = {4: ((0, 65), (10, 67), (44, 66), (64, 64)), 8: ((0, 48), (32, 46), (56, 45)), 12: ((0, 25), (10, 23), (34, 22), (64, 20))}
edge(h, 12, *LIP[12]); edge(h, 11, (0, 26), (9, 24), (34, 23), (65, 21)); edge(h, 10, (0, 28), (8, 25), (34, 24), (66, 23)); edge(h, 9, (0, 29), (7, 26), (34, 25), (67, 25))
edge(h, 8, *LIP[8]); edge(h, 7, (0, 49), (32, 47), (57, 47)); edge(h, 6, (0, 50), (33, 48), (58, 48)); edge(h, 5, (0, 51), (34, 49), (59, 50))
edge(h, 4, *LIP[4]); edge(h, 3, (0, 66), (9, 68), (44, 67), (65, 66)); edge(h, 2, (0, 68), (8, 69), (45, 68), (66, 67)); edge(h, 1, (0, 69), (7, 70), (45, 69), (67, 69))
mass(h, 12, 3, (-4, -4), (20, -4), (16, 4), (8, 9), (-4, 12)); mass(h, 0, 3, (-4, 96), (-4, 88), (12, 87), (28, 89), (40, 88), (44, 96))
h.ridges = True; h.settle(); h.wet |= h.c == '~'
FL = ((22, 23, 4), (14, 48, 4), (50, 66, 4))
for x, y, w in FL: h.flight(x, y, w, 4, 'brown')
h.planks(53, 14, 61, 15, 'pier'); h.planks(50, 31, 58, 32, 'pier')
PAL = '=====-====.===-=======.==--=====.====-===.======-==.-====.=======-==='                                   # whole, broken, gone
for top, runs in LIP.items():                                                                         # the line itself, and sandbags where the steps come up
    for x in range(72):
        y = [r[1] for r in runs if r[0] <= x][-1]
        if h.ht[y, x] != top or h.wet[max(0, y - 1):y + 2, max(0, x - 1):x + 2].any() or any(fx - 2 <= x <= fx + w + 1 and abs(y - fy) < 3 for fx, fy, w in FL): continue
        k = PAL[(x + top * 5) % len(PAL)]
        if k != '.': h.cleared[y, x] = True; h.wild[y, x] = False; h.put('wr_pal_h' if k == '=' else 'wr_pal_hb', x, y)
        elif x % 2: h.put('wr_stakes', x, y)
for x, y, w in FL:
    for k in (x - 2, x - 1, x + w, x + w + 1): h.put('wr_sandbags', k, y)
h.put('gt_tower', 30, 24); h.put('wr_wartent', 37, 28)
for n, x, y in (('pf_signpost', 33, 6), ('pf_signpost', 9, 76), ('pf_signpost', 34, 37), ('wr_ban_ash_t', 29, 28), ('wr_ban_ash_t', 33, 28), ('wr_ban_ash_t', 42, 29), ('wr_ban_ise_t', 24, 77), ('wr_ban_ash_t', 20, 18), ('wr_ban_ash_t', 27, 18), ('wr_tent_r', 45, 27), ('wr_tent_r', 49, 26), ('wr_tent_b', 31, 53), ('wr_tent_w', 36, 53), ('wr_supply', 41, 54), ('wr_firering', 42, 58), ('wr_firering', 38, 34), ('wr_rack', 35, 30), ('wr_rack', 34, 30), ('wr_sacks', 60, 28), ('wr_sacks', 61, 28), ('wr_well', 60, 36) if 0 else ('wr_well', 27, 34),
                ('wr_trebuchet', 15, 28), ('wr_treb_broken', 44, 11), ('wr_treb_broken', 34, 71), ('wr_tower_wreck', 17, 72), ('wr_bonecart', 11, 56), ('wr_telegraph', 28, 9), ('wr_telegraph', 27, 26), ('wr_telegraph', 20, 38), ('nr_ruin', 13, 15), ('nr_ruin', 45, 8), ('nr_ruin', 57, 74), ('hb_barrel2', 45, 55), ('nt_reed1', 56, 27), ('nt_reed1', 50, 42), ('nt_reed1', 59, 58), ('nt_reed1', 63, 72), ('nt_reed1', 57, 11),
                ('x_boulder_rust', 50, 11), ('x_boulder_rust', 16, 18), ('x_boulder_rust', 59, 22), ('x_boulder_rust', 59, 28), ('x_boulder_rust', 20, 57), ('x_boulder_rust', 44, 62), ('x_boulder_rust', 5, 79), ('x_boulder_rust', 44, 72), ('x_boulder_rust', 60, 80), ('x_boulder_rust', 54, 53), ('x_boulder_rust', 64, 75), ('nt_log', 39, 18), ('nt_log', 17, 35), ('nt_log', 40, 79)): h.put(n, x, y)
for x, y in ((33, 11), (44, 15), (30, 39), (40, 36), (12, 58), (24, 53), (36, 62), (15, 79), (47, 74), (57, 80), (20, 32)): h.put('wr_ember%d' % (x % 3), x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
