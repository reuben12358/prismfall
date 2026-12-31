"""Ironreach (260).

ONE SENTENCE   Ironreach is a hole somebody dug after iron, and at the bottom of it, where everyone can see, two people are hitting each other and the whole town has come out to lean on the rail.
THE BIG THING  The pit: an open mine in the middle of the map, four steps deep on the side the lift comes down, with the town standing round the lip and the ring on its floor.  The short way to anywhere is down
               through the ring and up the other side.
STREETS        The Landing, along the top, from the lift to the Iron Pit's arch.  The Drop, the long stair off the landing into the ring.  The ore road, that comes in from the Tailings with its rails and goes
               round under the lip to the smelter's door, past everybody.
WHO            Miners, pit-fighters, and the Pokemon that are both.  Machop and Riolu copying what they see; Timburr and Gurdurr on the ore road; and what eats lamps.
SMALL PLACES   1. the ring, and who's leaning on the rail   2. the Last Rung, at the foot of the wall, with its own stair up the outside   3. a window box somebody won't give up on   4. the lamps the bandit
               drained, all in a row   5. the sump, the pump, and the bench by it where nobody bothers you   6. the Pit itself, the Warden's door, round the back of all this and lower than you'd think
0 the ring, 2 the lip and the ore road, 4 the landing, and five more steps of shaft that nobody has ever measured."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 40
d = Canvas(W, H, '.'); A = d.area; S = lambda w, *p: d.run('_', w, *p, off='~'); R = lambda *p: d.area('_', *p, off='~')
A('~', (39, 32), (44, 31), (44, 38), (38, 38), (37, 36), (37, 33))
# ---- the streets
R((4, 13), (12, 13), (12, 16), (4, 16)); S(3, (12, 14.5), (14, 12.5), (18, 11.5), (27, 11.5), (30, 14), (37, 14.5), (42, 14.5)); S(3, (20.5, 12), (20.5, 6)); S(2, (42, 15), (42, 24)); R((29, 24), (41, 23), (41, 27), (29, 27))
S(3, (-1, 21.5), (1.5, 21.5), (1.5, 25), (6, 25.5), (14, 26), (17, 28.5), (27, 28.5), (30, 26)); S(3, (12.5, 27), (12.5, 37.5)); S(2, (2, 38), (37, 38)); S(3, (29, 28), (29, 38)); S(2, (23, 28), (23, 26))
COVER = d.text(); KEY = {}
SLATE4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f2'), K.P1('L_f3')]]
h = Sketch(W, H, 58, rock('rust'), "0-39| 0", COVER, KEY, water=('auto', 'Sea Cave', 'pf'), roads=[('street', 'slate')], steps='slate', shade='n', hedge='rust', ground=SLATE4)
# ---- the lip of the hole: 5 along the north where the lift comes down, 2 everywhere else
h.ht[:] = 2
edge(h, 4, (0, 17), (11, 16), (13, 15), (14, 14), (26, 15), (28, 16), (30, 17), (39, 16)); edge(h, 3, (0, 18), (12, 17), (14, 16), (15, 15), (25, 16), (27, 17), (29, 18), (40, 17))
P = lambda *p: Canvas(W, H, '.').area('x', *p)
h.ht[P((16, 17), (28, 17), (28, 23), (26, 26), (16, 26))] = 1; h.ht[P((17, 18), (27, 18), (27, 22), (25, 25), (17, 25))] = 0
# ---- and the shaft it is all at the bottom of
for n, r in ((5, 4), (6, 3), (7, 2), (8, 1), (9, 0)): h.level(n, (0, W - 1, r))
for n, x, y in ((5, 3, 14), (6, 2, 13), (7, 1, 12), (8, 0, 11)): h.raise_(n, h.box(0, 0, x, y))
for n, x, y in ((5, 40, 9), (6, 41, 8), (7, 42, 7), (8, 43, 6)): h.raise_(n, h.box(x, 0, 43, y))
h.raise_(3, h.box(0, 24, 0, 39)); h.raise_(3, h.box(0, 39, 43, 39)); h.raise_(5, h.box(43, 0, 43, 15)); h.raise_(3, h.box(43, 0, 43, 30))
h.settle()
for x, y, w, n in ((19, 14, 3, 4), (41, 16, 2, 2), (22, 25, 2, 2)): h.flight(x, y, w, n, 'slate')
# ---- who has which door, and what was built for this town and nowhere else: the arch over the Iron Pit, the Warden's door
for n, x, y in (('cv_pc', 5, 7), ('gt_gate4', 29, 5), ('lm_lift', 20, 3), ('cv_mart', 3, 18), ('th_ag', 10, 16), ('wh_e', 31, 17), ('wh_g', 4, 28), ('lb_l6b', 31, 30), ('th_ai', 24, 4), ('lb_l3a', 1, 31)): h.put(n, x, y)
h.lay(260, 16, 29, 27, 36)
RING = h.old[:, 19:24, 18:25]; h.raws += [(z, 18 + i, 19 + j, int(RING[z, j, i])) for z in range(3) for j in range(5) for i in range(7)]                                                 # the chalk is as they left it
# ---- the ore road's rails: in from the Tailings, round under the lip, and in at the smelter's door
def rail(k, *cells): h.raws += [(2, x, y, K.P1('cv_rail_' + k)) for x, y in cells]
rail('h', (0, 21), *[(x, 26) for x in range(2, 15)], *[(x, 28) for x in range(16, 29)], *[(x, 25) for x in range(30, 34)]); rail('sw', (1, 21), (15, 26)); rail('v', *[(1, y) for y in range(22, 26)], (15, 27), (29, 27), (29, 26)); rail('ne', (1, 26), (15, 28)); rail('nw', (29, 28), (34, 25)); rail('se', (29, 25))
for x0, x1, y in ((18, 21, 25), (24, 25, 25)): h.raws += [(2, x, y, K.P1('qy_rail_' + ('w' if x == x0 else 'e' if x == x1 else 'm'))) for x in range(x0, x1 + 1)]                              # the rail everyone leans on
def cart(x, y): h.raws += [(1, x, y, K.P1('cv_rail_h')), (2, x, y, K.P1('cv_cart'))]
for x, y in ((8, 26), (9, 26), (25, 28)): cart(x, y)
# ---- things, and why
for n, x, y in (('pf_signpost', 18, 6), ('pf_wlamp', 18, 8), ('pf_wlamp', 23, 8), ('hb_boxes', 14, 8), ('cv_cart', 15, 10), ('cv_tools', 22, 5),                       # the lift, and what came down in it
                ('pf_pcsign', 12, 10), ('fw_brazier', 4, 13), ('wr_ban_bone', 28, 9), ('pf_logbench', 38, 13), ('fw_brazier', 37, 12), ('hb_boxes', 40, 10), ('pf_wlamp', 40, 13),              # the arch
                ('pf_signpost', 2, 18), ('pf_wlamp', 9, 21), ('hb_barrels', 13, 20), ('hb_keg', 13, 23), ('pf_signpost', 16, 23), ('hb_keg', 2, 23),                                             # the Last Rung
                ('fw_brazier', 17, 18), ('fw_brazier', 26, 18), ('pf_logbench', 24, 24), ('hb_keg', 19, 24),                                                               # the ring
                ('cv_lamp_off', 6, 27), ('cv_lamp_off', 10, 28), ('cv_lamp_off', 14, 28), ('cv_tools', 13, 28),                                          # what the bandit drained
                ('lm_planter', 29, 22), ('x_boulder_rust', 29, 19), ('nt_rocks_s0', 39, 19), ('cv_cart', 39, 23), ('hb_crane', 38, 24), ('hb_barrel2', 30, 23), ('x_boulder_rust', 40, 27),                                         # the smelter's yard, and the window box
                ('cv_pump', 37, 31), ('pf_logbench', 37, 30), ('cv_lamp_on', 41, 30), ('cv_fung0', 36, 38), ('cv_fung1', 38, 38), ('hb_barrels', 37, 28),                                                                          # the sump
                ('pf_signpost', 15, 35), ('hb_washline', 1, 29), ('hb_boxes', 14, 32), ('cv_fung0', 14, 36), ('cv_fung1', 14, 35), ('cv_fung0', 28, 30), ('cv_fung1', 28, 31),               # round the back
                ('wr_rack', 30, 34), ('wr_rack', 30, 33), ('pf_wlamp', 30, 28), ('hb_keg', 11, 36)): h.put(n, x, y)
for x, y in ((5, 9), (26, 3), (38, 15), (11, 15), (16, 33), (39, 29)): h.put('lm_steam0', x, y)
# ---- who lives here
L = h.life
L('RIOLU', 19, 22, 'stands', face='right', why='copying the one on the left'); L('MAKUHITA', 26, 20, 'stands', face='left', why='next'); L('HARIYAMA', 24, 18, 'stands', face='left', why='referee; nobody argues')
L('TYROGUE', 19, 27, 'stands', face='up', why='leaning on the rail'); L('MANKEY', 21, 27, 'stands', face='up', why='on the rail, furious about something'); L('PANCHAM', 24, 13, 'stands', face='down', why='over the edge, being unimpressed'); L('CROAGUNK', 26, 13, 'stands', face='left', why='taking bets')
L('SCRAGGY', 16, 11, 'stands', face='down', why='watching from the good seats, over the edge') ; L('MACHAMP', 37, 14, 'stands', face='left', why='on the door of the Iron Pit')
L('GURDURR', 18, 28, 'walks', [(28, 28), (28, 26)], why='ore to the smelter'); L('TIMBURR', 13, 25, 'walks', [(4, 25)], why='ore to the smelter, dropping some'); L('ARON', 30, 26, 'grazes', why='picking up what the Timburr drops'); L('CARKOL', 36, 26, 'grazes', why="the smelter's")
L('DRILBUR', 39, 21, 'stands', face='down', why='came up in the wrong yard'); L('GRIMER', 40, 34, 'swims', [(42, 34), (42, 36)], why='the sump is his'); L('STUNFISK', 41, 32, 'swims', [(42, 33)], why='under the bench, more or less, waiting to be stepped on')
L('WOOBAT', 6, 5, 'flies', [(16, 4), (24, 6), (12, 8)], why='round the top of the shaft, where the draught is'); L('NOIBAT', 34, 3, 'flies', [(28, 5), (20, 2), (38, 6)], why='the same, and louder')
L('TRUBBISH', 3, 28, 'grazes', why='behind the Union Hall, where the tea leaves go'); L('SABLEYE', 41, 12, 'stands', face='left', why='eats the lamp oil when the kids are not looking'); L('ROGGENROLA', 38, 6, 'sleeps', why='has been here longer than the hole'); L('MEDITITE', 39, 38, 'stands', face='up', why='the only quiet place in town')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
