"""The Static Tunnels (604).
1. What it is: a tram line under a desert, and the desert's got in.
2. The one big thing: the sand.  Up on the Brass Dunes there's a dune that walked over the railway; this is the foot of it.  It broke the roof in over the east end and it's still coming, down the light, over the
   rails, out through the side of the tunnel and into the cave next door.  West of it everything's straight and everything's steel.  East of it nothing is.  Car No. 9 is where the two meet, with its nose in it.
3. Who lives here: whoever came down for the electricity, and whoever came in with the sand.  They've got as far as the car from either side.
4. Small places: the stop, with a clock and a shelter, and three waiting; the relay deck, where it all still hums, with a hole in the roof at one end and a Sunflora under it; the locker; the cistern; the heap; the
   vault, that nobody's been in since.
1 the line and the cave, 4 the deck and the locker, and the heap goes up to 4 by itself."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 44, 40
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '1'); T = lambda n, *p: lv.area(n, *p); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
# ---- what was built: the line, dead straight, the apron at the stop, the deck over it, the locker, the vault
box('_', 0, 18, 43, 22); box('_', 9, 15, 30, 17); box('_', 11, 6, 32, 14); lv.g[0:15, 0:36] = '4'; box('#', 11, 13, 32, 14); box('_', 3, 6, 8, 10); box('_', 9, 8, 10, 8); box('_', 21, 32, 22, 33); box('_', 19, 34, 24, 37)
# ---- what wasn't: the cave the line went past, till the side fell out between them
R((11, 23), (32, 23), (33, 25), (33, 30), (30, 32), (11, 32), (11, 28), (13, 26)); R((10, 30), (15, 31), (16, 34), (14, 36), (10, 35)); R((4, 29), (6, 28), (9, 28), (9, 32), (5, 32)); box('.', 9, 29, 10, 29); R((35, 28), (38, 27), (40, 29), (39, 32), (35, 32)); box('.', 34, 28, 34, 31)
box('_', 27, 12, 29, 14); box('_', 14, 12, 16, 14); box('.', 33, 24, 33, 30); box('.', 12, 5, 18, 5); box('.', 14, 4, 16, 4)
# ---- the water they cooled it with
d.area('~', (18, 26), (22, 26), (24, 27), (24, 30), (20, 30), (20, 29), (18, 28))
# ---- the sand
d.area('.', (35, -1), (41, -1), (41, 6), (44, 12), (44, 18), (31, 18), (31, 15), (34, 13), (35, 8))
d.area('=', (24, 18), (26, 15), (31, 15), (34, 10), (34, -1), (42, -1), (44, 11), (44, 23), (33, 23), (34, 27), (32, 31), (28, 30), (26, 28), (26, 24), (22, 23), (21, 20), on='._'); d.area('=', (12, 4), (18, 4), (17, 7), (15, 8), (13, 6), on='._')
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
h = Dyed(W, H, 57, rock('brown'), "0-39| 1", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron'), ('patch', 'cs_wet_')], steps='slate', shade='n', hedge='dry', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int); low[h.c == '~'] = 1
# ---- the heap comes down from the top of the map and spreads: each line of it by hand, the last row it gets to, column by column
heap = Canvas(W, H, '.').area('#', (34, -1), (42, -1), (42, 6), (44, 11), (44, 18), (30, 18), (30, 15), (34, 12)) & ground
def front(n, *steps):
    for (x, y), (x1, _) in zip(steps, list(steps[1:]) + [(W, 0)]): m = np.zeros((H, W), bool); m[:y + 1, x:x1] = True; low[m & heap] = n
front(1, (30, 18)); front(2, (31, 15), (32, 16), (34, 17), (40, 16), (42, 15)); front(3, (31, 11), (33, 12), (35, 13), (39, 12), (42, 11)); front(4, (34, 7), (35, 8), (37, 9), (40, 8), (41, 7)); front(5, (34, 3), (36, 4), (39, 3)); front(6, (34, 0), (37, 1), (39, 0))
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, 3)); mound = Canvas(W, H, '.').area('#', (28, 24), (31, 24), (32, 26), (30, 28), (28, 27)); h.ht[mound] = 2; sandy = heap | mound
h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= h.c == '~'; h.dyed = [(sandy, 'sand')]
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('E_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(14, 12, 3, 3, 'slate'); h.flight(27, 12, 3, 3, 'slate')
P = lambda *t: [h.put(*q) for q in t]
SAND0, SAND1 = 28382, 28383
# ---- the line
h.tile('lm_track_h', *[(x, 18) for x in range(0, 25)]); h.tile('cv_rail_h', *[(x, 18) for x in (25, 26, 27, 39, 42, 43)])
P(('lm_tram', 18, 17), ('pf_roadstone', 7, 21), ('lm_arclamp', 11, 20), ('lm_arclamp_off', 23, 21)); h.tile('lm_poster0', (6, 17)); h.tile('lm_poster1', (2, 17))
# ---- the stop.  The clock's right twice a day
P(('lm_shelter', 10, 15), ('lm_clock', 13, 14), ('lm_news', 17, 15), ('lm_bench', 19, 15))
# ---- the deck: the lever, what it works, and the blue line that runs to it from the locker door
P(('lm_monitors', 20, 5), ('lm_gen', 17, 6), ('lm_gen', 24, 6), ('lm_rack', 26, 6), ('lm_rack', 27, 6), ('cv_ladder', 30, 6), ('hb_boxes', 31, 8)); h.tile('lm_strip_h_on', *[(x, 8) for x in range(10, 22)]); h.tile('lm_gearbox', (22, 7))
h.tile('lm_railing_w', (18, 11)); h.tile('lm_railing_m', *[(x, 11) for x in range(19, 25)]); h.tile('lm_railing_e', (25, 11))
# ---- the locker
P(('hb_crates4', 4, 9), ('hb_barrel2', 3, 6))
# ---- the red line, from the vault door north to the ladder: it's what the vault wants
RH, RV = 'lm_cable_h', 'lm_cable_v'
h.tile(RV, (22, 32), *[(25, y) for y in range(13, 32)], *[(25, y) for y in (12, 10, 9)]); h.tile(RH, (22, 31), (23, 31), (24, 31), (25, 8), (26, 8), (27, 8), (28, 8), (29, 8))
# ---- the hole over the end of the deck
P(('cv_shaft', 14, 3, 99), ('cv_shaft', 15, 5, 99)); h.tile('gr_tuft0', (14, 6), (13, 5)); h.tile('gr_tuft1', (16, 5)); h.tile(SAND1, (17, 5))
# ---- the heap
for x, y in ((35, 2), (38, 5), (36, 9), (39, 11)): h.put('cv_shaft', x, y, 99)
h.tile('wr_ripple0', (36, 11), (39, 10), (34, 15)); h.tile('wr_ripple1', (38, 15), (36, 6), (41, 14)); h.tile('wr_ripple2', (37, 3), (39, 6), (33, 14), (37, 20), (40, 21), (35, 22), (29, 22)); P(('x_boulder_sandstone', 32, 16), ('x_boulder_sandstone', 42, 17)); h.tile(SAND0, (31, 23), (34, 18)); h.tile(SAND1, (36, 19), (30, 22), (32, 24), (26, 17))
# ---- the cave, the cistern, and the two that fell in
P(('cv_lamp_on', 17, 24), ('E_stal', 13, 24), ('E_stal', 32, 29), ('hb_barrel2', 17, 29)); h.tile('E_rock0', (34, 28), (34, 30), (34, 31), (12, 27)); h.tile('E_rock1', (14, 30), (29, 30), (6, 31), (37, 31)); h.tile('E_rubble0', (15, 27), (20, 24), (16, 31), (7, 29)); h.tile('cv_tools', (16, 30))
# ---- the service ladder
P(('cv_ladder', 12, 32), ('cv_lamp_on', 14, 33)); h.tile('wr_sacks', (11, 32), (10, 32))
# ---- the vault
P(('lm_case', 21, 35), ('lm_rack', 19, 34), ('lm_rack', 24, 34))
# ---- who lives here.  First, the queue
h.life('PAWMI', 10, 17, face='down', why="at the stop.  The board on the car says EVENTUALLY, and she takes it to mean today")
h.life('GOLETT', 11, 17, face='down', why="second in the queue.  It's been in longer ones")
h.life('FLAAFFY', 12, 17, 'sleeps', face='left', why="third.  Fell asleep standing up, and the lamp over it came on")
h.life('PAWMO', 17, 9, face='up', why="has both hands on the generator.  It isn't mending it")
h.life('KLINK', 23, 8, 'walks', [(23, 8), (24, 8), (24, 9), (23, 9)], face='left', why="looking for whatever it is in that rack that's going round at the wrong speed")
h.life('BRONZOR', 28, 6, face='down', why="stood up against the wall between two dials, being a third")
h.life('JOLTIK', 25, 24, 'walks', [(25, 24), (25, 25), (25, 26), (25, 27), (25, 26), (25, 25)], face='down', why="walks the red line up and down, having it a sip at a time")
h.life('JOLTIK', 26, 10, face='left', why="has found the join")
h.life('MAGNEMITE', 21, 16, 'flies', [(21, 16), (18, 16), (19, 16)], face='down', why="stuck to the roof of the car, and quite likes it")
h.life('TYNAMO', 21, 28, 'swims', [(21, 28), (23, 28), (22, 27), (20, 27)], face='right', why="in the cooling water, which comes out a bit livelier than it went in")
h.life('TYNAMO', 19, 27, 'swims', [(19, 27), (20, 28), (21, 27)], face='left', why="the other one.  They keep to opposite ends, or it hurts")
h.life('VOLTORB', 6, 7, face='down', why="in the locker, on the floor, between two things in balls, keeping very still")
h.life('ORTHWORM', 30, 20, face='left', why="came in under the heap and found a railway.  That's why the track stops where it does")
h.life('BALTOY', 36, 21, 'walks', [(36, 21), (37, 21), (37, 22), (36, 22)], face='down', why="came down in the sand still spinning and hasn't noticed the wind's stopped")
h.life('DRIFLOON', 37, 12, 'flies', [(37, 12), (39, 9), (38, 6), (36, 9)], face='up', why="blew in at the hole and is going back up by it, and keeps coming down again with the sand")
h.life('SANDILE', 32, 22, 'sleeps', face='left', why="asleep in the warm bit where the daylight's been, only its back showing")
h.life('TRAPINCH', 30, 29, face='up', why="sits at the bottom of the little heap with its mouth open, waiting for somebody to come over the top of it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
