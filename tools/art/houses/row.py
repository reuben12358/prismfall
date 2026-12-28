"""row.py - the tall houses of a city street (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def th_ac():
    """The boarding house.  Five floors let by the week.  The landlady lives behind the bay with the geraniums; the bay went up the year she bought the place and it's still the best thing about it.
    The stack on the right does for all the kitchens.  The top left room has been empty since the shutter came down."""
    s = Board(6, 9, 11); x0, x1 = 6, 88
    s.wall(s.box(x0, 52, x1, 139), 'brick', 'brick', 2, right=7)
    s.quoins(x0, 58, 138, -1, 'cream', 2); s.quoins(x1, 58, 138, 1, 'cream', 2)
    a, b, top, back = s.hip(2, 92, 46, 32, 26, 10, 'green', 'slate', ch=4, tw=7, flat=('green', 1))
    # the flat has an iron cresting and a hatch
    s.hl(a, b, top, 'green', 0); s.hl(a, b, top + 1, 'green', 5)
    for x in range(a + 1, b, 4): s.dot('iron', 5, (x, back), (x, back - 1), (x, back - 2)); s.dot('iron', 4, (x + 1, back - 1), (x - 1, back - 1))
    s.b(a, back, b, back, 'iron', 5)
    # the stack
    s.stack(72, 2, 12, 22, 'brick', 'cream', pots=3)
    s.dormer(26, 17, 13, 15, 'green', wall='cream', lit=False)
    s.dormer(51, 16, 15, 16, 'green', wall='cream', lit=True)
    # cornice
    s.b(3, 46, 91, 47, 'cream', 1); s.hl(3, 91, 48, 'cream', 3); s.b(4, 49, 90, 50, 'cream', 2); s.hl(4, 90, 51, 'cream', 5); s.hl(3, 91, 46, 'cream', 0); s.b(86, 46, 91, 50, 'cream', 3); s.sb(x0, 52, x1, 55, 2); s.sb(x0, 56, x1, 56, 1)
    for x in range(8, 88, 6): s.b(x, 49, x + 1, 51, 'cream', 4)
    # windows, storey by storey
    for y in (60, 84): s.win(12, y, 11, 15, 2, 3, 'white'); 
    s.win(32, 60, 11, 15, 2, 3, 'white', lit=True, curtain='red'); s.win(32, 84, 11, 15, 2, 3, 'white', curtain='cloth')
    s.win(12, 110, 11, 15, 2, 3, 'white', lit=True, curtain='cloth')
    s.shutters(12, 60, 11, 15, 'fir', left='gone', right='hung')
    s.flowers(31, 13, 99, 'red', 'pink')
    s.band(x0, x1, 79, 'cream', 2); s.band(x0, x1, 104, 'cream', 2)
    # the bay: two floors of it under its own little copper roof, standing out from the wall
    s.sb(78, 66, 83, 139, 2)
    s.wall(s.box(54, 68, 77, 139), 'cream', 'plaster', 2, right=4)
    s.hip(52, 79, 66, 14, 7, 5, 'copper', 'seam', ch=4, tw=5); s.hl(52, 79, 66, 'copper', 1); s.hl(52, 79, 67, 'copper', 6); s.sb(54, 68, 77, 70, 2)
    s.win(57, 72, 18, 17, 4, 3, 'white', lit=True, sill=None); s.b(54, 90, 77, 97, 'cream', 1); s.hl(54, 77, 90, 'cream', 0); s.hl(54, 77, 97, 'cream', 5); s.b(74, 90, 77, 97, 'cream', 3)
    for x in (57, 63, 69): s.b(x, 92, x + 4, 95, 'cream', 3); s.hl(x, x + 4, 92, 'cream', 4)
    s.win(57, 100, 18, 20, 4, 3, 'white', lit=True, sill=None, curtain='red'); s.flowers(55, 22, 121, 'red', 'red', 'white')
    s.b(54, 126, 77, 139, 'cream', 2); s.b(74, 126, 77, 139, 'cream', 4)
    s.vl(54, 68, 139, 'cream', 0); s.vl(78, 68, 139, 'cream', 7); s.vl(53, 68, 139, 'brick', 6)
    # the door, up two steps under a little hood
    s.foot(x0, x1, 136, 143, 'stone', 2); s.b(52, 134, 80, 143, 'stone', 2); s.hl(52, 80, 134, 'stone', 0); s.hl(52, 80, 143, 'stone', 5); s.b(76, 135, 80, 142, 'stone', 4); s.vl(52, 135, 143, 'stone', 3)
    s.door(34, 116, 12, 25, 'red', arch=0, frame='cream', light=4, step=None)
    s.b(30, 139, 49, 140, 'stone', 1); s.hl(30, 49, 141, 'stone', 4); s.b(28, 142, 51, 142, 'stone', 1); s.hl(28, 51, 143, 'stone', 5)
    s.b(29, 108, 50, 109, 'iron', 2); s.hl(29, 50, 110, 'iron', 4); s.hl(30, 49, 111, 'iron', 6); s.hl(29, 50, 108, 'iron', 1); s.sb(31, 112, 48, 114, 2); s.dot('iron', 5, (31, 112), (31, 113), (32, 113), (48, 112), (48, 113), (47, 113))
    s.lampion(50, 114)
    s.outline(); return s


def th_k():
    """The night watchman's.  He sleeps under the big slope, so he had it brought down over the wash-house on the right to keep the noise of the works out.  Nobody's replaced a slate since."""
    s = Board(4, 7, 23)
    w = s.poly((5, 47), (25, 27), (57, 61), (57, 112), (5, 112)); s.wall(w, 'brick', 'brick', 2, right=6)
    # the wash-house is a step back from the house: a straight joint, and older brick
    s.wall(s.box(43, 60, 57, 111), 'rust', 'brick', 2, right=5, seed=4); s.vl(42, 46, 111, 'brick', 6); s.sb(43, 62, 45, 111, 1)
    s.gable(25, 23, 25, 1.0, 21, 'green', 'slate', 2, 4, 2, left=23, right=37, ch=4, tw=6, top=1, low=1)
                                                                                                          # a slate gone, and the one that slipped
    s.dot('dark', 5, (12, 24), (13, 24), (12, 25), (13, 25)); s.dot('green', 0, (12, 27), (13, 27))
    s.stack(41, 9, 11, 27, 'brick', 'stone', pots=2, fall=5)
    for x, y in ((8, 30), (9, 31), (8, 32), (10, 33), (5, 40), (6, 41), (6, 38)): s.dot('leaf', 4, (x, y)); s.dot('leaf', 5, (x + 1, y + 1))
    # a loft window under the point, then the floors
    s.win(20, 38, 9, 11, 2, 2, 'white', lit=True); s.b(19, 36, 29, 37, 'rust', 3); s.hl(19, 29, 36, 'rust', 1)
    s.band(5, 42, 55, 'rust', 1)
    s.win(9, 62, 10, 13, 2, 3, 'white', curtain='cloth'); s.b(8, 60, 19, 61, 'rust', 3); s.hl(8, 19, 60, 'rust', 1)
    s.win(28, 62, 10, 13, 2, 3, 'white', blind=6); s.b(27, 60, 38, 61, 'rust', 3); s.hl(27, 38, 60, 'rust', 1)
    s.foot(5, 57, 106, 111, 'stone', 3)
    s.door(17, 86, 13, 24, 'wood', arch=5, frame='stone', light=0, step='stone', t=4); s.b(20, 90, 26, 92, 'lamp', 2); s.hl(20, 26, 90, 'lamp', 4); s.vl(23, 90, 92, 'wood', 5)
    s.lampion(33, 88); s.hl(31, 33, 86, 'iron', 4)
    s.win(47, 78, 8, 9, 2, 1, 'white', lit=False, sill='stone')
    # a downpipe, a butt under it, and his coal
    s.vl(39, 58, 100, 'iron', 3); s.vl(40, 58, 100, 'iron', 5); s.dot('iron', 2, (39, 70), (39, 82)); s.barrel(35, 99)
    s.b(47, 101, 57, 110, 'oak', 3); s.hl(47, 57, 101, 'oak', 1); s.hl(47, 57, 102, 'oak', 5); s.vl(57, 101, 110, 'oak', 6); s.hl(47, 57, 110, 'oak', 7); s.vl(47, 101, 110, 'oak', 6)
    for x in (50, 53): s.vl(x, 103, 109, 'oak', 5)
    s.dot('soot', 5, (45, 109), (46, 110), (44, 110), (45, 110)); s.dot('soot', 3, (45, 108))
    s.outline(); return s


def th_p():
    """The hotel on the corner.  The tower came first, for the view; the rest was built to pay for it.  Every room on the first floor has the balcony, and says so on the bill."""
    s = Board(6, 9, 31); x0, x1 = 5, 84
    s.wall(s.box(x0, 50, x1, 140), 'ochre', 'plaster', 2, right=0); s.quoins(x0, 54, 138, -1, 'stone', 1)
    s.hip(1, 80, 46, 34, 24, 9, 'navy', 'slate', ch=4, tw=6, rrun=9)
    s.b(10, 11, 71, 12, 'navy', 1); s.hl(10, 71, 13, 'navy', 6)
    s.stack(14, 2, 10, 17, 'brick', 'stone', pots=2)
    s.dormer(33, 19, 13, 14, 'navy', wall='cream', lit=True); s.dormer(52, 19, 13, 14, 'navy', wall='cream', lit=False)
    s.b(2, 46, 79, 48, 'cream', 1); s.hl(2, 79, 46, 'cream', 0); s.hl(2, 79, 49, 'cream', 4); s.hl(3, 79, 50, 'cream', 6); s.sb(x0, 51, x1, 54, 2); s.sb(x0, 55, x1, 55, 1)
    # second floor
    for x, l, c in ((14, False, 'cloth'), (31, True, 'red'), (48, False, None)): s.win(x, 60, 10, 14, 2, 3, 'white', lit=l, curtain=c); s.shutters(x, 60, 10, 14, 'fir', right='half' if x == 48 else 'open')
    s.band(x0, 66, 80, 'stone', 1)
    # first floor: long windows on to the balcony
    for x, l in ((14, True), (31, True), (48, False)): s.win(x, 86, 10, 19, 2, 3, 'white', lit=l, sill=None, curtain='red' if l else 'cloth'); s.shutters(x, 86, 10, 19, 'fir')
    s.b(7, 105, 64, 107, 'stone', 1); s.hl(7, 64, 105, 'stone', 0); s.hl(7, 64, 108, 'stone', 5); s.rail(7, 64, 97, 9, 'iron'); s.sb(7, 109, 64, 112, 2); s.sb(7, 113, 64, 113, 1)
    for x in (10, 30, 48, 60): s.b(x, 109, x + 2, 111, 'stone', 3); s.hl(x, x + 2, 112, 'stone', 6)
    for x, c in ((18, 'red'), (52, 'pink')): s.b(x - 2, 101, x + 3, 104, 'terra', 3); s.hl(x - 2, x + 3, 101, 'terra', 1); s.dot('leaf', 2, (x - 1, 99), (x, 100), (x + 2, 100), (x - 2, 100)); s.dot('leaf', 3, (x + 1, 99), (x + 1, 100), (x + 3, 100), (x - 1, 100)); s.dot(c, 1, (x, 98), (x + 2, 99), (x - 2, 99))
    # the tower
    s.sb(62, 51, 64, 139, 1)
    s.drum(78, 13, 40, 139, 'ochre', 'plaster', 2, bend=2); s.vl(64, 42, 139, 'ochre', 6)
    for y in (78, 106): m = s.drum(78, 14, y, y + 1, 'stone', 'plaster', 1, bend=2); s.shade((s.Y == y + 4) & s.box(66, 0, 90, 143), 1)
    s.cone(78, 17, 3, 44, 'navy', bend=4, ch=4, tw=5, flare=0)
    for x in range(61, 95):
        z = (x + .5 - 78) / 17.0; y = 40 + int(round(4 * np.sqrt(max(0, 1 - z * z)))); s.dot('cream', 1 if z < .2 else 3, (x, y), (x, y + 1)); s.dot('cream', 6, (x, y + 2)); s.sb(x, y + 3, x, y + 6, 2) if abs(z) < .76 else None
    s.vl(77, 0, 5, 'brass', 1); s.vl(78, 0, 5, 'brass', 4); s.dot('brass', 0, (76, 2), (77, 2)); s.dot('brass', 4, (79, 2), (78, 3), (76, 3))
    for y, h, l in ((56, 16, True), (86, 17, True)): s.win(70, y, 7, h, 1, 3, 'white', lit=l, curtain=None); s.win(80, y, 7, h, 1, 3, 'white', lit=l); s.sb(80, y, 87, y + h, 1)
    # the ground floor: the arch for the carriages, the lamp, the doors of the bar in the tower
    s.foot(x0, 64, 137, 143, 'stone', 2); m = s.drum(78, 14, 137, 141, 'stone', 'plaster', 2, bend=2); s.sb(64, 141, 92, 143, 1)
    s.door(33, 117, 14, 24, 'wood', arch=6, frame='stone', light=0, step=None); s.b(36, 121, 43, 123, 'lamp', 1); s.vl(40, 118, 139, 'wood', 7); s.dot('brass', 1, (38, 131), (42, 131)); s.b(30, 141, 49, 142, 'stone', 1); s.hl(30, 49, 143, 'stone', 5)
    s.win(12, 118, 14, 13, 3, 2, 'white', lit=True); s.shutters(12, 118, 14, 13, 'fir', sw=3); s.flowers(11, 16, 131, 'red', 'white')
    s.lampion(28, 118); s.lampion(52, 118); s.win(71, 115, 15, 17, 3, 2, 'white', lit=True, sill='stone'); s.sb(80, 113, 90, 136, 1)
    for i, x in enumerate(range(67, 91)): s.b(x, 109 + (0 if 3 < i < 20 else 0), x, 114, 'red' if i // 4 % 2 == 0 else 'cloth', 2 if i < 14 else 3); s.dot('red' if i // 4 % 2 == 0 else 'cloth', 4, (x, 115)) if i % 4 in (1, 2) else None
    s.hl(67, 90, 109, 'iron', 4); s.sb(69, 116, 88, 117, 1)
    s.outline(); return s


def th_aa():
    """The merchant's house.  A front like this was taxed by the yard, so it's four floors high and one room wide, with steps on its gable because he could.  Everything that wouldn't go up the stairs
    went up the rope."""
    s = Board(4, 10, 41)
    # the roof runs away behind the stepped gable: you see both sides of it
    s.gable(32, 29, 26, 1.5, 24, 'navy', 'slate', 2, 4, 1, ch=4, tw=6, top=1, low=0)
    s.stack(44, 15, 9, 24, 'brick', 'stone', pots=2, on=1, fall=4)
    steps = [(27, 36, 17), (22, 41, 25), (17, 46, 34), (12, 51, 44), (7, 56, 54)]
    for a, b, y in steps: s.wall(s.box(a, y, b, 159), 'ochre', 'plaster', 2, right=0)
    s.sb(52, 54, 56, 159, 1)
    for i, (a, b, y) in enumerate(steps):                                                                 # each step has its slab, with the shadow of it on the wall
        n = steps[i - 1] if i else None
        for p, q in ([(a, b)] if n is None else [(a, n[0] - 1), (n[1] + 1, b)]):
            s.b(p - 1, y - 2, q + 1, y - 1, 'cream', 1 if p < 32 else 2); s.hl(p - 1, q + 1, y - 2, 'cream', 0 if p < 32 else 1); s.hl(p, q, y, 'ochre', 5); s.hl(p, q, y + 1, 'ochre', 4)
        s.vl(a, y, y + 9, 'ochre', 1); s.vl(b, y, y + 9, 'ochre', 5)
    s.b(29, 11, 34, 14, 'cream', 1); s.vl(34, 11, 14, 'cream', 4); s.hl(28, 35, 11, 'cream', 0); s.hl(28, 35, 12, 'cream', 4); s.b(31, 7, 32, 10, 'brass', 2); s.b(30, 8, 33, 9, 'brass', 1); s.dot('brass', 4, (33, 9), (32, 10))
    # the beam and its rope, and the loft door it serves
    s.door(26, 31, 12, 16, 'fir', arch=0, knob=0, frame='cream', step=None, t=3); s.vl(32, 32, 46, 'fir', 6); s.hl(27, 36, 35, 'iron', 4); s.hl(27, 36, 42, 'iron', 4)
    s.b(30, 23, 33, 26, 'oak', 2); s.b(30, 25, 33, 26, 'oak', 5); s.dot('iron', 2, (31, 27), (32, 27)); s.sb(34, 25, 38, 29, 1)
    for y in range(28, 58): s.dot('gold', 2 if y % 3 else 5, (31, y))
    s.crate(27, 58, 9, 8); s.hl(29, 33, 57, 'gold', 4); s.sb(36, 60, 40, 67, 2)
    # the floors
    s.win(12, 56, 10, 13, 2, 3, 'white', lit=False, curtain='cloth'); s.win(42, 56, 10, 13, 2, 3, 'white', lit=False); s.shutters(12, 56, 10, 13, 'fir', sw=3); s.shutters(42, 56, 10, 13, 'fir', sw=3, left='gone')
    s.band(7, 56, 74, 'stone', 1)
    s.win(12, 80, 10, 14, 2, 3, 'white', lit=True, curtain='red'); s.win(27, 80, 10, 14, 2, 3, 'white', lit=True, curtain='red'); s.win(42, 80, 10, 14, 2, 3, 'white', lit=False, curtain='cloth')
    s.flowers(11, 42, 95, 'red', 'pink', 'white'); s.band(7, 56, 102, 'stone', 1)
    # the office window, boxed out on brackets
    s.win(37, 108, 13, 14, 2, 3, 'white', lit=False, curtain='cloth'); s.shutters(37, 108, 13, 14, 'fir', sw=3)
    s.wall(s.box(10, 106, 26, 125), 'cream', 'plaster', 2, right=3); s.hl(9, 27, 105, 'navy', 5); s.b(9, 103, 27, 104, 'navy', 2); s.hl(9, 27, 103, 'navy', 1); s.win(12, 108, 13, 13, 3, 2, 'white', lit=True, sill=None); s.hl(9, 27, 126, 'cream', 5); s.sb(11, 127, 29, 130, 2); s.sb(27, 107, 29, 127, 2); s.b(12, 127, 14, 129, 'oak', 3); s.b(22, 127, 24, 129, 'oak', 4)
    s.vl(9, 106, 126, 'cream', 6); s.vl(27, 106, 126, 'cream', 6); s.hl(11, 25, 123, 'cream', 4)
    s.foot(7, 56, 152, 159, 'stone', 2)
    s.door(33, 131, 13, 25, 'fir', arch=6, frame='stone', step=None, t=3); s.b(36, 135, 42, 137, 'lamp', 1); s.vl(39, 135, 137, 'fir', 5)
    s.b(30, 155, 49, 156, 'stone', 1); s.hl(30, 49, 157, 'stone', 5); s.b(28, 158, 51, 158, 'stone', 1); s.hl(28, 51, 159, 'stone', 5)
    s.win(13, 135, 11, 12, 2, 2, 'oak', lit=False); s.shutters(13, 135, 11, 12, 'fir', sw=3)
    s.b(50, 128, 51, 129, 'iron', 4); s.b(49, 130, 55, 138, 'navyp', 2); s.hl(49, 55, 130, 'navyp', 0); s.hl(49, 55, 138, 'navyp', 6); s.vl(55, 130, 138, 'navyp', 5); s.dot('gold', 1, (51, 133), (52, 132), (53, 133), (52, 134), (52, 136), (51, 135), (53, 135)); s.sb(51, 139, 56, 139, 1)
    s.outline(); return s


def th_x():
    """The family hotel.  Two sisters: one built the left half, one the right, and they shook hands in the middle, which is why the front door is under a gable nobody can agree the colour of.  It won,
    it's red.  The verandah's for sitting on until the other one's gone in."""
    s = Board(7, 8, 53)
    s.wall(s.box(6, 46, 105, 122), 'ochre', 'plaster', 2, right=6); s.quoins(6, 52, 118, -1, 'stone', 1); s.quoins(105, 52, 118, 1, 'stone', 1)
    a, b, top, back = s.hip(1, 110, 44, 32, 20, 13, 'navy', 'pan', ch=5, tw=4, face=3)
    s.ridge(a, b, top - 1, 'navy', 1, 2, 7)
    s.stack(17, 4, 10, 19, 'brick', 'stone', pots=1); s.stack(88, 3, 10, 21, 'brick', 'stone', pots=2)
    s.eave(1, 110, 44, 'navy', 3, 4, tails=6, wx0=6, wx1=105)
    # the wings' rooms
    for x, l, c in ((13, True, 'red'), (27, False, 'cloth'), (74, False, None), (89, True, 'red')): s.win(x, 55, 9, 14, 2, 3, 'white', lit=l, curtain=c)
    s.shutters(13, 55, 9, 14, 'fir', sw=3); s.shutters(27, 55, 9, 14, 'fir', sw=3); s.shutters(74, 55, 9, 14, 'fir', sw=3); s.shutters(89, 55, 9, 14, 'fir', sw=3, right='half'); s.flowers(12, 25, 70, 'red', 'pink'); s.flowers(73, 11, 70, 'white', 'red')
    # the gable in the middle, standing forward over the door
    s.sb(72, 48, 76, 86, 2)
    w = s.poly((42, 46), (56, 32), (71, 46), (71, 122), (42, 122)); s.wall(w, 'ochre', 'plaster', 1, right=4, seed=2)
    s.fill(s.disc(56.5, 41, 4.5), 'red', 4); s.fill(s.disc(56.5, 41, 3.4), 'lamp', 2); s.vl(56, 38, 44, 'red', 4); s.hl(53, 59, 41, 'red', 4)
    s.gable(56, 19, 24, 1.0, 20, 'navy', 'pan', 2, 4, 3, vm='red', ch=4, tw=4, top=0, low=0)
    s.win(46, 52, 21, 17, 4, 3, 'white', lit=True, curtain='red'); s.flowers(45, 23, 70, 'red', 'white', 'pink')
    # the verandah: a long tin roof on posts, and the shade under it
    s.sb(6, 88, 105, 116, 2); s.sb(6, 117, 105, 119, 1)
    for x, l in ((11, True), (27, False), (74, False), (90, True)): s.win(x, 95, 12, 16, 2, 3, 'white', lit=l, sill=None, curtain='cloth' if l else None)
    s.sb(6, 93, 105, 97, 1)
    s.hip(2, 109, 88, 13, 6, 7, 'teal', 'seam', ch=4, tw=5, lit=2, face=3, dim=4, caps=True); s.hl(2, 109, 88, 'teal', 1); s.hl(2, 109, 89, 'teal', 5); s.hl(2, 109, 90, 'oak', 7)
    s.foot(6, 105, 119, 127, 'stone', 2); s.b(4, 116, 107, 119, 'oak', 2); s.hl(4, 107, 116, 'oak', 1); s.hl(4, 107, 120, 'oak', 6)
    for x in range(9, 107, 7): s.dot('oak', 5, (x, 117), (x, 118), (x, 119))
    s.rail(4, 45, 108, 9, 'white', 4, 2); s.rail(68, 107, 108, 9, 'white', 4, 3)
    for x in (4, 24, 44, 67, 86, 106): s.post(x, 91, 117, 'white', 2, 2); s.dot('white', 4, (x - 1, 92), (x + 2, 92)); s.dot('white', 3, (x - 1, 91), (x - 2, 91), (x + 2, 91), (x + 3, 91))
    # its own little gable over the way in, and the steps
    s.b(46, 90, 66, 118, 'ochre', 4); s.door(49, 97, 15, 23, 'red', arch=6, frame='cream', step=None); s.b(52, 101, 60, 103, 'lamp', 1); s.vl(56, 98, 118, 'red', 7); s.dot('brass', 1, (54, 111), (58, 111))
    s.lampion(45, 97); s.lampion(64, 97)
    s.wall(s.poly((47, 92), (56, 84), (66, 92)), 'cream', 'plaster', 1); s.gable(56, 14, 80, 0.8, 9, 'teal', 'seam', 1, 4, 2, vm='red', ch=4, tw=5, top=0, low=0)
    for i, y in enumerate((118, 121, 124)): s.b(47 - i * 2, y, 65 + i * 2, y + 2, 'stone', 1); s.hl(47 - i * 2, 65 + i * 2, y + 2, 'stone', 5)
    s.b(43, 127, 69, 127, 'stone', 5)
    s.pot(35, 109, 'red'); s.pot(70, 109, 'pink')
    s.outline(); return s


