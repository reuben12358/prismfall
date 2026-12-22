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
from story_early import P, N, S, IF, CH, MV, page, ev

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
    (443, 'pf_warn("Kestrel is not asking for himself.'),          # the checkpoint sits before the WARNING (a reload shows it again)
    (960, 'if pbConfirmMessage(_INTL("Archseer Dask tilts his head.'),
    (963, 'pf_warn("A king who collects is holding out'),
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
BACK_STEP = MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])
BARONS, WYRMSCAR, THRONE_VAULT = '425_underveil_barons_stair.yaml', '865_wyrmscar_depths.yaml', '826_aurelia_gilded_throne_vault.yaml'
COURIER = "Nyx's Courier (Second Barricade)"
# --- 425, the second barricade: GO_INTO_THE_LINE. Cut on 2026-12-06 on a stale reading of Gemini's proposal (it had by
# then been changed to "repurpose all four, keep 25", which is what Reuben told me to follow); put back the same day,
# rebuilt to the six pillars. The wall and the crowd are on the map now, the wall advances as you watch, and stepping
# into the gap is done by walking: the courier, "Pull free.", a WARNING, "Stand between them.", then a fight nobody
# wins (Renn and Bray, "shields only, take it alive"; tools/trainer_gen/gen.py) and the rifle in the second rank.
# NOT Gemini's "1 v 2 against both factions": the lantern crowd is unarmed in the script, so only the line fights.
LINE = ['Shield line %d' % i for i in range(1, 7)]          # x 14-20 at y 22, without x 16:
LINE_X = [14, 15, 17, 18, 19, 20]                           # Gemini's sentry at (16,23) is the captain, a pace in front
CAPTAIN = 'Directorate Shield Sentry'
CROWD = [('Lantern crowd 1', 'NPC 04', 13, 27, "They can read, can't they? Forty-one names."),
         ('Lantern crowd 2', 'NPC 20', 12, 28, "My brother walked out of the Ward. That's the whole crime."),
         ('Lantern crowd 3', 'NPC 22', 21, 28, "Hold your lantern up. Let them see who they're pushing."),
         ('Lantern crowd 4', 'NPC 09', 22, 27, "Nobody here has so much as a Rattata out. Look at us."),
         ('Lantern crowd 5', 'NPC 16', 23, 28, "If they come on, we sit down. That's the plan. That's all of it.")]
GONE = {'var': ['CH17_STEP', 3]}                            # independence: the Directorate is off the stair


def at(e, x, y): e['at'] = [x, y]; return e
def line_moves(route):
    return [MV(n, route, wait=False) for n in LINE] + [MV(CAPTAIN, route)]
def advance(captain=True):
    """three shield-bangs and the wall comes on one pace"""
    c = [S('3.times { |i| pbSEPlay("Player bump", 60 + (i * 10), 60); pbWait(0.4) }'), S('pfm_shake(2, 8, 12)')]
    c += [MV(n, [{'speed': 2}, 'down'], wait=False) for n in LINE]
    return c + ([MV(CAPTAIN, [{'speed': 2}, 'down'])] if captain else [{'wait': 24}])
def hold(paces):
    """the safe end: the line stops a yard short of the lanterns; nobody knows why; then the Bell Tower of Aurel rings,
    once, and the line steps back"""
    return [se('Player bump', 80, 50), {'wait': 70}, se('Anim/HealBell', 90, 75), {'wait': 70},
            se('Player bump', 50, 45), S('pfm_shake(1, 6, 10)'),
            *[MV(n, [{'speed': 2}] + ['backward'] * paces, wait=False) for n in LINE],
            MV(CAPTAIN, [{'speed': 2}, 'backward']), {'wait': 30},
            {'var': ['CH17_STEP', 1]}]
SURGE = [MV(n, ['through_on', {'speed': 4}, 'up'], wait=False) for n, _, _, _, _ in CROWD] + \
        [MV('Lantern Protestor', ['through_on', {'speed': 4}, 'up'], wait=False)]
INTO_THE_LINE = [
    S('pfm_face("%s", :player)' % CAPTAIN),
    N('Shield-Captain', "Hold! ...That's the asset. Shields only. Take it alive."),
    S('setBattleRule("canLose")'),
    S('TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Renn", :MERIDIAN_DIRECTORATE, "Bray")'),
    # win it or lose it, the gap is gone: the crowd comes up behind you, the wall has nowhere to go
    se('Player bump', 90, 60), S('pfm_shake(4, 10, 16)'), *SURGE, {'wait': 16},
    N('Shield-Captain', 'Hold fire! Second rank, HOLD—'),
    {'tone': [-255, -255, -255, 0, 2]}, {'wait': 2},
    S('pfm_c16_shot'),                                                    # one rifle; two seconds of nothing
    S('Prismfall.game_over(:GO_INTO_THE_LINE)')]
