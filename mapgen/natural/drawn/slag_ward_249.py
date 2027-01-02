"""Cindervault - Slag Ward (249).

ONE SENTENCE   The Directorate drove a tap into the floor down here, and the floor has cracked: every crack starts at the tap, and every one of them goes past somebody's front door.
THE BIG THING  The star of cracks.  The ward is a crust of old slag with the fire under it; what the Foundry pours away comes down the back wall into a pool, and from the tap in front of the pool the ground has
               split five ways, across the yards, under the terrace, up to the edge of a woman's washing.  People have put gratings over the worst of it and gone on living here.
WHO            Whoever does the city's dirty work, and who works for them.  They're half packed: bundles on the steps, shutters down, a bowl of water left out for the dog.
SMALL PLACES   1. the tap, all brass and yellow, the only new thing in the ward, and a Magnemite reading its gauge   2. the Hearthguild's step, with the one stair out   3. the broth cart, on a grate, no fire
               needed   4. the house that's gone up to the terraces, and the Houndour that hasn't   5. the salvage yard and what eats there   6. three doors up on the slag-brick terrace, bundles out
0 the cart track to the gate, 2 the crust, 5 the Hearthguild's terrace and the slag-brick one, and the city's back wall over them.

WHAT IT IS BUILT OF   What the Foundry threw away.  Slag bricks make a black house (the tenement, the shack in the west yard); the ones who did a bit better bought clay from the yards above, and that's tan, with a red
               cloth up against the cinders.  Nobody lines up with anybody: each house stands on whatever piece of the crust hadn't split that year, and the cracks go round them, or don't.
NOBODY ELSE HAS   The Hearthguild Hall: square, pale, battlements and bunting.  They whitewash it every spring, in a street where the air is soot, to show that it can be done.
               And the narrow cottage on the terrace, one room on top of another, that was a gate tower before somebody put a door in it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(44, 34, '#'); A = d.area; F = lambda w, *p: d.run('~', w, *p)
# ---- the two terraces, the crust, the way out
A('.', (3, 3), (7, 3), (7, 8), (16, 7), (17, 10), (3, 11)); A('.', (26, 7), (41, 7), (41, 12), (26, 12)); A('.', (19, 5), (24, 5), (24, 13), (19, 13))
A('.', (3, 13), (41, 13), (42, 19), (41, 32), (32, 32), (27, 30), (24, 28), (17, 28), (12, 29), (4, 28), (2, 21)); A('.', (14, 30), (21, 29), (27, 29), (27, 31), (30, 32), (40, 33), (40, 35), (12, 35))
# ---- the fire: down the back wall, into the pool, and then wherever it likes
d.g[0:6, 20:23] = '~'; A('~', (19, 5), (24, 5), (24, 9), (22, 10), (19, 9))
F(2, (17.5, 15), (17, 17), (13, 17), (9, 16), (5, 18), (4, 18)); F(2, (17, 16), (16, 19), (16, 25)); F(2, (16.5, 21), (20, 23.5), (25, 25), (29, 26)); F(2, (25, 15), (30, 15), (37, 15), (39, 17), (40, 17))
# ---- cinders, where it has been hot; iron, where the carts go
R = lambda *p: d.area('_', *p, off='~#'); S = lambda w, *p: d.run('_', w, *p, off='~#')
S(2, (5, 2), (5, 10)); S(3, (4, 9.5), (17, 9.5)); S(2, (11, 9), (11, 8)); S(4, (14, 10), (14, 14)); R((19, 11), (22, 11), (23, 12), (23, 16), (26, 20), (26, 30), (24, 32), (23, 34), (20, 34), (20, 31), (23, 29), (23, 21), (20, 17), (19, 16)); R((27, 9), (40, 9), (40, 11), (27, 11)); S(3, (29.5, 9), (29.5, 13))
C = lambda *p: d.area('=', *p, on='.')
C((12, 13), (25, 13), (27, 18), (22, 21), (13, 20), (10, 18)); C((13, 20), (20, 20), (18, 25), (13, 28), (10, 26), (13, 24)); C((24, 22), (33, 22), (32, 28), (24, 27)); C((36, 13), (42, 15), (41, 20), (37, 19))
G = lambda *p: d.area('r', *p, on='.'); G((2, 20), (5, 20), (4, 28), (2, 26)); G((39, 22), (42, 22), (41, 27), (39, 27)); G((12, 33), (18, 31), (18, 34), (12, 35)); G((26, 31), (35, 33), (35, 35), (26, 35))
COVER = d.text(); KEY = dict(r='tg_red')
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(44, 34, 61, rock('basalt'), "0-33| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
edge(h, 1, (0, 30), (11, 29), (17, 28), (26, 29), (27, 31), (32, 32)); edge(h, 2, (0, 29), (12, 28), (18, 27), (27, 28), (28, 30), (33, 31))
edge(h, 3, (0, 27), (3, 12), (19, 4), (24, 13), (41, 30)); edge(h, 4, (0, 26), (2, 11), (18, 3), (25, 12), (42, 29)); edge(h, 5, (0, 25), (1, 10), (17, 2), (26, 11), (43, 28))
edge(h, 6, (0, 9), (3, 2), (8, 0), (16, 1), (41, 9)); edge(h, 7, (0, 8), (2, 1), (8, -1), (16, 0), (42, 8)); edge(h, 8, (0, 7), (1, 0), (8, -1), (43, 7))
h.ridges = True; h.settle()
for x, y, w, n in ((4, 0, 2, 3), (12, 10, 4, 3), (28, 11, 3, 3), (23, 27, 3, 2)): h.flight(x, y, w, n, 'basalt')
h.raws += [(2, 20, 13, K.P1('st_basalt1'))]                                                             # the tap's own stair, one wide, straight down
MAGMA = RC.vauto('pf', 'Magma', 0)
def pours(x, y, w, n):
    """the fire goes over a face the way it goes everywhere: slowly, and all of it"""
    m = h.two(h.wet) | h.box(x, y, x + w - 1, y + n); s = shapes(m)
    h.raws += [(z, a, b, t) for b in range(y, y + n + 1) for a in range(x, x + w) for z, t in ((0, EARTH4[0][0]), (1, MAGMA + int(s[b, a])), (2, 0))]
pours(20, 0, 3, 5)
def grating(x0, y0, x1, y1):
    """an iron grate laid over a crack; you can walk on it, and you can feel it through your boots"""
    h.raws += [(z, x, y, t) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z, t in ((0, K.P1('L_floorpatch_00')), (1, K.P1('lm_grate')), (2, 0))]; h.clear(x0, y0, x1, y1)
grating(9, 15, 10, 18); grating(14, 19, 18, 20); grating(22, 23, 25, 26); grating(25, 14, 30, 15)
# ---- who has which door
for n, x, y in (('dp91', 10, 7),                                                                       # the Hearthguild, over the yard, at the head of its steps
                ('tn3', 30, 8),                                                                        # Slag-Brick Tenement 4, shutters down under the blue
                ('tk3', 28, 21), ('gl_shed', 33, 20),                                                  # the house with its stair outside, and the cheap smith's other shed hard up against the back of it
                ('tn0', 6, 24), ('tk5', 11, 25),                                                       # the west yard: the warm chimney; the locked one
                ('tk2', 34, 28)): h.house(n, x, y)                                                     # salvage, with its counter out in front
h.knock = [(26, 22), (30, 22), (31, 22), (32, 22), (30, 8), (28, 21), (33, 20), (6, 24), (11, 25), (34, 28)]                                                     # a yard wall is a wall all the way along
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
def towerhouse(x, y):
    """a square tower somebody lives in: a flat clay roof inside the parapet, and a door in the foot of it"""
    h.put('stt_tower_sq', x, y); h.raws += [(0, x + i, y + j, sq('td10', 1, 1)) for i in (0, 1, 2) for j in (0, 1, 2)]
    h.last = getattr(h, 'last', []) + [(x + c, y + 3 + r_, sq('stt_wall_doors', c, r_)) for c in (0, 1, 2) for r_ in (0, 1)]
towerhouse(33, 4)                                                                                      # the narrow cottage, between the tenement and the coal
# ---- things, and why
for n, x, y in (('eb_intake', 19, 9), ('lm_bollard', 18, 12), ('lm_bollard', 22, 12), ('lm_bollard', 19, 14), ('lm_bollard', 22, 14), ('lm_gen', 23, 10), ('lm_alarm_on', 22, 11),                      # Tap No. 7, and its gauge, that says fine
                ('pf_barricade', 6, 3), ('wr_ban_ash', 6, 5), ('wr_ban_ash', 14, 5), ('cv_cart', 16, 7), ('cv_tools', 3, 8),                    # the Hearthguild's step
                ('wr_sacks', 26, 11), ('hb_washline', 39, 9), ('wr_sacks', 35, 9), ('wr_sacks', 32, 9), ('pf_stall4', 36, 6), ('x_boulder_basalt', 39, 6), ('cv_cart', 40, 8),                                  # bundles out on the slag-brick terrace
                ('lm_noodles', 23, 17), ('pf_signpost', 25, 18), ('hb_keg', 21, 17), ('pf_logbench', 19, 17),                                                                                           # the broth cart
                ('wr_sacks', 27, 23), ('hb_washline', 33, 22), ('hb_keg', 36, 20),                                                                                                # the fire-escape house
                ('hb_barrel2', 37, 16), ('cv_cart', 38, 17), ('x_boulder_rust', 40, 18),                                                                                                               # the cheap smith's coal
                ('wr_sacks', 3, 23), ('cv_cart', 4, 23), ('hb_crates4', 2, 27), ('hb_washline', 6, 26), ('hb_keg', 8, 25),                                                                             # two doors in the west yard; the bowl of water
                ('cv_lamp_on', 19, 20), ('cv_lamp_on', 11, 14), ('cv_lamp_on', 22, 28),                                                   # a lamp where you have to look down
                ('lm_junk1', 18, 24), ('cv_tools', 17, 25), ('hb_boxes', 20, 25),                                                                                   # the smith who works outdoors
                ('hb_crane', 38, 23), ('lm_junk2', 30, 27), ('lm_junk3', 28, 27), ('cv_cart', 40, 22), ('wr_rack', 40, 27),            # salvage
                ('pf_barricade', 18, 31), ('pf_barricade', 24, 31), ('wr_supply', 15, 31), ('fw_brazier', 19, 30), ('fw_brazier', 24, 32), ('hb_boxes', 28, 31)): h.put(n, x, y)                       # the cart track, half shut
for x, y in ((13, 0), (7, 16), (35, 13), (18, 22), (12, 16), (27, 13), (29, 24), (21, 5), (37, 14)): h.put('fw_smoke_a', x, y)
# ---- who lives here
L = h.life
L('MAGNEMITE', 19, 12, 'stands', face='up', why="the Directorate's: reads the gauge, writes down that it's fine"); L('HOUNDOUR', 10, 26, 'stands', face='up', why="lying by the bowl they left; it's waiting for the door to open")
L('GOLETT', 11, 13, 'stands', face='right', why='mends the stair; has mended it since before there was a Hearthguild'); L('LITWICK', 8, 13, 'grazes', why='likes the warm steps'); L('LITWICK', 10, 13, 'stands', face='right', why='likes them too')
L('SLUGMA', 4, 15, 'grazes', why='came up out of the crack to see'); L('SLUGMA', 37, 21, 'stands', face='left', why='came up out of another'); L('SLUGMA', 12, 19, 'grazes', why='has moved in')
L('KANGASKHAN', 33, 9, 'stands', face='left', why='packed, with the little one in the pouch; waiting for the word'); L('MACHOP', 36, 10, 'walks', [(29, 10), (29, 15)], why='carrying bundles down for the whole terrace'); L('TANDEMAUS', 37, 9, 'stands', face='left', why='has packed everything it owns, and is sitting on it')
L('ROLYCOLY', 38, 8, 'stands', face='down', why='for sale as coal; mostly rock'); L('MEOWTH', 20, 19, 'stands', face='right', why='waiting for the broth seller to look away'); L('SNUBBULL', 22, 21, 'stands', face='left', why='watching the Meowth')
L('GARBODOR', 40, 30, 'sleeps', why='the salvage yard was built round it'); L('TRUBBISH', 38, 30, 'grazes', why='sorting'); L('TRUBBISH', 36, 30, 'grazes', why='unsorting'); L('KOFFING', 24, 7, 'flies', [(18, 6), (21, 9), (26, 14)], why='rides up and down on the heat off the pool')
L('RATTATA', 13, 27, 'bolts', why='leaving'); L('RATTATA', 17, 26, 'bolts', why='leaving faster'); L('MUDBRAY', 14, 32, 'stands', face='left', why='in harness, in case')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
