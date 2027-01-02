"""Back Shortly (719): the hole at the south end of Yesterday's Road, which is the end where it's still sixty years ago.
What it is: somebody's room.  The fire's in, the tea's made, there's a coat on the stand, and whoever it is has just this minute stepped out.  It's been just this minute for sixty years.
The big thing: the hearth, and a room set round it the way one person sets a room: one chair, one cup.
Who's here: the ones he left in.  A Snubbull in front of the fire, who was told he wouldn't be long.  The candle he reads by.  The thing on the wall where a mirror would go.
Small places: the pantry, through the gap, and what's behind the crates; the bed; the crystal that's just got started on a chair leg, because sixty years is sixty years even here.
1 the floor, and the rock three lines up round it.
Art to ask for: a made bed, 1 by 2, for (8, 11) (a green sofa stands in for it); a kettle on a hook for the hearth, 1 by 1."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Back Shortly"
MOVED = {(22, 6): (20, 10), (23, 14): (9, 13), (6, 15): (25, 17)}          # the candy he keeps by the books; the elixir by the bed, for his chest; the scarf behind the crates in the pantry, where a present gets hidden
W, H = 30, 26
d = Canvas(W, H, '#')
d.area('.', (9, 8), (20, 8), (23, 11), (23, 13), (26, 14), (26, 18), (22, 18), (19, 17), (17, 17), (17, 22), (14, 22), (14, 17), (10, 17), (7, 15), (7, 11)); d.g[22:, :] = '#'; d.g[22, 15] = '.'
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Sketch(W, H, 57, rock('night'), "0-25| 1", COVER, {}, steps='night', shade='n', ground=G4, ease=False)
floor = h.c != '#'
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
P = lambda *t: [h.put(*q) for q in t]
# ---- the hearth, his chair with its back to the door, the tea, the rug
P(('mn_fire_lit', 13, 7), ('mn_sofa_up', 13, 13), ('mn_tea', 16, 12), ('mn_clock', 11, 7), ('mn_books2', 18, 7))
for y in (10, 11, 12):
    for x in range(12, 17): h.tile('mn_rugG_' + (('n' if y == 10 else 's' if y == 12 else '') + ('w' if x == 12 else 'e' if x == 16 else '') or 'c'), (x, y))
# ---- the bed end, the coat by the door, the pantry
P(('mn_sofaG', 8, 12), ('mn_sideboard', 8, 11), ('mn_coat', 13, 15), ('sh_crates', 24, 14), ('hb_keg', 23, 14), ('hb_barrel', 23, 15))
# ---- and what sixty years has got round to
h.tile('cr_clear_c', (15, 14), (9, 9), (20, 15))
L = h.life
L('SNUBBULL', 14, 9, 'sleeps', why='in front of the fire.  He said he would not be long')
L('LITWICK', 17, 12, 'stands', face='left', why='is the candle he reads by, and has kept itself in')
L('BRONZOR', 21, 10, 'stands', face='left', why='hangs where a mirror would go, and does for one')
L('MISDREAVUS', 10, 15, 'flies', [(12, 16), (9, 16)], face='right', why='is the draught that comes under the door')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
