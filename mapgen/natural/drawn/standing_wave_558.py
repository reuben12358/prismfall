"""The Standing Wave (558): the cold hole in the east wall of Gullcry Caves, B1F.
What it is: there's a wave in here.  The surge came up the gut one night so cold that it froze as it broke, and it's been breaking ever since: the face of it right across the room, and the lip come over and round
at the east end with a hollow under it you can stand in.  Behind it there's nothing but what it was made of.
The big thing: the wave.  What it was carrying is still in it, at the height it was carrying it.
Who's here: a Seel that sits on the crest every day in case it finishes; a Clobbopus who's been getting the boat out since the night it stopped, and has the bows clear; the Bergmite, who are bits of it that got up;
an Eiscue who's found it can see itself in the face; Krabby along the foam, which is where Krabby go, whether it's moving or not.
1 the floor; the wave's four lines up at the crest and one at the lip."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Standing Wave"
MOVED = {(5, 20): (6, 20), (8, 23): (14, 17), (27, 22): (24, 18)}                                     # the candy at the end of the foam; the ether out of the boat; the barb right up inside the hollow, where the Krabby put it
W, H = 34, 34
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); X = lambda *p: d.area('#', *p)
R((5, 19), (8, 18), (11, 18), (12, 16.6), (16, 16.6), (17, 15), (21, 15), (22, 13.6), (26, 13.6), (26, 19), (28, 24), (27, 27), (23, 30), (12, 30), (8, 27), (5, 23)); d.g[30, :] = '#'; d.g[30, 17] = '.'
X((20, 19.6), (30, 19.6), (30, 23), (23, 23.9), (21, 22.6), (19.6, 21))                                                # the lip, come round
# ---- the foam, set: a band along the foot of it, thickest under the curl, and the last of it out west
f = lambda *p: d.area('_', *p, on='.')
f((22, 13.6), (26, 13.6), (26, 19), (23, 19.6), (21, 17.6), (19, 17.4), (17, 18.6), (13, 18.8), (12, 16.6), (16.6, 16.6), (17, 15), (21.4, 15)); f((5.5, 19), (8, 18), (11.6, 18), (12, 19.6), (9, 20.8), (6, 20.6))
COVER = d.text()
G4 = [[K.P1('L_f0'), K.P1('L_f1')], [K.P1('L_f3'), K.P1('L_f2')]]
h = Dyed(W, H, 57, rock('basalt'), "0-33| 1", COVER, {}, roads=[('patch', 'wf_s')], steps='basalt', shade='n', hedge='ash', ground=G4, ease=False)
ground = h.c != '#'; A = lambda *p: Canvas(W, H, '.').area('#', *p)
wave = A((-1, -1), (35, -1), (35, 24.5), (23, 24.5), (19, 23), (19, 19.4), (26.5, 19.4), (26.5, 13.4), (21.5, 13.4), (21.5, 14.6), (16.5, 14.6), (16.5, 16.4), (11.5, 16.4), (11.5, 17.6), (7, 17.6), (4.4, 19), (4.4, 21.4), (-1, 21.4))
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, 1, 1 + np.minimum(far, np.where(wave, 4, 3))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~ground; h.dyed = [(~ground | ground, 'ice')]
P = lambda *t: [h.put(*q) for q in t]
# ---- what it was carrying, at the height it was carrying it
P(('hb_boat3', 12, 13), ('hb_barrel2', 18, 11), ('hb_buoy', 8, 15), ('hb_keg', 23, 10))
# ---- and what's come out of it since
P(('hb_boxes', 15, 17),); h.tile('hb_keg', (12, 19)); h.tile('cv_kelp0', (9, 21), (16, 19), (22, 25)); h.tile('cv_kelp1', (18, 20), (11, 22)); h.tile('cv_wrack', (14, 21), (7, 22), (24, 26)); h.tile('hb_glint0', (19, 16), (22, 15)); h.tile('hb_glint2', (24, 14), (10, 19))
P(('cv_lamp_on', 19, 26),); P(('L_stal', 8, 25), ('L_stal', 26, 25)); h.tile('L_rock0', (10, 27), (25, 28)); h.tile('L_rock1', (13, 28), (6, 23)); h.tile('L_rubble0', (22, 27), (12, 25))      # the small real stones are brown, and this floor's black: they don't sit on it
L = h.life
L('SEEL', 24, 11, 'flies', [(24, 11)], face='down', why="sits on the crest every day, looking over, in case today's the day it finishes")
L('CLOBBOPUS', 13, 16, face='up', why="has been getting the boat out since the night it stopped.  It's got the bows clear.  It thinks there's something in her")
L('EISCUE', 20, 15, face='up', why="found out it can see itself in the face, and hasn't got over it")
L('BERGMITE', 9, 23, face='up', why="a bit of the wave that got up.  It stands and looks at where it came from")
L('BERGMITE', 10, 25, 'grazes', face='left', why="another.  This one's gone further")
L('KRABBY', 17, 18, 'walks', [(17, 18), (18, 18), (19, 18), (20, 18), (19, 18), (18, 18)], face='left', why="up and down the edge of the foam, sideways, as if it still came in and went out")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
