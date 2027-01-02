"""The Rubbing Stone (556): the hole in the cropped grass by the Fleece Cross, on Spinners' Rise.
What it is: where five hundred years of sheep have got out of the wind.  There was one stone in the way, in the middle.  Everybody who's ever been in here has had a scratch on it.
The big thing: the stone.  It's as big as a cart and there isn't a corner left on it.
Who's here: Wooloo, queueing.  They're very good about it.  The one at the front has been there since morning.  A Tauros on the other side who doesn't queue, and is being ignored.  A Spinarak in the corner where the wool blows, who's the
richest Spinarak on the Rise and doesn't know it.  A Skiddo who's been told he's next by everyone he's asked.
Small places: the corner with the wool in it; the low end, where they lie down, with the floor worn into beds; the clip somebody's started stuffing into sacks.
What made it: frost got into the chalk, and then shoulders.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Rubbing Stone"
MOVED = {(5, 12): (4, 16), (9, 10): (24, 15), (23, 9): (25, 9)}                 # the candy in one of the beds; the ether by the sacks; the fire stone down in the wool, where it's nice and warm
W, H = 30, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((3, 14), (7, 13), (7, 9), (11, 7), (22, 7), (22, 6), (27, 6), (28, 9), (28, 15), (25, 18), (18, 19), (17, 22), (17, 27), (14, 27), (14, 21), (11, 19), (4, 19), (2, 17))
stone = M((15, 8), (21, 8), (21, 9), (22, 9), (22, 14), (21, 14), (21, 15), (15, 15), (15, 14), (14, 14), (14, 9), (15, 9))
floor = room & ~stone
d = C()
d.area('_', (10, 9), (14, 9), (14, 14), (16, 16), (16, 18), (17, 20), (17, 27), (14, 27), (14, 20), (11, 17), (10, 13), on='.'); d.g[~floor] = '.'
h = Dyed(W, H, 57, rock('chalk'), "0-29| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((2, 9), (7, 9), (7, 13), (3, 14)) | M((17, 19), (26, 18), (25, 21), (17, 22)); S2 = M((2, 19), (12, 20), (12, 23), (4, 22))
g1 = grow(room | S1); g2 = grow(g1 | S2)
h.ht = np.where(room, 0, 1) + (~room & ~g1) + (~room & ~g1 & ~g2); h.ht[stone] = np.minimum(ND.distance_transform_cdt(stone, 'chessboard'), 2)[stone]
h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~room & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- wool: what comes off, and where the draught puts it
T('fw_drift0', (13, 9), (13, 14), (16, 16), (11, 15), (25, 6), (26, 7), (26, 9), (24, 8)); T('fw_drift1', (12, 8), (20, 16), (26, 6), (25, 8), (22, 15), (6, 15)); T('fw_drift2', (23, 7), (25, 7), (27, 8), (9, 17))
# ---- the beds, and the sacks
h.road(('patch', 'E_floorpatch_'), M((3, 15), (6, 14), (9, 15), (9, 17), (5, 18), (3, 17)))
T('wr_sacks', (25, 14), (26, 14), (25, 15), (26, 15)); P(('hb_rope', 24, 16)); T('nt_rocks_s1', (8, 10), (27, 12)); T('nt_rocks_s0', (16, 20)); T('nt_rocks_s2', (9, 9), (20, 18)); T('nt_fern1', (7, 18), (27, 10)) 
L = h.life
L('WOOLOO', 13, 11, face='right', why='has been at the front since this morning', turns=False)
for x, y, f, why in ((12, 13, 'up', 'second.  Is happy for it'), (12, 15, 'up', 'third'), (13, 17, 'up', 'fourth.  Has left a polite gap'), (15, 19, 'left', 'fifth, and has only just seen how long it is')): L('WOOLOO', x, y, face=f, why=why, turns=False)
L('TAUROS', 23, 11, face='left', why="doesn't queue.  Nobody's said anything", turns=False)
L('SKIDDO', 10, 12, face='right', why="has been told he's next by everybody he's asked")
L('SPINARAK', 25, 10, face='up', why="the richest Spinarak on the Rise.  It thinks it's just had a lot of luck")
L('WOOLOO', 7, 16, 'sleeps', face='right', why='has had his')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
