import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.land import *
"""Geode Hollow (764), hollowed out of solid rock: 0 the floor, 1 the galleries and the bank under the mine, 2 the back of the west gallery, 3 and 4 the
rock itself, which runs off every side.  The lock is the colour of its key: the rose prism up in the west opens the rose columns on the bridge, the green
prism across the water opens the green ones in front of the mine.  The lamps stop where Tamsen stopped."""
h = Land(52, 47, 57, DARK, 3, water=('auto', 'Cave Pool', 'pf')); B = h.box; h.floor = [K.P1('S_f%d' % i) for i in range(4)]
WAY = ('patch', 'S_floorpatch_')
# ------------------------------ heights.  0 the floor, 1 the two galleries and the bank between them, everything else is the rock they were hollowed out of
h.ht[:] = 4
def low(v, *boxes):
    for b in boxes: h.ht[B(*b)] = np.minimum(h.ht[B(*b)], v)
low(0, (15, 16, 35, 31), (36, 16, 36, 20), (14, 24, 15, 31), (15, 14, 21, 16), (18, 32, 31, 33), (21, 34, 27, 35), (21, 36, 26, 46), (8, 31, 17, 33), (9, 34, 14, 35), (32, 31, 44, 34), (36, 35, 41, 36))
low(2, (8, 14, 13, 22), (7, 16, 8, 19)); low(1, (14, 15, 14, 22), (7, 23, 14, 23), (7, 23, 13, 30), (6, 25, 7, 28), (22, 13, 38, 15), (37, 13, 45, 30), (36, 21, 37, 30), (39, 11, 44, 13), (46, 16, 46, 24))
low(2, (4, 26, 5, 28), (28, 10, 35, 12), (47, 17, 49, 22)); low(3, (1, 24, 4, 30), (22, 8, 26, 10), (14, 10, 21, 12), (45, 27, 50, 33), (4, 36, 7, 40))
h.settle()
h.raise_(1, B(18, 20, 20, 22)); h.raise_(1, B(33, 27, 34, 29))                 # two stumps of the old rock left standing on the floor
h.raise_(2, B(41, 19, 43, 22))                                          # and one up on the east gallery
h.rocky = h.ht >= 1
h.wet |= B(17, 0, 19, 14) | B(16, 14, 20, 17) | B(16, 16, 31, 17) | B(29, 16, 31, 33) | B(28, 30, 32, 32)
h.pier(28, 32, 25); h.flight(10, 30, 2, 1, 'stone'); h.flight(8, 22, 2, 1, 'stone'); h.flight(40, 30, 2, 1, 'stone')
h.road(WAY, h.line([(23.6, 48), (23.6, 33), (23.6, 29), (20, 28.4), (15, 31), (11, 32.4)], 2.4) | h.line([(23.6, 29), (24, 26), (27.6, 26)], 2.2))
def cr(c, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (c, k), x, y - (k != 'c'))           # y is the row it stands on
R, T = 'pink', 'teal'
cr(R, ('t', 27, 25), ('t', 27, 26)); cr(T, ('t', 24, 13), ('t', 25, 13), ('t', 26, 13), ('t', 27, 13)); h.put('pf_minemouth', 24, 10)
# rose quartz: a little on the floor by the west steps, more up in the gallery, then a wall of it
cr(R, ('c', 16, 29), ('c', 13, 33), ('e', 9, 32), ('c', 8, 29), ('e', 12, 28), ('t', 12, 26), ('c', 11, 26), ('e', 7, 25), ('e', 12, 21), ('t', 12, 19), ('c', 11, 20), ('t', 8, 17), ('e', 8, 18), ('t', 8, 15), ('t', 9, 15), ('e', 12, 16), ('t', 12, 15))
h.put('gd_spire_rose', 10, 14)
# tourmaline the same on the east
cr(T, ('c', 34, 24), ('c', 39, 33), ('e', 43, 32), ('c', 42, 28), ('e', 39, 28), ('c', 38, 25), ('e', 44, 26), ('t', 45, 24), ('c', 43, 24), ('e', 44, 22), ('t', 45, 20), ('c', 40, 18), ('t', 45, 17), ('e', 44, 18), ('t', 44, 15), ('e', 45, 15), ('e', 41, 14), ('t', 40, 13), ('c', 40, 16), ('c', 39, 18))
h.put('gd_spire', 42, 13)
cr(R, ('e', 23, 14), ('c', 30, 14)); cr(T, ('e', 32, 13))
# how far anybody has got: the lamps stop at the bridge
h.put('wr_tent_w', 18, 25); h.put('cv_lamp_on', 22, 29); h.put('cv_lamp_on', 27, 21); h.put('cv_lamp_on', 14, 28); h.put('hb_boxes', 19, 31); h.put('cv_tools', 25, 31); h.put('pf_signpost', 26, 34)
for x, y in ((16, 19), (33, 19), (37, 32), (13, 34), (44, 29), (24, 19), (47, 25), (36, 13)): h.tile(10550 if (x + y) % 2 else 10551, (x, y))
h.tile('S_rubble0', (22, 20), (34, 32), (15, 25)); h.tile('S_rubble1', (26, 19), (36, 33), (17, 33)); h.tile('gd_sheen2', (9, 22), (44, 27), (25, 22)); h.tile('hb_glint0', (18, 16), (30, 22)); h.tile('hb_glint1', (26, 17), (30, 30))
for s, x, y, d in (('trainer_SCIENTIST', 21, 31, 6), ('Followers/CARBINK', 11, 19, 2), ('Followers/SABLEYE', 40, 20, 6), ('Followers/MAWILE', 29, 14, 4), ('Object ball', 11, 35, 2), ('Object ball', 39, 35, 2), ('pf_box_plaque', 34, 14, 2), ('pf_oa_ossaria', 37, 14, 2), ('pf_oa_ossaria', 21, 19, 2)): h.who(s, x, y, d)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], 1), h.bad, h.deep)
