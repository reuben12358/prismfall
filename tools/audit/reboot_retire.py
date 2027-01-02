#!/usr/bin/env python3
"""The old story's fights, scenes and standing cast, taken off reboot saves (Claude, 2026-12-19).

Reuben, 2026-12-19: "we should make it so that none of the old fights and plot points are relevant for the story now".

Core 053's RETIRED list was filled chapter by chapter with the events each reboot chapter replaces. What it leaves
is everything the reboot never touched but a reboot player can still walk into: the old story's named fights, scenes
that move its step variables, and its characters standing where its plot left them. This finds those in the BUILT
maps and writes them to plugins/Prismfall Core/057_RebootOldStory.rb, which adds them to RETIRED. Nothing is deleted
from a map: like RETIRED, the events are left out of a map only while S195 is on.

  FIGHT   a battle a reboot save can start against an old-story trainer type (OLD_TYPES) or an old-story boss
          (OLD_BOSSES). The Gym Leaders' own events are not old: the reboot fights Gyms 1-16 through them.
  NAME    an event named for the old plot's own people (OLD_NAMES) that a reboot save can see
  STEPS   an old scene a reboot save can start that sets an old step variable (tools/audit/reboot_moves.py)
  SCENE   an old scene named in SCENES
  CAST    a named character (own charset, first page unconditional) who stands there whatever the story says

Kept, and listed with the reason: side-quest givers (they wait for their quest, Core 053), cameos, anything that
hands over an item or a Pokemon, heals, sells, or moves the player, any event a reboot scene moves by id, the
Wardens' "Familiar Face" appearances, and anyone standing in a Gym (the Gyms are the reboot's too).
To put a character back in the new story, build them as an "RB ..." event in a reboot layer.

    python3 -I tools/audit/reboot_retire.py            # report
    python3 -I tools/audit/reboot_retire.py --write    # report and write Core 057
    python3 -I tools/audit/reboot_retire.py --check    # exit 1 if Core 057 is out of date (tools/run_checks.sh)
"""
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import reboot_moves as RM  # noqa: E402
import rmarshal as M  # noqa: E402

OUT = os.path.join(ROOT, 'plugins', 'Prismfall Core', '057_RebootOldStory.rb')
OLD_TYPES = {'HOLLOW_GRUNT_M', 'HOLLOW_GRUNT_F', 'PUNK_ZARA', 'SUMP_BARON', 'CANTOR'}
# (OCTAVE_SINGER is not here: the reboot has its Travelling Octave, and Gym 17's princesses are its trainers)
OLD_BOSSES = {'PECHARUNT_DEEP'}
KEEP_SHEETS = {'AMARIA', 'TITANIA', 'PLAYER_A'}                # cameos and curiosities (design/CAMEOS.md)
OLD_NAMES = re.compile(r'Kestrel|Voss\b|Calla\b|Prism Choir|Choir |Bereaved|Thrall|Null scanner|Imprint')   # the old plot's own people
KEEP_NAMES = re.compile(r'^Familiar Face ')                    # the Wardens seen on the road early: not plot
# The post-game (S160) opens on a reboot ending too (Core 059, 2026-12-19). What it opens that speaks of the old plot:
# "Directorate steel": the Temple-Arena Herald's old-ending line, which said "Meridian steel" until the word left the game (12-25)
POSTGAME_OLD = re.compile(r'Kestrel|Dask|Sweetrot|Meridian|Directorate steel|Voss\b|Calla\b|Choir|\bLin\b|Zenith|Unimprinted|Imprint|'
                          r'Thrall|Hesper|Valen Memorial|Ilsa Memorial|memorial|Valen')
