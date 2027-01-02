"""The Pip (809): the hole in the face behind where the tongue was, down in the hollow of the Jawbone Ridge.
What it is: the way down its throat.  You can feel the rings of it as you come in, one after another, like the inside of a hose.
What made it: swallowing.
What's happened since: it swallowed something whole once, and there was a pip in it.  Everybody's told, when they're small, that if you swallow a pip a tree'll grow inside you.  Here you are.
The big thing: the tree.  It's an apple tree, it's as big as a house, and it's the only one on the Ridge.
Who's here: four Applin, who are the apples, three up and one down.  A Phanpy underneath with its mouth open, waiting for one to drop.  Its mother, giving the trunk a nudge.  A Lickitung, who's licked them all, so nobody else will
want them.  And a Sudowoodo who's stood next to it for years with its arms out, hoping nobody compares them.
0 all of it.
Where things are: the candy's in the long grass round the back; the ether's in a ring of the throat, where it stuck; the spoon's by the Sudowoodo, who bends them when it's nervous."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Pip"
W, H = 34, 30; P1 = K.P1
MOVED = {(22, 18): (21, 6), (15, 7): (10, 21), (24, 14): (24, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
# ---- the belly of it, and then the rings, each a bit smaller, down to the door
room = A((9, 4), (14, 3), (22, 3), (27, 5), (29, 8), (29, 12), (27, 14), (7, 14), (5, 12), (5, 8))
for x0, x1, y0, y1 in ((12, 22, 14, 15), (8, 26, 16, 17), (13, 21, 18, 19), (10, 24, 20, 21), (14, 20, 22, 23), (16, 18, 24, 26)): room[y0:y1 + 1, x0:x1 + 1] = True
d.g[room] = '.'; floor = room; floor = ~ND.binary_opening(np.pad(~floor, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2]; d.g[floor] = '.'
d.area('_', (10, 7), (13, 5), (21, 5), (25, 7), (26, 10), (24, 13), (20, 14), (12, 14), (9, 11), on='.')
h = Sketch(W, H, 57, rock('bone'), "0-29| 0", d.text(), {}, roads=[('patch', 'wf_g')], steps='bone', shade='e', hedge='char', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 4); n[14:] = 3; n[20:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 26, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
P(('pf_g_tree4p', 14, 4),)
# ---- what's come up round it
T('tg_lime', (10, 8), (11, 8), (10, 9), (11, 9), (11, 7), (12, 7), (12, 6), (13, 6), (10, 10), (23, 7), (24, 8), (24, 9), (23, 8), (25, 9), (22, 6), (21, 5), (22, 5), (20, 5)); T(4838, (12, 13), (13, 13), (11, 12), (20, 12), (21, 13), (22, 12), (21, 12)); T(5638, (14, 13), (19, 14)); T(4941, (12, 11), (22, 11), (15, 13)); T(5639, (23, 10), (13, 12)); T('nt_fern1', (9, 11), (21, 14), (26, 12)); T('gr_clover0', (18, 13), (10, 12)); T('gr_tuft1', (17, 14), (24, 11))
P(('nt_sapling', 9, 16), ('x_dead_bone', 6, 7), ('x_boulder_salt', 27, 7), ('nt_log', 21, 17)); T('nt_rocks_s0', (7, 12), (25, 16), (12, 21)); T('nt_rocks_s1', (27, 12), (13, 19)); T('nt_rocks_s2', (23, 20), (8, 6)); T('S_rubble0', (20, 18), (15, 20), (6, 11)); T('S_rubble1', (17, 23), (24, 17), (14, 17))
L('APPLIN', 15, 6, 'flies', [(15, 6)], face='down', why="up"); L('APPLIN', 17, 5, 'flies', [(17, 5)], face='down', why="up, and nearly ripe"); L('APPLIN', 19, 7, 'flies', [(19, 7)], face='left', why="up, and can see the Phanpy")
L('APPLIN', 18, 12, 'sleeps', face='right', why="down.  It's been down since Thursday, right beside the Phanpy, who's looking up")
L('PHANPY', 17, 13, face='up', turns=False, why="has had its mouth open since breakfast")
L('DONPHAN', 12, 12, 'walks', [(14, 12)], face='right', why="its mother.  Gives the trunk a nudge, goes back, and gives it another")
L('SUDOWOODO', 23, 13, face='down', turns=False, why="has stood next to it for years with its arms out, hoping nobody compares them")
L('LICKITUNG', 12, 16, face='right', why="has licked every one of them, so nobody else will want them")
L('GLIGAR', 24, 9, 'flies', [(20, 5), (12, 6), (10, 10), (20, 13)], why="lives up it.  Nobody on the Ridge has ever lived up a tree before, and it goes on about it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
