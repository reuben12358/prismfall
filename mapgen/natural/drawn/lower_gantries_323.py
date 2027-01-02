"""Skyreach - the Lower Gantries (323).
1. What it is: the city's cellar, and it hasn't got a floor.  Everything Skyreach eats comes up through a hole in it on a chain.
2. The one big thing: the Drop.  A shaft of open sky down through all three gantries, with the Mast Ward's own chain hanging in it; the ways round it go left, right and left again.  The rock's all on the west side; the east
   side is boards on long legs, each gantry standing on nothing and hung off the one above.
3. What it's built of, and why: what the crane brought up and nobody sent on.  Crate boards, slates off a barge, bricks that came as ballast, and tin for the lockers.  It's all brown and grey, because paint goes to the
   ward upstairs.  The old grey timber is the first that ever came up; it has rails of the same stuff, since steel costs money.  Every one of the Post's rigging lockers is the same tin shed, here and all over the city, so a
   rigger can find one in the dark.  Whatever's heavy stands on the rock; the goods hall stands on the boards, where the gantry is two decks thick, because that's where the goods are.
4. The thing nobody else has: the winch-head and the Drop, with somebody's piano stuck half way up it.
5. Who lives here: whoever loads, whoever rigs, and whatever nests where nobody looks up.
6. Small places: the winch-head; the old forge, in the one brick house; the guides' berth, with a sky-river barge up on its trestle; the porters' canteen over the lift.
Heights: 14 the top gantry, 10 the middle one, 6 the bottom, and the lift goes on down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 30, 48
# the carpentry: back row, middle, front row, then what shows under the front, a row at a time.  All of it is real timber off the sheet
GREY = ((7637, 7638, 7639), (7637, 7638, 7639), (7637, 7638, 7639), (7664, 7665, 7666), (7672, 7673, 7674), (7680, 7681, 7682))      # the old timber, a beam as thick as a man, and long legs
LOG = ((4280, 4281, 4282), (4288, 4289, 4290), (4288, 4289, 4290), (4296, 4297, 4298), (4304, 4305, 4306))        # split logs, where the weight comes: under the crane, and for the ways across
ROUGH = ((16068, 16069, 16070), (16076, 16077, 16078), (16076, 16077, 16078), (16073, 16074, 16075))              # crate boards on a trestle
TREAD = ((16081, 16082, 16083),) * 3 + ((16084, 16085, 16086),)                                                   # a ladder-stair: treads, and you can see down between them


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
# ---- the tooth: a rock with three ledges bitten in it, one over another, that comes to a point under the last
rock_(2, ':', (4, 43), (11, 43), (11, 49), (4, 49)); rock_(3, ':', (3, 42), (12, 42), (12, 47), (11, 48), (4, 48), (3, 46))
rock_(4, ':', (2, 41), (13, 41), (13, 46), (12, 47), (4, 47), (2, 45)); rock_(5, ':', (2, 40), (13, 40), (13, 46), (4, 46), (2, 44)); rock_(6, '.', (2, 34), (13, 34), (13, 45), (5, 45), (4, 44), (2, 43))
rock_(7, ':', (1, 27), (13, 27), (13, 35), (8, 34), (1, 34)); rock_(8, ':', (1, 27), (13, 27), (13, 33), (1, 33)); rock_(9, ':', (1, 27), (13, 27), (13, 32), (1, 32))
rock_(10, '.', (1, 18), (13, 18), (13, 31), (1, 31))
rock_(11, ':', (1, 9), (14, 8), (13, 20), (6, 20), (4, 21), (1, 21)); rock_(12, ':', (2, 6), (14, 8), (14, 19), (6, 19), (1, 20)); rock_(13, ':', (2, 6), (15, 8), (15, 18), (7, 18), (2, 19))
rock_(14, '.', (2, 5), (6, 3), (13, 4), (15, 7), (15, 17), (8, 17), (5, 18), (2, 16))
# ---- trodden to grit, but for the corners nobody treads in
g = lambda *p: d.area('=', *p, on='.')
g((4, 10), (9, 9), (15, 11), (15, 17), (7, 17), (5, 14)); g((8, 20), (13, 20), (13, 31), (1, 31), (3, 28), (8, 27)); g((-1, 35), (5, 34), (6, 38), (12, 41), (13, 38), (13, 45), (5, 45), (3, 42), (2, 40))
d.area('a', (2, 19), (5, 20), (4, 24), (2, 25), on='.'); d.area('a', (11, 33), (13, 33), (13, 38), (11, 38), on='.')
COVER = d.text(); KEY = dict(a='tg_ash')
h = Hung(W, H, 60, rock('chalk'), "0-47| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'Gravel Spring', 'pf')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.shut_ = []; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D(LOG, 18, 8, 21, 14, 14); D(GREY, 22, 4, 26, 14, 14); D(LOG, 27, 10, 30, 12, 14); D(LOG, 14, 13, 17, 14, 14)      # the top gantry: logs under the winch, boards behind it; the way in from the Mast Ward; the bridge over the Drop
D(GREY, 13, 24, 18, 29, 10); D(GREY, 19, 19, 26, 29, 10)                                                 # the middle one, with the Drop bitten out of it
D(GREY, 13, 36, 21, 42, 6); D(GREY, 15, 35, 27, 40, 6); D(ROUGH, 22, 41, 26, 42, 6); D(LOG, -1, 36, 1, 38, 6)     # the bottom one, and the smugglers' way
D(ROUGH, 13, 43, 16, 48, 6)                                                                              # the lift
D(TREAD, 24, 30, 26, 34, 8)                                                                              # the long ladder-stair down the east side
h.settle(); h.flight(9, 16, 3, 4, 'chalk'); h.flight(2, 30, 3, 4, 'chalk')
def rail(y, x0, x1):
    """the old timber's own rail, along the back of a deck"""
    h.iron += [(1, x, y, 7629 if x == x0 else 7631 if x == x1 else 7630) for x in range(x0, x1 + 1)]
