"""The Unfiled Vault (976).

ONE SENTENCE   The Directorate has a drawer for everything, and this is where it put what wouldn't go in a drawer.
THE BIG THING  The file room.  It used to be one floor, shelves from wall to wall, with these three rooms standing in the middle of it.  The world came apart here, and so did the floor: it's hanging in the
               dark in pieces, all of it still in order, and the three rooms and the walk between them are what's left to stand on.
HOW THEY BUILD (it's the same people as the Black Site, 699: same steel, same stripe, same line on the floor)   In halves.  Left of the line, the things.  Right of the line, what was written about them.  Stone
               is for the room the Director would see.
WHO            What nobody could decide about: is it one or six, is it a rock or the weather, is it occupied.  And the staff, who are the only ones who know where anything is.
SMALL PLACES   1. the window, where you handed it in   2. the belt, and what's been going round on it since it opened   3. the reading room: glass one side, shelves the other   4. the nineteenth cradle, with the other eighteen drawn up in front of it.  At the Black Site they stand round an animal.  Here they stand round a plate."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
d = Canvas(64, 64, 'v')
def B(k, x0, y0, x1, y1): d.g[y0:y1 + 1, x0:x1 + 1] = k
# ---- the core; the reading room; intake; the window; and the walk
B('.', 17, 5, 46, 15); B('.', 13, 24, 50, 34); B('.', 11, 42, 52, 51); B('.', 27, 54, 36, 60); B('.', 26, 61, 37, 62); B('.', 30, 16, 33, 23); B('.', 30, 35, 33, 41); B('.', 31, 52, 32, 53); B('q', 18, 6, 45, 14)
COVER = d.text(); Q = [K.P1('Q_f%d' % i) for i in range(4)]
h = Sketch(64, 64, 60, rock('basalt'), "0-63| 0", COVER, {}, steps='basalt', ground=[[Q[0], Q[3]], [Q[3], Q[0]]])
on = lambda k: np.isin(h.c, list(k)); cells = lambda k: [(int(x), int(y)) for y, x in np.argwhere(on(k))]
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, K.P1(t) if isinstance(t, str) else t))
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
for x, y in cells('v'): ink(0, 'lm_deep%d' % ((x * 7 + y * 3) % 6), (x, y)); ink(1, 505, (x, y)); ink(2, 0, (x, y))
def wall(x0, x1, y):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'
        for j, r in enumerate(('lip', 'face', 'base')): ink(0, 'Q_mP', (x, y + j)); ink(1, 'Q_%s%s' % (r, e), (x, y + j)); ink(2, 0, (x, y + j))
def side(x0, x1, y):
    for x in range(x0, x1 + 1):
        e = 'w' if x == x0 else 'e' if x == x1 else 'm'
        for j, r in enumerate(('face', 'base')): ink(0, 'Q_mP', (x, y + j)); ink(1, 'Q_%s%s' % (r, e), (x, y + j)); ink(2, 'qy_rail_' + e if j == 0 else 0, (x, y + j))
wall(17, 46, 2); side(17, 29, 16); side(34, 46, 16); wall(13, 29, 21); wall(34, 50, 21); side(13, 29, 35); side(34, 50, 35); wall(11, 29, 39); wall(34, 52, 39); side(11, 26, 52); side(37, 52, 52); wall(26, 30, 52); wall(33, 37, 52)
for x, y in cells('q'): ink(0, 'lm_plaza%d' % ((x + y) % 2), (x, y))
for x, y in ((29, 23), (34, 23), (29, 41), (34, 41)): ink(0, Q[0], (x, y)); ink(1, 0, (x, y)); ink(2, 0, (x, y))                 # you can get at the end posts of a gate, to read them
# ---- the line.  It runs from the pads to the gate they open, and from the four lamps to theirs
ink(1, 'lm_strip_v_on', *[(x, y) for x in (31, 32) for y in (*range(16, 22), *range(23, 32), *range(34, 40), *range(41, 62))]); ink(1, 'lm_strip_h_on', *[(x, 46) for x in (*range(19, 31), *range(33, 45))], *[(x, 29) for x in (*range(26, 31), *range(33, 38))])
# ---- the file room.  Each piece is some floor, and the torn edge underneath it; the shelves are still on the lines they stood on, right across, every eight squares, which is how you know it was one room
def torn(x0, y0, *rows):
    c = {(x0 + i, y0 + j) for j, r in enumerate(rows) for i, k in enumerate(r) if k == '#'}
    for x, y in c: ink(0, Q[(x + y) % 2 * 3], (x, y)); ink(1, 505, (x, y))
    for x, y in c:
        if (x, y + 1) not in c: ink(0, 'Q_mP', (x, y + 1)); ink(1, 'Q_face' + ('w' if (x - 1, y) not in c else 'e' if (x + 1, y) not in c else 'm'), (x, y + 1)); ink(2, 0, (x, y + 1))
torn(1, 4, '..#######...', '###########.', '.##########.', '..####.###..'); torn(9, 12, '######.', '.######', '.####..'); torn(0, 20, '######.....', '#########..', '########...', '..###......'); torn(2, 28, '..######.', '.########', '########.')
torn(0, 36, '####......', '########..', '#######...', '.##.......'); torn(3, 44, '.####.', '######', '.#####'); torn(1, 52, '..#######.', '##########', '.#########', '....####..'); torn(14, 60, '..####.', '#######', '.######')
torn(49, 4, '...######...', '.##########.', '###########.', '..#######...'); torn(54, 12, '..######', '########', '#######.'); torn(52, 20, '.#####......', '###########.', '..#########.'); torn(53, 28, '....####..', '..########', '.######...')
torn(54, 36, '########.', '#########', '.####.###'); torn(55, 44, '..###..', '######.', '.#####.'); torn(54, 52, '...######.', '##########', '.####.####', '..##......'); torn(41, 60, '######.....', '##########.', '..#####....')
for x, y in ((3, 5), (5, 5), (9, 5), (10, 13), (13, 13), (0, 21), (2, 21), (6, 21), (4, 29), (7, 29), (0, 37), (2, 37), (5, 37), (4, 45), (6, 45), (2, 53), (5, 53), (7, 53), (16, 61), (18, 61), (51, 5), (53, 5), (57, 5), (55, 13), (58, 13), (53, 21), (57, 21), (59, 21), (57, 29), (60, 29), (55, 37), (57, 37), (60, 37), (57, 45), (55, 53), (57, 53), (61, 53), (42, 61), (45, 61)): adrift(h, 'mn_books2', x, y)
# what fell off it, and hasn't landed
for n, x, y in (('mn_books2', 10, 33), ('mn_books2', 53, 33), ('mn_books', 14, 8), ('lm_desk', 4, 33), ('mn_chair_up', 6, 34), ('lm_desk', 58, 41), ('hb_boxes', 22, 55), ('hb_boxes2', 49, 8), ('lm_table', 9, 41), ('lm_sdoor', 45, 56), ('mn_coat', 9, 48), ('mn_globe', 60, 9), ('mn_chair_left', 55, 17), ('lm_cam', 3, 17), ('hb_boxes', 60, 33), ('mn_clock', 40, 55)): adrift(h, n, x, y)
for x, y, k in ((13, 5, 3), (15, 11, 0), (4, 11, 3), (8, 18, 3), (15, 19, 2), (11, 25, 3), (1, 33, 0), (8, 35, 3), (3, 41, 2), (8, 43, 3), (1, 49, 3), (13, 57, 3), (24, 58, 0), (21, 57, 3), (49, 10, 3), (52, 10, 2), (60, 17, 3), (51, 18, 0), (56, 26, 3), (62, 26, 3), (53, 34, 0), (62, 42, 3), (54, 43, 3), (53, 47, 2), (59, 50, 3), (50, 57, 3), (39, 58, 0), (47, 55, 3), (27, 19, 3), (22, 18, 0)): ink(2, 'pf_bill%d' % k, (x, y))
# ---- the window: you hand it in here
h.tile('lm_counter_l', (33, 56)); h.tile('lm_counter_m', (34, 56)); h.tile('lm_counter_r', (35, 56)); h.tile('lm_bars_l', (33, 55)); h.tile('lm_bars_m', (34, 55)); h.tile('lm_bars_r', (35, 55)); P(('fw_brazier', 28, 57), ('lm_cam', 27, 54), ('hb_boxes', 27, 59), ('lm_cam', 36, 58))
# ---- glass on the left of the line
def glass(x0, x1, y): h.tile('mn_case_l', (x0, y)); h.tile('mn_case_r', (x1, y)); [h.tile('mn_case_m', (x, y)) for x in range(x0 + 1, x1)]
for x, y in ((13, 44), (17, 44), (21, 44), (14, 26), (18, 26), (22, 26)): glass(x, x + 2, y)
P(*[('lm_rack', x, y) for x, y in ((12, 42), (16, 42), (20, 42), (24, 42), (13, 24), (17, 24), (21, 24), (25, 24))]); h.tile('lm_pdoor', (12, 44), (16, 44), (20, 44), (24, 44), (13, 26), (17, 26), (21, 26), (25, 26))
# the belt
ink(1, 'lm_strip_h', *[(x, 48) for x in range(14, 29)]); P(('hb_boxes', 21, 47), ('hb_boxes2', 25, 47), ('hb_crates4', 15, 51), ('hb_crates4', 21, 51), ('hb_boxes', 26, 50), ('hb_boxes', 11, 50))
P(('lm_case', 14, 31), ('lm_case', 18, 31), ('mn_plinth', 16, 29), ('mn_plinth', 20, 29), ('lm_ring', 24, 32))
# ---- paper on the right of it
P(*[('mn_books2', x, y) for x, y in ((36, 42), (38, 42), (40, 42), (45, 42), (47, 42), (49, 42), (36, 24), (38, 24), (40, 24), (42, 24), (44, 24), (46, 24))]); P(*[('lm_desk', x, 48) for x in (38, 41, 44, 48)], ('lm_table', 39, 31), ('lm_table', 42, 30), ('lm_table', 47, 31), ('hb_boxes2', 51, 44), ('mn_globe', 50, 24), ('lm_rack', 48, 24), ('mn_books2', 40, 33), ('mn_books2', 47, 33))
h.tile('mn_chair_up', (38, 49), (42, 49), (45, 49), (48, 49)); h.tile('mn_chair_right', (38, 31), (41, 30), (46, 31)); h.tile('mn_chair_left', (40, 31), (48, 31)); h.tile('pf_bill3', (40, 50), (46, 47), (37, 32), (45, 28)); h.tile('pf_bill0', (43, 50), (41, 28))
P(('lm_news', 31, 32))
ink(2, 'cv_walllamp', (16, 22), (24, 22), (39, 22), (47, 22), (14, 40), (24, 40), (39, 40), (49, 40), (22, 3), (41, 3)); ink(2, 'lm_alarm_on', (20, 22), (43, 22), (19, 40), (44, 40)); ink(2, 'lm_banner_w', (26, 2), (37, 2))
# ---- the core: eighteen, all cold, and the one that isn't
P(*[('lm_cradle_cold', x, 6) for x in (19, 21, 23, 25, 27, 36, 38, 40, 42, 44)], *[('lm_cradle_cold', x, 13) for x in (19, 21, 25, 27, 36, 38, 42, 44)], ('lm_vault', 30, 2), ('lm_core', 30, 5), ('lm_cradle_plate', 31, 10), ('lm_monitors', 36, 10))
# ---- who's here: left of the line
L = h.life
L('FALINKS', 14, 43, 'stands', face='down', why="signed in as one item. There's a form open about whether it's six"); L('EXEGGCUTE', 18, 43, 'stands', face='down', why='signed in as six, on one signature'); L('MAGNETON', 22, 43, 'stands', face='down', why='signed in as three, and has since asked to be amended')
L('DUNSPARCE', 14, 47, 'walks', [(19, 47)], face='right', why="has been going up and down beside the belt since it opened. Nobody could say what it was, so it never came off the end"); L('STUNFISK', 28, 50, 'sleeps', face='left', why='was filed, being flat. Came back')
L('MIMIKYU', 15, 25, 'stands', face='down', why='was under P for years, until somebody looked'); L('MINIOR', 19, 25, 'stands', face='down', why='filed under rocks, and then under weather'); L('SIGILYPH', 23, 25, 'stands', face='down', why='the label says NOT A BIRD, and nothing else')
L('SHEDINJA', 16, 33, 'stands', face='right', why='the form says occupied and the label says empty'); L('SPIRITOMB', 21, 33, 'stands', face='up', why='a hundred and eight entries, one drawer, and it wants them read out')
# and right of it
L('ALAKAZAM', 46, 50, 'stands', face='up', why="the clerk. Hasn't used the index in years; the index has been wrong for longer than that"); L('GULPIN', 41, 45, 'stands', face='up', why='has had K to M'); L('SHUCKLE', 43, 32, 'sleeps', face='left', why='holds the papers down')
L('DRAKLOAK', 38, 28, 'flies', [(47, 28), (46, 29), (39, 30)], face='right', why="fetches what's asked for, or something else that was near it"); L('ELGYEM', 24, 10, 'walks', [(28, 10)], face='right', why='counts the cradles. It gets nineteen, and starts again')
L('GOLURK', 32, 59, 'walks', [(32, 48)], face='up', why='walks the line, on the same orders as the small one at the Black Site'); L('BELDUM', 10, 10, 'flies', [(7, 19), (4, 26), (12, 18)], face='down', why='still puts things back on the shelf they came from, if the shelf is there'); L('BELDUM', 52, 26, 'flies', [(58, 18), (60, 25), (55, 34)], face='up', why='the other one')
# in the dark, wherever they've got to, and not in any order
L('UNOWN_9', 12, 10, 'flies', [(13, 16), (10, 17), (14, 11)], why='was on a page once'); L('UNOWN_23', 8, 24, 'flies', [(10, 27), (8, 25)], why='the same'); L('UNOWN_16', 21, 19, 'flies', [(24, 19), (19, 19)], why='the same')
L('UNOWN_6', 51, 11, 'flies', [(49, 15), (52, 17), (50, 12)], why='the same'); L('UNOWN_21', 54, 33, 'flies', [(52, 36), (57, 34)], why='the same'); L('UNOWN_1', 9, 50, 'flies', [(9, 53), (7, 50)], why='the same'); L('UNOWN_24', 51, 56, 'flies', [(49, 60), (45, 56)], why='the same')
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
