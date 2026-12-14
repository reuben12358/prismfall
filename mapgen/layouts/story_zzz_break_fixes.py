"""Break-hunt fixes to other layers' events (2026-12-14): a lost battle gives nothing, and a found sliver is always found.

Essentials blacks the player out after a battle they can't lose, and the Core plugin 049_BlackoutEndsEvent.rb now ends
the event there. What it can't stop is the rest of the SAME script command the battle ran in: these events start the
fight and hand out the reward (or move the story on) a few lines further down one script, so a loss still paid out:

  865 Wyrmscar Depths   Reshiram of the White Flame / the White-Flame Draco Brazier: a loss still gave the Draco Plate,
                        sent Reshiram away (S154) and moved Ch19 on (V140 = 10)
  864 Wyrmscar Rift     the Rift Overlook fight: a loss still set S154
  701 The Hoarwood      the White Stag: a loss still gave the Ice Stone and the stag was gone for good (S842)
  961 Glassed Orchard   the Elder Glass Tree: a loss still gave the Reaper Cloth and closed the trial (S661)

and three Glassfall Slivers in Crownhaven (483 Basilica Bell, 487 Sanctum Window Sill, 489 Eastern Cenotaph) gave their
Star Piece only to a player who had none, while the line still said "a luminous Glassfall Sliver!": the switch on each
already makes it once-only, so the Bag check goes.

Each battle fix only puts the rest of the script behind the battle's own result (WildBattle.start and
Prismfall::Bosses.wild_battle return false on a loss or draw); the lines, rewards and flags are the map owners' as they
wrote them. Runs after every other story layer (the name sorts last), finds the text wherever it is on the map, and a
second run changes nothing.
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'battle_guards'

RESHIRAM_DEPTHS = (
    '    if defined?(Prismfall::Bosses) && Prismfall::Bosses.respond_to?(:wild_battle)\n'
    '      Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)\n'
    '    else\n'
    '      setBattleRule("field", :DRAGONS_DEN)\n'
    '      WildBattle.start(:RESHIRAM, 85)\n'
    '    end\n')
RESHIRAM_DEPTHS_END = ('    $game_map.need_refresh = true\n'
                       '  end\n'
                       'else\n')

GUARDS = [
    # (spec file, map id, [(old text, new text), ...]): every event on the map whose scripts hold ALL the old texts
    ('865_wyrmscar_depths.yaml', 865, [
        (RESHIRAM_DEPTHS, '    pf_won = ' + RESHIRAM_DEPTHS.lstrip(' ') + '    if pf_won\n'),
        (RESHIRAM_DEPTHS_END, '    $game_map.need_refresh = true\n    end\n  end\nelse\n'),
    ]),
    ('864_wyrmscar_rift.yaml', 864, [
        ('if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:RESHIRAM_WYRMREST)\n  Prismfall::Bosses.wild_battle',
         'pf_won = if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:RESHIRAM_WYRMREST)\n  Prismfall::Bosses.wild_battle'),
        ('  WildBattle.start(:RESHIRAM, 92)\nend\n$game_switches[154] = true',
         '  WildBattle.start(:RESHIRAM, 92)\nend\n$game_switches[154] = true if pf_won'),
    ]),
    ('701_the_hoarwood.yaml', 701, [
        ('    WildBattle.start(:SAWSBUCK, 48)\n'
         '    pbMessage(_INTL("Whether caught or released, the Hoarwood grows quiet in respect. You found a gleaming Ice '
         'Stone in the snow where it stood!"))\n'
         '    pbReceiveItem(:ICESTONE)\n',
         '    stag_lost = !WildBattle.start(:SAWSBUCK, 48)\n'
         '    if !stag_lost\n'
         '    pbMessage(_INTL("Whether caught or released, the Hoarwood grows quiet in respect. You found a gleaming Ice '
         'Stone in the snow where it stood!"))\n'
         '    pbReceiveItem(:ICESTONE)\n'
         '    end\n'),
        ('  $game_switches[842] = true\n', '  $game_switches[842] = true if !stag_lost\n'),
    ]),
    ('961_glassed_orchard_ruin.yaml', 961, [
        ('      Prismfall::Bosses.wild_battle(:GIRATINA_ORIGIN_TRIAL)\n      res = ',
         '      if Prismfall::Bosses.wild_battle(:GIRATINA_ORIGIN_TRIAL)\n      res = '),
        ('      pbReceiveItem(:REAPERCLOTH)\n    else\n      $game_switches[661] = true\n',
         '      pbReceiveItem(:REAPERCLOTH)\n      end\n    else\n      $game_switches[661] = true\n'),
    ]),
]
SLIVER = ('pbReceiveItem(:STARPIECE) if !$bag.has?(:STARPIECE)', 'pbReceiveItem(:STARPIECE)')
GUARDS += [('483_upper_crownhaven_basilica_close.yaml', 483, [SLIVER]),
           ('487_accord_palace_throne_room.yaml', 487, [SLIVER]),
           ('489_glassfall_memorial_garden.yaml', 489, [SLIVER])]


def scripts_in(node):
    """Every dict holding a 'script' string, at any depth (choices and ifs nest commands)."""
    if isinstance(node, dict):
        if isinstance(node.get('script'), str): yield node
        for v in node.values(): yield from scripts_in(v)
    elif isinstance(node, list):
        for v in node: yield from scripts_in(v)


def guard_map(spec_file, mid, reps):
    """Edit the scripts in place: pages keep their owners' story tags, so the layer that made an event still finds
    (and on its next run rebuilds) its own pages, and this layer patches them again after it."""
    path = os.path.join(SL.HERE, 'specs', spec_file)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        done = applied = 0
        for ev in evs:
            text = '\n'.join(c['script'] for c in scripts_in(ev.get('pages') or []))
            if not text: continue
            if all(new in text for _, new in reps) and not any(old in text for old, new in reps if old not in new):
                applied += 1; continue                       # already applied
            if not all(old in text for old, _ in reps): continue
            for c in scripts_in(ev['pages']):
                for old, new in reps:
                    if old in c['script'] and not (old in new and new in c['script']):
                        c['script'] = c['script'].replace(old, new)
            done += 1
        if done:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        if not done and not applied:
            print('story_zzz_break_fixes: map %d: the battle scripts changed (nothing matched) - check the guard by hand' % mid)
        return done
    raise SystemExit('story_zzz_break_fixes: no map %d in %s' % (mid, path))


def main():
    changed = sum(guard_map(f, mid, reps) for f, mid, reps in GUARDS)
    print('story_zzz_break_fixes: %d event(s) changed' % changed)


if __name__ == '__main__':
    main()
