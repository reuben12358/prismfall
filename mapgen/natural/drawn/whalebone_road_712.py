"""The Whalebone Road (712).  The idea: eight arches and one that isn't.  Whale ribs stand over the road all the way down from Rimeholt, an arch to a thane, and the road goes round every
headland the sea's bitten out; the ninth arch stands by itself beside it with nothing carved on it and no road through it.  0 the south shore, 4 the ice shore, 8 Rimeholt's bank."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 120, '#')
# ---- under the Icewall, and the standoff's ground
d.area('.', (28, -2), (43, -2), (43, 6), (49, 10), (50, 19), (43, 22), (42, 30), (43, 38), (28, 38), (29, 26), (24, 21), (17, 19), (17, 11), (25, 10), (28, 5))
# ---- the ice shore, along the edge of the sea
d.area('.', (30, 38), (42, 38), (45, 46), (46, 54), (51, 56), (50, 61), (44, 63), (43, 69), (50, 67), (57, 71), (57, 77), (44, 77), (42, 82), (30, 82), (24, 77), (6, 77), (6, 71), (12, 66), (13, 58), (18, 53), (28, 52), (31, 46))
# ---- the south bank, and the last shore
d.area('.', (29, 80), (43, 82), (52, 87), (53, 93), (44, 95), (44, 104), (45, 112), (43, 122), (30, 122), (28, 114), (22, 113), (20, 106), (28, 103), (31, 96), (25, 94), (23, 88))
# ---- the sea: two bites out of the land from the west, and one from the east
d.area('~', (-3, 42), (6, 45), (13, 49), (17, 53), (13, 58), (12, 65), (8, 70), (5, 77), (-3, 80)); d.area('~', (-3, 84), (8, 86), (18, 91), (27, 96), (31, 100), (27, 104), (20, 106), (19, 112), (13, 117), (10, 122), (-3, 122)); d.area('~', (45, 97), (53, 95), (60, 96), (75, 92), (75, 104), (62, 103), (52, 102), (45, 103)); d.run('~', 5, (22, 100), (36, 98), (50, 99), off='')
# ---- the road
d.run('_', 4, (36, -3), (36, 6), (35, 14), (36, 24), (35, 32), (36, 40), (38, 47), (37, 54), (33, 60), (32, 66), (35, 72), (36, 80), (35, 88), (37, 96), (36, 104), (36, 112), (36, 123), off='~'); d.run('_', 2, (33, 58), (24, 58), (18, 62), off='~'); d.run('_', 2, (35, 72), (24, 72), (18, 74), off='~'); d.run('_', 2, (36, 72), (48, 71), off='~'); d.run('_', 2, (36, 89), (48, 90), off='~'); d.run('_', 2, (35, 14), (24, 15), off='~')
# ---- what grows
d.area('"', (28, -1), (32, -1), (32, 6), (29, 7), on='.'); d.area('"', (40, 20), (43, 22), (42, 30), (43, 37), (39, 37), (39, 27), on='.'); d.area('"', (44, 14), (50, 13), (49, 18), (44, 20), on='.'); d.area('"', (17, 11), (23, 11), (21, 14), (18, 14), on='.')
d.area('"', (40, 44), (45, 48), (46, 54), (41, 56), (40, 50), on='.'); d.area('"', (20, 54), (30, 52), (33, 55), (28, 57), (20, 57), on='.'); d.area('"', (21, 62), (30, 61), (29, 69), (22, 70), (17, 67), on='.'); d.area('"', (38, 74), (54, 73), (57, 76), (44, 77), (39, 77), on='.'); d.area('"', (38, 63), (43, 63), (43, 70), (39, 70), on='.'); d.area('"', (7, 74), (16, 74), (24, 76), (7, 77), on='.')
d.area('"', (24, 89), (32, 90), (32, 95), (26, 95), on='.'); d.area('"', (39, 84), (46, 85), (51, 88), (40, 88), on='.'); d.area('"', (40, 92), (51, 92), (44, 95), (40, 95), on='.'); d.area('"', (21, 107), (30, 105), (32, 112), (28, 114), (22, 112), on='.'); d.area('"', (40, 106), (45, 108), (44, 118), (40, 120), on='.')
d.area('#', (28, 24), (32, 22), (32, 29), (28, 31)); d.area('#', (46, 58), (51, 57), (49, 61), (45, 62)); d.area('#', (13, 68), (18, 69), (18, 71), (11, 72)); d.area('#', (28, 39), (32, 39), (32, 44), (30, 44)); d.area('"', (19, 15), (28, 18), (29, 24), (24, 21), (18, 19), on='.')
COVER = d.text()
h = Sketch(72, 120, 52, rock('ice'), "0-119| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
edge(h, 8, (0, 30), (9, 32), (18, 35), (45, 34), (56, 31)); edge(h, 7, (0, 31), (8, 34), (19, 36), (45, 35), (57, 33)); edge(h, 6, (0, 33), (7, 35), (20, 37), (45, 37), (58, 34)); edge(h, 5, (0, 34), (6, 37), (21, 38), (45, 38), (59, 36))
edge(h, 4, (0, 80), (24, 78), (46, 80), (58, 82)); edge(h, 3, (0, 81), (25, 79), (46, 81), (59, 84)); edge(h, 2, (0, 82), (24, 80), (47, 83), (60, 85)); edge(h, 1, (0, 83), (23, 81), (48, 84), (61, 87))
sea = (h.c == '~') & (np.arange(120)[:, None] < 82); far = ND.distance_transform_cdt(~np.pad(sea, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.where(np.arange(120)[:, None] < 84, np.minimum(h.ht, far), h.ht)      # the ice shore steps down to the sea
mass(h, 8, 4, (-4, -4), (22, -4), (20, 4), (12, 8), (10, 18), (-4, 22)); mass(h, 8, 4, (50, -4), (76, -4), (76, 26), (62, 22), (56, 12), (50, 6)); mass(h, 4, 3, (56, 44), (64, 42), (76, 44), (76, 66), (64, 64), (58, 56)); mass(h, 0, 3, (54, 110), (60, 107), (76, 108), (76, 124), (52, 124))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(34, 35, 4, 4, 'ice'); h.flight(34, 78, 4, 4, 'ice'); h.planks(33, 95, 39, 102, 'pier')
for x, y in ((34, 3), (33, 24), (35, 43), (35, 51), (31, 61), (33, 73), (33, 85), (34, 106)): h.put('wb_gate', x, y)                       # eight thanes
h.put('wb_gate', 41, 13)                                                                              # and the ninth
for x, y in ((32, 0), (40, 0), (32, 9), (39, 9), (32, 31), (38, 31), (33, 33) if 0 else (39, 40), (34, 40), (41, 47), (34, 48), (38, 58), (31, 57), (30, 67), (37, 68), (32, 76), (38, 76), (32, 83), (38, 83), (33, 92), (39, 92), (33, 103), (40, 103), (33, 113), (39, 113), (33, 117), (39, 117)): h.put('pf_whalebone', x, y)
h.house('wb_short', 50, 65); h.house('wb_smoke', 20, 12)
for n, x, y in (('pf_signpost', 32, 8), ('pf_signpost', 32, 110), ('wr_sledfort', 30, 20), ('wr_sledfort', 40, 20), ('wr_bonecart', 48, 13), ('fw_sled', 26, 87), ('fw_rack', 47, 66), ('fw_rack', 19, 59), ('fw_brazier', 53, 65), ('fw_brazier', 25, 9), ('wr_tent_bone', 25, 58), ('fw_boat', 14, 60), ('fw_boat', 26, 96), ('fw_boat_over', 12, 69), ('fw_wood', 54, 68), ('fw_stone', 47, 11), ('fw_brazier', 33, 36), ('fw_brazier', 39, 33), ('fw_brazier', 32, 79) if 0 else ('fw_brazier', 39, 79),
                ('x_boulder_ice', 19, 65), ('x_boulder_ice', 44, 86), ('x_boulder_ice', 29, 115), ('x_boulder_ice', 43, 42), ('x_boulder_ice', 25, 17), ('x_boulder_ice', 46, 6), ('x_boulder_ice', 48, 53), ('x_boulder_ice', 23, 104), ('x_boulder_ice', 52, 95), ('fw_skull', 29, 91), ('fw_skull', 22, 74), ('fw_skull', 28, 65), ('fw_floe0', 5, 52), ('fw_floe1', 9, 60), ('fw_floe0', 8, 92), ('fw_floe1', 18, 98), ('fw_floe0', 52, 98), ('fw_floe1', 5, 108), ('fw_floe0', 64, 99), ('fw_floe1', 3, 70), ('bs_stack', 3, 58), ('bs_stack2', 10, 98), ('bs_arch', 3, 101), ('bs_stack', 58, 97), ('bs_stack2', 2, 88)): h.put(n, x, y)
for x, y in ((29, 3), (47, 15), (41, 27), (42, 50), (26, 53), (25, 64), (41, 66), (50, 73), (27, 92), (45, 85), (43, 111), (25, 108)): h.tree('x_pine_snow', x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
