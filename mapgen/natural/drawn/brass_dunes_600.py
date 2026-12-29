"""The Brass Dunes (600).
What it is: there's a whole train inside that dune.  You can see the front of it on one side and the dining car on the other.
The big thing: the dunes themselves, eight of them, lying the way the wind built them: every one runs from the south-west to the north-east with its long back to the wind and its steep side in shadow.
The Great Dune is the one that walked over the line.  You go round its horn, because that's the only way anything has ever got past it.
Who lives here: things that carry, at the water, with their knees folded.  Things that wait in a shadow, and there's only so much shadow, so they fight about it.  Trapinch, each at the bottom of its own hole.
A Hippowdon that is mostly a dune.  An Orthworm at the far end of the viaduct, which is where the last quarter of a mile of rail went.  Drifloon going over in a line, because the wind only goes one way.
The small places: the train and the ganger who won't leave it; the viaduct on the other side, every bay a bit less finished than the one before, till it's a stick in the sand; the water and the caravan; the
survey post on the mesa, whose instruments all still work and tell nobody; the cart in the south-west that took the short cut; the place the wind uncovered.
0 the hollows between the dunes, up to 5 the crest of the Great Dune."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(130, 72, '.')
S = lambda *p: d.area('_', *p)
# ---- the shadow every dune throws, down its steep side and out across the hollow
S((-2, 30), (12, 30), (16, 27), (20, 22), (31, 21), (36, 16), (41, 12), (46, 7), (49, 2), (51, 4), (49, 9), (43, 15), (38, 19), (34, 24), (23, 24.4), (19, 29), (14, 33.4), (-2, 33.4))
S((75, 40), (76, 37), (77, 32), (80, 29), (84, 25), (89, 19), (91, 20), (90, 24), (86, 29), (82, 33), (79, 36), (77, 39.6))
S((8, 63), (14, 57), (20, 50), (26, 47), (33, 45), (38, 42), (41, 42), (39, 45), (34, 47.4), (28, 50), (22, 54), (16, 60), (11, 65))
S((66, 72), (71, 66), (76, 60), (80, 54), (83, 48), (85, 43), (86, 45), (86, 50), (83, 57), (79, 62), (74, 68), (71, 72))
S((94, 59), (96, 52), (99, 49), (107, 47), (113, 50), (113, 52), (108, 51), (101, 52), (98, 55), (97, 60)); S((106, 29), (112, 27), (118, 22), (125, 18), (131, 14), (131, 17), (125, 21), (119, 26), (113, 31), (108, 32)); S((58, 11), (65, 8), (72, 2), (74, 2), (68, 9), (60, 13)); S((29, 39), (34, 35), (40, 31), (46, 27), (49, 25), (50, 27), (46, 31), (41, 34), (35, 38), (30, 41.4)); S((52, 19), (56, 16), (59, 13), (61, 14), (57, 19), (53, 22)); S((110, 40), (113, 38), (117, 35), (118, 37), (114, 40.4))
# ---- the Brass Road.  Whoever paved it paved it straight.  It goes into the Great Dune beside the train and comes out on the other side, and nobody has walked that bit in thirty years
P_ = lambda *p: d.area('=', *p)
P_((-2, 34), (6, 34), (7, 35), (31, 35), (31, 38), (6, 38), (5, 37), (-2, 37)); P_((32, 36), (104, 36), (106, 35), (132, 35), (132, 38), (106, 38), (104, 39), (32, 39)); P_((52, -2), (56, -2), (56, 37), (52, 37)); P_((98, 52), (107, 52), (107, 55), (104, 55), (104, 57), (99, 57), (98, 55))
# ---- Trapinch holes
S((101, 29), (104, 29), (104, 32), (101, 32)); S((105, 31.6), (108, 31.6), (108, 34.4), (105, 34.4)); S((110, 30), (113, 30), (113, 33), (110, 33))
# ---- the water, lying along the hollow like everything else here, and the only green for a day either way
d.area('~', (44, 54), (47, 50.4), (52, 48.4), (58, 47), (61, 47), (60, 50), (55, 53.6), (50, 56), (46, 56), (44, 55.6))
G = lambda k, *p: d.area(k, *p, off='~=')
G('l', (41, 52), (45, 48), (47, 48), (45, 53), (43, 57), (40, 56)); G('l', (54, 45), (61, 44), (64, 46), (62, 50), (57, 54), (53, 57), (51, 58), (52, 55), (58, 51), (60, 47), (55, 47)); G('l', (41, 58), (46, 57), (47, 59), (43, 60.4))
G('a', (59, 24), (64, 18), (69, 14), (71, 16), (70, 21), (66, 26), (61, 28)); G('a', (57, 13), (63, 12), (60, 17), (57, 19)); G('a', (4, 40), (12, 41), (22, 40.4), (17, 43), (10, 46), (7, 47), (5, 44)); G('a', (22, 28), (28, 25), (33, 25), (31, 28), (25, 31), (21, 31)); G('a', (19, 63), (24, 58), (30, 58), (33, 61), (28, 65), (20, 65))
G('a', (85, 63), (90, 60), (97, 61), (106, 60.6), (103, 64), (95, 64), (90, 65), (86, 67), (83, 67)); G('a', (91, 24), (96, 23), (97, 26), (92, 30), (89, 29)); G('a', (113, 29.6), (119, 26), (124, 22), (126, 21), (124, 26), (122, 30), (117, 32)); G('a', (62, 38), (67, 38), (69, 41), (65, 41)); G('a', (87, 41), (94, 41), (99, 42.4), (95, 45), (91, 47), (88, 45)); G('a', (107, 53), (113, 53), (110, 57), (105, 60), (104, 56))
G('a', (37, 21), (41, 16), (45, 11), (49, 8), (50, 11), (46, 17), (42, 20), (39, 22))
COVER = d.text()
KEY = dict(a='tg_straw', l='tg_lime')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 72, 56, rock('sand'), "0-71| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('patch', 'cs_wet_'), ('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
sand = lambda n, *p: h.raise_(n, Canvas(130, 72, '.').area('#', *p))
# ---- the Great Dune: its long back to the north-west, its steep side to the south-east, one horn across the line
sand(1, (73, 41), (70, 39), (68, 35), (68, 31), (70, 26), (72, 21), (74, 16), (78, 11), (84, 5), (90, 0), (92, -2), (104, -2), (100, 4), (95, 9), (91, 11), (90, 17), (87, 22), (83, 27), (79, 29.6), (76, 32), (76, 37), (75, 40))
sand(2, (72, 38), (70, 34), (70, 30), (73, 25), (75, 20), (77, 15), (81, 10), (87, 4), (93, -2), (103, -2), (99, 3), (94, 8), (90, 10), (89, 16), (86, 21), (82, 26), (78, 29), (75, 32), (75, 36), (74, 38))
sand(3, (72, 34), (73, 30), (75, 25), (78, 20), (80, 15), (84, 9), (90, 3), (95, -2), (102, -2), (98, 2), (93, 7), (89, 9), (88, 15), (85, 20), (81, 25), (77, 28), (74, 32))
sand(4, (77, 27), (79, 23), (81, 18), (83, 14), (87, 8), (93, 2), (97, -2), (101, -2), (97, 1), (92, 6), (88, 8), (87, 14), (84, 19), (80, 24))
sand(5, (82, 20), (84, 15), (86, 11), (90, 6), (95, 1), (98, -2), (100, -2), (96, 0), (91, 5), (87, 8), (86, 13), (83, 18))
# ---- the north-west: the tunnel comes out of the steep side of this one
sand(1, (-2, 31), (5, 31), (9, 31), (13, 31), (17, 28), (20, 24), (21, 21), (28, 21), (32, 21), (36, 16), (41, 12), (46, 7), (50, 1), (50, -2), (30, -2), (24, 3), (16, 8), (8, 12), (2, 15), (-2, 16))
sand(2, (-2, 30), (5, 30), (9, 30), (12, 30), (16, 27), (19, 23), (20, 20), (28, 20), (31, 20), (35, 15), (40, 11), (45, 6), (49, 0), (49, -2), (33, -2), (27, 4), (19, 10), (10, 15), (4, 18), (-2, 20))
sand(3, (-2, 29), (5, 29), (9, 29), (12, 28), (15, 25), (18, 21), (20, 19), (30, 19), (34, 14), (39, 10), (44, 5), (47, -1), (47, -2), (37, -2), (30, 5), (21, 12), (13, 17), (5, 22), (-2, 24))
sand(4, (3, 28), (8, 28), (11, 27), (14, 24), (17, 20), (20, 18), (29, 18), (33, 13), (38, 9), (43, 4), (45, -2), (41, -2), (33, 6), (24, 13), (16, 18), (9, 23), (3, 26))
sand(1, (-2, 8), (5, 6), (12, 2), (17, -2), (-2, -2)); sand(2, (-2, 5), (4, 3), (10, -2), (-2, -2))
# ---- low sand across the ends of the hollows, where one dune runs into the next
sand(1, (68, -2), (92, -2), (88, 1), (83, 4), (79, 8), (76, 8), (74, 5), (71, 5)); sand(1, (-2, 68), (6, 67), (11, 69), (16, 67), (14, 74), (-2, 74)); sand(1, (67, 70), (72, 68), (79, 69), (87, 66), (90, 70), (87, 74), (65, 74)); sand(1, (-2, 38), (1, 38), (3, 42), (5, 45), (10, 47.6), (6, 50), (-2, 55)); sand(2, (-2, 42), (0, 42), (3, 47), (1, 53), (-2, 55)); sand(1, (-2, 34), (2, 34), (4, 30), (-2, 28)); sand(2, (-2, 33), (1, 33), (3, 29), (-2, 28))
sand(1, (50, -2), (52, -2), (52, 1), (50, 5), (47, 5)); sand(1, (56, -2), (62, -2), (60, 6), (58, 4), (56, 2))
sand(1, (127, 35), (123.6, 31), (124.6, 25), (126, 20), (128, 14), (131, 13), (131, 35)); sand(2, (128, 33), (125.6, 30), (127, 25), (131, 20), (131, 33)); sand(3, (129, 31), (128, 28), (131, 24), (131, 32)); sand(1, (118, 41), (125, 38), (131, 38), (131, 43), (120, 43))
# ---- three little ones that have the road this year
sand(1, (25, 39), (27, 36), (31, 32), (35, 29), (40, 25), (46, 23), (50, 23), (48, 26), (44, 29), (39, 32), (34, 36), (30, 39), (27, 40.4)); sand(2, (28, 37), (32, 33), (36, 30), (41, 26.4), (48, 24.4), (45, 27), (40, 30), (35, 33.6), (30, 37.6))
sand(1, (49, 19), (50, 15), (53, 12), (58, 10), (60, 11), (59, 14), (56, 17), (52, 20)); sand(2, (51, 17), (52, 14.4), (55, 12.6), (58, 12), (57, 14.4), (54, 17), (52, 18))
sand(1, (107, 39), (109, 35.5), (112, 33.6), (116, 33), (117.4, 34), (116, 36.5), (113, 38.6), (109, 40.4)); sand(2, (109, 38), (110.6, 36), (113, 34.6), (116, 34.4), (114, 36.6), (111, 38.6))
# ---- the south-west
sand(1, (8, 64), (14, 58), (20, 51), (26, 48), (33, 46), (38, 43), (41, 41), (34, 40.6), (24, 43), (14, 46), (6, 49), (-2, 53), (-2, 74), (4, 70))
sand(2, (7, 63), (13, 57), (19, 50), (25, 47), (32, 45), (37, 42), (34, 42), (25, 45), (16, 49), (8, 52), (-2, 57), (-2, 72), (3, 69))
sand(3, (6, 62), (12, 56), (18, 49), (24, 46), (28, 46), (18, 51), (10, 56), (-2, 62), (-2, 70), (2, 68))
# ---- the south
sand(1, (8, 74), (14, 67), (22, 65), (30, 66), (38, 65), (46, 62), (54, 61), (58, 64), (56, 74)); sand(2, (13, 74), (19, 69), (30, 69), (39, 68), (47, 65), (54, 63), (56, 66), (54, 74)); sand(3, (20, 74), (31, 72), (40, 71), (48, 68), (53, 65), (54, 68), (52, 74))
# ---- between the water and the bones
sand(1, (57, 70), (62, 59), (66, 53), (70, 48), (76, 44), (82, 42), (85, 44), (83, 49), (80, 55), (76, 61), (71, 67), (67, 74), (56, 74)); sand(2, (60, 70), (64, 61), (68, 55), (73, 49), (79, 45), (83, 44), (82, 48), (79, 54), (75, 60), (70, 66), (65, 74), (59, 74)); sand(3, (63, 70), (67, 62), (71, 56), (76, 50), (81, 46), (81, 48), (78, 53), (74, 59), (69, 65), (63, 74))
# ---- the south-east, two of them, with the hollow between that the wind has been digging in
sand(1, (92, 58), (92, 51), (97, 46), (104, 43), (112, 41), (122, 40), (131, 39), (131, 48), (122, 50), (113, 51), (107, 48), (99, 50), (96, 53), (95, 59)); sand(2, (93, 56), (94, 52), (99, 48), (106, 45), (114, 43), (123, 42), (131, 41), (131, 47), (122, 49), (113, 50), (107, 47), (98, 49), (95, 52), (94, 57)); sand(3, (108, 46), (116, 44.6), (124, 44), (131, 43), (131, 46), (122, 48), (113, 49))
sand(1, (82, 74), (88, 66), (95, 65), (104, 64), (109, 59), (112, 52), (120, 50), (131, 48), (131, 74)); sand(2, (88, 74), (93, 69), (105, 67), (111, 61), (115, 55), (131, 52), (131, 74)); sand(3, (96, 74), (106, 70), (114, 63), (119, 58), (131, 56), (131, 74)); sand(4, (110, 74), (118, 65), (124, 61), (131, 60), (131, 74))
# ---- the north-east
sand(1, (105, 27), (107, 21), (111, 13), (117, 7), (125, 1), (128, -2), (131, -2), (131, 15), (125, 19), (118, 24), (112, 29), (107, 30)); sand(2, (108, 27), (109, 21), (114, 14), (120, 8), (128, 2), (131, 1), (131, 14), (124, 18), (117, 23), (111, 28)); sand(3, (111, 25), (113, 20), (117, 15), (123, 10), (131, 5), (131, 13), (123, 17), (116, 22)); sand(4, (116, 20), (121, 15), (131, 9), (131, 12), (122, 16))
sand(1, (102, 7), (110, 2), (114, -2), (106, -2)); sand(1, (60, 11), (66, 8), (72, 3), (76, -2), (60, -2), (58, 4)); sand(2, (62, 8), (68, 4), (72, -2), (63, -2), (61, 4))
# ---- the mesa: the one thing here that isn't sand.  The Great Dune leans on it
sand(1, (88, 12), (93, 10), (101, 9), (107, 11), (108, 17), (105, 21.9), (95, 21.9), (90, 19)); sand(2, (94, 13), (97, 11), (102, 10), (106, 12), (107, 17), (104.4, 20.9), (96, 20.9), (94, 18)); sand(3, (95, 14), (98, 12), (102, 11), (105, 13), (106, 17), (103.4, 19.9), (97, 19.9), (95, 17)); sand(4, (96, 14), (99, 13), (102, 12), (104, 14), (105, 17), (102.4, 18.9), (98, 18.9), (96, 17))
h.settle(); h.ridges = True
for _, m in h.roads: m &= h.ht == 0          # what's under a dune is under a dune
h.rocky |= (h.ht >= 2) & h.box(94, 9, 108, 22)
h.flight(98, 18, 3, 4, 'sand')
# ---- the wind's own marks, on the long backs and never on the steep sides
rip = lambda *r: [h.tile('wr_ripple%d' % ((x + y) % 3), (x, y)) for y, x0, x1 in r for x in range(x0, x1)]
rip((17, 77, 80), (18, 76, 79), (22, 73, 77), (23, 74, 76), (28, 71, 73), (12, 82, 86), (13, 81, 84), (7, 85, 89), (8, 88, 90), (3, 91, 95), (2, 93, 97), (24, 78, 81), (16, 82, 84), (32, 69, 71), (33, 72, 74))
rip((13, 6, 12), (14, 8, 14), (18, 4, 9), (19, 2, 6), (22, 7, 13), (23, 9, 12), (9, 17, 23), (10, 19, 22), (15, 17, 22), (14, 20, 25), (4, 29, 34), (5, 31, 36), (9, 29, 34), (1, 37, 42), (2, 38, 41), (26, 2, 6), (27, 4, 9), (13, 29, 33), (4, 0, 3), (9, 0, 3))
rip((51, 1, 5), (50, 5, 11), (55, 2, 6), (54, 6, 11), (47, 15, 21), (48, 13, 17), (45, 21, 27), (44, 28, 33), (60, 1, 5), (59, 3, 6), (66, 0, 3))
rip((68, 16, 22), (67, 20, 27), (67, 32, 38), (68, 33, 36), (71, 24, 30), (64, 45, 50), (66, 50, 53), (70, 44, 48))
rip((56, 67, 70), (57, 66, 68), (51, 71, 75), (52, 73, 75), (61, 66, 67), (62, 65, 67), (47, 76, 80), (67, 61, 64), (68, 60, 63))
rip((44, 104, 110), (45, 100, 104), (42, 113, 119), (41, 121, 128), (43, 124, 129), (54, 92, 94), (47, 98, 102), (66, 95, 102), (67, 97, 101), (69, 104, 109), (62, 112, 116), (63, 110, 114), (57, 119, 124), (56, 121, 127), (60, 121, 125), (65, 122, 128), (66, 120, 125), (52, 121, 126))
rip((15, 113, 116), (16, 111, 114), (22, 110, 112), (10, 119, 123), (11, 117, 121), (4, 126, 130), (5, 124, 128), (15, 120, 124), (9, 126, 130), (24, 107, 109), (10, 95, 99), (3, 63, 66), (4, 62, 64), (8, 60, 61))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; P1 = K.P1; F = rock('sand')
cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(F['big'])]; rubble = lambda *at: [h.tile(F['heap'][k], (x, y)) for x, y, k in at]
# ---- the line: in beside the road, over the level, and into the front of the dune.  The sand has it in three places
H, V, NE, NW, SE, SW = 'cv_rail_h', 'cv_rail_v', 'cv_rail_ne', 'cv_rail_nw', 'cv_rail_se', 'cv_rail_sw'
h.tile(H, *[(x, 37) for x in (0, 1, 2, 3)]); h.tile(SW, (4, 37), (5, 38)); h.tile(NE, (4, 38), (5, 39)); h.tile(H, *[(x, 39) for x in (6, 7, 8, 9, 10, 11, 12, 13, 18, 19, 20, 21, 22, 23, 24, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42)])
h.tile(NW, (43, 39), (44, 38), (45, 37), (46, 36), (47, 35), (48, 34)); h.tile(SE, (43, 38), (44, 37), (45, 36), (46, 35), (47, 34), (48, 33)); h.tile(H, *[(x, 33) for x in (49, 50, 51, 52, 53, 54, 57, 58, 59, 60, 61, 62, 63, 64)])
# ---- the train: Progress, and the dining car.  What's between them is anybody's guess
T = K.STAMPS['lm_tram']; cut = lambda a, b: dict(T, w=b - a, layers=[[r[a:b] for r in l] for l in T['layers']]); K.STAMPS['du_head'], K.STAMPS['du_tail'] = cut(0, 4), cut(1, 5)
P(('du_head', 65, 32), ('du_tail', 75, 32)); UNDER = [(68, 32), (68, 33), (75, 32), (75, 33)]
# ---- the viaduct.  They were going to go over the sand instead.  Two bays with rails on, then the frames, then a post
h.planks(81, 32, 86, 34); h.raws += [(1, x, 33, P1(H)) for x in range(81, 87)] + [(2, x, 35, P1('pr_leg1')) for x in range(81, 87)] + [(2, x, 31, P1('pr_beam1')) for x in range(81, 87)]; h.tile(H, (79, 33), (80, 33))
P(('cv_frame', 88, 33), ('cv_frame', 92, 33), ('cv_post', 96, 34), ('hb_crane', 88, 27), ('hb_plank', 92, 30), ('hb_plank', 92, 31), ('hb_plank', 91, 29))
# ---- the ganger's camp
P(('wr_tent_w', 59, 28), ('cv_tools', 64, 35), ('hb_barrel2', 62, 29), ('wr_sacks', 58, 31)); cone((65, 35), (66, 30)); rubble((64, 31, 0), (67, 35, 1))
# ---- the flags.  The road moves; the flags are moved after it
P(('pf_sigpole', 22, 39), ('pf_sigpole', 34, 40), ('pf_sigpole', 60, 8), ('pf_sigpole', 57, 20), ('pf_sigpole', 66, 38), ('pf_sigpole', 71, 41), ('pf_sigpole', 79, 39), ('pf_sigpole', 107, 31), ('pf_sigpole', 119, 38), ('pf_signpost', 10, 33), ('pf_signpost', 120, 33))
# ---- the tunnel
P(('pf_minemouth', 23, 18), ('cv_lamp_off', 22, 21), ('cv_cart', 28, 23)); h.raws += [(1, 24, 20, 22778), (2, 24, 20, 0)]; h.tile(V, (24, 22), (24, 23), (24, 25)); rubble((27, 22, 0), (19, 28, 1))
# ---- the survey post on the mesa: all of it still working
P(('lm_pylon_off', 102, 13), ('wr_tripod', 98, 13), ('wr_dial', 100, 14), ('hb_boxes', 95, 23), ('lm_pylon_off', 107, 24)); cone((105, 21)); rubble((94, 23, 1), (104, 23, 0))
# ---- the caravan at the water
P(('wr_wartent', 35, 49), ('wr_tent_r', 34, 55), ('wr_tent_w', 55, 57), ('sh_campfire', 38, 57), ('pf_lantern', 41, 47), ('hb_rugline', 38, 54), ('wr_bonecart', 58, 56), ('wr_supply', 60, 54), ('wr_sacks', 60, 57), ('hb_barrel2', 43, 60), ('hb_barrel2', 44, 60), ('hb_boxes', 46, 60), ('nt_reed1', 45, 54), ('nt_reed1', 47, 51), ('nt_reed0', 59, 47), ('nt_reed0', 57, 47), ('nt_reed1', 53, 53))
for n, x, y in (('nt_lime', 62, 45), ('nt_olive', 41, 51), ('nt_lime', 57, 44), ('nt_olive', 59, 51)): h.tree(n, x, y - 1)
# ---- the short cut
P(('pf_wagon', 21, 56), ('wr_sacks', 25, 57), ('hb_keg', 20, 58), ('hb_boxes2', 26, 59)); h.tile('wr_bones0', (24, 52)); h.tile('wr_bones1', (27, 53)); h.tile('wr_rut0', (24, 57), (27, 56), (29, 57), (31, 56), (33, 58))
# ---- what the wind uncovered
P(('nr_col', 98, 50), ('nr_col', 102, 50), ('nr_col', 106, 50), ('nr_col', 98, 56), ('nr_colfall', 101, 58), ('nr_ruin', 106, 55)); h.tile('wr_bones0', (103, 54), (96, 60)); h.tile('wr_bones1', (100, 55)); rubble((108, 53, 0), (104, 58, 1), (105, 53, 1))
for x, y in ((8, 45), (15, 43), (59, 19), (93, 45), (31, 60), (119, 29), (101, 25)): h.tree('x_dead_bone', x, y - 1)
P(('x_boulder_sandstone', 34, 24), ('x_boulder_sandstone', 38, 18), ('x_boulder_sandstone', 43, 13), ('x_boulder_sandstone', 87, 63), ('x_boulder_sandstone', 90, 21))
if not hasattr(h, 'plain'):
    h.plain = h.paint
    def paint():
        o = h.plain()
        for x, y in UNDER: o[1, y, x], o[2, y, x] = o[2, y, x], o[1, y, x]          # the sand lies over the carriages, not the carriages over the sand
        return o
    h.paint = paint
# ---------------- who lives here
L = h.life
L('CAMERUPT', 45, 58, 'sleeps', face='right', why='carries a stall, three rugs and a family of four, and has just been told it can lie down')
L('NUMEL', 47, 58, 'sleeps', face='left', why='same caravan, less of it')
L('NUMEL', 52, 58, 'stands', face='up', why='drinks for four days at a time and is on its second')
L('FLAMIGO', 51, 52, 'swims', path=[(53, 51), (55, 50), (57, 49)], face='right', why='walks up and down the shallows turning things over')
L('FLAMIGO', 56, 45, 'stands', why='one leg, asleep or not, nobody can tell')
L('KROKOROK', 79, 36, 'stands', face='left', why="lies in the dining car's shadow from two o'clock and isn't moving over")
L('SANDILE', 77, 36, 'stands', face='right', why='thinks that it was there first')
L('SILICOBRA', 82, 37, 'stands', face='left', why='has seen this argument before and is waiting for them both to lose it')
L('TRAPINCH', 102, 30, 'stands', why='bottom of its own hole, mouth open')
L('TRAPINCH', 106, 33, 'stands', face='left', why='next hole along')
L('TRAPINCH', 111, 31, 'stands', face='up', why='and the next.  They like a road')
L('HIPPOWDON', 89, 54, 'sleeps', why="it's not a dune.  It breathes about once a minute")
L('HIPPOPOTAS', 91, 56, 'sleeps', face='left', why='in the lee of the big one, out of the wind')
L('ORTHWORM', 90, 36, 'stands', face='up', why="eats iron.  It's how the line got shorter")
L('SANDSHREW', 64, 30, 'stands', face='right', why='digs where the ganger digs; it all falls back in by morning and neither of them minds')
L('CACTURNE', 43, 34, 'stands', face='right', why='stands quite still when you look round')
L('CACTURNE', 40, 35, 'stands', face='right', why='a step nearer than it was')
L('CACNEA', 37, 35, 'stands', face='right', why='hasn\'t got the hang of keeping still yet')
L('BALTOY', 100, 59, 'grazes', why='goes round and round the fallen column, as it did when it was standing')
L('RUFFLET', 100, 15, 'stands', face='down', why='has been getting ready to jump since the spring')
L('DRIFLOON', 58, 16, 'flies', path=[(72, 24), (86, 34), (100, 44), (114, 54)], face='right', why='goes where the wind goes, and here the wind only goes one way')
L('DRIFLOON', 56, 18, 'flies', path=[(70, 26), (84, 36), (98, 46), (112, 56)], face='right', why='behind it')
L('DRIFLOON', 60, 15, 'flies', path=[(74, 23), (88, 33), (102, 43), (116, 53)], face='right', why='and behind that')
L('SANDILE', 23, 58, 'sleeps', why='moved in under the cart the day it was left')
L('PYROAR', 42, 16, 'sleeps', why='has the longest shadow on the map, all the way down one side of a dune, and has never had to discuss it')
L('LITLEO', 40, 17, 'sleeps', face='right', why='in what is left of the shadow')
L('LITLEO', 45, 14, 'stands', face='right', why='has just found out what a Drifloon is')
L('DODRIO', 54, 22, 'walks', path=[(54, 32)], why='runs letters down from the Highwold.  Two of the heads know the way')
L('ZEBSTRIKA', 53, 44, 'stands', face='left', why='stands off while the young ones drink, and watches the reeds')
L('BLITZLE', 50, 46, 'stands', face='down', why='drinking')
L('BLITZLE', 53, 46, 'stands', face='down', why='pushing in')
L('TROPIUS', 61, 53, 'sleeps', face='left', why='there are five trees at this water and one of them is asleep')
L('FLAMIGO', 48, 53, 'swims', path=[(50, 53), (52, 52)], face='right', why='follows the first one and gets what it misses')
L('ELECTRIKE', 102, 26, 'stands', face='right', why='the pylon has been dead for years, but not quite')
L('ELECTRIKE', 104, 28, 'grazes', face='right', why='runs round it rubbing its back on it until it sparks')
L('RUFFLET', 98, 23, 'stands', face='up', why='has jumped, once, and is at the bottom explaining how')
L('WATTREL', 98, 25, 'flies', path=[(104, 27), (110, 18), (104, 9), (94, 11), (92, 19)], face='right', why='rides the hot air round the mesa')
L('HIPPOPOTAS', 88, 57, 'stands', face='up', why="can't get comfortable")
L('BALTOY', 104, 51, 'grazes', why='has a column of its own')
L('SKORUPI', 28, 60, 'bolts', why='lives in the crate that fell off the cart')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
