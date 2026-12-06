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

  425 Underveil, the Barons' Stair, GO_INTO_THE_LINE (the Second Barricade's six trigger events; CUT since, below):
      the script asks `if !$game_temp.gameover` to play the stay-back scene, and Game_Temp has no such method. So
      BOTH ways out stopped on a script error: after the game-over screen, and, worse, when the player stays back
      (the bell and the standoff's end never played). It asks `$game_temp.title_screen_calling` now, which is what a
      game over sets.

  CHECKPOINTS for the eight game overs that had none (425, 826, 440, 443, 865, 487, 960, 963; 425 and 865 are cut
      since and 826 carries its own). Recorded on a fresh
      file, each offered only "Return to title"; with a save, "Load last save" went to the player's own last save,
      however old. Each trigger script now saves (silently) on the line before its first fatal question. A reload
      puts the player back on that spot with everything as it was at that line, and the script does not go on (the
      interpreter was saved on the script's last line): they are on their feet beside the trigger, and it asks
      again when they use it again. Recorded: all eight reload on their own map and leave the player free.

  THE SIX-PILLAR REVIEW, 2026-12-06 (Reuben's rules for game overs, Gemini's proposal
  gemini_recommends/2026-12-06_narration_to_animations_and_gameover_overhaul; no bracketed narration box, the one
  narration box is pf_warn's WARNING):
      CUT  425 GO_INTO_THE_LINE: the second barricade keeps its beat with no prompt. You start forward, Nyx's courier
           holds you back ("Not you. You're the one thing they want alive." "Don't make them choose."), the line
           stops a yard short, the Bell Tower rings once, the line steps back; CH17_STEP 0 -> 1. The six events are
           given these pages (the full staging, shield-wall events on a timer, comes with Chapter 17's own layer).
      CUT  865 GO_LIARS_PYRE: the oath has three options (four at Resonance <= -2); "Whatever you want to hear." and
           its branch are taken out of both brazier scripts, and B no longer picks the last oath.
      REBUILT  826 GO_THE_THRONE: two steps. "Sit." -> Sahar's two lines -> the fingers twitch -> WARNING -> "Sit
           anyway." -> played: you sit, the golden hands close, the Gilded King's eyes light over the murals from the
           far end (pfm_throne_eyes, mapgen/ruby/031_GameOvers.rb), the Sun Court seals, gold fills the room -> the card.
      KEPT 983 GO_FINE_PRINT (the proposal's "cut, or keep with more steps"): it already has Calla's glance, a second
           confirm, the photograph and Voss at the door; the confirm is a WARNING now (layouts/story_interlude3.py).

    python3 -I mapgen/layouts/story_gameovers.py"""
import copy, glob, os, re, sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_early import P, N, S, IF, CH, MV, page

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


# (map, the start of the line the checkpoint goes before): the first question that can end in the game over
CHECKPOINT_BEFORE = [
    (440, 'c = pbMessage(_INTL("What will you do?")'),
    (443, 'stay = pbMessage(_INTL("Stay out of Crownhaven?")'),
    (487, 'early = pbMessage(_INTL("Valen holds the trembling Crown'),
    (960, 'if pbConfirmMessage(_INTL("Archseer Dask tilts his head.'),
    (963, 'kneel = pbMessage(_INTL("The First Sovereign of Aurelia holds out'),
]
CP_LINE = 'Prismfall.checkpoint(false)'


def add_checkpoints(fname, mid, anchor):
    """in every Script command on the map that can call a game over: CP_LINE on its own line before the line that
    starts with `anchor`; returns how many scripts changed (0 once applied), and fails if no script has the anchor"""
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    pat = re.compile(r'^([ \t]*)(?=' + re.escape(anchor) + ')', re.M)
    def walk(cmds, hits, seen):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                sc = c.get('script')
                if isinstance(sc, str) and 'Prismfall.game_over(' in sc and pat.search(sc):
                    seen.append(1)
                    if not re.search(re.escape(CP_LINE) + r'\s*\n[ \t]*' + re.escape(anchor), sc):
                        c['script'] = pat.sub(lambda m: m.group(1) + CP_LINE + '\n' + m.group(1), sc, count=1)
                        hits.append(1)
                for k in ('then', 'else'):
                    if k in c: c[k] = walk(c[k], hits, seen)
                if 'branches' in c: c['branches'] = [walk(b, hits, seen) for b in c['branches']]
            out.append(c)
        return out
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs, hits, seen = doc.get('events') or [], [], []
        for e in evs:
            if 'pages' in e:
                e['pages'] = [dict(p, commands=walk(p.get('commands'), hits, seen)) if p.get('commands') else p for p in e['pages']]
        if not seen: raise SystemExit('story_gameovers: no game-over script with %r on map %d' % (anchor, mid))
        if not hits: return 0
        lines = chunk.split('\n')
        k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return len(hits)
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


# ================================================================================ the six-pillar review, 2026-12-06
def se(name, vol=80, pitch=100): return S('pbSEPlay("%s", %d, %d) rescue nil' % (name, vol, pitch))
BARONS, WYRMSCAR, THRONE_VAULT = '425_underveil_barons_stair.yaml', '865_wyrmscar_depths.yaml', '826_aurelia_gilded_throne_vault.yaml'
COURIER = "Nyx's Courier (Second Barricade)"
STANDOFF = [IF('($game_variables[@@CH17_STEP] < 1)', [
    # down the Barons' Stair: a Directorate line, shields locked, advancing on a crowd of unarmed Nadir protestors with
    # lanterns and bedsheets painted with the names of the dead
    S('3.times { |i| pbSEPlay("Player bump", 60 + (i * 10), 60); pbWait(0.5) }'), S('pfm_shake(2, 8, 12)'), {'wait': 16},
    # there's a gap between them; a few yards; getting smaller; you start forward
    MV('player', ['turn_up', 'wait 10', 'up']),
    # Nyx's courier, a boy with a moon earring, grabbing your sleeve
    S('pfm_face("%s", :player)' % COURIER), MV(COURIER, [{'jump': [0, 0]}]), se('Player bump', 70, 120),
    MV('player', ['dir_fix_on', 'backward', 'dir_fix_off']),
    N('Courier', "Not you. You're the one thing they want alive."),
    N('Courier', "Don't make them choose."),
    # the line stops a yard short of the lanterns; nobody knows why
    se('Player bump', 80, 50), {'wait': 70},
    # then a bell rings from the Bell Tower of Aurel, once, and the line steps back
    se('Anim/HealBell', 90, 75), {'wait': 70}, se('Player bump', 50, 45), S('pfm_shake(1, 6, 10)'), {'wait': 30},
    {'var': ['CH17_STEP', 1]}])]
COURIER_AFTER = [N('Courier', "Nyx is at the stall with no goods, in the Moon Market. She'll want to see you.")]
THRONE = 'The Gilded Throne (GO_THE_THRONE)'
THRONE_END = [
    IF('($game_player.y > 11)', [MV('player', ['through_on', 'up', 'through_off'])]),
    MV('player', ['turn_down', 'wait 24']),                                                   # you sit
    se('Door slide', 90, 150), se('Player bump', 90, 60), S('pfm_shake(4, 14, 10)'),          # the golden hands close
    MV('player', ['dir_fix_on', {'jump': [0, 0]}, 'wait 4', {'jump': [0, 0]}, 'dir_fix_off']), {'wait': 16},
    S('pfm_tone(30, 16, -30, 0, 30)'),
    S('pfm_throne_eyes'),                                           # the Gilded King's eyes, mural by mural, the far pair first
    {'wait': 20},
    se('Door exit', 100, 50), S('pfm_shake(5, 10, 16)'), {'wait': 24},                         # the Sun Court seals
    se('Door exit', 100, 44), S('pfm_shake(6, 10, 20)'), {'wait': 30},
    S('pfm_tone(255, 210, 110, 0, 50)'), {'wait': 60},                                          # gold fills the room
    S('pfm_throne_eyes_off'),
    S('Prismfall.game_over(:GO_THE_THRONE)')]
THRONE_PAGES = [page([
    S('Prismfall.checkpoint(false)'),
    "Sit on the throne?",
    CH(['Sit.', "Don't."], [[
        P('SAHAR', 'panic', "Don't touch anything gold. *Anything*. Please."),
        N('Sahar', "I mean it more than I've ever meant anything."),
        se('Mining ping', 60, 150), S('pfm_shake(1, 20, 8)'), {'wait': 12},                    # the armrests' fingers twitch
        S('pf_warn("The armrests\' fingers are twitching.")'),
        CH(['Sit anyway.', "Don't."], [THRONE_END, []], cancel=2)], []], cancel=2)],
    trigger='action', through=True)]


def cut_liars_pyre(sc):
    """Gemini's brazier script without the fifth oath and its branch (None when there is nothing to cut)"""
    if 'GO_LIARS_PYRE' not in sc and 'Whatever you want to hear.' not in sc: return None
    t = re.sub(r',\s*\n[ \t]*_INTL\("Whatever you want to hear\."\)', '', sc)
    t = re.sub(r'[ \t]*Prismfall\.checkpoint\(false\)\n(?=[ \t]*ch = pbMessage\(_INTL\("\(The white fire leans)', '', t)
    t = t.replace('waiting for your oath.)"), opts, opts.length)', 'waiting for your oath.)"), opts, 0)')
    # the branch ends at the `else` of the SAME indent as its `if` (the game-over call inside has an else of its own)
    t, n = re.subn(r'([ \t]*)liar_idx = low_res \? 4 : 3\n\1if ch == liar_idx\n.*?\n\1else\n', r'\1begin\n', t, flags=re.S)
    if n != 1 or 'GO_LIARS_PYRE' in t or 'Whatever you want to hear' in t:
        raise SystemExit('story_gameovers: the brazier script is not the shape cut_liars_pyre knows')
    return t


def edit_scripts(fname, mid, fn):
    """every Script command on the map through fn(script) -> new script or None; returns how many changed"""
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    def walk(cmds, hits):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                if isinstance(c.get('script'), str):
                    new = fn(c['script'])
                    if new is not None and new != c['script']: c['script'] = new; hits.append(1)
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


def review_2026_12_06():
    done = {'var': ['CH17_STEP', 1]}
    n = SL.set_pages(BARONS, 425, COURIER, [page(STANDOFF + [IF('($game_variables[@@CH17_STEP] >= 1)', [])], 'NPC 28', 'up'),
                                            page(COURIER_AFTER, 'NPC 28', 'up', cond=done)], TAG)
    for x in (15, 16, 18, 19, 20):
        n += SL.set_pages(BARONS, 425, 'Barricade Standoff Trigger %d' % x,
                          [page(STANDOFF, trigger='touch', through=True), page([], cond=done, through=True)], TAG)
    print('map 425: %d events changed (GO_INTO_THE_LINE cut: the courier holds you back, the bell)' % n)
    print('map 865: %d scripts changed (GO_LIARS_PYRE cut: the fifth oath is gone)' % edit_scripts(WYRMSCAR, 865, cut_liars_pyre))
    print('map 826: %d events changed (GO_THE_THRONE rebuilt: two steps, a WARNING, the throne closing played)'
          % SL.set_pages(THRONE_VAULT, 826, THRONE, THRONE_PAGES, TAG))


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
    review_2026_12_06()
    for mid, anchor in CHECKPOINT_BEFORE:
        f = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))
        if len(f) != 1: raise SystemExit('story_gameovers: %d spec files for map %d' % (len(f), mid))
        print('map %d: %d scripts given a checkpoint before the fatal question' % (mid, add_checkpoints(os.path.basename(f[0]), mid, anchor)))


if __name__ == '__main__':
    main()
