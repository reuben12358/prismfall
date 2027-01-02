"""Cindervault - Forge Terraces (240).

ONE SENTENCE   Cindervault is built up the inside of a chimney: the fire comes out of the Foundry at the top and goes down through the middle of the town, over every terrace, and everybody lives where they
               can get at it.
THE BIG THING  The climb.  Five terraces, fourteen steps of rock from the gate at the bottom to the Pyre Keep's stair at the top, and the fire coming down past you the whole way: tapped at the Foundry, a pot
               on the bell terrace, round the Crucible like a moat, over the edge behind the cheap smith's, and through the intake for the Slag Ward.
WHO            Everybody works.  Machoke and Timburr carry, Carkol delivers itself, Torkoal boils the water, Mudsdale brought the wagon.  The dragons belong to the legion and show it: Salamence over the
               roosts, a Druddigon asleep on guard, two of them in the ring and three more shouting from the steps.
SMALL PLACES   1. the bell on its own terrace, and a Litwick that comes out for it   2. the Crucible, with its steps to sit on   3. Swords Lane: Adequate with a tiled roof and a rack of plain ones,
               Excellent with a red flag for a roof and one blade on the doorstep that isn't for sale   4. the intake, with its grate down   5. bread (yesterday's), and who is waiting for it
STREETS        The Gate Stair, up from the yard to the square, where the bells can be heard.  The snicket between the Center and the Mart, one wide, that only people who live here know.  The bell terrace.
               The Rim, that goes past the shift house and the Foundry's doors to the roosts.  Swords Lane, at the bottom, which is one honest shop and one that isn't.
2 the gate yard, 5 the square, 9 the bells, 12 the rim, 13 the Foundry's own step.

WHAT IT IS BUILT OF   Clay, all of it, and every house was the same tan the day it was finished.  The smoke goes up; so the higher up the chimney you live, the blacker your house.  Down in the yard the clay is still
               tan and somebody can afford tiles; up on the rim, next the Foundry, it's black to the door.  No wood but the cheap smith's shed, which is why it is the cheap smith.  What belongs to everybody (the
               Foundry's front) is tan stone.
NOBODY ELSE HAS   The Foundry's front: a bronze door in a stone wall across the top of the town, between two black pillars that were holding the mountain up before there was a town."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(46, 42, '#'); A = d.area
# ---- the ground, terrace by terrace
A('.', (3, 2), (43, 2), (43, 11), (3, 12)); A('.', (10, 13), (26, 13), (29, 15), (29, 17), (10, 17)); A('.', (32, 13), (39, 13), (42, 14), (42, 15), (32, 15))
A('.', (-1, 21), (4, 20), (4, 19), (31, 19), (31, 29), (-1, 30)); A('.', (22, 30), (30, 30), (30, 32), (22, 32)); A('.', (3, 32), (43, 32), (43, 40), (32, 40), (32, 43), (27, 43), (27, 40), (3, 40))
# ---- the fire
d.g[2:13, 26:29] = '~'; d.g[13:15, 26:33] = '~'; d.g[15:20, 30:33] = '~'
A('~', (30, 19), (41, 19), (44, 21), (44, 26), (42, 29), (33, 29), (30, 27), (30, 22)); A('.', (34, 21), (41, 21), (42, 23), (42, 25), (40, 27), (35, 27), (34, 25))
d.g[28:33, 35:37] = '~'; d.g[32:34, 30:37] = '~'
# ---- the streets
R = lambda *p: d.area('_', *p, off='~'); S = lambda w, *p: d.run('_', w, *p, off='~')
S(5, (29.5, 43), (29.5, 38)); R((22, 35), (30, 35), (31, 37), (34, 37), (34, 40), (22, 40)); S(3, (27.5, 36), (27.5, 27)); S(3, (24, 38.5), (13, 38.5), (6, 38.5)); S(3, (12.5, 39), (12.5, 34), (12, 32)); S(2, (33, 39), (42, 39))                      # the yard, and Swords Lane
R((14, 23), (18, 21), (23, 20), (28, 20), (30, 23), (30, 28), (13, 28)); S(5, (-2, 24.5), (15, 24.5)); S(3, (7.5, 25), (7.5, 21)); S(2, (13, 24), (13, 21)); d.g[19:23, 10] = '_'                                                           # the square, and the west street
S(3, (25.5, 21), (25.5, 16)); R((10, 13), (26, 13), (26, 15), (27, 15), (27, 16), (21, 16), (21, 17), (19, 17), (18, 15), (10, 15)); S(3, (17.5, 15), (17.5, 8)); S(3, (5, 9), (20, 8.5), (34, 8.5), (40, 7.5)); S(3, (6.5, 9), (6.5, 3)); S(3, (21.5, 9), (21.5, 3)); S(3, (38.5, 8), (38.5, 3)); S(3, (35.5, 8), (35.5, 13)); d.g[13, 11:18] = '_'; d.g[14, 11:18] = '_'; d.g[13:15, 34:42] = '_'
A('=', (35, 21), (41, 21), (42, 23), (42, 25), (40, 27), (36, 27), (34, 26), (34, 21), on='.')
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (18, 29), (24, 29), (24, 31), (18, 31)); G('r', (28, 29), (32, 29), (32, 31), (28, 31)); G('r', (2, 27), (13, 27), (8, 30), (1, 30)); G('r', (39, 9), (43, 9), (43, 12), (40, 12)); G('r', (3, 4), (5, 4), (5, 8), (3, 8)); G('r', (23, 31), (26, 31), (26, 34), (24, 34), (24, 33), (23, 33)); G('r', (41, 31), (44, 32), (44, 38), (42, 38))
COVER = d.text(); KEY = dict(r='tg_red')
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(46, 42, 61, rock('basalt'), "0-41| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
WAIVE = {(20, 1), (21, 1), (22, 1), (19, 2), (23, 2), (20, 2), (22, 2)}                                # the Foundry has a front now: you walk into its doors, and the doors are what these squares were
edge(h, 1, (0, 41), (14, 42), (22, 41)); edge(h, 2, (0, 40), (13, 41), (23, 40))
edge(h, 3, (0, 39), (3, 31), (11, 30), (14, 31), (38, 32), (43, 39)); edge(h, 4, (0, 38), (2, 30), (10, 29), (15, 30), (24, 29), (29, 30), (39, 31), (44, 38)); edge(h, 5, (0, 37), (1, 29), (9, 28), (16, 29), (19, 28), (30, 29), (40, 30), (45, 37))
edge(h, 6, (0, 20), (4, 18), (15, 19), (16, 20), (24, 19), (30, 18), (44, 29)); edge(h, 7, (0, 19), (4, 17), (16, 18), (17, 19), (23, 18), (29, 17), (45, 28)); edge(h, 8, (0, 18), (4, 16), (17, 17), (18, 18), (22, 17), (28, 16)); edge(h, 9, (0, 17), (4, 15), (18, 16), (19, 17), (21, 16), (27, 15))
edge(h, 10, (0, 16), (4, 14), (10, 13), (11, 12), (39, 13), (40, 14)); edge(h, 11, (0, 15), (4, 13), (9, 12), (10, 11), (40, 12), (41, 13)); edge(h, 12, (0, 14), (4, 12), (8, 11), (9, 10), (41, 11), (42, 12))
edge(h, 13, (0, 11), (4, 3), (9, 1), (17, 5), (26, 1), (36, 3), (41, 1), (43, 10)); edge(h, 14, (0, 10), (4, 2), (9, 0), (36, 2), (41, 0), (44, 9)); edge(h, 15, (0, 9), (3, 1), (9, -1), (36, 1), (41, -1), (45, 8)); edge(h, 16, (0, 8), (3, 0), (9, -1), (36, 0), (41, -1))
h.ridges = True; h.rocky |= h.box(0, 40, 45, 41); h.wild &= ~h.box(0, 40, 45, 41); h.settle()
for x, y, w, n in ((27, 40, 5, 2), (26, 28, 3, 2), (26, 31, 3, 1), (24, 16, 3, 4), (10, 15, 1, 4), (16, 10, 3, 3), (34, 10, 3, 3), (20, 5, 3, 1), (34, 15, 8, 4), (20, 27, 1, 1), (5, 0, 3, 4), (37, 0, 3, 4)): h.flight(x, y, w, n, 'basalt')
MAGMA = RC.vauto('pf', 'Magma', 0)
def pours(x, y, w, n):
    """the fire goes over a face the way it goes everywhere: slowly, and all of it"""
    m = h.two(h.wet) | h.box(x, y, x + w - 1, y + n); s = shapes(m)
    h.raws += [(z, a, b, t) for b in range(y, y + n + 1) for a in range(x, x + w) for z, t in ((0, EARTH4[0][0]), (1, MAGMA + int(s[b, a])), (2, 0))]
for x in (26, 27, 28): h.mouth(x, 1)                                                                   # where it comes out
pours(26, 10, 3, 3); pours(30, 15, 3, 4); pours(35, 29, 2, 3)
h.bridge(25, 6, 28, 9, 'stone'); h.bridge(29, 21, 33, 24, 'stone')
# ---- who has which door
sq = lambda n, c, r: max(l[r][c] for l in K.STAMPS[n]['layers'])                                       # one square of a piece
front = {(x, y): ('stt_wall_m', 0, 2 if y == 2 else 1) for x in (17, 18, 19, 23, 24, 25) for y in (0, 1, 2)}   # the Foundry: a wall across the top of the town, off the edge of the picture, and a bronze door in it
front.update({(20 + c, r): ('stt_gate_door', c, r) for c in (0, 1, 2) for r in (0, 1, 2)})
h.raws += [t for (x, y), p in front.items() for t in ((1, x, y, sq(*p)), (2, x, y, K.STAMPS['pf_g_elder_ice']['layers'][1][5][2] if (x, y) == (21, 2) else 0))]      # the kit's door is shut fast; an empty square you can walk on, laid over it, lets you in (not a shadow: the game looks straight through those)
h.put('pillar_black', 17, -2); h.put('pillar_black', 24, -2)
for n, x, y in (('tn2', 11, 8), ('tn1', 31, 7),                                                        # the rim, black: the shift house, and the harness shed with the ore in its yard
                ('ap_pcred', 7, 20), ('gl_martblue', 13, 20),
                ('hg64', 6, 37), ('tk6', 18, 37), ('gl_shed', 32, 36), ('tk5', 39, 37)): h.house(n, x, y)   # the yard, tan: Adequate Swords, which has a roof; Excellent Swords, which has a flag for one; the cheap smith; the tenement with its bars
h.knock = [(11, 20), (12, 20), (14, 20), (11, 8), (31, 7), (6, 37), (18, 37), (32, 36), (39, 37)]                                                               # the Mart's front is a wall, not a pavement
h.raws += [(1, 20, 28, h.F['door'])]                                                                    # down through the lip of the square, into the rock: the Slag Ward
h.raws += [(z, 30, y, t) for y in (32, 33) for z, t in ((1, MAGMA), (2, K.P1('lm_grate')))]           # the intake, with its grate down
for x0, x1, y in ((14, 18, 29), (21, 24, 28)):                                                        # a rail along the lip of the square; it is a long way to the yard
    h.raws += [(2, x, y, K.P1('qy_rail_' + ('w' if x == x0 else 'e' if x == x1 else 'm'))) for x in range(x0, x1 + 1)]
# ---- things, and why
for n, x, y in (('fw_brazier', 19, 3), ('fw_brazier', 23, 3), ('pf_signpost', 19, 7),                                                               # the Foundry's step
                ('pf_beacon', 3, 4), ('pf_signpost', 8, 3), ('hb_keg', 16, 8), ('hb_boxes', 9, 1),                                                                                            # under the Keep
                ('cv_cart', 35, 6), ('pf_signpost', 36, 3), ('fw_brazier', 41, 3), ('cv_nest', 42, 5), ('wr_rack', 35, 4),                                             # ore in, harness out, and the way up to the wing
                ('vb_bell', 20, 12), ('hb_barrel2', 19, 13), ('cv_tools', 12, 13), ('hb_keg', 15, 13),                                                                                         # the bell, and the apprentice's bench
                ('cv_cart', 38, 13), ('x_boulder_rust', 39, 13), ('nt_rocks_s0', 33, 14), ('cv_cart', 33, 13),                                                           # where the ore comes down
                ('fw_brazier', 35, 21), ('fw_brazier', 41, 22), ('fw_brazier', 41, 25), ('fw_brazier', 35, 25), ('wr_rack', 39, 20), ('wr_rack', 40, 20), ('wr_ban_ash', 36, 19), ('hb_barrel', 40, 23),   # the Crucible
                ('pf_stall0', 14, 22), ('hb_boxes', 15, 19), ('hb_boxes', 18, 21), ('lm_junk1', 25, 22), ('hb_barrel2', 29, 25), ('pf_wlamp', 27, 18), ('cv_lamp_on', 19, 27),                                       # bread, and water, and the way down
                ('fw_brazier', 2, 21), ('fw_brazier', 2, 27), ('wr_ban_ash', 3, 20), ('pf_pcsign', 10, 21),                                                                                    # the Ashmarch gate
                ('wr_rack', 9, 34), ('hb_barrel2', 3, 36), ('cv_tools', 3, 34), ('hb_boxes', 9, 32), ('hb_washline', 14, 32), ('hb_keg', 11, 31), ('pf_signpost', 9, 36), ('pf_signpost', 14, 36),                         # Swords Lane: adequate
                ('wr_rack', 15, 35),                                                                                                                                # and excellent
                ('pf_signpost', 30, 35), ('hb_barrels', 35, 34), ('cv_cart', 36, 35), ('hb_keg', 36, 37),                                                         # the cheap smith
                ('fw_brazier', 25, 38), ('fw_brazier', 33, 38), ('wr_supply', 23, 35), ('hb_boxes', 41, 38)): h.put(n, x, y)                                                                   # the gate, and what's come in by it
for x, y in ((25, 0), (20, 28), (19, 28), (27, 1), (36, 32)): h.put('fw_smoke_a', x, y)
# ---- who lives here
L = h.life
L('SALAMENCE', 33, 4, 'flies', [(41, 6), (30, 14), (38, 24), (44, 12)], why='banking; keep your chin down'); L('BAGON', 42, 8, 'stands', face='down', why='going to jump off the rim and fly, like every morning')
L('MACHOKE', 33, 8, 'walks', [(21, 8)], face='left', why='ore from the shed to the Foundry, forty times a day'); L('TIMBURR', 35, 8, 'walks', [(23, 8)], face='left', why='the same, with a smaller piece'); L('MAGMAR', 24, 6, 'stands', face='up', why="warming its hands at the biggest fire in town")
L('TINKATINK', 37, 13, 'stands', face='right', why='choosing something from the cart; it has been asked not to'); L('FRAXURE', 37, 23, 'stands', face='right', why='fourth bout'); L('CHARMELEON', 39, 23, 'stands', face='left', why='fourth bout, and winning')
L('AXEW', 37, 17, 'stands', face='down', why='watching its brother lose'); L('MAGBY', 39, 16, 'stands', face='down', why='shouting'); L('TEPIG', 40, 17, 'stands', face='down', why='shouting something else')
L('TORKOAL', 26, 23, 'sleeps', face='left', why='it is what boils the water'); L('HOUNDOUR', 13, 24, 'stands', face='up', why="waiting for yesterday's bread to become the day before's"); L('GROWLITHE', 12, 22, 'sleeps', why='has given up waiting')
L('FLETCHLING', 9, 27, 'grazes', why='picking about in the fireweed')
L('PAWNIARD', 10, 35, 'stands', face='left', why='testing one; it is adequate'); L('HONEDGE', 16, 38, 'stands', face='down', why='on the doorstep of Excellent Swords; it is not for sale and has not been told')
L('MUDSDALE', 25, 36, 'stands', face='left', why='brought the wagon up from the Pyre Road'); L('CARKOL', 40, 39, 'walks', [(24, 39)], face='left', why='delivers itself, and takes the empties'); L('ARON', 34, 37, 'stands', face='up', why='eating a lopsided horseshoe')
L('LITWICK', 25, 14, 'stands', face='down', why='comes out for the bell'); L('DRUDDIGON', 4, 9, 'sleeps', face='right', why="the Keep's; asleep on duty, with one eye")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
