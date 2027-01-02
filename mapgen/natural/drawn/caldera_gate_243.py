"""Cindervault - Caldera Gate (243).

ONE SENTENCE   There is one crack in the side of the mountain wide enough for a cart, and Cindervault has put a wall across it, a gate in the wall and a soldier in the gate, who asks everybody the same
               thing: is that true?
THE BIG THING  The gate.  One stone wall from shoulder to shoulder of the crack, two round towers, and one low place in it where the fire is let out.  You come in under the arch, and the first thing you see
               is two black dragons either side of a stair, and the second is the lake of fire, right there on your left, behind a rail that comes up to your knee.
WHO            Whoever is waiting to be let in, and what they are saying while they wait.
SMALL PLACES   1. the oath stone, and the queue for it, in front of the dragon that listens   2. the overlook, a shelf over the fire lake   3. the fire's own way out, under the cart bridge and through the wall   4. the inn that's inside the
               gate, for people who are not let any further   5. the riddle, in the corner by the tower, for people with time
STREETS        The Ashmarch road, in from the west over the bridge.  The Gate way, from the skull straight up to the overlook and the Slag Ward.  The Terrace stair, the long one, on the right.
0 the court, 3 the overlook, 5 the foot of the Forge Terraces.

WHAT IT IS BUILT OF   Tan stone, and it's the only thing in Cindervault that is, with the Foundry's front: what belongs to everybody is stone and what belongs to somebody is clay.  The inn is clay, and tan, because down here
               the smoke goes over the top of it.
NOBODY ELSE HAS   The gate, and the two dragons that were here before it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 24
d = Canvas(W, H, '#'); A = d.area; S = lambda w, *p: d.run('_', w, *p, on='.')
# ---- the crack: the court, and the two ways up out of it
A('.', (-1, 12), (4, 12), (5, 10), (36, 10), (36, 22), (-1, 22))
A('.', (16, -1), (23, -1), (24, 4), (23, 11), (16, 11)); A('.', (1, 22), (37, 22), (37, 25), (1, 25)); A('.', (9, 9), (12, 8), (14, 5), (15, 11), (9, 12)); A('.', (31, 2), (37, 2), (38, 5), (36, 11), (32, 11))
# ---- the lake, and the way it goes out
A('~', (5, -1), (13, -1), (14, 4), (13, 7), (10, 9), (5, 9), (4, 5)); d.g[8:24, 7:9] = '~'
# ---- the streets
S(3, (-1, 14.5), (12, 14.5), (20, 14.5)); S(4, (20, 25), (20, 12)); S(3, (20.5, 12), (20.5, 1)); S(3, (21, 13.5), (34, 13.5)); S(3, (34.5, 14), (34.5, 3))
G = lambda *p: d.area('r', *p, on='.')
G((9, 16), (13, 16), (13, 18), (9, 18)); G((35, 11), (37, 11), (37, 17), (35, 16)); G((21, 10), (25, 11), (25, 12), (22, 12)); G((22, 1), (24, 1), (24, 6), (22, 6)); G((2, 11), (6, 11), (6, 12), (2, 12)); G((22, 16), (25, 15), (25, 17), (22, 17))
COVER = d.text(); KEY = dict(r='tg_red')
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 61, rock('basalt'), "0-23| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char', 'x_dead_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
edge(h, 1, (0, 11), (4, -1), (14, 10), (37, 24)); edge(h, 2, (0, 10), (3, -1), (15, 9), (38, 24)); edge(h, 3, (0, 9), (2, -1), (16, 8), (39, 24)); edge(h, 4, (0, 8), (1, -1), (24, 7)); edge(h, 5, (0, -1), (25, 6)); edge(h, 6, (0, -1), (26, 2), (31, 1), (38, 2)); edge(h, 7, (0, -1), (27, 1), (30, 0), (39, 1))
h.settle()
for x, y, w, n in ((19, 8, 3, 3), (33, 6, 3, 5)): h.flight(x, y, w, n, 'basalt')
h.bridge(6, 12, 9, 16, 'stone')
# ---- the wall: a coping, and three rows of stone down to the road.  Two places you can see through it: the gate, as wide as the road, and the low arch the fire goes out by
B = h.bit
for x in [*range(0, 6), *range(10, 15), *range(25, 36)]:
    w = {1: 3, 2: 4, 3: 5, 11: 0, 12: 1, 13: 2, 28: 0, 29: 1, 30: 2, 32: 3, 33: 4, 34: 5}.get(x)       # the guardroom's windows, and the customs clerk's, and the two the inn rents out when it's full
    for r_, y in ((0, 19), (1, 20), (1, 21), (2, 22)): B('stt_wall_windows', w, y - 20, (x, y)) if w is not None and y in (20, 21) else B('stt_wall_m', 0, r_, (x, y))
for x, c in ((6, 0), (7, 1), (8, 3), (9, 4)):                                                          # the sluice
    B('stt_wall_m', 0, 0, (x, 19)); B('stt_wall_m', 0, 1, (x, 20)); B('stt_arch_flat', c, 0, (x, 21)); B('stt_arch_flat', c, 1, (x, 22))
for x, c in ((17, 0), (18, 1), (19, 2), (20, 2), (21, 3), (22, 4)):                                    # the gate, and the walk over it
    B('stt_bridge_land', 0, 0, (x, 19))
    for r_ in (0, 1, 2): B('stt_arch_wide', c, r_, (x, 20 + r_))
for x, y in ((15, 17), (23, 17), (35, 17)): h.put('stt_tower_round', x, y)
h.put('tk2', 25, 5)                                                                                    # the inn
# ---- things, and why
for n, x, y in (('dragon_sit', 16, 8), ('dragon_sit', 23, 8), ('fw_brazier', 17, 17), ('fw_brazier', 22, 17), ('pf_roadstone', 16, 13),                                      # the way in, and the stone you say it to
                ('pf_signpost', 17, 6), ('lm_viewer', 17, 4), ('pf_logbench', 17, 2), ('fw_brazier', 22, 6),                                                                 # the overlook
                ('pf_beacon', 12, 10), ('hb_barrel2', 14, 10), ('wr_rack', 11, 11), ('cv_tools', 13, 12), ('hb_boxes', 10, 11),                                               # the Gate Smith's, by the fire
                ('wr_ban_ash', 2, 10), ('hb_crates4', 1, 17), ('fw_brazier', 5, 11), ('pf_wagon', 10, 16),                                               # the Clerk's desk, and the wagon he's still counting
                ('pf_logbench', 29, 15), ('hb_keg', 31, 12), ('hb_keg', 13, 17), ('pf_wlamp', 32, 9), ('hb_washline', 28, 3),                                            # the inn
                ('wr_firering', 33, 16), ('pf_logbench', 34, 17), ('wr_supply', 35, 13), ('fw_brazier', 26, 16), ('fw_brazier', 30, 16),             # the ones who didn't get any further
                ('fw_brazier', 32, 2), ('fw_brazier', 36, 2), ('hb_boxes', 36, 11), ('x_boulder_basalt', 28, 0)): h.put(n, x, y)
h.raws += [(2, x, 9, K.P1('qy_rail_' + k)) for x, k in ((9, 'w'), (10, 'm'), (11, 'm'), (12, 'm'), (13, 'e'))]                                                                  # a rail that comes up to your knee
for x, y in ((7, 1), (11, 3), (9, 6), (30, 3), (26, 4)): h.put('fw_smoke_a', x, y)
# ---- who's waiting
L = h.life
L('FARFETCHD', 15, 14, 'stands', face='right', why='next; has been asked if that is a weapon'); L('MIMIKYU', 14, 14, 'stands', face='right', why='has just heard what they ask you, and has gone very quiet'); L('ZORUA', 12, 13, 'walks', [(2, 13)], face='left', why='has remembered it left something at home')
L('GUMSHOOS', 3, 16, 'stands', face='right', why="the Clerk's; it can always tell"); L('TAUROS', 13, 16, 'stands', face='right', why="the Drover's; the wheels are still smoking"); L('MACHAMP', 22, 16, 'stands', face='left', why='winds the portcullis up; four arms, two handles')
L('TALONFLAME', 6, 4, 'flies', [(13, 1), (20, 6), (9, 8)], why='riding the hot air off the lake'); L('SALANDIT', 13, 8, 'stands', face='up', why='as near to the lake as it dares'); L('SLUGMA', 11, 8, 'stands', face='up', why='wondering if it should')
L('PONYTA', 32, 13, 'stands', face='up', why='at the trough'); L('LILLIPUP', 30, 13, 'sleeps', why="the inn's"); L('RHYDON', 32, 17, 'stands', face='up', why='was not let any further; it was honest about the statue'); L('MUNCHLAX', 32, 15, 'stands', face='down', why='waiting for the pot')
L('GURDURR', 27, 14, 'walks', [(33, 14)], face='left', why='is meant to be mending the wall'); L('DEINO', 25, 15, 'stands', face='up', why="the Oath-Guard's; bites anything that says it doesn't bite"); L('MURKROW', 27, 12, 'flies', [(10, 16), (31, 17), (18, 13)], why='works the queue')
L('ESPEON', 22, 4, 'sleeps', why='the warmest spot on the overlook')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
