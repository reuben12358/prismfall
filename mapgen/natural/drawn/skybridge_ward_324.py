"""Skyreach - the Skybridge Ward (324).
1. What it is: three stacks of rock, three owners, and a bridge that none of them would pay for.
2. The one big thing: the crossing, and why it isn't straight.  The first span was started from both ends and missed, so there's a sidestep in the middle, and the half that came out too high hangs from an old
   airship until somebody finds the money.  Then it's up on to the Post's terrace, through it and down.  The second span was going to be straight, but a Braviary nested on the line, so it goes round.
3. What it's built of, and why: you can tell whose ground you're on by your feet.  The Mast Ward's half of the span is the Mast Ward's red boards and steel rail; the Post's half is pale new planking on posts with stone
   shoes; the substation's is riveted plate.  And here there's rock to build on, so this is the one ward with gardens, and with houses that weigh something: the pink cottage, which is the only roof in Skyreach that was
   painted for looks; the far end of the Post's own hall, the same orange barrel you saw from the other side; and Substation No. 7, brick and lead, which nobody would dream of hanging off anything.
4. Who lives here: on the first stack somebody nobody's ever seen, with the only real garden in the city; on the second the Post, in a hurry; on the third the engineers of No. 7, and what they feed.
5. Small places: the step with three sacks of letters on it; the humming mast; the couriers' garden, down a flight where the wind doesn't get; the nest; the plated yard.
Heights: 12 the Post's terrace and the bank behind the cottage, 10 the three stacks, 8 the couriers' garden."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 30
# the carpentry: back row, middle, front row, then what shows under the front, a row at a time.  All of it is real timber and iron off the sheet
RED = ((7964, 7965, 7966), (7972, 7973, 7974), (7980, 7981, 7982), (4296, 4297, 4298), (4304, 4305, 4306))        # the Mast Ward's
LOG = ((4280, 4281, 4282), (4288, 4289, 4290), (4288, 4289, 4290), (4296, 4297, 4298), (4304, 4305, 4306))        # split logs: the way in
PALE = ((14265, 14267, 14270), (14273, 14275, 14278), (14281, 14283, 14286), (14289, 14291, 14294))               # the Post's
IRON = ((424, 425, 426), (432, 433, 434), (440, 441, 442), (8035, 8036, 8037))                                    # the substation's: riveted plate on girders
TREAD = ((16081, 16082, 16083),) * 3 + ((16084, 16085, 16086),)                                                   # a ladder-stair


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
# ---- the first stack: it leans, and comes to a point well over to the left
rock_(4, ':', (1, 23), (7, 23), (5, 28), (4, 30), (2, 30)); rock_(5, ':', (1, 21), (8, 21), (7, 26), (5, 28), (4, 29), (2, 29), (1, 26)); rock_(6, ':', (1, 21), (9, 21), (8, 25), (5, 26), (5, 28), (2, 28), (1, 25)); rock_(7, ':', (1, 20), (11, 20), (10, 24), (7, 25), (5, 25), (4, 27), (2, 27), (1, 24)); rock_(8, ':', (1, 19), (11, 19), (11, 23), (6, 24), (3, 25), (1, 23)); rock_(9, ':', (1, 18), (11, 18), (11, 23), (3, 23), (1, 22))
rock_(10, '.', (1, 8), (11, 8), (11, 21), (10, 22), (3, 22), (1, 20))
rock_(11, '.', (2, 5), (5, 3), (9, 3), (11, 6), (11, 9), (2, 10)); rock_(12, '.', (2, 5), (5, 3), (9, 3), (11, 6), (11, 8), (6, 8), (6, 9), (2, 9))
# ---- the second: a column, and it goes on down out of sight
rock_(5, ':', (18, 27), (33, 28), (33, 31), (18, 31)); rock_(6, ':', (18, 24), (32, 25), (32, 29), (27, 30), (26, 31), (18, 31)); rock_(7, ':', (19, 22), (32, 22), (32, 27), (25, 28), (24, 29), (22, 29), (21, 31), (19, 31))
rock_(8, '.', (19, 19), (32, 19), (32, 25), (28, 26), (22, 27), (20, 26), (19, 24)); rock_(9, '.', (19, 15), (33, 15), (33, 21), (19, 21)); rock_(10, '.', (19, 15), (33, 15), (33, 20), (19, 20))
rock_(11, '.', (19, 7), (22, 5), (31, 5), (32, 8), (32, 16), (19, 16)); rock_(12, '.', (19, 7), (22, 5), (31, 5), (32, 8), (32, 11), (31, 13), (31, 15), (19, 15))
# ---- the one nobody owns
rock_(6, ':', (34, 17), (38, 17), (38, 21), (36, 25), (35, 25), (34, 22)); rock_(7, ':', (34, 15), (38, 15), (38, 20), (37, 22), (34, 19)); rock_(8, ':', (34, 12), (38, 12), (38, 18), (34, 18)); rock_(9, ':', (34, 11), (37, 10), (38, 12), (38, 16), (34, 16)); rock_(10, '.', (34, 11), (37, 10), (38, 12), (38, 15), (34, 15))
# ---- the third: undercut, all its weight on the right
rock_(5, ':', (42, 25), (48, 25), (48, 31), (45, 31), (43, 28)); rock_(6, ':', (41, 24), (48, 24), (48, 30), (46, 30), (44, 27), (42, 27)); rock_(7, ':', (40, 22), (48, 22), (48, 28), (45, 27), (43, 26), (41, 26)); rock_(8, ':', (39, 21), (48, 21), (48, 25), (42, 25), (40, 24)); rock_(9, ':', (39, 19), (48, 19), (48, 23), (44, 24), (39, 23))
rock_(10, '.', (39, 7), (41, 6), (48, 6), (48, 20), (46, 22), (39, 22)); rock_(11, '.', (40, 6), (42, 4), (47, 3), (48, 5), (48, 9), (40, 9)); rock_(12, '.', (40, 6), (42, 4), (47, 3), (48, 5), (48, 8), (40, 8))
# ---- a trodden path, a paved terrace, and an iron yard: you can tell whose you're on by your feet
g = lambda *p: d.area('=', *p, on='.'); r = lambda *p: d.area('_', *p, on='.')
g((1, 14), (11, 14), (11, 19), (10, 21), (7, 21), (7, 17), (1, 17)); g((5, 13), (8, 13), (8, 15), (5, 15)); r((19, 11), (32, 11), (31, 14), (19, 14)); r((26, 5), (31, 5), (32, 11), (26, 11)); r((20, 16), (33, 16), (33, 19), (20, 19)); r((25, 18), (28, 18), (28, 22), (25, 22)); r((39, 16), (46, 16), (46, 19), (39, 20)); r((44, 13), (48, 13), (48, 17), (44, 17))
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (2, 5), (5, 3), (9, 3), (11, 6), (11, 7), (2, 7)); G('f', (2, 17), (5, 17), (5, 19), (2, 19)); G('f', (9, 9), (11, 9), (11, 13), (9, 13)); G('g', (1, 9), (4, 9), (4, 12), (1, 12)); G('f', (21, 21), (24, 21), (24, 23), (21, 23)); G('g', (30, 20), (32, 20), (32, 24), (30, 24)); G('g', (44, 11), (47, 11), (47, 13), (44, 13))
COVER = d.text(); KEY = dict(f=[4939, 4941, 5639], g='tg_lime')
h = Hung(W, H, 60, rock('chalk'), "0-29| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'Gravel Spring', 'pf')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.shut_ = [(42, 11)]; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D(LOG, -1, 14, 1, 16, 10); D(RED, 11, 14, 14, 18, 10); D(TREAD, 15, 13, 15, 16, 11); D(PALE, 16, 11, 18, 15, 12)              # in from the Mast Ward; the half built from here; the sidestep; the half built from there
D(PALE, 7, 20, 9, 21, 10)                                                                                # a lookout for the telescope
D(IRON, 27, -1, 29, 4, 12); D(IRON, 25, 3, 26, 4, 12); D(IRON, 30, 2, 31, 3, 12)                         # the way to the Spire lift, and a stand each side of it for a rod
D(PALE, 33, 17, 38, 19, 10); D(IRON, 40, 13, 43, 15, 10)                                                 # round the nest; and the substation's yard
h.settle(); h.flight(27, 14, 3, 2, 'chalk'); h.flight(25, 19, 3, 2, 'chalk')
def steel(y, x0, x1):
    """the Mast Ward's rail, along the front of a deck, its foot on the beam"""
    for x in range(x0, x1 + 1): k = 0 if x == x0 else 2 if x == x1 else 1; h.iron += [(2, x, y, 8011 + k), (2, x, y + 1, 8035 + k)]
