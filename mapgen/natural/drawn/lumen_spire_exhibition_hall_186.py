"""The Lumen Spire, the Exhibition Hall (186).
WHO BUILT IT   The same architect as the lobby, for dancing in.
WHAT IT'S FOR  The tenth year of light.  This is the preview; it opens properly tomorrow.
THE BIG THING  There's a tram on the top floor.  They've laid a street down in the ballroom, the first street in Lumen that was ever lit, with the cobbles and the rails and the lamp posts, and two of the shops.  The Lowlight's forty floors down
               and it's where all of this came from.  It's very clean and there's nobody in it.
THE PLAN       A ballroom with a street across it.  The street stops short of the walls, and there's the dance floor again.  The shops are only fronts.  Go round the end of the flower shop and it's bare boards and crates, and the Champion,
               who doesn't like parties.
WHAT STAYED    The Plate (13,5), which is a copy; the window on the shaft (26,8); the lift (27,14); and the floor everybody walks on, rows 10, 13 and 14.
The same house as 185, 198, 983, 940, 951, 952 and 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 29, 20
f = plan(W, H)
box(f, 'b', 1, 6, 9, 17); box(f, 'b', 10, 10, 26, 17); box(f, 'b', 11, 18, 15, 18); box(f, 'b', 12, 19, 14, 19)        # the dance floor, and the way in
box(f, 'r', 10, 5, 15, 9)                                                                                     # where the band would be: the Plate's got it
box(f, 'k', 17, 5, 22, 10)                                                                                    # round the back
box(f, 'b', 24, 9, 27, 13); f[9:14, 27] = ' '; f[13, 26] = ' '; box(f, 's', 26, 14, 26, 16); box(f, 's', 27, 15, 27, 16)     # the window; the lift
WAIVE = ((13, 5), (26, 13), (27, 13))                                                                                  # the Plate's got a table under it; and two of the people who come out of the lift start from inside it.  It's the lift shaft now; they walk through walls anyway
h = Sketch(W, H, 60, rock('chalk'), "0-19| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_parquet')); h.wild[:] = False
def curtain(x, j, n, left, right): return bit('wl_velvet', x % 5, 4 if j == 0 else 3) if j < 2 else bit('wl_cream', x % 5, 3)
papered(h, f, dict(b=('cream', ['fl_parquet'], 4), r=(curtain, ['fl_parquet'], 4), k=('taupewall', ['fl_plank'], 3), s=('steel', ['fl_tread'], 3)), 'wl_cream')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(t, w, n, x, y): [T(t + j * 8 + i, (x + i, y + j)) for j in range(n) for i in range(w)]
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE STREET: pavement, cobbles, pavement
h.raws += [(0, x, y, P1('fl_grey')) for x in range(2, 25) for y in (13, 14, 17) if f[y, x] != ' '] + [(0, x, y, P1('fl_crypt')) for x in range(2, 25) for y in (15, 16)]
T('cv_rail_h', *[(x, 16) for x in range(2, 25)])
def flat(name, x, y, r0, r1, w=5):
    """a shop front: the front of a shop and nothing else"""
    S = K.STAMPS[name]; h.raws.extend((1, x + i, y + r - r0, max(S['layers'][z][r][i] for z in range(3))) for r in range(r0, r1 + 1) for i in range(w) if max(S['layers'][z][r][i] for z in range(3)))
flat('dp57', 2, 10, 2, 5); flat('hg44', 17, 11, 2, 5)
solid(*[(x, y) for x in range(2, 7) for y in (10, 11, 12)], *[(x, y) for x in range(17, 22) for y in (11, 12, 13)])
P(('lamp_l', 7, 11), ('lamp_r', 16, 11), ('lm_shelter', 10, 12), ('lm_tram', 7, 15))                               # the stop, and the one that's always at it
P(('lm_planter3', 19, 17), ('pf_morris', 23, 11), ('lm_news', 15, 16)); T('mn_orchid', (2, 13), (22, 12)); block(4435, 2, 2, 2, 16); solid((2, 17), (3, 17))
# ================================ THE PLATE.  It's a copy.  It's got the best curtain in the building
T('lm_table', (13, 5)); T('lm_bars_l', (12, 5)); T('lm_bars_r', (14, 5)); P(('lm_arclamp', 10, 3), ('lm_arclamp', 15, 3))
# ================================ WHAT'S LEFT OF THE PARTY: a cloth, some plates, and everything that was on the dance floor, in the corner
def cloth(x, y, w):
    for i in range(w): k = 'w' if i == 0 else 'e' if i == w - 1 else ''; T('mn_dt_n' + k, (x + i, y)); T('mn_dt_s' + k, (x + i, y + 1))
cloth(5, 8, 3); T('mn_dt_plate', (5, 8), (7, 8)); T('mn_orchid', (6, 8)); P(('mn_window', 2, 3), ('mn_window', 4, 3), ('mn_window', 6, 3), ('mn_window', 8, 3), ('mn_sheet_piano', 1, 6)); T('mn_sconce', (1, 4), (9, 4)); T('mn_sheet_chair', (1, 9), (2, 9))
# ================================ ROUND THE BACK.  Nobody was going to look
P(('hb_boxes', 17, 8), ('lm_ladder', 18, 4), ('hb_boxes2', 17, 5), ('lm_arclamp_off', 20, 3), ('mn_dummy', 22, 4)); T('lm_junk0', (17, 10), (19, 5)); T('hb_rope', (18, 10))
# ================================ THE LIFT, AND THE WINDOW ON THE SHAFT
h.raws += [(0, 27, 14, bit('wo_steel', 2, 0)), (2, 27, 14, 0)]; T('lm_gearbox', (27, 13)); T('lm_junk0', (26, 16))
P(('lm_core', 24, 5), ('lm_viewer', 24, 9))
# ================================ who's here
L('LILLIPUP', 10, 14, face='down', why="it used to meet somebody off this tram, when it was a tram.  It's come up forty floors to go on doing it")
L('TRUBBISH', 23, 14, 'flies', [(23, 14)], face='left', why="came up in the lorry with the cobbles.  They washed everything else")
L('INDEEDEE', 8, 7, face='down', why="does the glasses.  Nobody's told it the party's tomorrow")
L('FLABEBE', 18, 12, 'flies', [(20, 12), (19, 11)], face='down', why="thought it was a flower shop")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
