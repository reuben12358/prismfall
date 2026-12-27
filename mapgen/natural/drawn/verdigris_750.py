import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Verdigris, second drawing.  A town in the lap of a hill.  The hill comes down round it in low steps, two streams come over the steps, and they
meet below the bell.  Old town and market on the west bank, the copper people's brick row on the east, the foundry on the shelf above them."""
h = Hand(64, 52, 50, 'step', 5)
ST = ('auto', 'Gravel Spring', 'pf'); DIRT = ('auto', 'DirtDark', 'rejuvenation')
b, k, g, l, o, p, d, s = 'nt_blossom', 'nt_tree_pink', 'nt_dark_sh', 'nt_round_sh', 'tr_oak', 'nt_pine_pink', 'nt_pine_a', 'nt_dpine_sh'
WH, BL, RE, PI, VI, YE, FE = 4941, 4939, 5630, 5639, 5658, 5638, 6857
def lv(n, *c): h.ht[h.poly(c)] = n
def up(t, *at):                                                                 # a plant two tiles tall, standing on y
    a, c = dict(lily=(6844, 6852), rose=(6853, 6861), snow=(6863, 6871), leaf=(7055, 7063), fir=(7062, 7070), sap=(5614, 5622), cyp=(7071, 7079))[t]
    for x, y in at: h.tile(a, (x, y - 1)); h.tile(c, (x, y))
def ts(n, *at): h.trees(n, *at)
# ------------------------------------------------ the hill
h.ht[:] = 0
lv(1, (0,0),(64,0),(64,44),(61,44),(61,45),(53,45),(53,46),(42,46),(42,45),(28,45),(28,46),(22,46),(22,47),(19,47),(19,48),(5,48),(5,47),(0,47))
lv(2, (0,0),(64,0),(64,24),(58,24),(58,20),(56,20),(56,17),(33,17),(33,12),(34,12),(34,9),(33,9),(33,8),(23,8),(23,9),(18,9),(18,8),(12,8),(12,12),(3,12),(3,15),(0,15))
lv(3, (0,0),(64,0),(64,21),(61,21),(61,18),(57,18),(57,16),(34,16),(34,13),(35,13),(35,8),(34,8),(34,7),(22,7),(22,8),(19,8),(19,7),(11,7),(11,11),(2,11),(2,13),(0,13))
lv(4, (0,0),(64,0),(64,17),(63,17),(63,14),(59,14),(59,9),(57,9),(57,6),(24,6),(24,4),(14,4),(14,6),(10,6),(10,10),(5,10),(5,8),(0,8))
lv(5, (0,0),(64,0),(64,12),(61,12),(61,7),(58,7),(58,4),(50,4),(50,5),(40,5),(40,3),(36,3),(36,5),(25,5),(25,2),(13,2),(13,3),(9,3),(9,9),(6,9),(6,5),(0,5))
# ------------------------------------------------ the two waters
h.fall(7, 8, 2, 5); h.fall(29, 4, 3, 5); h.fall(31, 44, 3, 2)
h.wet |= h.box(7, 0, 8, 7) | h.box(29, 0, 31, 3)
h.wet |= h.box(6, 13, 10, 15) | h.box(7, 14, 13, 16) | h.box(12, 15, 18, 17) | h.box(17, 16, 28, 18) | h.box(28, 9, 32, 11) | h.box(29, 9, 31, 20) | h.box(26, 17, 32, 20) | h.box(29, 21, 32, 36) | h.box(30, 35, 33, 40) | h.box(31, 39, 33, 44) | h.box(29, 46, 35, 48) | h.box(30, 47, 36, 51)
h.steps(45, 15, 3, 2)
# ------------------------------------------------ the ways
h.road(ST, h.box(12, 27, 28, 30) | h.box(16, 30, 25, 33) | h.box(33, 27, 63, 29) | h.box(45, 17, 47, 27) | h.box(37, 29, 38, 40) | h.box(37, 39, 60, 40) | h.box(53, 29, 54, 40))
h.road(DIRT, h.box(0, 28, 11, 30) | h.box(17, 19, 18, 26) | h.box(15, 34, 16, 42) | h.box(15, 41, 28, 42) | h.box(3, 39, 15, 40) | h.box(17, 13, 18, 15) | h.box(14, 14, 18, 15) | h.box(18, 14, 27, 15))
h.road(DIRT, h.box(43, 11, 51, 14))
h.bridge(29, 27, 32, 29, 'stone'); h.bridge(17, 15, 18, 18, 'v'); h.bridge(29, 41, 31, 41, 'jetty')
# ------------------------------------------------ the houses
for n, x, y in (('cv_pc', 19, 20), ('sp_inn', 11, 19), ('th_m', 12, 8), ('th_w', 5, 33), ('th_a', 18, 34), ('sp_cafe', 22, 35), ('eb_wheel0', 33, 21), ('th_k', 35, 19), ('th_ac', 39, 17), ('th_ad', 48, 18), ('th_i', 52, 17),
                ('wh_e', 41, 3), ('th_g', 39, 31), ('th_af', 44, 31), ('th_n', 48, 31), ('wh_a', 56, 30)): h.put(n, x, y)
