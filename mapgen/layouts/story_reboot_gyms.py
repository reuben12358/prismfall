"""Story reboot, Gyms 5-12: the Warden in each arena, for a reboot save (Claude, 2026-12-17).

The old story's Warden events are tied to the old story: Sahar, Kaito and Ilsa only fight once an old step variable
has moved (CH6_STEP 4, CH9_STEP 5, CH13_STEP 4 - never, on a reboot save), and the others end by setting one, which
wakes the old chapter's scenes in their town. On a reboot save (S195) 053_StoryReboot.rb takes the old Warden out and
the "RB ..." one below stands on the same tile:

  * the Warden's own lines before and after the battle, less the old story's (the singing badge case, the Open, the
    drill site, the old side quests, the old level caps);
  * the same battle, badge and TM (Prismfall.gym_battle / award_badge: 053's badge hook moves the chapter on);
  * then the lines Gemini wrote for after each gym (story/54-61_REBOOT_SCRIPT_CH5-12.md, read from the scripts here so
    they stay in step); the Warden repeats the last of them when spoken to again.

Also HM02 Fly (270: Odessa in the Pit's foyer waits on old CH9_STEP 6; the reboot's waits on Kaito's badge), and the
Heartgarden Gym's doors (283): shut until the siege is settled (RB_CH9_STEP 2), as the script has it; the old
doors never open on a reboot save.

    python3 -I layouts/story_reboot_gyms.py && python3 -I build.py 213 233 253 270 274 283 293 313 333 354 --no-preview
"""
import copy
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_act1_walk import spec_events
from story_reboot_ch1 import IF, P, N, S, page, ev, BACK, NAMES

TAG = 'reboot_gyms'
NAMES.update({'SAHAR': 'Sahar', 'CORVIN': 'Corvin', 'BRANN': 'Brann', 'KAITO': 'Kaito', 'ANJA': 'Anja',
              'ODESSA': 'Odessa', 'ILSA': 'Ilsa'})
STORY = os.path.join(SL.HERE, '..', 'story')

# gym: spec file, map, the old event, the reboot's event, which old page holds the battle, the script and its heading
GYMS = {
    5:  ('213_duneholt_gym_213.yaml', 213, 'Warden Sahar', 'RB Sahar', 1, '54_REBOOT_SCRIPT_CH5.md', '## Map 213'),
    6:  ('233_mirefen_gym_233.yaml', 233, 'Warden Corvin Mott', 'RB Corvin', 0, '55_REBOOT_SCRIPT_CH6.md', '## Map 233'),
    7:  ('253_cindervault_gym_253.yaml', 253, 'Warden Brann', 'RB Brann', 0, '56_REBOOT_SCRIPT_CH7.md', '## Map 253'),
    8:  ('274_ironreach_gym_274.yaml', 274, 'Warden Kaito Ren', 'RB Kaito', 3, '57_REBOOT_SCRIPT_CH8.md', '## Map 274'),
    9:  ('293_verdance_gym_293.yaml', 293, 'Warden Juno Hale', 'RB Juno', 2, '58_REBOOT_SCRIPT_CH9.md', '## Map 293'),
    10: ('313_rimeholt_gym_warden_arena.yaml', 313, 'Warden Anja Sorrel', 'RB Anja', 0, '59_REBOOT_SCRIPT_CH10.md',
         '## Map 313'),
    11: ('333_skyreach_gym_333.yaml', 333, 'Warden Odessa Gale', 'RB Odessa', 0, '60_REBOOT_SCRIPT_CH11.md',
         '### EV "RB Odessa Post-Gym'),
    12: ('354_lucent_gym_warden_arena.yaml', 354, 'Warden Ilsa Marr', 'RB Ilsa', 0, '61_REBOOT_SCRIPT_CH12.md',
         '## Map 354'),
}

