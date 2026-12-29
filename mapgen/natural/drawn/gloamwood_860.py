"""The Gloamwood (860).  The idea: it's a dark house with lit rooms.  The wood's solid and the clearings are what the light keeps open, one thing in each and lanterns at its door; the paths
between them are only as wide as you are, and none of them goes straight.  The Moth Water runs through the cellar.  0 the low rooms, 4 the middle, 8 the high, where the Great Tree is.

Who lives here: people out of stories, and they're all in.
The small places: the room with three seats and three bowls, and somebody asleep who shouldn't be, and the owners just back; the ring, where Florges and Hatterene and Togekiss meet round the old
stone; the crumbs the lost scout has been dropping, and the Pidgey who've been behind him the whole way; the lantern-keeper's hearth, with the lanterns waiting to go out; and the last lantern, in
hawthorn, where the wood stops."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(108, 64, '#')
R = lambda *p: d.area('.', *p)
# ---- the high rooms: Lind's, the archive stone's, the Tree's, and the seed's; the road goes through one corner of the Tree's
R((3, 11), (7, 8), (12, 9), (14, 13), (12, 18), (20, 17), (23, 20), (18, 24), (11, 22), (7, 19), (3, 17)); R((19, 10), (25, 7), (32, 8), (34, 12), (29, 16), (22, 15)); R((36, 9), (42, 7), (47, 10), (47, 16), (42, 18), (36, 16))
R((49, 10), (56, 8), (64, 10), (67, 5), (68, -2), (74, -2), (75, 6), (79, 10), (80, 17), (74, 21), (62, 20), (56, 22), (51, 19)); R((87, 10), (92, 6), (100, 7), (104, 12), (101, 18), (92, 20), (87, 16))
# ---- the middle: the pond's room, the big one the road crosses, and the botanist's
R((41, 29), (47, 25), (56, 25), (64, 24), (66, 30), (64, 36), (55, 38), (48, 41), (42, 40), (40, 35)); R((62, 25), (72, 23), (82, 25), (88, 30), (86, 35), (78, 38), (72, 40), (68, 36), (62, 34)); R((20, 32), (26, 28), (34, 30), (37, 34), (33, 38), (26, 38), (21, 36))
# ---- the low rooms
R((8, 46), (14, 43), (24, 43), (29, 47), (25, 52), (15, 54), (9, 51)); R((4, 56), (10, 53), (16, 56), (15, 61), (8, 64), (4, 61)); R((46, 53), (52, 49), (60, 47), (70, 46), (72, 52), (62, 55), (58, 60), (51, 62), (46, 59)); R((70, 46), (78, 43), (88, 44), (97, 44), (108, 44), (108, 53), (105, 58), (98, 58), (90, 54), (80, 53), (72, 53))
# ---- the ways between: one person wide, and they wander
def way(*pts, w=2):
    d.run('.', w + 2, *pts, on='#'); return pts
W = [way((12, 13), (17, 12), (22, 12), (31, 12), (37, 13), (46, 13), (52, 16), (60, 17), (70, 16), (80, 14), (88, 13), (95, 13)), way((8, 17), (12, 20), (17, 21)), way((22, 34), (30, 33), (38, 33), (44, 34), (50, 33)), way((31, 34), (30, 40), (31, 45), (26, 48), (16, 48)), way((14, 50), (11, 55), (10, 59)), way((45, 34), (45, 38)), way((55, 52), (62, 50), (70, 50))]
# ---- the Moth Water: under the high rooms, through the pond, and out at the bottom
d.run('~', 3, (49, 25), (51, 28), (53, 31), (52, 35), (47, 38), (47, 47), (42, 49), (38, 52), (36, 56), (38, 60), (36, 68), off=''); d.area('~', (48, 31), (54, 29), (59, 30), (60, 34), (56, 37), (50, 37), (47, 34))
for p in W: d.run('_', 2, *p, off='~')
d.run('_', 4, (71, -3), (71, 8), (69, 14), (71, 20), (70, 28), (73, 34), (76, 40), (76, 46), (86, 48), (97, 47), (112, 48), off='~')
# ---- what's lit grows
G = lambda k, *p: d.area(k, *p, on='.')
G('v', (3, 11), (7, 8), (12, 9), (12, 11), (5, 13)); G('p', (22, 14), (29, 14), (27, 17), (22, 16)); G('"', (36, 9), (42, 7), (47, 10), (46, 12), (37, 12)); G('v', (74, 16), (80, 12), (80, 18), (75, 21)); G('"', (55, 18), (66, 18), (64, 21), (56, 22)); G('v', (90, 15), (100, 15), (103, 13), (101, 18), (92, 20)); G('p', (88, 9), (92, 6), (97, 6), (93, 10))
G('v', (62, 28), (68, 25), (69, 33), (64, 34)); G('p', (78, 26), (84, 26), (88, 31), (86, 35), (80, 34)); G('"', (41, 30), (46, 27), (47, 31), (43, 33)); G('v', (55, 26), (62, 25), (62, 28), (57, 29)); G('v', (21, 36), (28, 35), (30, 37), (26, 39)); G('"', (47, 38), (55, 38), (49, 41)); G('p', (23, 30), (28, 28), (33, 30), (27, 32))
G('p', (9, 45), (15, 43), (22, 44), (17, 47), (10, 48)); G('v', (18, 50), (25, 50), (22, 53), (15, 54)); G('v', (58, 53), (64, 52), (61, 55), (57, 60), (52, 62), (54, 58)); G('"', (78, 50), (88, 50), (92, 54), (80, 53)); G('p', (92, 51), (102, 51), (105, 54), (98, 56), (92, 54)); G('v', (84, 44), (96, 44), (94, 46), (85, 46)); G('v', (4, 58), (8, 56), (8, 62), (4, 61))
d.area('#', (60, 9), (65, 8), (66, 12), (61, 13)); d.area('#', (81, 13), (86, 9), (87, 11), (82, 13)); d.area('#', (33, 43), (36, 46), (35, 50), (31, 48))
G('"', (49, 14), (52, 13), (56, 15), (60, 18), (54, 19), (50, 18)); G('"', (61, 15), (67, 11), (67, 15), (62, 16)); G('p', (74, 5), (76, 8), (79, 11), (78, 13), (74, 14)); G('"', (34, 35), (43, 36), (43, 40), (34, 38)); G('p', (57, 36), (64, 34), (72, 38), (64, 38), (57, 38)); G('v', (46, 54), (52, 53), (50, 60), (46, 59)); G('"', (60, 47), (72, 45), (73, 48), (62, 49)); G('p', (79, 44), (84, 44), (84, 45), (79, 46)); G('v', (99, 44), (108, 44), (108, 45), (99, 45)); G('"', (103, 51), (108, 51), (108, 53), (105, 56))
G('"', (9, 19), (17, 19), (21, 19), (17, 19), (12, 23), (9, 21)); G('"', (12, 55), (16, 57), (14, 61), (12, 60)); G('"', (26, 45), (29, 47), (26, 50), (24, 50)); G('p', (33, 9), (36, 9), (36, 11), (33, 11)); G('p', (36, 15), (46, 15), (45, 17), (38, 17)); G('v', (90, 8), (92, 11), (88, 12)); G('"', (97, 8), (102, 8), (104, 12), (99, 12))
# ---- the wood's blue, but for three stands of the other sort, round the rooms that have something odd in them
d.area('&', (-1, 4), (16, 0), (20, 7), (14, 16), (24, 18), (24, 26), (-1, 26), on='#'); d.area('&', (-1, 44), (10, 42), (32, 46), (34, 58), (20, 66), (-1, 66), on='#'); d.area('&', (86, 0), (108, 0), (108, 24), (88, 24), (82, 12), on='#')
COVER = d.text()
KEY = dict(v='tg_violet', p='tg_pink')
h = Sketch(108, 64, 53, rock('slate'), "0-63| 0", COVER, KEY, wood=['nt_tree_blue'], wood2={'&': ['nt_tree_purp']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
edge(h, 8, (0, 22), (8, 24), (26, 21), (44, 22), (62, 20), (80, 21), (92, 23)); edge(h, 7, (0, 24), (7, 25), (27, 23), (44, 23), (62, 21), (81, 22), (93, 24)); edge(h, 6, (0, 25), (6, 27), (28, 24), (44, 24), (62, 22), (82, 24), (94, 26)); edge(h, 5, (0, 28), (5, 28), (29, 25), (44, 25), (62, 23), (83, 26), (95, 27))
edge(h, 4, (0, 39), (12, 38), (26, 40), (36, 41), (68, 40), (84, 39), (98, 37)); edge(h, 3, (0, 40), (11, 39), (26, 41), (36, 42), (68, 41), (85, 40), (99, 39)); edge(h, 2, (0, 43), (10, 40), (26, 42), (36, 43), (68, 42), (86, 41), (100, 40)); edge(h, 1, (0, 44), (9, 42), (26, 43), (36, 44), (56, 45), (68, 43), (87, 42), (101, 42))
h.ridges = True; h.settle(); h.wild |= (h.ht % 4 != 0) & False; h.wet &= h.c == '~'
h.flight(69, 20, 4, 4, 'slate'); h.flight(74, 40, 4, 4, 'slate'); h.flight(29, 40, 2, 4, 'slate'); h.planks(46, 32, 61, 34, 'pier'); h.put('pf_g_elder', 50, 1)
# ---- the lanterns: one at every door, and none along the paths, which is how people get lost
def lantern(x, y):
    h.put('pf_wlamp', x, y - 2); h.raws += [(2, x + i, y + j, t) for i, j, t in ((-1, 0, 17874), (1, 0, 17875), (-1, 1, 17881), (0, 1, 17882), (1, 1, 17883)) if h.ht[y + j, x + i] % 4 == 0 and not any(a <= x + i < a + w and b <= y + j < b + n for a, b, w, n, _ in h.flights)]
for x, y in ((67, 13), (74, 12), (68, 18), (73, 18), (73, 26), (89, 12), (48, 12), (35, 11), (20, 11), (11, 12), (45, 31), (62, 31), (39, 32), (28, 32), (28, 38), (32, 45), (18, 47), (13, 53), (78, 26), (73, 45), (78, 44), (60, 52), (96, 45), (87, 50)): lantern(x, y)
for n, x, y in (('pf_signpost', 66, 6), ('pf_signpost', 41, 33), ('pf_signpost', 90, 50), ('hb_boat2', 49, 30), ('nt_reed1', 48, 36), ('nt_reed1', 59, 30), ('nt_reed1', 60, 30), ('nt_reed1', 38, 57), ('nt_reed1', 48, 29), ('x_boulder_slate', 54, 26), ('x_boulder_slate', 44, 46), ('x_boulder_slate', 49, 46), ('x_boulder_slate', 35, 52), ('x_boulder_slate', 57, 36)): h.put(n, x, y)
# ---- the Great Tree's front step
h.put('pf_stonebench', 60, 13); h.tile(4941, (53, 13), (54, 13), (59, 13)); h.tile(5639, (55, 13), (53, 14)); h.tile('cv_fung1', (58, 13), (52, 12), (60, 12))
# ---- three seats and three bowls
SEAT = int(K.STAMPS['sh_campfire']['layers'][1][0][0] or K.STAMPS['sh_campfire']['layers'][2][0][0])
h.put('nt_stump_big', 28, 6); h.put('nt_stump', 25, 8); h.tile(SEAT, (22, 10)); h.tile('pf_p_vat_b', (29, 10)); h.tile('pf_p_vat_r', (25, 10)); h.tile('pf_p_vat_y', (23, 10))
# ---- the ring, round the old stone, by the botanist
h.put('pf_roadstone', 40, 9); h.tile('cv_fung0', (38, 8), (42, 8), (37, 10), (43, 10), (40, 7)); h.tile('cv_fung1', (39, 11), (41, 11), (38, 9), (42, 9))
# ---- Lind's shrine, and what's left out at it
h.put('pf_shrine', 14, 45); h.tile('mn_tea', (12, 47)); h.tile('mn_dt_cand', (13, 48)); h.tile(4941, (13, 46), (12, 46), (16, 46)); h.tile(5639, (17, 47))
# ---- a bed of flowers nobody dug, in the furthest room there is
h.tile(5638, (7, 58), (11, 60)); h.tile(4939, (8, 58), (10, 61)); h.tile(5639, (7, 60), (11, 58)); h.tile(4941, (8, 61), (7, 59)); h.tile(5630, (9, 61), (10, 57))
# ---- the hearth: the keeper's hut, his fire, and a row of lanterns filled and ready to go out
h.put('sh_small', 53, 45); h.put('sh_campfire', 48, 52)
for n, x, y in (('pf_lantern', 57, 46), ('pf_lantern', 58, 46), ('pf_lantern', 59, 46), ('hb_barrel2', 52, 49), ('hb_cask', 51, 49), ('nt_log', 47, 56)): h.put(n, x, y)
# ---- the trail of crumbs
h.tile('mn_petals', (68, 50), (66, 50), (64, 50), (62, 50), (60, 51), (58, 51), (56, 52), (54, 53))
# ---- the last lantern of Gloaming, on its post, in hawthorn
h.put('pf_lantern', 93, 51); h.tree('tr_pink', 90, 55); h.tree('tr_pink', 96, 53); h.tree('tr_pink', 100, 54); h.tile(5639, (94, 54), (92, 55)); h.tile(4941, (95, 55), (91, 53))
# ---- where the flowers are, somebody sits
h.put('pf_stonebench', 80, 28); h.put('pf_roadstone', 97, 17); h.put('nt_stump_big', 92, 9); h.tile(4941, (82, 30), (83, 30)); h.tile(5639, (82, 31))
for x, y in ((5, 9), (102, 9), (99, 16), (24, 51), (15, 57)): h.tree('nt_tree_purp', x, y)
for x, y in ((9, 21), (19, 14), (46, 7), (79, 7), (79, 17), (43, 27), (57, 26), (65, 26), (66, 31), (84, 27), (84, 34), (36, 36), (23, 36), (24, 29), (22, 45), (11, 43), (67, 45), (61, 55), (47, 60), (80, 51), (104, 53), (87, 44)): h.tree('nt_tree_blue', x, y)
# ---- who's in
h.life('PICHU', 22, 11, 'sleeps', why='sat in all three of them; this one was just right')
B_ = 'back from their walk'
h.life('URSALUNA', 30, 13, 'stands', face='left', why=B_); h.life('URSARING', 27, 13, 'stands', face='left', why=B_); h.life('TEDDIURSA', 24, 12, 'stands', face='left', why='has found out who')
R_ = 'at the ring, where they meet every dusk, and here it always is'
h.life('FLORGES', 39, 9, 'stands', face='right', why=R_); h.life('HATTERENE', 41, 9, 'stands', face='left', why=R_); h.life('TOGEKISS', 40, 11, 'stands', face='up', why=R_)
h.life('WHIMSICOTT', 51, 7, 'flies', [(60, 4), (62, 9), (54, 2)], why='lives in the top of the Great Tree and is seldom in it'); h.life('KLEFKI', 57, 14, 'stands', face='up', why='has the key to the Great Tree, and won\'t say so')
F_ = 'a moon-moth: round and round over the pond where the real one ought to be'
h.life('FROSMOTH', 56, 29, 'flies', [(58, 34), (51, 36), (49, 31)], why=F_); h.life('FROSMOTH', 52, 37, 'flies', [(48, 33), (54, 28), (59, 33)], why=F_)
P_ = 'has eaten every crumb of the way back'
h.life('PIDGEY', 61, 50, 'stands', face='right', why=P_); h.life('PIDGEY', 57, 53, 'stands', face='right', why=P_); h.life('PIDGEY', 63, 51, 'bolts', face='up', why=P_)
h.life('IMPIDIMP', 11, 47, 'bolts', face='right', why='after the cake that was left at the shrine'); h.life('IMPIDIMP', 12, 48, 'bolts', face='up', why='the same cake')
S_ = 'being fitted for a coat'
h.life('LEAVANNY', 93, 14, 'stands', face='right', why='sews for the whole wood'); h.life('SEWADDLE', 94, 14, 'stands', face='left', why=S_); h.life('SEWADDLE', 95, 14, 'stands', face='left', why='next')
h.life('COMFEY', 81, 30, 'flies', [(83, 32), (86, 30), (82, 27)], why='choosing'); h.life('VOLBEAT', 58, 52, 'sleeps', why='off duty: it goes in one of the lanterns')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
