"""The Stone's Foot (774), under Hindmoor, by the pool on the north moor.
The idea: up on the moor there's a stone as tall as a man by every pool.  This is the other end of one.  It goes on down, it's as big as a barn down here, and the cave is only the gap round it.
What made the hole: the water off the pool, going down the side of the stone for as long as the stone's stood there.
Who's here: a Liepard that goes round it, a Thievul that wants what's stuck to it, and something that was the stone's shadow.
The things: the magnet's on the stone, because that's what the stone is; the ether's round the back, where nobody goes; the candy's by the drip.
Same rock as the moor.  The stone's its own: paler, like the ones up top."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Stone's Foot"
MOVED = {(24, 11): (23, 14), (21, 8): (17, 7), (28, 9): (11, 17)}
W, H = 34, 30; P1 = K.P1
d = Canvas(W, H, '#')
d.area('.', (8, 9), (13, 6), (21, 5), (26, 8), (27, 13), (25, 19), (21, 22), (19, 23), (19, 27), (16, 27), (16, 23), (12, 21), (7, 16))
STONE = d.area('#', (15, 10), (20, 9), (22, 11), (22, 16), (20, 18), (16, 18), (14, 15))
d.area('~', (8, 10), (12, 10), (12, 12), (11, 14), (10, 18), (8, 18), on='.')
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 57, rock('night'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 3)
EAST = Canvas(W, H, '.').area('#', (24, 0), (35, 0), (35, 31), (22, 31), (22, 21), (27, 12)); lines[EAST] = np.where(stone <= 2, 1, np.minimum(stone - 1, 3))[EAST]          # on the east the first line stands back, and there's a ledge
lines[STONE] = np.minimum(stone, 2)[STONE]                                                                                                                 # the stone: two lines, and then it's gone up into the dark
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True; h.dyed = [(STONE, 'grey')]
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]
put = h.put
for n, x, y in (('cr_purple_t', 25, 8), ('cr_purple_c', 24, 9), ('cr_purple_c', 26, 10), ('cr_purple_c', 13, 20), ('cr_purple_t', 14, 20)): put(n, x, y)               # the moor's own crystal, in the two corners the drip doesn't reach
put('nt_pebbles', 11, 19)
L = h.life
L('LIEPARD', 20, 20, 'walks', [(24, 12), (20, 7), (13, 9), (13, 18)], why='goes round it, and rubs along it every time, as it would a table leg')
L('THIEVUL', 24, 15, face='left', why="can't get the magnet off the stone.  It has tried")
L('ZOROARK', 12, 8, 'bolts', why="was the stone's shadow until you came round the corner")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
