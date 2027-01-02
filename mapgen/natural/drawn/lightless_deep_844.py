"""The Lightless Deep (844).
What you'd tell a friend: somebody's made a garden down there.  In the dark, in rows, watered every night, and the people doing it are smiling and can't tell you how long they've been at it.
The one big thing: the rows.  Everything else in the cave is how the rock broke; the rows are straight.  Pods on a pale vine, a furrow between, and a gardener standing at the end of each one.
What made the hole: the cliff-fall, three hundred years ago.  The rock split along one crack and the two halves of it are the two gardens: one shuts to the west, the other to the south, and the block between them is what
    came down.  The gallery at the back is older than the fall: one long wall of crystal, with the way down in it.  The vine comes up out of that and has grown across both gaps.
Who's here: the gardeners; what came down with them and is still waiting; and a few of the things that live in the dark, none of which will touch a pod.
Small places: the lamps they came down with, set down inside the door in the order they came, every one of them out; the cistern, and the bowls left on its edge; the root Mother Gutter is seeing to, which is the first one;
    the old wall, where somebody scratched what really happened; the stair down, between two crystals.
Heights: 0 the two gardens, 2 the gallery.  The knot of vine in each garden is what holds the next gap shut: you can follow the seam in the floor from one to the other."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1; W, H = 44, 40

d = Canvas(W, H, 'X'); A_ = d.area
# ---- the lower garden, which shuts to the west; and the door
A = A_('.', (5, 27), (7, 27), (7, 26), (11, 26), (11, 25), (24, 25), (24, 27), (26, 27), (26, 35), (19, 35), (19, 36), (13, 36), (13, 35), (8, 35), (8, 34), (6, 34), (6, 32), (5, 32)) | A_('.', (19, 35), (26, 35), (26, 39), (19, 39))
# ---- the gap the block left, and the upper garden, which shuts to the south
A |= A_('.', (24, 27), (29, 27), (29, 32), (24, 32))
B = A_('.', (20, 16), (32, 16), (32, 17), (37, 17), (37, 18), (41, 18), (41, 24), (40, 24), (40, 29), (39, 29), (39, 34), (35, 34), (35, 35), (30, 35), (30, 33), (29, 33), (29, 32), (28, 32), (28, 19), (20, 19)) | A_('.', (20, 14), (24, 14), (24, 16), (20, 16))
# ---- the gallery, and the two steps up to it
G = A_('.', (13, 5), (33, 5), (33, 7), (32, 7), (32, 10), (33, 10), (33, 12), (14, 12), (14, 11), (12, 11), (12, 8), (13, 8)) | A_('.', (20, 12), (24, 12), (24, 14), (20, 14))
d.area('X', (16, 5), (19, 5), (19, 9), (16, 9))                                                    # the old wall comes forward here, and this is the face they scratched it on
# ---- beds
BED = lambda *p: d.area('_', *p, on='.')
BED((10, 27), (19, 27), (19, 30), (10, 30)); BED((21, 27), (24, 27), (24, 29), (21, 29)); BED((14, 32), (19, 32), (19, 34), (14, 34))
BED((32, 19), (35, 19), (35, 23), (38, 23), (38, 26), (35, 26), (35, 28), (32, 28)); BED((29, 25), (32, 25), (32, 28), (29, 28))
# ---- the cisterns
d.area('~', (6, 30), (11, 30), (11, 34), (7, 34), (7, 33), (6, 33)); d.area('~', (34, 30), (35, 30), (35, 29), (39, 29), (39, 34), (35, 34), (35, 33), (34, 33))
# ---- the vine: up the stair at the back, down the steps, along the back wall of each garden to its knot, and a row off it wherever somebody stands.  The end of it is two squares from the door
VINE = ((7, 23, 23), (8, 23, 23), (9, 23, 23), (10, 23, 23), (11, 23, 23), (14, 23, 23), (15, 23, 23), (16, 23, 31), (17, 31, 36), (18, 36, 36), (19, 36, 36),                      # the stem, from the stair to the east knot
        (18, 32, 32), (18, 34, 34), *[(y, 32, 32) for y in range(19, 28)], *[(y, 34, 34) for y in range(19, 28)], (23, 35, 37), (25, 35, 37), (25, 29, 31), (27, 24, 31),          # the upper rows, and through the gap
        (26, 23, 23), (25, 11, 23), (26, 8, 10), (27, 10, 18), (28, 10, 10), (29, 10, 18), (27, 21, 23), (30, 14, 14), (31, 14, 14), (32, 14, 14), (33, 14, 21))                   # the lower rows, and the end of it
COVER = d.text()
h = Sketch(W, H, 57, rock('basalt'), "0-39| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='basalt', shade='n', ground=[[P('L_f1'), P('L_f3')], [P('L_f0'), P('L_f2')]])
# ---- the rock: four lines of it behind a room, two down the sides, one in front; and the dark
g = d.g != 'X'; lv = np.zeros((H, W), int); lv[G] = 2
far, near = ND.distance_transform_cdt(np.pad(~g, 1, mode='edge'), 'chessboard', return_indices=True); far = far[1:-1, 1:-1]; ny, nx = (np.clip(near[k][1:-1, 1:-1] - 1, 0, m) for k, m in ((0, H - 1), (1, W - 1)))
Y, X = np.mgrid[0:H, 0:W]; ones = np.ones((3, 3)); lit = far <= np.where(ny - Y > abs(nx - X) * .7, 4, np.where(Y - ny > abs(nx - X), 1, 2)); pad = np.pad(lit, 4, mode='edge')
lit = ND.binary_opening(ND.binary_closing(pad, ones, iterations=2), ones)[4:-4, 4:-4] | (far <= 1); lit[0:5, 20:24] = False        # the way down: a slot in the old wall with nothing behind it
h.ht = np.where(g, lv, lv[ny, nx] + np.minimum(far, 4)); h.settle(); h.ht = sum(ND.binary_opening(np.pad(h.ht >= k, 2, mode='edge'), np.ones((2, 2)))[2:-2, 2:-2].astype(int) for k in range(1, 12)); h.settle(); h.ridges = True; h.rocky |= ~g & (h.ht > lv[ny, nx])
gloom = ND.distance_transform_cdt(np.pad(~lit, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
for y, x in np.argwhere(~lit): h.raws += [(0, int(x), int(y), P('L_m%d%s' % (min(3, int(gloom[y, x])), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))), (1, int(x), int(y), 0)]
h.flight(20, 12, 4, 2, 'basalt')
ST = [P('st_basalt%d' % i) for i in range(3)]; h.raws += [(z, x, y, t) for y in (4, 5) for x in range(20, 24) for z, t in ((1, 0), (2, ST[0 if x == 20 else 2 if x == 23 else 1]))]
vine = np.zeros((H, W), bool)
for y, x0, x1 in VINE: vine[y, x0:x1 + 1] = True
h.roads.append((('patch', 'S_floorpatch_'), vine & (d.g == '.')))                                      # it shows where it lies on bare rock; in a bed it's under the earth
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
pod = lambda *q: [h.put('cr_pink_e', x, y - 1) for x, y in q]                                      # a pod stands on the square you give; its top is on the one above
# ---- pods, a row at a time
pod((10, 27), (11, 27), (12, 27), (14, 27), (15, 27), (16, 27), (17, 27), (18, 27)); pod((10, 29), (12, 29), (13, 29), (14, 29), (16, 29), (17, 29), (18, 29)); pod((21, 27), (22, 27), (23, 27)); pod((14, 33), (15, 33), (17, 33), (18, 33))
pod((32, 19), (32, 20), (32, 21), (32, 23), (32, 24), (32, 26), (32, 27)); pod((34, 19), (34, 20), (34, 22), (34, 23), (34, 25), (34, 26), (34, 27)); pod((35, 23), (37, 23), (36, 25), (37, 25)); pod((31, 25), (29, 25), (29, 27), (31, 27))
T('mn_soil', (13, 27), (15, 29), (16, 33), (32, 22), (34, 24), (30, 27), (22, 33)); T('cr_pink_c', (11, 29), (32, 25), (34, 21), (36, 23), (30, 25), (22, 33))                   # where one's been picked, and where the next one's coming
# ---- the two knots, and the old wall
put(('cr_pink_t', 8, 26), ('cr_pink_t', 36, 19), ('cr_pink_t', 19, 4), ('cr_pink_t', 24, 4), ('cv_xrose2', 27, 4), ('cr_purple_t', 29, 4), ('cv_xrose2', 31, 4), ('cr_purple_t', 13, 4), ('cv_xrose2', 15, 4)); T('cr_grey_c', (25, 5), (15, 8)); put(('cr_grey_e', 19, 7)); h.raws += [(2, x, 8, P('cv_chalkx')) for x in (16, 18)]                                       # what was scratched on it, both panels
# ---- the lamps they came down with
T('cv_walllamp', (19, 37)); T('cv_walllamp_off', (19, 35), (19, 36), (25, 36), (25, 37), (18, 35), (17, 35), (16, 35), (15, 35), (14, 35), (13, 35), (12, 34), (11, 34)); T('wr_sacks', (25, 35)); h.raws += [(2, 19 + i, 36 + j, K.STAMPS['pf_glow']['layers'][2][j][i]) for i in (0, 1) for j in (0, 1)]; T('pf_p_vat_b', (11, 31), (9, 34), (33, 31))
# ---- who's here
L = h.life
L('FIDOUGH', 12, 26, 'stands', face='left', why='the baker\'s. At her heel, with flour still on it. It won\'t eat anything that grows down here')
L('TIMBURR', 17, 26, 'stands', face='left', why='the porter\'s. He told it to hold that three weeks ago, and it\'s holding it')
L('LITWICK', 20, 29, 'stands', face='left', why='the chandler\'s. It has kept its flame as low as it will go, so as not to take anything from him')
L('RATTATA', 21, 26, 'stands', face='right', why='the runner\'s. Pulls at his sleeve, waits, and pulls again')
L('SEWADDLE', 30, 24, 'stands', face='right', why='the mender\'s. It has mended the hem of her coat four times while she\'s stood there')
L('MORPEKO', 16, 31, 'stands', face='down', why='is always hungry, and is sitting in front of a row of the sweetest thing in Velmora. It hasn\'t touched one')
L('CROBAT', 20, 35, 'flies', [(24, 35), (24, 37), (20, 37)], face='right', why='came in after somebody, and goes round and round inside the door. It won\'t pass the lamps')
L('DUSCLOPS', 13, 34, 'walks', [(17, 34)], face='right', why='goes down the line of lamps and looks into each one')
L('ZWEILOUS', 30, 21, 'stands', face='right', why='one head wants what\'s on the vine and the other has it by the neck. They have never agreed about anything, and this time one of them is right')
L('MALAMAR', 38, 27, 'stands', face='left', why='makes others do as it likes, by the lights on its body. It\'s come to see how it\'s done without any')
L('SABLEYE', 25, 6, 'stands', face='up', why='eats the old wall where the crystal\'s gone grey. It leaves the pink alone')
L('NOIVERN', 26, 8, 'stands', face='left', why='by the way down with its ears turned to it. It can hear what\'s at the bottom, and it doesn\'t sleep')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
