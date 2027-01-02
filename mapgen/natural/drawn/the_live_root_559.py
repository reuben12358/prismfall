"""The Live Root (559): the hole at the foot of the great tree on the west side of the Rimewood.
What it is: those trees froze from the top down, and they've been at it a long time.  One root of this one hasn't yet.  It's as thick as a cottage, it's green at the end, and it's a bit warmer than your hand.
What made the hole: the roots.  The ground drew back from them when it froze, and the cave's what's left in between.  The dead ones are in the back wall, blue right through.
The big thing: the live one.  It comes out of the right hand wall and lies all the way across, and you have to go round the end of it to see the other side.
Who's here: everybody who can't face the winter, asleep along the side of it you see first, all touching it.  A Cubchoo who came late and can't find a gap.  And round the back, where it's cold, a Bergmite who doesn't see
what all the fuss is about.
0 all of it.
Where things are: the candy's by the sleepers, where somebody was having it; the ether's in a dead end between two frozen ones; the sand's what a Dunsparce kicked out, over by the tip."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Live Root"
W, H = 30, 34; P1 = K.P1
MOVED = {(9, 10): (23, 20), (19, 12): (14, 9), (6, 17): (5, 21)}
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p)
R((4, 11), (8, 11), (8, 9), (14, 9), (14, 8), (25, 8), (27, 10), (27, 21), (25, 23), (21, 23), (21, 25), (17, 25), (17, 31), (14, 31), (14, 26), (9, 26), (9, 24), (4, 24), (2, 21), (2, 15))
# ---- the dead ones, down out of the back wall, one of them as far as the floor and along it
dead = S(4, (10, 1), (10.6, 7), (9, 11)) | S(3, (9, 11), (8, 13)) | S(4, (20, -1), (19, 5), (18, 9)) | S(3, (18, 9), (18, 11)) | S(3, (1, 7), (2, 12), (2, 15))
# ---- and the live one, out of the east wall and right across, with one arm thrown out to the south
live = S(5, (34, 11), (28, 12), (23, 14)) | S(4, (23, 14), (17, 16), (13, 18.4)) | S(3, (13, 18.4), (9, 20), (7, 20)) | S(3, (21, 15), (21.6, 17), (21, 20))
floor = d.g != '#'; d.g[dead | live] = '#'; floor &= ~(dead | live)
# ---- frost, where the live one's warmth doesn't get to
d.area('_', (4, 11), (8, 9), (15, 8), (25, 8), (27, 9), (24, 11), (17, 13), (10, 16.4), (5, 18), (2, 18), on='.')
class Roots(Dyed):
    """a root's one long thing: it lies over the lines of the wall and isn't cut by them"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); keep = self.ht, self.bad
        for m, kind in self.roots:
            p = np.pad(m, 4, mode='edge'); self.ht = np.minimum(ND.distance_transform_cdt(p, 'chessboard')[4:-4, 4:-4], 2); F = rock(kind)['rock']
            for y, x in np.argwhere(m): L[1, y, x] = 0
            for y, x in np.argwhere(self.ht > 1): L[0, y, x] = F['c']
            for (x, y), k in self.roles().items():
                if not m[y, x]: continue
                L[1, y, x] = F[k]; a, b = x + {'e': 1, 'w': -1}.get(k[-1], 0), y + (1 if 's' in k else -1 if 'n' in k else 0)
                if 0 <= a < self.W and 0 <= b < self.H and self.bare[b, a] and self.ht[b, a] == 0: L[0, y, x] = self.ground[y % 2][x % 2]
        self.ht, self.bad = keep; return R, fl
h = Roots(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, roads=[('patch', 'wf_s')], steps='slate', shade='n', hedge='snow', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
h.roots = [(dead, 'ice'), (live, 'brown')]; h.bare = floor | dead | live
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[dead | live] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(*q) for q in t]; T = lambda n, *at: h.tile(n, *at); L = h.life
# ---- the end of it, where it's still growing
P(('nt_fern1', 7, 19), ('nt_sapling', 7, 19), ('nt_fern1', 9, 19)); T('nt_fern1', (6, 22), (9, 22), (11, 23), (5, 19)); T('gr_clover0', (7, 23), (8, 22)); T('gr_clover1', (6, 23), (11, 22)); T('gr_tuft1', (12, 21), (22, 19))

# ---- and round the back, where it's any cave in the Rimewood
T('cr_clear_c', (4, 11), (12, 10), (25, 9)); P(('cr_clear_e', 6, 10), ('S_stal', 26, 8)); T('S_rubble0', (21, 11), (4, 19), (19, 24)); T('S_rubble1', (11, 15), (14, 24), (26, 20)); T('S_rock0', (25, 21), (10, 25)); T('S_rock1', (18, 24), (26, 22))
L('STANTLER', 24, 17, 'sleeps', face='left', why="has the corner, between the root and its arm, where it's warm both sides.  It got here in October")
L('DEERLING_3', 23, 18, 'sleeps', face='right', why="lies up against the Stantler, which hasn't noticed or is too polite")
L('BUNEARY', 18, 18, 'sleeps', face='down', why="ears rolled up over its eyes"); L('BUNEARY', 17, 19, 'sleeps', face='right', why="the same, and has most of the leaves")
L('DEERLING_3', 15, 20, 'sleeps', face='left', why="its mother's the one that isn't here.  It picked the warmest thing it could find")
L('DUNSPARCE', 12, 21, 'sleeps', face='left', why="dug a place for itself under the root, went to sleep half way through, and is half under")
L('CUBCHOO', 14, 23, face='up', why="came late.  There isn't a gap.  It's going to stand there until somebody turns over")
L('BERGMITE', 16, 11, face='left', why="has the cold side all to itself and can't see what the fuss is about")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
