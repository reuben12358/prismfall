"""The Feather Bed (539): the hole beside the big stone in the heather, on Thistledown Lea.
What it is: nobody's mown the Lea for sixty years, and every summer it goes to down.  It blows along the ground till it finds a hole.  This is the hole.
The big thing: the bed.  It starts at the door as a bit of fluff, and by the back wall it's over your waist, and it's warm, and there's no wind.  Nobody who's sat down in it has ever got up the same day.
Who's here: sleepers.  A Sentret, flat out.  Two Bidoof, back to back.  A Doduo with one head asleep and the other one furious.  A Spearow that came in to complain about the noise and there wasn't any.  A Sunkern, near the door, that's
only going to shut its eyes.
Small places: the hollow where somebody's just got up, still warm; the bag somebody put down for a minute.
What made it: a stream, once; you can see where it cut.  0 the way in, 1 the bed.
Art to ask for: a ground brush of thistledown with a soft edge (this is the snow brush), and a drift of it deep enough to sleep in, 2 by 2."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Feather Bed"
MOVED = {(8, 21): (8, 10), (14, 18): (29, 15), (19, 17): (17, 9)}                # the best ball at the far end, where you have to wade; the candy under the Doduo's good wing; the sand in the hollow where somebody's been lying
W, H = 38, 34; P1 = K.P1; C = lambda: Canvas(W, H, '.'); M = lambda *p: C().area('#', *p)
den = M((6, 9), (12, 9), (12, 7), (25, 7), (25, 10), (32, 10), (32, 19), (24, 19), (21, 22), (21, 31), (18, 31), (18, 23), (15, 21), (9, 21), (9, 16), (6, 16))
floor = den
d = C()
down = M((6, 9), (12, 9), (12, 7), (25, 7), (25, 10), (32, 10), (32, 17), (27, 17), (24, 16), (22, 18), (18, 18), (15, 17), (12, 19), (9, 19), (9, 16), (6, 16))
h = Dyed(W, H, 57, rock('brown'), "0-33| 4", d.text(), {}, roads=[], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
grow = lambda m: ND.binary_dilation(m, np.ones((3, 3)))
S1 = M((25, 7), (29, 7), (29, 10), (25, 10)); S2 = M((21, 22), (25, 20), (25, 24), (21, 25))
g1 = grow(floor | S1); g2 = grow(g1 | S2)
h.ht = np.where(floor, 0, 1) + (~floor & ~g1) + (~floor & ~g1 & ~g2); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
dark = ND.binary_erosion(~floor & ~g1 & ~g2, np.ones((3, 3)), border_value=1)
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(dark):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late; h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]; T = lambda n, *at: h.tile(n, *at)
# ---- the down: the whole back of the den, heaped where the draught drops it
hollow = M((17, 8), (19, 8), (19, 9), (20, 9), (20, 11), (19, 11), (19, 12), (16, 12), (16, 9), (17, 9))
for y, x in np.argwhere(down & floor & ~hollow): T('tg_straw', (int(x), int(y)))
T('fw_drift0', (14, 8), (15, 9), (22, 8), (24, 9), (8, 12), (28, 12), (11, 14), (20, 16), (25, 14), (16, 15)); T('fw_drift1', (13, 9), (23, 9), (21, 7), (9, 13), (29, 13), (12, 15), (21, 17), (17, 16)); T('fw_drift2', (15, 7), (24, 8), (7, 13), (27, 13), (10, 17), (19, 17), (15, 16))
# ---- what's blown as far as the door
T('fw_drift0', (19, 23), (16, 20), (23, 18), (14, 19)); T('fw_drift1', (18, 26), (21, 20), (28, 18), (19, 20))
T('nt_rocks_s1', (26, 18), (11, 20)); T('nt_rocks_s2', (29, 18)); T('wr_sacks', (30, 18))
L = h.life
L('SENTRET', 12, 11, 'sleeps', face='right', why="flat out.  Came in on Tuesday"); L('BIDOOF', 24, 12, 'sleeps', face='left', why='asleep with its back to the other one'); L('BIDOOF', 25, 12, 'sleeps', face='right', why='asleep with its back to the first')
L('DODUO', 29, 14, 'stands', face='left', why="one head's asleep.  The other one's furious", turns=False); L('SPEAROW', 20, 13, 'sleeps', face='down', why="came in to complain about the noise, and there wasn't any")
L('SUNKERN', 18, 21, 'sleeps', face='down', why="only going to shut its eyes")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
