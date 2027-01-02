"""Tools Down (798): the hole in the white face by the derrick, on the Jawbone Ridge.
What it is: the company's own drift.  It's got a rail in, and it goes back to where they've been getting the black glass out, and there are six full carts on it that ought to have gone up on Monday.
What made it: the ones sat on the line.  They dug all of this.  They'd like that taken into account.
What's happened since: they've stopped.  They're asking for a lamp each, Sundays, and for somebody to do something about the noise.
The big thing: a row of loaded carts that isn't going anywhere, and everybody who should be pushing them sat across the rails round a fire, with their picks in a heap.
Who's here: an Excadrill, who does the talking.  A Rhydon, who agrees with him.  Two Graveler and a Boldore, sat on the line.  A Carkol, who's the fire.  A Coalossal at the back, who's the oldest, and has been out on strike before, and
brought a chair.  And a Donphan on the wrong side of them, who'd quite like to go to work and doesn't like to say.
0 all of it.
Where things are: the candy's by the front cart, and it's staying there; the ether's by the fire; the magnet's in the heap with the picks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Tools Down"
W, H = 30, 30; P1 = K.P1
MOVED = {(21, 6): (18, 13), (9, 11): (10, 18), (17, 8): (7, 15)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
# ---- the drift comes in from the right, bends at the lamp, and goes down to the door; the face they've been working's at the top
room = A((5, 12), (9, 11), (13, 11), (17, 9), (24, 9), (30, 10), (30, 15), (24, 16), (22, 19), (19, 21), (17, 23), (17, 27), (14, 27), (14, 23), (10, 21), (6, 20), (4, 17)) | A((16, 4), (22, 3), (26, 5), (26, 10), (17, 10))
d.g[room] = '.'; d.g[10:16, 28:] = np.where(np.arange(10, 16)[:, None] < 11, '#', d.g[10:16, 28:]); floor = d.g == '.'; floor[:, 29] = False; d.g[~floor] = '#'
d.area('_', (17, 4), (21, 4), (24, 6), (24, 9), (18, 9), on='.')
h = Dyed(W, H, 57, rock('bone'), "0-29| 0", d.text(), {}, roads=[('patch', 'wf_e')], steps='bone', shade='e', hedge='char', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; n = np.full((H, W), 3); n[19:] = 2
h.ht = np.where(floor, 0, np.minimum(far, n)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 26, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the line: in from the right, round at the lamp, down to the door
T('cv_rail_h', *[(x, 12) for x in range(16, 29)]); T('cv_rail_se', (15, 12)); T('cv_rail_v', *[(15, y) for y in range(13, 26)])
h.raws += [(2, x, 12, P1('cv_cart')) for x in (18, 20, 22, 24, 26, 28)]
P(('cv_frame', 14, 21), ('cv_lamp_on', 13, 10), ('cv_post', 27, 9), ('cv_post', 24, 14))
# ---- the face they've been working: black glass, and the last one half out
P(('x_boulder_slate', 18, 4), ('x_boulder_slate', 21, 3), ('x_boulder_slate', 23, 6), ('cr_grey_t', 20, 4), ('cr_grey_e', 17, 6)); T('cr_grey_c', (22, 5), (19, 7), (25, 9)); T('hb_rope', (21, 8)); T('S_rubble0', (20, 7), (24, 8)); T('S_rubble1', (18, 8), (22, 7))
# ---- the picket
P(('wr_ban_ash', 11, 13), ('wr_ban_ash', 18, 15), ('wr_tally', 6, 11), ('pf_logbench', 10, 17), ('pf_logbench', 17, 19), ('fw_wood', 12, 19), ('hb_barrel2', 9, 15))
T('cv_tools', (5, 15), (6, 15), (6, 16), (5, 16)); T('nt_rocks_s0', (5, 17), (20, 17)); T('nt_rocks_s2', (22, 16), (8, 19)); T('wr_sacks', (18, 18)); T('hb_keg', (9, 18)); T('tg_straw', (4, 14), (4, 15), (5, 13), (5, 14), (6, 18), (7, 19), (6, 19)); T('S_rubble1', (13, 15), (19, 17), (16, 23))
L('CARKOL', 15, 17, face='down', why="the fire.  It says it isn't working, it's just warm")
L('EXCADRILL', 13, 17, face='right', why="does the talking"); L('RHYDON', 13, 18, face='right', why="agrees with him")
L('GRAVELER', 15, 15, 'sleeps', face='down', why="sat on the line.  It's very comfortable, as lines go"); L('GRAVELER', 15, 19, face='up', why="the same, at the other end")
L('BOLDORE', 17, 19, 'flies', [(17, 19)], face='left', why="has joined.  It isn't sure what.  Somebody gave it a bun")
L('COALOSSAL', 8, 16, face='right', why="the oldest.  Was out for eleven weeks the last time, and says that this is nothing")
L('DONPHAN', 17, 14, face='left', why="on the wrong side of them, with its tools.  Would quite like to go to work, and doesn't like to say")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
