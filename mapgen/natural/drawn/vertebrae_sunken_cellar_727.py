"""The Hollow Bone (727): the hole in the side of the Vertebrae, low down.
What it is: the drums are a backbone, and a backbone has a hole down the middle of it, where the cord went.  This is the hole.  It's as round as if it had been turned, it's full to the brim, and nobody's found the bottom.
The big thing: the round room with the round water in it.
What happened since: the company's ninth drill came through the wall from the east, found somebody had made a better hole already, and stopped.  Its cutting is still there, with the rails in, and so is the machine.
Who's here: an Excadrill that came down the cutting after the machine died, and has been looking at the hole ever since; the Aron, who are eating the railway; a Gligar that drinks here because nothing moves.
Small places: the cutting; the end of it, past the cart.
1 the floor, and the bone three lines up round it.
Art to ask for: a drill head, 2 by 2, jammed in the rock at (23, 8) (a winding wheel stands in for it)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Hollow Bone"
MOVED = {(7, 7): (9, 10), (24, 18): (21, 18), (5, 16): (27, 9)}          # the candy on the west rim; the elixir where the drillers sat; the leaf stone at the very end of the cutting, behind the cart
W, H = 30, 30
d = Canvas(W, H, '#')
d.area('.', (11, 6), (19, 6), (23, 9), (25, 13), (24, 17), (21, 21), (17, 23), (13, 23), (9, 21), (6, 17), (5, 13), (7, 9)); d.g[23:26, 14:17] = '.'; d.g[26:, :] = '#'; d.g[26, 15] = '.'
d.g[9:11, 23:28] = '.'                                                                                 # the cutting: dead straight, because a machine made it
d.area('~', (13, 10), (17, 10), (20, 13), (20, 16), (17, 19), (13, 19), (10, 16), (10, 13))
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(W, H, 57, rock('bone'), "0-29| 1", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='bone', shade='e', ground=G4, ease=False)
floor = h.c != '#'
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
P = lambda *t: [h.put(*q) for q in t]
L = h.life
P(('cv_pump', 23, 8), ('cv_cart', 26, 9), ('cv_tools', 25, 9), ('cv_lamp_off', 21, 17)); h.tile('cv_rail_h', (22, 10), (23, 10), (24, 10), (25, 10), (26, 10), (27, 10))
L('EXCADRILL', 21, 12, 'stands', face='left', why='came down the cutting after the machine died.  It has been looking at a hole it did not make ever since')
L('ARON', 21, 9, 'stands', face='right', why='is eating the railway, from this end'); L('ARON', 18, 7, 'stands', face='right', why='has a length of rail to itself')
L('GLIGAR', 8, 14, 'stands', face='right', why='drinks here, because nothing in it moves')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
