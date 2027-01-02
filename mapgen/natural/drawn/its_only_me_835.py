"""It's Only Me (835): the ladder down the hole in the violet grass, on the Noonless Road.
What it is: somewhere with one light in it.
What's happened since: up on the road every shadow's the same length and they all point the same way, and that's the law.  Down here there's only the one lamp, and nobody's told it the law, and if you stand close to it you can be anything.
The big thing: it's got horns.  It's as high as the cave and as wide, with its arms up, and eyes, and teeth, and it's coming down the floor at you.
Who's here: the Noonless Chandelure, who's holding very still.  In front of it, with its arms up, a Phantump.  It's only him.  He'd no idea, he can't see it from there.  Everybody who came down for a quiet evening's behind a bench: a Mimikyu, a Houndstone,
a Gourgeist, a Dusclops with a Misdreavus on its lap.  A Sinistea's gone back in its cup.
0 all of it.
Where things are: the candy's under a bench, where somebody was; the elixir's in the crook of its arm; the beak's on the floor behind the Houndstone, who'd like it back but not now."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
NAME = "It's Only Me"
W, H = 34, 26; P1 = K.P1
MOVED = {(6, 10): (4, 17), (23, 7): (28, 11), (11, 8): (30, 17), (8, 12): (17, 20)}
A = lambda *p: Canvas(W, H, '.').area('#', *p); d = Canvas(W, H, '#')
room = A((2, 8), (5, 5), (11, 4), (23, 4), (29, 5), (32, 8), (32, 16), (29, 19), (22, 20), (20, 21), (20, 24), (15, 24), (15, 21), (12, 20), (5, 19), (2, 16))
d.g[room] = '.'; floor = d.g == '.'
# ---- what the lamp throws, and what's standing in it.  o is where the light comes through
fan = A((2, 4), (32, 4), (32, 14), (26, 19), (20, 21), (15, 21), (9, 19), (2, 14)) & room
IT = {4:  '           #          #',
      5:  '           ##        ##',
      6:  '           ###      ###',
      7:  '     #  #  ############  #  #',
      8:  '     ## ## ############ ## ##',
      9:  '     ##### ############ #####',
      10: '      ###  #oo######oo#  ###',
      11: '      ###  #oo######oo#  ###',
      12: '      #### ############ ####',
      13: '      ######################',
      14: '       ####oooooooooooo####',
      15: '       ####o#oo#oo#oo#o####',
      16: '          ##############',
      17: '             ########',
      18: '               ####'}
beast = np.zeros((H, W), bool)
for y, r in IT.items():
    for x, c in enumerate(r): beast[y, x] = c == '#'
light = fan & ~beast
h = Sketch(W, H, 57, rock('night'), "0-25| 0", d.text(), {}, steps='night', shade='n', hedge='night', ground=[[P1('L_f1'), P1('L_f3')], [P1('L_f0'), P1('L_f2')]], ease=False)
far = ND.distance_transform_cdt(np.pad(~floor, 1, mode='edge'), 'chessboard')[1:-1, 1:-1]
h.ht = np.where(floor, 0, np.minimum(far, 3)); h.settle(); h.ridges = True; h.wild[:] = False; h.rocky = ~floor
def late(L, was=h.late):
    for y, x in np.argwhere(~floor & (far > 3)): L[0, y, x], L[1, y, x] = P1('L_m%d%s' % (min(3, int(far[y, x]) - 4), 'ab'[int((x * 3 + y * 5) % 7 < 3)])), 0
    q = shapes(light)
    for y, x in np.argwhere(light): L[1, y, x] = L[1, y, x] or P1('L_floorpatch_%02d' % q[y, x])
    was(L)
h.late = late
h.raws += [(1, 17, 22, P1('cv_ladder_q')), (1, 17, 23, P1('cv_ladder_q'))] + [(2, x, 23, 505) for x in range(15, 20)]
T = lambda n, *at: h.tile(n, *at); P = lambda *t: [h.put(*q) for q in t]; L = h.life
# ---- the benches, the right way round this morning
P(('pf_logbench', 3, 15), ('pf_logbench', 6, 16), ('pf_logbench', 26, 16), ('pf_logbench', 29, 15), ('cr_purple_e', 2, 11), ('cr_purple_t', 31, 9), ('hb_barrel', 22, 19)); T('cr_purple_c', (30, 7), (4, 7)); T('mn_table_s', (11, 18)); T('tg_violet', (2, 13), (2, 14), (31, 14), (31, 15), (31, 13)); T('L_rubble0', (21, 20), (12, 19), (29, 18)); T('L_rubble1', (16, 21), (8, 19))
L('PHANTUMP', 17, 18, face='up', turns=False, why="has got his arms up.  Can't see it from there.  Hasn't any idea")
L('MIMIKYU', 5, 17, face='right', turns=False, why="behind a bench.  Doesn't think much of the workmanship"); L('DUSCLOPS', 8, 18, face='left', turns=False, why="behind a bench, and has got hold of the Misdreavus"); L('MISDREAVUS', 7, 17, 'flies', [(7, 17)], face='right', turns=False, why="has got hold of the Dusclops")
L('HOUNDSTONE', 29, 16, face='left', turns=False, why="behind a bench.  Is a very big dog"); L('GOURGEIST', 26, 17, face='right', turns=False, why="behind a bench.  Was asked to sing, and is glad now she said no")
L('SINISTEA', 11, 18, 'flies', [(11, 18)], face='down', turns=False, why="has gone back in the cup")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
