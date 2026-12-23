#!/usr/bin/env python3
"""Who speaks in a new-story scene without being on the map? (Claude, 2026-12-23)

For every "RB ..." event with a scene in it: each speaker (the name before the colon) needs somebody on that map who is
them: an event with their name in its name, or their own sprite. The phone, a radio and voices from outside the frame are
in ELSEWHERE, by map.

    python3 -I tools/audit/nobody_there.py [--check]"""
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ELSEWHERE = {                                                    # map: speakers who are only heard
}
SAY = re.compile(r'^(?:\\pf\[(\w+)[^\]]*\])?([^:\\\[\]]{2,40}): ')


def lines(cmds):
    for c in cmds or []:
        if isinstance(c, str): yield c
        elif isinstance(c, dict):
            for k in ('then', 'else'):
                if isinstance(c.get(k), list): yield from lines(c[k])
            for b in c.get('branches') or []: yield from lines(b)


def key(s): return re.sub(r'[^a-z]', '', s.lower().replace('commander', '').replace('warden', '').replace('dr.', '').replace('director', '').replace('champion', '').replace('captain', ''))


def main():
    out, scenes = [], 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        for d in yaml.load_all(open(f, encoding='utf-8'), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
            evs = (d or {}).get('events') or []
            here = set()
            for e in evs:
                here.add(key(str(e.get('name') or '')))
                for p in e.get('pages') or [e]:
                    g = (p.get('graphic') or {}) if isinstance(p, dict) else {}
                    if isinstance(g, dict) and g.get('sprite'): here.add(key(str(g['sprite'])))
                    elif isinstance(p, dict) and p.get('sprite'): here.add(key(str(p['sprite'])))
            seen = {}
            for e in evs:
                n = str(e.get('name') or '')
                if not n.startswith('RB '): continue
                for p in e.get('pages') or []:
                    said = [m for m in (SAY.match(t) for t in lines(p.get('commands') if isinstance(p, dict) else [])) if m]
                    if len(said) < 2: continue
                    scenes += 1
                    for m in said:
                        who = m.group(2).strip()
                        ks = {key(who), key(m.group(1) or '')} - {''}
                        if any(k in h for k in ks for h in here) or who in ELSEWHERE.get(d['id'], ()): continue
                        seen.setdefault(who, [n, m.string[:90], 0])[2] += 1
            for who, (n, first, c) in seen.items(): out.append((d['id'], d.get('name'), who, n, c, first))
    for r in out: print('map %s %s: %s speaks and is nowhere on it (%s, %d lines): %s' % r)
    print('%d scenes, %d speakers who are not there' % (scenes, len(out)))
    return 1 if out and '--check' in sys.argv else 0


if __name__ == '__main__':
    sys.exit(main())
