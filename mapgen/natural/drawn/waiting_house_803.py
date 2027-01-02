"""The Waiting House (803), under the corner of Hindmoor's burying ground; the ruin by the door was the top of it.
The idea: when the ground was too hard to dig, this is where they waited for the thaw, on stone shelves, packed round with ice.  Nobody's waited here for years.  But every shelf has something on it:
a Sneasel takes what people leave on the graves up top, and this is where it puts it, one to a shelf, as if there was somebody on each.
What made the hole: the sexton built it.  It's the only square room under the moor.
Who's here: the Sneasel that minds it; the one that's just come down with something, going to the last empty shelf; and one candle, among the others, that's lit.
The things: the ice is in the ice, at the back; the candy's down between two blocks of it; the ether's been put on a shelf like everything else.
Same rock as the moor."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Waiting House"
MOVED = {(13, 9): (16, 8), (8, 8): (13, 7), (21, 9): (12, 19)}
W, H = 30, 30; P1 = K.P1
d = Canvas(W, H, '#')
d.area('.', (10, 7), (21, 7), (21, 23), (17, 23), (17, 27), (14, 27), (14, 23), (10, 23))
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 57, rock('night'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 3)
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]
put = h.put
for y in (10, 13, 16, 19): put('pf_stonebench', 10, y); put('pf_stonebench', 19, y)                       # the shelves: four a side
for x, y in ((11, 7), (14, 7), (18, 7)): put('x_boulder_ice', x, y)                                       # what's left of the ice
CANDLE = int(K.STAMPS['mn_dt_cand']['layers'][1][0][0] or K.STAMPS['mn_dt_cand']['layers'][2][0][0])
h.raws += [(2, x, y, CANDLE) for x, y in ((10, 13), (20, 10), (11, 16), (19, 13))]                        # a candle, laid on the shelf
put('nt_lily', 12, 9); put('nt_lily', 18, 12); put('tg_pink', 12, 16); put('tg_pink', 12, 13); put('tg_lime', 18, 10)                                        # and flowers, stood by it
L = h.life
L('SNEASEL', 17, 21, face='down', why='minds it, while the other one is up on the graves')
L('SNEASEL', 14, 21, 'walks', [(17, 19)], why='has just come down with something, and is taking it to the last empty shelf')
L('LITWICK', 18, 16, face='left', why='the only candle in here that is lit', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