def handrail(y, x0, x1): h.iron += [(2, x, y, 14371) for x in range(x0, x1 + 1)]                         # the Post's: a pale bar on short posts
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505))]
def tower(x, y0, y1): h.iron += [(2, x, y, 16080 if y == y0 else 16088) for y in range(y0, y1 + 1)]       # steel lattice, to carry a rod
steel(18, 11, 14); handrail(15, 16, 18); handrail(19, 33, 33); handrail(19, 38, 38); handrail(21, 7, 9)
chain(16, (5, 10)); chain(17, (5, 10)); n = len(h.raws); adrift(h, 'lm_airship', 13, 2); h.iron += h.raws[n:]; del h.raws[n:]
# ---- the houses
for n, x, y in (('hg47', 6, 12), ('mm232', 22, 11), ('gl_purple', 42, 11)): h.house(n, x, y)
# ---- the first stack: what's been left on the step, and the garden
for n, x, y in (('hb_barrel2', 9, 12), ('pf_signpost', 3, 17), ('lm_viewer', 8, 19), ('nt_azalea0', 2, 19), ('nt_azalea2', 9, 7), ('hb_keg', 8, 13)): h.put(n, x, y)
h.tile('wr_sacks', (5, 13), (4, 13), (4, 12))
def crates(*at):
    """a stack of crates with its foot on (x, y)"""
    for x, y in at:
        for j, t in enumerate((4866, 4874, 4882)): h.tile(t, (x, y - 2 + j))
