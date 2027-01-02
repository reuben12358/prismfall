"""The Weeping Fen (648).
What it is: the rain falls up here, so the water's at the top.  The fen has climbed out of its own bed, all of it, a drop at a time, and gone and sat on the hill, on top of the chapel; and down where the
fen was there's mud, and boats lying on it, and a jetty to nowhere.
The big thing: the hill with the lake on it, full to the brim and held in by nothing, and the dry bed going all the way round.  You walk round the bottom of a lake to get up to it.
Who lives here: people with nowhere else, on straw, on what's still above water of a chapel floor; and whatever else is waiting or climbing.  Wooper going up the steps to where the pond went.  A Palpitoad
that won't leave the last pool.  One of the candles in the chapel nobody lit.
The small places: the chapel, one tower standing, in the Choir's yellow stone, with the lake where its great window was (Ford, 2027-01-02: real stone; it was grey bricks by a script, under a painted tower); the ferry stage with its boats on the mud; the peat fire in the lee of the hill; the bell at the last pool; the boat that went up with the rain and came down
in a tree.  0 the bed, 2 the bank, 4 the water."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 74, 56
def shape(*pts): return Canvas(W, H, '.').area('#', *pts)
# ---- the bed the water used to lie in, all the way round, with its two dead creeks; and the bank above it
bed = shape((13, 13), (16, 12), (25, 12), (32, 9), (42, 8), (50, 11), (59, 11), (63, 15), (64, 20), (70, 20), (71, 26), (65, 28), (64, 33), (66, 39), (66, 47), (60, 52), (46, 54), (30, 54), (17, 53), (8, 50), (5, 44), (8, 38), (9, 32), (8, 27), (3, 26), (2, 21), (5, 19), (11, 19))
mid = shape((9, 14), (15, 11), (25, 11), (31, 7), (43, 5), (50, 10), (60, 10), (67, 13), (67, 17), (73, 18), (74, 28), (68, 30), (67, 33), (69, 39), (69, 48), (62, 54), (47, 57), (30, 57), (14, 55), (5, 52), (2, 44), (5, 38), (6, 33), (5, 29), (-1, 28), (-2, 19), (4, 16), (8, 17))
hill = shape((31, 13), (44, 11), (51, 14), (55, 19), (54, 26), (57, 33), (58, 41), (55, 47), (47, 50), (42, 51), (32, 51), (23, 49), (20, 44), (21, 36), (24, 31), (21, 26), (22, 20), (26, 15))
top = shape((33, 16), (44, 15), (48, 17), (52, 21), (51, 27), (52, 33), (53, 40), (50, 44), (43, 47), (42, 48), (32, 48), (28, 46), (25, 42), (26, 36), (28, 31), (25, 26), (26, 22), (29, 18))
d = Canvas(W, H, '#'); d.g[bed] = '.'
R = lambda *p: d.area('.', *p)
R((17, -2), (24, -2), (25, 4), (24, 12), (17, 12), (16, 5)); R((51, -2), (59, -2), (60, 4), (57, 11), (52, 11), (51, 5))
# ---- the mud
d.area('_', (15, 13), (25, 13), (32, 9), (42, 8), (50, 11), (58, 11), (62, 16), (63, 21), (69, 21), (70, 25), (64, 27), (63, 33), (65, 40), (64, 46), (59, 51), (46, 53), (30, 53), (18, 52), (9, 49), (7, 44), (10, 38), (10, 32), (9, 26), (4, 25), (3, 22), (6, 20), (12, 20), (12, 15), on='.')
d.g[hill] = '.'
d.run('_', 3, (20, -2), (21, 4), (20, 10)); d.run('_', 3, (55, -2), (56, 4), (54, 9))
# ---- the water on the hill
d.area('~', (33, 19), (44, 17), (48, 20), (50, 24), (49, 28), (50, 34), (51, 39), (48, 43), (43, 45), (33, 45), (29, 43), (27, 41), (28, 36), (30, 31), (29, 27), (28, 23))
# ---- the chapel floor, what's still above it
d.area('=', (33, 26), (41, 26), (42, 30), (42, 38), (40, 41), (39, 41), (39, 45), (36, 45), (36, 41), (34, 40), (32, 38), (33, 35), (32, 32), off='')
# ---- the last pools
d.area('~', (12, 43), (16, 42), (19, 45), (18, 48), (14, 49), (11, 47)); d.area('~', (60, 30), (62, 30), (64, 33), (63, 36), (60, 36), (59, 33))
# ---- what grows on a lake bed, and on the bank above it
G = lambda *p: d.area('r', *p, on='_.'); T4 = lambda *p: d.area('"', *p, on='.')
G((4, 21), (10, 20), (11, 23), (5, 25)); G((9, 27), (12, 28), (14, 34), (11, 38), (9, 36)); G((7, 44), (10, 40), (11, 47), (14, 50), (10, 50)); G((64, 21), (70, 21), (70, 26), (64, 27)); G((60, 26), (64, 28), (63, 30), (59, 30)); G((61, 46), (65, 43), (64, 47), (60, 51), (57, 51)); G((28, 11), (41, 9), (43, 11), (32, 13), (28, 14)); G((20, 50), (30, 52), (30, 54), (18, 53))
T4((16, 4), (19, 3), (19, 9), (17, 9)); T4((22, -2), (24, -2), (25, 4), (24, 9), (22, 9)); T4((51, -1), (54, -1), (54, 7), (52, 8), (51, 5)); T4((58, 0), (60, 4), (58, 9), (57, 9), (57, 4)); T4((26, 22), (28, 22), (28, 27), (30, 31), (28, 34), (26, 27)); T4((50, 28), (52, 29), (53, 40), (50, 43), (51, 36))
COVER = d.text(); KEY = dict(r='tg_straw')
h = Sketch(W, H, 60, rock('grey'), "0-55| 0", COVER, KEY, wood=['nt_tree_purp'], water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'E_floorpatch_'), ('patch', 'S_floorpatch_')], steps='grey', shade='g')
h.ridges = True
h.ht[~bed] = 1; h.ht[~mid] = 2; h.ht[hill] = 1
h.raise_(2, shape((32, 14), (44, 12), (50, 15), (54, 20), (53, 26), (55, 33), (56, 41), (53, 46), (46, 49), (42, 50), (32, 50), (25, 48), (22, 43), (23, 36), (26, 31), (22, 26), (23, 20), (27, 16)))
h.raise_(3, shape((32, 15), (44, 14), (49, 16), (53, 20), (52, 26), (54, 33), (54, 41), (51, 45), (45, 48), (42, 49), (32, 49), (27, 47), (24, 43), (24, 37), (27, 31), (24, 26), (25, 21), (28, 17)))
h.raise_(4, top); h.settle()
h.flight(19, 10, 3, 2, 'grey'); h.flight(53, 9, 3, 2, 'grey'); h.flight(35, 47, 5, 4, 'grey')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the chapel, in the yellow stone the Choir built everything in: the back wall with its great window out, and the lake in the window; the side walls as far as they still go; the door, that held; the west
# tower whole and the east one not
POOL = RC.vauto('pf', 'Cave Pool', 0); wet_ = h.two(h.wet)
def st(name, c, r, x, y, z=1, shut=False):
    """one square of the yellow stone, standing in the water or out of it"""
    t = max(K.STAMPS[name]['layers'][q][r][c] for q in range(3))
    if z == 1: h.raws += ([(0, x, y, POOL)] if wet_[y, x] else []) + [(1, x, y, t), (2, x, y, 505 if shut else 0)]
    else: h.raws.append((z, x, y, t))
def away(x, y0, y1, side):
    """a wall running away from you, and its face where it's broken off"""
    for y in range(y0, y1 + 1): st('stt_wall_v2' if side == 'w' else 'stt_wall_v', 0, 0 if y < y1 - 1 else 1 if y == y1 - 1 else 2, x, y)
