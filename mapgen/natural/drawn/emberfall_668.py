"""Emberfall (668).  The idea: the fire comes down the mountain in two falls and freezes at the bottom.  Above the shrine it's lava; at the shrine it's ice, and still moving like lava; and it runs
on through what was a village, blue, and out of the other side.  You can walk about on it.
THE BIG THING  Two red streams that go cold halfway down the map and turn into one white river.
Small places: the shrine, in the crook of the two, where red meets blue; the house with the kettle left on, its fire frozen solid in the hearth outside; the one warm bed of ash in the place, and who's
got it; and up between the falls, a Vulpix that can't tell which side it belongs to.
0 the village, 2 the road and the shrine, 6 the shelf the lava crosses, 10 the Cinderhorn's foot."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(68, 54, '#')
# ---- whose wood: burnt where the fire is, ash along the road in, and white where it's been cold longest
d.area('A', (-1, 18), (12, 18), (14, 34), (-1, 34)); d.area('S', (-1, 34), (16, 33), (30, 36), (44, 32), (52, 25), (69, 27), (69, 55), (-1, 55))
# ---- the shelf up between the falls
d.area('.', (11, 8), (18, 7), (30, 6), (46, 7), (55, 7), (58, 10), (54, 13), (40, 14), (28, 15), (20, 16), (15, 15), (11, 12))
# ---- the way in, the shrine's ground, and the village on both banks
d.area('.', (-1, 23), (8, 23), (13, 21), (16, 17), (23, 17), (32, 18), (40, 17), (47, 18), (50, 22), (49, 28), (46, 32), (42, 35), (30, 35), (22, 35), (15, 33), (8, 33), (-1, 32))
d.area('.', (28, 45), (34, 47), (36, 54), (31, 52)); d.area('.', (15, 34), (30, 33), (42, 33), (49, 38), (56, 37), (59, 41), (57, 47), (50, 48), (46, 54), (36, 54), (31, 52), (28, 54), (23, 52), (22, 50), (12, 50), (8, 45), (9, 39))
# ---- the two streams, red
d.run('~', 4, (25, -3), (25, 5), (27, 9), (27, 20)); d.run('~', 3, (45, -3), (45, 4), (42.5, 8), (42.5, 20))
d.area('~', (25, 18), (30, 18), (32, 21), (30, 24), (26, 25), (23, 24), (22, 21)); d.area('~', (41, 18), (45, 18), (48, 21), (46, 25), (42, 24), (40, 21))
# ---- and what they turn into
ICE = lambda *p: d.area('=', *p, off='~')
ICE((23, 24), (30, 23), (30, 27), (32, 30), (37, 32), (40, 29), (41, 23), (47, 24), (46, 28), (43, 32), (39, 36), (39, 40), (43, 44), (46, 50), (46, 55), (37, 55), (36, 50), (33, 46), (32, 41), (32, 35), (28, 33), (25, 29))
# ---- the road, and what's left of the street
d.run('_', 3, (-3, 26), (10, 26), (15, 28), (22, 28), (25, 28)); d.run('_', 3, (31, 26), (35, 26)); d.run('_', 3, (18, 28), (18, 13), (22, 11), (30, 10), (35, 11), off='~'); d.run('_', 2, (35, 11), (47, 10), (54, 10), off='~')
d.run('_', 3, (20, 28), (20, 40)); d.run('_', 2, (20, 41), (18, 45), (13, 46)); d.run('_', 2, (20, 42), (26, 43), (32, 43)); d.run('_', 2, (42, 44), (48, 46), (53, 46))
# ---- what grows: rust by the fire, ash by the road
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (12, 8), (17, 7), (17, 10), (13, 14), (11, 12)); G('r', (31, 7), (40, 7), (40, 9), (36, 9), (31, 8)); G('r', (46, 12), (56, 12), (53, 14), (46, 14)); G('r', (52, 7), (57, 7), (58, 10), (56, 11)); G('r', (30, 13), (35, 13), (33, 16), (30, 16))
G('a', (0, 23), (7, 23), (5, 25), (0, 25)); G('a', (13, 21), (16, 19), (16, 26), (12, 26), (10, 24)); G('a', (0, 29), (6, 29), (13, 30), (16, 32), (8, 33), (0, 32)); G('a', (35, 27), (39, 25), (39, 28), (37, 30), (34, 30))
G('a', (9, 39), (11, 39), (11, 44), (12, 48), (9, 46)); G('a', (41, 38), (49, 38), (49, 40), (46, 42), (43, 42), (41, 40)); G('a', (55, 38), (59, 40), (58, 45), (55, 47)); G('r', (22, 48), (27, 47), (31, 49), (32, 52), (28, 54), (23, 52))
COVER = d.text()
KEY = dict(r='tg_rust', a='tg_ash')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Sketch(68, 54, 61, rock('basalt'), "0-53| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char', 'x_tree_char'], wood2={'A': ['x_dead_ash', 'x_pine_ash', 'x_tree_ash'], 'S': ['x_pine_snow', 'x_dead_ash', 'x_pine_snow']}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'wf_s')], steps='basalt', shade='n', hedge='char', ground=G4)
# ---- the Cinderhorn's foot
edge(h, 10, (0, 5), (9, 3), (22, 0), (33, 1), (49, 0), (58, 4)); edge(h, 9, (0, 6), (10, 4), (21, 1), (35, 2), (49, 1), (57, 5)); edge(h, 8, (0, 8), (11, 5), (20, 2), (31, 3), (48, 2), (56, 6)); edge(h, 7, (0, 10), (12, 6), (18, 4), (31, 5), (47, 4), (55, 7))
# ---- the face the fire comes down
edge(h, 6, (0, 15), (8, 13), (12, 14), (22, 15), (30, 16), (37, 14), (48, 13), (56, 11)); edge(h, 5, (0, 17), (7, 14), (13, 15), (22, 16), (31, 17), (38, 15), (49, 14), (57, 13))
edge(h, 4, (0, 19), (6, 15), (14, 16), (22, 17), (32, 18), (39, 16), (51, 16), (60, 15)); edge(h, 3, (0, 20), (5, 17), (15, 17), (22, 18), (33, 19), (39, 17), (53, 18), (61, 17))
# ---- and the step the ice comes down
edge(h, 2, (0, 33), (12, 35), (24, 34), (30, 36), (41, 35), (50, 32), (58, 30)); edge(h, 1, (0, 35), (11, 37), (17, 36), (25, 35), (30, 37), (42, 37), (51, 35), (59, 32))
h.ridges = True; h.settle(); h.wet = h.c == '~'; h.rocky |= h.ht > 6; h.wild &= h.ht <= 6
FIRE = RC.vauto('pf', 'Magma', 0); LAVA = h.wet.copy(); s2 = shapes(LAVA)
for x, y in h.roles(): h.wet[y, x] = False                                                             # fire doesn't fall like water; it hangs down the face in one piece
h.raws += [(z, int(x), int(y), FIRE + int(s2[y, x]) if z == 1 else G4[y % 2][x % 2] if z == 0 else 0) for y, x in np.argwhere(LAVA) for z in (0, 1, 2)]
COLD = np.zeros((54, 68), bool); COLD[30:] = True; COLD[24:, 52:] = True
h.flight(17, 14, 3, 4, 'basalt'); h.flight(19, 35, 3, 2, 'ice')
def late(L, was=h.late):                                                                                 # below the shrine the rock's iced over
    lo, hi = h.F['rock']['nw'] - 0, K.STAMPS['rk_ice']['layers'][1][0][0]; m = COLD & (L[1] >= lo) & (L[1] < lo + 48); L[1][m] += hi - lo; was(L)
h.late = late
def under(L, was=h.under):                                                                               # and what lies under the white wood is snow
    was(L); m = h.two(h.others[-1][0] & ~h.cl) & ~h.wet if h.others else None
    if m is not None:
        s = shapes(m)
        for y, x in np.argwhere(m): L[0, y, x] = K.P1('wf_s%02d' % s[y, x])
h.under = under; SNOWY = d.g == 'S'
def brush(L, ts, was=h.brush):                                                                           # the undergrowth's the colour of the wood it's in
    was(L, ts)
    for z in (1, 2):
        for i in range(3):
            m = L[z] == h.hedge[i]; L[z][m & (ND.binary_dilation(SNOWY, np.ones((3, 3))) | COLD)] = themes.TINT['hedge_snow'][i]; L[z][m & h.box(0, 17, 16, 33) & ~COLD] = themes.TINT['hedge_ash'][i]
h.brush = brush
# ---- the ice goes over the step the way the fire went over the face: in one piece, and it stopped halfway
B = K.STAMPS['fw_fall']['layers']; FALL = [[B[2][0][i] or B[1][0][i] for i in range(4)]] + [B[1][j] for j in (1, 3, 4)]
for j, y in enumerate((35, 36, 37, 38)):
    for x in range(31, 40): h.raws += [(0, x, y, K.P1('wf_s00')), (1, x, y, 0), (2, x, y, FALL[j][0 if x == 31 else 3 if x == 39 else 1 + x % 2])]
# ---- iron over the lava, with a rail, because somebody once went in
for x0, x1 in ((24, 29), (40, 44)):
    h.clear(x0, 8, x1, 12)
    for x in range(x0, x1 + 1): h.raws += [(z, x, y, K.P1('lm_grate') if z == 0 else 0) for y in (9, 10, 11) for z in (0, 1, 2)] + [(2, x, y, K.P1('qy_rail_m')) for y in (8, 12)]
# ---- the shrine: red on one side of it, blue on the other
h.put('pf_shrine', 33, 20)
for n, x, y in (('cr_blue_e', 32, 18), ('cr_blue_t', 36, 20), ('cr_blue_c', 38, 23), ('cr_blue_c', 32, 29), ('cr_blue_e', 38, 27), ('cr_blue_t', 24, 29), ('cr_blue_c', 47, 28), ('x_boulder_ice', 30, 31), ('x_boulder_ice', 42, 28), ('x_boulder_basalt', 22, 25), ('x_boulder_basalt', 47, 19),
                ('fw_smoke_w', 25, 22), ('fw_smoke_w', 28, 22), ('fw_smoke_w', 43, 22), ('fw_smoke_w', 45, 23)): h.put(n, x, y)
h.tile('gd_crack0', (21, 20), (32, 24), (39, 19), (23, 13), (30, 12)); h.tile('gd_crack1', (20, 22), (33, 18), (31, 15), (48, 24), (39, 12)); h.tile('fw_crack0', (28, 28), (43, 30), (36, 44)); h.tile('fw_crack1', (31, 33), (35, 40), (40, 47)); h.tile('fw_crack2', (38, 34), (39, 51))
# ---- the way in: what people put down when they'd carried it far enough
for n, x, y in (('pf_signpost', 8, 27), ('hb_boxes', 13, 30), ('wr_sacks', 9, 30), ('hb_barrel2', 5, 28)): h.put(n, x, y)
# ---- the street: two houses this side, and a hearth outside with the fire still in it, frozen
h.house('kf_aframe', 13, 44); h.house('kf_flat', 26, 40)
for n, x, y in (('sh_campfire', 15, 47), ('mn_tea', 13, 48), ('pf_well', 23, 44), ('hb_washline', 28, 44), ('fw_wood', 29, 40)): h.put(n, x, y)
h.put('cr_blue_e', 17, 46); h.tile('fw_icy0', (28, 45)); h.tile('fw_icy1', (29, 45), (24, 46)); h.tile('fw_icy2', (30, 45))
# ---- and one over the ice, with a winter's wood stacked that nobody's needed to burn
h.house('kf_aframe', 52, 44)
for n, x, y in (('fw_wood', 55, 43), ('fw_wood', 55, 44), ('fw_wood', 57, 44), ('nr_ruin', 44, 39)): h.put(n, x, y)
h.tile('fw_drift1', (11, 45), (50, 45), (30, 39), (22, 38), (46, 47)); h.tile('wr_frost0', (18, 40), (24, 43), (46, 44), (31, 46)); h.tile('wr_frost1', (15, 46), (22, 46), (48, 43), (54, 46)); h.tile('wr_frost2', (17, 43), (29, 42), (44, 47))
# ---- the warm bed
h.tile('gd_crack0', (26, 49), (28, 51)); h.tile('gd_crack1', (27, 48), (26, 52)); h.put('x_boulder_basalt', 31, 48)
for n, x, y in (('x_dead_char', 14, 8), ('x_dead_char', 21, 6), ('x_pine_char', 38, 6), ('x_dead_char', 48, 7), ('x_pine_char', 57, 10), ('x_dead_char', 31, 13), ('x_dead_ash', 14, 22), ('x_dead_ash', 7, 22), ('x_pine_ash', 12, 23), ('x_dead_ash', 3, 31), ('x_dead_ash', 24, 32), ('x_dead_ash', 46, 29), ('x_pine_snow', 10, 45), ('x_pine_snow', 21, 51), ('x_pine_snow', 48, 40), ('x_pine_snow', 47, 48), ('x_dead_ash', 57, 40)): h.tree(n, x, y)
# ---- who's stayed
h.life('TURTONATOR', 37, 24, 'sleeps', face='right', why='shell to the fire and nose to the ice; it has worked out exactly where')
h.life('MAGMAR', 33, 30, 'stands', face='left', why='breathing on the edge of the ice, to see if it will go back')
h.life('SALANDIT', 21, 25, 'bolts', face='right', why='keeps to the red side')
h.life('SALANDIT', 48, 25, 'grazes', face='left', why='got across, and is not sure about it')
h.life('DARUMAKA', 35, 41, 'walks', path=[(35, 47)], face='down', why='sliding down the river on its back')
h.life('DARUMAKA', 38, 48, 'walks', path=[(38, 42)], face='up', why='walking back up to do it again')
h.life('NUMEL', 25, 51, 'sleeps', face='right', why='in the one warm bed in Emberfall, against the big one')
h.life('NUMEL', 29, 50, 'sleeps', face='left', why='on the other side of the big one')
h.life('SIZZLIPEDE', 20, 46, 'sleeps', face='left', why='went to sleep by the hearth when it was hot, and has not noticed')
h.life('LITWICK', 54, 45, 'stands', face='down', why="the Lampent's; it keeps a light on the step")
h.life('LITWICK', 46, 43, 'grazes', face='left', why='and one to see people off the ice')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
