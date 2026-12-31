"""Stormwatch Spire: the roof (746).
What it is: the last place on the Spire a person can stand.  The Spire itself doesn't stop there.
The big thing: the lamp.  Six storeys of lit glass come up through the west side of the roof and go straight on out of the top of the map, and everything else up here is plugged into the foot of it.
Who's here: Electabuzz.  When there's a storm they race each other up to whatever's likeliest to be hit, and tonight that's this.  One's won.  An Elekid's come up after them and got as far as the
bottom step.  The birds aren't flying, whatever the bird keeper says to them.  Two Magnemite have stuck to the lamp and seem happy with that.
The small places: the row of dials along the foot of the lamp; the booth, which is a desk and a camera and a red light, out in the rain; the altar deck, with the sun on it; the gantry, and the mail-ship that
came in this afternoon and isn't going out again till this stops; the hatch; and the town, a long way down, with its lights on."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from natural.sketch import *
W, H = 33, 31
h = Sketch(W, H, 60, rock('chalk'), "0-30| 0", "0-30| 0 .*33", {}, water=('auto', 'Still water', 'rejuvenation'), ground=K.STAMPS['lm_road0']['layers'][0][0][0], shade='.')
# ---- the letters.  Walls and edges go over the dark; floors go straight down
FLOOR = {'r': 'lm_road0', 'R': 'lm_road1', 'p': 'lm_pave1', 'q': 'lm_pave2', 'g': 'lm_grate', '-': 'lm_inlay_h', '|': 'lm_inlay_v', '+': 'lm_inlay_x', '/': 'lm_inlay_se', '\\': 'lm_inlay_sw', 'J': 'lm_inlay_nw', 'L': 'lm_inlay_ne',
         ' ': 'lm_deep0', '.': 'lm_deep1', ':': 'lm_deep4', ';': 'lm_deep2', ',': 'lm_nadir0', '"': 'lm_nadir1', '_': 'lm_nadir2', '=': 'lm_pave1', '<': 'lm_pave1', '>': 'lm_pave1'}
WALL = {'1': 'lmw_Nw', 'n': 'lmw_Nm', '2': 'lmw_Ne', 'w': 'lmw_W', 'e': 'lmw_E', '(': 'lmw_lipw', 'l': 'lmw_lipm', 'i': 'lmw_lipm1', ')': 'lmw_lipe', '[': 'lmw_facew', 'f': 'lmw_facem', 'F': 'lmw_facem1', ']': 'lmw_facee',
        '{': 'lmw_basew', 'b': 'lmw_basem', '}': 'lmw_basee', '=': 'lm_stair_m', '<': 'lm_stair_l', '>': 'lm_stair_r'}
one = lambda n: next(t for l in K.STAMPS[n]['layers'] for r in l for t in r if t)
def at(y, x, s):
    for i, c in enumerate(s):
        h.raws.append((0, x + i, y, one(FLOOR.get(c, 'lm_deep0'))))
        for z in (1, 2): h.raws.append((z, x + i, y, one(WALL[c]) if z == 1 and c in WALL else 0))
# ---- the dark, and the town at the bottom of it
at(0, 0,  '      :         .        ;       '); at(1, 0,  '  .            .       :      .  '); at(2, 0,  '            ;             .      '); at(3, 0,  '.                        .    :  '); at(4, 0,  '   :                            .')
at(5, 0,  '                              .  '); at(6, 0,  ' .                           :   '); at(7, 0,  '                               . '); at(8, 0,  '                              ;  '); at(9, 0,  '_                         ,    _ ')
at(10, 0, ',"  :                    ,,"_  ,",'); at(11, 0, '",_ ,                   "_",, _",'); at(12, 0, ',_",,                   _,,"_ ",,'); at(13, 0, '_, ",                   ",,_,  ,"'); at(14, 0, '," _,                   ,_,",_ ,_')
at(15, 0, ', ,_"                   ,",_,," ,'); at(16, 0, '" ,,                         "_, '); at(17, 0, ',_ "                         ,",_'); at(18, 0, ',, "                         _,,"'); at(19, 0, '", ,                         , ,,')
at(20, 0, ', ,"                         "   '); at(21, 0, '_ ,,                         ,_",'); at(22, 0, ',",                          ,,,"'); at(23, 0, ',,,                          "_,,'); at(24, 0, '",, ,                        ,",,')
at(25, 0, ',_,                          _,, '); at(26, 0, ',," ,"  ,             , "    ,, "'); at(27, 0, '",,_  ,",             ,,"_,    _,'); at(28, 0, ',,",_,  "             ",,    ,"_,"'); at(29, 0, '_,,,,"_               ,   ,"_",,,'); at(30, 0, ',",_,,",               ,"_,,",,_"')
# ---- the altar deck, and the gantry off the side of it
at(2, 13, '1nnnnnnn2'); at(3, 12, '1pqpppqppp2'); at(4, 11, '1ppqppppqppnnnnn2')
at(5, 11, 'wqpppppppppqggggge'); at(6, 11, 'wpppppppppppggggge'); at(7, 11, 'wpqpppppppqp(lill)'); at(8, 11, 'wpppppppppqp{bbbb}'); at(9, 11, 'wqpppppppppqe'); at(10, 11, 'wppqp|ppqpppe'); at(11, 11, 'wpppq|ppppqpe')
at(12, 11, '(ll<===>lill)'); at(13, 11, '[ff<===>ffff]'); at(14, 11, '[Ff<===>ffff]'); at(15, 11, '{bb<===>bbbb}')
# ---- the roof
at(13, 24, 'nnnn2'); at(14, 24, 'rRrre'); at(15, 24, 'rrrRe'); at(16, 4, 'w      qpqpp|pqprrrRrr|re')
at(17, 4, 'w-----------+---------+re'); at(18, 4, 'wqpqpqpqpqpp|pqprrrRrr|re'); at(19, 4, 'wrrRrrrrrpgggggpprrrrrrRe'); at(20, 4, 'wrrrrRrrrpgggggpprRrrrrre'); at(21, 4, 'wrRrrrrrpqpqppqpprrrrrrre'); at(22, 4, 'wrrrrrrRrppppppppprRrrrre'); at(23, 4, 'wrrrRrrrrrppqpppqprrrrrRe')
at(24, 4, '(lill)rRrpppprrrre(llill)'); at(25, 4, '[ffff]rrrpqpprRrre[fFfff]'); at(26, 4, '{bbbb}(lilgggggli){bbbbb}')
at(27, 10, '[fFffffffFf]'); at(28, 10, '[ff      ff]'); at(29, 10, '[Ff      fF]'); at(30, 10, '[ff      ff]')
# ---- the lamp, going up past the top of the map, and more of it going down
G = K.STAMPS['lb_spire']['layers'][2]
def glass(x0, y0, y1, r):
    for y in range(y0, y1 + 1):
        for i in range(6): h.raws += [(0, x0 + i, y, one('lm_deep0')), (1, x0 + i, y, 0), (2, x0 + i, y, G[(r + y - y0) % 3][5 + i])]
glass(5, 0, 16, 1); glass(13, 28, 30, 0)
h.raws += [(0, 14 + i, 5 + j, 24395 + 5 * j + i) for j in range(5) for i in range(5)]
P = lambda *t: [h.put(n, x, y) for n, x, y in t]
# ---- what's plugged into it.  Two masts at the end of the strap, three generators with their backs to the wall
P(('lm_pylon', 26, 18), ('lm_pylon', 26, 12), ('lm_gen', 5, 20), ('lm_gen', 5, 22), ('lm_gen', 10, 23), ('lm_gearbox', 20, 9), ('lm_junction_on', 5, 18))
h.tile('lm_cable_h', (11, 5), (11, 8), (11, 9)); h.tile('lm_cables', (7, 21), (8, 22), (12, 20), (20, 18), (24, 20)); P(('lm_neonbolt', 20, 13))
# ---- the booth
P(('lm_monitors', 15, 19), ('lm_onair', 17, 19), ('lm_rack', 14, 19), ('lm_rack', 13, 19), ('lm_cam', 19, 23), ('lm_desk', 12, 22), ('lm_speaker', 19, 18))
# ---- the altar deck, and the ship
P(('lm_speaker', 12, 4), ('lm_arclamp', 21, 3), ('lm_airship', 27, 1), ('lm_bollard', 23, 5), ('lm_viewer', 12, 10), ('lm_railing_w', 24, 4), ('lm_railing_m', 25, 4), ('lm_railing_e', 26, 4))
L = h.life
L('ELECTABUZZ', 27, 6, 'stands', face='up', why="won: it's as high and as far out as you can get, and it's waiting"); L('ELECTABUZZ', 18, 14, 'walks', [(18, 14), (18, 11), (20, 11)], face='up', why='second'); L('ELECTABUZZ', 11, 20, 'walks', [(11, 20), (11, 17), (14, 17)], face='up', why='third, and still running')
L('ELEKID', 19, 16, 'stands', face='up', why='got as far as the bottom step')
L('MAGNEMITE', 3, 12, 'flies', [(3, 12), (3, 7)], why='stuck to the lamp, and happy with that'); L('MAGNEMITE', 11, 1, 'flies', [(11, 1), (11, 3)], why='the other one')
L('SWELLOW', 24, 15, 'stands', face='down', why="Peregrine's: not flying in that"); L('TAILLOW', 23, 16, 'stands', face='right', why="Peregrine's: nor is it"); L('UNFEZANT', 24, 19, 'stands', face='up', why="Peregrine's: nor is it")
if __name__ == '__main__': h.paint(); print(h.picture(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1), h.bad, h.deep)
