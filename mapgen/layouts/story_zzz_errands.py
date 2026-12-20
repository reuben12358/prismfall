#!/usr/bin/env python3
"""The errands on the maps: their givers, the people you deliver to and the things you find (Claude, 2026-12-20).

design/content/errands.yaml (tools/content/plan_errands.py) says who, where and what; the quests are in
plugins/Prismfall Trials/128_Quests_Errands.rb and their talk rows in 160_Talk_Errands.rb. Each giver ("ER <name>")
shows from its chapter on a story-reboot save (STORY_CHAPTER, V102) and runs pf_trial_talk(:ER_..). The person you
deliver to ("ER <name>") and the lost thing ("ER lost <id>") show only while the errand is on that step (a
"Condition:" comment, Trials 010). Lines are Claude's, for Gemini to voice; sprites likewise.

    python3 -I layouts/story_zzz_errands.py && python3 -I build.py <its maps> --no-preview
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, page, ev

TAG = 'errands'
SRC = os.path.join(os.path.dirname(SL.HERE), 'design', 'content', 'errands.yaml')


def on_step(qid, step, key, sprite):
    return page([{'comment': 'Condition: quest_step(:%s) == :%s' % (qid, step)}, S('pf_trial_talk(:%s)' % key)], sprite, 'down')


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
    ers = (yaml.safe_load(open(SRC, encoding='utf-8')) or {}).get('errands') or []
    by = {}
    for e in ers:
        qid = e['id']
        by.setdefault((e['giver_map'], e['giver_spec']), []).append(
            ev('ER ' + e['giver'], e['giver_cell'], page([]),
               page([S('pf_trial_talk(:%s)' % qid)], e['sprite'], 'down', cond={'var': ['STORY_CHAPTER', e['chapter']]})))
        if e['kind'] == 'deliver':
            by.setdefault((e['to_map'], e['to_spec']), []).append(
                ev('ER ' + e['to'], e['to_cell'], page([]), on_step(qid, 'ask', qid + '_TO', e['to_sprite'])))
        if e['kind'] == 'find':
            by.setdefault((e['lost_map'], e['lost_spec']), []).append(
                ev('ER lost ' + qid, e['lost_cell'], page([]), on_step(qid, 'ask', qid + '_LOST', 'Object ball')))
    for key in stale():
        by.setdefault(key, [])
    for (mid, spec), out in sorted(by.items()):
        names = [x['name'] for x in out]
        dup = sorted({n for n in names if names.count(n) > 1})
        if dup: raise SystemExit('story_zzz_errands: two events named %s on %d' % (dup, mid))
        SL.patch(spec, mid, out, tag=TAG)
    print('story_zzz_errands: %d errands, events on %d maps' % (len(ers), sum(1 for v in by.values() if v)))
    if '--maps' in sys.argv: print(' '.join(str(m) for m, _ in sorted(by)))


if __name__ == '__main__':
    main()
