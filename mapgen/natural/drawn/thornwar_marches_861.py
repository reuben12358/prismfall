import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""The Thornwar Marches, drawn from why each thing is there (design/MAP_STUDY.md, the first section).
The river leaves one way north and Fort Emberthorn stands over it.  Three barricades cross the pass, each open at the other end from the last, so the
road winds under the tower.  Two ways up: the pass (long grass, and the Outrider in the gap at (25, 42)) or the stair through the fort (the sergeant,
then the Patrol at the back gate, (16, 27)); you can't miss both.  Trees burn where the front was and nowhere else, but for one that caught in the
blue wood.  The deserters are across the water, where the fort can't see.  The Full Restore is in sight of the road and only reached
down the hole in the fort's wall."""
h = Hand(51, 77, 62, 'sh3', 7)
DIRT = ('auto', 'DirtDark', 'rejuvenation'); ASH = ('patch', 'S_floorpatch_'); B = h.box
r, pr, bl, pb, pu, dg, fir, dead, s0, s1 = 'nt_tree_red', 'nt_pine_red', 'nt_tree_blue', 'nt_pine_blue', 'nt_tree_purp', 'nt_dark_sh', 'nt_pine_a', 'x_dead_char', 'sp:snow0', 'sp:snow1'
def ts(n, *at): h.trees(n, *at)
def row(t, y, *xs):
    for x in xs: h.tile(t, (x, y))
# ---------------------------------------- the land: a rock with a fort on it, a river, and the only way north between the two
h.ht[B(0, 0, 50, 28)] = 1; h.ht[B(0, 29, 20, 53)] = 1; h.ht[B(21, 36, 21, 47)] = 1; h.ht[B(38, 29, 50, 31)] = 1; h.ht[B(0, 54, 5, 56)] = 1
h.ht[B(0, 0, 50, 15)] = 2; h.ht[B(0, 16, 7, 20)] = 2; h.ht[B(37, 16, 50, 18)] = 2; h.ht[B(17, 15, 21, 15)] = 1; h.ht[B(41, 19, 50, 21)] = 2
h.fall(31, 15, 4, 4); h.fall(31, 28, 4, 4)
h.wet |= B(31, 0, 34, 14) | B(30, 18, 35, 20) | h.line([(33, 19), (34.6, 24), (33, 28)], 4) | B(31, 26, 34, 27) | B(30, 31, 35, 33) | h.line([(33, 32), (34, 38), (32.6, 43), (33.6, 49), (35, 54), (34.2, 61), (31.4, 67), (31, 80)], [4, 4.2, 5, 4, 4, 4, 5, 5])
h.steps(22, 15, 3, 3); h.steps(24, 28, 3, 3); h.steps(9, 53, 3, 3)
h.cuts.append((15, 53, 3, 3)); h.ledge(15, 17, 53); h.ledge(15, 17, 55); h.ledge(13, 19, 59)
# ---------------------------------------- the ways: the road under the fort, the one up through it, and the one to the camp
h.road(DIRT, h.line([(23.5, -1), (23.5, 14)], 3) | h.line([(23.5, 18), (23.5, 21), (25.5, 24), (25.5, 28)], 3) | h.line([(25.5, 31), (25.8, 33), (28.6, 36), (28.4, 39), (24.6, 41), (24.2, 45), (28.2, 47), (28.4, 51), (26, 56.5), (20, 62.5), (11, 63.4), (-1, 63)], 3)
       | h.line([(23, 61), (28, 61.5), (32, 61.5)], 2.4) | h.line([(37, 61.5), (40, 61.5)], 2.4) | h.line([(10.5, 57), (10.5, 62)], 2.6) | h.line([(14.5, 30), (14.5, 26), (18, 22.5), (23, 20.5)], 2.2))
h.bridge(31, 60, 37, 62, 'h')
# ---------------------------------------- built to stop people: three lines across the pass, each open at the other end
def pal(y, x0, x1):
    for x in range(x0, x1 + 1): h.tile('wr_pal_' + ('hb' if (x * 5 + y) % 7 == 3 else 'h'), (x, y))