def th_i():
    """The dyer's lodging.  Ground was dear and air was free, so each floor comes out further than the one under it, and the top one has a gallery to dry things on.  The red boards are what was left in
    the vat."""
    s = Board(4, 9, 61)
    # the ground floor is the narrowest
    s.wall(s.box(9, 104, 54, 143), 'moor', 'stone', 2, right=4)
    s.wall(s.box(7, 76, 56, 103), 'fire', 'plaster', 2, right=4); s.wall(s.poly((5, 46), (32, 19), (58, 46), (58, 75), (5, 75)), 'fire', 'plaster', 2, right=4)
    s.fill(s.poly((5, 47), (32, 20), (58, 47)), 'fire', 1)
    s.gable(32, 31, 17, 1.0, 16, 'teal', 'scale', 2, 4, 3, vm='red', ch=4, tw=5, top=1, low=1)
    s.b(31, 13, 32, 21, 'red', 1); s.vl(32, 13, 21, 'red', 4); s.dot('red', 0, (31, 12)); s.dot('brass', 1, (31, 11), (32, 11), (31, 10), (32, 10))
    s.stack(46, 6, 9, 22, 'rust', 'stone', pots=1, fall=5)
    # the loft: a round window, and struts
    s.fill(s.disc(32, 34, 5.4), 'oak', 5); s.fill(s.disc(32, 34, 4.2), 'lamp', 1); s.vl(31, 30, 37, 'oak', 4); s.vl(32, 30, 37, 'oak', 4); s.hl(28, 35, 34, 'oak', 4); s.hl(28, 35, 30, 'lamp', 3)
    s.beam(12, 51, 43, 'red', 3, 3); s.brace(22, 42, 27, 38, 'red', 3); s.brace(41, 42, 36, 38, 'red', 4)
    # the gallery floor: doors on to it, the washing
    for x in (5, 30, 56): s.post(x, 46, 75, 'red', 3, 3)
    s.sb(8, 46, 55, 49, 1)
    s.win(11, 50, 15, 22, 3, 3, 'oak', lit=True, sill=None, curtain='violet'); s.win(37, 50, 15, 22, 3, 3, 'oak', lit=False, sill=None)
    s.ln(6, 55, 57, 57, 'cloth', 4)
    for x, w, h, c in ((9, 7, 12, 'violet'), (18, 5, 8, 'cloth'), (24, 9, 10, 'gold'), (35, 6, 13, 'cloth'), (43, 5, 7, 'pink'), (50, 6, 11, 'navyp')):
        y = 56 + (x > 28); s.b(x, y, x + w - 1, y + h - 1, c, 2); s.vl(x + w - 1, y, y + h - 1, c, 4); s.vl(x, y, y + h - 1, c, 1); s.vl(x + w // 2, y + 2, y + h - 2, c, 3); s.hl(x, x + w - 1, y + h - 1, c, 5); s.dot('oak', 2, (x + 1, y - 1), (x + w - 2, y - 1)); s.sb(x + 1, y + h, x + w, y + h, 2)
    s.rail(3, 60, 67, 9, 'red', 3, 3); s.b(3, 75, 60, 77, 'red', 3); s.hl(3, 60, 75, 'red', 1); s.hl(3, 60, 77, 'red', 6); s.sb(7, 78, 56, 81, 2); s.sb(7, 82, 56, 82, 1)
    for x in (9, 21, 40, 52): s.b(x, 78, x + 2, 80, 'oak', 2); s.hl(x, x + 2, 80, 'oak', 6)
    # the first floor
    for x in (7, 30, 54): s.post(x, 78, 103, 'red', 3, 4)
    s.win(13, 84, 13, 13, 3, 2, 'oak', lit=True, curtain='violet'); s.win(37, 84, 13, 13, 3, 2, 'oak', lit=False, curtain='cloth'); s.flowers(12, 15, 98, 'gold', 'red'); s.shutters(37, 84, 13, 13, 'red', sw=3)
    s.jetty(6, 57, 103, 'red', 9, 4, 4); s.sb(9, 111, 54, 111, 1)
    # the street floor: thick stone, the door, the dye in the gutter
    s.door(33, 116, 13, 25, 'wood', arch=5, frame='stone', step='stone', t=4); s.b(36, 120, 42, 122, 'lamp', 2); s.vl(39, 120, 122, 'wood', 5); s.lampion(28, 118)
    s.win(13, 117, 12, 12, 2, 2, 'oak', lit=True, sill='stone'); s.foot(9, 54, 139, 143, 'moor', 2); s.b(31, 141, 47, 142, 'stone', 1); s.hl(31, 47, 143, 'stone', 5)
    for x, c in ((10, 'violet'), (19, 'gold')): s.barrel(x, 132, 'wood'); s.hl(x + 2, x + 6, 133, c, 2)
    s.pot(49, 134, 'gold')
    s.outline(); return s


ALL = dict(th_ac=th_ac, th_k=th_k, th_p=th_p, th_aa=th_aa, th_x=th_x, th_i=th_i)
