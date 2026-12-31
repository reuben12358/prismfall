"""Skyreach - the Skybridge Ward (324).
1. What it is: three stacks of rock, three owners, and a bridge that none of them would pay for.
2. The one big thing: the crossing, and why it isn't straight.  The first span was started from both ends and missed, so there's a sidestep in the middle, and the half that came out too high hangs from an old
   airship until somebody finds the money.  Then it's up on to the Post's terrace, through it and down.  The second span was going to be straight, but a Braviary nested on the line, so it goes round.
3. Who lives here: on the first stack somebody nobody's ever seen, with the only real garden in the city; on the second the Post, in a hurry; on the third the engineers of Substation No. 7, and what they feed.
4. Small places: the step with three sacks of letters on it; the humming mast; the couriers' bench, down a flight where the wind doesn't get; the nest; the iron yard.
Heights: 12 the Post's terrace and the bank behind the cottage, 10 the three stacks, 8 the couriers' garden."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 30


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
rock_(10, '.', (39, 9), (41, 7), (48, 7), (48, 20), (46, 22), (39, 22)); rock_(11, '.', (43, 4), (47, 3), (48, 5), (48, 11), (44, 11)); rock_(12, '.', (43, 4), (47, 3), (48, 5), (48, 10), (44, 10))
# ---- a trodden path, a paved terrace, and an iron yard: you can tell whose you're on by your feet
g = lambda *p: d.area('=', *p, on='.'); r = lambda *p: d.area('_', *p, on='.')
g((1, 14), (11, 14), (11, 19), (10, 21), (7, 21), (7, 17), (1, 17)); g((5, 13), (8, 13), (8, 15), (5, 15)); r((19, 11), (32, 11), (31, 14), (19, 14)); r((26, 5), (31, 5), (32, 11), (26, 11)); r((20, 16), (33, 16), (33, 19), (20, 19)); r((25, 18), (28, 18), (28, 22), (25, 22)); r((39, 16), (46, 16), (46, 19), (39, 20)); r((44, 13), (48, 13), (48, 17), (44, 17))
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (2, 5), (5, 3), (9, 3), (11, 6), (11, 7), (2, 7)); G('f', (2, 17), (5, 17), (5, 19), (2, 19)); G('f', (9, 9), (11, 9), (11, 13), (9, 13)); G('g', (1, 9), (4, 9), (4, 12), (1, 12)); G('f', (21, 21), (24, 21), (24, 23), (21, 23)); G('f', (27, 23), (30, 23), (30, 25), (27, 25)); G('g', (30, 20), (32, 20), (32, 24), (30, 24)); G('g', (44, 11), (47, 11), (47, 13), (44, 13))
COVER = d.text(); KEY = dict(f=[4939, 4941, 5639], g='tg_lime')
h = Hung(W, H, 60, rock('chalk'), "0-29| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'Gravel Spring', 'pf')], steps='chalk', ease=False)
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.under_ = {}; h.solid_ = [(42, 11)]; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D('slat', -1, 14, 1, 16, 10); D('plank', 11, 14, 14, 18, 10); D('up', 15, 13, 15, 16, 11); D('plank', 16, 11, 18, 15, 12)              # in from the Mast Ward; the half built from here; the sidestep; the half built from there
D('plank', 7, 20, 9, 21, 10)                                                                            # a lookout for the telescope
D('grate', 27, -1, 29, 4, 12); D('plank', 25, 3, 26, 4, 12); D('plank', 30, 2, 31, 3, 12)                # the way to the Spire lift, and a stand each side of it for a rod
D('plank', 33, 17, 38, 19, 10); D('grate', 40, 12, 43, 15, 10)                                           # round the nest; and the substation's yard
h.settle(); h.flight(27, 14, 3, 2, 'chalk'); h.flight(25, 19, 3, 2, 'chalk')
def rail(y, *xs): h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in xs]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505))]
chain(16, (5, 10)); chain(18, (5, 10)); n = len(h.raws); adrift(h, 'lm_airship', 14, 2); h.iron += h.raws[n:]; del h.raws[n:]
rail(13, 0, 1, 11, 12, 13, 14)
# ---- the first stack: the cottage, what's been left on the step, and the garden
for n, x, y in (('th_ak', 5, 7), ('hb_barrel2', 8, 12), ('pf_signpost', 3, 17), ('lm_viewer', 8, 19)): h.put(n, x, y)
h.tile('wr_sacks', (4, 13), (5, 13), (3, 13)); h.put('nt_azalea0', 2, 19); h.put('nt_azalea1', 9, 7)
# ---- the second: the glass hall, the squall bell, the clock everybody's late by, and the mast that hums
for n, x, y in (('lb_lab', 19, 6), ('pf_signpost', 24, 12), ('lm_clock', 30, 8), ('lm_mast', 20, 13), ('pf_bellpost', 31, 16), ('lm_pylon', 25, 1), ('lm_pylon', 30, 0), ('hb_boxes', 26, 6)): h.put(n, x, y)
# ---- down the flight, out of the wind
for n, x, y in (('lm_bench', 22, 24), ('hb_cask', 29, 20)): h.put(n, x, y)
# ---- round the nest
h.put('cv_nest', 36, 12)
# ---- the third: No. 7
for n, x, y in (('lb_cycle', 39, 7), ('pf_signpost', 43, 17), ('lm_pylon', 45, 5), ('lm_pylon', 43, 2), ('lm_gen', 40, 14), ('lm_rack', 45, 11), ('lm_rack', 46, 11), ('lm_bench', 43, 20)): h.put(n, x, y)
h.tile('lm_gearbox', (40, 12)); h.tile('lm_cables', (42, 15), (43, 15))
h.iron += [q for x, y, k in ((13, 9, 0), (12, 23, 1), (34, 4, 2), (16, 20, 0), (39, 2, 1), (10, 1, 2)) for q in ((1, x, y, K.P1('fw_gust%d' % k)), (2, x, y, 505))]
# ---- who's here
L = h.life
L('DRAMPA', 9, 16, face='up', why='her dad says there\'s a dragon in the storm.  There\'s one behind her; it likes children, and it\'s trying to see what she\'s looking at')
L('LOMBRE', 8, 10, 'sleeps', why='does the garden at night; that is why nobody has ever seen who does'); W_ = 'turns with the wind, all day'
L('GOSSIFLEUR', 3, 10, face='right', why=W_); L('GOSSIFLEUR', 2, 11, face='down', why=W_); L('ELDEGOSS', 6, 18, face='down', why='stands in the lee of the house and is careful not to sneeze')
L('PIKIPEK', 19, 4, 'flies', [(20, 3), (18, 5)], why='has found some wood to knock on.  It is the ship that is holding up the bridge')
L('BOMBIRDIER', 20, 12, face='down', why='has the express parcels, and is choosing who to drop one on'); L('DODRIO', 29, 11, face='left', why='runs the letters over from the Hall: three heads, three satchels, one pair of legs')
L('MANECTRIC', 27, 8, 'sleeps', why='sleeps by the rods; its fur stands straight up and it seems to like that'); E_ = 'has its paws over its ears, on account of the mast'
L('WHISMUR', 25, 17, face='right', why=E_); L('WHISMUR', 26, 18, face='right', why=E_); L('LOUDRED', 24, 16, face='left', why='can hear a tune in it')
L('SUNFLORA', 24, 22, face='up', why='follows the sun about the couriers\' garden'); L('PIDGEOT', 28, 22, 'sleeps', why='did this run for eleven years.  They still come down and tell her who was late')
L('BRAVIARY', 35, 13, face='down', why='was here before the bridge was'); L('RUFFLET', 36, 13, face='right', why='the reason they built it round')
L('BELLIBOLT', 41, 13, 'sleeps', why='on the warm plate; the engineers have stopped trying to work out which of them is charging the other'); T_ = 'lights up when the big one breathes out'
L('TADBULB', 43, 14, 'grazes', why=T_); L('MORPEKO', 44, 16, 'bolts', face='left', why='has the engineer\'s sandwiches')
L('MUNNA', 41, 18, face='left', why='likes people who look at clouds; they are half way there already')
L('SIGILYPH', 36, 5, 'flies', [(44, 5), (46, 2), (34, 2)], why='goes over at the same time every day.  It used to be guarding something')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
