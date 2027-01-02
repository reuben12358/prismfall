"""The Lucent Athenaeum, the Glass Court (953).
WHO BUILT IT   Monks, in Gravenmoor, for praying in.  It came here in numbered pieces and had a glass dome put on, and it's been a court since.
WHAT IT'S FOR  Finding out who did it.  People still whisper, and nobody's ever asked them to.
THE BIG THING  The daylight.  The church is as dark as it was in Gravenmoor, and the dome lets down one round of light on the middle of the floor, and that's where you stand when it's about you.
THE PLAN       A church, and the court's been put into it where it fitted.  The Sovereign has the altar.  The lawyers have the vestry table.  The Wardens have the monks' stalls.  The choir's in the choir.  Everybody else is in the pews, and one of
               the pews went in the wrong way round.  There should be two aisles.  The other one's still in Gravenmoor.
WHO            Pokemon aren't let in.  Nobody's told the candlestick, or the sword over the bench, or the bell.
WHERE THEY STAND  The bench 13,6 and 15,7; the clerk 11,9; the prisoner 13,10 between two guards; the witness 15,11.  The Wardens down x 8 from 13 to 16; the lawyers 19 and 20,12; the observers 18 to 21, from 13 to 16; the choir 15 to 17,16.
954's the cellar.  What's up here ends up down there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 27, 25; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('n', (5, 5, 20, 22), (10, 4, 16, 4), (12, 23, 14, 24)); box('a', (21, 9, 24, 19))                                     # the nave, with the altar end rounded off, and the one aisle that came
ROUND = {8: (11, 15), 9: (10, 16), 10: (9, 17), 11: (9, 17), 12: (9, 17), 13: (10, 16), 14: (11, 15)}                       # the daylight, a row at a time
DIM = {7: (11, 15), 8: (9, 17), 9: (8, 18), 10: (8, 18), 11: (8, 18), 12: (8, 18), 13: (9, 17), 14: (9, 17), 15: (11, 15)}        # and the edge of it
def floor(x, y): return 'fl_cream' if y in ROUND and ROUND[y][0] <= x <= ROUND[y][1] else 'fl_grey' if y in DIM and DIM[y][0] <= x <= DIM[y][1] else 'fl_crypt'
ROOM = dict(n=('night', 3, floor), a=('night', 3, floor))
h = Sketch(W, H, 59, rock('chalk'), "0-24| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_crypt')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM, skip=()):
    """Floors, the walls that stand over them, and the dark with an edge to it, all in real pieces, the way natural/rooms.py lays them.  ROOM: letter -> (wall, how many high, floor).  A wall is a paper (wl_) or a stone (ruin, water, tan, white);
    a floor is a piece, a number, or something that says which by the square."""
    trim = TRIM if callable(TRIM) else lambda x, y: TRIM; fl = f != ' '; wall = {}; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    def ground(x, y): q = ROOM[f[y, x]][2]; q = q(x, y) if callable(q) else q; return P1(q) if isinstance(q, str) else int(q)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][1]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (ROOM[f[y, x]][0], j, ROOM[f[y, x]][1], int(x), int(y)))
    for y in range(H):
        for x in range(W):
            if (x, y) in skip: continue
            if fl[y, x]: h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                k, j, n, a, b = wall[x, y]; same = lambda q: wall.get((q, y), (0, 9))[:2] == (k, j)
                if k in rooms.STONE:
                    R = rooms.STONE[k]; t = bit(*R['foot']) if j == 0 else bit(*R['top'][0 if not same(x - 1) and not fl[y, x - 1] else 2 if not same(x + 1) and not fl[y, x + 1] else 1]) if j == n - 1 else bit(*R['face'])
                    h.raws += [(0, x, y, ground(a, b) if j == 0 else t if j < n - 1 else NIGHT), (1, x, y, 0 if 0 < j < n - 1 else t), (2, x, y, 505)]
                else: h.raws += [(0, x, y, k(x, j, n, same(x - 1), same(x + 1)) if callable(k) else bit('wl_' + k, x % 5, 4 if j == 0 else 3)), (2, x, y, 505)]
                continue
            edge_ = trim(x, y); S = rooms.STONE.get(edge_); solid = edge_ in ('tan', 'white'); in2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y); C4 = ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))
            side = tuple(int(in2(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
            if S:
                name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), C4) if in2(*q)), None)
                near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
                h.raws += [(0, x, y, ground(*near) if near and name and not solid else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
            else:
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), C4) if in2(*q)), (1, 1)); h.raws += [(0, x, y, bit('wl_' + edge_, *at)), (2, x, y, 505)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(x, y, *rows): [T(t, (x + i, y + j)) for j, r in enumerate(rows) for i, t in enumerate(r) if t]                     # a piece that has no name, by its numbers
def bare(*at): h.raws.extend((2, x, y, 0) for x, y in at)                                                                     # where something hangs on a stone wall
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)                                                                  # some of the nameless pieces are only pictures to the game: these squares are shut
build('slate')
def window(x, y): block(x, y, (10305,), (10313,), (10321,))
CHAIR_W, CHAIR_E, PEW = 'mn_chairR_right', 'mn_chairR_left', 'mn_sofa_up'
# ================================ THE ALTAR END.  He sits where the candles were, and they've left him two
for x in (11, 13, 15): window(x, 1)
for x in (6, 8, 18, 20): window(x, 2)
window(23, 6)
T('mn_chairR_down', (13, 5)); T('mn_chair_down', (15, 6)); T('mn_dt_sw', (12, 7)); T('mn_dt_s', (13, 7)); T('mn_dt_se', (14, 7)); T('mn_dt_cand', (12, 7))
P(('mn_candelabra', 10, 4), ('mn_candelabra', 16, 4), ('mn_statue', 7, 5), ('mn_bust', 19, 5))
P(('mn_console', 9, 8),); T(2869, (9, 8)); T(5147, (11, 8))                                                       # the clerk's
# ================================ THE STALLS
T(CHAIR_W, (7, 13), (7, 15), (7, 16), (6, 12), (6, 14), (6, 17)); P(('mn_books', 5, 9),)
# ================================ THE AISLE THAT CAME.  Lawyers, observers, and the third row
P(('cr_ruin_p', 21, 9), ('cr_ruin_p', 21, 16)); P(('mn_console', 22, 11), ('mn_books2', 23, 8)); T('mn_trunk', (24, 12)); T(CHAIR_E, (19, 13), (20, 14), (19, 15), (22, 14), (20, 16), (23, 15), (22, 16), (23, 17)); T('mn_umbrella', (24, 17))
# ================================ THE CHOIR
P(('mn_harp', 18, 16), ('mn_bench', 15, 17))
# ================================ THE PEWS.  One of them's in backwards
P((PEW, 6, 19), (PEW, 9, 19), (PEW, 15, 19), (PEW, 18, 19), (PEW, 6, 21), ('mn_sofa', 9, 21), (PEW, 15, 21), (PEW, 18, 21))
# ================================ who's here.  They're fittings
L('HONEDGE', 12, 3, 'flies', [(12, 3)], face='down', why="is the sword over the bench.  It's been over it for two hundred years, and the Sovereign keeps thinking he's seen it look at him")
L('LITWICK', 17, 6, face='left', why="is one of the candles.  It's seen off three judges")
L('BRONZONG', 22, 9, 'flies', [(22, 9)], face='left', why="is the church bell.  It came in a crate marked 41, and it's still got the label")
L('MIMIKYU', 7, 19, 'flies', [(7, 19)], face='up', why="is on the back pew but one, being somebody's coat")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
