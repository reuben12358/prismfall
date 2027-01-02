"""The Lick (677), in the bank of the Royal Chase.

What it is: tongues made this.  There's one pale seam in the bank, and for three hundred years every deer in the park has come and licked it, and the hole goes exactly as far as the seam does.
The big thing: the seam.  It comes in white on your left hand by the door, bends away north and east, and the gallery bends with it.  It's as wide as the deer needed and as high as they could reach.
Since: a Lickitung has found it, and has got further in than any deer.
Who's here: the Briar-Horn, who has the best face of the seam and doesn't share; two Stantler at the wall; a Skiddo that can't reach and has a lump of its own; the Lickitung, at the far end.
Where things are: the coat of metal where the lick turned up something that isn't salt; the scale trodden into the floor where the herd stands; the candy behind the lump, where the Skiddo would have eaten it if it could.
Heights: 0 the floor; the bank stands three lines over it at the back."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Lick"
MOVED = {(8, 8): (12, 19), (12, 10): (21, 15), (16, 12): (8, 8), (27, 17): (23, 12)}
W, H = 34, 30; P1 = K.P1
d = Canvas(W, H, 'X'); P = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the gallery, along the seam: in at the door, north, then over to the east where the herd stands, and on north-west to where only a tongue goes
d.run('.', 3, (17.5, 27), (17.5, 22), (14, 19), (13, 16)); d.area('.', (12, 15), (17, 13), (23, 10), (27, 11), (29, 14), (29, 17), (25, 18), (19, 18), (14, 19), (11, 18))
d.run('.', 3, (14, 15), (12, 12), (9, 10)); d.run('.', 2, (9, 10), (7, 9), (7, 7))
COVER = d.text()
h = Dyed(W, H, 57, rock('moss'), "0-29| 0", COVER, {}, steps='moss', shade='e', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]])
g = d.g != 'X'
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny = np.clip(near[0][1:-1, 1:-1] - 1, 0, H - 1); Y = np.mgrid[0:H, 0:W][0]
cap = np.where(ny > Y, 3, np.where(ny < Y, 1, 2)); h.ht = np.where(g, 0, np.minimum(far, cap)); h.settle(); h.rocky |= ~g; h.ridges = True
# ---- the seam: pale where the moss has been licked off it.  Always the wall on the north and west of you
X = np.mgrid[0:H, 0:W][1]; nx = np.clip(near[1][1:-1, 1:-1] - 1, 0, W - 1)
seam = ~g & (far <= cap) & ((ny > Y) & (Y < 15) | (nx > X) & (X < 17) & (Y > 8))
h.dyed = [(seam, 'chalk')]
lit = g | (far <= cap); gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
# ---- lumps of it, licked round
for n, x, y in (('ck_rock_big', 20, 10), ('ck_boulder', 12, 17), ('ck_boulder', 25, 12), ('nt_log', 19, 24)): h.put(n, x, y)
for n, x, y in (('nt_rocks_s0', 16, 20), ('nt_rocks_s1', 10, 11), ('nt_fern0', 16, 26), ('nt_fern1', 19, 26), ('nt_fern0', 16, 23), ('nt_bush0', 19, 22)): h.tile(n, (x, y))
L = h.life
L('STANTLER', 17, 14, face='up', turns=False, why='at the wall, as its mother was'); L('STANTLER', 19, 13, face='up', turns=False, why='next to it, a bit further along every year')
L('SKIDDO', 14, 18, face='left', why='cannot reach the seam, and has a lump of its own'); L('LICKITUNG', 7, 8, face='up', turns=False, why='has got further in than any deer, and the hole is its shape from here on')
L('SAWSBUCK', 24, 16, 'walks', [(20, 16)], why='waits its turn, up and down, since the Gogoat will not move')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
