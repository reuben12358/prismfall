"""more.py - fourteen houses that were never flat (Claude 2026-12-28).  The towns used some fronts four and seven times over, and once a house is somebody's you notice when he lives at both ends of the
street.  These stand in for the second and third of a kind (hand_houses.py, INSTEAD): each is the size of the one it relieves, with its door in the same place."""
from brush import *
from works import gates


def th_ag():
    """The letter-writer's.  She'll write it, and if you're no hand at reading she'll read you the answer.  People like to go up the outside, so as not to meet each other on the stairs."""
    s = Board(3, 8, 401)
    s.wall(s.box(6, 34, 42, 127), 'rose', 'plaster', 2, right=5); s.quoins(42, 44, 120, 1, 'cream', 1)
    s.hip(1, 46, 32, 20, 18, 9, 'plum', 'scale', ch=4, tw=6, top=1, low=1); s.b(2, 32, 45, 34, 'cream', 1); s.hl(2, 45, 32, 'cream', 0); s.hl(2, 45, 35, 'cream', 5); s.sb(6, 36, 42, 39, 2)
    s.stack(6, 0, 8, 15, 'brick', 'stone', pots=1) if 0 else s.stack(7, 4, 8, 12, 'brick', 'stone', pots=1); s.dormer(28, 13, 13, 12, 'plum', 'scale', wall='cream', lit=True, back=7)
    s.win(26, 44, 11, 15, 2, 3, 'white', lit=False, curtain='violet'); s.shutters(26, 44, 11, 15, 'navyp', sw=3); s.band(6, 42, 64, 'cream', 1)
    # the door upstairs, the landing, and the stair that winds up to it
    s.win(9, 46, 9, 12, 1, 2, 'white', lit=True)
    s.door(8, 70, 10, 21, 'navyp', arch=0, frame='cream', light=5, step=None, t=2)
    s.win(27, 70, 11, 15, 2, 3, 'white', lit=True, curtain='violet'); s.shutters(27, 70, 11, 15, 'navyp', sw=3); s.flowers(26, 13, 86, 'violet', 'white')
    s.b(3, 91, 22, 93, 'iron', 2); s.hl(3, 22, 91, 'iron', 1); s.hl(3, 22, 94, 'iron', 6); s.rail(3, 22, 83, 9, 'iron', 3, 3); s.sb(6, 95, 24, 98, 2)
    s.b(11, 95, 13, 125, 'iron', 3); s.vl(11, 95, 125, 'iron', 1); s.vl(13, 95, 125, 'iron', 5)
    # eleven treads round a pole: the ones in front are lit and lie over it, the ones behind are dark and don't
    for front in (False, True):
        for i, y in enumerate(range(96, 124, 3)):
            a = (i * 45 + 20) * np.pi / 180; f = np.sin(a) > 0; w = int(round(9 * np.cos(a)))
            if f != front: continue
            x0, x1 = sorted((12, 12 + w)); x0, x1 = (min(x0, 8), max(x1, 16)) if abs(w) < 5 else (x0, x1); s.b(x0, y, x1, y + 1, 'iron', 1 if f else 4); s.hl(x0, x1, y + 1, 'iron', 3 if f else 5); s.hl(x0, x1, y + 2, 'iron', 6)
            if f: s.vl(12 + w, y - 6, y - 1, 'iron', 2)
    s.foot(6, 42, 122, 127, 'stone', 2)
    s.door(34, 103, 11, 22, 'plum', arch=0, frame='cream', light=6, step='stone', t=2)
    s.board(24, 99, 8, 8, 'cloth', 1); s.ln(26, 104, 30, 101, 'navyp', 3); s.dot('dark', 5, (25, 105)); s.dot('navyp', 1, (31, 100))
    s.outline(); return s


