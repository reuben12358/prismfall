"""The Long Drop (672).
ONE SENTENCE   It's one hole, straight down to Ironreach, and you go round it: every landing is a ring round the same black shaft, and every ring is smaller and darker than the one above.
THE BIG THING  The shaft, with the cage hanging in it.  The road comes in at the top, goes through the gate and down round it: left, right, left, and out at the foot.  You can see what you're going down
               through, because every flight is cut in a different rock: brown under the grass, then grey, then blue, then black, then violet where nobody has seen the sun.
WHO            Whoever works on the haul, whoever eats what falls off it, and whoever likes it dark.
SMALL PLACES   1. the winding yard and the gate      2. the burglar's side of the first ring      3. the pit-fighters' ring, by the adit with the handprint on it
               4. the stoker's fire, half way: the last place anybody sits down      5. the lamps that aren't lamps      6. the sump at the bottom, and what comes to it
15 the rim, then 12, 9, 6 and 3 the rings, 0 the foot.

WHAT IT IS BUILT OF   The winding yard is Ironreach's, a hundred and thirty rows early: black clay, out of the hole, the same as the houses at the bottom of it.  Halfway down there's one plank shed, because nobody was going to
               carry clay to it.
NOBODY ELSE HAS   The shaft."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 64, 130
d = Canvas(W, H, '#'); lv = np.full((H, W), 15)
def ring(n, *p):
    """a piece of floor, by its corners, and how high it lies"""
    lv[d.area('.', *p, on='#')] = n
ring(15, (26, -1), (40, -1), (41, 3), (47, 4), (53, 8), (54, 13), (50, 17), (45, 18), (41, 20), (23, 20), (19, 18), (11, 17), (7, 12), (9, 7), (17, 5), (25, 3))
ring(12, (24, 22), (43, 22), (50, 25), (54, 30), (54, 36), (51, 41), (45, 43), (39, 45), (22, 45), (16, 44), (12, 39), (13, 32), (17, 26))
ring(9, (16, 47), (28, 47), (38, 47), (48, 48), (51, 53), (50, 60), (52, 64), (49, 68), (41, 69), (33, 69), (21, 67), (16, 65), (13, 61), (8, 60), (8, 57), (12, 57), (13, 53), (15, 51)); ring(9, (9, 56), (12, 56), (12, 58), (9, 58))
ring(6, (38, 71), (47, 71), (49, 75), (47, 81), (43, 85), (37, 87), (31, 89), (21, 89), (17, 85), (16, 79), (19, 74), (25, 72), (33, 71))
ring(3, (21, 91), (30, 91), (38, 91), (44, 92), (49, 93), (52, 94), (52, 99), (49, 102), (43, 105), (37, 106), (35, 107), (30, 107), (25, 104), (22, 100), (17, 98), (13, 98), (13, 95), (17, 95), (20, 93))
ring(0, (30, 109), (35, 109), (39, 112), (40, 117), (37, 121), (35, 126), (35, 131), (30, 131), (29, 126), (26, 122), (21, 119), (20, 114), (24, 111))
shelf = Canvas(W, H, '.'); S = lambda k, *p: shelf.area(k, *p)                                       # where the wall stands back a bit on its way up: a ledge nobody can get to
S('9', (6, 74), (12, 72), (14, 77), (13, 84), (8, 88), (5, 82)); S('6', (47, 101), (54, 99), (56, 104), (51, 110), (46, 107)); S('C', (52, 74), (58, 73), (59, 82), (54, 86), (51, 80)); S('4', (12, 103), (19, 102), (22, 107), (18, 113), (12, 111)); S('B', (3, 104), (7, 103), (8, 112), (4, 118)); S('3', (43, 113), (49, 112), (47, 122), (41, 126), (40, 121))
S('C', (55, 104), (60, 106), (59, 118), (55, 121)); S('6', (13, 118), (18, 117), (23, 124), (20, 131), (14, 131)); S('9', (6, 121), (11, 120), (12, 131), (7, 131)); S('7', (47, 124), (53, 119), (54, 131), (47, 131)); S('C', (7, 48), (11, 46), (11, 53), (6, 54))
hole = Canvas(W, H, '.')
for p in (((30, 32), (33, 29), (39, 28.5), (43, 31), (43, 35), (40, 37.5), (35, 38.5), (31, 37)), ((27, 53), (32, 50.5), (36, 51), (37, 55), (36.5, 59), (35, 62), (31, 64), (27, 62), (25, 57)), ((31, 78), (34, 75.5), (38, 77), (38, 79), (35, 81), (32, 80)), ((40, 95), (41, 94), (43, 94.5), (44, 96), (42, 98), (40, 97))): hole.area('O', *p)
# ---- the road, round and down
d.run('_', 5, (32.5, -3), (32.5, 22), off='#'); d.run('_', 4, (32, 24), (25, 25), (19, 29), (17, 34), (17, 39), (19, 42), (19, 45), off='#'); d.run('_', 4, (19, 47), (19, 57)); d.area('_', (17, 55), (25, 55), (25, 58), (17, 58)); d.area('_', (40, 55), (47, 55), (48, 58), (47, 69), (43, 69), (43, 58), (40, 58))
d.run('_', 4, (45, 71), (45, 78), (43, 83), (36, 86), (27, 86), (24, 89), off='#'); d.run('_', 4, (24, 91), (26, 97), (31, 102), (33, 107), off='#'); d.run('_', 4, (33, 109), (33, 113), (35, 116), (35, 120), (33, 125), off='#'); d.run('_', 5, (32.5, 124), (32.5, 131), off='#')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (8, 10), (15, 5), (22, 5), (18, 9), (12, 12)); G('r', (44, 4), (54, 9), (53, 14), (47, 10)); G('r', (10, 13), (16, 14), (24, 19), (15, 18)); G('r', (45, 17), (52, 13), (50, 17), (44, 19)); G('r', (40, -1), (42, 4), (37, 6), (36, 2)); G('r', (25, 3), (29, 1), (29, 6), (24, 6))
G('a', (12, 32), (14, 32), (14, 40), (17, 44), (12, 41)); G('a', (47, 24), (54, 29), (54, 35), (50, 33), (45, 26)); G('a', (25, 40), (33, 41), (41, 40), (45, 43), (36, 45), (24, 45)); G('a', (46, 48), (52, 51), (50, 58), (47, 54)); G('a', (48, 71), (50, 76), (47, 82), (47, 75))
d.area('~', (23, 112), (26, 112), (29, 114), (29, 118), (27, 121), (25, 119), (21, 117), (21, 114), on='.')
COVER = d.text()
KEY = dict(r='tg_rust', a='tg_ash')
h = Sketch(W, H, 58, rock('slate'), "0-129| 0", COVER, KEY, wood=['x_tree_rust', 'x_pine_rust', 'x_dead_char'], water=('auto', 'Sea Cave', 'pf'), roads=[('street', 'iron')], steps='slate', shade='e', hedge='char', ground=[[23799, 23800], [23801, 23802]])
WAIVE = {(2, 2)}                                                                                      # the cage: nobody walks to it
h.ht = lv.copy(); O = hole.g == 'O'
for top, y0, y1 in ((12, 20, 45), (9, 46, 69), (6, 70, 89), (3, 90, 105)): h.ht[O & (np.arange(H)[:, None] >= y0) & (np.arange(H)[:, None] <= y1)] = top - 4
for k, n in (('3', 3), ('4', 4), ('6', 6), ('7', 7), ('9', 9), ('B', 11), ('C', 12)): m = (shelf.g == k) & (h.c == '#'); h.ht[m] = np.minimum(h.ht[m], n)
h.ridges = True; h.settle(); h.planks(21, 55, 40, 57, 'pier')
for x, y, w, k in ((30, 19, 5, 'brown'), (17, 44, 4, 'grey'), (43, 68, 4, 'slate'), (22, 88, 4, 'basalt'), (31, 106, 4, 'night')): h.flight(x, y, w, 3, k)
h.wild = (h.c == '#') & (h.ht == 15)
STRATA = [rock(n) for n in ('night', 'night', 'night', 'night', 'basalt', 'basalt', 'basalt', 'slate', 'slate', 'slate', 'grey', 'grey', 'grey', 'brown', 'brown', 'brown')]            # the line between n-1 and n
T4 = lambda p, a=(1, 0, 3, 1): [K.P1(p + '%d' % i) for i in a]
FLOOR = {15: T4('S_f'), 12: T4('E_f', (0, 1, 2, 3)), 9: [K.P1('E_floorpatch_00')] * 4, 6: T4('L_f', (0, 1, 2, 3)), 3: [K.P1('L_floorpatch_00')] * 4, 0: [K.P1('wf_n00')] * 4}
# ---- the chain, and the cage on it
def hang(x, y0, y1): h.raws.extend((2, x, y, K.P1('cv_chain')) for y in range(y0, y1 + 1))
def ground_down():
    r = h.roles(); st = {(x + i, y + j) for x, y, w, n, _ in h.flights for i in range(w) for j in range(n)}
    deck = {(x, y) for x0, y0, x1, y1, _ in h.boards for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
    for y in range(H):
        for x in range(W):
            if (x, y) in deck: continue
            if O[y, x]: h.raws += [(0, x, y, K.P1('cv_pit%d' % ((x * 3 + y) % 2))), (1, x, y, 0), (2, x, y, 0)]; continue
            n = int(h.ht[y, x])
            if h.wild[y, x] and (x, y) not in r: continue
            f = FLOOR[15 if n == 15 else n // 3 * 3]; k = r.get((x, y)); low = n
            h.raws.append((0, x, y, f[(y % 2) * 2 + x % 2]))
            if k and (x, y) not in st: h.raws.append((1, x, y, STRATA[n]['grass'][k]))
ground_down()
hang(37, 29, 37); hang(32, 48, 54); hang(35, 73, 80)
h.knock = getattr(h, 'knock', []) + [(20, 11), (45, 11)]                                                # shut: the winding house, and the haulers' store
cage = K.STAMPS['lm_lift']; adrift(h, 'lm_lift', 31, 58)                                              # hung just under the gantry, so you walk over the top of it
for n, x, y in (('lm_pylon', 27, 15), ('lm_pylon', 36, 15), ('pf_barricade', 25, 18), ('pf_barricade', 38, 18), ('pf_signpost', 35, 7),                                        # the gate: the Directorate's two scanners
                ('tn0', 16, 5), ('hb_crane', 22, 13), ('cv_pump', 13, 9), ('cv_pump', 11, 9), ('cv_cart', 12, 12), ('cv_cart', 14, 13), ('hb_crates4', 24, 11), ('hb_barrel2', 24, 9), ('wr_sacks', 17, 10),                          # the winding house, and its wheels
                ('tn1', 43, 6), ('hb_crates4', 48, 13), ('hb_boxes', 51, 10), ('cv_cart', 49, 10), ('pf_logbench', 43, 13), ('wr_supply', 51, 14), ('pf_wlamp', 28, 4), ('pf_wlamp', 36, 11),
                ('pf_wlamp', 27, 26), ('pf_wlamp', 14, 33), ('pf_wlamp', 22, 41),
                ('hb_boxes2', 21, 37), ('wr_sacks', 23, 38), ('wr_sacks', 22, 40), ('hb_keg', 15, 41), ('x_boulder_slate', 24, 28), ('x_boulder_slate', 51, 25),
                ('pf_minemouth', 9, 55), ('wr_sandbags', 14, 61), ('wr_sandbags', 18, 61), ('wr_sandbags', 14, 65), ('wr_sandbags', 18, 65), ('hb_keg', 20, 63), ('cv_cart', 14, 58), ('cv_tools', 12, 56), ('cv_lamp_on', 22, 53), ('cv_lamp_on', 41, 53), ('cv_lamp_on', 42, 64), ('cv_post', 24, 58), ('cv_post', 40, 58),
                ('cv_nest', 9, 80), ('x_boulder_slate', 11, 83), ('S_rubble1', 10, 82), ('cv_cart', 55, 79), ('S_rubble0', 54, 80), ('x_boulder_slate', 47, 49), ('hb_boxes', 48, 60),
                ('wr_firering', 25, 79), ('pf_logbench', 22, 79), ('pf_logbench', 24, 81), ('gl_shed', 20, 71), ('hb_barrel2', 25, 75), ('hb_washline', 24, 73), ('cv_cart', 32, 85), ('cv_cart', 34, 85), ('cv_lamp_on', 42, 74), ('cv_lamp_on', 26, 83), ('hb_keg', 23, 76),
                ('cv_lamp_off', 28, 93), ('cv_lamp_off', 23, 99), ('cv_lamp_off', 35, 103), ('cv_shelf', 19, 94), ('cv_fung0', 21, 99), ('cv_shelf', 47, 93), ('cv_fung0', 46, 100), ('cv_fung0', 45, 101),
                ('cv_lamp_off', 30, 113), ('cv_lamp_off', 30, 117), ('cv_fung0', 22, 112), ('cv_fung0', 27, 121), ('cv_shelf', 25, 110), ('cv_shelf', 38, 110), ('cv_shelf', 30, 108), ('hb_crates4', 36, 111), ('wr_tent_bone', 13, 104), ('wr_firering', 17, 106), ('wr_bones1', 17, 108), ('cv_shelf', 13, 109), ('cr_purple_t', 47, 114), ('cr_purple_c', 48, 116), ('cr_purple_e', 46, 116), ('cr_purple_c', 45, 119), ('S_rubble1', 47, 118)): h.put(n, x, y)
h.raws.append((2, 10, 57, K.P1('nr_wall_m')))
h.raws += [(0, 29, 21, K.P1('E_f0')), (1, 29, 21, 0)]                                                   # the bit of wall by the steps where people keep count
h.raws += [(1, x, 14, K.P1('cv_rail_h')) for x in range(12, 22)] + [(1, x, 59, K.P1('cv_rail_h')) for x in range(11, 17)]
h.tree('x_dead_char', 6, 79); h.tree('x_dead_char', 53, 83)
L = h.life
L('MAGNEMITE', 29, 16, face='right', why='reads the plate of everybody who goes through the gate')
L('KLINK', 16, 13, face='down', why='fell out of the winding wheel and is still going round')
L('TIMBURR', 45, 14, face='up', why='waiting to be told which end of the crates to pick up')
L('MACHOKE', 18, 33, 'walks', [(18, 38), (19, 43)], why='carrying down.  One hour')
L('GURDURR', 22, 25, 'walks', [(28, 24), (22, 25), (18, 29)], face='right', why='carrying up.  Two hours')
L('PURRLOIN', 23, 36, face='left', why="the burglar's, sitting on what they've got so far")
L('SWOOBAT', 34, 33, 'flies', [(41, 30), (43, 36), (36, 40), (29, 34), (33, 28)], why='round and round the shaft, a pair: up on the warm air, down again')
L('SWOOBAT', 42, 35, 'flies', [(35, 39), (29, 33), (35, 29), (42, 31)], why='the other of the pair')
L('SAWK', 16, 63, face='right', why="in the ring at the adit where the champions used to train, sizing him up")
L('THROH', 18, 63, face='left', why='in the ring, sizing him up back')
L('MACHOP', 20, 64, face='up', why='has the best seat for it')
L('DRILBUR', 12, 59, 'walks', [(15, 60)], why='brings the spoil out of the adit, a heap at a time')
L('ARON', 47, 56, 'grazes', why="eating the nails out of a crate that came down the wrong way")
L('SKARMORY', 10, 78, face='right', why='nests on the ledge nobody can get to, and watches them all go by')
L('MUDBRAY', 23, 82, 'sleeps', why='half way up, and not one step further till it has had its rest')
L('CARKOL', 25, 78, face='down', why="keeps the stoker's fire in")
L('LITWICK', 29, 95, face='down', why="the lamps go out down here, and it's kind enough to stand in for one.  You do feel tired after you've passed it")
L('LITWICK', 36, 104, face='left', why='the next one.  A little more tired')
L('LAMPENT', 20, 97, face='right', why='the last light in the side gallery, over somebody who sat down')
L('GARBODOR', 48, 97, 'sleeps', why='has filled the end of the gallery with what the Drop drops')
L('CARBINK', 47, 117, 'sleeps', why="on the ledge with its own kind, shining for nobody")
L('CHINCHOU', 24, 115, 'swims', [(27, 115), (27, 118), (24, 116)], why='two lights going round the sump, and nothing else down here to see by')
L('CHINCHOU', 26, 117, 'swims', [(23, 115), (26, 114), (28, 117)], why='the other two lights')
L('WOOPER_1', 28, 111, face='down', why='came up from Nadir to see what the light was')
L('MAGNEMITE', 35, 17, face='left', why='reads it again, to be sure')
L('TIMBURR', 47, 15, face='left', why='waiting with him')
L('MURKROW', 26, 12, face='right', why='sits by the crane, because things fall off it')
L('NOIBAT', 28, 60, 'flies', [(35, 52), (30, 50), (24, 58), (32, 65)], why='lives under the gantry, and shouts at the bottom to see how far it is')
L('MACHOKE', 20, 79, 'sleeps', why='asleep sitting up, on his way to the top')
L('TRUBBISH', 46, 80, face='down', why='waits on the bend, where the carts shed things')
L('WOOPER_1', 29, 120, face='up', why='came with the other one')
L('DRIFLOON', 40, 28, 'flies', [(44, 33), (39, 38), (30, 36), (32, 29)], why="got into the warm air over the shaft and can't get out of it")
L('BUNNELBY', 49, 29, 'grazes', why='as far down as the grass goes, and so as far down as it goes')
L('BUNNELBY', 51, 32, 'grazes', why='the other one, who would like to go home now')
L('TINKATINK', 48, 57, face='left', why='wants those nails too, and has brought a hammer to discuss it')
L('GLIGAR', 56, 81, face='up', why="hangs about the cart that went over the edge, in case another one does")
L('SABLEYE', 45, 116, face='right', why="has been waiting for the Carbink to go to sleep properly.  It has been waiting for a year")
L('GREAVARD', 16, 105, 'sleeps', why='waits outside the tent for whoever went in')

