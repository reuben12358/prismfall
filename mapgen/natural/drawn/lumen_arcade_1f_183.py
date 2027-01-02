"""The Lumen Arcade, 1F (183).
WHOSE          A floor manager who'll sell you anything with a plug on it.
THIS MORNING   Switched on one thing too many.
WHAT HE'D RATHER YOU DIDN'T SEE   The socket.  There's only the one.
THE SHAPE      A long low shop with its back wall full.
THE THING      A wall of televisions, all on, all showing the same bit of blue, and somebody in three of them looking back at you.
WHO ELSE       The three Rotom are the story's.  A Plusle and a Minun have got the sofa: they were on offer, and they've been on offer since the spring."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 12
f = plan(W, H)
box(f, 's', 1, 3, 15, 7); box(f, 's', 16, 4, 19, 8); box(f, 's', 3, 8, 5, 8); box(f, 's', 8, 8, 15, 10)
h = Inside(W, H); h.room(f, dict(s=(WHITEPANEL, lambda x, y: 7737 + x % 2 + 8 * (y % 2))), SLATE, 3)
# ================================ THE WALL.  Four up, and two down, and one that's gone.  The two at the bottom aren't showing what the rest are showing
h.lay(3645, 3, 2, 4, 0); h.lay(3645, 3, 2, 7, 0); h.lay(3645, 3, 2, 10, 0); h.lay(3634, 3, 2, 13, 0)
h.lay(5144, 3, 2, 5, 2); h.lay(5144, 3, 2, 9, 2); h.rows(8, 2, (4588,), (4596,)); h.rows(12, 2, (4588,), (4596,)); h.at(4595, (4, 3))
# ---- what'll keep things cold, and what'll cook them
h.rows(13, 2, (3505, 3507), (3513, 3515)); h.rows(15, 2, (3507,), (3515,))
# ---- and where it's all plugged in
h.at(4854, (16, 3)); h.at(3447, (18, 2)); h.at(2029, (19, 2))
# ================================ THE TILL
h.rows(3, 2, (7227,), (7235,)); h.rows(2, 4, (7241, 7243)); h.rows(1, 1, (2342, 2343), (2350, 2351)); h.at(2027, (3, 1))
# ================================ THE SOFA.  It's for trying the televisions from
h.lay(3587, 4, 2, 8, 6); h.at(4537, (12, 7)); h.at(4544, (7, 7))
# ================================ THE MACHINES, back to back with the sofa; and forty more of everything
h.rows(8, 8, (7363, 7459, 7363), (7371, 7467, 7371)); h.lay(4136, 4, 3, 12, 8); h.at(2276, (11, 10))
h.lay(408, 3, 1, 3, 8)
# ================================ THE WAY UP
h.lay(7283, 2, 3, 18, 5)
h.life('PLUSLE', 9, 6, 'flies', [(9, 6)], face='up', why="is on offer, with the other one.  They're watching the left-hand set")
h.life('MINUN', 10, 6, 'flies', [(10, 6)], face='up', why="is on offer, with the other one.  They can't agree about the right-hand set")
if __name__ == '__main__': done(h)
