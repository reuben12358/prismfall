import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Verdigris: 'copper from the peaks, rain from the boughs; may both waters meet in peace.' Two streams, one off the peak behind the foundry
and one out of the Elowen wood, meet in the middle of town.  The bell hangs on the point where they do; the market is on the bank below.
West of the water: timber, tile and orchards.  East of it: brick under copper roofs."""
h = Hand(72, 58, kit='shc')
DIRT = ('auto', 'DirtDark', 'rejuvenation'); GRAVEL = ('auto', 'Gravel(G)', 'rejuvenation')
W1 = ['nt_blossom', 'nt_blossom', 'nt_blossom', 'nt_tree_pink', 'nt_blossom']; P = ['nt_pine_a']
WHITE, BLUE, RED, PINK, VIO, YEL = 4941, 4939, 5630, 5639, 5658, 5638
# --- the land
h.hill([(-1, -1), (24, -1), (24, 7), (21, 7), (21, 8), (15, 8), (15, 13), (8, 13), (8, 10), (-1, 10)])
h.hill([(34, -1), (34, 9), (30, 9), (30, 15), (41, 15), (41, 18), (57, 18), (57, 15), (62, 15), (62, 12), (72, 12), (72, -1)])
h.hill([(35, -1), (35, 4), (59, 4), (59, 6), (72, 6), (72, -1)], 2)
h.fall(11, 12, 3); h.fall(34, 14, 3); h.fall(37, 3, 3)
h.river([(7, -1), (8, 3), (12, 6.5), (12.5, 12)], [3, 3, 3, 3.2]); h.river([(38.5, -1), (38.5, 3)], 3)
h.river([(12.5, 17), (13.5, 18.5), (18, 19.5), (25, 19.5), (29, 22), (32, 26)], [5, 4.4, 3, 3, 3, 4])
h.river([(38.5, 7.5), (38.5, 9), (35.6, 11), (35.5, 14)], [4.4, 4, 3.4, 3])
h.river([(35.5, 18), (36, 22), (34, 27), (32.5, 33), (33.5, 38), (37, 43), (37.5, 48), (36, 53), (36, 59)], [5, 4, 5, 5, 5, 5, 5, 6, 6])
h.steps(50, 17, 3)
# --- the ways
h.road(DIRT, h.line([(-1, 31.5), (6, 31.5), (10, 33), (17, 33)], 3) | h.line([(18.5, 36), (18, 41), (18.5, 46)], 2.4) | h.line([(18.5, 46), (24, 46.4), (33, 46.4)], 2.8) | h.line([(18.5, 46), (13.5, 48.6)], 2.4))
h.road(DIRT, h.line([(21, 17), (24, 16), (28, 17), (28.6, 19)], 2))
h.road(GRAVEL, h.poly([(16, 32), (18, 29), (29, 29), (30, 31), (30, 36), (27, 37), (20, 37), (16, 35)]))
h.road(GRAVEL, h.line([(35, 34), (44, 34), (48, 31.5), (57, 31.5), (62, 29.5), (73, 29.5)], 3) | h.line([(51.5, 20), (51.5, 31)], 2.8))
h.road(DIRT, h.line([(56, 33), (56.4, 39), (52, 45), (42, 45.6)], 2.4))
h.road(DIRT, h.poly([(44, 14), (47, 12), (61, 12), (60, 14), (55.5, 14), (55, 16.7), (45, 16.7)]))
h.road(DIRT, h.box(45, 49, 52, 50) | h.box(45, 52, 52, 53))
h.bridge(30, 32, 35, 35, 'stone'); h.bridge(20, 18, 21, 20, 'v'); h.bridge(33, 46, 36, 46, 'jetty')
# --- the Elowen wood, both sides of its stream
h.wood([(-3, -3), (6, -3), (7, 5), (4, 9), (-3, 9)], W1, at=(0, -1)); h.wood([(10, -3), (24, -3), (23.5, 4), (16, 5), (10, 3)], W1, at=(1, -1))
h.trees('nt_blossom', (6, 7)); h.trees('nt_pine_pink', (21, 4), (15, 6), (4, 9), (9, 8))
h.wood([(-3, 13), (4, 13), (6, 17), (6, 20), (4, 23), (3, 27), (-3, 27)], W1, at=(0, 13))
h.trees('nt_blossom', (6, 22), (7, 17)); h.trees('nt_pine_pink', (4, 25), (9, 20), (2, 27))
h.some(['nt_fern1', 'nt_bush1', 'nt_fern1'], (6, 15), (5, 27), (9, 17), (10, 18), (7, 25), (1, 29)); h.trees('nt_blossom', (29, 1), (31, 3)); h.trees('nt_pine_pink', (32, 6), (24, 4))
# the dell between the hills
h.wood([(24, -3), (33, -3), (33, 5), (29, 7), (24, 7)], ['nt_blossom', 'nt_blossom', 'nt_blossom'], at=(1, 0))
h.trees('nt_blossom', (25, 11), (31, 18)); h.trees('nt_pine_pink', (28, 8), (31, 7), (24, 7), (31, 10), (32, 12)); h.trees('nt_tree_pink', (28, 12))
h.some(['nt_fern1', 4941, 'nt_bush1'], (30, 8), (28, 10), (24, 9), (23, 11), (27, 9), (29, 7))
# --- the point: the bell between the two waters
h.put('pf_bellpost', 30, 17); h.put('pf_stonebench', 25, 14); h.put('pf_lantern', 23, 12)
h.tile(WHITE, (29, 15), (30, 16), (31, 16), (28, 15), (30, 20)); h.tile(BLUE, (31, 20), (31, 21), (27, 15)); h.tile('mn_petals', (26, 13), (27, 14), (32, 20), (29, 14)); h.put('nt_shrub1', 24, 17)
# rain-gatherer under the wood
h.put('th_h', 16, 11); h.put('hb_barrel2', 19, 14); h.put('hb_barrel2', 20, 14); h.put('hb_barrel', 15, 15); h.some(['nt_fern1'], (15, 11), (19, 11), (22, 10)); h.put('nt_shrub0', 20, 10)
# --- the market
h.put('cv_pc', 19, 22); h.put('pf_fountain', 23, 31)
h.put('pf_stall2', 26, 28); h.put('pf_stall3', 17, 34); h.put('hb_boxes', 20, 34); h.put('hb_boxes2', 29, 28)
h.put('pf_planter1', 19, 29); h.put('pf_planter1', 24, 29); h.put('pf_lantern', 29, 29); h.put('lm_bench', 24, 36); h.put('pf_lantern', 17, 28)
h.put('nt_shrub0', 27, 23); h.tile(YEL, (26, 25), (27, 25), (27, 26)); h.trees('nt_pine_pink', (17, 22))
# the inn on the road
h.put('sp_inn', 10, 21); h.put('pf_wagon', 5, 28); h.put('hb_barrel', 16, 27); h.put('hb_keg', 17, 28); h.put('pf_signpost', 14, 29); h.tree('tr_oak', 6, 24)
h.tile(RED, (9, 28), (8, 28))
# the tea house on the river
h.put('sp_cafe', 24, 38); h.put('gl_tables', 29, 39); h.tile(PINK, (23, 43), (23, 42)); h.tile(VIO, (32, 45), (29, 44)); h.put('pf_lantern', 31, 41)
h.put('th_a', 13, 37); h.put('hb_washline', 10, 38); h.tile(YEL, (12, 43), (12, 42)); h.tile(RED, (17, 43))
h.put('hb_boat2', 37, 45); h.put('hb_barrel', 32, 43); h.put('hb_rope', 33, 47)
# the green below the lane, and the wood that shuts the valley
h.tree('tr_oak2', 25, 49); h.put('pf_logbench', 22, 50); h.trees('nt_blossom', (18, 52), (30, 51)); h.trees('nt_blossom', (28, 53), (15, 53), (21, 54)); h.trees('nt_pine_pink', (32, 53), (17, 50), (24, 54), (31, 49))
h.some([VIO, 'gr_tuft1', VIO, 'gr_tuft0'], (28, 49), (29, 50), (29, 49), (24, 51), (21, 52), (20, 50)); h.some(['nt_fern1', 'nt_bush1'], (33, 51), (20, 53), (27, 52), (16, 49))
h.wood([(-3, 57), (31, 57), (31, 61), (-3, 61)], W1, at=(0, 56))
# the orchard
h.put('th_w', 2, 36); h.tile(RED, (1, 41), (8, 41))
h.rail(2, 45, 13, 55, gaps=[(13, 48), (13, 49)])
for x in (3, 6, 9): h.trees('nt_olive', (x, 48), (x, 51), (x, 54))
h.put('pf_hayrick', 9, 42); h.put('hb_boxes', 11, 43); h.trees('nt_pine_pink', (0, 43), (0, 40), (0, 36)); h.tree('nt_olive', 7, 34)
# --- the east bank: mill, copper row, wire works
h.put('eb_wheel0', 37, 23); h.put('th_k', 40, 22); h.put('nt_log', 41, 30); h.put('wr_sacks', 39, 28); h.put('wr_sacks', 39, 29)
h.put('th_ac', 44, 20); h.put('th_ad', 54, 21); h.put('th_i', 58, 20); h.put('wh_a', 65, 16)
h.put('pf_wlamp', 53, 26); h.tile(RED, (43, 31))
h.put('gw_spool', 63, 23); h.put('gw_spool', 63, 25); h.put('gw_spool', 66, 25); h.put('lm_pylon', 63, 17)
h.trees('nt_pine_pink', (40, 19), (70, 13), (70, 17)); h.some(['nt_rocks_s0', 'nt_rocks_s2'], (39, 20), (53, 20), (62, 18)); h.some(['nt_fern1', 'nt_bush1'], (42, 21), (62, 20), (70, 22), (71, 24), (56, 20))
# the foundry and the adit it was built for
h.put('wh_e', 47, 5); h.put('pf_minemouth', 42, 4); h.put('hb_crates4', 57, 12); h.put('lm_gen', 56, 9); h.put('lm_pylon', 60, 7)
for t, x, y in (('v', 43, 7), ('v', 43, 8), ('ne', 43, 9), ('h', 44, 9), ('h', 45, 9), ('h', 46, 9)): h.tile('cv_rail_' + t, (x, y))
h.tile('cv_cart', (45, 9)); h.put('wr_sacks', 45, 13); h.put('wr_sacks', 46, 13); h.put('wr_sacks', 45, 12); h.tile('nt_rocks_s2', (41, 8), (45, 7)); h.tile('nt_rocks_s0', (41, 7)); h.put('nt_boulder', 40, 12); h.tile('cv_tools', (46, 7))
h.wood([(41, -3), (75, -3), (75, 4), (66, 4), (62, 2), (50, 1), (41, 1)], P, 2, 2, at=(0, -1), lean=(0, 1)); h.trees('nt_pine_a', (47, 1), (53, 2), (55, 1), (58, 2), (61, 3), (63, 2))
h.trees('nt_pine_a', (35, 1), (68, 8), (70, 7), (66, 6), (70, 9), (64, 8), (62, 9)); h.some(['nt_bush1', 'nt_rocks_s0'], (67, 10), (65, 10), (64, 11))
# south of the east road: two houses, their beans and their washing
h.put('th_g', 42, 36); h.put('th_af', 48, 36); h.tile(BLUE, (47, 43), (51, 43)); h.tile(PINK, (41, 43)); h.put('hb_washline', 52, 41)
h.trees('nt_blossom', (39, 38)); h.trees('nt_tree_pink', (52, 36)); h.rail(44, 48, 53, 55, gaps=[(47, 48), (48, 48)])
for y in (49, 50, 52, 53):
    for x in range(45, 53):
        if (x, y) not in ((48, 49), (51, 53), (52, 53), (46, 52)): h.tile(4853 if y < 52 else 'gr_tuft2', (x, y))
h.wood([(62, 34), (75, 33), (75, 61), (42, 61), (42, 57), (55, 57), (57, 52), (63, 51), (65, 46), (64, 43), (60, 41)], W1, at=(0, 33))
h.trees('nt_blossom', (59, 37), (57, 43), (55, 48)); h.trees('nt_blossom', (60, 40), (61, 34)); h.trees('nt_pine_pink', (58, 36), (62, 43), (41, 52), (41, 55), (40, 50), (55, 52), (58, 50))
h.put('nt_stump', 61, 45); h.tile(VIO, (60, 47), (63, 47)); h.tile(WHITE, (63, 46)); h.some(['nt_fern1', 'nt_bush1', 'nt_fern1'], (64, 45), (59, 45), (59, 41), (54, 46), (43, 55), (58, 39)); h.put('nt_log', 58, 34)
# small growth, only where nobody mows: under walls, along the banks, round the trunks
h.some(['gr_tuft0', 'gr_clover0', 'gr_tuft1', 'gr_clover1', 'gr_tuft2'], (8, 20), (9, 21), (5, 26), (1, 28), (2, 34), (9, 35), (10, 36), (22, 38), (21, 41), (22, 42), (23, 40), (32, 38), (15, 47), (16, 48), (14, 52), (15, 51), (26, 51), (27, 50), (23, 50), (30, 53), (40, 40), (40, 41), (39, 42), (41, 36), (46, 30), (43, 29), (54, 39), (53, 38), (54, 36), (59, 44), (61, 45), (60, 48), (62, 46), (41, 21), (39, 21), (22, 21), (23, 21), (28, 24), (25, 21), (17, 25), (18, 26), (16, 18), (17, 17), (23, 13), (22, 14), (36, 12), (39, 13), (41, 12), (42, 10), (65, 9), (64, 10), (61, 11), (64, 21), (62, 22), (70, 26), (59, 34), (60, 36))
h.tile(4836, (34, 40), (34, 41)); h.tile(4845, (15, 19), (30, 24))
for s, x, y, d in (('trainer_FOREMAN', 29, 19, 2), ('NPC 06', 18, 36, 2), ('NPC 19', 54, 13, 1), ('NPC 05', 28, 45, 2), ('trainer_ENGINEER', 65, 28, 1), ('NPC 14', 13, 31, 2), ('Followers/BRONZONG', 48, 14, 2), ('Followers/FLOETTE', 27, 31, 1)): h.who(s, x, y, {1: 4, 2: 2}[d])
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
