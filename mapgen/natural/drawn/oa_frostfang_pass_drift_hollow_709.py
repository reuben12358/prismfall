"""Top Step (709): the hole in the south-east corner of the Frostfang summit.
What it is: Crabrawler want one thing, which is to be standing higher than the next Crabrawler.  They came up the mountain for that.  When the mountain ran out they started on the inside of it.
The big thing: the steps.  Five ledges, each one punched out of the rock above the last and each one smaller, to and fro up the inside of the summit; and whoever's on the top one is the only one who's stopped.
Who's here: the one on top, who got so cold up there that it turned into a Crabominable, and hasn't noticed that this means it's won.  Under it, the queue: one on the fourth, two on the second settling which
of them goes up next, and at the bottom one that's given up for the day.
Small places: what came down when each step was made, lying under it; the snow that blows in at the door and gets no further than the bottom; the prize, which is on the top step because everything ends up there.
1 the floor, and one more for every step, to 5."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Top Step"
MOVED = {(21, 8): (15, 7), (11, 9): (4, 14), (12, 14): (16, 1)}                 # a candy on the third step; an ether in the corner of the second, behind what fell; and the Metal Coat on the top one
W, H = 30, 26
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((11, 17), (19, 17), (22, 19), (21, 22), (17, 22), (17, 24), (14, 24), (14, 22), (10, 22), (8, 20), (8, 17))                # the floor
R((4, 12), (8, 11), (13, 12), (13, 16), (10, 17), (8, 17), (8, 16), (5, 16), (4, 14))                                       # the second
R((11, 8), (16, 7), (21, 8), (22, 11), (13, 11), (13, 12), (11, 12))                                                      # the third
R((17, 5), (23, 5), (24, 7), (22, 8), (20, 8), (17, 7))                                                                    # the fourth
R((16, 1), (20, 1), (20, 5), (18, 5), (18, 4), (16, 4))                                                                    # the top
floor = d.g != '#'
d.area('=', (14, 24), (17, 24), (17, 22), (20, 21), (21, 19), (19, 18), (16, 19), (13, 18), (11, 20), (12, 22), (14, 22), on='.')
COVER = d.text()
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_'), ('patch', 'wf_s')], steps='basalt', ground=[[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]], ease=False)
step = Canvas(W, H, '1')
for v, p in (('2', ((3, 10), (14, 10), (14, 16), (3, 16))), ('3', ((10, 6), (23, 6), (23, 11), (14, 11), (14, 12), (10, 12))), ('4', ((16, 4), (25, 4), (25, 8), (16, 8))), ('5', ((15, 0), (21, 0), (21, 5), (15, 5)))): step.area(v, *p)
low = step.g.astype(int)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 8)); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x]), int(low[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:30])
def late(L, was=h.late):                                                                                 # past the last line of the wall it's dark
    for y, x in np.argwhere(~floor & (far > 4)):
        if far[y, x] > 5 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('L_m%d%s' % (min(3, (int(far[y, x]) - 5) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(1, 14 + i, 22, K.P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (K.P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(8, 15, 2, 1, 'basalt'); h.flight(11, 11, 2, 1, 'basalt'); h.flight(20, 7, 2, 1, 'basalt'); h.flight(18, 4, 2, 1, 'basalt')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- what came down, under where it came from
P(('nt_boulder', 10, 16), ('nt_boulder', 5, 12), ('nt_boulder', 16, 9), ('nt_boulder', 9, 19)); one('nt_rocks_s0', (13, 17), (22, 6), (12, 13)); one('nt_rocks_s1', (13, 9), (19, 19))
one('nt_rocks_s2', (12, 16), (7, 14), (18, 8), (21, 5), (17, 3)); one('nt_rocks_s1', (9, 17), (4, 12), (12, 8), (19, 2))
one('fw_drift1', (12, 20), (18, 21)); one('fw_drift0', (17, 19)); one('fw_tracks1', (15, 20), (16, 20), (14, 21))
L = h.life
L('CRABOMINABLE', 18, 1, 'stands', face='down', turns=False, why="on the top step, with its arms up.  It's won, and nobody's told it")
L('CRABRAWLER', 22, 5, 'stands', face='left', why='second from the top, and looking at the top'); L('CRABRAWLER', 18, 10, 'stands', face='right', why='getting its breath back for the fourth')
L('CRABRAWLER', 8, 13, 'stands', face='right', why='settling who goes up next'); L('CRABRAWLER', 10, 13, 'stands', face='left', why='settling who goes up next: neither of them has, in a week')
L('CRABRAWLER', 20, 18, 'sleeps', face='down', why="has given up for the day.  It'll be back at the bottom of the queue tomorrow")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
