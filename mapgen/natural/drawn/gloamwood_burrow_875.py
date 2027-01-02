"""The Dancing Floor (875): the burrow under the Gloamwood.
What it is: it's round because they go round.  The wood comes down here at night to dance, and a hundred years of it has worn a ring in the floor a hand deep.
The big thing: the ring.  It's worn right through on the side away from the door, and hardly at all by the door, where everybody stops to see who's come.
Who's here: a Shiinotic in the middle, which is the light they go round; two who are dancing; the music, which is a Klefki; a Morelull with the door; and a Mimikyu by the wall, that hasn't been asked.
Small places: where the cloaks go; where the band sits; the two lanterns at the way in, the same as every lit room has upstairs.
1 the floor, and the rock three lines up round it.
Art to ask for: a heap of worn-out dancing shoes, 2 by 1, for just inside the door at (21, 18)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Dancing Floor"
MOVED = {(28, 6): (30, 12), (6, 13): (9, 13), (32, 14): (25, 8)}          # the candy where the band sits; the PP Up in a cloak pocket; the spoon flung into the corner, which is what happens to spoons at dances
W, H = 38, 26
d = Canvas(W, H, '#')
d.area('.', (15, 5), (23, 5), (27, 9), (27, 15), (23, 19), (21, 19), (21, 23), (18, 23), (18, 19), (15, 19), (11, 15), (11, 9)); d.area('.', (7, 10), (11, 9), (11, 15), (8, 14)); d.area('.', (27, 9), (31, 10), (30, 14), (27, 15))
d.g[22:, :] = '#'; d.g[22, 19] = '.'
d.area('_', (16, 7), (22, 7), (25, 10), (25, 14), (22, 17), (16, 17), (13, 14), (13, 10), on='.'); d.area('.', (17.5, 10), (20.5, 10), (22, 11.5), (22, 13), (20.5, 14.5), (17.5, 14.5), (16, 13), (16, 11.5), on='_'); d.area('.', (17, 15), (22, 15), (22, 18), (17, 18), on='_')
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('moss'), "0-25| 1", COVER, {}, roads=[('patch', 'L_floorpatch_')], steps='moss', shade='n', ground=G4, ease=False)
floor = h.c != '#'
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
P = lambda *t: [h.put(*q) for q in t]
L = h.life
P(('gl_lamp', 18, 19), ('gl_lamp', 20, 19), ('mn_rail', 8, 10), ('mn_coat', 10, 10), ('mn_harp', 29, 10), ('lm_bench', 28, 13))
L('SHIINOTIC', 19, 12, 'stands', face='down', why='is the light they go round')
L('GARDEVOIR', 19, 8, 'walks', [(21, 8), (23, 9), (24, 11), (24, 13), (23, 15)], face='right', why='is dancing, this way round'); L('GALLADE', 16, 16, 'walks', [(15, 15), (14, 13), (14, 11), (15, 9)], face='left', why='is dancing, the same way round, half a ring behind')
L('KLEFKI', 28, 11, 'flies', [(28, 12), (29, 12)], face='left', why='is the music'); L('MORELULL', 22, 17, 'stands', face='left', why='has the door'); L('MIMIKYU', 12, 14, 'stands', face='right', why='has not been asked')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
