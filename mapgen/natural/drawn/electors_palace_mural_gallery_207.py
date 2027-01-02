"""The Elector's Palace, the Mural Gallery (207).
WHO BUILT IT   People who'd seen something, and wanted to be believed about it.
WHAT IT'S FOR  Saying what went wrong, in coloured stone, as big as the wall would take.
WHAT'S HAPPENED SINCE   It's been closed for restoration.  Every picture's been covered up a different way.
THE BIG THING  The four pictures.
                 1. a gold king under a red sun, with white roofs and a harbour at his feet.  Somebody's painted his face out
                 2. a wheel of light coming down on a bare shore.  The left of it's been plastered, and the plaster's good
                 3. seventeen colours round one blank stone.  The curator's cleaned this one herself, at night, and it's the only one you can see the whole of
                 4. a gold city going into the sea, and everybody leaving.  There's a curtain.  You can see the sea's end of it
THE PLAN       A crooked long room, with a bay in the wall for every picture, since it was the back of the old town wall before it was anything.
HIS OWN        In the bottom corner, with a chair to sit in and some dates: the Elector's having himself done.  He's going to be gold, and he's going to have his hand out.
WHERE SCENES HAPPEN  In front of the third, rows 5 to 7 from 23 to 31.  The rock on the hatch at 12,8 is a door for later."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 41, 15; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, *at):
    for x0, y0, x1, y1 in at: f[y0:y1 + 1, x0:x1 + 1] = k
box('b', (4, 5, 10, 5), (13, 5, 19, 5), (22, 5, 28, 5), (31, 5, 37, 5))                                         # a bay for every picture
box('h', (2, 6, 37, 10), (38, 7, 39, 9), (39, 10, 39, 10), (4, 11, 12, 12), (13, 11, 22, 11), (26, 11, 36, 11), (29, 12, 34, 12))       # the crooked room, and the door
ROOM = dict(b=('harvest', 4, 'fl_sunset'), h=('harvest', 3, lambda x, y: 'fl_umber' if (x, y) == (12, 8) else 'fl_clay'))
h = Sketch(W, H, 59, rock('chalk'), "0-14| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_clay')); h.wild[:] = False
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
build('harvest')
# ================================ THE PICTURES.  A letter's a stone
STONES = dict(o='fl_umber', r=5489, b=12409, w='fl_cream', g=5540, S='fl_pink', c='fl_carpet', n='fl_navy', v='fl_amethyst', d='fl_diamond', e='fl_sage', u='fl_sunset', y='fl_yellow', k='fl_dark', i='fl_seatile', a='fl_grey', m='fl_mauve', t='fl_tread',
              q='fl_brick', R='fl_rose', l='fl_lattice', T='fl_taupe', p='fl_clay', x=10389)
def picture(x, y, *rows):
    for j, r in enumerate(rows):
        for i, k in enumerate(r):
            if k != '.': h.raws.append((0, x + i, y + j, STONES[k] if isinstance(STONES[k], int) else P1(STONES[k])))
picture(4, 1, 'oSoyooo', 'ooggggg', 'ooogooo', 'wbwgwbw')                                                    # the king with his hand out, over the harbour.  The clean square's his face
picture(13, 1, 'wwooyyy', 'wwooyyy', 'wwgyyoo', 'wbbyooo')                                                   # the wheel, and the shore, and him on his knees
picture(23, 1, '.cuy.', 'exlnd', 'rvwbq', 'kiamt')                                                          # the Jewel: seventeen, and a blank
picture(31, 1, 'oooogyg', 'oooggbb', 'ooggbbb', 'oobbbbb')                                                    # the city, going
# ================================ 1. being cleaned.  Three coats of it
P(('cv_ladder', 5, 4),); T('pf_p_vat_y', (4, 6), (10, 6)); T('pf_p_vat_r', (11, 6)); P(('lm_cobbler', 7, 9),)
# ================================ 2. being plastered.  It's stopped for lunch
P(('mn_oculus', 17, 1),); T('cr_yellow_c', (16, 2)); T('wr_sacks', (13, 6), (12, 6)); T('hb_keg', (14, 6))
# ================================ 3. hers
P(('hb_banner', 21, 2), ('hb_banner', 29, 2), ('lm_arclamp', 22, 3)); T('mn_dt_cand', (28, 5)); T('hb_keg', (25, 10)); T(5147, (22, 10))
# ================================ 4. curtained
P(('gw_drape0', 31, 1), ('gw_drape1', 33, 1)); T('lm_bars_l', (32, 6)); T('lm_bars_r', (35, 6))
# ================================ HIS.  The chair, the dates, what's going to be behind him, and a very big canvas
P(('mn_flats', 5, 10),); T('mn_chairR_down', (6, 12))
block(9, 10, (11915, 11916, 11917), (11923, 11924, 11925), (11931, 11932, 11933)); solid(*[(x, y) for x in (9, 10, 11) for y in (11, 12)])
T(5540, (10, 11)); T('pf_p_vat_y', (12, 12)); T('mn_tea', (7, 12))
# ================================ and where you'd sit to look, if it was open
P(('lm_cobbler', 23, 10), ('mn_bench', 15, 10), ('mn_bench', 18, 11), ('mn_palm_big', 30, 9), ('hb_boxes', 33, 11), ('mn_palm', 2, 9))
# ================================ who's here
L('SMEARGLE', 8, 11, 'flies', [(8, 11)], face='left', why="has done the gold.  It's waiting to be told how much of him there is")
L('MEOWTH', 6, 12, 'flies', [(6, 12)], face='down', why="sits for him when he's busy.  It's got the hand right")
L('TINKATINK', 19, 7, face='up', why="has got the hammer, and a list of what's to come off, and it can't read")
L('SIGILYPH', 30, 5, 'flies', [(30, 5)], face='left', why="was here before the gallery was.  It looks at the third one and then it looks at you")
L('SANDSHREW', 36, 10, face='up', why="keeps coming up through the floor to see if it's open yet")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