STANDOFF = [IF('($game_variables[@@CH17_STEP] < 1)', [
    S('Prismfall.checkpoint(false)'),
    MV('player', ['turn_up']),
    *advance(),                                                            # the wall at y 23, its captain at y 24
    {'wait': 10},
    # Nyx's courier, a boy with a moon earring, grabbing your sleeve
    S('pfm_face("%s", :player)' % COURIER), MV(COURIER, [{'jump': [0, 0]}]), se('Player bump', 70, 120),
    N('Courier', "Not you. You're the one thing they want alive."),
    N('Courier', "Don't make them choose."),
    CH(['Stay back.', 'Pull free.'], [
        [BACK_STEP] + hold(1),
        [MV('player', [{'speed': 3}, 'up']),                               # into the gap: y 25
         MV(COURIER, [{'jump': [0, 0]}]), se('Player bump', 70, 120),
         *advance(captain=False),                                          # the wall closes up on its captain: y 24
         S('pf_warn("Synchro-collared Magnezone and Inteleon are locked onto the gap behind the Bastiodon wall.")'),
         N('Courier', 'NOT YOU! Nyx said!'),
         CH(['Go back.', 'Stand between them.'], [
             [MV('player', ['dir_fix_on', 'backward', 'backward', 'dir_fix_off'])] + hold(2),
             INTO_THE_LINE], cancel=1)]], cancel=1)])]
COURIER_HOLD = [N('Courier', "Stay with the lanterns. Nyx said to keep you behind me.")]


def barricade_cast():
    """the shield wall and the lantern crowd: on the stair until Nadir's independence (CH17_STEP 3)"""
    evs = [at(ev(n, page([N('Mandate Officer', 'Curfew. Disperse.')], 'trainer_MERIDIAN_DIRECTORATE', 'down'),
                 page([], cond=GONE, through=True)), x, 22) for n, x in zip(LINE, LINE_X)]
    evs += [at(ev(n, page([N('Lantern-bearer', line)], sheet, 'up'), page([], cond=GONE, through=True)), x, y)
            for n, sheet, x, y, line in CROWD]
    return evs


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
    S('pfm_throne_eye'),                                            # Gemini's Sovereign Eye, over the whole court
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
    if 'I said what I said.' in sc: return None                       # already rebuilt (rebuild_liars_pyre)
    t = re.sub(r',\s*\n[ \t]*_INTL\("Whatever you want to hear\."\)', '', sc)
    t = re.sub(r'[ \t]*Prismfall\.checkpoint\(false\)\n(?=[ \t]*ch = pbMessage\(_INTL\("\(The white fire leans)', '', t)
    t = t.replace('waiting for your oath.)"), opts, opts.length)', 'waiting for your oath.)"), opts, 0)')
    # the branch ends at the `else` of the SAME indent as its `if` (the game-over call inside has an else of its own)
    t, n = re.subn(r'([ \t]*)liar_idx = low_res \? 4 : 3\n\1if ch == liar_idx\n.*?\n\1else\n', r'\1begin\n', t, flags=re.S)
    if n != 1 or 'GO_LIARS_PYRE' in t or 'Whatever you want to hear' in t:
        raise SystemExit('story_gameovers: the brazier script is not the shape cut_liars_pyre knows')
    return t


PYRE_OLD = re.compile(r'([ \t]*)(opts\.insert\(3, _INTL\("I\'m going to end it\. All of it\."\)\) if low_res)\n'
                      r'\1ch = pbMessage\(_INTL\("\(The white fire leans forward, waiting for your oath\.\)"\), opts, 0\)\n'
                      r'\1begin\n')
PYRE_NEW = r"""%(i)s%(insert)s
%(i)sopts << _INTL("Whatever you want to hear.")      # GO_LIARS_PYRE, rebuilt 2026-12-06: two steps and a WARNING
%(i)sPrismfall.checkpoint(false)
%(i)sch = 0
%(i)slied = false
%(i)sloop do
%(i)s  ch = pbMessage(_INTL("(The white fire leans forward, waiting for your oath.)"), opts, 0)
%(i)s  break if ch != opts.length - 1
%(i)s  pbMessage(_INTL("\\pf[PLAYER,neutral]Whatever you want to hear."))
%(i)s  pbSEPlay("Anim/Fire4", 95, 70) rescue nil
%(i)s  pfm_tone(120, -70, -90, 0, 16)
%(i)s  $game_screen.start_shake(4, 8, 14) rescue nil
%(i)s  pbWait(0.7)
%(i)s  pbMessage(_INTL("\\pf[SIGRUN,shocked]Sigrun: Take that back. Now. It heard you."))
%(i)s  pf_warn("The white fire has turned red. Ashkaar burns liars.")
%(i)s  again = pbMessage(_INTL("\\pf[SIGRUN,angry]Sigrun: Say true, or say nothing!"), [_INTL("Take it back."), _INTL("I said what I said.")], 1)
%(i)s  if again == 1
%(i)s    pbMessage(_INTL("\\pf[PLAYER,neutral]I said what I said."))
%(i)s    pfm_liars_pyre
%(i)s    Prismfall.game_over(:GO_LIARS_PYRE)
%(i)s    lied = true
%(i)s    break
%(i)s  end
%(i)s  pbSEPlay("Anim/Fire2", 80, 120) rescue nil
%(i)s  pfm_tone(0, 0, 0, 0, 20)
%(i)s  pbMessage(_INTL("\\pf[SIGRUN,neutral]Sigrun: ...Good. Again. As if it could hear you, because it can."))
%(i)send
%(i)sif !lied
"""


