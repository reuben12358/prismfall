"""Pyre Keep - Rampart (245).

ONE SENTENCE   Pyre Keep is a wall behind a wall, on the edge of a hole with a fire in it, and it was built so that by the time you get to the door you've been looked at for a hundred steps.
THE BIG THING  The Keep.  You come up out of the rock at its feet, and there's black stone over you; you climb that, and there's more of it, and torches, and the gate.  On the right there is no wall, because
               nobody is coming that way: the ground just stops, the Keep's own fire goes over the edge, and an iron bridge crosses in front of it.
WHO            The garrison, and what it keeps: the drill, the watch, a siege engine that hasn't had anybody to throw things at in years, and a dragon asleep in the only warm place out of the wind.
SMALL PLACES   1. the drill, under the wall; the third one is out of step   2. the Oath-Brazier   3. the engine, and the queue to be thrown   4. the skybridge, and the fall behind it   5. the riddle, between
               two arrow slits, where a sentry could watch you think
0 the caldera, 2 the drill yard, 5 the Rampart."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 33, 25
d = Canvas(W, H, '#'); A = d.area; S = lambda w, *p: d.run('_', w, *p, on='.')
A('.', (2, 7), (26, 7), (26, 17), (2, 17)); A('.', (3, 17), (27, 17), (27, 24), (5, 24), (3, 22)); A('.', (22, -1), (33, -1), (33, 25), (25, 25), (25, 7), (22, 7))
A('~', (28, 9), (33, 9), (33, 25), (28, 25)); d.g[3:10, 28:30] = '~'
# ---- the paving: the Rampart, and the yard below
A('_', (5, 9), (22, 9), (22, 15), (4, 15), (4, 11), on='.'); A('_', (6, 20), (23, 20), (23, 23), (7, 23), on='.'); d.g[15:17, 9:12] = '_'; d.g[15:17, 20:23] = '_'; d.g[10:15, 22] = '_'; d.g[8:12, 13:19] = '='; d.g[23:25, 15:18] = '_'
COVER = d.text(); KEY = {}
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 61, rock('basalt'), "0-24| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
edge(h, 5, (0, 17), (24, 4)); edge(h, 4, (0, 18), (25, 5)); edge(h, 3, (0, 19), (26, 6)); edge(h, 2, (0, 24), (26, 24), (27, 7)); edge(h, 1, (0, 25), (27, 25), (28, 8))
h.ht[:25, 0] = np.maximum(h.ht[:25, 0], 7); h.ht[:, 1] = np.maximum(h.ht[:, 1], 6)
h.settle(); h.rocky |= (h.ht > 0) & (h.ht < 5) & h.box(23, 4, 32, 24) & ~(h.ht == 2) | h.box(23, 4, 27, 16) & (h.ht < 5) | h.box(0, 0, 1, 24)
for x, y, w, n in ((9, 17, 3, 3), (20, 17, 3, 3), (15, 24, 3, 1)): h.flight(x, y, w, n, 'basalt')
MAGMA = RC.vauto('pf', 'Magma', 0)
m = h.two(h.wet) | h.box(28, 2, 29, 9); s = shapes(m)                                                    # the Keep's own fire, over the edge and all the way down
h.raws += [(z, x, y, t) for y in range(3, 10) for x in (28, 29) for z, t in ((0, EARTH4[0][0]), (1, MAGMA + int(s[y, x])), (2, 0))]
for n, x, y, *b in (('gt_wall_e', 2, -2, 5), ('gt_wall_e', 6, -2, 5), ('gt_wall_e', 10, -2, 5), ('gt_wall_e', 14, -2, 5), ('gt_wall_e', 18, -2, 5), ('gt_tower_o', 4, -1, 6), ('gt_tower_o', 15, -3, 6),      # the Keep, and there is more of it behind
                    ('gt_wall_e', 23, -1), ('gt_wall_e', 31, -1), ('gt_wall_e', 2, 3), ('gt_wall_e', 6, 3), ('gt_gate6_e', 10, 0), ('gt_tower_e', 22, 2), ('gt_sluice_e', 27, 0),
                    ('gt_wall_e', 1, 15), ('gt_wall_e', 5, 15), ('gt_wall_e', 12, 15), ('gt_wall_e', 16, 15)): h.put(n, x, y, *b)                                                                      # the Rampart
h.raws += [(0, x, 16, K.P1('cw_face')) for a, b in ((1, 9), (12, 20)) for x in range(a, b)]                                                                                                  # you can lean on the parapet, not stand in it
# ---- the skybridge: iron, and nothing under it but the fire
for y in (12, 13, 14): h.raws += [(z, x, y, t) for x in range(23, 33) for z, t in ((0, K.P1('L_floorpatch_00')), (1, K.P1('lm_grate')), (2, 0))]
for y in (11, 15): h.raws += [(2, x, y, K.P1('qy_rail_' + ('w' if x == 23 else 'm'))) for x in range(23, 33)]
P = K.STAMPS['pf_signpost']['layers']; h.raws += [(2, 28, 13 + j, next(int(P[z][j][0]) for z in (2, 1) if P[z][j][0])) for j in (0, 1)]
# ---- things, and why
for n, x, y in (('pf_beacon', 15, 11), ('wr_ban_ash', 12, 7), ('wr_ban_ash', 19, 7), ('fw_brazier', 5, 8), ('fw_brazier', 11, 8),                                          # the oath-brazier, and the light you're read by
                ('wr_trebuchet', 2, 12), ('x_boulder_basalt', 7, 13), ('wr_rack', 3, 8), ('hb_boxes', 2, 10),                                                              # the engine
                ('fw_brazier', 22, 9), ('hb_keg', 20, 8),
                ('wr_rack', 4, 20), ('wr_rack', 5, 20), ('wr_sacks', 4, 22), ('fw_brazier', 12, 19), ('fw_brazier', 19, 19), ('wr_ban_ash', 14, 22), ('wr_ban_ash', 18, 22), ('hb_crates4', 23, 23), ('hb_keg', 7, 20)): h.put(n, x, y)
for x, y in ((29, 17), (31, 20), (30, 10), (28, 22)): h.put('fw_smoke_a', x, y)
# ---- the garrison
L = h.life
L('BISHARP', 12, 10, 'stands', face='down', why='on guard; does not look round', turns=False); L('BISHARP', 19, 10, 'stands', face='down', why='on guard; does not look round either', turns=False)
L('GARCHOMP', 21, 10, 'sleeps', face='left', why='out of the wind; the garrison walks round it'); L('SALAMENCE', 30, 18, 'flies', [(30, 9), (26, 5), (31, 12), (29, 22)], why='under the bridge and up the other side')
L('GRAVELER', 5, 12, 'stands', face='left', why='volunteered'); L('GRAVELER', 6, 12, 'stands', face='left', why='next')
L('PAWNIARD', 19, 22, 'stands', face='up', why='the drill', turns=False); L('PAWNIARD', 20, 22, 'stands', face='up', why='the drill', turns=False); L('PAWNIARD', 21, 22, 'stands', face='left', why='the drill; out of step'); L('PAWNIARD', 22, 22, 'stands', face='up', why='the drill', turns=False)
L('AGGRON', 20, 21, 'stands', face='down', why='takes the drill')
L('GOLURK', 24, 21, 'stands', face='left', why='was standing here before there was a Keep, so they built round it', turns=False); L('LAMPENT', 17, 14, 'stands', face='down', why='the other rampart lamp')
L('CORVIKNIGHT', 8, 6, 'flies', [(24, 3), (16, 9), (4, 13)], why='brings the letters'); L('LITLEO', 10, 21, 'stands', face='right', why='copying the drill'); L('MIGHTYENA', 6, 10, 'walks', [(12, 14)], why='does its rounds')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
