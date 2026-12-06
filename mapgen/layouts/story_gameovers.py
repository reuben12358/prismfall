#!/usr/bin/env python3
"""story_gameovers: fixes to the designed game overs found by recording each one in the real engine
(tools/harness/visual/gameovers/010_GameOverClips.rb). A STORY LAYER (storylayer.py): only the named events change;
everything else in the spec stays byte for byte. Re-run after any layout that regenerates these specs.

  522 The Glassed Orchard, GO_ORCHARD "Two in the Orchard" ("Some hands shouldn't be held through a Veil"):
      1. It could not be reached. Juno's offer needs the player INSIDE the Veil (x >= 4) and talking to her, but she
         stood at (2, 35), two tiles from the Veil column, with a walkable tile between: from inside you could not
         talk to her, and from beside her you were outside. She now waits at (3, 35), right against the shimmer; the
         arrival scene's own steps ("right", the yelp, "left") now read as stepping INTO the Veil and back out, and
         leave her on the same tile. From (4, 35), in the shimmer, facing her, the offer plays.
      2. The checkpoint sat AFTER the fatal answer, so "Load last save" resumed inside that branch and ran straight
         into the same game over again. It is the first command of the offer now: a reload puts you back at
         "Can you pull me through?" with both answers open.
      3. "(Glass rings. Juno goes clear from the fingertips up.)" was printed in a box. It is staged: the ring, the
         screen going cold, Juno fading to glass.

  425 Underveil, the Barons' Stair, GO_INTO_THE_LINE (the Second Barricade's six trigger events):
      the script asks `if !$game_temp.gameover` to play the stay-back scene, and Game_Temp has no such method. So
      BOTH ways out stopped on a script error: after the game-over screen, and, worse, when the player stays back
      (the bell and the standoff's end never played). It asks `$game_temp.title_screen_calling` now, which is what a
      game over sets.

    python3 -I mapgen/layouts/story_gameovers.py"""
import copy, os, sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'gameovers'
ORCHARD = '522_glassed_orchard.yaml'
GLASS_LINE = "(Glass rings. Juno goes clear from the fingertips up.)"
CHECKPOINT = {'script': 'Prismfall.checkpoint(false)'}


def spec_events(fname, mid):
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', fname), encoding='utf-8')):
        if d and d.get('id') == mid: return d.get('events') or []
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


def move(fname, mid, name, old, new):
    """stand the event `name` at `new` instead of `old` (nothing else changes); 0 if it is already there"""
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        e = next((e for e in evs if e.get('name') == name and list(e.get('at') or []) in (list(old), list(new))), None)
        if e is None: raise SystemExit('story_gameovers: no %r at %r on map %d' % (name, old, mid))
        if list(e['at']) == list(new): return 0
        e['at'] = list(new); e['story_fields'] = TAG
        lines = chunk.split('\n')
        k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return 1
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


def sub_scripts(fname, mid, old, new):
    """every Script command on the map: `old` -> `new`; returns how many commands changed (0 once applied)"""
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    def walk(cmds, hits):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                if isinstance(c.get('script'), str) and old in c['script']:
                    c['script'] = c['script'].replace(old, new); hits.append(1)
                for k in ('then', 'else'):
                    if k in c: c[k] = walk(c[k], hits)
                if 'branches' in c: c['branches'] = [walk(b, hits) for b in c['branches']]
            out.append(c)
        return out
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs, hits = doc.get('events') or [], []
        for e in evs:
            if 'pages' in e:
                e['pages'] = [dict(p, commands=walk(p.get('commands'), hits)) if p.get('commands') else p for p in e['pages']]
        if not hits: return 0
        lines = chunk.split('\n')
        k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return len(hits)
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


def orchard_juno_pages():
    """Juno's pages with the offer re-ordered and the glass staged; the words are untouched."""
    e = next(e for e in spec_events(ORCHARD, 522) if e.get('name') == 'Juno')
    pages = [{k: v for k, v in copy.deepcopy(p).items() if k != 'story'} for p in e['pages']]
    offer = next(c for c in pages[0]['commands'] if isinstance(c, dict) and 'if' in c)
    then = [c for c in offer['then'] if c != CHECKPOINT]
    ch = next(c for c in then if isinstance(c, dict) and 'choices' in c)
    fatal = next(b for b in ch['branches'] if any(isinstance(c, dict) and 'GO_ORCHARD' in str(c.get('script')) for c in b))
    staged = []
    for c in fatal:
        if c == CHECKPOINT: continue
        if c == GLASS_LINE:
            # the glass takes her: the screen goes cold and bright, she fades from solid to clear in four steps
            staged += [{'tone': [40, 70, 110, 90, 30]},
                       {'move': {'who': 'Juno', 'wait': True, 'route': [
                           {'opacity': 215}, 'wait 8', {'opacity': 175}, 'wait 8', {'opacity': 135}, 'wait 8',
                           {'se': 'Anim/Ice1'}, {'opacity': 95}, 'wait 8']}}]
            continue
        staged.append(c)
    ch['branches'] = [staged if b is fatal else b for b in ch['branches']]
    offer['then'] = [CHECKPOINT] + then
    return pages


def main():
    print('map 522: Juno %d moved to the Veil' % move(ORCHARD, 522, 'Juno', (2, 35), (3, 35)))
    print('map 522: Juno %d changed (checkpoint before the offer; the glass staged)'
          % SL.set_pages(ORCHARD, 522, 'Juno', orchard_juno_pages(), TAG))
    print('map 425: %d scripts changed ($game_temp.gameover -> title_screen_calling)'
          % sub_scripts('425_underveil_barons_stair.yaml', 425, '$game_temp.gameover', '$game_temp.title_screen_calling'))


if __name__ == '__main__':
    main()
