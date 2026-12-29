"""Skyreach - the Lower Gantries (323).
1. What it is: the city's cellar, and it hasn't got a floor.  Everything Skyreach eats comes up through a hole in it on a chain.
2. The one big thing: the Drop.  A shaft of open sky down through all three gantries, with the Mast Ward's own chain hanging in it; the ways round it go left, right and left again.  The rock's all on
   the west side, sooty, with the doors bolted into it; the east side is boards and iron, hung off the boards above.
3. Who lives here: whoever loads, whoever rigs, and whatever nests where nobody looks up.
4. Small places: the winch-head, where a load's stuck half way; the old forge in the bulkhead; the guides' berth, with a sky-river barge drawn up; the lift, a cage on four chains.
Heights: 14 the top gantry, 10 the middle one, 6 the bottom, and the lift goes on down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 30, 48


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
h.sky = d.g == "'"; h.deck = np.zeros((H, W), bool); h.decks_ = []; h.under_ = {}; h.solid_ = []; h.iron = []; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in lay: h.ht[m] = n
D = h.boards_
D('grate', 18, 8, 21, 14, 14); D('plank', 22, 4, 26, 14, 14); D('slat', 27, 10, 30, 12, 14); D('slat', 14, 13, 17, 14, 14)      # the top gantry: iron at the winch, boards behind it; the way in from the Mast Ward; the bridge over the Drop
D('plank', 13, 24, 18, 29, 10); D('plank', 19, 19, 25, 29, 10)                                           # the middle one, with the Drop bitten out of it
D('plank', 13, 36, 21, 42, 6); D('plank', 15, 35, 27, 40, 6); D('lash', 22, 41, 26, 42, 6); D('slat', -1, 36, 1, 38, 6)            # the bottom one, and the smugglers' way
D('grate', 13, 43, 16, 48, 6)                                                                            # the lift
D('up', 23, 30, 25, 34, 8)                                                                               # the long ladder-stair down the east side
h.settle(); h.flight(9, 16, 3, 4, 'chalk'); h.flight(2, 30, 3, 4, 'chalk')
def rail(y, *xs): h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in xs]
def chain(x, *rows): h.iron += [q for y0, y1 in rows for y in range(y0, y1 + 1) for q in ((1, x, y, K.P1('cv_chain')), (2, x, y, 505))]
chain(15, (0, 12), (16, 18)); chain(17, (0, 12), (16, 18)); chain(24, (16, 18)); chain(20, (16, 18)); chain(14, (31, 35)); chain(20, (31, 34)); chain(17, (44, 47)); chain(26, (30, 34))       # the Drop's own pair, all the way from the Mast Ward; and what each gantry hangs by
rail(3, 22, 23, 24, 25, 26); rail(7, 18, 19); rail(9, 27, 28, 29); rail(35, 0, 1)
# ---- what's on the chain: it was going up to somebody on the Mast Ward, and it's been there since Tuesday
S = K.STAMPS['mn_sheet_piano']; h.iron += [(z, 15 + i, 19 + j, t) for j in range(S['h']) for i in range(S['w']) for z, t in ((1, max(int(S['layers'][q][j][i]) for q in range(3))), (2, 505)) if t]
# ---- the houses, with their backs to the rock
for n, x, y in (('th_m', 4, 5), ('th_ag', 11, 5), ('th_ao', 4, 21), ('wh_c', 20, 18), ('wh_f', 6, 33), ('th_s', 22, 34)): h.put(n, x, y)
# ---- the winch-head
for n, x, y in (('hb_crane', 18, 7), ('sh_crates', 25, 4), ('hb_boxes', 25, 8), ('pf_signpost', 26, 12)): h.put(n, x, y)
h.tile('lm_gearbox', (22, 6)); h.tile('wr_sacks', (22, 13), (23, 14), (22, 14)); h.tile('hb_rope', (20, 14))
# ---- the forge's yard
for n, x, y in (('hb_barrel2', 9, 9), ('hb_keg', 10, 12)): h.put(n, x, y)
h.tile('cv_tools', (9, 11)); h.tile('nt_rocks_s0', (4, 12))
# ---- the guides' berth
for i in range(3): h.tile('pr_leg%d' % i, (9 + i, 26), (9 + i, 27))                                                    # the barge is up on its cradle; it only gets wet from below
for n, x, y in (('hb_boat4', 9, 25), ('hb_post2', 12, 22)): h.put(n, x, y)
h.tile('hb_rope', (12, 27))
# ---- the middle gantry: what's waiting to go up
for n, x, y in (('hb_crates4', 14, 28), ('lm_arclamp', 19, 23), ('hb_cask', 25, 27), ('hb_barrel2', 24, 27)): h.put(n, x, y)
# ---- the bottom: a second crane, for what comes up the Tetherline, and the lift
for n, x, y in (('hb_crane', 18, 34), ('pf_signpost', 4, 38), ('pf_signpost', 11, 41), ('hb_boxes', 25, 38), ('hb_barrels', 27, 36), ('lm_arclamp', 17, 40)): h.put(n, x, y)
h.tile('lm_gearbox', (18, 42))
n = len(h.raws); adrift(h, 'lm_airship', 20, 44); h.iron += h.raws[n:]; del h.raws[n:]
for x, y in ((10, 4), (2, 26), (11, 36)): h.tree('nt_dpine_sh', x, y)
h.iron += [q for x, y, k in ((28, 2, 0), (0, 8, 1), (27, 21, 2), (0, 24, 0), (28, 33, 1), (0, 45, 2), (28, 44, 0)) for q in ((1, x, y, K.P1('fw_gust%d' % k)), (2, x, y, 505))]
# ---- who works here
L = h.life
L('MUDSDALE', 23, 6, face='left', why='turns the winch.  It stopped on Tuesday, and nobody has found out what it wants'); C_ = 'loads the hook.  There has been nothing to do since Tuesday'
L('MACHOP', 23, 10, face='left', why=C_); L('MACHOP', 24, 9, 'sleeps', why=C_)
L('SLAKOTH', 15, 8, 'flies', [(15, 9)], why='was on the chain when it started, and will be at the top next week'); G_ = 'there is a hole in one of the grain sacks'
L('SKWOVET', 24, 13, 'bolts', face='left', why=G_); L('SKWOVET', 24, 14, 'bolts', face='left', why=G_)
L('MAGMAR', 8, 11, 'sleeps', why='lives in the old forge; that is why it is still warm in there')
L('AIPOM', 20, 16, 'flies', [(20, 18), (24, 18), (24, 16)], why='greases the chains, one after another')
L('FLOATZEL', 9, 28, face='down', why='goes ahead of the barge up the falls with the rope in its teeth'); L('BUIZEL', 9, 22, 'sleeps', why='is going to, when it is bigger')
L('ORANGURU', 5, 28, face='up', why='comes down every day to look at the chart on the wall, and shakes its head')
L('GUMSHOOS', 23, 26, 'sleeps', why='night porter; came off at six and got as far as here'); L('PURRLOIN', 18, 28, face='left', why='one of these crates had fish in it')
L('SWOOBAT', 16, 32, 'flies', [(21, 33), (18, 31)], why='roosts among the struts under the middle gantry')
L('HAWLUCHA', 27, 7, 'flies', [(28, 16), (27, 26), (28, 34), (26, 40)], why='jumps off the top gantry, lands on the bottom one, and walks back up to do it again')
L('GOLETT', 19, 42, face='left', why='holds the brake on the lift.  It was told to in the spring'); L('BRONZOR', 25, 40, face='up', why='hums the same note as whatever is behind that door')
L('KRABBY', 25, 41, face='left', why='got in a crate at the Tetherline end, thinking it was going home')
L('WINGULL', 21, 45, 'flies', [(26, 43), (27, 46), (20, 47)], why='the freighter throws its peelings over that side')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