# the old story in the Wardens' lines: a line with any of these goes
OLD = ('sings', 'singing', 'never sang', 'chord', 'Imelda', 'Sovereign', 'Uncle Rowan', 'Briarwick', 'what he meant',
       "still don't", 'Not by me', 'You won the Open', 'nobody watching this one', 'Memory heard', 'Lucario feel',
       'more than the people', "didn't want this seat", 'drowning in flowers', "I'm the Warden of Verdance",
       'let it grow', 'kind or tactical', 'Midnight', 'The seal', 'Reading Hall', 'and a Bleed', 'hand them to a clerk',
       'joke in there about Wardens', 'not going to make it', 'checked. Twice', 'sheathed for ten years',
       'One more thing', 'the lake breathes', 'legs in the bedrock', 'Everything you carry is strange', 'He wrote back',
       'The Meadow badge is yours', "do something I can't stop", 'you to know I tried', "He's started")      # Juno hands the badge over twice otherwise (her old line, then the script's)
OLD_SCRIPT = ('@@CH', 'pf_quests', 'pfm_quest', 'Memory)', 'Cries/LUCARIO')
FADE = 'pfm_fade_out'                                                                     # with the walk outside
OLD_IF = ('pf_choice', '$game_switches[', '_STEP', '$game_variables[129]', '$game_variables[345] >= 3')
LEVEL = re.compile(r"\s*(?:And that badge|It's the bedside manner)[^.]*level[^.]*\.")   # the old curve's caps
MAPREF = re.compile(r"\s*\((?:Map\s*)?`?\d[\d\s→`]*\)")                                 # "(Map 624)", "(`635`)"


RUIN = 'Prismfall::Tallies.ruin?'
# What the last six Wardens say with the badge, and after it, to a player on Ruin. Until 2026-12-23 they were as warm as
# ever: Sigrun told the player with sixteen stolen Plates that every Warden in Velmora stood behind them. Stand-ins, for Gemini.
ON_RUIN = {
    13: [('BASTIAN', 'serious', "Badge Thirteen. League law. I'll not break it, even for you."),
         ('BASTIAN', 'serious', "Up the stairs. Don't look at the people on your way.")],
    14: [('YSOLDE', 'neutral', "Badge Fourteen. It's yours. I'd rather it wasn't."),
         ('YSOLDE', 'sad', "There's a lamp lit in here for whoever it was that got off that boat. I haven't put it out.")],
    15: [('MAGNUS', 'serious', "Badge Fifteen. You broke my steel fair."),
         ('MAGNUS', 'deadpan', "I've built worse things than you. I always knew how to turn them off.")],
    16: [('NYX', 'serious', "Badge Sixteen. Everybody down here's done something. I've never had one stand there and not be sorry."),
         ('NYX', 'neutral', "Brann's outside. He carried it all the way down before he heard.")],
    17: [('CELESTINE', 'sad', "Badge Seventeen. Take it quickly, please."),
         ('CELESTINE', 'neutral', "I had a whole speech. It was about mercy. I can't find it.")],
    18: [('SIGRUN', 'angry', "Badge Eighteen. Every Warden signed that pass before they knew what you were."),
         ('SIGRUN', 'serious', "There's an altar up there, and a judge on it. I'll be standing in front of both.")],
}
# Bastian's lines after the badge are played upstairs at the lifts (story_reboot_ch13.py), and were heard twice word for word.
AFTER = {13: [('BASTIAN', 'happy', "Badge Thirteen. You've got good boots on you, kid."),
              ('BASTIAN', 'serious', "Get yourself up to the lifts, \\PN. I'm right behind you.")]}


