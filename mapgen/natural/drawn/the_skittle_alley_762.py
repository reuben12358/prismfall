"""The Skittle Alley (762): the hole in the yellow grass at the south end of Spinefall Gorge.
What it is: a Donphan rolled up in a ball weighs what a cart weighs.  This one's been rolling down the same line, in here, for thirty years, and it's worn a groove you could float a boat in.
What's happened since: a Rhydon happened to be standing at the other end.  It had some bits of a temple.  They keep score.
The big thing: the lane, one long straight one the length of the cave, and ten stood up at the end of it.  Nine came off a tomb up the gorge.  The tenth's got its eyes shut.
Who's here: the Donphan, about to go.  The Rhydon, who stands them up again.  A Sudowoodo, who was hiding from the Rhydon.  A Klawf who keeps the score, and can only count to two.  And a Sandslash at the side, who's got money on it.
0 the lane, 1 the side.
Where things are: the candy's by the rack, for whoever wins; the elixir's behind the pins, where the ones that got hit hard ended up; and the stone's on the side, in the Sandslash's pile."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "The Skittle Alley"
W, H = 38, 26; P1 = K.P1
MOVED = {(31, 8): (30, 17), (26, 7): (3, 11), (7, 14): (20, 17)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
lane = A((4, 5), (11, 5), (11, 6), (24, 6), (24, 7), (35, 7), (35, 13), (12, 13), (12, 14), (4, 14), (2, 13), (2, 7), (4, 7))
side = A((12, 13), (32, 13), (33, 14), (33, 16), (30, 18), (24, 19), (21, 19), (21, 23), (18, 23), (18, 19), (14, 19), (12, 17))
d.g[lane | side] = '.'; floor = d.g == '.'
d.area('_', (10, 8), (30, 8), (30, 9), (34, 9), (34, 11), (30, 11), (30, 12), (10, 12), on='.')                               # the groove
h = Dyed(W, H, 57, rock('bone'), "0-25| 0", d.text(), {}, roads=[('patch', 'S_floorpatch_')], steps='bone', shade='e', hedge='dry', ground=[[P1('S_f0'), P1('S_f1')], [P1('S_f3'), P1('S_f0')]], ease=False)
gap = lambda m: ND.distance_transform_cdt(~np.pad(m, 1), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, np.where(side & ~lane, 1, 0), np.minimum.reduce([gap(side & ~lane) + 1, gap(lane), np.full((H, W), 3)])); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 18 + i, 22, P1('st_bone%d' % i)) for i in range(3)] + [(z, x, 23, (P1('S_m3a'), 505, 0)[z]) for x in range(18, 21) for z in (0, 1, 2)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
h.flight(28, 13, 2, 1, 'bone')
# ---- the ten of them.  Count again
P(('nr_col', 9, 9), ('nr_col', 8, 8), ('nr_col', 8, 10), ('nr_col', 7, 7), ('nr_col', 7, 9), ('nr_col', 7, 11), ('nr_col', 6, 6), ('nr_col', 6, 10), ('nr_col', 6, 12))
# ---- last week's
P(('nr_colfall', 3, 13), ('S_stal', 12, 5)); G = rock('bone'); T(G['heap'][0], (4, 6), (3, 9)); T(G['heap'][1], (3, 8), (5, 5), (8, 13)); T('S_rubble0', (5, 8), (4, 12), (9, 12)); T('S_rubble1', (10, 7), (8, 6), (5, 11)); T('S_rock1', (3, 7), (10, 13))
# ---- where you stand to go, and where you stand to watch
P(('wr_tally', 15, 14), ('nt_boulder', 33, 7), ('pf_whalebone', 24, 5), ('pf_whalebone', 31, 5), ('pf_whalebone', 17, 4), ('pf_stonebench', 22, 15), ('hb_barrel2', 30, 15)); T('hb_keg', (29, 16)); T('wr_bones0', (16, 18), (34, 12)); T('S_rubble0', (20, 20), (26, 17), (32, 8)); T('S_rubble1', (24, 18), (13, 16), (19, 17)); T('S_rock0', (31, 16), (15, 18)); T('tg_straw', (12, 15), (12, 16), (13, 17), (13, 16), (14, 18), (13, 18), (32, 15), (32, 14), (31, 14))
L('SUDOWOODO', 6, 9, 'flies', [(6, 9)], face='right', turns=False, why="was hiding from the Rhydon, and stood still, where there were some other things standing still.  That was the morning")
L('RHYDON', 4, 10, face='right', why="stands them up again.  Has noticed there are ten, and isn't going to be the one to say")
L('DONPHAN', 32, 9, 'walks', path=[(11, 9)], face='left', why="rolls up to the first of them, doesn't like the line, goes back, and starts again.  It's been doing that since the one in the back row blinked")
L('KLAWF', 18, 15, face='up', why="keeps the score.  It can only count to two, one a claw, so it's been a close game")
L('SANDSLASH', 21, 16, face='up', why="has money on it"); L('LYCANROC', 25, 15, face='up', why="has the other side of the bet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
