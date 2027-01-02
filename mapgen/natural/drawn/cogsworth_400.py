"""Cogsworth (400).
1. What it is: a city that is a machine, and it's stopped a few teeth out.  The squares are wheels.  They mesh; you cross from one to the next where the teeth meet; and through every gap you can see
   the rest of it, going round.
2. The one big thing: the Wheelpit.  It's open from the foot of the Citadel right down to the south gate, and everything else in town is on the edge of it.  The Great Wheel is Foundry Square, with the
   screens on it; the pinion takes you off the far side; there are more below, that nobody's walked on since they were hung.
3. Who lives here: three shifts of it.  Some of them turn things, some of them keep it warm, and some have worked out what falls off a lunch-pail.
4. Small places: the tram, which is the right way up at the wrong angle, because the wheel's a turntable and it stopped; the canteen's back step; the workers' row, washing out, half of it asleep; the
   diving bell at the canal; the lift-head, hung out over the drop with its queue.
Heights: 12 the heights, 8 Foundry Square and the two banks, 4 the canal side and the lift-head.
WHAT IT IS BUILT OF (Flint, 2027-01-02).  Engineers.  If a thing worked once they built it again next to itself, same drawing, same bolts, and if it's out of step with the first one they say that's what the second one's for.  So there
    are two sheds on the gate, two clock towers four minutes apart, two works under two barrel roofs, two furnaces with two stacks each; the canteen is the rolling mill's drawing with tables put in, and the Row's one house as many times as there was iron
    for.  Brick, iron and glass, flat roofs where there's something to stand on them and round ones where it has to run off.  The one place nobody's got a second of is the boat house at the canal, and it bothers them.
NOBODY ELSE HAS the Citadel: a glass-fronted engine hall between the first two furnaces the city ever lit, round brick, open at the top, still burning.  You can see the glow from Lumen, and that's the point."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 88, 74


class Hung(Sketch):
    """Rock with nothing under it (Fern's), and decks hung off the side of it (the Mast Ward's): boards at a height, their struts underneath, and the sky under those."""
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S & ~self.deck):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and not self.deck[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            N, Z, A, E = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if Z and A else 'se' if Z and E else 's' if Z else 'nw' if N and A else 'ne' if N and E else 'n' if N else 'w' if A else 'e' if E
                 else 'ise' if low[1, 1] else 'isw' if low[-1, 1] else 'ine' if low[1, -1] else 'inw' if low[-1, -1] else None)
            if k: R[(int(x), int(y))] = k
        return R
    def settle(self):
        out = self.sky | self.deck
        while True:
            p = np.pad(np.where(out, 99, self.ht), 1, constant_values=99); m = ND.minimum_filter(p, size=3)[1:-1, 1:-1] + 1
            if (self.ht <= m)[~out].all(): return
            self.ht = np.where(out, self.ht, np.minimum(self.ht, m))
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); near = ND.binary_dilation(self.sky | self.deck, np.ones((3, 3))); F = self.F['rock']
        for (x, y), k in R.items():
            if near[y, x] and (self.rocky[y, x] or k not in ('n', 's', 'ise', 'isw', 'ine', 'inw')): L[0, y, x], L[1, y, x] = 0, F[k]
        return R, fl
    def brush(self, L, ts):
        super().brush(L, ts)
        for y, x in np.argwhere(self.rocky & ~self.deck & (L[2] == 0)): L[2, y, x] = 505
    def boards_(self, kind, x0, y0, x1, y1, ht):
        """a deck, by its corners.  kind: plank (solid boards), slat (you can see down between them), up (slats the other way), grate (iron)"""
        self.decks_.append((kind, x0, y0, x1, y1)); b = np.zeros((self.H, self.W), bool); b[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True; self.deck |= b; self.sky &= ~b; self.ht[b] = ht; self.wild &= ~b; self.rocky &= ~b
    def paint(self):
        super().paint()
        for x, y in self.solid_:                                                                         # a door with a plate on it that you read and can't open
            a = [int(self.out[z, y, x]) for z in range(3)]
            if a[2]: a = [a[1] or a[0], a[2], 0]
            self.out[:, y, x] = a[0], a[1], 505
        return self.out
    def wheel(self, cx, cy, r, teeth, phase, ht, floor, deep=1, holes=(), tooth=1.7):
        """a cog lying flat: its middle, how far to the foot of the teeth, how many teeth and which way the first one points (in degrees, clockwise from east).  holes: cells cut out of it"""
        Y, X = np.mgrid[0:self.H, 0:self.W]; q = np.hypot(X - cx, Y - cy); a = np.degrees(np.arctan2(Y - cy, X - cx)) - phase; p = 360 / teeth; off = np.abs((a + p / 2) % p - p / 2)
        m = (q <= r + .3) | (q <= r + tooth + .3) & (np.radians(off) * q <= np.pi * r / teeth / 2 + .35); m = ND.binary_opening(np.pad(m, 2), np.ones((2, 2)))[2:-2, 2:-2]
        for x, y in holes: m[y, x] = False
        self.wheels_.append((m, floor, deep)); self.deck |= m; self.sky &= ~m; self.ht[m] = ht; self.wild &= ~m; self.rocky &= ~m; self.c[m & np.isin(self.c, list('_=~#'))] = '.'; self.wet &= ~m
        for _, r_ in self.roads: r_ &= ~m
        for x, y in holes: self.sky[y, x] = True; self.ht[y, x] = 0
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        ON = self.deck | (self.c == '_') | (self.c == '.')
        for kind, x0, y0, x1, y1 in self.decks_:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    r = (7964, 7972, 7980)[2 if y + 1 < self.H and self.sky[y + 1, x] else 1] + (0 if x and self.sky[y, x - 1] else 2 if x + 1 < self.W and self.sky[y, x + 1] else 1)
                    L[:, y, x] = {'plank': r, 'slat': K.P1('bw_h'), 'up': K.P1('bw_v'), 'grate': K.P1('lm_grate'), 'lash': K.P1('cv_raft_m'), 'stone': K.P1('sb_m')}[kind], 0, 0
        for y, x in np.argwhere(self.sky):                                                              # the struts
            if y and self.deck[y - 1, x] and self.under_.get((x, y), 1):
                e = 0 if not (x and self.deck[y - 1, x - 1]) else 2 if not (x + 1 < self.W and self.deck[y - 1, x + 1]) else 1; L[:, y, x] = 0, 4296 + e, 505                          # the real trestle's legs
        for m, floor, deep in self.wheels_:                                                              # the wheels: a floor, and the plate edge of it wherever there's nothing under the next square
            for y, x in np.argwhere(m): L[:, y, x] = floor(x, y), 0, 0
            for y, x in np.argwhere(m):
                for k in range(1, deep + 1):
                    if y + k >= self.H or not self.sky[y + k, x]: break
                    L[:, y + k, x] = 0, K.P1('Q_facem' if k == 1 else 'Q_basem'), 505
        for z, x, y, t in self.iron: L[z, y, x] = t


d = Canvas(W, H, "'"); lay = []
def rock_(n, letter, *pts): lay.append((n, d.area(letter, *pts)))
# ---- the canal side, and the lift-head's bank: the bottom of the town, each with its own ragged edge over the drop
rock_(1, ':', (62, 66), (89, 66), (89, 75), (75, 75), (70, 74), (64, 75), (61, 72)); rock_(2, ':', (61, 56), (89, 56), (89, 74), (78, 74), (70, 73), (65, 74), (61, 70)); rock_(3, ':', (60, 53), (89, 53), (89, 72), (80, 73), (72, 72), (66, 73), (62, 71))
rock_(4, '.', (56, 50), (59, 48), (89, 48), (89, 70), (82, 71), (72, 71), (64, 71), (61, 66), (61, 55), (59, 53))
rock_(2, ':', (30, 52), (37, 52), (40, 56), (40, 59), (37, 61), (37, 64), (40, 67), (40, 75), (30, 75)); rock_(3, ':', (30, 50), (37, 50), (39, 54), (39, 58), (37, 60), (36, 65), (37, 70), (39, 72), (39, 75), (30, 75))
rock_(4, '.', (-1, 46), (34, 46), (37, 50), (38, 56), (36, 61), (35, 75), (-1, 75))
# ---- the two banks
rock_(5, '.', (-1, 40), (33, 40), (36, 47), (37, 50), (14, 50), (9, 52), (5, 55), (-1, 55)); rock_(6, '.', (-1, 40), (33, 40), (36, 47), (36, 49), (13, 49), (7, 52), (-1, 52)); rock_(7, '.', (-1, 40), (33, 40), (36, 46), (36, 48), (13, 48), (9, 50), (-1, 50)); rock_(8, '.', (-1, 20), (32, 20), (31, 25), (32, 33), (34, 36), (36, 40), (36, 43), (35, 47), (12, 47), (8, 48), (-1, 48))
rock_(5, '.', (70, 46), (89, 46), (89, 57), (84, 55), (80, 53), (72, 52), (56, 52), (56, 48)); rock_(6, '.', (70, 46), (89, 46), (89, 53), (81, 52), (74, 51), (56, 51), (56, 48)); rock_(7, '.', (70, 46), (89, 46), (89, 50), (56, 50), (56, 48))
rock_(8, '.', (59, 20), (89, 20), (89, 47), (83, 47), (77, 49), (57, 49), (57, 48), (66, 47), (68, 42), (66, 39), (60, 38), (59, 32), (60, 26))
# ---- the heights, and the wall they drop into the pit by
rock_(9, '.', (-1, 16), (80, 18), (89, 17), (89, 30), (84, 29), (79, 26), (73, 24), (57, 24), (54, 25), (47, 24), (38, 24), (34, 25), (31, 24), (16, 24), (11, 25), (6, 28), (-1, 28)); rock_(10, '.', (-1, 16), (80, 18), (89, 17), (89, 26), (83, 26), (77, 24), (71, 23), (13, 23), (8, 24), (-1, 24))
rock_(11, '.', (-1, 16), (80, 18), (89, 17), (89, 23), (79, 23), (72, 22), (11, 22), (7, 21), (-1, 22)); rock_(12, '.', (-1, -1), (73, -1), (74, 5), (76, 9), (75, 15), (79, 17), (89, 16), (89, 20), (84, 21), (10, 21), (6, 19), (-1, 19))
# ---- behind the houses: ash pines, on the hill the town was cut out of
A = lambda *p: d.area('#', *p, on='.')
A((-1, -1), (10, -1), (10, 4), (8, 5), (8, 12), (5, 15), (6, 21), (-1, 21)); A((19, -1), (74, -1), (74, 5), (68, 5), (58, 6), (53, 7), (52, 5), (36, 5), (35, 9), (33, 11), (28, 11), (28, 8), (19, 8)); A((80, 16), (89, 16), (89, 21), (80, 21))
A((-1, 24), (10, 24), (9, 30), (5, 34), (6, 47), (-1, 47)); A((82, 23), (89, 23), (89, 49), (83, 47), (80, 36), (81, 28)); A((-1, 50), (7, 50), (6, 62), (8, 69), (24, 70), (24, 75), (-1, 75)); A((84, 52), (89, 52), (89, 71), (83, 68)); A((24, 24), (31, 24), (31, 26), (26, 27))
# ---- the water: pumped up to the pond behind the Mart, over the edge, and away down the canal
d.area('~', (29, 42), (32, 41), (33, 43), (32, 47), (29, 47), (28, 44)); d.run('~', 3, (31, 44), (31, 54), off=''); d.area('~', (28, 53), (33, 52), (34, 55), (33, 60), (32, 63), (33, 68), (32, 75), (26, 75), (26, 70), (27, 65), (26, 60))
# ---- the streets
r = lambda w, *p: d.run('_', w, *p, on='.'); R = lambda *p: d.area('_', *p, on='.')
r(4, (12, -3), (12, 14)); R((10, 13), (14, 15), (29, 15), (30, 17), (35, 17), (36, 18), (53, 18), (54, 16), (71, 16), (73, 18), (70, 20), (12, 20), (10, 17)); r(4, (22, 22), (22, 26), (21, 34), (20, 40), (19, 49), (19, 54)); r(4, (66, 22), (66, 24), (62, 26), (60, 31)); R((67, 10), (75, 10), (75, 14), (71, 17), (68, 17))
R((10, 34), (33, 34), (36, 38), (36, 41), (10, 41)); r(3, (28, 33), (28, 37)); r(3, (10, 41), (10, 46), (20, 46)); r(3, (25, 44), (25, 46), (20, 46)); R((58, 33), (79, 33), (79, 38), (66, 39), (58, 37)); r(3, (72, 37), (70, 45), (76, 45)); r(4, (62, 52), (62, 55)); r(4, (62, 54), (62, 63), (78, 63)); r(3, (19, 53), (16, 57), (16, 63), (11, 62)); r(3, (17, 57), (25, 57)); r(3, (12, 63), (14, 65), (22, 65))
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (6, 12), (9, 12), (9, 17), (6, 18)); G('r', (57, 9), (59, 9), (59, 13), (57, 14)); G('b', (74, 14), (79, 15), (81, 19), (74, 19)); G('r', (6, 44), (8, 45), (8, 47), (6, 47)); G('b', (13, 42), (18, 42), (17, 45), (13, 44)); G('r', (76, 46), (83, 46), (83, 48), (72, 48)); G('b', (8, 66), (14, 67), (24, 67), (24, 69), (9, 69)); G('r', (64, 65), (80, 66), (80, 69), (66, 68)); G('b', (35, 65), (37, 64), (37, 73), (35, 73))
COVER = d.text(); KEY = dict(r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Hung(W, H, 60, rock('grey'), "0-73| 0", COVER, KEY, wood=['x_pine_ash', 'x_dead_char', 'x_pine_ash'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'iron')], steps='grey', shade='e', hedge='ash', ground=G4, ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.wheels_ = []; h.under_ = {}; h.solid_ = []; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
# ---- the wheels.  The Great Wheel, setts inside an iron rim; the pinion that meshes with it; and what they drive, further down
IRON, COPPER, SETTS, BRASS = K.P1('lm_grate'), K.P1('lm_low0'), (K.P1('lm_road0'), K.P1('lm_road1')), (K.P1('lm_plaza0'), K.P1('lm_plaza1'))
def great(x, y): q = np.hypot(x - 45, y - 35); return IRON if q < 4.6 else SETTS[(x * 3 + y) % 2] if q < 8.4 else BRASS[(x + y) % 2]
def pinion(x, y): q = np.hypot(x - 59, y - 43); return IRON if q < 3.2 else BRASS[(x + y) % 2]
def below(x, y): return BRASS[(x + y) % 2] if min(abs(np.hypot(x - 53, y - 53) - 3.4), abs(np.hypot(x - 54, y - 71) - 5.6)) < 1.5 else K.P1('lm_grate_off')
h.wheel(53, 53, 2.6, 6, 0, 2, below, 1, tooth=1.7); h.wheel(54, 71, 5, 8, 22, 2, below, 1, holes=[(x, y) for x, y in ((51, 69), (52, 69), (56, 69), (57, 69), (51, 73), (52, 73), (56, 73), (57, 73))], tooth=1.8)
h.wheel(45, 35, 10, 8, 0, 8, great, 2, holes=[(x, y) for x in (38, 39, 40) for y in (28, 29)] + [(51, 28), (52, 28), (51, 29), (52, 29), (53, 29), (52, 30), (53, 30)] + [(38, 40), (39, 40), (38, 41), (39, 41), (40, 41)] + [(51, 40), (52, 40), (50, 41), (51, 41), (52, 41)], tooth=2)
h.wheel(59, 43, 4.2, 5, 260, 8, pinion, 1, tooth=1.8)
D = h.boards_
D('grate', 32, 36, 36, 40, 8); D('grate', 57, 33, 61, 36, 8); D('grate', 63, 41, 68, 43, 8)              # on to the Great Wheel, off it, and off the pinion
D('grate', 24, 56, 47, 58, 4); D('grate', 41, 59, 46, 63, 4); D('stone', 41, 64, 46, 75, 4); D('grate', 47, 61, 54, 62, 4); D('grate', 55, 60, 60, 64, 4)              # the catwalk; the viaduct; the way along to the lift-head, and the lift-head
h.settle(); h.wet &= (h.c == '~') & (h.ht % 4 == 0) | (h.c == '~')
h.wild &= np.isin(h.ht, (4, 8, 12))
h.flight(20, 20, 4, 4, 'grey'); h.flight(64, 20, 4, 4, 'grey'); h.flight(17, 46, 4, 4, 'grey'); h.flight(60, 48, 4, 4, 'grey')
def rail(y, *xs): h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in xs]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505)) if h.sky[y, x]]
def track(kind, xs, ys): h.iron += [q for x in xs for y in ys for q in ((0, x, y, K.P1('lm_track_' + kind)), (1, x, y, 0))]
def put(*things):
    for n, x, y in things: h.put(n, x, y)
# ---- the tram.  The line comes in from the canteen; the line goes out to the Works; and the rails on the wheel, which join them, are pointing at the Citadel
track('h', range(13, 37), (38,)); track('v', (49,), range(26, 45)); track('h', range(57, 80), (35,)); h.put('lm_tram', 32, 37)
# ---- the Great Wheel: the hub, and the screens
h.put('lm_sun', 43, 33); put(('lm_monitors', 42, 28), ('lm_monitors', 45, 28), ('lm_holo', 44, 27), ('lm_speaker', 41, 28), ('lm_speaker', 47, 28), ('lm_vault', 58, 42), ('lm_kiosk', 43, 45))
# ---- the heights: the gate and its two sheds, the two clocks with the street's own between them, the Citadel, and the Sallows' house with its own ship
def pair(n, *at):
    """the same drawing, as many times as it worked"""
    for x, y in at: h.house(n, x, y)
pair('dp71', (6, 3), (16, 3)); h.wild[0:3, (9, 19)] = True; h.cleared[0:3, (9, 19)] = False; pair('clocktower', (22, 14), (31, 14)); h.house('hg96', 44, 17)
FIRE, DARK = max(l[0][0] for l in K.STAMPS['fw_brazier']['layers']), K.STAMPS['pf_minemouth']['layers'][1][1][1]
def furnace(x):
    """a round brick pot with the fire in it, and the pair of stacks that draw it, one taller than the other"""
    for sx, rows in ((x, (0, 1, 2, 3, 2, 3, 2, 3, 2)), (x + 3, (0, 1, 2, 3, 2, 3, 2))):
        h.clear(sx, 11 - len(rows), sx + 1, 11)
        for j, q in enumerate(rows):
            for c in (0, 1): h.bit('stt_tower_round', c, q, (sx + c, 11 - len(rows) + j))
    h.put('stt_bastion_back', x, 10); h.bit('stt_wall_m', 0, 0, (x + 2, 10)); h.put('stt_bastion', x, 12)
    h.raws.extend((0, a, b, DARK) for a in (x + 1, x + 2, x + 3) for b in (11, 12)); h.iron.extend((1, a, 12, FIRE) for a in (x + 1, x + 2, x + 3))
furnace(36); furnace(51)
h.house('ap_lab2', 62, 15)
put(('lamp_l', 8, 9), ('lamp_r', 14, 10), ('pf_signpost', 14, 7), ('lm_clock', 27, 13), ('fw_brazier', 42, 17), ('fw_brazier', 50, 17), ('lm_topiary', 66, 14), ('lm_topiary', 57, 15), ('lm_bench', 70, 10), ('lm_arclamp', 72, 9), ('lm_mast', 74, 5), ('lm_bannerlamp', 18, 18), ('lm_bannerlamp', 25, 18), ('lm_arclamp', 62, 18), ('lm_arclamp', 69, 18), ('hb_crates4', 15, 12), ('hb_boxes', 35, 15))
n = len(h.raws); adrift(h, 'lm_airship', 78, 7); h.iron += h.raws[n:]; del h.raws[n:]
# ---- the west bank: the canteen, with its queue and its bins; the Center; the Mart; the freight house, which the tram line comes out of
h.house('ga20', 13, 34); h.house('ap_pcred', 28, 33); h.house('gl_martblue', 25, 44); h.put('vb_blue', 8, 37)
put(('hb_boxes', 18, 32), ('hb_cask', 9, 33), ('hb_cask', 17, 33), ('hb_crates4', 14, 43), ('hb_boxes', 15, 41), ('pf_signpost', 33, 39), ('lm_arclamp', 19, 25), ('lm_arclamp', 24, 25), ('lm_arclamp', 16, 43), ('lm_arclamp', 21, 43), ('fw_brazier', 25, 32), ('fw_brazier', 31, 32), ('cv_pump', 29, 40),
    ('x_boulder_basalt', 12, 25), ('x_boulder_basalt', 14, 25), ('x_boulder_basalt', 13, 26), ('cv_cart', 17, 27), ('lm_bench', 30, 35), ('hb_barrels', 22, 41), ('hb_barrel2', 27, 42))
# ---- the Works: Number One and Number Two, and the rolling mill, and the rails between them
pair('hg77', (67, 33), (73, 33)); h.house('ga20', 75, 44)
put(('lm_gen', 62, 31), ('lm_gen', 78, 30), ('lm_gen', 78, 32), ('hb_crane', 79, 40), ('cv_cart', 80, 34), ('cv_cart', 80, 36), ('lm_arclamp', 63, 23), ('lm_arclamp', 68, 23), ('lm_arclamp', 59, 46), ('lm_arclamp', 64, 46), ('hb_barrel2', 71, 43), ('x_boulder_basalt', 72, 24), ('x_boulder_basalt', 74, 25), ('hb_crates4', 76, 25))
h.iron += [(1, 80, y, K.P1('cv_rail_v')) for y in range(34, 46)]
h.house('dp38', 11, 61)                                                                                # the boat house: copper on the roof, and a hatch over the door off the first bell
# ---- the canal: the wheel that drives the pump that fills the pond that drives the wheel.  The bathysphere works, and the bell
put(('eb_wheel0', 30, 50), ('hb_crane', 21, 51), ('lm_vault', 18, 59), ('pf_signpost', 21, 57), ('hb_barrels', 7, 60), ('lm_arclamp', 16, 51), ('hb_posts2', 24, 64), ('hb_boat2', 28, 66), ('hb_crates4', 12, 66), ('hb_tubs', 20, 64))
h.tile('hb_rope', (23, 60)); h.tile('hb_bollard0', (25, 61)); h.tile('hb_bollard0', (25, 55))
# ---- the lift-head
put(('lm_lift', 57, 59), ('lm_gearbox', 56, 61), ('lm_arclamp_off', 55, 61), ('lm_arclamp', 60, 59))
# ---- the workers' row: washing out, and somewhere to grow a leek
pair('dp72', (76, 54), (81, 54), (73, 60), (78, 60)); h.house('dp71', 68, 60)
put(('hb_washline', 73, 65), ('hb_washline', 78, 66), ('hb_barrel2', 66, 59), ('lm_arclamp', 65, 52), ('lm_arclamp', 60, 52), ('lm_news', 64, 61), ('hb_washline', 70, 53), ('hb_barrels', 82, 59), ('pf_planter1', 77, 61) if 0 else ('hb_keg', 77, 61))
h.rail(65, 65, 71, 69, gaps=[(68, 65), (69, 65)])
for x, y in ((66, 66), (69, 66), (66, 68)): h.put('mn_trough_l', x, y); h.put('mn_trough_r', x + 1, y)
# ---- the viaduct: a parapet, a lamp at each end
h.iron += [(2, 41, y, max(l[0][0] for l in K.STAMPS['stw_wall_v2']['layers'])) for y in range(64, 74) if y != 70] + [(2, 46, y, max(l[0][0] for l in K.STAMPS['stw_wall_v']['layers'])) for y in range(64, 74)]; put(('pf_signpost', 41, 69), ('lm_bannerlamp', 41, 60), ('lm_bannerlamp', 46, 60), ('lm_arclamp', 46, 66), ('pf_sigpole', 41, 71))
# ---- steam, off the works below
for x, y in ((35, 26), (36, 52), (48, 51), (49, 65), (57, 28), (33, 29), (50, 58), (39, 66), (47, 53)): h.put('lm_steam0', x, y, 99); h.put('lm_steam1', x, y - 2, 99)
for x, y in ((26, 25), (9, 26), (81, 28), (7, 64), (82, 65)): h.tree('x_dead_char', x, y)
# ---- who works here, and who lives on it
SIGNS = {'Clockwork Guild Spire Door': (31, 14), 'Strade Works Furnace Bay Door': (73, 33), 'Supply-Lift Dispatch Shed Door': (68, 60), 'Third-Shift Dormitory Door': (73, 60)}
h.knock = [(31, 14), (62, 15), (10, 44), (73, 33), (75, 44), (11, 61), (68, 60), (73, 60)]
L = h.life
# the heights
L('KLINK', 25, 17, 'stands', face='down', why='in for repair: the tinker is counting its teeth'); L('KLINK', 27, 17, 'stands', face='down', why='waiting for its friend, with one of the teeth')
L('CHARCADET', 14, 18, 'stands', face='up', why='wants to be a welder.  Has its own mask'); G_ = 'on a furnace, one each.  Takes the other one\'s reading as well, and they never agree'
L('METANG', 34, 17, 'stands', face='down', why=G_); L('METANG', 57, 18, 'stands', face='down', why=G_)
L('GOLURK', 73, 13, 'stands', face='right', why='holds the ship.  There is a mooring mast, but the Sallows had it before they had the mast'); L('SWANNA', 68, 13, 'sleeps', why='the Councillor\'s, up before dawn because she is')
# the west bank
L('SNORLAX', 9, 35, 'sleeps', why='against the canteen wall, where the kitchen flue comes out'); Q_ = 'in the queue for the canteen, which is only a queue because they are in it'
L('MUNCHLAX', 13, 37, 'stands', face='up', why=Q_); L('SWALOT', 14, 37, 'stands', face='up', why=Q_); L('MAKUHITA', 15, 37, 'stands', face='up', why=Q_)
L('TRUBBISH', 18, 34, 'bolts', face='left', why='has the lid off the canteen\'s bins'); B_ = 'one of the pigeon-keeper\'s, come down for the corn'
L('PIDOVE', 24, 36, 'bolts', face='right', why=B_); L('PIDOVE', 26, 36, 'bolts', face='left', why=B_); L('PIDOVE', 26, 39, 'bolts', face='down', why='the third one, which prefers the Mart\'s roof')
L('MACHAMP', 11, 45, 'walks', [(15, 45)], why='four arms, four crates: the freight house has worked it out'); L('ELECTIVIRE', 31, 38, 'stands', face='right', why='pushes the tram every morning, to see')
# the Great Wheel, and the pinion
L('KLANG', 45, 25, 'flies', [(52, 28), (56, 35), (52, 43), (45, 46), (38, 43), (34, 35), (38, 28)], why='goes round the edge at the speed the wheel used to')
L('PORYGON', 48, 30, 'stands', face='up', why='watches the screens.  It knows the words'); L('PAWMO', 46, 46, 'stands', face='left', why='works the kiosk\'s hotplate, and has eaten most of the takings')
L('FERROSEED', 55, 40, 'flies', [(55, 40)], why='where the two wheels meet.  It got wedged there in the spring, and that was the day it all stopped.  Nobody has looked')
L('BRONZOR', 60, 46, 'stands', face='up', why='stopped with the pinion, and is waiting to be told to go on')
# the Works
L('MAGMORTAR', 78, 36, 'stands', face='up', why='breathes on the furnace when the bellows are off sick'); L('MAGBY', 79, 37, 'stands', face='up', why='breathes on it too.  They say it helps')
L('AGGRON', 76, 46, 'stands', face='left', why='eats the off-cuts from the rolling mill; it is down in the books as wastage'); L('ARON', 74, 47, 'grazes', why='has the swarf')
L('ORTHWORM', 69, 39, 'stands', face='down', why='does the drains.  They only have to show it a hole')
M_ = 'fishes out what the shifts drop'
L('MAGNEZONE', 50, 52, 'flies', [(55, 57), (50, 60), (48, 54)], why=M_); L('MAGNETON', 34, 30, 'flies', [(34, 26), (36, 25)], why=M_)
# the canal
L('BIBAREL', 32, 54, 'swims', [(29, 54)], why='has built a dam against the water-wheel, and had a letter about it'); L('CLAUNCHER', 29, 62, 'swims', [(30, 68), (28, 71)], why='practises on the crates that go over the catwalk')
L('OCTILLERY', 21, 62, 'stands', face='left', why='has its arms round the diving bell and won\'t have it opened'); L('GOLDUCK', 16, 65, 'stands', face='up', why='certified to dive.  It was certified before there were suits')
# the lift-head and the viaduct
L('STOUTLAND', 56, 63, 'stands', face='up', why='meets the five o\'clock lift.  It has met every one for nine years, and they have not had the heart to tell it about the union')
L('PRIMEAPE', 66, 63, 'stands', face='left', why='on the picket; has never been happier')
L('HONCHKROW', 45, 67, 'stands', face='left', why='the wind here takes your hat clean off.  It has four')
# the row
L('HITMONCHAN', 72, 62, 'walks', [(82, 62)], why='the knocker-up: goes along the row at half past four and hits every door'); W_ = 'does the row\'s washing'
L('ROTOM_2', 76, 67, 'stands', face='down', why=W_ + ', when it feels like it'); L('CINCCINO', 74, 68, 'stands', face='up', why=W_ + ', and doesn\'t trust the other one with whites')
L('SUNKERN', 69, 68, 'sleeps', why='has been entered for the leek show')
L('KLINKLANG', 53, 53, 'flies', [(53, 54)], why='on the little wheel below.  Thinks it is holding everything up'); L('KLINK', 51, 71, 'flies', [(54, 68), (57, 71)], why='going round on the big one, for fun')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
