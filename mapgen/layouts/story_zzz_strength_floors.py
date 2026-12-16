"""Strength floors on other layers' events (Reuben, 2026-12-14: "S band only appears in act 5, a in act 4, b in act 3,
c in act 2 and d in act 1", "move them later", then "make them available after those wardens ... balance strictly from
late game form strength": a whole evolution line comes in its strongest member's act, nothing waits at evolution).

The wild tables moved with tools/availability/wild_floors.py; the floors are design/line_floors.json (by_badge.py;
Warden Seals: C 4, B 8, A 12, S 16). These are the one-off Pokemon on the maps:

  585 Sluiceworks Turbine Hall  the Rotom in the dead voltmeter (B: Act III) shows itself from the 8th Warden Seal, at
                                Lv 58 (it was Lv 25, before Gym 5)
  181 Lumen Lowlight            the four giggling junction boxes (Chapter 5) stay the story fights they are, but the
                                Rotom in them can't be caught (Poke Balls off): the Turbine Hall one is the catch
  625 Ossuary Script Vault      the Hallowed Stone's Spiritomb (B) wakes for the Odd Keystone from the 8th seal, Lv 58
  209 Sahar's Dig Lab           each fossil is revived from its line's floor (Old Amber 12; Helix, Dome, Root and Jaw
                                8; Plume 4; read from line_floors.json when this runs); the others as before
  685 Grudgestone Quarry B1F    the Gem-Seam Guardian Sableye (A) is a fight, not a catch, before the 12th seal (Act
                                IV's wild ones are in the Brinecut Mine)
  546 / 547 Thistledown Manor   the ghosts that come out for a fluffed line (Gastly, Misdreavus, Duskull) and the attic
                                Greavard are fights, not catches, before their lines' floors (12, 8, 12, 8)
  688 Echo Coliseum             the Bleed-Touched Timburr (Conkeldurr's line, A) likewise before the 12th seal
  547 Thistledown Manor         Dame Rosamund's teacup Sinistea (Polteageist, A) is promised, not handed over:
                                pf_event_gift(:EL_SINISTEA) sends it on with the 12th seal (the registry's :floor, Trials
                                006). The Understudy Eevee on 154 is the same, in gen_playhouse.py (the build regenerates
                                that spec, so a layer edit there wouldn't last).

Each edit only adds the gate around the owners' own lines. Runs after every other story layer (the name sorts last),
finds the text wherever it is on the map, and a second run changes nothing. Floors that moved (the 2026-12-14 gym
order: Rotom and Spiritomb 9 -> 8) are rewritten in place.
"""
import os
import sys

import json
import re

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
import story_zzz_break_fixes as BF

LOWLIGHT_FIELD = 'setBattleRule("field", :NEON_GRID)'
NO_BALLS = 'setBattleRule("disablePokeBalls")   # a story fight: the Rotom to keep is in the Turbine Hall (8 seals)'
NO_BALLS_9 = NO_BALLS.replace('(8 seals)', '(9 seals)')
SEALS = 8   # Rotom and Spiritomb (B)

SPIRITOMB_OLD = ('elsif ($bag.has?(:ODDKEYSTONE) rescue false)\n'
                 '  if pbConfirmMessage(')
SPIRITOMB_NEW = ('elsif ($bag.has?(:ODDKEYSTONE) rescue false) && $player.badge_count < 8\n'
                 '  pbMessage(_INTL("The Odd Keystone stays cold against the socket. Whatever sleeps in the Hallowed Stone isn\'t ready to wake for you yet."))\n'
                 'elsif ($bag.has?(:ODDKEYSTONE) rescue false) && $player.badge_count >= 8\n'
                 '  if pbConfirmMessage(')

AMBER_OLD = 'found = fossils.select { |it, _sp, _nm| $bag.has?(it) rescue false }\nif found.empty?\n'
AMBER_NEW = ('found = fossils.select { |it, _sp, _nm| $bag.has?(it) rescue false }\n'
             'amber_wait = $player.badge_count < 12 && found.any? { |it, _sp, _nm| it == :OLDAMBER }\n'
             'found = found.reject { |it, _sp, _nm| it == :OLDAMBER && $player.badge_count < 12 }\n'
             'if amber_wait\n'
             '  pbMessage(_INTL("Fossil Tech: Old Amber! Sahar does the amber revivals herself, and she says not until you\'ve got twelve Warden Seals. The last thing that came out of amber bit an apprentice."))\n'
             'end\n'
             'if found.empty? && amber_wait\n'
             '  # nothing else to revive yet\n'
             'elsif found.empty?\n')
FOSSIL_ITEMS = {'OLDAMBER': 'AERODACTYL', 'HELIXFOSSIL': 'OMANYTE', 'DOMEFOSSIL': 'KABUTO', 'ROOTFOSSIL': 'LILEEP',
                'CLAWFOSSIL': 'ANORITH', 'SKULLFOSSIL': 'CRANIDOS', 'ARMORFOSSIL': 'SHIELDON', 'COVERFOSSIL': 'TIRTOUGA',
                'PLUMEFOSSIL': 'ARCHEN', 'JAWFOSSIL': 'TYRUNT', 'SAILFOSSIL': 'AMAURA'}
