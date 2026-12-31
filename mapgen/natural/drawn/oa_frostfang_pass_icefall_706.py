"""Frostfang Pass Icefall (706).
What it is: a waterfall that stopped, all at once, with a boat half way down it.
The big thing: the fall, and the river it was, that you walk up from the way in: over a little one first, that's got steps cut beside it, and then there's the big one, and then you see the boat.
Which way the water goes: it doesn't.
Who's here: a Beartic, sitting at the bottom of the fall with its mouth open.  It was waiting for a fish.  It's still waiting.
The small places: the boat; the row of icicles up on the ledge, and the two that aren't; the ladder somebody brought for getting to the boat, that's about a third long enough; the still pool at the way in, with a Sealeo that came by water.
1 the pool, 3 the river, 6 the ledge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 34, 34
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); Q = lambda k, *p: d.area(k, *p, on='.')
# ---- the way in, and the pool
R((16, 32), (19, 32), (19, 30), (23, 29), (24, 26), (22, 23), (18, 22), (13, 22), (11, 25), (12, 28), (14, 30))
# ---- the river's bed, up to the foot of the fall, and the place the spray used to reach
R((14, 20), (20, 20), (20, 17), (22, 15), (21, 13), (16, 13), (15, 11), (8, 11), (5, 10), (4, 12), (5, 14), (9, 16), (12, 18))
# ---- the ledge
R((18, 10), (22, 10), (25, 9), (28, 8), (28, 5), (24, 5), (20, 7), (18, 7))
floor = d.g == '.'
Q('_', (17, 22), (13, 22), (12, 26), (14, 29), (19, 29), (20, 26)); Q('_', (8, 11), (15, 11), (15, 13), (17, 14), (17, 21), (13, 21), (13, 17), (10, 14)); Q('_', (22, 6), (28, 4), (28, 7), (23, 8))
COVER = d.text()
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Dyed(W, H, 57, rock('slate'), "0-33| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'wf_s')], steps='ice', ground=G4, ease=False)
low = np.ones((H, W), int); low[:21] = 3; low[:12, 17:] = 6
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 6)
def lift(v, *p):
    c = Canvas(W, H, '.'); c.area('#', *p); top[c.g == '#'] = v
lift(9, (-2, -2), (36, -2), (36, 21), (22, 21), (17, 10), (-2, 10)); lift(7, (-2, 10), (3, 9), (3, 18), (-2, 20))
ICE = Canvas(W, H, '.'); ICE.area('#', (3, -2), (22, -2), (21, 6), (17, 7), (17, 12), (8, 11), (3, 9)); ICE.area('#', (8, 17), (14, 19), (17, 19), (17, 23), (12, 23), (8, 26), (5, 21)); ICE = ICE.g == '#'
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor; h.dyed = [(ICE, 'ice')]
bad = floor & (h.ht != low); print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(bad)][:40])
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & ~ICE & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 31, (K.P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
# ---- the falls: the big one, off the top of the map, and the little one
A = K.STAMPS['fw_fall']['layers']
def fall(x0, y0, cols, rows):
    for j, r in enumerate(rows):
        for i, c in enumerate(cols):
            t = [int(A[z][r][c]) for z in range(3)]; t = [v for v in t if v]
            h.raws += [(1, x0 + i, y0 + j, t[-1] if t else 0), (2, x0 + i, y0 + j, 0)]
fall(8, 0, (0, 1, 2, 1, 2, 1, 2, 3), (1, 2, 3, 1, 2, 3, 1, 2, 3, 2, 4)); fall(13, 19, (0, 1, 2, 3), (0, 1, 2, 4))
h.flight(18, 10, 2, 3, 'slate'); h.flight(18, 20, 2, 2, 'slate')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the boat, and as near as anybody's got to it
B = K.STAMPS['fw_boat']['layers']; h.raws += [(2, 10 + i, 4 + j, max(int(B[z][j][i]) for z in range(3))) for j in range(2) for i in range(3)]
P(('lm_ladder', 14, 9), ('hb_boxes', 18, 13), ('fw_sled', 19, 15), ('pf_logbench', 6, 14)); one('hb_rope', (14, 12), (17, 14))
# ---- ice, where the spray reached, and the row of it up on the ledge
P(('cr_clear_t', 20, 6), ('cr_clear_e', 21, 6), ('cr_clear_e', 23, 5), ('cr_clear_t', 24, 4), ('cr_clear_e', 26, 4), ('cr_blue_t', 5, 10), ('cr_clear_e', 4, 11), ('x_boulder_ice', 8, 15), ('x_boulder_ice', 11, 23), ('x_boulder_slate', 20, 26), ('x_boulder_slate', 21, 15)); one('cr_clear_c', (12, 18), (12, 25), (27, 7), (19, 24)); one('cr_blue_c', (17, 23))
one('fw_crack0', (11, 14), (15, 16), (16, 26)); one('fw_crack1', (14, 13), (14, 24), (13, 15)); one('S_rubble0', (20, 17), (19, 28)); one('S_rubble1', (9, 15), (13, 28))
L = h.life
L('BEARTIC', 11, 12, 'stands', face='up', turns=False, why='waiting for a fish to come down.  It was waiting when the fall stopped'); L('CUBCHOO', 10, 14, 'sleeps', face='up', why='got bored'); L('SEALEO', 16, 25, 'stands', face='up', why='came in by water, and now it would like to know where that went')
L('VANILLISH', 27, 5, 'stands', face='down', turns=False, why="one of the row of icicles.  It isn't"); L('VANILLISH', 25, 5, 'stands', face='down', turns=False, why='nor is this one'); L('FROSMOTH', 9, 2, 'flies', [(9, 2), (14, 3), (13, 7), (9, 7)], why='round and round the boat'); L('BERGMITE', 7, 12, 'stands', face='up', why='eating the wall, not the fall: it knows whose that is')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
