"""The Airing Cupboard (659): the hole at the top of the steps on the rock between the two rivers, in the Cinderhorn.
What it is: the lava went by behind here three times, lower every time, and each time it left a shelf.  They've never got cold.
What's happened since: somebody left an egg on one, and it hatched early.  Now everybody in the mountain who's got an egg and something to do leaves it here.
The big thing: three warm shelves of other people's eggs.  New ones go at the bottom; they get moved up as they come on; the ones along the top, next to the lava, are due.
Who's here: a Magcargo, who turns them.  A Centiskorch lying round nine of them, and only four are hers.  A Slugma, asleep up against somebody's, on purpose.  A Numel who's just left hers on the bottom shelf and can't get as far as the
door.  And a Magby who was the first one up this morning, and nobody's yet.
0 the door, 2, 4 and 6 the shelves, and the lava.
Where things are: among the eggs.  You have to look twice."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Airing Cupboard"
W, H = 34, 30; P1 = K.P1
MOVED = {(10, 6): (22, 8), (26, 9): (25, 13), (14, 8): (11, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
lava = A((7, 4), (29, 4), (29, 5), (31, 6), (31, 9), (28, 9), (28, 7), (20, 7), (18, 6), (10, 6), (7, 7))
s3 = A((4, 6), (29, 6), (31, 9), (31, 11), (18, 11), (18, 10), (4, 10)); s2 = A((4, 10), (18, 10), (18, 11), (31, 11), (31, 14), (24, 16), (20, 15), (5, 15)); s1 = A((8, 15), (20, 15), (24, 16), (29, 16), (29, 19), (26, 21), (21, 20), (8, 20)); s0 = A((11, 20), (21, 20), (26, 21), (25, 23), (19, 24), (19, 27), (16, 27), (16, 24), (12, 24))
d.g[s3 | s2 | s1 | s0 | lava] = '.'; floor = d.g == '.'; d.g[lava] = '~'
h = Dyed(W, H, 61, rock('rust'), "0-29| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'E_floorpatch_')], steps='rust', shade='e', hedge='rust', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
base = np.where(s3 | lava, 6, np.where(s2, 4, np.where(s1, 2, 0))); gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, base, np.minimum.reduce([gap(s3 | lava) + 6, gap(s2) + 4, gap(s1) + 2, gap(s0), np.full((H, W), 8)])); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 26, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.flight(26, 9, 2, 2, 'rust'); h.flight(7, 13, 2, 2, 'rust'); h.flight(21, 18, 2, 2, 'rust')
def egg(r, *at):
    """one egg, and you can't walk through it"""
    for x, y in at: h.raws.append((1, x, y, 505))
    h.bit('gw_cocoons', 0, r, *at)
# ---- due: in a row along the top, where it's hottest
egg(0, (6, 7), (8, 7), (12, 7), (16, 7), (20, 7), (25, 8)); egg(1, (10, 7), (14, 7), (21, 8), (24, 8))
# ---- coming on: a heap in the middle, with somebody round them, and a few on the cool side that somebody's going to move
egg(0, (11, 11), (13, 11), (10, 12), (12, 12), (14, 12)); egg(1, (12, 11), (14, 11), (11, 12), (13, 12)); egg(0, (23, 12), (28, 13)); egg(1, (24, 13), (26, 12)); T('pf_stepstone0', (29, 12))
# ---- new
egg(0, (9, 16), (12, 17), (16, 16), (19, 17)); egg(1, (13, 17), (12, 16), (18, 17))
# ---- the one that wasn't there this morning
T('E_rubble1', (17, 22), (19, 20), (9, 8)); T('E_rock1', (30, 10), (5, 12), (28, 18), (12, 22)); T('E_rubble0', (20, 13), (25, 17), (14, 21), (4, 8)); T('E_rock0', (6, 16), (30, 13)); T('cr_orange_c', (5, 9), (29, 17)); P(('cr_orange_e', 4, 6), ('E_stal', 23, 21), ('hb_cask', 13, 20), ('cv_lamp_off', 24, 20)); T('hb_keg', (14, 20)); T('wr_sacks', (15, 20))
L('MAGCARGO', 19, 12, 'walks', path=[(8, 11), (17, 12)], face='left', why="turns them, a quarter turn every hour, and does the sums about who's next for the top shelf")
L('CENTISKORCH', 15, 12, face='left', turns=False, why="lying round nine of them.  Only four are hers.  She's stopped trying to work out which")
L('SLUGMA', 23, 8, 'sleeps', face='left', why="a hot water bottle.  It's not its idea, but it gets left alone up here")
L('NUMEL', 19, 21, face='up', why="has just left hers on the bottom shelf, and is going.  She's been going for an hour")
L('MAGBY', 14, 22, 'grazes', face='down', why="first one up this morning.  Has said hello to everybody and is wondering which of them's his")
L('CAMERUPT', 26, 17, 'sleeps', face='right', why="said he'd wait with it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
