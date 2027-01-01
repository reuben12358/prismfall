"""Frostwick Pass (577).
What it is: there is one way through.  A ridge of black rock lies across the whole country and somebody took one bite out of it; everything that goes from one kingdom to the other goes through
that bite in single file, with rock higher than a house on either hand and the north wind coming down it to meet you.
The big thing: the ridge, low in the west and climbing to the mountains in the east, and the gap in it.  Below it the low road and the trees, above it a white hollow with a tarn at the head.
Who lives here: Isenmar's watch and its Houndoom, on the shelf where you can see every step of the stair.  Sneasel on the crags either side, who watch the same road for other reasons.  A Mamoswine
that's been in harness at the toll hut since noon, because nobody has kept that hut for years.  The deer out of the wind.  A Beartic at a hole in the ice and two Cubchoo learning how.
The small places: the toll hut and the sledge that's waiting for it; the bothy with the only smoke for miles; the snow fences, the one that didn't hold, and what came down through it into the trees
below; the snowmen; the chute at the top of the north road, where the sledges come down off the old drove road and nothing goes back up, with one that didn't make it; and the arch, where the fence between two countries has its only gate.  0 the low road, 3 the pass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 96, '#')
R = lambda *p: d.area('.', *p)
# ---- the low road: up out of the trees to the foot of the stair, the bothy off to one side under the wall, and the place where the slide came down on the other
R((28, 98), (28, 91), (26, 88), (20, 88), (14, 86), (12, 83), (12, 80), (20, 80), (25, 82), (30, 81), (33, 78), (33, 73), (39, 71), (47, 72), (50, 75), (57, 77), (59, 80), (61, 84), (60, 89), (53, 89), (48, 86), (44, 86), (41, 90), (40, 98))
# ---- the shelf at the mouth of the gap: west along the edge where the watch sits, east below the snow slopes
R((22, 65), (29, 64), (36, 66), (45, 66), (49, 62), (54, 59), (58, 56), (65, 55), (65, 60), (61, 62), (60, 67), (55, 71), (46, 70), (38, 69), (32, 71), (23, 71)); d.g[57, 65:71] = '.'
# ---- the gap
R((40, 46), (43, 46), (43, 70), (40, 70))
# ---- the white hollow on top
R((-1, 36), (5, 34), (13, 33), (19, 34), (25, 32), (28, 28), (25, 24), (25, 20), (30, 19), (33, 16), (26, 14), (19, 11), (14, 8), (14, 3), (22, 3), (24, 7), (31, 9), (38, 11), (41, 15), (41, 22), (44, 25), (50, 23), (54, 18), (64, 17), (65, 20), (64, 25), (66, 30), (67, 36), (67, 46), (62, 47), (59, 42), (54, 40), (50, 42), (48, 45), (45, 46), (43, 47), (40, 48), (34, 48), (30, 51), (25, 55), (17, 57), (13, 60), (6, 60), (4, 56), (9, 53), (15, 52), (19, 49), (20, 46), (14, 43), (5, 42), (-1, 42))
R((16, -2), (20, -2), (20, 5), (16, 5))
# ---- the tarn, and the ice that feeds it
d.area('~', (48, 26), (53, 23), (58, 24), (62, 28), (63, 33), (59, 37), (52, 36), (47, 38), (42, 37), (41, 35), (45, 32), (46, 29)); d.run('~', 3, (57, 17), (57, 21), (56, 25))
# ---- the road
d.run('_', 3, (32, 98), (32, 89), off='~'); d.run('_', 4, (33, 89), (35, 86), (39, 80), (41, 74), (41, 72), off='~'); d.run('_', 3, (41, 69), (41, 47), off='~'); d.run('_', 4, (41, 48), (39, 44), (34, 41), (27, 40), (18, 40), (8, 39), (-3, 39), off='~')
d.run('_', 2, (34, 41), (33, 34), (34, 27), (37, 21), (37, 15), (30, 12), (22, 9), (19, 6), (18, 3), off='~'); d.run('_', 2, (36, 85), (27, 86), (18, 85), (18, 82), off='~')
# ---- what grows under the snow, in the corners the wind leaves alone
G = lambda *p: d.area('"', *p, on='.')
G((14, 32), (25, 31), (28, 28), (32, 28), (32, 35), (24, 37), (14, 36)); G((36, 25), (42, 23), (47, 25), (44, 30), (40, 34), (36, 35)); G((63, 26), (66, 30), (67, 38), (64, 42), (61, 40), (63, 34)); G((6, 54), (15, 51), (22, 53), (22, 56), (13, 60), (6, 60))
G((25, 13), (33, 15), (36, 17), (35, 20), (30, 18), (26, 14)); G((39, 12), (42, 15), (42, 23), (39, 22)); G((58, 56), (65, 55), (65, 57), (61, 62), (60, 66), (57, 67), (58, 61)); G((27, 86), (31, 88), (31, 92), (27, 93)); G((41, 82), (47, 83), (46, 87), (43, 87), (39, 91), (37, 90))
G((22, 65), (25, 65), (25, 71), (22, 71)); G((36, 44), (39, 46), (39, 48), (35, 48))
inlet = Canvas(72, 96, '.'); inlet.area('w', (-2, 54.6), (2, 55), (4, 56.6), (4.6, 59), (3, 60.4), (2, 62), (-2, 62)); inlet = inlet.g == 'w'; d.g[inlet] = '.'
COVER = d.text()
h = Sketch(72, 96, 52, rock('slate'), "0-95| 0", COVER, {}, wood=['x_pine_snow'], pitch=(2, 2), water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='slate', tall=8331, shade='s', hedge='snow', ground=10395)
h.ridges = True
# ---- the step up from the low road to the pass: three lines
edge(h, 3, (0, 75), (5, 73), (9, 71), (22, 71), (37, 69), (45, 70), (50, 72), (57, 73), (64, 75)); edge(h, 2, (0, 76), (6, 74), (10, 72), (23, 72), (38, 70), (45, 71), (49, 73), (58, 76), (65, 78)); edge(h, 1, (0, 77), (7, 75), (11, 73), (24, 73), (39, 71), (46, 72), (48, 74), (58, 77), (66, 79))
def ring(n, *pts): h.raise_(n, Canvas(72, 96, '.').area('#', *pts))
# ---- the west crag
ring(4, (-2, 62), (6, 61), (14, 61), (20, 58), (26, 56), (31, 53), (34, 49), (37, 47), (40, 48), (40, 66), (35, 65), (29, 63), (22, 63), (20, 66), (20, 72), (12, 71), (4, 73), (-2, 75))
ring(5, (-2, 63), (7, 62), (15, 62), (21, 59), (27, 57), (32, 54), (35, 50), (37, 48), (39, 49), (39, 65), (35, 64), (29, 62), (21, 62), (19, 65), (18, 70), (11, 70), (4, 72), (-2, 74))
ring(6, (-2, 64), (8, 63), (15, 63), (21, 60), (28, 58), (33, 55), (36, 51), (38, 50), (38, 64), (34, 63), (28, 61), (21, 61), (17, 65), (16, 69), (10, 69), (3, 71), (-2, 72))
ring(7, (-2, 65), (8, 64), (14, 64), (15, 66), (14, 68), (9, 69), (2, 70), (-2, 71)); ring(7, (29, 59), (34, 56), (37, 52), (37, 57), (35, 58), (35, 62), (30, 61))
ring(8, (-2, 66), (8, 65), (12, 65), (12, 67), (8, 68), (-2, 70)); ring(8, (31, 59), (35, 56), (36, 54), (36, 57), (34, 58), (34, 61), (31, 60))
# ---- the east crag
ring(4, (43, 48), (46, 45), (52, 46), (60, 47), (67, 47), (74, 46), (74, 55), (65, 55), (58, 56), (53, 59), (48, 62), (44, 66), (43, 66))
ring(5, (44, 49), (47, 46), (53, 47), (61, 48), (74, 47), (74, 54), (64, 54), (57, 55), (52, 58), (47, 61), (44, 65))
ring(6, (45, 51), (48, 47), (54, 48), (62, 49), (74, 49), (74, 53), (63, 53), (56, 54), (51, 57), (46, 60), (45, 63)); ring(7, (46, 53), (49, 49), (55, 49), (62, 50), (74, 50), (74, 52), (62, 52), (55, 53), (50, 56), (46, 59)); ring(8, (48, 53), (50, 50), (55, 50), (59, 51), (55, 52), (50, 55), (48, 56))
# ---- the head of the hollow
ring(4, (42, -2), (43, 4), (46, 10), (50, 14), (54, 17), (64, 17), (67, 20), (66, 26), (68, 32), (69, 38), (69, 44), (74, 45), (74, -2))
ring(5, (44, -2), (45, 4), (48, 9), (52, 13), (55, 16), (65, 16), (68, 19), (67, 26), (69, 32), (70, 38), (70, 42), (74, 43), (74, -2))
ring(6, (46, -2), (47, 3), (50, 9), (54, 12), (56, 15), (66, 15), (69, 18), (69, 26), (70, 31), (74, 40), (74, -2)); ring(7, (48, -2), (49, 3), (52, 8), (56, 11), (57, 14), (67, 14), (70, 17), (71, 26), (74, 30), (74, -2))
ring(8, (52, -2), (53, 2), (57, 7), (62, 10), (68, 11), (72, 15), (74, 22), (74, -2)); ring(9, (54, -2), (55, 1), (59, 6), (63, 8), (69, 9), (74, 14), (74, -2)); ring(10, (56, -2), (58, 1), (60, 4), (64, 6), (70, 7), (74, 11), (74, -2)); ring(11, (61, -2), (62, 1), (66, 4), (71, 4), (74, 7), (74, -2)); ring(12, (63, -2), (64, 0), (67, 2), (74, 3), (74, -2))
# ---- the bank the old drove road comes down, and the chute worn in it: you can come down that on a sledge and you can't go up it on anything
ring(4, (-2, -2), (16, -2), (16, 3), (13, 3), (12, 9), (16, 13), (15, 18), (9, 22), (4, 24), (-2, 25)); ring(5, (-2, -2), (15, -2), (15, 2), (11, 2), (10, 10), (13, 14), (12, 17), (7, 20), (-2, 22)); ring(6, (-2, -2), (14, -2), (14, 1), (10, 1), (8, 11), (10, 14), (8, 17), (3, 18), (-2, 19))
ring(4, (20, -2), (28, -2), (26, 2), (23, 3), (20, 3)); ring(5, (21, -2), (27, -2), (25, 1), (23, 2), (21, 2)); ring(6, (22, -2), (25, -2), (24, 1), (22, 1))
# ---- a shoulder of rock in the trees across from the bothy
ring(1, (61, 88.5), (66, 84), (74, 82), (74, 94), (69, 93.6), (63, 92.5)); ring(2, (63, 89), (68, 85), (74, 83.4), (74, 92.6), (69, 92), (65, 91)); ring(3, (67, 89), (70, 86.4), (74, 85), (74, 91), (69, 90.4))
h.settle(); h.wet &= h.ht <= 3
# ---- the ridge and the mountain are bare rock, but for the snow the peak keeps
bare = (h.ht >= 4) & h.box(0, 45, 71, 75); bare |= h.ht >= 6; bare &= ~h.box(0, 0, 30, 30); h.rocky |= bare & (h.ht < 10); h.wild &= ~bare
h.flight(40, 69, 3, 3, 'slate')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the toll hut nobody keeps, at the foot of the stair with its back to the rock; the sledge that's been waiting since noon for somebody to come out of it
h.house('wb_hut', 36, 78); P(('fw_ban_e', 39, 72), ('fw_ban_i', 43, 72), ('fw_sled', 47, 77), ('hb_boxes', 49, 76), ('fw_drift1', 34, 79), ('fw_drift1', 36, 79), ('fw_drift1', 37, 79))
# ---- the bothy: under the wall, out of the wind
h.house('wb_short', 17, 81); P(('fw_smoke_w', 18, 75), ('fw_wood', 20, 81), ('fw_wood', 22, 81), ('fw_wood', 21, 80), ('fw_rack', 24, 82), ('fw_brazier', 13, 81))
# ---- the watch, on the shelf over the road
P(('wr_tent_bone', 28, 64), ('fw_brazier', 38, 67), ('pf_signpost', 39, 67), ('fw_brazier', 43, 67), ('wr_firering', 32, 67), ('pf_logbench', 33, 66), ('fw_wood', 26, 64), ('wr_rack', 36, 66))
h.tile('fw_pal_h', (28, 70), (29, 70), (30, 70), (31, 70), (33, 70), (34, 70), (35, 70), (36, 70))
# ---- the snow fences.  The top two held
h.tile('fw_pal_h', (57, 58), (58, 58), (59, 58), (60, 58), (54, 62), (55, 62), (56, 62), (57, 62), (49, 65), (50, 65), (55, 66), (56, 66))
P(('nt_log', 51, 67), ('x_boulder_slate', 53, 64), ('nt_log', 53, 69), ('fw_drift0', 52, 68), ('fw_drift1', 54, 68), ('fw_drift1', 51, 66))
# ---- and this is what came through the one that didn't: it took a slice out of the wood on its way down
P(('x_boulder_slate', 53, 75), ('fw_drift0', 55, 77), ('nt_log', 53, 78), ('fw_drift1', 56, 79), ('fw_drift2', 52, 80),
  ('nt_birch_h', 54, 85), ('nt_log', 57, 85), ('x_boulder_slate', 52, 85), ('nt_log', 53, 87), ('nt_log', 55, 86), ('x_boulder_slate', 57, 86), ('nt_log', 56, 88), ('fw_drift0', 55, 87), ('fw_drift1', 59, 86), ('fw_drift2', 52, 87))
for x, y in ((49, 80), (59, 81), (50, 84)): h.tree('x_dead_ash', x, y)
# ---- the head of the hollow: the fall that stopped, and the bell that hangs beside it
P(('fw_fall', 55, 13), ('pf_bellpost', 60, 15), ('x_boulder_slate', 52, 18), ('x_boulder_slate', 62, 23))
# ---- the tarn: holes in the ice, and a boat nobody will want till April
P(('fw_hole', 50, 30), ('fw_hole', 57, 33), ('fw_hole', 47, 34), ('fw_crack0', 54, 27), ('fw_crack1', 59, 30), ('fw_crack0', 51, 33), ('fw_crack1', 45, 35), ('fw_rack', 51, 39), ('fw_rack', 53, 38), ('fw_boat_over', 57, 38), ('fw_wood', 49, 40))
# ---- the bank from the old drove road.  The sledges come down it and don't go back up; one came down on its nose
P(('fw_sled', 20, 5), ('hb_boxes2', 21, 6), ('fw_drift1', 15, 4), ('fw_drift1', 20, 4), ('pf_g_tree4_ice', 8, 0), ('pf_g_tree2_ice', 23, 1))
for y in (0, 2): h.tile('lgs_w', (16, y)); h.tile('lgs_m', (17, y), (18, y)); h.tile('lgs_e', (19, y))
h.tile('fw_tracks0', (18, 0), (18, 1), (18, 2), (18, 3), (18, 4), (19, 5))
# ---- the snowmen, their hats off for the wind; and the way the children go to them
P(('fw_drift2', 21, 49), ('fw_drift0', 24, 49), ('fw_drift0', 22, 51), ('fw_sled', 25, 46), ('fw_drift2', 26, 52))
h.tile('fw_tracks1', (24, 43), (24, 44), (23, 45), (23, 46), (24, 47), (25, 48))
# ---- the arch, and the border either side of it
P(('wb_gate', 6, 36), ('fw_ban_e', 11, 35), ('fw_ban_i', 5, 35)); h.tile('fw_pal_v', (8, 33), (8, 34), (8, 35), (8, 41), (8, 42)); P(('fw_brazier', 21, 41), ('fw_brazier', 12, 41))
P(('pf_signpost', 34, 89), ('pf_roadstone', 30, 91), ('pf_signpost', 46, 43), ('fw_drift1', 45, 44), ('fw_drift1', 47, 44), ('x_boulder_slate', 38, 46), ('x_boulder_slate', 65, 40), ('x_boulder_slate', 44, 64), ('x_boulder_slate', 31, 63))
# ---- trees by hand
for x, y in ((39, 25), (17, 33), (28, 33), (64, 36), (14, 56), (30, 15), (44, 83), (28, 89), (40, 18), (62, 61), (29, 44), (31, 45), (32, 47), (29, 46), (35, 32), (46, 26), (22, 44), (18, 53), (38, 88), (59, 64), (51, 22), (62, 19)): h.tree('x_pine_snow', x, y)
# ---- who lives here
L = h.life
L('MAMOSWINE', 46, 77, 'sleeps', face='left', why='in harness in front of the sledge at the toll hut; lay down when nobody came out')
L('STOUTLAND', 19, 83, 'sleeps', face='left', why="the bothy keeper's, on the warm side of the woodpile")
L('HOUNDOOM', 32, 70, 'stands', face='down', why='the watch: looks down through the break in the stakes at whoever is on the stair')
L('HOUNDOUR', 31, 68, 'sleeps', face='right', why='her pup, as near the fire as it can get')
L('WEAVILE', 36, 60, 'stands', face='right', why='on the ledge over the gap, picking which sledge')
L('SNEASEL', 47, 54, 'stands', face='left', why='across the gap from the Weavile, waiting to be told')
L('GURDURR', 58, 64, 'walks', [(58, 64), (56, 64), (54, 64)], face='left', why='bringing a beam down for the broken fence')
L('TIMBURR', 53, 67, 'stands', face='left', why='at the break, waiting for the beam')
L('PILOSWINE', 55, 82, 'grazes', face='down', why='turning over what the slide brought down: roots, mostly')
L('SWINUB', 53, 82, 'grazes', face='right', why='hers, following the hole she makes'); L('SWINUB', 57, 83, 'stands', face='down', why='hers, with its nose stuck in the snow')
L('BEARTIC', 49, 31, 'stands', face='right', why='fishing: has not moved since morning'); L('CUBCHOO', 48, 29, 'stands', face='right', why='watching how it is done'); L('CUBCHOO', 53, 31, 'walks', [(53, 31), (58, 31)], face='left', why='tired of watching how it is done, and sliding')
L('BERGMITE', 53, 20, 'sleeps', why='huddled at the foot of the fall'); L('BERGMITE', 52, 20, 'sleeps', face='right', why='huddled at the foot of the fall'); L('BERGMITE', 53, 21, 'sleeps', face='left', why='huddled at the foot of the fall')
L('SAWSBUCK_3', 30, 24, 'stands', face='right', why='stands to windward of the young ones'); L('DEERLING_3', 27, 22, 'sleeps', face='right', why='in the lee of the wood'); L('DEERLING_3', 28, 21, 'sleeps', face='down', why='in the lee of the wood, up against the other one'); L('DEERLING_3', 27, 24, 'bolts', face='right', why='awake, and not sure about you')
L('DELIBIRD', 28, 39, 'walks', [(28, 39), (14, 38)], face='left', why='carrying something to Frostwick; it is always carrying something to Frostwick')
L('SNOM', 13, 34, 'sleeps', why='on the border, where nobody can say whose it is')
L('CORVIKNIGHT', 30, 55, 'flies', [(30, 55), (45, 52), (56, 50), (45, 60)], face='right', why='rides the wind that comes up the ridge')
# ---- the end of Frostwick's harbour comes in under the trees
si = shapes(inlet); h.raws += [(1, int(x), int(y), RC.vauto('rejuvenation', 'KristilineWatersFrozen', 0) + int(si[y, x])) for y, x in np.argwhere(inlet)]
# ---- the last of the packed snow: from here down feet have gone through to the road, and it's the same sand it is on the Rise
thin = Canvas(72, 96, '.'); thin.area('r', (30, 90), (31, 89), (32.4, 89), (32.4, 91), (34, 91), (34, 98), (30, 98)); thin = (thin.g == 'r') & (h.c == '_'); ts_ = shapes(thin); PACKED = RC.vauto('pf', 'Packed Snow', 0)
for y, x in np.argwhere(thin): h.raws += [(0, int(x), int(y), PACKED if y < 93 else 10395), (1, int(x), int(y), K.P1('cs_wet_%02d' % ts_[y, x]))]
for n, x, y in (('fw_drift0', 29, 93), ('fw_drift2', 37, 92), ('fw_drift0', 34, 95), ('gr_tuft1', 35, 90), ('gr_tuft2', 29, 90), ('gr_tuft0', 38, 94)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
