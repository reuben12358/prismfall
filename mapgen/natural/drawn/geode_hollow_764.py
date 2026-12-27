import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Geode Hollow, drawn from why each thing is there (design/MAP_STUDY.md, the first section).
A lock is the colour of its key.  Rose quartz shuts the bridge; tourmaline shuts the stair, which you see across the stream before you can reach it.
From the mouth there is a little rose quartz on the floor to the west, then more, then the prism.  The lamps are Tamsen's and stop where she had to."""
h = Hand(50, 43, 57, 'xviolet3', 3, cave='S', water=('auto', 'Cave Pool', 'pf'))
WAY = ('patch', 'S_floorpatch_'); B = h.box
h.ht[:] = 2
def low(pts, v=0): h.ht[h.poly(pts)] = v
# ---------------------------------------- the hollow: a room by the mouth, one gallery of each stone either side of it, a stream between them
low([(18, 18), (34, 18), (34, 32), (30, 32), (30, 34), (28, 34), (28, 37), (22, 37), (22, 34), (19, 34), (19, 31), (17, 31), (17, 25), (18, 25)])
low([(12, 18), (19, 18), (19, 24), (12, 24)]); low([(7, 12), (11, 12), (11, 14), (14, 14), (14, 26), (13, 26), (13, 29), (11, 29), (11, 32), (6, 32), (6, 30), (4, 30), (4, 17), (5, 17), (5, 14), (7, 14)])
low([(16, 11), (22, 11), (22, 13), (30, 13), (30, 11), (36, 11), (36, 10), (41, 10), (41, 12), (44, 12), (44, 15), (46, 15), (46, 25), (44, 25), (44, 29), (42, 29), (42, 32), (37, 32), (37, 30), (34, 30), (34, 18), (16, 18)])
h.fall(17, 10, 3, 4)
h.wet |= B(16, 13, 20, 15) | B(17, 15, 21, 17) | B(17, 16, 33, 17) | B(31, 16, 33, 31) | B(33, 18, 34, 20)
h.bridge(31, 24, 33, 26, 'h')
h.road(WAY, h.line([(25, 35.4), (25, 30), (25, 23), (23, 19.6), (16, 20), (12, 21), (9.4, 19.4)], 2.6) | h.line([(25, 25.6), (30, 25.6)], 2.4))
def cr(c, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (c, k), x, y - (k != 'c'))           # y is the row it stands on
R, T = 'pink', 'teal'
# ---------------------------------------- the lock is the colour of its key.  Rose quartz shuts the bridge
cr(R, ('t', 30, 24), ('t', 30, 25), ('t', 30, 26))
# and there is rose quartz on the floor the other way, a little, then more, then a wall of it
cr(R, ('c', 20, 22), ('c', 15, 23), ('e', 12, 24), ('c', 12, 19), ('e', 13, 18), ('c', 11, 25), ('e', 6, 22), ('c', 7, 23), ('t', 5, 21), ('e', 5, 19), ('t', 12, 17), ('e', 11, 17), ('t', 6, 17), ('t', 7, 16), ('e', 5, 17), ('t', 10, 15), ('e', 11, 16), ('c', 7, 18), ('c', 10, 18))
h.put('gd_spire_rose', 8, 14)
# ---------------------------------------- tourmaline shuts the stair, in sight of the shore and out of reach
h.put('pf_minemouth', 24, 12); cr(T, ('t', 24, 15), ('t', 25, 15), ('t', 26, 15), ('t', 27, 15))
cr(T, ('c', 35, 23), ('e', 38, 27), ('c', 37, 27), ('c', 40, 24), ('e', 42, 25), ('c', 41, 22), ('e', 45, 22), ('t', 45, 20), ('t', 44, 18), ('e', 45, 18), ('t', 43, 15), ('e', 42, 15), ('t', 41, 14), ('c', 41, 18), ('c', 44, 21), ('c', 40, 15))
h.put('gd_spire', 42, 16)
# both of them, where the two galleries' roots meet
cr(R, ('e', 22, 15), ('c', 21, 14), ('e', 31, 13)); cr(T, ('e', 30, 13), ('c', 32, 15), ('e', 36, 13))
# ---------------------------------------- how far anybody has got: Tamsen's lamps stop at the bridge
h.put('wr_tent_w', 19, 26); h.put('cv_lamp_on', 23, 28); h.put('cv_lamp_on', 28, 21); h.put('cv_lamp_on', 17, 17); h.put('hb_boxes', 19, 30); h.put('cv_tools', 21, 30); h.put('pf_signpost', 27, 32)
# ---------------------------------------- rock
h.put('x_boulder_violet', 28, 29); h.put('x_boulder_violet', 8, 28); h.put('x_boulder_violet', 38, 21); h.put('S_stal', 10, 26); h.put('S_stal', 36, 17); h.put('S_stal', 40, 28); h.put('S_stal', 35, 27); h.put('S_stal', 18, 22)
h.tile('S_rock0', (13, 21), (37, 22), (41, 27), (21, 33), (6, 27)); h.tile('S_rock1', (14, 24), (36, 19), (43, 27), (29, 31), (40, 23)); h.tile('S_rubble0', (9, 25), (39, 18), (24, 23), (7, 30)); h.tile('S_rubble1', (12, 22), (43, 24), (26, 32), (34, 15)); h.tile('gd_sheen2', (9, 20), (43, 20), (25, 20)); h.tile('gd_sheen3', (7, 20), (40, 17), (28, 15))
h.tile('hb_glint0', (24, 17), (32, 29)); h.tile('hb_glint1', (19, 15), (32, 21)); h.tile('hb_glint2', (28, 16))
for s, x, y, d in (('trainer_SCIENTIST', 24, 30, 4), ('Followers/CARBINK', 9, 18, 6), ('Followers/SABLEYE', 43, 22, 4), ('Followers/MAWILE', 29, 15, 4), ('Object ball', 7, 29, 2), ('Object ball', 41, 30, 2), ('pf_box_plaque', 37, 14, 2), ('pf_oa_ossaria', 34, 13, 2), ('pf_oa_ossaria', 39, 12, 2)): h.who(s, x, y, d)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
