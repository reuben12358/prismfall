"""hill.py - the houses up the hill (Claude 2026-12-28).  One at a time, by hand."""
from brush import *


def th_t():
    """Somebody's grandmother's.  The roof comes down like a hat over ears.  The flue's crooked because she put it in herself.  There's always a cat on the sill and it isn't always the same cat."""
    s = Board(3, 6, 191); P = bend((8, 15), (24, 37))
    s.wall(s.below(24, 18, P, 7, 41, 95), 'sage', 'plaster', 2, right=4)
    s.gable(24, 23, 18, P, 14, 'terra', 'slate', 2, 4, 3, vm='red', ch=4, tw=5, top=1, low=1)
    # the flue, and the nest nobody will move
    s.b(34, 10, 37, 30, 'iron', 3); s.vl(34, 10, 30, 'iron', 2); s.vl(37, 10, 30, 'iron', 5); s.b(36, 5, 39, 11, 'iron', 3); s.vl(36, 5, 11, 'iron', 2); s.vl(39, 5, 11, 'iron', 5); s.hl(35, 40, 4, 'iron', 2); s.hl(35, 40, 5, 'iron', 5); s.shade(s.poly((38, 24), (42, 28), (42, 36), (36, 32)), 2); s.b(35, 1, 40, 3, 'wood', 4); s.hl(35, 40, 1, 'gold', 3); s.dot('gold', 2, (34, 2), (41, 1), (37, 1)); s.dot('sky', 1, (37, 0), (38, 0))
    s.win(18, 34, 12, 13, 2, 2, 'red', lit=True, curtain='cloth'); s.flowers(17, 14, 48, 'gold', 'red')
    # the cat
    s.art(26, 41, ['a.a.', 'aaa.', '.aaa', '.aaa', 'aaaa'], {'a': ('dark', 4)}); s.dot('leaf', 0, (26, 42), (28, 42))
    s.b(7, 60, 41, 61, 'red', 3); s.hl(7, 41, 60, 'red', 1); s.hl(7, 41, 62, 'sage', 5)
    s.foot(7, 41, 90, 95, 'stone', 2)
    s.door(18, 70, 12, 23, 'red', arch=6, frame='stone', step='stone', t=2); s.fill(s.disc(24, 79, 2.4), 'lamp', 1); s.vl(23, 77, 80, 'red', 4)
    s.win(9, 71, 7, 10, 1, 2, 'red', lit=True, curtain='cloth'); s.win(33, 71, 7, 10, 1, 2, 'red', lit=True, curtain='cloth')
    s.outline()
    # hollyhocks, taller than she is
    for x, y, c in ((5, 66, 'pink'), (9, 72, 'red'), (13, 78, 'cloth'), (34, 77, 'pink'), (39, 68, 'wine'), (43, 74, 'pink')):
        s.vl(x, y, 95, 'leaf', 4); s.dot('leaf', 3, (x - 1, 90), (x + 1, 92), (x - 1, 86), (x + 1, 88), (x - 2, 91), (x + 2, 93))
        for k in range(y, 90, 4): s.dot(c, 1, (x, k), (x - 1 + (k // 4 % 2) * 2, k)); s.dot(c, 3, (x, k + 1))
    return s


def th_u():
    """The postman's.  Half the post goes out with him and half with the birds, and he'll tell you which half is late.  The loft's bigger than the bedroom."""
    s = Board(4, 6, 193)
    s.wall(s.box(6, 42, 57, 95), 'sage', 'plaster', 2, right=5); s.quoins(57, 50, 88, 1, 'stone', 1)
    F = s.poly((1, 42), (6, 18), (57, 18), (62, 42)); s.front(F, 18, 'crimson', 3, kind='pan', ch=5, tw=4, top=1, low=1); s.ln(1, 41, 6, 18, 'crimson', 0); s.ln(2, 41, 7, 18, 'crimson', 4); s.ln(62, 41, 57, 18, 'crimson', 5); s.ridge(6, 57, 15, 'crimson', 1, 3, 6); s.eave(1, 62, 42, 'crimson', 3, 4, tails=6, wx0=6, wx1=57)
    s.stack(46, 4, 9, 19, 'brick', 'stone', pots=1)
    # the loft: a white box astride the ridge, with a door for each of them
    s.shade(s.poly((31, 14), (37, 20), (37, 33), (12, 33), (8, 29)), 2); s.wall(s.box(9, 11, 31, 29), 'white', 'board', 2, right=4); s.hl(8, 32, 29, 'white', 1); s.hl(8, 32, 30, 'white', 5)
    for x in (12, 18, 24):
        for y in (14, 21): s.b(x, y, x + 3, y + 4, 'dark', 6); s.dot('white', 2, (x, y), (x + 3, y)); s.hl(x - 1, x + 4, y + 5, 'wood', 2); s.hl(x - 1, x + 4, y + 6, 'white', 4)
    s.hip(6, 34, 12, 8, 4, 6, 'crimson', 'slate', ch=3, tw=5, caps=True); s.hl(6, 34, 12, 'crimson', 1); s.hl(6, 34, 13, 'crimson', 6)
    s.bird(24, 21, 'wood', -1); s.bird(11, 14, 'wood', 1); s.bird(37, 10, 'wood', -1); s.dot('cloth', 0, (18, 24), (19, 24))
    for x, l in ((11, True), (27, False), (43, True)): s.win(x, 51, 9, 12, 2, 2, 'white', lit=l, curtain='wine'); s.shutters(x, 51, 9, 12, 'wine', sw=3)
    s.foot(6, 57, 90, 95, 'stone', 2)
    s.door(34, 70, 12, 23, 'red', arch=5, frame='stone', step='stone', t=2); s.b(37, 74, 42, 76, 'lamp', 1); s.vl(40, 74, 76, 'red', 5)
    # the box, the slot, a sack that didn't go out this morning
    s.b(49, 74, 56, 90, 'red', 2); s.vl(49, 74, 90, 'red', 1); s.b(55, 74, 56, 90, 'red', 4); s.hl(48, 57, 73, 'red', 0); s.hl(48, 57, 74, 'red', 4); s.hl(50, 54, 78, 'dark', 6); s.b(51, 81, 54, 84, 'cloth', 1); s.hl(49, 56, 90, 'red', 6)
    s.win(10, 72, 14, 11, 3, 2, 'white', lit=True, curtain='wine')
    m = s.disc(16, 89, 6.5, 6) & (s.Y < 95); s.fill(m, 'cream', 3); s.shade(m & (s.X > 18), 1); s.shade(m & (s.X < 13), -1); s.fill(s.edge(m, 0, 1) | s.edge(m, 1, 0), 'cream', 5); s.b(13, 81, 19, 83, 'cream', 2); s.hl(13, 19, 84, 'wood', 3); s.b(16, 79, 19, 81, 'cloth', 0); s.b(12, 80, 15, 82, 'cloth', 1); s.dot('red', 2, (18, 80)); s.b(14, 88, 17, 90, 'red', 3)
    s.outline(); return s


def th_v():
    """The twins'.  They fell out over the colour and had it half and half.  There's one front door, on his side, and she's had to walk through his kitchen since they were nineteen."""
    s = Board(5, 6, 197)
    # hers, a step back
    s.wall(s.below(61, 22, .9, 44, 75, 91), 'sky', 'plaster', 2, right=5, seed=2)
    s.gable(61, 19, 22, .9, 18, 'navy', 'slate', 2, 4, 3, vm='sky', ch=4, tw=5, top=1, low=1)
    s.stack(66, 2, 9, 21, 'brick', 'stone', pots=1)
    s.fill(s.disc(61, 38, 3.8), 'white', 1); s.fill(s.disc(61, 38, 2.7), 'glass', 3); s.vl(60, 35, 40, 'white', 2)
    s.win(56, 48, 11, 12, 2, 2, 'white', lit=False, curtain='violet'); s.shutters(56, 48, 11, 12, 'wine', sw=3); s.flowers(55, 13, 61, 'violet', 'white')
    s.win(56, 71, 12, 12, 2, 2, 'white', lit=True, curtain='violet'); s.shutters(56, 71, 12, 12, 'wine', sw=3); s.foot(50, 75, 86, 91, 'stone', 3)
    # his, a step forward
    s.sb(50, 40, 54, 91, 1)
    s.wall(s.below(27, 18, .9, 5, 49, 95), 'rose', 'plaster', 2, right=5); s.quoins(5, 46, 88, -1, 'stone', 1)
    s.gable(27, 25, 18, .9, 17, 'navy', 'slate', 1, 4, 3, vm='rose', ch=4, tw=5, top=1, low=1)
    s.stack(9, 3, 9, 20, 'brick', 'stone', pots=2)
    s.fill(s.disc(27, 32, 3.8), 'white', 1); s.fill(s.disc(27, 32, 2.7), 'lamp', 2); s.vl(26, 29, 34, 'white', 2)
    s.win(12, 45, 11, 13, 2, 2, 'white', lit=True, curtain='red'); s.shutters(12, 45, 11, 13, 'fir', sw=3); s.win(31, 45, 11, 13, 2, 2, 'white', lit=False); s.shutters(31, 45, 11, 13, 'fir', sw=3); s.flowers(11, 13, 59, 'red', 'gold')
    s.band(5, 49, 65, 'stone', 1)
    s.win(11, 71, 13, 12, 3, 2, 'white', lit=True, curtain='red'); s.shutters(11, 71, 13, 12, 'fir', sw=3)
    s.foot(5, 49, 90, 95, 'stone', 2)
    s.door(34, 70, 12, 23, 'fir', arch=5, frame='stone', step='stone', t=2); s.b(37, 74, 42, 76, 'lamp', 1); s.vl(40, 74, 76, 'fir', 5)
    # a rain butt they do share, on the line between
    s.vl(51, 52, 82, 'iron', 3); s.vl(52, 52, 82, 'iron', 5); s.barrel(48, 82)
    s.outline(); return s


def th_w():
    """The carrier's.  Parcels in at the arch, passengers at the bow window, and Cinder in the end stall, who doesn't bite but does singe.  They keep a bucket by."""
    s = Board(6, 6, 199)
    s.wall(s.box(5, 36, 90, 60), 'cream', 'plaster', 2, right=5); s.wall(s.box(6, 58, 90, 95), 'moor', 'rubble', 2, right=5)
    F = s.poly((0, 36), (5, 10), (90, 10), (95, 36)); s.front(F, 10, 'orange', 3, kind='shake', ch=4, tw=6, top=2, low=1); s.ln(1, 35, 6, 10, 'orange', 0); s.ln(2, 35, 7, 10, 'orange', 5); s.ln(94, 35, 89, 10, 'orange', 6); s.ridge(5, 90, 7, 'orange', 1, 3, 7); s.sag(5, 90, 6, 35, 1); s.eave(0, 95, 36, 'orange', 3, 3, wx0=5, wx1=90)
    s.stack(64, 1, 10, 17, 'brick', 'stone', pots=2)
    # the hay door goes up through the eave, over the arch
    s.shade(s.poly((37, 24), (42, 29), (42, 36), (37, 36)), 2); s.wall(s.below(24, 13, .9, 13, 36, 58), 'cream', 'plaster', 1, right=3, seed=3); s.gable(24, 16, 13, .9, 12, 'orange', 'shake', 1, 4, 3, vm='oak', ch=4, tw=5, top=0, low=0)
    s.b(23, 13, 25, 24, 'oak', 3); s.b(18, 28, 30, 44, 'dark', 6); s.wall(s.box(13, 29, 17, 44), 'oak', 'plank', 2, right=0); s.wall(s.box(31, 29, 35, 44), 'oak', 'plank', 3, right=0); s.b(19, 36, 29, 44, 'gold', 3); s.ivy(s.box(0, 0, 0, 0)); [s.dot('gold', 1 if (x * 3 + y) % 5 < 2 else 4, (x, y)) for y in range(36, 45) for x in range(19, 30) if (x * 5 + y * 3) % 4 == 0]; s.dot('gold', 2, (20, 45), (24, 46), (27, 45), (22, 47), (29, 48)); s.beam(12, 36, 45, 'oak', 2, 3)
    for x in (5, 40, 66, 87): s.post(x, 40, 57, 'oak', 3, 3)
    s.beam(5, 90, 48, 'oak', 2, 3); s.brace(43, 56, 47, 50, 'oak', 3); s.brace(65, 56, 61, 50, 'oak', 4); s.win(49, 41, 12, 13, 3, 2, 'oak', lit=True); s.win(74, 41, 10, 13, 2, 2, 'oak', lit=False)
    s.beam(5, 90, 57, 'oak', 3, 2); s.sb(6, 60, 90, 61, 1)
    # the arch
    s.foot(6, 90, 91, 95, 'moor', 2)
    s.door(14, 66, 20, 29, 'wood', arch=8, frame='stone', step=None, knob=0, t=3); s.vl(24, 67, 94, 'wood', 7); s.hl(15, 22, 77, 'iron', 3); s.hl(26, 32, 77, 'iron', 3); s.hl(15, 22, 88, 'iron', 3); s.hl(26, 32, 88, 'iron', 3); s.dot('brass', 1, (22, 83), (26, 83)); s.hl(12, 35, 95, 'stone', 4)
    s.lampion(38, 70)
    # the bow window and its canvas
    s.b(44, 68, 67, 91, 'oak', 4); s.win(45, 69, 22, 18, 5, 3, 'oak', lit=True, sill=None); s.awning(43, 68, 65, 6, 'gold', 'navyp', 4); s.b(44, 87, 67, 90, 'oak', 3); s.hl(44, 67, 87, 'oak', 1); s.hl(44, 67, 91, 'oak', 6)
    # the end stall
    s.b(73, 66, 87, 91, 'dark', 6); s.b(72, 64, 88, 65, 'oak', 2); s.vl(72, 65, 91, 'oak', 2); s.vl(88, 65, 91, 'oak', 5); s.wall(s.box(73, 80, 87, 91), 'wood', 'plank', 3, right=0); s.hl(73, 87, 80, 'wood', 1); s.hl(73, 87, 86, 'iron', 4)
    s.art(75, 68, ['....h.h...', '..hohhy...', '.hohyaa...', '.hoyaaaa..', 'hohyaeaa..', '.hoyaaaaa.', '..oy.aaab.', '.hoya..bb.', '..oyaa....', '.hoyaaa...', '..oyaaaa..', '...yaaaa..'], {'a': ('cream', 1), 'b': ('cream', 3), 'e': ('dark', 6), 'h': ('red', 1), 'o': ('fire', 1), 'y': ('gold', 1)})
    s.b(68, 88, 73, 94, 'iron', 3); s.vl(68, 88, 94, 'iron', 2); s.vl(73, 88, 94, 'iron', 5); s.hl(69, 72, 88, 'glass', 2); s.hl(68, 73, 94, 'iron', 6)
    s.outline(); return s


def th_y():
    """The sailors' rest.  Four old men, four chimneys, four windows, four boxes of flowers, and one door, which is what they talk about.  The gallery is where they sit and disagree about the weather."""
    s = Board(7, 6, 211)
    s.wall(s.box(6, 34, 105, 90), 'ochre', 'plaster', 2, right=6); s.quoins(105, 40, 84, 1, 'stone', 1)
    s.hip(1, 110, 34, 24, 13, 13, 'umber', 'slate', ch=4, tw=7, top=1, low=1); s.eave(1, 110, 34, 'umber', 3, 4, tails=7, wx0=6, wx1=105)
    for x, m, p, h in ((13, 'brick', 1, 17), (37, 'rust', 2, 19), (64, 'brick', 1, 16), (89, 'moor', 1, 18)): s.stack(x, 1 if h > 16 else 3, 9, h, m, 'stone', pots=p, fall=5)
    m = s.poly((50, 20), (62, 20), (63, 32), (50, 32)); s.rows(m, s.X, s.Y - 20, 'terra', 3, kind='slate', ch=4, tw=6, seed=5, top=0, low=0)
    for x, c, sh, l in ((14, 'red', 'fir', True), (38, 'gold', 'navyp', True), (64, 'violet', 'wine', False), (88, 'cloth', 'red', True)): s.win(x, 42, 10, 11, 2, 2, 'white', lit=l, curtain='cloth'); s.shutters(x, 42, 10, 11, sh, sw=3, right='hung' if x == 64 else 'open'); s.flowers(x - 1, 12, 54, c, c)
    # the gallery
    s.sb(6, 60, 105, 86, 2); s.front(s.poly((1, 66), (5, 58), (106, 58), (110, 66)), 58, 'umber', 2, kind='shake', ch=4, tw=6, top=0, low=0, seed=3); s.hl(1, 110, 66, 'umber', 1); s.hl(1, 110, 67, 'oak', 6); s.hl(1, 110, 68, 'oak', 7); s.sb(6, 69, 105, 71, 1)
    for x, l in ((10, True), (56, True), (76, False), (92, True)): s.win(x, 71, 10, 13, 2, 2, 'white', lit=l, curtain='cloth' if l else None, sill='stone')
    s.foot(6, 105, 88, 95, 'stone', 2); s.b(3, 87, 108, 89, 'wood', 2); s.hl(3, 108, 87, 'wood', 1); s.hl(3, 108, 90, 'wood', 6)
    s.door(34, 71, 12, 18, 'navyp', arch=0, frame='white', step=None, light=4, t=2); s.steps(31, 48, 87, 95, 'stone', 3)
    for x in (3, 27, 50, 72, 90, 107): s.post(x, 69, 88, 'wood', 2, 2); s.dot('wood', 3, (x - 1, 69), (x + 2, 69), (x - 1, 70), (x + 2, 70))
    # the bench, two of them on it, and the third by himself
    def man(x, y, coat, cap): s.b(x, y + 4, x + 4, y + 9, coat, 3); s.vl(x + 4, y + 4, y + 9, coat, 5); s.b(x + 1, y + 1, x + 3, y + 3, 'rose', 1); s.dot('cloth', 1, (x + 1, y + 3), (x + 2, y + 3), (x + 3, y + 3)); s.hl(x, x + 4, y, cap, 3); s.hl(x + 1, x + 3, y - 1, cap, 2); s.b(x, y + 10, x + 4, y + 12, 'dark', 4)
    s.bench(74, 89, 82); man(75, 74, 'navyp', 'navyp'); man(83, 75, 'moor', 'red'); s.bench(8, 22, 82); man(16, 74, 'fir', 'dark'); s.dot('wood', 1, (15, 78)); s.dot('cloth', 2, (14, 76), (14, 75))
    s.outline(); return s


def th_z():
    """The house with a garden on top.  There wasn't room for one at the bottom.  Every pot, the lemon tree and all the earth went up four flights in a bucket, and the bees found it by themselves."""
    s = Board(3, 10, 223)
    s.wall(s.box(6, 34, 41, 159), 'sky', 'plaster', 2, right=5); s.quoins(6, 48, 152, -1, 'white', 1); s.quoins(41, 48, 152, 1, 'white', 1)
    # the terrace, seen from above: tiles, a wall round it, the hut you come out of
    s.b(3, 20, 44, 34, 'terra', 2)
    for y in range(20, 35):
        for x in range(3, 45):
            if (y - 20) % 4 == 3 or (x + (y // 4 % 2) * 2) % 5 == 0: s.dot('terra', 3, (x, y))
    s.b(24, 6, 40, 27, 'sky', 3); s.vl(24, 6, 27, 'sky', 1); s.b(37, 6, 40, 27, 'sky', 4); s.sb(41, 12, 44, 30, 2); s.door(28, 14, 8, 14, 'crimson', arch=0, frame=None, step=None, t=2)
    s.hip(20, 44, 10, 7, 3, 6, 'crimson', 'pan', ch=3, tw=4); s.hl(20, 44, 10, 'crimson', 1); s.hl(20, 44, 11, 'crimson', 6); s.sb(24, 12, 40, 13, 2)
    # the lemon tree and the hive
    m = s.disc(12, 13, 7.5, 8); s.fill(m, 'leaf', 3); s.shade(m & (s.X + s.Y > 28), 1); s.shade(m & ((s.X - 10) ** 2 + (s.Y - 9) ** 2 < 12), -1); s.shade(m & (hsh(s.X // 2, s.Y // 2, 3) < .25), 1); s.dot('gold', 1, (9, 10), (14, 9), (12, 14), (7, 15), (16, 15), (11, 18)); s.dot('gold', 3, (9, 11), (14, 10), (12, 15), (7, 16), (16, 16), (11, 19)); s.vl(12, 21, 25, 'wood', 4); s.b(9, 25, 15, 30, 'navyp', 2); s.hl(8, 16, 25, 'navyp', 0); s.vl(15, 26, 30, 'navyp', 4); s.hl(9, 15, 30, 'navyp', 6); s.sb(16, 27, 19, 31, 2)
    m = s.disc(21, 28, 3.4, 4.6); s.fill(m, 'gold', 2); s.shade(m & (s.Y % 2 == 0), 2); s.shade(m & (s.X > 22), 1); s.dot('dark', 6, (20, 30), (21, 30)); s.dot('gold', 0, (17, 21), (24, 23), (19, 19)); s.dot('dark', 5, (18, 21), (25, 23), (20, 19))
    # the parapet
    s.b(2, 33, 45, 35, 'white', 1); s.hl(2, 45, 33, 'white', 0); s.hl(2, 45, 36, 'white', 5); s.b(41, 33, 45, 35, 'white', 3); s.b(4, 37, 43, 40, 'sky', 1); s.hl(4, 43, 41, 'sky', 5); s.sb(6, 42, 41, 44, 2); s.sb(6, 45, 41, 45, 1)
    s.ivy(s.poly((30, 32), (44, 32), (43, 44), (41, 56), (39, 44), (34, 40), (31, 37)), 4, .74); s.dot('pink', 1, (34, 35), (40, 40), (42, 48), (37, 38)); s.dot('red', 1, (42, 37), (40, 45))
    # four floors
    for y, a, b in ((52, True, False), (78, False, True), (104, True, True)):
        for x, l in ((11, a), (27, b)): s.win(x, y, 9, 14, 2, 3, 'white', lit=l, curtain='wine' if l else 'cloth'); s.shutters(x, y, 9, 14, 'wine', sw=3)
        s.band(6, 41, y + 19, 'white', 1)
    s.flowers(10, 11, 93, 'red', 'pink'); s.flowers(26, 11, 119, 'gold', 'violet')
    # the rope and the bucket it all came up in
    s.b(1, 38, 5, 39, 'oak', 3); s.vl(3, 40, 138, 'gold', 4); s.b(1, 138, 6, 144, 'wood', 3); s.vl(1, 138, 144, 'wood', 1); s.vl(6, 138, 144, 'wood', 5); s.hl(1, 6, 140, 'iron', 3); s.hl(1, 6, 138, 'wood', 1); s.hl(1, 6, 144, 'wood', 7); s.dot('leaf', 2, (2, 137), (4, 136), (5, 137)); s.dot('leaf', 1, (3, 136))
    s.foot(6, 41, 153, 159, 'stone', 2)
    s.door(18, 132, 12, 25, 'crimson', arch=5, frame='white', step='stone', t=2); s.b(21, 136, 26, 138, 'lamp', 1); s.vl(24, 136, 138, 'crimson', 4); s.win(33, 135, 7, 11, 1, 2, 'white', lit=True)
    s.outline(); return s


def th_ab():
    """The alderman's.  He'd have had it wider if the street had let him.  Every beam-end has a face carved on it and every face is one of the council."""
    s = Board(5, 9, 227)
    s.wall(s.below(40, 30, 1.0, 5, 74, 78), 'moor', 'plaster', 0, right=5); s.shade(s.box(0, 0, 0, 0), 1)
    s.gable(40, 39, 30, 1.0, 28, 'terra', 'shake', 2, 4, 4, vm='oak', ch=5, tw=7, top=1, low=1)
    s.stack(58, 14, 12, 27, 'brick', 'stone', pots=3); s.stack(12, 28, 9, 19, 'moor', 'stone', pots=1)
    s.b(39, 25, 41, 34, 'oak', 2); s.vl(41, 25, 34, 'oak', 5); s.dot('brass', 1, (39, 24), (40, 23), (41, 24), (40, 24))
    # the point of the gable, all braces
    s.b(39, 34, 41, 52, 'oak', 3); s.vl(41, 34, 52, 'oak', 5); s.beam(22, 58, 50, 'oak', 3, 3); s.brace(29, 49, 37, 39, 'oak', 3); s.brace(51, 49, 43, 39, 'oak', 4)
    s.win(20, 56, 11, 14, 2, 2, 'oak', lit=False); s.win(50, 56, 11, 14, 2, 2, 'oak', lit=True)
    for x in (6, 72): s.post(x, 64, 78, 'oak', 3, 3)
    for x in (35, 44): s.post(x, 53, 78, 'oak', 2, 3)
    s.fill(s.disc(40.5, 62, 3.6), 'oak', 4); s.fill(s.disc(40.5, 62, 2.3), 'lamp', 2)
    s.brace(10, 76, 17, 60, 'oak', 3); s.brace(71, 76, 64, 60, 'oak', 4)
    s.jetty(3, 76, 77, 'oak', 9, 4, 4)
    s.wall(s.box(8, 81, 71, 108), 'moor', 'plaster', 0, right=5, seed=2); s.sb(8, 81, 71, 85, 2); s.sb(8, 86, 71, 86, 1); s.jetty(3, 76, 77, 'oak', 9, 4, 0)
    for x in (8, 26, 52, 69): s.post(x, 85, 108, 'oak', 3, 3)
    s.beam(8, 71, 104, 'oak', 2, 3); s.brace(12, 103, 18, 92, 'oak', 3); s.brace(25, 103, 19, 92, 'oak', 4); s.brace(55, 103, 61, 92, 'oak', 3); s.brace(68, 103, 62, 92, 'oak', 4)
    # the bay he looks down from
    s.sb(53, 86, 56, 110, 1); s.b(28, 84, 51, 108, 'oak', 3); s.vl(28, 84, 108, 'oak', 1); s.vl(51, 84, 108, 'oak', 6); s.win(29, 86, 22, 17, 5, 3, 'oak', lit=True, sill=None, curtain='red'); s.hip(26, 53, 85, 6, 3, 4, 'terra', 'slate', ch=3, tw=5); s.hl(26, 53, 85, 'terra', 1); s.hl(26, 53, 86, 'oak', 6); s.hl(27, 52, 104, 'oak', 1); s.hl(27, 52, 108, 'oak', 6)
    s.wall(s.box(11, 110, 68, 143), 'moor', 'stone', 2, right=5); s.jetty(6, 73, 107, 'oak', 9, 4, 4); s.fill(s.poly((30, 109), (50, 109), (45, 115), (35, 115)), 'oak', 3); s.shade(s.poly((41, 109), (50, 109), (45, 115), (41, 115)), 2)
    for x in range(9, 72, 9): s.dot('rose', 1, (x + 1, 111)); s.dot('dark', 6, (x + 1, 112))
    # the street
    s.foot(11, 68, 138, 143, 'moor', 2)
    s.door(33, 118, 14, 25, 'oak', arch=7, frame='stone', step='stone', knob=1, t=2); s.hl(34, 45, 129, 'iron', 3); s.hl(34, 45, 137, 'iron', 3); s.b(38, 122, 42, 124, 'lamp', 2)
    s.win(15, 119, 12, 12, 2, 2, 'oak', lit=True); s.b(14, 116, 27, 117, 'stone', 1); s.win(53, 119, 12, 12, 2, 2, 'oak', lit=False); s.b(52, 116, 65, 117, 'stone', 1); s.lampion(29, 118); s.lampion(48, 118)
    s.outline(); return s


def th_ad():
    """The astronomer's.  The dome turns, if you both push.  She sleeps in the day, so the shutters are shut and the knocker's been taken off.  What she's looking for isn't due for eleven years."""
    s = Board(4, 8, 229)
    # the lower part, on the left, under its own slates
    s.wall(s.box(4, 72, 34, 127), 'moor', 'stone', 2, right=0); s.sb(28, 72, 34, 127, 1)
    s.front(s.poly((0, 74), (4, 54), (34, 54), (34, 74)), 54, 'teal', 3, kind='scale', ch=4, tw=6, top=1, low=1); s.hl(4, 34, 53, 'teal', 0); s.ln(1, 73, 5, 54, 'teal', 1); s.eave(0, 34, 74, 'teal', 3, 3, wx0=4, wx1=30); s.stack(8, 39, 8, 21, 'rust', 'stone', pots=1)
    s.win(11, 85, 10, 13, 2, 2, 'white', dead=True); s.b(11, 85, 15, 97, 'fir', 3); s.b(16, 85, 20, 97, 'fir', 4); [s.hl(12, 19, y, 'fir', 5) for y in range(87, 97, 2)]; s.vl(15, 85, 97, 'fir', 6); s.hl(10, 21, 98, 'stone', 1); s.hl(10, 21, 99, 'stone', 4)
    # the tower
    s.drum(45, 15, 40, 125, 'stone', 'stone', 2, bend=2); s.vl(30, 42, 125, 'moor', 6)
    for y in (42, 74, 102): m = s.drum(45, 16, y, y + 1, 'stone', 'plaster', 1, bend=2); [s.sb(x, y + 3 + int(2 * np.sqrt(max(0, 1 - ((x - 44.5) / 16) ** 2))) - 1, x, y + 4 + int(2 * np.sqrt(max(0, 1 - ((x - 44.5) / 16) ** 2))) - 1, 1) for x in range(30, 60)]
    # the dome, open, and what's in it
    s.dome(45, 17, 40, 25, 'copper', 5, 3); s.b(28, 38, 61, 39, 'copper', 2); s.drum(45, 17.5, 38, 39, 'copper', 'plaster', 1, bend=3)
    m = s.poly((44, 15), (51, 15), (57, 39), (46, 41)); s.fill(m & s.on, 'dark', 6); s.ln(44, 15, 46, 41, 'copper', 0); s.ln(51, 15, 57, 39, 'copper', 5)
    for a, b, t in ((0, 1.6, 2), (1.6, 3.2, 0), (3.2, 4.8, 3), (4.8, 6, 5)): s.fill(s.poly((47 + a, 35 + a * .4), (57 + a, 9 + a * .4), (57 + b, 9 + b * .4), (47 + b, 35 + b * .4)), 'brass', t)
    for y in (15, 24): s.fill((s.m == MI['brass']) & (abs(s.Y - y - (s.X - 52) * .4) < 1.2) & s.box(44, 8, 63, 40), 'brass', 4)
    s.fill(s.poly((55, 11), (57, 6), (64, 9), (62, 14)), 'brass', 1); s.fill(s.poly((60, 13), (62, 8), (64, 9), (62, 14)), 'brass', 4); s.ln(57, 7, 63, 9, 'glass', 1); s.vl(44, 10, 15, 'copper', 2); s.dot('brass', 1, (44, 9))
    # lights only at the top
    s.win(37, 52, 7, 14, 1, 3, 'white', lit=True); s.win(48, 52, 7, 14, 1, 3, 'white', lit=True)
    s.win(42, 82, 8, 13, 1, 3, 'white', dead=True); s.b(42, 82, 45, 94, 'fir', 3); s.b(46, 82, 49, 94, 'fir', 4); [s.hl(43, 48, y, 'fir', 5) for y in range(84, 94, 2)]; s.vl(45, 82, 94, 'fir', 6)
    s.foot(4, 32, 122, 127, 'moor', 2); s.drum(45, 16, 119, 125, 'stone', 'plaster', 3, bend=2)
    s.door(18, 102, 12, 24, 'navyp', arch=5, frame='stone', step='stone', t=3)
    for x, y in ((21, 107), (25, 111), (22, 116), (27, 106)): s.dot('gold', 1, (x, y)); 
    s.art(20, 109, ['.aa', 'a..', 'a..', '.aa'], {'a': ('gold', 1)})
    s.b(8, 106, 15, 114, 'cloth', 1); s.vl(15, 106, 114, 'cloth', 4); s.hl(9, 13, 108, 'dark', 3); s.hl(9, 14, 110, 'dark', 3); s.hl(9, 12, 112, 'dark', 3)       # HUSH
    s.outline(); return s


def th_ae():
    """The dancing master's.  Ground floor for coats, first floor for waltzing.  Everybody in the street under forty met somebody up there, and a good few over it."""
    s = Board(5, 7, 233)
    s.wall(s.box(6, 40, 73, 111), 'lilac', 'plaster', 2, right=6); s.quoins(6, 48, 104, -1, 'white', 1); s.quoins(73, 48, 104, 1, 'white', 1)
    s.hip(1, 78, 38, 22, 20, 10, 'umber', 'slate', ch=4, tw=6, top=1, low=1); s.b(2, 38, 77, 40, 'white', 1); s.hl(2, 77, 38, 'white', 0); s.hl(2, 77, 41, 'white', 5); s.b(73, 38, 77, 40, 'white', 3); s.sb(6, 42, 73, 44, 2); s.sb(6, 45, 73, 45, 1)
    for x in range(8, 72, 6): s.dot('white', 4, (x, 40), (x + 1, 40))
    s.stack(8, 2, 10, 18, 'brick', 'stone', pots=2)
    s.dormer(40, 14, 12, 11, 'umber', wall='white', lit=False, back=8)
    # the long room: three tall windows, and who's in them
    for i, x in enumerate((14, 32, 50)):
        m = s.box(x, 58, x + 13, 80) | (s.disc(x + 7, 58, 7) & (s.Y < 58)); q = np.zeros_like(m); q[:-1] |= m[1:]; q[:, :-1] |= m[:, 1:]; q[:, 1:] |= m[:, :-1]; q |= m; s.fill(q, 'white', 1); s.fill(s.edge(q, 1, 0), 'white', 4); s.fill(m, 'lamp', 1); s.shade(s.edge(m, 0, -1) | s.edge(m, -1, 0), 2); s.shade(m & (s.Y < 60), 1); s.hl(x, x + 13, 58, 'white', 2); s.hl(x - 2, x + 15, 81, 'white', 0); s.hl(x - 2, x + 15, 82, 'white', 5); s.b(x + 5, 48, x + 8, 51, 'white', 0)
    pair = ['..aa...bb..', '..aa...bb..', '...a...b...', '..aaa.bbb..', '..aaaabbbb.', '.aaaaabbb.b', '.a.aa..bb.b', '...aa..bb..', '..aaaa.bb..', '..aaaa.bb..', '.aaaaa.bb..', '.aaaaa.bb..', '.aaaaa.bb..', 'aaaaaaa.b..', 'aaaaaaa.bb.', 'aaaaaaa.bb.']
    s.art(16, 65, pair, {'a': ('wine', 3), 'b': ('dark', 5)}); s.art(34, 65, pair, {'a': ('navyp', 3), 'b': ('dark', 5)}, True)
    s.b(56, 65, 57, 66, 'dark', 5); s.b(55, 67, 58, 74, 'dark', 5); s.vl(55, 75, 80, 'dark', 5); s.vl(58, 75, 80, 'dark', 5); s.b(58, 68, 60, 69, 'wood', 3); s.hl(56, 62, 67, 'wood', 4); s.ln(59, 72, 62, 65, 'dark', 4)          # and a fiddler
    for x in (31, 49): s.vl(x - 1, 60, 80, 'lilac', 3)
    s.band(6, 73, 85, 'white', 1)
    # shoes and coats
    s.win(12, 92, 13, 12, 3, 2, 'white', lit=True, curtain='wine'); s.shutters(12, 92, 13, 12, 'wine', sw=3); s.win(31, 92, 13, 12, 3, 2, 'white', lit=True, curtain='wine'); s.shutters(31, 92, 13, 12, 'wine', sw=3)
    s.foot(6, 73, 106, 111, 'stone', 2)
    s.b(49, 87, 63, 88, 'umber', 2); s.hl(49, 63, 87, 'umber', 1); s.hl(49, 63, 89, 'umber', 6); s.door(50, 90, 13, 19, 'wine', arch=0, frame='white', step='stone', light=4, t=2); s.vl(56, 94, 108, 'wine', 6)
    s.b(66, 88, 67, 89, 'iron', 4); s.b(65, 90, 71, 97, 'navyp', 3); s.hl(65, 71, 90, 'navyp', 1); s.hl(65, 71, 97, 'navyp', 6); s.art(66, 91, ['.aaa.', '.a.a.', 'aa.aa', 'aa.aa'], {'a': ('gold', 1)})
    s.outline(); return s


def th_af():
    """The fortune-teller's.  The roof was straight when she moved in.  She'll tell you she saw you coming, and with that window she probably did."""
    s = Board(3, 8, 239)
    s.wall(s.box(8, 62, 39, 127), 'mauve', 'stone', 2, right=5)
    # the hat
    for y in range(2, 63):
        u = (y - 2) / 60.0; w = 1.0 + 18 * u ** 1.25 + (5.5 * ((u - .8) / .2) ** 2 if u > .8 else 0); c = 24 + 9 * (1 - u) ** 2.2 * (1 if u < .5 else 1) - 2.2 * np.sin(np.pi * u) * (1 if u < .7 else 0.6)
        row = (s.Y == y) & (abs(s.X + .5 - c) <= w); z = (s.X + .5 - c) / w; s.fill(row, 'slate', 3); t = np.where(z < -.75, 2, np.where(z < -.2, 1, np.where(z < .25, 2, np.where(z < .7, 4, 5)))); k = y + (2.2 * np.sqrt(np.clip(1 - z * z, 0, 1)) * -1); a = (z * w * 1.0).astype(int) + 60
        s.rows(row, a, np.floor(k + 4), 'slate', t, kind='slate', ch=4, tw=5, top=0, low=0)
    s.shade(s.on & (s.Y > 26) & (s.Y < 29) & (s.m == MI['slate']), 1)                                     # the crease where it went over
    s.hl(2, 45, 62, 'slate', 1); s.hl(2, 45, 63, 'oak', 6); s.hl(3, 44, 64, 'oak', 7); s.sb(8, 65, 39, 68, 2); s.sb(8, 69, 39, 69, 1)
    s.dot('gold', 1, (33, 1), (32, 2), (34, 2), (33, 3), (33, 2)); s.dot('gold', 0, (33, 2))
    s.stack(9, 24, 8, 21, 'rust', 'stone', pots=1, fall=4)
    # the eye in the roof
    s.shade(s.poly((33, 46), (37, 50), (37, 57), (18, 57), (18, 53)), 2); m = s.disc(25, 51, 9, 7) & (s.Y < 53); s.fill(m, 'slate', 2); s.shade(m & (s.X > 28), 2); m = s.disc(25, 52, 7, 5) & (s.Y < 53); s.fill(m, 'lamp', 2); s.fill(s.disc(25, 50, 2), 'violet', 4); s.dot('violet', 0, (24, 49)); s.vl(21, 49, 52, 'oak', 4); s.vl(29, 49, 52, 'oak', 4); s.hl(16, 34, 53, 'white', 2); s.hl(16, 34, 54, 'white', 5)
    # her window: the cloth, the ball, the light in it
    s.win(13, 74, 22, 18, 3, 1, 'white', lit=True, curtain='violet'); s.b(15, 76, 32, 79, 'violet', 3); [s.dot('gold', 1, (x, 78)) for x in range(16, 32, 3)]; s.fill(s.disc(24, 87, 3.4), 'glass', 1); s.dot('glass', 0, (23, 86)); s.dot('violet', 1, (25, 88), (24, 88)); s.hl(21, 26, 91, 'brass', 3); s.b(15, 90, 20, 91, 'violet', 4); s.b(27, 90, 32, 91, 'violet', 4)
    s.foot(8, 39, 122, 127, 'stone', 2)
    s.door(18, 101, 12, 24, 'violet', arch=6, frame='stone', step='stone', t=4); s.art(21, 107, ['..a..', '.aaa.', 'aaaaa', '.aaa.', '..a..'], {'a': ('gold', 1)})
    s.b(33, 97, 34, 98, 'iron', 4); s.b(32, 99, 39, 108, 'navyp', 4); s.hl(32, 39, 99, 'navyp', 2); s.hl(32, 39, 108, 'navyp', 6); s.art(34, 101, ['.aa', 'aa.', 'a..', 'aa.', '.aa'], {'a': ('gold', 1)}); s.dot('gold', 0, (37, 104)); s.sb(33, 109, 40, 109, 1)
    s.lampion(11, 103); s.dot('violet', 1, (12, 105), (13, 105), (12, 106), (13, 106), (12, 104), (13, 104), (12, 107), (13, 107))
    s.outline(); return s


ALL = dict(th_t=th_t, th_u=th_u, th_v=th_v, th_w=th_w, th_y=th_y, th_z=th_z, th_ab=th_ab, th_ad=th_ad, th_ae=th_ae, th_af=th_af)
