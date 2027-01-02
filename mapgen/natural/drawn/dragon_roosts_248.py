"""Pyre Keep - Dragon Roosts (248).

ONE SENTENCE   A dragon won't sleep in a stable, so Cindervault gave them a cliff, and put straw on every ledge of it, and the older the dragon the higher the ledge.
THE BIG THING  The cliff under Old Cinder.  He's at the very top with his nose over the edge, and under him it goes straight down, ten lines of rock with nothing on them, into the lake.  Everything else on the
               map is a step somebody has climbed on the way to that: the pups at the bottom, the hatchery and the grown ones half way, and then a stair, and then him.
WHO            Dragons, by age.  And the people who sweep up after them.
SMALL PLACES   1. the training rail, along the bottom ledge, where nobody has to look down   2. the harness tent   3. the hatchery, round a crack where the heat comes up   4. the barn, which is for the straw;
               no dragon has ever been in it   5. the high roost: a cairn, a saddle nobody is to touch, and a view
0 the lake, 2 the training ledge, 5 the roosts, 9 the high roost.

WHAT IT IS BUILT OF   Rock and straw.  The barn is the only house up here, black clay like everything this near the top of the chimney, and its lean-to is patched with whatever a dragon hadn't sat on.
NOBODY ELSE HAS   Old Cinder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 24
d = Canvas(W, H, '.'); A = d.area; S = lambda w, *p: d.run('_', w, *p, on='.')
A('~', (-1, 8), (3, 8), (3, 24), (-1, 24)); A('~', (21, 14), (36, 11), (36, 24), (21, 24)); d.g[4:7, 15:18] = '~'; d.g[5:8, 16:19] = '~'
S(2, (4, 15), (6, 16)); S(3, (7, 16.5), (8, 17.5), (12.5, 18), (12.5, 22)); S(3, (14.5, 16), (12.5, 18)); S(3, (14.5, 13), (14.5, 11)); S(3, (25.5, 5), (25.5, 12)); S(2, (14, 12), (20, 12), (26, 12))
COVER = d.text(); KEY = {}
EARTH4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 61, rock('basalt'), "0-23| 0", COVER, KEY, wood=['x_dead_char', 'x_pine_char'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='char', ground=EARTH4)
def deep(n, *cols): edge(h, n, *cols)
deep(1, (0, 15), (2, 23), (22, 17), (33, 14)); deep(2, (0, -1), (1, 14), (3, 22), (21, 16), (32, 13)); deep(3, (0, -1), (2, 13), (8, 15), (31, 12)); deep(4, (0, -1), (3, 12), (9, 14), (30, 11)); deep(5, (0, -1), (4, 11), (10, 13), (29, 10))
deep(6, (0, -1), (5, 3), (18, 9)); deep(7, (0, -1), (6, 2), (19, 8)); deep(8, (0, -1), (7, 1), (20, 7)); deep(9, (0, -1), (8, 0), (21, 6)); deep(10, (0, -1), (22, 2)); deep(11, (0, -1), (23, 1), (30, 0)); deep(12, (0, -1), (24, 0), (29, -1))
h.settle(); h.wet &= (h.ht == 0) | h.box(12, 4, 17, 8); h.rocky |= h.ht >= 6
for x, y, w, n in ((13, 13, 3, 3), (24, 6, 3, 4), (11, 22, 3, 2)): h.flight(x, y, w, n, 'basalt')
# ---- the skybridge comes in here
for y in range(12, 16): h.raws += [(z, x, y, t) for x in range(0, 4) for z, t in ((0, K.P1('L_floorpatch_00')), (1, K.P1('lm_grate')), (2, 0))]
for y in (11, 16): h.raws += [(2, x, y, K.P1('qy_rail_' + ('e' if x == 3 else 'm'))) for x in range(0, 4)]
h.raws += [(2, x, 21, K.P1('qy_rail_' + ('w' if x == 15 else 'e' if x == 19 else 'm'))) for x in range(15, 20)]                                                                                # the training rail
# ---- things, and why
h.house('tn1', 8, 7)                                                                                   # the barn
for n, x, y in (('pf_hayrick', 11, 7), ('hb_barrel2', 12, 11), ('cv_nest', 14, 8), ('cv_nest', 17, 9), ('cv_nest', 13, 9), ('wr_sacks', 11, 12),      # the barn, and the hatchery
                ('wr_ban_ash', 22, 7), ('fw_brazier', 28, 11),                                                                                       # the grown ones
                ('pf_roadstone', 27, 4), ('wr_ban_ash_t', 33, 2), ('wr_bones0', 30, 4), ('wr_bones1', 33, 5), ('pf_hayrick', 31, 4),                                                              # his
                ('wr_tent_r', 5, 16), ('hb_washline', 8, 18), ('wr_rack', 4, 17), ('pf_hayrick', 4, 20), ('pf_signpost', 10, 18), ('hb_keg', 19, 16), ('wr_sacks', 9, 16)): h.put(n, x, y)
for x, y in ((16, 3), (17, 5), (26, 19), (31, 17), (23, 21), (0, 18), (34, 20)): h.put('fw_smoke_a', x, y)
# ---- who's on which ledge
L = h.life
L('CHANSEY', 15, 9, 'stands', face='down', why='on loan from the Center; sits on the ones whose mothers are flying'); L('SHELGON', 11, 11, 'stands', face='down', why='waiting; it is what Shelgon do'); L('HAXORUS', 24, 12, 'sleeps', why="the Axew's; one eye open")
L('TURTONATOR', 16, 9, 'stands', face='up', why='checking the temperature, by being it'); L('MACHOP', 8, 9, 'walks', [(19, 12)], why='sweeps up after them; it is a big job')
L('DRAGONITE', 27, 14, 'flies', [(33, 9), (29, 20), (20, 17)], why='out over the lake and back in time for supper'); L('ALTARIA', 5, 4, 'flies', [(16, 3), (24, 8)], why='sings the little ones down')
L('DRAMPA', 17, 16, 'stands', face='down', why='taught the ones who taught these ones'); L('JANGMOO', 8, 20, 'stands', face='right', why='practising'); L('JANGMOO', 10, 20, 'stands', face='left', why='practising harder') ; L('GIBLE', 19, 18, 'stands', face='right', why='has jumped off twice today')
L('SWABLU', 16, 20, 'grazes', why='somebody told it that it is a dragon'); L('DEINO', 4, 19, 'stands', face='up', why='eating a saddle')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
