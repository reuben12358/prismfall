"""The Whalebone Road (712).  The idea: eight arches and one that isn't.  Whale ribs stand over the road all the way down from Rimeholt, an arch to a thane, and the road goes round every
headland the sea's bitten out; the ninth arch stands by itself beside it with nothing carved on it and no road through it.  0 the south shore, 4 the ice shore, 8 Rimeholt's bank.
The road is exactly as wide as an arch.  And the ones the bones came from still use it: a Cetitan and two young go down it to the sea, and a Wailord passes the bridge.
Small places: the ninth arch, with the carver's ladder still against it and a cartload of rib he never used; the landing, boats up and the catch hung out; the warden's house; and the parked war-sled that a skald
sings from, with a Jynx who knows the second part."""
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
d.run('_', 3, (36, -3), (36, 9), (35, 14), (36, 20), (35, 24), (35, 31), (36, 34), (36, 39), (37, 41), (37, 53), (33, 60), (33, 67), (35, 71), (35, 91), (36, 94), (36, 123), off='~'); d.run('_', 2, (33, 58), (24, 58), (20, 60), off='~'); d.run('_', 2, (35, 72), (24, 72), (18, 74), off='~'); d.run('_', 2, (36, 72), (48, 71), (52, 70), (53, 67), off='~'); d.run('_', 2, (36, 92), (43, 91), (49, 91), off='~'); d.run('_', 2, (35, 14), (26, 15), (20, 14), off='~')
# ---- what grows
d.area('"', (28, -1), (32, -1), (32, 6), (29, 7), on='.'); d.area('"', (40, 20), (43, 22), (42, 30), (43, 37), (39, 37), (39, 27), on='.'); d.area('"', (44, 14), (50, 13), (49, 18), (44, 20), on='.')
d.area('"', (40, 44), (45, 48), (46, 54), (41, 56), (40, 50), on='.'); d.area('"', (22, 54), (30, 52), (33, 54), (29, 56), (22, 56), on='.'); d.area('"', (21, 62), (30, 61), (29, 69), (22, 70), (17, 67), on='.'); d.area('"', (38, 74), (54, 73), (57, 76), (44, 77), (39, 77), on='.'); d.area('"', (38, 63), (43, 63), (43, 70), (39, 70), on='.'); d.area('"', (7, 74), (16, 74), (24, 76), (7, 77), on='.')
d.area('"', (24, 89), (32, 90), (32, 95), (26, 95), on='.'); d.area('"', (39, 84), (46, 85), (51, 88), (40, 88), on='.'); d.area('"', (40, 92), (51, 92), (44, 95), (40, 95), on='.'); d.area('"', (21, 107), (30, 105), (32, 112), (28, 114), (22, 112), on='.'); d.area('"', (40, 106), (45, 108), (44, 118), (40, 120), on='.')
d.area('#', (28, 24), (32, 22), (32, 29), (28, 31)); d.area('#', (46, 58), (51, 57), (49, 61), (45, 62)); d.area('#', (13, 68), (18, 69), (18, 71), (11, 72)); d.area('#', (28, 39), (32, 39), (32, 44), (30, 44)); d.area('"', (19, 15), (28, 18), (29, 24), (24, 21), (18, 19), on='.')
COVER = d.text()
h = Sketch(72, 120, 52, rock('ice'), "0-119| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Sea deep', 'rejuvenation'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
edge(h, 8, (0, 30), (9, 32), (18, 35), (45, 34), (56, 31)); edge(h, 7, (0, 31), (8, 34), (19, 36), (45, 35), (57, 33)); edge(h, 6, (0, 33), (7, 35), (20, 37), (45, 37), (58, 34)); edge(h, 5, (0, 34), (6, 37), (21, 38), (45, 38), (59, 36))
edge(h, 4, (0, 80), (24, 78), (46, 80), (58, 82)); edge(h, 3, (0, 81), (25, 79), (46, 81), (59, 84)); edge(h, 2, (0, 82), (24, 80), (47, 83), (60, 85)); edge(h, 1, (0, 83), (23, 81), (48, 84), (61, 87))
sea = (h.c == '~') & (np.arange(120)[:, None] < 82); far = ND.distance_transform_cdt(~np.pad(sea, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.ht = np.where(np.arange(120)[:, None] < 84, np.minimum(h.ht, far), h.ht)      # the ice shore steps down to the sea
mass(h, 8, 4, (-4, -4), (22, -4), (20, 4), (12, 8), (10, 18), (-4, 22)); mass(h, 8, 4, (50, -4), (76, -4), (76, 26), (62, 22), (56, 12), (50, 6)); mass(h, 4, 3, (56, 44), (64, 42), (76, 44), (76, 66), (64, 64), (58, 56)); mass(h, 0, 3, (54, 110), (60, 107), (76, 108), (76, 124), (52, 124))
h.ridges = True; h.settle(); h.wet &= h.ht == 0
h.flight(35, 35, 3, 4, 'ice'); h.flight(34, 78, 3, 4, 'ice'); h.planks(34, 95, 38, 102, 'pier')
for x, y in ((34, 3), (33, 26), (35, 40), (35, 47), (31, 61), (33, 73), (33, 85), (34, 106)): h.put('wb_gate', x, y)                       # eight thanes
h.put('wb_gate', 41, 13)                                                                              # and the ninth
for x, y in ((32, 0), (40, 0), (39, 9), (33, 32), (38, 31), (34, 45), (40, 45), (30, 54), (37, 59), (30, 68), (36, 68), (32, 83), (38, 83), (32, 92), (39, 92), (33, 103), (40, 103), (33, 113), (39, 113), (33, 117), (39, 117)): h.put('pf_whalebone', x, y)          # a pair of ribs between one arch and the next
# ---- the ninth: a cartload of rib, a ladder, and nothing done
for n, x, y in (('wr_bonecart', 47, 15), ('lm_ladder', 46, 13), ('fw_stone', 47, 11)): h.put(n, x, y)
h.tile('cv_tools', (47, 18)); h.tile('wr_bones0', (43, 19), (48, 18))
# ---- the smoke-house up by the gate
h.house('wb_smoke', 20, 12)
for n, x, y in (('fw_rack', 25, 11), ('fw_wood', 16, 13), ('hb_barrel', 27, 11)): h.put(n, x, y)
# ---- the standoff: each side has brought its own wall
for n, x, y in (('wr_sledfort', 30, 20), ('wr_sledfort', 40, 20)): h.put(n, x, y)
# ---- the warden's house
h.house('wb_short', 53, 65)
for n, x, y in (('fw_brazier', 56, 65), ('fw_wood', 56, 68), ('fw_wood', 56, 69), ('fw_rack', 48, 66)): h.put(n, x, y)
# ---- the landing
for n, x, y in (('fw_boat', 17, 60), ('fw_boat_over', 18, 64), ('fw_rack', 23, 59), ('fw_rack', 25, 59), ('hb_barrel', 27, 59), ('fw_boat', 27, 96)): h.put(n, x, y)
h.tile('hb_rope', (20, 62))
# ---- the skald's sled
for n, x, y in (('wr_sledfort', 25, 86), ('fw_brazier', 30, 85), ('nt_log', 29, 90)): h.put(n, x, y)
for n, x, y in (('pf_signpost', 32, 8), ('pf_signpost', 32, 110), ('fw_brazier', 39, 33), ('x_boulder_ice', 46, 6), ('x_boulder_ice', 23, 104), ('x_boulder_ice', 52, 95), ('fw_floe0', 5, 52), ('fw_floe1', 9, 60), ('fw_floe0', 8, 92), ('fw_floe1', 18, 97), ('fw_floe0', 52, 98), ('fw_floe1', 5, 108), ('fw_floe0', 64, 99), ('fw_floe1', 3, 70), ('bs_stack', 3, 58), ('bs_stack2', 10, 102), ('bs_arch', 2, 92), ('bs_stack', 58, 97)): h.put(n, x, y)
for x, y in ((29, 3), (49, 16), (41, 27), (40, 30), (42, 50), (44, 52), (26, 53), (24, 65), (22, 67), (41, 66), (50, 73), (53, 74), (26, 92), (45, 85), (43, 111), (42, 114), (24, 108)): h.tree('x_pine_snow', x, y)
# ---- who uses it
h.life('CETITAN', 46, 57, 'walks', path=[(40, 57)], face='left', why='on its way down to the sea, past the arches, not looking at them')
h.life('CETODDLE', 49, 56, 'walks', path=[(43, 56)], face='left', why='behind it')
h.life('CETODDLE', 48, 55, 'walks', path=[(45, 55)], face='left', why='a long way behind it')
h.life('WAILORD', 29, 99, 'swims', path=[(16, 99)], face='left', why='goes by the bridge, near enough to hear')
h.life('JYNX', 31, 88, 'stands', face='left', why='sings the second part')
h.life('SMOOCHUM', 31, 91, 'stands', face='up', why='wants to be sung to')
h.life('BEARTIC', 24, 62, 'bolts', face='up', why='at the racks, while nobody is')
h.life('SPHEAL', 14, 73, 'sleeps', why='up out of the water with the big one on the path')
h.life('SPHEAL', 16, 75, 'sleeps', why='likewise')
h.life('CRYOGONAL', 43, 16, 'stands', face='down', why='hangs in the ninth arch, where a name would go')
h.life('PILOSWINE', 47, 89, 'sleeps', face='left', why="out of the war-sled's traces, over the road, as far from the singing as it could get")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
