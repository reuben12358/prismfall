"""The Hale Farmhouse (523), Windfall Row.
WHOSE          The Hales'.  Wenna feeds people, Hale minds the apples, and the end of the kitchen with the jungle in it is Juno's.
THIS MORNING   Forty-one tarts.
WHAT THEY'D RATHER YOU DIDN'T SEE   It's only ever three of them at the table.
THE SHAPE      One long white kitchen with the yard door in the bottom of it, and Juno's corner through an arch at the end.
THE THING      Tarts.  On the counter, on the sill, on the chest, on top of the books.  The only thing in the house without a tart on it is the table, because that's for people.  Six chairs.
WHO ELSE       An Applin, in with the apples.  Nobody's had the heart.  (The Skiddo's in the story.)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.inside34 import *
W, H = 21, 17
f = plan(W, H)
box(f, 'k', 2, 5, 13, 11); box(f, 'b', 8, 12, 14, 13)                                       # the kitchen, and the back kitchen, where the yard comes in
box(f, 'j', 15, 5, 18, 9); box(f, 'j', 14, 8, 14, 9)                                        # Juno's
h = Inside(W, H); h.room(f, dict(k=(WHITEBRICK, 495, 3), b=(WHITEBRICK, 512, 3), j=(WHITEBRICK, 506, 3)), WHITEBRICK)
TART = 4541
# ---- the baking end
h.rows(2, 4, (2470, 2464), (2478, 2472)); h.rows(4, 4, (2609, 2610), (2617, 2618))
h.lay(2043, 3, 2, 4, 2); h.at(2028, (9, 3))
h.at(TART, (4, 4), (5, 4), (5, 3), (4, 3))
# ---- the table.  Two each side and one at each end
h.lay(4440, 3, 3, 8, 6)
h.rows(8, 9, (2607,)); h.rows(10, 9, (2607,)); h.rows(7, 5, (3508,), (3516,)); h.rows(7, 6, (3508,), (3516,)); h.rows(11, 5, (3548,), (3556,)); h.rows(11, 6, (3548,), (3556,))
# ---- her packets, up where she can see them, and what came up
h.lay(3322, 2, 2, 11, 3); h.at(2616, (11, 5))
h.lay(4624, 2, 2, 12, 4)
h.at(TART, (13, 4))
# ---- the apples, the milk, the boots end
h.rows(2, 7, (4164, 4165), (4172, 4173), (4180, 4181)); h.lay(5584, 3, 2, 2, 10); h.at(TART, (2, 10), (4, 10)); h.rows(5, 10, (3544, 3545), (3552, 3553)); h.at(TART, (5, 10), (6, 10), (5, 11), (6, 11)); h.at(3683, (2, 6))
h.rows(13, 12, (2267,), (2275,)); h.rows(14, 12, (3667,), (3675,)); h.at(TART, (13, 12)); h.at(3683, (8, 13)); h.at(4101, (8, 12))
# ---- Juno's
h.rows(16, 5, (4142, 4143), (4150, 4151), (4158, 4159)); h.rows(15, 4, (5422,), (5430,), (5438,)); h.rows(18, 4, (4085,), (4093,)); h.rows(18, 6, (5415,), (5423,)); h.rows(17, 8, (5446, 5447), (5454, 5455)); h.at(5566, (15, 9)); h.rows(16, 2, (2086, 2087), (2094, 2095))
# ---- the way in
h.lay(408, 3, 1, 9, 13)
h.life('APPLIN', 2, 8, 'flies', [(2, 8)], face='right', why="is in with the apples.  Everybody knows.  Nobody's had the heart")
h.life('COMBEE', 16, 9, 'flies', [(16, 9), (17, 8), (15, 8)], face='right', why="came in after Juno's flowers in April and hasn't found the way out, or hasn't looked")
if __name__ == '__main__': done(h)