# Whole scenes of the old plot the rules above can't see, read one by one (tools/harness/run_new_story_text.rb found
# them, 2026-12-24): most start by STORY_CHAPTER, which both stories count with, so a new save walked into them.
SCENES = {
    140: ({'Woman from the ferry', 'Vesper (Saltmere)'}, 'greets you from the old crossing; and the old eight singers and their conductor (Gemini, PF-14: the reboot has its own Travelling Choir)'),
    340: ({'Vesper (Lucent)'}, 'the same'), 344: ({'Vesper (Ch13)', 'Vesper Espeon'}, 'the same'),
    489: ({'Vesper', 'Carol'}, 'the same, and the last verse, which wants all eight'),
    284: ({'Thornguard Sergeant'}, 'waves the old Warden through'),
    263: ({'Quest: Two Lucarios'}, 'Garret stands on the same map with the same fight'),
    483: ({'Ruin Post-Game: The Unimprinted Remnant'}, 'the old Ruin route: nobody can take the contract on a new save'),
    406: ({'Zekrom (bound)', 'The cage'}, 'the old Engine Core: Zekrom wakes in the new one (Chapter 15); the core opens after the credits'),
    425: ({"Nyx's Courier (Second Barricade)", 'Lantern Protestor', 'Directorate Shield Sentry'} |
          {'Barricade Standoff Trigger %d' % n for n in range(9, 25)} | {'Shield line %d' % n for n in range(1, 7)} |
          {'Lantern crowd %d' % n for n in range(1, 6)}, 'the old stand on Barons Stair, with its game over'),
    440: ({'Envoy Hallgerd (Isenmar)', 'Envoy Tavi (Ashkaar)'}, 'the old peace talks'),
    482: ({'Ch20: Archseer Dask (Veil Gate Stays Shut)'}, 'and sets the chapter'),
    499: ({'Ch20: Day 1 Opening Ceremony Herald'}, 'the old Festival'),
    698: ({'The Leaderless'}, 'starts the old Chapter 10 for anyone who talks to Brother Wick'),
    682: ({'Quest: Gerald'}, 'the crown-stand on the same map tells the same story, with the Queen in it'),
    680: ({'Lift Road Branch Trigger %d' % n for n in range(1, 6)}, 'the old Chapter 10, from Chapter 10 on'),
    783: ({'Groudon Undersands Boss', 'Professor Sahar (Glyph Chamber)'}, 'Groudon wakes in Darkglass Mine now (Chapter 13)'),
    756: ({'The Scar'}, 'plays by itself from Chapter 13 and gives you a scar'),
    826: ({'Nyx Return Line to Sump Docks'}, 'the old Chapter 17'),
    852: ({'Ch18 Throat Gate Beat (Corvin / Wenlow Satchel)'}, 'the old Chapter 18'),
}
# Side content the rules above took for the old plot, and isn't (Claude, 2026-12-24, each read through): it stands on its
# own, the old story only happened to be going on around it.
KEEP = {
    106: {'Lin'}, 910: {'Lin'},                                   # the last superboss (CR_LIN, the Ledger Lens)
    220: {'Zara'}, 423: {'Zara', 'Mother Gutter (Ledger)', 'Sweetrot Echo (Postgame)'},
    346: {'Dask and Ilsa'},                                       # PG_LAKES
    # the Lightless Deep: a whole side dungeon, whose boss and sleepers had gone and left an empty room at the bottom
    844: {'Mother Gutter (First Thrall)'} | {'Thrall %d (%s)' % (n + 1, w) for n, w in enumerate(
        ('Moon Baker', 'Sump Dockhand', 'Market Porter', 'Tallow Chandler', 'Sewer Runner', 'Stall Clerk', 'Silk Mender', 'Lantern Girl',
         'Spice Vendor', 'Moon Broker', 'Lamp Runner', 'Gloom Weaver'))},
    845: {'Pecharunt (Lightless Deep Boss)'} | {'Sanctum Thrall %d' % n for n in range(1, 11)},
}
BATTLE = re.compile(r'TrainerBattle\.start\(\s*:(\w+)|Bosses\.wild_battle\(:(\w+)')
USEFUL = re.compile(r'pbReceiveItem|pbItemBall|pbAddPokemon|pbAddToParty|pf_gift|heal_party|pbPokemonMart|player_new_map_id|'
                    r'pf_trial|Trials\.|pbHiddenMoveAnimation|pbPokeCenterPC|Relics\.')


def text_of(ev):
    out = []
    for pg in ev.pages:
        for c in pg.list:
            if c.code in (355, 655, 111) and c.parameters: out.append(' '.join(str(p) for p in c.parameters))
            elif c.code == 201: out.append('player_new_map_id (transfer)')
            elif c.code in (125, 126, 302, 314): out.append({125: 'pbReceiveItem (gold)', 126: 'pbReceiveItem (item)',
                                                              302: 'pbPokemonMart (shop)', 314: 'heal_party (recover)'}[c.code])
    return '\n'.join(out)


def reachable_battles(ev):
    for pg in ev.pages:
        c = pg.condition
        if c.switch1_valid or c.switch2_valid or c.self_switch_valid: continue
        if c.variable_valid and 121 <= c.variable_id <= 149 and c.variable_value > 0: continue
        local = set()
        for ln in RM.lines_of(pg):
            al = re.match(r'(\w+)\s*=\s*\$game_variables\[1[2-4]\d\]', ln)
            if al: local.add(al.group(1)); continue
            if RM.COND.match(ln) and (RM.OLD_TEST.search(ln) or any(re.search(r'\b%s\b' % n, ln) for n in local)): break
            for m in BATTLE.finditer(ln): yield m.group(1) or m.group(2)


