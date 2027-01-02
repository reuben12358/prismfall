"""Window Seats (674): the arch at the east end of the Cinderglass Barrens.
What it is: the inside of a wave.  When the sand went to glass there was a Durant nest in it, and the Durant were out at the time, and when they came home they moved back in.
What's happened since: a bit of it's worn clear.  You can see straight in, all of it, all the way to the back.  They don't know.
The big thing: the window, from wall to wall, and behind it the nest, with the lights on, and everybody getting on with their evening.
Who's here: it's on every night.  The Kiln-Back's got the good place in the middle, and she's just turned round to tell you you're stood in front of it.  A Heatmor in the front row with his nose on the glass, who's been told he can come if he only
looks.  A Camerupt, a Numel, a Sandaconda who cries.  A Sizzlipede who's asked what's happened so far.  A Turtonator telling him.
What's happened so far: the one in the left hand room has packed his trunk.  The two in the middle room don't know he knows.  The one in the passage has heard the lot.
0 all of it.
Where things are: the candy's what you have with it; the elixir's down the side of the bench; the belt's somebody's who got up in a hurry, the night the tunnel fell in."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Window Seats"
W, H = 34, 30; P1 = K.P1
MOVED = {(6, 11): (22, 17), (27, 10): (10, 19), (9, 14): (27, 19), (24, 13): (17, 14)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
nest = A((4, 5), (8, 3), (27, 3), (30, 5), (30, 11), (4, 11)); seats = A((4, 12), (30, 12), (31, 16), (29, 20), (24, 22), (19, 24), (19, 27), (16, 27), (16, 24), (11, 22), (5, 20), (3, 16)); pane = A((4, 11), (30, 11), (30, 12), (4, 12))
d.g[nest | seats | A((4, 10), (30, 10), (30, 13), (4, 13))] = '.'; floor = d.g == '.'
# ---- the nest: the long passage, and the three rooms under it
runs = Canvas(W, H, '.'); runs.run('#', 2, (3, 6), (8, 5), (16, 5), (23, 6), (31, 5)); runs.run('#', 2, (8, 5), (8, 9)); runs.run('#', 2, (17, 5), (17, 9)); runs.run('#', 2, (25, 6), (25, 9))
runs.area('#', (5, 8), (11, 8), (11, 11), (5, 11)); runs.area('#', (14, 8), (21, 8), (21, 11), (14, 11)); runs.area('#', (23, 8), (29, 8), (29, 11), (23, 11)); runs = (runs.g == '#') & nest
class Glazed(Sketch):
    """a nest in black glass, seen through a clear place in it"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        q = shapes(runs)
        for y, x in np.argwhere((L[0] == P1('S_f0')) | (L[0] == P1('S_f1')) | (L[0] == P1('S_f3'))):
            if y < 11: L[0, y, x] = P1('gd_floor_47')
        for y, x in np.argwhere(nest & floor): L[0, y, x] = P1('gd_floor_47'); L[2, y, x] = L[2, y, x] or 505
        for y, x in np.argwhere(runs): L[1, y, x] = P1('S_floorpatch_%02d' % q[y, x])
        for x in range(4, 30): L[0, 11, x], L[1, 11, x], L[2, 11, x] = P1('S_f0'), int(K.STAMPS['wo_glass']['layers'][GZ][0][x % 5]), 505
        super().late(L)
GZ = next(z for z in range(3) if K.STAMPS['wo_glass']['layers'][z][0][0])
h = Glazed(W, H, 57, rock('night'), "0-29| 0", d.text(), {}, steps='night', shade='n', hedge='ash', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 16 + i, 26, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 27, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- what you can see of it from here: his room, their room, the larder
at = lambda n, *q: h.raws.extend((2, x, y, max(int(K.STAMPS[n]['layers'][z][0][0]) for z in range(3))) for x, y in q)
at('mn_trunk', (6, 9)); at('mn_dt_cand', (9, 8), (19, 8), (28, 8)); at('mn_tea', (17, 9)); at('mn_orchid', (14, 8)); at('mn_chairR_right', (15, 10)); at('hb_keg', (23, 8), (24, 8)); at('lm_junk0', (27, 10), (28, 10), (28, 9)); at('wr_sacks', (23, 10)); at('mn_hatboxes', (5, 10))
# ---- the seats
P(('pf_logbench', 10, 15), ('pf_logbench', 13, 15), ('pf_logbench', 20, 15), ('pf_logbench', 23, 15), ('pf_logbench', 11, 18), ('pf_logbench', 14, 18), ('pf_logbench', 19, 18), ('pf_logbench', 22, 18), ('pf_stall3', 5, 16), ('hb_barrel2', 8, 17), ('hb_boxes', 27, 16), ('gd_spire', 28, 12), ('cr_green_e', 4, 13), ('cr_teal_t', 30, 15)); T('hb_keg', (12, 16), (22, 16)); T('mn_hatboxes', (19, 16)); T('cr_green_c', (5, 14), (26, 20)); T('cr_teal_c', (7, 19)); T('S_rubble0', (15, 20), (25, 18), (6, 15)); T('S_rubble1', (9, 21), (21, 21), (28, 18)); T('S_rock0', (24, 21))
D = lambda x, y, f, w, *p: L('DURANT', x, y, 'flies', list(p) or [(x, y)], face=f, turns=False, why=w)
D(7, 9, 'left', "has packed.  Is standing there with his hand on the trunk"); D(16, 9, 'right', "says they can't go on like this"); D(18, 9, 'left', "says she'll tell him on Sunday")
D(17, 7, 'down', "was only passing.  Has heard the lot"); D(10, 5, 'right', "carries glass.  Isn't in it, just walks through", (13, 5), (21, 5), (28, 6), (21, 5), (13, 5)); D(25, 9, 'down', "cook.  Knows everything, and nobody's asked her")
L('HEATMOR', 14, 12, face='up', turns=False, why="nose on the glass.  Has been told he can come if he only looks")
L('CAMERUPT', 10, 15, 'flies', [(10, 15)], face='up', turns=False, why="says he's no good for her"); L('NUMEL', 13, 15, 'flies', [(13, 15)], face='up', turns=False, why="isn't allowed to stay up for it usually")
L('SIZZLIPEDE', 20, 15, 'flies', [(20, 15)], face='right', turns=False, why="has come in half way.  Who's that?"); L('TURTONATOR', 21, 15, 'flies', [(21, 15)], face='left', turns=False, why="says shush.  Then tells him"); L('SANDACONDA', 23, 15, 'flies', [(23, 15)], face='up', turns=False, why="cries at it, every time")
L('COALOSSAL', 28, 15, face='left', why="stands at the side so he doesn't spoil anybody's view.  Everybody sits that side, for the warm")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
