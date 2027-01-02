"""The Marble (707): the hole by the lake in Frostfang Pass.
What it is: one stone made this.  Meltwater came down off the glacier, found a stone it couldn't carry, and turned it on the spot; and it went round, and down, for as long as there's been a glacier.  It's still
at the bottom.  It's red, and there's no red rock for a week's walk.
The big thing: the pot, as round as a bowl, with the water still coming down into it and the stone in the middle.
Who's here: Sealeo, who'll spin anything on the end of their noses.  This is the biggest thing there is to spin, and they've found out that if two of them push, it goes.  A Spheal's waiting for a turn.
Small places: the two little pots up on the shelf, where the water had a go first, and what's collected in one of them, the way it does in rivers; the dry corner behind the fallen slab.
1 the pot, 2 the shelf, 4 where the water comes from.
Art to ask for: one round red stone, 3 by 3, to stand in water (the kit's red boulder is 2 by 2 and lumpy)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Marble"
MOVED = {(6, 9): (18, 22), (23, 9): (24, 19), (10, 7): (5, 8)}                  # the candy where you walk in; the ether behind the slab; and the nugget up by the little pots, which is where gold ends up
W, H = 30, 30
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((11, 7), (20, 7), (24, 10), (26, 14), (26, 18), (24, 21), (20, 23), (17, 24), (17, 28), (14, 28), (14, 24), (11, 23), (7, 21), (5, 18), (5, 13), (8, 9))                 # the pot, and the crack you came in by
R((2, 6), (5, 5), (9, 5), (10, 8), (8, 12), (3, 12))                                                                                                # the shelf
d.area('~', (13, 9), (18, 9), (21, 12), (21, 16), (18, 19), (13, 19), (10, 16), (10, 12)); d.run('~', 3, (15, -3), (15, 11))
d.area('~', (3, 7), (5, 7), (5, 9), (3, 9)); d.area('~', (6, 9), (8, 9), (8, 11), (6, 11))
floor = d.g != '#'
Q = lambda k, *p: d.area(k, *p, on='.')
Q('_', (11, 7), (20, 7), (23, 10), (23, 13), (20, 11), (18, 9), (13, 9), (11, 11), (9, 13), (9, 10)); Q('_', (8, 15), (10, 15), (12, 19), (14, 21), (11, 21), (8, 18)); Q('=', (14, 23), (17, 23), (17, 28), (14, 28))
COVER = d.text()
h = Sketch(W, H, 57, rock('grey'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'wf_s')], steps='slate', ground=[[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]], ease=False)
low = np.ones((H, W), int); low[:13, :10] = 2; low[:6, 12:19] = 4
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 5); top[:12] = 7; top[21:] = 4
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:20])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(1, 14 + i, 26, K.P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 27, (K.P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(6, 12, 2, 1, 'slate')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
P(('x_boulder_rust', 15, 14))                                                                            # the stone
P(('nt_boulder', 22, 19), ('nt_boulder', 6, 18), ('cr_clear_e', 12, 7), ('cr_clear_e', 19, 7), ('cr_blue_e', 20, 8)); one('cr_clear_c', (11, 8), (21, 9)); one('nt_rocks_s0', (20, 21), (7, 6)); one('nt_rocks_s2', (24, 13), (12, 22)); one('nt_rocks_s1', (8, 8), (5, 11)); one('cr_clear_c', (24, 16))
one('fw_tracks1', (15, 24), (16, 23))
L = h.life
L('SEALEO', 13, 14, 'swims', [(13, 13), (13, 17), (15, 17)], why='pushing the stone round, from this side'); L('SEALEO', 18, 15, 'swims', [(18, 16), (18, 12), (16, 12)], why='pushing the stone round, from the other side: it only goes if they both do')
L('SPHEAL', 9, 16, 'stands', face='right', why='waiting for a turn'); L('VANILLISH', 19, 9, 'stands', face='left', why='stands where the spray comes down, and gets topped up')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
