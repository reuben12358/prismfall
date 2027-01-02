"""Aurelia, the Gilded Throne Vault (826).  The Sun Court.
1. What it is: every light in Aurelia is still on, except in here.
2. The one big thing: the round court, with eighteen lamps standing in a ring round an empty hand, all of them out.  Seventeen scars go out from the hand across the floor, one to a lamp, from the day it broke.
   To the eighteenth lamp there's no scar.  There's one person's footprints instead, going the other way: down the steps, along the carpet and out.
3. Who lives here: whoever was told to stay, and whoever never got out.
Art to ask for, and what stands in for each: six mural panels (a length of gold wall and a portrait); the throne (a red chair); the open golden hand (a cold cradle); eighteen Plate-lamps (street lamps, off).
4. Small places: the supper, laid for afterwards; the winding room, where they worked the shafts from; the west alcove, and what sits where the light would come down; the guard of honour, still drawn up.
Which way it fell: over to the right, the same as the rest.  The left-hand moat's nearly dry and the right-hand one's over its edge.
The sea's outside here too, but there's nothing on to see it by."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 45, 50; P1 = K.P1; SEA = RC.vauto('rejuvenation', 'Sea deep', 0)
class Vault(Hung):
    """Rooms with the dark round them.  h.sky is the sea outside with no light on it, and it's solid; the walls stand in it, in h.iron"""
    def roles(self): self.bad = []; return {}
    def late(self, L):
        Sketch.late(self, L); s = shapes(self.in_)
        for y, x in np.argwhere(self.sky): L[:, y, x] = P1('lm_deep%d' % ((x * 7 + y * 5 + x * y) % 37 == 5)), 0, 0
        for y, x in np.argwhere(self.in_): L[0, y, x] = SEA + s[y, x]
        for z, x, y, t in self.iron: L[z, y, x] = t
