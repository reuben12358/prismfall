"""The Lumen Spire, the Service Shafts (940).
WHO BUILT IT   Nobody who was asked about it.
WHAT IT'S FOR  Getting things up and down the Spire where you won't see them.
THE BIG THING  It's the building cut in half, like a doll's house: four floors, one on top of another, and each one's the back of something you've seen the front of.  The bins and the boiler, under the lobby.  The kitchen, under the party.
               The post room, under the gallery.  And the safe, where the Director is.
THE PLAN       The puzzle's.  Four floors that don't join up, and four lifts.
WHAT STAYED    Every square you can stand on and every one you can't: fifteen across and three down, four times (four down at the bottom), the step up to the lockbox, and the door.
The same house as 185, 186, 198, 983, 951, 952 and 199."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 26
WAIVE = ((9, 22),) + tuple((x, y) for y in range(3, 17) for x in range(3, 18))              # the plaque's a board on legs now, and you read it from beside it; and the top three floors, which you get to by lift, and the proof only starts at the door (tools/ways.py starts at every lift)
f = plan(W, H)
box(f, 'd', 3, 4, 17, 6); box(f, 'd', 11, 3, 13, 3)                                         # the safe
box(f, 'c', 3, 9, 17, 11)                                                                   # the post
box(f, 'b', 3, 14, 17, 16)                                                                  # the kitchen
box(f, 'a', 3, 19, 17, 22); box(f, 'a', 9, 23, 11, 24)                                      # the bins
h = Inside(W, H); h.room(f, dict(a=(SLATE, 497), b=(WHITEBRICK, 483), c=(BEIGE, 512), d=(STEEL, 496)), STEEL)
def lift(x, y): h.lay(7101, 3, 2, x - 1, y - 2)                                             # a door in the wall over each of them
lift(5, 19); lift(15, 19); lift(5, 14); lift(8, 14); lift(8, 9); lift(12, 9); lift(15, 4)
# ================================ THE BINS
h.lay(3011, 3, 3, 10, 17); h.at(3016, (9, 18))                                              # the boiler, and the tap nobody's to touch
h.rows(7, 18, (3073, 3073), (3081, 3081)); h.at(3080, (9, 19), (8, 20))                     # the bins, and what wouldn't go in
h.lay(2820, 1, 2, 17, 18); h.rows(3, 18, (2267,), (2275,)); h.at(2278, (3, 20))             # lockers; what the lilies came in
h.rows(17, 21, (4870,), (4878,)); h.rows(12, 21, (4864,), (4872,)); h.rows(9, 21, (4887,), (4888,))
# ================================ THE KITCHEN.  A hundred and forty covers, and it all goes up in a lift that holds six
h.lay(2440, 4, 3, 11, 12); h.rows(15, 13, (2446,), (2454,)); h.rows(16, 13, (2446,), (2454,))
h.lay(7784, 3, 1, 11, 16); h.at(4541, (11, 16)); h.at(4549, (12, 16)); h.at(4537, (13, 16)); h.at(2029, (10, 12)); h.at(3455, (3, 13)); h.at(2277, (3, 14)); h.at(2276, (3, 15))
# ================================ THE POST
h.lay(4240, 3, 3, 3, 7); h.lay(2396, 3, 3, 14, 7); h.rows(4, 10, (4865, 4866), (4873, 4874)); h.rows(10, 10, (2267,), (2275,)); h.at(3332, (10, 8)); h.at(3333, (6, 8)); h.at(2276, (15, 10), (14, 10)); h.at(2028, (10, 7))
# ================================ THE SAFE
h.lay(6485, 2, 3, 3, 2); h.lay(6485, 2, 3, 5, 2); h.lay(8253, 3, 2, 7, 3); h.lay(4034, 2, 2, 7, 5); h.at(3426, (9, 6)); h.at(2027, (10, 2)); h.at(4541, (4, 6))
# ================================ who's here
h.life('GRIMER', 13, 20, face='left', turns=False, why="is the drain.  Or it's in the drain.  Nobody's gone to see")
h.life('GREEDENT', 10, 14, face='right', why="was sent down to fetch the cheese")
h.life('PELIPPER', 6, 10, face='left', why="does the post room.  It's got a bigger mouth than the sack has")
h.life('KLEFKI', 13, 5, 'flies', [(13, 5)], face='left', why="has the key to the lockbox, and won't say which one it is")
if __name__ == '__main__': done(h)
