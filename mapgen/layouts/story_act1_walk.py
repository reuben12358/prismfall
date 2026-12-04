#!/usr/bin/env python3
"""story_act1_walk: fixes the one-walk run of ACT I (tools/harness/visual/ch0_5/010_Act1Walk.rb, New Game -> STORY_CHAPTER
6 with nothing set by hand) found on maps other layouts write. A STORY LAYER (storylayer.py): only the named events' pages
change, by set_pages; everything else in the spec stays byte for byte. Re-run after any layout that regenerates these specs.

  140 Saltmere, the Chapter 2 close (story/20_SCRIPT_CH0-2.md "Map 140 - outside the Lantern Theatre" and "Chapter 2
      close - Map 140"): the walk found the close on an invisible ACTION event over a walkable tile (the charter stone),
      which Essentials only starts when the player stands ON it and presses the button (Game_Event#over_trigger?): facing
      the stone does nothing, so a player never sees Juno join for Briarwick or the quest step. Both scenes now play on
      their own, in the script's order: Kestrel by the stage door as you come out of the Pageant Hall (S108; he sets
      KESTREL_STAGE 1 and runs north), then "(Next morning...)" at the charter stone (S108 + KESTREL_STAGE >= 1). Their
      words are untouched.

    python3 -I mapgen/layouts/story_act1_walk.py"""
import copy, os, sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'act1_walk'


def spec_events(fname, mid):
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', fname), encoding='utf-8')):
        if d and d.get('id') == mid: return d.get('events') or []
    raise SystemExit('story_act1_walk: no map %d in %s' % (mid, fname))


def untag(p):
    p = copy.deepcopy(p); p.pop('story', None); return p


def saltmere_close():
    evs = {e['name']: e for e in spec_events('140_saltmere.yaml', 140) if e.get('name') in ('Kestrel', 'Royal notice')}
    k = [untag(p) for p in evs['Kestrel']['pages']]
    k1 = next(p for p in k if (p.get('cond') or {}).get('switch') == 'CH3_PAGEANT_DONE')
    k1['trigger'] = 'autorun'                                          # by the stage door, as you come out
    r = [untag(p) for p in evs['Royal notice']['pages']]
    r1 = next(p for p in r if (p.get('cond') or {}).get('switch') == 'CH3_PAGEANT_DONE')
    r1['cond'] = {'switch': 'CH3_PAGEANT_DONE', 'var': ['KESTREL_STAGE', 1]}
    r1['trigger'] = 'autorun'
    c = r1['commands']
    if len(c) == 1 and isinstance(c[0], dict) and 'if' in c[0] and c[0].get('then') == []:
        c[0]['then'] = [{'selfswitch': ['A', True]}]                   # an autorun must always end
    return {'Kestrel': k, 'Royal notice': r}


def main():
    for name, pages in saltmere_close().items():
        print('map 140: %-14s %d changed' % (name, SL.set_pages('140_saltmere.yaml', 140, name, pages, TAG)))


if __name__ == '__main__':
    main()
