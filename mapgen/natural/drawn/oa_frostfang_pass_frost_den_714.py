"""The Whistle (714): the hole in the middle of the Frostfang summit.
What it is: the wind made the hall upstairs, and it made this on the way.  It's a pipe.  The wind comes in at the top right and goes out at the bottom left, and it's been doing it so long that the pipe's
as smooth as the inside of a flute.  On a bad day they can hear it in the Hoarwood.
The big thing: the pipe, bending twice, with the floor polished down the middle of it where the wind runs; and the Chimecho hung in a row along the roof of it, all of them leaning the same way.  It's them you hear.
Who's here: the Chimecho.  Two Chingling in the round pocket up the steps, out of the draught, who've only got the rattle so far.  And a Frosmoth that's trying to get back up the pipe: it's flying as hard as it can,
and it's staying exactly where it is.
Small places: the three pockets the wind's scoured out on the outside of the bends, each with what it's dropped there; the snow lying in a tail behind every corner; the slot at the far end, too narrow for you,
where it gets out.  1 the pipe, 2 the Chinglings' pocket."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Whistle"
MOVED = {(31, 7): (27, 3), (28, 10): (19, 7), (25, 7): (4, 12)}                # a candy in the first pocket; an ether up with the Chingling; and the herb in the last one, round behind the boulder
W, H = 38, 30
d = Canvas(W, H, '#')
def rows(k, *r):
    for y, a, b in r: d.g[y, a:b + 1] = k
# ---- the pipe, row by row: in at the top right, along, and out at the bottom left.  It's the same width all the way, which nothing else in the mountain is
rows('.', (2, 35, 36), (3, 33, 36), (4, 31, 35), (5, 29, 33), (6, 28, 31), (7, 27, 30), (8, 26, 29), (9, 25, 28), (10, 24, 27), (11, 22, 26), (12, 12, 25), (13, 10, 24), (14, 9, 22), (15, 8, 12), (16, 7, 10), (17, 6, 9), (18, 5, 8), (19, 4, 7), (20, 4, 6), (21, 3, 5), (22, 3, 4))
rows('.', (2, 25, 26), (3, 24, 27), (4, 24, 27), (5, 26, 28))                                                      # the first pocket, just inside the mouth, where it eddies
rows('.', (6, 15, 18), (7, 14, 19), (8, 14, 19), (9, 15, 18), (10, 16, 17), (11, 16, 17))                          # the Chinglings', up its step, out of the draught
rows('.', (9, 5, 7), (10, 4, 8), (11, 4, 8), (12, 4, 9), (13, 6, 9))                                               # the last, on the outside of the second bend
rows('.', (15, 17, 22), (16, 17, 22), (17, 17, 21), (18, 18, 21), (19, 18, 20), (20, 18, 20), (21, 18, 20), (22, 18, 20), (23, 18, 20), (24, 18, 20), (25, 18, 20), (26, 18, 20))      # the hole it's knocked in the outside of the first bend, which is how you got in
floor = d.g != '#'
# ---- snow, in a tail behind every corner, and a good deal of it in the hole
rows('=', (15, 18, 21), (16, 17, 21), (17, 17, 20), (18, 18, 20), (19, 18, 19), (20, 18, 19)); rows('=', (2, 25, 26), (3, 24, 26), (4, 24, 25)); rows('=', (9, 5, 6), (10, 4, 6), (11, 4, 5)); rows('=', (6, 15, 16), (7, 14, 16), (8, 14, 15)); rows('=', (20, 4, 5), (21, 3, 5), (22, 3, 4))
COVER = d.text()
h = Sketch(W, H, 57, rock('basalt'), "0-29| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'wf_s')], steps='basalt', ground=[[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]], ease=False)
low = np.ones((H, W), int); low[:11, 12:21] = 2
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 5)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x]), int(low[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:30])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(1, 18 + i, 26, K.P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (K.P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
h.flight(16, 10, 2, 1, 'basalt')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- nothing lies in the pipe.  What it was carrying is in the pockets
P(('nt_boulder', 5, 11), ('nt_boulder', 21, 15)); one('nt_rocks_s0', (26, 4), (18, 8), (7, 10)); one('nt_rocks_s1', (25, 5), (17, 16), (8, 12)); one('nt_rocks_s2', (16, 8), (27, 4), (6, 13), (20, 17))
# ---- the wind itself
one('fw_gust0', (34, 3), (30, 6), (26, 10), (20, 13), (13, 13), (9, 15), (6, 18)); one('fw_gust1', (32, 5), (28, 8), (23, 12), (17, 12), (11, 14), (7, 17)); one('fw_gust2', (35, 4), (29, 7), (24, 11), (15, 13), (10, 14), (5, 20))
L = h.life
for x, y in ((30, 5), (28, 7), (26, 9), (23, 11)): L('CHIMECHO', x, y, 'stands', face='left', why="hung from the roof of the pipe with the rest of them, leaning the way it blows.  It's them you hear")
L('CHINGLING', 17, 7, 'stands', face='down', why="up out of the draught, learning it.  So far it's only got the rattle"); L('CHINGLING', 16, 8, 'grazes', why="the other one: jumps, to see if that's how it's done")
L('FROSMOTH', 8, 17, 'flies', [(8, 17), (9, 16)], face='up', why="trying to get back up the pipe.  It's flying as hard as it can and staying exactly where it is")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
