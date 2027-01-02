"""Seven Tubs (549): the spur at the bottom of Brinecut Mine, where the board says "Seven tubs to the mule-way".
What it is: the last load.  Seven tubs, filled, coupled and pushed out over the brine, and then somebody shouted and everybody went up to see, and nobody came back down for them.
The big thing: the train, standing out on its trestle over the lake where it stopped, round the bend and on to the bank.  Count them.  There are eight.
Who's here: a Mawile, by the one that isn't on the board.  It's pushing it to the front, about a yard a year.  A Phantump at the board, counting again.  A Skwovet on the salt heap, that licked it once, as everybody does.  A Woobat
over the water.
Small places: the tipping place, where the line stops and the salt's in heaps; the corner where the brine came through the seam and they gave up on the lamp; the far bank.
What made it: the salt did.  It was in the wall, and now it's in the tubs.  0 all of it.
Art to ask for: a tub with its salt showing over the rim, 1 by 1 (cv_cart_salt has lost its salt and comes out the same as cv_cart)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Seven Tubs"
MOVED = {(10, 6): (30, 9), (23, 6): (7, 23), (6, 15): (6, 9)}                    # the best ball behind the eighth; the candy by the salt heaps; the thunder stone where the brine came in
W, H = 34, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((5, 8), (12, 8), (14, 6), (26, 6), (32, 6), (32, 12), (30, 19), (28, 24), (20, 24), (20, 31), (15, 31), (15, 24), (6, 24), (4, 21), (4, 10))
floor = room
d = C()
d.area('~', (11, 11), (14, 9), (17, 6), (24, 6), (25, 8), (27, 9), (27, 14), (25, 15), (24, 18), (18, 18), (16, 16), (13, 16), (11, 14))
d.area('_', (5, 18), (11, 18), (15, 20), (20, 20), (20, 31), (15, 31), (15, 24), (8, 24), (5, 21))
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-33| 4", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((28, 18), (31, 17), (31, 23), (28, 24)) | M((0, 10), (4, 11), (4, 16), (0, 15)); S2 = M((5, 23), (14, 24), (14, 28), (7, 27))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
h.mouth(29, 5); h.knock = [(29, 5)]                                                                               # where the line goes back into the mine
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the line: out of the mine, along the trestle, round, and down to where it's tipped
T('cv_rail_v', *[(29, y) for y in range(6, 12)]); T('cv_rail_nw', (29, 12)); T('cv_rail_h', (28, 12), (27, 12)); T('cv_tres_h', *[(x, 12) for x in range(11, 27)]); T('cv_rail_h', (9, 12), (10, 12)); T('cv_rail_se', (8, 12)); T('cv_rail_v', *[(8, y) for y in range(13, 20)]); T('cv_rail_end', (8, 20))
# ---- seven
T('cv_cart_salt', (8, 16), (8, 15), (8, 14), (10, 12), (11, 12), (12, 12), (13, 12))
# ---- and one
T('cv_cart_salt', (29, 9))
# ---- the tipping place
P(('hb_salt0', 9, 21), ('hb_salt2', 11, 21), ('hb_salt1', 10, 22), ('stw_rubble', 6, 21)); T('cv_tools', (13, 22)); T('hb_keg', (12, 23))
# ---- lamps, props, the board
P(('cv_lamp_on', 14, 19), ('cv_lamp_on', 21, 20), ('cv_lamp_off', 5, 11), ('cv_post', 27, 18), ('cv_post', 5, 15), ('pf_signpost', 15, 27))
T('cr_pink_c', (6, 10), (31, 13), (25, 21)); P(('cr_pink_e', 5, 8), ('cr_clear_e', 7, 8), ('cr_pink_t', 30, 14), ('cr_clear_e', 26, 20), ('cr_pink_t', 23, 21))
L = h.life
L('MAWILE', 30, 8, face='left', why="the eighth one's hers.  She's moving it up, about a yard a year")
L('PHANTUMP', 17, 27, face='left', why='counting them again off the board', turns=False)
L('SKWOVET', 12, 20, face='down', why="licked it.  Everybody does, once")
L('WOOBAT', 20, 9, 'flies', [(24, 15), (16, 15)], face='left', why='in and out under the trestle')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
