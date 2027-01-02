"""Windfall Row (521), Hale's orchard.

One sentence: a whole hillside planted in rows by one family, a fruit to a step, and at the end of one of the rows the trees have started to go to glass.
The big thing: the bank.  It comes in at the top left and goes down across the whole map to the mill; the forest road runs along the foot of it and everything the Hales own stands on it in ranks.
Who lives here: Hales, and whatever is waiting for something to fall.  Bees in a wall, Mankeys that throw, a Greedent and two learners, a Munchlax with a long afternoon ahead of it, gulls in the mill, a Spinda that has been at the press.
Small places: the bee wall over the bend of the road; the yard with its washing, well and milk cow; the potter by the water; the press and the cider house with its door shut; the mill with its sails lying where they came down;
the walled garden behind the thirteenth row; the bench at the edge where the leat goes over into the sea; the end of the lane, where nobody has picked anything this year.
The houses: red tiles for the Hales, straw for the potter, brick for the cider.  The mill's the one everybody can see: eight-sided, white, a cap on it and no sails.  (Ford, 2027-01-02: real drawings, in place of a painted
tower and three log houses with their roofs dyed.)
Heights: 0 the sea at the bottom left (the same bight the Ferrymen's Mile bends round).  3 the road, the farm, the medlars, the plums and the press.  4 the low apples.  5 cherries, apples, pears.  6 and 7 the top of the hill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(120, 70, '#'); R = lambda *p: d.area('.', *p)
# ---- the ground
R((-1, 8), (12, 8), (11, -1), (22, -1), (26, 4), (32, 7), (40, 9), (50, 13), (62, 14), (64, 40), (58, 42), (50, 38), (43, 38), (35, 34), (27, 30), (20, 25), (15, 20), (9, 16), (4, 13), (-1, 13))            # the forest road, the bank over it and the cherries on the bank
R((11, 31), (18, 28), (26, 29), (33, 32), (40, 37), (41, 44), (38, 47), (24, 46), (15, 46), (10, 42), (9, 35))                                   # the medlars, the potter
R((22, 46), (38, 44), (40, 49), (37, 54), (40, 61), (8, 61), (7, 56), (13, 53), (20, 52))                                                        # the pond, and the edge over the sea
R((40, 38), (58, 36), (64, 39), (64, 64), (63, 71), (57, 71), (57, 68), (55, 66.5), (54, 64), (56, 56), (51, 54), (42, 54), (39, 47))                                  # the farm and the way in
R((62, 27), (70, 26), (70, 11), (75, 9), (90, 9), (91, 7), (101, 7), (102, 9), (111, 9), (117, 13), (116, 24), (111, 28), (109, 41), (97, 43), (90, 43), (71, 41), (62, 38))                                    # apples, pears, the mill
R((62, 39), (80, 41), (97, 45), (106, 46), (113, 43), (117, 45), (116, 51), (111, 56), (113, 66), (102, 68), (94, 67), (84, 67), (75, 67), (75, 66), (62, 66))      # the lane, plums, the press
d.area('#', (-1, 5), (5, 5), (5, 9), (-1, 9)); d.area('#', (-1, 12), (5, 12), (5, 15), (-1, 15))                                             # the forest gate: three wide, no way round the cordon
d.area('&', (57, 14), (70, 14), (70, 25), (66, 27), (62, 26), (62, 20), (57, 19))                                                                # glass
# ---- the leat: out of the hill, over the bank, under the road, past the potter to the pond, and off the edge
d.run('%', 2, (36, -2), (36, 31), (34, 35), (32, 39), (32, 47), off=''); d.area('%', (25, 50), (29, 47), (35, 46), (38, 48), (36, 53), (31, 55), (26, 54)); d.run('%', 2, (31, 53), (31, 64), off='')
# ---- roads
d.run('_', 3, (-2, 10.5), (12, 10.5), (17, 12.5), (24.5, 18), (29, 23.5), (33, 28.5), (39, 28.5), (46, 32.5), (54, 38), (59, 43), (60.5, 46), off='%'); d.run('_', 3, (60.5, 72), (60.5, 60), (59.5, 56), (59.5, 48), (60.5, 44), (60.5, 22))
d.run('_', 3, (60, 46.5), (72, 46.5), (80, 47.5), (92, 47.5), (102, 48.5)); d.run('_', 2, (54, 36), (54, 26), (50, 23), (46, 23)); d.run('_', 2, (88, 47), (88, 29), (93, 28), (93, 25), (99, 25)); d.run('_', 3, (101.5, 48), (101.5, 40)); d.area('_', (96, 48), (104, 48), (105, 53), (109, 53), (108, 56), (102, 57), (97, 55))
d.area('_', (44, 47), (57, 45), (60, 47), (60, 51), (50, 52), (44, 50))                                                                          # the farmyard
# ---- long grass
G = lambda *p: d.area('"', *p, on='.')
G((14, 7), (19, 9), (23, 13), (28, 17), (29, 21), (22, 15), (14, 10)); G((14, 16), (20, 19), (27, 26), (31, 31), (22, 28), (17, 24)); G((9, 54), (22, 53), (25, 56), (22, 61), (9, 61)); G((37, 34), (44, 37), (43, 41), (38, 40)); G((65, 40), (72, 41), (80, 42), (80, 45), (66, 45))
G((106, 10), (112, 11), (116, 14), (115, 21), (109, 20)); G((108, 46), (113, 44), (116, 46), (115, 51), (111, 55), (109, 52)); G((33, 55), (40, 54), (40, 61), (33, 61)); G((61, 52), (64, 52), (64, 64), (62, 64)); G((98, 28), (108, 28), (109, 35), (98, 36))
G((11, 32), (18, 30), (27, 32), (30, 35), (30, 40), (24, 43), (12, 42), (10, 38)); d.area('_', (64, 47), (73, 47), (72, 50), (64, 50))
P = lambda *p: d.area('p', *p, on='.')                                                                                                          # petals, in drifts under the cherries
P((38, 15), (41, 15), (47, 17), (50, 19), (57, 20), (57, 22), (49, 20), (43, 19), (38, 17)); P((23, 10), (30, 10), (33, 14), (33, 16), (29, 14), (25, 12)); P((45, 26), (52, 26), (52, 28), (43, 28)); P((49, 23), (56, 23), (58, 26), (55, 26))
G((89, 59), (93, 59), (93, 64), (89, 64)); G((104, 24), (111, 24), (110, 28), (106, 28))
COVER = d.text() + '''
// hedges round the plums, and between the twelve rows and the thirteenth
52-58| 82 h
22-23| 61 ____
// flowers
44| 56 f
46| 50 ff
39-40| 62 ff
27| 44 fff
8| 13 ff
54| 60 f
41| 45 ff
'''
KEY = dict(f=[5638, 5650, 5646], p=[6886, 6886, 6878])
h = Sketch(120, 70, 53, rock('chalk'), "0-69| 3", COVER, KEY, wood=['tr_oak'], wood2={'&': ['x_tree_glass']}, roads=[('auto', 'DirtDark', 'rejuvenation'), ('auto', 'Dirt', 'rejuvenation')], steps='chalk', pond=('auto', 'Sea(Grass)', 'rejuvenation'), ease=False)
# ---- the bank: two lines close together all the way down the forest road; from the lane on they part and there's a step of low apples between them
mass(h, 3, 1, (12, -1), (12, 3), (15, 3), (15, 6), (19, 6), (19, 9), (23, 9), (23, 13), (28, 13), (28, 17), (33, 17), (33, 21), (37, 21), (37, 27), (41, 27), (41, 29), (50, 29), (50, 31), (55, 31), (55, 33), (57, 33), (57, 37), (64, 37), (64, 39), (71, 39), (71, 41), (81, 41), (81, 42), (90, 42), (90, 44), (97, 44), (97, 46), (106, 46), (106, 44), (113, 44), (113, 42), (121, 42), (121, -1))
mass(h, 4, 1, (13, -1), (13, 2), (17, 2), (17, 5), (20, 5), (20, 8), (24, 8), (24, 12), (29, 12), (29, 16), (34, 16), (34, 20), (38, 20), (38, 26), (42, 26), (42, 28), (51, 28), (51, 30), (56, 30), (56, 32), (58, 32), (58, 36), (64, 36), (64, 32), (74, 32), (74, 34), (83, 34), (83, 35), (95, 35), (95, 44), (108, 44), (108, 41), (112, 41), (112, 39), (121, 39), (121, -1))
mass(h, 5, 1, (16, -1), (16, 2), (20, 2), (20, 4), (24, 4), (24, 7), (30, 7), (30, 9), (38, 9), (38, 11), (42, 11), (42, 13), (49, 13), (49, 15), (70, 15), (70, 22), (77, 22), (77, 23), (89, 23), (89, 27), (96, 27), (96, 32), (98, 32), (98, 42), (107, 42), (107, 36), (110, 36), (110, 28), (121, 28), (121, -1))
mass(h, 6, 1, (18, -1), (18, 1), (21, 1), (21, 3), (25, 3), (25, 6), (31, 6), (31, 8), (39, 8), (39, 10), (43, 10), (43, 12), (50, 12), (50, 14), (69, 14), (69, 11), (74, 11), (74, 9), (90, 9), (90, 7), (101, 7), (101, 9), (112, 9), (112, 11), (121, 11), (121, -1))
# the back of the hill the beck comes out of, on the Ferrymen's Mile
mass(h, 3, 1, (64, 71), (64, 66), (75, 66), (75, 65), (88, 65), (88, 66), (100, 66), (100, 71))
mass(h, 4, 1, (66, 71), (66, 67), (76, 67), (76, 66), (87, 66), (87, 67), (98, 67), (98, 71)); mass(h, 5, 1, (68, 71), (68, 68), (77, 68), (77, 67), (86, 67), (86, 68), (96, 68), (96, 71))
low = lambda *p: Canvas(120, 70, '.').area('#', *p)
for n, p in ((3, ((14, 71), (14, 66), (20, 66), (20, 63), (25, 63), (25, 61), (36, 61), (36, 62), (40, 62), (40, 64), (44, 64), (44, 71))), (2, ((18, 71), (18, 67), (21, 67), (21, 64), (26, 64), (26, 62), (35, 62), (35, 63), (39, 63), (39, 65), (42, 65), (42, 71))), (1, ((19, 71), (19, 68), (22, 68), (22, 65), (27, 65), (27, 63), (34, 63), (34, 64), (38, 64), (38, 66), (41, 66), (41, 71)))):
    m = low(*p); h.ht[m] = np.minimum(h.ht[m], n - 1)
h.settle(); h.wild &= h.ht > 0; h.wet |= h.ht == 0
for x, y, w, n in ((59, 35, 3, 2), (53, 29, 2, 2), (87, 41, 2, 1), (87, 34, 2, 1), (92, 26, 2, 1), (73, 21, 2, 1), (100, 41, 3, 1), (100, 43, 3, 1), (100, 45, 3, 1)): h.flight(x, y, w, n, 'chalk')
h.planks(34, 27, 37, 29, 'pier'); h.fence(66, 71, 51); h.fence(74, 81, 51)
# the orchard floor: grazed short and darker, field by field
for f in (((37, 12), (42, 13), (49, 15), (57, 16), (59, 20), (59, 28), (52, 28), (42, 26), (38, 21)), ((70, 23), (77, 23), (87, 24), (87, 33), (76, 32), (73, 31), (63, 31), (63, 28), (70, 27)), ((64, 33), (73, 33), (83, 36), (83, 40), (72, 39), (64, 37)),
          ((70, 10), (86, 9), (88, 21), (76, 21), (70, 21)), ((87, 11), (99, 10), (108, 13), (108, 19), (102, 21), (95, 23), (86, 22)), ((88, 28), (94, 28), (95, 41), (89, 41)), ((64, 52), (87, 52), (87, 65), (64, 65)), ((93, 57), (109, 57), (109, 65), (93, 65))): h.shade(f)
# ---- the rows, planted along the hill, tree by tree
h.trees('nt_blossom', (21, 5), (24, 9), (27, 9), (31, 13), (38, 13), (41, 14), (44, 15), (47, 15), (50, 17), (53, 17), (38, 18), (44, 19), (50, 21), (53, 21), (46, 25), (49, 25), (56, 26)); h.trees('x_tree_glass', (56, 22))                 # the last cherry of the second row
h.trees('nt_tree_red', (71, 24), (74, 24), (77, 25), (80, 25), (83, 25), (74, 28), (77, 29), (80, 29), (83, 30), (65, 34), (68, 34), (71, 35), (74, 36), (77, 36), (80, 37), (64, 29), (67, 29), (71, 11), (74, 11), (77, 10), (80, 10), (71, 16), (74, 16), (78, 14), (76, 19), (83, 19), (84, 10))
h.trees('nt_lime', (88, 12), (91, 11), (94, 12), (97, 12), (100, 13), (103, 13), (86, 16), (89, 16), (95, 16), (98, 16), (101, 17), (104, 17), (88, 20), (91, 22), (96, 20), (99, 20), (89, 30), (90, 36), (93, 36), (90, 39), (93, 39))
h.trees('nt_olive', (12, 32), (15, 32), (18, 31), (21, 32), (24, 32), (27, 33), (17, 36), (20, 36), (24, 36), (27, 37), (12, 40), (15, 40), (22, 41), (25, 41), (28, 41))
h.trees('nt_pine_purp', *[(x, y) for x in (65, 68, 71, 74, 77, 80) for y in (53, 55, 57, 61, 63)], (84, 53), (84, 55), (84, 57))
h.trees('x_tree_dry', (90, 53), (93, 52), (94, 58), (97, 58), (100, 58), (103, 58), (95, 62), (98, 62), (101, 62), (104, 62))
h.house('mo18', 50, 44); h.house('gl_cottage', 106, 52); h.house('hg61', 42, 44)                    # the farmhouse, red tiles and flower boxes; the cider house, brick, for the cellar under it; the potter's, straw, with a pipe for the stove and one for the kiln
h.put('dv13', 99, 32)                                                                                # the mill: white stone, eight-sided, and a cap on it with nothing to turn
for x, y, k in [(x, 58, 'm') for x in range(89, 93)] + [(x, 64, 'm') for x in range(89, 93)] + [(88, y, 'v') for y in (59, 62, 63)] + [(93, y, 'v') for y in range(59, 64)] + [(88, 58, 'w'), (93, 58, 'e'), (88, 64, 'w'), (93, 64, 'e')]: h.tile('nr_wall_' + k, (x, y))      # the walled garden
for n, x, y in (('pf_well', 45, 49), ('hb_washline', 46, 44), ('hb_crates4', 47, 51), ('pf_hayrick', 39, 45),                       # the yard
                ('pf_wagon', 62, 41), ('pf_stall2', 67, 48), ('hb_boxes2', 70, 48),                                                            # the hay cart, the farm stand
                ('hb_keg', 38, 41), ('hb_keg', 39, 41), ('hb_keg', 38, 39), ('wr_firering', 37, 42),                                         # the potter, by the water and the clay
                ('nr_wall_w', 39, 23), ('nr_wall_e', 40, 23),                                                                                  # the bee wall
                ('cv_pump', 101, 53), ('hb_barrels', 104, 53), ('hb_barrels', 99, 50), ('hb_cask', 98, 50), ('hb_cask', 97, 51), ('hb_barrel2', 109, 53),          # the press
                ('hb_plank', 99, 30), ('hb_plank', 103, 31), ('hb_plank', 104, 35),                                                            # what came down off the mill
                ('cr_clear_e', 58, 19), ('cr_clear_t', 58, 26), ('cr_clear_c', 57, 21), ('cr_clear_c', 65, 27), ('cr_clear_e', 70, 27),          # glass, getting out
                ('hb_boxes', 86, 26), ('hb_boxes2', 86, 35), ('hb_boxes', 62, 35), ('pf_logbench', 57, 25), ('pf_logbench', 28, 58), ('pf_logbench', 8, 8),
                ('pf_seastack', 23, 66), ('nt_reed1', 24, 51), ('nt_reed1', 38, 50), ('nt_reed1', 27, 54), ('nt_reed1', 36, 45), ('pf_lantern', 57, 40), ('pf_lantern', 33, 24)): h.put(n, x, y)
h.trees('tr_oak', (44, 36), (110, 47), (57, 66), (55, 53))
# ---- signs
for n, x, y in (('pf_signpost', 71, 27), ('pf_signpost', 63, 50), ('pf_signpost', 48, 21), ('pf_signpost', 92, 30), ('pf_signpost', 88, 54), ('pf_signpost', 20, 42), ('pf_signpost', 56, 63), ('pf_shrine', 26, 20)): h.put(n, x, y)
# ---- who lives here
L = h.life
L('COMBEE', 39, 21, 'flies', [(44, 17), (40, 24)], why='to the cherries and back to the wall'); L('COMBEE', 43, 23, 'flies', [(50, 20), (40, 22)], why='the same, the other way'); L('COMBEE', 38, 25, 'flies', [(33, 15), (39, 23)], why='further out than she should be')
L('CHERUBI', 47, 18, face='down', why='three of them, who think they are hanging on a tree'); L('CHERUBI', 48, 18, face='down', why='the second'); L('CHERUBI', 49, 19, face='right', why='the third has worked it out')
L('MANKEY', 73, 14, face='down', why='the troop: this one drops them'); L('MANKEY', 76, 13, face='left', why='this one catches'); L('MANKEY', 72, 18, 'walks', [(76, 18)], why='this one runs off with them')
L('GREEDENT', 66, 36, 'stands', why='windfalls: orchard law says it may'); L('SKWOVET', 68, 37, 'bolts', face='left', why='learning'); L('SKWOVET', 70, 37, 'bolts', face='left', why='learning too')
L('MUNCHLAX', 19, 34, 'sleeps', why='under the medlars with the cores all round it'); L('FIDOUGH', 53, 46, 'sleeps', why='on the warm side of the farmhouse'); L('MUDSDALE', 65, 43, face='left', why='the cart horse, let out of the shafts')
L('PIDOVE', 52, 48, 'grazes', why='pecking about the yard'); L('PIDOVE', 54, 47, 'grazes', why='pecking'); L('MILTANK', 43, 48, 'grazes', why='waiting for somebody with a bucket')
L('LOTAD', 29, 50, 'swims', [(34, 50), (32, 53)], why='three in a line across the pond'); L('LOTAD', 28, 50, 'swims', [(33, 50), (31, 53)], why='behind it'); L('LOTAD', 27, 51, 'swims', [(32, 51), (30, 53)], why='last'); L('KRICKETOT', 14, 57, face='left', why='come to hear the big one play'); L('KRICKETOT', 14, 59, face='left', why='and this one')
L('WINGULL', 104, 38, face='down', why='lives in the mill and pays no rent'); L('WINGULL', 105, 33, face='left', why='nor does this'); L('WINGULL', 101, 32, 'flies', [(107, 36), (96, 40)], why='round where the sails were'); L('HOPPIP', 104, 30, 'flies', [(94, 34), (86, 43)], why='off the hill on the wind')
L('SPINDA', 100, 56, 'grazes', why='has been at the press'); L('GOSSIFLEUR', 17, 9, face='down', why='three down off the bank, dancing at nobody'); L('GOSSIFLEUR', 19, 10, face='down', why='the second'); L('GOSSIFLEUR', 21, 12, face='down', why='the third')
L('SENTRET', 58, 28, face='right', why='stands on its tail looking at the glass and does not go in'); L('SMOLIV', 87, 29, 'walks', [(87, 38)], why='in the lane between the apples and the pears'); L('SMOLIV', 87, 28, 'walks', [(87, 37)], why='behind it')
L('WINGULL', 30, 66, 'flies', [(36, 64), (26, 67)], why='comes up over the edge'); L('KRICKETOT', 97, 60, 'bolts', why='in the quinces')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
