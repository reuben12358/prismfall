"""Lumen City: the Skyport Terrace (196).

ONE SENTENCE   It's where the city runs out, and they've bolted two iron piers on to the end of it and tied ships to them.
THE BIG THING  Nothing: the air all round.  A tongue of white rock with a garden on it, a pier out to either side with the sky under the grating, and a ship at the end of each.
WHO            People with luggage, two hours early.  Everything that flies for a living, and a rank of it waiting for fares.
SMALL PLACES   1. the taxi rank   2. the luggage, and the dog that's reading it   3. the point where you can sit with your feet over   4. the old rail tunnel, that comes out here into the open air and stops,
               because there used to be more hill   5. the corner by the drop, with somebody's lunch on it
BUILT OF       What the rest of Lumen's built of (Lantern's Concourse): a lit blue hall, and glass.  (Ford, 2027-01-02)
3 and 4 the terrace, 0 the air."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
STEPS['marble'] = tuple(K.P1('lm_stair_' + e) for e in 'lmr')
d = Canvas(40, 36, "'"); A = lambda k, *p: d.area(k, *p)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the rock: the terrace, the bit with the tunnel in it, the corner by the drop
A('.', (13, -1), (27, -1), (28, 8), (26, 14), (28, 18), (28, 23), (26, 26), (27, 29), (26, 37), (14, 37), (13, 30), (14, 26), (12, 23), (11, 19), (14, 14), (12, 7)); A('.', (25, 27), (33, 26), (37, 28), (37, 31), (33, 32), (25, 32)); A('.', (3, 28), (7, 27), (10, 28), (14, 28), (14, 30), (8, 31), (4, 31))
# ---- the way through
B('_', 14, 7, 26, 10); A('_', (17, 10), (23, 10), (24, 13), (27, 17), (26, 22), (23, 25), (23, 37), (17, 37), (17, 25), (14, 22), (13, 17), (16, 13)); A('_', (23, 29), (34, 30), (37, 30), (36, 32), (23, 32)); A('.', (18, 16), (22, 16), (24, 19), (22, 23), (18, 23), (16, 19))
COVER = d.text(); KEY = {"'": 'lm_deep0'}
h = Sketch(40, 36, 60, rock('chalk'), "0-35| 0", COVER, {}, wood=['tr_oak2', 'tr_oak'], water=('auto', 'Still water', 'rejuvenation'), steps='marble')
isles(h, sky="'", n=3, higher=((0, 0, 39, 31),)); on = lambda k: np.isin(h.c, list(k)); h.road(('street', 'pale'), on('_')); h.flight(18, 31, 5, 1, 'marble')
SLAB = themes.TINT['street_pale'][0]; _late = h.late
def late(L):
    """where the paving is whole it goes on the bottom, so that two things can stand on one slab"""
    for y, x in np.argwhere(on('_')):
        v = int(L[1, y, x])
        if v == SLAB or SLAB + 48 <= v < SLAB + 51: L[0, y, x], L[1, y, x] = v, 0
    _late(L)
h.late = late
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
for y, x in np.argwhere(h.ht == 0): ink(0, 'lm_nadir%d' % ((x * 5 + y) % 3) if y == 34 else 'lm_deep%d' % ((x * 7 + y * 3) % 6), (int(x), int(y)))
for y, x in np.argwhere((h.ht > 0) & ND.binary_dilation(h.ht == 0, np.ones((3, 3)))): ink(0, 'lm_deep%d' % ((x * 7 + y * 3) % 6), (int(x), int(y)))
# ---- the piers: iron, with a rail, and gates in the rail where the ships are
def pier(x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): ink(0, 'lm_grate', (x, y)); ink(1, 0, (x, y)); ink(2, 0, (x, y)); h.clear(x, y, x, y)
pier(2, 13, 9, 13); pier(26, 37, 9, 13)
ink(2, 'lm_railing_m', *[(x, 8) for x in (2, 3, 4, 9, 10, 11, 28, 29, 30, 35, 36, 37)], *[(x, 14) for x in (*range(2, 13), *range(27, 38))]); ink(2, 505, *[(1, y) for y in range(8, 15)], *[(38, y) for y in range(8, 15)])
adrift(h, 'lm_airship', 3, 5); adrift(h, 'lm_airship', 31, 5)
h.house('ap_bluehall', 20, 6); part(h, 'glass_tower', 12, 0, [0, 5, 6, 7, 13, 14, 15])                  # Customs, in the Skyport's blue, the same firm as the booking hall down on the top street; and the tower that talks to the ships
# ---- the hill the tunnel used to go through: what's left is a hump with a hole in it
P(('pf_minemouth', 34, 28)); ink(1, 'cv_rail_v', (35, 31)); ink(2, 0, (35, 31)); h.put('cv_gate_shut', 35, 30, base=99); h.tile('cv_barn', (33, 30)); P(('x_boulder_slate', 32, 27), ('hb_boxes', 32, 29))
for n, x, y in (('tr_oak2', 31, 26), ('tr_oak', 28, 26), ('tr_oak', 24, 2), ('tr_oak2', 25, 4), ('tr_oak2', 12, 16), ('tr_oak', 26, 21), ('tr_oak2', 13, 25), ('tr_oak', 15, 28), ('tr_oak2', 24, 26), ('tr_oak2', 9, 28), ('tr_pink', 19, 18)): h.tree(n, x, y)
F = {'r': (5630, 5642), 'm': (5638, 5650, 5646), 'p': (5639, 5651), 'b': (4939,), 'w': (4941,), 'v': (5658, 5646)}
def bed(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile(F[k][(x + y) % len(F[k])], (x, y))
bed('b', 18, 17, 21, 17); bed('w', 18, 22, 21, 22); bed('p', 17, 19, 17, 20); bed('p', 23, 19, 23, 20); bed('m', 14, 31, 15, 31); bed('r', 27, 15, 27, 17)
P(('lm_news', 23, 7), ('lm_viewer', 3, 12), ('lm_mast', 1, 3), ('lm_mast', 9, 4), ('lm_mast', 29, 4), ('lm_mast', 37, 3), ('lm_clock', 25, 7), ('lm_arclamp', 15, 11), ('lm_arclamp', 25, 11), ('lm_arclamp', 15, 18), ('lm_arclamp', 17, 29), ('lm_arclamp', 23, 29), ('lm_bannerlamp', 16, 6), ('lm_bannerlamp', 24, 6),
  ('lm_bench', 15, 17), ('lm_bench', 24, 17), ('lm_bench', 15, 22), ('lm_bench', 24, 22), ('lm_topiary', 18, 24), ('lm_topiary', 22, 24))
# ---- luggage, and freight
P(('hb_boxes', 14, 8), ('hb_boxes2', 14, 10), ('lm_junk0', 16, 9), ('lm_junk3', 16, 10), ('hb_crates4', 28, 13), ('hb_boxes', 33, 12), ('hb_boxes2', 35, 12), ('hb_barrel2', 35, 9), ('hb_barrel2', 36, 9), ('hb_boxes', 9, 12), ('hb_keg', 11, 13), ('hb_keg', 12, 13)); h.tile('hb_rope', (4, 9), (8, 9), (31, 9), (34, 9)); h.tile('hb_bollard0', (3, 9), (30, 9)); h.tile('hb_bollard1', (9, 9), (37, 11))
# ---- lunch, in the corner by the drop
P(('pf_logbench', 6, 28), ('hb_keg', 5, 30))
# ---- who lives here
L = h.life
L('CORVIKNIGHT', 26, 12, 'stands', face='left', why='first in the rank'); L('CORVIKNIGHT', 24, 12, 'stands', face='down', why='second in the rank, and says the first one took his fare'); L('DRIFBLIM', 27, 10, 'stands', face='left', why='third in the rank. Nobody has ever got in')
L('STOUTLAND', 18, 10, 'stands', face='left', why='reads the luggage. It is a slow reader and it has never been wrong'); L('MACHAMP', 10, 11, 'walks', [(6, 11)], face='left', why='loading the Dauntless, four trunks a trip'); L('MACHOKE', 31, 12, 'stands', face='up', why='signing for the lamp glass, with his thumb')
L('MAGNEMITE', 22, 10, 'stands', face='up', why='has been asked to wait outside, because of the compass'); L('EXPLOUD', 21, 8, 'stands', face='down', why='does the departures')
L('CASTFORM', 20, 16, 'flies', [(20, 20)], face='down', why='is the forecast'); L('ALTARIA', 25, 24, 'sleeps', face='left', why='delayed')
L('JUMPLUFF', 30, 18, 'flies', [(36, 20), (33, 23), (36, 17)], face='right', why='has no ticket and is going anyway'); L('HOPPIP', 32, 20, 'flies', [(37, 22), (34, 25), (30, 21)], face='right', why='after it'); L('WINGULL', 5, 18, 'flies', [(9, 16), (6, 22), (2, 20)], face='left', why='has a sandwich'); L('WINGULL', 7, 20, 'flies', [(3, 17), (8, 23), (4, 24)], face='left', why='had a sandwich')
L('EMOLGA', 12, 21, 'bolts', face='left', why="next to the man who watches clouds, and when it goes, it goes straight off the edge"); L('SKARMORY', 34, 34, 'flies', [(30, 34), (38, 33), (36, 35)], face='left', why='turns round and round underneath, on what comes up off the city')
L('PACHIRISU', 7, 30, 'stands', face='left', why="at somebody's lunch"); L('NOSEPASS', 31, 30, 'stands', face='up', why='comes out of the tunnel as far as this, to face north')
L('PELIPPER', 14, 13, 'stands', face='right', why='the post for Skyreach. It is waiting for one more letter'); L('BRAVIARY', 34, 10, 'stands', face='up', why='on the freight, looking at where Skyreach is')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
