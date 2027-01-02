"""The Canary (786): the mouth in the corner by the breaker, in the Darkglass Mine.
What it is: every mine keeps a little yellow bird.  While it's singing there's air.  If it stops, you run.
What's happened since: they got fond of it.  The first cage you could hang on a nail.  They built it a bigger one every year after that, out of whatever there was, and by the end they'd got hold of a bandstand.
The big thing: the cage, white, two storeys high, at the bottom of the mine, with one small yellow bird in it; and everything enormous that lives down here sat round it, listening.
It's been singing for eleven years.  Nobody dares let it have a night off.
Who's here: the bird.  A Steelix, a Golurk, a Garganacl, and an Onix up on the gallery, all ready to get up.  An Excadrill with something hot for its throat.  A Lairon whose turn it is to sleep.  A Deino who's never seen it and thinks it must be about the size of the Steelix.
0 round the cage, 1 the gallery either side.
Where things are: the seed's its supper, at the door of the cage; the candy's been left for it up on the gallery; the ether's where the old cages are."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Canary"
W, H = 30, 30; P1 = K.P1
MOVED = {(7, 6): (25, 6), (11, 13): (3, 18), (16, 9): (16, 16)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 12), (5, 12), (6, 9), (9, 8), (11, 6), (19, 6), (21, 4), (26, 4), (28, 6), (28, 11), (25, 12), (25, 15), (22, 18), (20, 21), (17, 22), (17, 27), (14, 27), (14, 23), (9, 23), (5, 21), (2, 21))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (12, 9), (19, 9), (20, 13), (19, 18), (17, 20), (17, 27), (14, 27), (14, 20), (11, 17), (11, 12), on='.')
h = Sketch(W, H, 57, rock('rust'), "0-29| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
low = np.zeros((H, W), int); low[A((0, 0), (8, 0), (8, 14), (7, 16), (0, 16))] = 1; low[A((21, 0), (30, 0), (30, 11), (22, 11), (21, 9))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):                                                                                      # past the third line of the wall it's dark, and darker
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.flight(4, 15, 2, 1, 'rust'); h.flight(23, 10, 2, 1, 'rust')
h.raws += [(1, 14 + i, 26, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the cage
P(('gazebo', 13, 6))
# ---- the first three it had
T('mn_trap', (4, 18), (5, 18), (6, 18))
# ---- what it's been brought
T('mn_dt_plate', (13, 16), (18, 16)); T('hb_keg', (12, 15)); T(4941, (19, 14), (11, 15)); T(5638, (18, 15), (12, 16)); P(('mn_candelabra', 11, 17), ('mn_candelabra', 20, 16))
# ---- and the mine, going on as usual
P(('cv_frame', 14, 22), ('cv_lamp_on', 9, 8), ('cv_lamp_on', 19, 6), ('L_stal', 2, 12), ('L_stal', 27, 7)); T('cv_tools', (10, 21)); T('L_rubble0', (5, 13), (19, 19), (24, 9), (11, 8), (3, 20)); T('L_rubble1', (3, 14), (8, 21), (26, 9), (20, 8), (23, 15)); T('L_rock0', (3, 15), (22, 5)); T('L_rock1', (24, 13),)
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
cr('grey', ('t', 10, 9), ('e', 26, 5), ('c', 4, 12), ('c', 22, 16), ('c', 11, 22), ('e', 2, 19))
L('SQUAWKABILLY_2', 15, 12, face='down', why="the canary.  Eleven years without a night off, and it only knows the one song")
L('STEELIX', 9, 16, face='right', why="as long as it's singing it's all right.  It hasn't lain down since it was an Onix"); L('GOLURK', 21, 14, face='left', why="on its feet, so as to be quick")
L('GARGANACL', 18, 19, face='up', why="sits near the door, with one foot pointing at it"); L('ONIX', 6, 13, face='right', why="up on the gallery, where you get the top notes")
L('EXCADRILL', 15, 17, face='up', why="has brought it something hot for its throat.  Honey in it"); L('DEINO', 23, 7, face='left', why="comes for the singing.  Has never seen it, and thinks it must be about the size of the Steelix")
L('LAIRON', 7, 21, 'sleeps', face='right', why="they take it in turns to sleep, one at a time, and this is its go")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
