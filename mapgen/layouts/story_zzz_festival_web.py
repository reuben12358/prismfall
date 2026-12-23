#!/usr/bin/env python3
"""The Festival's four rounds are drawn by the web (Claude, 2026-12-23; plugins/Prismfall Core/082-084, design/FESTIVAL_WEB.md).

Reuben, 2026-12-23: "i want all choices to play a part in the decision of which people we fight for our rounds"; "no i dont like
harlan as a default champion, he can be the champion but him being a default final boss isnt something i like"; "I need an entire
complicated web system for this selection". On the Altar Stage (491) each round of story_reboot_ch19.py is now one call: who it
is, how they walk on and what they say are the plugin's. What stays the chapter's own: the healing, the walk back to the arena's
mouth, and the crowning with the floor splitting after it, whoever you beat for it. Harlan, on his bench the night before (495) and
from the dais as you walk in (491), says whether he's playing and how he is, by what you did at the throne (Ch12). (Talking to him on
the dais says it again, but the ring lies across the only way up to him: before the web nobody could ever hear his line there.)

Events added on 491, empty until the plugin moves them: the opponent, Zygarde beside the dais, and the two last pieces of it.

Run after story_reboot_ch19.py, in either order with story_zzz_eighteen.py and story_zzz_rival_memory.py. Running it again
changes nothing, and so does running it on a freshly re-run Chapter 19.

    python3 -I layouts/story_zzz_festival_web.py && python3 -I build.py 491 495 --no-preview
    Test: tools/harness/run_festival_web.rb
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, IF, page, ev
from story_reboot_ch19 import AT, BLACK, FADEIN, SETV, RUIN, TAG as CH19
from story_zzz_early_faces import spec_of

TAG = 'festival_web'
WEB = 'Prismfall::FestivalWeb'
RING, DAIS, BENCH = 'RB Festival ring', 'RB Harlan (Festival dais)', 'RB Harlan (Processional Plaza)'
LAST_ON_THE_BENCH = 'Whatever happens when that bell rings tomorrow'      # Chapter 19's own words: what he says goes before them


def says(where): return S('%s.lines(%s.harlan_says(:%s))' % (WEB, WEB, where))


def next_round(n):
    """Chapter 19's own way back to the arena's mouth, healed. Then the event ends: until 2026-12-23 it ran straight on into the
    next match, all four in one go, with no moment to save, change your team or say a word to Harlan. Step up when you're ready."""
    return [S('$player.heal_party'), SETV(n)] + BLACK + [{'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN + [{'exit': True}]


def ifs(cmds):
    for c in cmds or []:
        if isinstance(c, dict) and 'if' in c:
            yield c
            for k in ('then', 'else'): yield from ifs(c.get(k))


def rounds(cmds, seen):
    """each `$game_variables[168] == n` of the ring's scene becomes one call; the last keeps what follows the win"""
    for c in ifs(cmds):
        for n in (1, 2, 3, 4):
            if c['if'] != '$game_variables[168] == %d' % n: continue
            if n < 4: won = next_round(n + 1)
            else:
                final = [x for x in ifs(c['then']) if ':CHAMPION_HARLAN' in x['if'] or WEB + '.round(4)' in x['if']]
                if len(final) != 1: raise SystemExit('story_zzz_festival_web: %d fights in the final, not 1' % len(final))
                won = final[0]['then']
            c['then'] = [IF('%s.round(%d)' % (WEB, n), won)]
            seen.add(n)


def dais(cmds, seen):
    seen.add('dais')
    return [IF('!' + RUIN, [says('dais')])]


def bench(cmds, seen):
    out = []
    for c in cmds:
        if isinstance(c, dict):
            if c == says('bench'): continue                    # put back below
            c = dict(c, **{k: bench(c[k], seen) for k in ('then', 'else') if isinstance(c.get(k), list)})
        elif LAST_ON_THE_BENCH in c:
            out.append(says('bench')); seen.add('bench')
        out.append(c)
    return out


def patch(mid, fix, added=()):
    """Chapter 19's events on this map with `fix` applied, written back under its own tag, and ours beside them"""
    path = os.path.join(SL.HERE, 'specs', spec_of(mid))
    doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == mid)
    SL.patch(spec_of(mid), mid, [fix(e) for e in doc['events'] if e.get('story') == CH19], tag=CH19)
    if added: SL.patch(spec_of(mid), mid, list(added), tag=TAG)


def altar_stage():
    seen = set()

    def fix(e):
        if e['name'].startswith(RING):
            for p in e['pages']: rounds(p.get('commands'), seen)
        elif e['name'] == DAIS:
            e = dict(e, pages=[dict(p, commands=dais(p['commands'], seen)) if p.get('commands') else p for p in e['pages']])
        return e

    def there(sprite='', d='down', **kw): return page([], sprite, d, cond=AT(1), **kw)
    gone = page([], cond=AT(5))
    patch(491, fix, [
        ev('RB Festival opponent', (8, 14), page([]), there(through=True), gone),
        ev('RB Zygarde (Festival dais)', (13, 12), page([]), page([IF('!' + RUIN, [{'se': 'Cries/ZYGARDE'}])], 'Followers/ZYGARDE_1', 'down', cond=AT(1)), gone),
        ev('RB Zygarde piece W', (3, 12), page([]), there('Followers/ZYGARDE_1', 'right', opacity=0, through=True), gone),
        ev('RB Zygarde piece E', (21, 12), page([]), there('Followers/ZYGARDE_1', 'left', opacity=0, through=True), gone),
    ])
    if seen != {1, 2, 3, 4, 'dais'}: raise SystemExit('story_zzz_festival_web: 491 is not the shape it was: found %s' % sorted(map(str, seen)))


def plaza():
    seen = set()

    def fix(e):
        if e['name'] != BENCH: return e
        return dict(e, pages=[dict(p, commands=bench(p.get('commands') or [], seen)) for p in e['pages']])
    patch(495, fix)
    if seen != {'bench'}: raise SystemExit('story_zzz_festival_web: 495: no line has %r (did it change? then change it here)' % LAST_ON_THE_BENCH)


def main():
    altar_stage()
    plaza()
    print('story_zzz_festival_web: 491 (four rounds, the dais, 4 events), 495 (the bench)')


if __name__ == '__main__':
    main()