def front(y, x0, x1):
    """and along the front"""
    h.iron += [(2, x, y, 7640 if x == x0 else 7642 if x == x1 else 7641) for x in range(x0, x1 + 1)]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505))]
chain(15, (0, 12), (16, 18)); chain(17, (0, 12), (16, 18))                                                # the Drop's own pair, all the way from the Mast Ward
# ---- what's on the chain: it was going up to somebody on the Mast Ward, and it's been there since Tuesday
S = K.STAMPS['mn_sheet_piano']; h.iron += [(z, 15 + i, 19 + j, t) for j in range(S['h']) for i in range(S['w']) for z, t in ((1, max(int(S['layers'][q][j][i]) for q in range(3))), (2, 505)) if t]
# ---- what the gantries stand on, where they stand on anything: timber lattice from one deck to the next, and a steel tower each side of the lift
def prop(x, y0, y1, base=True): h.iron += [(1, x, y, 7984 if y == y0 else 8000) for y in range(y0, y1 + (not base))] + ([(1, x, y1, 8008), (2, x, y1, 505)] if base else [])
prop(26, 15, 19); prop(14, 31, 36); prop(18, 31, 33, False); prop(22, 31, 33, False)
for x in (12, 17): h.iron += [(2, x, y, 16080 if y == 43 else 16088) for y in range(43, 48)]
rail(4, 22, 26); rail(24, 13, 18); rail(36, 13, 14); h.iron += [(1, 27, 35, 7631)]
front(14, 22, 26); front(29, 13, 22); front(42, 17, 21); front(40, 27, 27)
# ---- the houses
for n, x, y in (('gl_cottage', 6, 10), ('dp39', 12, 10), ('mm20', 4, 27), ('mm18', 23, 25), ('ap_diner', 21, 38), ('dp39', 8, 41)): h.house(n, x, y)
DOORS = {(13, 12): (12, 10), (22, 24): (23, 25), (7, 27): (4, 27), (23, 39): (21, 38), (8, 41): (8, 41)}
# ---- the winch-head, and what's waiting for the hook
def crates(*at):
    """a stack of crates with its foot on (x, y)"""
    for x, y in at:
        for j, t in enumerate((4866, 4874, 4882)): h.tile(t, (x, y - 2 + j))
