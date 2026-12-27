import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.hand import *
"""Geode Hollow.  It is a geode: one great room, hollow, lined with crystal, and the water that made it still falling into the middle.  You come in
at the bottom by the geologist's camp and see the way out straight ahead of you over the water, and can't get to it.  Quartz on the west wall,
tourmaline on the east, and the two run together on the rock in the middle where nobody has ever stood."""
h = Hand(54, 50, 57, 'xviolet3', 3, cave='S', water=('auto', 'Cave Pool', 'pf'))
h.ht[:] = 2
def low(pts, v=0): h.ht[h.poly(pts)] = v
low([(9, 20), (17, 20), (17, 17), (38, 17), (38, 20), (45, 20), (45, 19), (51, 19), (51, 29), (48, 29), (48, 38), (46, 38), (46, 42), (37, 42), (37, 40), (32, 40), (32, 45), (30, 45), (30, 48),
     (22, 48), (22, 44), (17, 44), (17, 41), (7, 41), (7, 39), (5, 39), (5, 32), (3, 32), (3, 24), (9, 24)])
low([(16, 7), (31, 7), (31, 10), (40, 10), (40, 15), (38, 15), (38, 17), (17, 17), (17, 13), (16, 13)], 1)
h.ht[30:33, 13:15] = 2; h.ht[32:33, 12:13] = 2; h.ht[27:30, 42:45] = 2; h.ht[29:31, 41:43] = 2
h.fall(19, 6, 4); h.fall(19, 16, 4)
h.lake([(18, 10), (24, 10), (24.6, 12), (23, 14), (23, 17), (19, 17), (19, 13), (18, 12)]); h.lake([(40, 35.5), (43, 35), (45, 36.4), (45, 39), (42, 39.6), (40, 38)])
h.lake([(18, 20), (24, 20), (24, 22.6), (32, 22.6), (36, 24), (38, 26), (38, 31), (35, 33), (34, 36), (26, 37), (22, 35), (20, 32), (17, 31), (16, 26), (17, 22)])
h.dry([(26, 27), (31, 26), (33, 28), (32, 31), (28, 32), (26, 30)])
h.steps(27, 16, 4, kind='stone')
WAY = ('patch', 'S_floorpatch_')
h.road(WAY, h.line([(25, 47), (25, 42), (23, 38.6), (18, 38), (13, 35.6), (11.6, 32), (8, 30)], 2.6) | h.line([(24, 39), (31, 38.4), (36, 37.6), (39, 34), (40.4, 29), (43, 26), (46, 26)], 2.4) | h.line([(43, 25.6), (39, 22.6), (34, 21), (29, 20.4)], 2.4) | h.line([(28.6, 15), (28, 12), (27, 10)], 2.4))
def cr(c, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (c, k), x, y - (k != 'c'))           # y is the row it stands on
# the west wall: quartz, thickest round the prism, and a great heap of it down in the corner
cr('clear', ('t', 4, 27), ('e', 5, 27), ('t', 7, 27), ('c', 4, 28), ('t', 10, 23), ('e', 11, 23), ('c', 12, 23), ('c', 4, 31), ('e', 5, 31), ('t', 15, 23), ('t', 6, 36), ('e', 7, 36), ('t', 9, 39), ('e', 10, 39), ('t', 8, 38), ('c', 7, 39), ('c', 11, 40), ('c', 6, 37), ('e', 15, 33), ('c', 12, 34), ('t', 19, 42), ('c', 20, 42))
cr('blue', ('e', 6, 27), ('c', 8, 28), ('c', 10, 25), ('e', 8, 39), ('c', 9, 40), ('c', 5, 28), ('e', 14, 23), ('c', 18, 43))
# the east wall: tourmaline
cr('pink', ('t', 47, 22), ('t', 50, 22), ('e', 49, 22), ('c', 50, 24), ('e', 46, 23), ('t', 40, 23), ('c', 41, 23), ('t', 50, 27), ('e', 49, 28), ('c', 50, 28), ('t', 47, 35), ('e', 46, 35), ('c', 47, 36), ('e', 41, 41), ('t', 43, 41), ('c', 44, 41), ('c', 39, 40), ('e', 38, 41), ('c', 46, 32))
cr('purple', ('e', 48, 22), ('c', 46, 24), ('t', 39, 23), ('e', 41, 32), ('c', 40, 31), ('t', 35, 20), ('e', 36, 20), ('c', 37, 20), ('c', 44, 32), ('t', 42, 41), ('c', 40, 41), ('e', 45, 41))
# the rock in the middle
h.put('gd_spire', 28, 26); cr('purple', ('t', 27, 28), ('e', 27, 30), ('c', 27, 31)); cr('pink', ('t', 30, 28), ('e', 31, 29), ('c', 30, 30), ('c', 32, 28)); cr('clear', ('t', 31, 28), ('e', 29, 30), ('c', 28, 31))
# the shelf
cr('purple', ('t', 33, 13), ('e', 34, 13), ('c', 35, 14), ('t', 39, 13), ('c', 39, 14), ('e', 30, 10), ('c', 25, 15), ('e', 24, 16), ('t', 17, 10), ('c', 17, 11)); cr('pink', ('t', 38, 13), ('c', 32, 14), ('e', 37, 13))
h.put('pf_minemouth', 25, 8); h.put('cv_lamp_on', 24, 9); h.put('pf_shrine', 35, 13); h.put('S_stal', 32, 14)
# rock fallen where rock would
h.put('x_boulder_violet', 37, 33); h.put('x_boulder_violet', 12, 38); h.put('x_boulder_violet', 18, 40); h.put('S_stal', 41, 26); h.put('S_stal', 40, 25); h.put('S_stal', 14, 38); h.put('S_stal', 10, 30)
h.tile('S_rock0', (15, 34), (43, 31), (20, 43), (39, 24), (39, 34), (14, 40), (45, 40)); h.tile('S_rock1', (16, 35), (43, 26), (21, 43), (38, 21), (38, 32), (11, 38), (15, 40), (39, 38))
h.tile('S_rubble0', (17, 36), (42, 25), (22, 46), (34, 38), (26, 13), (13, 36)); h.tile('S_rubble1', (12, 27), (47, 28), (30, 13), (16, 39), (37, 22), (46, 34)); h.tile('S_fd0', (18, 37), (45, 29), (31, 12)); h.tile('gd_sheen2', (8, 26), (44, 25), (28, 21), (8, 30)); h.tile('gd_sheen3', (13, 28), (42, 22), (24, 38), (34, 15))
h.tile('hb_glint0', (20, 24), (35, 28), (22, 32)); h.tile('hb_glint1', (24, 25), (33, 33), (18, 28)); h.tile('hb_glint2', (30, 34), (20, 21), (26, 24)); h.tile('hb_glint3', (22, 29), (36, 30), (21, 12))
# the geologist's camp in the mouth
h.put('wr_tent_w', 27, 41); h.put('cv_lamp_on', 26, 42); h.put('hb_boxes', 29, 45); h.put('cv_tools', 23, 43); h.put('hb_barrel', 22, 45); h.put('pf_signpost', 27, 45); h.put('cv_lamp_on', 31, 37)
A = 23998; P = 22921
h.tile(A, (31, 37), (31, 38), (31, 39), (27, 19), (28, 19), (29, 19), (30, 19)); h.tile(P, (6, 29), (48, 25))
for s, x, y, d in (('trainer_SCIENTIST', 26, 44, 4), ('Followers/CARBINK', 7, 31, 6), ('Followers/SABLEYE', 46, 28, 4), ('Followers/MAWILE', 29, 11, 4)): h.who(s, x, y, d)
if __name__ == '__main__': h.paint(); h.picture(sys.argv[1], 0.75)
