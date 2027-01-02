"""The Night Landing (156): the hole in the back wall of the Tidal Sea-Cave, above Saltmere.
What it is: a smugglers' quay.  They cut it in one winter, they used it for nine years, and then the harbour office found it, and took everybody away and left the boat.  The Krabby had been watching how it was done.
The big thing: the quay, and the boat tied up at it, and a stack as neat as a grocer's, going up a box at a time with nobody there but crabs.
Who's here: Krabby.  Two carrying, one on the boat end and one that counts.  A Woobat up by the sea door, on lookout, for the harbour office.  A Wiglett that came up in the soft bit by the slip and has seen too much.
What they land, now: whatever there is.  It's mostly shells.
Small places: the store behind, with a wall that used to slide; the slip, with the other boat up on it, holed; the lamp, that you'd show twice.
0 the quay, and the water.  Art to ask for: a Krabby with a box over its head."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Night Landing"
MOVED = {(13, 14): (5, 8), (17, 12): (27, 20), (21, 9): (25, 7)}                 # the best ball at the back of the store; the potion by the holed boat; the fire stone by the lamp, which is how you light it
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
quay = M((11, 7), (26, 7), (26, 12), (11, 12))
store = M((4, 7), (12, 7), (12, 11), (4, 11))
sea = M((9, 11), (26, 10), (26, 7), (40, 7), (40, 13), (32, 13), (32, 19), (29, 19), (29, 23), (21, 23), (21, 27), (18, 27), (18, 23), (12, 23), (12, 20), (9, 20))
floor = quay | store | sea
d = C()
d.area('~', (11, 12), (27, 12), (27, 8), (40, 8), (40, 12), (31, 13), (30, 16), (26, 16), (25, 18), (15, 18), (13, 17), (11, 17))
d.area('_', (16, 18), (25, 18), (26, 16), (31, 16), (31, 18), (28, 20), (28, 22), (21, 23), (21, 27), (18, 27), (18, 22), (16, 20), on='.')
h = Dyed(W, H, 57, rock('slate'), "0-29| 4", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='slate', shade='e', hedge='dry', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((4, 11), (9, 11), (9, 17), (5, 15)); S2 = M((21, 23), (29, 23), (27, 26), (21, 26))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.planks(13, 9, 25, 11, 'pier')
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- what the harbour office left
P(('hb_boat1', 16, 12), ('hb_boat4', 22, 19), ('hb_crane', 20, 4), ('pf_wlamp', 26, 7), ('hb_posts2', 13, 11)); T('hb_rope', (25, 11), (14, 9)); T('hb_bollard0', (19, 11))
# ---- the stack, and the store
P(('sh_crates', 9, 7), ('hb_boxes', 11, 8), ('hb_boxes2', 7, 7), ('hb_barrel', 6, 7), ('hb_barrel2', 5, 6)); T('hb_keg', (4, 9), (4, 10), (5, 10)); T('wr_sacks', (7, 9)); P(('hb_crates4', 15, 7))
# ---- what it's in, mostly
T('cs_shell0', (18, 8), (17, 20)); T('cs_shell1', (17, 8)); T('cs_wrack0', (15, 19), (29, 17)); T('cs_wrack2', (22, 21)); T('cs_wrock0', (25, 14), (34, 10)); T('cs_wrock1', (13, 14)); T('cs_kelp1', (28, 11)); T('nt_rocks_s0', (10, 18)); P(('x_boulder_slate', 13, 21), ('x_boulder_basalt', 30, 14)); T('L_rock0', (24, 22))
L = h.life
L('KRABBY', 18, 10, 'walks', [(15, 10)], face='left', why='carrying, from the boat to the stack'); L('KRABBY', 15, 11, 'walks', [(18, 11), (18, 9), (20, 9)], face='right', why='going back for the next')
L('KRABBY', 22, 10, face='left', why='hands them up', turns=False); L('KRABBY', 24, 9, face='left', why='counts')
L('WOOBAT', 31, 8, 'flies', [(33, 9), (30, 9)], face='right', why='on lookout for the harbour office')
L('WIGLETT', 18, 19, face='up', why='came up in the soft bit, and has seen too much', turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
