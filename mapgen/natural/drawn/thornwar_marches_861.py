import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""The Thornwar Marches.  The country falls away south from Thornwatch.  One long spur of high ground runs out into it with Fort Emberthorn on the
end, where you can see every yard of the road; so the road has to go round the foot of it, with the river on the other hand.  The two armies'
old line is across the water, the deserters are camped where neither side can see them, and the trees turn from ember red to blue as the
Gloamwood gets near."""
h = Hand(72, 92)
DIRT = ('auto', 'DirtDark', 'rejuvenation'); BURNT = ('patch', 'S_floorpatch_')
R = ['nt_tree_red', 'nt_tree_red', 'nt_pine_red', 'nt_tree_red']; G3 = ['nt_tree_purp', 'nt_tree_blue', 'nt_tree_purp', 'nt_tree_red']; GG = ['nt_tree_purp', 'nt_tree_blue', 'nt_tree_blue']
r, p, d, b, pb, o = 'nt_tree_red', 'nt_pine_red', 'x_dead_char', 'nt_tree_blue', 'nt_pine_blue', 'nt_olive'
# --- the land
h.hill([(12, -1), (47, -1), (47, 24), (39, 24), (39, 41), (32, 41), (32, 43), (21, 43), (21, 42), (13, 42), (13, 19), (12, 19)])
h.hill([(-1, -1), (29, -1), (29, 7), (31, 7), (31, 12), (26, 12), (26, 17), (13, 17), (13, 20), (-1, 20)], 2)
h.hill([(42, -1), (73, -1), (73, 16), (65, 16), (65, 12), (52, 12), (52, 17), (44, 17), (44, 8), (42, 8)], 2)
h.fall(57, 11, 3)
h.river([(58, -1), (58.5, 11)], 3)
h.river([(58.5, 16), (58.5, 21), (55.5, 24.5), (55, 29), (53.5, 33), (53.5, 43), (50, 47.5), (46, 51.5), (37, 52.5), (31.5, 57), (31, 62), (27, 66), (26, 77), (29, 82), (29, 93)], [6, 5, 4, 4, 4, 5, 4, 4, 4, 4, 4, 4.4, 5, 4, 5])
h.steps(41, 23, 3)
# --- the road, and the ways off it
h.road(DIRT, h.line([(36, -1), (36, 9), (38, 12), (38, 18), (42.4, 21), (42.5, 32), (44, 35), (44, 42), (40, 47), (28, 47.6), (22, 51), (18, 52), (15.4, 56), (15, 66), (12, 71), (7, 75), (-1, 76)], 3)
       | h.line([(38, 18), (33, 20.5), (31, 23), (31, 29)], 2.4) | h.line([(42.4, 44), (43, 49)], 2)
       | h.line([(43, 56), (43.4, 60), (48, 64), (52, 66), (52.5, 72), (57, 77), (59, 82)], 2.2) | h.line([(57.6, 31.6), (62, 32), (64.4, 35), (64.4, 40)], 2) | h.line([(17, 53), (12, 53)], 2))
h.bridge(42, 49, 43, 55, 'v'); h.bridge(52, 30, 57, 32, 'h')
# --- the pass down from Thornwatch: pines crowding the cliff edges, the old checkpoint half way
h.wood([(-3, -3), (27, -3), (27, 5), (25, 9), (22, 13), (10, 14), (6, 16), (-3, 17)], R, at=(0, -1))
h.wood([(45, -3), (55, -3), (55, 6), (50, 9), (47, 12), (46, 6)], R, at=(1, -1)); h.wood([(62, -3), (75, -3), (75, 11), (67, 10), (62, 6)], R, at=(2, -1))
h.trees(p, (27, 9), (24, 13), (28, 5), (43, 5), (46, 14), (54, 8), (55, 6), (67, 13), (69, 12), (4, 17), (18, 14)); h.trees(r, (48, 13), (64, 9), (1, 16), (5, 15), (21, 12), (24, 9))
h.trees(r, (31, 2), (39, 3), (32, 13)); h.trees(p, (30, 4), (40, 6), (33, 11), (41, 10), (30, 14)); h.trees(o, (39, 9))
h.put('pf_signpost', 33, 6); h.some(['nt_bush1', 'nt_rocks_s0', 'nt_fern1'], (34, 4), (40, 8), (32, 9), (41, 13), (42, 16), (35, 13), (31, 6))
for x, t in ((30, 'h'), (31, 'h'), (32, 'hb'), (33, 'h'), (34, 'h'), (41, 'h'), (42, 'hb'), (43, 'h')): h.tile('wr_pal_' + t, (x, 16))
h.put('wr_ban_ash_t', 35, 14); h.put('wr_sacks', 42, 17); h.put('wr_rack', 43, 17); h.tile('wr_stakes', (33, 17), (40, 17))
# --- Fort Emberthorn, on the end of the spur
def wall(y, x0, x1, but=()):
    for x in range(x0, x1 + 1):
        if x not in but: h.tile('nr_wall_' + ('w' if x == x0 or x - 1 in but else 'e' if x == x1 or x + 1 in but else 'm'), (x, y))
wall(26, 16, 35, (21, 22, 23, 29, 30, 31, 32)); wall(39, 24, 29, (27,)); wall(38, 34, 36)
for y in (27, 28, 29, 32, 33, 34): h.tile('nr_wall_v', (16, y))
for y in (27, 28, 29, 30, 33): h.tile('nr_wall_v', (36, y))
h.put('gt_tower', 34, 34); h.put('nr_ruin', 20, 25); h.put('nr_ruin', 15, 36); h.put('nr_ruin', 34, 31); h.put('wr_tower_wreck', 17, 39)
h.put('wr_ban_ash', 28, 25); h.put('wr_ban_ash_t', 33, 25)
h.put('wr_wartent', 23, 29); h.put('wr_tally', 19, 29); h.put('sh_campfire', 27, 35); h.put('wr_rack', 28, 30); h.put('wr_sacks', 29, 31); h.put('hb_boxes', 18, 33); h.put('wr_supply', 32, 28); h.put('wr_well', 21, 35)
h.trees(d, (18, 23), (21, 22)); h.trees(p, (14, 31), (14, 24)); h.trees(r, (13, 21), (16, 20), (25, 19), (27, 21), (35, 22), (13, 33)); h.trees(p, (24, 21), (29, 17), (37, 27), (37, 21), (36, 19), (14, 19))
h.tile('wr_ember0', (25, 25), (17, 38), (21, 38), (23, 26)); h.tile('wr_ember1', (22, 27), (34, 30), (19, 37))
h.some(['nt_rocks_s0', 'nt_rocks_s2', 'gr_tuft1', 'nt_fern1', 'gr_tuft0'], (23, 27), (18, 36), (17, 35), (20, 40), (33, 33), (32, 32), (14, 34), (15, 40), (30, 40), (27, 39), (31, 41), (26, 41), (24, 28), (14, 27))
# --- under the spur
h.put('nt_cave_sh', 18, 44); h.trees(r, (13, 46), (34, 44)); h.trees(p, (16, 47), (37, 42), (23, 46), (11, 45)); h.put('nt_boulder', 26, 45); h.some(['nt_fern1', 'nt_bush1', 'nt_rocks_s0'], (17, 49), (22, 48), (28, 45), (31, 44), (33, 46), (39, 40), (40, 34), (40, 29))
h.trees(p, (39, 27), (39, 37)); h.trees(r, (39, 35), (47, 26), (50, 25), (47, 38)); h.trees(p, (49, 22), (51, 20), (49, 39), (46, 24)); h.trees(o, (50, 38))
h.grass(h.poly([(46, 28), (49, 29.5), (50.5, 33), (47.5, 36), (46, 34)]) | h.poly([(46, 41), (49, 43), (47, 46), (45, 46)]) | h.poly([(27, 50), (33, 50), (34, 51), (29, 55), (25, 55), (24, 53)]))
# the west wood, with a nook in it
h.wood([(-3, 23), (9, 23), (11, 30), (10, 40), (8, 45), (6, 50), (5, 55), (9, 58), (10, 63), (6, 68), (-3, 71)], R, at=(1, 23))
h.trees(p, (11, 26), (11, 35), (10, 42), (8, 47), (13, 57), (11, 61)); h.trees(r, (9, 57), (8, 65), (10, 32)); h.trees(b, (5, 68), (1, 71)); h.trees(pb, (9, 68), (4, 71)); h.some(['nt_fern1', 'nt_bush1'], (12, 40), (8, 50), (13, 50), (7, 54), (12, 64), (10, 70), (3, 73))
h.put('nt_log', 9, 54); h.put('nt_stump', 6, 51)
# --- the river meadow, and the trees changing toward the Gloamwood
h.trees(r, (19, 57), (22, 58), (18, 65)); h.trees(p, (21, 56), (20, 67)); h.trees(b, (18, 71), (13, 76)); h.trees(pb, (21, 69), (16, 74), (10, 78), (22, 75)); h.trees('nt_tree_purp', (18, 77), (5, 79))
h.grass(h.poly([(18, 59), (22, 60), (24, 63), (22, 66), (18.5, 64)]) | h.poly([(11, 73), (16, 71), (17, 74), (13, 76), (10, 76)]) | h.poly([(19, 72), (22.5, 71), (23, 75), (20, 76)]))
h.wood([(-3, 81), (3, 80), (10, 81), (15, 80), (22, 80), (25, 84), (26, 95), (-3, 95)], GG, at=(0, 80)); h.trees(pb, (8, 79), (24, 82), (2, 79)); h.put('pf_signpost', 9, 72); h.tile(5658, (4, 78), (5, 78), (11, 79), (20, 79), (6, 73)); h.tile(4939, (8, 78), (14, 79), (17, 70))
h.put('nt_log', 22, 78)
# --- across the water: where the lines were
h.road(DIRT, h.box(58, 34, 62, 35) | h.box(65, 28, 69, 29) | h.box(68, 29, 70, 30))
h.road(BURNT, h.poly([(59, 24), (64, 22), (69, 24), (69, 27), (63, 27.4), (61, 28)]) | h.poly([(59, 37), (62, 37), (63, 40), (61, 43), (58, 42)]))
h.tile('wr_stakes', (59, 32), (61, 32), (62, 33), (66, 26), (68, 26), (57, 34)); h.tile('wr_sandbags', (58, 33), (60, 33), (65, 27), (67, 27), (69, 27), (70, 28))
h.put('wr_treb_broken', 65, 23); h.put('wr_ban_ise_t', 63, 25); h.put('wr_ban_ash_t', 58, 37); h.put('wr_bonecart', 60, 39); h.tile('wr_bones0', (62, 27), (61, 37)); h.tile('wr_bones1', (67, 30), (60, 26)); h.tile('wr_ember0', (61, 25), (62, 38), (66, 29)); h.tile('wr_ember2', (60, 41), (68, 26))
h.trees(d, (60, 23), (67, 33), (61, 43), (57, 44)); h.put('cs_pool_a', 66, 36); h.put('cs_pool_b', 59, 27); h.trees('x_pine_char', (69, 31), (57, 26), (65, 43))
h.grass(h.poly([(65, 38), (69, 39), (69, 43), (66, 43), (64, 41)]) | h.poly([(60, 45), (64, 46), (63, 49), (58, 49), (57, 47)]))
h.wood([(70, 17), (75, 17), (75, 95), (69, 95), (70, 86), (68, 70), (66, 55), (67, 47), (71, 40)], R, at=(1, 18)); h.trees(r, (68, 19), (65, 18), (66, 48), (64, 51)); h.trees(p, (63, 19), (66, 20), (69, 36), (68, 45), (65, 53), (54, 19), (62, 52))
# --- the deserters' rain camp, where the river bank hides it from both forts
h.put('sh_campfire', 46, 58); h.put('wr_tent_w', 48, 54); h.put('wr_tent_b', 53, 56); h.put('wr_tent_r', 40, 60); h.put('wr_tent_bone', 54, 61)
h.put('cs_pool_a', 49, 60); h.put('hb_washline', 44, 65); h.put('wr_sacks', 52, 58); h.put('wr_rack', 52, 55); h.put('hb_barrel2', 51, 55); h.put('wr_supply', 39, 57)
h.trees(r, (54, 50), (57, 51), (36, 57), (38, 66), (59, 56)); h.trees(p, (52, 49), (58, 59), (34, 59), (42, 67), (60, 53), (57, 64)); h.trees(o, (48, 50), (35, 62))
h.some(['nt_fern1', 'nt_bush1', 'gr_tuft1', 'gr_tuft0'], (45, 56), (51, 63), (38, 59), (40, 64), (57, 60), (50, 57), (46, 54), (43, 63), (56, 53), (48, 66))
# --- the charcoal burners
h.road(DIRT, h.poly([(56, 80), (60, 79), (65, 81), (66, 85), (62, 87), (57, 86)]))
h.put('hb_shed', 62, 78); h.put('nt_stump', 56, 78); h.put('nt_log', 66, 83); h.put('nt_log', 65, 86); h.put('nt_birch_h', 57, 87)
h.tile('wr_firering', (59, 84), (62, 85)); h.put('wr_sacks', 61, 81); h.put('wr_sacks', 62, 81); h.tile('wr_steam0', (59, 83)); h.tile('wr_steam1', (62, 84)); h.put('nt_stump', 53, 84); h.tile('wr_ember0', (60, 85), (58, 83)); h.tile('cv_tools', (64, 82)); h.trees(d, (54, 80), (66, 78))
h.wood([(32, 68), (37, 69), (43, 68), (49, 70), (50, 76), (53, 80), (52, 88), (56, 90), (69, 89), (69, 95), (32, 95), (33, 86), (31, 78)], R, at=(0, 69)); h.wood([(56, 68), (64, 60), (69, 62), (69, 77), (62, 77), (58, 73)], R, at=(2, 61))
h.trees(p, (50, 74), (54, 69), (47, 67), (33, 66), (56, 70), (30, 72), (31, 84), (60, 62), (62, 58), (54, 88)); h.trees(r, (31, 75), (33, 80)); h.grass(h.poly([(35, 64), (39, 65), (41, 68), (36, 68)]) | h.poly([(53, 73), (56, 75), (54, 78), (51.5, 76)]))
h.some(['nt_fern1', 'nt_bush1', 'nt_fern1'], (51, 77), (55, 72), (34, 70), (31, 79), (53, 87), (60, 88), (67, 87), (30, 88), (35, 60))
for s, x, y, dd in (('trainer_THORNWATCH', 28, 33, 2), ('trainer_ASHKAAR_SOLDIER_M', 37, 17, 2), ('trainer_ASHKAAR_SOLDIER_F', 45, 38, 4), ('trainer_ISENMAR_SOLDIER_M', 20, 61, 2), ('trainer_ASHKAAR_SOLDIER_M', 21, 74, 2), ('trainer_ASHKAAR_SOLDIER_F', 46, 60, 8), ('trainer_ISENMAR_SOLDIER_M', 48, 61, 6), ('Followers/GOOMY', 50, 61, 4)): h.who(s, x, y, dd)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