def rebuild_liars_pyre(sc):
    """the brazier script (as cut_liars_pyre left it) with the false oath back as a two-step chain: the lie turns the
    fire red, Sigrun and a WARNING, and only "I said what I said." burns (None when it is already there)"""
    if 'GO_LIARS_PYRE' in sc or 'waiting for your oath' not in sc: return None
    m = PYRE_OLD.search(sc)
    if not m: raise SystemExit('story_gameovers: the brazier script is not the shape rebuild_liars_pyre knows')
    return sc[:m.start()] + PYRE_NEW % {'i': m.group(1), 'insert': m.group(2)} + sc[m.end():]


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
    n = SL.set_pages(BARONS, 425, COURIER, [page(COURIER_HOLD, 'NPC 28', 'up'),
                                            page(COURIER_AFTER, 'NPC 28', 'up', cond=done)], TAG)
    SL.patch(BARONS, 425, barricade_cast(), None, TAG)
    for x in (15, 16, 18, 19, 20):
        n += SL.set_pages(BARONS, 425, 'Barricade Standoff Trigger %d' % x,
                          [page(STANDOFF, trigger='touch', through=True), page([], cond=done, through=True)], TAG)
    print('map 425: %d events changed (GO_INTO_THE_LINE rebuilt: the wall, the crowd, two steps, a WARNING, the fight)' % n)
    edit_scripts(WYRMSCAR, 865, cut_liars_pyre)                     # a spec regenerated from Gemini's layout: the old one-click oath
    print('map 865: %d scripts changed (GO_LIARS_PYRE rebuilt: the lie, the red fire, a WARNING, "I said what I said.")'
          % edit_scripts(WYRMSCAR, 865, rebuild_liars_pyre))
    print('map 826: %d events changed (GO_THE_THRONE rebuilt: two steps, a WARNING, the throne closing played)'
          % SL.set_pages(THRONE_VAULT, 826, THRONE, THRONE_PAGES, TAG))


# ================================================================================ the question before every trap
# WARNINGS = False since 2026-12-19 (Reuben: "we should remove away warnings for game over, its more fun that way"): no
# WARNING box goes in, and what the player has been told is in the question itself (Gemini's wording, 2026-12-21).
# Before that, his sixth rule put a pf_warn box (Core 035) before the last choice of every game over that is not a joke
# (the jokes: Curtain Call, Fair Bargain), with a reason the player could see or had been told.
# The WARNING goes in front of the last line before the fatal choice, so that line and its choices still show as one
# box; 'ask' (if given) replaces a narrated question with only its ask. Now 25/25 complete: GO_LIVE_WIRE is wired in
# mapgen/bosses.yaml + lumen_interiors.py (Map 952) and GO_HIS_HAND is wired in Core 033_Finale.rb (Chapter 21).
WARNINGS = False
WARN_DSL = [
    (100, 'GO_HOMEWARD', "The Dovetail is casting off. No other ferry crosses before the Festival.", None),
    (522, 'GO_ORCHARD', "Her hand is on this side of the Veil. The rest of her is not.", None),
    (220, 'GO_SWEET_TOOTH', "That was two. Nobody in the Mirefen has stopped at three.", None),
    (265, 'GO_PULL_THE_NAIL', "It is a Splitter. It will Shatter the Plate, and everything the Plate holds up.",
     "...It's a Splitter. It'll Shatter the Plate. Take it?"),
    (708, 'GO_LOYAL', "Everything anyone knows about the Loyal Three, they learned from a pageant.",
     "...They're the heroes of the story. Stand with them?"),
    (309, 'GO_WEATHER', "Anja said run. The ice is already broken, and that is not a Pokémon.",
     'Anja said run. Fight it here, on the broken ice?'),
    (300, 'GO_THIN_ICE', "The hut is on the grey ice. Grey ice does not hold a second weight.",
     "The hut's on the grey ice. Go in anyway?"),
    (743, 'GO_LOOKING_BACK', "Dask gave one rule for the Threshold. The voice behind you knows your name.", None),
    (391, 'GO_ECHO', "You can see the choir loft through your own hands.", None)]
# narration boxes on the fatal path that the WARNING or a sound now carries: {text: [commands in its place]}
WARN_SWAPS = {
    100: {'The horn. The eighteen lights recede.': [{'script': 'pbSEPlay("Ferry Foghorn", 90, 100) rescue nil'}, {'wait': 70}]}}
WARN_RUBY = [
    (628, 'if pbConfirmMessage(_INTL("Step off the bone?"))', "The sand between the bones is moving. Nothing that stepped off left a footprint."),
    (443, 'stay = pbMessage(_INTL("Stay out of Crownhaven?")', "Kestrel is not asking for himself. Whoever stays out, the Engine still needs someone."),
    # 487 GO_EARLY_CROWN: Gemini's rewrite of the audience (0c9a7be3) has this WARNING in its own words; a second
    # one from here would show two boxes.
    (963, 'kneel = pbMessage(_INTL("The First Sovereign of Aurelia holds out one open, gauntleted hand.")', "A king who collects is holding out his hand for the Crown.")]
