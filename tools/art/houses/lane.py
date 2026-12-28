"""lane.py - the houses round the back (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def th_j():
    """The doctor's.  The gable end is the surgery, the rest is where he lives, a step back from the street so people think twice.  The green lamp means he's in.  He grows most of what he prescribes."""
    s = Board(6, 7, 139)
    # the house, set back
    s.wall(s.box(50, 46, 90, 104), 'sage', 'plaster', 2, right=5); s.sb(50, 46, 54, 104, 1)
    s.hip(40, 95, 46, 30, 15, 13, 'terra', 'pan', ch=5, tw=4, left=False, top=1, low=1); s.eave(48, 95, 46, 'terra', 3, 4, tails=6, wx0=52, wx1=90)
    s.stack(76, 6, 10, 20, 'brick', 'stone', pots=2)
    s.dormer(63, 19, 11, 11, 'terra', 'pan', wall='cream', lit=True, back=7)
    for x, l in ((58, True), (74, False)): s.win(x, 56, 10, 14, 2, 3, 'white', lit=l, curtain='cloth'); s.shutters(x, 56, 10, 14, 'wine', sw=3)
    s.win(70, 82, 14, 13, 3, 2, 'white', lit=True, curtain='wine'); s.shutters(70, 82, 14, 13, 'wine', sw=3)
    s.foot(50, 90, 99, 104, 'stone', 2)
    # the porch in the corner: a lid on two posts
    s.b(48, 80, 65, 107, 'sage', 4)
    s.door(50, 83, 12, 25, 'wine', arch=0, frame='white', light=5, step=None, t=2); s.sb(48, 80, 65, 83, 2)
    s.front(s.poly((44, 80), (47, 72), (66, 72), (69, 80)), 72, 'terra', 3, kind='pan', ch=4, tw=4, top=0, low=0); s.hl(44, 68, 80, 'terra', 1); s.hl(44, 68, 81, 'oak', 6); s.post(65, 82, 107, 'white', 2, 2); s.sb(68, 82, 72, 90, 1)
    s.b(47, 107, 68, 111, 'stone', 1); s.hl(47, 68, 107, 'stone', 0); s.hl(47, 68, 109, 'stone', 4); s.hl(47, 68, 111, 'stone', 5); s.vl(68, 108, 111, 'stone', 4)
    s.b(62, 86, 65, 91, 'iron', 5); s.b(63, 87, 64, 90, 'leaf', 0); s.hl(62, 65, 86, 'iron', 3)
    # the physic garden
    s.b(70, 105, 93, 111, 'moor', 5); s.hl(70, 93, 105, 'moor', 4)
    for i, x in enumerate(range(70, 93, 4)): s.b(x, 104 - i % 2, x + 2, 107, 'leaf', 2 + i % 3); s.dot('leaf', 1, (x + 1, 103 - i % 2)); s.dot(('violet', 'gold', 'pink', 'cloth')[i % 4], 1, (x, 103), (x + 2, 104))
    s.b(69, 108, 94, 109, 'cloth', 2); s.hl(69, 94, 109, 'cloth', 4)
    for x in range(69, 95, 3): s.vl(x, 106, 111, 'cloth', 1); s.vl(x + 1, 107, 111, 'cloth', 4)
    # the surgery, standing forward
    s.wall(s.below(27, 26, .95, 6, 48, 111), 'sage', 'plaster', 1, right=5, seed=4); s.quoins(6, 56, 105, -1, 'stone', 1); s.quoins(48, 56, 105, 1, 'stone', 1)
    s.gable(27, 26, 26, .95, 25, 'terra', 'pan', 1, 4, 3, vm='wood', ch=4, tw=4, top=1, low=1)
    s.sb(49, 58, 52, 105, 1)
    s.fill(s.disc(27, 42, 5), 'stone', 1); s.fill(s.disc(27, 42, 3.6), 'lamp', 1); s.vl(26, 38, 45, 'white', 2); s.hl(23, 30, 41, 'white', 2); s.brace(14, 50, 20, 45, 'wood', 3); s.brace(39, 50, 33, 45, 'wood', 4); s.beam(9, 45, 52, 'wood', 2, 3)
    s.win(15, 60, 24, 17, 5, 3, 'white', lit=True, curtain='cloth'); s.shutters(15, 60, 24, 17, 'wine', sw=5); s.flowers(14, 26, 78, 'violet', 'white', 'gold')
    s.win(13, 88, 12, 13, 2, 2, 'white', lit=True, blind=5); s.win(30, 88, 12, 13, 2, 2, 'white', lit=True, blind=8); s.shutters(13, 88, 12, 13, 'wine', sw=3); s.shutters(30, 88, 12, 13, 'wine', sw=3)
    s.foot(6, 48, 105, 111, 'stone', 2)
    s.outline(); return s


def th_l():
    """The harbour pilot's.  He can see the bar from the glass room and he hasn't been late for a ship in thirty years.  Three storeys of ladder: his knees don't thank him for the view."""
    s = Board(3, 8, 149)
    s.wall(s.box(6, 56, 41, 127), 'sky', 'board', 2, right=5); s.post(6, 56, 124, 'white', 2, 2); s.post(40, 56, 124, 'white', 2, 3)
    s.hip(2, 45, 54, 20, 17, 13, 'crimson', 'slate', ch=4, tw=5, top=1, low=1); s.eave(2, 45, 54, 'crimson', 3, 4, wx0=6, wx1=41)
    # the glass room, its walk and its rail
    s.sb(35, 22, 40, 36, 2); s.b(10, 32, 37, 35, 'white', 1); s.hl(10, 37, 32, 'white', 0); s.hl(10, 37, 35, 'white', 4); s.b(34, 32, 37, 35, 'white', 3); s.sb(12, 36, 39, 39, 2)
    s.b(14, 15, 33, 31, 'white', 2); s.b(15, 17, 32, 29, 'lamp', 2)
    for x in (14, 20, 27, 33): s.vl(x, 15, 31, 'white', 1 if x < 22 else 3)
    s.hl(14, 33, 24, 'white', 3); s.b(30, 17, 32, 29, 'lamp', 3); s.hl(15, 32, 17, 'lamp', 4)
    s.b(22, 21, 25, 26, 'navyp', 4); s.b(23, 18, 24, 20, 'rose', 1); s.hl(22, 25, 18, 'navyp', 3); s.hl(18, 22, 21, 'brass', 2)          # him, and his glass
    s.hip(11, 36, 15, 8, 5, 6, 'crimson', 'slate', ch=3, tw=5, caps=True); s.hl(11, 36, 15, 'crimson', 1); s.hl(11, 36, 16, 'crimson', 6)
    s.b(23, 0, 24, 4, 'white', 1); s.vl(24, 0, 4, 'white', 4); s.dot('red', 1, (23, 0), (24, 0))
    s.rail(9, 38, 26, 7, 'white', 4, 2)
    # floors
    s.win(11, 65, 10, 14, 2, 3, 'white', lit=True, curtain='wine'); s.win(27, 65, 10, 14, 2, 3, 'white', lit=False, curtain='cloth'); s.shutters(11, 65, 10, 14, 'wine', sw=3); s.shutters(27, 65, 10, 14, 'wine', sw=3)
    s.b(6, 86, 41, 88, 'white', 1); s.hl(6, 41, 88, 'white', 4); s.sb(6, 89, 41, 90, 1)
    s.win(33, 98, 7, 12, 1, 2, 'white', lit=True)
    s.foot(6, 41, 121, 127, 'stone', 2)
    s.door(18, 101, 12, 24, 'red', arch=0, frame='white', step='stone', light=5); s.b(14, 95, 33, 96, 'crimson', 2); s.hl(14, 33, 95, 'crimson', 1); s.hl(14, 33, 97, 'crimson', 6); s.sb(16, 98, 32, 99, 2)
    # port light, starboard light, and a barometer
    s.b(9, 100, 12, 105, 'iron', 4); s.b(10, 101, 11, 104, 'red', 1); s.b(9, 110, 12, 115, 'iron', 4); s.b(10, 111, 11, 114, 'leaf', 1)
    s.outline(); return s


