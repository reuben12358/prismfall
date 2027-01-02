"""Gullcry Icefall (567): the frosted crack by the spring in Gullcry Caves.
What it is: the meltwater off the cliff freezes in here a curtain a winter, and it would have shut the hole for good years ago.  It hasn't, because the Snom eat it as fast as it comes.
The way in is the way they ate: it wanders, because a Snom goes where the ice tastes best, and every side passage stops where one of them got full.
The big thing: the ice, three winters thick between you and the vents.  The oldest curtain's at the back, white with salt; the new ones are blue.
Who's here: three Snom at three faces, two of them about a bite apart and neither knows; the one who ate the first way through, who's a Frosmoth now and can't; and a Cubchoo by the door, licking the wall, who thinks that's how it's done.
1 the floor; the ice goes three lines up from wherever you stand."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Gullcry Icefall"                                                                              # the marker inside says GULLCRY ICEFALL, so it keeps its name, less the "Caves"
MOVED = {(20, 7): (21, 5), (12, 6): (4, 19), (17, 11): (26, 17)}                                      # the candy under the vents where the gale drops things; the ether at the end of the bite that found it; the sand where the melt leaves it
W, H = 34, 30
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p)
# ---- inside the crack: bare rock, as far as the first curtain
R((14, 22), (20, 22), (21, 24), (20, 26), (14, 26), (13, 24)); d.g[26, 17] = '.'; d.g[26, 14:17] = '#'; d.g[26, 18:21] = '#'
# ---- the way they ate, a bite wide: up, west, up, east, up, and west again to the vents
b = lambda x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), '_')
b(16, 20, 17, 21); b(12, 18, 17, 19); b(8, 19, 13, 20); b(8, 13, 9, 20); b(8, 13, 16, 14); b(15, 12, 24, 13); b(23, 8, 24, 12); b(20, 8, 24, 9); b(17, 7, 21, 8)
# ---- and the bites that stop: west, where one found something; east, where one's behind; and the two in the middle
b(4, 19, 7, 20); b(25, 12, 27, 13); b(26, 14, 27, 17); b(13, 15, 14, 15); b(13, 17, 14, 17)
# ---- under the vents
d.area('_', (13, 3), (22, 3), (23, 5), (21, 7), (14, 7), (12, 5))
COVER = d.text()
G4 = [[K.P1('S_f0'), K.P1('S_f1')], [K.P1('S_f3'), K.P1('S_f2')]]
h = Dyed(W, H, 57, rock('basalt'), "0-29| 1", COVER, {}, roads=[('patch', 'wf_s')], steps='basalt', shade='n', hedge='ash', ground=G4, ease=False)
ground = h.c != '#'
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, 1, 1 + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~ground
A = lambda *p: Canvas(W, H, '.').area('#', *p)
h.dyed = [(ground | ~ground, 'ice')]                                                     # one rock right through: a colour that changes half way along a wall reads as a mistake
P = lambda *t: [h.put(*q) for q in t]
P(('pf_signpost', 15, 23), ('cv_lamp_on', 14, 22)); h.tile('cv_kelp0', (14, 24)); h.tile('cv_wrack', (19, 25))
# what's in it: the nearer the vents, the bigger
P(('cr_clear_t', 13, 3), ('cr_clear_t', 21, 2), ('cr_blue_e', 7, 18), ('cr_blue_e', 25, 11)); h.tile('cr_clear_c', (14, 3), (20, 3), (20, 6)); h.tile('cr_blue_c', (14, 15), (14, 17))
for x, y in ((15, 3), (17, 4)): h.put('cv_shaft', x, y, 99)
L = h.life
L('CUBCHOO', 19, 22, face='up', why="by the door, licking the wall.  It's watched the Snom and thinks that's how it's done")
L('SNOM', 5, 19, 'sleeps', face='left', why="ate this far, found something in the ice that wasn't ice, and went to sleep beside it full")
L('SNOM', 13, 15, face='down', why="eating south.  There's about one bite of ice left between it and the next one, and neither of them knows")
L('SNOM', 13, 17, face='up', why="eating north, towards it")
L('SNOM', 27, 17, face='down', why="the one that keeps the east side open, on its own, and is behind")
L('FROSMOTH', 17, 5, 'flies', [(17, 5), (19, 5), (18, 4), (15, 5)], face='down', why="ate the first way through, years back.  She can't eat it now she's got wings, so she goes round under the vents and watches the young ones do it wrong")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
