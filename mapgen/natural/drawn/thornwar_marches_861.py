import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.land import *
"""The Thornwar Marches (861).  1 the low wood, 2 the pass, 3 and 4 two shelves the road climbs, 5 the high ground with the fort on the end of it, 6 the
shoulder under Thornwatch, 7 and 8 bare rock, 9 a wooded top.  The road either goes under the fort and up the shelves, or up three rows of steps and
through it; each way has a soldier on it.  The wall stands one tile back from the edge, all the way round, with a gate at each end.
The goat path at level 4 runs out over the pass.  The camp is over the bridge, the Glyph cave (873) is in the face under Thornwatch."""
h = Land(54, 74, 62, DARK, 7); B = h.box
DIRT = ('auto', 'DirtDark', 'rejuvenation'); ASH = ('patch', 'S_floorpatch_')
r, pr, bl, pb, pu, dg, fir, dead = 'nt_tree_red', 'nt_pine_red', 'nt_tree_blue', 'nt_pine_blue', 'nt_tree_purp', 'nt_dark_sh', 'nt_pine_a', 'x_dead_char'
def ts(n, *at): h.trees(n, *at)
def row(t, y, *xs):
    for x in xs: h.tile(t, (x, y))
# ------------------------------ heights.  1 the low wood, 2 the pass, 3 and 4 two shelves, 5 the high ground with the fort on the end of it, 6 the shoulder under Thornwatch
h.level(1, (0, 53, 73))
h.level(2, (0, 5, 66), (6, 12, 65), (13, 19, 64), (20, 27, 65), (28, 33, 66), (34, 42, 65), (43, 48, 64), (49, 53, 65))
h.level(3, (0, 6, 53), (7, 21, 53), (22, 38, 30), (39, 40, 30), (41, 46, 49), (47, 53, 50))
h.level(4, (0, 5, 52), (6, 20, 52), (21, 30, 26), (31, 41, 27), (42, 47, 48), (48, 53, 49))
h.level(5, (0, 4, 51), (5, 19, 51), (20, 27, 22), (28, 42, 23), (43, 48, 46), (49, 53, 47))
for lv, x1, y0, y1 in ((5, 21, 22, 27), (4, 22, 22, 28), (3, 23, 22, 29), (5, 20, 42, 51), (4, 21, 41, 52), (3, 22, 40, 53)): h.raise_(lv, B(0, y0, x1, y1))      # the side of the spur goes in and out
h.raise_(4, B(20, 22, 23, 33)); h.raise_(4, B(20, 33, 24, 38)); h.raise_(3, B(20, 22, 24, 32)); h.raise_(3, B(20, 32, 25, 39))          # a path along the side of it, half way up, out over the pass
h.level(6, (0, 4, 19), (5, 9, 17), (10, 19, 14), (20, 30, 12), (31, 43, 13), (44, 49, 40), (50, 53, 42))
h.level(7, (0, 3, 17), (4, 8, 15), (9, 16, 12), (17, 19, 5), (39, 44, 8), (45, 50, 30), (51, 53, 34))
h.level(8, (0, 2, 14), (3, 7, 13), (8, 15, 9), (16, 17, 3), (40, 45, 4), (46, 53, 20)); h.level(9, (0, 6, 9), (7, 13, 6), (42, 47, 1), (48, 53, 12))
X = np.arange(54)[None, :]; h.rocky = np.isin(h.ht, (7, 8)) | np.isin(h.ht, (3, 4)) | (h.ht >= 3) & (h.ht < 9) & (X >= 37)
h.wet |= B(34, 0, 36, 13) | B(34, 14, 37, 16) | B(35, 16, 38, 20) | B(35, 20, 37, 31) | B(34, 31, 38, 34) | B(34, 34, 36, 44) | B(33, 43, 36, 47) | B(33, 47, 35, 56) | B(33, 55, 37, 60) | B(35, 60, 37, 73)
h.flight(11, 51, 2, 3, 'stone'); h.flight(31, 30, 2, 1, 'stone'); h.flight(25, 26, 2, 1, 'stone'); h.flight(31, 23, 2, 1, 'stone'); h.flight(24, 12, 2, 1, 'stone')
# ------------------------------ the road, two wide.  It goes under the fort, through the pass and up the switchbacks; the other way climbs to the gate
h.road(DIRT, B(0, 58, 9, 59) | B(8, 57, 21, 58) | B(20, 56, 27, 57) | B(26, 52, 27, 57) | B(26, 51, 31, 52) | B(30, 46, 31, 52) | B(25, 45, 31, 46) | B(25, 40, 26, 46) | B(25, 39, 31, 40) | B(30, 32, 31, 40) | B(31, 31, 32, 33) | B(26, 56, 32, 57) | B(38, 56, 42, 57) | B(11, 54, 12, 57)
       | B(31, 17, 32, 22) | B(24, 17, 32, 18) | B(24, 13, 25, 18) | B(24, 0, 25, 11) | B(12, 18, 25, 19) | B(12, 18, 13, 23))
h.pier(33, 37, 56)
# ------------------------------ three lines across the pass, each shut at a different end
def pal(y, x0, x1):
    for x in range(x0, x1 + 1): h.tile('wr_pal_' + ('hb' if (x * 5 + y) % 7 == 3 else 'h'), (x, y))
