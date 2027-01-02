"""The Briarway (693).  The idea: it was a straight royal drive once.  The briars had other ideas, and after three hundred years the road goes where they let it: only the last stretch under
the Kingsgate is still ruled and clipped.  A brook crosses it twice on the way down to the falls.  0 the foot, 3 the middle, 6 the top.
A Linoone can only run in straight lines, so it lives at the top.
Small places: the parterre under the gate and the nursery that feeds it; the tea-house, with its tables out; the arch the briars have taken, and what sleeps in them; and tea on the bank of the pond,
where one of the cups is somebody.
BUILT OF (Briar, 2027-01-02): at the top you come out from under the city's own wall, tan, four courses, with the low arch in it; after that there's the nursery, a green barrel roof like the ones in the Glasshouse Ward, because that's where
everything in them starts; and the tea-house in log with its fence.  ITS OWN BUILDING is the nursery."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 120, '#')
# ---- under the gate, and the parterre
d.area('.', (28, -2), (45, -2), (46, 10), (50, 17), (60, 18), (63, 24), (60, 30), (48, 33), (26, 33), (12, 31), (8, 25), (10, 19), (24, 18), (30, 12))
# ---- the middle: the bend, the west gate's side, and the tea-house
d.area('.', (14, 63), (28, 62), (30, 68), (26, 78), (14, 76)); d.area('.', (26, 34), (46, 33), (52, 40), (50, 50), (52, 60), (58, 66), (60, 74), (56, 79), (30, 79), (20, 77), (14, 72), (18, 66), (28, 64), (24, 60), (14, 62), (0, 62), (0, 50), (8, 46), (16, 42), (24, 42))
# ---- the foot
d.area('.', (28, 81), (46, 80), (56, 84), (60, 92), (56, 100), (47, 103), (47, 112), (44, 122), (28, 122), (27, 108), (30, 100), (24, 98), (24, 92), (28, 88))
# ---- the brook: in from the east, over the step, across the drive, and a pond before it goes on
d.run('~', 4, (75, 38), (64, 41), (56, 47), (54, 54), (58, 60), (64, 68), (63, 76), (61, 84), (54, 87), (44, 86), (34, 88), (26, 91), (18, 95), (10, 104), (7, 123), off='')
d.area('~', (24, 89), (24, 97), (19, 102), (11, 104), (7, 99), (10, 92), (17, 89))
# ---- the road
d.run('_', 4, (36, -3), (36, 11), off='~'); d.run('_', 3, (36, 11), (36, 20), off='~'); d.run('_', 4, (36, 20), (36, 36), off='~')
d.run('_', 4, (36, 36), (34, 42), (31, 50), (31, 57), (33, 59), off='~'); d.run('_', 3, (35, 60), (35, 68), off='~'); d.run('_', 4, (36, 69), (38, 73), (38, 82), (37, 92), (39, 99), (38, 104), off='~'); d.run('_', 3, (37, 105), (37, 112), off='~'); d.run('_', 4, (37, 113), (36, 123), off='~'); d.run('_', 3, (-3, 56), (10, 56), (20, 54), (31, 54), off='~')
d.run('_', 2, (36, 26), (46, 27), (54, 25), (58, 25), off='~'); d.run('_', 2, (36, 23), (26, 24), (14, 24), off='~'); d.run('_', 2, (37, 73), (28, 74), (17, 74), (17, 70), off='~'); d.run('_', 2, (38, 96), (46, 97), (54, 94), off='~'); d.run('_', 2, (37, 95), (34, 94), off='~')
# ---- where nobody clips
d.area('p', (11, 19), (22, 18), (22, 22), (12, 22), on='.'); d.area('p', (10, 26), (24, 26), (30, 29), (28, 33), (14, 31), on='.'); d.area('v', (42, 29), (56, 28), (56, 31), (46, 33), (41, 33), on='.')
d.area('v', (39, 38), (48, 37), (51, 43), (49, 52), (43, 50), (38, 44), on='.'); d.area('g', (24, 38), (31, 37), (29, 47), (23, 49), (17, 47), (17, 43), on='.'); d.area('"', (0, 50), (9, 46), (15, 48), (14, 52), (0, 53), on='.'); d.area('"', (0, 59), (14, 58), (24, 57), (27, 61), (14, 62), (0, 62), on='.')
d.area('v', (38, 56), (50, 55), (53, 62), (58, 68), (50, 69), (41, 64), on='.'); d.area('p', (44, 72), (56, 72), (59, 75), (55, 79), (43, 79), on='.'); d.area('g', (24, 76), (30, 76), (34, 79), (25, 79), on='.'); d.area('g', (28, 65), (32, 65), (34, 70), (28, 71), on='.')
d.area('"', (46, 90), (57, 89), (60, 93), (57, 94), (47, 95), on='.'); d.area('p', (43, 99), (56, 97), (55, 101), (46, 103), (46, 112), (42, 112), on='.'); d.area('v', (28, 101), (34, 99), (35, 110), (33, 122), (28, 122), (27, 109), on='.'); d.area('"', (41, 114), (46, 113), (44, 122), (41, 122), on='.')
d.area('#', (28, 99), (33, 97), (33, 100), (28, 102)); d.area('#', (42, 88), (46, 88), (47, 92), (43, 91)) ; d.area('"', (28, 82), (33, 82), (33, 85), (28, 87), on='.'); d.area('"', (42, 82), (54, 82), (54, 84), (42, 85), on='.'); d.area('p', (25, 97), (30, 97), (33, 95), (33, 98), (28, 99), on='.')
d.area('"', (36, 46), (41, 48), (43, 52), (37, 55), (36, 52), on='.'); d.area('g', (25, 56), (30, 57), (31, 62), (27, 62), on='.'); d.area('"', (42, 70), (52, 70), (58, 71), (44, 72), on='.')
COVER = d.text()
KEY = dict(v='tg_violet', g='tg_gold', p='tg_pink')
h = Sketch(72, 120, 53, rock('chalk'), "0-119| 0", COVER, KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
edge(h, 6, (0, 29), (12, 32), (28, 33), (48, 33), (57, 30)); edge(h, 5, (0, 31), (11, 34), (28, 34), (48, 34), (58, 32)); edge(h, 4, (0, 33), (10, 36), (28, 35), (48, 36), (59, 34))
edge(h, 3, (0, 77), (9, 80), (24, 79), (56, 79), (69, 76)); edge(h, 2, (0, 79), (8, 82), (24, 80), (56, 80), (69, 78)); edge(h, 1, (0, 82), (7, 84), (24, 81), (56, 81), (70, 80))
mass(h, 6, 3, (-4, -4), (18, -4), (16, 6), (8, 12), (-4, 14)); mass(h, 6, 3, (60, -4), (76, -4), (76, 10), (68, 8)); mass(h, 0, 3, (60, 124), (62, 110), (76, 104), (76, 124))
h.ridges = True; h.settle(); h.wet &= np.isin(h.c, ['~'])
h.flight(34, 33, 4, 3, 'chalk'); h.flight(36, 79, 4, 3, 'chalk'); h.planks(34, 84, 40, 90, 'pier')
# ---- the top, that's still clipped: hedges to a line, beds to a pattern, a statue to look at from each side
# the Kingsgate from outside: the wall, two towers, and the arch you come out under
for x in [*range(16, 33), *range(39, 63)]:
    for j, q in enumerate((0, 1, 1, 2)): h.bit('stt_wall_m', 0, q, (x, j))
for x, c in zip(range(33, 39), (0, 1, 2, 2, 3, 4)):
    h.bit('stt_bridge_land', 0, 0, (x, 1))
    for q in (0, 1): h.bit('stt_arch_flat', c, q, (x, 2 + q))
h.clear(16, 0, 62, 3); h.put('stt_tower_round', 31, 0); h.put('stt_tower_round', 39, 0)
h.put('pf_lacearch', 33, 13)
for y in (3, 4, 5, 6, 7, 10, 11, 12, 18, 19, 20, 21, 28, 29, 30, 31):
    for x in (32, 33, 39, 40): h.tile(h.hedge[0 if x in (32, 39) else 2], (x, y))
h.put('lm_statue', 28, 13); h.put('lm_statue', 43, 13); h.put('pf_stonebench', 25, 21); h.put('pf_stonebench', 46, 21)
F = [4939, 4941, 5639]
for x0, y0, w, n, f in ((29, 7, 2, 3, 0), (42, 7, 2, 3, 0), (28, 17, 3, 1, 1), (42, 17, 3, 1, 1), (28, 18, 3, 1, 2), (42, 18, 3, 1, 2)):          # one colour to a bed, and the two sides the same
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.tile(F[f], (x, y))
# ---- the gardeners' house, and the nursery in front of it: thorn and may, in rows
h.house('mm231', 57, 23)
for x, y in ((49, 18), (51, 18), (53, 18), (49, 20), (51, 20)): h.put('nt_sapling', x, y)
for n, x, y in (('nt_azalea0', 48, 23), ('nt_azalea1', 50, 22), ('pf_planter1', 60, 25), ('pf_planter2', 60, 27), ('hb_barrel2', 61, 22), ('pf_logbench', 55, 28)): h.put(n, x, y)
# ---- the tea-house
h.house('gl_ell', 17, 69)
for n, x, y in (('pf_wlamp', 26, 70), ('hb_barrel2', 14, 69)): h.put(n, x, y)
h.tile(F[0], (26, 75), (27, 75)); h.tile(F[1], (25, 75))
# ---- the arch, and the briars that have it
h.put('pf_lacearch', 32, 62)
for n, x, y in (('nt_azalea0', 38, 62), ('nt_azalea2', 39, 64), ('nt_azalea1', 38, 66), ('nt_azalea0', 41, 63), ('nt_azalea1', 30, 63), ('nt_azalea2', 30, 65), ('nt_azalea0', 41, 66)): h.put(n, x, y)
h.put('pf_lacearch', 34, 106); h.put('nt_azalea1', 32, 107); h.put('nt_azalea0', 32, 109)
# ---- tea by the water: a table, two seats, and the punt they came in
for n, x, y in (('mn_bench', 29, 92), ('mn_bench', 32, 92), ('mn_tea', 30, 94), ('mn_tea', 32, 95), ('hb_boat2', 20, 95)): h.put(n, x, y)
for x, y in ((13, 21), (24, 29), (27, 31), (48, 31), (46, 40), (48, 42), (26, 43), (8, 49), (10, 51), (20, 59), (47, 59), (53, 66), (50, 76), (52, 77), (52, 91), (48, 100), (29, 112), (31, 118), (44, 116)): h.tree('nt_blossom', x, y)
# ---- milestones and signs; a light at the crossroads and one at the foot of each stair
for n, x, y in (('pf_roadstone', 31, 12), ('pf_roadstone', 41, 41), ('pf_roadstone', 31, 74), ('pf_roadstone', 41, 102), ('pf_signpost', 31, 53), ('pf_signpost', 31, 114), ('pf_wlamp', 39, 36), ('pf_wlamp', 34, 53), ('pf_wlamp', 41, 81),
                ('nt_reed1', 24, 90), ('nt_reed1', 25, 90), ('nt_reed1', 9, 98), ('nt_reed1', 52, 88), ('nt_reed1', 56, 52), ('nt_reed1', 66, 39), ('nt_reed1', 8, 112), ('nt_reed1', 63, 73), ('x_boulder_grey', 58, 82), ('x_boulder_grey', 48, 85), ('x_boulder_grey', 25, 98), ('x_boulder_grey', 60, 63), ('x_boulder_grey', 12, 104)): h.put(n, x, y)
# ---- who has the run of it
h.life('LINOONE', 31, 28, 'walks', path=[(31, 18)], face='up', why='can only run in straight lines, and this is the only one left')
h.life('FLOETTE', 28, 16, 'stands', face='down', why='has the left-hand beds')
h.life('FLOETTE', 44, 16, 'stands', face='down', why='has the right-hand beds, and thinks they are better')
h.life('KLEFKI', 39, 9, 'stands', face='up', why='hangs about under the Kingsgate, because of the key')
h.life('ROSELIA', 47, 19, 'grazes', face='left', why='in the nursery, keeping the may from telling the thorn what to do')
h.life('SEVIPER', 41, 69, 'sleeps', face='left', why='in the briars by the arch; the reason nobody has cut them')
h.life('LIEPARD', 22, 75, 'sleeps', face='left', why='outside the tea-house gate, where the trays go by')
h.life('POLTEAGEIST', 30, 95, 'stands', face='down', why='pours')
h.life('SINISTEA', 31, 97, 'stands', face='left', why='was set out with the other cups, and got tired of waiting')
h.life('DUCKLETT', 15, 93, 'swims', path=[(21, 93)], face='right', why='first of three, crossing the pond for the crumbs')
h.life('DUCKLETT', 13, 94, 'swims', path=[(19, 94)], face='right', why='second')
h.life('DUCKLETT', 11, 95, 'swims', path=[(13, 95)], face='right', why='going back to look at something')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
