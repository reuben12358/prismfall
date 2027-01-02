"""Ferrow Lighthouse, the top of it (106), Ferrow's Landing.
WHOSE          Hers.  Thirty winters, and nobody's allowed to touch the brass.
THIS MORNING   The brass, then the glass, then the brass again, because of the salt.
WHAT SHE'D RATHER YOU DIDN'T SEE   She's asleep in that chair by six.
THE SHAPE      Round, and all window, with the lamp in the middle and the walk outside it.
THE THING      The sea.  It's the whole way round you, and it's a long way down.  "Take your look at the strait, that's all anybody climbs up here for."
WHO ELSE       A Wingull, outside, on the rail.  It knows when she has her lunch."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 20, 15
WAIVE = ((1, 5),)                                                                           # open before, and nothing ever stood on it
f = plan(W, H)
for y, a, b in ((4, 4, 8), (5, 2, 10), (6, 2, 10), (7, 2, 10), (8, 2, 10), (9, 2, 10), (10, 3, 9)): box(f, 'r', a, y, b, y)
def glass(x, y, j, n): return (1974 if j == 0 else 1966) + x % 2
h = Inside(W, H); h.room(f, dict(r=(glass, 496)), BLUESTEEL)
# ---- the strait
for y in range(H):
    for x in range(W):
        if h.base[0, y, x] == BLUESTEEL + 9: h.base[0, y, x] = 48
# ---- the walk round the outside: an iron tread, a rail each side, and nothing under it
h.rows(0, 0, (4321, 4322, 4323, 4323, 4325, 4325, 4323, 4325, 4323, 4325, 4325, 4368, 4369, 4370), (4329, 4330, 4331, 0, 0, 0, 0, 0, 0, 0, 4352, 4376, 4377, 4378))
h.rows(0, 2, (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4268, 4269), (4289, 4290), (4297, 4298), (4305, 4306))
h.rows(11, 2, (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4267, 4268, 4269), (4363, 4364, 4365), (4371, 4372, 4373), (4379, 4380, 4381))
h.rows(2, 12, (4338, 4337, 4337, 4337, 4337, 4337, 4337, 4337, 4337), (4345, 4346, 4344, 4345, 4346, 4344, 4345, 4346, 4345), (4353, 4354, 4352, 4353, 4354, 4352, 4353, 4354, 4353))
h.floor(BLUESTEEL + 9, *[(x, 12) for x in range(3, 10)])
h.open[0, 0:4] = True                                                                      # where the scene keeps its own squares; nobody can get out there
# ---- the lamp
h.lay(5301, 3, 4, 5, 3)
h.rows(7, 6, (3508,), (3516,))                                                              # her chair
h.at(465, (4, 9))
h.rows(2, 3, (4492,), (4500,)); h.at(4795, (2, 3))                                          # the wireless
h.rows(10, 6, (6070,), (6078,)); h.at(3683, (9, 9)); h.rows(9, 4, (0,), (4822,), (4830,))
h.life('WINGULL', 13, 9, 'flies', [(13, 9)], face='left', turns=False, why="on the rail, looking in.  It knows when she has her lunch")
h.life('PELIPPER', 15, 4, 'flies', [(18, 2), (16, 10), (19, 12), (15, 4)], face='down', why="going round the light, which it does all day.  Nobody's told it")
if __name__ == '__main__': done(h)
