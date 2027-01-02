"""Mirefen (220).  The houses, and what stands round them, done again with real ones by Marl.

One sentence: Zenith's dirty water comes over the cliff at the top of the town in three colours, and by the time it leaves at the bottom Mirefen has taken all three of them out.
The big thing: the water, going down through the town in three basins, one a step below the other.  There's no ground to speak of: every street is the top of a dam, on posts, and the water falls out from under it.
You can read how clean it is off anything: dead trees at the top, purple ones in the middle, green at the bottom, and washing.
Who lives here: at the top what likes it filthy, at the bottom what can't stand it, and Minccino and people with brooms in between.  A Munna at the Infirmary's back windows, getting fat: twelve beds of people who only dream.
Small places: the Infirmary's porch, with its own wheel in the yellow stream, because the dose makes the cure; Mother Gutter's barge, tied up where the children go by; the noodle deck; the tree the square was built round; the hut at the end
of the ferry steps; the washing stage, sheets by the dozen, in the only water for ten miles you could wash a sheet in.
What it's built of, and why: the fen.  Cypress posts, black boards, and the roofs are the reeds the town stands in, tied at the ridge; four houses and no two cut by the same thatcher.  The Infirmary and the Gym are the only ones that
could pay for timber, and say so.  The League's two are the League's two.
The one building nobody else has: the red shrine on legs, under the fall, where the dirty water first comes in.  It's older than Zenith.  People used to ask the water to be kind.  They still sweep it.
And over the barge, at the edge of the blue, Mother Gutter's own house, with the slate on the door.
Heights: 7 the foot of Zenith.  2 the Sump, blue and red and yellow.  1 the Settling, only the red.  0 the Clear."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
DOORS = {(19, 13): (9, 9), (36, 29): (2, 12)}                                                          # the reed-tea house behind the Center; Mother Gutter's.  The third line stood in the Gym's wall
SIGNS = {'Apothecary Cottage': (21, 14)}
WAIVE = {(5, 25)}                                                                                     # inside the Mart's front wall: a scene's people walk through it, and always did
W, H = 44, 40
d = Canvas(W, H, '~'); M = lambda *p: d.area('.', *p); G = lambda *p: d.area('`', *p)
# ---- what mud there is; and grass, once it's clean enough to grow
M((-1, -1), (45, -1), (45, 6), (28, 6), (28, 5), (18, 5), (18, 6), (13, 7), (13, 9), (5, 9), (3, 10), (2, 13), (-1, 14)); M((38, 5), (45, 5), (45, 13), (42, 14), (41, 11), (39, 9)); M((28, 5), (36, 5), (35, 8), (28, 8)); M((0, 22), (3, 22), (2, 26), (3, 29), (0, 30)); M((43, 24), (45, 24), (45, 34), (43, 33), (43, 29))
G((-1, 34), (1, 34), (2, 37), (5, 38), (6, 41), (-1, 41)); G((38, 39), (40, 37), (45, 36), (45, 41), (37, 41))
d.area('%', (-1, 31), (14, 31), (14, 37), (34, 37), (34, 35), (45, 35), (45, 41), (-1, 41), on='~')
COVER = d.text()
MUD = [[K.P1('cv_mud0'), K.P1('cv_mud1')], [K.P1('cv_mud2'), K.P1('cv_mud3')]]
h = Sketch(W, H, 58, rock('moss'), "0-39| 0", COVER, dict(f=[5638, 5650, 5646]), water=('auto', 'Sea Cave', 'pf'), pond=('auto', 'Cave Pool', 'pf'), steps='moss', ground=MUD, shade='n')
for i in range(5): edge(h, 7 - i, (0, 1 + i), (12, i), (29, 1 + i), (37 + (i > 2), 2 + i), (40 - i // 2 + i, 5 + i))
edge(h, 2, (0, 23), (3, 22), (27, 22), (30, 23), (40, 23), (42, 24)); edge(h, 1, (0, 30), (14, 36), (34, 34), (41, 34))
h.settle(); h.rocky |= h.ht == 7; at = h.roles(); Y, X = np.mgrid[0:H, 0:W]
# ---- where it falls; the rest of every dam is two thick, and shut
F = h.box(24, 0, 27, 4) | h.box(18, 22, 25, 22) | h.box(8, 30, 12, 30) | h.box(15, 36, 18, 36) | h.box(29, 36, 32, 36) | h.box(35, 34, 39, 34)
dam = np.zeros((H, W), bool)
for x, y in at: dam[y, x] = True
up, left, right = (np.zeros_like(dam) for _ in range(3)); up[:-1] = dam[1:]; left[:, 1:] = dam[:, :-1]; right[:, :-1] = dam[:, 1:]
h.wet &= ~(dam | (Y > 8) & (up | left | right)); h.wet |= F | np.roll(F, -1, 0) & (Y > 8) | np.roll(F, 1, 0)
# ---- the three colours.  Blue goes west and stops at the pump by the Mart; yellow goes to the Infirmary's wheel; red goes on, under the square and down the falls, as far as the pump in the market
def band(*runs):
    m = Canvas(W, H, '.')
    for w, *p in runs: m.run('x', w, *p)
    return m.g == 'x'
red = band((3, (26, 4), (26, 12), (26, 17), (24, 21), (21, 23), (20, 25), (22, 28), (24, 33))); yel = band((3, (28, 4), (28, 9), (30, 12)), (3, (36, 8), (38, 11), (40, 15))) & ~red
h.dyes = {'b': (band((4, (24, 5), (22, 7), (18, 7), (17, 12), (12, 15), (6, 17), (1, 16)), (4, (12, 14), (12, 19), (12, 22)), (3, (1, 14), (1, 20))) & ~red & ~yel), 'r': red, 'y': yel}
# ---- the streets: black boards, on posts
decks = [(13, 5, 17, 8), (12, 8, 16, 10), (13, 11, 16, 18),                                            # down from the lift
         (6, 10, 11, 10), (6, 11, 10, 15), (1, 13, 5, 15),                                             # the row behind the Center, the boards it stands on, Mother Gutter's front step
         (4, 16, 10, 17), (3, 18, 11, 18), (3, 19, 17, 21), (18, 18, 27, 21), (20, 16, 27, 17),        # Lift Street and the square
         (17, 8, 23, 13), (18, 14, 24, 15), (28, 12, 37, 14), (27, 14, 38, 15), (39, 15, 41, 15),      # the cottage; the Infirmary's porch
          (28, 16, 43, 18), (28, 19, 29, 21), (30, 20, 43, 21),                                        # the causeway, and the lane at the back of the Gym
         (3, 22, 9, 29), (10, 22, 14, 22), (14, 22, 16, 25), (10, 25, 16, 29), (26, 22, 27, 28), (28, 25, 28, 27), (29, 22, 39, 30), (41, 22, 42, 31), (5, 30, 6, 30),          # the ways down
         (17, 28, 27, 31), (14, 30, 17, 35), (18, 32, 28, 32), (18, 34, 33, 35), (18, 33, 20, 33), (25, 33, 28, 33), (29, 31, 40, 33),              # Sweet Market, the lower walk, the front of the Gym
         (2, 35, 13, 36), (7, 33, 13, 34), (20, 36, 22, 39), (24, 38, 27, 39)]                          # the ferry steps, the pier, the washing stage
on = np.zeros((H, W), bool)
for x0, y0, x1, y1 in decks: on[y0:y1 + 1, x0:x1 + 1] = True; h.clear(x0, y0, x1, y1); h.boards.append((x0, y0, x1, y1, 'pier'))
for x0, y0, x1, y1 in decks:
    h.raws += [(z, x, y, K.P1('N_f%d' % ((x + y) % 4)) if z == 0 else 0) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1, 2)]
    if y1 < H - 1: h.raws += [(2, x, y1 + 1, K.P1('pr_leg%d' % (0 if x == x0 else 2 if x == x1 else 1))) for x in range(x0, x1 + 1) if not on[y1 + 1, x]]
for x0, y0, x1, y1, t in ((26, 22, 27, 28, 'bw_h'), (41, 22, 42, 31, 'bw_h'), (20, 36, 22, 39, 'bw_h'), (14, 23, 16, 25, 'bw_h'), (21, 14, 23, 16, 'bw_h'), (24, 38, 27, 39, 'bw_v'), (8, 33, 9, 34, 'bw_h'), (30, 34, 32, 35, 'bw_h')):          # the small ways, and what's been mended, in pale plank
    h.raws += [(z, x, y, RC.vauto('pf', 'Cave Pool' if y > 35 else 'Sea Cave', 0) if z == 0 else K.P1(t)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) for z in (0, 1)]
for n, x, y in (('ap_pc', 8, 15), ('hg59', 9, 9), ('hg56', 2, 12), ('hg61', 21, 14), ('gl_ell', 31, 11), ('ap_shop', 6, 26), ('sh_big', 37, 29), ('hg60', 3, 34)): h.house(n, x, y)
h.put('dp81', 19, 3); h.knock = [(21, 14), (3, 34)]                                                     # two doors that are signs: they don't open
# ---- things
for n, x, y in (('lm_lift', 15, 2), ('pf_wlamp', 17, 5), ('hb_barrel2', 13, 11), ('hb_keg', 11, 9), ('hb_keg', 5, 13), ('pf_p_laundry', 1, 14), ('pf_signpost', 15, 18), ('pf_signpost', 18, 17), ('pf_signpost', 29, 14), ('hb_keg', 28, 14), ('hb_keg', 26, 18),
                ('wr_pal_h', 24, 14), ('wr_pal_v', 28, 5), ('wr_pal_v', 28, 6), ('wr_pal_v', 28, 7), ('wr_pal_v', 28, 8), ('hb_barrel2', 23, 7), ('hb_boxes', 13, 14),                                       # leeches, by the barrel
                ('eb_wheel0', 39, 11), ('hb_crane', 40, 6), ('hb_boxes', 42, 11), ('pf_wlamp', 43, 13), ('hb_boat1', 0, 19), ('hb_boat4', 0, 16),            # Mother Gutter's
                ('hb_barrels', 3, 18), ('pf_wlamp', 9, 16), ('hb_boxes', 9, 26), ('hb_barrel2', 4, 25), ('hb_keg', 9, 23),
                ('cv_pump', 10, 22), ('df_sluice', 14, 21), ('lm_noodles', 11, 25), ('pf_lantern', 10, 24), ('hb_keg', 13, 27), ('hb_keg', 16, 27), ('hb_keg', 10, 28),                                                     # the pump that takes the blue; noodles
                ('pf_stall0', 18, 30), ('pf_stall1', 22, 30), ('pf_stall2', 25, 30), ('cv_pump', 26, 34), ('df_sluice', 24, 33), ('hb_barrels', 38, 13),                                            # Sweet Market; the pump that takes the red
                ('pf_wlamp', 7, 31), ('pf_wlamp', 11, 31), ('pf_wlamp', 14, 34), ('hb_rope', 9, 36), ('hb_boat2', 7, 38), ('hb_boat3', 14, 38), ('hb_boat1', 34, 37), ('hb_posts2', 17, 38),                      # the ferry steps
                ('gw_rack', 24, 37), ('hb_washline', 29, 38), ('pf_wlamp', 19, 34), ('pf_wlamp', 33, 33)): h.put(n, x, y)
for x0, x1, y in ((18, 25, 22), (15, 18, 36), (28, 33, 36), (8, 12, 30), (35, 39, 34), (30, 40, 19), (10, 16, 18), (17, 25, 28), (28, 37, 16)):                                                                                   # lights under the edge of the boards, over the falls
    for x in range(x0, x1 + 1): h.tile('pf_lstring%d' % (x % 3), (x, y))
for n, at_ in {'x_dead_char': ((22, 5),), 'x_dead_ash': ((29, 9), (1, 5)), 'nt_tree_purp': ((0, 24), (0, 28), (43, 26), (43, 30), (16, 16)), 'nt_olive': ((0, 36), (41, 37), (3, 38), (39, 38))}.items(): h.trees(n, *at_)
for n, at_ in {'nt_reed1': ((0, 13), (42, 14), (14, 31), (16, 37), (35, 38), (43, 34), (28, 37), (0, 33), (6, 37), (12, 38), (33, 37)), 'nt_lily': ((9, 32), (37, 36), (40, 35), (18, 39), (34, 35))}.items():
    for x, y in at_: h.put(n, x, y)
for x, y in ((3, 7), (5, 6), (40, 9), (42, 9), (2, 23), (43, 28), (1, 27)): h.tile('cv_fung%d' % ((x + y) % 2), (x, y))
for x, y in ((39, 9), (41, 8)): h.put('lm_junk%d' % (x % 3), x, y)
for x, y in ((23, 5), (28, 6), (12, 12)): h.put('lm_steam0', x, y)
# ---- who lives here
L = h.life
L('GRIMER', 26, 8, 'swims', [(26, 13)], why='in the red, right under the fall, where it is freshest'); L('KOFFING', 23, 6, 'flies', [(28, 5), (20, 7), (12, 5)], why='likes the air at this end'); L('TRUBBISH', 42, 10, 'grazes', why='going through what the crane drops'); L('CROAGUNK', 22, 8, face='right', why='hired to stand by the leeches; it is what they were going to be used against')
L('MUNNA', 33, 6, 'flies', [(38, 8), (36, 5)], why='at the back windows of the Quiet Ward, getting fat'); L('COMFEY', 35, 15, face='down', why='does the porch in the mornings, for those who can sit out'); L('MINCCINO', 34, 17, 'walks', [(30, 17)], face='left', why='sweeps the Infirmary\'s end of the causeway'); L('CINCCINO', 36, 17, face='left', why='looks at what it has missed')
L('MURKROW', 18, 21, 'bolts', why='on the square with something shiny') ; L('TYMPOLE', 19, 26, 'swims', [(18, 24)], why='keeps to the side the red does not come down'); L('TYMPOLE', 25, 24, 'swims', [(25, 26)], why='keeps to the other'); L('SALANDIT', 11, 27, face='up', why='lies under the noodle cart, where the fire is')
L('GULPIN', 20, 33, face='up', why='waits under the sweet stall.  First one is free'); L('STUNKY', 9, 28, 'grazes', why='the Mart keeps it, and nobody else will'); L('ESPURR', 40, 21, face='up', why='sits at the back of the Gym and looks at the causeway')
L('HERDIER', 3, 36, 'sleeps', why='across the door of the hut: four children, one dog'); L('LOTAD', 10, 32, 'swims', [(12, 32)], why='first thing in the town with a flower on it'); L('GOLDEEN', 37, 38, 'swims', [(41, 36)], why='you can see it from the walk, and that is the point of the town'); L('GOLDEEN', 36, 39, 'swims', [(38, 37)], why='and another')
L('MARILL', 24, 39, face='left', why='washing day'); L('AZURILL', 26, 39, face='up', why='helping'); L('DEWPIDER', 19, 37, 'swims', [(19, 39)], why='carries its own, and tops it up here')
# ---- the Gym's stamp comes with flower beds.  They don't grow here
_paint = h.paint
def paint():
    L = _paint()
    for x, y in ((29, 32), (30, 31), (30, 32), (34, 32), (35, 32)): L[0, y, x], L[1, y, x], L[2, y, x] = K.P1('N_f%d' % ((x + y) % 4)), 0, 0
    return L
h.paint = paint
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
