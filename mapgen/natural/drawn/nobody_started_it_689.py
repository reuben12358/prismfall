"""Nobody Started It (689): under the snowy rock arch in the long white grass, in the Hoarwood.
What it is: a snowball fight.  It's been going on since the first winter anybody can remember, and both sides will tell you who began it.
What made it: there's a hole in the roof, and the snow comes in by it, clean, as much as you like, and nobody ever has to go outside.
The big thing: two forts.  The Cubchoo's is the one on the left, square, and low, because they get tired.  The Sandshrew's is on the right, and it's got a corner and a back way, because they dig.
What's happened since: a Bouffalant came in out of the wind and lay down between them.  Both sides have been using him for cover.  He hasn't noticed.
Who's here: four Cubchoo and four Sandshrew.  The Bouffalant.  A Snom, who keeps being thrown, and keeps going round to be thrown again.  Some Exeggcute who sat down by the Cubchoo's heap and have been picked up twice.  And somebody's
mother, by the door, who's been saying dinner for some time.
0 all of it.
Where things are: the candy's in the back of the Sandshrew's fort; the ether's in the Cubchoo's; the seed's out in the middle, by the Bouffalant, where nobody's had the nerve to fetch it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Nobody Started It"
W, H = 30, 26; P1 = K.P1
MOVED = {(23, 6): (26, 8), (6, 10): (4, 11), (20, 9): (17, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
room = A((3, 9), (9, 9), (9, 7), (12, 7), (12, 5), (18, 5), (18, 7), (28, 6), (28, 11), (27, 13), (28, 15), (28, 18), (24, 20), (17, 20), (17, 23), (14, 23), (14, 20), (10, 20), (3, 19), (2, 15), (2, 12))
west = S(2, (6, 11), (9, 11)) | S(2, (9, 11), (9, 17)) | S(2, (6, 17), (9, 17)); east = S(2, (21, 9), (21, 13)) | S(2, (21, 13), (23.5, 15)) | S(2, (23.5, 15), (26, 15)) | S(2, (21, 9), (23, 9))
d.g[room] = '.'; forts = west | east; floor = room & ~forts; d.g[forts] = '#'
d.area('_', (12, 11), (14, 9), (18, 9), (18, 11), (20, 12), (20, 15), (17, 16), (17, 18), (13, 18), (13, 15), (11, 14), on='.')
class Forts(Dyed):
    """a snow wall lies on the floor by itself and isn't cut by the lines of the cave's (Teasel's, from the Live Root)"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); keep = self.ht, self.bad
        for m, kind in self.roots:
            p = np.pad(m, 4, mode='edge'); self.ht = np.minimum(ND.distance_transform_cdt(p, 'chessboard')[4:-4, 4:-4], 1); F = rock(kind)['rock']
            for y, x in np.argwhere(m): L[1, y, x] = 0; L[0, y, x] = F['c']
            for (x, y), k in self.roles().items():
                if not m[y, x]: continue
                L[1, y, x] = F[k]; L[0, y, x] = self.ground[y % 2][x % 2]
        self.ht, self.bad = keep; return R, fl
h = Forts(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('patch', 'wf_s')], steps='slate', shade='s', hedge='snow', ground=10395, ease=False)
h.roots = [(west, 'chalk'), (east, 'chalk')]
far = ND.distance_transform_cdt(np.pad(~room, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 4); n[18:] = 2
h.ht = np.where(room, 0, np.minimum(far, n)); h.ht[forts] = 1; h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 22, P1('st_slate%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life; B0, B1 = rock('chalk')['heap']
# ---- where it comes in
h.mouth(14, 4); h.mouth(15, 4); h.knock = [(14, 4), (15, 4)]; P(('hb_salt2', 14, 5), ('hb_salt1', 12, 6), ('hb_salt0', 16, 6))
# ---- what each side's got ready
T(B0, (7, 12), (7, 15), (22, 12), (27, 9)); T(B1, (7, 14), (22, 11), (27, 10), (6, 15))
P(('wr_ban_ise', 7, 9), ('wr_ban_ash', 23, 6))
# ---- and what's landed
T('fw_drift0', (12, 11), (18, 13), (13, 17), (19, 17)); T('fw_drift1', (14, 15), (17, 8), (11, 14), (22, 18)); T('fw_drift2', (19, 10), (12, 19), (16, 17), (26, 18)); T(B0, (18, 16)); T('fw_tracks1', (13, 13), (16, 11), (11, 16), (19, 15), (15, 21)); T('cr_clear_c', (28, 7), (11, 8)); P(('cr_clear_e', 27, 16), ('x_pine_snow', 25, 17))
L('CUBCHOO', 7, 13, face='right', why="the captain.  Hasn't thrown one all day; it points"); L('CUBCHOO', 5, 14, face='right', why="makes them.  It makes them properly, and it's four behind")
L('CUBCHOO', 3, 14, 'sleeps', face='left', why="wounded"); L('CUBCHOO', 11, 12, face='right', why="has gone over the top, and wishes it hadn't")
L('EXEGGCUTE', 5, 12, face='down', why="sat down by the heap for a rest.  They've been picked up twice, and put back, and nobody's said sorry")
L('SANDSHREW_1', 23, 11, face='left', why="their captain.  Started it, if you ask the Cubchoo"); L('SANDSHREW_1', 24, 12, face='left', why="passes them up"); L('SANDSHREW_1', 25, 9, face='right', why="says it's the lookout.  It's looking at its lunch")
L('SANDSHREW_1', 19, 12, face='left', why="has got as far as the Bouffalant, and is going to wait there till it's dark")
L('BOUFFALANT', 15, 13, 'sleeps', face='down', why="came in out of the wind.  Both sides are using him for cover.  He's got snow on one side of his face and snow on the other, and he hasn't noticed")
L('SNOM', 22, 10, 'flies', [(8, 13), (8, 19), (19, 19), (27, 17)], why="keeps being thrown.  Lands, goes all the way round, and gets in the queue to be thrown again")
L('BEARTIC', 17, 19, face='left', why="somebody's mother.  She's said dinner twice, and she isn't going to say it again")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
