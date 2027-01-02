"""The Great Tree Roots (443).

ONE SENTENCE   It's a church with nothing in it that anybody made, so there has never been anything in it to find.
THE BIG THING  The root.  One root, as thick as a house.  It comes down out of the tree where the altar is, goes once round the chapel, and sets off down the hill to the door.  There's never been a lamp on the
               way up: you keep a hand on the root and it takes you.  It's on your left from the door; you go under it where it steps across the trail; it's on your right from there, round behind the east
               choir, and when it stops you've arrived.
HOW THEY BUILD They don't.  Root for the altar and the walls, moss for the carpet, mushrooms for candles, a spring for the font, an owl for the clock.  What's here that somebody made is all in the one
               corner that's meant to be looked at: a stone that says what used to be here, a table to sit at while you read it, and a lamp to read it by.
WHO            Whoever can keep quiet, and one that can't.
SMALL PLACES   1. the visitors' corner, and the knot the stone is about   2. the flowers.  They aren't where the stone says   3. the end of the root, by the door, and what's joined on to it
               4. the clearing half way up, where the trail's widest and then all at once isn't   5. the font
It's all on the one level.  The walls are the dark rock off the other games' sheet; the root is the root brush as it stands; the floor is earth."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 36
d = Canvas(W, H, '#'); F = lambda *p: d.area('.', *p)
# ---- the chapel, under the tree itself
F((8, 9), (9, 7), (11, 5.5), (14, 5), (16, 7), (23, 7), (25, 5), (29, 5), (31, 7), (32, 10), (31, 12), (28, 13), (12, 13), (9, 12), (8, 11))
# ---- the trail down, the clearing off to one side of it, and the way under the root
F((18, 13), (22, 13), (22, 22), (18, 22)); F((15, 15.4), (18, 15), (18, 19), (15, 19))
# ---- the hall, and the door
F((3, 23), (4, 20), (6, 20), (11, 20.5), (14, 21), (18, 21.5), (22, 21.5), (25, 21.5), (28, 20), (33, 19.5), (36, 21), (37, 25), (36, 28), (33, 30), (29, 31.5), (22, 32), (22, 35), (18, 35), (18, 32), (12, 31.5), (8, 30), (4, 28))
# ---- the spring
for y, x0, x1 in ((21, 31, 33), (22, 30, 35), (23, 29, 35), (24, 29, 34), (25, 29, 30)): d.g[y, x0:x1 + 1] = '~'                      # by hand, a row at a time: a pool, not a tank
# ---- moss: up the middle of the chapel, where a carpet would be; down the trail, and out at the bottom of it; and grass, the only grass, by the water
M = lambda k, *p: d.area(k, *p, on='.')
M('_', (18.2, 8), (21, 8), (23, 9), (23.4, 10.6), (22, 11.4), (21.4, 12), (18.4, 12), (16.4, 11.6), (16, 10.4), (17.4, 9.2))                                   # the carpet
M('_', (15.4, 15.6), (18, 15), (19.4, 15.4), (19.6, 17), (18.6, 18.6), (16.4, 18.8), (15, 17.6)); M('_', (18, 20.6), (21, 20.2), (22, 21.4), (23.8, 22.6), (23.4, 24.6), (21.6, 26.2), (19.6, 25.6), (18, 26.2), (18, 22))   # the clearing; and under the root, where it's never walked on at the sides
M('=', (29.4, 25.4), (32, 25.8), (35, 25.2), (36.2, 27), (34.6, 29.2), (31.6, 29.8), (29, 28.2))
d.g[20:22, 34:36] = '#'                                                                                                        # the corner of the spring that a root's standing in
plan = d.g != '#'
# ---- the root.  Where it lies against the wall it keeps out of the floor; where it's out on the floor by itself the floor goes round it
rw = Canvas(W, H, '.'); rf = Canvas(W, H, '.')
rw.area('#', (14.6, -1), (24.4, -1), (23.6, 3), (22.2, 5.4), (20.8, 6.9), (18.2, 6.9), (16.8, 5.4), (15.4, 3))                           # down out of the tree, and it comes to a point: the altar
rw.run('#', 3, (22, 4), (25, 3), (29, 3.2), (32, 5.5), (33.5, 8.5), (33, 11.5), (30.5, 13.8), (26, 14.2), (23.6, 15.2), (23.4, 17.5), (23.4, 20))   # once round the chapel, and down the trail
rf.run('#', 3, (23.4, 19), (23.3, 21.8))                                                                                     # where it goes over
rf.run('#', 3, (16.6, 19.4), (16.4, 22), (16, 25)); rf.run('#', 2, (16, 25), (15.8, 28.6))                                   # and on down to the door, getting thinner
# ---- the others: the knot in the west, with two that feed it; one that leaves the big one and goes down to drink; ends that stick out of the walls
for y, a, b in ((19, 6, 9), (20, 6, 10), (21, 6, 10), (22, 8, 10)): rf.g[y, a:b + 1] = '#'
rf.g[22, 6] = '#'; rw.run('#', 2, (-2, 15.5), (4, 18.5), (6.5, 19.6)); rw.run('#', 2, (11.5, 15), (9.6, 18), (8.6, 19.4))
rw.run('#', 2, (30.5, 14.5), (31.4, 17), (33, 19.2), (35.2, 21.6)); rw.run('#', 2, (-2, 31.5), (3, 30), (5.6, 29.6)); rw.run('#', 2, (3, 1), (7, 4.6), (8.8, 6.4)); rw.run('#', 2, (42, 31), (37, 30), (35, 29.4))
root = ((rw.g == '#') & ~plan) | (rf.g == '#'); d.g[root] = '#'; floor = d.g != '#'
COVER = d.text()
h = Rooted(W, H, 59, DARK, "0-35| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'wf_g'), ('patch', 'gp00_')], ground=K.P1('wf_e00'), ease=False)
far = lambda m: ND.distance_transform_cdt(np.pad(m, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
out = far(~floor); h.ht = np.where(floor, 0, np.minimum(out, 3)); h.root = root; h.settle(); h.over = root; h.flat = np.minimum(far(root), 2); h.wild[:] = False; h.rocky = ~floor; h.ridges = True
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & ~root & (out > 4)): L[:, y, x] = 0, 505, 0                                             # three lines of rock, and then it's dark
    was(L)
h.late = late; h.raws += [(2, int(x), int(y), 505) for y, x in np.argwhere(~floor)]                                           # the back of a root or a rock isn't a ledge to walk along
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the visitors' corner: the stone, the lamp, the table.  Nothing grows in it
one('cw_top', (5, 20)); one('cw_base', (5, 21)); P(('gl_lamp', 4, 20), ('gl_lamp', 13, 22))
h.raws += [(1, 11, 22, 1032), (1, 12, 22, 1041), (1, 11, 23, 1040), (1, 12, 23, 1041)]                                    # one table off the sheet's pair
# ---- the chapel.  Candles: two at the altar, and a few where the choirs stand
one('cv_fung1', (17, 7), (22, 7), (9, 10), (30, 8)); one('cv_fung0', (14, 12), (25, 12), (10, 7)); one('nt_fern1', (9, 8), (13, 6), (26, 6), (30, 11), (16, 12), (24, 7)); one('nt_bush1', (12, 6), (28, 5))
P(('pf_glow', 16, 7), ('pf_glow', 22, 7), ('pf_glow', 9, 10), ('pf_glow', 30, 8))
# ---- the trail
one('cv_fung0', (15, 16), (16, 15), (17, 17), (16, 18), (21, 27)); one('cv_fung1', (17, 16), (15, 17), (18, 29)); one('nt_fern1', (21, 13), (18, 23), (20, 30), (22, 24))      # a ring of them in the clearing
# ---- the spring, and the only flowers
P(('nt_azalea0', 34, 25), ('nt_azalea2', 29, 27), ('nt_lily', 28, 24), ('nt_reed1', 28, 22), ('nt_reed1', 36, 24), ('nt_lily', 34, 28)); one('gr_clover0', (32, 27), (30, 26)); one('gr_clover1', (32, 28), (31, 29))
# ---- rock that was here before the tree
P(('ak_rock2', 25, 28), ('nt_boulder', 7, 27), ('nt_stone_gl', 10, 29), ('nt_stone_gl2', 6, 27)); one('nt_rocks_s0', (23, 27), (13, 29), (9, 28)); one('nt_rocks_s1', (27, 22), (4, 24), (12, 27)); one('nt_rocks_s2', (5, 26), (24, 30))
# ---- who's here
L = h.life
L('HOOTHOOT', 22, 31, 'stands', face='left', why="is the clock. It tips its head over at the same minute every day, and that's dusk")
L('SUDOWOODO', 15, 30, 'stands', face='down', why="is the end of the root. It joined on a while ago, and everybody's hand goes over it on the way in")
L('VOLBEAT', 18, 27, 'flies', [(18, 28), (18, 26)], face='up', why="a light on the trail. It goes out when somebody comes down that it doesn't know")
L('VOLBEAT', 21, 16, 'flies', [(21, 15), (20, 16)], face='up', why="the next light up. It watches the first one")
L('ILLUMISE', 23, 12, 'flies', [(22, 12), (24, 11)], face='down', why="tells the two on the trail who's allowed a light")
L('CLEFABLE', 16, 16, 'stands', face='down', why="can hear a pin drop on the stair in the town. When it lifts its head, they stop singing")
L('WHISMUR', 14, 11, 'stands', face='right', why="on the end of the back row. Everybody here learned it in a whisper; it's the only one that found that easy")
L('CHATOT', 23, 8, 'stands', face='left', why="has all six verses by heart and will say them to anybody. It has never been allowed further than the door")
L('SHIINOTIC', 16, 8, 'stands', face='up', why="the one light that's always in. Look at it and you're asleep, so it's been asked to face the root")
L('AZUMARILL', 31, 23, 'swims', [(33, 23), (32, 22)], face='right', why="keeps the font. It lays its ears on the water to hear the bass come through")
L('CLEFFA', 33, 26, 'sleeps', face='left', why="asleep in the flowers. It couldn't tell you why here"); L('CLEFFA', 33, 27, 'sleeps', face='right', why="and so's this one")
L('FLOETTE', 33, 25, 'stands', face='down', why="has brought its own flower down to be with the others")
L('FOONGUS', 14, 21, 'stands', face='down', why="next to the real one, doing its impression")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
