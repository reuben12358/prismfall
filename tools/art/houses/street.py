"""street.py - the small houses of a harbour town (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def th_a():
    """The net-mender's.  She has the ground floor and the light; her son has the room over it and his own steps, so neither has to say good morning.  The nets are drying where the rail is."""
    s = Board(4, 7, 101)
    s.wall(s.box(6, 42, 57, 111), 'ochre', 'plaster', 2, right=5); s.quoins(6, 50, 104, -1, 'stone', 1)
    F = s.poly((1, 44), (6, 14), (52, 14), (62, 32), (62, 44)); s.front(F, 14, 'terra', 3, kind='pan', ch=5, tw=4, top=2, low=1)
    s.side(s.poly((52, 14), (56, 14), (63, 28), (63, 44), (62, 44), (62, 32)), 52, 1, 'terra', 5, 1.6, kind='pan', ch=3, tw=4)
    s.b(1, 41, 62, 43, 'terra', 2); s.hl(1, 62, 41, 'terra', 1)
    for x in range(1, 62, 4): s.vl(x, 41, 43, 'terra', 4)
    s.ridge(6, 53, 11, 'terra', 1, 3, 6); s.eave(1, 62, 44, 'terra', 3, 4, tails=6, wx0=6, wx1=57)
    s.ln(2, 43, 7, 14, 'terra', 1); s.ln(3, 43, 8, 14, 'terra', 5)
    s.stack(9, 1, 11, 21, 'brick', 'stone', pots=2)
    # her window, his door
    s.win(13, 56, 12, 14, 2, 3, 'white', lit=True, curtain='cloth'); s.shutters(13, 56, 12, 14, 'fir', sw=4); s.flowers(12, 14, 71, 'red', 'white')
    s.b(41, 52, 59, 54, 'terra', 2); s.hl(41, 59, 52, 'terra', 1); s.hl(41, 59, 55, 'oak', 6); s.sb(43, 56, 58, 58, 2); s.dot('oak', 4, (43, 56), (43, 57), (57, 56), (57, 57))
    s.door(45, 58, 11, 20, 'fir', arch=0, frame='stone', step=None, light=3)
    s.band(6, 40, 78, 'stone', 1)
    # the steps come straight out at you, with a wall either side
    s.b(41, 78, 60, 80, 'stone', 1); s.hl(41, 60, 78, 'stone', 0); s.b(41, 81, 60, 111, 'stone', 3); s.steps(45, 56, 80, 111, 'stone', 4)
    for x, t in ((41, 1), (57, 3)): s.b(x, 78, x + 3, 111, 'stone', t); s.vl(x, 78, 111, 'stone', t - 1); s.vl(x + 3, 78, 111, 'stone', t + 3); s.b(x, 108, x + 3, 111, 'stone', t + 1); s.hl(x, x + 3, 78, 'stone', 0); s.hl(x, x + 3, 111, 'stone', 6)
    s.sb(35, 84, 40, 111, 1)
    # the nets, thrown over the wall: a brown one, and corks along the bottom of it
    N = s.poly((33, 82), (45, 79), (45, 96), (40, 101), (35, 99), (32, 94)); s.shade(N, 1); k = N & (((s.X + s.Y) % 4 == 0) | ((s.X - s.Y) % 4 == 0)); s.fill(k, 'moor', 5); s.fill(s.edge(N, -1, 0) | s.edge(N, 0, 1), 'moor', 5)
    for x, y in ((32, 95), (35, 100), (39, 101), (43, 98)): s.b(x, y, x + 1, y + 1, 'gold', 2); s.dot('gold', 4, (x + 1, y + 1))
    s.foot(6, 40, 106, 111, 'stone', 2)
    s.door(18, 88, 12, 22, 'wood', arch=5, frame='stone', step='stone'); s.b(21, 92, 26, 94, 'lamp', 1); s.vl(24, 92, 94, 'wood', 5); s.lampion(11, 90)
    s.outline(); return s


