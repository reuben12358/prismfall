"""Breakfast for One (812): the mouth at the foot of the red hall, in the Undersands at Duneholt.
What it is: the kitchen.  The people who buried him cut it, next door to where they'd put him, in case he ever woke up.
What's happened since: nothing, for three thousand years.  Then on Tuesday he sat up.  Nobody knows a thing about him, except that he'll be hungry.
The big thing: a breakfast.  Cloth, plate, two fried eggs as big as cottages, toast in a rack, sausages, and a mug you could fall in.
Who's here: a Marowak, who did all of it, and is pleased with the eggs.  A Garganacl, who's the salt.  Two Carbink, who are the sugar.  A Golurk, who was going to carry it in, and has found something to look at on the wall.  A Krookodile who says
there was only ever the one sausage.  A Flygon who says it's going cold.  They've drawn lots for who knocks, and it's the Sandygast, and it's standing in front of the door.
The door goes through to him.  It's shut.  They'd all like it to stay shut.
0 all of it.
Where things are: the candy's by the toast, for after; the elixir's by the range, for the cook; the sand's what's been coming off the Sandygast while it thinks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Breakfast for One"
W, H = 30, 30; P1 = K.P1
MOVED = {(23, 11): (26, 16), (11, 10): (8, 7), (21, 15): (18, 5)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((4, 6), (12, 6), (13, 4), (19, 4), (20, 6), (26, 6), (28, 8), (28, 20), (26, 23), (20, 24), (17, 25), (17, 27), (14, 27), (14, 25), (11, 24), (5, 23), (3, 20), (2, 16), (2, 9))
d.g[room] = '.'; floor = d.g == '.'
# ---- the plate
d.area('_', (8, 9), (17, 9), (20, 11), (20, 18), (17, 21), (8, 21), (5, 18), (5, 11), on='.')
# ---- two eggs, run together in the pan: the white, and the yolks.  Two sausages.  There used to be three
white = A((8, 11), (11, 10), (13, 11), (16, 10), (18, 11), (19, 13), (18, 16), (14, 17), (12, 16), (9, 17), (6, 15), (6, 12)); yolk = A((8, 12), (11, 12), (11, 15), (8, 15)) | A((14, 12), (17, 12), (17, 15), (14, 15))
links = A((7, 18), (12, 18), (12, 20), (7, 20))
class Laid(Dyed):
    """lumps of one thing lying on another: eggs on a plate.  Each keeps its own edge, and the plate goes on underneath"""
    lumps = cloth = ()
    def late(self, L):
        for x, y, t in self.cloth: L[0, y, x] = t
        for m, kind in self.lumps:
            keep = self.ht, self.bad; self.ht = m.astype(int); R = self.roles(); self.ht, self.bad = keep; F = rock(kind)['rock']
            for y, x in np.argwhere(m): L[0, y, x], L[1, y, x], L[2, y, x] = L[1, y, x] or L[0, y, x], F[R.get((int(x), int(y)), 'c')], 505
        for y, x in np.argwhere(solid & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        super().late(L)
h = Laid(W, H, 57, rock('rust'), "0-29| 0", d.text(), {}, roads=[('street', 'pale')], steps='rust', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
solid = ~floor; far = ND.distance_transform_cdt(np.pad(solid, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(solid, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = solid
h.lumps = [(white, 'chalk'), (yolk, 'sand'), (links, 'rust')]
h.raws += [(1, 14 + i, 26, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the cloth it's all laid on, with the lace out
X0, X1, Y0, Y1 = 4, 26, 8, 21
h.cloth = [(x, y, P1('mn_rugG_' + (('n' if y == Y0 else 's' if y == Y1 else '') + ('w' if x == X0 else 'e' if x == X1 else '') or 'c'))) for y in range(Y0, Y1 + 1) for x in range(X0, X1 + 1)]
# ---- toast: two slices, one on the other, and the butter
toast = A((20, 16), (23, 16), (23, 19), (20, 19)), A((23, 17), (26, 17), (26, 20), (23, 20))
h.cloth += [(x, y, P1('wf_e00')) for x, y in ((21, 10), (22, 10), (23, 10), (24, 10), (25, 10), (22, 11), (23, 11), (24, 11))]                                     # and the tea
for m in toast: q = shapes(m); h.raws += [(1, int(x), int(y), P1('S_floorpatch_%02d' % q[y, x])) for y, x in np.argwhere(m)]
T('mn_hatboxes', (24, 18))
# ---- a mug you could fall in, and the toast in its rack
P(('stw_bastion_back', 21, 9), ('stw_bastion', 21, 10))
# ---- the range, and what the cook's had off the shelves
P(('mn_fire_lit', 5, 4), ('hb_barrel', 9, 5), ('fw_wood', 10, 6), ('mn_plinth', 20, 6)); T('wr_sacks', (4, 6)); T('mn_plinth', (21, 6), (22, 6))
# ---- the door through to him
P(('stt_gate_door', 14, 1))
L('MAROWAK', 12, 8, face='down', why="did all of it.  Is very pleased with the eggs")

h.bit('stw_wall_m', 0, 0, (23, 9))
L('GARGANACL', 21, 20, face='left', why="the salt")
L('SANDYGAST', 15, 5, face='up', why="drew the short straw.  Has been about to knock since Tuesday")
L('KROOKODILE', 15, 22, face='left', why="says there was only ever the one sausage")
L('CARBINK', 20, 14, 'flies', [(20, 14)], face='right', why="sugar"); L('CARBINK', 20, 13, 'flies', [(20, 12)], face='right', why="the other sugar.  They've been told he might take two")
L('GOLURK', 25, 6, face='up', turns=False, why="was going to carry it in.  Has found something very interesting on this bit of wall")
L('FLYGON', 8, 22, face='right', why="says it's going cold")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
