"""The Thane's Sled-Road (720).  The idea: the coast is on your right hand and there isn't one on your left.  The shore bends in and out and the road bends with it, and past the shore it's
blue ice as far as the ridge where it breaks, then black water.  One lane goes out across it to a ship that didn't get home.  0 the ice and the road, 4 the land.
Small places: the ship, with its side stove in and a Walrein on the deck who thinks it's the captain; the way-house and the fisher's hut on the bank beside it, boats up for the winter; the wood-cutters' clearing,
where one of the trees isn't; and the hollow where a Delibird keeps what it hasn't delivered."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(140, 72, '#')
# ---- the sea: black water, then the ridge, then ice right up to the shore
d.area('%', (48, -3), (143, -3), (143, 8), (128, 10), (116, 12), (106, 11), (96, 13), (84, 11), (74, 14), (64, 12), (56, 14), (47, 10)); d.area('.', (47, 9), (56, 12), (64, 10), (74, 12), (84, 9), (96, 11), (106, 9), (116, 10), (121, 9), (122, 13), (112, 15), (98, 15), (86, 14), (74, 16), (62, 14), (54, 16), (47, 13))
d.area('~', (47, 13), (54, 16), (62, 14), (74, 16), (86, 14), (98, 15), (112, 15), (120, 13), (119, 20), (114, 26), (106, 29), (97, 27), (86, 28), (78, 24), (66, 23), (58, 26), (51, 24), (47, 19))
# ---- the wreck's floe, and the lane out to it
d.area('.', (89, 3), (96, 1), (103, 3), (105, 9), (102, 14), (92, 14), (87, 9)); d.run('.', 5, (96, 12), (98, 18), (95, 24), (95, 30))
# ---- the shore, and the land it's cut out of
d.area('.', (0, 31), (10, 28), (22, 27), (34, 25), (46, 26), (52, 25), (58, 27), (66, 24), (78, 25), (86, 29), (97, 28), (106, 30), (114, 28), (120, 24), (130, 26), (140, 29), (140, 44), (130, 44), (120, 43), (108, 45), (96, 47), (84, 44), (72, 45), (58, 46), (46, 44), (34, 43), (20, 44), (8, 43), (0, 40))
d.area('.', (63, 23), (74, 23), (75, 27), (63, 27))
d.area('.', (28, -2), (39, -2), (40, 8), (43, 13), (43, 20), (38, 26), (30, 26), (31, 14), (28, 7)); d.area('.', (120, 11), (130, 12), (131, 19), (129, 27), (121, 27), (122, 19))
d.area('.', (35, 42), (47, 44), (46, 50), (41, 53), (36, 50)); d.area('.', (67, 44), (80, 44), (78, 50), (72, 52), (68, 49)); d.area('.', (96, 45), (106, 44), (105, 50), (100, 52), (96, 50)); d.area('.', (6, 42), (14, 42), (14, 46), (8, 47))
# ---- the frozen river, down out of the south
d.run('~', 6, (111, 22), (110, 30), (112, 36), (109, 43), (111, 50), (107, 57), (109, 64), (105, 75), off='')
# ---- the road
d.run('_', 4, (-4, 36), (10, 36), (22, 34), (34, 35), (46, 37), (58, 36), (70, 34), (82, 36), (96, 37), (108, 36), (122, 34), (132, 36), (144, 36), off='~')
d.run('_', 4, (34, -3), (34, 8), (36, 14), (34, 20), (34, 34), off='~%'); d.run('_', 3, (95, 34), (95, 24), (98, 18), (97, 12), off='~'); d.run('_', 2, (126, 34), (126, 17), off='~'); d.run('_', 2, (42, 37), (42, 48), off='~'); d.run('_', 2, (101, 37), (101, 47), off='~'); d.run('_', 2, (72, 36), (72, 47), off='~'); d.run('_', 2, (59, 30), (59, 35), off='~'); d.run('_', 2, (69, 32), (69, 35), off='~')
# ---- what grows under it
d.area('"', (2, 31), (12, 28), (24, 28), (30, 30), (20, 32), (8, 34), (2, 34), on='.'); d.area('"', (44, 28), (50, 28), (51, 31), (47, 33), (44, 33), on='.'); d.area('"', (47, 40), (60, 39), (70, 38), (70, 44), (58, 46), (48, 44), on='.')
d.area('"', (76, 39), (88, 40), (98, 40), (98, 46), (86, 44), (76, 43), on='.'); d.area('"', (4, 40), (18, 38), (32, 38), (38, 40), (32, 43), (20, 43), (8, 42), on='.'); d.area('"', (114, 28), (122, 27), (122, 31), (114, 32), on='.'); d.area('"', (128, 28), (140, 30), (140, 33), (128, 32), on='.')
d.area('"', (115, 38), (128, 39), (140, 40), (140, 44), (128, 44), (115, 43), on='.'); d.area('"', (43, 46), (47, 45), (46, 50), (42, 53), (38, 53), (42, 50), on='.'); d.area('"', (76, 44), (81, 44), (79, 49), (75, 51), on='.'); d.area('"', (30, 8), (32, 14), (33, 22), (31, 25), (31, 14), on='.'); d.area('"', (38, 10), (43, 13), (43, 19), (38, 24), on='.')
d.area('"', (75, 26), (79, 26), (86, 29), (92, 30), (92, 33), (85, 34), (79, 32), (75, 30), on='.'); d.area('"', (98, 30), (106, 31), (106, 34), (99, 34), on='.'); d.area('"', (37, 27), (44, 27), (44, 32), (40, 31), (37, 30), on='.'); d.area('"', (28, -2), (32, -2), (32, 6), (29, 7), on='.'); d.area('"', (37, -2), (39, -2), (41, 8), (38, 8), on='.')
d.area('#', (66, 40), (71, 40), (71, 45), (65, 45)); d.area('#', (90, 40), (95, 40), (96, 46), (89, 46)); d.area('#', (16, 41), (22, 41), (21, 45), (15, 44)); d.area('#', (121, 12), (124, 12), (123, 18), (121, 18)); d.area('#', (129, 40), (134, 41), (133, 45), (128, 45))
d.area('"', (127, 12), (130, 13), (130, 20), (128, 20), on='.'); d.area('"', (102, 40), (107, 40), (106, 49), (103, 50), on='.')
COVER = d.text()
h = Sketch(140, 72, 52, rock('ice'), "0-71| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow', 'x_pine_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, pond=('auto', 'Sea deep', 'rejuvenation'))
mass(h, 0, 4, (-4, -4), (47, -4), (47, 8), (45, 14), (45, 22), (40, 26), (26, 26), (14, 25), (6, 28), (-4, 29)); mass(h, 0, 4, (119, 8), (128, 7), (144, 9), (144, 27), (136, 25), (121, 25), (119, 22), (118, 14)); mass(h, 4, 3, (-4, -4), (24, -4), (26, 6), (22, 12), (14, 15), (-4, 18))
mass(h, 0, 3, (-4, 52), (8, 50), (20, 51), (30, 54), (38, 57), (52, 55), (64, 54), (74, 56), (88, 53), (98, 56), (102, 62), (100, 76), (-4, 76)); mass(h, 0, 3, (114, 60), (118, 52), (128, 49), (144, 50), (144, 76), (112, 76))
h.ridges = True; h.settle(); h.wet &= h.ht == 0; h.flight(32, 22, 4, 4, 'ice'); h.flight(125, 21, 2, 4, 'ice'); h.planks(106, 34, 117, 37, 'pier')
# ---- the ship: her side, with the ports in it; the deck above; one mast up, and one down on the ice beside her
h.planks(90, 4, 97, 7); h.planks(98, 5, 100, 6)
for n, x, y in (('wr_tower_wreck', 90, 8), ('wr_tower_wreck', 94, 8), ('pf_sigpole', 93, 3), ('hb_barrel', 97, 4), ('nt_birch_h', 99, 11), ('nt_birch_h', 101, 5), ('fw_boat_over', 88, 11), ('hb_crates4', 91, 12), ('hb_barrel', 101, 8)): h.put(n, x, y)
h.tile('fw_walk_h', *[(x, 3) for x in range(91, 98) if x != 93]); h.tile('hb_rope', (91, 6), (95, 5)); h.tile('fw_drift1', (94, 6), (89, 8)); h.tile('fw_icy0', (92, 9), (97, 9))
# ---- the way-house, and the fisher's hut on the bank next door
h.house('wb_long', 58, 28); h.house('wb_hut', 68, 30)
for n, x, y in (('fw_brazier', 61, 29), ('fw_wood', 51, 27), ('fw_wood', 51, 28), ('fw_sled', 55, 30), ('fw_sled', 62, 31), ('fw_rack', 72, 27), ('fw_rack', 72, 29), ('hb_barrel', 65, 29), ('fw_boat_over', 65, 23), ('fw_boat', 70, 23)): h.put(n, x, y)
# ---- the sled-master's
h.house('wb_hut', 23, 30)
for n, x, y in (('fw_sled', 27, 30), ('fw_sled', 27, 31), ('fw_wood', 18, 30)): h.put(n, x, y)
# ---- the two convoys, east and west, each with its fort on runners
for n, x, y in (('wr_sledfort', 54, 38), ('wr_sledfort', 124, 38), ('fw_sled', 117, 40)): h.put(n, x, y)
# ---- the wood-cutters' clearing
for n, x, y in (('fw_wood', 37, 45), ('fw_wood', 37, 46), ('fw_wood', 39, 46), ('nt_stump', 37, 48), ('nt_stump', 39, 51), ('nt_stump', 45, 43), ('fw_sled', 37, 50)): h.put(n, x, y)
# ---- the Delibird's hollow
for n, x, y in (('wr_sacks', 69, 48), ('wr_sacks', 70, 50), ('hb_boxes', 74, 49), ('wr_sacks', 74, 48)): h.put(n, x, y)
# ---- the road: a light where you'd miss the turning, stones where the snow would hide the edge
for n, x, y in (('pf_signpost', 30, 29), ('pf_signpost', 9, 39), ('pf_signpost', 131, 39), ('fw_brazier', 31, 20), ('fw_brazier', 98, 28), ('fw_brazier', 124, 19), ('fw_brazier', 104, 32), ('fw_brazier', 118, 30), ('fw_ban_i', 29, 3), ('fw_ban_i', 38, 3), ('fw_stone', 7, 32), ('fw_stone', 39, 38), ('fw_stone', 87, 32), ('fw_stone', 137, 32)): h.put(n, x, y)
# ---- the ice: the ridge it's thrown up, the cracks, the holes the fisher keeps open; and out in the black
for n, x, y in (('x_boulder_ice', 49, 11), ('x_boulder_ice', 55, 13), ('x_boulder_ice', 62, 11), ('x_boulder_ice', 69, 12), ('x_boulder_ice', 71, 13), ('x_boulder_ice', 82, 11), ('x_boulder_ice', 107, 11), ('x_boulder_ice', 113, 12), ('x_boulder_ice', 118, 11), ('x_boulder_ice', 88, 17), ('x_boulder_ice', 112, 18), ('x_boulder_ice', 48, 22), ('x_boulder_ice', 102, 50), ('x_boulder_ice', 121, 15),
                ('fw_hole', 64, 21), ('fw_hole', 67, 20), ('fw_hole', 70, 21), ('fw_crack0', 66, 18), ('fw_crack1', 84, 18), ('fw_crack0', 104, 19), ('fw_crack1', 57, 19), ('fw_crack0', 109, 52), ('fw_crack1', 107, 61), ('bs_stack', 62, 4), ('bs_arch', 72, 4), ('bs_stack2', 112, 3), ('bs_stack', 126, 3),
                ('fw_floe0', 58, 9), ('fw_floe1', 80, 3), ('fw_floe0', 84, 8), ('fw_floe1', 106, 5), ('fw_floe0', 67, 9), ('fw_floe1', 52, 5), ('fw_floe0', 120, 6), ('fw_drift1', 36, 40), ('fw_drift2', 16, 39)): h.put(n, x, y)
for x, y in ((79, 42), (52, 43), (15, 30), (92, 40), (121, 42), (135, 30), (40, 18)): h.tree('x_pine_snow', x, y)
# ---- who's out in this
h.life('WALREIN', 95, 7, 'sleeps', face='left', why="on the deck, in the captain's place; it was a good ship and it's a better rock")
h.life('SEALEO', 99, 13, 'stands', face='left', why='at the foot of the hull, wanting to be let up')
h.life('SPHEAL', 76, 17, 'walks', path=[(52, 17)], face='left', why='rolls the length of the bay')
h.life('SPHEAL', 60, 20, 'walks', path=[(60, 16)], face='up', why='rolls across it')
h.life('SPHEAL', 104, 18, 'walks', path=[(110, 18)], face='right', why='has the other side of the lane to itself')
h.life('DEWGONG', 53, 8, 'swims', path=[(61, 8)], face='right', why='along the edge of the ice, where the fish come up to breathe')
h.life('BEARTIC', 76, 14, 'stands', face='up', why='on the ridge, over the black water, waiting for the Dewgong to frighten something its way')
h.life('PILOSWINE', 58, 40, 'grazes', face='left', why='second in the traces behind the Mamoswine, and eating while it can')
h.life('SWINUB', 60, 42, 'bolts', why="the Piloswine's; nose down, looking for whatever's under the snow")
h.life('DELIBIRD', 71, 51, 'stands', face='up', why="counting what it's kept back")
h.life('SNOVER', 40, 44, 'stands', face='down', why="in among the stumps, being a tree, till they've gone")
h.life('SNOM', 98, 49, 'grazes', why='eating the snow off the one place nobody has walked')
h.life('AVALUGG', 107, 48, 'walks', path=[(109, 48)], face='down', why='came down the river as a floe and has decided to stop here')
h.life('BERGMITE', 109, 45, 'walks', path=[(109, 42)], face='up', why='off its back and away')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
