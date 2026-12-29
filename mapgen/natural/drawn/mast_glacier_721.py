"""The Mast Glacier (721).  The idea: a harbour for ships that don't float.  The ice comes down between two woods like a tongue, splitting as it bends, and the airships are moored all down
it, each to its own mast; from below the masts look like a wood in winter.  0 the shore, 4 the crossroads, 8 the moorings.
Every ship lies the same way, nose to the wind and nose to the mast, on a chain.
Small places: the berth where one's being loaded; the empty mast, whose ship is late, and what's sitting on it; the one that came down in the crevasse, with its skin still hung in the trees; and the
mooring-master's house at the crossroads, by the anchor that says where Anchorhold begins."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 130, '#')
# ---- the tongue of it, bend by bend
d.area('.', (28, -2), (46, -2), (50, 6), (51, 14), (47, 20), (50, 28), (53, 36), (49, 43), (44, 48), (30, 48), (28, 42), (25, 34), (27, 26), (22, 20), (21, 13), (26, 6)); d.area('.', (12, 26), (20, 26), (22, 33), (22, 42), (20, 50), (13, 50), (8, 42), (9, 32))
# ---- the crossroads
d.area('.', (13, 49), (24, 50), (33, 47), (46, 48), (52, 54), (56, 60), (74, 59), (74, 71), (62, 73), (57, 79), (50, 84), (34, 86), (30, 80), (31, 70), (30, 62), (20, 60), (14, 56))
# ---- the shore
d.area('.', (31, 86), (42, 86), (43, 94), (40, 102), (34, 105), (24, 102), (22, 108), (28, 111), (44, 109), (54, 108), (56, 114), (48, 120), (34, 124), (24, 122), (18, 118), (15, 108), (8, 105), (0, 104), (0, 92), (12, 90), (24, 91))
# ---- what's melted: the tarn on top, the pool below the bend, and the sea-lake at the snout
d.area('~', (54, 12), (62, 9), (68, 12), (69, 19), (62, 23), (55, 21), (52, 17)); d.area('~', (4, 54), (12, 53), (18, 58), (17, 64), (9, 66), (3, 61)); d.area('~', (44, 96), (52, 92), (62, 90), (75, 92), (75, 108), (64, 108), (56, 106), (47, 107), (42, 103))
# ---- the road
d.run('_', 4, (36, -3), (36, 8), (35, 16), (35, 26), (37, 36), (36, 48), (35, 56), (36, 66), (38, 73), (36, 78), (36, 88), (34, 94), (22, 97), (10, 98), (-3, 98), off='~'); d.run('_', 3, (36, 66), (48, 65), (60, 66), (76, 65), off='~'); d.run('_', 2, (35, 54), (24, 55), (17, 52), (16, 36), off='~'); d.run('_', 2, (34, 95), (20, 102), (19, 112), (26, 116), (40, 114), (52, 112), off='~'); d.run('_', 2, (52, 59), (51, 65), off='~')
# ---- what grows
d.area('"', (22, 13), (28, 8), (30, 14), (28, 20), (23, 19), on='.'); d.area('"', (47, 5), (50, 6), (51, 14), (48, 18), (45, 17), (48, 11), on='.'); d.area('"', (42, 24), (49, 28), (52, 36), (47, 42), (42, 38), on='.'); d.area('"', (26, 30), (31, 32), (33, 42), (29, 43), on='.')
d.area('"', (39, 50), (47, 50), (53, 57), (48, 61), (41, 60), on='.'); d.area('"', (42, 70), (56, 69), (58, 77), (50, 83), (43, 80), on='.'); d.area('"', (31, 70), (34, 72), (34, 82), (31, 81), on='.'); d.area('"', (62, 69), (74, 69), (74, 72), (63, 73), on='.')
d.area('"', (0, 101), (12, 101), (15, 106), (8, 105), (0, 104), on='.'); d.area('"', (2, 92), (14, 91), (22, 92), (12, 95), (2, 95), on='.'); d.area('"', (28, 118), (42, 117), (46, 121), (34, 124), on='.'); d.area('"', (36, 88), (43, 89), (42, 98), (37, 100), on='.'); d.area('"', (9, 32), (13, 28), (14, 40), (10, 41), on='.')
d.area('#', (24, 57), (30, 58), (30, 63), (24, 63), (19, 61)); d.area('"', (54, 60), (62, 60), (70, 60), (70, 63), (54, 63), on='.'); d.area('"', (17, 41), (21, 42), (20, 49), (18, 50), on='.'); d.area('"', (22, 104), (27, 101), (33, 100), (32, 104), (24, 103), on='.')
d.area('"', (30, 24), (34, 26), (34, 30), (28, 30), on='.'); d.area('"', (39, 0), (47, -1), (47, 4), (41, 4), on='.'); d.area('"', (28, 0), (34, 0), (33, 7), (28, 8), on='.'); d.area('"', (24, 48), (34, 49), (34, 53), (26, 53), on='.')
d.area('#', (28, 108), (36, 107), (45, 108), (44, 112), (32, 113)); d.area('"', (18, 105), (22, 108), (24, 114), (19, 116), (17, 110), on='.'); d.area('"', (16, 100), (26, 99), (36, 98), (30, 102), (24, 103), (17, 103), on='.'); d.area('"', (42, 114), (55, 109), (56, 113), (48, 119), (42, 117), on='.'); d.area('"', (31, 64), (35, 66), (35, 71), (31, 71), on='.'); d.area('"', (22, 90), (32, 88), (32, 92), (24, 94), on='.')
d.area('"', (40, 62), (54, 61), (54, 64), (40, 64), on='.'); d.area('"', (44, 69), (62, 68), (62, 71), (44, 72), on='.'); d.area('"', (13, 42), (16, 42), (16, 51), (12, 50), on='.'); d.area('"', (18, 29), (21, 30), (21, 41), (18, 41), on='.'); d.area('"', (39, 23), (42, 24), (42, 30), (39, 31), on='.'); d.area('"', (39, 33), (43, 34), (43, 44), (39, 44), on='.'); d.area('"', (28, 44), (33, 44), (33, 48), (28, 48), on='.')
d.area('"', (13, 52), (20, 56), (28, 57), (32, 58), (32, 64), (28, 62), (20, 60), (14, 56), on='.')
COVER = d.text()
h = Sketch(72, 130, 52, rock('ice'), "0-129| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395)
edge(h, 8, (0, 26), (9, 24), (24, 45), (46, 44), (56, 40), (65, 36)); edge(h, 7, (0, 27), (8, 25), (23, 46), (46, 45), (57, 42), (66, 37)); edge(h, 6, (0, 30), (7, 26), (22, 47), (46, 46), (58, 43), (67, 40)); edge(h, 5, (0, 31), (6, 28), (21, 48), (46, 47), (59, 46), (68, 42))
edge(h, 4, (0, 80), (12, 82), (24, 83), (46, 82), (58, 79)); edge(h, 3, (0, 81), (11, 84), (24, 84), (47, 84), (59, 81)); edge(h, 2, (0, 84), (10, 86), (23, 85), (48, 85), (60, 83)); edge(h, 1, (0, 85), (9, 88), (22, 86), (49, 88), (61, 84))
mass(h, 8, 4, (-4, -4), (20, -4), (18, 6), (14, 14), (8, 20), (-4, 22)); mass(h, 8, 4, (56, -4), (76, -4), (76, 7), (66, 5)); mass(h, 0, 3, (-4, 112), (8, 110), (12, 118), (16, 126), (18, 134), (-4, 134)); mass(h, 0, 3, (44, 134), (52, 124), (60, 116), (76, 114), (76, 134))
h.ridges = True; h.settle(); h.wet &= h.ht % 4 == 0
h.flight(34, 45, 4, 4, 'ice'); h.flight(34, 83, 4, 4, 'ice')
# ---- the ships, each with its mast ahead of it and its chain under it
for x, y in ((23, 7), (39, 8), (24, 19), (41, 31), (24, 34)):
    h.put('lm_airship', x, y); h.put('lm_mast', x + 6, y); h.tile('cv_chain', (x + 3, y + 3)); h.tile('hb_bollard1', (x + 3, y + 4))
# ---- the one that's loading
for n, x, y in (('hb_crane', 43, 2), ('hb_crates4', 39, 13), ('hb_boxes', 47, 5), ('wr_sacks', 43, 13), ('fw_sled', 40, 15)): h.put(n, x, y)
# ---- the empty mast
h.put('lm_mast', 45, 21); h.tile('hb_rope', (43, 25), (44, 26)); h.tile('hb_bollard0', (42, 25)); h.tile('cv_guano', (44, 24), (47, 25))
# ---- the one that came down: the hull where it stopped, the skin in the trees above it, and what fell out
for n, x, y in (('wr_tower_wreck', 17, 33), ('gw_drape0', 12, 27), ('gw_drape1', 14, 28), ('gw_drape0', 19, 29), ('mn_sheet_table', 11, 30), ('mn_sheet_sofa', 18, 31), ('mn_sheet_sofa', 13, 36), ('hb_barrel', 14, 34), ('hb_boxes2', 12, 38), ('nt_birch_h', 11, 33), ('nt_birch_h2', 17, 37)): h.put(n, x, y)
h.tile('hb_rope', (15, 32)); h.tile('fw_drift2', (19, 36))
# ---- the mooring-master's, and the anchor at the crossroads
h.house('wb_smoke', 51, 57); h.put('pf_anchor', 31, 65)
for n, x, y in (('fw_rack', 46, 58), ('fw_wood', 46, 55), ('fw_wood', 46, 56), ('hb_barrel', 55, 57), ('fw_brazier', 48, 57)): h.put(n, x, y)
h.tile('hb_rope', (56, 59), (57, 59))
# ---- signs, a light at the head of each stair, stones to steer by
for n, x, y in (('pf_signpost', 32, 10), ('pf_signpost', 41, 67), ('pf_signpost', 8, 99), ('fw_ban_i', 33, 2), ('fw_ban_i', 40, 2), ('fw_brazier', 39, 43), ('fw_brazier', 40, 81), ('fw_stone', 16, 93), ('fw_stone', 4, 93), ('fw_stone', 62, 62),
                ('fw_boat_over', 49, 108), ('fw_boat', 53, 105), ('fw_hole', 60, 16), ('fw_hole', 57, 98), ('fw_hole', 55, 97), ('fw_hole', 10, 58), ('fw_crack0', 64, 101), ('fw_crack1', 13, 61), ('fw_crack0', 64, 14), ('x_boulder_ice', 47, 41), ('x_boulder_ice', 57, 78), ('x_boulder_ice', 45, 95), ('x_boulder_ice', 4, 53), ('x_boulder_ice', 16, 108), ('fw_drift0', 27, 101), ('fw_drift1', 45, 118), ('fw_drift2', 60, 68)): h.put(n, x, y)
for x, y in ((28, 4), (30, 5), (50, 27), (51, 30), (29, 41), (45, 61), (54, 76), (52, 78), (32, 78), (10, 36), (40, 97), (6, 103), (36, 120), (33, 121)): h.tree('x_pine_snow', x, y)
# ---- who's in port
h.life('COPPERAJAH', 45, 14, 'stands', face='left', why='lifts what the crane sets down, and puts it where the crane should have')
h.life('DRIFBLIM', 29, 17, 'stands', face='right', why='has tied up between two airships and expects to be loaded')
h.life('DRIFLOON', 27, 15, 'flies', path=[(27, 17), (31, 17), (31, 15)], why='its tender')
h.life('KILOWATTREL', 42, 22, 'stands', face='left', why='sits by the empty mast and looks up the valley; the ship is nine days late')
h.life('WATTREL', 48, 27, 'grazes', why='used to being thrown scraps off that ship')
h.life('WATTREL', 43, 22, 'flies', path=[(49, 22), (49, 27), (43, 27)], why='goes up to look, and comes back')
h.life('SNORUNT', 15, 34, 'stands', face='right', why='lives in the hull')
h.life('SNORUNT', 13, 40, 'bolts', face='up', why='also lives in the hull, and was out')
h.life('MUNCHLAX', 48, 60, 'bolts', face='up', why="under the mooring-master's racks with its mouth open")
h.life('BRAVIARY', 36, 60, 'flies', path=[(60, 60), (60, 76), (36, 76)], why='has the crossroads, and everything small that crosses it')
h.life('EISCUE', 58, 99, 'stands', face='up', why='at the hole; its turn')
h.life('EISCUE', 59, 101, 'stands', face='up', why='next')
h.life('EISCUE', 61, 103, 'walks', path=[(66, 103)], face='left', why='was told there was a queue')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
