"""The Thunder Run (553): the hole in the hall floor, at Thistledown Manor.
What it is: the thunder.  You roll cannonballs down a wooden trough under the stalls, and the whole house shakes, and the ladies scream.  It goes along, and drops, and back, and drops, and along again.  The drops are the good bits.
The big thing: the run, across the whole cellar three times, with the balls on it.
Who's here: a Phantump at the top, pushing them off, one for the lightning and two for the king.  Nobody's told it the play's closed.  Another at the first drop, leaning, to hurry it.  A Skwovet in the sand at the bottom who's supposed to
stop them.  A Mawile who carries them back up.  A Hoothoot with a book, doing the counting.
Small places: the heap at the top; the flats that weren't good enough, stacked; the sand box.
What made it: stage carpenters, in the earth under the house.  0, 1 and 2, a step for every drop.
Art to ask for: a wooden trough with a cannonball in it, along and down, 1 by 1 (this is raft decking and a sluice)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Thunder Run"
MOVED = {(7, 9): (5, 7), (21, 9): (12, 17), (7, 15): (25, 16)}                   # the best ball's in the heap, with the others; the candy behind the flats; the ice stone in the sand, where something rolled in after the thunder
W, H = 34, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
box = lambda x0, y0, x1, y1: M((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
top = box(4, 5, 27, 8); mid = box(6, 9, 29, 12); low_ = box(6, 13, 27, 18); way = box(16, 18, 18, 22)
floor = top | mid | low_ | way
d = C()
h = Dyed(W, H, 57, rock('brown'), "0-25| 4", d.text(), {}, roads=[], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
low = np.zeros((H, W), int); low[mid] = 1; low[top] = 2
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 4)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
h.flight(20, 12, 2, 1, 'brown'); h.flight(11, 8, 2, 1, 'brown')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the run: along, drop, back, drop, along
T('cv_raftS_m', *[(x, 6) for x in range(8, 26)]); P(('df_sluice', 26, 7))
T('cv_raftS_m', *[(x, 10) for x in range(9, 27)]); P(('df_sluice', 8, 11))
T('cv_raftS_m', *[(x, 14) for x in range(8, 23)])
# ---- the balls: a heap, and three on their way
T('L_rock0', (4, 5), (5, 5), (4, 6), (4, 7)); T('L_rock1', (5, 6), (4, 8)); T('L_rock0', (17, 6), (14, 10), (19, 14))
# ---- the sand box
h.road(('patch', 'E_floorpatch_'), box(23, 13, 27, 17)); T('wr_sandbags', (23, 13), (24, 13), (25, 13), (26, 13), (27, 13), (27, 15), (27, 17)); T('L_rock0', (25, 15), (26, 16)); T('L_rock1', (26, 15))
# ---- the rest of the weather
P(('mn_flats', 9, 16), ('mn_flats', 10, 17), ('mn_books', 23, 8), ('cv_lamp_on', 15, 16), ('cv_lamp_on', 28, 9), ('cv_lamp_on', 9, 4)); T('hb_rope', (14, 18), (29, 12), (20, 5)); T('hb_keg', (6, 17), (6, 18)); T('cv_tools', (22, 18)); T('wr_sacks', (6, 9))
L = h.life
L('PHANTUMP', 7, 6, face='right', why='pushing them off.  One for the lightning, two for the king', turns=False)
L('PHANTUMP', 27, 6, face='left', why='leaning, to hurry it', turns=False)
L('SKWOVET', 24, 15, face='left', why="is supposed to stop them")
L('MAWILE', 20, 16, 'walks', [(6, 13), (18, 13)], face='left', why='carries them back up')
L('HOOTHOOT', 22, 9, face='down', why='has the book, and does the counting')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
