"""Funny Bone (636): the hole in the side of the throat, in the Ossuary of Dunes.
What it is: an elbow.
What made it: the animal.  Where the two big bones of its arm meet there was a hollow, and when the rest of it went to sand the bones held the roof up.
What's happened since: in AF 160 somebody knocked into it with a ladder, just there, where it sticks out, and the whole of the Ossuary jumped.  Every urn on every shelf.  It's been dead four thousand years and it still can't help it.
They had a meeting.  You're allowed one go a year.  It's today.
The big thing: the two bones, as thick as houses, out of the wall and out of the roof, and the knob where they meet, and one place on the knob that's been worn as smooth as a plate.
Who's here: a Cubone, with her club back over her shoulder.  She's won it.  And everybody else with hold of something: they've put pillars in for it, one each.  A Golett with both arms round his, a Sandshrew, a Silicobra twice round, a Rolycoly who can
only lean.  A Baltoy who says you're better off if you're already spinning.  A Bronzor, gone down flat behind the bench.  A Sandygast who hasn't been told.
0 all of it.
Where things are: the ball's rolled under the elbow, last year, and nobody's liked to go and get it; the ether's with the urns, that they've taken down off the shelf to be safe; the stone's in the corner, for holding on to."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Funny Bone"
W, H = 30, 34; P1 = K.P1
MOVED = {(19, 6): (23, 10), (17, 10): (5, 22), (14, 14): (27, 14)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 13), (4, 9), (21, 9), (23, 8), (27, 9), (28, 13), (28, 19), (25, 23), (20, 25), (17, 26), (17, 31), (14, 31), (14, 27), (9, 26), (4, 24), (2, 20))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (8, 19), (16, 19), (18, 22), (17, 24), (17, 31), (14, 31), (14, 25), (8, 22), on='.')                            # where they've stood, one a year
upper = A((-1, 9), (9, 10), (9, 14), (-1, 13)); fore = A((17, 9), (23, -1), (28, -1), (22, 10), (20, 11))
knob = A((9, 9), (11, 7), (14, 7), (15, 9), (15, 16), (13, 19), (10, 19), (8, 16), (8, 11)) | A((15, 10), (17, 8), (20, 8), (22, 10), (22, 14), (20, 17), (17, 17), (15, 15)); arm = upper | fore | knob
worn = A((10, 15), (14, 15), (14, 18), (13, 19), (11, 19), (10, 18))                                                    # where they've all hit it
EDGE = {v for kind in ('brown', 'bone') for k, v in rock(kind)['rock'].items() if k != 'c'}
class Laid(Dyed):
    """something big lying across the room, in front of the wall and out through it, with its own edge"""
    def late(self, L):
        for y, x in np.argwhere(~floor & (far > 3) & ~arm): L[0, y, x], L[1, y, x] = P1('E_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
        for y, x in np.argwhere(~floor & (far > 3) & arm): L[0, y, x], L[1, y, x] = P1('E_m2a'), 0
        for lump, kind in ((self.lump, 'bone'), (worn * 1, 'chalk')):
            keep = self.ht, self.bad; self.ht = lump.astype(int); R = self.roles(); self.ht, self.bad = keep; F = rock(kind)['rock']
            for y, x in np.argwhere(lump > 0):
                k = R.get((int(x), int(y)), 'c')
                if lump[y, x] > 1: L[0, y, x], L[1, y, x] = F['c'], 0
                if L[1, y, x] in EDGE and k != 'c': L[2, y, x] = F[k]
                else: L[0, y, x], L[1, y, x], L[2, y, x] = L[1, y, x] or L[0, y, x], F[k], 505
        super().late(L)
h = Laid(W, H, 57, rock('brown'), "0-33| 0", d.text(), {}, roads=[('patch', 'E_floorpatch_')], steps='brown', shade='e', hedge='dry', ground=[[P1('E_f0'), P1('E_f1')], [P1('E_f2'), P1('E_f3')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
deep = ND.distance_transform_cdt(np.pad(arm, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]; h.lump = np.where(knob & (deep > 1), 2, arm * 1)
h.raws += [(1, 14 + i, 30, P1('st_brown%d' % i)) for i in range(3)] + [(z, x, 31, (P1('E_m3a'), 505, 0)[z]) for x in range(14, 17) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- things to hold: the pillars they've put in for it, one each
P(('pillar_clay', 2, 14), ('pillar_clay', 20, 17), ('pillar_clay', 24, 15), ('pillar_clay', 6, 17), ('pf_stonebench', 24, 13), ('E_stal', 27, 10), ('lm_news', 18, 25)); T('hb_rope', (25, 21))
T('lm_bars_l', (15, 20)); T('lm_bars_m', (16, 20)); T('lm_bars_r', (17, 20))
# ---- the urns, that they've taken down and stood close together, and tied
T('mn_plinth', (3, 21), (4, 21), (5, 21), (4, 23), (6, 23), (7, 23), (6, 24)); T('hb_rope', (7, 24))
# ---- what fell off the ceiling the other times
T('E_rubble0', (6, 15), (21, 19), (16, 24), (26, 15), (10, 24), (25, 10)); T('E_rubble1', (19, 20), (8, 18), (22, 23), (24, 21), (12, 25), (26, 12)); T('E_rock0', (23, 23)); T('E_rock1', (24, 9)); S = rock('brown')
T(S['heap'][0], (27, 21)); T(S['heap'][1], (6, 15))
L('CUBONE', 12, 20, face='up', why="has won it.  Has been practising on a wall")
L('GOLETT', 4, 17, face='left', why="both arms round his pillar, and his eyes shut"); L('SANDSHREW', 8, 20, face='left', why="has got hold of hers with everything she's got")
L('SILICOBRA', 22, 20, face='left', why="twice round his.  Has been told that's the best place"); L('ROLYCOLY', 26, 18, face='left', why="hasn't any arms.  Is leaning on his"); L('BRONZOR', 25, 12, 'flies', [(25, 12)], face='down', turns=False, why="gone down flat behind the bench")
L('BALTOY', 19, 23, 'walks', [(20, 23), (20, 24), (19, 24)], face='down', why="says you're better off if you're already spinning")
L('SANDYGAST', 9, 23, face='right', why="hasn't been told")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
