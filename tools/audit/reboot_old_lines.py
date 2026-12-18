#!/usr/bin/env python3
"""Lines a reboot save still shows that belong to the old story (Claude, 2026-12-18).

On a reboot save (S195) the old story's step variables never move, so an old event shows its first, unconditional
page for good. This lists the text on those pages that names something the reboot's Acts I-III do not have: the
Conclave and the Ironreach Open, the Pageant, the Mourner, the Sovereign, the Bleed, Kestrel, Voss, the Hollow.
"RB ..." events and events retired on reboot saves (Prismfall::Reboot::RETIRED) are left out.

    python3 -I tools/audit/reboot_old_lines.py              # Acts I-III maps (ids under 360, and the roads 500-759)
    python3 -I tools/audit/reboot_old_lines.py --maps 260,594,602
    python3 -I tools/audit/reboot_old_lines.py --words "Rowan|Thornguard"     # other words to look for

It reads text only; whether a line is wrong for the reboot is a writer's call (the Pageant may well be a Saltmere
custom in both stories). Found by the blind read of 2026-12-18 (design/REBOOT_ACTS23_PLAYTEST.md).
"""
import argparse
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reboot_leftovers import retired  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
WORDS = (r"Kestrel|Voss\b|Sovereign|the Hollow\b|Conclave|Ironreach Open|Mourner|the Bleed|Bleed[- ]|Understudy|"
         r"Pageant|Matriarch|Type: Null|Meridian built|the Shatter")


def texts(cmds):
    for c in cmds or []:
        if isinstance(c, str):
            yield c
        elif isinstance(c, dict):
            for k in ('then', 'else', 'commands'):
                yield from texts(c.get(k))
            if 'script' in c:
                yield from re.findall(r'_INTL\("((?:[^"\\]|\\.)*)"', str(c['script']))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--maps')
    ap.add_argument('--words')
    a = ap.parse_args()
    only = {int(x) for x in a.maps.split(',')} if a.maps else None
    words = re.compile(WORDS + ('|' + a.words if a.words else ''))
    ret = retired()
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        for m in yaml.safe_load_all(open(f, encoding='utf-8')):
            if not isinstance(m, dict) or 'id' not in m:
                continue
            mid = m['id']
            if only is not None and mid not in only:
                continue
            if only is None and not (mid < 360 or 500 <= mid < 760):
                continue
            for e in m.get('events') or []:
                name = str(e.get('name', ''))
                if name.startswith('RB ') or name in ret.get(mid, ()):
                    continue
                cand = []
                if e.get('pages'):
                    for p in e['pages']:
                        if not p.get('cond'):
                            cand += list(texts(p.get('commands')))
                else:
                    for k in ('text', 'intro', 'after'):
                        if isinstance(e.get(k), str):
                            cand.append(e[k])
                seen = set()
                for t in cand:
                    t = re.sub(r'\\+pf\[[^\]]*\]', '', t)
                    if words.search(t) and t not in seen:
                        seen.add(t)
                        n += 1
                        print('%4d %-26s %-30s %s' % (mid, str(m.get('name', ''))[:26], name[:30], t[:170]))
    print('%d line(s)' % n)


if __name__ == '__main__':
    main()
