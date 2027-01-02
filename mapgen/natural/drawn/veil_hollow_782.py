"""Veil Hollow (782), under Hindmoor, by the shut staithe.  It keeps its name: the stone inside says it.
The idea: there's one vein of pale crystal in the bedrock, and the cave is the crack that follows it from one end to the other.  When a storm crosses the moor the vein hums.  It's humming.
What made the hole: the vein did.  The rock's split along it, the way a loaf splits along the crust.
Who's here: a Gourgeist that hums with it (the one up in the long grass has the same tune); two Drifblim that have come in out of the wind, which is how you know what the weather's doing up there; and a Honchkrow
at the quiet end, that comes down before every storm to hear it start.
The things: the herb's at the far top end, as deep in as there is; the ether's at the other end, behind the bird; the candy's halfway along, out of the way on the off side.
Same rock as the moor."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Veil Hollow"
MOVED = {(26, 10): (29, 6), (8, 10): (5, 18), (19, 6): (23, 11)}
W, H = 34, 26; P1 = K.P1
d = Canvas(W, H, '#')
d.area('.', (4, 15), (8, 13), (14, 13), (18, 10), (22, 6), (27, 3), (31, 4), (31, 8), (27, 10), (23, 13), (20, 17), (19, 19), (19, 23), (16, 23), (16, 21), (12, 20), (7, 21), (4, 19))
COVER = d.text()
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Dyed(W, H, 57, rock('night'), "0-25| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
rock_ = d.g == '#'; stone = far(rock_); lines = np.minimum(stone, 3)
OFF = Canvas(W, H, '.').area('#', (20, 17), (23, 13), (27, 10), (31, 8), (35, 8), (35, 27), (19, 27)); lines[OFF] = np.where(stone <= 2, 1, np.minimum(stone - 1, 3))[OFF]      # the off side's come away in a ledge; the vein side is sheer
h.ht[:] = 0; h.ht[rock_] = lines[rock_]; h.settle(); h.wild[:] = False; h.ridges = True
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (stone[y, x] - 2) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(stone > 0)]
put = h.put
# ================ the vein, a square at a time: b goes up to the right, a down to the right, c is the hooked one
A, B, C = 'fw_crack1', 'fw_crack0', 'fw_crack2'
for t, x, y in ((B, 6, 17), (C, 7, 16), (B, 8, 16), (B, 9, 15), (A, 11, 15), (B, 12, 15), (C, 13, 16), (B, 14, 15), (B, 15, 14), (B, 16, 13), (C, 17, 13), (B, 18, 12), (B, 19, 11), (B, 20, 10), (A, 21, 9), (B, 22, 9),
                (B, 23, 8), (B, 24, 7), (C, 25, 6), (B, 26, 6), (B, 27, 5), (A, 28, 5)): h.raws.append((2, x, y, P1(t)))
# ================ and where it's come up out of the floor
for n, x, y in (('cr_clear_c', 7, 15), ('cr_clear_t', 8, 13), ('cr_clear_c', 12, 14), ('cr_clear_t', 13, 13), ('cr_clear_c', 14, 14), ('cr_clear_c', 19, 10), ('cr_clear_t', 20, 8), ('cr_clear_e', 21, 7),
                ('cr_clear_c', 25, 5), ('cr_clear_t', 26, 3), ('cr_clear_c', 27, 4), ('cr_clear_e', 29, 3), ('cr_clear_c', 30, 5)): put(n, x, y)
L = h.life
L('GOURGEIST', 14, 17, face='up', why='hums with it.  The one up in the long grass has the same tune', turns=False)
L('DRIFBLIM', 26, 7, 'flies', [(22, 10), (24, 11), (28, 7)], why="came in out of the wind.  If they're in, it's blowing up there"); L('DRIFBLIM', 23, 9, 'flies', [(27, 6), (29, 7), (25, 10)], why='came in with the other')
L('HONCHKROW', 7, 18, face='right', why='comes down before every storm, to hear it start', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
