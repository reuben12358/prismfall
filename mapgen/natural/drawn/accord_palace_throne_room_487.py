"""The Accord Palace, the Sovereign's Throne Room (487).
What it is: the floor's a chessboard and the country's on it.  You come in at the bottom, out of the south sea, and you have to walk across the whole of Velmora to get to the throne.
The big thing: that floor.  It's laid the way the map is: ice up in the left-hand corner, sand along the top, cinders down the right, and green in the middle with Crownhaven's gold ring round it.  In the south the light
squares are Zenith and the dark ones are Nadir, because they're the same place, one under the other.  Antumbra isn't on it anywhere.  There's a mirror in the corner.
And seven chairs.  They're all the same chair.  Each one's on its own land, and they all face the middle.
Then the steps, the wheel, and a seat with nobody in it.
Who's here: an Aegislash that was only ever interested in one thing about people; the delegations' Pokemon, who aren't allowed in; whatever it is that keeps leaving a cup on the desk.
The small places: the cloakroom on the left, where they have to wait; the little room on the right, that the last Sovereign slept in, with everything else in this palace to choose from; the mirror."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; T = lambda t: P1(t) if isinstance(t, str) else int(t)
d = Canvas(33, 35, 'x')
def room(x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = '.'
room(10, 6, 22, 10); room(14, 11, 18, 13); room(8, 14, 24, 31); room(15, 32, 17, 34)        # the dais, the steps, the hall, the door
room(2, 14, 6, 23); room(7, 19, 7, 21); room(26, 14, 30, 23); room(25, 19, 25, 21); room(31, 20, 31, 21)          # the cloakroom, the little room, and a way through to each
h = Sketch(33, 35, 59, rock('chalk'), "0-34| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=T('Y_f0'))
IN = h.c == '.'
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, T(t) if t else 0))
def lay(x, y, *ts):
    for z in range(3): ink(z, ts[z] if z < len(ts) else 0, (x, y))
# ---- the dark round it, with a thin edge of marble where it meets a floor
WHEEL = {(x, y) for x in range(14, 19) for y in range(5)}         # the wheel goes on the wall whole, so the wall stops either side of it
for y, x in np.argwhere(~IN):
    x, y = int(x), int(y)
    if (x, y) in WHEEL: continue
    g = lambda a, b: 0 <= a < 33 and 0 <= b < 35 and bool(IN[b, a]); lay(x, y, 'Y_mP', 'Y_Nm' if g(x, y - 1) else 'Y_E' if g(x + 1, y) else 'Y_W' if g(x - 1, y) else 'Y_mP')
def wall(k, x0, x1, y, *rows):
    for x in range(x0, x1 + 1):
        for j, r in enumerate(rows): lay(x, y + j, 'Y_mP', '%s_%s%s' % (k, r, 'w' if x == x0 else 'e' if x == x1 else 'm'))
wall('H', 10, 13, 1, 'lip', 'face', 'face', 'face', 'base'); wall('H', 19, 22, 1, 'lip', 'face', 'face', 'face', 'base'); [lay(x, 5, 'Y_mP', 'H_basem') for x in range(14, 19)]; wall('Y', 8, 13, 11, 'lip', 'face', 'base'); wall('Y', 19, 24, 11, 'lip', 'face', 'base'); wall('H', 2, 6, 11, 'lip', 'face', 'base'); wall('H', 26, 30, 11, 'lip', 'face', 'base')
# ---- floors: the palace's own ivory and green on the dais, slate round the country, boards in the two little rooms
for y, x in np.argwhere(IN):
    x, y = int(x), int(y); k = (x * 3 + y) % 4
    lay(x, y, ('H_f%d' if x < 7 or x > 25 else 'T_f%d') % k if x < 7 or x > 25 or y > 13 else 'Y_f0')
for y in (11, 12, 13):
    for x in range(14, 19): lay(x, y, 'lm_stair_' + ('l' if x == 14 else 'r' if x == 18 else 'm'))
# ---- the country, a letter to a square.  I ice, O sand, A cinders, E green, C the ring, Z the plateau, over the top of Nadir
LAND = """
~~~~~~~~~~~~~~~~~
~III~~OOOOOOO~AA~
~IIIIIOOOOOOOOAA~
~IIIIIOOOOOOOOAAA
~IIIIEEEEEEOOAAA~
~IIIEEECCCEEEAAA~
~~IEEEECCCEEEAAAA
~~IEEEECCCEEEAAAA
~~IIEEEEEEZEEAAA~
~~~EEEEEZZZZEEAA~
~~EEEEEEZZZZEEE~~
~~EEEEEEZZZZEEE~~
~~~EEE~~~ZZZ~E~~~
~~~~~~~~~~~~~~~~~""".split()
PALE = 28400; WARM = 28451
STONE = {'~': (('T_f0', 'dye_blue0'), ('T_f2', 'dye_blue1', 'dye_blue1')), 'I': (('lm_pave0',), (PALE, 'dye_blue1')), 'O': ((WARM,), (PALE, 'dye_yellow0')), 'A': ((PALE, 'dye_red0'), ('lm_carpet_c',)), 'E': ((PALE,), ('mn_rugG_c',)), 'C': ((PALE, 'df_slab_y'), (PALE, 'df_slab_y')), 'Z': (('lm_inlay_x',), ('T_f0', 'dye_red0', 'dye_blue0'))}
for j, r in enumerate(LAND):
    for i, c in enumerate(r): lay(8 + i, 15 + j, *STONE[c][(i + j + 23) % 2])
def put(*t):
    for n, x, y in t: h.put(n, x, y)
# ---- the seven chairs
put(('mn_chairR_right', 10, 17), ('mn_chairR_down', 18, 18), ('mn_chairR_left', 22, 21), ('mn_chairR_right', 12, 23), ('mn_chairR_down', 16, 21), ('mn_chairR_up', 19, 25), ('mn_chairR_up', 18, 27))
# ---- the wheel, and the seat
put(('lm_sun', 14, 0))
put(('lm_railing_w', 15, 6), ('mn_chairR_down', 16, 6), ('lm_railing_e', 17, 6))      # it had gilt arms, once, all the way round
for x in range(14, 19):
    for y in range(7, 11): ink(1, 'lm_carpet_' + (('n' if y == 7 else 's' if y == 10 else '') + ('w' if x == 14 else 'e' if x == 18 else '') or 'c'), (x, y))
put(('lm_pillar', 13, 3), ('lm_pillar', 19, 3), ('mn_candelabra', 14, 5), ('mn_candelabra', 18, 5), ('mn_window', 11, 2), ('mn_window', 21, 2))
for a, b in ((10, 13), (19, 22)):
    for x in range(a, b + 1): h.tile('lm_railing_' + ('w' if x == a else 'e' if x == b else 'm'), (x, 10))
# ten of them have sat in it.  Nine are up.  The tenth is done, and under a sheet, and nobody has liked to say when
put(('mn_bust', 10, 5), ('mn_bust', 11, 5), ('mn_bust', 12, 5), ('mn_bust', 10, 7), ('mn_bust', 12, 7), ('mn_bust', 20, 5), ('mn_bust', 21, 5), ('mn_bust', 22, 5), ('mn_bust', 20, 7), ('mn_sheet_tall', 22, 7))
# ---- the hall: cloth on the front of the steps, and the public's benches along the bottom, in the south sea
put(('lm_banner', 9, 11), ('lm_banner_w', 12, 11), ('lm_banner', 20, 11), ('lm_banner_w', 23, 11), ('mn_candelabra', 8, 13), ('mn_candelabra', 24, 13))
put(('mn_bench', 9, 30), ('mn_bench', 12, 30), ('mn_bench', 19, 30), ('mn_bench', 22, 30), ('mn_candelabra', 8, 28), ('mn_mat', 16, 32), ('mn_mirror', 24, 28))
# ---- the cloakroom
put(('mn_clock', 4, 12), ('mn_coat', 2, 13), ('mn_coat', 3, 13), ('mn_rail', 5, 13), ('mn_sofaG', 2, 23), ('mn_umbrella', 6, 23), ('mn_trunk', 5, 23)); h.tile('mn_tea', (3, 17), (4, 17), (5, 17), (3, 19), (4, 19), (5, 19), (2, 18))
# ---- the little room
for x in (27, 28, 29):
    for y in (17, 18, 19): ink(1, 'mn_rugG_' + (('n' if y == 17 else 's' if y == 19 else '') + ('w' if x == 27 else 'e' if x == 29 else '') or 'c'), (x, y))
put(('mn_window', 28, 12), ('mn_sideboard', 28, 14), ('mn_books', 30, 13), ('mn_sheet_sofa', 29, 16), ('qy_rail_e', 30, 15), ('qy_rail_w', 29, 15), ('mn_console', 26, 22), ('mn_chair_up', 26, 23), ('mn_candelabra', 28, 22), ('mn_coat', 26, 13))
# ---- who's here.  One from each delegation, in the cloakroom, since the business with the Isenmar one and the Ossarian one.  There are seven places laid; the seventh is Crownhaven's, and Crownhaven's doesn't have to wait
L = h.life
L('AEGISLASH', 14, 7, 'stands', face='down', why='can tell who ought to be sitting there.  It has not moved for anybody yet')
L('SANDILE', 3, 16, 'stands', face='left', why="is Ossaria's, and is not looking at the Isenmar one"); L('SNOM', 5, 16, 'stands', face='right', why="is Isenmar's, and is not looking at the Ossarian one"); L('NUMEL', 3, 21, 'sleeps', why="is Ashkaar's, and slept through the business")
L('CROAGUNK', 2, 22, 'stands', face='up', why="is Nadir's, started it, and has gone to stand by the sofa"); L('MAGNEMITE', 4, 20, 'flies', path=((3, 20), (5, 20)), face='down', why="is Zenith's, and is minuting everything"); L('DEERLING', 5, 21, 'stands', face='up', why="is Elowen's, and wants to go out")
L('SINISTEA', 27, 21, 'stands', face='left', why='puts itself down on the desk when nobody is in, and leaves a ring'); L('GLAMEOW', 28, 18, 'sleeps', why="was the last Sovereign's, and has kept the rug warm")
L('WIMPOD', 9, 28, 'bolts', face='right', why='has got in, and has gone straight to the sea')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
