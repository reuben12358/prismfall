"""Under the Planks (814), under Hindmoor's causeway; you go down by the side of it.
The idea: the causeway's on piles, and this is where the piles go: down through a cave full of black water, two rows of them, away into the dark.  You walk the silt between.
What made the hole: the pool was always this deep.  They only found out when they came to build across it.
Who's here: three Drifblim, each tied to a pile by its own strings for the night, like boats; and a Mandibuzz on the bar under the gap in the planks, which has built its nest out of what people drop.
The things: the stone came down through the gap, and it's on the bar under it; the ether's at the end of the spit by the bridge-mender's boat; the candy's out on the other spit, behind a pile.
Same rock as the moor."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Under the Planks"
MOVED = {(17, 13): (16, 9), (15, 9): (9, 14), (21, 11): (22, 17)}
W, H = 30, 30; P1 = K.P1
d = Canvas(W, H, '#')
d.area('~', (7, 7), (12, 5), (20, 5), (25, 8), (26, 14), (24, 21), (19, 24), (17, 24), (17, 27), (14, 27), (14, 24), (10, 23), (6, 18), (5, 12))
d.area('.', (14, 27), (14, 22), (15, 19), (15, 16), (13, 15), (13, 11), (14, 10), (14, 8), (16, 7), (18, 8), (18, 11), (16, 12), (16, 14), (18, 15), (18, 19), (17, 22), (17, 27), on='~')
d.area('.', (18, 16), (21, 15), (23, 16), (23, 18), (20, 18), (18, 18), on='~'); d.area('.', (13, 12), (11, 12), (9, 13), (9, 15), (11, 16), (13, 15), on='~')
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 57, rock('night'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 3)
NORTH = Canvas(W, H, '.').area('#', (0, 0), (31, 0), (31, 9), (25, 8), (20, 5), (12, 5), (7, 7), (0, 11)); lines[NORTH] = np.where(stone <= 2, 1, np.minimum(stone - 1, 3))[NORTH]      # at the far end the first line stands back, and the water goes in under it
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]
put = h.put
for x in (12, 19):
    for y in (8, 11, 14, 17, 20): put('cv_post', x, y - 1)                                                # the piles, two rows, the way the causeway runs
put('hb_boat2', 6, 13); put('cv_nest', 17, 8); put('nt_reed0', 11, 17); put('nt_reed0', 19, 12); put('nt_reed0', 13, 20)
L = h.life
L('DRIFBLIM', 11, 11, 'flies', [(13, 10), (12, 12)], why='tied to the pile by its own strings for the night, and going round with the draught')
L('DRIFBLIM', 20, 14, 'flies', [(18, 13), (19, 15)], why='tied up to the next one'); L('DRIFBLIM', 11, 20, 'flies', [(13, 19), (12, 21)], why='tied up to the last')
L('MANDIBUZZ', 17, 10, face='left', why='has the bar under the gap; the nest is made of what people drop', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