def script_lines(fname, heading):
    """the lines of the script's block under `heading`, as message commands"""
    src = open(os.path.join(STORY, fname), encoding='utf-8').read()
    body = src[src.index(heading):]
    body = body[body.index('```') + 3:]
    body = body[:body.index('```')]
    body = body.split('--- IF RUIN')[0]          # Bastian said both roads' lines to everybody (2026-12-23)
    out, mood = [], None
    for ln in body.splitlines():
        m = re.match(r'\[portrait:\s*(\w+),\s*(\w+)\]', ln.strip())
        if m:
            mood = (m.group(1), m.group(2))
            continue
        m = re.match(r'\[name:\s*([^\]]+)\]\s*(.+)', ln.strip())
        if not m:
            continue
        text = MAPREF.sub('', m.group(2)).strip()
        if mood:
            out.append((mood[0], mood[1], text))
            mood = None
        else:
            out.append((None, m.group(1), text))
    if not out:
        raise SystemExit('story_reboot_gyms: no lines under %r in %s' % (heading, fname))
    return out


def warden(n):
    spec, mid, old_name, name, idx, sfile, heading = GYMS[n]
    old = next(e for e in spec_events(spec, mid) if e.get('name') == old_name)
    src = copy.deepcopy(old['pages'][idx])
    cmds = src['commands']
    if n == 12:                          # Ilsa: the battle sits in the else of "CH13_STEP < 4"
        cmds = cmds[0]['else']
    lines = script_lines(sfile, heading)
    if n == 7:      # Brann walks you outside, where the cut to Reid's side story (story_reboot_ch7.py) opens with this
        lines = [l for l in lines if 'a miner just ran in' not in l[2]]   # same line: heard twice in a row otherwise

    def say(l):
        return P(l[0], l[1], l[2], '', name) if l[0] else N(l[1], l[2])
    first, rest = say(lines[0]), [say(l) for l in lines[1:]]
    if n in AFTER: first, rest = say(AFTER[n][0]), [say(l) for l in AFTER[n][1:]]
    if n in ON_RUIN:                     # the last six Wardens are fought after the throne (Ch12)
        first = IF(RUIN, [say(ON_RUIN[n][0])], [first])
        rest = [IF(RUIN, [say(ON_RUIN[n][1])], rest)]

    def fix(text):
        # Corvin hands over TM06 Toxic (design/WORLD.md's gym TM table) and then describes Poison Jab
        text = text.replace('Poison Jab. Close in, quick, and they go home feeling worse.',
                            'Toxic. A small dose that grows every turn. They go home feeling worse.')
        # the old story's Valen and his seals, in Sigrun's mouth
        text = text.replace("I held back for two years waiting to see if Valen was right about you! Not one inch today!",
                            "I've been holding back since the war started! Not one inch today!")
        text = text.replace(" — and for the record, Valen was right about you.", ".")
        text = text.replace("Velmora wears eighteen divine Plates", "Velmora wears seventeen divine Plates")
        return LEVEL.sub('', text).replace(old_name, name)

    def walk(cs, top=False):
        out, face = [], None
        for c in cs:
            if isinstance(c, str):
                c2 = fix(c)
                if any(w in c for w in OLD) or re.fullmatch(r'(\\pf\[[^\]]*\])?[\w .\']+:\s*', c2):
                    m = re.match(r'(\\pf\[[^\]]*\])', c)
                    face = m.group(1) if m else face      # the portrait goes to the speaker's next line
                    continue
                if face and not c2.startswith('\\pf['):
                    c2 = face.replace(old_name, name) + c2
                face = None
                out.append(c2)
                continue
            face = None
            if not isinstance(c, dict):
                out.append(c)
                continue
            if 'if' in c:
                if 'gym_battle' in c['if']:
                    then = walk(c.get('then') or [])
                    i = next(k for k, x in enumerate(then) if isinstance(x, dict) and 'award_badge' in str(x.get('script', '')))
                    then.insert(i, first)                                 # Gemini's "Badge N is yours" line, then the award
                    then = [x for x in then if not (isinstance(x, dict) and 'selfswitch' in x)]
                    j = next((k for k, x in enumerate(then) if isinstance(x, dict) and
                              ('transfer' in x or FADE in str(x.get('script', '')))), len(then))
                    then[j:j] = rest + [{'selfswitch': ['A', True]}]      # the road ahead (before Brann's walk outside)
                    d = dict(c, then=then)
                    if 'else' in c:
                        d['else'] = walk(c['else'])
                    out.append(d)
                    continue
                if any(w in c['if'] for w in OLD_IF):
                    continue
                d = dict(c, then=walk(c.get('then') or []))
                if 'else' in c:
                    d['else'] = walk(c['else'])
                if d['then'] or d.get('else'):
                    out.append(d)
                continue
            if 'var' in c and str(c['var'][0]).endswith('_STEP'):
                continue
            if 'script' in c and (any(w in c['script'] for w in OLD_SCRIPT) or (FADE in c['script'] and n != 7)):
                continue
            if ('transfer' in c or c.get('se') == 'Door exit') and n != 7:   # Brann's gym still walks you outside
                continue
            if 'move' in c:
                c = copy.deepcopy(c)
                if c['move'].get('who') == old_name:
                    c['move']['who'] = name
            if 'script' in c:
                c = dict(c, script=c['script'].replace(old_name, name))
            out.append(c)
        return out

    fight = {k: v for k, v in src.items() if k not in ('commands', 'cond', 'story')}
    fight['commands'] = walk(cmds)
    after = {k: v for k, v in fight.items() if k != 'commands'}
    after['commands'] = rest
    if not rest:    # Brann: nothing of the script is left for a second visit, so his old "after" page (no story in it)
        pg = next(pg for pg in old['pages'] if pg.get('cond') == {'self': 'A'})
        after['commands'] = json.loads(json.dumps(pg['commands']).replace(old_name, name))
    after['cond'] = {'self': 'A'}
    e = {'type': 'event', 'name': name, 'at': list(old['at']), 'pages': [fight, after]}
    return spec, mid, e


