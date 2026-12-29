"""The Gloamwood Verge (841).  The idea: it gets later as you walk.  The river and the road come out of the ground together at the west end and go down through the wood side by side; the
trees go from green to blue to violet, and the long grass with them.  The Thornguard hold the one step down.  0 below the step, 4 above.
Whoever you meet goes by the hour of the place they're in: at the west end it's still the day's lot, washing and stealing; past the step they're finishing work; at the east end the ones who only come out in the dark.
Small places: the lantern-keeper's camp by the river; the wagon that can't go down the step, and the crane that lowers what was in it; the shrine that's sinking into the violets; the woodcutter's yard, with
the wood watching him; the sundial's ring with one hour missing; the grave at the dark end, and the dog that won't leave it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 84, '#')
# ---- the ground, cut out of the wood.  Above the step: the way in, the bend, and three pockets off it
d.area('.', (0, 20), (9, 20), (15, 18), (25, 18), (31, 21), (38, 20), (47, 22), (55, 21), (59, 24), (59, 34), (54, 36), (45, 36), (42, 41), (38, 43), (28, 43), (26, 39), (24, 36), (14, 36), (9, 31), (0, 30))
d.area('.', (15, 8), (20, 6), (25, 8), (25, 13), (22, 19), (16, 19), (17, 14), (14, 12))                      # the border stone's
d.area('.', (47, 0), (61, 0), (61, 5), (58, 8), (59, 14), (55, 17), (56, 22), (51, 22), (52, 16), (50, 13), (50, 7), (47, 4))                                              # the knight's barrow, and the graves up behind it
# ---- below it: the landing, the pond's hollow, the long way east, and the sundial's glade over the river
d.area('.', (28, 46), (40, 46), (47, 47), (58, 46), (63, 50), (64, 58), (72, 60), (72, 71), (70, 76), (57, 77), (54, 72), (46, 72), (41, 66), (35, 65), (30, 58), (29, 52))
d.area('.', (12, 62), (20, 59), (28, 58), (31, 63), (30, 70), (23, 74), (14, 73), (11, 67))
# ---- the river: out of the hill with the road, over the step, down past the glade and off the south edge
d.run('~', 4, (-3, 33), (8, 33), (13, 36), (19, 38), (21, 43), (21, 50), (24, 55), (29, 59), (32, 66), (38, 71), (43, 77), (44, 87))
d.area('~', (9, 32), (17, 32), (21, 35), (23, 39), (22, 43), (17, 43), (13, 39), (8, 37))                      # it's in no hurry before the step
d.area('.', (13, 32), (17, 32), (18, 34), (17, 36), (14, 36), (12, 34))                                      # a spit somebody could hide a thing on
d.area('~', (52, 53), (55, 51), (59, 51), (62, 54), (62, 57), (58, 59), (54, 60), (50, 62), (47, 61), (48, 57))          # the still pond
# ---- the road
d.run('_', 3, (-3, 25), (8, 25), (15, 23), (24, 23), (29, 26), (34, 28), (36, 33), (35, 43), off='~')
d.run('_', 3, (35, 46), (35, 52), (38, 57), (43, 61), (46, 67), (55, 67), (61, 65), (76, 65), off='~')
d.area('_', (32, 46), (38, 46), (38, 48), (37, 50), (37, 52), (34, 52), (33, 49), (32, 48))                   # everybody stops at the foot of the step
d.run('_', 2, (36, 27), (45, 25), (53, 23), (54, 12), off='~')                                               # and the one to the barrow, that only the Thornguard use
# ---- the wood comes back in wherever the ground's nobody's
d.area('#', (28, 49), (32, 49), (31, 53), (30, 55), (27, 52)); d.area('#', (34, 66), (41, 66), (46, 73), (44, 76), (37, 70)); d.area('#', (36, 20), (45, 21), (45, 23), (38, 24)); d.area('#', (28, 21), (31, 21), (34, 24), (31, 24))
d.area('#', (22, 71), (28, 68), (32, 70), (28, 76)); d.area('#', (8, 58), (15, 58), (14, 62), (11, 65), (11, 74), (8, 74)); d.area('#', (56, 73), (59, 72), (58, 76), (54, 76)); d.area('#', (55, 19), (60, 19), (60, 26), (57, 25)); d.area('#', (0, 19), (10, 19), (6, 21), (0, 21))
d.area('#', (20, 5), (25, 5), (25, 9), (22, 8))
# ---- long grass: it fills the corners the road leaves
d.area('"', (13, 27), (17, 26), (25, 26), (27, 29), (25, 31), (21, 33), (18, 31), (14, 30), (11, 29), on='.'); d.area('"', (8, 21), (13, 19), (16, 20), (15, 22), (9, 22), on='.'); d.area('"', (17, 13), (22, 12), (24, 14), (23, 17), (21, 21), (18, 20), (16, 18), on='.')
d.area('v', (53, 27), (57, 25), (60, 26), (60, 35), (54, 36), (46, 37), (41, 41), (38, 41), (38, 36), (42, 33), (45, 31), (47, 33), (50, 32), (52, 30), on='.'); d.area('v', (38, 31), (41, 29), (44, 29), (45, 32), (42, 34), (38, 36), on='.')
d.area('v', (25, 31), (28, 30), (30, 32), (27, 34), (27, 37), (24, 38), (23, 35), on='.')
d.area('v', (39, 46), (43, 46), (42, 50), (44, 52), (51, 52), (48, 55), (48, 58), (46, 60), (42, 57), (38, 52), on='.'); d.area('v', (31, 62), (35, 61), (36, 64), (40, 64), (43, 67), (38, 67), (33, 65), on='.'); d.area('v', (30, 53), (33, 52), (34, 56), (34, 59), (31, 57), on='.')
d.area('p', (57, 60), (63, 57), (66, 58), (72, 60), (72, 62), (61, 63), (55, 65), (51, 65), (50, 62), (54, 60), on='.')
d.area('p', (48, 69), (58, 69), (66, 68), (72, 68), (72, 70), (67, 70), (65, 73), (62, 73), (60, 71), (52, 72), on='.')
d.area('v', (21, 60), (26, 59), (27, 62), (24, 65), (22, 64), on='.'); d.area('v', (21, 71), (28, 65), (30, 69), (22, 74), on='.')
d.area('"', (47, 3), (50, 3), (52, 5), (50, 8), (46, 6), on='.'); d.area('v', (57, 3), (61, 3), (61, 5), (59, 7), (57, 6), on='.')
COVER = d.text()
KEY = dict(v='tg_violet', p='tg_pink')
h = Sketch(72, 84, 53, rock('slate'), "0-83| 0", COVER, KEY, wood=['nt_teal_a', 'nt_teal_b', 'nt_tree_blue'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:84, 0:72]; late = X + (Y - 40) * .35                                                  # how late it is, by where you're standing
for lo, hi, names in ((18, 34, ['nt_tree_blue', 'nt_tree_blue', 'nt_teal_a']), (34, 50, ['nt_tree_blue', 'nt_tree_blue', 'nt_tree_purp']), (50, 62, ['nt_tree_purp', 'nt_tree_blue', 'nt_tree_purp']), (62, 199, ['nt_tree_purp', 'nt_tree_purp', 'nt_blossom'])):
    m = h.wild & (late >= lo) & (late < hi); h.wild &= ~m; h.others.append((m, names))
# the step: four lines.  They come together at the falls and the gate, and part either side of them
edge(h, 4, (0, 44), (7, 42), (13, 43), (26, 42), (39, 41), (44, 38), (51, 37), (61, 34), (67, 31))
edge(h, 3, (0, 45), (7, 45), (12, 44), (27, 43), (39, 42), (45, 40), (52, 38), (62, 36), (69, 32))
edge(h, 2, (0, 50), (6, 48), (11, 45), (27, 44), (41, 43), (47, 42), (54, 42), (59, 40), (65, 37))
edge(h, 1, (0, 51), (7, 50), (13, 46), (28, 45), (42, 44), (49, 43), (56, 43), (61, 41), (66, 38))
h.settle(); h.flight(32, 42, 6, 4, 'slate')
h.planks(26, 59, 34, 61, 'pier')                                                                      # nobody crosses here that isn't going to look at the dial
for x in (16, 18, 20, 22): h.put('x_boulder_slate', x, 40)                                                # the river's stones, right across the head of the fall
F = [4939, 4941, 5639]
GRAVE = lambda x, y, a=672, b=680: (h.tile(a, (x, y)), h.tile(b, (x, y + 1)))
# ---- the lantern-keeper's camp: his back to the river, his spares stood by the tent, one barrel of oil and one of water
for n, x, y in (('wr_tent_w', 1, 27), ('wr_firering', 5, 29), ('nt_log', 6, 30), ('pf_lantern', 8, 28), ('pf_lantern', 9, 28), ('hb_barrel', 4, 27), ('hb_barrel2', 10, 29)): h.put(n, x, y)
# ---- the head of the step: wagons stop here.  What's in them goes down on a rope
for n, x, y in (('pf_wagon', 28, 34), ('hb_crane', 27, 37), ('hb_boxes2', 25, 38), ('wr_sacks', 31, 35), ('hb_crates4', 28, 47), ('wr_sacks', 31, 46), ('hb_barrel2', 30, 45), ('pf_signpost', 30, 38), ('fw_brazier', 31, 40), ('fw_brazier', 38, 40)): h.put(n, x, y)
# ---- the shrine that's going under: a corner of it, a gate, and as much of the walls as the violets have left
for n, x, y in (('nr_ruin', 47, 25), ('nr_wall_w', 44, 28), ('nr_wall_m', 45, 28), ('nr_wall_v', 52, 28), ('nr_wall_v', 52, 29), ('nr_col', 52, 32), ('nr_col', 44, 32), ('nr_colfall', 45, 34), ('nr_wall_w', 50, 34), ('nr_wall_e', 51, 34), ('nr_wall_v', 44, 29)): h.put(n, x, y)
# ---- the knight's barrow: a wall with a gate in it, and the only flowers on the road that somebody plants
for n, x, y in (('pf_shrine', 54, 8), ('nr_col', 52, 13), ('nr_col', 55, 13), ('nr_wall_w', 50, 14), ('nr_wall_e', 51, 14), ('nr_wall_w', 56, 14), ('nr_wall_e', 57, 14)): h.put(n, x, y)
for y in (8, 9, 10):
    for x in (51, 52, 57, 58): h.tile(F[(x + 2 * y) % 3], (x, y))
# ---- the border stone, and the log behind it
h.put('pf_roadstone', 18, 9); h.put('nt_log', 21, 9)
# ---- the weaver's bench: she cuts the violets and dyes with them
for n, x, y in (('pf_p_loom', 44, 48), ('gw_rack', 47, 47), ('pf_p_vat_b', 43, 49), ('pf_p_vat_r', 43, 50)): h.put(n, x, y)
# ---- the woodcutter's yard
for n, x, y in (('gl_shed', 58, 44), ('nt_log', 55, 47), ('nt_log', 55, 48), ('nt_log', 54, 46), ('nt_stump', 51, 48), ('nt_stump', 62, 52), ('pf_sledge', 53, 49)): h.put(n, x, y)
# ---- the sundial: eight stones for eight hours.  There are seven
for x, y in ((12, 66), (13, 63), (16, 62), (19, 63), (20, 69), (16, 71), (12, 69)): h.put('pf_roadstone', x, y)
h.put('nr_col', 16, 66); h.tile('nt_rocks_s2', (21, 67))
# ---- the grave
GRAVE(69, 71); h.tile(F[0], (68, 72), (70, 72)); h.tile(F[1], (68, 71), (70, 71))
# ---- lamps: at the fork, the bends, the foot of the step, the bridge and the way in; a little closer together the later it gets
for x, y in ((29, 21), (33, 23), (38, 46), (35, 56), (46, 60), (60, 61), (69, 61)): h.put('pf_wlamp', x, y)
for n, x, y in (('pf_signpost', 7, 22), ('pf_signpost', 65, 62), ('x_boulder_slate', 7, 31), ('x_boulder_slate', 11, 34), ('x_boulder_slate', 32, 64), ('x_boulder_slate', 23, 49), ('x_boulder_violet', 46, 58), ('x_boulder_violet', 62, 55), ('nt_reed1', 52, 52), ('nt_reed1', 51, 53), ('nt_reed1', 57, 58), ('nt_reed1', 58, 57), ('nt_reed1', 12, 35), ('nt_reed1', 13, 36), ('nt_reed1', 17, 35)): h.put(n, x, y)
# ---- who lives here
h.life('AMPHAROS', 7, 28, 'stands', face='right', why="the lantern-keeper's: its tail is what the lamps are lit from, and it's waiting for evening")
h.life('DEDENNE', 20, 10, 'stands', face='left', why='on watch by the fallen log, where the two of them keep what they take')
h.life('DEDENNE', 23, 10, 'bolts', face='left', why='and this one has just brought something')
h.life('AZUMARILL', 16, 33, 'stands', face='down', why='on the spit, watching her two in the slow water above the fall')
h.life('AZURILL', 15, 37, 'swims', path=[(19, 37), (19, 39)], why='learning to swim, where the river is slowest')
h.life('AZURILL', 17, 38, 'swims', path=[(21, 38)], why='and the other one, going the wrong way')
h.life('MUDSDALE', 31, 32, 'grazes', face='left', why='out of the shafts; the wagon goes no further than this')
h.life('SLURPUFF', 27, 35, 'stands', face='right', why="there's sugar in the wagon and it can smell it")
h.life('HATTERENE', 48, 31, 'stands', face='down', why='it likes the sunken shrine because nobody talks there')
h.life('COMFEY', 56, 7, 'walks', path=[(50, 7), (50, 11)], why='carries flowers from the wood to the beds by the shrine and back for more')
h.life('LEAVANNY', 48, 50, 'stands', face='left', why='sews what the weaver weaves, and tells her when it is crooked')
h.life('TIMBURR', 54, 48, 'walks', path=[(53, 48), (53, 47)], why="carries the woodcutter's logs from one pile to the other")
h.life('TREVENANT', 62, 50, 'stands', face='left', why='counts the stumps')
h.life('SWANNA', 52, 56, 'swims', path=[(58, 56), (58, 54)], why='has the still pond to itself and means to keep it')
h.life('XATU', 18, 68, 'stands', face='left', why='has been looking at the dial since before the stones were put up')
h.life('NATU', 18, 70, 'stands', face='left', why='trying to see what the old one sees')
h.life('HOUNDSTONE', 67, 72, 'sleeps', face='right', why='lies by the grave the mourner visits, and was there before her')
h.life('SHIINOTIC', 64, 75, 'stands', face='up', why='lights up when the last of the day goes, which here is always')
h.life('MORELULL', 62, 74, 'grazes', why='one of its two')
h.life('MORELULL', 65, 74, 'grazes', why='and the other, nearer the path than it should be')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
