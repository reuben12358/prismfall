"""Saltmere, Old Town (147).

One sentence: a castle nobody has needed for three hundred years, with a town living in it: front doors in the ramparts, washing under the battlements, and a theatre in the great hall.
The big thing: the ramparts.  Four walls of white stone, one below the other from the gate to the sea, and the only way down is by the steps in them.  Everybody has built with his back against a wall, so the streets run along the foot
of one and the top of the next, and wherever you stand you look down on somebody's roof.
What it's built of: the same white stone as the town wall, because that's where they got it, and then the narrowest houses in Saltmere, shoulder to shoulder, one door and one window each: red tile for the oldest, blue when the ships
started bringing it, green where the money ran out.  Nobody has a yard.  The only grass is where something else was: the churchyard, the hall's own court, the
blossom garden, where the castle's ladies used to walk, and the tilting field, that the players camp in.
What nobody else has: the castle.  The keep's last tower, five drums high, and next to it the front of the great hall, with the Playhouse's blue roof and its red banners looking over the top of the wall.
Small places: the gate court between its two towers; the churchyard where the actors are, still getting flowers; the long stair, thirty steps between two walls, the sailors' way home; the Pit, that was the castle's yard, with the
carpet down the steps into it; the people who live in the wall; the lookouts on the sea wall; and the raft in the bay with a stage on it, and an audience in boats."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(88, 72, '='); P = lambda *p: d.area('_', *p); C = lambda *p: d.area('=', *p); G = lambda *p: d.area('.', *p)
d.area('~', (-1, -1), (89, -1), (89, 7), (-1, 7)); d.area('~', (-1, 62), (89, 62), (89, 73), (-1, 73))
# ---- what's laid in flags: the causeway and the gate court, the way down to the Playhouse, the terrace, the Pit.  The rest is cobbles, right up to the doorsteps
P((40, -1), (46, -1), (46, 9), (47, 9), (47, 14), (49, 14), (49, 18), (37, 18), (37, 14), (39, 14), (39, 9), (40, 9)); P((40, 18), (46, 18), (46, 22), (50, 25), (50, 31), (50, 36), (45, 36), (45, 26), (40, 23)); P((0, 36), (18, 36), (19, 34), (38, 34), (39, 35), (87, 35), (87, 38), (0, 38))
P((21, 38), (33, 38), (33, 41), (21, 41)); P((15, 41), (61, 41), (62, 46), (60, 50), (52, 51), (22, 51), (16, 48), (13, 45), (13, 42))
# ---- the only grass: the churchyard, the hall's court, the garden, the players' field, and a strip along the top of the east wall
G((0, 22), (8, 22), (8, 28), (0, 28)); G((20, 20), (38, 20), (38, 28), (20, 28)); G((51, 20), (66, 20), (66, 27), (53, 27), (51, 24)); G((74, 22), (88, 22), (88, 27), (76, 27), (74, 25)); G((66, 51), (88, 50), (88, 54), (66, 54)); G((12, 9), (16, 9), (16, 13), (12, 13)); G((0, 39), (8, 39), (8, 42), (0, 42))
Q = lambda *p: d.area('p', *p, on='.')                                                               # petals
Q((53, 21), (58, 20), (64, 21), (65, 25), (58, 26), (54, 24)); Q((12, 9), (16, 9), (16, 12), (12, 12)); Q((72, 51), (80, 50), (80, 53), (72, 53))
COVER = d.text() + '''
// hedges and beds
20| 51 hh 64 hh
20-21| 51 h
25| 65 ff
12| 12 ff 14 ff
'''
KEY = dict(f=[5638, 5650, 5646], p=[6886, 6886, 6878])
h = Sketch(88, 72, 65, rock('bone'), "0-71| 0", COVER, KEY, water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='bone', sand='Sand shore_2')
h.road(('auto', 'Saltmere Cobbles', 'pf'), (h.c == '=') | (h.c == '_')); h.road(('street', 'warm'), h.c == '_')
# ---- the stone.  A rampart is three rows, its coping and two of face; steps go down through it between two rails (the rails stand outside the columns you walk on)
def steps(x0, x1, y):
    for j in range(3):
        h.bit('stw_stair_long', 0, 5 + j, (x0 - 1, y + j)); h.bit('stw_stair_long', 2, min(5 + j, 6), (x1 + 1, y + j))
        for x in range(x0, x1 + 1): h.bit('stw_stair_long', 1, 5 if j == 0 else 6, (x, y + j))
def drum(x, y, rows):                                                                               # a round tower as high as it has to be
    for j, r in enumerate(rows):
        for c in range(3):
            if any(K.STAMPS['stw_tower_round']['layers'][z][r][c] for z in range(3)): h.bit('stw_tower_round', c, r, (x + c, y + j))
# the town wall, and the Players' Gate in it
h.wall(0, 36, 6); h.wall(49, 87, 6); h.wall_away(39, 0, 4, side='e'); h.wall_away(46, 0, 4)
for x, c in zip(range(39, 47), (0, 1, 2, 2, 2, 2, 3, 4)):
    h.bit('stw_bridge_land', 0, 0, (x, 5))
    for r in range(3): h.bit('stw_arch_wide', c, r, (x, 6 + r))
drum(37, 2, (0, 1, 2, 3, 2, 4, 5)); drum(47, 2, (0, 1, 2, 3, 2, 4, 5))
# the first rampart, under Gate Street, a step lower at the gate court; the second, half way down on either side of the castle
h.wall(0, 7, 19); steps(9, 11, 19); drum(13, 16, (0, 1, 2, 3, 4, 5)); h.wall(15, 34, 17); h.wall(37, 39, 18); steps(41, 44, 18); h.wall(46, 47, 18); h.wall(50, 65, 17); steps(67, 69, 17); h.wall(73, 87, 19); drum(71, 16, (0, 1, 2, 3, 4, 5))
drum(35, 15, (0, 1, 2, 3, 4, 5)); drum(48, 15, (0, 1, 2, 3, 4, 5))
h.wall(0, 7, 28); steps(9, 11, 28); h.wall(13, 17, 28); h.wall(38, 44, 27); steps(46, 48, 27); h.wall(50, 68, 27); steps(70, 72, 27); h.wall(74, 87, 27)
# the third, above the Pit, and the long stair down the west side of it
h.wall(13, 20, 38); steps(22, 31, 38); h.wall(33, 56, 38); steps(58, 60, 38); h.wall(62, 68, 38); steps(70, 72, 38); h.wall(75, 87, 40); drum(73, 37, (0, 1, 2, 3, 4, 5)); h.wall_away(12, 38, 50, side='e'); h.put('stw_post_square', 12, 38)
h.wall(0, 8, 48); h.wall(0, 8, 51); h.wall(12, 26, 51)
for j in range(8):
    for c in range(3): h.bit('stw_stair_long', c, 6 if j == 7 and c else j, (9 + c, 46 + j))
# the fourth, above the Ropewalk, and the sea wall
steps(28, 32, 51); h.wall(34, 53, 51); steps(55, 57, 51); h.wall(59, 62, 51); drum(63, 50, (0, 1, 2, 3, 2, 4, 5)); h.wall(65, 87, 54)
h.wall(0, 17, 60); h.wall(23, 54, 60); steps(56, 58, 60); h.wall(60, 71, 60); h.wall(77, 87, 61); h.put('stw_bastion', 18, 60); h.put('stw_bastion', 72, 60)
for x, y in ((32, 18), (64, 18), (66, 28), (19, 39), (25, 52), (7, 49)):                                                                 # ivy, where it hasn't been pulled off the ramparts
    for r in (0, 1): h.bit('stw_wall_doors', 7, r, (x, y + r))
# ---- the castle: the Playhouse's roof over the top of the hall's old front, the windows and the great door in it, a round tower at one end and the keep's last tower at the other
def part_of(name, x, y, rows):
    for j, r in enumerate(rows):
        for c in range(K.STAMPS[name]['w']):
            if any(K.STAMPS[name]['layers'][z][r][c] for z in range(3)): h.bit(name, c, r, (x + c, y + j))
part_of('townhall', 23, 21, range(7))
for x in range(20, 34):
    for r, y in ((0, 28), (1, 29), (1, 30), (1, 31), (1, 32), (2, 33)):
        if not (26 <= x <= 28 and y > 30): h.bit('stw_wall_m', 0, r, (x, y))
for c, x in ((3, 20), (4, 21), (5, 22), (6, 24), (6, 30), (3, 31), (4, 32), (5, 33)):
    for r in (0, 1): h.bit('stw_wall_windows', c, r, (x, 30 + r))
drum(18, 25, (0, 1, 2, 3, 2, 3, 2, 4, 5)); h.put('stw_tower_step', 33, 24)
# ---- the houses, from the gate down.  Everybody's back is against a wall
for n, x, y in (('mo17', 2, 14), ('port_house', 7, 13), ('port_house', 10, 13), ('dp35', 17, 14), ('dp30', 21, 14), ('mo20', 26, 13), ('ap_row', 31, 13), ('port_house', 35, 13),                     # Gate Street, west
                ('port_house', 51, 13), ('ap_row', 54, 13), ('ap_row', 58, 13), ('mo17', 62, 14), ('dp30', 72, 13), ('dp35', 76, 13), ('mo18', 81, 13),                                               # Gate Street, east
                ('dp30', 13, 26), ('port_house', 17, 26),                                                                                                                                             # Chapel Court
                ('mo17', 1, 35), ('dp35', 6, 35), ('port_house', 13, 35), ('port_house', 16, 35),                                                                                                     # the terrace, west of the castle
                ('ap_row', 39, 34), ('port_house', 43, 34), ('mo20', 51, 34), ('hg43', 59, 34), ('dp35', 64, 34), ('port_house', 75, 34), ('port_house', 78, 34), ('dp59', 82, 34),                   # and east of it: the Little Lantern; the costumier at the end
                ('mo20', 1, 46), ('port_house', 6, 46), ('mo17', 54, 46),                                                                                                                             # the top of the long stair; the baker's
                ('ap_row', 64, 46), ('port_house', 68, 46), ('mo17', 76, 46), ('dp35', 81, 46), ('dp30', 85, 46),                                                                                     # Weavers' Row
                ('dp30', 1, 56), ('ap_row', 6, 56), ('port_house', 13, 56), ('dp35', 16, 56), ('hg44', 21, 56), ('port_house', 35, 56), ('port_house', 38, 56), ('mo17', 41, 56), ('ap_row', 46, 56), ('gl_cottage', 50, 56), ('port_house', 61, 56),          # the Ropewalk, with the cafe
                ('stw_gate_low_door', 37, 40), ('stw_gate_low_door', 68, 56), ('stw_gate_low_door', 75, 56), ('stw_gate_low_door', 83, 56)): h.house(n, x, y)                                          # and the ones who live in the wall itself
h.put('ap_stallhouse', 24, 51); h.put('stw_balcony_wall', 64, 39)
# the doors that only have a line behind them, by the numbers in their names
DOORS = {(1, 14): (2, 14), (25, 13): (7, 13), (9, 13): (17, 14), (79, 13): (21, 14), (61, 13): (26, 13), (34, 13): (31, 13), (75, 13): (35, 13), (22, 14): (51, 13), (83, 13): (54, 13), (5, 14): (58, 13), (52, 14): (62, 14), (29, 14): (72, 13), (56, 14): (76, 13), (86, 14): (81, 13),
         (70, 14): (13, 26), (2, 34): (17, 26), (17, 34): (1, 35), (41, 34): (6, 35), (14, 35): (13, 35), (5, 35): (16, 35), (39, 34): (39, 34), (45, 35): (43, 34), (65, 34): (51, 34), (68, 35): (64, 34), (3, 46): (75, 34), (54, 35): (82, 34),
         (5, 46): (1, 46), (64, 50): (6, 46), (54, 46): (54, 46), (3, 56): (64, 46), (67, 52): (68, 46), (14, 55): (76, 46), (8, 56): (81, 46),
         (17, 56): (1, 56), (51, 56): (6, 56), (73, 56): (13, 56), (44, 56): (16, 56), (20, 56): (21, 56), (82, 56): (35, 56), (41, 56): (41, 56), (78, 56): (46, 56), (86, 56): (10, 13)}
SIGNS = {'Little Lantern sign': (56, 35)}
for x, y in ((35, 39), (40, 39), (42, 39), (51, 39), (66, 55), (71, 55), (73, 55), (78, 55), (80, 55), (85, 55)):                                                                           # their windows
    for r in (0, 1): h.bit('stw_wall_doors', 6, r, (x, y + r))
# ---- the carpet, out of the great door, down the steps and into the Pit, and the sun in the floor at the end of it, where everybody stands
def carpet(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile('lm_carpet_' + ((('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
part_of('stw_gate_open', 26, 31, range(3)); carpet(26, 34, 28, 42); h.tile('lm_carpet_c', (27, 33), (27, 34))
sun = K.STAMPS['lm_sun']['layers']; h.raws += [(1, 25 + i, 43 + j, sun[z][j][i]) for z in range(3) for j in range(5) for i in range(5) if sun[z][j][i]]
# ---- washing and bunting, strung from wall to wall
for x0, x1, y in ((41, 44, 3), (40, 45, 11), (36, 44, 36), (57, 62, 36), (13, 18, 36), (35, 48, 41)):
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
for x, y in ((28, 17), (51, 17), (16, 38), (2, 48), (80, 54)): h.put('pf_p_laundry', x, y)
# ---- signs, and the iron lamps, each leaning out over the way it lights
for n, x, y in (('pf_signpost', 24, 33), ('pf_signpost', 56, 34), ('pf_signpost', 39, 15), ('pf_morris', 22, 41), ('gl_lamp', 40, 3), ('gl_lamp', 45, 3),
                ('lamp_r', 39, 9), ('lamp_l', 45, 9), ('lamp_l', 23, 13), ('lamp_r', 57, 13), ('lamp_l', 7, 30), ('lamp_r', 45, 20), ('lamp_l', 18, 34), ('lamp_r', 34, 34), ('lamp_l', 48, 30), ('lamp_r', 73, 30), ('lamp_r', 12, 41), ('lamp_l', 60, 41), ('lamp_r', 73, 43), ('lamp_l', 32, 54), ('lamp_r', 54, 54), ('gl_lamp', 40, 56),                                          # the one on the Ropewalk has to be relit
                # Gate Street
                ('pf_well', 4, 16), ('hb_barrel2', 12, 14), ('hb_cask', 30, 12), ('hb_barrel2', 66, 12), ('hb_cask', 69, 12), ('hb_barrels', 79, 14), ('pf_wagon', 74, 16), ('pf_planter0', 55, 14), ('pf_stall1', 82, 16), ('hb_boxes', 86, 17), ('pf_logbench', 78, 18),
                # Chapel Court and the churchyard
                ('hb_keg', 11, 26), ('hb_barrel2', 15, 26),
                # the garden
                ('gazebo', 58, 17), ('pf_stonebench', 55, 20), ('pf_stonebench', 63, 24), ('nt_azalea2', 63, 25), ('nt_azalea1', 52, 25),
                # the players' field
                ('wr_tent_r', 77, 22), ('wr_tent_b', 85, 22), ('sh_campfire', 80, 24), ('wr_supply', 83, 22),
                # the terrace
                ('umbrella2', 55, 29), ('hb_barrel2', 54, 34), ('hb_rugline', 67, 33), ('hb_cask', 45, 33), ('hb_barrel2', 11, 34), ('pf_planter2', 84, 36), ('pf_stonebench', 77, 39), ('pf_stonebench', 84, 39), ('mn_dummy', 80, 35),
                # the top of the long stair
                ('hb_washline', 5, 39), ('hb_boxes', 0, 39),
                # the Pit
                ('pf_logbench', 18, 43), ('pf_logbench', 18, 46), ('pf_logbench', 21, 48), ('pf_logbench', 34, 49), ('pf_logbench', 36, 44), ('pf_logbench', 27, 49), ('pf_stall3', 42, 42), ('pf_stall4', 45, 44), ('lm_kiosk', 41, 48), ('hb_boxes', 51, 41), ('hb_barrel2', 58, 46), ('pf_planter1', 33, 41), ('pf_planter1', 19, 41),
                # Weavers' Row
                ('pf_p_loom', 71, 47), ('hb_dyeline', 65, 48), ('hb_rugline', 78, 49), ('hb_dyeline', 83, 48), ('pf_p_vat_b', 74, 48), ('pf_p_vat_r', 75, 49), ('pf_p_vat_y', 74, 50), ('pf_p_loom', 86, 47), ('pf_stonebench', 67, 52),
                # the Ropewalk and the lookouts
                ('hb_crates4', 2, 58), ('hb_barrels', 47, 57), ('hb_post1', 10, 57), ('hb_post1', 53, 57), ('hb_fish', 64, 57), ('hb_barrel2', 72, 56), ('pf_stonebench', 19, 60), ('pf_stonebench', 74, 60), ('hb_cask', 11, 56), ('hb_tables', 18, 58), ('hb_keg', 31, 57), ('hb_boxes', 78, 58), ('pf_p_net', 86, 57), ('hb_barrel2', 54, 58),
                # the raft, the landing, and the sea on both sides
                ('hb_boat1', 52, 64), ('hb_boat3', 62, 65), ('hb_boat2', 51, 67), ('hb_wheelhouse', 58, 64), ('hb_boat4', 62, 68), ('hb_boat1', 73, 67), ('hb_buoy2', 80, 67), ('pf_seastack', 4, 65), ('ck_boulder', 9, 69), ('pf_seastack2', 83, 68), ('ck_boulder', 46, 69), ('hb_buoy2', 14, 66), ('hb_boat2', 6, 3), ('hb_boat4', 30, 2), ('hb_boat1', 55, 3), ('hb_buoy2', 24, 4), ('hb_buoy2', 66, 3), ('pf_seastack2', 76, 1), ('ck_boulder', 14, 1)): h.put(n, x, y)
h.tile('hb_rope', (5, 59), (15, 59), (29, 59), (37, 58), (45, 59), (51, 59))                                                             # the new rope, coiled, all along the walk
for x, y, c in ((1, 23, 3), (3, 23, 5), (5, 23, 3), (2, 26, 5), (4, 26, 3), (6, 25, 5)):                                                 # the actors' stones
    for r in (4, 5): h.bit('gl_graves', c, r, (x, y + r - 4))
for c in (0, 1):                                                                                                                         # the spouts in the walls, where people fill their jugs
    for r in (0, 1): h.bit('stw_channel', c, r, (18 + c, 19 + r), (14 + c, 40 + r))
h.planks(56, 63, 58, 64, 'pier'); h.planks(54, 65, 61, 68, 'pier')
h.planks(27, 66, 34, 69); h.put('wr_tent_b', 31, 65); h.put('lm_banner_w', 27, 66); h.put('lm_banner', 30, 66)                            # the floating stage, and the house is full
for n, x, y in (('hb_boat1', 23, 65), ('hb_boat2', 22, 68), ('hb_boat3', 25, 70), ('hb_boat4', 29, 70), ('hb_boat1', 33, 70), ('hb_boat2', 36, 68), ('hb_boat3', 37, 65)): h.put(n, x, y)
h.trees('nt_blossom', (13, 11), (21, 24), (51, 23), (63, 21), (36, 22), (72, 52), (78, 52), (39, 24))
h.trees('tr_oak', (25, 20), (30, 21), (0, 24), (67, 10), (74, 23), (9, 41), (67, 31), (14, 48), (85, 52)); h.trees('tr_oak2', (34, 21), (82, 52), (58, 49))
# ---- who lives here, and off whom
L = h.life
L('STOUTLAND', 44, 12, 'sleeps', why='under the gate; everybody steps over it'); L('LITLEO', 6, 15, face='left', why='belongs to the child, does as it likes'); L('DELCATTY', 14, 14, face='down', why='has the blossom to itself'); L('GLAMEOW', 52, 14, 'sleeps', why='on the step in the sun')
L('CUBONE', 3, 25, face='up', why='sits with one of the graves'); L('PHANTUMP', 7, 24, face='left', why='the churchyard has a tree and this came with it'); L('MISDREAVUS', 5, 25, 'flies', [(2, 22), (7, 23)], why='was in the chorus')
L('SUDOWOODO', 32, 26, face='down', why='stands with the scenery in the hall\'s court and has never been found out'); L('ZIGZAGOON', 10, 24, 'grazes', why='works the steps');
L('DEERLING', 55, 23, 'grazes', why='in the blossom, the colour of it'); L('DEERLING', 57, 25, 'grazes', why='the other one'); L('FLABEBE', 55, 22, 'flies', [(61, 24), (53, 26)], why='from tree to tree'); L('CHERRIM', 54, 25, 'sleeps', why='shut, until the sun gets round')
L('MRMIME', 78, 26, face='right', why='rehearsing a wall'); L('HITMONTOP', 85, 26, face='left', why='rehearsing'); L('LUDICOLO', 81, 22, face='down', why='rehearsing, or just happy'); L('PONYTA', 76, 26, 'grazes', why='pulls the players\' wagon');
L('JIGGLYPUFF', 38, 48, face='down', why='giving a recital'); L('LICKITUNG', 36, 48, 'sleeps', why='was listening'); L('GROWLITHE', 38, 50, 'sleeps', why='was listening'); L('SNUBBULL', 38, 46, face='down', why='is not going to')
L('CHATOT', 23, 46, face='right', why='in the front row, one line ahead'); L('PACHIRISU', 53, 48, face='up', why='outside the baker\'s'); L('STARLY', 45, 49, 'bolts', why='three after the crumbs'); L('STARLY', 47, 49, 'bolts', face='left', why='the second'); L('STARLY', 48, 42, 'bolts', face='left', why='the third')
L('LAMPENT', 62, 37, face='down', why='hangs about outside the Little Lantern, and nobody has said anything'); L('HATENNA', 8, 47, 'bolts', face='down', why='at the top of the long stair, and doesn\'t like company'); L('FURFROU', 76, 58, face='down', why='being seen'); L('PANCHAM', 79, 36, face='right', why='carries for the costumier')
L('SPINARAK', 69, 48, face='right', why='at the loom, not on it'); L('LEAVANNY', 84, 47, face='left', why='measures whoever walks past');
L('MACHOKE', 8, 58, 'walks', [(20, 58)], why='carries the new rope down to the landing'); L('MACHOKE', 49, 59, face='left', why='waits for the other end of it'); L('WINGULL', 67, 58, 'bolts', why='two for the fish'); L('WINGULL', 68, 59, 'bolts', face='left', why='two for the fish')
L('SEEL', 29, 68, face='down', why='top of the bill'); L('SPHEAL', 25, 67, 'swims', [(24, 64)], why='has seen it before and claps anyway'); L('POLIWAG', 35, 67, 'swims', [(36, 71)], why='swims in without paying'); L('POLIWAG', 35, 64, 'swims', [(29, 64)], why='so does this'); L('STARYU', 50, 4, 'swims', [(53, 2)], why='under the causeway'); L('PELIPPER', 20, 3, 'flies', [(34, 5), (12, 4)], why='along the wall')
WAIVE = ((61, 14), (79, 14), (83, 14), (2, 35), (17, 35), (14, 41), (15, 41), (47, 45), (64, 51), (14, 56), (60, 56), (61, 56))           # plain ground in front of the old doors, with a house or a spout on it now
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
