"""The Smokestack Parade (811).  The idea: it's a street front with no street behind it.  Nine chimneys on a built terrace, a works in front of each, all facing you, and a processional road under them
as straight as a ruler, with three clocks to walk past.  Everything the works throw away goes the other way: one race of slag, corner to corner behind the parade's back, that nobody drew with a
ruler, and the road out has to cross it on a grating.  The ninth chimney's off at the end by itself and there's no works there: the paving stops short of it.  0 the parade, 4 the terrace.

Who lives here: it's the change of shift.  One gang comes off down the middle stair as the kettle's put on at the tea hut by the grating.
The small places: the fifth stack, where the Weezing breathes out and the only garden in the district has come up; the allotments behind the parade, on ground the race keeps warm; the loading yard,
the one gap in the front where you can see somebody working; and the end of the money, where the parade stops in a heap of its own paving under a chimney with swallows in it.

WHAT IT IS BUILT OF (Flint, 2027-01-02).  Cogsworth's people built it, so nothing on it was drawn for it.  Patent I worked, and Two and Three are Patent I again, brick for brick, barrel roof and all.  Four needed a store and got two.
Six and Seven are the canteen from town with the tables taken out.  Eight's One again, for luck.  The stacks are what they were proud of: round, brick, each a different height, and the Fifth is the only one you can walk round.
NOBODY ELSE HAS the row of them: nine stacks, eight smoking, over one long front.  And the arch at the town end, which is two more stacks with a lintel on, and was never lit."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(120, 64, '#'); R = lambda *p: d.area('.', *p)
# ---- the terrace: a row of works with three gaps in it
R((7, 13), (9, 10), (12, 8), (28, 8), (31, 6), (37, 7), (39, 8), (50, 8), (52, 3), (53, 2), (57, 2), (60, 7), (72, 8), (75, 8), (78, 7), (86, 8), (92, 9), (99, 8), (103, 2), (110, 1), (117, 4), (117, 13), (113, 19), (104, 22), (76, 23), (72, 21), (47, 21), (42, 23), (8, 23), (6, 16))
# ---- the parade, and the ground between it and the race
R((-1, 27), (6, 25), (40, 26), (50, 24), (70, 24), (80, 26), (104, 25), (112, 24), (117, 28), (117, 34), (112, 38), (106, 41), (96, 45), (84, 47), (76, 46), (64, 44), (54, 43), (44, 46), (34, 48), (22, 46), (12, 50), (4, 48), (4, 41), (8, 36), (-1, 35))
# ---- the way out
R((48, 48), (56, 45), (66, 46), (74, 49), (76, 53), (72, 58), (71, 62), (66, 63), (66, 65), (55, 65), (54, 60), (50, 57), (46, 52))
# ---- the slag race
d.run('~', 4, (122, 40), (112, 42), (104, 46), (92, 49), (80, 47), (70, 44), (58, 45), (48, 47), (40, 51), (28, 49), (18, 52), (8, 57), (-3, 58), off='')
# ---- the roads: the parade, three stairs, the founders' square, the terrace, and the way out to Cogsworth
d.run('_', 4, (-3, 32), (108, 32), off='~'); d.area('_', (108, 30), (114, 30), (114, 32), (112, 32), (112, 34), (108, 34)); d.run('_', 4, (20, 32), (20, 18), off='~'); d.run('_', 4, (58, 17), (58, 32), off='~'); d.run('_', 3, (58, 11), (58, 18), off='~'); d.run('_', 4, (96, 32), (96, 18), off='~'); d.run('_', 3, (12, 18), (104, 18), (108, 15), (108, 11), off='~')
d.area('_', (51, 33), (70, 33), (70, 36), (67, 39), (63, 41), (63, 43), (58, 43), (58, 41), (54, 39), (51, 36)); d.run('_', 5, (60, 40), (60, 66), off='~')
G = lambda k, *p: d.area(k, *p, on='.')
G('b', (102, 4), (110, 3), (116, 6), (116, 12), (110, 18), (111, 10), (104, 8)); G('r', (100, 9), (103, 7), (105, 10), (104, 14), (101, 15), (100, 13))
G('r', (0, 27), (8, 26), (17, 26), (15, 29), (0, 29)); G('b', (28, 26), (42, 26), (46, 25), (51, 26), (47, 28), (36, 29), (28, 28)); G('r', (64, 24), (72, 25), (80, 27), (88, 27), (86, 29), (70, 28), (64, 27)); G('b', (102, 26), (110, 25), (116, 28), (115, 30), (106, 29))
G('r', (3, 40), (6, 36), (16, 35), (18, 38), (15, 41), (18, 45), (17, 49), (8, 50), (3, 47)); G('b', (36, 40), (42, 36), (50, 38), (53, 42), (46, 45), (40, 48), (35, 47)); G('r', (72, 37), (83, 36), (88, 39), (87, 46), (78, 46), (70, 44)); G('b', (92, 41), (100, 37), (113, 35), (116, 37), (108, 41), (98, 45), (90, 47)); G('b', (46, 52), (50, 52), (51, 57), (49, 56)); G('r', (65, 47), (72, 48), (76, 52), (72, 56), (66, 54))
COVER = d.text()
KEY = dict(r='tg_rust', b='tg_ash')
G4 = [[K.P1('S_f1'), K.P1('S_f0')], [K.P1('S_f3'), K.P1('S_f1')]]
h = Sketch(120, 64, 61, rock('grey'), "0-63| 0", COVER, KEY, wood=['x_pine_ash', 'x_dead_char', 'x_pine_ash'], water=('auto', 'Magma', 'pf'), roads=[('street', 'iron')], steps='grey', shade='e', hedge='ash', ground=G4)
E = ((0, 23), (7, 22), (42, 22), (46, 20), (72, 20), (76, 22), (104, 22), (108, 20), (115, 18))
for i in range(4): edge(h, 4 - i, *[(x + (0 if x in (0, 7, 42, 104) else i if x in (76,) else -i if x == 46 else 0), y + i) for x, y in E])
mass(h, 4, 3, (-4, -4), (6, -4), (5, 4), (3, 12), (4, 19), (-4, 21)); mass(h, 4, 3, (100, -4), (124, -4), (124, 16), (119, 14), (120, 4), (112, 0))
h.wild &= (h.ht % 4 == 0) | (h.ht == 7) | (h.ht == 3); h.ridges = True; h.settle(); h.wet &= (h.c == '~') & (h.ht == 0)
for x, y in ((18, 22), (56, 20), (94, 22)): h.flight(x, y, 4, 4, 'grey')
grate(h, 57, 63, 42, 48)
# ---- the works, shoulder to shoulder in threes and twos, each with its stack behind the roof
def stack(x, y, rows, smoke=True):
    """a chimney: the mouth of it, as many courses as it's tall, and its foot where you can see it"""
    h.clear(x, y, x + 1, 12)
    for j, q in enumerate(rows):
        for c in (0, 1): h.bit('stt_tower_round', c, q, (x + c, y + j))
    if smoke: h.put('lm_steam0', x, y - 1, 9); h.put('lm_steam1', x, y - 3, 9); h.put('lm_steam0', x + 1, y - 2, 9)
