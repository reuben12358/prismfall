"""The Necropolis of the Electors (208).
What it is: eighteen dead Electors in a room together, and it looks an awful lot as if the meeting's still going on.
The big thing: the benches.  Three of them, cut one above the other round the back of the spring, with the doors in the risers; and the First one at the top, by the statue.
What made it: the water made the round part, and that's all that was here.  Then one of them asked to be buried by the well they'd kept, and after that nobody wanted to be anywhere else.  Everything with a corner on it was cut for
somebody.  When the benches were full they went out along the gallery, towards the dunes, so as to see who's coming.
The doors: eighteen, and there are eighteen, and no two of them wanted the same thing.  They're listed further down.
Who's here: the ones who came with somebody and haven't gone home.  A Houndstone.  A Polteageist.  Klefki, that's got the keys.  A Xatu in the gallery, facing the way they all face.
The small places: the benches; the keeper's lodge by the way in; the two tombs like boxes in the west court; the long look, down the gallery to the daylight; and the room off it, very square and very clean, that they've started on
and nobody's talking about.
0 the floor, 1 and 2 the benches, 3 the top one and the landing under the palace."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 40; P1 = K.P1; C = lambda: Canvas(W, H, '.')
d = C()
# ---- the spring
d.area('~', (21, 18), (23, 18), (24, 19), (25, 20), (25, 22), (24, 23), (24, 24), (22, 25), (21, 24), (20, 23.4), (19, 22), (19, 20), (20, 19))
# ---- what's paved: the way in, the benches, and the gallery
d.area('_', (20, 26), (24, 26), (24, 39), (20, 39)); d.area('_', (14, 13), (31, 13), (31, 15), (14, 15)); d.area('_', (14, 10), (29, 10), (29, 12), (14, 12)); d.area('_', (17, 6), (30, 6), (30, 9), (17, 9)); d.area('_', (32, 26), (38, 26), (38, 30), (32, 30)); d.area('_', (30, 18), (44, 18), (44, 21), (30, 21))
h = Dyed(W, H, 57, rock('sand'), "0-39| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'pale')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]])
def hole(n, *polys):
    """everything's n high or more but for these holes"""
    m = np.zeros((H, W), bool)
    for p in polys: m |= C().area('#', *p)
    h.raise_(n, ~m)
