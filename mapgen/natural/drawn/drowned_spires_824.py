"""Aurelia, the Drowned Spires (824).
1. What it is: every light in Aurelia is still on.  It's been at the bottom of the sea three hundred years, and nobody lived long enough to tell anything to stop.
2. The one big thing: the royal road.  Down from the palace gate between its lamps, over three terraces, and off the edge where the lower town broke away; and the lamps go on down into the deep, still lit.
3. Who lives here: whatever the Gilders wound up and never told to stop, and whatever's moved in with it.
4. Small places: the cloister garden, which is still being watered; the fountain, which is still running; the last house before the edge, with its door on the drop; the cage they've let down from the harbour, and the
   cable going up; the statue of the King, which somebody took the trouble to hit in the face.
Which way it fell: down, all in one piece, and over to the right.  The left's the high side, and every column that went went that way.
BUILT OF       White stone, all of it the same white stone, and arches.  The palace is two tiers of them between round towers with a spire over the gate; the courts stand on them; the bridges are one each; the road in
               comes on them.  Under the sea that's all there is to a house: the roofs were wood, so you look down into every room, and the table's laid and the candle's lit.
ITS OWN        The palace front.  The left half's as they left it.  The right half went with the rest: one arch standing, one stump, the corner tower cut off at the second floor.
THE SPIRES     Round, white, twice as high as anything needs to be.  One stands in the middle of the city (the Middle Spire, over the bell), one over the bell house, and the others are further down with the lamps.
WHOSE HOUSE    The winchman's under the cliff, laid for four; the bell house; the reader's, on the royal road, with the chair pushed back; the last house before the edge, whose front went over, with a rocking horse in
               it and the light on; the Exchange, that's columns and what they held up; and the round house where the Gilders weighed it, with the chests open.
(Ford, 2027-01-02: the gate, the wall, the towers, the laboratory and the seven Lumen house fronts were painted by a script or brought in from outside; they're off.  The ground, the streets, the people and the Pokemon
are the first artist's.  The stairs had been recoloured and are the real white steps now, with their balustrades.)
Heights: 20 the palace, 16 the courts, 12 the lower town, 10 the gallery; and under every edge its own few lines, and then the deep."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 76, 64; P1 = K.P1; DEEP = RC.vauto('rejuvenation', 'Sea deep', 0)
class Sunk(Hung):
    """Hung, with the deep where the sky would be, and doors that are shut (h.knock)"""
    def brush(self, L, ts):
        super().brush(L, ts)
    def late(self, L):
        Sketch.late(self, L); near = ND.binary_dilation(self.sky, np.ones((3, 3)))
        for y, x in np.argwhere(near & (L[0] == 0)): L[0, y, x] = DEEP
        for y, x in np.argwhere(self.sky): L[:, y, x] = DEEP, 0, 0
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'"); under = []
M = lambda *p: Canvas(W, H, '.').area('#', *p)
def body(n, *p): m = M(*p); d.g[m & (d.g == "'")] = ':'; under.append((n, m))
def ground(n, *p): under.append((n, d.area('.', *p)))
# ================ the cliff it was built up, and came down
d.area('#', (-1, -1), (77, -1), (77, 1), (66, 3), (59, 7), (54, 11), (51, 14), (26, 14), (26, 19), (13, 19), (10, 23), (10, 31), (9, 37), (9, 46), (10, 52), (8, 58), (4, 61), (2, 65), (-1, 65))
# ================ the palace terrace, over the deep at its right-hand end
for i in range(6): body(14 + i, (26 if i > 1 else 47, 14), (51, 14), (51, 25 - i), (26 if i > 1 else 47, 25 - i))
ground(20, (26, 14), (51, 14), (51, 19), (26, 19))
# ================ the two courts, and the crack between them
for i in range(4): body(12 + i, (10, 24), (31, 24), (32, 34 - i), (28, 37 - i), (10, 37 - i)); body(12 + i, (34, 24), (49, 24), (49, 31 - i), (47, 37 - i), (34, 37 - i))
ground(16, (24, 19), (26, 19), (26, 22), (31, 22), (32, 27), (31, 31), (28, 33), (10, 33), (10, 24), (12, 19)); ground(16, (34, 22), (47, 22), (49, 26), (48, 30), (46, 33), (35, 33), (33, 29))
# ================ the lower town, what's left of it
for i in range(4): body(8 + i, (9, 50), (28, 48), (26, 55 - i), (21, 59 - i), (15, 61 - i), (9, 58 - i)); body(8 + i, (31, 50), (50, 49), (48, 59 - i), (42, 61 - i), (36, 61 - i), (31, 57 - i))
ground(12, (9, 36), (27, 36), (29, 42), (28, 48), (25, 52), (20, 55), (14, 57), (10, 54), (9, 46)); ground(12, (31, 36), (48, 36), (50, 41), (50, 48), (48, 51), (48, 55), (42, 55), (41, 58), (36, 58), (35, 54), (32, 53), (30, 47))
# ================ the right-hand side, which went furthest
for i in range(3): body(9 + i, (53, 38), (71, 38), (71, 44 - i), (69, 45 - i), (53, 45 - i))
for i in range(3): body(7 + i, (51, 46), (71, 46), (70, 53 - i), (64, 57 - i), (56, 58 - i), (52, 54 - i))
ground(12, (53, 23), (57, 21), (70, 21), (74, 25), (75, 31), (77, 31), (77, 38), (72, 38), (71, 42), (53, 42), (52, 36), (51, 29)); ground(10, (53, 43), (69, 43), (72, 47), (69, 52), (62, 54), (55, 55), (51, 50))
# ================ and a piece of the road that didn't go all the way
for i in range(2): body(6 + i, (50, 61), (56, 61), (55, 65 - i), (50, 65 - i))
ground(8, (50, 59), (55, 58), (56, 61), (55, 63), (50, 63))
r = lambda ch, w, *p: d.run(ch, w, *p, on='.')
r('_', 6, (39, 13), (39, 60)); d.area('_', (27, 14), (50, 14), (50, 18), (27, 18), on='.'); d.area('_', (35, 25), (43, 25), (43, 32), (35, 32), on='.'); d.area('_', (34, 43), (45, 43), (45, 50), (34, 50), on='.'); d.area('_', (50, 59), (55, 59), (55, 63), (50, 63), on='.')
r('_', 3, (47, 27.5), (33, 27.5)); r('_', 3, (32, 27.5), (21, 27.5)); d.area('_', (20, 24), (29, 24), (29, 30), (20, 30), on='.'); r('_', 4, (20, 27), (20, 48)); r('_', 3, (28, 46.5), (13, 48.5)); r('_', 3, (31, 46.5), (36, 46.5))
r('_', 3, (42, 39.5), (61, 39.5)); r('_', 5, (56, 34.5), (77, 34.5)); r('_', 4, (60, 27), (60, 50)); r('_', 4, (53, 50), (69, 50))
for x, y, x1, y1 in ((27, 26, 28, 27), (21, 29, 22, 30), (38, 53, 39, 54), (36, 50, 36, 51), (34, 43, 35, 44), (44, 48, 45, 49), (66, 50, 68, 51), (63, 33, 64, 33), (19, 41, 19, 42), (53, 50, 54, 51), (47, 16, 48, 17), (70, 36, 71, 36)): d.g[y:y1 + 1, x:x1 + 1] = np.where(d.g[y:y1 + 1, x:x1 + 1] == '_', '.', d.g[y:y1 + 1, x:x1 + 1])                    # paving that's lifted
G = lambda k, *p: d.area(k, *p, on='.')
G('"', (9, 37), (18, 37), (17, 42), (13, 44), (9, 43)); G('"', (22, 37), (26, 37), (29, 42), (27, 44), (23, 41)); G('"', (42, 41), (47, 42), (50, 45), (50, 48), (47, 48), (44, 44)); G('"', (53, 32), (56, 33), (57, 37), (54, 36)); G('"', (63, 38), (68, 37), (73, 37), (70, 42), (65, 42)); G('"', (62, 27), (67, 30), (73, 26), (75, 31), (66, 32)); G('"', (53, 44), (58, 44), (57, 47), (53, 48)); G('"', (11, 28), (15, 29), (17, 32), (11, 32)); G('"', (62, 52), (69, 51), (64, 54))
G('=', (10, 24), (13, 24), (15, 27), (12, 29), (10, 28)); G('=', (9, 45), (13, 44), (14, 50), (12, 55), (9, 52)); G('=', (31, 48), (34, 49), (35, 53), (31, 53)); G('=', (33, 23), (36, 23), (35, 26), (33, 29)); G('=', (51, 27), (54, 27), (54, 32), (51, 32))                      # the silt's drifted up against the high side of everything
d.g[44:49, 37:42] = '.'; d.g[19:23, 40:43] = '.'; d.area('_', (41, 21), (43, 21), (43, 26), (41, 26), on='.')
COVER = d.text().replace(":*", "'*")
G4 = [[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]]
h = Sunk(W, H, 57, rock('sand'), "0-63| 0", COVER, {}, water=('auto', 'Sea deep', 'rejuvenation'), roads=[('street', 'pale'), ('patch', 'cs_wet_')], steps='chalk', shade='n', hedge='night', ground=G4, ease=False)
cliff = d.g == '#'; h.sky = d.g == "'"; h.rocky |= (d.g == ':') | cliff; h.ridges = True; h.iron = []; h.knock = (); h.ht[:] = 0; h.wild[:] = False
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
ix = ND.distance_transform_edt(d.g != '.', return_distances=False, return_indices=True); near = h.ht[ix[0], ix[1]]; far = ND.distance_transform_cdt(np.pad(d.g != '.', 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht[cliff] = (near + np.minimum(far, 4))[cliff]; h.settle(); h.dyed = [(cliff, 'slate')]
h.raws += [(0, int(x), int(y), P1('L_m%d%s' % (min(3, max(0, (far[y, x] - 1) // 2)), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))) for y, x in np.argwhere(cliff)]
STEPS['marble'] = (max(K.STAMPS['stw_stair_long']['layers'][z][6][1] for z in range(3)),) * 3; TREAD = STEPS['marble'][0]; BLACK = P1('L_m3a'); FLAG = 28400
def st(name, c, r, x, y, under=None, z=1):
    """one square of the white stone, set into a rock face, over the drop or on a street alike; under: what shows through it"""
    t = max(K.STAMPS[name]['layers'][q][r][c] for q in range(3)); h.iron += ([] if under is None else [(0, x, y, under)]) + ([(1, x, y, t), (2, x, y, 0)] if z == 1 else [(2, x, y, t)])
def col(name, c, rows, x, y, under=None):
    for j, r in enumerate(rows): st(name, c, r, x, y + j, under)
def drum(x, y, rows, shade=True, under=None):
    """a round tower, as many courses of it as are left"""
    for j, r in enumerate(rows):
        for c in (0, 1): st('stw_tower_round', c, r, x + c, y + j, under)
        if shade and j > len(rows) - 3 and r > 3: st('stw_tower_round', 2, r, x + 2, y + j, z=2)
def arcade(cols, x, y, rows, under=BLACK):
    """a run of arches, two columns of pier (1, 2) and then the arch (3, 4, 0): cols says which, by hand, because it's broken in places"""
    for i, c in enumerate(cols):
        if c is None: continue
        for j, r in enumerate(rows): st('stw_bridge_land', c, r, x + i, y + j, under)
