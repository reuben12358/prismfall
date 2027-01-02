"""A Good Year (767): the other rock arch on the bottom floor of Geode Hollow, with the barrel outside it.
What it is: a wine merchant's cellar.  He cut it under his house, up in the Gorge, and lined it, and built arches to lay things down in.  Then the hollow under the cellar got bigger and the cellar went down it, all in one piece, with
the stair on.  The house had gone the year before.  The stair still goes up to where the kitchen was.
What's happened since: he'd laid down casks, and he'd laid down Shuckle.  What a Shuckle's got in its shell starts as berries, and if it's let alone it only gets better.  They've been let alone for two hundred years.
The big thing: the arches, and who's in them.  A cask, a Shuckle, a cask, a Shuckle.
Who's here: them.  And everybody who ever came down for a taste.  Nobody's gone home.  An Aggron, flat out; a Sableye who's been asked to walk in a straight line; a Klefki who can't find its keys; a Metang with its arm round a Graveler,
telling it something.
0 all of it.
Where things are: the candy's under the stair; the elixir's in the end arch, where the good stuff is; the metal coat's on the floor, where somebody took it off because it was warm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "A Good Year"
W, H = 34, 34; P1 = K.P1
MOVED = {(18, 10): (14, 11), (9, 14): (25, 16), (19, 15): (20, 22)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#'); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
room = box(6, 7, 27, 24) & ~box(6, 23, 8, 24) & ~box(25, 7, 27, 8) | A((27, 13), (30, 14), (30, 20), (28, 22), (27, 22)) | A((11, 24), (23, 24), (23, 26), (19, 27), (19, 31), (16, 31), (16, 27), (12, 26))
d.g[room] = '.'; floor = d.g == '.'
d.g[box(6, 7, 27, 22)] = '_'; d.g[box(9, 23, 21, 24)] = '_'; d.g[~floor] = '#'
d.area('.', (23, 19), (28, 17), (28, 23), (22, 23)); d.area('.', (6, 20), (9, 21), (9, 23), (6, 23)); d.area('.', (25, 9), (28, 9), (28, 11), (26, 11)); d.g[~floor] = '#'                      # where it cracked when it landed
h = Sketch(W, H, 57, rock('night'), "0-33| 0", d.text(), {}, roads=[('street', 'warm')], steps='night', shade='e', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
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
h.raws += [(1, 16 + i, 30, P1('st_night%d' % i)) for i in range(3)] + [(z, x, 31, (P1('L_m3a'), 505, 0)[z]) for x in range(16, 19) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def cr(colour, *at):
    for k, x, y in at: h.put('cr_%s_%s' % (colour, k), x, y - (k != 'c'))
# ---- the back wall, and the bins in it; and the two racks that stand out in the room
h.wall(6, 14, 7, 't'); h.wall(18, 24, 7, 't'); h.wall(6, 12, 14, 't', ends=(False, True)); h.wall(20, 27, 14, 't', ends=(True, False))
BACK, RACK = (6, 9, 12, 18, 21), (6, 9, 21, 24)
P(*[('stt_gate_low', x, 8) for x in BACK], *[('stt_gate_low', x, 15) for x in RACK])
# ---- the stair, up to the kitchen
S = K.STAMPS['stt_stair_long']['layers']
for y, q in ((3, 0), (4, 1), (5, 2), (6, 1), (7, 3), (8, 4), (9, 9), (10, 10)):
    for i in range(3): h.raws += [(1, 15 + i, y, int(S[1][q][i])), (2, 15 + i, y, 505)] if y < 8 else [(2, 15 + i, y, int(S[1][q][i]))]
FLAG = themes.TINT['street_warm'][0]; h.raws += [(0, x, 9, FLAG) for x in range(6, 25)] + [(0, x, 16, FLAG) for x in (*range(6, 13), *range(20, 28))]                 # the paving goes on under the arches
# ---- what he laid down
P(('hb_cask', 10, 8), ('hb_cask', 19, 8), ('hb_cask', 7, 15))
L('SHUCKLE', 7, 9, 'flies', [(7, 9)], face='down', turns=False, why="a light one.  Plums"); L('SHUCKLE', 13, 9, 'flies', [(13, 9)], face='down', turns=False, why="a dry year, and it's a dry sort of a Shuckle")
L('SHUCKLE', 22, 9, 'flies', [(22, 9)], face='down', turns=False, why="nobody's tried this one yet.  They've all said they're saving it"); L('SHUCKLE', 10, 16, 'flies', [(10, 16)], face='down', turns=False, why="the one they all agree about")
L('SHUCKLE', 22, 16, 'flies', [(22, 16)], face='down', turns=False, why="a bit cloudy.  It's all right if you don't shake it")
# ---- the tasting
P(('hb_lamp2', 13, 11), ('hb_lamp2', 19, 11), ('hb_cask', 16, 15), ('hb_barrel2', 6, 18), ('hb_barrel', 7, 18), ('hb_barrel2', 25, 11)); T('mn_table_s', (15, 17), (18, 17)); T('hb_keg', (14, 16), (19, 16), (11, 21), (21, 19)); T('mn_tea', (10, 19),); T('mn_dch_right', (9, 19)); T('mn_dch_left', (19, 17),)
# ---- and what came down with it
P(('stt_rubble', 26, 9), ('stt_rubble', 24, 20), ('stt_rubble', 7, 21), ('x_boulder_slate', 27, 20), ('L_stal', 29, 15)); T('L_rubble0', (25, 21), (27, 17), (12, 25), (26, 12)); T('L_rubble1', (23, 23), (28, 18), (8, 22), (17, 28)); T('mn_rafter', (26, 18), (25, 23), (7, 23))
cr('purple', ('t', 29, 19), ('c', 28, 14), ('e', 23, 24), ('c', 11, 24), ('c', 22, 25), ('e', 27, 11))
L('AGGRON', 12, 20, 'sleeps', face='left', why="flat out.  He only came in to get warm"); L('MINIOR', 12, 18, 'flies', [(13, 19), (12, 20), (11, 19)], why="going round and round over his head.  He did ask it to stop")
L('SABLEYE', 16, 20, 'walks', [(18, 20), (18, 22), (15, 22), (15, 23), (18, 23)], face='right', why="has been asked to walk in a straight line, and is surprised how well it's going")
L('METANG', 23, 18, face='right', why="has got its arm round him, and is telling him he's its best friend"); L('GRAVELER', 24, 18, face='left', why="met it an hour ago")
L('KLEFKI', 21, 12, 'flies', [(14, 13), (18, 18), (24, 12)], why="can't find its keys")
L('GARGANACL', 9, 12, face='up', why="says there's a hint of salt in it.  There always is, when he's been near it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
