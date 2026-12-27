import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.land import *
"""Verdigris (750).  The ground first (design/MAP_STUDY.md, "How the ground is built"): four levels and a mountain.
1 the lower town and the river, 2 the street, 3 the shelf with the bells, 4 to 8 the copper mountain running off the top of the map.
Both streams come down it and fall one row at every line they cross; the copper one turns green, and they mix below the last fall.
East of the water laid stone and copper roofs, and nothing grows; west of it trodden earth, timber, a garden.  In from the Wired Wood (east), out to
Candle Down (west)."""
h = Land(64, 48, 63, RED, 5); B = h.box
ST = ('auto', 'Gravel Spring', 'pf'); DIRT = ('auto', 'DirtDark', 'rejuvenation')
b, k, g, l, s, d, w0, w1 = 'nt_blossom', 'nt_tree_pink', 'nt_dark_sh', 'nt_round_sh', 'nt_dpine_sh', 'nt_pine_a', 'sp:silk0', 'sp:silk1'
WH, BL, RE, PI, VI, YE, FE = 4941, 4939, 5630, 5639, 5658, 5638, 6857
def up(t, *at):
    a, c = dict(lily=(6844, 6852), rose=(6853, 6861), leaf=(7055, 7063), fir=(7062, 7070))[t]
    for x, y in at: h.tile(a, (x, y - 1)); h.tile(c, (x, y))
def row(t, y, *xs):
    for x in xs: h.tile(t, (x, y))