d = Canvas(W, H, "'")
# ================ the court, which is round, and built up on its own drum
d.area('.', (16, 6), (29, 6), (32, 8.5), (34, 11.5), (34, 15.5), (32, 18.5), (29, 21), (16, 21), (13, 18.5), (11, 15.5), (11, 11.5), (13, 8.5)); COURT = d.g == '.'
# ================ the nave, the moats, the alcoves, and the two rooms by the door
for x0, y0, x1, y1 in ((17, 24, 27, 47), (11, 24, 16, 37), (28, 24, 33, 37), (3, 27, 9, 34), (35, 27, 41, 34), (4, 38, 40, 39), (8, 40, 16, 46), (28, 40, 37, 46)): d.g[y0:y1 + 1, x0:x1 + 1] = '.'
FLOOR = d.g == '.'
d.g[25:36, 13:15] = '.'; d.g[26:36, 15:17] = '~'; d.g[25:38, 29:34] = '~'
# ================ paving: dusk everywhere, and pale where the light used to come down
d.g[FLOOR & (d.g == '.')] = '_'; d.g[25:36, 13:15] = '.'; d.g[25, 13:17] = '.'; d.g[27:35, 3:10] = '.'; d.g[27:35, 35:42] = '.'          # the alcoves are bare slate: nobody dressed them, they were for the light
def disc(cx, cy, *half):
    """a round of pale stone, by its half-widths, top to bottom"""
    for j, w in enumerate(half): d.g[cy - len(half) // 2 + j, cx - w:cx + w + 1] = '='
disc(22, 16, 2, 3, 3, 3, 3, 3, 2); disc(6, 31, 1, 2, 2, 2, 1); disc(38, 31, 1, 2, 2, 2, 1); disc(22, 30, 2, 3, 3, 3, 3, 3, 2)
d.g[14:19, 20:25] = '.'; d.g[19:21, 21:24] = '='; d.g[24:48, 21:24] = '='                                                          # and the way out, which nothing ever scarred
COVER = d.text()
G4 = [[P1('T_f0'), P1('T_f1')], [P1('T_f1'), P1('T_f0')]]
h = Vault(W, H, 59, rock('slate'), "0-49| 0", COVER, {}, water=('auto', 'Sea deep', 'rejuvenation'), roads=[('street', 'dusk'), ('street', 'pale')], steps='chalk', shade='n', hedge='night', ground=G4, ease=False)
h.sky = d.g == "'"; h.in_ = d.g == '~'; h.rocky[:] = False; h.ridges = True; h.iron = []; h.ht[:] = 0; h.wild[:] = False
F = lambda x, y, t: h.raws.append((0, x, y, P1(t))); put = h.put
def up(name, x, y, z=None):
    """something that stands in the dark: a wall, a pane, a column"""
    S = K.STAMPS[name]
    for l in range(3):
        for j in range(S['h']):
            for i in range(S['w']):
                t = int(S['layers'][l][j][i])
                if t and 0 <= x + i < W and 0 <= y + j < H: h.iron.append((l if z is None else z, x + i, y + j, t))
def shut(x, y): h.iron.append((2, x, y, 505))
def side(x, y0, y1):
    """a pane end on, with no light in it"""
    for y in range(y0, y1 + 1): up('lm_strip_v', x, y); shut(x, y)
def front(x0, x1, y, deep=2):
    for x in range(x0, x1 + 1):
        k = 'w' if x == x0 else 'e' if x == x1 else 'm'; up('lm_strip_h', x, y); shut(x, y)
        if y + 1 < H: up('lmw_face' + k, x, y + 1)
        if deep > 1 and y + 2 < H: up('lmw_base' + k, x, y + 2)
def pane(x0, x1, y, n):
    for x in range(x0, x1 + 1): up('lm_strip_h', x, y - n - 1); shut(x, y - n - 1); up('lmw_base' + ('w' if x == x0 else 'e' if x == x1 else 'm'), x, y)
def gold(x0, x1, y, n=1):
    for x in range(x0, x1 + 1):
        k = 'w' if x == x0 else 'e' if x == x1 else 'm'; m = '1' if k == 'm' and x % 3 == 0 else ''
        up('Y_lip' + k + m, x, y - n - 1); up('Y_base' + k, x, y)
        for j in range(n): up('Y_face' + k + m, x, y - 1 - j)
# ================ the wall round the court: glass, and a gold bay behind the throne
for x0, x1, y in ((11, 11, 10), (12, 12, 8), (13, 13, 7), (14, 14, 6), (15, 17, 5), (27, 29, 5), (30, 30, 6), (31, 31, 7), (32, 32, 8), (33, 33, 10)): pane(x0, x1, y, 3)
gold(18, 26, 5, 3)
side(10, 6, 15); side(34, 6, 15)
for x0, x1, y in ((11, 11, 16), (12, 12, 18), (13, 13, 19), (14, 14, 20), (15, 19, 21), (25, 29, 21), (30, 30, 20), (31, 31, 19), (32, 32, 18), (33, 33, 17)): front(x0, x1, y)
for y in range(21, 24):
    for x in range(20, 25): h.iron += [(0, x, y, P1('T_f1')), (1, x, y, P1('mn_stair_' + ('l' if x == 20 else 'r' if x == 24 else 'm'))), (2, x, y, 0)]
# ================ the walls of the rest
gold(3, 9, 26, 2); gold(35, 41, 26, 2); gold(11, 14, 23, 0); gold(30, 33, 23, 0); side(2, 23, 39); side(42, 23, 39); side(10, 24, 37); side(34, 24, 37)
front(3, 4, 35); front(8, 9, 35); front(35, 36, 35); front(40, 41, 35)
for x0 in (5, 37):
    for y in range(35, 38):
        for x in range(3): h.iron += [(0, x0 + x, y, P1('T_f1')), (1, x0 + x, y, P1('mn_stair_' + 'lmr'[x])), (2, x0 + x, y, 0)]
front(3, 7, 40); front(38, 41, 40); side(7, 43, 46); side(38, 43, 46); front(8, 16, 47); front(28, 37, 47); front(17, 27, 48, 1)
# ================ the left-hand moat, run dry on the high side
for x in range(13, 17): F(x, 25, 'T_f1'); h.raws += [(1, x, 25, P1('lmw_basem')), (2, x, 25, 505)]
for y in range(26, 36):
    for x in (13, 14): F(x, y, 'T_f1'); h.raws.append((2, x, y, 505))
# ================ the lamps.  Nine and nine
LAMPS = [(18, 8), (13, 10), (12, 12), (11, 14), (12, 16), (13, 18), (14, 19), (17, 20), (19, 20)]
LAMPS = [(x, y) for a, y in LAMPS for x in (a, 44 - a)]
for x, y in LAMPS: put('lm_arclamp_off', x, y - 2)
# ================ the scars, a lamp at a time.  a goes down to the right, b goes up to the right, c is the hooked one.  Where one goes under a slab it comes out the other side
A, B, C = 'fw_crack1', 'fw_crack0', 'fw_crack2'
SCAR = {(18, 8): ((A, 19, 11), (A, 18, 10), (C, 18, 9)),            (26, 8): ((B, 25, 11), (B, 26, 10), (C, 26, 9)),
        (13, 10): ((A, 18, 12), (C, 17, 11), (B, 16, 10), (A, 15, 10), (C, 14, 10)), (31, 10): ((B, 26, 12), (C, 27, 11), (A, 28, 10), (B, 29, 10), (C, 30, 10)),
        (12, 12): ((A, 17, 13), (A, 13, 12)),                       (32, 12): ((B, 27, 13), (B, 31, 12)),
        (11, 14): ((C, 18, 14), (B, 17, 14), (A, 16, 15), (C, 14, 14)), (33, 14): ((B, 27, 14), (C, 28, 15), (A, 30, 14)),
        (12, 16): ((B, 18, 16), (C, 17, 15), (B, 15, 15), (A, 13, 15)), (32, 16): ((A, 27, 16), (B, 29, 15), (C, 31, 15)),
        (13, 18): ((B, 17, 17),),                                   (31, 18): ((C, 28, 19),),
        (14, 19): ((C, 18, 17), (B, 16, 19), (A, 15, 19)),          (30, 19): ((A, 26, 17), (C, 29, 19)),
        (17, 20): ((B, 18, 18), (C, 18, 19)),                       (27, 20): ((A, 26, 18), (B, 26, 19)),
                                                                    (25, 20): ((C, 24, 20),)}                     # and to (19, 20), at the top of the steps on the left, there isn't one
under = {(x, y - k) for x, y in LAMPS for k in range(3)}; assert len(LAMPS) == 18 and len(SCAR) == 17 and set(LAMPS) - set(SCAR) == {(19, 20)}
for ps in SCAR.values():
    for t, x, y in ps: assert (x, y) not in under, (x, y); h.raws.append((2, x, y, P1(t)))
for x in (19, 25): h.raws.append((1, x, 10, P1('lm_pave5')))                                              # where two of them stood
# ================ the hand, and the seat
put('lm_sun', 20, 14); put('lm_cradle_cold', 22, 15)
put('lm_core', 21, 7); put('mn_chairR_down', 22, 11)                 # the glass at the throne's back, and a chair where the throne goes (see Art to ask for)
for x in (19, 25): up('lm_banner', x, 3, 2)
for x in (18, 26): up('lm_banner', x, 21, 2)
# ================ the six pictures.  They were put up afterwards: they stand on the scars.  A length of the gold wall each, and the nearest picture the kit has (see Art to ask for)
def panel(x, y, pic):
    """three squares of wall, standing by itself; y is the row people stand on to look at it"""
    for j, row in enumerate(('lip', 'face', 'base')):
        for i, k in enumerate('wme'): up('Y_%s%s' % (row, k), x + i, y - 3 + j)
    up(pic, x + 1, y - 2, 2)
panel(14, 9, 'mn_portX'); panel(14, 14, 'mn_portK'); panel(14, 19, 'mn_portK'); panel(28, 9, 'mn_portQ'); panel(28, 14, 'mn_portF'); panel(28, 19, 'mn_portL')
# ================ what works the shafts
put('cv_sluice', 14, 42); put('cv_sluice', 39, 31)
for x in (8, 10, 12): put('cv_pump', x, 40)
# ================ the nave.  One column's down, across the end of the moat
for x, y in ((18, 27), (18, 37), (18, 42), (18, 47), (26, 27), (26, 42), (26, 47)): put('lm_pillar', x, y - 2)
put('nr_col', 26, 36); put('nr_colfall', 28, 36); put('lm_pillar', 12, 26); put('lm_pillar', 12, 32)
# ================ supper, which was going to be afterwards
for y, row in ((41, ('nw', 'n', 'ne')), (42, 'wce'), (43, 'wce'), (44, ('sw', 's', 'se'))):
    for i, k in enumerate(row): h.raws.append((1, 32 + i, y, P1('mn_dt_' + k)))
for x, y in ((32, 41), (34, 41), (32, 42), (34, 42), (32, 43), (34, 43), (32, 44), (34, 44), (33, 41)): h.raws.append((2, x, y, P1('mn_dt_plate')))
for x, y in ((31, 41), (31, 42), (31, 44)): put('mn_chairR_right', x, y)
for x, y in ((35, 42), (36, 41), (37, 43), (36, 44)): put('mn_chairR_left', x, y)
put('mn_chairR_down', 33, 40); put('mn_sideboard2', 36, 46); put('mn_statue', 37, 40)
# ================ the winding room
put('lm_gearbox', 15, 40); put('mn_rail', 8, 44); put('mn_rail', 10, 45); put('mn_coat', 13, 45)          # their working clothes.  Everybody had dressed for it
for x in range(21, 24): h.iron += [(0, x, 48, P1('lm_pave0')), (1, x, 48, P1('lm_stair_' + 'lmr'[x - 21])), (2, x, 48, 505)]
# ================ and one person's footprints, going out
for x, y in ((22, 19), (22, 20), (22, 24), (22, 26), (21, 28), (22, 30), (22, 32), (23, 34), (22, 36), (22, 38), (21, 40), (22, 42), (22, 44), (22, 46)): put('mn_feet', x, y)
L = h.life
# ---- told to stay
L('GOLURK', 19, 10, face='down', why="guards the left of the throne.  The one from the right was sent up to the gate, and it's still there too", turns=False)
L('SIGILYPH', 30, 10, 'flies', [(32, 15), (28, 20), (16, 20), (12, 15), (14, 10), (22, 7)], why='flies the round it was given, along the lamps'); L('CLAYDOL', 31, 14, face='left', why='has an eye on every lamp, for when one comes on', turns=False); L('BRONZONG', 13, 14, face='right', why='was to ring when it was over; nobody has told it', turns=False)
for x, y, f in ((20, 41, 'right'), (20, 44, 'right'), (24, 41, 'left'), (24, 44, 'left')): L('PAWNIARD', x, y, face=f, why="guard of honour for the King's guests; never stood down", turns=False)
L('BISHARP', 24, 38, face='left', why='commands them', turns=False)
# ---- never got out
L('YAMASK', 16, 20, face='up', why='looking for its own face in the crowd in the picture', turns=False); L('YAMASK', 31, 43, face='right', why="at its place at the table", turns=False); L('YAMASK', 19, 46, face='down', why='waits by the door, for it to open', turns=False)
L('COFAGRIGUS', 33, 45, face='up', why="at the foot of the table.  Somebody shut themselves in sooner than drown, and it's never opened since", turns=False); L('RUNERIGUS', 28, 20, face='down', why='was a piece of that wall, and stands where the piece came out', turns=False)
# ---- came since
L('CARBINK', 17, 10, face='down', why='grew where a scar ends'); L('CARBINK', 26, 12, face='left', why='grew in one'); L('CARBINK', 12, 17, face='right', why='grew in one')
L('GIGALITH', 5, 30, face='up', why="lives on daylight, and sits where the daylight used to come down", turns=False); L('BOLDORE', 8, 32, face='up', why='waits with it'); L('STONJOURNER', 26, 32, face='down', why='stands where a column stood; the roof is resting on it', turns=False)
L('LANTURN', 39, 7, 'flies', [(37, 13), (40, 19), (43, 12)], why="goes past outside with its lamp, and doesn't stop")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
