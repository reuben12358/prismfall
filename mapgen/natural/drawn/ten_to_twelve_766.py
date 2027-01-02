"""Ten to Twelve (766): the rock arch the sand comes out of, on the bottom floor of Geode Hollow.
What it is: a clock.  The sand blew in off the Gorge and lay down flat, and there was one old post left standing up in the middle of it.  A Solrock goes round the post, so the shadow goes round too.  It's the only sundial
anywhere that's indoors.  They've set a crystal at each hour and they keep the face swept.
What's happened since: everybody on this floor gets up by it, and eats by it.  On Tuesday the Solrock stopped to talk to a Minior he hadn't seen for eleven thousand years.
The big thing: the shadow.  It's lying just short of the twelve.  It's been ten to twelve since Tuesday, and lunch is at twelve.
Who's here: him, and the Minior; they've only got as far as the second ice age.  The whole floor, sat down at the twelve with a plate each.  A Bronzong who does the striking, and has had its arms up for two days.  A Crustle who
sweeps.  A Lunatone over by the three, who comes on at six, and would like her evening.
0 all of it.
Where things are: the candy's the pudding; the elixir's in the sand the Crustle's swept up; the thunderstone's round the back of the post, in the shadow."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Ten to Twelve"
W, H = 38, 26; P1 = K.P1
MOVED = {(5, 12): (20, 4), (10, 13): (1, 13), (31, 8): (18, 10)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((1, 11), (4, 11), (5, 9), (8, 9), (9, 7), (13, 7), (13, 5), (15, 3), (25, 3), (25, 5), (27, 7), (30, 7), (31, 9), (35, 9), (35, 14), (31, 15), (30, 18), (26, 20), (21, 20), (21, 23), (18, 23), (18, 20), (12, 20), (10, 18), (7, 18), (5, 15), (1, 15))
d.g[room] = '='; floor = d.g == '='
d.area('.', (15, 7), (18, 6), (22, 6), (26, 7), (29, 9), (30, 11), (30, 14), (28, 16), (25, 18), (21, 19), (17, 19), (13, 18), (10, 16), (9, 14), (9, 11), (11, 9))       # the face of it, swept
d.g[7:10, 17:19] = '_'; d.g[9:13, 18:20] = '_'                                                                 # and where the shadow's got to
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, roads=[('patch', 'wf_n'), ('patch', 'E_floorpatch_')], steps='night', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 4)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
BAND = {1: 'night', 2: 'chalk', 3: 'night', 4: 'basalt'}
def late(L, was=h.late):
    lo = h.F['rock']['nw']; R = h.pieces
    for y, x in np.argwhere(~floor):
        hi = K.STAMPS['rk_' + BAND.get(min(4, int(far[y, x])), 'night')]['layers'][1][0][0]
        for z in (0, 1):
            if lo <= L[z, y, x] < lo + 48: L[z, y, x] += hi - lo
        if (x, y) not in R and far[y, x] >= 4: L[0, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)]))
    was(L)
h.late = late
h.raws += [(1, 18 + i, 22, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 23, (P1('L_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the post
for r in range(3): h.bit('stt_post_round', 0, r, (19, 10 + r))
# ---- the hours, from the twelve round
cr('purple', ('t', 19, 6), ('c', 24, 7), ('c', 28, 9), ('e', 29, 12), ('c', 28, 15), ('c', 24, 18), ('e', 18, 18), ('c', 14, 18), ('c', 11, 15), ('e', 9, 12), ('c', 11, 9), ('c', 14, 7))
# ---- lunch, laid
for x in range(16, 23):
    for y, k in ((3, 'n'), (4, 's')): h.raws.append((1, x, y, P1('mn_rugR_' + (k + 'w' if x == 16 else k + 'e' if x == 22 else k))))
T('mn_dt_plate', (17, 4), (18, 4), (21, 4), (17, 3), (21, 3)); T('hb_keg', (19, 3))
# ---- what's been swept up, and what's still coming in
G = rock('sand')
for a, b in ((2, 11), (4, 13), (7, 15)):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (4, 11), (6, 10), (9, 17)); T(G['heap'][1], (2, 14), (6, 12), (8, 10)); T('E_rubble0', (12, 19), (30, 16), (10, 8)); T('E_rubble1', (25, 19), (28, 8), (7, 11)); P(('hb_barrel', 33, 9),); T('cv_tools', (34, 10)); cr('purple', ('t', 34, 13), ('c', 33, 14))
L('SOLROCK', 22, 17, face='right', why="stopped to say hello.  That was Tuesday"); L('MINIOR', 24, 16, face='left', why="hasn't seen him for eleven thousand years.  They've got as far as the second ice age")
L('BRONZONG', 23, 5, face='left', why="does the striking.  It's had its arms up for two days")
L('AGGRON', 17, 5, face='right', why="has had his plate out since Tuesday and has started to look at the plate"); L('GARGANACL', 15, 6, face='right', why="brought the salt"); L('SABLEYE', 21, 5, face='left', why="has moved up one every time somebody went to look")
L('GRAVELER', 13, 8, face='right', why="has said that by its reckoning it must be nearly one, and been looked at")
L('CRUSTLE', 11, 11, 'walks', [(11, 14), (14, 17)], face='down', why="keeps the face swept.  It's only ever the same bit that needs it")
L('LUNATONE', 32, 12, face='left', why="comes on at six.  She'd like her evening")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
