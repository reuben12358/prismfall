"""Skyreach - the Mast Ward (320).
1. What it is: a town rigged like a ship.  There's exactly one rock, and the Gale Post got it; everybody else lives on boards hung off the side.
2. The one big thing: the needle.  It comes down the middle of the map in terraces, the gym on the crown, the wind-rose square, the street, the landing, and goes on down out of the bottom, which is where the
   Cloudstair climbs up it.  Left and right of it there's nothing but decks, and sky under them.
3. What it's built of, and why: everything came up by rope, so everything is light, and everything has a round back, so the gale goes over it instead of under it.  The first roofs here were gas-bags cut in half and stretched
   over hoops, and nobody has seen a reason to change.  They're painted in the colours of the signal flags, so that a pilot who can only see a roof knows where he is.  Nothing stands out on the boards by itself: the
   two great sheds stand with a shoulder to the rock, the Center and the Mart where a deck is hung from the one over it, the locker and the tank house on the inner corners, where two beams cross.
4. What you know it by: the Post's own shed, the green barrel on the crown, and its twin in orange on the deck below.  Neither is Skyreach's alone: the green one (mm231) is on four Verdance maps and the orange one (mm232) on 750
   and 828.  The one that would be is mm221, the great green barrel, which isn't on the sheet yet; with its door on (20, 10) it would stand on columns 16 to 25, from row 0.
5. Who lives here: what flies for the post, what rigs for it, and what the wind left behind.
6. Small places: the two piers with a ship nosed up to each; the sailmaker's with the two looms out on the street; the barometer works, with its glass stuck at STEADY; the boards under the street, where the officers walk; the wash deck.
Heights: 12 the crown and the piers, 10 the square and its decks, 8 the street, 6 the landing and the bridge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 48
# the carpentry: back row, middle, front row, the beam under the front, the legs under the beam.  All of it is real timber off the sheet
RED = ((7964, 7965, 7966), (7972, 7973, 7974), (7980, 7981, 7982), (4296, 4297, 4298), (4304, 4305, 4306))        # the ward's decks: red boards, laid by the Post's own carpenters
LOG = ((4280, 4281, 4282), (4288, 4289, 4290), (4288, 4289, 4290), (4296, 4297, 4298), (4304, 4305, 4306))        # the ways from one to the next: split logs, side by side
OLD = ((11904, 11905, 11906), (11912, 11913, 11914), (11920, 11921, 11922), (11928, 11929, 11930), None)          # the walk under the street: older than the rest of it, and grey


class Hung(Sketch):
    """Rock with nothing under it (Fern's brush, from the Causeway), and decks hung off the side of it: boards that lie at a height like ground does, with their beam and legs showing underneath and the sky under those."""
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
    def boards_(self, kind, x0, y0, x1, y1, ht):
        """a deck, by its corners, in one of the timbers above"""
        self.decks_.append((kind, x0, y0, x1, y1)); b = np.zeros((self.H, self.W), bool); b[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True; self.deck |= b; self.sky &= ~b; self.ht[b] = ht; self.wild &= ~b; self.rocky &= ~b
    def brush(self, L, ts):
        super().brush(L, ts)
        for y, x in np.argwhere(self.rocky & ~self.deck & (L[2] == 0)): L[2, y, x] = 505
        for y, x in np.argwhere(self.sky):                                                               # a roof that reaches out over nothing: it's drawn, and you can't walk on it; its shadow falls a long way down, not here
            if (x, y) in self.held: continue
            v = [int(L[z, y, x]) for z in range(3)]; v = [t for t in v if t and t != 505 and not self.shadow(t)][-2:]; L[:, y, x] = (v + [0, 0])[0], (v + [0, 0])[1], 505
        for x, y in self.shut_:                                                                          # a door with a plate on it that you read and can't open; the front wall of a shop
            a = [int(t) for t in L[:, y, x] if t and t != 505][-2:]; L[:, y, x] = a[0], (a + [0])[1], 505
    def late(self, L):
        super().late(L); self.held = set(); S = self.sky; H, W = self.H, self.W
        from natural.show import tiles                                                                   # whole paving lies on the ground itself, so that a house's shadow and a thing can both lie on top of it
        for y, x in np.argwhere((L[1] >= 28400) & (L[1] < 28649)):
            if tiles(self.tid).tile(int(L[1, y, x])).getextrema()[3][0] == 255: L[0, y, x], L[1, y, x] = L[1, y, x], 0
        for y, x in np.argwhere(S): L[:, y, x] = 0, 505, 0
        end = lambda x, y: 0 if x and S[y, x - 1] else 2 if x + 1 < W and S[y, x + 1] else 1
        for kind, x0, y0, x1, y1 in self.decks_:
            for y in range(max(0, y0), min(H, y1 + 1)):
                for x in range(max(0, x0), min(W, x1 + 1)): L[:, y, x] = kind[0 if y and S[y - 1, x] else 2 if y + 1 < H and S[y + 1, x] else 1][end(x, y)], 0, 0
        for kind, x0, y0, x1, y1 in self.decks_:                                                         # what holds it up
            for x in range(max(0, x0), min(W, x1 + 1)):
                e = end(x, y1) if 0 <= y1 < H else 1
                for j, r in enumerate(kind[3:]):
                    y = y1 + 1 + j
                    if r is None or y >= H or not S[y, x]: break
                    L[:, y, x] = 0, r[e], 505; self.held.add((x, y))
        for z, x, y, t in self.iron:
            L[z, y, x] = t
            if S[y, x]: self.held.add((x, y)); L[2, y, x] = L[2, y, x] or 505


d = Canvas(W, H, "'"); lay = []
def rock_(n, letter, *pts): lay.append((n, d.area(letter, *pts)))
# ---- the needle, from the bottom up
rock_(2, ':', (8, 45), (12, 43), (28, 43), (33, 45), (34, 49), (7, 49)); rock_(3, ':', (9, 44), (12, 42), (28, 41), (32, 44), (32, 47), (8, 47)); rock_(4, ':', (10, 41), (13, 39), (28, 39), (31, 42), (31, 46), (9, 46)); rock_(5, ':', (11, 38), (13, 36), (28, 36), (30, 40), (29, 45), (11, 45))
rock_(6, '.', (12, 33), (28, 34), (29, 38), (28, 44), (12, 44), (12, 38))
rock_(7, '.', (11, 26), (31, 26), (31, 36), (15, 36), (15, 35), (12, 35), (11, 34))
rock_(8, '.', (11, 26), (31, 26), (31, 35), (15, 35), (15, 34), (12, 34), (11, 33))
rock_(9, '.', (12, 18), (29, 18), (30, 26), (12, 26)); rock_(10, '.', (12, 18), (28, 18), (29, 25), (12, 25))
rock_(11, '.', (11, 13), (12, 9), (12, 3), (14, 2), (18, 1), (24, 2), (27, 3), (28, 8), (29, 13), (29, 19), (11, 19)); rock_(12, '.', (12, 11), (12, 3), (14, 2), (18, 1), (24, 2), (27, 3), (28, 8), (28, 18), (12, 18))
# ---- where it's paved
r = lambda w, *p: d.run('_', w, *p, on='.')
d.area('_', (14, 10), (26, 10), (26, 17), (14, 17), on='.'); d.area('_', (14, 19), (24, 19), (27, 20), (27, 23), (23, 24), (16, 24), (13, 22), (13, 20), on='.'); r(3, (19, 23), (19, 32)); d.area('_', (11, 31), (31, 31), (31, 35), (28, 35), (27, 34), (22, 34), (11, 33), on='.'); r(4, (20, 33), (20, 48))
G = lambda k, *p: d.area(k, *p, on='.')
G('f', (14, 26), (17, 26), (17, 27), (14, 27)); G('f', (13, 38), (15, 38), (15, 40), (13, 40))
COVER = d.text() + """
// the hedge on the crown, where the wind comes over first, and what the gym grows behind it
2| 16 hhhhhhhh
3| 13 hh 25 hh
9| 14 f 15 f 24 f 25 f
25| 27 hh
"""
KEY = dict(f=[4939, 4941, 5639], g='tg_lime')
h = Hung(W, H, 60, rock('chalk'), "0-47| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.shut_ = [(22, 30), (28, 30)]; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D(RED, 3, 6, 10, 10, 12); D(LOG, 3, 11, 12, 12, 12)                                                      # the west pier, and the walk along to it
D(RED, 29, 6, 36, 10, 12); D(LOG, 28, 9, 28, 10, 12)                                                     # the east one: the ship for people who can pay, and two logs to step over
D(RED, 4, 15, 10, 17, 10); D(RED, 3, 18, 12, 21, 10); D(RED, 28, 14, 36, 21, 10); D(LOG, 37, 18, 39, 20, 10)   # the Center's deck; the Post's; and the Skybridge
D(RED, 5, 25, 11, 33, 8); D(OLD, 2, 25, 4, 31, 8); D(RED, 2, 32, 4, 34, 8); D(RED, 5, 34, 9, 34, 8); D(LOG, -1, 32, 1, 34, 8)   # the Mart's deck, nailed on to the crane's, which was there first; the way down to the gantries
D(RED, 31, 26, 36, 34, 8); D(OLD, 37, 28, 38, 33, 8)                                                     # the locker's, and the piece they added for the spars
D(OLD, 9, 36, 31, 38, 6); D(RED, 2, 37, 8, 41, 6); D(LOG, 3, 42, 6, 43, 6); D(RED, 32, 36, 39, 42, 6)    # the walk under the street, and the deck at each end of it
h.settle()
h.flight(14, 17, 9, 2, 'chalk'); h.flight(18, 24, 3, 2, 'chalk'); h.flight(18, 34, 4, 2, 'chalk'); h.flight(18, 43, 4, 5, 'chalk')
def rail(y, x0, x1):
    """steel rail along the front of a deck, its foot on the beam: only where the public walks.  A deck people work on has none, and nor has a berth"""
    for x in range(x0, x1 + 1): k = 0 if x == x0 else 2 if x == x1 else 1; h.iron += [(2, x, y, 8011 + k), (2, x, y + 1, 8035 + k)]
def prop(x, y0, y1):
    """a king post: a deck stands on the one below it"""
    h.iron += [(1, x, y, 7984 if y == y0 else 8000) for y in range(y0, y1)] + [(1, x, y1, 8008), (2, x, y1, 505)]
rail(12, 3, 10); rail(21, 3, 11); rail(21, 30, 36); rail(10, 34, 36); rail(38, 9, 11); rail(38, 29, 31); rail(42, 33, 39)
prop(4, 23, 25); prop(10, 23, 25); prop(33, 23, 26); prop(36, 23, 26); prop(8, 36, 37); prop(2, 36, 37)
# ---- the houses
for n, x, y in (('mm231', 20, 10), ('mm232', 31, 18), ('ap_pcred', 8, 18), ('gl_martblue', 7, 30), ('dp83', 15, 30), ('dp64', 22, 30), ('mo9', 28, 30), ('dp39', 34, 32), ('dp45', 34, 41)): h.house(n, x, y)
h.shut_ += [(5, 30), (6, 30), (8, 30)]
# ---- the crown: the gym's own fires, its sign, the Directorate's screens at the edge of the terrace where the square can't not see them
for n, x, y in (('fw_brazier', 16, 11), ('fw_brazier', 24, 11), ('pf_signpost', 17, 11), ('lm_monitors', 24, 15)): h.put(n, x, y)
for x, y in ((13, 4), (14, 7), (25, 4), (24, 8), (12, 22), (28, 22), (26, 40), (12, 28)): h.tree('nt_dpine_sh', x, y)      # every one of them came up in a tub
def crates(*at):
    """a stack of crates with its foot on (x, y)"""
    for x, y in at:
        for j, t in enumerate((4866, 4874, 4882)): h.tile(t, (x, y - 2 + j))
crates((10, 8), (38, 32), (25, 40))
# ---- the west pier: the mail ship's in.  Sacks
for n, x, y in (('lm_mast', 3, 3),): h.put(n, x, y)
h.tile('wr_sacks', (5, 7), (6, 7), (5, 8), (4, 9)); h.tile('hb_rope', (7, 6)); h.tile('hb_bollard0', (8, 6), (6, 6))
# ---- the east pier: the Crownwall ship, for people who can pay, and what they've brought
for n, x, y in (('lm_mast', 35, 3), ('lm_viewer', 35, 8), ('pf_logbench', 29, 7)): h.put(n, x, y)
h.tile('mn_trunk', (33, 9)); h.tile('mn_hatboxes', (34, 9)); h.tile('hb_bollard0', (32, 6), (34, 6)); h.tile('hb_rope', (30, 6))
n = len(h.raws); adrift(h, 'lm_airship', 4, 1); adrift(h, 'lm_airship', 30, 0); h.iron += h.raws[n:]; del h.raws[n:]
# ---- the square, and the wind-rose let into it
h.put('lm_sun', 18, 19); h.iron += [(1, x, y, 0) for y in range(19, 24) for x in range(18, 23)]          # let in: the paving comes up where it lies
for n, x, y in (('lm_news', 11, 19), ('pf_signpost', 36, 17), ('lm_bannerlamp', 13, 19), ('lm_bannerlamp', 26, 19), ('pf_logbench', 24, 23), ('hb_barrel2', 35, 19), ('pf_logbench', 3, 19)): h.put(n, x, y)
# ---- the street: the crane that everything comes up by, the Mart's bins, the sailmaker's looms, which are too wide to go in at the door
for n, x, y in (('hb_crane', 2, 26), ('sh_crates', 9, 28), ('pf_signpost', 4, 31), ('gw_spool', 22, 32), ('gw_spool', 26, 32), ('hb_cask', 25, 29)): h.put(n, x, y)
# ---- the locker's deck: spare spars, and what hangs on them
for n, x, y in (('nt_birch_h', 32, 27), ('nt_birch_h2', 33, 28), ('hb_barrel2', 38, 28)): h.put(n, x, y)
h.tile('hb_rope', (32, 33))
# ---- the wash deck: nobody hangs washing over a street up here, so it's all on this one
for n, x, y in (('hb_washline', 3, 37), ('hb_washline', 3, 39), ('hb_cask', 7, 38), ('hb_keg', 7, 40)): h.put(n, x, y)
# ---- the tank house: painted so the pilots can find the end of the boards.  The only kitchen garden in Skyreach is in two boxes beside it
for x, y in ((38, 37), (38, 40)):
    for i in range(2): h.tile(7675 + i, (x + i, y)); h.tile(7683 + i, (x + i, y + 1))
h.put('hb_barrel2', 32, 40)
# ---- the landing: what the Post wouldn't carry, and the Directorate's barrier, which they have to keep moving for the porters
for n, x, y in (('sh_crates', 14, 38),): h.put(n, x, y)
for i in range(3): h.tile(13128 + i, (23 + i, 42))
def lamp(*at):
    """a storm lamp, where there's an edge to walk off"""
    for x, y in at: h.tile(12026, (x, y - 1)); h.tile(12034, (x, y))
lamp((3, 10), (29, 10), (12, 20), (9, 34), (17, 33), (22, 40), (37, 33), (8, 41))
# ---- who's here
L = h.life
L('DELIBIRD', 9, 9, 'walks', [(9, 12), (4, 12), (4, 10)], why='carries the sacks in from the mail ship, and sits down on them'); L('WINGULL', 5, 5, 'flies', [(9, 3), (4, 2), (1, 5)], why='followed the mail ship in; there is a cook on it')
L('CORVIKNIGHT', 30, 9, face='left', why='the cab, for people the ship won\'t wait for'); D_ = 'light luggage goes up to the ship on it'
L('DRIFLOON', 33, 8, 'flies', [(33, 3)], why=D_)
L('CHATOT', 24, 19, face='up', why='under the screens: says the curfew along with them, half a second early')
Q_ = 'first day with the post: waiting outside the Hall to be given a satchel'
L('ROOKIDEE', 32, 20, face='up', why=Q_); L('ROOKIDEE', 33, 20, face='up', why=Q_); L('ROOKIDEE', 34, 20, face='right', why='the same, and has lost interest')
L('GLAMEOW', 6, 19, 'sleeps', why='the Center\'s doorstep is warm and people step over'); B_ = 'the wind brought it through; it will be gone by tonight'
L('HOPPIP', 14, 20, 'flies', [(20, 22), (26, 21), (31, 25)], why=B_)
L('JUMPLUFF', 25, 21, face='up', why='came with the Hoppip, has got hold of the lamp-post, and is not letting go until it drops')
L('MACHOKE', 5, 32, face='left', why='on the crane; everything the ward eats comes up past him'); L('TRANQUILL', 14, 31, face='up', why='has a letter for this house, and has had it for a while')
L('PIDOVE', 13, 31, face='right', why='is learning the round, and wants to know when they give up')
L('ARIADOS', 24, 32, face='down', why='spins for the sailmaker; they weave it on the two looms and sell it by the fathom'); L('SPINARAK', 25, 32, face='left', why='holds the end')
L('CASTFORM', 29, 31, face='up', why='the glass in the window says STEADY.  It has gone grey about it')
L('TIMBURR', 32, 30, face='up', why='minds the spars, and would like to be asked to carry one')
L('SWABLU', 5, 41, 'sleeps', why='asleep under the washing; you take it for a pillowcase')
L('GROWLITHE', 16, 41, face='up', why='the Directorate\'s: smelt something in the crates, and is the only one at the landing who minds')
L('BOUNSWEET', 39, 39, face='left', why='in the kitchen garden, where it was planted or where it likes it; nobody can say')
L('ALTARIA', 1, 44, 'flies', [(6, 46), (2, 47), (0, 40)], why='you take it for one of the clouds')
DOORS = {(34, 32): (34, 32), (34, 41): (34, 41)}
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
