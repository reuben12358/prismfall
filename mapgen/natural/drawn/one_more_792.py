"""One More (792): the mouth in the back of the hall, in the Darkglass Mine.
What it is: where the men had their dinner.  They left the benches, and a plank, and there was a stone.
What's happened since: a little Pupitar got on one end of the plank.  You wouldn't think so to look at it, but there's as much in a Pupitar as there is in a piano.  That end went down, and it's been down for a week.
The big thing: a seesaw as long as a tram, with a small blue thing on one end, looking pleased, and on the other end everybody, up in the air, and it hasn't budged.
The sum (it's right, I looked them up): the Pupitar's a hundred and fifty two.  An Excadrill, forty; a Krokorok, thirty three; a Roggenrola, eighteen; a Deino, seventeen; a Mawile, eleven and a half; a Sableye, eleven; a Drilbur, eight
and a half.  That's a hundred and forty.  They want one more.  There's a Nacli just come in at the door, and that's sixteen, and nobody's asked it yet.
The Golett in the middle doesn't count.  It's in the middle.  And there's a Boldore, which is a hundred and two, hurrying to help.  It's going to the wrong end.
0 all of it.
Where things are: the candy's what they tried to tempt it off with; the ether's under the high end; the herb's on the bench with somebody's dinner."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "One More"
W, H = 30, 30; P1 = K.P1
MOVED = {(8, 9): (6, 18), (18, 7): (22, 18), (23, 13): (20, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 13), (5, 11), (9, 11), (9, 9), (14, 9), (16, 7), (25, 7), (27, 9), (28, 12), (28, 18), (25, 20), (20, 20), (17, 22), (17, 27), (14, 27), (14, 22), (10, 22), (7, 20), (3, 20), (2, 18))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (16, 7), (25, 7), (27, 10), (26, 11), (16, 11), on='.'); d.area('_', (14, 27), (14, 21), (11, 18), (11, 17), (16, 17), (18, 20), (17, 27), on='.')
h = Sketch(W, H, 57, rock('rust'), "0-29| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor; h.roads = [(k, m & floor) for k, m in h.roads]
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 26, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the plank, the stone it's on, and the shadow of the end that's up
P(('x_boulder_slate', 13, 15))
a, b, c, e = (int(v) for v in K.STAMPS['hb_plank']['layers'][1][0])
h.raws += [(2, 3, 16, a)] + [(2, x, 16, b) for x in range(4, 14)] + [(2, x, 15, b) for x in range(14, 26)] + [(2, 26, 15, c)]
up = np.zeros((H, W), bool); up[17, 17:28] = True; s = shapes(up); h.raws += [(1, int(x), int(y), P1('wf_n%02d' % s[y, x])) for y, x in np.argwhere(up)]
# ---- where they had their dinner
P(('hb_crates4', 17, 8), ('hb_crates4', 21, 8), ('pf_logbench', 17, 9), ('pf_logbench', 20, 9), ('pf_logbench', 23, 9), ('hb_barrel2', 15, 9), ('cv_lamp_on', 12, 9), ('cv_lamp_on', 27, 11)); h.raws += [(2, x, 8, P1('mn_dt_plate')) for x in (17, 19, 21, 22)]; T('hb_keg', (25, 8), (14, 10)); T('wr_sacks', (16, 9))
T('mn_dt_plate', (5, 18)); T('mn_orchid', (4, 19)); T('cv_tools', (10, 10)); P(('L_stal', 3, 12), ('hb_boxes', 7, 11), ('cv_lamp_off', 24, 18)); T('L_rubble0', (11, 12), (20, 19), (8, 19), (27, 14)); T('L_rubble1', (6, 13), (13, 20), (26, 19)); T('L_rock0', (9, 20), (27, 18)); T('L_rock1', (5, 12),)
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
cr('grey', ('e', 2, 15), ('c', 3, 19), ('c', 27, 19), ('t', 10, 10), ('c', 19, 19))
L('PUPITAR', 4, 15, 'flies', [(4, 15)], face='right', why="a hundred and fifty two.  It's having a lovely time")
L('GOLETT', 14, 14, 'flies', [(14, 14)], face='down', why="doesn't count.  It's in the middle")
for who, x, why in (('EXCADRILL', 26, "forty, and sat right on the end, because it knows about levers"), ('KROKOROK', 24, "thirty three"), ('ROGGENROLA', 23, "eighteen"), ('DEINO', 21, "seventeen.  Can't see what the trouble is"), ('MAWILE', 20, "eleven and a half, and she'd rather you didn't pass it on"), ('SABLEYE', 18, "eleven.  Jumping isn't helping"), ('DRILBUR', 17, "eight and a half.  Came straight from work")): L(who, x, 14, 'flies', [(x, 14)], face='left', why=why)
L('BOLDORE', 8, 18, face='left', why="a hundred and two, and would love to help.  Nobody's had the heart to say it's going to the wrong end")
L('NACLI', 15, 21, face='up', why="sixteen.  Only came in to ask the way")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