DASK_OLD = 'if pbConfirmMessageSerious(_INTL("WARNING: Staying behind the Glass ends your journey here (Game Over: Welcome, Behind). Stay anyway?"))'
DASK_NEW = 'pf_warn("Behind the Glass nothing breaks, and nothing leaves.")\n%sif pbConfirmMessageSerious(_INTL("Stay anyway?"))'


def _spec(mid):
    f = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))
    if len(f) != 1: raise SystemExit('story_gameovers: %d spec files for map %d' % (len(f), mid))
    return os.path.basename(f[0])


def _is_warn(c): return isinstance(c, dict) and 'pf_warn(' in str(c.get('script'))


def warn_dsl(mid, key, text, ask):
    """the WARNING in front of the innermost choice whose branch calls game_over(:key); returns how many events changed"""
    fname = _spec(mid)
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    warn = {'script': 'pf_warn("%s")' % text}
    swaps = WARN_SWAPS.get(mid, {})
    def calls(cmds):                                  # game_over(:key) in this list, not through a deeper choice
        for c in cmds or []:
            if isinstance(c, dict):
                if key in str(c.get('script')): return True
                if any(calls(c.get(k)) for k in ('then', 'else')): return True
        return False
    def walk(cmds, hits):
        out = []
        for c in cmds or []:
            if isinstance(c, str) and c in swaps and swaps[c] != [c]:
                out += copy.deepcopy(swaps[c]); hits.append(1); continue
            if isinstance(c, dict):
                c = dict(c)
                for k in ('then', 'else'):
                    if k in c: c[k] = walk(c[k], hits)
                if 'branches' in c:
                    c['branches'] = [walk(b, hits) for b in c['branches']]
                    if any(calls(b) for b in c['branches']) and not any(_is_warn(x) for x in out[-4:]):
                        k = next((j for j in range(len(out) - 1, max(-1, len(out) - 4), -1) if isinstance(out[j], str)), None)
                        if not WARNINGS:
                            if k is not None and ask and out[k] != ask: out[k] = ask; hits.append(1)
                        elif k is None:
                            out.append(warn); hits.append(1)
                        else:                         # [.., line, (scripts)] -> [.., (scripts), WARNING, line]
                            q = out.pop(k)
                            out += [warn, ask or q]; hits.append(1)
            out.append(c)
        return out
    n = 0
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        for e in evs:
            if key not in yaml.safe_dump(e.get('pages'), allow_unicode=True): continue
            hits = []
            e['pages'] = [dict(p, commands=walk(p.get('commands'), hits)) if p.get('commands') else p for p in e['pages']]
            n += 1 if hits else 0
        if n:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return n
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


def warn_ruby(mid, anchor, text):
    """pf_warn on its own line before the line that holds `anchor`, in every script that has it"""
    line = 'pf_warn("%s")' % text
    def fn(sc):
        if anchor not in sc or line in sc: return None
        i = sc.index(anchor); j = sc.rfind('\n', 0, i) + 1
        return sc[:j] + sc[j:i] + line + '\n' + sc[j:i] + sc[i:] if sc[j:i].strip() == '' else None
    return edit_scripts(_spec(mid), mid, fn)


def warnings_pass():
    for mid, key, text, ask in WARN_DSL:
        print('map %d: %d events given a WARNING before %s' % (mid, warn_dsl(mid, key, text, ask), key))
    if not WARNINGS: return
    for mid, anchor, text in WARN_RUBY:
        print('map %d: %d scripts given a WARNING' % (mid, warn_ruby(mid, anchor, text)))
    def dask(sc):
        if DASK_OLD not in sc: return None
        i = sc.index(DASK_OLD); j = sc.rfind('\n', 0, i) + 1
        return sc.replace(DASK_OLD, DASK_NEW % sc[j:i])
    print('map 960: %d scripts: the WARNING is its own box' % edit_scripts(_spec(960), 960, dask))


# ================================================================================ the consequence, played
# Reuben's second rule: the card comes after what the choice did has been SEEN. restage_fatal swaps the commands of the
# branch that calls Prismfall.game_over(:key) for fn(old branch); the words that were there stay where fn keeps them.
def restage_fatal(mid, key, fn):
    fname = _spec(mid)
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    def calls(cmds):
        return any(isinstance(c, dict) and (key in str(c.get('script')) or any(calls(c.get(k)) for k in ('then', 'else')))
                   for c in cmds or [])
    def walk(cmds, hits):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                for k in ('then', 'else'):
                    if k in c: c[k] = walk(c[k], hits)
                if 'branches' in c:
                    bs = []
                    for b in c['branches']:
                        if calls(b):
                            new = fn(copy.deepcopy(b))
                            if new != b: hits.append(1)
                            bs.append(new)
                        else:
                            bs.append(walk(b, hits))
                    c['branches'] = bs
            out.append(c)
        return out
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs, hits = doc.get('events') or [], []
        for e in evs:
            if 'pages' in e and key in yaml.safe_dump(e['pages'], allow_unicode=True):
                e['pages'] = [dict(p, commands=walk(p.get('commands'), hits)) if p.get('commands') else p for p in e['pages']]
        if hits:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return len(hits)
    raise SystemExit('story_gameovers: no map %d in %s' % (mid, fname))