for i in range(5):                                                                                   # the window: five across and as high as the wall ever was
    for r in range(3): (i in (0, 4) or r == 0) and st('stt_arch_wide', i, r, 35 + i, 22 + r, shut=True)
for x, c in ((31, 0), (32, 1), (33, 2), (34, 3)): st('stt_wall_ruin', c, 0, x, 23); st('stt_wall_ruin', c, 1, x, 24)
for x, c in ((40, 4), (41, 5), (42, 2), (43, 6)): st('stt_wall_ruin', c, 0, x, 23); st('stt_wall_ruin', c, 1, x, 24)
for x in range(31, 44): st('stt_wall_m', 0, 2, x, 25)
away(31, 26, 30, 'w'); away(31, 33, 36, 'w'); away(43, 26, 28, 'e'); away(43, 31, 33, 'e'); away(43, 36, 39, 'e')
for j, r in enumerate((0, 1, 2, 3, 4, 3, 4, 5)):                                                       # the west tower
    for c in (0, 1): st('stt_tower_round', c, r, 31 + c, 37 + j)
for x in (33, 34, 40):
    for r in range(3): st('stt_wall_m', 0, r, x, 42 + r)
for i in range(5):                                                                                     # the door
    for r in range(3): st('stt_arch_wide', i, r, 35 + i, 42 + r, 1 if i in (0, 4) else 2, i in (0, 4))
