"""Anchorhold (730).
1. What it is: the end of the glacier, and everything's tied to it.  The ice goes over the edge a few yards a year and takes a bit of the town with it.  Two winters ago it took Halvard's house, with Halvard in, and they put
   two chains on it and tied it back.  It's still out there.  There's a light on.
2. The one big thing: the edge.  The glacier just stops, all the way across the top, and past it there's the sky over the fjord, with the ships in it.  From the edge the chains come back through the middle of the town, down over
   the step and between the houses, to anchors as big as a room.
3. What they live on: mooring, and iron.  What hangs out to dry: fish and flags.  Where everybody passes: the long pier, when the mail's going.  Where the town gives up: the bay, where it came off.
4. Small places: the house on the berg; the smithy, with anchors in a row outside it waiting to be fetched; the chain with nothing on the end; the Wren's Folly, that's been told it can't leave and is leaning on its rope; the sledges
   made up for the night convoy; the forecaster's instruments.
Heights: 0 the gate, 2 the town, 6 the quay.  Then nothing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 68, 60; P1 = K.P1
WAIVE = {(18, 33), (17, 34), (19, 34)}                                                                # the Center's front.  In the game now there's a hole in it either side of the door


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
        for x, y0, y1 in self.chains:                                                                     # a chain goes over whatever's in the way of it: the air, a cliff, the street
            for y in range(max(0, y0), y1 + 1):
                if self.sky[y, x]: L[:, y, x] = 0, P1('lm_cable_v'), 505
                elif y in self.drops: L[:, y, x] = L[1, y, x] or L[0, y, x], P1('lm_cable_v'), 505
                else: L[2, y, x] = P1('lm_cable_v')
        for z, x, y, t in self.over:
            if 0 <= x < self.W and 0 <= y < self.H: L[z, y, x] = t


d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the air
d.area("'", (-2, -2), (70, -2), (70, 13), (64, 12), (60, 10), (57, 9), (54, 7), (47, 8), (45, 11), (45, 14), (42, 17), (38, 16), (35, 12), (35, 9), (32, 7), (24, 8), (20, 6), (16, 8), (15, 10), (8, 10), (3, 13), (-2, 12))
# ---- the quay
R((2, 15), (4, 13), (8, 10), (15, 10), (16, 8), (20, 6), (24, 8), (32, 7), (35, 9), (35, 12), (38, 16), (42, 17), (45, 14), (45, 11), (47, 8), (54, 7), (57, 9), (60, 11), (59, 17), (57, 22), (50, 22), (49, 23), (41, 23), (40, 22), (8, 22), (8, 19), (3, 18))
# ---- the town
R((12, 27), (16, 25), (30, 25), (44, 25), (52, 25), (55, 28), (55, 33), (54, 38), (60, 41), (62, 46), (60, 50), (40, 51), (26, 50), (16, 50), (12, 47), (9, 43), (6, 41), (6, 37), (9, 33), (11, 30)); R((22, 51), (30, 52), (42, 52), (58, 51), (56, 54), (43, 57), (42, 62), (29, 62), (28, 57), (22, 54))
# ---- the bit that came off
berg = [(3, [(37, 6), (45, 6), (44, 10), (42, 13), (40, 14), (38, 12)]), (4, [(36, 5), (45, 5), (45, 9), (43, 11), (38, 11), (36, 9)]), (5, [(36, 3), (38, -1), (45, -1), (46, 3), (45, 8), (36, 8)])]; high = []
for n, p in berg: high.append((n, d.area('.' if n == 5 else ':', *p)))
for q in ([(38, 43), (44, 41), (49, 42), (48, 45), (41, 46), (38, 45)], [(20, 40), (25, 39), (28, 42), (24, 44), (20, 43)], [(53, 34), (56, 34), (58, 41), (55, 41)], [(12, 32), (13, 32), (13, 37), (10, 36), (10, 33)], [(39, 32), (43, 32), (43, 35), (39, 35)], [(56, 48), (61, 46), (61, 50), (56, 50)], [(2, 15), (7, 14), (8, 18), (3, 18)], [(31, 23), (36, 23), (35, 26), (32, 26)]): d.area('#', *q, on='.')
r = lambda w, *p: d.run('_', w, *p, on='.')
r(8, (35, 62), (35, 56)); r(5, (35, 57), (35, 49), (33, 44), (30, 38), (27, 32), (27, 25)); r(4, (27, 20), (28, 15), (28, 9)); r(4, (27, 18), (38, 18), (46, 18), (52, 14), (52, 9)); r(3, (18, 35), (18, 38), (28, 38)); r(3, (31, 35), (31, 38)); r(4, (32, 39), (42, 39), (47, 37), (47, 28), (47, 25)); r(3, (47, 20), (47, 25)); r(3, (16, 46), (16, 48), (32, 47)); r(3, (34, 48), (44, 47), (52, 48)); r(3, (28, 17), (14, 14), (8, 14))
COVER = d.text().replace(":*", "'*")
h = Hung(W, H, 52, rock('ice'), "0-59| 0", COVER, {}, wood=['x_pine_snow', 'x_tree_snow'], water=('auto', 'Frozen Pond', 'pf'), roads=[('auto', 'Packed Snow', 'pf')], steps='ice', tall=8331, shade='s', hedge='snow', ground=10395, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.over = []
edge(h, 2, (0, 48), (9, 49), (20, 50), (40, 51), (56, 50), (63, 47)); edge(h, 1, (0, 50), (8, 50), (19, 51), (41, 52), (55, 52), (64, 49))
edge(h, 6, (0, 18), (8, 21), (41, 22), (50, 21), (60, 18)); edge(h, 5, (0, 20), (7, 22), (40, 23), (51, 22), (61, 20)); edge(h, 4, (0, 22), (6, 24), (17, 23), (39, 24), (52, 23), (62, 22)); edge(h, 3, (0, 25), (5, 27), (13, 25), (18, 24), (38, 25), (53, 25), (63, 25))
for n, m in high: h.ht[m] = n
h.settle(); h.wild &= h.ht != 1
h.flight(25, 21, 4, 4, 'ice'); h.flight(46, 22, 3, 4, 'ice'); h.flight(32, 50, 6, 2, 'ice')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: [h.tree(n, x, y) for x, y in at]
# ---- the chains
h.drops = range(21, 28); h.chains = [(10, 4, 28), (37, 11, 27), (42, 10, 27), (20, 2, 14), (56, 5, 13)]
P(('pf_anchor', 9, 28), ('pf_anchor', 36, 27), ('pf_anchor', 41, 27), ('pf_anchor', 19, 14), ('pf_anchor', 55, 13))
# ---- the piers, out over nothing
def deck(x0, y0, x1, y1): h.over += [(z, x, y, t) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z, t in ((0, (7972 if x == x0 else 7974 if x == x1 else 7973) + (8 if y == y1 and not h.sky[min(y + 1, H - 1), x] else 0)), (1, 0), (2, 0))]
deck(26, 2, 30, 9); deck(50, 4, 53, 9)
def aloft(name, x, y):
    """something with nothing under it"""
    S = K.STAMPS[name]
    for j in range(S['h']):
        for i in range(S['w']):
            t = [v for v in (int(S['layers'][z][j][i]) for z in range(3)) if v]
            if t: h.over += [(0, x + i, y + j, t[-2] if len(t) > 1 else 0), (1, x + i, y + j, t[-1]), (2, x + i, y + j, 505)]
aloft('lm_airship', 20, 2); aloft('lm_airship', 31, 3); aloft('lm_airship', 54, 2); aloft('lm_airship', 7, 2); aloft('lm_airship', 62, 6); aloft('lm_airship', 14, 0)
P(('hb_bollard1', 26, 10), ('hb_bollard0', 30, 10), ('hb_bollard1', 50, 10), ('lm_mast', 23, 7), ('lm_mast', 33, 8), ('lm_mast', 47, 8), ('lm_mast', 58, 11), ('lm_mast', 7, 10))
# ---- Halvard's.  Two chains, to be sure
P(('wb_hut', 38, 1), ('fw_smoke_a', 41, 0), ('fw_brazier', 37, 4), ('x_pine_snow', 44, 0))
# ---- the houses
P(('wb_pc', 14, 29), ('wb_short', 28, 29), ('wb_short', 44, 29), ('wb_hut', 14, 41), ('pf_pcsign', 23, 33), ('pf_signpost', 36, 36), ('pf_signpost', 28, 52), ('lm_bannerlamp_w', 26, 11))
P(('pf_whalebone', 29, 34), ('pf_whalebone', 33, 34), ('fw_rack', 34, 31), ('fw_rack', 34, 34), ('hb_barrel2', 27, 33), ('fw_smoke_w', 32, 27), ('fw_smoke_a', 17, 40), ('fw_wood', 12, 45), ('fw_wood', 12, 44), ('fw_wood', 23, 36), ('fw_boat_over', 31, 45), ('hb_rope', 34, 45))
# ---- the smithy.  Nobody makes an anchor to stock; every one of those is somebody's, and they haven't come for it
P(('fw_smoke_a', 48, 27), ('pf_anchor', 51, 28), ('pf_anchor', 51, 33), ('pf_anchor', 54, 30), ('hb_crane', 50, 37), ('fw_brazier', 43, 34), ('hb_barrel2', 50, 33), ('fw_wood', 41, 34)); h.tile('wr_ember0', (44, 36), (47, 38)); h.tile('wr_ember2', (44, 38)); h.tile('hb_rope', (53, 39), (54, 35))
# ---- the convoy, made up and waiting for dark
P(('fw_sled', 21, 45), ('fw_sled', 24, 45), ('fw_sled', 27, 45), ('hb_boxes', 20, 46), ('fw_ban_i', 23, 46), ('fw_brazier', 29, 46)); h.tile('wr_sacks', (21, 44), (24, 44)); h.tile('fw_tracks0', (30, 49), (33, 53), (33, 56), (36, 55))
# ---- the forecaster's: three ways of asking the same question
P(('lm_viewer', 19, 44), ('pf_sigpole', 20, 41), ('fw_ban_e', 13, 47), ('fw_ban_i', 14, 47), ('hb_barrel2', 19, 46)); h.tile('wr_dial', (18, 45))
# ---- the pedlar's, and the trader's cart
P(('pf_stall1', 50, 45), ('hb_boxes', 53, 45), ('wr_tent_b', 54, 42), ('hb_barrel2', 49, 45), ('wr_bonecart', 9, 37), ('hb_boxes', 6, 40), ('wr_firering', 10, 40))
# ---- the quay: every sack
h.tile('wr_sacks', (24, 13), (25, 13), (24, 14), (25, 14), (25, 15), (31, 12), (31, 13), (32, 13)); P(('hb_crates4', 31, 15), ('hb_boxes', 22, 14), ('hb_crane', 14, 9), ('hb_boxes', 17, 14), ('pf_barricade', 51, 10), ('hb_crates4', 49, 15), ('hb_boxes', 54, 15), ('pf_wlamp', 24, 18), ('pf_wlamp', 29, 18), ('pf_wlamp', 45, 19), ('pf_wlamp', 31, 47), ('pf_wlamp', 38, 47), ('fw_brazier', 31, 52), ('fw_brazier', 38, 52)); h.tile('hb_rope', (12, 14), (30, 13), (49, 12), (33, 14)); h.tile('fw_crack0', (39, 18), (33, 11), (46, 14)); h.tile('fw_crack1', (41, 19), (36, 15), (44, 18)); h.tile('fw_crack2', (43, 18), (34, 13))
h.over += [(2, x, y, P1(n)) for n, x, y in (('hb_bollard0', 26, 4), ('hb_bollard1', 30, 4), ('hb_bollard0', 53, 5), ('hb_rope', 29, 7), ('wr_sacks', 27, 6), ('wr_sacks', 27, 7), ('gd_rope1', 31, 5), ('gd_rope0', 25, 4))]
P(('x_boulder_ice', 15, 19), ('x_boulder_ice', 34, 16), ('x_boulder_ice', 58, 34), ('x_boulder_ice', 40, 36), ('x_boulder_ice', 8, 45), ('x_boulder_ice', 45, 52), ('x_boulder_ice', 26, 55), ('x_boulder_ice', 59, 43)); T('x_pine_snow', (56, 27), (24, 26), (38, 40), (56, 45), (41, 55), (24, 53), (18, 18), (54, 18), (30, 42), (12, 27))
# ---- who holds on
L = h.life
L('EISCUE', 43, 5, face='right', why="Halvard's.  Fishes off the edge of it.  There's nothing down there but it's peaceful"); L('PELIPPER', 40, 17, 'flies', [(40, 8), (40, 17)], face='up', why="takes him his bread"); L('FROSLASS', 40, 19, face='up', why="comes to the bay every night and looks at the light")
L('DURANT', 36, 18, 'walks', [(36, 20), (38, 20), (38, 18)], face='down', why="eating the rust off.  They pay it"); L('DURANT', 43, 20, 'walks', [(43, 19), (41, 19), (41, 20)], face='left', why="eating the rust off the other one")
L('DELIBIRD', 28, 17, 'walks', [(28, 14), (29, 11), (28, 14)], face='up', why="a sack at a time"); L('DELIBIRD', 27, 20, 'walks', [(27, 16), (29, 13), (27, 16)], face='up', why="a sack at a time, behind the first"); L('CRAMORANT', 34, 33, face='up', why="that's one of theirs in its mouth and it's hoping nobody'll ask")
L('MAGMORTAR', 45, 36, face='right', why="keeps the forge lit.  Is the forge, some mornings"); L('TINKATON', 48, 37, face='left', why="does the finishing.  Nobody's ever had to ask her to hit it harder"); L('CONKELDURR', 52, 42, 'sleeps', face='left', why="carried that one down from the quay by itself, and would like to be left alone now")
L('CETITAN', 26, 47, 'sleeps', face='left', why="pulls the first sledge"); L('CETODDLE', 23, 48, face='right', why="wants to pull the second"); L('CETODDLE', 28, 47, face='left', why="is on the third, and thinks that's pulling")
L('CASTFORM', 18, 47, face='left', why="rain, since four o'clock.  He's written it down"); L('GLACEON', 15, 36, 'sleeps', face='right', why="outside the Center.  Won't go in, it's too warm")
L('SNORUNT', 18, 12, face='up', why="throws a bit of ice off the edge"); L('SNORUNT', 17, 12, face='up', why="counts"); L('SNORUNT', 16, 13, face='right', why="it's never got to the end of the numbers it knows")
L('DEWGONG', 27, 36, face='right', why="waits by the fisher's door for the one who said dusk"); L('SEALEO', 25, 36, 'sleeps', face='right', why="has stopped waiting")
L('MURKROW', 53, 14, 'flies', [(55, 7), (52, 6), (50, 12)], face='left', why="after the Klefki"); L('MORPEKO', 49, 17, 'bolts', face='right', why="in the impounded crates.  Isn't supposed to be in the impounded crates")
L('YAMPER', 34, 54, 'walks', [(34, 57), (36, 57), (36, 54)], face='down', why="meets every sledge that comes up the glacier"); L('SNOVER', 28, 56, face='right', why="holds on as well")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
