"""Duneholt, the Terrace Bazaar (200).  The idea: the whole city is one flight of stairs, and the market's been on it so long that every step has its own trade.
The big thing: the steps.  Five of them, each as wide as the canyon, coming down on a slant from the palace road to the Sandgate.  They run together at the ends and drift apart in the middle, and the way up goes back and forth across
them.  Paperwork and the dead at the top, then carpets, then the market, then ice, then bread.
Where the water is: the cistern, in the middle of the middle step.  The wheels in the Quarter keep it filled, and it has a rung showing as well.  The nearer the water the dearer the pitch: spice at the edge of it, cloth behind that, pots
by the pottery, and at the bottom of the next step down a girl selling ice that's a puddle by noon.  Shade is the other thing worth money, so there's a sail over anything that can be slung from two houses.
Who's here: everybody's.  A Persian on the best carpet, a Goldeen in the cistern, a Donphan in the shafts, Aipom after the dates, the baker's Dachsbun and her pup against the warm wall, a Leavanny pegging out the weaver's linen, Drilbur
and one Cubone in the dig, and Lucario at the tombs, who isn't paid to stand there.
Small places: the carpet step.  The puddle, and Spheal asleep in the last of the ice.  The dig, with somebody's ribs coming up in it, over the gym that's underneath.  The rock-cut tombs at the end of the top street.
2 the lower street, level with the Sandgate; 3 the ice step; 4 the market; 5 the carpet step; 6 the top street; 8 the palace road; and rock up to A.

What it's built of: mud, with something slung over it.  Nobody in Duneholt finishes a roof, because a roof is where you put the cloth: green with patches if you're a potter, red if you're the weaver, yellow over the spice.  The oven is
the one that's fired right through, and it's gone the colour of the bread.  Up on the rock they can afford lime, and they're white.
Nobody else has: Sahar's dome.  It was a bath-house for the third Elector.  It's the only round thing in a city of steps, so everybody gives directions by it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
# ---- how high.  2 the lower street, level with the Sandgate; 3 the ice-seller's step; 4 the market; 5 the carpet step; 6 the top street; 8 the palace road; and the rock the city's cut into, up to B
U = Canvas(48, 44, '2')
e = lambda k, *p: U.area(k, *p)
e('3', (-2, -2), (50, -2), (50, 39), (45, 39), (45, 28), (37, 28), (37, 32), (32, 32), (32, 34), (29, 35), (27, 36), (20, 36), (20, 34), (16, 34), (14, 35), (13, 36), (13, 39), (-2, 39))
e('4', (-2, -2), (50, -2), (50, 38), (46, 38), (46, 27), (36, 27), (36, 29), (23, 29), (23, 30), (20, 30), (20, 29), (16, 29), (16, 31), (14, 32), (12, 34), (12, 38), (-2, 38))
e('5', (-2, -2), (50, -2), (50, 20), (47, 20), (46, 17), (45, 14), (39, 14), (38, 13), (34, 13), (34, 15), (28, 15), (28, 18), (21, 18), (21, 17), (15, 17), (15, 16), (4, 16), (3, 18), (2, 20), (-2, 20))
e('6', (-2, -2), (50, -2), (50, 19), (47, 19), (46, 16), (45, 13), (39, 13), (38, 12), (20, 12), (20, 14), (16, 14), (16, 15), (4, 15), (3, 17), (2, 19), (-2, 19))
e('5', (50, 26), (47, 26), (47, 37), (50, 37)); e('5', (-2, 24), (2, 24), (3, 27), (6, 28), (13, 28), (13, 31), (11, 33), (11, 37), (-2, 37))                             # the shoulder the Quarter's garden is on; the dig
e('6', (-2, 26), (1, 26), (2, 28), (3, 33), (2, 38), (-2, 46)); e('7', (-2, 27), (0, 27), (1, 30), (2, 33), (1, 38), (-2, 40))
e('7', (-2, -2), (50, -2), (50, 7), (44, 7), (42, 8), (33, 8), (29, 6), (27, 4), (4, 4), (3, 13), (2, 16), (1, 18), (-2, 18)); e('8', (-2, -2), (50, -2), (50, 5), (44, 5), (42, 7), (34, 7), (30, 5), (28, 3), (3, 3), (2, 12), (1, 15), (0, 17), (-2, 17))
e('9', (50, 4), (43, 4), (41, 6), (34, 6), (31, 4), (28.6, 2), (27, 1), (27, -2), (50, -2)); e('9', (-2, 16), (0, 14), (1, 11), (2, 3), (3, 1), (3, -2), (-2, -2)); e('A', (50, 3), (42, 3), (40, 5), (35, 5), (32, 3), (29, 1), (28, -2), (50, -2)); e('A', (-2, 12), (0, 11), (1, 3), (2, -2), (-2, -2))
e('3', (-2, 41), (21, 41), (22, 42), (22, 46), (-2, 46)); e('4', (-2, 42), (20, 42), (21, 43), (21, 46), (-2, 46)); e('5', (-2, 43), (20, 43), (20, 46), (-2, 46)); e('3', (26, 46), (26, 42), (27, 41), (50, 41), (50, 46)); e('4', (27, 46), (27, 43), (28, 42), (50, 42), (50, 46)); e('5', (28, 46), (28, 43), (50, 43), (50, 46))
hts = np.vectorize(lambda c: int(c, 16))(U.g)
# ---- what lies on it
d = Canvas(48, 44, '.')
Q = lambda *p: d.area('_', *p)
Q((4, -2), (22, -2), (22, 1), (4, 1)); Q((22, -2), (26, -2), (26, 8), (50, 8), (50, 11), (26, 11), (19, 11), (19, 13), (15, 13), (15, 14), (9, 14), (9, 12), (15, 12), (15, 11), (17, 11), (17, 9), (22, 9)); Q((23, 12), (26, 12), (26, 14), (28, 14), (28, 17), (26, 17), (25, 15), (23, 15))                       # the palace road, the top street, over the carpet step
Q((-2, 20), (4, 20), (4, 22), (21, 22), (21, 18), (28, 18), (28, 20), (50, 20), (50, 24), (36, 24), (34, 26), (29, 27), (21, 27), (20, 28), (17, 28), (17, 25), (4, 25), (4, 24), (-2, 24)); Q((35, 12), (37, 12), (37, 21), (35, 21))              # the market
Q((17, 29), (20, 29), (22, 31), (26, 33), (26, 35), (23, 35), (19, 32), (17, 31)); Q((22, 36), (26, 36), (26, 39), (33, 39), (39, 39), (39, 36), (43, 36), (43, 41), (26, 41), (26, 46), (22, 46), (22, 41), (6, 41), (6, 39), (22, 39))
d.area('~', (23, 21), (27, 21), (27, 24), (23, 24))
A = lambda k, *p: d.area(k, *p, on='.')
A('w', (3, 25), (6, 25), (7, 27), (4, 28)); A('w', (12, 31), (15, 29), (16, 30), (14, 32)); A('w', (14, 35), (19, 35), (18, 38), (14, 38)); A('w', (43, 11), (46, 11), (47, 15), (45, 15)); A('w', (28, 41), (32, 41), (32, 40), (28, 40)); A('w', (44, 38), (48, 39), (48, 41), (43, 41))
COVER = d.text(); DIRT = RC.vauto('rejuvenation', 'Dirt', 0)
KEY = dict(w='tg_straw', l='tg_lime')
h = Sketch(48, 44, 56, rock('sand'), '0-43| 0', COVER, KEY, water=('auto', 'Sea(Grass)', 'rejuvenation'), roads=[('street', 'warm')], steps='sand', shade='e', hedge='dry', ground=DIRT)
h.ht = hts; h.settle(); h.rocky |= (h.ht >= 7) | h.box(0, 41, 47, 43) & (h.ht > 2)
h.flight(22, 2, 4, 2, 'sand'); h.flight(23, 11, 3, 1, 'sand'); h.flight(35, 11, 2, 2, 'sand'); h.flight(26, 17, 2, 1, 'sand'); h.flight(17, 28, 3, 1, 'sand'); h.flight(23, 35, 3, 1, 'sand'); h.flight(8, 28, 2, 1, 'sand')
put = lambda *q: [h.put(n, x, y) for n, x, y in q]
ro = h.roles()
def patch(kind, x0, y0, x1, y1):                                                                    # one of the rectangular ground patches, with its edge
    m = np.zeros((44, 48), bool); m[y0:y1 + 1, x0:x1 + 1] = True; q = shapes(m, edge=False); h.raws += [(1, x, y, K.P1('%s%02d' % (kind, q[y, x]))) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if (x, y) not in ro]
def rug(c, x0, y0, w, n):
    for j in range(n):
        for i in range(w): h.tile('mn_rug%s_%s' % (c, (('n' if j == 0 else 's' if j == n - 1 else '') + ('w' if i == 0 else 'e' if i == w - 1 else '')) or 'c'), (x0 + i, y0 + j))
for n, x, y in (('ga28', 11, 11), ('ap_pcred', 9, 21), ('gl_martblue', 17, 21),                        # Sahar's dome
                ('td6', 31, 20), ('td0', 39, 19), ('hg85', 33, 38), ('td3', 41, 35)): h.house(n, x, y)  # the spice-broker; the potter, and the yard the jars stand in; the oven; the weaver
h.knock = [(15, 21), (16, 21), (18, 21), (31, 20), (39, 19), (33, 38), (41, 35)]
h.put('pf_minemouth', 35, 5); h.put('pf_minemouth', 7, 36); h.put('hg85', 36, -4); h.put('dp100', 41, -4)                                        # the tombs, the Dig; and the people who live up on the rock
ch = [K.P1('st_chalk%d' % k) for k in range(3)]; h.raws += [q for x in range(23, 27) for q in ((0, x, 21, DIRT), (1, x, 21, ch[0 if x == 23 else 2 if x == 26 else 1]), (2, x, 21, 505))]      # the cistern has a rung showing too
put(('pf_signpost', 20, 36), ('pf_signpost', 15, 10), ('pf_signpost', 21, 19), ('pf_signpost', 31, 8), ('pf_signpost', 39, 37),
    # the top street
    ('fw_brazier', 21, 4), ('fw_brazier', 26, 4), ('lm_pillar', 34, 5), ('lm_pillar', 38, 5), ('nr_col', 33, 7), ('nr_col', 39, 7), ('nr_colfall', 41, 7), ('pf_stonebench', 40, 10), ('mn_palm_big', 20, 7), ('mn_palm_big', 6, 9),
    ('wr_tent_bone', 17, 5), ('hb_boxes', 16, 8), ('hb_boxes2', 5, 6), ('cv_cart', 7, 6), ('pf_whalebone', 5, 8), ('pf_whalebone', 4, 9), ('pf_p_awning', 16, 9),
    # the carpet step
    ('mn_tea', 19, 15), ('hb_rugline2', 31, 12), ('pf_p_awning', 17, 13), ('pf_p_awning', 28, 11), ('mn_tea', 28, 13),
    # the market.  Spice and silk at the water, then cloth, then pots, then whatever's left
    ('wr_sacks', 24, 18), ('hb_keg', 22, 18), ('pf_stall3', 27, 24), ('pf_stall0', 23, 25), ('hb_barrels', 29, 25), ('hb_barrel2', 28, 26), ('pf_stall4', 37, 24), ('hb_tables', 40, 24),
    ('pf_p_awning', 35, 15), ('pf_p_awning', 35, 18), ('wr_sacks', 28, 19),
    ('pf_pcsign', 14, 20), ('pf_p_awning', 12, 18), ('pf_wagon', 10, 26), ('wr_supply', 14, 25), ('hb_boxes', 13, 26), ('fw_brazier', 3, 18), ('fw_brazier', 3, 24), ('hb_barrel2', 3, 25),
    # the ice step
    ('pf_stall1', 29, 30), ('hb_crates4', 24, 30), ('pf_sledge', 26, 31), ('hb_washline', 32, 29), ('pf_logbench', 21, 30), ('hb_washline', 41, 28), ('hb_dyeline', 37, 28), ('mn_palm_big', 46, 33), ('x_boulder_sandstone', 46, 25), ('pf_p_awning', 10, 23), ('pf_p_awning', 14, 23), ('lm_stall_c', 32, 24), ('x_boulder_sandstone', 33, 30),
    # the lower street
    ('hb_tables', 27, 37), ('hb_keg', 31, 36), ('hb_barrel', 32, 37), ('pf_lantern', 21, 37), ('pf_lantern', 26, 37), ('pf_lantern', 37, 34), ('wr_bonecart', 14, 36),
    # the Dig
    ('cv_frame', 3, 29), ('fw_brazier', 5, 38), ('fw_brazier', 12, 38), ('pf_whalebone', 8, 32), ('pf_whalebone', 9, 32), ('pf_whalebone', 10, 32), ('cv_cart', 4, 40), ('x_boulder_sandstone', 3, 38))
h.tile('cv_hole', (41, 38), (4, 30))
rug('G', 17, 14, 2, 2); rug('R', 21, 14, 2, 2); rug('B', 28, 12, 3, 2); rug('R', 7, 39, 3, 2)
patch('E_floorpatch_', 4, 32, 6, 34); patch('E_floorpatch_', 8, 30, 10, 33); patch('cs_wet_', 27, 32, 32, 33)
h.tile('fw_ice0', (28, 31)); h.tile('fw_ice1', (32, 31), (28, 30))
for n, *at in (('wr_bones0', (5, 33), (9, 31)), ('wr_bones1', (4, 34), (10, 30)), ('wr_ripple0', (0, 21), (1, 23), (45, 40)), ('wr_ripple1', (2, 20), (0, 23)), ('cv_rail_h', (3, 40), (5, 40), (6, 40), (7, 40))): h.tile(n, *at)
for n, x, y in (('nt_olive', 18, 3), ('nt_olive', 4, 4), ('x_tree_dry', 44, 12), ('x_dead_bone', 17, 36)): h.tree(n, x, y)
L = h.life
L('PERSIAN', 21, 15, 'sleeps', face='right', why='on the best carpet, which has been unsellable for a year'); L('TORKOAL', 27, 13, 'stands', face='right', why='keeps the carpet-seller\'s kettle hot')
L('LUCARIO', 34, 8, 'stands', face='down', why='stands at the tombs; nobody asked it to'); L('RIOLU', 33, 9, 'stands', face='down', why='learning to stand like that'); L('YAMASK', 41, 6, 'flies', path=[(38, 8), (43, 8)], face='left', why='lives there, or did')
L('KABUTO', 9, 13, 'grazes', face='right', why='woke up in the lab last week and is still looking for the sea')
L('GOLDEEN', 24, 23, 'swims', path=[(26, 22), (24, 22)], face='right', why='came up from the well in somebody\'s bucket')
L('AIPOM', 22, 26, 'stands', face='right', why='working out how to get at the dates'); L('AIPOM', 30, 24, 'stands', face='left', why='keeping the date-seller busy')
L('DONPHAN', 9, 27, 'stands', face='left', why='in the shafts since dawn, and the wagon isn\'t loaded'); L('MUDBRAY', 7, 26, 'grazes', face='right', why='hers, and in the way')
L('GOGOAT', 24, 38, 'walks', path=[(24, 33), (18, 30), (18, 26)], face='up', why='milk for the market, up from the lower street and down again')
L('SPHEAL', 27, 33, 'sleeps', face='left', why='asleep where the ice used to be'); L('SWINUB', 30, 32, 'stands', face='down', why='standing in the puddle, looking at it')
L('DACHSBUN', 35, 39, 'sleeps', face='left', why='against the bakery wall, because it\'s warm even before the embers are lit'); L('FIDOUGH', 34, 39, 'stands', face='up', why='hers, waiting for the first loaf')
L('LEAVANNY', 42, 37, 'stands', face='left', why='the weaver\'s; has just pegged out two lines of linen behind the house and is looking for the basket'); L('CUBONE', 7, 33, 'stands', face='right', why='sits by the ribs all day')
L('DRILBUR', 9, 30, 'stands', face='down', why='Sahar\'s, digging to a string line'); L('DRILBUR', 5, 32, 'stands', face='down', why='Sahar\'s, and off the line')
L('TAILLOW', 22, 16, 'flies', path=[(30, 14), (36, 20), (26, 25), (18, 24)], face='right', why='in and out under the sails'); L('TAILLOW', 38, 21, 'flies', path=[(30, 26), (20, 20), (30, 17)], face='left', why='after the other one')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