crates((26, 8), (45, 18))
# ---- the second: the squall bell, the clock everybody's late by, the mast that hums, and two rods on the way to the lift
for n, x, y in (('pf_signpost', 24, 12), ('lm_clock', 30, 8), ('lm_mast', 20, 13), ('pf_bellpost', 31, 16), ('lm_pylon', 25, 1), ('lm_pylon', 30, 0)): h.put(n, x, y)
# ---- down the flight, out of the wind: the couriers' garden, through an iron arch
for n, x, y in (('arch_rose', 25, 20), ('pf_logbench', 21, 24), ('hb_cask', 29, 20)): h.put(n, x, y)
h.tree('nt_blossom', 27, 23)
# ---- round the nest
h.put('cv_nest', 36, 12)
# ---- the third: No. 7, its rods along the bank where nothing taller can spoil them, and its yard of plate
for n, x, y in (('pf_signpost', 43, 17), ('lm_pylon', 46, 2), ('lm_gen', 40, 14), ('lm_rack', 46, 11), ('pf_logbench', 44, 20)): h.put(n, x, y)
tower(41, 3, 5); tower(44, 2, 5)
h.tile('lm_gearbox', (40, 13))
def lamp(*at):
    """a street lamp: blue steel, on the corners people turn at"""
    for x, y in at: h.tile(4383, (x, y - 2)); h.tile(4391, (x, y - 1)); h.tile(4399, (x, y)); h.shut_.append((x, y - 1))
lamp((30, 14), (28, 18), (33, 17))
# ---- who's here
L = h.life
L('DRAMPA', 9, 16, face='up', why='her dad says there\'s a dragon in the storm.  There\'s one behind her; it likes children, and it\'s trying to see what she\'s looking at')
L('LOMBRE', 3, 12, 'sleeps', why='does the garden at night; that is why nobody has ever seen who does'); W_ = 'turns with the wind, all day'
L('GOSSIFLEUR', 3, 10, face='right', why=W_); L('GOSSIFLEUR', 2, 11, face='down', why=W_); L('ELDEGOSS', 6, 18, face='down', why='stands in the lee of the house and is careful not to sneeze')
L('PIKIPEK', 19, 4, 'flies', [(20, 3), (18, 5)], why='has found some wood to knock on.  It is the ship that is holding up the bridge')
L('BOMBIRDIER', 22, 13, face='left', why='has the express parcels, and is choosing who to drop one on'); L('DODRIO', 29, 11, face='left', why='runs the letters over from the Hall: three heads, three satchels, one pair of legs')
L('MANECTRIC', 27, 8, 'sleeps', why='sleeps by the rods; its fur stands straight up and it seems to like that'); E_ = 'has its paws over its ears, on account of the mast'
L('WHISMUR', 25, 17, face='right', why=E_); L('WHISMUR', 26, 18, face='right', why=E_); L('LOUDRED', 24, 16, face='left', why='can hear a tune in it')
L('SUNFLORA', 24, 22, face='up', why='follows the sun about the couriers\' garden'); L('PIDGEOT', 30, 23, 'sleeps', why='did this run for eleven years.  They still come down and tell her who was late')
L('BRAVIARY', 35, 13, face='down', why='was here before the bridge was'); L('RUFFLET', 36, 13, face='right', why='the reason they built it round')
L('BELLIBOLT', 41, 13, 'sleeps', why='on the warm plate; the engineers have stopped trying to work out which of them is charging the other'); T_ = 'lights up when the big one breathes out'
L('TADBULB', 45, 14, 'grazes', why=T_); L('MORPEKO', 44, 16, 'bolts', face='left', why='has the engineer\'s sandwiches')
L('MUNNA', 41, 18, face='left', why='likes people who look at clouds; they are half way there already')
L('SIGILYPH', 36, 5, 'flies', [(44, 5), (46, 2), (34, 2)], why='goes over at the same time every day.  It used to be guarding something')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
