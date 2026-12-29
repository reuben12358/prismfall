"""The Marrow Road (620).
What it is: they were digging for marrow and the hill turned out to have a face.
The big thing: the dig.  It wasn't a river that cut this valley, it was people, bench under bench, straight where they were careful and crooked where they were in a hurry, and dark as the inside of a split bone wherever the
top's come off.  Halfway along, looking out of the north wall over everybody's heads, is the skull they found last night, and the way in is its mouth.
Who lives here: diggers, most of them not on the payroll.  Diggersby, who can move more in a morning than the whole camp.  Mudbray with baskets on, up and down one stair all day.  Alolan Diglett, who've got a square of the
dig to themselves because nobody could get it back.  Some of the spoil heaps are Sandygast.  And in a bone field, naturally, a dog.
The small places: the face; the careful pit, cut in squares with walls left between; the block in the middle of it that nobody would sign for; the east pit, where the Sandshrew have dug up a whole animal by themselves, every
bone of it, better than anybody up top could have, and have posted a lookout; the old camp on the top bench, that gave up one hill too early; the wagon at the sign, whose driver can read.
0 the pits, 2 the valley floor, 4 and 6 the benches, 5 the trench they've dug round the back of the skull, 8 and up bare rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(130, 70, '.')
# ---- where they've had the top off, it's dark
D = lambda *p: d.area('=', *p)
D((8, 46), (23, 46), (23, 49), (28, 49), (28, 46), (52, 46), (53, 51), (52, 59), (47, 62), (34, 62), (24, 61), (12, 61), (7, 57), (7, 50)); D((59, 47), (92, 47), (92, 57), (87, 61), (76, 62), (65, 61), (59, 58))
D((18, 13), (29, 12), (31, 16), (30, 19), (21, 19), (18, 17)); D((38, 23), (47, 23), (47, 28), (40, 28), (38, 26)); D((62, 35), (69, 35), (69, 39), (62, 39)); D((100, 51), (108, 51), (108, 55), (100, 55))
# ---- the road
R = lambda w, *p: d.run('_', w, *p, off='=')
R(4, (-3, 35.6), (8, 35.6), (15, 38), (25, 39.6), (35, 38), (44, 37), (55, 38), (63, 41), (74, 42), (84, 40.6), (94, 37), (104, 35.6), (133, 35.6)); R(4, (108, -3), (108, 8), (106, 15), (107, 23), (106, 30), (103, 36))
# ---- what grows: rust in the broken ground, straw where it's been left alone
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (6, 31), (14, 31), (15, 29), (22, 29), (22, 33), (16, 35), (10, 34), (6, 33)); G('a', (6, 41), (13, 43), (20, 43.6), (22, 46), (6, 46)); G('r', (25, 43), (34, 42.4), (40, 42), (40, 45), (29, 45), (29, 48), (24, 48)); G('a', (45, 41.4), (52, 42), (52, 45), (45, 45)); G('r', (41, 32), (44, 33), (50, 34), (50, 35), (42, 35))
G('a', (59, 43), (62, 43.6), (70, 44.6), (72, 46), (59, 46)); G('r', (84, 24), (90, 24), (89, 29), (85, 32), (80, 35), (78, 34), (83, 30)); G('a', (97, 24), (100, 18), (102, 10), (104, 12), (103, 20), (103, 26), (100, 31), (95, 30)); G('r', (111, 4), (116, 6.6), (123, 6.6), (119, 12), (114, 17), (110, 14))
G('a', (113, 20), (117, 22), (119, 28), (124, 33), (114, 33), (110, 29), (112, 26)); G('r', (95, 41), (104, 40), (112, 40), (118, 41), (117, 46), (110, 47), (98, 47), (94, 45)); G('a', (120, 43), (126, 43), (126, 47), (121, 49), (117, 50), (116, 47)); G('r', (95, 52), (98, 52), (98, 59), (102, 59.6), (111, 59.6), (111, 63), (102, 63.6), (96, 61))
G('r', (13, 26), (18, 23), (24, 23), (22, 28), (14, 28)); G('a', (30, 23), (36, 23), (35, 27), (31, 28), (29, 26)); G('a', (15, 13), (18, 12), (17, 18), (15, 20)); G('r', (31, 9), (33, 13), (33, 18), (31, 19), (30, 13)); G('r', (81, 12), (85, 11), (85, 15), (83, 20), (80, 18)); G('a', (91, 12), (95, 13), (96, 17), (93, 20), (91, 17))
COVER = d.text()
KEY = dict(a='tg_straw', r='tg_rust')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 70, 56, rock('brown'), "0-69| 0", COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('patch', 'cs_wet_'), ('patch', 'E_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=DIRT)
def cut(n, *holes):
    """everything is n high or more except in these holes"""
    m = np.zeros((70, 130), bool)
    for p in holes: m |= Canvas(130, 70, '.').area('#', *p)
    h.raise_(n, ~m)
up = lambda n, *p: h.raise_(n, Canvas(130, 70, '.').area('#', *p))
# ---- the two pits
cut(1, ((9, 47), (22, 47), (22, 50), (29, 50), (29, 47), (51, 47), (52, 51), (51, 58), (47, 61), (34, 61), (24, 60), (13, 60), (8, 56), (8, 50)), ((60, 48), (91, 48), (91, 56), (86, 60), (76, 61), (66, 60), (60, 57)))
cut(2, ((8, 46), (23, 46), (23, 49), (28, 49), (28, 46), (52, 46), (53, 51), (52, 59), (47, 62), (34, 62), (24, 61), (12, 61), (7, 57), (7, 50)), ((59, 47), (92, 47), (92, 57), (87, 61), (76, 62), (65, 61), (59, 58)))
# ---- the floor of the valley, both sides of the narrow place, and the way north
cut(3, ((-2, 34), (4, 34), (6, 31), (15, 31), (15, 29), (23, 29), (23, 31), (43, 31), (43, 33), (50, 33), (50, 34), (58, 34), (73, 34), (77, 34), (80, 32), (83, 29), (83, 23), (97, 23), (99, 18), (100, 11), (103, 6), (106, 2), (106, -2), (110, -2), (110, 3), (114, 6), (124, 6), (125, 12), (119, 14), (116, 18), (117, 25), (120, 30), (125, 33), (127, 34), (132, 34), (132, 37), (127, 37), (126, 39), (126, 46), (122, 49), (116, 50), (117, 58), (112, 63), (103, 64), (96, 62), (94, 58), (93, 62), (87, 64), (76, 65), (63, 63), (57, 59), (57, 47), (58, 45), (58, 42), (53, 42), (52, 44), (54, 47), (55, 52), (54, 60), (48, 64), (34, 64), (24, 63), (11, 63), (5, 58), (5, 49), (6, 45), (4, 40), (3, 37), (-2, 37)))
cut(4, ((-2, 33), (3, 33), (5, 30), (14, 30), (14, 28), (24, 28), (24, 30), (44, 30), (44, 32), (51, 32), (51, 33), (76, 33), (79, 31), (82, 28), (82, 22), (96, 22), (98, 17), (99, 10), (102, 5), (105, 1), (105, -2), (111, -2), (111, 2), (115, 5), (125, 5), (126, 13), (120, 15), (117, 18), (118, 24), (121, 29), (126, 32), (132, 33), (132, 38), (128, 38), (127, 40), (127, 47), (123, 50), (117, 51), (118, 59), (113, 64), (103, 65), (95, 63), (87, 65), (76, 66), (62, 64), (56, 60), (56, 47), (57, 45), (57, 43), (54, 43), (53, 44), (55, 47), (56, 52), (55, 61), (49, 65), (34, 65), (24, 64), (10, 64), (4, 59), (4, 49), (5, 45), (3, 40), (2, 38), (-2, 38)))
# ---- the benches: the old one, the older one above it, and the ridge in the north-east.  Everywhere else the walls go straight up
cut(5, ((-2, 32), (2, 32), (4, 29), (12, 29), (13, 25), (17, 25), (17, 22), (47, 22), (48, 25), (48, 29), (52, 31), (76, 32), (78, 30), (81, 27), (80, 20), (80, 13), (84, 11), (94, 11), (97, 16), (98, 9), (101, 4), (104, 0), (104, -2), (112, -2), (112, 1), (116, 4), (126, 4), (127, 14), (121, 16), (118, 18), (119, 23), (122, 28), (127, 31), (132, 32), (132, 39), (129, 39), (128, 41), (128, 48), (124, 51), (118, 52), (119, 60), (114, 65), (103, 66), (95, 65), (87, 67), (76, 68), (61, 66), (55, 61), (55, 47), (56, 44), (55, 44), (56, 47), (57, 53), (56, 62), (50, 66), (34, 67), (24, 66), (9, 66), (2, 60), (2, 49), (4, 45), (2, 41), (1, 39), (-2, 39)))
cut(6, ((-2, 31), (1, 31), (3, 28), (11, 28), (12, 24), (16, 24), (16, 21), (48, 21), (49, 24), (49, 28), (53, 30), (75, 31), (77, 29), (80, 26), (79, 20), (78, 12), (83, 10), (95, 10), (97, 12), (97, 8), (100, 3), (103, -1), (113, -2), (113, 0), (117, 3), (127, 3), (128, 15), (122, 17), (119, 18), (120, 22), (123, 27), (128, 30), (132, 31), (132, 40), (130, 40), (129, 42), (129, 49), (125, 52), (119, 53), (120, 61), (115, 66), (103, 67), (95, 67), (87, 69), (60, 68), (54, 62), (50, 68), (24, 68), (8, 68), (0, 61), (0, 49), (3, 45), (1, 42), (0, 40), (-2, 40)), ((51, 30), (51, 19), (53, 14), (57, 11), (62, 9), (69, 9), (75, 11), (79, 15), (80, 22), (79, 31)))
cut(7, ((-2, 30), (0, 30), (2, 27), (9, 26), (10, 22), (14, 20), (15, 11), (22, 10), (22, 8), (32, 8), (34, 12), (34, 18), (42, 19), (50, 20), (51, 23), (51, 27), (54, 28), (76, 29), (79, 25), (77, 20), (76, 11), (82, 8), (96, 8), (99, 2), (101, -2), (114, -2), (118, 2), (128, 2), (130, 16), (124, 18), (121, 19), (122, 22), (125, 26), (130, 29), (132, 29), (132, 41), (131, 43), (131, 50), (126, 54), (121, 54), (122, 62), (117, 68), (117, 72), (6, 72), (-2, 62), (-2, 48), (1, 45), (-2, 42)), ((50, 30), (50, 18), (52, 13), (56, 10), (61, 8), (70, 8), (76, 10), (80, 14), (81, 22), (80, 31)))
cut(8, ((-2, 28), (1, 25), (7, 24), (8, 20), (12, 18), (13, 10), (20, 8), (21, 6), (33, 6), (36, 11), (36, 16), (43, 17), (52, 18), (53, 25), (56, 26), (75, 27), (77, 24), (75, 20), (74, 10), (81, 6), (96, 6), (97, 0), (98, -2), (116, -2), (120, 0), (129, 0), (132, 14), (132, 17), (126, 20), (124, 21), (128, 25), (132, 27), (132, 52), (128, 56), (123, 56), (124, 63), (120, 72), (3, 72), (-2, 66)), ((49, 30), (49, 17), (51, 11), (55, 8), (61, 6), (71, 6), (77, 8), (81, 13), (82, 22), (80, 31)))
cut(9, ((-2, 24), (4, 21), (6, 16), (10, 15), (11, 8), (18, 6), (19, 3), (35, 3), (38, 9), (39, 13), (45, 14), (53, 15), (56, 12), (62, 11), (70, 11), (73, 7), (80, 3), (94, 3), (94, -2), (120, -2), (132, -2), (132, 56), (126, 59), (127, 64), (124, 72), (0, 72), (-2, 70)), ((48, 30), (48, 16), (49, 10), (54, 6), (60, 4), (72, 3.6), (79, 6), (82, 12), (82, 22), (80, 31)))
# ---- what they left standing: a block in the west pit nobody would sign for, and the mesa
up(1, (29, 51), (40, 51), (41, 53), (41, 57), (29, 57)); up(2, (30, 52), (39, 52), (40, 54), (40, 56), (30, 56))
up(1, (17, 50), (19, 50), (19, 57), (17, 57)); up(1, (8, 53), (14, 53), (14, 55), (8, 55)); up(1, (23, 54), (25, 54), (25, 61), (23, 61)); up(1, (47, 53), (52, 53), (52, 55), (47, 55))          # the walls they leave between the squares, to see what lay on what
up(3, (98, 50), (101, 48), (108, 48), (111, 50), (111, 58), (98, 58)); up(4, (99, 51), (102, 49), (107, 49), (110, 51), (110, 57), (99, 57))
# ---- the skull
BONE = np.zeros((70, 130), bool)
def bone(n, *p): m = Canvas(130, 70, '.').area('#', *p) & (h.ht < n); BONE[:] |= m; h.raise_(n, m)
h.settle(); hill = h.ht.copy()          # the hill first, so the head stands out of it by exactly one line all the way round
bone(3, (58, 25), (73, 25), (73, 35), (58, 35)); bone(4, (58, 25), (73, 25), (73, 34), (58, 34)); bone(5, (58, 25), (73, 25), (73, 33), (58, 33))
bone(6, (54, 25), (55, 20), (58, 16), (62, 14), (69, 14), (73, 16), (76, 20), (77, 25), (76, 29), (73, 31), (73, 32), (58, 32), (58, 31), (55, 29)); bone(7, (55, 25), (56, 21), (59, 17), (62, 15), (69, 15), (72, 17), (75, 21), (76, 25), (75, 28), (72, 30), (72, 31), (59, 31), (59, 30), (56, 28))
bone(8, (56, 25), (57, 21), (60, 18), (63, 16), (68, 16), (71, 18), (74, 21), (75, 25), (74, 27), (71, 29), (71, 30), (60, 30), (60, 29), (57, 27)); bone(9, (57, 25), (58, 21), (61, 19), (63, 17), (68, 17), (70, 19), (73, 21), (74, 25), (73, 26), (70, 28), (70, 29), (61, 29), (61, 28), (58, 26))
bone(10, (58, 24), (59, 21), (62, 20), (63, 18), (68, 18), (69, 20), (72, 21), (73, 24), (72, 25), (69, 27), (69, 28), (62, 28), (62, 27), (59, 25)); bone(11, (61, 21), (64, 19), (67, 19), (70, 21), (71, 23), (68, 26), (68, 27), (63, 27), (63, 26), (60, 23))
def dent(n, *p): m = Canvas(130, 70, '.').area('#', *p); h.ht[m] = np.minimum(h.ht[m], n)
for x in (57, 68): dent(8, (x, 21), (x + 1, 20), (x + 5, 20), (x + 6, 21), (x + 6, 25), (x + 5, 26), (x + 1, 26), (x, 25)); dent(7, (x + 1, 21), (x + 5, 21), (x + 5, 25), (x + 1, 25))
# its cheeks, that make a room of the doorstep
bone(3, (59, 34), (62, 34), (62, 39), (60, 39), (59, 37)); bone(3, (69, 34), (73, 34), (72, 37), (69, 37))
h.settle(); BONE &= h.ht > hill; h.ridges = True; h.rocky |= BONE | (h.ht >= 8)
for spec, m in h.roads: m &= ~BONE
h.flight(12, 45, 3, 2, 'brown'); h.flight(41, 45, 3, 2, 'brown'); h.flight(75, 46, 3, 2, 'brown'); h.flight(36, 29, 3, 2, 'brown'); h.flight(26, 20, 3, 2, 'brown'); h.flight(87, 21, 3, 2, 'brown'); h.flight(33, 55, 3, 2, 'brown'); h.flight(103, 56, 3, 2, 'brown')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; P1 = K.P1; F, B = rock('brown'), rock('bone'); _b0 = B['rock']['nw']
cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(F['big'])]; rubble = lambda *at: [h.tile(F['heap'][k], (x, y)) for x, y, k in at]
# ---- the face.  Eyes, a nose, and teeth; the one that's out is the way in
black = lambda x, y, top=0, floor='cv_pit0': h.raws.extend([(0, x, y, P1(floor)), (1, x, y, 0), (2, x, y, top)])
for x in (58, 59, 60, 61, 69, 70, 71, 72):
    for y in (21, 22, 23, 24): black(x, y, _b0 + 25 if y == 21 else 0, 'L_mP')
black(64, 28, _b0 + 25); black(66, 28, _b0 + 25)
for x, u, l in ((61, 47, 39), (62, 45, 37), (63, 46, 38), (64, 46, 39), (66, 45, 38), (67, 46, 37), (68, 46, 38), (69, 47, 39)): black(x, 33, _b0 + u); black(x, 34, _b0 + l)
h.tile(_b0 + 31, (69, 37), (69, 38))          # two that fell out.  They shut the gap by the cheek: the only way in or out of the doorstep is over the line Kestrel watches
black(65, 33, 0, 'L_mP'); black(65, 34, 0, 'L_mP')
P(('fw_brazier', 61, 39), ('fw_brazier', 69, 39), ('hb_plank', 51, 17), ('cv_tools', 53, 18), ('hb_rope', 78, 20), ('hb_plank', 76, 13)); cone((52, 21), (77, 16)); rubble((54, 13, 0), (79, 25, 1), (52, 26, 1))
# ---- signs
P(('pf_signpost', 8, 32), ('pf_signpost', 104, 13), ('pf_roadstone', 67, 53))
# ---- the camp under the face: where things get washed, looked at, and written down
P(('wr_wartent', 28, 31), ('wr_tent_w', 24, 32), ('hb_boxes', 33, 33), ('hb_tables', 46, 33), ('hb_barrel2', 44, 33), ('hb_barrel2', 45, 33), ('wr_tally', 50, 33), ('wr_tripod', 59, 40), ('wr_bonecart', 71, 41), ('hb_crates4', 74, 38), ('wr_tent_bone', 80, 36)); h.tile('wr_sacks', (49, 35), (76, 39))
# ---- the careful pit
P(('cv_frame', 20, 51), ('cv_tools', 22, 49), ('wr_tripod', 15, 50), ('wr_dial', 15, 48), ('hb_plank', 30, 48), ('hb_plank', 34, 48), ('wr_tent_bone', 42, 55), ('hb_boxes', 39, 47), ('wr_rack', 38, 58), ('hb_barrel2', 39, 58)); black(21, 52); black(21, 53)
h.tile('wr_bones0', (10, 48), (12, 49), (27, 52), (36, 60)); h.tile('wr_bones1', (11, 49), (10, 50), (26, 53), (34, 59), (48, 57)); rubble((13, 48, 0), (26, 59, 1), (43, 50, 0), (50, 58, 1), (20, 56, 0))
cone((44, 42), (47, 42), (38, 43), (49, 43), (27, 43), (17, 43)); rubble((46, 44, 0), (40, 43, 1), (30, 44, 0), (19, 44, 1))
# ---- the square the Diglett have got
h.tile('wr_pal_h', (9, 56), (10, 56), (11, 56), (14, 56), (15, 56), (16, 56)); P(('pf_barricade', 12, 56))
# ---- the other dig.  A whole one, nose to tail, and not a bone out of place
KNOB = [_b0 + 37, _b0 + 38, _b0 + 39]
for i, (x, y) in enumerate(((76, 53), (77, 53), (78, 53), (79, 54), (80, 54), (81, 54), (82, 54), (83, 54), (84, 53), (85, 53), (86, 52), (87, 51), (88, 51), (89, 50))): h.tile(KNOB[i % 3], (x, y))
for i, t in enumerate((0, 1, 2, 8, 9, 10, 16, 17, 18)): h.tile(_b0 + t, (73 + i % 3, 52 + i // 3))          # its head
P(('pf_whalebone', 77, 51), ('pf_whalebone', 79, 52), ('pf_whalebone', 81, 52), ('pf_whalebone', 83, 52), ('pf_whalebone', 77, 54), ('pf_whalebone', 79, 55), ('pf_whalebone', 81, 55), ('pf_whalebone', 83, 55)); h.tile(_b0 + 30, (90, 49)); h.tile('wr_bones0', (76, 56), (85, 56)); h.tile('wr_bones1', (86, 55))
P(('hb_boxes', 88, 54), ('hb_rope', 87, 57), ('hb_plank', 70, 58)); cone((62, 56), (64, 58)); rubble((66, 59, 0), (61, 54, 1), (90, 53, 0))
# ---- the old camp, up on the top bench.  They dug here for two years, forty paces from its ear
P(('wr_tent_w', 21, 12), ('wr_treb_broken', 27, 10), ('wr_bonecart', 31, 15), ('pf_logbench', 22, 17)); h.tile('wr_firering', (24, 16)); cone((29, 17)); rubble((19, 15, 1), (28, 13, 0)); h.tile('wr_bones1', (20, 17), (26, 13))
# ---- and the bench below it, which did find something
P(('hb_crane', 44, 22), ('hb_boxes', 38, 24), ('cv_tools', 43, 24)); cone((32, 24)); rubble((46, 28, 0), (37, 27, 1))
# ---- the ridge
P(('wr_tent_bone', 82, 13), ('hb_barrel2', 85, 13), ('wr_tripod', 91, 15)); rubble((94, 14, 1), (84, 18, 0))
# ---- the wagon that stopped at the sign, and the first of what the sign's about
P(('pf_wagon', 101, 15), ('wr_sacks', 100, 16)); P(('pf_barricade', 105, 7)); rubble((106, 5, 0), (109, 9, 0), (107, 4, 1), (110, 12, 1)); cone((110, 6))
# ---- the well in the east, and the mesa
P(('wr_well', 92, 40), ('pf_logbench', 95, 40), ('hb_boxes2', 107, 52)); rubble((97, 57, 0), (112, 54, 1), (106, 48, 0))
for n, x, y in (('x_tree_rust', 12, 32), ('x_tree_rust', 20, 31), ('x_pine_rust', 8, 44), ('x_tree_rust', 33, 44), ('x_tree_rust', 88, 27), ('x_pine_rust', 84, 32), ('x_tree_rust', 99, 22), ('x_tree_rust', 101, 28), ('x_pine_rust', 118, 9), ('x_tree_rust', 113, 13), ('x_tree_rust', 116, 27), ('x_tree_rust', 121, 32), ('x_pine_rust', 113, 31), ('x_tree_rust', 101, 44), ('x_tree_rust', 108, 43), ('x_pine_rust', 115, 44), ('x_tree_rust', 123, 46), ('x_tree_rust', 107, 62), ('x_pine_rust', 96, 58), ('x_tree_rust', 18, 26), ('x_pine_rust', 33, 27), ('x_tree_rust', 93, 17)): h.tree(n, x, y - 1)
# ---------------- who lives here
L = h.life
L('MUDBRAY', 42, 48, 'walks', path=[(42, 43), (46, 41)], face='up', why='up the stair with a full basket on each side')
L('MUDBRAY', 41, 49, 'walks', path=[(41, 44), (36, 42)], face='up', why='behind the first, and tips its lot out on the other heap')
L('MUDBRAY', 38, 50, 'stands', face='right', why='being loaded, and looking at the stair')
L('DIGGERSBY', 36, 50, 'stands', face='right', why='fills a basket with each ear')
L('DIGGERSBY', 28, 56, 'stands', face='up', why="cutting down the side of the block nobody signed for.  It didn't sign either")
L('BUNNELBY', 27, 57, 'stands', face='right', why='learning, from a safe distance')
L('BUNNELBY', 30, 59, 'grazes', why='digging the wrong bit, very fast')
L('GOLURK', 72, 39, 'stands', face='down', why="lifted the slab off the mouth last night, and has stood beside it since, in case it's wanted back")
L('SMEARGLE', 61, 42, 'stands', face='up', why='drawing the face.  It has done nine and it keeps coming out smiling')
L('MURKROW', 60, 23, 'stands', face='down', why='moved into the left eye this morning')
L('MURKROW', 71, 23, 'stands', face='left', why='moved into the right one.  They can see each other round the nose')
L('LILLIPUP', 66, 43, 'bolts', face='left', why="has got a bone.  It isn't its bone")
L('HERDIER', 70, 44, 'stands', face='left', why='saw that')
L('YAMASK', 13, 36, 'stands', face='right', why='up from the Necropolis to look.  It holds its mask up to show it the face, or the other way about')
L('YAMASK', 15, 37, 'stands', face='right', why='came with the first one and would rather go home')
L('COFAGRIGUS', 50, 38, 'stands', face='right', why="has come to see if it's anybody it knows")
L('DIGLETT_1', 12, 58, 'stands', why="this square's theirs.  They came up in it one night and that was that")
L('DIGLETT_1', 14, 58, 'stands', face='right', why='the same')
L('DIGLETT_1', 13, 59, 'stands', face='left', why='the same')
L('DUGTRIO_1', 17, 59, 'stands', face='down', why='all three heads agree about whose square it is')
L('SANDYGAST', 50, 42, 'stands', face='left', why='third heap along.  Somebody left a spade in it and it got up')
L('SANDYGAST', 25, 44, 'stands', face='right', why='sits with the heaps and lets itself be tipped on')
L('PALOSSAND', 114, 59, 'sleeps', why='what a heap comes to if you leave it alone for long enough')
L('SANDSHREW', 78, 58, 'stands', face='up', why='the head of the dig.  Brushes')
L('SANDSHREW', 82, 58, 'stands', face='up', why='brushes')
L('SANDSHREW', 85, 51, 'stands', face='down', why='lays the small ones out in order and counts them')
L('SANDSLASH', 71, 53, 'stands', face='right', why="sits by the head.  It's the only one that knows what it was")
L('PATRAT', 73, 45, 'stands', face='left', why='lookout, top of the stair.  Whistles if a digger comes')
L('WATCHOG', 79, 49, 'stands', face='left', why='second lookout, bottom of the stair, in case the first one goes for its lunch')
L('DWEBBLE', 28, 51, 'stands', face='left', why='trying a jawbone on for size')
L('DWEBBLE', 26, 51, 'stands', face='right', why='was going to have that jawbone')
L('CRUSTLE', 42, 27, 'stands', face='left', why="carries a block that's still got its number painted on")
L('KLAWF', 92, 25, 'stands', face='down', why='keeps to the foot of the wall and comes along it sideways when you do')
L('VIBRAVA', 30, 25, 'flies', path=[(40, 17), (52, 9), (66, 7), (78, 12), (70, 24), (50, 28)], face='right', why='rides up the warm side of the hill and over the top of the head')
L('FLYGON', 100, 45, 'flies', path=[(114, 36), (120, 20), (108, 10), (96, 20), (92, 36)], face='right', why='grew up in this sand and comes back round to it every evening')
L('SKIDDO', 90, 42, 'stands', face='right', why='waits for the bucket')
L('SKIDDO', 91, 43, 'stands', face='up', why="doesn't wait for the bucket")
L('GOGOAT', 96, 42, 'stands', face='left', why='walked here from the Kneeling Stones and is walking back')
L('TORKOAL', 104, 17, 'stands', face='up', why="harnessed to the wagon.  Won't take another step up that road, and it isn't because of the sign")
L('DUGTRIO_1', 110, 10, 'bolts', why='the holes in the north road are nothing to do with it')
L('HELIOPTILE', 89, 17, 'sleeps', why='has the camp bed on the ridge, and the ridge')
L('PATRAT', 25, 17, 'stands', face='left', why='moved into the old camp when they left it, and keeps the fire swept')
if not hasattr(h, 'plain'):
    h.plain = h.paint; _br, _bo = rock('brown')['rock']['nw'], rock('bone')['rock']['nw']
    def paint():
        o = h.plain()
        for z in range(3): m = BONE & (o[z] >= _br) & (o[z] < _br + 48); o[z][m] += _bo - _br
        return o
    h.paint = paint
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
