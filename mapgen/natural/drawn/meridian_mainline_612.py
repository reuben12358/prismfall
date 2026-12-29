"""The Mainline (612).
What it is: they cut a shelf along the side of a hill and laid a railway on it.  Then the tunnel came down behind a train and somebody shut a gate in front of it, and the queue has been on the shelf so
long that it's put its washing out.
The big thing: the hillside itself, red rock from the top of the map to the bottom with one shelf across it: a nose that pushes the road to the edge, a yard where the line comes out of its tunnel, a
cutting blown through a spur, and one gully that goes clean through the shelf from top to bottom, so that rails and road each have to cross it on timber.
Who lives here: the queue's own teams, asleep in harness.  Drilbur, who know about tunnels, and are doing something about it.  Things that like hot iron: Helioptile along a rail nothing uses.  Magnemite
that came to look at the magnet and can't leave.  Geodude, tipped down the hill with the ballast and happy to stay.  A pack that sleeps under the road bridge because it's the only cool place for a mile.
The small places: the train in the yard, and the camp that's grown up round it; the pit in the west where they stopped digging ballast the day they found out what was standing in it; the tip; the incline
up to the old siding, where the gang is still mending a line nobody has told them is finished with; the clearing under the bridge.
0 the bottom, 2 the ledge the tip has filled, 4 the shelf, 8 the top of the hill, 9 to 12 bare rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(130, 64, '#')
R = lambda *p: d.area('.', *p)
# ---- the shelf, west of the checkpoint: the pit, the way round the nose, the yard, and the made ground at the end of the tip line
R((-1, 31), (4, 30), (6, 24), (7, 19), (14, 18), (16, 24), (16, 30), (21, 32), (28, 30), (33, 26), (36, 21), (52, 21), (66, 22), (66, 40), (52, 42), (50, 45), (42, 45), (38, 42), (28, 41), (12, 42), (4, 41), (-1, 40))
# ---- east of it, and the cutting
R((62, 22), (100, 20), (110, 21), (114, 18), (121, 18), (124, 25), (131, 32), (131, 40), (118, 40), (104, 42), (92, 43), (62, 41))
# ---- the top of the nose
R((18, 27), (19, 20), (18, 15), (22, 10), (29, 9), (32, 13), (31, 19), (29, 25), (26, 29), (20, 29))
# ---- the old siding, up on the hill
R((66, 17), (67, 13), (71, 9), (80, 8), (90, 8), (97, 10), (100, 13), (99, 18), (88, 18), (80, 16))
# ---- the ledge under the shelf, west
R((5, 44), (14, 43), (27, 44), (38, 46), (50, 48), (49, 52), (43, 54), (35, 51), (28, 54), (18, 56), (8, 54))
# ---- the bottom: under the bridge and out along the wash
R((70, 42), (81, 42), (84, 45), (91, 46), (106, 45), (109, 47), (105, 52), (97, 55), (88, 54), (82, 57), (75, 55), (71, 49))
R((54, 60), (61, 60), (61, 65), (54, 65))
# ---- the road
d.run('_', 4, (-3, 36), (13, 36), (17, 37), (25, 38), (32, 36), (38, 35), (45, 36), (54, 36), off=''); d.run('_', 4, (63, 36), (84, 36), (89, 38), (96, 38), (103, 36), (108, 36)); d.run('_', 3, (107, 36.5), (114, 36.5), (118, 35.5), (133, 35.5)); d.run('_', 4, (57, 66), (57, 61))
# ---- what grows: gold where it's flat and gets the sun, rust in the broken ground against the rock
G = lambda k, *p: d.area(k, *p, on='.#')
G('g', (3, 34), (5, 30), (12, 31), (14, 33), (11, 34.4), (3, 34.4)); G('r', (11, 19), (14, 19), (15, 25), (16, 30), (13, 28), (12, 24)); G('g', (6, 38.6), (15, 39), (21, 40), (28, 40), (28, 42), (13, 42), (6, 40)); G('r', (29, 29), (33, 26), (35, 22), (37, 23), (35, 27), (33, 32), (30, 31))
G('g', (30, 40), (33, 38.6), (40, 38.6), (42, 44), (38, 42), (32, 41)); G('r', (45, 38.6), (51, 38.6), (52, 40), (50, 43), (48, 43), (47, 40))
G('g', (19, 14), (23, 10), (24, 12), (22, 17), (22, 22), (20, 25), (19, 21)); G('r', (28, 17), (31, 14), (31, 20), (28, 25), (26, 23))
G('r', (68, 13), (70, 9.6), (73, 8), (74.5, 8), (74, 10.4)); G('g', (82, 13), (92, 13), (93, 15), (88, 17), (80, 16)); G('r', (67, 13), (71, 12.6), (75, 15), (76, 17), (67, 17))
G('g', (82, 28), (87, 29), (88, 34), (83, 33.6), (81, 31)); G('g', (86, 41), (92, 40), (100, 40), (103, 41), (96, 43), (88, 43)); G('r', (105, 30.6), (111, 31), (116, 32), (119, 34.4), (105, 34.4)); G('g', (105, 40), (111, 38.4), (120, 38.6), (117, 40), (108, 41)); G('r', (120, 20), (123, 22), (126, 28), (126, 31), (122, 28), (120, 24))
G('g', (12, 48.6), (16, 49), (18, 51), (23, 52), (24, 54), (20, 56), (12, 55), (8, 52), (9, 50)); G('r', (31, 45), (34, 45), (37, 47), (36, 50), (33, 52), (28, 51), (24, 52), (25, 50), (29, 48))
G('r', (70, 49), (74, 50), (78, 52), (82, 57), (75, 55), (71, 52)); G('g', (92, 47), (104, 46), (108, 47), (104, 52), (97, 54), (91, 51))
d.run('=', 3, (75, 38), (75, 43), (79, 47), (83, 51), (90, 51), (95, 48), (101, 49), (108, 50), on='.gr')
d.area('+', (8, 18), (13, 18), (13, 22), (11, 25), (9, 25), (8, 22), on='.r'); d.area('#', (70, 20), (79, 20), (79, 34), (76, 38.4), (71, 38.4), (70, 34), on='.g')
COVER = d.text()
KEY = dict(r='tg_rust', g='tg_gold')
DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
h = Sketch(130, 64, 56, rock('rust'), "0-63| 0", COVER, KEY, wood=['x_tree_dry', 'x_pine_dry', 'x_tree_dry'], water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'slate'), ('patch', 'cs_wet_'), ('patch', 'E_floorpatch_')], steps='rust', shade='e', hedge='dry', ground=DIRT)
# ---- below the line: 4 the shelf, 2 the ledge under it, 0 the bottom
edge(h, 4, (0, 38), (4, 39), (7, 40), (13, 41), (22, 41), (30, 40), (37, 42), (41, 44), (50, 43), (51, 41), (53, 39), (63, 40), (66, 41), (84, 42), (95, 42), (100, 41), (112, 39), (121, 39), (126, 38))
edge(h, 3, (0, 41), (7, 42), (14, 42), (23, 42), (31, 42), (38, 44), (42, 45), (50, 45), (52, 42), (54, 40), (63, 41), (67, 42), (84, 43), (95, 43), (101, 42), (113, 41), (122, 40))
edge(h, 2, (0, 54), (6, 56), (14, 58), (28, 57), (37, 53), (44, 56), (50, 54), (53, 45), (56, 41), (63, 42), (68, 43), (84, 44), (96, 44), (102, 43), (110, 44), (118, 43), (125, 45))
edge(h, 1, (0, 57), (5, 58), (13, 60), (29, 59), (36, 56), (43, 57), (51, 55), (54, 47), (58, 43), (63, 43), (70, 44), (84, 45), (97, 45), (103, 44), (109, 47), (112, 50), (119, 47), (126, 50))
# ---- above it: 8 the hill
edge(h, 5, (0, 33), (2, 31), (4, 29), (5, 25), (6, 21), (7, 18), (14, 19), (15, 24), (16, 30), (17, 31), (28, 30), (29, 28), (32, 25), (34, 21), (49, 21), (52, 22), (66, 21), (79, 20), (101, 21), (108, 20), (113, 18), (122, 20), (124, 24), (126, 28), (127, 31), (128, 33))
edge(h, 6, (0, 32), (1, 30), (3, 27), (4, 23), (5, 19), (6, 17), (15, 18), (16, 24), (17, 29), (18, 30), (27, 29), (28, 27), (31, 24), (33, 20), (50, 20), (52, 21), (67, 20), (80, 19), (102, 20), (107, 19), (112, 17), (123, 18), (125, 22), (127, 27), (128, 30), (129, 32))
edge(h, 7, (0, 29), (2, 25), (3, 20), (4, 17), (6, 16), (16, 17), (17, 24), (18, 28), (19, 29), (26, 28), (27, 26), (30, 23), (32, 19), (51, 19), (53, 20), (68, 19), (81, 18), (103, 18), (106, 17), (111, 16), (124, 16), (126, 19), (128, 23))
edge(h, 8, (0, 22), (1, 21), (2, 17), (4, 15), (17, 16), (18, 24), (19, 27), (20, 28), (25, 27), (26, 25), (29, 22), (31, 18), (52, 18), (54, 19), (69, 18), (80, 17), (100, 16), (105, 14), (110, 15), (125, 14), (128, 17))
ring = lambda n, *p: h.raise_(n, Canvas(130, 64, '.').area('#', *p))
# ---- the hill behind, bare red rock: the big shoulder in the north-west corner
ring(9, (-2, -2), (24, -2), (22, 3), (17, 7), (15, 11), (10, 12), (4, 12), (0, 15), (-2, 15)); ring(10, (-2, -2), (22, -2), (20, 2), (16, 5), (13, 9), (9, 10), (3, 11), (-2, 13))
ring(11, (-2, -2), (20, -2), (18, 1), (14, 3), (11, 7), (8, 8), (2, 9), (-2, 11)); ring(12, (-2, -2), (18, -2), (17, 0), (12, 2), (9, 5), (6, 7), (1, 7), (-2, 9))
# ---- the ridge between the lookout and the siding: it comes right down to the line
ring(9, (35, 6), (40, 2), (45, 1), (47, -2), (69, -2), (67, 5), (64, 10), (63, 15), (57, 17), (48, 16), (41, 16), (36, 12)); ring(10, (38, 7), (42, 3), (47, 2), (49, -2), (67, -2), (65, 4), (62, 9), (61, 13), (55, 15), (47, 13), (41, 13), (38, 10))
ring(11, (41, 7), (44, 4), (49, 3), (51, -2), (65, -2), (63, 3), (60, 8), (58, 12), (53, 13), (46, 11), (42, 10)); ring(12, (46, 6), (51, 5), (54, 1), (55, -2), (62, -2), (60, 2), (57, 6), (55, 10), (52, 11), (47, 8))
# ---- and the one the tunnel goes under
ring(9, (94, -2), (131, -2), (131, 15), (126, 13), (121, 12), (112, 13), (107, 12), (104, 8), (100, 6), (96, 3)); ring(10, (97, -2), (131, -2), (131, 12), (126, 11), (121, 9), (113, 10), (109, 9), (106, 6), (102, 4), (98, 1))
ring(11, (101, -2), (131, -2), (131, 10), (125, 8), (120, 7), (114, 8), (110, 7), (108, 4), (104, 2)); ring(12, (107, -2), (131, -2), (131, 7), (124, 6), (119, 5), (115, 6), (112, 5), (110, 2))
# ---- the bit of the spur they left standing when they blasted the cutting through it
ring(5, (88, 30), (91, 28), (101, 28), (104, 30), (104, 33), (100, 35), (92, 35), (88, 33)); ring(6, (90, 30), (92, 29), (100, 29), (103, 31), (103, 32), (99, 34), (93, 34), (89, 32)); ring(7, (91, 31), (93, 30), (100, 30), (101, 32), (98, 33), (93, 33)); ring(8, (93, 31), (99, 31), (99, 32), (93, 32))
h.settle()
# ---- the gully: down to the bottom from the edge of the siding, and out to the south
g = Canvas(130, 64, '.').area('#', (72, 23), (76, 23), (76, 33), (78, 40), (80, 66), (70, 66), (70, 40), (72, 33)); h.ht[g] = 0; h.settle()
bare = h.ht >= 9; bare |= (h.ht >= 5) & (h.box(40, 14, 72, 22) | h.box(88, 28, 104, 35) | h.box(102, 12, 129, 30)); h.rocky |= bare; h.wild &= ~bare
h.noplant |= h.box(68, 20, 80, 42)
h.keep(612, (52, 23, 65, 38))
h.flight(21, 28, 3, 4, 'rust'); h.flight(17, 41, 3, 2, 'rust'); h.flight(95, 17, 3, 4, 'rust'); h.flight(88, 42, 3, 4, 'rust')
# ---- the two bridges
h.planks(67, 23, 80, 27); h.planks(66, 34, 82, 37)
P1 = K.P1
h.raws += [(2, x, y, P1('pr_leg1')) for x in range(69, 80) for y in (28, 29)] + [(2, x, 22, P1('pr_beam1')) for x in range(70, 78)] + [(2, x, 38, P1('pr_leg1')) for x in range(68, 81)]
# ---- the rails.  The line: out of the fallen tunnel, through the yard, the gate, over the trestle, through the cutting and into the hill again
H, V, NE, NW, SE, SW = 'cv_rail_h', 'cv_rail_v', 'cv_rail_ne', 'cv_rail_nw', 'cv_rail_se', 'cv_rail_sw'
h.tile(V, (39, 23)); h.tile(NE, (39, 24)); h.tile(H, *[(x, 24) for x in range(40, 52)], *[(x, 24) for x in range(66, 118)]); h.tile(NW, (118, 24)); h.tile(V, *[(118, y) for y in range(19, 24)])
# the loop, which is the tip line at one end and the way to the Dunes at the other: round the shoulder of the hill and down beside the road
h.tile(SE, (43, 26)); h.tile(H, *[(x, 26) for x in range(44, 52)], *[(x, 26) for x in range(66, 108)]); h.tile(V, *[(43, y) for y in range(27, 43)]); h.tile('cv_rail_end', (43, 43))
h.tile(H, (108, 26), *[(x, 30) for x in range(113, 117)], *[(x, 37) for x in range(125, 130)])
h.tile(SW, (109, 26), (110, 27), (111, 28), (112, 29), (117, 30), (118, 31), (119, 32), (120, 33), (121, 34), (122, 35), (123, 36)); h.tile(NE, (109, 27), (110, 28), (111, 29), (112, 30), (117, 31), (118, 32), (119, 33), (120, 34), (121, 35), (122, 36), (123, 37)); h.tile(H, (124, 37))
h.raws += [(1, x, y, P1(H)) for x in range(66, 82) for y in (24, 26)]
# the incline and the siding.  Two lengths of it are gone
h.tile(NE, (96, 24)); h.raws += [(1, 96, y, P1('st_rust1')) for y in range(17, 21)] + [(2, 96, y, P1(V)) for y in range(17, 21)]; h.tile(V, *[(96, y) for y in (12, 13, 14, 15, 16, 21, 22, 23)]); h.tile(SW, (96, 11)); h.tile(H, *[(x, 11) for x in (74, 75, 76, 77, 78, 81, 82, 83, 84, 85, 86, 87, 90, 91, 92, 93, 94, 95)])
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
F = rock('rust'); cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(F['big'])]; rubble = lambda *at: [h.tile(F['heap'][k], (x, y)) for x, y, k in at]
# ---- the pit.  They were taking ballast out of it until the day they saw what was in the back wall; the cart's still where it was
cone((7, 20), (12, 20)); rubble((6, 23, 0), (13, 22, 1), (8, 26, 0)); P(('cv_tools', 8, 23), ('cv_cart', 12, 25), ('wr_tripod', 9, 26), ('pf_barricade', 9, 29))
# ---- the top of the nose: a bench where you can see both ways down the line, and the magnet
P(('pf_logbench', 23, 25), ('x_boulder_rust', 19, 15), ('x_boulder_rust', 29, 11)); h.tree('x_dead_bone', 28, 19)
# ---- the yard.  The tunnel came down behind the last train through it
P(('pf_minemouth', 38, 19), ('x_boulder_rust', 38, 21), ('x_boulder_rust', 36, 22)); cone((40, 21)); rubble((39, 22, 0), (42, 22, 1), (41, 23, 0), (38, 23, 1)); h.raws += [(2, 39, 20, 0)]
P(('lm_tram', 46, 23), ('wr_tent_w', 34, 27), ('wr_tent_b', 39, 27), ('wr_firering', 38, 31), ('pf_logbench', 39, 32), ('pf_logbench', 35, 31), ('hb_washline', 45, 28), ('hb_rugline2', 48, 28), ('wr_tally', 45, 31), ('hb_barrel2', 41, 29), ('hb_boxes', 50, 21))
# ---- the queue
P(('pf_wagon', 48, 36), ('wr_supply', 39, 37), ('pf_stall3', 48, 31), ('wr_sacks', 47, 32), ('pf_signpost', 8, 32))
# ---- the tip: twenty years of the hill, poured off the end of the shelf
P(('cv_cart', 43, 40), ('x_boulder_rust', 39, 46), ('x_boulder_rust', 47, 47)); cone((41, 46), (43, 46), (45, 47), (43, 48)); rubble((38, 48, 0), (41, 48, 1), (42, 49, 0), (45, 49, 1), (47, 49, 0), (40, 50, 1), (44, 51, 0), (46, 52, 1))
# ---- the gang's hut, with its back to the shelf
h.put('gl_shed', 9, 43); P(('hb_barrel2', 13, 47), ('nt_log', 6, 48), ('nt_log', 7, 49), ('hb_washline', 14, 45), ('cv_tools', 8, 47))
# ---- the poles, all along the line on the hill side of it
P(('pf_sigpole', 125, 31), ('wr_telegraph', 43, 20), ('wr_telegraph', 51, 20), ('wr_telegraph', 66, 20), ('wr_telegraph', 83, 20), ('wr_telegraph', 92, 20), ('wr_telegraph', 102, 20), ('wr_telegraph', 111, 19))
# ---- the siding: the signal box, the winding wheel at the head of the incline, and new sleepers for a line that isn't used
P(('lm_shelter', 75, 8), ('lm_gen', 70, 11), ('pf_signpost', 73, 11), ('pf_sigpole', 79, 8), ('cv_pump', 98, 11), ('hb_plank', 77, 13), ('hb_plank', 86, 12), ('hb_plank', 86, 13), ('hb_boxes', 93, 9), ('cv_tools', 82, 10))
# ---- the far tunnel, that hums
P(('pf_minemouth', 117, 16), ('pf_signpost', 113, 22), ('cv_lamp_on', 116, 18), ('cv_lamp_on', 120, 18), ('lm_pylon', 121, 18)); h.raws += [(1, 118, 18, 22778), (2, 118, 18, 0)]
# ---- under the bridge, and the wash
P(('x_boulder_rust', 79, 43), ('x_boulder_rust', 88, 49), ('x_boulder_rust', 72, 47), ('x_boulder_rust', 101, 50)); rubble((78, 45, 0), (77, 49, 1), (87, 52, 0), (98, 47, 1)); h.tree('x_dead_bone', 82, 46); h.tree('x_dead_bone', 97, 51); h.tile('wr_bones0', (76, 41)); h.tile('wr_bones1', (71, 43))
# ---- the head of the old road up from Lumen, under what came off the hill
P(('x_boulder_rust', 55, 59), ('x_boulder_rust', 59, 59)); cone((57, 58))
for x, y in ((29, 34), (84, 32), (116, 40), (28, 53), (110, 34)): h.tree('x_tree_dry', x, y - 1)
# ---------------- who lives here
L = h.life
L('DRILBUR', 40, 23, 'stands', face='up', why="tunnels are its business: it started on the fall by itself the first night, and nobody's asked it to stop")
L('HELIOPTILE', 46, 26, 'sleeps', why='flat out on the loop line: no train, no shade, hot iron')
L('HELIOPTILE', 48, 26, 'sleeps', face='right', why='the same rail, one sleeper along')
L('MUDSDALE', 51, 35, 'sleeps', face='right', why="in harness since Tuesday, asleep standing up, facing the gate because that's the way it was going")
L('MILTANK', 46, 34, 'stands', face='right', why="the drover's: first of three, nose to tail, in a queue")
L('MILTANK', 45, 35, 'stands', face='right', why='second')
L('BOUFFALANT', 42, 35, 'stands', face='right', why="third, and it's sat down across the rails")
L('YAMPER', 40, 30, 'grazes', why='went round every tent in the first week and found out who cooks')
L('MANDIBUZZ', 44, 30, 'flies', path=[(53, 27), (60, 25), (67, 29), (62, 35), (54, 36), (47, 34)], face='right', why='goes round and round over the queue.  It can wait longer than they can')
L('MAGNEMITE', 24, 12, 'stands', face='right', why='came to look at the magnet, and that was a month ago')
L('MAGNEMITE', 28, 13, 'stands', face='left', why='the same')
L('NOSEPASS', 24, 21, 'stands', face='up', why="has always pointed north.  On this hill north is wherever that thing is")
L('TIMBURR', 79, 12, 'walks', path=[(80, 12), (81, 12), (82, 12), (83, 12), (84, 12)], why='carries sleepers up to the gap and goes back for another')
L('GURDURR', 80, 10, 'stands', face='down', why='waits in the gap with nothing to stand on for the next sleeper')
L('CONKELDURR', 91, 12, 'stands', face='left', why="foreman.  Nobody's told him the siding's shut and he isn't going to ask")
L('GEODUDE', 40, 48, 'stands', why='went down the hill in a truck of ballast.  Third stone from the left')
L('GEODUDE', 42, 51, 'stands', face='left', why='another')
L('GRAVELER', 36, 47, 'stands', face='right', why='rolled down after the little ones and has been counting them since')
L('LYCANROC', 74, 41, 'sleeps', why='the one cool place for a mile, and the pack has it')
L('ROCKRUFF', 72, 42, 'sleeps', face='right', why='asleep against the warm side of the big one')
L('ROCKRUFF', 76, 43, 'stands', face='down', why='its turn to keep watch on the wash')
L('DONPHAN', 88, 52, 'stands', face='down', why="there's water a yard down under a dry stream if you know how to ask")
L('PHANPY', 90, 53, 'stands', face='left', why='thirsty, being taught')
L('PHANPY', 85, 51, 'stands', face='right', why='thirsty, not listening')
L('EXCADRILL', 35, 24, 'stands', face='right', why='watches the young one dig and thinks it would have gone in from the side')
L('HELIOLISK', 50, 26, 'stands', face='right', why="lies nearest the gate, with its frill up at the Directorate's yellow lights")
L('MAGNEMITE', 25, 14, 'stands', face='up', why='came for the other two')
L('GEODUDE', 46, 51, 'stands', face='left', why='rolled further than the others and is quietly pleased about it')
L('KLAWF', 99, 23, 'stands', why='sits at the bottom of the face in the hour it has a shadow, waiting for something to have the same idea')
L('BRONZOR', 114, 20, 'stands', face='right', why='hangs in front of the tunnel and hums back at it')
L('DEDENNE', 122, 23, 'stands', face='left', why='has found where the wire goes into the ground')
L('EMOLGA', 14, 49, 'flies', path=[(20, 47), (24, 52), (17, 54)], face='right', why='off the roof of the hut and down to the grass, all day')
L('EMOLGA', 16, 52, 'flies', path=[(22, 55), (15, 46)], face='right', why='after the first one')
L('GROWLITHE', 60, 34, 'stands', face='left', why="the Directorate's.  Knows every smell in the queue by now, and would let half of them through")
L('TRUBBISH', 33, 31, 'stands', face='right', why='grew up behind the tents.  Give a queue three weeks and you get one of these')
L('TRUBBISH', 32, 30, 'stands', face='right', why='or two')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
