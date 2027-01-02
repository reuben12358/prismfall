"""The Zenith Council Hall, the Council Chamber (197).
WHO BUILT IT   Six families who didn't trust each other, in AF 118.  It's older than the Spire.
WHAT IT'S FOR  Taking turns.  Now it's for having your motion put off.
THE BIG THING  Every bench has its own lamp, and you may speak when yours is lit.  They're all worked off one switch, and the switch is up on the Director's desk.  Five are lit.  House Sallow's is out, and it's been out since the spring.
THE PLAN       A horseshoe: three benches down each side, bowed out in the middle, and the Director across the top of it.  At the bottom, where the seventh would go, the carpet's been cut round a piece of bare floor.  They left it unbuilt
               on purpose.  It's where you come in, so it's where you stand.
WHO'S SPOILED IT   It was the same on both sides once.  Sallow's side has got nothing on the table.  The Directorate's side has run out of table.
WHAT STAYED    The desk (15,6), the two plaques on their stands (11,12) and (19,12), and three people."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 31, 23
f = plan(W, H)
for y, a, b in ((5, 11, 19), (6, 11, 19), (7, 7, 23), (8, 6, 24), (9, 5, 25), (10, 4, 26), (11, 3, 27), (12, 3, 27), (13, 3, 27), (14, 4, 26), (15, 5, 25), (16, 6, 24), (17, 6, 24), (18, 7, 23), (19, 8, 22), (20, 9, 21), (21, 14, 16), (22, 14, 16)): box(f, 'o', a, y, b, y)
box(f, 'd', 11, 5, 19, 7)                                                                                     # the Director's end
h = Sketch(W, H, 60, rock('chalk'), "0-22| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_oak')); h.wild[:] = False
papered(h, f, dict(o=('regency', ['fl_oak'], 2), d=('regency', ['fl_navy'], 3)), 'wl_regency')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
# ================================ THE CARPET, and the piece of floor nobody'll put a bench on
for y, a, b in ((9, 12, 18), (10, 11, 19), (11, 9, 21), (12, 9, 21), (13, 9, 21), (14, 9, 21), (15, 11, 19), (16, 11, 19), (17, 12, 18), (18, 12, 18)): h.raws += [(0, x, y, P1('fl_carpet')) for x in range(a, b + 1)]
h.raws += [(0, x, y, P1('fl_umber')) for x in (14, 15, 16) for y in (17, 18)]
# ================================ THE BENCHES
def bench(x, y, side, lit=True):
    """a table three long, three chairs, and a lamp"""
    for j, t in enumerate((3358, 3366, 3374)): T(t, (x, y + j)); T(t + 1, (x + 1, y + j))
    c = x - 1 if side == 'w' else x + 2; T('mn_chairR_' + ('right' if side == 'w' else 'left'), *[(c, y + j) for j in range(3)])
    P(('lm_arclamp' if lit else 'lm_arclamp_off', x - 2 if side == 'w' else x + 3, y))
bench(9, 7, 'w'); bench(6, 11, 'w', False); bench(9, 15, 'w'); bench(20, 7, 'e'); bench(23, 11, 'e'); bench(20, 15, 'e')
def on(x, y, what): T(what, (x, y))                                                                            # something put down on a table: the table's under it, and it's solid
PAPER, TRAY = 15714, 2861
on(9, 7, 'mn_dt_plate'); on(10, 8, PAPER); on(9, 9, 'mn_dt_cand')                                              # Halcyon: lunch
on(10, 15, 'mn_globe'); on(9, 16, PAPER); on(10, 17, PAPER)                                                    # Calder
for x, y in ((20, 7), (21, 7), (20, 8), (21, 9), (20, 9), (23, 11), (24, 11), (24, 12), (23, 13), (24, 13), (20, 15), (21, 16)): on(x, y, PAPER)
on(21, 8, 'mn_hatboxes'); on(23, 12, 'mn_hatboxes'); on(21, 15, 'mn_hatboxes')                                # the other three, and what they've been sent to read
P(('hb_boxes', 18, 8), ('hb_boxes2', 23, 14), ('hb_boxes', 25, 9)); T('lm_junk0', (22, 18), (19, 18))
# ================================ THE DIRECTOR'S END.  He's brought his own carpet, his own desk, and the switch
h.raws += [(1, x, 8, P1('lm_stair_' + ('l' if x == 11 else 'r' if x == 17 else 'm'))) for x in range(11, 18)]
for x, t in ((13, 15723), (14, 15713), (15, 15723), (16, 15725)): h.raws += [(1, x, 6, t), (2, x, 6, 505)]
h.raws += [(0, x, 6, t) for x, t in ((13, 15723), (15, 15723))] + [(1, 13, 6, TRAY), (1, 15, 6, PAPER)]
T('mn_chairR_down', (15, 5)); T('cv_lever_l', (17, 6)); T('lm_splice_on', (17, 4)); P(('mn_books2', 11, 4), ('hb_boxes', 18, 5)); T('mn_hatboxes', (13, 5))
P(('lm_banner', 15, 2),); [T('mn_port' + k, (x, 3)) for k, x in zip('KQLFKQ', (12, 13, 14, 16, 17, 18))]
# ================================ THE PLAQUES.  The Charter's cut in a stone.  The other one's hung on a flag
P(('fw_stone', 11, 11), ('lm_bannerlamp_w', 19, 10))
# ================================ THE PUBLIC.  You can come and watch.  One person does
T('mn_chair_up', (9, 20), (10, 20), (11, 20), (12, 20), (18, 20), (19, 20), (20, 20)); P(('mn_coat', 21, 18),); T('mn_umbrella', (8, 19)); T('mn_sconce', (8, 5), (22, 5), (4, 9), (26, 9))
# ================================ who's here
L('LITWICK', 6, 12, 'flies', [(6, 12)], face='right', turns=False, why="isn't on the circuit.  Somebody on the Sallow side thought of it")
L('FURFROU', 21, 20, 'sleeps', face='left', why="belongs to House Halcyon, and has sat through every session since it was a puppy")
L('MURKROW', 25, 11, 'flies', [(25, 11)], face='left', why="takes the gold nibs.  They think it's the Sallows")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