for x, y in ((15, 6), (21, 5), (27, 7), (42, 6), (64, 6), (71, 5), (97, 6)): stack(x, y, (0, 1, 2, 3, 2, 3)[:11 - y + 1])
for n, x in (('hg77', 13), ('hg77', 19), ('hg77', 25), ('hg77', 92), ('hg77', 98)): h.put(n, x, 9)       # One, Two and Three; Eight, which takes two to keep it in coal
for x in (38, 43): h.put('vb_blue', x, 8)                                                                # Four, and the other half of Four
for x in (61, 68): h.put('ga20', x, 9)                                                                   # Six and Seven
h.knock = [(x + K.STAMPS[n]['door'][0], y + K.STAMPS[n]['door'][1]) for n, x, y in (('hg77', 13, 9), ('hg77', 19, 9), ('hg77', 25, 9), ('hg77', 92, 9), ('hg77', 98, 9), ('ga20', 61, 9), ('ga20', 68, 9))]
# ---- the fifth stack stands out in its own yard, and it's the only one that gives clean air: so there's a garden round it, that nobody planted
stack(54, 5, (0, 1, 2, 3, 2, 3, 4, 5), smoke=False); h.shades.append(Canvas(120, 64, '.').area('#', (52, 6), (57, 5), (61, 8), (61, 13), (59, 15), (52, 15), (50, 12), (50, 8)))
h.tree('tr_pink', 58, 7); h.tree('tr_oak', 50, 13); h.put('nt_shrub1', 52, 6); h.put('nt_azalea2', 59, 10); h.put('lm_bench', 53, 14)
for t, x, y in ((5638, 56, 8), (5650, 57, 8), (5646, 56, 9), (4939, 52, 9), (4941, 53, 10), (4939, 53, 12), (5639, 56, 11), (5630, 56, 13), (5642, 57, 13), (4838, 51, 9), (4838, 51, 10), (4838, 52, 10), (4838, 52, 8), (4838, 53, 8), (4838, 60, 13), (4838, 60, 12), (4838, 59, 12), (4838, 56, 6), (4838, 57, 6), (4838, 57, 7), (4838, 56, 7)): h.tile(t, (x, y))
h.put('lm_news', 56, 15); h.put('lm_news', 12, 15)                                                       # the founders' plaques, one to a yard gate and one to a door
# ---- the coal yard, between the third works and the fourth: one heap against the wood, and what's been got out of it
for n, x, y in (('x_boulder_basalt', 31, 7), ('x_boulder_basalt', 33, 7), ('x_boulder_basalt', 35, 7), ('x_boulder_basalt', 32, 8), ('x_boulder_basalt', 34, 8), ('x_boulder_basalt', 36, 9), ('x_boulder_basalt', 30, 9), ('cv_cart', 30, 13), ('cv_cart', 31, 13), ('cv_tools', 37, 12), ('hb_barrel2', 37, 13), ('lm_vent', 46, 36), ('lm_ladder', 54, 8)): h.put(n, x, y)
# ---- the loading yard, between the seventh and the eighth: rails from one door to the other and a crane over them
for x in range(75, 92): h.raws.append((1, x, 14, K.P1('cv_rail_h')))
for n, x, y in (('hb_crane', 80, 9), ('cv_cart', 82, 14), ('cv_cart', 83, 14), ('cv_cart', 90, 14), ('sh_crates', 84, 9), ('hb_crates4', 85, 12), ('hb_shed', 76, 9), ('cv_tools', 78, 11), ('hb_boxes', 87, 9), ('lm_gen', 90, 11), ('hb_barrel2', 89, 11)): h.put(n, x, y)
# ---- the ninth: no smoke, no works, no fire under it.  The paving on the parade below stops short of it too
stack(108, 3, (0, 1, 2, 3, 2, 3, 4, 5), smoke=False)
for n, x, y in (('pf_barricade', 113, 32), ('wr_sacks', 112, 34), ('wr_sacks', 113, 34), ('wr_sacks', 113, 33), ('wr_sandbags', 114, 30), ('wr_sandbags', 115, 30), ('wr_sandbags', 114, 31), ('wr_sandbags', 115, 31), ('hb_boxes', 116, 31), ('lm_arclamp_off', 115, 27), ('lm_arclamp_off', 111, 34), ('cv_cart', 116, 33)): h.put(n, x, y)
# ---- the parade: a pair of banners at the foot of each stair and a clock beside it, two founders on the square, fire at the four corners of the grating, lamps at the two ends
for x in (17, 22, 55, 60, 93, 98): h.put('lm_bannerlamp', x, 26)
for n, x, y in (('lm_clock', 24, 26), ('lm_clock', 61, 26), ('lm_clock', 92, 26), ('lm_arclamp', 4, 27), ('lm_arclamp', 4, 33), ('lm_arclamp', 50, 33), ('lm_arclamp', 70, 33), ('lm_statue', 53, 34), ('lm_statue', 66, 34), 
                ('lm_bannerlamp_w', 56, 38), ('lm_bannerlamp_w', 64, 38), ('fw_brazier', 56, 40), ('fw_brazier', 64, 40), ('fw_brazier', 56, 48), ('fw_brazier', 64, 48), ('pf_signpost', 8, 30), ('pf_signpost', 58, 30), ('pf_signpost', 57, 59),
                ('lm_bench', 32, 20), ('lm_bench', 35, 20), ('lm_bench', 88, 21)): h.put(n, x, y)