def homeward(old):
    """100 the pier, GO_HOMEWARD: you walk down the pier and aboard, Edda after you; the horn; the camera goes south
    with the boat until the Landing's lamps are off the top of the screen"""
    said = [c for c in old if isinstance(c, str)][:1]                                    # "Right. Get aboard, then."
    return said + [
        MV('player', ['through_on', {'speed': 3}, 'down', 'down', 'down', {'opacity': 0}]),
        MV('Captain Edda', ['through_on', 'turn_left', 'wait 10', {'speed': 3}, 'down', {'opacity': 0}]),
        se('Ferry Foghorn', 90, 100), {'wait': 50},
        {'raw': [203, [2, 5, 2]]}, {'wait': 70},                                         # scroll south, slowly
        {'tone': [-255, -255, -255, 0, 60]}, {'wait': 70},
        S('$game_player.opacity = 255; $game_player.through = false'),
        S('Prismfall.game_over(:GO_HOMEWARD)')]


def sweet_tooth(old):
    """220 the Center steps, GO_SWEET_TOOTH: the third sweet. The world goes soft and pink; Mother Gutter and her Muk come
    up from the barge to collect, as they do when you refuse, and this time you walk to them"""
    return [
        S('$game_variables[@@SWEETROT_TAKEN] += 1'),
        se('GUI storage pick up', 70, 125), S('pf_emote(:player, :heart)'), {'wait': 36},
        S('pfm_tone(110, 50, 80, 0, 50)\npfm_go_overlay("pf_go_mochi_mist", 50, 225)'),      # Gemini's mochi mist closes in with the pink
        N('Sweet Vendor', "There. Isn't that better? Everybody's so much better."),
        MV('Mother Gutter', [{'opacity': 255}, 'turn_right'], wait=False),
        MV('Muk (barge)', [{'opacity': 255}, 'step_anime_on']),
        MV('Mother Gutter', [{'speed': 2}, 'up'], wait=False), MV('Muk (barge)', [{'speed': 2}, 'up']),
        N('Mother Gutter', "Three. There's a good dear. Peaches has kept you a seat."),
        MV('player', ['through_on', 'turn_left', 'wait 12', {'speed': 2}, 'left', {'opacity': 170}, 'left', {'opacity': 90},
                      'left', {'opacity': 0}]),
        S('pfm_tone(255, 220, 230, 0, 60)'), {'wait': 64},
        S('$game_player.opacity = 255; $game_player.through = false'),
        S('Prismfall.game_over(:GO_SWEET_TOOTH)')]


# Gemini's Ruby events: the played consequence is one or two lines put in front of the card, and the narrated sentence
# that used to stand for it goes ({map: (key, lines before the card, text of a narration line to drop)}).
BEFORE_CARD = {
    628: ('GO_SINKFIELD', ['pfm_go_sinkfield'], 'Your foot goes in to the ankle.'),
    # 440 GO_FAIR_BARGAIN and 487 GO_EARLY_CROWN are not here any more (2026-12-10): Gemini merged the duplicate
    # vendor and audience events (0c9a7be3) and restaged both cards itself, each with its own sound, flash, WARNING
    # and checkpoint. This layer used to put pfm_go_moths / pfm_go_chains in front of them; the helpers are still
    # in mapgen/ruby/031_GameOvers.rb if the director wants them back.
    547: ('GO_CURTAIN_CALL', ['pfm_go_curtain'], None),
    963: ('GO_R_KNEEL', ['pfm_go_chains'], None),
    960: ('GO_R_WELCOME_BEHIND', ['pfm_go_behind'], None)}
KNEEL_OLD = 'pbMessage(_INTL("(You drop to one knee and lay the Crown on the gold flagstones. His smile widens, neither cruel nor kind: a collector closing a velvet box.)"))'
KNEEL_NEW = ('$game_player.instance_variable_set(:@bush_depth, 10)   # one knee\n%spbSEPlay("GUI storage put down", 80, 70) rescue nil   # the Crown, on the gold flagstones\n'
             '%spbWait(0.9)')


def before_card(mid):
    key, lines, drop = BEFORE_CARD[mid]
    def fn(sc):
        call = 'Prismfall.game_over(:%s)' % key
        if call not in sc or lines[-1] in sc: return None
        out = []
        for l in sc.split('\n'):
            if drop and drop in l: continue
            if call in l:
                ind = l[:len(l) - len(l.lstrip())]
                out += [ind + x for x in lines]
            out.append(l)
        t = '\n'.join(out)
        if mid == 963 and KNEEL_OLD in t:
            i = t.index(KNEEL_OLD); j = t.rfind('\n', 0, i) + 1
            t = t.replace(KNEEL_OLD, KNEEL_NEW % (t[j:i], t[j:i]))
        return t
    return edit_scripts(_spec(mid), mid, fn)


