import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Verdigris, drawn from why each thing is there (design/MAP_STUDY.md, the first section).
The town is a border.  Copper in the rock turns Zenith's stream green; Elowen's comes clean out of the wood; they meet below the bridge and run on side by
side.  East of the water: laid stone, straight streets, copper roofs (bright when new, brown, then green), and nothing grows on the bank.  West of it:
trodden earth, timber, a garden, lilies.  You come in from the Wired Wood, bottom right, with the Center in front of you.
The bell and the Thunder Stone are in sight of the road and off it: in at the foundry's front door (47, 15), out of its wheelhouse (41, 15) into the
yard, over the planks under the fall, and down the ledge on to the bridge."""
h = Hand(64, 43, 63, 'sh3', 5)
ST = ('auto', 'Gravel Spring', 'pf'); DIRT = ('auto', 'DirtDark', 'rejuvenation')
b, k, g, l, p, s, ol = 'nt_blossom', 'nt_tree_pink', 'nt_dark_sh', 'nt_round_sh', 'nt_pine_pink', 'nt_dpine_sh', 'nt_olive'
d, w0, w1 = 'nt_pine_a', 'sp:silk0', 'sp:silk1'
WH, BL, RE, PI, VI, YE, FE = 4941, 4939, 5630, 5639, 5658, 5638, 6857
def up(t, *at):
    a, c = dict(lily=(6844, 6852), rose=(6853, 6861), snow=(6863, 6871), leaf=(7055, 7063), fir=(7062, 7070), sap=(5614, 5622), cyp=(7071, 7079))[t]
    for x, y in at: h.tile(a, (x, y - 1)); h.tile(c, (x, y))
def row(t, y, *xs):
    for x in xs: h.tile(t, (x, y))
def ts(n, *at): h.trees(n, *at)
B = h.box
# ---------------------------------------- the land: a wall of rock with the green water coming off it, the clean water round its foot, the tongue between them
h.ht[B(25, 0, 63, 9)] = 1; h.ht[B(58, 10, 63, 11)] = 1; h.ht[B(25, 9, 27, 9)] = 0
clean = B(18, 0, 20, 2) | B(18, 3, 21, 4) | B(19, 4, 22, 5) | B(20, 5, 23, 7) | B(21, 7, 24, 8) | B(22, 8, 24, 22) | B(23, 22, 25, 23) | B(24, 24, 27, 24) | B(25, 25, 29, 25) | B(26, 26, 29, 26) | B(27, 27, 29, 42)
green = B(34, 0, 36, 22) | B(33, 14, 37, 15) | B(33, 22, 35, 23) | B(31, 24, 34, 24) | B(30, 25, 33, 26) | B(30, 27, 32, 42)
h.wet |= clean | green; h.green |= green; h.fall(34, 9, 3, 6)
# ---------------------------------------- the ways: laid stone on Zenith's side, trodden earth on Elowen's; they change hands on the tongue
h.road(ST, B(29, 18, 57, 20) | B(37, 21, 42, 23) | B(43, 21, 45, 32) | B(34, 30, 63, 32) | B(47, 16, 48, 17) | B(50, 29, 51, 29) | B(54, 17, 55, 17) | B(38, 29, 39, 29))
h.road(DIRT, B(20, 18, 28, 20) | B(10, 19, 21, 21) | B(0, 20, 11, 22) | B(11, 17, 12, 18) | B(9, 22, 10, 33) | B(9, 32, 23, 33) | B(14, 31, 15, 33) | B(22, 27, 23, 33))
h.bridge(34, 18, 36, 20, 'stone'); h.bridge(22, 18, 24, 20, 'h'); h.bridge(34, 15, 36, 16, 'jetty')
# ======================================== ZENITH'S BANK
h.put('cu_shed', 40, 11); h.put('cu_cot', 44, 9); h.put('new_flat', 52, 11); h.put('red_care', 47, 22); h.put('turn_shed', 37, 24)
# the wheel drives the hammers; its yard is shut to the street, and what is in it can be seen over the rail
h.put('eb_wheel0', 37, 12); h.fence(37, 43, 17); h.put('wr_sacks', 42, 16); h.put('wr_sacks', 43, 16)
# the bridgehead, where a cart from either side stops
h.put('pf_stall2', 38, 20); h.put('hb_boxes', 41, 21);
# the wire: in at the gate, along the street, down to the inventor's shed
for x, y in ((57, 26), (41, 26)): h.put('lm_pylon', x, y)
h.put('gw_spool', 35, 28); 
h.put('lm_arclamp', 46, 21); h.put('lm_arclamp', 46, 27); h.put('pf_signpost', 55, 28); h.put('pf_signpost', 9, 18)
# ======================================== THE TONGUE
h.put('vb_rack', 29, 11); h.put('vb_bell', 26, 14); h.ledge(25, 33, 17)
h.put('pf_roadstone', 29, 21); h.put('pf_stonebench', 28, 23)
h.tile('nt_rocks_s2', (33, 13)); h.tile('nt_rocks_s0', (37, 16))
# ======================================== ELOWEN'S BANK
S0 = K.STAMPS['sh_cot']; K.STAMPS['sh_cot1'] = dict(S0, layers=[[[0 if c == 0 and r < 3 or c == 7 else t for c, t in enumerate(R)] for r, R in enumerate(L)] for L in S0['layers']])      # its neighbour's fence came along with it
h.put('sh_cot1', 9, 10); h.put('sh_small', 16, 11); h.put('sh_cot1', 11, 24)
h.put('hb_barrels', 20, 15); h.put('hb_keg', 20, 17); h.tile(4835, (16, 18), (18, 18)); h.put('pf_lantern', 14, 16); h.put('pf_lantern', 20, 20)
h.put('gl_tables', 20, 22); ts(b, (17, 22), (14, 23)); ts(k, (24, 29))
# the tea garden: three beds, hedged off from the path
for y, t in ((28, WH), (29, VI), (30, WH)): row(t, y, 18, 19, 20)
h.put('pf_logbench', 24, 32)
up('lily', (21, 10), (21, 13), (25, 24)); up('rose', (21, 14), (22, 25)); up('lily', (24, 28), (26, 30), (26, 34)); h.tile(4844, (22, 12), (23, 21), (28, 28), (27, 31)); h.tile(4836, (22, 11), (24, 16), (27, 32))
ts(b, (23, 36)); ts(l, (17, 7)); ts(s, (22, 2), (23, 4), (22, 0)); ts(b, (14, 8))
# ======================================== the woods: Candle Down's on the west, the Wired Wood on the east, firs on the rock
h.wood([(-3, -3), (18, -3), (18, 4), (19, 7), (8, 8), (7, 19), (-3, 19)], [g, g, s, l], 3, 2, at=(-1, -1)); h.wood([(-3, 23), (8, 23), (8, 34), (22, 35), (25, 38), (26, 46), (-3, 46)], [g, g, s, l], 3, 2, at=(-1, 23))
h.wood([(26, -3), (33, -3), (33, 7), (28, 8), (26, 6)], [d], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(38, -3), (67, -3), (67, 17), (59, 17), (58, 8), (38, 7)], [d, d, d, d, w0], 3, 2, at=(1, -1))
h.wood([(60, 17), (67, 17), (67, 29), (60, 29)], [d, d, w0], 3, 2, at=(1, 17)); h.wood([(33, 36), (44, 34), (67, 33), (67, 48), (33, 48)], [d, d, g, d, w1], 3, 2, at=(1, 34))
for s_, x, y, f in (('trainer_FOREMAN', 31, 15, 2), ('NPC 06', 39, 23, 2), ('NPC 19', 53, 18, 2), ('NPC 05', 19, 25, 6), ('trainer_ENGINEER', 59, 29, 4), ('NPC 14', 13, 20, 6), ('Followers/BRONZONG', 50, 17, 2), ('Followers/FLOETTE', 19, 27, 2), ('Object ball', 39, 16, 2), ('trainer_BLACKBELT', 36, 33, 6), ('trainer_SCIENTIST', 41, 30, 2), ('trainer_POKEMONBREEDER', 19, 18, 2)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
