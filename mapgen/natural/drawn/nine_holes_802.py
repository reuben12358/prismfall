"""Nine Holes (802): the mouth in the corner at the bottom of the shore, in the Darkglass Mine.
What it is: a Dugtrio lives here with the family.  Nine holes, three by three, so that everybody's got somewhere to look out of and there are some over.
What's happened since: four years ago a Tinkaton came through with a hammer, and a Diglett put its head up to see who it was, and she took a swing at it.  And it put its head up out of a different one.
The big thing: that.  She's still at it.  She's never hit one.
Who's here: her.  Five of them, and no two up in the same place twice.  Their mother and father and uncle, who aren't worried.  And a crowd: a Krookodile with his mind made up, a Golurk who can't look, a Sandile on the end of the bench
who cheers whoever's just missed, and a Pawniard who keeps the score, which is easy.
0 the holes, 1 the stand.
Where things are: the candy's on the bench, for the half; the ether's behind the board; the seed's down by the back row, where she put it down to spit on her hands."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Nine Holes"
W, H = 34, 30; P1 = K.P1
MOVED = {(5, 11): (4, 14), (10, 10): (30, 8), (8, 14): (20, 7)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
room = A((2, 10), (7, 10), (7, 8), (10, 6), (13, 6), (14, 4), (23, 4), (25, 6), (31, 6), (32, 9), (32, 15), (29, 16), (29, 20), (24, 21), (22, 23), (19, 23), (19, 27), (16, 27), (16, 23), (11, 23), (8, 21), (4, 21), (2, 19))
d.g[room] = '.'; floor = d.g == '.'
HOLES = ((12, 9), (17, 9), (22, 9), (12, 13), (17, 13), (22, 13), (12, 17), (17, 17), (22, 17))
spoil = np.zeros((H, W), bool)
for x, y in HOLES: spoil[y - 1:y + 2, x - 1:x + 2] = True
h = Sketch(W, H, 57, rock('rust'), "0-29| 0", d.text(), {}, steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
low = np.zeros((H, W), int); low[A((0, 0), (8, 0), (8, 16), (0, 16))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(4, 15, 2, 1, 'rust')
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 26, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
sh = shapes(spoil); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(spoil)] + [(2, x, y, P1('cv_hole')) for x, y in HOLES]
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- where she's hit the floor instead
T('L_rubble0', (14, 13), (15, 10), (20, 16), (19, 9), (24, 14), (14, 18)); T('L_rubble1', (19, 12), (20, 18), (15, 16), (24, 10), (10, 11), (19, 6)); T('L_rock0', (20, 14), (9, 15)); T('L_rock1', (15, 12),)
# ---- the score, the bench, and the end of the rope
P(('wr_tally', 27, 9), ('pf_logbench', 3, 11), ('pf_logbench', 5, 13), ('pf_logbench', 3, 13), ('cv_lamp_on', 9, 7), ('cv_lamp_on', 25, 6), ('cv_lamp_off', 29, 18), ('L_stal', 31, 7), ('hb_keg', 2, 12)); T('cv_tools', (21, 21)); T('hb_rope', (30, 11)); T('wr_sacks', (5, 11)); P(('hb_barrel2', 30, 13),)
cr('grey', ('t', 8, 9), ('c', 31, 10), ('e', 3, 19), ('c', 27, 19), ('c', 12, 22), ('t', 24, 5), ('e', 14, 5))
L('TINKATON', 19, 13, face='left', turns=False, why="four years.  She's nearly had that one")
L('DIGLETT', 22, 13, face='left', why="is right behind her"); L('DIGLETT', 17, 9, 'flies', [(22, 9), (22, 17), (17, 17), (12, 17), (12, 9)], face='down', why="goes round them all, in order.  She hasn't spotted that there's an order"); L('DIGLETT', 12, 13, face='right', why="yawning")
L('DIGLETT', 17, 17, 'flies', [(12, 13), (17, 9), (22, 13)], face='up', why="goes corner to corner, for a change"); L('DIGLETT', 12, 9, face='right', why="only two days old.  Its first go")
L('DUGTRIO', 9, 19, face='right', why="mother, father and uncle.  Aren't worried")
L('PAWNIARD', 27, 12, face='left', why="keeps the score.  It's nil"); L('KROOKODILE', 4, 11, 'flies', [(4, 11)], face='right', why="has a good feeling about today.  He's had one every day for four years")
L('SANDILE', 6, 13, 'flies', [(6, 13)], face='right', why="cheers every time she misses, which is every time"); L('GOLURK', 25, 18, face='up', turns=False, why="can't look")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
