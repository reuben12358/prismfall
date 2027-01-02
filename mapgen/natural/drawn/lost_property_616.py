"""Lost Property (616), off the Brass Dunes.
What it is: where the fittings went.  Everything brass that's gone missing off the train in the dune is down here, in a row, polished.
What made it: the big Sandaconda, and the dune.  It digs at one end and the dune comes in at the other, as fast, so the den's one long slant the way the dunes lie, and it has to keep moving house up it.  Every time it
moved it dug a new place in the wall for the row, so the wall's all bays.
Since: the row.  The oldest things are at the far end, going under the sand; the newest are by the door and you can see your face in them.
Who's here: the Sandaconda, lying across the middle with the lot in sight both ways.  A Silicobra that's brought something for the row: it's a stone.  Nobody has told it.  A Baltoy at the gramophone, waiting for it to go first.
A Trapinch under where the sand comes in, with its mouth open.
Where things are: the scale in the row, between the clock and the bell, counted as brass.  The candy by the door.  The seed at the buried end, behind the heap.
0 the floor, 1 the sand that's come in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Lost Property"
MOVED = {(5, 12): (14, 26), (9, 10): (10, 14), (20, 9): (25, 9), (14, 11): (15, 15)}
W, H = 30, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.')
# ---- the den: one slant, south-west to north-east, a bay in the wall for each time it's moved house, and the way in from under the dune's foot
floor = C().area('#', (4, 20), (7, 20), (7, 17), (9, 17), (9, 14), (13, 14), (13, 11), (14, 11), (14, 9), (18, 9), (18, 6), (22, 6), (22, 5), (26, 5), (26, 10), (24, 10), (24, 13), (21, 13), (21, 16), (19, 16), (19, 19), (17, 19), (17, 31),
                 (14, 31), (14, 25), (10, 25), (10, 26), (6, 26), (6, 24), (4, 24))
d = C()
# ---- loose sand on the floor at the top end
d.area('_', (15, 10), (18, 9), (18, 7), (22, 6), (26, 6), (26, 10), (24, 10), (24, 13), (21, 13), (19, 14), (17, 12))
h = Dyed(W, H, 57, rock('sand'), "0-33| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'cs_wet_')], steps='sand', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
h.ht[:] = 4; h.ht[floor] = 0
# ---- what's come in at the top corner: it's over the floor already
drift = C().area('#', (22, 5), (26, 5), (26, 8), (24, 8), (24, 7), (22, 7))
h.ht[drift & floor] = 1
h.settle(); h.ridges = True; h.rocky = ~floor | drift; h.wet &= h.ht == 0
far = ND.distance_transform_cdt(~floor, 'chessboard')
for y, x in np.argwhere(far > 2): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, (far[y, x] - 3) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); S = rock('sand')
cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(S['big'])]; heap = lambda *at: [h.tile(S['heap'][k], (x, y)) for x, y, k in at]
# ---- the row, newest first: both points levers; the gramophone out of the dining car and a pressure gauge; the station clock, the bell and a candlestick; the guard's lamps; and the big light out of the saloon, which is going under
T('cv_lever_l', (4, 20)); T('cv_lever_r', (5, 20)); T('mn_gramophone', (7, 17)); T('wr_dial', (8, 17)); P(('mn_clock', 9, 13), ('pf_bellpost', 11, 12), ('mn_candelabra', 12, 13), ('hb_lamp2', 13, 10), ('cv_lamp_off', 15, 8), ('cv_lamp_off', 16, 8), ('mn_chandelier', 18, 6))
T('hb_glint0', (5, 21), (8, 18)); T('hb_glint1', (4, 21), (10, 15)); T('hb_glint2', (12, 15))
# ---- and one that isn't brass
T('nt_rocks_s0', (6, 20))
# ---- the dune, coming in
cone((21, 8), (22, 11)); heap((24, 9, 0), (20, 10, 1), (23, 12, 0), (19, 9, 1), (18, 11, 0)); T('wr_ripple0', (20, 12), (18, 13)); T('wr_ripple1', (22, 10))
L = h.life
L('SILICOBRA', 6, 22, 'stands', face='up', turns=False, why="has brought something for the row.  It's a stone.  Nobody has told it")
L('BALTOY', 7, 19, 'stands', face='up', why='at the gramophone, waiting for it to go first')
L('TRAPINCH', 23, 7, 'stands', face='up', turns=False, why='under where the sand comes in, with its mouth open')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