hole(1, ((5, 14), (12, 14), (12, 15), (14, 16), (31, 16), (31, 17), (40, 17), (41, 16), (44, 15), (44, 22), (39, 22), (39, 32), (31, 32), (31, 25), (29, 24.6), (28.6, 26), (27, 28), (26, 30), (26, 39), (18, 39), (18, 37), (15, 37), (15, 33), (18, 33), (18, 31), (17, 29), (15, 27.4), (13, 29), (12.6, 32), (9, 32), (8, 30), (5, 29), (4.6, 24), (5.4, 20)))
hole(2, ((4, 13), (31, 13), (31, 15), (32, 16), (39, 16), (40, 15), (44, 14), (44, 23), (40, 23), (40, 33), (30, 33), (30, 26.6), (29, 28), (27, 31), (27, 40), (17, 40), (17, 38), (14, 38), (14, 32.4), (17, 32), (16, 30), (14, 29.6), (13.6, 33), (8, 33), (7, 31), (4, 30), (3.6, 24), (4.4, 19)))
hole(3, ((3, 12), (13, 12), (13, 10), (31, 10), (32, 13), (33, 15), (38, 15), (39, 14), (44, 13), (44, 24), (41, 24), (41, 34), (29, 34), (28, 32), (28, 40), (16, 40), (16, 39), (13, 39), (13, 32), (15, 31), (14.6, 34), (7, 34), (6, 32), (3, 31), (2.6, 24), (3.4, 18)))
hole(4, ((4, 6), (7, 6), (7, 4.6), (9, 4.6), (9, 6), (12, 6.4), (13, 7), (16, 7), (16, 5), (30, 5), (31, 6), (31, 9), (33, 11), (34, 14), (37, 14), (38, 13), (44, 12), (44, 25), (42, 25), (42, 35), (28, 36), (28, 40), (12, 40), (12, 35), (6, 35), (5, 33), (2, 32), (1.6, 24), (2.4, 17), (3, 10), (3, 8)))
hole(5, ((3, 5), (6, 5), (6, 3.6), (10, 3.6), (10, 5), (13, 5.4), (14, 6), (15, 6), (15, 4), (31, 4), (32, 5), (32, 9), (34, 10.4), (35, 13), (37, 12), (44, 11), (44, 40), (0, 40), (1.4, 17), (2, 8)))
hole(6, ((2, 4), (5, 4), (5, 2.6), (11, 2.6), (11, 4), (14, 4.4), (14.4, 3), (32, 3), (33, 4), (33, 8.6), (35, 9.6), (36, 12), (44, 12), (44, 40), (0, 40), (0.4, 17), (1, 7)))
hole(7, ((1, 3), (4, 3), (4, 1.6), (12, 1.6), (12, 3), (13.6, 2), (33, 2), (34, 3), (34, 8), (36, 8.6), (37, 11), (44, 11), (44, 40), (0, 40), (0, 6)))
# ---- the two like boxes, in the west court: rock that was left standing, and hollowed
h.raise_(1, C().area('#', (10, 16), (15, 16), (15, 20), (10, 20))); h.raise_(2, C().area('#', (11, 17), (14, 17), (14, 19), (11, 19)))
h.raise_(1, C().area('#', (8, 24), (12, 24), (12, 27), (8, 27)))
# ---- the bench they took back, at that end, for a bigger room; and the wall of the room they've started on, with a gap for one person and a barrow
h.raise_(3, C().area('#', (29, 9), (32, 9), (32, 12), (29, 12))); h.raise_(1, C().area('#', (30, 22), (35, 22), (35, 25), (30, 25))); h.raise_(1, C().area('#', (37, 22), (41, 22), (41, 25), (37, 25)))
h.settle(); h.ridges = True; h.ht[29:32, 13:18] = np.minimum(h.ht[29:32, 13:18], 1)
ONE = C().area('#', (14, 13), (31, 13), (31, 15), (14, 15)) & (h.ht == 1); TWO = C().area('#', (14, 10), (31, 10), (31, 12), (14, 12)) & (h.ht == 2)
for _, m in h.roads: m &= (h.ht < 4)
TOP = C().area('#', (4, 6), (7, 6), (7, 4.6), (9, 4.6), (9, 6), (12, 6.4), (13, 7), (16, 7), (16, 5), (30, 5), (31, 6), (31, 9), (14, 9), (13, 11), (4, 11)) & (h.ht == 3)
h.rocky |= (h.ht > 0) & ~ONE & ~TWO & ~TOP
h.wet &= h.ht == 0
h.flight(20, 15, 4, 1, 'bone'); h.flight(20, 12, 4, 1, 'bone'); h.flight(20, 9, 4, 1, 'bone'); h.flight(6, 11, 3, 3, 'bone')
# ---- brown's how it was, and the pale's been cut.  The dark's the rest of the hill
WAS = C().area('#', (0, 11), (5, 13), (5.6, 20), (5, 28), (8, 29), (9, 31), (13, 31), (14, 27), (15, 26), (18, 30), (18, 32), (14, 32), (11, 36), (0, 40)) | C().area('#', (26, 30), (27, 27), (28, 24), (30, 23), (31, 25), (31, 32), (33, 40), (26, 36), (26, 33))
near = ND.distance_transform_cdt(h.ht > 0, 'chessboard'); far = ND.distance_transform_cdt(h.ht >= 6, 'chessboard')
under = (h.ht >= 2) & C().area('#', (-1, 33), (6, 32.6), (9, 34), (13, 33.4), (13.6, 41), (-1, 41)) | (h.ht >= 3) & C().area('#', (28, 41), (28, 34.6), (32, 33.4), (38, 34), (42, 32.6), (45, 33), (45, 41)) | (h.ht >= 4) & C().area('#', (-1, 7), (1, 10), (1.6, 18), (1, 26), (2, 34), (-1, 34)) | (h.ht >= 3) & C().area('#', (42, 23.4), (45, 23), (45, 34), (42, 34)) | (h.ht >= 5) & C().area('#', (36, 5), (45, 5), (45, 14), (41, 13.4), (38, 12.4), (35, 9))
for y, x in np.argwhere((far > 1) | under): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, max(0, far[y, x] - 1) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
for y in range(15, 22): h.raws += [(2, 43, y, themes.SEAL)]                                   # the daylight.  The road starts a step before it
h.dyed = [(WAS, 'brown')]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); S, E_ = rock('sand'), rock('brown')
cone = lambda f, *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(f['big'])]; rubble = lambda f, *at: [h.tile(f['heap'][k], (x, y)) for x, y, k in at]
# ---- the eighteen, in the order they were cut
DOORS = [(25, 4), (18, 4),                              # the First, by the water, with a statue somebody else paid for; and the Second, who only wanted to be next to the First
         (16, 9), (18, 9), (24, 9), (27, 9),            # one who played; one who read; and two who never agreed about anything, with one lamp between them
         (15, 12), (18, 12), (25, 12), (28, 12),        # one who'd like the table left as it was; one who asked to be bricked up; one with a dog; one who was always late
         (16, 15), (18, 15), (26, 15),                  # one who asked for nothing; one with a guard; one who took a lot in with them, and look
         (12, 19), (9, 26),                             # one who had to have a building; and one who was hardly ever here
         (32, 16), (35, 16), (38, 16)]                  # and out along the gallery: a gardener; one who rang the bell; and the last one, that people still bring things to
