"""The Barrel Organ (519): the hole in the top bank of Hale's orchard, behind the pears.
What it is: where the pickers put the late cider to keep cold.  They cut three broad steps in the chalk and stood the casks on them, big ones at the back, and there's a gut that lets the sea in at one side to chill it.
Since: nobody fetched it.  Every cask's gone down by a different amount, so every one's a different note, and the brass Kricketune found that out.
The big thing: the three rows of casks, like a choir on its steps, and him in front of it.
Who's here: him; a class of Kricketot, two attending and one who's wandered off to hit the biggest one because nobody's ever said not to.  A Hoothoot up on the top step that's given up trying to sleep.
Small places: the gut, with a keg that got away in it; the bench, where the pickers sat down and never got up in time; the far end of the top step, past all the big ones.
0 the floor, 1 2 3 the steps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Barrel Organ"
MOVED = {(19, 12): (16, 13), (15, 7): (10, 5), (4, 15): (22, 17), (21, 11): (8, 17)}     # him, where a conductor stands; the best ball at the far end of the top step; the potion by the door side; the water at the edge of the gut
WAIVE = {(19, 11)}                                                                       # where he used to hop back to; the square above his new place is open
W, H = 30, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
room = M((10, 4), (25, 4), (25, 18), (23, 19), (18, 19), (18, 23), (13, 23), (13, 19), (10, 19))
gut = M((-2, 13), (5, 13), (7, 12), (10, 12), (10, 19), (7, 19), (4, 17), (-2, 17))
floor = room | gut
d = C(); d.area('~', (-3, 13), (5, 13), (7, 12.4), (8, 13), (8, 16), (6, 18), (4, 17), (-3, 17))
h = Dyed(W, H, 57, rock('chalk'), "0-25| 4", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
low = np.zeros((H, W), int); low[:12, 10:25] = 1; low[:10, 10:25] = 2; low[:8, 10:25] = 3
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
S = M((3, 6), (10, 8), (10, 12), (3, 11)); far[S & ~floor] = np.minimum(far[S & ~floor], 2)
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
for y in (11, 9, 7): h.flight(22, y, 2, 1, 'chalk')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(~floor & (far > 3)):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the big ones at the back, the middling, the small
P(*[('hb_barrel', x, 4) for x in (11, 12, 14, 15, 17, 18, 20)]); P(('hb_barrel2', 13, 4), ('hb_barrel2', 16, 4), ('hb_barrel2', 19, 4))
P(*[('hb_cask', x, 7) for x in (11, 12, 13, 15, 16, 17, 19, 20)])
T('hb_keg', *[(x, 10) for x in (11, 12, 14, 15, 17, 18, 20)])
T('hb_keg', (3, 14)); T('hb_rope', (24, 13)); P(('cv_lamp_off', 24, 14)); T('wr_sacks', (23, 18)); P(('pf_logbench', 20, 15), ('pf_signpost', 13, 19))
T('cs_shell0', (9, 14)); T('cs_wrack1', (8, 18)); T('cs_wrock0', (5, 15)); T('cs_wrock1', (2, 16)); T('nt_rocks_s1', (9, 12))
L = h.life
L('KRICKETOT', 14, 16, face='up', why='at a lesson.  Has its arms ready', turns=False); L('KRICKETOT', 16, 16, face='up', why='at a lesson.  Came in early again, and hopes nobody noticed', turns=False)
L('KRICKETOT', 12, 15, face='left', why="at a lesson, looking at the sea instead")
L('KRICKETOT', 21, 8, face='left', why='hitting the one on the end, because nobody has ever said not to')
L('HOOTHOOT', 23, 5, face='down', why="lives here.  Has given up")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
