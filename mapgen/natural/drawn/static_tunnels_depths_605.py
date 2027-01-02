"""The Static Tunnels, Depths (605).
1. What it is: there's a magnet in the wall, and everything iron in the room is on its way to it.
2. The one big thing: the seam.  It comes in black at the top right and goes out at the bottom left, getting wider all the way, and it's why they dug here.  They measured it and they built the grid on it, and nobody
   thought about what a grid's made of.  One of the two generators has pulled its bolts and gone: across the deck, down the steps and over the floor, a bit every night, and you can see every bit of the way.
3. Who lives here: whoever's made of iron, stuck; whoever isn't, watching.
4. Small places: the deck, with a gap where the generator was; the wall in the west, and what's on it; the pool; the end of the gallery, where the rare one is, behind the man who's looking for it.
1 the floor, 4 the deck."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 36, 34
d = Canvas(W, H, '#'); R = lambda *p: d.area('.', *p); lv = Canvas(W, H, '1'); T = lambda n, *p: lv.area(n, *p); box = lambda ch, x0, y0, x1, y1: d.g.__setitem__((slice(y0, y1 + 1), slice(x0, x1 + 1)), ch)
# ---- what was built: the deck
box('_', 11, 6, 24, 11); box('_', 16, 12, 19, 14); T('4', (7, 0), (28, 0), (28, 14.9), (7, 14.9))
# ---- what was there: one big low room, pulled out of shape towards the west
R((9, 15), (15, 15), (20, 15), (22, 17), (25, 17), (27, 15), (31, 15), (32, 19), (31, 23), (27, 24), (23, 24), (22, 27), (20, 28), (20, 32), (16, 32), (15, 28), (14, 25), (11, 26), (11, 28), (7, 29), (6, 26), (6, 17))
box('.', 2, 17, 4, 18); box('.', 5, 18, 5, 18); box('.', 2, 24, 4, 27); box('.', 5, 24, 5, 24); box('#', 5, 25, 5, 28)
d.area('~', (16, 18), (18, 17), (20, 18), (19, 21), (16, 21))
# ---- the seam
M = lambda *p: d.area('=', *p, on='.'); M((29, 13), (33, 15), (30, 18), (25, 20), (21, 20), (20, 23), (13, 24), (10, 28), (0, 30), (0, 20), (7, 19), (13, 20), (20, 17), (25, 17))
COVER = d.text()
G4 = [[K.P1('E_f0'), K.P1('E_f1')], [K.P1('E_f3'), K.P1('E_f2')]]
h = Dyed(W, H, 57, rock('brown'), "0-33| 1", COVER, {}, water=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron'), ('patch', 'L_floorpatch_')], steps='slate', shade='n', hedge='dry', ground=G4, ease=False)
ground = h.c != '#'; low = lv.g.astype(int)
iy, ix = ND.distance_transform_edt(~ground, return_indices=True)[1]; far = ND.distance_transform_cdt(np.pad(~ground, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(ground, low, low[iy, ix] + np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.wet &= h.c == '~'
A = lambda *p: Canvas(W, H, '.').area('#', *p); seam = A((36, 5), (36, 15), (31, 19), (27, 16), (30, 11)) | A((-1, 18.6), (6, 18.6), (7, 24), (9, 29), (13, 34), (-1, 34)); h.dyed = []
# ---- the two that were shut stay as they were, square for square
h.keep(605, (2, 18, 5, 18), (2, 24, 5, 26))
def late(L, was=h.late):
    for y, x in np.argwhere(~ground):
        k = int(far[y, x])
        if k > 3 and (x, y) not in h.pieces: L[0, y, x] = K.P1('%s_m%d%s' % ('L' if seam[y, x] else 'E', min(3, k - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])); L[2, y, x] = L[2, y, x] or 505
    was(L)
h.late = late
h.flight(16, 12, 4, 3, 'slate')
P = lambda *t: [h.put(*q) for q in t]
on = lambda *t: h.raws.extend([(2, x, y, K.P1(n)) for n, x, y in t])                                     # stuck to the rock
# ---- the deck: one still bolted down, and roped as well now, and the place where the other one was
P(('lm_gen', 11, 6), ('pf_roadstone', 14, 6), ('lm_monitors', 16, 5), ('lm_rack', 20, 6), ('lm_rack', 21, 6)); h.tile('hb_rope', (13, 7), (11, 8)); h.tile('lm_socket', (23, 6), (24, 6), (24, 7)); h.tile('lm_railing_m', *[(x, 11) for x in (12, 13, 21, 22, 23)]); h.tile('lm_railing_w', (11, 11)); h.tile('lm_railing_e', (14, 11), (24, 11)); h.tile('lm_railing_w', (20, 11))
# ---- how it went
h.tile('wr_rut1', (22, 8), (21, 8), (20, 8), (19, 9)); h.tile('wr_rut0', (18, 10), (18, 11), (17, 15)); h.tile('wr_rut1', (16, 16), (15, 16), (14, 17), (13, 17), (12, 18), (11, 18), (10, 19), (9, 19), (8, 20))
P(('lm_gen', 6, 20))
# ---- the wall, and what's got there already
on(('cv_cart', 5, 19), ('lm_grate', 4, 20), ('cv_tools', 5, 22), ('lm_drone', 4, 21), ('lm_gearbox', 3, 22), ('lm_railing_m', 4, 23), ('cv_rail_h', 3, 20), ('lm_strip_h', 2, 21), ('cv_lever_r', 5, 21), ('lm_grate', 7, 28), ('lm_strip_v', 8, 29))
# ---- and what's still on the way
h.tile('cv_rail_h', (12, 20), (13, 20)); h.tile('cv_rail_v', (10, 24)); h.tile('lm_junk0', (11, 23)); h.tile('lm_junk2', (12, 22)); h.tile('lm_junk1', (22, 18)); h.tile('cv_cart', (24, 18)); h.tile('cv_tools', (28, 16), (14, 19)); h.tile('lm_junk3', (29, 17)); h.tile('lm_grate_off', (8, 25), (10, 26)); h.tile('lm_gearbox', (6, 23))
# ---- the altar
h.tile('mn_plinth', (3, 27)); h.tile('cr_clear_c', (2, 27), (4, 27))
# ---- the red line, from the ladder to the breaker
RH, RV = 'lm_cable_h', 'lm_cable_v'
h.tile(RV, *[(21, y) for y in range(12, 25)], (21, 10), (21, 9), *[(19, y) for y in (26, 27, 28)]); h.tile(RH, (19, 25), (20, 25), (21, 25), (19, 7))
# ---- the pool, and the lamps, which are wood
P(('cv_lamp_on', 15, 27), ('cv_lamp_on', 13, 15), ('cv_lamp_on', 22, 16), ('cv_lamp_on', 28, 22), ('cv_ladder', 18, 29), ('cv_ladder', 7, 25), ('hb_barrel2', 30, 20)); h.tile('wr_sacks', (29, 22), (30, 22))
P(('E_stal', 26, 22), ('E_stal', 13, 24), ('E_stal', 30, 17), ('x_boulder_earth', 23, 22)); h.tile('E_rock0', (17, 27), (25, 23)); h.tile('E_rock1', (20, 30), (27, 22)); h.tile('E_rubble0', (24, 21), (16, 24), (12, 16)); h.tile('L_rubble0', (9, 23), (24, 19)); h.tile('L_rubble1', (12, 23), (27, 18)); h.tile('L_rock1', (28, 15))
# ---- who lives here
h.life('NOSEPASS', 12, 17, face='left', why="faces the wall.  They always know which way north is, and this isn't it, and they'd like that looked into")
h.life('NOSEPASS', 23, 21, face='left', why="the same, further back")
h.life('NOSEPASS', 17, 25, face='left', why="the same.  He's turned round twice to make sure")
h.life('PROBOPASS', 6, 22, face='right', why="got here first, years ago, and is wearing what's come since")
h.life('GOLETT', 11, 21, face='right', why="walking east.  It's been walking east for some time")
h.life('KLINK', 18, 23, 'walks', [(18, 23), (16, 22), (15, 21), (13, 21), (15, 21), (16, 22)], face='left', why="rolls down towards the wall, thinks better of it, and winds itself back")
h.life('MAGNETON', 10, 20, face='left', why="three who'd never met")
h.life('MAGNEMITE', 7, 19, 'flies', [(7, 19)], face='down', why="on top of the generator, being carried")
h.life('BRONZOR', 3, 21, 'flies', [(3, 21)], face='right', why="flat to the rock like a plate on a dresser.  It's quite happy")
h.life('ARON', 8, 21, face='left', why="eating the generator.  At this rate it'll get there before the generator does")
h.life('FLAAFFY', 25, 22, 'sleeps', face='left', why="wool.  Hasn't noticed a thing")
h.life('TYNAMO', 18, 19, 'swims', [(18, 19), (18, 20), (17, 20), (17, 19)], face='left', why="goes round the pool the one way only, and gets a bit of a run-up on the west side")
h.life('BELDUM', 29, 20, 'flies', [(29, 20)], face='left', why="the rare one.  It's been hanging in the air behind Otho, pointing at the wall, for as long as he's been looking for it")
h.life('BALTOY', 23, 9, 'walks', [(23, 9), (22, 9), (22, 10), (23, 10)], face='down', why="spinning on the spot where the generator was, for the bolt-holes")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