def th_b():
    """The schoolmistress's.  The bell on the gable was the school's; when they built the new one she asked for it, and she still rings it at nine.  The blackboard by the door says what day it is."""
    s = Board(3, 8, 103)
    s.wall(s.below(24, 33, 1.2, 6, 42, 127), 'sage', 'plaster', 2, right=4); s.quoins(42, 64, 122, 1, 'stone', 1); s.quoins(6, 64, 122, -1, 'stone', 1)
    s.gable(24, 22, 33, 1.2, 20, 'slate', 'slate', 2, 4, 3, vm='terra', ch=4, tw=6, top=1, low=1)
    s.stack(33, 20, 8, 17, 'brick', 'stone', pots=1, fall=4)
    # the bell in its little house
    s.sb(28, 20, 31, 30, 2); s.b(19, 8, 28, 32, 'stone', 2); s.vl(19, 8, 32, 'stone', 1); s.b(26, 8, 28, 32, 'stone', 4); s.b(21, 14, 26, 25, 'dark', 6); s.hl(18, 29, 32, 'stone', 5)
    s.b(22, 16, 25, 21, 'brass', 2); s.vl(22, 17, 21, 'brass', 0); s.vl(25, 17, 21, 'brass', 4); s.hl(21, 26, 21, 'brass', 3); s.dot('brass', 5, (23, 22), (24, 22)); s.hl(22, 25, 15, 'oak', 4)
    s.gable(24, 7, 7, 0.9, 5, 'slate', 'slate', 1, 4, 2, vm='terra', ch=3, tw=5, top=0, low=0)
    s.fill(s.disc(24, 52, 4), 'wine', 4); s.fill(s.disc(24, 52, 3), 'glass', 3); s.dot('glass', 1, (22, 51), (23, 50)); s.vl(23, 49, 54, 'white', 2); s.hl(21, 26, 52, 'white', 2)
    # first floor: a window you could teach by
    s.sb(37, 68, 39, 94, 1); s.wall(s.box(13, 69, 35, 92), 'cream', 'plaster', 1, right=3); s.hip(11, 37, 69, 8, 4, 4, 'slate', 'slate', ch=3, tw=5); s.hl(11, 37, 69, 'terra', 3); s.hl(11, 37, 70, 'terra', 6)
    s.win(15, 73, 19, 16, 4, 3, 'white', lit=True, sill=None, curtain='wine'); s.b(12, 91, 36, 92, 'cream', 1); s.hl(12, 36, 93, 'cream', 5); s.sb(14, 94, 37, 97, 2)
    for x in (15, 31): s.b(x, 94, x + 2, 96, 'oak', 3); s.hl(x, x + 2, 97, 'oak', 6)
    s.foot(6, 42, 122, 127, 'stone', 2)
    s.door(18, 103, 12, 23, 'wine', arch=5, frame='stone', step='stone', t=2); s.b(21, 107, 26, 109, 'lamp', 1); s.vl(24, 107, 109, 'wine', 4)
    s.b(33, 107, 40, 118, 'wood', 4); s.b(34, 108, 39, 115, 'fir', 5); s.hl(35, 38, 110, 'cloth', 2); s.hl(35, 37, 112, 'cloth', 3); s.dot('cloth', 2, (38, 113)); s.vl(33, 119, 122, 'wood', 5); s.vl(40, 119, 122, 'wood', 6); s.hl(33, 40, 107, 'wood', 1)
    s.win(9, 107, 6, 11, 1, 2, 'white', lit=True)
    s.outline(); return s


