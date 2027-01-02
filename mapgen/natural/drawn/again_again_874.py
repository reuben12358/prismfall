"""Again Again (874): the mouth at the thin end of the last groove, in the Wyrmscar Rift.
What it is: a crack with the fire running down the middle of it.  There's a step this side to stand on, and on the far side there's sixty years of somebody's old bedding.
What's happened since: a Dragapult's got two holes in its horns, and it keeps a Dreepy in each, and when it wants to it can fire them at about the speed of sound.  There's nothing in the world a Dreepy likes better.
The big thing: over they go, one after another, across the fire, and into the heap head first, and all you can hear's the one word.
Who's here: the Dragapult, lining up.  A Dreepy in the air.  Three in the queue, and a Gible at the end of it who isn't a Dreepy and is hoping nobody'll say.  Two with their heads in the heap.  A Drakloak who goes and fetches them
back, over the bridge, and round, and up the step, and is worn out.  And a Sliggoo, who had a go.  It went a bit high.  It's stuck.
0 the far side and the door, 1 the step.
Where things are: the lens is his, for aiming; the candy's what they get if they ask him nicely; the PP Up's come out of the heap."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Again Again"
W, H = 34, 26; P1 = K.P1
MOVED = {(5, 11): (4, 10), (27, 8): (28, 11), (10, 10): (9, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 9), (4, 6), (8, 5), (12, 5), (13, 3), (21, 3), (22, 5), (29, 5), (32, 8), (32, 14), (29, 17), (25, 18), (23, 20), (19, 20), (19, 23), (16, 23), (16, 20), (9, 20), (6, 18), (3, 17), (2, 14))
d.g[room] = '.'; floor = d.g == '.'
d.run('~', 4, (17, 2), (16, 7), (17, 11), (22, 14), (28, 16), (36, 17))
d.area('.', (21, 11), (25, 13), (23, 19), (20, 17), (21, 14))                                                       # a neck of it the fire hasn't got through yet
d.area('_', (20, 6), (29, 6), (31, 9), (31, 12), (27, 13), (22, 11), (20, 9), on='.'); d.area('_', (19, 23), (16, 23), (16, 18), (9, 18), (7, 15), (10, 14), (15, 15), (19, 18), on='.')
G4 = [[P1('E_f1'), P1('E_f0')], [P1('E_f3'), P1('E_f2')]]
h = Sketch(W, H, 61, rock('rust'), "0-25| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='basalt', shade='e', hedge='night', ground=G4, ease=False)
low = np.zeros((H, W), int); low[A((0, 0), (14, 0), (14, 11), (12, 13), (0, 13))] = 1
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, low, low[iy, ix] + np.minimum(far, 3)); h.ht[h.c == '~'] = 0; h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.wet &= (h.c == '~') & (h.ht == 0)
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.flight(7, 12, 2, 1, 'basalt')
h.raws += [(1, 16 + i, 22, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the heap.  Down, mostly, and some of it's rug
P(('hb_salt0', 27, 5), ('hb_salt2', 24, 5), ('hb_salt1', 29, 6), ('hb_salt2', 26, 7), ('hb_salt0', 23, 7), ('hb_salt1', 28, 8), ('hb_salt0', 25, 9), ('mn_mat', 21, 7)); T('wr_sacks', (22, 9), (30, 10), (24, 11), (27, 11)); T('mn_hatboxes', (30, 9))
# ---- the step: where you wait, and the line you mustn't cross
T('nt_rocks_s0', (12, 7), (12, 11)); T('nt_rocks_s1', (12, 9), (11, 11)); P(('nt_boulder', 6, 6), ('E_stal', 11, 5), ('E_stal', 2, 15), ('nt_boulder', 11, 14), ('E_stal', 23, 18), ('E_stal', 21, 3))
T('E_rubble0', (9, 7), (3, 11), (13, 14), (20, 11), (9, 18)); T('E_rubble1', (6, 10), (11, 17), (20, 5), (5, 16)); T('E_rock0', (5, 8), (13, 18), (31, 12)); T('E_rock1', (7, 18), (20, 19))
cr('red', ('t', 13, 15), ('c', 14, 13), ('e', 20, 9), ('t', 20, 4), ('c', 23, 11), ('e', 30, 13), ('c', 31, 9), ('c', 18, 17), ('e', 3, 16))
L('DRAGAPULT', 11, 8, face='right', turns=False, why="lining up.  He's very careful about it")
L('DREEPY', 17, 6, 'flies', [(25, 6), (26, 8), (22, 14), (17, 17), (8, 15), (8, 9), (11, 8)], face='right', why="again")
L('DREEPY', 9, 8, face='right', why="next"); L('DREEPY', 7, 8, face='right', why="after that"); L('DREEPY', 6, 9, face='right', why="after that, and can't keep still"); L('GIBLE', 4, 8, face='right', why="isn't a Dreepy.  Is keeping its mouth shut, which isn't like it")
L('DREEPY', 24, 7, 'flies', [(24, 7)], face='up', why="head first.  It'll say it in a minute"); L('DREEPY', 28, 7, 'flies', [(28, 7)], face='up', why="up to the tail.  It's saying it now, into the heap")
L('DRAKLOAK', 23, 13, 'walks', [(21, 17), (15, 17), (8, 15), (8, 11)], face='down', why="fetches them back.  Has done it eleven hundred times today")
L('SLIGGOO', 31, 5, 'flies', [(31, 5)], face='left', why="had a go.  It went a bit high.  It's stuck to the wall, and it's thinking")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
