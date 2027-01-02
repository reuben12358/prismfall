"""The Sandglass (619): the hole in the side of the line in the Static Tunnels, under the heap.
What it is: the dune's coming in up above by the roomful.  Down here it comes in by the grain: one thread of it, out of a crack in the roof no wider than your finger, on to the top of a heap it's been making since
the day the roof went.  When this room's full the tunnels are done.  Somebody's chalked crosses on the floor going away from it, where they reckoned it'd be by now.  It's behind.
The big thing: the heap, steep at the back where it's up against the wall, and slumped out towards you on the side it's been sat on.
Who's here: a Hippopotas on the top with its nose shut, having a shower, and a small one at the bottom waiting for a go, which is why it's slumped; and a Baltoy that goes to and fro along the foot of it, turning,
counting something.
1 the floor; the heap's three lines at the back and one long one at the front."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Sandglass"
MOVED = {(23, 11): (25, 8), (10, 8): (9, 12), (6, 12): (25, 12)}                                      # the powder came down with the sand, and it's in the corner behind the heap's shoulder; the scale where the small one's been digging; the candy where whoever chalked the floor sat down
W, H = 34, 26
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((8, 9), (10, 6), (13, 4), (22, 4), (24, 6), (26, 8), (26, 13), (23, 16), (19, 17), (15, 17), (10, 16), (7, 13)); d.g[17:22, 16:19] = '.'; d.g[22, 17] = '.'
# ---- as far as the sand's got: all of the back, and a tongue out to the south-west
d.area('_', (10, 6), (13, 4), (22, 4), (24, 6), (23.4, 10), (21, 13), (17, 14.4), (13, 16), (9, 15), (8, 12), on='.')
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
h = Dyed(W, H, 57, rock('brown'), "0-25| 1", COVER, {}, roads=[('patch', 'cs_wet_')], steps='slate', shade='n', hedge='dry', ground=G4, ease=False)
ground = h.c != '#'; A = lambda *p: Canvas(W, H, '.').area('#', *p); low = np.ones((H, W), int)
# ---- the heap, up against the back wall under the crack: each line by hand, and each runs into the rock at both ends.  The bottom one goes a long way out in front, where it's been sat on
for n, m in ((2, A((10, 2), (24, 2), (23.4, 8), (22, 11), (19, 12.6), (15, 13), (12, 12.4), (10.6, 9))), (3, A((14, 2), (23, 2), (22.4, 7), (20, 9.4), (16.6, 9.6), (14.4, 7))), (4, A((16, 2), (21.4, 2), (21.4, 5.4), (19, 7), (16.6, 6)))): low[m] = n
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.dyed = []
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('E_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
P = lambda *t: [h.put(*q) for q in t]
h.put('cv_shaft', 18, 2, 99)                                                                          # the nearest thing we have to a thread of sand: the light that comes down the same crack
h.tile('cv_chalkx', (18, 14), (19, 15), (20, 16)); h.tile('wr_ripple0', (12, 14), (16, 14)); h.tile('wr_ripple2', (10, 11), (13, 15), (22, 12)); h.tile('wr_sacks', (25, 13)); P(('cv_lamp_off', 24, 13),)
h.tile('nt_rocks_s0', (9, 9), (24, 15)); h.tile('nt_rocks_s1', (11, 16)); h.tile('nt_rocks_s2', (25, 10))
L = h.life
L('HIPPOPOTAS', 18, 5, 'flies', [(18, 5)], face='down', why="on the very top, under the thread, with its nose shut and its eyes shut.  It's having a shower")
L('HIPPOPOTAS', 10, 13, face='right', why="the small one, at the bottom, waiting for a go.  It's been told it's next")
L('BALTOY', 14, 15, 'walks', [(14, 15), (16, 16), (18, 16), (16, 16)], face='down', why="to and fro along the foot of the heap, turning.  It's counting something.  Nobody's asked what in")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
