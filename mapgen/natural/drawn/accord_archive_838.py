"""The Accord Archive (838).
What it is: the first strongroom the Accord ever had, cut into the coast, and the sea got into it in the fourteenth year and stayed three hundred.  The tide only left this season.  It hasn't left altogether.
The big thing: the water going out.  It still stands either side of the way in, and you come up the room through three hundred years of what the sea does to a library: boards over the wet, then the line of weed where
the last tide stopped, then stone that's only damp, and at the top, round one brazier, the only dry floor in the place.
They knew it might flood.  Everything that mattered was put up in oilskin, and nobody's opened it since.
Who's here: what moved in while it was under, and hasn't been told.
The small places: the two cases, still wrapped; the high-water line; the top room, where a smith has been reading with a hammer on the page to keep it flat."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
P1 = K.P1; T = lambda t: P1(t) if isinstance(t, str) else int(t)
d = Canvas(35, 30, 'x')
def room(x0, y0, x1, y1, k='.'): d.g[y0:y1 + 1, x0:x1 + 1] = k
room(12, 6, 22, 11); room(6, 12, 28, 21); room(8, 22, 26, 23); room(10, 24, 24, 25); room(15, 26, 19, 28)        # the top room, the hall, and the low end, narrowing to the door
# ---- what's still standing: the west corner of the hall, and either side of the way in
for y, a, b in ((17, 6, 7), (18, 6, 8), (19, 6, 8), (20, 6, 9), (21, 6, 9), (22, 8, 9), (24, 10, 13), (25, 10, 13), (22, 22, 26), (23, 20, 26), (24, 20, 24), (25, 21, 24)): room(a, y, b, y, '~')
h = Sketch(35, 30, 59, rock('chalk'), "0-29| 0", d.text(), {}, water=('auto', 'Cave Pool', 'pf'), steps='chalk', ground=T('T_f0'))
IN = (h.c == '.') | (h.c == '~')
def ink(z, t, *at):
    for x, y in at: h.raws.append((z, x, y, T(t) if t else 0))
def lay(x, y, *ts):
    for z in range(3): ink(z, ts[z] if z < len(ts) else 0, (x, y))
for y, x in np.argwhere(~IN):
    x, y = int(x), int(y); g = lambda a, b: 0 <= a < 35 and 0 <= b < 30 and bool(IN[b, a]); lay(x, y, 'T_mP' if 'T_mP' in K.STAMPS else 'Y_mP', 'T_Nm' if g(x, y - 1) else 'T_E' if g(x + 1, y) else 'T_W' if g(x - 1, y) else 0)
def wall(x0, x1, y):
    for x in range(x0, x1 + 1):
        for j, r in enumerate(('lip', 'face', 'base')): lay(x, y + j, 'Y_mP', 'T_%s%s' % (r, 'w' if x == x0 else 'e' if x == x1 else 'm'))
wall(12, 22, 3); wall(6, 11, 9); wall(23, 28, 9)
# ---- the floor: flags, darker and wetter the lower you go
for y, x in np.argwhere(h.c == '.'):
    x, y = int(x), int(y); wet = y > 17 or (x, y) in ((7, 16), (8, 17), (9, 17), (12, 17), (14, 17), (18, 17), (19, 17), (21, 17), (23, 17), (26, 16), (27, 16), (28, 17))
    lay(x, y, 'T_f%d' % ((x * 3 + y) % 4), 'dye_blue1' if wet else 0)
# ---- boards over the wet, from the door up to the line; and the one rug, where it's dry enough to have one
for y in range(19, 28):
    for x in (16, 17, 18): lay(x, y, 'cv_raft_m')
for y in (8, 9, 10):
    for x in range(15, 20): ink(1, 'mn_rugR_' + (('n' if y == 8 else 's' if y == 10 else '') + ('w' if x == 15 else 'e' if x == 19 else '') or 'c'), (x, y))
def put(*t):
    for n, x, y in t: h.put(n, x, y)
# ---- the top room.  The Articles, the desk, the brazier, and his coat
put(('lm_case', 17, 5), ('mn_console', 17, 9), ('fw_brazier', 21, 7), ('mn_coat', 13, 5), ('mn_candelabra', 15, 5), ('mn_candelabra', 20, 5), ('mn_trunk_open', 14, 9), ('mn_trunk', 13, 9))
# ---- the hall: the shelves along the back wall, and the two cases nobody has unwrapped
put(('mn_bust', 7, 10), ('mn_books2', 8, 10), ('mn_books2', 10, 10), ('mn_books2', 23, 10), ('mn_books', 26, 10), ('mn_books2', 27, 10), ('mn_sheet_table', 10, 19), ('mn_sheet_table', 23, 19), ('mn_books2', 13, 14), ('mn_books2', 20, 14), ('mn_sheet_tall', 26, 14), ('mn_trunk', 25, 16))
# ---- where the last tide stopped
h.tile('cv_wrack', (9, 16), (13, 17), (20, 17), (27, 17)); h.tile('cv_kelp0', (11, 17), (15, 16), (24, 16)); h.tile('cv_kelp1', (19, 16), (22, 17), (10, 15))
h.tile('cv_barn', (8, 23), (26, 21), (14, 23), (20, 22), (12, 22)); h.tile('cv_kelp0', (14, 21), (20, 20), (12, 19)); h.tile('cv_wrack', (21, 19), (13, 23))
# ---- who's here
L = h.life
L('PYUKUMUKU', 15, 13, 'stands', face='down', why='was left on the top step when the tide went, and is waiting for it'); L('CORSOLA', 7, 19, 'swims', path=((7, 20), (8, 20)), why='grew up in the west corner, and thinks the shelves are a reef')
L('BINACLE', 9, 12, 'stands', face='down', why='has been on that shelf longer than most of the books'); L('DWEBBLE', 24, 17, 'stands', face='left', why='has moved out of its rock and into a deed box'); L('STARYU', 22, 24, 'swims', path=((23, 24), (23, 23)), why='is in what is left of the sea')
if __name__ == '__main__': h.paint(); print(len(h.alive), h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