def sill(y, *xs):
    for x in xs: st('stw_wall_m', 0, 2, x, y)
def lit(*at):
    """a lamp in an archway.  They never went out"""
    h.iron.extend((1, x, y, HEAD) for x, y in at); h.iron.extend((2, x, y, 505) for x, y in at)
def rails(x0, x1, y, rows, a, b):
    """the balustrade down both sides of a flight of steps; a, b: what the two posts at the top stand on"""
    col('stw_stair_long', 0, rows[:1], x0, y, a); col('stw_stair_long', 2, rows[:1], x1, y, b); col('stw_stair_long', 0, rows[1:], x0, y + 1); col('stw_stair_long', 2, rows[1:], x1, y + 1)
def span(x0, x1, y0, y1, arch):
    """a bridge that held: the same paving, a parapet on the far side, and on the near side a parapet with the arch under it"""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1): h.iron += [(0, x, y, FLAG), (1, x, y, 0), (2, x, y, 0)]
        st('stw_wall_m', 0, 0, x, y0 - 1)
    arcade(arch, x0, y1 + 1, (0, 1), DEEP); h.iron += [(2, x, y1 + 1, 505) for x in range(x0, x1 + 1)]
HEAD = [int(K.STAMPS['lm_arclamp']['layers'][z][0][0]) for z in (2, 1) if K.STAMPS['lm_arclamp']['layers'][z][0][0]][0]
h.iron += [q for x, y in ((36, 54), (36, 55), (37, 56), (38, 56), (39, 56), (40, 55), (41, 55), (38, 57), (39, 57), (40, 56), (41, 56), (39, 58), (37, 55), (38, 55), (39, 55)) for q in ((0, x, y, FLAG), (1, x, y, 0), (2, x, y, 0))]          # and here's where the road goes over
span(31, 34, 26, 28, (3, 4, 4, 0)); span(28, 31, 45, 47, (3, 4, 4, 0)); span(49, 53, 38, 40, (3, 4, 4, 4, 0))
h.flight(41, 18, 2, 4, 'marble'); h.flight(36, 32, 6, 4, 'marble'); h.flight(18, 32, 4, 4, 'marble'); h.flight(58, 41, 4, 2, 'marble')
h.raws += [q for x, y in ((36, 18), (37, 18), (38, 18), (39, 18), (40, 18), (36, 19), (37, 19), (40, 19), (36, 20), (40, 20), (40, 21), (39, 21)) for q in ((1, x, y, TREAD), (2, x, y, 505))]                                   # the rest of the grand stair
# ================ the palace.  Two tiers of arches between round towers, and the gatehouse in the middle with the King's window over the gate and a spire over that.  The left half's as they left it
BRICK = max(K.STAMPS['stw_wall_m']['layers'][z][1][0] for z in range(3))
for i in range(5):                                                                                 # the gate, the window with its balcony, the parapet, the spire
    col('stw_arch_wide', i, (0, 1, 2), 36 + i, 11, BLACK); col('stw_arch_great', i, range(5), 36 + i, 6, BLACK)
    for j in range(5):
        if any(K.STAMPS['stw_tower_step']['layers'][z][j][i] for z in range(3)): st('stw_tower_step', i, j, 36 + i, j)
    st('stw_tower_step', i, 5, 36 + i, 5, BLACK); st('stw_wall_m', 0, 0, 36 + i, 5, z=2)