def pull_the_nail(old):
    """265 the Old Aurel Shafts, GO_PULL_THE_NAIL: you take the Splitter up the Wardens' stair, and the shafts see what
    it does from underneath (Sable: "don't be standing under the gallery"). Teo, back from where he ran, is under it."""
    return [
        se('GUI storage pick up', 80, 80),
        "Sable: Good. Up the gallery stair, sweetling. I'll be somewhere else.",
        MV('Sable (shafts)', ['through_on', 'right', 'right', 'right', {'opacity': 128}, 'right', {'opacity': 0}]),
        MV('player', ['through_on', {'speed': 3}, 'up', 'up', {'opacity': 170}, 'up', {'opacity': 80}, 'up', {'opacity': 0}]),
        {'wait': 30},
        # Teo ran off before Sable came; he comes back up the shaft in time to see where you went
        S('pfm_cast({ "Teo (shafts)" => ["TEO", $game_player.x, $game_player.y + 7, 8] })'),
        MV('Teo (shafts)', ['through_on', {'speed': 5}, 'up', 'up', 'up', 'up', 'wait 8', {'jump': [0, 0]}]),
        "Teo: \\PN? That's the Wardens' stair. \\PN!",
        {'wait': 40},
        se('Mining ping', 90, 150), {'wait': 24}, se('Mining ping', 90, 170), {'wait': 30},      # far above: the Splitter, singing
        S('pbSEPlay("Glass Shatter Burst", 100, 70)\npfm_flash(255, 255, 255, 20, 255)'), {'wait': 20},
        S('pbSEPlay("Anim/Earth4", 100, 60)\npfm_shake(7, 14, 50)'),
        MV('Ore cart 1', [{'jump': [0, 0]}], wait=False), MV('Ore cart 2', [{'jump': [0, 0]}], wait=False),
        MV('Teo (shafts)', ['turn_up', {'jump': [0, 0]}, 'wait 6', {'jump': [0, 0]}]),
        S('3.times { pbSEPlay("Rock Smash", 90, 70); pfm_shake(6, 16, 10); pbWait(0.35) }'),
        S('pfm_tone(-120, -120, -110, 0, 30)'), {'wait': 30},
        'Teo: The gallery—',
        S('pfm_fade_out(20)'), {'wait': 30},
        S('$game_player.opacity = 255; $game_player.through = false'),
        S('Prismfall.game_over(:GO_PULL_THE_NAIL)')]


THREE = ['Okidogi (Sweetrot Collar)', 'Munkidori (Sweetrot Collar)', 'Fezandipiti (Sweetrot Collar)']


def loyal(old):
    """708 the Bride Grove, GO_LOYAL: you take the Three's side, and they let you do the fighting: the Ogre, alone, with
    no way to catch her (it may be lost). Then the chain goes round you too: the pageant never said what the heroes
    wanted. Gemini's proposal: a betrayal fight; Juno does not fight you here, she is the one shouting."""
    return [
        MV('player', ['left']), {'wait': 20},
        "Juno: \\PN, no— LOOK at her! She's the one who's frightened!",
        S('Pokemon.play_cry(:OGERPON) rescue nil'),
        S('setBattleRule("canLose")\nsetBattleRule("disablePokeBalls")\nWildBattle.start(:OGERPON, 50)'),
        # she is down, or you are: the heroes of the story do not need either of you now
        *[MV(n, [{'jump': [0, 0]}], wait=False) for n in THREE], {'wait': 20},
        S('Pokemon.play_cry(:OKIDOGI, 0, 90, 90) rescue nil'), {'wait': 16},
        S('Pokemon.play_cry(:FEZANDIPITI, 0, 90, 110) rescue nil'), {'wait': 16},
        se('Anim/HealBell', 60, 60), S('pfm_tone(80, 20, 60, 0, 50)'), {'wait': 40},            # the chain, pink going violet
        MV('player', ['dir_fix_on', {'jump': [0, 0]}, 'wait 6', {'jump': [0, 0]}, 'dir_fix_off']),
        S('pbSEPlay("Crowd gasp", 80, 130)'),
        'Juno: \\PN! Let go of them! LET GO—',
        S('pfm_tone(120, -40, 140, 0, 40)'), {'wait': 50},
        S('pfm_fade_out(30)'), {'wait': 30},
        S('Prismfall.game_over(:GO_LOYAL)')]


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


