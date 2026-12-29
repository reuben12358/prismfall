"""Saltmere, Harbour and Breakwater (146).

One sentence: the town puts one long crooked arm round its ships, and once a week everybody stands on it and boos the Queen's barge.
The big thing: the arm.  It starts at the Legion's mole, takes hold of the rock with the cave in it, and goes on out to the lighthouse, so that the ships come in by one narrow door in the west.  The water inside is full of small boats;
the only big one is the packet, at the back by the causeway, and the barge, which isn't let in.
Small places: the slip under the net loft, with the boats up on it; the fish market, and what has got out of it; the tide gate, where the salt lake is let down through the middle of the town; the kennel on the north quay; the
Legion's tents; the rock, that belongs to the gulls; and the choir on the breakwater.
Heights: 0 the harbour, the slip and the sea.  1 the quay, the moles and the arm.  3 the upper street, the back of the island and the shoulder of the rock.  5 the top of the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
low = lambda *p: Canvas(88, 72, '.').area('#', *p)
TOWN = ((-1, 5), (4, 6), (19, 6), (36, 5), (42, 6), (42, -1), (48, -1), (48, 7), (50, 7), (50, 11), (74, 11), (74, 5), (89, 5), (89, 65), (82, 65), (76, 63), (70, 62), (66, 63), (62, 66), (55, 67), (47, 66), (43, 66), (38, 66), (32, 66), (27, 67), (21, 65), (18, 62),
        (18, 59), (20, 56), (24, 55), (29, 56), (32, 59), (37, 60), (42, 60), (44, 54), (46, 49), (50, 46), (57, 46), (61, 48), (64, 53), (65, 57), (71, 58), (75, 56), (78, 53), (78, 47), (76, 43), (76, 38), (61, 37), (61, 40), (34, 40), (34, 38), (21, 38), (21, 36), (9, 36), (9, 45), (11, 49), (11, 54), (11, 58), (9, 60), (5, 62), (-1, 62))
d = Canvas(88, 72, '~'); P = lambda *p: d.area('_', *p); C = lambda *p: d.area('=', *p); B = lambda *p: d.area('%', *p); d.area('.', *TOWN)
# ---- streets: the causeway goes straight on down to the boat steps; the upper street; Quay Street and the fish market; and cobbles where things get dragged
C((1, 7), (18, 8), (30, 8), (42, 7), (42, 11), (31, 12), (18, 11), (1, 10)); C((50, 11), (74, 11), (74, 7), (87, 7), (87, 10), (80, 12), (72, 13), (50, 13))
C((18, 11), (20, 11), (20, 24), (18, 24)); C((0, 33), (6, 33), (6, 25), (0, 25)); C((0, 37), (8, 37), (8, 45), (10, 49), (10, 58), (8, 59), (4, 61), (0, 61)); C((78, 37), (87, 37), (87, 64), (82, 64), (79, 58), (80, 53), (80, 47), (78, 43))
C((20, 60), (22, 58), (30, 58), (32, 60), (44, 61), (48, 60), (63, 60), (71, 59), (80, 59), (84, 62), (78, 62), (70, 61), (66, 62), (62, 64), (47, 64), (43, 65), (33, 65), (27, 65), (21, 63))
P((42, -1), (50, -1), (50, 13), (42, 13)); P((42, 11), (48, 11), (48, 39), (42, 39)); P((1, 21), (30, 21), (31, 22), (70, 22), (72, 21), (87, 21), (87, 23), (70, 24), (50, 24), (30, 23), (1, 23))
P((0, 33), (28, 33), (29, 27), (35, 26), (56, 26), (61, 28), (62, 33), (87, 33), (87, 37), (61, 37), (60, 39), (35, 39), (34, 37), (21, 37), (21, 35), (9, 35), (0, 36))
d.area('.', (31, 23), (41, 23), (41, 24), (31, 24)); d.area('.', (49, 24), (69, 24), (69, 26), (49, 26))
# ---- the salt lake comes down to the back of the island, and the tide gate lets it through
d.area('s', (-1, -1), (37, -1), (36, 4), (33, 6), (18, 7), (4, 7), (-1, 5)); B((28, -1), (38, -1), (38, 2), (34, 4), (27, 3)); B((69, 13), (72, 13), (72, 21), (69, 21)); B((69, 27), (72, 27), (72, 33), (69, 33))
d.area('s', (10, 37), (21, 37), (21, 38), (19, 41), (15, 42), (11, 41))                              # the slip
COVER = d.text() + """
// hedges and beds
12| 2 hhhh
13| 29 hh
12| 22 hh
15-17| 41 h
15-16| 48 h
14| 61 hhhh
26| 62 hh 66 hh
27| 62 ff
19| 86 h
16-18| 73 h
13| 75 hhh
22| 51 ff
"""
KEY = dict(f=[5638, 5650, 5646])
h = Sketch(88, 72, 65, rock('bone'), "0-71| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='bone', sand='Sand shore_2')
h.road(('auto', 'Saltmere Cobbles', 'pf'), (h.c == '=') | (h.c == '_')); h.road(('street', 'warm'), h.c == '_')
h.raise_(1, low(*TOWN) | low((-1, -1), (89, -1), (89, 13), (-1, 13)))
edge(h, 3, (0, 24), (10, 25), (22, 24), (40, 25), (50, 24), (68, 25), (79, 24)); edge(h, 2, (0, 25), (9, 26), (23, 25), (39, 26), (51, 25), (69, 26), (80, 25))
mass(h, 1, 2, (45, 57), (47, 51), (51, 48), (57, 48), (61, 50), (63, 54), (61, 58), (57, 60), (49, 60), (46, 59)); mass(h, 3, 1, (48, 56), (50, 51), (56, 50), (60, 52), (60, 55), (56, 57), (50, 57))
h.settle(); at = h.roles(); line = np.zeros((72, 88), bool)
for x, y in at: line[y, x] = True
h.rocky |= h.box(45, 47, 64, 60) & (h.ht >= 2); h.sand &= ~h.wet & ~line; h.wet = ((h.c == '~') | (h.c == '%') | (h.ht == 0)) & ~line & ~h.sand; h.green &= h.wet & (h.c == '%')
paved = lambda k: ND.binary_dilation(h.c == k, np.ones((3, 3)))
h.raws += [(0, x, y, 28451 if paved('_')[y, x] else RC.vauto('pf', 'Saltmere Cobbles', 0)) for x, y in at if (paved('_')[y, x] or paved('=')[y, x]) and not h.rocky[y, x]]
salt = RC.vauto('rejuvenation', 'Sand shore_2', 0); sea = ND.binary_dilation(h.c == '~', np.ones((3, 3))); h.raws += [(0, int(x), int(y), salt) for y, x in np.argwhere(h.sand & ~sea)]
for x, y, w, n in ((18, 24, 2, 2), (42, 25, 6, 2), (64, 24, 2, 2), (83, 24, 2, 2), (12, 35, 3, 1)): h.flight(x, y, w, n, 'bone')
for x, y in ((69, 25), (70, 25), (71, 25), (69, 36), (70, 36), (71, 36)): h.mouth(x, y)
# ---- jetties
h.planks(43, 39, 46, 47, 'pier'); h.planks(25, 37, 26, 44, 'pier'); h.planks(56, 39, 57, 44, 'pier'); h.planks(67, 37, 68, 43, 'pier')
h.put('lighthouse', 21, 45)
for n, x, y in (('cv_customs', 55, 21), ('th_y', 3, 20), ('sp_salt', 8, 20), ('sp_inn', 14, 20), ('th_t', 22, 20), ('th_z', 25, 21), ('th_o', 28, 21), ('th_m', 34, 21), ('th_ai', 38, 21), ('th_h', 62, 21), ('th_s', 66, 21), ('th_r', 75, 20), ('wh_b', 82, 20),
                ('th_aa', 9, 32), ('wh_a', 15, 32), ('wh_g', 23, 32), ('th_f', 74, 32), ('wh_e', 80, 32)): h.house(n, x, y)
h.put('nt_cave_sh', 52, 58)
h.raws += [(1 if z == 0 else 2, x + 15, y - 49, t) for x, y, z, t in K.SHIP if y - 49 >= 0] + [(1 if z == 0 else 2, x - 14, y + 19, t) for x, y, z, t in K.SHIP if y + 19 < 72]           # the packet; and the Queen's barge, no nearer than that
h.bridge(50, 8, 51, 9, 'h')                                                                          # the packet's gangway
def pan(k, x0, y0, x1, y1):
    for y in range(max(0, y0), y1 + 1):
        for x in range(x0, x1 + 1): h.tile('%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
for q in (('brine', 2, -2, 10, 1), ('brine', 12, -2, 17, 1), ('brp', 19, -2, 24, 2), ('brp', 3, 2, 7, 5), ('brx', 8, 2, 10, 4), ('brx', 12, 2, 17, 5), ('brx', 19, 3, 25, 5)): pan(*q)
h.bridge(11, 0, 11, 6, 'v'); h.bridge(18, 0, 18, 6, 'v')
# ---- signs, lamps, and the bunting
for n, x, y in (('pf_signpost', 57, 21), ('pf_signpost', 30, 60), ('pf_signpost', 44, 31), ('gl_lamp', 42, 3), ('gl_lamp', 49, 3), ('gl_lamp', 41, 21), ('gl_lamp', 41, 37), ('gl_lamp', 48, 37), ('gl_lamp', 61, 35), ('gl_lamp', 30, 35), ('gl_lamp', 8, 50), ('gl_lamp', 79, 51), ('gl_lamp', 35, 60), ('gl_lamp', 66, 58), ('gl_lamp', 27, 57), ('gl_lamp', 17, 20)): h.put(n, x, y)
for x0, x1, y in ((43, 48, 3), (42, 47, 37), (43, 48, 13)):
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
h.put('gl_lamp', 42, 13); h.put('gl_lamp', 49, 13)
for n, x, y in (('hb_salt0', 26, 4), ('cv_cart_salt', 28, 5), ('hb_salt1', 0, 3), ('cv_cart', 20, 7), ('hb_washline', 3, 12), ('hb_barrel2', 11, 15), ('hb_crates4', 14, 7), ('hb_washline', 30, 14), ('pf_well', 36, 12), ('hb_boxes', 32, 9),              # the back of the island
                ('hb_shed', 85, 5), ('hb_barrel2', 82, 11), ('pf_sigpole', 77, 3), ('hb_crates4', 62, 11), ('hb_rope', 52, 12), ('hb_bollard0', 51, 11), ('hb_bollard0', 73, 11), ('hb_barrels', 67, 11),                                # the packet's quay and the kennel
                ('df_sluice', 69, 20), ('df_sluice', 70, 20), ('df_sluice', 71, 20), ('eb_wheel0', 69, 27), ('hb_washline', 63, 30), ('nt_log', 30, 21), ('hb_keg', 31, 22), ('pf_planter0', 60, 22), ('hb_cask', 11, 19),          # the tide gate; the smithy
                ('hb_shed', 4, 26), ('fw_smoke_a', 4, 25), ('pf_p_net', 0, 26), ('pf_p_net', 2, 26), ('hb_fish', 2, 30), ('hb_tables', 0, 32), ('hb_barrels', 6, 30), ('hb_crates4', 18, 33), ('pf_wagon', 28, 31), ('hb_boxes', 19, 30),            # the cook's yard, the warehouses
                ('hb_fishstall', 33, 27), ('hb_tubs', 34, 32), ('pf_stall1', 40, 31), ('hb_fish', 48, 29), ('pf_stall0', 50, 26), ('pf_stall2', 55, 32), ('sh_crates', 60, 30), ('hb_tables', 57, 27), ('hb_barrels', 32, 35), ('hb_crane', 58, 34), ('hb_boxes', 53, 37), ('hb_bollard0', 51, 38), ('hb_bollard0', 38, 38), ('hb_rope', 39, 38),       # the fish market
                ('hb_boat1', 10, 38), ('hb_boat3', 15, 38), ('pf_p_net', 18, 36), ('hb_keg', 13, 38), ('hb_rope', 14, 40),                                                                                                                          # the slip
                ('pf_p_net', 1, 39), ('pf_p_net', 3, 39), ('pf_p_net', 5, 39), ('hb_tubs', 0, 48), ('hb_fish', 5, 48), ('hb_crates4', 2, 54), ('pf_beacon', 2, 58), ('hb_barrels', 0, 43), ('hb_bollard0', 8, 47), ('pf_logbench', 6, 57),                      # the west mole
                ('wr_wartent', 82, 42), ('wr_ban_ash', 81, 43), ('wr_ban_ash', 87, 43), ('wr_tent_r', 85, 52), ('sh_campfire', 80, 54), ('wr_supply', 85, 47), ('wr_rack', 86, 50), ('wr_picket', 80, 49), ('wr_sacks', 87, 49), ('hb_bollard0', 77, 41), ('hb_boxes', 79, 38),    # the Legion
                ('pf_stonebench', 33, 60), ('pf_stonebench', 38, 61), ('pf_logbench', 69, 60), ('hb_barrel2', 77, 58), ('cs_pool_a', 57, 63), ('cs_pool_b', 51, 63), ('ck_boulder', 62, 58), ('ck_boulder', 46, 58), ('cv_nest', 63, 55), ('cv_nest', 46, 55), ('cv_nest', 62, 51), ('cv_nest', 54, 52), ('cv_nest', 57, 53), ('nt_rocks_s0', 52, 54),          # the arm
                ('nt_boulder', 45, 67), ('ck_boulder', 53, 68), ('nt_boulder', 62, 66), ('ck_boulder', 69, 63), ('nt_boulder', 73, 64), ('ck_boulder', 80, 66), ('nt_boulder', 17, 65), ('pf_lacearch', 65, 67), ('pf_seastack2', 6, 66), ('cs_wrock0', 57, 68), ('cs_wrock2', 76, 66), ('cs_wrock1', 48, 68),
                ('hb_boat4', 27, 40), ('hb_boat2', 22, 42), ('hb_boat1', 47, 41), ('hb_boat3', 40, 43), ('hb_boat2', 47, 45), ('hb_boat4', 58, 42), ('hb_boat3', 53, 41), ('hb_boat1', 69, 40), ('hb_boat2', 64, 39), ('hb_boat3', 31, 49), ('hb_boat1', 36, 53), ('hb_boat4', 70, 50), ('hb_buoy2', 16, 50), ('hb_buoy2', 16, 57), ('hb_buoy2', 28, 52), ('hb_posts2', 50, 43),
                ('hb_posts3', 61, 44), ('hb_buoy', 74, 45), ('hb_boat2', 37, 3)): h.put(n, x, y)
h.rail(79, 7, 84, 11, gaps=((79, 9), (79, 10)))
h.trees('tr_oak', (5, 13), (14, 11), (22, 13), (33, 14), (39, 14), (52, 13), (57, 13), (65, 15), (74, 13), (0, 14), (66, 30), (62, 28), (49, 18), (86, 28))
h.trees('tr_oak2', (10, 13), (30, 17), (80, 13), (60, 14))
# ---- who lives here, and off whom
L = h.life
L('SHELLOS', 30, 1, 'swims', [(33, 2)], why='comes down out of the lake with the brine'); L('HERDIER', 81, 9, face='left', why='watch dog, proud as a king'); L('HERDIER', 82, 10, 'sleeps', why='the other one, on her night off'); L('LILLIPUP', 83, 8, 'grazes', why='bursting out of the kennel'); L('LILLIPUP', 80, 11 - 1, 'grazes', why='bursting out of the kennel')
L('CASTFORM', 74, 7, face='right', why='the forecaster looks at it before he looks at anything'); L('SLAKOTH', 2, 21, 'sleeps', why='on the end of the bench with the old men'); L('MAGBY', 33, 22, face='up', why='blows the fire at the smithy'); L('ZIGZAGOON', 19, 16, 'grazes', why='works the alley, both walls'); L('POLITOED', 73, 21, face='left', why='minds the tide gate')
L('MACHAMP', 57, 36, 'walks', [(50, 36)], face='left', why='two crates to each pair of arms, crane to stalls'); L('TIMBURR', 61, 34, face='left', why='minds the crane'); L('POLIWHIRL', 38, 31, 'grazes', why='washes the stones down between customers')
L('KRABBY', 45, 37, 'walks', [(45, 45)], why='out of a crate and going home'); L('KRABBY', 44, 36, 'walks', [(44, 44)], why='behind it'); L('KRABBY', 45, 34, 'walks', [(45, 42)], why='has just got the lid up')
L('PURRLOIN', 35, 31, face='up', why='waits for the scales to be looked at'); L('PURRLOIN', 38, 29, face='left', why='sees that they are'); L('WINGULL', 47, 27, 'bolts', why='four after the heads and tails'); L('WINGULL', 49, 27, 'bolts', face='left', why='the second'); L('WINGULL', 51, 29, 'bolts', face='left', why='the third')
L('ARIADOS', 3, 41, face='up', why='mends nets for the west mole; nobody taught it'); L('SPINARAK', 5, 41, face='up', why='is being taught'); L('WOOPER', 18, 42, 'swims', [(20, 44)], why='on the slip, one each side of a puddle'); L('WOOPER', 16, 41, face='down', why='the other side'); L('PSYDUCK', 44, 47, face='down', why='at the end of the boat steps with a headache')
L('CHARCADET', 83, 47, face='left', why='wants to be a legionary'); L('CHARCADET', 82, 48, face='right', why='so does this'); L('NUMEL', 83, 41, face='right', why='carried the tents'); L('GROWLITHE', 86, 56, 'sleeps', why='by the fire')
L('LOUDRED', 36, 64, face='down', why='leads the booing'); L('WHISMUR', 34, 64, face='down', why='second voice'); L('WHISMUR', 38, 64, face='down', why='third voice'); L('WHISMUR', 40, 64, face='down', why='has gone off early')
L('PELIPPER', 55, 47, 'flies', [(63, 52), (54, 56), (46, 52)], why='round the rock with something in its beak'); L('CRAMORANT', 48, 63, face='down', why='on the edge of the rock pool'); L('VOLBEAT', 20, 46, 'flies', [(26, 44), (24, 50)], why='round the lamp'); L('ILLUMISE', 26, 48, 'flies', [(20, 50), (22, 44)], why='round the lamp, the other way')
L('WAILMER', 38, 47, 'swims', [(33, 45), (39, 56)], why='let in because it likes the band'); L('TENTACOOL', 72, 47, 'swims', [(73, 53), (67, 52)], why='in the slack behind the rock'); L('CHINCHOU', 18, 53, 'swims', [(17, 47), (14, 55)], why='answers the lighthouse')
L('FINIZEN', 48, 70, 'swims', [(58, 69)], why='plays round the barge.  It is not political'); L('FINIZEN', 50, 71, 'swims', [(60, 70)], why='with it'); L('MANTYKE', 11, 66, 'swims', [(14, 69), (3, 70)], why='waits for the packet to sail')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
