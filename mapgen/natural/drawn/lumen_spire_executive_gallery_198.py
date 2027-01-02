"""The Lumen Spire, the Executive Gallery (198).
WHO BUILT IT   Whoever had the Directorate before.  He liked mahogany.
WHAT IT'S FOR  Three very senior people.  And there's a house in it.
THE BIG THING  The house.  The Director's people found it under the Sump, on the sea bed, with the jars still on the shelf.  He had it brought up in numbered pieces and put back together on the carpet, wall by wall, the way it stood, so that
               everybody up here would know what they're standing on.  They're the only walls there are on this floor.  So the executives moved in.
THE PLAN       A big carpeted floor with the ground plan of a small house on it: a front door, a main room, a kitchen on the left, a yard on the right.  One of them's got the kitchen.  One's got the yard, and has put up a parasol.  The one in
               the middle's got the front door, so everybody who comes out of the lift walks through his office.
WHAT'S LEFT    The pieces nobody can work out are in boxes by the west wall.
The same house as 185, 186, 983, 940, 951, 952 and 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
from natural.indoors import *
W, H = 31, 19
f = plan(W, H)
box(f, 'c', 3, 3, 25, 11); box(f, 'c', 3, 12, 23, 14); box(f, 'c', 8, 15, 21, 16); box(f, 'c', 14, 17, 16, 18)                             # the carpet, and the lift you came up in
box(f, 's', 26, 3, 28, 6)                                                                                     # the other lift.  The carpet stops
h = Sketch(W, H, 60, rock('chalk'), "0-18| 0", Canvas(W, H, '.').text(), {}, steps='chalk', ground=P1('fl_navy')); h.wild[:] = False
papered(h, f, dict(c=('mahogany', ['fl_navy'], 3), s=('steel', ['fl_tread'], 3)), 'wl_mahogany')
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
def block(t, w, n, x, y): [T(t + j * 8 + i, (x + i, y + j)) for j in range(n) for i in range(w)]
def solid(*at): h.raws.extend((2, x, y, 505) for x, y in at)
def floor(n, x0, y0, x1, y1): h.raws.extend((0, x, y, P1(n)) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1))
# ================================ THE HOUSE
floor('fl_flag', 9, 6, 12, 13); floor('fl_tancheck', 13, 6, 18, 13)
yard = np.zeros((H, W), bool); yard[8:13, 18:24] = True; yard[12:14, 19:23] = True; sh = shapes(yard); h.raws += [(1, int(x), int(y), P1('E_floorpatch_%02d' % sh[y, x])) for y, x in np.argwhere(yard)]
COPE, FACE, FOOT = 22457, 22460, 22463
def broken(x, y, cols):
    """the wall where the top's gone: as much of it as they found"""
    for i, c in enumerate(cols): T(24711 + c, (x + i, y)); T([24718, 24719, 24720, 24721, 24722, 22460, 24723][c], (x + i, y + 1)); T(FOOT, (x + i, y + 2))
# ---- the back wall: three rooms long, and the left half of it lost its top
h.wall(8, 8, 5, 't', ends=(True, False)); broken(9, 5, (1, 2, 3, 4)); h.wall(13, 20, 5, 't', ends=(False, True))
# ---- the front: the door, and what's each side of it
h.wall(8, 8, 12, 't', ends=(True, False)); broken(9, 12, (5, 1, 2, 3)); h.wall(13, 13, 12, 't'); P(('stt_gate_open', 14, 12)); h.wall(17, 18, 12, 't', ends=(False, True))
# ---- the walls that run away from you, with the doorways the family used
h.wall_away(8, 6, 13, 't', 'e'); h.wall_away(13, 6, 9, 't', 'w'); h.wall_away(18, 6, 9, 't', 'w')
# ================================ THE KITCHEN.  The hearth, the jars, and the Curator, who's supposed to be looking after it
T('wr_firering', (9, 8)); T('mn_plinth', (10, 8), (11, 8), (12, 8))
h.raws += [(1, 9, 9, 15696), (1, 9, 10, 15704), (1, 10, 10, 15705), (1, 9, 11, 15712), (1, 10, 11, 15723), (1, 11, 11, 15725)]; solid((9, 9), (9, 10), (9, 11), (10, 11), (11, 11))
# ================================ THE MAIN ROOM.  He's got the sofa, and a lot of people going past
P(('mn_clock', 14, 6), ('mn_sofa', 15, 8)); T('mn_chairR_down', (17, 8)); h.raws += [(1, 16, 9, 15713), (1, 17, 9, 15725)]; solid((16, 9), (17, 9))
# ================================ THE YARD.  There's a well.  There's a parasol, and it's the thirty-ninth floor
P(('umbrella2', 21, 8), ('wr_well', 19, 12))
# ================================ WHAT THEY CAN'T FIND A PLACE FOR
P(('hb_boxes', 4, 12), ('hb_boxes2', 6, 13), ('stt_rubble', 3, 13), ('stt_rubble', 7, 11), ('fw_stone', 3, 10)); T('lm_junk0', (5, 11)); T('hb_rope', (5, 14))
P(('lm_case', 5, 6),)
# ================================ THE GRID.  Somebody has to watch it, and there wasn't a room left
P(('lm_monitors', 22, 5),); T('mn_chair_up', (23, 7))
# ================================ THE OTHER LIFT
h.raws += [(0, 28, 2, P1('lm_pdoor_open')), (2, 28, 2, 0)]; T('wr_dial', (28, 1)); T('lm_alarm_on', (26, 1)); T('lm_gearbox', (27, 2)); T('mn_chair_left', (28, 5)); T('mn_umbrella', (28, 6)); P(('lm_rack', 26, 2))
# ================================ THE WALL: the picture, and everybody who's had the corner office
P(('mn_company', 8, 1), ('mn_window_bare', 12, 0), ('mn_window_bare', 16, 0), ('mn_window_bare', 20, 0)); T('mn_portQ', (4, 1)); T('mn_portL', (5, 1)); T('mn_portF', (6, 1)); T('mn_sconce', (7, 1), (10, 1), (14, 1), (18, 1), (22, 1), (24, 1))
P(('lm_plant', 8, 15), ('lm_plant', 21, 15), ('mn_palm_big', 23, 9)); P(('mn_sofa_up', 10, 16), ('hb_boxes2', 18, 15)); T('mn_trunk', (20, 16)); T('mn_chair_right', (20, 11))
# ================================ who's here
L('GOLETT', 20, 9, face='down', turns=False, why="came with the house.  It was standing in the yard when they found it, so they stood it in the yard")
L('SINISTEA', 12, 8, 'flies', [(12, 9)], face='down', why="came with the jars")
L('PERSIAN', 15, 8, 'flies', [(15, 8)], face='down', why="belongs to the one in the middle.  It's the only one up here who likes the arrangement")
L('MAGNEMITE', 24, 6, 'flies', [(24, 5)], face='left', why="watches the grid while whoever it is has lunch")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
