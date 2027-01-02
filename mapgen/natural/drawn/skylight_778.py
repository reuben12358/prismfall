"""The Skylight (778), under Hindmoor, under the south edge of the big pool.
The idea: the bed of the pool's worn thin in one place, and the day comes down through the water onto the floor of the cave.  Where it falls there's grass, and an oak.  It's the only tree on Hindmoor and the moor doesn't know.
What made the hole: the pool did, from on top.  It hasn't finished.
Who's here: a Trevenant that came down to stand by the only other tree for miles; a Misdreavus under the light, looking up (on top, the pools only show it its back); a Skuntank in the grass, because there isn't any other.
The things: the seed's under the oak; the candy's by the wall where the light just reaches; the ether's in the dark behind the boulder, and you have to go and look.
Same rock as the moor, and pale where the light's on it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Skylight"
MOVED = {(27, 8): (16, 16), (10, 10): (9, 21), (5, 11): (24, 12)}
W, H = 34, 34; P1 = K.P1
d = Canvas(W, H, '#')
d.area('.', (10, 8), (16, 6), (23, 7), (27, 11), (27, 18), (24, 23), (20, 26), (19, 27), (19, 31), (16, 31), (16, 27), (12, 25), (8, 20), (8, 12))
d.area('~', (22, 19), (25, 18), (26, 20), (24, 22), (22, 21), on='.')                                     # what comes through runs off to the low side, out of the light
d.g[15, 17] = 'T'
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Lit(W, H, 57, rock('night'), "0-33| 0", COVER, {'T': 'tr_oak'}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
Y, X = np.mgrid[0:H, 0:W]; h.lit = ((X - 17.5) ** 2 + (Y - 12.5) ** 2 <= 5.4 ** 2) & ~((X > 21) & (Y > 15))                                      # it comes down a little from the north, so the back wall has it too
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 3)
WEST = Canvas(W, H, '.').area('#', (0, 9), (9, 11), (9, 22), (13, 27), (13, 35), (0, 35)); lines[WEST] = np.where(stone <= 3, 1, np.minimum(stone - 2, 3))[WEST]      # on the west the first line stands well back: a wide ledge, and the boulder came off it
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere((stone > 0) & ~h.lit)]
put = h.put
for x, y in ((14, 12), (20, 14), (19, 10)): put('nt_sapling', x, y - 1)                                   # the oak's own, and none of them outside the light
for n, x, y in (('nt_fern0', 13, 14), ('nt_fern1', 21, 11), ('nt_fern0', 15, 9), ('nt_bush0', 20, 16), ('nt_fern1', 14, 16)): put(n, x, y)
put('nt_boulder', 9, 18)
L = h.life
L('TREVENANT', 20, 17, face='left', why='came down to stand by the only other tree for miles', turns=False)
L('MISDREAVUS', 17, 11, face='up', why='looking up at the pool from underneath.  From on top it only ever shows it its back', turns=False)
L('SKUNTANK', 15, 11, 'grazes', why="in the grass; there isn't any other")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
