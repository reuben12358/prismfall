"""The Other Half (758): the barrow with the two pillars and the sand in the yard, on the top street of the Obsidian Barrows.
What it is: up on the street every tomb's got a mirror for a door.  Whoever built this one put the door on and had a mirror left over, so they stood it on its edge down the middle of the room.
The big thing: the two halves.  Everything there is on the left, there is on the right, the other way about: the slab, the stones, the lamps, whoever's asleep.  You can walk round the end of the glass and it's all there.
What's happened since: somebody on the right isn't who they ought to be.
Who's here: two Houndstone, two Golurk, two Misdreavus going up and down.  A Gardevoir on the left, doing her hair in it.  And on the right a Zoroark, who's nearly got it.
0 all of it.
Where things are: spot the difference.  There are three, and each of them's a ball with nothing opposite."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Other Half"
W, H = 30, 34; P1 = K.P1
MOVED = {(7, 6): (5, 13), (14, 9): (20, 9), (19, 8): (3, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
left = ((7, 6), (15, 6), (15, 24), (10, 24), (10, 21), (4, 21), (4, 17), (2, 16), (2, 10), (4, 9), (7, 9))
d.g[A(*left) | A(*((31 - x, y) for x, y in left)) | A((14, 20), (17, 20), (17, 31), (14, 31)) | A((14, 6), (17, 6), (17, 24), (14, 24))] = '.'; floor = d.g == '.'
paved = ((9, 7), (15, 7), (15, 23), (11, 23), (11, 19), (7, 19), (7, 12), (9, 12))
for p in (paved, [(31 - x, y) for x, y in paved], ((14, 7), (17, 7), (17, 31), (14, 31))): d.area('_', *p, on='.')
h = Dyed(W, H, 57, rock('basalt'), "0-33| 0", d.text(), {}, roads=[('street', 'dusk')], steps='basalt', shade='n', hedge='night', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def both(*things):
    """on the left where I say, and on the right where it'd be"""
    for n, x, y in things: h.put(n, x, y); h.put(n, 31 - x - K.STAMPS[n]['w'], y)
# ---- the glass, on its edge, from the wall to where you walk in
h.raws += [q for y in range(6, 21) for q in ((0, 15, y, P1('L_m3a')), (1, 15, y, P1('lm_void%d' % ((0, 2, 1, 3, 0, 1, 2, 0, 3, 1, 0, 2, 3, 0, 1)[y - 6]))), (2, 15, y, 505))]
both(('fw_brazier', 8, 7), ('mn_statue', 10, 6), ('mn_sheet_table', 10, 11), ('mn_sheet_sofa', 10, 13), ('nr_col', 13, 8), ('nr_col', 13, 19), ('fw_stone', 4, 9), ('fw_stone', 3, 12), ('cr_purple_t', 2, 13), ('cr_purple_e', 5, 8), ('x_boulder_basalt', 4, 19), ('mn_candelabra', 9, 16))
both(('mn_orchid', 9, 10), ('mn_orchid', 12, 10), ('cs_shell0', 12, 14), ('mn_dt_cand', 9, 14), ('L_stal', 2, 9), ('pf_stonebench', 10, 20), ('wr_bones1', 6, 17), ('cr_purple_c', 6, 10), ('L_rock1', 7, 20), ('L_rubble0', 6, 15), ('L_rubble1', 8, 12), ('L_rubble0', 11, 16), ('L_rubble1', 13, 23))
def pair(who, x, y, does='stands', path=(), face='left', why='', other=None, and_=''):
    L(who, x, y, does, [q for q in path], face=face, turns=False, why=why); L(other or who, 30 - x, y, does, [(30 - a, b) for a, b in path], face={'left': 'right', 'right': 'left'}.get(face, face), turns=False, why=and_ or why + '.  The other one')
pair('GARDEVOIR', 13, 14, face='right', why="doing her hair in the glass.  Hasn't noticed anything", other='ZOROARK', and_="has got the hand right, and the head on one side.  It's very pleased with itself")
pair('HOUNDSTONE', 9, 18, 'sleeps', face='right', why="asleep with its nose to the glass")
pair('GOLURK', 12, 22, face='up', why="was told to guard the room.  Nobody said which")
pair('MISDREAVUS', 7, 9, 'flies', [(12, 12), (8, 15)], face='right', why="goes up and down, and can't ever get the other one to go first")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
