"""Out of the Sun (551): the hole under the wooded bank by the last of the dye pots, at the Dyers' Ford.
What it is: the dark loft.  The sun takes the blue out of cloth before it's dry, so the best of it's never been hung outdoors.  It's hung in here, where there isn't any.
The big thing: the lines, right across, wall to wall, one behind another.  You go in under the yellow, and under the red, and then it's blue, and blue, and blue, and you don't know how far back it goes or what's stood behind the next one.
Who's here: a Hoothoot behind the second line, who thought it was night when it came in and has never been shown otherwise.  A Spinarak, mending a hole, for wages.  A Sentret up on its tail trying to see over.  A Bidoof who's already had two of the posts.
Two Surskit in the drips.
Small places: the vats in the end room, one of each, and the white lengths up the back wall waiting their turn; the folding table; the line that's down, where there used to be two posts.
What made it: the river, when it ran higher.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Out of the Sun"
MOVED = {(8, 7): (10, 13), (30, 8): (32, 11), (26, 10): (22, 10)}                # the best ball in the corner behind the blue; the candy in the vat room; the powder behind the last line of all
W, H = 38, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
loft = M((13, 8), (25, 8), (26, 10), (26, 24), (23, 24), (23, 26), (21, 27), (21, 31), (18, 31), (18, 27), (16, 25), (13, 25), (13, 16), (9, 16), (9, 12), (13, 12))
vats = M((24, 7), (34, 7), (34, 14), (31, 15), (24, 14))
floor = loft | vats
d = C(); d.area('_', (17, 8), (22, 8), (22, 24), (21, 26), (21, 31), (18, 31), (18, 26), (17, 24))
h = Dyed(W, H, 57, rock('brown'), "0-33| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((26, 14), (32, 14), (29, 17), (26, 18)) | M((5, 11), (9, 11), (9, 17), (6, 17)); S2 = M((9, 17), (13, 17), (13, 22), (10, 21))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the lines: a letter a cloth, '|' a post, '-' where there's none
for x0, y, line in ((13, 23, '|yyyyyy-yyyy|'), (13, 20, '|rrrrrr-rrrr|'), (13, 17, '|bb-bbbbbbbb|'), (9, 14, '|bbbbbbbb-bbbbbb|'), (13, 11, '|bbbbbb-bbbb|')):
    for i, c in enumerate(line):
        if c == '|': T('dl_post', (x0 + i, y))
        elif c != '-': T('dl_cloth_%s%d' % (c, i % 2), (x0 + i, y))
# ---- the vat room
P(('gw_drape0', 26, 5), ('gw_drape1', 29, 5), ('gw_drape0', 32, 5)); T('pf_p_vat_y', (27, 10)); T('pf_p_vat_r', (29, 10)); T('pf_p_vat_b', (31, 10)); P(('hb_tables', 28, 13), ('hb_barrel2', 33, 8), ('hb_barrel', 25, 7)); T('hb_rope', (26, 13)); T('hb_keg', (33, 12))
# ---- the line that's down
T('dl_post', (15, 9)); T('hb_rope', (24, 9)); T('nt_rocks_s2', (14, 24)); T('nt_rocks_s1', (22, 25)); T('wr_sacks', (11, 12), (10, 12))
L = h.life
L('HOOTHOOT', 20, 16, face='down', why="thought it was night when it came in, and has never been shown otherwise")
L('SPINARAK', 23, 12, face='up', why='mending a hole.  Gets paid', turns=False)
L('SENTRET', 16, 21, face='up', why='up on its tail, trying to see over', turns=False)
L('BIDOOF', 16, 10, face='left', why="has had two of the posts and is looking at a third")
L('SURSKIT', 15, 18, 'walks', [(23, 18)], face='right', why='goes up and down under the drips'); L('SURSKIT', 12, 15, 'grazes', face='down', why='standing in the blue')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
