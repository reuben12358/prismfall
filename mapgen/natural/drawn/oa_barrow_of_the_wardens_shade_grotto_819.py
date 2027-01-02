"""The Tide Stair (819): the door off the quay in the Barrow of the Wardens.
What it is: there was a spring under this hill before there was a barrow on it, and a stair cut down to the spring.  Then the hill began to flood.  The door off the quay lets you in at the bottom of the stair,
which is the part the water's had longest.
The big thing: the stair, going up out of the water in three flights to where the barrow was built across the top of it.  You come in over boards.  There was a lamp at every landing.  There's still a light at the
bottom one, under the water, and it's moving.
Who's here: a Lanturn, who is the light, and the two Chinchou that follow it about.  A Misdreavus on the second landing that sings down the stair to hear it come back.  A Golbat hung up at the top, where it's dry.
Small places: the niche on the third landing, with a bench, where you waited your turn, and the jars; the ledge at the waterline, where the white herb's taken; the fall of stone at the top; the lamps.
1 the water, and one more for every flight, to 4.
Art to ask for: three stone steps going down under water, 5 by 1 each, paler the deeper they are, to lie in the pool at the foot of the first flight."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Tide Stair"
MOVED = {(22, 15): (17, 5), (17, 16): (18, 12), (20, 19): (8, 21)}              # a candy round the back of the fall at the top; an elixir in the niche with the jars; and the herb growing on the ledge, over the side boards
W, H = 30, 30
d = Canvas(W, H, '#')
def rows(k, *r):
    for y, a, b in r: d.g[y, a:b + 1] = k
rows('.', (5, 13, 17), (6, 12, 18), (7, 12, 18), (8, 12, 18), (9, 13, 17))                                        # the head of the stair, and the first flight down
rows('.', (10, 13, 20), (11, 13, 21), (12, 13, 20), (13, 13, 17))                                                  # the third landing, and the niche off it
rows('.', (14, 10, 17), (15, 9, 17), (16, 10, 17), (17, 13, 17))                                                   # the second, and the Misdreavus's corner
rows('~', (18, 11, 19), (19, 9, 21), (20, 8, 22), (21, 8, 23), (22, 8, 23), (23, 9, 22), (24, 10, 21))              # the first, which you can't see
rows('.', (24, 13, 17), (25, 13, 17), (26, 14, 16)); rows('.', (20, 8, 9), (21, 8, 10), (22, 8, 9))                 # the sill you come in on, and the ledge
floor = d.g != '#'
COVER = d.text()
h = Sketch(W, H, 57, rock('slate'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='slate', ground=[[K.P1('T_f0'), K.P1('T_f1')], [K.P1('T_f2'), K.P1('T_f0')]], ease=False)
low = np.ones((H, W), int); low[:18] = 2; low[:14] = 3; low[:10] = 4
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 7)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x]), int(low[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:30])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('S_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(1, 14 + i, 26, K.P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 27, (K.P1('S_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(13, 9, 5, 1, 'slate'); h.flight(13, 13, 5, 1, 'slate'); h.flight(13, 17, 5, 1, 'slate')
h.planks(14, 18, 16, 23, 'pier'); h.planks(10, 21, 13, 22, 'pier')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- a lamp at every landing, and where the fourth one was
h.raws += [(2, x, y, K.P1('cv_walllamp')) for x, y in ((11, 7), (12, 11), (18, 15))]; P(('pf_glow', 19, 20))
# ---- the top, where they built across it; the niche; the corner; the ledge
P(('nr_ruin', 14, 5), ('nr_col', 12, 6), ('pf_logbench', 18, 10), ('hb_cask', 20, 10), ('hb_cask', 21, 10), ('hb_barrel2', 19, 11), ('nt_boulder', 18, 7)); one('nt_rocks_s2', (13, 7), (17, 8)); one('nt_rocks_s0', (16, 7)); one('mn_wax', (10, 15), (11, 14)); one('nt_fern1', (9, 20), (8, 22)); one('nt_fern0', (9, 22))
L = h.life
L('LANTURN', 20, 21, 'swims', [(20, 21), (21, 22), (19, 23), (18, 20)], why='the light at the bottom of the stair.  It goes up and down the drowned steps as if it were keeping them')
L('CHINCHOU', 21, 20, 'swims', [(21, 20), (22, 22), (20, 23)], why='follows the Lanturn'); L('CHINCHOU', 18, 22, 'swims', [(18, 22), (19, 21), (18, 19)], why='follows the Lanturn, a turn behind')
L('MISDREAVUS', 10, 16, 'stands', face='right', why='sings down the stair, to hear it come back off the water'); L('GOLBAT', 15, 8, 'sleeps', face='down', why="hung up at the top, which is the only part that's dry all the way through")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
