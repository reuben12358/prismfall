"""Saltmere, Harbour and Breakwater (146).

One sentence: the town puts one long crooked arm round its ships, and once a week everybody stands on it and boos the Queen's barge.
The big thing: the arm.  It starts at the Legion's mole, takes hold of the rock with the cave in it, and goes on out to the lighthouse, so that the ships come in by one narrow door in the west.  The water inside is full of small boats;
the big ones are the white ship of the Orange Funnel, stern to the quay, the packet, at the back by the causeway, and the barge, which isn't let in.
Small places: the slip under the net loft, with the boats up on it; the fish market, and what has got out of it; the tide gate, where the salt lake is let down through the middle of the town; the kennel on the north quay; the
Legion's tents; the rock, that belongs to the gulls; and the choir on the breakwater.
What it's built of: the harbour was put up by shipwrights, and a shipwright knows one shape.  So the roofs down here are hulls turned over: the blue tin sheds that stand gable to the water with their backs dug into the bank, the
Harbour Office, the chandler's, the round-roofed houses at each end of the street above.  In between it's brown boards, because that's what was left over: the fish shop, the cookhouse, the net loft on the west mole.  The captains have the
narrow houses with the glass in the corners: they like to see who's coming in.
What nobody else has: the great orange light out on the breakwater, and the white ship, that lies right under the company's own orange roof.  The Harbour Office has the biggest hull of all for a roof and four floors of windows under it, like
the weighhouse up in the town: the Guild builds all its offices from the one drawing.
Heights: 0 the harbour, the slip and the sea.  1 the quay, the moles and the arm.  3 the upper street, the back of the island and the shoulder of the rock.  5 the top of the rock."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
low = lambda *p: Canvas(88, 72, '.').area('#', *p)
TOWN = ((-1, 5), (4, 6), (19, 6), (36, 5), (42, 6), (42, -1), (48, -1), (48, 7), (50, 7), (50, 11), (74, 11), (74, 5), (89, 5), (89, 65), (82, 65), (76, 63), (70, 62), (66, 63), (62, 66), (55, 67), (47, 66), (43, 66), (38, 66), (32, 66), (27, 67), (21, 65), (18, 62),
        (18, 59), (20, 56), (24, 55), (29, 56), (32, 59), (37, 60), (42, 60), (44, 54), (46, 49), (50, 46), (57, 46), (61, 48), (64, 53), (65, 57), (71, 58), (75, 56), (78, 53), (78, 47), (76, 43), (76, 38), (61, 37), (61, 40), (34, 40), (34, 38), (21, 38), (21, 36), (9, 36), (9, 45), (11, 49), (11, 54), (11, 58), (9, 60), (5, 62), (-1, 62))
d = Canvas(88, 72, '~'); P = lambda *p: d.area('_', *p); C = lambda *p: d.area('=', *p); B = lambda *p: d.area('%', *p); d.area('.', *TOWN)
# ---- streets: the causeway goes straight on down to the boat steps; the upper street, which drops as it comes in from the west; Quay Street and the fish market; and cobbles where things get dragged
C((1, 7), (18, 8), (30, 8), (42, 7), (42, 11), (31, 12), (18, 11), (1, 10)); C((50, 10), (74, 10), (74, 7), (87, 7), (87, 10), (80, 12), (72, 12), (50, 12))                     # the back lanes: the rakers', and the packet's
C((18, 11), (20, 11), (20, 24), (18, 24)); C((18, 26), (20, 26), (20, 33), (18, 33)); C((6, 15), (16, 15), (16, 20), (6, 20)); C((36, 19), (37, 19), (37, 21), (36, 21)); C((73, 18), (80, 18), (80, 21), (73, 21)); C((21, 17), (28, 17), (28, 21), (21, 21))                                                          # the alley, the steps to the quay, Raker's Court
C((0, 33), (20, 33), (20, 27), (0, 27)); C((72, 27), (88, 27), (88, 33), (72, 33)); C((0, 36), (8, 36), (8, 45), (10, 49), (10, 58), (8, 59), (4, 61), (0, 61)); C((78, 37), (87, 37), (87, 64), (82, 64), (79, 58), (80, 53), (80, 47), (78, 43))
C((20, 60), (22, 58), (30, 58), (32, 60), (44, 61), (48, 60), (63, 60), (71, 59), (80, 59), (84, 62), (78, 62), (70, 61), (66, 62), (62, 64), (47, 64), (43, 65), (33, 65), (27, 65), (21, 63))
C((64, 26), (66, 26), (66, 33), (64, 33)); C((80, 26), (82, 26), (82, 28), (80, 28))                                                                                                # down from the upper street, either side of the tide gate
P((42, -1), (48, -1), (48, 7), (50, 7), (50, 13), (42, 13)); P((42, 11), (48, 11), (48, 39), (42, 39))
P((1, 19), (11, 19), (11, 20), (17, 20), (19, 21), (42, 21), (42, 22), (70, 22), (72, 21), (87, 21), (87, 23), (70, 24), (34, 24), (28, 23), (17, 23), (14, 22), (9, 21), (1, 21))
P((60, 21), (66, 21), (66, 23), (60, 23)); P((0, 33), (28, 33), (29, 28), (35, 27), (56, 27), (61, 28), (62, 33), (87, 33), (87, 37), (61, 37), (60, 39), (35, 39), (34, 37), (21, 37), (21, 35), (9, 35), (0, 36))
# ---- the salt lake comes down to the back of the island, and the tide gate lets it through
d.area('s', (-1, -1), (37, -1), (36, 4), (33, 6), (18, 7), (4, 7), (-1, 5)); B((28, -1), (38, -1), (38, 2), (34, 4), (27, 3)); B((69, 14), (72, 14), (72, 21), (69, 21)); B((69, 27), (72, 27), (72, 33), (69, 33))
d.area('s', (10, 37), (21, 37), (21, 38), (19, 41), (15, 42), (11, 41))                              # the slip
COVER = d.text() + """
// hedges and beds
12| 2 hhhh
12| 24 hhh 37 hh
20| 33 hhh
20| 37 hhhh
18-19| 40 h
19| 37 ff
14-16| 48 h
15-16| 60 f 66 f
13| 82 hhh
16-17| 87 h
18| 60 f
26-28| 68 h
31| 61 hhh 66 hhh
"""
KEY = dict(f=[5638, 5650, 5646])
h = Sketch(88, 72, 65, rock('bone'), "0-71| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='bone', sand='Sand shore_2')
h.road(('auto', 'Saltmere Cobbles', 'pf'), (h.c == '=') | (h.c == '_')); h.road(('street', 'warm'), h.c == '_')
h.raise_(1, low(*TOWN) | low((-1, -1), (89, -1), (89, 13), (-1, 13)))
edge(h, 3, (0, 22), (9, 23), (14, 24), (22, 24), (40, 25), (50, 24), (68, 25), (79, 24)); edge(h, 2, (0, 23), (8, 24), (13, 25), (23, 25), (39, 26), (51, 25), (69, 26), (80, 25))
mass(h, 1, 2, (45, 57), (47, 51), (51, 48), (57, 48), (61, 50), (63, 54), (61, 58), (57, 60), (49, 60), (46, 59)); mass(h, 3, 1, (52, 53), (53, 50), (57, 49), (61, 51), (62, 54), (59, 56.4), (54, 55.5))
h.settle(); at = h.roles(); line = np.zeros((72, 88), bool)
for x, y in at: line[y, x] = True
h.rocky |= h.box(45, 47, 64, 60) & (h.ht >= 2); h.sand &= ~h.wet & ~line; h.wet = ((h.c == '~') | (h.c == '%') | (h.ht == 0)) & ~line & ~h.sand; h.green &= h.wet & (h.c == '%')
paved = lambda k: ND.binary_dilation(h.c == k, np.ones((3, 3)))
h.raws += [(0, x, y, 28451 if paved('_')[y, x] else RC.vauto('pf', 'Saltmere Cobbles', 0)) for x, y in at if (paved('_')[y, x] or paved('=')[y, x]) and not h.rocky[y, x]]
salt = RC.vauto('rejuvenation', 'Sand shore_2', 0); sea = ND.binary_dilation(h.c == '~', np.ones((3, 3))); h.raws += [(0, int(x), int(y), salt) for y, x in np.argwhere(h.sand & ~sea)]
for x, y, w, n in ((18, 24, 2, 2), (42, 25, 6, 2), (64, 24, 2, 2), (80, 24, 2, 2), (12, 35, 3, 1)): h.flight(x, y, w, n, 'bone')
for x, y in ((69, 25), (70, 25), (71, 25), (69, 36), (70, 36), (71, 36)): h.mouth(x, y)
# ---- jetties
h.planks(43, 39, 46, 47, 'pier'); h.planks(25, 37, 26, 44, 'pier'); h.planks(56, 39, 57, 44, 'pier'); h.planks(67, 37, 68, 43, 'pier')
h.put('ap_light', 21, 45)
for n, x, y in (('hg77', 55, 21), ('dp83', 3, 18), ('ap_row', 8, 15), ('ap_row', 12, 15), ('port_house', 16, 19), ('ap_tiled', 25, 17), ('port_house', 29, 20), ('port_house', 32, 20), ('dp30', 36, 18),                  # the upper street, west of the causeway
                ('port_house', 61, 20), ('port_house', 64, 20), ('hg43', 76, 18), ('dp83', 83, 20),                                                                                                       # and east of it
                ('gl_cottage', 1, 31), ('hg97', 23, 32), ('gl_fish', 33, 28), ('ap_diner', 55, 28), ('dp34', 75, 32),                                                                                     # on the quay
                ('gl_cottage', 1, 40)): h.house(n, x, y)
for x, y in ((7, 24), (12, 24), (83, 24)): h.put('vb_blue', x, y)                                                                                                                                         # the sheds
# the doors that only have a line behind them, by the numbers in their names
SIGNS = {'Harbour Office sign': (51, 22)}
DOORS = {(3, 20): (55, 28), (34, 21): (75, 32), (80, 32): (33, 28), (14, 20): (25, 17), (62, 21): (1, 31), (8, 20): (16, 19), (38, 21): (64, 20), (22, 20): (29, 20), (66, 21): (61, 20), (75, 20): (3, 18), (9, 32): (83, 20), (82, 20): (23, 32),
         (25, 21): (36, 18), (23, 32): (12, 15), (28, 21): (76, 18)}
h.put('nt_cave_sh', 52, 58); h.put('ap_ship', 27, 41); h.put('stw_bastion', 2, 57)
h.wall_away(41, 0, 6, side='e'); h.wall_away(48, 0, 6)                                                # the causeway's parapets
h.raws += [(1 if z == 0 else 2, x + 15, y - 49, t) for x, y, z, t in K.SHIP if y - 49 >= 0] + [(1 if z == 0 else 2, x - 14, y + 19, t) for x, y, z, t in K.SHIP if y + 19 < 72]           # the packet; and the Queen's barge, no nearer than that
h.bridge(50, 8, 51, 9, 'h')                                                                          # the packet's gangway
def pan(k, x0, y0, x1, y1):
    for y in range(max(0, y0), y1 + 1):
        for x in range(x0, x1 + 1): h.tile('%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
for q in (('brine', 2, -2, 10, 1), ('brine', 12, -2, 17, 1), ('brp', 19, -2, 24, 2), ('brp', 3, 2, 7, 5), ('brx', 8, 2, 10, 4), ('brx', 12, 2, 17, 5), ('brx', 19, 3, 25, 5)): pan(*q)
h.bridge(11, 0, 11, 6, 'v'); h.bridge(18, 0, 18, 6, 'v')
# ---- signs, lamps, and the bunting
for n, x, y in (('pf_signpost', 51, 21), ('pf_signpost', 30, 60), ('pf_signpost', 44, 31), ('gl_lamp', 42, 3), ('gl_lamp', 47, 3), ('gl_lamp', 41, 21), ('gl_lamp', 41, 37), ('gl_lamp', 48, 37), ('gl_lamp', 61, 35), ('gl_lamp', 30, 35), ('gl_lamp', 8, 50), ('gl_lamp', 38, 35), ('gl_lamp', 79, 51), ('gl_lamp', 35, 60), ('gl_lamp', 66, 58), ('gl_lamp', 27, 57), ('gl_lamp', 20, 18),
                ('gl_lamp', 17, 27), ('gl_lamp', 67, 20), ('gl_lamp', 42, 13), ('gl_lamp', 47, 13)): h.put(n, x, y)
for x0, x1, y in ((43, 46, 3), (42, 47, 37), (43, 46, 13)):
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
for n, x, y in (('pf_wagon', 24, 9), ('hb_salt0', 26, 4), ('cv_cart_salt', 28, 5), ('hb_salt1', 0, 3), ('cv_cart', 20, 7), ('hb_crates4', 14, 7), ('hb_boxes', 32, 9),                                                         # the back lane
                ('pf_well', 9, 17), ('hb_washline', 12, 17), ('hb_barrel2', 7, 15), ('pf_planter1', 7, 20),                                                                                                                                  # Raker's Court
                ('hb_rugline', 21, 18), ('hb_cask', 27, 15), ('hb_keg', 27, 17), ('hb_washline', 31, 12), ('pf_well', 38, 12),                                                                                                               # the bathhouse, with its towels out; the captains' back gardens
                ('hb_shed', 85, 5), ('pf_sigpole', 77, 3), ('hb_crates4', 62, 10), ('hb_rope', 58, 10), ('hb_bollard0', 51, 10), ('hb_bollard0', 73, 10), ('hb_barrels', 67, 10),                                   # the packet's quay and the kennel
                ('df_sluice', 69, 20), ('df_sluice', 70, 20), ('df_sluice', 71, 20), ('eb_wheel0', 69, 27), ('hb_washline', 61, 29), ('pf_planter0', 62, 21), ('hb_cask', 73, 17), ('hb_boxes', 73, 19), ('hb_rope', 79, 19), ('hb_rope', 79, 20), ('hb_keg', 78, 20), ('hb_barrel2', 79, 16),                                       # the tide gate; the chandler
                ('hb_shed', 4, 25), ('fw_smoke_a', 4, 24), ('pf_p_net', 0, 25), ('pf_p_net', 2, 25), ('hb_tables', 0, 32), ('hb_barrels', 5, 30), ('hb_keg', 11, 33), ('hb_barrel2', 19, 30), ('pf_wagon', 27, 31), ('pf_sigpole', 52, 19), ('hb_barrel2', 59, 19), ('hb_casks' if 0 else 'hb_cask', 18, 31),            # the cook's yard, the sheds
                ('hb_fishstall', 34, 30), ('hb_tubs', 28, 26), ('pf_stall1', 40, 31), ('hb_fish', 36, 27), ('pf_stall2', 55, 32), ('umbrella2', 58, 25), ('sh_crates', 60, 31), ('hb_barrels', 32, 36), ('hb_crane', 58, 34), ('hb_boxes', 53, 37), ('hb_bollard0', 51, 38), ('hb_bollard0', 38, 38), ('hb_rope', 39, 38),       # the fish market
                ('hb_crates4', 83, 33), ('hb_boxes', 80, 29), ('hb_barrels', 79, 31), ('hb_boxes2', 81, 31), ('hb_cask', 72, 30),                                                                                    # the anchor forge and the last shed
                ('hb_boat1', 10, 38), ('hb_boat3', 15, 38), ('pf_p_net', 18, 36), ('hb_keg', 13, 38), ('hb_rope', 14, 40),                                                                                                                          # the slip
                ('pf_p_net', 6, 37), ('pf_p_net', 0, 43), ('pf_p_net', 2, 43), ('hb_tubs', 0, 47), ('hb_fish', 5, 48), ('hb_crates4', 2, 54), ('hb_barrels', 6, 42), ('hb_bollard0', 8, 47), ('pf_logbench', 7, 55), ('gl_lamp', 4, 57),                      # the net loft and the west mole
                ('wr_wartent', 82, 42), ('wr_ban_ash', 81, 43), ('wr_ban_ash', 87, 43), ('wr_tent_r', 85, 52), ('sh_campfire', 80, 54), ('wr_supply', 85, 47), ('wr_rack', 86, 50), ('wr_picket', 80, 49), ('wr_sacks', 87, 49), ('hb_bollard0', 77, 41), ('hb_boxes', 79, 38),    # the Legion
                ('pf_stonebench', 33, 60), ('pf_stonebench', 38, 61), ('pf_logbench', 69, 60), ('hb_barrel2', 77, 58), ('cs_pool_a', 57, 63), ('cs_pool_b', 51, 63), ('ck_boulder', 62, 58), ('ck_boulder', 46, 58), ('cv_nest', 63, 55), ('cv_nest', 46, 55), ('cv_nest', 62, 51), ('cv_nest', 54, 52), ('cv_nest', 57, 53), ('nt_rocks_s0', 52, 54),          # the arm
                ('nt_boulder', 45, 67), ('ck_boulder', 53, 68), ('nt_boulder', 62, 66), ('ck_boulder', 69, 63), ('nt_boulder', 73, 64), ('ck_boulder', 80, 66), ('nt_boulder', 17, 65), ('pf_lacearch', 65, 67), ('pf_seastack2', 6, 66), ('cs_wrock0', 57, 68), ('cs_wrock2', 76, 66), ('cs_wrock1', 48, 68),
                ('hb_boat2', 20, 42), ('hb_boat1', 47, 41), ('hb_boat3', 40, 45), ('hb_boat2', 47, 45), ('hb_boat4', 58, 42), ('hb_boat3', 53, 41), ('hb_boat1', 69, 40), ('hb_boat2', 64, 39), ('hb_boat3', 31, 50), ('hb_boat1', 36, 54), ('hb_boat4', 70, 50), ('hb_buoy2', 16, 50), ('hb_buoy2', 16, 57), ('hb_buoy2', 28, 54), ('hb_posts2', 50, 43),
                ('hb_posts3', 61, 44), ('hb_buoy', 74, 45), ('hb_boat2', 37, 3)): h.put(n, x, y)
h.rail(79, 7, 84, 11, gaps=((79, 9), (79, 10)))
h.trees('tr_oak', (0, 12), (21, 11), (40, 14), (51, 13), (54, 14), (60, 13), (66, 14), (74, 13), (62, 27), (49, 17), (66, 28), (18, 12), (31, 13), (82, 15))
h.trees('tr_oak2', (28, 13), (35, 12), (80, 13), (57, 13), (63, 13), (86, 13))
# ---- who lives here, and off whom
L = h.life
L('SHELLOS', 30, 1, 'swims', [(33, 2)], why='comes down out of the lake with the brine'); L('HERDIER', 81, 9, face='left', why='watch dog, proud as a king'); L('HERDIER', 82, 10, 'sleeps', why='the other one, on her night off'); L('LILLIPUP', 83, 8, 'grazes', why='bursting out of the kennel'); L('LILLIPUP', 80, 11 - 1, 'grazes', why='bursting out of the kennel')
L('CASTFORM', 74, 7, face='right', why='the forecaster looks at it before he looks at anything'); L('SLAKOTH', 2, 20, 'sleeps', why='in the road in front of the shipwright\'s; the carts go round it'); L('MAGBY', 77, 34, face='up', why='blows the fire at the anchor forge'); L('ZIGZAGOON', 19, 16, 'grazes', why='works the alley, both walls'); L('POLITOED', 73, 21, face='left', why='minds the tide gate')
L('MACHAMP', 57, 36, 'walks', [(50, 36)], face='left', why='two crates to each pair of arms, crane to stalls'); L('TIMBURR', 61, 34, face='left', why='minds the crane'); L('POLIWHIRL', 47, 32, 'grazes', why='washes the stones down between customers')
L('KRABBY', 45, 37, 'walks', [(45, 45)], why='out of a crate and going home'); L('KRABBY', 44, 36, 'walks', [(44, 44)], why='behind it'); L('KRABBY', 45, 34, 'walks', [(45, 42)], why='has just got the lid up')
L('PURRLOIN', 33, 31, face='right', why='waits for the scales to be looked at'); L('PURRLOIN', 38, 29, face='left', why='sees that they are'); L('WINGULL', 47, 27, 'bolts', why='four after the heads and tails'); L('WINGULL', 49, 28, 'bolts', face='left', why='the second'); L('WINGULL', 51, 29, 'bolts', face='left', why='the third')
L('ARIADOS', 6, 39, face='up', why='mends nets for the west mole; nobody taught it'); L('SPINARAK', 7, 39, face='up', why='is being taught'); L('WOOPER', 18, 42, 'swims', [(20, 44)], why='on the slip, one each side of a puddle'); L('WOOPER', 16, 41, face='down', why='the other side'); L('PSYDUCK', 44, 47, face='down', why='at the end of the boat steps with a headache')
L('CHARCADET', 83, 47, face='left', why='wants to be a legionary'); L('CHARCADET', 82, 48, face='right', why='so does this'); L('NUMEL', 83, 41, face='right', why='carried the tents'); L('GROWLITHE', 86, 56, 'sleeps', why='by the fire')
L('LOUDRED', 36, 64, face='down', why='leads the booing'); L('WHISMUR', 34, 64, face='down', why='second voice'); L('WHISMUR', 38, 64, face='down', why='third voice'); L('WHISMUR', 40, 64, face='down', why='has gone off early')
L('PELIPPER', 55, 47, 'flies', [(63, 52), (54, 56), (46, 52)], why='round the rock with something in its beak'); L('CRAMORANT', 48, 63, face='down', why='on the edge of the rock pool'); L('VOLBEAT', 20, 46, 'flies', [(26, 44), (24, 50)], why='round the lamp'); L('ILLUMISE', 26, 48, 'flies', [(20, 50), (22, 44)], why='round the lamp, the other way')
L('WAILMER', 38, 47, 'swims', [(33, 45), (39, 56)], why='let in because it likes the band'); L('TENTACOOL', 72, 47, 'swims', [(73, 53), (67, 52)], why='in the slack behind the rock'); L('CHINCHOU', 18, 53, 'swims', [(17, 47), (14, 55)], why='answers the lighthouse')
L('FINIZEN', 48, 70, 'swims', [(58, 69)], why='plays round the barge.  It is not political'); L('FINIZEN', 50, 71, 'swims', [(60, 70)], why='with it'); L('MANTYKE', 11, 66, 'swims', [(14, 69), (3, 70)], why='waits for the packet to sail')
WAIVE = ((47, 4), (53, 28), (54, 28), (30, 29), (74, 33))                                                   # plain ground under a lamp, the diner, the fish tanks and the forge step
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