for x in (37, 38, 39): h.iron += [(0, x, 13, TREAD), (2, x, 12, 505)]
for x in (36, 40): h.iron += [(0, x, 13, FLAG)]
arcade((3, 0, 1, 2, 3, 0), 28, 10, (0,), BRICK); arcade((3, 0, 1, 2, 3, 0), 28, 11, (1, 2)); arcade((3, 0, 1, 2, 3, 0), 28, 6, (0, 1, 2))
for x in (28, 29, 32, 33): st('stw_wall_m', 0, 1, x, 9); st('stw_wall_m', 0, 2, x, 13, FLAG)
for c in (0, 1): st('stw_tower_round', c, 3, 30 + c, 9); st('stw_tower_round', c, 5, 30 + c, 13, FLAG)
drum(26, 4, (0, 1, 2, 3, 4, 3, 4, 3, 4), False); drum(34, 2, (0, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4), False)
for x in (26, 34, 41, 49):
    for c in (0, 1): st('stw_tower_round', c, 5, x + c, 13, FLAG)
lit((29, 8), (32, 8), (29, 12), (32, 12), (37, 8), (39, 8))
# the right half went with the rest.  One arch, a bit of the lower tier, and the stump of the corner tower
arcade((3, 0, 1, 2, 3), 43, 10, (0,), BRICK); arcade((3, 0, 1, 2, 3), 43, 11, (1, 2)); arcade((3,), 43, 6, (0, 1, 2))
for x in (43, 44): st('stw_wall_m', 0, 1, x, 9); st('stw_wall_m', 0, 2, x, 13, FLAG)
st('stw_wall_m', 0, 2, 47, 13, FLAG)
for c in (0, 1): st('stw_tower_round', c, 5, 45 + c, 13, FLAG)
drum(41, 5, (0, 1, 2, 3, 4, 3, 4, 3), False)
for c, x in ((1, 45), (2, 46)): st('stw_wall_ruin', c, 0, x, 9)
drum(49, 11, (3, 4), False); st('stw_wall_ruin', 1, 0, 49, 10); st('stw_wall_ruin', 2, 0, 50, 10)
lit((43, 12), (47, 12))
# ================ what holds the palace up: the terrace wall, either side of the grand stair, as far as it's still there
MUD = P1('L_f0'); rails(35, 43, 18, (5, 6, 6, 7), FLAG, FLAG)
for x in (30, 31, 32, 33, 34, 44, 45, 46, 47): st('stw_wall_m', 0, 0, x, 18, MUD if x == 47 else FLAG); col('stw_wall_m', 0, (1, 1, 2), x, 19, MUD)
for i in (3, 4, 5): st('stw_wall_doors', i, 0, 28 + i, 20, BLACK); st('stw_wall_doors', i, 1, 28 + i, 21, MUD)
for c, x in ((0, 48), (6, 49)): col('stw_wall_ruin', c, (0, 1), x, 19)
# ================ the two courts stand on walls as well.  The left one's the cloister: three arches, and the garden in front of them
rails(17, 22, 32, (5, 6, 6, 7), MUD, MUD); arcade((0, 1, 2, 3, 0, 1, 2), 10, 32, (0,), MUD); arcade((0, 1, 2, 3, 0, 1, 2), 10, 33, (1, 2))
h.iron += [(2, x, 32, 505) for x in range(10, 17)]
for x in (10, 13, 14): st('stw_wall_m', 0, 2, x, 35, MUD)
for x in (11, 15):
    for c in (0, 1): st('stw_tower_round', c, 5, x + c, 35, MUD)