# --- 255 the Tap Chamber: GO_LET_THEM_LISTEN. It was one answer and the card. Two steps now, and the mountain is played:
# taking the detonator is the first; Larch and Wick ask for it; the WARNING; "(Turn the key.)" is the second. Then the
# key, the hum of the tap stopping, three charges, each nearer, and the caldera from the inside. No new fight here
# (Gemini's proposal asked for one): the scene's double battle with the Hammers has just been fought.
CINDER_TAP, LISTEN_EV = '255_cindervault_tap.yaml', 'The Caldera Crisis'
LISTEN_BLAST = [
    se('Voltorb Flip mark', 100, 60),                                                    # the key
    S('pbBGMFade(0.8) rescue nil'), {'wait': 44},                                        # the tap's hum stops
    MV('Hammer Bomber', ['turn_up']),
    S('pbSEPlay("Anim/Earth4", 60, 50)\npfm_shake(2, 8, 20)'), {'wait': 40},             # far down the mountain
    'Hammer Bomber: ...Listen.',
    S('pbSEPlay("Anim/Earth4", 85, 60)\npfm_shake(4, 10, 24)\npfm_glow(64, 6, -30, 14, 4)'),   # nearer
    MV('Directorate soldier', ['through_on', {'speed': 5}, 'up', 'up', {'opacity': 0}], wait=False),
    MV('Directorate soldier b', ['through_on', {'speed': 5}, 'up', 'up', {'opacity': 0}], wait=False),
    MV('Quent', [{'jump': [0, 0]}], wait=False), MV('Larch', [{'jump': [0, 0]}]), {'wait': 24},
    'Wick: Oh, child.',
    S('pbSEPlay("Anim/Earth4", 100, 70)\npbSEPlay("Glass Shatter Burst", 90, 60) rescue nil\npfm_shake(7, 14, 40)\n'
      'pfm_tone(120, 40, -40, 0, 20)'), {'wait': 26},                                    # under the floor
    S('pfm_go_overlay("pf_go_caldera_blast", 0)\npfm_flash(255, 180, 60, 30, 255)'), {'wait': 10},     # Gemini's blast, on the flash
    S('pfm_tone(255, 200, 120, 0, 24)'), {'wait': 54},                                   # the caldera, from the inside
    S('Prismfall.game_over(:GO_LET_THEM_LISTEN)')]
LISTEN_TAKEN = [
    se('Battle ball drop', 80, 70),                                                      # it is heavier than it looks; one red key
    MV('Hammer Bomber', ['dir_fix_on', 'backward', 'dir_fix_off']),
    S('pfm_face("Larch", :player)'), MV('Larch', [{'jump': [0, 0]}]),
    'Larch: \\PN. Look at me. Not like this.',
    S('pfm_face("Wick", :player)'),
    'Wick: There are families on the stairs, child. Put it in my hand.',
    'Hammer Bomber: Turn it. TURN IT! Make them listen!',
    CH(['Give it to Wick.', 'Turn the key.'], [
        [se('Battle ball drop', 80, 110), {'wait': 20},
         'Hammer Bomber: ...Coward.',
         "Wick: No. That was the brave one, child. You'll understand in about ten years. I'm sorry it takes so long."],
        LISTEN_BLAST], cancel=1)]


def listen_pages():
    """the Caldera Crisis with the detonator in two steps (None if the event is not there)"""
    e = next((e for e in spec_events(CINDER_TAP, 255) if e.get('name') == LISTEN_EV), None)
    if not e: return None
    pages = [{k: v for k, v in copy.deepcopy(p).items() if k != 'story'} for p in e['pages']]
    hit = []
    def fix(cmds):
        out = []
        for c in cmds or []:
            if c == 'In his hand, a brass detonator with one red key.': continue        # he holds it out: the choice says so
            if isinstance(c, dict):
                c = dict(c)
                for k in ('then', 'else'):
                    if k in c: c[k] = fix(c[k])
                if 'choices' in c and len(c['choices']) == 3 and c['choices'][0] in ('(Turn the key.)', '(Take the detonator.)', 'Take the detonator.'):
                    c['choices'] = ['Take the detonator.'] + list(c['choices'][1:])
                    c['branches'] = [copy.deepcopy(LISTEN_TAKEN)] + [fix(b) for b in c['branches'][1:]]
                    for k in range(len(out) - 1, max(-1, len(out) - 4), -1):         # the WARNING is the second step's now
                        if _is_warn(out[k]): del out[k]
                    hit.append(1)
                elif 'branches' in c:
                    c['branches'] = [fix(b) for b in c['branches']]
            out.append(c)
        return out
    pages = [dict(p, commands=fix(p.get('commands'))) if p.get('commands') else p for p in pages]
    if len(hit) != 1: raise SystemExit('story_gameovers: the Caldera Crisis has %d detonator choices, not 1' % len(hit))
    return pages


# --- 363 the refuge under Cragholm, the raid: GO_WILLING. It was "Let him look." and the card. Now sitting down is the
# first step; Quent stops calling it a medical and his two orderlies fill the seam behind you; the WARNING; then
# "Stay seated." (the Poke Balls go on the table, the lamp, the card) or "Get up.", which is a fight against Kemp and
# Sayle (gen.py) that has to be WON to walk away: lose it and it is the same card. Gemini's proposal asked for a Black
# Site sequence on 784; this keeps it in the room where the offer is made.
GALLERIES, RAID = '363_cragholm_lift_galleries.yaml', 'The Raid (Ch14)'
QUENT = 'Doctor Percival Quent'
GREY = ['Grey coat a', 'Grey coat b']
def Q(expr, text): return P('QUENT', expr, text, '', QUENT)
LAMP = [se('Battle ball drop', 80, 90), {'wait': 14}, se('Battle ball drop', 80, 100), {'wait': 14}, se('Battle ball drop', 80, 110), {'wait': 20}]
TABLE = [                                                              # the examination: the lamp, and nothing after it
    S('pfm_tone(120, 120, 130, 0, 30)'), se('Mining ping', 80, 60), {'wait': 40},
    S('pfm_tone(255, 255, 255, 0, 40)'), {'wait': 60},
    S('Prismfall.game_over(:GO_WILLING)')]


