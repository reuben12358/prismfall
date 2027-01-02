"""The Temple of the Noon Sun (606).
WHO BUILT IT   People who only ever wanted to know one thing, which was when it was noon.
WHAT IT'S FOR  That.  There's a hole in the roof and a dial under it.  Now Sona lives in it, and the hole's full of sand.
THE BIG THING  She keeps house round the clock.  The dial's the middle of the room, and everything she owns is stood round it at the time she needs it, so she only ever has to go round once.
                 six in the morning, a tub of water   eight, breakfast   ten, the plants   two, the washing's dry   four, tea, and a chair in case somebody comes
                 six, the fire   eight, a book   ten, the harp   midnight, a mat   and three in the morning, if she's awake, a candle and somebody to write to
               At noon there's nothing at all.  There's only Noon.
THE PLAN       Round, because the sun is.  It goes clockwise, with noon at the top and midnight by the door, and six o'clock has a stone on each side.
THE SAND       It came down the hole in the spring.  Three heaps of it are in the way (6,8  9,5  12,8).  There's one more by the wall, and that one's a Sandygast.
The dial's the lead's wheel, and this is the room it's for: the Espeon sleeps on the middle of it (9,8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 20, 18; P1 = K.P1
f = np.full((H, W), ' ')
ROWS = {3: (6, 12), 4: (5, 13), 5: (4, 14), 6: (3, 15), 7: (3, 15), 8: (2, 16), 9: (2, 16), 10: (3, 15), 11: (3, 15), 12: (4, 14), 13: (5, 13), 14: (7, 12), 15: (8, 11), 16: (9, 10)}      # a round room, a row at a time
for y, (a, b) in ROWS.items(): f[y, a:b + 1] = 't'
INNER = {5: (7, 11), 6: (6, 12), 7: (5, 13), 8: (5, 13), 9: (5, 13), 10: (6, 12), 11: (7, 11)}                                                                               # inside the hours
ROOM = dict(t=('tan', 3, lambda x, y: 'fl_yellow' if y in INNER and INNER[y][0] <= x <= INNER[y][1] else 'fl_tancheck'))
d = Canvas(W, H, '.'); d.area('_', (7, 3), (13, 3), (13, 5), (11, 5), (11, 6), (8, 6), (8, 5), (7, 5)); d.area('_', (5, 7), (7, 7), (7, 9), (5, 9)); d.area('_', (12, 7), (14, 7), (14, 9), (12, 9))       # where the sand's run to
h = Sketch(W, H, 57, rock('sand'), "0-17| 0", d.text(), {}, roads=[('patch', 'E_floorpatch_')], steps='sand', ground=P1('fl_tancheck')); h.wild[:] = False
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
build('tan')
STOOL, PAGE = 5147, 2869
# ================================ NOON
P(('lm_sun', 7, 6),)
P(('fw_stone', 4, 7), ('fw_stone', 15, 7), ('pf_bellpost', 13, 3))                                         # the two sixes, and the bell
T('cv_tools', (8, 4)); P(('cv_drift', 7, 3),)                                                             # the spade
# ================================ HER DAY
P(('hb_barrel2', 2, 8),)                                                                                # six
T('mn_table_s', (3, 6)); T('mn_dt_plate', (3, 6)); T(STOOL, (3, 7))                                              # eight
T('mn_fern', (4, 5)); T('mn_orchid', (5, 4))                                                               # ten
P(('hb_washline', 10, 3),)                                                                             # two
T('mn_tea', (15, 6)); T('mn_dch_left', (14, 5)); T(STOOL, (14, 6))                                              # four
T('wr_firering', (16, 9)); T('hb_keg', (16, 8))                                                            # six
P(('mn_books', 15, 10),); T('mn_dt_cand', (14, 12))                                                           # eight
P(('mn_harp', 13, 12),)                                                                                # ten
P(('mn_mat', 11, 14),)                                                                                 # midnight
T('mn_sideboard', (5, 12)); T('mn_dt_cand', (5, 12)); T(STOOL, (6, 13)); T(PAGE, (5, 13))                            # three in the morning
# ================================ who's here
L('SANDYGAST', 14, 11, face='left', why="isn't one of the three.  It's been dug twice and it hasn't liked to say")
L('SUNKERN', 5, 5, face='right', why="is one of the plants.  It can't see the sun down here, and it faces the right way anyway")
L('BALTOY', 4, 10, 'walks', [(4, 10), (4, 11), (5, 11), (6, 11), (7, 11), (8, 11), (9, 11), (10, 11), (11, 11), (12, 11)], face='right', why="goes round once a day.  It's the only hand the clock's got left")
L('FLETCHLING', 2, 8, 'flies', [(2, 8)], face='right', why="does six o'clock.  Nobody's ever asked it to do any of the others")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
