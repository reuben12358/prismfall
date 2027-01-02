"""Pyre Keep - Rampart (245).

ONE SENTENCE   Pyre Keep is a wall behind a wall, on the edge of a hole with a fire in it, and it was built so that by the time you get to the door you've been looked at for a hundred steps.
THE BIG THING  The Keep.  You come up out of the rock at its feet, and there's a stone wall over you; you climb that, and there's more of it, and torches, and the gate.  On the right there is no wall, because
               nobody is coming that way: the ground just stops, the Keep's own fire goes over the edge, and an iron bridge crosses in front of it.
WHO            The garrison, and what it keeps: the drill, the watch, a siege engine that hasn't had anybody to throw things at in years, and a dragon asleep in the only warm place out of the wind.
SMALL PLACES   1. the drill, under the wall; the third one is out of step   2. the Oath-Brazier   3. the engine, and the queue to be thrown   4. the skybridge, and the fall behind it   5. the riddle, between
               two arrow slits, where a sentry could watch you think
0 the caldera, 2 the drill yard, 5 the Rampart.

WHAT IT IS BUILT OF   Stone, all of it, the same tan stone as the gate down the hill and a good deal more of it: one wall to hold the yard up, one to hold the yard in, and the Keep's own behind that.  There's no clay
               up here; nobody lives in Pyre Keep who doesn't belong to it.
NOBODY ELSE HAS   The stepped tower, right on the edge of the drop, three drums one on top of another.  The Dominar built none of it and will tell you so: the bottom drum was a lighthouse, for ships on the fire."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 33, 25
d = Canvas(W, H, '#'); A = d.area; S = lambda w, *p: d.run('_', w, *p, on='.')
A('.', (2, 7), (26, 7), (26, 17), (2, 17)); A('.', (3, 17), (27, 17), (27, 24), (5, 24), (3, 22)); A('.', (-1, -1), (27, -1), (27, 8), (-1, 8)); A('.', (22, -1), (33, -1), (33, 25), (25, 25), (25, 7), (22, 7))
A('~', (28, 9), (33, 9), (33, 25), (28, 25)); d.g[3:10, 28:30] = '~'
# ---- the paving: the Rampart, and the yard below
A('_', (5, 9), (22, 9), (22, 15), (4, 15), (4, 11), on='.'); A('_', (6, 20), (23, 20), (23, 23), (7, 23), on='.'); d.g[15:17, 9:12] = '_'; d.g[15:17, 20:23] = '_'; d.g[10:15, 22] = '_'; d.g[4:12, 14:19] = '_'; d.g[23:25, 15:18] = '_'
COVER = d.text(); KEY = {}
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 61, rock('basalt'), "0-24| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
edge(h, 5, (0, 17), (24, 4)); edge(h, 4, (0, 18), (25, 5)); edge(h, 3, (0, 19), (26, 6)); edge(h, 2, (0, 24), (26, 24), (27, 7)); edge(h, 1, (0, 25), (27, 25), (28, 8))
h.ht[:25, 0] = np.maximum(h.ht[:25, 0], 7); h.ht[:, 1] = np.maximum(h.ht[:, 1], 6)
h.settle(); h.rocky |= (h.ht > 0) & (h.ht < 5) & h.box(23, 4, 32, 24) & ~(h.ht == 2) | h.box(23, 4, 27, 16) & (h.ht < 5) | h.box(0, 0, 1, 24)
for x, y, w, n in ((9, 17, 3, 3), (20, 17, 3, 3), (15, 24, 3, 1)): h.flight(x, y, w, n, 'basalt')
MAGMA = RC.vauto('pf', 'Magma', 0)
m = h.two(h.wet) | h.box(28, 1, 29, 9); s = shapes(m)                                                    # the Keep's own fire, over the edge and all the way down
h.raws += [(z, x, y, t) for y in range(2, 10) for x in (28, 29) for z, t in ((0, EARTH4[0][0]), (1, MAGMA + int(s[y, x])), (2, 0))]
# ---- three walls, the nearest lowest
def stone(cells, z=2): h.raws += [(z, x, y, max(l[r][c] for l in K.STAMPS[n]['layers'])) for (x, y), (n, c, r) in cells.items()]
def wall(x0, x1, rows, windows=(), ends=(False, False)):
    """stone from column x0 to x1; rows: {y: which row of the wall it is}; windows: (x, y, which of the window pieces' three columns it starts at)"""
    w = {(x + i, y + j): ('stt_wall_windows', c + i, j) for x, y, c in windows for i in (0, 1, 2) for j in (0, 1)}
    stone({(x, y): w.get((x, y), ('stt_wall_w' if x == x0 and ends[0] else 'stt_wall_e' if x == x1 and ends[1] else 'stt_wall_m', 0, r)) for x in range(x0, x1 + 1) for y, r in rows.items()})
wall(2, 19, {0: 0, 1: 1, 2: 1}, [(6, 1, 3), (14, 1, 0)])                                                # the Keep, and there is more of it behind
wall(2, 11, {3: 0, 4: 1, 5: 1, 6: 2}, [(2, 4, 3), (7, 4, 3)])                                           # the Rampart's own, with its arrow slits
stone({(x, 3 + r): p for x, c in zip(range(14, 19), range(5)) for r, p in enumerate([('stt_bridge_land', 0, 0)] + [('stt_arch_wide', c, q) for q in (0, 1, 2)])})      # the door, as wide as three people
wall(24, 26, {0: 0, 1: 1, 2: 1, 3: 2}); wall(31, 32, {0: 0, 1: 1, 2: 1, 3: 2})                           # and where the Keep lets its fire out
stone({(x, y): p for x, c in ((27, 0), (28, 1), (29, 3), (30, 4)) for y, p in ((0, ('stt_wall_m', 0, 0)), (1, ('stt_wall_m', 0, 1)), (2, ('stt_arch_flat', c, 0)), (3, ('stt_arch_flat', c, 1)))})
LOW = {16: 0, 17: 1, 18: 1, 19: 2}; wall(1, 8, LOW, [(3, 17, 3)], ends=(False, True)); wall(12, 19, LOW, [(14, 17, 0)], ends=(True, True))      # the one that holds the yard up
for x in (3, 10):                                                                                       # two towers of the Keep's that go up out of the picture
    stone({(x + c, y): ('stt_wall_m', 0, q) for c in (0, 1) for y, q in ((0, 0), (1, 1), (2, 1))}, 1); stone({(x + c, y): ('stt_tower_round', c, q) for c in (0, 1) for y, q in ((0, 3), (1, 3), (2, 5))})
WAIVE = ((14, 5), (18, 5))                                                                              # the jambs of the door stand on them
for n, x, y in (('stt_tower_round', 12, 1), ('stt_tower_step', 19, -3)): h.put(n, x, y)
# ---- the skybridge: iron, and nothing under it but the fire
for y in (12, 13, 14): h.raws += [(z, x, y, t) for x in range(23, 33) for z, t in ((0, K.P1('L_floorpatch_00')), (1, K.P1('lm_grate')), (2, 0))]
for y in (11, 15): h.raws += [(2, x, y, K.P1('qy_rail_' + ('w' if x == 23 else 'm'))) for x in range(23, 33)]
P = K.STAMPS['pf_signpost']['layers']; h.raws += [(2, 28, 13 + j, next(int(P[z][j][0]) for z in (2, 1) if P[z][j][0])) for j in (0, 1)]
# ---- things, and why
for n, x, y in (('pf_beacon', 15, 11), ('wr_ban_ash', 13, 7), ('wr_ban_ash', 19, 7), ('fw_brazier', 5, 8), ('fw_brazier', 11, 8),                                          # the oath-brazier, and the light you're read by
                ('wr_trebuchet', 2, 12), ('x_boulder_basalt', 7, 13), ('wr_rack', 3, 8), ('hb_boxes', 2, 10),                                                              # the engine
                ('fw_brazier', 22, 9), ('hb_keg', 20, 8),
                ('wr_rack', 4, 20), ('wr_rack', 5, 20), ('wr_sacks', 4, 22), ('fw_brazier', 12, 19), ('fw_brazier', 19, 19), ('wr_ban_ash', 14, 22), ('wr_ban_ash', 18, 22), ('hb_crates4', 23, 23), ('hb_keg', 7, 20)): h.put(n, x, y)
for x, y in ((29, 17), (31, 20), (30, 10), (28, 22)): h.put('fw_smoke_a', x, y)
# ---- the garrison
L = h.life
L('BISHARP', 13, 11, 'stands', face='down', why='on guard; does not look round', turns=False); L('BISHARP', 19, 11, 'stands', face='down', why='on guard; does not look round either', turns=False)
L('GARCHOMP', 21, 10, 'sleeps', face='left', why='out of the wind; the garrison walks round it'); L('SALAMENCE', 30, 18, 'flies', [(30, 9), (26, 5), (31, 12), (29, 22)], why='under the bridge and up the other side')
L('GRAVELER', 5, 12, 'stands', face='left', why='volunteered'); L('GRAVELER', 6, 12, 'stands', face='left', why='next')
L('PAWNIARD', 19, 22, 'stands', face='up', why='the drill', turns=False); L('PAWNIARD', 20, 22, 'stands', face='up', why='the drill', turns=False); L('PAWNIARD', 21, 22, 'stands', face='left', why='the drill; out of step'); L('PAWNIARD', 22, 22, 'stands', face='up', why='the drill', turns=False)
L('AGGRON', 20, 21, 'stands', face='down', why='takes the drill')
L('GOLURK', 24, 21, 'stands', face='left', why='was standing here before there was a Keep, so they built round it', turns=False); L('LAMPENT', 17, 14, 'stands', face='down', why='the other rampart lamp')
L('CORVIKNIGHT', 8, 6, 'flies', [(24, 3), (16, 9), (4, 13)], why='brings the letters'); L('LITLEO', 10, 21, 'stands', face='right', why='copying the drill'); L('MIGHTYENA', 6, 10, 'walks', [(12, 14)], why='does its rounds')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
