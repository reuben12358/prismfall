"""The Gloamwood Verge (841).  The idea: it gets later as you walk.  The river and the road come out of the ground together at the west end and go down through the wood side by side; the
trees go from green to blue to violet, and the long grass with them.  The Thornguard hold the one step down.  0 below the step, 4 above."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(72, 84, '#')
# ---- the ground, cut out of the wood.  Above the step: the way in, the bend, and three pockets off it
d.area('.', (0, 20), (9, 20), (15, 18), (25, 18), (31, 21), (38, 20), (47, 22), (55, 21), (59, 24), (59, 34), (54, 36), (45, 36), (42, 41), (38, 43), (28, 43), (26, 39), (24, 36), (14, 36), (9, 31), (0, 30))
d.area('.', (15, 7), (22, 6), (25, 9), (25, 14), (22, 19), (16, 19), (17, 14), (14, 11))                       # the border stone's
d.area('.', (46, 0), (61, 0), (61, 5), (58, 8), (59, 14), (55, 17), (56, 22), (51, 22), (52, 16), (50, 12), (51, 7), (46, 5))                                              # the knight's barrow, and the graves up behind it
# ---- below it: the landing, the pond's hollow, the long way east, and the sundial's glade over the river
d.area('.', (30, 46), (40, 46), (47, 47), (58, 46), (63, 50), (64, 58), (72, 60), (72, 71), (70, 76), (57, 77), (54, 72), (46, 72), (41, 66), (35, 65), (30, 58), (29, 52))
d.area('.', (12, 62), (20, 59), (28, 58), (31, 63), (30, 70), (23, 74), (14, 72), (11, 67))
# ---- the river: out of the hill with the road, over the step, down past the glade and off the south edge
d.run('~', 4, (-3, 33), (8, 33), (13, 36), (19, 38), (21, 43), (21, 50), (24, 55), (29, 59), (32, 66), (38, 71), (43, 77), (44, 87))
d.area('~', (9, 32), (17, 32), (21, 35), (23, 39), (22, 43), (17, 43), (13, 39), (8, 37))                      # it's in no hurry before the step
d.area('.', (13, 32), (17, 32), (18, 34), (17, 36), (14, 36), (12, 34))                                      # a spit somebody could hide a thing on
d.area('~', (52, 52), (57, 51), (61, 54), (62, 58), (58, 61), (52, 60), (48, 57), (48, 54))                    # the still pond
# ---- the road
d.run('_', 3, (-3, 25), (8, 25), (15, 23), (24, 23), (29, 26), (34, 28), (36, 33), (35, 43), off='~')
d.run('_', 3, (35, 46), (35, 52), (38, 57), (43, 61), (46, 67), (55, 67), (61, 65), (76, 65), off='~')
d.run('_', 2, (36, 27), (45, 25), (53, 23), (54, 12), off='~')                                               # and the one to the barrow, that only the Thornguard use
# ---- the wood comes back in wherever the ground's nobody's
d.area('#', (28, 46), (32, 46), (32, 50), (30, 55), (27, 52)); d.area('#', (34, 66), (41, 66), (46, 73), (44, 76), (37, 70)); d.area('#', (36, 20), (45, 21), (45, 23), (38, 24)); d.area('#', (55, 46), (60, 46), (62, 51), (58, 49)); d.area('#', (28, 21), (31, 21), (34, 24), (31, 24))
d.area('#', (22, 71), (28, 68), (32, 70), (28, 76)); d.area('#', (8, 58), (15, 58), (14, 63), (10, 67)); d.area('#', (56, 73), (59, 72), (58, 76), (54, 76))
# ---- long grass: it fills the corners the road leaves
d.area('"', (0, 27), (9, 27), (17, 26), (25, 26), (27, 30), (24, 32), (18, 30), (10, 30), (4, 31), (0, 31), on='.')
d.area('"', (17, 13), (22, 11), (24, 15), (22, 21), (16, 20), on='.')
d.area('v', (39, 29), (47, 29), (52, 27), (60, 26), (60, 35), (52, 36), (45, 36), (41, 40), (38, 40), on='.')
d.area('v', (26, 32), (33, 31), (33, 37), (30, 40), (26, 38), on='.')
d.area('v', (40, 46), (50, 47), (50, 51), (46, 54), (47, 60), (43, 58), (38, 53), on='.')
d.area('p', (57, 60), (66, 58), (72, 60), (72, 63), (60, 63), (55, 65), (50, 64), (50, 62), on='.')
d.area('p', (48, 69), (58, 69), (66, 68), (72, 68), (71, 74), (63, 75), (61, 72), (52, 73), on='.')
d.area('v', (13, 64), (19, 59), (25, 60), (22, 64), (18, 66), (13, 67), on='.'); d.area('v', (19, 70), (28, 65), (30, 69), (22, 73), on='.')
d.area('"', (46, 3), (54, 4), (51, 7), (46, 6), on='.'); d.area('v', (56, 3), (61, 3), (60, 8), (57, 9), on='.')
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
def bloom(x0, y0, w, n):
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.tile(F[(x * 2 + y) % 3], (x, y))
bloom(16, 11, 2, 1); bloom(20, 11, 2, 1); bloom(52, 9, 1, 3); bloom(57, 9, 1, 3); bloom(8, 24, 2, 1); bloom(15, 70, 1, 2); bloom(18, 70, 1, 2) if 0 else None
for n, x, y in (('pf_roadstone', 18, 9), ('pf_shrine', 54, 8), ('nr_col', 52, 6), ('nr_col', 57, 6), ('pf_signpost', 7, 22), ('pf_signpost', 30, 38), ('pf_signpost', 65, 62), ('fw_stone', 48, 25), ('pf_roadstone', 16, 66),
                ('fw_brazier', 31, 40), ('fw_brazier', 38, 40), ('hb_crates4', 27, 41), ('hb_barrel2', 26, 40), ('pf_stonebench', 40, 41) if 0 else ('hb_boat1', 54, 55), ('nt_log', 61, 48), ('nt_stump_big', 23, 6) if 0 else ('nt_log', 20, 7),
                ('pf_wlamp', 12, 21), ('pf_wlamp', 27, 22), ('pf_wlamp', 34, 24), ('pf_wlamp', 34, 47), ('pf_wlamp', 39, 53), ('pf_wlamp', 42, 57), ('pf_wlamp', 45, 62), ('pf_wlamp', 52, 64), ('pf_wlamp', 58, 63), ('pf_wlamp', 63, 66), ('pf_wlamp', 69, 61), ('pf_wlamp', 25, 57), ('pf_wlamp', 35, 58),
                ('x_boulder_slate', 24, 36), ('x_boulder_slate', 25, 49), ('x_boulder_slate', 7, 31), ('x_boulder_violet', 59, 34), ('x_boulder_violet', 47, 58), ('x_boulder_violet', 62, 55), ('x_boulder_slate', 11, 34) if 0 else ('x_boulder_slate', 32, 64)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
