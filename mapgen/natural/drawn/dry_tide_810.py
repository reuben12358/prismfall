"""The Dry Tide (810).  The idea: the tide's out and it isn't coming back.  North and east is the old coast, a headland and two bays; south of it is the bottom of the sea.  What's left of
the water lies in the one channel the last ebb cut, corner to corner, and you cross where it's dried through.  0 the seabed, 4 the shore."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(96, 60, '#'); R = lambda *p: d.area('.', *p)
# ---- the shore, and its headland
R((11, 11), (18, 7), (26, 9), (31, 5), (33, -1), (40, -1), (43, 3), (51, 2), (59, 5), (61, 9), (70, 11), (76, 9), (79, 5), (87, 5), (89, 9), (96, 11), (96, 28), (84, 28), (78, 24), (74, 20), (60, 20), (56, 24), (46, 24), (41, 21), (33, 21), (26, 20), (12, 19), (9, 15))
# ---- the bottom of the sea
R((-1, 23), (12, 22), (26, 24), (41, 25), (46, 31), (58, 31), (62, 24), (74, 24), (78, 29), (84, 32), (96, 32), (96, 41), (89, 45), (78, 47), (68, 48), (56, 53), (42, 54), (28, 51), (16, 54), (6, 53), (-1, 52))
# ---- the channel the last tide cut
d.run('~', 4, (65, 29), (61, 33), (54, 36), (48, 38), off=''); d.run('~', 5, (37, 42), (33, 42), (25, 44), (17, 46), (12, 47), off=''); d.area('~', (24, 41), (31, 41), (34, 42), (33, 44), (27, 47), (19, 48), (18, 45)); d.area('~', (83, 38), (90, 38), (92, 41), (86, 44), (81, 42))
d.area('.', (35, 39), (41, 39), (41, 42), (38, 42)); d.area('.', (36, 45), (41, 43), (41, 46), (36, 46)); d.area('.', (45, 35), (50, 35), (46, 39), (45, 41)); d.area('.', (9, 47), (14, 50), (13, 52), (9, 52)); d.area('.', (62, 26), (65, 26), (63, 28), (62, 29))
# ---- the roads
d.run('_', 4, (-3, 30), (8, 30), (18, 29), (28, 29), (36, 28), (37, 24), (37, 18), (37, 8), (36, -3), off='~'); d.run('_', 4, (37, 16), (47, 17), (57, 17), (66, 15), (76, 15), (86, 15), (99, 15), off='~')
d.run('_', 3, (70, 16), (70, 27), (70, 33), (66, 38), (57, 42), (46, 43), (42, 39), (39, 34), (36, 29), off='~')
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (12, 10), (18, 8), (27, 9), (30, 12), (31, 17), (24, 18), (20, 13), (14, 13), (11, 14)); G('a', (42, 4), (51, 3), (57, 6), (56, 12), (47, 13), (42, 10)); G('a', (43, 20), (57, 20), (55, 23), (47, 23)); d.area('a', (47, 26), (57, 26), (57, 27), (47, 27), on='.#'); G('a', (62, 11), (69, 12), (66, 13), (61, 13)); G('a', (75, 18), (88, 18), (95, 20), (95, 27), (84, 26), (77, 22))
G('b', (38, 39), (42, 42), (41, 46), (33, 47), (37, 45)); G('b', (10, 44), (18, 42), (24, 39), (28, 39), (18, 45), (10, 49), (4, 51), (3, 47)); G('b', (50, 34), (58, 31), (59, 32), (50, 36), (46, 39), (45, 37)); G('b', (64, 34), (67, 30), (67, 33), (60, 38), (53, 39), (58, 37)); G('b', (80, 37), (89, 36), (94, 41), (90, 44), (80, 44), (79, 40))
G('r', (0, 35), (9, 34), (15, 36), (14, 42), (6, 45), (0, 44)); G('r', (0, 24), (12, 23), (20, 25), (16, 27), (0, 27)); G('r', (40, 27), (45, 31), (52, 32), (46, 35), (42, 33)); G('r', (46, 43), (60, 42), (62, 46), (54, 51), (44, 50)); G('r', (72, 27), (77, 30), (84, 33), (80, 36), (71, 36)); G('r', (64, 40), (70, 38), (70, 45), (63, 46)); G('r', (25, 32), (34, 32), (36, 37), (30, 38)); G('r', (18, 50), (28, 48), (34, 51), (30, 52), (17, 53))
COVER = d.text()
KEY = dict(a='tg_straw', r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(96, 60, 60, rock('bone'), "0-59| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
for i in range(4): edge(h, 4 - i, *[(max(0, x - (i if 41 < x < 58 else 0) + (i if x in (60, 74, 78, 84) else 0)), y + i + (2 if i > 1 and x in (46, 56) else 0)) for x, y in ((0, 18), (12, 19), (26, 20), (33, 21), (41, 21), (46, 24), (56, 24), (60, 20), (74, 20), (78, 24), (84, 28))])
mass(h, 4, 3, (-4, -4), (30, -4), (29, 3), (24, 6), (16, 4), (8, 8), (6, 15), (-4, 14)); mass(h, 4, 3, (44, -4), (100, -4), (100, 7), (91, 6), (88, 2), (78, 2), (74, 6), (64, 7), (60, 2), (52, -1)); mass(h, 0, 4, (-4, 64), (-4, 53), (6, 57), (28, 55), (44, 58), (58, 56), (70, 51), (90, 48), (100, 43), (100, 64))
h.wild &= (h.ht % 4 == 0) | (h.ht == 7); h.ridges = True; h.settle(); h.wet &= (h.c == '~') & (h.ht == 0)
h.flight(35, 21, 4, 4, 'bone'); h.flight(69, 20, 3, 4, 'bone')
for x in (21, 24, 27, 30): h.put('pf_whalebone', x, 34); h.put('pf_whalebone', x, 38)              # the ship: her ribs, port and starboard, half in what's left of the water
for n, x, y in (('pf_signpost', 89, 13), ('pf_signpost', 43, 17), ('pf_signpost', 5, 32), ('pf_minemouth', 81, 7), ('wr_ban_bone', 34, 14), ('wr_ban_bone', 33, 3), ('wr_ban_bone', 39, 3), ('wr_ban_bone', 91, 12), ('wr_tent_bone', 40, 11), ('hb_crates4', 44, 13), ('fw_brazier', 34, 19), ('fw_brazier', 39, 19), ('fw_brazier', 34, 26), ('fw_brazier', 68, 18), ('fw_brazier', 72, 18), ('fw_brazier', 72, 25), ('pf_well', 60, 11),
                ('hb_boat1', 24, 9), ('hb_boat2', 52, 21), ('hb_boat1', 12, 25), ('hb_boat2', 84, 39), ('hb_boat1', 52, 35), ('wr_bones0', 71, 43), ('hb_boat1', 6, 40), ('pf_anchor', 34, 36), ('wr_tent_bone', 5, 25), ('wr_bonecart', 11, 27), ('wr_tent_bone', 73, 39), ('wr_bonecart', 67, 42), ('sh_crates', 77, 43), ('hb_boxes', 22, 27), ('hb_barrel2', 46, 14),
                ('x_boulder_salt', 41, 45), ('x_boulder_salt', 9, 45), ('x_boulder_salt', 63, 39), ('x_boulder_salt', 90, 34), ('x_boulder_salt', 29, 24), ('x_boulder_salt', 48, 26), ('x_boulder_salt', 53, 26), ('wr_bones1', 50, 27), ('x_boulder_salt', 85, 11), ('x_boulder_salt', 32, 8), ('x_boulder_salt', 74, 47), ('x_boulder_salt', 38, 50), ('wr_bones1', 33, 32), ('wr_bones0', 15, 38), ('wr_bones1', 86, 34), ('cs_kelp0', 60, 36), ('cs_kelp1', 40, 38), ('cs_kelp0', 16, 43), ('cs_shell0', 65, 34), ('cs_shell1', 43, 36), ('cs_shell0', 14, 50), ('cs_shell1', 92, 44)): h.put(n, x, y)
for x, y in ((22, 6), (47, 6), (56, 9), (64, 10), (28, 13), (77, 19), (90, 22), (83, 24), (4, 36), (12, 40), (55, 46), (48, 48), (79, 31), (75, 28), (33, 34), (65, 42), (42, 30), (22, 51), (92, 9)): h.tree('x_dead_bone', x, y)
if __name__ == '__main__':
    print([(x, [y for y in range(1, 60) if h.ht[y, x] != h.ht[y - 1, x]]) for x in (35, 38, 69, 71)])
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
