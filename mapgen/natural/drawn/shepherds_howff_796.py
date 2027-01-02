"""The Shepherd's Howff (796), under Hindmoor, in the bank by the fold.
The idea: it isn't a cave.  The shepherd dug it, to have somewhere on a bald moor to sit out the weather, and he still does.  One room, a fire in the middle, and everything he owns that isn't a sheep.
What made the hole: a man with a spade, one winter.
Who's here: the old dog, who has the fire now that the young one has the moor; the weak lamb, which is being brought up by hand, and by the dog; and a Linoone in the meal again.
The things: the tag's at the foot of the fleece cross by the door, with the other charms (he's not a fool; he knows what moor it is); the ether's by his box; the candy's behind the hay, where the lamb sleeps.
He keeps the count of the flock on the back wall.  Same rock as the moor."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Shepherd's Howff"
MOVED = {(11, 10): (17, 18), (8, 13): (10, 16), (4, 11): (21, 10)}
W, H = 30, 26; P1 = K.P1
d = Canvas(W, H, '#')
d.area('.', (9, 9), (12, 8), (20, 8), (22, 10), (22, 17), (20, 19), (17, 19), (17, 23), (14, 23), (14, 19), (10, 19), (8, 16), (8, 11))
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 57, rock('night'), "0-25| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 2)                                       # he didn't dig it any higher than he stands
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]
put = h.put
put('sh_campfire', 12, 12)                                                                                # the fire, and four seats; he's only ever needed the one
put('wr_tally', 14, 8); put('pf_fleececross', 17, 15); put('pf_bellpost', 13, 16)                         # the count; the charms; the bell they come in to
put('pf_hayrick', 19, 9); put('pf_logbench', 9, 12); put('mn_trunk_open', 9, 15); put('wr_sacks', 10, 10); put('wr_sacks', 11, 9)
L = h.life
L('MIGHTYENA', 14, 14, 'sleeps', why='the old dog.  The young one has the moor now; this one has the fire')
L('WOOLOO', 15, 15, face='up', why='the weak lamb; brought up by hand, and by the dog')
L('LINOONE_1', 12, 10, 'bolts', why='in the meal again')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