for c in (0, 1): st('stt_wall_ruin', c + 1, 0, 41 + c, 42); st('stt_tower_round', c, 4, 41 + c, 43); st('stt_tower_round', c, 5, 41 + c, 44)      # the east tower, what there is
for r, x, y in ((1, 44, 43), (0, 45, 44), (1, 43, 41)): st('stt_rubble', 0, r, x, y)
st('stt_rubble', 0, 0, 32, 31, 2)
for x in range(35, 40): st('stt_bridge_land', 9, 0, x, 21, shut=True); st('stt_bridge_land', 9, 0, x, 41, 2)          # what runs along the top of both
P(('lm_statue', 36, 26), ('mn_candelabra', 35, 28), ('mn_candelabra', 39, 28), ('nr_col', 34, 30), ('nr_col', 40, 30), ('nr_col', 40, 35), ('nr_colfall', 45, 41), ('pf_stonebench', 34, 38), ('wr_sacks', 40, 38))
h.tile('tg_straw', (33, 33), (34, 33), (40, 33), (41, 33), (33, 37), (34, 37))
# ---- the way in
h.planks(36, 44, 38, 46, 'pier')
# ---- the ferry stage and its boats
h.planks(22, 12, 28, 13, 'pier'); P(('pf_signpost', 23, 4), ('hb_posts2', 29, 12), ('hb_boat1', 24, 15), ('hb_boat3', 30, 9), ('pf_wlamp', 22, 9))
# ---- what's left of the walk they used to have over the wet.  It went in the stove, mostly
for b in ((19, 12, 21, 18), (18, 21, 19, 24), (15, 34, 17, 36), (24, 52, 32, 53), (53, 11, 55, 17), (56, 20, 57, 21), (60, 38, 62, 44)): h.planks(*b, 'pier')
P(('nt_log', 17, 19), ('hb_posts2', 13, 31), ('hb_post1', 59, 36), ('hb_post1', 63, 40), ('hb_post1', 23, 50))
# ---- the bell, at the last pool
P(('pf_bellpost', 11, 41))
# ---- the peat fire: out of the wind under the hill, a tent, and a boat for a windbreak
P(('wr_tent_w', 60, 17), ('wr_firering', 58, 24), ('pf_logbench', 56, 25), ('nt_log', 60, 21), ('pf_glow', 58, 23), ('hb_boat4', 61, 23), ('hb_washline', 60, 14), ('hb_barrel2', 63, 19))
# ---- the rest of the fleet: buoys, a net somebody hung to dry and needn't have
P(('hb_boat2', 12, 25), ('hb_buoy', 14, 29), ('hb_buoy', 9, 22), ('hb_buoy', 38, 10), ('hb_buoy', 57, 48), ('pf_p_net', 26, 10), ('hb_boat2', 50, 52), ('x_boulder_grey', 36, 10), ('x_boulder_grey', 14, 39), ('x_boulder_grey', 21, 32), ('x_boulder_grey', 65, 36), ('x_boulder_grey', 58, 34), ('x_boulder_grey', 48, 9), ('nt_deadtree', 5, 23), ('hb_posts2', 5, 20))
# ---- the one that went up with the rain
h.tree('nt_tree_purp', 67, 42); adrift(h, 'hb_boat3', 67, 40)
T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
T('nt_tree_purp', (45, 47), (29, 45), (26, 40), (46, 16), (31, 17), (62, 27), (6, 46), (15, 5), (57, 1), (12, 51), (60, 49), (24, 25), (50, 30))
L = h.life
L('WOOPER', 37, 50, 'walks', [(37, 50), (37, 46)], face='up', why='going up the steps to where the pond went'); L('WOOPER', 36, 51, 'walks', [(36, 51), (36, 47)], face='up', why='going up the steps behind the first one'); L('WOOPER', 38, 52, 'walks', [(38, 52), (38, 48)], face='up', why='last, and stopping to look at things'); L('QUAGSIRE', 40, 46, 'stands', face='down', why='at the top already, waiting for the three of them')
L('PALPITOAD', 61, 33, 'swims', [(61, 33), (61, 31), (62, 34)], why="won't leave the last pool; goes round it"); L('BARBOACH', 14, 45, 'swims', [(14, 45), (16, 46), (14, 47)], why='in the pool under the bell, with less room every week')
L('DUCKLETT', 47, 24, 'swims', [(47, 24), (47, 32)], face='down', why='following the swan round the chapel'); L('DUCKLETT', 47, 22, 'swims', [(47, 22), (47, 30)], face='down', why='following the swan round the chapel'); L('SWANNA', 47, 27, 'swims', [(47, 27), (47, 35)], face='down', why='round the chapel, the way they always went round the island')
L('LITWICK', 35, 31, 'stands', face='right', why='there were two candles; nobody has counted lately'); L('WEEZING_1', 35, 35, 'flies', [(35, 35), (39, 35), (39, 32), (35, 32)], why='breathes in the bad air over the beds and lets out clean')
L('MISDREAVUS', 15, 24, 'stands', face='right', why='crying along with the pools; she does the high part')
L('TOXEL', 57, 22, 'sleeps', face='right', why='in the warm, where the tender can keep an eye on it')
L('DRIFLOON', 45, 30, 'flies', [(45, 30), (52, 24), (58, 16), (52, 24)], why='going up with the rain'); L('DRIFLOON', 27, 32, 'flies', [(27, 32), (22, 22), (26, 12), (22, 22)], why='going up with the rain')
L('GOOMY', 27, 24, 'grazes', face='right', why='on the brim, being rained on from underneath'); L('GOOMY', 27, 25, 'stands', face='right', why='on the brim, being rained on from underneath')
L('GULPIN', 67, 23, 'sleeps', face='left', why='full of something it found in the creek')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