lit((13, 34))
for x in (23, 24): col('stw_wall_m', 0, (0, 1, 1, 2), x, 32, MUD)
for c, x in ((1, 25), (6, 26)): col('stw_wall_ruin', c, (0, 1), x, 33)
rails(35, 42, 32, (5, 6, 6, 7), MUD, MUD)
for x in (34, 43): col('stw_wall_m', 0, (0, 1, 1, 2), x, 32, MUD)
col('stw_wall_ruin', 0, (0, 1), 44, 34)
rails(57, 62, 41, (5, 7), FLAG, MUD)
for x in (54, 55, 56, 63, 64, 65, 66): st('stw_wall_m', 0, 0, x, 41, FLAG if x < 57 else MUD); st('stw_wall_m', 0, 2, x, 42, MUD)
# ================ the aqueduct, that was the road into town.  It still goes to the Drownings, if you don't look down
for x in (74, 75): st('stw_wall_m', 0, 0, x, 31)
arcade((3, 0, 1, 2, 3), 71, 37, (0, 1, 2), DEEP)
for c in (0, 1): col('stw_tower_round', c, (3, 4, 5), 73 + c, 40, DEEP)
# ================ the houses.  The sea had the roofs; the rest is how they left it
def walls(x0, x1, y0, y1, yf, yb):
    """four walls seen from above with no roof on: the far one at y0, the room from there to y1, the front one's top at y1 and its face from yf to its foot at yb"""
    for x in range(x0, x1 + 1):
        c = 0 if x == x0 else 2 if x == x1 else 1; st('stw_tower_sq', c, 0, x, y0); st('stw_tower_sq', c, 2, x, y1); h.iron += [(2, x, y0, 505)]                  # nobody walks along the top of a wall
        for y in range(y0 + 1, y1): c != 1 and st('stw_tower_sq', c, 1, x, y)
        for y in range(yf, yb): st('stw_tower_sq', c, 3, x, y)
        st('stw_tower_sq', c, 4, x, yb)
    for y in range(y0 + 1, yb + 1): st('stw_tower_sq', 3, 1 if y == y0 + 1 else 2 if y == y0 + 2 else 3 if y < yb else 4, x1 + 1, y, z=2)
