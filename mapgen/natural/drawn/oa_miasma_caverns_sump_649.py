"""The Swallet (649): the hole in the lump of rock at the foot of the Miasma Caverns, by the west fall.
What it is: where it all goes.  The two falls upstairs come in through the wall here, run ten yards, and go down a crack in the floor that nobody's heard the bottom of.
The big thing: the crack.  It goes from one side of the cave to the other, and the only way over is a slab that came off the roof and landed across it.  You stand on the near side and look at two rivers
               going in.
Who's here: whoever can't leave it alone.  A Trubbish that dropped something in and is waiting to hear it land.  An Ariados with a line down it.  A Grimer that got as far as the edge a year ago and
               is still, slowly, going over.  And a Golbat, the only one that's been down; it doesn't go down any more.
Small places: the heap of pebbles on the near side, for throwing; the spur you can walk out on, and the stone at the end of it that didn't go in; the flat between the rivers, where things wash up.
3 the floor on both sides; the crack hasn't got a number.
Art to ask for: a fallen roof slab, 4 by 9, lying across a drop (the way over is plain floor between two rock edges); spray for the foot of a fall into nothing, 2 by 2."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Swallet"
MOVED = {(25, 7): (19, 18), (7, 10): (12, 6), (21, 9): (26, 15)}                        # the candy by the pebbles, put down to free a hand; the scale where things wash up; the stone on the end of the spur
W, H = 34, 26
d = Canvas(W, H, '#')
NORTH = d.area('.', (5, 7), (6, 5), (12, 5), (14, 6), (19, 5), (27, 5), (29, 7), (29, 10), (18, 10), (18, 9), (5, 9))                                   # the flat the rivers cross
SOUTH = d.area('.', (5, 15), (12, 15), (12, 16), (22, 16), (22, 17), (29, 17), (29, 19), (26, 21), (8, 21), (5, 19)); d.g[21:23, 16:19] = '.'            # the near side, and the way in
d.g[8:17, 14:18] = '.'                                                                                                                                 # the slab
d.g[14:18, 25:28] = '.'                                                                                                                                # the spur
for x0, x1 in ((8, 10), (21, 24)): d.g[5, x0 - 1] = d.g[5, x1] = '#'                                                                                       # each river comes in by a slot of its own
floor = d.g == '.'
SKY = Canvas(W, H, '.'); SKY.area('#', (4, 9), (18, 9), (18, 10), (30, 10), (30, 17), (22, 17), (22, 16), (12, 16), (12, 15), (4, 15)); SKY = (SKY.g == '#') & ~floor
# ---- the rivers
for x0, x1 in ((8, 10), (21, 24)): d.g[0:12, x0:x1] = '~'
for x0, y0, x1, y1 in ((6, 6, 7, 7), (10, 5, 11, 7), (19, 6, 20, 8), (24, 6, 26, 8), (12, 7, 13, 7)):                                                 # wet, where they splash
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if d.g[y, x] == '.': d.g[y, x] = '='
d.g[7:18, 15:17] = '_'                                                                                                                                 # the slab's own stone, with an end on each side
COVER = d.text()
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Hung(W, H, 58, rock('bone'), "0-25| 0", COVER, {}, water=('auto', 'Lock Water', 'pf'), roads=[('patch', 'S_floorpatch_'), ('patch', 'L_floorpatch_')], steps='bone', ground=G4, ease=False)
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 3, np.minimum(3 + far, 6))
# ---- the far wall of the crack goes down three lines where you can see it, and one where the slab leans on it
for x in range(5, 29):
    top = 9 if x < 18 else 10; n = min(2, 13 - x if x < 14 else x - 18, x - 4, 29 - x)
    for k in range(max(0, n)): h.ht[top + k, x] = 2 - k; SKY[top + k, x] = False
# ---- and the rivers come in down the back wall, each in a slot of its own
for x0, x1 in ((8, 10), (21, 24)): h.ht[0:5, x0:x1] = np.array([6, 6, 6, 5, 4])[:, None]; h.ht[5, x0 - 1] = h.ht[5, x1] = 4
h.sky = SKY; h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor & ~SKY
print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(floor & (h.ht != 3))][:20])
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & ~SKY & (far > 3)):
        if far[y, x] > 4 or (int(x), int(y)) not in h.pieces: L[0, y, x], L[1, y, x] = K.P1('S_m%d%s' % (min(3, (int(far[y, x]) - 4) // 2), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late; h.raws += [(z, x, 23, (K.P1('S_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
MIST = K.STAMPS['lm_steam0']['layers']
h.iron = [(2, x, y + j, int(next(v for v in (MIST[z][j][0] for z in (2, 1, 0)) if v))) for x, y in ((8, 11), (9, 12), (21, 12), (23, 12), (22, 13)) for j in (0, 1)]          # what comes back up
# ---- the near side: pebbles for throwing, two posts somebody thought would help, and the last lamp
P(('nt_pebbles', 20, 17), ('cv_post', 14, 17), ('cv_post', 17, 17), ('gl_lamp', 13, 18), ('nt_boulder', 6, 18), ('S_stal', 27, 19), ('S_stal', 9, 20), ('nt_fern1', 19, 20), ('nt_fern1', 15, 20))
one('nt_rocks_s2', (18, 18), (21, 19)); one('nt_rocks_s0', (20, 19), (8, 17)); one('nt_rocks_s1', (21, 18), (24, 19)); one('S_rubble0', (11, 18), (23, 18), (26, 20)); one('S_rubble1', (7, 19), (16, 19))
# ---- the far side: what washes up
P(('nt_log', 12, 5), ('cs_wrock0', 8, 6), ('cs_wrock1', 22, 7), ('S_stal', 6, 5), ('S_stal', 27, 6), ('cv_wrack', 18, 6), ('S_stal', 17, 5)); one('S_rubble0', (13, 6), (26, 7)); one('S_rubble1', (19, 5), (11, 7))
L = h.life
L('TRUBBISH', 9, 16, 'stands', face='up', turns=False, why='dropped something in, and is waiting to hear it land.  It does not look round; it might miss it')
L('ARIADOS', 23, 18, 'stands', face='up', why='has a line down it, as far as line goes.  Nothing yet')
L('GRIMER', 10, 7, 'stands', face='down', why='got to the edge a year ago, and is still going over, a little at a time')
L('GOLBAT', 7, 12, 'flies', [(24, 14), (12, 13), (28, 13)], why='the only one who has been down.  It does not go down any more, it only goes across')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
