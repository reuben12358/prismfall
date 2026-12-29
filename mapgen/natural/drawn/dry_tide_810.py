"""The Dry Tide (810).  The idea: the tide's out and it isn't coming back.  North and east is the old coast, a headland and two bays; south of it is the bottom of the sea.  What's left of
the water lies in the one channel the last ebb cut, corner to corner, and you cross where it's dried through.  0 the seabed, 4 the shore.

Who lives here: nobody but the ones who came for the bones, and the few who won't believe it.
The small places: the quay, which still has a Pelipper on the end of it with its mouth open and three boats lying on the sand underneath, tied up; the wreck, with a Sandaconda coiled in the hold and
the thing that used to be its anchor; the whale, whose ribs you can't tell from the ship's, being taken away a cartload at a time; and the cove, where three dead corals sit in front of the cave to
listen, because at night you can hear the sea in it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(96, 60, '#'); R = lambda *p: d.area('.', *p)
# ---- the shore, and its headland
R((11, 11), (18, 7), (26, 9), (31, 5), (33, -1), (40, -1), (43, 3), (51, 2), (59, 5), (61, 9), (70, 11), (76, 10), (78, 9), (87, 9), (89, 10), (96, 11), (96, 28), (84, 28), (78, 24), (74, 20), (60, 20), (56, 24), (46, 24), (41, 21), (33, 21), (26, 20), (12, 19), (9, 15))
# ---- the bottom of the sea
R((-1, 23), (12, 22), (26, 24), (41, 25), (46, 31), (58, 31), (62, 24), (74, 24), (78, 29), (84, 32), (96, 32), (96, 41), (89, 45), (78, 47), (68, 48), (56, 53), (42, 54), (28, 51), (16, 54), (6, 53), (-1, 52))
R((45, 29), (59, 29), (58, 32), (46, 32))
# ---- the channel the last tide cut
d.run('~', 4, (65, 29), (61, 33), (54, 36), (49, 38), off=''); d.run('~', 5, (37, 42), (33, 42), (25, 44), (17, 46), off=''); d.run('~', 3, (18, 47), (12, 48), (7, 50), off=''); d.area('~', (24, 41), (31, 41), (34, 42), (33, 44), (27, 47), (19, 48), (18, 45)); d.area('~', (84, 38), (90, 38), (92, 40), (90, 42), (87, 44), (83, 43), (82, 40))
d.area('.', (35, 39), (41, 39), (41, 42), (38, 42)); d.area('.', (36, 45), (41, 43), (41, 46), (36, 46)); d.area('.', (45, 35), (50, 35), (46, 39), (45, 41)); d.area('.', (62, 26), (65, 26), (63, 28), (62, 29))
# ---- the roads
d.run('_', 4, (-3, 30), (8, 30), (18, 29), (28, 29), (36, 28), (37, 24), (37, 18), (37, 8), (36, -3), off='~'); d.run('_', 4, (37, 16), (47, 17), (57, 17), (66, 15), (76, 15), (86, 15), (99, 15), off='~')
d.run('_', 3, (70, 16), (70, 27), (70, 33), (66, 38), (57, 42), (46, 43), (42, 39), (39, 34), (36, 29), off='~')
# ---- where the water used to come to: wet sand, a good deal wider than the water
d.run('=', 11, (67, 27), (62, 33), (54, 37), (47, 38), on='.'); d.run('=', 13, (40, 41), (33, 42), (25, 44), (16, 46), (6, 49), (-2, 50), on='.'); d.area('=', (77, 37), (82, 34), (92, 35), (96, 39), (91, 45), (82, 46), (77, 43), on='.')
G = lambda k, *p: d.area(k, *p, on='.='); D = lambda k, *p: d.area(k, *p, on='.')
G('a', (11, 11), (14, 9), (18, 7), (27, 8), (31, 6), (33, 9), (31, 13), (25, 13), (19, 12), (15, 14), (12, 17), (9, 15)); G('a', (42, 5), (51, 3), (57, 6), (57, 11), (49, 12), (46, 9), (42, 9)); G('a', (62, 9), (68, 11), (78, 11), (74, 13), (64, 13)); G('a', (75, 18), (88, 18), (95, 20), (95, 27), (84, 26), (77, 22))
D('r', (0, 36), (7, 35), (14, 36), (15, 40), (8, 43), (0, 45)); G('r', (0, 23), (12, 23), (16, 25), (10, 25), (3, 25), (0, 26)); G('r', (40, 26), (44, 29), (44, 32), (41, 31)); D('r', (46, 44), (60, 43), (62, 46), (54, 51), (44, 50)); G('r', (72, 26), (77, 30), (83, 32), (80, 34), (72, 34)); D('r', (64, 40), (69, 38), (69, 41), (67, 46), (62, 46)); G('r', (17, 51), (28, 50), (36, 51), (30, 53), (17, 54)); G('b', (10, 51), (18, 50), (17, 53), (9, 54)); G('b', (36, 47), (42, 46), (41, 49), (36, 50)); G('b', (91, 42), (95, 40), (95, 42), (90, 45))
COVER = d.text()
KEY = dict(a='tg_straw', r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(96, 60, 60, rock('bone'), "0-59| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('patch', 'cs_wet_')], steps='bone', shade='e', hedge='char', ground=G4)
for i in range(4): edge(h, 4 - i, *[(max(0, x - (i if 41 < x < 58 else 0) + (i if x in (60, 74, 78, 84) else 0)), y + i + (2 if i > 1 and x in (46, 56) else 0)) for x, y in ((0, 18), (12, 19), (26, 20), (33, 21), (41, 21), (46, 24), (56, 24), (60, 20), (74, 20), (78, 24), (84, 28))])
mass(h, 4, 3, (-4, -4), (30, -4), (29, 3), (24, 6), (16, 4), (8, 8), (6, 15), (-4, 14)); mass(h, 4, 3, (44, -4), (100, -4), (100, 7), (92, 7), (89, 10), (78, 10), (75, 7), (64, 7), (60, 2), (52, -1)); mass(h, 0, 4, (-4, 64), (-4, 53), (6, 57), (28, 55), (44, 58), (58, 56), (70, 51), (90, 48), (100, 43), (100, 64))
h.wild &= (h.ht % 4 == 0) | (h.ht == 7); h.ridges = True; h.settle(); h.wet &= (h.c == '~') & (h.ht == 0)
h.flight(35, 21, 4, 4, 'bone'); h.flight(69, 20, 3, 4, 'bone')
# ---- the shore: the carters' road north, their waystation, the well, and the notice about the lease
for n, x, y in (('wr_ban_bone', 33, 3), ('wr_ban_bone', 39, 3), ('wr_ban_bone', 34, 13), ('wr_tent_bone', 40, 10), ('hb_crates4', 40, 13), ('hb_barrel2', 44, 13), ('wr_firering', 44, 12), ('pf_logbench', 45, 11), ('pf_signpost', 43, 17), ('fw_brazier', 34, 19), ('fw_brazier', 39, 19), ('fw_brazier', 68, 18), ('fw_brazier', 72, 18),
                ('pf_well', 59, 11), ('hb_barrel2', 61, 12), ('pf_signpost', 89, 13), ('wr_ban_bone', 91, 10), ('wr_ban_bone', 91, 17)): h.put(n, x, y)
# the headland: the beacon's still lit, for ships
for n, x, y in (('pf_beacon', 27, 15), ('pf_stonebench', 24, 17), ('hb_boxes', 30, 15)): h.put(n, x, y)
# ---- the quay: nothing's gone but the sea
h.planks(47, 19, 56, 23, 'pier')
for n, x, y in (('hb_post2', 48, 22), ('hb_post2', 51, 22), ('hb_post2', 54, 22), ('pf_p_net', 44, 19), ('hb_shed', 57, 19), ('hb_boxes', 48, 19), ('hb_keg', 47, 20)): h.put(n, x, y)
for t, x, y in (('hb_rope', 49, 23), ('hb_rope', 55, 23), ('hb_bollard0', 52, 23), ('hb_bollard0', 56, 23)): h.tile(t, (x, y))
for n, x, y in (('hb_boat4', 50, 26), ('x_boulder_salt', 54, 26), ('hb_boat3', 47, 31), ('hb_boat2', 51, 31), ('hb_boat1', 48, 33), ('hb_post1', 50, 31)): h.put(n, x, y)                                  # one stuck on the shelf, three on the bottom round the post they were tied to
# ---- the wreck: her ribs, a keel of planks, the wheelhouse aft and what was in the hold
for x, y in ((21, 33), (23, 33), (25, 33), (27, 33), (29, 33), (31, 34), (21, 38), (23, 38), (25, 38), (27, 38), (29, 38), (31, 37)): h.put('pf_whalebone', x, y)
for n, x, y in (('hb_plank', 20, 36), ('hb_plank', 28, 36), ('hb_wheelhouse', 17, 35), ('nt_birch_h', 32, 40), ('hb_keg', 19, 40), ('hb_cask', 30, 40), ('hb_boxes', 28, 41), ('pf_anchor', 34, 35)): h.put(n, x, y)
# ---- the whale: ribs and a back, and a skull like a boulder.  The carters have started at the tail
for x, y in ((79, 33), (81, 32), (83, 32), (85, 32), (87, 32), (89, 33), (79, 35), (81, 36), (83, 36), (85, 36), (87, 36)): h.put('pf_whalebone', x, y)
h.tile('wr_bones0', *[(x, 35) for x in (80, 81, 83, 84, 85, 86, 87, 88, 89)])
for n, x, y in (('x_boulder_salt', 77, 34), ('wr_tent_bone', 73, 37), ('wr_bonecart', 70, 42), ('wr_tripod', 92, 32), ('sh_crates', 76, 43), ('wr_firering', 76, 39), ('hb_barrel2', 72, 38)): h.put(n, x, y)
# ---- the outpost by the west road
for n, x, y in (('wr_tent_bone', 2, 25), ('wr_tent_bone', 6, 25), ('wr_bonecart', 11, 26), ('wr_firering', 9, 26), ('wr_bones1', 10, 25), ('hb_crates4', 13, 25), ('pf_signpost', 5, 32), ('fw_brazier', 34, 26), ('fw_brazier', 68, 25)): h.put(n, x, y)
h.put('pf_minemouth', 81, 7); h.raws += [(1, 82, 9, 0)]                                                                            # the cove
# ---- how the last tide left the sand: its ripples, all one way, and the line of weed and shells it dropped as it went
for a, b, y in ((44, 46, 38), (45, 47, 37), (51, 53, 40), (55, 57, 38), (58, 61, 37), (62, 64, 35), (66, 68, 31), (67, 68, 29), (3, 7, 44), (5, 9, 45), (9, 12, 43), (12, 14, 42), (14, 17, 41), (19, 21, 41), (24, 27, 48), (28, 31, 47), (30, 34, 48), (33, 35, 46), (1, 4, 48), (2, 4, 49), (79, 81, 43), (80, 82, 44), (80, 81, 41), (87, 90, 45), (93, 94, 38), (91, 93, 37), (21, 24, 50), (37, 39, 40)):
    h.tile('wr_ripple%d' % (y % 3), *[(x, y) for x in range(a, b + 1)])
for t, x, y in (('cs_wrack0', 9, 41), ('cs_wrack3', 12, 40), ('cs_shell0', 15, 39), ('cs_wrack1', 18, 38), ('cs_shell1', 43, 38), ('cs_wrack2', 42, 36), ('cs_wrack3', 53, 40), ('cs_shell0', 60, 39), ('cs_wrack0', 65, 33), ('cs_shell1', 67, 26), ('cs_wrack1', 78, 37), ('cs_shell0', 79, 45), ('cs_wrack3', 83, 46), ('cs_shell1', 94, 41), ('cs_wrack2', 32, 49), ('cs_wrack0', 25, 51), ('cs_shell0', 5, 52), ('cs_shell1', 81, 11), ('cs_kelp1', 80, 10), ('cs_kelp0', 84, 10)): h.tile(t, (x, y))
# dead coral, in stands, the way it grew
for x, y in ((3, 34), (11, 37), (42, 29), (56, 46), (49, 46), (66, 42), (64, 46), (75, 29), (73, 46), (13, 51), (41, 48), (46, 6), (53, 9), (27, 7), (93, 21), (81, 20), (12, 12)): h.tree('x_dead_bone', x, y)
for x, y in ((28, 24), (90, 32), (62, 48), (9, 45)): h.put('x_boulder_salt', x, y)                      # salt, at the foot of the cliff and where the water's drying
# ---- who's here
h.life('PELIPPER', 53, 23, 'stands', face='down', why='mouth open, waiting for the tide to bring something in'); W_ = 'still come down to the quay at the hour the boats came home'
h.life('WINGULL', 46, 27, 'flies', [(52, 29), (58, 25), (54, 19), (47, 21)], why=W_); h.life('WINGULL', 57, 32, 'flies', [(50, 34), (44, 31), (48, 25), (55, 24)], why=W_)
h.life('AMPHAROS', 25, 15, 'stands', face='down', why='the light on this headland was its job; the tower was sold for the stone, and it still goes up there')
h.life('DHELMISE', 33, 35, 'stands', face='left', why='looks after the anchor. It is not clear which of them is which'); h.life('SANDACONDA', 26, 36, 'sleeps', why='coiled up in the hold, where it is out of the wind')
h.life('CRUSTLE', 36, 40, 'grazes', why='lives in what came out of the wreck'); h.life('DWEBBLE', 18, 40, 'stands', face='right', why='has found a keg and is thinking about it')
B_ = 'on the whale: what the carters leave, it wears'
h.life('MANDIBUZZ', 85, 34, 'stands', face='left', why=B_); h.life('VULLABY', 88, 36, 'stands', face='up', why=B_); h.life('MANDIBUZZ', 80, 30, 'flies', [(90, 30), (92, 36), (82, 38)], why=B_)
h.life('CAMERUPT', 14, 27, 'stands', face='right', why='in the shafts of the bone cart, and in no hurry')
C_ = 'dead coral, sitting in front of the cave to listen for the sea'
h.life('CORSOLA_1', 80, 12, 'stands', face='up', why=C_); h.life('CORSOLA_1', 83, 12, 'stands', face='up', why=C_); h.life('CORSOLA_1', 85, 11, 'stands', face='left', why=C_)
h.life('MAGIKARP', 85, 40, 'swims', [(90, 40), (88, 42)], why='the last one; it goes from one end of the sea to the other in five lengths'); h.life('KROOKODILE', 80, 41, 'stands', face='right', why='can wait')
h.life('HIPPOWDON', 61, 45, 'sleeps', why='the calves are at the water; it is not going to worry about it'); H_ = 'down to the water and back to their mother'
h.life('HIPPOPOTAS', 40, 45, 'grazes', why=H_); h.life('HIPPOPOTAS', 38, 46, 'grazes', why=H_)
h.life('CACTURNE', 50, 8, 'stands', face='down', why='stands in the straw all day like something put there; it walks at night')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
