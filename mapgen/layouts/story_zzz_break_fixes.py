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

Shelly's practice battle in the Gossamer Deepwood (525) can't be lost (cameos never black out), and she paid out and
left either way; Reuben (2026-12-14): the reward needs a win. Her battle becomes the condition, the rewards and her
exit its win branch, and a loss heals the team and leaves her there for another try (every other cameo already works
this way).

The map audit (tools/audit/map_faults.py) found messages that show the player the developers' shorthand: map numbers
("Pilgrim's Rest (890)", "(Map 824)") and field or type ids (":NEW_MOON", ":DRAGON"). tidy_texts() takes the numbers out
and writes the field's and type's own names in, in message text only (text commands, choices and the string literals
of scripts), never in code.

The gate from the Underveil's Lantern Tiers (420) to the Hanging Stair put the player at 36,148 on a 72x72 map (an old
size); it now lands beside the Hanging Stair's lift cage down to 420 (40,38).

Each battle fix only puts the rest of the script behind the battle's own result (WildBattle.start and
Prismfall::Bosses.wild_battle return false on a loss or draw); the lines, rewards and flags are the map owners' as they
wrote them. Runs after every other story layer (the name sorts last), finds the text wherever it is on the map, and a
second run changes nothing.
"""
import glob
import os
import re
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


def rewrite_events(chunk, evs, changed):
    """The map document with only the events in `changed` (indices into evs) re-dumped; every other line stays byte for
    byte (re-dumping the whole block would reformat events nobody touched). Falls back to storylayer's whole-block
    rewrite when the block's items can't be matched to the events."""
    lines = chunk.split('\n')
    k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
    end = next((n for n in range(k + 1, len(lines)) if lines[n] and not lines[n].startswith((' ', '-', '#'))), len(lines))
    starts = [n for n in range(k + 1, end) if lines[n].startswith('- ')]
    if len(starts) != len(evs):
        return SL._events_chunk(lines, k, evs, False)
    spans = list(zip(starts, starts[1:] + [end]))
    out = lines[:k + 1] + lines[k + 1:starts[0]] if starts else lines[:k + 1]
    for idx, (a, b) in enumerate(spans):
        if idx in changed:
            body = yaml.dump([evs[idx]], Dumper=SL._NoAliasDumper, sort_keys=False, default_flow_style=None, width=160,
                             allow_unicode=True).rstrip('\n').split('\n')
            trail = []
            j = b - 1
            while j >= a and (not lines[j].strip() or lines[j].lstrip().startswith('#')):
                trail.insert(0, lines[j]); j -= 1                     # keep blank / comment lines between events
            out += body + trail
        else:
            out += lines[a:b]
    out += lines[end:]
    return '\n'.join(out)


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
        changed = set()
        for ei, ev in enumerate(evs):
            text = '\n'.join(c['script'] for c in scripts_in(ev.get('pages') or []))
            if not text: continue
            if all(new in text for _, new in reps) and not any(old in text for old, new in reps if old not in new):
                applied += 1; continue                       # already applied
            if not all(old in text for old, _ in reps): continue
            for c in scripts_in(ev['pages']):
                for old, new in reps:
                    if old in c['script'] and not (old in new and new in c['script']):
                        c['script'] = c['script'].replace(old, new)
            done += 1; changed.add(ei)
        if done:
            chunks[i] = rewrite_events(chunk, evs, changed)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        if not done and not applied:
            print('story_zzz_break_fixes: map %d: the battle scripts changed (nothing matched) - check the guard by hand' % mid)
        return done
    raise SystemExit('story_zzz_break_fixes: no map %d in %s' % (mid, path))


GUARDS += [('420_underveil.yaml', 420, [
    ('$game_temp.player_new_map_id = 820\n  $game_temp.player_new_x = 36\n  $game_temp.player_new_y = 148',
     '$game_temp.player_new_map_id = 820\n  $game_temp.player_new_x = 40\n  $game_temp.player_new_y = 38')])]

# (spec file, map id, event name, the battle's script, commands for a loss)
WIN_ONLY = [
    ('525_gossamer_deepwood.yaml', 525, 'Shelly',
     'Prismfall.cameo_battle(:FESTIVAL_SHELLY, "Shelly", 1, double: true, field: :SILKWOOD)',
     [{'heal': True},
      "\\pf[SHELLY,sad]Shelly: Oh no, I'm sorry, I didn't mean to go that hard. Let them rest. I'll be right here when "
      "you want another try."]),
]


def win_only(spec_file, mid, name, battle, lose):
    """The battle command becomes `if: <battle>`; everything after it in its list runs only on a win."""
    path = os.path.join(SL.HERE, 'specs', spec_file)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        ev = next((e for e in evs if e.get('name') == name), None)
        if ev is None:
            print('story_zzz_break_fixes: no %r on map %d - check the win-only fix by hand' % (name, mid)); return 0

        def walk(lst):
            for k, c in enumerate(lst):
                if isinstance(c, dict) and c.get('script') == battle and len(c) == 1:
                    lst[k:] = [{'if': battle, 'then': lst[k + 1:], 'else': list(lose)}]
                    return 1
                if isinstance(c, dict) and c.get('if') == battle:
                    return -1                                   # already done
                if isinstance(c, dict):
                    for v in c.values():
                        if isinstance(v, list):
                            r = walk(v) if not (v and isinstance(v[0], list)) else max((walk(b) for b in v), default=0)
                            if r: return r
            return 0
        r = 0
        for pg in ev.get('pages') or []:
            r = walk(pg.get('commands') or [])
            if r: break
        if r == 0: print('story_zzz_break_fixes: %r on map %d has no such battle - check by hand' % (name, mid))
        if r != 1: return 0
        chunks[i] = rewrite_events(chunk, evs, {evs.index(ev)})
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return 1
    raise SystemExit('story_zzz_break_fixes: no map %d in %s' % (mid, path))


MESSAGE_KEYS = ('text', 'intro', 'after', 'lose', 'win', 'defeat')       # the shown lines of sign / npc / trainer events
TYPES = ('NORMAL FIRE WATER ELECTRIC GRASS ICE FIGHTING POISON GROUND FLYING PSYCHIC BUG ROCK GHOST DRAGON DARK STEEL '
         'FAIRY').split()


def field_names():
    out = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(SL.HERE), 'plugins', 'Prismfall Field Effects', '1*_Field_*.rb'))):
        t = open(f, encoding='utf-8').read()
        regs = list(re.finditer(r'FieldEffects\.register\(:(\w+)', t))
        for r, mm in enumerate(regs):
            stop = regs[r + 1].start() if r + 1 < len(regs) else len(t)
            n = re.search(r'(?::name\s*=>|\bname:)\s*"([^"]+)"', t[mm.end():stop])
            if n: out[mm.group(1)] = n.group(1)
    for t in TYPES: out.setdefault(t, t.capitalize())
    return out


def tidy(text, fields, built):
    """A shown message without map numbers or field / type ids."""
    def num(mm):
        return '' if int(mm.group(2)) in built else mm.group(0)
    text = re.sub(r'(?<=[A-Za-z.\'])(\s\((Map )?(\d{3})\))', lambda mm: '' if int(mm.group(3)) in built else mm.group(0), text)
    text = re.sub(r'\s?\(Map (\d{3})\)', lambda mm: '' if int(mm.group(1)) in built else mm.group(0), text)

    def sym(mm):
        n = fields.get(mm.group(1))
        if not n: return mm.group(0)
        tail = mm.group(2) or ''
        if tail and n.lower().endswith('field'): return n             # ":VOLCANIC field" -> "Volcanic Field"
        return n + tail
    return re.sub(r'(?<![\w:#{]):([A-Z][A-Z0-9_]{2,})\b( [Ff]ield\b)?', sym, text)


def tidy_texts():
    fields = field_names()
    built = {int(re.search(r'Map(\d+)', f).group(1)) for f in glob.glob(os.path.join(os.path.dirname(SL.HERE), 'maps_out', 'Data', 'Map*.rxdata'))}
    total = 0
    for path in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        chunks = open(path, encoding='utf-8').read().split('\n---\n')
        dirty = False
        for i, chunk in enumerate(chunks):
            doc = yaml.safe_load(chunk)
            if not isinstance(doc, dict) or 'id' not in doc or not doc.get('events'): continue
            evs = doc['events']; hit = 0; changed = set()

            def fix_cmds(lst):
                n = 0
                for k, c in enumerate(lst):
                    if isinstance(c, str):
                        new = tidy(c, fields, built)
                        if new != c: lst[k] = new; n += 1
                    elif isinstance(c, dict):
                        if isinstance(c.get('script'), str):
                            def lit(mm):
                                return '"' + tidy(mm.group(1) if mm.group(1) is not None else mm.group(2), fields, built) + '"'
                            # only message literals: _INTL("..."), pbMessage("...") / pbConfirmMessage("...")
                            new = re.sub(r'(?<=_INTL\()"((?:[^"\\]|\\.)*)"|(?<=Message\()"((?:[^"\\]|\\.)*)"', lit, c['script'])
                            if new != c['script']: c['script'] = new; n += 1
                        if isinstance(c.get('choices'), list):
                            for j, ch in enumerate(c['choices']):
                                if isinstance(ch, str):
                                    new = tidy(ch, fields, built)
                                    if new != ch: c['choices'][j] = new; n += 1
                        for key, v in c.items():
                            if key in ('script', 'choices'): continue
                            if isinstance(v, list):
                                if v and all(isinstance(b, list) for b in v):
                                    for b in v: n += fix_cmds(b)
                                else:
                                    n += fix_cmds(v)
                    elif isinstance(c, list):
                        n += fix_cmds(c)
                return n
            if doc['id'] == 990: continue                          # the developer test arena names its fields on purpose
            for ei, ev in enumerate(evs):
                before = hit
                for pg in ev.get('pages') or []:
                    hit += fix_cmds(pg.get('commands') or [])
                for key in MESSAGE_KEYS:                           # sign / npc / trainer lines
                    v = ev.get(key)
                    if isinstance(v, str):
                        new = tidy(v, fields, built)
                        if new != v: ev[key] = new; hit += 1
                    elif isinstance(v, list):
                        hit += fix_cmds(v)
                if isinstance(ev.get('commands'), list): hit += fix_cmds(ev['commands'])
                if hit > before: changed.add(ei)
            if hit:
                chunks[i] = rewrite_events(chunk, evs, changed)
                dirty = True; total += len(changed)
        if dirty: open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    return total


def main():
    changed = sum(guard_map(f, mid, reps) for f, mid, reps in GUARDS)
    changed += tidy_texts()
    changed += sum(win_only(*w) for w in WIN_ONLY)
    print('story_zzz_break_fixes: %d event(s) changed' % changed)


if __name__ == '__main__':
    main()
