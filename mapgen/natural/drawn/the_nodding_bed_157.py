"""The Nodding Bed (157): the hole in the south wall of the Deep Pool, in the Saltmere sea cave.
What it is: the tide sorts things.  It comes in at the top with everything it's picked up, and it puts down the big stones by the door, and then the small ones, and carries the sand right to the back, and only the finest.  Wiglett are
particular about sand.
The big thing: the bed.  Twelve of them, a step apart, all nodding the same way in the draught.  Go in and they're gone, the nearest first.  Stand still at the edge.
Who's here: the Wiglett.  One of them's facing the wrong way, and knows, and has left it too long.  Two Krabby on the stones at the edge, who've been meaning to catch one since spring.  A Woobat, the cause of the draught.
Small places: the stones, in order of size, as if somebody'd been paid to; the gut the sea comes up; the corner that's all shells, because nobody in the bed will have them.
0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Nodding Bed"
MOVED = {(12, 6): (5, 7), (19, 8): (10, 23), (22, 11): (22, 17)}                 # the best ball's across the bed, in the far corner; the potion's between the big stones; the herb's in with the shells
W, H = 30, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((4, 6), (9, 6), (9, 5), (23, 5), (23, 10), (26, 10), (26, 19), (22, 19), (22, 24), (18, 26), (17, 27), (17, 31), (14, 31), (14, 27), (8, 25), (8, 16), (4, 15))
gut = M((23, 6), (40, 6), (40, 11), (23, 11))
floor = room | gut
d = C()
d.area('~', (22, 7), (25, 6), (40, 6), (40, 10), (26, 10), (26, 15), (23, 15), (22, 12))
d.area('_', (4, 6), (9, 6), (9, 5), (23, 5), (23, 7), (21, 9), (21, 13), (18, 14), (10, 14), (4, 13), on='.')
h = Dyed(W, H, 57, rock('slate'), "0-33| 4", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='slate', shade='e', hedge='dry', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((4, 15), (8, 16), (8, 20), (4, 19)) | M((22, 19), (27, 19), (26, 23), (22, 23)); S2 = M((23, 3), (27, 3), (27, 6), (23, 6))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the big ones, where it ran out of breath
P(('x_boulder_slate', 11, 23), ('x_boulder_basalt', 17, 23), ('x_boulder_slate', 19, 21), ('x_boulder_basalt', 8, 21))
# ---- the middling
P(('x_boulder_grey', 20, 18)); T('cv_barn', (9, 19), (12, 20), (16, 20), (18, 19), (14, 19)); T('nt_rocks_s0', (10, 18), (17, 18), (8, 17), (21, 17), (13, 18))
# ---- the small
T('nt_rocks_s1', (9, 16), (11, 17), (15, 17), (18, 16)); T('nt_rocks_s2', (13, 16), (20, 16), (10, 15), (16, 15), (19, 15), (12, 15))
# ---- shells
T('cs_shell0', (24, 17), (22, 16)); T('cs_shell1', (23, 18)); T('cs_wrack0', (25, 16)); T('cs_wrack2', (24, 18)); T('cs_wrock0', (27, 8)); T('cs_wrock1', (24, 13)); T('cs_kelp0', (25, 8))
L = h.life
for x, y in ((8, 7), (12, 7), (16, 7), (20, 7), (6, 9), (10, 9), (18, 9), (8, 11), (12, 11), (16, 11), (20, 11)): L('WIGLETT', x, y, 'bolts', face='left', shy=2, why="nodding, the way the draught goes.  Down like a shot if you come within two steps")
L('WIGLETT', 14, 9, 'bolts', face='right', shy=1, why='facing the wrong way, and knows, and has left it too long')
L('KRABBY', 13, 14, face='up', why="has been meaning to catch one since spring", turns=False); L('KRABBY', 15, 14, face='up', why='is with that one.  Brought a bag', turns=False)
L('WOOBAT', 22, 9, 'flies', [(6, 8), (22, 12)], face='left', why="is the draught")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
