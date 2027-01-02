"""The Dreaming Quarter (768).
ONE SENTENCE   Everybody who lived on this street is asleep, and their rooms have got out.
THE BIG THING  The rooms.  There aren't any walls: there's a carpet, a fire that's lit, a window with its curtains drawn standing up by itself, and somebody's chair.  Six of them, on both sides of a street with the lamps on,
               at the bottom of a canyon you come down into out of the daylight.
WHO            On the rim they're awake, and won't come down.  Down here they're asleep in the good chairs, and the ones who aren't are eating.
SMALL PLACES   1. the wedding, with all the chairs out   2. the cave-in, which has got as far as the square   3. a railway that goes round   4. the hollow with the moon in it
BUILT OF       On the rim, the company's green tin: a shed over the lift and a lamp hut by it, the same pair as stands at the Cragholm end, because it came up the hill in the same eleven pieces.  Down below there isn't
               a wall standing.  Everybody's house is gone and everybody's furniture isn't.
0 the hollow, 2 the street, 6 the rim and the mine's shelf, 10 the crags over them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 68, 52
HT = dict(zip('0123456789ABCDEF', range(16)))
z = Canvas(W, H, 'A'); Z = z.area
# ------------------------------------------------ the shelf the mine opens on
Z('6', (3, 12), (9, 11), (16, 11), (21, 9), (23, 13), (23, 21), (17, 22), (3, 22))
# ------------------------------------------------ the rim, round by the north and down the east side as far as the trail to Cragholm
Z('6', (26, 9), (28, 5), (43, 5), (48, 8), (55, 9), (60, 12), (61, 20), (63, 24), (69, 24), (69, 31), (64, 32), (63, 37), (55, 37), (53, 31), (53, 24), (48, 22), (26, 22))
# ------------------------------------------------ the street, at the bottom of it
Z('2', (23, 11), (26, 12), (26, 22), (48, 22), (53, 25), (53, 32), (55, 37), (63, 37), (65, 40), (64, 47), (58, 50), (44, 49), (39, 51), (27, 51), (22, 47), (17, 45), (17, 41), (8, 42), (6, 36), (4, 31), (6, 24), (10, 22), (17, 22), (23, 21))
# ------------------------------------------------ the hollow with the moon in it
Z('0', (5, 42), (17, 42), (17, 46), (15, 50), (8, 51), (3, 49), (2, 45))
d = Canvas(W, H, '.'); A = d.area; R = d.run
# ---- the rim's own earth: it's day up there
A('=', (4, 13), (9, 12), (16, 12), (22, 10), (22, 17), (4, 17)); A('=', (27, 9), (29, 7), (43, 7), (48, 10), (55, 11), (59, 14), (59, 21), (62, 25), (68, 24), (68, 31), (62, 32), (57, 32), (56, 24), (50, 18), (27, 18))
# ---- the street, the square, and the way in from the south
R('_', 3, (8, 27), (17, 27.5), (27, 27.5)); A('_', (27, 22), (33, 22), (38, 24), (44, 25), (45, 30), (44, 35), (39, 37), (29, 37), (27, 33)); R('_', 3, (44, 28), (50, 29.5), (52.5, 34), (53, 38.5), (59, 38.5)); R('_', 3, (33.5, 36), (32.5, 40), (31, 44)); A('_', (29, 44), (38, 44), (38, 48), (30, 48))
# ---- long grass, where nobody's cut it
A('v', (20, 38), (23, 39), (28, 38), (28, 40), (25, 41), (27, 44), (24, 47), (22, 44), (20, 43)); A('v', (39, 40), (42, 38), (45, 40), (43, 42), (44, 45), (41, 48), (40, 44)); A('v', (60, 41), (63, 40), (63, 44), (60, 48), (58, 46), (61, 44)); A('v', (6, 33), (9, 34), (8, 36), (11, 38), (7, 39))
# ---- the pool
A('~', (8, 46), (12, 45.5), (13.5, 47), (11, 49), (8, 48.5))
# ---- what grows: nothing much on the crags, in the sun; and night trees at the bottom, where there isn't any
A('=', (-1, -1), (69, -1), (69, 24), (62, 24), (59, 13), (54, 9), (48, 9), (43, 5), (28, 5), (26, 9), (20, 11), (3, 12), (-1, 12)); A('=', (26, 5), (50, 5), (62, 13), (64, 25), (69, 25), (69, 34), (55, 33), (54, 22), (26, 18))
# ---- the old road along the rim, from the stair to the lift and round to the trail
R('_', 2, (29, 17), (43, 16.5), (51, 16), (59, 18), (60, 23), (59.5, 32)); R('_', 3, (58, 27.5), (69, 27.5))
A('#', (18, 48), (29, 49), (39, 49), (45, 46), (50, 50), (60, 49), (66, 44), (69, 44), (69, 53), (18, 53)); A('#', (-1, 12), (1, 14), (1, 52), (-1, 52)); A('#', (17, 38), (19, 37), (20, 46), (18, 46))
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(W, H, 60, rock('rust'), "0-51| 0", d.text(), KEY, wood=['x_pine_night', 'x_tree_night'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'slate'), ('patch', 'E_floorpatch_')], steps='rust', shade='n', hedge='night', ground=G4)
h.ht[:] = np.vectorize(HT.get)(z.g); h.settle(); h.ht[31:34, 64:] = 6; h.ht[37, 3] = 4; h.ht[50, 21] = 4                                       # three ledges a cat couldn't stand on
h.flight(28, 18, 4, 4, 'rust'); h.flight(13, 18, 4, 4, 'rust'); h.flight(57, 33, 4, 4, 'rust'); h.flight(9, 40, 3, 2, 'rust')
F = [4939, 4941, 5639]
def rug(c, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.put('mn_rug%s_%s' % (c, ((('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or ('c' if (x + y) % 2 else 'c2'))), x, y)
def hedge(*cells):
    for x, y in cells: h.tile(h.hedge[1], (x, y))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ================================ up on the rim, where it's day
h.put('dp71', 41, 10); h.house('dv3', 48, 14)                                                            # the lift, in its tin, with somebody still minding it; and the lamp hut
P(('pf_signpost', 65, 24), ('cv_lamp_on', 35, 15), ('hb_boxes2', 40, 12), ('hb_barrel', 40, 14), ('wr_sacks', 51, 14), ('hb_crates4', 51, 11), ('cv_cart', 37, 12), ('x_boulder_rust', 57, 13), ('nt_log', 60, 20), ('cv_lamp_on', 56, 31), ('cv_lamp_on', 61, 31), ('cv_lamp_on', 27, 16), ('cv_lamp_on', 32, 17))
h.tree('x_tree_rust', 53, 13); h.tree('x_pine_rust', 65, 30); h.tree('x_tree_rust', 34, 11); h.tree('x_pine_rust', 30, 10); h.tree('x_tree_rust', 6, 2); h.tree('x_pine_rust', 14, 1); h.tree('x_tree_rust', 59, 3); h.tree('x_pine_rust', 65, 9); h.tree('x_tree_rust', 64, 16); h.tree('x_pine_rust', 21, 2)
# ================================ the mine: the last shift's things are where the last shift put them
P(('pf_minemouth', 13, 8), ('cv_cart', 16, 12), ('cv_tools', 11, 12), ('hb_boxes', 9, 12), ('pf_lantern', 17, 10), ('wr_firering', 8, 15), ('pf_logbench', 6, 14), ('hb_keg', 10, 15), ('x_boulder_rust', 4, 13))
for y in (11, 12): h.put('cv_rail_v', 15, y)
P(('cv_rail_v', 15, 13), ('cv_rail_end', 15, 14))
# ================================ the street.  The parlour
rug('R', 7, 23, 11, 25); P(('mn_fire_lit', 8, 21), ('mn_clock', 11, 21), ('mn_chair_right', 7, 24), ('mn_chair_left', 11, 24), ('mn_tea', 10, 23))
# ---- the reading room
rug('B', 18, 23, 22, 25); P(('mn_books2', 18, 21), ('mn_books2', 20, 21), ('mn_globe', 22, 22), ('mn_chair_up', 20, 25), ('mn_sideboard', 18, 25))
# ---- the nursery
rug('G', 12, 31, 17, 33); P(('mn_window', 13, 29), ('mn_window', 16, 29), ('mn_rocking', 13, 32), ('mn_trunk_open', 17, 31), ('mn_hatboxes', 12, 33))
# ---- the hound's.  This one's only ever been a doorstep since
h.put('mn_mat', 23, 30); P(('nr_wall_w', 20, 31), ('nr_wall_m', 21, 31), ('nr_wall_m', 22, 31), ('nr_wall_e', 25, 31), ('nr_wall_v', 20, 32), ('nr_wall_v', 20, 33), ('nr_wall_v', 25, 32), ('nr_wall_v', 25, 34), ('nr_wall_w', 20, 35), ('nr_wall_m', 21, 35), ('nr_wall_m', 23, 35), ('nr_wall_e', 25, 35), ('mn_coat', 22, 32), ('mn_chairR_up', 23, 34), ('mn_deadplant', 21, 34))
# ---- the dining room, laid for six
for y in (24, 25):
    for x, k in ((46, 'w'), (47, ''), (48, ''), (49, 'e')): h.put('mn_dt_' + (('n' if y == 24 else 's') + k), x, y)
for x in (46, 47, 49): h.put('mn_dt_plate', x, 24); h.put('mn_dch_down', x, 23)
for x in (46, 48, 49): h.put('mn_dt_plate', x, 25); h.put('mn_dch_up', x, 26)
P(('mn_dt_cand', 48, 24), ('mn_china', 47, 21))
# ---- the music room
rug('R', 45, 35, 49, 37); P(('mn_piano', 45, 33), ('mn_gramophone', 49, 34), ('mn_sofa_up', 46, 37), ('mn_window', 48, 33))
# ================================ the wedding: a carpet, the window out of a chapel, lanterns, and every chair they had
rug('R', 32, 29, 34, 36); h.put('mn_oculus', 32, 27)
for x in (29, 30, 36, 37):
    for y in (33, 34, 35): h.put('mn_dch_up', x, y)
P(('dl_post', 30, 28), ('dl_post', 36, 28), ('mn_dt_cand', 31, 29), ('mn_dt_cand', 35, 29), ('mn_petals', 33, 32), ('mn_petals', 32, 34), ('mn_petals', 34, 35), ('mn_orchid', 29, 31), ('mn_orchid', 38, 33))
for x in (31, 34, 35): h.put('pf_lstring%d' % (x % 2), x, 28)
h.tree('nt_tree_pink', 28, 38); h.tree('nt_tree_pink', 37, 39)
# ================================ the cave-in: it's come up through the paving as far as he remembers
P(('x_boulder_rust', 40, 28), ('x_boulder_rust', 43, 29), ('nt_log', 40, 31), ('x_boulder_rust', 43, 33), ('cv_cart', 42, 35), ('cv_tools', 40, 34), ('cv_rail_v', 42, 33), ('cv_rail_v', 42, 34))
# ================================ the plaque, the lamps, and the way you come in from Yesterday's Road
h.put('hb_banner', 30, 22)
P(('pf_wlamp', 12, 24), ('pf_wlamp', 26, 24), ('pf_wlamp', 19, 28), ('pf_wlamp', 10, 28), ('pf_wlamp', 45, 24), ('pf_wlamp', 51, 27), ('pf_wlamp', 29, 40), ('pf_wlamp', 56, 36), ('lm_core', 34, 40), ('cr_purple_c', 37, 43), ('cr_purple_c', 33, 43))
# ---- the hammock's props
P(('dl_post', 7, 31), ('dl_post', 9, 31), ('cv_lamp_on', 10, 31))
# ---- the end of the gully: a clock, going
P(('mn_clock', 24, 12), ('mn_chair_up', 24, 15), ('mn_deadplant', 25, 13))
# ================================ the railway that goes round
for x in (49, 50, 51, 52, 53, 54, 55): h.put('cv_rail_h', x, 40); h.put('cv_rail_h', x, 46)
for y in (41, 42, 43, 44, 45): h.put('cv_rail_v', 48, y); h.put('cv_rail_v', 56, y)
P(('cv_rail_se', 48, 40), ('cv_rail_sw', 56, 40), ('cv_rail_ne', 48, 46), ('cv_rail_nw', 56, 46), ('cv_rail_end', 52, 43), ('mn_bench', 50, 42), ('pf_wlamp', 54, 42)); h.tree('nt_tree_purp', 51, 44)
# ================================ the hollow
P(('cr_clear_c', 14, 45), ('cr_clear_e', 4, 48), ('cr_blue_c', 13, 49), ('cv_shaft', 9, 45), ('cv_shaft', 11, 44)); h.tree('x_tree_glass', 14, 48); h.tree('x_pine_glass', 3, 44)
h.tile(F[2], (6, 44), (7, 49), (12, 44), (13, 45), (6, 48), (12, 50), (7, 45))
# ================================ the dark between
h.tree('x_tree_night', 4, 28); h.tree('x_pine_night', 5, 36); h.tree('x_tree_night', 14, 38); h.tree('x_pine_night', 26, 40); h.tree('x_tree_night', 45, 41); h.tree('x_pine_night', 63, 38); h.tree('x_tree_night', 54, 49); h.tree('x_pine_night', 9, 34)
hedge((10, 37), (11, 39), (18, 36), (19, 37), (17, 34), (5, 25), (6, 26), (5, 33), (27, 38), (45, 38), (44, 47), (58, 41), (59, 44), (62, 39), (25, 17), (24, 19), (26, 20), (45, 22), (52, 24))
P(('mn_shards', 16, 37), ('mn_shards', 28, 46), ('mn_shards', 46, 45), ('mn_shards', 25, 20), ('x_boulder_rust', 12, 36), ('x_boulder_rust', 61, 47), ('x_boulder_rust', 2, 34))
L = h.life
# ---- on the rim, awake
L('YAMPER', 33, 17, face='down', why='at the top of the stair; will not come down it'); L('ROCKRUFF', 30, 14, face='down', why='saw somebody it knew go down, last week'); L('MACHOKE', 42, 16, face='down', why='minds the lift for whoever is minding the lift')
L('LAIRON', 54, 15, 'grazes', why='eats what is left of the lift chain'); L('SANDSHREW', 63, 27, 'bolts', face='left', why='has a hole by the trail'); L('CARKOL', 14, 15, 'sleeps', why='went to sleep on the last shift, still lit')
L('HYPNO', 18, 14, face='down', why='has lost something here, and goes round and round the same patch')
# ---- in the good chairs, asleep
L('GROWLITHE', 9, 24, 'sleeps', face='up', why='in front of the parlour fire, which has not gone out in ten years'); L('SLOWKING', 21, 24, 'sleeps', face='left', why='in the reading room, on the same page')
L('SKITTY', 15, 32, 'sleeps', why='in the nursery'); L('SNUBBULL', 14, 33, 'sleeps', why='in the nursery, on the side it always slept'); L('MUNCHLAX', 50, 25, 'sleeps', face='left', why='at the head of the table; nobody came, so it ate')
L('JIGGLYPUFF', 47, 36, 'sleeps', face='up', why='sent itself off, finally'); L('SLAKOTH', 8, 25, 'sleeps', face='up', why='in the parlour, a bit further from the fire'); L('BELLOSSOM', 38, 35, 'sleeps', why='waiting for the dancing')
# ---- and what's eating
L('MUNNA', 10, 26, 'flies', [(17, 30), (10, 26)], why='between the parlour and the nursery; it does not need to get up'); L('MUNNA', 45, 34, 'flies', [(50, 27), (45, 34)], why='the same, on the other side'); L('MUSHARNA', 28, 30, 'flies', [(37, 36), (28, 30)], why='over the wedding, which it has had every night since')
L('DROWZEE', 19, 33, face='right', why='outside the one house nobody dreams in, puzzled')
# ---- the railway
L('ROLYCOLY', 50, 40, 'walks', [(56, 40), (56, 46), (48, 46), (48, 40)], why='dreams it is a train, and is one')
# ---- the grass and the hollow
L('PHANTUMP', 25, 43, 'flies', [(22, 39), (28, 39), (25, 43)], why='looking for the one who sings')
L('CLEFAIRY', 6, 47, face='right', why='round the pool, in step'); L('CLEFAIRY', 10, 44, face='down', why='round the pool, in step'); L('CLEFFA', 10, 50, face='up', why='round the pool, a step behind')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