def th_c():
    """Six children.  The left side was the wash-house until the fourth, and the two windows in the roof went in a fifth and a sixth apart, by different men.  The kite's been on the chimney since spring."""
    s = Board(5, 7, 107)
    # what was the wash-house, a step back
    s.wall(s.box(4, 74, 24, 107), 'ochre', 'plaster', 3, right=0, seed=3); s.sb(18, 74, 22, 107, 1)
    s.front(s.poly((0, 78), (4, 61), (24, 61), (24, 78)), 61, 'terra', 3, kind='pan', ch=5, tw=4, top=1, low=1); s.hl(4, 23, 60, 'terra', 1); s.ln(0, 77, 4, 61, 'terra', 1); s.eave(0, 22, 78, 'terra', 3, 3, wx0=4, wx1=22)
    s.win(8, 86, 10, 12, 2, 2, 'white', lit=True, curtain='gold')
    s.wall(s.box(22, 42, 74, 111), 'ochre', 'plaster', 2, right=5); s.quoins(74, 50, 104, 1, 'stone', 1); s.vl(22, 46, 111, 'ochre', 0)
    s.hip(17, 78, 42, 32, 17, 13, 'crimson', 'pan', ch=5, tw=4, top=1, low=1); s.eave(17, 78, 42, 'crimson', 3, 4, tails=6, wx0=22, wx1=74)
    s.dormer(37, 14, 12, 12, 'crimson', 'pan', wall='cream', lit=True, back=8)
    # the other man's window: a lid, not a gable
    s.shade(s.poly((66, 24), (71, 29), (71, 40), (52, 40), (52, 36)), 2); s.b(51, 24, 65, 36, 'cream', 2); s.b(63, 24, 65, 36, 'cream', 4); s.win(53, 25, 11, 11, 3, 2, 'white', lit=False, sill=None); s.b(50, 37, 66, 37, 'cream', 1); s.front(s.poly((48, 24), (51, 17), (65, 17), (68, 24)), 17, 'crimson', 2, kind='pan', ch=4, tw=4, top=0, low=0); s.hl(48, 67, 24, 'crimson', 1); s.hl(48, 67, 25, 'oak', 6)
    s.stack(24, 3, 9, 19, 'brick', 'stone', pots=1)
    # the kite
    s.fill(s.poly((14, 0), (20, 6), (14, 14), (9, 6)), 'gold', 1); s.fill(s.poly((14, 0), (20, 6), (14, 6)), 'navyp', 1); s.fill(s.poly((9, 6), (14, 6), (14, 14)), 'navyp', 3); s.vl(14, 1, 13, 'oak', 4); s.hl(9, 19, 6, 'oak', 4)
    for x, y in ((15, 14), (16, 16), (15, 18), (17, 20)): s.dot('red', 1, (x, y), (x + 1, y)); s.dot('cloth', 3, (x, y + 1))
    s.ln(17, 6, 24, 5, 'cloth', 4)
    for x, l, c in ((28, True, 'red'), (43, False, 'cloth'), (58, True, 'cloth')): s.win(x, 52, 10, 14, 2, 3, 'white', lit=l, curtain=c); s.shutters(x, 52, 10, 14, 'fir', sw=3, right='hung' if x == 43 else 'open')
    s.band(22, 74, 75, 'stone', 1)
    s.foot(22, 74, 105, 111, 'stone', 2); s.foot(4, 20, 102, 107, 'stone', 3)
    s.door(34, 84, 12, 26, 'red', arch=6, frame='stone', step='stone', t=3); s.b(37, 88, 42, 90, 'lamp', 1); s.vl(40, 88, 90, 'red', 5)
    s.win(53, 85, 15, 13, 3, 2, 'white', lit=True, curtain='gold'); s.shutters(53, 85, 15, 13, 'fir', sw=3); s.flowers(52, 17, 99, 'red', 'pink', 'gold')
    # what they left out: a ball, a hoop, a little cart
    s.fill(s.disc(26.5, 108, 3), 'red', 2); s.fill(s.disc(26.5, 109.4, 2), 'cloth', 1); s.hl(24, 28, 108, 'dark', 6); s.dot('cloth', 0, (26, 108))
    s.b(5, 100, 16, 105, 'navyp', 3); s.hl(5, 16, 100, 'navyp', 1); s.hl(5, 16, 105, 'navyp', 6); s.b(6, 97, 10, 99, 'pink', 2); s.dot('wood', 3, (17, 101), (18, 100), (19, 99));
    for x in (7, 13): s.fill(s.disc(x + 1.5, 106.5, 2.4), 'oak', 5); s.dot('oak', 1, (x + 1, 106))
    s.outline(); return s


