"""How Far (869): the mouth in the wall of the hollow, in the Wyrmscar Depths.
What it is: there's a ledge at the back, as high as a church, and a good deep floor of ash under it.
What's happened since: a Bagon wants to fly.  It's all a Bagon ever wants.  So it finds something high, and it runs, and it jumps, and it comes down on its head.  Then it goes round by the steps and does it again.
The big thing: the dents.  They go out from under the ledge across the ash in a line, one after another, and somebody's put a stone by each.  Every one's a bit further out than the last.  Then they stop.
And you look up, and there he is.  He's got wings.
Who's here: the Salamence, up on the ledge, on the spot he used to go from.  He comes back to watch.  A Bagon in the air.  Two more waiting their turn.  A Shelgon at the bottom, who's gone in to think about it, and may be some time.
A Dragonair who used to put the stones down, and hasn't had to lately.
0 the ash, 5 the ledge.
Where things are: the candy's on the ledge, for whoever goes next; the barb's in the ash by the last dent of all; the PP Up's round behind his old shell."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "How Far"
W, H = 30, 34; P1 = K.P1
MOVED = {(22, 7): (22, 5), (6, 8): (5, 21), (11, 9): (16, 27), (7, 13): (14, 7)}
WAIVE = {(7, 12)}                                                                                             # where he used to hop back to: he's been moved, and there's room behind him where he is now
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
ledge = A((5, 5), (8, 4), (20, 4), (22, 3), (25, 3), (27, 5), (27, 9), (5, 9))
ash = A((3, 13), (28, 13), (28, 18), (26, 21), (24, 24), (20, 26), (17, 27), (17, 31), (14, 31), (14, 28), (10, 27), (6, 25), (4, 23), (3, 19))
d.g[ledge | ash] = '.'; floor = d.g == '.'
d.area('_', (7, 13), (22, 13), (24, 16), (21, 19), (21, 22), (19, 25), (17, 28), (17, 29), (14, 29), (11, 27), (9, 24), (9, 21), (6, 19), (5, 15), on='.')                          # the ash
d.area('~', (24, 18), (28, 17), (28, 20), (25, 23), (23, 23), (22, 21), on='._')
G4 = [[P1('E_f1'), P1('E_f0')], [P1('E_f3'), P1('E_f2')]]
h = Sketch(W, H, 61, rock('rust'), "0-33| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=G4, ease=False)
yy = np.arange(H)[:, None] * np.ones((1, W), int); fall = (yy >= 9) & (yy <= 12)                                 # five lines of cliff, the first of them along the ledge's own edge
low = np.clip(13 - yy, 0, 5); solid = ~floor & ~fall
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor & ~(fall & (np.arange(W) >= 5) & (np.arange(W) <= 26)), 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low + np.minimum(far, 3)); h.ht[(far == 0) & fall] = low[(far == 0) & fall]; h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.wet &= h.c == '~'
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.flight(23, 8, 2, 5, 'rust')
h.raws += [(1, 14 + i, 30, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the run-up, worn a hand deep
run = np.zeros((H, W), bool); run[4:8, 14] = True; s = shapes(run); h.raws += [(1, int(x), int(y), P1('L_floorpatch_%02d' % s[y, x])) for y, x in np.argwhere(run)]
# ---- the dents.  His go out in a line, with a stone by each.  Everybody else's are all in the one place, straight down
T('cv_hole', (14, 13), (14, 14), (14, 16), (13, 18), (14, 21), (14, 25)); T('cv_hole', (17, 13), (18, 13), (19, 14), (18, 14), (20, 13), (19, 13), (17, 14))
T('nt_rocks_s0', (15, 14), (14, 18), (15, 25)); T('nt_rocks_s1', (15, 16), (15, 21), (11, 23), (15, 13)); T('nt_rocks_s2', (10, 23), (9, 22)); T('E_rubble0', (13, 16), (13, 21), (18, 15)); T('E_rubble1', (13, 25), (12, 18), (20, 14))
# ---- what he came out of
P(('x_boulder_salt', 6, 20),); T('L_rubble0', (8, 21), (5, 23))
# ---- the rest of it
P(('nt_boulder', 5, 7), ('nt_boulder', 26, 13), ('nt_boulder', 3, 15), ('E_stal', 9, 4), ('E_stal', 4, 18), ('E_stal', 27, 15)); T('E_rock0', (10, 5), (25, 16), (8, 24)); T('E_rock1', (21, 4), (22, 24), (4, 20)); T('E_rubble0', (7, 6), (18, 4), (24, 15), (20, 24), (11, 26)); T('E_rubble1', (24, 4), (5, 16), (12, 5), (26, 16), (16, 27))
cr('red', ('t', 27, 19), ('e', 22, 24), ('c', 21, 23), ('e', 23, 17), ('c', 28, 16), ('c', 8, 5), ('e', 26, 6))
L('BAGON', 18, 11, 'flies', [(18, 13), (22, 15), (24, 13), (24, 7), (18, 7)], face='down', why="on its way.  Straight down, along the bottom, and round by the steps")
L('BAGON', 17, 6, face='left', why="next.  Is asking him how he did it.  He's told it: you just keep going"); L('BAGON', 20, 6, face='left', why="after that.  Has a run up planned, and it starts at home")
L('SHELGON', 21, 18, 'sleeps', face='left', why="has gone in to think about it.  May be some time"); L('DRAGONAIR', 10, 21, face='right', why="used to put the stones down.  Got the next one ready two years ago")
L('GIBLE', 6, 15, face='right', why="only came to watch people fall off things")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
