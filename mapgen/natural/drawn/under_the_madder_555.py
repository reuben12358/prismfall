"""Under the Madder (555): the hole between the two red beds, at the Dyers' Ford.
What it is: the other end of the madder.  It's the root that's red, not the flower, and nobody's lifted the roots of the old bed in a hundred years.  They've come down through the roof looking for water.
The big thing: the roots.  Four of them, as thick as a horse, out of the back wall and across the floor, and every one of them with its end in a pool that it's turned red.
Who's here: a Skiddo and her kid, who've found out you can eat them; you can tell by their chins.  Two Surskit on the big pool, drawing lines on it.  A Bidoof who thinks it's wood and keeps going.  A Smoliv that got soaked and is
waiting to see if it washes out.
Small places: the dry end between two of the roots, where nothing's got to yet; the two pots somebody left to fill.
What made it: the roots.  They went through it like a hand through a bag of flour.  0 the floor, 1 the roots."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Under the Madder"
MOVED = {(5, 23): (5, 11), (13, 18): (20, 25), (8, 26): (18, 9)}                 # the best ball down the far side of the first root; the candy by the pots; the moon stone in the dry end
W, H = 34, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((3, 9), (9, 9), (9, 7), (24, 7), (24, 9), (30, 9), (30, 18), (28, 18), (28, 24), (25, 26), (19, 26), (19, 31), (16, 31), (16, 26), (8, 26), (8, 23), (3, 23))
roots = (C().run('#', 4, (9, 6), (7.5, 11)) | C().run('#', 3, (7.5, 11), (8.5, 14), (10.5, 17)) | C().run('#', 4, (16, 5), (14, 10)) | C().run('#', 3, (14.5, 9), (13.5, 12), (15.5, 15)) | C().run('#', 2, (15, 15), (16, 16.4))
         | C().run('#', 5, (23.5, 5), (23.5, 11)) | C().run('#', 4, (23, 10), (21, 15)) | C().run('#', 3, (21.5, 14), (22.5, 18)) | C().run('#', 4, (34, 12), (29, 13)) | C().run('#', 2, (29, 14), (27, 17)))
floor = room | roots
d = C()
d.area('~', (7, 18), (13, 18), (13, 21), (11, 22), (7, 22)); d.area('~', (14, 16), (18, 16), (18, 20), (15, 20), (14, 19)); d.area('~', (20, 19), (24, 19), (25, 18), (28, 18), (28, 21), (27, 24), (21, 24), (20, 22))
water = (d.g == '~') & ~roots; d.g[~water] = '.'
d.area('_', (13, 21), (19, 21), (19, 31), (16, 31), (16, 25), (11, 25), (11, 23), on='.')
h = Dyed(W, H, 57, rock('brown'), "0-33| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.where(roots, 1, 0)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
S = M((28, 18), (32, 18), (32, 24), (28, 25)) | M((3, 23), (8, 23), (8, 28), (4, 28)); far[S & ~floor] = np.minimum(far[S & ~floor], 1)
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor | roots; h.wild[:] = False; h.dyed = [(roots, 'rust')]
h.dyes = {'r': ND.binary_dilation(water, np.ones((3, 3)), iterations=2)}
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- what's been left
T('pf_p_vat_r', (22, 25), (24, 25)); T('nt_rocks_s1', (4, 21), (29, 10)); T('nt_rocks_s0', (18, 7)); T('nt_rocks_s2', (13, 24), (27, 11)); T('nt_fern1', (4, 10), (28, 9), (9, 24)); P(('nt_boulder', 25, 24))
L = h.life
L('SKIDDO', 12, 15, face='left', why="has found out you can eat them.  You can tell by her chin", turns=False); L('SKIDDO', 11, 12, face='right', why="hers.  Red to the ears")
L('SURSKIT', 23, 21, 'swims', [(26, 21), (26, 19)], face='right', why='drawing a line on it'); L('SURSKIT', 22, 23, 'swims', [(26, 23)], face='right', why='drawing the other line')
L('BIDOOF', 26, 11, face='right', why='thinks this is wood, and keeps going', turns=False)
L('SMOLIV', 17, 22, face='left', why='fell in.  Is waiting to see if it washes out')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
