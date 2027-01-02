"""The Healing Lodge (531), Fernveil.
WHOSE          Audino's.  Nobody in the village has got thumbs.
THIS MORNING   Made six beds.
WHAT SHE'D RATHER YOU DIDN'T SEE   She's only ever been in a Pokemon Center the once, and she was asleep.
THE SHAPE      A soft place in the stump that's been scratched out wider, by whoever had claws.
THE THING      It's a Pokemon Center, as far as she remembers it.  There's a counter, which is two logs, and she stands in the gap, because nobody told her what it's for.  There's the machine: six nests in a tray, and a light that
               comes on.  The light's a Volbeat.  And a clock off somebody's wrist.
WHO ELSE       Two patients.  Neither of them's very ill."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 22, 16; P1 = K.P1; M = lambda *p: Canvas(W, H, '.').area('#', *p)
WAIVE = ((10, 5),)                                                                         # Audino: she used to be shut in behind a counter you talked across.  You can walk up to her now
floor = M((4, 5), (8, 5), (8, 4), (17, 4), (17, 5), (20, 7), (20, 10), (18, 12), (13, 12), (12, 13), (12, 15), (10, 15), (10, 13), (5, 13), (3, 11), (3, 7))
d = Canvas(W, H, '.')
h = Dyed(W, H, 59, rock('brown'), "0-15| 2", d.text(), {}, roads=[], steps='brown', shade='e', hedge='dry', ground=P1('fl_oak'), ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.rocky = ~floor; h.wild[:] = False
def late(L, was=h.late):
    """past the last line of the wall it's dark"""
    for y, x in np.argwhere(ND.binary_erosion(~floor & (far > 1), np.ones((3, 3)), border_value=1)):
        if (int(x), int(y)) not in h.pieces: L[:, y, x] = P1('L_m3a'), 0, 505
    was(L)
h.late = late
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def nest(x, y):
    """one bed: it's as wide as you are, and a bit over, either side"""
    for j, r in enumerate(((7909, 7910, 7911), (7917, 7918, 7919))): [T(t, (x - 1 + i, y + j)) for i, t in enumerate(r)]
    h.raws.extend([(2, x, y, 505), (2, x, y + 1, 505)])
def leaves(x, y): T(5443, (x, y)); T(5445, (x + 1, y)); T(5459, (x, y + 1)); T(5461, (x + 1, y + 1))
# ================================ THE COUNTER, with her in the gap
P(('nt_log', 8, 6), ('nt_log', 11, 6)); h.raws.append((2, 11, 3, P1('wr_dial'))); T('hb_keg', (8, 4), (9, 4)); T('cv_shelf', (12, 4))
# ================================ THE MACHINE
nest(14, 7); nest(16, 7); nest(18, 7); nest(14, 9); nest(16, 9); nest(18, 9)
# ================================ where you leave your things, and who minds them
T('mn_trunk_open', (15, 5))
# ================================ his class
T(5147, (4, 8), (6, 8), (5, 9)); T('cv_shelf', (3, 7)); P(('nt_stump', 6, 4))
# ================================ the ward: leaves, and two who like it here
leaves(4, 11); leaves(7, 10)
T(453, (13, 11)); T(461, (9, 12)); T(462, (4, 10)); T('nt_fern1', (17, 11), (3, 9)); T(454, (13, 4)); T('cv_fung0', (19, 9))
# ================================ who's here
L('VOLBEAT', 16, 6, 'flies', [(16, 6), (18, 8), (16, 10), (14, 8)], face='down', why="is the light on the machine.  Goes round when it's working.  It's always working")
L('KANGASKHAN', 16, 4, 'flies', [(16, 4)], face='left', why="minds the chest.  Looks in it every so often, in case")
L('SKWOVET', 5, 11, 'sleeps', face='left', why="it's the berries.  It's always the berries")
L('CATERPIE', 7, 11, face='right', why="isn't ill.  It's raining, and it's Thursday")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
