"""On Reflection (823): the arch by the tarn, at the top of the Noonless Road.
What it is: the back of the mirrors.  When you look in one, somebody's got to be there.
What's happened since: ghosts haven't got reflections of their own, so they've got the time.  They do it in shifts.
The big thing: five great mirrors in white stone, and this is the side you don't see, with somebody stood in every one of them, facing out, ready.  Except the last.  Nobody's in the last.  That one's yours.
Who's here: the Mirror-Warden, who checks them in and checks them out, and is very sorry about the end one, he's been short since Sunday.  A Honchkrow, a Drifblim, a Misdreavus.  A Mimikyu, who's the best of them, he's been practising all his
life.  A Gourgeist, doing her hair for the eight o'clock.  A Banette with his feet up.  A Phantump who's being trained, and keeps waving.  And a Lampent, keeping the light on over the end one, in case.
0 all of it.
Where things are: the candy's on the dressing table; the elixir's by the water barrel; the stone's at the foot of the last mirror.  It looks as if somebody's put it down for a minute."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "On Reflection"
W, H = 30, 26; P1 = K.P1
MOVED = {(6, 7): (4, 15), (18, 9): (27, 17), (4, 16): (25, 11), (13, 9): (15, 13)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 8), (4, 5), (27, 5), (28, 8), (28, 18), (25, 20), (17, 21), (17, 23), (14, 23), (14, 21), (7, 20), (3, 18), (2, 14))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (2, 8), (28, 8), (28, 15), (17, 15), (17, 23), (14, 23), (14, 15), (2, 15), on='.')
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, roads=[('street', 'dusk')], steps='night', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    was(L)
h.late = late
h.raws += [(1, 14 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the mirrors: a white stone frame each, and the glass
AB = K.STAMPS['stw_gate_open']['layers']
for x0 in (3, 8, 13, 18, 23):
    for j in range(3):
        for i in range(3): h.raws += [(0, x0 + i, 6 + j, P1('fw_ice%d' % j)), (1, x0 + i, 6 + j, 0), (2, x0 + i, 6 + j, max(int(AB[z][j][i]) for z in range(3)))]
P(('fw_brazier', 7, 6), ('fw_brazier', 12, 6), ('fw_brazier', 17, 6), ('fw_brazier', 22, 6))
# ---- where they get ready
P(('mn_console', 4, 16), ('mn_mirror', 3, 15), ('mn_mirror', 7, 15), ('mn_coat', 10, 15), ('mn_coat', 11, 15), ('mn_dummy', 12, 17), ('lm_clock', 13, 9), ('hb_washline', 8, 18)); T('mn_dt_cand', (5, 15)); T('mn_hatboxes', (4, 18), (5, 18)); T('mn_trunk', (6, 19)); T('hb_keg', (11, 18))
# ---- and where they put their feet up
for y in (16, 17, 18, 19):
    for x in range(19, 26): h.raws.append((1, x, y, P1('mn_rugR_' + (('n' if y == 16 else 's' if y == 19 else '') + ('w' if x == 19 else 'e' if x == 25 else '') or 'c'))))
h.raws += [(2, 20, 16, int(max(K.STAMPS['lm_couch']['layers'][z][0][0] for z in range(3)))), (2, 21, 16, int(max(K.STAMPS['lm_couch']['layers'][z][0][1] for z in range(3))))]
P(('mn_palm', 18, 16), ('lm_news', 12, 12), ('hb_barrel2', 27, 14)); h.raws += [(2, 23, 17, P1('mn_tea'))]; T('L_rubble0', (8, 15), (26, 18)); T('L_rubble1', (18, 20), (11, 20)); P(('cr_purple_e', 2, 12), ('cr_purple_t', 28, 10)); T('cr_purple_c', (28, 13), (3, 14))
F = lambda who, x, w: L(who, x, 8, 'flies', [(x, 8)], face='down', turns=False, why=w)
F('HONCHKROW', 4, "on till six.  Is a bit vain about it"); F('DRIFBLIM', 9, "on till six.  Is holding its breath in"); F('MIMIKYU', 14, "the best of them.  Has been practising all his life"); F('MISDREAVUS', 19, "on till six.  Laughs, and they've had complaints")
L('GOURGEIST', 7, 17, face='up', turns=False, why="is doing her hair.  She's the eight o'clock"); L('BANETTE', 20, 16, 'flies', [(20, 16)], face='down', turns=False, why="on his break.  Has had to be somebody with a cold")
L('LAMPENT', 24, 10, 'flies', [(24, 10)], face='up', turns=False, why="is keeping the light on over the end one, in case"); L('PHANTUMP', 22, 18, face='left', why="is being trained.  Keeps waving")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
