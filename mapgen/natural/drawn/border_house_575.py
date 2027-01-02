"""The Border House (575), Frostwick.
WHOSE          Two clerks', one from each side, who shared a stove for twenty years.  And now a third one's.
THIS MORNING   *Thump.*
WHAT THEY'D RATHER YOU DIDN'T SEE   They miss each other.  He put his desk exactly in between.
THE SHAPE      A shed with a counter across it.  The counter's in three, and the two old ends of it have been pushed up against the walls.
THE THING      Three clocks.  Elowen's, Isenmar's, which is ten minutes on, and a big new one between them that says they're both wrong.  The stove's under it, behind him, so they each have to come all the way round for a cup of tea.
WHO ELSE       A Chimecho, for "next".  There's never a next."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 16
f = plan(W, H)
box(f, 'c', 3, 5, 17, 9); box(f, 'c', 6, 10, 14, 12)
h = Inside(W, H); h.room(f, dict(c=(REDBAND, 506, 3)), REDBAND)
# ---- hers
h.rows(4, 6, (2624, 2625, 2626), (2632, 2633, 2634)); h.at(4544, (5, 6)); h.at(2028, (5, 3)); h.at(2025, (3, 3)); h.rows(3, 4, (4624, 4625), (4632, 4633)); h.rows(3, 7, (4085,), (4093,))
# ---- his
h.rows(14, 6, (2656, 2657, 2658), (2664, 2665, 2666)); h.at(4544, (15, 6)); h.at(4396, (16, 6)); h.at(2029, (15, 3)); h.at(2024, (17, 3)); h.rows(17, 4, (4822,), (4830,)); h.rows(16, 4, (4870,), (4878,)); h.rows(17, 8, (3667,), (3675,))
# ---- and the new one
h.rows(8, 6, (5840, 0, 0, 0, 5843), (5848, 5850, 5849, 5850, 5851)); h.rows(9, 2, (4779, 4780, 4781), (4787, 4788, 4789))
# ---- the stove
h.rows(10, 4, (2470,), (2478,)) 
h.shut((5, 7), (15, 7))
# ---- where you wait
h.rows(6, 10, (4428, 4429, 4430), (4436, 4437, 4438)); h.at(5580, (13, 11), (14, 11), (14, 10))
h.lay(408, 3, 1, 9, 12)
h.life('CHIMECHO', 7, 4, 'flies', [(7, 4)], face='down', why="is for next.  There's never a next")
if __name__ == '__main__': done(h)
