"""This Year's Ring (657): the door cut in the side of the big trunk, in the Petrified Ashwood.
What it is: the middle of a tree.  It was four hundred years old when the breath came down and turned it to stone, and you can see every one of them on the floor.
What's happened since: it seemed a shame to stop.  So every spring somebody comes in and cuts it one more, round the outside of the last, and that's why the cave's the size it is.
The big thing: the rings, from wall to wall.  And everybody stood on the one they were born in.
Who's here: a Coalossal, two from the middle, who remembers it being a tree.  A Magcargo and a Turtonator, further out.  A Camerupt, who's stood nearly at the edge with the young ones, and her own son, who's stood two rings further in than she is,
and who's been told to stop looking at her.  A Sudowoodo on the very middle, who wasn't born then, he just feels he belongs.  A Heatmor and a Golett, cutting this year's.  And a Sizzlipede, stood right up against the wall where they're working,
very straight.  It's his.
0 all of it.
Where things are: the candy's in the last barrow; the elixir's by the Coalossal; the stone was in the wood, about two hundred years in, and nobody'll say how."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "This Year's Ring"
W, H = 30, 34; P1 = K.P1
MOVED = {(20, 6): (26, 20), (18, 10): (10, 16), (13, 13): (18, 20)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
disc = lambda x0, x1, y0, y1, c: A((x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c))
# ---- every ring by hand, out from the middle.  It grew more to the south
RINGS = [disc(3, 26, 4, 27, 7), disc(5, 24, 6, 25, 6), disc(7, 22, 8, 23, 5), disc(9, 21, 9, 21, 4), disc(11, 19, 11, 19, 3), disc(13, 16, 13, 16, 0)]
new = A((20, 4), (24, 6), (27, 10), (28, 14), (28, 20), (26, 23), (24, 24), (24, 8)) | A((14, 3), (22, 3), (24, 8), (16, 8))                                         # as far as they've got with this one
room = RINGS[0] | new | A((14, 24), (17, 24), (17, 31), (14, 31))
d.g[room] = '.'; floor = d.g == '.'
class Grained(Sketch):
    """a floor that's the end of a log: one ring inside another, light and dark, each with its own edge"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        for i, m in enumerate(RINGS):
            q = shapes(m); mine, under = ('E_floorpatch_', 'S_floorpatch_')[i % 2], ('S_floorpatch_', 'E_floorpatch_')[i % 2]
            for y, x in np.argwhere(m):
                if i: L[0, y, x] = P1(under + '47')
                L[1, y, x] = P1(mine + '%02d' % q[y, x])
        super().late(L)
h = Grained(W, H, 57, rock('brown'), "0-33| 0", d.text(), {}, steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- this year's: what they're cutting it with, and what comes off
B = rock('brown')
T(B['heap'][0], (25, 9), (25, 23), (19, 3)); T(B['heap'][1], (22, 4), (27, 19), (26, 10)); T('cv_cart', (25, 21), (26, 22)); T('cv_tools', (27, 12), (21, 3)); T('hb_rope', (26, 18)); T('E_rubble0', (26, 14), (24, 7), (20, 4), (25, 22)); T('E_rubble1', (27, 17), (17, 3), (26, 12), (23, 24)); T('E_rock0', (25, 7)); T('E_rock1', (16, 4), (24, 22))
P(('cv_lamp_on', 4, 8), ('cv_lamp_on', 3, 19), ('cv_lamp_on', 27, 9), ('cv_lamp_on', 12, 26), ('cv_lamp_on', 18, 26), ('cv_lamp_on', 9, 3))
L('SUDOWOODO', 14, 14, face='down', why="in the very middle.  Wasn't born then.  Just feels he belongs")
L('COALOSSAL', 12, 17, face='down', why="remembers it being a tree"); L('MAGCARGO', 19, 12, face='left', why="three hundred and something.  Had to ask its mother")
L('TURTONATOR', 8, 13, face='right', why="knows to the day")
L('CAMERUPT', 11, 25, face='right', why="says this one"); L('NUMEL', 12, 21, face='down', why="is her son.  Is stood on his own ring, and it's two further in than hers, and he's been told to stop looking at her")
L('DRUDDIGON', 20, 22, face='left', why="has lost his place"); L('SALANDIT', 4, 15, face='right', why="last year's.  Won't stop telling the new one what it's like")
L('HEATMOR', 26, 11, face='up', why="cuts it.  It's all in the tongue"); L('GOLETT', 25, 19, face='down', why="takes it out in the barrow")
L('SIZZLIPEDE', 26, 15, face='left', why="this one's his.  He's stood on it before it's finished, so nobody else can")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
