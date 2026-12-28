"""The Briarway (693).  The idea: it was a straight royal drive once.  The briars had other ideas, and after three hundred years the road goes where they let it: only the last stretch under
the Kingsgate is still ruled and clipped.  A brook crosses it twice on the way down to the falls.  0 the foot, 3 the middle, 6 the top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 120, '#')
# ---- under the gate, and the parterre
d.area('.', (28, -2), (45, -2), (46, 10), (50, 17), (60, 18), (63, 24), (60, 30), (48, 33), (26, 33), (12, 31), (8, 25), (10, 19), (24, 18), (30, 12))
# ---- the middle: the bend, the west gate's side, and the tea-house
d.area('.', (26, 34), (46, 33), (52, 40), (50, 50), (52, 60), (58, 66), (60, 74), (56, 79), (30, 79), (20, 77), (14, 72), (18, 66), (28, 64), (24, 60), (14, 62), (0, 62), (0, 50), (8, 46), (16, 42), (24, 42))
# ---- the foot
d.area('.', (28, 81), (46, 80), (56, 84), (60, 92), (56, 100), (47, 103), (47, 112), (44, 122), (28, 122), (27, 108), (30, 100), (24, 98), (24, 92), (28, 88))
# ---- the brook: in from the east, over the step, across the drive, and a pond before it goes on
d.run('~', 4, (75, 38), (64, 41), (56, 47), (54, 54), (58, 60), (64, 68), (63, 76), (61, 84), (54, 87), (44, 86), (34, 88), (26, 91), (18, 95), (10, 104), (7, 123), off='')
d.area('~', (24, 89), (24, 97), (19, 102), (11, 104), (7, 99), (10, 92), (17, 89))
# ---- the road
d.run('_', 4, (36, -3), (36, 34), off='~'); d.run('_', 4, (36, 34), (34, 42), (31, 50), (31, 58), (35, 66), (38, 74), (37, 82), (36, 92), (39, 100), (37, 108), (36, 123), off='~'); d.run('_', 3, (-3, 56), (10, 56), (20, 54), (31, 54), off='~')
d.run('_', 2, (36, 26), (46, 27), (54, 25), off='~'); d.run('_', 2, (36, 23), (26, 24), (14, 24), off='~'); d.run('_', 2, (37, 73), (30, 74), (22, 72), off='~'); d.run('_', 2, (38, 96), (46, 97), (54, 94), off='~')
# ---- where nobody clips
d.area('p', (11, 19), (22, 18), (22, 22), (12, 22), on='.'); d.area('p', (10, 26), (24, 26), (30, 29), (28, 33), (14, 31), on='.'); d.area('p', (48, 18), (58, 18), (62, 22), (60, 23), (48, 22), on='.'); d.area('v', (42, 29), (56, 28), (56, 31), (46, 33), (41, 33), on='.')
d.area('v', (39, 38), (48, 37), (51, 43), (49, 52), (43, 50), (38, 44), on='.'); d.area('g', (24, 38), (31, 37), (29, 47), (23, 49), (17, 47), (17, 43), on='.'); d.area('"', (0, 50), (9, 46), (15, 48), (14, 52), (0, 53), on='.'); d.area('"', (0, 59), (14, 58), (24, 57), (27, 61), (14, 62), (0, 62), on='.')
d.area('v', (38, 56), (50, 55), (53, 62), (58, 68), (50, 69), (41, 64), on='.'); d.area('p', (44, 72), (56, 72), (59, 75), (55, 79), (43, 79), on='.'); d.area('g', (15, 72), (19, 75), (30, 77), (33, 79), (24, 78), (15, 74), on='.'); d.area('g', (28, 65), (32, 65), (34, 70), (28, 71), on='.')
d.area('"', (46, 90), (57, 89), (60, 93), (57, 94), (47, 95), on='.'); d.area('p', (43, 99), (56, 97), (55, 101), (46, 103), (46, 112), (42, 112), on='.'); d.area('v', (28, 101), (34, 99), (35, 110), (33, 122), (28, 122), (27, 109), on='.'); d.area('"', (41, 114), (46, 113), (44, 122), (41, 122), on='.')
d.area('#', (28, 99), (33, 97), (33, 100), (28, 102)); d.area('#', (42, 88), (46, 88), (47, 92), (43, 91)) ; d.area('"', (28, 82), (33, 82), (33, 85), (28, 87), on='.'); d.area('"', (42, 82), (54, 82), (54, 84), (42, 85), on='.'); d.area('p', (25, 92), (32, 91), (33, 95), (30, 98), (25, 96), on='.')
d.area('#', (24, 52), (28, 49), (28, 53), (24, 53)) if 0 else None; d.area('"', (36, 46), (41, 48), (43, 52), (37, 55), (36, 52), on='.'); d.area('g', (25, 56), (30, 57), (31, 62), (27, 62), on='.'); d.area('"', (42, 70), (52, 70), (58, 71), (44, 72), on='.')
COVER = d.text()
KEY = dict(v='tg_violet', g='tg_gold', p='tg_pink')
h = Sketch(72, 120, 53, rock('chalk'), "0-119| 0", COVER, KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
edge(h, 6, (0, 29), (12, 32), (28, 33), (48, 33), (57, 30)); edge(h, 5, (0, 31), (11, 34), (28, 34), (48, 34), (58, 32)); edge(h, 4, (0, 33), (10, 36), (28, 35), (48, 36), (59, 34))
edge(h, 3, (0, 77), (9, 80), (24, 79), (56, 79), (69, 76)); edge(h, 2, (0, 79), (8, 82), (24, 80), (56, 80), (69, 78)); edge(h, 1, (0, 82), (7, 84), (24, 81), (56, 81), (70, 80))
mass(h, 6, 3, (-4, -4), (18, -4), (16, 6), (8, 12), (-4, 14)); mass(h, 6, 3, (60, -4), (76, -4), (76, 10), (68, 8)); mass(h, 0, 3, (60, 124), (62, 110), (76, 104), (76, 124))
h.ridges = True; h.settle(); h.wet &= np.isin(h.c, ['~'])
h.flight(34, 33, 4, 3, 'chalk'); h.flight(36, 79, 4, 3, 'chalk'); h.planks(34, 84, 40, 90, 'pier')
h.put('gt_tower', 30, 0); h.put('gt_tower', 40, 0); h.put('pf_lacearch', 33, 13); h.put('pf_lacearch', 32, 62); h.put('pf_lacearch', 34, 106); h.house('gl_cot', 57, 23); h.house('gl_cot', 20, 70); h.put('pf_fountain', 42, 52) if 0 else None; h.put('pf_morris', 11, 20)
for y in range(3, 31):                                                                                # the only stretch of it that's still clipped
    if y in (8, 9, 17, 22, 23, 24, 25, 26, 27): continue
    for x in (32, 33, 39, 40): (13 <= y <= 17) or h.tile(h.hedge[0 if x in (32, 39) else 2], (x, y))
F = [4939, 4941, 5639]
for x0, y0, w, n in ((29, 4, 2, 5), (42, 4, 2, 5), (28, 19, 3, 2), (42, 19, 3, 2), (28, 27, 3, 2) if 0 else (30, 21, 1, 1), (25, 74, 3, 1), (23, 68, 2, 1), (33, 95, 1, 3), (52, 27, 3, 1), (16, 51, 3, 1), (40, 70, 1, 3)):
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.tile(F[(x * 2 + y) % 3], (x, y))
def tree(x, y): h.tree('nt_blossom', x, y)
for x, y in ((14, 21), (24, 29), (58, 20), (48, 31), (46, 40), (44, 47), (26, 44), (8, 50), (20, 59), (46, 59), (54, 66), (50, 76), (31, 68), (52, 92), (48, 99), (30, 108), (30, 119), (44, 116)): tree(x, y)
for n, x, y in (('pf_roadstone', 31, 12), ('pf_roadstone', 41, 41), ('pf_roadstone', 31, 74), ('pf_roadstone', 41, 102), ('pf_signpost', 31, 53), ('pf_signpost', 31, 114), ('pf_stonebench', 25, 21), ('pf_stonebench', 45, 21), ('pf_stonebench', 26, 93), ('pf_stonebench', 48, 54), ('pf_stonebench', 42, 78), ('pf_logbench', 24, 75), ('lm_statue', 25, 25), ('lm_statue', 45, 28), ('lm_statue', 27, 51), ('hb_boat1', 14, 95), ('hb_boat2', 60, 45), ('hb_barrel2', 17, 69), ('nt_log', 56, 97), ('pf_shrine', 24, 63) if 0 else ('nt_log', 14, 49),
                ('pf_wlamp', 34, 38), ('pf_wlamp', 40, 36), ('pf_wlamp', 28, 48), ('pf_wlamp', 34, 53), ('pf_wlamp', 33, 60), ('pf_wlamp', 41, 72), ('pf_wlamp', 34, 76), ('pf_wlamp', 33, 81), ('pf_wlamp', 41, 81), ('pf_wlamp', 33, 90), ('pf_wlamp', 41, 91), ('pf_wlamp', 42, 105), ('pf_wlamp', 34, 113), ('pf_wlamp', 40, 118), ('pf_wlamp', 14, 53), ('pf_wlamp', 24, 53),
                ('nt_reed1', 21, 91), ('nt_reed1', 9, 98), ('nt_reed1', 52, 88), ('nt_reed1', 56, 52), ('nt_reed1', 66, 39), ('nt_reed1', 8, 112), ('nt_reed1', 63, 73), ('x_boulder_grey', 58, 82), ('x_boulder_grey', 66, 82), ('x_boulder_grey', 48, 84), ('x_boulder_grey', 25, 98), ('x_boulder_grey', 22, 36), ('x_boulder_grey', 53, 38), ('x_boulder_grey', 60, 63), ('x_boulder_grey', 12, 104), ('x_boulder_grey', 46, 109)): h.put(n, x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
