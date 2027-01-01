"""The Reedholms (580).

ONE SENTENCE   It's all river, with long gold reed-beds lying in it like combed hair, and there are nine ways across and no two were made by the same person (one of them wasn't made by a person).
THE BIG THING  The Ebb itself, coming in wide at the top right and going out wide at the bottom left.  Every scrap of land lies the way the water goes: trees at the upstream end, where the silt
               stops, and a tail of reeds behind.  The road goes the other way, across the grain, and has to ask every channel for leave.
WHO            Birds, mostly.  Swanna, Pelipper, Wingull, a Cramorant that's banned from the weir.  Reed-cutters and an eel-man, a smoke hut that every seal for ten miles can smell, and the
               ice coming off the Haul at the east bank to be floated down to Ebbmouth.
THE CROSSINGS  The eel-man's two boards, over his own weir, mended every week.  The parish bridge, with a rail.  Three punts nobody was using and a plank.  The company's iron grating, dead
               straight, the only straight thing here.  The Bibarel's dam, which people just walk over.  A tree that came down.  The cutters' slats.  Two rafts that floated by.  And the oldest:
               stones, out to where Holmsby was.
SMALL PLACES   1. the smoke hut's yard, and who's asleep outside it  2. the reeds half cut, stubble in swaths and the stacks standing  3. the beach at the tail of the south holm, let to a Walrein
               4. Holmsby's boundary stones, going on out into the water where there isn't a Holmsby  5. somebody's hide at the edge of the cove, with a glass on a tripod, trained on a nest
               6. the ice wharf, and the blocks that got away, all the way down the river
0 the holms, 4 the top of the dam."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(110, 90, '~'); R = lambda *p: d.area('r', *p); S = lambda *p: d.area('.', *p); W = lambda *p: d.area('#', *p); P = lambda *p: d.area('~', *p); C = lambda *p: d.area('u', *p, on='r'); Y = lambda *p: d.area('.', *p, on='ru#')
# ---- the shores.  The river comes in at the top right and goes out at the bottom left, and everything in it lies that way
W((-1, -1), (6, -1), (5, 3), (2, 6), (-1, 7)); W((34, -1), (67, -1), (64, 2), (60, 5), (55, 8), (48, 10), (44, 13), (39, 16), (34, 16))
W((93, -1), (111, -1), (111, 40), (107, 35), (108, 28), (105, 24), (106, 17), (104, 12), (105, 7), (99, 4), (94, 2))
W((-1, 14), (8, 14), (9, 18), (7, 22), (8, 26), (5, 30), (2, 35), (-1, 38)); W((-1, 50), (4, 50), (7, 52), (6, 55), (3, 59), (-1, 63)); W((-1, 77), (4, 79), (9, 82), (14, 86), (15, 91), (-1, 91))
W((111, 51), (105, 53), (101, 57), (103, 61), (102, 66), (100, 72), (95, 78), (88, 82), (79, 84), (70, 88), (66, 91), (111, 91))
# ---- the works' bank, under the dam, and the race that comes out of it
S((8, 14), (24, 14), (23, 18), (21, 22), (20, 26), (12, 27), (8, 25)); R((9, 21), (13, 20), (14, 23), (16, 27), (10, 27), (8, 25))
# ---- the bank you come in by from Ebbmouth
R((-1, 38), (6, 37), (12, 34), (19, 31), (25, 30), (28, 32), (27, 36), (25, 40), (22, 44), (17, 48), (14, 49), (12, 47), (10, 50), (4, 51), (-1, 50))
W((22, 30), (27, 30), (29, 32), (27, 35), (23, 35), (20, 32)); S((-1, 41), (8, 42), (12, 42), (17, 40), (22, 37), (25, 36), (26, 40), (22, 42), (16, 45), (10, 47), (-1, 47))
# ---- the breeder's holm: a long one, with a cove in the lee of it
R((62, 9), (63, 12), (58, 18), (51, 25), (46, 28), (43, 31), (37, 31), (35, 28), (38, 22), (42, 19), (44, 14), (50, 11), (57, 10))
W((56, 9), (63, 9), (64, 12), (60, 15), (57, 13)); W((49, 8), (57, 5), (57, 10), (49, 12)); S((40, 21), (45, 19), (46, 24), (44, 27), (43, 31), (39, 31), (41, 26)); P((48, 16), (53, 15), (56, 17), (58, 21), (52, 24), (48, 22), (46, 19)); Y((44, 18), (47, 13), (54, 13), (58, 14), (58, 17), (55, 16), (52, 14), (48, 15), (46, 19))
# ---- the cutters' holm: the big one, because people have been putting it back for three hundred years
R((56, 29), (60, 30), (57, 34), (53, 39), (54, 47), (50, 50), (50, 55), (44, 57), (37, 61), (31, 60), (29, 57), (33, 53), (36, 48), (33, 44), (34, 38), (40, 37), (47, 33))
W((50, 30), (57, 28), (61, 30), (57, 34), (54, 37), (50, 35)); S((34, 37), (40, 37), (43, 36), (52, 36), (54, 40), (54, 47), (46, 46), (40, 47), (36, 46), (33, 42))
# ---- the birds' holm
R((79, 25), (83, 24), (84, 28), (80, 34), (79, 41), (78, 46), (73, 49), (67, 54), (61, 57), (58, 54), (62, 50), (59, 45), (63, 39), (68, 37), (72, 30))
S((59, 43), (63, 42), (67, 38), (71, 37), (74, 38), (79, 36), (79, 40), (76, 44), (68, 47), (65, 51), (62, 51), (61, 47)); Y((74, 31), (78, 30), (79, 33), (76, 36), (72, 37), (70, 36))
# ---- the inlet, that hangs off the shore by its top end
R((107, 9), (106, 14), (102, 18), (100, 24), (94, 27), (88, 31), (86, 28), (90, 22), (91, 16), (97, 11)); W((99, 8), (108, 7), (106, 15), (102, 16), (99, 12))
Y((90, 22), (93, 17), (96, 17), (97, 20), (94, 23), (93, 28), (90, 28))
# ---- the east bank
R((111, 39), (105, 36), (99, 32), (91, 32), (87, 35), (85, 39), (82, 45), (84, 50), (91, 51), (96, 54), (98, 58), (105, 57), (111, 52)); W((94, 31), (99, 31), (106, 36), (111, 39), (111, 43), (108, 42.6), (105, 40.6), (103, 40), (96, 36))
S((85, 38), (90, 37), (96, 38), (104, 42), (111, 42), (111, 48), (100, 48), (92, 49), (87, 49), (83, 48), (82, 43)); Y((90, 32), (93, 32), (93, 39), (90, 39)); Y((97, 48), (100, 48), (103, 54), (102, 57), (98, 57), (98, 53)); W((106, 54), (108, 52), (111, 51.6), (111, 54)); Y((102, 47), (106, 47), (108, 48.4), (105, 50), (101, 49))
# ---- the bank with the veil on it
R((-1, 62), (6, 60), (12, 58), (18, 60), (22, 64), (20, 69), (14, 73), (12, 78), (5, 81), (-1, 79)); S((6, 69), (10, 66), (11, 58), (14, 58), (14, 62), (16, 65), (15, 73), (10, 76), (6, 74)); W((-1, 61), (3, 60), (5, 63), (3, 67), (-1, 69))
# ---- the south holm: the tail of it is a beach, because of who lies on it
R((82, 60), (88, 62), (87, 67), (81, 71), (79, 76), (73, 80), (65, 83), (58, 86), (53, 84), (56, 79), (62, 74), (66, 69), (72, 67), (77, 63)); S((52, 83), (57, 78), (61, 77), (65, 80), (64, 84), (58, 87), (53, 86)); W((80, 59), (88, 60), (89, 66), (84, 68), (80, 64))
Y((68, 67), (71, 67), (71, 72), (75, 74), (74, 77), (69, 74), (66, 72))
# ---- the one between, that's only there to put your foot on
R((76, 53), (80, 55), (77, 59), (72, 62), (67, 64), (64, 62), (70, 58))
# ---- eyots nobody goes to: no two alike, because the river cut every one of them on a different day
R((34, 17), (36, 19), (34, 22), (30, 23), (28, 21), (31, 18)); R((26, 22), (30, 24), (29, 26), (25, 27), (23, 25))
R((73, 14), (75, 17), (70, 21), (67, 25), (60, 28), (58, 25), (64, 21), (67, 16)); Y((68, 17), (72, 16), (71, 19), (67, 21), (66, 19))
R((91, 4), (93, 8), (87, 12), (85, 17), (82, 16), (81, 20), (78, 19), (79, 14), (84, 9)); W((88, 4), (93, 4), (92, 8), (88, 8))
R((49, 63), (53, 66), (46, 71), (41, 76), (34, 79), (31, 76), (37, 71), (42, 65)); P((42, 68), (46, 67), (46, 69), (42, 73), (38, 76), (38, 72))
R((97, 65), (99, 67), (96, 70), (93, 70), (93, 67)); R((90, 71), (92, 73), (90, 77), (86, 78), (87, 73)); R((83, 79), (84, 81), (80, 82), (79, 80))
R((29, 65), (31, 67), (27, 70), (24, 72), (21, 71), (25, 66)); R((36, 83), (38, 85), (33, 88), (29, 91), (23, 91), (27, 86))
R((81, 14), (85, 14), (85, 17), (81, 18)); W((103, 14), (106, 14), (106, 16), (103, 16))
# ---- where it's been cut: straw stubble, a swath at a time, the way a scythe goes
C((34, 53), (39, 50), (50, 48), (50, 53), (43, 55), (33, 58)); C((3, 47), (11, 47), (11, 51), (3, 51))
# ---- the road, holm by holm
d.run('_', 3, (-3, 44), (8, 45), (14, 43), (19, 40), (25, 39), off='~'); d.run('_', 2, (18, 32), (18, 40), off='~#'); d.run('_', 3, (36, 39), (39, 42), (43, 44), (54, 44), off='~'); d.run('_', 2, (41, 31), (42, 27), (43, 23), (45, 19), off='~'); d.run('_', 2, (41, 37), (41, 42), off='~')
d.run('_', 3, (60, 44), (65, 45), (71, 43), (76, 39), (79, 39), off='~'); d.run('_', 2, (92, 33), (91, 36), (88, 40), (88, 42), off='~#'); d.run('_', 3, (85, 39), (86, 42), (90, 45), (98, 46), (105, 44), (112, 44), off='~')
COVER = d.text(); KEY = dict(r='tg_gold', u='tg_straw')
h = Sketch(110, 90, 52, rock('grey'), "0-89| 0", COVER, KEY, wood=['x_tree_snow', 'x_pine_snow', 'x_tree_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='grey', tall=8331, shade='s', hedge='snow', ground=10395)
# ---- the bluff the dam is built into, going down to nothing along the north shore
edge(h, 4, (0, 10), (36, 9), (41, 7), (47, 5), (53, 2), (57, -1)); edge(h, 3, (0, 11), (37, 10), (42, 8), (48, 6), (55, 3), (60, -1)); edge(h, 2, (0, 12), (38, 11), (44, 9), (50, 7), (57, 4), (62, -1)); edge(h, 1, (0, 13), (39, 12), (45, 10), (52, 8), (58, 5), (63, 1), (65, -1))
h.settle(); h.wet &= (h.ht == 0) | (h.ht == 4) & h.box(0, 0, 33, 9)
ICE = h.water
# ---- the dam: Zenith's, in dressed stone, and as straight as a letter from a lawyer
for x in range(0, 35): h.raws += [(0, x, 10, 10395), (1, x, 10, K.P1('qy_lipm%d' % (x % 2))), (2, x, 10, 0)] + [(1, x, y, K.P1('qy_f%dm%d' % (1 if y < 13 else 2, (x + y) % 2))) for y in (11, 12, 13)] + [(2, x, y, 0) for y in (11, 12, 13)]
h.put('fw_fall', 26, 10)
h.put('pf_minemouth', 17, 11); h.raws += [(1, 18, 13, 22778), (2, 18, 13, 0)]
def deck(t, cells, under=None):
    """one piece of timber or iron on each of these squares, and the water it lies over"""
    h.singles = [s for s in h.singles if (s[1], s[2]) not in set(cells)]
    for x, y in cells: h.raws += ([(0, x, y, under or ICE)] if d.g[y, x] == '~' else []) + [(1, x, y, K.P1(t)), (2, x, y, 0)]; h.clear(x, y, x, y)
# ---- 1, the company's grating
for y in range(15, 33): h.raws += [(z, x, y, K.P1('lm_grate') if z == 0 else 0) for x in (17, 18) for z in (0, 1, 2)]
h.clear(17, 15, 18, 32)
# ---- 2, the eel-man's boards, and his weir
deck('bw_h', [(x, y) for x in range(24, 35) for y in (38, 39)])
h.tile('fw_pal_h', (24, 41), (25, 42), (26, 43), (27, 44), (30, 44), (31, 43), (32, 42), (33, 41)); h.put('pf_p_net', 28, 44)
# ---- 3, the punts and the plank
for n, y in (('hb_boat1', 31), ('hb_boat3', 33), ('hb_boat2', 35)): h.put(n, 40, y)
deck('bw_v', [(41, y) for y in range(31, 37)]); h.last = [(41, y, K.P1('bw_v')) for y in range(31, 37)]
# ---- 4, the parish bridge
deck('fw_bridge_n0', [(54, 43), (56, 43), (58, 43)]); deck('fw_bridge_n1', [(55, 43), (57, 43), (59, 43)]); deck('fw_bridge_m0', [(54, 44), (55, 44), (57, 44), (59, 44)]); deck('fw_bridge_m1', [(56, 44), (58, 44)]); deck('fw_bridge_s0', [(54, 45), (56, 45), (58, 45)]); deck('fw_bridge_s1', [(55, 45), (57, 45), (59, 45)])
# ---- 5, the Bibarel's dam
deck('tb_stair_m', [(x, y) for x in range(79, 85) for y in (38, 39)])
for n, x, y in (('nt_birch_h', 79, 37), ('nt_log', 82, 37), ('nt_log', 80, 36), ('nt_birch_h2', 82, 36), ('nt_log', 79, 40), ('nt_birch_h2', 81, 40), ('nt_log', 80, 41), ('nt_log', 82, 41)): h.put(n, x, y)
# ---- 6, the tree that came down
h.put('fw_log_n', 91, 27); [h.put('fw_log_m', 91, y) for y in (28, 29, 30, 31)]; h.put('fw_log_s', 91, 32)
# ---- 7, the cutters' slats   8, two rafts that floated by   9, the stones to Holmsby
deck('fw_stair_l', [(66, y) for y in range(52, 62)]); deck('fw_stair_r', [(67, y) for y in range(52, 62)])
CAKE = 10395; deck('cv_raft_t', [(69, 63), (70, 63)], CAKE); deck('cv_raft_b', [(69, 64), (70, 64)], CAKE); deck('cv_raft_t', [(69, 65), (70, 65)], CAKE); deck('cv_raft_m', [(69, 66), (70, 66)], CAKE); deck('cv_raft_b', [(69, 67), (70, 67)], CAKE)
h.tile('pf_stepstone0', (13, 49), (12, 50), (12, 52), (11, 53), (12, 54), (12, 56)); h.tile('pf_stepstone1', (13, 50), (12, 51), (11, 52), (11, 54), (12, 55), (12, 57))
# ---- things, and why.  The works: shut up since the race froze
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
P(('pf_signpost', 15, 18), ('lm_pylon_off', 14, 11), ('lm_pylon', 20, 11), ('hb_wheelhouse', 31, 8), ('hb_crane', 21, 15), ('lm_gen', 10, 14), ('hb_boxes', 12, 14), ('x_boulder_ice', 24, 16))
# the bank from Ebbmouth: reeds stacked for the thatchers, and the stone where the old way starts
P(('pf_signpost', 8, 42), ('pf_hayrick', 4, 47), ('pf_hayrick', 7, 48), ('fw_sled', 9, 47), ('pf_wlamp', 23, 35), ('fw_stone', 14, 46))
# the eel-man's: his boat, his oilskins, and what he's caught
P(('fw_boat', 26, 47), ('hb_washline', 34, 42), ('pf_wlamp', 35, 35), ('hb_keg', 38, 45), ('hb_keg', 39, 46), ('hb_barrel2', 37, 44))
# the smoke hut
h.house('wb_smoke', 48, 40); P(('pf_signpost', 44, 41), ('fw_smoke_w', 46, 33), ('fw_rack', 43, 36), ('fw_rack', 43, 38), ('hb_fish', 51, 41), ('hb_barrel2', 52, 38), ('fw_wood', 46, 41))
# the cutting: stacks where the swaths finish, the sledge, the punt they take it away in
P(('pf_hayrick', 35, 53), ('pf_hayrick', 38, 54), ('pf_hayrick', 35, 55), ('pf_hayrick', 46, 49), ('pf_hayrick', 48, 50), ('fw_sled', 43, 49), ('hb_boat3', 51, 49))
# the parish bridge has a lamp at each end, because the parish wanted something to show for it
P(('pf_wlamp', 53, 40), ('pf_wlamp', 60, 40), ('hb_boat4', 55, 47))
# the birds' holm: nests; and the poler's stage
h.tile('cv_nest', (74, 32), (77, 34), (71, 35), (78, 31)); deck('bw_h', [(x, 49) for x in (58, 59, 60, 61)]); P(('hb_boat2', 57, 50), ('hb_post1', 57, 48), ('hb_post2', 61, 50))
# the ice wharf
h.house('wb_hut', 97, 42); P(('hb_crane', 83, 44), ('fw_wood', 100, 41), ('fw_brazier', 94, 41), ('pf_wlamp', 86, 35), ('fw_sled', 85, 48))
deck('cv_raft_t', [(x, 45) for x in (78, 79, 80, 81)], CAKE); deck('cv_raft_b', [(x, 46) for x in (78, 79, 80, 81)], CAKE)
P(*[('cr_clear_t', x, y) for x, y in ((79, 44), (80, 44), (79, 45), (89, 46), (90, 46), (91, 46), (90, 47), (91, 47), (89, 47))])
h.tile('fw_floe0', (76, 48), (72, 52), (60, 61), (46, 60), (27, 60), (19, 57)); h.tile('fw_floe1', (74, 50), (63, 58), (54, 60), (31, 63), (22, 60))
# the hollow
P(('x_boulder_grey', 98, 53), ('x_boulder_grey', 101, 53))
# the slide, worn into the bank by the seat of a Buizel
h.tile('fw_ice0', (96, 18), (98, 19), (99, 20), (100, 21)); h.tile('fw_ice2', (97, 18), (97, 19), (98, 20), (99, 21))
# the hide
P(('wr_tent_bone', 54, 10), ('wr_tripod', 57, 15), ('pf_logbench', 53, 13))
# Holmsby: its boundary stones, and they don't stop at the water
P(('fw_stone', 10, 63), ('fw_stone', 15, 66), ('fw_stone', 7, 68), ('fw_stone', 11, 68), ('fw_stone', 13, 73), ('fw_stone', 18, 75), ('fw_stone', 23, 78), ('fw_stone', 29, 80), ('hb_barrel2', 13, 70))
# a punt nobody tied up; and trees that got as far as an eyot on their own
P(('fw_boat', 45, 81), ('cv_nest', 70, 18))
for n, x, y in (('x_pine_snow', 33, 18), ('x_dead_ash', 34, 74), ('x_pine_snow', 48, 63), ('x_pine_snow', 90, 73), ('x_tree_snow', 63, 23), ('x_pine_snow', 86, 28), ('x_dead_ash', 77, 25), ('x_pine_snow', 73, 54), ('x_pine_snow', 26, 66), ('x_pine_snow', 5, 74), ('x_pine_snow', 37, 27), ('x_tree_snow', 95, 53), ('x_pine_snow', 9, 35)): h.tree(n, x, y)
for i, (x, y) in enumerate(((23, 14), (20, 23), (33, 39), (53, 45), (61, 45), (82, 41), (87, 48), (14, 71), (8, 74), (54, 80), (59, 84), (63, 80), (86, 37), (91, 21), (96, 22), (71, 66))): h.put('fw_reeds%d' % (i % 2), x, y)
# ---- who lives here.  Nearly all of them are after fish
L = h.life
# the smoke hut and the weir
L('SEALEO', 49, 42, 'sleeps', face='left', why='outside the smoke hut, on the warm side; knows to the minute when the door opens')
L('BUIZEL', 42, 38, 'bolts', face='right', why='has a fish off the rack in its mouth and has seen you see it')
L('CRAMORANT', 34, 40, 'stands', face='down', why="on the bank over the eel-man's trap, waiting for him to turn round")
L('EELEKTRIK', 28, 43, 'swims', [(26, 41), (29, 40), (31, 41), (29, 42)], face='left', why='far too big for the trap: comes for what is in it')
# the cutting
L('FARFETCHD', 38, 52, 'grazes', face='left', why='going over the stubble for a stalk worth fighting with'); L('FARFETCHD', 36, 51, 'stands', face='right', why='has found one, and wants the other to see')
L('MUDBRAY', 42, 49, 'sleeps', face='right', why='in front of the sledge, until somebody loads it')
# the channel by the bridge
L('SWANNA', 58, 38, 'swims', [(57, 41), (58, 38), (62, 33), (66, 29)], face='down', why='taking them down to look at the bridge'); L('DUCKLETT', 60, 36, 'swims', [(58, 39), (60, 36), (64, 31), (68, 28)], face='down', why='close behind her'); L('DUCKLETT', 62, 34, 'swims', [(60, 37), (62, 34), (66, 30), (70, 26)], face='down', why='second')
L('DUCKLETT', 64, 31, 'swims', [(62, 35), (64, 31), (69, 28), (71, 25)], face='left', why='last, and always will be')
L('SWANNA', 69, 18, 'sleeps', face='right', why="on the nest: hers is the one there's a glass trained on"); L('SWANNA', 71, 17, 'stands', face='left', why='her mate, and he has noticed the glass')
# the birds' holm
L('PELIPPER', 76, 31, 'stands', face='down', why='home with a billful'); L('WINGULL', 76, 32, 'stands', face='up', why='shouting for some of it'); L('WINGULL', 62, 34, 'flies', [(66, 30), (72, 26), (68, 34), (60, 40)], face='right', why='the elder one, gone to get its own')
L('PELIPPER', 74, 34, 'sleeps', face='left', why='on eggs, with her bill shut for once'); L('WINGULL', 72, 33, 'grazes', face='down', why='the other one that is shouting'); L('WINGULL', 52, 58, 'flies', [(46, 60), (50, 66), (57, 62)], face='left', why='looking at what the cutters have turned up'); L('PELIPPER', 80, 54, 'flies', [(72, 48), (84, 56), (90, 62)], face='left', why='coming in with the shopping')
# the dam that wasn't built by anybody with a licence
L('BIBAREL', 78, 41, 'stands', face='right', why='looking his dam over. There is always something'); L('BIDOOF', 88, 37, 'walks', [(88, 40), (86, 40)], face='left', why='fetching a stick from the wood end to the water end, over and over'); L('BIDOOF', 81, 33, 'swims', [(83, 30), (85, 33), (82, 35)], face='down', why='the pond behind the dam is theirs, and this one is enjoying it')
# the wharf, and what got away from it
L('MACHOKE', 88, 48, 'stands', face='up', why='about to have the next block onto his shoulder'); L('SPHEAL', 31, 61, 'swims', [(27, 62), (24, 58), (28, 57)], face='left', why="pushing one of the wharf's lost blocks along with its nose")
# the slide
L('FLOATZEL', 95, 17, 'stands', face='right', why='at the top of the slide she has worn into the bank, waiting her turn'); L('BUIZEL', 102, 22, 'swims', [(102, 25), (100, 26), (101, 23)], face='up', why='has been down it and is coming round for another'); L('BUIZEL', 95, 20, 'grazes', face='right', why='pushing in')
# the works
L('MAGNEMITE', 18, 9, 'flies', [(22, 10), (15, 9)], face='right', why='round the pylon that still has something in it'); L('MAGNEMITE', 23, 12, 'flies', [(20, 10), (24, 9)], face='left', why='the same')
# the beach at the tail of the south holm
L('WALREIN', 56, 82, 'sleeps', face='left', why="it's his beach"); L('SPHEAL', 58, 83, 'sleeps', why='asleep in a heap'); L('SPHEAL', 59, 83, 'sleeps', face='left', why='asleep in the same heap'); L('SEALEO', 59, 81, 'sleeps', face='right', why="it's his beach, she just runs it"); L('SPHEAL', 61, 79, 'grazes', face='left', why='not tired')
# the wide water
L('LAPRAS', 22, 74, 'swims', [(26, 76), (31, 78), (26, 82), (20, 79)], face='right', why='goes round and round where the landing was. It used to carry people over to Holmsby')
L('PSYDUCK', 49, 81, 'swims', [(50, 79), (49, 77)], face='left', why='has been following the empty boat since breakfast'); L('GOLDUCK', 52, 70, 'swims', [(56, 66), (59, 63), (54, 74), (50, 76)], face='up', why='goes down in the deep part and comes up with something')
L('PSYDUCK', 11, 58, 'stands', face='up', why='came over by the stones and has only now thought about going back')
# the breeder's cove
L('MARILL', 50, 17, 'swims', [(53, 18), (54, 21), (50, 20)], face='right', why='up and down the cove'); L('AZURILL', 46, 20, 'stands', face='right', why='on the edge of it, being told that the water is lovely')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
