#!/usr/bin/env python3
"""story_protagonists: the six playable protagonists (Reuben, 2026-12-06). A STORY LAYER (storylayer.py): only the
named event's pages change; everything else in the spec stays byte for byte.

  109 The Dovetail - Deck, 'Prologue intro': "In the black porthole glass, a reflection looks back at you." used to
      offer two lines of text, "That's me. (Style A)" / "(Style B)" -> pbChangePlayer(1 / 2). It opens the reflection
      picker now (Prismfall.choose_look, Core 026): the six looks, Left / Right, "That's me.", "Is this you?".
      (story_early.py holds the same change for a from-scratch regeneration of 109.)

    python3 -I mapgen/layouts/story_protagonists.py"""
import copy, os, sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'protagonists'
PICK = {'script': 'Prismfall.choose_look'}


def intro_pages():
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', '109_dovetail.yaml'), encoding='utf-8')):
        if not d or d.get('id') != 109: continue
        e = next(e for e in d['events'] if e.get('name') == 'Prologue intro')
        pages, hit = [], False
        for p in e['pages']:
            p = {k: v for k, v in copy.deepcopy(p).items() if k != 'story'}
            out = []
            for c in p.get('commands') or []:
                if isinstance(c, dict) and 'choices' in c and str(c['choices'][0]).startswith("That's me."):
                    out.append(dict(PICK)); hit = True
                else:
                    out.append(c)
            p['commands'] = out
            pages.append(p)
        return pages if hit else None
    raise SystemExit('story_protagonists: no map 109')


def main():
    pages = intro_pages()
    n = SL.set_pages('109_dovetail.yaml', 109, 'Prologue intro', pages, TAG) if pages else 0
    print('map 109: Prologue intro %d changed (the reflection picker)' % n)


if __name__ == '__main__':
    main()
