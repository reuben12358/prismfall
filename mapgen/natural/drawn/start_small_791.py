"""Start Small (791): the mouth at the back of the shore, under the relay, at the bottom of the Darkglass Mine.
What it is: a nursery.  Somebody told a Larvitar that when it's grown up it'll be able to knock a mountain down with one hand.
What's happened since: you've got to start somewhere.  So its mother made it some.
The big thing: six mountains in a row.  The first two came up to your ankle, and they're flat.  The third's up to your knee.  The last's as high as the roof, with snow on it.
Who's here: the Larvitar, on the third, which is going to be a big day.  Its mother, a Tyranitar, who watches, and says oh, well done, and puts them all back up every night when it's asleep.  Its brother, a Pupitar, who rolled into the
fourth last year by accident and got the credit.  A Sableye who's climbed the last one and isn't sure about getting down.  An Excadrill who does the fiddly bits for her, and is proud of the trees.
0 all of it.
Where things are: the candy's for afterwards; the ether's under what used to be the second one; the ice stone's what she used for the snow, and there's one over, round the back of the big one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Start Small"
W, H = 34, 26; P1 = K.P1
MOVED = {(11, 6): (8, 11), (4, 15): (9, 17), (24, 9): (23, 5)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 11), (5, 9), (11, 9), (13, 7), (19, 7), (21, 3), (31, 3), (32, 6), (32, 14), (29, 16), (29, 18), (24, 19), (19, 20), (19, 23), (16, 23), (16, 20), (9, 20), (7, 19), (3, 19), (2, 16))
# ---- the mountains that are still up, smallest first, each by its own outline
PEAKS = [(A((11, 13), (13, 13), (13, 15), (11, 15)), 1), (A((14, 11), (18, 11), (18, 15), (14, 15)), 2), (A((20, 9), (24, 9), (24, 14), (23, 15), (19, 15), (19, 10)), 3), (A((26, 4), (29, 4), (31, 6), (32, 9), (32, 12), (30, 14), (27, 14), (25, 12), (24, 9), (24, 6)), 4)]
hill = np.zeros((H, W), bool)
for m, n in PEAKS: hill |= m
d.g[room] = '.'; floor = room & ~hill; d.g[~floor] = '#'
d.area('_', (3, 13), (9, 12), (12, 15), (20, 16), (28, 15), (30, 15), (27, 18), (18, 19), (18, 23), (17, 23), (17, 19), (10, 18), (4, 17), on='.')
class Nursery(Dyed):
    """each mountain's a thing by itself, in its own stone, and there's snow on the ones that are high enough"""
    def rock(self, L, wet):
        R, fl = super().rock(L, wet); keep = self.ht, self.bad
        for m, n in PEAKS:
            self.ht = np.where(m, np.minimum(ND.distance_transform_cdt(np.pad(m, 1), 'chessboard')[1:-1, 1:-1], n), 0)
            stone = lambda v: rock('chalk' if n > 1 and v >= max(2, n - 1) else 'slate')['rock']
            for y, x in np.argwhere(m): v = int(self.ht[y, x]); L[0, y, x] = stone(v - 1)['c'] if v > 1 else self.ground[y % 2][x % 2]; L[1, y, x] = 0
            for (x, y), k in self.roles().items():
                if m[y, x]: L[1, y, x] = stone(int(self.ht[y, x]))[k]
        self.ht, self.bad = keep; return R, fl
h = Nursery(W, H, 57, rock('rust'), "0-25| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
solid = ~room; far = ND.distance_transform_cdt(np.pad(solid, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(solid, np.minimum(far, 3), 0); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.roads = [(k, m & floor) for k, m in h.roads]
def late(L, was=h.late):
    for y, x in np.argwhere(solid & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
    for y, x in np.argwhere(hill & (L[2] == 0)): L[2, y, x] = 505
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the two it's done
G, C = rock('slate')['heap'], rock('chalk')['heap']
T(G[1], (3, 15), (5, 16), (4, 17), (7, 15)); T(G[0], (4, 15), (8, 16)); T('L_rubble0', (5, 15), (3, 16), (8, 15), (10, 15)); T('L_rubble1', (4, 14), (9, 16), (7, 16), (5, 17))
# ---- the fiddly bits.  She's put trees on
T('cv_fung0', (13, 15), (18, 15), (26, 15), (30, 14), (31, 13)); T('cv_fung1', (14, 15), (19, 15), (24, 15), (29, 14), (25, 13)); T('cv_shelf', (18, 14), (23, 15), (25, 14), (27, 14)); T('gr_tuft1', (15, 15), (28, 15))
# ---- what she makes them out of, and what it has afterwards
P(('hb_boxes', 14, 8), ('hb_barrel2', 13, 7), ('cv_lamp_on', 6, 9), ('cv_lamp_off', 20, 5), ('mn_mat', 7, 10), ('x_boulder_slate', 16, 7), ('L_stal', 3, 10)); T('wr_sacks', (18, 7)); T('cv_tools', (5, 11)); T('hb_keg', (9, 10)); T(C[1], (17, 9)); T('L_rubble0', (22, 6), (10, 18), (27, 17)); T('L_rubble1', (21, 18), (23, 4), (6, 18))
cr('grey', ('t', 3, 13), ('c', 2, 17), ('e', 22, 18), ('c', 12, 19), ('c', 21, 6), ('c', 30, 16))
L('LARVITAR', 10, 14, face='right', turns=False, why="today's the day")
L('TYRANITAR', 6, 12, face='right', why="its mother.  Says oh, well done.  Puts them all back up at night, when it's asleep")
L('PUPITAR', 15, 17, face='up', why="its brother.  Did the fourth last year, by rolling into it.  Has never said it was an accident")
L('SABLEYE', 28, 7, 'flies', [(28, 7)], face='down', why="has climbed the last one.  Hasn't thought about the other half of that")
L('EXCADRILL', 24, 17, face='up', why="does the fiddly bits for her.  The trees were his idea")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
