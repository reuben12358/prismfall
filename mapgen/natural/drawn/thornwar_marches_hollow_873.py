"""Halfway (873): the hole in the hill on the Thornwar Marches.
What it is: each line dug a tunnel to get under the other one's stakes.  They dug straight, they dug for a year, and they missed each other by the width of a door.  Then somebody heard somebody.
The big thing: two dead-straight tunnels side by side.  Each of them goes on well past the other, which is how far they'd have gone.  Between them, the hole where the wall was knocked through from both sides at once.
What happened since: nothing.  Nobody told the officers.  There's a keg with a chair either side of it.
Who's here: the two that did the digging, asleep back to back; whoever keeps the pot warm; and a Noibat in the far end, since the roof came down up there.
Small places: the rails and the cart, which is how one side did it; the sacks and the ladder, which is how the other did; the spoil, and what's in it.
1 the floor, and the hill three lines up round it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Halfway"
MOVED = {(8, 8): (19, 5), (12, 10): (14, 20), (22, 11): (11, 14)}          # the candy under the fall; the PP Up by the cart; the soft sand in the spoil, which is soft sand
W, H = 30, 30
d = Canvas(W, H, '#')
d.g[8:26, 14:17] = '.'; d.g[4:21, 18:21] = '.'                                                        # theirs, and theirs
d.g[12:17, 17] = '.'; d.area('.', (16, 11), (19, 11), (19, 17), (16, 17)); d.area('.', (10, 13), (14, 12), (14, 16), (11, 16))      # where they met, and where the spoil went
d.g[26:, :] = '#'; d.g[26, 15] = '.'
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('brown'), "0-29| 1", COVER, {}, steps='brown', shade='n', ground=G4, ease=False)
floor = h.c != '#'
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
P = lambda *t: [h.put(*q) for q in t]
L = h.life
P(('nt_boulder', 18, 3), ('cv_cart', 15, 19), ('cv_lamp_on', 18, 7), ('cv_ladder', 20, 5), ('wr_sacks', 20, 9), ('wr_sacks', 20, 10)); h.tile('cv_rail_v', (15, 18), (15, 20), (15, 21), (15, 22), (15, 23))
P(('hb_keg', 17, 14), ('mn_chair_right', 16, 14), ('mn_chair_left', 18, 14), ('wr_firering', 19, 19), ('wr_tripod', 20, 18), ('cv_tools', 14, 8), ('cv_tools', 20, 20))
L('GABITE', 15, 10, 'sleeps', why='dug one of them'); L('FRAXURE', 16, 10, 'sleeps', why='dug the other.  They sleep back to back')
L('SIZZLIPEDE', 19, 20, 'stands', face='up', why='keeps the pot warm'); L('NOIBAT', 19, 7, 'flies', [(19, 9), (18, 6)], face='down', why='has had the far end since the roof came down')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