def scan():
    ret = RM.retired(base_only=True)
    steps = {(r[0], r[3]) for r in RM.scan(base_only=True)[1]}
    retire = collections.defaultdict(dict)        # map id => {name: reason}
    kept = []
    mapname = {}                                  # from the spec's file name: 231_mirefen_gym_puzzle_room_1.yaml
    for f in glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '[0-9][0-9][0-9]_*.yaml')):
        b = os.path.basename(f)
        mapname[int(b[:3])] = b[4:-5].replace('_', ' ').title()
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9][0-9][0-9].rxdata'))):
        mid = int(os.path.basename(f)[3:6])
        m = M.load_file(f)
        moved = set()                             # ids a reboot scene moves or shows
        for ev in m.events.values():
            if not (ev.name or '').startswith('RB '): continue
            for pg in ev.pages:
                for c in pg.list:
                    if c.code in (209, 207, 208) and c.parameters and isinstance(c.parameters[0], int) and c.parameters[0] > 0:
                        moved.add(c.parameters[0])
                    elif c.code in (355, 655):
                        moved.update(int(x) for x in re.findall(r'game_map\.events\[(\d+)\]|get_character\((\d+)\)', str(c.parameters[0]))
                                     for x in x if x)
        for ev in m.events.values():
            nm = ev.name or ''
            if nm.startswith('RB ') or nm in ret[mid] or not ev.pages: continue
            if 'Gym' in mapname.get(mid, ''): continue          # the Gyms are the reboot's: their rooms, trainers, staff
            why = None
            foes = [b for b in reachable_battles(ev)]
            old = [b for b in foes if b in OLD_TYPES or b in OLD_BOSSES]
            seen = any(not (pg.condition.switch1_valid or pg.condition.switch2_valid or pg.condition.self_switch_valid or
                            (pg.condition.variable_valid and 121 <= pg.condition.variable_id <= 149 and
                             pg.condition.variable_value > 0)) and (pg.graphic.character_name or pg.list and len(pg.list) > 1)
                       for pg in ev.pages)
            if old: why = 'FIGHT ' + old[0]
            elif (mid, nm) in steps: why = 'STEPS'
            elif OLD_NAMES.search(nm) and seen: why = 'NAME'
            else:
                p0 = ev.pages[0]
                c = p0.condition
                sheet = p0.graphic.character_name or ''
                if not (c.switch1_valid or c.switch2_valid or c.self_switch_valid or c.variable_valid) and \
                        re.fullmatch(r'[A-Z][A-Z_]+', sheet) and not sheet.startswith('NPC') and p0.graphic.opacity != 0:
                    why = 'CAST ' + sheet
            if not why: continue
            if nm in KEEP.get(mid, ()): kept.append((mid, nm, why, 'side content (KEEP)')); continue
            txt = text_of(ev)
            sheet = ev.pages[0].graphic.character_name or ''
            reason = None
            if ev.id in moved: reason = 'a reboot scene moves it'
            elif KEEP_NAMES.search(nm): reason = 'a Warden on the road'
            elif sheet in KEEP_SHEETS: reason = 'cameo'
            elif why.split()[0] in ('CAST', 'NAME') and USEFUL.search(txt): reason = 'does something: ' + USEFUL.search(txt).group(0)
            if reason: kept.append((mid, nm, why, reason))
            else: retire[mid][nm] = why
        # the post-game: a page behind S160 (or a script that tests it) that speaks of the old plot
        for ev in m.events.values():
            nm = ev.name or ''
            if nm.startswith('RB ') or nm in ret[mid] or nm in retire[mid] or not ev.pages or nm in KEEP.get(mid, ()): continue
            if 'Gym' in mapname.get(mid, ''): continue
            for pg in ev.pages:
                c = pg.condition
                gated = (c.switch1_valid and c.switch1_id == 160) or (c.switch2_valid and c.switch2_id == 160)
                body = ' '.join(str(cm.parameters[0]) for cm in pg.list if cm.code in (101, 401, 355, 655) and cm.parameters)
                if not (gated or 'switches[160]' in body): continue
                hit = POSTGAME_OLD.search(body + ' ' + nm)
                if not hit: continue
                if ev.id in moved: kept.append((mid, nm, 'POSTGAME ' + hit.group(0), 'a reboot scene moves it')); break
                retire[mid][nm] = 'POSTGAME ' + hit.group(0)
                break
    for mid, names in KEEP.items():
        there = {ev.name for ev in M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid)).events.values()}
        for nm in sorted(names):
            if nm not in there: raise SystemExit('reboot_retire: KEEP names %r, which is not on map %d' % (nm, mid))
    for mid, (names, _why) in SCENES.items():
        m = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))
        there = {ev.name for ev in m.events.values()}
        for nm in sorted(names):
            if nm not in there: raise SystemExit('reboot_retire: SCENES names %r, which is not on map %d' % (nm, mid))
            if nm not in ret[mid]: retire[mid][nm] = 'SCENE'
    return retire, kept


