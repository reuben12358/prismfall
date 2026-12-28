"""The Gloamwood (860).  The idea: it's a dark house with lit rooms.  The wood's solid and the clearings are round, one thing in each and lanterns at its door, and the paths between them
are only as wide as you are; the biggest room is the Great Tree's.  0 the low rooms, 4 the middle, 8 the high."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
COVER = '''
0-63| 0 #*108
'''
KEY = dict(f=[4939, 4941, 5639], w='nt_reed1', v='tg_violet', p='tg_pink')
WAIVE = {(56, 20)}
h = Sketch(108, 64, 53, rock('violet') if 0 else rock('slate'), "0-63| 0", COVER, KEY, wood=['nt_tree_blue', 'nt_tree_blue', 'nt_tree_blue', 'nt_tree_purp'], water=('auto', 'Still water', 'rejuvenation'), roads=[('auto', 'DirtDark', 'rejuvenation')], steps='slate')
Y, X = np.mgrid[0:64, 0:108]
def scarp(top, n, *runs):
    for i in range(n): h.level(top - i, *[(max(0, a - i), min(107, b + i), y + i) for a, b, y in runs])
scarp(4, 4, (0, 24, 38), (25, 66, 41), (67, 107, 40)); scarp(8, 4, (0, 26, 22), (27, 60, 20), (61, 107, 20)); h.settle()
def room(cx, cy, rx, ry):
    m = ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1; h.wild &= ~m; h.cleared |= m
def way(*pts, w=1):
    """a path one person wide, and its own trodden middle"""
    m = np.zeros((64, 108), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): m[min(y0, y1):max(y0, y1) + w + 1, min(x0, x1):max(x0, x1) + w + 1] = True
    h.road(('auto', 'DirtDark', 'rejuvenation'), m); c = ND.binary_dilation(m, np.ones((3, 3))); h.wild &= ~c; h.cleared |= c
room(70, 14, 9, 5); room(56, 13, 10, 5.5); room(42, 13, 7, 4.5); room(95, 13, 8, 6); room(26, 11, 7, 4); room(8, 13, 6, 5); room(16, 20, 6.5, 3.6); room(56, 18, 4, 4.4); room(66, 7, 2.6, 2.6)                            # the high rooms
room(74, 30, 13, 5.5); room(52, 32, 11, 5.5); room(29, 33, 8, 4.5); room(45, 37, 5, 4); room(58, 27.5, 7, 3.4); room(47, 29, 5, 3.6)                                                                                     # the middle ones
room(82, 48, 12, 4.8); room(97, 51, 8, 5.5); room(62, 51, 9, 4.5); room(52, 55, 6, 6); room(18, 48, 9, 4.8); room(10, 58, 6, 4.5); room(101, 53, 6, 4)                       # and the low
way((69, 0), (69, 20), w=3); way((36, 13), (86, 13), w=2); way((12, 12), (36, 12)); way((8, 14), (8, 18), (14, 18)); way((69, 23), (69, 31), w=3); way((42, 32), (69, 32), w=2); way((30, 32), (42, 32)); way((30, 33), (30, 48), w=2)
way((74, 32), (74, 48), w=3); way((56, 48), (90, 48), w=2); way((90, 46), (107, 46), w=4); way((22, 48), (30, 48), w=2); way((12, 50), (12, 57)); way((52, 50), (56, 50), w=2); way((45, 34), (45, 37)); way((75, 34), (75, 38)) if 0 else None; way((97, 50), (102, 54)) if 0 else None
h.level(8, (62, 78, 20)); h.settle(); h.wild &= h.ht % 4 == 0
pond = ((X - 52.5) / 5.5) ** 2 + ((Y - 32.5) / 3.6) ** 2 <= 1; pond = ND.binary_opening(pond, np.ones((3, 3))); h.wet |= pond
h.flight(69, 20, 4, 4, 'slate'); h.flight(74, 40, 4, 4, 'slate'); h.flight(30, 41, 3, 4, 'slate'); h.planks(45, 32, 60, 34, 'pier')
h.put('pf_g_elder', 50, 1)
HUNG = []
def lit(cx, cy, rx, ry, *skip):
    """lanterns round a room"""
    for a in (30, 150, 210, 330):
        x, y = int(round(cx + (rx - 1.5) * np.cos(np.radians(a)))), int(round(cy - (ry - 1.5) * np.sin(np.radians(a)))) - 2
        if (a not in skip) and h.ht[y + 2, x] % 4 == 0 and not h.wet[y + 2, x] and all(abs(x - u) + abs(y - v) > 5 for u, v in HUNG): h.put('pf_wlamp', x, y); HUNG.append((x, y))
lit(70, 14, 9, 5); lit(42, 13, 7, 4.5); lit(95, 13, 8, 6); lit(26, 11, 7, 4); lit(8, 13, 6, 5); lit(74, 30, 13, 5.5); lit(29, 33, 8, 4.5); lit(82, 48, 12, 4.8); lit(97, 51, 8, 5.5); lit(62, 51, 9, 4.5, 30); lit(18, 48, 9, 4.8); lit(10, 58, 6, 4.5)
def bed(x0, y0, w, n, key):
    for y in range(y0, y0 + n):
        for x in range(x0, x0 + w): h.wild[y, x] or h.put(KEY[key], x, y)
for b in ((92, 15, 5, 3, 'v'), (24, 13, 5, 2, 'p'), (4, 10, 4, 2, 'v'), (79, 31, 6, 3, 'p'), (24, 34, 5, 3, 'v'), (84, 50, 6, 2, 'v'), (12, 45, 5, 2, 'p'), (62, 53, 6, 2, 'v'), (62, 28, 5, 3, 'v'), (100, 47, 4, 1, 'p') if 0 else (92, 53, 4, 2, 'p')): bed(*b)
for n, x, y in (('pf_signpost', 66, 6), ('pf_signpost', 41, 33), ('pf_signpost', 90, 50), ('pf_shrine', 56, 13) if 0 else ('pf_shrine', 14, 45), ('fw_stone', 93, 52), ('fw_stone', 5, 10) if 0 else ('fw_stone', 40, 10), ('sh_campfire', 48, 52), ('nt_log', 66, 50), ('nt_log', 14, 21), ('nt_stump_big', 92, 9), ('nt_stump_big', 6, 54), ('pf_stonebench', 72, 11), ('pf_stonebench', 80, 28), ('hb_boat1', 54, 31) if 0 else ('hb_boat2', 49, 30), ('x_boulder_violet', 100, 11), ('x_boulder_violet', 30, 9), ('x_boulder_violet', 24, 30), ('x_boulder_violet', 88, 46), ('x_boulder_violet', 100, 54), ('x_boulder_violet', 21, 50), ('x_boulder_violet', 13, 59), ('x_boulder_violet', 64, 15), ('x_boulder_violet', 46, 15)): h.put(n, x, y)
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
