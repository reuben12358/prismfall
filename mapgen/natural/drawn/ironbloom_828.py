"""Ironbloom (828).
1. What it is: a foundry and its greenhouse, on the day after they swapped.  The foundry's come into flower and the garden's rusted, and nobody who's walked round it has noticed what shape it is.
2. The one big thing: the shape it is.  The road in is the stem, the works stands on one leaf and the conservatory on the other, and the iron flower everyone's come to see is the ground they're standing on.
3. Who lives here: steel, doing what a garden does.  Something to plant, something to pollinate, something to eat the leaves, and a worm.
4. Small places: the nursery, where lamp-posts are coming up, smallest at the front; the vegetable bed, which is Ferroseed; the rails that ran out of the works and went to seed; the petal that's come off.
Heights: 10 the ground.  The petals are thin, two lines; the stem and the leaves have more under them.
WHAT IT IS BUILT OF (Flint, 2027-01-02).  Cogsworth's works, off Cogsworth's drawing, brick and a barrel roof; except that the stack's gone out and come into flower.  The conservatory was glass.  It's all gone copper now, ribs, panes
and everything, one great rust-coloured back with a window left in it, and behind the window there are still flowers.  Nobody else has either, like that."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 66, 54
class Shut(Hung):
    """the same, and the doors nobody answers are drawn and shut (Lit in sketch.py does this too)"""
    def brush(self, L, ts):
        super().brush(L, ts)
d = Canvas(W, H, "'"); under = []; iron = np.zeros((H, W), bool)
M = lambda *p: Canvas(W, H, '.').area('#', *p)
def body(n, *pts): m = M(*pts); d.g[m & (d.g == "'")] = ':'; under.append((n, m)); return m
def ground(*pts): m = d.area('.', *pts); under.append((10, m)); return m
# ================ the flower: a heart and six petals, each its own
heart = ((39, 28), (39, 24), (43, 21), (50, 21), (54, 24), (54, 30), (50, 33), (43, 33)); PETALS = dict(
    north=((43, 22), (40, 17), (39, 13), (41, 10), (44, 9), (48, 10), (50, 13), (50, 22)), northeast=((50, 22), (52, 16), (54, 12), (58, 10), (62, 11), (63, 14), (61, 18), (57, 22), (53, 25)), east=((53, 24), (58, 22), (62, 22), (64, 25), (64, 28), (61, 31), (57, 31), (53, 30)),
    southeast=((53, 29), (58, 33), (61, 37), (61, 41), (58, 43), (54, 42), (51, 38), (50, 32)), south=((49, 32), (49, 38), (48, 43), (45, 46), (42, 45), (40, 41), (41, 37), (43, 32)), southwest=((44, 33), (40, 35), (37, 39), (34, 41), (31, 39), (31, 35), (34, 31), (40, 27)))
iron |= body(9, (54, 22), (57, 20), (61, 16), (63, 13), (63, 15), (61, 19), (57, 22), (54, 23)); iron |= body(9, (56, 30), (61, 30), (64, 27), (64, 29), (61, 32), (57, 32))
iron |= body(8, (52, 39), (61, 40), (61, 43), (58, 45), (54, 44)); iron |= body(9, (52, 39), (61, 40), (61, 42), (58, 44), (54, 43))
iron |= body(7, (42, 44), (48, 42), (47, 46), (45, 50), (43, 48)); iron |= body(8, (41, 43), (48, 42), (48, 45), (45, 48), (42, 47)); iron |= body(9, (41, 42), (48, 42), (48, 44), (45, 47), (42, 46)); iron |= body(8, (31, 38), (38, 37), (37, 41), (34, 43), (31, 41)); iron |= body(9, (31, 38), (40, 35), (37, 40), (34, 42), (31, 40))
for k in PETALS: iron |= ground(*PETALS[k])
iron |= ground(*heart)
# ================ the one that came off
iron |= body(9, (34, 21), (38, 20), (39, 22), (36, 24)); iron |= ground((34, 19), (37, 17), (39, 20), (37, 22), (34, 22))
# ================ the stem, and its two leaves: the works on one, the conservatory on the other
body(7, (-1, 29), (30, 28), (29, 32), (24, 33), (-1, 34)); body(8, (-1, 29), (30, 28), (29, 31), (-1, 33)); body(9, (-1, 29), (30, 28), (29, 30), (-1, 32))
body(6, (10, 46), (23, 44), (20, 50), (16, 54), (13, 51)); body(7, (9, 45), (24, 43), (22, 47), (17, 51), (12, 50)); body(8, (8, 44), (26, 41), (23, 46), (17, 50), (12, 49)); body(9, (7, 42), (27, 39), (27, 40), (23, 45), (17, 49), (12, 48))
body(8, (28, 21), (33, 15), (32, 19), (30, 22), (28, 24)); body(9, (27, 21), (35, 12), (35, 13), (33, 17), (30, 21), (28, 24))
ground((17, 25), (15, 18), (17, 12), (23, 8), (30, 7), (35, 9), (36, 12), (34, 16), (30, 20), (27, 25)); ground((-1, 24), (14, 24), (26, 23), (31, 24), (31, 29), (24, 30), (-1, 31)); ground((4, 29), (26, 29), (28, 33), (27, 39), (23, 44), (17, 48), (12, 47), (7, 42), (3, 37), (3, 32))
# ================ the ways: the stem, and a vein down the middle of every leaf and petal
r = lambda ch, w, *p: d.run(ch, w, *p, on='.')
r('_', 5, (-3, 27.5), (8, 27.5)); r('_', 4, (8, 27), (22, 27), (32, 27)); r('_', 3, (21, 26), (22, 20), (26, 14), (32, 10)); r('_', 2, (27, 14), (33, 15)); r('_', 3, (20, 28), (19, 34), (15, 40), (14, 45)); r('_', 2, (18, 36), (14, 37.5)); r('_', 2, (16, 39), (7, 39)); r('_', 2, (18, 36), (26, 37)); None
d.area('~', (17, 39), (21, 38), (22, 40), (21, 42), (18, 43), (16, 41))                                     # the quench tank, which has lilies
r('=', 2, (46, 20), (45, 11)); r('=', 2, (51, 22), (55, 17), (60, 12)); r('=', 2, (52, 27), (62, 27)); r('=', 2, (51, 31), (55, 36), (59, 41)); r('=', 2, (46, 31), (46, 38), (45, 44)); r('=', 2, (42, 30), (37, 35), (32, 39)); r('=', 4, (39, 27), (43, 27))
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (40, 11), (45, 10), (45, 15), (44, 20), (41, 17)); G('r', (47, 14), (50, 13), (50, 21), (48, 22)); G('g', (47, 10), (50, 13), (47, 13)); G('r', (52, 16), (55, 12), (58, 11), (55, 16), (52, 20)); G('g', (58, 16), (63, 12), (61, 18), (57, 21)); G('r', (55, 24), (60, 22), (63, 24), (63, 26), (55, 26)); G('g', (56, 29), (63, 28), (61, 30), (57, 31))
G('r', (56, 32), (60, 37), (61, 40), (58, 37), (54, 32)); G('g', (51, 34), (53, 39), (56, 42), (54, 42), (51, 38)); G('r', (41, 37), (43, 33), (45, 34), (44, 42), (41, 41)); G('g', (47, 35), (49, 35), (49, 39), (47, 44)); G('g', (32, 33), (37, 29), (38, 31), (34, 36), (31, 37)); G('r', (36, 38), (40, 34), (43, 32), (40, 36), (36, 40))
G('#', (22, 7), (33, 7), (30, 10), (27, 9), (26, 12)); G('#', (15, 16), (17, 17), (18, 24), (16, 25)); G('v', (26, 18), (33, 16), (30, 20), (26, 23)); G('#', (26, 29), (28, 31), (28, 35), (26, 33)); G('v', (24, 38), (28, 38), (24, 43), (22, 43)); G('v', (3, 35), (5, 35), (6, 39), (4, 38)); G('v', (17, 18), (20, 18), (20, 24), (18, 24)); G('v', (33, 9), (36, 11), (34, 15), (32, 14))
COVER = d.text().replace(":*", "'*")
KEY = dict(r='tg_rust', g='tg_gold', v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Shut(W, H, 60, rock('night'), "0-53| 0", COVER, KEY, wood=['x_tree_rust', 'x_pine_rust'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('patch', 'E_floorpatch_')], steps='night', shade='n', hedge='rust', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0; h.dyed = [(iron, 'rust')]
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
h.settle()
P1 = K.P1
for y in range(25, 29):
    for x in range(30, 40): h.iron += [(0, x, y, 0), (1, x, y, P1('lm_grate')), (2, x, y, 0)]
rust = rock('rust')['rock']['c']; h.raws += [(0, int(x), int(y), rust) for y, x in np.argwhere(iron & (d.g != ':') & ~ND.binary_dilation(h.sky, [[0, 1, 0], [1, 1, 1], [0, 0, 0]]))]                           # you're walking on the petal itself
h.iron += [(2, x, y, P1('lm_railing_m')) for x in range(32, 38) for y in (24, 29)]
h.put('lm_sun', 44, 24)
for x, y in ((43, 23), (46, 22), (50, 23), (50, 29), (46, 30), (43, 30)): h.put('cr_orange_t', x, y - 1)                                                          # and round the eye of it
for x, y in ((44, 22), (48, 22), (51, 25), (51, 28), (48, 30), (42, 24)): h.put('cr_orange_c', x, y)
# ================ the works, and the rails that ran out of it and went to seed
h.house('hg77', 23, 15)
for j, q in enumerate((0, 1, 2, 3, 4, 5)):                                                               # the stack.  Somebody lit it on the day, and this is what came out
    for c in (0, 1): h.bit('stt_tower_round', c, q, (27 + c, 8 + j))
h.put('nt_azalea2', 27, 7, 99); h.tile(5646, (29, 13), (18, 14)); h.tile(5639, (30, 12), (19, 13)); h.tile(5650, (29, 11), (17, 15)); h.tile(5639, (14, 33), (16, 34)); h.tile(5650, (15, 34), (13, 32)); h.tile(5646, (14, 31), (17, 33))
for n, x, y in (('v', 19, 16), ('v', 19, 17), ('v', 19, 18), ('v', 19, 19), ('v', 19, 20), ('v', 19, 21), ('ne', 19, 22), ('h', 20, 22), ('h', 21, 22), ('nw', 22, 22), ('v', 22, 21), ('v', 22, 20), ('sw', 22, 19), ('se', 21, 19), ('end', 21, 20)): h.tile('cv_rail_' + n, (x, y))
for n, x, y in (('hb_barrel2', 19, 11), ('lm_gearbox', 26, 16), ('lm_arclamp', 24, 21), ('hb_boxes', 16, 17)): h.put(n, x, y)
# ================ the conservatory
h.house('mm232', 9, 37)
soil = np.zeros((H, W), bool); soil[41:44, 8:13] = True; q = shapes(soil); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % q[y, x])) for y, x in np.argwhere(soil)]
for n, x, y in (('pf_signpost', 11, 24), ('lm_topiary', 4, 33), ('lm_topiary', 15, 31), ('hb_barrel2', 13, 35), ('cv_tools', 13, 44), ('lm_arclamp', 22, 23), ('lm_arclamp', 4, 23),
                ('lm_arclamp', 21, 30), ('lm_arclamp', 23, 30), ('pf_wlamp', 22, 32), ('pf_wlamp', 24, 32), ('gl_lamp', 23, 35), ('gl_lamp', 25, 34), ('lm_bollard', 24, 39), ('lm_bollard', 23, 38), ('lm_bollard', 25, 38)): h.put(n, x, y)
# ================ the petals
for n, x, y in (('cv_nest', 60, 13), ('cv_nest', 59, 14), ('x_boulder_rust', 41, 12), ('x_boulder_rust', 60, 24), ('nr_colfall', 33, 37), ('cr_orange_e', 45, 41), ('cr_orange_c', 57, 38), ('cr_orange_c', 42, 15), ('cr_orange_c', 58, 24), ('cr_orange_e', 35, 32)): h.put(n, x, y)
for x, y in ((31, 8), (20, 10) if 0 else (33, 9), (16, 18), (11, 46), (16, 22), (27, 22)): h.tree('x_tree_rust', x, y)
L = h.life
L('FERROSEED', 9, 41, face='down', why='planted'); L('FERROSEED', 11, 41, face='down', why='planted'); L('FERROSEED', 12, 43, face='down', why='planted, and coming up'); L('FERROSEED', 10, 43, face='down', why='planted late'); L('COPPERAJAH', 15, 43, face='left', why="waters the bed, with oil")
L('SCIZOR', 4, 36, face='left', why='does the topiary'); L('KLEFKI', 19, 25, face='down', why='hung up by the gate with the other one'); L('KLEFKI', 21, 25, face='down', why="hung up by the gate; neither of them opens it")
L('KLINK', 40, 15, 'flies', [(46, 12), (49, 18), (46, 24), (42, 19)], why='goes from flower to flower, like anything small in a garden'); L('KLINK', 55, 15, 'flies', [(60, 14), (56, 20), (50, 25), (52, 18)], why='does the next petal'); L('KLANG', 58, 27, 'flies', [(62, 25), (54, 29), (48, 27), (55, 25)], why='the bumblebee')
L('BRONZOR', 19, 39, 'swims', [(20, 39), (20, 40)], why='a lily pad'); L('BRONZOR', 18, 41, 'swims', [(19, 41)], why='another')
L('ARON', 20, 20, face='right', why="eats the rails, which somebody has to, or they'd be everywhere"); L('ARON', 23, 19, face='left', why='starts from the other end'); L('AGGRON', 25, 21, 'sleeps', why='their mother, full')
L('SKARMORY', 58, 14, face='left', why='sits'); L('SKARMORY', 55, 9, 'flies', [(62, 8), (64, 16), (56, 18)], why='brings back anything shiny for the nest')
L('STEELIX', 43, 40, 'sleeps', why='the worm'); L('EXCADRILL', 59, 39, face='left', why='turns the soil over; it is iron, and it takes him all day')
L('MAWILE', 56, 35, face='down', why='stands among the flowers with its back to you, and waits'); L('BISHARP', 34, 36, face='down', why="the scarecrow"); L('MURKROW', 34, 34, 'grazes', why="isn't scared of it")
L('METANG', 37, 23, 'flies', [(34, 24), (32, 20), (36, 16), (39, 20)], why="keeps hold of the petal that came off, in case anybody wants to put it back"); L('MAGNEZONE', 30, 12, face='down', why='likes it here and has never asked itself why')
h.knock = ((23, 15), (9, 37))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
