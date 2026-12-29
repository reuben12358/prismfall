"""The Hoarwood (701).  The idea: a royal forest that's been let go for three hundred years.  The rides were cut straight once, all to one round clearing, and the trees have been leaning in
on them ever since, so now they wander; and the brook they used to jump is ice from one side of the wood to the other.  0 the south, 4 the clearing, 8 the gorge.
Small places: the great tree, that a Greedent has filled with everything the wood dropped; the ice-cutters' house, with the hole they've sawn in the brook and the blocks on the sled; the king's lodge, warm, and
nobody ever sees who lights it; and one line of tracks off the ride, going to something white."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 130, '#')
# ---- the gorge, and the great tree's clearing up beside it
d.area('.', (31, -2), (44, -2), (42, 5), (38, 10), (36, 16), (36, 24), (40, 30), (52, 30), (56, 34), (50, 38), (28, 38), (24, 31), (21, 24), (20, 17), (24, 11), (28, 6)); d.area('.', (47, 9), (57, 7), (63, 11), (63, 18), (69, 18), (69, 23), (60, 28), (54, 32), (49, 30), (46, 24), (45, 15))
# ---- the round clearing and what runs into it
d.area('.', (31, 38), (42, 38), (46, 45), (52, 52), (56, 60), (57, 68), (52, 75), (46, 82), (42, 84), (28, 82), (26, 76), (22, 71), (17, 72), (8, 72), (4, 67), (0, 66), (0, 58), (8, 58), (16, 56), (22, 50), (16, 49), (15, 44), (24, 43), (31, 45))
d.area('.', (55, 45), (64, 43), (66, 50), (66, 60), (62, 68), (55, 67), (51, 58))
# ---- the south
d.area('.', (44, 80), (60, 78), (62, 86), (62, 94), (66, 104), (72, 107), (80, 109), (80, 119), (70, 120), (58, 117), (48, 113), (38, 112), (38, 105), (47, 100), (42, 96), (32, 96), (24, 97), (26, 106), (31, 109), (32, 115), (28, 119), (34, 122), (33, 130), (18, 130), (17, 120), (18, 108), (17, 97), (6, 96), (4, 90), (14, 87), (24, 88), (30, 82), (36, 84), (44, 90))
# ---- the brook, ice from edge to edge
d.run('~', 5, (-3, 46), (8, 50), (18, 53), (30, 52), (40, 54), (50, 50), (56, 43), (66, 38), (84, 36), off=''); d.run('~', 6, (25, 97), (36, 98), (46, 100), (58, 99), (68, 96), (84, 97), off='')
d.area('~', (34, 98), (46, 95), (58, 96), (62, 101), (52, 105), (40, 104))
# ---- the rides, or what's left of them
d.run('_', 3, (38, -3), (37, 6), (32, 13), (29, 22), (31, 31), (37, 34), (38, 44), (39, 56), (37, 65), (38, 76), (44, 80), (53, 82), (54, 92), (53, 106), (58, 111), (66, 115), (84, 115), off='~')
d.run('_', 3, (-3, 62), (10, 62), (22, 64), (36, 65), (48, 64), (58, 61), (59, 54), off='~'); d.run('_', 3, (36, 32), (46, 31), (52, 27), (54, 20), off='~'); d.run('_', 3, (53, 92), (42, 91), (30, 90), (24, 93), (23, 104), (25, 114), (24, 122), (25, 133), off='~')
# ---- what grows under snow
d.area('"', (20, 17), (25, 15), (28, 22), (27, 31), (23, 29), on='.'); d.area('"', (35, 14), (37, 22), (40, 29), (35, 29), (33, 20), on='.'); d.area('"', (57, 9), (63, 12), (63, 18), (69, 19), (67, 24), (59, 27), (58, 18), on='.')
d.area('"', (2, 65), (14, 65), (22, 68), (17, 72), (8, 72), on='.'); d.area('"', (42, 67), (56, 65), (56, 70), (48, 78), (42, 75), on='.'); d.area('"', (27, 68), (35, 68), (35, 78), (29, 80), (25, 74), on='.'); d.area('"', (42, 45), (47, 48), (54, 58), (48, 61), (42, 60), on='.'); d.area('"', (24, 55), (35, 56), (35, 62), (24, 61), on='.'); d.area('#', (26, 86), (31, 85), (34, 88), (27, 89)); d.area('#', (3, 58), (9, 57), (10, 59), (3, 60)); d.area('#', (13, 57), (21, 56), (21, 60), (14, 60)); d.area('#', (59, 62), (65, 60), (64, 66), (60, 68)); d.area('"', (36, 86), (49, 87), (50, 89), (38, 89), on='.'); d.area('"', (28, 0), (35, -2), (34, 5), (28, 9), on='.'); d.area('"', (59, 45), (65, 43), (66, 48), (63, 50), on='.'); d.area('"', (54, 110), (57, 112), (57, 117), (52, 115), on='.'); d.area('"', (18, 45), (28, 44), (30, 48), (18, 49), on='.')
d.area('"', (6, 89), (18, 88), (21, 93), (16, 96), (7, 95), on='.'); d.area('"', (56, 80), (61, 80), (61, 92), (57, 94), on='.'); d.area('"', (19, 106), (22, 106), (23, 118), (19, 119), on='.'); d.area('"', (27, 106), (32, 110), (31, 116), (27, 117), on='.')
d.area('"', (57, 104), (66, 104), (72, 108), (80, 110), (80, 112), (66, 112), (58, 108), on='.'); d.area('"', (56, 115), (68, 118), (80, 118), (80, 120), (66, 120), on='.'); d.area('"', (28, 121), (34, 123), (33, 130), (28, 130), on='.')
d.area('%', (43, 100), (49, 100), (49, 103), (43, 103)); d.area('.', (37, 103), (52, 103), (52, 112), (49, 117), (39, 117), (37, 112)); d.run('_', 2, (54, 106), (52, 112), (48, 115), (43, 115), off='~%')                                      # the hole, cut square; and the path from the bridge to the house
d.run('.', 2, (29, 24), (24, 22), on='"')
COVER = d.text()
h = Sketch(80, 130, 52, rock('slate'), "0-129| 0", COVER, {}, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
edge(h, 8, (0, 40), (10, 38), (21, 35), (47, 34), (57, 32), (68, 28)); edge(h, 7, (0, 41), (11, 40), (22, 36), (47, 35), (58, 34), (69, 30)); edge(h, 6, (0, 43), (12, 41), (23, 37), (47, 37), (56, 37), (70, 31)); edge(h, 5, (0, 44), (13, 42), (24, 38), (47, 38), (55, 39), (71, 34))
edge(h, 4, (0, 79), (12, 82), (24, 81), (44, 82), (62, 80), (70, 76)); edge(h, 3, (0, 80), (11, 84), (25, 82), (44, 83), (63, 81), (71, 78)); edge(h, 2, (0, 83), (10, 85), (26, 83), (44, 84), (64, 84), (72, 80)); edge(h, 1, (0, 84), (9, 87), (27, 84), (44, 85), (65, 85), (73, 83))
mass(h, 8, 4, (-4, -4), (28, -4), (24, 4), (18, 10), (15, 18), (8, 24), (-4, 28)); mass(h, 8, 4, (48, -4), (84, -4), (84, 14), (74, 14), (68, 9), (60, 4), (50, 3)); mass(h, 0, 3, (-4, 104), (8, 102), (13, 108), (13, 122), (10, 134), (-4, 134)); mass(h, 0, 3, (40, 134), (40, 124), (48, 119), (60, 123), (70, 126), (84, 126), (84, 134))
h.settle(); h.wet &= h.ht % 4 == 0
h.ridges = True; h.flight(37, 35, 3, 4, 'slate'); h.flight(52, 82, 5, 4, 'slate'); h.planks(36, 49, 41, 57, 'pier'); h.planks(52, 95, 56, 105, 'pier')
h.clear(48, 6, 57, 17); h.put('pf_g_elder_ice', 48, 6); h.house('kf_aframe', 59, 52); h.put('kf_flat', 52, 48); h.house('wb_long', 42, 113)
# ---- the great tree, and what's piled against the roots of it
for n, x, y in (('wr_sacks', 50, 18), ('wr_sacks', 51, 18), ('wr_sacks', 56, 18), ('wr_sacks', 50, 19), ('nt_log', 57, 18), ('fw_drift0', 47, 20), ('fw_drift1', 58, 30)): h.put(n, x, y)
# ---- the tracks
h.tile('fw_tracks1', (28, 24), (27, 23), (26, 23), (25, 22), (24, 21))
# ---- the king's lodge
for n, x, y in (('pf_wlamp', 63, 53), ('fw_wood', 62, 50), ('fw_wood', 62, 51), ('fw_rack', 53, 53)): h.put(n, x, y)
# ---- the ice-cutters: blocks on the edge of the hole, more on the sled, the saw left standing
for n, x, y in (('x_boulder_ice', 40, 104), ('x_boulder_ice', 42, 104), ('x_boulder_ice', 50, 101), ('fw_sled', 46, 106), ('cv_tools', 48, 104), ('fw_sled', 38, 105), ('fw_rack', 48, 110), ('fw_brazier', 47, 111), ('fw_wood', 38, 114), ('fw_wood', 38, 115)): h.put(n, x, y)
# ---- a stone where each ride leaves the clearing; signs; a light at the head of each stair
for n, x, y in (('pf_signpost', 35, 8), ('pf_signpost', 8, 60), ('pf_signpost', 71, 112), ('pf_signpost', 21, 123), ('fw_stone', 34, 60), ('fw_stone', 41, 60), ('fw_stone', 34, 68), ('fw_stone', 41, 68), ('fw_brazier', 41, 33), ('fw_brazier', 46, 77), ('fw_ban_e', 42, 3), ('fw_ban_i', 34, 2), ('fw_ban_e', 74, 110),
                ('x_boulder_slate', 48, 75), ('x_boulder_slate', 65, 57), ('x_boulder_slate', 24, 51), ('x_boulder_slate', 37, 102), ('x_boulder_slate', 63, 98), ('nt_birch_h', 28, 71), ('fw_drift2', 40, 80), ('fw_hole', 26, 53), ('fw_crack0', 14, 52), ('fw_crack1', 41, 101), ('fw_crack0', 66, 100), ('fw_crack1', 60, 40)): h.put(n, x, y)
# ---- the trees that have walked out into the rides, in twos and threes
for x, y in ((25, 28), (23, 25), (38, 26), (66, 14), (64, 16), (46, 56), (48, 58), (28, 58), (29, 77), (27, 75), (50, 70), (52, 68), (10, 68), (13, 69), (12, 92), (9, 91), (60, 87), (21, 111), (30, 112), (28, 115), (66, 107), (34, 86), (46, 88), (62, 63), (26, 11)): h.tree('x_tree_snow' if (x + y) % 3 else 'x_pine_snow', x, y)
# ---- who has it now
h.life('GREEDENT', 51, 20, 'stands', face='down', why="at the door of the great tree, counting; it's all its own work and it can't stop")
h.life('SKWOVET', 47, 23, 'walks', path=[(47, 18), (49, 18)], face='up', why='bringing it in')
h.life('SKWOVET', 57, 20, 'bolts', face='left', why='taking it out again')
h.life('NOCTOWL', 60, 20, 'sleeps', face='left', why='sleeps by the great tree because the crown is full of nuts')
h.life('CUBCHOO', 25, 54, 'stands', face='right', why="has put its nose in the fishing hole and is waiting for a bite")
h.life('CUBCHOO', 31, 51, 'walks', path=[(21, 51)], face='left', why='the other one, sliding up and down the brook')
h.life('STANTLER', 45, 107, 'stands', face='right', why="in front of the ice-cutters' sled, steaming")
h.life('BOUFFALANT', 64, 97, 'walks', path=[(70, 97)], face='left', why='crossing on the ice, the way they have since before there were rides')
h.life('BOUFFALANT', 62, 95, 'walks', path=[(70, 95)], face='left', why='behind it')
h.life('BOUFFALANT', 61, 102, 'stands', face='down', why='across already, waiting for the rest')
h.life('EXEGGCUTE', 14, 90, 'sleeps', why="a clutch in the long grass that nobody's sitting on")
h.life('SAWSBUCK', 22, 47, 'grazes', face='right', why='north of the brook, where the hunt never got a horse across')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
