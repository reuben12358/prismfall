"""Hearthguild Hall (244).
WHO BUILT IT   The guild, round a rock.
WHAT IT'S FOR  Arguing.
WHAT'S HAPPENED SINCE   Three hundred years of arguing, and chestnuts.
THE BIG THING  The table.  It's one lump of black stone that came out of the mountain before any of them did.  They couldn't shift it, so they put the hall up round it and everybody brought a chair.  No two of the chairs match.
THE PLAN       It's the fort it looks like from outside: square, thick, and whitewashed.  The thickest wall's got the forge in it, and next to the forge there's a small fire for anybody who's cooking, and in between them, behind a grille,
               there's a stone.
WHO IT ISN'T   The Dominar's.  There's not a red flag in the place, and that's on purpose.
Scenes cross this room four times.  Kept clear for them: columns 6, 9, 11, 13 and 14, and rows 8 and 13."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
W, H = 21, 18; P1 = K.P1
f = np.full((H, W), ' ')
def box(k, x0, y0, x1, y1): f[y0:y1 + 1, x0:x1 + 1] = k
box('h', 3, 5, 17, 14); box('h', 8, 15, 12, 15); box('h', 9, 16, 11, 17)
ROOM = dict(h=(['fl_clay'], 4))
fire = np.zeros((H, W), bool); fire[3:5, 4:7] = True
d = Canvas(W, H, '.'); d.g[fire] = '~'
h = Sketch(W, H, 61, rock('basalt'), "0-17| 0", d.text(), {}, water=('auto', 'Magma', 'pf'), steps='basalt', ground=P1('fl_clay')); h.wild[:] = False
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
NIGHT = bit('wl_cream', 1, 1)
def build(TRIM):
    """floors, the stone that stands over them, and the dark with the top of a wall round it: real pieces, the way natural/rooms.py lays them"""
    fl = f != ' '; wall = {}; S = rooms.STONE[TRIM]; ins = lambda x, y: 0 <= x < W and 0 <= y < H and bool(fl[y, x] or (x, y) in wall)
    for y, x in np.argwhere(fl):
        for j in range(ROOM[f[y, x]][1]):
            if y - 1 - j < 0 or fl[y - 1 - j, x]: break
            wall.setdefault((int(x), int(y) - 1 - j), (j, ROOM[f[y, x]][1], int(x), int(y)))
    def ground(x, y):
        F = ROOM[f[y, x]][0]; t = F[(x + y * 3) % len(F)]; return t if isinstance(t, int) else P1(t)
    for y in range(H):
        for x in range(W):
            if fl[y, x]: h.raws.append((0, x, y, ground(x, y))); continue
            if (x, y) in wall:
                j, n, a, b = wall[x, y]; t = bit(*S['foot']) if j == 0 else bit(*S['top'][0 if (x - 1, y) not in wall and not fl[y, x - 1] else 2 if (x + 1, y) not in wall and not fl[y, x + 1] else 1]) if j == n - 1 else bit(*S['face'])
                h.raws += [(0, x, y, ground(a, b) if j == 0 else t if 0 < j < n - 1 else NIGHT), (1, x, y, 0 if 0 < j < n - 1 else t), (2, x, y, 505)]; continue
            solid = TRIM in ('tan', 'white'); ins2 = lambda a, b: ins(a, b) and not (solid and (a, b) in wall and b > y)                            # a town wall has its own top: nothing over it
            side = [ins2(*q) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))]; name = ''.join(k for k, q in zip('nswe', side) if q) or next((k for k, q in zip(('SE', 'SW', 'NE', 'NW'), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if ins2(*q)), None)
            near = next((q for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)) if 0 <= q[0] < W and 0 <= q[1] < H and fl[q[1], q[0]]), None)
            h.raws += [(0, x, y, ground(*near) if near and name and not solid else NIGHT), (1, x, y, bit(*S[name]) if name else 0), (2, x, y, 505)]
build('white')
h.raws = [r for r in h.raws if not fire[r[2], r[1]]]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def behind(*at): h.raws.extend((2, x, y, 0) for x, y in at)
h.raws += [(2, x, 17, 505) for x in (9, 10, 11)]
# ================================ THE WALL.  The forge; the stone; the chestnuts
P(('stw_arch_wide', 3, 2), ('mn_fire_lit', 12, 3)); T('hb_bollard0', (6, 5)); T('cv_tools', (4, 5)); T('pf_lstring0', (8, 2)); T('pf_lstring1', (9, 2), (11, 2)); T('pf_lstring2', (10, 2), (12, 2))
h.raws += [(z, 10, y, t) for y, r in ((3, 0), (4, 1)) for z, t in ((0, bit('cr_clear_e', 0, r)), (1, P1('mn_trap') if r else 0), (2, 505))]
[T(bit('stw_channel', c, r), (15 + c, r)) for c in (0, 1, 2) for r in (5, 6)]                                         # the trough
# ================================ THE TABLE
for i, x in enumerate(range(8, 13)): (x, 10) == (10, 10) or T(16528 + (i > 0), (x, 10)); T(16536 + (i > 0), (x, 11))
T('mn_dt_cand', (9, 10), (12, 10)); T('mn_dt_plate', (11, 10)); h.raws += [(0, 10, 10, 16529), (1, 10, 10, 2861), (2, 10, 10, 505)]; T(3327, (8, 10), (12, 11))
# ---- and a chair each
T('mn_chairR_right', (7, 10)); T('mn_dch_down', (8, 9)); T('mn_chair_left', (13, 10)); T(5147, (12, 9)); T('mn_chairR_up', (8, 12)); T('hb_keg', (9, 12)); T('mn_dch_up', (10, 12)); T('mn_trunk', (11, 12)); T('mn_rocking', (12, 12))
# ================================ the book, the barrel, and what's waiting to be picked up
h.raws += [(0, 16, 9, P1('mn_sideboard')), (1, 16, 9, 2861), (2, 16, 9, 505)]; P(('hb_cask', 17, 9), ('hb_barrels', 17, 12), ('wr_rack', 3, 7), ('hb_boxes', 3, 13), ('mn_books', 17, 7)); T('wr_sacks', (5, 14), (3, 12)); T('hb_rope', (16, 14)); T('mn_umbrella', (12, 15))
# ================================ who's here
L('VOLTORB', 14, 5, 'flies', [(14, 5)], face='left', why="has heard what he says about chestnuts")
L('TINKATINK', 4, 7, face='right', why="has borrowed a hammer.  They'll notice when they need it")
L('CARKOL', 3, 10, 'sleeps', face='right', why="is the coal.  They take a bit off it when they're short, and it grows back")
L('SLUGMA', 5, 4, 'flies', [(5, 4)], face='down', why="keeps the forge in overnight")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
