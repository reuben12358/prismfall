"""Best of Three (679): the hole in the trodden ground in the middle hall of the Rootdeep.
What it is: there are two great trees up there, a brown one and a white one, and they both wanted this crack.  Their roots met in the middle nine hundred years ago, and neither's let go.
What made it: the two of them, pushing the rock out of the way to get their elbows down.
The big thing: an arm wrestle, between trees.  A shoulder in each corner of the roof, an elbow on the floor, and the two fists locked over your head.  It moved an inch the year before last, and people still talk about it.
What's happened since: a row of white stones under the fists, one for everywhere they've ever been, and a good deal of money.
Who's here: a Hariyama, who knows a wrestle when he sees one, and has been the referee since before he could grow the beard.  The brown one's friends are all on the left, and the white one's are all on the right.  A Liepard
holds the stakes, and has money on both.  A Shiinotic came over to do the light, and hasn't picked a side.
0 all of it.
Where things are: the candy's in the brown heap and the sunstone's in the white one, because that's what they've bet; the scale's round behind the white tree's arm, where somebody's hiding it from his wife."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Best of Three"
W, H = 38, 34; P1 = K.P1
MOVED = {(5, 17): (7, 24), (20, 19): (33, 9), (10, 16): (31, 25)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
room = A((4, 9), (8, 9), (8, 7), (31, 7), (35, 8), (35, 14), (34, 17), (36, 21), (35, 26), (28, 27), (24, 28), (21, 28), (21, 31), (18, 31), (18, 28), (13, 27), (5, 27), (3, 24), (3, 19), (5, 15), (4, 12))
# ---- the brown one: shoulder, elbow, fist.  Then the white one.  Then the brown one's fingers, over the top of the white one's
brown = S(5, (8, 1), (9, 8), (11, 17)) | S(4, (11, 18), (15, 15), (18, 11)) | S(5, (11, 18), (12, 19)); white = S(5, (31, 1), (30, 8), (28, 17)) | S(4, (28, 18), (24, 15), (21, 11)) | S(5, (28, 18), (27, 19)) | S(4, (20, 9), (22, 11))
grip = S(3, (18, 9), (18, 11)) | S(2, (18, 9), (22, 9)) | S(2, (18, 12), (22, 12))
d.g[room] = '.'; roots = brown | white | grip; floor = room & ~roots; d.g[roots] = '#'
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
h = Roots(W, H, 57, rock('moss'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='moss', shade='e', ground=[[23799, 23800], [23801, 23802]], ease=False)
h.roots = [(brown & ~white, 'brown'), (white, 'bone'), (grip, 'brown')]; h.bare = floor | brown & ~white
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[24:] = 2; n[roots] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 30, P1('st_moss%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- where the fists have been: a stone for every time
T('pf_stepstone1', (16, 17), (18, 17), (20, 17), (22, 17), (23, 17)); T('fw_peg', (19, 16))
# ---- two heaps of stakes
P(('cr_orange_e', 5, 23), ('cr_yellow_e', 8, 22)); T('cr_orange_c', (6, 23), (9, 24)); T('cr_yellow_c', (8, 25)); T('wr_sacks', (6, 25)); T('mn_trunk', (5, 25)); T('nt_rocks_s0', (9, 25))
P(('cr_clear_e', 33, 23), ('cr_clear_t', 30, 22)); T('cr_clear_c', (32, 24), (29, 24)); T('cr_teal_c', (30, 26)); T('hb_keg', (33, 25)); T('mn_trunk', (32, 26)); T('wr_sacks', (29, 25))
# ---- two benches, and what grows
P(('pf_logbench', 8, 22 - 1), ('pf_logbench', 24, 24), ('pf_logbench', 12, 24), ('nt_log', 31, 20)); T('nt_fern1', (4, 11), (13, 11), (15, 9), (25, 10), (33, 15), (35, 19), (4, 19), (16, 27), (22, 28), (23, 8)); T('cv_shelf', (4, 14), (34, 12), (14, 8), (26, 8)); T('cv_fung0', (5, 10), (32, 8), (24, 13)); T('cv_fung1', (14, 12), (35, 18), (17, 26)); T('S_rubble0', (20, 25), (6, 19), (33, 19)); T('S_rubble1', (17, 21), (26, 26), (34, 10))
T('tg_lime', (3, 19), (3, 20), (4, 21), (3, 21), (5, 21), (3, 22), (4, 22), (3, 23), (4, 23), (4, 24), (4, 26), (5, 26), (6, 26), (7, 26), (35, 20), (35, 21), (34, 21), (35, 22), (34, 22), (35, 23), (34, 24), (35, 24), (34, 25), (34, 11), (35, 11), (35, 12), (34, 13), (34, 14))
L('HARIYAMA', 19, 19, face='up', why="the referee.  He hasn't looked away in eleven years, in case it happens")
L('LIEPARD', 20, 22, face='down', why="holds the stakes.  Has money on both, which it says is the only way to be fair")
L('PARASECT', 9, 21, 'flies', [(9, 21)], face='up', why="for the brown one.  It's an oak, and there's nothing like an oak"); L('TOEDSCRUEL', 12, 24, 'flies', [(12, 24)], face='up', why="for the brown one.  Waves both arms whenever it thinks it's moved")
L('BOLDORE', 15, 23, face='up', why="for the brown one.  Has been saying \"any minute now\" since it was a Roggenrola")
L('DRUDDIGON', 25, 24, 'flies', [(25, 24)], face='up', why="for the white one.  Birches are quick.  Everybody forgets that"); L('GRAVELER', 23, 22, face='up', why="for the white one.  Was for the brown one until the year before last")
L('BRAMBLIN', 31, 20, 'flies', [(31, 20)], face='left', why="for the white one, and blew in late, and wants to know what it's missed")
L('SHIINOTIC', 17, 24, face='up', why="came over to do the light.  Hasn't picked a side, and everybody's asked it to")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
