"""The Hart's Run (700).  The idea: a white hart cut into the hill, as long as the hill is, and the gallop goes past its feet in one long curve, out of the west and away to Verdance.  Below
that the downs drop to the river, and the river goes nearly all the way round a meadow before it remembers where it was going.  0 the river, 4 the run, 8 the hart's hill.
Small places: the chalk being whitened, by a Smeargle with a heap of it at the hart's back foot; the keeper's kennel under the bank; the last straight of the gallop, with a rail each side and a post to
finish at; and the dam, where the river's been made to wait.
BUILT OF (Briar, 2027-01-02): next to nothing, it's a racecourse.  The keeper's hut is log.  ITS OWN BUILDING is the pair of white pavilions, one at each end of the hill, where the Court comes up to watch the hunt without getting its feet wet."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
HART = '''
...+...+........+...+.............
...+..++........++..+.............
...++++..........++++.............
.....++.........++................
......++..++++.++.................
.......++++++++++.................
....++++.++++++...................
..+++++++++++++...................
..+++++++++++++++.................
.......+++++++++++++++++++++......
........+++++++++++++++++++++..++.
........++++++++++++++++++++++++..
.........++++++++++++++++++++++...
.......++++++++..+++++++++++++++..
....+++++..................++++++.
..++++.......................++++.
..++...........................+++
................................++
'''.strip('\n').split('\n')
d = Canvas(140, 70, '#')
# ---- the hart's hill: bare, because they weed it; and two horns of it going off either way
d.area('.', (46, 5), (52, 2), (70, 3), (84, 2), (92, 6), (93, 14), (100, 15), (108, 12), (116, 16), (117, 24), (104, 27), (90, 29), (60, 29), (34, 28), (32, 21), (38, 17), (46, 16))
# ---- the run
d.area('.', (0, 29), (12, 30), (26, 29), (60, 30), (84, 29), (102, 28), (118, 28), (132, 26), (140, 28), (140, 44), (130, 46), (120, 48), (108, 49), (94, 46), (78, 45), (58, 44), (40, 45), (24, 45), (14, 43), (6, 41), (0, 40))
# ---- the valley
d.area('.', (10, 57), (18, 54), (30, 52), (44, 50), (66, 50), (84, 51), (98, 54), (108, 52), (124, 53), (130, 57), (127, 64), (122, 70), (112, 70), (108, 65), (98, 66), (88, 70), (48, 70), (36, 66), (26, 63), (21, 70), (11, 70), (11, 63))
# ---- the river, and the loop it makes
d.run('~', 5, (103, 74), (98, 69), (91, 64), (86, 58), (78, 55), (71, 53), (63, 55), (55, 53), (49, 55), (44, 58), (40, 64), (36, 74), off='')
# ---- the gallop, and the ways up and down off it
d.run('_', 4, (-4, 34), (12, 34), (24, 36), (42, 38), (60, 39), (76, 38), (90, 35), (104, 33), (118, 33), (144, 34), off='~')
d.run('_', 3, (44, 38), (44, 20), off='~'); d.run('_', 2, (44, 21), (41, 21), (41, 20), off='~'); d.run('_', 3, (97, 35), (97, 18), off='~'); d.run('_', 2, (97, 18), (101, 17), (101, 16), off='~'); d.run('_', 3, (117, 34), (117, 58), off='~')
d.run('_', 3, (16, 74), (16, 64), (20, 60), (30, 59), (62, 60), (84, 61), (100, 59), (117, 58), (118, 66), (118, 74), off='~')
# ---- long grass, cut away wherever the horses go
d.area('v', (0, 37), (10, 38), (22, 40), (34, 42), (36, 45), (22, 45), (10, 42), (0, 40), on='.'); d.area('v', (9, 29), (20, 30), (31, 30), (30, 33), (24, 33), (14, 31), on='.'); d.area('"', (47, 30), (61, 30), (59, 33), (54, 35), (49, 34), on='.'); d.area('"', (77, 31), (86, 30), (93, 30), (90, 32), (84, 33), on='.')
d.area('"', (50, 42), (66, 42), (80, 41), (92, 39), (92, 45), (78, 45), (56, 44), on='.'); d.area('v', (99, 36), (112, 36), (114, 42), (112, 48), (102, 47), (95, 45), on='.'); d.area('p', (123, 39), (131, 38), (140, 40), (140, 43), (132, 45), (127, 47), (120, 45), on='.'); d.area('p', (116, 28), (122, 27), (129, 27), (129, 30), (122, 31), (117, 30), on='.')
d.area('"', (32, 21), (39, 18), (42, 20), (42, 27), (34, 27), on='.'); d.area('p', (99, 16), (107, 13), (115, 17), (115, 23), (106, 25), (99, 25), on='.'); d.area('v', (84, 3), (91, 6), (92, 15), (94, 19), (94, 26), (88, 27), (89, 15), (85, 8), on='.')
d.area('p', (44, 64), (52, 62), (60, 63), (66, 70), (47, 70), on='.'); d.area('p', (70, 63), (82, 63), (90, 68), (90, 70), (74, 70), on='.'); d.area('"', (18, 54), (30, 52), (42, 51), (40, 56), (28, 57), (18, 59), (12, 60), (12, 57), on='.'); d.area('"', (99, 61), (112, 60), (114, 64), (108, 65), (99, 66), on='.'); d.area('v', (121, 54), (130, 57), (127, 64), (121, 64), on='.'); d.area('v', (92, 52), (104, 53), (113, 52), (113, 56), (100, 57), (92, 56), on='.')
COVER = d.text()
KEY = dict(v='tg_violet', p='tg_pink')
h = Sketch(140, 70, 53, rock('chalk'), "0-69| 0", COVER, KEY, wood=['nt_blossom', 'nt_tree_pink', 'nt_blossom'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
m = np.zeros((70, 140), bool)
for j, r in enumerate(HART):
    for i, c in enumerate(r): m[5 + j, 50 + i] = c == '+'
s2 = shapes(m); h.raws += [(1, int(x), int(y), themes.TINT['street_pale'][0] + int(s2[y, x])) for y, x in np.argwhere(m)]               # the chalk, every tile of it where it's drawn
edge(h, 8, (0, 21), (12, 23), (28, 25), (62, 26), (84, 25), (101, 24), (116, 21), (128, 18)); edge(h, 7, (0, 23), (13, 24), (28, 26), (62, 27), (84, 26), (102, 25), (117, 22), (129, 19))
edge(h, 6, (0, 25), (10, 27), (27, 27), (62, 28), (84, 27), (103, 26), (117, 24), (130, 21)); edge(h, 5, (0, 28), (8, 29), (25, 28), (62, 29), (84, 28), (104, 27), (118, 26), (131, 23))
edge(h, 4, (0, 45), (10, 47), (22, 46), (38, 44), (58, 44), (78, 45), (94, 47), (108, 49), (124, 47), (133, 45)); edge(h, 3, (0, 46), (11, 48), (22, 47), (37, 46), (60, 45), (79, 46), (94, 49), (107, 50), (125, 48), (134, 46))
edge(h, 2, (0, 49), (9, 50), (24, 48), (36, 48), (62, 46), (80, 48), (93, 50), (106, 51), (126, 50), (135, 48)); edge(h, 1, (0, 50), (8, 51), (24, 50), (36, 49), (62, 48), (81, 49), (93, 52), (105, 52), (127, 52), (136, 50))
mass(h, 8, 3, (0, -4), (30, -4), (30, 5), (24, 9), (16, 11), (8, 16), (0, 17)); mass(h, 8, 3, (118, -4), (144, -4), (144, 12), (134, 12), (128, 8), (120, 7))
h.settle(); h.flight(43, 25, 3, 4, 'chalk'); h.flight(96, 25, 3, 4, 'chalk'); h.flight(116, 49, 3, 4, 'chalk')
h.planks(39, 58, 49, 60, 'pier'); h.planks(82, 60, 94, 62, 'pier')
for x, y in ((56, 33), (108, 42), (128, 41), (8, 38), (72, 66), (54, 67), (92, 10), (106, 19), (36, 22), (26, 55), (106, 62), (124, 58), (84, 43)): h.tree('nt_blossom', x, y)
# ---- the hunt's two stands, one at each end of the hill, and somewhere to sit between them with your back to the hart
for n, x, y in (('gazebo', 38, 11), ('gazebo', 98, 7), ('pf_stonebench', 62, 23), ('pf_stonebench', 74, 23)): h.put(n, x, y)
# ---- whitening the hart: fresh chalk from the pit, a sledge to bring it on, a tub to mix it in
for n, x, y in (('hb_salt0', 85, 19), ('hb_salt1', 87, 21), ('pf_sledge', 85, 22), ('hb_barrel2', 84, 17)): h.put(n, x, y)
# ---- the hunt-keeper's kennel, its back in the bank
for n, x, y in (('gl_shed', 33, 29), ('nt_log', 31, 34), ('hb_barrel2', 37, 32)): h.put(n, x, y)
h.fence(37, 41, 31)
# ---- the last straight: a rail each side, benches behind it, and the post
h.fence(102, 111, 30); h.fence(114, 119, 30); h.fence(121, 136, 37)
for n, x, y in (('pf_sigpole', 112, 28), ('pf_logbench', 103, 28)): h.put(n, x, y)
# ---- the dam, and what it was made of
for n, x, y in (('nt_birch_h', 36, 65), ('nt_log', 39, 65), ('nt_birch_h2', 41, 65), ('nt_log', 38, 66), ('nt_birch_h', 40, 66), ('nt_log', 37, 64), ('nt_stump', 32, 61), ('nt_stump', 29, 62), ('nt_log', 33, 64)): h.put(n, x, y)
# ---- signs; a light at the foot of each stair and at the bridge; stones where the river has put them
for n, x, y in (('pf_signpost', 10, 31), ('pf_signpost', 132, 31), ('pf_signpost', 13, 62), ('pf_signpost', 114, 62), ('pf_wlamp', 47, 32), ('pf_wlamp', 99, 28), ('pf_wlamp', 114, 53), ('pf_wlamp', 38, 55), ('nt_reed1', 50, 56), ('nt_reed1', 78, 57), ('nt_reed1', 77, 57), ('nt_reed1', 90, 65), ('nt_reed1', 45, 61),
                ('x_boulder_grey', 58, 56), ('x_boulder_grey', 96, 66), ('x_boulder_grey', 131, 27)): h.put(n, x, y)
# ---- who's here
h.life('SMEARGLE', 68, 12, 'walks', path=[(79, 12)], face='down', why="does the hart's back every week, a tail's width at a time")
h.life('DEERLING', 49, 16, 'grazes', face='right', why="keeps the grass down round the hart's face; it is why the hart has a face")
h.life('DEERLING', 48, 19, 'grazes', face='up', why='with the other two')
h.life('DEERLING', 53, 23, 'sleeps', face='left', why='under the hart, out of the wind')
h.life('STOUTLAND', 38, 34, 'sleeps', face='down', why='too old to hunt and nobody has told it')
h.life('LILLIPUP', 40, 33, 'grazes', face='left', why="not old enough to hunt; pulling the old one's ears")
h.life('LILLIPUP', 40, 35, 'grazes', face='left', why='the other ear')
h.life('ZEBSTRIKA', 121, 36, 'walks', path=[(136, 36)], face='right', why='up and down inside the rail until somebody comes to race it')
h.life('BUNEARY', 106, 29, 'stands', face='down', why='at the rail; has picked a winner')
h.life('AUDINO', 109, 29, 'stands', face='down', why='at the rail by the post, for whoever comes off')
h.life('COMBEE', 104, 18, 'flies', path=[(113, 18), (113, 22), (104, 22)], why='working the pink stand by the tower')
h.life('COMBEE', 66, 64, 'flies', path=[(47, 64), (47, 68), (66, 68)], why='and this one has the river meadow')
h.life('KRICKETUNE', 63, 65, 'stands', face='left', why='plays in the loop of the river, because the water carries it')
h.life('BIBAREL', 35, 62, 'stands', face='right', why="looking at the dam and seeing one more log it needs")
h.life('BIDOOF', 31, 61, 'walks', path=[(24, 61)], face='left', why='fetching it')
h.life('BIDOOF', 41, 63, 'swims', path=[(41, 61), (43, 61)], why='up to its neck, holding the end')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
