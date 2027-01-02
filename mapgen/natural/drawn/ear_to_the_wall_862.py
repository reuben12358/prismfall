"""Ear to the Wall (862): under the black rock arch in front of the crossing, at the bottom of the Lightless Deep.  It's the lowest drain in the city.
What it is: every street in Nadir has a pipe, and the pipes all come down here, and come out in a row.
What made it: the city's masons, when there was money for masons.  One good wall, a spout and a basin for every street, and then they went home up the stairs and nobody's been down to look at it since.
What's happened since: people started going down to the Deep and not coming back up.  Their Pokemon came after them as far as they could.  This is as far as they could.  And then one of them put an ear to a spout, and it could hear
the street.
The big thing: the wall, and somebody sitting under every spout with an ear up against it.  You can tell which street by what they've put there.
Who's here: a Skuntank listening to the docks.  A Poochyena on a box, because it can't reach.  A Scrafty who says he's only leaning.  A Zweilous with a head each side, so as not to miss anything.  A Weavile who doesn't listen, it
talks.  And an old Mightyena under the one that somebody's stopped up with a boulder, who was there first.
0 all of it.
Where things are: the candy's in the basin end, by the Weavile, for whoever it's talking to; the revive's in the corner where they sleep; the stone's by the one with the boulder in it.  She brought it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Ear to the Wall"
W, H = 30, 30; P1 = K.P1
MOVED = {(23, 9): (26, 10), (4, 12): (4, 20), (17, 7): (2, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 6), (28, 6), (28, 13), (26, 15), (23, 16), (20, 18), (17, 21), (17, 27), (14, 27), (14, 20), (13, 18.5), (10, 18.5), (9, 21), (4, 21), (3, 18), (5, 16), (2, 14))
d.g[room] = '.'; floor = room
d.area('_', (2, 9), (28, 9), (28, 12), (2, 12), on='.'); d.area('_', (13, 12), (18, 12), (18, 15), (13, 15), on='.')
h = Sketch(W, H, 57, rock('night'), "0-29| 0", d.text(), {}, roads=[('street', 'slate')], steps='night', shade='n', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[17:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the wall, three rows of it, end to end; the spouts in it, and a basin under each
h.wall(2, 27, 6, 'w')
for x in (6, 11, 15, 19, 23):
    for c in (0, 1):
        for r in (0, 1): h.bit('stw_channel', c, r, (x + c, 8 + r))
P(('x_boulder_slate', 3, 7),)                                                                   # and where there was one more
# ---- what they've put there, so you know which is which: the docks, the baker's, the Moon Market, the works, somebody's own house
T('hb_bollard1', (8, 9)); T('hb_rope', (8, 10)); T('lm_junk1', (13, 9)); T('fw_peg', (17, 9), (17, 10)); T('mn_orchid', (18, 9)); T('cv_cart', (21, 9)); T('lm_junk0', (10, 9)); P(('mn_books', 25, 8),); T('mn_dt_plate', (27, 9))
# ---- the grating where it all goes, and the corner where they sleep
T('lm_grate', (15, 13), (16, 13)); T('tg_straw', (4, 18), (5, 18), (6, 18), (4, 19), (5, 19), (6, 19), (7, 19), (5, 20), (6, 20)); T('wr_bones0', (8, 20), (4, 17)); T('hb_keg', (8, 19))
P(('cr_pink_t', 3, 13), ('cr_purple_e', 26, 13), ('L_stal', 20, 15), ('L_stal', 11, 17)); T('cr_pink_c', (4, 15), (22, 14)); T('cr_purple_c', (24, 15), (14, 19)); T('L_rock0', (8, 15), (18, 18)); T('L_rubble0', (11, 14), (22, 13), (15, 22)); T('L_rubble1', (6, 16), (19, 14), (16, 19)); T('L_rock1', (26, 14))
L('MIGHTYENA', 3, 10, 'sleeps', face='up', turns=False, why="hers has got a boulder in it.  She was here before any of the others, and they don't like to tell her")
L('SKUNTANK', 5, 9, face='right', turns=False, why="the docks.  He's listening for one particular boat")
L('POOCHYENA', 10, 9, 'flies', [(10, 9)], face='right', turns=False, why="the baker's.  It can't reach, so somebody's found it a box")
L('SCRAFTY', 14, 9, face='right', turns=False, why="the Moon Market.  Says he's only leaning")
L('ZWEILOUS', 19, 11, face='up', turns=False, why="the works.  A head each side, so as not to miss anything.  It's the one thing they've ever done together")
L('WEAVILE', 24, 11, face='up', why="somebody's front room.  It doesn't listen.  It talks up it, every night, and tells them everybody's all right")
L('POOCHYENA', 6, 19, 'sleeps', face='left', why="it isn't its turn yet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
