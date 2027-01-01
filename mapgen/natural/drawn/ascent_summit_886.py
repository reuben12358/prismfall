"""Sovereign's Ascent Summit (886).
1. What it is: the top of the wall.  It's a white ridge a few steps wide with the whole sky on both sides of it, and for the first time every bird in the country is at your height.
2. The one big thing: what isn't there.  The Crownwall runs across the top from edge to edge; you come up out of a buttress in front of it, a ledge at a time, and there's more air on this map than ground.
3. Who lives here: whatever the wind keeps up.  It comes up the west side of the buttress all day, and everything with wings uses it like a stair.  And one that did it on foot.
4. Small places: the stick rack at the cave mouth; the poles on the neck, a ribbon from everybody who got this far; the ledge where two Rufflet are working up to it; the old one's nest at the end of the wall.
Heights: 10 the ledge, 14 the neck, 18 the top of the wall.  Under it the rock goes down a line or three, and then sky."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 34; P1 = K.P1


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


d = Canvas(W, H, "'"); A = lambda *p: Canvas(W, H, '.').area('#', *p); levels = []
def ledge(n, *pts): levels.append((n, d.area('.' if n in (10, 14, 18) else ':', *pts)))
# ---- the buttress, from the bottom: what's under the ledge, the ledge, what's under the neck, the neck
ledge(7, (7, 28), (33, 28), (31, 36), (12, 36)); ledge(8, (8, 27), (33, 27), (32, 34), (28, 36), (13, 36), (9, 33)); ledge(9, (9, 26), (32, 26), (32, 33), (28, 34), (13, 34), (10, 32))
ledge(10, (10, 25), (33, 25), (33, 28), (31, 32), (26, 33), (14, 33), (10, 30))
ledge(11, (10, 20), (33, 20), (33, 26), (11, 26)); ledge(12, (10, 19), (33, 19), (33, 25), (11, 25)); ledge(13, (11, 18), (33, 19), (33, 24), (11, 24)); ledge(14, (12, 14), (23, 14), (25, 17), (31, 18), (33, 20), (33, 23), (12, 23), (11, 19))
# ---- the wall
ledge(15, (-2, 6), (38, 6), (38, 13), (32, 15), (24, 16), (21, 16), (12, 16), (8, 15), (-2, 13)); ledge(16, (-2, 6), (38, 6), (38, 12), (31, 14), (23, 15), (21, 15), (13, 15), (8, 14), (3, 13), (-2, 12)); ledge(17, (-2, 6), (38, 6), (38, 11), (32, 13), (23, 14), (21, 14), (13, 14), (7, 13), (-2, 11))
ledge(18, (-2, 5), (5, 5), (8, 3), (10, 2), (11, -2), (21, -2), (22, 2), (26, 3), (31, 1), (38, 2), (38, 10), (32, 12), (23, 13), (21, 13), (13, 13), (6, 12), (3, 10), (-2, 10))
r = lambda w, *p: d.run('_', w, *p, on='.')
r(6, (16, -2), (16, 7)); r(5, (16, 7), (17, 10), (17, 17)); r(3, (17, 17), (20, 20), (28, 21), (28, 28), (24, 30), (18, 28), (18, 26)); r(3, (19, 8), (26, 9), (31, 7)); r(2, (14, 9), (10, 9))
G = lambda *p: d.area('"', *p, on='.')
G((0, 6), (5, 6), (8, 8), (6, 10), (0, 9)); G((21, 3), (25, 4), (29, 3), (29, 6), (22, 7)); G((22, 17), (25, 18), (30, 19), (30, 20), (22, 20)); G((11, 28), (15, 27), (15, 30), (11, 30)); G((30, 28), (31, 30), (27, 32), (24, 32), (27, 30))
COVER = d.text().replace(":*", "'*")
h = Hung(W, H, 52, rock('chalk'), "0-33| 0", COVER, {}, wood=['x_pine_snow'], water=('auto', 'Still water snow', 'reborn'), roads=[('auto', 'Packed Snow', 'pf')], steps='chalk', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.ht[:] = 0
for n, m in levels: h.ht[m] = np.maximum(h.ht[m], n)
h.settle()
h.flight(26, 22, 4, 4, 'chalk'); h.flight(15, 12, 5, 4, 'chalk')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
P(('pf_minemouth', 17, 23), ('pf_signpost', 13, 5), ('pf_signpost', 15, 29))
# ---- where the road goes through the parapet: Crownhaven's stone, and it's the first you've seen of it
def pier(x):
    for j, n in enumerate(('lmw_N', 'lmw_N', 'lmw_lip', 'lmw_face', 'lmw_base')):
        for i in range(3): h.put(n + 'wme'[i], x + i, j - 1)
pier(9); pier(20); P(('fw_brazier', 12, 7), ('fw_brazier', 20, 7))
# ---- you won't want the stick any more
P(('wr_rack', 20, 26), ('wr_rack', 21, 26), ('pf_logbench', 22, 26), ('fw_brazier', 16, 25), ('pf_stonebench', 20, 31), ('hb_boxes', 25, 26))
# ---- a ribbon from everybody who got this far, tied on whatever there was
P(('hb_banner', 13, 15), ('fw_ban_e', 21, 16), ('fw_ban_i', 22, 16), ('wr_ban_bone', 23, 16), ('wr_ban_ash', 25, 17))
# ---- the end of the wall is somebody's
P(('fw_skull', 31, 4), ('x_boulder_ice', 34, 3), ('x_boulder_ice', 33, 9), ('x_boulder_ice', 29, 1)); h.tile('cv_nest', (30, 6), (32, 5), (34, 6)); h.tile('wr_bones0', (31, 10), (29, 6)); h.tile('wr_bones1', (33, 11)); h.tile('fw_drift1', (4, 7), (24, 7), (24, 19), (14, 27), (23, 29)); h.tile('fw_drift0', (30, 21), (12, 27), (8, 6))
T('x_pine_snow', (7, 7), (9, 6), (23, 20), (29, 26), (12, 28), (1, 6), (25, 4))
# ---- the wind comes up the west side all day, and everything with wings uses it like a stair
L = h.life
L('STARAPTOR', 4, 30, 'flies', [(8, 26), (6, 21), (2, 24), (4, 30)], face='right', why="bottom of the stair"); L('PIDGEOT', 3, 24, 'flies', [(7, 20), (5, 16), (1, 19), (3, 24)], face='right', why="on its way up"); L('TALONFLAME', 7, 18, 'flies', [(4, 14), (1, 17), (4, 21), (7, 18)], face='left', why="passes everybody"); L('TOGEKISS', 1, 14, 'flies', [(5, 14), (8, 17), (4, 19), (1, 14)], face='right', why="nearly at the top.  Isn't trying")
L('HONCHKROW', 33, 15, 'flies', [(28, 15), (33, 15)], face='left', why="doesn't queue"); L('MURKROW', 31, 14, 'flies', [(27, 15), (31, 14)], face='left', why="his"); L('MURKROW', 34, 17, 'flies', [(30, 16), (34, 17)], face='left', why="his")
L('WATTREL', 33, 26, 'flies', [(34, 20), (33, 26)], face='up', why="three in a line, up the east side"); L('WATTREL', 34, 28, 'flies', [(33, 22), (34, 28)], face='up', why="three in a line"); L('KILOWATTREL', 33, 30, 'flies', [(34, 24), (33, 30)], face='up', why="three in a line, and that's the mother, at the back, counting")
L('RUFFLET', 14, 19, face='left', why="working up to it"); L('RUFFLET', 15, 20, face='left', why="is behind him if he goes"); L('BRAVIARY', 15, 17, face='left', why="hasn't said anything.  Won't")
L('DODRIO', 24, 28, 'sleeps', face='right', why="on foot.  All three of them, all the way"); L('FARFETCHD', 21, 29, face='down', why="on foot, with a stick, and it's keeping the stick")
L('SALAMENCE', 27, 9, 'sleeps', face='left', why="Ama's.  Flew all night"); L('ALTARIA', 24, 8, face='right', why="Hjal's.  Would like to go again")
L('CORVIKNIGHT', 4, 8, face='down', why="holds the west end of the wall, in the wind, with its feet"); L('XATU', 12, 10, face='down', why="one eye on Crownhaven and one on the way you came")
L('PIDOVE', 18, 31, face='up', why="there's always one at the bench"); L('PIDOVE', 22, 31, 'bolts', face='left', why="and one that wants its crumbs")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
