"""The Turntable (618): the hole at the top of the Static Tunnels Depths, by the steps.
What it is: where they'd have turned the engines round.  They cut it before they'd bought an engine: the pit, the table, and sheds off it for four.  They dug three and a bit.
What's happened since: no engine ever came.  One tram did, to see if it worked.  It works.
The big thing: that.  A tram on a turntable, going round.
Who's here: two Baltoy, who spent three thousand years looking for something that likes going round as much as they do, and found it.  They push.  A Pawmi on the roof, who thinks it's getting somewhere.  A Flaaffy on the bench in the
last shed, waiting for it to be her stop.  A Klink, come to see how it's done.
0 all of it.
Where things are: one's in each of the sheds, where a fitter's locker would be."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Turntable"
W, H = 34, 30; P1 = K.P1
MOVED = {(6, 6): (15, 3), (25, 7): (28, 7), (20, 8): (30, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
room = A((13, 7), (22, 7), (25, 10), (25, 21), (22, 24), (12, 24), (9, 21), (9, 10), (12, 7)) | box(16, 24, 18, 26)
sheds = box(14, 3, 20, 7) | A((23, 5), (29, 5), (29, 10), (25, 11), (23, 9)) | box(25, 13, 31, 17); stub = A((6, 14), (9, 13), (9, 17), (7, 17))
d.g[room | sheds | stub] = '.'
d.area('_', (15, 9), (20, 9), (20, 10), (22, 10), (22, 12), (23, 12), (23, 19), (22, 19), (22, 21), (20, 21), (20, 22), (15, 22), (15, 21), (13, 21), (13, 19), (12, 19), (12, 12), (13, 12), (13, 10), (15, 10))      # the table
floor = d.g != '#'
h = Dyed(W, H, 57, rock('brown'), "0-29| 0", d.text(), {}, roads=[('street', 'iron')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 26, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 27, (P1('E_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the rail it runs on, all the way round, a piece at a time
rail = {'se': ((14, 9), (12, 10), (11, 12), (20, 20), (22, 18)), 'nw': ((14, 10), (12, 12), (20, 21), (22, 20), (23, 18)), 'sw': ((20, 9), (22, 10), (23, 12), (14, 20), (12, 18)), 'ne': ((20, 10), (22, 12), (14, 21), (12, 20), (11, 18)),
        'h': ((15, 9), (16, 9), (17, 9), (18, 9), (19, 9), (13, 10), (21, 10), (13, 20), (21, 20), (15, 21), (16, 21), (17, 21), (18, 21), (19, 21)), 'v': ((12, 11), (22, 11), (11, 13), (11, 14), (11, 15), (11, 16), (11, 17), (23, 13), (23, 14), (23, 15), (23, 16), (23, 17), (12, 19), (22, 19))}
for k, at in rail.items(): h.raws += [(2, x, y, P1('cv_rail_' + k)) for x, y in at]
# ---- the table's own rails, and the three that go off to the sheds
h.raws += [(2, x, 15, P1('cv_rail_h')) for x in (12, 13, 14, 20, 21, 22)]
T('cv_rail_h', *[(x, 15) for x in range(24, 30)]); T('cv_rail_end', (17, 3)); T('cv_rail_v', *[(17, y) for y in range(4, 9)]); T('cv_rail_v', (26, 6), (26, 7)); T('cv_rail_nw', (26, 8)); T('cv_rail_h', (25, 8), (24, 8)); T('cv_rail_v', *[(17, y) for y in range(22, 26)])
P(('lm_tram', 15, 14),)
# ---- the first shed, which they finished: a clock, a locker, a lamp.  The second, where they kept what they'd need.  The third, with a bench in it for the passengers
P(('lm_clock', 19, 3), ('lm_rack', 14, 3), ('cv_lamp_on', 20, 6)); T('hb_rope', (20, 4)); T('lm_gearbox', (16, 2))
P(('hb_barrels', 29, 5), ('hb_boxes', 23, 5), ('hb_cask', 25, 5)); T('lm_junk2', (24, 7), (28, 9), (27, 9)); T('cv_cart', (26, 5)); T('hb_keg', (28, 5))
P(('pf_logbench', 27, 13), ('lm_news', 30, 13), ('cv_lamp_on', 31, 14)); T('lm_poster0', (29, 12)); T('cv_rail_end', (30, 15))
# ---- the fourth, as far as they got on the Friday
T('cv_tools', (8, 14)); T('nt_rocks_s2', (7, 15)); T('E_rock0', (8, 17)); P(('E_stal', 9, 12), ('cv_frame', 16, 23)); G = rock('brown')
T(G['heap'][0], (7, 16)); T(G['heap'][1], (9, 18)); T('cv_lever_l', (22, 23)); T('cv_lever_r', (13, 23))
T('E_rubble0', (11, 9), (24, 20), (10, 19)); T('E_rubble1', (14, 7), (13, 22), (25, 11), (21, 6)); T('E_rock1', (12, 23), (24, 12)); P(('L_stal', 10, 20),); T('E_rubble0', (30, 16), (15, 5))
L('BALTOY', 14, 12, 'walks', path=[(20, 12), (21, 18), (14, 19), (13, 13)], face='right', why="pushing.  Goes round with it, and round while it goes round")
L('BALTOY', 20, 18, 'walks', path=[(14, 18), (13, 12), (20, 11), (21, 17)], face='left', why="pushing from the other end.  They've never discussed stopping")
L('PAWMI', 17, 13, 'flies', [(17, 13)], face='right', why="on the roof.  Has been on it since this morning, and thinks it must be nearly there")
L('FLAAFFY', 28, 14, face='left', why="has the bench to herself.  Is waiting for it to be her stop")
L('KLINK', 22, 22, face='up', why="has come to see how it's done, and has some ideas")
L('DRIFLOON', 10, 15, 'flies', [(12, 9), (18, 7), (25, 10), (24, 19), (17, 23), (10, 19)], face='down', why="caught a string on the tram's pole once, and has been going round with it since, a bit behind")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
