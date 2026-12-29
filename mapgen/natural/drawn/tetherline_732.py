"""The Tetherline (732).
1. What it is: Skyreach would blow away if it weren't tied down, and this is what it's tied with.  Three rocks strung on iron like beads, and the end of the line made fast to a mountain.
2. The one big thing: the line itself.  Two cables and a rail, dead straight from one side of the map to the other, the lift going up out of the middle; every rock hangs off it and trails away
   south-east, because the wind has only ever come from the west.  Each rock has a bare bow to the wind, a garden behind that, and what trees there are in the lee.
3. Who lives here: things that live in a wind.  They all face into it.  The Post's birds work the line, the flock's behind the mountain, and what the wind carries comes down on the middle rock.
4. Small places: the mail jetty and the ship; the winch yard with its drums; the nest under the last mast; Mast Zero, where the old post burned and something still sits looking for the Wyrm.
Heights: 10 the ground.  Bows 11 and 12.  The nest 12.  The mountain goes up as far as it likes.  Under the ground each rock has its own lines, down to a point."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 130, 64


class Hung(Sketch):
    """Rock with nothing under it (Fern worked this out for the Causeway, 740).  Where rock meets sky it has one line, however high it is: thin at the back, deep at the front, down to a point."""
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            n, s, w, e = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if s and w else 'se' if s and e else 's' if s else 'nw' if n and w else 'ne' if n and e else 'n' if n else 'w' if w else 'e' if e
                 else 'ise' if low[1, 1] else 'isw' if low[-1, 1] else 'ine' if low[1, -1] else 'inw' if low[-1, -1] else None)
            if k: R[(int(x), int(y))] = k
        return R
    def settle(self):
        S = self.sky
        while True:
            p = np.pad(np.where(S, 99, self.ht), 1, constant_values=99); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
            if (self.ht <= m)[~S].all(): return
            self.ht = np.where(S, self.ht, np.minimum(self.ht, m))
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); near = ND.binary_dilation(self.sky, np.ones((3, 3))); F = self.F['rock']
        out = lambda x, y, k: self.sky[min(max(y + ('s' in k) - ('n' in k), 0), self.H - 1), min(max(x + (k[-1] == 'e') - (k[-1] == 'w'), 0), self.W - 1)]
        for (x, y), k in R.items():
            if near[y, x] and (self.rocky[y, x] or k in ('nw', 'ne', 'sw', 'se')): L[0, y, x], L[1, y, x] = 0 if out(x, y, k) else F['c'], F[k]          # the sky shows round a corner, not grass; and rock where there's more rock behind
        return R, fl
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.iron: L[z, y, x] = t


d = Canvas(W, H, "'"); under = []; up = []; A = lambda *p: Canvas(W, H, '.').area('#', *p)
def stone(top, *lines):
    """the ground on top, then the rock under it, a line at a time from the lowest to the highest, each with an outline of its own"""
    for n, pts in enumerate(lines): under.append((10 - len(lines) + n, A(*pts))); d.area(':', *pts)
    under.append((10, d.area('.', *top)))
# ---- the landing
stone([(3, 31), (6, 28), (9, 26), (14, 26), (18, 24), (25, 23), (29, 25), (30, 30), (30, 37), (29, 42), (23, 43), (14, 41), (8, 40), (4, 37)],
      [(3, 39), (28, 43), (31, 45), (34, 50), (38, 56), (36, 57), (31, 54), (25, 51), (18, 48), (10, 45), (4, 42)], [(3, 38), (28, 42), (31, 44), (33, 48), (34, 52), (30, 50), (24, 48), (16, 46), (9, 44), (3, 41)],
      [(3, 37), (28, 40), (31, 42), (31, 47), (27, 47), (22, 46), (14, 44), (7, 42), (3, 39)])
# ---- the winch rock
stone([(42, 29), (43, 25), (47, 25), (50, 23), (55, 22), (66, 21), (71, 22), (77, 23), (79, 28), (80, 36), (78, 42), (71, 43), (64, 46), (55, 46), (49, 43), (43, 42), (42, 35)],
      [(42, 40), (76, 46), (85, 52), (91, 56), (95, 60), (92, 61), (86, 58), (79, 55), (72, 52), (66, 50), (54, 49), (46, 46), (42, 43)], [(42, 39), (78, 43), (83, 46), (87, 52), (88, 56), (83, 54), (76, 51), (69, 49), (62, 49), (52, 48), (45, 45), (42, 42)],
      [(42, 38), (78, 41), (81, 43), (83, 47), (80, 50), (75, 49), (68, 48), (62, 48), (52, 47), (45, 44), (42, 40)])
# ---- Mast Zero
stone([(53, 55), (56, 52), (64, 51), (69, 52), (71, 55), (68, 60), (60, 61), (55, 60)],
      [(53, 58), (69, 59), (73, 61), (76, 64), (76, 66), (60, 66), (55, 64), (53, 61)], [(53, 57), (69, 57), (72, 60), (73, 66), (64, 65), (57, 63), (53, 60)])
# ---- the foot of the mountain
stone([(96, 29), (99, 26), (101, 22), (101, 16), (105, 13), (112, 11), (118, 8), (121, 3), (124, -1), (131, -1), (131, 47), (124, 47), (116, 44), (108, 42), (101, 40), (97, 36)],
      [(96, 36), (131, 44), (131, 66), (127, 66), (121, 60), (116, 54), (110, 49), (103, 46), (97, 41)], [(96, 36), (131, 44), (131, 60), (126, 58), (121, 53), (114, 48), (106, 45), (98, 41)], [(96, 36), (131, 44), (131, 55), (124, 51), (116, 47), (106, 44), (97, 39)])
# ---- and the beads on the wire
stone([(34, 23), (39, 23), (41, 25), (40, 29), (35, 29), (33, 26)], [(33, 27), (40, 27), (42, 30), (43, 33), (38, 31), (33, 29)])
stone([(85, 24), (90, 24), (92, 26), (91, 29), (85, 29), (84, 27)], [(84, 28), (91, 28), (94, 31), (96, 35), (91, 34), (85, 31)], [(84, 28), (91, 27), (93, 30), (92, 32), (85, 30)])
# ---- bows to the wind
up += [(11, A((2, 30), (6, 27), (9, 25), (10, 28), (6, 32), (6, 37), (8, 41), (3, 40)))]
up += [(11, A((47, 20), (55, 20), (56, 25), (51, 28), (47, 28))), (12, A((48, 20), (53, 20), (53, 24), (50, 26), (48, 26)))]
up += [(11, A((99, 24), (100, 14), (106, 10), (113, 8), (131, -4), (131, 28), (122, 27), (117, 25), (109, 25), (104, 25))), (12, A((99, 23), (100, 14), (106, 10), (131, -4), (131, 27), (122, 26), (117, 24), (109, 24), (104, 24)))]
for n, p in ((13, [(113, -6), (113, 14), (116, 19), (119, 22), (124, 25), (131, 26)]), (14, [(116, -6), (116, 12), (119, 18), (123, 22), (131, 24)]), (15, [(119, -6), (119, 9), (122, 16), (126, 20), (131, 22)]), (16, [(122, -6), (122, 6), (125, 14), (128, 18), (131, 19)]), (17, [(125, -6), (125, 2), (128, 9), (131, 13)])): up.append((n, A(*p, (131, -6))))
for n, p in ((11, [(119, 48), (122, 41), (126, 38), (131, 37), (131, 48)]), (12, [(121, 48), (124, 42), (127, 40), (131, 39), (131, 48)]), (13, [(124, 48), (126, 43), (131, 41), (131, 48)])): up.append((n, A(*p)))
# ---- the road wanders where there's ground to wander on
r = lambda w, *p: d.run('_', w, *p, on='.')
r(5, (27, 33), (31, 33)); r(4, (28, 33), (16, 33), (9, 34)); r(3, (11, 34), (11, 26))
r(5, (41, 33), (46, 33)); d.area('_', (45, 31), (49, 31), (51, 29), (56, 28), (57, 20), (64, 20), (64, 29), (69, 30), (78, 31), (81, 31), (81, 36), (77, 36), (72, 35), (66, 36), (63, 37), (63, 47), (59, 47), (59, 38), (54, 37), (49, 36), (45, 36), on='.'); r(2, (71, 31), (71, 28))
r(5, (95, 33), (99, 33)); r(4, (98, 33), (103, 34), (109, 33), (114, 32), (120, 32), (124, 32)); r(5, (122, 32), (131, 32)); r(3, (105, 33), (105, 24))
G = lambda k, *p: d.area(k, *p, on='.')
# ---- trees only where the wind can't get at them; and each rock grows what it grows
G('#', (17, 24), (25, 22), (27, 24), (26, 28), (20, 28), (17, 27)); G('#', (20, 40), (22, 38), (26, 38), (26, 43), (22, 43))
G('#', (65, 20), (71, 21), (70, 24), (65, 24)); G('#', (74, 22), (76, 23), (76, 27), (80, 28), (80, 31), (75, 30), (74, 26)); G('#', (73, 38), (76, 37), (76, 43), (70, 44), (71, 40))
G('#', (110, 40), (116, 41), (121, 38), (124, 39), (119, 46), (110, 44)); G('#', (108, 11), (113, 9), (114, 16), (117, 20), (120, 24), (115, 23), (113, 18), (110, 15)); G('#', (111, 24), (122, 26), (128, 27), (127, 29), (121, 30), (113, 28))
G('l', (16, 28), (19, 29), (24, 30), (22, 31), (13, 31), (14, 29)); G('l', (13, 37), (22, 36), (24, 37), (20, 41), (14, 41), (10, 39))
G('p', (66, 38), (72, 37), (71, 41), (64, 45), (63, 41)); G('p', (48, 38), (57, 38), (57, 41), (55, 45), (50, 43)); G('p', (65, 26), (69, 26), (69, 30), (65, 29))
G('v', (100, 27), (104, 26), (104, 32), (98, 31)); G('v', (107, 26), (113, 28), (116, 30), (107, 32)); G('v', (99, 36), (107, 36), (110, 39), (109, 42), (103, 41))
G('t', (105, 18), (112, 17), (113, 20), (111, 22), (106, 22), (104, 20)); G('a', (54, 55), (59, 54), (60, 59), (56, 60)); G('a', (64, 56), (69, 54), (70, 57), (67, 60), (63, 60))
G('f', (73, 30), (75, 30), (75, 31), (73, 31))
COVER = d.text().replace(":*", "'*")
KEY = dict(l='tg_lime', p='tg_pink', v='tg_violet', a='tg_ash', t='tg_straw', f=[4939, 4941, 5639])
h = Hung(W, H, 60, rock('chalk'), "0-63| 0", COVER, KEY, wood=['tr_oak'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
for n, m in up: h.ht[m & (h.ht > 9)] = n
h.settle()
h.rocky |= h.ht >= 13; h.rocky |= (h.ht > 10) & (h.box(0, 20, 60, 45) | h.box(114, 37, 129, 63))
h.flight(104, 23, 3, 2, 'chalk')
# ---- the iron.  Dead straight: it's the only thing up here that is
def span(x0, x1, y0, y1, t='lm_grate'):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.iron += [(0, x, y, 0), (1, x, y, K.P1(t)), (2, x, y, 0)]
def lay(name, xs, ys): h.iron += [(2, x, y, K.P1(name)) for x in xs for y in ys]
def bolt(name, x, y, deck='lm_grate'):
    """a thing that stands on the iron, or hangs off it"""
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = [v for v in (int(S['layers'][z][j][i]) for z in range(3)) if v]
            if t: h.iron += [(0, x + i, y + j, K.P1(deck) if len(t) > 1 and deck else 0), (1, x + i, y + j, t[-2] if len(t) > 1 else K.P1(deck) if deck else 505), (2, x + i, y + j, t[-1])]
span(28, 43, 31, 35); span(78, 97, 31, 35, 'lm_grate_off'); span(57, 63, 0, 22); span(59, 62, 44, 52); span(10, 12, 12, 26); span(55, 65, 3, 8)
lay('lm_railing_m', range(30, 42), (30, 36)); lay('lm_railing_m', (*range(80, 85), *range(92, 96)), (30,)); lay('lm_railing_m', (*range(80, 84), *range(87, 96)), (36,)); lay('lm_railing_m', (55, 56, 64, 65), (2, 9))
lay('lm_cable_h', (*range(29, 36), *range(38, 44), *range(78, 87), *range(89, 101)), (24,)); lay('lm_cable_h', (*range(29, 44), *range(78, 97)), (38,)); lay('lm_cable_v', (56, 64), (*range(0, 3), *range(9, 21))); lay('cv_chain', (64,), range(46, 50))
lay('cv_rail_v', (11,), range(13, 27)); lay('cv_rail_h', range(28, 44), (34,)); lay('cv_rail_v', (60,), range(3, 23))
for y in range(27, 34): h.put('cv_rail_v', 11, y)
h.put('cv_rail_ne', 11, 34)
for x in (*range(12, 28), *range(44, 60)): h.put('cv_rail_h', x, 34)
h.put('cv_rail_nw', 60, 34)
for y in range(23, 34): h.put('cv_rail_v', 60, y)
for y in range(22, 28): h.put('lm_cable_v', 56, y); h.put('lm_cable_v', 64, y)
bolt('cv_cart_salt', 11, 18); bolt('cv_cart_salt', 11, 19); bolt('cv_cart', 60, 11); bolt('pf_signpost', 57, 6); bolt('lm_lift', 55, 3); bolt('lm_lift', 64, 3); bolt('hb_rope', 12, 13); bolt('hb_bollard1', 12, 16); bolt('wr_sacks', 10, 14); bolt('pf_barricade', 85, 35, 'lm_grate_off')
# ---- masts in pairs, one either side of every way out; and one on every bead
for x, y in ((27, 23), (27, 37), (36, 23), (44, 23), (44, 37), (76, 23), (76, 37), (87, 23), (109, 13)): h.put('lm_mast', x, y)
for n, x, y in (('pf_signpost', 14, 35), ('pf_signpost', 123, 35),
                ('hb_crane', 13, 24), ('hb_boxes', 8, 29), ('wr_sacks', 9, 28), ('wr_sacks', 13, 32), ('wr_sacks', 14, 32), ('hb_crates4', 17, 29), ('hb_shed', 22, 27), ('hb_barrel2', 24, 28),       # the landing: whatever comes off the ship goes on the rail
                ('gw_spool', 55, 28), ('gw_spool', 64, 28), ('gw_spool', 52, 29), ('gw_spool', 50, 30), ('lm_gen', 53, 30), ('cv_pump', 48, 29), ('hb_rope', 51, 32), ('hb_wheelhouse', 66, 27),      # the winches
                ('gl_shed', 70, 23), ('hb_washline', 74, 28), ('hb_barrel2', 69, 28), ('pf_logbench', 67, 42), ('lm_viewer', 69, 41), ('hb_rope', 58, 44), ("lm_junk0", 55, 42),
                ('cv_nest', 107, 19), ('cv_nest', 110, 21), ('cv_nest', 106, 21), ('x_boulder_grey', 101, 20), ('x_boulder_grey', 117, 28), ('x_boulder_grey', 100, 38),
                ('pf_shrine', 119, 27), ('pf_roadstone', 122, 28), ('pf_roadstone', 127, 28), ('pf_roadstone', 125, 36), ('pf_sledge', 115, 35), ('hb_rope', 114, 36), ('wr_sacks', 117, 35), ('wr_firering', 113, 37),
                ('lm_pylon_off', 65, 52), ('wr_tower_wreck', 55, 55), ('mn_petals', 60, 57), ('mn_petals', 62, 59), ('mn_petals', 65, 58), ('wr_sacks', 59, 55)): h.put(n, x, y)
for x, y in ((56, 59), (67, 58)): h.tree('x_pine_char', x, y)
bolt('lm_airship', 13, 14, None); bolt('lm_airship', 90, 20, None); bolt('lm_airship', 77, 5, None); bolt('lm_airship', 27, 5, None)                # the mail ship on its ropes; a skiff waiting its turn; two that couldn't wait
lay('gd_rope0', (13,), (14,)); lay('gd_rope1', (13, 14), (16,))
for x, y in ((65, 23), (68, 22)): h.tree('tr_oak', x, y)
# ---- who lives in a wind
L = h.life
L('CORVIKNIGHT', 9, 31, face='left', why='next off with the Skyreach sack, waiting for somebody to buckle it on')
L('ROOKIDEE', 15, 31, face='left', why='standing the way the big one stands')
L('ROOKIDEE', 16, 30, face='left', why='and so is this one')
L('PELIPPER', 12, 24, 'walks', path=[(12, 20), (12, 17), (12, 20), (12, 24)], face='up', why='down the jetty and back with its bill full of letters')
L('MAGNEMITE', 31, 24, 'flies', path=[(43, 24)], face='right', why='runs along the north cable feeling for a bad strand')
L('MAGNETON', 95, 38, 'flies', path=[(79, 38)], face='left', why='and the south one')
L('GURDURR', 53, 33, 'walks', path=[(57, 33), (57, 30), (57, 33)], face='right', why="carries the pins from the store to the winch")
L('TIMBURR', 54, 34 + 1, face='right', why="wants to carry something too")
L('HOPPIP', 66, 40, face='left', why='the wind drops them here, behind the winch house')
L('HOPPIP', 68, 39, 'grazes', face='left', why='same')
L('SKIPLOOM', 65, 42, face='left', why='same, last year')
L('JUMPLUFF', 70, 39, 'sleeps', face='left', why='has never seen a reason to go on')
L('SWABLU', 106, 18, 'sleeps', face='left', why='one of the brood')
L('SWABLU', 107, 18, face='left', why='one of the brood')
L('SWABLU', 107, 21, face='up', why='one of the brood, asking')
L('SKARMORY', 121, 14, 'flies', path=[(119, 17), (121, 14)], face='left', why='goes up and down the face, looking at the nest')
L('GOGOAT', 110, 37, 'grazes', face='left', why="the porters' goats.  Nobody came back for them")
L('SKIDDO', 112, 39, 'grazes', face='left', why='born since')
L('SKIDDO', 108, 38, 'grazes', face='left', why='born since')
L('DRIFLOON', 118, 31, face='left', why="holds on to the porters' shrine when it blows")
L('XATU', 63, 54, face='up', why="it's looking at the storm.  It knows what the crews don't say they saw")
L('NATU', 62, 55, face='up', why="looking where that one's looking")
L('MURKROW', 59, 58, face='left', why='the seals on the old letters still shine')
L('MURKROW', 61, 59, face='left', why='got one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