def floor(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.iron += [(0, x, y, P1(t)), (1, x, y, 0), (2, x, y, 505)]
def stood(name, x, y):
    """a thing in a house nobody can get into"""
    Q = K.STAMPS[name]
    for j in range(Q['h']):
        for i in range(Q['w']):
            t = max(Q['layers'][z][j][i] for z in range(3)); h.iron += [(1, x + i, y + j, t), (2, x + i, y + j, 505)] if t else []
# the winchman's house, under the cliff.  The table's laid for four
floor('fl_seatile', 18, 15, 22, 19); walls(18, 22, 15, 19, 20, 22)
for i in range(3): col('stw_gate_door', i, (0, 1, 2), 19 + i, 20)
for n, x, y in (('mn_dt_nw', 19, 17), ('mn_dt_n', 20, 17), ('mn_dt_ne', 21, 17), ('mn_dt_sw', 19, 18), ('mn_dt_s', 20, 18), ('mn_dt_se', 21, 18), ('mn_dch_down', 19, 16), ('mn_dch_down', 21, 16)): stood(n, x, y)
h.iron += [(2, x, y, P1(n)) for n, x, y in (('mn_dt_plate', 19, 17), ('mn_dt_cand', 20, 17), ('mn_dt_plate', 21, 17))]
# the bell tower: a square house, and the tower goes up out of the middle of it, past where the light stops
floor('L_f0', 12, 15, 16, 17); walls(12, 16, 15, 17, 18, 23); floor('L_f0', 13, 9, 15, 11); walls(13, 15, 9, 11, 12, 17)
for x in range(12, 17): st('stw_tower_sq', 0 if x == 12 else 2 if x == 16 else 1, 2, x, 17, BRICK)
for i in range(3): col('stw_gate_open', i, (0, 1, 2), 13 + i, 21, BLACK if i == 1 else None)
h.iron += [(0, 14, 23, MUD), (2, 14, 23, 505)]
for x, y in ((14, 13), (13, 19), (15, 19)): col('stw_wall_windows', 6, (0, 1), x, y)
# the narrow house on the royal road: somebody's books, and the chair pushed back
floor('fl_parquet', 31, 35, 34, 39); walls(31, 34, 35, 39, 40, 42)
for n, x, y in (('mn_books2', 32, 36), ('mn_chair_left', 33, 38), ('mn_globe', 32, 38)): stood(n, x, y)
for x in (32, 33): col('stw_wall_windows', 6, (0, 1), x, 40)
# the last house before the edge.  The front's gone over, so you can see in.  They left the light on for somebody
floor('fl_carpet', 44, 49, 47, 54); walls(44, 47, 49, 54, 54, 54)
for c, x in ((0, 44), (1, 45), (5, 47)): col('stw_wall_ruin', c, (0, 1), x, 53)
h.iron += [(0, 46, 54, P1('fl_carpet')), (1, 46, 54, 0), (2, 46, 54, 505)]
for n, x, y in (('mn_candelabra', 46, 50), ('mn_rocking', 45, 52), ('mn_trunk_open', 45, 50)): stood(n, x, y)
# the Exchange: a floor, and columns, and what the columns held up.  The right-hand end of it's lying on the step
floor('fl_diamond', 53, 22, 61, 25)
for i, c in enumerate((0, 1, 2, 3, 4, 5, 6)): st('stw_wall_ruin', c, 0, 53 + i, 21, MUD); st('stw_wall_ruin', c, 1, 53 + i, 22)
for x in range(53, 60): st('stw_bridge_land', 9, 0, x, 23, BRICK); h.iron += [(0, x, y, BLACK) for y in (24, 25)]
for x in range(53, 62): h.iron += [(0, x, 26, TREAD), (1, x, 26, 0), (2, x, 26, 505)]
for x in (53, 55, 57, 59): stood('lm_pillar', x, 24)
lit((54, 25), (56, 25), (58, 25)); stood('nr_colfall', 60, 24); stood('nr_col', 61, 22)
for r, x, y in ((1, 47, 17), (0, 49, 17), (1, 45, 55), (0, 46, 57), (1, 60, 25)): st('stw_rubble', 0, r, x, y)
# the round house where they weighed it.  The chests are open and there's nothing in them
floor('fl_yellow', 66, 22, 70, 24)
for i in range(5):
    for j in (0, 1):
        if any(K.STAMPS['stw_bastion_back']['layers'][z][j][i] for z in range(3)): st('stw_bastion_back', i, j, 66 + i, 21 + j)
    for j in range(5):
        if any(K.STAMPS['stw_bastion']['layers'][z][j][i] for z in range(3)): st('stw_bastion', i, j, 66 + i, 23 + j)
for n, x, y in (('mn_trunk_open', 67, 23), ('mn_trunk_open', 69, 23), ('mn_candelabra', 68, 22)): stood(n, x, y)
for i in range(3): col('stw_gate_low_door', i, (0, 1), 67 + i, 26)
# ================ the spires.  This is what you see first, coming down: how many of them there were
drum(44, 15, (0, 1, 2, 3, 4, 3, 4, 3, 4, 3, 4, 5))
# and the ones that are further down, and the end of an arcade
drum(62, 7, (3, 4, 3, 5)); st('stw_wall_ruin', 1, 0, 62, 6); st('stw_wall_ruin', 2, 0, 63, 6); st('stw_rubble', 0, 1, 65, 9); drum(70, 13, (0, 1, 2, 3, 4, 3, 4, 5)); drum(73, 52, (0, 1, 2, 3, 4, 3, 5))
arcade((1, 2, 3, 0, 1, 2, 3), 62, 58, (0, 1, 2), DEEP)
for x in (62, 66):
    for c in (0, 1): st('stw_tower_round', c, 5, x + c, 61, DEEP)
# ================ the cage they came down in, and the cable to the harbour
h.put('lm_lift', 24, 18); h.iron += [(2, 24, y, P1('lm_cable_v')) for y in range(0, 18)]
# ================ the bells
for x, y in ((16, 25), (36, 26), (14, 44)): h.put('vb_bell', x, y)
h.put('lm_sun', 37, 44); h.put('lm_fountain', 54, 28)
# ================ the lamps, down both sides of the road and on over the edge
for x, y in ((35, 17), (43, 17), (30, 17), (48, 17), (34, 25), (35, 31), (35, 40), (42, 40), (42, 44), (35, 52), (42, 53), (29, 25), (22, 31), (17, 39), (22, 45), (56, 40), (63, 31), (70, 31), (63, 40), (57, 48), (66, 47), (50, 61), (54, 60)): h.put('lm_arclamp', x, y - 2)
h.iron += [(2, x, y, HEAD) for x, y in ((57, 60), (58, 62), (61, 60), (62, 63))] + [(2, x, y, P1('gd_sheen2')) for x, y in ((64, 61), (65, 63), (69, 60), (70, 62), (72, 61), (74, 60), (73, 63), (75, 62))]
# ================ what's come down.  It all went the same way
for n, x, y in (('nr_colfall', 11, 53), ('nr_colfall', 17, 51), ('nr_colfall', 23, 49), ('nr_col', 10, 52), ('nr_col', 16, 50), ('nr_col', 22, 48), ('lm_pillar', 25, 45), ('nr_colfall', 46, 24), ('nr_colfall', 64, 46), ('nr_col', 63, 45), ('lm_pillar', 55, 44), ('lm_pillar', 68, 44), ('lm_pillar', 62, 26), ('nr_colfall', 53, 52),
                ('mn_statue', 27, 23), ('mn_statue', 61, 44), ('mn_bust', 65, 44), ('mn_statue', 56, 51), ('mn_bust', 60, 52), ('nr_ruin', 36, 20), ('x_boulder_sandstone', 34, 20), ('lm_clock', 43, 23), ('mn_trunk', 23, 23), ('lm_bench', 55, 34), ('lm_bench', 58, 34), ('L_rubble0', 35, 22), ('L_rubble1', 38, 22)): h.put(n, x, y)
h.raws += [(0, x, 54, P1('L_f%d' % (x % 4))) for x in range(44, 48)]
L = h.life
# ---- wound up, and never told to stop
L('GOLETT', 18, 39, 'walks', [(18, 43)], why='still waters the garden'); L('GOLETT', 37, 31, 'walks', [(37, 37)], why="still sweeps the steps; the silt's winning"); L('BRONZONG', 46, 15, face='down', why='calls the hours to an empty square', turns=False)
L('KLINK', 42, 26, face='up', why='keeps the clock right'); L('KLINK', 41, 26, face='up', why="checks that the other one has; it's right")
# ---- moved in
L('JELLICENT', 31, 15, face='down', why='the palace has a king; he drifted in'); L('FRILLISH', 32, 16, face='up', why='his court'); L('FRILLISH', 33, 15, face='left', why='his court'); L('CLAWITZER', 49, 15, face='left', why='has the guardhouse')
L('LANTURN', 43, 30, face='down', why='the one lamp on the royal road that went out was here, and it stood in for it', turns=False); L('CHINCHOU', 43, 34, 'flies', [(43, 40), (42, 47), (36, 53), (34, 46), (35, 39), (34, 33)], why="goes round the lamps, learning the work"); L('CHINCHOU', 34, 30, 'flies', [(34, 24), (30, 24), (24, 31), (19, 38)], why='does the other side')
L('WISHIWASHI', 38, 24, 'flies', [(39, 37), (39, 52), (47, 58), (58, 61), (70, 61)], why='the only traffic on the royal road'); L('WISHIWASHI', 39, 26, 'flies', [(39, 40), (40, 53), (49, 59), (60, 61), (72, 61)], why='the traffic'); L('WISHIWASHI', 40, 28, 'flies', [(40, 42), (39, 54), (48, 60), (59, 62), (71, 62)], why='the traffic'); L('WISHIWASHI', 38, 30, 'flies', [(38, 44), (38, 53), (46, 59), (57, 62), (69, 62)], why='the traffic, and late')
L('MANTINE', 60, 6, 'flies', [(68, 9), (73, 16), (66, 18), (58, 13)], why='goes round the towers, the way gulls do up there'); L('MANTINE', 66, 14, 'flies', [(58, 9), (64, 5), (72, 11)], why='goes round the towers'); L('MANTINE', 72, 8, 'flies', [(64, 12), (59, 17), (69, 18)], why='goes round the towers')
L('SEADRA', 74, 33, 'flies', [(66, 34), (62, 37), (66, 34)], why='brings the young ones in by the aqueduct every day, as if it was still the road into town'); L('HORSEA', 75, 34, 'flies', [(67, 35), (63, 38), (67, 35)], why='behind their mother'); L('HORSEA', 75, 36, 'flies', [(68, 36), (64, 38), (68, 36)], why='behind their mother, looking at everything')
L('LUVDISC', 53, 31, 'flies', [(56, 33), (60, 31), (57, 27)], why='round the fountain, being in love'); L('LUVDISC', 60, 30, 'flies', [(57, 27), (53, 30), (56, 33)], why='the same, the other half')
L('RELICANTH', 64, 28, face='left', why="hasn't been further off than this since they chained the other one", turns=False); L('DRAGALGE', 12, 40, face='right', why='the garden has one more weed in it than anybody planted'); L('OMASTAR', 47, 44, 'grazes', why="was here before the city and didn't notice it come or go")
L('CORSOLA', 19, 50, 'grazes', why='growing on what fell'); L('CORSOLA', 15, 52, 'grazes', why='growing on what fell'); L('HUNTAIL', 57, 52, face='right', why='saw it first'); L('CLAMPERL', 59, 51, face='down', why='it'); L('GOREBYSS', 62, 51, face='left', why='saw it first'); L('CLAUNCHER', 15, 28, 'bolts', why='has a hole under the bell frame')
L('WAILORD', 72, 58, 'flies', [(60, 61), (49, 63), (60, 61)], why='goes by underneath, along what used to be the lower town')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