def th_d():
    """The old judge's.  He had the porch put on when he was made a judge and has been sorry since, because he has to walk between those pillars to buy fish.  The wisteria is winning."""
    s = Board(4, 6, 109)
    s.wall(s.box(6, 36, 57, 95), 'stone', 'stone', 2, right=6)
    s.hip(1, 62, 36, 24, 17, 12, 'plum', 'scale', ch=4, tw=6, top=1, low=1)
    s.stack(12, 1, 9, 15, 'moor', 'stone', pots=2); s.stack(44, 1, 9, 15, 'moor', 'stone', pots=1)
    s.b(2, 36, 61, 38, 'stone', 1); s.hl(2, 61, 36, 'stone', 0); s.hl(2, 61, 39, 'stone', 5); s.sb(6, 40, 57, 42, 2); s.sb(6, 43, 57, 43, 1); s.b(57, 36, 61, 38, 'stone', 3)
    for x, l in ((11, True), (27, False), (43, True)): s.win(x, 44, 9, 11, 2, 2, 'white', lit=l, curtain='wine' if l else 'cloth'); s.dot('stone', 0, (x + 4, 42), (x + 4, 43))
    # the tall window he watches from
    s.win(10, 68, 12, 20, 2, 4, 'white', lit=True, curtain='wine'); s.b(9, 65, 22, 67, 'stone', 1); s.hl(9, 22, 67, 'stone', 5)
    s.foot(6, 57, 90, 95, 'stone', 2)
    # the porch
    s.sb(27, 66, 57, 89, 2); s.sb(56, 64, 57, 95, 1); s.b(28, 68, 52, 93, 'stone', 4); s.door(34, 70, 13, 23, 'fir', arch=6, frame='stone', step=None, t=2); s.b(37, 74, 43, 76, 'lamp', 1); s.sb(28, 68, 52, 70, 1)
    for x in (27, 50): s.b(x, 69, x + 4, 92, 'cream', 1); s.vl(x, 69, 92, 'cream', 0); s.vl(x + 3, 69, 92, 'cream', 3); s.vl(x + 4, 69, 92, 'cream', 5); s.b(x - 1, 67, x + 5, 69, 'cream', 1); s.hl(x - 1, x + 5, 69, 'cream', 4); s.b(x - 1, 91, x + 5, 93, 'cream', 2); s.hl(x - 1, x + 5, 93, 'cream', 5)
    s.wall(s.below(41, 57, .42, 25, 56, 64), 'cream', 'plaster', 2); s.gable(41, 17, 57, 0.42, 5, 'plum', 'slate', 1, 4, 1, vm='cream', ch=3, tw=5, top=0, low=0, ridge=False); s.b(25, 63, 56, 66, 'cream', 1); s.hl(25, 56, 63, 'cream', 0); s.hl(25, 56, 66, 'cream', 5); s.b(53, 63, 56, 66, 'cream', 3)
    s.b(25, 93, 56, 95, 'stone', 1); s.hl(25, 56, 93, 'stone', 0); s.hl(25, 56, 95, 'stone', 5)
    # wisteria: up the corner of the porch, along the top of it and up under the eaves
    s.ln(23, 92, 24, 60, 'oak', 3); s.ln(24, 92, 25, 60, 'oak', 5); s.ln(24, 60, 21, 42, 'oak', 4)
    s.ivy(s.poly((20, 40), (30, 40), (26, 46), (25, 56), (33, 57), (31, 62), (25, 66), (21, 66), (20, 52)), 1, .74); s.ivy(s.poly((32, 57), (50, 57), (52, 61), (40, 59), (33, 61)), 2, .6)
    for x, y, h in ((20, 46, 6), (24, 53, 7), (28, 59, 6), (22, 62, 8), (26, 64, 5), (34, 59, 4), (45, 59, 4), (22, 41, 4)): s.b(x, y, x + 1, y + h - 1, 'violet', 1); s.vl(x + 1, y, y + h - 1, 'violet', 3); s.dot('violet', 0, (x, y + 1)); s.dot('violet', 2, (x, y + h))
    s.outline(); return s