def th_m():
    """The smith's.  Most of it is chimney.  The house part was put up round the forge, and the back of it's always warm, so every cat in the street has an opinion about the smith."""
    s = Board(5, 6, 151)
    s.wall(s.box(6, 38, 50, 91), 'moor', 'rubble', 2, right=0)
    # the forge: open to the street, black at the back
    s.b(48, 48, 74, 90, 'soot', 6)
    s.front(s.poly((2, 38), (7, 12), (56, 12), (56, 38)), 12, 'bark', 3, kind='shake', ch=5, tw=7, top=2, low=1, wild=1.3); s.ridge(7, 56, 9, 'bark', 1, 3, 8); s.sag(7, 56, 8, 37, 2); s.ln(3, 37, 8, 12, 'bark', 1); s.eave(2, 56, 38, 'bark', 3, 4, wx0=6, wx1=50)
    for x, y, w in ((14, 30, 6), (17, 31, 7), (30, 22, 4), (10, 34, 4)): s.hl(x, x + w, y, 'moss', 3); s.hl(x + 1, x + w, y + 1, 'moss', 5)
    # the pent over it
    s.sb(50, 40, 76, 60, 2); s.front(s.poly((44, 58), (48, 40), (74, 40), (78, 58)), 40, 'umber', 3, kind='shake', ch=5, tw=6, top=1, low=1, seed=4); s.ln(45, 57, 49, 40, 'umber', 1); s.ln(77, 57, 73, 40, 'umber', 6); s.b(44, 58, 78, 59, 'umber', 1); s.hl(44, 78, 60, 'oak', 7)
    # the stack: stone to the shoulder, brick above
    s.shade(s.poly((74, 6), (79, 11), (79, 46), (60, 46), (56, 42)), 2)
    s.wall(s.box(56, 24, 73, 45), 'grey', 'rubble', 2, right=4); s.fill(s.poly((54, 26), (59, 18), (71, 18), (76, 26)), 'grey', 2); s.hl(54, 75, 26, 'grey', 5); s.wall(s.box(59, 6, 71, 20), 'brick', 'brick', 2, right=3); s.b(58, 2, 72, 6, 'stone', 1); s.b(60, 3, 70, 4, 'dark', 6); s.hl(58, 72, 6, 'stone', 5); s.hl(58, 72, 5, 'stone', 3); s.vl(72, 2, 6, 'stone', 4); s.sb(59, 7, 71, 8, 2); s.vl(73, 24, 45, 'grey', 6); s.hl(56, 73, 45, 'grey', 7)
    # inside: the hearth, the hood, the anvil
    s.fill(s.poly((56, 62), (70, 62), (73, 72), (53, 72)), 'soot', 3); s.hl(53, 72, 72, 'soot', 5); s.b(54, 78, 72, 88, 'rust', 4); s.hl(54, 72, 78, 'rust', 2)
    s.b(57, 74, 69, 78, 'lamp', 3); s.b(59, 73, 67, 77, 'lamp', 1); s.dot('lamp', 0, (61, 74), (63, 73), (64, 75), (62, 76)); s.dot('red', 1, (58, 77), (68, 77), (57, 78), (66, 78)); s.dot('gold', 1, (60, 71), (65, 70), (63, 68)); s.b(54, 80, 56, 86, 'lamp', 4)
    s.b(50, 80, 57, 82, 'iron', 2); s.hl(48, 57, 80, 'iron', 1); s.b(52, 83, 55, 85, 'iron', 4); s.b(50, 86, 57, 89, 'oak', 3); s.hl(50, 57, 86, 'oak', 1)
    s.post(47, 60, 92, 'oak', 3, 2); s.post(74, 60, 92, 'oak', 3, 3); s.beam(47, 76, 61, 'oak', 2, 3)
    # the house
    s.win(10, 50, 12, 11, 2, 2, 'oak', lit=True); s.shutters(10, 50, 12, 11, 'oak', sw=3); s.b(9, 47, 22, 48, 'wood', 3); s.hl(9, 22, 47, 'wood', 1)
    s.door(33, 70, 13, 26, 'oak', arch=0, frame='stone', step='stone', t=2); s.hl(34, 44, 76, 'iron', 3); s.hl(34, 44, 86, 'iron', 3); s.b(31, 66, 47, 68, 'wood', 3); s.hl(31, 47, 66, 'wood', 1)
    s.foot(6, 31, 90, 95, 'moor', 3); s.foot(48, 76, 91, 95, 'moor', 3)
    # what he's made: shoes on the wall, a wheel with a new tyre, a horn sign
    for x, y in ((25, 46), (31, 52), (25, 57)): s.art(x, y, ['aba', 'a.a', 'c.c'], {'a': ('iron', 2), 'b': ('iron', 1), 'c': ('iron', 5)})
    w = s.disc(16, 82, 9); s.fill(w & ~s.disc(16, 82, 7.4), 'iron', 3); s.fill(s.disc(16, 82, 7.4) & ~s.disc(16, 82, 5.6), 'wood', 2); s.vl(15, 77, 87, 'wood', 2); s.vl(16, 77, 87, 'wood', 4); s.hl(11, 21, 81, 'wood', 2); s.ln(12, 78, 19, 85, 'wood', 3); s.ln(19, 78, 12, 85, 'wood', 3); s.fill(s.disc(16, 82, 2.2), 'iron', 3); s.dot('iron', 0, (12, 75), (13, 74), (10, 78)); s.sb(24, 80, 26, 91, 2)
    s.outline(); return s


