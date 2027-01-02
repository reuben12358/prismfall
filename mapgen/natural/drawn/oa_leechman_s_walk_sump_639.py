"""The Cutters' Sump (639): the drain on the peat cutting at Leechman's Walk.
What it is: where the cutters' drain goes.  They dug it to dry the cutting, it found a hole in the hill and filled it, and that was forty years ago; the drain still runs and the hole's still full.
The big thing: the hump.  One lump of peat stands out of black water in the middle of the cave, with one plank to it, and on it there's a ring of toadstools with a gap in it the size of you.
Who's here: the ring.  Four Toedscool and the tall one at the head of it, all facing in.  A fifth is late, and is standing on the bank looking at the plank.
Small places: the cutters' end of things, with the last lamp and a stack they never carried out; the ledge round the east side, and what's at the far end of it behind the stone teeth.
0 the water, the hump and the bank; 1 the ledge.
Art to ask for: a stack of cut peat turves, 2 by 1, for the bank (the kit's firewood stack stands in for it)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Cutters' Sump"
MOVED = {(8, 11): (11, 24), (18, 8): (17, 8), (13, 10): (26, 4), (19, 14): (15, 9)}       # the candy with the cutters' dinner; the scale washed up on the far side of the hump; the stone at the end of the ledge; and the tall one at the head of its ring
W, H = 30, 34
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
d.area('~', (2, 17), (3, 12), (6, 8), (10, 7), (13, 4), (20, 4), (23, 7), (25, 11), (25, 16), (23, 20), (19, 22), (13, 22), (9, 21), (4, 21))                                   # the hole, full
R((11, 10), (13, 8), (18, 8), (20, 10), (21, 13), (19, 16), (17, 17), (14, 17), (11, 15), (10, 13)); R((5, 13), (8, 12), (9, 15), (6, 16))                                                        # the hump
R((8, 25), (9, 23), (13, 22), (18, 22), (22, 23), (27, 23), (27, 25), (21, 26), (10, 26)); d.g[25:31, 14:17] = '.'                                          # the bank, and the drain you came down
LEDGE = Canvas(W, H, '.'); LEDGE.area('#', (26, 6), (28, 8), (28, 14), (27, 16), (28, 19), (28, 23), (26, 23), (26, 18), (25, 16), (26, 13)); LEDGE.area('#', (23, 2), (28, 2), (28, 8), (25, 8), (24, 5)); LEDGE = LEDGE.g == '#'; d.g[LEDGE] = '.'
floor = d.g != '#'
Q = lambda k, *p: d.area(k, *p, on='.')
Q('_', (12, 11), (14, 9), (17, 9), (19, 11), (19, 14), (17, 16), (14, 16), (12, 14)); Q('=', (9, 23), (14, 22), (14, 26), (10, 26)); Q('=', (24, 3), (28, 3), (28, 6), (26, 7))
COVER = d.text()
PEAT = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f2'), K.P1('E_f3')]]
h = Sketch(W, H, 57, rock('moss'), "0-33| 0", COVER, {}, water=('auto', 'Sea Cave', 'pf'), roads=[('patch', 'wf_e'), ('patch', 'S_floorpatch_')], steps='moss', ground=PEAT, ease=False)
low = LEDGE.astype(int)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 4); top[22:] = 3
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:20])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('S_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 31, (K.P1('S_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(26, 22, 2, 1, 'moss')
h.planks(15, 17, 16, 21, 'pier'); h.planks(15, 26, 16, 30, 'pier')                                       # one plank, and the duckboards in the drain
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the ring: a toadstool to every place but five, and the one that's left is yours
one('cv_fung1', (14, 9), (16, 9), (13, 10), (17, 10), (19, 12), (11, 12), (13, 15), (17, 15)); one('cv_fung0', (12, 13), (18, 13), (14, 16), (16, 16))
# ---- the cutters' end: the last lamp, what they ate off, and a stack that was going out on Monday
P(('gl_lamp', 13, 23), ('sh_crates', 9, 23), ('fw_wood', 11, 25), ('fw_wood', 19, 25), ('cv_tools', 13, 25), ('nt_log', 21, 25), ('cv_frame', 14, 26))
# ---- what the water's done, and the teeth at the end of the ledge
P(('nt_reed1', 11, 21), ('nt_reed1', 18, 21), ('nt_lily', 12, 15), ('nt_reed1', 5, 13), ('nt_reed1', 19, 14), ('nt_boulder', 6, 13), ('nt_rocks_s1', 8, 14), ('cs_wrock0', 22, 9), ('cs_wrock1', 8, 9), ('cs_wrock2', 20, 19), ('cs_wrock0', 6, 18),
  ('S_stal', 25, 5), ('S_stal', 27, 6), ('S_stal', 24, 2), ('nt_rocks_s0', 27, 11), ('nt_rocks_s2', 26, 17), ('nt_pebbles', 27, 19), ('S_stal', 24, 24), ('nt_fern1', 21, 24), ('nt_fern1', 17, 29))
one('E_rubble0', (16, 12), (12, 24), (27, 9)); one('E_rubble1', (14, 13), (18, 25), (27, 21))
L = h.life
L('TOEDSCOOL', 12, 11, 'stands', face='right', turns=False, why='in the ring; does not look round, it would have to start again'); L('TOEDSCOOL', 18, 11, 'stands', face='left', turns=False, why='in the ring')
L('TOEDSCOOL', 12, 14, 'stands', face='right', turns=False, why='in the ring'); L('TOEDSCOOL', 18, 14, 'stands', face='left', turns=False, why='in the ring; there is one place left, at the bottom, and it is the one you walk in by')
L('TOEDSCOOL', 17, 23, 'stands', face='up', why='late.  It cannot swim and it has seen the plank')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
