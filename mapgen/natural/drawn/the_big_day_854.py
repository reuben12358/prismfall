"""The Big Day (854): the hole in the face of the step, a few yards along from the Thornguard, on the Gloamwood Verge.
What it is: where the wood gets married.  The roots come down either side and meet over your head, like the inside of a church, and somebody noticed.
What made it: the trees along the bank, feeling their way down off the top of the step.
What's happened since: a carpet, an arch, benches.  You've walked in on one.
The big thing: the aisle, and it goes straight from the door to the two of them, and everybody's turned round to look at you.
Who's here: a Lilligant and a Granbull.  The Togekiss, who does the words.  Friends of hers on the left, friends of his on the right.  The cake, who's an Alcremie and takes it very seriously, and a Slurpuff who hasn't
taken its eyes off the cake.  A Grimmsnarl in the back row in floods of tears.  And round the corner, with a present, a Mimikyu nobody asked.
0 all of it.
Where things are: the candy's round the back of the table with the presents; the revive's the Mimikyu's present; the seed's what they'll throw."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Big Day"
W, H = 30, 30; P1 = K.P1
MOVED = {(18, 6): (26, 14), (5, 11): (5, 17), (9, 9): (18, 23), (9, 11): (15, 10)}
WAIVE = {(9, 10)}                                                                                # where it used to hop back to; the square above its new place is open
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p)
d = Canvas(W, H, '#')
nave = A((9, 7), (13, 6), (19, 6), (21, 8), (21, 12), (27, 12), (28, 14), (28, 19), (25, 21), (21, 21), (20, 24), (17, 25), (17, 27), (14, 27), (14, 25), (10, 24), (9, 20), (4, 19), (3, 17), (3, 15), (6, 14), (9, 15))
roots = S(3, (3, 7), (8, 9), (11, 10)) | S(3, (4, 23), (9, 19), (11, 18)) | S(3, (27, 7), (22, 9), (20, 10)) | S(2, (27, 24), (23, 21), (20, 19)) | S(2, (10, 2), (11, 6)) | S(2, (21, 2), (20, 7))
d.g[nave] = '.'; floor = nave & ~roots; d.g[roots] = '#'
class Roots(Dyed):
    """a root's one long thing: it lies over the lines of the wall and isn't cut by them (Teasel's, from the Live Root)"""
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
h = Roots(W, H, 57, rock('slate'), "0-29| 0", d.text(), {}, steps='slate', shade='n', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
h.roots = [(roots, 'brown')]; h.bare = floor | roots
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[20:] = 2; n[roots] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the carpet, door to arch
h.raws += [(1, 14 + i, y, P1('lm_carpet_' + ('n' if y == 11 else 's' if y == 24 else '') + ('w', '' if y in (11, 24) else 'c', 'e')[i])) for y in range(11, 25) for i in range(3)]
# ---- the arch, and what's in flower round it
P(('arch_rose', 14, 6), ('nt_azalea2', 12, 8), ('nt_azalea1', 17, 8), ('mn_palm_big', 11, 6), ('mn_palm_big', 18, 6)); T('mn_orchid', (13, 10), (17, 10), (13, 24), (17, 24))
T('tg_pink', (13, 13), (17, 13), (13, 16), (17, 16), (13, 19), (17, 19), (13, 22), (17, 22))
# ---- benches, hers and his
P(*[('pf_logbench', x, y) for x, y in ((11, 15), (11, 17), (11, 20), (11, 22), (18, 12), (18, 14), (18, 17), (18, 21))])
# ---- the table: a white cloth, the cake on a dish, presents
for x, k in ((24, 'w'), (25, ''), (26, ''), (27, 'e')): T('mn_dt_n' + k, (x, 15)); T('mn_dt_s' + k, (x, 17)); T('mn_dt_' + (k or 'c'), (x, 16))
T('mn_dt_plate', (27, 15), (27, 16)); T('mn_dt_cand', (24, 15)); T('mn_trunk', (27, 14)); T('hb_keg', (22, 13)); T('mn_hatboxes', (24, 13), (25, 13))
P(('hb_boxes', 26, 12), ('hb_cask', 23, 18), ('gl_lamp', 22, 18), ('gl_lamp', 12, 24 - 1)); T('wr_sacks', (18, 24))
# ---- the corner round the back of the root, where nobody'd look
T('nt_fern1', (4, 15), (8, 16), (20, 23), (11, 24), (27, 19), (10, 8)); T('cv_fung0', (3, 16), (26, 20)); T('cv_shelf', (6, 15)); T('S_rubble0', (7, 18), (22, 20)); T('S_rubble1', (4, 18), (25, 19)); T('tg_violet', (24, 20), (25, 20), (24, 19), (7, 15), (8, 15), (7, 14))
# ---- and everybody
L('LILLIGANT', 14, 12, face='up', why="her.  She's had the petals done"); L('GRANBULL', 16, 12, face='up', why="him.  He's the gentlest thing in the wood, and he's shaking like a leaf")
L('COMFEY', 15, 6, 'flies', [(15, 6)], face='down', why="the flowers on the top of the arch.  It's very proud to have been asked")
L('CLEFABLE', 11, 15, 'flies', [(11, 15)], face='right', why="hers.  Has brought a handkerchief and is going to need it"); L('FLOETTE', 12, 17, 'flies', [(12, 17)], face='right', why="hers.  Helped with the petals")
L('WIGGLYTUFF', 11, 20, 'flies', [(11, 20)], face='right', why="hers.  Was going to sing, and has been asked not to until after the cake")
L('AZUMARILL', 19, 12, 'flies', [(19, 12)], face='left', why="his.  They were pups and bubbles together on the river"); L('SNUBBULL', 18, 14, 'flies', [(18, 14)], face='left', why="his.  His little sister, who's been told to sit still")
L('GRIMMSNARL', 18, 21, 'flies', [(18, 21)], face='left', why="the back row, in floods of tears.  Says it's the candle")
L('ALCREMIE', 25, 15, 'flies', [(25, 15)], face='down', why="the cake.  It takes this very seriously, and hasn't moved since noon"); L('SLURPUFF', 23, 16, face='right', turns=False, why="hasn't taken its eyes off the cake, and hasn't noticed there's a wedding")
L('RIBOMBEE', 15, 14, 'flies', [(15, 14), (14, 18), (16, 22), (15, 17)], why="up and down the aisle, dropping petals, whether it's time to or not")
L('MIMIKYU', 6, 17, face='right', why="wasn't asked.  It's brought a present all the same, and it can see quite well from here")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
