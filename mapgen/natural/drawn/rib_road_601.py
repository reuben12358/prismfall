"""The Rib Road (601).
What it is: something died here on its side, a hundred paces long, and when they built the road they didn't go round it.  They sawed a gap through every rib.
The big thing: the animal.  You can see all of it from above: its back down the west side of the valley, joint after joint, and the ribs reaching from it right across to the far wall, each one bent the same way.  You
walk down the inside.  The two biggest nearly meet over the road, and nobody would saw those.  One is gone, and the sand still has the shape of it: follow the dent and there's a stair where the end of it was.
Who lives here: whatever wants a roof, a wall or some shade, because it's got all three.  Durant in one of the joints, coming and going by a hole in the bone, and a Heatmor that's found the hole.  A Houndstone lying where
the head ought to be.  A nest of Combee in another, down at the tail.  Two Golett at the gate that nobody remembers putting there.  A Mandibuzz bringing up two on the shelf over the missing rib, and it's no good asking where she got the bones.
The small places: the joint with a door in it; the sawyers' room, where somebody is still cutting blocks off the animal and there's a Copperajah in harness to take them away; the caravan camped in the belly, out of the
wind; the dent, and the stair at the end of it; the bench on the lookout, the one place you can see it's an animal.
What grows inside it is gold and what grows outside is straw.  It's been feeding that ground for a very long time.  0 the floor, 2 the lookout, 3 the shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 120, '.')
# ---- the shade, on the south side of every rib
S = lambda w, *p: d.run('=', w, *p)
S(3, (41, 11), (44, 13), (46, 17)); S(3, (28, 21), (34.5, 19.6)); S(3, (41, 19.6), (44, 20.6), (47, 23)); S(3, (25, 45.5), (28.5, 44)); S(3, (35, 43.5), (41, 45), (45, 48)); S(3, (23, 60.5), (28, 59), (32, 59)); S(3, (39, 59.5), (45, 58.5), (51, 57), (56, 55))
S(3, (23, 72.5), (28, 71), (35, 71)); S(3, (41, 71.5), (44, 73.5), (46, 76)); S(3, (23, 86.5), (28, 85), (31, 84.6)); S(3, (37.5, 85), (42, 86.5), (45, 90), (47, 94)); S(3, (25, 98.5), (30.5, 98)); S(3, (37, 98.6), (42, 101), (45, 106)); S(3, (27, 110.5), (34, 109.6)); S(3, (41, 110.5), (43, 114))
# ---- and the dent where the ninth one was
S(2, (30, 30.6), (34, 30), (40, 30.4), (44, 33), (47, 37), (49.6, 42.6))
# ---- the road
R = lambda w, *p: d.run('_', w, *p)
R(4, (36, -3), (36, 6), (38, 13), (37.4, 19), (35.6, 27), (33, 36), (31.6, 42), (32, 49), (33, 53), (35, 57.6), (37, 63), (38, 70), (36, 78), (33.6, 85), (33, 93), (34, 98), (37.4, 107), (37.4, 112), (36, 117), (36, 123)); R(4, (-3, 50), (17, 50), (18, 51), (34, 51)); R(4, (36, 78), (75, 78))
# ---- what grows: on the north side of things, where the shade gets to in the afternoon
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (9, 31), (11, 31), (13, 36), (12, 45), (6, 46), (8, 40)); G('a', (13, 16), (17, 13), (17, 18), (13, 20), (11, 25), (10, 22)); G('g', (28, 22), (34, 21), (33, 26), (30, 28), (28, 25)); G('g', (40, 24), (46, 24), (50, 27), (48, 31), (46, 30), (42, 27)); G('g', (34, 35), (40, 33), (44, 36), (46, 40), (39, 40), (35, 40))
G('g', (39, 47), (43, 48), (48, 50), (50, 46), (53, 48), (51, 52), (44, 53), (38, 53)); G('a', (6, 57), (10, 59), (10, 66), (9, 71), (11, 77), (9, 79), (7, 70)); G('g', (25, 62), (30, 61), (32, 63), (32, 66), (27, 67), (24, 65)); G('g', (25, 75), (30, 73), (34, 73), (32, 77), (29, 81), (25, 81), (24, 77)); G('g', (58, 72), (66, 69), (69, 71), (67, 75), (56, 75))
G('g', (24, 87), (28, 86), (27, 90), (24, 91)); G('a', (10, 92), (14, 93), (17, 100), (19, 107), (14, 103), (10, 96)); G('a', (48, 83), (54, 81), (51, 87), (49, 93), (48, 98), (47, 90)); G('g', (26, 100), (32, 100), (34, 105), (28, 106)); G('a', (46, 108), (50, 105), (57, 106), (57, 110), (52, 111), (46, 112))
G('a', (57, 21), (68, 21), (69, 26), (64, 25), (60, 24), (54, 23)); G('a', (60, 33), (69, 31), (68, 37), (61, 38), (57, 38)); G('a', (55, 87), (59, 89), (61, 94), (60, 100), (57, 99), (58, 93))
COVER = d.text()
KEY = dict(a='tg_straw', g='tg_gold')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(72, 120, 56, rock('sand'), "0-119| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm'), ('patch', 'cs_wet_')], steps='bone', shade='e', hedge='dry', ground=DIRT)
# ---- the valley: each line of it cut by hand.  Where the lines part on the east there are two shelves
cut = lambda n, *p: h.raise_(n, ~(Canvas(72, 120, '.').area('#', *p)))
cut(1, (34, -2), (34, 2), (26, 3), (20, 6), (16, 10), (12, 14), (10, 21), (9, 28), (8, 36), (7, 42), (4, 47), (2, 48), (-2, 48), (-2, 52), (2, 52), (5, 53), (8, 56), (9, 62), (8, 70), (9, 79), (10, 87), (10, 94), (12, 101), (16, 108), (21, 114), (28, 117), (34, 118), (34, 122), (38, 122), (38, 118), (44, 116), (48, 113), (55, 113), (58, 110), (58, 104), (50, 104), (50, 99), (49, 93), (50, 87), (53, 83), (60, 81), (69, 81), (71, 80), (74, 80), (74, 76), (71, 76), (69, 74), (70, 69), (69, 62), (67, 56), (61, 53), (56, 51), (53, 47), (53, 42), (47, 42), (47, 38), (50, 33), (52, 28), (51, 21), (49, 14), (46, 8), (40, 4), (38, 2), (38, -2))
cut(2, (32, -2), (32, 0), (25, 1), (19, 5), (15, 9), (11, 13), (8, 20), (8, 28), (7, 36), (6, 41), (3, 45), (-2, 46), (-2, 54), (4, 54), (7, 57), (8, 62), (6, 70), (7, 79), (9, 88), (9, 95), (11, 102), (15, 109), (20, 115), (27, 118), (31, 120), (31, 122), (41, 122), (41, 119), (45, 117), (49, 114), (56, 114), (60, 110), (60, 103), (51, 103), (51, 99), (50, 93), (51, 88), (54, 84), (61, 82), (74, 82), (74, 74), (70, 73), (71, 69), (70, 61), (68, 55), (62, 52), (57, 50), (54, 46), (54, 41), (48, 41), (48, 38), (51, 33), (53, 28), (52, 20), (50, 13), (47, 7), (41, 3), (40, 0), (40, -2))
cut(3, (31, -2), (31, -1), (24, 0), (17, 4), (13, 8), (9, 12), (6, 19), (6, 28), (6, 36), (5, 40), (2, 44), (-2, 45), (-2, 55), (3, 55), (6, 58), (6, 62), (4, 70), (5, 80), (7, 89), (7, 96), (9, 103), (13, 110), (18, 116), (25, 120), (25, 122), (43, 122), (43, 120), (47, 118), (51, 116), (58, 115), (62, 111), (62, 103), (62, 97), (61, 91), (57, 87), (56, 85), (63, 83), (74, 83), (74, 73), (71, 72), (71, 60), (69, 54), (63, 51), (58, 49), (55, 45), (55, 40), (49, 40), (49, 38), (52, 33), (54, 28), (53, 19), (51, 12), (48, 6), (42, 2), (41, 0), (41, -2))
cut(4, (22, -2), (15, 3), (11, 7), (7, 11), (4, 18), (4, 28), (5, 36), (4, 39), (1, 43), (-2, 44), (-2, 56), (2, 56), (5, 59), (4, 63), (2, 70), (3, 81), (5, 90), (5, 97), (7, 104), (11, 111), (16, 117), (22, 122), (45, 122), (49, 119), (53, 118), (60, 116), (64, 112), (64, 97), (63, 90), (59, 86), (65, 84), (74, 84), (74, 72), (72, 71), (72, 59), (70, 53), (64, 50), (59, 47), (57, 42), (62, 40), (69, 38), (71, 32), (70, 22), (64, 19), (57, 19), (54, 17), (52, 11), (49, 5), (43, 1), (42, -2))
cut(5, (19, -2), (13, 2), (9, 6), (4, 10), (2, 17), (2, 28), (3, 36), (2, 38), (-2, 42), (-2, 57), (2, 58), (2, 64), (-1, 70), (1, 82), (3, 91), (3, 98), (5, 105), (9, 112), (14, 118), (18, 122), (48, 122), (51, 120), (55, 119), (61, 118), (66, 113), (66, 97), (66, 89), (68, 85), (74, 85), (74, 52), (66, 49), (61, 46), (61, 43), (70, 40), (74, 32), (74, 20), (65, 17), (58, 17), (55, 14), (54, 10), (51, 4), (45, 0), (44, -2))
cut(6, (14, -2), (10, 1), (6, 5), (1, 8), (-2, 16), (-2, 122), (54, 122), (63, 120), (69, 114), (69, 97), (69, 90), (74, 87), (74, 14), (66, 14), (60, 14), (57, 11), (54, 3), (48, -2))
BONE = np.zeros((120, 72), bool)
def bone(n, *p, w=0):
    """solid bone: an outline, or a stroke w wide"""
    c = Canvas(72, 120, '.'); m = c.run('#', w, *p) if w else c.area('#', *p); m &= h.ht < n; BONE[:] |= m; h.raise_(n, m)
# ---- its back: every joint a block with a blade standing out behind it, and no two the same
def _(*a): [bone(n + 1, *q) for n, q in enumerate(a)]
_([(25, 6), (27, 3), (31, 3), (33, 6), (32, 10), (27, 10)], [(26, 6), (28, 4), (30, 4), (32, 6), (31, 9), (28, 9)])
_([(22, 13), (25, 10.6), (29, 11), (30, 14), (28, 17), (23, 17)], [(24, 13), (26, 11.6), (28, 12), (29, 14), (27, 16), (24, 16)]); bone(1, (23, 13), (18, 11), (17, 13), (22, 15.4))
_([(20, 21), (22, 18), (26, 18), (28, 21), (27, 25), (21, 25)], [(21, 21), (23, 19), (25, 19), (27, 21), (26, 24), (22, 24)]); bone(1, (21, 20.6), (15, 19.6), (14, 22), (21, 23.4))
_([(19, 29), (20, 26), (25, 26), (27, 29), (26, 33), (20, 33)], [(20, 29), (21, 27), (24, 27), (26, 29), (25, 32), (21, 32)]); bone(1, (20, 28.6), (13, 28), (12, 30), (20, 31.4))
_([(17, 38), (19, 34), (24, 34), (26, 37), (25, 41), (18, 41)], [(18, 38), (20, 35), (23, 35), (25, 37), (24, 40), (19, 40)]); bone(1, (18, 36.6), (12, 37), (11, 39.4), (18, 39.6))
_([(17, 45), (18, 42), (23, 42), (25, 45), (24, 47.6), (18, 47.6)], [(18, 45), (19, 43), (22, 43), (24, 45), (23, 46.6), (19, 46.6)])
_([(16, 56), (18, 53), (23, 53), (25, 56), (24, 60), (17, 60)], [(17, 56), (19, 54), (22, 54), (24, 56), (23, 59), (18, 59)]); bone(1, (17, 55), (13, 55), (12, 57), (17, 57.6))
_([(15, 65), (17, 61), (22, 61), (24, 64), (23, 68), (16, 68)], [(16, 65), (18, 62), (21, 62), (23, 64), (22, 67), (17, 67)]); bone(1, (16, 63.6), (11, 64), (11, 66), (16, 66.4))
_([(15, 73), (17, 69), (22, 69), (24, 72), (23, 76), (16, 76)], [(16, 73), (18, 70), (21, 70), (23, 72), (22, 75), (17, 75)]); bone(1, (16, 72), (11, 73), (11, 75), (16, 74.6))
_([(15, 81), (17, 77), (22, 77), (24, 80), (23, 84), (16, 84)], [(16, 81), (18, 78), (21, 78), (23, 80), (22, 83), (17, 83)]); bone(1, (16, 80), (12, 81.6), (12, 83.4), (16, 82.6))
_([(16, 89), (18, 85), (23, 85), (25, 88), (24, 92), (18, 92)], [(17, 89), (19, 86), (22, 86), (24, 88), (23, 91), (19, 91)])
_([(16, 97), (18, 93), (22, 93), (23, 96), (23, 100), (18, 100)], [(17, 97), (19, 94), (21, 94), (22, 96), (22, 99), (19, 99)])
_([(18, 104), (20, 101), (25, 101), (26, 104), (26, 107), (21, 107)], [(20, 104), (21, 102), (24, 102), (25, 104), (25, 106), (21, 106)]); _([(22, 111), (24, 108), (28, 108), (30, 111), (29, 114), (25, 114)], [(24, 111), (25, 109), (27, 109), (29, 111), (28, 113), (25, 113)])
# ---- its ribs.  Sawn off clean either side of the road
rib = lambda *p, w=3: bone(1, *p, w=w)
rib((41, 8.6), (44, 10.6), (46, 14)); rib((46, 13), (47, 17), w=2)
rib((27, 19), (30, 17.6), (34, 17.4)); rib((41, 17.4), (44, 18.4), (47, 21)); rib((47, 20.5), (48.4, 24), w=2)
rib((26, 31), (28, 30.4))
rib((24, 43.4), (27, 41.6), (28, 41.4)); rib((35, 41.4), (41, 42.4), (44.4, 45)); rib((44.4, 45), (46.4, 49), w=2)
rib((23, 57.4), (28, 55), (31, 55.4), w=5); rib((31.4, 55.6), (33, 57), w=2); bone(2, (23, 57.4), (28, 55), (30.6, 55.4), w=3); rib((42, 56), (46, 55), (51, 53.4), w=5); rib((39.6, 57.4), (41.6, 56.6), w=2); bone(2, (42.4, 56), (46, 55), (51, 53.4), w=3)
rib((23, 70), (28, 68.6), (34.6, 68.4)); rib((41.6, 68.6), (44, 70.4), (46, 73)); rib((46, 73), (47, 75), w=2)
rib((23, 84), (28, 82.4), (30.4, 82)); rib((37.6, 82.4), (42, 84), (45, 87.5)); rib((45, 87.5), (47, 92), w=2)
rib((24, 96), (28, 95.4), (30, 95.4)); rib((37.6, 96), (42, 98.4), (44.4, 102)); rib((44.4, 102), (45, 105), w=2)
rib((28, 108), (31, 107), (34, 107)); rib((41.4, 109.6), (43, 111.4)); rib((43, 111.4), (43.4, 113.6), w=2)
bone(1, (38, 87), (40, 87), (40, 89), (38, 89)); bone(1, (41, 88), (43, 88), (43, 90), (41, 90)); bone(1, (41, 91), (43, 91), (43, 93), (41, 93))          # three blocks, cut and squared and waiting for the cart
h.settle(); h.ridges = True; h.rocky |= BONE | (h.ht >= 5)
for _s, m in h.roads: m &= h.ht == 0
h.flight(49, 39, 3, 3, 'sand'); h.flight(53, 102, 3, 2, 'sand')
h.mouth(24, 32); h.mouth(24, 31); h.mouth(27, 113); h.mouth(27, 112)
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; F, B = rock('sand'), rock('bone')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- signs, and the socket
P(('pf_signpost', 32, 58), ('pf_signpost', 31, 115), ('pf_roadstone', 55, 34))
# ---- the dent, and what's left in it
rubble(B, (30, 31, 0), (41, 31, 1), (45, 34, 0), (47, 38, 1), (53, 36, 0), (57, 35, 1)); h.tile('wr_bones0', (43, 32)); h.tile('wr_bones1', (48, 40))
# ---- the end of the big one, where it goes into the wall
P(('x_boulder_sandstone', 54, 50), ('x_boulder_sandstone', 53, 52)); rubble(F, (55, 53, 0), (58, 53, 1))
# ---- the caravan, in the belly
P(('wr_wartent', 57, 63), ('wr_tent_r', 64, 64), ('wr_tent_w', 53, 65), ('sh_campfire', 57, 69), ('pf_wagon', 48, 65), ('wr_supply', 64, 69), ('hb_barrel2', 62, 65), ('hb_barrel2', 63, 66), ('hb_rugline2', 48, 71), ('wr_sacks', 51, 66), ('pf_lantern', 56, 65), ('hb_boxes', 45, 61))
# ---- the sawyers' room
P(('wr_bonecart', 38, 92), ('cv_tools', 37, 90), ('hb_rope', 39, 90)); rubble(B, (40, 91, 0), (44, 88, 1))
# ---- the nest
h.tile('cv_nest', (62, 27)); h.tile('wr_bones0', (61, 28), (63, 26)); h.tile('wr_bones1', (60, 26), (63, 28)); cone(F, (66, 22)); rubble(F, (68, 30, 0), (59, 22, 1))
# ---- the lookout
P(('pf_logbench', 53, 94), ('x_boulder_sandstone', 59, 88), ('x_boulder_sandstone', 55, 83), ('x_boulder_sandstone', 60, 103)); rubble(F, (54, 90, 0), (52, 99, 1))
# ---- odd stones that came down off the wall, and the few trees that have found something to drink
P(('x_boulder_sandstone', 12, 22), ('x_boulder_sandstone', 8, 43), ('x_boulder_sandstone', 48, 28), ('x_boulder_sandstone', 48, 110), ('x_boulder_sandstone', 13, 97), ('x_boulder_sandstone', 66, 56)); rubble(F, (11, 41, 0), (9, 68, 1), (14, 106, 0), (47, 9, 1), (45, 8, 0), (20, 9, 1), (66, 73, 1))
for n, x, y in (('x_tree_dry', 9, 38), ('x_pine_dry', 11, 34), ('x_tree_dry', 20, 8), ('x_tree_dry', 9, 75), ('x_pine_dry', 12, 98), ('x_tree_dry', 15, 105), ('x_tree_dry', 66, 35), ('x_pine_dry', 63, 37), ('x_tree_dry', 54, 108), ('x_tree_dry', 66, 73), ('x_pine_dry', 57, 97), ('x_tree_dry', 49, 88)): h.tree(n, x, y - 1)
# ---------------- who lives here
L = h.life
L('HOUNDSTONE', 32, 12, 'sleeps', face='left', why="lies where the head ought to be.  It isn't here, and nobody's found it, and the dog won't say")
L('GREAVARD', 33, 15, 'stands', face='right', why='sits by the road with its light on and gets up for everybody who goes past, in case')
L('DURANT', 24, 33, 'walks', path=[(28, 33), (29, 36)], why='out of the hole in the bone and off to the grass')
L('DURANT', 27, 33, 'walks', path=[(29, 34), (29, 38)], why='the one in front of it, or behind, they never sort it out')
L('DURANT', 28, 37, 'walks', path=[(28, 34), (25, 33)], face='up', why='on the way home with something')
L('HEATMOR', 26, 36, 'stands', face='up', why='found the door on Monday.  Has been sitting outside it since with its mouth open')
L('MANDIBUZZ', 64, 25, 'stands', face='down', why='stands over the nest and watches the stair')
L('VULLABY', 62, 26, 'stands', face='down', why='trying on a bone')
L('VULLABY', 61, 27, 'stands', face='right', why='wants that bone')
L('SIGILYPH', 28, 20, 'flies', path=[(23, 36), (20, 56), (19, 76), (21, 96), (28, 112), (44, 100), (47, 76), (46, 44), (44, 20)], why='goes all the way round the animal once a day, at the same time, and has since before there was a road')
L('GOLETT', 33, 60, 'stands', face='down', why='one side of the gate')
L('GOLETT', 40, 60, 'stands', face='down', why="the other side.  They've never been seen to move and there are tracks")
L('COPPERAJAH', 37, 93, 'stands', face='left', why='in harness, waiting to be told the cart is full')
L('CUFANT', 42, 94, 'stands', face='up', why='too small for the harness.  Leans on a block to help, and the block has not noticed')
L('MUDBRAY', 46, 67, 'stands', face='up', why='unhitched, and eating what the wagon had in it')
L('MUDBRAY', 49, 68, 'sleeps', face='right', why='already eaten')
L('FLAAFFY', 62, 71, 'stands', face='left', why='lights the camp at night, and knows it, and has the best place at the fire')
L('MEOWTH', 54, 71, 'stands', face='right', why='came with the last caravan and will leave with the next one that has fish')
L('SANDACONDA', 12, 62, 'sleeps', why='wound up between two of the blades, on the side the sun goes to last')
L('SILICOBRA', 13, 70, 'stands', face='up', why='being shown how')
L('SANDSHREW', 55, 98, 'bolts', face='down', why='digs under the bench when nobody is sitting on it')
L('SANDSHREW', 51, 108, 'bolts', face='right', why='lives under the stair')
L('VESPIQUEN', 27, 115, 'stands', face='down', why="there's a nest in the last joint but one.  Out of the strong came something sweet")
L('COMBEE', 28, 114, 'flies', path=[(31, 105), (28, 102), (26, 105)], face='up', why='to the gold grass and back.  There is always something in flower in there')
L('COMBEE', 26, 114, 'flies', path=[(33, 102), (30, 99), (25, 103)], face='up', why='same way, a bit behind')
L('COMBEE', 30, 103, 'flies', path=[(32, 101), (27, 112), (28, 114)], face='down', why='on the way home, full')
L('KECLEON', 60, 67, 'stands', face='down', why='keeps a shop at the front of the red tent, and is quite sure nobody can see it')
L('SKORUPI', 46, 29, 'bolts', why='lives where the rib was, because the sand is still loose')
L('NACLSTACK', 12, 91, 'stands', face='right', why='sweats salt when the sun is on it, and the sun is on it')
L('NACLI', 11, 93, 'stands', face='right', why='trying to')
L('MUDBRAY', 13, 92, 'stands', face='left', why='got loose from the camp the night before last and has found something to lick')
L('KLAWF', 48, 97, 'stands', face='up', why='waits under the end of the rib for whatever runs along it and drops off')
if not hasattr(h, 'plain'):
    h.plain = h.paint; _sa, _bo = rock('sand')['rock']['nw'], rock('bone')['rock']['nw']
    def paint():
        """bone is bone and the valley is sandstone: the same pieces off the other sheet wherever the animal is"""
        o = h.plain()
        for z in range(3): m = BONE & (o[z] >= _sa) & (o[z] < _sa + 48); o[z][m] += _bo - _sa
        return o
    h.paint = paint
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
