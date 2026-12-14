"""Legendaries stay out of the main story (Reuben's standing rule: no legendary is caught or gifted in the main story).

tools/availability/by_badge.py (2026-12-14) found one catchable legendary before the post-game: the Heatran static on
the Cinderhorn's summit caldera (666, batch6e_cinderhorn_volcano.py) opened with 8 badges OR the post-game switch,
as a plain WildBattle (no Prismfall::Bosses, so it could be caught). This layer leaves the event as it is and only
moves its gate to the post-game (S160 POSTGAME). Runs after every other story layer (the name sorts last), and a
second run changes nothing.
"""
import copy
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'legend_gates'
GATES = [
    # (spec file, map id, event name, [(old text, new text), ...]) inside the event's scripts
    ('666_the_cinderhorn_caldera.yaml', 666, 'Heatran (Summit Caldera Static Lv 70)',
     [('if ($player && $player.badge_count >= 8) || $game_switches[160]', 'if $game_switches[160]'),
      # the sleeping line told the player 8 badges would wake it
      ('\n  pbMessage(_INTL("(It stirs only for a trainer tempered by at least 8 Badges \u2014 or the Sovereign\'s Festival.)"))', '')]),
]


def main():
    changed = 0
    for spec_file, mid, name, reps in GATES:
        path = os.path.join(SL.HERE, 'specs', spec_file)
        pages = None
        for doc in yaml.safe_load_all(open(path, encoding='utf-8')):
            if isinstance(doc, dict) and doc.get('id') == mid:
                ev = next((e for e in doc.get('events') or [] if e.get('name') == name), None)
                pages = copy.deepcopy(ev['pages']) if ev else None
        if pages is None:
            print('story_zzz_legend_gates: %s not on map %d (layout changed?)' % (name, mid))
            continue
        hit = False
        for p in pages:
            p.pop('story', None)
            for c in p.get('commands') or []:
                if not (isinstance(c, dict) and isinstance(c.get('script'), str)): continue
                for old, new in reps:
                    if old in c['script']:
                        c['script'] = c['script'].replace(old, new); hit = True
        if hit:   # already applied: the script no longer holds the old gate
            changed += SL.set_pages(spec_file, mid, name, pages, tag=TAG)
    print('story_zzz_legend_gates: %d event(s) changed' % changed)


if __name__ == '__main__':
    main()
