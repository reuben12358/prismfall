"""Night Fishing (818): the ladder by the way in to the Barrow Sanctum.
What it is: there's a door in the floor upstairs with sky under it.  This is a smaller one, down here where it's quiet, and they fish in it.
What made it: the same thing that made the other one.  It's worn through.
What's happened since: somebody let a line down one night to see how deep it was, and something took it.
The big thing: a hole in the floor full of stars, and ghosts sat all round it on barrels with their lines in.
Who's here: a Dusclops, who's been here longest and has never caught anything, and it isn't about that.  A Haunter, who's always just had a bite.  A Banette with a good crane and no patience.  A Lampent, doing the light; you have to
keep it low or they won't come.  A Mimikyu who's asleep with its line in.  And what the Banette pulled up last night, tied to a bollard: a Drifloon.  Nobody knows if it's big enough to keep.
0 all of it.
Where things are: the candy's in with the catch, which is mostly stars; the elixir's by the Dusclops, in the dinner; the stone's the one that got away, and came down over by the wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Night Fishing"
W, H = 38, 34; P1 = K.P1
MOVED = {(32, 7): (30, 17), (29, 10): (9, 18), (23, 9): (32, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((6, 12), (10, 9), (16, 9), (17, 7), (28, 7), (34, 8), (34, 12), (32, 15), (33, 20), (29, 23), (24, 23), (23, 25), (22, 27), (23, 29), (22, 32), (17, 32), (16, 29), (17, 26), (16, 24), (10, 23), (6, 20), (5, 16))
sky = A((13, 13), (16, 12), (23, 12), (26, 14), (26, 17), (23, 19), (21, 20), (16, 20), (13, 18))
floor = room & ~sky; d.g[floor] = '.'
d.area('_', (17, 27), (22, 27), (22, 31), (17, 31), on='.')
h = Hung(W, H, 57, rock('basalt'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='n', ground=[[P1('T_f0'), P1('T_f1')], [P1('T_f2'), P1('T_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~room, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[22:] = 2
h.sky = sky; h.ht = np.where(room, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~room
# ---- the sky: where the stars are
STARS = {(15, 14): 2, (18, 13): 1, (21, 14): 4, (24, 14): 5, (16, 16): 5, (19, 16): 2, (22, 17): 1, (25, 15): 4, (14, 17): 1, (17, 18): 4, (20, 19): 5, (23, 16): 2, (18, 15): 5, (21, 18): 2, (15, 18): 4}
h.iron = [(0, int(x), int(y), P1('lm_deep%d' % STARS.get((int(x), int(y)), 0))) for y, x in np.argwhere(sky)]
CR = K.STAMPS['hb_crane']['layers']; h.iron += [(2, 13, 12 + r, int(max(CR[z][r][2] for z in range(3)))) for r in range(3)]                     # the arm of the crane, out over the drop, and the bucket
def late(L, was=h.late):
    was(L)
    for y, x in np.argwhere(floor & ND.binary_dilation(sky, np.ones((3, 3)))): L[0, y, x] = L[0, y, x] or P1('lm_deep0')                        # the sky goes on under the rim
h.late = late
# ---- the ladder's foot, in what light comes down with it
h.raws += [(1, 19, 30, P1('cv_ladder_q')), (1, 19, 31, P1('cv_ladder_q'))] + [(2, x, 31, 505) for x in range(17, 22)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- where they sit, and what they've each brought
P(('hb_crane', 11, 12), ('hb_barrel', 15, 20), ('hb_barrel', 27, 14), ('hb_barrel', 20, 9), ('hb_barrel2', 14, 21), ('hb_barrel2', 29, 13), ('hb_barrel2', 22, 9), ('pf_sigpole', 24, 19), ('pf_sigpole', 17, 8)); T('hb_rope', (12, 18), (28, 16)); T('hb_keg', (11, 18), (25, 21)); T('mn_trunk', (10, 19))
# ---- the catch
T('cr_yellow_c', (30, 15), (31, 16), (29, 17), (31, 18), (30, 18), (32, 17)); P(('cr_yellow_e', 31, 14), ('hb_boxes', 31, 19)); T('cs_shell1', (29, 18)); T('hb_bollard1', (28, 18))
# ---- and the rest of it
P(('cr_grey_t', 8, 11), ('cr_purple_e', 33, 9), ('cr_grey_e', 7, 19), ('nt_boulder', 22, 24), ('cr_purple_e', 26, 9)); T('cr_grey_c', (31, 9), (9, 10), (17, 25)); T('nt_rocks_s0', (7, 14), (24, 8)); T('nt_rocks_s1', (33, 11), (11, 21)); T('S_rubble0', (20, 23), (8, 16), (27, 21)); T('S_rubble1', (28, 10), (13, 22), (21, 26)); T('cv_fung0', (6, 17), (30, 21)); T('mn_dt_cand', (16, 22))
L('DUSCLOPS', 15, 20, 'flies', [(15, 20)], face='up', turns=False, why="has been here longest, and never caught anything.  It isn't about that")
L('BANETTE', 13, 19, face='up', why="has the crane, and no patience.  Winds it up every two minutes to see")
L('HAUNTER', 27, 14, 'flies', [(27, 14)], face='left', turns=False, why="has just had a bite.  It was this big")
L('MIMIKYU', 20, 9, 'flies', [(20, 9)], face='down', turns=False, why="asleep, with a line in.  Something's been pulling on it for an hour")
L('LAMPENT', 19, 17, 'flies', [(22, 15), (17, 15)], why="does the light.  You have to keep it low or they won't come up")
L('DRIFLOON', 29, 16, 'flies', [(29, 16)], face='down', why="last night's.  They've tied it to the bollard while they argue about whether it's big enough to keep")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
