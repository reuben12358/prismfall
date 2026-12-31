"""Cloudstair, Summit (726).
1. What it is: the top of the mountain's got a piece out of it, as round as a coin, and the old people said that was where the Wyrm went through.  They built a place under it with no roof, to look up from.
2. The one big thing: the gap.  Two horns of rock with the sky in between, green glass still in the edges of it, and a plank bridge over the top from one horn to the other.
3. Who lives here: whoever comes to look.  Three Mantine go through the gap all day long.  And whoever's come for the Directorate's lamp, which was put up to look for people and is mostly appreciated for being warm.
4. Small places: the round temple, with what's left of its columns; the light, let into the old wall where there used to be a door; the sun floor out on the far horn; the back of the relay box; the hole in the ground you come up out of.
Heights: 10 the way in, 15 the temple, 21 the horns."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 48, 46; P1 = K.P1


class Hung(Sketch):
    """Rock with nothing under it (Fern's, from the Causeway, 740): where it meets the sky there's one line, however high it is."""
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
            if near[y, x] and (self.rocky[y, x] or k in ('nw', 'ne', 'sw', 'se')): L[0, y, x], L[1, y, x] = 0 if out(x, y, k) else F['c'], F[k]
        return R, fl
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.over:
            if 0 <= x < self.W and 0 <= y < self.H: L[z, y, x] = t


d = Canvas(W, H, '.'); M = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the sky: down the west side, down the east, and the piece that's gone
d.area("'", (-2, -2), (7, -2), (7, 4), (6, 10), (7, 16), (5, 21), (4, 28), (2, 34), (1, 40), (-2, 43)); d.area("'", (50, -2), (43, -2), (44, 5), (45, 10), (44, 16), (43, 20), (42, 25), (43, 31), (44, 36), (47, 41), (50, 44))
d.area("'", (28, -2), (28, 1), (26, 3), (24, 6), (24, 9), (24, 12), (25, 15), (28, 17), (32, 17), (35, 15), (36, 12), (36, 9), (36, 6), (34, 3), (32, 1), (32, -2))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(3, (23, 42), (23, 30), (20, 29), (20, 24), (15, 24)); r(4, (15, 18), (15, 12), (14, 8), (14, -1)); r(3, (15, 10), (24, 10)); r(3, (23, 30), (29, 29), (32, 28))
d.area('=', (34, 22), (38, 22), (40, 24), (40, 28), (38, 30), (34, 30), (32, 28), (32, 24))
# ---- dry grass, wherever the wind lets go of it
for g in ([(8, 28), (13, 28), (15, 30), (12, 32), (7, 33)], [(4, 34), (10, 33), (11, 36), (4, 37)], [(39, 31), (41, 30), (42, 35), (38, 35)], [(8, 7), (11, 8), (11, 14), (8, 15)], [(19, 2), (24, 1), (23, 5), (20, 6)], [(26, 39), (29, 38), (29, 42), (27, 42)]): d.area('w', *g, on='.')
COVER = d.text()
h = Hung(W, H, 60, rock('chalk'), "0-45| 0", COVER, {'w': 'tg_straw'}, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('street', 'dusk')], steps='chalk', ground=int(rock('chalk')['rock']['c']), ease=False)
h.sky = d.g == "'"; h.ridges = True; h.over = []
edge(h, 10, (0, 45), (13, 44), (18, 43), (30, 44), (35, 45)); edge(h, 9, (0, 46), (12, 45), (17, 44), (31, 45), (36, 46)); edge(h, 8, (0, 47), (16, 45), (32, 46))
edge(h, 15, (0, 38), (13, 33), (35, 37)); edge(h, 14, (0, 39), (14, 34), (34, 38)); edge(h, 13, (0, 40), (15, 35), (33, 39)); edge(h, 12, (0, 41), (16, 36), (32, 40)); edge(h, 11, (0, 42), (17, 37), (31, 41))
edge(h, 21, (0, 17), (36, 14)); edge(h, 20, (0, 18), (37, 15)); edge(h, 19, (0, 19), (38, 16)); edge(h, 18, (0, 20), (39, 17)); edge(h, 17, (0, 21), (40, 18)); edge(h, 16, (0, 22), (41, 19))
h.settle()
h.flight(13, 17, 5, 6, 'chalk'); h.flight(21, 33, 5, 5, 'chalk')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the city's back gate, what you can see of it
P(('gt_gate4', 10, -6))
# ---- the hole you come up out of, cut down into the floor with a kerb round it
DARK, FLOOR = P1('L_m3a'), P1('L_f1')
for x in (22, 23, 24): h.raws += [(0, x, 42, FLOOR), (1, x, 42, 0), (2, x, 42, 0), (0, x, 43, DARK), (1, x, 43, 0), (2, x, 43, 505)]
# ---- planks over the gap
RL = {'n': 3489, 's': 3489}
for x in range(23, 37):
    for y in (9, 10, 11): h.over += [(0, x, y, 0), (1, x, y, P1('bw_h')), (2, x, y, 0 if y == 10 else 3489)]
# ---- the irons
for y in range(17, 23): h.raws += [(1, 22, y, P1('cv_ladder_q')), (2, 22, y, 505)]
# ---- the wall between the court and the porch.  There was a door in it, four paces wide, and the light's in that now.  It's the only way through (the lead's ruling, 2026-12-31): don't open the wall anywhere else
WL, WM, WE, WV = 'nr_wall_w', 'nr_wall_m', 'nr_wall_e', 'nr_wall_v'
P((WL, 5, 26), (WM, 6, 26), (WE, 7, 26), ('nr_ruin', 8, 25), (WL, 11, 26), (WM, 12, 26), (WM, 13, 26), (WM, 14, 26), (WM, 15, 26), (WE, 16, 26), ('lm_arclamp', 17, 24), ('lm_arclamp', 22, 24), (WL, 23, 26), (WM, 24, 26), (WE, 25, 26), ('nr_ruin', 26, 25), (WV, 29, 26), (WV, 29, 25), (WV, 29, 24), (WV, 29, 23))
P(('pf_signpost', 19, 41), ('pf_signpost', 11, 5), ('lm_sun', 37, 8))
# ---- the round floor, for standing on and looking up.  They've put the relay in the middle of it
P(('lm_monitors', 35, 24), ('nr_col', 33, 22), ('nr_col', 39, 22), ('nr_col', 31, 23), ('nr_col', 41, 25), ('nr_colfall', 31, 30), ('nr_col', 35, 30), ('nr_ruin', 39, 29), ('nr_colfall', 14, 27), ('nr_col', 11, 29), ('nr_ruin', 26, 31), ('nr_col', 18, 30), ('nr_colfall', 26, 38))
# ---- the seats, all of them facing the gap
P(('pf_stonebench', 13, 30), ('pf_stonebench', 13, 32), ('pf_stonebench', 16, 31), ('pf_stonebench', 5, 32), ('pf_stonebench', 29, 32))
# ---- what the Wyrm left in the edges
P(('cr_green_t', 22, 6), ('cr_green_e', 21, 13), ('cr_green_t', 38, 5), ('cr_green_e', 37, 13), ('cr_green_t', 28, 22), ('cr_green_e', 34, 1), ('cr_green_e', 25, 0), ('cr_green_t', 42, 12))
h.tile('pf_stepstone0', (7, 25), (10, 27)); h.tile('cr_green_c', (22, 13), (36, 5), (27, 23), (21, 7), (41, 24), (40, 6), (26, 22), (17, 40))
P(('fw_brazier', 20, 38), ('hb_boxes', 26, 41), ('lm_banner', 21, 0), ('lm_banner', 9, 1))
def L(*a, **k): h.life(*a, **k)
L('MANTINE', 30, 14, 'flies', [(30, 4), (38, 0), (46, 8), (42, 22), (31, 17)], face='up', why="through the gap, round the horn, and through it again.  Nobody showed them"); L('MANTINE', 32, 17, 'flies', [(30, 6), (36, 0), (45, 6), (43, 20), (33, 19)], face='up', why="behind the first")
L('MANTYKE', 34, 19, 'flies', [(31, 8), (34, 1), (44, 4), (44, 18), (35, 20)], face='up', why="behind the second, and clips the edge every time")
L('ELGYEM', 34, 27, face='up', why="looking up through it, counting"); L('ELGYEM', 37, 28, face='up', why="counting the same thing and getting a different answer"); L('BEHEEYEM', 38, 23, face='down', turns=False, why="doesn't need to count.  Was here")
L('HELIOPTILE', 19, 28, face='up', why="as near the lamp as you can lie without setting it off"); L('HELIOPTILE', 15, 29, 'sleeps', face='right', why="it's warm"); L('HELIOLISK', 23, 28, 'sleeps', face='left', why="it's warm, and she got here first")
L('VOLBEAT', 16, 25, 'flies', [(18, 24), (16, 25)], face='right', why="thinks the lamp's the biggest one of them he's ever seen"); L('ILLUMISE', 24, 29, 'flies', [(21, 27), (24, 29)], face='left', why="isn't jealous")
L('MINCCINO', 24, 27, face='left', why="does the glass.  Nobody asked"); L('WATCHOG', 34, 25, face='left', why="looks where the lamp looks"); L('PATRAT', 32, 26, face='left', why="looks where he looks")
L('SOLROCK', 40, 13, face='up', turns=False, why="has the sun floor till noon"); L('LUNATONE', 43, 9, face='left', turns=False, why="has it after")
L('GLISCOR', 24, 15, 'sleeps', face='right', why="on the lip of it.  Taught them both, and look"); L('GLIGAR', 22, 8, face='right', why="watches the Mantine and thinks it could do that"); L('GLIGAR', 21, 9, face='right', why="is going to push it")
L('NOCTOWL', 6, 30, 'sleeps', face='down', why="as far from that lamp as the mountain goes")
if __name__ == '__main__': h.paint()
