"""Twice a Day (536): the hole on the rise by the birdwatcher's hide, on the Grey Saltings.
What it is: the only dry shelf on the marsh.  Twice a day the tide comes in underneath and everybody who can't stand each other has to get up on it and wait.
The big thing: who's on it.  They're all up there now, in a row, not speaking; and below them there's a great big floor with nobody on it at all.  The tide went out an hour ago.  Nobody's going to be the first to go.
Who's here, left to right: two Squawkabilly, a green and a blue, with somebody put in between them.  The somebody, who's a Buneary.  A Crabrawler, who'll fight anyone, after.  A Skwovet with provisions, and it isn't offering.
A Fidough who thinks this is lovely.  A Hoothoot, asleep, and on somebody's foot.
Small places: the weed in a line along the foot of the step, which is how far it came; the boat, that floats in here twice a day and sits down again; the channel it all goes out by.
What made it: the tide, working at the soft half and leaving the hard.  0 the floor, 2 the shelf."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Twice a Day"
MOVED = {(18, 6): (7, 18), (23, 8): (22, 5), (19, 11): (24, 12)}                 # the best ball went out with the tide and got as far as the corner; the candy's the Skwovet's; the herb's in the weed
W, H = 30, 26; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
shelf = M((6, 5), (20, 5), (20, 4), (25, 4), (25, 9), (23, 10), (6, 10))
flat = M((3, 10), (26, 9), (27, 12), (27, 16), (23, 18), (17, 18), (17, 23), (14, 23), (14, 19), (6, 19), (3, 17))
slot = M((-3, 12), (6, 12), (6, 17), (-3, 17))
floor = shelf | flat | slot
d = C()
d.area('~', (-3, 13), (3, 13), (3, 14), (6, 14), (6, 15), (10, 15), (10, 17), (5, 17), (5, 16), (-3, 16)); d.area('~', (19, 14), (20, 14), (20, 13), (23, 13), (23, 15), (22, 15), (22, 16), (19, 16))
d.area('_', (4, 11), (25, 11), (26, 13), (25, 16), (18, 17), (17, 21), (14, 21), (14, 18), (11, 17), (10, 14), (4, 13), on='.')
h = Dyed(W, H, 57, rock('chalk'), "0-25| 4", d.text(), {}, water=('auto', 'Sea Cave', 'pf'), roads=[], steps='chalk', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
low = np.zeros((H, W), int); low[shelf] = 2; low[9, shelf[9]] = 1; h.wet &= low == 0
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, 4)); h.ht[16:] = np.minimum(h.ht[16:], 3); h.settle(); h.ridges = True; h.rocky = ~floor | (low > 0); h.wild[:] = False
h.flight(20, 8, 2, 2, 'chalk'); h.road(('patch', 'cs_wet_'), d.g == '_')
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 2), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces and not h.wet[y, x]: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- how far it came
T('cs_wrack0', (5, 11), (9, 11), (15, 12), (20, 11)); T('cs_wrack1', (6, 12), (12, 11), (18, 11), (25, 12)); T('cs_wrack2', (7, 11), (13, 12), (16, 11)); T('cs_wrack3', (10, 12), (19, 12), (24, 11)); T('cs_shell0', (8, 13)); T('cs_shell1', (17, 15)); T('cs_kelp0', (22, 12))
# ---- what it left
P(('hb_boat3', 11, 14), ('hb_post1', 25, 14)); T('hb_rope', (23, 16)); T('cs_wrock0', (2, 14)); T('cs_wrock1', (20, 15)); T('nt_rocks_s1', (5, 18), (25, 16)); T('hb_keg', (9, 18))
L = h.life
L('SQUAWKABILLY', 7, 7, face='left', why="the green one.  Isn't looking at the blue one", turns=False); L('BUNEARY', 9, 7, face='down', why='was asked to sit between them', turns=False); L('SQUAWKABILLY_1', 11, 7, face='right', why="the blue one.  Isn't looking at the green one", turns=False)
L('CRABRAWLER', 13, 7, face='down', why="will fight anyone here.  After", turns=False); L('FIDOUGH', 15, 7, face='down', why='thinks this is lovely'); L('HOOTHOOT', 17, 6, 'sleeps', face='down', why="asleep, and on somebody's foot")
L('SKWOVET', 19, 7, face='left', why="brought provisions.  Isn't offering")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