for x, y in DOORS: h.mouth(x, y)
h.knock = DOORS
P(('lm_statue', 21, 5), ('nr_col', 24, 4), ('nr_col', 26, 4), ('fw_brazier', 20, 4), ('fw_brazier', 23, 4), ('mn_bust', 17, 4))
P(('mn_harp', 15, 9), ('mn_books', 19, 9), ('mn_books', 17, 9), ('pf_lantern', 25, 8))
P(('mn_clock', 29, 12), ('fw_brazier', 19, 15), ('fw_brazier', 24, 15)); T('mn_tea', (16, 13)); T('mn_dch_right', (14, 13)); h.raws += [(1, 18, 12, P1('nr_wall_m'))]; rubble(S, (25, 16, 1), (27, 16, 0))
P(('mn_armour', 17, 15), ('nr_col', 11, 19), ('nr_col', 13, 19)); T('wr_stakes', (28, 16)); T('hb_glint0', (26, 17)); T('hb_glint1', (28, 17))
T('cv_cart', (10, 27)); T('mn_globe', (8, 27)); T('wr_sacks', (11, 27))
P(('mn_palm', 31, 16), ('mn_candelabra', 37, 16), ('mn_candelabra', 39, 16), ('mn_palm', 34, 16)); T('mn_orchid', (40, 17)); T('mn_petals', (38, 18), (39, 18), (37, 17)); T('mn_deadplant', (30, 17)); T('mn_wax', (36, 17))
# ---- the landing under the palace, where the carpet stops
T('st_bone0', (7, 5)); T('st_bone2', (8, 5))
for j, r in enumerate(('n', 'c', 'c', 's')):
    for i, c in enumerate('wce'): T('mn_rugR_' + {'n': {'w': 'nw', 'c': 'n', 'e': 'ne'}, 'c': {'w': 'w', 'c': 'c', 'e': 'e'}, 's': {'w': 'sw', 'c': 's', 'e': 'se'}}[r][c], (6 + i, 7 + j))
P(('fw_brazier', 5, 6), ('fw_brazier', 10, 6)); T('mn_wax', (9, 10))
# ---- the keeper's lodge, and the way in
P(('fw_brazier', 19, 36), ('fw_brazier', 24, 36), ('hb_banner', 19, 30), ('hb_banner', 24, 30)); T('mn_table_s', (16, 34)); T('mn_chair_right', (15, 34)); T('cv_tools', (15, 36)); T('hb_keg', (16, 36))
# ---- the court, and the spring as it was before anybody
cone(E_, (6, 30), (14, 25), (27, 25)); rubble(E_, (5, 24, 0), (10, 30, 1), (16, 27, 0), (26, 28, 1), (29, 23, 0), (6, 16, 1)); cone(S, (5, 17)); T('cs_shell0', (18, 21), (24, 25)); T('cs_shell1', (20, 25)); P(('pf_stonebench', 16, 21))
# ---- the long look
P(('cv_shaft', 40, 17), ('cv_shaft', 36, 18)); T('wr_ripple0', (41, 21), (39, 20)); T('wr_ripple1', (42, 17), (37, 21)); rubble(S, (42, 21, 0), (41, 17, 1))
# ---- and the room they've started on
P(('mn_sheet_table', 34, 27), ('pf_lantern', 37, 25)); T('cv_chalkx', (36, 28)); T('cv_cart', (36, 26)); T('cv_tools', (32, 25)); rubble(S, (32, 31, 0), (33, 31, 1), (38, 31, 0))
# ---------------- who's here
L = h.life
L('HOUNDSTONE', 25, 13, 'sleeps', face='left', why="somebody's dog.  Still is")
L('POLTEAGEIST', 17, 13, 'stands', face='left', why="keeps it warm, in case the meeting stops for tea")
L('CHATOT', 24, 10, 'stands', face='left', why='reading back the minutes')
L('MIMIKYU', 30, 13, 'stands', face='down', why='sits at the end of the bench.  If you count quickly, it counts')
L('PAWNIARD', 18, 16, 'stands', face='down', why="changes the guard every hour.  There's only one of it, so that takes a while")
L('COMFEY', 15, 16, 'flies', path=[(16, 17)], face='right', why='brings flowers for the one that asked for nothing.  Nobody has told it')
L('SABLEYE', 27, 17, 'stands', face='up', why='it was like that when it got here')
L('KLEFKI', 18, 34, 'stands', face='right', why='has all eighteen keys, and nobody has ever asked for one')
L('XATU', 30, 19, 'stands', face='right', why="looks down the gallery with the rest of them.  Already knows who's coming")
L('BRONZONG', 35, 18, 'stands', face='down', why='the bell.  It came with the job')
L('SUDOWOODO', 33, 17, 'stands', face='down', why="the only one of the gardener's that never wanted watering")
L('LITWICK', 39, 18, 'stands', face='down', why="not one of the candles.  Hasn't said")
L('FRILLISH', 21, 20, 'swims', path=[(23, 22)], face='down', why="there's always been one in the spring.  Whether it's always been this one, nobody likes to ask")
L('GLAMEOW', 8, 9, 'sleeps', face='down', why='on the last bit of carpet before the stone starts')
L('DUSKULL', 12, 22, 'stands', face='left', why='likes hearing her do the voices.  She nearly has the ninth')
L('BALTOY', 7, 19, 'stands', face='down', why='going round, the way they do, in the one place with nothing on the floor')
L('GURDURR', 34, 25, 'stands', face='up', why="does the straight bits.  Doesn't ask who it's for")
L('DWEBBLE', 36, 29, 'stands', face='left', why='trying on the offcuts')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
