"""The Stopper (623): the hole by the blue brook, on the watchman's ledge in the Leach Canyons.
What it is: three of Nadir's drains come out in the back wall of this.  They ought to be pouring.  They were.
What's happened since: a Swalot got into the big one for a drink, years ago, and it was a good drink, and he's been getting bigger ever since.  Now he's exactly the size of the hole.  Nothing's come past him.  If he ever gets up, Charwell's
water goes blue before breakfast.
The big thing: him, in the hole.  And the dry bed, running all the way down the cave to the door, still stained.
Who's here: him.  Two Gulpin, who are his nephews, in the two small ones, learning the business.  A Trubbish and a Mudbray who bring the dinner, because he mustn't be given a reason to go and look for it.  And the watchman's dog, asleep
across the way out, in case he tries.
0 all of it.
Where things are: one on the table with the dinner; one in the stained bed, where it washed down before; and the seed's in the corner behind the crates."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Stopper"
W, H = 30, 26; P1 = K.P1
MOVED = {(24, 8): (25, 12), (15, 11): (11, 15), (19, 9): (3, 15)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); S = lambda w, *p: Canvas(W, H, '.').run('#', w, *p); d = Canvas(W, H, '#')
d.g[A((3, 9), (12, 9), (12, 8), (21, 8), (21, 9), (27, 9), (27, 15), (23, 16), (23, 18), (17, 19), (17, 23), (14, 23), (14, 20), (8, 20), (8, 18), (2, 17), (2, 11))] = '.'; floor = d.g == '.'
wet = (S(4, (17, 9.4), (16, 12), (15, 14.4)) | S(3, (6.6, 9.6), (7.4, 12), (9, 13.4)) | S(3, (24.4, 9.6), (23.6, 11.6), (21.6, 12.4))) & floor
bed = wet | (S(5, (17, 9), (16, 12), (14.4, 15), (15.5, 19)) | S(3, (6, 9), (7, 13), (13, 15.4)) | S(3, (24, 9), (23, 12), (17, 14)) | S(3, (15.5, 19), (15.5, 22))) & floor; d.g[bed] = '_'
h = Dyed(W, H, 57, rock('rust'), "0-25| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), roads=[('patch', 'L_floorpatch_')], steps='rust', shade='e', hedge='rust', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f3'), P1('E_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 4 - (np.arange(H)[:, None] > 12))); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 14 + i, 22, P1('st_rust%d' % i)) for i in range(3)] + [(z, x, 23, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the blue's still wet where it came out.  Nobody walks in it
b = wet; p = np.pad(b, 1); v = p[:-1, :-1] & p[1:, :-1] & p[:-1, 1:] & p[1:, 1:]
for y, x in np.argwhere(b):
    c = v[y, x] * 8 + v[y, x + 1] * 4 + v[y + 1, x] * 2 + v[y + 1, x + 1]
    if c: h.tile('dy_b%d' % c, (int(x), int(y)))
P(('pf_minemouth', 15, 5),); h.mouth(6, 8); h.mouth(24, 8); h.knock = [(6, 8), (24, 8)]
# ---- dinner
P(('hb_tables', 11, 8), ('hb_fish', 19, 8), ('hb_cask', 10, 9), ('hb_boxes', 2, 13), ('hb_barrels', 3, 10)); T('wr_sacks', (12, 10), (19, 12)); T('mn_dt_plate', (13, 10)); T('hb_keg', (20, 10)); T('mn_hatboxes', (4, 10))
# ---- the way the company left it
P(('cv_frame', 14, 19), ('cv_lamp_on', 12, 17), ('cv_lamp_on', 19, 16)); T('cv_sluice', (18, 7), (14, 7)); T('cv_lever_l', (8, 9)); T('cv_tools', (26, 13)); T('hb_rope', (25, 14)); T('cv_cart', (26, 10))
T('E_rubble0', (5, 15), (20, 16), (11, 17)); T('E_rubble1', (17, 18), (9, 18), (26, 12)); T('E_rock1', (9, 19), (22, 15)); T('E_rock0', (4, 16)); P(('E_stal', 26, 8), ('E_stal', 8, 16))
L('SWALOT', 16, 8, 'flies', [(16, 8)], face='down', turns=False, why="the stopper.  Is exactly the size of the hole, and has been told he's looking well")
L('GULPIN', 6, 9, 'flies', [(6, 9)], face='down', turns=False, why="a nephew, in the small one.  It drips down the back of his neck"); L('GULPIN', 24, 9, 'flies', [(24, 9)], face='down', turns=False, why="the other nephew.  He's got the hang of it")
L('TRUBBISH', 12, 12, face='right', why="brings the dinner.  Is the dinner, a bit at a time, and doesn't mind"); L('MUDBRAY', 21, 14, 'walks', path=[(19, 15), (17, 18)], face='left', why="goes up to Charwell for what they'd throw out, and comes back loaded")
L('MASCHIFF', 15, 17, 'sleeps', face='left', why="the watchman's.  Asleep across the way out in case he tries")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
