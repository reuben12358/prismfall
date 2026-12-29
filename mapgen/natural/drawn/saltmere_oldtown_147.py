"""Saltmere, Old Town (147).

One sentence: a quarter built like a theatre, with the Playhouse for a stage, the square for a pit, and everybody's front window a box.
The big thing: the horseshoe.  The terrace the Playhouse stands on comes down round both sides of the square, so that wherever you go in the Old Town you're walking along a row of seats.
Small places: the Playhouse steps, with the carpet down; the churchyard where the actors are, still getting flowers; the travelling players' wagons; the blossom garden, where the lamplighter starts his round; the scene yard; the
Ropewalk; and the raft in the bay with a stage on it, and an audience in boats.
Heights: 0 the sea.  2 the Ropewalk.  3 the pit.  5 the Playhouse terrace and the two arms of the horseshoe.  7 the street under the Players' Gate."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 72, '.'); P = lambda *p: d.area('_', *p); C = lambda *p: d.area('=', *p); G = lambda *p: d.area('.', *p)
d.area('~', (-1, -1), (89, -1), (89, 7), (-1, 7)); d.area('~', (-1, 61), (89, 61), (89, 73), (-1, 73))
P((39, -1), (47, -1), (47, 13), (39, 13))                                                              # the Players' Causeway
# ---- the street under the gate; the terrace; the pit; the Ropewalk
C((0, 14), (87, 14), (87, 17), (60, 18), (0, 18)); P((37, 14), (49, 14), (49, 18), (45, 20), (45, 23), (48, 26), (51, 30), (51, 36), (47, 36), (47, 31), (44, 27), (41, 24), (41, 20), (37, 18))
C((9, 18), (12, 18), (12, 27), (11, 34), (8, 34), (9, 27)); C((67, 18), (70, 18), (70, 24), (74, 29), (75, 36), (72, 36), (71, 30), (67, 25)); P((0, 35), (19, 35), (19, 33), (36, 33), (87, 35), (87, 38), (72, 39), (62, 40), (54, 38), (14, 39), (9, 42), (0, 41)); C((0, 41), (9, 41), (9, 45), (7, 48), (0, 48))
C((45, 22), (52, 21), (58, 23), (67, 23), (67, 25), (57, 25), (52, 23), (47, 24)); C((74, 28), (78, 26), (84, 27), (85, 31), (80, 33), (75, 32))                                 # through the garden; the players' camp
P((15, 40), (60, 40), (61, 45), (59, 49), (54, 50), (40, 50), (36, 53), (24, 53), (17, 50), (14, 45), (13, 42))
C((0, 57), (24, 56), (27, 54), (33, 54), (36, 56), (60, 55), (56, 51), (62, 51), (70, 53), (72, 57), (87, 57), (87, 61), (0, 61)); C((64, 51), (72, 53), (77, 50), (80, 45), (83, 45), (80, 51), (73, 55), (66, 55))
G = lambda *p: d.area('p', *p, on='.')                                                               # petals
G((50, 26), (56, 25), (63, 26), (64, 31), (58, 28), (52, 29)); G((51, 20), (58, 20), (64, 21), (63, 23), (54, 22)); G((71, 46), (77, 45), (76, 49), (70, 51)); G((13, 10), (20, 10), (20, 13), (13, 13)); G((1, 21), (8, 21), (8, 23), (1, 22))
COVER = d.text() + '''
// hedges and beds
30| 0 hhhhhhh
20| 13 hh
31-33| 11 h
20-21| 36 hhh
30-33| 62 h
28-29| 73 h
33| 78 hhhhhhh
45| 63 hhh
46| 67 hhhh
47-50| 86 h
54-55| 37 hh
54| 24 hh
43| 13 h
12| 13 ff 18 ff
12| 65 ff
24| 53 ff 60 ff
27| 55 fff
55| 25 ff 35 ff
52| 74 ff
'''
KEY = dict(f=[5638, 5650, 5646], p=[6886, 6886, 6878])
h = Sketch(88, 72, 65, rock('bone'), "0-71| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='bone', sand='Sand shore_2')
h.road(('auto', 'Saltmere Cobbles', 'pf'), (h.c == '=') | (h.c == '_')); h.road(('street', 'warm'), h.c == '_')
edge(h, 7, (0, 18), (14, 19), (26, 18), (36, 19), (50, 18), (62, 19), (76, 18)); edge(h, 6, (0, 19), (13, 20), (27, 19), (35, 20), (51, 19), (61, 20), (77, 19))
edge(h, 5, (0, 48), (7, 46), (9, 43), (11, 39), (13, 38), (62, 40), (65, 42), (70, 43), (79, 42)); edge(h, 4, (0, 49), (8, 47), (10, 44), (12, 40), (14, 39), (61, 41), (64, 43), (69, 44), (80, 43))
edge(h, 3, (0, 50), (16, 51), (23, 52), (26, 53), (35, 52), (38, 51), (46, 50), (60, 48), (62, 45)); edge(h, 2, (0, 60), (18, 61), (40, 60), (54, 61), (70, 60)); edge(h, 1, (0, 61), (17, 62), (41, 61), (53, 62), (71, 61))
h.settle(); at = h.roles(); line = np.zeros((72, 88), bool)
for x, y in at: line[y, x] = True
h.wet = ((h.c == '~') & ((h.ht == 0) | (h.ht == 7))) & ~line; h.green &= False
paved = lambda k: ND.binary_dilation(h.c == k, np.ones((3, 3)))
h.raws += [(0, x, y, 28451 if paved('_')[y, x] else RC.vauto('pf', 'Saltmere Cobbles', 0)) for x, y in at if paved('_')[y, x] or paved('=')[y, x]]
for x, y, w, n in ((9, 18, 3, 2), (41, 19, 4, 2), (67, 19, 3, 2), (22, 38, 10, 2), (58, 38, 3, 2), (28, 53, 5, 1), (55, 50, 3, 1), (56, 61, 3, 2)): h.flight(x, y, w, n, 'bone')
for x in range(88):
    if not 37 <= x <= 48:
        for j, p in enumerate(('cw_top', 'cw_face', 'cw_base')): h.put(p, x, 7 + j)
h.put('gt_gate6', 37, 7)
for n, x, y in (('th_aj', 1, 14), ('th_ab', 5, 14), ('th_k', 9, 13), ('th_q', 22, 14), ('th_b', 25, 13), ('th_f', 29, 14), ('sp_books', 34, 13), ('th_c', 52, 14), ('th_l', 56, 14), ('th_j', 61, 13), ('wh_f', 70, 14), ('th_n', 75, 13), ('th_d', 79, 13), ('th_t', 83, 13), ('th_h', 86, 14),
                ('th_o', 2, 34), ('th_a', 5, 35), ('th_u', 14, 35), ('th_e', 17, 34), ('pf_playhouse2', 27, 33), ('th_ah', 39, 34), ('th_s', 41, 34), ('th_t', 45, 35), ('sp_cost', 54, 35), ('cv_little', 59, 34), ('th_z', 65, 34), ('th_w', 68, 35),
                ('th_ag', 3, 46), ('th_af', 5, 46), ('th_q', 54, 46), ('th_aa', 64, 50), ('th_ai', 67, 52), ('th_ae', 3, 56), ('th_ac', 8, 56), ('th_d', 14, 55), ('th_s', 17, 56), ('sp_cafe', 20, 56), ('th_ak', 41, 56), ('th_k', 44, 56), ('wh_d', 51, 56),
                ('th_r', 73, 56), ('th_f', 78, 56), ('th_ad', 82, 56), ('th_l', 86, 56)): h.house(n, x, y)
# ---- the carpet, down the steps and across the pit
def carpet(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile('lm_carpet_' + ((('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
carpet(26, 34, 28, 37); carpet(26, 40, 28, 42); carpet(58, 35, 60, 36)
sun = K.STAMPS['lm_sun']['layers']; h.raws += [(1, 25 + i, 43 + j, sun[z][j][i]) for z in range(3) for j in range(5) for i in range(5) if sun[z][j][i]]          # the sun in the floor, at the end of the carpet, where everybody stands
h.raws += [(z, x, y, K.P1('lm_carpet_' + ('w' if x == 26 else 'e' if x == 28 else 'c')) if z == 2 else 0) for x in (26, 27, 28) for y in (38, 39) for z in (1, 2)]
for x0, x1, y in ((41, 44, 3), (41, 44, 17), (13, 24, 36), (34, 45, 36), (57, 61, 36), (18, 24, 40), (34, 56, 40), (3, 9, 57), (23, 37, 57), (63, 69, 57)):                       # the bunting
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
h.tile('hb_rope', (5, 59), (19, 59), (30, 59), (44, 59), (52, 59))                                                             # coils
# ---- signs and lamps
for n, x, y in (('pf_signpost', 24, 33), ('pf_signpost', 61, 34), ('pf_signpost', 39, 15), ('pf_morris', 22, 41), ('gl_lamp', 40, 3), ('gl_lamp', 45, 3), ('gl_lamp', 40, 17), ('gl_lamp', 45, 17), ('gl_lamp', 12, 36), ('gl_lamp', 33, 36), ('gl_lamp', 46, 36), ('gl_lamp', 56, 36), ('gl_lamp', 62, 36), ('gl_lamp', 25, 40), ('gl_lamp', 33, 40), ('gl_lamp', 17, 40),
                ('gl_lamp', 2, 57), ('gl_lamp', 10, 57), ('gl_lamp', 22, 57), ('gl_lamp', 38, 57), ('gl_lamp', 62, 57), ('gl_lamp', 70, 57), ('gl_lamp', 53, 19), ('gl_lamp', 66, 24), ('gl_lamp', 71, 27), ('gl_lamp', 8, 26), ('lm_banner', 19, 34), ('lm_banner_w', 34, 34), ('mn_palm', 25, 33), ('mn_palm', 31, 33),
                # the churchyard; the scene yard; the garden
                ('gl_graves', 0, 21), ('hb_rugline', 13, 22), ('sh_crates', 12, 26), ('hb_boxes', 17, 23), ('hb_crates4', 13, 32), ('mn_harp', 16, 30), ('hb_boxes', 36, 24), ('sh_crates', 35, 27),
                ('lm_statue', 57, 20), ('pf_stonebench', 53, 25), ('pf_stonebench', 60, 25), ('pf_well', 49, 21), ('hb_washline', 62, 28), ('nt_azalea1', 50, 27), ('nt_azalea2', 60, 30), ('nt_azalea1', 51, 31),
                # the players' camp
                ('wr_tent_r', 76, 23), ('wr_tent_b', 81, 23), ('pf_wagon', 84, 28), ('sh_campfire', 78, 28), ('hb_washline', 80, 31), ('wr_supply', 74, 25), ('hb_dyeline', 71, 21), ('pf_wagon', 82, 36), ('pf_planter2', 77, 36),
                # the pit
                ('pf_logbench', 18, 43), ('pf_logbench', 18, 46), ('pf_logbench', 21, 48), ('pf_logbench', 34, 50), ('pf_logbench', 37, 45), ('pf_logbench', 26, 50), ('pf_stall3', 42, 42), ('pf_stall4', 45, 45), ('lm_kiosk', 42, 47), ('hb_boxes', 50, 41), ('pf_planter1', 34, 41), ('pf_planter1', 40, 41), ('hb_barrel2', 56, 45),
                # the Ropewalk and the landing
                ('hb_crates4', 28, 58), ('hb_barrels', 47, 57), ('hb_post1', 4, 58), ('hb_post1', 54, 58), ('pf_stall2', 33, 55), ('hb_fish', 63, 58), ('hb_barrel2', 70, 50), ('pf_stonebench', 66, 60), ('pf_stonebench', 77, 59), ('hb_cask', 11, 56),
                ('hb_boat1', 52, 64), ('hb_boat3', 62, 65), ('hb_boat2', 51, 67), ('hb_wheelhouse', 58, 64), ('hb_boat4', 62, 68), ('hb_boat1', 73, 66), ('hb_buoy2', 80, 67), ('pf_seastack', 4, 65), ('ck_boulder', 9, 69), ('pf_seastack2', 83, 68), ('ck_boulder', 46, 69), ('hb_buoy2', 14, 66), ('hb_boat2', 6, 3), ('hb_boat4', 30, 2), ('hb_boat1', 55, 3), ('hb_buoy2', 24, 4), ('hb_buoy2', 66, 3), ('pf_seastack2', 76, 1), ('ck_boulder', 14, 1)): h.put(n, x, y)
h.planks(56, 63, 58, 64, 'pier'); h.planks(54, 65, 61, 68, 'pier')
h.planks(27, 66, 34, 69); h.put('wr_tent_b', 31, 65); h.put('lm_banner_w', 27, 66); h.put('lm_banner', 30, 66)                                       # the floating stage, and the house is full
for n, x, y in (('hb_boat1', 23, 65), ('hb_boat2', 22, 68), ('hb_boat3', 25, 70), ('hb_boat4', 29, 70), ('hb_boat1', 33, 70), ('hb_boat2', 36, 68), ('hb_boat3', 37, 65)): h.put(n, x, y)
h.trees('nt_blossom', (13, 11), (18, 11), (64, 11), (50, 24), (56, 25), (62, 24), (52, 28), (60, 20), (72, 45), (76, 45), (74, 48), (6, 21), (39, 24), (39, 28), (26, 54), (34, 54), (17, 20))
h.trees('tr_oak', (72, 32), (85, 32), (79, 20), (85, 22), (4, 31), (59, 53), (68, 47), (82, 48), (75, 40), (66, 40), (0, 31), (85, 44), (55, 31), (11, 46))
h.trees('tr_oak2', (83, 19), (75, 20), (69, 31), (79, 47), (30, 19), (22, 19))
# ---- who lives here, and off whom
L = h.life
L('STOUTLAND', 46, 15, 'sleeps', why='under the gate; everybody steps over it'); L('LITLEO', 4, 17, face='up', why='belongs to the child, does as it likes'); L('DELCATTY', 14, 15, face='down', why='has the blossom to itself'); L('GLAMEOW', 57, 15, 'sleeps', why='on the step in the sun')
L('CUBONE', 7, 25, face='left', why='sits with one of the graves'); L('PHANTUMP', 6, 28, face='up', why='the churchyard has a tree and this came with it'); L('MISDREAVUS', 5, 23, 'flies', [(2, 26), (8, 28)], why='was in the chorus')
L('SUDOWOODO', 17, 25, face='down', why='stands with the scenery and has never been found out'); L('PANCHAM', 15, 28, face='right', why='scene shifter'); L('AIPOM', 15, 24, 'grazes', why='has the paint'); L('ZIGZAGOON', 10, 24, 'grazes', why='works the lane')
L('DEERLING', 58, 27, 'grazes', why='in the blossom, the colour of it'); L('DEERLING', 54, 27, 'grazes', why='the other one'); L('FLABEBE', 55, 21, 'flies', [(61, 24), (53, 26)], why='from tree to tree'); L('FLABEBE', 62, 22, 'flies', [(56, 28), (60, 21)], why='from tree to tree'); L('CHERRIM', 59, 23, 'sleeps', why='shut, until the sun gets round')
L('MRMIME', 77, 30, face='right', why='rehearsing a wall'); L('HITMONTOP', 81, 30, face='left', why='rehearsing'); L('LUDICOLO', 79, 27, face='down', why='rehearsing, or just happy'); L('PONYTA', 83, 31, 'grazes', why='pulls the players\' wagon'); L('PONYTA', 86, 31, 'grazes', why='pulls the other'); L('SPOINK', 75, 28, face='right', why='cannot stop')
L('JIGGLYPUFF', 38, 48, face='down', why='giving a recital'); L('LICKITUNG', 36, 48, 'sleeps', why='was listening'); L('GROWLITHE', 40, 49, 'sleeps', why='was listening'); L('SNUBBULL', 38, 46, face='down', why='is not going to')
L('CHATOT', 23, 46, face='right', why='in the front row, one line ahead'); L('PACHIRISU', 53, 48, face='up', why='outside the baker\'s'); L('STARLY', 45, 49, 'bolts', why='three after the crumbs'); L('STARLY', 47, 49, 'bolts', face='left', why='the second'); L('STARLY', 48, 41, 'bolts', face='left', why='the third')
L('LAMPENT', 63, 37, face='down', why='hangs about outside the Little Lantern, and nobody has said anything'); L('HATENNA', 7, 43, 'bolts', face='down', why='on the step of the pointed house, and doesn\'t like company'); L('FURFROU', 76, 59, face='down', why='being seen')
L('MACHOKE', 8, 58, 'walks', [(20, 58)], why='carries the new rope down to the landing'); L('MACHOKE', 49, 59, face='left', why='waits for the other end of it'); L('WINGULL', 67, 58, 'bolts', why='two for the fish'); L('WINGULL', 68, 59, 'bolts', face='left', why='two for the fish')
L('SEEL', 29, 68, face='down', why='top of the bill'); L('SPHEAL', 25, 67, 'swims', [(24, 64)], why='has seen it before and claps anyway'); L('POLIWAG', 35, 67, 'swims', [(36, 71)], why='swims in without paying'); L('POLIWAG', 35, 64, 'swims', [(29, 64)], why='so does this'); L('STARYU', 50, 4, 'swims', [(53, 2)], why='under the causeway'); L('PELIPPER', 20, 3, 'flies', [(34, 5), (12, 4)], why='along the wall')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
