"""Sovereign's Ascent, 2F (885).
1. What it is: where the Glassfall came in.  One afternoon in AF 290 the light got through the west wall, and it did what light does in a prism: it cracked the floor and it came out in colours.
2. The one big thing: the crack.  It starts at the tear and goes across the kings' own hall like a crack across a plate, so there are three pieces of floor now, and a door on each.  Both sides of it still fit.
3. What says so: every crystal is the colour of its angle from that door, red at the top and pink at the bottom.  The floor's burnt from there outwards, but not behind anything that was standing; there the stone's still white.
4. How you get over.  The piece you come up on has a plank bridge to the piece with the tear, and there's the west lever.  The kings' causeway goes to the rest, with the three gates across it, and there's nothing either side of
   it but down.  The old iron bridge from the tear's piece to the middle is in the crack.  From the summit's side it's the east lever.  (The lead's ruling, 2026-12-31: a lever on each side, no way round the gates.)
5. Who lives here: the ones who like the noise it makes.
Heights: 1 the three pieces, 4 the hall under the summit.  The crack hasn't got a bottom.
Kit only, by the rule of 2026-12-31: the crack is the tools' Hung brush, the dark stone its Dyed list, the spans its iron list; steps are flight, ways out are mouth."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 38; P1 = K.P1


d = Canvas(W, H, '#'); M = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda *p: d.area('.', *p)
# ---- the tear's piece
R((1, 18), (4, 18), (5, 14), (9, 12), (15, 13), (17, 18), (17, 32), (12, 33), (7, 31), (4, 29), (4, 21), (1, 21))
# ---- the piece you come up on
R((14, 25), (30, 24), (36, 31), (36, 35), (29, 36), (26, 38), (24, 38), (20, 38), (17, 36), (15, 33))
# ---- the middle, and the east gallery
R((14, 13), (31, 13), (36, 11), (42, 12), (42, 22), (41, 23), (41, 30), (38, 33), (32, 32), (28, 26), (14, 25))
# ---- the hall under the summit
R((6, 12), (8, 8), (13, 5), (20, 5), (21, 4), (24, 4), (25, 5), (34, 4), (38, 7), (38, 12), (30, 15), (10, 15))
# ---- the crack
c = lambda w, *p: d.run("'", w, *p)
c(4, (3, 13), (7, 11), (11, 12.5), (14, 17), (15, 23)); c(4, (15, 23), (14, 27), (15, 31), (13, 36)); c(4, (15, 23), (20, 23), (26, 24), (29, 25), (31, 28), (34, 32), (35, 36))
d.area('.', (20, 19), (25, 19), (25, 28), (20, 28)); d.area('.', (12, 8), (17, 8), (17, 12), (13, 12), (13, 11), (12, 11)); d.area('.', (8, 16), (12, 16), (12, 19), (8, 19))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(3, (22, 38), (22, 28)); r(3, (22, 11), (22, 4))
COVER = d.text()
h = Hung(W, H, 57, rock('chalk'), "0-37| 1", COVER.replace("'", '.'), {}, water=('auto', 'Sea Cave', 'pf'), roads=[('street', 'pale')], steps='chalk', ground=int(rock('chalk')['rock']['c']), hedge='night', ease=False)
h.sky = d.g == "'"; h.ridges = True; opened = d.g != '#'
edge(h, 4, (0, 12), (32, 9)); edge(h, 3, (0, 13), (33, 10)); edge(h, 2, (0, 14), (34, 11))
h.ht[M((1, 15), (3, 14), (9, 13), (16, 18), (16, 33), (3, 33)) & ~h.sky] = 1
iy, ix = ND.distance_transform_edt(~opened, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~opened, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
tall = np.full((H, W), 2); tall[:8] = 3; tall[30:] = 1
h.ht = np.where(opened, h.ht, h.ht[iy, ix] + np.minimum(far, tall)); h.settle(); h.wild[:] = False; h.rocky = ~opened
h.flight(21, 12, 3, 3, 'chalk'); h.flight(35, 9, 3, 3, 'chalk')
h.keep(885, (21, 24, 23, 24))                                                                         # the three gates' own squares, as they were
# ---- what the light did to the stone: glass by the tear, dark past that, and white where it had run out
NIGHT = M((-1, 8), (7, 7), (9, 10), (13, 10), (12, 13), (17, 14), (15, 16), (19, 17), (16, 19), (21, 22), (16, 23), (18, 27), (14, 27), (14, 32), (10, 31), (8, 36), (5, 33), (-1, 36))
SLATE = M((-1, 0), (6, 2), (10, 5), (17, 3), (15, 8), (25, 8), (21, 11), (30, 13), (24, 15), (33, 18), (26, 20), (34, 24), (27, 24), (31, 29), (24, 27), (25, 33), (19, 30), (18, 38), (-1, 38))
DARK = P1('L_m3a'); edgy = ~opened | (ND.minimum_filter(np.where(h.sky, -9, h.ht), 3) < h.ht)
h.dyed = [(NIGHT & edgy, 'night'), (SLATE & edgy, 'slate')]
def late(L, was=h.late):
    was(L)
    for y, x in np.argwhere(~opened):
        n = int(far[y, x] - tall[y, x])
        if n >= 1: L[:, y, x] = P1('L_m%d%s' % (min(3, n - 1), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0, 0
    for y, x in np.argwhere(L[0] == 0): L[0, y, x] = DARK                                             # the crack is dark all the way down: the game has a sunset behind this map, and it mustn't show through the floor
h.late = late
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the plank bridge, and what's left of the iron one: a bit on each side
h.iron = span = []; DEEP = P1('L_floorpatch_00')                                                                 # as dark as the crack, but it bears: the build takes see-through boards off anything solid
for x in range(11, 18):
    for j, n in enumerate(('n', 'm', 's')): span += [(0, x, 28 + j, DEEP), (1, x, 28 + j, P1('fw_bridge_%s%d' % (n, x % 2))), (2, x, 28 + j, 0)]
for x in (11, 12, 13, 16, 17, 18, 19):
    for y in (20, 21): span += [(0, x, y, DEEP), (1, x, y, P1('lm_grate')), (2, x, y, 0)]
# ---- the floor's burnt, from the tear outwards.  Behind the brazier, and behind what's left of the columns, it isn't: that's their shadow
BURNT = M((-1, 8), (8, 7), (13, 5), (19, 5), (22, 8), (20, 11), (26, 12), (31, 13), (29, 15), (36, 16), (33, 18), (39, 19), (34, 21), (36, 24), (31, 23), (29, 26), (26, 25), (28, 30), (25, 29), (27, 34), (23, 33), (21, 35), (17, 34), (15, 33), (-1, 35))
SHADE = M((23, 17), (36, 16), (36, 19), (23, 19)) | M((20, 15), (31, 12), (31, 14), (20, 16)) | M((25, 30), (31, 33), (30, 35), (25, 31)) | M((15, 9), (23, 7), (23, 9), (15, 10))
CHAR = M((-1, 15), (6, 15), (9, 17), (8, 19), (11, 20), (8, 21), (9, 23), (6, 24), (-1, 24))
h.roads.insert(0, (('patch', 'S_floorpatch_'), h.two(BURNT & ~SHADE))); h.roads.insert(1, (('patch', 'L_floorpatch_'), h.two(CHAR)))
# ---- up to the summit, and down to where you came from
h.flight(21, 4, 3, 2, 'chalk'); [h.mouth(x, 3) for x in (21, 22, 23)]; h.flight(21, 36, 3, 2, 'chalk')
# ---- the tear
for i, y in enumerate((18, 19, 20)): h.tile('lm_veil%d' % i, (4, y), (2, y)); h.tile('lm_veil%d' % ((i + 1) % 3), (3, y))
h.tile('lm_bleed0', (6, 18), (8, 21), (5, 22)); h.tile('lm_bleed1', (7, 19), (5, 17)); h.tile('lm_bleed2', (6, 20), (9, 19))
# ---- the colours.  I say where they stand; what colour they are is their angle from the tear
FAN = ((-50, 'red'), (-38, 'orange'), (-24, 'yellow'), (-8, 'green'), (6, 'teal'), (20, 'blue'), (42, 'purple'), (91, 'pink'))
def cr(*at):
    """t a tall one, e a small one, c a cluster; y is the row it stands on"""
    for k, x, y in at: a = np.degrees(np.arctan2(y - 19, max(x - 4, .1))); h.put('cr_%s_%s' % (next(n for m, n in FAN if a < m), k), x, y - (k != 'c'))
cr(('t', 9, 9), ('e', 10, 8), ('t', 11, 6), ('c', 12, 7), ('t', 14, 6), ('e', 13, 11), ('c', 15, 11), ('t', 17, 6), ('c', 18, 6), ('t', 17, 11), ('e', 19, 11), ('t', 27, 6), ('c', 26, 7), ('t', 27, 11), ('e', 26, 11), ('t', 31, 6), ('e', 32, 6), ('c', 34, 7))
cr(('t', 17, 17), ('e', 16, 16), ('c', 18, 16), ('t', 19, 23), ('t', 25, 16), ('e', 26, 16), ('c', 29, 16), ('t', 40, 13), ('e', 41, 14), ('t', 41, 18), ('c', 40, 18), ('t', 40, 22), ('e', 39, 24), ('t', 40, 28), ('c', 40, 26), ('t', 37, 31), ('e', 36, 30), ('c', 38, 31), ('t', 28, 21), ('e', 29, 21), ('t', 33, 24), ('e', 32, 23), ('t', 34, 14), ('c', 35, 15), ('e', 38, 19), ('c', 37, 19), ('c', 34, 28), ('e', 35, 29))
cr(('t', 19, 27), ('e', 18, 28), ('t', 25, 27), ('c', 26, 28), ('t', 28, 30), ('e', 28, 32), ('t', 28, 34), ('c', 27, 35), ('t', 18, 31), ('e', 17, 33))
cr(('t', 5, 16), ('t', 5, 23), ('e', 5, 25), ('c', 6, 24), ('t', 6, 30), ('e', 7, 31), ('c', 8, 30), ('e', 10, 31))
# ---- the kings' hall, what's left of it
P(('fw_brazier', 22, 18), ('nr_col', 19, 15), ('nr_col', 24, 29), ('nr_colfall', 26, 17), ('fw_brazier', 19, 33), ('fw_brazier', 25, 33), ('lm_banner', 19, 5), ('lm_banner', 25, 5)); h.tile('S_rubble0', (20, 18), (27, 18), (25, 31), (8, 25), (31, 17)); h.tile('S_rubble1', (18, 18), (9, 20), (20, 30), (33, 20))
P(('x_boulder_grey', 38, 22), ('x_boulder_grey', 34, 6), ('x_boulder_grey', 33, 15)); h.tile('S_rubble0', (37, 24), (36, 7), (32, 17), (34, 21)); h.tile('S_rubble1', (40, 24), (35, 27), (30, 7))
def L(*a, **k): h.life(*a, **k)
L('GEODUDE', 12, 20, face='right', why="they were half way over when it went, one each way"); L('GRAVELER', 17, 20, face='left', why="waves")
L('ESPEON', 7, 20, 'sleeps', face='left', why="it's the best light there's ever been"); L('UMBREON', 29, 18, face='right', turns=False, why="lies in the brazier's shadow, and it's white, and it's furious")
L('KECLEON', 28, 10, face='down', why="picks a crystal, goes the colour of the one next to it"); L('KRICKETUNE', 7, 28, face='right', why="came for the Cantor's lessons.  Holds the note"); L('KRICKETOT', 8, 29, face='up', why="holds a different one")
L('JANGMOO', 32, 21, face='right', why="shakes its scales and something across the hall shakes back"); L('JANGMOO', 34, 21, face='left', why="thinks that was her"); L('KOMMOO', 37, 14, face='left', why="hers.  Taught them the tune")
L('MAMOSWINE', 27, 30, 'sleeps', face='left', why="heard the gates were shut, and lay down to wait"); L('LUCARIO', 17, 9, 'sleeps', face='down', why="is listening for the one that's flat")
L('STARMIE', 29, 8, face='down', turns=False, why="in time with it"); L('BRONZOR', 38, 26, face='left', turns=False, why="has the same crack in it")
if __name__ == '__main__': h.paint()
