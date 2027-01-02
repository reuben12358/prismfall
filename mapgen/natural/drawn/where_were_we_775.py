"""Where Were We (775): the mouth in the corner by Drill Nine, in the Undersands at Duneholt.
What it is: a tomb for two.  They were friends, and they asked to be put where they could go on talking: sat either end of their own table, with the rug and the lamps and everything as it was at home.
What's happened since: they'd been talking for nine hundred years, and one of them had just got to the point, when Drill Nine came in by the ceiling and went out by the floor.
The big thing: the hole.  Three paces each way and as square as a box, like the one upstairs, and it's gone through the exact middle of everything.  There's a bit of table one side of it and a bit of table the other, and somebody sat at the end of each.
Who's here: a Cofagrigus and a Runerigus, each of them waiting for the other to remember what he was saying.  It's been a month.  A Carbink, who was in the middle of the table doing the candles, and is still exactly where it was, and hasn't
looked down.  A Dugtrio, come to see the hole.  It's square, they notice.  A Golurk, who stood by the door for the pair of them, and was told to go and find out who did it, and has, and doesn't like to say how big it is.
0 all of it.
Where things are: the candy's what was on the table, and it's over by the wall now; the ether's with the one on the right, behind his stones; the charcoal's out of the lamp that used to hang in the middle."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Where Were We"
W, H = 30, 34; P1 = K.P1
MOVED = {(24, 7): (9, 21), (21, 10): (26, 16), (5, 10): (22, 25)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = R(6, 11, 24, 22) | R(12, 9, 18, 10) | R(3, 14, 5, 19) | R(25, 14, 27, 19) | R(14, 23, 16, 30) | A((17, 23), (24, 22), (26, 21), (28, 23), (27, 26), (23, 28), (19, 27), (17, 25))         # the corner it shook down
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (7, 12), (24, 12), (24, 22), (17, 22), (17, 31), (14, 31), (14, 22), (7, 22)); d.area('_', (13, 9), (18, 9), (18, 13), (13, 13))
class Set(Sketch):
    """a room with a rug on its paving"""
    rug = ()
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        for x, y, t in self.rug: L[0, y, x] = L[1, y, x] if L[1, y, x] and not L[0, y, x] else L[0, y, x]; L[0, y, x] = t; L[1, y, x] = 0
        super().late(L)
h = Set(W, H, 57, rock('brown'), "0-33| 0", d.text(), {}, roads=[('street', 'warm')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the rug, and the table on it, and what's gone through the two of them
h.rug = [(x, y, P1('mn_rugR_' + (('n' if y == 13 else 's' if y == 19 else '') + ('w' if x == 9 else 'e' if x == 21 else '') or 'c'))) for y in range(13, 20) for x in range(9, 22)]
at = lambda z, n, *q: h.raws.extend((z, x, y, P1(n)) for x, y in q)
at(1, 'mn_dt_nw', (11, 15)); at(1, 'mn_dt_w', (11, 16)); at(1, 'mn_dt_sw', (11, 17)); at(1, 'mn_dt_n', (12, 15), (13, 15), (17, 15), (18, 15)); at(1, 'mn_dt_c', (12, 16), (13, 16), (17, 16), (18, 16)); at(1, 'mn_dt_s', (12, 17), (13, 17), (17, 17), (18, 17)); at(1, 'mn_dt_ne', (19, 15)); at(1, 'mn_dt_e', (19, 16)); at(1, 'mn_dt_se', (19, 17))
SH = K.STAMPS['shaft_slate']['layers']; h.raws += [(1, 14 + i, 15 + j, int(SH[1][j][i])) for j in range(3) for i in range(3)] + [(2, 14 + i, 15 + j, 0) for j in range(3) for i in range(3)]
at(2, 'mn_dt_plate', (12, 16), (18, 16)); at(2, 'mn_dt_cand', (13, 15)); T('mn_chairR_right', (10, 16)); T('mn_chairR_left', (20, 16))
# ---- his side: gold, jars, more gold.  The other side: stones.  He likes stones
T('mn_plinth', (3, 15), (4, 14), (6, 13)); T('mn_trunk_open', (3, 17)); T('mn_hatboxes', (5, 14), (3, 16)); T('cr_yellow_c', (4, 18), (3, 18), (5, 17)); P(('hb_barrel2', 6, 19),)
P(('pf_roadstone', 25, 13), ('fw_stone', 27, 13), ('pf_roadstone', 24, 11), ('fw_stone', 27, 17), ('mn_sheet_sofa', 25, 19))
P(('fw_brazier', 12, 9), ('fw_brazier', 18, 9), ('mn_bust', 14, 8), ('mn_bust', 16, 8), ('mn_books2', 8, 10), ('mn_console', 20, 11))
# ---- what came down: the lamp, and some of the ceiling
P(('mn_chandelier', 18, 20), ('x_boulder_sandstone', 24, 24)); S = rock('brown')
for i, t in enumerate(S['big']): T(t, (22 + i % 2, 22 + i // 2))
T(S['heap'][0], (22, 27), (26, 23)); T(S['heap'][1], (19, 23)); T('E_rubble0', (13, 18), (18, 18), (12, 20), (18, 25), (8, 17)); T('E_rubble1', (17, 14), (16, 19), (13, 24), (23, 26), (22, 18)); T('E_rock0', (17, 18), (25, 26)); T('E_rock1', (13, 14), (24, 20))
L('COFAGRIGUS', 10, 16, 'flies', [(10, 16)], face='right', turns=False, why="had just got to the point.  Would like it to be known that he had just got to the point")
L('RUNERIGUS', 20, 16, 'flies', [(20, 16)], face='left', turns=False, why="thinks it was about a goat")
L('CARBINK', 15, 15, 'flies', [(15, 15)], face='down', turns=False, why="does the candles.  Was in the middle of the table, and is still exactly where it was, and hasn't looked down")
L('DUGTRIO', 15, 20, face='up', why="have come to see the hole.  Square, they notice")
L('GOLURK', 19, 25, face='left', why="was sent to find out who did it.  Has found out.  Doesn't like to say how big it is")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