def th_e():
    """The house that leans.  Nobody lives in it who minds.  It went over the winter the drains were dug, two fingers a year and then all at once, and the beam's been there so long there's a bird in it."""
    s = Board(3, 9, 113)
    s.wall(s.below(22, 30, 1.4, 7, 37, 143), 'ochre', 'plaster', 2, right=4)
    s.gable(22, 18, 30, 1.4, 24, 'terra', 'slate', 2, 4, 3, vm='oak', ch=4, tw=5, top=1, low=1)
    s.stack(27, 14, 8, 20, 'brick', 'stone', pots=1, fall=4)
    s.win(18, 44, 9, 11, 2, 2, 'oak', lit=True)
    s.beam(7, 37, 60, 'oak', 2, 3); s.brace(9, 72, 16, 62, 'oak', 3); s.brace(35, 72, 29, 62, 'oak', 4)
    s.win(18, 66, 10, 13, 2, 3, 'white', lit=False, curtain='cloth'); s.shutters(18, 66, 10, 13, 'fir', sw=4, left='hung')
    s.jetty(5, 39, 84, 'oak', 7, 3, 3); s.wall(s.box(8, 87, 36, 143), 'ochre', 'plaster', 2, right=4, seed=5); s.sb(8, 87, 36, 89, 2); s.sb(8, 90, 36, 90, 1)
    s.win(11, 94, 9, 13, 2, 3, 'white', lit=True, curtain='red'); s.win(25, 94, 9, 13, 2, 3, 'white', lit=True, curtain='red'); s.flowers(10, 25, 108, 'red', 'pink')
    s.b(29, 120, 35, 128, 'brick', 2); s.hl(29, 35, 122, 'brick', 4); s.hl(29, 35, 125, 'brick', 4); s.hl(30, 35, 128, 'brick', 4); s.dot('brick', 4, (31, 121), (34, 123), (32, 124), (30, 126), (33, 127)); s.hl(29, 35, 119, 'ochre', 4); s.dot('ochre', 1, (28, 121), (28, 124), (28, 127))
    s.ln(12, 114, 15, 119, 'ochre', 5); s.ln(15, 119, 13, 124, 'ochre', 5)                                # a crack, running down from the window
    s.lean(3)
    # the foot of it never moved, and neither did the door
    s.b(6, 136, 40, 143, 'stone', 2); s.foot(8, 38, 136, 143, 'stone', 2); s.door(18, 118, 12, 24, 'wood', arch=5, frame='stone', step='stone', t=3); s.b(21, 122, 26, 124, 'lamp', 1); s.vl(24, 122, 124, 'wood', 5)
    # the prop, the board it leans on, and who's in it
    s.sb(36, 98, 38, 118, 1); s.b(38, 90, 40, 106, 'oak', 2); s.vl(38, 90, 106, 'oak', 1); s.vl(40, 90, 106, 'oak', 5)
    for y in range(96, 142): x = 40 + (y - 96) // 11; s.dot('wood', 1, (x, y)); s.dot('wood', 2, (x + 1, y)); s.dot('wood', 5, (x + 2, y))
    s.b(41, 140, 47, 143, 'stone', 3); s.hl(41, 47, 140, 'stone', 1); s.b(41, 93, 46, 95, 'gold', 4); s.hl(41, 46, 93, 'gold', 2); s.dot('gold', 1, (42, 93), (45, 93)); s.bird(41, 88, 'wood', 1)
    s.outline(); return s


