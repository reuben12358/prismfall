#!/usr/bin/env python3
"""The Concordance Spire's facility on its desk (Claude, 2026-12-22).

Gemini's Spire lobby (493, layouts/crownhaven_finale.py) has a reception desk and a receptionist, both with one
menu: the three-bout streak, the Warden's Gauntlet and the record. The facility (plugins/Prismfall Core/064_Spire.rb)
puts its own menu first: Tower singles, Tower doubles, the Factory, records, rules, random fields, and "Other
challenges", which runs the desk's own menu exactly as Gemini wrote it:

    pf_spire_desk do
      <the desk's own script>
    end

Before the Festival ends (S160) the desk's own script runs as it always did (it has its own message for that).
Nothing else on the map changes. Re-runnable: a script already wrapped is left alone, so a second run changes nothing;
after Gemini's layout regenerates the spec, run this again.

    python3 -I layouts/story_zzz_spire.py && python3 -I build.py 493 --no-preview
"""
import copy
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'spire'
SPEC = '493_concordance_spire_lobby.yaml'
MAP = 493
DESKS = ('Challenge Reception Desk', 'Spire Receptionist')
HEAD = 'pf_spire_desk do\n'


def wrap(script):
    if script.startswith(HEAD):
        return script
    body = '\n'.join(('  ' + ln) if ln else ln for ln in script.split('\n'))
    return HEAD + body + '\nend'


def main():
    path = os.path.join(SL.HERE, 'specs', SPEC)
    doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == MAP)
    changed = 0
    for name in DESKS:
        e = next((e for e in doc.get('events') or [] if e.get('name') == name), None)
        if e is None:
            raise SystemExit('story_zzz_spire: no %r on map %d' % (name, MAP))
        pages = []
        for p in e['pages']:
            p = {k: v for k, v in copy.deepcopy(p).items() if k != 'story'}
            cmds = p.get('commands') or []
            if len(cmds) != 1 or not isinstance(cmds[0], dict) or 'script' not in cmds[0]:
                raise SystemExit('story_zzz_spire: %r is no longer one script (re-read the layout)' % name)
            p['commands'] = [{'script': wrap(cmds[0]['script'])}]
            pages.append(p)
        changed += SL.set_pages(SPEC, MAP, name, pages, tag=TAG)
    print('story_zzz_spire: %d desk event(s) %s' % (changed, 'wrapped' if changed else 'already wrapped'))


if __name__ == '__main__':
    main()