def th_n():
    """The music teacher's.  Scales until six.  The bell gable was the fashion and so was the colour; she kept the colour.  In summer the doors to the balcony are open and the whole lane knows how the
    boy from number four is getting on."""
    s = Board(4, 8, 157)
    C = bend((3, 0), (6, 3), (9, 9), (11, 18), (14, 26), (20, 30), (24, 34), (27, 36))
    s.gable(32, 30, 28, bend((30, 33)), 24, 'slate', 'slate', 2, 4, 1, ch=4, tw=6, top=1, low=1)
    s.stack(6, 18, 9, 23, 'brick', 'stone', pots=2, on=1)
    w = s.below(32, 17, C, 7, 56, 127); s.wall(w, 'lilac', 'plaster', 2, right=5); s.quoins(7, 66, 121, -1, 'white', 1); s.quoins(56, 66, 121, 1, 'white', 1)
    d = np.where(s.X < 32, 31 - s.X, s.X - 32); y = 17 + np.floor(C(d)); inn = (s.X >= 5) & (s.X <= 58); H2 = np.ceil(np.gradient(C(np.arange(40.)))[np.clip(d, 0, 39)] / 2)
    e = inn & (s.Y >= y - 3) & (s.Y < y + H2); s.fill(e, 'white', np.where(s.X < 32, 1, 3)); s.fill(inn & (s.Y == y - 3), 'white', np.where(s.X < 32, 0, 2)); s.fill(inn & (s.Y == y + H2), 'lilac', 5); s.fill(inn & (s.Y == y + H2 + 1), 'lilac', 4)
    s.fill(s.disc(32, 12, 3), 'white', 1); s.shade(s.disc(32, 12, 3) & (s.X + s.Y > 45), 2)
    for x in (6, 56): s.b(x - 1, 49, x + 2, 54, 'white', 1 if x < 30 else 3); s.hl(x - 1, x + 2, 54, 'white', 5); s.hl(x - 1, x + 2, 49, 'white', 0)
    # a round window like a drum, and the clef she had cut in the plaster
    s.fill(s.disc(32, 35, 6), 'white', 1); s.fill(s.disc(32, 35, 4.6), 'lamp', 2); s.vl(31, 31, 39, 'white', 2); s.vl(32, 31, 39, 'white', 3); s.hl(28, 35, 34, 'white', 2); s.shade(s.disc(32, 35, 6) & (s.X + s.Y > 73), 1)
    s.art(29, 45, ['..ab.', '.a..b', '.a.b.', '..ab.', '.ba..', 'a.bab', 'a.b.a', '.aaa.', '..b..', '.ab..'], {'a': ('white', 0), 'b': ('white', 1)})
    s.band(7, 56, 58, 'white', 1)
    # the balcony doors
    s.b(20, 64, 43, 88, 'white', 4); s.win(21, 65, 10, 24, 1, 4, 'white', lit=True, sill=None, curtain='wine'); s.win(33, 65, 10, 24, 1, 4, 'white', lit=True, sill=None, curtain='wine'); s.b(19, 62, 44, 63, 'white', 1); s.hl(19, 44, 63, 'white', 4)
    s.b(29, 72, 34, 80, 'dark', 5); s.hl(29, 34, 72, 'dark', 3); s.hl(30, 33, 76, 'cloth', 1)                 # the piano, end on
    for x in (12, 47): s.win(x - (x > 30), 66, 7, 14, 1, 3, 'white', lit=x < 30); 
    s.shade(s.poly((16, 92), (47, 92), (50, 97), (19, 97)), 2); m = s.poly((15, 87), (48, 87), (46, 92), (17, 92)); s.fill(m, 'white', 1); s.shade(m & (s.X > 41), 2); s.hl(17, 45, 92, 'white', 5); s.hl(15, 47, 87, 'white', 0); s.b(20, 92, 23, 96, 'white', 3); s.b(40, 92, 43, 96, 'white', 4)
    s.rail(15, 47, 79, 9, 'iron', 3, 3); s.pot(17, 78, 'pink')
    # below
    s.win(12, 101, 12, 15, 2, 3, 'white', lit=True, curtain='cloth'); s.shutters(12, 101, 12, 15, 'wine', sw=3); s.flowers(11, 14, 117, 'pink', 'violet', 'white')
    s.foot(7, 56, 121, 127, 'stone', 2)
    s.door(34, 102, 13, 23, 'wine', arch=6, frame='white', step='stone', t=2); s.b(37, 106, 43, 108, 'lamp', 1); s.vl(40, 106, 108, 'wine', 4); s.lampion(51, 104)
    s.outline(); return s


