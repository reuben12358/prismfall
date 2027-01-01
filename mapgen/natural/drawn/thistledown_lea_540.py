"""Thistledown Lea (540), drawn by Aster.

WHAT IT IS.  A park whose family died out.  One big house on a rise looks straight down its own drive, over its avenue and its water stairs, to an island in the river; and on the island there's
the last Thistledown's grave, with a Houndstone lying on it.  You can see it from the landing.  You can't get to it yet.  That's what you'd tell a friend.
THE BIG THING.  The water.  The stream out of the Gossamer comes in at the east no wider than a road, and somebody's grandfather had it dug out until it was as broad as the view he wanted.
It fills the south from side to side and it's never in a hurry.  Everything else is laid out to be looked at from the house: the drive runs from the door to the shore in one straight line.
WHO LIVES HERE.  Nobody has mown it in years, so it's come up in thistles, and half of what blows over the Lea is thistledown and the other half is Hoppip.  Ponyta run the ring because the
drover's do.  Bibarel have the mill.  Crows have the manor lawn, and up there the green stops: the limes of the avenue go bare one pair at a time as you climb, and somebody keeps the lamps lit.
SMALL PLACES.  The grave on the island.  The gallop, worn into a ring.  The mowers' camp, three ricks in and a whole park to go.  The mill Bibarel dammed.  The topiary that's got loose.
2 the park, 0 the water meadow, 3 to 5 the manor's rise, 3 and 4 the mine hill and the hill behind the bamboo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(130, 64, '#'); R = lambda *p: d.area('.', *p)
# ---- the west: the way in over the bridge, the mine, the herbalist, the gallop
R((19, 57), (26, 57), (30, 59), (29, 62), (25, 65), (19, 65), (18, 61)); R((14, 43), (30, 43), (35, 46), (33, 50), (14, 50)); R((12, 36), (22, 33), (36, 30), (36, 42), (28, 44), (14, 44))
R((4, 26), (14, 26), (17, 30), (24, 34), (20, 39), (12, 37), (1, 36), (-1, 31)); R((22, 4), (32, 4), (32, 8), (29, 13), (29, 17), (21, 17), (19, 10)); R((20, 16), (28, 14), (36, 13), (46, 14), (50, 19), (51, 30), (36, 33), (18, 33), (19, 25))
# ---- the middle: under the house, down to the landing
R((34, 29), (52, 27), (60, 26), (64, 23), (69, 23), (73, 25), (79, 22), (86, 24), (90, 30), (90, 41), (74, 43), (50, 43), (44, 43), (34, 42)); R((54, 12), (73, 11), (72, 18), (69, 20), (63, 20), (57, 18))
R((54, 40), (78, 40), (79, 50), (72, 50), (70, 48), (54, 48), (50, 44)); R((74, 36), (92, 36), (93, 42), (90, 49), (78, 49), (76, 42))
# ---- the east: the ha-ha and the garden behind, the bamboo, the way to the Gossamer, the mill
R((88, 1), (93, 1), (93, 12), (95, 20), (95, 30), (88, 30), (89, 22), (88, 12)); R((78, 4), (82, 1), (90, 1), (91, 7), (86, 10), (80, 10), (77, 7))
R((88, 27), (102, 27), (103, 19), (110, 17), (118, 18), (122, 23), (122, 28), (126, 28.6), (128, 30), (131, 30), (131, 34), (128, 34), (126, 36), (120, 37), (113, 40), (109, 44), (94, 44), (89, 38)); R((92, 40), (103, 40), (106, 45), (104, 50), (92, 50), (90, 45))
# ---- the water, from the Gossamer's stream to the broad
d.area('~', (131, 50), (125, 50), (121, 51), (110, 50), (101, 50), (96, 49), (91, 49), (85, 50), (80, 49), (78, 50.5), (72, 50.5), (70, 47), (59, 47), (54, 46), (47, 47), (42, 49), (37, 51), (31, 51), (27, 49), (12, 49), (6, 51), (-2, 51),
       (-2, 60), (9, 60), (18, 57), (31, 57), (40, 58), (47, 61), (60, 62), (72, 60), (84, 61), (95, 60), (101, 58), (110, 57), (118, 55), (124, 55), (126, 54), (131, 54))
d.area('.', (62, 52), (65, 50.5), (70, 51), (74, 52), (74, 55), (68, 57), (63, 56), (61, 54), on='~')
d.area('~', (97, 48), (104, 48), (106, 51), (95, 51)); d.area('.', (93, 45), (97, 45), (97, 48), (93, 48), on='~')
# ---- the roads: the house's own drive in stone, and the Weavers' Road in dirt, that has worn straight through it
d.run('=', 3, (66.5, 9), (66.5, 47), off='~'); d.area('=', (62, 12), (72, 12), (72, 17), (69, 19), (63, 19)); d.area('.', (64, 37), (66, 36), (66, 39), (64, 40), on='='); d.area('.', (67, 43), (69, 42), (69, 45), (67, 45), on='=')
d.run('_', 3, (22.5, 66), (22.5, 42), (25, 39), (34, 36), (47, 35), (58, 33.5), (66, 33.5), (78, 35.5), (88, 34), (98, 34.5), (108, 32.5), (117, 33.5), (124, 32.4), (132, 31.5), off='~')
d.run('_', 2, (9, 25), (10, 29), (15, 33), (21, 36), (24, 39), off='~'); d.run('_', 2, (26, 7), (24, 12), (23, 18), (23, 26), (26, 32), (28, 37), off='~'); d.run('_', 3, (98.5, 34), (98.5, 47), off='~')
d.run('_', 2, (91, 32), (91.5, 24), (90, 15), (91, 7), (87, 4), (82, 5), off='~')
# ---- the gallop, worn into a ring
d.run('_', 2, (35, 18), (43, 18), (45, 20), (45, 25), (43, 27), (35, 27), (33, 25), (33, 20), (35, 18))
# ---- what has come up since the last mowing
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (56, 24), (64, 23), (64, 27), (58, 28), (55, 26)); G('a', (69, 24), (74, 25), (75, 28), (69, 28)); G('y', (55, 27), (64, 26), (64, 32), (58, 32), (53, 29)); G('y', (69, 27), (77, 27), (77, 31), (74, 33), (69, 32))
G('v', (29, 33), (35, 31), (51, 28), (55, 28), (58, 31), (54, 33), (46, 34), (40, 34), (33, 37), (29, 36)); G('v', (-1, 31), (6, 30), (11, 34), (16, 38), (8, 37), (-1, 36)); G('v', (101, 37), (109, 34), (122, 35), (131, 34.5), (131, 37), (117, 38), (112, 41), (107, 44), (102, 41)); G('v', (78, 31), (83, 27), (89, 25), (89, 30), (83, 34), (78, 35)); G('v', (22, 11), (24, 9), (24, 14), (21, 17))
G('p', (44, 40), (49, 37), (63, 35), (63, 38), (56, 42), (42, 43)); G('p', (93, 31), (99, 27), (107, 27), (117, 30), (124, 29), (131, 29), (131, 31), (122, 32), (110, 31), (101, 33), (94, 33)); G('p', (72, 36), (78, 37), (74, 41), (70, 41), (70, 36))
G('g', (25, 45), (29, 44), (34, 46), (35, 50), (31, 51), (28, 48)); G('g', (15, 44), (19, 44), (20, 46), (17, 49), (11, 49)); G('g', (51, 44), (62, 44), (59, 46), (54, 46), (48, 47)); G('g', (70, 44), (76, 44), (79, 47), (78, 48), (72, 47)); G('g', (100, 44), (106, 45), (105, 50), (101, 49)); G('g', (86, 47), (93, 46), (93, 49), (84, 50))
G('"', (13, 39), (21, 39), (20, 42), (13, 42)); G('"', (26, 40), (36, 38), (38, 41), (34, 43), (26, 42)); G('"', (18, 18), (21, 17), (21, 24), (20, 31), (18, 31)); G('"', (26, 17), (28, 17), (28, 27), (26, 25)); G('"', (28, 14), (47, 14), (48, 16), (30, 16)); G('"', (47, 17), (51, 20), (51, 28), (48, 28)); G('"', (102, 19), (105, 19), (106, 27), (100, 27)); G('"', (117, 19), (122, 23), (121, 29), (117, 27)); G('"', (19, 11), (22, 10), (21, 17), (19, 17))
G('"', (77, 5), (80, 3), (80, 10), (78, 10)); G('"', (92, 2), (94, 3), (94, 18), (92, 16)); G('"', (88, 14), (90, 18), (90, 30), (88, 30)); G('"', (12, 29), (17, 31), (19, 34), (13, 31)); G('"', (1, 26), (8, 26), (8, 29), (1, 30))
G('m', (75, 36), (93, 36), (93, 42), (88, 44), (80, 44), (76, 41))
# ---- how high
hi = Canvas(130, 64, '2'); V = lambda n, *p: hi.area(n, *p)
V('1', (-2, 45), (6, 45), (12, 43), (30, 43), (36, 42), (43, 44), (55, 44), (58, 42), (75, 42), (78, 44), (87, 45), (93, 43), (101, 43), (101, 44), (108, 44), (113, 46), (119, 45), (122, 45), (132, 45), (132, 66), (-2, 66))
V('0', (-2, 48), (7, 47), (13, 44), (30, 44), (36, 46), (45, 46), (54, 46), (59, 43), (74, 43), (77, 46), (88, 47), (94, 44), (100, 44), (101, 45), (107, 45), (113, 48), (122, 48), (132, 48), (132, 66), (-2, 66))
V('3', (44, -2), (46, 8), (47, 16), (53, 21), (60, 23), (74, 23), (77, 18), (85, 18), (87, 20), (86, 12), (79, 11), (77, 6), (79, -2)); V('4', (48, -2), (48, 8), (50, 15), (55, 20), (61, 22), (71, 22), (75, 18), (75, 11), (76, 5), (76, -2)); V('5', (51, -2), (51, 8), (52, 14), (56, 19), (63, 21), (70, 21), (73, 17), (73, 10), (73, -2))
V('3', (-2, -2), (15, -2), (17, 10), (18, 18), (16, 24), (15, 26), (4, 26), (-2, 23)); V('4', (-2, -2), (12, -2), (14, 10), (15, 18), (13, 25), (5, 25), (2, 20), (-2, 19))
V('3', (94, -2), (95, 12), (98, 18), (104, 16), (112, 14), (117, 16), (121, 16), (123.6, 12), (123, 6), (125, 1), (125, -2))
COVER = d.text()
KEY = dict(v='tg_violet', p='tg_pink', g='tg_gold', a='tg_ash', y='tg_straw', m=['gr_worn00', 'gr_worn01', 'gr_worn10', 'gr_worn11'])
h = Sketch(130, 64, 53, EARTH, "0-63| 2", COVER, KEY, wood=['tr_oak'], roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'pale')], steps='red')
h.ht = hi.g.astype(int); h.settle()
for x0, x1, y in ((104, 122, 14), (104, 122, 15), (104, 122, 16), (104, 121, 17), (119, 122, 18), (119, 122, 19), (107, 124, 46), (107, 124, 47), (107, 125, 48)): h.noplant[y, x0:x1] = True      # no trees right under these two banks: you should see them
h.flight(65, 20, 3, 3, 'grey'); h.flight(21, 42, 3, 2, 'red'); h.flight(65, 41, 3, 2, 'grey'); h.flight(97, 42, 3, 2, 'red')
h.put('sh_big', 58, 1); h.put('pf_minemouth', 8, 23)
# ---- the old stone bridge
for y in range(48, 58):
    for x, k in ((20, 'w'), (21, 'm'), (22, 'm'), (23, 'm'), (24, 'e')): h.raws += [(0, x, y, K.P1('sb_m') if k == 'm' else h.water if 48 < y < 57 else K.SH_GRASS[y % 2][x % 2]), (1, x, y, 0 if k == 'm' else K.P1('sb_' + k)), (2, x, y, 0)]
h.clear(20, 48, 24, 57)
# ---- the avenue: limes, but for the ones near the house
for n, x, y in (('x_dead_bone', 61, 27), ('x_dead_ash', 70, 24), ('x_tree_ash', 70, 27), ('x_tree_dry', 61, 30), ('x_tree_dry', 70, 30), ('nt_lime', 61, 36), ('nt_lime', 70, 36), ('nt_lime', 61, 39), ('nt_lime', 70, 39), ('nt_lime', 61, 44), ('nt_lime', 70, 44),
# ---- park trees: a round clump on the terrace, one in the gallop, the ones that lean over the water
                ('tr_oak2', 37, 38), ('tr_oak2', 40, 37), ('tr_oak2', 43, 38), ('tr_oak2', 40, 39), ('tr_oak', 18, 20), ('tr_oak', 19, 27), ('tr_oak2', 27, 33), ('tr_oak2', 26, 20), ('tr_oak2', 39, 22), ('tr_oak2', 48, 25), ('tr_oak', 53, 37), ('tr_oak2', 114, 30), ('tr_oak2', 117, 29), ('tr_oak2', 95, 29), ('tr_oak2', 125, 36), ('tr_oak2', 16, 40), ('tr_oak2', 13, 39), ('tr_oak2', 28, 38),
                ('nt_olive', 35, 46), ('nt_olive', 47, 44), ('nt_olive', 28, 57), ('nt_olive', 88, 47), ('nt_olive', 105, 47), ('nt_olive', 12, 46), ('tr_pine2', 62, 53), ('tr_pine2', 72, 53),
                ('sp:silk0', 125, 27), ('sp:silk0', 127, 35)): h.tree(n, x, y)
h.put('pf_g_tree6', 76, 16)
for n, x, y in (('gl_lamp', 64, 22), ('gl_lamp', 68, 22), ('gl_lamp', 64, 30), ('gl_lamp', 68, 30), ('nr_col', 64, 17), ('nr_col', 68, 17), ('mn_statue', 71, 12), ('mn_bench', 59, 16), ('mn_deadplant', 63, 11), ('mn_deadplant', 69, 11),
# ---- the topiary
                ('lm_topiary', 54, 11), ('lm_topiary', 56, 11), ('lm_topiary', 54, 14), ('nt_shrub1', 57, 13), ('nt_shrub0', 60, 14), ('nt_shrub1', 57, 16), ('nt_shrub0', 54, 16),
# ---- the herbalist
                ('sh_small', 29, 1), ('pf_p_vat_b', 28, 8), ('pf_p_vat_r', 29, 8), ('hb_washline', 22, 5), ('hb_barrel2', 33, 6),
# ---- the mine's back door
                ('cv_cart_salt', 12, 27), ('cv_cart', 6, 26), ('x_boulder_earth', 14, 25), ('x_boulder_earth', 2, 25),
# ---- the gallop
                ('pf_hayrick', 36, 19), ('hb_barrel2', 42, 19), ('hb_barrel2', 46, 16),
# ---- the mowers
                ('pf_hayrick', 82, 37), ('pf_hayrick', 85, 37), ('pf_hayrick', 88, 37), ('pf_wagon', 90, 39), ('sh_campfire', 82, 41), ('wr_tent_w', 88, 41), ('hb_keg', 81, 41),
# ---- the mill
                ('nr_ruin', 91, 45), ('eb_wheel1', 94, 46), ('nt_birch_h', 94, 51), ('nt_log', 97, 51), ('nt_birch_h2', 99, 51), ('nt_log', 102, 51), ('nt_birch_h', 104, 51), ('nt_log', 96, 52), ('nt_birch_h2', 98, 52), ('nt_log', 102, 52), ('nt_log', 103, 46),
# ---- the bamboo
                ('pf_bamboo', 105, 17), ('pf_bamboo', 107, 17), ('pf_bamboo', 109, 16), ('pf_bamboo', 111, 16), ('pf_bamboo', 113, 17), ('pf_bamboo', 115, 17), ('pf_bamboo', 104, 20), ('pf_bamboo', 106, 19), ('pf_bamboo', 114, 20), ('pf_bamboo', 116, 20), ('pf_bamboo', 111, 21), ('pf_bamboo', 117, 23),
# ---- the garden behind, with holes in it
                ('mn_statue', 84, 6), ('mn_bench', 81, 2), ('nt_shrub1', 84, 1), ('nt_shrub0', 88, 6), ('mn_soil', 79, 8), ('mn_soil', 82, 8), ('mn_soil', 83, 4), ('mn_soil', 81, 7), ('mn_soil', 85, 8),
# ---- the grave, and the boat that is on the wrong side
                ('hb_boat2', 58, 52), ('mn_statue', 67, 50), ('hb_post1', 64, 47), ('hb_post1', 68, 47),
                ('pf_signpost', 25, 43), ('pf_signpost', 61, 23), ('pf_roadstone', 122, 28), ('nt_boulder', 104, 38), ('pf_stonebench', 59, 42)): h.put(n, x, y)
h.tile(672, (67, 52)); h.tile(680, (67, 53)); h.tile(4941, (66, 54), (68, 54))
h.planks(65, 46, 67, 48, 'pier')
h.rail(29, 15, 48, 30, gaps=((29, 22), (29, 23), (38, 30), (39, 30), (40, 30)))
for t, *at in ((5658, (27, 10), (28, 10), (29, 10), (27, 11), (28, 11), (29, 11)), (4939, (27, 12), (28, 12))): h.tile(t, *at)
for x, y in ((8, 50), (38, 50), (45, 47), (52, 46), (57, 47), (79, 49), (90, 48), (107, 49), (63, 56), (71, 54)): h.put('nt_reed1', x, y)
# ---- who lives here
for who, x, y, does, path, face, why in (
    ('HOUNDSTONE', 65, 53, 'sleeps', (), 'right', "lies on the last Thistledown's grave. It went over with him in the boat and it hasn't come back"),
    ('PONYTA', 35, 18, 'walks', ((43, 18), (45, 21), (45, 25), (43, 27), (35, 27), (33, 25), (33, 20)), 'right', "the drover's, running the ring they've worn"), ('PONYTA', 38, 18, 'walks', ((43, 18), (45, 21), (45, 25), (43, 27), (35, 27), (33, 25), (33, 20), (35, 18)), 'right', 'half a length behind'),
    ('HOPPIP', 32, 33, 'flies', ((46, 31), (57, 29), (75, 31), (88, 28)), 'right', 'goes over with the thistledown whenever the wind gets up'), ('HOPPIP', 36, 34, 'flies', ((50, 32), (60, 30), (78, 33), (90, 30)), 'right', 'with it'),
   
    ('MURKROW', 59, 26, 'stands', (), 'right', 'one of the crows that have the lawn now'), ('MURKROW', 57, 28, 'stands', (), 'up', 'another, watching the windows'), ('HONCHKROW', 62, 14, 'stands', (), 'down', 'the crows are his, and so he thinks is the house'),
    ('LITWICK', 64, 24, 'stands', (), 'down', 'keeps the lamps lit up the drive. Nobody asked it to'), ('LITWICK', 68, 32, 'stands', (), 'down', 'the bottom lamp'),
    ('COTTONEE', 80, 30, 'flies', ((86, 27), (92, 30), (84, 33)), 'left', 'hard to tell from what it is sitting in'), ('SKIPLOOM', 104, 37, 'flies', ((114, 36), (126, 36), (112, 30), (97, 31)), 'right', 'the same wind, the other end of the Lea'),
    ('MURKROW', 75, 29, 'stands', (), 'left', 'the third crow, posted at the bend'), ('NACLI', 7, 28, 'stands', (), 'down', 'came out with the other one and wishes it had not'),
    ('SPEAROW', 109, 40, 'grazes', (), 'left', 'nor is this one'), ('PANCHAM', 113, 25, 'sleeps', (), 'left', 'ate too much bamboo'),
    ('SENTRET', 48, 32, 'stands', (), 'right', 'stands on its tail in the thistles to see who is coming'), ('SENTRET', 50, 31, 'stands', (), 'left', 'looks the other way, so that between them they see everybody'),
    ('PONYTA', 38, 24, 'sleeps', (), 'left', 'this spring\'s foal, lying in the middle of the ring while the big ones go round it'), ('FARFETCHD', 76, 47, 'stands', (), 'right', 'has found the best leek on the bank and is guarding it from nobody'),
    ('DODUO', 109, 29, 'grazes', (), 'left', 'picks over the pink clover, both heads disagreeing where'), ('DODUO', 112, 30, 'grazes', (), 'right', 'its mate'),
    ('MUDBRAY', 89, 40, 'stands', (), 'left', "in front of the hay wagon since breakfast"), ('SKWOVET', 87, 43, 'bolts', (), 'left', "after the mowers' lunch"),
    ('BIBAREL', 101, 47, 'stands', (), 'left', 'dammed the race with the old mill wheel in it'), ('BIDOOF', 97, 46, 'walks', ((99, 44), (99, 38)), 'up', 'goes for another branch'), ('BIDOOF', 101, 45, 'stands', (), 'right', 'has brought one'),
    ('DUCKLETT', 40, 53, 'swims', ((55, 50), (60, 58), (44, 58)), 'right', 'first of a line of four'), ('DUCKLETT', 38, 53, 'swims', ((54, 50), (59, 58), (43, 58)), 'right', 'second'), ('DUCKLETT', 36, 54, 'swims', ((52, 51), (58, 58), (42, 57)), 'right', 'third'), ('SWANNA', 43, 52, 'swims', ((57, 49), (62, 59), (46, 58)), 'right', 'their mother, in front'),
    ('PSYDUCK', 26, 48, 'stands', (), 'down', "sits by the fisherman and waits to be given one"),
    ('NACLI', 11, 28, 'stands', (), 'down', 'came out of the mine to see the sun'),
    ('SPEAROW', 106, 39, 'stands', (), 'right', "not afraid of the shepherd"),): h.life(who, x, y, does, path, face, why)
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
# the Gossamer's wood starts before the Gossamer does: silk at the edge, less of it a few trees in
Y, X = np.mgrid[0:64, 0:130]; near = X > 124 + (Y > 8) + (Y > 18) - 2 * (Y > 40); mid = ~near & (X > 116 + 2 * (Y > 12) - 2 * (Y > 42))
edge_wood((near & (Y < 24), ['sp:silk1', 'sp:sh1', 'sp:silk1', 'sp:silk0', 'sp:sh1'], (3, 2), (0, 1), (1, 0)), (near & (Y >= 24), ['sp:sh0', 'sp:silk0', 'sp:sh0', 'tr_oak', 'sp:sh1'], (3, 2), (0, 1), (1, 0)),
          (mid & (Y < 24), ['tr_oak', 'sp:sh1', 'sp:sh0', 'tr_oak', 'sp:silk0'], (3, 2), (0, 1), (1, 0)), (mid & (Y >= 24), ['tr_oak', 'tr_oak', 'sp:sh0', 'tr_oak'], (3, 2), (0, 1), (1, 0)))
# a tree that stands on the line is the same tree from both sides
SORTS = {'#': ['sp:silk1', 'sp:silk1', 'sp:silk0', 'sp:silk1', 'sp:sh1'], 'l': ['sp:silk0', 'sp:silk0', 'sp:silk1', 'sp:silk0', 'sp:sh0'], 'e': ['sp:sh0', 'sp:sh1', 'sp:sh0', 'sp:silk0', 'sp:sh0']}
for i, t in enumerate(h.items):
    if t[1] in h.lattice and t[4] == 128: y = t[5] + 20; h.items[i] = (*t[:3], SORTS['e' if 42 < y + 1 < 68 else 'l' if 76 <= y + 1 < 92 else '#'][(-2 + y // 2) % 5], *t[4:])
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
