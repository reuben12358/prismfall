"""Second Sitting (695): the hole under the west pavilion on the Hart's Run.
What it is: the Court has its lunch up there on hunting days, and the floor of the pavilion's only boards.  A good deal goes down between them.  Down here they lay it all out again, properly, and sit down to it.
The big thing: one long white table, with the silver on it, and everybody the Court came out to hunt round it, minding their manners.
Who's here: the Sawsbuck at the head, who's been shot at nine times and says grace.  A Lurantis down one side, a Toedscool and a Capsakid who keep being told not to start.  An Audino waiting on them.  The Kricketune, who was asked
to play something quiet.  And an Applin asleep on somebody's plate, and nobody's liked to say.
Small places: the heap by the back wall, under the widest gap, of what hasn't been sorted yet; the chairs, no two lots the same; one place laid and nobody in it.
What made it: rabbits, and then a good many hooves.  0 all of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Second Sitting"
MOVED = {(6, 7): (25, 7), (14, 8): (5, 13), (9, 10): (26, 16)}                   # the candy in the heap; the ether by the head of the table, for afterwards; the herb in the corner, fallen off a hat
W, H = 34, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
hall = M((5, 9), (8, 7), (17, 7), (18, 5), (28, 5), (29, 8), (29, 16), (27, 18), (19, 18), (19, 23), (16, 23), (16, 18), (7, 18), (4, 15), (4, 11))
floor = hall
d = C(); d.area('_', (16, 17), (19, 17), (19, 23), (16, 23))
h = Dyed(W, H, 57, rock('chalk'), "0-25| 4", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((15, 4), (18, 4), (18, 7), (15, 7)) | M((19, 18), (28, 18), (26, 20), (19, 20)); S2 = M((5, 18), (15, 18), (15, 22), (8, 22))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- a carpet, that came down in one piece the year the boards went
for x in range(6, 27):
    for y in range(10, 16):
        k = ('n' if y == 10 else 's' if y == 15 else '') + ('w' if x == 6 else 'e' if x == 26 else '')
        if k: T('mn_rugB_' + k, (x, y))
        else: h.raws.append((0, x, y, P1('mn_rugB_c')))
# ---- the table: eighteen squares of somebody's best linen
for x in range(8, 25):
    for y, r in ((11, 'n'), (12, ''), (13, 's')): T('mn_dt_' + ((r + ('w' if x == 8 else 'e' if x == 24 else '')) or 'c'), (x, y))
T('mn_dt_plate', (9, 11), (11, 11), (14, 11), (17, 11), (20, 11), (23, 11), (10, 13), (12, 13), (15, 13), (18, 13), (21, 13), (23, 13)); T('mn_dt_cand', (11, 12), (21, 12)); P(('mn_candelabra', 16, 11))
# ---- chairs, from wherever they could be got
T('mn_dch_down', (9, 10), (14, 10)); T('mn_chairR_down', (20, 10)); T('mn_chair_down', (23, 10)); T('mn_dch_up', (12, 14), (15, 14)); T('mn_dch_up', (21, 14), (23, 14)); P(('pf_logbench', 17, 14)); T('mn_chairR_left', (25, 12))
# ---- what hasn't been sorted yet
P(('hb_boxes', 20, 5), ('mn_mirror', 22, 5), ('mn_coat', 27, 5)); T('mn_hatboxes', (23, 6), (22, 7)); T('mn_trunk', (24, 5)); T('mn_gramophone', (26, 6)); T('mn_umbrella', (19, 7)); T('mn_trunk_open', (25, 5))
T('nt_fern1', (5, 16), (28, 9), (8, 8), (28, 15)); T('nt_rocks_s1', (8, 17), (5, 10)); P(('nt_pebbles', 27, 14))
L = h.life
L('SAWSBUCK', 7, 12, face='right', why='at the head.  Has been shot at nine times, and says grace', turns=False)
L('LURANTIS', 11, 10, face='down', why='is the only one who knows which fork', turns=False); L('TOEDSCOOL', 17, 10, face='down', why='has been told not to start', turns=False); L('CAPSAKID', 10, 14, face='up', why='has started', turns=False)
L('AUDINO', 13, 16, 'walks', [(24, 16)], face='right', why='waiting on them.  Wanted to')
L('KRICKETUNE', 12, 8, face='down', why='was asked for something quiet', turns=False)
L('APPLIN', 18, 12, 'flies', [(18, 12)], face='down', why="asleep on the table where the fruit goes.  Nobody's liked to say", turns=False)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