def th_o():
    """The seamstress's.  She had the whole front of the roof cut open for the light, and paid for it in wedding dresses.  There's one in the window now.  It isn't collected till Saturday."""
    s = Board(3, 7, 163)
    s.wall(s.box(5, 48, 42, 111), 'white', 'plaster', 2, right=5); s.quoins(5, 56, 104, -1, 'stone', 1)
    s.hip(1, 46, 46, 28, 25, 9, 'terra', 'pan', ch=5, tw=4, top=1, low=1); s.eave(1, 46, 46, 'terra', 3, 4, tails=6, wx0=5, wx1=42)
    s.stack(6, 1, 8, 17, 'brick', 'stone', pots=1)
    # the north light: one long window right across the slope, under a lid of its own
    s.shade(s.poly((41, 22), (45, 26), (45, 43), (13, 43), (11, 40)), 2); s.b(10, 22, 40, 40, 'white', 2); s.b(38, 22, 40, 40, 'white', 4); s.win(11, 23, 28, 16, 6, 3, 'white', lit=True, sill=None); s.b(9, 40, 41, 40, 'white', 1); s.hl(9, 41, 41, 'white', 5)
    s.front(s.poly((7, 22), (11, 15), (39, 15), (43, 22)), 15, 'terra', 2, kind='pan', ch=4, tw=4, top=0, low=0); s.hl(7, 42, 22, 'terra', 1); s.hl(7, 42, 23, 'oak', 6)
    # the dress
    s.fill(s.poly((23, 29), (27, 29), (31, 39), (19, 39)), 'cloth', 0); s.vl(25, 31, 38, 'cloth', 3); s.vl(22, 34, 38, 'cloth', 2); s.b(23, 27, 26, 29, 'cloth', 1); s.b(24, 25, 25, 26, 'wood', 1); s.dot('pink', 2, (24, 30), (25, 30))
    for x, l in ((10, False), (27, True)): s.win(x, 57, 10, 14, 2, 3, 'white', lit=l, curtain='wine'); s.shutters(x, 57, 10, 14, 'wine', sw=3)
    s.band(5, 42, 78, 'stone', 1)
    # ribbon off the reel, on a line between the house and nothing
    s.ln(5, 74, 41, 76, 'cloth', 4)
    for x, c in ((8, 'red'), (14, 'gold'), (20, 'navyp'), (31, 'violet'), (37, 'pink')): s.b(x, 75, x + 1, 81 + x % 4, c, 1); s.vl(x + 1, 75, 81 + x % 4, c, 3)
    s.foot(5, 42, 105, 111, 'stone', 2)
    s.door(18, 86, 12, 23, 'wood', arch=5, frame='stone', step='stone'); s.b(21, 90, 26, 92, 'lamp', 1); s.vl(24, 90, 92, 'wood', 5)
    s.win(33, 88, 8, 13, 1, 2, 'white', lit=True, curtain='cloth')
    s.b(7, 84, 14, 91, 'wine', 2); s.hl(7, 14, 84, 'wine', 0); s.hl(7, 14, 91, 'wine', 6); s.vl(14, 84, 91, 'wine', 5); s.ln(9, 89, 12, 86, 'cloth', 1); s.dot('cloth', 1, (9, 86), (12, 89), (10, 87), (11, 88)); s.b(10, 82, 11, 83, 'iron', 4)      # scissors
    s.outline(); return s


