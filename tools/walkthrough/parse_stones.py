#!/usr/bin/env python3
"""Parse Mega Stones (design/MEGA_EVOLUTION.md) and Z-Crystals (design/Z_MOVES.md) to stones.json."""
import json
import re
from paths import repo, tmp


def clean_prose(s):
    # Ensure 100% Pokemon-world soul (no accidental firearm phrasing from older notes)
    return s.replace('shot-out lamps', 'shattered lamps')


def main():
    rows = []
    t = open(repo('design', 'MEGA_EVOLUTION.md'), encoding='utf-8').read()
    sec = t.split('### 5.1', 1)[1].split('### 5.2', 1)[0]
    for line in sec.splitlines():
        if not line.startswith('|') or line.startswith('| Badges') or line.startswith('|---'):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        b = re.sub(r'\*', '', c[0])
        m = re.search(r'\((\d+)\)\s*$', c[3])
        rows.append({
            'kind': 'stone',
            'badges': int(b),
            'item': re.sub(r'\*|\(\+.*?\)', '', c[1]).strip(),
            'mega': c[2],
            'where': clean_prose(c[3]),
            'map': int(m.group(1)) if m else None,
            'how': clean_prose(c[4]),
        })

    z = open(repo('design', 'Z_MOVES.md'), encoding='utf-8').read()
    for line in z.splitlines():
        m = re.match(r'^\| \**(\d+)\** (?:\(post-game\) )?\| (.+?) \| (.+?) \| (.+?) \|$', line)
        if m and 'Z' in m.group(2):
            mm = re.search(r'\((\d+)\)\s*$', m.group(3))
            rows.append({
                'kind': 'crystal',
                'badges': int(m.group(1)),
                'item': m.group(2).strip('* '),
                'where': clean_prose(m.group(3)),
                'map': int(mm.group(1)) if mm else None,
                'how': clean_prose(m.group(4)),
            })

    json.dump(rows, open(tmp('stones.json'), 'w', encoding='utf-8'), indent=1)
    print('stones.json: total =', len(rows),
          'stones =', sum(1 for r in rows if r['kind'] == 'stone'),
          'crystals =', sum(1 for r in rows if r['kind'] == 'crystal'))


if __name__ == '__main__':
    main()
