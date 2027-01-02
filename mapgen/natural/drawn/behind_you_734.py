"""Behind You (734): the mouth in the bank beside the round tower, at Antumbra Threshold.
What it is: the same rule as upstairs.  You don't look back.  Nobody here's looked round in their life.
What's happened since: a Misdreavus moved in.  There's nothing a Misdreavus likes better than to see somebody jump.  It's been trying for nine years, and every year it gets hold of something bigger.
The big thing: you walk in and there are two rows of Pokemon, all facing you, as good as gold; and up behind them in the dark there's a black dragon the size of a shed, three dead trees, a skull, and a ghost, waving.
They know very well.  They can hear it.  What they want is for you to tell them what it's like.
Who's here: the rows.  Misdreavus.  A Banette who does the faces, a Trevenant who was asked because of its arms, and two Pumpkaboo who only came for the candles.
0 all of it.
Where things are: two of them are round the back with the show, where you've got to be able to look; the other's at the feet of the front row, who know there's something there and can't think who put it down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Behind You"
W, H = 34, 26; P1 = K.P1
MOVED = {(8, 9): (7, 10), (24, 10): (18, 18), (14, 8): (21, 5)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (5, 8), (8, 7), (9, 4), (16, 4), (17, 3), (24, 3), (26, 5), (30, 6), (31, 9), (31, 13), (28, 15), (27, 18), (24, 20), (19, 20), (19, 23), (16, 23), (16, 20), (10, 20), (8, 17), (4, 16), (3, 14))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (3, 9), (8, 7), (9, 4), (25, 3), (31, 7), (31, 12), (26, 12), (22, 11), (12, 11), (8, 12), (3, 13), on='.')                                 # what's behind them
d.area('=', (11, 13), (25, 13), (25, 16), (23, 19), (19, 19), (19, 23), (16, 23), (16, 19), (12, 19), (11, 17), on='.')                                   # the city's paving, as far as it came
h = Sketch(W, H, 57, rock('basalt'), "0-25| 0", d.text(), {}, roads=[('patch', 'wf_n'), ('street', 'pale')], steps='basalt', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- everything it could think of
P(('dragon_black', 15, 4), ('mn_statue', 13, 6), ('mn_statue', 20, 6), ('mn_candelabra', 14, 9), ('mn_candelabra', 20, 9), ('mn_bust', 8, 7), ('mn_bust', 26, 6), ('fw_skull', 24, 8)); h.tree('nt_deadtree', 9, 6); h.tree('nt_deadtree', 22, 6); h.tree('nt_deadtree', 27, 9)
T('tg_violet', (3, 11), (4, 11), (5, 11), (3, 10), (4, 10), (5, 10), (5, 9), (6, 9), (4, 12), (30, 9), (30, 10), (30, 11), (30, 12), (29, 11), (29, 12), (28, 12), (24, 4), (25, 4), (24, 3), (23, 3)); T('mn_trunk_open', (11, 10)); T('mn_trunk', (25, 10))
# ---- and this side of it
P(('pf_wlamp', 10, 15), ('pf_wlamp', 25, 15), ('L_stal', 5, 13), ('x_boulder_basalt', 27, 13)); T('L_rubble0', (9, 17), (26, 14), (6, 15)); T('L_rubble1', (8, 14), (24, 18), (29, 13)); T('L_rock0', (7, 16), (26, 17))
turn = dict(face='down', turns=False)
L('MISDREAVUS', 17, 10, 'flies', [(12, 10), (22, 9)], face='down', why="doing everything it knows, up and down, right behind them"); L('BANETTE', 19, 10, face='down', why="does the faces.  This is the good one")
L('TREVENANT', 23, 10, face='left', why="was asked because of its arms.  Has got them right up"); L('PUMPKABOO', 12, 9, face='right', why="only came for the candles"); L('PUMPKABOO', 7, 9, face='right', why="the same")
L('SPOINK', 13, 13, why="can't stop bouncing, and it isn't the bouncing that's the trouble", **turn); L('SAWSBUCK', 15, 13, why="can see something in your eyes.  Is trying to work out what shape it is", **turn); L('MEOWSTIC', 17, 13, why="knows exactly what it is, and when, and isn't telling the others", **turn); L('SHIINOTIC', 19, 13, why="has gone very bright", **turn); L('EXEGGCUTE', 21, 13, why="six of them, and not one'll be the first", **turn)
L('FLOETTE', 14, 15, why="is asking you.  With her eyebrows", **turn); L('DUSTOX', 16, 15, why="wants to know if it's a big one", **turn); L('RIBOMBEE', 20, 15, why="has its hands over its ears.  It thinks that's the same thing", **turn)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
