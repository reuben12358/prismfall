#!/usr/bin/env python3
"""Parse pbs/encounters.txt and pbs/encounters_badgetiers.txt to enc.json."""
import collections
import json
import re
from paths import repo, tmp


def parse(path):
    data = collections.OrderedDict()
    cur = None
    typ = None
    for line in open(path, encoding='utf-8-sig'):
        s = line.split('#')[0].rstrip() if not line.lstrip().startswith('[') else line.rstrip()
        if not s.strip():
            continue
        m = re.match(r'\[(\d+)(?:,(\d+))?\]\s*(?:#\s*(.*))?', s.strip())
        if m:
            mid, ver, nm = int(m.group(1)), int(m.group(2) or 0), (m.group(3) or '').strip()
            cur = data.setdefault((mid, ver), {'name': nm, 'types': collections.OrderedDict()})
            typ = None
            continue
        t = s.strip()
        if re.match(r'^[A-Za-z]+(,\d+)?$', t):
            typ = t.split(',')[0]
            cur['types'].setdefault(typ, [])
            continue
        mm = re.match(r'^(\d+),(\w+),(\d+)(?:,(\d+))?$', t)
        if mm and typ:
            cur['types'][typ].append((int(mm.group(1)), mm.group(2), int(mm.group(3)), int(mm.group(4) or mm.group(3))))
    return data


def main():
    base = parse(repo('pbs', 'encounters.txt'))
    tiers = parse(repo('pbs', 'encounters_badgetiers.txt'))
    out = {
        'base': {'%d,%d' % k: v for k, v in base.items()},
        'tiers': {'%d,%d' % k: v for k, v in tiers.items()},
    }
    json.dump(out, open(tmp('enc.json'), 'w', encoding='utf-8'), indent=0)
    print('enc.json: base tables =', len(base), 'badge-tier tables =', len(tiers))


if __name__ == '__main__':
    main()
