"""Skyreach - the Smugglers' Gantry (326).
1. What it is: the one part of the city with no ground.  The rock's the ceiling.  Everything here hangs off the underside of Skyreach on chains, and from up on the Mast Ward you'd never know.
2. The one big thing: the belly of the rock, right across the top, coming down in teeth; and under it five berths at five heights, made of whatever they were made of before, each hung from the one above.
3. Who lives here: people the airships wouldn't take, the ones who took them, and what does the lookout, the lifting and the carrying for both.
4. Small places: the skiff, off the end of its gantry, with one rope; the tavern, which is the back half of a ship; the Rimeholt people's tents; the berth that isn't on a chain at all, it's on Drifblim.
Heights: the berths at 10, 9, 8 and 6; the rock comes down to meet them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 30, 30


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
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        ON = self.deck | (self.c == '_') | (self.c == '.')
        for kind, x0, y0, x1, y1 in self.decks_:
            for y in range(max(0, y0), min(self.H, y1 + 1)):
                for x in range(max(0, x0), min(self.W, x1 + 1)):
                    r = (7964, 7972, 7980)[2 if y + 1 < self.H and self.sky[y + 1, x] else 1] + (0 if x and self.sky[y, x - 1] else 2 if x + 1 < self.W and self.sky[y, x + 1] else 1)
                    L[:, y, x] = {'plank': r, 'slat': K.P1('bw_h'), 'up': K.P1('bw_v'), 'grate': K.P1('lm_grate'), 'lash': K.P1('cv_raft_m')}[kind], 0, 0
        for y, x in np.argwhere(self.sky):                                                              # the struts
            if y and self.deck[y - 1, x] and self.under_.get((x, y), 1):
                e = 0 if not (x and self.deck[y - 1, x - 1]) else 2 if not (x + 1 < self.W and self.deck[y - 1, x + 1]) else 1; L[:, y, x] = 0, K.P1('pr_leg%d' % e), 505
        for z, x, y, t in self.iron: L[z, y, x] = t


d = Canvas(W, H, "'"); lay = []
def rock_(n, *pts): lay.append((n, d.area(':', *pts)))
# ---- the belly of the city.  One long tooth on the left, a broken one in the middle, a heavy shoulder on the right
rock_(2, (-1, -1), (31, -1), (31, 11), (29, 11), (28, 8), (25, 7), (22, 6), (20, 9), (18, 9), (17, 5), (13, 5), (11, 8), (9, 9), (8, 7), (5, 5), (3, 6), (2, 9), (0, 10), (-1, 10))
rock_(3, (-1, -1), (31, -1), (31, 10), (29, 9), (27, 6), (22, 5), (20, 8), (18, 7), (17, 4), (11, 4), (11, 7), (9, 7), (8, 4), (3, 4), (2, 8), (-1, 8))
rock_(4, (-1, -1), (31, -1), (31, 8), (29, 8), (26, 5), (21, 3), (20, 5), (18, 4), (16, 2), (12, 3), (10, 2), (9, 5), (7, 2), (3, 1), (-1, 3))
rock_(5, (6, -1), (31, -1), (31, 6), (28, 6), (25, 3), (20, 2), (15, 1), (8, 1)); rock_(6, (18, -1), (31, -1), (31, 5), (28, 4), (24, 1))
COVER = d.text(); KEY = {}
h = Hung(W, H, 60, rock('chalk'), "0-29| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.under_ = {}; h.solid_ = []; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D('slat', 28, 14, 30, 16, 10); D('plank', 19, 13, 27, 17, 10); D('slat', 24, 18, 27, 21, 9)              # in from the Lower Gantries; the locker's berth; the step down
D('lash', 12, 15, 15, 20, 9); D('lash', 16, 14, 18, 19, 9)                                               # the tavern's: two rafts that don't quite meet
D('plank', 4, 11, 10, 13, 10); D('slat', 8, 14, 11, 17, 9)                                               # the skiff's gantry, and the way to it
D('up', 17, 20, 18, 21, 8); D('lash', 14, 22, 18, 26, 8); D('lash', 19, 22, 24, 27, 8); D('grate', 25, 22, 26, 24, 8)              # the Rimeholt people's
D('slat', 11, 22, 13, 23, 6); D('plank', 5, 21, 10, 25, 6)                                               # and the one that floats
h.settle()
def rail(y, *xs): h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in xs]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505)) if h.sky[y, x]]
chain(5, (5, 10)); chain(10, (8, 10)); chain(12, (5, 14)); chain(18, (8, 13)); chain(20, (8, 12)); chain(27, (7, 12)); chain(14, (21, 21)); chain(21, (18, 21)); chain(1, (9, 16)); chain(26, (25, 26))
def hung(name, x, y): n = len(h.raws); adrift(h, name, x, y); h.iron += h.raws[n:]; del h.raws[n:]
# ---- the skiff: a wing, a basket, and one good rope
hung('pf_p_awning', 1, 11); hung('hb_boat1', 1, 12); h.put('pf_signpost', 6, 10); h.tile('hb_rope', (6, 13)); rail(10, 7, 8, 9)
# ---- berths for boats, one full
hung('hb_boat3', 0, 17); hung('hb_boat2', 25, 27); hung('lm_airship', 8, 27)
# ---- the tavern, and the locker
for n, x, y in (('sp_tav', 13, 9), ('th_e', 22, 6), ('pf_signpost', 26, 12), ('lm_arclamp_off', 20, 11), ('hb_barrels', 18, 14), ('hb_cask', 12, 18), ('hb_crates4', 20, 17), ('hb_boxes', 26, 18)): h.put(n, x, y)
h.put('lm_ladder', 25, 11)                                                                              # goes up through a hatch, to somewhere on the Lower Gantries that says it hasn't got one
# ---- the Rimeholt people: what you can carry down three flights in the dark
for n, x, y in (('wr_tent_w', 14, 24), ('wr_tent_b', 19, 25), ('hb_washline', 22, 25), ('mn_sofa', 17, 26)): h.put(n, x, y)
h.tile('wr_firering', (24, 23)); h.tile('mn_gramophone', (18, 25)); h.tile('mn_trunk', (17, 25))
h.iron += [(2, x, 21, K.P1('pf_lstring%d' % (x % 3))) for x in (19, 20, 22, 23)]                         # their lanterns, which are not shaded, and nobody's had the heart to say
# ---- the floating berth: the letters nobody could deliver, and the medicine
for n, x, y in (('hb_crates4', 5, 25), ('hb_barrel2', 10, 24)): h.put(n, x, y)
h.tile('wr_sacks', (5, 21), (6, 21), (5, 22), (5, 23))
h.iron += [q for x, y, k in ((14, 7, 0), (0, 13, 1), (3, 27, 2), (28, 25, 0), (21, 28, 1)) for q in ((1, x, y, K.P1('fw_gust%d' % k)), (2, x, y, 505))]
# ---- who's here
L = h.life; F_ = 'holding the berth up, with the big one.  They take turns to have an arm free'
L('DRIFLOON', 5, 19, 'flies', [(5, 20)], why=F_); L('DRIFLOON', 10, 19, 'flies', [(10, 20)], why=F_); L('DRIFLOON', 7, 27, 'flies', [(7, 28)], why='was holding it up, and let go')
L('KECLEON', 7, 24, face='down', why='came in with a crate.  Believes it cannot be seen'); L('FURRET', 6, 22, 'sleeps', why='has a nest in the undeliverable post; it is the only one who ever opened any')
L('PANGORO', 15, 16, face='down', why='on the tavern door, with a leaf in its teeth.  You would knock'); L('PANCHAM', 16, 17, face='down', why='on the tavern door, with a smaller leaf')
L('NOCTOWL', 24, 16, face='right', why='the watch.  It turns its head all the way round, and that is the whole system'); L('HOOTHOOT', 25, 16, face='right', why='learning the watch.  Falls over when it tries the head')
G_ = 'asleep in the roof, the right way up as far as it knows'
L('ZUBAT', 14, 6, 'flies', [(15, 6)], why=G_); L('ZUBAT', 16, 7, 'flies', [(15, 7)], why=G_); L('GOLBAT', 23, 8, 'flies', [(25, 8)], why='goes out when the lanterns go in, and comes back with the news')
L('CRAMORANT', 2, 16, 'flies', [(2, 15)], why='sits on the end of the boat.  That isn\'t a fish it has got, and it won\'t say whose it was')
S_ = 'rolls down the deck when it tips, and back when it tips the other way.  It has stopped trying not to'
L('SPHEAL', 19, 23, 'walks', [(23, 23)], why=S_); L('SPHEAL', 20, 24, 'walks', [(18, 24)], why=S_); L('SEALEO', 21, 22, 'sleeps', why='their mother; has learnt to sleep across the slope')
L('BERGMITE', 9, 25, face='left', why='leans on the medicine crates.  It\'s the reason the medicine keeps'); L('AUDINO', 8, 23, face='right', why='checks what comes in, and listens to the chest of everybody who comes with it')
L('GLISCOR', 28, 12, 'flies', [(28, 11)], why='hangs by its tail over the way in and says nothing to anybody')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
