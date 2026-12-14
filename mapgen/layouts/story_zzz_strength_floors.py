"""Strength floors on other layers' events (Reuben, 2026-12-14: "S band only appears in act 5, a in act 4, b in act 3,
c in act 2 and d in act 1", then "move them later").

The wild tables moved with tools/availability/wild_floors.py and evolutions wait in plugins/Prismfall Core/
051_EvolutionFloors.rb. These are the one-off Pokemon on the maps:

  585 Sluiceworks Turbine Hall  the Rotom in the dead voltmeter (B band: Act III) shows itself from the 9th Warden Seal,
                                at Lv 58 (it was Lv 25, before Gym 5)
  181 Lumen Lowlight            the four giggling junction boxes (Chapter 5) stay the story fights they are, but the
                                Rotom in them can't be caught (Poke Balls off): the Turbine Hall one is the catch
  625 Ossuary Script Vault      the Hallowed Stone's Spiritomb (B) wakes for the Odd Keystone from the 9th seal, Lv 58
  209 Sahar's Dig Lab           Old Amber (Aerodactyl, A band: Act IV) is revived from the 12th seal; the other fossils
                                as before
  685 Grudgestone Quarry B1F    the Gem-Seam Guardian Sableye (A) is a fight, not a catch, before the 12th seal (Act
                                IV's wild ones are in the Brinecut Mine)

Each edit only adds the gate around the owners' own lines. Runs after every other story layer (the name sorts last),
finds the text wherever it is on the map, and a second run changes nothing.
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
import story_zzz_break_fixes as BF

LOWLIGHT_FIELD = 'setBattleRule("field", :NEON_GRID)'
NO_BALLS = 'setBattleRule("disablePokeBalls")   # a story fight: the Rotom to keep is in the Turbine Hall (9 seals)'

SPIRITOMB_OLD = ('elsif ($bag.has?(:ODDKEYSTONE) rescue false)\n'
                 '  if pbConfirmMessage(')
SPIRITOMB_NEW = ('elsif ($bag.has?(:ODDKEYSTONE) rescue false) && $player.badge_count < 9\n'
                 '  pbMessage(_INTL("The Odd Keystone stays cold against the socket. Whatever sleeps in the Hallowed Stone isn\'t ready to wake for you yet."))\n'
                 'elsif ($bag.has?(:ODDKEYSTONE) rescue false) && $player.badge_count >= 9\n'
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
            cmds.insert(0, {'comment': 'Condition: badges >= 9'})
            changed.add(ei)
        for c in cmds:
            s = c.get('script') if isinstance(c, dict) else None
            if isinstance(s, str) and 'WildBattle.start(:ROTOM, 25)' in s:
                c['script'] = s.replace('WildBattle.start(:ROTOM, 25)',
                                        'WildBattle.start(:ROTOM, 58) if $player.badge_count >= 9')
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


def main():
    n = turbine_rotom() + lowlight_boxes()
    n += patch_scripts(625, 'Hallowed Stone (Spiritomb)', [(SPIRITOMB_OLD, SPIRITOMB_NEW),
                                                           ('WildBattle.start(:SPIRITOMB, 32)', 'WildBattle.start(:SPIRITOMB, 58)')])
    n += patch_scripts(209, 'Fossil Technician', [(AMBER_OLD, AMBER_NEW)])
    n += patch_scripts(685, GUARDIAN, [('  WildBattle.start(:SABLEYE, 44)\n',
                                        '  setBattleRule("disablePokeBalls") if $player.badge_count < 12\n  WildBattle.start(:SABLEYE, 44)\n')])
    print('story_zzz_strength_floors: %d event(s) changed' % n)


if __name__ == '__main__':
    main()
