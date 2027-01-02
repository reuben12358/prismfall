"""Breakwater Reach (970).

One sentence: they've been sawing up one shipwreck for a hundred years, from the middle outwards, and every plank of the town came out of her; each year there's a bit more town and a bit less ship.
The big thing: what's left of her.  Her stern is still there in the west and the two halves of her bow in the east, and between them only her ribs stand out of the sand, with the town in them.  The street's the last of her deck.
And the tide's out.  It goes out a very long way here: the boats have sat down, the pier stands on dry legs, and everybody who lives under the sea is waiting in a puddle.
What it's built of: her.  Every wall here is her planking and every roof is her deck, so it's one brown from end to end, low, and a bit crooked; the only stone in town is two chimneys.
What nobody else has: a house that is a ship, and the long house next to her ribs, where they mend the nets and all eat at one table.
Heights: 0 the sea bed and the town; 3 the headland that keeps the weather off, with a stair in three pieces up the front of it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.themes import patch
import render as RD
W, H = 64, 48
d = Canvas(W, H, '~'); A = d.area; P = lambda *p: Canvas(W, H, '.').area('#', *p)
# ---- the sea bed, and the banks that have come up out of the water further out, with the sea still between them
A('s', (9, 8), (24, 5), (44, 5), (56, 10), (60, 18), (60, 27), (57, 30), (59, 37), (56, 41), (47, 41), (40, 43), (28, 42), (18, 41), (8, 41), (5, 38), (3, 32), (5, 26), (4, 20), (5, 13))
A('_', (4, 13), (8, 12), (9, 20), (7, 26), (6, 33), (4, 39), (-1, 39), (-1, 29), (3, 27))
A('_', (6, 38), (19, 39), (29, 38), (36, 39), (44, 38), (51, 39), (58, 35), (61, 38), (57, 42), (48, 42), (41, 45), (35, 44), (26, 43), (17, 41), (9, 42))
A('_', (-1, 41), (6, 43), (14, 43), (22, 45), (28, 45), (31, 49), (-1, 49)); A('_', (43, 47), (49, 44), (58, 44), (65, 40), (65, 46), (57, 49), (45, 49)); A('_', (31, 41), (34, 41), (34, 46), (31, 46))
# ---- the headland
A('.', (25, -1), (40, -1), (41, 3), (47, 6), (55, 8), (60, 13), (61, 21), (58, 25), (53, 25), (52, 20), (50, 15), (45, 12), (40, 13), (38, 16), (28, 16), (26, 12), (20, 10), (12, 11), (8, 10), (9, 7), (15, 5), (22, 5), (25, 3))
# ---- what the sea forgot
A('%', (9, 13), (12, 12), (13, 15), (11, 17), (10, 20), (7, 20), (7, 17), on='s_'); A('%', (41, 40), (44, 39), (47, 41), (43, 42), on='s_'); A('%', (51, 38), (54, 38), (55, 40), (51, 40), on='s_')
A('%', (3, 44), (7, 44), (10, 46), (6, 47), (3, 46), on='s_')
# ---- where people walk
d.run('=', 2, (32, -1), (32, 4), (34, 9), on='.')
d.run('_', 2, (33, 29), (34, 24), (33, 19), (34, 16), on='s'); d.run('_', 2, (33, 21), (27, 24), (23, 25), on='s'); d.run('_', 2, (34, 19), (40, 18), (44, 18), on='s'); d.run('_', 2, (25, 16), (31, 18), (33, 19), on='s'); d.run('_', 2, (17, 18), (21, 16), (26, 16), on='s')
for y, a, b, k in ((38, 3, 6, '_'), (42, 4, 15, '_'), (40, 6, 7, '_'), (41, 5, 15, '_')): d.g[y, a:b] = np.where(d.g[y, a:b] == '~', k, d.g[y, a:b])
COVER = d.text() + '''
'''
h = Sketch(W, H, 65, rock('basalt'), "0-47| 0", COVER, dict(f=[5638, 5650, 5646], g='tg_ash'), water=('auto', 'Ocean', 'rejuvenation'), pond=('auto', 'Salt Lake', 'pf'), steps='basalt', sand='Sand shore_2', roads=(patch('cs_wet_'), ('auto', 'Gravel Spring', 'pf')))
h.sand |= h.c == '_'
land = np.isin(h.c, list('.=')); one = land.copy()
two_ = land & P((26, -1), (39, -1), (40, 4), (46, 7), (54, 9), (59, 14), (59, 20), (57, 23), (54, 23), (54, 18), (51, 13), (45, 10), (39, 11), (37, 13), (29, 13), (27, 10), (22, 9), (19, 8), (19, 6), (24, 6), (26, 4))
top = land & P((27, -1), (38, -1), (39, 5), (45, 8), (43, 9), (38, 9), (37, 10), (29, 10), (27, 7))
sq = np.ones((3, 3)); one = ND.binary_opening(one, sq); two_ = ND.binary_opening(two_ & one, sq); top = ND.binary_opening(top & two_, sq)
h.ht[one] = 1; h.ht[two_] = 2; h.ht[top] = 3; h.settle(); at = h.roles(); line = np.zeros((H, W), bool)
for x, y in at: line[y, x] = True
h.wet = np.isin(h.c, list('~%')) & ~line; h.green &= h.wet; h.rocky |= (h.ht > 0) & (h.ht < 3)
h.sand |= (h.c == '.') & (h.ht == 0) & ~line
sea = RC.vauto('rejuvenation', 'Ocean', 0); dry = RC.vauto('rejuvenation', 'Sand shore_2', 0); OUT = dict(n=(0, -1), s=(0, 1), w=(-1, 0), e=(1, 0), nw=(-1, -1), ne=(1, -1), sw=(-1, 1), se=(1, 1), inw=(-1, -1), ine=(1, -1), isw=(-1, 1), ise=(1, 1))
for (x, y), k in at.items():
    a, b = min(max(x + OUT[k][0], 0), W - 1), min(max(y + OUT[k][1], 0), H - 1)
    if (h.wet | h.sand)[b, a] and k not in ('n', 'ine', 'inw'): h.raws.append((0, x, y, sea if h.wet[b, a] else dry))
h.flight(33, 9, 2, 1, 'basalt'); h.flight(30, 12, 2, 1, 'basalt'); h.flight(33, 15, 2, 1, 'basalt')
# ---- her.  The stern as it was; the bow with its nose sawn off, so that the road can go out through it
G = {(x - 36, y - 48, 1 if z == 0 else 2): t for x, y, z, t in K.SHIP}; ROWS = [1, 2, 3, 4, 5, 6, 5, 6, 5, 6, 7, 8, 9, 10]; ts = RD.tilesets()[65]
def hull(ox, oy, frames, skip=()):
    for j, r in enumerate(ROWS):
        for i, c in enumerate(frames):
            if j in skip: continue
            lo, up = G.get((c, r, 1), 0), G.get((c, r, 2), 0)
            if 3 <= j <= 10 and 3 <= c <= 11: lo, up = G[3 + i % 3, 5 + j % 2, 1], 0                   # no hatches: one plain deck
            if up and lo and ts['passages'][up] & 15 != 15: up = 0                                       # the rigging went first
            if lo: h.raws += [(0, ox + i, oy + j, lo), (1, ox + i, oy + j, 0), (2, ox + i, oy + j, up)]
            elif up: h.raws.append((2, ox + i, oy + j, up))
hull(5, 25, [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 8, 9]); hull(53, 25, [14, 15, 16, 17, 18, 19, 20], skip=(4, 5, 6, 7, 8))
h.raws += [(0, x, y, G[3 + (x + y) % 3, 5 + y % 2, 1]) for x0, x1, y0, y1 in ((18, 52, 30, 32), (53, 57, 29, 33)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]; h.clear(18, 29, 59, 33)
DOWN = (22, 23, 28, 29, 31, 32, 33, 38, 39, 43, 44)
h.raws += [(2, x, 33, K.P1('pr_leg%d' % (0 if x == 18 or x - 1 in DOWN else 2 if x == 52 or x + 1 in DOWN else 1))) for x in range(18, 53) if x not in DOWN]; h.raws += [(2, x, 34, K.P1('pr_leg%d' % (i % 3))) for i, x in enumerate((60, 61, 62, 63))]
for x in (22, 28, 38, 43): h.porch(x, 33, 2, 1, 'wood')
h.planks(58, 29, 63, 33, 'pier'); h.planks(31, 33, 33, 47, 'pier')
# ---- her ribs, where they haven't been wanted yet
for x in (18, 20, 26, 31, 33, 45, 50): h.put('pf_whalebone', x, 24)
for x in (19, 20, 24, 26, 36, 37, 41, 43, 44, 47, 50): h.put('pf_whalebone', x, 36)
# ---- the town
for n, x, y in (('gl_emblem', 7, 26), ('gl_tables', 15, 29), ('pf_sigpole', 16, 26), ('hb_cask', 7, 33), ('hb_rope', 14, 35),                                   # the stern: her cabin's a tavern now
                ('gl_flat2', 20, 18), ('gl_shed', 27, 18), ('hb_plank', 19, 26), ('hb_plank', 20, 27), ('hb_plank', 19, 28), ('hb_boat3', 27, 27), ('hb_plank', 18, 35),                                   # the saw yard, against the end they're working on
                ('gl_ell', 35, 19), ('pf_p_net', 45, 20), ('pf_p_net', 47, 20), ('hb_fish', 46, 23), ('hb_barrel2', 34, 27),                                   # the net lofts
                ('gl_flat1', 41, 12), ('hb_washline', 46, 17), ('cs_pool_b', 47, 14),                                   # the medic, out of the wind
                ('gl_cot', 13, 9), ('cs_pool_c', 20, 11), ('wr_tripod', 12, 18), ('hb_boxes2', 21, 14),                                   # the annex
                ('wr_tower_wreck', 47, 26), ('wr_treb_broken', 50, 22), ('lm_junk1', 51, 26), ('lm_junk3', 48, 25),                                   # the Directorate's cutter, that didn't believe in the reef
                ('hb_wheelhouse', 34, 35), ('pf_beacon', 38, 34), ('pf_signpost', 28, 36), ('pf_stall1', 45, 34), ('hb_shed', 48, 34), ('hb_keg', 40, 36), ('hb_barrels', 29, 34), ('hb_dyeline', 24, 34),                                   # the quay
                ('pf_wlamp', 54, 26), ('pf_wlamp', 54, 33), ('vb_bell', 28, 4), ('pf_beacon', 55, 18), ('cv_nest', 51, 11), ('cv_nest', 53, 13), ('cv_nest', 22, 7), ('cv_nest', 56, 14),                                   # the gate through her bow, and her bell, that's rung when the tide turns
                ('hb_boat1', 24, 45), ('hb_boat2', 37, 40), ('hb_boat4', 34, 45), ('x_boulder_basalt', 5, 9), ('x_boulder_basalt', 3, 6), ('x_boulder_basalt', 61, 25)): h.put(n, x, y)
h.doorways = [(11, 30), (24, 22), (28, 22), (37, 25), (44, 16), (16, 16)]                                  # their doors, drawn and shut: nobody stands in a doorway with nothing behind it
h.trees('tr_pine', (36, 1), (38, 4))
# ---- the line the last tide got to, and what it left there
for n, x, y in (('cs_wrack0', 7, 25), ('cs_wrack2', 6, 27), ('cs_wrack1', 8, 23), ('cs_shell0', 9, 22), ('cs_wrack3', 17, 39), ('cs_wrack0', 20, 38), ('cs_shell1', 22, 39), ('cs_wrack1', 24, 38), ('cs_wrack2', 27, 38), ('cs_kelp0', 29, 38), ('cs_wrack0', 35, 39), ('cs_shell0', 36, 38), ('cs_wrack3', 39, 39), ('cs_wrack1', 42, 38), ('cs_wrack2', 47, 38), ('cs_shell1', 49, 39), ('cs_kelp1', 56, 37), ('cs_wrack0', 58, 36),
                ('cs_wrack2', 9, 11), ('cs_shell0', 6, 15), ('cs_wrockb0', 13, 15), ('cs_wrockb1', 6, 20), ('cs_wrockb0', 51, 18), ('cs_wrockb1', 50, 17), ('cs_wrockb0', 40, 43), ('cs_wrockb1', 55, 38), ('cs_shell1', 3, 34), ('cs_shell0', 11, 45), ('cs_wrack1', 14, 44)): h.tile(n, (x, y))
for i, (x, y) in enumerate(((2, 31), (3, 32), (1, 34), (2, 36), (5, 29), (9, 43), (12, 46), (13, 46), (17, 46), (20, 45), (22, 44), (18, 41), (21, 40), (25, 40), (26, 41), (35, 41), (40, 41), (39, 42), (48, 41), (50, 42), (53, 42), (57, 40), (52, 45), (54, 46), (56, 45), (59, 44), (61, 43), (47, 47), (7, 16 + 5), (5, 18))): h.tile('wr_ripple%d' % (i % 3), (x, y))
# ---- who lives here, and who's waiting for the water to come back
L = h.life
L('TIMBURR', 25, 29, 'walks', [(19, 29)], why='carries the boards to the shed, one at a time'); L('GURDURR', 24, 27, face='left', why='says how it should be stacked'); L('BIDOOF', 17, 28, face='right', why='has been told about the deck')
L('GLAMEOW', 11, 32, 'sleeps', why='on the tavern step'); L('OCTILLERY', 45, 29, face='left', why='has its eye on the fish table'); L('YAMPER', 36, 39, 'walks', [(45, 38)], why='after the gulls')
L('MUDSDALE', 16, 40, 'walks', [(29, 41)], why='pulls the shrimp net at low water'); L('SANDYGAST', 29, 40, face='down', why='somebody built it this morning and it has stayed'); L('WIGLETT', 47, 40, 'bolts', why='down its hole'); L('WIGLETT', 49, 41, 'bolts', why='down its hole'); L('WIGLETT', 50, 40, 'bolts', why='down its hole')
L('WIMPOD', 9, 40, 'bolts', why='lives under the stern'); L('WIMPOD', 11, 41, 'bolts', why='and so does this'); L('STARYU', 9, 16, 'swims', [(9, 18)], why='forgotten by the tide'); L('CLOYSTER', 52, 39, 'swims', [(53, 39)], why='shut until further notice'); L('CORSOLA', 43, 41, 'swims', [(44, 41)], why='in the best pool')
L('DWEBBLE', 49, 21, face='left', why='wears a brass lamp off the cutter'); L('BINACLE', 51, 20, face='down', why='holds on'); L('KLAWF', 37, 14, face='down', why='walks up and down the cliff as if it were flat')
L('WATTREL', 36, 7, face='right', why='waits for wind'); L('WATTREL', 56, 40, 'flies', [(61, 34), (59, 20), (53, 12)], why='has found some, and is taking a fish home'); L('SHARPEDO', 2, 12, 'swims', [(2, 23)], why='goes up and down, waiting for the tide')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
