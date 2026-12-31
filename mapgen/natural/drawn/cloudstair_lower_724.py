"""Cloudstair, Lower (724).
1. What it is: a mountain with no earth on it.  It's bare chalk from the clouds to the top, and every garden on the stair was carried up here on somebody's back, a sack at a time, by people who were bringing the post anyway.
2. The one big thing: the stair, going to and fro up the face the way it's gone since before there were lifts, and a garden wherever it turns.  They get smaller as you climb: an orchard at the foot, vegetables half way, flowers
   above that, and by the tunnel one box with one thing growing in it.
3. Who lives here: whoever came with the soil, and whoever came for what's in it.
4. Small places: the leek bed, and the Farfetch'd who's got opinions about it; the garden on the ledge nobody can get to any more; the rain basins; the bed the frost had; the hoist, out over nothing, with its rope going down.
Heights: 5 the foot, 10 the vegetables, 15 the flowers, 20 the tunnel.  Five lines between each, because that's what the sign says."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 60, 58; P1 = K.P1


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
        x, top = self.rope                                                                                # it goes down in front of whatever's there
        for y in range(top, self.H): L[:, y, x] = 0 if self.sky[y, x] else L[1, y, x] or L[0, y, x], P1('lm_cable_v'), 505
        for z, x, y, t in self.over:
            if 0 <= x < self.W and 0 <= y < self.H: L[z, y, x] = t


d = Canvas(W, H, '.'); M = lambda *p: Canvas(W, H, '.').area('#', *p)
d.area("'", (-2, -2), (17, -2), (16, 6), (13, 13), (9, 19), (6, 27), (3, 31), (-2, 34)); d.area("'", (62, -2), (43, -2), (45, 7), (48, 13), (54, 15), (57, 18), (57, 25), (56, 31), (57, 37), (60, 43), (62, 44))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(5, (-1, 48), (11, 48)); r(3, (10, 47), (39, 47)); r(3, (38, 41), (37, 38), (20, 39), (16, 36), (16, 33)); r(3, (36, 38), (43, 38), (46, 35), (50, 35)); r(3, (16, 28), (18, 25), (29, 25), (29, 20)); r(3, (29, 25), (40, 25), (43, 24), (54, 23)); r(3, (29, 16), (29, 5))
# ---- what's growing: beds of carried earth, and the rows in them
KEY = {'t': 'tg_red', 'w': 'tg_straw', 'l': 'tg_lime', 'g': 'tg_gold', 'v': 'tg_violet', 'o': 'tg_rust', 'p': 'tg_pink', 'x': 'tg_ash'}; rows = []
def row(k, y, *runs):
    """one row of something: where it starts and stops, and where there's one missing"""
    for a, b in runs: d.g[y, a:b + 1] = k
