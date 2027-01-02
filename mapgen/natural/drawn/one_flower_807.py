"""One Flower (807): the mouth in the lump of rock in the middle of the hall, in the Darkglass Mine, right beside the vein.
What it is: a pocket they cut inside the vein itself, so it's black all round, and under your feet as well.  A Golurk was put in here to hold a lamp for them.  They knocked off, and nobody told it.
What's happened since: somebody had a seed on his boot.  It came up by the Golurk's foot, because that's where the light was.  So it turned round, and it's stood over it ever since, with its light on it.  It hasn't moved since the spring.
There's grass coming as well now.
The big thing: a whole black room, and one pool of light in it no bigger than a cart, and one red flower in the middle of that, and a stone giant looking down at it.
Who's here: him.  Six Glimmet who've come and stood round the edge in the light.  They think they're flowers as well, and nobody's liked to say.  He gives them a drop of water too.  The Machoke from the pump, who comes over in his tea
break and takes his hat off.  A Drilbur who's dug a hole for the next one, if there's ever a next one.
0 all of it.
Where things are: the herb's in the grass, and it isn't a flower either; the candy's in the far corner with the lamp he used to hold; the ether's in the other one, behind the glass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "One Flower"
W, H = 30, 26; P1 = K.P1
MOVED = {(23, 8): (25, 12), (5, 12): (6, 8), (12, 9): (14, 12)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 8), (5, 6), (8, 5), (10, 4), (17, 4), (19, 6), (19, 8), (25, 8), (27, 10), (27, 14), (24, 16), (19, 16), (17, 18), (17, 23), (14, 23), (14, 19), (9, 19), (6, 17), (5, 14), (3, 13))
d.g[room] = '_'; floor = d.g == '_'
d.area('=', (9, 8), (11, 7), (14, 7), (16, 9), (16, 12), (14, 14), (10, 14), (8, 12), (8, 9))                          # where the light falls
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('patch', 'gd_floor_'), ('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.roads = [(h.roads[0][0], floor & (d.g != '=')), h.roads[1]]
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- it; and what came up after it, to keep it company
T(5630, (12, 12))
h.raws += [(2, x, y, P1(n)) for n, x, y in (('gr_clover0', 11, 12), ('gr_clover1', 13, 12), ('gr_tuft1', 13, 13), ('gr_tuft0', 11, 11), ('gr_tuft2', 11, 13), ('gr_clover0', 13, 11), ('gr_tuft0', 14, 10), ('gr_tuft2', 10, 10), ('gr_clover1', 12, 13))]
# ---- what they water it with, and the next one's hole
P(('hb_barrel2', 18, 11),); T('hb_keg', (17, 12)); T('cv_tools', (20, 13))
# ---- the glass, that nobody ever got round to cutting
P(('L_stal', 5, 7), ('L_stal', 18, 6), ('L_stal', 7, 15), ('L_stal', 24, 9), ('x_boulder_basalt', 23, 13), ('cv_lamp_off', 26, 11), ('cv_lamp_off', 13, 17), ('cv_lamp_off', 17, 17), ('cv_lamp_off', 7, 5)); T('L_rubble0', (22, 10), (16, 15), (5, 11)); T('L_rubble1', (21, 14), (10, 17), (15, 5)); T('L_rock0', (25, 13), (4, 12)); T('L_rock1', (11, 5),)
cr('grey', ('t', 4, 9), ('e', 10, 5), ('c', 17, 5), ('t', 21, 9), ('e', 26, 14), ('c', 8, 17), ('c', 20, 15), ('c', 6, 14))
L('GOLURK', 12, 10, face='down', turns=False, why="was told to hold the light.  It's holding the light")
L('GLIMMET', 8, 11, face='right', turns=False, why="thinks it's a flower"); L('GLIMMET', 9, 13, face='right', turns=False, why="thinks it's a flower, and that it's doing rather well"); L('GLIMMET', 12, 14, face='up', turns=False, why="thinks it's a flower")
L('GLIMMET', 15, 13, face='left', turns=False, why="thinks it's a flower"); L('GLIMMET', 16, 10, face='left', turns=False, why="thinks it's a flower"); L('GLIMMET', 15, 8, face='left', turns=False, why="has started to wonder")
L('MACHOKE', 15, 16, face='up', why="from the pump.  Comes over in his tea break and takes his hat off")
L('DRILBUR', 21, 12, face='left', why="has dug a hole, for the next one, if there's ever a next one")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