WORDS = {4: 'four', 8: 'eight', 12: 'twelve', 16: 'sixteen'}


def fossil_new():
    """the revival with every fossil at its line's floor (design/line_floors.json)"""
    lines = json.load(open(os.path.join(SL.HERE, '..', 'design', 'line_floors.json'), encoding='utf-8'))
    wait = {it: lines.get(sp, 0) for it, sp in FOSSIL_ITEMS.items() if lines.get(sp, 0)}
    return ('found = fossils.select { |it, _sp, _nm| $bag.has?(it) rescue false }\n'
            '# each line comes at its strength floor (story_zzz_strength_floors.py, design/line_floors.json)\n'
            'wait = { %s }\n' % ', '.join(':%s => %d' % kv for kv in sorted(wait.items())) +
            'waiting = found.select { |it, _sp, _nm| $player.badge_count < (wait[it] || 0) }\n'
            'found = found - waiting\n'
            'words = { %s }\n' % ', '.join('%d => "%s"' % kv for kv in sorted(WORDS.items())) +
            'waiting.each do |it, _sp, nm|\n'
            '  if it == :OLDAMBER\n'
            '    pbMessage(_INTL("Fossil Tech: Old Amber! Sahar does the amber revivals herself, and she says not until you\'ve got {1} Warden Seals. The last thing that came out of amber bit an apprentice.", words[wait[it]] || wait[it].to_s))\n'
            '  else\n'
            '    pbMessage(_INTL("Fossil Tech: A {1}! Sahar says that one waits till you\'ve {2} Warden Seals. The rig isn\'t rated for anything that bites that hard.", nm, words[wait[it]] || wait[it].to_s))\n'
            '  end\n'
            'end\n'
            'if found.empty? && !waiting.empty?\n'
            '  # nothing else to revive yet\n'
            'elsif found.empty?\n')


GUARDIAN = 'Sableye (Gem-Seam Guardian Lv 44)'


def load(mid):
    path = os.path.join(SL.HERE, 'specs', next(f for f in os.listdir(os.path.join(SL.HERE, 'specs'))
                                               if f.startswith('%d_' % mid) and f.endswith('.yaml')))
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if doc and doc.get('id') == mid:
            return path, chunks, i, doc
    raise SystemExit('story_zzz_strength_floors: no map %d' % mid)


def save(path, chunks, i, doc, changed):
    if not changed: return 0
    chunks[i] = BF.rewrite_events(chunks[i], doc.get('events') or [], changed)
    open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    return len(changed)


def turbine_rotom():
    path, chunks, i, doc = load(585)
    evs = doc.get('events') or []
    changed = set()
    for ei, ev in enumerate(evs):
        if ev.get('name') != 'Wild Rotom': continue
        pages = ev['pages']
        battle = next((p for p in pages if any(isinstance(c, dict) and 'WildBattle.start(:ROTOM' in str(c.get('script', '')) for c in p.get('commands') or [])), None)
        if battle is None: continue
        cmds = battle['commands']
        if not (isinstance(cmds[0], dict) and str(cmds[0].get('comment', '')).startswith('Condition:')):
            cmds.insert(0, {'comment': 'Condition: badges >= %d' % SEALS})
            changed.add(ei)
        elif cmds[0]['comment'] == 'Condition: badges >= 9':
            cmds[0]['comment'] = 'Condition: badges >= %d' % SEALS
            changed.add(ei)
        for c in cmds:
            s = c.get('script') if isinstance(c, dict) else None
            if isinstance(s, str) and 'WildBattle.start(:ROTOM, 25)' in s:
                c['script'] = s.replace('WildBattle.start(:ROTOM, 25)',
                                        'WildBattle.start(:ROTOM, 58) if $player.badge_count >= %d' % SEALS)
                changed.add(ei)
            elif isinstance(s, str) and 'WildBattle.start(:ROTOM, 58) if $player.badge_count >= 9' in s:
                c['script'] = s.replace('$player.badge_count >= 9', '$player.badge_count >= %d' % SEALS)
                changed.add(ei)
        if pages[0] is battle:                                  # an empty first page: nothing shows before the gate
            pages.insert(0, {'commands': []})
            changed.add(ei)
    if not changed and not any(ev.get('name') == 'Wild Rotom' for ev in evs):
        print('story_zzz_strength_floors: 585 has no Wild Rotom - check by hand')
    return save(path, chunks, i, doc, changed)


