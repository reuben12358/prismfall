"""An Inch a Year (694): the hole in the bank below the Old Hive, in the Gossamer Heartwood.
What it is: the amber came down here too, out of the same tree.  Everybody says it's the one thing in the wood that isn't moving.  It is.  It goes an inch a year, and it takes whatever's dropped on it along.
The big thing: you walk beside it, and the further you go the older the things standing in it are.  A parcel from this spring.  A loom.  Somebody's armour.  A stone that had a face.  And where it ends, what was here before
there were people.
Who's here: a Charjabug that's got on.  It's going to the end.  A Dolliv that's come to see it off, and is still waving; they've neither of them worked out how long this takes.  An Orbeetle at the old end, reading it backwards.  A Parasect that
grows things in the warm by the bend.
What made it: the amber, filling a crack in the bank and leaning on it.  0 where you walk, 1 the amber.
Art to ask for: amber to walk beside, as a ground brush with its own round edge (this is the sand rock, one line high); a leaf and a beetle set in it, 1 by 1."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "An Inch a Year"
MOVED = {(5, 11): (10, 12), (15, 9): (17, 12), (10, 10): (26, 21)}               # the candy at the old end; the ether under the armour; the fire stone by the way in, where somebody put it down to look
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
amber = C().run('#', 4, (40, 18), (33, 18), (30, 16), (30, 10), (27, 7), (21, 7), (17, 8), (10, 8), (6, 9)) | M((3, 7), (9, 5), (10, 6), (10, 11), (8, 13), (4, 13), (2, 11))
bank = M((18, 27), (18, 20), (20, 20), (20, 18), (23, 18), (23, 14), (9, 14), (8, 9), (28, 8), (29, 16), (30, 17), (34, 19), (33, 23), (21, 23), (21, 27))
floor = amber | bank
d = C(); d.area('_', (18, 27), (18, 21), (22, 19), (25, 16), (25, 12), (10, 12), (10, 10), (28, 10), (28, 17), (30, 21), (21, 21), (21, 27)); d.g[~(bank & ~amber)] = '.'
h = Dyed(W, H, 57, rock('brown'), "0-29| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.where(amber, 1, 0)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor | amber; h.wild[:] = False; h.dyed = [(amber, 'sand')]
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- what's on it, in the order it was dropped: this spring's first
P(('hb_boxes', 33, 16), ('pf_signpost', 30, 15), ('pf_p_loom', 29, 10), ('wr_ban_bone', 26, 5), ('mn_armour', 23, 5), ('pf_wagon', 18, 6), ('fw_stone', 16, 7), ('lm_pillar', 13, 6), ('mn_bust', 10, 6), ('fw_skull', 5, 8), ('fw_skull', 7, 11))
T('wr_sacks', (35, 17)); T('hb_keg', (30, 13)); T('nt_rocks_s2', (12, 8)); T('nt_rocks_s0', (4, 10))
P(('cr_orange_e', 31, 18), ('cr_yellow_e', 30, 7), ('cr_orange_t', 3, 7), ('cr_yellow_t', 4, 11), ('cr_orange_e', 8, 7), ('cr_yellow_e', 22, 7), ('cr_orange_e', 31, 12), ('cr_orange_t', 36, 18), ('cr_yellow_t', 25, 7)); T('cr_orange_c', (18, 9), (6, 12), (33, 19), (29, 8), (11, 9)); T('cr_yellow_c', (15, 9), (28, 13), (9, 9))
# ---- the bank
T('cv_fung0', (22, 13), (19, 23)); T('cv_fung1', (23, 15), (18, 22)); T('cv_shelf', (23, 14)); T('nt_fern1', (31, 22), (20, 18), (22, 21), (13, 13)); P(('pf_logbench', 20, 12), ('x_boulder_moss', 23, 21))
L = h.life
L('CHARJABUG', 28, 9, face='left', why="has got on.  It's going to the end", turns=False)
L('DOLLIV', 26, 11, face='right', why="came to see it off, and is still waving", turns=False)
L('ORBEETLE', 12, 11, face='up', why='reading it backwards.  Has got as far as the wall', turns=False)
L('PARASECT', 24, 16, face='down', why='grows things in the warm by the bend')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