# maps a reboot save can't walk into: their game overs don't count (Claude, 2026-12-22: with Overtime in the list, the
# Ledger could never be full)
SHUT = {406: "Strade Works' engine core: its door, on 405, is the old Chapter 16's and is retired"}


def world_game_overs(retire):
    """Old game overs a reboot save can still earn: an event that is not retired, on a page that needs nothing of the
    old story, calls them. The reboot's Ledger counts these beside its own (Core 059)."""
    ret = RM.retired(base_only=True)
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9][0-9][0-9].rxdata'))):
        mid = int(os.path.basename(f)[3:6])
        if mid in SHUT: continue
        m = M.load_file(f)
        for ev in m.events.values():
            nm = ev.name or ''
            if nm.startswith('RB ') or nm in ret[mid] or nm in retire.get(mid, {}): continue
            for pg in ev.pages:
                c = pg.condition
                if c.switch1_valid or c.switch2_valid: continue
                if c.variable_valid and 121 <= c.variable_id <= 149 and c.variable_value > 0: continue
                local = set()
                for ln in RM.lines_of(pg):
                    al = re.match(r'(\w+)\s*=\s*\$game_variables\[1[2-4]\d\]', ln)
                    if al: local.add(al.group(1)); continue
                    if RM.COND.match(ln) and (RM.OLD_TEST.search(ln) or any(re.search(r'\b%s\b' % n, ln) for n in local)): break
                    for g in re.findall(r'game_over\(:(GO_(?!RB_)\w+)', ln): out.setdefault(g, (mid, nm))
    return out


def render(retire, world):
    q = lambda s: '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
    L = ['#===============================================================================',
         '# Prismfall Core - 057 The old story, off reboot saves (GENERATED: tools/audit/reboot_retire.py --write)',
         '#-------------------------------------------------------------------------------',
         '# Reuben, 2026-12-19: "we should make it so that none of the old fights and plot points are relevant for the',
         '# story now". Core 053\'s RETIRED holds what each reboot chapter replaces. This adds what the reboot never',
         '# touched and a reboot player could still walk into: the old story\'s named fights (FIGHT), scenes that move',
         '# its steps (STEPS), and its characters standing where its plot left them (CAST). Like RETIRED, an event here',
         '# is left out of its map only while S195 is on; nothing is deleted. To put a character back, build them as an',
         '# "RB ..." event in a reboot layer. Do not edit by hand: change the rules in the tool and run it again.',
         '#===============================================================================',
         'module Prismfall', '  module Reboot', '    OLD_STORY = {']
    for mid in sorted(retire):
        for nm in sorted(retire[mid]):
            L.append('      [%d, %s] => %s,' % (mid, q(nm), q(retire[mid][nm])))
    L += ['    }.freeze', '    OLD_STORY.each_key { |(map_id, name)| RETIRED[map_id] = (RETIRED[map_id] || []) | [name] }', '',
          '    # Old game overs a reboot save can still earn out in the world (the event is not retired and needs nothing',
          '    # of the old story). The reboot\'s Ledger counts these beside its own (Core 059).',
          '    WORLD_GAME_OVERS = [']
    for g in sorted(world): L.append('      :%s,%s# %d %s' % (g, ' ' * max(1, 22 - len(g)), world[g][0], world[g][1]))
    L += ['    ].freeze', '  end', 'end', '']
    return '\n'.join(L)


def main():
    retire, kept = scan()
    n = sum(len(v) for v in retire.values())
    kinds = collections.Counter(w.split()[0] for v in retire.values() for w in v.values())
    print('== RETIRE (%d on %d maps): %s' % (n, len([k for k in retire if retire[k]]), ', '.join('%s %d' % kv for kv in sorted(kinds.items()))))
    if '--quiet' not in sys.argv:
        for mid in sorted(retire):
            for nm, why in sorted(retire[mid].items()): print('   %4d %-44s %s' % (mid, nm[:44], why))
    print('== KEPT (%d)' % len(kept))
    for r in kept: print('   %4d %-44s %-18s %s' % (r[0], r[1][:44], r[2], r[3]))
    world = world_game_overs(retire)
    print('== WORLD GAME OVERS still earned on a reboot save (%d): %s' % (len(world), ', '.join(sorted(world))))
    out = render(retire, world)
    cur = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    if '--write' in sys.argv:
        open(OUT, 'w', encoding='utf-8').write(out)
        print('wrote', os.path.relpath(OUT, ROOT))
    elif '--check' in sys.argv and cur != out:
        print('Core 057 is out of date: run tools/audit/reboot_retire.py --write')
        sys.exit(1)


if __name__ == '__main__':
    main()
