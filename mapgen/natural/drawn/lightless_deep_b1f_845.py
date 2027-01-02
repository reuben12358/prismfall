"""The Lightless Deep, B1F (845).
What you'd tell a friend: it's on a rock in the middle of black water, and ten people are standing round the edge looking at it.  Each of them has one pod, in front of them, on a line.
The one big thing: the rock and the water.  You can walk all the way round it and never get nearer; the only way across is the one it lets you have.
What made the hole: this is the bottom.  Every drain in Nadir ends here, and three hundred years of that has taken out everything except the knot of crystal in the middle.  The slot in the far wall is where the crystal split.
Who's here: the ten; and a few things that came down after them, or are waiting for them.  Nothing's in the water.
Small places: the line, which hangs round the shore like a chain between two posts, lowest in the middle, and is made fast at the west end; the three at the foot of the stair; the slot; the drain in the floor in front of the crossing,
    which is the lowest thing in the city.
Heights: 0 the shore and the water, 2 the rock.  The water doesn't help: the rock is sheer all round, and the steps come up behind the seal."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1; W, H = 36, 34

d = Canvas(W, H, 'X'); A_ = d.area
# ---- the shore: two arms and the hall, with the stair at the bottom of it
A_('.', (6, 8), (10, 8), (10, 9), (12, 9), (12, 23), (5, 23), (5, 10), (6, 10)); A_('.', (24, 9), (26, 9), (26, 10), (31, 10), (31, 23), (24, 23))
A_('.', (5, 23), (31, 23), (31, 28), (29, 30), (26, 31), (21, 31), (21, 33), (15, 33), (15, 31), (9, 31), (6, 29), (5, 27))
# ---- the water, the crossing, and the rock
A_('~', (12, 4), (24, 4), (26, 6), (26, 23), (10, 23), (10, 6)); A_('.', (16, 20), (20, 20), (20, 23), (16, 23))
I = A_('.', (14, 6), (22, 6), (24, 8), (24, 15), (23, 17), (21, 20), (15, 20), (13, 17), (12, 15), (12, 8))
d.area('X', (9, 27), (12, 27), (12, 29), (9, 29))                                                  # the Soot Cellar's drain comes out under this
COVER = d.text()
h = Sketch(W, H, 57, rock('night'), "0-33| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), steps='night', shade='n', ground=[[P('L_f1'), P('L_f3')], [P('L_f0'), P('L_f2')]])
# ---- the rock round it: four lines behind, two at the sides, one in front; and the dark
g = d.g != 'X'; lv = np.zeros((H, W), int); lv[I] = 2
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, H - 1), (1, W - 1)))
Y, X = np.mgrid[0:H, 0:W]; ones = np.ones((3, 3)); lit = far <= np.where(ny - Y > abs(nx - X) * .7, 4, np.where(Y - ny > abs(nx - X), 1, 2)); pad = np.pad(lit, 4, mode='edge')
lit = ND.binary_opening(ND.binary_closing(pad, ones, iterations=2), ones)[4:-4, 4:-4] | (far <= 1); lit[0:4, 18] = False                                    # the slot
h.ht = np.where(g, lv, lv[ny, nx] + np.minimum(far, 4)); h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= k, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for k in range(1, 12)); h.settle(); h.ridges = True; h.rocky |= ~g & (h.ht > lv[ny, nx]); h.wet &= h.ht == 0
gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P('L_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
h.flight(16, 18, 4, 2, 'night')
ST = [P('st_night%d' % i) for i in range(3)]; h.raws += [(z, x, y, t) for y in (31, 32) for x in range(15, 21) for z, t in ((1, 0), (2, ST[0 if x == 15 else 2 if x == 20 else 1]))]      # the stair up
# ---- the line.  It comes off the rock by the crossing and goes to the stair; and it hangs round the shore from the west arm to the east, lowest in the middle.  The west end is where it's made fast
LINE = ((13, 18, 18), (14, 18, 18), (15, 18, 18), (16, 18, 18), (17, 18, 18), (20, 18, 18), (21, 18, 18), (22, 18, 18), *[(y, 18, 18) for y in range(23, 31)],
        *[(y, 8, 8) for y in range(14, 28)], (25, 9, 11), (26, 11, 24), (25, 24, 27), *[(y, 28, 28) for y in range(12, 26)])
PODS = ((8, 17), (8, 22), (8, 27), (10, 25), (13, 26), (22, 26), (25, 25), (28, 22), (28, 17), (28, 13))                                                      # one each, and it's between them and the rock
line = np.zeros((H, W), bool)
for y, x0, x1 in LINE: line[y, x0:x1 + 1] = True
for x, y in PODS: line[y, x] = False; h.put('cr_purple_e', x, y - 1)
h.roads.append((('patch', 'S_floorpatch_'), line & (d.g == '.')))
# ---- the knot of crystal it sits in, and the post the line's made fast to
put(('cr_purple_t', 16, 10), ('cr_purple_t', 20, 10), ('cr_purple_t', 17, 7), ('cr_purple_t', 19, 7), ('cr_purple_t', 7, 13)); T('cr_purple_c', (15, 12), (21, 12), (16, 9), (20, 9), (15, 14), (21, 15))
# ---- who's here
L = h.life
L('MIGHTYENA', 14, 29, 'stands', face='left', why='the Old Sump-Hand\'s. Came down after him and has sat at the foot of the stair since, facing the way he went')
L('MIGHTYENA', 21, 30, 'sleeps', face='left', why='the second of them. It sleeps when the other one is watching')
L('POOCHYENA', 13, 30, 'walks', [(12, 30)], face='left', why='the pup. A step toward him, as far as it dares, and back')
L('CACTURNE', 29, 19, 'stands', face='left', why='stands in the row as still as they do, facing the way they face. It does this in the desert, behind whatever is getting tired')
L('MANDIBUZZ', 6, 25, 'stands', face='down', why='waits near the oldest of them. It can tell who is nearest the end')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