def th_ah():
    """The bird-minder's.  He looks after them while people are away, and some people have been away for years.  The cages go out at eight and in at six and the whole street sets its kettle by the noise."""
    s = Board(3, 8, 409)
    # one long slope, down to the left
    m = s.poly((7, 42), (43, 20), (43, 127), (7, 127)); s.wall(m, 'gold', 'plaster', 2, right=5)
    F = s.poly((0, 42), (0, 20), (38, 0), (47, 0), (47, 22), (42, 24)); s.rows(F, s.Y + s.X // 2, 47 - s.X, 'blue', 2, kind='seam', ch=6, tw=5, top=1, low=1)
    F2 = s.poly((0, 42), (47, 17), (47, 22), (0, 47)); s.fill(F2, 'cream', 1); s.shade(s.edge(F2, 0, 1), 4); s.shade(F2 & (s.X > 40), 2); s.shade(m & (s.Y - (46 - (s.X - 7) * .56) < 5), 2); s.ln(0, 20, 38, 0, 'blue', 0)
    s.vl(47, 1, 21, 'blue', 6); s.b(44, 2, 46, 20, 'blue', 4)
    s.stack(27, 3, 8, 18, 'brick', 'stone', pots=1, fall=4)
    s.win(27, 38, 11, 17, 2, 3, 'white', lit=True, curtain='fir'); s.win(12, 52, 9, 12, 2, 2, 'white', lit=False); s.shutters(27, 38, 11, 17, 'teal', sw=3)
    s.band(7, 43, 69, 'cream', 1)
    s.win(11, 76, 10, 14, 2, 3, 'white', lit=True, curtain='fir'); s.win(28, 76, 10, 14, 2, 3, 'white', lit=False, curtain='fir'); s.shutters(11, 76, 10, 14, 'teal', sw=3); s.shutters(28, 76, 10, 14, 'teal', sw=3)
    # three cages and who's in them
    for x, y, c, b in ((3, 60, 'red', 'brass'), (20, 88, 'leaf', 'iron'), (12, 98, 'navyp', 'brass')):
        s.ln(x + 4, y - 5, x + 4, y, 'iron', 4); s.sb(x + 2, y + 2, x + 11, y + 13, 1); m = s.disc(x + 4.5, y + 5, 5, 5) | s.box(x, y + 5, x + 8, y + 11); s.shade(m, 1); s.fill(m & ((s.X - x) % 2 == 0), b, 2); s.fill(s.edge(m, -1, 0) | s.edge(m, 0, -1), b, 1); s.fill(s.edge(m, 1, 0), b, 5); s.hl(x, x + 8, y + 11, b, 1); s.hl(x, x + 8, y + 12, b, 5); s.hl(x, x + 8, y + 5, b, 3)
        s.b(x + 3, y + 7, x + 5, y + 9, c, 1); s.dot(c, 1, (x + 5, y + 6)); s.dot('gold', 1, (x + 6, y + 6)); s.dot(c, 4, (x + 2, y + 9))
    s.hl(1, 8, 54, 'iron', 3); s.hl(18, 26, 82, 'iron', 3); s.hl(10, 18, 92, 'iron', 3)
    s.foot(7, 43, 122, 127, 'stone', 2)
    s.door(35, 101, 10, 24, 'teal', arch=0, frame='cream', light=6, step='stone', t=3); s.b(9, 112, 26, 121, 'wood', 3); s.hl(9, 26, 112, 'wood', 1); s.hl(9, 26, 121, 'wood', 7); s.vl(26, 112, 121, 'wood', 6)
    for x in range(10, 26, 4): s.fill(s.disc(x + 1.5, 111, 2.2, 1.7), ('gold', 'leaf', 'cream', 'gold')[(x - 10) // 4], 2)
    s.outline(); return s


def th_ai():
    """The pump-man's.  There's four tons of water over his bed and he sleeps like a stone.  The wheel on the wall is painted red so nobody touches it, which is how he found out about small boys."""
    s = Board(4, 7, 419)
    s.wall(s.box(6, 52, 56, 111), 'rust', 'brick', 2, right=5); s.quoins(6, 58, 104, -1, 'stone', 1)
    # a flat lead roof, a parapet, and the tank on its legs
    s.b(4, 38, 58, 52, 'grey', 2); [s.vl(x, 38, 51, 'grey', 4) for x in range(10, 58, 9)]; s.hl(4, 58, 38, 'grey', 5); s.b(2, 49, 60, 53, 'stone', 1); s.hl(2, 60, 49, 'stone', 0); s.hl(2, 60, 53, 'stone', 5); s.b(56, 49, 60, 53, 'stone', 3); s.sb(6, 54, 56, 57, 2); s.sb(6, 58, 56, 58, 1)
    s.sb(18, 42, 52, 48, 2)
    for x in (13, 25, 37): s.b(x, 26, x + 1, 46, 'iron', 3); s.vl(x + 1, 26, 46, 'iron', 5)
    s.ln(14, 44, 25, 30, 'iron', 4); s.ln(26, 44, 37, 30, 'iron', 4); s.ln(14, 30, 25, 44, 'iron', 4); s.ln(26, 30, 37, 44, 'iron', 4)
    s.drum(26, 16, 9, 26, 'fir', 'plank', 2, bend=3); 
    for y in (12, 22): s.drum(26, 16.4, y, y, 'iron', 'plaster', 2, bend=3)
    s.fill(s.disc(26, 9, 17, 5), 'fir', 1); s.shade(s.disc(26, 9, 17, 5) & (s.X > 32), 2); s.fill(s.disc(26, 6, 9, 3), 'fir', 1); s.shade(s.disc(26, 6, 9, 3) & (s.X > 29), 2); s.b(25, 1, 27, 3, 'iron', 2); s.fill(s.edge(s.disc(26, 9, 17, 5), 0, 1), 'fir', 5)
    s.stack(48, 27, 8, 20, 'brick', 'stone', pots=1, on=1)
    # the pipes down the front
    s.b(42, 30, 44, 100, 'iron', 2); s.vl(42, 30, 100, 'iron', 1); s.vl(44, 30, 100, 'iron', 5); s.sb(45, 58, 46, 100, 1); s.b(40, 60, 46, 62, 'iron', 3); s.b(40, 84, 46, 86, 'iron', 3); s.hl(40, 46, 60, 'iron', 1); s.hl(40, 46, 84, 'iron', 1); s.b(42, 98, 56, 100, 'iron', 2); s.hl(42, 56, 98, 'iron', 1); s.hl(42, 56, 101, 'iron', 6)
    r = s.disc(43.5, 73, 6.5); q = r & ~s.disc(43.5, 73, 4.6) | r & ((abs(s.X - 43) < 1) | (abs(s.Y - 73) < 1)); s.shade(s.disc(45, 75, 6.5) & ~r, 2); s.fill(q, 'red', 1); s.shade(q & (s.X + s.Y > 118), 2); s.fill(s.disc(43.5, 73, 1.8), 'brass', 1)
    s.dot('glass', 0, (50, 103), (49, 105), (50, 107)); s.b(47, 104, 54, 110, 'iron', 3); s.hl(47, 54, 104, 'glass', 1); s.vl(54, 104, 110, 'iron', 5); s.hl(47, 54, 110, 'iron', 6)
    s.win(12, 62, 10, 13, 2, 2, 'white', lit=True, curtain='cloth'); s.win(27, 62, 10, 13, 2, 2, 'white', lit=True, curtain='cloth'); s.win(49, 62, 6, 13, 1, 2, 'white', lit=False)
    s.band(6, 40, 80, 'stone', 1); s.foot(6, 45, 106, 111, 'stone', 2)
    s.door(18, 87, 12, 23, 'navyp', arch=5, frame='stone', step='stone', t=3); s.b(21, 91, 26, 93, 'lamp', 1); s.vl(24, 91, 93, 'navyp', 5); s.lampion(34, 88)
    s.outline(); return s


def th_aj():
    """The cobbler's.  The boot was made for a giant at a fair, and it's a good boot.  Swallows have the toe.  He puts the finished ones on the sill to dry, and people who can't pay walk past quite
    slowly."""
    s = Board(3, 7, 421)
    s.wall(s.below(24, 28, .9, 6, 42, 111), 'cream', 'plaster', 2, right=5)
    s.gable(24, 23, 28, .9, 24, 'fir', 'slate', 1, 4, 3, vm='wood', ch=4, tw=5, top=1, low=1); s.stack(8, 17, 8, 19, 'brick', 'stone', pots=1)
    # a post either side of the door holds the upper half up
    s.beam(6, 42, 47, 'wood', 2, 3); s.brace(11, 46, 21, 36, 'wood', 3); s.brace(37, 46, 27, 36, 'wood', 4)
    s.win(9, 52, 12, 14, 2, 3, 'wood', lit=True, curtain='fir'); s.win(27, 52, 12, 14, 2, 3, 'wood', lit=False, curtain='fir')
    boot = ['aa...', 'ab...', 'ab...', 'abbb.', 'abbbb', 'ccccc']
    for x, y, c, f in ((8, 60, 'umber', 0), (14, 60, 'red', 0), (27, 60, 'dark', 0), (33, 60, 'umber', 0)): s.art(x, y, boot, {'a': (c, 1), 'b': (c, 3), 'c': ('dark', 6)}, bool(f))
    s.jetty(3, 45, 74, 'wood', 7, 3, 3)
    s.wall(s.box(8, 77, 40, 111), 'moor', 'rubble', 2, right=4); s.sb(8, 77, 40, 80, 2); s.jetty(3, 45, 74, 'wood', 7, 3, 0); s.foot(8, 40, 107, 111, 'moor', 2)
    s.door(18, 87, 12, 22, 'wood', arch=5, frame='stone', step='stone', t=2); s.b(21, 91, 26, 93, 'lamp', 1); s.vl(24, 91, 93, 'wood', 5)
    # the boot
    s.b(35, 78, 41, 79, 'iron', 3); s.vl(41, 78, 81, 'iron', 4); B = s.poly((34, 82), (43, 82), (43, 92), (46, 95), (46, 101), (33, 101), (34, 92)); s.sb(36, 84, 44, 104, 1); s.fill(B, 'umber', 2); s.shade(B & (s.X > 40), 1); s.shade(B & (s.X < 36), -1); s.fill(B & (s.Y < 85), 'gold', 2); s.b(33, 100, 46, 102, 'dark', 5); s.b(33, 100, 36, 104, 'dark', 4); s.fill(s.edge(B, 1, 0), 'umber', 6)
    for y in (87, 90, 93): s.hl(39, 42, y, 'cream', 1)
    s.win(9, 88, 7, 10, 1, 2, 'wood', lit=True)
    s.outline(); return s


def th_ak():
    """The gardener's.  He was asked what colour he wanted the roof.  It wants cutting in June, and he does it with a ladder and a pair of shears and a straw hat, and people bring chairs."""
    s = Board(3, 6, 431); P = bend((6, 1), (13, 6), (19, 15), (24, 28))
    s.wall(s.below(24, 32, P, 7, 41, 95), 'moor', 'rubble', 2, right=4)
    # turf: a round green back to it, longer at the edge
    d = np.where(s.X < 24, 23 - s.X, s.X - 24); y = 30 + np.floor(P(d)); inn = d < 24; m = inn & (s.Y < y + 3) & (s.Y >= y - 24); t = np.where(s.X < 12, 2, np.where(s.X < 25, 1, np.where(s.X < 35, 3, 4))); v = hsh(s.X // 2, s.Y // 2, 5); w = hsh(s.X, s.Y, 6); s.fill(m, 'leaf', np.clip(t + np.where(v < .16, -1, np.where(v > .8, 1, 0)) + (w > .9), 0, 6))
    for x in range(0, 48):
        k = int(30 + P(abs(x + .5 - 24) - .5)) if abs(x + .5 - 24) < 24 else None
        if k is not None: h = 3 + int(hsh(x, 3, 9) * 3); s.vl(x, k, k + h, 'leaf', 3 if x < 24 else 4); s.dot('leaf', 5, (x, k + h)); s.sb(x, k + h + 1, x, k + h + 3, 2)
    for x, yy, c in ((13, 20, 'red'), (18, 14, 'cloth'), (10, 28, 'gold'), (30, 12, 'red'), (35, 22, 'cloth'), (21, 21, 'gold'), (40, 33, 'red'), (5, 36, 'cloth'), (27, 24, 'pink'), (37, 14, 'gold')): s.dot(c, 1, (x, yy), (x + 1, yy)); s.dot(c, 3, (x, yy + 1)); s.vl(x + 1, yy + 1, yy + 2, 'leaf', 5)
    s.stack(29, 3, 8, 18, 'moor', 'stone', pots=1, fall=4)
    # a round window over a round-topped door
    s.fill(s.disc(24, 46, 6.4), 'wood', 3); s.fill(s.disc(24, 46, 5), 'lamp', 1); s.vl(23, 41, 50, 'wood', 3); s.vl(24, 41, 50, 'wood', 4); s.hl(19, 28, 45, 'wood', 3); s.shade(s.disc(24, 46, 5) & (s.Y < 43), 1)
    s.foot(7, 41, 90, 95, 'moor', 2)
    s.door(17, 67, 14, 26, 'fir', arch=7, frame='wood', step='stone', t=1); s.fill(s.disc(24, 76, 2.4), 'lamp', 1); s.dot('fir', 5, (23, 75), (24, 75), (23, 76), (24, 76))
    # what he's got on the go
    s.b(1, 86, 14, 92, 'terra', 3); s.hl(1, 14, 86, 'terra', 1); s.hl(1, 14, 92, 'terra', 6); s.vl(14, 86, 92, 'terra', 5)
    for x, h, c in ((2, 9, 'gold'), (6, 12, 'gold'), (10, 8, 'gold')): s.vl(x + 1, 86 - h, 85, 'leaf', 3); s.fill(s.disc(x + 1.5, 85 - h, 2.6), c, 1); s.dot('umber', 4, (x + 1, 84 - h), (x + 1, 85 - h)); s.dot('leaf', 2, (x, 82), (x + 2, 80))
    s.pot(34, 81, 'red'); s.pot(40, 83, 'violet') if 0 else None; s.ln(44, 64, 40, 90, 'wood', 2); s.ln(45, 64, 41, 90, 'wood', 4); s.hl(38, 43, 91, 'iron', 2); [s.dot('iron', 4, (x, 92), (x, 93)) for x in (38, 40, 42)]
    s.outline(); return s


def th_al():
    """The Belle View.  It had one, once.  Every window has its own blind and the manager has them all down to the same inch by nine; the lady in the middle of the second floor puts hers up at five past."""
    s = Board(6, 9, 433); x0, x1 = 6, 89
    s.wall(s.box(x0, 48, x1, 139), 'cream', 'plaster', 1, right=6); s.quoins(x0, 54, 134, -1, 'white', 1); s.quoins(x1, 54, 134, 1, 'white', 1)
    a, b, top, back = s.hip(2, 93, 42, 30, 22, 10, 'crimson', 'scale', ch=4, tw=6, flat=('crimson', 1)); s.hl(a, b, top, 'gold', 1); s.hl(a, b, top + 1, 'crimson', 5)
    s.stack(14, 4, 10, 17, 'brick', 'stone', pots=2); s.stack(74, 4, 10, 17, 'brick', 'stone', pots=2)
    s.b(3, 42, 92, 44, 'white', 1); s.hl(3, 92, 42, 'white', 0); s.hl(3, 92, 45, 'white', 5); s.b(4, 46, 91, 47, 'white', 2); s.hl(4, 91, 48, 'white', 5); s.b(87, 42, 92, 47, 'white', 3); s.sb(x0, 49, x1, 52, 2); [s.b(x, 45, x + 1, 47, 'white', 4) for x in range(8, 90, 5)]
    # the middle comes out in a bow, all the way up, and goes through the roof
    s.shade(s.poly((66, 26), (74, 34), (74, 42), (66, 42)), 2); s.sb(66, 48, 71, 139, 1)
    M = s.box(30, 26, 65, 139); s.wall(M, 'cream', 'plaster', 1, right=0, seed=2); s.shade(M & (s.X < 34), 1); s.shade(M & (s.X > 34) & (s.X < 40), -1); s.shade(M & (s.X > 57), 1); s.shade(M & (s.X > 62), 1)
    for y in (26, 50, 76, 102): s.b(28, y, 67, y + 2, 'white', 1); s.hl(28, 67, y, 'white', 0); s.hl(28, 67, y + 3, 'white', 5); s.b(61, y, 67, y + 2, 'white', 3); s.sb(30, y + 4, 65, y + 5, 1)
    s.fill(s.poly((32, 26), (36, 16), (59, 16), (63, 26)), 'white', 1); s.shade(s.poly((52, 16), (59, 16), (63, 26), (54, 26)), 2); s.hl(36, 59, 15, 'gold', 1); s.b(36, 19, 58, 24, 'navyp', 3); [s.dot('gold', 1, (x, 21), (x, 22)) for x in (38, 41, 43, 46, 49, 51, 54, 56)]
    s.vl(47, 1, 15, 'white', 2); s.vl(48, 1, 15, 'white', 5); s.fill(s.poly((49, 1), (62, 3), (58, 6), (62, 9), (49, 9)), 'cloth', 0); s.fill(s.poly((49, 3), (62, 5), (59, 6), (61, 7), (49, 7)), 'navyp', 2); s.shade(s.poly((55, 1), (62, 3), (58, 6), (62, 9), (55, 9)), 1)
    # blinds, blinds, blinds
    def blind(x, y, w, up=False):
        s.win(x, y, w, 15, 3 if w > 12 else 2, 3, 'white', lit=(x * 7 + y) % 5 < 2, curtain='cloth', sill='white')
        if up: return
        for i in range(-1, w + 1): c = 'gold' if ((i + 1) // 3) % 2 == 0 else 'cloth'; s.vl(x + i, y - 1, y + 4, c, 2); s.vl(x + i, y + 3, y + 4, c, 1); s.dot(c, 4, (x + i, y + 5))
        s.hl(x - 1, x + w, y - 1, 'white', 4); s.sb(x + 1, y + 6, x + w, y + 7, 1)
    for y in (57, 83): blind(14, y, 10); blind(74, y, 10)
    for y in (33, 57, 83): blind(37, y, 9, y == 57); blind(50, y, 9)
    s.band(x0, 28, 78, 'white', 1); s.band(68, x1, 78, 'white', 1); s.band(x0, 28, 103, 'white', 1); s.band(68, x1, 103, 'white', 1)
    # the way in: glass on iron, and a carpet
    s.foot(x0, x1, 134, 143, 'stone', 1); s.win(12, 111, 14, 18, 3, 3, 'white', lit=True, curtain='crimson'); s.win(72, 111, 14, 18, 3, 3, 'white', lit=True, curtain='crimson'); s.flowers(11, 16, 129, 'red', 'white'); s.flowers(71, 16, 129, 'red', 'white'); s.win(52, 111, 11, 18, 2, 3, 'white', lit=True, curtain='crimson')
    s.door(33, 112, 14, 28, 'crimson', arch=0, frame='white', light=9, step=None, t=2); s.vl(40, 113, 139, 'crimson', 6); s.dot('brass', 1, (38, 128), (42, 128))
    m = s.poly((26, 110), (29, 104), (51, 104), (54, 110)); s.fill(m, 'glass', 2); [s.fill(m & (s.X == x), 'iron', 3) for x in range(29, 54, 4)]; s.hl(26, 53, 110, 'iron', 2); s.hl(26, 53, 111, 'iron', 5); s.sb(29, 112, 53, 113, 2); [s.dot('lamp', 0, (x, 112)) for x in range(28, 54, 4)]
    s.b(33, 140, 47, 143, 'crimson', 2); s.vl(33, 140, 143, 'gold', 1); s.vl(47, 140, 143, 'gold', 3); s.b(28, 136, 32, 139, 'stone', 0); s.b(48, 136, 52, 139, 'stone', 1); s.pot(26, 129, 'red', 'white'); s.pot(49, 129, 'red', 'white')
    s.outline(); return s


def th_am():
    """The Pension Onion.  It isn't called that on the brass plate.  The dome was copper all over until a guest who couldn't pay took a ladder to it; that's him, still, on the fourth floor, working it
    off."""
    s = Board(4, 10, 439)
    s.wall(s.box(6, 54, 57, 159), 'sage', 'plaster', 2, right=5); s.quoins(6, 62, 152, -1, 'white', 1); s.quoins(57, 62, 152, 1, 'white', 1)
    s.hip(2, 61, 50, 24, 14, 10, 'umber', 'slate', ch=4, tw=6, top=1, low=1); s.b(3, 50, 60, 52, 'white', 1); s.hl(3, 60, 50, 'white', 0); s.hl(3, 60, 53, 'white', 5); s.sb(6, 54, 57, 57, 2)
    s.stack(48, 20, 9, 20, 'brick', 'stone', pots=2)
    # the bow, all the way up, and what's on it
    s.sb(39, 54, 45, 159, 1); s.drum(25, 14, 40, 118, 'sage', 'plaster', 1, bend=2)
    for y in (40, 64, 90, 116): s.drum(25, 15, y, y + 2, 'white', 'plaster', 1, bend=2); s.shade((s.m == MI['sage']) & s.box(11, y + 5, 38, y + 6), 1)
    for y in (46, 71, 97):
        for x, w in ((14, 6), (21, 9), (31, 6)): s.win(x, y, w, 15, 1 if w < 9 else 2, 3, 'white', lit=(x + y) % 3 != 0, sill=None, curtain='wine' if w > 6 else None); s.hl(x, x + w - 1, y + 15, 'white', 1)
    for k, r_ in enumerate((13, 10, 6)): s.drum(25, r_, 120 + k * 3, 121 + k * 3, 'white', 'plaster', 2 + k % 2, bend=1)
    # the dome: it swells, then it draws in to a point
    for y in range(5, 41):
        u = (y - 5) / 35.0; w = 1 + 2.2 * u if u < .22 else 1.5 + 15 * np.sin(min(1, (u - .22) / .52) * np.pi / 2) ** .9 if u < .74 else 16.5 - 4.5 * ((u - .74) / .26) ** 1.4; row = (s.Y == y) & (abs(s.X + .5 - 25) <= w); z = (s.X + .5 - 25) / w; s.fill(row, 'copper', 2); s.fill(row & (z < -.2) & (z > -.75), 'copper', 1); s.fill(row & (z > .25), 'copper', 3); s.fill(row & (z > .65), 'copper', 4)
        s.shade(row & (np.floor((np.arcsin(np.clip(z, -1, 1)) / np.pi + .5) * 9) != np.floor((np.arcsin(np.clip((s.X - .5 - 25) / w, -1, 1)) / np.pi + .5) * 9)), 1)
    m = s.poly((26, 20), (34, 18), (37, 27), (28, 30)); s.fill(m & (s.m == MI['copper']), 'wood', 2); s.fill(m & (s.m == MI['wood']) & (s.X % 4 == 0), 'wood', 5)       # where he had the metal off, it's boards
    s.vl(24, 0, 6, 'gold', 1); s.vl(25, 0, 6, 'gold', 3); s.fill(s.disc(25, 3, 2.2), 'gold', 1); s.dot('gold', 4, (26, 4), (25, 5))
    for y, l in ((62, False), (88, True), (112, False)): s.win(45, y, 9, 14, 2, 3, 'white', lit=l, curtain='cloth'); s.shutters(45, y, 9, 14, 'wine', sw=2)
    s.foot(6, 57, 152, 159, 'stone', 2)
    s.door(33, 132, 13, 24, 'wine', arch=6, frame='white', step=None, t=2); s.b(36, 136, 42, 138, 'lamp', 1); s.vl(39, 136, 138, 'wine', 4); s.b(30, 155, 49, 156, 'stone', 1); s.hl(30, 49, 157, 'stone', 5); s.b(28, 158, 51, 158, 'stone', 1); s.hl(28, 51, 159, 'stone', 5)
    s.win(12, 133, 14, 15, 3, 2, 'white', lit=True, curtain='wine'); s.b(49, 138, 54, 143, 'brass', 2); s.hl(49, 54, 138, 'brass', 0); s.hl(49, 54, 143, 'brass', 5); s.hl(50, 53, 140, 'dark', 4)
    s.outline(); return s


def th_an():
    """The dairy.  Thatch keeps it cold in summer, and the milk's from the Miltank in the next field, who walks up on her own if anyone's late.  The two eyes in the roof belong to two sisters who miss
    nothing."""
    s = Board(7, 6, 443)
    s.wall(s.box(7, 46, 104, 95), 'white', 'plaster', 1, right=6)
    # thatch, thick, cut in scallops along the ridge, coming down over the ends
    F = s.poly((0, 48), (2, 34), (14, 10), (98, 10), (110, 34), (111, 48)); X, Y = s.X, s.Y; v = hsh(X, (Y + X // 3 % 2 * 2) // 5, 2); w = hsh(X // 2, Y // 9, 3); t = np.where(Y < 18, 2, np.where(Y < 38, 3, 4)); s.fill(F, 'gold', np.clip(t + np.where(v < .28, -1, np.where(v > .8, 1, 0)) + (w > .86), 0, 6)); s.shade(F & (X < 14 - (Y - 10) * .5 + 4), -1); s.shade(F & (X > 98 + (Y - 10) * .5 - 4), 1)
    for x in range(10, 102):
        h = 4 + int(round(3 * abs(np.sin((x - 10) * np.pi / 11)))); s.b(x, 7, x, 9 + h, 'gold', 2); s.dot('gold', 1, (x, 7)); s.dot('gold', 5, (x, 10 + h)); s.dot('umber', 3, (x, 11)) if x % 4 < 2 else None
    # each eye: the thatch lifts over it
    for cx, l in ((34, True), (80, True)):
        m = s.disc(cx, 38, 14, 13) & (Y < 40) & F; s.fill(m, 'gold', np.clip(2 + np.where(v < .28, -1, np.where(v > .8, 1, 0)) + (X > cx + 5), 0, 6)); s.fill(s.edge(m, 0, -1), 'gold', 5); k = s.disc(cx, 40, 9, 9) & (Y < 41); s.fill(k, 'gold', 6); s.win(cx - 6, 33, 13, 10, 3, 2, 'white', lit=l, curtain='cloth'); s.b(cx - 7, 43, cx + 7, 48, 'white', 2)
    for x in range(0, 112):
        if F[47, x] or F[46, x]: s.vl(x, 47, 49 + (hsh(x, 1) < .4), 'gold', 3 if x % 3 else 5); s.dot('gold', 6, (x, 50 + (hsh(x, 1) < .4)))
    s.sb(7, 51, 104, 55, 2); s.sb(7, 56, 104, 56, 1)
    s.stack(55, 1, 11, 17, 'brick', 'stone', pots=1)
    for x, l in ((13, True), (52, True), (84, False)): s.win(x, 62, 14, 13, 3, 2, 'white', lit=l, curtain='pink'); s.shutters(x, 62, 14, 13, 'navyp', sw=4); s.flowers(x - 1, 16, 76, 'pink', 'white')
    s.b(7, 87, 104, 95, 'dark', 3); s.hl(7, 104, 87, 'dark', 1); s.hl(7, 104, 95, 'dark', 6); s.shade(s.box(99, 87, 104, 95), 1)
    # the door in two halves, the top one open; the churns
    s.door(34, 66, 12, 27, 'navyp', arch=0, frame='white', step='stone', knob=0, t=3); s.b(35, 67, 44, 78, 'dark', 6); s.hl(34, 45, 79, 'navyp', 1); s.dot('brass', 1, (43, 82)); s.b(46, 66, 50, 78, 'navyp', 2); s.vl(50, 66, 78, 'navyp', 5); s.b(37, 74, 42, 78, 'cream', 2)
    for x, y in ((71, 81), (78, 83), (24, 82)): s.b(x, y + 3, x + 6, y + 11, 'grey', 2); s.vl(x + 1, y + 3, y + 11, 'grey', 0); s.b(x + 5, y + 3, x + 6, y + 11, 'grey', 4); s.b(x + 1, y, x + 5, y + 2, 'grey', 1); s.hl(x + 1, x + 5, y + 2, 'grey', 4); s.hl(x, x + 6, y + 6, 'grey', 4); s.hl(x, x + 6, y + 11, 'grey', 6)
    s.outline(); return s


def th_ao():
    """The mapmaker's.  When he ran out of paper he did the front of the house.  It's accurate, he says, apart from the sea monster, and he'd put money on the sea monster."""
    s = Board(5, 7, 449)
    s.wall(s.box(6, 34, 73, 111), 'cream', 'plaster', 1, right=5)
    F = s.poly((1, 36), (5, 12), (75, 12), (79, 36)); s.front(F, 12, 'blue', 3, kind='slate', ch=4, tw=6, top=1, low=1); s.ln(1, 35, 5, 12, 'blue', 0); s.ln(78, 35, 74, 12, 'blue', 5); s.ridge(5, 74, 9, 'blue', 1, 3, 6); s.eave(1, 79, 36, 'blue', 3, 4, tails=7, wx0=6, wx1=73)
    s.stack(60, 1, 9, 18, 'brick', 'stone', pots=1)
    # a brass globe where the other chimney was
    s.shade(s.poly((27, 14), (33, 20), (33, 27), (18, 27)), 2); s.b(20, 19, 25, 24, 'brass', 3); s.b(17, 23, 28, 24, 'brass', 2); m = s.disc(23, 11, 8.6); s.fill(m, 'navyp', 2); s.fill(m & (hsh(s.X // 4, s.Y // 3, 8) < .36), 'leaf', 2); s.shade(m & (s.X + s.Y > 38), 1); s.shade(m & (s.X + s.Y > 43), 1); s.shade(m & (s.X + s.Y < 28), -1); r = s.disc(23, 11, 10) & ~s.disc(23, 11, 9); s.fill(r & (s.X > 20), 'brass', 1); s.dot('brass', 0, (22, 1), (23, 1))
    # the chart
    s.b(10, 46, 69, 82, 'wood', 4); s.b(11, 47, 68, 81, 'glass', 2); K = s.box(11, 47, 68, 81); g = lambda *p: s.poly(*p) & K
    land = g((11, 47), (30, 47), (27, 53), (31, 58), (24, 64), (20, 62), (17, 70), (11, 72)) | g((46, 47), (68, 47), (68, 62), (61, 60), (57, 54), (50, 53)) | g((36, 70), (46, 67), (52, 73), (47, 81), (34, 81)) | (s.disc(38, 57, 3.6, 2.4) & K); s.fill(land, 'cream', 1); s.fill(s.edge(land, 0, 1) | s.edge(land, 1, 0), 'umber', 3); s.fill(s.edge(land, 0, -1) | s.edge(land, -1, 0), 'umber', 2)
    for x, y in ((15, 51), (22, 54), (53, 50), (60, 52), (42, 73)): s.dot('umber', 3, (x, y), (x + 1, y - 1), (x + 2, y), (x + 1, y)); 
    for x, y in ((14, 60), (63, 56), (40, 77)): s.dot('red', 2, (x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))
    for i in range(0, 34, 3): s.dot('red', 3, (22 + i, 66 - int(6 * np.sin(i / 11.0))))
    for i, (x, h) in enumerate(((56, 5), (60, 7), (64, 5))): m = s.disc(x + 1, 74, 2.6, h) & ~s.disc(x + 1, 75, 1, h - 2) & (s.Y < 75) & K; s.fill(m, 'navyp', 2); s.fill(s.edge(m, 0, -1), 'navyp', 0)
    s.b(52, 66, 55, 70, 'navyp', 2); s.dot('red', 1, (52, 68)); s.dot('gold', 1, (54, 65), (55, 64), (53, 65)); s.vl(55, 69, 74, 'navyp', 3); s.hl(52, 67, 75, 'cloth', 0); s.art(13, 75, ['..a..', '..a..', 'aabcc', '..c..', '..c..'], {'a': ('red', 2), 'b': ('gold', 1), 'c': ('umber', 3)})
    s.b(10, 46, 69, 46, 'wood', 1); s.hl(10, 69, 82, 'wood', 6); s.sb(12, 83, 70, 84, 1)
    s.win(30, 48, 0, 0) if 0 else None
    # the shop
    s.foot(6, 73, 106, 111, 'stone', 2); s.win(11, 89, 32, 14, 6, 2, 'navyp', lit=True, sill='stone'); s.b(16, 95, 24, 101, 'cream', 1); s.dot('red', 2, (18, 97), (21, 99)); s.vl(20, 95, 101, 'cream', 3); s.fill(s.disc(33, 98, 3), 'brass', 2)
    s.door(50, 86, 12, 23, 'navyp', arch=0, frame='stone', light=5, step='stone', t=2); s.lampion(45, 88); s.b(64, 95, 71, 105, 'wood', 4); s.hl(64, 71, 95, 'wood', 2); [s.b(x, 90 + (x % 3), x + 1, 95, 'cream', 1 + x % 2) for x in (64, 67, 70)]
    s.outline(); return s


def th_ap():
    """The basket-maker's.  You can't see the front of the house for what's hanging on it.  When she sells one she has to think where the nail was.  The willow stands in the shade till it's wanted."""
    s = Board(5, 6, 457)
    s.wall(s.below(38, 22, .78, 9, 68, 95), 'sage', 'plaster', 2, right=5); 
    s.gable(38, 37, 22, .78, 18, 'umber', 'shake', 1, 4, 3, vm='wood', ch=5, tw=7, top=1, low=1); s.stack(52, 1, 10, 22, 'brick', 'stone', pots=2)
    s.win(32, 33, 13, 12, 3, 2, 'white', lit=True, curtain='gold')
    # the porch: a second roof across the whole front, on poles
    s.sb(9, 54, 68, 90, 1); s.front(s.poly((2, 56), (7, 47), (70, 47), (75, 56)), 47, 'umber', 2, kind='shake', ch=4, tw=6, top=0, low=0, seed=3); s.hl(2, 74, 56, 'umber', 1); s.hl(2, 74, 57, 'oak', 6); s.hl(2, 74, 58, 'oak', 7); s.sb(9, 59, 68, 62, 1)
    s.foot(9, 68, 90, 95, 'stone', 2)
    s.win(13, 65, 13, 13, 3, 2, 'white', lit=True, curtain='gold'); s.win(53, 65, 12, 13, 2, 2, 'white', lit=True, curtain='gold'); s.door(34, 67, 12, 26, 'wood', arch=0, frame='white', light=6, step='stone', t=2)
    for x in (5, 28, 50, 70): s.post(x, 58, 93, 'wood', 2, 2)
    # and the baskets
    def basket(x, y, w, h, c='gold', t=2, handle=True):
        m = s.box(x, y, x + w - 1, y + h - 1) & ~(s.box(x, y + h - 1, x, y + h - 1) | s.box(x + w - 1, y + h - 1, x + w - 1, y + h - 1)); s.fill(m, c, np.where((s.X + s.Y) % 2 == 0, t, t + 1)); s.shade(m & (s.X > x + w - 3), 1); s.hl(x, x + w - 1, y, c, t - 1); s.hl(x + 1, x + w - 2, y + h - 1, c, 6)
        if handle: r = s.disc(x + w / 2, y, w / 2 - .5, 4.5) & ~s.disc(x + w / 2, y, w / 2 - 1.6, 3.2) & (s.Y < y); s.fill(r, c, t + 1)
    for x, y, w, h, c, t in ((8, 62, 6, 5, 'gold', 2), (20, 61, 8, 6, 'umber', 1), (54, 61, 7, 5, 'gold', 3), (64, 62, 6, 6, 'umber', 2)): s.vl(x + w // 2, 58, y - 5, 'wood', 5); basket(x, y, w, h, c, t)
    for x, y, w, h, c, t in ((8, 84, 10, 8, 'gold', 3), (17, 86, 9, 7, 'umber', 2), (12, 77, 9, 7, 'gold', 2), (54, 85, 11, 8, 'umber', 1), (52, 79, 8, 6, 'gold', 2)): basket(x, y, w, h, c, t, False)
    s.dot('red', 1, (10, 83), (12, 83), (14, 83)); s.dot('leaf', 2, (11, 83), (13, 83))
    for i, x in enumerate(range(68, 77)): s.ln(x, 60 + (i * 5 % 7), 69 + i // 2, 93, 'moss' if i % 2 else 'wood', 2 + i % 3)
    s.hl(68, 74, 80, 'gold', 4)
    s.outline(); return s


def wh_g():
    """The net lofts.  Three brothers, three gables, one roof bill.  It's tarred every other year and it's never quite dry; dogs come away from it looking different.  The hoist is the middle one's, and
    he charges the other two."""
    s = Board(7, 9, 461)
    s.wall(s.box(6, 60, 105, 143), 'soot', 'board', 3, right=6)
    # three gables in a row
    for cx, ya, seed in ((88, 38, 3), (22, 38, 2), (55, 32, 1)):
        h = 19 if cx != 55 else 21; s.wall(s.below(cx, ya, 1.0, cx - h + 2, cx + h - 2, 84), 'soot', 'board', 3 if cx != 55 else 2, right=3, seed=seed); s.gable(cx, h, ya, 1.0, 24, 'blue', 'slate', 2, 4, 3, vm='white', ch=4, tw=6, top=1, low=1)
    for cx in (22, 88): s.win(cx - 5, 50, 11, 12, 2, 2, 'white', lit=cx < 50, sill='white')
    s.stack(98, 12, 9, 25, 'brick', 'stone', pots=1) if 0 else None
    s.sb(76, 56, 79, 100, 1)
    # the hoist and its two doors, white round the edges so you can find them in the dark
    s.b(53, 34, 57, 41, 'oak', 1); s.vl(57, 34, 41, 'oak', 5); s.dot('iron', 2, (55, 42), (55, 43))
    for y, op in ((48, True), (76, False)):
        s.b(45, y, 65, y + 20, 'white', 2); s.vl(65, y, y + 20, 'white', 4); s.b(47, y + 2, 63, y + 20, 'dark', 6)
        if op: s.b(48, y + 9, 62, y + 20, 'lamp', 4); s.wall(s.box(42, y + 2, 46, y + 20), 'red', 'plank', 2, right=0); s.wall(s.box(64, y + 2, 68, y + 20), 'red', 'plank', 3, right=0)
        else: s.wall(s.box(47, y + 2, 63, y + 20), 'red', 'plank', 2, right=2); s.vl(55, y + 2, y + 20, 'red', 6); s.hl(47, 63, y + 7, 'iron', 2); s.hl(47, 63, y + 16, 'iron', 2)
        s.b(43, y + 21, 67, y + 22, 'white', 1); s.hl(43, 67, y + 23, 'white', 5); s.sb(44, y + 24, 68, y + 25, 1)
    [s.dot('gold', 1 if y % 3 else 4, (55, y)) for y in range(44, 86)]
    m = s.disc(55.5, 92, 9, 8); s.shade(s.disc(58, 95, 9, 8) & ~m, 1); s.fill(m & (s.Y < 97), 'grey', 1); 
    for x, y, c in ((50, 90, 'slate'), (56, 88, 'slate'), (53, 94, 'slate'), (59, 93, 'pink'), (48, 95, 'slate'), (61, 89, 'slate')): s.art(x - 1, y, ['.aa.b', 'aaaab', '.cc.b'], {'a': (c, 1), 'b': (c, 2), 'c': (c, 3)})
    n = m & (((s.X + s.Y) % 4 == 0) | ((s.X - s.Y) % 4 == 0)); s.fill(n, 'moor', 2); s.fill(s.edge(m, 0, 1) | s.edge(m, 1, 0), 'moor', 5); s.ln(47, 88, 55, 84, 'gold', 3); s.ln(64, 88, 55, 84, 'gold', 3)          # and in it, this morning
    # net hung down the left, floats on it; windows on the right
    N = s.poly((9, 72), (38, 72), (38, 104), (30, 110), (18, 106), (9, 112)); s.shade(N, 1); k = N & (((s.X + s.Y) % 6 == 0) | ((s.X - s.Y) % 6 == 0)); s.fill(k, 'cream', 4); s.b(8, 70, 39, 71, 'white', 2); s.hl(8, 39, 72, 'white', 5)
    for x, y, c in ((10, 111, 'red'), (15, 108, 'gold'), (21, 106, 'red'), (27, 108, 'gold'), (33, 107, 'red'), (37, 104, 'gold')): s.fill(s.disc(x + 1, y + 1, 2.1), c, 1); s.dot(c, 4, (x + 1, y + 2), (x + 2, y + 1))
    s.win(76, 76, 11, 13, 2, 2, 'white', lit=False, sill='white'); s.win(92, 76, 11, 13, 2, 2, 'white', lit=True, sill='white')
    s.beam(6, 105, 104, 'white', 2, 2) if 0 else None
    s.foot(6, 105, 138, 143, 'stone', 2); s.win(78, 112, 22, 14, 4, 2, 'white', lit=True, sill='white')
    gates(s, 42, 110, 28, 34, 'red', arch=0, frame='white', t=2); s.lampion(36, 112); s.lampion(73, 112)
    # pots to catch things, a stack of them
    for x, y in ((10, 128), (21, 128), (15, 119)): s.b(x, y, x + 10, y + 8, 'dark', 5); s.fill(s.box(x, y, x + 10, y + 8) & (((s.X + s.Y) % 3 == 0)), 'cream', 3); s.hl(x, x + 10, y, 'wood', 1); s.hl(x, x + 10, y + 8, 'wood', 4); s.vl(x, y, y + 8, 'wood', 2); s.vl(x + 10, y, y + 8, 'wood', 5); s.hl(x, x + 10, y + 9, 'dark', 6)
    s.outline(); return s


def wh_h():
    """The ice store.  Walls a yard thick and no windows, because nobody in it wants a view.  It comes down from the mountains under straw and sells by the block, and in August there's always somebody
    leaning on the wall."""
    s = Board(6, 9, 463)
    # a lead roof like a barrel on its side, its end to the street
    V = lambda d: 34 - np.sqrt(np.maximum(0, 1 - (d / 43.0) ** 2)) * 34
    s.wall(s.below(48, 28, V, 8, 87, 143), 'grey', 'stone', 1, right=7)
    s.gable(48, 43, 26, V, 22, 'slate', 'seam', 1, 3, 4, vm='stone', ch=6, tw=8, top=1, low=0, ridge=False)
    m = (s.m == MI['slate']) & s.on; s.shade(m & (s.X > 20) & (s.X < 42), -1); s.shade(m & (s.X > 76), 1)
    # frost: along the edge of the roof, and hanging off it
    for x in range(6, 91):
        k = int(30 + V(abs(x + .5 - 48))) if abs(x + .5 - 48) < 43 else None
        if k: s.dot('white', 0, (x, k - 4)); h = int(hsh(x // 2, 5) * 7) if hsh(x // 2, 7) < .55 else 0; s.vl(x, k + 1, k + 1 + h, 'glass', 1 if x % 2 else 0) if h else None
    s.shade(s.box(0, 0, 0, 0)); s.b(41, 40, 55, 52, 'grey', 3); s.b(43, 42, 53, 51, 'dark', 6); [s.hl(43, 53, y, 'grey', 2) for y in (43, 46, 49)]; s.hl(40, 56, 53, 'grey', 0); s.b(40, 38, 56, 39, 'grey', 0)
    # buttresses
    for x, t in ((8, 1), (28, 1), (62, 2), (80, 3)):
        s.wall(s.poly((x, 78), (x + 7, 78), (x + 8, 143), (x - 1, 143)), 'grey', 'stone', t, right=2, left=1, seed=x); s.fill(s.poly((x - 1, 79), (x, 72), (x + 7, 72), (x + 8, 79)), 'slate', 1 + (x > 50)); s.hl(x - 1, x + 8, 79, 'slate', 5); s.sb(x + 9, 80, x + 11, 138, 1)
    s.band(8, 87, 64, 'grey', 0)
    s.b(36, 74, 60, 88, 'navyp', 3); s.hl(36, 60, 74, 'white', 0); s.hl(36, 60, 88, 'navyp', 6); s.vl(60, 74, 88, 'navyp', 5); s.art(43, 76, ['.....b.....', '..b..b..b..', '...b.b.b...', '....bbb....', '.bbbbbbbbb.', '....bbb....', '...b.b.b...', '..b..b..b..', '.....b.....'], {'b': ('white', 0)}); s.sb(37, 89, 61, 90, 1)
    # the door's as thick as the wall, and it's open a hand's breadth
    s.foot(8, 87, 137, 143, 'grey', 2)
    s.b(39, 100, 72, 143, 'grey', 1); s.hl(39, 72, 100, 'grey', 0); s.vl(72, 100, 143, 'grey', 4); s.b(41, 103, 70, 143, 'dark', 5); s.b(43, 106, 46, 143, 'glass', 3); s.fill(s.box(43, 106, 46, 143) & (s.Y % 9 == 0), 'glass', 1)
    s.wall(s.box(46, 103, 70, 142), 'navyp', 'plank', 2, right=3); [(s.b(47, y, 69, y + 2, 'iron', 2), s.hl(47, 69, y + 3, 'navyp', 6), s.hl(47, 69, y, 'iron', 1)) for y in (109, 131)]; s.b(48, 119, 52, 123, 'iron', 2); s.dot('iron', 0, (48, 119)); s.vl(46, 103, 142, 'navyp', 0)
    for x in range(41, 71): h = int(hsh(x // 2, 21) * 6); s.vl(x, 103, 103 + h, 'white' if x % 3 else 'glass', 0)
    # blocks of it, sweating, on straw
    def block(x, y, w=11, h=10): s.b(x, y, x + w - 1, y + h - 1, 'glass', 2); s.b(x, y, x + w - 1, y + 2, 'glass', 0); s.vl(x, y, y + h - 1, 'glass', 1); s.vl(x + w - 1, y, y + h - 1, 'glass', 4); s.hl(x, x + w - 1, y + h - 1, 'glass', 5); s.hl(x, x + w - 1, y + 3, 'glass', 3); s.ln(x + 2, y + 7, x + 5, y + 4, 'white', 0); s.dot('white', 0, (x + 7, y + 6))
    s.b(12, 139, 36, 142, 'gold', 3); [s.dot('gold', 1 if x % 2 else 5, (x, 138 + x % 3), (x + 1, 141)) for x in range(12, 36, 2)]; block(13, 129); block(24, 130); block(18, 120)
    s.outline(); return s


def wh_i():
    """The drying shed.  Slats, so the wind can get in and out.  What's hanging in there depends on the time of year and you'd know with your eyes shut.  The tin came off something bigger, and some of
    it's upside down."""
    s = Board(6, 7, 467)
    s.wall(s.box(5, 40, 66, 107), 'moor', 'plank', 3, right=4)
    # tin, in sheets, no two the same age
    F = s.poly((1, 44), (3, 20), (22, 8), (30, 8), (71, 44)); d = np.where(s.X < 26, 25 - s.X, s.X - 26)
    s.wall(s.below(26, 26, .8, 5, 66, 60), 'moor', 'plank', 3, right=3, seed=2)
    s.gable(26, 25, 26, .8, 22, 'rust', 'seam', 1, 4, 2, vm='rust', left=25, right=43, ch=6, tw=4, top=0, low=0, ridge=True)
    for p, c, t in (((36, 14), (46, 22), (46, 34), (36, 26)), 'grey', 3), (((8, 24), (15, 18), (15, 32), (8, 38)), 'grey', 1), (((52, 30), (60, 36), (60, 48), (52, 42)), 'orange', 3): m = s.poly(*p) & (s.m == MI['rust']); s.fill(m, c, np.where(s.X % 3 == 0, t + 1, t)); s.fill(s.edge(m, 0, 1), c, 6)
    s.b(23, 1, 30, 6, 'rust', 3); s.b(24, 3, 29, 5, 'dark', 6); s.hl(22, 31, 1, 'rust', 1); s.hl(22, 31, 7, 'rust', 6)
    # slats, and what's behind them
    s.b(9, 50, 61, 74, 'dark', 6)
    for x, c in ((12, 'gold'), (18, 'gold'), (24, 'leaf'), (30, 'gold'), (36, 'red'), (42, 'leaf'), (48, 'gold'), (54, 'red')): s.fill(s.poly((x, 53), (x + 4, 53), (x + 5, 66), (x + 2, 71), (x - 1, 66)), c, 3); s.vl(x + 1, 54, 67, c, 2)
    for y in range(50, 75, 5): s.b(9, y, 61, y + 1, 'moor', 1); s.hl(9, 61, y + 2, 'moor', 6)
    for x in (5, 24, 44, 63): s.post(x, 46, 107, 'oak', 3, 2)
    s.beam(5, 66, 47, 'oak', 2, 3); s.beam(5, 66, 76, 'oak', 3, 3); s.sb(8, 79, 62, 80, 1)
    # the cart bay on the right, lower, propped
    s.sb(67, 60, 70, 107, 1); s.b(66, 66, 90, 107, 'dark', 6); s.front(s.poly((60, 66), (62, 52), (88, 52), (95, 66)), 52, 'rust', 2, kind='seam', ch=6, tw=4, top=0, low=0); s.hl(60, 94, 66, 'rust', 1); s.hl(60, 94, 67, 'oak', 7); s.post(87, 68, 107, 'oak', 3, 3); s.ln(86, 84, 80, 69, 'oak', 3, 2)
    s.b(66, 84, 84, 90, 'wood', 3); s.hl(66, 84, 84, 'wood', 1); s.hl(66, 84, 90, 'wood', 6); s.ln(84, 88, 93, 101, 'wood', 2, 2); m = s.disc(74, 98, 8.5); s.fill(m & ~s.disc(74, 98, 6.6), 'wood', 2); s.fill(m & ((abs(s.X - 73.5) < 1) | (abs(s.Y - 97.5) < 1) | (abs(s.X - s.Y + 24) < 1) | (abs(s.X + s.Y - 171) < 1)), 'wood', 3); s.fill(s.disc(74, 98, 2.4), 'iron', 2); s.shade(m & (s.X > 77), 1)
    s.b(68, 78, 82, 84, 'gold', 3); [s.dot('gold', 1 if (x + y) % 3 else 5, (x, y)) for x in range(67, 84, 2) for y in range(77, 84, 2)]
    # doors, one hung from a bit of rope; a scythe
    s.foot(5, 66, 106, 111, 'moor', 3); s.b(5, 108, 66, 111, 'moor', 4); s.b(64, 107, 90, 111, 'moor', 4); s.hl(64, 90, 107, 'moor', 2); s.hl(64, 90, 111, 'moor', 6)
    s.b(29, 80, 52, 82, 'oak', 2); s.hl(29, 52, 80, 'oak', 1); s.b(30, 83, 51, 111, 'dark', 6); s.wall(s.box(30, 83, 40, 111), 'oak', 'plank', 1, right=1); s.brace(31, 108, 39, 88, 'oak', 3); s.hl(31, 39, 86, 'iron', 3); s.wall(s.poly((43, 85), (53, 83), (52, 111), (42, 111)), 'oak', 'plank', 2, right=1); s.dot('gold', 1, (52, 82), (52, 84), (51, 85)); s.sb(53, 86, 56, 106, 1); s.b(40, 104, 42, 111, 'gold', 4)
    s.ln(14, 84, 19, 107, 'wood', 1); s.ln(15, 84, 20, 107, 'wood', 4); s.ln(8, 86, 14, 83, 'iron', 1, 2); s.barrel(8, 97, 'umber')
    s.outline(); return s


def sp_berry():
    """The greengrocer's.  Berries mostly: he'll tell you which one is good for a burn and which one is good in a pie.  He has the longest awning in town, because he's the one who sells them ripe."""
    s = Board(6, 7, 479)
    s.wall(s.box(6, 34, 89, 111), 'fir', 'board', 1, right=6) if 0 else s.wall(s.box(6, 34, 89, 111), 'lilac', 'plaster', 1, right=6)
    s.hip(1, 94, 32, 22, 16, 11, 'green', 'pan', ch=4, tw=4, top=1, low=1); s.eave(1, 94, 32, 'green', 3, 4, tails=7, wx0=6, wx1=89); s.stack(68, 1, 10, 18, 'brick', 'stone', pots=2)
    s.dormer(27, 11, 13, 11, 'green', 'pan', wall='cream', lit=True, back=6); s.dormer(48, 11, 13, 11, 'green', 'pan', wall='cream', lit=False, back=6)
    for x, l in ((13, True), (32, False), (51, True), (70, True)): s.win(x, 44, 12, 14, 2, 2, 'white', lit=l, curtain='cloth'); s.shutters(x, 44, 12, 14, 'fir', sw=3)
    s.b(4, 64, 91, 67, 'fir', 2); s.hl(4, 91, 64, 'fir', 0); s.hl(4, 91, 67, 'fir', 6)
    for i, x in enumerate(range(36, 86, 7)): s.fill(s.disc(x + 1, 65.5, 1.7), ('red', 'navyp', 'gold', 'pink', 'leaf', 'violet', 'fire')[i % 7], 1)
    # dark inside, him in the middle of it
    s.b(34, 70, 87, 96, 'dark', 5); s.b(36, 74, 85, 90, 'lamp', 4); s.b(44, 76, 47, 79, 'lamp', 1); s.b(76, 76, 79, 79, 'lamp', 1); s.b(58, 79, 63, 84, 'rose', 1); s.b(57, 77, 64, 79, 'fir', 3); s.dot('dark', 6, (59, 81), (62, 81)); s.b(56, 85, 65, 92, 'fir', 2); s.b(58, 86, 63, 92, 'cloth', 1)
    s.door(18, 85, 12, 24, 'fir', arch=0, frame='cream', light=8, step='stone', t=2)
    s.awning(32, 90, 68, 9, 'fir', 'cream', 6)
    s.foot(6, 89, 107, 111, 'stone', 2); s.b(8, 86, 14, 106, 'dark', 5); s.win(7, 86, 8, 18, 1, 3, 'fir', lit=True)
    # the front row: seven boxes, tipped so you can see
    KIND = [('red', 0), ('navyp', 1), ('gold', 0), ('pink', 1), ('leaf', 0), ('violet', 1), ('fire', 0), ('red', 1), ('leaf', 1), ('navyp', 0)]
    for row, (y, n, w, x0) in enumerate(((90, 6, 9, 34), (99, 6, 9, 32))):
        for i in range(n):
            x = x0 + i * (w + 0) + row; c, k = KIND[(i * 3 + row * 5) % 10]; s.b(x, y, x + w - 2, y + 4, c, 3)
            for j in range(0, w - 1, 2):
                for q in (0, 2): xx = x + j + (q // 2 % 2); s.dot(c, 1, (xx, y + q)); s.dot(c, 4, (xx + 1, y + q + 1)) if xx + 1 <= x + w - 2 else None
            if k: s.dot('leaf', 1, (x + 2, y), (x + 5, y + 2))
            s.b(x - 1, y + 5, x + w - 2, y + 7, 'wood', 2); s.hl(x - 1, x + w - 2, y + 5, 'wood', 1); s.hl(x - 1, x + w - 2, y + 7, 'wood', 6); s.vl(x - 1, y - 1, y + 7, 'wood', 3); s.vl(x + w - 1, y - 1, y + 7, 'wood', 5); s.b(x + 2, y + 4, x + 4, y + 6, 'cloth', 0)
    m = s.disc(91, 100, 4, 8); s.fill(m, 'leaf', 3); s.shade(m & (s.X % 3 == 0), 1) if 0 else None
    s.b(88, 96, 94, 107, 'wood', 3); s.hl(88, 94, 96, 'wood', 1); s.vl(94, 96, 107, 'wood', 6); s.hl(88, 94, 107, 'wood', 7); s.fill(s.disc(91.5, 94, 3.6, 2.6), 'red', 1); s.dot('red', 3, (90, 95), (93, 95)); s.dot('leaf', 2, (91, 91), (92, 91))
    s.outline(); return s


ALL = dict(th_ag=th_ag, th_ah=th_ah, th_ai=th_ai, th_aj=th_aj, th_ak=th_ak, th_al=th_al, th_am=th_am, th_an=th_an, th_ao=th_ao, th_ap=th_ap, wh_g=wh_g, wh_h=wh_h, wh_i=wh_i, sp_berry=sp_berry)
