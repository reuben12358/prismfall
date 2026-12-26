#!/usr/bin/env python3
"""Event Pokemon, wave 2, on the maps: gifts, eggs, statics and trades (Claude, 2026-12-20).

design/content/event_wave.yaml (tools/content/plan_events.py) says who gives what, where, and every line; the Pokemon
are registered in plugins/Prismfall Trials/145_EventMons_Wave.rb. Each event is "EW <name>" (a static: "EW static
<SPECIES>") and shows from its chapter on a story-reboot save (STORY_CHAPTER, V102). A giver or trader stays with a
closing line; a static is gone once caught or knocked out. Lines are Claude's, for Gemini to voice; sprites likewise.

    python3 -I layouts/story_zzz_event_wave.py && python3 -I build.py <its maps> --no-preview
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import N, CH, IF, SE, page, ev

TAG = 'event_wave'
SRC = os.path.join(os.path.dirname(SL.HERE), 'design', 'content', 'event_wave.yaml')


def ch(n): return {'var': ['STORY_CHAPTER', n]}


ITEM_NAMES = {'POTION': 'Potion', 'SUPERPOTION': 'Super Potion', 'HYPERPOTION': 'Hyper Potion', 'FULLHEAL': 'Full Heal'}


def gift(e):
    name, mon = e['name'], e['id']
    egg = e['kind'] == 'egg'
    take = [IF('pf_event_gift(:%s)' % mon, [N(name, e['taken']), {'selfswitch': ['A', True]}],
               [N(name, "You've no room for it. Come back when you do.")] if egg else None)]
    decline = e.get('decline') or "That's all right. I'll be here if you change your mind."
    offer = [CH(['Take the Egg.' if egg else 'Take it.', 'Not now.'], [take, [N(name, decline)]], cancel=1)]
    talk = [N(name, line) for line in e['intro']]
    cost = e.get('cost')
    if cost:
        # What it costs (2026-12-25, tools/content/plan_events.py): the giver says it, and the offer only follows when the
        # cost can be met (a fight always can: the offer is the fight). A cost paid is not asked for twice.
        line = e['cost_line'].replace('{item}', ITEM_NAMES.get(cost.get('item'), str(cost.get('item')).title())) \
                             .replace('{type}', str(cost.get('type', '')).title())
        talk += [IF('Prismfall::EventMons.cost_paid?(:%s)' % mon, [], [N(name, line)]), IF('pf_event_ready(:%s)' % mon, offer)]
    else:
        talk += offer
    return ev('EW ' + name, e['cell'], page([]), page(talk, e['sprite'], 'down', cond=ch(e['chapter'])),
              page([N(name, e['after'])], e['sprite'], 'down', cond={'self': 'A'}))


def trade(e):
    name, mon = e['name'], e['id']
    deal = [IF('pf_event_trade(:%s)' % mon, [N(name, e['done']), {'selfswitch': ['A', True]}])]
    talk = [N(name, line) for line in e['ask']] + [CH(['Trade.', 'No thanks.'], [deal, [N(name, e['refuse'])]], cancel=1)]
    return ev('EW ' + name, e['cell'], page([]), page(talk, e['sprite'], 'down', cond=ch(e['chapter'])),
              page([N(name, e['after'])], e['sprite'], 'down', cond={'self': 'A'}))


def static(e):
    # `quiet: true` in event_wave.yaml: no cry when you look at it (the Bisharp in the Hush, where nothing makes a sound)
    fight = ([] if e.get('quiet') else [SE('Cries/%s' % e['species'])]) + [e['look'],
             CH(['Approach it.', 'Leave it be.'],
                [[IF('[:won, :caught].include?(pf_event_battle(:%s))' % e['id'], [{'selfswitch': ['A', True]}])], []], cancel=1)]
    return ev('EW static ' + e['species'], e['cell'], page([]),
              page(fight, e['sprite'], 'down', cond=ch(e['chapter']), step=True), page([], cond={'self': 'A'}))


def stale():
    out = set()
    for f in glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml')):
        text = open(f, encoding='utf-8').read()
        if 'story: %s' % TAG not in text: continue
        for chunk in text.split('\n---\n'):
            m = re.search(r'^id: (\d+)', chunk, re.M)
            if m and 'story: %s' % TAG in chunk: out.add((int(m.group(1)), os.path.basename(f)))
    return out


def main():
    evs = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('events') or []
    by = {}
    for e in evs:
        make = {'gift': gift, 'egg': gift, 'trade': trade, 'static': static}[e['kind']]
        by.setdefault((e['map'], e['spec']), []).append(make(e))
    for key in stale():
        by.setdefault(key, [])
    for (mid, spec), out in sorted(by.items()):
        names = [x['name'] for x in out]
        if len(names) != len(set(names)): raise SystemExit('story_zzz_event_wave: two events share a name on %d' % mid)
        SL.patch(spec, mid, out, tag=TAG)
    print('story_zzz_event_wave: %d events on %d maps' % (len(evs), sum(1 for v in by.values() if v)))
    if '--maps' in sys.argv: print(' '.join(str(m) for m, _ in sorted(by)))


if __name__ == '__main__':
    main()
