"""The Crease (729): the hole at the fold of Yesterday's Road.
What it is: fold a road in half and there's a crease.  Sixty years of whatever anybody lost on it have slid down into this, the way things go down the back of a chair.
The big thing: the crease itself, a crooked slot the length of the map, and three heaps in it: the small things at the shallow end, the big ones where it's deepest, and the ones that were looked for longest at the far end.
Who's here: a Sigilyph, that walks it as if it were still a road; a Haunter, trying the coat on; a Magneton with every buckle, coin and key in the place stuck to it; a Klefki, which has found its own keys here twice.
Small places: the wagon, whole, that somebody must have missed; the signpost, which got lost as well; the harp.
1 the floor, and the rock three lines up round it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Crease"
MOVED = {(31, 6): (33, 15), (6, 6): (5, 11), (32, 19): (22, 14)}          # the candy with the things that were looked for; the elixir with the small things; the dawn stone down between the wagon and the post
W, H = 38, 34
d = Canvas(W, H, '#')
d.area('.', (3, 9), (9, 8), (15, 10), (20, 12), (25, 12), (30, 13), (35, 12), (36, 16), (31, 18), (26, 18), (23, 21), (21, 22), (18, 22), (16, 20), (13, 16), (8, 14), (3, 13)); d.g[22:30, 18:21] = '.'; d.g[30:, :] = '#'; d.g[30, 19] = '.'
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('night'), "0-33| 1", COVER, {}, steps='night', shade='n', ground=G4, ease=False)
floor = h.c != '#'
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
P = lambda *t: [h.put(*q) for q in t]
L = h.life
# ---- the small things
P(('mn_umbrella', 5, 10), ('mn_globe', 6, 12), ('mn_rocking', 8, 11), ('mn_chair_down', 7, 10))
# ---- the big ones, where it's deepest
P(('pf_wagon', 19, 14), ('mn_trunk_open', 22, 16), ('mn_clock', 17, 13), ('pf_signpost', 23, 13), ('gl_lamp', 18, 16), ('sh_crates', 24, 14), ('hb_keg', 21, 17))
# ---- the ones that were looked for
P(('mn_harp', 32, 13), ('mn_mirror', 34, 13), ('mn_coat', 30, 14))
L('SIGILYPH', 10, 11, 'walks', [(12, 12), (14, 13), (15, 14)], face='right', why='walks the crease up and down as if it were still a road')
L('HAUNTER', 29, 15, 'stands', face='right', why='is trying the coat on'); L('MAGNETON', 17, 18, 'stands', face='up', why='has every buckle, coin and key in the place stuck to it'); L('KLEFKI', 27, 15, 'flies', [(28, 16), (26, 16)], face='left', why='has found its own keys here twice')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