def th_f():
    """The printer's.  The press is on the ground floor because it goes through any other.  He dries the sheets across the big window in the roof, so on a Friday you can read the news from the street
    if your eyes are good."""
    s = Board(4, 7, 127)
    s.wall(s.box(5, 40, 58, 82), 'cream', 'plaster', 2, right=5)
    F = s.poly((0, 42), (5, 12), (58, 12), (63, 42)); s.front(F, 12, 'blue', 3, kind='slate', ch=4, tw=6, top=2, low=1); s.ln(1, 41, 6, 12, 'blue', 0); s.ln(2, 41, 7, 12, 'blue', 4); s.ln(62, 41, 57, 12, 'blue', 5); s.ridge(5, 58, 9, 'blue', 1, 3, 6)
    s.eave(0, 63, 42, 'blue', 3, 4, wx0=5, wx1=58)
    s.stack(8, 0, 9, 19, 'brick', 'stone', pots=1)
    for x in (5, 24, 56): s.post(x, 45, 80, 'oak', 3, 3)
    s.beam(5, 58, 60, 'oak', 2, 3); s.brace(9, 59, 15, 47, 'oak', 3); s.brace(23, 78, 17, 63, 'oak', 3); s.brace(9, 78, 14, 63, 'oak', 3)
    s.win(11, 64, 10, 13, 2, 2, 'oak', lit=True)
    # the big window in the roof goes down through the eave
    s.shade(s.poly((54, 30), (59, 35), (59, 42), (54, 42)), 2); s.wall(s.poly((30, 34), (42, 22), (54, 34), (54, 80), (30, 80)), 'cream', 'plaster', 1, right=3, seed=3); s.gable(42, 15, 17, 1.0, 13, 'blue', 'slate', 1, 4, 3, vm='oak', ch=4, tw=5, top=0, low=0)
    s.post(28, 38, 80, 'oak', 3, 3); s.post(54, 38, 80, 'oak', 3, 4); s.beam(30, 55, 36, 'oak', 2, 3); s.b(41, 22, 43, 35, 'oak', 3); s.vl(43, 22, 35, 'oak', 5)
    s.win(32, 40, 21, 18, 4, 3, 'oak', lit=True, sill=None); s.ln(33, 44, 51, 44, 'cloth', 5)
    for x, k in ((34, 0), (39, 1), (45, 0)): s.b(x, 44 + k, x + 4, 52 + k, 'cloth', 1); s.vl(x + 4, 44 + k, 52 + k, 'cloth', 4); [s.hl(x + 1, x + 3 - (y % 2), y + k, 'dark', 3) for y in (46, 48, 50)]
    s.beam(30, 55, 60, 'oak', 2, 3); s.brace(33, 78, 38, 64, 'oak', 3); s.brace(52, 78, 46, 64, 'oak', 4)
    s.wall(s.box(8, 82, 55, 111), 'moor', 'rubble', 2, right=5); s.jetty(3, 60, 79, 'oak', 8, 4, 4)
    s.door(18, 89, 12, 21, 'wood', arch=5, frame='stone', step='stone', t=2); s.b(21, 93, 26, 95, 'lamp', 1); s.vl(24, 93, 95, 'wood', 5)
    # the shop window, bowed out under a scrap of canvas
    s.b(35, 90, 56, 107, 'oak', 4); s.win(36, 91, 20, 14, 5, 2, 'oak', lit=True, sill=None); s.awning(34, 57, 87, 5, 'navyp', 'cloth', 4); s.b(35, 105, 56, 107, 'oak', 3); s.hl(35, 56, 105, 'oak', 1); s.hl(35, 56, 108, 'oak', 6); s.sb(37, 109, 57, 109, 2)
    s.foot(8, 34, 108, 111, 'moor', 2); s.b(9, 90, 14, 101, 'cloth', 2); s.vl(14, 90, 101, 'cloth', 4); s.hl(10, 13, 92, 'dark', 3); s.b(10, 94, 13, 97, 'dark', 3); s.hl(10, 13, 99, 'dark', 3); s.hl(10, 12, 100, 'dark', 3)      # today's, pasted up
    s.outline(); return s


