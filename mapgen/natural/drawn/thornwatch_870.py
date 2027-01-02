"""Thornwatch (870).
What you'd tell a friend: the border goes up the middle of the street.  It's a hedge.  It stops at the hall's front step and starts again behind the chimney, because the hall was there first; so it's half one country and half the
    other, and you can see the join.
The one big thing: the line.  Grass, brown rock, red trees and copper roofs on Elowen's side; burnt ground, black rock, black trees and red roofs on Ashkaar's.  Two roads in, side by side, and you choose at the gate.
What they live on: charcoal one way and nails the other, through a hole in the hedge.
What's hung out: Elowen's washing, and Ashkaar's bells.
Where everyone passes: the hole.
What's behind the houses: the other cliff, and the wood.
Where it gives up: the stakes both sides put out for each other, which have peas up them.
Small places: the bell with its foot in both; the board game on the hall's step; the charcoal clamp; the foundry yard; two captains' tents that each look at the other one.
Heights: 0 the market, 4 the street, 8 the bell.
WHAT IT IS BUILT OF (Flint, 2027-01-02).  Whatever's on that side.  Elowen builds in boards and shingles, Ashkaar in clay and red tile, and neither would be seen dead under the other one's roof.  The gate's two towers are the one thing
they ever ordered together: one white, off the Queen's hill, and one tan, off the march, and the tan one's a course higher.  They measured.
NOBODY ELSE HAS the Garrison Hall.  It was one house.  The line went through the chimney, and the week after that Ashkaar pulled its half down and put it up again in clay, with its own front door.  The chimney's Elowen's and it's in
Ashkaar, and both of them use it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P = K.P1

d = Canvas(48, 40, '#')
# ---- the bell's terrace, the street, the market, the road in
d.area('.', (3, 9), (6, 6), (14, 5), (20, 3), (28, 3), (34, 5), (40, 5), (43, 8), (42, 14), (3, 14)); d.area('.', (2, 16), (10, 15), (38, 15), (44, 15), (49, 17), (49, 30), (38, 30), (9, 30), (3, 27)); d.area('.', (2, 31), (8, 30), (42, 30), (46, 32), (45, 37), (38, 38), (27, 41), (20, 41), (10, 38), (3, 36))
# ---- the way in, which is Elowen's lane on one side and Ashkaar's paving on the other
W = lambda w, *p: d.run('_', w, *p, on='.')
W(3, (22.5, 41), (22, 36), (15, 33.5), (6, 33.5)); W(3, (11.5, 33), (11.5, 24)); W(3, (12, 25), (23.5, 25.5)); W(3, (16.5, 25), (16.5, 9)); W(2, (17, 9), (23, 9)); W(3, (17, 33.5), (23, 32.5))
E = lambda w, *p: d.run('=', w, *p, on='._')
E(3, (25.5, 41), (26, 36), (31, 34), (38, 34.5)); E(3, (34.5, 34), (34.5, 25)); E(3, (25.5, 25.5), (40, 24.5), (49, 22.5)); E(4, (43, 20.5), (49, 20.5)); E(3, (30.5, 24), (30.5, 9)); E(2, (25, 9), (31, 9)); E(2, (25, 33), (31, 33)); d.area('=', (35, 19), (42, 19), (43, 26), (35, 26), on='.')
for y0, y1 in ((8, 10), (24, 28), (32, 40)): d.g[y0:y1, 24:28][d.g[y0:y1, 24:28] == '_'] = '='; d.g[y0:y1, 20:24][d.g[y0:y1, 20:24] == '='] = '_'
G = lambda k, *p: d.area(k, *p, on='.')
G('r', (3, 8), (8, 6), (9, 9), (5, 12), (3, 12)); G('r', (2, 17), (7, 16), (7, 21), (3, 23)); G('r', (2, 34), (4, 34), (4, 38), (2, 38)); G('a', (36, 6), (42, 7), (42, 11), (38, 10)); G('a', (38, 31), (45, 32), (45, 37), (41, 36)); G('a', (36, 16), (42, 16), (41, 18), (36, 18)); G('a', (29, 37), (38, 36), (37, 38), (29, 39))
COVER = d.text()
KEY = dict(r='tg_red', a='tg_ash')
EAST = np.zeros((40, 48), bool); EAST[:, 24:] = True
G4 = [[P('L_f1'), P('L_f3')], [P('L_f0'), P('L_f2')]]
class Border(Sketch):
    def brush(self, L, ts):
        super().brush(L, ts); green, char = (4852, 4853, 4854), themes.TINT['hedge_char']                 # what grows in Ashkaar's wood is burnt as well
        for a, b in zip(green, char): L[:, :, 24:][L[:, :, 24:] == a] = b
        L[:, 22, 23] = L[1, 22, 23], L[2, 22, 23], 505                                                       # the hall's door is two sheets deep; it's drawn whole, and shut
h = Border(48, 40, 53, rock('brown'), "0-39| 0", COVER, KEY, wood=['nt_tree_red'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation'), ('street', 'iron')], steps='brown')
for i in range(4): edge(h, 8 - i, (0, 12 + i), (8 + i, 11 + i), (21 - i, 12 + i), (25 + i, 11 + i), (41 - i, 12 + i)); edge(h, 4 - i, (0, 25 + i), (9 - i, 26 + i), (20 - i, 27 + i), (28 + i, 26 + i), (43 - i, 28 + i))
h.settle(); h.wild &= np.isin(h.ht, (0, 4, 8)); w0 = h.wild.copy(); h.wild &= ~EAST; h.others = [(w0 & EAST, ['x_tree_char', 'x_pine_char', 'x_tree_char'])]
h.flight(15, 11, 3, 4, 'brown'); h.flight(29, 11, 3, 4, 'basalt'); h.flight(10, 26, 3, 4, 'brown'); h.flight(33, 26, 3, 4, 'basalt')
# ---- the far side of the line: black rock, burnt ground
R = h.roles(); B = rock('basalt')
h.raws += [(1, x, y, B['grass'][r]) for (x, y), r in R.items() if x >= 24 and not any(a <= x < a + w and b <= y < b + n for a, b, w, n, _ in h.flights)]
h.raws += [(0, int(x), int(y), G4[y % 2][x % 2]) for y, x in np.argwhere(EAST)]
# ---- the one hall, which was built before anybody drew the line
for q in (('gl_cot', 23, 22), ('ap_pcred', 12, 23), ('hg64', 33, 23)): h.house(*q)
h.put('tk5', 23, 17)                                                                            # Ashkaar's half, built up against the join
h.knock = [(25, 22), (33, 23)]
T = lambda n, *q: [h.tile(n, p) for p in q]
def put(*q):
    for n, x, y in q: h.put(n, x, y)
# ---- the hedge.  Ashkaar clips its side square, Elowen lets hers grow, and there's one hole
BUSH = [[[max(int(K.STAMPS['nt_shrub%d' % n]['layers'][k][j][i]) for k in range(3)) for i in (0, 1)] for j in (0, 1)] for n in (0, 1)]
def bush(n, x, y, z=2): h.raws.extend((z, x + i, y + j, BUSH[n][j][i]) for i in (0, 1) for j in (0, 1))
for y0, y1 in ((10, 16), (27, 32), (34, 36)):
    for y in range(y0, y1 - 1, 2): bush((y // 2) % 2, 23, y)
    for y in range(y0 + 1, y1 - 1, 2):                                                      # and another lot in the gaps, but not where it goes over the rock: the rock shows through there
        if not any((x, y + j) in R for x in (23, 24) for j in (0, 1)): bush((y // 2 + 1) % 2, 23, y, 1)
for n, x, y in ((0, 20, 5), (1, 20, 6), (1, 26, 5), (0, 21, 4), (1, 26, 6)): bush(n, x, y)
# ---- the bell
put(('vb_bell', 22, 5), ('pf_signpost', 20, 8), ('pf_beacon', 18, 5), ('pf_beacon', 29, 5))
put(('wr_tent_w', 9, 6), ('pf_logbench', 13, 9), ('fw_ban_e', 13, 6), ('wr_tent_r', 33, 6), ('wr_rack', 36, 7), ('wr_ban_ash', 32, 7), ('pf_logbench', 32, 10), ('hb_barrel', 12, 7), ('hb_boxes', 36, 9))
# ---- the hall's step, and the game: it's played on a plank bench with a leg in each country
put(('pf_logbench', 23, 26), ('fw_ban_e', 19, 22), ('wr_ban_ash', 32, 17), ('pf_planter0', 20, 23), ('pf_lantern', 18, 24))
# ---- Elowen's side of the street
put(('hb_washline', 4, 19), ('pf_pcsign', 9, 24), ('pf_well', 18, 17), ('hb_barrel2', 8, 21), ('nt_log', 5, 23), ('nt_log', 6, 24), ('pf_planter1', 14, 24), ('pf_planter2', 9, 16))
# ---- the foundry
put(('vb_rack', 37, 19), ('fw_brazier', 42, 19), ('hb_barrel2', 42, 22), ('cv_tools', 36, 25), ('hb_crates4', 37, 25), ('wr_rack', 36, 24) if 0 else ('wr_rack', 28, 15), ('hb_shed', 38, 15), ('fw_smoke_a', 34, 17), ('stt_tower_round', 44, 11), ('wr_ban_ash', 46, 16), ('wr_ban_ash', 45, 26)); T('L_rock0', (41, 23), (42, 24), (41, 24), (29, 22)); T('cv_cart', (40, 23)); T('wr_firering', (43, 17))
# ---- the gate: two towers, and one of them is lying about its height
for j, q in enumerate((0, 1, 2, 3, 2, 4, 5)):                                                       # Ashkaar's, and the course it has over the other one
    for c in (0, 1): h.bit('stt_tower_round', c, q, (29 + c, 33 + j))
put(('stw_tower_round', 16, 34), ('pf_signpost', 19, 36), ('fw_ban_e', 20, 37), ('wr_ban_ash', 27, 37))
# ---- charcoal over, nails back
put(('pf_stall2', 5, 31), ('wr_supply', 9, 31), ('nt_stump_big', 2, 30), ('fw_smoke_a', 3, 29), ('nt_log', 4, 35), ('nt_log', 6, 36), ('nt_log', 5, 37), ('hb_barrel', 14, 31), ('hb_boxes', 15, 31)); T('wr_sacks', (9, 35), (10, 35), (10, 36), (17, 31), (18, 31))
put(('pf_stall0', 30, 31), ('hb_crates4', 36, 31), ('hb_barrels', 43, 33), ('hb_keg', 36, 33), ('wr_picket', 39, 32), ('hb_barrel', 41, 33)); T('wr_sacks', (28, 31), (28, 30), (27, 30)); T('cv_tools', (40, 31))
# ---- the stakes
T('wr_stakes', (20, 31), (19, 35), (18, 36), (28, 35), (37, 36), (41, 35), (38, 38), (12, 36), (14, 37)); T('nt_fern0', (19, 31), (13, 36), (13, 37), (18, 35)); T('gr_clover0', (7, 8), (8, 18), (4, 26), (20, 34)); T('gr_clover1', (14, 7), (6, 18), (16, 30)); T('wr_ember0', (30, 7), (39, 21), (31, 36)); T('wr_ember2', (35, 10), (32, 17), (43, 34)); T('wr_ember1', (26, 17), (27, 12), (42, 19)); T('E_rubble0', (28, 25), (44, 24)); T('L_rubble0', (40, 16), (34, 37))
put(('x_boulder_earth', 1, 27), ('x_boulder_basalt', 41, 14), ('x_boulder_earth', 13, 15))
for n, x, y in (('nt_pine_red', 3, 9), ('nt_tree_red', 1, 18), ('nt_tree_red', 2, 23), ('nt_pine_red', 14, 7), ('x_pine_char', 38, 7), ('x_dead_char', 40, 9), ('x_pine_char', 33, 15), ('x_dead_char', 44, 32), ('x_pine_char', 42, 36)): h.tree(n, x, y)
# ---- who's here
L = h.life
L('LEAVANNY', 22, 9, 'stands', face='right', why='does Elowen\'s side: a stitch here and there, and lets it grow')
L('SCIZOR', 27, 10, 'stands', face='left', why='does Ashkaar\'s side. Square. Starts at the bell every morning, and by night it\'s grown')
L('BURMY', 21, 34, 'stands', face='right', why='out of the hedge, in leaves'); L('BURMY_2', 26, 31, 'stands', face='left', why='out of the same hedge, in rivets')
L('MACHOP', 11, 36, 'walks', [(19, 34), (22, 33), (27, 33), (33, 34)], face='right', why='charcoal over, nails back, and it isn\'t in either country\'s books')
L('LILLIPUP', 20, 32, 'walks', [(27, 32)], face='right', why='was born on that side and has its dinner on this'); L('HOUNDOUR', 28, 34, 'walks', [(28, 33), (20, 33)], face='left', why='the other way about')
L('SLOWBRO', 22, 26, 'stands', face='right', why='thinking'); L('TURTONATOR', 25, 26, 'stands', face='left', why='has made its move. That was in the spring')
L('STOUTLAND', 20, 25, 'sleeps', face='right', why='on duty, for Elowen'); L('HOUNDOOM', 27, 25, 'sleeps', face='left', why='on duty, for the Dominar')
L('MAGMAR', 39, 23, 'stands', face='up', why='brings them up to colour'); L('TORKOAL', 37, 23, 'sleeps', face='right', why='the bellows'); L('CARKOL', 43, 23, 'grazes', why='the fuel. It doesn\'t mind')
L('GOGOAT', 7, 35, 'stands', face='left', why='brings the wood down, and eats what\'s growing on it'); L('AXEW', 38, 36, 'stands', face='left', why='sharpening its tusks on the war'); L('CAPSAKID', 34, 36, 'bolts', face='up', why='is very nearly paid for')
L('SKIDDO', 5, 21, 'stands', face='up', why='at the washing')
L('SPEAROW', 15, 9, 'stands', face='right', why='watches the other tent'); L('MURKROW', 34, 10, 'stands', face='left', why='watches the other tent')
L('TALONFLAME', 30, 4, 'flies', [(42, 12), (38, 28), (24, 36), (8, 28), (6, 12), (18, 4)], face='right', why='round the whole of it, through both, and nobody has ever asked to see its papers')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
