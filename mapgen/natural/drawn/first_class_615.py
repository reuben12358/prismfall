"""First Class (615): the door at the east end of the stop in the Static Tunnels, where the paving ends.
What it is: the waiting room for the people the line was built for.  They came once, on the day it opened.  Everything in it's the best there was: a fountain, couches, lamps off a boulevard, and windows, because a
first-class waiting room has windows.  There's a sky painted in them.  It's always just after sunset.  They put a red carpet down from the door.  It's the one room down here the sand's never got into, because it's the one with a door that shuts.
The big thing: the fountain, still running, in a cave under a desert, for nobody.
Who's here: the queue's outside on the platform, and stays there, because of who's on the door.  Inside: one that came in with the balloons on opening day and is the only one still up; one asleep beside a couch,
who wouldn't dream of getting on it; and one who's got past, and is drinking out of the fountain with both hands.
1 the floor; rock three lines up all round, as square as they could cut it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "First Class"
MOVED = {(22, 7): (22, 14), (19, 10): (20, 14), (13, 9): (15, 8)}                                     # the sweets by the tea things, where they were put out; the scale down the side of a couch; the magnet round the back of the fountain, where you have to go and look
W, H = 30, 26
d = Canvas(W, H, '#'); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
box('_', 7, 8, 22, 16); box('_', 14, 17, 16, 21); d.g[22, 15] = '_'
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
h = Dyed(W, H, 57, rock('brown'), "0-25| 1", COVER, {}, roads=[('street', 'iron')], steps='slate', shade='n', hedge='dry', ground=G4, ease=False)
ground = h.c != '#'; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('E_m%d%s' % (min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
P = lambda *t: [h.put(*q) for q in t]
# ---- the red carpet, from the door to the fountain
for x, y, k in ((14, 14, 'nw'), (15, 14, 'n'), (16, 14, 'ne'), (14, 15, 'w'), (15, 15, 'c'), (16, 15, 'e'), (14, 16, 'w'), (15, 16, 'c2'), (16, 16, 'e'), (14, 17, 'w'), (15, 17, 'c'), (16, 17, 'e'), (14, 18, 'w'), (15, 18, 'c'), (16, 18, 'e'),
                (14, 19, 'w'), (15, 19, 'c2'), (16, 19, 'e'), (14, 20, 'sw'), (15, 20, 's'), (16, 20, 'se')): h.raws.append((1, x, y, K.P1('mn_rugR_' + k)))
# ---- what a first-class waiting room has
P(('lm_fountain', 12, 9), ('lm_couch', 11, 14), ('lm_couch', 18, 14), ('lm_couch', 8, 12), ('lm_couch', 20, 12), ('lm_planter3', 8, 8), ('lm_planter3', 19, 8), ('lm_topiary', 7, 8), ('lm_topiary', 22, 8),
  ('gl_lamp', 13, 15), ('gl_lamp', 17, 15), ('lm_chand', 9, 9), ('lm_chand', 19, 9))
h.tile('mn_tea', (22, 13)); h.raws += [(2, x, y, t) for x in (9, 11, 18, 20) for y, t in zip((6, 7), [int(r[0]) for r in K.STAMPS['lm_window']['layers'][2]])]
L = h.life
L('GOLETT', 18, 16, face='left', why="on the door.  Everybody out on the platform's second class, and nobody's ever told him different, so they queue out there and he stands in here")
L('DRIFLOON', 21, 11, 'flies', [(21, 11)], face='left', why="there were balloons the day it opened.  This is the only one still up: it's tied itself to the arm of the couch by its own string, to be like the others")
L('FLAAFFY', 10, 14, 'sleeps', face='right', why="asleep on the floor up against the couch.  Wouldn't dream of getting on it")
L('PAWMO', 11, 11, face='right', why="got past him.  Drinking out of the fountain with both hands, with one eye on the door")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
