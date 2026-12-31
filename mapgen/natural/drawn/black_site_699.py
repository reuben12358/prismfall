"""The Directorate's Black Site (699).

ONE SENTENCE   There was a lake under the roots that nobody knew about, so they bolted five steel rooms on to it and kept in them whatever they couldn't explain.
THE BIG THING  The lake.  It's what the place was cooled by, until it went that colour, and it's what it's locked with: no room touches another, the walks between them come and go, and nothing will swim in it.  The rooms are ruled with a ruler and the cave isn't, and
               it's starting to come in.
HOW THEY BUILD (the same people built the Unfiled Vault, 976)   In halves.  Steel floor, steel wall, a stripe where you mustn't stand; on one side of a sheet of glass the thing, and on the other a desk to write
               it down at.  One lit line on the floor says where to go.  Stone is for the room the Director would see.
WHO            Few, and quiet.  What they made or altered; what they used on the others; and what's found its own way in from the dark since the staff left.  Nobody here is funny.
SMALL PLACES   1. the chapel, which is what it is, whatever the plan calls it: marble, one animal, and eighteen cradles round it for eighteen plates that never came   2. the four cells, and the desk that's got
               somebody at it   3. the tanks, and the one that's broken from the inside   4. the night shift, still going
               5. Room Six, which is on the plan
The puzzle's own parts are where they were: every square of water under a walk, every console, both sides of every gap."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(59, 55, 'x'); A = lambda k, *p, **o: d.area(k, *p, **o)
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the lake, which was here
A('~', (4, 10), (7, 5), (16, 4), (21, 5), (27, 3), (38, 4), (43, 7), (50, 6), (55, 9), (56, 15), (53, 20), (55, 27), (56, 36), (54, 43), (48, 47), (41, 49), (35, 48), (22, 48), (14, 47), (7, 45), (3, 40), (4, 32), (2, 26), (4, 18))
# ---- and the five rooms, which weren't: the hub and its way in; the tanks; the night shift; the one with the armour in it; the chapel
for x0, y0, x1, y1, w in ((19, 26, 39, 46, 23), (6, 22, 15, 40, 19), (43, 22, 52, 40, 19), (6, 9, 16, 16, 6), (20, 9, 38, 19, 6)): B('w', x0, w, x1, w + 2); B('.', x0, y0, x1, y1); B('w', x0, y1 + 1, x1, y1 + 2)
B('~', 9, 17, 11, 21); B('~', 28, 20, 30, 25); B('.', 25, 47, 33, 52); B('w', 25, 53, 33, 54); B('q', 21, 9, 37, 18)
COVER = d.text(); Q = [K.P1('Q_f%d' % i) for i in range(4)]
h = Sketch(59, 55, 60, rock('basalt'), "0-54| 0", COVER, {}, water=('auto', 'Cave Pool', 'pf'), steps='basalt', ground=[[Q[0], Q[3]], [Q[3], Q[0]]])
h.ridges = True; on = lambda k: np.isin(h.c, list(k)); cells = lambda k: [(int(x), int(y)) for y, x in np.argwhere(on(k))]
valley(h, 3, ~on('x')); h.rocky |= h.ht > 0
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
STONE = int(h.F['rock']['c'])
ink(0, STONE, *cells('x'))
# ---- the lake.  It has a rim where it meets rock and none where it meets steel, and it isn't water any more: there's no water tag on it, so nobody can swim round the walks
s = shapes(on('~.wq'))
for x, y in cells('~'): ink(0, STONE, (x, y)); ink(1, 'gd_flood_%02d' % s[y, x], (x, y))
# ---- steel: three rows of wall at the back of a room, two of its side where it stands in the water, with a rail
def wall(x0, x1, y):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'
        for j, r in enumerate(('lip', 'face', 'base')): ink(0, 'Q_mP', (x, y + j)); ink(1, 'Q_%s%s' % (r, e), (x, y + j)); ink(2, 0, (x, y + j))
def side(x0, x1, y):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'
        for j, r in enumerate(('face', 'base')): ink(0, 'Q_mP', (x, y + j)); ink(1, 'Q_%s%s' % (r, e), (x, y + j)); ink(2, 'qy_rail_' + e if j == 0 else 0, (x, y + j))
wall(6, 8, 19); wall(12, 15, 19); wall(43, 52, 19); wall(6, 16, 6); wall(20, 38, 6); wall(19, 27, 23); wall(31, 39, 23)
side(6, 15, 41); side(43, 52, 41); side(6, 8, 17); side(12, 16, 17); side(20, 27, 20); side(31, 38, 20); side(19, 24, 47); side(34, 39, 47); side(25, 33, 53)
# ---- the chapel's floor
for x, y in cells('q'): ink(0, 'lm_plaza%d' % ((x + y) % 2), (x, y))
# ---- the line: in at the airlock, up the middle, and off to either walk
ink(1, 'lm_strip_v_on', *[(29, y) for y in (*range(34, 53), 30, 31, 32, *range(26, 28), 19, 18, 17, 16)]); ink(1, 'lm_strip_h_on', *[(x, 33) for x in (*range(6, 16), *range(19, 40), *range(43, 53))]); ink(1, 'lm_strip_v_on', *[(10, y) for y in (22, 23, 24, 25, 26, 29, 30, 31, 32, 14, 15, 16)])
# ---- the puzzle's consoles, on the squares they were on
P(('lm_monitors', 25, 30), ('lm_monitors', 34, 30), ('lm_monitors', 9, 27), ('lm_monitors', 49, 27), ('lm_junction_on', 29, 29), ('lm_news', 26, 49))
# ---- the four cells.  Glass in front, a door at the side of each, and a desk; the fourth hasn't any glass
def glass(x0, x1, y): h.tile('mn_case_l', (x0, y)); h.tile('mn_case_r', (x1, y)); [h.tile('mn_case_m', (x, y)) for x in range(x0 + 1, x1)]
glass(20, 22, 28); glass(24, 25, 28); glass(32, 34, 28); P(*[('lm_rack', x, 26) for x in (19, 23, 26, 31, 35, 39)]); h.tile('lm_pdoor', (19, 28), (23, 28), (26, 28), (31, 28), (39, 28)); h.tile('lm_pdoor_open', (35, 28))
h.tile('mn_shards', (36, 29), (37, 29), (38, 30), (36, 28)); h.tile('L_rubble0', (37, 28)); P(('lm_desk', 20, 30), ('lm_desk', 22, 30), ('lm_desk', 31, 30), ('lm_desk', 37, 31)); h.tile('mn_chair_up', (23, 31), (31, 31)); h.tile('mn_dust1', (24, 27), (38, 27)); h.tile('mn_dust0', (21, 26), (33, 26))
# ---- what was written down: three aisles of it, and the trolley
P(*[('mn_books2', x, y) for x, y in ((33, 35), (35, 35), (37, 35), (33, 39), (37, 39), (35, 43), (37, 43))]); P(('lm_rack', 39, 35), ('lm_rack', 39, 39), ('lm_rack', 39, 43), ('hb_boxes2', 35, 39), ('hb_boxes', 31, 36), ('lm_table', 31, 40)); h.tile('pf_bill3', (32, 37), (34, 38), (36, 41), (33, 42)); h.tile('pf_bill0', (35, 38))
# ---- where they ate, and hung their coats up; one's still there
P(('lm_table', 21, 36), ('lm_table', 25, 36), ('lm_table', 23, 38), ('mn_coat', 19, 36), ('mn_deadplant', 27, 35), ('mn_umbrella', 19, 35)); h.tile('mn_chair_right', (20, 36), (24, 36), (22, 38)); h.tile('mn_chair_left', (22, 36), (26, 36), (24, 38)); h.tile('mn_dust2', (23, 36), (25, 39))
# ---- the clinic, two cots
P(('mn_sheet_sofa', 19, 43), ('mn_sheet_sofa', 22, 43), ('hb_boxes', 25, 43)); h.tile('lm_gearbox', (21, 43))
# ---- the way in
P(('lm_cam', 25, 47), ('lm_cam', 33, 47)); h.tile('lm_bollard', (27, 49), (31, 49)); h.tile('lm_alarm', (33, 52), (25, 52))
ink(2, 'cv_walllamp', (21, 24), (25, 24), (33, 24), (37, 24), (7, 20), (14, 20), (45, 20), (50, 20), (8, 7), (14, 7)); ink(2, 'lm_alarm_on', (23, 24), (35, 24), (48, 20))
# ---- the tanks: ten, and a desk to a pair.  The fifth on the right is on the floor, and whatever was in it went out by the rail
P(*[('cr_%s_t' % c, x, y) for c, x, y in (('clear', 6, 23), ('blue', 6, 26), ('clear', 6, 29), ('teal', 6, 35), ('clear', 6, 38), ('blue', 15, 23), ('clear', 15, 26), ('clear', 15, 29), ('blue', 15, 38))])
P(('lm_desk', 7, 25), ('lm_desk', 13, 25), ('lm_desk', 13, 29), ('lm_desk', 7, 36), ('lm_gen', 9, 36), ('lm_rack', 12, 36), ('lm_rack', 8, 22), ('lm_rack', 13, 22)); h.tile('cr_clear_c', (15, 36)); h.tile('mn_shards', (14, 36), (14, 37), (13, 37)); h.tile('lm_cables', (11, 38), (9, 39))
h.tile('wr_frost0', (7, 24), (14, 24), (7, 30), (14, 38), (13, 39)); h.tile('wr_frost1', (7, 27), (14, 27), (13, 38), (12, 40)); h.tile('wr_frost2', (7, 39), (14, 30), (12, 39), (11, 40))
# ---- the night shift: rows of desks, one screen
P(('lm_monitors', 43, 22), ('lm_monitors', 45, 22), ('lm_monitors', 49, 22), ('lm_monitors', 51, 22), ('lm_rack', 47, 22), ('lm_rack', 48, 22), *[('lm_desk', x, y) for x, y in ((43, 25), (46, 25), (51, 25), (43, 28), (43, 36), (46, 36), (51, 36), (43, 39), (46, 39), (51, 39))]); h.tile('mn_chair_up', (43, 26), (47, 26), (51, 26), (44, 29), (46, 37), (52, 37), (44, 40), (51, 40))
# ---- the one with the armour in it
P(('lm_vault', 10, 6), ('lm_monitors', 6, 9), ('lm_monitors', 15, 9), ('lm_rack', 8, 9), ('lm_rack', 14, 9), ('lm_case', 13, 12), ('lm_gen', 6, 13), ('lm_desk', 7, 11), ('hb_crates4', 13, 15)); h.tile('lm_cables', (9, 11), (8, 12), (12, 11))
# ---- the chapel: eighteen, in a horseshoe, and everybody who ever stood in here stood in the gap
P(*[('lm_cradle_cold', x, y) for x, y in ((22, 9), (24, 9), (26, 9), (32, 9), (34, 9), (36, 9), (21, 11), (21, 13), (21, 15), (37, 11), (37, 13), (37, 15), (23, 17), (25, 17), (27, 17), (31, 17), (33, 17), (35, 17))]); P(('lm_pillar', 20, 8), ('lm_pillar', 38, 8), ('lm_pillar', 20, 16), ('lm_pillar', 38, 16)); ink(2, 'lm_banner_w', (25, 6), (33, 6)); h.tile('mn_wax', (30, 13), (28, 13))
# ---- Room Six: this much of its back wall, four plates of its floor, and what came through the roof
for x, js in ((44, (1, 2)), (45, (0, 1, 2)), (46, (0, 1, 2)), (47, (1, 2)), (50, (2,)), (51, (1, 2)), (52, (0, 1, 2))):
    for j in js: ink(0, 'Q_mP', (x, 8 + j)); ink(1, 'Q_%s%s' % (('lip', 'face', 'base')[j], 'e' if x in (47, 52) else 'w' if x in (44, 50) else 'm'), (x, 8 + j)); ink(2, 0, (x, 8 + j))
for x, y in ((45, 11), (46, 11), (46, 12), (51, 11), (52, 11), (52, 12), (44, 15)): ink(0, 'Q_f0', (x, y)); ink(1, 0, (x, y)); ink(2, 505, (x, y))
P(('x_boulder_slate', 48, 9), ('x_boulder_slate', 47, 13), ('x_boulder_slate', 50, 13), ('x_boulder_slate', 53, 8), ('nt_stump_big', 48, 5), ('nt_log', 49, 12), ('hb_boxes2', 45, 14)); h.tile('nt_rocks_s0', (44, 13), (49, 15))
# ---- who's here
L = h.life
L('DITTO', 21, 27, 'stands', face='down', why="it was asked to be the animal in the north room, so that they could try things on it first. It's still being it, as near as it can remember")
L('KECLEON', 24, 27, 'stands', face='right', why='the label on this one says EMPTY')
L('CASTFORM', 33, 27, 'stands', face='down', why='the only thing they ever found that changes what it is and doesn\'t mind; they wanted to know how, and it could only show them')
L('WOBBUFFET', 37, 27, 'stands', face='down', why="the impact room. The glass has been gone for years. It hasn't come out")
L('BEHEEYEM', 20, 31, 'stands', face='up', why='at the desk, on the side of the glass where the desk is. It was never in the books, and nobody has liked to ask')
L('HYPNO', 21, 32, 'sleeps', face='right', why='put the rest of them under when the power was cut, and then there was nobody to put it under but itself')
L('GOLETT', 29, 48, 'walks', [(29, 35)], face='up', why='walks the line. It was told to until further notice')
L('PORYGON', 47, 27, 'stands', face='up', why='the night shift: writes a report every morning and files it'); L('PORYGON', 44, 37, 'stands', face='up', why='the night shift: reads the reports'); L('PORYGONZ', 49, 37, 'flies', [(50, 35), (48, 34), (45, 35)], face='left', why='was improved, by somebody who then left')
L('ARCTOZOLT', 13, 35, 'stands', face='down', why='came out of the broken tank. Two halves of two things, put together here by somebody who thought it would be stronger; it has had a cold ever since') 
L('CLAYDOL', 35, 13, 'stands', face='left', why='was dug up and brought here to see if it would know the animal for what it was meant to be. It hasn\'t looked away from it since')
L('JOLTIK', 9, 35, 'stands', face='left', why='on the pump, drinking'); L('JOLTIK', 8, 13, 'stands', face='left', why='on the other one'); L('MAGNEMITE', 36, 32, 'flies', [(33, 32), (33, 29)], face='left', why='comes back to the breakers whenever somebody turns them on')
L('WOOBAT', 50, 6, 'flies', [(44, 10), (41, 16), (53, 15)], face='left', why='lives in Room Six, and was here first'); L('WOOBAT', 42, 12, 'flies', [(49, 16), (54, 11), (46, 7)], face='right', why='the same')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
