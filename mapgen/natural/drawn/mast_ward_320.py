"""Skyreach - the Mast Ward (320).
1. What it is: a town rigged like a ship.  There's exactly one rock, and the Gale Post got it; everybody else lives on boards hung off the side.
2. The one big thing: the needle.  It comes down the middle of the map in terraces, the gym on the crown, the wind-rose square, the street, the landing, and goes on down out of the bottom,
   which is where the Cloudstair climbs up it.  Left and right of it there's nothing but decks, and sky under them.
3. Who lives here: what flies for the post, what rigs for it, and what the wind left behind.
4. Small places: the two piers with a ship nosed up to each; the roost at the Dead-Letter door; the sailmaker's, with the rope walk outside it; the iron bridge under the street, where the officers walk.
Heights: 12 the crown and the piers, 10 the square and its decks, 8 the street, 6 the landing and the bridge."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 40, 48


class Hung(Sketch):
    """Rock with nothing under it (Fern's brush, from the Causeway), and decks hung off the side of it: boards that lie at a height like ground does, with their struts showing underneath and the sky under those."""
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
                    L[:, y, x] = {'plank': r, 'slat': K.P1('bw_h'), 'up': K.P1('bw_v'), 'grate': K.P1('lm_grate')}[kind], 0, 0
        for y, x in np.argwhere(self.sky):                                                              # the struts
            if y and self.deck[y - 1, x] and self.under_.get((x, y), 1):
                e = 0 if not (x and self.deck[y - 1, x - 1]) else 2 if not (x + 1 < self.W and self.deck[y - 1, x + 1]) else 1; L[:, y, x] = 0, K.P1('pr_leg%d' % e), 505
        for z, x, y, t in self.iron: L[z, y, x] = t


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
d.area('_', (14, 11), (26, 11), (26, 17), (14, 17), on='.'); d.area('_', (14, 19), (24, 19), (27, 20), (27, 23), (23, 24), (16, 24), (13, 22), (13, 20), on='.'); r(3, (19, 23), (19, 32)); d.area('_', (11, 31), (31, 31), (31, 35), (28, 35), (27, 34), (22, 34), (11, 33), on='.'); r(4, (20, 33), (20, 48))
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (12, 1), (28, 2), (28, 6), (12, 7)); G('f', (14, 26), (17, 26), (17, 28), (14, 28)); G('f', (13, 38), (15, 38), (15, 40), (13, 40))
COVER = d.text(); KEY = dict(f=[4939, 4941, 5639], g='tg_lime')
h = Hung(W, H, 60, rock('chalk'), "0-47| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.under_ = {}; h.solid_ = [(22, 30), (28, 30)]; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D('plank', 3, 6, 10, 10, 12); D('slat', 3, 11, 12, 12, 12)                                               # the west pier, and the walk along to it
D('plank', 29, 6, 36, 10, 12); D('slat', 28, 11, 36, 12, 12)                                             # the east one
D('plank', 3, 14, 10, 17, 10); D('plank', 3, 18, 12, 21, 10); D('plank', 28, 14, 36, 21, 10); D('slat', 37, 18, 39, 20, 10)             # the Center's deck; the Post's; and the Skybridge
D('plank', 2, 25, 11, 33, 8); D('plank', 2, 34, 9, 34, 8); D('slat', -1, 32, 1, 34, 8); D('plank', 31, 25, 37, 34, 8);                # the Mart's deck and the way down to the gantries; the locker's
D('grate', 9, 36, 31, 38, 6); D('plank', 2, 37, 8, 41, 6); D('slat', 3, 42, 6, 43, 6); D('plank', 32, 36, 39, 42, 6)                 # the iron bridge, and the deck at each end of it
h.settle()
h.flight(14, 17, 9, 2, 'chalk'); h.flight(18, 24, 3, 2, 'chalk'); h.flight(18, 34, 4, 2, 'chalk'); h.flight(18, 43, 4, 5, 'chalk')
def rail(y, *xs): h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in xs]
def chain(x, y0, y1): h.iron += [(1, x, y, K.P1('cv_chain')) for y in range(y0, y1 + 1)] + [(2, x, y, 505) for y in range(y0, y1 + 1)]
rail(5, 3, 4, 9, 10, 29, 30, 35, 36); rail(24, 2, 4, 5); rail(36, 2, 4, 5, 6, 8); rail(35, 9, 10); rail(17, 38, 39); rail(31, 0, 1)
chain(3, 23, 24); chain(12, 23, 24); chain(32, 23, 24); chain(36, 23, 24); chain(3, 36, 36); chain(7, 36, 36); chain(6, 5, 5); chain(8, 5, 5); chain(32, 4, 5); chain(34, 4, 5)       # each deck's hung from the one over it, and the ships from the piers
# ---- the houses
for n, x, y in (('lb_council', 14, 5), ('lb_pc', 3, 13), ('lb_gate', 27, 14), ('cv_mart', 6, 25), ('th_ah', 13, 23), ('sp_chand', 21, 24), ('th_ad', 27, 23), ('wh_g', 31, 24), ('th_ai', 33, 35)): h.put(n, x, y)
# ---- the crown: the gym's own fires, its sign, the Directorate's screens at the edge of the terrace where the square can't not see them
for n, x, y in (('fw_brazier', 16, 11), ('fw_brazier', 24, 11), ('pf_signpost', 17, 11), ('lm_monitors', 24, 15), ('lm_topiary', 13, 9), ('lm_topiary', 26, 9), ('pf_sigpole', 27, 14)): h.put(n, x, y)
# ---- the west pier: the mail ship's in.  Sacks
for n, x, y in (('lm_mast', 3, 3), ('hb_boxes', 9, 6)): h.put(n, x, y)
h.tile('wr_sacks', (5, 7), (6, 7), (5, 8), (4, 9)); h.tile('hb_rope', (7, 6), (10, 9)); h.tile('hb_bollard0', (8, 6), (6, 6))
# ---- the east pier: the Crownwall ship, for people who can pay, and what they've brought
for n, x, y in (('lm_mast', 35, 3), ('lm_viewer', 35, 8), ('lm_bench', 29, 7)): h.put(n, x, y)
h.tile('mn_trunk', (33, 9)); h.tile('mn_hatboxes', (34, 9)); h.tile('hb_bollard0', (32, 6), (34, 6)); h.tile('hb_rope', (30, 6))
n = len(h.raws); adrift(h, 'lm_airship', 4, 1); adrift(h, 'lm_airship', 30, 0); h.iron += h.raws[n:]; del h.raws[n:]
# ---- the square, and the wind-rose let into it
h.put('lm_sun', 18, 19); h.iron += [(1, x, y, 0) for y in range(19, 24) for x in range(18, 23)]          # let in: the paving comes up where it lies
for n, x, y in (('lm_news', 11, 19), ('pf_signpost', 36, 17), ('lm_bannerlamp', 13, 19), ('lm_bannerlamp', 26, 19), ('lm_bench', 24, 23), ('hb_barrel2', 34, 18), ('lm_bench', 3, 20)): h.put(n, x, y)
# ---- the street: the crane that everything comes up by, the Mart's bins, the rope walk
for n, x, y in (('hb_crane', 2, 25), ('hb_boxes', 4, 29), ('pf_signpost', 4, 31), ('hb_barrel2', 12, 29), ('lm_arclamp', 17, 29), ('gw_spool', 22, 32), ('gw_spool', 26, 32), ('hb_cask', 16, 29), ('hb_barrel2', 36, 33)): h.put(n, x, y)
h.tile('hb_rope', (31, 34)); h.tile('lm_cables', (24, 33), (25, 33))
# ---- the wash deck: nobody hangs washing over a street up here, so it's all on this one
for n, x, y in (('hb_washline', 3, 37), ('hb_washline', 3, 39), ('hb_cask', 7, 38), ('hb_keg', 7, 40)): h.put(n, x, y)
# ---- the landing: what the Post wouldn't carry
for n, x, y in (('sh_crates', 14, 38), ('hb_boxes', 24, 39)): h.put(n, x, y)
for x, y in ((12, 21), (28, 22), (16, 26), (26, 40)): h.tree('nt_dpine_sh', x, y)
# ---- under the water tank: the only kitchen garden in Skyreach
for x, y in ((37, 37), (37, 39)): h.put('mn_trough_l', x, y); h.put('mn_trough_r', x + 1, y)
h.put('hb_barrel2', 38, 40); h.put('hb_keg', 37, 41)
h.iron += [q for x, y, k in ((12, 0, 0), (1, 8, 1), (38, 13, 0), (0, 22, 2), (37, 4, 1), (39, 27, 2), (1, 38, 0), (38, 45, 1), (4, 46, 2)) for q in ((1, x, y, K.P1('fw_gust%d' % k)), (2, x, y, 505))]                # wind
# ---- who's here
L = h.life
L('DELIBIRD', 9, 9, 'walks', [(9, 12), (4, 12), (4, 10)], why='carries the sacks in from the mail ship, and sits down on them'); L('WINGULL', 5, 5, 'flies', [(9, 3), (4, 2), (1, 5)], why='followed the mail ship in; there is a cook on it')
L('CORVIKNIGHT', 31, 11, face='left', why='the cab, for people the ship won\'t wait for'); D_ = 'light luggage goes up to the ship on these'
L('DRIFLOON', 33, 8, 'flies', [(33, 3)], why=D_); L('DRIFLOON', 34, 5, 'flies', [(34, 2), (34, 8)], why=D_)
L('CHATOT', 24, 19, face='up', why='under the screens: says the curfew along with them, half a second early')
Q_ = 'first day with the post: waiting outside the Hall to be given a satchel'
L('ROOKIDEE', 32, 21, face='left', why=Q_); L('ROOKIDEE', 33, 21, face='left', why=Q_); L('ROOKIDEE', 34, 21, face='right', why='the same, and has lost interest')
L('GLAMEOW', 6, 19, 'sleeps', why='the Center\'s doorstep is warm and people step over'); B_ = 'one of a pair the wind brought through; they will be gone by tonight'
L('HOPPIP', 14, 20, 'flies', [(20, 22), (26, 21), (31, 25)], why=B_); L('HOPPIP', 12, 22, 'flies', [(18, 25), (25, 23), (30, 27)], why=B_)
L('JUMPLUFF', 25, 21, face='up', why='came with them, has got hold of the lamp-post, and is not letting go until it drops')
L('MACHOKE', 5, 28, face='left', why='on the crane; everything the ward eats comes up past him')
P_ = 'has a letter for this house, and has had it for a while'
L('TRANQUILL', 14, 31, face='up', why=P_); L('PIDOVE', 13, 31, face='right', why='is learning the round, and wants to know when they give up')
L('ARIADOS', 24, 32, face='down', why='spins the rope; they sell it by the fathom'); L('SPINARAK', 25, 32, face='left', why='holds the end')
L('CASTFORM', 29, 31, face='down', why='the plate on the door says STEADY.  It has gone grey about it')
L('SWABLU', 5, 41, 'sleeps', why='asleep in the washing; you take it for a pillowcase')
L('GROWLITHE', 15, 41, face='up', why='the Directorate\'s: smelt something in the crates, and is the only one at the landing who minds')
L('ALTARIA', 1, 44, 'flies', [(6, 46), (2, 47), (0, 40)], why='you take it for one of the clouds')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
