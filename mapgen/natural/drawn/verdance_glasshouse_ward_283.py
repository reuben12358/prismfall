"""Verdance, the Glasshouse Ward (283).
What it is: the street where the city keeps its plants under glass, and one of them's got out.  There were two glass halls, one at each end of the walk, built to the same drawing.  The one at the top is the Gym.  The one at the
bottom had the palms in it, and there's a tree there now, with one end of the hall either side of it.
The big thing: the walk itself, dead straight, because a botanist laid it out: the Heartgarden Gym at the top, the steps, the long tank and the bridge over it, and at the other end the tree, looking back up at all of it.
Everything that's straight here was built, and everything that isn't is what they were growing in it.
WHAT IT'S BUILT OF (Briar, 2027-01-02): green roofs and glass, to one person's measurements.  The glasshouses proper are long green barrels, three of them, all alike because she only drew one.  The gardeners under the wall got four
cottages with green roofs, and if you pace it out the left-hand ones stand exactly as far from the walk as the right-hand ones do.  Only the seedsman's, in wood like the market, was here before her, and it's the only thing that's crooked.
ITS OWN BUILDING: the glass hall in its frame of whole tree trunks (tl6), and the other one.
Who lives here: things that were on the plan (Bellossom, Lotad, Petilil) and things that are only here because nobody's counted the palms lately.
The small places: the two ends of the Palm House; the rose house, with the roses coming out round the back; the glazier's panes, stacked where he'll want them tomorrow; the orchid bed with a beetle in it.
Heights: 0 the way down to Rootward, 3 the walk, 6 the Gym; the tank's cut one step down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(48, 40, '#'); A = lambda *p: d.area('.', *p)
A((-1, 5), (4, 3), (46, 3), (49, 8), (49, 15), (-1, 15)); A((-1, 15), (49, 14), (49, 21), (44, 23), (44, 33), (39, 36), (32, 37), (32, 41), (-1, 41), (-1, 37), (5, 36), (3, 33), (2, 28), (-1, 28))
# ---- the tank
d.area('~', (4, 24), (30, 24), (31, 25), (31, 27), (30, 28), (4, 28), (3, 27), (3, 25))
# ---- paving
d.area('_', (21, 9), (28, 9), (28, 11), (49, 11), (49, 14), (28, 14), (27, 15), (22, 15), (20, 13), (20, 10)); d.area('_', (22, 18), (27, 18), (27, 32), (22, 32)); d.area('_', (17, 29), (33, 29), (33, 32), (31, 32), (31, 36), (16, 36), (16, 31))
d.area('=', (-1, 18), (22, 18), (22, 21), (-1, 21)); d.area('=', (27, 18), (43, 18), (43, 21), (27, 21)); d.area('=', (13, 21), (17, 21), (17, 24), (13, 24)); d.area('=', (13, 28), (17, 28), (17, 41), (14, 41), (14, 32), (13, 31))
d.run('+', 2, (35, 22), (35, 26), (33, 29)); d.run('+', 2, (35, 25), (41, 25)); d.run('+', 2, (32, 32), (38, 35), (40, 35)); d.run('+', 2, (8, 10), (9, 12), (20, 12)); d.run('+', 2, (37, 9), (37, 12), on='.#'); d.run('+', 2, (44, 9), (44, 12), on='.#'); d.run('+', 2, (6, 35), (15, 35), on='.')
# ---- what's got out: the roses from the rose house, the irises from the long one
d.area('B', (-1, 5), (4, 4), (5, 9), (6, 11), (4, 15), (4, 18), (-1, 18), on='.#'); d.area('B', (12, 3), (16, 3), (17, 7), (14, 9), (12, 9), on='.'); d.area('v', (44, 14), (48, 14), (48, 21), (44, 21), on='.'); d.area('v', (45, 4), (48, 5), (48, 10), (45, 9), on='.')
d.area('"', (33, 22), (34, 22), (34, 27), (32, 28), (31, 24)); d.area('"', (37, 27), (43, 27), (43, 30), (37, 28), on='.'); d.area('"', (3, 28), (12, 28), (12, 29), (3, 29), on='.')
COVER = d.text()
KEY = dict(v='tg_violet')
h = Sketch(48, 40, 53, rock('chalk'), "0-39| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'Gravel(G)', 'rejuvenation')], steps='chalk')
mass(h, 0, 3, (-9, -9), (57, -9), (57, 50), (17, 50), (17, 39), (-9, 39)); mass(h, 3, 3, (-9, -9), (57, -9), (57, 18), (-9, 18))
h.ht[h.c == '~'] = 2; h.ridges = True; h.settle()
h.flight(22, 15, 5, 3, 'chalk'); h.flight(14, 36, 3, 3, 'chalk')
PALE, WARM = themes.TINT['street_pale'][0], themes.TINT['street_warm'][0]
def deck(t, x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0 - 1:y1 + 2, x0:x1 + 1] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(t + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(PALE, 22, 26, 21, 29); h.planks(13, 23, 16, 28, 'pier')
# ---- along the top: the rose house, the Gym, the long house, which is two of the same end to end
h.house('mm231', 8, 8); h.house('tl6', 24, 8); h.house('mm231', 36, 8); h.house('mm231', 43, 8)
# ---- the gardeners' row under the wall: eight squares from the walk and sixteen, both sides
for n, x, y in (('dp65', 8, 18), ('dp69', 16, 18), ('dp69', 32, 18), ('dp65', 40, 18)): h.house(n, x, y)
# ---- the head gardener's cottage, down by the tank; the seedsman's
h.house('dp69', 5, 33); h.house('mm20', 39, 34)
# ---- the Palm House: what's left of the other glass hall, its two ends (the same frame as the Gym's, from the post inwards), a course of roof, and the tree
for x0, cols in ((17, (0, 1, 2, 3)), (27, (5, 6, 7, 8))):
    for i, c in enumerate(cols):
        for j, q in enumerate((0, 3, 4, 5, 6)): h.bit('tl6', c, q, (x0 + i, 31 + j))
    h.clear(x0, 31, x0 + 3, 35)
h.put('pf_g_tree6', 20, 32)
# ---- the roses: a left end, a right end, thick in between; over a wall they hang
STARS = {(1, 6), (3, 9), (14, 5), (2, 12), (1, 16), (15, 7), (3, 14)}
rose = h.c == 'B'; lips = h.roles()
for y, x in np.argwhere(rose):
    x, y = int(x), int(y); l, r = x and not rose[y, x - 1], not rose[y, x + 1]; q = 16 if (x, y) in STARS else 0; ts = [5608 + q] if l else [5611 + q] if r else [5609 + q, 5610]
    if (x, y) in lips: h.raws.append((2, x, y, ts[0]))
    else: h.tile(ts[0], (x, y)); len(ts) > 1 and h.tile(ts[1], (x, y))
def put(*t):
    for n, x, y in t: h.put(n, x, y)
def tree(n, *at):
    for x, y in at: h.tree(n, x, y)
RED_, BLUE_, WHITE_, PINK_, GOLD_, MAUVE_ = 4933, 4939, 4941, 5639, 5638, 5646
# and in at the windows
for n, x, y in (('nt_azalea2', 4, 6), ('nt_azalea0', 11, 7), ('nt_azalea1', 4, 4)): h.put(n, x, y, base=60)
h.tile(PINK_, (5, 10), (6, 9), (6, 11), (13, 10), (12, 10), (5, 13))
# ---- the Gym: its board, its lamps, two beds that are exactly the same because she measures them
put(('pf_signpost', 21, 10), ('topiary', 19, 7), ('topiary', 29, 7), ('gl_lamp', 21, 13), ('gl_lamp', 27, 13)); h.tile(RED_, (18, 9), (19, 9), (18, 10), (19, 10), (29, 9), (30, 9), (29, 10), (30, 10)); h.tile(WHITE_, (17, 9), (17, 10), (31, 9), (31, 10))
# ---- the walk to the Heartgarden, roses one side and the long house the other
h.tile(4852, (34, 14)); h.tile(4854, (43, 14)); put(('pf_planter1', 11, 18), ('pf_planter1', 36, 18))
put(('pf_signpost', 42, 13)); h.tile(BLUE_, (33, 10), (34, 10), (35, 10)); h.tile(GOLD_, (41, 10), (42, 10))
# ---- the glazier's: what came out this morning, what goes in this afternoon
put(('hb_crates4', 32, 9), ('pf_wagon', 40, 9)); h.tile('gd_shard2', (34, 13), (38, 9))
# ---- along the tank: limes in boxes, all the same height; the board; benches
put(('lm_tree', 2, 20), ('lm_tree', 9, 20), ('lm_tree', 19, 20), ('lm_tree', 30, 20), ('pf_shrine', 28, 19), ('pf_signpost', 6, 20), ('pf_stonebench', 11, 22), ('pf_lantern', 18, 20), ('gl_lamp', 27, 27), ('gl_lamp', 21, 27), ('gl_lamp', 27, 20), ('gl_lamp', 21, 20))
h.tile(4836, (5, 25), (9, 27), (18, 26), (29, 25)); h.tile(4837, (6, 25), (4, 26), (19, 26), (10, 24), (28, 27), (28, 25)); h.tile(4844, (8, 26), (20, 24), (11, 26), (30, 26))
put(('nt_reed1', 30, 23), ('nt_reed1', 4, 23))
for i, t in enumerate((4852, 4851)): K.STAMPS['vg_vine%d' % i] = dict(w=1, h=1, layers=[[[0]], [[0]], [[t]]])
# ---- the Palm House: vines over the broken ends, glass on the floor, the floor coming up
for x, y in ((19, 31), (19, 32), (19, 33), (19, 34), (18, 31), (28, 31), (28, 32), (28, 33), (29, 32), (28, 34)): h.put('vg_vine%d' % (x % 2), x, y, base=60)
h.tile('gd_shard2', (19, 30), (26, 31), (29, 30)); h.tile('nt_fern0', (20, 35), (27, 36), (28, 37), (19, 36), (18, 36)); h.tile('nt_fern1', (19, 37), (29, 37)); h.tile(4838, (20, 36), (28, 36), (27, 37))
# ---- the orchids, and the cottages' own bit of garden
h.tile(MAUVE_, (10, 30), (11, 30), (12, 30), (10, 31), (12, 31), (11, 32), (12, 32)); h.tile(WHITE_, (11, 31), (10, 32)); put(('hb_barrel2', 1, 31), ('hb_washline', 0, 33))
# ---- the riddle's shrine, in the ferns
put(('pf_lantern', 34, 26), ('nt_fern1', 40, 26), ('hb_barrel2', 36, 34)); h.tile('nt_fern0', (35, 27), (37, 27), (39, 27), (40, 27)); tree('tr_oak', (42, 24), (43, 28), (33, 34), (34, 38)); tree('nt_lime2', (31, 4), (15, 3))
tree('tr_oak', (1, 35), (11, 39), (8, 39))
# ---- who lives here
L = h.life
L('EXEGGUTOR', 24, 30, 'stands', why='was in the Palm House with the palms, and nobody had ever counted them'); L('TROPIUS', 30, 38, 'grazes', why='the same')
L('BELLOSSOM', 23, 12, 'stands', why='three on the terrace, waiting for the sun to come round'); L('BELLOSSOM', 25, 12, 'stands', why='the second'); L('BELLOSSOM', 24, 13, 'stands', why='the third, and it starts')
L('LILLIGANT', 16, 11, 'stands', face='left', why='follows the Head Botanist about and disagrees'); L('PETILIL', 17, 12, 'grazes', why='follows Lilligant')
L('CARNIVINE', 37, 11, 'stands', face='left', why='eats the glazier\'s putty as fast as he puts it in'); L('VICTREEBEL', 43, 11, 'stands', face='left', why='outgrew its pot, and holds the door of the long house for people')
L('LUDICOLO', 8, 25, 'swims', path=((10, 25), (7, 25)), face='right', why='was a Lotad when they put it in'); L('LOTAD', 18, 25, 'swims', path=((20, 27), (18, 27)), face='left', why='still is'); L('LOTAD', 28, 26, 'swims', path=((29, 26),), why='lives in the short end and has never seen the long one')
L('SURSKIT', 10, 26, 'swims', path=((5, 24), (12, 25)), face='left', why='skates the length of it'); L('MASQUERAIN', 6, 23, 'flies', path=((12, 24), (20, 25), (12, 27)), face='right', why='used to')
L('SHELMET', 11, 33, 'stands', face='up', why='was in the orchids till a minute ago'); L('ROSELIA', 5, 12, 'stands', face='left', why='talks to the ones that got out'); L('ROSELIA', 13, 9, 'stands', face='up', why='talks to the ones still in')
L('MUNCHLAX', 35, 30, 'sleeps', why='round the side of the berry shop, where they put out what doesn\'t sell'); L('COMBEE', 45, 6, 'flies', path=((46, 9), (45, 20), (44, 16)), why='works the irises from the top of the wall to the bottom'); L('MEOWTH', 20, 19, 'stands', face='right', why='sits on the corner where it can see both doors')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
