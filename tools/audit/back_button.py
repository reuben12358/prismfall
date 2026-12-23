#!/usr/bin/env python3
"""What the Back button does in the new story's choice boxes ("RB ..." events in mapgen/specs).

RPG Maker's Show Choices counts the cancel option from 1 (0: Back does nothing). A box where Back picks the FIRST option
says yes for a player who was trying to leave, so none may. And a box whose every answer is a story decision that can't be
taken back (pf_choose in each branch) has to be answered: Back does nothing there.

    python3 -I tools/audit/back_button.py [--check]"""
import glob
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def boxes(cmds):
    for c in cmds or []:
        if not isinstance(c, dict): continue
        if 'choices' in c:
            yield c
            for b in c.get('branches') or []: yield from boxes(b)
        for k in ('then', 'else'):
            if isinstance(c.get(k), list): yield from boxes(c[k])


def main():
    bad, n = [], 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        for d in yaml.load_all(open(f, encoding='utf-8'), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
            for e in (d or {}).get('events') or []:
                if not str(e.get('name') or '').startswith('RB '): continue
                for p in e.get('pages') or []:
                    for c in boxes(p.get('commands')):
                        n += 1
                        opts, back = c['choices'], c.get('cancel', len(c['choices']))
                        if len(opts) > 1 and back == 1: bad.append((d['id'], e['name'], 'Back picks "%s"' % opts[0]))
                        elif back > len(opts): bad.append((d['id'], e['name'], 'Back picks an answer that is not there (%d of %d)' % (back, len(opts))))
                        elif back and len(opts) > 1 and all('pf_choose(' in str(b) for b in c.get('branches') or []):
                            bad.append((d['id'], e['name'], 'a decision for good, and Back makes it: "%s"' % opts[back - 1]))
    for b in bad: print('  %d  %s: %s' % b)
    print('back_button: %d choice boxes, %d wrong' % (n, len(bad)))
    return 1 if bad and '--check' in sys.argv else 0


if __name__ == '__main__':
    sys.exit(main())
