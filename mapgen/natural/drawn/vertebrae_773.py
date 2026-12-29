"""The Vertebrae (773).  The idea: it's a stair, and every step of it is a bone.  Round stone drums as wide as a village, one on top of another, each a bit off the last one's middle: you go
over the rim of one, across it, and over the rim of the next.  The rock's grown up round them.  12 the top drum, 8, 4, and 0 the trailhead.
Four floors and a different tenant on each.  The top one is Skarmory's.  The second has the water, which comes over the rim from the first, and the big one that sleeps by it.  The third is
Drill Nine's, or the company thinks so.  The bottom one is where people leave a stone before they start climbing, and one of the stones isn't."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
Y, X = np.mgrid[0:120, 0:64]
DRUMS = ((36, 10, 26, 19, 12), (25, 45, 33, 20, 8), (38, 78, 30, 19, 4), (28, 110, 24, 20, 0))             # middle, width, depth, how high it stands
round_ = lambda cx, cy, rx, ry: ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1
d = Canvas(64, 120, '#')
for cx, cy, rx, ry, top in DRUMS: d.g[ND.binary_opening(np.pad(round_(cx, cy, rx, ry), 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]] = '.'
d.area('.', (26, -2), (39, -2), (39, 4), (26, 4)); d.area('.', (-2, 52), (6, 52), (6, 64), (-2, 64)); d.area('.', (26, 114), (39, 114), (39, 122), (26, 122))
# ---- the road: rim to rim
d.run('_', 3, (32, -3), (32, 6), (35, 14), (35, 30)); d.run('_', 3, (35, 31), (35, 34), (33, 38), (33, 44), (30, 49), (25, 55), (25, 66)); d.run('_', 3, (-3, 58), (12, 58), (25, 56)); d.run('_', 3, (25, 69), (25, 71), (28, 77), (35, 84), (38, 90), (38, 97)); d.run('_', 3, (38, 99), (38, 102), (36, 107), (32, 112), (32, 123))
# ---- the hollows in them, where the marrow was.  The top one's a spring: it runs over the rim, under the road and into the big one.  The third's nearly dry, since the drill.  The last lets out at the bottom of the map
d.area('~', (48, 8), (53, 7), (58, 10), (57, 15), (52, 19), (48, 21), (45, 18), (45, 13)); d.run('~', 3, (47, 19), (44, 23), (42, 25), (42, 34), (41, 37), (38, 41), (28, 41), (22, 40), (18, 38)); FALL = (41, 27, 43, 33)
d.area('~', (3, 38), (9, 33), (16, 33), (21, 36), (22, 41), (17, 45), (12, 48), (6, 46)); d.area('~', (56, 74), (61, 72), (65, 75), (65, 81), (61, 82), (56, 79)); d.area('~', (8, 109), (14, 107), (20, 110), (21, 114), (18, 118), (17, 122), (13, 122), (12, 118), (9, 115))
# ---- what gets a hold on bone: it grows in the angle under a rim, and round the edge
d.area('a', (12, 3), (20, -2), (26, -2), (26, 6), (20, 9), (16, 17), (22, 24), (20, 26), (12, 20), (9, 11), on='.'); d.area('a', (42, -2), (58, -2), (63, 6), (62, 16), (58, 22), (60, 10), (54, 5), (43, 4), on='.'); d.area('a', (46, 23), (52, 21), (54, 23), (49, 28), (45, 28), on='.')
d.area('a', (12, 29), (22, 31), (33, 34), (32, 38), (27, 40), (22, 34), on='.'); d.area('a', (45, 33), (50, 31), (58, 38), (59, 50), (55, 56), (53, 52), (53, 44), (49, 39), (45, 38), on='.'); d.area('a', (0, 47), (7, 48), (15, 49), (24, 47), (22, 53), (10, 55), (-2, 54), on='.'); d.area('a', (2, 61), (12, 62), (21, 60), (22, 64), (14, 64), on='.'); d.area('a', (30, 58), (37, 54), (45, 55), (44, 61), (36, 64), (29, 64), on='.')
d.area('a', (30, 70), (40, 68), (50, 64), (56, 66), (50, 71), (47, 77), (40, 78), (33, 75), on='.'); d.area('a', (8, 72), (16, 70), (23, 71), (26, 79), (19, 83), (10, 86), on='.'); d.area('a', (44, 87), (54, 89), (50, 95), (43, 96), on='.'); d.area('a', (18, 88), (27, 86), (34, 91), (34, 96), (24, 94), on='.')
d.area('a', (4, 97), (12, 97), (22, 100), (30, 102), (32, 106), (26, 108), (18, 102), (8, 102), on='.'); d.area('a', (42, 102), (50, 101), (53, 110), (50, 122), (38, 122), (37, 115), (44, 110), on='.'); d.area('a', (22, 112), (30, 112), (30, 122), (20, 122), on='.')
d.area('a', (21, 20), (29, 18), (32, 19), (31, 23), (26, 22), on='.'); d.area('a', (40, 11), (44, 9), (44, 18), (41, 21), (39, 17), on='.'); d.area('a', (37, 4), (42, 3), (46, 5), (43, 8), (38, 7), on='.')
d.area('a', (52, 82), (56, 84), (62, 85), (63, 89), (55, 90), (51, 87), on='.'); d.area('a', (39, 77), (46, 78), (49, 80), (47, 82), (40, 81), on='.')
COVER = d.text()
KEY = dict(a='tg_straw')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(64, 120, 60, rock('bone'), "0-119| 0", COVER, KEY, wood=['x_dead_bone'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='char', ground=G4)
cheb = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for cx, cy, rx, ry, top in DRUMS[:3][::-1]: o = cheb(~ND.binary_opening(np.pad(round_(cx, cy, rx, ry), 4, mode='edge'), np.ones((3, 3)))[4:-4, 4:-4]); h.ht = np.where(o <= 4, np.maximum(h.ht, top - o), h.ht)
h.ht[52:65, 0:4] = np.maximum(h.ht[52:65, 0:4], 8)
floor = h.c != '#'; far, (iy, ix) = ND.distance_transform_edt(~floor, return_indices=True); far = cheb(~floor)
h.ht = np.where(floor, h.ht, h.ht[iy, ix] + np.minimum(far, 5)); h.ridges = True; h.settle(); h.wild = far >= 5; h.wet &= (h.ht % 4 == 0) | h.box(*FALL)
for b, n, pts in ((12, 3, ((20, 11), (25, 9), (30, 11), (31, 15), (28, 18), (22, 18), (19, 15))), (8, 3, ((40, 43), (45, 41), (50, 43), (52, 47), (49, 51), (43, 51), (40, 48))), (4, 2, ((27, 82), (30, 82), (32, 85), (32, 88), (28, 89), (26, 86))), (0, 2, ((40, 106), (45, 105), (47, 108), (45, 111), (41, 111)))):
    m = mass(h, b, n, *pts); h.cleared |= m                                                            # knuckles: every bone's got one, and it's never in the middle
h.settle(); h.flight(34, 28, 3, 4, 'bone'); h.flight(24, 64, 3, 4, 'bone'); h.flight(37, 96, 3, 4, 'bone')
h.planks(32, 39, 34, 43, 'pier')
# ---- ribs: a pair to every bend of the road, and a cage of them round the heart
for x, y in ((30, 4), (36, 3), (32, 13), (39, 13), (33, 20), (39, 20), (38, 34), (31, 35), (22, 71), (30, 71), (25, 77), (36, 79), (34, 103), (40, 104), (29, 111), (36, 111)): h.put('pf_whalebone', x, y)
for x, y in ((34, 47), (37, 48), (39, 50), (39, 53), (37, 55), (33, 56)): h.put('pf_whalebone', x, y)
# ---- the top: a nest in the lee of the knuckle, and the rope the climbers left at the head of the stair
for x, y in ((16, 18), (17, 18), (16, 19), (18, 19), (17, 20), (18, 20)): h.tile('tg_straw', (x, y))
h.tile('cv_nest', (17, 19)); h.tile('wr_bones0', (19, 18)); h.tile('wr_bones1', (15, 20)); h.tile('hb_rope', (38, 24), (38, 25)); h.put('hb_barrel2', 39, 23); h.put('fw_brazier', 33, 25)
# ---- the third: Drill Nine.  The hole, the hoist over it, the tip on the edge of the drum, and a line of rail to carry it off
for n, x, y in (('hb_crane', 14, 78), ('hb_salt0', 11, 82), ('hb_salt1', 11, 84), ('hb_salt1', 13, 85), ('lm_gen', 21, 79), ('cv_lamp_on', 20, 81), ('hb_crates4', 18, 87), ('cv_cart_salt', 20, 83), ('cv_cart', 23, 83), ('lm_pylon', 44, 81), ('hb_boxes', 42, 83), ('hb_barrel', 47, 83), ('cv_lamp_on', 35, 94)): h.put(n, x, y)
h.tile('cv_hole', (17, 83)); h.tile('cv_tools', (16, 85))
for x in (18, 19, 20, 21, 22, 23, 24): h.tile('cv_rail_h', (x, 83))
h.tile('lm_cable_h', (18, 80), (19, 80), (20, 80)); h.tile('hb_rope', (43, 86)); h.tile('S_rubble0', (18, 82), (15, 87)); h.tile('S_rubble1', (13, 87), (19, 85))
# ---- what the third drum's hollow left when it went down
h.tile('wr_bones0', (53, 75), (52, 80)); h.tile('wr_bones1', (54, 72)); h.tile('S_rubble1', (54, 78), (57, 83)); h.tile('S_rubble0', (52, 77), (60, 84))
# ---- the trailhead: a stone each, on the way up
for n, x, y in (('S_rock0', 26, 108), ('S_rock1', 25, 109), ('S_rock0', 24, 108), ('S_rock0', 26, 110), ('S_rock1', 24, 110), ('S_rock0', 22, 109), ('S_rock1', 23, 110), ('S_rock1', 27, 109), ('S_rubble0', 25, 111), ('S_rubble1', 23, 109)): h.tile(n, (x, y))
for n, x, y in (('pf_signpost', 28, 4), ('pf_signpost', 6, 55), ('pf_signpost', 28, 116), ('x_boulder_salt', 44, 8), ('x_boulder_salt', 59, 17), ('x_boulder_salt', 21, 44), ('x_boulder_salt', 1, 43), ('x_boulder_salt', 45, 34), ('x_boulder_salt', 51, 84), ('x_boulder_salt', 7, 107), ('x_boulder_salt', 19, 116),
                ('x_dead_bone', 15, 0), ('x_dead_bone', 57, 2), ('x_dead_bone', 11, 21), ('x_dead_bone', 55, 41), ('x_dead_bone', 54, 45), ('x_dead_bone', 11, 73), ('x_dead_bone', 9, 76), ('x_dead_bone', 48, 89), ('x_dead_bone', 50, 91), ('x_dead_bone', 48, 103), ('x_dead_bone', 48, 107), ('x_dead_bone', 39, 57)): h.put(n, x, y)
# ---- who lives here, floor by floor
h.life('SKARMORY', 20, 19, 'stands', face='right', why='on the nest side of the knuckle, watching the stair for anybody with a rope')
h.life('SKARMORY', 20, 4, 'flies', path=[(48, 4), (48, 24), (20, 24)], face='right', why='the other one, going round the rim of the top drum all day')
h.life('ARON', 41, 22, 'stands', face='right', why="at the spring with the big one on the stair; it drinks when that one says so")
h.life('GLIGAR', 20, 61, 'bolts', face='up', why='is meant to be learning to drop off the rim, like the one on the road')
h.life('TYRANITAR', 17, 49, 'sleeps', face='left', why='sleeps by the big water.  Nothing else on this drum has a bed this good, and none of them say so')
h.life('LARVITAR', 20, 48, 'stands', face='down', why='eating the drum, a mouthful at a time, till it wakes')
h.life('BRONZONG', 48, 55, 'stands', face='down', why='hums by the hollow drum, and the drum hums back')
h.life('EXCADRILL', 16, 88, 'stands', face='up', why='has a hole of its own, and it is deeper than theirs')
h.life('ARON', 22, 82, 'grazes', face='down', why='eating the rail as fast as they lay it')
h.life('ARON', 25, 84, 'stands', face='left', why='starting at the other end')
h.life('STUNFISK', 55, 76, 'sleeps', why='was at the bottom of the water when there was some')
h.life('ROGGENROLA', 28, 110, 'sleeps', face='down', why='somebody put it on the pile, and it liked it there')
h.life('GIGALITH', 45, 113, 'sleeps', why='in the last of the sun, storing it up')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