row('t', 44, (1, 3), (5, 6)); row('l', 34, (20, 22), (24, 26)); row('l', 35, (20, 26)); row('g', 34, (34, 42)); row('g', 35, (35, 37), (39, 41)); row('w', 51, (22, 23), (30, 31)); row('w', 52, (21, 23), (29, 31)); row('w', 53, (14, 17), (22, 24))
row('v', 19, (42, 46)); row('v', 20, (42, 43), (45, 46)); row('p', 21, (42, 45)); row('x', 18, (49, 51)); row('x', 19, (49, 49), (51, 51)); row('x', 20, (48, 48), (50, 51)); row('p', 29, (26, 27)); row('l', 24, (9, 12)); row('l', 22, (10, 12))
COVER = d.text()
h = Hung(W, H, 60, rock('chalk'), "0-57| 0", COVER, KEY, water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale')], steps='chalk', ground=int(rock('chalk')['rock']['c']), ease=False)
h.sky = d.g == "'"; h.ridges = True; h.over = []
# ---- under the foot
edge(h, 5, (0, 51), (8, 53), (11, 55), (30, 54), (36, 52), (42, 49), (50, 45)); edge(h, 4, (0, 52), (7, 54), (10, 56), (31, 55), (37, 53), (43, 50), (51, 46)); edge(h, 3, (0, 53), (6, 55), (9, 57), (32, 56), (38, 54), (44, 51), (52, 47)); edge(h, 2, (0, 54), (5, 56), (8, 58), (33, 57), (39, 55), (45, 52), (53, 48)); edge(h, 1, (0, 55), (4, 57), (7, 59), (34, 58), (40, 56), (46, 53), (54, 49))
# ---- foot to vegetables
edge(h, 10, (0, 35), (7, 38), (12, 41), (26, 40), (36, 41), (44, 40), (52, 37)); edge(h, 9, (0, 36), (6, 39), (11, 42), (27, 41), (35, 42), (45, 41), (53, 38)); edge(h, 8, (0, 37), (5, 40), (10, 43), (28, 42), (34, 43), (46, 42), (54, 39)); edge(h, 7, (0, 38), (4, 41), (9, 44), (29, 43), (33, 44), (47, 43), (55, 40)); edge(h, 6, (0, 39), (3, 42), (8, 45), (30, 44), (32, 45), (48, 44), (56, 41))
# ---- vegetables to flowers, with the ledge that's left over in the middle of it
edge(h, 15, (0, 28), (20, 26), (36, 28), (50, 29)); edge(h, 14, (0, 29), (21, 27), (35, 29), (49, 30)); edge(h, 13, (0, 30), (48, 31)); edge(h, 12, (0, 31), (47, 32)); edge(h, 11, (0, 32), (46, 33))
# ---- flowers to the tunnel
edge(h, 20, (0, -1), (21, 16), (36, 14), (40, -1)); edge(h, 19, (0, -1), (20, 17), (37, 15), (41, -1)); edge(h, 18, (0, -1), (19, 18), (38, 16), (42, -1)); edge(h, 17, (0, -1), (18, 19), (39, 17), (43, -1)); edge(h, 16, (0, -1), (17, 20), (40, 18), (44, -1))
edge(h, 21, (0, -1), (22, 2), (24, 4), (35, 3), (38, -1)); edge(h, 22, (0, -1), (23, 1), (25, 3), (34, 2), (37, -1)); edge(h, 23, (0, -1), (24, 0), (26, 2), (33, 1), (36, -1)); edge(h, 24, (0, -1), (27, 1), (32, 0), (35, -1)); edge(h, 25, (0, -1), (28, 0), (31, -1))
h.settle()
for m in (M((0, 43), (8, 43), (8, 45), (0, 45)), M((9, 50), (33, 50), (34, 52), (32, 54), (28, 55), (11, 55), (9, 53)), M((18, 33), (28, 33), (28, 37), (18, 37)), M((33, 33), (44, 33), (43, 36), (40, 37), (33, 37)), M((7, 33), (14, 33), (14, 37), (9, 38)),
          M((17, 21), (27, 21), (27, 24), (18, 24)), M((41, 18), (48, 18), (47, 23), (41, 23)), M((48, 17), (53, 17), (53, 21), (47, 22)), M((9, 20), (14, 20), (14, 26), (8, 26)), M((25, 29), (32, 29), (32, 30), (25, 30)), M((44, 46), (48, 46), (48, 48), (43, 48)), M((22, 11), (26, 11), (26, 14), (22, 13))): h.road(('patch', 'E_floorpatch_'), m); h.tilled |= m
TURF = ((5094, 5095), (5102, 5103))
for y, x in np.argwhere(M((10, 51), (32, 51), (33, 52), (31, 53), (12, 54), (10, 53))): h.tile(TURF[y % 2][x % 2], (int(x), int(y)))
h.flight(36, 41, 5, 5, 'chalk'); h.flight(14, 28, 5, 5, 'chalk'); h.flight(27, 16, 5, 5, 'chalk')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
DARK, FLOOR = P1('L_m3a'), P1('L_f1')
# ---- the way in: cut square, by people with somewhere to be
for x in (28, 29, 30): FR = K.STAMPS['cv_frame']['layers']; h.raws += [(0, x, 2, DARK), (1, x, 2, FR[1][0][x - 28] or FR[2][0][x - 28]), (2, x, 2, 505), (0, x, 3, DARK), (1, x, 3, FR[1][1][x - 28] or FR[2][1][x - 28]), (2, x, 3, 505), (0, x, 4, FLOOR), (1, x, 4, 0), (2, x, 4, 0)]
h.tile('gr_tuft0', (23, 12), (25, 12)); h.tile('gr_tuft2', (24, 12), (37, 7), (22, 5), (35, 14))
# ---- irons in the face, for them that climb
for x, y in ((22, 41), (22, 42), (22, 43), (22, 44), (22, 45), (44, 28), (44, 29), (44, 30), (44, 31), (44, 32)): h.raws += [(1, x, y, P1('cv_ladder_q')), (2, x, y, 505)]
P(('pf_signpost', 6, 49), ('pf_signpost', 26, 8), ('pf_beacon', 25, 4), ('pf_beacon', 32, 4))
# ---- the orchard; it's the lowest because trees weigh the most
T('tr_pink', (11, 51), (18, 52), (27, 51)); T('nt_lime', (15, 50), (24, 50), (30, 53))
# ---- the heap.  It comes in by ship, and everybody takes a sack up with them
P(('wr_sacks', 43, 46), ('wr_sacks', 45, 47), ('wr_sacks', 46, 46), ('pf_wagon', 41, 47))
# ---- half way: rain, and somewhere to put it down
P(('cs_pool_a', 29, 34), ('pf_logbench', 46, 39), ('hb_barrel', 45, 36), ('cs_pool_b', 38, 21), ('pf_stonebench', 9, 27), ('wr_sacks', 34, 22),
  ('nt_shrub0', 8, 33), ('nt_shrub0', 11, 33), ('nt_shrub0', 10, 35), ('pf_bamboo', 10, 19), ('nt_azalea1', 18, 21), ('nt_shrub1', 20, 22), ('nt_azalea0', 22, 21), ('nt_shrub1', 25, 21), ('nt_azalea1', 24, 22))
h.tile('gr_tuft0', (13, 35), (13, 36), (19, 34), (10, 25), (12, 25)); h.tile('gr_tuft2', (9, 23), (11, 23), (27, 34), (12, 36), (4, 44))
h.tile('tg_straw', (22, 52), (23, 52), (22, 53), (23, 53), (24, 53), (14, 53), (15, 53), (16, 53), (30, 51), (31, 51), (31, 52))
# ---- the hoist, and its rope going down past everything
h.rope = (56, 20)
P(('hb_crane', 54, 17), ('hb_boxes', 52, 22), ('hb_barrel', 53, 24))
# ---- the top: one box
P(('pf_planter1', 32, 9), ('wr_sacks', 23, 14), ('pf_stonebench', 34, 12), ('hb_boxes', 23, 6))
T('nt_lime', (29, 27))
def L(*a, **k): h.life(*a, **k)
L('MUDBRAY', 38, 47, 'walks', [(38, 38), (30, 38)], face='up', why="a sack of earth, up"); L('MUDBRAY', 40, 47, 'walks', [(40, 38), (32, 38)], face='up', why="her daughter.  Half a sack")
L('DIGLETT', 22, 51, face='down', why="came up in a sack.  Has looked for the bottom and there isn't one"); L('SMOLIV', 26, 53, face='up', why="has planted herself next to the big ones and is waiting"); L('SKWOVET', 12, 53, 'bolts', face='left', why="says it was like that when he got here")
L('PIDOVE', 4, 45, face='up', why="nothing's come up yet"); L('PIDOVE', 6, 46, face='up', why="give it a minute")
L('FARFETCHD', 24, 37, face='down', why="his bed.  He picked every one of these himself and he'll be the one who picks them"); L('FARFETCHD', 13, 38, 'walks', [(16, 38), (16, 37)], face='right', why="has a very short leek and has seen that bed")
L('FLAMIGO', 28, 36, face='right', why="one foot in the rain"); L('FLAMIGO', 32, 35, face='left', why="the other foot")
L('SUNKERN', 37, 36, face='down', turns=False, why="third from the left, standing very straight"); L('SUNFLORA', 38, 35, face='down', turns=False, why="says nobody can tell")
L('LYCANROC', 50, 39, 'sleeps', face='left', why="the rock's warm here till five")
L('BUTTERFREE', 20, 21, 'flies', [(26, 22), (20, 21)], face='right', why="works the west bed"); L('VIVILLON', 43, 19, 'flies', [(46, 21), (43, 19)], face='right', why="works the east one.  They don't speak"); L('COMBEE', 25, 23, 'flies', [(45, 20), (25, 23)], face='right', why="works both")
L('MINIOR', 50, 19, 'sleeps', face='down', why="everybody blames the frost")
L('SWELLOW', 25, 29, face='right', why="the only one with a way to this garden, and it doesn't garden"); L('SWELLOW', 8, 30, 'flies', [(2, 24), (6, 14), (12, 24)], face='up', why="hers")
L('SIGILYPH', 50, 6, 'flies', [(57, 12), (59, 30), (52, 10)], face='right', why="goes round the mountain at the height of a wall that isn't there any more")
L('DODRIO', 33, 24, 'walks', [(41, 24), (50, 24)], face='right', why="up and down the stair since six, for the exercise")
L('NOIBAT', 27, 7, 'sleeps', face='down', why="outside the tunnel.  It's too loud in there"); L('SUNKERN', 34, 10, face='left', why="has been round the box twice and there's no room")
if __name__ == '__main__': h.paint()
