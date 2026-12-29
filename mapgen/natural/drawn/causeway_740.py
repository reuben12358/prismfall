"""The Conductors' Causeway (740).
1. What it is: rods first, road second.  Every stone up here was chosen because lightning likes it, and the road goes where the first strike went, so from the air it's still the shape of it.
2. The one big thing: the bolt.  Down off the north stone to the right, back all the way to the left, and down again over the first span, on stones that hang in nothing and come to a point.
3. Who lives here: whatever eats what the rods let drop.  Everything stands near a rod but for one flock, on the one stone where the rod is dead.  The gold grass is what the current does to grass; on the
   quiet stone it's still green, and the live rail along the edge of the span goes out halfway over.
4. Small places: the reader's instruments beside the north road; the three pines that were hit, one of them still going; the linemen's hut and their washing; the coach stop with a clock; the quiet stone.
Heights: 10 the ground, 12 the high terrace over the bells; under the ground every stone has its own lines, down to a point."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 72, 84
class Hung(Sketch):
    """Rock with nothing under it.  Where a stone meets the sky it has one line, however high it is, so a stone can be thin at the back and deep at the front and come to a point."""
    def roles(self):
        S = self.sky; T = self.ht; R = {}; self.bad = []; at = lambda x, y: (min(max(x, 0), self.W - 1), min(max(y, 0), self.H - 1))
        for y, x in np.argwhere(~S):
            v = T[y, x]; low = {}
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                a, b = at(x + dx, y + dy); low[dx, dy] = S[b, a] or T[b, a] < v
                if not S[b, a] and v - T[b, a] > 1: self.bad.append((int(x), int(y), int(v - T[b, a])))
            N, Z, A, E = low[0, -1], low[0, 1], low[-1, 0], low[1, 0]
            k = ('sw' if Z and A else 'se' if Z and E else 's' if Z else 'nw' if N and A else 'ne' if N and E else 'n' if N else 'w' if A else 'e' if E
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
        for (x, y), k in R.items():
            if near[y, x] and (self.rocky[y, x] or k not in ('n', 's', 'ise', 'isw', 'ine', 'inw')): L[0, y, x], L[1, y, x] = 0, F[k]          # the sky shows round a corner, not grass
        return R, fl
    def brush(self, L, ts):
        super().brush(L, ts)
        span = {(x, y) for z, x, y, v in self.iron if z == 1}
        for y, x in np.argwhere(self.rocky & (L[2] == 0)):
            if (x, y) not in span: L[2, y, x] = 505                              # nobody steps off a span onto the underside of a stone
    def late(self, L):
        super().late(L)
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'"); under = []
def hang(top, *lines):
    """a stone in the sky: the ground on top, then its lines from the lowest to the highest, every one an outline of its own"""
    for n, pts in enumerate(lines): under.append((10 - len(lines) + n, Canvas(W, H, '.').area('#', *pts))); d.area(':', *pts)
    under.append((10, d.area('.', *top)))
# ---- the north stone, where the wood comes up to it
hang([(24, -1), (45, -1), (46, 4), (43, 8), (43, 13), (40, 17), (31, 17), (28, 12), (24, 8), (22, 3)],
     [(22, 0), (46, 0), (45, 13), (41, 19), (38, 21), (33, 20), (28, 15), (23, 10)], [(22, 0), (46, 0), (44, 13), (40, 19), (32, 19), (28, 14), (22, 8)])
# ---- the great stone
hang([(16, 24), (22, 22), (26, 21), (32, 21), (34, 23), (41, 23), (47, 25), (49, 28), (48, 35), (51, 39), (50, 45), (44, 47), (39, 44), (34, 42), (29, 43), (25, 47), (15, 46), (12, 42), (14, 37), (11, 33), (13, 27)],
     [(14, 43), (25, 45), (30, 41), (36, 41), (44, 45), (51, 41), (50, 49), (47, 57), (44, 57), (41, 51), (36, 46), (30, 46), (26, 50), (23, 54), (19, 54), (15, 50)], [(13, 43), (25, 45), (30, 41), (36, 41), (44, 45), (51, 41), (50, 48), (46, 54), (42, 51), (36, 45), (30, 45), (25, 51), (18, 52), (13, 47)],
     [(12, 41), (25, 45), (30, 41), (36, 41), (44, 45), (51, 41), (51, 46), (47, 51), (42, 49), (36, 44), (30, 44), (26, 49), (16, 50), (12, 45)], [(12, 41), (25, 45), (30, 41), (36, 41), (44, 45), (52, 39), (52, 45), (46, 49), (40, 47), (35, 43), (29, 44), (26, 48), (14, 48), (11, 44)])
# ---- the gate stone
hang([(-1, 57), (4, 56), (8, 56), (13, 57), (22, 58), (25, 61), (25, 69), (20, 73), (14, 74), (9, 77), (3, 76), (-1, 74)],
     [(-1, 62), (25, 64), (25, 71), (21, 78), (17, 82), (14, 79), (11, 80), (7, 88), (3, 85), (-1, 81)], [(-1, 62), (25, 64), (25, 71), (21, 76), (16, 79), (12, 78), (8, 84), (2, 82), (-1, 79)], [(-1, 62), (25, 64), (25, 70), (21, 74), (16, 77), (12, 76), (8, 80), (3, 79), (-1, 77)])
# ---- the quiet stone
hang([(39, 62), (45, 60), (53, 60), (58, 63), (59, 69), (55, 74), (47, 75), (42, 73), (39, 69)],
     [(39, 65), (59, 65), (58, 74), (54, 80), (50, 85), (46, 81), (41, 74)], [(39, 65), (59, 65), (58, 73), (53, 78), (48, 80), (43, 76), (39, 71)], [(39, 65), (59, 65), (59, 71), (53, 77), (45, 77), (39, 70)])
# ---- the pier stone
hang([(57, 26), (61, 23), (66, 21), (73, 21), (73, 38), (66, 38), (60, 36), (56, 33)],
     [(56, 29), (73, 29), (73, 45), (69, 50), (66, 46), (61, 41), (56, 35)], [(56, 29), (73, 29), (73, 43), (69, 47), (64, 43), (58, 38)], [(56, 29), (73, 29), (73, 41), (67, 43), (61, 40), (56, 34)])
# ---- and the ones only the lightning goes to
hang([(7, 10), (11, 10), (13, 13), (12, 17), (7, 17), (5, 14)], [(5, 13), (13, 13), (13, 18), (10, 27), (8, 27), (5, 18)], [(5, 13), (13, 13), (13, 17), (9, 23), (5, 17)])
hang([(54, 6), (59, 6), (61, 9), (60, 12), (54, 12)], [(53, 9), (61, 9), (60, 14), (58, 19), (56, 19), (53, 13)], [(53, 9), (61, 9), (61, 13), (57, 17), (53, 13)])
hang([(2, 35), (6, 35), (8, 38), (7, 41), (2, 41)], [(1, 38), (8, 38), (7, 43), (5, 50), (3, 50), (1, 43)], [(1, 38), (8, 38), (8, 42), (4, 47), (1, 42)])
hang([(60, 54), (64, 54), (67, 57), (66, 60), (60, 60)], [(59, 57), (67, 57), (66, 62), (64, 69), (62, 69), (59, 61)], [(59, 57), (67, 57), (67, 61), (63, 65), (59, 61)])
# ---- higher ground: lightning likes that better still
up = [(11, Canvas(W, H, '.').area('#', (11, 26), (20, 20), (33, 20), (34, 23), (31, 26), (23, 26), (17, 28), (13, 29))), (12, Canvas(W, H, '.').area('#', (12, 25), (20, 20), (32, 20), (32, 22), (29, 24), (21, 24), (15, 26)))]
# ---- the road.  It goes where the first strike went: down to the right, back all the way to the left, and down again
r = lambda w, *p: d.run('_', w, *p, on='.')
r(5, (36, -3), (36, 25)); r(4, (36, 24), (40, 28), (45, 32), (45, 34), (38, 36), (28, 38), (18, 40), (17, 42), (20, 45), (20, 50))
r(5, (20, 56), (20, 58)); r(4, (20, 58), (17, 62), (11, 65), (-3, 65)); r(3, (12, 65), (27, 65))
s = lambda w, *p: d.run('=', w, *p, on='.')                                                               # what people have trodden since: to the pier, the bells, the coach and the flock
s(3, (46, 31), (75, 31)); s(5, (70, 30), (75, 30)); s(3, (16, 38), (16, 34), (18, 31), (30, 31)); s(3, (38, 65), (43, 65), (47, 68)); s(2, (7, 66), (7, 72), (5, 73))
# ---- pines where there's shelter; gold grass where there's current; on the quiet stone neither one nor the other's as it was
G = lambda k, *p: d.area(k, *p, on='.')
G('#', (22, -1), (31, -1), (30, 3), (26, 5), (25, 9), (22, 5)); G('#', (40, -1), (47, -1), (46, 6), (43, 9), (41, 6)); G('#', (13, 25), (20, 21), (33, 21), (32, 23), (28, 24), (20, 24), (14, 27)); G('#', (43, 23), (50, 26), (49, 29), (45, 28)); G('#', (47, 37), (52, 38), (51, 46), (48, 46), (47, 42)); G('#', (11, 42), (15, 42), (17, 47), (12, 47))
G('#', (-1, 56), (8, 56), (8, 59), (4, 60), (-1, 62)); G('#', (-1, 71), (3, 71), (3, 77), (-1, 77)); G('#', (14, 71), (22, 70), (19, 74), (14, 75)); G('#', (42, 60), (53, 59), (59, 62), (60, 70), (57, 73), (55, 70), (55, 65), (51, 63), (44, 63))
G('e', (19, 33), (36, 33), (38, 31), (41, 33), (37, 35), (27, 37), (19, 38)); G('e', (24, 41), (34, 39), (42, 37), (45, 39), (44, 43), (40, 44), (34, 42), (25, 44)); G('e', (39, 10), (44, 9), (42, 15), (39, 15)); G('e', (26, 8), (31, 6), (32, 9), (30, 14)); G('e', (58, 34), (73, 33), (73, 37), (66, 37))
G('e', (62, 23), (66, 21), (73, 21), (73, 26), (66, 28), (62, 27)); G('e', (3, 60), (10, 58), (13, 60), (10, 63), (3, 63)); G('e', (13, 68), (25, 68), (23, 71), (13, 71)); G('e', (22, 59), (26, 61), (25, 63), (21, 62))
G('"', (46, 70), (54, 69), (56, 73), (53, 75), (46, 75)); G('f', (45, 63), (49, 63), (49, 65), (45, 65)); G('f', (53, 66), (55, 66), (55, 68), (53, 68))
COVER = d.text().replace(":*", "'*")
KEY = dict(e='tg_gold', f=[4939, 4941, 5639])
h = Hung(W, H, 60, rock('chalk'), "0-83| 0", COVER, KEY, wood=['nt_dpine_sh'], water=('auto', 'Still water', 'rejuvenation'), roads=[('street', 'pale'), ('auto', 'Gravel Spring', 'pf')], steps='chalk', ease=False)
WAIVE = {(0, 0)}
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; h.iron = []; h.ht[:] = 0
for n, m in under: h.ht[m] = np.maximum(h.ht[m], n)
for n, m in up: h.ht[m & (h.ht > 9)] = n
h.settle()
def span(x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): h.iron += [(0, x, y, 0), (1, x, y, K.P1('lm_grate')), (2, x, y, 0)]
def live(name, xs, ys): h.iron += [(1, x, y, K.P1(name)) for x in xs for y in ys]
span(34, 38, 15, 23); span(18, 21, 46, 58); span(47, 58, 30, 32); span(24, 40, 63, 67)
live('lm_strip_v_on', (34, 38), range(15, 24)); live('lm_strip_v_on', (18, 21), range(46, 59)); live('lm_strip_h_on', range(24, 33), (63, 67)); live('lm_strip_h', range(33, 41), (63, 67))                      # the rail that feeds the Lattice.  The last of it's been dead five winters
h.iron += [(2, x, y, K.P1('lm_railing_m')) for x in (*range(27, 39),) for y in (62, 68)] + [(2, x, y, K.P1('lm_railing_m')) for x in range(50, 56) for y in (29, 33)]
for x, y in ((31, 4), (40, 7), (28, 9), (33, 25), (39, 30), (42, 23), (46, 36), (40, 37), (24, 41), (15, 33), (17, 21), (59, 26), (65, 25), (60, 32), (68, 32), (13, 57), (5, 59), (12, 67), (20, 67), (3, 66), (8, 11), (56, 7), (3, 35), (62, 54)): h.put('lm_pylon', x, y)                          # a rod for every bend, and one on every stone nobody can reach
h.put('lm_pylon_off', 51, 65); h.put('lm_mast', 69, 22); h.put('lm_mast', 26, 21)
for n, x, y in (('pf_signpost', 32, 3), ('pf_signpost', 64, 28), ('pf_signpost', 8, 63), ('pf_roadstone', 32, 39), ('cs_pool_a', 36, 38),
                ('lm_monitors', 31, 12), ('lm_rack', 30, 13), ('wr_tripod', 33, 10), ('lm_cables', 33, 13), ('lm_gen', 24, 33), ('lm_gearbox', 26, 34), ('lm_cables', 27, 34),
                ('fw_smoke_a', 36, 28), ('wr_ember0', 34, 32), ('wr_ember1', 36, 33),
                ('hb_shed', 9, 57), ('hb_washline', 16, 58) if 0 else ('hb_washline', 7, 61), ('hb_crates4', 14, 60) if 0 else ('hb_boxes', 11, 59), ('hb_barrel2', 8, 58), ('hb_rope', 12, 61),
                ('lm_shelter', 2, 69), ('lm_clock', 9, 69), ('lm_bench', 9, 73), ('mn_dummy', 22, 64) if 0 else ('mn_dummy', 14, 60),
                ('pf_p_web', 53, 71), ('pf_wlamp', 39, 24), ('pf_wlamp', 16, 38), ('pf_wlamp', 22, 58), ('cv_nest', 46, 50), ('cv_nest', 47, 50), ('cv_nest', 28, 45), ('cv_nest', 68, 42), ('cv_nest', 18, 76)): h.put(n, x, y)
for x, y in ((32, 31), (36, 31), (34, 33)): h.tree('x_pine_char', x, y)
for x, y in ((41, 12), (24, 11), (42, 7), (42, 3), (24, 6), (13, 31), (47, 39), (49, 41), (44, 40), (45, 26), (60, 24), (58, 28), (71, 34), (11, 73), (22, 61), (17, 71), (43, 70), (45, 72)): h.tree('nt_dpine_sh', x, y)
n = len(h.raws); adrift(h, 'lm_airship', 61, 14); adrift(h, 'lm_airship', 9, 50); h.iron += h.raws[n:]; del h.raws[n:]
L = h.life
L('EMOLGA', 30, 27, 'flies', [(30, 24), (24, 23), (18, 26), (24, 28), (31, 30)], why='gliding from pine to pine along the terrace, over the bells'); L('EMOLGA', 37, 34, 'grazes', why="its tree's one of the three that were hit, and it hasn't moved out")
L('ZEBSTRIKA', 42, 40, face='left', why='mother of the two, watching the road'); L('BLITZLE', 43, 39, 'grazes', why='eating the gold grass for the tingle'); L('BLITZLE', 43, 42, 'grazes', why='the other one')
L('VOLTORB', 45, 42, face='up', why='has seen what people do when they find a ball on the ground, and is waiting'); L('ELECTABUZZ', 26, 35, face='up', why='drinking out of the generator')
L('PLUSLE', 29, 64, face='down', why='has one of the two live rails'); L('MINUN', 31, 66, face='up', why='has the other')
L('MAREEP', 46, 67, 'sleeps', why="the flock comes to the one stone that doesn't hum"); L('MAREEP', 48, 70, 'sleeps', why='the flock'); L('MAREEP', 53, 67 - 2, 'sleeps', why='the flock, by itself as usual'); L('FLAAFFY', 47, 69 - 4, 'sleeps', why='half grown, asleep in the flowers')
L('JOLTIK', 49, 73, 'grazes', why='newly hatched; the web is the first thing it has seen'); L('JOLTIK', 48, 72, 'grazes', why='the other one')
L('KILOWATTREL', 67, 28, face='left', why='nests by the mast, and likes the gusts off the pier'); L('WATTREL', 63, 40, 'flies', [(60, 42), (62, 46), (68, 45), (70, 41)], why='flying lessons, on the side with nothing under it')
L('MAGNEMITE', 58, 6, 'flies', [(60, 9), (57, 12), (54, 9), (56, 5)], why="goes round and round the rod"); L('MAGNEMITE', 5, 34, 'flies', [(8, 37), (4, 40), (1, 37)], why='goes round and round a different rod')
L('ALTARIA', 14, 52, 'flies', [(8, 46), (10, 34), (14, 20), (10, 34)], why='you take it for a cloud'); L('PIKACHU', 6, 71, face='right', why='waiting for the coach with the conductor')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