def th_q():
    """The old baker's.  He sold the shop and kept the oven: the big chimney is the only thing in the house he's proud of.  The roses were his wife's.  He bakes for the lane on Sundays, and says it's
    to use up flour."""
    s = Board(4, 6, 167)
    s.wall(s.below(26, 23, .8, 5, 58, 95), 'ochre', 'plaster', 2, right=5)
    s.gable(26, 26, 22, .8, 18, 'terra', 'slate', 1, 4, 3, vm='oak', left=25, right=37, ch=4, tw=6, top=1, low=1)
    # the chimney, right through the middle of everything
    s.stack(31, 1, 14, 26, 'brick', 'stone', pots=3, fall=6)
    s.post(5, 42, 60, 'oak', 3, 3); s.beam(8, 47, 41, 'oak', 2, 3); s.b(25, 25, 27, 41, 'oak', 3); s.vl(27, 25, 41, 'oak', 5); s.brace(13, 41, 21, 31, 'oak', 3); s.brace(42, 41, 33, 31, 'oak', 4)
    s.win(9, 47, 12, 13, 2, 2, 'white', lit=True, curtain='gold'); s.shutters(9, 47, 12, 13, 'fir', sw=3); s.win(29, 47, 12, 13, 2, 2, 'white', lit=False, curtain='cloth'); s.shutters(29, 47, 12, 13, 'fir', sw=3, left='gone')
    s.band(5, 58, 64, 'stone', 1)
    # the oven: a brick back to it bulges out of the wall, with bread on the ledge
    s.sb(20, 72, 23, 90, 1); m = s.disc(14, 90, 9.5, 16) & (s.Y < 91); s.wall(m, 'brick', 'brick', 2, right=3); s.shade(m & ((s.X - 14) ** 2 / 90 + (s.Y - 90) ** 2 / 256 > .62) & (s.X > 14), 1); s.b(10, 80, 17, 86, 'dark', 6); s.b(11, 83, 16, 86, 'lamp', 2); s.hl(10, 17, 79, 'stone', 1); s.b(8, 87, 19, 88, 'stone', 1); s.hl(8, 19, 88, 'stone', 5)
    for x in (9, 13): s.b(x, 85, x + 3, 86, 'gold', 2); s.dot('gold', 0, (x + 1, 85)); s.hl(x, x + 3, 86, 'gold', 4)
    s.foot(5, 58, 90, 95, 'stone', 2)
    s.door(34, 71, 12, 22, 'fir', arch=5, frame='stone', step='stone', t=3); s.b(37, 75, 42, 77, 'lamp', 1); s.vl(40, 75, 77, 'fir', 5)
    # the roses, over the door and up
    s.ln(50, 92, 50, 70, 'oak', 3); s.ivy(s.poly((47, 60), (54, 58), (56, 74), (52, 92), (48, 92), (49, 72), (44, 68), (32, 69), (33, 66), (45, 64)), 3, .72)
    for x, y in ((50, 62), (53, 67), (50, 72), (52, 78), (49, 83), (52, 88), (45, 67), (40, 67), (35, 67), (54, 72)): s.dot('pink', 1, (x, y), (x + 1, y)); s.dot('red', 2, (x, y + 1)); s.dot('pink', 3, (x + 1, y + 1))
    s.outline(); return s


