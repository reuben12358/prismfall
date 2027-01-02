"""Vane Hall (383), in Gravenmoor.
WHO BUILT IT   A family with a lot of clocks.
WHAT IT'S FOR  Living in.  Nobody does.
WHAT'S HAPPENED SINCE   Nothing.  That's the trouble with it.
THE BIG THING  There's dust on every floor in the house, so they've all gone the same colour, and there's one clean path through it, as wide as one person.
               It starts at her chair in the parlour, at eleven o'clock.  It goes up to the nursery, and stops by the bed; along to the study, and stops at the desk; down the back stair, where somebody asked her something; and across the hall
               and out of the front door, at twenty to twelve.  It's the way she went.  The clocks along it stopped as she passed them.
               A Minccino does it every night.  It won't do the rest until she's back.
THE PLAN       A real house: a hall with a stair up the back of it, two rooms each side, and a back way for the maids.  The music room's the only one she didn't go in, and it's the only one with the sheet still on.
WHAT'S LEFT    What nobody'd buy.  The boy's things, that nobody would sell.  Boxes by the door, that the removers never came back for.
WHERE THINGS HAPPEN  Parlour 2-9 by 14-23; nursery 11-21 by 6-10; study 23-30 by 6-10; the maids' gallery 23-30 by 14-23; the hall 11-21 by 14-22.  The scenes go by which of those you're in, in that order."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 33, 27; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('m', (2, 7, 8, 11), (8, 12, 9, 16)); box('p', (2, 17, 9, 22), (4, 23, 9, 23), (10, 18, 10, 20))                          # the music room; the parlour
box('n', (11, 6, 20, 10), (21, 6, 21, 9)); box('s', (23, 6, 29, 10), (22, 8, 22, 9))                                        # the nursery; the study
box('h', (11, 14, 21, 22), (13, 23, 19, 23), (15, 24, 17, 25)); box('g', (23, 15, 30, 21), (22, 18, 22, 20), (23, 22, 27, 22))         # the hall; the maids' gallery
box('S', (15, 11, 17, 13), (27, 11, 28, 14))                                                                     # the stair, and the back stair
# ---- the way she went
WAY = [(6, 19), (7, 19), (8, 19), (8, 18), (9, 18), (10, 18), (11, 18), (12, 18), (13, 18), (14, 18), (15, 18), (15, 17), (15, 16), (15, 15), (15, 14),                                   # eleven o'clock, and she's laughing
       (15, 10), (15, 9), (15, 8), (16, 8), (17, 8), (18, 8), (19, 8), (20, 8), (21, 8), (22, 8), (23, 8), (24, 8), (24, 9), (25, 9), (26, 9), (27, 9), (27, 10),             # ten past, by the bed; twenty-five past, at the desk
       (28, 15), (28, 16), (28, 17), (28, 18), (28, 19), (28, 20), (27, 20), (26, 20), (25, 20), (24, 20), (23, 20), (22, 20), (21, 20), (20, 20), (19, 20), (18, 20), (17, 20),          # twenty-five to, and the maid
       (16, 20), (16, 21), (16, 22), (16, 23), (16, 24), (16, 25)]                                                 # twenty to
DUST, CLEAN = 'fl_plank', 'fl_oak'
fl_ = lambda x, y: CLEAN if (x, y) in WAY else DUST
ROOM = dict(m=('velvet', 3, fl_), p=('parchment', 3, fl_), n=('ivy', 3, fl_), s=('slate', 3, fl_), h=('mahogany', 3, fl_), g=('taupewall', 2, fl_), S=('mahogany', 3, 14328))
h = Sketch(W, H, 59, rock('chalk'), "0-26| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1(DUST)); h.wild[:] = False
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
build('night')
STOOL, PAGE, CLOCK = 5147, 2869, 'mn_clock'
# ================================ THE MUSIC ROOM.  She didn't go in
P(('mn_sheet_piano', 5, 6)); T('mn_web_l', (2, 4)); T('mn_web_r', (8, 4)); T('mn_door', (3, 10)); T('mn_dch_up', (6, 9)); T('mn_dch_left', (8, 10)); T('mn_sconce_off', (4, 5), (7, 5))
# ================================ THE PARLOUR, eleven.  Her chair, and the one she was laughing at
P(('mn_fire', 2, 16), (CLOCK, 6, 16))
T('mn_chairR_right', (5, 19)); T('mn_chair_up', (6, 21)); T('mn_tea', (5, 20)); P(('mn_sofa', 2, 21), ('mn_palm', 9, 21)); T('mn_deadplant', (2, 19)); T('mn_portX_c', (7, 15)); T('mn_sconce_off', (5, 15))
# ================================ THE NURSERY, ten past.  Nobody'd sell it
solid((13, 6), (14, 6), (13, 7), (14, 7), (13, 8), (14, 8)); block(13, 5, (2878, 2879), (2886, 2887), (2894, 2895), (2902, 2903))
P((CLOCK, 12, 5), ('mn_window', 16, 3)); T('mn_case_l', (18, 6)); T('mn_case_r', (19, 6)); T('mn_rocking', (19, 10)); T(PAGE, (12, 9), (13, 10), (17, 10)); T('mn_trunk', (20, 6)); T('mn_globe', (11, 8))
# ================================ THE STUDY, twenty-five past.  One letter
P((CLOCK, 24, 5), ('mn_books2', 25, 5), ('mn_books2', 28, 5), ('mn_console', 25, 8)); T(PAGE, (26, 8)); T('mn_dt_cand', (25, 8)); T('mn_portX_c', (27, 4))
# ================================ THE MAIDS' GALLERY, twenty-five to
P((CLOCK, 24, 15), ('mn_china', 29, 14), ('mn_coat', 26, 14)); T('mn_case_l', (25, 17)); T('mn_case_m', (26, 17)); T('mn_case_r', (27, 17)); T('hb_keg', (30, 18)); T('mn_umbrella', (30, 19))
for i in (0, 1): T(3358 + i, (24 + i, 21)); T(3374 + i, (24 + i, 22))
T(STOOL, (26, 22), (23, 21)); T('mn_dt_cand', (24, 21))
# ================================ THE HALL, twenty to.  The boxes they never came back for
P((CLOCK, 18, 14), ('hb_boxes2', 12, 21), ('hb_boxes', 20, 21), ('mn_console', 19, 17), ('mn_coat', 19, 22)); T('mn_hatboxes', (14, 22), (14, 23)); T('mn_trunk', (13, 23)); T('mn_portX_c', (12, 12)); T('mn_portX', (19, 12)); T('mn_sconce_off', (14, 12), (18, 12)); T('mn_web_l', (11, 11)); T('mn_web_r', (21, 11))
# ================================ who's here
L('MINCCINO', 12, 18, 'walks', [(12, 18), (13, 18), (14, 18), (15, 18), (15, 17), (15, 16)], face='right', why="does it every night, from the chair to the front door.  It won't do the rest until she's back")
L('BANETTE', 14, 7, 'flies', [(14, 7)], face='right', why="was his.  He's sixteen now, and nobody's told it")
L('ROTOM', 18, 14, 'flies', [(18, 14)], face='down', why="gets into the clock every night to see if it'll go.  It's very good with clocks, and it won't")
L('SPINARAK', 3, 5, 'flies', [(3, 5)], face='down', why="did the curtains in the music room.  It's the only one who's made anything in here since")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
