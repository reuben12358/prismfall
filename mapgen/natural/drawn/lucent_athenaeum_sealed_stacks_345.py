"""The Lucent Athenaeum, the Sealed Stacks (345).
WHO BUILT IT   The third Provost, the year after something got out of the reading room and was seen in Gravenmoor.
WHAT IT'S FOR  Books that aren't safe with people.  Everybody upstairs says it's the other way about.
THE BIG THING  It's a gaol, and the books are in it.  Every one's got a cell, with bars, and there's a warder.  There's one that's been writing all night and it's coming out between the bars.  There's one on a chain.  There's one that
               nobody's ever come to see.  And in one of them there's nothing but a shelf and a hole in the floor.
THE PLAN       A cell block.  Two rows of cells on each side, with their bars to the landing, and the warder's desk in the middle of it, where he can hear a foot put down.  The governor's room is at the top of the steps, and the one prisoner
               everybody's heard of is in there, under glass.
WHAT'S KEPT    The bells of the box across row 15 (12 to 20), and row 16 in front of them, are where they were.  Lorimer looks down from 17,19 to 17,22.
Same stone as the wing upstairs (344).  The stair at the bottom goes up to it."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 35, 31; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('g', (11, 6, 22, 10)); box('t', (15, 11, 19, 14))                                                       # the governor's room, and the steps
box('l', (12, 15, 21, 27), (16, 28, 18, 28))                                                            # the landing, and the stair up
box('l', (4, 15, 11, 16), (4, 22, 11, 23), (22, 15, 30, 16), (22, 22, 30, 24))                                # the walks along the cells
box('c', (4, 12, 6, 14), (8, 12, 10, 14), (24, 12, 26, 14), (28, 12, 30, 14), (4, 19, 6, 21), (8, 19, 10, 21), (23, 19, 30, 21))      # the cells, and the big one
box('v', (4, 26, 10, 28), (11, 27, 11, 27))                                                              # where you can talk to one
STEP = max(K.STAMPS['stw_stair_long']['layers'][z][1][1] for z in range(3))
ROOM = dict(g=('mahogany', 3, 'fl_parquet'), t=('white', 3, STEP), l=('white', 2, 'fl_grey'), c=('white', 2, 'fl_flag'), v=('parchment', 2, 'fl_plank'))
h = Sketch(W, H, 59, rock('chalk'), "0-30| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_grey')); h.wild[:] = False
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
SHELF, SHELVES, BOOK, PAGE = 'mn_books', 'mn_books2', 2892, 2869
def bars(x0, x1, y, *gate):
    """black iron, two high, with its foot on row y.  gate: where there's a way in"""
    for x in range(x0, x1 + 1):
        if x not in gate: T(689, (x, y - 1)); T(697, (x, y)); solid((x, y))
# ================================ THE TOP ROW.  Visiting allowed
bare((6, 10), (26, 10), (26, 11))
bars(4, 6, 14, 5); bars(8, 10, 14, 9); bars(24, 26, 14, 24); bars(28, 30, 14, 29)
P((SHELF, 4, 11),); T('mn_web_r', (6, 10))                                     # nobody's ever been to see these
P(('lm_cradle_cold', 6, 12),)
P((SHELVES, 9, 11),)                                                                                    # the last book nobody ever read, and what's behind it
h.raws += [(0, 26, 12, P1('mn_sideboard')), (1, 26, 12, BOOK), (2, 26, 12, 505)]; T('cv_chain', (26, 11), (26, 10))                    # the one on a chain
P((SHELF, 30, 11),); T('mn_tea', (29, 12))                                                                  # the one with a tea set
# ================================ THE BOTTOM ROW.  Visiting not allowed
bars(4, 6, 21); bars(8, 10, 21); bars(23, 30, 21)
T('cv_hole', (5, 20)); T('nt_rocks_s1', (4, 20)); T('nt_rocks_s0', (6, 19)); T('wr_sacks', (4, 19))                                 # it took eleven years
P((SHELVES, 8, 18),)                                                                                    # general population
h.raws += [(0, 27, 19, P1('mn_sideboard')), (1, 27, 19, BOOK), (2, 27, 19, 505)]; T('mn_dt_cand', (28, 19)); P((SHELF, 30, 18), (SHELF, 23, 18))               # the one that never stops writing
T(PAGE, (24, 19), (25, 20), (26, 20), (28, 20), (29, 20), (26, 19), (24, 20), (25, 22), (27, 22), (28, 23), (24, 23), (23, 22), (30, 23))
# ================================ THE WARDER
P(('mn_console', 14, 18), ('pf_bellpost', 20, 17), ('lm_arclamp', 13, 16), ('mn_clock', 21, 25)); T('mn_trunk_open', (14, 20)); T('mn_dt_cand', (14, 18))
# where you wait, with your shoes off
P(('mn_bench', 13, 25), ('mn_coat', 12, 23), ('hb_boxes', 19, 23)); T('mn_umbrella', (15, 25))
# ================================ THE GOVERNOR'S ROOM, and who's in it
T('mn_case_l', (16, 7)); T('mn_case_m', (17, 7)); T('mn_case_r', (18, 7)); T('lm_bars_l', (15, 8)); T('lm_bars_r', (19, 8)); T('mn_portK', (14, 4)); T('mn_portQ', (20, 4)); T('mn_sconce', (16, 4), (18, 4))
P((SHELVES, 21, 5), ('fw_stone', 21, 7), (SHELF, 11, 5), ('mn_console', 12, 9)); T(PAGE, (13, 9)); T('mn_chair_up', (22, 10))
# ================================ THE VISITING ROOM.  You sit on one side and it sits on the other
bars(5, 9, 27); T('mn_chair_up', (6, 28), (8, 28)); T('mn_chair_down', (6, 26)); h.raws += [(0, 8, 26, P1('mn_sideboard')), (1, 8, 26, BOOK), (2, 8, 26, 505)]; T('mn_sconce', (7, 24))
# ================================ who's here
L('KLEFKI', 15, 20, 'flies', [(15, 20)], face='right', why="is the keys.  It counts itself every night, and then it counts itself again")
L('NOIBAT', 20, 16, 'flies', [(20, 16)], face='down', why="is the other half of the bell.  You put your foot down, and it looks at Lorimer")
L('CATERPIE', 9, 20, 'flies', [(9, 20)], face='down', why="is a bookworm.  It got six months")
L('DIGLETT', 6, 20, 'flies', [(6, 20)], face='down', why="says it was like that when it got here")
L('RATTATA', 29, 24, face='left', why="collects the pages and takes them up to the kitchen.  It's having them bound")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
