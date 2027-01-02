"""The Job (847): the east mouth on the step, on the Slag Mesa.
What it is: where the gang meets.
What's happened since: somebody's got a plan.
The big thing: the Mesa.  All of it, on the floor, as big as a carpet: the two long steps of it, the roads, the pools, and the pit in the middle with real fire in it.  They've even done the crane.  You've just walked across that.
Who's here: the Slag-Jaw, who's stood at the top end of it with a stick.  Everybody's got a part.  The Excadrill digs.  The Weezing does the smoke.  The Stunfisk is the trapdoor: you lie there, he says, and when somebody treads on you, you
shut.  The Revavroom does the getaway, and hasn't turned his engine off since Thursday.  The Copperajah's the lookout, because nobody's ever going to suspect her.  The Meowth wants to know what it is they're stealing.  Nobody's said.  They've all been
hoping somebody else would ask.
0 all of it.
Where things are: the candy's the last job; the elixir's in the getaway; the stone's standing in for a tree."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Job"
W, H = 30, 26; P1 = K.P1
MOVED = {(5, 9): (4, 9), (23, 10): (26, 18), (8, 12): (21, 17), (10, 11): (15, 5)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); R = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1)); d = Canvas(W, H, '#')
room = A((2, 9), (4, 5), (11, 5), (12, 3), (19, 3), (20, 5), (27, 5), (28, 9), (28, 16), (27, 19), (22, 21), (17, 21), (17, 23), (14, 23), (14, 21), (7, 21), (3, 19), (2, 15))
d.g[room] = '.'; floor = d.g == '.'
# ---- the Mesa, north edge at the top, south edge at the bottom; a pace here is four up there
tip = R(7, 7, 22, 10); step = R(6, 7, 23, 14); foot = R(6, 15, 23, 18); model = step | foot
d.run('_', 2, (8, 13), (12, 13)); d.run('_', 2, (11, 13), (11, 9), (20, 9), (20, 13), (22, 13)); d.run('_', 2, (11, 13), (11, 17), (15, 18)); d.run('_', 2, (20, 13), (20, 17), (15, 17), (15, 18))
d.area('~', (14, 11), (18, 11), (18, 14), (14, 14)); d.area('%', (7, 16), (10, 16), (10, 18), (7, 18))
h = Sketch(W, H, 61, rock('night'), "0-25| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), pond=('auto', 'Cave Pool', 'pf'), roads=[('street', 'iron')], steps='night', shade='n', hedge='ash', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, np.where(tip, 2, np.where(step, 1, 0)), np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.flight(10, 10, 2, 1, 'night'); h.flight(19, 10, 2, 1, 'night'); h.flight(10, 14, 2, 1, 'night'); h.flight(19, 14, 2, 1, 'night')
S4 = [[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]]
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    for y, x in np.argwhere(model & (ND.binary_erosion(step, np.ones((3, 3))) | foot)):
        if L[0, y, x] in {P1('L_f%d' % i) for i in range(4)}: L[0, y, x] = S4[y % 2][x % 2]                  # they've brought the dust in for it
    was(L)
h.late = late
h.raws += [(1, 14 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- what they've put on it: the red grass and the grey, the two masts, the crane, which is a lever, and a cross where the thing is
T('tg_rust', (8, 9), (9, 9), (8, 11), (9, 11), (8, 12), (13, 11), (13, 12), (16, 15), (17, 15), (16, 18), (17, 18), (18, 18)); T('tg_ash', (21, 9), (22, 9), (21, 11), (22, 11), (21, 16), (22, 16), (22, 17), (21, 18))
T('lm_bollard', (12, 9), (18, 9)); T('cv_lever_r', (14, 9)); T('lm_junk2', (16, 9)); T('L_rock1', (13, 17), (7, 15), (23, 15))
# ---- the board, the lamps, the last job, and something to sit on
P(('wr_tally', 12, 2), ('gl_lamp', 17, 2), ('gl_lamp', 11, 4), ('hb_boxes', 3, 6), ('mn_console', 24, 4), ('hb_barrel', 27, 10), ('hb_barrel2', 27, 12), ('pf_logbench', 8, 20), ('L_stal', 2, 12), ('hb_boxes', 25, 15)); T('mn_trunk_open', (5, 6)); T('mn_hatboxes', (3, 9), (5, 8)); T('cr_yellow_c', (4, 8)); T('mn_dt_cand', (26, 5)); T('cv_tools', (27, 15))
T('L_rubble0', (4, 13), (25, 8), (12, 20)); T('L_rubble1', (26, 7), (5, 18), (20, 20)); T('L_rock0', (3, 17))
L('EXCADRILL', 4, 11, face='right', why="digs.  Would like it noted that there's a road"); L('WEEZING', 25, 12, 'flies', [(25, 12)], face='left', why="does the smoke.  Has been asked to save it")
L('STUNFISK_1', 20, 18, face='left', why="is the trapdoor.  Is practising")
L('REVAVROOM', 24, 19, face='left', why="the getaway.  Hasn't turned it off since Thursday")
L('MEOWTH_2', 9, 19, face='up', why="wants to know what it is they're stealing.  Nobody's said.  They'd all been hoping somebody else would ask")
L('COPPERAJAH', 19, 20, face='down', turns=False, why="the lookout.  Nobody's ever going to suspect her")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
