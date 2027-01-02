"""No Naked Lights (777): the mouth at the east end of the north gallery, in the Darkglass Mine, as far from everybody as they could put it.
What it is: the powder store.  They cut it square, put a wall of rock between it and the door, and only ever went in in their socks.
What's happened since: a Torkoal came in on Wednesday for a lie down.  It's nice and quiet in there.  It went right into the middle, where it's quietest, and it's been asleep ever since, and so has the fire in it, nearly.
The big thing: kegs, from wall to wall, and a hole in the middle of them with a Torkoal in it.
Who's here: everybody, getting the kegs out.  One at a time, on tiptoe.  They've done eleven.  A Golurk's standing between it and the worst of them with its arms out; a Sableye's behind the sacks with its fingers in its ears; and
there's a Rolycoly at the door, who works here, and is alight, and has been asked very nicely to wait outside.
0 all of it.
Where things are: the candy's with the eleven; the ether's behind the kegs, along the back, where you have to go and look; the barb's in the clear bit on the right, and it's what they've been getting the bungs out with."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "No Naked Lights"
W, H = 34, 26; P1 = K.P1
MOVED = {(5, 10): (12, 18), (8, 13): (8, 4), (21, 9): (26, 9)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
store = box(7, 4, 27, 13); gap = box(23, 13, 25, 17); ante = A((4, 18), (7, 17), (28, 17), (29, 15), (32, 15), (32, 19), (29, 20), (27, 21), (19, 21), (19, 23), (16, 23), (16, 21), (10, 21), (8, 20), (4, 20))
d.g[store | gap | ante] = '.'; floor = d.g == '.'
d.area('_', (7, 4), (28, 4), (28, 14), (7, 14), on='.'); d.area('=', (16, 23), (16, 20), (22, 18), (23, 14), (26, 14), (26, 19), (19, 21), (19, 23), on='.')
h = Sketch(W, H, 57, rock('rust'), "0-25| 0", d.text(), {}, roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 16 + i, 22, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the kegs.  There's a way along the back, a way down the right, and where they've got to
keg = lambda y, *xs: P(*[('hb_barrel', x, y) for x in xs])
keg(5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
keg(6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
keg(7, 7, 8, 9, 10, 11, 12, 18, 19, 20, 21, 22)
keg(8, 7, 8, 9, 10, 11, 12, 18, 19, 20, 21, 22)
keg(9, 7, 8, 9, 10, 11, 12)
keg(10, 7, 8, 9, 10, 11, 12)
keg(11, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
keg(12, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19)
# ---- the eleven they've got out
T('hb_keg', (7, 17), (8, 17), (9, 17), (10, 17), (11, 17), (12, 17), (7, 18), (8, 18), (9, 18), (10, 18), (11, 18))
# ---- the wall they put up in front of the door, in case
T('wr_sacks', (14, 18), (15, 18), (16, 18), (17, 18), (18, 18), (19, 18), (20, 18), (15, 17), (16, 17), (17, 17), (18, 17), (19, 17))
P(('cv_lamp_off', 26, 4), ('cv_lamp_off', 27, 12), ('cv_lamp_off', 22, 16), ('cv_lamp_on', 22, 19), ('cv_lamp_on', 14, 19))
# ---- and where it's just the mine
T('cv_tools', (30, 15)); T('hb_rope', (31, 17)); P(('fw_rack', 27, 19), ('L_stal', 31, 15), ('cr_grey_t', 5, 17)); T('cr_grey_c', (29, 15), (5, 19)); T('L_rubble0', (7, 20), (24, 20), (22, 17)); T('L_rubble1', (17, 21), (26, 17))
L('TORKOAL', 15, 9, 'sleeps', face='down', why="asleep since Wednesday.  Dreaming about something, by the look of its chimney")
L('GOLURK', 13, 10, face='right', turns=False, why="has put itself between it and the worst of them.  It doesn't know what it'll do if anything happens, but it'll be there")
L('EXCADRILL', 19, 10, 'walks', [(24, 10), (24, 16)], face='right', why="number twelve.  On tiptoe, which isn't easy with those feet")
L('DRILBUR', 23, 7, face='left', why="is working out which one to take next without the ones on top of it noticing")
L('SABLEYE', 16, 19, face='down', turns=False, why="behind the sacks, with its fingers in its ears")
L('KROOKODILE', 11, 20, face='up', why="counting them in.  Under its breath")
L('ROLYCOLY', 20, 20, face='left', why="works here.  It's alight.  It's been asked very nicely to wait by the door, and can't think what it's done")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
