"""Ferrow Lighthouse, the bottom of it (105), Ferrow's Landing.
WHOSE          The keeper's.  Thirty winters.  And the boy's she's bringing up, who isn't here much.
THIS MORNING   She was up the stair before four.  The cot hasn't been slept in.
WHAT SHE'D RATHER YOU DIDN'T SEE   There's only the one cot.
THE SHAPE      Round.  It's the inside of a tower.
THE THING      None of her furniture's round, so there's a gap behind everything.  You go round it like a clock: bed, mirror, table, stove, sink, stair, oil, rope, door.
               In the middle there's nothing, because that's where the weight comes down that turns the lamp.  That's the lid.
WHO ELSE       A Meowth, in the gap at the end of the cot."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 16
WAIVE = ((12, 6),)                                                                          # under the stair.  Only the Haunter goes that way, and it goes through things
f = plan(W, H)
for y, a, b in ((4, 6, 10), (5, 3, 13), (6, 2, 14), (7, 2, 14), (8, 2, 14), (9, 2, 14), (10, 2, 14), (11, 3, 13), (12, 5, 11)): box(f, 'r', a, y, b, y)
h = Inside(W, H); h.room(f, dict(r=(WHITEBRICK, 504)), WHITEBRICK)
# ---- where the weight comes down
h.lay(1072, 2, 2, 7, 7)
# ---- from the door, the way the clock goes
h.lay(2515, 2, 2, 7, 9)                                                                     # the trunk
h.lay(4060, 2, 2, 3, 10)                                                                    # what he catches his eels with
h.lay(4140, 2, 3, 2, 6); h.shut((2, 6), (3, 6))                                             # the cot
h.lay(4118, 2, 2, 3, 3); h.rows(5, 3, (3446,), (3454,))                                                 # the mirror
h.rows(6, 4, (4492,), (4500,)); h.at(4537, (6, 4))                                          # his supper, and it's still there
h.lay(2440, 4, 3, 7, 2)
h.lay(2284, 3, 3, 11, 4)                                                                    # the stair
h.rows(14, 6, (4822,), (4830,)); h.rows(14, 8, (4822,), (4830,)); h.rows(13, 9, (0,), (4822,), (4830,)); h.rows(14, 9, (4822,), (4830,))
h.at(3664, (10, 10), (11, 11), (12, 11))
h.lay(408, 3, 1, 6, 12)
h.life('MEOWTH', 2, 9, 'sleeps', face='down', why="in the gap at the end of the cot.  It isn't anybody's.  It's been told that, every winter")
if __name__ == '__main__': done(h)
