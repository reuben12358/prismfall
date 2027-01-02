"""How Many Does It Take (816): the ladder on the west side, in the Reverse Depths.
What it is: where the light comes from.  There's a big one in the middle, and little ones round it, and they hold the dark up.
What's happened since: the one in the middle's gone.
The big thing: the dead lamp, with a ladder up it, and somebody on the ladder holding the bulb; and six of them, round the bottom, turning the ladder.
Who's here: a Beheeyem on the ladder, because it was his idea.  A Gothitelle, a Dusclops, a Hypno, a Banette, a Malamar and another Beheeyem, going round.  They've been going round since spring, and they've worn a path.  The room's the shape it is because they dug it out round the light.  The bulb, who's a Tadbulb.  It
was told there was a job going in lighting.  A Claydol with the instructions, who's just seen which way it says.
0 all of it.
Where things are: the candy's in with the spare bulbs; the elixir's on the bench, for whoever's turn it is to sit out; the powder's what came off the last one."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "How Many Does It Take"
W, H = 34, 34; P1 = K.P1
MOVED = {(10, 7): (11, 20), (11, 12): (9, 15), (14, 9): (19, 11)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((3, 11), (5, 7), (9, 4), (13, 3), (21, 3), (26, 4), (30, 8), (31, 13), (30, 18), (27, 22), (22, 24), (20, 26), (20, 32), (15, 32), (15, 26), (12, 24), (7, 22), (4, 18))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (14, 11), (23, 11), (25, 13), (25, 18), (23, 20), (14, 20), (12, 18), (12, 13), on='.'); d.area('.', (15, 13), (22, 13), (23, 14), (23, 17), (22, 18), (15, 18), (14, 17), (14, 14))          # the path they've worn
h = Sketch(W, H, 57, rock('slate'), "0-33| 0", d.text(), {}, roads=[('patch', 'L_floorpatch_')], steps='slate', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 2)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
STARS = {(1, 2): 2, (4, 1): 5, (8, 1): 1, (1, 7): 4, (29, 1): 2, (32, 4): 4, (33, 9): 1, (25, 0): 5, (1, 21): 2, (3, 25): 5, (8, 27): 1, (5, 31): 4, (11, 29): 2, (12, 33): 5, (24, 28): 2, (29, 26): 4, (32, 22): 2, (27, 32): 1, (32, 30): 5, (22, 31): 4, (0, 15): 1, (17, 0): 4}
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 2)): L[0, y, x], L[1, y, x], L[2, y, x] = P1('lm_deep%d' % STARS.get((int(x), int(y)), 0)), 0, 505
    was(L)
h.late = late
h.raws += [(1, 17, 30, P1('cv_ladder_q')), (1, 17, 31, P1('cv_ladder_q'))] + [(2, x, 31, 505) for x in range(15, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the big one, out; the ladder up it, with its foot in the middle of the ring; and the little ones, that are still on
part(h, 'lm_pylon_off', 16, 3, [0, 1, 2, 1, 2, 1, 2, 3]); h.raws += [(2, 18, y, P1('cv_ladder_q')) for y in range(5, 16)]
P(('lm_pylon', 7, 5), ('lm_pylon', 26, 5), ('lm_pylon', 4, 11), ('lm_pylon', 29, 11), ('lm_pylon', 7, 16), ('lm_pylon', 26, 17))
# ---- the thread
h.raws += [(1, x, y, P1('st_grey%d' % (0 if x == 15 else 2 if x == 19 else 1))) for y in (25, 27) for x in range(15, 20)]
# ---- the spares, the box it came in, somewhere to sit out
P(('hb_boxes', 9, 20), ('hb_crates4', 20, 22), ('pf_stonebench', 25, 15), ('pf_stonebench', 9, 14), ('lm_rack', 22, 4), ('cr_clear_e', 11, 6), ('cr_clear_t', 24, 9), ('wr_tally', 11, 3)); T('cr_clear_c', (10, 8), (12, 21), (23, 7), (5, 17)); T('lm_junk0', (11, 21)); T('hb_keg', (22, 8)); T('cv_tools', (20, 9), (13, 9)); T('L_rubble0', (14, 7), (21, 17), (16, 23)); T('L_rubble1', (20, 6), (8, 13), (18, 21)); T('lm_cable_h', *[(x, 10) for x in (12, 13, 14, 15)], *[(x, 10) for x in (20, 21, 22)])
RING = ((13, 12), (24, 12), (24, 18), (13, 18))
def turns(who, x, y, k, w): L(who, x, y, 'walks', [RING[(k + i) % 4] for i in range(4)], face=('right', 'down', 'left', 'up')[k - 1], turns=False, why=w)
turns('GOTHITELLE', 14, 12, 1, "going round.  Said it'd take till autumn"); turns('DUSCLOPS', 21, 12, 1, "going round.  Is being followed by a Banette")
turns('HYPNO', 24, 15, 2, "going round.  Shouldn't look at his feet"); turns('BANETTE', 21, 18, 3, "going round.  Only came to ask the time")
L('MALAMAR', 15, 18, 'walks', [(24, 18), (24, 12), (13, 12), (13, 18)], face='right', turns=False, why="going round the other way.  Has been told"); turns('BEHEEYEM', 13, 15, 0, "going round.  It was his idea as well")
L('BEHEEYEM', 18, 6, 'flies', [(18, 6)], face='up', turns=False, why="on the ladder, holding the bulb.  It was his idea"); L('TADBULB', 18, 4, 'flies', [(18, 4)], face='down', turns=False, why="was told there was a job going in lighting")
L('CLAYDOL', 27, 15, 'flies', [(27, 15)], face='left', turns=False, why="has the instructions.  Has just seen which way it says")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