pal(48, 23, 29); pal(42, 27, 33); pal(36, 26, 29)
# ------------------------------ Fort Emberthorn: a wall all round, a gate at each end
def curtain(y, x0, x1, n=2):
    for x in range(x0, x1 + 1):
        h.tile('cw_top', (x, y))
        for j in range(n): h.tile('cw_base' if j == n - 1 else 'cw_face', (x, y + 1 + j))
def side(x, y0, y1, k):
    for y in range(y0, y1 + 1): h.tile('cw_' + k, (x, y))
curtain(23, 6, 12); curtain(23, 14, 18); side(6, 24, 46, 'w'); side(18, 24, 46, 'e'); curtain(47, 16, 18); curtain(47, 6, 7)
h.put('gt_gate4', 7, 43)
G0 = K.STAMPS['gl_graves']['layers']
for n, c, r0 in (('gv_red', 3, 4), ('gv_grey', 5, 4)): K.STAMPS[n] = dict(w=1, h=2, layers=[[[L[r0 + j][c]] for j in range(2)] for L in G0], door=None)
h.put('wr_wartent', 8, 27); h.put('wr_tally', 14, 26); h.put('wr_firering', 11, 34); h.tile(4835, (10, 35), (13, 35)); h.put('wr_well', 16, 32); h.put('hb_washline', 8, 37)
h.road(('auto', 'Dirt', 'rejuvenation'), B(14, 37, 17, 39)); h.tilled |= B(14, 37, 17, 39)
for y in (37, 38, 39): row(6857, y, *((14, 15, 16, 17) if y != 38 else (14, 16)))
for x, n in ((14, 'gv_grey'), (16, 'gv_red')): h.put(n, x, 29)
h.put('pf_beacon', 17, 42); h.put('fw_smoke_a', 17, 40)
h.road(ASH, h.poly([(27, 60), (32, 60), (33, 62), (32, 64), (27, 64), (26, 62)])); ts(r, (28, 61)); h.tile('wr_ember0', (31, 61)); h.tile('wr_ember1', (27, 63)); h.put('wr_ban_ash_t', 11, 21); h.mouth(15, 14); h.put('pf_signpost', 9, 55); h.put('pf_signpost', 27, 9); h.put('pf_signpost', 24, 54)
h.put('wr_tower_wreck', 23, 50); h.tile('wr_stakes', (24, 49), (28, 43), (31, 43), (27, 37))
# the camp over the water, under the rock
h.put('wr_tent_r', 41, 51); h.put('wr_tent_b', 45, 51); h.put('sh_campfire', 42, 55); h.put('wr_sacks', 40, 54); h.put('hb_barrel', 47, 54)
# long grass, off the road
h.grass(B(23, 44, 24, 47) | B(24, 46, 28, 47) | B(28, 40, 32, 41) & B(32, 38, 33, 41) | B(32, 38, 33, 41) | B(25, 37, 28, 38) | B(26, 31, 29, 34) | B(14, 16, 19, 17) | B(27, 14, 30, 16) | B(28, 19, 30, 21) | B(22, 60, 25, 63))
# ------------------------------ woods.  The red ones burn, and only stand where the line was
h.wood([(-3, 20), (5, 20), (5, 50), (-3, 50)], [r, r, pr], 3, 2, at=(-1, 20)); ts(pr, (4, 22), (4, 27), (4, 33), (4, 40)); ts(r, (3, 30), (3, 44))
ts(r, (39, 46)); ts(pr, (27, 33), (39, 34), (39, 40), (23, 44)); ts('nt_deadtree', (38, 43), (38, 37))
h.wood([(-3, 61), (22, 61), (22, 64), (33, 65), (33, 77), (-3, 77)], [bl, bl, pb, pu], 3, 2, at=(-1, 61)); h.wood([(38, 61), (57, 60), (57, 77), (38, 77)], [dg, dg, 'nt_dpine_sh'], 3, 2, at=(38, 61)); h.wood([(48, 51), (57, 51), (57, 60), (48, 60)], [dg, 'nt_dpine_sh'], 3, 2, at=(48, 51))
h.wood([(17, -3), (23, -3), (23, 9), (20, 10), (17, 4)], [fir], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(27, -3), (34, -3), (34, 11), (30, 11), (29, 6), (27, 5)], [fir], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(-3, -3), (6, -3), (12, 3), (0, 7), (-3, 7)], [fir], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(43, -3), (57, -3), (57, 9), (47, 0)], [fir], 2, 2, at=(0, -1), lean=(0, 1))
ts(fir, (7, 19), (9, 20), (20, 15), (33, 15), (33, 18))
for x, y in ((10, 9), (4, 14), (42, 11), (46, 19), (40, 25), (24, 24), (28, 28), (41, 21), (44, 34), (50, 38), (48, 27), (47, 28)): h.tile(10550 if (x + y) % 2 else 10551, (x, y))
for s_, x, y, f in (('trainer_ASHKAAR_SOLDIER_M', 16, 56, 2), ('trainer_ISENMAR_SOLDIER_M', 26, 41, 4), ('trainer_ASHKAAR_SOLDIER_F', 13, 21, 2), ('trainer_ASHKAAR_SOLDIER_M', 24, 9, 2), ('trainer_ASHKAAR_SOLDIER_F', 42, 57, 6), ('trainer_ISENMAR_SOLDIER_M', 44, 58, 6), ('Followers/GOOMY', 46, 58, 4), ('trainer_THORNWATCH', 15, 41, 2), ('Object ball', 31, 63, 2), ('Object ball', 22, 36, 2), ('Object ball', 13, 16, 2)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], 1), h.bad, h.deep)