pal(49, 21, 26); pal(43, 26, 30); pal(37, 22, 26)
h.tile('wr_stakes', (22, 50), (24, 50), (28, 44), (30, 44), (23, 38), (25, 38))
h.put('wr_tower_wreck', 21, 51)
for y in (56, 57, 58, 59): h.tile('wr_pal_v', (12, y), (20, y))                      # and one round the hole in the wall
# where nobody has walked for three hundred years the grass is up to the waist
h.grass(h.poly([(21, 44), (23, 44), (24, 46), (27, 48), (27, 49), (21, 49)]) | h.poly([(26, 39.5), (28, 40.5), (31, 40), (31, 43), (26, 43)]) | h.poly([(21, 32), (24, 32), (26, 35), (26, 37), (22, 37)]) | h.poly([(23, 65), (29, 63.6), (29, 68), (25, 69), (22, 67.5)]))
# ---------------------------------------- Fort Emberthorn: three generations have lived in it
def wall(y, x0, x1, but=()):
    for x in range(x0, x1 + 1):
        if x not in but: h.tile('nr_wall_' + ('w' if x == x0 or x - 1 in but else 'e' if x == x1 or x + 1 in but else 'm'), (x, y))
wall(31, 7, 19, (13, 14, 15)); wall(52, 7, 19, (9, 10, 11, 15, 16, 17))
for y in (*range(32, 40), *range(42, 46)): h.tile('nr_wall_v', (19, y))
h.put('gt_tower', 18, 46); h.put('nr_ruin', 17, 39)
G0 = K.STAMPS['gl_graves']['layers']
for n, c, r0 in (('gv_red', 3, 4), ('gv_grey', 5, 4)): K.STAMPS[n] = dict(w=1, h=2, layers=[[[L[r0 + j][c]] for j in range(2)] for L in G0], door=None)
# a tent to sleep in, a well, a row of beans, the washing; a mark on the board for every day; and the ones who stood the watch before him
h.put('wr_wartent', 8, 33); h.put('wr_tally', 15, 33); h.put('wr_firering', 11, 39); h.tile(4835, (10, 40), (13, 40)); h.put('wr_well', 16, 41); h.put('hb_washline', 8, 42)
h.road(('auto', 'Dirt', 'rejuvenation'), B(8, 46, 12, 48)); h.tilled |= B(8, 46, 12, 48)
for y in (46, 47, 48): row(6857, y, *((8, 9, 10, 11, 12) if y != 47 else (8, 10, 12)))
for x, n in ((14, 'gv_grey'), (16, 'gv_red'), (18, 'gv_grey')): h.put(n, x, 36)
# the watch-fire, where the whole road can see it
h.put('pf_beacon', 13, 48); h.put('fw_smoke_a', 13, 46); h.put('fw_smoke_w', 13, 44)
h.put('wr_ban_ash_t', 12, 29); h.put('wr_ban_ise_t', 16, 29) if 0 else None
# ---------------------------------------- the camp nobody in the fort can see: two armies, one pot
h.put('wr_tent_r', 40, 56); h.put('wr_tent_b', 44, 56); h.put('sh_campfire', 41, 60); h.put('wr_sacks', 39, 59); h.put('hb_barrel', 46, 59)
h.put('pf_signpost', 8, 60); h.put('pf_signpost', 26, 8); h.put('pf_signpost', 27, 53)
# ---------------------------------------- the last gate
pal(12, 15, 22); pal(12, 24, 30)
# ash lies where they burn
for q in ([(-3, 21), (7, 22), (8, 28), (6, 34), (6, 44), (6.6, 52), (-3, 53)], [(37, 33), (53, 32), (53, 54), (39, 54), (37, 50), (35.6, 43), (37, 38)], [(21, 49.6), (27, 50), (27, 53), (24, 54), (21, 54)]): h.road(ASH, h.poly(q))
# ---------------------------------------- a way through the blue wood, to the one tree in it that caught
h.road(ASH, h.poly([(14, 69), (18, 69), (19, 71), (18, 73), (14.6, 73), (13, 71)])); h.trees(r, (15, 70)); h.tile('wr_ember0', (14, 72)); h.tile('wr_ember1', (18, 71))
# ---------------------------------------- the ridge: the root-choked hole in the bank, past the long grass
h.put('nt_cave_sh', 9, 15); h.trees(fir, (13, 16), (16, 17), (7, 19)); h.trees(r, (8, 25), (10, 27)); h.trees(pr, (10, 23)); h.trees('nt_deadtree', (18, 25)); ts(r, (17, 28), (20, 27)); ts(pr, (20, 24)); h.trees(pr, (10, 29)); h.put('nt_boulder', 18, 17); h.tile('nt_rocks_s2', (12, 18), (29, 18)); h.tile('nt_rocks_s0', (8, 18), (28, 26))
h.grass(h.poly([(10, 20), (14, 19.6), (15, 22), (13, 25), (11, 24)]) | h.poly([(28, 23), (30, 22.6), (31, 25), (30, 27), (28, 27)]))
# ---------------------------------------- trees.  Red ones burn, and only stand where the line was: round the rock and across the water from it
h.wood([(-3, 60), (5, 59), (7, 57), (7, 60), (-3, 61)], [bl, pb], 3, 2, at=(-1, 57)); h.wood([(-3, 66), (11.6, 66), (11.6, 80), (-3, 80)], [bl, bl, pb, pu], 3, 2, at=(-1, 66)); h.wood([(20, 68), (22, 68), (24, 70), (28, 71), (28, 80), (20, 80)], [bl, bl, pb, pu], 3, 2, at=(1, 66)); h.wood([(11, 74), (21, 74), (21, 80), (11, 80)], [bl, bl, pb], 3, 2, at=(-1, 74)); ts(pb, (12, 67), (19, 66)); ts(bl, (18, 68)); ts(pu, (11, 70))
h.wood([(-3, 21), (6, 22), (7, 28), (3, 34), (3, 44), (4, 52), (-3, 53)], [r, r, pr], 3, 2, at=(-1, 21))
h.wood([(38, 33), (53, 32), (53, 53), (39, 53), (37, 48), (36, 42), (38, 38)], [r, r, pr, dead], 3, 2, at=(37, 33))
h.wood([(38, 68), (46, 66), (48, 62), (48, 55), (53, 53), (53, 80), (34, 80), (35, 70)], [dg, dg, 'nt_dpine_sh'], 3, 2, at=(37, 53))
h.wood([(-3, -3), (20, -3), (19, 6), (15, 11), (14, 13), (-3, 14)], [fir], 2, 2, at=(0, -1), lean=(0, 1)); ts(s0, (19, 1), (36, 3), (19, 7)); h.wood([(36, -3), (53, -3), (53, 14), (38, 13), (37, 6)], [fir], 2, 2, at=(0, -1), lean=(0, 1)); h.wood([(42, 23), (53, 23), (53, 28), (40, 27)], [fir], 2, 2, at=(0, 22), lean=(0, 1))
ts(pr, (6, 22), (6, 26), (5, 30), (5, 36), (6, 41), (5, 47), (6, 51)); ts(r, (4, 24), (4, 28), (4, 32), (4, 34), (4, 38), (4, 40), (4, 43), (4, 45), (4, 49), (7, 29))
for s_, x, y, f in (('trainer_ASHKAAR_SOLDIER_M', 20, 60, 2), ('trainer_ISENMAR_SOLDIER_M', 25, 42, 4), ('trainer_ASHKAAR_SOLDIER_F', 16, 27, 4), ('trainer_ASHKAAR_SOLDIER_M', 23, 10, 2), ('trainer_ASHKAAR_SOLDIER_F', 40, 62, 6), ('Object ball', 16, 57, 2), ('Object ball', 17, 72, 2), ('Object ball', 9, 21, 2), ('trainer_THORNWATCH', 11, 50, 2), ('Followers/GOOMY', 43, 64, 2), ('trainer_ISENMAR_SOLDIER_M', 41, 63, 6)): h.who(s_, x, y, f)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