def th_r():
    """The librarian's.  It was a chapel, and the windows are still pointed; the books went where the pews were.  She lets the ivy have the north side.  You can hear the clock from the gate."""
    s = Board(5, 7, 173)
    s.wall(s.box(6, 42, 46, 107), 'stone', 'stone', 2, right=0); s.foot(6, 46, 102, 107, 'stone', 2)
    s.hip(1, 60, 42, 26, 17, 12, 'plum', 'scale', ch=4, tw=6, right=False, top=1, low=1); s.eave(1, 50, 42, 'plum', 3, 4, wx0=6, wx1=46)
    s.stack(12, 1, 9, 17, 'moor', 'stone', pots=1)
    # pointed windows
    def lancet(x, y, w, h, lit):
        c = x + w / 2; m = s.box(x, y + w // 2, x + w - 1, y + h) | (s.disc(x + w, y + w * .75, w) & s.disc(x, y + w * .75, w) & (s.Y <= y + w // 2)); q = np.zeros_like(m); q[:-1] |= m[1:]; q[:, :-1] |= m[:, 1:]; q[:, 1:] |= m[:, :-1]; s.fill(q | m, 'stone', 0); s.fill(s.edge(q | m, 1, 0), 'stone', 3); s.fill(m, 'lamp' if lit else 'glass', 2 if lit else 4); s.shade(s.edge(m, 0, -1) | s.edge(m, -1, 0), 2)
        for k in range(y + 3, y + h, 4): s.shade(m & (s.Y == k), 1)
        s.vl(int(c), y + 2, y + h, 'iron', 4); s.hl(x - 1, x + w, y + h + 1, 'stone', 0); s.hl(x - 1, x + w, y + h + 2, 'stone', 5)
    lancet(11, 52, 7, 16, True); lancet(30, 52, 7, 16, False)
    # the reading room, a step forward, with the big window
    s.wall(s.below(57, 26, 1.05, 40, 73, 111), 'stone', 'stone', 1, right=5, seed=3); s.sb(36, 48, 39, 104, 0)
    s.gable(57, 21, 26, 1.05, 23, 'plum', 'scale', 1, 4, 3, vm='stone', ch=4, tw=6, top=1, low=1); s.b(56, 17, 57, 25, 'stone', 1); s.vl(57, 17, 25, 'stone', 4); s.hl(54, 59, 20, 'stone', 1); s.fill(s.disc(57, 16, 1.6), 'stone', 0)
    m = s.box(48, 58, 65, 88) | (s.disc(66, 60, 18, 19) & s.disc(48, 60, 18, 19) & (s.Y < 58)); q = np.zeros_like(m); q[:-2] |= m[2:]; q[:, :-2] |= m[:, 2:]; q[:, 2:] |= m[:, :-2]; q |= m; s.fill(q, 'stone', 0); s.fill(s.edge(q, 1, 0) | s.edge(q, 0, -1) & (s.X > 57), 'stone', 4); s.fill(m, 'lamp', 2); s.shade(s.edge(m, 0, -1) | s.edge(m, -1, 0), 2)
    for x in (53, 60): s.vl(x, 48, 88, 'stone', 1); s.vl(x + 1, 48, 88, 'stone', 4)
    for y in (58, 68, 78): s.hl(48, 65, y, 'stone', 2)
    for x, y, c in ((49, 50, 'violet'), (55, 46, 'red'), (58, 49, 'gold'), (62, 52, 'navyp'), (50, 54, 'fir'), (56, 53, 'violet')): s.b(x, y, x + 2, y + 2, c, 1)
    for x in range(48, 66): s.vl(x, 81 + (x * 7) % 3, 88, ('red', 'fir', 'navyp', 'wine', 'gold')[(x // 2) % 5], 3 + x % 2) if x not in (53, 54, 60, 61) else None          # the backs of the books
    s.b(47, 89, 67, 90, 'stone', 0); s.hl(47, 67, 91, 'stone', 5); s.sb(48, 92, 68, 93, 1)
    s.foot(40, 73, 104, 111, 'stone', 2)
    # her door, under a pent
    s.door(18, 82, 12, 26, 'fir', arch=6, frame='stone', step=None, t=2); s.b(21, 87, 26, 89, 'lamp', 1); s.vl(24, 87, 89, 'fir', 5); s.front(s.poly((12, 80), (15, 74), (33, 74), (36, 80)), 74, 'plum', 3, kind='slate', ch=3, tw=5, top=0, low=0); s.hl(12, 35, 80, 'plum', 1); s.hl(12, 35, 81, 'oak', 6); s.sb(14, 82, 34, 84, 2)
    s.b(15, 107, 33, 111, 'stone', 1); s.hl(15, 33, 107, 'stone', 0); s.hl(15, 33, 109, 'stone', 4); s.hl(15, 33, 111, 'stone', 5); s.lampion(35, 88)
    s.ivy(s.poly((5, 40), (12, 44), (9, 60), (12, 76), (10, 96), (13, 107), (5, 107)), 5, .74)
    s.outline(); return s


def th_s():
    """The toll-keeper's.  He charges for the bridge, not for the advice.  The clock's right; it has to be, the gate shuts by it.  The bench is so people can sit and find the money."""
    s = Board(3, 6, 179)
    s.wall(s.box(6, 40, 41, 66), 'amber', 'plaster', 2, right=4); s.wall(s.box(8, 64, 39, 95), 'moor', 'rubble', 2, right=4)
    F = s.poly((1, 42), (4, 20), (12, 8), (35, 8), (43, 20), (46, 42)); s.front(F, 8, 'navyp', 3, kind='slate', ch=4, tw=6, top=2, low=1)
    s.fill(s.poly((1, 42), (4, 20), (12, 8), (13, 8), (7, 21), (4, 42)), 'navyp', 1); s.fill(s.poly((46, 42), (43, 20), (35, 8), (34, 8), (40, 21), (43, 42)), 'navyp', 5); s.ridge(12, 35, 5, 'navyp', 1, 3, 6); s.eave(1, 46, 42, 'navyp', 3, 3, wx0=6, wx1=41)
    s.stack(6, 1, 8, 17, 'brick', 'stone', pots=1, fall=4)
    # the clock has a gable to itself
    s.shade(s.poly((33, 27), (38, 32), (38, 42), (33, 42)), 2); s.wall(s.below(25, 15, 1.0, 17, 32, 42), 'amber', 'plaster', 1, right=2, seed=2); s.gable(25, 11, 15, 1.0, 11, 'navyp', 'slate', 1, 4, 2, vm='oak', ch=3, tw=5, top=0, low=0)
    s.fill(s.disc(25, 32, 6), 'oak', 4); s.fill(s.disc(25, 32, 4.8), 'cloth', 0); s.vl(24, 28, 32, 'dark', 5); s.hl(24, 27, 32, 'dark', 5); s.dot('oak', 3, (24, 27), (29, 32), (20, 32), (24, 36)); s.shade(s.disc(25, 32, 4.8) & (s.Y < 29), 1); s.b(16, 40, 33, 42, 'oak', 3); s.hl(16, 33, 40, 'oak', 1); s.hl(16, 33, 42, 'oak', 6)
    for x in (6, 22, 39): s.post(x, 46, 62, 'oak', 3, 3)
    s.brace(10, 61, 14, 48, 'oak', 3); s.win(11, 48, 10, 12, 2, 2, 'oak', lit=True, curtain='red'); s.win(27, 48, 10, 12, 2, 2, 'oak', lit=False)
    s.jetty(4, 43, 62, 'oak', 7, 3, 3)
    s.foot(8, 39, 91, 95, 'moor', 2)
    s.door(18, 71, 12, 22, 'wood', arch=5, frame='stone', step='stone', t=3); s.b(21, 75, 26, 77, 'lamp', 1); s.vl(24, 75, 77, 'wood', 5); s.lampion(12, 72)
    s.b(32, 71, 41, 79, 'cloth', 1); s.hl(32, 41, 71, 'wood', 2); s.hl(32, 41, 80, 'wood', 5); s.hl(34, 39, 73, 'dark', 3); s.hl(34, 37, 75, 'dark', 3); s.hl(34, 38, 77, 'dark', 3); s.sb(33, 81, 41, 81, 1)
    s.bench(31, 43, 87)
    s.outline(); return s


ALL = dict(th_j=th_j, th_l=th_l, th_m=th_m, th_n=th_n, th_o=th_o, th_q=th_q, th_r=th_r, th_s=th_s)
