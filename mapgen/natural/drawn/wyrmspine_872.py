"""The Wyrmspine (872).  The idea: Ashkaar's right.  There's a row of humps along the middle of the mountain, evenly spaced, biggest in the middle and tapering to a tail, and it bends the way
a thing that's asleep bends; the only way up is between two of them.  South's the belly, which is why the springs are warm.  0 the belly, 4 the back, 8 the roost."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(108, 60, '#'); R = lambda *p: d.area('.', *p)
# ---- the roost, and the nest shelf
R((71, -2), (81, -2), (82, 6), (90, 9), (97, 11), (96, 16), (88, 19), (76, 20), (64, 19), (61, 14), (64, 9), (70, 7)); R((12, 13), (17, 10), (26, 9), (34, 11), (43, 12), (45, 17), (38, 21), (24, 21), (14, 19))
# ---- the back
R((33, 24), (44, 22), (58, 23), (72, 22), (86, 23), (97, 25), (99, 31), (94, 35), (82, 37), (60, 37), (46, 38), (36, 38), (33, 32))
# ---- the belly
R((-2, 43), (14, 42), (28, 43), (38, 41), (54, 41), (68, 40), (80, 40), (92, 39), (99, 42), (100, 48), (106, 50), (105, 56), (90, 57), (74, 55), (60, 57), (44, 56), (34, 54), (22, 53), (10, 53), (-2, 52))
# ---- the hot springs: three of them, running one into the next
d.area('~', (43, 44), (47, 42), (54, 43), (56, 46), (56, 51), (60, 53), (58, 56), (51, 56), (47, 53), (42, 52), (41, 48)); d.area('.', (47, 44), (52, 44), (52, 47), (47, 47))
# ---- the road
d.run('_', 4, (76, -3), (76, 6), (74, 13), (75, 20), (75, 26), (72, 32), (67, 36), (66, 44), (62, 48), (52, 49), (40, 48), (28, 46), (14, 47), (-3, 47), off='~'); d.run('_', 2, (72, 31), (62, 30), (50, 31), (40, 30), (38, 25), (38, 17), (30, 15), (20, 15), off='~'); d.run('_', 2, (66, 45), (76, 46), (88, 46), off='~')
# ---- what comes up where it's melted
G = lambda *p: d.area('"', *p, on='.')
G((64, 10), (71, 8), (72, 14), (66, 17), (62, 15)); G((80, 9), (90, 10), (96, 13), (90, 17), (80, 18), (79, 13)); G((13, 12), (22, 10), (30, 10), (27, 13), (17, 14)); G((16, 17), (30, 18), (36, 20), (22, 21)); G((40, 13), (45, 15), (43, 19), (41, 19))
G((42, 23), (56, 23), (68, 23), (72, 25), (68, 28), (56, 27), (44, 28)); G((78, 24), (90, 24), (97, 26), (92, 30), (82, 31), (78, 28)); G((74, 33), (84, 32), (92, 31), (90, 35), (76, 37)); G((44, 33), (52, 33), (52, 36), (45, 37)); G((56, 32), (65, 33), (64, 36), (57, 36)); G((33, 26), (36, 28), (37, 37), (34, 34))
G((0, 43), (14, 42), (24, 43), (20, 45), (0, 45)); G((0, 50), (14, 49), (28, 50), (32, 54), (20, 53), (8, 53), (0, 52)); G((30, 43), (40, 42), (41, 46), (32, 45)); G((34, 50), (41, 52), (46, 56), (36, 55)); G((58, 41), (64, 41), (64, 45), (58, 47)); G((70, 41), (84, 40), (84, 44), (70, 44))
G((62, 51), (74, 48), (86, 49), (84, 54), (72, 55), (62, 56)); G((92, 48), (100, 50), (106, 52), (104, 56), (90, 56), (88, 52)); G((96, 41), (99, 43), (99, 48), (96, 47))
COVER = d.text()
h = Sketch(108, 60, 52, rock('basalt'), "0-59| 0", COVER, {}, wood=['x_tree_snow', 'x_pine_snow', 'x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='basalt', tall=8331, shade='s', hedge='snow', ground=10395)
Y, X = np.mgrid[0:60, 0:108]
LIP = ((0, 41), (9, 40), (20, 39), (34, 38), (50, 37), (82, 36), (95, 34))                              # the ridge line itself
edge(h, 8, (0, 23), (12, 22), (24, 21), (34, 20), (88, 18), (99, 15)); edge(h, 7, (0, 24), (11, 24), (25, 22), (34, 21), (89, 19), (100, 17)); edge(h, 6, (0, 27), (10, 25), (26, 24), (35, 22), (90, 21), (101, 18)); edge(h, 5, (0, 28), (9, 27), (27, 25), (36, 23), (91, 22), (102, 21))
for i in range(4): edge(h, 4 - i, *[(x + (i if k > 3 else -i if 0 < k < 3 else 0), y + i) for k, (x, y) in enumerate(LIP)])
def hump(cx, rx, n):
    """one of its back-bones: steep to the south, long to the north"""
    e = [y for x, y in LIP if x <= cx][-1]
    for i in range(n):
        r = rx - i * 1.5; m = ((X - cx) / r) ** 2 + ((Y - (e - .6 - i * .3)) / np.where(Y < e - 1, r * .62, r * .34 + .8)) ** 2 <= 1; h.raise_(5 + i, ND.binary_opening(np.pad(m, 6, mode='edge'), np.ones((3, 3)))[6:-6, 6:-6])
for cx, rx, n in ((3.5, 4, 2), (14, 5, 3), (27, 6.4, 4), (42, 7.4, 4), (56.5, 6, 3), (76, 6.4, 4), (89, 5.4, 3), (102, 4.6, 2)): hump(cx, rx, n)
mass(h, 8, 3, (-4, -4), (30, -4), (26, 3), (14, 6), (6, 12), (-4, 14)); mass(h, 8, 3, (92, -4), (112, -4), (112, 8), (102, 6)); mass(h, 0, 3, (-4, 64), (-4, 57), (12, 57), (26, 58), (32, 64))
h.ridges = True; h.settle(); h.wild &= np.isin(h.ht, (0, 1, 2, 3, 4, 8, 9, 10, 11)) | (Y < 30); h.wet &= h.ht == 0
h.flight(37, 20, 2, 4, 'basalt'); h.flight(73, 20, 4, 4, 'basalt'); h.flight(65, 37, 4, 4, 'basalt'); h.planks(39, 47, 58, 50, 'pier')
m = mass(h, 0, 3, (85, 40), (94, 40), (94, 44), (85, 44)); h.wild &= ~m; h.settle(); h.put('pf_minemouth', 88, 41); h.raws += [(1, 89, 43, 22778), (2, 89, 43, 0)]
for n, x, y in (('gt_tower', 70, 0), ('gt_tower', 80, 0), ('pf_signpost', 71, 6), ('pf_signpost', 9, 46), ('pf_signpost', 41, 45), ('fw_stone', 49, 43), ('sh_campfire', 53, 30), ('fw_wood', 58, 29), ('fw_rack', 61, 27), ('wr_tent_bone', 47, 28), ('fw_skull', 21, 12), ('fw_skull', 93, 13), ('fw_skull', 84, 51), ('fw_skull', 91, 30), ('fw_log_m', 86, 27),
                ('x_boulder_basalt', 14, 18), ('x_boulder_basalt', 40, 12), ('x_boulder_basalt', 66, 17), ('x_boulder_basalt', 91, 15), ('x_boulder_basalt', 35, 34), ('x_boulder_basalt', 95, 26), ('x_boulder_basalt', 83, 33), ('x_boulder_basalt', 58, 45), ('x_boulder_basalt', 61, 53), ('x_boulder_basalt', 33, 44), ('x_boulder_basalt', 98, 51), ('x_boulder_basalt', 14, 43), ('x_boulder_basalt', 76, 50), ('x_boulder_basalt', 41, 52), ('fw_drift0', 27, 15), ('fw_drift1', 60, 24), ('fw_drift2', 100, 54), ('fw_drift0', 22, 51), ('fw_drift1', 74, 52)): h.put(n, x, y)
for x, y in ((71, 10), (79, 11), (71, 18), (78, 18), (33, 13), (40, 17), (19, 13), (40, 24), (70, 28), (78, 27), (93, 29), (63, 41), (70, 41), (30, 43), (18, 43), (6, 43), (38, 45), (60, 46), (86, 43), (92, 43)): h.put('fw_brazier', x, y - 1)      # the roost-poles, lit
for x, y in ((45, 42), (54, 44), (43, 45), (43, 50), (48, 52), (53, 51), (57, 53)): h.raws += [(2, x + i, y + j, int(K.STAMPS['fw_smoke_w']['layers'][z][j][i])) for z in range(3) for j in range(K.STAMPS['fw_smoke_w']['h']) for i in range(K.STAMPS['fw_smoke_w']['w']) if K.STAMPS['fw_smoke_w']['layers'][z][j][i]]
for x, y in ((66, 12), (86, 12), (30, 19), (48, 25), (86, 26), (12, 52), (36, 54), (70, 53), (96, 52), (80, 42)): h.tree('x_pine_snow', x, y)
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
