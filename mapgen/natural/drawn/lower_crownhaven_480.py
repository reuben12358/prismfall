"""Lower Crownhaven (480), the capital, the lower half of it.
What it is: a city packed wall to wall on a hill, with one long crooked strip of pink trees down through the middle of it that nobody will build on.  There are forty trees.  Nobody tells you why.
The big thing: that strip.  It's where the glass came down, ten years ago: out of the upper wall with the water, down over every step of the city, under the great square and out by the river gate.  They cleared it, and planted
one tree for each of them, and they're the only trees in the lower city.  The square's been relaid where it went through.
The way up crosses it.  A Sovereign walks in at the south gate and has to go round three corners to get to the stair: you're never shown the top from the bottom.  The last corner is the Bank's front door.
What it's built of, and why: one quarry.  The hill is pale stone, so the top of the town is the same pale stone with lead on its roofs (mz), cut by the same masons, and the Accord's offices stand out in it by their size and not
their colour: the Chancery with its blue slates and its banners, the Bank, the Archive.  The further down you go the older it gets and the less anybody was told what to build: timber, awnings, orange and purple and teal (dp, hg), the
town that was there before there was an Accord.  The two meet round the great square.  White walls above and below (stw), with round towers.
Its one building: the Rose Hall (ap_rosehall), where the Prism Choir sings.  Nothing else in the city has a red roof with a church front under it, and you hear it before you see it.  And over the square the old town's own clock.
Districts, top to bottom: the ministries, backed up against the palace's cliff, with a garden to wait in; the civil servants' lane behind them; Choir, Center and the Arcade, which is a white colonnade with a court behind it; the
great square; the people who dress and feed a Festival; the strangers' street, inns and envoys; the carters by the gate; and in the corner, under the wall where the water goes out, the ones who do everybody's washing.
Heights: 0 the gate and the strangers' street, 2 the lane, 4 the square, 7 the ministries, 11 the foot of the upper wall."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
class Town(Sketch):
    """the paving goes on under whatever stands on it, instead of turf"""
    def late(self, L):
        for ch, t in (('_', 'street_pale'), ('=', 'street_warm')):
            a = themes.TINT[t][0]
            for y, x in np.argwhere((self.c == ch) & ~self.wet):
                if L[1, y, x] == a or L[1, y, x] >= a + 48 and L[1, y, x] < a + 51: L[1, y, x], L[0, y, x] = 0, L[1, y, x]
                elif L[0, y, x] < 28400: L[0, y, x] = a
        super().late(L)
d = Canvas(92, 76, '=')
# ---- the strip
d.area('.', (54, 7), (67, 7), (68, 14), (66, 19), (64, 21), (64, 30), (62, 34), (53, 34), (53, 23), (55, 20), (54, 15)); d.area('.', (58, 33), (61, 33), (60, 37), (58, 36)); d.area('.', (31, 46), (46, 46), (46, 48), (31, 48))
d.area('.', (28, 50), (37, 50), (39, 53), (38, 57), (34, 61), (32, 65), (32, 69), (20, 70), (18, 66), (19, 61), (27, 58), (27, 53))
W = dict(off='~')
# ---- the water in it
d.run('~', 3, (60.5, 3), (60.5, 23)); d.area('~', (58, 9), (63, 9), (64, 11), (62, 13), (58, 13), (57, 11)); d.run('~', 3, (60.5, 22), (58.5, 23.5), (57.5, 25), (57.5, 33)); d.area('.', (59, 24), (64, 24), (64, 28), (59, 28)); d.run('~', 3, (34.5, 49), (34.5, 54), (31.5, 57), (30, 60), (27.5, 63)); d.area('~', (23, 62), (28, 61), (30, 63), (29, 66), (25, 67), (22, 66), (21, 64)); d.area('.', (24, 63), (27, 63), (27, 65), (24, 65))
# ---- the Sovereign's way: the gate, the corner, the steps, the square, up behind the Arcade, the steps, the stair
d.area('_', (40, 62), (52, 62), (54, 65), (54, 69), (48, 71), (48, 76), (43, 76), (43, 71), (38, 69), (38, 65)); d.run('_', 5, (46, 63), (47, 59), (52, 55), (52, 45)); d.area('_', (32, 35), (43, 34), (59, 34), (59, 44), (31, 44), (31, 38)); d.run('_', 5, (36, 35), (36, 15)); d.area('_', (41, 8), (50, 8), (50, 14), (41, 14)); d.area('_', (43, -1), (49, -1), (49, 8), (43, 8))
# ---- the three ways across, none of them level
d.run('_', 3, (22, 15), (30, 15), (38, 16.5), (64, 16.5), (78, 17), (95, 16.5), **W); d.area('_', (77, 17), (82, 17), (82, 19), (77, 19)); d.run('_', 4, (-3, 38), (10, 37), (24, 37), (34, 37)); d.run('_', 4, (57, 38), (66, 37), (82, 37), (90, 38), (95, 38))
d.run('_', 3, (-3, 59.5), (12, 59), (22, 60), (34, 59.5), (47, 59.5)); d.run('_', 3, (50, 59.5), (58, 58.5), (70, 58.5), (80, 60), (91, 60)); d.run('_', 3, (18.5, 12), (18.5, 16))
# ---- the corner under the wall, that nobody paved
d.area('+', (-1, 69), (20, 69), (24, 70), (38, 70), (38, 72), (-1, 72))
# ---- what's green that isn't the strip: the garden the Chancery makes you wait in; a back garden or a clipped edge behind the pale houses; the Choir's close.  Lower down nobody has the room
d.area('.', (7, 8), (13, 8), (13, 18), (7, 18)); d.area('.', (24, 8), (32, 8), (32, 15), (24, 15)); d.area('.', (-1, 21), (21, 21), (21, 24), (16, 24), (16, 28), (8, 28), (8, 24), (-1, 24)); d.area('.', (1, 28), (9, 28), (9, 35), (1, 35))
d.area('.', (16, 29), (21, 29), (21, 35), (16, 35)); d.area('.', (72, 22), (80, 22), (80, 26), (72, 26)); d.area('.', (79, 7), (88, 7), (88, 14), (79, 14)); d.area('.', (68, 8), (71, 8), (71, 14), (68, 14)); d.area('.', (83, 27), (92, 27), (92, 35), (83, 35))
d.area('_', (32, 13), (42, 13), (42, 18), (32, 18)); d.area('.', (50, 8), (54, 8), (54, 15), (50, 15)); d.area('.', (-1, 8), (7, 8), (7, 14), (-1, 14)); d.area('.', (88, 8), (93, 8), (93, 14), (88, 14)); d.area('.', (64, 22), (68, 22), (68, 31), (64, 31)); d.area('.', (61, 63), (67, 63), (67, 70), (61, 70)); d.area('+', (20, 69), (33, 69), (33, 72), (20, 72)); d.area('.', (66, 8), (69, 8), (69, 15), (66, 15)); d.area('_', (59, 34), (64, 34), (64, 37), (59, 37))
# ---- the washers' corner never was paved: grass, and the lane worn through it
d.area('.', (-1, 62), (20, 62), (20, 70), (-1, 70)); d.area('+', (12, 61), (15, 61), (15, 70), (12, 70)); d.area('+', (0, 68), (14, 68), (14, 70), (0, 70))
                                                # the avenue runs straight at the Bank
COVER = d.text() + """
// the Chancery's garden: four beds in box, and a hedge so that you can't see how long the queue is
8| 7 hhhhhh
10| 8 hffh
11| 8 hffh
13| 8 hffh
14| 8 hffh
17| 7 hh 11 h 21 hhhhhhhhhhh
18| 69 hhhhhhhh
// box and borders against the pale houses
9| 24 h 32 h
14| 24 hh 30 hh
8| 79 hhhhhhhh
9| 79 h 80 ff
10| 79 h 80 f
11| 79 h 80 f
21| 11 hhhhhh
22| 11 h 12 ffff
24| 72 h 79 h
30| 1 h
31-34| 1 f
28| 6 hhh
29-30| 8 h
"""
h = Town(92, 76, 53, rock('chalk'), "0-75| 0", COVER, dict(f=[5638, 4941, 4939]), water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'warm'), ('auto', 'DirtDark', 'rejuvenation')], steps='chalk')
# ---- the hill, in steps: every terrace wall goes in and out with the houses that lean on it
for i in range(4): edge(h, 11 - i, (0, 4 + i))
for i in range(3): edge(h, 7 - i, (0, 18 + i), (11 - i, 19 + i), (22 - i, 20 + i), (33 + i, 19 + i), (39 + i, 18 + i), (55 - i, 19 + i), (64 - i, 20 + i), (80 + i, 19 + i))
for i in range(2): edge(h, 4 - i, (0, 40 + i), (20 - i, 41 + i), (31 - i, 44 + i), (59 + i, 40 + i), (68 - i, 41 + i), (75 + i, 40 + i)); edge(h, 2 - i, (0, 49 + i), (21 - i, 50 + i), (28 + i, 49 + i), (55 + i, 48 + i), (64 - i, 49 + i), (72 - i, 50 + i), (83 + i, 49 + i))
h.ridges = True; h.settle(); h.wet &= h.c == '~'
for x, y, w, n in ((43, 4, 6, 4), (34, 19, 5, 3), (80, 19, 2, 3), (62, 19, 2, 3), (50, 44, 5, 2), (50, 49, 5, 2), (18, 40, 2, 2), (66, 40, 2, 2), (82, 50, 2, 2)): h.flight(x, y, w, n, 'chalk')
P1, PALE, WARM = K.P1, themes.TINT['street_pale'][0], themes.TINT['street_warm'][0]
def deck(t, x0, x1, y0, y1):
    m = np.zeros((h.H, h.W), bool); m[y0:y1 + 1, x0 - 1:x1 + 2] = True; s = shapes(m)
    h.clear(x0, y0, x1, y1); h.raws += [(z, x, y, int(t + s[y, x]) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
deck(PALE, 59, 61, 15, 17); deck(PALE, 28, 32, 58, 60); h.planks(56, 25, 58, 26, 'pier')
h.raws += [(0, x, y, PALE) for (x, y), k in h.roles().items() if h.c[y, x] != '.' and not h.wet[y, x]]                                                            # paving, not turf, behind the terrace walls
# ---- the two walls: white, the height of a house, with the gate in each where the road goes through and a low arch in the upper one where the water does
def course(x0, x1, y):
    for x in range(x0, x1 + 1):
        for j, r in enumerate((0, 1, 1, 2)): h.bit('stw_wall_m', 0, r, (x, y + j))
def arch(cols, x, y, over=(('stw_bridge_land', 0),)):                                               # a flat arch as wide as it's told, and what's built over it: a parapet, or the wall going on
    for i, c in enumerate(cols):
        for j, (n, r) in enumerate(over): h.bit(n, 0, r, (x + i, y + 1 + j - len(over)))
        for r in (0, 1): h.bit('stw_arch_flat', c, r, (x + i, y + 1 + r))
GATE = (0, 1, 2, 2, 2, 2, 3, 4)
course(0, 41, 0); course(50, 57, 0); course(63, 91, 0); course(0, 41, 72); course(50, 91, 72)
WALL = (('stw_wall_m', 0), ('stw_wall_m', 1)); arch(GATE, 42, 1, WALL); arch((0, 1, 2, 3, 4), 58, 1, WALL); arch(GATE, 42, 71)
for x in (42, 49): h.bit('stw_wall_m', 0, 1, (x, 74)); h.bit('stw_wall_m', 0, 2, (x, 75))
for x, y in ((9, -2), (29, -2), (39, -1), (50, -1), (66, -2), (86, -2), (-1, 70), (22, 70), (39, 69), (50, 69), (69, 70), (89, 70)): h.put('stw_tower_round', x, y)
def hang(y, *xs):
    for k, x in enumerate(xs): h.put('lm_banner' if k % 2 else 'lm_banner_w', x, y)
hang(1, 5, 15, 23, 35, 54, 72, 80, 90); hang(73, 6, 14, 30, 36, 56, 63, 76, 84)
# ---- the houses, a street at a time: (which, the square its door's on)
def street(*who):
    for n, x, y in who: h.house(n, x, y)
street(('mz1', 3, 13), ('townhall', 18, 11), ('mz2', 28, 12), ('bank', 36, 13), ('mz5', 52, 13), ('library', 72, 14), ('dp82', 83, 12), ('mz0', 90, 13))                                            # the ministries: Chancery, guest house, Bank; the Archive
street(('mz3', 1, 25), ('dp88', 7, 24), ('dp63', 18, 25), ('mz0', 25, 26), ('dp82', 30, 26), ('mz5', 66, 25), ('mz1', 76, 25), ('dp63', 84, 25), ('mz3', 89, 25))                                                     # the civil servants' lane
street(('mz3', 4, 33), ('ap_rosehall', 12, 33), ('ap_pcred', 23, 33), ('mz8', 29, 33), ('clocktower', 69, 33), ('dv6', 79, 33))                                                                      # the Rose Hall, the Center; the old town's hall with its clock, the barracks
street(('dp59', 42, 24), ('hg43', 48, 24))                                                                                                                                                           # the two shops in the Arcade
street(('dp68', 3, 45), ('mz8', 13, 46), ('dp57', 23, 46), ('hg44', 61, 45), ('dp68', 71, 46), ('dp63', 77, 45), ('hg43', 84, 45), ('mz5', 90, 46))                                                  # the lane where the Festival's made
street(('hg43', 2, 55), ('dp82', 9, 57), ('dp88', 15, 56), ('dp59', 41, 56), ('dp57', 57, 55), ('mz2', 73, 56), ('ap_club', 78, 56), ('mz1', 88, 57))                                                # the strangers' street
street(('mz3', 2, 67), ('dp88', 8, 67), ('dp68', 36, 67), ('dp88', 57, 67), ('mz8', 69, 67), ('mz5', 76, 67), ('dp63', 83, 68), ('mz0', 90, 67))                                                                      # the washers' corner; the carters by the gate
SIGNS = {'Chancery Guest House': (28, 12), 'Concordance Spire Annex': (72, 14), 'Crownhaven PC Sign': (26, 33), 'Wardens Heraldry House': (13, 46), 'Grand Imperial Arcade': (43, 32), 'Larch Observatory Annex': (77, 45),
         'Pilgrims Hostel': (9, 57), 'Caldera Apothecary': (15, 56), 'Concert Envoys Pavilion': (73, 56), 'Gale Post Crownhaven Desk': (78, 56)}
h.knock = [(18, 11), (28, 12), (72, 14), (12, 33), (13, 46), (69, 33), (79, 33), (77, 45), (9, 57), (15, 56), (73, 56), (78, 56)]                                                                   # a door with only its plate to read is a shut door
# ---- the Arcade: three white arches on the square, and behind them a court with its lamps lit all day
arch((0, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4), 39, 30); h.wall_away(39, 24, 30); h.wall_away(51, 27, 30, side='e')
h.raws += [(0, x, y, themes.TINT['street_pale' if (x + y) % 2 else 'street_slate'][0]) for x in range(40, 51) for y in range(25, 33)]      # black and white, like every arcade anybody's ever been sold a hat in
# ---- the square.  Two suns were laid in it.  A line of newer stone goes in at one corner and out at the other, over one of them
SUN = K.STAMPS['lm_sun']['layers']; band = Canvas(92, 76, '.').area('#', (55, 34), (59, 34), (59, 36), (55, 39), (48, 43), (45, 44), (38, 44), (42, 42), (49, 38), (54, 35)) & (h.c == '_') & (h.ht == 4)
h.road(('street', 'slate'), band)
def sun(X, Y, but=None):
    at = [(X + i, Y + j, int(max(SUN[z][j][i] for z in range(3)))) for j in range(5) for i in range(5) if but is None or not but[Y + j, X + i]]
    h.raws += [(0, x, y, t) for x, y, t in at] + [(1, x, y, 0) for x, y, t in at]
sun(36, 38, band); sun(51, 38, band); sun(43, 9); sun(43, 57)                                       # two in the square, one at the foot of the stair, one where the two roads cross, that everybody coming in stops on
def put(*t):
    for n, x, y in t: h.put(n, x, y)
put(('lm_fountain', 43, 34)); h.tile('lm_grate', (56, 33), (57, 33), (58, 33))
# ---- forty.  Six by the pool, eight down to the square, four in the square itself, five under its wall, six where it falls again, eight round the basin and one in it; one by the gate and one in the Choir's close
TREES = [(54, 9), (55, 12), (54, 15), (64, 9), (65, 12), (63, 14),   (53, 22), (53, 25), (53, 28), (53, 31), (61, 24), (61, 27), (61, 30), (60, 32),   (58, 35), (53, 34), (50, 36), (45, 41),   (31, 46), (34, 46), (37, 46), (40, 46), (43, 46),
         (28, 51), (31, 52), (36, 51), (37, 54), (27, 54), (34, 56),   (19, 62), (18, 65), (20, 68), (24, 68), (28, 67), (30, 64), (23, 60), (30, 61), (24, 63),   (50, 65),   (17, 33)]
assert len(TREES) == 40
for x, y in TREES: h.tree('nt_tree_pink', x, y)
h.tile(5639, (56, 14), (55, 24), (55, 30), (62, 28), (33, 53), (30, 54), (36, 57), (29, 66), (21, 67), (26, 68)); h.tile(4941, (57, 14), (62, 25), (55, 27), (62, 31), (29, 53), (38, 53), (31, 66), (22, 68)); h.tile('cr_clear_c', (58, 11), (62, 10), (32, 56), (22, 64))
# ---- signs
put(('pf_pcsign', 26, 32), ('pf_signpost', 41, 63), ('pf_signpost', 39, 36), ('pf_signpost', 41, 14), ('pf_signpost', 82, 35), ('pf_signpost', 8, 35))
# ---- the foot of the stair, and the ministries.  Everybody who comes to the Chancery is asked to wait, so there are seats, a clock, and something to look at
put(('lm_statue', 41, 9), ('lm_statue', 48, 9), ('lm_bannerlamp', 42, 4), ('lm_bannerlamp_w', 49, 4), ('lm_clock', 24, 11), ('lm_news', 21, 13), ('pf_stonebench', 8, 15), ('pf_stonebench', 10, 15), ('pf_stonebench', 8, 12), ('pf_stonebench', 10, 12),
    ('topiary', 7, 12), ('topiary', 12, 12), ('topiary', 31, 12), ('topiary', 25, 12), ('gl_lamp', 14, 14), ('gl_lamp', 23, 15), ('gl_lamp', 33, 16), ('gl_lamp', 39, 16), ('topiary', 50, 12), ('gl_lamp', 0, 15), ('gl_lamp', 6, 15))
# ---- the Archive's having a wing put on it; the stone for it; the crane
put(('hb_crane', 77, 9), ('hb_crates4', 64, 18), ('hb_crates4', 75, 14), ('hb_boxes2', 68, 15), ('topiary', 69, 12), ('gl_lamp', 66, 14), ('gl_lamp', 80, 13), ('gl_lamp', 87, 14), ('hb_boxes', 75, 18))
# ---- the lane behind: back doors, ash cans, other people's sheets; nothing a minister would look at
put(('hb_washline', 12, 23), ('hb_barrels', 5, 24), ('hb_barrel2', 15, 25), ('hb_boxes', 21, 26), ('hb_cask', 27, 27), ('gl_lamp', 16, 27), ('gl_lamp', 33, 29), ('hb_washline', 1, 28), ('pf_logbench', 5, 27), ('hb_barrel2', 73, 25), ('hb_washline', 73, 28), ('hb_boxes2', 80, 27), ('gl_lamp', 81, 24), ('pf_well', 74, 30), ('hb_barrel2', 73, 33))
# ---- the Choir's close, with the one tree in it that isn't on the strip; the Center
put(('arch_rose', 17, 27), ('nt_azalea1', 19, 31), ('pf_logbench', 9, 35), ('gl_lamp', 8, 33), ('gl_lamp', 20, 33), ('gl_lamp', 27, 34), ('nt_azalea0', 6, 31))
# ---- the Arcade's court
h.tile('pf_lstring0', (41, 27), (44, 27), (47, 27), (50, 27)); h.tile('pf_lstring1', (42, 27), (45, 27), (48, 27)); h.tile('pf_lstring2', (43, 27), (46, 27), (49, 27))
put(('topiary', 40, 27), ('topiary', 50, 27), ('hb_tables', 43, 28), ('nt_azalea1', 64, 27), ('pf_logbench', 65, 30), ('hb_keg', 46, 25), ('pf_logbench', 48, 29), ('hb_boxes', 41, 29), ('topiary', 40, 32), ('topiary', 52, 32))
# ---- the square
put(('pf_stall0', 33, 41), ('pf_stall3', 56, 41), ('lamp_r', 32, 33), ('lamp_l', 57, 37), ('lamp_r', 41, 33), ('lamp_l', 48, 33), ('pf_logbench', 48, 43), ('pf_logbench', 41, 38), ('lm_news', 34, 38)); h.tile('hb_keg', (59, 42))
# ---- the law: the old town's hall with the proclamation outside it, the barracks, the yard they drill in
put(('lm_news', 72, 34), ('topiary', 66, 32), ('wr_rack', 76, 34), ('wr_rack', 82, 32), ('pf_hayrick', 88, 29), ('pf_hayrick', 88, 32), ('wr_picket', 85, 28)); h.rail(83, 27, 91, 34, gaps=((83, 31), (83, 32)))
put(('gl_lamp', 62, 36), ('gl_lamp', 74, 35), ('gl_lamp', 87, 35), ('gl_lamp', 5, 35), ('pf_planter3', 67, 39), ('pf_planter3', 75, 39), ('gl_lamp', 71, 38), ('pf_planter3', 82, 39), ('pf_planter3', 8, 39), ('pf_planter3', 13, 39), ('gl_lamp', 11, 38), ('gl_lamp', 24, 38))
# ---- the lane where the Festival's being made: banners off the line, masks, dancing
put(('pf_wagon', 0, 47), ('hb_rugline2', 8, 43), ('hb_dyeline', 7, 46), ('hb_dyeline', 27, 45), ('hb_rugline', 27, 47), ('hb_barrel2', 10, 41), ('hb_cask', 18, 43), ('pf_logbench', 46, 46), ('gl_lamp', 49, 46), ('gl_lamp', 20, 45), ('gl_lamp', 57, 45), ('hb_crates4', 14, 48))
put(('hb_tables', 58, 47), ('hb_tables', 64, 46), ('sh_crates', 74, 43), ('hb_boxes', 75, 46), ('lm_monitors', 79, 46), ('wr_supply', 88, 47), ('gl_lamp', 81, 44), ('hb_barrels', 67, 45), ('hb_boxes2', 87, 44))
# ---- the strangers' street.  The Eighteen Bells has run out of beds, and is feeding them outside
put(('umbrella', 22, 52), ('gl_lamp', 19, 53), ('hb_barrel2', 6, 55), ('pf_logbench', 3, 57), ('umbrella2', 45, 50), ('hb_barrel2', 44, 56), ('gl_lamp', 38, 57), ('gl_lamp', 54, 56), ('lm_news', 69, 56), ('pf_lantern', 81, 54), ('pf_wagon', 89, 60), ('hb_barrel2', 84, 56), ('hb_crates4', 84, 61), ('gl_lamp', 69, 54)); h.tile('hb_keg', (55, 57), (20, 53))
# ---- the fish steps: a stall, a slab and a tank, and the two that come with them
put(('hb_fishstall', 62, 51), ('hb_fish', 67, 52), ('hb_barrels', 67, 54), ('hb_boxes', 62, 56))
# ---- the gate: where you're looked at, where the horse is watered, where the cart's gone through
put(('mn_fountain', 40, 66), ('pf_stall2', 38, 61), ('lamp_r', 42, 66), ('lamp_l', 48, 66), ('hb_barrel2', 54, 62), ('gl_lamp', 54, 66), ('pf_wagon', 55, 70), ('hb_crates4', 59, 71), ('pf_wagon', 74, 69), ('hb_barrels', 78, 66), ('pf_hayrick', 79, 64), ('pf_hayrick', 78, 69), ('hb_shed', 79, 67),
    ('wr_supply', 66, 70), ('gl_lamp', 73, 66), ('gl_lamp', 79, 62), ('hb_barrel2', 87, 69), ('mn_fountain', 64, 64), ('sh_crates', 91, 69))
h.rail(61, 63, 66, 69, gaps=((61, 69), (62, 69)))                                                   # the only grass a horse gets between here and Meridian
# ---- under the wall, where the water goes out
put(('hb_washline', 1, 70), ('hb_washline', 7, 70), ('hb_washline', 13, 69), ('hb_barrel2', 5, 64), ('hb_cask', 5, 69), ('fw_wood', 4, 71), ('hb_barrel2', 15, 67), ('hb_dyeline', 16, 65), ('cv_tools', 33, 70), ('pf_logbench', 27, 70), ('gl_lamp', 11, 62), ('hb_boxes2', 33, 69))
# ---- who's here
L = h.life
L('SLOWPOKE', 17, 13, 'stands', face='up', why='is first in the queue at the Chancery; it was sent to keep somebody\'s place, in the spring'); L('TORKOAL', 17, 14, 'stands', face='up', why='is second'); L('SHUCKLE', 17, 15, 'stands', face='up', why='is third, and brought something to drink')
L('ESCAVALIER', 43, 8, 'stands', face='down', why='one side of the foot of the stair'); L('ESCAVALIER', 48, 8, 'stands', face='down', why='the other side'); L('PERSIAN', 37, 15, 'sleeps', face='left', why='on the Bank\'s mat, between the gargoyles; it thinks it is one')
L('GURDURR', 65, 16, 'walks', path=((76, 16),), face='right', why='carries stone along to the crane, one block at a time'); L('CONKELDURR', 78, 15, 'stands', face='left', why='minds the crane and shouts')
L('SALAMENCE', 84, 5, 'flies', path=((64, 3), (40, 4), (12, 3), (30, 6), (60, 5)), face='left', why='one of Ashkaar\'s, going round and round the rim till somebody blows a horn')
L('GOLDEEN', 59, 11, 'swims', path=((62, 11), (60, 13)), face='right', why='was put in the pool afterwards, so there would be something alive in it')
L('HERDIER', 57, 16, 'stands', face='left', why='sits by the same tree every day'); L('AUDINO', 60, 28, 'stands', face='right', why='sits by the same tree every day, with its ear against it'); L('LINOONE', 36, 48, 'sleeps', why='sleeps under the same tree every day')
L('GROWLITHE', 51, 67, 'stands', face='up', why='sits by the one at the gate, that is on its own; whoever that was had nearly got out'); L('CHIMECHO', 18, 31, 'flies', path=((19, 29), (16, 32), (18, 35)), face='left', why='hangs in the tree in the Choir\'s close, and rings when they come in on time')
L('CHATOT', 13, 36, 'stands', face='down', why='sings the top line'); L('JIGGLYPUFF', 15, 36, 'stands', face='down', why='sings the middle, and nobody is to listen too long'); L('LOUDRED', 17, 36, 'stands', face='down', why='has been asked to mouth the words'); L('KRICKETUNE', 15, 38, 'stands', face='up', why='conducts')
L('MEOWTH', 24, 28, 'stands', face='up', why='goes through the boxes behind the Center; they throw away good bandages'); L('BLISSEY', 21, 35, 'stands', face='down', why='stands outside the Center and looks people over as they go by')
L('MUDSDALE', 30, 38, 'walks', path=((21, 38),), face='left', why='brings flour from the Market Ring up to the tart stall, and goes back for more')
for x, y, f in ((35, 36, 'right'), (37, 35, 'down'), (36, 37, 'left')): L('PIDOVE', x, y, 'bolts', face=f, why='has the crumbs from the tart stall, till you walk through')

L('LEAVANNY', 36, 42, 'stands', face='left', why='cuts the ribbon for the weaver, eighteen colours, and never wastes any'); L('SWIRLIX', 55, 41, 'stands', face='right', why='is minding the tarts, and there are fewer than there were')
L('SMEARGLE', 53, 43, 'stands', face='up', why='chalks in the missing half of the sun every morning; it is always gone by night')
L('FALINKS', 85, 31, 'walks', path=((90, 31),), face='right', why='drills'); L('PAWNIARD', 87, 30, 'stands', face='right', why='is winning, against hay'); L('ARCANINE', 80, 35, 'sleeps', face='left', why='lies across the barracks\' front step; it is older than the captain')
L('CHARMELEON', 10, 46, 'stands', face='left', why='warms the irons for the Heraldry House: eighteen banners, and every one of them creased'); L('SPINDA', 6, 47, 'stands', face='left', why='is learning the dance for the opening, and it is not going well'); L('LUDICOLO', 4, 47, 'stands', face='right', why='is teaching it'); L('MIMEJR', 25, 48, 'stands', face='up', why='makes faces at the masks in the window, and waits for one to do it back')
L('PORYGON', 81, 47, 'stands', face='left', why='checks the professor\'s charts, and has found a mistake')
L('GLAMEOW', 64, 57, 'stands', face='right', why='has one end of a fish head'); L('PURRLOIN', 65, 57, 'stands', face='left', why='has the other end'); L('PELIPPER', 65, 59, 'stands', face='up', why='will have it in a minute')
L('ABOMASNOW', 62, 60, 'stands', face='right', why='came with the Isenmar pilgrims; it is the Peace of Plates, so it is only looking'); L('DRUDDIGON', 68, 60, 'stands', face='left', why='came with the Outrider; it is only looking back')
L('MUNCHLAX', 21, 55, 'stands', face='right', why='is under nobody\'s table in particular')
L('RAPIDASH', 42, 67, 'stands', face='left', why='has a drink before the hill'); L('TAUROS', 63, 66, 'stands', face='up', why='brought the wagon in, and has been let out of the shafts'); L('LUCARIO', 43, 70, 'stands', face='right', why='stands in the gate with its eyes shut and knows everybody who comes in')
L('POLIWHIRL', 18, 69, 'stands', face='up', why='does the city\'s sheets in what comes down from the palace'); L('POLIWAG', 29, 62, 'swims', path=((27, 62), (28, 63)), why='gets in the way'); L('KANGASKHAN', 11, 70, 'stands', face='right', why='takes the baskets round, with somebody riding in the front')
if __name__ == '__main__': h.paint(); print(len(TREES), len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
