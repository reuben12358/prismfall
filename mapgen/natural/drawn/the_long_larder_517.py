"""The Long Larder (517): the hole at the end of the quinces in Hale's orchard.
What it is: everything the Hales grow, in the order they grow it.  One Skwovet has dug himself a passage under the hill with a cupboard off it for every row: plums nearest the door, then medlars, then quinces.  He's
filled them one windfall at a time.
The big thing: you walk past it all, one full cupboard after another, before you ever see whose it is.
Who's here: him, in front of the nuts at the far end.  Two neighbours on their way up to pay what they owe, one thing each.  A Smoliv in with the quinces that got put away by mistake in the autumn and has been too polite
to say.  A young one digging the next cupboard: there's always a next cupboard.
What's in it that isn't fruit: two Hale crates and a keg, gone from the cider house; fence posts, holding the roof up.
It's dug in the soil, above the chalk, so it's brown.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Long Larder"
MOVED = {(12, 9): (18, 7), (24, 8): (10, 6), (25, 15): (24, 16), (19, 9): (7, 13)}      # him, in front of the nuts; the best ball where the digging is; the potion in with the quinces; the fang at the back of the crates, where he can't think what it's for
WAIVE = {(12, 8)}                                                                       # where he used to hop back to; the square above his new place is open
W, H = 34, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
way = C().run('#', 4, (18, 31), (18, 23), (16, 19), (16, 12), (18, 7)); way[31:] = False; way[28:31, 16] = True; way[27:31, 19] = False
plums = M((18, 22), (24, 22), (26, 24), (26, 26), (24, 27), (18, 27))
medlars = M((16, 19), (9, 19), (7, 20), (7, 23), (10, 24), (16, 24))
quinces = M((16, 14), (25, 14), (26, 15), (26, 18), (24, 19), (17, 19))
stores = M((15, 12), (8, 12), (6, 13), (6, 15), (8, 16), (15, 16))
end = M((13, 5), (15, 4), (22, 4), (24, 6), (24, 8), (21, 10), (14, 10), (13, 8))
stub = M((9, 6), (14, 6), (14, 8), (9, 8))
floor = way | plums | medlars | quinces | stores | end | stub
d = C(); d.run('_', 2, (18, 31), (18, 24), (16, 19), (16, 12), (18, 8), on='.'); d.g[~floor] = '.'
h = Dyed(W, H, 57, rock('brown'), "0-33| 3", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((19, 8), (28, 9), (28, 13), (19, 13)) | M((3, 16), (12, 16), (12, 19), (3, 19)); S2 = M((7, 24), (14, 26), (14, 30), (5, 28))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- plums
T('S_rock0', (21, 23), (23, 23), (22, 24), (24, 24), (23, 25), (25, 25), (21, 25), (22, 26), (24, 26)); T('S_rock1', (22, 23), (23, 24), (24, 25), (22, 25), (23, 26))
# ---- medlars
T('E_rock0', (8, 20), (10, 20), (9, 21), (7, 21), (8, 22), (10, 22), (11, 21)); T('E_rock1', (9, 20), (8, 21), (10, 21), (9, 22), (9, 23), (10, 23))
# ---- quinces
T('nt_stone_gl', (21, 15), (23, 15), (25, 16), (22, 17), (24, 18)); T('nt_stone_gl2', (22, 15), (24, 15), (23, 17), (25, 17), (22, 16), (23, 18))
# ---- what the Hales are missing
P(('sh_crates', 9, 12), ('hb_boxes', 12, 12), ('hb_barrel', 11, 12)); T('hb_keg', (11, 14)); T('wr_sacks', (12, 14))
# ---- the nuts, up the back wall, and the one cupboard that isn't dug yet
T('E_rock0', (16, 4), (18, 4), (20, 4), (22, 5), (15, 5), (20, 5), (22, 7), (21, 6), (16, 5)); T('E_rock1', (17, 4), (19, 4), (21, 4), (21, 5), (22, 6), (19, 5), (17, 5), (15, 4), (23, 6))
T('nt_rocks_s0', (9, 6)); T('nt_rocks_s2', (12, 7)); T('nt_rocks_s1', (13, 6))
# ---- fence posts
P(('cv_post', 19, 20), ('cv_post', 14, 17), ('cv_post', 19, 10), ('cv_post', 15, 24))
L = h.life
L('PIDOVE', 17, 17, face='up', why='has brought one berry.  It was two, when it set out')
L('FIDOUGH', 17, 20, face='up', why='owes him from last winter')
L('SMOLIV', 24, 17, face='left', why='put away with the quinces by mistake in the autumn.  Has been too polite to say', turns=False)
L('SKWOVET', 11, 6, 'walks', [(14, 7)], face='left', why='digging the next one.  There is always a next one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
