"""Skyreach - the Smugglers' Gantry (326).
1. What it is: the one part of the city with no ground.  The rock's the ceiling.  Everything here hangs off the underside of Skyreach, and from up on the Mast Ward you'd never know.
2. The one big thing: the ship.  She's one of Odessa's mail-ships; she brought the Rimeholt people up when nobody else would take them, and she was never declared.  So she was run in under the belly of the rock, hung up by
   her mastheads, and they're still living on her.  Over her, right across the top, the belly itself, coming down in teeth.
3. What it's built of, and why: whatever it was made of before.  No two berths are out of the same yard: grey boards, split logs, the Post's red ones, crate wood, and the ship.  The tavern is a farmhouse from somewhere
   that hasn't got a farm any more: it came up whole, thatch and all, and stands where the biggest tooth of rock is right over it to hang it from.  The locker is the Post's tin shed, like every other; nobody has ever
   asked what the Post keeps in one down here.
4. What's only here: a ship hung up in the air, with people living on her.  (The drawing of her is the one in the Hallow Strait, 900, a bay longer there and afloat.)
5. Who lives here: people the airships wouldn't take, the ones who took them, and what does the lookout, the lifting and the carrying for both.
6. Small places: the skiff, off the end of its gantry, with one rope; the tavern door and who is on it; the tent before the mast; the berth that isn't hung from anything at all, it's on Drifblim.
Heights: the berths at 10, 9, 8 and 6; the rock comes down to meet them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 30, 30
# the carpentry: back row, middle, front row, then what shows under the front, a row at a time.  All of it is real timber off the sheet
RED = ((7964, 7965, 7966), (7972, 7973, 7974), (7980, 7981, 7982), (4296, 4297, 4298), (4304, 4305, 4306))        # the Post's
LOG = ((4280, 4281, 4282), (4288, 4289, 4290), (4288, 4289, 4290), (4296, 4297, 4298), (4304, 4305, 4306))        # split logs, under the tavern
OLD = ((11904, 11905, 11906), (11912, 11913, 11914), (11920, 11921, 11922), (11928, 11929, 11930))                # somebody's old quay
ROUGH = ((16068, 16069, 16070), (16076, 16077, 16078), (16076, 16077, 16078), (16073, 16074, 16075))              # crate boards
TREAD = ((16081, 16082, 16083),) * 3 + ((16084, 16085, 16086),)                                                   # a ladder-stair, or a gangway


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
        for (x, y), (a, b, walk) in self.ship_.items():                                                  # the ship: you walk on her deck, and nobody climbs the rail
            if walk: L[:, y, x] = a, 0, b
            else: L[:, y, x] = (a if b else 0), b or a, 505; self.held.add((x, y))
        end = lambda x, y: 0 if x and S[y, x - 1] else 2 if x + 1 < W and S[y, x + 1] else 1
        for kind, x0, y0, x1, y1 in self.decks_:
            for y in range(max(0, y0), min(H, y1 + 1)):
                for x in range(max(0, x0), min(W, x1 + 1)): L[:, y, x] = kind[0 if y and S[y - 1, x] else 2 if y + 1 < H and S[y + 1, x] else 1][end(x, y)], 0, 0
        for kind, x0, y0, x1, y1 in self.decks_:                                                         # what holds it up
            for x in range(max(0, x0), min(W, x1 + 1)):
                e = end(x, y1) if 0 <= y1 < H else 1
                for j, r in enumerate(kind[3:]):
                    y = y1 + 1 + j
                    if r is None or y >= H or not S[y, x] or (x, y) in self.ship_: break
                    L[:, y, x] = 0, r[e], 505; self.held.add((x, y))
        for z, x, y, t in self.iron:
            L[z, y, x] = t
            if S[y, x]: self.held.add((x, y)); L[2, y, x] = L[2, y, x] or 505


d = Canvas(W, H, "'"); lay = []
def rock_(n, *pts): lay.append((n, d.area(':', *pts)))
# ---- the belly of the city.  One long tooth on the left, a broken one in the middle, a heavy shoulder on the right
rock_(2, (-1, -1), (31, -1), (31, 11), (29, 11), (28, 8), (25, 7), (22, 6), (20, 9), (18, 9), (17, 5), (13, 5), (11, 8), (9, 9), (8, 7), (5, 5), (3, 6), (2, 9), (0, 10), (-1, 10))
rock_(3, (-1, -1), (31, -1), (31, 10), (29, 9), (27, 6), (22, 5), (20, 8), (18, 7), (17, 4), (11, 4), (11, 7), (9, 7), (8, 4), (3, 4), (2, 8), (-1, 8))
rock_(4, (-1, -1), (31, -1), (31, 8), (29, 8), (26, 5), (21, 3), (20, 5), (18, 4), (16, 2), (12, 3), (10, 2), (9, 5), (7, 2), (3, 1), (-1, 3))
rock_(5, (6, -1), (31, -1), (31, 6), (28, 6), (25, 3), (20, 2), (15, 1), (8, 1)); rock_(6, (18, -1), (31, -1), (31, 5), (28, 4), (24, 1))
COVER = d.text(); KEY = {}
h = Hung(W, H, 60, rock('chalk'), "0-29| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.shut_ = []; h.iron = []; h.ship_ = {}; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
# ---- the ship, bow to the east, stern to the letters: the real one, a bay shorter than she was built
G9 = {}
for x, y, z, t in K.SHIP: G9.setdefault((x - 36, y - 48), {})[1 if z == 0 else 2] = t
def ship(ox, oy, bays):
    P = RD.tilesets()[h.tid]['passages']
    for (c, y), q in G9.items():
        for i in (i for i, b in enumerate(bays) if b == c):
            x, v = ox + i, oy + y; walk = 1 in q and not any(P[t] & 15 == 15 for t in q.values())
            if 0 <= x < W and 0 <= v < H:
                h.ship_[x, v] = (q.get(1, 0), q.get(2, 0), walk)
                if walk: h.sky[v, x] = False; h.deck[v, x] = True; h.rocky[v, x] = False; h.ht[v, x] = 6
ship(11, 19, [0, 1, 2, 3, 4, 5, 6, *range(11, 23)])
D = h.boards_
D(LOG, 28, 14, 30, 16, 10); D(RED, 19, 13, 27, 17, 10); D(ROUGH, 24, 18, 27, 20, 9)                      # in from the Lower Gantries; the locker's berth; the smith's, a step down
D(LOG, 11, 14, 18, 19, 9)                                                                                # the tavern's
D(OLD, 4, 11, 10, 13, 10); D(TREAD, 8, 14, 10, 17, 9)                                                    # the skiff's gantry, and the way to it
D(TREAD, 16, 20, 17, 21, 8); D(ROUGH, 5, 21, 10, 25, 6); D(OLD, 11, 22, 13, 23, 6)                       # the gangway; the berth that floats; the planks over the ship's rail
h.settle()
def hang(x, y0, y1):
    """timber lattice, bolted to a tooth of the rock and down to a deck"""
    h.iron += [(1, x, y, 8008 if y == y1 else 8000) for y in range(y0, y1 + 1) if h.sky[y, x]]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505)) if h.sky[y, x]]
def hung(name, x, y): n = len(h.raws); adrift(h, name, x, y); h.iron += h.raws[n:]; del h.raws[n:]
hang(9, 8, 10); hang(11, 8, 12); hang(18, 8, 13); hang(19, 9, 12); hang(27, 7, 12)
chain(4, (4, 10)); chain(27, (22, 23)); chain(1, (10, 11), (14, 16))
h.iron += [q for y in range(6, 13) for q in ((1, 21, y, 7999 if y == 12 else 7983), (2, 21, y, 505)) if h.sky[y, 21]]    # goes up through a hatch, to somewhere on the Lower Gantries that says it hasn't got one
# ---- the skiff: a wing, a basket, and one good rope
hung('pf_p_awning', 1, 11); hung('hb_boat1', 1, 12); h.put('pf_signpost', 6, 10); h.tile('hb_rope', (6, 13))
# ---- a boat out on its line, and a freighter that's in no hurry to be seen
hung('hb_boat3', 0, 17); hung('lm_airship', 0, 27)
# ---- the houses
for n, x, y in (('hg59', 14, 15), ('dp39', 23, 14)): h.house(n, x, y)
DOORS = {(14, 15): (14, 15), (23, 14): (23, 14)}
def lamp(*at):
    """a storm lamp, where there's an edge to walk off"""
    for x, y in at: h.tile(12026, (x, y - 1)); h.tile(12034, (x, y))
