"""The Tidewater Inn (104), Ferrow's Landing.
WHOSE          An innkeeper who was last full for a wedding, in '91.  Nobody'd take the top table down afterwards, and it turned out a good height for signing people in.
THIS MORNING   He did twenty breakfasts off one stove.  The last boat brought everybody home and hardly anybody had anywhere to go.
WHAT HE'D RATHER YOU DIDN'T SEE   The flowers.  They're the same flowers.
THE SHAPE      One long low room with the door at the bottom of it, and a bunk room off the end that was the snug until Tuesday.
THE THING      The top table: white cloth, flowers, the happy couple on the wall over it.  It's the front desk.
WHO ELSE       A Munchlax, who thinks it's still going on."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 18
WAIVE = ((4, 6),)                                                                           # the innkeeper: he used to be shut in behind a counter you talked across.  You can walk round the end of the table to him now
f = plan(W, H)
box(f, 'c', 3, 5, 13, 10); box(f, 'c', 7, 11, 13, 14)                                       # the front room, and the end of it with the street door in
box(f, 'c', 14, 10, 15, 10); box(f, 's', 16, 8, 19, 12)                                     # the snug
h = Inside(W, H); h.room(f, dict(c=(BEIGE, 512), s=(BEIGE, 513)), BEIGE)
# ---- the top table, and what was on it
h.rows(3, 7, (5472, 5473, 5473, 5473, 5473, 5474), (5488, 5489, 5489, 5489, 5489, 5490))
h.at(4544, (4, 7)); h.at(4541, (5, 7)); h.at(4549, (8, 7)); h.at(4545, (7, 7))
h.lay(7184, 3, 2, 6, 4)                                                                     # the flowers, and they've been there since
h.lay(7356, 2, 2, 4, 3)                                                                     # the happy couple
h.at(2027, (3, 4)); h.at(4541, (6, 7))
# ---- breakfast: one stove, one cloth, whoever's up
h.lay(2440, 4, 3, 10, 3); h.lay(7779, 3, 2, 10, 7); h.at(4537, (12, 7)); h.at(4528, (11, 7)); h.at(4545, (10, 7)); h.at(2028, (9, 3))
# ---- who got the sofa
h.lay(3571, 4, 2, 3, 9)
# ---- the painter, and what he's painted since he got back
h.rows(9, 10, (3306,), (3314,)); h.at(3394, (7, 14)); h.at(3386, (7, 13))
# ---- the way in
h.lay(408, 3, 1, 9, 14); h.rows(13, 13, (2271,), (2279,)); h.at(5580, (13, 12))
# ---- the snug
h.lay(2043, 3, 2, 16, 6); h.lay(2586, 2, 3, 16, 7); h.lay(2224, 2, 3, 18, 7); h.lay(2584, 2, 3, 18, 10); h.at(5580, (16, 12))
h.life('MUNCHLAX', 7, 9, face='up', turns=False, why="thinks the wedding's still on.  It's waiting for the speeches to stop so it can have the cake")
h.life('GROWLITHE', 4, 10, 'flies', [(4, 10)], face='down', why="came home on the last boat with somebody in the snug.  It got the sofa")
if __name__ == '__main__': done(h)
