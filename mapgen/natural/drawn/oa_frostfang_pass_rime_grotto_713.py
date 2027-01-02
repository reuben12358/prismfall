"""The Ballroom (713): the hole in the nose of the glacier, in Frostfang Pass.
What it is: every summer the glacier's nose melts a room in itself, and a puddle on the floor of it.  A Mr. Mime of the cold sort can't see a puddle without freezing it flat and trying it with its feet.  This
one's been tried for years.  It's as flat as a plate.
The big thing: the floor.  Pale ice, in the middle of a dark wet room, with pillars of ice round it where the roof drips; and on it the Mr. Mime, tap-dancing, with a Jynx who has her own ideas about the time.
Who's here: the two of them.  A Mime Jr. at the edge of the floor, a step behind, doing what the Mr. Mime does.  Two Smoochum up on the shelf, who'd watch the Jynx all day.  An Eiscue that came in to see what the
noise was and is standing very still in case it's asked.
Small places: the shelf, where you'd sit; the marks on the ice; the pillar that's come down.  There isn't any music.  It doesn't seem to matter.
1 the room, 2 the shelf.  All of it's in the glacier, so it's ice from end to end and light gets in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Ballroom"
MOVED = {(6, 8): (19, 5), (11, 7): (21, 16), (18, 6): (9, 5)}                   # a candy on the shelf, where the Smoochum left it; an ether in among what's left of the pillar that came down; and the herb at the dark end of the shelf
W, H = 30, 26
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
R((9, 8), (21, 8), (24, 10), (25, 13), (24, 16), (21, 18), (17, 19), (17, 24), (14, 24), (14, 19), (9, 18), (6, 16), (5, 13), (6, 10))             # the room
R((8, 4), (13, 3), (20, 4), (22, 6), (22, 8), (8, 8))                                                                                    # the shelf
floor = d.g != '#'
d.area('_', (11, 10), (19, 10), (22, 12), (22, 14), (19, 16), (11, 16), (8, 14), (8, 12), on='.')                                          # the floor
COVER = d.text()
h = Sketch(W, H, 57, rock('ice'), "0-25| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'wf_s')], steps='ice', ground=[[K.P1('L_f1'), K.P1('L_f3')], [K.P1('L_f0'), K.P1('L_f2')]], ease=False)
low = np.ones((H, W), int); low[:8] = 2
iy, ix = ND.distance_transform_edt(~floor, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
top = np.full((H, W), 4); top[:9] = 6; top[19:] = 3
h.ht = np.where(floor, low, np.minimum(low[iy, ix] + far, np.maximum(top, low[iy, ix] + 1))); h.ridges = True; h.settle(); h.wild[:] = False; h.rocky = ~floor
print('floor sunk', [(int(x), int(y), int(h.ht[y, x])) for y, x in np.argwhere(floor & (h.ht != low))][:20])
h.raws += [(1, 14 + i, 22, K.P1('st_ice%d' % i)) for i in range(3)] + [(z, x, 23, (K.P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
h.flight(11, 7, 2, 1, 'ice')
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
one = lambda n, *at: h.tile(n, *at)
# ---- the pillars, where the roof drips, and the one that's down
P(('cr_clear_t', 8, 9), ('cr_blue_t', 22, 9), ('cr_blue_t', 6, 13), ('cr_clear_t', 24, 12), ('cr_clear_t', 9, 16), ('cr_blue_e', 20, 16), ('cr_clear_e', 15, 3), ('cr_blue_e', 21, 5), ('cr_clear_t', 8, 4)); one('cr_clear_c', (22, 16), (22, 17), (16, 4), (7, 15)); one('cr_blue_c', (23, 15), (12, 4))
# ---- what feet have done to the ice
one('fw_tracks0', (12, 12), (16, 14), (18, 11)); one('fw_tracks1', (13, 13), (14, 11), (17, 13), (19, 14), (11, 14)); one('fw_crack0', (20, 13)); one('fw_crack1', (10, 12), (15, 15)); one('gd_sheen2', (12, 10), (18, 15), (21, 12), (9, 13)); one('gd_sheen3', (16, 11), (13, 15))
L = h.life
L('MRMIME_1', 14, 12, 'walks', [(14, 12), (17, 12), (17, 14), (14, 14)], face='down', why='tap-dancing.  It made the floor, and it keeps it')
L('JYNX', 12, 14, 'grazes', face='right', why="dancing, to some other tune that only she's got")
L('MIMEJR', 10, 16, 'grazes', face='up', why='at the edge of the floor, a step behind, doing what the Mr. Mime does')
L('SMOOCHUM', 15, 6, 'stands', face='down', why="up on the shelf, watching the Jynx: it's what she'll be"); L('SMOOCHUM', 17, 6, 'stands', face='down', why='watching the Jynx')
L('EISCUE', 7, 11, 'stands', face='up', turns=False, why="came in to see what the noise was, and is standing very still in case it's asked")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