# ------------------------------------------------ high ground: the Elowen wood in the west, firs in the east
ts(b, (0, -1), (3, -1), (10, 0), (16, -1), (22, -1), (25, 0), (1, 2)); ts(k, (13, -1), (4, 1), (19, 0)); ts(g, (-2, 1), (-1, 5))
ts(b, (2, 5)); ts(p, (5, 3), (25, 2), (27, 1), (11, 4), (16, 5), (22, 4)); ts(b, (18, 4)); ts(k, (-1, 9)); up('sap', (15, 5), (21, 6), (4, 7)); h.some([FE, 'nt_bush1'], (13, 5), (21, 5), (17, 6), (0, 7), (3, 8), (9, 1), (6, 2), (28, 3))
ts(d, (41, 0), (43, 1), (45, 0), (47, 1), (40, 2), (32, 1), (34, 0), (36, -1), (38, 0), (32, -1), (49, 0), (51, 1), (53, 0), (55, 1), (57, 0), (59, 1), (61, 0), (62, 2), (60, 3), (62, 4), (58, 2), (56, -1), (52, -1), (60, -1), (36, 1)); ts(g, (62, 6)); ts(d, (62, 9), (63, 1))
h.some([FE, 6893, 'nt_bush1'], (33, 3), (34, 3), (49, 3), (51, 3), (59, 5), (61, 6), (63, 9), (57, 3)); ts(d, (37, 3), (38, 3)); up('sap', (36, 4), (39, 4))
# the steps down the east side, a tree to a ledge
ts(d, (57, 10), (61, 14), (58, 14), (62, 18)); ts(p, (59, 18), (61, 21)); ts(b, (59, 21)); h.some([FE, 'nt_rocks_s0', WH], (59, 12), (60, 13), (60, 16), (62, 16), (58, 18), (63, 19), (63, 22), (58, 22))
# ------------------------------------------------ the foundry shelf
h.put('pf_minemouth', 36, 6)
for t, x, y in (('v', 37, 9), ('v', 37, 10), ('ne', 37, 11), ('h', 38, 11), ('h', 39, 11), ('h', 40, 11)): h.tile('cv_rail_' + t, (x, y))
h.tile('cv_cart', (39, 11)); h.put('sh_crates', 49, 8); h.put('hb_crates4', 52, 13); h.put('lm_gen', 52, 7); h.put('lm_pylon', 55, 7); h.put('wr_sacks', 42, 12); h.put('wr_sacks', 41, 12); h.put('wr_sacks', 42, 13); h.tile('nt_rocks_s2', (35, 11), (39, 8)); h.tile('nt_rocks_s0', (40, 7), (39, 9)); h.put('nt_boulder', 36, 13); h.tile('cv_tools', (40, 13)); h.put('hb_barrel', 51, 9); h.put('hb_barrel', 52, 9)
up('fir', (54, 12), (55, 13), (39, 14)); h.tile(FE, (55, 14), (54, 14), (38, 14), (35, 14)); h.put('pf_wlamp', 44, 12)
# ------------------------------------------------ the point, between the waters: the rain-gatherer's garden and the bell
h.put('hb_barrel2', 17, 11); h.put('hb_barrel2', 18, 11)
h.put('pf_bellpost', 27, 13); ts(k, (25, 10)); ts(b, (21, 10), (18, 9)); ts(p, (24, 9), (27, 9))
h.tile(WH, (26, 13), (28, 13), (26, 12), (28, 12), (28, 14)); h.tile(BL, (25, 13), (25, 12), (28, 15)); h.tile(PI, (19, 13), (20, 13), (21, 13)); h.tile(YE, (20, 12)); h.put('pf_stonebench', 22, 13); h.tile('mn_petals', (24, 13), (23, 12), (26, 14), (19, 12), (24, 15)); h.tile(FE, (11, 13), (20, 11), (24, 12), (12, 14))
# ------------------------------------------------ the west bank wood
ts(b, (0, 15), (3, 16), (1, 18), (4, 19), (0, 21), (3, 22), (6, 21)); ts(k, (-2, 17), (6, 18)); ts(g, (-2, 20), (-2, 23)); ts(l, (1, 24)); ts(p, (4, 13), (1, 13), (8, 19), (5, 24), (9, 23), (3, 24))
h.some([FE, 'nt_bush1', FE], (5, 16), (3, 19), (7, 17), (0, 17), (6, 24), (0, 26), (4, 27), (9, 21), (5, 13)); up('lily', (7, 26), (10, 18)); up('sap', (10, 21)); up('rose', (4, 26)); h.tile(WH, (8, 26), (2, 27), (1, 27)); h.tile(RE, (9, 26), (9, 27))
# ------------------------------------------------ inn, alley, Center
h.put('hb_barrel', 10, 24); h.put('hb_keg', 10, 26); h.put('pf_signpost', 11, 26); h.tile(BL, (26, 25), (27, 25), (26, 26)); ts(b, (26, 21)); ts(p, (27, 23)); h.tile(FE, (26, 23), (28, 26)); up('lily', (28, 22)); h.tile(PI, (27, 26))
h.put('pf_planter1', 19, 27); h.put('pf_planter1', 23, 27)
# the market
h.put('pf_fountain', 18, 29); h.put('pf_stall2', 13, 28); h.put('pf_stall3', 25, 28); h.put('hb_boxes', 27, 29); h.put('hb_boxes2', 12, 28); h.put('hb_barrel', 16, 32); h.put('hb_keg', 17, 33)
# the green corners of it: west with the old oak, east down to the river
ts(o, (12, 32)); h.put('lm_bench', 13, 34); h.tile(RE, (12, 31), (15, 31), (15, 32)); h.tile(FE, (12, 34), (15, 33)); h.put('pf_lantern', 15, 29)
ts(b, (26, 32)); h.tile(WH, (26, 31), (28, 31)); h.tile(BL, (27, 31), (28, 34)); h.tile(FE, (28, 32), (26, 34))
# ------------------------------------------------ behind the market: two houses, tea on the bank
ts(g, (12, 36)); h.tile(4853, (17, 36), (17, 38)); h.tile(4854, (17, 37), (17, 39)); h.tile(RE, (17, 40)); h.put('gl_tables', 27, 36); h.tile(PI, (27, 35), (28, 35)); up('rose', (29, 38))
h.put('hb_boat2', 30, 39); h.tile('hb_rope', (28, 40)); h.tile('cs_wrock0', (32, 42)); h.tile('cs_wrock1', (31, 43)); ts(p, (26, 43)); ts(b, (18, 43), (21, 44)); ts(p, (24, 43)); h.tile(VI, (17, 44), (17, 45), (24, 45)); h.tile(FE, (21, 45), (25, 45), (28, 44)); up('snow', (29, 44))
# ------------------------------------------------ the farm and its orchard on the edge of the drop
h.tile(YE, (4, 38), (11, 38)); h.tile(RE, (4, 37)); h.put('hb_washline', 1, 36); ts(l, (1, 33)); ts(p, (0, 31), (4, 31), (0, 38)); ts(b, (-2, 34)); ts(b, (8, 31)); ts(p, (6, 31)); h.put('nt_shrub1', 10, 31); h.tile(FE, (3, 32), (11, 33), (3, 35), (0, 41))
for x in (1, 4, 7, 10): ts('nt_olive', (x, 42))
for x in (2, 5, 8): ts('nt_olive', (x, 44))
h.fence(5, 13, 46); h.fence(0, 3, 45)
h.put('hb_boxes', 13, 42); h.put('pf_hayrick', 12, 44); h.tile(FE, (0, 44), (15, 45), (16, 46)); h.tile(RE, (15, 44))
# ------------------------------------------------ copper row
h.put('wr_sacks', 34, 24); h.put('wr_sacks', 34, 25); h.put('nt_log', 33, 26); h.put('pf_wlamp', 44, 25); h.put('pf_wlamp', 39, 29); h.put('wr_supply', 58, 26); h.tile(RE, (39, 26), (40, 26)); h.tile(YE, (43, 26), (44, 26))
h.tile(PI, (48, 26), (51, 26)); h.tile(VI, (52, 26), (55, 26)); up('fir', (56, 23), (56, 25)); h.tile(FE, (57, 25), (57, 24)); ts(b, (59, 24)); h.put('pf_signpost', 62, 25); h.tile(WH, (62, 26), (57, 26)); up('sap', (61, 24)); h.tile(FE, (33, 18), (34, 18), (38, 18)); h.put('nt_shrub0', 36, 17); up('fir', (38, 18))
# ------------------------------------------------ the block below it
h.put('nt_shrub1', 47, 30); h.put('nt_shrub0', 39, 30); h.put('nt_shrub1', 42, 30); h.tile(FE, (41, 30), (45, 30), (50, 30)); up('fir', (47, 36), (47, 38)); h.tile(RE, (47, 34)); h.put('nt_azalea0', 51, 30); up('cyp', (52, 34), (52, 38)); h.tile(PI, (52, 36), (52, 35)); h.tile(BL, (47, 33))
ts(b, (34, 31), (34, 41)); ts(k, (34, 33)); ts(p, (35, 35), (34, 43)); h.put('lm_bench', 34, 38); h.tile(FE, (36, 30), (34, 36), (36, 40)); h.tile(WH, (34, 39), (36, 39), (35, 40)); up('lily', (33, 33), (36, 42)); h.put('pf_lantern', 36, 36)
# wire works
ts(d, (62, 32), (62, 35)); h.put('gw_spool', 57, 41); h.put('gw_spool', 59, 42); h.put('lm_pylon', 62, 37); ts(p, (55, 32)); h.tile(FE, (55, 31), (55, 35), (61, 42)); up('fir', (55, 37))
# the beans and the washing over the drop
h.road(DIRT, h.box(41, 42, 48, 43))
for x in range(41, 49): h.tile(4853 if x not in (44,) else 'gr_tuft2', (x, 42)); h.tile('gr_tuft2' if x % 3 else 4854, (x, 43))
h.put('hb_washline', 50, 42); h.tile(VI, (39, 42), (40, 42)); h.tile(FE, (55, 43), (39, 43), (49, 44)); h.put('nt_shrub1', 54, 41); up('rose', (62, 41)); h.tile(RE, (49, 42), (49, 43)); h.put('hb_barrel', 40, 42)
# ------------------------------------------------ the wood below the town
h.wood([(-3, 50), (29, 50), (29, 56), (-3, 56)], [b, b, b, k, g, b, l], at=(0, 50), lean=(0, 1)); h.wood([(37, 49), (68, 49), (68, 56), (37, 56)], [b, b, k, g, b, g], at=(1, 49), lean=(0, 1))
ts(b, (1, 48), (8, 48), (23, 48), (38, 47), (45, 47), (48, 47), (61, 47)); ts(k, (19, 49), (57, 47)); ts(g, (4, 49), (12, 48), (41, 48), (54, 47)); ts(l, (15, 49), (51, 48)); up('sap', (11, 50), (44, 48), (22, 49)); up('snow', (0, 49), (53, 48)); h.tile(4853, (7, 50), (60, 48)); h.tile(4854, (18, 49), (37, 48))
ts(p, (26, 47), (37, 46), (62, 45)); h.tile(FE, (40, 46), (50, 47), (24, 47), (6, 49)); h.tile(VI, (56, 46), (57, 46)); h.tile(WH, (43, 47), (26, 46))
h.tile('mn_petals', (25, 32), (24, 33), (27, 34), (29, 31), (33, 31), (37, 32), (38, 34), (60, 27), (61, 28), (25, 19), (28, 24), (3, 28), (18, 42), (36, 41), (8, 14), (12, 15), (19, 11), (2, 24))
h.tile('cs_wrock0', (30, 10), (10, 14)); h.tile('cs_wrock1', (31, 11), (8, 14)); h.tile('cs_wrock2', (29, 11), (7, 15)); h.tile(4836, (26, 18), (13, 16), (30, 33)); h.tile(4844, (27, 18), (27, 19), (15, 16), (30, 34), (29, 24))
for s_, x, y, f in (('trainer_FOREMAN', 26, 15, 6), ('NPC 06', 14, 30, 2), ('NPC 19', 46, 12, 4), ('NPC 05', 25, 41, 2), ('trainer_ENGINEER', 57, 40, 2), ('NPC 14', 9, 29, 6), ('Followers/BRONZONG', 48, 13, 2), ('Followers/FLOETTE', 23, 31, 4)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
