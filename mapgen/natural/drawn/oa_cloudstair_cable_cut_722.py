"""Cloudstair Cable Cut (722): the tunnel mouth by the hoist, half way up the Cloudstair.  It keeps its name: the plate by the door says it.
What it is: the lift that goes up the Cloudstair has a counterweight, and the counterweight has to go somewhere when the lift comes down.  Zenith Transit cut this for it.  Anchor 4A's on the left of the shaft
and 4B's on the right.  The plate says to inspect the tension pins after frost.
The big thing: the shaft, and the weight hanging in it.  You can't get to the weight.  Nobody can: the plank for going across is over by the wall, with dust on it.
Who's here: a Swellow, who built on top of the weight in the spring and has gone up and down the mountain with it forty times a day since.  Two Taillow who've never known the floor to stay still.  The other
Swellow, coming in with something for them.  That's why nobody's been across to look at pin 4B.  Also a Noibat over the sump, and a Minior that came through the roof and hasn't been reported either.
Small places: the two anchors and their pins; the generator; the sump, down its step, where the frost-melt goes; the plank.
2 the floor, 1 the sump.
Art to ask for: a counterweight, 4 by 2, a block of iron on two chains (I've laid steel floor plates in the shaft for it); a rail to go down the sides of a shaft, 1 by 1 (the kit's only runs east and west)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
MOVED = {(13, 7): (9, 20), (6, 11): (22, 17), (21, 10): (22, 21)}               # a candy by the generator; a revive in with the stores; and the fang down in the sump, round the far side of the water
W, H = 30, 30
d = Canvas(W, H, '#')
def rows(k, *r):
    for y, a, b in r: d.g[y, a:b + 1] = k
rows('.', *[(y, 12, 17) for y in range(9, 15)])                                 # the shaft.  Somebody cut it with a rule
rows('.', *[(y, 7, 22) for y in range(15, 19)], *[(y, 7, 17) for y in range(19, 22)], *[(y, 18, 22) for y in range(19, 22)])         # the gallery, and the sump in the corner of it
rows('.', *[(y, 13, 17) for y in range(22, 27)])                                # the way in
floor = d.g != '#'
rows('~', (20, 19, 21), (21, 19, 21))
rows('_', (15, 9, 20), (16, 9, 20), *[(y, 14, 16) for y in range(17, 26)])      # where boots go: along the rail, and to the door
COVER = d.text()
h = Sketch(W, H, 57, rock('chalk'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale')], steps='chalk', ground=[[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]], ease=False)
low = np.full((H, W), 2); low[19:23, 18:] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 6)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x]), int(low[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:30])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(1, 14 + i, 26, K.P1('st_chalk%d' % i)) for i in range(3)] + [(z, x, 27, (K.P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(19, 18, 2, 1, 'chalk')
# ---- nothing under the shaft; the weight in it, on its chains; and the rail along the front
VOID = ((0, 1, 0, 2, 0, 0), (0, 0, 0, 0, 3, 0), (2, 0, 0, 0, 0, 1), (0, 0, 3, 0, 0, 0), (1, 0, 0, 0, 2, 0), (0, 0, 1, 0, 0, 0))
for j, r in enumerate(VOID):
    for i, v in enumerate(r): h.raws += [(0, 12 + i, 9 + j, K.P1('lm_void%d' % v)), (1, 12 + i, 9 + j, 0), (2, 12 + i, 9 + j, 0)]
h.raws += [(1, x, y, K.P1('Q_f%d' % k)) for x, y, k in ((13, 11, 0), (14, 11, 3), (15, 11, 3), (16, 11, 0), (13, 12, 3), (14, 12, 2), (15, 12, 2), (16, 12, 3))] + [(2, x, y, K.P1('cv_chain')) for x in (13, 16) for y in (9, 10)]
h.raws += [(2, 12 + i, 14, K.P1('lm_railing_' + 'wmmmme'[i])) for i in range(6)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
h.raws += [(2, 14, 11, K.P1('cv_nest'))]
# ---- 4A and its pins, 4B and its pins
one('lm_gearbox', (11, 15), (18, 15)); one('lm_bollard', (8, 15), (9, 15), (10, 15), (19, 15), (20, 15), (21, 15))
# ---- what runs it, what they left, and the plate
P(('lm_gen', 7, 17), ('hb_plank', 8, 21), ('hb_crates4', 19, 16), ('hb_barrel2', 22, 15), ('pf_signpost', 13, 23), ('pf_lantern', 17, 21)); one('lm_junction_on', (7, 16)); one('lm_cable_h', (9, 18), (10, 18)); one('lm_cable_v', (11, 16), (11, 17)); one('lm_cables', (11, 18)); one('lm_grate', (18, 21))
one('nt_rocks_s2', (11, 20), (9, 19)); one('nt_rocks_s0', (12, 19)); one('mn_dust0', (9, 21), (10, 21))
L = h.life
L('SWELLOW', 15, 11, 'stands', face='down', turns=False, why="on the nest she built on top of the counterweight.  She's been up and down the mountain with it forty times a day since the spring")
L('TAILLOW', 13, 12, 'stands', face='right', why="hatched on the weight: it's never known the floor to keep still"); L('TAILLOW', 15, 12, 'stands', face='up', why='the other one')
L('SWELLOW', 15, 20, 'flies', [(15, 20), (15, 16), (16, 12)], why='the other parent, in at the door and over the rail with something for them')
L('NOIBAT', 20, 20, 'flies', [(20, 20), (21, 21), (19, 21)], why='round and round over the sump, listening to it drip'); L('MINIOR', 10, 20, 'sleeps', face='down', why="came in through the roof one night.  Nobody's reported that either")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