def ts(n, *at): h.trees(n, *at)
# ------------------------------ heights.  1 the lower town and the river, 2 the street, 3 the shelf under the mountain, 4 and up the copper mountain
h.level(1, (0, 4, 38), (5, 9, 39), (10, 14, 41), (15, 18, 42), (19, 30, 43), (31, 34, 42), (35, 38, 40), (39, 44, 38), (45, 51, 37), (52, 57, 38), (58, 63, 40))
h.level(2, (0, 2, 26), (3, 6, 25), (7, 10, 24), (11, 14, 23), (15, 18, 22), (19, 27, 23), (28, 32, 23), (33, 41, 22), (42, 47, 21), (48, 55, 20), (56, 58, 21), (59, 63, 23))
h.level(3, (0, 3, 9), (4, 6, 7), (7, 12, 6), (13, 24, 7), (25, 39, 15), (40, 57, 9), (58, 63, 16))
h.level(4, (0, 7, 2), (8, 11, 3), (12, 25, 2), (26, 38, 10), (39, 46, 8), (47, 58, 8), (59, 63, 14))
h.level(5, (27, 37, 9), (38, 45, 7), (46, 52, 5), (53, 59, 6), (60, 63, 12))
h.level(6, (28, 32, 5), (33, 44, 4), (45, 53, 3), (54, 60, 4), (61, 63, 9))
h.level(7, (29, 31, 4), (32, 43, 3), (44, 54, 2), (55, 61, 3), (62, 63, 7))
h.level(8, (30, 31, 1), (32, 55, 0), (56, 62, 1))
h.rocky = h.ht >= 3; h.rocky[:, :25] = False
clean = B(15, 0, 17, 3) | B(16, 3, 19, 4) | B(18, 4, 21, 5) | B(20, 5, 22, 12) | B(21, 12, 23, 24) | B(22, 24, 26, 26) | B(25, 26, 28, 28) | B(26, 28, 29, 32) | B(25, 32, 28, 35) | B(24, 34, 26, 37) | B(22, 36, 28, 47)
green = B(38, 0, 40, 5) | B(34, 5, 40, 6) | B(34, 6, 36, 23) | B(34, 23, 37, 27) | B(31, 25, 35, 27) | B(30, 26, 33, 28) | B(30, 28, 32, 32) | B(29, 32, 31, 35) | B(27, 34, 30, 37)
h.wet |= clean | green; h.green |= green & ~B(0, 36, 63, 47)
# ------------------------------ ways: stone and straight for Zenith, earth and crooked for Elowen
h.road(ST, B(29, 17, 59, 19) | B(46, 20, 47, 30) | B(38, 29, 63, 30) | B(48, 15, 49, 17) | B(55, 15, 56, 17) | B(51, 28, 52, 29) | B(42, 28, 43, 29))
h.road(DIRT, B(12, 18, 28, 19) | B(6, 19, 14, 20) | B(0, 20, 8, 21) | B(12, 17, 13, 18) | B(16, 19, 17, 33) | B(12, 32, 23, 33))
h.bridge(34, 17, 36, 19, 'stone'); h.pier(21, 23, 18); h.pier(34, 36, 12)
h.flight(37, 15); h.flight(46, 21); h.flight(16, 22)
# ------------------------------ Zenith's bank
h.put('cu_shed', 41, 10); h.put('cu_cot', 45, 8); h.put('new_flat', 52, 10); h.put('red_care', 48, 21); h.put('turn_shed', 41, 23); h.put('eb_wheel0', 38, 24); h.put('pf_stall2', 57, 25)
h.put('wr_sacks', 43, 15); h.put('wr_sacks', 44, 15); h.put('gw_spool', 38, 27)
h.put('lm_pylon', 61, 25)
h.put('lm_arclamp', 40, 13); h.put('lm_arclamp', 56, 27); h.put('pf_signpost', 60, 27)
# ------------------------------ the tongue
h.put('vb_rack', 26, 9); h.put('vb_bell', 30, 12); h.put('pf_roadstone', 28, 20); h.put('pf_stonebench', 30, 21)
# ------------------------------ Elowen's bank
S0 = K.STAMPS['sh_cot']; K.STAMPS['sh_cot1'] = dict(S0, layers=[[[0 if c == 0 and r < 3 or c == 7 else t for c, t in enumerate(R)] for r, R in enumerate(L)] for L in S0['layers']])
h.put('sh_cot1', 9, 10); h.put('sh_small', 16, 11); h.put('sh_cot1', 9, 25); h.put('hb_barrels', 20, 15); h.put('pf_lantern', 15, 15); h.tile(4835, (17, 17), (19, 17))
for y, t in ((28, WH), (29, VI), (30, WH)): row(t, y, 20, 21, 22)
# rock: what has come down lies at the foot of it.  Nothing grows on the copper
D0 = RED
for x, y in ((27, 8), (48, 6), (59, 18)): h.tile('nt_rocks_s0', (x, y))
h.tile('nt_rocks_s2', (24, 16), (33, 8), (51, 4), (42, 6))
# the clean water has things growing along it, the green has none
up('lily', (24, 11), (24, 15), (23, 29), (22, 35)); up('rose', (24, 13), (24, 21), (21, 25)); h.tile(4844, (22, 14), (22, 21), (24, 26), (27, 30)); h.tile(4836, (23, 11), (21, 10), (26, 31), (24, 38))
ts(b, (18, 24), (13, 7)); ts(k, (17, 6)); h.put('pf_logbench', 21, 34)
# ------------------------------ woods: everything you can't walk on, right up to the lines
W1 = [g, g, l, s]; E1 = [d, d, d, d, d, w0]
h.wood([(-3, -3), (16, -3), (16, 4), (18, 6), (18, 7), (-3, 9)], W1, 3, 2, at=(-1, -1)); h.wood([(19, -3), (25, -3), (25, 6), (22, 5), (19, 3)], W1, 3, 2, at=(-1, -1))
h.wood([(-3, 8), (8, 8), (8, 16), (6, 17), (-3, 17)], W1, 3, 2, at=(-1, 7)); h.wood([(-3, 22), (8, 21), (8, 34), (11, 35), (21, 36), (21, 48), (-3, 48)], W1, 3, 2, at=(-1, 21))
h.wood([(33, 33), (38, 32), (64, 32), (67, 48), (29, 48), (29, 39)], E1, 2, 2, at=(0, 31), lean=(0, 1)); h.wood([(59, 17), (67, 17), (67, 28), (62, 28), (62, 24), (59, 23)], E1, 2, 2, at=(1, 17), lean=(0, 1))
for s_, x, y, f in (('trainer_FOREMAN', 28, 13, 2), ('NPC 06', 58, 28, 2), ('NPC 19', 54, 16, 2), ('NPC 05', 19, 29, 6), ('trainer_ENGINEER', 62, 29, 4), ('NPC 14', 10, 19, 6), ('Followers/BRONZONG', 51, 16, 2), ('Followers/FLOETTE', 21, 27, 2), ('Object ball', 38, 11, 2), ('trainer_BLACKBELT', 39, 30, 6), ('trainer_SCIENTIST', 44, 28, 2), ('trainer_POKEMONBREEDER', 20, 17, 2)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], 1), h.bad, h.deep)