# ---- the archway into town
for x, c in zip(range(57, 64), (0, 1, 2, 2, 2, 3, 4)):
    h.bit('stt_bridge_land', 0, 0, (x, 54))
    for q in (0, 1, 2): h.bit('stt_arch_wide', c, q, (x, 55 + q))
for x in (55, 64): h.put('stt_tower_round', x, 53)
# ---- the allotments: three plots on the ground the race keeps warm, each with its fence, its shed and its own idea of a row
h.rail(19, 36, 25, 43, gaps=[(22, 43)]); h.rail(27, 38, 34, 46, gaps=[(30, 38)]); 
for n, x, y in (('hb_shed', 20, 37), ('hb_barrel2', 24, 37), ('hb_shed', 32, 39), ('hb_washline', 28, 35), ('cv_tools', 28, 39), ('hb_keg', 31, 41)): h.put(n, x, y)
for x, y in ((20, 41), (22, 41), (22, 39), (28, 41), (28, 43), (30, 43), (32, 43), (28, 45), (30, 45), (32, 45)): h.put('mn_trough_l', x, y); h.put('mn_trough_r', x + 1, y)
# ---- the tea hut
for n, x, y in (('lm_shelter', 51, 48), ('gl_tables', 50, 52), ('hb_cask', 54, 48), ('hb_barrel2', 50, 49)): h.put(n, x, y)
for x, y in ((8, 38), (5, 42), (38, 45), (46, 37), (87, 43), (111, 38), (101, 40), (73, 50), (9, 26), (45, 27), (70, 26), (109, 26), (103, 9), (113, 8), (110, 4)): h.tree('x_dead_char', x, y)
for x, y in ((3, 25), (35, 47), (55, 43), (89, 45), (105, 42), (66, 46)): h.put('x_boulder_basalt', x, y)             # clinker, along the race and at the foot of the wall
# ---- who lives here
S_ = 'off shift: down the middle stair in a line, the way they do every day'
h.life('GURDURR', 58, 19, 'walks', [(58, 29)], why=S_); h.life('TIMBURR', 57, 17, 'walks', [(57, 27)], why=S_); h.life('TIMBURR', 59, 16, 'walks', [(59, 26)], why=S_)
h.life('CONKELDURR', 52, 53, 'sleeps', face='left', why='first off, first to a table, first asleep at it'); h.life('TORKOAL', 54, 52, 'stands', face='right', why='the kettle at the tea hut stands on it')
h.life('KLINK', 25, 28, 'stands', face='down', why='keeps the first clock right'); h.life('KLINKLANG', 91, 28, 'sleeps', why='is supposed to keep the third clock right, which is why it runs late')
h.life('ODDISH', 52, 12, 'sleeps', why='came up in the clean air with the flowers and has not been moved'); h.life('CUTIEFLY', 57, 9, 'flies', [(53, 10), (55, 13), (59, 11)], why='there is nowhere else for it to go in the whole district')
h.life('COALOSSAL', 34, 11, 'sleeps', why='asleep against the heap; you take it for more of the heap'); h.life('ROLYCOLY', 32, 13, 'grazes', why='goes round and round the two empty carts')
h.life('COPPERAJAH', 77, 16, 'walks', [(90, 16)], why='shifts what the crane puts down, one works to the next'); h.life('CUFANT', 74, 16, 'walks', [(87, 16)], why='behind its mother, learning the round')
h.life('KOFFING', 30, 5, 'flies', [(24, 3), (15, 5), (37, 5)], why='does the rounds of the smoke')
W_ = 'nests in the ninth stack: it has never once been warm'
h.life('TAILLOW', 106, 6, 'flies', [(108, 4), (111, 7), (108, 10)], why=W_); h.life('TAILLOW', 111, 9, 'flies', [(108, 11), (105, 7), (108, 5)], why=W_)
Q_ = 'the rank: engines ticking over, waiting for whoever wants taking home'
h.life('REVAVROOM', 86, 35, 'stands', face='left', why=Q_); h.life('VAROOM', 89, 35, 'stands', face='left', why=Q_); h.life('VAROOM', 91, 35, 'stands', face='left', why=Q_)
h.life('UNFEZANT', 24, 44, 'stands', face='left', why='the old champion, home in the loft and not racing again'); h.life('TRANQUILL', 22, 35, 'flies', [(10, 42), (24, 48), (36, 41)], why='out for its hour round the allotments')
h.life('DIGGERSBY', 32, 37, 'stands', face='down', why='digs the second plot for half of what comes up; done for the day, looking at its rows over the fence')
if __name__ == '__main__':
    h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
