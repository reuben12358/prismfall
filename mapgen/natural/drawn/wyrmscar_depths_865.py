"""Wyrmscar Depths (865).
1. What it is: one breath.  When the longest tooth went through the floor of the Rift (864), what was behind it breathed out once into the wound, and the rock blew like glass.
2. The one big thing: the two bubbles.  A big one that sagged before it set, flat along the bottom and wider than it's high; and off the top of it, through a throat, a small one where the breath ended.
   The fire in the small one has never gone out.  Its walls are glazed white; the big one's are red; and past both, the mountain's black.
3. What people did: paved the small one, put a step in the throat, and left the big one alone.  You don't build in a court.
4. Who lives here: nobody lives here.  The old ones sit.
Small places: the step, as wide as the throat and no wider; the place in the middle of the glass worn through to the rock, where everybody who ever came to swear stood to get their nerve up; the blister in the
west wall, whole, with somebody in it; the one in the east wall, burst; the cloth by the Keeper with nothing on it; the ash cleft by the door.
Heights: 1 the big bubble, 2 the small one.
Kit only, no art made here.  Dyed for the white and the black rock; flight, mouth, the street and patch brushes; the dark past the walls is plain ground.  Rocks are the other games' own (nt_)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 39, 37; P1 = K.P1
WAIVE = {(21, 14)}                                                                                    # the square at the end of the row of squares that starts the altar's scene: you could step round them there
d = Canvas(W, H, '#'); M = lambda *p: Canvas(W, H, '.').area('#', *p)
def rows(letter, *r):
    """an outline a row at a time: (y, first x, last x)"""
    for y, a, b in r: d.g[y, a:b + 1] = letter
# ---- the small bubble, and the throat
rows('_', (6, 15, 22), (7, 14, 24), (8, 13, 25), (9, 13, 25), (10, 12, 26), (11, 12, 26), (12, 12, 26), (13, 14, 24), (14, 15, 21))
# ---- the big one: round over the top, flat along the bottom, fuller on the west where it sagged
rows('.', (15, 15, 21), (16, 16, 22), (17, 17, 21), (18, 17, 21), (19, 14, 24), (20, 10, 28), (21, 7, 31), (22, 7, 31), (23, 7, 31), (24, 7, 31), (25, 7, 31), (26, 7, 31), (27, 7, 31), (28, 7, 31), (29, 8, 30), (30, 8, 29), (31, 9, 28), (32, 10, 26), (33, 11, 24))
# ---- the way in
rows('.', (34, 17, 21), (35, 18, 20))
# ---- the blister that held, and its mouth; and the one that didn't
rows('.', (23, 3, 3), (24, 2, 4), (25, 2, 6), (26, 2, 4), (27, 3, 3)); rows('.', (23, 32, 34), (24, 32, 35), (25, 32, 36), (26, 32, 35), (27, 32, 33))
# ---- glass: the floor of the big one, where it pooled.  Worn through in the middle
d.area('=', (12, 19.5), (19, 18), (26, 19.5), (29, 23), (29, 27), (26, 30), (21, 31), (13, 30.5), (10, 28), (9, 23), on='.'); rows('.', (24, 18, 20), (25, 18, 21), (26, 19, 20))
COVER = d.text()
G4 = [[P1('E_f1'), P1('E_f0')], [P1('E_f3'), P1('E_f2')]]
h = Dyed(W, H, 61, rock('rust'), "0-36| 1", COVER, {}, water=('auto', 'Magma', 'pf'), roads=[('street', 'pale'), ('patch', 'L_floorpatch_')], steps='bone', ground=G4, hedge='night', ease=False)
opened = h.c != '#'; low = np.ones((H, W), int); low[:15] = 2
iy, ix = ND.distance_transform_edt(~opened, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~opened, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
tall = np.full((H, W), 2); tall[:6] = 3; tall[32:] = 1
h.ht = np.where(opened, low, low[iy, ix] + np.minimum(far, tall)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~opened
h.flight(15, 14, 6, 1, 'bone'); h.mouth(19, 5)                                                        # the step; and the niche the Plate isn't in
h.dyed = [(~opened & (far == 1) & (iy <= 14), 'bone')]
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    was(L)
    for y, x in np.argwhere(~opened):
        n = int(far[y, x] - tall[y, x])
        if n >= 1: L[:, y, x] = P1('L_m%d%s' % (min(3, n - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0, 0
h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
P(('fw_brazier', 16, 31), ('fw_brazier', 19, 11))                                                    # the two you can rest at
# ---- what the breath left along the walls: glass where it pooled, and the pieces of the blister that burst
P(('cr_red_t', 10, 20), ('cr_red_e', 12, 19), ('cr_red_t', 29, 20), ('cr_red_e', 27, 19), ('cr_red_e', 8, 28), ('cr_red_t', 31, 27), ('cr_red_e', 34, 23)); h.tile('cr_red_c', (14, 20), (25, 20), (7, 23), (31, 23), (10, 30), (28, 30), (35, 26))
P(('nt_boulder', 30, 23), ('nt_boulder', 9, 26)); h.tile('nt_rocks_s0', (34, 25), (8, 22)); h.tile('nt_rocks_s1', (33, 27), (31, 29 - 3)); h.tile('S_rubble0', (30, 24), (13, 32)); h.tile('S_rubble1', (11, 31), (25, 31))
h.tile('gd_crack0', (15, 21), (23, 21), (14, 27), (24, 27)); h.tile('gd_crack1', (16, 21), (24, 21), (15, 27), (23, 27)); h.tile('wr_ember0', (17, 24), (21, 26)); h.tile('wr_ember1', (18, 26))
# ---- the old ones, sitting where they always sit: round the glass, and facing the place in the middle of it
L = h.life
L('SALAMENCE', 11, 22, face='right', why="the oldest of them.  Hasn't moved since you came in, and has watched you the whole way"); L('HAXORUS', 10, 25, face='right', why="sits with one tusk shorter than the other.  It's the short one it turns to strangers")
L('DRUDDIGON', 12, 28, 'sleeps', face='right', why="asleep with its eyes open.  They all know, and they all let it"); L('GARCHOMP', 27, 22, face='left', why="leans in when somebody stands on the worn place.  It likes to hear what they swear")
L('GOODRA', 28, 25, face='left', why="cries at most of them"); L('TURTONATOR', 26, 28, face='left', why="keeps the count, one scale a promise")
L('DRATINI', 2, 25, 'sleeps', face='right', why="in the blister that held.  Nobody's told it this is a court")
if __name__ == '__main__': h.paint()