crates((26, 10)); h.bit('hb_crates4', 1, 0, (23, 41))
def trolley(x, y): [h.tile(t, (x + i, y + j)) for t, i, j in ((16384, 0, 0), (16385, 1, 0), (16392, 0, 1), (16393, 1, 1))]
for n, x, y in (('hb_crane', 18, 7), ('sh_crates', 25, 5), ('pf_signpost', 26, 12)): h.put(n, x, y)
h.tile('wr_sacks', (22, 13), (23, 13), (23, 12)); h.tile('hb_rope', (20, 14)); trolley(22, 7)
# ---- the forge's yard: the only bricks on the gantries
for n, x, y in (('hb_barrel2', 10, 9), ('hb_keg', 9, 11), ('nt_log', 12, 13)): h.put(n, x, y)
h.tile('cv_tools', (5, 11)); h.tile('nt_rocks_s0', (4, 12), (13, 12))
# ---- the guides' berth: the barge is up on its trestle; it only gets wet from below
for i in range(3): h.tile(16073 + i, (10 + i, 24))
for n, x, y in (('hb_boat4', 10, 22), ('hb_post2', 12, 27)): h.put(n, x, y)
h.tile('hb_rope', (9, 24))
# ---- the middle gantry: the goods hall's yard
for n, x, y in (('sh_crates', 17, 25), ('hb_crates4', 14, 28), ('hb_cask', 20, 27), ('hb_barrel2', 26, 27)): h.put(n, x, y)
# ---- the bottom: the porters' canteen, its tables, and what came up the Tetherline
for n, x, y in (('pf_signpost', 4, 38), ('pf_signpost', 11, 41), ('gl_tables', 26, 36), ('hb_barrels', 20, 40), ('nt_birch_h', 7, 35), ('hb_barrel2', 12, 39)): h.put(n, x, y)
trolley(13, 41)
def lamp(*at):
    """a storm lamp, where there's an edge to walk off"""
    for x, y in at: h.tile(12026, (x, y - 1)); h.tile(12034, (x, y))
lamp((23, 29), (13, 27), (24, 40), (22, 12), (2, 41))
n = len(h.raws); adrift(h, 'lm_airship', 20, 44); h.iron += h.raws[n:]; del h.raws[n:]
for x, y in ((8, 5), (10, 4), (7, 20), (11, 36), (4, 34)): h.tree('nt_dpine_sh', x, y)
# ---- who works here
L = h.life
L('MUDSDALE', 23, 10, face='left', why='turns the winch.  It stopped on Tuesday, and nobody has found out what it wants'); C_ = 'loads the hook.  There has been nothing to do since Tuesday'
L('MACHOP', 20, 13, face='left', why=C_); L('MACHOP', 23, 5, 'sleeps', why=C_)
L('SLAKOTH', 15, 8, 'flies', [(15, 9)], why='was on the chain when it started, and will be at the top next week'); G_ = 'there is a hole in one of the grain sacks'
L('SKWOVET', 24, 12, 'bolts', face='left', why=G_); L('SKWOVET', 24, 13, 'bolts', face='left', why=G_)
L('MAGMAR', 7, 11, 'sleeps', why='lives in the old forge; that is why it is still warm in there')
L('AIPOM', 20, 16, 'flies', [(20, 18), (24, 18), (24, 16)], why='greases the chains, one after another')
L('FLOATZEL', 9, 28, face='right', why='goes ahead of the barge up the falls with the rope in its teeth'); L('BUIZEL', 8, 23, 'sleeps', why='is going to, when it is bigger')
L('ORANGURU', 5, 28, face='up', why='comes down every day to see if the chandlery is open, and shakes its head')
L('GUMSHOOS', 24, 27, 'sleeps', why='night porter; came off at six and got as far as here'); L('PURRLOIN', 18, 28, face='left', why='one of these crates had fish in it')
L('SWOOBAT', 16, 32, 'flies', [(21, 33), (18, 31)], why='roosts among the props under the middle gantry')
L('HAWLUCHA', 27, 7, 'flies', [(28, 16), (27, 26), (28, 34), (26, 40)], why='jumps off the top gantry, lands on the bottom one, and walks back up to do it again')
L('GOLETT', 17, 41, face='left', why='holds the brake on the lift.  It was told to in the spring'); L('BRONZOR', 22, 39, face='up', why='hums the same note as whatever is behind that door')
L('KRABBY', 26, 42, face='left', why='got in a crate at the Tetherline end, thinking it was going home')
L('WINGULL', 21, 45, 'flies', [(26, 43), (27, 46), (20, 47)], why='the freighter throws its peelings over that side')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
