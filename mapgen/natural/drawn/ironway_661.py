"""The Ironway (661).

ONE SENTENCE   One long slope, green at the bottom and burnt at the top, and the old ore line goes straight up it.
THE BIG THING  The slope: a brown face that comes in at the top left and goes out at the bottom right, corner to corner.  Everything under it is Elowen's and grows, everything over it is Ashkaar's
               and is ash; where you climb it you go from one to the other in three steps.  A second face stands on the first, with the closed spur on its lip.
WHO            The gang that lays the line (Timburr and Machoke with them), the Carkol that run on it whether it's open or not, the Aron that eat it.  In the green, Cyclizar and Flamigo.
SMALL PLACES   1. the truce line: a wall from wood to wood across both roads, and the only way through it is the signal house; two flags, one table   2. the rockfall on the low line, and the gang's camp beside it   3. the shut mine, and the ochre it has bled ever since, down the face and into
               the brook   4. the cart that got away: from the spur's lip, down the incline, to where the Aron found it   5. the clearing up the brook that nobody has burnt yet
0 the green, 3 the burnt, 6 the spur."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(80, 56, '#'); A = d.area
# ---- whose wood: Elowen's round the west, rust along the foot of the slope, burnt on top of it
A('D', (30, 20), (46, 27), (54, 36), (66, 44), (72, 57), (44, 57), (40, 48), (34, 40), (31, 28)); A('D', (30, -1), (50, -1), (46, 12), (34, 12)); A('K', (48, -1), (81, -1), (81, 57), (71, 57), (66, 40), (50, 32), (30, 18), (44, 12))
# ---- the green
A('.', (-1, 25), (10, 25), (14, 27), (24, 25), (33, 23), (39, 25), (45, 28), (50, 36), (58, 39), (62, 40), (60, 45), (54, 45), (48, 48), (40, 47), (33, 45), (26, 43), (18, 44), (11, 47), (5, 46), (-1, 43))
A('.', (2, 26), (1, 17), (3, 12), (9, 9), (15, 11), (14, 16), (9, 18), (10, 26))
A('D', (33, 32), (40, 31), (41, 34), (38, 37), (34, 36)); A('#', (12, 24), (20, 23), (22, 26), (14, 27)); A('D', (46, 42), (51, 41), (52, 45), (47, 47)); A('#', (13, 44), (20, 44), (17, 47), (12, 47))
# ---- the burnt
A('.', (50, 20), (62, 20), (67, 19), (72, 22), (79, 24), (81, 24), (81, 40), (77, 44), (79, 50), (77, 54), (72, 53), (71, 46), (72, 40), (68, 37), (64, 36), (58, 34), (50, 34), (47, 26))
A('.', (34, 11), (40, 9), (52, 10), (62, 9), (68, 11), (69, 18), (34, 18)); A('D', (45, 8), (49, 8), (50, 12), (46, 12)); A('K', (70, 24), (77, 23), (78, 27), (71, 27)); A('K', (73, 33), (78, 33), (77, 38), (73, 38)); A('.', (41, 25), (45, 26), (47, 30), (41, 30)); A('K', (50, 25), (53, 25), (54, 28), (50, 28))
# ---- the brook, and what the mine puts in it
d.run('~', 4, (20, -3), (21, 6), (23, 14), (24, 21), (29, 27), (30, 38), (33, 45), (37, 50), (39, 59)); d.run('~', 4, (56, 22), (58, 26), (61, 29), (64, 33), (64, 43), (58, 48), (49, 51), (37, 51)); A('~', (53, 20), (58, 20), (60, 23), (57, 26), (53, 24))
# ---- the line's own bed: grey below, cinder above
B = lambda ch, *p: d.run(ch, 3, *p, off='~'); B('_', (-2, 29.5), (46, 29.5), (46, 40)); B('_', (-2, 40.5), (52, 40.5), (52, 36)); B('=', (52.5, 32), (52.5, 30.5), (82, 30.5)); B('=', (67.5, 31), (67.5, 20)); B('=', (67.5, 16), (67.5, 13.5), (34, 13.5)); 
for y, x in ((28, 27), (28, 32), (39, 28), (39, 33)): d.g[y:y + 3, x] = '_'
d.g[29:32, 58] = '='; d.g[29:32, 65] = '='                                                                # the bed runs right up to the decks
A('.', (39, 53), (50, 53), (58, 50), (66, 45), (67, 48), (60, 53), (51, 56), (40, 56))
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (39, 53), (50, 53), (58, 50), (66, 45), (67, 48), (60, 53), (51, 56), (40, 56))
G('l', (1, 14), (8, 9), (15, 11), (11, 14), (3, 20)); G('l', (-1, 32), (6, 32), (9, 35), (6, 38), (-1, 38)); G('l', (-1, 24), (6, 24), (4, 27), (-1, 27)); G('l', (24, 32), (27, 32), (27, 38), (24, 38)); G('l', (20, 42), (29, 43), (32, 48), (20, 46))
G('r', (33, 23), (39, 24), (45, 28), (33, 28)); G('r', (47, 31), (50, 36), (50, 39), (47, 39)); G('r', (36, 42), (46, 42), (48, 48), (36, 48)); G('r', (53, 42), (62, 40), (60, 46), (50, 48))
G('a', (60, 21), (66, 21), (66, 27), (62, 26)); G('a', (47, 26), (52, 20), (53, 24), (50, 29)); G('a', (64, 33), (69, 33), (72, 41), (66, 37)); G('a', (73, 38), (82, 33), (82, 41), (77, 46), (72, 47)); G('a', (72, 49), (75, 53), (72, 55)); G('a', (52, 9), (62, 8), (66, 11), (56, 12)); G('a', (34, 15), (42, 15), (42, 17), (34, 17)); G('a', (71, 20), (82, 22), (82, 28), (77, 28))
d.g[24:27, 20:24] = '#'; d.g[44:48, 11:22] = '#'                                                        # the wood comes down to both ends of the truce line, and to the water
COVER = d.text(); KEY = dict(l='tg_lime', r='tg_rust', a='tg_ash')
h = Sketch(80, 56, 60, rock('brown'), "0-55| 0", COVER, KEY, wood=['tr_oak', 'tr_oak2', 'nt_lime'], wood2={'D': ['x_tree_rust', 'x_pine_rust', 'x_tree_rust'], 'K': ['x_dead_char', 'x_tree_char', 'x_pine_char']}, water=('auto', 'Still water', 'rejuvenation'), roads=[('patch', 'S_floorpatch_'), ('patch', 'L_floorpatch_')], steps='brown')
edge(h, 1, (0, -1), (25, 3), (26, 8), (27, 14), (28, 19), (29, 23), (38, 25), (45, 28), (49, 35), (58, 38), (67, 46), (69, 57))
edge(h, 2, (0, -1), (26, 1), (27, 6), (28, 12), (29, 17), (30, 22), (40, 24), (47, 27), (50, 34), (59, 37), (68, 45), (70, 57))
edge(h, 3, (0, -1), (28, 4), (29, 10), (30, 15), (31, 21), (42, 23), (48, 26), (51, 33), (60, 36), (69, 44), (71, 57))
edge(h, 4, (0, -1), (29, 2), (30, 8), (31, 13), (32, 19), (70, 16), (73, 12), (76, 9), (79, 6))
edge(h, 5, (0, -1), (30, 0), (31, 6), (32, 11), (33, 18), (69, 15), (72, 11), (75, 8), (78, 5))
edge(h, 6, (0, -1), (32, 4), (33, 9), (34, 17), (68, 17), (69, 14), (71, 10), (74, 7), (77, 4))
h.settle(); h.flight(51, 33, 3, 3, 'brown'); h.flight(66, 17, 3, 3, 'brown'); INCLINE = [(1, x, y, K.P1('st_brown1')) for x, a, b in ((52, 33, 35), (67, 17, 19)) for y in range(a, b + 1)]
h.keep(661, (11, 31, 23, 37)); h.planks(27, 28, 32, 30, 'pier'); h.planks(28, 39, 33, 41, 'pier'); h.planks(58, 29, 65, 31, 'pier')
ASH = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]; SOOT = K.P1('wf_e00'); BED = K.P1('S_floorpatch_00'); CINDER = K.P1('L_floorpatch_00')
up = (h.ht > 0) & ~h.box(62, 36, 65, 38) & ~h.box(11, 31, 23, 37) & ~h.box(58, 29, 65, 31); h.raws += INCLINE; h.raws += [(0, int(x), int(y), SOOT if h.c[y, x] in '#DK' else ASH[y % 2][x % 2]) for y, x in np.argwhere(up)]      # over the slope the ground itself is ash
# ---- the rails, length by length
def rail(k, *cells):
    for x, y in cells: h.raws.append((2, x, y, K.P1('cv_rail_' + k)))
rail('h', *[(x, 29) for x in [*range(0, 41), 43, 44]]); rail('sw', (46, 29)); rail('v', *[(46, y) for y in range(33, 40)])                                             # the low line, and the gap in it
rail('h', *[(x, 40) for x in range(0, 52)]); rail('nw', (52, 40)); rail('v', *[(52, y) for y in range(31, 40)]); rail('se', (52, 30)); rail('h', *[(x, 30) for x in range(53, 80) if x != 67])   # up from the ford and away
rail('v', *[(67, y) for y in range(14, 30)]); rail('sw', (67, 13)); rail('h', *[(x, 13) for x in range(36, 67) if x not in (47, 48, 53)]); h.raws += [(2, 67, 30, K.P1('cv_points')), (2, 46, 40, K.P1('cv_points'))]     # the closed spur
rust = h.wet & (h.box(50, 18, 67, 55) | h.box(35, 48, 51, 55)); h.dyes = {'r': rust, 'y': ND.binary_erosion(rust, np.ones((3, 3)))}
# ---- the truce line: shut across the low line, shut across the ford road, and everything that wants to go over goes through the signal house, one at a time
h.raws += [(2, 23, y, K.P1('nr_wall_v')) for y in (27, 28, 29, 30)] + [(0, 23, 29, BED), (1, 23, 29, K.P1('cv_rail_h'))]
h.raws += [(2, 11, y, K.P1('nr_wall_v')) for y in (38, 39, 40, 41, 42, 43)] + [(0, 11, 40, BED), (1, 11, 40, K.P1('cv_rail_h'))]
def brush(L, ts, laid=h.brush):
    laid(L, ts)                                                                                          # undergrowth goes the colour of the wood it's under: green, rust, charcoal
    for z in (1, 2):
        for i in range(3):
            was = L[z] == h.hedge[i]; L[z][was & (h.ht > 0)] = themes.TINT['hedge_char'][i]; L[z][was & (h.ht == 0) & h.box(31, 18, 79, 55)] = themes.TINT['hedge_rust'][i]; L[z][was & h.box(33, 0, 47, 11)] = themes.TINT['hedge_rust'][i]
h.brush = brush
def cart(n, x, y): h.raws += [(0, x, y, CINDER if h.ht[y, x] else BED), (1, x, y, K.P1('cv_rail_h')), (2, x, y, K.P1(n))]
for x in (40, 41, 43): cart('cv_cart', x, 13)
# ---- things, and why
for n, x, y in (('pf_signpost', 8, 43), ('fw_ban_e', 10, 36), ('wr_ban_ash', 14, 41), ('wr_tent_b', 1, 33), ('hb_tables', 5, 35), ('wr_firering', 4, 34),                       # the truce post: a flag each, a table between them
                ('x_boulder_earth', 46, 29), ('x_boulder_earth', 47, 31), ('x_boulder_earth', 45, 33), ('nt_rocks_s0', 45, 32), ('nt_rocks_s2', 48, 33), ('hb_plank', 35, 27), ('cv_tools', 42, 30),                      # the rockfall
                ('gl_shed', 35, 31), ('sh_campfire', 34, 37), ('hb_boxes', 39, 35), ('cv_lamp_on', 40, 36), ('hb_washline', 41, 34), ('pf_sigpole', 48, 41),                                                               # the gang's camp
                ('pf_minemouth', 54, 17), ('wr_pal_hb', 53, 19) if 0 else ('cv_lamp_off', 58, 19), ('cv_pump', 51, 21),                                                                                              # the mine, and the pump that gave up
                ('pf_signpost', 43, 14), ('cv_lever_l', 34, 12), ('cv_nest', 36, 11), ('hb_shed', 37, 14) if 0 else ('cv_tools', 45, 15),                                                                             # the closed spur
                ('x_boulder_rust', 70, 21), ('x_boulder_rust', 69, 24), ('cv_cart', 71, 23), ('nt_rocks_s0', 69, 23),                                                                                                 # the cart that got away
                ('pf_signpost', 71, 33), ('pf_sigpole', 65, 26), ('x_boulder_earth', 28, 24), ('x_boulder_earth', 60, 38), ('nt_log', 5, 21), ('wr_bones0', 77, 48)): h.put(n, x, y)
for n, x, y in (('tr_oak', 9, 13), ('nt_lime', 6, 18), ('tr_oak2', 3, 22), ('tr_oak', 14, 23), ('nt_lime', 21, 45), ('tr_oak2', 1, 44), ('tr_oak', 25, 35), ('nt_lime', 3, 25),
                ('x_tree_rust', 32, 25), ('x_pine_rust', 40, 24), ('x_pine_rust', 48, 37), ('x_pine_rust', 37, 44), ('x_tree_rust', 42, 45), ('x_pine_rust', 57, 43), ('x_pine_rust', 49, 47), ('x_tree_rust', 54, 38), ('x_tree_rust', 41, 55), ('x_pine_rust', 45, 55), ('x_tree_rust', 48, 55), ('x_pine_rust', 52, 54), ('x_tree_rust', 55, 52), ('x_pine_rust', 58, 53), ('x_tree_rust', 59, 51), ('x_pine_rust', 63, 48), ('x_tree_rust', 65, 46),
                ('x_dead_char', 61, 23), ('x_dead_char', 64, 25), ('x_pine_char', 50, 27), ('x_dead_char', 66, 35), ('x_tree_char', 77, 42), ('x_dead_char', 73, 44), ('x_dead_char', 57, 27) if 0 else ('x_pine_char', 78, 25), ('x_dead_char', 59, 11), ('x_dead_char', 66, 11), ('x_pine_rust', 40, 9), ('x_dead_char', 74, 21)): h.tree(n, x, y)
# ---- who lives here
L = h.life
L('CYCLIZAR', 6, 27, 'walks', [(21, 27)], why='racing whatever comes along the line, as far as the wall'); L('CYCLIZAR', 4, 28, 'walks', [(19, 28)], why='losing')
L('FLAMIGO', 24, 19, 'swims', [(25, 19)], face='down', why='on one leg in the brook, where it is still clean'); L('FLAMIGO', 26, 22, 'swims', [(26, 23)], face='left', why='the same'); L('FLAMIGO', 25, 24, 'swims', [(26, 24)], face='right', why='the same, other leg')
L('FLAAFFY', 7, 16, 'grazes', why='the clearing is its own'); L('FLAAFFY', 11, 12, 'sleeps', why='it was here first')
L('THROH', 10, 41, 'stands', face='right', why='bows to the one on the other side, every morning'); L('SAWK', 12, 41, 'stands', face='left', why='bows back; they used to spar, and then somebody built a wall'); L('GOLETT', 3, 42, 'stands', face='down', why='has stood at the border so long that people hang their coats on it')
L('MACHOKE', 44, 33, 'stands', face='right', why='shifting the rockfall with its hands'); L('TIMBURR', 43, 36, 'walks', [(43, 32), (42, 32), (42, 37)], why='carries sleepers up to the gap and goes back for another'); L('DRILBUR', 48, 35, 'grazes', why='is making it worse')
L('CARKOL', 77, 30, 'walks', [(69, 30), (69, 29), (77, 29)], why='runs the line whether anybody opens it or not'); L('ROLYCOLY', 78, 29, 'walks', [(71, 29), (71, 31), (78, 31)], why='learning the line')
L('ARON', 72, 22, 'stands', face='left', why='eating the cart that got away'); L('ARON', 72, 23, 'stands', face='left', why='eating the other side of it'); L('LAIRON', 70, 26, 'sleeps', why='has eaten a cart')
L('SKARMORY', 37, 11, 'stands', face='left', why='nests on a line that is closed; it checked'); L('TORKOAL', 58, 28, 'stands', face='down', why='likes the ground here, it is still warm') if 0 else None
L('DRUDDIGON', 75, 47, 'sleeps', face='left', why='out of the wind, on warm ash'); L('SALANDIT', 56, 40, 'bolts', why='came down for the ochre')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
