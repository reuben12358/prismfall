"""lumen.py - the houses of Lumen, the city with the lights on (Claude 2026-12-28).  One at a time, by hand, to stand beside the good ones that were there: pale stone, green copper, blue zinc, black iron."""
from brush import *


def lb_t6c():
    """The scent-maker's.  The glasshouse on the roof was put up for one lily.  It flowers one night in the year, and she sends cards round, and people come in their coats and stand under it."""
    s = Board(6, 6, 503)
    s.wall(s.box(7, 40, 88, 95), 'marble', 'plaster', 2, right=6); s.quoins(88, 48, 88, 1, 'marble', 1)
    a, b, y0, y1 = s.mansard(2, 93, 40, 25, 9, 'zinc', dp=13, kind='slate', wx=(7, 88), crest=0)
    # the glasshouse: a brick kerb, iron ribs, the lily and the rest of the jungle behind the panes
    s.sb(27, 20, 79, 25, 1); s.b(27, 11, 73, 22, 'glass', 3); g = s.box(28, 11, 72, 21); v = hsh(s.X // 3, s.Y // 3, 7); s.fill(g & (s.Y > 13) & (v < .62), 'leaf', 3); s.fill(g & (s.Y > 15) & (v < .3), 'leaf', 1); s.fill(g & (v > .86), 'fir', 4)
    s.b(46, 13, 54, 21, 'dark', 4); s.vl(50, 16, 21, 'leaf', 1); s.fill(s.disc(50.5, 16, 4, 3), 'cloth', 0); s.dot('pink', 1, (47, 17), (53, 17), (50, 18), (49, 17), (51, 17)); s.dot('gold', 1, (50, 15), (50, 14), (51, 15)); s.dot('cloth', 1, (46, 14), (54, 14))
    m = s.poly((25, 12), (31, 2), (69, 2), (75, 12)); s.fill(m, 'glass', 2); s.shade(m & (s.Y < 6), -1); s.fill(m & ((s.X * 2 + s.Y) % 29 < 5), 'volt', 1); s.shade(m & (s.Y > 9), 1); s.shade(m & (s.X > 66), 2); s.fill(m & (s.Y > 6) & (hsh(s.X // 3, s.Y // 2, 11) < .28), 'fir', 1)
    for x in range(28, 74, 6): s.vl(x, 12, 21, 'marble', 1); s.ln(x, 12, 50 + int((x - 50) * .86), 2, 'marble', 1)
    s.hl(31, 69, 1, 'marble', 0); s.hl(30, 70, 2, 'marble', 2); s.hl(25, 75, 12, 'marble', 0); s.hl(25, 75, 13, 'marble', 4); s.b(26, 21, 74, 23, 'marble', 2); s.hl(26, 74, 21, 'marble', 0); s.hl(26, 74, 23, 'marble', 5); s.vl(73, 13, 22, 'marble', 4); s.b(48, 0, 51, 1, 'bronze', 1)
    # a chimney, and one dormer on the right
    s.stack(82, 14, 8, 17, 'marble', 'marble', pots=1, fall=3)
    # the round bay on the corner, up through the eave to a copper cap of its own
    s.sb(28, 43, 33, 95, 1); s.drum(17, 12, 33, 93, 'marble', 'plaster', 1, bend=2); s.dome(17, 14, 33, 15, 'verdi', 5, 3); s.vl(16, 13, 18, 'bronze', 1); s.vl(17, 13, 18, 'bronze', 4); s.b(15, 15, 18, 16, 'bronze', 1)
    for y in (33, 64): m = s.drum(17, 14, y, y + 2, 'marble', 'plaster', 1, bend=2); [s.sb(x, y + 5, x, y + 7, 1) for x in range(6, 29)]
    for y, h in ((42, 17), (72, 15)):
        for x, w in ((7, 5), (13, 8), (23, 5)): s.arched(x, y, w, h, lit=y < 60 or x > 12, cols=2 if w > 5 else 1, rows=3, key=False, sill=False, edge=1, arch=2, curtain='pink' if w > 5 else None)
        s.hl(5, 28, y + h + 1, 'marble', 0); s.hl(6, 28, y + h + 2, 'marble', 4)
    # first floor
    s.arched(48, 47, 13, 17, lit=True, cols=2, rows=3, curtain='pink'); s.arched(73, 48, 9, 13, lit=False, cols=2); s.flowers(71, 13, 61, 'pink', 'violet', 'white', wood='bronze'); s.arched(35, 48, 8, 13, lit=True, cols=2)
    s.balcony(42, 67, 57, 8); s.band(31, 88, 67, 'marble', 1)
    # the shop: one window, five bottles
    s.arched(71, 74, 13, 14, lit=True, arch=3, cols=1, rows=1, key=False); s.hl(72, 82, 86, 'bronze', 2)
    for x, c, h in ((73, 'violet', 3), (75, 'pink', 5), (78, 'volt', 4), (80, 'gold', 6), (82, 'red', 3)): s.b(x, 86 - h, x + 1, 85, c, 1); s.dot(c, 3, (x + 1, 85)); s.dot('bronze', 1, (x, 85 - h))
    # the door, between two columns under the balcony
    s.sb(43, 70, 68, 73, 1); s.b(46, 72, 64, 93, 'marble', 4); s.door(49, 74, 13, 21, 'violet', arch=6, frame='marble', step=None, t=4); s.fill(s.disc(55.5, 79, 4.6) & (s.Y < 80), 'glow', 1); s.vl(55, 75, 79, 'violet', 5); s.dot('violet', 5, (53, 77), (58, 77))
    s.pilaster(43, 69, 92, 4); s.pilaster(64, 69, 92, 4); s.lampion(38, 74)
    s.foot(30, 88, 90, 95, 'marble', 2); s.drum(17, 13, 89, 93, 'marble', 'plaster', 2, bend=2, seed=9); s.b(44, 92, 67, 93, 'marble', 0); s.hl(44, 67, 94, 'marble', 3); s.b(42, 95, 69, 95, 'marble', 4)
    s.outline(); return s


def lb_t7b():
    """The wireless station.  Every evening at seven he says good night to the whole of Lumen, and then he has to walk home through it.  The red lamp means don't knock.  The horns on the balcony are for
    the street, which can't afford a set."""
    s = Board(7, 6, 509)
    # the wing on the left: one floor less, with a terrace where he has his dinner
    s.wall(s.box(5, 47, 38, 95), 'lime', 'plaster', 2, right=0); s.quoins(5, 56, 88, -1, 'marble', 1)
    s.b(3, 34, 38, 48, 'lime', 3); [s.hl(3, 38, y, 'lime', 4) for y in (37, 41, 45)]; [s.vl(x, 34, 46, 'lime', 4) for x in range(9, 38, 8)]
    s.sb(10, 41, 24, 44, 1); s.b(8, 39, 20, 40, 'cloth', 1); s.hl(8, 20, 41, 'cloth', 4); s.b(13, 42, 14, 45, 'iron', 4); s.b(16, 37, 18, 38, 'red', 2); s.dot('glow', 0, (10, 38), (11, 38)); s.tub(25, 46, 'ball', 'terra', 'red')
    s.awning(4, 24, 24, 6, 'verdi', 'cloth', 4); s.vl(4, 24, 47, 'iron', 3); s.vl(24, 24, 46, 'iron', 4)
    s.cornice(2, 38, 47, 'marble', 1, 4); [s.b(x, 43, x + 1, 46, 'marble', 1 if x < 28 else 2) for x in range(4, 38, 4)]; s.hl(2, 38, 42, 'marble', 0); s.hl(2, 38, 43, 'marble', 3)
    # the house
    s.wall(s.box(37, 40, 106, 95), 'lime', 'plaster', 2, right=6); s.sb(34, 48, 36, 95, 1); s.quoins(106, 48, 88, 1, 'marble', 1)
    s.mansard(33, 110, 40, 27, 8, 'verdi', dp=11, kind='slate', wx=(37, 106))
    # the mast: four legs, a cage at the top, and what's strung from it
    for a, b in ((84, 90), (99, 93)): s.ln(a, 27, b, 1, 'iron', 2 if a < 90 else 4)
    for i, y in enumerate((23, 18, 13, 8, 4)): w = 7 - i * 1.2; s.hl(int(91.5 - w), int(91.5 + w), y, 'iron', 3); s.ln(int(91.5 - w), y, int(91.5 + w - 1), y + 5 if i else y + 4, 'iron', 4)
    s.shade(s.poly((99, 24), (106, 29), (106, 34), (90, 30)), 1); s.b(90, 0, 93, 2, 'red', 1); s.dot('red', 0, (91, 0)); s.dot('red', 3, (93, 2))
    s.b(43, 10, 44, 27, 'bronze', 3); s.vl(43, 10, 27, 'bronze', 1); s.hl(40, 47, 12, 'bronze', 2)
    for k, y in enumerate((11, 14)): [s.dot('dark', 4, (x, y + int(round(4 * np.sin(np.pi * (x - 46) / 44)))) ) for x in range(46, 91)]
    for x in (56, 68, 80): s.b(x, 14, x + 1, 16, 'marble', 1); s.dot('marble', 4, (x + 1, 16))
    # the studio: a gable over the front with a big round window in it, and the lamp
    s.shade(s.poly((81, 26), (87, 32), (87, 40), (81, 40)), 2); s.wall(s.below(57, 19, .55, 38, 76, 66), 'marble', 'plaster', 1, right=3, seed=3); s.gable(57, 21, 19, .55, 9, 'verdi', 'slate', 1, 4, 2, vm='marble', ch=3, tw=5, top=0, low=0); s.fill(s.disc(57, 17, 1.7), 'bronze', 1)
    m = s.disc(57, 38, 10.5); s.fill(m, 'bronze', 2); s.shade(m & (s.X + s.Y > 100), 2); s.fill(s.disc(57, 38, 8.8), 'glow', 1); s.shade(s.disc(57, 38, 8.8) & (s.Y < 32), 1); s.b(48, 37, 65, 37, 'bronze', 3); s.vl(51, 31, 45, 'bronze', 3); s.vl(62, 31, 45, 'bronze', 3)
    s.b(58, 40, 61, 46, 'dark', 4); s.fill(s.disc(59.5, 38.5, 2.2), 'dark', 4); s.b(54, 40, 55, 46, 'iron', 3); s.fill(s.disc(54.5, 39, 1.9), 'iron', 2); s.hl(50, 64, 46, 'bronze', 4)                           # him, and what he says it into
    s.b(70, 27, 73, 31, 'iron', 4); s.b(71, 28, 72, 30, 'red', 0); s.dot('red', 2, (69, 29), (74, 29), (71, 26))
    # the horns
    s.balcony(41, 73, 53, 7)
    for x, w in ((42, -1), (72, 1)):
        s.b(x - 1, 49, x + 1, 53, 'brass', 3); s.vl(x - 1, 49, 53, 'brass', 1); c = x + w * 3 + .5; s.fill(s.disc(c, 57, 5.4), 'brass', 2); s.shade(s.disc(c, 57, 5.4) & (s.X + s.Y > c + 59), 1); s.fill(s.disc(c, 57, 4), 'brass', 0 if w < 0 else 1); s.fill(s.disc(c + .4, 57.4, 2.8), 'brass', 5); s.fill(s.disc(c + .4, 57.6, 1.3), 'dark', 6)
    # rooms
    for x, l in ((83, True), (96, True)): s.arched(x, 47, 8, 14, lit=l, stone='marble', curtain='verdi')
    s.balcony(81, 105, 57, 6); s.band(37, 106, 67, 'marble', 1); s.arched(12, 57, 8, 14, lit=True, curtain='verdi'); s.arched(26, 57, 8, 14, lit=False); s.flowers(10, 12, 72, 'red', 'white', wood='bronze')
    s.arched(10, 80, 13, 11, lit=True, arch=0, cols=3, rows=2, key=False); s.arched(83, 75, 8, 14, lit=True); s.arched(96, 75, 8, 14, lit=False)
    # what's on tonight, behind glass
    s.b(28, 77, 34, 88, 'bronze', 3); s.b(29, 78, 33, 87, 'cloth', 1); s.b(30, 79, 32, 81, 'red', 2); s.hl(30, 32, 83, 'dark', 3); s.hl(30, 31, 85, 'dark', 3); s.vl(34, 77, 88, 'bronze', 5)
    s.pilaster(41, 69, 92, 5); s.pilaster(68, 69, 92, 5); s.sb(46, 70, 67, 73, 1)
    s.door(49, 74, 14, 21, 'verdi', arch=7, frame='marble', step=None, t=4); s.fill(s.disc(56, 80, 5.2) & (s.Y < 81), 'glow', 1); s.vl(56, 75, 94, 'verdi', 6); s.dot('verdi', 5, (53, 77), (59, 77)); s.dot('brass', 1, (54, 87), (58, 87))
    s.lampion(75, 74); s.foot(5, 36, 90, 95, 'marble', 2); s.foot(37, 106, 90, 95, 'marble', 2); s.b(45, 92, 67, 93, 'marble', 0); s.hl(45, 67, 94, 'marble', 3); s.hl(43, 69, 95, 'marble', 4)
    s.outline(); return s


def lb_apt():
    """Six flats and a caretaker.  Washing on the balconies isn't allowed, so the first floor has a bicycle, the second has a jungle, and the third has somebody's Delcatty, who was there first.  The man
    under the tank says it hums."""
    s = Board(5, 7, 521)
    s.wall(s.box(6, 34, 73, 111), 'lime', 'plaster', 2, right=6); s.quoins(6, 42, 104, -1, 'marble', 1); s.quoins(73, 42, 104, 1, 'marble', 1)
    # the top flat stands back from the front, with a walk round it
    s.b(4, 20, 75, 34, 'zinc', 2); [s.vl(x, 20, 33, 'zinc', 3) for x in range(10, 75, 8)]
    s.wall(s.box(18, 12, 62, 29), 'marble', 'plaster', 2, right=4); s.sb(63, 16, 69, 30, 2); s.b(15, 4, 65, 12, 'zinc', 1); s.b(15, 4, 65, 5, 'zinc', 0); [s.vl(x, 5, 11, 'zinc', 2) for x in range(21, 65, 7)]; s.hl(15, 65, 12, 'bronze', 1); s.hl(15, 65, 13, 'bronze', 6); s.sb(18, 14, 62, 16, 2); s.b(61, 4, 65, 12, 'zinc', 3)
    s.win(23, 17, 9, 12, 2, 2, 'bronze', lit=True, sill=None); s.win(35, 17, 15, 12, 3, 2, 'bronze', lit=True, sill=None, curtain='red'); s.b(53, 17, 58, 29, 'bronze', 4); s.b(54, 18, 57, 24, 'glow', 2)
    # the aerial, and the tank on its legs at the end of the walk
    s.vl(24, 0, 5, 'iron', 3); s.hl(20, 28, 1, 'iron', 3); s.hl(22, 26, 3, 'iron', 3); s.dot('iron', 4, (24, 6))
    for x in (66, 73): s.vl(x, 20, 33, 'iron', 4)
    s.ln(66, 30, 73, 22, 'iron', 4); s.ln(66, 22, 73, 30, 'iron', 4); s.drum(70, 6.4, 7, 20, 'bronze', 'plank', 2, bend=2)
    for y in (10, 17): s.drum(70, 6.8, y, y, 'iron', 'plaster', 2, bend=2)
    s.cone(70, 7.6, 0, 10, 'zinc', bend=2, ch=9, tw=9, lit=1); s.tub(6, 33, 'cone', 'terra'); s.tub(52, 33, 'ball', 'terra', 'gold')
    s.cornice(2, 77, 33, 'marble', 1, 4); [s.vl(x, 28, 32, 'iron', 4) for x in range(3, 77, 3)]; s.hl(3, 76, 28, 'iron', 2)
    # three floors: the middle of the front comes forward, and everybody has a balcony
    s.sb(56, 40, 60, 111, 1); s.wall(s.box(25, 38, 55, 111), 'lime', 'plaster', 1, right=3, seed=3); s.vl(25, 38, 111, 'marble', 0); s.sb(25, 37, 55, 39, 2)
    for i, y in enumerate((42, 64)):
        s.arched(11, y, 8, 15, lit=i == 1, stone='marble'); s.arched(62, y, 8, 15, lit=i == 0, stone='marble', curtain='red'); s.arched(29, y, 9, 16, lit=True, stone='marble', curtain='cloth'); s.arched(43, y, 9, 16, lit=i == 0, stone='marble')
        s.balcony(26, 54, y + 9, 7); s.balcony(9, 20, y + 9, 6); s.balcony(60, 71, y + 9, 6)
        s.band(6, 73, y + 19, 'marble', 1)
    # who's who.  the cat on the second; the jungle; the bicycle
    s.b(44, 45, 51, 50, 'glow', 2); s.art(43, 42, ['.v....v..', 'vv...vv..', 'vvvvvvv..', 'vcccccv..', '.cececc..', '.ccncc...', '..ccccc..', '..cccccc.', '..vcccvv.', '...c.c.vv'], {'v': ('violet', 4), 'c': ('cream', 1), 'e': ('dark', 6), 'n': ('pink', 2)})
    s.ivy(s.poly((9, 67), (21, 67), (23, 80), (19, 86), (14, 81), (10, 88), (7, 80)), 3, .7); s.dot('red', 1, (11, 74), (17, 72), (19, 79), (13, 80), (10, 83)); s.dot('gold', 1, (15, 77), (20, 74))
    for x in (28, 38): m = s.disc(x + 4, 77, 4) & ~s.disc(x + 4, 77, 2.8); s.fill(m, 'cloth', 1); s.shade(m & (s.X > x + 5), 1); s.dot('iron', 1, (x + 3, 76), (x + 4, 77))
    for q in ((32, 77, 35, 71), (35, 71, 41, 72), (35, 71, 37, 77), (37, 77, 41, 72), (32, 77, 37, 77), (41, 71, 42, 77)): s.ln(*q, 'red', 1)
    s.hl(33, 36, 69, 'dark', 5); s.hl(40, 43, 69, 'dark', 5); s.dot('red', 1, (35, 70), (41, 70))
    # the street: his window, the door with the glass in it, the bells
    s.arched(10, 90, 10, 14, lit=True, stone='marble', cols=2, rows=2, arch=3, curtain='verdi'); s.arched(61, 90, 9, 14, lit=False, stone='marble', cols=2, rows=2, arch=3)
    s.b(29, 88, 51, 109, 'marble', 4); s.door(33, 90, 14, 21, 'bronze', arch=7, frame='marble', step=None, t=4); s.fill(s.box(35, 95, 38, 103) | s.box(41, 95, 44, 103) | s.disc(40, 96, 5) & (s.Y < 94), 'glow', 1); s.vl(40, 91, 110, 'bronze', 6); s.dot('brass', 0, (38, 105), (42, 105))
    s.pilaster(26, 86, 108, 4); s.pilaster(51, 86, 108, 4); s.b(22, 94, 23, 101, 'brass', 2); [s.dot('dark', 5, (22, y)) for y in range(95, 101, 2)]; s.lampion(56, 92)
    s.foot(6, 73, 105, 111, 'marble', 2); s.b(27, 108, 54, 109, 'marble', 0); s.hl(27, 54, 110, 'marble', 3); s.hl(25, 56, 111, 'marble', 4)
    s.outline(); return s


def lb_t8a():
    """The consulate.  Nobody's quite sure of what: the country hasn't answered since spring.  They still water the trees, which came as saplings in the diplomatic bag, and fly the flag on the days it
    says to.  The left-hand roof was done in copper.  By the right-hand one the money had stopped."""
    s = Board(8, 7, 523)
    # the garden, on top of the middle: gravel, a wall at the back of it with a vine, four trees and somewhere to sit
    s.b(40, 40, 92, 62, 'lime', 2); v = hsh(s.X, s.Y, 31); g = s.box(40, 40, 92, 62); s.shade(g & (v < .16), 1); s.shade(g & (v > .9), -1); s.wall(s.box(40, 28, 92, 42), 'marble', 'plaster', 3, right=0); s.hl(40, 92, 28, 'marble', 0); s.hl(40, 92, 29, 'marble', 2); s.hl(40, 92, 30, 'marble', 5)
    s.ivy(s.poly((48, 30), (62, 30), (66, 36), (60, 43), (55, 38), (49, 43)), 2, .72); s.ivy(s.poly((76, 30), (90, 30), (90, 42), (84, 38), (78, 40)), 5, .7); s.dot('violet', 1, (53, 35), (58, 33), (61, 38), (82, 34), (87, 37)); s.sb(40, 43, 92, 45, 1); s.sb(40, 40, 47, 62, 1)
    s.b(66, 47, 77, 48, 'marble', 0); s.hl(66, 77, 49, 'marble', 4); s.b(67, 50, 68, 52, 'marble', 4); s.b(75, 50, 76, 52, 'marble', 4)
    for x, k in ((48, 'two'), (57, 'ball'), (79, 'cone')): s.sb(x + 4, 57, x + 12, 60, 1); s.tub(x, 58, k, 'terra' if k != 'cone' else 'navyp', 'gold' if k == 'ball' else None)
    # the middle, a step back and a floor lower
    s.wall(s.box(40, 60, 92, 111), 'marble', 'plaster', 2, right=0); s.cornice(38, 92, 62, 'marble', 1, 4); [s.b(x, 56, x + 1, 60, 'marble', 1) for x in range(41, 90, 4)]; s.hl(39, 91, 55, 'marble', 0); s.hl(39, 91, 56, 'marble', 3); s.hl(39, 91, 61, 'marble', 2)
    for x, l in ((47, True), (61, True), (78, False)): s.arched(x, 71, 9, 12, lit=l, curtain='navyp' if l else None)
    s.sb(40, 62, 46, 111, 1); s.band(40, 90, 87, 'marble', 1)
    # the left-hand house
    s.wall(s.box(6, 40, 40, 111), 'marble', 'plaster', 1, right=4, seed=2); s.quoins(6, 52, 104, -1, 'marble', 1); s.quoins(40, 52, 104, 1, 'marble', 1)
    s.mansard(1, 45, 42, 19, 13, 'verdi', dp=7, crest=6, wx=(6, 40)); s.vl(14, 4, 18, 'bronze', 2); s.vl(32, 4, 18, 'bronze', 4); s.dot('bronze', 0, (14, 3), (32, 3))
    s.dormer(23, 24, 14, 13, 'verdi', wall='marble', frame='bronze', lit=True, back=8)
    for y, l in ((53, (True, False)), (75, (True, True))): s.arched(13, y, 8, 14, lit=l[0], curtain='navyp'); s.arched(26, y, 8, 14, lit=l[1])
    s.balcony(10, 37, 62, 7); s.band(6, 40, 92, 'marble', 1); s.flowers(11, 12, 90, 'gold', 'white', wood='bronze') if 0 else None; s.arched(11, 97, 10, 8, lit=True, arch=0, rows=2, key=False); s.arched(26, 97, 10, 8, lit=False, arch=0, rows=2, key=False)
    # the right-hand one, not so tall
    s.wall(s.box(90, 48, 121, 111), 'marble', 'plaster', 2, right=5, seed=5); s.quoins(90, 60, 104, -1, 'marble', 1); s.quoins(121, 60, 104, 1, 'marble', 1)
    s.mansard(85, 126, 50, 28, 12, 'zinc', dp=7, crest=0, wx=(90, 121)); s.stack(111, 12, 9, 17, 'marble', 'marble', pots=2, fall=3)
    m = s.disc(105, 39, 5.4); s.fill(m, 'marble', 0); s.shade(m & (s.X + s.Y > 146), 3); s.fill(s.disc(105, 39, 3.8), 'glass', 3); s.vl(104, 35, 42, 'bronze', 3); s.hl(101, 108, 38, 'bronze', 3)
    for y, l in ((60, (False, True)), (80, (True, True))): s.arched(96, y, 7, 13, lit=l[0]); s.arched(109, y, 7, 13, lit=l[1], curtain='navyp' if y > 70 else None)
    s.band(90, 121, 95, 'marble', 1); s.arched(100, 99, 13, 6, lit=True, arch=0, cols=3, rows=1, key=False)
    # the flag, out over the door
    s.ln(66, 85, 82, 66, 'bronze', 1); s.ln(67, 85, 83, 66, 'bronze', 4); F = s.poly((70, 81), (82, 67), (86, 73), (84, 84), (77, 82), (74, 88)); s.sb(74, 80, 88, 88, 1); s.fill(F, 'violet', 1); s.fill(F & (s.Y > 74) & (s.X - s.Y < 2), 'cloth', 1); s.shade(F & ((s.X * 2 + s.Y) % 11 < 3), 1); s.shade(F & (s.X > 81), 1); s.fill(s.disc(80, 75, 1.8), 'gold', 1)
    # the door, under a stone hood on two brackets
    s.b(59, 90, 84, 92, 'marble', 0); s.hl(59, 84, 92, 'marble', 3); s.hl(59, 84, 93, 'marble', 5); s.sb(61, 94, 84, 96, 2); s.b(60, 93, 62, 96, 'marble', 2); s.b(81, 93, 83, 96, 'marble', 3)
    s.door(65, 95, 14, 16, 'navyp', arch=0, frame='marble', step=None, light=4, t=3); s.vl(72, 96, 110, 'navyp', 6); s.dot('brass', 1, (70, 104), (74, 104)); s.b(48, 94, 54, 100, 'brass', 2); s.hl(48, 54, 94, 'brass', 0); s.hl(48, 54, 100, 'brass', 5); s.hl(49, 53, 96, 'brass', 4); s.hl(49, 52, 98, 'brass', 4)
    s.foot(6, 40, 105, 111, 'marble', 2); s.foot(90, 121, 105, 111, 'marble', 2); s.foot(42, 88, 107, 111, 'marble', 2); s.b(61, 108, 83, 109, 'marble', 0); s.hl(61, 83, 110, 'marble', 3); s.hl(59, 85, 111, 'marble', 4); s.tub(52, 110, 'cone', 'navyp'); s.tub(84, 110, 'cone', 'navyp')
    s.outline(); return s


def lb_t9a():
    """The power company's.  The light on the corner has been on for as long as there's been a city.  It's somebody's job to look at it every hour and write 'yes'.  Behind the columns it's always cool,
    and that's where the clerks eat their sandwiches."""
    s = Board(9, 7, 541)
    s.wall(s.box(5, 40, 108, 111), 'lime', 'plaster', 2, right=0)
    s.mansard(1, 116, 38, 25, 8, 'verdi', dp=11, wx=(5, 108), crest=0)
    # on the roof: two glazed insulators as high as a man, and the spark that sits between them
    s.shade(s.poly((30, 20), (40, 24), (40, 30), (22, 30)), 1); s.shade(s.poly((70, 20), (80, 24), (80, 30), (62, 30)), 1)
    for x in (19, 60):
        s.b(x + 1, 2, x + 7, 23, 'marble', 3); s.vl(x + 1, 2, 23, 'marble', 1); s.vl(x + 7, 2, 23, 'marble', 5)
        for y in (4, 8, 12, 16, 20): s.b(x - 1, y, x + 9, y + 1, 'marble', 1); s.hl(x - 1, x + 9, y + 2, 'marble', 5); s.b(x + 7, y, x + 9, y + 1, 'marble', 3)
        s.fill(s.disc(x + 4.5, 2, 4, 2.6), 'brass', 1); s.dot('brass', 0, (x + 3, 1)); s.dot('brass', 4, (x + 7, 3)); s.b(x - 2, 22, x + 10, 24, 'bronze', 3); s.hl(x - 2, x + 10, 22, 'bronze', 1)
    s.dormer(42, 23, 13, 11, 'verdi', wall='marble', frame='bronze', lit=True, back=5); s.dormer(92, 23, 13, 11, 'verdi', wall='marble', frame='bronze', lit=False, back=5)
    # first and second floor in one: a row of columns, and the shade behind them
    s.cornice(3, 110, 41, 'marble', 1, 5, 4); s.b(7, 47, 107, 80, 'lime', 4); s.sb(7, 47, 107, 52, 1)
    for x, l in ((13, True), (29, True), (45, False), (64, True), (74, True), (91, True)): s.arched(x, 54, 7, 24, lit=l, stone='lime', t=3, arch=3, rows=5, key=False, sill=False, edge=1)
    for x in range(8, 107): s.dot('iron', 3, (x, 73)); s.dot('iron', 5, (x, 78)); s.vl(x, 74, 77, 'iron', 4) if x % 3 == 0 else None
    for x in (7, 23, 39, 56, 83, 99):
        s.sb(x + 6, 50, x + 9, 79, 1); s.b(x, 50, x + 6, 78, 'marble', 1); s.vl(x, 50, 78, 'marble', 0); s.vl(x + 1, 50, 78, 'marble', 0); s.vl(x + 3, 51, 78, 'marble', 2); s.vl(x + 5, 50, 78, 'marble', 3); s.vl(x + 6, 50, 78, 'marble', 5); s.b(x - 1, 47, x + 7, 49, 'marble', 0); s.hl(x - 1, x + 7, 50, 'marble', 4); s.b(x - 1, 78, x + 7, 80, 'marble', 1); s.hl(x - 1, x + 7, 80, 'marble', 4)
    s.b(3, 81, 109, 83, 'marble', 1); s.hl(3, 109, 81, 'marble', 0); s.hl(3, 109, 84, 'marble', 4); s.sb(5, 85, 108, 86, 2)
    # the ground floor: big rough blocks with arches in them
    s.wall(s.box(5, 85, 108, 111), 'lime', 'stone', 2, right=0, seed=4); s.sb(5, 85, 108, 86, 2)
    for x, l in ((13, True), (29, True), (45, True), (91, False)): s.arched(x, 90, 11, 15, lit=l, stone='marble', t=2, cols=3, rows=2)
    s.b(8, 104, 25, 110, 'iron', 5) if 0 else None
    # the way in, between lamps
    s.b(58, 86, 86, 110, 'marble', 2); s.vl(58, 86, 110, 'marble', 0); s.vl(86, 86, 110, 'marble', 5); s.vl(87, 87, 110, 'lime', 5); s.b(57, 85, 87, 87, 'marble', 0); s.hl(57, 87, 88, 'marble', 4)
    s.door(64, 90, 16, 20, 'bronze', arch=8, frame='marble', step=None, t=3); s.fill(s.disc(72, 97.5, 6.4) & (s.Y < 98), 'volt', 1); [s.ln(72, 97, x, 91, 'bronze', 4) for x in (67, 77)]; s.vl(72, 98, 109, 'bronze', 6); s.b(66, 100, 70, 105, 'volt', 2); s.b(74, 100, 78, 105, 'volt', 2); s.dot('brass', 0, (71, 104), (73, 104))
    for x in (60, 82): s.b(x, 95, x + 2, 100, 'iron', 5); s.b(x, 96, x + 2, 98, 'volt', 0)
    # the corner: a round tower, and the light
    s.sb(100, 47, 104, 110, 1); s.drum(122, 18, 42, 108, 'marble', 'plaster', 1, bend=3)
    for y, r_ in ((42, 20), (64, 19.4), (83, 19.4)): s.drum(122, r_, y, y + 2, 'marble', 'plaster', 1, bend=3); [s.sb(x, y + 5 + int(3 * np.sqrt(max(0, 1 - ((x - 121.5) / 20) ** 2))) - 1, x, y + 6 + int(3 * np.sqrt(max(0, 1 - ((x - 121.5) / 20) ** 2))) - 1, 1) for x in range(104, 140)]
    for y, h in ((50, 13), (71, 11), (92, 12)):
        for x, w in ((106, 5), (117, 9), (132, 5)): s.arched(x, y + (2 if w > 5 else 0), w, h, lit=(x + y) % 4 != 0, cols=2 if w > 5 else 1, rows=3, arch=2, key=False, sill=False, edge=1)
    s.drum(122, 14, 24, 41, 'volt', 'plaster', 1, bend=2); s.fill(s.disc(122, 33, 5, 7), 'volt', 0); s.fill(s.disc(122, 34, 2.4, 3.6), 'cloth', 0)
    for x in (108, 112, 117, 126, 131, 135): s.vl(x, 24, 42, 'iron', 3 if x < 122 else 5)
    s.drum(122, 15, 40, 41, 'bronze', 'plaster', 1, bend=2); s.dome(122, 16, 25, 16, 'verdi', 6, 3); s.drum(122, 16.4, 24, 25, 'bronze', 'plaster', 1, bend=3); s.b(120, 5, 123, 9, 'bronze', 2); s.vl(120, 5, 9, 'bronze', 1); s.vl(121, 0, 5, 'bronze', 1); s.vl(122, 0, 5, 'bronze', 4)
    s.foot(5, 104, 105, 111, 'marble', 2); s.drum(122, 19, 103, 108, 'marble', 'plaster', 2, bend=3, seed=8); s.b(60, 108, 84, 109, 'marble', 0); s.hl(60, 84, 110, 'marble', 3); s.hl(58, 86, 111, 'marble', 4)
    s.outline()
    P = [(28, 3), (32, 5), (35, 2), (40, 6), (43, 1), (48, 5), (51, 2), (55, 6), (60, 3)]                    # the spark goes on last, so the outline doesn't put it out
    for (a, b), (c, d) in zip(P, P[1:]): s.ln(a, b, c, d, 'volt', 2); s.ln(a, b - 1, c, d - 1, 'volt', 0)
    return s


def lb_lab():
    """The laboratory.  One big question at a time, under the glass, where everybody can see how it's going.  The pipes are for what goes wrong.  The hothouse on the end is Botany's; Botany says it's the
    only part that has ever produced anything."""
    s = Board(7, 6, 547)
    s.wall(s.box(6, 38, 96, 95), 'marble', 'plaster', 2, right=5); s.quoins(6, 48, 88, -1, 'marble', 1)
    s.mansard(1, 102, 38, 30, 7, 'zinc', dp=13, wx=(6, 96), kind='slate')
    # the pipes, three of them, bent different ways, and the thing that measures the wind
    s.shade(s.poly((26, 18), (32, 24), (32, 32), (14, 32)), 1)
    for x, y in ((12, 8), (18, 4), (24, 10)): s.b(x, y + 3, x + 3, 29, 'grey', 2); s.vl(x, y + 3, 29, 'grey', 0); s.vl(x + 3, y + 3, 29, 'grey', 5); s.b(x - 1, y, x + 4, y + 3, 'grey', 1); s.b(x, y + 1, x + 3, y + 1, 'dark', 6); s.hl(x - 1, x + 4, y + 3, 'grey', 4); s.hl(x, x + 3, 18, 'grey', 4); s.hl(x - 1, x + 4, 29, 'grey', 5)
    s.vl(90, 6, 27, 'iron', 3); s.vl(91, 6, 27, 'iron', 5); s.hl(84, 97, 8, 'iron', 3); [s.fill(s.disc(x, 8.5, 2), 'brass', 1 if x < 90 else 3) for x in (84, 98)]; s.fill(s.poly((82, 13), (90, 12), (90, 16), (82, 18)), 'red', 1); s.dot('brass', 1, (90, 5), (91, 5))
    # the glass: a stone collar, then the bowl of it, lit from underneath
    s.shade(s.poly((74, 22), (82, 28), (82, 34), (60, 34)), 1); s.drum(56, 20, 22, 32, 'marble', 'plaster', 1, bend=3); s.drum(56, 21.4, 21, 22, 'marble', 'plaster', 0, bend=3)
    m = s.dome(56, 19, 21, 18, 'volt', 6, 3); s.shade(m, -1); s.fill(m & s.disc(50, 12, 5, 4), 'volt', 0); s.b(53, 1, 58, 4, 'bronze', 1); s.hl(53, 58, 4, 'bronze', 5); s.vl(55, 0, 1, 'bronze', 1); s.vl(56, 0, 1, 'bronze', 4)
    for x in (42, 49, 62, 69): s.fill(s.disc(x + .5, 28.4, 1.9), 'bronze', 4); s.dot('volt', 1, (x, 28))
    s.cornice(3, 99, 38, 'marble', 1, 5, 4)
    # tall windows between flat columns, with the lights on
    for x, l in ((13, True), (28, True), (76, True)): s.arched(x, 52, 10, 34, lit=l, rows=6, cols=2)
    for x in (7, 24, 71): s.pilaster(x, 46, 89, 4)
    s.b(15, 76, 17, 84, 'dark', 4); s.fill(s.disc(16.5, 74.5, 2), 'dark', 4); s.b(30, 78, 35, 85, 'glass', 2); s.b(31, 74, 34, 78, 'glass', 2); s.b(31, 80, 34, 84, 'leaf', 0); s.b(78, 80, 83, 85, 'red', 2); s.b(79, 77, 80, 80, 'glass', 1); s.b(82, 76, 83, 80, 'glass', 1)              # somebody still at it, and what they're at
    # the porch: four columns' worth of dignity for one door
    s.sb(68, 56, 72, 92, 1); s.b(42, 59, 69, 92, 'marble', 4); s.door(49, 70, 14, 24, 'bronze', arch=0, frame='marble', light=10, step=None, t=3); s.vl(56, 71, 93, 'bronze', 6); s.dot('brass', 0, (54, 84), (58, 84)); s.fill(s.disc(56, 67, 5.6) & (s.Y < 68), 'volt', 1); s.vl(55, 62, 67, 'bronze', 3); s.sb(42, 59, 69, 61, 1)
    for x, t in ((40, 0), (66, 1)): s.b(x, 59, x + 5, 91, 'marble', t + 1); s.vl(x, 59, 91, 'marble', t); s.vl(x + 1, 59, 91, 'marble', t); s.vl(x + 4, 59, 91, 'marble', t + 3); s.vl(x + 5, 59, 91, 'marble', 5); s.b(x - 1, 57, x + 6, 59, 'marble', t); s.hl(x - 1, x + 6, 60, 'marble', 4); s.b(x - 1, 90, x + 6, 92, 'marble', 1); s.hl(x - 1, x + 6, 92, 'marble', 4)
    s.b(37, 54, 74, 58, 'marble', 1); s.hl(37, 74, 54, 'marble', 0); s.hl(37, 74, 57, 'marble', 3); s.hl(37, 74, 58, 'marble', 5); s.b(70, 54, 74, 57, 'marble', 3)
    m = s.poly((35, 54), (56, 42), (77, 54)); s.fill(m, 'marble', 0); s.shade(m & (s.X > 56), 2); s.shade(s.poly((35, 54), (56, 42), (77, 54)) & s.box(35, 53, 77, 53), 3); m = s.poly((42, 54), (56, 46), (70, 54)); s.fill(m, 'marble', 3); s.fill(s.disc(56, 50.6, 2.8), 'bronze', 3); s.fill(s.disc(56, 50.6, 1.9), 'volt', 1); s.ln(35, 53, 55, 42, 'marble', 0); s.ln(57, 42, 77, 53, 'marble', 4)
    # Botany
    s.b(88, 60, 108, 93, 'glass', 3); g = s.box(89, 62, 107, 92); v = hsh(s.X // 2, s.Y // 3, 5); s.fill(g & (v < .44) & (s.Y > 66), 'leaf', 3); s.fill(g & (v < .2) & (s.Y > 70), 'leaf', 1); s.fill(g & (v > .82) & (s.Y > 76), 'fir', 2); s.fill(s.poly((96, 92), (98, 72), (101, 92)), 'leaf', 2); s.fill(s.disc(98, 71, 4.4, 3), 'leaf', 1); s.dot('red', 1, (93, 80), (103, 76), (105, 84)); s.dot('pink', 1, (91, 87), (100, 82))
    m = s.poly((86, 62), (90, 50), (104, 50), (111, 62)); s.fill(m, 'glass', 2); s.shade(m & ((s.X * 2 + s.Y) % 17 < 4), -1); s.shade(m & (s.X > 103), 2); s.shade(g & (s.X > 103), 1)
    for x in (88, 93, 98, 103, 108): s.vl(x, 62, 93, 'marble', 1 if x < 105 else 4); s.ln(x, 62, 97 + int((x - 97) * .62), 50, 'marble', 1)
    s.hl(90, 104, 49, 'marble', 0); s.hl(86, 111, 62, 'marble', 0); s.hl(86, 111, 63, 'marble', 4); s.hl(88, 108, 77, 'marble', 2); s.b(87, 88, 109, 95, 'marble', 2); s.hl(87, 109, 88, 'marble', 0); s.hl(87, 109, 95, 'marble', 5); s.b(106, 89, 109, 94, 'marble', 4)
    s.foot(6, 85, 90, 95, 'marble', 2); s.b(37, 92, 74, 93, 'marble', 0); s.hl(37, 74, 94, 'marble', 3); s.hl(35, 76, 95, 'marble', 4)
    s.outline(); return s


class Spire:
    """The Spire, as it was, but for its two wings: they had a slab of slates each, laid on the front of the terraces like a lid.  Now each is a pavilion under a glazed copper roof, with the terrace going
    round it and a lamp at the corner.  Zenith keeps the left one warm for guests; the right one's for the people who stand behind them."""
    def wing(s, right):
        b = Board(5, 2, 557 + right); f = (lambda x: 63 - x) if right else (lambda x: x); lo = lambda x0, x1: (min(f(x0), f(x1)), max(f(x0), f(x1))); d = 2 if right else 0
        def bb(x0, y0, x1, y1, m, t): a, c = lo(x0, x1); b.b(a, y0, c, y1, m, t)
        bb(20, 16, 34, 31, 'zinc', 5); bb(12, 16, 34, 18, 'spire', d and 1); bb(12, 19, 34, 19, 'spire', 4); bb(12, 16, 19, 31, 'spire', 1 + (d > 0)); bb(12, 16, 13, 31, 'spire', 0 if not right else 3); bb(18, 20, 19, 31, 'spire', 3 if not right else 1); bb(20, 20, 21, 31, 'zinc', 6)
        # the pavilion
        a, c = lo(24, 63); b.b(a, 25, c, 31, 'spire', 2); b.hl(a, c, 25, 'spire', 0); b.hl(a, c, 26, 'spire', 1); b.hl(a, c, 29, 'spire', 3); b.hl(a, c, 30, 'spire', 5); [b.dot('spire', 4, (x, 27), (x, 28)) for x in range(a + 2, c - 1, 4)]
        x0, x1 = (22, 78) if not right else (-15, 41); b2 = b.poly((max(x0, 0), 24), (x0 + 9, 9), (x1 - 9, 9), (x1, 24)); b.front(b2, 9, 'verdi', 2, kind='seam', ch=4, tw=5, top=1, low=1)
        if not right: b.side(b.poly((22, 24), (22, 16), (31, 1), (31, 9)), 31, -1, 'verdi', 1, 0, kind='seam', ch=4, tw=5, top=0, low=0); b.ln(22, 24, 31, 9, 'bronze', 1)
        else: b.side(b.poly((41, 24), (41, 16), (32, 1), (32, 9)), 32, 1, 'verdi', 4, 0, kind='seam', ch=4, tw=5, top=0, low=0); b.ln(41, 24, 32, 9, 'bronze', 4)
        a, c = (31, 63) if not right else (0, 32); b.b(a, 1, c, 9, 'verdi', 1); b.hl(a, c, 1, 'verdi', 5)
        a, c = (35, 63) if not right else (0, 28); b.b(a, 3, c, 8, 'volt', 2); b.hl(a, c, 3, 'volt', 0); b.hl(a, c, 8, 'volt', 4); [b.vl(x, 3, 8, 'bronze', 3) for x in range(a + 4, c, 6)]; b.hl(a, c, 2, 'bronze', 1)
        a, c = (31, 63) if not right else (0, 32); b.hl(a, c, 9, 'bronze', 1); b.hl(a, c, 10, 'bronze', 5); a, c = (22, 63) if not right else (0, 41); b.hl(a, c, 23, 'bronze', 0); b.hl(a, c, 24, 'bronze', 5)
        for x in ((38, 53) if not right else (10, 25)):
            b.shade(b.poly((x + 4, 16), (x + 9, 21), (x + 9, 23), (x - 2, 23)), 2); b.b(x - 4, 16, x + 3, 22, 'spire', 1 + right); b.vl(x + 3, 16, 22, 'spire', 4); b.b(x - 2, 17, x + 1, 22, 'volt', 1); b.vl(x - 2, 17, 22, 'volt', 3); b.hl(x - 2, x + 1, 17, 'volt', 3); b.hl(x - 5, x + 4, 23, 'spire', 0)
            m = b.poly((x - 6, 16), (x, 11), (x + 6, 16)); b.fill(m, 'spire', 0); b.shade(m & (b.X >= x), 2); b.hl(x - 5, x + 4, 16, 'spire', 4)
        # the lamp at the corner of the terrace
        x = f(15) - right; b.b(x, 6, x + 1, 15, 'bronze', 3); b.vl(x, 6, 15, 'bronze', 1); b.fill(b.disc(x + 1, 4, 3), 'volt', 1); b.fill(b.disc(x + 1, 4, 1.8), 'volt', 0); b.hl(x - 1, x + 2, 7, 'bronze', 2); b.hl(x - 1, x + 2, 15, 'bronze', 4); b.outline()
        a, c = lo(12, 19); b.b(a, 28, c, 31, 'spire', 1 + right); b.vl(f(12), 28, 31, 'spire', 0 if not right else 5); b.vl(f(19), 28, 31, 'spire', 5 if not right else 0); b.vl(f(18), 28, 31, 'spire', 3 if not right else 1); a, c = lo(20, 23); b.b(a, 28, c, 31, 'zinc', 5); return b.picture()[:, :64]
    def picture(s, scale=1):
        import json, os
        R_ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); g = json.load(open(os.path.join(R_, 'mapgen', 'data', 'house_tiles.json')))['old']['lb_spire']; sh = np.array(Image.open(os.path.join(R_, 'graphics', 'Tilesets', 'PF Rejuv.png')).convert('RGBA')); a = np.zeros((13 * 16, 16 * 16, 4), np.uint8)
        for r, row in enumerate(g):
            for c, t in enumerate(row):
                if t: q = sh[(t - 384) // 8 * 32:(t - 384) // 8 * 32 + 32:2, (t - 384) % 8 * 32:(t - 384) % 8 * 32 + 32:2]; a[r * 16:r * 16 + 16, c * 16:c * 16 + 16] = np.where(q[..., 3:] > 200, q, 0)
        a[112:144, :64] = s.wing(0); a[112:144, 192:] = s.wing(1); pink = (a[..., 0] > 170) & (a[..., 2] > 170) & (a[..., 1] < 170) & (a[..., 3] > 0); a[pink] = 0       # three stray dots somebody's scissors left
        return a.repeat(scale, 0).repeat(scale, 1)


ALL = dict(lb_t6c=lb_t6c, lb_t7b=lb_t7b, lb_apt=lb_apt, lb_t8a=lb_t8a, lb_t9a=lb_t9a, lb_lab=lb_lab, lb_spire=Spire)
