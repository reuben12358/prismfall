"""Pit Stop (735): the hole with the ladder in it, in front of the core, on the second floor of Stormwatch Spire.
What it is: the bottom of the core.  They laid a ring of good smooth road round it, for the inspector, who had a trolley.  He went round once a year and wrote down that it was fine.
What's happened since: some Varoom found it.
The big thing: it's a racetrack.  It's been the same race for nine years.  Nobody knows who's winning.  They all do.
Who's here: three Varoom, flat out.  A Revavroom in the pits, up on blocks, with a crew all over it: two Pawmot, who've got it down to four seconds, and a Klang, who's the spare gears.  One of its wheels is an Electrode.  Nobody's told
it, and nobody's told the Electrode.  There's a Zebstrika stood on the line.  They hadn't got a flag.  A Bronzong's ready to ring for the last lap.  A Delibird sells the buns.
0 all of it.
Where things are: the candy's in the pits; the ether's on the far bend, where people stand if they want to see a crash; the firestone fell out of somebody in the third year."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural import rooms
NAME = "Pit Stop"
W, H = 30, 26; P1 = K.P1
MOVED = {(6, 9): (17, 13), (11, 10): (3, 5), (15, 7): (25, 18)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); box = lambda x0, y0, x1, y1: A((x0, y0), (x1 + 1, y0), (x1 + 1, y1 + 1), (x0, y1 + 1))
floor = box(2, 5, 27, 18) & ~box(2, 17, 3, 18) | box(13, 19, 17, 20) | box(14, 21, 16, 22)
d = Canvas(W, H, '.')
d.area('_', (6, 5), (24, 5), (26, 7), (27, 9), (27, 14), (25, 17), (23, 18), (7, 18), (5, 16), (3, 14), (3, 8)); d.area('.', (8, 8), (22, 8), (24, 10), (24, 13), (22, 15), (8, 15), (6, 13), (6, 10))
h = Sketch(W, H, 57, rock('slate'), "0-25| 0", d.text(), {}, roads=[('street', 'iron')], shade='n', hedge='night', ground=P1('fl_grey'), ease=False); h.ridges = True
bit = lambda n, c, r: max(int(K.STAMPS[n]['layers'][z][r][c]) for z in range(3))
def papered(floor, paper, boards, high=2):
    """a room somebody built: the floor, its walls `high` squares tall, and the tops of them, all in one real set"""
    wall = {}
    for y, x in np.argwhere(floor):
        if y and not floor[y - 1, x]:
            for k in range(high):
                if y - 1 - k >= 0 and not floor[y - 1 - k, x]: wall[int(x), int(y) - 1 - k] = 4 if k == 0 else 3
    inn = lambda x, y: 0 <= x < W and 0 <= y < H and (bool(floor[y, x]) or (x, y) in wall)
    for y in range(H):
        for x in range(W):
            if floor[y, x]: h.raws.append((0, x, y, P1(boards))); continue
            if (x, y) in wall: t = (bit(paper, x % 5, wall[x, y]), 0, 505)
            else:
                side = tuple(int(inn(*q)) for q in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)))
                at = rooms.EDGE[side] if any(side) else next((p for p, q in zip(((5, 3), (6, 3), (5, 4), (6, 4)), ((x + 1, y + 1), (x - 1, y + 1), (x + 1, y - 1), (x - 1, y - 1))) if inn(*q)), (1, 1)); t = (bit(paper, *at), 0, 505)
            h.raws += [(z, x, y, t[z]) for z in (0, 1, 2)]
papered(floor, 'wl_engine', 'fl_tread')
h.raws += [(1, 15, y, P1('mn_ladder')) for y in (22, 23)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the line
h.raws += [(1, 15, y, P1('fl_lattice')) for y in (15, 16, 17)] + [(1, 16, y, P1('fl_lattice')) for y in (15, 16, 17)]
# ---- the foot of the core, in the middle of it all
P(('lm_pylon', 14, 7), ('lm_gen', 12, 9), ('lm_gen', 16, 9))
L('VAROOM', 8, 16, 'flies', [(22, 16), (25, 13), (25, 9), (22, 6), (8, 6), (4, 9), (4, 13)], face='right', why="in front")
L('VAROOM', 25, 9, 'flies', [(22, 6), (8, 6), (4, 9), (4, 13), (8, 16), (22, 16), (25, 13)], face='up', why="in front")
L('VAROOM', 8, 6, 'flies', [(4, 9), (4, 13), (8, 16), (22, 16), (25, 13), (25, 9), (22, 6)], face='left', why="in front.  It's been lapped twice, or the other way about")
# ---- the pits
P(('hb_boxes', 8, 9), ('hb_barrel2', 7, 11), ('hb_barrel', 8, 11), ('lm_desk', 9, 14), ('lm_speaker', 11, 13), ('lm_rack', 10, 8)); T('cv_tools', (12, 13)); T('hb_keg', (7, 13), (8, 13)); T('hb_rope', (13, 12)); T('lm_cables', (11, 11), (18, 11)); T('wr_sacks', (9, 13))
# ---- where you get a bun, and where you sit
P(('lm_kiosk', 20, 9), ('lm_bench', 20, 13), ('lm_arclamp', 22, 12), ('lm_news', 23, 10))
# ---- sacks on the bends, for when it goes wrong
T('wr_sacks', (4, 5), (5, 5), (26, 5), (27, 6), (27, 15), (26, 17), (4, 17), (2, 7)); T('hb_buoy', (27, 8), (2, 15))
L('REVAVROOM', 10, 12, 'flies', [(10, 12)], face='right', turns=False, why="in the pits.  Came in for a wheel in the second year")
L('ELECTRODE', 11, 12, 'flies', [(11, 12)], face='down', turns=False, why="is a wheel.  Thinks it's come to watch")
L('PAWMOT', 9, 11, face='right', why="four seconds.  They've been four seconds for two years"); L('PAWMOT', 12, 11, 'flies', [(12, 11)], face='left', why="does the other side"); L('KLANG', 13, 13, 'flies', [(13, 13)], face='left', why="the spare gears.  Hopes it won't come to that")
L('ZEBSTRIKA', 17, 14, face='down', turns=False, why="they hadn't got a flag"); L('BRONZONG', 19, 14, face='down', why="rings for the last lap.  It's had its mouth open since the spring")
L('DELIBIRD', 20, 11, face='down', why="does the buns.  They're what's in the sack"); L('SANDSHREW_1', 21, 13, 'flies', [(21, 13)], face='down', why="has backed the one in front")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
