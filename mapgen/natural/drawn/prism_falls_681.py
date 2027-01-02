"""Prism Falls (681).  The idea: the river falls twice, and you cross it between.  It comes over the first edge in three, and the road goes from bank to bank between the two rows of falls;
and the rainbow's planted: every bank grows its own colour, red to violet, west to east.  0 the lower lake, 4 the road, 8 the upper lake.
Small places: the one-tree island in the upper lake, and what goes round it; the herbalist's garden, with a hole in the fence that a Farfetch'd made, and her tea cottage
beside it under a green barrel roof, the kind they build in Verdance, with the beds carried on along the window sill (the cottage is Marl's); Iris's easel, set up where she can see all three falls
at once; and the lamp-shrine at the end of the lower path, by the jetty that stops short of the grotto."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(132, 80, '#')
# ---- the high ground: the stair down from the Briarway, and the meadow over in the east
d.area('.', (28, -2), (43, -2), (42, 6), (45, 11), (43, 16), (44, 24), (27, 25), (24, 19), (27, 12), (29, 5)); d.area('.', (86, 18), (93, 13), (104, 12), (113, 16), (113, 26), (104, 29), (90, 26), (84, 24))
# ---- the road's level
d.area('.', (0, 33), (12, 31), (24, 28), (44, 28), (46, 50), (32, 52), (18, 51), (8, 46), (0, 46)); d.area('.', (44, 27), (84, 27), (84, 51), (44, 51)); d.area('.', (84, 27), (92, 31), (104, 32), (116, 30), (124, 33), (132, 34), (132, 46), (122, 48), (108, 51), (84, 51))
# ---- the lower lake's two shores
d.area('.', (16, 53), (26, 53), (28, 58), (30, 64), (34, 69), (44, 70), (62, 71), (70, 74), (68, 78), (50, 79), (28, 78), (22, 74), (18, 69), (12, 65), (11, 59)); d.area('.', (106, 52), (118, 52), (124, 58), (124, 66), (114, 68), (100, 67), (88, 69), (80, 66), (82, 61), (94, 59), (104, 58))
# ---- the upper lake
d.area('~', (54, 6), (66, 3), (76, 5), (86, 10), (90, 15), (86, 22), (82, 27), (42, 27), (43, 18), (47, 11))
d.area('.', (62, 12), (66, 10), (70, 12), (69, 16), (64, 17), (61, 15))                                       # the island
# ---- three rivers, and none of them straight
d.run('~', 6, (48, 24), (48, 30), (45, 36), (44, 42), (46, 47), (46, 56)); d.run('~', 7, (62, 24), (62, 31), (64, 37), (62, 44), (61, 49), (61, 56)); d.run('~', 7, (78, 24), (78, 30), (75, 35), (75, 42), (78, 47), (78, 56))
for a in (((52, 22), (57, 22), (57, 29), (52, 29)), ((67, 22), (73, 22), (73, 29), (67, 29))): d.area('.', *a)                                             # the two rocks that split it
# ---- the lower lake
d.area('~', (30, 60), (38, 55), (52, 54), (70, 54), (86, 55), (94, 58), (88, 62), (82, 66), (84, 70), (78, 74), (66, 72), (58, 69), (46, 69), (36, 68), (31, 64)); d.run('~', 7, (78, 72), (86, 76), (94, 84))
d.area('.', (57, 58), (64, 57), (67, 60), (66, 64), (58, 64), (56, 61))                                       # the grotto's rock
# ---- the wood comes down to the road where it's let
d.area('#', (25, 42), (31, 42), (33, 46), (27, 47)); d.area('#', (98, 57), (106, 53), (109, 56), (104, 60), (99, 61)); d.area('#', (27, 66), (34, 70), (31, 73), (26, 70)); d.area('#', (103, 43), (108, 43), (108, 47), (103, 47)); d.area('#', (17, 44), (19, 44), (19, 49), (15, 48)); d.area('"', (0, 43), (6, 43), (8, 46), (0, 45), on='.'); d.area('v', (118, 43), (131, 42), (131, 46), (118, 47), on='.'); d.area('#', (39, 13), (43, 13), (43, 18), (39, 17))
# ---- the road
d.run('_', 3, (-3, 40), (10, 40), (22, 42), (34, 40), (46, 40), (62, 40), (76, 40), (92, 39), (106, 41), (118, 40), (136, 40), off='~')
d.run('_', 4, (36, -3), (36, 3), off='~'); d.run('_', 3, (36, 3), (36, 11), off='~'); d.run('_', 4, (35, 12), (34, 14), (37, 20), (37, 30), (36, 40), off='~'); d.run('_', 2, (21, 42), (21, 56), (18, 63), (24, 71), (32, 76), (44, 76), (53, 76), off='~'); d.run('_', 2, (111, 41), (111, 57), (106, 62), (92, 64), (84, 65), off='~'); d.run('_', 2, (101, 40), (101, 22), (95, 18), off='~')
# ---- the rainbow, bank by bank
d.area('"', (0, 32), (11, 31), (15, 32), (14, 35), (10, 38), (0, 38), on='.'); d.area('"', (5, 43), (18, 44), (18, 51), (9, 47), on='.'); d.area('"', (24, 45), (34, 42), (40, 44), (42, 50), (30, 52), on='.')
d.area('r', (40, 29), (44, 29), (43, 36), (41, 38), (40, 37), on='.'); d.area('v', (113, 47), (118, 44), (131, 43), (131, 46), (120, 49), on='.'); d.area('r', (48, 31), (59, 30), (60, 37), (50, 38), on='.'); d.area('r', (48, 43), (58, 43), (57, 50), (50, 50), on='.')
d.area('g', (66, 30), (75, 30), (72, 37), (67, 38), on='.'); d.area('g', (65, 44), (73, 43), (75, 50), (65, 50), on='.')
d.area('l', (82, 29), (89, 31), (97, 33), (99, 36), (95, 37), (91, 35), (87, 37), (80, 37), on='.'); d.area('l', (81, 43), (92, 47), (96, 43), (108, 44), (108, 50), (84, 50), on='.')
d.area('v', (102, 32), (116, 30), (126, 33), (126, 37), (110, 38), (102, 38), on='.'); d.area('v', (114, 43), (130, 43), (130, 46), (120, 48), (114, 49), on='.')
d.area('v', (102, 13), (112, 16), (112, 25), (104, 28), (102, 22), on='.'); d.area('p', (87, 19), (93, 14), (99, 13), (98, 17), (93, 21), (92, 24), (88, 23), on='.')
d.area('p', (27, 13), (32, 11), (33, 18), (34, 24), (27, 25), (25, 19), on='.'); d.area('p', (11, 58), (17, 54), (19, 58), (15, 65), (11, 63), on='.'); d.area('p', (24, 55), (28, 59), (30, 66), (25, 67), (22, 61), on='.')
d.area('"', (54, 71), (60, 71), (70, 75), (66, 78), (55, 78), (55, 75), on='.'); d.area('v', (113, 54), (120, 54), (124, 59), (123, 66), (115, 67), (108, 66), (112, 60), on='.'); d.area('p', (88, 66), (102, 65), (100, 67), (88, 69), on='.')
COVER = d.text()
KEY = dict(r='tg_red', g='tg_gold', l='tg_lime', v='tg_violet', p='tg_pink')
h = Sketch(132, 80, 53, rock('chalk'), "0-79| 0", COVER, KEY, wood=['nt_blossom', 'nt_blossom', 'nt_tree_pink'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk')
edge(h, 8, (0, 26), (10, 24), (22, 23), (87, 24), (90, 26), (113, 24), (122, 20)); edge(h, 7, (0, 27), (11, 26), (21, 24), (88, 26), (91, 27), (114, 25), (123, 22)); edge(h, 6, (0, 29), (9, 28), (20, 25), (89, 27), (92, 28), (115, 27), (124, 25)); edge(h, 5, (0, 30), (8, 30), (19, 26), (90, 28), (93, 29), (116, 28), (125, 28))
edge(h, 4, (0, 46), (8, 48), (17, 50), (87, 50), (103, 49), (120, 47), (127, 45)); edge(h, 3, (0, 47), (7, 50), (18, 51), (88, 51), (102, 50), (121, 48), (128, 46)); edge(h, 2, (0, 50), (6, 52), (18, 52), (90, 52), (102, 51), (122, 50), (129, 48)); edge(h, 1, (0, 51), (5, 54), (18, 53), (91, 53), (102, 52), (123, 53), (130, 50))
mass(h, 8, 3, (0, -4), (24, -4), (22, 5), (16, 9), (12, 15), (0, 18)); mass(h, 8, 3, (112, -4), (136, -4), (136, 14), (126, 13), (120, 8)); mass(h, 0, 3, (96, 84), (100, 75), (110, 72), (122, 73), (136, 68), (136, 84))
h.settle(); h.wet &= h.ht % 4 == 0; h.wet |= np.isin(h.c, ['~'])
h.flight(35, 23, 4, 4, 'chalk'); h.flight(100, 26, 2, 4, 'chalk'); h.flight(20, 50, 2, 4, 'chalk'); h.flight(110, 49, 2, 4, 'chalk')
h.planks(40, 39, 49, 41, 'pier'); h.planks(58, 39, 68, 41, 'pier'); h.planks(70, 39, 80, 41, 'pier'); h.planks(79, 62, 86, 64, 'pier'); h.planks(59, 68, 63, 71, 'pier')                         # the jetty stops short of the grotto's rock: you swim the rest
m = mass(h, 0, 2, (58, 56), (66, 56), (66, 60), (58, 60)); h.wild &= ~m; h.wet &= ~m; h.settle(); h.put('pf_minemouth', 61, 57); h.raws += [(1, 62, 59, 22778), (2, 62, 59, 0)]
h.put('pf_lacearch', 33, 5); h.house('mm231', 17, 34)
for x, y in ((4, 33), (32, 48), (12, 45), (53, 33), (70, 47), (92, 47), (108, 33), (119, 32), (110, 18), (30, 17), (119, 57), (25, 61), (14, 57), (60, 75), (40, 9), (65, 13)): h.tree('nt_blossom', x, y)
F = [4939, 4941, 5639]
# ---- the herbalist's: four beds, one to a colour of the falls, a line to dry them on and a well to water them from
h.fence(23, 25, 29); h.fence(27, 31, 29); h.fence(23, 31, 34)
for x, y, t in [(x, y, F[0] if y < 32 else F[1]) for y in (30, 32) for x in (24, 25, 26)] + [(x, y, F[2] if y < 32 else F[0]) for y in (30, 32) for x in (28, 29, 30)]: h.tile(t, (x, y))
for n, x, y in (('pf_well', 26, 35), ('hb_barrel', 22, 31), ('gw_rack', 28, 35)): h.put(n, x, y)
h.tile(F[0], (13, 36), (14, 36)); h.tile(F[1], (19, 36)); h.put('gl_tables', 23, 35); h.tile('pf_stepstone0', (17, 35), (17, 37)); h.tile('pf_stepstone1', (17, 36), (17, 38)); h.put('pf_logbench', 31, 37)
# ---- Iris's pitch
h.put('wr_tripod', 39, 35); h.tile('pf_p_vat_r', (40, 37)); h.tile('pf_p_vat_y', (38, 37)); h.tile('pf_p_vat_b', (40, 38))
# ---- the shrine at the end of the lower path
h.put('pf_shrine', 52, 72); h.tile(F[2], (51, 74), (54, 74)); h.tile(F[1], (51, 73), (54, 73))
# ---- a boat at each landing, tied up
for n, x, y in (('hb_boat1', 55, 65), ('hb_post1', 58, 68), ('hb_post1', 64, 68), ('hb_boat2', 80, 65)): h.put(n, x, y)
# ---- what stands in the water: stones under the falls, reeds where it's slack
for n, x, y in (('x_boulder_grey', 53, 27), ('x_boulder_grey', 84, 28), ('x_boulder_grey', 51, 55), ('x_boulder_grey', 72, 56), ('x_boulder_grey', 28, 69), ('x_boulder_grey', 82, 71), ('nt_reed1', 45, 14), ('nt_reed1', 46, 13), ('nt_reed1', 51, 9), ('nt_reed1', 88, 18), ('nt_reed1', 87, 19), ('nt_reed1', 33, 58), ('nt_reed1', 34, 57), ('nt_reed1', 38, 67),
                ('nt_reed1', 80, 45), ('nt_reed1', 90, 60), ('nt_reed1', 63, 16), ('nt_reed1', 61, 14), ('nt_reed1', 62, 15)): h.put(n, x, y)
h.tile('cs_wrock0', (47, 30), (63, 31), (79, 31), (45, 56), (63, 55)); h.tile('cs_wrock1', (45, 32), (65, 34), (81, 30), (48, 57), (77, 56))
for n, x, y in (('pf_signpost', 30, 28), ('pf_signpost', 8, 37), ('pf_signpost', 124, 37), ('pf_wlamp', 32, 20), ('pf_wlamp', 83, 35), ('pf_wlamp', 23, 46), ('pf_wlamp', 113, 45), ('wr_tripod', 55, 36)): h.put(n, x, y)
# ---- who lives here
h.life('MILOTIC', 58, 9, 'swims', path=[(73, 9), (73, 19), (58, 19), (58, 9)], face='right', why='goes round the island, and has all morning; people come for the falls and end up watching this')
h.life('FEEBAS', 60, 17, 'swims', path=[(60, 15)], why='in the reeds, watching it go by')
h.life('FEEBAS', 62, 18, 'swims', path=[(65, 18)], why='also watching, and thinking')
h.life('CHIMECHO', 32, 10, 'stands', face='right', why='hangs about the arch, because the wind comes through it')
h.life('FARFETCHD', 27, 31, 'bolts', face='down', why="in the herbalist's beds, through the gap it made, after the only leek")
h.life('JUMPLUFF', 45, 25, 'flies', path=[(92, 25)], why='lets the spray carry it along the top of all three falls, and walks back')
h.life('FLOATZEL', 69, 31, 'sleeps', face='right', why='has eaten')
h.life('GOLDEEN', 62, 37, 'swims', path=[(62, 33)], face='up', why='between the two falls, going up to look and thinking better of it')
h.life('RIBOMBEE', 51, 36, 'flies', path=[(70, 36), (70, 33), (110, 33)], face='right', why='does the banks in order, red to violet, and mixes them on its legs')
h.life('PSYDUCK', 61, 68, 'stands', face='up', why='on the end of the jetty with its head in its hands; the falls are very loud')
h.life('SPRITZEE', 112, 60, 'grazes', why='one of a pair that nest in the violets')
h.life('SPRITZEE', 116, 57, 'sleeps', why='and it is on the nest')
h.life('GIRAFARIG', 88, 45, 'grazes', face='left', why='eating the green stripe out of the rainbow from both ends')
h.tall[h.box(58, 68, 64, 71)] = False                                                                    # no grass through the boards
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
