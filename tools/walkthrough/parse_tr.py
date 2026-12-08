#!/usr/bin/env python3
"""Parse pbs/trainers.txt and pbs/trainers_trials.txt into trainers.json."""
import collections
import json
import os
import re
import sys
from paths import repo, tmp


def parse_file(path, secs):
    if not os.path.exists(path):
        return 0
    count = 0
    cur = None
    mon = None
    comment_before = []
    for line in open(path, encoding='utf-8-sig'):
        raw = line.rstrip('\n')
        if raw.startswith('#'):
            comment_before.append(raw[1:].strip())
            continue
        m = re.match(r'^\[([A-Z0-9_]+),([^,\]]+)(?:,(\d+))?\]', raw)
        if m:
            key = (m.group(1), m.group(2), int(m.group(3) or 0))
            cur = {
                'type': key[0],
                'name': key[1],
                'ver': key[2],
                'items': '',
                'mons': [],
                'comment': [c for c in comment_before if c and not set(c) <= set('-=')][-3:],
            }
            secs['%s|%s|%d' % key] = cur
            mon = None
            comment_before = []
            count += 1
            continue
        if cur is None:
            continue
        s = raw.strip()
        if s.startswith('Items ='):
            cur['items'] = s.split('=', 1)[1].strip()
        elif s.startswith('Pokemon ='):
            sp, lv = [x.strip() for x in s.split('=', 1)[1].split(',')[:2]]
            mon = {'sp': sp, 'lv': int(lv)}
            cur['mons'].append(mon)
        elif '=' in s and mon is not None:
            k, v = [x.strip() for x in s.split('=', 1)]
            mon[k] = v
        elif '=' in s:
            k, v = [x.strip() for x in s.split('=', 1)]
            cur[k] = v
    return count


def main():
    secs = collections.OrderedDict()
    c1 = parse_file(repo('pbs', 'trainers.txt'), secs)
    c2 = parse_file(repo('pbs', 'trainers_trials.txt'), secs)
    json.dump(secs, open(tmp('trainers.json'), 'w', encoding='utf-8'), indent=0)
    print('trainers.json: trainers.txt =', c1, 'trainers_trials.txt =', c2, 'total =', len(secs))
    if len(sys.argv) > 1:
        pat = sys.argv[1]
        for k, v in secs.items():
            if re.match(pat, v['type']):
                print(k, '|', ' / '.join(
                    '%s %d%s' % (mm['sp'], mm['lv'], ('@' + mm['Item']) if 'Item' in mm else '')
                    for mm in v['mons']
                ))


if __name__ == '__main__':
    main()
