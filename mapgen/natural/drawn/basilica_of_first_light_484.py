"""The Basilica of First Light (484).

ONE SENTENCE   There's one window, right across the back, nineteen panes of it, and the whole church is the shape of the light that comes in.
THE BIG THING  The light.  It comes in over the altar a pane to a square, runs down the steps, opens out the length of the floor, and goes out at the doors, and that's what's lying all over the square in front
               (483, Juniper's; the panes are in her order).  The pillars lean out with it.  Where it doesn't reach, either side at the top, are the two places that would rather it didn't.
WHO            It's warm, and it's coloured, and there's one for everybody.  Seventeen kinds of Pokemon have found the pane that suits them.  One stripe's got nobody in it, next to the clear one, and that's because
               the one it belongs to has moved over: it's lying in the light with no colour at all, asleep, and people step round it.
SMALL PLACES   1. the shadow on the violet, half way down, and whose it is   2. the vestry, robes on a rail, and the stair down   3. Morwen's chapel, that has a light of its own   4. the organ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(39, 41, 'x')
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the apse, a bit at a time; the steps, as wide as the window; the floor; the porch; the door
B('.', 14, 5, 24, 5); B('.', 12, 6, 26, 6); B('.', 11, 7, 27, 7); B('.', 10, 8, 28, 11); B('^', 10, 12, 28, 14); B('.', 3, 15, 35, 35); B('.', 14, 36, 24, 38); B('.', 18, 39, 20, 40)
COVER = d.text().replace('^', '.'); PALE = themes.TINT['street_pale'][0]
h = Sketch(39, 41, 59, rock('chalk'), "0-40| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=PALE)
IN = h.c == '.'
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else int(t)))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- the dark round it, with an edge of marble wherever it meets the floor
for y, x in np.argwhere(~IN):
    x, y = int(x), int(y); g = lambda a, b: 0 <= a < 39 and 0 <= b < 41 and bool(IN[b, a]); ink(0, 'Y_mP', (x, y)); ink(1, 'Y_Nm' if g(x, y - 1) else 'Y_E' if g(x + 1, y) else 'Y_W' if g(x - 1, y) else 'Y_mP', (x, y)); ink(2, 0, (x, y))
# ---- the light.  How wide a pane is, y squares from the back; which pane; what it's made of
# (green on the floor wants a green wash of its own, the same as 483: yellow over blue only gets as far as olive)
PANES = 'ROYGBPROY.GBPROYGBP'; MIX = dict(R=('red',), O=('red', 'yellow'), Y=('yellow',), G=('green',) if 'dye_green0' in K.STAMPS else ('blue', 'yellow'), B=('blue',), P=('red', 'blue'))
wide = lambda y: 1.0 + max(0, y - 14) * .035
def pane(x, y): i = int(np.floor((x + .5 - 19.5) / wide(y) + 9.5)); return PANES[i] if 0 <= i < 19 else None
SHADOW = {(14, 20), (14, 21)}                                                                                  # somebody's cleaning the violet one
def light(x, y):
    if (x, y) in SHADOW: return
    for z, c in enumerate(MIX.get(pane(x, y), ())): ink(1 + z, 'dye_%s%d' % (c, (x + y) % 2), (x, y))
for y, x in np.argwhere(IN):
    x, y = int(x), int(y)
    if 12 <= y <= 14 and 10 <= x <= 28: ink(0, 'lm_stair_' + ('l' if x == 10 else 'r' if x == 28 else 'm'), (x, y))
    light(x, y)
# ---- the window: marble over it, two squares of glass, and a sill to keep people's hands off
def back(x, y):
    c = MIX.get(pane(x, 5), ()); ink(0, 'Y_mP', (x, y), (x, y + 3)); ink(1, 'Y_lipm', (x, y)); ink(1, 'Y_basem', (x, y + 3)); ink(2, 0, (x, y), (x, y + 3))
    glass = ('mix_g80',) if pane(x, 5) == 'G' else tuple('dy_%s15' % k[0] for k in c)                          # nobody can get near it, so the green can be the green off the baths
    for j in (1, 2): ink(0, 'Y_facem' if c else 'mn_dt_c', (x, y + j)); ink(1, glass[0] if glass else 0, (x, y + j)); ink(2, glass[1] if len(glass) > 1 else 505, (x, y + j))
for x, y in [(x, 1) for x in range(14, 25)] + [(12, 2), (13, 2), (25, 2), (26, 2), (11, 3), (27, 3), (10, 4), (28, 4)]: back(x, y)
def wall(k, x0, x1, y):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'
        for j, r in enumerate(('lip', 'face', 'base')): ink(0, 'Y_mP', (x, y + j)); ink(1, '%s_%s%s' % (k, r, e), (x, y + j)); ink(2, 0, (x, y + j))
wall('Y', 3, 9, 12); wall('H', 29, 35, 12)
# ---- where the light doesn't go: the vestry, and Morwen's chapel, laid in wood
for y in range(15, 24):
    for x in range(29, 36):
        if pane(x, y) is None: ink(0, 'H_f%d' % ((x * 3 + y) % 4), (x, y))
def rug(k, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): ink(1, 'mn_rug%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
rug('R', 31, 17, 33, 19); rug('G', 4, 19, 6, 21)
# the stair down: a black doorway, and the first step of it
for x in (5, 6, 7): ink(0, 'Y_mP', (x, 13), (x, 14)); ink(1, 'Y_mP', (x, 13), (x, 14)); ink(1, 'lm_stair_' + ('l' if x == 5 else 'r' if x == 7 else 'm'), (x, 15))
P(('mn_rail', 3, 15), ('mn_books2', 3, 17), ('mn_clock', 8, 14), ('mn_sideboard2', 3, 24), ('mn_coat', 3, 21), ('mn_table_s', 3, 26), ('mn_books', 4, 17))
# her chapel: the lantern, and everybody's candles
P(('cv_lamp_on', 32, 15), ('mn_candelabra', 30, 15), ('mn_candelabra', 34, 15), ('mn_candelabra', 35, 17), ('mn_candelabra', 35, 20), ('mn_sideboard2', 34, 22), ('pf_logbench', 31, 21)); h.tile('mn_dt_cand', (34, 22), (35, 22)); h.tile('mn_wax', (34, 19), (33, 16), (31, 16), (34, 23), (35, 23))
# ---- saints, just out of the light, five to a side
P(*[('mn_statue', x, y) for x, y in ((8, 17), (6, 23), (5, 26), (4, 29), (3, 32), (30, 17), (32, 23), (33, 26), (34, 29), (35, 31))])
# ---- the altar: five squares of white cloth, and the one thing up here that's got no colour on it; the organ, its pipes round the wall; the choir
for x in range(17, 22):
    e = {17: 'w', 21: 'e'}.get(x, '')
    for y, r in ((6, 'n'), (7, 's')): ink(0, 'Y_mP', (x, y)); ink(1, 'mn_dt_' + r + e, (x, y)); ink(2, 0, (x, y))
for x, y, t in ((17, 6, 'mn_dt_cand'), (21, 6, 'mn_dt_cand'), (19, 7, 'mn_dt_plate')): ink(2, t, (x, y))
P(('mn_candelabra', 15, 5), ('mn_candelabra', 23, 5), ('lm_pillar', 10, 8), ('lm_pillar', 11, 7), ('lm_pillar', 12, 6), ('lm_pillar', 28, 8), ('lm_pillar', 27, 7), ('lm_pillar', 26, 6), ('mn_piano', 12, 9), ('mn_harp', 25, 7), ('pf_logbench', 22, 8), ('pf_logbench', 22, 10), ('pf_logbench', 24, 10))
# ---- the pillars lean out with the light
P(*[('lm_pillar', x, y) for x, y in ((13, 15), (12, 19), (11, 23), (11, 27), (10, 31), (25, 15), (26, 19), (27, 23), (27, 27), (28, 31))])
P(*[('lm_bench', x, y) for x, y in ((14, 18), (16, 18), (16, 20), (14, 23), (16, 23), (21, 18), (23, 18), (21, 20), (23, 20), (21, 23), (23, 23))])
# ---- by the door: water, and candles off the bees behind the Vestibule
P(('mn_fountain', 14, 36), ('mn_sideboard2', 23, 37), ('hb_keg', 24, 38)); h.tile('mn_dt_cand', (23, 37))
# ---- who's here: one to a stripe, and it's the right stripe
L = h.life
L('TORKOAL', 4, 34, 'sleeps', face='right', why='fire, in the red'); L('HIPPOPOTAS', 7, 30, 'sleeps', face='right', why='ground, in the orange'); L('ELECTRIKE', 9, 27, 'sleeps', face='left', why='electric, in the yellow'); L('BELLOSSOM', 9, 33, 'stands', face='up', why='grass, in the green, and facing it')
L('WOOPER', 11, 34, 'stands', face='up', why='water, in the blue, with its mouth open'); L('DUSKULL', 13, 31, 'stands', face='down', why='ghost, in the violet; you can see the floor through it'); L('RIOLU', 14, 29, 'stands', face='up', why='fighting, in the red, doing its breathing'); L('ROGGENROLA', 16, 34, 'sleeps', why='rock, in the orange')
L('BIDOOF', 19, 31, 'sleeps', face='left', why="normal. The yellow stripe on its left is its own and it's never been seen in it. It sleeps in the clear one, and nobody likes to move it")
L('KRICKETOT', 21, 29, 'stands', face='up', why='bug, in the green'); L('SWABLU', 21, 13, 'stands', face='down', why='flying, in the blue, on the steps because the steps are higher'); L('CHINGLING', 24, 33, 'stands', face='up', why='psychic, in the violet; it hums when the light gets to noon'); L('BAGON', 25, 27, 'stands', face='up', why='dragon, in the red, looking at how high the window is')
L('ARON', 26, 25, 'sleeps', face='left', why='steel, in the orange; it gets hot, and likes to'); L('TOGEPI', 29, 33, 'stands', face='down', why='fairy, in the yellow'); L('CROAGUNK', 29, 26, 'stands', face='left', why='poison, in the green, minding its own business'); L('SNORUNT', 31, 28, 'stands', face='up', why='ice, in the blue, because the blue is the coolest one'); L('PURRLOIN', 34, 34, 'sleeps', face='left', why='dark, in the violet, as near the edge as it can get and still be in it')
L('LEDIAN', 15, 3, 'flies', [(15, 2), (16, 3)], face='down', why="cleans the window, a pane a day. It's on the violet, and that's its shadow on the floor half way down")
L('LITWICK', 34, 21, 'stands', face='down', why="has got itself on to the end of the row of candles, and been lit twice by mistake"); L('RATTATA', 6, 22, 'bolts', face='left', why='the church mouse'); L('JIGGLYPUFF', 24, 11, 'stands', face='left', why="in the choir, at the end, and they don't give it the solos")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
