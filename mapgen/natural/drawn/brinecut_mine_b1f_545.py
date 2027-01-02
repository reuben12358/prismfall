"""Brinecut Mine B1F (545): under the Cut.
What it is: the bottom gallery.  They followed the salt down till they broke into somebody else's sea, and it came in and stopped at the top of the lamps.
The big thing: the haul road.  It goes straight out across the lake to the far workings, with its pit lamps still standing along both sides of it up to the neck in brine, and none of them lit.  Work the pump and it comes up dry and white, all the way.
What sings: "Down here the salt sings.  You hear it?"  It's a Lapras.  Nobody's told them, because nobody's been far enough out to see.  It turned up in here the night of the Prismfall and it can't think how.
Who else: three Chinchou, who've taken over from the lamps; one to a post, more or less.  A Naclstack by the pump that gets leaned on.  A Nacli who thinks it's the front of something.  A Swoobat's a good listener.  A Shuppet on the islet.
Small places: the pump, with its bucket and its one chair; what they left of the roof to hold the roof up, two fat legs of it on the south shore with a lamp on each; the islet, where there's a stool, and a lamp somebody took trouble over, and the stool
faces the water.  Down in the east corner is where they'd just started, and the crates they'd brought to start with.
Height 0 is the floor and the water; the rock goes up to 3."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
WAIVE = {(32, 14), (31, 17), (17, 23), (24, 23), (12, 24)}                         # the islet: you get there over the haul road, once the pump's done.  Two lamps that hang on rock now.  The old hole in the floor
W, H = 40, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
top = M((5, 5), (12, 5), (13, 6), (13, 8), (9, 9), (9, 13), (5, 13), (5, 9))
hall = M((4, 13), (14, 13), (14, 16), (12, 18), (12, 24), (14, 28), (5, 28), (3, 24), (3, 15))
shore = M((8, 24), (34, 24), (34, 18), (37, 18), (38, 21), (39, 25), (37, 28), (29, 28), (26, 29), (17, 28), (8, 28))
islet = M((30, 13), (34, 13), (34, 18), (31, 18), (30, 17))
lake = M((14, 13), (17, 12), (19, 10), (22, 9), (26, 9), (31, 10), (35, 11), (36, 12), (35, 14), (34, 18), (34, 20), (33, 21), (28, 21), (28, 25), (12, 25), (10, 22), (10, 20), (10, 17), (11, 15), (13, 14))
fall = M((22, 4), (25, 4), (25, 10), (22, 10))
legs = M((13, 20), (16, 18), (19, 19), (20, 21), (20, 24), (14, 24)) | M((23, 17), (26, 17), (26, 24), (23, 24)) | M((28, 21), (30, 20), (34, 20), (34, 25), (28, 25)) | M((34, 13), (36, 12), (41, 12), (41, 18), (34, 18))
floor = (top | hall | shore | islet | lake) & ~legs
d = C(); d.g[lake & ~legs & ~islet | fall] = '~'; S = '_'
d.area('.', (4, 13), (10, 13), (10, 17), (11, 18), (10, 24), (4, 24))
d.run(S, 3, (7.5, 5), (7.5, 12), (6, 17), (6.5, 23), (9, 26), (17, 26), (26, 26.5), (35, 26), (36, 22), (35.5, 19))
SALT = [[P1('salt0'), P1('salt1')], [P1('salt2'), P1('salt0')]]
h = Dyed(W, H, 57, rock('bone'), "0-29| 0", d.text(), {}, water=('auto', 'Salt Lake', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=SALT, ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 4, mode='edge'), 'chessboard')[4:-4, 4:-4]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(h.ht == 3, np.ones((3, 3)), border_value=1) & ~fall
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
P(('cv_ladder', 7, 3), ('cv_pump', 8, 13))
# ---- the haul road's lamps, up to their necks
P(*[('cv_lamp_off', x, 13) for x in (16, 20, 24, 28)], *[('cv_lamp_off', x, 16) for x in (14, 18, 22, 27)])
# ---- the pump, and whoever used to work it
T(5147, (10, 14)); T('hb_keg', (13, 13)); T('hb_rope', (10, 16))
# ---- what they'd got out, waiting to go up
P(('hb_salt0', 3, 16), ('hb_salt2', 3, 18), ('hb_salt1', 3, 21), ('mine_tub_full', 4, 23), ('mine_tub_full', 5, 24)); T('cv_tools', (6, 27))
# ---- Holt's three days
T('wr_sacks', (12, 7)); T('hb_rope', (5, 6)); P(('stw_rubble', 5, 9))
# ---- the islet: a stool, and a lamp somebody took trouble over
T(5147, (31, 15)); P(('cv_lamp_off', 33, 15)); T('cr_orange_c', (33, 13)); T('cr_clear_c', (32, 17))
# ---- the east corner, where they'd just started
P(('hb_boxes', 37, 22), ('cv_post', 37, 18), ('cv_saltblocks', 35, 27)); T('wr_sacks', (38, 24)); T('hb_rope', (36, 21))
# ---- salt that's grown where it liked
T('cr_clear_c', (22, 24), (11, 19)); T('cr_pink_c', (20, 25), (33, 27), (12, 17)); P(('cr_clear_e', 21, 24), ('cr_clear_t', 14, 27), ('stw_rubble', 27, 27))
L = h.life
L('LAPRAS', 30, 19, 'swims', [(32, 19), (28, 19)], face='left', why="is what sings.  It turned up in here the night of the Prismfall, and it can't think how, and it's hoping somebody'll hear")
L('WOOBAT', 29, 12, 'flies', [(29, 12)], face='down', why="has come down to listen.  Comes every night")
L('CHINCHOU', 17, 14, 'swims', [(18, 14), (17, 13)], face='left', why="has taken over from the lamps")
L('CHINCHOU', 21, 13, 'swims', [(22, 13), (21, 14)], face='down', why="does the next two")
L('CHINCHOU', 15, 17, 'swims', [(16, 17), (17, 17)], face='right', why="does the other side, and is late")
L('NACLSTACK', 9, 17, face='left', why="has been leaned on by everybody who ever worked that pump", turns=False)
L('NACLI', 15, 24, face='down', why="thinks it's holding the roof up")
L('PHANTUMP', 36, 19, face='down', why="minds the boxes.  Nobody's told it they aren't starting again")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