def th_g():
    """The notary's.  Built to be believed.  The little tower on the corner has one room in it with one chair, where people sit while he reads to them who got what."""
    s = Board(5, 8, 131)
    s.wall(s.poly((11, 62), (43, 34), (75, 62), (75, 128), (11, 128)), 'mauve', 'stone', 2, right=7)
    s.gable(43, 35, 32, 0.88, 28, 'slate', 'slate', 2, 4, 4, vm='stone', ch=4, tw=6, top=1, low=1)
    s.stack(58, 12, 11, 27, 'mauve', 'stone', pots=2)
    s.b(41, 25, 44, 32, 'stone', 1); s.vl(44, 25, 32, 'stone', 4); s.fill(s.disc(43, 24, 2.6), 'stone', 1); s.dot('stone', 3, (44, 24), (44, 25))
    for x, a in ((8, 0), (75, 3)): s.b(x, 62, x + 4, 66, 'stone', 1 + a); s.hl(x, x + 4, 66, 'stone', 5)
    s.fill(s.disc(43, 52, 7), 'stone', 1); s.fill(s.disc(43, 52, 5.4), 'dark', 5); s.fill(s.disc(43, 52, 4.8), 'glass', 4); s.vl(42, 47, 56, 'stone', 2); s.hl(38, 47, 51, 'stone', 2); s.dot('glass', 1, (40, 49), (39, 50), (44, 53), (45, 54)); s.shade(s.disc(43, 52, 7) & (s.X > 46) & (s.Y > 53), 1)
    s.band(11, 75, 66, 'stone', 1)
    for x, l in ((26, True), (40, True), (55, False)): s.win(x, 73, 9, 17, 2, 3, 'white', lit=l, curtain='wine' if l else None); s.b(x - 1, 70, x + 9, 72, 'stone', 1); s.hl(x - 1, x + 9, 72, 'stone', 5); s.dot('stone', 0, (x + 3, 69), (x + 4, 69), (x + 5, 69))
    s.band(11, 75, 95, 'stone', 1)
    for x, l in ((15, False), (57, True)): s.win(x, 101, 10, 18, 2, 4, 'white', lit=l, curtain='wine' if l else 'cloth'); s.b(x - 1, 98, x + 10, 100, 'stone', 1); s.hl(x - 1, x + 10, 100, 'stone', 5)
    # the corner tower, on its corbels
    s.sb(24, 56, 27, 94, 1); s.drum(13, 9, 46, 86, 'mauve', 'stone', 1, bend=2); s.cone(13, 12, 18, 50, 'slate', bend=3, ch=4, tw=5)
    for x in range(1, 26):
        z = (x + .5 - 13) / 12.0; y = 46 + int(round(3 * np.sqrt(max(0, 1 - z * z)))); s.dot('stone', 1 if z < .2 else 3, (x, y)); s.dot('stone', 6, (x, y + 1)); s.sb(x, y + 2, x, y + 4, 2) if abs(z) < .74 else None
    s.vl(12, 13, 19, 'brass', 1); s.vl(13, 13, 19, 'brass', 4); s.b(9, 13, 12, 15, 'red', 2); s.hl(9, 12, 15, 'red', 4)
    s.win(9, 57, 8, 15, 1, 3, 'white', lit=True)
    for k, r in enumerate((8, 6, 4, 2)): y = 88 + k * 3; s.b(13 - r, y, 12 + r, y + 2, 'stone', 1 + (k % 2)); s.hl(13 - r, 12 + r, y + 2, 'stone', 5); s.b(12 + r - 2, y, 12 + r, y + 1, 'stone', 4)
    # the door, its steps, the balls on their posts
    s.foot(11, 75, 120, 127, 'stone', 2)
    s.door(33, 102, 14, 22, 'oak', arch=7, frame='stone', step=None, t=2); s.b(37, 106, 43, 108, 'lamp', 1); s.vl(40, 104, 123, 'oak', 6); s.dot('brass', 1, (38, 114), (42, 114))
    for i, y in enumerate((122, 124, 126)): s.b(30 - i * 2, y, 49 + i * 2, y + 1, 'stone', 1); s.hl(30 - i * 2, 49 + i * 2, y, 'stone', 0); s.hl(30 - i * 2, 49 + i * 2, y + 1, 'stone', 4)
    for x in (27, 50): s.b(x, 113, x + 3, 121, 'stone', 1 if x < 40 else 2); s.vl(x + 3, 113, 121, 'stone', 5); s.fill(s.disc(x + 2, 111, 2.6), 'stone', 1); s.dot('stone', 4, (x + 3, 112), (x + 2, 113)); s.hl(x, x + 3, 114, 'stone', 4)
    s.outline(); return s


