"""Under the Old Well (518): the hole in the bank by the dry well on the Ferrymen's Mile.
What it is: why the well's dry.  A stream used to run through here and fill it.  There's a family of Bidoof on the Mile with a dam, and this is the one they didn't mention.
The big thing: the dam, and the stream stood up behind it.  You come in on dry stones between the two ends of it: up the bed on the left is the reason, and down the bed on the right is the bottom of the well, with the day
coming down it.
Who's here: three Bidoof, one at the end of it with his chest out, one fetching the next log, one up to its neck on the wet side.  A Lillipup that has its bed at the bottom of the shaft, where ferry tickets blow in, and looks
up every time it hears somebody on the road.  A Hoothoot that came in to sleep because it's dark in here, and picked the one place it isn't.
Small places: the dressed floor at the bottom of the shaft, with the bucket where it landed when the rope went, and grass where the sun gets to at noon; the bed, with its stones still in the order the water left them; the logs
that haven't been used yet, cut to length.
0 the bed, 1 the ground the water's standing on.
Art to ask for: old ferry tickets, a drift of them, 1 by 1 in three sorts; a shaft of daylight, 3 by 5."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Under the Old Well"
MOVED = {(30, 8): (29, 12), (8, 11): (8, 14), (13, 10): (16, 16)}                 # the ball went down the well, and so did somebody after it; the potion's behind the cut logs; the moon stone's in the bed, where the water had it
W, H = 38, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
# ---- the way the water went: out from under the dam, round the foot of the chalk, and up into the shaft
bed = M((9, 9), (16, 9), (16, 12), (18, 14), (22, 14), (22, 18), (20, 18), (21, 19), (21, 23), (18, 23), (18, 19), (12, 19), (9, 17), (7, 15), (7, 12)) | M((20, 13), (22, 11), (22, 8), (24, 6), (30, 6), (32, 8), (32, 12), (30, 15), (25, 18), (20, 18))
up = M((7, 4), (10, 3), (17, 3), (19, 5), (19, 9), (7, 9))                                                          # the ground behind the dam
d = C()
d.area('~', (9, 5), (11, 4), (16, 4), (17, 5), (17, 8), (9, 8)); d.g[0:5, 12:14] = '~'
d.run('_', 3, (12.5, 11), (12.5, 13), (15, 16), (21, 16.5), (24, 14), (25, 12))                                     # the bed
d.area('=', (24, 7), (30, 7), (30, 8), (31, 8), (31, 12), (30, 12), (30, 13), (24, 13), (24, 12), (23, 12), (23, 8), (24, 8))                            # the bottom of the well
floor = bed | up
h = Dyed(W, H, 57, rock('chalk'), "0-25| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_'), ('street', 'slate')], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((19, 7), (22, 6), (22, 11), (19, 13)) | M((3, 12), (7, 12), (7, 17), (3, 17)); S2 = M((21, 20), (26, 19), (26, 22), (21, 23))    # where the rock stands back
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.ht[up] = 1; h.ht[~floor & grow(up) & (h.ht < 2)] = 2; h.ht[~floor & grow(grow(up)) & ~grow(up)] = 3
h.road(('patch', 'gp00_'), M((26, 8), (29, 8), (29, 12), (25, 12), (25, 9)))                                                    # grass, where the sun gets to at noon
h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
top = ~floor & ~g1 & ~g2 & ~grow(grow(up)); dark = ND.binary_erosion(top, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the dam: three rows of it, one log over the join of the two below, right across
P(('nt_birch_h', 8, 8), ('nt_birch_h2', 11, 8), ('nt_log', 14, 8), ('nt_log', 16, 8), ('nt_log', 9, 9), ('nt_birch_h2', 11, 9), ('nt_birch_h', 14, 9), ('nt_birch_h', 9, 10), ('nt_log', 12, 10), ('nt_log', 14, 10))
# ---- the bed, and what the water left in it
T('nt_rocks_s2', (13, 13), (19, 16), (14, 15)); T('nt_rocks_s1', (12, 12), (23, 15), (18, 17)); T('nt_rocks_s0', (11, 13), (21, 17)); T('nt_rocks_s1', (24, 16)); P(('nt_pebbles', 15, 13))
# ---- logs not used yet
P(('nt_birch_h', 9, 15), ('nt_log', 10, 16), ('fw_wood', 8, 13))
# ---- the bottom of the shaft
T('hb_keg', (24, 9)); T('hb_rope', (24, 11)); T('cv_nest', (28, 9)); T('nt_rocks_s2', (30, 11)); P(('pf_glow', 26, 9))
L = h.life
L('BIDOOF', 18, 7, face='down', why="at the end of it, chest out.  It took all spring")
L('BIDOOF', 12, 15, 'walks', [(12, 12)], why='fetching the next log')
L('BIDOOF', 14, 7, 'swims', [(11, 6), (14, 6)], why="on the wet side, looking for leaks.  There aren't any")
L('LILLIPUP', 27, 10, face='up', why='sleeps down here on old ferry tickets.  Looks up whenever it hears somebody on the road', turns=False)
L('HOOTHOOT', 31, 9, 'sleeps', why="came in to sleep because it's dark in here, and picked the one place it isn't")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
