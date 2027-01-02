"""The Grey Saltings (541).  The idea: the sea comes in here twice a day, and it has written its name all over the ground.
The big thing: one creek, drawn like a tree lying on its side.  The mouth is in the south-west, the trunk runs under both road bridges, and it branches and branches until the last of it is two steps wide and stops in the mud.
Everything you can stand on is what the water left.  The road only gets through because somebody planked it.
Who lives here: Nacli, that cross the road in a string between the pans and the chalk.  Flamigo in the pans nobody works any more.  Stunfisk in the mud.  Squawkabilly, in four colours, on the rise with the hide.  Salt
goes south on carts, wool comes in off the marsh, and children build castles that aren't always castles.
Small places: the barge HONEST WEIGHT, with her salt still in a heap and an anchor set up for her.  The Brinewife's Rest, fleece on the rack and a boat at the back: two gables of
the free port's blue tiles and a fire at both ends, because she built it out of what came down the road from Saltmere and off wrecks, and wet people have to be able to see it across the marsh (house and yard redone by Marl).  The boiling-house, its pans and its smoke.  The
Drowned Lane: ruts that go straight into the water, posts to show where it went, and a bell for when it comes back.  The crab ring.  And three boardwalks with a board missing, that aren't missing it at night.
Purple is sea lavender, red is samphire.  0 the marsh, 2 a ledge, 4 and 6 Brinecut."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- Brinecut: the one high thing on the map.  0 the marsh, 2 a ledge at its foot, 4 the shelf over the mine, 6 the top
U = Canvas(70, 110, '0')
U.area('2', (43, 8), (41, 13), (40, 19), (42, 26), (46, 32), (48, 36), (50, 36), (50, 8))
U.area('4', (72, -2), (47, -2), (47, 1), (45, 1), (45, 2), (43, 2), (43, 3.4), (42, 4), (42, 8), (44, 9), (46, 14), (44, 19), (45, 25), (48, 30), (50, 36), (64, 36), (67, 34), (72, 33)); U.area('6', (72, 8), (66, 8), (66, 7), (59, 7), (59, 5), (55, 5), (55, 4), (49, 4), (49, 10), (51, 13), (52, 18), (61, 18), (65, 15), (72, 15)); U.area('5', (60, 7), (66, 7), (66, 9), (60, 9))
U.area('1', (47, -2), (72, -2), (72, 1), (47, 1)); U.area('2', (48, 1), (72, 1), (72, 2), (64, 2), (64, 3), (58, 3), (58, 2), (48, 2)); U.area('3', (49, 2), (58, 2), (58, 3), (64, 3), (64, 2), (72, 2), (72, 4), (66, 4), (66, 5), (59, 5), (59, 4), (56, 4), (56, 3), (49, 3))
hts = U.g.astype(int)
# ---- the water.  One creek drawn as a tree lying on its side: the mouth in the south-west, the trunk going up to the north-east, and everything else a branch of it
d = Canvas(70, 110, '.')
def W(w, *p, mud=3): d.run('+', w + mud, *p, off='~'); d.run('~', w, *p)                              # a creek and the mud on both sides of it
W(6, (4, -3), (4.4, 1), (6, 4)); W(5, (6, 3), (8, 8), (7, 12), (7, 21), (5, 27), (7, 34), (4, 42), (3, 50))                                                                                       # the river, down from the dyers
d.area('+', (-2, 40), (5, 40), (8, 48), (8, 58), (12, 63), (12, 74), (18, 80), (18, 87), (14, 91), (12, 97), (14, 103), (13, 107.6), (5, 108.6), (-2, 108.4)); d.area('~', (-2, 42), (3, 42), (6, 50), (5, 58), (9, 64), (9, 74), (15, 80), (16, 82), (16, 86), (11, 91), (9, 97), (11, 104), (9.6, 106), (4, 107), (-2, 106.8))      # the estuary
W(5, (12, 80), (18, 79), (26, 79), (31, 78), (36, 77)); W(4, (35, 77), (41, 75), (46, 76), (50, 71), (54, 67)); W(3, (54, 68), (56, 62), (52, 56), (46, 53), (43, 48)); W(2, (43, 49), (45, 44), (51, 42), (56, 44), (58, 41))              # the trunk
W(2, (50, 55), (48, 59), (44, 59)); W(2, (56, 61), (60, 58), (60, 52), (57, 50)); W(2, (60, 55), (64, 54)); W(2, (44, 50), (40, 51)); W(2, (51, 42), (50, 46), (53, 48)); W(2, (54, 67), (60, 66), (62, 62))
W(3, (46, 76), (51, 79), (56, 79)); W(2, (56, 79), (61, 82), (60, 88), (63, 92)); W(2, (56, 79), (59, 75), (58, 71)); W(2, (51, 79), (51, 83), (54, 85)); W(2, (61, 85), (57, 90), (58, 95))
W(3, (37, 78), (41, 82), (39, 87)); W(2, (39, 86), (43, 90), (49, 90), (51, 94)); W(2, (41, 82), (46, 82), (47, 86)); W(2, (43, 90), (42, 95), (46, 96)); W(2, (39, 87), (38, 92))
W(3, (26, 78), (27, 71)); W(2, (27, 72), (23, 68), (24, 64)); W(2, (27, 71), (31, 68), (30, 64)); W(2, (24, 69), (21, 71))
W(4, (6, 38), (12, 39), (18, 36), (26, 39)); W(3, (27, 39), (28, 45), (32, 48)); W(2, (32, 48), (40, 47)); W(2, (18, 36), (19, 31), (15, 29)); W(2, (19, 32), (23, 31)); W(2, (28, 46), (23, 49), (23, 52)); W(2, (26, 39), (31, 37), (32, 32)); W(2, (31, 37), (33, 41)); W(2, (12, 39), (13, 44))
W(3, (4, 50), (11, 49), (17, 51)); W(2, (17, 51), (21, 55)); W(2, (17, 51), (18, 46), (21, 44)); W(3, (8, 65), (14, 66)); W(2, (14, 66), (18, 62), (17, 65)); W(2, (13, 66), (13, 71))
W(3, (7, 24), (13, 25), (19, 26)); W(2, (19, 26), (25, 24), (31, 26), (32, 22)); W(2, (25, 24), (26, 28), (24, 28)); W(2, (9, 11), (15, 12), (21, 12), (24, 14)); W(2, (15, 12), (17, 6), (21, 5)); W(2, (4, 27), (-2, 28)); W(2, (5, 13), (-2, 11))
d.area('.', (0, 80), (6, 79), (10, 82), (10, 86), (5, 88), (0, 87)); d.area('+', (0, 54), (3, 55), (3, 60), (0, 61)); d.area('+', (3, 94), (7, 95), (6, 100), (2, 101))                                     # the islet, and two banks that aren't quite land
# ---- the wood keeps to the east and the south
P = lambda *p: d.area('#', *p, on='.')
P((62, 17), (72, 14), (72, 112), (62, 112), (58, 104), (54, 107), (42, 108), (42, 112), (56, 112), (64, 100), (66, 92), (66, 84), (64, 78), (66, 70), (66, 50), (66, 41), (64, 38)); P((38, 107), (72, 107), (72, 112), (38, 112)); P((14, 106), (27, 106), (28, 112), (14, 112)); P((56, -2), (72, -2), (72, 16), (66, 14), (64, 6)); P((8, -2), (31, -2), (28, 3), (20, 2), (12, 4), (10, 2), (8, 1.6)); P((-2, -2), (1, -2), (1, 1), (-2, 2)); P((41, -2), (72, -2), (72, 9), (66, 8), (61, 6), (55, 5), (52, 2), (49, 1), (45, 3), (41, 3)); P((-2, 3), (0, 4), (0, 10), (-2, 12))
R = lambda w, *p: d.run('_', w, *p, on='.#+')
R(3, (36, -2), (36, 5), (34, 11), (35, 19), (37, 25), (36, 33), (36, 52), (34, 58), (34, 72), (33, 84), (36, 92), (33, 99), (33, 112)); R(3, (37, 36), (44, 38), (52, 37), (52, 36)); R(2, (52, 38), (60, 38), (60, 36)); R(2, (34, 60), (24, 60)); R(2, (26, 61), (20, 61)); R(2, (22, 60), (18, 60), (17, 61), (13, 61)); R(2, (13, 59), (13, 61)); R(2, (34, 91), (28, 91)); R(2, (29, 91), (29, 89)); R(2, (57, 20), (57, 18)); R(2, (45, 97), (36, 95))
# ---- what grows on it: sea lavender on the lobes the tide only reaches in spring, samphire red along the wettest edges, grass where it's dry
A = lambda k, *p: d.area(k, *p, on='.+')
A('"', (22, 2), (31, 2), (33, 7), (24, 7), (21, 6)); A('"', (27, 9), (33, 10), (33, 15), (28, 14)); A('"', (38, 0), (42, 0), (41, 7), (38, 6)); A('"', (37, 12), (41, 11), (39, 18), (37, 17)); A('"', (51, 20), (56, 21), (62, 20), (62, 29), (56, 31), (52, 27)); A('"', (52, 1), (58, 1), (63, 7), (63, 11), (58, 10), (53, 6))
A('"', (37, 57), (42, 60), (44, 66), (43, 71), (37, 71)); A('"', (38, 23), (41, 27), (44, 31), (47, 35), (42, 35), (38, 30)); A('"', (27, 49), (33, 51), (33, 55), (29, 57), (26, 55)); A('"', (60, 39), (65, 41), (66, 49), (62, 49), (60, 44)); A('"', (30, 86), (32, 86), (32, 99), (30, 99)); A('"', (36, 99), (41, 98), (41, 106), (36, 106)); A('"', (1, 81), (6, 80), (7, 82), (3, 82))
A('v', (9, 27), (14, 27), (16, 31), (12, 34), (9, 31)); A('v', (6, 42), (11, 42), (16, 41), (16, 47), (6, 47)); A('v', (46, 45), (49, 44), (50, 48), (56, 50), (56, 55), (52, 54), (47, 50)); A('v', (30, 70), (33, 71), (32, 74), (30, 76), (27, 76), (28, 72)); A('v', (54, 81), (60, 82), (59, 86), (55, 84)); A('v', (59, 94), (64, 94), (65, 98), (61, 103), (60, 98)); A('v', (20, 40), (24, 39), (25, 43), (23, 47), (20, 47)); A('v', (10, 13), (20, 13), (23, 15), (17, 15), (13, 17), (10, 17))
A('r', (10, 68), (12, 68), (12, 74), (15, 74), (15, 69), (18, 72), (18, 76), (13, 77), (10, 74)); A('r', (26, 62), (29, 63), (30, 66), (28, 69), (25, 69), (25, 65)); A('r', (52, 72), (57, 70), (57, 76), (52, 77)); A('r', (44, 92), (49, 92), (50, 95), (45, 95)); A('r', (42, 79), (49, 78), (50, 81), (43, 81)); A('r', (22, 27), (24, 27), (24, 30), (21, 30)); A('r', (57, 60), (60, 60), (60, 64), (57, 65)); A('r', (29, 40), (32, 41), (34, 45), (31, 45), (29, 43))
d.area('#', (-2, 108), (8, 108), (14, 107), (15, 112), (-2, 112))
COVER = d.text()
KEY = dict(v='tg_violet', r='tg_rust')
h = Sketch(70, 110, 56, rock('chalk'), '0-109| 0', COVER, KEY, wood=['nt_olive'], water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('auto', 'Gravel Spring', 'pf'), ('auto', 'DirtDark', 'rejuvenation'), ('patch', 'cs_wet_')], steps='chalk', sand='Sand shore')
h.ht = hts; h.settle(); h.wet &= h.ht == 0; h.rocky |= np.isin(h.ht, (1, 2, 3)) & ~h.box(47, 0, 69, 9); h.wild &= np.isin(h.ht, (0, 4, 6)) | h.box(47, 0, 69, 9)
h.flight(59, 32, 2, 4, 'chalk'); h.flight(56, 16, 2, 2, 'chalk')
h.keep(541, (13, 92, 29, 104)); h.lay(541, 10, 16, 33, 21, skip={4852, 4853, 4854, 4838}); h.house('mo19', 12, 58); h.house('gl_shed', 28, 88); h.put('pf_minemouth', 51, 33)
h.planks(35, 45, 37, 50, 'pier'); h.planks(33, 74, 35, 81, 'pier')
for b in ((16, 33, 21, 33), (25, 35, 25, 41), (25, 45, 31, 45), (44, 73, 44, 78), (14, 47, 14, 51), (52, 62, 58, 62)): h.bridge(*b, 'v' if b[0] == b[2] else 'jetty')
h.gaps = [(25, 38), (27, 45), (44, 77)]                                                               # the boards the rakers only lay at low water
def pan(k, x0, y0, x1, y1):                                                                         # a salt pan, its bund drawn round it
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.tile('%s_%s' % (k, (('n' if y == y0 else 's' if y == y1 else '') + ('w' if x == x0 else 'e' if x == x1 else '')) or 'c'), (x, y))
pan('brp', 17, 88, 21, 90); pan('brine', 23, 89, 26, 91); pan('brg', 53, 102, 58, 104); pan('brg', 54, 98, 57, 100)
for n, x, y in (('pf_roadstone', 38, 5), ('pf_signpost', 36, 103), ('hb_salt2', 24, 18), ('hb_salt1', 26, 20), ('hb_barrel', 9, 22),                          # HONEST WEIGHT and what's left of her cargo
                ('gw_rack', 18, 56), ('hb_barrels', 9, 57), ('hb_washline', 17, 53), ('pf_logbench', 8, 61), ('hb_boxes', 9, 54), ('hb_boat1', 9, 48), ('pf_well', 24, 56), ('hb_boxes', 15, 71), ('hb_keg', 17, 69), ('hb_keg', 19, 75),
                ('hb_salt0', 49, 39), ('wr_bonecart', 51, 39), ('hb_salt1', 54, 39), ('hb_crane', 61, 36), ('hb_crates4', 55, 36), ('hb_shed', 42, 64), ('pf_logbench', 41, 100), ('hb_barrel2', 42, 97), ('hb_keg', 50, 99),
                ('fw_smoke_a', 29, 81), ('hb_salt0', 24, 86), ('hb_salt2', 21, 85), ('hb_barrels', 31, 87), ('nt_log', 25, 88), ('hb_boat3', 36, 83), ('pf_bellpost', 19, 80), ('hb_boat2', 5, 86), ('hb_barrel', 7, 80),
                ('hb_post1', 11, 81), ('hb_post1', 14, 81), ('hb_post1', 11, 85), ('hb_post1', 14, 85), ('hb_post2', 36, 73), ('hb_post2', 32, 74), ('ck_boulder', 39, 27), ('ck_boulder', 45, 34), ('ck_boulder', 41, 9), ('pf_anchor', 27, 13)): h.put(n, x, y)
h.rail(43, 99, 49, 103, gaps=((45, 99), (46, 99)))                                                    # the crab ring
for n, *at in (('wr_rut0', (17, 84), (19, 84), (21, 84)), ('wr_rut1', (18, 84), (20, 84), (22, 83)), ('wr_sacks', (56, 40), (22, 88), (32, 89)), ('fw_drift1', (36, 54), (37, 56), (38, 55), (37, 54), (36, 57), (37, 55), (38, 53), (39, 54), (39, 56), (40, 55), (40, 53)), ('cs_shell0', (22, 74), (19, 77)), ('cs_shell1', (23, 76), (12, 104))): h.tile(n, *at)
for x, y in ((22, 14), (25, 14), (17, 7), (23, 4), (15, 27), (14, 29), (24, 31), (26, 28), (31, 21), (33, 32), (34, 40), (12, 44), (15, 44), (22, 43), (23, 52), (22, 53), (23, 56), (39, 50), (43, 58), (54, 48), (56, 49), (60, 41), (65, 53), (62, 61), (23, 63), (25, 63), (29, 63), (32, 63), (19, 62), (12, 71), (15, 71), (20, 71),
             (57, 70), (60, 71), (55, 84), (48, 87), (38, 93), (41, 96), (48, 96), (52, 95), (57, 95), (59, 95), (64, 93), (27, 84), (14, 90), (12, 98), (3, 14), (3, 25), (1, 54), (2, 94)): h.put('nt_reed1', x, y - 1)
for x, y in ((33, 24), (30, 53), (62, 72), (42, 70), (0, 82), (54, 30)): h.tree('nt_olive', x, y)
def band(w, *p): m = Canvas(70, 110, '.'); m.run('x', w, *p); return m.g == 'x'
bl = band(3, (5, -2), (5.5, 2), (7, 6), (8, 10)); h.dyes = {'r': band(3, (1.5, -2), (2, 2), (4, 6)) & ~bl, 'b': bl, 'y': band(3, (8, -2), (8.5, 2), (10, 5)) & ~bl}                  # the last of the dyers' colours, coming down from the Ford
L = h.life
L('NACLI', 33, 29, 'walks', path=[(41, 30)], face='right', why='the herd crosses here every hour, salt pan to chalk and back'); L('NACLI', 32, 30, 'walks', path=[(40, 31)], face='right', why='the herd crosses here'); L('NACLI', 34, 31, 'walks', path=[(42, 31)], face='right', why='the herd crosses here'); L('NACLI', 27, 19, 'stands', face='left', why='eating what is left of the cargo')
L('CRABRAWLER', 47, 101, 'stands', face='right', why='next bout'); L('CRABRAWLER', 48, 101, 'stands', face='left', why='next bout, other corner'); L('KRABBY', 51, 101, 'stands', face='left', why='wants a go, is too small')
L('FLAMIGO', 60, 102, 'stands', face='left', why='wading by the old pans, on one leg'); L('FLAMIGO', 51, 103, 'stands', face='right', why='the old pans went green and the flock moved in'); L('FLAMIGO', 58, 97, 'stands', face='down', why='the old pans went green and the flock moved in')
L('SQUAWKABILLY', 47, 67, 'stands', face='left', why='the first of the four colours'); L('SQUAWKABILLY', 48, 62, 'stands', face='up', why='the second'); L('SQUAWKABILLY', 46, 69, 'flies', path=[(41, 67), (44, 60), (50, 63)], why='the third, showing off')
L('STUNFISK', 56, 74, 'sleeps', why='flat in the mud, looks like the mud'); L('STUNFISK', 45, 87, 'sleeps', why='flat in the mud, looks like the mud')
L('SHELLOS', 17, 49, 'grazes', why='comes up the creek with the tide') if False else L('SHELLOS', 9, 44, 'grazes', why='comes up the creek with the tide and forgets to go back'); L('SHELLOS', 12, 46, 'grazes', face='left', why='follows the other one')
L('BUIZEL', 30, 79, 'swims', path=[(20, 80), (13, 79)], face='left', why='rides the ebb out past the lane posts and swims back up'); L('PSYDUCK', 47, 53, 'swims', path=[(51, 56), (54, 60), (50, 55)], why='has forgotten which creek it came up'); L('MANTYKE', 4, 70, 'swims', path=[(5, 77), (3, 66)], why='in off the sea with the tide')
L('CRAMORANT', 22, 82, 'stands', face='left', why='drying its wings by the tide bell'); L('SANDYGAST', 23, 74, 'stands', face='left', why='that one too'); L('WOOLOO', 20, 59, 'stands', face='up', why='being carded, whatever it thinks about it')
L('SKWOVET', 39, 43, 'stands', face='up', why='sitting on the forager\'s whole morning')
# ---- along the edge the trees are the next map's: its kinds, in its rows, so that it's one wood
def edge_wood(*strips):
    """(squares, trees, pitch, lean, at) for each edge; everything else keeps this map's own wood"""
    names, pitch, lean, at = h.woods; free = ~np.any([m for m, *_ in strips], axis=0); h.deepwood(names, pitch, lean, at, where=h.wild & free)
    for m, v in h.others: h.deepwood(v, pitch, lean, at, m & ~h.cleared & free); h.wild |= m & ~h.cleared
    for m, *w in strips: h.deepwood(*w, where=h.wild & m)
    h.woods = None
Y = np.arange(110)[:, None] * np.ones((1, 70), int); edge_wood((Y < 3, ['tr_oak'], (3, 2), (0, 1), (2, 0)))
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
