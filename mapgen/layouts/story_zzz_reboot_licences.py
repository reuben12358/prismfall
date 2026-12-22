#!/usr/bin/env python3
"""Story layer (Claude, 2026-12-22): the field licences a story-reboot save can't get otherwise.

The guild's machine is the licence its working Pokemon answers to (plugins/Prismfall Core/068_FieldHelp.rb). Each one
must reach a reboot save. tools/harness/run_items.rb checks them all against the built maps; one did not:

  303 Rimeholt - Icewall Gate, Ice-Climber Halvor: TM100 Rock Climb waits on CH11_STEP >= 7, a step of the old
      story that a reboot save never sets. A reboot page between his first page and the old one gives it once the
      Sounding Badge (Anja, the tenth) is won, with his own lines. Before the badge he says what his first page says.

Re-runnable: the reboot page is tagged and found by its tag.
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAG = 'licences'


def halvor():
    path = os.path.join(HERE, 'specs', '303_rimeholt_icewall_gate.yaml')
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    import storylayer as SL
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != 303:
            continue
        e = next(e for e in doc['events'] if e.get('name') == 'Ice-Climber Halvor')
        pages = [p for p in e['pages'] if p.get('story') != TAG]
        first = pages[0]
        old = next(p for p in pages if any('pbReceiveItem(:TM100)' in str(c) for c in p.get('commands', [])))
        give_line = next(c for c in old['commands'] if isinstance(c, str))
        reboot = {
            'cond': {'switch': 195},
            'commands': [{'if': '$player.badge_count >= 10',
                          'then': [give_line, {'script': 'pbReceiveItem(:TM100)'}, {'selfswitch': ['A', True]}],
                          'else': copy.deepcopy(first['commands'])}],
            'graphic': copy.deepcopy(first.get('graphic')), 'move': first.get('move', 'fixed'),
            'trigger': first.get('trigger', 'action'), 'story': TAG}
        new = [pages[0], reboot] + pages[1:]
        if e['pages'] == new:
            return 0
        e['pages'] = new
        lines = chunk.split('\n')
        k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, doc['events'], i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return 1
    raise SystemExit('story_zzz_reboot_licences: no map 303')


if __name__ == '__main__':
    n = halvor()
    print('story_zzz_reboot_licences: %d event(s) changed (303)' % n)
