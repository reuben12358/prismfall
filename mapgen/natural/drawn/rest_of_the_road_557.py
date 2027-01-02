"""The Rest of the Road (557): the cold hole by the rescue camp on Gullcry Cliffs.
What it is: up on the cliff the road falls into the sea halfway along, and everybody thinks that's where it went.  Most of it did.  Fifteen yards of it came straight down through the roof of this, all in one piece, and it's
still here: the snow on it, the straw, a pine, the signpost, the lamp, and the post sledge that was on it at the time.
The big thing: that.  A piece of the clifftop the size of a house, standing in a cave, with a road across it that goes from one end to the other and stops.
What made the hole: the sea, long ago, and it's been freezing since.  The sheet of ice on the west side is the last tide that got in.
Who's here: the Delibird that was with the sledge.  The road's closed, so it's waiting for it to open.  A Chatot on the signpost, that says what's on the sign to everybody who comes by: it can't read, it's heard it read.
An Eiscue on the ice under the edge, looking up, working it out.  A Snom that was asleep in the pine the whole way down and still is.
0 the cave, 2 the road.
Where things are: the candy was in the post; the ether rolled off the back; the stone's out on the ice, where the tide left it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Rest of the Road"
MOVED = {(7, 9): (18, 11), (6, 15): (24, 8), (17, 8): (4, 20)}
W, H = 30, 30; P1 = K.P1
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((11, 6), (22, 6), (23, 7), (27, 7), (27, 15), (24, 16), (24, 18), (20, 21), (17, 21.4), (17, 27), (14, 27), (14, 23), (6, 23), (2, 21), (2, 16), (3, 16), (3, 9), (7, 9), (7, 7), (11, 7))
floor = d.g != '#'
d.area('=', (2, 17), (6, 18.6), (11, 20), (12, 22), (3, 22), (2, 20), on='.')                            # the last tide that got in
# ---- the piece of the clifftop: long, straight along the north where it split, and bitten at the two ends, where the road tore
slab = Canvas(W, H, '.').area('#', (12, 8), (23, 8), (23, 9), (25, 9), (25, 13), (24, 13), (24, 15), (20, 15), (20, 17), (10, 17), (10, 18), (6, 18), (6, 15), (5, 15), (5, 11), (8, 11), (8, 9), (12, 9))
road = Canvas(W, H, '.').run('_', 3, (3, 14.6), (9, 14.6), (13, 13), (18, 11.6), (28, 11.6)) & slab
COVER = d.text()
h = Dyed(W, H, 57, rock('basalt'), "0-29| 0", COVER, {}, roads=[('patch', 'L_floorpatch_'), ('patch', 'wf_s')], steps='basalt', shade='n', hedge='snow', ground=[[P1('L_f0'), P1('L_f1')], [P1('L_f3'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; up = ND.distance_transform_cdt(slab, 'chessboard')
n = np.full((H, W), 3); n[:6] = 4
h.ht = np.where(floor, np.minimum(up, 2), np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
# ---- what was on it, snow and road, right out to the edge where it broke
kind = h.roles(); top = np.argwhere(h.ht * slab == 2); s = shapes(road)
for y, x in top:
    k = kind.get((int(x), int(y)))
    if k in ('nw', 'ne', 'sw', 'se', 's'): continue
    h.raws.append((0, int(x), int(y), 10395))
    if road[y, x] and not k: h.raws.append((1, int(x), int(y), P1('L_floorpatch_%02d' % s[y, x])))
    elif road[y, x]: h.raws.append((0, int(x), int(y), P1('L_floorpatch_00')))
h.flight(14, 15, 2, 2, 'basalt')                                                                       # a corner of it went, and lies like a stair
h.raws += [(1, 14 + i, 26, P1('st_basalt%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]      # out
P = lambda *t: [h.put(*q) for q in t]; T = lambda n, *at: h.tile(n, *at); G = rock('basalt')
P(('x_pine_snow', 19, 8), ('pf_signpost', 15, 10), ('pf_wlamp', 9, 11), ('fw_sled', 11, 12), ('hb_boxes', 16, 12))
T('tg_straw', (21, 9), (22, 9), (23, 10), (21, 10), (22, 10), (12, 10), (13, 10), (14, 10), (11, 11), (12, 11), (7, 16), (8, 16), (9, 16), (10, 16), (11, 15), (12, 15))
# ---- what came off it on the way
for a, b in ((22, 15), (4, 9)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (21, 17), (6, 9), (26, 13)); T(G['heap'][1], (23, 17), (21, 19), (3, 12), (13, 6)); T('fw_drift0', (24, 15), (8, 19), (20, 6)); T('fw_drift1', (22, 17), (4, 11), (17, 18), (25, 14)); T('fw_drift2', (12, 18), (20, 16))
T('L_rubble0', (20, 18), (3, 14), (18, 20), (15, 7)); T('L_rubble1', (13, 20), (22, 18), (10, 7)); P(('L_stal', 25, 7))
L = h.life
L('DELIBIRD', 13, 12, face='left', why="came down with the post.  The road's closed, so it's waiting for it to open.  It's been told it can't be long")
L('CHATOT', 15, 9, 'flies', [(15, 9)], face='down', why="sits on the sign and says what's on it to whoever comes by.  It can't read.  It's heard it read")
L('EISCUE', 10, 20, face='up', why="on the ice under the edge, looking up at it.  It was there when it came down.  It was standing a yard to the left")
L('SNOM', 20, 8, 'flies', [(20, 8)], why="was asleep in the pine when it went, and hasn't been told")
L('KRABBY', 5, 19, 'grazes', why="came in with the last tide.  Is waiting for the next one")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