def crates(*at):
    """a stack of crates with its foot on (x, y)"""
    for x, y in at:
        for j, t in enumerate((4866, 4874, 4882)): h.tile(t, (x, y - 2 + j))
# ---- the tavern's deck: empties on one side, full ones on the other
for n, x, y in (('hb_cask', 11, 17), ('hb_keg', 12, 18), ('hb_barrels', 18, 16)): h.put(n, x, y)
# ---- the locker's berth, and the smith's
for n, x, y in (('pf_signpost', 26, 12), ('hb_crates4', 20, 17), ('hb_barrel2', 27, 16)): h.put(n, x, y)
lamp((19, 15)); crates((25, 20))
# ---- the ship: a tent, the washing on the mainstay, and what you can carry down three flights in the dark
for n, x, y in (('wr_tent_b', 14, 24), ('hb_washline', 17, 25)): h.put(n, x, y)
h.tile('wr_firering', (22, 23)); h.tile('mn_trunk', (19, 23)); h.tile('mn_gramophone', (17, 24)); h.tile('hb_keg', (24, 24))
h.iron += [(2, x, 21, K.P1('pf_lstring%d' % (x % 3))) for x in (18, 19, 21, 22)]                         # their lanterns, which are not shaded, and nobody's had the heart to say
# ---- the floating berth: the letters nobody could deliver, and the medicine
for n, x, y in (('hb_crates4', 5, 25), ('hb_barrel2', 10, 24)): h.put(n, x, y)
h.tile('wr_sacks', (5, 21), (6, 21), (5, 22), (5, 23))
# ---- who's here
L = h.life; F_ = 'holding the berth up, with the big one.  They take turns to have an arm free'
L('DRIFLOON', 5, 19, 'flies', [(5, 20)], why=F_); L('DRIFLOON', 10, 19, 'flies', [(10, 20)], why=F_); L('DRIFLOON', 8, 27, 'flies', [(8, 28)], why='was holding it up, and let go')
L('KECLEON', 7, 24, face='down', why='came in with a crate.  Believes it cannot be seen'); L('FURRET', 6, 22, 'sleeps', why='has a nest in the undeliverable post; it is the only one who ever opened any')
L('PANGORO', 15, 16, face='down', why='on the tavern door, with a leaf in its teeth.  You would knock'); L('PANCHAM', 16, 17, face='down', why='on the tavern door, with a smaller leaf')
L('NOCTOWL', 24, 16, face='right', why='the watch.  It turns its head all the way round, and that is the whole system'); L('HOOTHOOT', 25, 16, face='right', why='learning the watch.  Falls over when it tries the head')
G_ = 'asleep in the roof, the right way up as far as it knows'
L('ZUBAT', 14, 6, 'flies', [(15, 6)], why=G_); L('ZUBAT', 16, 7, 'flies', [(15, 7)], why=G_); L('GOLBAT', 23, 8, 'flies', [(25, 8)], why='goes out when the lanterns go in, and comes back with the news')
L('CRAMORANT', 2, 16, 'flies', [(2, 15)], why='sits on the end of the boat.  That isn\'t a fish it has got, and it won\'t say whose it was')
S_ = 'rolls down the deck when she tips, and back when she tips the other way.  It has stopped trying not to'
L('SPHEAL', 14, 23, 'walks', [(18, 23)], why=S_); L('SEALEO', 22, 25, 'sleeps', why='the mother; has learnt to sleep across the slope')
L('BERGMITE', 9, 25, face='left', why='leans on the medicine crates.  It\'s the reason the medicine keeps'); L('AUDINO', 8, 23, face='right', why='checks what comes in, and listens to the chest of everybody who comes with it')
L('GLISCOR', 28, 12, 'flies', [(28, 11)], why='hangs by its tail over the way in and says nothing to anybody')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
