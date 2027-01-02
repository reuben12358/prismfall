"""The Old Lady's Garden (697): the hole among the mushrooms, in the south corner of the Gossamer Heartwood.
What it is: a Smoliv rolled in here a long time ago, and liked it, and grew.  She's a good deal too big for the door now.  She hasn't seen the wood since.  So the wood's been bringing it to her, a bit at a time.
The big thing: the garden, all the way round her.  The beds nearest her are so old they've grown into the floor; the ones by the door are still in their pots.  There's no sun, so they brought her that as well: it's amber, off the big tree.
Who's here: the Arboliva, who knows everybody by their grandmother.  Two Dolliv, one with a pot, one weeding.  A Smoliv that's rolled in and isn't leaving either.  A Ribombee doing the rounds.  A Sawsbuck on the visitors' side that comes on
Sundays and doesn't say much.
Small places: the pond they dug; the bench for visitors; the row of pots inside the door, waiting for somebody to find them a place.
What made it: water first, and then her roots.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Old Lady's Garden"
MOVED = {(13, 10): (17, 11), (27, 7): (7, 8), (23, 9): (28, 18), (18, 7): (20, 8)}    # her, in the middle of it; the candy under the tree in the corner; the ether on the visitors' side; the shiny stone in the bed behind her, with the other bright things
WAIVE = {(13, 9)}                                                                     # where she used to step back to; the square above her new place is open
W, H = 34, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((5, 7), (12, 7), (12, 5), (23, 5), (23, 7), (28, 7), (28, 14), (31, 14), (31, 20), (28, 22), (19, 22), (19, 27), (16, 27), (16, 22), (8, 22), (8, 19), (4, 19), (4, 12), (5, 12))
floor = room
d = C()
d.area('~', (4, 15), (8, 14), (9, 16), (9, 18), (4, 18))
d.area('=', (16, 16), (19, 16), (19, 27), (16, 27))
d.area('_', (7, 10), (9, 8), (14, 6), (21, 6), (25, 9), (25, 12), (23, 15), (21, 17), (13, 17), (11, 15), (9, 14), (9, 13))
d.area('=', (15, 10), (20, 10), (20, 13), (19, 14), (19, 18), (16, 18), (16, 14), (15, 13))
h = Dyed(W, H, 57, rock('brown'), "0-29| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'S_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
h.roads = []; h.road(('patch', 'gp00_'), (d.g == '_') | (d.g == '=') & M((7, 10), (9, 8), (14, 6), (21, 6), (25, 9), (25, 12), (23, 15), (21, 17), (13, 17), (11, 15), (9, 14), (9, 13))); h.road(('patch', 'S_floorpatch_'), d.g == '=')
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((23, 4), (28, 5), (28, 7), (23, 7)) | M((2, 19), (8, 19), (8, 23), (4, 23)); S2 = M((19, 22), (27, 22), (26, 26), (19, 26))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the oldest: grown into the floor
P(('tr_pink', 9, 6), ('tr_pink', 24, 8), ('nt_azalea0', 12, 9), ('nt_azalea1', 21, 9), ('nt_azalea2', 11, 12), ('nt_azalea1', 21, 15), ('nt_lily', 14, 7), ('nt_lily', 16, 6), ('nt_lily', 18, 6), ('nt_shrub1', 13, 14), ('nt_shrub1', 22, 11), ('nt_lily', 20, 13), ('nt_lily', 21, 12))
T('nt_bush1', (15, 8), (19, 8), (10, 11), (24, 12))
# ---- the sun
P(('cr_yellow_e', 13, 6), ('cr_yellow_t', 20, 6), ('cr_yellow_e', 11, 14), ('cr_yellow_e', 24, 13), ('cr_orange_e', 9, 11)); T('cr_yellow_c', (14, 12), (12, 16), (23, 16))
# ---- this year's, still in the pots
P(('pf_planter0', 13, 18), ('pf_planter1', 21, 19), ('pf_planter2', 10, 18), ('pf_planter3', 24, 18)); T('mn_orchid', (15, 21), (20, 20)); T('mn_soil', (14, 20), (21, 21)); T('mn_fern', (12, 20)); P(('mn_palm', 15, 19))
# ---- the pond, and the visitors' side
P(('nt_reed1', 8, 13), ('nt_reed1', 4, 13), ('pf_logbench', 27, 16)); T('nt_rocks_s1', (9, 19)); T('nt_fern1', (30, 15), (26, 21), (10, 21), (5, 10)); T('cv_fung1', (30, 18), (6, 12)); T('hb_keg', (10, 16))
L = h.life
L('DOLLIV', 17, 20, 'walks', [(17, 15)], face='up', why='has found one more pot'); L('DOLLIV', 10, 10, face='right', why='weeding', turns=False)
L('SMOLIV', 15, 12, 'sleeps', face='right', why="rolled in last week.  Isn't leaving either")
L('RIBOMBEE', 21, 11, 'flies', [(13, 8), (21, 7), (22, 14), (13, 13)], face='left', why='doing the rounds')
L('SAWSBUCK', 28, 17, face='left', why="comes on Sundays.  Doesn't say much", turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
