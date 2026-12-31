"""Barrow Sanctum (805).
What it is: there's a door in the floor, and what's under it is sky.
The big thing: the door, and what's happened round it.  The barrow's got a tree on top.  Its roots came down through the roof, a very long time ago, and found the place where there was sky; and as far as a
root knows, that's up.  So they've come into leaf.  There's a lawn round it, under a hill, in the dark.
Which way the air goes: up, out of the floor.  It smells of rain.
Who's here: a Swablu that came up through it and thinks this is down, and another that's come to fetch it; a Combee, because there are flowers; two Phantump that had never seen a lawn; a Trevenant that came
down the roots to see where they went; a Dusclops, looking in.
Small places: the bell on its chain, with two Bronzor learning it; Ysolde's lantern, and by it a cradle for a Plate with no Plate in it, for the Warden who hadn't one; the altar, with half the back of it
down; the lump of rock you have to go round on the way in, so that you don't see any of this till you have.
1 the floor, 4 the altar."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 39, 33
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
# ---- the round of it, and a chapel off either side that aren't a pair
R((13, 15), (26, 15), (28, 17), (29, 21), (28, 25), (25, 27), (14, 27), (11, 25), (10, 21), (11, 17)); R((4, 19), (6, 17), (11, 17), (12, 22), (9, 23), (5, 22)); R((27, 17), (31, 16), (35, 17), (36, 20), (34, 24), (30, 24), (27, 23))
# ---- the altar, up its steps, with a corner gone at the back of it
R((14, 7), (25, 7), (28, 9), (27, 12), (11, 12), (11, 10), (13, 9))
# ---- the way in: a wall in front of you, and round it
R((15, 26), (24, 26), (24, 30), (21, 31), (17, 31), (15, 30)); X((18, 24), (21, 24), (22, 27), (17, 27))
floor = d.g == '.'
# ---- what's grown, and what it's grown round
d.area('=', (15, 15), (22, 15), (26, 17), (26, 21), (23, 24), (17, 24), (13, 22), (12, 19), (14, 17), on='.'); d.area('=', (24, 20), (29, 23), (28, 25), (23, 23), on='.'); d.area('=', (13, 22), (16, 22), (14, 26), (12, 25), on='.'); d.area('_', (17, 17), (21, 17), (23, 18), (23, 20), (21, 22), (18, 22), (16, 20), (16, 18), on='.=')
for y, a, b in ((16, 15, 23), (17, 15, 24), (18, 14, 24), (21, 14, 24), (22, 14, 25), (23, 16, 24)): d.g[y, a:b + 1] = np.where(d.g[y, a:b + 1] == '.', '=', d.g[y, a:b + 1])
COVER = d.text()
h = Rooted(W, H, 59, rock('basalt'), "0-32| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'wf_n'), ('patch', 'gp00_')], steps='basalt', ground=[[K.P1('T_f0'), K.P1('T_f1')], [K.P1('T_f2'), K.P1('T_f0')]], ease=False)
low = np.ones((H, W), int); low[:14] = 4
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 5); top[:14] = 8; top[24:, 14:25] = 4
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True
# ---- the roots: out of the wall, over the floor, and every one of them to the same place
r = Canvas(W, H, '.'); r.run('#', 3, (2, 11), (7, 14)); r.run('#', 2, (6, 14), (11, 16), (14, 18)); r.run('#', 3, (38, 28), (33, 26)); r.run('#', 2, (33, 26), (29, 23), (25, 21)); r.run('#', 2, (6, 32), (11, 28), (14, 26), (15, 24)); r.run('#', 2, (34, 10), (29, 15), (25, 16))
h.root = r.g == '#'; h.settle(); h.over = h.root; h.flat = h.root.astype(int); h.wild[:] = False; h.rocky = ~floor | h.root
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & ~h.root & (far > 3)):
        if far[y, x] > 4 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('F_m%d%s' % (min(3, (int(far[y, x]) - 4) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.flight(17, 12, 5, 3, 'basalt')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the sky, where the floor's worn through
one('gd_sheen2', (17, 18), (21, 17), (19, 20), (16, 19), (22, 19)); one('gd_sheen3', (19, 17), (18, 21), (20, 18), (17, 20), (21, 20))
# ---- what the roots have done about it
h.tree('nt_lime', 14, 16); h.tree('nt_lime', 25, 23)
P(('nt_sapling', 24, 16), ('nt_sapling', 14, 21), ('nt_shrub1', 12, 17), ('nt_shrub1', 23, 21), ('nt_azalea2', 13, 19), ('nt_lily', 21, 14), ('nt_lily', 23, 22), ('nt_lily', 13, 23), ('nt_lily', 27, 22)); one('nt_fern1', (17, 15), (22, 23), (12, 21), (15, 24)); one('gr_clover0', (20, 16), (24, 20), (16, 17), (17, 23)); one('gr_tuft1', (19, 16), (18, 23), (15, 19), (23, 17), (26, 23)); one('mn_petals', (20, 22), (18, 16), (22, 21))
# ---- the altar; the bell; and the lantern, with the chair by it, and the cradle that hasn't got a Plate in it
for n, x, y in (('nw', 18, 7), ('n', 19, 7), ('ne', 20, 7), ('sw', 18, 8), ('s', 19, 8), ('se', 20, 8)): one('mn_dt_' + n, (x, y))
P(('mn_candelabra', 16, 7), ('mn_candelabra', 22, 7), ('mn_statue', 14, 7), ('nr_col', 25, 9), ('nr_colfall', 23, 10), ('nr_ruin', 25, 7)); one('mn_wax', (17, 9), (21, 9), (20, 10)); one('mn_dust0', (13, 10), (24, 9)); one('cv_chain', (7, 17), (7, 18))
P(('pf_lantern', 32, 17), ('lm_cradle_cold', 30, 18), ('pf_stonebench', 33, 20), ('mn_books', 34, 17), ('pf_stonebench', 5, 21), ('fw_brazier', 16, 27), ('fw_brazier', 22, 26)); one('mn_wax', (31, 20), (33, 19)); one('S_rubble0', (10, 19), (29, 21), (17, 29)); one('S_rubble1', (6, 20), (25, 11), (13, 25))
h.raws += [(0, 23, y, K.P1('gp00_00')) for y in (22, 23)] + [(1, 18 + i, 30, K.P1('st_basalt%d' % i)) for i in range(3)] + [(z, 18 + i, 31, (K.P1('F_m3a'), 505, 0)[z]) for i in range(3) for z in (0, 1, 2)]
L = h.life
L('TREVENANT', 31, 21, 'stands', face='left', turns=False, why="came down the roots to see where they went, and hasn't been able to leave"); L('PHANTUMP', 17, 23, 'grazes', why='playing on the lawn: it has never seen one'); L('PHANTUMP', 22, 16, 'stands', face='left', why='playing on the lawn')
L('SWABLU', 20, 18, 'flies', [(20, 18), (23, 15), (18, 14), (15, 18), (18, 21)], why='came up through the door, and thinks this is down'); L('SWABLU', 17, 21, 'flies', [(17, 21), (22, 22), (24, 18), (20, 16)], why='came to fetch the first one')
L('DUSCLOPS', 24, 19, 'stands', face='left', turns=False, why="looking down it.  There's nothing in the Dusclops, either"); L('BRONZOR', 9, 20, 'stands', face='left', why='learning to be a bell'); L('BRONZOR', 8, 21, 'stands', face='right', why='learning to be a bell')
L('LAMPENT', 33, 17, 'stands', face='down', why="keeps Ysolde's lantern lit"); L('COMBEE', 23, 19, 'flies', [(23, 19), (25, 17), (14, 20), (17, 23)], why="there are flowers.  It hasn't thought any further than that")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
