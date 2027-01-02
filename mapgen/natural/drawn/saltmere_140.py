"""Saltmere (140), the free port.

One sentence: a town that comes down to the salt in three great steps, with the brine running down through the middle of it under your feet, and everybody on every step is getting ready for a play.
The big thing: the brine.  Jade green, out of an arch under the north wall, down past the west shelf, in under the street and out again at the foot of every bank, along the fish side of the market, into the basin where the salt boats
lie, under the promenade, and out to the pans it's all for.  The town stands on three steps either side of it: Gate Row under the wall, the market, the promenade.
Small places: the stage in the market with its piano out in the air; the Salt Bell; the fish side, by the water; the basin and the saltwife's house on the edge of it; the green on the promenade, with the Pageant's bunting up; the
Hounds, with a gull on them; the pans, pink, blue and white, and the planks between them.
Heights: 0 the salt and the sea.  1 the two causeways.  2 the promenade and the basin.  4 the market and the east and west gates.  5 the two shelves.  7 Gate Row under the wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 72, '.'); P = lambda *p: d.area('_', *p); C = lambda *p: d.area('=', *p); G = lambda *p: d.area('.', *p)
# ---- lanes and yards, in cobbles
C((1, 20), (20, 20), (20, 22), (1, 22)); C((14, 13), (16, 13), (16, 20), (14, 20)); C((17, 22), (20, 22), (20, 31), (18, 31), (18, 24), (17, 24))                               # the west shelf, the steps up to Gate Row, the lane down by the water
C((12, 36), (16, 36), (16, 43), (18, 43), (18, 44), (14, 44), (14, 46), (8, 46), (8, 50), (4, 50), (4, 48), (1, 48), (1, 42), (4, 42), (4, 38), (12, 38))
C((49, 19), (59, 19), (59, 21), (49, 21)); C((66, 15), (71, 15), (71, 22), (76, 20), (87, 20), (87, 23), (76, 23), (76, 24), (66, 24)); C((68, 25), (72, 25), (75, 30), (81, 30), (87, 39), (87, 44), (79, 44), (79, 37), (62, 37), (62, 33), (68, 26))
# ---- the streets you're meant to walk down, in flags
P((1, 7), (87, 7), (87, 11), (72, 11), (71, 13), (64, 13), (57, 12), (24, 12), (10, 12), (1, 11)); P((43, -1), (49, -1), (49, 27), (43, 27))                     # Gate Row, and down through the steps
P((0, 31), (20, 31), (23, 28), (25, 25), (63, 25), (65, 27), (63, 31), (62, 38), (65, 42), (66, 44), (88, 44), (88, 48), (62, 48), (62, 42), (50, 42), (50, 45), (41, 45), (41, 42), (25, 42), (25, 36), (0, 36))
P((42, 47), (50, 47), (50, 50), (87, 50), (87, 58), (70, 58), (62, 58), (62, 60), (56, 60), (56, 58), (46, 58), (42, 59), (28, 59), (22, 58), (15, 58), (15, 60), (9, 60), (9, 58), (3, 57), (3, 51), (42, 50))
P((9, 60), (15, 60), (15, 73), (9, 73)); P((56, 60), (62, 60), (62, 73), (56, 73))
C((23, 28), (25, 25), (28, 25), (28, 28), (34, 28), (34, 31), (32, 34), (28, 34), (27, 42), (25, 42), (25, 36), (26, 36), (26, 31), (23, 31)); C((26, 34), (30, 34), (30, 41), (28, 42), (25, 42), (25, 36))                                 # the fish side: cobbles, because they hose it down
G((29, 52), (33, 51), (41, 51), (43, 53), (42, 56), (35, 56), (30, 55)); G((68, 51), (74, 51), (76, 53), (73, 55), (67, 54)); G((17, 51), (22, 51), (22, 54), (17, 54))          # the greens on the promenade
G((52, 29), (54, 28), (54, 30), (52, 30))
# ---- the salt
d.area('s', (15, 59), (55, 59), (55, 73), (15, 73)); d.area('s', (62, 58), (89, 58), (89, 73), (62, 73))
d.area('~', (-1, 58), (8, 58), (8, 73), (-1, 73)); d.area('~', (62, 62), (65, 62), (66, 66), (68, 69), (68, 73), (62, 73)); d.area('~', (56, 68), (56, 73), (50, 73), (52, 70))
# ---- the brine: under the wall, under Gate Row, down the west shelf, under the bank, along the market, under the bank again, into the basin, under the promenade and out to the pans
B = lambda *p: d.area('%', *p)
B((20, 3), (22, 3), (23, 5), (23, 7), (19, 7), (19, 5)); B((20, 13), (23, 13), (23, 21), (19, 21), (19, 17), (20, 16)); B((20, 23), (22, 23), (23, 25), (24, 28), (26, 30), (26, 36), (20, 36)); B((20, 38), (23, 38), (23, 42), (22, 43), (22, 49), (15, 49), (14, 47), (16, 45), (19, 44), (19, 42), (20, 41))
B((20, 60), (23, 60), (23, 63), (30, 63), (34, 65), (38, 68), (47, 69), (51, 73), (42, 73), (36, 71), (31, 67), (28, 66), (21, 66), (20, 64))
COVER = d.text() + """
// hedges, and the beds somebody keeps
3| 11 hhh
4-6| 13 h
3| 28 h
4-5| 28 h
17-18| 27 h
16| 50 hh
17-20| 50 h
18| 65 h
19-22| 65 h
22| 50 ff
23| 50 ff
14| 66 ff
13-16| 80 h
25| 85 h
27| 81 hhhhhh
40| 80 hhh
41| 80 ff
44| 50 hh
45-46| 50 h
47| 50 ff
45| 36 hhh
46| 40 h
47| 39 ff
51| 34 ffff
55| 36 fff
53| 41 ff
51| 70 fff
54| 69 ff
51| 19 fff
"""
KEY = dict(f=[5638, 5650, 5646])
h = Sketch(88, 72, 65, rock('bone'), "0-71| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='bone', sand='Sand shore_2')
h.road(('auto', 'Saltmere Cobbles', 'pf'), (h.c == '=') | (h.c == '_')); h.road(('street', 'warm'), h.c == '_')
# ---- the ground
edge(h, 7, (0, 11), (10, 12), (18, 11), (24, 13), (42, 12), (50, 13), (57, 12), (65, 13), (72, 11), (80, 12)); edge(h, 6, (0, 12), (9, 13), (19, 12), (23, 14), (43, 13), (50, 14), (58, 13), (65, 14), (73, 12), (81, 13))
edge(h, 5, (0, 22), (24, 15), (42, 14), (50, 15), (66, 24), (78, 23), (82, 26)); edge(h, 4, (0, 36), (25, 42), (41, 45), (50, 42), (62, 48)); edge(h, 3, (0, 37), (24, 43), (42, 46), (50, 43), (61, 49))
edge(h, 2, (0, 57), (8, 58), (23, 59), (43, 58), (65, 57), (70, 58), (80, 57)); edge(h, 1, (0, 58), (8, 72), (16, 59), (24, 60), (42, 59), (55, 72), (63, 59), (66, 58), (69, 59), (81, 58))
h.settle(); at = h.roles(); line = np.zeros((72, 88), bool)
for x, y in at: line[y, x] = True
h.wet = ((h.c == '~') | (h.c == '%')) & ~line; h.green &= h.wet; h.sand &= (h.ht == 0) & ~h.wet
paved = lambda k: ND.binary_dilation(h.c == k, np.ones((3, 3)))
h.raws += [(0, x, y, 28451 if paved('_')[y, x] else RC.vauto('pf', 'Saltmere Cobbles', 0)) for x, y in at if paved('_')[y, x] or paved('=')[y, x]]          # what the street is laid in runs on under the lip of the wall
salt = RC.vauto('rejuvenation', 'Sand shore_2', 0); sea = ND.binary_dilation(h.c == '~', np.ones((3, 3))); h.raws += [(0, int(x), int(y), salt) for y, x in np.argwhere(h.sand & ~sea)]                 # the brine has no surf
for x, y, w, n in ((14, 12, 2, 2), (43, 12, 6, 3), (69, 13, 2, 2), (18, 22, 2, 1), (69, 24, 2, 1), (13, 36, 3, 2), (43, 45, 6, 2), (63, 48, 3, 2), (80, 48, 3, 2), (9, 58, 6, 1), (56, 58, 6, 1), (31, 59, 3, 2), (74, 58, 3, 2)): h.flight(x, y, w, n, 'bone')
for x, y in ((20, 12), (21, 12), (22, 12), (20, 22), (21, 22), (22, 22), (20, 37), (21, 37), (22, 37), (20, 59), (21, 59), (22, 59)): h.mouth(x, y)                                                # where it comes out
h.bridge(19, 31, 26, 34, 'stone')
# ---- the wall round the town, white as the rest of it, and the gates in it
h.wall(0, 41, 0); h.wall(50, 87, 0)                                                                     # the road comes in between; the gate itself stands three squares in, where the bars are
h.wall_away(0, 3, 30); h.wall_away(0, 34, 57); h.wall_away(87, 3, 43, side='e'); h.wall_away(87, 48, 57, side='e')
for x, y in ((0, 0), (85, 0), (0, 25), (0, 36), (85, 38), (85, 48), (0, 52)): h.put('stw_tower_round', x, y)
# the North Gate: two towers, a parapet, and a flat arch over the road that the bars come down in
for x, y in ((40, 1), (50, 1)): h.put('stw_tower_round', x, y)
for x, c in zip(range(42, 50), (0, 1, 2, 2, 2, 2, 3, 4)):
    h.bit('stw_bridge_land', 0, 0, (x, 4))
    for r in (0, 1): h.bit('stw_arch_flat', c, r, (x, 5 + r))
# ---- the houses, each on its own door, and no two big ones alike that you can see at once.  Blue tiles: it's a port, they bought them by the shipload.  The narrow ones with glass in the corners are captains' houses
for n, x, y in (('hg102', 5, 6), ('port_house', 10, 6), ('hg43', 15, 6), ('ap_diner', 28, 6), ('port_house', 33, 6), ('mo20', 36, 6), ('dp57', 56, 6), ('dp59', 62, 7), ('hg105', 70, 6), ('port_house', 75, 6), ('hg103', 80, 6),     # Gate Row: the costumier, the tavern; the mask shop, the baker
                ('hg107', 6, 19), ('dp35', 10, 19), ('port_house', 17, 19), ('hg109', 74, 19), ('hg98', 80, 19),                                                                                                              # the two shelves
                ('light_small', 25, 24), ('opera', 34, 24), ('ap_pcred', 54, 24), ('gl_martblue', 60, 24), ('sh_hospital', 55, 18),                                                                                           # the market: the Lantern House, the Pageant Hall under its gold dome, the infirmary
                ('hg77', 5, 30), ('hg101', 13, 30), ('dp34', 65, 34), ('hg99', 73, 34), ('mo19', 78, 29), ('gl_cottage', 82, 38),                                                                                             # the weighhouse and the dancing school; the lanes behind the market
                ('hg103', 67, 43), ('ap_row', 71, 43), ('hg106', 76, 43),
                ('dp83', 11, 44), ('mo20', 4, 47), ('ap_row', 17, 41), ('mo17', 23, 49), ('port_house', 28, 49), ('port_house', 31, 49), ('hg109', 36, 49), ('hg44', 58, 48)): h.house(n, x, y)                               # the basin; the saltwife's red roof; the promenade and the cafe
h.put('ap_stallhouse', 84, 15); h.put('umbrella2', 53, 46)
# the doors that only have a line behind them, by the numbers in their names, and the one sign that moved with the bell
DOORS = {(4, 6): (5, 6), (8, 6): (10, 6), (17, 7): (15, 6), (24, 6): (28, 6), (33, 6): (33, 6), (39, 7): (36, 6), (53, 6): (56, 6), (60, 7): (62, 7), (72, 7): (70, 6), (69, 7): (75, 6), (86, 6): (80, 6), (8, 19): (6, 19), (17, 19): (17, 19),
         (74, 21): (74, 19), (78, 19): (80, 19), (6, 30): (5, 30), (12, 30): (13, 30), (65, 34): (65, 34), (70, 34): (73, 34), (78, 29): (78, 29), (82, 38): (82, 38), (66, 43): (67, 43), (73, 43): (71, 43), (10, 44): (11, 44),
         (6, 47): (4, 47), (17, 41): (17, 41), (28, 49): (28, 49), (35, 49): (36, 49), (58, 48): (58, 48)}
SIGNS = {'Bell tower': (41, 54)}
WAIVE = ((22, 49),)                                                                                 # the saltwife's wall stands on it now
# ---- the stage
h.planks(39, 35, 48, 38)
for x in range(43, 46):
    for y in (36, 37, 38): h.tile('lm_carpet_' + ('' if y == 37 else 'n' if y == 36 else 's') + ('' if y == 37 and x != 44 else '') + ('w' if x == 43 else 'e' if x == 45 else 'c' if y == 37 else ''), (x, y))
for x0, x1, y in ((28, 44, 55), (43, 48, 10), (43, 48, 19), (9, 14, 56), (16, 17, 56), (10, 13, 64), (57, 60, 64)):                       # the bunting, from lamp to lamp
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
# ---- signs, and what stands about for a reason
for n, x, y in (('pf_signpost', 42, 8), ('pf_signpost', 3, 29), ('pf_signpost', 80, 42), ('pf_signpost', 55, 55), ('pf_signpost', 15, 55), ('pf_morris', 38, 25), ('pf_morris', 50, 25), ('pf_morris', 47, 40), ('pf_wlamp', 66, 50), ('vb_bell', 38, 52),
                ('lm_banner_w', 41, 33), ('lm_banner_w', 46, 33), ('mn_piano', 39, 35), ('mn_harp', 47, 35), ('pf_logbench', 40, 40), ('pf_logbench', 44, 40), ('pf_logbench', 42, 41),                                      # the stage, and the good seats
                ('pf_hounds', 42, 30), ('pf_fountain', 55, 28), ('pf_stall3', 59, 34), ('pf_planter1', 52, 27), ('pf_planter1', 61, 27),
                ('hb_fishstall', 27, 28), ('hb_fish', 28, 33), ('hb_barrels', 32, 29), ('hb_boxes', 27, 38), ('lm_kiosk', 31, 37), ('pf_stall1', 32, 33), ('hb_barrels', 28, 40), ('pf_stall2', 52, 37),
                ('hb_boat2', 20, 28), ('hb_boat1', 16, 46), ('hb_boat4', 19, 47), ('hb_boat3', 20, 18),
                ('hb_barrel2', 13, 40), ('hb_washline', 9, 47), ('hb_salt0', 20, 51), ('hb_washline', 9, 24), ('pf_logbench', 1, 9), ('hb_cask', 85, 6), 
                ('pf_well', 73, 26), ('hb_boxes', 82, 29), ('pf_stonebench', 37, 57), ('pf_stonebench', 25, 57), ('pf_stonebench', 47, 56), ('pf_stonebench', 83, 56), 
                ('pf_stall0', 77, 50), ('pf_stall4', 53, 53), ('lm_stall_b', 59, 50), ('gl_lamp', 8, 56), ('gl_lamp', 18, 56), ('gl_lamp', 52, 56), ('gl_lamp', 66, 55), ('gl_lamp', 77, 55), ('gl_lamp', 27, 55), ('gl_lamp', 45, 55), ('gl_lamp', 9, 64), ('gl_lamp', 14, 64), ('gl_lamp', 56, 64), ('gl_lamp', 61, 64), ('gl_lamp', 42, 10), ('gl_lamp', 49, 10), ('gl_lamp', 42, 19), ('gl_lamp', 49, 19), ('gl_lamp', 18, 32), ('hb_tubs', 63, 44), ('pf_stall2', 77, 44), ('hb_crates4', 81, 45), ('pf_wagon', 71, 46), ('pf_planter2', 68, 44), ('gl_lamp', 83, 44), ('pf_stall4', 27, 8), ('x_boulder_ice', 1, 31), ('pf_barricade', 1, 33), ('pf_wagon', 7, 32), ('hb_dyeline', 82, 24), ('pf_p_laundry', 14, 24), ('hb_rugline', 67, 20), ('hb_shed', 81, 22), ('pf_morris', 12, 67), ('pf_morris', 59, 67), ('hb_boat2', 3, 64), ('hb_buoy2', 5, 69), ('hb_boat4', 1, 68), ('hb_buoy2', 63, 71), ('gl_lamp', 27, 25), ('gl_lamp', 41, 25)): h.put(n, x, y)
h.trees('tr_oak', (11, 5), (65, 5), (50, 15), (63, 15), (62, 18), (66, 17), (1, 23), (40, 44), (51, 46), (33, 53), (69, 51), (18, 52), (24, 13))
h.trees('nt_blossom', (1, 45), (29, 53)); h.trees('tr_oak2', (26, 15), (60, 16), (9, 47), (12, 47), (86, 31))
for n, x, y in (('nt_azalea2', 53, 43), ('nt_azalea1', 51, 43), ('nt_shrub0', 64, 21), ('nt_azalea0', 1, 17)): h.put(n, x, y)
# ---- the pans.  Pink is old, blue is waiting, white is ready
def pan(k, x0, y0, x1, y1):                                                                         # one pan with its bund round it; the last ones run off the map
    for y in range(y0, min(y1, 71) + 1):
        for x in range(x0, min(x1, 87) + 1): h.tile('%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
for p in (('brx', 24, 61, 30, 62), ('brine', 34, 61, 38, 64), ('brp', 42, 61, 46, 64), ('brx', 47, 61, 53, 63), ('brine', 47, 64, 53, 67), ('brx', 42, 66, 46, 68), ('brp', 16, 61, 18, 66), ('brp', 17, 67, 21, 70), ('brx', 26, 68, 31, 70), ('brine', 16, 71, 24, 73), ('brine', 26, 71, 34, 73),
          ('brp', 66, 60, 73, 63), ('brx', 68, 64, 73, 67), ('brine', 69, 68, 74, 70), ('brp', 70, 71, 74, 73), ('brine', 77, 60, 81, 62), ('brp', 82, 60, 86, 64), ('brp', 77, 63, 81, 65), ('brx', 76, 68, 80, 71), ('brp', 81, 68, 84, 70), ('brine', 85, 68, 89, 73), ('brine', 81, 71, 84, 73)): pan(*p)
h.bridge(32, 61, 32, 71, 'v'); h.bridge(33, 65, 41, 65, 'jetty'); h.bridge(75, 60, 75, 71, 'v'); h.bridge(76, 66, 86, 66, 'jetty')                     # walk the planks
for n, x, y in (('hb_salt0', 39, 63), ('cv_cart_salt', 38, 66), ('cv_cart_salt', 26, 67), ('hb_salt1', 82, 65), ('cv_cart_salt', 78, 67), ('hb_salt0', 84, 65), ('cv_saltblocks', 86, 67)): h.put(n, x, y)
# ---- who lives here, and off whom
L = h.life
L('GROWLITHE', 45, 9, face='down', why='sits with the gate warden, facing the other way'); L('ZORUA', 57, 8, face='up', why='at the mask shop window, trying them on'); L('FIDOUGH', 61, 8, 'sleeps', why='on the warm step of the bakery'); L('HOOTHOOT', 9, 8, 'sleeps', why='works nights with the telescope')
L('DUCKLETT', 21, 5, 'swims', [(20, 6)], why='head of the brine'); L('DUCKLETT', 21, 14, 'swims', [(21, 17)], why='three of them going down through the town one basin at a time'); L('DUCKLETT', 21, 24, 'swims', [(22, 27)], why='the one in front')
L('MEOWTH', 5, 20, 'sleeps', why='on the bottom stair, in the sun'); L('RALTS', 14, 31, face='up', why='outside the dancing school, doing the steps'); L('MACHOKE', 9, 35, 'walks', [(14, 35)], why='between the weighhouse and the cart')
L('CHINGLING', 40, 55, face='up', why='under the Salt Bell, waiting to be asked'); L('MEOWTH', 29, 27, face='down', why='watching the fish'); L('MEOWTH', 30, 35, face='left', why='watching the other fish'); L('CRAMORANT', 32, 27, face='down', why='behind the tubs, very still'); L('PELIPPER', 33, 29, 'flies', [(24, 33), (30, 40)], why='the gulls by the fish stalls: do not stand under it')
L('SWIRLIX', 32, 39, face='up', why='at the caramel cart.  It has been here since it opened'); L('MIMEJR', 41, 39, face='up', why='in front of the good seats, doing what they do on the stage'); L('SMEARGLE', 40, 37, face='left', why='painting the side of the piano'); L('LILLIPUP', 38, 39, face='up', why='with a ticket, or part of one')
L('PIDOVE', 54, 32, 'bolts', why='bathers'); L('PIDOVE', 56, 32, 'bolts', face='left', why='bathers'); L('PIDOVE', 60, 29, 'bolts', face='left', why='bathers'); L('SKITTY', 56, 38, face='right', why='with the breeder, hopes to be cast'); L('IGGLYBUFF', 60, 38, face='left', why='with the breeder, sings')
L('BOUNSWEET', 84, 21, face='down', why='in with the berries at the berry shop, being one'); L('ESPURR', 72, 45, face='down', why='on the step of the row house.  Looks at everyone'); L('MUDBRAY', 74, 47, face='left', why='pulled the cart in from the Marram road'); L('PATRAT', 69, 46, 'bolts', why='on the wagon as soon as nobody looks')
L('ROCKRUFF', 48, 54, face='right', why='Hound Number Three.  It means it'); L('HERDIER', 29, 57, 'sleeps', face='left', why='by the old actor, who does his lines at it'); L('LITWICK', 73, 54, face='left', why='goes round with the lamplighter'); L('CHATOT', 34, 57, face='up', why='on the sea wall, has everybody\'s lines'); L('WINGULL', 51, 52, 'bolts', face='left', why='after what the pies dropped'); None
L('BUIZEL', 21, 46, 'swims', [(21, 41)], why='round the salt boats'); L('LUVDISC', 20, 45, 'swims', [(21, 43)], why='in the basin'); L('MACHOP', 12, 51, 'walks', [(20, 50)], why='carries for the basin')
L('NACLSTACK', 27, 67, face='down', why='takes a bit off each heap'); L('NACLI', 24, 70, face='up', why='follows the raker boy'); L('GARGANACL', 34, 65, 'walks', [(40, 65)], why='pulls the barrow along the planks'); L('FLAMIGO', 67, 64, face='right', why='on one leg, by the oldest pan'); L('FLAMIGO', 66, 65, face='left', why='on the other')
L('WINGULL', 84, 67, 'bolts', why='after what the rakers turn up'); L('WINGULL', 80, 67, 'bolts', face='left', why='after what the rakers turn up'); L('FINNEON', 65, 70, 'swims', [(64, 65)], why='under the harbour causeway')
# ---- past the last pan the salt goes thin and the sand comes through
thin = Canvas(88, 72, '.'); thin.area('w', (84, 58), (90, 58), (90, 74), (84.6, 74), (85, 68), (83, 66), (82, 64.6), (83, 60)); thin = (thin.g == 'w') & h.sand; ts_ = shapes(thin); h.raws += [(1, int(x), int(y), K.P1('cs_wet_%02d' % ts_[y, x])) for y, x in np.argwhere(thin)]
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