def lowlight_boxes():
    path, chunks, i, doc = load(181)
    evs = doc.get('events') or []
    changed = set()
    for ei, ev in enumerate(evs):
        for p in ev.get('pages') or []:
            cmds = p.get('commands') or []
            if not any(isinstance(c, dict) and 'WildBattle.start(:ROTOM' in str(c.get('if', '')) for c in cmds): continue
            for c in cmds:
                s = c.get('script') if isinstance(c, dict) else None
                if s == LOWLIGHT_FIELD:
                    c['script'] = s + '\n' + NO_BALLS
                    changed.add(ei)
                elif s == LOWLIGHT_FIELD + '\n' + NO_BALLS_9:
                    c['script'] = LOWLIGHT_FIELD + '\n' + NO_BALLS
                    changed.add(ei)
    return save(path, chunks, i, doc, changed)


def patch_scripts(mid, name, reps):
    path, chunks, i, doc = load(mid)
    evs = doc.get('events') or []
    changed = set()
    for ei, ev in enumerate(evs):
        if ev.get('name') != name: continue
        for c in BF.scripts_in(ev.get('pages') or []):
            for old, new in reps:
                if old in c['script'] and new not in c['script']:
                    c['script'] = c['script'].replace(old, new)
                    changed.add(ei)
    return save(path, chunks, i, doc, changed)


TEACUP_OLD = 'A chipped teacup rattles out of a costume trunk and follows you. It wants to see the second act.'
TEACUP_NEW = 'A chipped teacup rattles out of a costume trunk and trundles after you, as far as the stage.'


def patch_texts(mid, name, reps):
    """plain text commands (strings in any command list) of the named event"""
    path, chunks, i, doc = load(mid)
    evs = doc.get('events') or []
    changed = set()

    def walk(node, ei):
        if isinstance(node, list):
            for k, v in enumerate(node):
                if isinstance(v, str):
                    for old, new in reps:
                        if v == old:
                            node[k] = new; changed.add(ei)
                else:
                    walk(v, ei)
        elif isinstance(node, dict):
            for v in node.values(): walk(v, ei)
    for ei, ev in enumerate(evs):
        if ev.get('name') == name: walk(ev.get('pages') or [], ei)
    return save(path, chunks, i, doc, changed)


MANOR = [(546, 'Scene 1', 'GASTLY', 13, 12), (546, 'Scene 2', 'MISDREAVUS', 13, 8), (546, 'Scene 3', 'DUSKULL', 13, 12),
         (547, 'Greavard', 'GREAVARD', 16, 8), (688, 'Bleed-Touched Timburr (Lv 42)', 'TIMBURR', 42, 12)]


def patch_fossils(new, old_re):
    """the Fossil Technician: Gemini's revival (AMBER_OLD), the first Old Amber gate (AMBER_NEW) or an earlier run of this
    one (old_re) becomes `new`"""
    path, chunks, i, doc = load(209)
    evs = doc.get('events') or []
    changed = set()
    for ei, ev in enumerate(evs):
        if ev.get('name') != 'Fossil Technician': continue
        for c in BF.scripts_in(ev.get('pages') or []):
            sc = c['script']
            if new in sc: continue
            for old in (AMBER_NEW, AMBER_OLD):
                if old in sc:
                    sc = sc.replace(old, new); break
            else:
                sc = old_re.sub(lambda m: new, sc)
            if sc != c['script']:
                c['script'] = sc; changed.add(ei)
    return save(path, chunks, i, doc, changed)


def main():
    n = turbine_rotom() + lowlight_boxes()
    n += patch_scripts(625, 'Hallowed Stone (Spiritomb)', [(SPIRITOMB_OLD, SPIRITOMB_NEW),
                                                           (SPIRITOMB_NEW.replace('< 8', '< 9').replace('>= 8', '>= 9'), SPIRITOMB_NEW),
                                                           ('WildBattle.start(:SPIRITOMB, 32)', 'WildBattle.start(:SPIRITOMB, 58)')])
    fn = fossil_new()
    old = re.compile(r'found = fossils\.select \{ \|it, _sp, _nm\| \$bag\.has\?\(it\) rescue false \}\n# each line comes.*?\nelsif found\.empty\?\n', re.S)
    n += patch_fossils(fn, old)
    for mid, name, sp, lv, floor in MANOR:
        call = 'WildBattle.start(:%s, %d)' % (sp, lv)
        n += patch_scripts(mid, name, [(call, 'setBattleRule("disablePokeBalls") if $player.badge_count < %d   # line floor\n%s' % (floor, call))])
    n += patch_scripts(685, GUARDIAN, [('  WildBattle.start(:SABLEYE, 44)\n',
                                        '  setBattleRule("disablePokeBalls") if $player.badge_count < 12\n  WildBattle.start(:SABLEYE, 44)\n')])
    n += patch_scripts(547, 'Dame Rosamund', [('pbAddPokemon(:SINISTEA, 14)', 'pf_event_gift(:EL_SINISTEA)')])
    n += patch_texts(547, 'Dame Rosamund', [(TEACUP_OLD, TEACUP_NEW)])
    print('story_zzz_strength_floors: %d event(s) changed' % n)


if __name__ == '__main__':
    main()