def glasshouse():
    shut = ["The Heartgarden Gym's glass doors are shut.", BACK]
    return [ev('RB Gym 9 doors', (24, 9),
               page(shut, trigger='touch', through=True),
               page([], cond={'var': ['RB_CH9_STEP', 2]}, through=True))]


def fly():
    """270, the Pit's foyer: Odessa hands over HM02 Fly once Kaito is beaten. The old one stands there from old
    CH9_STEP 6, which a reboot save never reaches - without this the reboot has no Fly at all."""
    old = next(e for e in spec_events('270_ironreach_gym_270.yaml', 270) if e.get('name') == 'Odessa (HM02 Fly)')
    src = copy.deepcopy(next(pg for pg in old['pages'] if pg.get('story') == 'ch9'))

    def ren(c):
        if isinstance(c, str):
            return c.replace('Odessa (HM02 Fly)', 'RB Odessa (HM02 Fly)')
        if isinstance(c, dict) and 'if' in c:
            return dict(c, then=[ren(x) for x in c.get('then') or []], **({'else': [ren(x) for x in c['else']]} if 'else' in c else {}))
        return c
    give = {k: v for k, v in src.items() if k not in ('commands', 'cond', 'story')}
    give['commands'] = [ren(c) for c in src['commands']]
    give['cond'] = {'var': ['RB_CH8_STEP', 2]}
    return [{'type': 'event', 'name': 'RB Odessa (HM02 Fly)', 'at': list(old['at']),
             'pages': [{'trigger': 'action', 'through': True, 'commands': []}, give]}]


def main():
    SL.patch('270_ironreach_gym_270.yaml', 270, fly(), tag=TAG)
    for n in sorted(GYMS):
        spec, mid, e = warden(n)
        SL.patch(spec, mid, [e], tag=TAG)
    SL.patch('283_verdance_glasshouse_ward.yaml', 283, glasshouse(), tag=TAG)
    print('story_reboot_gyms: 213, 233, 253, 274, 293, 313, 333, 354 (the Wardens), 283 (the doors), 270 (Fly) patched')


if __name__ == '__main__':
    main()