def th_h():
    """The ferryman's.  When his first boat was past mending he turned it over and put it above the door, and it hasn't let in a drop since, which it never managed on the water."""
    s = Board(3, 6, 137)
    B = bend((13, 6), (20, 19)); s.wall(s.below(24, 22, B, 6, 42, 95), 'sky', 'board', 2, right=4)
    s.gable(24, 21, 22, B, 16, 'umber', 'shake', 2, 4, 3, vm='wood', ch=4, tw=5, top=1, low=1)
    s.stack(32, 5, 8, 19, 'rust', 'stone', pots=1, fall=4)
    s.fill(s.disc(24, 38, 6), 'white', 1); s.fill(s.disc(24, 38, 4.4), 'lamp', 2); s.vl(23, 34, 41, 'white', 3); s.vl(24, 34, 41, 'white', 3); s.hl(20, 27, 37, 'white', 3); s.shade(s.disc(24, 38, 6) & (s.X + s.Y > 67), 1)
    for x, l in ((11, False), (28, True)): s.win(x, 51, 9, 11, 2, 2, 'white', lit=l, curtain='wine'); s.shutters(x, 51, 9, 11, 'wine', sw=3)
    # the boat
    s.sb(12, 72, 37, 84, 2); hull = s.poly((9, 77), (12, 71), (18, 66), (24, 64), (30, 66), (36, 71), (39, 77))
    s.rows(hull, s.X, (s.Y + np.abs(s.X - 24) // 3).astype(int), 'navyp', 2, kind='plank', ch=3, top=0, low=0); s.shade(hull & (s.X > 29), 1); s.shade(hull & (s.X > 34), 1); s.ln(24, 63, 24, 76, 'cloth', 1); s.b(9, 75, 39, 76, 'cloth', 1); s.b(33, 75, 39, 76, 'cloth', 3); s.hl(9, 39, 77, 'navyp', 7); s.dot('cloth', 2, (23, 62), (24, 62))
    for x in (11, 35): s.post(x, 78, 92, 'wood', 2, 3)
    s.foot(6, 42, 90, 95, 'stone', 2)
    s.door(18, 77, 12, 18, 'wood', arch=0, frame='white', step='stone', t=3); s.b(21, 79, 26, 82, 'lamp', 1); s.vl(24, 79, 82, 'wood', 5); s.sb(17, 77, 30, 79, 2)
    # his oars, his ring
    s.ln(41, 64, 38, 94, 'wood', 1); s.ln(42, 64, 39, 94, 'wood', 4); s.b(40, 60, 42, 66, 'wood', 2); s.vl(42, 60, 66, 'wood', 5)
    r = s.disc(9.5, 84, 4.4) & ~s.disc(9.5, 84, 2); s.fill(r, 'cloth', 1); s.fill(r & ((abs(s.X - 9) < 2) ^ (abs(s.Y - 84) < 1)), 'red', 2); s.shade(r & (s.X + s.Y > 95), 2)
    s.outline(); return s


ALL = dict(th_a=th_a, th_b=th_b, th_c=th_c, th_d=th_d, th_e=th_e, th_f=th_f, th_g=th_g, th_h=th_h)
