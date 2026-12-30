"""The Speculum, the mirror city (346).
ONE SENTENCE   Everything here comes in twos except the people.
THE BIG THING  The plan of it.  There's a line down the middle and whatever stands on one side stands on the other: the towers, the halls, the pools, the gardens, the stairs, and a crack of open sky between the two
               halves that you can only get round.  It's Lucent the other way out: dark terraces, hung from white rock.  Laid flat, it has three pairs of wings; the Wing-Watcher has counted.
ONE THING WRONG IN EACH PAIR   The lamps are lit on the west and out on the east.  There is a city in the west pool, and in the east pool there's nothing at all.  The west garden's in flower and the east one's dead.  The
               west side has an observatory and the east has a chalk line where it should be; the east side has a reading room, and the west has the chalk line.  Five glasses stand in the square, and four of them have
               somebody in front.
WHO            Pairs, in step until you get in the way of one.  Some reflections run half a beat behind, and some run years: Mismagius on the east side is still a Misdreavus on the west.
SMALL PLACES   1. the crack, and the panes that look over it   2. the five glasses   3. the two pools   4. the two gardens
0 the sky; 8 the city, 10 the north terrace.  The line is the column x = 22."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 46, 44
class Hung(Sketch):
    """rock with nothing under it (Fern's, from Widdershins Walk): where a stone meets the sky it has one line, however high it is"""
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
            if near[y, x] and self.rocky[y, x]: L[0, y, x], L[1, y, x] = 0, F[k]                       # the sky shows round a corner
        return R, fl
    def late(self, L):
        super().late(L); lo = self.F['rock']['nw']; hi = K.STAMPS['rk_chalk']['layers'][1][0][0]                     # Lucent the other way out: what's built is dark, what it hangs from is white
        for z in (0, 1): m = (L[z] >= lo) & (L[z] < lo + 48) & self.rocky; L[z][m] += hi - lo
        for y, x in np.argwhere(self.sky): L[:, y, x] = 0, 505, 0
        for y, x in np.argwhere(self.rocky & (L[2] == 0)): L[2, y, x] = 505                                         # nobody climbs down
d = Canvas(W, H, "'")
def both(ch, *p, off="'"):
    """the same shape on each side of the line"""
    d.area(ch, *p, off=off) if off else d.area(ch, *p); q = [(45 - x, y) for x, y in p]; d.area(ch, *q, off=off) if off else d.area(ch, *q)
# ---- the white stone it hangs from
both(':', (19, 0), (18, 2), (12, 2), (8, 3), (5, 7), (5, 12), (8, 17), (4, 17), (1, 19), (0, 23), (2, 27), (6, 30), (3, 30), (2, 33), (4, 38), (8, 41), (15, 41), (17, 44), (23, 44), (23, 0), off=None)
# ---- the three pairs of wings, and the body
both('.', (20, 0), (23, 0), (23, 44), (20, 44), (20, 42), (19, 42), (19, 36), (20, 36), off=None)
both('.', (23, 4), (13, 4), (9, 5), (7, 8), (7, 12), (9, 16), (13, 17), (23, 17), off=None)
both('.', (23, 16), (11, 16), (10, 18), (6, 18), (3, 20), (2, 23), (4, 26), (9, 28), (23, 30), off=None)
both('.', (23, 28), (11, 28), (8, 30), (5, 31), (4, 33), (6, 37), (10, 38), (23, 38), off=None)
# ---- the crack between the two halves
d.area(':', (20, 17), (25, 17), (25, 19), (24, 19), (24, 23), (21, 23), (21, 19), (20, 19)); d.area("'", (21, 18), (24, 18), (24, 23), (21, 23))
R = lambda ch, *p: both(ch, *p, off="':")
# ---- the avenue down the line; the two ways round the crack; the square; and the lanes out along the wings
R('_', (20, 0), (23, 0), (23, 15), (20, 15)); R('_', (15, 13), (23, 13), (23, 17), (15, 17)); R('_', (15, 17), (20, 17), (20, 24), (15, 24)); R('_', (15, 23), (23, 23), (23, 29), (15, 29)); R('_', (19, 29), (23, 29), (23, 44), (19, 44))
R('=', (9, 12), (15, 12), (15, 15), (9, 15)); R('=', (5, 24), (15, 24), (15, 26), (5, 26)); R('=', (6, 32), (19, 32), (19, 34), (6, 34))
COVER = d.text().replace(":*", "'*")
KEY = dict(v='tg_violet')
G4 = [[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]]
h = Hung(W, H, 60, rock('night'), "0-43| 0", COVER, KEY, wood=['x_pine_glass'], water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'dusk'), ('street', 'pale')], steps='night', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.rocky |= d.g == ':'; h.ridges = True; top = ~h.sky & ~h.rocky
h.ht[:] = 8; h.ht[:17] = 10; h.ht[43:] = 6
iy, ix = ND.distance_transform_edt(~top, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~top, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(top, h.ht, np.where(h.sky, 0, np.maximum(1, h.ht[iy, ix] - far)))
for y, v in ((15, 9), (16, 9), (17, 8)): h.ht[y] = np.where(h.rocky[y], np.maximum(h.ht[y], v), h.ht[y])        # the rock between the wings holds the terrace up
for y, v in ((37, 7), (38, 7), (39, 7), (40, 7), (41, 7), (42, 7), (43, 6)): h.ht[y] = np.where(h.rocky[y], np.maximum(h.ht[y], v - np.maximum(0, abs(np.arange(W) - 22) - 7)), h.ht[y])        # and the stair down
h.settle()
for x in (16, 26): h.flight(x, 15, 3, 2, 'night')
h.flight(21, 41, 3, 2, 'night')
# ---- the towers and the halls, in pairs
for x in (13, 32): h.house('lb_t6a', x, 11)
for x in (17, 27): h.house('th_af', x, 11)
# ---- and the two that aren't: the observatory, west; the reading room, east
h.house('th_ad', 12, 23); h.house('lb_gate', 30, 31)
F = [4939, 4941, 5639]
def pair(name, x, y, other=None):
    """name on the west side at (x, y), and the same (or other) where the line puts it on the east"""
    h.put(name, x, y); h.put(other or name, 45 - x - K.STAMPS[other or name]['w'], y)
def pairs(t, *cells, u=None):
    for x, y in cells: h.tile(t, (x, y)); h.tile(u or t, (44 - x, y))
def chalk(x0, y0, x1, y1):
    """where a house isn't"""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            c = (0 if x == x0 else 2 if x == x1 else 1) + (0 if y == y0 else 16 if y == y1 else 8)
            if c != 9: h.tile(5280 + c, (x, y))
chalk(30, 21, 33, 23); chalk(11, 29, 18, 31)
# ---- the puddle by the observatory steps, that its name reads right in; and the same puddle, with no steps
def pool(t, x0, y0, x1, y1): h.raws += [(z, x, y, t if z == 1 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
DEEP = K.P1('lm_deep0')
pool(505, 10, 23, 10, 23); pool(DEEP, 34, 23, 34, 23)
# ---- the two pools
pool(505, 6, 19, 9, 21); pool(DEEP, 35, 19, 38, 21)
# ---- the panes, on the brink; there isn't one opposite the third
for x in (21, 23, 25): h.put('hb_banner', x, 12)
h.tile('mn_plinth', (18, 13), (30, 12), (12, 24), (30, 32))                                                  # the plaques.  Things here get named once
# ---- five glasses, set in a curve
for x, y in ((18, 22), (20, 23), (22, 23), (24, 23), (26, 22)): h.put('mn_mirror', x, y)
# ---- the trials board, and whatever's under the sheet
h.put('lm_news', 17, 22); h.put('mn_sheet_tall', 27, 22)
# ---- signs, and the lamps: lit, and out
h.put('pf_signpost', 25, 7); h.put('pf_signpost', 24, 36)
for x, y in ((19, 8), (18, 34), (15, 20)): pair('lm_arclamp', x, y, 'lm_arclamp_off')
# ---- the artisan's glass; the sculptor's block; the busker's harp: and each of them again, with nobody at it
pair('mn_mirror', 13, 12); pair('mn_sheet_tall', 6, 24, 'mn_statue'); pair('mn_harp', 9, 31)
pair('x_pine_glass', 8, 7)
# ---- the gardens
h.tree('nt_tree_pink', 7, 36); h.tree('x_dead_bone', 35, 36)
pairs(F[2], (5, 34), (10, 35), (11, 34), u=6529); pairs(F[0], (6, 34), (12, 35), u=6529)
pairs(h.hedge[1], (9, 34), (13, 34), (14, 34), (15, 35))
L = h.life
# ---- in step
L('MRMIME', 18, 20, face='right', why='showing the other one what to do'); L('MRMIME', 26, 20, face='left', why='showing the other one what to do')
L('MINCCINO', 16, 18, 'walks', [(16, 27), (16, 18)], why='sweeps its side of the city, up and down'); L('MINCCINO', 28, 18, 'walks', [(28, 26), (28, 18)], why='sweeps its side of the city, one square short: there is a house in the way')
L('SWABLU', 5, 14, 'flies', [(3, 17), (9, 17), (5, 14)], why='round the gap between the wings'); L('SWABLU', 39, 14, 'flies', [(35, 17), (41, 17), (39, 14)], why='round the gap between the wings, the other way')
L('BRONZOR', 21, 19, 'flies', [(21, 21), (21, 19)], why='in the crack, going down'); L('BRONZOR', 23, 21, 'flies', [(23, 19), (23, 21)], why='in the crack, coming up; it is the same one, they say')
# ---- running behind
L('MISDREAVUS', 8, 24, face='right', why='Mismagius, on the other side, some years ago')
L('CHERUBI', 11, 35, 'grazes', why='in the garden that is in flower'); L('CHERRIM', 33, 35, face='down', why='in the garden that was')
L('LUNATONE', 9, 13, face='right', why='on the west wing, where it goes down'); L('SOLROCK', 35, 13, face='left', why='on the east wing, where it comes up')
# ---- and not in a pair at all
L('DUCKLETT', 7, 22, face='up', why='looking at the city in the west pool, and wondering how deep it is')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