def willing_sit(no_branch):
    won = [MV(GREY[0], ['through_on', {'speed': 4}, 'down', 'down', {'opacity': 0}], wait=False),
           MV(GREY[1], ['through_on', {'speed': 4}, 'down', 'down', {'opacity': 0}]),
           S('pfm_cast({ "%s" => ["", 0, 0, 2], "%s" => ["", 0, 0, 2] })' % tuple(GREY))] + copy.deepcopy(no_branch)
    return [
        Q('happy', "Sensible. Sit. This won't hurt at all."),
        MV('player', ['turn_down', 'wait 20']),                                              # you sit
        se('Mining ping', 80, 120), S('pfm_flash(255, 255, 255, 8, 120)'), {'wait': 24},      # the probe, and the scar answers it
        MV(QUENT, [{'jump': [0, 0]}]),
        Q('neutral', "Oh. ...Oh, that isn't a reading. That's all eighteen. And none of them."),
        Q('happy', "I'll want the proper instruments for this. And your Poké Balls on the table, please. Procedure."),
        S('pfm_cast({ "%s" => ["trainer_MERIDIAN_DIRECTORATE", $game_player.x - 1, $game_player.y + 3, 8], '
          '"%s" => ["trainer_MERIDIAN_DIRECTORATE", $game_player.x + 1, $game_player.y + 3, 8] })' % tuple(GREY)),
        MV(GREY[0], [{'speed': 3}, 'up', 'up'], wait=False), MV(GREY[1], [{'speed': 3}, 'up', 'up']),
        Q('happy', "It's only a formality."),
        CH(['Get up.', 'Stay seated.'], [
            [MV('player', ['turn_up', {'jump': [0, 0]}]),
             Q('neutral', "Oh dear. Then I'm afraid it becomes a detention. Gentlemen."),
             S('setBattleRule("canLose")'),
             IF('(TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Kemp", :MERIDIAN_DIRECTORATE, "Sayle") ? true : false)',
                won, [N('Orderly', "It's down, Doctor. Table's ready.")] + TABLE)],
            LAMP + [Q('happy', 'There. Painless, as promised.')] + TABLE], cancel=1)]


def willing_pages():
    e = next((e for e in spec_events(GALLERIES, 363) if e.get('name') == RAID), None)
    if not e: return None
    pages = [{k: v for k, v in copy.deepcopy(p).items() if k != 'story'} for p in e['pages']]
    hit = []
    def fix(cmds):
        out = []
        for c in cmds or []:
            if isinstance(c, dict):
                c = dict(c)
                for k in ('then', 'else'):
                    if k in c: c[k] = fix(c[k])
                if c.get('choices') == ['Let him look.', 'No.']:
                    c['branches'] = [willing_sit(c['branches'][1]), c['branches'][1]]
                    for k in range(len(out) - 1, max(-1, len(out) - 4), -1):                 # the WARNING is the second step's now
                        if _is_warn(out[k]): del out[k]
                    hit.append(1)
                elif 'branches' in c:
                    c['branches'] = [fix(b) for b in c['branches']]
            out.append(c)
        return out
    pages = [dict(p, commands=fix(p.get('commands'))) if p.get('commands') else p for p in pages]
    if len(hit) != 1: raise SystemExit('story_gameovers: the raid has %d offers from Quent, not 1' % len(hit))
    return pages


def main():
    print('map 522: Juno %d moved to the Veil' % move(ORCHARD, 522, 'Juno', (2, 35), (3, 35)))
    print('map 522: Juno %d changed (checkpoint before the offer; the glass staged)'
          % SL.set_pages(ORCHARD, 522, 'Juno', orchard_juno_pages(), TAG))
    review_2026_12_06()
    print('map 255: %d events changed (GO_LET_THEM_LISTEN: two steps, the mountain played)'
          % SL.set_pages(CINDER_TAP, 255, LISTEN_EV, listen_pages(), TAG))
    SL.patch(GALLERIES, 363, [at(ev(n, page([], through=True)), x, 33) for n, x in zip(GREY, (9, 11))], None, TAG)
    print('map 363: %d events changed (GO_WILLING: sit, the WARNING, stay seated or fight your way up)'
          % SL.set_pages(GALLERIES, 363, RAID, willing_pages(), TAG))
    warnings_pass()
    for mid, key, fn in ((100, 'GO_HOMEWARD', homeward), (220, 'GO_SWEET_TOOTH', sweet_tooth),
                         (265, 'GO_PULL_THE_NAIL', pull_the_nail), (708, 'GO_LOYAL', loyal)):
        print('map %d: %d fatal branches restaged (%s)' % (mid, restage_fatal(mid, key, fn), key))
    for mid in BEFORE_CARD:
        print('map %d: %d scripts play the consequence before the card (%s)' % (mid, before_card(mid), BEFORE_CARD[mid][0]))
    for mid, anchor in CHECKPOINT_BEFORE:
        f = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))
        if len(f) != 1: raise SystemExit('story_gameovers: %d spec files for map %d' % (len(f), mid))
        print('map %d: %d scripts given a checkpoint before the fatal question' % (mid, add_checkpoints(os.path.basename(f[0]), mid, anchor)))


if __name__ == '__main__':
    main()
