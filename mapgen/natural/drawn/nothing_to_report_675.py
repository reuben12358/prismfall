"""Nothing to Report (675): the ladder down the hole by the west fort, on the Ashmarch.
What it is: the west fort.  Up top there's two towers with their heads out of the ash and one tent.  This is the rest of it.
What's happened since: it was a big wind.  It went over in a night.  Nobody's told the garrison.
The big thing: the wall, all of it, with its towers going up through the roof, and a sentry every few yards along the top, stood very straight, looking out.  They're looking at rock.  It's about a foot away.
Who's here: three Magby, on the wall.  The middle one's got the spyglass.  A Turtonator on the gate, which is open, and full.  Two Numel, loaded, waiting for the gate to clear.  A Heatmor doing the dinner.  A Carkol who loads the trebuchet, and
has asked what at.  And the Magmar, at the table, who writes it up every night before he turns in.  Those shelves are all full of it.  It's always the same three words.
0 all of it.
Where things are: the candy's in the stores; the elixir's by the dinner; the stone's in the spoil by the gate, where they've been digging, for something to do."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "Nothing to Report"
W, H = 38, 34; P1 = K.P1
MOVED = {(25, 7): (8, 12), (26, 12): (31, 19), (29, 16): (22, 11)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((5, 6), (33, 6), (33, 20), (31, 23), (26, 25), (22, 26), (22, 32), (17, 32), (17, 26), (12, 25), (7, 24), (5, 20))
d.g[room] = '.'; floor = d.g == '.'
d.area('_', (18, 9), (21, 9), (21, 12), (26, 12), (26, 20), (21, 20), (21, 27), (18, 27), (18, 20), (13, 20), (13, 12), (18, 12), on='.')
h = Sketch(W, H, 61, rock('grey'), "0-33| 0", d.text(), {}, roads=[('street', 'pale')], steps='grey', shade='n', hedge='ash', ground=[[P1('S_f1'), P1('S_f0')], [P1('S_f3'), P1('S_f1')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
h.raws += [(1, 19, 30, P1('cv_ladder_q')), (1, 19, 31, P1('cv_ladder_q'))] + [(2, x, 31, 505) for x in range(17, 22)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the wall, the gate in it, and the two towers, that go on up through the roof and come out on the road
h.wall(7, 17, 6, 't'); h.wall(21, 29, 6, 't'); P(('stt_gate_open', 18, 6))
TW = K.STAMPS['stt_tower_round']['layers']
for x0 in (5, 30):
    for y, r in zip(range(0, 10), (2, 3, 2, 3, 2, 3, 2, 3, 4, 5)):
        for i in range(3):
            t = max(int(TW[z][r][i]) for z in range(3))
            if t: h.raws += [(2, x0 + i, y, t)]
LV = K.STAMPS['lm_viewer']['layers']; h.raws += [(2, 15, 4 + j, max(int(LV[z][j][0]) for z in range(3))) for j in (0, 1)]          # the spyglass
# ---- the gate's open.  It's full
G = rock('grey')
h.raws += [(2, 18 + i % 2, 7 + i // 2, t) for i, t in enumerate(G['big'])] + [(2, 20, 8, G['heap'][0])]
T(G['heap'][0], (20, 9), (17, 10)); T(G['heap'][1], (18, 9), (21, 11)); T('S_rubble0', (19, 10), (22, 10), (16, 11)); T('S_rubble1', (17, 11), (20, 11))
# ---- where he writes it up, and where he's put it
P(('mn_books2', 8, 9), ('mn_books2', 10, 9), ('mn_books2', 12, 9), ('mn_books2', 14, 9), ('mn_console', 10, 13), ('mn_console', 12, 13), ('fw_brazier', 7, 9)); T('mn_dt_cand', (9, 13)); T('wr_sacks', (7, 12))
# ---- the trebuchet, the tents, the dinner, the stores
P(('wr_trebuchet', 7, 16), ('wr_wartent', 25, 9), ('wr_tent_r', 8, 21), ('fw_brazier', 28, 18), ('pf_logbench', 26, 21), ('pf_logbench', 29, 21), ('hb_boxes', 31, 16), ('hb_crates4', 28, 15), ('hb_barrel2', 32, 13), ('wr_ban_ash', 13, 20), ('wr_ban_ash', 25, 20), ('pf_wagon', 18, 15), ('hb_cask', 30, 17), ('hb_barrel', 12, 22)); T('hb_rope', (11, 20)); T('wr_sacks', (23, 24), (24, 24))
for a, b in ((11, 17),):
    for i, t in enumerate(G['big']): T(t, (a + i % 2, b + i // 2))
T(G['heap'][0], (10, 19), (6, 20)); T(G['heap'][1], (12, 19), (32, 21)); T('S_rubble0', (23, 22), (10, 24), (30, 19)); T('S_rubble1', (16, 23), (28, 23), (20, 28)); T('S_rock0', (16, 28)); P(('S_stal', 31, 10), ('S_stal', 5, 15))
M = lambda x, w: L('MAGBY', x, 6, 'flies', [(x, 6)], face='up', turns=False, why=w)
M(10, "on watch.  Rock"); M(14, "on watch.  Has the spyglass.  Rock, but closer"); M(26, "on watch.  Thought it saw something on Tuesday, and it was a different bit of rock")
L('TURTONATOR', 23, 9, face='left', why="on the gate.  Nobody's come in, and nobody's getting out, so it's been a good week")
L('NUMEL', 19, 13, face='up', why="loaded, and waiting for the gate to clear"); L('NUMEL', 20, 18, face='up', why="next after that")
L('CARKOL', 10, 16, face='right', why="loads it.  Has asked what at")
L('HEATMOR', 27, 19, face='right', why="does the dinner.  It's been the same dinner")
L('MAGMAR', 11, 12, face='down', why="writes it up.  Three words.  He used to put more")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
