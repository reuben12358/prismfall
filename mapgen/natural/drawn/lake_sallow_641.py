"""Lake Sallow (641).

ONE SENTENCE   The lake is a hot spring, it's yellow, it has burnt the wood round it in rings, and the only way over is along the crust it has made round the edges of its own pools.
THE BIG THING  The lake, which is round, takes up the middle of the map and runs off the bottom of it.  Crust has grown across it in curves, the way it does round a boiling pot, and cut it into
               pools, each its own colour: orange where it's hottest, yellow, and plain water where it has cooled.  You walk on the crust.  Behind it the geyser's steps go up the corner, a pool to a step.
WHO            Whoever likes a hot bath: Pansear in the one pool that's cool enough, Numel in the one that isn't.  Whoever eats what doesn't.  And the queue for a ferry that isn't coming.
SMALL PLACES   1. the ferry stage on the west shore, with the queue   2. the bath, and the monkeys in it   3. the end of the spur, and what's left of who walked to the end of the spur
               4. the herbalist's yard, where the last green is   5. the sulphur diggers' camp on the east shore   6. the wharf for Lantern Isle, along the whole foot of the lake
0 the lake and its shores, 2 and 4 the geyser's steps, 3 the dead geyser the cave is in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 56, '#'); A = d.area; C = lambda w, *p: d.run(':', w, *p)
# ---- the rings: red inside the green, bone inside the red
A('D', (24, -1), (52, -1), (50, 6), (47, 9), (54, 14), (64, 17), (72, 18), (77, 26), (77, 38), (74, 47), (67, 57), (12, 57), (12, 52), (9, 46), (0, 44), (4, 38), (4, 34), (24, 12))
A('B', (28, 5), (34, 4), (44, 5), (52, 9), (60, 13), (68, 20), (73, 28), (72, 40), (67, 50), (63, 57), (26, 57), (27, 52), (20, 50), (12, 43), (16, 36), (24, 34), (24, 14))
# ---- the west shore and the way down the lakeside to the cave
A('.', (-1, 21), (3, 21), (6, 22), (9, 20), (13, 21), (16, 18), (24, 18), (23, 34), (28, 42), (33, 42), (34, 51), (29, 51), (22, 49), (15, 50), (11, 47), (12, 43), (25, 43), (27, 40), (21, 34), (13, 34), (10, 37), (5, 36), (-1, 37))
# ---- the ferry side
A('.', (53, -1), (69, -1), (72, 2), (76, 4), (75, 8), (69, 10), (66, 14), (58, 16), (53, 13), (50, 8), (52, 4))
# ---- the east shore
A('.', (62, 19), (67, 20), (71, 24), (75, 26), (76, 32), (73, 36), (73, 41), (68, 43), (64, 42), (60, 34))
# ---- the geyser's steps, and the pools on them
A('.', (4, 7), (8, 3), (19, 2), (22, 4), (18, 9), (5, 9)); A('.', (5, 8), (9, 8), (9, 11), (4, 11)); A('.', (3, 12), (22, 11), (22, 17), (12, 18), (4, 17)); A('.', (6, 18), (12, 18), (11, 22), (6, 22))
A('~', (12, 4), (16, 4), (18, 5), (18, 7), (16, 8), (16, 9), (13, 9), (11, 7)); d.g[9:12, 13:16] = '~'; A('~', (13, 11), (18, 12), (20, 13), (20, 16), (17, 16), (15, 14), (12, 14)); d.g[15:19, 17:20] = '~'
# ---- the lake
A('~', (17, 18), (24, 18), (29, 13), (36, 9), (46, 9), (55, 12), (62, 17), (65, 25), (66, 34), (63, 42), (61, 47), (63, 57), (31, 57), (33, 52), (34, 47), (31, 41), (24, 35), (21, 28), (22, 24), (20, 21))
# ---- the crust, in curves
A(':', (36, 24), (40, 21), (45, 22), (48, 26), (48, 32), (42, 35), (36, 33), (34, 29))
C(3, (18, 28), (22, 30), (27, 28), (32, 25), (37, 27)); C(3, (47, 28), (52, 28), (57, 25), (60, 20), (61, 15), (60, 12)); C(3, (56, 26), (60, 30), (67, 29))
C(3, (42, 34), (43, 40), (40, 45), (42, 50), (43, 53)); C(2, (40, 44), (34, 45), (30, 41)); C(2, (67, 38), (61, 39), (56, 36), (50, 37), (46, 33)); C(2, (34, 26), (33, 21), (36, 17), (40, 16))
A(':', (43, 50), (46, 46), (50, 46), (51, 50), (48, 52), (43, 54)); A(':', (64, 20), (67, 21), (69, 28), (68, 36), (69, 41), (64, 43), (65, 36), (66, 28)); A(':', (21, 30), (24, 33), (31, 41), (34, 47), (33, 52), (30, 52), (30, 45), (22, 35)); C(2, (20, 22), (21, 25), (20, 28)); A('~', (17, 18), (25, 18), (25, 22), (21, 22), (17, 20)); A(':', (52, 27), (56, 27), (56, 30), (52, 30))
for x, y in ((32, 27), (55, 28), (65, 26), (65, 31), (47, 32), (24, 34), (24, 35), (24, 36), (38, 45), (32, 45), (33, 46), (42, 45), (20, 29)): d.g[y, x] = ':' if d.g[y, x] == '.' else d.g[y, x]
# ---- the roads in
R = lambda w, *p: d.run('_', w, *p, on='.'); R(3, (-2, 28), (8, 28), (13, 27), (18, 28)); R(4, (60, -2), (60, 5), (61, 9), (60, 13)); R(2, (32, 48), (28, 46), (24, 46), (21, 45), (17, 46))
# ---- grass: straw by the water, rust behind it, green where the steam doesn't reach
G = lambda k, *p: d.area(k, *p, on='.')
G('a', (13, 21), (20, 18), (20, 26), (16, 25)); G('r', (2, 21), (13, 20), (14, 25), (8, 26), (4, 25)); G('a', (12, 30), (19, 30), (23, 35), (12, 35)); G('r', (-1, 31), (7, 31), (11, 35), (9, 37), (-1, 37))
G('r', (10, 47), (17, 47), (21, 51), (12, 51)); G('a', (22, 47), (30, 48), (32, 52), (22, 52)); G('"', (63, -1), (72, -1), (78, 6), (74, 7), (66, 4)); G('r', (66, 6), (76, 6), (70, 11), (65, 11)); G('a', (62, 12), (68, 10), (66, 15), (62, 16)); G('r', (50, 6), (54, 5), (54, 13), (50, 10)); G('a', (57, 10), (60, 11), (60, 16), (57, 15))
G('a', (30, 45), (32, 45), (33, 52), (29, 52)); G('a', (68, 21), (72, 24), (74, 29), (69, 30)); G('r', (70, 30), (77, 29), (75, 36), (71, 35)); G('a', (68, 39), (74, 39), (73, 43), (66, 44)); G('r', (4, 11), (10, 12), (7, 16), (3, 17)); G('"', (4, 6), (9, 2), (11, 6), (9, 9), (4, 9))
COVER = d.text(); KEY = dict(r='tg_rust', a='tg_straw')
h = Sketch(80, 56, 60, rock('sand'), "0-55| 0", COVER, KEY, wood=['nt_lime', 'nt_olive', 'nt_lime'], wood2={'D': ['nt_tree_red', 'nt_pine_red'], 'B': ['x_dead_bone', 'x_dead_ash', 'x_dead_bone']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='sand')
edge(h, 1, (0, 17), (6, 18), (13, 17), (22, 16), (24, 13), (27, 9), (29, 4), (31, -1)); edge(h, 2, (0, 16), (6, 17), (13, 16), (21, 15), (23, 12), (26, 8), (28, 3), (30, -1))
edge(h, 3, (0, 10), (4, 11), (10, 10), (18, 9), (21, 6), (24, 3), (26, -1)); edge(h, 4, (0, 9), (4, 10), (10, 9), (17, 8), (20, 5), (23, 2), (25, -1))
mass(h, 0, 3, (11, 38), (14, 35), (17, 34), (22, 34), (25, 36), (27, 38), (27, 43), (11, 43))
h.ridges = True; ridge = (h.ht > 0) & h.box(9, 33, 30, 44); h.rocky |= ridge; h.wild &= ~ridge; h.others = [(m & ~ridge, v) for m, v in h.others]
odd = (h.c == '~') & ~h.two(h.wet); h.rocky |= odd; h.c[odd] = ':'                                      # a corner too thin to be water is crust
h.settle(); h.wet &= (h.ht < 3) | h.box(0, 0, 24, 12); h.flight(7, 17, 3, 2, 'sand'); h.flight(5, 10, 3, 2, 'sand')
h.put('pf_minemouth', 21, 40); h.raws += [(1, 22, 42, 22778), (2, 22, 42, 0)]
h.planks(36, 53, 56, 55, 'pier'); h.planks(21, 23, 24, 24, 'pier')
hot = Canvas(80, 56, '.'); hot.area('o', (24, 28), (33, 28), (42, 34), (42, 46), (28, 43), (20, 34)); hot.area('o', (0, 0), (22, 0), (22, 17), (0, 17)); hot.area('b', (59, 20), (67, 18), (67, 28), (59, 28)); hot.area('b', (28, 48), (44, 49), (52, 51), (66, 50), (66, 58), (28, 58))
h.dyes = {'y': h.wet & (hot.g != 'b'), 'r': ND.binary_erosion(h.wet & (hot.g == 'o'), np.ones((3, 3)))}
# ---- things, and why
for n, x, y in (('pf_signpost', 8, 25), ('pf_signpost', 18, 25), ('hb_boat2', 25, 23), ('hb_post1', 25, 21), ('hb_crates4', 11, 25), ('pf_logbench', 14, 25), ('hb_boxes', 15, 23),                                       # the ferry stage: a boat nobody will row, and the luggage
                ('cs_wrock0', 11, 8), ('fw_smoke_a', 11, 6), ('fw_smoke_a', 11, 4), ('fw_smoke_a', 10, 5), ('x_boulder_sandstone', 8, 3),                                        # the geyser
                ('fw_smoke_a', 27, 20), ('fw_smoke_a', 47, 14), ('fw_smoke_a', 52, 19), ('fw_smoke_a', 50, 42), ('fw_smoke_a', 56, 45), ('fw_smoke_a', 59, 33),
                ('pf_shrine', 40, 22), ('pf_wlamp', 38, 22), ('pf_wlamp', 47, 25), ('pf_wlamp', 42, 34), ('pf_wlamp', 58, 23), ('pf_wlamp', 59, 11), ('pf_stonebench', 42, 25),                                 # lamps where the crust forks
                ('wr_bones0', 39, 15), ('wr_bones1', 40, 16), ('hb_buoy', 41, 18),                                                                                                   # the end of the spur
                ('pf_signpost', 57, 7), ('gl_shed', 54, 4) if 0 else ('gl_shed', 66, 1), ('nt_shrub1', 66, 8), ('nt_shrub1', 68, 8), ('nt_shrub1', 66, 10) if 0 else ('hb_barrel2', 70, 6), ('hb_dyeline', 63, 7), ('hb_keg', 65, 6),   # the herbalist
                ('hb_washline', 66, 20), ('pf_logbench', 65, 25), ('hb_barrel2', 65, 22),                                                                                             # the bath
                ('wr_tent_w', 70, 31), ('x_boulder_sandstone', 68, 34), ('x_boulder_sandstone', 70, 35), ('cv_cart', 69, 33), ('cv_tools', 68, 32), ('wr_firering', 69, 30), ('hb_boxes', 73, 33),   # the diggers
                ('pf_signpost', 19, 44), ('cv_lamp_on', 25, 41),
                ('pf_signpost', 47, 50), ('hb_posts2', 35, 53), ('hb_boat1', 37, 51), ('hb_boat3', 53, 51), ('hb_crates4', 50, 53), ('hb_barrel2', 55, 52), ('hb_buoy', 41, 53), ('pf_wlamp', 45, 51), ('hb_posts3', 57, 53)): h.put(n, x, y)      # the wharf
for n, x, y in (('x_dead_bone', 18, 22), ('x_dead_ash', 15, 20), ('x_dead_bone', 18, 31), ('x_dead_ash', 14, 32), ('x_dead_bone', 30, 49), ('x_dead_ash', 24, 49), ('x_dead_bone', 69, 24), ('x_dead_ash', 72, 27), ('x_dead_bone', 70, 41), ('x_dead_ash', 67, 41), ('x_dead_bone', 63, 14), ('x_dead_ash', 73, 40), ('x_dead_bone', 66, 47), ('x_dead_ash', 64, 51), ('x_dead_bone', 68, 53), ('x_dead_ash', 70, 43), ('x_dead_bone', 48, 8), ('x_dead_ash', 26, 13), ('nt_pine_red', 72, 48), ('nt_tree_red', 70, 50), ('nt_pine_red', 72, 19), ('nt_tree_red', 69, 18), ('x_dead_bone', 29, 9),
                ('nt_tree_red', 9, 22), ('nt_pine_red', 5, 23), ('nt_tree_red', 3, 32), ('nt_pine_red', 9, 33), ('nt_tree_red', 13, 47), ('nt_pine_red', 17, 48), ('nt_tree_red', 73, 29), ('nt_pine_red', 74, 23), ('nt_pine_red', 72, 37), ('nt_tree_red', 51, 10), ('nt_pine_red', 53, 7), ('nt_pine_red', 9, 13), ('nt_tree_red', 21, 3), ('nt_lime', 6, 13), ('nt_lime', 4, 20), ('nt_olive', 73, 8), ('nt_lime', 64, 1), ('nt_olive', 5, 6), ('nt_lime', 54, 1) if 0 else ('nt_olive', 71, 1)): h.tree(n, x, y)
# ---- who lives here
L = h.life
L('SLOWPOKE', 13, 27, 'sleeps', face='right', why='has been in the ferry queue longest; it was awake when it joined'); L('PSYDUCK', 14, 22, 'stands', face='left', why='the smell gives it a headache, and so does everything')
L('PANSEAR', 61, 23, 'swims', [(62, 23)], face='down', why='up to its neck in the one pool that is bearable'); L('PANSEAR', 63, 25, 'swims', [(62, 25)], face='up', why='the same, with its eyes shut'); L('PANSEAR', 62, 21, 'swims', [(62, 22)], why='the youngest, being told not to splash'); L('PANPOUR', 65, 24, 'stands', face='left', why='was told to wait its turn')
L('NUMEL', 33, 34, 'swims', [(34, 35), (35, 37), (33, 36)], why='thinks this one is just right'); L('NUMEL', 37, 40, 'swims', [(36, 38), (36, 41)], why='so does its mate')
L('MANDIBUZZ', 38, 17, 'stands', face='left', why='sits where people run out of crust'); L('VULLABY', 36, 17, 'grazes', why='hers; wants that skull')
L('SALANDIT', 68, 26, 'walks', [(68, 30), (67, 33)], why='trotting after the big one'); L('SALANDIT', 65, 31, 'stands', face='up', why='licking the crust')
L('MASQUERAIN', 44, 13, 'flies', [(50, 15), (55, 18), (49, 20), (42, 14)], why='low over the yellow, after Surskit'); L('SURSKIT', 47, 17, 'swims', [(51, 17), (51, 21), (47, 19)], why='skating, and being followed')
L('DUCKLETT', 58, 52, 'swims', [(59, 53), (61, 53), (61, 51)], why='three in a line where the water has cooled: first'); L('DUCKLETT', 59, 51, 'swims', [(58, 52), (60, 53), (61, 52)], why='second'); L('DUCKLETT', 60, 50, 'swims', [(58, 52), (59, 54), (61, 53)], why='third, and always will be')
L('DRIFLOON', 13, 6, 'flies', [(15, 3), (18, 5), (15, 7)], why='rides up on the steam and comes down again'); L('CAPSAKID', 68, 7, 'stands', face='left', why='the herbalist grows it, or it lets her think so'); L('CAPSAKID', 65, 9, 'stands', why='the other one'); L('BUNEARY', 7, 23, 'bolts', why='as far in as a green thing will come')
L('SANDSHREW', 71, 38, 'grazes', why="digs for the diggers' sandwiches")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
