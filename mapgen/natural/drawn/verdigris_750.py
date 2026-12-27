import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Verdigris, third drawing.  A mill town climbing a hill beside its stream.  You come in at the bottom, by the market; the way on is the gate at
the top, and the only way there is up through the town: steps by the lower fall, along Copper Row and over the water, steps again, and out past
the foundry.  Pink wood at the bottom, orchards half way, firs at the top."""
h = Hand(50, 56, 62, 'sh3', 5)
ST = ('auto', 'Gravel Spring', 'pf'); DIRT = ('auto', 'DirtDark', 'rejuvenation')
b, k, g, l, o, p, d, s = 'nt_blossom', 'nt_tree_pink', 'nt_dark_sh', 'nt_round_sh', 'tr_oak', 'nt_pine_pink', 'nt_pine_a', 'nt_dpine_sh'
WH, BL, RE, PI, VI, YE, FE = 4941, 4939, 5630, 5639, 5658, 5638, 6857
def lv(n, *c): h.ht[h.poly(c)] = n
def up(t, *at):
    a, c = dict(lily=(6844, 6852), rose=(6853, 6861), snow=(6863, 6871), leaf=(7055, 7063), fir=(7062, 7070), sap=(5614, 5622), cyp=(7071, 7079))[t]
    for x, y in at: h.tile(a, (x, y - 1)); h.tile(c, (x, y))
def ts(n, *at): h.trees(n, *at)
def row(t, y, *xs):
    for x in xs: h.tile(t, (x, y))
# ---------------------------------------- the land
h.ht[:] = 0
lv(1, (0,0),(50,0),(50,40),(44,40),(44,39),(36,39),(36,33),(12,33),(12,34),(0,34))
lv(2, (0,0),(50,0),(50,26),(47,26),(47,18),(41,18),(41,15),(32,15),(32,18),(13,18),(13,17),(7,17),(7,16),(0,16))
lv(3, (0,0),(50,0),(50,7),(42,7),(42,10),(36,10),(36,6),(33,6),(33,5),(27,5),(27,6),(7,6),(7,8),(0,8))
h.fall(21, 5, 3, 4); h.fall(21, 17, 3, 4); h.fall(21, 32, 3, 4)
h.wet |= h.box(21, 0, 23, 16) | h.box(21, 21, 23, 31) | h.box(20, 9, 24, 10) | h.box(20, 21, 24, 22) | h.box(20, 36, 24, 38) | h.box(21, 38, 23, 55) | h.box(23, 46, 37, 47) | h.box(36, 45, 49, 46)
h.steps(17, 32, 3, 3); h.steps(43, 17, 3, 3)
# ---------------------------------------- the ways
h.road(ST, h.box(0, 41, 31, 43) | h.box(9, 43, 18, 47) | h.box(17, 35, 19, 41) | h.box(3, 29, 45, 30) | h.box(17, 30, 19, 31) | h.box(43, 20, 45, 30) | h.box(43, 11, 45, 16) | h.box(24, 12, 49, 13) | h.box(8, 14, 20, 15) | h.box(18, 12, 20, 15) | h.box(4, 26, 5, 29) | h.box(15, 27, 16, 29) | h.box(28, 28, 29, 29) | h.box(35, 27, 36, 29))
h.bridge(21, 41, 23, 43, 'stone'); h.bridge(21, 29, 23, 30, 'jetty'); h.bridge(21, 12, 23, 13, 'jetty')
# ---------------------------------------- the houses
for n, x, y in (('red_pc', 4, 30), ('blue_mart', 11, 36), ('cu_cot', 28, 34), ('cu_ell', 2, 19), ('cu_shed', 14, 22), ('eb_wheel0', 18, 22), ('cu_flat', 25, 23), ('cu_cot', 33, 20), ('cu_hall', 7, 2), ('cu_flat', 28, 7), ('pf_minemouth', 2, 7)): h.put(n, x, y)
# ======================================== the bottom: the market
h.put('pf_fountain', 11, 43); h.put('pf_stall2', 16, 44); h.put('hb_boxes', 16, 42); h.put('hb_barrels', 10, 38); h.put('hb_keg', 10, 40); h.put('pf_signpost', 2, 39)
ts(b, (0, 36), (1, 38)); ts(k, (-1, 34)); ts(p, (2, 35))
ts(b, (0, 45), (3, 44), (6, 45), (-2, 47), (1, 47), (7, 47), (19, 48)); ts(k, (4, 47)); ts(b, (0, 49), (3, 49), (6, 49), (9, 49)); ts(l, (-3, 49)); ts(p, (12, 49), (17, 49)); ts(g, (14, 49)); row(VI, 48, 1); h.put('nt_shrub1', 19, 47); row(WH, 45, 8); row(WH, 46, 8)
up('lily', (20, 40), (20, 39)); up('rose', (20, 46)); h.tile(4836, (24, 37), (21, 45)); h.tile(4844, (24, 38), (22, 45), (30, 47)); h.tile(4836, (31, 47)); h.tile('cs_wrock0', (20, 36)); h.tile('cs_wrock1', (24, 36))
# the cove: the inn, its tables by the water, the bell where the two streams meet
h.put('gl_tables', 25, 36) ; row(PI, 40, 27); ts(k, (33, 42)); ts(b, (30, 43)); row(RE, 40, 35); h.put('hb_barrel2', 35, 38); up('cyp', (27, 37))
h.put('pf_bellpost', 25, 42); row(WH, 45, 24, 25, 26, 27); row(BL, 44, 24); row(BL, 45, 28); h.put('pf_stonebench', 28, 43) ; h.tile('mn_petals', (29, 42), (31, 41), (27, 43), (24, 42), (25, 41))
ts(b, (37, 42), (40, 43), (43, 42), (46, 43), (49, 42), (38, 48), (44, 48), (47, 48), (26, 49), (35, 48), (39, 50), (45, 50), (33, 50)); ts(k, (41, 41), (47, 41), (29, 48), (41, 48), (36, 50)); ts(p, (35, 42), (32, 48)); ts(g, (49, 49), (42, 50)); h.put('nt_shrub0', 24, 48); h.tile(FE, (39, 44), (45, 44))
# ======================================== half way: Copper Row
ts(l, (0, 19)); ts(p, (0, 22), (0, 25), (0, 27)); ts(o, (11, 20)); h.put('hb_washline', 11, 24); row(RE, 26, 6); row(YE, 26, 3); row(FE, 28, 12, 13); row(FE, 27, 13)
h.put('wr_sacks', 17, 27); h.put('wr_sacks', 18, 27); h.put('nt_log', 17, 28) ; h.fence(4, 10, 31); h.fence(12, 15, 31)
up('lily', (20, 28), (20, 27)); h.tile('cs_wrock2', (24, 21)); h.tile('cs_wrock0', (20, 21))
# the two houses over the water, each with a bed along the wall
row(RE, 28, 25, 26); row(YE, 28, 30, 31); row(PI, 27, 33, 34); row(BL, 27, 37, 38, 39); h.fence(33, 34, 28); h.fence(37, 39, 28); up('cyp', (32, 25), (32, 27)); ts(g, (30, 20)); ts(l, (33, 18)); ts(s, (36, 17), (38, 18), (32, 20)); h.put('nt_shrub0', 40, 18); ts(l, (40, 23)); ts(s, (41, 20), (25, 20)); h.put('pf_wlamp', 24, 26); h.put('pf_wlamp', 42, 28); h.put('pf_logbench', 30, 31); h.fence(25, 28, 31)
ts(l, (47, 28)); ts(g, (47, 31)); ts(s, (46, 27), (48, 34)); up('leaf', (46, 23), (46, 25)); row(FE, 21, 46, 47)
# the orchard on the bulge below it, and the well
h.put('pf_well', 38, 31)
for x, y in ((42, 32), (45, 33), (42, 35), (45, 36)): h.tree('nt_olive', x, y)
h.put('pf_hayrick', 37, 35); h.put('hb_boxes', 40, 35) ; h.fence(37, 43, 37); row(VI, 36, 39); 
# ======================================== the top: the foundry, the wire works, the gate
for t, x, y in (('v', 3, 10), ('ne', 3, 11), ('h', 4, 11), ('h', 5, 11), ('h', 6, 11)): h.tile('cv_rail_' + t, (x, y))
h.tile('cv_cart', (5, 11)); h.tile('nt_rocks_s2', (1, 10), (1, 11)); h.tile('nt_rocks_s0', (5, 9)); h.put('nt_boulder', 0, 12); h.put('sh_crates', 18, 9); h.put('wr_sacks', 5, 13); h.put('wr_sacks', 5, 12); h.put('hb_boxes', 8, 14); h.put('hb_barrel', 6, 12); up('fir', (1, 15), (3, 15)); h.put('pf_wlamp', 19, 14)
h.put('gw_spool', 34, 10); h.put('lm_pylon', 25, 8); h.put('lm_pylon', 46, 7); h.fence(46, 49, 11); h.fence(47, 49, 14); row(FE, 11, 27)
ts(d, (28, 15), (30, 15), (29, 14), (46, 15)); h.put('pf_stonebench', 24, 15); h.fence(24, 27, 16); ts(d, (36, 10), (38, 10), (40, 10)); up('fir', (42, 14), (42, 16)); ts(d, (48, 15), (47, 17), (48, 19), (47, 21), (49, 22), (48, 23))
# the firs on the mountain
h.wood([(-3, -3), (20, -3), (20, 5), (7, 5), (7, 7), (-3, 7)], [d], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(25, -3), (53, -3), (53, 6), (42, 6), (42, 9), (37, 9), (36, 5), (25, 4)], [d], 2, 2, at=(1, -1), lean=(0, 1))
# past the edge of the town, wood all the way down
h.wood([(-3, 51), (20, 51), (20, 59), (-3, 59)], [b, b, k, b, g], at=(1, 51), lean=(0, 1)); h.wood([(25, 51), (53, 51), (53, 59), (25, 59)], [b, b, k, b, g], at=(0, 52), lean=(0, 1))
for s_, x, y, f in (('trainer_FOREMAN', 27, 44, 4), ('NPC 06', 17, 46, 2), ('NPC 19', 14, 14, 2), ('NPC 05', 29, 41, 2), ('trainer_ENGINEER', 35, 12, 4), ('NPC 14', 5, 42, 6), ('Followers/BRONZONG', 11, 15, 2), ('Followers/FLOETTE', 10, 44, 6)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
