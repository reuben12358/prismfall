"""The Spoiled Letters (626), in the fallen joint by the pool in the Ossuary.
What it is: the masons' tip.  Every slab they cut a letter wrong on went down a chute into here, with a cross chalked on it, and the letters have got up.
What made it: masons, hollowing a bone, square, because it was to be a store.  Then a chute through the back wall when the store turned into a tip.
Since: nothing's come down the chute for six hundred years.  What's here is what they spoiled, in a spill under the chute; the blanks they never got to, stacked square against the east wall; and the bench.
Who's here: four Unown over the spill in a row, trying to be a word.  They were each cut wrong, and it isn't one.  A fifth by itself near the door, over the one slab with no cross: it was right, and somebody threw it out with
the rest, and it has never been able to find out why.  And the masons' Golett, that walks to the chute for the next one and walks back without it.
Where things are: the ball's in the spill, behind the biggest of it.  The ether's on the bench side, where a mason would put one down.  The herb's by the one that was right.
0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Spoiled Letters"
MOVED = {(6, 6): (12, 14), (7, 11): (9, 17), (22, 13): (24, 19)}
W, H = 38, 30; P1 = K.P1; C = lambda: Canvas(W, H, '.')
box = lambda x0, y0, x1, y1: C().area('#', (x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
# ---- the store: square, with a buttress left in two corners; the bench's alcove off the west side; and the way in
floor = box(11, 9, 27, 20) & ~box(11, 9, 12, 10) & ~box(26, 9, 27, 9) & ~box(11, 19, 13, 20) | box(7, 13, 10, 17) | box(18, 21, 20, 26)
d = C()
# ---- their floor, and no floor where the spill's broken it
d.area('_', (11, 9), (28, 9), (28, 21), (11, 21)); d.area('_', (7, 13), (11, 13), (11, 18), (7, 18)); d.area('_', (18, 21), (21, 21), (21, 27), (18, 27))
d.area('.', (16, 9), (24, 9), (25, 12), (24, 15), (21, 16), (17, 15.4), (15, 13), (15, 11))
h = Dyed(W, H, 57, rock('bone'), "0-29| 4", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'warm')], steps='bone', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
h.ht[:] = 4; h.ht[floor] = 0
h.settle(); h.ridges = True; h.rocky = ~floor; h.wet &= h.ht == 0
for _, m in h.roads: m &= floor
far = ND.distance_transform_cdt(~floor, 'chessboard')
for y, x in np.argwhere(far > 2): h.raws += [(0, int(x), int(y), P1('E_m%d%s' % (min(3, (far[y, x] - 3) // 2), 'ab'[int((x * 5 + y * 3) % 7 < 2)]))), (1, int(x), int(y), 0), (2, int(x), int(y), themes.SEAL)]
# ---- the chute, high in the back wall
h.mouth(19, 6); h.mouth(20, 6); h.knock = [(19, 6), (20, 6)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at); G = rock('slate')
cone = lambda *at: [h.tile(t, (x + i % 2, y + i // 2)) for x, y in at for i, t in enumerate(G['big'])]; heap = lambda *at: [h.tile(G['heap'][k], (x, y)) for x, y, k in at]
# ---- the spill: thick under the chute, and thrown further to the east, the way a right-handed man tips a barrow
cone((19, 9), (17, 10), (21, 11), (23, 10)); heap((16, 12, 0), (19, 12, 1), (24, 13, 0), (22, 14, 1), (18, 14, 0), (15, 10, 1))
P(('mn_sheet_tall', 21, 8), ('mn_sheet_sofa', 16, 13), ('mn_sheet_table', 19, 13), ('mn_sheet_sofa', 23, 15)); T('nr_wall_w', (24, 11)); T('nr_wall_e', (25, 11))
# ---- a cross on every one
T('cv_chalkx', (18, 13), (21, 15), (25, 15), (22, 9), (25, 12))
# ---- the blanks, squared and stacked, that nobody got to
P(('mn_sheet_sofa', 26, 16), ('mn_sheet_sofa', 26, 17), ('mn_sheet_sofa', 26, 18))
# ---- the bench: one on it half done, the tools, and a candle
P(('mn_sheet_table', 7, 14)); T('cv_tools', (8, 13)); T('mn_wax', (9, 13)); T('mn_dust0', (9, 15), (10, 14)); T('mn_dust1', (8, 16))
# ---- and the one with no cross
P(('mn_sheet_sofa', 22, 19))
L = h.life
L('UNOWN', 15, 16, 'flies', path=[(15, 17)], face='down', why='first in the row.  Was cut with a stroke too many')
L('UNOWN', 17, 17, 'flies', path=[(17, 16)], face='down', why='second.  Upside down, but nobody has said so')
L('UNOWN', 19, 16, 'flies', path=[(19, 17)], face='down', why='third.  The chisel slipped')
L('UNOWN', 21, 17, 'flies', path=[(21, 16)], face='down', why="fourth, and with the other three it still isn't a word")
L('UNOWN', 23, 18, 'flies', path=[(22, 18)], face='down', why='was right.  Somebody threw it out with the rest, and it has never been able to find out why')
L('GOLETT', 13, 11, 'walks', path=[(13, 18)], face='down', why="the masons' labourer.  Walks to the chute for the next one and walks back without it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
