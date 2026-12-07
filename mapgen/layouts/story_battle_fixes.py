"""Battle-flow fixes laid over Gemini's events (2026-12-07; Reuben: the battle system is the priority).

WildBattle.start returns true unless the battle was LOST or drawn: running away (outcome 3) and catching (4) both
return true, and it never returns the outcome number. The outcome is in Game Variable 1 afterwards. Two events gate
something on the return value alone:

  491 the Altar of the Blessing (post-game Arceus, three copies of one script): `won = WildBattle.start(pk)`, then
      S294 and the PG_ARCEUS quest. Running from Arceus completed the quest. Now: won only on outcome 1 or 4.
  703 Old Pincer (the Pinsirite): `res = WildBattle.start(...); if res == 1 || res == 4`. A boolean is never 1 or 4,
      so beating Old Pincer gave nothing, ever. Now: the outcome variable.

Re-runnable (tools/rerun_story_layers.sh runs every story_*.py); when Gemini's layouts carry the fix themselves this
finds nothing to change and says so. 181's junction boxes had the same hole in my own layer (story_ch5.py), fixed
there. tools/check_map_events.py's scan for this pattern is `python3 -I tools/check_wild_gates.py`."""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml
import storylayer as SL
from story_gameovers import edit_scripts


def edit_conds(fname, mid, fn):
    """every Conditional Branch's script condition on the map through fn(cond) -> new cond or None; how many changed"""
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    def walk(cmds, hits):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                if isinstance(c.get('if'), str):
                    new = fn(c['if'])
                    if new is not None and new != c['if']: c['if'] = new; hits.append(1)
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
    raise SystemExit('story_battle_fixes: no map %d in %s' % (mid, fname))

WON = '[1, 4].include?($game_variables[1])'                   # won, or caught


def arceus_491(s):
    old = 'won = (WildBattle.start(pk) ? true : false)'
    if old not in s: return None
    return s.replace(old, 'won = ((WildBattle.start(pk) && %s) ? true : false)' % WON)


def old_pincer_703(s):
    old = 'if res == 1 || res == 4'
    if 'WildBattle.start(:PINSIR' not in s or old not in s: return None
    return s.replace(old, 'if res && %s' % WON)


def junction_181(cond):
    """the Lowlight's junction boxes (story_ch5.py's events, seated by lumen.py): the same hole, in the spec as built"""
    m = re.fullmatch(r'WildBattle\.start\(:ROTOM, (\d+)\)', cond.strip())
    return '(WildBattle.start(:ROTOM, %s) && %s)' % (m.group(1), WON) if m else None


def main():
    print('map 181: the junction boxes: running from the Rotom no longer quiets the box (%d condition(s) changed)'
          % edit_conds('181_lumen_lowlight.yaml', 181, junction_181))
    for fname, mid, fn, what in (('491_temple_arena_altar_stage.yaml', 491, arceus_491, 'Arceus: running away no longer wins'),
                                 ('703_gossamer_heartwood.yaml', 703, old_pincer_703, 'Old Pincer: a win is a win')):
        print('map %d: %s (%d script(s) changed)' % (mid, what, edit_scripts(fname, mid, fn)))


if __name__ == '__main__':
    main()
